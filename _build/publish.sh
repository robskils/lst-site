#!/usr/bin/env bash
# Pull anything the CRM has written, rebuild the journal, commit the pages.
#
# All the thinking lives here rather than in the workflow file, so the
# workflow itself stays short enough to be created in one go in the GitHub
# editor without anything getting lost in a paste.
#
# Two steps since 30 December 2026: pull_posts.py only fetches, into
# _build/posts.json, and make_blog.py renders the index and every post from
# that file through the site's own shell. Running the build every time, not
# only when a post arrives, means an edit to the template or the stylesheet
# reaches the whole journal on the next run.
set -euo pipefail

python3 _build/pull_posts.py
python3 _build/make_blog.py

if [ -z "$(git status --porcelain)" ]; then
  echo "Nothing new to publish."
  exit 0
fi

git config user.name  "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add blog _build/posts.json
NEW=$(git diff --cached --name-only --diff-filter=A -- 'blog/*/index.html' | wc -l | tr -d ' ')
if [ "$NEW" -gt 0 ]; then
  git commit -m "Publish ${NEW} blog post(s) from the queue"
else
  git commit -m "Rebuild the journal"
fi
git push
