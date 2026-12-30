#!/usr/bin/env python3
"""
make_place_pages.py - the sixteen destination pages, on the group's stylesheet.

Robin, 30 December 2026: "lets keep going".

EVERY WORD IS LIFTED OFF THE OLD PAGES and lives in _build/places.json.
Unlike the tour pages, these are free-form: some are five hundred words on a
town, one is five thousand on the palaces of Sintra. So the body is passed
through as it was written and css/site.css styles it through .journal-post,
the same way it styles a journal entry - which is why none of it carries a
class.

Three changes, all marked:
  - A heading is a heading. Two of these pages had every h2 wrapped in
    <strong>, which in a serif display face only doubled its weight.
  - The em dashes are hyphens, as everywhere else on the site.
  - Where a page's title tag says something genuinely different from its
    headline, both are kept, so no live page changes what it says in a search
    result.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, '_build', 'places.json')
NAME = 'Lisbon Sintra Tours'


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def page(p):
    here = f'/destinations/{p["slug"]}/'
    page_title = p.get('seo_title') or p['title']
    if NAME.lower() not in page_title.lower():
        page_title = f'{page_title} | {NAME}'

    out = [shell.head(esc(page_title), esc(p['meta_desc']), here, p['hero'],
                      preload=(p['hero'],), alts=p.get('alts') or {})]
    out.append(shell.header('/destinations/'))
    out.append('<main id="main">')
    out.append('<section class="page-head"><div class="wrap">'
               '<p class="crumbs"><a href="/destinations/">Destinations</a></p>'
               '<div class="page-head-grid">'
               f'<h1>{esc(p["title"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(p["stand"])}</p></div>'
               '</div></div></section>')
    out.append(f'<figure class="bleed bleed-short"><img src="{p["hero"]}" alt="" '
               'loading="eager" decoding="async" fetchpriority="high"></figure>')
    out.append('<section class="sect"><div class="wrap">'
               f'<article class="narrow prose journal-post">{p["body"]}</article>'
               '</div></section>')
    out.append('<section class="band sect"><div class="wrap"><div class="plate">'
               '<div class="band-grid"><h2>Tell us your Portugal - we&#x27;ll compose the journey.</h2>'
               '<div class="band-body"><p>How many of you, when, and what you would like the day '
               'to hold. We write back with an outline and a price.</p>'
               '<div class="actions"><a class="btn btn-light" href="/contact/">Plan your journey</a>'
               '<a href="/destinations/">All destinations</a></div></div></div></div></div></section>')
    out.append('</main>')
    out.append(shell.footer())
    return '\n'.join(out)


def main():
    places = json.load(io.open(STORE, encoding='utf-8'))
    for p in places:
        folder = os.path.join(ROOT, 'destinations', p['slug'])
        os.makedirs(folder, exist_ok=True)
        io.open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8').write(page(p))
    print(len(places), 'destination pages written')


if __name__ == '__main__':
    main()
