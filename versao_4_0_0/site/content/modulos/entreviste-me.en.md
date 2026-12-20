+++
title = "Interview me"
template = "page.html"
weight = 11
[extra]
state = "READY"
rail_done = "Portuguese text approved by the author. Automation is in development."
rail_now = "Use the interview to validate the principles and modules."
rail_next = "Check how decisions are recorded and interviews resumed."
+++

**Clarity is the programming language of the modern world.**

You describe what you want to accomplish. The AI helps you identify what you still need to decide, compares possible approaches and uses each answer to shape the next question.

## How to start in the chat

When the AI has access to the protocol, type **usehbn**. If you already know where to begin, include the topic and the module in the same message.

> Use the usehbn protocol to help me develop my website. I know what it needs to do, but I’m not familiar with security, cryptography or databases.

The AI starts with what you’ve already explained. It organizes the conversation into **series of up to 50 questions**, each focused on a topic that calls for a specific decision. Before asking a question, it explains how your answer will affect the solution.

**An exhaustive interview clarifies everything that matters to a decision so you can put your plans into practice or the AI can start building safely and without errors.** If two questions are enough, the series ends after two.

## One question, five options

You get one question at a time, with five clickable options in the chat.

- **Option A** is the best feasible technical solution in the AI’s assessment. The AI explains why it recommends it.
- **Options B, C and D** offer three other viable approaches. Each gives you a different perspective. The AI explains the benefits and limitations of each so you can make an informed decision.
- **Option E** lets you introduce a new idea, combine solutions or reframe the question. Your own words become part of the answer.

You can choose an option, ask for an explanation, change your mind or stop the interview. With your permission, the AI can start building with the information you’ve already provided and leave open questions for later rounds. You can also explore those questions further before work begins.

**Your intent is what matters most.** The AI focuses on understanding what you want to achieve, recommending the best feasible solution and offering alternatives for you to consider.

If the AI notices that you’re unfamiliar with a topic, it offers **“Explain this topic in more detail.”** Choosing this opens a new set of questions to clarify the options. Your original decision stays open.

## I want to build a website

*Luis Mauricio Junqueira Zanin, author of useHBN, in remarks edited and translated for this introduction.*

> Imagine someone who wants to build a website. As the conversation turns to security, cryptography and databases, the AI realizes these topics are unfamiliar to them. That’s when the interview goes deeper. The AI asks follow-up questions, clears up doubts and helps the person weigh the factors that affect which solution best meets their needs.
>
> In software development, for example, what should the person know about quantum cryptography? Which database best suits the project? Would a *serverless* architecture make sense?

The AI also tries to **anticipate future problems so you can make informed, safe decisions today**. Imagine a client ends a contract tomorrow. What should happen to their employees’ access to documents on your website?

## “Tell me more about these options”

### An example involving security and cryptography

**“If I revoke access now, will a link I sent this morning still work?”**

Imagine you sent a link at 9 a.m. that’s valid for 24 hours. At 11 a.m., the recipient loses permission to view the document. If the site checks only the link’s expiration time, that person still has **22 hours of access**. If access must end immediately, the system needs to check current permissions every time someone requests the document. Revoking access to the site won’t erase copies already downloaded.

Cryptography addresses a different part of the problem. **TLS 1.3** protects communication between the browser and the website. The site decides whether the person can still open the contract.

**“What about quantum cryptography?”** Quantum key distribution requires specialized equipment. Post-quantum cryptography can run on conventional computers. One example is **ML-KEM**, which NIST standardized for establishing a shared secret. If the contracts must remain confidential for ten years, ask the provider what protections it offers today and how it plans to update them over that period.

## How useHBN guides the interview

To be completed

## What works today

To be completed
