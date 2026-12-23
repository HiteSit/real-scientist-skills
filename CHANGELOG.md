# Changelog

Releases are tagged from `v0.1.0` on, made with `gh skill publish`. Matt Pocock's releases are in [his CHANGELOG](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md) and arrive here through the weekly upstream sync.

## v0.3.0 (2026-12-23)

- The science release adds `/grill-me-with-html`. Compare options and evidence in one browser document, return answers by paste or JSON, and keep later corrections as dated amendments.
- In the clone, `/grill-with-docs` now loads both `grilling` and `domain-modeling` without a `Skill` tool. `/ea` follows the active harness and user routing instructions and finds installed procedures by name instead of relative paths.
- The developer linker uses the customized versions in both harnesses. It refuses missing builds, upgrades links to this clone's originals and reports conflicting installations without overwriting them.

## 2026-12-10

- `lab-notebook` (`WORKBOARD.md`): multi-slice probes can break work into `NN.TT` vertical-slice ticket cards (`What to build`, `Blocked by`, acceptance criteria in `steps:`, probe-scoped `NN.*` frontier, collapsed when `Done`) directly on study-local `WORK.kanban.md`, distilling settled decisions into tracked `probes/NN-<slug>/README.md` before closing or pruning child cards.
- `maintain-science` (`SETUP.md`): setup and refresh detect existing engineering issue trackers (such as `## Agent skills` / `docs/agents/issue-tracker.md` / `.scratch/`) and record an explicit scope boundary in `.science/SETUP.md` and `AGENTS.md` keeping `.scratch/` for engineering work and routing science probe tickets to `WORK.kanban.md`.

## 2026-12-09

- Independent sessions can hand off, claim and run sibling probes with live progress on a study-local `WORK.kanban.md`; scientific records and checkpoint policy stay unchanged.
- Initialize an existing study’s workboard from its probe history; repeated initialization adds missing cards without replacing live work.
- Workboard `Todo` handoffs can be marked `ready` (standalone) or `composable` (grilled building blocks) and combined many-to-one into a single probe, folding absorbed source cards into `Done` while keeping partially used ones in `Todo`.

- `grilling`: ordinary rounds now put context, options, and recommendations together in the question form. “Grill me with consequences” asks one question in chat and waits for a written answer.

## 2026-12-07

- `grilling` customization: keep question context and option explanations in the chat message outside the harness question tool (with short, scannable option labels inside the picker), and add an opt-in `"grill me with consequences"` mode that asks one question at a time and states concrete downstream consequences and trade-offs for every option.

## 2026-12-05

- `lab-notebook` (`LIVE-HTML.md`): keep standalone `file://` as the default, and specify a foreground `serve.sh` contract (fixed `127.0.0.1:$PORT`, kill-and-replace on rerun, `Ctrl-C` clean stop) strictly when HTTP serving is required.

## 2026-12-02

- `/experiment` can frame or open a study without a first probe. Literature reviews and versioned artifacts can be the whole study; an agreed first probe can still start immediately.

## 2026-11-26

- Ask `/maintain-science` to “curate the workflow” across the repo or just the studies and probes you name. It repairs live records, traces existing commits and accounts for outstanding `.science/` changes without moving files. Authorized checkpoints include only verified work with clear ownership.
- Renamed `/curate-probe` to `/curate-probe-tree`. Give it a specific probe directory and what its layout should make easier; safe moves and reference repairs do not need per-file approval.
- `/experiment` keeps ordinary files, links and documentation usable as it works. Where supported, one worker takes a substantial probe through verified local checkpoints under existing authorization. The lead handles user decisions.
- Results can be recorded now and compared later across probes. New interpretations and user decisions are dated and attributed without overwriting earlier readings. `/curate-probe` now acts on your stated purpose without a second approval for paths or link edits; move and recovery safeguards still apply.
- `/maintain-science` replaces `/setup-science` and `/ask-science`. Configure or refresh the repo, approve a format-only migration, review a study without migrating it, or combine those requests.

## 2026-11-23

- `/curate-probe` maps the whole probe by default, groups files by role without forcing a layout, and records approved moves and path edits in a temporary Markdown tree. If a change or check fails, it stops and proposes undo steps for approval.
- `/experiment` checkpoints the probe and notebook at meaningful milestones and before pausing or switching probes, using standing local-commit authorization when available.

## 2026-11-20

- Added `/curate-probe`: use the conversation to arrange one probe around your direction, without a fixed layout. Preview and approve moves and renames without deleting or replacing files. Path-reference edits require separate approval.

## v0.2.0 (2026-11-17)

- Promotion now separates technical reuse from approved physical batch rollover: numbered probe directories move directly into a cycle's promoted/retained/discarded/active homes, alongside relative asset links where useful. Digest manifests preserve stable-ID/current-location lookup and captured history; study-level probes/ becomes empty for new globally numbered questions, without copies or compatibility aliases. Unfinished probes continue at their cycle active/ location under the same ID. No compulsory code porting, refactoring or reusable framework.
- Load, run, fix and retrospective procedures follow current notebook record links across all cycles and the current batch. Physical dispositions and partial technical promotion do not change scientific validity or close unfinished work. Same-question alternatives stay unexecuted in notebook Ideas, then become ordinary next globally numbered probes only when chosen. Builds on links express dependencies; promotion organizes findings. Separate scientific approach directories, records and lifecycle requirements are removed. Approved shared datasets keep provenance/checksums, while workflow outputs stay with workflows.
- Added `scientific-map`. Run it at any study stage or let `/promote` refresh it after updating the records. One offline project HTML shows a connected flow per study tab. The skill bundles a native HTML template and a synthetic example, with no prescribed build runtime or renderer install. Git checkpoints and branch/worktree actions still require explicit authorization.
- The whole notebook, scientific maps and dashboards now default to concise operational English with an approximately 80% ASD-STE100-inspired style target, not formal compliance or a measured score. `STUDY.md` keeps natural, direct narrative, its structure and its frozen scientific starting record. Projects can override these defaults. Whole-notebook rewrites cover existing prose while preserving scientific results, technical terms, facts, units, uncertainty, dates, status history, machine fields, IDs, links, quotations and frozen records.

## 2026-11-16

- The README offers the flow animation as a video too, under "Watch it as a video, with pause and seek": a 1080p H.264 render of `assets/flow.svg`, hosted as a GitHub attachment (uploaded through issue #1, which is closed).

## 2026-11-15

- `ask-science` first brings the study to the skills' current format: probe folders renamed to `NN-<slug>`, the notebook rebuilt as map and log, the probe READMEs reordered, corrections moved out of `STUDY.md`, the library and data indexes checked. One plan, one approval, one commit `<study>: migrate to current format`. Content is moved, never invented; what old records lack is rebuilt from the probe's first README and commits, marked `[reconstructed]`, and confirmed with the user. `.science/SETUP.md` and the `AGENTS.md` section stay with `/setup-science`.
- The main README is a short front page: a credit line to Matt, the tagline, an animation of the flow (`assets/flow.svg`), why one experiment at a time, the folder layout, the skills, and one install prompt to paste into your coding agent (the skills.sh command is gone). The flow principles, the flow diagram and the vocabulary moved to `skills/science/README.md`.
- `/promote` takes one or more probes (`/promote 01 02 04`) and grills the user before the tree gate: the first question is how the probes become steps (one per probe, unless one only feeds another), then only what the probes and the user's observations leave open about what the promotion is for (the final protocol, a paper's methods). A dropped probe is left out with the reason. When a probe isn't ready, the rest go ahead only if the user agrees. One tree covers the whole promotion, and each step gets its own commit and tag.

## 2026-11-14

- Probes now reduce a relevant uncertainty rather than score an agent's prediction. Before running, the agent states its provisional expectation and basis, or says it is unknown; the result brief and dashboard explain what the evidence changes and what remains unresolved. Explicit tests retain a criterion recorded before the run.
- The expectation starts from the **standard answer**: the answer most represented in the model's weights, the peak of the Gaussian an LLM answers from. The agent says it with its basis before running, and the result says whether reality sat at the peak or in the tail.
- Probe outcomes are `completed` or `inconclusive`, independent of agreement with the expectation. Original expectations and test criteria remain recorded through corrections. Promotion requires reproducible evidence supporting the intended reuse, including relevant validation checks.
- `to-study` is gone: `/experiment <study>` opens a study whose folder does not exist yet, with a short grilling on the direction and an agreed first probe. Loading a study changes nothing; it focuses the session on that study and summarises where it stands, then follows the user's lead.
- No up-front probe map: phases, **Blocked by**, the frontier, research rows and **Not yet mapped** are replaced by an **Ideas** list the user agrees to. Each next probe is chosen with the user when it is next; probes name what they use under **Builds on**.
- Probe folders are `NN-<slug>` and never renamed. A probe's state lives in the notebook: `open` while worked on, `evidence` once the next probe starts (after checking its results are in), `dropped` only on the user's word, `promoted` by `/promote`, which is the one step that changes the main tree.
- The notebook is a **map** from the question to the probes, and it follows the work: every operation on a probe (started, job submitted, results collected, result shown, discussed, fixed, state changed) updates the probe's README and the notebook in the same commit. Probes sit under loose **threads**, the parts of the question they actually worked on; each probe has a block (**asked**, **expected**, **found**, **means**) followed by prose, and a short **log** line records each operation. **means** is written by the agent at once, marked `[inference]`, until the discussion with the user settles it.
- The probe README follows the same order: **Thread**, **Asked** (the user's intent, kept as first written, so a probe that moves during the work shows where it started), **Plan** (builds on, expectation, test criterion), **Method**, **Result**, **Reading**, **Revisions**. **Intent** and **Decision** are gone.
- `STUDY.md` stays frozen and short; a framing that turns out wrong is corrected in the notebook's current direction and drift log.
- `ask-science` is a retrospective on one study: a verdict (on track, drifting, lost) from its probes, history and conversation, then a round of questions on every place where `STUDY.md`, the notebook, the probe folders and git disagree.

## 2026-11-12

- The repo is no longer a GitHub fork, so repository search and code search find it; it still merges Matt's `main` every Monday, now fetching without his tags. His inherited version tags (`v1.0.0`–`v1.3.2`, `mattpocock-skills@1.0.0`) are removed, so `v0.1.0` is this repo's first and only version. The README carries badges for the release, the Agent Skills standard, the weekly sync and the licence, leads with a skills.sh install command for the seven science skills, says the science skills need Matt's, and credits his folders in **Credits and license**.
- A clone can follow the weekly merge on its own: `scripts/local/install.sh [skills-folder]` installs a systemd user timer that fast-forwards the clone every Monday at 12:00, and a `post-merge` hook that notifies about skills the merge added but the skills folder doesn't link, and links that now point nowhere.
- `setup-science` initialises git when the folder isn't a repository and keeps the work local (no remote, no push unless asked). It lets the user choose conda, pixi or uv and creates the environment file, always writes the conventions into `AGENTS.md`, and starts a data folder for the user's input data, at `data/` or `.science/data/` as the user chooses. Only the user's own data goes there, at setup or later; probes read it and never write to it. Data a probe fetches (database exports, datasets, checkpoints) lives in that probe and outlives the study only through promotion. `desk-research` only reads, into the library.
- New user-invoked skill `ask-science`: it shows the science flow, checks the current study, notebook and library for drift, repairs it with the user, suggests a guard so it doesn't recur, and ends with the command to resume. `experiment` suggests it when the notebook and folders disagree.
- Simpler git: every study is a folder on one branch, and several studies run at once as separate sessions in the same checkout. Each session commits only its own folder, history is never rewritten, commit messages start with `<study>:`, and tags (`<study>/open`, `<study>/NN-r<R>`, `<study>/promote-<step>`, `<study>/close`) mark each version. The study and protocol branches are gone; `setup-science` records the **home branch**, and each notebook records the branch its study runs on.
- Promotion is one commit by default, or a pull request from a worktree when `SETUP.md` says so.
- Desk research now writes to a shared library, `.science/library/`, which belongs to no study: an index read first, an append-only log, one page per question, and the raw search outputs and files behind it. `to-study` sends framing questions to it during the interview, and `STUDY.md` lists the pages it used under **Background**.
- The probe map's **After** column is now **Blocked by**, also written in each probe README, and its **Commit** column is now **Tag**. Two independent frontier probes may run at once when the user agrees.

## 2026-11-09

- Science studies now start from a configurable base branch recorded in `.science/SETUP.md`. `/experiment <study>` loads a study in any session, and each session stays with one study.
- `STUDY.md` gains **Promoted** and **Outcome** lines, which reach the base branch through promotion.
- The probe map is now one table holding both the plan and the history (phase, after, status, revisions, latest commit), with **Probe notes** and **Lessons** below it. Only the probes the user agrees to go on the map.
- A probe that was run wrong is fixed in place: there is a **Revisions** entry in its README, a `fix NN:` commit, and a lesson, and the user is asked about every later probe built on the old result.
- Probe folders are now named `NN-r<fixes>-<state>-<slug>` (for example `03-r2-failed-protonation`). When the fix count or state changes, the folder is renamed and every link to it is updated in the same commit. Plain-text references use the stable `NN-<slug>`.

## 2026-11-08 (later)

- Rewrote the README in plain language under the title "Skills for Real Scientists". It still covers every topic, and Matt's skill list now links to his README.
- Moved the step-by-step science flow and the full folder layout to `skills/science/README.md`.
- Moved the fork mechanics (customizations, weekly sync, hooks) to `MAINTAINING.md`, which the sync now keeps as the fork's own.

## 2026-11-08

- Forked `mattpocock/skills` at `4ae2317` (v1.3.2).
- Added the `science/` bucket: `setup-science`, `to-study`, `experiment`, `promote`, `lab-notebook`, `desk-research`.
- Added customizations (`customizations/` → `customized/`, built by `scripts/build.sh`) for `grilling` and `chief-of-staff`.
- Added the weekly upstream sync (`scripts/sync-upstream.sh`, `.github/workflows/sync-upstream.yml`) and the maintainer hooks (`.githooks/`).
- Removed Matt's plugin packaging, release tooling and issue bots (listed in `fork-removed.txt`).
