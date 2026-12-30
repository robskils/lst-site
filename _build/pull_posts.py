#!/usr/bin/env python3
"""
pull_posts.py - the bridge between the CRM's blog queue and this site.

Robin asked for posts that publish themselves twice a week: "push one live
twice a week, automated. Optimised to hell. So even if I forget about it, it
keeps happening."

The CRM holds the queue, writes the next post every Tuesday and Friday
morning, and serves what it has written at /api/blog-feed. Nothing then
carried it the last step, because this site is static HTML committed to a repo
and the worker has no way to commit. This is that last step, and it runs in
GitHub Actions rather than in the worker, because Actions is the thing that is
allowed to push.

WHAT IT DOES NOW, AND WHAT IT USED TO DO. It used to write the HTML itself:
a published page copied, regular expressions punched through its head, <main>
swapped out, and a card spliced into the index. That tied the look of every
post to whichever page happened to be the skeleton, so when the rest of the
site moved on, forty posts could not follow.

So this only fetches. What it fetched goes in _build/posts.json, and
make_blog.py turns that into the index and the post pages through the same
head(), header() and footer() as every other page on the site. How a post
looks is no longer any of this file's business.

It never removes a post, and it never overwrites the text of one it already
has. A page that has been published has been linked, indexed and perhaps sent
to somebody; changing or withdrawing it is a decision, not a side effect of a
flag moving in the admin. posts.json is in git, so doing either deliberately
is one edit away.

Run it anywhere:  python3 _build/pull_posts.py
Point it elsewhere for a dry run:  BLOG_FEED=file:///tmp/fixture.json
"""

import json
import os
import re
import sys
import urllib.request

# Overridable so the generator can be exercised against a fixture before it
# is ever let loose on the live queue.
FEED = os.environ.get("BLOG_FEED", "https://lst-pp-admin.rls-6d4.workers.dev/api/blog-feed")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, "_build", "posts.json")

# A hero that does not argue with the post. There is no photograph of a coach
# on this site - the only vehicle image is a seven-seat V-Class, which is the
# wrong picture for a piece about moving fifty people - so a post gets a
# landscape until there is a real one. Replace these the day after the shoot.
HEROES = [
    ("sintra", "/images/sintra-pena-palace.jpg"),
    ("pena", "/images/sintra-pena-palace.jpg"),
    ("regaleira", "/images/sintra-quinta-regaleira.jpg"),
    ("lisbon", "/images/lisbon-tram.jpg"),
    ("belem", "/images/pastel.jpg"),
    ("fatima", "/images/fatima.jpg"),
    ("evora", "/images/evora.jpg"),
    ("cascais", "/images/cabo-da-roca.jpg"),
    ("wedding", "/images/sintra-monserrate.jpg"),
]
HERO_DEFAULT = "/images/hero-sintra.jpg"


def hero_for(title: str) -> str:
    t = (title or "").lower()
    for word, img in HEROES:
        if word in t:
            return img
    return HERO_DEFAULT


def first_paragraph(html: str) -> str:
    """The standfirst, taken from the post's own opening when the admin
    supplied no description of its own."""
    m = re.search(r"<p>(.*?)</p>", html or "", re.S)
    text = re.sub(r"<[^>]+>", "", m.group(1)) if m else ""
    return re.sub(r"\s+", " ", text).strip()[:240]


def fetch():
    req = urllib.request.Request(FEED, headers={"User-Agent": "lst-site-build"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8")).get("posts", [])


def load():
    try:
        with open(STORE, encoding="utf-8") as f:
            got = json.load(f)
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"posts.json is unreadable ({e}); refusing to overwrite it", file=sys.stderr)
        raise SystemExit(1)
    return got if isinstance(got, list) else []


def main() -> int:
    try:
        posts = fetch()
    except Exception as e:
        print(f"could not read the feed: {e}", file=sys.stderr)
        return 1

    have = {p["slug"]: p for p in load() if isinstance(p, dict) and p.get("slug")}
    added = []

    for p in posts:
        slug = (p.get("slug") or "").strip()
        if not slug or not p.get("title") or not p.get("body"):
            continue
        if slug in have:
            continue                     # already published; the copy here wins
        title = p["title"]
        have[slug] = {
            "slug": slug,
            "title": title,
            "meta_desc": (p.get("meta_desc") or "").strip() or first_paragraph(p.get("body")),
            "body": p["body"],
            "published_at": (p.get("published_at") or "")[:10],
            "hero": hero_for(title),
            # A new post exists in English only. Claiming a Portuguese version
            # that is not there would send Google to a 404.
            "alts": {},
        }
        added.append(slug)

    # Newest first, which is the order the index wants and the order a human
    # reading the diff expects. Slug breaks a tie so the file is stable.
    out = sorted(have.values(),
                 key=lambda p: (p.get("published_at") or "", p["slug"]),
                 reverse=True)

    with open(STORE, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")

    for s in added:
        print(f"  + {s}")
    print(f"{len(out)} posts on file, {len(added)} new")
    return 0


if __name__ == "__main__":
    sys.exit(main())
