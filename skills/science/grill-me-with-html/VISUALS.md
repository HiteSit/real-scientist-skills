# Visuals

Apply one test to every question: **would the user decide faster by seeing it than by reading it?** When yes, draw it. Show the thing under decision, the options side by side, and the evidence behind the recommendation. Keep prose tight and let visuals carry.

## Decision to visual

| The decision is about… | Show | Helper (`round_template.py`) |
|---|---|---|
| Alternatives with tradeoffs | one card per option, parallel layout | `compare(card(...), ...)` |
| Quantitative curves, trade-offs, series | crisp inline SVG chart with optional cross-links | `chart_block(bid, title, svg, series_links)` |
| Multi-attribute comparison across options | compact aligned matrix | `matrix_block(bid, title, columns, rows)` |
| Key constraint, finding, or caveat | terse callout | `callout_block(html_body, kind, title, bid)` |
| Before/after state, copy, config, or schema | side-by-side diff | `diff_block(title, before, after, bid)` |
| Sequence: pipeline, workflow, migration | ordered steps, active step highlighted | `flowline(steps, highlight)` |
| Dependencies or branching structure | node-and-arrow SVG (or round `tree_edges`) | inline `<svg class="flow">` / `tree_edges` |
| Screen, report, layout, or slide | low-fidelity mockup per option | `mock(html)` |
| Data, results, or evidence | real plot or compact table | `svg_of(fig)`, `image(...)`, `table(...)` |
| Many candidate items (files, colours, records) | tone-coded tile gallery | `gallery(tiles)` |
| Existing artefact (screenshot, photo, figure) | the artefact itself | `image(path, caption)` |
| Domain object (molecule, circuit, map, sequence) | library-rendered SVG inside `card` / `gallery` | library SVG string |
| Explorable parameter, filter, or what-if | live offline canvas/SVG/slider script | `<script>` inside `body_html` |

## Minimalism & v2 schema

Keep every round scannable and light:

- **Short text:** crisp titles, at most a 1-line `context`, terse option `desc` tradeoffs.
- **SVG-first:** prefer inline SVG (`svg_of(fig)`, `chart_block`, library SVGs) over large base64 PNGs so the single HTML file stays fast and compact. Use `image()` for real rasters that cannot be vectorized.
- **Chart cross-links:** `series_links={sid: {'q': 'Q3', 'option': 'Strict'}}`, where `sid` matches `data-series="sid"` (or an `id`) in the SVG and `option` is the option's `label`.
- **One visual beats three:** skip decorative visuals. Put evidence in round `blocks[]` and pair it with `evidence=[bid]`; put decision-local visuals in `body_html`. Two questions may cite the same block.
- **Pair every visual:** a question that cites nothing shows the blocks no question cites (and a visual `intro_html`), so leave a block uncited only when it serves the whole round.
- **Question `type`:** pass `qtype` to `question(...)` as `'single'` (default), `'multi'`, `'text'`, `'number'`, or `'scale'` (with `scale={'min', 'max', 'min_label', 'max_label'}` and optional `placeholder`). `text`, `number`, and `scale` still need the positional `options`: pass `[]`. Give options a short `title` alongside `label`, `desc`, and `recommended=True`.
- **Dependency tree:** pass top-level `tree_edges=[{'from', 'to', 'when?'}]` in `round.json` only when rounds branch; the top-bar `Tree` button appears automatically when edges exist.

## Adaptive layout & dual theme

- **Adaptive layout:** at `>=960px` a round with `blocks[]` or a visual `body_html` / `intro_html` (`<svg>`, `<figure>`, `<table>`, `<img>`, `<canvas>`, `<video>`, `<iframe>`, `.compare`, `.card`, `.flowline`, `.gallery`, `.mock`, `.callout`) renders **Split**: the stage on the left shows only the active question's evidence, the rail on the right holds the questions. Below `960px` each visual sits inside its question in one centered column. Text-only rounds stay single-column at every width.
- **Checking a render:** a wide screenshot shows only the active question's evidence, however tall it is. To see every visual of the round, capture below the stage width (`--window-size=900,4000`), or press `All evidence` in a live browser. Capture at `1440,900` for the stage itself.
- **Dual light/dark theme:** use CSS custom properties (`--ink`, `--ink-2`, `--ink-3`, `--line`, `--line-2`, `--surface`) or `currentColor` in hand-drawn SVGs so diagrams read cleanly in both themes.
- **State hues only:** reserve `good` (green) and `bad` (red) for observed outcomes. `hl` marks the recommended option in strong ink. The blue accent belongs to the page: it marks what is selected, active, or focused (and a callout's rule), so never draw with it.
- **Sizes:** readers can pick one of five sizes. Size authored HTML with the page's classes or `var(--t-h3)`, `var(--t-body)`, `var(--t-meta)`, `var(--sp-1)` to `var(--sp-6)` rather than fixed pixels.
- **Tooltips:** linked series and matrix columns show their option's `desc`. Add `data-tip="…"` to any other mark that needs a short explanation.

## Static vs live visuals

- **Static (default):** render deterministically inside `round-NN.py` (declare extra libraries in the script's `dependencies` header). `image(path)` inlines SVGs and base64-encodes rasters; click any embedded figure to zoom.
- **Live (when exploring):** inline `<script>` inside `body_html` or `intro_html` runs once on load in document order. Plain JS stays offline; any external CDN script requires network access, so note that in the question text.

## Page vocabulary

Classes available inside `body_html` / `intro_html`: `.compare`, `.card` (`.good`, `.bad`, `.hl`), `.card-head`, `.badge`, `.flowline`, `.step`, `.arrow`, `.gallery`, `.tile`, `.mock`, `figure.fig` + `figcaption`, `table.data` (`td.num`), `svg.flow` (`rect.done`, `rect.next`), `.small`, `.muted`.
