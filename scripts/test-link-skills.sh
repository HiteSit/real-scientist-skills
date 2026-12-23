#!/usr/bin/env bash
# Exercise the real build and both harnesses without touching installed skills.
set -euo pipefail
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export HOME="$work/home"
repo="$work/clone with spaces"
mkdir -p "$repo/scripts" "$repo/skills/engineering" "$repo/skills/in-progress" "$repo/skills/science"
cp scripts/{build,link-skills}.sh "$repo/scripts/"
cp -R customizations "$repo/"
mkdir -p "$repo/skills/productivity"
cp -R skills/productivity/{grilling,grill-me} "$repo/skills/productivity/"
cp -R skills/engineering/{grill-with-docs,domain-modeling,retro,to-spec,to-tickets,implement-spec} "$repo/skills/engineering/"
cp -R skills/in-progress/ea "$repo/skills/in-progress/"
cp -R skills/science/experiment "$repo/skills/science/"
cd "$repo"

fail() { echo "FAIL: $*" >&2; exit 1; }
link() { scripts/link-skills.sh >"$work/log"; }

mkdir -p skills/misc/rare skills/deprecated/retired
touch skills/misc/rare/SKILL.md skills/deprecated/retired/SKILL.md
scripts/build.sh
(
  export HOME="$work/existing"
  pool="$HOME/.agents/skills"
  mkdir -p "$pool/experiment" "$work/other"
  touch "$pool/experiment/keep" "$pool/to-spec"
  ln -s "$work/other" "$pool/ea"
  ln -s "$work/absent" "$pool/to-tickets"
  ln -s "$repo/skills/productivity/grilling" "$pool/grilling"
  if link 2>"$work/error"; then fail 'conflicts not reported'; fi
  [[ ! -L $pool/rare && ! -L $pool/retired ]] || fail 'installed an excluded skill'
  [[ -f $pool/experiment/keep && -f $pool/to-spec ]] || fail 'overwrote user data'
  [[ $pool/ea -ef $work/other && $(readlink "$pool/to-tickets") == "$work/absent" ]] || fail 'replaced a foreign link'
  [[ $pool/grilling -ef customized/grilling ]] || fail 'did not upgrade an original from this clone'
)
mv customized/grilling "$work/unbuilt"
if link 2>"$work/error"; then fail 'missing build silently downgraded'; fi
[[ ! -e $HOME ]] || fail 'partial install before build check'
mv "$work/unbuilt" customized/grilling

if link 2>"$work/error"; then
  link
  for dest in "$HOME"/{.agents,.claude}/skills; do
    for skill in grilling grill-me grill-with-docs ea; do
      [[ $dest/$skill -ef customized/$skill ]] || fail "wrong variant: $dest/$skill"
    done
    [[ $dest/experiment -ef skills/science/experiment ]] || fail "missing science skill"
    for procedure in retro to-spec to-tickets implement-spec; do
      [[ -f $dest/$procedure/SKILL.md ]] || fail "missing $procedure"
    done
    while read -r path; do
      [[ -f $dest/ea/$path ]] || fail "broken procedure path: $path"
    done < <(grep -oE '\.\./[^/`]+/SKILL\.md' "$dest/ea/SKILL.md" || :)
  done
else
  cat "$work/error" >&2
  fail 'clean install'
fi

# A changed procedure must not leave the live links pointing at a half-built tree.
cp -R customized before
printf 'Upstream replaced this procedure.\n' >skills/in-progress/ea/SKILL.md
if scripts/build.sh >"$work/log" 2>&1; then fail 'accepted incompatible upstream'; fi
diff -r before customized
