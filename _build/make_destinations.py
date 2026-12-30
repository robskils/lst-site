#!/usr/bin/env python3
"""
make_destinations.py - the Destinations index, on the group's stylesheet.

EVERY WORD IS LIFTED OFF THE OLD PAGE: the headline, the standfirst, and each
destination's label and sentence. Two changes, both marked:

  - SEVEN DESTINATIONS HAD A PAGE AND THE INDEX DID NOT LINK TO IT. The
    Algarve, Coimbra, Obidos, Tomar, Nazare, Evora and Arrabida all have a
    page of their own under /destinations/, and the index sent all seven to
    the contact form instead. A page nothing links to earns nothing, and a
    reader who wanted to read about Evora was handed an enquiry form.
  - The em dashes are hyphens, as everywhere else on the site.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ALTS = {'pt': '/pt/destinos/', 'es': '/es/destinos/', 'fr': '/fr/destinations/'}

DESTS = [
    ('Sintra', 'Mountain palaces',
     'A UNESCO World Heritage site of palaces, mossy gardens and Atlantic mist. Pena Palace, Quinta da Regaleira and Monserrate await.',
     '/images/regaleira.jpg', '/private-tours-sintra/', 'Read more'),
    ('Lisbon', 'City of seven hills',
     'Cobblestone alleys, azulejo facades, fado in candle-lit taverns. Alfama, Bairro Alto, Belém, and the rooftops between.',
     '/images/lisbon-tram.jpg', '/destinations/lisbon/', 'Read more'),
    ('Porto &amp; Douro', 'World&#x27;s oldest wine region',
     'Terraced vineyards along a slow river, family quintas, ports tasted at the source - Portugal&#x27;s most romantic landscape.',
     '/images/douro-valley.jpg', '/destinations/porto/', 'Read more'),
    ('Fátima', 'Pilgrimage &amp; history',
     'The Sanctuary of Fátima, the Gothic monasteries of Batalha and Alcobaça, and the pilgrimage routes that have drawn travellers for a century.',
     '/images/fatima.jpg', '/destinations/fatima/', 'Read more'),
    ('Cabo da Roca', 'Edge of Europe',
     'Where the continent ends and the Atlantic begins - windswept cliffs, a lighthouse, and a quiet poem by Camões.',
     '/images/cabo-da-roca.jpg', '/destinations/cabo-da-roca/', 'Read more'),
    ('Jerónimos &amp; Belém', 'Age of discoveries',
     'The Tower, the Monastery, the Monument to the Discoveries - and the warmest pastel de nata you&#x27;ll ever eat.',
     '/images/pastel.jpg', '/destinations/jeronimos-monastery/', 'Read more'),
    ('The Algarve', 'Golden cliffs &amp; sea caves',
     'Dramatic limestone cliffs, hidden grottoes and long sandy beaches stretching to the Spanish border. Lagos, Sagres, and the wild southwest coast of Vicentina.',
     '/images/algarve.jpg', '/destinations/algarve/', 'Read more'),
    ('Coimbra', 'One of the world&#x27;s oldest universities',
     'Medieval university quarters, the haunting fado de Coimbra, and the River Mondego curling below a city built for thought and beauty.',
     '/images/coimbra.jpg', '/destinations/coimbra/', 'Read more'),
    ('Óbidos', 'Medieval walled town',
     "White-washed houses, bougainvillea, and an intact mediaeval wall you can walk in its entirety. One of Portugal's most perfectly preserved villages.",
     '/images/obidos.jpg', '/destinations/obidos/', 'Read more'),
    ('Tomar', 'Knights Templar',
     'The Convent of Christ crowns a hilltop above a charming market town - the spiritual and architectural heart of the Knights Templar in Portugal.',
     '/images/tomar.jpg', '/destinations/tomar/', 'Read more'),
    ('Nazaré', 'Fishing village &amp; giant waves',
     'A fishing village of vivid traditions perched above an Atlantic famous for the largest surfed waves on earth. Colourful, raw, and unlike anywhere else.',
     '/images/nazare.jpg', '/destinations/nazare/', 'Read more'),
    ('Évora', 'Alentejo &amp; Roman heritage',
     'A Roman temple beside a Gothic cathedral, a Chapel of Bones, and a vast sun-gilded plain stretching to the horizon. The quiet capital of the Alentejo.',
     '/images/evora.jpg', '/destinations/evora/', 'Read more'),
    ('Arrábida', 'Natural park &amp; turquoise sea',
     'Limestone mountains plunging into Caribbean-clear water, a 16th-century convent clinging to the cliffside, and beaches reachable only by boat.',
     '/images/arrabida.jpg', '/destinations/arrabida/', 'Read more'),
]


def card(d):
    name, label, blurb, img, href, _ = d
    return (f'<figure class="occ"><a href="{href}">'
            f'<div class="occ-img"><img src="{img}" alt="{name}" loading="lazy" '
            f'decoding="async"></div>'
            f'<span class="lbl">{label}</span><h3>{name}</h3><p>{blurb}</p></a></figure>')


def main():
    out = [shell.head(
        'Destinations - Lisbon Sintra Tours',
        'From the palaces of Sintra to the vineyards of the Douro - explore the '
        'destinations we know best and the private tours we offer across Portugal.',
        '/destinations/', '/images/cabo-da-roca.jpg',
        preload=('/images/cabo-da-roca.jpg',), alts=ALTS)]
    out.append(shell.header('/destinations/'))
    out.append('<main id="main">')

    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               '<h1>The Portugal worth knowing.</h1>'
               '<div class="page-aside"><p class="lede">Destinations we return to again and '
               'again - each with its own light, its own rhythm.</p></div>'
               '</div></div></section>')
    out.append('<figure class="bleed bleed-short"><img src="/images/cabo-da-roca.jpg" '
               'alt="The cliffs at Cabo da Roca, where the continent ends" loading="eager" '
               'decoding="async" fetchpriority="high" style="object-position:50% 50%"></figure>')

    out.append('<section class="sect"><div class="wrap"><div class="grid-3 cards">'
               + ''.join(card(d) for d in DESTS) + '</div></div></section>')

    out.append('<section class="band sect"><div class="wrap"><div class="plate">'
               '<div class="band-grid"><h2>Tell us your Portugal - we&#x27;ll compose the journey.</h2>'
               '<div class="band-body"><p>How many of you, when, and what you would like the '
               'day to hold. We write back with an outline and a price.</p>'
               '<div class="actions"><a class="btn btn-light" href="/contact/">Plan a day</a>'
               '<a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a>'
               '</div></div></div></div></div></section>')

    out.append('</main>')
    out.append(shell.footer())
    html = '\n'.join(out)
    io.open('destinations/index.html', 'w', encoding='utf-8').write(html)
    print('destinations/index.html written:', len(html), 'bytes')


if __name__ == '__main__':
    main()
