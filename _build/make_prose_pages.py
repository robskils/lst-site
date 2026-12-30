#!/usr/bin/env python3
"""
make_prose_pages.py - every page that is a headline, a photograph and a long
piece of writing: the sixteen destinations, and the thirteen service and
subject pages that sit at the top level.

Robin, 30 December 2026: "lets keep going".

EVERY WORD IS LIFTED OFF THE OLD PAGES. _build/places.json holds the
destinations, _build/pages.json the rest, and the two are the same shape, so
one generator renders both. Unlike the twelve tour pages, which were all
written to one pattern, these are free-form - five hundred words on Obidos,
five thousand on the palaces of Sintra, a privacy policy - so the body is
passed through as written and css/site.css styles it through .journal-post,
which is why none of it carries a class.

Changes, all of them marked:
  - A heading is a heading. Two pages wrapped every h2 in <strong>, which in
    a serif display face only doubles its weight.
  - The em dashes are hyphens, as everywhere else on the site.
  - Each page keeps the Portuguese, Spanish and French twin it already named.
  - Where a title tag says something genuinely different from the headline,
    both are kept, so no live page changes what it says in a search result.
  - The privacy policy does not end with an invitation to book a tour.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORES = ('places.json', 'pages.json')
NAME = 'Lisbon Sintra Tours'


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def page(p):
    here = p['path']
    page_title = p.get('seo_title') or p['title']
    if NAME.lower() not in page_title.lower():
        page_title = f'{page_title} | {NAME}'
    hero = p.get('hero') or '/images/hero-sintra.jpg'

    loc = p.get('loc', '')
    out = [shell.head(esc(page_title), esc(p['meta_desc']), here, hero,
                      preload=(hero,), alts=p.get('alts') or {}, loc=loc)]
    out.append(shell.header(p.get('nav', ''), loc))
    out.append('<main id="main">')

    crumb = p.get('crumb')
    crumbs = (f'<p class="crumbs"><a href="{crumb[1]}">{esc(crumb[0])}</a></p>'
              if crumb else '')
    lede = f'<p class="lede">{esc(p["stand"])}</p>' if p.get('stand') else ''
    out.append('<section class="page-head"><div class="wrap">' + crumbs
               + '<div class="page-head-grid">'
               f'<h1>{esc(p["title"])}</h1>'
               f'<div class="page-aside">{lede}</div>'
               '</div></div></section>')
    out.append(f'<figure class="bleed bleed-short"><img src="{hero}" alt="" '
               'loading="eager" decoding="async" fetchpriority="high"></figure>')
    out.append('<section class="sect"><div class="wrap">'
               f'<article class="narrow prose journal-post">{p["body"]}</article>'
               '</div></section>')

    if p.get('band', True):
        back = p.get('back')
        out.append(shell.band(loc, back and (back[0], back[1])))

    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    n = 0
    for loc in ('', 'pt', 'es', 'fr'):
        where = os.path.join(ROOT, '_build') if not loc \
            else os.path.join(ROOT, '_build', 'l10n', loc)
        for store in STORES:
            f = os.path.join(where, store)
            if not os.path.exists(f):
                continue
            for p in json.load(io.open(f, encoding='utf-8')):
                folder = os.path.join(ROOT, p['path'].strip('/'))
                os.makedirs(folder, exist_ok=True)
                io.open(os.path.join(folder, 'index.html'), 'w',
                        encoding='utf-8').write(page(p))
                n += 1
    print(n, 'pages written')


if __name__ == '__main__':
    main()
