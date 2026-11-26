HOT_VERSION: versao_3_0_0 | BOOT: versao_3_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Verificação interna dos guards

**EM CONSTRUÇÃO.** Evidência interna da família OpenAI. Não é parecer externo e não satisfaz o quórum de duas famílias.

Comando executado na oficina C6-final, a partir de sua pasta: `bash base/versao_4_0_0/guards/tests/run-guard-tests.sh`. Resultado final observado em 24/11/2026: **134 casos passaram, saída 0**. Linha final da execução:

```text
HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM | RESULTADO: 134 casos passaram; chaves sintéticas e repositórios removidos ao sair.
```

As chaves sintéticas e os repositórios temporários foram removidos. Nenhuma chave privada do titular foi acessada.

A suíte cobre o primeiro registro assinado; ausência de assinatura, namespace errado, manifesto divergente e marcador de transporte residual; alterações protegidas, inclusive `site/templates/` e `site/config.toml`; recusa de arquivo solto em `.github/`; hash e cobertura incorretos; reuso de autorização, chave candidata falsa, modo e deleção; privacidade com UUIDv7, impressões sintéticas e lista local; exceções `sha256` que suspendem apenas padrões genéricos, preservando impressões e termos locais, e passagem de `LICENSE` sem exceção; identidade pública sintética aceita apenas em autor, responsável e etiqueta anotada; outro e-mail, termo barrado na mensagem, marcador não preenchido e lista de identidade sem assinatura recusados; impressão nova aplicada ao arquivo, à mensagem e à etiqueta no próprio registro, com a impressão do pai preservada na conferência da mudança; `commit-msg`, `pre-push` e CI, inclusive recusa de ref enviada fora de `HEAD`; divergência entre índice e árvore de trabalho; arquivos não rastreados; múltiplos registros, merge e rollback. Fonte reproduzível: [test_guards.py](tests/test_guards.py).

Os hashes das três referências `sha256` foram conferidos com `shasum -a 256`: `reviews.rs` = `ecef81e1b6aa40b433f3210a5a952816c162f4a67e1b62933e42752c5335a3b2`; `construir.py` = `d2e8b1762c3ccb18ada4fd67251d324563bd013632227f9e6931e3120b0f047c`; `typer.md` = `c3ba0b105653e4bcf1f61df66e3cc329a18d439d359a61bfe1e91986b4bd4a09`. A política entregue mantém esses hashes. Os testes alteram apenas cópias sintéticas da política.

A revisão complementar entre agentes da própria OpenAI identificou dois pontos corrigidos antes desta rodada: aceitar árvore de qualquer pai num merge permitia rollback, e restringir UUID a versões antigas deixava identificadores mais novos passar. O verificador agora exige ancestralidade de base em cada registro e pai já conferido; a expressão de UUID cobre todo o formato canônico. Isso continua sendo verificação interna.

## Bytes conferidos após a suíte

SHA-256 de todos os demais arquivos em `guards/`. Este próprio relatório não pode conter seu hash sem mudar os próprios bytes. Os três textos em `origem-v3/` são históricos; a suíte não os executa.

| Arquivo | SHA256 |
|---|---|
| `README.md` | `c939f5adff6619148c67a6ed18ed88d054598d0f3c67e8ac72e4bdb6b6bc1850` |
| `hbn-guards-runner.sh` | `65912a9a1842efaf029074b5bdb07e265c91e1e1ef9557215600a56516852342` |
| `ci-entry.sh` | `8e2945978d0df83b95c01e20283c7455b0236a6e38fef042eaa192572a7ba9c3` |
| `verify.py` | `f9c1fd7c7e68a182774abf56caf2e8ba73923ce368d7f6797df951cf2c1e2733` |
| `gerar-impressoes.py` | `4c0bb31d3848e19568cef2b9cc1e58edd22897e1fb9b3d7e2c48860a0a16a4f4` |
| `privacidade-excecoes.txt` | `fec2bc7613cbf6cefeba9ec257406701c6e9ca5b18e73a4960e9060cc7bf43c4` |
| `privacidade-impressoes.txt` (15 linhas) | `67b8f1087f3e3ccb14a94a851520f83efba0b085e0d5c09599c2b0c63b561812` |
| `identidade-publica.json` (marcadores de transporte) | `ce7a7395bb98721645def39662ca68dbfac9f3533489cbb22e3746ff82ac582d` |
| `tests/run-guard-tests.sh` | `2d3849f9a9847248512b58025bedc04e9b76b8b3e748af7d8fb79dec79a20a92` |
| `tests/test_guards.py` | `6daef0d36505ee536316788e77cc4042fad1b851492dd647f94c2358e929609f` |
| `origem-v3/README.md` | `5585c0892f37ac955607f050f3d5fa904bffa644d0979b231d422cce4fdac7e1` |
| `origem-v3/adversarial-battery.sh.txt` | `6617a0a3c169bb5cb9eba7dc8ced27cd4383876d68b59a6ed4a397d81b867276` |
| `origem-v3/jaula-adversarial-battery.sh.txt` | `2c767cca2f568726a7b301c9af8e7318c6dbbb8faa20062dea1d5841c3459d97` |
| `origem-v3/run-guard-tests.sh.txt` | `f6bb0cee557ab07550c3544c6de2f07123b33187f07780ba965ac9666e48ffc6` |

## Fontes e limites

Plano v3, §§3, 4 e 6; plano v4, §§B, C, D, G e I; pareceres da rodada 5; referência histórica dos guards da v3. Fontes do dossiê privado identificadas em [90-ponte-legado](../90-ponte-legado/INDICE.md). Gabaritos limpos e hashes originais em [origem-v3](origem-v3/README.md).

O arquivo `privacidade-impressoes.txt` contém 15 impressões geradas na máquina do titular; a cobertura foi conferida com a lista legível local, conforme o relato de origem. Esta oficina não recebeu a lista legível e não repetiu a cobertura dos termos reais. As impressões SHA-256 não usam segredo: quem já conhece ou suspeita de um termo pode confirmar um palpite. Os testes usam somente identidade e termos sintéticos. A lista de identidade ainda tem o marcador literal e não tem a assinatura do titular, por isso a árvore desta oficina falha fechada antes do primeiro registro real.

Não verificado: repetição da cobertura dos nomes reais com a lista local, varredura do `.zip` final, execução no GitHub, rulesets e identidade produzida por merge remoto, assinaturas do titular, manifesto final do transporte, montagem Linux ARM, rotação de chave ou segredos fora dos padrões documentados. O manifesto final não foi gerado. Só o contrato técnico de autorização SSHSIG foi ensaiado com chaves sintéticas. A montagem local Rust e o site são registrados em [VERIFICACAO da Árvore Estável](../06-arvores/estavel/docs/VERIFICACAO.md) e no relato da construtora.

---
useHBN v4 · AGPLv3 · [Licença](../LICENSE).
