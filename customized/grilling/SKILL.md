---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Standard rounds: answer in the form

Use the harness's native question tool when available. Someone who sees **only the form** must be able to make an informed choice. Put any context shared by the round at the top. For each numbered question, explain what is being decided, what distinguishes the options, and why you recommend one. Present that context once, at the point of choice.

Use the fields the harness actually renders. In OMP `ask`, group each decision in a fieldset with a short legend, explanatory text, and labeled controls. In a picker with fixed fields, use the question body for context and option descriptions for trade-offs. Keep option labels short. If there is no question tool, present the complete round in chat instead.
- **One block per round.** Split it only at the tool's per-call question limit.
- **Fit the input to the question**: single choice, multiple choice, free text, number.
- **Recommended answer**: listed first, labelled `(recommended)`, and preselected wherever the tool allows.
- **Additional notes** closes every block: an optional free-text field, or, in a tool without one, a last question "Anything to add?" with "Nothing to add" recommended, whose write-in carries the note. It takes one slot of the per-call limit.
- Read **Additional notes** as answers: they can override a choice or open new branches when you recompute the frontier.

In chat, end the round with an optional **Additional notes** invitation.

## Opt-in mode: "grill me with consequences"

When the user asks to **grill with consequences**, use chat instead of the question tool, even if the harness offers one. Ask only the highest-priority ready question. For each option, give one concrete downstream effect and its main trade-off in one or two lines. Mark the recommended option and explain why. Invite the user to answer in their own words, then wait before asking the next question.
