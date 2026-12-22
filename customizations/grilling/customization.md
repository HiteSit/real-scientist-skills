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
