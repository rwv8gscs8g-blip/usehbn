# V4 map: what exists and what comes next

[Português](MAPA.md) · [Start here](00-LEIA-PRIMEIRO.en.md) · [Sources](01-estado/FONTES.md)

This page covers **all 144 IDs** from the complete source map, preserving its gaps. It is an editorial synthesis **UNDER CONSTRUCTION (EM CONSTRUÇÃO)** for the public founding release. Each item's state distinguishes approved text, human decisions, construction, vision and history; it does not claim that every planned component has been delivered. Sources: M, §1, A1–A5; P3, §§4 and 6; P4, §§D and I.

## States and limits

| Canonical state | Meaning |
|---|---|
| **PRONTO — READY** | An owner-approved rule, only within the scope of the four texts in decision 0009. It does not activate the tool described in those texts. |
| **DECIDIDO — DECIDED** | The owner chose a direction; wording, construction, review or execution may still be pending. |
| **EM CONSTRUÇÃO — UNDER CONSTRUCTION** | Construction or preparation is underway; this does not mean approved. |
| **VISÃO — VISION** | A documented direction, hypothesis or gap; details remain undecided. |
| **HISTÓRICO — HISTORICAL** | A source or evidence from another stage; copying or indexing it does not make it a current rule. |

**What is ready today is Entreviste-me as a rule**, together with the other three approved texts. The security specification describes a tool that does not yet exist. Section 12 of r17 still applies to the release with the tool; this is the founding release, with the real-person test still not performed. Sources: D9; D11, items 2–3; S9, response 12.

**Code and measurements.** K+ (with evidence), K~ (partial evidence) and K− (without evidence or dead code) are historical inventory classifications reported by M. Counts such as 391 tests, 94 bypass attempts and medium findings per cycle were not produced by new tests for this map. The v4 guards and workflows are new construction, requiring their own tests and review; they do not automatically inherit earlier results. Sources: M, §0 and §1/A3; P3, §3; P4, §§B–C and G.

**Destinations.** Paths are relative to `versao_4_0_0/` at the final destination; links to repository root files use `../`. Destinations in this tree are linked; transport will generate `MANIFESTO-SHA256.txt`. An “index” preserves metadata and SHA-256 values; it does not publish raw content. Sources: P3, §§4 and 6; P4, §D.

**Numbering.** `06-arvores/` and `06-exercicio-dos-alunos/` keep the `06-` prefix because the installer, formerly planned as `07-instalador/`, was incorporated into the Stable Tree at `06-arvores/estavel/` by the addendum to decision 0011. The integrated exercise kept its name to preserve references. There is therefore no `07-` directory; the two `06-` paths serve parallel purposes.

## Sources and updates

- **M:** `versao_3_0_0/docs/exuvia-v4/hbn/entregas/exuvia-v4/MAPA-V4-COMPLETA.md`, §1, area A1–A5 and the ID shown in each row. The path identifies the private archive source; its SHA-256 is in [FONTES](01-estado/FONTES.md).
- **P3 / P4:** `PLANO-EXUVIA-V4-v3.md` / `PLANO-EXUVIA-V4-v4.md`, in the historical directory `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/`. P4 adds sections A–I to P3; the latest instructions prevail.
- **J2:** addendum `PLANO-EXUVIA-V4-J2.md`, §§0 and J1.1; the reading of statement J was confirmed in series 10 (decision 0012, item 8).
- **D1–D12:** decisions 0001–0012, with original filenames and hashes in [08-historia](08-historia/README.md). **S2, S6, S8, S9, S10:** the corresponding series in [08-historia/entrevistas/](08-historia/entrevistas/); R means response. [Series 9](08-historia/entrevistas/serie-009.md) and [series 10](08-historia/entrevistas/serie-010.md).
- **R5:** `rodada-5/google-gemini.md` and `rodada-5/anthropic-claude.md` reviews in the plans directory; both returned “ok”. Their privacy and publication-limit notes were incorporated; earlier plan reviews were not used in this construction.

Decisions after M resolve the license as **AGPL-3.0-only** (decision 0012, item 4), record the previously missing decisions 0011 and 0012, reject kit v1 (S9, heading), and make earlier history **private and archived** (S9, response 24; P4, §I/M2). The public can verify internalized excerpts and the hashes in the [legacy bridge](90-ponte-legado/INDICE.md). This does not prove that renaming, archiving, Release, Pages or main protection have occurred.

## A1. Principles, trees, membrane, baton, ledger, truth and Wednesday

| ID | Canonical state | What exists, limits and next steps | V4 destination | Source |
|---|---|---|---|---|
| 1.01 | VISÃO | P1–P13 inherited from v3; the v4 wording has no separate approval. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.01; P3 §4; D11 item 2 |
| 1.02 | HISTÓRICO | Original May constitution, preserved as a source. | [02-regras/principios/origem/](02-regras/principios/origem/) | M §1/A1, 1.02; P3 §4 |
| 1.03 | HISTÓRICO | Thesis 38: private source; no internal consumer-project content is published. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A1, 1.03; P4 §I/M2; S9 R14 |
| 1.04 | HISTÓRICO | Original full P11, P12 and P13 texts, as May sources. | [02-regras/principios/origem/](02-regras/principios/origem/) | M §1/A1, 1.04; P3 §4 |
| 1.05 | DECIDIDO | P13 revision: human intent and chat as interface; wording still needs refinement. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.05; D1 item 7; P3 §4 |
| 1.06 | DECIDIDO | P14 is included by the owner's decision; its proposed wording is not an approved rule. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.06; D1 item 7; P4 §D |
| 1.07 | DECIDIDO | Suspension for serious harm and succession: conceptual choices, without full enactment. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.07; P3 §4 |
| 1.08 | DECIDIDO | Periodic auditing and copy retention: the retention period still needs a decision. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.08; P3 §4 |
| 1.09 | VISÃO | One procedure for changing principles: reconcile inheritance and decisions; no new rule is adopted here. | [02-regras/principios/](02-regras/principios/); [02-regras/rito/](02-regras/rito/) | M §1/A1, 1.09; D1 item 7; P3 §4 |
| 1.10 | VISÃO | Annual versus continuous review: a historical conflict still requiring the owner's decision. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.10; P3 §4 |
| 1.11 | HISTÓRICO | Equal treatment, productive distrust, mechanical causes and evolution: inherited from v3. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.11; P3 §4 |
| 1.12 | VISÃO | The principle → module table needs corrections for references to missing modules. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.12; P3 §4 |
| 1.13 | VISÃO | A principle → test → owner → exception matrix is proposed; it has not been built. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.13; P3 §4 |
| 1.14 | VISÃO | Additions to P2, P4, P6 and P10 are AI proposals, not ratified decisions. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.14; P3 §4 |
| 1.15 | PRONTO | Gate and tree markers are documented; markers without a defined condition cannot be emitted. | [02-regras/protocolo/MODULO-MARCADORES-r7.md](02-regras/protocolo/MODULO-MARCADORES-r7.md) | M §1/A1, 1.15; D9; P3 §4 |
| 1.16 | VISÃO | The Principles' position in the refinement order remains undecided. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.16; P3 §4 |
| 1.17 | HISTÓRICO | The owner's October statement on principles and trees: historical source subject to privacy limits. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.17; P3 §4; P4 §I/M2 |
| 1.18 | HISTÓRICO | Three Trees in their original meaning; distinguish the literal choice from AI interpretation. | [05-modulos/tres-arvores/](05-modulos/tres-arvores/); [06-arvores/](06-arvores/) | M §1/A1, 1.18; P3 §4; P4 §D |
| 1.19 | HISTÓRICO | Tree labels and proof labels had different meanings; they do not imply approved promotion. | [05-modulos/tres-arvores/](05-modulos/tres-arvores/); [06-arvores/](06-arvores/) | M §1/A1, 1.19; P3 §4; P4 §D |
| 1.20 | VISÃO | The compiler-gradient connection is a historical proposal, without an adoption decision. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/tres-arvores/](05-modulos/tres-arvores/) | M §1/A1, 1.20; P3 §4 |
| 1.21 | EM CONSTRUÇÃO | The Rust workspace enters `06-arvores/estavel/` without promotion to STABLE; the hbn tool with guarantees A–G remains VISION. The reading of statement J was confirmed in series 10 (decision 0012, item 8). | [06-arvores/estavel/](06-arvores/estavel/); [05-modulos/tres-arvores/](05-modulos/tres-arvores/) | M §1/A1, 1.21; S2 R5–8; J2 §§0, J1.1 |
| 1.22 | HISTÓRICO | The language comparison is a source; the announced Zig review was not performed. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/tres-arvores/](05-modulos/tres-arvores/) | M §1/A1, 1.22; P3 §4 |
| 1.23 | HISTÓRICO | The v3 membrane covered packages, boundaries and hashes; sensitization remained a proposal. | [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.23; P3 §4 |
| 1.24 | HISTÓRICO | The v3 membrane scripts were K− in the inventory; this map did not execute them. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.24; P3 §4 |
| 1.25 | PRONTO | Requirement G describes the barrier as an approved specification; the tool does not exist. | [02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md](02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.25; D9; P3 §4 |
| 1.26 | VISÃO | A membrane directory is planned; the scope of a separate module still needs refinement. | [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.26; P3 §4 |
| 1.27 | PRONTO | Baton: a written rule; tool-enforced ownership has not been implemented. | [02-regras/protocolo/](02-regras/protocolo/) | M §1/A1, 1.27; D9 |
| 1.28 | PRONTO | Ledger: the format is documented; the state generator and verifier are still missing. | [02-regras/protocolo/](02-regras/protocolo/); [01-estado/](01-estado/) | M §1/A1, 1.28; D9; P3 §4 |
| 1.29 | HISTÓRICO | The raw dossier ledger stays private; the new state starts without an anchor. | [01-estado/](01-estado/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A1, 1.29; P3 §4; P4 §I/M2 |
| 1.30 | PRONTO | Truth Barrier: four items in r17; older rules do not replace that text. | [02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md](02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [05-modulos/barreira-da-verdade/](05-modulos/barreira-da-verdade/) | M §1/A1, 1.30; D9; P3 §4 |
| 1.31 | HISTÓRICO | truth_barrier.py: K− heuristic code, a study source with no new evidence. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/barreira-da-verdade/](05-modulos/barreira-da-verdade/) | M §1/A1, 1.31; P3 §4 |
| 1.32 | HISTÓRICO | guardian.py: K~ in the inventory; the test's coverage was not rechecked. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A1, 1.32; P3 §4 |
| 1.33 | HISTÓRICO | Original Wednesday review and constitutional cadence: ratified documents, without demonstrated execution. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/quarta/](05-modulos/quarta/) | M §1/A1, 1.33; P3 §4 |
| 1.34 | DECIDIDO | Wednesday as a weekly improvement cycle; its first execution still needs evidence. | [CONTRIBUA.md](CONTRIBUA.md); [05-modulos/quarta/](05-modulos/quarta/) | M §1/A1, 1.34; S9 R12; D10; P3 §4 |
| 1.35 | DECIDIDO | Wednesday publication, with a recorded exception for the founding release. | [CONTRIBUA.md](CONTRIBUA.md); [01-estado/](01-estado/) | M §1/A1, 1.35; D11 item 1; S9 R12 |
| 1.36 | HISTÓRICO | Weekly Radar and consolidation are sources for Wednesday review, without proving execution. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/quarta/](05-modulos/quarta/) | M §1/A1, 1.36; P3 §4 |

## A2. Modules

| ID | Canonical state | What exists, limits and next steps | V4 destination | Source |
|---|---|---|---|---|
| 2.01 | PRONTO | Entreviste-me r17 is an approved rule; its note explains the release without the tool. | [02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md](02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [05-modulos/entreviste-me/](05-modulos/entreviste-me/) | M §1/A2, 2.01; D9; D11 item 3 |
| 2.02 | PRONTO | Markers r7: approved text; nine pending conditions and the stated limits remain. | [02-regras/protocolo/MODULO-MARCADORES-r7.md](02-regras/protocolo/MODULO-MARCADORES-r7.md); [05-modulos/marcadores/](05-modulos/marcadores/) | M §1/A2, 2.02; D9 |
| 2.03 | HISTÓRICO | The original May markers remain a provenance source. | [05-modulos/marcadores/](05-modulos/marcadores/) | M §1/A2, 2.03; P3 §4 |
| 2.04 | PRONTO | Security specification r11 is approved as a specification; none of the tool's guarantees are active. | [02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md](02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md) | M §1/A2, 2.04; D9 |
| 2.05 | PRONTO | How to use r11 is approved; its dated table is explained in a separate note without changing its bytes. | [02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md](02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md); [02-regras/protocolo/NOTA-DE-ESTADO.md](02-regras/protocolo/NOTA-DE-ESTADO.md) | M §1/A2, 2.05; D9; P3 §2/4 |
| 2.06 | EM CONSTRUÇÃO | Cycle 015 remains a draft; it does not replace the four approved texts. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A2, 2.06; D9; P3 §4 |
| 2.07 | DECIDIDO | Cross-auditing has decisions in series 6; its vision document is not a newly approved rule. | [05-modulos/auditoria-cruzada/](05-modulos/auditoria-cruzada/) | M §1/A2, 2.07; S6; P3 §4 |
| 2.08 | HISTÓRICO | May and v0.3 audits are historical sources; raw content is withheld. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/auditoria-cruzada/](05-modulos/auditoria-cruzada/) | M §1/A2, 2.08; P3 §7; P4 §I/M2 |
| 2.09 | EM CONSTRUÇÃO | Weighting r1 exists in workshop 015; it still requires review and approval. | [05-modulos/ponderacao/](05-modulos/ponderacao/); [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A2, 2.09; D10; P3 §4 |
| 2.10 | HISTÓRICO | Coordination between AIs: original sources and specifications still need refinement. | [05-modulos/coordenacao-entre-ias/](05-modulos/coordenacao-entre-ias/) | M §1/A2, 2.10; P3 §4 |
| 2.11 | HISTÓRICO | Original security documents are sources; v4 technical rules belong in guards/. | [05-modulos/seguranca/](05-modulos/seguranca/); [guards/](guards/) | M §1/A2, 2.11; P4 §D |
| 2.12 | HISTÓRICO | Radar: sources and cards with declared defects; no automatic promotion to rules. | [04-radar/](04-radar/); [05-modulos/radar/](05-modulos/radar/) | M §1/A2, 2.12; P3 §4 |
| 2.13 | HISTÓRICO | Phagocytosis: reconcile models and sources before adopting a single design. | [05-modulos/fagocitose/](05-modulos/fagocitose/) | M §1/A2, 2.13; P3 §4 |
| 2.14 | HISTÓRICO | Consent Capsules: an original source, without a verified schema or implementation. | [05-modulos/capsulas-de-consentimento/](05-modulos/capsulas-de-consentimento/) | M §1/A2, 2.14; P3 §4 |
| 2.15 | HISTÓRICO | The original module index and architecture inform the new index without becoming current rules. | [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A2, 2.15; P4 §D |
| 2.16 | DECIDIDO | The refinement order comes from series 2; the Principles' position remains pending. | [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A2, 2.16; S2 R3; P3 §4 |
| 2.17 | DECIDIDO | Local AI and isolated mode were decided in summarized form; implementation does not yet exist. | [02-regras/membrana/](02-regras/membrana/); [05-modulos/seguranca/](05-modulos/seguranca/) | M §1/A2, 2.17; D4; S6 R1; P3 §4 |
| 2.18 | VISÃO | Future integrations and modules are studies or proposals, not adopted in this delivery. | [04-radar/](04-radar/); [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A2, 2.18; P3 §4 |
| 2.19 | HISTÓRICO | Module-like v0.3 documents remain indexed; classification is still pending. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A2, 2.19; P3 §4 |
| 2.20 | HISTÓRICO | The v3 entry guide is a source; personal records are not republished. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/entreviste-me/](05-modulos/entreviste-me/) | M §1/A2, 2.20; P3 §4/7 |
| 2.21 | VISÃO | The earlier exercise proposal was superseded by series 9; the new flow remains in preparation. | [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A2, 2.21; S9 R1/5/8; P3 §4/6 |

## A3. Code and tools

| ID | Canonical state | What exists, limits and next steps | V4 destination | Source |
|---|---|---|---|---|
| 3.01 | DECIDIDO | Rust reconstruction follows protocol refinement; the Entreviste-me core and installer are distinct components of the Rust workspace. | [06-arvores/](06-arvores/); [06-arvores/estavel/](06-arvores/estavel/) | M §1/A3, 3.01; S2 R5–8; S9 R6/9; P3 §5 |
| 3.02 | HISTÓRICO | The recorded battery contains 94 bypass attempts, not 96; this is not a new run. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.02; P3 §4 |
| 3.03 | VISÃO | The hbn verification core is planned and does not yet exist. | [06-arvores/desenvolvimento/](06-arvores/desenvolvimento/); [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A3, 3.03; D9; D11 item 3 |
| 3.04 | HISTÓRICO | The v3 suite has 391 cases and K~ in the inventory; this map did not rerun it. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.04; P3 §4 |
| 3.05 | HISTÓRICO | The v3 battery reports 94 bypass attempts and K+ in a copy; it does not prove v4. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.05; P3 §4 |
| 3.06 | HISTÓRICO | The v3 containment code and batteries are K~; material from the excluded workstream is not incorporated. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.06; P3 §7 |
| 3.07 | HISTÓRICO | The v3 runner and guards are reference material with partial evidence; v4 guards are built separately. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.07; P3 §3/4 |
| 3.08 | EM CONSTRUÇÃO | V4 CI is new; the poor v3 CI status was not revalidated or treated as v4 evidence. | [guards/ci-entry.sh](guards/ci-entry.sh); [.github/workflows/hbn-shield.yml](../.github/workflows/hbn-shield.yml) | M §1/A3, 3.08; P3 §3; P4 §C |
| 3.09 | EM CONSTRUÇÃO | V4 local-hook contracts are under construction; installation at the destination was not performed here. | [guards/hbn-guards-runner.sh](guards/hbn-guards-runner.sh); [AGENTS.md](../AGENTS.md) | M §1/A3, 3.09; P3 §3; P4 §G/N02 |
| 3.10 | HISTÓRICO | Hearback signatures are historical precedent; v4 requires the owner's own signatures. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [EXUVIA-AUTORIZADA.md](EXUVIA-AUTORIZADA.md); [.hbn/operators/](../.hbn/operators/) | M §1/A3, 3.10; P4 §B |
| 3.11 | DECIDIDO | V4 starts in a new repository; the proposed activation bridge through v3 guards was superseded. | [TRANSICAO.md](TRANSICAO.md); [EXUVIA-AUTORIZADA.md](EXUVIA-AUTORIZADA.md) | M §1/A3, 3.11; S9 R19–22; P3 §3; P4 §H/I |
| 3.12 | HISTÓRICO | Atomic exuvia K−, rollback K+ and snapshot upgrade K−: old evidence, not executed here. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.12; P3 §3/4 |
| 3.13 | HISTÓRICO | Eighteen v3 JSON schemas were classified K−; a format is not a test. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.13; P3 §4 |
| 3.14 | HISTÓRICO | The v0.3 Python package has historical K+ evidence and is orphaned; it informs Rust concepts. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-arvores/](06-arvores/) | M §1/A3, 3.14; P3 §4 |
| 3.15 | HISTÓRICO | V0.3 and v2 guards are historical copies with no authority in v4. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.15; P3 §4 |
| 3.16 | HISTÓRICO | Audit and work leftovers are not approved tools and are not executed. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.16; P3 §7 |
| 3.17 | EM CONSTRUÇÃO | An earlier Zola build does not prove the v4 site; the new site depends on v4 sources. | [site/](site/) | M §1/A3, 3.17; P3 §4/6; P4 §D |
| 3.18 | HISTÓRICO | Older interview and publication tools have evidence limits and remain in the private-source index. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.18; P3 §7 |
| 3.19 | HISTÓRICO | Cleanup and checking tools are K+ in the inventory, without demonstrated integration. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.19; P3 §4/7 |
| 3.20 | HISTÓRICO | The v3 guard installer is K~; it is not the v4 usehbn installer. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-arvores/estavel/](06-arvores/estavel/) | M §1/A3, 3.20; P3 §5 |
| 3.21 | HISTÓRICO | The lost admission guard belongs to excluded copies from another workstream; it is not incorporated. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md), limites | M §1/A3, 3.21; P3 §7 |
| 3.22 | VISÃO | Candidates outside usehbn were neither imported nor tested in this construction. | [MAPA.md](MAPA.md), limites; [06-arvores/](06-arvores/) | M §1/A3, 3.22; P3 §7 |
| 3.23 | HISTÓRICO | Private consumer-project reference: no internal content is published. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.23; P3 §7; S9 R14; P4 §I/M2 |
| 3.24 | EM CONSTRUÇÃO | Older workflows are replaced by v4 proposals at the new repository root. | [.github/workflows/](../.github/workflows/) | M §1/A3, 3.24; P3 §3/4; P4 §C/G |
| 3.25 | HISTÓRICO | Record and channel tools were used, but their code is not preserved as a product. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [01-estado/](01-estado/) | M §1/A3, 3.25; P3 §4 |
| 3.26 | EM CONSTRUÇÃO | Approved-text hashes are sources; the final manifest will be generated during transport, not in this workshop. | [02-regras/protocolo/](02-regras/protocolo/); `MANIFESTO-SHA256.txt (transporte)` (planned) | M §1/A3, 3.26; D9; P4 §B |
| 3.27 | HISTÓRICO | The other workstream's branch and unrecorded files are excluded from incorporated content. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md), limites | M §1/A3, 3.27; P3 §7 |
| 3.28 | HISTÓRICO | Local program settings are private; none of their contents are published. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.28; P3 §7; P4 §I/M2 |

## A4. History, decisions and process

| ID | Canonical state | What exists, limits and next steps | V4 destination | Source |
|---|---|---|---|---|
| 4.01 | HISTÓRICO | A consolidated timeline with source limits; older exuvia numbering was inconsistent. | [TRANSICAO.md](TRANSICAO.md); [08-historia/](08-historia/) | M §1/A4, 4.01; P3 §4 |
| 4.02 | HISTÓRICO | V0.3, Honest Foundation: a legacy of rules, code and context cost. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.02; P3 §4 |
| 4.03 | HISTÓRICO | V2 was built but never activated; it is not the current rule set. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.03; P3 §4 |
| 4.04 | HISTÓRICO | V3 introduced version locking; its product completeness was recorded as partial. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.04; P3 §4 |
| 4.05a | DECIDIDO | Solving problems and reducing bureaucracy matter more than simply being smaller. | `08-historia/decisoes/`; `00-LEIA-PRIMEIRO.md` | M §1/A4, 4.05a; D1 item 0 |
| 4.05b | PRONTO | Measuring the owner's workload is a written rule; no measurement series has been demonstrated. | `02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md`; `01-estado/` | M §1/A4, 4.05b; D9 |
| 4.06 | VISÃO | The comparison of losses between versions is an AI proposal, not a ratified assessment. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.06; P3 §4 |
| 4.07 | HISTÓRICO | Older statements preserve provenance; archive inclusion does not give them normative authority. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.07; P3 §4; P4 §I/M2 |
| 4.08 | HISTÓRICO | The 17 responses in decision 0001 distinguish literal statements from AI interpretation. | [08-historia/decisoes/0001-respostas-e-falas-do-titular-20261122.md](08-historia/decisoes/0001-respostas-e-falas-do-titular-20261122.md) | M §1/A4, 4.08; D1 |
| 4.09 | PRONTO | Direct channels or on-screen copy-and-paste and saved prompts are rules through approved r17. | [02-regras/protocolo/](02-regras/protocolo/); [08-historia/decisoes/](08-historia/decisoes/) | M §1/A4, 4.09; D2; D9 |
| 4.10 | HISTÓRICO | Incident 0003: undelivered request and incorrect channel detection; a source for corrections. | [08-historia/decisoes/0003-falha-canal-copia-na-tela-ciclo-004.md](08-historia/decisoes/0003-falha-canal-copia-na-tela-ciclo-004.md) | M §1/A4, 4.10; D3 |
| 4.11 | DECIDIDO | Isolated operation: confirmation covered the summary, not every interpretive addition. | [08-historia/decisoes/0004-funcionamento-isolado-e-ias-locais.md](08-historia/decisoes/0004-funcionamento-isolado-e-ias-locais.md); [02-regras/membrana/](02-regras/membrana/) | M §1/A4, 4.11; D4; S6 R1 |
| 4.12 | DECIDIDO | The switch of the Google reviewer to Neon Medium was recorded; it does not revalidate earlier cycles. | [08-historia/decisoes/0005-motor-do-gemini-neon-medium.md](08-historia/decisoes/0005-motor-do-gemini-neon-medium.md) | M §1/A4, 4.12; D5; S8 R1 |
| 4.13 | PRONTO | Decision 0009 approves four texts and replaces the versions in 0006 without deleting history. | [02-regras/protocolo/](02-regras/protocolo/); [08-historia/decisoes/](08-historia/decisoes/) | M §1/A4, 4.13; D9 |
| 4.14 | DECIDIDO | Claude reviewer in a separate process, with declared channel limits and corrections. | [08-historia/decisoes/0007-canal-da-revisora-claude.md](08-historia/decisoes/0007-canal-da-revisora-claude.md) | M §1/A4, 4.14; D7; S8 R3 |
| 4.15 | DECIDIDO | Model and effort selection is recorded practice; Weighting still needs its own review cycle. | [08-historia/decisoes/](08-historia/decisoes/); [05-modulos/ponderacao/](05-modulos/ponderacao/) | M §1/A4, 4.15; D8; D10 |
| 4.16 | DECIDIDO | Series 1–8 and series 9 have clean public copies; only approved content becomes a rule. | [08-historia/entrevistas/](08-historia/entrevistas/) | M §1/A4, 4.16; D9; D11; P3 §4 |
| 4.17 | HISTÓRICO | Cycles 001–008: public summary without publishing raw reviews or records. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.17; P3 §4/7 |
| 4.18 | HISTÓRICO | Medium findings in 009–014: 11→4→2→1→1→0 per review; these are neither unique problems nor an efficacy test. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.18; P3 §4 |
| 4.19 | HISTÓRICO | Errors and lessons include failures in interviewing, transport, rules and consolidation. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.19; P3 §4 |
| 4.20 | HISTÓRICO | Raw reviews, prompts and records stay private; the public receives a summary and hashes. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [08-historia/](08-historia/) | M §1/A4, 4.20; P3 §7; P4 §I/M2 |
| 4.21 | HISTÓRICO | Original statement JSON is not republished; clean Markdown copies preserve publishable content. | [08-historia/](08-historia/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.21; P3 §7; P4 §I/M2 |
| 4.22 | HISTÓRICO | Intermediate versions and preparation materials remain private sources, not current rules. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.22; D9; P4 §I/M2 |
| 4.23 | EM CONSTRUÇÃO | Cycle 015 and v4 construction remain workshop work; the plan received two approvals and kit v1 was rejected. | [01-estado/](01-estado/); [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.23; S9 cabeçalho; P3 §6; R5 |
| 4.24 | DECIDIDO | The release exception was recorded in decision 0011; it does not prove publication occurred. | [08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md](08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md) | M §1/A4, 4.24; D11 item 1 |
| 4.25 | HISTÓRICO | The source map recorded material outside Git; disk presence does not prove remote preservation. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [01-estado/](01-estado/) | M §1/A4, 4.25; P3 §6/7 |
| 4.26 | HISTÓRICO | The October exercise attempt is historical; its actual delivery was not confirmed. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A4, 4.26; S9 R1; P3 §4 |

## A5. Public, scientific community and students

| ID | Canonical state | What exists, limits and next steps | V4 destination | Source |
|---|---|---|---|---|
| 5.01 | EM CONSTRUÇÃO | The new root README introduces v4 in PT/EN; the older one remains historical. | [README.md](../README.md); [README.en.md](README.en.md) | M §1/A5, 5.01; P3 §4/6 |
| 5.02 | HISTÓRICO | Older licensing is not retroactively changed; v4 has its own LICENSE and NOTICE. | [LICENSE](../LICENSE); [NOTICE](../NOTICE); [TRANSICAO.md](TRANSICAO.md) | M §1/A5, 5.02; S9 R13/18; P4 §D/I |
| 5.03 | DECIDIDO | AGPL-3.0-only was chosen for v4; the official full text and the notice adapted to decision 0012 remain separate. | [LICENSE](../LICENSE); [NOTICE](../NOTICE); [LICENSE](LICENSE) | M §1/A5, 5.03; S9 R13/23; P4 §D; D12 item 4 |
| 5.04 | HISTÓRICO | Licensing analyses and ADRs are historical sources; they do not replace the current choice. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.04; S9 R13; P4 §D |
| 5.05 | HISTÓRICO | The Jekyll site copy is old evidence; the live address was not checked here. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [site/](site/) | M §1/A5, 5.05; P3 §4/6 |
| 5.06 | EM CONSTRUÇÃO | The v4 site will be generated from text sources; v3 Zola content does not approve the new page. | [site/](site/) | M §1/A5, 5.06; P3 §4/6; P4 §D |
| 5.07 | DECIDIDO | An honest site, GitHub links, a single source and a local preview guide publication. | [site/](site/); [.github/workflows/pages.yml](../.github/workflows/pages.yml) | M §1/A5, 5.07; P3 §4/6/7 |
| 5.08 | HISTÓRICO | The November public entry is an older draft; the current flow comes from series 9. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.08; S9 R1/5; P3 §4 |
| 5.09 | EM CONSTRUÇÃO | Earlier root proposals are sources; the new root applies current version, license and security choices. | [AGENTS.md](../AGENTS.md); [README.md](../README.md); [.github/workflows/](../.github/workflows/) | M §1/A5, 5.09; P3 §4; P4 §B/C/D/G |
| 5.10 | HISTÓRICO | Student kit v1 was rejected: do not publish it; the new exercise must follow the series 9 interview. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.10; S9 cabeçalho e R1/5; P3 §4 |
| 5.11 | DECIDIDO | Portuguese and English must use the same source, with NOME.md and NOME.en.md. | [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md); [MAPA.md](MAPA.md); [site/](site/); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.11; S9 R4; P3 §4 |
| 5.12 | DECIDIDO | This is the founding release; r17 §12 still applies to the release with the tool. | [02-regras/protocolo/NOTA-DE-ESTADO.md](02-regras/protocolo/NOTA-DE-ESTADO.md); [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md) | M §1/A5, 5.12; D11 item 3 |
| 5.13 | HISTÓRICO | Publication statements are internalized as excerpts and clean decisions; originals remain private. | [08-historia/decisoes/](08-historia/decisoes/); [08-historia/entrevistas/serie-009.md](08-historia/entrevistas/serie-009.md) | M §1/A5, 5.13; D11; P4 §I/M2 |
| 5.14 | DECIDIDO | Use by a real person has not been tested; it is the first task of the first Wednesday cycle. | [01-estado/](01-estado/); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.14; D11 item 3 |
| 5.15 | HISTÓRICO | The cycles are a single documentary case; they do not demonstrate the protocol's causal efficacy. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A5, 5.15; P3 §4 |
| 5.16 | HISTÓRICO | Thesis 38 is a historical hypothesis; its private source and claims are not validated by this map. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.16; P4 §I/M2; S9 R14 |
| 5.17 | HISTÓRICO | Older phagocytosis sources remain study material, without code promotion. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/fagocitose/](05-modulos/fagocitose/) | M §1/A5, 5.17; P3 §4 |
| 5.18 | HISTÓRICO | Older educational explanations are sources; the current entry distinguishes existing work from vision. | [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.18; S9 R12/15; P3 §4 |
| 5.19 | HISTÓRICO | Credenciamento may be named as the first result of the protocol's practical use; internal content is not disclosed. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.19; S9 R14; P4 §A/I |
| 5.20 | HISTÓRICO | The April architectural review is a source of self-critique, without new evidence in this construction. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.20; P3 §4 |
| 5.21 | HISTÓRICO | The older 22-topic scale is a historical proposal; its counts must not be reused as current status. | [MAPA.md](MAPA.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.21; P3 §4 |
| 5.22 | HISTÓRICO | Kit v3.1.0 was also rejected; it is distinct from kit v1, which was rejected later. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.22; S9 cabeçalho; P3 §4 |
| 5.23 | VISÃO | The five-level educational mode is an older source; its adoption is undecided. | [02-regras/rito/](02-regras/rito/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.23; P3 §4 |
| 5.24 | HISTÓRICO | Podcast and master study materials are historical; cited standards were not rechecked. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.24; P3 §4/7 |
| 5.25 | EM CONSTRUÇÃO | Contribution and citation receive v4 texts; older documents remain in the index. | [CONTRIBUA.md](CONTRIBUA.md); [CITATION.cff](../CITATION.cff); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.25; S9 R9/15; P4 §D |
| 5.26 | DECIDIDO | Plan v4 supplements v3 and received two approvals in round 5; that does not automatically approve construction. | [01-estado/FONTES.md](01-estado/FONTES.md); [01-estado/](01-estado/) | M §1/A5, 5.26; P3 §6; P4 §A–I; R5 |
| 5.27 | HISTÓRICO | The raw Proposal and Complete Document stay private; only source metadata and hashes enter the index. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.27; P3 §7; P4 §I/M2 |
| 5.28 | PRONTO | The guide's table of missing components is approved text, read with the current state note. | [02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md](02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md); [02-regras/protocolo/NOTA-DE-ESTADO.md](02-regras/protocolo/NOTA-DE-ESTADO.md) | M §1/A5, 5.28; D9; D11 item 3 |
| 5.29 | DECIDIDO | Earlier history becomes private and archived; v4 publishes clean copies and hashes without controlling older forks. | [TRANSICAO.md](TRANSICAO.md); [08-historia/](08-historia/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [NOTICE](../NOTICE) | M §1/A5, 5.29; S9 R24; P4 §H/I/M2 |
| 5.30 | HISTÓRICO | The older all-version catalogue is a private proposal; it is not v4's public map. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [MAPA.md](MAPA.md) | M §1/A5, 5.30; P3 §7; P4 §I/M2 |
| 5.31 | HISTÓRICO | Older website sources remain archived; index inclusion does not authorize publishing their data. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.31; P3 §7; P4 §I/M2 |
| 5.32 | HISTÓRICO | The old dossier entry stays private; v4's public entry is BOOT and LEIA-PRIMEIRO. | [BOOT.md](BOOT.md); [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.32; P3 §4; P4 §I/M2 |

## What this map did not verify

It did not execute legacy code, the site, installer or guards; visit the published service or query GitHub; test with a real person; or approve modules, visions or principles. The state of the other components must be checked after transport. Final privacy review of the complete package and the owner's check before signing remain pending under P4, §I/A09. The manifest will be generated during transport under P4, §B.

The 144 IDs were automatically compared with M: no omissions, additions or duplicates. PT and EN were generated from the same construction table, with identical order, state, destination and reference for each ID. Translation is editorial; literal owner quotations should be read in the clean series and decisions.

---
*AGPLv3 from v4 onward; historical versions retain their publication license.*
