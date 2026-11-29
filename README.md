# Decision Questionnaire

Turn a decision you cannot make alone into a short questionnaire for the one person who can answer it.

Decision Questionnaire is an agent skill, `to-questionnaire`, for Claude Code, Codex, and other coding agents. The agent does not quiz you about a subject you do not know. It asks you only about the send: who gets the questionnaire, what you need back, and by when. Then it writes questions aimed at the gap between what you know and what the recipient knows.

English | [한국어](README.ko.md)

## What it prevents

- An agent interviewing you about facts only someone else holds.
- Compound questions that get half an answer.
- A questionnaire full of things you could have looked up yourself.
- Questions that make no sense outside your chat.
- A long list where the blocking question sits at the bottom.

## What you get

| Feature | Advantage | Benefit |
|---|---|---|
| Send-only interview | Asks you who it is for, what you need back, and the deadline | You answer only what you actually know |
| Gap filter | Drops every question you or the agent could answer | The recipient's time goes to what only they know |
| Stand-alone questions with options | Each option says what you will do if it is chosen | Answers turn straight into decisions |
| Async and live modes | Marks must-answer questions and time boxes for meetings | One document works by mail or around a table |

## Workflow

The skill follows **Recipient → Return → Gap → Draft → Check**:

1. Ask who receives it and what they know.
2. Ask what you must walk away with, and by when.
3. Look up everything that can be looked up, and keep only the gap.
4. Write `questionnaire-<slug>.md` in the current directory.
5. Check that every item you need back has a question, and that every question stands alone.

## Install

```sh
npx skills add robfold/decision-questionnaire
```

Or clone the repository and copy `skills/to-questionnaire` into your user skills directory:

```sh
git clone https://github.com/robfold/decision-questionnaire.git
cd decision-questionnaire
mkdir -p ~/.agents/skills
cp -R skills/to-questionnaire ~/.agents/skills/
```

## Use

You call this skill yourself. The agent does not start it on its own.

```text
$to-questionnaire I need to decide the launch region, but only our client's operations lead knows the traffic and contract limits. Make a questionnaire I can send them.
```

## Boundaries

- No sending. It writes a file; you decide who gets it and how.
- No interview about the subject itself. For that, use an intent interview.
- No invented context, deadlines, or recipient knowledge.
- No survey tooling, forms, or analytics.

## Sources

- Matt Pocock, [`to-questionnaire`](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire) in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT): the idea to interview the send rather than the subject, and the discovery-questionnaire shape. Redesigned here; the text is new.

## License

MIT. Copyright (c) 2026 Matt Pocock, Copyright (c) 2026 Rob.
