# Stable Tree: local Rust core

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** This page is content for website integration; it does not establish publication. The directory is named `estavel`, but promotion requires passing tests, reviews from two families and the owner's “aprovado”. Sources: J2 J1.1/J1.5 and DESIGN in the [source table](FONTES.md).

[Português](SITE.md). The workspace contains the `usehbn-nucleo` library and the `usehbn` program. The installer has moved into that program; the library organizes Entreviste-me series, local records, requests and review reading. Sources: J2 J1.2, [workspace](../Cargo.toml).

**What this implementation does:** checks objective series rules, keeps literal speech separate from interpretation, chains the local ledger, prepares integral packages for different families, screens for sensitive data before creating requests and organizes a technical checklist. The core points to the source answer or labels a point “sem fonte” (“no source”). **Peer reviewers perform technical validation; the core only organizes and displays traceability.** Sources: [series](../usehbn-nucleo/src/series.rs), [reviews](../usehbn-nucleo/src/reviews.rs), [storage](../usehbn-nucleo/src/storage.rs), J2 J1.2.

**Who interacts with it:** the person and their AI prepare local data; reviewers receive requests and return reviews through a channel outside this program. The [family table](../usehbn-nucleo/dados/familias.json) associates models with families; a program's name does not prove which model answered. Any AI could have written a review on disk. Sources: [review rules](../usehbn-nucleo/src/reviews.rs), J2 J1.2(f)/J1.3, R17 §7b.

**Current limits:** every core output includes `(não verificado — sem a ferramenta hbn)`. The chain is unanchored and can be rewritten by anyone with directory access. It does not authenticate reviewers, guarantee absence of secrets or automatically authorize irreversible actions. Its checks do not satisfy r17 item 12.5. Sources: J2 J1.3/J1.4, SEG, [CLI](../usehbn/src/core_cli.rs).

**Planned evolution:** the code remains **EM CONSTRUÇÃO** until promotion evidence exists. Guarantees A–G of the hbn tool are **VISÃO (VISION)**, not core capabilities. Releasing what has approval first is **DECIDIDO (DECIDED)**; the minimum installer and visions take priority under decision 0011 and J2 J1.5. Sources: J2, SEG and D0011 in the [source table](FONTES.md).

**Try it and contribute:** see [local usage](USO.en.md), read the [command tests](../usehbn/tests/core_commands.rs) and inspect the [recorded results](VERIFICACAO.md). Changes should carry a source, an appropriate negative case and honest limits while preserving review across families and the owner's final decision. License: [AGPLv3](../LICENSE). Sources: J2 J1.1–J1.5, [workspace manifest](../Cargo.toml).
