+++
title = "Contribute"
template = "page.html"
+++

A contribution starts by {{< proposta config texto="opening a proposal issue" />}}. State whom it serves, what happens today, what should change and what evidence supports the proposal. Contributions may be text, usage examples, translations, module visions or code. Blank issues are disabled. Source: decision 0012, item 9; series 9, answers 9 and 15; Entreviste-me r17 §§1, 4 and 9.

## From proposal to adoption

1. Record intent and sources. Separate exact human words, interpretation, hypothesis and decision. Do not publish project or third-party data without authorization. Use the map statuses.
2. Prepare a plan with files and expected effects. The planner does not implement their own design. The builder works in a workshop using final paths and states what was verified.
3. Two AI families, different from each other and the builder, review the full content of the same version. A family is defined by who trained the model, checked in the execution record; a different program name does not create another family.
4. Keep both complete reviews. “Ok” means no high or medium findings. Low findings move to the next version; one open for three cycles goes to the owner. Changes after review require a new review of the new bytes.
5. The owner decides adoption and authorizes the protected act. Their approval does not replace a missing review. Without `hbn`, state “reviewed without the hbn tool”; do not issue a mechanical approval seal.

Sources: r17 §§4, 7b.8, 9 and 14; decision 0009. The arrangement where Anthropic plans, OpenAI builds, and Google plus a separate Claude process review was chosen for this dossier; extending it to every project remains undecided (r17 §9.1).

## Propose a check that can be tested

For a guard, show a legitimate change being accepted and a violation being rejected in a test repository with no real data. State its limits. The technical rule lives in guards; the Security module refers to it. Changes to protected areas need a new owner authorization with exact paths and hashes, signed under `usehbn-exuvia`. A used authorization cannot be reused. Sources: plan v3 §3; plan v4 §§B, D and G.

After the issue, changes bound for `main` use `quarta/*` branches and enter only through pull requests. The `main` ruleset must require the **HBN Shield** check for the PR SHA, block direct pushes, deletions and force pushes, and require **zero GitHub account approvals**. The owner's signature authorizes the change and serves as the account review; the two independent AI family reviews above remain required. Branch creation must allow only `main` and `quarta/*`, without bypass actors. Files under `.github/`, including the issue template, are protected and enter in the first signed record. GitHub configuration and trial remain pending. Source: decision 0012, items 3 and 9; {{< repositorio config caminho=".github/workflows/CONTRATO.md" texto="workflow contract" />}}.

See the {{< repositorio config texto="useHBN repository" />}} to learn about the project. To contribute, {{< proposta config texto="open a proposal issue" />}} in the repository.

## Wednesday

**DECIDED:** evolution and releases every Wednesday. The cycle brings together pending issues, lessons, effort required from the owner and resource use. The first task is the complete real-person test, which has not been done. The detailed Wednesday module remains **VISION**, and the older schedule with fixed hours is **HISTORICAL**. Sources: series 9, answer 12; decisions 0010 and 0011; source map §§1/A1, 1.33–1.36.

{{< proposta config texto="Open a proposal issue" />}} with clear sources and limits. Publication remains subject to owner authorization. V4 uses AGPL-3.0-only; earlier history keeps its original license and is private and archived. Sources: decision 0012, items 4 and 9; series 9, answers 13, 18 and 24; plan v4 §I.

AGPL-3.0-only — [full license](@/licenca.en.md).


**Source:** `versao_4_0_0/CONTRIBUA.en.md`.
