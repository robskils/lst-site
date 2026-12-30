#!/usr/bin/env python3
"""
make_blog.py - the journal: its index, and all forty posts.

Robin, 30 December 2026: "lets keep going - https://lisbonsintratours.com/blog/
etc."

HOW THE BLOG USED TO WORK, AND WHY IT DOESN'T NOW. Every post was a copy of
one published page with regular expressions punched through its head: title,
description, canonical, five social tags, the structured data, the hreflang
block, then the whole of <main> swapped out. It worked, and it kept the nav
from going stale, but it meant the posts could only ever look like whatever
the skeleton looked like - so the day the rest of the site changed, forty
pages were left behind, and nothing could move them without a new skeleton to
copy from.

The posts are data now. _build/posts.json holds what each one actually is -
title, standfirst, body, date, hero, and the Portuguese, Spanish and French
twins it has - and this file turns that into HTML through the same head(),
header() and footer() as every other page. pull_posts.py's whole job is to
add to that file; the look of a post is no longer any of its business.

Two things fixed on the way through:

  - TWO POSTS WERE NOT ON THE INDEX. santo-antonio-in-lisbon and
    winter-tours-to-sintra were on the web, in the sitemap and findable, but
    the index had no card for them, so a reader browsing the journal could
    not reach either. The index is built from the posts now, so it cannot
    disagree with them again.
  - A POST IS AN ARTICLE. og:type said "website" on all forty.

The body HTML is the admin's own and is written out untouched, outbound links
and all. css/site.css styles it through .journal-post, which is why none of
it carries a class.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, '_build', 'posts.json')
SITE = shell.SITE
NAME = 'Lisbon Sintra Tours'

MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December')

def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


MONTHS_L = {
    '': MONTHS,
    'pt': ('janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho',
           'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'),
    'es': ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio',
           'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'),
    'fr': ('janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
           'août', 'septembre', 'octobre', 'novembre', 'décembre'),
}


def when(iso, loc=''):
    """29 December 2026, or 29 de dezembro de 2026. Each language writes a
    date the way it speaks it."""
    try:
        y, m, d = (int(x) for x in str(iso or '')[:10].split('-'))
    except Exception:
        return ''
    name = MONTHS_L[loc][m - 1]
    if loc in ('pt', 'es'):
        return f'{d} de {name} de {y}'
    if loc == 'fr':
        return f'{d} {name} {y}'
    return f'{d} {name} {y}'


def url(slug):
    return f'/blog/{slug}/'


def load(loc=''):
    where = os.path.join(ROOT, '_build') if not loc \
        else os.path.join(ROOT, '_build', 'l10n', loc)
    posts = json.load(io.open(os.path.join(where, 'posts.json'), encoding='utf-8'))
    # Newest first, which is the order the index wants.
    posts.sort(key=lambda p: (p.get('published_at') or '', p['slug']), reverse=True)
    return posts


def config(loc=''):
    where = os.path.join(ROOT, '_build') if not loc \
        else os.path.join(ROOT, '_build', 'l10n', loc)
    return json.load(io.open(os.path.join(where, 'blogindex.json'), encoding='utf-8'))


def index_page(posts, cfg, loc):
    base = posts[0].get('base', '/blog/') if posts else '/blog/'
    rows = ''
    for i, p in enumerate(posts, 1):
        rows += (f'<li><a href="{base}{p["slug"]}/"><span class="n">{i:02d}</span>'
                 f'<span class="jl-text"><span class="t">{esc(p["title"])}</span>'
                 f'<span class="s">{esc(p["meta_desc"])}</span></span>'
                 f'<span class="when">{esc(when(p.get("published_at"), loc))}</span></a></li>')

    # WHERE WE GO. Each of these places has a page of its own, and on the old
    # index these were the only links some of them had anywhere on the site.
    # They sit under the journal now rather than above it: this is the
    # journal's page, and the posts should lead it.
    cards = ''
    for i, (name, blurb, href) in enumerate(cfg['where'], 1):
        cards += (f'<div class="principle"><span class="num">{i:02d}</span>'
                  f'<h3><a href="{href}">{esc(name)}</a></h3>'
                  f'<p>{esc(blurb)}</p></div>')

    out = [shell.head(esc(cfg['title']), esc(cfg['meta_desc']), base,
                      '/images/hero-sintra.jpg', alts=cfg.get('alts') or {}, loc=loc)]
    out.append(shell.header(base, loc))
    out.append('<main id="main">')
    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               f'<h1>{esc(cfg["h1"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(cfg["lede"])}</p></div>'
               '</div></div></section>')
    out.append(f'<section class="sect"><div class="wrap"><ol class="journal-list">{rows}'
               '</ol></div></section>')
    out.append('<section class="sect stone"><div class="wrap">'
               f'<div class="sect-head"><h2>{esc(cfg["where_h"])}</h2></div>'
               f'<div class="principles">{cards}</div></div></section>')
    out.append(shell.band(loc))
    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def post_page(p, posts):
    loc = p.get('loc', '')
    base = p.get('base', '/blog/')
    i = posts.index(p)
    newer = posts[i - 1] if i > 0 else None       # the list is newest first
    older = posts[i + 1] if i < len(posts) - 1 else None
    prev_l, next_l = {'': ('Previous', 'Next'), 'pt': ('Anterior', 'Seguinte'),
                      'es': ('Anterior', 'Siguiente'),
                      'fr': ('Précédent', 'Suivant')}[loc]
    crumb = {'': ('Journal', '/blog/'), 'pt': ('Diário', '/pt/blog/'),
             'es': ('Revista', '/es/blog/'), 'fr': ('Journal', '/fr/blog/')}[loc]
    more = ''
    if newer or older:
        left = (f'<a class="jm" href="{base}{older["slug"]}/"><span>{prev_l}</span>'
                f'{esc(older["title"])}</a>' if older else '<span></span>')
        right = (f'<a class="jm jm-r" href="{base}{newer["slug"]}/"><span>{next_l}</span>'
                 f'{esc(newer["title"])}</a>' if newer else '<span></span>')
        more = (f'<nav class="journal-more" aria-label="{esc(crumb[0])}">'
                f'{left}{right}</nav>')

    day = str(p.get('published_at') or '')[:10]
    dateline = (f'<p class="muted"><time datetime="{esc(day)}">{esc(when(day, loc))}</time></p>'
                if day else '')
    hero = p.get('hero') or '/images/hero-sintra.jpg'
    here = f'{base}{p["slug"]}/'

    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting',
          'headline': p['title'], 'description': p['meta_desc'],
          'url': SITE + here, 'mainEntityOfPage': SITE + here,
          'image': SITE + hero, 'inLanguage': shell.locales.of(loc)['lang'],
          'author': {'@type': 'Organization', 'name': NAME, 'url': SITE + '/'},
          'publisher': {'@type': 'Organization', 'name': NAME, 'url': SITE + '/'}}
    if day:
        ld['datePublished'] = day
        ld['dateModified'] = day

    # THE HEADLINE AND THE PAGE TITLE ARE NOT ALWAYS THE SAME SENTENCE. Seven
    # posts carry a longer line written for Google - "Lisbon Web Summit Guide"
    # over a page headed "Web Summit 2022" - and the old pages showed one and
    # sent the other. Rewriting the title tag to match the headline would have
    # quietly changed what thirteen live pages say in a search result, so
    # posts.json keeps both and so does this.
    page_title = p.get('seo_title') or p['title']
    if NAME.lower() not in page_title.lower():
        page_title = f'{page_title} | {NAME}'
    head = shell.head(esc(page_title), esc(p['meta_desc']), here, hero,
                      preload=(hero,), alts=p.get('alts') or {}, og_type='article',
                      loc=loc)
    head = head.replace('</head>',
                        '<script type="application/ld+json">'
                        + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>')

    out = [head, shell.header(base, loc), '<main id="main">']
    out.append('<section class="page-head"><div class="wrap">'
               f'<p class="crumbs"><a href="{crumb[1]}">{esc(crumb[0])}</a></p>'
               '<div class="page-head-grid">'
               f'<h1>{esc(p["title"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(p["meta_desc"])}</p>'
               f'{dateline}</div></div></div></section>')
    out.append(f'<figure class="bleed bleed-short"><img src="{hero}" alt="" '
               'loading="eager" decoding="async" fetchpriority="high"></figure>')
    out.append('<section class="sect"><div class="wrap">'
               f'<article class="narrow prose journal-post">{p["body"]}</article>'
               f'<div class="narrow">{more}</div></div></section>')
    out.append(shell.band(loc))
    out.append('</main>')
    out.append(shell.footer(loc))
    return '\n'.join(out)


def main():
    n = 0
    for loc in ('', 'pt', 'es', 'fr'):
        posts = load(loc)
        cfg = config(loc)
        base = posts[0].get('base', '/blog/') if posts else '/blog/'
        io.open(os.path.join(ROOT, base.strip('/'), 'index.html'), 'w',
                encoding='utf-8').write(index_page(posts, cfg, loc))
        for p in posts:
            folder = os.path.join(ROOT, base.strip('/'), p['slug'])
            os.makedirs(folder, exist_ok=True)
            io.open(os.path.join(folder, 'index.html'), 'w',
                    encoding='utf-8').write(post_page(p, posts))
            n += 1
    print(f'four journals and {n} posts written')


if __name__ == '__main__':
    main()
