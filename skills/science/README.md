# Science

A flow for scientific work where the next step depends on what you learn. Frame a question, consult the shared library, develop a figure or document, or agree a probe and inspect its evidence. The notebook keeps track of a saved study; approved promotion cycles organize and preserve probe work for reuse.

This is a draft and can change without warning. For the short version and the reasoning behind it, see the [main README](../../README.md).

## Skills

- **[maintain-science](./maintain-science/SKILL.md)**: Set up or refresh a repo, migrate older record formats with approval, review a study, or curate the workflow across studies and probes without moving files.
- **[experiment](./experiment/SKILL.md)**: Frame or load a study, run and organize agreed probes, checkpoint findings, and compare them when you're ready to decide. You start it.
- **[grill-me-with-html](./grill-me-with-html/SKILL.md)**: Start a visual interview in one HTML document. Compare options with figures, tables or diagrams, then return your answers to the agent.
- **[curate-probe-tree](./curate-probe-tree/SKILL.md)**: Name a probe directory and what you want to inspect or use next. It arranges the files around that purpose, checks live references and records moves for recovery.
- **[promote](./promote/SKILL.md)**: Roll over probe batches, preserve evidence and technically promote supported work after tree approval, checking consumers and rebuilding one connected scientific map. You start it.
- **[scientific-map](./scientific-map/SKILL.md)**: Build or refresh one offline project HTML map with a tab per study. You can run it at any stage; promotion also calls it.
- **[desk-research](./desk-research/SKILL.md)**: Answer a question by reading papers and documentation through parallel subagents, using your agent's literature tools, and keep the answer in the shared library with the raw search results behind it. The agent can start it.
- **[lab-notebook](./lab-notebook/SKILL.md)**: The layout and formats: the `.science/` tree, the notebook, probe folders and their states, commits and tags, result briefs, plots and the dashboard. The agent can start it.

## How the flow works

- **Choose probes when needed.** A study opens with a question. If you already know the first probe you want, it can start immediately; later possibilities stay ideas until chosen.
- **Start from the standard answer.** An LLM answers from the peak of a Gaussian: it gives the answer most represented in its weights, the one it met most often in training. Before running, the agent says that standard answer out loud and what it rests on: evidence, a source, or only what it learned; "unknown" is fine. The probe then shows where reality sits: at the peak, where the standard answer holds, or out in the tail, where the surprises and the real findings are. The result says how far from the standard answer it landed and what that changes.
- **Start from a direction.** Evidence and decisions can change it. The notebook records what prompted each change.
- **Scratch is free, shared homes are agreed.** Promotion extends the existing project layout. Organization does not require parameterizing or refactoring a validated method.
- **Show results.** Each probe ends with a short brief and plots, and one dashboard shows the whole study.
- **Keep dead ends and mistakes.** A dead end stays in the record, so nobody repeats it without reason. A probe that was run wrong is fixed in place, the fix is logged in its README, and the mistake becomes a lesson the agent checks before every later probe.
- **You decide when to interpret.** The agent records observations now. You can discuss one immediately or compare several later. Asking for a comparison does not choose a winner. A probe is dropped only when you say so.
- **One study per session, many studies at once.** `/experiment <study>` loads an existing study or frames a new one in chat. Several studies can run side by side. For work that belongs to another study, the agent follows your choice of home.
- **One data authority.** User inputs and approved general source/prepared/reference datasets live in shared data with provenance/checksums. Other fetched data stays probe-local until approved promotion; workflow databases and run outputs stay with the workflow.
- **Keep history scoped.** Studies share the current checkout by default. Authorized checkpoints include exact study and approved shared/main-tree paths, not other sessions' work or heavy files. Probe and cycle tags keep earlier versions reachable.
- **Use two voices.** The whole notebook, maps and dashboards default to concise operational English; `STUDY.md` keeps natural, direct narrative and its frozen starting record. [Presentation voices](./lab-notebook/SKILL.md#presentation-voices) defines the style target, preservation rules and project overrides.

## The flow, step by step

```
/maintain-science        configure or refresh a repo; later, review a study, migrate records or curate the workflow
      │
      ▼
/experiment <study>      focus on the study; for a new name, frame the question and open it when asked
      │
      │  then, as you lead:
      │    start a probe   choose it with you, state the expectation, run it in probes/NN-<slug>/
      │    show a result   plots, brief, dashboard; checkpoint without waiting for a decision
      │    keep working    an open probe takes as many sessions as it needs
      │    fix a probe     run wrong: fixed in place, with a lesson
      │    compare         discuss one or several results; record decisions when you make them
      │    curate a tree   arrange one probe's files for a use you specify; verify moves and path repairs
      │
      │  probes: open while agreed work remains; evidence when finished; dropped on your word
      │
      ▼
/promote 01 02 04        inspect, group steps, approve tree, organize/reuse/preserve, verify, map
      │
      ├──► /experiment <study>   continue open work, choose from ideas, keep global probe numbering; repeat cycles
      └──► stable reusable steps → /to-spec → /to-tickets → /implement-spec
```

### Set up the repo

Ask `/maintain-science` to set up the repo. It inspects what exists, proposes the missing pieces and confirms the changes before writing. In a new folder that can include `git init`; nothing is pushed unless you authorize it. It records the field and the setup every probe will use:

- **Environment:** you choose conda, pixi or uv. It recommends the one your repo already uses, or pixi for conda-forge and bioconda tools and uv for pure Python, creates the environment file if there isn't one, and records the command that runs things in it.
- **Compute:** local, a cluster scheduler, or both.
- **Data:** user inputs and explicitly approved general source/prepared/reference datasets, at `data/` or `.science/data/`. Each has provenance, licence, checksums and one authoritative home. Large/private data can remain external with a locator. Normal fetched probe data stays local until approved promotion; workflow-specific databases and run outputs remain with their workflow.
- **Heavy outputs:** the size above which files aren't committed.
- **Plots and the dashboard:** how they're built.
- **Promotion:** repeated physical batch rollovers and separately agreed technical reuse, with scoped authorized checkpoints or an approved PR/worktree flow.

All of this goes into `.science/SETUP.md`. The initial branch is recorded as the **home branch**; studies may later run elsewhere. Setup starts the library and data index and adds the science conventions to `AGENTS.md`. If the repo also configures an engineering issue tracker (such as `.scratch/`), setup records a scope boundary keeping `.scratch/` for main-codebase engineering work while routing `.science/` probe plans to `probes/NN-<slug>/README.md` and probe tickets to `WORK.kanban.md`. Ask for a refresh when the stack changes. Existing indexes, library history, project settings, home branch and unrelated instructions are preserved.

### Open or load a study

`/experiment <study>` means: **this conversation is about this study.** It reads the study's notebook and tells you where things stand: the question and current direction, the probes still open and what they wait for, the latest evidence, and the ideas for what could come next. Loading changes nothing. From there it follows you: explain what was done, keep working on an open probe, start a new probe, fix one, or just talk. Without a study name, it lists your studies and asks.

With a new name, the agent helps frame the question: what you think is happening, which system and constraints matter, and what an answer would look like. The working title and premises can stay in chat. “Recheck yesterday's totals; don't save anything” gets an answer without changes to the notebook, glossary or library.

Ask to open the study, or accept its framing for saving, and the agent writes `STUDY.md` and `NOTEBOOK.md`, with the usual authorized opening checkpoint. A first probe is optional: if agreed for now, it starts straight away. Otherwise the study can stand on its framing alone. The probe folder appears when a probe starts; the dashboard is built for recorded results or when requested.

An overview you want to keep goes in the shared library. “Make v3 of this figure” uses the figure's approved home and version convention; the notebook can link that version when useful. Neither needs a probe number. A written comparison can also be the first probe if that is the investigation you agree to run.

The session then stays with that study. If an ask belongs to another study, the agent suggests its home and gives you the command for a new session (`/experiment <other-study>`).

Independent sessions can grill different questions or design building blocks from the same probe. An approved handoff publishes one `Todo` card on the study's [workboard](lab-notebook/WORKBOARD.md), marked `ready` for standalone execution or `composable` to combine with sibling handoffs later. Multi-slice probes can also break work into `NN.TT` vertical-slice ticket cards on `WORK.kanban.md` (with `What to build`, `Blocked by` and acceptance criteria in `steps:`, scoped to the probe's `NN.*` frontier), distilling settled decisions into tracked `probes/NN-<slug>/README.md` before closing or pruning finished child cards. Say “continue this probe” to claim or resume work, or ask a fresh session to combine several handoffs into one probe. Each owner updates its card while working; peers read the board at checkpoints. The notebook keeps the evidence. A session can delegate its own probe without becoming a dispatcher for other sessions.

### Compare options in a browser

Run `/grill-me-with-html` explicitly when seeing the evidence would help you decide. It uses the installed `grilling` skill for the interview, `uv` with Python 3.10 or later to build the document, and a browser to answer. You don't need a study or a probe. Use a standalone HTML file or keep it in `.scratch/<effort>/grilling/` alongside tracked work.

Each round opens in a new tab in the same document. Paste the **Copy** output back into the conversation or return the **JSON** download. The agent records your answers and locks that round. Later corrections appear as dated amendments.

### Probes

A probe is the smallest agreed investigation that reduces a relevant uncertainty. Each one goes like this:

1. **Choose it with you.** From your ask, from what the last result suggested, or from the ideas list. Before it runs, the agent tells you the standard answer it starts from (the one most represented in its weights, the peak of the Gaussian) and what that rests on: previous evidence, a library source, or only what it learned. "Unknown" is fine. An explicit hypothesis test or method validation also records its test criterion.
2. **Run it** at its notebook-linked location: a new question starts in `.science/<study>/probes/NN-<slug>/`; unfinished work rolled into a cycle continues there under the same ID. The experiment handles ordinary naming, safe moves, live link repairs and documentation needed to rerun or inspect the work. Captured receipts stay unchanged. A crash is fixed at that record; long jobs resume through `/experiment <study>`.
3. **Show the result.** Figures, a short brief and the study dashboard ([`lab-notebook/RESULTS.md`](./lab-notebook/RESULTS.md) sets how). The brief explains the update: starting expectation → what was observed → what changed or stayed the same, and what is still uncertain. The outcome is `completed` when a valid run answered the probe's question, even negatively or surprisingly, or `inconclusive` when the evidence can't settle it.
4. **Discuss it when useful.** Ask a question in your own words, even across probes: “How do these two compare?” gets a comparison, not a selection. “Use the second for the next run” is a decision, not a request for confirmation. The agent adds dated, attributed readings to the affected records without replacing earlier interpretations, evidence or expectations. If direction changed, it cites the relevant probes in the drift log.

A probe stays **open** while work remains, even if some components are promoted. Before the next probe starts, completed recorded work normally becomes **evidence**; unfinished work stays open. **Dropped** requires your words. **Promoted** applies only to an agreed whole-probe transfer. These states and scientific outcomes are distinct from organization dispositions: promote, retain, retire or defer. Archiving does not mean scientifically invalid; a valid negative result may support limited reuse.

Use `/curate-probe-tree` when a particular probe directory's layout should serve a purpose you specify, such as putting alternatives side by side for review. If the purpose is missing, the agent asks before moving anything. Once clear, it inventories the scope, checks consumers, saves the recovery tree and applies safe moves and necessary live path repairs without separate approvals for paths and diffs. Blocked or unowned files stay put. This does not rename the numbered record, change the result or promote anything.

### The notebook: a map of the probes

The notebook stays current as you work. At each meaningful milestone, the agent updates the probe README and notebook, then makes a scoped local commit when authorized. Before pausing or switching probes, it checkpoints any remaining verified work and tells you what is still pending.

It is a **map** from the question to the probes. The probes are grouped under **threads**, the parts of the question they actually worked on. A probe that goes somewhere new opens a new thread, so even a large drift from the starting question shows up as a path on the map. Each thread has a few sentences of prose, and each probe has a block:

```
- NN comparison · open · rev 0
  - asked:    compare two agreed alternatives
  - expected: unknown
  - found:    first comparison recorded; control pending
  - means:    unresolved
  <prose: interpretation, current homes, partial promotion and remaining work>
```

**asked** is your original intent, never rewritten. Changes are recorded against it. Below the map, a **log** keeps one short line per operation; full paths and execution receipts stay in the probe record.

The probe's README holds the full record in the same order: **Thread**, **Asked**, **Plan** (builds on, expectation, test criterion), **Method**, **Result**, **Reading**, **Revisions**. `STUDY.md` stays the frozen starting point; when part of the framing turns out wrong, the correction goes in the notebook's current direction and drift log.

### Fix a probe

Sometimes a recorded probe turns out to have been run wrong: a bug, a wrong input or parameter, a mistake in the analysis or the plots. You might catch it, or the agent might. Tell `/experiment` which probe, and it fixes the probe in place instead of starting a new one:

1. It identifies what went wrong and resolves any uncertainty about the fix. A new question, changed test criterion or deliberate change of method is a new probe; updating an interpretation is ordinary learning.
2. It fixes and reruns at the notebook-linked physical record, even inside an earlier cycle, preserving original expectations, criteria, frozen statements and captured receipts while adding corrected current results.
3. If the outcome or reading changed, it presents the corrected finding and keeps the earlier record.
4. It records the fix. The probe's README gets a **Revisions** entry: what was wrong, who caught it, what changed, and the outcome before and after. The probe's **Rev** goes up by one. The mistake becomes a rule under **Lessons**, which the agent reads before every later probe; a lesson that holds for the whole repo can also go into `.science/SETUP.md`, with your ok.
5. For every probe built on the old result, it asks you whether to rerun it or keep it.
6. It commits `<study>: fix NN: <slug>: <what was wrong> (<old outcome> → <new outcome>)` and tags it `<study>/NN-r1` (then `r2`, and so on). The wrong version stays reachable under its old tag.

### Desk research and the library

Some questions need reading, not running: papers, software and tool documentation, reviews, database documentation. `desk-research` keeps an overview, bibliography or other answer you want saved in `.science/library/`. This shared library belongs to no study: once a question is answered, every study can reuse the page. It's a simple take on Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): an index the agent reads first, an append-only log, and markdown pages kept current with the raw search outputs saved beside them.

Desk research only reads. When an answer points to data a probe will load (a database export, a published dataset, a model checkpoint), the page names it with its source, release and licence, and the probe that needs it downloads it. Where each kind of data lives:

| Data | Where it lives |
|---|---|
| User inputs and approved general source/prepared/reference datasets | Shared data, with provenance/checksums and one authority |
| Normal fetched probe data | Probe-local with fetch instructions/source until approved promotion |
| Workflow databases and run outputs | With their workflow, including after promotion |

```
.science/library/
  index.md                  one line per page, grouped by topic
  log.md                    every search and page change, in order
  <slug>.md                 one page per question or topic: the answer, each claim cited
  searches/<date>-<slug>/   one per search: the exact query, the tool's raw output, references.bib
```

1. **Look up.** The agent reads `index.md` first. If a page already answers the question, it uses that page, and nothing is searched twice.
2. **Research.** Otherwise one background subagent per question searches, using the tools your agent has (Scite, Semantic Scholar, OpenAlex and similar) before falling back to web search. Every search is saved as the tool returned it, with the query that produced it.
3. **Write the page.** The main agent alone writes the page, the index line and the log entries, so parallel studies never collide on the library, and commits it as `library: <slug>`.

Studies link to library pages instead of copying them: **Background** records sources used at opening, a probe can cite them under **Builds on**, and the notebook's **Library** lists what the study uses. Without a saved study, you get the page link.

### Promote

`/promote 01 02 04` starts a repeatable **promotion cycle**, not a one-way handoff:

1. Inspect the actual study, root, data, Git inventory/hooks and live consumers. Classify scoped components as **promote**, **retain**, **retire** or **defer**. Dropped stays dropped; readiness is specific to intended reuse.
2. Grill the grouping into **steps** first, then ask a few remaining decision questions per round: purpose, preservation, limits, current consumers and checks. Organization can proceed without speculative method generalization.
3. Approve one exact tree before moving anything. Keep actual useful code homes; no compulsory `protocol/` folder or code-porting step. `_promotion_<title>_<date>/` holds the approved-tree/disposition/verification README and `manifest.json` with stable IDs, old-to-new paths and digests (large inventories may be compressed). Physically move numbered folders directly into its `promoted/`, `retained/`, `discarded/`, `active/` homes, alongside relative links to workflows/data/archives as needed. No extra `records/` or cycle `probes/` layer; no symlink-only rollover.
4. Preserve one physical payload home, original records, frozen statements and captured receipts. Update necessary live consumers and current notebook hrefs/manifests; verify hashes, physical disposition, links and affected reuse. Shared study assets do not join the batch automatically. Empty study-level `probes/` after rollover (`.gitkeep` allowed), with no copies/compatibility aliases. Existing-cycle moves need explicit approval; regression checks follow the actual change, not automatic scientific reruns.
5. Update notebook state and current locations, then append the `STUDY.md` cycle entry without changing its frozen framing. Unfinished probes continue at their cycle `active/` locations under the same IDs. Only new questions enter the empty batch.
6. Invoke `scientific-map` to refresh all in-scope tabs and select the current study. Record the checks before the Git checkpoint. Independent steps commit separately; an agreed coupled relocation can be one commit. Authorized tags use `<study>/promotions/<title>-<date>` and preserve earlier states.

Return to `/experiment <study>` with the same numbered probe records and any open work. Repeat cycles as evidence grows.

### View the scientific map

Run `/scientific-map [study]` without moving or promoting anything. It reads the current records and rebuilds the shared `scientific-map.html`. The optional study name selects the first tab. Each tab shows one connected flow with evidence, open work, dead ends and proposals. Open a card to see its sources and any recorded substeps. The skill ships the offline viewer template; the build uses the project's existing tools.

### Alternative approaches

Alternatives to the **same question** stay in notebook **Ideas**, visibly unexecuted. When you choose one, it becomes an ordinary next globally numbered probe. Its **Builds on** links express dependencies; the next promotion cycle organizes its findings. There are no separate approach directories, records or lifecycle. [`lab-notebook` **Ideas**](./lab-notebook/SKILL.md#notebookmd) defines this rule. A different question still follows off-axis triage into reading or another study.

### Maintain a study or its records

Tell `/maintain-science` what you want, without selecting a mode or running a fixed sequence:

- **“Initialize the workboard for this study.”** Seed it from recorded probe IDs and current record links. Open historical work starts in Deferred with ownership unverified; finished or dropped work keeps its original state on a historical Done card. Repeating the request fills gaps without replacing live cards. The first handoff or run that creates a board seeds it the same way.

- **“Where did the study change direction?”** It reviews the starting question, notebook, probe evidence, history and available conversation as they stand. It identifies where the accounts disagree and whether the study is on track, drifting or lost, with evidence and limits. You can keep a documented change of direction, spin off a different question or return to the original. A review alone does not authorize repairs.
- **“Curate the workflow.”** That's enough for a repo-wide pass. It follows each probe from question to evidence and decisions, including probes in earlier cycles. Name studies or probes to narrow the pass. It repairs live records when the evidence is clear, accounts for existing commits and outstanding `.science/` changes, and checkpoints complete, verified work only when authorized. It identifies drafts, conflicts and unclear ownership rather than sweeping them into a commit. One dated decision can resolve a question for several probes. Files stay where they are; use `/curate-probe-tree` to arrange a particular directory for a purpose you specify.
- **“Bring these old records to the current format.”** It shows the affected paths, proposed format changes and sources. Missing history reconstructed from original READMEs or commits is marked `[reconstructed]` for you to confirm or correct. It applies the approved plan without moving records, rewriting evidence or changing scientific decisions. You do not have to request a review.
- **“Refresh the repo settings and review the study.”** It combines those requests, preserving existing setup and leaving the study format alone unless you also ask to migrate it.

It reports what changed, what is still uncertain and how to resume. `/experiment` can suggest maintenance when records disagree.

### Hand off to engineering

When the protocol stops changing and has to run at scale (many targets, a whole library of compounds, a production pipeline), the work is predictable again. It moves to Matt's flow: `/to-spec`, then `/to-tickets` and `/implement-spec`. `/retro` works as it is at the end.

## Folder layout

The record tree below lives under `.science/`; approved reusable homes and the standalone scientific map/build/runtime live in the project's existing root layout:

```
.science/
  SETUP.md                    your setup: domain, stack, home branch, promotion mode
  library/                    what you read: papers, software docs; index, log, pages, searches
  data/                       user inputs and approved shared datasets, if configured here
  <study>/                    one folder per study
    STUDY.md                  frozen starting direction, background, first probe if agreed, and ideas; later Promoted and Outcome entries
    NOTEBOOK.md               question, branch, current direction, map (threads and probe blocks), log, ideas, lessons, library links, dead ends, drift log
    WORK.kanban.md         local, ignored live handoffs, probe owners and current progress; created on first use
    dashboard.html            one dashboard, built for recorded probe results or on request
    _promotion_<title>_<date>/ README, manifest.json and physical numbered probe homes:
      promoted/ retained/ discarded/ active/   plus relative links to current asset homes
    probes/                   created for the first new probe; empty immediately after rollover
      NN-<slug>/              stable ID/name; later physically moved into an approved cycle
        README.md             thread, asked, plan, method, result, reading, revisions
        .gitignore            this probe's large outputs
        figures/
```

Numbered records keep their IDs/names and captured history through approved physical moves. `NOTEBOOK.md` hrefs locate them across current batch and all cycles. Numbers never reset or repeat. Unfinished records continue in cycle `active/`, not copies in `probes/`; physical disposition does not override current notebook state.

## Git: one branch, many studies

Studies share a branch and checkout. Each session focuses on one study; several sessions can run independent probes in that same study. Three rules keep their history separate:

- **Stay on the branch.** No session switches branch, because that would move every other session's files too.
- **Commit only approved paths.** Study records and explicitly approved reusable/data/map files belong in the scoped checkpoint; heavy outputs and unrelated work do not.
- **Keep history as it is.** Corrections are new commits; nothing is stashed, reset, amended or rebased.

Every commit message starts with its study, and tags mark the moments worth coming back to:

| Moment | Commit | Tag |
|---|---|---|
| Study opened | `<study>: open` | `<study>/open` |
| Probe's first result | `<study>: probe NN: <slug>: <outcome>` | `<study>/NN-r0` |
| Probe fixed | `<study>: fix NN: …` | `<study>/NN-r1`, `r2`, … |
| Promotion cycle | `<study>: promote NN: <title>` | `<study>/promotions/<title>-<date>` |
| Study closed | `<study>: close` | `<study>/close` |
| Library page | `library: <slug>` | |
| Data added | `data: <slug>` | |

`git log --grep '^<study>:'` shows a study's history and `git tag -l '<study>/*'` its milestones. Check branch, tag, worktree and hook inventory before authorized checkpoints; stage exact paths without heavy or unrelated files. Inventory grants no permission to switch, merge, delete refs/worktrees or publish. Specifically approved fast-forwards or safe merged-ref cleanup preserve occupied worktrees and tags. Publishing hooks require publishing authorization.

## Vocabulary

- **Study**: one investigation around one question.
- **Direction**: where the study is heading now. The starting one is frozen in `STUDY.md`; the current one lives in the notebook.
- **Probe**: one agreed investigation that reduces a relevant uncertainty.
- **Probe state**: open, evidence, dropped or promoted, kept in the notebook.
- **Ideas**: agreed possibilities, including unexecuted alternatives to the same question; chosen work becomes an ordinary next probe.
- **Expectation**: the provisional result and its basis, recorded before running; "unknown" when there is no defensible expectation.
- **Lab notebook**: a map from the question to the probes, updated at every operation: threads, each probe's intent and result, a short log, ideas and lessons.
- **Revision**: an in-place fix of a probe that was run wrong. The probe keeps its number, and its README says what was wrong and what changed.
- **Lesson**: a rule drawn from a mistake, read before each probe.
- **Drift log**: changes of direction and the evidence or decisions that prompted them.
- **Library**: the repo's shared reading, kept by `desk-research`: one page per question, with the searches behind it.
- **Dead end**: an approach the evidence gave reason to stop pursuing, kept so nobody repeats it without reason.
- **Home branch**: the branch on which the repo's science work started, recorded at initial setup.
- **Protocol**: promoted reusable steps in existing project homes, not a prescribed directory.
- **Promotion cycle**: approved physical batch rollover, preservation and separately agreed technical reuse, followed by experimentation.
- **Disposition**: promote, retain, retire or defer; distinct from scientific state/outcome.
- **Scientific map**: one offline HTML page with a connected flow per study tab, generated from current records and separate from the chart dashboards.
