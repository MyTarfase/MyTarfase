#!/bin/sh
# Prepare a new local checkout. Never changes an existing directory or publishes.
set -eu
base=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
case "${1:-}" in
  skydiver) rev=d0925500303fc6ab09bc233d2fbd06f8d44f53cf; assets=docs/assets ;;
  tarfase-switch) rev=062bbcf106e236fb605f3c2a78e73bff6c3d3971; assets=docs/images ;;
  *) echo "Use sh prepare.sh skydiver or sh prepare.sh tarfase-switch" >&2; exit 2 ;;
esac
repo=$1
src="$base/$repo"
mkdir "$repo-updated"
cd "$repo-updated"
git init -q
git fetch -q --depth=1 "https://github.com/qbicorn/$repo.git" "$rev"
git checkout -q -b refreshed "$rev"
git apply --check "$src/update.patch"
git apply "$src/update.patch"
if [ "$repo" = skydiver ]; then
  git apply --check "$base/../proof/Skydiver-handoff.patch"
  git apply "$base/../proof/Skydiver-handoff.patch"
fi
cp "$src/cover.png" "$assets/social-preview.png"
cp "$src/cover.png" "$assets/hero.png"
if [ "$repo" = skydiver ]; then cp "$src/hero.jpg" "$assets/hero.jpg"; fi
git diff --check
git status --short
echo "Prepared $PWD. Review the changes before building."
