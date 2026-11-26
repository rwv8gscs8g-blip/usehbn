// SPDX-License-Identifier: AGPL-3.0-only
//! Regras puras: J2 J1.2(c–f), r17 7b.4–5 e 9.3, série 6 respostas 19–21.
//! Não chama programas, não abre arquivos, não usa rede e não autentica autorias.
//! A varredura é heurística: suspeita bloqueia; ausência de suspeita não prova
//! ausência de dados pessoais. Somente as revisoras julgam o mérito técnico.

use crate::Result;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use std::collections::BTreeSet;

pub const UNVERIFIED: &str = "(não verificado — sem a ferramenta hbn)";
pub const REVIEW_LIMIT: &str = "Um parecer gravado no disco pode ter sido escrito por qualquer IA; o requisito A ainda não existe. A conferência não é prova forte, não destrava ato sem volta e não cumpre o item 12.5 do r17.";
pub const SCAN_LIMIT: &str = "A busca é heurística: pode deixar passar algo ou parar sem necessidade. Suspeita exige decisão do titular; não há liberação automática.";

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ModelFamily {
    pub modelo: String,
    pub familia: String,
    pub modelo_origem: Option<String>,
    pub fonte: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct FamilyTable {
    pub estado: String,
    pub regra: String,
    pub limite: String,
    pub fontes: Vec<String>,
    pub catalogo_fontes: String,
    pub programas: Vec<KnownProgram>,
    pub modelos: Vec<ModelFamily>,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct KnownProgram {
    pub familia: String,
    pub programa: String,
    pub fonte: String,
}

pub fn known_programs() -> Result<Vec<crate::series::ProgramaConhecido>> {
    Ok(FamilyTable::bundled()?
        .programas
        .into_iter()
        .map(|entry| crate::series::ProgramaConhecido {
            familia: entry.familia,
            programa: entry.programa,
        })
        .collect())
}

impl FamilyTable {
    pub fn bundled() -> Result<Self> {
        let table: Self = serde_json::from_str(include_str!("../dados/familias.json"))
            .map_err(|_| "tabela de famílias inválida".to_owned())?;
        table.validate()?;
        Ok(table)
    }

    pub fn validate(&self) -> Result<()> {
        let mut names = BTreeSet::new();
        for entry in &self.modelos {
            if entry.modelo.trim().is_empty()
                || entry.familia.trim().is_empty()
                || entry.fonte.trim().is_empty()
                || !names.insert(&entry.modelo)
            {
                return Err("tabela: modelo, família e fonte obrigatórios, sem duplicatas".into());
            }
            let family = self.family_for_model(&entry.modelo);
            if family != Some(entry.familia.as_str()) {
                return Err("tabela: origem ausente, circular ou de outra família".into());
            }
        }
        if names.is_empty() {
            return Err("tabela sem modelos".into());
        }
        let mut programs = BTreeSet::new();
        for program in &self.programas {
            if program.programa.trim().is_empty()
                || program.fonte.trim().is_empty()
                || !self
                    .modelos
                    .iter()
                    .any(|model| model.familia == program.familia)
                || !programs.insert((&program.familia, &program.programa))
            {
                return Err("tabela: programa sem fonte/família ou duplicado".into());
            }
        }
        Ok(())
    }

    /// Ajustes herdam a família de origem; nomes de programas não são aliases.
    pub fn family_for_model(&self, model: &str) -> Option<&str> {
        let mut current = model;
        let mut seen = BTreeSet::new();
        loop {
            if !seen.insert(current) {
                return None;
            }
            let entry = self.modelos.iter().find(|entry| entry.modelo == current)?;
            if let Some(origin) = &entry.modelo_origem {
                current = origin;
            } else {
                return Some(&entry.familia);
            }
        }
    }

    pub fn reviewer_families(&self, author: &Author, models: &[String]) -> Result<Vec<String>> {
        self.validate()?;
        if models.len() < 2 {
            return Err("são necessárias ao menos duas famílias revisoras".into());
        }
        let author_family = match author {
            Author::Model { modelo } => self.family_for_model(modelo),
            Author::Human | Author::Unknown => None,
        };
        let mut families = BTreeSet::new();
        let mut ordered = Vec::new();
        for model in models {
            let family = self
                .family_for_model(model)
                .ok_or("modelo revisor sem família cadastrada; não pode revisar")?;
            if Some(family) == author_family {
                return Err("a família construtora não pode revisar".into());
            }
            if !families.insert(family) {
                return Err("as revisoras devem ser de famílias diferentes entre si".into());
            }
            ordered.push(family.to_owned());
        }
        Ok(ordered)
    }
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(tag = "tipo", rename_all = "snake_case", deny_unknown_fields)]
pub enum Author {
    Model { modelo: String },
    Human,
    Unknown,
}

pub fn reviewer_families(author: &Author, models: &[String]) -> Result<Vec<String>> {
    FamilyTable::bundled()?.reviewer_families(author, models)
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct PackageFile {
    pub path: String,
    pub content: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct FileDigest {
    pub path: String,
    pub bytes: usize,
    pub sha256: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Package {
    /// Hash do JSON canônico do manifesto ordenado. Cada entrada inclui bytes.
    pub id: String,
    pub manifest: Vec<FileDigest>,
    /// JSON contém todos os bytes UTF-8; não é um resumo e não executa conteúdo.
    pub integral: String,
}

fn sha256(bytes: &[u8]) -> String {
    format!("{:x}", Sha256::digest(bytes))
}

fn safe_package_path(path: &str) -> bool {
    path.starts_with("hbn/")
        && !path.contains(['\\', '\0', '\n', '\r', ':'])
        && path.split('/').all(|part| !matches!(part, "" | "." | ".."))
}

/// Busca antes da geração, inclusive nos nomes. Não devolve o conteúdo suspeito.
pub fn scan_sensitive(text: &str) -> Result<()> {
    let lower = text.to_lowercase();
    let home_path = ["/users/", "/home/", "\\users\\", "~/", "%userprofile%"];
    if home_path.iter().any(|pattern| lower.contains(pattern)) {
        return Err("pacote parado: possível caminho pessoal; consulte o titular".into());
    }
    let keys = [
        "-----begin private key",
        "-----begin rsa private key",
        "-----begin openssh private key",
        "sk-proj-",
        "ghp_",
        "github_pat_",
        "akia",
        "bearer ",
    ];
    if keys.iter().any(|pattern| lower.contains(pattern)) {
        return Err("pacote parado: possível segredo; consulte o titular".into());
    }
    for token in text.split_whitespace() {
        let stripped = token.trim_matches(|c: char| !c.is_alphanumeric() && !"@._-".contains(c));
        if let Some((name, domain)) = stripped.split_once('@')
            && !name.is_empty()
            && domain.contains('.')
            && !domain.ends_with('.')
        {
            return Err("pacote parado: possível endereço pessoal; consulte o titular".into());
        }
        // CPF e telefones: bloqueia candidatos; não tenta decidir a quem pertencem.
        // Letras nunca são separadores: um trecho numérico de SHA-256 não
        // é um telefone. Só delimitadores de campos/caminhos abrem candidato.
        let numeric_candidate = token
            .split(|c: char| "=:/\\\"',;".contains(c))
            .any(|piece| {
                let piece = piece.trim_matches(['[', ']', '{', '}']);
                let basename = [
                    ".md", ".json", ".txt", ".csv", ".tsv", ".toml", ".yaml", ".yml", ".log",
                ]
                .iter()
                .find_map(|extension| piece.strip_suffix(extension))
                .unwrap_or(piece);
                let digits = basename.chars().filter(char::is_ascii_digit).count();
                basename
                    .chars()
                    .all(|c| c.is_ascii_digit() || "+-.()".contains(c))
                    && (9..=14).contains(&digits)
            });
        if numeric_candidate {
            return Err("pacote parado: possível dado pessoal numérico; consulte o titular".into());
        }
        if token.split('.').count() == 3 && token.starts_with("eyJ") {
            return Err("pacote parado: possível credencial; consulte o titular".into());
        }
    }
    // Também inspeciona texto JSON que contém outro texto JSON escapado.
    let assignments = lower.replace("\\\"", "\"");
    for line in assignments.lines() {
        for key in [
            "password",
            "passwd",
            "senha",
            "secret",
            "api_key",
            "api-key",
            "access_token",
            "session_token",
            "token",
            "cookie",
        ] {
            if let Some(pos) = line.find(key) {
                let rest = line[pos + key.len()..].trim_start_matches([' ', '\t', '"', '\'']);
                if rest.starts_with(['=', ':']) && rest[1..].chars().any(char::is_alphanumeric) {
                    return Err(
                        "pacote parado: possível segredo atribuído; consulte o titular".into(),
                    );
                }
            }
        }
    }
    Ok(())
}

pub fn prepare_package(files: &[PackageFile]) -> Result<Package> {
    if files.is_empty() {
        return Err("pacote vazio".into());
    }
    let mut sorted: Vec<_> = files.iter().collect();
    sorted.sort_by(|left, right| left.path.cmp(&right.path));
    let mut paths = BTreeSet::new();
    let mut manifest = Vec::new();
    for file in &sorted {
        if !safe_package_path(&file.path) || !paths.insert(file.path.to_lowercase()) {
            return Err("pacote exige caminhos únicos e relativos dentro de hbn".into());
        }
        scan_sensitive(&file.path)?;
        scan_sensitive(&file.content)?;
        manifest.push(FileDigest {
            path: file.path.clone(),
            bytes: file.content.len(),
            sha256: sha256(file.content.as_bytes()),
        });
    }
    let manifest_json = serde_json::to_vec(&manifest).map_err(|_| "falha no manifesto")?;
    let id = sha256(&manifest_json);
    let integral = serde_json::to_string_pretty(&serde_json::json!({
        "identificacao": id,
        "manifesto": manifest,
        "arquivos_integrais": sorted,
        "limite": SCAN_LIMIT,
        "estado": UNVERIFIED
    }))
    .map_err(|_| "falha ao montar pacote integral")?;
    Ok(Package {
        id,
        manifest,
        integral,
    })
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct RecordedAnswer {
    pub id: String,
    pub source: String,
    pub text: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ChecklistItem {
    pub number: usize,
    pub plan_line: usize,
    pub point: String,
    pub source: String,
    pub answer: Option<String>,
}

/// Convenção do adaptador: [resposta:ID] liga uma linha à resposta literal.
/// Sem referência inequívoca, nunca deduz a origem por semelhança de texto.
pub fn extract_checklist(plan: &str, answers: &[RecordedAnswer]) -> Vec<ChecklistItem> {
    plan.lines()
        .enumerate()
        .filter_map(|(line_number, line)| {
            let point = line.trim();
            if point.is_empty()
                || point.starts_with('#')
                || point.chars().all(|c| "-|: ".contains(c))
            {
                return None;
            }
            let mut matching = answers.iter().filter(|answer| {
                !answer.id.is_empty() && point.contains(&format!("[resposta:{}]", answer.id))
            });
            let first = matching.next();
            let source = match (first, matching.next()) {
                (Some(answer), None)
                    if safe_package_path(&answer.source) && !answer.text.trim().is_empty() =>
                {
                    Some(answer)
                }
                _ => None,
            };
            Some((line_number + 1, point.to_owned(), source))
        })
        .enumerate()
        .map(|(index, (plan_line, point, answer))| ChecklistItem {
            number: index + 1,
            plan_line,
            point,
            source: answer.map_or_else(|| "sem fonte".into(), |value| value.source.clone()),
            answer: answer.map(|value| value.text.clone()),
        })
        .collect()
}

pub fn render_checklist(items: &[ChecklistItem], reviewer: &str) -> String {
    let mut output = format!(
        "Lista de conferência técnica — {reviewer}\n{UNVERIFIED}\nO núcleo organiza a rastreabilidade. A validação técnica é feita pelas revisoras de pares.\n"
    );
    for item in items {
        output.push_str(&format!("\n{}. Linha {} do plano: {}\nFonte: {}\nResposta literal: {}\nMarque: confere / não confere / não verificado\n",
            item.number, item.plan_line, item.point, item.source, item.answer.as_deref().unwrap_or("sem fonte")));
    }
    output
}

#[derive(Clone, Debug, Serialize, Deserialize, PartialEq, Eq)]
#[serde(deny_unknown_fields)]
pub struct PartReceipt {
    pub number: u32,
    pub total: u32,
    pub first_sentence: String,
    pub last_sentence: String,
    pub closing: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ReviewRound {
    pub author: Author,
    /// Identificadores do modelo, nunca do programa. Substituições são explícitas.
    pub reviewers: Vec<String>,
    pub package_id: String,
    /// Expectativas guardadas separadamente; não são incluídas no pacote enviado.
    pub parts: Vec<PartReceipt>,
    /// Corpos integrais, sem identificação nem fecho, guardados pelo remetente.
    #[serde(default)]
    pub part_contents: Vec<String>,
}

/// Extrai os extremos do texto recebido, nunca da identificação enviada.
/// Segmentação lexical por `.`, `!`, `?`; o trecho final sem pontuação é mantido.
/// Não é prova de leitura do miolo nem de compreensão das frases.
pub fn part_receipts(contents: &[String]) -> Result<Vec<PartReceipt>> {
    if contents.is_empty() {
        return Ok(Vec::new());
    }
    let total = u32::try_from(contents.len()).map_err(|_| "partes demais")?;
    contents
        .iter()
        .enumerate()
        .map(|(index, content)| {
            let sentences: Vec<_> = content
                .split_inclusive(['.', '!', '?'])
                .map(str::trim)
                .filter(|s| !s.is_empty())
                .collect();
            let first = sentences.first().ok_or("parte vazia")?;
            let last = sentences.last().ok_or("parte vazia")?;
            let number = index as u32 + 1;
            Ok(PartReceipt {
                number,
                total,
                first_sentence: (*first).into(),
                last_sentence: (*last).into(),
                closing: format!("fim da parte {number} de {total}"),
            })
        })
        .collect()
}

#[derive(Clone, Copy, Debug, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum HashCheck {
    SystemCommand,
    AiCodeTool,
    NotChecked,
    Divergent,
}

#[derive(Clone, Copy, Debug, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum Verdict {
    Ok,
    Return,
}

#[derive(Clone, Copy, Debug, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum Severity {
    High,
    Medium,
    Low,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Finding {
    pub id: String,
    pub severity: Severity,
    pub security: bool,
    pub open: bool,
    pub open_cycles: u32,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Review {
    pub model: String,
    pub package_id: String,
    pub hashes: HashCheck,
    pub verdict: Verdict,
    pub findings: Vec<Finding>,
    pub received_last_part: bool,
    pub can_keep_all: bool,
    pub parts: Vec<PartReceipt>,
}

#[derive(Clone, Copy, Debug, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum ReviewStatus {
    Pending,
    Returned,
    Reviewed,
    UnknownAuthorReviewed,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ReviewOutcome {
    pub status: ReviewStatus,
    pub label: String,
    pub details: Vec<String>,
    pub next_version: Vec<String>,
    pub to_holder: Vec<String>,
    pub allows_irreversible: bool,
}

fn outcome(
    status: ReviewStatus,
    details: Vec<String>,
    next_version: Vec<String>,
    to_holder: Vec<String>,
) -> ReviewOutcome {
    let label = match status {
        ReviewStatus::Pending => "pendente — não revisado",
        ReviewStatus::Returned => "devolvido",
        ReviewStatus::Reviewed => "revisado sem a ferramenta hbn",
        ReviewStatus::UnknownAuthorReviewed => "revisado por duas famílias (autor desconhecido)",
    };
    let mut details = details;
    details.push(REVIEW_LIMIT.to_owned());
    ReviewOutcome {
        status,
        label: format!("{label} {UNVERIFIED}"),
        details,
        next_version,
        to_holder,
        allows_irreversible: false,
    }
}

fn valid_hash(value: &str) -> bool {
    value.len() == 64
        && value
            .bytes()
            .all(|byte| byte.is_ascii_hexdigit() && !byte.is_ascii_uppercase())
}

fn validate_parts(parts: &[PartReceipt]) -> bool {
    parts.iter().enumerate().all(|(index, part)| {
        part.number as usize == index + 1
            && part.total as usize == parts.len()
            && !part.first_sentence.trim().is_empty()
            && !part.last_sentence.trim().is_empty()
            && part.closing == format!("fim da parte {} de {}", part.number, part.total)
    })
}

/// Aplica 9.3 sem alegar autenticidade. O adaptador usa evaluate_current_package
/// para também vincular o resultado aos bytes presentes no disco.
pub fn evaluate_reviews(round: &ReviewRound, reviews: &[Review]) -> Result<ReviewOutcome> {
    let table = FamilyTable::bundled()?;
    table.reviewer_families(&round.author, &round.reviewers)?;
    if !valid_hash(&round.package_id) || !validate_parts(&round.parts) {
        return Err("rodada sem identificação SHA-256 válida ou partes malformadas".into());
    }
    if round.parts != part_receipts(&round.part_contents)? {
        return Err("extremos das partes não correspondem ao conteúdo guardado".into());
    }
    let mut observed = BTreeSet::new();
    for review in reviews {
        if !round.reviewers.contains(&review.model) || !observed.insert(&review.model) {
            return Err("parecer de modelo não configurado ou repetido".into());
        }
    }
    let mut invalid = Vec::new();
    for model in &round.reviewers {
        let Some(review) = reviews.iter().find(|review| &review.model == model) else {
            invalid.push(format!("{model}: parecer ainda não recebido"));
            continue;
        };
        if review.package_id != round.package_id || review.hashes == HashCheck::Divergent {
            invalid.push(format!("{model}: pacote divergente; parecer inválido"));
        }
        if !review.can_keep_all {
            invalid.push(format!(
                "{model}: não consegue manter o pacote completo; parecer inválido"
            ));
        }
        if !round.parts.is_empty() && (!review.received_last_part || review.parts != round.parts) {
            invalid.push(format!(
                "{model}: falta parte, frase ou fecho correto; parecer inválido"
            ));
        }
        if round.parts.is_empty() && !review.parts.is_empty() {
            invalid.push(format!(
                "{model}: partes não configuradas; parecer inválido"
            ));
        }
        let mut findings = BTreeSet::new();
        for finding in &review.findings {
            if finding.id.trim().is_empty()
                || !findings.insert(&finding.id)
                || (finding.open && finding.open_cycles == 0)
            {
                invalid.push(format!(
                    "{model}: achados sem identificação/ciclo ou repetidos"
                ));
            }
            if review.verdict == Verdict::Ok
                && finding.open
                && matches!(finding.severity, Severity::High | Severity::Medium)
            {
                invalid.push(format!("{model}: ok incompatível com alto ou médio aberto"));
            }
        }
    }
    // r17 9.3.1: nem o titular nem o prazo substituem parecer válido.
    if !invalid.is_empty() {
        return Ok(outcome(
            ReviewStatus::Pending,
            invalid,
            Vec::new(),
            Vec::new(),
        ));
    }
    let mut next_version = Vec::new();
    let mut to_holder = Vec::new();
    let mut security_block = false;
    for review in reviews {
        for finding in review.findings.iter().filter(|finding| finding.open) {
            let label = format!("{}: {}", review.model, finding.id);
            if finding.severity == Severity::High && finding.security {
                security_block = true;
            }
            if finding.severity == Severity::Low && finding.open_cycles >= 3 {
                to_holder.push(label.clone());
            }
            next_version.push(label);
        }
    }
    let ok_count = reviews
        .iter()
        .filter(|review| review.verdict == Verdict::Ok)
        .count();
    if security_block || ok_count < 2 {
        let reason = if security_block {
            "alto de segurança aberto bloqueia o resultado revisado"
        } else {
            "faltam dois ok; com duas revisoras, qualquer devolver devolve"
        };
        return Ok(outcome(
            ReviewStatus::Returned,
            vec![reason.into()],
            next_version,
            to_holder,
        ));
    }
    let unknown = match &round.author {
        Author::Unknown => true,
        Author::Model { modelo } => table.family_for_model(modelo).is_none(),
        Author::Human => false,
    };
    let status = if unknown {
        ReviewStatus::UnknownAuthorReviewed
    } else {
        ReviewStatus::Reviewed
    };
    Ok(outcome(status, vec!["todos os pareceres configurados são válidos para o mesmo pacote; conferências de hashes são declarações das revisoras".into()], next_version, to_holder))
}

/// Recalcula o pacote atual; o chamador fornece bytes lidos pelo armazenamento seguro.
pub fn evaluate_current_package(
    round: &ReviewRound,
    reviews: &[Review],
    files: &[PackageFile],
) -> Result<ReviewOutcome> {
    let package = prepare_package(files)?;
    if package.id != round.package_id {
        return Err("pacote atual mudou depois do pedido; nova revisão é necessária".into());
    }
    if !round.part_contents.is_empty() {
        if round.part_contents.concat() != package.integral {
            return Err("as partes não contêm o pacote integral atual, byte a byte".into());
        }
        // Toda parte intermediária termina em sentença; não corta a frase.
        if round
            .part_contents
            .iter()
            .take(round.part_contents.len() - 1)
            .any(|part| !part.trim_end().ends_with(['.', '!', '?']))
        {
            return Err("divisão em partes corta uma frase".into());
        }
    }
    evaluate_reviews(round, reviews)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn models() -> Vec<String> {
        vec!["gemini-4-neon-medium".into(), "claude-opus-5-5".into()]
    }
    fn files() -> Vec<PackageFile> {
        vec![PackageFile {
            path: "hbn/entregas/plano.md".into(),
            content: "Plano integral de exemplo.\nSegunda linha.\n".into(),
        }]
    }
    fn round() -> ReviewRound {
        ReviewRound {
            author: Author::Model {
                modelo: "gpt-6-sol".into(),
            },
            reviewers: models(),
            package_id: prepare_package(&files()).unwrap().id,
            parts: vec![],
            part_contents: vec![],
        }
    }
    fn review(model: &str) -> Review {
        Review {
            model: model.into(),
            package_id: round().package_id,
            hashes: HashCheck::SystemCommand,
            verdict: Verdict::Ok,
            findings: vec![],
            received_last_part: true,
            can_keep_all: true,
            parts: vec![],
        }
    }
    fn reviews() -> Vec<Review> {
        models().iter().map(|model| review(model)).collect()
    }
    fn finding(severity: Severity, security: bool) -> Finding {
        Finding {
            id: "A-1".into(),
            severity,
            security,
            open: true,
            open_cycles: 1,
        }
    }

    #[test]
    fn table_is_unique_data_and_program_names_are_not_families() {
        let table = FamilyTable::bundled().unwrap();
        assert_eq!(table.family_for_model("gpt-6-sol"), Some("OpenAI"));
        assert_eq!(table.family_for_model("agy"), None);
        assert_eq!(table.family_for_model("codex"), None);
        assert_eq!(table.family_for_model("modelo-local-novo"), None);
    }

    #[test]
    fn origin_unknown_same_family_and_duplicates_cannot_review() {
        let author = Author::Model {
            modelo: "gpt-6-sol".into(),
        };
        for team in [
            vec!["gpt-6-astra", "claude-opus-5-5"],
            vec!["gemini-4-argon-low", "gemini-4-neon-medium"],
            vec!["desconhecido", "claude-opus-5-5"],
            vec!["claude-opus-5-5"],
        ] {
            assert!(
                reviewer_families(
                    &author,
                    &team.iter().map(|s| s.to_string()).collect::<Vec<_>>()
                )
                .is_err()
            );
        }
    }

    #[test]
    fn adjusted_model_keeps_origin_and_false_family_is_rejected() {
        let mut table = FamilyTable::bundled().unwrap();
        table.modelos.push(ModelFamily {
            modelo: "ajuste-local".into(),
            familia: "OpenAI".into(),
            modelo_origem: Some("gpt-6-sol".into()),
            fonte: "teste sintético".into(),
        });
        assert_eq!(table.family_for_model("ajuste-local"), Some("OpenAI"));
        assert!(table.validate().is_ok());
        table.modelos.last_mut().unwrap().familia = "Outra".into();
        assert!(table.validate().is_err());
        table.modelos.last_mut().unwrap().modelo_origem = Some("ajuste-local".into());
        assert!(table.validate().is_err());
    }

    #[test]
    fn all_reviews_are_required_and_invalid_hashes_leave_pending() {
        assert_eq!(
            evaluate_reviews(&round(), &reviews()[..1]).unwrap().status,
            ReviewStatus::Pending
        );
        let mut values = reviews();
        values[0].hashes = HashCheck::Divergent;
        assert_eq!(
            evaluate_reviews(&round(), &values).unwrap().status,
            ReviewStatus::Pending
        );
        values[0].hashes = HashCheck::NotChecked;
        values[0].package_id = "0".repeat(64);
        assert_eq!(
            evaluate_reviews(&round(), &values).unwrap().status,
            ReviewStatus::Pending
        );
    }

    #[test]
    fn any_return_with_two_returns_and_high_security_blocks_three() {
        let mut values = reviews();
        values[0].verdict = Verdict::Return;
        assert_eq!(
            evaluate_reviews(&round(), &values).unwrap().status,
            ReviewStatus::Returned
        );
        let mut request = round();
        request.author = Author::Human;
        request.reviewers.push("gpt-6-sol".into());
        values.push(review("gpt-6-sol"));
        values[0].findings.push(finding(Severity::High, true));
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Returned
        );
        values[0].findings[0].security = false;
        let result = evaluate_reviews(&request, &values).unwrap();
        assert_eq!(result.status, ReviewStatus::Reviewed);
        assert_eq!(result.next_version.len(), 1);
    }

    #[test]
    fn ok_with_open_high_or_medium_is_not_valid() {
        for severity in [Severity::High, Severity::Medium] {
            let mut values = reviews();
            values[0].findings.push(finding(severity, false));
            assert_eq!(
                evaluate_reviews(&round(), &values).unwrap().status,
                ReviewStatus::Pending
            );
            values[0].findings[0].open = false;
            assert_eq!(
                evaluate_reviews(&round(), &values).unwrap().status,
                ReviewStatus::Reviewed
            );
        }
    }

    #[test]
    fn low_goes_forward_and_after_three_cycles_to_holder() {
        let mut values = reviews();
        values[0].findings.push(finding(Severity::Low, false));
        let first = evaluate_reviews(&round(), &values).unwrap();
        assert_eq!(first.status, ReviewStatus::Reviewed);
        assert_eq!(first.next_version.len(), 1);
        assert!(first.to_holder.is_empty());
        values[0].findings[0].open_cycles = 3;
        assert_eq!(
            evaluate_reviews(&round(), &values).unwrap().to_holder.len(),
            1
        );
    }

    #[test]
    fn mixed_or_unchecked_hashes_have_exact_unverified_label() {
        for check in [
            HashCheck::SystemCommand,
            HashCheck::AiCodeTool,
            HashCheck::NotChecked,
        ] {
            let mut values = reviews();
            values[0].hashes = check;
            values[1].hashes = HashCheck::NotChecked;
            let result = evaluate_reviews(&round(), &values).unwrap();
            assert_eq!(
                result.label,
                "revisado sem a ferramenta hbn (não verificado — sem a ferramenta hbn)"
            );
            assert!(!result.allows_irreversible);
        }
    }

    #[test]
    fn unknown_author_and_unregistered_constructor_are_labelled() {
        let mut request = round();
        for author in [
            Author::Unknown,
            Author::Model {
                modelo: "local-sem-cadastro".into(),
            },
        ] {
            request.author = author;
            let result = evaluate_reviews(&request, &reviews()).unwrap();
            assert_eq!(
                result.label,
                "revisado por duas famílias (autor desconhecido) (não verificado — sem a ferramenta hbn)"
            );
            assert!(!result.allows_irreversible);
        }
    }

    #[test]
    fn parts_need_last_receipt_exact_sentences_and_closing() {
        let mut request = round();
        request.part_contents = vec!["Começo. Fim.".into()];
        request.parts = vec![PartReceipt {
            number: 1,
            total: 1,
            first_sentence: "Começo.".into(),
            last_sentence: "Fim.".into(),
            closing: "fim da parte 1 de 1".into(),
        }];
        let mut values = reviews();
        for value in &mut values {
            value.parts = request.parts.clone();
        }
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Reviewed
        );
        values[0].received_last_part = false;
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Pending
        );
        values[0].received_last_part = true;
        values[0].parts[0].first_sentence = "Errada.".into();
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Pending
        );
        values[0].parts = request.parts.clone();
        values[0].parts[0].last_sentence = "Errada.".into();
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Pending
        );
        values[0].parts = request.parts.clone();
        values[0].parts[0].closing.clear();
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Pending
        );
        values[0].parts = request.parts.clone();
        values[0].can_keep_all = false;
        assert_eq!(
            evaluate_reviews(&request, &values).unwrap().status,
            ReviewStatus::Pending
        );
    }

    #[test]
    fn duplicate_extra_and_malformed_reviews_are_rejected() {
        let mut values = reviews();
        values.push(values[0].clone());
        assert!(evaluate_reviews(&round(), &values).is_err());
        values.pop();
        values[0].model = "gpt-6-sol".into();
        assert!(evaluate_reviews(&round(), &values).is_err());
        assert!(serde_json::from_str::<Review>("{\"verdict\":\"ok\"}").is_err());
        let mut value = serde_json::to_value(review("claude-opus-5-5")).unwrap();
        value["unknown"] = true.into();
        assert!(serde_json::from_value::<Review>(value).is_err());
    }

    #[test]
    fn integral_package_preserves_bytes_and_detects_new_content() {
        let original = files();
        let package = prepare_package(&original).unwrap();
        let json: serde_json::Value = serde_json::from_str(&package.integral).unwrap();
        assert_eq!(
            json["arquivos_integrais"][0]["content"],
            original[0].content
        );
        assert_eq!(
            package.manifest[0].sha256,
            sha256(original[0].content.as_bytes())
        );
        assert!(evaluate_current_package(&round(), &reviews(), &original).is_ok());
        let mut modified = original;
        modified[0].content.push_str("Mudança posterior.");
        assert!(evaluate_current_package(&round(), &reviews(), &modified).is_err());
    }

    #[test]
    fn part_expectations_must_come_from_full_current_content() {
        let mut request = round();
        let package = prepare_package(&files()).unwrap();
        request.part_contents = vec![package.integral.clone()];
        request.parts = part_receipts(&request.part_contents).unwrap();
        let mut values = reviews();
        for value in &mut values {
            value.parts = request.parts.clone();
        }
        assert!(evaluate_current_package(&request, &values, &files()).is_ok());
        request.parts[0].first_sentence = "Frase escolhida, não extraída.".into();
        assert!(evaluate_current_package(&request, &values, &files()).is_err());
        request.part_contents = vec!["Resumo que omite o miolo.".into()];
        request.parts = part_receipts(&request.part_contents).unwrap();
        for value in &mut values {
            value.parts = request.parts.clone();
        }
        assert!(evaluate_current_package(&request, &values, &files()).is_err());
        request.part_contents = vec![package.integral[..2].into(), package.integral[2..].into()];
        request.parts = part_receipts(&request.part_contents).unwrap();
        assert!(evaluate_current_package(&request, &values, &files()).is_err());
    }

    #[test]
    fn package_rejects_escape_duplicate_names_and_empty_input() {
        assert!(prepare_package(&[]).is_err());
        for path in [
            "hbn/../fora.md",
            "/hbn/plano.md",
            "outro/plano.md",
            "hbn//plano.md",
            "hbn/link\\fora.md",
        ] {
            let mut values = files();
            values[0].path = path.into();
            assert!(prepare_package(&values).is_err());
        }
        let mut values = files();
        values.push(values[0].clone());
        values[1].path = values[1].path.to_uppercase();
        assert!(prepare_package(&values).is_err());
    }

    #[test]
    fn scan_stops_secrets_personal_data_and_names_without_echoing_them() {
        let candidates = [
            ["password", "=", "exemplo-sintetico"].concat(),
            ["pessoa", "@", "example.invalid"].concat(),
            ["/", "Users", "/", "exemplo", "/arquivo"].concat(),
            ["123", ".", "456", ".", "789", "-", "00"].concat(),
            ["sk", "-proj-", "sintetico"].concat(),
            ["-----BEGIN ", "PRIVATE KEY-----"].concat(),
        ];
        for candidate in candidates {
            let result = scan_sensitive(&candidate).unwrap_err();
            assert!(!result.contains(&candidate));
            let mut values = files();
            values[0].content = candidate.clone();
            assert!(prepare_package(&values).is_err());
            values[0].content = "Conteúdo simples".into();
            values[0].path = format!("hbn/entregas/{candidate}.md");
            assert!(prepare_package(&values).is_err());
        }
    }

    #[test]
    fn rescanning_integral_series_json_keeps_hashes_but_stops_escaped_secrets() {
        let serie: crate::series::Serie =
            serde_json::from_str(include_str!("../examples/serie.json")).unwrap();
        let content = serie.renderizar().unwrap();
        let package = prepare_package(&[PackageFile {
            path: "hbn/entrevistas/serie-001.md".into(),
            content,
        }])
        .unwrap();
        assert!(scan_sensitive(&package.integral).is_ok());
        let hash_with_long_decimal_run = ["abcdef", "12345678901", &"a".repeat(47)].concat();
        let nested =
            serde_json::to_string(&serde_json::json!({"sha256": hash_with_long_decimal_run}))
                .unwrap();
        assert!(scan_sensitive(&serde_json::to_string(&nested).unwrap()).is_ok());
        let sensitive = format!("{{\"{}\":\"valor-sintetico\"}}", ["pass", "word"].concat());
        assert!(scan_sensitive(&serde_json::to_string(&sensitive).unwrap()).is_err());
    }

    #[test]
    fn checklist_links_only_explicit_unique_recorded_answers() {
        let answers = vec![RecordedAnswer {
            id: "s1-p1".into(),
            source: "hbn/entrevistas/serie-001.md".into(),
            text: "Quero um mapa.".into(),
        }];
        let list = extract_checklist(
            "# Plano\n- Fazer mapa [resposta:s1-p1]\n- Promessa nova\n- Outro [resposta:ausente]\n",
            &answers,
        );
        assert_eq!(list.len(), 3);
        assert_eq!(list[0].answer.as_deref(), Some("Quero um mapa."));
        assert_eq!(list[1].source, "sem fonte");
        assert_eq!(list[2].source, "sem fonte");
        let text = render_checklist(&list, "Google");
        assert!(text.contains("confere / não confere / não verificado"));
        assert!(text.contains("A validação técnica é feita pelas revisoras de pares"));
        let duplicates = vec![answers[0].clone(), answers[0].clone()];
        assert_eq!(
            extract_checklist("Ponto [resposta:s1-p1]", &duplicates)[0].source,
            "sem fonte"
        );
    }

    #[test]
    fn outputs_do_not_emit_tool_markers() {
        let result =
            serde_json::to_string(&evaluate_reviews(&round(), &reviews()).unwrap()).unwrap();
        let package = prepare_package(&files()).unwrap();
        let checklist = render_checklist(&extract_checklist("Ponto", &[]), "Google");
        for output in [&result, &package.integral, &checklist] {
            for forbidden in [
                "\u{2705}",
                "\u{1f7e3}",
                "\u{1f50d}",
                "\u{2696}",
                "\u{1f91d}",
                "\u{1f7e2}",
                "\u{1f535}",
            ] {
                assert!(!output.contains(forbidden));
            }
        }
    }
}
