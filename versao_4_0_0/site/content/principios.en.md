+++
title = "Principles P1–P14"
template = "page.html"
[extra]
state = "UNDER CONSTRUCTION"
+++

**Document state: IN PROGRESS for v4.** P1–P13 are **VISION — inherited v3 text, not approved in v4** (decision 0011, item 2). P14 was **DECIDED** by the human
owner, but its wording is still **proposed**. The full May sources are
preserved as HISTORICAL originals.

**Sources for P1–P13:** v3 `core/01-principios.md`, “P1–P13” and “Cadência de
revisão”; `MAPA-V4-COMPLETA.md`, §1/A1, items 1.01, 1.05, 1.06 and
1.09–1.12; v4 plan, §D. The statements, derived axioms, checks, and module
relationships below come from the v3 text. Historical references and
privacy-sensitive wording were adjusted. No proposed change to P14, P13,
or review cadence has become a rule.

## Reading the states

- **VISION — inherited v3 text, not approved in v4:** P1–P13 were active rules of equal constitutional weight in v3; they are not adopted rules in v4 (decision 0011, item 2).
- **DECIDED:** the human owner made a choice, but wording, review, or formal
  adoption is still pending. It does not replace the inherited rule.
- **HISTORICAL:** preserved source, with no authority on its own.

The equal weight of the 13 principles and their use to assess the convergence
of technology, modules, and architectural choices are stated in v3
`core/01-principios.md`, introduction and equality note. The map, §1/A1,
item 1.01, warns that v3 uses condensed wording for P11–P13 without separate
approval of that short form.

## P1–P13 — inherited v3 text

### P1 — Preserve before transforming

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P1.

**Canonical statement:** Preserve every existing artifact in its original
state before transforming it. Sanitized copies are made from the original;
the original stays untouched.

**Derived axioms:** Versioned backups before structural change; a local
mirror before migration; the original survives a failed transformation.

**Check:** Can a snapshot or backup of the state before transformation be
recovered without loss?

**Primarily expressed in:** Consent Capsules (sanitized copy) and
Phagocytosis (each phase preserves its preceding state).

### P2 — Document before executing

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P2.

**Canonical statement:** Before any nontrivial change, document its intent,
scope, and success criterion in a repository file. Executing without prior
documentation violates the principle.

**Derived axioms:** An architecture decision record precedes structural
change; a microdelta plan precedes execution in waves; an empty readback is
undocumented execution.

**Check:** Was there a document (decision record, plan, or readback) before
the commit that executes the change?

**Primarily expressed in:** Coordination among AIs (messages and readbacks)
and Cross Audit (an audit trail for each request).

### P3 — Test before refactoring

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P3.

**Canonical statement:** Refactoring is allowed only when code has active
test coverage. Refactoring without passing tests is a rewrite in the dark.

**Derived axioms:** A green minimum test trio before and after refactoring;
stabilize the test suite first; absent tests prohibit refactoring until a
suite exists.

**Check:** Is a green test baseline documented before the refactoring diff?

**Primarily expressed in:** Phagocytosis (F2→F3 requires passing tests) and
Consent Capsules (schema validation is a test).

### P4 — Explain before automating

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P4.

**Canonical statement:** Every automation has a human-readable explanation
in a canonical document before implementation. Unexplained automatic
behavior is a prohibited black box.

**Derived axioms:** CI/CD pipelines have an explanatory README; protocol
hooks have a source document; the `hbn` command's `--help` cites the
canonical document.

**Check:** Can a person understand what the automation does and why from
the documentation alone?

**Primarily expressed in:** Markers (documented vocabulary) and
Phagocytosis (a document for each phase).

### P5 — Keep humans in control by default

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P5.

**Canonical statement:** Irreversible or system-wide decisions require
explicit human confirmation. AIs may propose, execute reversible operations,
and validate; final approval at risk points belongs to a human.

**Derived axioms:** The operator breaks ties between AIs; public promotion
requires explicit consent; a signed capsule requires `consent.json` naming
the human.

**Check:** Is there a record of human approval for each irreversible decision?

**Primarily expressed in:** Consent Capsules (human signature),
Coordination among AIs (human tie-breaker), and Cross Audit (the human
owner's decision after synthesis).

### P6 — Every evolution must be reversible

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P6.

**Canonical statement:** Every change has a tested, documented rollback
path. An evolution without defined reversal violates the principle even if
it seems harmless.

**Derived axioms:** Test rollback rather than assuming it works; demoting
technology from F4 to F0 is valid; database migrations have a `down` path
before `up` is applied in production.

**Check:** Is there a documented, exercised way to reverse the change?

**Primarily expressed in:** Phagocytosis (demotion via a decision record),
Radar (`archived` allows reentry), and Consent Capsules (revocation by hash).

### P7 — An incorporated technology keeps its identity

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P7.

**Canonical statement:** When useHBN incorporates a technology, it preserves
the original context, source, and reasoning. Incorporation does not erase
the history of what was absorbed.

**Derived axioms:** A capsule's `lesson.md` cites the source;
`evidence.json` carries original references; transition history is
append-only.

**Check:** Can a reader of the incorporated technology reach its original
source?

**Primarily expressed in:** Consent Capsules (evidence and lossless
references) and Radar (preserved transition history).

### P8 — The protocol matters more than the tool

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P8.

**Canonical statement:** Text conventions and formal schemas are the
lasting layer; the tools implementing them are interchangeable. If a tool
and the protocol diverge, the protocol prevails.

**Derived axioms:** The `hbn` CLI is one possible implementation;
Capsules are a textual specification implementable in any language;
Markers are text labels, while emoji affect the human presentation.

**Check:** Would the protocol survive replacement of its current tool?

**Primarily expressed in:** Markers (tool-independent vocabulary),
Capsules (JSON and Markdown), and Coordination among AIs (files rather than
a daemon).

### P9 — Frameworks are disposable; principles persist

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P9.

**Canonical statement:** Adopting a framework or library is a revisable
decision as context changes. Constitutional principles are what persist.
Framework lock-in is a design failure.

**Derived axioms:** Every external dependency has a documented exit
criterion; replacing a framework is expected; an archived framework becomes
an `archived` Radar entry.

**Check:** Would useHBN survive the end of dependency X without a massive
rewrite?

**Primarily expressed in:** Radar (archiving is a normal state) and P11
(chain minimalism follows from P9).

### P10 — Security and nonregression outrank speed

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P10.

**Canonical statement:** When speed conflicts with security or
nonregression gates, security wins. A wave closed with a violated security
gate is not closed.

**Derived axioms inherited from v3:** Eight Glasswing vectors (G1–G8)
block closure if violated; a green minimum test trio precedes a release
tag; the Truth Barrier prevents claims without evidence.

**Check:** Is there an automated gate that blocks a delivery compromised
in security or nonregression?

**Primarily expressed in:** Security, Cross Audit, and Phagocytosis.
The v3 text names G1–G8 and a 30-day F4→F5 nonregression period. This
transcription does not claim those mechanisms are implemented in v4;
see the limitations below and the map, §2/A2, item 2.11.

### P11 — Chain minimalism

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P11.

**Condensed statement:** Before adding a dependency to useHBN, ask whether
the smallest chain it brings yields a gain disproportionate to its
maintenance cost.

**Historical origin:** Typer was archived in May 2026 after its Click and
Rich dependency chain did not yield a proportional gain over argparse.
**Historical marker:** HBN MINIMALIST GATE.

The v3 section is the inherited rule. Read the
full May source as history.

### P12 — Solid substrate

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P12.

**Condensed statement:** The common substrate of useHBN modules should use
a language that offers stability over decades rather than immediate
comfort. Rust is the choice for the Stable Tree's base language.

**Historical origin:** The May 2026 architectural reversal after studying
uv: if the benefit is Rust, write the substrate directly in Rust.
**Historical marker:** HBN SUBSTRATO GATE.

In v3, “constitutional cadence” was a separate operational clause, not
P12. V3 also explained that P12 guided a future Stable Tree and did not
require an immediate rewrite of its then-current Python runtime.
The v3 section is the inherited rule. Read the
full May source as history.

### P13 — AI language abstraction

**State:** VISION — inherited v3 text, not approved in v4. **Source:**
v3 `core/01-principios.md`, P13.

**Condensed statement:** A human operator is fluent in any language their
AI speaks. Language decisions optimize for the AI as the priority client,
rather than direct human ergonomics.

**In plain language (site explanation, not a new rule):** the person decides the goal and checks the result. AI may translate between the conversation and a programming language; that does not replace human judgment or mean the person can write every language.

**Historical origin:** The human owner's May 2026 decision to use Rust
without having typed Rust: an AI translates, a human supervises.
**Historical marker:** HBN AI-ABSTRACTION GATE.

The v3 section is the inherited rule. Its revision for the chat as the
human interface is **DECIDED but unwritten**. Read the
full May source as history.

## P14 — Outlast people and technologies and do good

**State: DECIDED by the human owner; proposed wording only, not yet an
effective principle.** The preserved human statement from October 1,
section “P14”, says literally in Portuguese:

> "P14 — Durar além das pessoas e tecnologias e fazer o bem."

Decision 0001, item 7, literally records: “7)=A. p14 entra, Pelo menos
2 IAS.” The same answer allows more AIs and sets a minimum of two
different families. The October statement also says: “Esse é um princípio
que queremos incorporar como proposta.”

**Builder's proposed wording, not approved:** useHBN should aim to
outlast people and technologies and guide its evolution toward doing
good while keeping people in control. This summarizes the October
statement; its boundaries, evidence, and approval remain open.

V3 requires two documented real incidents for a new P14+, cross audit,
a human decision, an audit capsule, and a new constitutional version
(v3 `core/01-principios.md`, “Cadência de revisão”;
`ADR-009-constituicao-p1-p13.md`, §4). The map, §1/A1, items 1.06
and 1.09, says the application of that full process to P14 still needs
clarification. The choice of two reviewer families does not make
this wording effective.

## Decided changes awaiting wording

- **P13 — DECIDED for revision:** the October 1 statement, section P13,
  asks for a revision that treats chat as the human interface. The
  inherited v3 wording remains until the amendment process. Source:
  preserved October statement, P13; map, §1/A1, item 1.05.
- **P5 and P14 — DECIDED conceptually, not adopted:** suspend action
  when there is grounded risk of serious harm, and handle succession
  authorized by the human. The recorded human response selected option
  letters; the option text is not a literal human statement. Source:
  `respostas-principios-serie-01.md`, UH-01-06/07; map, §1/A1, item 1.07.
- **Cadence — DECIDED as a direction for review, without changing the
  rule:** answer UH-01-11 chose continuous review, while that very record
  says it does not change the current annual cadence. Source:
  `respostas-principios-serie-01.md`, UH-01-11; map, §1/A1, item 1.10.

## Amending principles

In v3, P1–P13 undergo **annual** review, outside the weekly
Sanitization Wednesday. Changing the wording or adding a principle
requires a cross audit by at least two AI families, a human decision
after synthesis, an audit capsule recording why, and preservation of
the old text with `superseded-by`. Adding P14+ also requires two
documented real incidents. Decision 0001, item 7, confirmed the
minimum of two different families. The conceptually proposed
continuous review did not replace this rule. Sources: v3
`core/01-principios.md`, “Cadência de revisão”;
`ADR-009-constituicao-p1-p13.md`, §4–5; decision 0001, item 7;
map, §1/A1, items 1.09–1.10.

## Limits of this transcription

The v3 principle-to-module table and implementation examples express
design relationships; they do not prove that each v4 module or guard
works. In particular, the inherited mention of eight Glasswing
vectors in P10 does not prove that eight are implemented (map,
§2/A2, item 2.11). A principle→test→owner→exception matrix **does
not yet exist** (map, §1/A1, item 1.13). The full May
originals are **HISTORICAL**.

---
*License: AGPLv3. See LICENSE at the repository root.*
