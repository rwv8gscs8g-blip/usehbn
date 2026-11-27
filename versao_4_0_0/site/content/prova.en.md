+++
title = "Evidence and limits"
description = "What useHBN has done, which written rules apply today, and what still needs testing."
template = "page.html"
+++

## useHBN has already been used to write its own rules

Cycles 001 through 014 document work on the protocol's texts. This is **documentary evidence**, not evidence of performance in real use. [Public source: 08-historia/RELATORIO-DOS-CICLOS.md](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md).

| Figure | Meaning | Public source |
|---|---|---|
| **27 reviews · 18 returned the work** | The sum of reviews and verdicts in cycles 001–014; cycle 002 had only one review. A return led to a correction or new round, not a measured user quality score. | [Cycle report, 001–014](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) |
| **6 complete cycles** | Cycles 009–014 each documented construction by another model family and two reviews. Cycle 015 remains open, without two reviews or approval in this record. | [Cycle report, 009–015](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) |
| **3 AI families** | One built and two others reviewed in the documented arrangement; family refers to the company that trained a model. | [Interview me r17, §9](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md) and [cycle 009](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) |
| **4 texts are written rules** | Interview me r17, Markers r7, Security r11 as a reference, and How to use it r11, in the approved bytes and only within their stated scope. | [Status note](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md) |

**Reference date: 27 November 2026.** These figures are an editorial reading of the public report. The earlier working ledger is private; the [public v4 ledger](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/01-estado/livro-razao.jsonl) does not yet offer a public anchor for that count. We do not present a private figure as public evidence. Sources: the [cycle report](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) and [unified index, theme 08](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/05-modulos/INDICE-UNICO.md).

## What applies today

**Interview me r17** structures free speech, questions, the request, review and limits. Its response to an error has four items when the person points out a discrepancy; Markers r7 defines which notices may be used. Security specification r11 applies **as a reference**: approval of its text does not activate the guarantees of the tool it describes. Sources: [status note](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md) and [r17, §§4, 6 and 9](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

**Credenciamento** is named as the first result of the protocol's objective use, according to [series 9, answer 14](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/entrevistas/serie-009.md) and [decision 0012, item 7](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/decisoes/0012-serie-10-lancamento-da-v4.md). Its internal content is not published here. This mention is not an independent audit of that project.

## Work in progress and things that do not yet exist

- **Under construction:** the usehbn installer and Rust core, without review by two families or approval of the implementation. [Source: Stable Tree status](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/06-arvores/estavel/ESTADO.md).
- **Under construction:** the v4 guards. They were designed for this repository; another project must adapt and test them. [Source: guards manual](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/guards/README.md).
- **Does not yet exist:** the hbn verification tool, with verifiable authorship, barrier, baton and biometric confirmation. None of its guarantees are in force. [Source: status note](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md).
- **Not yet demonstrated:** a complete test with a real person and the first Wednesday cycle. [Sources: status note](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md) and [r17, §2](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).
- **Destinations without demonstrated operation:** human panel, validated radar, offline mode with local AIs, “sleep” and consolidate, and safe export of lessons. [Source: unified index](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/05-modulos/INDICE-UNICO.md).
- **Not yet published in this record:** Release v4.0.0. The word “usehbn” alone does not install the protocol in an ordinary AI; the definitive short text to paste is still missing. [Sources: installation page](/en/instalar/) and [r17, §§2 and 12](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## What each path can offer

| Path | Helps you do | Limit |
|---|---|---|
| Browser conversation, “consultative mode” | Clarify your intention and prepare the record and reviews | You keep the record and paste the full content into two other AIs; there is no automatic local check. |
| Folder with request, versions and reviews | Leave a trail a person can inspect | Without hbn, the result says “reviewed without the hbn tool”; it has no mechanical seal. |
| v4 guards in a hook and trusted CI | Block defined classes of changes in the repository's ordinary path | They are under construction; the hook must be installed and a person with shell access can bypass it locally. |
| Planned hbn tool | Verify authorship, baton and protected acts within the specification's limits | It is a destination; none of its guarantees are in force today. |

Sources: [r17, §§2, 7b, 9 and 10](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [guards manual](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/guards/README.md) and [status note](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md).

The public report explicitly states that the reviewers' results are **documentary**: historical tests were not rerun, no full interview with a real person was conducted, and time, cost and incidents were not measured. [Read the report's limits](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md).

[Full status list](/en/estado/) · [How it works](/en/como-funciona/) · [Security in steps](/en/seguranca/) · [Try it now](/en/comece/)
