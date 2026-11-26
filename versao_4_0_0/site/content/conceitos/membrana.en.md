+++
title = "Membrane"
template = "page.html"
weight = 3
[extra]
state = "VISION"
rail_done = "snapshot and boundary between protocol and consumer project, without automatic promotion of old scripts."
rail_now = "require write scope, source protection, a negative barrier test and a warning when containment cannot be proven."
rail_next = "test writes outside the plan and protected acts through an external path in the actual environment."
+++

**V4 status: VISION for full containment.** Requirement G is **READY as an approved specification**, but the `hbn` tool and full barrier do not yet exist. Sources: the {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="approved-texts note" />}} and {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Requirement G" />}}.

## Origin

Two meanings are documented. In v3, a membrane was a protocol package delivered to a consumer project with provenance and integrity manifest; that design is **HISTORICAL** in the {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/MEMBRANA-V3.md" texto="cleaned copy" />}}. In the v4 specification, it is an execution barrier that limits AI writes and routes protected acts through the tool. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="“Os dois sentidos de membrana”" />}} and {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Requirement G" />}}.

## Evolution line

1. **HISTORICAL — v3:** snapshot and boundary between protocol and consumer project, without automatic promotion of old scripts. Sources: {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/MEMBRANA-V3.md" texto="v3 membrane" />}} and {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="its limits" />}}.
2. **READY as specification — v4:** require write scope, source protection, a negative barrier test and a warning when containment cannot be proven. The text does not demonstrate that these guarantees run. Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11, G" />}}.
3. **VISION — next proof:** test writes outside the plan and protected acts through an external path in the actual environment, stating the reach of each tool. Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="G's negative tests" />}}.

## Points still being clarified

- **Proposed interview series for the owner:** should the membrane have its own module or remain shared architecture? The {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="map, item 1.26" />}} records the question as open.
- **Proposed interview series for the owner:** which environment can claim each guarantee level when only some actions pass through the tool? Source: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Requirement G" />}}.

## Sources

{{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="V3 membrane" />}} · {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="specification r11" />}} · {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="public map" />}}. New text under {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="AGPLv3" />}}.
