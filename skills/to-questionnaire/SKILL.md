---
name: to-questionnaire
description: Use when the user faces a decision they cannot make alone because one other person holds the missing facts or choices (a client, a domain expert, a manager, a vendor), and needs a Markdown questionnaire that person can fill in async or answer live in a meeting. Korean triggers "질문지 만들어", "이 사람한테 물어볼 거 정리해", "미팅 전에 질문 목록 뽑아", "답 받아야 할 것 문서로". Not for interviewing the user about their own intent.
disable-model-invocation: true
---

# To Questionnaire

## Core principle

The user does not know the answer. One other person does. Do not quiz the user about the subject. Ask the user only about the send: who gets it, what must come back, and by when. Then write questions that pull the missing knowledge out of the recipient.

## Workflow

Follow **Recipient → Return → Gap → Draft → Check**:

1. **Recipient:** In one message, ask who receives it: role, expertise, relationship to the user, and whether they answer async or in a live meeting. Done when you know what they know that the user does not.
2. **Return:** In one message, ask what the user must walk away with and the deadline. Done when you have a concrete list. Phrase each item as "decide X" or "know Y".
3. **Gap:** Look up what you can yourself: the conversation, files, the repository, linked docs. Drop every question the user or you could answer. Only the gap goes in the document.
4. **Draft:** Write the questionnaire with the structure in [references/template.md](references/template.md). Save it as `questionnaire-<slug>.md` in the current directory and report the path.
5. **Check:** Every return item maps to at least one question. Every question stands alone, asks one thing, and says what its answer changes.

## Question rules

- **One idea per question.** Split any question with "and" or "or" in it.
- **Most important first.** Async may give you one pass. Put the questions that block the decision at the top.
- **Stand alone.** The recipient must answer without reading the chat. Put the minimum context inside the question.
- **Offer options when the answer space is known.** Give 2 to 4 options. Under each, write what the user will do if it is chosen. Always leave "Other" and "Don't know".
- **Say what the answer changes** in one line, when a question could get a throwaway answer.
- **Ask for facts and decisions, not opinions,** unless a review of the plan is what the user needs.
- **Use the recipient's words.** Remove internal jargon, or explain it in one clause.
- **Group under headings by theme** only when there are more than five questions.

## Live meeting mode

When the questionnaire is for a meeting, mark the three questions that must be answered before the meeting ends. Put a rough time next to each theme. Leave space to write answers during the meeting.

## Guardrails

- Do not interview the user about the subject. If they could answer it, it does not belong in the document.
- Do not invent context, deadlines, or what the recipient knows. Ask.
- Do not send the questionnaire. Write the file. Sending is the user's call.
- Keep it short. Past about twelve questions, cut, or split into a second round.
- "Don't know" and partial answers are useful. Tell the recipient so.
