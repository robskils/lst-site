#!/usr/bin/env python3
"""
make_tour_pages.py - the twelve tour pages, on the group's stylesheet.

Robin, 30 December 2026: "lets keep going".

EVERY WORD IS LIFTED OFF THE OLD PAGES and lives in _build/tours.json: the
headline, the standfirst, the description of the day, what is included, what
is not, the four lines of practical detail and the note about price. All
twelve were written to the same shape, which is why they can be data rather
than twelve files: a page is now that shape filled in.

Two changes, both marked:
  - The em dashes are hyphens, as everywhere else on the site.
  - Each page keeps its Portuguese, Spanish and French twin, which it already
    named and which this generator passes through rather than guessing at.

The practical lines - duration, departure, group size, languages - were a
bulleted list with the label in bold. They are a description list now, which
is what they always were, so the labels line up down the page.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, '_build', 'tours.json')
NAME = 'Lisbon Sintra Tours'


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def sect(i, inner):
    """Paper, stone, paper, stone, so no two sections touch in the same tone."""
    return f'<section class="sect{" stone" if i % 2 else ""}"><div class="wrap">{inner}</div></section>'


def head(title):
    return f'<div class="sect-head"><h2>{esc(title)}</h2></div>'


def li(items):
    return ''.join(f'<li>{x}</li>' for x in items)


def box(title, inner):
    return f'<div class="aside-box"><h2>{esc(title)}</h2>{inner}</div>'


def page(t):
    loc = t.get('loc', '')
    base = t.get('base', '/tours/')
    here = f'{base}{t["slug"]}/'
    inc_h, not_h, know_h, price_h = t.get(
        'heads', ["What's included", "What's not included", 'Good to know', 'Pricing'])
    crumb = {'': ('Tours', '/tours/'), 'pt': ('Passeios', '/pt/passeios/'),
             'es': ('Tours', '/es/tours/'), 'fr': ('Circuits', '/fr/excursions/')}[loc]
    back = {'': ('All tours', '/tours/'), 'pt': ('Todos os passeios', '/pt/passeios/'),
            'es': ('Todos los tours', '/es/tours/'),
            'fr': ('Tous les circuits', '/fr/excursions/')}[loc]

    page_title = t.get('seo_title') or t['title']
    if NAME.lower() not in page_title.lower():
        page_title = f'{page_title} | {NAME}'

    out = [shell.head(esc(page_title), esc(t['meta_desc']), here, t['hero'],
                      preload=(t['hero'],), alts=t.get('alts') or {}, loc=loc)]
    out.append(shell.header(base, loc))
    out.append('<main id="main">')

    out.append('<section class="page-head"><div class="wrap">'
               f'<p class="crumbs"><a href="{crumb[1]}">{esc(crumb[0])}</a></p>'
               '<div class="page-head-grid">'
               f'<h1>{esc(t["title"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(t["stand"])}</p></div>'
               '</div></div></section>')
    out.append(f'<figure class="bleed bleed-short"><img src="{t["hero"]}" alt="" '
               'loading="eager" decoding="async" fetchpriority="high"></figure>')

    out.append(sect(0, f'<div class="narrow prose journal-post">{t["intro"]}</div>'))

    # ONE SECTION, NOT FOUR. Included, not included, the practical lines and
    # the note on price are each a few lines long. Given a band of their own
    # apiece, with a 60px headline over three short items, the page became a
    # scroll of mostly empty paper. They read better side by side, under
    # headings sized for a note rather than for a chapter.
    rows = ''.join(f'<div><dt>{esc(k)}</dt><dd>{v}</dd></div>' for k, v in t['good_to_know'])
    out.append('<section class="sect stone"><div class="wrap cols">'
               '<div class="main">'
               + box(inc_h, f'<ul class="ticks">{li(t["included"])}</ul>')
               + box(not_h, f'<ul class="ticks">{li(t["not_included"])}</ul>')
               + '</div><div class="side">'
               + box(know_h, f'<dl class="facts">{rows}</dl>')
               + box(price_h, f'<div class="prose journal-post">{t["pricing"]}</div>')
               + '</div></div></section>')

    out.append(shell.band(loc, back))
    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    n = 0
    for loc in ('', 'pt', 'es', 'fr'):
        f = (STORE if not loc
             else os.path.join(ROOT, '_build', 'l10n', loc, 'tours.json'))
        if not os.path.exists(f):
            continue
        for t in json.load(io.open(f, encoding='utf-8')):
            folder = os.path.join(ROOT, t.get('base', '/tours/').strip('/'), t['slug'])
            os.makedirs(folder, exist_ok=True)
            io.open(os.path.join(folder, 'index.html'), 'w',
                    encoding='utf-8').write(page(t))
            n += 1
    print(n, 'tour pages written')


if __name__ == '__main__':
    main()
