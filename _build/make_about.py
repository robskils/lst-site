#!/usr/bin/env python3
"""
make_about.py - the About page, in four languages.

Robin, 29 December 2026: "This page still has the old look and feel."
Then, 30 December: "lets keep going."

EVERY WORD IS LIFTED OFF THE OLD PAGES and lives in _build/about.json and
_build/l10n/<loc>/about.json. The English one is the page Robin rewrote for
groups; the three translated ones are the older story of a small house and a
quiet craft, which is what those pages have always said, and saying something
else in three languages is not a thing to do without being asked.

The eyebrows ("Our Story", "The House", "Our Promise", "Begin") are gone,
because the stylesheet has no eyebrow: a section is introduced by its own
heading.

The English page alone carries the four cards on how a group day works, and
only because the pages they point at are English only.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re

import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = {'': '/about/', 'pt': '/pt/sobre-nos/', 'es': '/es/sobre-nosotros/',
        'fr': '/fr/a-propos/'}


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def rich(s):
    """A sentence as its page held it, inline <strong> and all. The English
    story has one; the translated ones have none, and nothing in those stores
    carries a tag or an ampersand. Only a bare ampersand needs fixing."""
    return re.sub(r'&(?!#?\w+;)', '&amp;', str(s or ''))


def img(src, alt, pos='50% 50%', eager=False):
    load = ('eager" decoding="async" fetchpriority="high' if eager
            else 'lazy" decoding="async')
    return (f'<img src="{src}" alt="{alt}" loading="{load}" '
            f'style="object-position:{pos}">')


def page(cfg, loc):
    here = PATH[loc]
    hero = cfg['hero']
    out = [shell.head(cfg['title'], cfg['meta_desc'], here, hero,
                      preload=(hero,), alts=cfg.get('alts') or {}, loc=loc)]
    out.append(shell.header(here, loc))
    out.append('<main id="main">')

    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               f'<h1>{esc(cfg["h1"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(cfg["lede"])}</p></div>'
               '</div></div></section>')

    plate = cfg.get('plate')
    cap = ('<figcaption class="wrap plate">'
           + ''.join(f'<span>{esc(x)}</span>' for x in plate) + '</figcaption>') if plate else ''
    out.append('<figure class="bleed bleed-short">'
               + img(hero, esc(cfg.get('hero_alt', '')), eager=True) + cap + '</figure>')

    story = cfg['story']
    rest = ''.join(f'<p style="margin-top:28px">{rich(p)}</p>' for p in story['paras'][1:])
    out.append('<section class="sect"><div class="wrap">'
               f'<div class="sect-head"><h2>{esc(story["h2"])}</h2></div>'
               '<div class="statement"><div>'
               f'<p class="big">{rich(story["paras"][0])}</p>{rest}'
               '</div></div></div></section>')

    pr = cfg['promise']
    ticks = ''.join(f'<li>{rich(t)}</li>' for t in pr['items'])
    out.append('<section class="sect stone"><div class="wrap pair flip">'
               f'<figure class="pair-img">{img(pr["img"], esc(pr.get("img_alt", "")), "50% 100%")}</figure>'
               f'<div class="pair-body"><h2>{esc(pr["h2"])}</h2>'
               f'<ul class="ticks">{ticks}</ul></div></div></section>')

    steps = cfg.get('steps')
    if steps:
        cards = ''.join(
            f'<div class="principle"><span class="num">{i:02d}</span>'
            f'<h3><a href="{href}">{esc(title)}</a></h3><p>{esc(body)}</p></div>'
            for i, (href, title, body) in enumerate(steps['items'], 1))
        out.append('<section class="sect"><div class="wrap">'
                   f'<div class="sect-head"><h2>{esc(steps["h2"])}</h2></div>'
                   f'<div class="principles">{cards}</div></div></section>')

    b = cfg['band']
    out.append('<section class="band sect"><div class="wrap"><div class="plate">'
               f'<div class="band-grid"><h2>{esc(b["h2"])}</h2>'
               '<div class="band-body"><div class="actions">'
               f'<a class="btn btn-light" href="{b["btn"][1]}">{esc(b["btn"][0])}</a>'
               f'<a href="mailto:{shell.EMAIL}">{shell.EMAIL}</a>'
               '</div></div></div></div></div></section>')

    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    for loc in ('', 'pt', 'es', 'fr'):
        where = os.path.join(ROOT, '_build') if not loc \
            else os.path.join(ROOT, '_build', 'l10n', loc)
        cfg = json.load(io.open(os.path.join(where, 'about.json'), encoding='utf-8'))
        io.open(os.path.join(ROOT, PATH[loc].strip('/'), 'index.html'), 'w',
                encoding='utf-8').write(page(cfg, loc))
        print('  ', PATH[loc])


if __name__ == '__main__':
    main()
