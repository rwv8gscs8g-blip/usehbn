# Membrane

**V4 status: VISION for full containment.** Requirement G is **READY as an approved specification**, but the `hbn` tool and full barrier do not yet exist. Sources: the [approved-texts note](../../02-regras/protocolo/NOTA-DE-ESTADO.md) and [Requirement G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Origin

Two meanings are documented. In v3, a membrane was a protocol package delivered to a consumer project with provenance and integrity manifest; that design is **HISTORICAL** in the [cleaned copy](../../02-regras/membrana/MEMBRANA-V3.md). In the v4 specification, it is an execution barrier that limits AI writes and routes protected acts through the tool. Sources: [“Os dois sentidos de membrana”](../../02-regras/membrana/README.md) and [Requirement G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Evolution line

1. **HISTORICAL — v3:** snapshot and boundary between protocol and consumer project, without automatic promotion of old scripts. Sources: [v3 membrane](../../02-regras/membrana/MEMBRANA-V3.md) and [its limits](../../02-regras/membrana/README.md).
2. **READY as specification — v4:** require write scope, source protection, a negative barrier test and a warning when containment cannot be proven. The text does not demonstrate that these guarantees run. Source: [specification r11, G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).
3. **VISION — next proof:** test writes outside the plan and protected acts through an external path in the actual environment, stating the reach of each tool. Source: [G's negative tests](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Points still being clarified

- **Proposed interview series for the owner:** should the membrane have its own module or remain shared architecture? The [map, item 1.26](../../MAPA.md) records the question as open.
- **Proposed interview series for the owner:** which environment can claim each guarantee level when only some actions pass through the tool? Source: [Requirement G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Sources

[V3 membrane](../../02-regras/membrana/README.md) · [specification r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md) · [public map](../../MAPA.md). New text under [AGPLv3](../../LICENSE).
