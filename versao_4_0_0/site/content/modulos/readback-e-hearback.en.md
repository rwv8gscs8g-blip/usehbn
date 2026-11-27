+++
title = "Readback and hearback — theme 07 vision"
template = "page.html"
weight = 7
[extra]
state = "VISION"
rail_done = "There is the approved r17 text and, in the v4 preparation, a guard under construction for protected changes with a new authorization, file hashes, and the holder's signature."
rail_now = "Prepare a plain readback citing exact files and hashes, compare it with a test authorization, and ask two families to look for ambiguity."
rail_next = "A short but complete scope presentation in chat, a binding from that presentation to signed bytes, and tests rejecting false or reused approval are missing."
+++

**Status of this page: VISION.** Readback/hearback has a V3 rite, now **HISTORICAL** here. In V4, peer review and the holder's “approved” are **READY as text** in {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17" />}}; signed authorization for the exuvia and protected changes is **DECIDED** in the V4 plan. These acts do not automatically import V3's JSON. Sources: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="V4 plan sources" />}}, P4 §B.

## What exists today

Readback is the AI's restatement of its understanding and work scope; hearback is a recorded human confirmation or correction for that scope. In V3, the contract included `files_allowed`, reading evidence, and `human_status`; the holder could sign the hearback with SSH. This describes the theme's historical origin, not an assertion that V4 already runs the same rite. Historical source: `versao_3_0_0/core/03-rito-da-onda.md`, “Readback” and “Hearback” sections.

There is the approved r17 text and, in the v4 preparation, a {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guard under construction" />}} for protected changes with a new authorization, file hashes, and the holder's signature. {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="Decision 0011" />}} approves the founding release scope but does not prove that the final manifest, signatures, or transport have occurred. Status source: {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial V4 status" />}}.

The historical catalog called the theme **partial** and cited V3 hearback 0011, limited to design phase. Decision 0009 later approved r17 and decision 0011 set the release scope; the V4 plan specified holder signatures for exuvia and protected changes. None of that turns the old hearback into V4 authorization. Historical source: `versao_3_0_0/site/data/temas.toml`, theme 07; current sources: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decision 0011" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="plan sources" />}}, P4 §§B and G.

## How it connects to other modules

See also [Auditoria Cruzada](/en/modulos/auditoria-cruzada/). This relationship does not itself establish a new guarantee.

## Where it is going

Prevent a vague “yes” from being used for another change. The person should see what will change, what evidence was read, what review happened, and which act they are confirming. R17 calls for opinions on the same package and reserves irreversible acts for the holder; the V4 plan requires signatures on exact-scope authorizations. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§9–10" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="V4 plan sources" />}}, P4 §§B and G.

A short but complete scope presentation in chat, a binding from that presentation to signed bytes, and tests rejecting false or reused approval are missing. The {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="v4 guard" />}} documents internal tests; review by other families and a human signature on the final package remain plan steps. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§9–10" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="initial status" />}}.

## Evolution line

1. **Done:** There is the approved r17 text and, in the v4 preparation, a guard under construction for protected changes with a new authorization, file hashes, and the holder's signature.
2. **Next Wednesday:** The source sets no date; it proposes: Prepare a plain readback citing exact files and hashes, compare it with a test authorization, and ask two families to look for ambiguity.
3. **Later (VISION):** A short but complete scope presentation in chat, a binding from that presentation to signed bytes, and tests rejecting false or reused approval are missing.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/readback-e-hearback/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

## How to contribute

Prepare a plain readback citing exact files and hashes, compare it with a test authorization, and ask two families to look for ambiguity. A contributor can offer examples where the same “approved” might be made to cover different scopes. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §9" />}}; {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="v4 guard, authorization format" />}}.

**Point to clarify in an Interview me series:** what belongs in a brief approval and what needs a longer explanation? Question source: historical catalog, theme 07.

## Sources

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decision 0011" />}}, {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="V4 guard" />}}, and {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="plan sources" />}}.
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 07; `versao_3_0_0/core/03-rito-da-onda.md`; `versao_3_0_0/.hbn/hearbacks/hb0011-jaula-autorizacao-quorum-design-hearback.json`. The {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="bridge" />}} explains private provenance.

V4 license: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decision 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="license text" />}}.

*License: AGPLv3 for this public text; historical sources retain their own license.*
