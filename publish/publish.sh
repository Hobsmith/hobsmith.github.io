#!/bin/sh
# Puts the site online, as it is committed: checks it, builds it with Zola and pushes the pages to the branch `gh-pages`, which GitHub serves.
# For a person: no agent runs this. `--try` does all but the push.
set -eu
cd "$(git rev-parse --show-toplevel)"
[ -z "$(git status --porcelain)" ] || { echo "There are changes that are not committed."; exit 1; }
python3 hobsmith/checks/pages.py
out=$(mktemp -d); trap 'rm -rf "$out"' EXIT
zola --root site build --output-dir "$out/site" --force > /dev/null
cp site/static/CNAME "$out/site/CNAME"; touch "$out/site/.nojekyll"
# The sheet of all parts is for the designers.
rm -rf "$out/site/specimen"
python3 -c 'import re, sys; p = sys.argv[1]; t = open(p).read(); open(p, "w").write(re.sub(r"\s*<url>\s*<loc>[^<]*/specimen/</loc>.*?</url>", "", t, flags=re.S))' "$out/site/sitemap.xml"
from=$(git rev-parse --short HEAD); to=$(git remote get-url origin)
# On top of what is there, if anything is: nothing is overwritten, and every state of the site stays in the history of the branch.
git init -q -b gh-pages "$out/repo"; cd "$out/repo"
if git fetch -q "$to" gh-pages 2> /dev/null; then git reset -q --soft FETCH_HEAD; fi
cp -r "$out/site/." .; git add -A
if git diff --cached --quiet; then echo "Nothing is new."; exit; fi
git -c user.name=Hobsmith -c user.email=hobsmith@localhost commit -q -m "The site as of $from"
find . -name '*.html' -not -path './.git/*' | sort
if [ "${1:-}" = --try ]; then echo "Tried only; nothing was pushed."; exit; fi
git push -q "$to" gh-pages
echo "Pushed. https://$(cat CNAME) shows it in a minute or two."
