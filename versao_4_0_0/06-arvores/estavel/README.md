# Árvore Estável em Rust

**EM CONSTRUÇÃO.** O nome da pasta indica a árvore de destino. A promoção exige testes passando, revisão de duas famílias e **aprovado do titular**. Fonte: J2 J1.1–J1.5 em [FONTES](docs/FONTES.md); situação efetiva em [ESTADO](ESTADO.md).

O workspace tem `usehbn-nucleo` (biblioteca local) e `usehbn` (CLI e instalador). O núcleo organiza a rastreabilidade; **a validação técnica é feita pelas revisoras de pares**. Não é a ferramenta `hbn`, não fornece suas garantias A–G, não autentica pessoas ou pareceres, não autoriza atos sem volta e não cumpre o r17 §12.5. Fontes: J2 J1.2–J1.4, R17 §7b.5/9.3 e SEG, em [FONTES](docs/FONTES.md).

## Montar e testar

Rust mínimo declarado: 1.89; execução conferida com a versão indicada em [VERIFICACAO](docs/VERIFICACAO.md). A biblioteca não usa cliente de rede. O instalador usa HTTPS somente quando chamado para instalar. Dependências pinadas e lock do workspace: [Cargo.toml](Cargo.toml), [Cargo.lock](Cargo.lock).

```sh
cargo test --offline --locked
cargo clippy --offline --locked -- -D warnings
python3 scripts/construir.py build
```

Os comandos Cargo acima são para desenvolvimento. O binário candidato a publicação sai somente de `python3 scripts/construir.py build` ou do fluxo de release: ambos aplicam o remapeamento e conferem o executável. `cargo build` direto não faz essas conferências e pode gravar caminhos locais no executável. O script apaga o temporário ao terminar; `target/` continua local e deve ser excluído antes de copiar a árvore. A verificação dinâmica sem rede requer compilador C (`cc`) em macOS ou Linux; a suíte falha explicitamente onde o monitor não existe. O teste intercepta APIs de rede e usa controles negativos; não prova resistência a código futuro que use chamadas diretas ao sistema. Procedimento com remapeamento de caminhos, inventário de dependências e resultados em [VERIFICACAO](docs/VERIFICACAO.md).

## Artefatos do lançamento v4.0.0

O lançamento prevê **Mac Apple Silicon**, **Linux ARM** e `usehbn-v4.0.0.zip`. O titular monta cada executável **localmente no sistema de destino**, confirma o alvo com `rustc -vV`, executa `cargo test --offline --locked` e `python3 scripts/construir.py build`, e confere o SHA-256 mostrado pelo script. No Mac (`aarch64-apple-darwin`), copia `target/release/usehbn` como `usehbn-macos-arm64`; no Linux ARM (`aarch64-unknown-linux-gnu`), como `usehbn-linux-arm64`. O `.zip` vem da exportação limpa da árvore integrada, não deste script.

Antes de anexar os arquivos ao Release, o titular reúne **uma única** `SHA256SUMS` com os hashes dos dois binários e do `.zip`, confere os arquivos, assina essa lista com SSHSIG no namespace `usehbn-binarios` e assina o próprio `.zip` no namespace `usehbn-pacote`. Assim os binários são cobertos pela lista assinada pelo titular. Essas montagens, assinaturas e a publicação ainda precisam ser comprovadas. Os binários de Windows e Linux x86_64 ficam para a primeira Quarta; nesses sistemas, o caminho do lançamento é conferir e usar o `.zip` manualmente. O [fluxo Linux x86_64](../../../.github/workflows/release.yml) é apenas manual até lá e prepara um `SHA256SUMS` unificado candidato para o titular conferir, assinar e publicar.

## Usar

```sh
usehbn instalar
usehbn entrevista hbn pedidos/entrevista.json
usehbn pedidos hbn pedidos/revisao.json
usehbn pareceres hbn pedidos/pareceres.json
usehbn conferir-pasta hbn
usehbn --ajuda
```

A pasta `hbn` precisa existir; os pedidos JSON ficam dentro dela. O segundo caminho é relativo a `hbn`, sem repetir esse prefixo. Os modelos e campos estão em [USO](docs/USO.md). A CLI é um adaptador de dados para a IA: não inventa perguntas, não oferece integração com modelos e não chama revisoras. Perguntas, alternativas, respostas literais, origens e interpretações vêm da entrevista humana. A ausência de resposta continua pendência.

As verificações de canais e origens são estruturais sobre os registros fornecidos: conferem os campos, o inventário declarado e os hashes das linhas, mas não autenticam a execução dos comandos nem a fala humana. A decisão do lote de interpretações é explícita (`confirmada`, `recusada` ou `correcao`); o núcleo não a infere do texto e só permite avançar com `confirmada`. Um ajuste da entrevista precisa indicar uma nova versão do módulo e um pedido de revisão, mas essas referências não comprovam que os respectivos arquivos existem. Cabe às revisoras conferir essas evidências. Fontes: R17 §2/4 e implementação em [series.rs](usehbn-nucleo/src/series.rs).

`entrevista` valida a série e guarda leitura humana e JSON integral em `hbn/entrevistas/serie-NNN.md`. Uma série posterior confere a anterior contra seu último hash registrado. `pedidos` lê os arquivos completos, para diante de suspeita de segredo ou dado pessoal e cria `PROMPT-<familia>-NN.md` sem sobrescrita. A varredura é heurística: não certifica privacidade. O plano identifica respostas com `[resposta:ID]`; sem ligação inequívoca, a lista informa **sem fonte**. Cada revisora recebe os pontos para marcar **confere / não confere / não verificado**.

`pareceres` confere a identificação do pacote atual e aplica r17 §9.3: todas as revisoras configuradas precisam ter parecer válido; dois ok de famílias elegíveis e nenhum alto de segurança aberto. Com duas revisoras, qualquer devolver devolve; com três ou mais, um devolver sem alto de segurança pode deixar pontos para a próxima versão. Baixos abertos por três ciclos vão ao titular. Sem a ferramenta, até hashes não conferidos são aceitos se declarados fielmente, conforme §7b.5; isso não é prova forte. Um parecer gravado no disco pode ter sido escrito por qualquer IA.

Toda saída dos comandos do núcleo, inclusive erro, traz **(não verificado — sem a ferramenta hbn)**. A CLI remove marcadores reservados da apresentação mesmo quando vierem nos dados. A cópia integral preservada no registro é dado de origem, não emissão de prova. `conferir-pasta` diz: **corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta**. Fonte: J2 J1.3; implementação em [core_cli.rs](usehbn/src/core_cli.rs).

## Limites de segurança e recuperação

A classe vem do caminho. Revisões, originais e entregas aprovadas/revisadas não são sobrescritos. `.md` diretamente em decisões e entrevistas admitem apenas acréscimo preservando o começo e com hash anterior correto; versões novas usam arquivos novos. Caminhos absolutos, recuos, nomes ambíguos e links simbólicos são recusados. O conteúdo lido nunca é executado. Fonte: [storage.rs](usehbn-nucleo/src/storage.rs), J2 J1.4 e R17 §3.3/8.

As gravações cooperantes usam a mesma trava do livro, conferem toda a corrente e o último elo esperado e trocam o livro por arquivo temporário sincronizado. Uma falha antes da troca conserva o livro anterior; falha de sincronização posterior exige conferência do disco. Arquivos de entrega e livro **não são uma transação conjunta**: uma interrupção entre os dois pode deixar arquivo órfão, preservado para inspeção. Releia o livro e compare os hashes antes de retomar; não apague um prompt para reutilizar seu número. O programa não toma uma trava deixada por outro processo à força.

As travas são cooperativas; não há membrana contra outro processo da mesma conta. A checagem de componentes e `O_NOFOLLOW` nos arquivos Unix recusa links existentes, mas não promete eliminar corrida maliciosa que troque diretórios ancestrais durante a operação. Limite de engenharia: 32 MiB por arquivo/livro; nomes ASCII simples. Fonte e alternativa considerada em [DECISOES](docs/DECISOES.md).

A tabela única [familias.json](usehbn-nucleo/dados/familias.json) fica no caminho que J2 manda proteger pelo guard (b). Esta árvore não instala esse guard; a integração ainda precisa aplicá-lo. Cadastro não prova qual modelo rodou. O modelo novo só revisa após entrar na tabela; ajuste herda a família de origem. Fontes: R17 §14, série 6 respostas 19–20, J2 J1.2(f).

## Instalador e contribuição

`instalar` usa origem fixa HTTPS, SSHSIG embutido, SHA-256, limites de ZIP e recusa de travessia/links/sobrescrita. Nunca executa o pacote. `usehbn verificar` continua disponível para reconferir a instalação local sem rede. Não foram feitos download real, assinatura do titular, publicação, assinatura de sistema operacional ou ensaios Windows/Linux nesta entrega. Gatekeeper/SmartScreen podem avisar. Fontes: V3 §5, V4 B/G, [decisão 0012](../../08-historia/decisoes/0012-serie-10-lancamento-da-v4.md) e código em [usehbn](usehbn/src/lib.rs).

Contribuições exigem fonte, caso negativo e revisão. A promoção continua dependente dos pares e do titular. Licença [AGPLv3 integral](LICENSE). [English](README.en.md).
