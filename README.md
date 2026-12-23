# Skills for Real Scientists

[![Release](https://img.shields.io/github/v/release/HiteSit/real-scientist-skills?label=release)](https://github.com/HiteSit/real-scientist-skills/releases/latest)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-standard-5fb3a1)](https://agentskills.io)
[![Synced with mattpocock/skills](https://github.com/HiteSit/real-scientist-skills/actions/workflows/sync-upstream.yml/badge.svg)](https://github.com/HiteSit/real-scientist-skills/actions/workflows/sync-upstream.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](./LICENSE)

Built on [Matt Pocock's skills for real engineers](https://github.com/mattpocock/skills).

Agent skills for scientific studies with any coding agent. Discuss the premises, review the literature, develop a figure, or run a probe. When a run is useful, agree on one at a time, record the expected result, and use the evidence to decide what comes next.

<p align="center">
  <img src="./assets/flow.svg" alt="An IDE where /experiment opens a study, the agent reads the literature into a shared library and asks you to choose at each step, four probes appear one after another, one is dropped, and /promote turns the other three into the protocol under src/" width="100%">
</p>

<details>
<summary>Watch it as a video, with pause and seek</summary>

https://github.com/user-attachments/assets/155b6bd3-aa72-4782-982f-cd4c7ec5e4ea

</details>

## Why one experiment at a time

Matt's engineering flow plans the whole route first: `/to-spec` writes down the goal, `/to-tickets` splits it into tickets, and `/implement-spec` builds them, many in parallel. That works because software is predictable once you agree on what to build.

Research and scientific exploration aren't. Sometimes reading or discussion answers the question. When it takes a run to learn what matters, agree on one probe at a time. Record each observation while it's fresh. You can compare several probes later before deciding what to do next.

Ask a language model a question without steering it, and it gives you the most common answer, the middle of everything it has read. New findings sit away from that middle, and only a clear intention moves the work away from it, away from what you could call AI slop. So before each run the agent writes down the standard answer, and the result shows how far from it reality lands. That distance is what makes the work worth doing, and a rough measure of how unique it is.

|                    | Engineering flow                    | Science flow                                         |
| ------------------ | ----------------------------------- | ---------------------------------------------------- |
| The unknown        | How to build it                     | What's relevant, and so what to do next              |
| Plan               | Every ticket, up front              | Starting direction; choose a probe only when a run is useful |
| Shape of the work  | A task graph, run in parallel       | Reading, artifact versions or agreed probes; findings can be interpreted together |
| Where work happens | Feature branches, into the codebase | Shared library and study folder; reusable work moves by approved promotion |
| The starting doc   | A spec, which is a contract         | A direction, which is expected to change             |
| Failure            | A bug to fix                        | Unexpected results teach; invalid runs need fixing   |

When a protocol stops changing, it's predictable again, and Matt's engineering flow takes over.

## What lives where

Scientific records live under `.science/`; approved reusable work and the root scientific map follow your existing project layout:

```
.science/
  SETUP.md              your setup
  library/              what you read: papers, software docs; one page per question, the raw search results
  data/                 user inputs and approved shared datasets (or root data/)
  <study>/              one folder per study
    STUDY.md            frozen starting direction; includes the first probe if already agreed
    NOTEBOOK.md         current direction, links to reading and artifacts, probe map and log
    WORK.kanban.md      local peer handoffs, probe claims and live progress (created on first use)
    dashboard.html      the study's dashboard, when needed
    _promotion_<title>_<date>/ README, digest manifest; physical numbered folders under:
      promoted/ retained/ discarded/ active/   plus relative links to current asset homes
    probes/             current batch once probes start; empty immediately after rollover
```

`/promote` separates technical reuse from physical batch rollover. After exact-tree approval, numbered folders move directly into a cycle's `promoted/`, `retained/`, `discarded/` or `active/`, alongside relative links where appropriate. Each payload has one physical home. No extra record layer, copies or old-path aliases refill `probes/`; that empty batch accepts new globally numbered questions and later rolls into another cycle. Unfinished probes continue under the same ID at their cycle `active/` location. `NOTEBOOK.md` hrefs locate current records across cycles; physical disposition and partial technical promotion change neither scientific verdict nor unfinished status. Existing-cycle moves require explicit approval and checkpoint tags preserve history. Keep code in actual useful homes without compulsory porting/refactoring.

Shared data can include approved general source/prepared/reference datasets with provenance and checksums, not just user inputs. Ordinary fetched data stays probe-local until approved promotion; workflow databases and run outputs stay with their workflow.

Unexecuted probe ideas for the same question stay in notebook **Ideas**. Each becomes a numbered probe only when chosen to run. **Builds on** links express its dependencies; the next promotion cycle organizes its findings. No separate approach folders or lifecycle are needed. A different question still belongs in another study after off-axis triage.

Run `/scientific-map` at any stage, even before the first promotion. It builds one project-root `scientific-map.html` with a tab for each in-scope study. Each tab shows the question, probes, findings, ideas and promotion cycles with typed links and source details. `/promote` refreshes the shared map and selects the study it just promoted. Build with your existing tools; open the HTML offline in a browser. Study dashboards still hold the charts.

The notebook, maps and dashboards use a concise operational voice by default. `STUDY.md` keeps a natural, direct narrative and its frozen starting record. [Presentation voices](./skills/science/lab-notebook/SKILL.md#presentation-voices) defines the style target, preservation rules and project overrides.

Studies share the current checkout by default. Checkpoints use exact approved paths and preserve unrelated work; hooks, commits, publishing, branch/worktree operations and optional safe cleanup respect explicit authorization. Cycle tags are `<study>/promotions/<title>-<date>`, never overwritten.

## The skills

You type `/maintain-science`, `/experiment`, `/grill-me-with-html`, `/curate-probe-tree`, `/promote` and `/scientific-map`. The agent loads `lab-notebook` and `desk-research` on its own when the task fits.

- [maintain-science](./skills/science/maintain-science/SKILL.md): set up or refresh a repo, migrate older formats with approval, or review a study. Ask it to “curate the workflow” to repair live records and account for outstanding `.science/` changes without moving files.
- [experiment](./skills/science/experiment/SKILL.md): frame, open or resume a study. Discuss the premises, review the literature, develop an artifact, or run and record a probe when agreed.
- [grill-me-with-html](./skills/science/grill-me-with-html/SKILL.md): compare options and evidence in a browser. Each interview round gets a tab in one HTML file. Paste your answers back or return the JSON download.
- [curate-probe-tree](./skills/science/curate-probe-tree/SKILL.md): say which probe directory to arrange and what you want to find, compare or use. It organizes files for that purpose, repairs live references and keeps a recovery record.
- [promote](./skills/science/promote/SKILL.md): organize, technically promote and preserve work in repeated approved-tree cycles, with current-consumer checks and a scientific map.
- [scientific-map](./skills/science/scientific-map/SKILL.md): build or refresh one offline HTML map of the project, with an experiment tab for each study. Run it on demand or through promotion.
- [lab-notebook](./skills/science/lab-notebook/SKILL.md): the study's layout and formats: notebook, probe folders, result briefs, plots and dashboard.
- [desk-research](./skills/science/desk-research/SKILL.md): answer questions by reading papers and documentation in parallel, into a shared library, with citations.

The flow step by step, the principles behind it and the vocabulary: [skills/science/README.md](./skills/science/README.md).

`/experiment` uses `grilling` and `domain-modeling` to frame a question. `/promote` uses `grilling` to group probes and calls for `tdd` and `code-review` when reusable code changes. See [Matt's README](https://github.com/mattpocock/skills) for the full engineering workflow.

## Customized versions of Matt's skills

The science release includes `skills/science/` only. The clone also includes four customized versions of Matt's skills:

- [grilling](./customized/grilling/SKILL.md) puts questions, trade-offs and recommendations in your agent's question form when available. Say “grill me with consequences” for one question at a time in chat.
- [grill-me](./customized/grill-me/SKILL.md) starts the interview even when your agent has no tool named `Skill`.
- [grill-with-docs](./customized/grill-with-docs/SKILL.md) loads both `grilling` for the interview and `domain-modeling` for the glossary and decision records, even without a `Skill` tool.
- [ea](./customized/ea/SKILL.md), formerly `chief-of-staff`, is an optional beta. It follows your harness's delegation rules and your choice of worker, finds procedures by name and suggests `.wiki/` if you don't already have a wiki.

## Install

Paste this prompt into your coding agent. `/grill-me-with-html` needs `grilling`, [uv](https://docs.astral.sh/uv/), Python 3.10 or later and a browser. The scientific map needs no separate renderer:

```text
Install the science skills from https://github.com/HiteSit/real-scientist-skills.

1. Clone the repo, or pull it if I already have a clone.
2. Find the folder you load skills from.
3. Install the skills in skills/science/. Check skills/engineering/ and skills/productivity/ by name and install missing skills. Use customized/grilling, customized/grill-me and customized/grill-with-docs instead of the originals. Install customized/ea only if I ask for it.
4. Symlink each new skill to its folder in the clone. Keep existing installations unless I approve replacing them. Offer to switch any originals to their customized versions. If a customized folder is missing, stop and tell me rather than installing the original.
5. Keep scientific-map build and viewing dependency-free: native browser code and my project's existing standard-library runtime. Do not install or vendor an external renderer unless I explicitly choose that exception.
6. Tell me what you installed and skipped. Then remind me to run /maintain-science to configure my repo, and /setup-matt-pocock-skills if you installed Matt's skills.
```

To update, pull the clone with `git pull --ff-only`. Existing symlinks pick up changes. Ask your agent to check for new, missing or renamed skills, including `/grill-me-with-html`. If `grill-with-docs` still points to the original, switch it to `customized/grill-with-docs`. If you used `chief-of-staff`, review the old link and use `ea` pointing to `customized/ea` instead.

Want all the betas too? [The developer linker](./MAINTAINING.md#linking-a-development-clone) installs into both harness directories, including `ea`.

## Staying in step with Matt

Each week this repo merges Matt's latest skills and rebuilds the [customized versions](#customized-versions-of-matts-skills). [MAINTAINING.md](./MAINTAINING.md) explains how.

## Credits and license

The engineering and productivity skills, the repo's structure, and the ideas the science bucket grows from are the work of [Matt Pocock](https://www.aihero.dev). If you like these skills, read [his README](https://github.com/mattpocock/skills#why-these-skills-exist) and join [his newsletter](https://www.aihero.dev/s/skills-newsletter).

- Everything under `skills/` except `skills/science/` is Matt's, from [mattpocock/skills](https://github.com/mattpocock/skills), merged in unchanged every week.
- `customized/` holds copies built from Matt's originals and the edits in `customizations/`.
- `skills/science/` and the docs around it are new here.

Matt's skills are MIT licensed, and so is this repo. His [LICENSE](./LICENSE) is kept as he wrote it.
