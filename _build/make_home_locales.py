#!/usr/bin/env python3
"""
make_home_locales.py - the Portuguese, Spanish and French home pages.

Robin, 30 December 2026: "lets keep going".

The English home page is make_home.py and is a different page: Robin rewrote
it around large groups, Google reviews and a form at the foot. These three
keep the page they have always been - a welcome, three journeys, six places,
the experience, and a guest's letter - moved onto css/site.css. Every word is
off the old page and lives in _build/l10n/<loc>/home.json.

Four things were mended, and nothing else:

  - THE CARD NAMES WERE HALF ENGLISH. The Spanish and French pages headed the
    first journey "Romanticist Sintra", and all three headed the third
    "Fatima & Central Portugal", while each language's own tours index had
    the name translated. The index's name is used.
  - THE SIX PLACES ALL LINKED TO THE INDEX. Five of them have a page of their
    own in each language, so five now go to it.
  - "nos composemos a viagem" in the closing line is "nos compomos a viagem".
    The verb is compor, and the Portuguese page had it wrong in the one
    sentence it ends on. (It is in locales.py, with the rest of the shell.)
  - The em dashes are hyphens, as everywhere else on the site.

NOT HERE, AND DELIBERATELY: the Google reviews and the enquiry form that the
English page carries. The reviews are three English paragraphs and the rating
line is English prose, and the form would need a heading no translated page
has. Robin to say if he wants either translated.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROMAN = ('I', 'II', 'III', 'IV', 'V', 'VI')


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def img(src, alt='', pos='50% 50%', eager=False):
    load = ('eager" decoding="async" fetchpriority="high' if eager
            else 'lazy" decoding="async')
    return (f'<img src="{src}" alt="{alt}" loading="{load}" '
            f'style="object-position:{pos}">')


def page(cfg, loc):
    t = shell.locales.of(loc)
    hero = cfg['hero_img']
    tours_href = cfg['buttons'][0][1]

    out = [shell.head(esc(cfg['title']), esc(cfg['meta_desc']), f'/{loc}/', hero,
                      preload=(hero,), alts=cfg.get('alts') or {}, loc=loc)]
    out.append(shell.header(f'/{loc}/', loc))
    out.append('<main id="main">')

    acts = ''.join(
        f'<a class="btn{"" if i == 0 else " btn-line"}" href="{href}">{esc(label)}</a>'
        for i, (label, href) in enumerate(cfg['buttons']))
    out.append('<section class="hero"><div class="wrap hero-grid">'
               f'<h1>{esc(cfg["h1"])}</h1><div class="hero-aside">'
               f'<p>{esc(cfg["lede"])}</p>'
               f'<div class="actions">{acts}</div>'
               '</div></div></section>')
    facts = ' &middot; '.join(esc(f) for f in cfg['facts'])
    out.append(f'<figure class="bleed">{img(hero, "", "50% 45%", eager=True)}'
               f'<figcaption class="wrap plate"><span>{facts}</span></figcaption></figure>')

    paras = ''.join(f'<p style="margin-top:28px">{esc(p)}</p>' for p in cfg['paras'][1:])
    out.append('<section class="sect"><div class="wrap">'
               f'<div class="sect-head"><h2>{esc(cfg["h2s"][0])}</h2></div>'
               f'<div class="statement"><div><p class="big">{esc(cfg["paras"][0])}</p>'
               f'{paras}</div></div></div></section>')

    cards = ''.join(
        f'<div class="principle"><span class="num">{ROMAN[i]}</span>'
        f'<h3><a href="{href}">{esc(title)}</a></h3><p>{esc(blurb)}</p></div>'
        for i, (title, blurb, href) in enumerate(cfg['tours']))
    out.append('<section class="sect stone"><div class="wrap">'
               f'<div class="sect-head"><h2>{esc(cfg["h2s"][1])}</h2></div>'
               f'<div class="principles">{cards}</div>'
               f'<div class="actions" style="margin-top:36px">'
               f'<a class="btn btn-line" href="{tours_href}">{esc(cfg["more"])}</a>'
               '</div></div></section>')

    occ = ''.join(
        f'<figure class="occ"><a href="{href}"><div class="occ-img">{img(src)}</div>'
        f'<span class="lbl">{esc(label)}</span><h3>{esc(name)}</h3></a></figure>'
        for name, label, src, href in cfg['dests'])
    out.append('<section class="sect"><div class="wrap">'
               f'<div class="sect-head"><h2>{esc(cfg["h2s"][2])}</h2></div>'
               f'<div class="grid-3">{occ}</div></div></section>')

    ticks = ''.join(f'<li>{esc(x)}</li>' for x in cfg['ticks'])
    out.append('<section class="sect stone"><div class="wrap pair flip">'
               f'<figure class="pair-img">{img("/images/transport.jpg")}</figure>'
               f'<div class="pair-body"><h2>{esc(cfg["h2s"][3])}</h2>'
               f'<ul class="ticks">{ticks}</ul></div></div></section>')

    if cfg.get('quote'):
        out.append('<section class="sect"><div class="wrap statement"><div>'
                   f'<p class="big">{esc(cfg["quote"])}</p>'
                   f'<p class="muted" style="margin-top:24px">{esc(cfg["quote_by"])}</p>'
                   '</div></div></section>')

    out.append(shell.band(loc))
    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    for loc in ('pt', 'es', 'fr'):
        cfg = json.load(io.open(os.path.join(ROOT, '_build', 'l10n', loc, 'home.json'),
                                encoding='utf-8'))
        io.open(os.path.join(ROOT, loc, 'index.html'), 'w',
                encoding='utf-8').write(page(cfg, loc))
        print(f'   /{loc}/')


if __name__ == '__main__':
    main()
