+++
title = "Reverse engineering — VISION"
template = "page.html"
weight = 22
[extra]
state = "VISION"
rail_done = "The v3 catalog cited a consumer project as a use case, without an independent pilot audit or proof of a portable adapter."
rail_now = "Choose a small case with synthetic or authorized data, record behavior before a change and compare it afterward."
rail_next = "Define behavior capture using safe samples, regression tests, legal boundaries, protected-data handling and explicit records of hypotheses about old decisions."
+++

[Concept: origin, status and evolution](/en/conceitos/engenharia-reversa/).

**Status of this page: VISION.** There are methodological sources, not a ready generic adapter. The chosen v4 license is AGPLv3. [^cat] [^s9]

## What exists today

In this topic, reverse engineering means studying legacy software through behavior, tests and evidence before changing its structure. Earlier intent must be treated as a hypothesis when proof is missing. [^cat]

The v3 catalog cited a consumer project as a use case, without an independent pilot audit or proof of a portable adapter. V4 preserves a **HISTORICAL** {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="Radar record" />}} on characterization tests; it describes a technique to investigate, not a delivered feature. [^cat] [^radar] [^record]

The topic moved from the historical catalog into its own vision in the public foundation, as requested by briefing addendum 2. The {{< repositorio config caminho="versao_4_0_0/MAPA.en.md" texto="v4 map" />}} distinguishes historical sources from ready modules, and {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="Radar" />}} preserves records with a defect notice. None of these changes validates a generic reverse-engineering method. [^brief] [^map] [^radar] [^cat]

## How it connects to other modules

See also [Radar](/en/modulos/radar/). This relationship does not itself establish a new guarantee.

## Where it is going

Enable safe maintenance when documentation or original authors are unavailable, preserving what the system actually does before refactoring. [^cat] [^record]

Define behavior capture using safe samples, regression tests, legal boundaries, protected-data handling and explicit records of hypotheses about old decisions. An authorized real case would need independent review before becoming an advertised method. [^cat] [^record]

## Evolution line

1. **Done:** The v3 catalog cited a consumer project as a use case, without an independent pilot audit or proof of a portable adapter.
2. **Next Wednesday:** The source sets no date; it proposes: Choose a small case with synthetic or authorized data, record behavior before a change and compare it afterward.
3. **Later (VISION):** Define behavior capture using safe samples, regression tests, legal boundaries, protected-data handling and explicit records of hypotheses about old decisions.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/engenharia-reversa/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

## How to contribute

Choose a small case with synthetic or authorized data, record behavior before a change and compare it afterward. Contributors may propose a reproducible example, a regression test and a criterion for sufficient evidence; adoption remains a human decision. [^cat] [^record]

If the original intent is lost, what degree of evidence would suffice to propose a change? The catalog left this open. [^cat]

## Sources

[^cat]: Historical catalog of 25 September, `versao_3_0_0/site/data/temas.toml`, topic 22; `versao_3_0_0/core/07-projetos-membrana.md`, “Dogfooding as proof”. Provenance outside v4; these files were not copied in full into this package.
[^record]: {{< repositorio config caminho="versao_4_0_0/04-radar/fichas/characterization-tests.md" texto="Historical characterization-tests record" />}}, especially “Why it is on the radar” and “What is needed to advance”.
[^radar]: {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="Radar vision" />}} and {{< repositorio config caminho="versao_4_0_0/04-radar/AVISO.md" texto="record defect notice" />}}.
[^map]: {{< repositorio config caminho="versao_4_0_0/MAPA.en.md" texto="Public v4 map" />}}, item 5.21 and statuses.
[^brief]: `BRIEFING-DE-DESIGN.md`, addendum 2. Workshop provenance outside the public package.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Series 9" />}}, answers 13 and 15.

*License: AGPLv3 for this public text; historical sources retain their own license.*
