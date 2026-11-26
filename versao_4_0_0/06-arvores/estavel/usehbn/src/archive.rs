// SPDX-License-Identifier: AGPL-3.0-only
//! Extração contida e reconferência. Fonte: PLANO-EXUVIA-V4-v3 §5; v4 §§B, D, G.
//! O ZIP preserva a árvore e contém versao_4_0_0/MANIFESTO-SHA256.txt.
//! O chamador autentica o ZIP antes de chamar estas funções.

use crate::{Result, crypto::check_sha256, fail};
use sha2::{Digest, Sha256};
use std::collections::{BTreeMap, BTreeSet};
use std::fs::{self, File, Metadata, OpenOptions};
use std::io::{Cursor, Read, Write};
use std::path::Path;
use zip::ZipArchive;

pub const MAX_ZIP_BYTES: u64 = 64 * 1024 * 1024;
pub const MAX_FILE_BYTES: u64 = 32 * 1024 * 1024;
pub const MAX_TOTAL_BYTES: u64 = 256 * 1024 * 1024;
pub const MAX_ENTRIES: usize = 10_000;
pub const MAX_PATH_BYTES: usize = 240;
const VERSION: &str = "versao_4_0_0";
const MANIFEST_PATH: &str = "versao_4_0_0/MANIFESTO-SHA256.txt";
const RECEIPT: &str = ".usehbn-recibo";

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Kind {
    File,
    Directory,
}

#[derive(Debug)]
struct Entry {
    index: usize,
    name: String,
    kind: Kind,
    size: u64,
}

/// Restrições portáveis: ASCII visível, separador `/`, sem nomes de dispositivos
/// Windows ou ambiguidades que mudariam o destino entre sistemas operacionais.
fn safe_name(name: &str, directory: bool) -> Result<String> {
    if name.is_empty()
        || name.len() > MAX_PATH_BYTES
        || !name.is_ascii()
        || name.bytes().any(|b| b < 32 || b == 127)
        || name.contains(['\\', ':', '<', '>', '"', '|', '?', '*'])
        || name.starts_with('/')
    {
        return Err(fail("caminho do pacote inválido ou não portável"));
    }
    let clean = if directory {
        name.strip_suffix('/').unwrap_or(name)
    } else {
        name
    };
    for component in clean.split('/') {
        if component.is_empty()
            || component == "."
            || component == ".."
            || component.ends_with(['.', ' '])
        {
            return Err(fail("componente de caminho perigoso"));
        }
        let stem = component
            .split('.')
            .next()
            .unwrap_or("")
            .trim_end_matches(' ')
            .to_ascii_uppercase();
        let device = matches!(
            stem.as_str(),
            "CON" | "PRN" | "AUX" | "NUL" | "CLOCK$" | "CONIN$" | "CONOUT$"
        ) || ((stem.starts_with("COM") || stem.starts_with("LPT"))
            && stem.len() == 4
            && stem.as_bytes()[3].is_ascii_digit());
        if device {
            return Err(fail("nome reservado de dispositivo"));
        }
    }
    Ok(clean.to_owned())
}

fn generated_path(name: &str) -> bool {
    name.eq_ignore_ascii_case("INICIO.md")
        || name
            .split('/')
            .next()
            .is_some_and(|first| first.eq_ignore_ascii_case(RECEIPT))
}

/// Registra pais implícitos e recusa colisões de caixa, tipo e arquivo/pasta.
fn register_path(
    tree: &mut BTreeMap<String, (String, Kind)>,
    name: &str,
    kind: Kind,
) -> Result<()> {
    let components: Vec<_> = name.split('/').collect();
    for end in 1..=components.len() {
        let original = components[..end].join("/");
        let key = original.to_ascii_lowercase();
        let node_kind = if end == components.len() {
            kind
        } else {
            Kind::Directory
        };
        if let Some((previous, previous_kind)) = tree.get(&key) {
            if previous != &original || previous_kind != &node_kind {
                return Err(fail("colisão de nomes ou conflito entre arquivo e pasta"));
            }
        } else {
            tree.insert(key, (original, node_kind));
            if tree.len() > MAX_ENTRIES {
                return Err(fail("árvore excede o limite de entradas, incluindo pastas"));
            }
        }
    }
    Ok(())
}

fn open_archive(bytes: &[u8]) -> Result<ZipArchive<Cursor<&[u8]>>> {
    if bytes.len() as u64 > MAX_ZIP_BYTES {
        return Err(fail("ZIP excede o limite de 64 MiB"));
    }
    Ok(ZipArchive::new(Cursor::new(bytes))?)
}

/// Examina TODAS as entradas antes de qualquer escrita. Nunca usa extract().
fn preflight(archive: &mut ZipArchive<Cursor<&[u8]>>) -> Result<Vec<Entry>> {
    if archive.is_empty() || archive.len() > MAX_ENTRIES {
        return Err(fail("quantidade de entradas fora do limite"));
    }
    let mut entries = Vec::with_capacity(archive.len());
    let mut explicit = BTreeSet::new();
    let mut tree = BTreeMap::new();
    let mut total = 0_u64;
    for index in 0..archive.len() {
        let file = archive.by_index(index)?;
        let decoded = file.name()?;
        if file.name_raw() != decoded.as_bytes() {
            return Err(fail("nome ZIP com codificações divergentes"));
        }
        let kind = if file.is_dir() {
            Kind::Directory
        } else {
            Kind::File
        };
        let name = safe_name(&decoded, kind == Kind::Directory)?;
        let mode = file.unix_mode().unwrap_or(0) & 0o170000;
        if file.is_symlink()
            || !matches!(
                (mode, kind),
                (0, _) | (0o100000, Kind::File) | (0o040000, Kind::Directory)
            )
            || file.external_attributes() & 0x0408 != 0
            || file.encrypted()
        {
            return Err(fail("ZIP contém link, tipo especial ou entrada cifrada"));
        }
        if generated_path(&name) {
            return Err(fail("ZIP tenta ocupar arquivo reservado do instalador"));
        }
        if !explicit.insert(name.to_ascii_lowercase()) {
            return Err(fail("ZIP contém entrada duplicada"));
        }
        register_path(&mut tree, &name, kind)?;
        if file.size() > MAX_FILE_BYTES || (kind == Kind::Directory && file.size() != 0) {
            return Err(fail("entrada ZIP excede o limite ou pasta contém dados"));
        }
        total = total
            .checked_add(file.size())
            .ok_or_else(|| fail("tamanho ZIP inválido"))?;
        if total > MAX_TOTAL_BYTES {
            return Err(fail("ZIP expandido excede 256 MiB"));
        }
        entries.push(Entry {
            index,
            name,
            kind,
            size: file.size(),
        });
    }
    if !entries
        .iter()
        .any(|entry| entry.name == MANIFEST_PATH && entry.kind == Kind::File)
    {
        return Err(fail("ZIP deve conter versao_4_0_0/MANIFESTO-SHA256.txt"));
    }
    Ok(entries)
}

fn bounded_read(reader: impl Read, limit: u64) -> Result<Vec<u8>> {
    let mut bytes = Vec::new();
    reader.take(limit + 1).read_to_end(&mut bytes)?;
    if bytes.len() as u64 > limit {
        return Err(fail("dados lidos excedem o limite permitido"));
    }
    Ok(bytes)
}

fn regular_metadata(path: &Path, kind: Kind) -> Result<Metadata> {
    let metadata = fs::symlink_metadata(path)?;
    #[cfg(windows)]
    {
        use std::os::windows::fs::MetadataExt;
        if metadata.file_attributes() & 0x400 != 0 {
            return Err(fail("ponto de redirecionamento recusado"));
        }
    }
    if metadata.file_type().is_symlink()
        || (kind == Kind::Directory && !metadata.is_dir())
        || (kind == Kind::File && !metadata.is_file())
    {
        return Err(fail("link ou tipo de arquivo inesperado na instalação"));
    }
    Ok(metadata)
}

/// O destino é uma pasta vazia e privada criada pelo chamador. Em falha, o
/// chamador remove essa pasta de montagem; nunca publique uma extração parcial.
pub fn extract_verified(bytes: &[u8], destination: &Path) -> Result<()> {
    regular_metadata(destination, Kind::Directory)?;
    if fs::read_dir(destination)?.next().is_some() {
        return Err(fail("a pasta de montagem deve estar vazia"));
    }
    let mut archive = open_archive(bytes)?;
    let entries = preflight(&mut archive)?;
    let mut total = 0_u64;
    for entry in entries {
        let target = destination.join(&entry.name);
        if entry.kind == Kind::Directory {
            fs::create_dir_all(&target)?;
            continue;
        }
        let file = archive.by_index(entry.index)?;
        let content = bounded_read(file, MAX_FILE_BYTES.min(MAX_TOTAL_BYTES - total))?;
        if content.len() as u64 != entry.size {
            return Err(fail("tamanho real difere do declarado no ZIP"));
        }
        total += content.len() as u64;
        if let Some(parent) = target.parent() {
            fs::create_dir_all(parent)?;
        }
        let mut output = OpenOptions::new()
            .write(true)
            .create_new(true)
            .open(&target)?;
        // Os bits executáveis, dono e permissões do pacote nunca são restaurados.
        output.write_all(&content)?;
    }
    verify_installation(destination)?;
    Ok(())
}

fn manifest_excluded(name: &str) -> bool {
    name == MANIFEST_PATH || name == "versao_4_0_0/EXUVIA-AUTORIZADA.md" || name.ends_with(".sig")
}

fn parse_manifest(bytes: &[u8]) -> Result<BTreeMap<String, String>> {
    let text = std::str::from_utf8(bytes)?;
    let mut raw = Vec::new();
    for line in text.lines().filter(|line| !line.is_empty()) {
        if line.len() < 67 || !line.is_ascii() {
            return Err(fail("linha inválida no manifesto SHA256"));
        }
        let hash = &line[..64];
        if !hash.bytes().all(|b| b.is_ascii_hexdigit()) || !matches!(&line[64..66], "  " | " *") {
            return Err(fail("manifesto deve usar formato SHA256SUMS"));
        }
        raw.push((safe_name(&line[66..], false)?, hash.to_ascii_lowercase()));
        if raw.len() > MAX_ENTRIES {
            return Err(fail("manifesto excede o limite de entradas"));
        }
    }
    if raw.is_empty() {
        return Err(fail("manifesto vazio"));
    }
    // Um caminho prefixado seleciona o modo raiz. Sem ele, todos são relativos
    // à versão. Não tentamos caminhos alternativos para fazer um hash passar.
    let root_relative = raw
        .iter()
        .any(|(name, _)| name.starts_with("versao_4_0_0/"));
    let mut hashes = BTreeMap::new();
    let mut tree = BTreeMap::new();
    for (name, hash) in raw {
        let name = if root_relative {
            name
        } else {
            format!("{VERSION}/{name}")
        };
        safe_name(&name, false)?;
        if generated_path(&name) || manifest_excluded(&name) {
            return Err(fail(
                "manifesto inclui arquivo reservado ou excluído pelo plano",
            ));
        }
        register_path(&mut tree, &name, Kind::File)?;
        if hashes.insert(name, hash).is_some() {
            return Err(fail("manifesto contém caminho duplicado"));
        }
    }
    Ok(hashes)
}

fn scan_installation(root: &Path) -> Result<BTreeMap<String, Kind>> {
    regular_metadata(root, Kind::Directory)?;
    let mut pending = vec![String::new()];
    let mut found = BTreeMap::new();
    let mut portable = BTreeMap::new();
    let mut total = 0_u64;
    while let Some(relative) = pending.pop() {
        for item in fs::read_dir(root.join(&relative))? {
            let item = item?;
            let component = item
                .file_name()
                .into_string()
                .map_err(|_| fail("nome local inválido"))?;
            let name = if relative.is_empty() {
                component
            } else {
                format!("{relative}/{component}")
            };
            let metadata = fs::symlink_metadata(item.path())?;
            let kind = if metadata.is_dir() {
                Kind::Directory
            } else {
                Kind::File
            };
            regular_metadata(&item.path(), kind)?;
            safe_name(&name, kind == Kind::Directory)?;
            register_path(&mut portable, &name, kind)?;
            if name == RECEIPT {
                if kind != Kind::Directory {
                    return Err(fail("recibo do instalador deve ser uma pasta"));
                }
                continue;
            }
            if name == "INICIO.md" {
                if kind != Kind::File {
                    return Err(fail("INICIO.md deve ser um arquivo"));
                }
                continue;
            }
            if kind == Kind::Directory {
                pending.push(name.clone());
            } else {
                if metadata.len() > MAX_FILE_BYTES {
                    return Err(fail("arquivo instalado excede 32 MiB"));
                }
                total = total
                    .checked_add(metadata.len())
                    .ok_or_else(|| fail("tamanho local inválido"))?;
                if total > MAX_TOTAL_BYTES {
                    return Err(fail("instalação excede 256 MiB"));
                }
            }
            found.insert(name, kind);
            if found.len() > MAX_ENTRIES {
                return Err(fail("instalação excede o limite de entradas"));
            }
        }
    }
    Ok(found)
}

fn hash_file(path: &Path) -> Result<String> {
    regular_metadata(path, Kind::File)?;
    let mut file = File::open(path)?.take(MAX_FILE_BYTES + 1);
    let mut hash = Sha256::new();
    let mut total = 0_u64;
    let mut buffer = [0_u8; 16 * 1024];
    loop {
        let count = file.read(&mut buffer)?;
        if count == 0 {
            break;
        }
        total += count as u64;
        if total > MAX_FILE_BYTES {
            return Err(fail("arquivo cresceu além do limite"));
        }
        hash.update(&buffer[..count]);
    }
    Ok(format!("{:x}", hash.finalize()))
}

/// Confere o manifesto e a cobertura dos arquivos. Não autentica o manifesto
/// sozinho: na CLI, use verify_against_archive com o ZIP já reautenticado.
pub fn verify_installation(root: &Path) -> Result<usize> {
    let files = scan_installation(root)?;
    if files.get(MANIFEST_PATH) != Some(&Kind::File) {
        return Err(fail("manifesto canônico ausente"));
    }
    let manifest = bounded_read(File::open(root.join(MANIFEST_PATH))?, MAX_FILE_BYTES)?;
    let expected = parse_manifest(&manifest)?;
    for (name, kind) in &files {
        if *kind == Kind::File && !manifest_excluded(name) && !expected.contains_key(name) {
            return Err(fail(format!("arquivo sem cobertura no manifesto: {name}")));
        }
    }
    for (name, hash) in &expected {
        if files.get(name) != Some(&Kind::File) {
            return Err(fail(format!("arquivo do manifesto ausente: {name}")));
        }
        if hash_file(&root.join(name))? != *hash {
            return Err(fail(format!("SHA256 diverge do manifesto: {name}")));
        }
    }
    Ok(expected.len())
}

/// Reconcilia TODO o pacote assinado com o disco, inclusive manifesto,
/// autorização e .sig. Assim, adulterar conteúdo e manifesto juntos não basta.
pub fn verify_against_archive(bytes: &[u8], root: &Path) -> Result<usize> {
    let mut archive = open_archive(bytes)?;
    let entries = preflight(&mut archive)?;
    let actual = scan_installation(root)?;
    let mut expected_tree = BTreeMap::new();
    let mut total = 0_u64;
    for entry in &entries {
        register_path(&mut expected_tree, &entry.name, entry.kind)?;
        if actual.get(&entry.name) != Some(&entry.kind) {
            return Err(fail(format!(
                "entrada instalada ausente ou com tipo alterado: {}",
                entry.name
            )));
        }
        if entry.kind == Kind::File {
            let original = bounded_read(
                archive.by_index(entry.index)?,
                MAX_FILE_BYTES.min(MAX_TOTAL_BYTES - total),
            )?;
            if original.len() as u64 != entry.size {
                return Err(fail("tamanho real difere do declarado no ZIP"));
            }
            total += original.len() as u64;
            check_sha256(&original, &hash_file(&root.join(&entry.name))?)?;
        }
    }
    let expected: BTreeMap<_, _> = expected_tree.into_values().collect();
    if expected != actual {
        return Err(fail(
            "instalação contém entradas diferentes do pacote assinado",
        ));
    }
    verify_installation(root)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::crypto::sha256;
    use std::path::PathBuf;
    use std::sync::atomic::{AtomicUsize, Ordering};
    use zip::write::SimpleFileOptions;
    use zip::{CompressionMethod, ZipWriter};

    struct TestDirectory(PathBuf);
    impl TestDirectory {
        fn new() -> Self {
            static SEQUENCE: AtomicUsize = AtomicUsize::new(0);
            let path = Path::new("target").join("test-arquivo").join(format!(
                "{}-{}",
                std::process::id(),
                SEQUENCE.fetch_add(1, Ordering::Relaxed)
            ));
            fs::create_dir_all(&path).unwrap();
            Self(path)
        }
        fn empty(&self) -> bool {
            fs::read_dir(&self.0).unwrap().next().is_none()
        }
    }
    impl Drop for TestDirectory {
        fn drop(&mut self) {
            let _ = fs::remove_dir_all(&self.0);
        }
    }

    fn zip(entries: &[(&str, &[u8])]) -> Vec<u8> {
        let mut writer = ZipWriter::new(Cursor::new(Vec::new()));
        let options = SimpleFileOptions::default().compression_method(CompressionMethod::Stored);
        for (name, data) in entries {
            writer.start_file(*name, options).unwrap();
            writer.write_all(data).unwrap();
        }
        writer.finish().unwrap().into_inner()
    }

    fn package(relative: bool) -> Vec<u8> {
        let path = if relative {
            "README.md"
        } else {
            "versao_4_0_0/README.md"
        };
        let manifest = format!("{}  {path}\n", sha256(b"conteudo"));
        zip(&[
            ("versao_4_0_0/README.md", b"conteudo"),
            (MANIFEST_PATH, manifest.as_bytes()),
        ])
    }

    #[test]
    fn valid_package_and_both_unambiguous_manifest_bases() {
        for relative in [false, true] {
            let directory = TestDirectory::new();
            let bytes = package(relative);
            extract_verified(&bytes, &directory.0).unwrap();
            assert_eq!(verify_against_archive(&bytes, &directory.0).unwrap(), 1);
        }
    }

    #[test]
    fn dangerous_names_are_rejected_before_any_write() {
        for name in [
            "../escape",
            "/absolute",
            "C:/drive",
            "a\\b",
            "a/../b",
            "a//b",
            "CON.txt",
            "CON .txt",
            "CONIN$",
            "a/aux",
            "trail.",
            "trail ",
            "ação.md",
            "a\0b",
            "a\nb",
            "inicio.MD",
            ".USEHBN-RECIBO/data",
        ] {
            let directory = TestDirectory::new();
            let bytes = zip(&[
                ("first-safe", b"not written"),
                (name, b"bad"),
                (MANIFEST_PATH, b"unused"),
            ]);
            assert!(extract_verified(&bytes, &directory.0).is_err(), "{name:?}");
            assert!(directory.empty(), "preflight wrote data for {name:?}");
        }
    }

    #[test]
    fn collision_and_parent_file_are_rejected_before_write() {
        for pair in [
            ("readme", "README"),
            ("A/file", "a/other"),
            ("a", "a/child"),
            ("a/child", "a"),
        ] {
            let directory = TestDirectory::new();
            let bytes = zip(&[(pair.0, b"x"), (pair.1, b"y"), (MANIFEST_PATH, b"unused")]);
            assert!(extract_verified(&bytes, &directory.0).is_err());
            assert!(directory.empty());
        }
    }

    #[test]
    fn zip_symlink_is_rejected_before_any_write() {
        let directory = TestDirectory::new();
        let mut writer = ZipWriter::new(Cursor::new(Vec::new()));
        let options = SimpleFileOptions::default().compression_method(CompressionMethod::Stored);
        writer.start_file("first-safe", options).unwrap();
        writer.write_all(b"not written").unwrap();
        writer.add_symlink("link", "../outside", options).unwrap();
        writer.start_file(MANIFEST_PATH, options).unwrap();
        writer.write_all(b"unused").unwrap();
        let bytes = writer.finish().unwrap().into_inner();
        assert!(extract_verified(&bytes, &directory.0).is_err());
        assert!(directory.empty());
    }

    #[test]
    fn oversized_declared_file_and_real_reader_limit_are_refused() {
        let directory = TestDirectory::new();
        let mut bytes = package(false);
        let central = bytes
            .windows(4)
            .position(|window| window == b"PK\x01\x02")
            .unwrap();
        bytes[central + 24..central + 28]
            .copy_from_slice(&((MAX_FILE_BYTES + 1) as u32).to_le_bytes());
        assert!(extract_verified(&bytes, &directory.0).is_err());
        assert!(directory.empty());
        assert!(bounded_read(Cursor::new([0_u8; 17]), 16).is_err());
        assert_eq!(bounded_read(Cursor::new([0_u8; 16]), 16).unwrap().len(), 16);
    }

    #[test]
    fn changed_missing_and_extra_files_are_detected() {
        let directory = TestDirectory::new();
        let bytes = package(false);
        extract_verified(&bytes, &directory.0).unwrap();
        let file = directory.0.join("versao_4_0_0/README.md");
        fs::write(&file, b"changed").unwrap();
        assert!(verify_installation(&directory.0).is_err());
        fs::write(&file, b"conteudo").unwrap();
        let extra = directory.0.join("unexpected");
        fs::write(&extra, b"extra").unwrap();
        assert!(verify_installation(&directory.0).is_err());
        fs::remove_file(extra).unwrap();
        fs::remove_file(file).unwrap();
        assert!(verify_installation(&directory.0).is_err());
    }

    #[test]
    fn changing_manifest_and_content_together_cannot_match_authenticated_archive() {
        let directory = TestDirectory::new();
        let bytes = package(false);
        extract_verified(&bytes, &directory.0).unwrap();
        fs::write(directory.0.join("versao_4_0_0/README.md"), b"changed").unwrap();
        fs::write(
            directory.0.join(MANIFEST_PATH),
            format!("{}  versao_4_0_0/README.md\n", sha256(b"changed")),
        )
        .unwrap();
        assert_eq!(verify_installation(&directory.0).unwrap(), 1);
        assert!(verify_against_archive(&bytes, &directory.0).is_err());
    }

    #[test]
    fn archive_comparison_covers_manifest_exclusions_and_empty_directories() {
        let directory = TestDirectory::new();
        let bytes = package(false);
        extract_verified(&bytes, &directory.0).unwrap();
        fs::write(directory.0.join("versao_4_0_0/unexpected.sig"), b"extra").unwrap();
        assert_eq!(verify_installation(&directory.0).unwrap(), 1);
        assert!(verify_against_archive(&bytes, &directory.0).is_err());
        fs::remove_file(directory.0.join("versao_4_0_0/unexpected.sig")).unwrap();
        fs::create_dir(directory.0.join("extra-empty-directory")).unwrap();
        assert!(verify_against_archive(&bytes, &directory.0).is_err());
    }

    #[test]
    fn only_installer_generated_root_paths_are_exempt() {
        let directory = TestDirectory::new();
        let bytes = package(false);
        extract_verified(&bytes, &directory.0).unwrap();
        fs::write(directory.0.join("INICIO.md"), b"next step").unwrap();
        fs::create_dir(directory.0.join(RECEIPT)).unwrap();
        fs::write(directory.0.join(RECEIPT).join("pacote.zip"), &bytes).unwrap();
        assert_eq!(verify_against_archive(&bytes, &directory.0).unwrap(), 1);
        fs::write(directory.0.join("versao_4_0_0/INICIO.md"), b"extra").unwrap();
        assert!(verify_against_archive(&bytes, &directory.0).is_err());
    }

    #[test]
    fn manifest_rejects_duplicates_exclusions_and_unsafe_paths() {
        let hash = sha256(b"data");
        for paths in [
            ["README.md", "README.md"],
            ["README.md", "../escape"],
            ["README.md", "MANIFESTO-SHA256.txt"],
            ["README.md", "a.sig"],
            ["A/file", "a/other"],
        ] {
            let text = format!("{hash}  {}\n{hash}  {}\n", paths[0], paths[1]);
            assert!(parse_manifest(text.as_bytes()).is_err());
        }
        assert!(parse_manifest(b"").is_err());
    }

    #[cfg(unix)]
    #[test]
    fn local_symlink_is_not_followed() {
        let directory = TestDirectory::new();
        let bytes = package(false);
        extract_verified(&bytes, &directory.0).unwrap();
        std::os::unix::fs::symlink("README.md", directory.0.join("versao_4_0_0/link")).unwrap();
        assert!(verify_installation(&directory.0).is_err());
    }
}
