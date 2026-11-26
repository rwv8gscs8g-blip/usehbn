+++
title = "Student exercise"
template = "page.html"
[extra]
state = "UNDER CONSTRUCTION"
+++

**Status: DECIDED format; guide UNDER CONSTRUCTION.** Thank you to everyone who helped turn a machine-oriented protocol into something people can use. This exercise comes from series 9, answers 1–8: university students in any field work on their own real project, in Portuguese or English. The verifying `hbn` tool does not exist yet. A complete real-person test has not been performed (decision 0011 §3).

## Seven parts

1. **Study v4.** Read the entry page, status map and approved Interview me r17. Distinguish approved rules from visions.
2. **Prepare your entry and conversation.** At launch, the installer is available for Mac Apple Silicon and Linux ARM: get the matching binary from the Release, verify it, then run `usehbn instalar` and `usehbn verificar`. On Windows and Linux x86_64, use the `.zip` manually until the first Wednesday: verify its signature and hash, then follow the exercise. See the [installation steps](/en/instalar/). State the AI and its model family, language, project goal and authorized folder. In a browser or on a phone without disk access, save the conversation yourself. Do not disclose other people's data without permission.
3. **Run the interview.** Use the matching variant below. Speak freely before question series. Save decisions and the complete construction request.
4. **Build v1.** Give the request to a builder AI, or the same AI with higher effort, and save the result in the chosen folder.
5. **Request evaluation.** Another AI, with high effort and from a different model family, reviews the complete work and records findings and limits.
6. **Request adversarial evaluation and build v2.** A third AI from another family challenges the work. The builder then receives an explicit v2 request with both reports. A changed version needs a new review before it can be called reviewed.
7. **Read and assess.** Read v2, fill in a self-assessment file and **send it yourself** with the proposal to the course coordinator through the channel agreed by the class. The AI does not send it for you.

**Family** means the organization that trained the AI model. Renaming a program or using another model from the same organization does not create a new family.

Sources: series 9 answers 1–8; Interview me r17 §§2–4, 7b, 9, 12.2; the Stable Tree's `usehbn/assets/INICIO.en.md`; decision 0011 §3. The prompts below are **editorial exercise templates**, not newly approved r17 text.

## Installer and disk record — UNDER CONSTRUCTION variant

After `usehbn instalar`, open `usehbn/INICIO.md` in your project folder and follow its entry prompt. This is the disk variant derived from r17; it includes the §3.2 notice for a disk record **without the `hbn` tool**. Check that the AI could read the complete r17 and the `NOTA-DE-ESTADO.md` named in that file. If it could not, give the texts to the AI and state the limit. `usehbn verificar` rechecks the local installation; it does not assess the interview or peer reports. The `usehbn` installer does not install the future `hbn` verification tool.

**UNDER CONSTRUCTION — derived from r17, not the final §12.2 pasteable text.** Source: `06-arvores/estavel/usehbn/assets/INICIO.md`; the installer currently writes the Portuguese template.

## Browser or phone — UNDER CONSTRUCTION variant

Have the {{< repositorio config caminho="blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="complete Interview me r17" />}} ready before pasting this block. This variant adapts `INICIO.md` to a conversation without disk access. **UNDER CONSTRUCTION — derived from r17, not the final §12.2 pasteable text.**

```text
usehbn

I want to use Interview me to clarify my project. You are [AI and family]; my language is [PT/EN]. This is a derived entry prompt, UNDER CONSTRUCTION. The word "usehbn" alone does not load the protocol in an ordinary AI. Ask me to paste the complete Interview me r17 (versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); say whether you could read all of it. If it does not fit or you cannot read it, state that the full protocol was not loaded.

You have no disk access in this conversation. Keep a REGISTRO block I can copy; say that nothing was saved on my device. Present this notice verbatim from r17 §3.2:
✅ HBN ACTIVE (não verificado — só nesta conversa) — useHBN ativo nesta conversa. Ele organiza e confere, mas não grava nada no seu aparelho: guarde o bloco REGISTRO que vou mostrar. As conferências finais são suas.
Mark any other allowed symbol with "(não verificado — só nesta conversa)" and explain its meaning. Without the hbn tool, never emit 🤝, 🟢 or 🔵; the nine markers without defined conditions remain forbidden. Do not claim biometrics, automatic review or a tool approval seal.

First ask me to describe in my own words what I want to do and for whom. Record my exact words; do not open a series with an empty intention. Use at most 50 questions per series, including two or three about improving the interview, and no more than four per block. Before each block, say in two lines what has been decided and what this block decides. Each question has A recommended with a reason, B, C and D viable, and E free text. Explain consequences and tradeoffs; preselect nothing and do not accept silence as an answer. If knowledge is missing, offer further explanation; I may accept, defer or skip it, with my risk recorded in my own words. Keep literal speech, interpretation and authorization separate.

Before delivery, prepare integral review of the same version by two other AIs from different families, distinct from each other and from the builder. Show each prompt so I can save it before sending; do not overwrite it. Screen copying is not automatic review. Finally deliver decisions, open questions and a complete build request, stating what you did not verify. If I say "sair do usehbn", end the protocol, display the REGISTRO for me to keep and state the conversation's limits.
```

## Minimum setup

Record the project and audience, AI and family, language, work folder or lack of disk access, three different model families for building and two reviews, and how prompts, versions and reports will be kept. Renaming a product does not create another family. Source: series 9 answers 2–4 and 7; r17 §9.

## Prompt 1 — build

```text
Build the first version from the complete request and decisions attached. Identify your model family, inputs, changes, files and what you did not verify. Invent no decisions. Save the version and report in the agreed folder; if you cannot write, give me the content to save. Protect project personal data.
```

## Prompt 2 — evaluation

```text
You are reviewer one, from a family different from the builder. Read the request, decisions and full version. Identify what matches, what fails and what you could not verify, citing files or passages. Classify findings and flag any high security issue. State your family and whether you checked hashes. Do not change the built version. Return a report for the student to save.
```

## Prompt 3 — adversarial evaluation

```text
You are reviewer two, from a third family. Read the same complete package and the first report. Challenge assumptions, seek omissions and adverse cases, and record file-level evidence, severity, limits and whether you checked hashes. Do not edit the work. Return an independent report for the student to save.
```

## Prompt for v2

```text
Read v1 and both full review reports. Produce a separate v2 addressing each finding without erasing the student's decisions. Show changes and open issues. State what you did not verify. V2 is new content: do not claim peer approval without a fresh review of v2.
```

## Student self-assessment template

```text
Project and goal:
Course/class (optional):
Builder AI and family:
Reviewer AI 1 and family:
Reviewer AI 2 and family:
Folder/files submitted:
What the interview clarified:
My decisions preserved in v2:
What v2 improved, with evidence:
What remains uncertain or unverified:
Ethical, data and security limits observed:
What I would do differently:
My proposed content and grade, with reasons:
Date I sent it myself to the coordinator:
```

**Submission:** the student fills, reads and sends this file. Source: series 9 answer 8. v4 license: AGPLv3.

**Primary source:** `versao_4_0_0/08-historia/entrevistas/serie-009.md`; guide: `versao_4_0_0/06-exercicio-dos-alunos/EXERCICIO.en.md`.
