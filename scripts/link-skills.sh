#!/usr/bin/env bash
set -euo pipefail

# Developer install, including betas. Only upgrade links to this clone's originals.
REPO="$(cd "$(dirname "$0")/.." && pwd -P)"
DESTS=("${HOME:?}/.claude/skills" "$HOME/.agents/skills")
shopt -s nullglob

# Check both destinations and every declared customization before writing anything.
for dest in "${DESTS[@]}"; do
  case $(realpath -m "$dest") in
    "$REPO"|"$REPO"/*)
      echo "error: $dest resolves into this repo" >&2
      exit 1 ;;
  esac
done
for edit in "$REPO"/customizations/*/customization.md; do
  name=$(basename "${edit%/*}")
  if [[ ! -s $REPO/customized/$name/SKILL.md ]]; then
    echo "error: missing customized/$name/SKILL.md; run scripts/build.sh first" >&2
    exit 1
  fi
done

mkdir -p "${DESTS[@]}"
status=0
for file in "$REPO"/skills/*/*/SKILL.md; do
  case ${file#"$REPO"/skills/} in deprecated/*|misc/*|node_modules/*) continue ;; esac
  original=${file%/*}
  name=${original##*/}
  src=$original
  if [[ -f $REPO/customizations/$name/customization.md ]]; then
    src=$REPO/customized/$name
  fi
  for dest in "${DESTS[@]}"; do
    target=$dest/$name
    if [[ -L $target && $target -ef $src ]]; then
      continue
    elif [[ -L $target && $(readlink "$target") == "$original" ]]; then
      ln -sfnT "$src" "$target"
    elif [[ -e $target || -L $target ]]; then
      echo "skipped: $target already exists; inspect it before switching to $src" >&2
      status=1
      continue
    else
      ln -sT "$src" "$target"
    fi
    echo "linked $target -> $src"
  done
done
exit "$status"
