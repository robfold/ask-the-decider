---
name: to-questionnaire
description: Turn a decision the user cannot make alone into a short Markdown questionnaire for the one person who holds the missing facts or choices, answerable async or live in a meeting. Use when a client, domain expert, manager, or vendor must answer before the user can decide, and the user wants the questions written down. Korean triggers "질문지 만들어", "이 사람한테 물어볼 거 정리해", "미팅 전에 질문 목록 뽑아", "답 받아야 할 것 문서로". For finding out what the user wants, use intent-interview; to stress-test a plan that is already clear, use grill-plan.
disable-model-invocation: true
---

# To Questionnaire

One other person holds what the user needs to decide. This skill asks the user only about the send, then writes a questionnaire that person can answer without ever seeing the chat.

Questionnaires written without this skill fail in three ways:

- **The user gets quizzed instead.** The agent asks the user about facts only the recipient holds, and the user guesses.
- **Questions need the chat to make sense.** A question that leans on context the recipient never saw comes back as another question.
- **Answers come back as opinions.** "B is better" with no reason cannot move a decision. The reason was what the user needed.

## Steps

### 1. Name the recipient

In one message, ask who receives it: role, what they know that the user does not, and whether they answer async or in a meeting. The recipient is someone **affected** by the decision or someone with **expertise** in it. If you need several recipients, the decision may be too big: say so and suggest splitting it. Read [framing.md](references/framing.md).

### 2. Name the return

In one message, ask what the user must walk away with, by when, and what the answers are for. Write each item as "decide X" or "know Y". Ask what the answers are for even when it seems obvious.

### 3. Find the gap

Look up what you can yourself: the conversation, files, the repository, linked docs. Drop every question the user or you could answer. Write down what is settled, what is still open, and what is outside this decision.

### 4. Draft the questionnaire

Write it with the shape in [template.md](references/template.md), and write each question by [questions.md](references/questions.md). Save it as `questionnaire-<slug>.md` in the current directory and report the path. For a meeting, add the live meeting marks.

### 5. Check it and read it back

Every return item maps to at least one question. Every question stands alone, asks one thing, and says what its answer changes. Read the file once as the recipient would, the way you read an email before you send it. Show it to the user with each context line labelled **settled** (a source confirms it), **assumed** (the user or you believe it; the recipient may correct it), or **open**.

### 6. Close the loop

When answers come back, record them word for word, mark which return items are now settled, and draft a short note telling the recipient what was decided and how their answers counted. Read [after.md](references/after.md). Sending the note is the user's call.

## Rules that hold at every size

- **Ask the user about the send, never the subject.** If the user could answer it, it does not belong in the document.
- **Every question stands alone.** Put the minimum context inside the question itself.
- **One idea per question.** Split any question with "and" or "or" in it.
- **Ask for the reason, not just the pick.** An answer without its reason is an opinion, not advice.
- **Leave room outside the options.** Offer "Other" and "Don't know", and ask whether an option is missing.
- **Advice, not permission.** The user stays the one who decides; the questionnaire never asks for a vote.
- **Keep it short.** Past about twelve questions, cut, or split into a second round.
- **Draft only.** Write the file. Sending is the user's call.

## Sources

[sources.md](references/sources.md) says where each rule came from and what this skill borrows from published work.
