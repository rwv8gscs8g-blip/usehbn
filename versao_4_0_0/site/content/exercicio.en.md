+++
title = "Student exercise"
description = "From the initial project to the submitted version: interview, build, two reviews and self-assessment."
template = "page.html"
[extra]
state = "DECIDED"
+++

**Estimated time:** 6 to 10 hours over 2 or 3 days. This is an estimate. For students in any field with an end-of-term project. The entry text is **UNDER CONSTRUCTION** and may change in future classes.

## Role map

Use models from **three different companies**. A family is the company that trained the model, not the app name. You may use free accounts.[1]

| Role | Company (family) | Conversation |
|---|---|---|
| Interview | [reviewer 1 company] | New conversation; the RECORD stays here. |
| Builder | [builder company], different from the interview company | New conversation; receives the FINAL REQUEST, decisions and initial project. |
| Reviewer 1 | [reviewer 1 company], the interview company | Another new conversation, **without pasting the interview, RECORD or planning context**. Declare the tradeoff: the family that interviewed also reviews, but does not build.[2] |
| Reviewer 2 | [reviewer 2 company], a third company | New conversation; receives the same full package as reviewer 1. |

| App | Company (model family) |
|---|---|
| ChatGPT | OpenAI |
| Gemini | Google |
| Claude | Anthropic |
| Meta AI | Meta |
| DeepSeek | DeepSeek |
| Grok | xAI |
| Copilot (Microsoft), Perplexity and Poe | Depends on the model selected. Check which company trained it; if you do not know, do not use it to review. |

## Before Step 1

**Fill in the “start” column of the self-assessment now** and keep it unchanged. Set aside your initial statement, project description and initial version, if you have one. If there was no initial version, write “there was none” in part 1 of the submission file.[3]

**Do not paste real cases.** Describe situations in general terms. Before **typing your free statement**, pasting or attaching material, remove third parties’ names, documents and contact details; addresses; case or patient record numbers; bed numbers; exact dates and ages; locations; company names; health information; amounts; and identifying photos. For code, remove .env files, keys, tokens, real user or location data, and names in git history; send only the needed files. Remove the author, comments, tracked changes and other file metadata. Check every attachment before sending it to an AI. Where patients or people receiving assistance are involved, ask your supervisor about approval from the placement, a committee or professional confidentiality requirements.[4]

On free accounts, conversation content may be used for training, depending on service settings. Check those settings before sharing. You decide what to send. Keep your material somewhere you control; the chat does not save a file on your device by itself.

Download the [raw Interview me r17 file](https://raw.githubusercontent.com/rwv8gscs8g-blip/usehbn/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md): open the link, choose “Save page as…” or “Download linked file”, and save it with the .md extension. The file has **613 lines, about 69 KB, and exists only in Portuguese**. **Attach the file** to the interview conversation; do not paste its text. In a browser, r17 §§1–7b.5 and 9 apply in the “sem instalar” (“without installing”) column. Sections 8, 10, 11 and 12 do not apply. If the AI cannot read all of r17, **stop and switch AIs**; do not accept the ✅ notice or start the interview.[5]

## Step 1 — Interview

Start a new interview conversation and attach r17. Then paste the entry text. Your free statement comes before the questions. Immediately after your statement, the AI offers a short diagnosis of your initial project, if any, to guide the questions; you choose whether to paste it, attach it or decline. The diagnosis does not rewrite your project. Answer the series without letting the AI choose for you. Keep the **final RECORD**, decisions and **FINAL REQUEST**; you need not copy the entire chat.[6]

## Step 2 — Build

In a new conversation with [builder company], send the FINAL REQUEST, decisions and initial project, if any. Ask for **version 1**. For code, the AI proposes changes; **you apply and test them**. Check the sources for technical facts before using them.[7]

## Step 3 — Two reviews

Open a new conversation for each reviewer. Send both the same FINAL REQUEST, decisions and **complete version 1**. Do **not** send reviewer 1 the interview, RECORD or planning context. This reviewer is from the interview family but has not received that context: this is the declared tradeoff. Neither reviewer may be from the builder’s family. Keep both reports. Without the hbn tool, there is no mechanical approval seal.[2]

If the package does not fit, send “part 1 of N”, “part 2 of N” and so on without cutting sentences. Identify name, version, number and size; end each part with “fim da parte k de N” (“end of part k of N”). **For code, use one file per part and give its filename.** Keep a separate copy of the first and last sentence of each part, without sending it to reviewers; for code, keep the first and last line of each file. A reviewer gives a report only after the last part and begins by repeating these excerpts and each closing line. Compare the repetition with your copy. If a part is missing, the repetition is wrong or the AI cannot retain everything, the report is invalid. This does not prove that the material between the excerpts was read.[8]

**Hashes** are codes calculated from files to compare versions. In this exercise, reports state “HASHES: não conferidos por ferramenta” (“not checked by a tool”); nobody invents a code.

## Step 4 — Adjust and close

Read both reports. If version 1 received two “ok” reports on the same package, with no high or medium findings and no open security failure, it can be the submitted version; put low findings on the outstanding-items list. If changes are needed, ask the builder for **version 2**. If the reports disagree, the builder asks you before making a change; you decide. Run **at most one more round**, with both reviewers, on complete version 2. Two “ok” reports on the same version, with no high or medium findings and no open security failure, close the review; low findings remain listed and do not block “ok”. If a high or medium finding remains after that round, **stop**.[9]

The **submitted version** is the latest version with two reports, or version 2 labelled **“adjusted, not reviewed”**, together with outstanding items. Link each report to the version it examined. Do not call a later change reviewed. Only with those two “ok” reports on the same version, with no high or medium findings and no open security failure, record: “revisado sem a ferramenta hbn (não verificado — só nesta conversa)” (“reviewed without the hbn tool; unverified, in this chat only”).[9]

## Self-assessment — start and end

Fill in **start** **before Step 1** and keep it unchanged. Fill in **end** after the work. For each point, give a score from 1 to 5 and one sentence of evidence. Scale: **1 = vague; 3 = reasonable; 5 = clear and supported by evidence**. For “Quality of the deliverable” at the start, assess the initial version or write “there was none”.[3]

| Point | Start: score 1–5 + evidence | End: score 1–5 + evidence |
|---|---|---|
| Clarity of the problem |  |  |
| Audience |  |  |
| Scope |  |  |
| Decisions |  |  |
| Quality of the deliverable |  |  |
| Confidence to present |  |  |

**What changed:** one paragraph comparing start and end.

**My score:** give yourself an overall score and explain it.

## Submit

**You submit one file, in any format you choose**. Only these four parts are required, in this order:

1. Initial statement and initial version; if there was no initial version, write “there was none”.
2. Final interview RECORD.
3. Submitted version, with the two corresponding reports and the outstanding items; identify the three companies and the version each report examined.
4. Self-assessment with the preserved start, end, paragraph and justified score.

**Recommended authorship line:** “My work: ___; AI-produced work: ___”.[10]

**Subject:** “[useHBN] Projeto final — Nome — Turma”. Filled example: “[useHBN] Projeto final — Aluno 01 — TURMA-01”. Send it to the coordinator’s address, copying the professor, according to the coordination office’s instructions; it also supplies the deadline and class. The AI does not send it for you.

## Prompts to copy

### Entry text

~~~text
UNDER CONSTRUCTION — exercise entry text derived from Interview me r17.

I want to do the Interview me exercise. I attached the r17 file. Follow these steps in order:

1. Read the entire attached r17 and tell me whether you could. If you did not read it all, do not show ✅; state the limit and stop. I will switch AIs. If you read it all, repeat the first and last lines of r17 so I can compare them with the file. In this browser, r17 §§1–7b.5 and 9 apply in the “sem instalar” (“without installing”) column. Sections 8, 10, 11 and 12 do not apply. The RECORD stays in this chat, not on my device.

2. Only after reading it all, show exactly this notice: “✅ HBN ACTIVE (unverified — this chat only) — useHBN is active in this chat. It helps organize and check, but does not save anything on your device: keep the RECORD block I will show. The final checks are yours.”

3. Begin every reply with “✅ HBN ACTIVE (unverified — this chat only) · Interview me · series N, questions X–Y of Z”. Follow all notices and markers in r17 §§3.2–3.3: permitted markers carry “(unverified — this chat only)”; never emit 🤝, 🟢, 🔵 or the nine markers without defined conditions. Do not claim automatic verification. On exit, show “useHBN ended (unverified — this chat only). It was an aid for organizing and checking; the final checks are yours. Copy the RECORD block below: it is the only copy.”

4. Before my free statement, remind me to anonymize third parties’ personal data and confidential information even in what I type. Ask: “In your own words, what do you want to do, and for whom?” Keep my words exactly; if my statement is empty, ask again.

5. Immediately after my free statement, offer a short diagnosis of my initial project, if any, only to guide the questions. Do not rewrite it. Repeat the anonymization reminder before I attach or paste it. Let me choose to paste, attach or decline. Do not assume authorization. In this exercise, this offer takes the place of the r17 §2 participation question: I continue with a new interview and peer review.

6. Conduct one series of up to 50 questions, ending with 2 or 3 about the interview itself, with no more than four per block. Before each block, use two lines to say what is decided and what this block will decide. Each question offers A recommended and explained, B, C and D viable, and E free, with effect, example, benefit and tradeoff. Do not preselect; silence and “explain first” are not choices. Separate my words, your interpretation and my authorization; confirm pending interpretations with me before closing.

7. Propose closing when the goal, audience, scope, format and acceptance criteria are clear. Only I close it by writing “encerrar” (“close”). If I write “pausa” (“pause”), show the RECORD for me to keep; to resume, I will open a new conversation, attach r17, paste this entry text and the RECORD. Show the RECORD at the end of the series and at closing. It contains my exact initial statement; for each question, the question, options A–E as shown and my answer; and, separately, your interpretations of my E answers. Do not invent a hash or line number you did not calculate.

8. At closing, give numbered decisions, open questions and a FINAL REQUEST with: goal; audience; scope and out of scope; deliverable format; acceptance criteria; numbered decisions; open questions with the instruction “the builder asks, does not decide”; starting material. Show the RECORD and the exit notice too.
~~~

### Build prompt

~~~text
You are the builder AI, from [builder company], different from the interview and both reviewers. Read everything below and build version 1 from the initial project, if any, without discarding material or inventing decisions. If a question is open, ask me; do not decide for me. Cite sources for technical facts and mark what you could not check. For code, propose files and changes; I apply and test them. Say what you received, did and did not verify. Return complete version 1 for me to keep. Send nothing on my behalf.

=== PASTE THE FINAL REQUEST HERE ===
=== PASTE THE DECISIONS HERE ===
=== PASTE THE INITIAL PROJECT HERE (or write “there was none”) ===
~~~

### Reviewer 1 prompt

~~~text
You are reviewer 1, from [reviewer 1 company], the interview company, but in a new conversation without the interview, RECORD, planning context or persistent memory. This is the declared tradeoff. The builder is [builder company] and the other reviewer is [reviewer 2 company]. Read the complete package; if anything is missing or you cannot retain it all, say so and do not issue a valid report. If it arrives in parts, after the last part repeat each part’s first and last sentence (for code, each file’s first and last line) and “fim da parte k de N” (“end of part k of N”). Check fit with the request, decisions and technical facts against sources. Do not edit the version. Open with exactly “VEREDITO: ok|devolver”. Classify every finding as high, medium or low; if it concerns security, say “security”. “ok” requires no high or medium findings. State what you checked and your limits. Write exactly “HASHES: não conferidos por ferramenta”. Close with exactly “parecer sem a ferramenta hbn (não verificado — só nesta conversa)” (“report without the hbn tool; unverified, in this chat only”).

=== PASTE THE FINAL REQUEST HERE ===
=== PASTE THE DECISIONS HERE ===
=== PASTE COMPLETE VERSION 1 HERE (or numbered parts) ===
~~~

### Reviewer 2 prompt

~~~text
You are reviewer 2, from [reviewer 2 company], different from the builder [builder company] and reviewer 1 [reviewer 1 company]. This is a new conversation. Read the same complete package; if anything is missing or you cannot retain it all, say so and do not issue a valid report. If it arrives in parts, after the last part repeat each part’s first and last sentence (for code, each file’s first and last line) and “fim da parte k de N” (“end of part k of N”). Look for omissions, challenge assumptions and check technical facts against sources. Do not edit the version. Open with exactly “VEREDITO: ok|devolver”. Classify every finding as high, medium or low; if it concerns security, say “security”. “ok” requires no high or medium findings. State what you checked and your limits. Write exactly “HASHES: não conferidos por ferramenta”. Close with exactly “parecer sem a ferramenta hbn (não verificado — só nesta conversa)” (“report without the hbn tool; unverified, in this chat only”).

=== PASTE THE FINAL REQUEST HERE ===
=== PASTE THE DECISIONS HERE ===
=== PASTE COMPLETE VERSION 1 HERE (or numbered parts) ===
~~~

### Adjustment prompt

~~~text
You are the builder AI from [builder company]. Read complete version 1 and both full reports. Address every finding and produce complete version 2 without erasing my decisions. If the reports disagree, ask me before changing anything; do not consolidate alone. Show changes and outstanding items. I will send version 2 to at most one more round with the same two families. Do not call a changed version reviewed without two reports on that version.

=== PASTE COMPLETE VERSION 1 HERE ===
=== PASTE REVIEWER 1 REPORT HERE ===
=== PASTE REVIEWER 2 REPORT HERE ===
~~~

For the additional round, reuse the reviewer prompts, replacing “VERSION 1” with “VERSION 2” in the markers and sending complete version 2.

## Editorial notes

[1] Free accounts are a practical option, not a condition of decision 0014; the training caution helps students choose what to share.

[2] Decision 0014, item 6, applies the role tradeoff described in r17 §9.1 to this exercise. Reviewer 1’s new conversation does not receive the interview.

[3] Decision 0014, items 9 and 10, fixes the start before the interview and allows any format; “there was none” records an absent initial version without inventing one.

[4] The field-specific list puts the privacy requirement in decision 0014, item 3, into practice. Check placement, committee or professional confidentiality requirements where applicable.

[5] Attaching r17 and stopping if the AI cannot read all of it come from item 8. Compare the first and last lines repeated by the AI with the file; this does not prove it read the middle. The browser guide applies the specified r17 sections without pretending to install or verify with the tool.

[6] In this exercise, the short diagnosis offer replaces the r17 §2 participation question; the free statement still comes first.

[7] “Version 1” names the builder’s output. For code, the student applies and tests changes.

[8] The short parts rule adapts r17 §7b.4 for manual sending and code; repeating the ends does not prove the middle was read.

[9] Decision 0014, item 7, limits work to one new round. R17 §9.3 requires two “ok” reports on the same content for the without-tool review label.

[10] The authorship line is recommended, not required; decision 0014, item 9, requires only the four parts.

Sources: [decision 0014](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/decisoes/0014-exercicio-dos-alunos-com-o-entreviste-me.md), [series 12](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/entrevistas/serie-012.md) and [Interview me r17](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).
