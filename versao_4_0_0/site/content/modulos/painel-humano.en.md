+++
title = "Human dashboard — VISION"
template = "page.html"
weight = 13
[extra]
state = "VISION"
rail_done = "V4 has a status and ledger folder prepared for v4."
rail_now = "Prototype “what is in force”, “what changed” and “what needs my decision” views using public sample data; test whether people without code access understand risks and open items."
rail_next = "A view tested with people is still needed."
+++

**Status of this page: VISION.** It does not create an operational dashboard or a way to approve changes. The license chosen for v4 is AGPLv3. [^cat] [^s9]

## What exists today

A person should find status, evidence, open items and decisions in clear language without browsing hidden folders. That was the purpose of topic 13 in the 25 September catalog. [^cat]

V4 has a {{< repositorio config caminho="versao_4_0_0/01-estado/README.md" texto="status and ledger folder" />}} prepared for v4. The {{< repositorio config caminho="versao_4_0_0/MAPA.en.md" texto="v4 map" />}} separates sources, decisions and unfinished work. These files do not establish an operational interface or biometric approval. [^status] [^map] [^cat]

The catalog described a static showcase and an absent dashboard. On 23 November, the holder asked for a site showing what exists, what will be built and how each part will evolve; v4 now has a public map and vision pages. This improves the explanation but does not yet amount to the operational dashboard imagined in the catalog. [^cat] [^s9] [^map]

## How it connects to other modules

See also [Ledger — theme 08 vision](/en/modulos/livro-razao/). This relationship does not itself establish a new guarantee.

## Where it is going

The proposed dashboard translates the ledger and status into answers to three questions: what is in force, what changed, and what needs my decision. Authority stays with the holder; displaying information is not a signed hearback. [^cat] [^status]

A view tested with people is still needed. It must draw on real status and show the evidence and limits of each decision without suggesting that a click signs or clears a work wave. Approval needs its own record and scope. [^cat] [^status]

## Evolution line

1. **Done:** V4 has a status and ledger folder prepared for v4.
2. **Next Wednesday:** The source sets no date; it proposes: Prototype “what is in force”, “what changed” and “what needs my decision” views using public sample data; test whether people without code access understand risks and open items.
3. **Later (VISION):** A view tested with people is still needed.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/painel-humano/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

## How to contribute

Prototype “what is in force”, “what changed” and “what needs my decision” views using public sample data; test whether people without code access understand risks and open items. Contributors may propose screen designs and test scripts, with a source for each displayed fact. This is proposed work, not a ready feature. [^cat] [^s9]

Which three facts should appear first when the dashboard opens? The question came from the catalog and remains open with the holder. [^cat]

## Sources

[^cat]: Historical catalog of 25 September, `versao_3_0_0/site/data/temas.toml`, topic 13. This is provenance outside v4; the file was not copied into this package.
[^status]: {{< repositorio config caminho="versao_4_0_0/01-estado/README.md" texto="V4 status" />}} and {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="ESTADO.md" />}}.
[^map]: {{< repositorio config caminho="versao_4_0_0/MAPA.en.md" texto="Public v4 map" />}}, especially statuses and items 4.01 and 5.21.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Series 9" />}}, answers 9, 12, 13 and 15.

*License: AGPLv3 for this public text; historical sources retain their own license.*
