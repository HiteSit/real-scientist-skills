# Maintaining this repo

This repo builds on [mattpocock/skills](https://github.com/mattpocock/skills). It's a normal repo, not a GitHub fork, so search finds it; it follows Matt's `main` every week, adds the `skills/science/` bucket, and keeps a few small edits to his skills, called customizations.

## Customizations

A customization changes one of Matt's skills without touching his files, so the weekly merge never conflicts with it.

- `skills/` stays exactly as Matt ships it, plus `skills/science/`. Don't edit Matt's skills there.
- `customizations/<skill>/customization.md` holds your edit. It's added to the end of that skill's `SKILL.md`. If its first line is `<!-- customization:anchor: <exact line> -->`, it goes right after that line instead.
- `scripts/build.sh` rebuilds `customized/<skill>/`: the skill folder with your edit applied. `customized/` is committed, so a plain clone has it. Don't edit it by hand.
- To replace instructions that an addition would contradict, put a unified diff against `a/SKILL.md` and `b/SKILL.md` in `customizations/<skill>/SKILL.patch`. The build applies it with `git apply` before inserting the Markdown. Keep the diff small so unrelated upstream changes still flow through.
- If Matt renames a skill, removes an anchor or changes a patched passage, the build fails and keeps the previous output. Review the upstream change and update the customization before rebuilding.

Current customizations:

- **[grilling](./customizations/grilling/customization.md)**: standard rounds put the full decision context and recommendations inside the harness question tool. The opt-in `"grill me with consequences"` mode stays in chat, one question at a time, with downstream effects and trade-offs for every option.
- **[grill-me](./customizations/grill-me/customization.md)**: loads `grilling` in harnesses without a Skill tool.
- **[grill-with-docs](./customizations/grill-with-docs/customization.md)**: loads both `grilling` and `domain-modeling` without a Skill tool.
- **[ea](./customizations/ea/customization.md)**, from Matt's `in-progress/`: proposes `.wiki/` when there is no shared wiki. Its [procedure patch](./customizations/ea/SKILL.patch) follows the active harness and user routing instructions and resolves installed procedures by name.

To add one, write `customizations/<skill>/customization.md`, run `scripts/build.sh`, and commit the customization and its generated folder together. Run `bash scripts/test-link-skills.sh` to check a build and install in a temporary home.

## Linking a development clone

For the full development set, run `scripts/link-skills.sh` from the clone on Linux. It links science, engineering, productivity and in-progress skills into both `~/.agents/skills` and `~/.claude/skills`. For a selective install without the betas, use the [README instructions](./README.md#install).

The linker checks that declared customizations are built before it writes. It upgrades direct links to this clone's originals, leaves correct links alone and reports other collisions with a nonzero exit status. Inspect those paths yourself. A pull updates existing links but doesn't add new ones or remove retired names. Re-run the linker for additions and review renamed or broken links separately.

## Editing the science skills

A change to a skill in `skills/science/` updates, in the same commit, the docs that describe it:

- `skills/science/README.md`, when the change touches what the user sees: the workflow, a step, a probe state, the folder layout, a section name, a term.
- The top-level `README.md`, when it touches the skill list, the vocabulary or the short folder layout there.
- `CHANGELOG.md`: a line under today's date saying what changed for the user.

Before committing, search both READMEs for every term the change renamed or removed. A change that leaves the user-facing behaviour as it was (wording, a clearer step) needs only the changelog line, if any.

## Weekly sync with Matt's repo

Every Monday at 06:00 UTC, `.github/workflows/sync-upstream.yml` runs `scripts/sync-upstream.sh`. You can also start it from the Actions tab. The script:

1. merges Matt's `main`;
2. keeps this fork's own `README.md`, `CHANGELOG.md`, `MAINTAINING.md` and `scripts/link-skills.sh`;
3. deletes again every path in `fork-removed.txt`: Matt's plugin packaging, release tooling and issue bots, which this fork doesn't use. His `check.yml` is listed there because it needs his `package.json`; the fork's `frontmatter.yml` runs the same `scripts/check-frontmatter.mjs` with only `yaml` installed;
4. rebuilds `customized/`, commits the merge, and pushes it.

The run summary lists any new skills Matt added. The run fails and opens an issue if the merge leaves a conflict, a customization no longer applies, or GitHub refuses the push (which happens when Matt changes `.github/workflows/`). To finish a failed run, run `scripts/sync-upstream.sh` on your machine, then push.

## Hooks

Run this once in each clone:

```bash
git config core.hooksPath .githooks
```

After that:

- every commit on `main` is pushed automatically;
- every push is first checked with [gitleaks](https://github.com/gitleaks/gitleaks) and with an optional private list of names that must never be published. The list lives at `~/.config/real-scientist-skills/leak-patterns`, one regular expression per line, and is never committed. A match blocks the push.

## Following the sync on your machine

The weekly merge happens on GitHub. To have a local clone follow it on its own, install the timer and hook in `scripts/local/` once:

```bash
scripts/local/install.sh
```

- A systemd user timer runs `git pull --ff-only` in the clone every Monday at 12:00, or at the next boot if the machine was off then.
- The `post-merge` hook runs after every pull that brings commits. When `SKILLS_POOL` is set in `~/.config/real-scientist-skills/env` (a skills folder that links into this clone, like `~/.agents/skills`), it compares the repo's skill folders with that folder's links and sends a desktop notification listing skills that are new and not yet linked, and links that now point nowhere because Matt removed or renamed a skill. It changes nothing; linking is your call.

A pull that can't fast-forward (the clone has commits GitHub doesn't) stops and notifies you instead of merging.

## Releases

Release with `gh skill publish`, from a fresh clone that has only `origin`: in this clone, the `upstream` remote makes it publish to `mattpocock/skills`, which fails. Validate `skills/science` only, because one of Matt's in-progress skills doesn't parse:

```bash
T=$(mktemp -d) && git clone --depth 1 https://github.com/HiteSit/real-scientist-skills.git "$T/r" && cd "$T/r"
gh skill publish skills/science --dry-run
gh skill publish skills/science --tag vX.Y.Z
```

Add a dated entry to `CHANGELOG.md` before each release.
