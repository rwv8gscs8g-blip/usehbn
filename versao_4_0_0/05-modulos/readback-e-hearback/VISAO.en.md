# Readback and hearback — theme 07 vision

**Status of this page: VISION.** Readback/hearback has a V3 rite, now **HISTORICAL** here. In V4, peer review and the holder's “approved” are **READY as text** in [Interview me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); signed authorization for the exuvia and protected changes is **DECIDED** in the V4 plan. These acts do not automatically import V3's JSON. Sources: [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md); [V4 plan sources](../../01-estado/FONTES.md), P4 §B.

## Opening

Readback is the AI's restatement of its understanding and work scope; hearback is a recorded human confirmation or correction for that scope. In V3, the contract included `files_allowed`, reading evidence, and `human_status`; the holder could sign the hearback with SSH. This describes the theme's historical origin, not an assertion that V4 already runs the same rite. Historical source: `versao_3_0_0/core/03-rito-da-onda.md`, “Readback” and “Hearback” sections.

## What it is for

Prevent a vague “yes” from being used for another change. The person should see what will change, what evidence was read, what review happened, and which act they are confirming. R17 calls for opinions on the same package and reserves irreversible acts for the holder; the V4 plan requires signatures on exact-scope authorizations. Sources: [Interview me r17, §§9–10](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [V4 plan sources](../../01-estado/FONTES.md), P4 §§B and G.

## What actually exists

There is the approved r17 text and, in the v4 preparation, a [guard under construction](../../guards/README.md) for protected changes with a new authorization, file hashes, and the holder's signature. [Decision 0011](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md) approves the founding release scope but does not prove that the final manifest, signatures, or transport have occurred. Status source: [initial V4 status](../../01-estado/ESTADO.md).

## What changed since 25 September

The historical catalog called the theme **partial** and cited V3 hearback 0011, limited to design phase. Decision 0009 later approved r17 and decision 0011 set the release scope; the V4 plan specified holder signatures for exuvia and protected changes. None of that turns the old hearback into V4 authorization. Historical source: `versao_3_0_0/site/data/temas.toml`, theme 07; current sources: [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md), [decision 0011](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md), [plan sources](../../01-estado/FONTES.md), P4 §§B and G.

## What is missing

A short but complete scope presentation in chat, a binding from that presentation to signed bytes, and tests rejecting false or reused approval are missing. The [v4 guard](../../guards/README.md) documents internal tests; review by other families and a human signature on the final package remain plan steps. Sources: [Interview me r17, §§9–10](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [initial status](../../01-estado/ESTADO.md).

## Next step

Prepare a plain readback citing exact files and hashes, compare it with a test authorization, and ask two families to look for ambiguity. A contributor can offer examples where the same “approved” might be made to cover different scopes. Sources: [Interview me r17, §9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [v4 guard, authorization format](../../guards/README.md).

**Point to clarify in an Interview me series:** what belongs in a brief approval and what needs a longer explanation? Question source: historical catalog, theme 07.

## Sources

- [Interview me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md), [decision 0011](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md), [V4 guard](../../guards/README.md), and [plan sources](../../01-estado/FONTES.md).
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 07; `versao_3_0_0/core/03-rito-da-onda.md`; `versao_3_0_0/.hbn/hearbacks/hb0011-jaula-autorizacao-quorum-design-hearback.json`. The [bridge](../../90-ponte-legado/INDICE.md) explains private provenance.

V4 license: **AGPLv3** — [decision 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [license text](../../LICENSE).
