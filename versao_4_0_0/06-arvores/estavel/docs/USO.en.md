# Local core usage

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** These examples exercise the local implementation; they do not record a real interview, real reviews or owner approval. Peer reviewers perform technical validation. The core organizes points, their sources and declared outcomes. Sources: J2 J1.2–J1.5 and R17 in the [source table](FONTES.md); executable contract in [core_cli.rs](../usehbn/src/core_cli.rs).

[Português](USO.md). Run these commands from the [workspace](../Cargo.toml) directory. Builds use [Cargo.lock](../Cargo.lock) without fetching dependencies. `instalar` belongs to the installer and uses HTTPS; the four core commands work locally. Sources: [CLI](../usehbn/src/main.rs), [installer networking](../usehbn/src/network.rs), J2 J1.4.

## Prepare an exercise

The working root must exist and be named `hbn`. Input JSON files reside inside it. `files` and `plan` paths are relative to that directory without `hbn/`; provenance `source` includes `hbn/`. Outside paths and symbolic links are rejected. Sources: [CLI adapter](../usehbn/src/core_cli.rs), [storage](../usehbn-nucleo/src/storage.rs).

```sh
mkdir -p hbn/entrada
cp usehbn/examples/entrevista.json hbn/entrada/entrevista.json
cp usehbn/examples/pedidos.json hbn/entrada/pedidos.json
cp usehbn/examples/pareceres.json hbn/entrada/pareceres.json
cp usehbn/examples/plano.md hbn/entrada/plano.md
cargo run --offline --locked -p usehbn -- conferir-pasta hbn
```

The last command displays the last chain link. An empty ledger starts with 64 zeroes. Each write request must set `anterior` to the exact observed last link; a stale head is rejected before writing. `quando`, `quem` and `familia` are explicit declarations by the request preparer, without identity or clock authentication. Sources: [storage](../usehbn-nucleo/src/storage.rs), J2 J1.2(b) and J1.4.

## Record a series

The [interview example](../usehbn/examples/entrevista.json) is a synthetic library exercise for an initially empty ledger. The [standalone series](../usehbn-nucleo/examples/serie.json) shows the model without the write envelope. For real work, fill speech, questions, alternatives, answers, source lines and hashes from the literal record; no example choice represents anyone's decision. Sources: [series model](../usehbn-nucleo/src/series.rs), R17 §§2 and 4.

```sh
cargo run --offline --locked -p usehbn -- entrevista hbn entrada/entrevista.json
cargo run --offline --locked -p usehbn -- conferir-pasta hbn
```

The first call creates `hbn/entrevistas/serie-001.md` with readable text and integral JSON, then appends a ledger record. Repeating a number cannot overwrite the series. From series 2 onward, the CLI reads the previous series, compares its hash with the ledger and checks interpretation continuity. When previous interpretations exist, the batch confirmation records `decisao`: `confirmada`, `recusada` or `correcao`; only `confirmada` allows advancing, without inferring a choice from free text. Interpretation never becomes authorization. Sources: [CLI](../usehbn/src/core_cli.rs), [series](../usehbn-nucleo/src/series.rs), J2 J1.2(a–b), R17 §4.9.

## Prepare review requests

In the [requests example](../usehbn/examples/pedidos.json), replace `PREENCHA_COM_O_ULTIMO_ELO_DE_CONFERIR_PASTA` with the link from the preceding output. Model names come from the [family table](../usehbn-nucleo/dados/familias.json); it is data, not automatic discovery of installed AI. The examples do not mean those models reviewed this delivery. Sources: [review rules](../usehbn-nucleo/src/reviews.rs), J2 J1.2(c,f).

The [example plan](../usehbn/examples/plano.md) uses `[resposta:s1-p1]`: series 1, question 1. `answers` associates that identifier with the literal series answer. The source must be in the package, match its ledger hash and contain a valid structured record. IDs and text are compared with the question's actual answer; unrelated files cannot serve as its source. A point without a tag or matching reference is labeled **sem fonte** (“no source”) for reviewer assessment. Sources: [CLI](../usehbn/src/core_cli.rs), [checklist extraction](../usehbn-nucleo/src/reviews.rs), J2 J1.2(e).

```sh
cargo run --offline --locked -p usehbn -- pedidos hbn entrada/pedidos.json
```

Output includes `Pacote SHA-256:` and `hbn/revisoes/ciclo-001/PROMPT-<familia>-NN.md` paths. Each file contains the integral package and lists for reviewers to mark **confere / não confere / não verificado** (“matches / does not match / not checked”). Numbering increases without overwrites. The program neither sends requests nor calls another AI. Sensitive-data screening occurs before writing: suspicion stops the request; a clear result does not prove that no secret exists. Sources: [reviews](../usehbn-nucleo/src/reviews.rs), [storage](../usehbn-nucleo/src/storage.rs), J2 J1.2(c–e) and J1.4.

## Read received reviews

The [review JSON](../usehbn/examples/pareceres.json) is a template for transcribing reviews actually received. Replace every `PREENCHA_COM_SHA256_DO_PACOTE` with the SHA-256 printed by `pedidos`. Keep the round's same files and models. The example's `hashes: not_checked` values do not claim verification; do not replace them with checks the reviewer did not perform. `verdict`, `findings`, `received_last_part` and `can_keep_all` must also reflect the real review. Sources: [Review and ReviewRound types](../usehbn-nucleo/src/reviews.rs), R17 §§7b.4–5 and 9.3.

```sh
cargo run --offline --locked -p usehbn -- pareceres hbn entrada/pareceres.json
```

The CLI recalculates the current package and applies rule 9.3. It displays the outcome, points for the next version and points requiring the owner's decision, including low findings persisting for three cycles. Any AI could have written a review on disk: this JSON does not authenticate its reviewer. “revisado sem a ferramenta hbn” remains without strong proof and does not authorize irreversible action. Sources: [review evaluation](../usehbn-nucleo/src/reviews.rs), J2 J1.3, R17 §9.3.

For split delivery, `round.part_contents` must exactly reconstruct the integral package; `round.parts` stores expected receipts derived by `part_receipts`. Every review includes its receipts and confirmation of the last part. Missing, divergent or summarized parts are rejected. Source: [part implementation and tests](../usehbn-nucleo/src/reviews.rs), R17 §7b.4.

## Understand verification

Every core-command output contains `(não verificado — sem a ferramenta hbn)`. `conferir-pasta` says “corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta”: the chain is consistent but unanchored and has no protection against rewriting by an AI with write access. The chain checks links, not identities or an external anchor. Ledger publication is atomic, but content file and ledger are not one transaction: an I/O failure can preserve a file with no confirmed ledger entry and an explicit error. Sources: [storage](../usehbn-nucleo/src/storage.rs), [CLI](../usehbn/src/core_cli.rs), J2 J1.3–J1.4.

Tests execute all four commands under network-API interception and check negative controls. This evidence covers the exercised paths and intercepted APIs, not deliberate direct system calls outside them. Results and platform are in [VERIFICACAO.md](VERIFICACAO.md); the test is [core_commands.rs](../usehbn/tests/core_commands.rs).

License: [AGPLv3](../LICENSE).
