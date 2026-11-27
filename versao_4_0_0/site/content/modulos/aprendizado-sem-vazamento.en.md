+++
title = "Learning without leakage — VISION"
template = "page.html"
weight = 21
[extra]
state = "VISION"
rail_done = "The inherited membrane separates project and protocol and gives the project its own records; the cleaned v3 copy is HISTORICAL, not a new feature."
rail_now = "Design a minimal public lesson record and rehearse it using synthetic data only."
rail_next = "Define data classification, human authorization per lesson, tested sanitization, secret checks and provenance that does not expose protected source material."
+++

[Concept: origin, status and evolution](/en/conceitos/aprendizado-sem-vazamento/).

**Status of this page: VISION.** Separation between protocol and project is documented, but there is no proven safe channel for exporting lessons. The chosen v4 license is AGPLv3. [^cat] [^membrane] [^s9]

## What exists today

The catalog proposes learning from projects without moving personal data, credentials, private code or secrets into the public protocol. Each shareable lesson would need a source, a boundary and a disclosure decision. [^cat]

The {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="inherited membrane" />}} separates project and protocol and gives the project its own records; the cleaned v3 copy is **HISTORICAL**, not a new feature. The {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="v4 guards" />}} include a privacy pattern scan **UNDER CONSTRUCTION**, whose own text says it does not prove that every possible secret is absent. No validated export channel was found in this scope. [^membrane] [^guards] [^cat]

The catalog already noted the absence of safe export. Since then, the v4 plan added a privacy check before signature, and J2 called for a search and stop for sensitive data before future Rust core peer-review requests. These measures address publication and review packages; they do not demonstrate federated learning or authorize extraction from a project. [^cat] [^plan] [^guards]

## How it connects to other modules

See also [Separation of roles — theme 05 vision](/en/modulos/separacao-de-papeis/). This relationship does not itself establish a new guarantee.

## Where it is going

A real project may reveal a useful defect or method. Improving the protocol must preserve the source project's authority and confidentiality, even when the lesson is summarized. [^cat] [^membrane]

Define data classification, human authorization per lesson, tested sanitization, secret checks and provenance that does not expose protected source material. A negative test for improper export is also missing. [^cat] [^plan]

## Evolution line

1. **Done:** The inherited membrane separates project and protocol and gives the project its own records; the cleaned v3 copy is HISTORICAL, not a new feature.
2. **Next Wednesday:** The source sets no date; it proposes: Design a minimal public lesson record and rehearse it using synthetic data only.
3. **Later (VISION):** Define data classification, human authorization per lesson, tested sanitization, secret checks and provenance that does not expose protected source material.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/aprendizado-sem-vazamento/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

{{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Rust core — IN CONSTRUCTION" />}}. Technical validation is done by peer reviewers; the core only organizes and displays traceability. Its commands are **IN CONSTRUCTION**.

## How to contribute

Design a minimal public lesson record and rehearse it using synthetic data only. Contributors may provide leak examples that review must reject and a way to assess usefulness without exposing private content. [^cat] [^guards]

Which lessons would the holder allow to be shared, and which must stay in the project? The catalog question is open. [^cat]

## Sources

[^cat]: Historical catalog of 25 September, `versao_3_0_0/site/data/temas.toml`, topic 21. Provenance outside v4; the file was not copied into this package. The earlier “return of lessons” claim is not evidence of a working channel.
[^membrane]: {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="Two senses of membrane" />}} and {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/MEMBRANA-V3.md" texto="cleaned historical copy" />}}.
[^guards]: {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="V4 guards" />}}, “Privacy” and “Tests and limits”.
[^plan]: `PLANO-EXUVIA-V4-v4.md`, §§D and I; `PLANO-EXUVIA-V4-J2.md`, J1.2(c). Workshop provenance outside the public package.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Series 9" />}}, answer 13.

*License: AGPLv3 for this public text; historical sources retain their own license.*
