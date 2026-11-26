# Three Trees — v4 status

**Status: DECIDED for the structure; VISION for its operation.** These three directories mark exploration, development, and stability. Exploration and Development remain empty, with status files; Stable receives the Rust workspace **IN CONSTRUCTION** (J2 §0), not yet **STABLE**. The presence of code proves no guarantee.

| Tree | Status in this release | Purpose |
|---|---|---|
| [Exploration](exploracao/ESTADO.en.md) | VISION; no work in this directory | Study hypotheses and experiment with technologies. |
| [Development](desenvolvimento/ESTADO.en.md) | No implementation; retains its status file | Build and test candidates. |
| [Stable](estavel/ESTADO.en.md) | **IN CONSTRUCTION**; Rust workspace, without promotion | House the developing core; promote only after evidence. |

**Sources and limits.** The May architecture described the three trees (`THREE-TREES-ARCHITECTURE.md`, “Overview” and “Movement between trees”; MAPA-V4-COMPLETA §1/A1, items 1.18–1.22). Interview series 2, answer 8, anticipated the Rust factory in `06-arvores/desenvolvimento`. J2 §0 moved it to `06-arvores/estavel/`, initially **IN CONSTRUCTION**; the J1.1 reading was confirmed in series 10 (decision 0012, item 8). Promotion to **STABLE** requires passing tests, review by two AI families, and the owner's approval. v3 also uses “tree” for artifact maturity labels and forbids promotion and demotion of those labels in that version (`versao_3_0_0/core/04-artefatos.md`, “Árvores”). A single v4 rule still needs to reconcile these meanings; this index does not create one. See the [Three Trees module vision](../05-modulos/tres-arvores/VISAO.md).

Proposed criteria, tests, and movements go through an Entreviste-me interview, construction, review by two AI families different from the builder, and the owner's approval. The Wednesday cycle examines what was learned (decision 0001, items 5 and 14; series 9, answer 12). Until then, detailed criteria in the original are **HISTORICAL**, not a new v4 rule.

*useHBN v4.0.0 — AGPLv3.*
