+++
title = "Baton handoff — theme 10 vision"
template = "page.html"
weight = 10
[extra]
state = "VISION"
rail_done = "There is the approved textual contract and the requirement to save prompts before sending them."
rail_now = "Record a small handoff with scope, last link, and next action, then have two sessions attempt simultaneous writes."
rail_next = "A capability unreadable by other AIs, an atomic lock, recovery after failure, and an adversarial test with two sessions are missing."
+++

[Concept: origin, status and evolution](/en/conceitos/bastao/).

**Status of this page: VISION.** The one-holder-at-a-time rule for the ledger and status is **READY as text** in {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §7b" />}}, approved by {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}. Verifiable possession is a requirement for the future `hbn` tool, not a function proven in this workshop. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement B" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="note on approved texts" />}}.

## What exists today

A baton handoff gives the next AI the status, scope, and open items without relying on previous chat memory. Under r17, only one AI at a time writes to the ledger and `estado.md`; each sent prompt names the baton holder and the single file the recipient may write. Without `hbn`, this is a written rule, not mechanical exclusivity. Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §7b, items 2, 3, and 6" />}}.

There is the approved textual contract and the requirement to save prompts before sending them. This V4 workshop begins with an {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="empty ledger" />}} and {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="editorial status" />}}; neither proves exclusive possession. The V3 token and guard are **HISTORICAL** predecessors, not a capability already installed in V4. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §7b" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial status" />}}; historical provenance `versao_3_0_0/core/02-papeis.md` and `versao_3_0_0/guards/assert-baton-token.sh`.

The historical catalog called handoff **partial**: a written contract without guaranteed exclusivity. Approved r17 made the single holder, numbered prompts, and no-tool limit explicit; specification r11 detailed tests against concurrent writing and interrupted transfer. Implementation remains open. Historical source: `versao_3_0_0/site/data/temas.toml`, theme 10; current sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §7b" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement B" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}.

## How it connects to other modules

See also [Coordenação entre IAs](/en/modulos/coordenacao-entre-ias/). This relationship does not itself establish a new guarantee.

## Where it is going

Avoid two AIs changing the same history at once and enable recovery after a session switch or loss of context. The future tool must bind the capability to the cycle and scope, write under a lock, and transfer possession without an intermediate state. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§7b–8" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement B" />}}.

A capability unreadable by other AIs, an atomic lock, recovery after failure, and an adversarial test with two sessions are missing. A token hash in text does not itself prevent direct writes to the folder; requirement B calls for control outside AI reach. Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement B, attacks and negative tests" />}}.

## Evolution line

1. **Done:** There is the approved textual contract and the requirement to save prompts before sending them.
2. **Next Wednesday:** The source sets no date; it proposes: Record a small handoff with scope, last link, and next action, then have two sessions attempt simultaneous writes.
3. **Later (VISION):** A capability unreadable by other AIs, an atomic lock, recovery after failure, and an adversarial test with two sessions are missing.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/passagem-de-bastao/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

## How to contribute

Record a small handoff with scope, last link, and next action, then have two sessions attempt simultaneous writes. A contribution should say which limit was observed in its environment without claiming that the written rule blocked the other AI. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§7b–8" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement B" />}}.

**Point to clarify in an Interview me series:** what human decision is needed when the baton disappears during urgent work? Question source: historical catalog, theme 10.

## Sources

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}, and {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial status" />}}.
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 10; `versao_3_0_0/core/02-papeis.md`; `versao_3_0_0/guards/assert-baton-token.sh`. See the {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="bridge" />}}.

V4 license: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decision 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="license text" />}}.

*License: AGPLv3 for this public text; historical sources retain their own license.*
