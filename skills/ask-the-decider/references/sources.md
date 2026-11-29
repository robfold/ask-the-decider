# Sources

## Practice

The rules were set while an agent worked for one owner on a batch of skill repositories and asked that owner for decisions along the way.

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| Ask what the answers are for | The owner pasted only a GitHub profile link. The agent installed nine skills; the owner had meant to rebuild them as their own versions. Asking what the result was for would have caught it. |
| Every question stands alone | A question asked "Open the PR and merge?" without saying what had been installed where. The owner answered with another question: "Installed where?" |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| Ask the user about the send, never the subject | The user does not hold the subject's answers; asking makes the user guess. |
| One idea per question | A compound question gets half an answer, and nobody can tell which half. |
| Keep it short | Async gives one pass. A long list gets partial answers at the bottom. |
| Draft only | Sending a document to another person is an outward-facing act; the user decides it. |

## Reading

These sections were read on O'Reilly Learning for this skill. The book is about architecture decisions in software organizations. Applying it to a questionnaire that an agent writes for one recipient is this skill's own reading; the author does not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Andrew Harmel-Law, *Facilitating Software Architecture* (O'Reilly, 2024) | Chapter 4, "The Architecture Advice Process": The Architecture Advice Process: One Rule, Two Advice-Offering Groups, and One Contract; The Architecture Advice Process Is Fast; Advice Is Suggested Direction Plus Reasoning; Advice Powers Up Option Makers and Decision Takers; Offering Advice Does Not Make You Accountable—Taking Decisions Does. | Advice is sought from those meaningfully affected and those with expertise, so the recipient is one of those two (step 1, [framing.md](framing.md)). Advice is sought, not permission, and the one who takes the decision stays accountable and may set advice aside (rule "Advice, not permission"; [after.md](after.md)). Advice is a direction plus its reasoning, and an opinion is a direction without the "why", so every choice leaves a "Why:" line ([questions.md](questions.md), [template.md](template.md)). Sharing the decision means getting back to those who advised (step 6, after.md). |
| Andrew Harmel-Law, *Facilitating Software Architecture* (O'Reilly, 2024) | Chapter 12, "The Art of Deciding": Framing the Context; Excluding Is as Important as Including; Framing time; Questions That Improve Judgment Around Framing; Involve the Right Stakeholders; Don't Let the Frame Limit Your Creativity; Sharpen Context and Options with Advice; Taking the Decision. | The context frames what is in and what is out, plus the time frame ([framing.md](framing.md), the Context block in [template.md](template.md)). Joseph L. Badaracco's questions as the chapter presents them, "What are the net, net consequences of all my options?" and "What can we live with?", become consequence questions ([questions.md](questions.md)). An unnecessarily long stakeholder list signals a decision that is too big (step 1, framing.md). "Am I considering only the seemingly obvious options?" becomes "Is there an option we have not listed?" (questions.md, template.md). Reality-testing assumptions, including assuming an affected party would be against something before asking them, becomes "Do not pre-cut the options" (questions.md). Reading the decision over "before you hit send" becomes the read-through in step 5. |

## Upstream

Matt Pocock, [`to-questionnaire`](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire) in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT, `bbadaa6`). Kept: interviewing the user about the send rather than the subject, and the shape of a questionnaire with context and open answer lines. Changed: the recipient rule (affected or expert), the question about what the answers are for, the "Why:" line, the missing-option question, the settled, open, and outside frame, the read-back labels, and closing the loop after the answers. The text is new.

## Related skills

- [intent-interview](https://github.com/robfold/intent-interview): finds out what the user wants, when the user is the one who knows.
- [one-word-one-thing](https://github.com/robfold/one-word-one-thing): `poke-holes` stress-tests a plan that is already clear.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): records the decision once the answers are in.
