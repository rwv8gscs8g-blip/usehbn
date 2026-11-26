// SPDX-License-Identifier: AGPL-3.0-only
#![forbid(unsafe_code)]
mod core_cli;

use std::{
    env,
    io::{self, IsTerminal, Write},
    process::ExitCode,
};
use usehbn::{FINGERPRINT, NOTICE, Result, fail, install};

const HELP: &str = "usehbn — instalador e núcleo local da V4 (EM CONSTRUÇÃO)\n\n\
Uso: usehbn\n\
     usehbn instalar [--de URL] [--sha256 HASH]\n\
     usehbn verificar\n\
     usehbn entrevista HBN PEDIDO.json\n\
     usehbn pedidos HBN PEDIDO.json\n\
     usehbn pareceres HBN PEDIDO.json\n\
     usehbn conferir-pasta HBN\n\
     usehbn --versao\n\
     usehbn --ajuda\n\n\
Sem argumentos: mostra o aviso aprovado e oferece instalar em ./usehbn/.\n\
instalar: HTTPS, SSHSIG com chave embutida e SHA-256 antes de abrir o ZIP.\n\
--de aceita somente a URL canônica do Release v4.0.0 do repositório\n\
rwv8gscs8g-blip/usehbn no GitHub. Sem espelhos nem outros protocolos.\n\
--sha256 substitui a consulta a SHA256SUMS assinado; não dispensa SSHSIG.\n\
verificar: reconfere offline assinatura, pacote, manifesto e arquivos instalados.\n\
Recusa sobrescrita, caminhos perigosos, links e pacotes grandes demais.\n\
Limites: ZIP 64 MiB; arquivo 32 MiB; expansão 256 MiB; 10000 entradas.\n\
Nunca executa nada do pacote.\n\n\
Não oferece travas da ferramenta hbn, biometria nem revisão automática.\n\
Não instala plugins de IA e não confere o conteúdo do seu projeto.\n\
Sem assinatura de sistema operacional: Gatekeeper/SmartScreen podem avisar.\n\
Confira a impressão digital abaixo no texto do titular no LinkedIn,\n\
fora do GitHub. Não há confirmação desse canal feita pelo programa.\n\
Os pedidos JSON e todos os arquivos de entrada ficam sob a pasta HBN, chamada hbn.\n\
O núcleo só organiza e mostra a rastreabilidade; a validação técnica cabe às revisoras de pares.\n\
O núcleo não abre conexões de rede e não executa conteúdo recebido.\n\
A conferência não é prova forte, não destrava ato sem volta nem cumpre r17 12.5.\n\
(não verificado — sem a ferramenta hbn)\n\
Licença: AGPLv3.\n";

#[derive(Debug, PartialEq)]
enum Command {
    Offer,
    Help,
    Version,
    Verify,
    Core {
        kind: String,
        root: String,
        request: Option<String>,
    },
    Install {
        url: Option<String>,
        hash: Option<String>,
    },
}

fn parse(args: &[String]) -> Result<Command> {
    let Some(first) = args.first() else {
        return Ok(Command::Offer);
    };
    if args.len() == 1 {
        match first.as_str() {
            "--ajuda" | "--help" | "-h" => return Ok(Command::Help),
            "--versao" | "--versão" | "--version" | "-V" => return Ok(Command::Version),
            "verificar" => return Ok(Command::Verify),
            _ => (),
        }
    }
    if matches!(
        first.as_str(),
        "entrevista" | "pedidos" | "pareceres" | "conferir-pasta"
    ) {
        let expected = if first == "conferir-pasta" { 2 } else { 3 };
        if args.len() != expected {
            return Err(fail(
                "Uso: usehbn COMANDO HBN [PEDIDO.json]. Consulte --ajuda.",
            ));
        }
        return Ok(Command::Core {
            kind: first.clone(),
            root: args[1].clone(),
            request: args.get(2).cloned(),
        });
    }
    if first != "instalar" {
        return Err(fail("Comando desconhecido. Use usehbn --ajuda."));
    }
    let (mut url, mut hash) = (None, None);
    let mut rest = args[1..].iter();
    while let Some(flag) = rest.next() {
        let slot = match flag.as_str() {
            "--de" => &mut url,
            "--sha256" => &mut hash,
            _ => return Err(fail("Opção desconhecida. Use usehbn --ajuda.")),
        };
        if slot.is_some() {
            return Err(fail("Opção repetida."));
        }
        *slot = Some(
            rest.next()
                .filter(|value| !value.starts_with("--"))
                .ok_or_else(|| fail("Falta valor para a opção."))?
                .clone(),
        );
    }
    usehbn::network::package_url(url.as_deref())?;
    if let Some(ref value) = hash {
        usehbn::crypto::normalize_hash(value)?;
    }
    Ok(Command::Install { url, hash })
}

fn run() -> Result<()> {
    match parse(&env::args().skip(1).collect::<Vec<_>>())? {
        Command::Core {
            kind,
            root,
            request,
        } => {
            let output = core_cli::run(&kind, std::path::Path::new(&root), request.as_deref())
                .map_err(fail)?;
            println!(
                "{}\n{}",
                core_cli::safe_output(&output),
                usehbn_nucleo::NOTICE
            );
        }
        Command::Help => println!("{HELP}\nChave do titular: {FINGERPRINT}"),
        Command::Version => println!(
            "usehbn {}\nFonte SHA-256: {}\nAlvo: {}\nCompilador: {}\nLicença: AGPLv3",
            env!("CARGO_PKG_VERSION"),
            env!("USEHBN_SOURCE_SHA256"),
            env!("USEHBN_BUILD_TARGET"),
            env!("USEHBN_RUSTC")
        ),
        Command::Verify => {
            let count = install::verify(&env::current_dir()?.join("usehbn"))?;
            println!(
                "Assinatura, pacote e manifesto conferidos: {count} arquivos. Isso não é uma revisão do projeto pela ferramenta hbn."
            );
        }
        Command::Install { url, hash } => {
            println!(
                "Aviso aprovado para registro em disco sem hbn:\n{}",
                NOTICE.trim()
            );
            let count = install::install(&env::current_dir()?, url.as_deref(), hash.as_deref())?;
            println!(
                "Instalação concluída: {count} arquivos em usehbn/. Leia usehbn/INICIO.md; diga à sua IA: usehbn."
            );
        }
        Command::Offer => {
            println!(
                "Aviso aprovado para registro em disco sem hbn:\n{}",
                NOTICE.trim()
            );
            println!("Este modo instala os textos; a entrevista começa na sua IA.");
            if !io::stdin().is_terminal() {
                println!("Para instalar na pasta atual, execute: usehbn instalar");
                return Ok(());
            }
            print!("Instalar em ./usehbn/? [s/N] ");
            io::stdout().flush()?;
            let mut answer = String::new();
            io::stdin().read_line(&mut answer)?;
            if matches!(answer.trim().to_lowercase().as_str(), "s" | "sim") {
                let count = install::install(&env::current_dir()?, None, None)?;
                println!(
                    "Instalação concluída: {count} arquivos. Leia usehbn/INICIO.md; diga à sua IA: usehbn."
                );
            } else {
                println!("Instalação não iniciada.");
            }
        }
    }
    Ok(())
}

fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!(
                "usehbn: {}\n{}",
                core_cli::safe_output(&error.to_string()),
                usehbn_nucleo::NOTICE
            );
            ExitCode::FAILURE
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    fn parse_words(words: &[&str]) -> Result<Command> {
        parse(&words.iter().map(|s| s.to_string()).collect::<Vec<_>>())
    }
    #[test]
    fn cli_is_strict() {
        assert_eq!(parse_words(&[]).unwrap(), Command::Offer);
        assert_eq!(parse_words(&["verificar"]).unwrap(), Command::Verify);
        assert_eq!(parse_words(&["--versao"]).unwrap(), Command::Version);
        for words in [
            vec!["verificar", "extra"],
            vec!["instalar", "--de"],
            vec!["instalar", "--sha256", "xyz"],
            vec!["instalar", "--sim"],
            vec!["instalar", "--de", "--sha256"],
        ] {
            assert!(parse_words(&words).is_err());
        }
    }
}
