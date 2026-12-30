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

# The index's own words, kept from the page it replaces.
INDEX_H1 = 'Stories from Portugal.'
INDEX_LEDE = ('A growing collection of guides, recommendations and quiet '
              'observations from our team on the ground.')
INDEX_TITLE = 'Travel Journal - Lisbon Sintra Tours'
INDEX_DESC = ('Stories, guides and insider notes from Lisbon, Sintra and across '
              'Portugal. Hotels, restaurants, hidden gems and travel tips from '
              'our local team.')
INDEX_ALTS = {'pt': '/pt/blog/', 'es': '/es/blog/', 'fr': '/fr/blog/'}

WHERE = [
    ('Sintra',
     'A UNESCO World Heritage Site of fairy-tale palaces, ancient castles, and enchanting gardens set among misty hills - the most magical day trip from Lisbon.',
     '', '/destinations/the-castles-and-palaces-of-sintra/'),
    ('Cabo da Roca',
     'Cabo da Roca, the most westerly point of mainland Europe, is more than just a box to tick. The views are stunning and it is well worth a visit.',
     '', '/destinations/cabo-da-roca/'),
    ('Jerónimos Monastery',
     'The Jerónimos Monastery in Lisbon, a UNESCO World Heritage Site, is a prime example of Manueline architecture. Built in the 16th century, it honors Portugal’s maritime heritage and the Age of Discovery. The monastery houses significant monuments, including the tombs of Vasco da Gama and King Manuel I, making it a must-visit.',
     '', '/destinations/jeronimos-monastery/'),
    ('The Portuguese Riviera',
     'The Portuguese Riviera, stretching from Cascais to Estoril, is known for its stunning coastline, luxurious resorts, and cultural landmarks. This scenic area offers sandy beaches, elegant palaces, and vibrant seaside towns. It’s ideal for surfing, exploring historic sites, and savouring local cuisine, making it a favourite for both relaxation and adventure.',
     '', '/destinations/the-portuguese-riviera/'),
    ('Porto City Guide',
     'Explore Porto, Portugal’s charming northern city, with our ultimate guide. Discover historic landmarks, vibrant neighbourhoods, Port wine cellars, and the best local experiences in this UNESCO World Heritage destination.',
     '', '/destinations/porto/'),
    ('Évora City Guide',
     'Explore Évora, Portugal: a UNESCO World Heritage city brimming with history, stunning architecture, and Alentejo’s rich culture. Discover top attractions, local cuisine, and travel tips in this comprehensive guide.',
     '', '/destinations/evora/'),
    ('Fátima, the Catholic Pilgrimage Site',
     'Fátima, a renowned Catholic pilgrimage site in Portugal, is famous for the 1917 apparitions of the Virgin Mary. Visitors flock to the Sanctuary of Our Lady of Fátima, home to significant religious buildings like the Basilica of Our Lady of the Rosary. The site continues to attract millions seeking spiritual renewal.',
     '', '/destinations/fatima/'),
    ('Lisbon City Guide',
     'Discover Lisbon, Portugal’s vibrant capital, blending rich history, stunning architecture, and culinary delights. Explore top landmarks, hidden gems, and local tips.',
     '', '/destinations/lisbon/'),
    ('Tomar and the Knights Templar',
     'Tomar, a historic city in central Portugal, is famous for its association with the Knights Templar. Founded in the 12th century, the Templars established their headquarters here, building the stunning Convent of Christ. The city played a key role in Portugal’s military history and remains a significant cultural site.',
     '', '/destinations/tomar-and-the-knights-templar/'),
]


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def when(iso):
    """29 December 2026. The site is en-GB and writes dates the way it speaks."""
    try:
        y, m, d = (int(x) for x in str(iso or '')[:10].split('-'))
        return f'{d} {MONTHS[m - 1]} {y}'
    except Exception:
        return ''


def url(slug):
    return f'/blog/{slug}/'


def load():
    with io.open(STORE, encoding='utf-8') as f:
        posts = json.load(f)
    # Newest first, which is the order the index wants.
    posts.sort(key=lambda p: (p.get('published_at') or '', p['slug']), reverse=True)
    return posts


def band(h2, body, actions):
    return ('<section class="band sect"><div class="wrap"><div class="plate">'
            f'<div class="band-grid"><h2>{h2}</h2>'
            f'<div class="band-body"><p>{body}</p>'
            f'<div class="actions">{actions}</div></div></div></div></div></section>')


INVITE = band(
    'Tell us your Portugal - we&#x27;ll compose the journey.',
    'How many of you, when, and what you would like the day to hold. We write '
    'back with an outline and a price.',
    '<a class="btn btn-light" href="/contact/">Plan your journey</a>'
    '<a href="/tours/">View tours</a>')


def index_page(posts):
    rows = ''
    for i, p in enumerate(posts, 1):
        rows += (f'<li><a href="{url(p["slug"])}"><span class="n">{i:02d}</span>'
                 f'<span class="jl-text"><span class="t">{esc(p["title"])}</span>'
                 f'<span class="s">{esc(p["meta_desc"])}</span></span>'
                 f'<span class="when">{esc(when(p.get("published_at")))}</span></a></li>')

    # WHERE WE GO. Nine places, each with a page of its own, and on the old
    # index these were the only links some of them had anywhere on the site.
    # They sit under the journal now rather than above it: this is the
    # journal's page, and the posts should lead it.
    cards = ''
    for i, (name, blurb, _img, href) in enumerate(WHERE, 1):
        cards += (f'<div class="principle"><span class="num">{i:02d}</span>'
                  f'<h3><a href="{href}">{esc(name)}</a></h3>'
                  f'<p>{esc(blurb)}</p></div>')

    out = [shell.head(INDEX_TITLE, INDEX_DESC, '/blog/', '/images/hero-sintra.jpg',
                      alts=INDEX_ALTS)]
    out.append(shell.header('/blog/'))
    out.append('<main id="main">')
    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               f'<h1>{INDEX_H1}</h1>'
               f'<div class="page-aside"><p class="lede">{INDEX_LEDE}</p></div>'
               '</div></div></section>')
    out.append(f'<section class="sect"><div class="wrap"><ol class="journal-list">{rows}'
               '</ol></div></section>')
    out.append('<section class="sect stone"><div class="wrap">'
               '<div class="sect-head"><h2>Where we go.</h2></div>'
               f'<div class="principles">{cards}</div></div></section>')
    out.append(INVITE)
    out.append('</main>')
    out.append(shell.footer())
    return '\n'.join(out)


def post_page(p, posts):
    i = posts.index(p)
    newer = posts[i - 1] if i > 0 else None       # the list is newest first
    older = posts[i + 1] if i < len(posts) - 1 else None
    more = ''
    if newer or older:
        left = (f'<a class="jm" href="{url(older["slug"])}"><span>Previous</span>'
                f'{esc(older["title"])}</a>' if older else '<span></span>')
        right = (f'<a class="jm jm-r" href="{url(newer["slug"])}"><span>Next</span>'
                 f'{esc(newer["title"])}</a>' if newer else '<span></span>')
        more = (f'<nav class="journal-more" aria-label="More from the journal">'
                f'{left}{right}</nav>')

    day = str(p.get('published_at') or '')[:10]
    dateline = (f'<p class="muted"><time datetime="{esc(day)}">{esc(when(day))}</time></p>'
                if day else '')
    hero = p.get('hero') or '/images/hero-sintra.jpg'
    here = url(p['slug'])

    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting',
          'headline': p['title'], 'description': p['meta_desc'],
          'url': SITE + here, 'mainEntityOfPage': SITE + here,
          'image': SITE + hero, 'inLanguage': 'en-GB',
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
                      preload=(hero,), alts=p.get('alts') or {}, og_type='article')
    head = head.replace('</head>',
                        '<script type="application/ld+json">'
                        + json.dumps(ld, ensure_ascii=False) + '</script>\n</head>')

    out = [head, shell.header('/blog/'), '<main id="main">']
    out.append('<section class="page-head"><div class="wrap">'
               '<p class="crumbs"><a href="/blog/">Journal</a></p>'
               '<div class="page-head-grid">'
               f'<h1>{esc(p["title"])}</h1>'
               f'<div class="page-aside"><p class="lede">{esc(p["meta_desc"])}</p>'
               f'{dateline}</div></div></div></section>')
    out.append(f'<figure class="bleed bleed-short"><img src="{hero}" alt="" '
               'loading="eager" decoding="async" fetchpriority="high"></figure>')
    out.append('<section class="sect"><div class="wrap">'
               f'<article class="narrow prose journal-post">{p["body"]}</article>'
               f'<div class="narrow">{more}</div></div></section>')
    out.append(INVITE)
    out.append('</main>')
    out.append(shell.footer())
    return '\n'.join(out)


def main():
    posts = load()
    io.open(os.path.join(ROOT, 'blog', 'index.html'), 'w',
            encoding='utf-8').write(index_page(posts))
    for p in posts:
        folder = os.path.join(ROOT, 'blog', p['slug'])
        os.makedirs(folder, exist_ok=True)
        io.open(os.path.join(folder, 'index.html'), 'w',
                encoding='utf-8').write(post_page(p, posts))
    print(f'blog/index.html and {len(posts)} posts written')


if __name__ == '__main__':
    main()
