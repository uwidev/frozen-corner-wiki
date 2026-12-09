#!/bin/sh
# Publish the wiki: merge dev into prod, rebuild docs/, push, return to dev.
#
# Usage:
#   tools/publish.sh [--allow-drift]
#
# Run it from the dev branch with a clean tree. It refuses to publish when the
# build has a broken wikilink, and stops on a version warning unless
# --allow-drift (or WIKI_ALLOW_VERSION_DRIFT=1) acknowledges that the published
# pin is deliberately ahead of the server repo's prod line.
#
# Set WIKI_STRICT_COVERAGE=1 to also refuse when tools/mod-coverage.py reports
# a mod that is neither in an article, in mods.md, nor on the ignore list.
set -eu

cd "$(dirname "$0")/.." || exit 1

die() { printf '\npublish: %s\n' "$*" >&2; exit 1; }

usage() {
  cat <<'EOF'
usage: tools/publish.sh [--allow-drift]

Merge dev into prod, rebuild docs/, push, and return to dev.
  --allow-drift   publish even when VERSIONS disagrees with the server repo's
                  prod branch; expected when the pin is one step ahead before a cut
EOF
}

ALLOW_DRIFT=${WIKI_ALLOW_VERSION_DRIFT:-0}
DRIFT_LABEL=WIKI_ALLOW_VERSION_DRIFT=1

while [ $# -gt 0 ]; do
  case "$1" in
    --allow-drift)
      ALLOW_DRIFT=1
      DRIFT_LABEL=--allow-drift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf 'publish: unknown option %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
  shift
done

# A version warning means VERSIONS and the server repo's prod disagree. That is
# usually drift to fix. It is expected while the published pin is one step ahead
# of the server's prod line, which is what --allow-drift acknowledges.
version_gate() {
  if printf '%s\n' "$1" | grep -q 'warning:'; then
    printf '%s\n' "$1" | grep 'warning:' | sed 's/^/   /'
    if [ "$ALLOW_DRIFT" != "1" ]; then
      die "version warning; fix VERSIONS, or pass --allow-drift when the pin is deliberately ahead of the server's prod"
    fi
    printf '   acknowledged with %s\n' "$DRIFT_LABEL"
  fi
}

[ "$(git rev-parse --abbrev-ref HEAD)" = "dev" ] || die "run this from the dev branch"
[ -z "$(git status --porcelain)" ] || die "working tree is dirty; commit or stash first"

printf '== building preview\n'
build=$(python3 build.py --clean 2>&1) || die "build failed"
printf '%s\n' "$build" | sed 's/^/   /'
printf '%s\n' "$build" | grep -q ', 0 broken' || die "the build reports broken wikilinks"
version_gate "$build"

printf '== mod coverage\n'
python3 tools/mod-coverage.py | sed 's/^/   /'
if [ "${WIKI_STRICT_COVERAGE:-0}" = "1" ]; then
  python3 tools/mod-coverage.py --strict >/dev/null || die "untriaged mods; update mods.md or tools/coverage-ignore.txt"
fi

git merge-base --is-ancestor prod dev || die "prod has commits dev does not; merge prod into dev first"

printf '== merging dev into prod\n'
git switch prod
git -c commit.gpgsign=false merge --no-ff dev -m "Publish wiki from dev"

printf '== rebuilding docs/\n'
build=$(python3 build.py --out docs --clean 2>&1) || die "docs build failed (now on prod)"
printf '%s\n' "$build" | sed 's/^/   /'
printf '%s\n' "$build" | grep -q ', 0 broken' || die "the docs build reports broken wikilinks (now on prod)"
version_gate "$build"

git add -A docs
if git diff --cached --quiet; then
  printf '== docs unchanged\n'
else
  git -c commit.gpgsign=false commit -q -m "Rebuild published site"
fi

printf '== pushing prod\n'
GIT_SSH_COMMAND='ssh -F /home/timmy/.ssh/config' git push origin prod

printf '== returning to dev\n'
git switch dev
git merge --ff-only prod >/dev/null
printf '\npublished: https://uwidev.github.io/frozen-corner-wiki/\n'
printf 'check the live page in a minute; Pages can lag or fail while the push succeeds\n'
