# Baton handoff — theme 10 vision

[Concept: origin, status and evolution](../../03-conceitos/bastao/VISAO.en.md).

**Status of this page: VISION.** The one-holder-at-a-time rule for the ledger and status is **READY as text** in [Interview me r17, §7b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), approved by [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md). Verifiable possession is a requirement for the future `hbn` tool, not a function proven in this workshop. Sources: [specification r11, requirement B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [note on approved texts](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## Opening

A baton handoff gives the next AI the status, scope, and open items without relying on previous chat memory. Under r17, only one AI at a time writes to the ledger and `estado.md`; each sent prompt names the baton holder and the single file the recipient may write. Without `hbn`, this is a written rule, not mechanical exclusivity. Source: [Interview me r17, §7b, items 2, 3, and 6](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## What it is for

Avoid two AIs changing the same history at once and enable recovery after a session switch or loss of context. The future tool must bind the capability to the cycle and scope, write under a lock, and transfer possession without an intermediate state. Sources: [Interview me r17, §§7b–8](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [specification r11, requirement B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## What actually exists

There is the approved textual contract and the requirement to save prompts before sending them. This V4 workshop begins with an [empty ledger](../../01-estado/livro-razao.jsonl) and [editorial status](../../01-estado/ESTADO.md); neither proves exclusive possession. The V3 token and guard are **HISTORICAL** predecessors, not a capability already installed in V4. Sources: [Interview me r17, §7b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [initial status](../../01-estado/ESTADO.md); historical provenance `versao_3_0_0/core/02-papeis.md` and `versao_3_0_0/guards/assert-baton-token.sh`.

## What changed since 25 September

The historical catalog called handoff **partial**: a written contract without guaranteed exclusivity. Approved r17 made the single holder, numbered prompts, and no-tool limit explicit; specification r11 detailed tests against concurrent writing and interrupted transfer. Implementation remains open. Historical source: `versao_3_0_0/site/data/temas.toml`, theme 10; current sources: [Interview me r17, §7b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [specification r11, requirement B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md).

## What is missing

A capability unreadable by other AIs, an atomic lock, recovery after failure, and an adversarial test with two sessions are missing. A token hash in text does not itself prevent direct writes to the folder; requirement B calls for control outside AI reach. Source: [specification r11, requirement B, attacks and negative tests](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## Next step

Record a small handoff with scope, last link, and next action, then have two sessions attempt simultaneous writes. A contribution should say which limit was observed in its environment without claiming that the written rule blocked the other AI. Sources: [Interview me r17, §§7b–8](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [specification r11, requirement B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

**Point to clarify in an Interview me series:** what human decision is needed when the baton disappears during urgent work? Question source: historical catalog, theme 10.

## Sources

- [Interview me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [specification r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [decision 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md), and [initial status](../../01-estado/ESTADO.md).
- **HISTORICAL, outside the public package:** `versao_3_0_0/site/data/temas.toml`, theme 10; `versao_3_0_0/core/02-papeis.md`; `versao_3_0_0/guards/assert-baton-token.sh`. See the [bridge](../../90-ponte-legado/INDICE.md).

V4 license: **AGPLv3** — [decision 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [license text](../../LICENSE).
