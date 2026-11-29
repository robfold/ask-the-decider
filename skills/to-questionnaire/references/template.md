# Questionnaire Template

Use this shape. Remove sections that would be empty. Keep the context to one paragraph.

```markdown
# <Short title: the decision, not the topic>

**Decision riding on this:** <what the user will decide with these answers>
**From:** <the user> **To:** <the recipient>
**Answers will be used for:** <where they go>
**Reply by:** <date, or "before the meeting on <date>">

## Context

<One paragraph for someone who was not in the user's head: what is being decided, what is already settled, and what is still open. Enough to answer well; not a page.>

## How to answer

<Rough effort, such as "about 15 minutes". Partial answers help. "Don't know" helps too: say so instead of skipping. Flag anything you are unsure about.>

## <Theme>

### 1. <One question, one idea>

_What this changes:_ <one line, only when the question could be misread or get a throwaway answer>

- [ ] **A.** <option> → <what the user does if A>
- [ ] **B.** <option> → <what the user does if B>
- [ ] **Other:**
- [ ] **Don't know**

> Answer:

### 2. <Next question>

> Answer:

## Anything we did not ask?

<Anything you think we should know that these questions missed.>

> Answer:
```

## Writing good questions

| Weak | Better | Why |
|---|---|---|
| "Any thoughts on the launch plan?" | "Can the launch move from March 3 to March 17 without breaking a contract?" | A concrete question gets a concrete answer |
| "What are the traffic and budget expectations?" | Two questions: one for peak traffic, one for monthly budget | One idea per question |
| "Should we use the cache?" | "At launch, how many requests per second should one region handle at peak?" | Ask for the fact you lack; keep the technical choice for yourself |
| "Is the data clean?" | "Do customer IDs in the export ever repeat? If so, roughly how often?" | Names the exact thing to check |

## Live meeting additions

- Put **Must answer today** next to the three blocking questions.
- Put a time box next to each theme, such as "(10 min)".
- Leave the `> Answer:` lines open so notes go straight into the document.
