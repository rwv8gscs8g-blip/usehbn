# Implementation decisions

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** Builder choices within the [J2/R17](FONTES.en.md) contract, without creating new human rules.

| Choice | Reason and alternative | Consequence and evidence |
|---|---|---|
| Two crates; HTTPS client only in the installer | Separate local rules from transport; alternative: one crate | The dynamic test invokes every core command with networking APIs blocked; `usehbn/tests/core_commands.rs` |
| Strict input JSON | Preserve every field and reject unknown fields; alternative: automatically interpret free text | Does not judge semantic quality or authenticate speech; `series.rs`, `reviews.rs`, `core_cli.rs` |
| Python-compatible JSONL ledger | Preserve dossier records; SQLite would require a migration not specified by J2 | Separate stable lock, whole-chain verification, and atomic replacement; `storage.rs`; no joint transaction with deliveries |
| Explicit `quando` and identities | Do not treat the clock or declared names as authentication | Does not implement signatures or an external anchor; compatible with existing fields |
| Exclusive creation and simple names | Prevent overwrites and ambiguity between systems; alternative: allow arbitrary names | ASCII, without personal/absolute paths or parent traversal; 32 MiB per file/ledger is an engineering limit of this delivery |
| Model table stored as data | Family depends on origin, not the program | Located under the tree protected by guard (b); enforcement depends on tree integration |
| Heuristic scan before preparing the package | Stop on suspicions without sending data to the network | May reject harmless text and miss unrecognized sensitive data; not a privacy certificate |
| Package hash over a manifest of names, sizes, and hashes | Identify complete bytes without circularity | Reviews reference the current package; changes require new review; prompts retain a complete copy |
| No automatic destructive recovery | An orphan file is evidence after a crash between delivery and ledger writes | Resume through reading and comparison; never delete or overwrite reviews to reuse numbering |

Tests can disprove each behavior. They do not replace external review, trials on another system, or a human decision. License: [AGPLv3](../LICENSE).
