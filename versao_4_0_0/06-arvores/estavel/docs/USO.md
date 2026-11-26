# Uso local do núcleo

**EM CONSTRUÇÃO.** Estes exemplos exercitam a implementação local; não registram uma entrevista real, pareceres reais ou aprovação do titular. A validação técnica cabe às revisoras de pares. O núcleo organiza os pontos, suas fontes e os resultados declarados. Fontes: J2 J1.2–J1.5 e R17 na [tabela de fontes](FONTES.md); contrato executável em [core_cli.rs](../usehbn/src/core_cli.rs).

[English](USO.en.md). Execute os comandos abaixo a partir da pasta do [workspace](../Cargo.toml). A montagem usa o [Cargo.lock](../Cargo.lock), sem buscar dependências na rede. O comando `instalar` pertence ao instalador e usa HTTPS; os quatro comandos do núcleo trabalham localmente. Fontes: [CLI](../usehbn/src/main.rs), [rede do instalador](../usehbn/src/network.rs) e J2 J1.4.

## Preparar um exercício

A pasta raiz de trabalho deve existir e chamar-se `hbn`. Os arquivos JSON de entrada ficam dentro dela. Os caminhos `files` e `plan` são relativos a essa pasta, sem prefixo `hbn/`; o campo de proveniência `source` usa `hbn/`. Caminhos fora da pasta e links simbólicos são recusados. Fontes: [adaptador CLI](../usehbn/src/core_cli.rs) e [armazenamento](../usehbn-nucleo/src/storage.rs).

```sh
mkdir -p hbn/entrada
cp usehbn/examples/entrevista.json hbn/entrada/entrevista.json
cp usehbn/examples/pedidos.json hbn/entrada/pedidos.json
cp usehbn/examples/pareceres.json hbn/entrada/pareceres.json
cp usehbn/examples/plano.md hbn/entrada/plano.md
cargo run --offline --locked -p usehbn -- conferir-pasta hbn
```

O último comando mostra o último elo. Um livro vazio começa com 64 zeros. Em cada pedido de gravação, `anterior` precisa ser exatamente o último elo observado; uma cabeça antiga é recusada antes da escrita. `quando`, `quem` e `familia` são declarações explícitas de quem prepara o pedido, sem autenticação de pessoa ou relógio. Fontes: [armazenamento](../usehbn-nucleo/src/storage.rs), J2 J1.2(b) e J1.4.

## Registrar uma série

O [exemplo de entrevista](../usehbn/examples/entrevista.json) contém um exercício sintético sobre biblioteca e um livro inicialmente vazio. A [série isolada](../usehbn-nucleo/examples/serie.json) mostra o formato do modelo sem o envelope de gravação. Em trabalho real, preencha a fala, as perguntas, alternativas, respostas, linhas de origem e hashes a partir do registro literal; nenhuma escolha do exemplo vale como decisão de alguém. Fontes: [modelo de séries](../usehbn-nucleo/src/series.rs), R17 §§2 e 4.

```sh
cargo run --offline --locked -p usehbn -- entrevista hbn entrada/entrevista.json
cargo run --offline --locked -p usehbn -- conferir-pasta hbn
```

A primeira chamada cria `hbn/entrevistas/serie-001.md`, com texto legível e JSON integral, e acrescenta o registro ao livro. Repetir o número não sobrescreve a série. A partir da segunda série, a CLI lê a série anterior, compara seu hash com o livro e confere a sucessão das interpretações. Quando há interpretações anteriores, a confirmação em lote registra `decisao`: `confirmada`, `recusada` ou `correcao`; só `confirmada` permite avançar, sem inferir escolha do texto livre. Interpretação não vira autorização. Fontes: [CLI](../usehbn/src/core_cli.rs), [séries](../usehbn-nucleo/src/series.rs), J2 J1.2(a–b) e R17 §4.9.

## Preparar pedidos de revisão

No [exemplo de pedidos](../usehbn/examples/pedidos.json), substitua `PREENCHA_COM_O_ULTIMO_ELO_DE_CONFERIR_PASTA` pelo elo da saída anterior. Os nomes dos modelos vêm da [tabela de famílias](../usehbn-nucleo/dados/familias.json); o arquivo é dado, não descoberta automática de uma IA instalada. Os exemplos não significam que essas IAs já revisaram esta entrega. Fontes: [regras de revisão](../usehbn-nucleo/src/reviews.rs), J2 J1.2(c,f).

O [plano de exemplo](../usehbn/examples/plano.md) contém a marca `[resposta:s1-p1]`: série 1, pergunta 1. `answers` liga esse identificador à resposta literal da série. A origem precisa estar no pacote, ter hash correspondente no livro e conter o registro estruturado válido. IDs e texto são comparados à resposta da pergunta; arquivos avulsos não servem como fonte. Um ponto sem marca ou sem vínculo fica **sem fonte**, para a revisora avaliar. Fontes: [CLI](../usehbn/src/core_cli.rs) e [extração da lista](../usehbn-nucleo/src/reviews.rs), J2 J1.2(e).

```sh
cargo run --offline --locked -p usehbn -- pedidos hbn entrada/pedidos.json
```

A saída traz `Pacote SHA-256:` e os caminhos `hbn/revisoes/ciclo-001/PROMPT-<familia>-NN.md`. Cada arquivo contém o pacote integral e listas para as revisoras marcarem **confere / não confere / não verificado**. A numeração aumenta sem sobrescrita. O programa não envia esses pedidos nem chama outra IA. A busca de dados sensíveis ocorre antes da gravação: suspeita interrompe o pedido; ausência de suspeita não prova ausência de segredo. Fontes: [revisões](../usehbn-nucleo/src/reviews.rs), [armazenamento](../usehbn-nucleo/src/storage.rs), J2 J1.2(c–e) e J1.4.

## Ler pareceres recebidos

O [JSON de pareceres](../usehbn/examples/pareceres.json) é um modelo para transcrever os pareceres efetivamente recebidos. Substitua cada `PREENCHA_COM_SHA256_DO_PACOTE` pelo SHA-256 exibido por `pedidos`. Mantenha os mesmos arquivos e modelos da rodada. Os valores `hashes: not_checked` do exemplo não alegam conferência; não os troque por uma conferência que a revisora não fez. Os campos `verdict`, `findings`, `received_last_part` e `can_keep_all` também devem refletir o parecer real. Fontes: [tipos Review e ReviewRound](../usehbn-nucleo/src/reviews.rs), R17 §§7b.4–5 e 9.3.

```sh
cargo run --offline --locked -p usehbn -- pareceres hbn entrada/pareceres.json
```

A CLI recalcula o pacote atual e aplica a regra 9.3. Exibe o resultado, os pontos para a próxima versão e os pontos que pedem decisão do titular, inclusive os baixos persistentes por três ciclos. Um parecer em disco pode ter sido escrito por qualquer IA: esse JSON não autentica a revisora. Resultado “revisado sem a ferramenta hbn” continua sem prova forte e não autoriza ato sem volta. Fontes: [avaliação dos pareceres](../usehbn-nucleo/src/reviews.rs), J2 J1.3 e R17 §9.3.

Se o envio foi dividido, `round.part_contents` precisa recompor exatamente o pacote integral, e `round.parts` guarda os recibos esperados, calculados por `part_receipts`. Cada parecer informa seus recibos e o recebimento da última parte. Parte omitida, divergente ou resumida é recusada. Fonte: [implementação e testes das partes](../usehbn-nucleo/src/reviews.rs), R17 §7b.4.

## Entender a conferência

Toda saída dos comandos do núcleo inclui `(não verificado — sem a ferramenta hbn)`. `conferir-pasta` informa: “corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta”. A corrente verifica consistência dos elos; não autentica autores nem substitui âncora externa. A publicação do livro é atômica, mas arquivo de conteúdo e livro não formam uma transação única: falha de E/S pode preservar um arquivo ainda sem registro confirmado, com erro explícito. Fontes: [armazenamento](../usehbn-nucleo/src/storage.rs), [CLI](../usehbn/src/core_cli.rs), J2 J1.3–J1.4.

Os testes executam os quatro comandos sob interceptação de APIs de rede e verificam controles negativos. Essa prova cobre os fluxos executados e as APIs interceptadas, não uma chamada de sistema deliberada fora delas. Resultados e plataforma ficam em [VERIFICACAO.md](VERIFICACAO.md); o teste é [core_commands.rs](../usehbn/tests/core_commands.rs).

Licença: [AGPLv3](../LICENSE).
