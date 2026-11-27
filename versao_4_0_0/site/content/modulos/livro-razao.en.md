+++
title = "Ledger — theme 08 vision"
template = "page.html"
weight = 8
[extra]
state = "VISION"
rail_done = "The v4 preparation opened an empty V4 ledger, without copying the dossier's private chain."
rail_now = "Test the format in a small project: record a decision, a review, and a delivery, check the links, and show a readable page."
rail_next = "Tool-mediated writing and verification with baton possession, generated status, a signed anchor, and a human ledger view are missing."
+++

[Concept: origin, status and evolution](/en/conceitos/livro-razao/).

**Status of this page: VISION; format READY as text; verification UNDER CONSTRUCTION.** The record format is **READY as text** in {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§8–8.1" />}}, approved by {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}. The {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="new V4 ledger" />}} is empty and **unanchored**; its {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="status page" />}} is editorial, not output from the `hbn` tool.

## What exists today

The ledger records acts in a checkable sequence with number, time, author, family, act, text, target, hash, previous link, and link. People should be able to recover decisions and deliverables without relying on chat memory. R17 also calls for a ledger-generated `estado.md` and a human page for each cycle. Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§8–8.1" />}}.

The v4 preparation opened an {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="empty V4 ledger" />}}, without copying the dossier's private chain. R17 describes the `hbn/` tree for projects; plan J2 calls for a Rust core that writes a compatible record, but it does not equate the core with the `hbn` tool or assign it an anchor or protected possession. Sources: {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial status" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §8" />}}, approved `PLANO-EXUVIA-V4-J2.md`, §§J1.2–J1.4 (provenance outside the public package), and {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="note on approved texts" />}}.

The historical catalog discussed `REGISTRY.md` and found its integrity incomplete. Approved r17 then specified project files `hbn/livro-razao.jsonl` and `estado.md`, a generated page, and an “unanchored” state. V4 began with its own empty ledger: the earlier dossier remains historical provenance, with no raw-ledger import. Historical sources: `versao_3_0_0/site/data/temas.toml`, theme 08, and `versao_3_0_0/core/04-artefatos.md`; current sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§8–8.1" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial status" />}}.

## How it connects to other modules

See also [Entreviste-me](/en/modulos/entreviste-me/). This relationship does not itself establish a new guarantee.

## Where it is going

Preserve order and provenance: what was said, built, reviewed, and approved, and over which bytes. An unanchored hash chain detects some errors, but an AI that can write to the folder can rebuild it; the approved text requires stating this limit. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §8.1" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirements B and D" />}}.

Tool-mediated writing and verification with baton possession, generated status, a signed anchor, and a human ledger view are missing. Requirement D remains a test specification, not an operating protection; without the tool, the result must retain the limit notice. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirements B and D" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="note on approved texts" />}}.

## Evolution line

1. **Done:** The v4 preparation opened an empty V4 ledger, without copying the dossier's private chain.
2. **Next Wednesday:** The source sets no date; it proposes: Test the format in a small project: record a decision, a review, and a delivery, check the links, and show a readable page.
3. **Later (VISION):** Tool-mediated writing and verification with baton possession, generated status, a signed anchor, and a human ledger view are missing.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/livro-razao/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

{{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Rust core — IN CONSTRUCTION" />}}. Technical validation is done by peer reviewers; the core only organizes and displays traceability. Its commands are **IN CONSTRUCTION**.

## How to contribute

Test the format in a small project: record a decision, a review, and a delivery, check the links, and show a readable page. A contributor can offer a negative case involving an altered, removed, or rewritten line, clearly stating whether an anchor exists. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§8–9" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement D" />}}.

**Point to clarify in an Interview me series:** what folder map would let a person find a decision without asking an AI? Question source: historical catalog, theme 08.

## Sources

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial status" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="V4 ledger" />}}, and {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}.
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 08, and `versao_3_0_0/core/04-artefatos.md`; sources of provenance, not current rules. See the {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="bridge" />}}.

V4 license: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decision 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="license text" />}}.

*License: AGPLv3 for this public text; historical sources retain their own license.*
