// SPDX-License-Identifier: AGPL-3.0-only
//! J2 J1.2(b,c), J1.4; r17 §8. Corrente local, sem autenticação ou âncora.
use crate::Result;
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};
use sha2::{Digest, Sha256};
use std::{
    fs::{self, File, OpenOptions},
    io::{Read, Write},
    path::{Component, Path, PathBuf},
};

pub const ZERO: &str = "0000000000000000000000000000000000000000000000000000000000000000";
pub const UNANCHORED: &str = "corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta";
const MAX_BYTES: u64 = 32 * 1024 * 1024;

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct RecordBody {
    pub quando: String,
    pub quem: String,
    pub familia: String,
    pub ato: String,
    pub texto: String,
    pub alvo: String,
    pub sha256_alvo: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Record {
    pub n: u64,
    pub quando: String,
    pub quem: String,
    pub familia: String,
    pub ato: String,
    pub texto: String,
    pub alvo: Option<String>,
    pub sha256_alvo: Option<String>,
    pub anterior: String,
    pub elo: String,
}

pub fn sha256(bytes: &[u8]) -> String {
    format!("{:x}", Sha256::digest(bytes))
}
fn hash_valid(s: &str) -> bool {
    s.len() == 64
        && s.bytes()
            .all(|c| c.is_ascii_hexdigit() && !c.is_ascii_uppercase())
}

// Python json.dumps(ensure_ascii=False, sort_keys=True), com os espaços padrão.
// O dossiê usa esses bytes; JSON compacto NÃO é compatível com seus elos.
fn canonical(value: &Value) -> String {
    match value {
        Value::Object(map) => {
            let mut keys: Vec<_> = map.keys().collect();
            keys.sort();
            format!(
                "{{{}}}",
                keys.into_iter()
                    .map(|k| format!("{}: {}", json!(k), canonical(&map[k])))
                    .collect::<Vec<_>>()
                    .join(", ")
            )
        }
        Value::Array(xs) => format!(
            "[{}]",
            xs.iter().map(canonical).collect::<Vec<_>>().join(", ")
        ),
        _ => value.to_string(),
    }
}

fn record_hash(record: &Record) -> Result<String> {
    let mut value = serde_json::to_value(record).map_err(|_| "Registro inválido")?;
    value
        .as_object_mut()
        .ok_or("Registro inválido")?
        .remove("elo");
    Ok(sha256(
        format!("{}{}", record.anterior, canonical(&value)).as_bytes(),
    ))
}

/// Confere todos os elos; não confere identidade de quem gravou nem uma âncora externa.
pub fn verify_ledger(text: &str) -> Result<Vec<Record>> {
    let mut out = Vec::new();
    let mut previous = ZERO.to_owned();
    for (index, line) in text.lines().enumerate() {
        if line.is_empty() {
            return Err("Linha vazia no livro".into());
        }
        let row: Record = serde_json::from_str(line).map_err(|_| "Formato inválido no livro")?;
        if row.n != index as u64 + 1
            || row.anterior != previous
            || !hash_valid(&row.elo)
            || record_hash(&row)? != row.elo
        {
            return Err(format!("Corrente divergente no registro {}", index + 1));
        }
        if row
            .sha256_alvo
            .as_deref()
            .is_some_and(|v| !v.is_empty() && !hash_valid(v))
        {
            return Err("Hash de alvo inválido".into());
        }
        previous = row.elo.clone();
        out.push(row);
    }
    Ok(out)
}

fn next_record(rows: &[Record], body: RecordBody) -> Result<Record> {
    if [
        &body.quando,
        &body.quem,
        &body.familia,
        &body.ato,
        &body.texto,
    ]
    .iter()
    .any(|v| v.trim().is_empty())
    {
        return Err("Metadados do registro não podem ficar vazios".into());
    }
    if !body.sha256_alvo.is_empty() && !hash_valid(&body.sha256_alvo) {
        return Err("Hash de alvo inválido".into());
    }
    let mut row = Record {
        n: rows.len() as u64 + 1,
        quando: body.quando,
        quem: body.quem,
        familia: body.familia,
        ato: body.ato,
        texto: body.texto,
        alvo: Some(body.alvo),
        sha256_alvo: Some(body.sha256_alvo),
        anterior: rows.last().map_or(ZERO, |v| &v.elo).into(),
        elo: String::new(),
    };
    row.elo = record_hash(&row)?;
    Ok(row)
}

#[derive(Debug, PartialEq, Eq)]
pub enum Class {
    Fixed,
    AppendOnly,
    NewFile,
}

pub fn classify(relative: &str) -> Result<Class> {
    let parts = safe_parts(relative)?;
    let lower: Vec<_> = parts.iter().map(|s| s.to_ascii_lowercase()).collect();
    let first = lower[0].as_str();
    if first == "revisoes"
        || (first == "entrevistas" && lower.get(1).is_some_and(|v| v == "originais"))
        || (first == "entregas"
            && lower
                .iter()
                .skip(1)
                .any(|v| v.starts_with("aprovado-") || v.starts_with("revisado-")))
    {
        return Ok(Class::Fixed);
    }
    if matches!(first, "decisoes" | "entrevistas") {
        return Ok(if parts.len() == 2 && lower[1].ends_with(".md") {
            Class::AppendOnly
        } else {
            Class::Fixed
        });
    }
    Ok(Class::NewFile)
}

fn safe_parts(relative: &str) -> Result<Vec<&str>> {
    let parts: Vec<_> = relative.split('/').collect();
    if parts.is_empty()
        || parts.iter().any(|p| {
            p.is_empty()
                || p.starts_with('.')
                || p.ends_with('.')
                || !p
                    .bytes()
                    .all(|b| b.is_ascii_alphanumeric() || b"._-".contains(&b))
                || matches!(
                    p.split('.')
                        .next()
                        .unwrap_or("")
                        .to_ascii_uppercase()
                        .as_str(),
                    "CON"
                        | "PRN"
                        | "AUX"
                        | "NUL"
                        | "COM1"
                        | "COM2"
                        | "COM3"
                        | "COM4"
                        | "COM5"
                        | "COM6"
                        | "COM7"
                        | "COM8"
                        | "COM9"
                        | "LPT1"
                        | "LPT2"
                        | "LPT3"
                        | "LPT4"
                        | "LPT5"
                        | "LPT6"
                        | "LPT7"
                        | "LPT8"
                        | "LPT9"
                )
        })
    {
        return Err("Caminho recusado; use nomes relativos simples dentro de hbn".into());
    }
    if parts[0].eq_ignore_ascii_case("hbn") {
        return Err("Caminho já deve ser relativo a hbn".into());
    }
    Ok(parts)
}

// Canonicalizar apenas o pai permite /tmp -> /private/tmp sem seguir um link hbn.
fn root_path(root: &Path) -> Result<PathBuf> {
    if root.file_name().is_none_or(|s| s != "hbn") {
        return Err("A raiz precisa ser a pasta hbn".into());
    }
    let parent = root
        .parent()
        .filter(|p| !p.as_os_str().is_empty())
        .unwrap_or(Path::new("."));
    let canonical_parent = fs::canonicalize(parent).map_err(|_| "Pasta pai de hbn indisponível")?;
    let canonical_root = canonical_parent.join("hbn");
    if fs::symlink_metadata(&canonical_root).is_ok_and(|meta| meta.file_type().is_symlink()) {
        return Err("Link simbólico recusado em hbn/".into());
    }
    Ok(canonical_root)
}

fn check_no_links(root: &Path, path: &Path) -> Result<()> {
    let relative = path.strip_prefix(root).map_err(|_| "Fora de hbn")?;
    let inspect = |current: &Path| -> Result<()> {
        let component = current.strip_prefix(root).map_err(|_| "Fora de hbn")?;
        let display = if component.as_os_str().is_empty() {
            "hbn/".to_owned()
        } else {
            format!("hbn/{}", component.display())
        };
        match fs::symlink_metadata(current) {
            Ok(meta) if meta.file_type().is_symlink() => {
                Err(format!("Link simbólico recusado em {display}"))
            }
            Ok(_) => Ok(()),
            Err(e) if e.kind() == std::io::ErrorKind::NotFound => Ok(()),
            Err(_) => Err("Não foi possível conferir o caminho".into()),
        }
    };
    let mut current = root.to_path_buf();
    inspect(&current)?;
    for c in relative.components() {
        if !matches!(c, Component::Normal(_)) {
            return Err("Caminho com recuo recusado".into());
        }
        current.push(c);
        inspect(&current)?;
    }
    Ok(())
}

fn options() -> OpenOptions {
    let mut o = OpenOptions::new();
    #[cfg(unix)]
    {
        use std::os::unix::fs::OpenOptionsExt;
        o.custom_flags(libc::O_NOFOLLOW).mode(0o600);
    }
    o
}
fn read_bytes(root: &Path, path: &Path) -> Result<Vec<u8>> {
    check_no_links(root, path)?;
    let file = options()
        .read(true)
        .open(path)
        .map_err(|_| "Não foi possível ler arquivo")?;
    let metadata = file.metadata().map_err(|_| "Arquivo indisponível")?;
    if !metadata.is_file() || metadata.len() > MAX_BYTES {
        return Err("Arquivo não regular ou maior que 32 MiB".into());
    }
    let mut bytes = Vec::new();
    file.take(MAX_BYTES + 1)
        .read_to_end(&mut bytes)
        .map_err(|_| "Falha de leitura")?;
    if bytes.len() as u64 > MAX_BYTES {
        return Err("Arquivo maior que 32 MiB".into());
    }
    Ok(bytes)
}

#[derive(Clone, Debug)]
pub struct Store {
    root: PathBuf,
}

impl Store {
    pub fn open(root: &Path) -> Result<Self> {
        let root = root_path(root)?;
        check_no_links(&root, &root)?;
        if !root.is_dir() {
            return Err("Pasta hbn inexistente".into());
        }
        Ok(Self { root })
    }
    pub fn init(root: &Path) -> Result<Self> {
        let root = root_path(root)?;
        check_no_links(&root, &root)?;
        if !root.exists() {
            fs::create_dir(&root).map_err(|_| "Não foi possível criar hbn")?;
        }
        Self::open(&root)
    }
    fn path(&self, relative: &str) -> Result<PathBuf> {
        safe_parts(relative)?;
        let path = self.root.join(relative);
        check_no_links(&self.root, &path)?;
        Ok(path)
    }
    pub fn read(&self, relative: &str) -> Result<String> {
        String::from_utf8(read_bytes(&self.root, &self.path(relative)?)?)
            .map_err(|_| "Arquivo precisa ser UTF-8".into())
    }
    fn lock(&self) -> Result<File> {
        let path = self.root.join(".livro-razao.lock");
        check_no_links(&self.root, &path)?;
        let file = options()
            .read(true)
            .write(true)
            .create(true)
            .truncate(false)
            .open(path)
            .map_err(|_| "Falha ao abrir trava")?;
        if !file.metadata().map_err(|_| "Trava indisponível")?.is_file() {
            return Err("Trava não regular".into());
        }
        file.try_lock()
            .map_err(|_| "Livro ocupado; nenhuma gravação feita".to_string())?;
        Ok(file)
    }
    fn ledger_text(&self) -> Result<String> {
        let path = self.root.join("livro-razao.jsonl");
        check_no_links(&self.root, &path)?;
        if !path.exists() {
            return Ok(String::new());
        }
        String::from_utf8(read_bytes(&self.root, &path)?)
            .map_err(|_| "Livro precisa ser UTF-8".into())
    }
    pub fn verify(&self) -> Result<Vec<Record>> {
        verify_ledger(&self.ledger_text()?)
    }
    pub fn head(&self) -> Result<String> {
        Ok(self.verify()?.last().map_or(ZERO, |v| &v.elo).into())
    }
    fn checked(&self, expected: &str) -> Result<(String, Vec<Record>)> {
        let text = self.ledger_text()?;
        let rows = verify_ledger(&text)?;
        if rows.last().map_or(ZERO, |v| &v.elo) != expected {
            return Err("Último elo mudou; releia antes de gravar".into());
        }
        Ok((text, rows))
    }
    fn atomic(&self, path: &Path, content: &[u8]) -> Result<()> {
        check_no_links(&self.root, path)?;
        let parent = path.parent().ok_or("Destino sem pasta")?;
        let mut temp = tempfile::NamedTempFile::new_in(parent)
            .map_err(|_| "Falha ao criar gravação temporária")?;
        temp.write_all(content)
            .map_err(|_| "Falha ao gravar temporário")?;
        temp.as_file()
            .sync_all()
            .map_err(|_| "Falha ao sincronizar temporário")?;
        check_no_links(&self.root, path)?;
        temp.persist(path).map_err(|_| "Falha na troca atômica")?;
        #[cfg(unix)]
        File::open(parent)
            .and_then(|f| f.sync_all())
            .map_err(|_| "Falha ao sincronizar diretório; confira o disco")?;
        Ok(())
    }
    fn parents(&self, path: &Path) -> Result<()> {
        let relative = path.strip_prefix(&self.root).map_err(|_| "Fora de hbn")?;
        let mut current = self.root.clone();
        for c in relative.parent().ok_or("Sem pasta")?.components() {
            current.push(c);
            check_no_links(&self.root, &current)?;
            if !current.exists() {
                fs::create_dir(&current).map_err(|_| "Falha ao criar pasta")?;
            }
            if !current.is_dir() {
                return Err("Componente não é pasta".into());
            }
        }
        Ok(())
    }
    fn write_inner(
        &self,
        relative: &str,
        content: &[u8],
        expected_previous: Option<&str>,
    ) -> Result<String> {
        let path = self.path(relative)?;
        if relative.eq_ignore_ascii_case("livro-razao.jsonl") {
            return Err("Livro só muda pela operação de registro".into());
        }
        if content.len() as u64 > MAX_BYTES {
            return Err("Arquivo maior que 32 MiB".into());
        }
        if path.exists() {
            if classify(relative)? != Class::AppendOnly {
                return Err("Arquivo já existe; use uma versão em arquivo novo".into());
            }
            let before = read_bytes(&self.root, &path)?;
            if expected_previous != Some(sha256(&before).as_str()) {
                return Err("Acréscimo exige hash anterior correto".into());
            }
            if !content.starts_with(&before) || content.len() <= before.len() {
                return Err("Acréscimo precisa preservar todo o começo".into());
            }
            self.atomic(&path, content)?;
        } else {
            if expected_previous.is_some() {
                return Err("Hash anterior informado para arquivo inexistente".into());
            }
            self.parents(&path)?;
            check_no_links(&self.root, &path)?;
            let mut file = options()
                .write(true)
                .create_new(true)
                .open(&path)
                .map_err(|_| "Criação exclusiva recusada")?;
            file.write_all(content)
                .and_then(|_| file.sync_all())
                .map_err(|_| "Falha de gravação; arquivo preservado para inspeção")?;
        }
        Ok(sha256(content))
    }
    pub fn write(
        &self,
        relative: &str,
        content: &[u8],
        expected_previous: Option<&str>,
    ) -> Result<String> {
        let _lock = self.lock()?;
        self.verify()?;
        self.write_inner(relative, content, expected_previous)
    }
    fn publish_rows(&self, before: &str, rows: &[Record]) -> Result<()> {
        let mut text = before.to_owned();
        if !text.is_empty() && !text.ends_with('\n') {
            text.push('\n');
        }
        for row in rows {
            text.push_str(&canonical(
                &serde_json::to_value(row).map_err(|_| "Registro inválido")?,
            ));
            text.push('\n');
        }
        if text.len() as u64 > MAX_BYTES {
            return Err("Livro ultrapassaria 32 MiB; nenhuma troca feita".into());
        }
        self.atomic(&self.root.join("livro-razao.jsonl"), text.as_bytes())
    }
    pub fn append_record(&self, body: RecordBody, expected_head: &str) -> Result<Record> {
        let _lock = self.lock()?;
        let (before, rows) = self.checked(expected_head)?;
        if !body.alvo.is_empty() {
            let rel = body
                .alvo
                .strip_prefix("hbn/")
                .ok_or("Alvo precisa começar com hbn/")?;
            if sha256(&read_bytes(&self.root, &self.path(rel)?)?) != body.sha256_alvo {
                return Err("Hash do alvo diverge do disco".into());
            }
        }
        let row = next_record(&rows, body)?;
        self.publish_rows(&before, std::slice::from_ref(&row))?;
        Ok(row)
    }
    pub fn record_file(
        &self,
        relative: &str,
        content: &[u8],
        mut body: RecordBody,
        expected_head: &str,
    ) -> Result<Record> {
        let _lock = self.lock()?;
        let (before, rows) = self.checked(expected_head)?;
        body.alvo = format!("hbn/{relative}");
        body.sha256_alvo = sha256(content);
        let row = next_record(&rows, body)?;
        self.write_inner(relative, content, None)?;
        self.publish_rows(&before, std::slice::from_ref(&row))
            .map_err(|e| format!("{e}; arquivo preservado, registro não confirmado"))?;
        Ok(row)
    }
    fn prompt_paths(&self, cycle: &str, families: &[String]) -> Result<Vec<String>> {
        if safe_parts(cycle)?.len() != 1 || families.len() < 2 {
            return Err("Ciclo simples e ao menos duas famílias são necessários".into());
        }
        let mut unique = std::collections::BTreeSet::new();
        let mut paths = Vec::new();
        let directory = self.path(&format!("revisoes/{cycle}"))?;
        let mut used = Vec::new();
        if directory.exists() {
            for entry in fs::read_dir(&directory).map_err(|_| "Falha ao ler pedidos anteriores")? {
                let entry = entry.map_err(|_| "Falha ao ler pedido anterior")?;
                used.push(entry.file_name().to_string_lossy().to_lowercase());
            }
        }
        let history_prefix = format!("hbn/revisoes/{cycle}/");
        for record in self.verify()? {
            if let Some(name) = record
                .alvo
                .as_deref()
                .and_then(|p| p.strip_prefix(&history_prefix))
            {
                used.push(name.to_lowercase());
            }
        }
        for family in families {
            if safe_parts(family)?.len() != 1 || !unique.insert(family.to_ascii_lowercase()) {
                return Err("Famílias precisam ser distintas".into());
            }
            let prefix = format!("prompt-{}-", family.to_ascii_lowercase());
            let mut maximum = 0u32;
            for name in &used {
                if let Some(number) = name
                    .strip_prefix(&prefix)
                    .and_then(|p| p.strip_suffix(".md"))
                {
                    let number: u32 = number
                        .parse()
                        .map_err(|_| "Numeração inválida nos pedidos anteriores")?;
                    maximum = maximum.max(number);
                }
            }
            let n = maximum.checked_add(1).ok_or("Numeração esgotada")?;
            paths.push(format!("revisoes/{cycle}/PROMPT-{family}-{n:02}.md"));
        }
        Ok(paths)
    }
    pub fn write_prompts(
        &self,
        cycle: &str,
        families: &[String],
        package: &str,
    ) -> Result<Vec<String>> {
        crate::reviews::scan_sensitive(package)?;
        let _lock = self.lock()?;
        self.verify()?;
        let paths = self.prompt_paths(cycle, families)?;
        for path in &paths {
            self.write_inner(path, package.as_bytes(), None)?;
        }
        Ok(paths)
    }
    pub fn record_prompts(
        &self,
        cycle: &str,
        families: &[String],
        package: &str,
        body: RecordBody,
        expected_head: &str,
    ) -> Result<Vec<String>> {
        crate::reviews::scan_sensitive(package)?;
        let _lock = self.lock()?;
        let (before, mut rows) = self.checked(expected_head)?;
        let paths = self.prompt_paths(cycle, families)?;
        let mut new_rows = Vec::new();
        for path in &paths {
            let mut next = body.clone();
            next.alvo = format!("hbn/{path}");
            next.sha256_alvo = sha256(package.as_bytes());
            let row = next_record(&rows, next)?;
            rows.push(row.clone());
            new_rows.push(row);
        }
        for path in &paths {
            self.write_inner(path, package.as_bytes(), None)?;
        }
        self.publish_rows(&before, &new_rows)
            .map_err(|e| format!("{e}; prompts preservados, registro não confirmado"))?;
        Ok(paths)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    fn store() -> (tempfile::TempDir, Store) {
        let temp = tempfile::tempdir_in(std::env::current_dir().unwrap()).unwrap();
        let s = Store::init(&temp.path().join("hbn")).unwrap();
        (temp, s)
    }
    fn body() -> RecordBody {
        RecordBody {
            quando: "2026-11-23T12:00:00-03:00".into(),
            quem: "construtora".into(),
            familia: "OpenAI".into(),
            ato: "registro".into(),
            texto: "texto de teste".into(),
            alvo: String::new(),
            sha256_alvo: String::new(),
        }
    }
    #[test]
    fn ledger_matches_python_vector_and_rejects_changes() {
        let row = next_record(&[], body()).unwrap();
        // Vetor independente: Python hashlib + json.dumps(sort_keys=True,
        // ensure_ascii=False), separadores padrão, somente dados sintéticos.
        assert_eq!(
            row.elo,
            "2223f77e39dc685fd2b276a0defe2b45487c12583519ff85d92f2a560502a45e"
        );
        let text = canonical(&serde_json::to_value(&row).unwrap());
        assert_eq!(verify_ledger(&text).unwrap().len(), 1);
        assert!(verify_ledger(&text.replace("texto de teste", "mudado")).is_err());
        assert!(verify_ledger(&text.replace("\"n\": 1", "\"n\": 2")).is_err());
        assert_eq!(
            canonical(&json!({"b":"ação","a":1})),
            "{\"a\": 1, \"b\": \"ação\"}"
        );
        // Registros reais do dossiê também usam null quando não há alvo.
        let mut without_target = row.clone();
        without_target.alvo = None;
        without_target.sha256_alvo = None;
        without_target.elo = record_hash(&without_target).unwrap();
        let text = canonical(&serde_json::to_value(&without_target).unwrap());
        assert!(text.contains("\"alvo\": null"));
        assert!(verify_ledger(&text).unwrap()[0].alvo.is_none());
    }
    #[test]
    fn stale_head_and_broken_chain_do_not_write() {
        let (_tmp, s) = store();
        let row = s.append_record(body(), ZERO).unwrap();
        let before = s.ledger_text().unwrap();
        assert!(
            s.record_file("entregas/novo.md", b"x", body(), ZERO)
                .is_err()
        );
        assert!(!s.root.join("entregas/novo.md").exists());
        assert_eq!(before, s.ledger_text().unwrap());
        fs::write(
            s.root.join("livro-razao.jsonl"),
            before.replace("texto de teste", "alterado"),
        )
        .unwrap();
        assert!(s.append_record(body(), &row.elo).is_err());
    }
    #[test]
    fn protected_paths_and_append_prefix_are_enforced() {
        let (_tmp, s) = store();
        for path in [
            "revisoes/ciclo/p.md",
            "entrevistas/originais/a.json",
            "entregas/aprovado-ciclo/a.md",
            "entregas/revisado-ciclo/a.md",
            "decisoes/a.json",
            "decisoes/sub/a.md",
            "REVISOES/ciclo/outro.md",
        ] {
            s.write(path, b"antes", None).unwrap();
            assert!(s.write(path, b"depois", Some(&sha256(b"antes"))).is_err());
            assert_eq!(s.read(path).unwrap(), "antes");
        }
        s.write("decisoes/0001.md", b"antes", None).unwrap();
        assert!(
            s.write("decisoes/0001.md", b"depois", Some(&sha256(b"antes")))
                .is_err()
        );
        assert!(
            s.write("decisoes/0001.md", b"antes\nnovo", Some(ZERO))
                .is_err()
        );
        s.write("decisoes/0001.md", b"antes\nnovo", Some(&sha256(b"antes")))
            .unwrap();
        assert!(s.write("livro-razao.jsonl", b"", None).is_err());
    }
    #[test]
    fn paths_cannot_escape_or_alias_protected_classes() {
        let (_tmp, s) = store();
        for path in [
            "../escape",
            "/abs",
            "hbn/a",
            "a/../../x",
            "a\\x",
            "a//x",
            "a/./x",
            "C:/x",
            "decisoes./x",
            "x/NUL.md",
            ".livro-razao.lock",
        ] {
            assert!(s.write(path, b"x", None).is_err(), "{path}");
        }
    }
    #[test]
    fn lock_is_exclusive_and_survives_atomic_replacement() {
        let (_tmp, s) = store();
        let lock = s.lock().unwrap();
        assert!(s.append_record(body(), ZERO).is_err());
        drop(lock);
        let first = s.append_record(body(), ZERO).unwrap();
        let second = s.append_record(body(), &first.elo).unwrap();
        assert_eq!(second.n, 2);
        assert_eq!(s.verify().unwrap().len(), 2);
    }
    #[test]
    fn atomic_failure_preserves_previous_ledger() {
        let (_tmp, s) = store();
        s.append_record(body(), ZERO).unwrap();
        let before = s.ledger_text().unwrap();
        let dir = s.root.join("directory");
        fs::create_dir(&dir).unwrap();
        assert!(s.atomic(&dir, b"replacement").is_err());
        assert_eq!(before, s.ledger_text().unwrap());
    }
    #[test]
    fn concurrent_readers_never_observe_half_a_ledger() {
        let (_tmp, s) = store();
        s.append_record(body(), ZERO).unwrap();
        std::thread::scope(|scope| {
            let reader = scope.spawn(|| {
                for _ in 0..100 {
                    assert!(!s.verify().unwrap().is_empty());
                }
            });
            let mut head = s.head().unwrap();
            for _ in 0..20 {
                head = s.append_record(body(), &head).unwrap().elo;
            }
            reader.join().unwrap();
        });
        assert_eq!(s.verify().unwrap().len(), 21);
    }
    #[test]
    fn prompts_never_overwrite_and_secret_scan_precedes_creation() {
        let (_tmp, s) = store();
        let families = vec!["Google".into(), "Anthropic".into()];
        let a = s
            .write_prompts("ciclo", &families, "pacote integral")
            .unwrap();
        let b = s
            .write_prompts("ciclo", &families, "segunda versão")
            .unwrap();
        assert!(a[0].ends_with("-01.md"));
        assert!(b[0].ends_with("-02.md"));
        assert_eq!(s.read(&a[0]).unwrap(), "pacote integral");
        fs::remove_file(s.root.join(&a[0])).unwrap();
        let c = s
            .record_prompts("ciclo", &families, "terceira versão", body(), ZERO)
            .unwrap();
        assert!(c[0].ends_with("-03.md"));
        fs::remove_file(s.root.join(&c[0])).unwrap();
        let d = s
            .write_prompts("ciclo", &families, "quarta versão")
            .unwrap();
        assert!(d[0].ends_with("-04.md"));
        let bad = ["token", "=", "segredo123456789"].concat();
        assert!(s.write_prompts("bloqueado", &families, &bad).is_err());
        assert!(!s.root.join("revisoes/bloqueado").exists());
    }
    #[test]
    fn absolute_system_temp_directory_is_accepted() {
        let temp = tempfile::tempdir().unwrap();
        let requested = temp.path().join("hbn");
        let s = Store::init(&requested).unwrap();
        assert_eq!(s.root, fs::canonicalize(temp.path()).unwrap().join("hbn"));
        s.write("entregas/exemplo.md", b"ok", None).unwrap();
        assert_eq!(s.read("entregas/exemplo.md").unwrap(), "ok");
        assert_eq!(Store::open(&requested).unwrap().root, s.root);
    }
    #[cfg(unix)]
    #[test]
    fn link_in_parent_directory_is_resolved_before_hbn() {
        use std::os::unix::fs::symlink;
        let temp = tempfile::tempdir().unwrap();
        let real_parent = temp.path().join("real");
        fs::create_dir(&real_parent).unwrap();
        let alias = temp.path().join("alias");
        symlink(&real_parent, &alias).unwrap();
        let s = Store::init(&alias.join("hbn")).unwrap();
        assert_eq!(s.root, fs::canonicalize(&real_parent).unwrap().join("hbn"));
        s.write("entregas/exemplo.md", b"ok", None).unwrap();
        assert_eq!(s.read("entregas/exemplo.md").unwrap(), "ok");
    }
    #[cfg(unix)]
    #[test]
    fn symbolic_links_are_refused_at_every_boundary() {
        use std::os::unix::fs::symlink;
        let (tmp, s) = store();
        let outside = tmp.path().join("outside");
        fs::create_dir(&outside).unwrap();
        symlink(&outside, s.root.join("escape")).unwrap();
        assert!(
            s.write("escape/x", b"x", None)
                .unwrap_err()
                .contains("hbn/escape")
        );
        symlink(&outside, s.root.join("livro-razao.jsonl")).unwrap();
        assert!(s.verify().is_err());
        fs::remove_file(s.root.join("livro-razao.jsonl")).unwrap();
        fs::remove_file(s.root.join(".livro-razao.lock")).unwrap();
        symlink(&outside, s.root.join(".livro-razao.lock")).unwrap();
        assert!(s.append_record(body(), ZERO).is_err());
        let linked_parent = tmp.path().join("linked_parent");
        fs::create_dir(&linked_parent).unwrap();
        let linked_root = linked_parent.join("hbn");
        symlink(&s.root, &linked_root).unwrap();
        assert!(Store::open(&linked_root).unwrap_err().contains("hbn/"));
        assert!(Store::init(&linked_root).is_err());
        assert_eq!(fs::read_dir(outside).unwrap().count(), 0);
    }
    #[test]
    fn read_content_is_never_executed() {
        let (_tmp, s) = store();
        let payload = "$(touch EXECUTED)\nsh -c 'touch EXECUTED'\n";
        s.write("entregas/comando.txt", payload.as_bytes(), None)
            .unwrap();
        assert_eq!(s.read("entregas/comando.txt").unwrap(), payload);
        assert!(!s.root.join("EXECUTED").exists());
        assert!(!std::env::current_dir().unwrap().join("EXECUTED").exists());
    }
}
