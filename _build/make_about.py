#!/usr/bin/env python3
"""
make_about.py - the About page, on the group's stylesheet.

Robin, 30 December 2026: "https://lisbonsintratours.com/about/ This page still
has the old look and feel. Please update it."

EVERY WORD HERE IS ROBIN'S, lifted off the old About page: the headline, the
four paragraphs of what we actually do, the five commitments, the four links
and the closing invitation all say exactly what they said before. The job was
the look.

WHAT WENT, AND WHY. The old page carried an eyebrow above every heading - "Our
Story", "The House", "Our Promise", "In detail", "Begin". There is no eyebrow
in css/site.css and the group's other sites do not use one: the headings carry
themselves, and five labels announcing what the next heading is about to say is
five pieces of furniture. Nothing else was dropped.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ALTS = {'pt': '/pt/sobre-nos/', 'es': '/es/sobre-nosotros/', 'fr': '/fr/a-propos/'}

# The four paragraphs, as they were written.
STORY = [
    'We began as a single guide and a small Mercedes parked outside Rossio '
    'station. Today the whole of what we do is <strong>large private groups '
    'and events</strong> - corporate days out of a Lisbon conference, '
    'wedding guests between a hotel and a quinta, family parties of twenty, '
    'delegations of eighty.',
    'That is a deliberate choice, and a recent one. A party of four and a '
    'party of forty are not the same job done twice; one is a conversation in '
    'a car, the other is vehicles, a guide in each of them, timed palace '
    'tickets bought weeks ahead, and a restaurant that can seat everybody at '
    'once. Doing both well, at the same time, is how companies end up doing '
    'neither.',
    'So smaller parties now go straight to a trusted independent guide who '
    'looks after them directly - no mark-up and no middleman - and '
    'we put everything we have into the days that need the planning.',
    'We are members of APAVT, fully insured, and proudly local. Lisbon is our '
    'home; Portugal is the story we love most to tell.',
]

COMMITMENTS = [
    'Always private. Your group, your vehicle, nobody else in it.',
    'Always a guide in every vehicle.',
    'Always punctual. Door-to-door, on the dot.',
    'Always honest pricing. Tickets and lunch at cost, and we tell you where '
    'the price steps before you commit.',
    'Always reachable. A real person, every day, around the clock during your '
    'trip.',
]

IN_DETAIL = [
    ('01', '/large-group-tours-lisbon/', 'Large group tours',
     'Seven to eighty, and what changes above a dozen people.'),
    ('02', '/group-tour-prices/', 'What a group day costs',
     'Where the price steps, with worked examples.'),
    ('03', '/corporate-day-trips-lisbon/', 'Corporate day trips',
     'Delegate days, incentives and one invoice at the end.'),
    ('04', '/wedding-guest-transport-lisbon-sintra/', 'Wedding guest transport',
     'Shuttles, a guest day out, and the late run home.'),
]


def img(src, alt, w, h, pos='50% 50%', eager=False):
    load = 'eager" decoding="async" fetchpriority="high' if eager else 'lazy" decoding="async'
    return (f'<img src="{src}" alt="{alt}" width="{w}" height="{h}" '
            f'loading="{load}" style="object-position:{pos}">')


def main():
    out = [shell.head(
        'About Lisbon Sintra Tours | Large Private Group Tours &amp; Events',
        'Lisbon Sintra Tours plans private days out for groups: seven to eighty '
        'people, a guide in every vehicle, for corporate days, wedding guests '
        'and large private parties across Portugal.',
        '/about/', '/images/lisbon-tram.jpg',
        preload=('/images/lisbon-tram.jpg',), alts=ALTS)]
    out.append(shell.header('/about/'))
    out.append('<main id="main">')

    out.append("""<section class="page-head"><div class="wrap"><div class="page-head-grid">
<h1>Big groups, done properly.</h1>
<div class="page-aside"><p class="lede">Founded in Lisbon in 2008. We plan private days out for groups - seven people or eighty - with a guide in every vehicle.</p></div>
</div></div></section>""")

    out.append(f"""<figure class="bleed bleed-short">{img('/images/lisbon-tram.jpg', 'A tram climbing a Lisbon street', 1080, 1920, '50% 50%', eager=True)}
<figcaption class="wrap plate"><span>Lisbon</span><span>Our home since 2008</span></figcaption></figure>""")

    rest = ''.join(f'<p style="margin-top:28px">{p}</p>' for p in STORY[1:])
    out.append(f"""<section class="sect"><div class="wrap">
<div class="sect-head"><h2>What we actually do.</h2></div>
<div class="statement"><div>
<p class="big">{STORY[0]}</p>
{rest}
</div></div>
</div></section>""")

    ticks = ''.join(f'<li>{t}</li>' for t in COMMITMENTS)
    out.append(f"""<section class="sect stone"><div class="wrap pair flip">
<figure class="pair-img">{img('/images/coaches-belem.jpg', 'Two coaches at Bel&#233;m Tower, Lisbon', 1920, 1279, '50% 100%')}</figure>
<div class="pair-body">
<h2>Five quiet commitments.</h2>
<ul class="ticks">{ticks}</ul>
</div></div></section>""")

    cards = ''.join(
        f'<div class="principle"><span class="num">{n}</span>'
        f'<h3><a href="{href}">{title}</a></h3><p>{body}</p></div>'
        for n, href, title, body in IN_DETAIL)
    out.append(f"""<section class="sect"><div class="wrap">
<div class="sect-head"><h2>How a group day works, written out.</h2></div>
<div class="principles">{cards}</div>
</div></section>""")

    out.append("""<section class="band sect"><div class="wrap"><div class="plate">
<div class="band-grid"><h2>Shall we start with a conversation?</h2>
<div class="band-body">
<div class="actions"><a class="btn btn-light" href="/contact/">Get in touch</a><a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></div>
</div></div></div></div></section>""")

    out.append('</main>')
    out.append(shell.footer())

    html = '\n'.join(out)
    io.open('about/index.html', 'w', encoding='utf-8').write(html)
    print('about/index.html written:', len(html), 'bytes')


if __name__ == '__main__':
    main()
