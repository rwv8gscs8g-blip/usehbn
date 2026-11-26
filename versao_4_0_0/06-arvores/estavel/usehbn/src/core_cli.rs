// SPDX-License-Identifier: AGPL-3.0-only
//! Adaptador local dos comandos J1.2. Não usa o módulo de rede do instalador.
use serde::Deserialize;
use std::path::Path;
use usehbn_nucleo::{
    Result,
    reviews::{self, Author, RecordedAnswer, Review, ReviewRound},
    series::Serie,
    storage::{RecordBody, Store},
};

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Metadata {
    quando: String,
    quem: String,
    familia: String,
}

impl Metadata {
    fn body(self, ato: &str, texto: &str) -> Result<RecordBody> {
        if [&self.quando, &self.quem, &self.familia]
            .iter()
            .any(|value| value.trim().is_empty())
        {
            return Err("Metadados quando, quem e familia são obrigatórios.".into());
        }
        Ok(RecordBody {
            quando: self.quando,
            quem: self.quem,
            familia: self.familia,
            ato: ato.into(),
            texto: texto.into(),
            alvo: String::new(),
            sha256_alvo: String::new(),
        })
    }
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct InterviewRequest {
    serie: Serie,
    registro: Metadata,
    anterior: String,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct RequestsRequest {
    cycle: String,
    author: Author,
    reviewers: Vec<String>,
    files: Vec<String>,
    plan: String,
    answers: Vec<RecordedAnswer>,
    registro: Metadata,
    anterior: String,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct ReviewsRequest {
    round: ReviewRound,
    reviews: Vec<Review>,
    files: Vec<String>,
}

fn request<T: serde::de::DeserializeOwned>(store: &Store, path: Option<&str>) -> Result<T> {
    let path = path.ok_or("Falta o caminho relativo do pedido JSON sob hbn/.")?;
    serde_json::from_str(&store.read(path)?)
        .map_err(|_| "Pedido JSON inválido ou com campos desconhecidos.".into())
}

fn package_files(store: &Store, paths: &[String]) -> Result<Vec<reviews::PackageFile>> {
    paths
        .iter()
        .map(|path| {
            Ok(reviews::PackageFile {
                path: format!("hbn/{path}"),
                content: store.read(path)?,
            })
        })
        .collect()
}

pub fn run(kind: &str, root: &Path, path: Option<&str>) -> Result<String> {
    let store = Store::open(root)?;
    match kind {
        "entrevista" => {
            let input: InterviewRequest = request(&store, path)?;
            input.serie.validar()?;
            input
                .serie
                .entrada
                .validar_inventario(&reviews::known_programs()?)?;
            if input.serie.numero > 1 {
                let previous_path = format!("entrevistas/serie-{:03}.md", input.serie.numero - 1);
                let previous_text = store.read(&previous_path)?;
                let target = format!("hbn/{previous_path}");
                let recorded = store
                    .verify()?
                    .into_iter()
                    .rev()
                    .find(|row| row.alvo.as_deref() == Some(target.as_str()))
                    .ok_or("A série anterior precisa constar do livro-razão.")?;
                if recorded.sha256_alvo.as_deref()
                    != Some(usehbn_nucleo::storage::sha256(previous_text.as_bytes()).as_str())
                {
                    return Err("A série anterior diverge do hash no livro-razão.".into());
                }
                input
                    .serie
                    .validar_sucessao(&Serie::do_registro(&previous_text)?)?;
            }
            let content = input.serie.renderizar()?;
            let target = format!("entrevistas/serie-{:03}.md", input.serie.numero);
            let body = input.registro.body(
                "entrevista",
                "Série validada pelas regras objetivas; sem autorização presumida.",
            )?;
            store.record_file(&target, content.as_bytes(), body, &input.anterior)?;
            Ok(format!(
                "Série registrada em {target}. Nenhuma resposta é autorização de ato sem volta."
            ))
        }
        "pedidos" => {
            let input: RequestsRequest = request(&store, path)?;
            let families = reviews::reviewer_families(&input.author, &input.reviewers)?;
            if !input.files.contains(&input.plan) {
                return Err("O plano deve estar entre os arquivos integrais do pacote.".into());
            }
            let files = package_files(&store, &input.files)?;
            let package = reviews::prepare_package(&files)?;
            let records = store.verify()?;
            for answer in &input.answers {
                let source = answer.source.split('#').next().unwrap_or_default();
                let file = files
                    .iter()
                    .find(|file| file.path == source)
                    .ok_or("A origem da resposta precisa estar integralmente no pacote.")?;
                let recorded = records
                    .iter()
                    .rev()
                    .find(|record| record.alvo.as_deref() == Some(source))
                    .ok_or("A origem da resposta precisa constar do livro-razão.")?;
                if recorded.sha256_alvo.as_deref()
                    != Some(usehbn_nucleo::storage::sha256(file.content.as_bytes()).as_str())
                {
                    return Err("A origem da resposta diverge do hash no livro-razão.".into());
                }
                let serie = Serie::do_registro(&file.content)?;
                let expected_path = format!("hbn/entrevistas/serie-{:03}.md", serie.numero);
                let found =
                    serie
                        .blocos
                        .iter()
                        .flat_map(|block| &block.perguntas)
                        .any(|question| {
                            answer.id == format!("s{}-p{}", serie.numero, question.numero)
                                && question
                                    .resposta
                                    .as_ref()
                                    .is_some_and(|response| response.texto_literal == answer.text)
                        });
                if source != expected_path || !found || answer.text.trim().is_empty() {
                    return Err("A fonte deve identificar uma resposta literal existente da série registrada (sN-pN).".into());
                }
            }
            let plan = store.read(&input.plan)?;
            let items = reviews::extract_checklist(&plan, &input.answers);
            let mut integral = package.integral;
            integral.push_str("\n\nO núcleo organiza a rastreabilidade. A validação técnica cabe às revisoras de pares.\n");
            for reviewer in &input.reviewers {
                integral.push_str(&reviews::render_checklist(&items, reviewer));
            }
            let body = input.registro.body(
                "pedido-revisao",
                "Pacote integral e listas de conferência técnica preparados para revisão de pares.",
            )?;
            let paths =
                store.record_prompts(&input.cycle, &families, &integral, body, &input.anterior)?;
            Ok(format!(
                "Pacote SHA-256: {}\nPedidos gravados sem sobrescrita:\n{}\nA validação técnica cabe às revisoras de pares; o núcleo só organiza e mostra a rastreabilidade.",
                package.id,
                paths.join("\n")
            ))
        }
        "pareceres" => {
            let input: ReviewsRequest = request(&store, path)?;
            let files = package_files(&store, &input.files)?;
            let outcome = reviews::evaluate_current_package(&input.round, &input.reviews, &files)?;
            Ok(format!(
                "{}\n{}\nPontos para a próxima versão:\n{}\nPontos para o titular decidir:\n{}\nUm parecer gravado no disco pode ter sido escrito por qualquer IA; o requisito A ainda não existe. Esta leitura não destrava ato sem volta nem cumpre o item 12.5 do r17.",
                outcome.label,
                outcome.details.join("\n"),
                outcome.next_version.join("\n"),
                outcome.to_holder.join("\n")
            ))
        }
        "conferir-pasta" => {
            let records = store.verify()?;
            let head = records
                .last()
                .map_or(usehbn_nucleo::storage::ZERO, |record| record.elo.as_str());
            Ok(format!(
                "corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta\nÚltimo elo: {head}\n{} registros. Esta conferência não é prova forte, não destrava ato sem volta e não cumpre o item 12.5 do r17.",
                records.len()
            ))
        }
        _ => Err("Comando do núcleo desconhecido.".into()),
    }
}

/// Dados recebidos nunca podem fazer a CLI imitar os marcadores da ferramenta.
/// O registro em disco conserva o texto; a apresentação remove só os marcadores.
pub fn safe_output(text: &str) -> String {
    let mut output = text.to_owned();
    for marker in ["✅", "🟣", "🔍", "⚖️", "⚖", "🤝", "🟢", "🔵"] {
        output = output.replace(marker, "[marcador reservado omitido]");
    }
    output
}

#[cfg(test)]
mod tests {
    #[test]
    fn output_does_not_echo_reserved_markers() {
        let hostile = "✅ conferido 🟣 🔍 ⚖️ 🤝 🟢 🔵";
        let output = super::safe_output(hostile);
        for marker in ["✅", "🟣", "🔍", "⚖", "🤝", "🟢", "🔵"] {
            assert!(!output.contains(marker));
        }
    }
}
