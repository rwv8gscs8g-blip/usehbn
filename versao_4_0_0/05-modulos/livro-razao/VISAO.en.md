# Ledger — theme 08 vision

[Concept: origin, status and evolution](../../03-conceitos/livro-razao/VISAO.en.md).

**Status of this page: VISION; format READY as text; verification UNDER CONSTRUCTION.** The record format is **READY as text** in [Interview me r17, §§8–8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), approved by [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md). The [new V4 ledger](../../01-estado/livro-razao.jsonl) is empty and **unanchored**; its [status page](../../01-estado/ESTADO.md) is editorial, not output from the `hbn` tool.

## Opening

The ledger records acts in a checkable sequence with number, time, author, family, act, text, target, hash, previous link, and link. People should be able to recover decisions and deliverables without relying on chat memory. R17 also calls for a ledger-generated `estado.md` and a human page for each cycle. Source: [Interview me r17, §§8–8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## What it is for

Preserve order and provenance: what was said, built, reviewed, and approved, and over which bytes. An unanchored hash chain detects some errors, but an AI that can write to the folder can rebuild it; the approved text requires stating this limit. Sources: [Interview me r17, §8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [specification r11, requirements B and D](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## What actually exists

The v4 preparation opened an [empty V4 ledger](../../01-estado/livro-razao.jsonl), without copying the dossier's private chain. R17 describes the `hbn/` tree for projects; plan J2 calls for a Rust core that writes a compatible record, but it does not equate the core with the `hbn` tool or assign it an anchor or protected possession. Sources: [initial status](../../01-estado/ESTADO.md), [Interview me r17, §8](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), approved `PLANO-EXUVIA-V4-J2.md`, §§J1.2–J1.4 (provenance outside the public package), and [note on approved texts](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## What changed since 25 September

The historical catalog discussed `REGISTRY.md` and found its integrity incomplete. Approved r17 then specified project files `hbn/livro-razao.jsonl` and `estado.md`, a generated page, and an “unanchored” state. V4 began with its own empty ledger: the earlier dossier remains historical provenance, with no raw-ledger import. Historical sources: `versao_3_0_0/site/data/temas.toml`, theme 08, and `versao_3_0_0/core/04-artefatos.md`; current sources: [Interview me r17, §§8–8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [initial status](../../01-estado/ESTADO.md).

## What is missing

Tool-mediated writing and verification with baton possession, generated status, a signed anchor, and a human ledger view are missing. Requirement D remains a test specification, not an operating protection; without the tool, the result must retain the limit notice. Sources: [specification r11, requirements B and D](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [note on approved texts](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## Next step

Test the format in a small project: record a decision, a review, and a delivery, check the links, and show a readable page. A contributor can offer a negative case involving an altered, removed, or rewritten line, clearly stating whether an anchor exists. Sources: [Interview me r17, §§8–9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [specification r11, requirement D](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

**Point to clarify in an Interview me series:** what folder map would let a person find a decision without asking an AI? Question source: historical catalog, theme 08.

## Sources

- [Interview me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [specification r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [initial status](../../01-estado/ESTADO.md), [V4 ledger](../../01-estado/livro-razao.jsonl), and [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md).
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 08, and `versao_3_0_0/core/04-artefatos.md`; sources of provenance, not current rules. See the [bridge](../../90-ponte-legado/INDICE.md).

V4 license: **AGPLv3** — [decision 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [license text](../../LICENSE).
