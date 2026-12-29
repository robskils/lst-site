#!/usr/bin/env python3
"""
make_home.py - the homepage, on the group's stylesheet.

EVERY WORD HERE IS ROBIN'S, lifted off the old homepage. The job was the look,
not the writing: the hero line, the welcome, the four group pages, the boats,
the three journeys, the destinations and the guest letter all say exactly what
they said before. One line changed and it is marked below, because it promised
something the Terms say we do not include.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell
import form

def img(src, alt, w, h, pos='50% 50%', eager=False):
    load = 'eager" decoding="async" fetchpriority="high' if eager else 'lazy" decoding="async'
    return (f'<img src="{src}" alt="{alt}" width="{w}" height="{h}" '
            f'loading="{load}" style="object-position:{pos}">')

GROUPS = [
    ('01', 'Large group tours', '/large-group-tours-lisbon/',
     'Seven to eighty people. What changes above a dozen, and the constraint on the road to Pena Palace that nobody mentions.'),
    ('02', 'What a group day costs', '/group-tour-prices/',
     'Why the price steps rather than rises per head, with worked examples at twenty-five, forty and seventy.'),
    ('03', 'Corporate day trips', '/corporate-day-trips-lisbon/',
     'Delegate days and incentives out of Lisbon: timings that hold, and one invoice at the end.'),
    ('04', 'Wedding guest transport', '/wedding-guest-transport-lisbon-sintra/',
     'Shuttles to the ceremony, a guest day out, and the late run home.'),
]

TOURS = [
    ('01', '/tours/romanticist-sintra/', 'Romanticist Sintra',
     'Pena Palace, Quinta da Regaleira and the cliffs of Cabo da Roca &#8212; a single, elegant day in Sintra&#x27;s storybook landscape.',
     'Sintra', 'Full day', '/images/sintra-quinta-regaleira.jpg', 1400, 942, '50% 45%'),
    ('02', '/tours/lisbon-and-belem/', 'Lisbon &amp; Bel&#233;m',
     'From Alfama&#x27;s alleys to the Tower of Bel&#233;m &#8212; the capital&#x27;s seven hills and the warmest pastel de nata in the city.',
     'Lisbon', 'Full day', '/images/lisbon-rua-augusta.jpg', 1920, 1278, '50% 50%'),
    ('03', '/tours/fatima-central-portugal/', 'F&#225;tima &amp; Central Portugal',
     'The Sanctuary of F&#225;tima, medieval &#211;bidos and the gothic monasteries of Batalha and Alcoba&#231;a.',
     'Central Portugal', 'Full day', '/images/fatima.jpg', 1920, 1080, '50% 50%'),
]

DESTS = [
    ('Sintra', 'Palaces in the mist', '/images/regaleira.jpg', 1080, 1920, '50% 40%'),
    ('Lisbon', 'Trams &amp; azulejos', '/images/lisbon-tram.jpg', 1080, 1920, '50% 50%'),
    ('Douro Valley', 'Vineyards by the river', '/images/douro-valley.jpg', 1920, 1080, '50% 50%'),
    ('Cabo da Roca', 'Where land ends', '/images/cabo-da-roca.jpg', 1920, 1080, '50% 50%'),
    ('F&#225;tima', 'Pilgrimage &amp; quiet', '/images/fatima.jpg', 1920, 1080, '50% 50%'),
    ('Bel&#233;m', 'Past&#233;is &amp; monasteries', '/images/pastel.jpg', 1080, 1920, '50% 50%'),
]

BOAT_TICKS = [
    'Sunset on the Tagus, past Bel&#233;m and under the bridge',
    'Cascais and the coast: swim, paddleboard, lunch at anchor',
    'The dolphins of the Sado, a day south from Set&#250;bal',
    'Birthdays, hen parties, company days and banquets',
]

# The old list said "Advanced purchase tickets for key attractions", which reads
# as an inclusion next to "a guide in every vehicle". The Terms say admission is
# not included unless the quote says so, and the tour pages were corrected on
# the same day. This line now says what we actually do.
EXPERIENCE_TICKS = [
    'An English-speaking guide in every vehicle',
    'Vans, midi-coaches and full-size coaches',
    'Timed tickets bought ahead and itemised on your quote',
    'Lunch arranged for the whole group at once',
    'Itineraries refined entirely around you',
]


GOOGLE = ('https://www.google.com/maps/search/?api=1&amp;query=Lisbon+Sintra+Tours'
          '&amp;query_place_id=ChIJQVpa9vUGgaYRzfKqtEdd23c')

# Their words, not ours. Written on Google under this company's name.
REVIEWS = [
    ('Our day tour of Lisbon was absolutely magical.', 'Domi'),
    ('His deep knowledge of Portugal, warm personality, and total professionalism '
     'made my day unforgettable.', 'Amanda Rinc&#243;n Benitez'),
    ('... there was not a dull moment.', 'Anne Beutel'),
]


def reviews():
    return ''.join(
        f'<figure class="review"><blockquote><p>&#8220;{q}&#8221;</p></blockquote>'
        f'<figcaption>{who}, on Google</figcaption></figure>'
        for q, who in REVIEWS)


def main():
    out = [shell.head(
        'Large Private Group Tours, Lisbon &amp; Sintra | Lisbon Sintra Tours',
        'Private day tours and transport for groups of seven to eighty from Lisbon and Sintra. '
        'Coaches with a guide in every vehicle, for corporate days, wedding guests and large parties.',
        '/', '/images/hero-sintra.jpg', preload=('/images/hero-sintra.jpg',))]
    out.append(shell.header('/'))
    out.append('<main id="main">')

    # hero
    out.append(f"""<section class="hero"><div class="wrap hero-grid">
<h1>Portugal, at the pace of wonder.</h1>
<div class="hero-aside">
<p>Private tours and considered itineraries through Lisbon, Sintra, the Douro and beyond &#8212; handcrafted by guides who know every cobblestone.</p>
<div class="actions"><a class="btn" href="/contact/">Plan a private journey</a><a class="btn btn-line" href="/tours/">Discover tours</a></div>
</div></div></section>
<figure class="bleed">{img('/images/hero-sintra.jpg', 'The palace-topped hills of Sintra', 1920, 1080, '50% 45%', eager=True)}
<figcaption class="wrap plate"><span>Sintra</span><span>Pena Palace, above the hills west of Lisbon</span></figcaption></figure>""")

    # welcome
    out.append("""<section class="sect"><div class="wrap statement"><div>
<p class="big">Lisbon Sintra Tours is a Lisbon-based agency built around one thing: private days out for groups &#8212; from a family of eight to eighty delegates, wedding guests or a whole conference, across Portugal.</p>
<p style="margin-top:28px">Our guides are local storytellers and there is one in every vehicle. Larger parties are what we plan for, not what we squeeze in: the tickets, the coaches, the lunch that can actually seat everyone, and an hour-by-hour plan before you arrive.</p>
</div></div></section>""")

    # the four group pages
    cards = ''.join(
        f'<div class="principle"><span class="num">{n}</span>'
        f'<h3><a href="{href}">{title}</a></h3><p>{body}</p></div>'
        for n, title, href, body in GROUPS)
    out.append(f"""<section class="sect stone"><div class="wrap">
<div class="sect-head"><h2>Big parties are the whole job.</h2><div class="sect-intro">
<p>Twenty people is not two groups of ten. Past the size of a single vehicle a private day becomes a different exercise &#8212; more vehicles, a guide in each, and a plan that has to be made before anybody arrives. These four pages say exactly how it works, including the parts other companies leave until it is too late to change them.</p>
</div></div>
<div class="principles">{cards}</div>
</div></section>
<figure class="bleed bleed-short">{img('/images/coaches-belem.jpg', 'Coaches waiting at Bel&#233;m', 1920, 1279, '50% 100%')}
<figcaption class="wrap plate"><span>Bel&#233;m</span><span>A guide in every vehicle, however many it takes</span></figcaption></figure>""")

    # three journeys
    rows = ''.join(
        f'<li><a href="{href}"><span class="thumb">{img(src, "", w, h, pos)}</span>'
        f'<span class="n">{n}</span><span><span class="t">{title}</span><span class="s">{sub}</span></span>'
        f'<span class="where">{where}</span><span class="len">{length}</span></a></li>'
        for n, href, title, sub, where, length, src, w, h, pos in TOURS)
    out.append(f"""<section class="sect"><div class="wrap">
<div class="sect-head"><h2>Three ways to fall for Portugal.</h2><div class="sect-intro">
<p>A starting point, not a timetable. Every day is shaped around the group in front of us.</p>
</div></div>
<ol class="ledger">{rows}</ol>
<div class="actions" style="margin-top:36px"><a class="btn btn-line" href="/tours/">View all tours</a></div>
</div></section>""")

    # destinations
    occ = ''.join(
        f'<figure class="occ"><a href="/destinations/"><div class="occ-img">{img(src, "", w, h, pos)}</div>'
        f'<h3>{name}</h3><p>{cap}</p></a></figure>'
        for name, cap, src, w, h, pos in DESTS)
    out.append(f"""<section class="sect stone"><div class="wrap">
<div class="sect-head"><h2>A country worth lingering in.</h2><div class="sect-intro">
<p>Six of the places a day with us can reach, and what each one is remembered for.</p>
</div></div>
<div class="grid-3">{occ}</div>
</div></section>""")

    # boats
    ticks = ''.join(f'<li>{t}</li>' for t in BOAT_TICKS)
    out.append(f"""<section class="sect" id="boats"><div class="wrap pair">
<figure class="pair-img">{img('/images/boat-catamaran.jpg', 'A catamaran on the Tagus', 1080, 588, '50% 50%')}</figure>
<div class="pair-body">
<h2>Private boats, for two guests or two hundred.</h2>
<p>Lisbon was built to be seen from the river. We find the boat that fits your party, from a sailing yacht to a river boat with a dance floor, and bring the crew, the food and the plan.</p>
<ul class="ticks">{ticks}</ul>
<div class="actions" style="margin-top:28px"><a class="btn" href="/private-boat-trips-lisbon/">Boat trips</a><a class="btn btn-line" href="/contact/?tour=Boat%20trip">Ask about a boat</a></div>
</div></div></section>""")

    # the experience
    ticks = ''.join(f'<li>{t}</li>' for t in EXPERIENCE_TICKS)
    out.append(f"""<section class="sect stone"><div class="wrap pair flip">
<figure class="pair-img">{img('/images/coach-detail.jpg', 'The interior of one of our vehicles', 1920, 1280, '50% 50%')}</figure>
<div class="pair-body">
<h2>Quietly luxurious, deeply personal.</h2>
<ul class="ticks">{ticks}</ul>
<div class="actions" style="margin-top:28px"><a class="btn btn-line" href="/transport-services/">Transport services</a></div>
</div></div></section>""")

    # WHAT OUR GUESTS SAY. Robin, 28 December 2026: "Google reviews also real
    # good on homepage." These three are real, lifted off our own Google
    # profile and already published on lisbontourguide.com, which reviews
    # under this company's name. The rating and the count are the same ones
    # that site and Portugal Travel Agency publish, so the three agree.
    #
    # They replace an unattributed line from a Helena and James of London.
    # Two testimonies in a row is one too many, and of the two these are the
    # ones a reader can go and check.
    # Paper, not stone: the experience pair above it is stone, and two stone
    # sections running together is one field with a heading halfway down it.
    # Robin, 28 December 2026: "these two sections next to each other probs
    # shouldn't have same colour background, no?" The page alternates the
    # whole way down, and this is the one that broke it.
    out.append(f"""<section class="sect"><div class="wrap">
<div class="sect-head"><h2>What our guests say.</h2></div>
<div class="rating">
<p class="rating-n"><span class="num">4.7</span> out of 5</p>
<div class="rating-body"><p>The average of 31 Google reviews, December 2026.</p>
<p><a href="{GOOGLE}" target="_blank" rel="noopener">Read them on Google</a></p></div>
</div>
<div class="reviews">{reviews()}</div>
</div></section>""")

    # THE BRASS, AS A FRAME RATHER THAN A STRIPE. Robin, 29 December 2026:
    # "Not sure about just having this gold line here. Can we rethink it? I'm
    # not saying get rid of the bronze completely, just make it better!"
    #
    # The rule is inherited from LTG, where it works because the band there
    # follows a photograph and the rule divides that photograph's caption
    # from the invitation. LST's band follows the reviews with nothing above
    # it, so the same line divides nothing from nothing - which is what it
    # looked like.
    #
    # The brass stays, as the device it already is everywhere else on this
    # site: the seal in the header is a forest square with a brass hairline
    # set inside it. This is that, at the size of a page. It encloses the
    # invitation instead of floating above it, and it needs no new words.
    out.append("""<section class="band sect"><div class="wrap"><div class="plate">
<div class="band-grid"><h2>Tell us your Portugal - we&#x27;ll compose the journey.</h2>
<div class="band-body">
<p>How many of you, when, and what you would like the day to hold. We write back with an outline and a price.</p>
<div class="actions"><a class="btn btn-light" href="#plan">Start the conversation</a><a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></div>
</div></div></div></div></section>""")

    # THE FORM ITSELF, at the foot of the page, as PTA's is. Robin: "we can
    # have a form at the bottom of homepage like on pta." The band above is
    # the invitation and this is the thing itself, so nobody has to go and
    # find a contact page to say how many of them there are. Same form, same
    # markup, one module - _build/form.py - because two copies would drift.
    out.append(f"""<section class="sect" id="plan"><div class="wrap narrow">
<div class="sect-head"><h2>Start planning.</h2></div>
{form.FORM}
</div></section>""")

    out.append('</main>')
    out.append(shell.footer().replace('</body>', form.SCRIPTS + '</body>'))

    html = '\n'.join(out)
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('index.html written:', len(html), 'bytes')

if __name__ == '__main__':
    main()
