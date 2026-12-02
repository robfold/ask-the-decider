# ask-the-decider

English · [한국어](README.ko.md)

Formerly `decision-questionnaire`.

Turn a decision you cannot make alone into a short questionnaire for the one person who can answer it. The `ask-the-decider` skill asks you only about the send: who gets it, what you need back, by when, and what the answers are for. Then it writes questions that person can answer without ever seeing your chat.

- **You are not quizzed.** The agent does not ask you about facts only the recipient holds. It asks about the send, and looks up everything else itself.
- **Every question stands alone.** The context a question needs goes inside it, so the answer is not another question.
- **Reasons, not just picks.** Each choice leaves a "Why:" line. A pick without a reason is an opinion; the reason is the advice you needed.
- **Room outside the options.** "Other", "Don't know", and "Is there an option we have not listed?" are always there.
- **You still decide.** The questionnaire asks for advice, never for a vote or permission.
- **The loop gets closed.** When answers come back, the agent records them and drafts a note telling the recipient what was decided.

## Shape

```
Recipient → Return → Gap → Draft → Check and read back → Close the loop
```

| Reference | Settles |
|---|---|
| [framing.md](skills/ask-the-decider/references/framing.md) | Who receives it, what comes back and what it is for, the settled, open, and outside frame, the time frame |
| [questions.md](skills/ask-the-decider/references/questions.md) | The question rules, weak and better questions, live meeting mode |
| [template.md](skills/ask-the-decider/references/template.md) | The questionnaire file itself |
| [after.md](skills/ask-the-decider/references/after.md) | Recording the answers, deciding, and the note back to the recipient |

The Korean text of the skill is in [SKILL.ko.md](skills/ask-the-decider/SKILL.ko.md). The agent reads [SKILL.md](skills/ask-the-decider/SKILL.md).

## Install

Claude Code:

```
/plugin marketplace add robfold/ask-the-decider
/plugin install ask-the-decider@ask-the-decider
```

Other agents, with the [skills CLI](https://skills.sh):

```
npx skills add robfold/ask-the-decider
```

Or copy [`skills/ask-the-decider/`](skills/ask-the-decider/) into your agent's skills folder (for Claude Code, `~/.claude/skills/`).

## Use

You call this skill yourself. The agent does not start it on its own.

```text
$ask-the-decider I need to decide the launch region, but only our client's operations lead knows the traffic and contract limits. Make a questionnaire I can send them.
```

The skill:

1. Asks who receives it, what you need back, by when, and what for.
2. Looks up what it can and keeps only the gap.
3. Writes `questionnaire-<slug>.md` in the current directory.
4. Reads it as the recipient would and shows it to you, with each context line labelled settled, assumed, or open.
5. When the answers arrive, records them and drafts the note back. It never sends anything.

## Testing

```sh
python3 -m unittest discover -s tests
```

## Sources

The rules come from asking one owner for decisions during a batch of skill work, checked against one book:

- Andrew Harmel-Law, *Facilitating Software Architecture*, Chapter 4 "The Architecture Advice Process" and Chapter 12 "The Art of Deciding"

The idea to interview the send rather than the subject started from Matt Pocock's `to-questionnaire` skill in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT). The wording is new. [sources.md](skills/ask-the-decider/references/sources.md) lists the sections read, which rules came from something that happened, and which were set in advance.

## License

[MIT](LICENSE)
