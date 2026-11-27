+++
title = "Separation of roles — theme 05 vision"
template = "page.html"
weight = 5
[extra]
state = "VISION"
rail_done = "The approved contract calls for two reviews of the same package."
rail_now = "Test one cycle with an author, two reviewer families, and explicit hashes, marking what each checked; then use the specification's negative cases to attempt role or opinion forgery."
rail_next = "Proof of the AI identity behind each opinion and a barrier preventing writes outside the plan are missing."
+++

**Status of this page: VISION.** The textual rule for a builder and two independent reviewers is **READY** in {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §9" />}}, approved by {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}. Strong checks of identity and writing remain a **VISION** in {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirements A and G" />}}; see the {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="status note" />}}.

## What exists today

Interviewing and planning, building, reviewing, and deciding are different responsibilities. R17 requires the builder not to be one of the two reviewers and requires the reviewers to come from different families from each other and the builder. The holder makes decisions reserved for them. Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§9.1–9.3" />}}.

The approved contract calls for two reviews of the same package. Without `hbn`, the result may be “revised without the hbn tool”, with stated limits: it gives no 🤝 and clears no irreversible act. The {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="V4 guards" />}} protect this repository within this version’s documented scope; they are not the identity receipts of requirement A. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §9.3, item 2b" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="note on approved texts" />}}.

The historical catalog found written roles but incomplete isolation. Series 6 later detailed this dossier's arrangement and approved r17 fixed review by two families, including an honest label without the tool. The arrangement in which the orchestrator and a reviewer share a family has **not been extended to every project**; r17 leaves that decision to the holder. Historical source: `versao_3_0_0/site/data/temas.toml`, theme 05; current sources: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-006.md" texto="series 6" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §9" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}.

## How it connects to other modules

See also [Auditoria Cruzada](/en/modulos/auditoria-cruzada/). This relationship does not itself establish a new guarantee.

## Where it is going

Reduce self-approval and make visible who examined exactly which content. Family means the model's origin, not the application name; the protected table and receipts belong to the future tool. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§9.1–9.3 and 14" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement A" />}}.

Proof of the AI identity behind each opinion and a barrier preventing writes outside the plan are missing. Specification r11 describes the tests; decision 0009 approved it as a test specification, not as an operating guarantee. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirements A and G" />}}; {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}.

## Evolution line

1. **Done:** The approved contract calls for two reviews of the same package.
2. **Next Wednesday:** The source sets no date; it proposes: Test one cycle with an author, two reviewer families, and explicit hashes, marking what each checked; then use the specification's negative cases to attempt role or opinion forgery.
3. **Later (VISION):** Proof of the AI identity behind each opinion and a barrier preventing writes outside the plan are missing.

## Where it is in the code

{{< repositorio config caminho="versao_4_0_0/05-modulos/separacao-de-papeis/VISAO.md" texto="Topic vision" />}}. A vision does not certify delivered executable code.

## How to contribute

Test one cycle with an author, two reviewer families, and explicit hashes, marking what each checked; then use the specification's negative cases to attempt role or opinion forgery. Contributions can offer such cases without presenting manual review as authenticated identity. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17, §§7b and 9" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, requirement A" />}}.

**Point to clarify in an Interview me series:** which duties must be incompatible in one AI, even under deadline pressure? Question source: historical catalog, theme 05.

## Sources

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Interview me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-006.md" texto="series 6" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decision 0009" />}}, and {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="V4 guards" />}}.
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 05, and `versao_3_0_0/core/02-papeis.md`. They are provenance, not a new V4 rule; see the {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="bridge" />}}.

V4 license: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decision 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="license text" />}}.

*License: AGPLv3 for this public text; historical sources retain their own license.*
