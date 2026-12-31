#!/usr/bin/env python3
"""
langmenu.py - the language menu in the header.

Robin, 31 December 2026: "a very nice drop-down well-designed language
switcher in the header of LST, LTG, PP, and PTA". The markup, the block of
css/site.css headed "language menu" and the block of the same name in the
site's script are the same on every site in the group: change one, change all.

Every link is written into the page. The switcher LST had until December 2026
worked its links out in the browser by swapping /fr/ for /es/ and keeping the
French page name, and 505 addresses that never existed ended up with Google.
So: a link here is either the page's real twin or, where there is none, the
nearest real page in that language. Never a guess.
"""

NAMES = {'en': 'English', 'pt': 'Português', 'es': 'Español', 'fr': 'Français', 'de': 'Deutsch'}
WORD = {'en': 'Language', 'pt': 'Idioma', 'es': 'Idioma', 'fr': 'Langue', 'de': 'Sprache'}


def _links(cur, hrefs, tags):
    for k, href in hrefs.items():
        tag = (tags or {}).get(k, k)
        here = ' aria-current="true"' if k == cur else ''
        yield f'<a href="{href}" lang="{tag}" hreflang="{tag}"{here}>{NAMES[k]}</a>'


def dropdown(cur, hrefs, tags=None):
    """hrefs: {'en': '/about/', 'pt': '/pt/sobre-nos/', ...} in menu order."""
    items = ''.join(f'<li>{a}</li>' for a in _links(cur, hrefs, tags))
    return (f'<details class="lang"><summary aria-label="{WORD[cur]}: {NAMES[cur]}">'
            f'<span>{cur.upper()}</span><svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.25 6 6.25 11 1.25"/></svg>'
            f'</summary><ul>{items}</ul></details>')
