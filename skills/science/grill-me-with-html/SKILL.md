---
name: grill-me-with-html
description: Run a grilling interview through one self-contained visual HTML document per effort.
license: MIT
disable-model-invocation: true
---

Load `grilling` the way your harness loads skills (for example, the `Skill` tool) and follow it: it owns the interview (what to ask, when, and when it ends). This skill replaces only the medium: each round becomes a tab in one standalone HTML document the user answers in a browser and pastes back.

`S` = this skill's directory. Run every script with `uv run --script`; each declares its own dependencies.

## The document

- **Target flag (pick one):**
  - In tracker repos, use `--effort .scratch/<effort>` by default. It writes `.scratch/<effort>/grilling/grilling.html` and keeps backups in `grilling/backups/` and round files in `grilling/rounds/`.
  - For a standalone document or a repo without `.scratch/`, use `--out <path.html>`. It writes directly to `<path.html>` with backups in `<parent>/backups/`.
- Every write goes through `S/scripts/grill.py` using the fixed template `S/assets/template.html`, keeping the **10 newest** backups. Rounds supply content only.
- Self-contained single file: dual light/dark theme, adaptive layout (Split with evidence on wide screens, single column when text-only or narrow), SVG-first embeds, and zero-duplication 4-slot answer controls (`options` / `Something else` / `+ Note` / `Don't answer`) plus `Round notes`.
- Answered rounds stay locked and change only via a dated amendment arriving with a later paste.

## Round workflow

1. **Start.** First round: `uv run --script S/scripts/grill.py <target> new --title "<plan>"`. Later rounds: run `dump` first to load the settled record and amendments.
2. **Build.** Copy `S/scripts/round_template.py` to `<rounds>/round-NN.py` and author terse, standalone questions (one-line context, clear tradeoffs, recommended option marked). Read [`VISUALS.md`](VISUALS.md) whenever seeing beats reading. Run the script to emit `round-NN.json`, then run `grill.py <target> add-round <path>/round-NN.json`. Done when `add-round` succeeds with zero validation errors.
3. **Check.** Render the open round headlessly (e.g. `chromium --headless=new --disable-gpu --window-size=1500,4000 --screenshot=/tmp/grill-NN.png "file://<abs path>#round-<n>"`) and inspect the image. Done when every visual renders, nothing overflows, and every image loads; otherwise fix the round script and re-run `add-round --replace`.
4. **Hand over.** Open the document (`xdg-open <path>` on Linux, `open <path>` on macOS) or share its path when headless/remote. Tell the user it is ready and to paste back the `Copy` output (or upload the `JSON` download).
5. **Record.** Save the paste to `<rounds>/round-NN-answers.md` and run `grill.py <target> apply <path>`. Done when `apply` reports the round locked. Read every custom answer, note, round note, and amendment before starting the next round.
