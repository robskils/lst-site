#!/usr/bin/env python3
"""
make_tours.py - the Tours index, in four languages.

Robin, 30 December 2026: "yes, let's do it", then "lets keep going".

EVERY WORD IS LIFTED OFF THE OLD PAGES and lives in _build/toursindex.json
and _build/l10n/<loc>/toursindex.json: the headline, the standfirst, each
tour's blurb and its four highlights, and the block that sends a longer trip
to Portugal Travel Agency, our sister company - which all four languages
already had.

Three changes, all of them marked:

  - Five tours had whatever photograph was nearest rather than their own.
    Evora was illustrated by the Douro, Templar Portugal by Fatima and the
    Algarve by Cabo da Roca. The library has evora.jpg, tomar.jpg,
    algarve.jpg, arrabida.jpg and sintra-national-palace.jpg, and now each
    card shows the place it names. The two Porto tours still share the Douro,
    because there is no photograph of Porto in the library. The translated
    pages carried the same mismatches and get the same correction.
  - The em dashes are hyphens, as everywhere else on the site.
  - The English page claims its Portuguese, Spanish and French twins, which
    exist at /pt/passeios/, /es/tours/ and /fr/excursions/ and which it never
    mentioned.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = {'': '/tours/', 'pt': '/pt/passeios/', 'es': '/es/tours/', 'fr': '/fr/excursions/'}
HERO = '/images/hero-sintra.jpg'
# A tour that runs over more than one day is the sister company's, and its
# card says so by where its enquiry link goes.
PTA = 'https://portugaltravelagency.com/enquire/'


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def card(c, labels):
    slug, title, dur, blurb, hl, img, enq = c
    # The enquiry link sits outside the card's own link: a link inside a link
    # is not markup, it is a guess at what the browser will do.
    label = labels['enquire']
    return (f'<figure class="mini">'
            f'<a href="{slug}"><div class="mini-img">'
            f'<img src="{img}" alt="{esc(title)}" loading="lazy" decoding="async"></div>'
            f'<span class="lbl">{esc(dur)}</span>'
            f'<h3>{esc(title)}</h3><p>{esc(blurb)}</p></a>'
            f'<p class="mini-hl">{" &middot; ".join(esc(x) for x in hl)}</p>'
            f'<p class="mini-act"><a href="{enq}">{esc(label)}</a></p>'
            f'</figure>')


def page(cfg, loc):
    base = BASE[loc]
    days = [c for c in cfg['cards'] if c[6] != PTA]
    longs = [c for c in cfg['cards'] if c[6] == PTA]

    out = [shell.head(cfg['title'], cfg['meta_desc'], base, HERO,
                      preload=(HERO,), alts=cfg.get('alts') or {}, loc=loc)]
    out.append(shell.header(base, loc))
    out.append('<main id="main">')
    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               f'<h1>{esc(cfg["h1"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(cfg["lede"])}</p></div>'
               '</div></div></section>')
    out.append(f'<figure class="bleed bleed-short"><img src="{HERO}" alt="" '
               'loading="eager" decoding="async" fetchpriority="high" '
               'style="object-position:50% 45%"></figure>')
    out.append('<section class="sect"><div class="wrap"><div class="grid-3 cards">'
               + ''.join(card(c, cfg['labels']) for c in days) + '</div></div></section>')

    # LONGER TRIPS ARE PORTUGAL TRAVEL AGENCY'S. Robin, 28 December 2026: "if
    # people are after multi day tours we should direct them to our sister
    # site." The words and the destination are the old page's, unchanged.
    pta = cfg['pta']
    out.append('<section class="band sect"><div class="wrap"><div class="plate">'
               f'<div class="band-grid"><h2>{esc(pta["h2"])}</h2>'
               f'<div class="band-body"><p>{esc(pta["p"])}</p>'
               f'<div class="actions"><a class="btn btn-light" href="{PTA}" '
               f'rel="noopener">{esc(pta["btn"])}</a></div></div></div></div></div></section>')

    out.append('<section class="sect stone"><div class="wrap"><div class="grid-3 cards">'
               + ''.join(card(c, cfg['labels']) for c in longs) + '</div></div></section>')
    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    for loc in ('', 'pt', 'es', 'fr'):
        where = os.path.join(ROOT, '_build') if not loc \
            else os.path.join(ROOT, '_build', 'l10n', loc)
        cfg = json.load(io.open(os.path.join(where, 'toursindex.json'), encoding='utf-8'))
        out = os.path.join(ROOT, BASE[loc].strip('/'), 'index.html')
        io.open(out, 'w', encoding='utf-8').write(page(cfg, loc))
        print('  ', BASE[loc])


if __name__ == '__main__':
    main()
