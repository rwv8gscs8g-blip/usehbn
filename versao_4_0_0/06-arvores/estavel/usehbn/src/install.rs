// SPDX-License-Identifier: AGPL-3.0-only
use crate::{
    MAX_METADATA, MAX_SIGNATURE, MAX_ZIP, RELEASE, Result, START, archive, crypto, fail, network,
};
use std::{
    fs::{self, File, OpenOptions},
    io::{Read, Write},
    path::Path,
};

struct Bundle {
    zip: Vec<u8>,
    sig: Vec<u8>,
    expected: String,
    sums: Option<(Vec<u8>, Vec<u8>)>,
}

// Todos os destinos relativos linkados pelo INICIO.md embutido.
const ENTRY_DOCUMENTS: [&str; 4] = [
    "LICENSE",
    "versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md",
    "versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md",
    "versao_4_0_0/06-arvores/estavel/README.md",
];

fn fetch(custom: Option<&str>, expected: Option<&str>) -> Result<Bundle> {
    let url = network::package_url(custom)?;
    let supplied = expected.map(crypto::normalize_hash).transpose()?;
    let (expected, sums) = match supplied {
        Some(hash) => (hash, None),
        None => {
            let sums = network::download(&format!("{RELEASE}/SHA256SUMS"), MAX_METADATA)?;
            let sig = network::download(&format!("{RELEASE}/SHA256SUMS.sig"), MAX_SIGNATURE)?;
            crypto::verify_signature(&sums, &sig, "usehbn-binarios")?;
            (crypto::package_hash(&sums)?, Some((sums, sig)))
        }
    };
    let sig = network::download(&format!("{url}.sig"), MAX_SIGNATURE)?;
    let zip = network::download(&url, MAX_ZIP)?;
    crypto::check_sha256(&zip, &expected)?;
    crypto::verify_signature(&zip, &sig, "usehbn-pacote")?;
    Ok(Bundle {
        zip,
        sig,
        expected,
        sums,
    })
}

fn write_new(path: &Path, bytes: &[u8]) -> Result<()> {
    let mut file = OpenOptions::new().write(true).create_new(true).open(path)?;
    file.write_all(bytes)?;
    file.sync_all()?;
    Ok(())
}

fn read_regular(path: &Path, max: u64) -> Result<Vec<u8>> {
    let meta = fs::symlink_metadata(path)?;
    reject_reparse(&meta)?;
    if !meta.file_type().is_file() || meta.len() > max {
        return Err(fail("Recibo ausente, irregular ou grande demais."));
    }
    let mut bytes = Vec::new();
    File::open(path)?.take(max + 1).read_to_end(&mut bytes)?;
    if bytes.len() as u64 > max {
        return Err(fail("Arquivo ultrapassa o limite."));
    }
    Ok(bytes)
}

fn require_directory(path: &Path) -> Result<()> {
    let metadata = fs::symlink_metadata(path)?;
    reject_reparse(&metadata)?;
    if !metadata.file_type().is_dir() {
        return Err(fail(
            "A pasta instalada ou o recibo foi substituído por um link ou outro tipo.",
        ));
    }
    Ok(())
}

fn reject_reparse(metadata: &fs::Metadata) -> Result<()> {
    #[cfg(windows)]
    {
        use std::os::windows::fs::MetadataExt;
        if metadata.file_attributes() & 0x400 != 0 {
            return Err(fail("Ponto de redirecionamento recusado."));
        }
    }
    let _ = metadata;
    Ok(())
}

pub fn install(project: &Path, custom: Option<&str>, expected: Option<&str>) -> Result<usize> {
    let destination = project.join("usehbn");
    match fs::symlink_metadata(&destination) {
        Ok(_) => {
            return Err(fail(
                "usehbn/ já existe. Nada foi sobrescrito. Use usehbn verificar.",
            ));
        }
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => (),
        Err(e) => return Err(e.into()),
    }
    let bundle = fetch(custom, expected)?;
    install_bundle(project, bundle)
}

fn install_bundle(project: &Path, bundle: Bundle) -> Result<usize> {
    // A chave fixa é a fronteira de autenticação; nenhum caminho de produção
    // aceita chave ou verificador injetado.
    crypto::check_sha256(&bundle.zip, &bundle.expected)?;
    crypto::verify_signature(&bundle.zip, &bundle.sig, "usehbn-pacote")?;
    install_verified(project, bundle)?;
    // Reabra o recibo copiado pelo mesmo caminho público usado por
    // `usehbn verificar`, inclusive SHA e assinatura. Uma falha desfaz a
    // pasta que esta chamada acabou de criar.
    let destination = project.join("usehbn");
    match verify(&destination) {
        Ok(count) => Ok(count),
        Err(error) => {
            if fs::remove_dir_all(&destination).is_err() {
                return Err(fail(
                    "Instalação incompleta; não foi possível limpar usehbn/. Confira a pasta antes de tentar novamente.",
                ));
            }
            Err(error)
        }
    }
}

// Recebe somente um pacote já autenticado por install_bundle. Os testes
// sintéticos exercitam esta parte sem precisar da chave privada do titular.
fn install_verified(project: &Path, bundle: Bundle) -> Result<usize> {
    // tempfile cria pasta privada; o conteúdo do pacote nunca vira comando.
    let stage = tempfile::Builder::new()
        .prefix(".usehbn-preparo-")
        .tempdir_in(project)?;
    archive::extract_verified(&bundle.zip, stage.path())?;
    archive::verify_against_archive(&bundle.zip, stage.path())?;
    require_entry_documents(stage.path())?;
    let receipt = stage.path().join(".usehbn-recibo");
    fs::create_dir(&receipt)?;
    write_new(&receipt.join("pacote.zip"), &bundle.zip)?;
    write_new(&receipt.join("pacote.zip.sig"), &bundle.sig)?;
    write_new(&receipt.join("sha256.txt"), bundle.expected.as_bytes())?;
    if let Some((sums, sig)) = bundle.sums {
        write_new(&receipt.join("SHA256SUMS"), &sums)?;
        write_new(&receipt.join("SHA256SUMS.sig"), &sig)?;
    }
    write_new(&stage.path().join("INICIO.md"), START.as_bytes())?;
    let count = verify_installed_files(stage.path(), &bundle.zip)?;
    // create_dir é a reserva exclusiva do nome: jamais renomear por cima de uma pasta existente.
    let destination = project.join("usehbn");
    fs::create_dir(&destination)
        .map_err(|_| fail("Não foi possível criar usehbn/: destino existente ou sem permissão."))?;
    let committed = (|| -> Result<()> {
        copy_new_tree(stage.path(), &destination)?;
        verify_installed_files(&destination, &bundle.zip)?;
        Ok(())
    })();
    if let Err(error) = committed {
        // A pasta foi criada por esta chamada. Não há substituição de instalação anterior.
        if fs::remove_dir_all(&destination).is_err() {
            return Err(fail(
                "Instalação incompleta; não foi possível limpar usehbn/. Confira a pasta antes de tentar novamente.",
            ));
        }
        return Err(error);
    }
    Ok(count)
}

fn require_entry_documents(root: &Path) -> Result<()> {
    for relative in ENTRY_DOCUMENTS {
        let metadata = fs::symlink_metadata(root.join(relative))?;
        reject_reparse(&metadata)?;
        if !metadata.file_type().is_file() {
            return Err(fail(
                "Pacote não contém os documentos usados por INICIO.md.",
            ));
        }
    }
    Ok(())
}

fn copy_new_tree(source: &Path, destination: &Path) -> Result<()> {
    for entry in fs::read_dir(source)? {
        let entry = entry?;
        let kind = entry.file_type()?;
        let target = destination.join(entry.file_name());
        if kind.is_dir() {
            fs::create_dir(&target)?;
            copy_new_tree(&entry.path(), &target)?;
        } else if kind.is_file() {
            let mut input = File::open(entry.path())?;
            let mut output = OpenOptions::new()
                .write(true)
                .create_new(true)
                .open(target)?;
            std::io::copy(&mut input, &mut output)?;
            output.sync_all()?;
        } else {
            return Err(fail("Tipo de arquivo inesperado no preparo."));
        }
    }
    Ok(())
}

pub fn verify(root: &Path) -> Result<usize> {
    require_directory(root)?;
    let receipt = root.join(".usehbn-recibo");
    require_directory(&receipt)?;
    let mut names = Vec::new();
    for entry in fs::read_dir(&receipt)? {
        let entry = entry?;
        if !entry.file_type()?.is_file() {
            return Err(fail("Tipo inesperado no recibo."));
        }
        names.push(
            entry
                .file_name()
                .into_string()
                .map_err(|_| fail("Nome inválido no recibo."))?,
        );
    }
    names.sort();
    let basic = vec!["pacote.zip", "pacote.zip.sig", "sha256.txt"];
    let full = vec![
        "SHA256SUMS",
        "SHA256SUMS.sig",
        "pacote.zip",
        "pacote.zip.sig",
        "sha256.txt",
    ];
    if names != basic && names != full {
        return Err(fail("Recibo incompleto ou contém arquivos extras."));
    }
    let zip = read_regular(&receipt.join("pacote.zip"), MAX_ZIP)?;
    let sig = read_regular(&receipt.join("pacote.zip.sig"), MAX_SIGNATURE)?;
    let hash = read_regular(&receipt.join("sha256.txt"), 64)?;
    let expected = crypto::normalize_hash(std::str::from_utf8(&hash)?)?;
    crypto::check_sha256(&zip, &expected)?;
    crypto::verify_signature(&zip, &sig, "usehbn-pacote")?;
    if names == full {
        let sums = read_regular(&receipt.join("SHA256SUMS"), MAX_METADATA)?;
        let sig = read_regular(&receipt.join("SHA256SUMS.sig"), MAX_SIGNATURE)?;
        crypto::verify_signature(&sums, &sig, "usehbn-binarios")?;
        if crypto::package_hash(&sums)? != expected {
            return Err(fail("Recibo diverge de SHA256SUMS assinado."));
        }
    }
    verify_installed_files(root, &zip)
}

// Mesma conferência de conteúdo da CLI, após a autenticação do ZIP pelo
// chamador. O INICIO.md gerado permanece conferido byte a byte.
fn verify_installed_files(root: &Path, zip: &[u8]) -> Result<usize> {
    require_entry_documents(root)?;
    if read_regular(&root.join("INICIO.md"), MAX_METADATA)? != START.as_bytes() {
        return Err(fail(
            "INICIO.md foi alterado ou pertence a outra versão do instalador.",
        ));
    }
    archive::verify_against_archive(zip, root)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::{collections::BTreeSet, io::Cursor};
    use zip::{CompressionMethod, ZipWriter, write::SimpleFileOptions};

    fn synthetic_bundle(extra_documents: &[(&str, &[u8])]) -> Bundle {
        let mut documents: Vec<(&str, &[u8])> = vec![
            ("LICENSE", b"licenca sintetica"),
            (
                "versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md",
                b"regra sintetica",
            ),
            (
                "versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md",
                b"estado sintetico",
            ),
        ];
        documents.extend_from_slice(extra_documents);
        let manifest = documents
            .iter()
            .map(|(name, bytes)| format!("{}  {name}\n", crypto::sha256(bytes)))
            .collect::<Vec<_>>()
            .join("");
        let mut writer = ZipWriter::new(Cursor::new(Vec::new()));
        let options = SimpleFileOptions::default().compression_method(CompressionMethod::Stored);
        for (name, bytes) in documents {
            writer.start_file(name, options).unwrap();
            writer.write_all(bytes).unwrap();
        }
        writer
            .start_file("versao_4_0_0/MANIFESTO-SHA256.txt", options)
            .unwrap();
        writer.write_all(manifest.as_bytes()).unwrap();
        let zip = writer.finish().unwrap().into_inner();
        Bundle {
            expected: crypto::sha256(&zip),
            zip,
            sig: b"assinatura sintetica, nao autentica".to_vec(),
            sums: None,
        }
    }

    fn project() -> tempfile::TempDir {
        let parent = Path::new(env!("CARGO_MANIFEST_DIR")).join(".build");
        fs::create_dir_all(&parent).unwrap();
        tempfile::tempdir_in(parent).unwrap()
    }

    #[test]
    fn synthetic_package_installs_and_passes_local_verification() {
        let project = project();
        let bundle = synthetic_bundle(&[(
            "versao_4_0_0/06-arvores/estavel/README.md",
            b"arvore estavel sintetica",
        )]);
        let zip = bundle.zip.clone();
        assert_eq!(install_verified(project.path(), bundle).unwrap(), 4);
        let installed = project.path().join("usehbn");
        assert_eq!(
            fs::read(installed.join("INICIO.md")).unwrap(),
            START.as_bytes()
        );
        assert_eq!(verify_installed_files(&installed, &zip).unwrap(), 4);
        fs::write(installed.join("INICIO.md"), b"alterado").unwrap();
        assert!(verify_installed_files(&installed, &zip).is_err());
    }

    #[test]
    fn synthetic_package_without_stable_readme_is_rejected_without_installation() {
        let project = project();
        assert!(install_verified(project.path(), synthetic_bundle(&[])).is_err());
        assert!(!project.path().join("usehbn").exists());
        assert_eq!(fs::read_dir(project.path()).unwrap().count(), 0);
    }

    #[test]
    fn old_installer_documents_do_not_replace_stable_readme() {
        let project = project();
        let bundle = synthetic_bundle(&[
            ("versao_4_0_0/07-instalador/README.md", b"readme antigo"),
            (
                "versao_4_0_0/07-instalador/docs/DECISOES-TECNICAS.md",
                b"decisoes antigas",
            ),
        ]);
        assert!(install_verified(project.path(), bundle).is_err());
        assert!(!project.path().join("usehbn").exists());
        assert_eq!(fs::read_dir(project.path()).unwrap().count(), 0);
    }

    #[test]
    fn every_relative_start_link_matches_a_required_document() {
        let mut linked = BTreeSet::new();
        for fragment in START.split("](").skip(1) {
            let destination = fragment.split(')').next().unwrap();
            if destination.starts_with("https://")
                || destination.starts_with("http://")
                || destination.starts_with('#')
            {
                continue;
            }
            let path = destination.split('#').next().unwrap();
            assert!(ENTRY_DOCUMENTS.contains(&path), "link inesperado: {path}");
            linked.insert(path);
        }
        for required in ENTRY_DOCUMENTS {
            // O contrato do INICIO.md cita a NOTA pelo nome, como arquivo da
            // mesma pasta do r17, sem link Markdown próprio.
            assert!(
                linked.contains(required)
                    || (required.ends_with("NOTA-DE-ESTADO.md")
                        && START.contains("NOTA-DE-ESTADO.md da mesma pasta")),
                "documento sem referência no INICIO.md: {required}"
            );
        }
        // INICIO.en.md é texto de referência, ainda não instalado. Seu README
        // inglês precisa entrar em ENTRY_DOCUMENTS antes de instalar esse texto.
        let english = include_str!("../assets/INICIO.en.md");
        let english_readme = "versao_4_0_0/06-arvores/estavel/README.en.md";
        let mut english_linked = BTreeSet::new();
        for fragment in english.split("](").skip(1) {
            let destination = fragment.split(')').next().unwrap();
            if destination.starts_with("https://")
                || destination.starts_with("http://")
                || destination.starts_with('#')
            {
                continue;
            }
            let path = destination.split('#').next().unwrap();
            assert!(
                ENTRY_DOCUMENTS.contains(&path) || path == english_readme,
                "link inesperado no INICIO.en.md: {path}"
            );
            english_linked.insert(path);
        }
        assert!(english_linked.contains(english_readme));
    }

    #[test]
    fn existing_destination_is_preserved_before_network() {
        let project = project();
        fs::create_dir(project.path().join("usehbn")).unwrap();
        fs::write(project.path().join("usehbn/preserve"), b"original").unwrap();
        assert!(install(project.path(), None, None).is_err());
        assert_eq!(
            fs::read(project.path().join("usehbn/preserve")).unwrap(),
            b"original"
        );
    }
    #[test]
    fn invalid_signature_cannot_create_destination() {
        let project = project();
        // Mesmo com hash correto, assinatura ausente recusa antes de interpretar o ZIP.
        let bytes = b"ainda nao interpretado como ZIP";
        let bundle = Bundle {
            zip: bytes.to_vec(),
            sig: vec![],
            expected: crypto::sha256(bytes),
            sums: None,
        };
        assert!(install_bundle(project.path(), bundle).is_err());
        assert!(!project.path().join("usehbn").exists());
        assert_eq!(fs::read_dir(project.path()).unwrap().count(), 0);
    }
}
