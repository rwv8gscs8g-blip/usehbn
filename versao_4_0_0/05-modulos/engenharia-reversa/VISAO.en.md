# Reverse engineering — VISION

[Concept: origin, status and evolution](../../03-conceitos/engenharia-reversa/VISAO.en.md).

**Status of this page: VISION.** There are methodological sources, not a ready generic adapter. The chosen v4 license is AGPLv3. [^cat] [^s9]

## Opening

In this topic, reverse engineering means studying legacy software through behavior, tests and evidence before changing its structure. Earlier intent must be treated as a hypothesis when proof is missing. [^cat]

## What it is for

Enable safe maintenance when documentation or original authors are unavailable, preserving what the system actually does before refactoring. [^cat] [^record]

## What actually exists

The v3 catalog cited a consumer project as a use case, without an independent pilot audit or proof of a portable adapter. V4 preserves a **HISTORICAL** [Radar record](../../04-radar/VISAO.md) on characterization tests; it describes a technique to investigate, not a delivered feature. [^cat] [^radar] [^record]

## What changed since 25 September

The topic moved from the historical catalog into its own vision in the public foundation, as requested by briefing addendum 2. The [v4 map](../../MAPA.en.md) distinguishes historical sources from ready modules, and [Radar](../../04-radar/VISAO.md) preserves records with a defect notice. None of these changes validates a generic reverse-engineering method. [^brief] [^map] [^radar] [^cat]

## What is missing

Define behavior capture using safe samples, regression tests, legal boundaries, protected-data handling and explicit records of hypotheses about old decisions. An authorized real case would need independent review before becoming an advertised method. [^cat] [^record]

## Next step and contribution

Choose a small case with synthetic or authorized data, record behavior before a change and compare it afterward. Contributors may propose a reproducible example, a regression test and a criterion for sufficient evidence; adoption remains a human decision. [^cat] [^record]

## Question for Interview Me

If the original intent is lost, what degree of evidence would suffice to propose a change? The catalog left this open. [^cat]

## Sources

[^cat]: Historical catalog of 25 September, `versao_3_0_0/site/data/temas.toml`, topic 22; `versao_3_0_0/core/07-projetos-membrana.md`, “Dogfooding as proof”. Provenance outside v4; these files were not copied in full into this package.
[^record]: [Historical characterization-tests record](../../04-radar/fichas/characterization-tests.md), especially “Why it is on the radar” and “What is needed to advance”.
[^radar]: [Radar vision](../../04-radar/VISAO.md) and [record defect notice](../../04-radar/AVISO.md).
[^map]: [Public v4 map](../../MAPA.en.md), item 5.21 and statuses.
[^brief]: `BRIEFING-DE-DESIGN.md`, addendum 2. Workshop provenance outside the public package.
[^s9]: [Series 9](../../08-historia/entrevistas/serie-009.md), answers 13 and 15.
