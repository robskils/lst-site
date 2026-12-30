#!/usr/bin/env python3
"""
make_landing.py - the large-group landing pages.

Robin, 16 November 2026: "let's add the missing landing pages you mention.
And let's redesign the homepage a bit, to give more emphasis on the links to
those pages, and the emphasis on large group stuff."

WHY THESE PAGES EXIST. The business changed: groups of seven and up, anything
smaller handed to a guide. The site still sold "private, unhurried journeys"
to couples and said, on the About page, "never a coach" - which is now the
opposite of the job. Somebody searching for a coach for forty wedding guests
found nothing here that spoke to them.

WHY THEY ARE WRITTEN LIKE THIS. There are no photographs of a large group:
the only vehicle picture on the site is a seven-seat V-Class, which is the
wrong image for fifty people, and the shoot that would fix it may not happen.
So these pages earn their place on what they KNOW - the road up to Pena will
not take a full-size coach, every vehicle needs its own guide, the cost steps
rather than creeps - and they draw it rather than photograph it. Diagrams,
inline, in the site's own colours.

HOW IT BUILDS. The head, the nav and the footer are lifted from a page that
is already live, so they cannot go stale here. Only <main> is written.

ONE RULE WHEN EDITING THIS. The site's Tailwind is COMPILED - css/lst.css is
a finished stylesheet, not a runtime. A class nobody has used before does not
exist, and silently does nothing: h-[62vh] on the hero left a section with no
height at all, which looked like a broken image rather than a missing class.
Use classes that already appear elsewhere on the site, or inline the style.
"""

import os, sys, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outlinks
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://lisbonsintratours.com"


def esc(s):
    return (str(s or "").replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


# ── the drawings ──────────────────────────────────────────────────────────
def svg_ladder():
    """What party size means in vehicles. The whole pricing story in one look."""
    rows = [("1 to 7", 1, "Mercedes V-Class", 1), ("8 to 15", 1, "Sprinter van", 1),
            ("16 to 22", 1, "Midi-coach", 1), ("23 to 44", 2, "Two vehicles", 2),
            ("45 to 66", 3, "Three vehicles", 3), ("67 to 88", 4, "Four vehicles", 4)]
    out = ['<svg viewBox="0 0 680 330" role="img" aria-label="How party size decides the number of vehicles and guides" style="width:100%;height:auto">']
    out.append('<style>.lb{font:500 13px Jost,sans-serif;fill:currentColor}'
               '.ls{font:13px Jost,sans-serif;fill:currentColor;opacity:.62}'
               '.lv{fill:var(--brass)}.lg{fill:currentColor;opacity:.3}</style>')
    y = 18
    for label, n, name, guides in rows:
        out.append(f'<text x="0" y="{y+16}" class="lb">{label}</text>')
        for i in range(n):
            out.append(f'<rect x="{110 + i*52}" y="{y}" width="44" height="22" rx="4" class="lv"/>')
        for i in range(guides):
            out.append(f'<circle cx="{124 + i*52}" cy="{y+32}" r="5" class="lg"/>')
        out.append(f'<text x="{110 + max(n,guides)*52 + 14}" y="{y+16}" class="ls">{name}'
                   f'{"" if guides == 1 else f" &#183; {guides} guides"}</text>')
        y += 52
    out.append('<text x="0" y="325" class="ls">Gold: vehicles. Grey: guides - one in each, '
               'because a guide cannot be in two coaches at once.</text>')
    out.append('</svg>')
    return "".join(out)


def svg_pena():
    """The constraint nobody mentions until it is too late to change it."""
    return (
        '<svg viewBox="0 0 680 250" role="img" aria-label="The road to Pena Palace takes '
        'vehicles up to 22 seats; larger coaches stop below and transfer" style="width:100%;height:auto">'
        '<style>.pt{font:500 13px Jost,sans-serif;fill:currentColor}'
        '.ps{font:13px Jost,sans-serif;fill:currentColor;opacity:.62}'
        '.pl{stroke:currentColor;opacity:.3;fill:none;stroke-width:1.5}'
        '.pg{stroke:var(--brass);fill:none;stroke-width:2.5}</style>'
        '<path d="M20 215 C 170 215, 250 150, 330 120 S 520 70, 650 55" class="pl"/>'
        '<path d="M20 215 C 170 215, 250 150, 330 120" class="pg"/>'
        '<circle cx="20" cy="215" r="6" fill="currentColor"/>'
        '<circle cx="330" cy="120" r="6" fill="var(--brass)"/>'
        '<circle cx="650" cy="55" r="6" fill="currentColor"/>'
        '<text x="10" y="240" class="pt">Sintra town</text>'
        '<text x="268" y="100" class="pt">The turning</text>'
        '<text x="268" y="146" class="ps">Full-size coaches stop here</text>'
        '<text x="556" y="38" class="pt">Pena Palace</text>'
        '<text x="470" y="92" class="ps">Up to 22 seats only</text>'
        '</svg>')


def svg_day():
    """Where the hours actually go on a Lisbon day from Sintra."""
    blocks = [("Collection", 60, False), ("Belem", 150, True), ("Lunch", 90, True),
              ("The city", 120, True), ("Home", 60, False)]
    total = sum(b[1] for b in blocks)
    out = ['<svg viewBox="0 0 680 150" role="img" aria-label="How an eight-hour day '
           'divides between driving and stops" style="width:100%;height:auto">']
    out.append('<style>.dt{font:500 13px Jost,sans-serif;fill:currentColor}'
               '.ds{font:12px Jost,sans-serif;fill:currentColor;opacity:.62}</style>')
    x = 0
    for name, mins, stop in blocks:
        w = 680 * mins / total
        fill = 'var(--brass)' if stop else 'currentColor'
        dim  = '' if stop else ' opacity="0.28"'
        out.append(f'<rect x="{x:.0f}" y="30" width="{w-4:.0f}" height="40" rx="3" '
                   f'fill="{fill}"{dim}/>')
        out.append(f'<text x="{x:.0f}" y="24" class="dt">{name}</text>')
        hm = f'{mins//60}h' + ('' if mins % 60 == 0 else f' {mins % 60}m')
        out.append(f'<text x="{x:.0f}" y="88" class="ds">{hm}</text>')
        x += w
    out.append('<text x="0" y="126" class="ds">An hour each way between Lisbon and Sintra, '
               'whichever end you start at. Two of the eight hours are the road.</text>')
    out.append('</svg>')
    return "".join(out)


DIAGRAMS = {"ladder": svg_ladder, "pena": svg_pena, "day": svg_day}


# ── the page shell ────────────────────────────────────────────────────────
# ON THE GROUP'S STYLESHEET SINCE 30 DECEMBER 2026. Robin: "This page still has
# the old look and feel. Please update it. Please also check that there aren't
# any other pages with the same problem."
#
# There were 317 of them. These nine come out of one generator, so they move in
# one go: the words in landing_content.py are untouched, and only the markup
# around them changed - from the Lovable export's compiled Tailwind to the
# classes in css/site.css.
#
# THE SECTIONS ALTERNATE, paper then stone, the way the homepage does. Six
# sections on one background is a scroll with no joints in it.

def shade(i):
    return ' stone' if i % 2 else ''


def sect_head(title, lede=None):
    intro = f'<div class="sect-intro"><p>{lede}</p></div>' if lede else ''
    return f'<div class="sect-head"><h2>{esc(title)}</h2>{intro}</div>'


def section_html(sec, i):
    kind = sec.get("kind", "prose")
    sh = shade(i)

    if kind == "prose":
        body = "".join(f"<p>{p}</p>" for p in sec["paras"])
        return (f'<section class="sect{sh}"><div class="wrap">'
                f'{sect_head(sec["title"])}'
                f'<div class="narrow prose">{body}</div>'
                f'</div></section>')

    if kind == "diagram":
        # The drawings are why these pages work without photographs of a large
        # group, which do not exist. They are wider than the reading column and
        # sit in their own measure.
        return (f'<section class="sect{sh}"><div class="wrap">'
                f'{sect_head(sec["title"], sec["lede"])}'
                f'<figure class="figure-wide">{DIAGRAMS[sec["figure"]]()}</figure>'
                f'</div></section>')

    if kind == "list":
        items = "".join(f'<li><strong>{esc(t)}</strong> {b}</li>' for t, b in sec["items"])
        return (f'<section class="sect{sh}"><div class="wrap">'
                f'{sect_head(sec["title"])}'
                f'<div class="narrow"><ul class="ticks">{items}</ul></div>'
                f'</div></section>')

    if kind == "table":
        head = "".join(f'<th>{esc(h)}</th>' for h in sec["head"])
        # Each cell carries its column's name, because on a phone the table
        # stops being a table: four columns of prices will not fit across 390
        # pixels, and a table you have to drag sideways is one nobody reads.
        # The rows stack, and the label is what tells you which figure is
        # which. See .tbl in css/site.css.
        rows = "".join(
            '<tr>' + "".join(f'<td data-label="{esc(sec["head"][j])}">{c}</td>'
                             for j, c in enumerate(r)) + '</tr>'
            for r in sec["rows"])
        return (f'<section class="sect{sh}"><div class="wrap">'
                f'{sect_head(sec["title"], sec["lede"])}'
                f'<div class="tbl-wrap"><table class="tbl">'
                f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
                f'<p class="tbl-foot">{sec["foot"]}</p>'
                f'</div></section>')

    if kind == "links":
        cards = "".join(
            f'<div class="principle"><span class="num">{n:02d}</span>'
            f'<h3><a href="{esc(h)}">{esc(t)}</a></h3><p>{esc(d)}</p></div>'
            for n, (t, d, h) in enumerate(sec["items"], 1))
        return (f'<section class="sect{sh}"><div class="wrap">'
                f'{sect_head(sec["title"])}'
                f'<div class="principles">{cards}</div>'
                f'</div></section>')

    if kind == "photos":
        figs = "".join(
            f'<figure class="occ"><div class="occ-img">'
            f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy" decoding="async" '
            f'style="object-position:{pos}"></div>'
            f'<p>{esc(cap)}</p></figure>'
            for src, alt, cap, pos in sec["items"])
        head = sect_head(sec["title"]) if sec.get("title") else ''
        return (f'<section class="sect{sh}"><div class="wrap">{head}'
                f'<div class="grid-3">{figs}</div></div></section>')

    raise ValueError(kind)


def build(page):
    url = f'{SITE}/{page["slug"]}/'

    # These pages are English only, so they claim no translated twins. An
    # alternate pointing at a page that does not exist is worse than none.
    out = [shell.head(esc(page["title"]), esc(page["desc"]), f'/{page["slug"]}/',
                      page["hero"], preload=(page["hero"],), alts={})]

    ld = {
        "@context": "https://schema.org", "@type": "Service",
        "name": page["h1"], "serviceType": page["service"],
        "description": page["desc"], "url": url,
        "areaServed": [{"@type": "City", "name": n} for n in ("Lisbon", "Sintra", "Cascais")],
        "provider": {"@type": "TravelAgency", "name": "Lisbon Sintra Tours",
                     "url": SITE, "telephone": "+351 912 164 220",
                     "address": {"@type": "PostalAddress", "addressLocality": "Lisbon",
                                 "addressCountry": "PT"}},
    }
    if page.get("faq"):
        ld = [ld, {"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}}
                                  for q, a in page["faq"]]}]
    block = ('<script type="application/ld+json">'
             + json.dumps(ld, ensure_ascii=False) + "</script>")
    out[0] = out[0].replace("</head>", block + "\n</head>", 1)

    out.append(shell.header())
    out.append('<main id="main">')

    # THE HEADLINE IS NOT PRINTED OVER THE PHOTOGRAPH ANY MORE. The old hero
    # laid white text across the picture and needed two gradients, one of them
    # aimed at a single corner, to stay readable. On this sheet the words sit
    # on paper above the image, so the photograph keeps its light and nobody
    # has to squint. hero_wash_left is therefore unused; hero_pos still decides
    # the crop.
    pos = page.get("hero_pos") or "50% 50%"
    out.append(HERO_HEAD.format(h1=esc(page["h1"]), stand=esc(page["stand"])))
    out.append(f'<figure class="bleed bleed-short"><img src="{page["hero"]}" '
               f'alt="{esc(page.get("hero_alt", ""))}" loading="eager" decoding="async" '
               f'fetchpriority="high" style="object-position:{pos}"></figure>')

    for i, sec in enumerate(page["sections"]):
        out.append(section_html(sec, i))

    out.append(BAND.format(cta=esc(page["cta"]), sub=page["cta_sub"],
                           href=esc(page.get("cta_href", "/contact/")),
                           button=esc(page.get("cta_button", "Tell us about your group"))))

    out.append('</main>')
    out.append(shell.footer())
    return "\n".join(out)


HERO_HEAD = ('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
             '<h1>{h1}</h1>'
             '<div class="page-aside"><p class="lede">{stand}</p></div>'
             '</div></div></section>')

BAND = ('<section class="band sect"><div class="wrap"><div class="plate">'
        '<div class="band-grid"><h2>{cta}</h2>'
        '<div class="band-body"><p>{sub}</p>'
        '<div class="actions"><a class="btn btn-light" href="{href}">{button}</a>'
        '<a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></div>'
        '</div></div></div></div></section>')


def main():
    from landing_content import PAGES
    for page in PAGES:
        folder = os.path.join(ROOT, page["slug"])
        os.makedirs(folder, exist_ok=True)
        html = build(page)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)
        outlinks.do_file(os.path.join(page["slug"], "index.html"))
        print(f"  {page['slug']}/  {len(html):,} bytes")
    print(f"{len(PAGES)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
