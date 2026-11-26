// SPDX-License-Identifier: AGPL-3.0-only
//! Exercita os comandos reais, inclusive sob monitor dinâmico de APIs de rede.
//! Fonte: J2 J1.3/J1.4. A instrumentação não cobre syscall deliberada ou SOs não testados.
use serde_json::json;
use std::{
    fs,
    path::{Path, PathBuf},
    process::{Command, Output},
};
use tempfile::TempDir;
use usehbn_nucleo::{
    NOTICE,
    reviews::{PackageFile, prepare_package},
    storage::Store,
};

struct Fixture {
    _temp: TempDir,
    root: PathBuf,
}
impl Fixture {
    fn new() -> Self {
        let base = Path::new(env!("CARGO_MANIFEST_DIR")).join(".build");
        fs::create_dir_all(&base).unwrap();
        let temp = tempfile::tempdir_in(base).unwrap();
        let root = temp.path().join("hbn");
        Store::init(&root).unwrap();
        fs::create_dir(root.join("entrada")).unwrap();
        Self { _temp: temp, root }
    }
    fn write_json(&self, name: &str, value: &serde_json::Value) {
        fs::write(
            self.root.join(name),
            serde_json::to_vec_pretty(value).unwrap(),
        )
        .unwrap();
    }
    fn command(&self, arguments: &[&str], guard: Option<&Path>) -> Output {
        let mut command = Command::new(env!("CARGO_BIN_EXE_usehbn"));
        command.current_dir(self._temp.path()).args(arguments);
        if let Some(guard) = guard {
            attach_monitor(&mut command, guard);
        }
        command.output().unwrap()
    }
    fn run(&self, operation: &str, request: Option<&str>, guard: Option<&Path>) -> Output {
        let mut args = vec![operation, self.root.to_str().unwrap()];
        if let Some(request) = request {
            args.push(request);
        }
        self.command(&args, guard)
    }
}

fn output_text(output: &Output) -> String {
    format!(
        "{}{}",
        String::from_utf8_lossy(&output.stdout),
        String::from_utf8_lossy(&output.stderr)
    )
}
fn assert_honest(output: &Output, success: bool) -> String {
    let text = output_text(output);
    assert_eq!(output.status.success(), success, "{text}");
    assert!(text.contains(NOTICE), "{text}");
    for marker in ["✅", "🟣", "🔍", "⚖", "🤝", "🟢", "🔵"] {
        assert!(!text.contains(marker), "marcador reservado: {text}");
    }
    text
}

fn happy_flow(guard: Option<&Path>) {
    let fixture = Fixture::new();
    let store = Store::open(&fixture.root).unwrap();
    let metadata =
        json!({"quando":"2026-11-23T12:00:00-03:00","quem":"construtora","familia":"OpenAI"});
    let serie: serde_json::Value =
        serde_json::from_str(include_str!("../../usehbn-nucleo/examples/serie.json")).unwrap();
    let answer = serie["blocos"][0]["perguntas"][0]["resposta"]["texto_literal"]
        .as_str()
        .unwrap()
        .to_owned();
    fixture.write_json(
        "entrada/entrevista.json",
        &json!({"serie":serie,"registro":metadata,"anterior":store.head().unwrap()}),
    );
    assert_honest(
        &fixture.run("entrevista", Some("entrada/entrevista.json"), guard),
        true,
    );
    // O mesmo número não sobrescreve registro, mesmo com cabeça atualizada.
    let mut duplicate: serde_json::Value =
        serde_json::from_str(&store.read("entrada/entrevista.json").unwrap()).unwrap();
    duplicate["anterior"] = json!(store.head().unwrap());
    fixture.write_json("entrada/entrevista.json", &duplicate);
    assert_honest(
        &fixture.run("entrevista", Some("entrada/entrevista.json"), guard),
        false,
    );
    let plan = "# Plano\n\n- Construir uma primeira parte útil. [resposta:s1-p1]\n";
    fs::write(fixture.root.join("entrada/plano.md"), plan).unwrap();
    let series_path = "entrevistas/serie-001.md";
    let series_content = store.read(series_path).unwrap();
    let files = vec![
        PackageFile {
            path: "hbn/entrada/plano.md".into(),
            content: plan.into(),
        },
        PackageFile {
            path: format!("hbn/{series_path}"),
            content: series_content.clone(),
        },
    ];
    let package = prepare_package(&files).unwrap();
    let request = json!({
        "cycle":"ciclo-001", "author":{"tipo":"model","modelo":"gpt-6-sol"},
        "reviewers":["gemini-4-neon-medium","claude-opus-5-5"], "files":["entrada/plano.md", series_path],
        "plan":"entrada/plano.md", "answers":[{"id":"s1-p1", "source":format!("hbn/{series_path}"), "text":answer}], "registro":metadata,"anterior":store.head().unwrap()
    });
    let previous_head = store.head().unwrap();
    for (field, false_value) in [("id", "s1-p999"), ("text", "Esta resposta não foi dada")] {
        let mut invalid = request.clone();
        invalid["answers"][0][field] = json!(false_value);
        fixture.write_json("entrada/pedidos-invalidos.json", &invalid);
        assert_honest(
            &fixture.run("pedidos", Some("entrada/pedidos-invalidos.json"), guard),
            false,
        );
        assert_eq!(store.head().unwrap(), previous_head);
    }
    fs::write(
        fixture.root.join("entrada/serie-avulsa.md"),
        &series_content,
    )
    .unwrap();
    let mut unrecorded = request.clone();
    unrecorded["files"]
        .as_array_mut()
        .unwrap()
        .push(json!("entrada/serie-avulsa.md"));
    unrecorded["answers"][0]["source"] = json!("hbn/entrada/serie-avulsa.md");
    fixture.write_json("entrada/pedidos-invalidos.json", &unrecorded);
    assert_honest(
        &fixture.run("pedidos", Some("entrada/pedidos-invalidos.json"), guard),
        false,
    );
    assert_eq!(store.head().unwrap(), previous_head);
    fs::write(
        fixture.root.join(series_path),
        series_content.replace("biblioteca", "outro projeto"),
    )
    .unwrap();
    fixture.write_json("entrada/pedidos.json", &request);
    assert_honest(
        &fixture.run("pedidos", Some("entrada/pedidos.json"), guard),
        false,
    );
    assert_eq!(store.head().unwrap(), previous_head);
    fs::write(fixture.root.join(series_path), &series_content).unwrap();
    let pedidos = assert_honest(
        &fixture.run("pedidos", Some("entrada/pedidos.json"), guard),
        true,
    );
    assert!(pedidos.contains(&package.id));
    let review = |model| json!({"model":model,"package_id":package.id,"hashes":"system_command","verdict":"ok","findings":[{"id":"baixo-1 🟢","severity":"low","security":false,"open":true,"open_cycles":3}],"received_last_part":true,"can_keep_all":true,"parts":[]});
    fixture.write_json("entrada/pareceres.json", &json!({
        "round":{"author":{"tipo":"model","modelo":"gpt-6-sol"},"reviewers":["gemini-4-neon-medium","claude-opus-5-5"],"package_id":package.id,"parts":[]},
        "reviews":[review("gemini-4-neon-medium"),review("claude-opus-5-5")],"files":["entrada/plano.md",series_path]
    }));
    let pareceres = assert_honest(
        &fixture.run("pareceres", Some("entrada/pareceres.json"), guard),
        true,
    );
    assert!(pareceres.contains("revisado sem a ferramenta hbn"));
    assert!(pareceres.contains("pode ter sido escrito por qualquer IA"));
    assert!(pareceres.contains("Pontos para o titular decidir:"));
    assert!(pareceres.contains("baixo-1 [marcador reservado omitido]"));
    let chain = assert_honest(&fixture.run("conferir-pasta", None, guard), true);
    assert!(chain.contains("corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta"));
    // Conteúdo recebido não vira comando de sistema.
    let injection = "`touch NUNCA-EXECUTAR` $(touch NUNCA-EXECUTAR)";
    fs::write(fixture.root.join("entrada/plano.md"), injection).unwrap();
    assert_honest(
        &fixture.run("pareceres", Some("entrada/pareceres.json"), guard),
        false,
    );
    assert!(!fixture._temp.path().join("NUNCA-EXECUTAR").exists());
    for operation in ["entrevista", "pedidos", "pareceres"] {
        assert_honest(
            &fixture.run(operation, Some("entrada/✅🟣🔍⚖️🤝🟢🔵.json"), guard),
            false,
        );
        assert_honest(&fixture.command(&[operation], guard), false);
    }
    assert_honest(&fixture.command(&["conferir-pasta"], guard), false);
}

#[test]
fn commands_succeed_and_errors_keep_notice_without_tool_markers() {
    happy_flow(None);
}

fn attach_monitor(command: &mut Command, library: &Path) {
    #[cfg(target_os = "macos")]
    command.env("DYLD_INSERT_LIBRARIES", library);
    #[cfg(target_os = "linux")]
    command.env("LD_PRELOAD", library);
    #[cfg(not(any(target_os = "macos", target_os = "linux")))]
    panic!("Monitor de rede não implementado neste sistema; não há prova de execução.");
}

#[test]
fn core_commands_never_call_network_apis_and_negative_control_is_caught() {
    let fixture = Fixture::new();
    let source = Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/support");
    let library = fixture._temp.path().join(if cfg!(target_os = "macos") {
        "deny_network.dylib"
    } else {
        "deny_network.so"
    });
    let probe = fixture._temp.path().join("try_network");
    let mut compiler = Command::new("cc");
    compiler
        .current_dir(fixture._temp.path())
        .env("TMPDIR", fixture._temp.path())
        .arg(if cfg!(target_os = "macos") {
            "-dynamiclib"
        } else {
            "-shared"
        })
        .args(["-fPIC", "-O0"])
        .arg(source.join("deny_network.c"))
        .arg("-o")
        .arg(&library);
    let compilation = compiler
        .output()
        .expect("compilador C necessário para a prova dinâmica de rede");
    assert!(
        compilation.status.success(),
        "{}",
        output_text(&compilation)
    );
    let compilation = Command::new("cc")
        .current_dir(fixture._temp.path())
        .env("TMPDIR", fixture._temp.path())
        .arg(source.join("try_network.c"))
        .args(["-O0", "-o"])
        .arg(&probe)
        .output()
        .unwrap();
    assert!(
        compilation.status.success(),
        "{}",
        output_text(&compilation)
    );
    for api in ["socket", "connect", "sendto", "sendmsg", "getaddrinfo"] {
        let mut command = Command::new(&probe);
        command.arg(api);
        attach_monitor(&mut command, &library);
        let result = command.output().unwrap();
        assert_eq!(
            result.status.code(),
            Some(97),
            "monitor inativo para {api}: {}",
            output_text(&result)
        );
        // Demonstra que o mesmo predicado que aceita a CLI rejeita o controle.
        assert!(!result.status.success());
    }
    happy_flow(Some(&library));
}
