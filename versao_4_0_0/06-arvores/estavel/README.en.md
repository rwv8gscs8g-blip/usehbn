# Stable Tree in Rust

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** The folder name identifies the destination tree. Promotion requires passing tests, review by two families, and **the holder's approval**. Source: J2 J1.1–J1.5 in [SOURCES](docs/FONTES.en.md); actual status in [STATE](ESTADO.en.md).

The workspace contains `usehbn-nucleo` (the local library) and `usehbn` (the CLI and installer). The core organizes traceability; **peer reviewers perform the technical validation**. It is not the `hbn` tool, does not provide its A–G guarantees, does not authenticate people or reviews, does not authorize irreversible actions, and does not satisfy r17 §12.5. Sources: J2 J1.2–J1.4, R17 §7b.5/9.3, and SEG in [SOURCES](docs/FONTES.en.md).

## Build and test

Declared minimum Rust version: 1.89; execution was checked with the version listed in [VERIFICATION](docs/VERIFICACAO.md). The library does not use a network client. The installer uses HTTPS only when invoked to install. Pinned dependencies and workspace lock: [Cargo.toml](Cargo.toml), [Cargo.lock](Cargo.lock).

```sh
cargo test --offline --locked
cargo clippy --offline --locked -- -D warnings
python3 scripts/construir.py build
```

The Cargo commands above are for development. A binary intended for release must come from `python3 scripts/construir.py build` or the release workflow: both remap paths and inspect the executable. A direct `cargo build` skips those checks and may embed local paths in the executable. The script removes its temporary directory when it finishes; `target/` remains local and must be excluded before copying the tree. The dynamic network prohibition check requires a C compiler (`cc`) on macOS or Linux; the suite fails explicitly where the monitor is unavailable. The test intercepts networking APIs and uses negative controls; it does not prove resistance to future code that makes direct system calls. The procedure for path remapping, the dependency inventory, and the results are in [VERIFICATION](docs/VERIFICACAO.en.md).

## v4.0.0 launch artifacts

The launch provides for **Mac Apple Silicon**, **Linux ARM**, and `usehbn-v4.0.0.zip`. The holder builds each executable **locally on its target system**, checks the target with `rustc -vV`, runs `cargo test --offline --locked` and `python3 scripts/construir.py build`, and checks the SHA-256 printed by the script. On Mac (`aarch64-apple-darwin`), the holder copies `target/release/usehbn` as `usehbn-macos-arm64`; on Linux ARM (`aarch64-unknown-linux-gnu`), as `usehbn-linux-arm64`. The `.zip` comes from a clean export of the integrated tree, not from this script.

Before attaching files to the Release, the holder prepares **one** `SHA256SUMS` covering both binaries and the `.zip`, checks those files, signs the list with SSHSIG under `usehbn-binarios`, and signs the `.zip` itself under `usehbn-pacote`. Thus the holder's signed list covers the binaries. These builds, signatures, and publication still require evidence. Windows and Linux x86_64 binaries are due on the first Wednesday; users of those systems use and verify the `.zip` manually at launch. The [Linux x86_64 workflow](../../../.github/workflows/release.yml) is manual until then and prepares a unified `SHA256SUMS` candidate for the holder to check, sign, and publish.

## Usage

```sh
usehbn instalar
usehbn entrevista hbn pedidos/entrevista.json
usehbn pedidos hbn pedidos/revisao.json
usehbn pareceres hbn pedidos/pareceres.json
usehbn conferir-pasta hbn
usehbn --ajuda
```

The `hbn` folder must exist; JSON requests belong inside it. The second path is relative to `hbn`, without repeating that prefix. Models and fields are described in [USAGE](docs/USO.md). The CLI is a data adapter for the AI: it does not invent questions, integrate with models, or call reviewers. Questions, alternatives, literal answers, sources, and interpretations come from the human interview. An unanswered question remains pending.

Channel and source checks are structural checks of the supplied records: they check fields, the declared inventory, and line hashes, but do not authenticate command execution or human speech. The interpretation batch decision is explicit (`confirmada`, `recusada`, or `correcao`: confirmed, refused, or correction); the core does not infer it from the text and permits advancement only with `confirmada`. An interview adjustment must identify a new module version and a review request, but these references do not prove that the corresponding files exist. Reviewers must check that evidence. Sources: R17 §2/4 and the implementation in [series.rs](usehbn-nucleo/src/series.rs).

`entrevista` validates the series and saves both a human-readable view and the complete JSON in `hbn/entrevistas/serie-NNN.md`. A later series checks the previous one against its last recorded hash. `pedidos` reads complete files, stops on suspected secrets or personal data, and creates `PROMPT-<familia>-NN.md` without overwriting. The scan is heuristic: it does not certify privacy. The plan identifies answers through `[resposta:ID]`; without an unambiguous link, the checklist reports **sem fonte** (no source). Each reviewer receives the points to mark **confere / não confere / não verificado** (matches / does not match / not verified).

`pareceres` checks the current package identifier and applies r17 §9.3: every configured reviewer must provide a valid review; two eligible families must say OK, with no open high-severity security finding. With two reviewers, any return decision returns the work; with three or more, a return without a high-severity security finding may leave points for the next version. Low findings open for three cycles go to the holder. Without the tool, even unchecked hashes are accepted when faithfully declared, as allowed by §7b.5; this is not strong proof. Any AI could have written a review stored on disk.

Every core command output, including errors, carries **(não verificado — sem a ferramenta hbn)** (not verified — without the hbn tool). The CLI removes reserved markers from its presentation even when they arrive in data. The complete copy preserved in the record is source data, not an emitted proof. `conferir-pasta` says: **corrente íntegra, ainda sem âncora — sem proteção contra reescrita por uma IA que escreva na pasta** (intact chain, still without an anchor — no protection against rewriting by an AI with write access to the folder). Source: J2 J1.3; implementation in [core_cli.rs](usehbn/src/core_cli.rs).

## Security and recovery limits

The path determines the class. Reviews, originals, and approved/reviewed deliveries are never overwritten. `.md` files directly inside decisions and interviews permit only appends that preserve the beginning and provide the correct previous hash; new versions use new files. Absolute paths, parent traversal, ambiguous names, and symbolic links are rejected. Read content is never executed. Sources: [storage.rs](usehbn-nucleo/src/storage.rs), J2 J1.4, and R17 §3.3/8.

Cooperating writes share the ledger lock, check the whole chain and the expected last link, and replace the ledger through a synchronized temporary file. A failure before replacement preserves the previous ledger; a later synchronization failure requires checking the disk. Delivery files and the ledger **do not form a joint transaction**: an interruption between them can leave an orphan file, preserved for inspection. Reread the ledger and compare hashes before resuming; do not delete a prompt to reuse its number. The program does not forcibly take a lock left by another process.

Locks are cooperative; there is no membrane against another process running under the same account. Component checks and `O_NOFOLLOW` on Unix files reject existing links, but do not promise to eliminate a malicious race that swaps ancestor directories during an operation. Engineering limit: 32 MiB per file/ledger; simple ASCII names. The source and alternative considered are in [DECISIONS](docs/DECISOES.en.md).

The single [familias.json](usehbn-nucleo/dados/familias.json) table sits at the path J2 requires guard (b) to protect. This tree does not install that guard; integration still needs to apply it. Registration does not prove which model ran. A new model may review only after entering the table; a fine-tuned model inherits its origin family. Sources: R17 §14, series 6 answers 19–20, and J2 J1.2(f).

## Installer and contributions

`instalar` uses a fixed HTTPS origin, embedded SSHSIG, SHA-256, ZIP limits, and rejection of traversal, links, and overwrites. It never executes the package. `usehbn verificar` remains available to recheck the local installation without networking. No real download, holder signature, publication, operating-system signing, or Windows/Linux trials were performed for this delivery. Gatekeeper/SmartScreen may show warnings. Sources: V3 §5, V4 B/G, [decision 0012](../../08-historia/decisoes/0012-serie-10-lancamento-da-v4.md), and code in [usehbn](usehbn/src/lib.rs).

Contributions require a source, a negative case, and review. Promotion still depends on peers and the holder. License: [full AGPLv3](LICENSE). [Português](README.md).
