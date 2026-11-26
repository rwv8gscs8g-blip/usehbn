# Learning without leakage — VISION

[Concept: origin, status and evolution](../../03-conceitos/aprendizado-sem-vazamento/VISAO.en.md).

**Status of this page: VISION.** Separation between protocol and project is documented, but there is no proven safe channel for exporting lessons. The chosen v4 license is AGPLv3. [^cat] [^membrane] [^s9]

## Opening

The catalog proposes learning from projects without moving personal data, credentials, private code or secrets into the public protocol. Each shareable lesson would need a source, a boundary and a disclosure decision. [^cat]

## What it is for

A real project may reveal a useful defect or method. Improving the protocol must preserve the source project's authority and confidentiality, even when the lesson is summarized. [^cat] [^membrane]

## What actually exists

The [inherited membrane](../../02-regras/membrana/README.md) separates project and protocol and gives the project its own records; the cleaned v3 copy is **HISTORICAL**, not a new feature. The [v4 guards](../../guards/README.md) include a privacy pattern scan **UNDER CONSTRUCTION**, whose own text says it does not prove that every possible secret is absent. No validated export channel was found in this scope. [^membrane] [^guards] [^cat]

## What changed since 25 September

The catalog already noted the absence of safe export. Since then, the v4 plan added a privacy check before signature, and J2 called for a search and stop for sensitive data before future Rust core peer-review requests. These measures address publication and review packages; they do not demonstrate federated learning or authorize extraction from a project. [^cat] [^plan] [^guards]

## What is missing

Define data classification, human authorization per lesson, tested sanitization, secret checks and provenance that does not expose protected source material. A negative test for improper export is also missing. [^cat] [^plan]

## Next step and contribution

Design a minimal public lesson record and rehearse it using synthetic data only. Contributors may provide leak examples that review must reject and a way to assess usefulness without exposing private content. [^cat] [^guards]

## Question for Interview Me

Which lessons would the holder allow to be shared, and which must stay in the project? The catalog question is open. [^cat]

## Sources

[^cat]: Historical catalog of 25 September, `versao_3_0_0/site/data/temas.toml`, topic 21. Provenance outside v4; the file was not copied into this package. The earlier “return of lessons” claim is not evidence of a working channel.
[^membrane]: [Two senses of membrane](../../02-regras/membrana/README.md) and [cleaned historical copy](../../02-regras/membrana/MEMBRANA-V3.md).
[^guards]: [V4 guards](../../guards/README.md), “Privacy” and “Tests and limits”.
[^plan]: `PLANO-EXUVIA-V4-v4.md`, §§D and I; `PLANO-EXUVIA-V4-J2.md`, J1.2(c). Workshop provenance outside the public package.
[^s9]: [Series 9](../../08-historia/entrevistas/serie-009.md), answer 13.
