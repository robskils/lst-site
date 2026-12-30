#!/usr/bin/env python3
"""
make_destinations.py - the Destinations index, in four languages.

EVERY WORD IS LIFTED OFF THE OLD PAGE: the headline, the standfirst, and each
destination's label and sentence. Two changes, both marked:

  - SEVEN DESTINATIONS HAD A PAGE AND THE INDEX DID NOT LINK TO IT. The
    Algarve, Coimbra, Obidos, Tomar, Nazare, Evora and Arrabida all have a
    page of their own under /destinations/, and the index sent all seven to
    the contact form instead. A page nothing links to earns nothing, and a
    reader who wanted to read about Evora was handed an enquiry form. The
    Portuguese, Spanish and French indexes had it too, and are relinked the
    same way.
  - The em dashes are hyphens, as everywhere else on the site.
"""
import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE = {'': '/destinations/', 'pt': '/pt/destinos/', 'es': '/es/destinos/',
        'fr': '/fr/destinations/'}
HERO = '/images/cabo-da-roca.jpg'


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def card(c):
    name, label, blurb, img, href = c
    lbl = f'<span class="lbl">{esc(label)}</span>' if label else ''
    return (f'<figure class="occ"><a href="{href}">'
            f'<div class="occ-img"><img src="{img}" alt="{esc(name)}" loading="lazy" '
            f'decoding="async"></div>'
            f'{lbl}<h3>{esc(name)}</h3><p>{esc(blurb)}</p></a></figure>')


def page(cfg, loc):
    base = BASE[loc]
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
               'style="object-position:50% 50%"></figure>')
    out.append('<section class="sect"><div class="wrap"><div class="grid-3 cards">'
               + ''.join(card(c) for c in cfg['cards']) + '</div></div></section>')
    out.append(shell.band(loc))
    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    for loc in ('', 'pt', 'es', 'fr'):
        where = os.path.join(ROOT, '_build') if not loc \
            else os.path.join(ROOT, '_build', 'l10n', loc)
        cfg = json.load(io.open(os.path.join(where, 'destindex.json'), encoding='utf-8'))
        io.open(os.path.join(ROOT, BASE[loc].strip('/'), 'index.html'), 'w',
                encoding='utf-8').write(page(cfg, loc))
        print('  ', BASE[loc])


if __name__ == '__main__':
    main()
