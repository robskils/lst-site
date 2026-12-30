#!/usr/bin/env python3
"""
make_tours.py - the Tours index, on the group's stylesheet.

Robin, 30 December 2026: "yes, let's do it" - the pages people actually land
on, after About.

EVERY WORD IS LIFTED OFF THE OLD PAGE: the headline, the standfirst, each
tour's blurb and its four highlights, and the Portugal Travel Agency block
that sends a longer trip to our sister company. Three changes, all of them
marked:

  - Five tours had whatever photograph was nearest rather than their own.
    Evora was illustrated by the Douro, Templar Portugal by Fatima and the
    Algarve by Cabo da Roca. The library has evora.jpg, tomar.jpg,
    algarve.jpg, arrabida.jpg and sintra-national-palace.jpg, and now each
    card shows the place it names. The two Porto tours still share the Douro,
    because there is no photograph of Porto in the library.
  - The em dashes are hyphens, as everywhere else on the site.
  - The page claims its Portuguese, Spanish and French twins, which exist at
    /pt/passeios/, /es/tours/ and /fr/excursions/ and which the old page never
    mentioned.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ALTS = {'pt': '/pt/passeios/', 'es': '/es/tours/', 'fr': '/fr/excursions/'}

TOURS = [
    ('/tours/romanticist-sintra/', 'Romanticist Sintra',
     'Full day · 8h',
     'Pena Palace, Quinta da Regaleira and the Romantic-era estates that made Sintra a UNESCO World Heritage Site.',
     ['Pena Palace', 'Quinta da Regaleira', 'Cabo da Roca', 'Cascais'],
     '/images/regaleira.jpg', '/contact/'),
    ('/tours/lisbon-and-belem/', 'Lisbon &amp; Belém',
     'Full day · 8h',
     'The capital from Alfama to Belém - miradouros, azulejos, the Tower, the Monastery and pastéis straight from the oven.',
     ['Alfama', 'Belém Tower', 'Jerónimos Monastery', 'Pastéis de Belém'],
     '/images/pastel.jpg', '/contact/'),
    ('/tours/fatima-central-portugal/', 'Fátima &amp; Central Portugal',
     'Full day · 8h',
     'The Sanctuary of Fátima paired with medieval Óbidos, the gothic monasteries of Batalha and Alcobaça, and Nazaré.',
     ['Sanctuary of Fátima', 'Óbidos', 'Batalha Monastery', 'Nazaré'],
     '/images/fatima.jpg', '/contact/'),
    ('/tours/portuguese-riviera/', 'The Portuguese Riviera',
     'Full day · 8h',
     'Estoril, Cascais, Guincho and Cabo da Roca - the elegant coastline west of Lisbon.',
     ['Cabo da Roca', 'Cascais', 'Guincho beach', 'Boca do Inferno'],
     '/images/cabo-da-roca.jpg', '/contact/'),
    ('/tours/evora-and-alentejo/', 'Évora &amp; Alentejo',
     'Full day · 8h',
     'Roman temples, whitewashed villages, cork oaks and a long Alentejano lunch with regional wines.',
     ['Évora old town', 'Roman Temple', 'Chapel of Bones', 'Wine tasting'],
     '/images/evora.jpg', '/contact/'),
    ('/tours/royal-sintra/', 'Royal Sintra',
     'Full day · 8h',
     'A regal day among Sintra&#x27;s royal residences - the National Palace, Pena and Monserrate.',
     ['National Palace', 'Pena Palace', 'Monserrate', 'Seteais gardens'],
     '/images/sintra-national-palace.jpg', '/contact/'),
    ('/tours/templar-portugal/', 'Templar Portugal',
     'Full day · 8h',
     'On the trail of the Knights Templar - Tomar&#x27;s Convent of Christ, Almourol Castle and Constância.',
     ['Convent of Christ', 'Almourol Castle', 'Tomar', 'Constância'],
     '/images/tomar.jpg', '/contact/'),
    ('/tours/lisbon-sunset-cruise/', 'Lisbon Sunset Cruise',
     'Half day · 4h',
     'Sail the Tagus at golden hour - Belém, the 25 de Abril bridge and the city glowing from the water.',
     ['Private boat', 'Sunset over the Tagus', 'Drinks on board', 'Belém from the water'],
     '/images/lisbon-sailing-cruise.jpg', '/contact/'),
    ('/tours/porto-and-aveiro/', 'Porto &amp; Aveiro',
     'Multi-day · 2 days',
     'The northern capital and its lagoon city - port cellars in Vila Nova de Gaia, the Douro riverfront and Aveiro&#x27;s canals.',
     ['Porto historic centre', 'Port wine cellars', 'Aveiro canals', 'Costa Nova'],
     '/images/douro-valley.jpg', 'https://portugaltravelagency.com/enquire/'),
    ('/tours/porto-city/', 'Porto City',
     'Multi-day · 2 days',
     'An immersive two days in Porto - Ribeira, Livraria Lello, Clérigos and the great port houses.',
     ['Ribeira', 'Livraria Lello', 'Clérigos Tower', 'Port tastings'],
     '/images/douro-valley.jpg', 'https://portugaltravelagency.com/enquire/'),
    ('/tours/relaxing-portugal/', 'Relaxing Portugal',
     'Multi-day · 3 days',
     'An unhurried three days through the country&#x27;s quieter corners - countryside, coast and slow lunches.',
     ['Hotel coordination', 'Private driver-guide', 'Curated tastings', 'Flexible pace'],
     '/images/arrabida.jpg', 'https://portugaltravelagency.com/enquire/'),
    ('/tours/relaxing-algarve/', 'Relaxing Algarve',
     'Multi-day · 3 days',
     'South to the Algarve - golden cliffs, hidden coves, seafood by the harbour and whitewashed villages.',
     ['Lagos &amp; Ponta da Piedade', 'Benagil cave', 'Sagres', 'Tavira'],
     '/images/algarve.jpg', 'https://portugaltravelagency.com/enquire/'),
]

DAYS  = [t for t in TOURS if not t[2].startswith('Multi-day')]
LONGS = [t for t in TOURS if t[2].startswith('Multi-day')]


def card(t):
    slug, title, dur, blurb, hl, img, enq = t
    # The enquiry link sits outside the card's own link: a link inside a link
    # is not markup, it is a guess at what the browser will do.
    return (f'<figure class="mini">'
            f'<a href="{slug}"><div class="mini-img">'
            f'<img src="{img}" alt="{title}" loading="lazy" decoding="async"></div>'
            f'<span class="lbl">{dur}</span>'
            f'<h3>{title}</h3><p>{blurb}</p></a>'
            f'<p class="mini-hl">{" &middot; ".join(hl)}</p>'
            f'<p class="mini-act"><a href="{enq}">Enquire</a></p>'
            f'</figure>')


def main():
    out = [shell.head(
        'Tours - Lisbon Sintra Tours',
        'Private, curated day tours and multi-day journeys across Lisbon, '
        'Sintra, the Douro Valley, F&#225;tima and beyond.',
        '/tours/', '/images/hero-sintra.jpg',
        preload=('/images/hero-sintra.jpg',), alts=ALTS)]
    out.append(shell.header('/tours/'))
    out.append('<main id="main">')

    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               '<h1>Curated tours, composed for you.</h1>'
               '<div class="page-aside"><p class="lede">Each itinerary is a starting point - '
               'every detail tunable to your pace, your tastes, your time.</p></div>'
               '</div></div></section>')
    out.append('<figure class="bleed bleed-short"><img src="/images/hero-sintra.jpg" '
               'alt="The palace-topped hills of Sintra" loading="eager" decoding="async" '
               'fetchpriority="high" style="object-position:50% 45%"></figure>')

    out.append('<section class="sect"><div class="wrap"><div class="grid-3 cards">'
               + ''.join(card(t) for t in DAYS) + '</div></div></section>')

    # LONGER TRIPS ARE PORTUGAL TRAVEL AGENCY'S. Robin, 28 December 2026: "if
    # people are after multi day tours we should direct them to our sister
    # site." The words and the destination are the old page's, unchanged.
    out.append('<section class="band sect"><div class="wrap"><div class="plate">'
               '<div class="band-grid"><h2>More than a day is our sister company&#x27;s.</h2>'
               '<div class="band-body"><p>Portugal Travel Agency plans the journeys that run '
               'over several days. Their enquiry form asks the things a longer trip turns on: '
               'how many days, which regions, which month.</p>'
               '<div class="actions"><a class="btn btn-light" '
               'href="https://portugaltravelagency.com/enquire/" rel="noopener">Plan a longer '
               'trip</a></div></div></div></div></div></section>')

    out.append('<section class="sect stone"><div class="wrap"><div class="grid-3 cards">'
               + ''.join(card(t) for t in LONGS) + '</div></div></section>')

    out.append('</main>')
    out.append(shell.footer())
    html = '\n'.join(out)
    io.open('tours/index.html', 'w', encoding='utf-8').write(html)
    print('tours/index.html written:', len(html), 'bytes')


if __name__ == '__main__':
    main()
