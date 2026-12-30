#!/usr/bin/env python3
"""
shell.py - the head, header and footer of a page on the group's stylesheet.

Robin, 28 December 2026: "I think we need to update the look and feel of the
site to come into alignment with the group brand. I'm loving the look and feel
of LTG and PTA. Let's get LST in alignment!"

WHY THIS FILE EXISTS. The old pages are a Lovable export: compiled Tailwind,
utility classes baked into 319 files, no source and no config, so the only way
to change how a page looks is to rewrite the page. make_landing.py works around
that by lifting the head and footer off a page that is already live, which keeps
them from going stale but also keeps them Tailwind. This is the other half of
the answer: one place that writes the shell, so a page on the new system is a
<main> and nothing else.

THE ONE THING TO WATCH. css/site.css is a hand-written sheet ported from
lisbontourguide.com. A class that is not in it does nothing - the same trap
Tailwind set, for a different reason. Check the sheet before inventing a class.
"""

SITE = 'https://lisbonsintratours.com'
CSS_V = '6'

# The three sites differ by one token. Ours is the forest green LST already wore.
FOREST = '#182f20'
PAPER  = '#f3eee6'

TRACK = (
  '<script>window.LST_TRACK=(function(){try{var k=\'lst_notrack\',p=location.pathname;'
  'if(p===\'/notrack/\'){if(/[?&]undo=1/.test(location.search))localStorage.removeItem(k);'
  'else localStorage.setItem(k,\'1\');return false;}return localStorage.getItem(k)!==\'1\';}'
  'catch(e){return true;}})();</script>'
)
GA = (
  '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
  'if(window.LST_TRACK){var ga=document.createElement("script");ga.async=true;'
  'ga.src="https://www.googletagmanager.com/gtag/js?id=G-3T9Z2G3GS1";document.head.appendChild(ga);'
  'gtag("js",new Date());gtag("config","G-3T9Z2G3GS1");}</script>'
  '<script>function init_tracer(){new Tracer({websiteId:"96ad94ee-3304-4122-91a9-7b013c24c493",'
  'async:true,debug:false});}if(window.LST_TRACK){var vt=document.createElement("script");'
  'vt.async=true;vt.defer=true;vt.src="https://app.visitortracking.com/assets/js/tracer.js";'
  'document.head.appendChild(vt);}</script>'
)

# THE TRANSLATED PAGES ARE NOT ALL AT /pt/. Every page on the old system
# named its own Portuguese, Spanish and French twin - /pt/sobre-nos/ for the
# About page, and so on - and the first two pages on this shell quietly
# replaced all three with the locale homepages, because that is what was
# hard-coded here. Three alternates pointing at the wrong page is worse than
# none: it tells Google the Portuguese for this page is the Portuguese home.
# So a page passes its own, and only a page that genuinely has no translation
# falls back to the homepages.
ALTS_HOME = {'pt': '/pt/', 'es': '/es/', 'fr': '/fr/'}


def head(title, desc, path='/', og_image='/images/hero-sintra.jpg', preload=(),
         alts=None, og_type='website', noindex=False):
    url = SITE + path
    # alts=None means the three locale homepages; a dict names this page's own
    # twins; an EMPTY dict means the page has none, which the English-only
    # landing pages pass. `alts or ALTS_HOME` would have quietly turned that
    # last case back into the homepages.
    alt = ALTS_HOME if alts is None else alts
    alines = ''.join(f'\n<link rel="alternate" hreflang="{k}" href="{SITE}{v}">'
                     for k, v in alt.items())
    pre = ''.join(f'<link rel="preload" as="image" href="{p}">' for p in preload)
    # The thank-you page, the counting switch and the 404 are for people who
    # are already here. None of them should be a search result.
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{TRACK}
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="author" content="Lisbon Sintra Tours">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Lisbon Sintra Tours">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{PAPER}">{robots}
<link rel="icon" href="/favicon.ico?v=5" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=5" type="image/svg+xml">
<link rel="icon" href="/favicon-192.png?v=5" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/favicon-180.png?v=5">
<link rel="preload" href="/fonts/BodoniModa.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/Jost.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
<link rel="alternate" hreflang="en" href="{SITE}{path}">{alines}
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
{GA}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>"""

BRAND = ('<a class="brand" href="/" aria-label="Lisbon Sintra Tours, home">'
         '<img class="monogram" src="/images/monogram.svg" alt="" width="100" height="100">'
         '<span class="brand-name">Lisbon Sintra Tours</span></a>')

def header(here=''):
    def a(href, label):
        cur = ' aria-current="page"' if href == here else ''
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f"""<header class="site-head">
  <div class="wrap head-inner">
    <nav class="site-nav" aria-label="Main"><ul class="nav-l">{a('/large-group-tours-lisbon/','Group tours')}{a('/tours/','Tours')}{a('/destinations/','Destinations')}</ul></nav>
    {BRAND}
    <nav class="site-nav" aria-label="More"><ul class="nav-r">{a('/about/','About')}<li><a class="btn btn-small" href="/contact/">Plan a day</a></li></ul></nav>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="m-nav">Menu</button>
  </div>
  <nav id="m-nav" class="m-nav" aria-label="Menu"><ul>{a('/','Home')}{a('/large-group-tours-lisbon/','Group tours')}{a('/group-tour-prices/','Group prices')}{a('/tours/','Tours')}{a('/destinations/','Destinations')}{a('/private-boat-trips-lisbon/','Boat trips')}{a('/about/','About')}{a('/contact/','Contact')}</ul><p class="muted">Write to us at <a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></p></nav>
</header>"""

FOOT_TOURS = [
    ('/tours/romanticist-sintra/', 'Romanticist Sintra'),
    ('/tours/royal-sintra/', 'Royal Sintra'),
    ('/tours/lisbon-and-belem/', 'Lisbon and Belém'),
    ('/tours/fatima-central-portugal/', 'Fátima and Central Portugal'),
    ('/tours/evora-and-alentejo/', 'Évora and the Alentejo'),
    ('/tours/templar-portugal/', 'Templar Portugal'),
    ('/tours/portuguese-riviera/', 'The Portuguese Riviera'),
    ('/tours/porto-and-aveiro/', 'Porto and Aveiro'),
    ('/tours/lisbon-sunset-cruise/', 'Sunset on the Tagus'),
]
FOOT_PAGES = [
    ('/large-group-tours-lisbon/', 'Large group tours'),
    ('/group-tour-prices/', 'What a group day costs'),
    ('/corporate-day-trips-lisbon/', 'Corporate day trips'),
    ('/wedding-guest-transport-lisbon-sintra/', 'Wedding guest transport'),
    ('/transport-services/', 'Transport services'),
    ('/private-boat-trips-lisbon/', 'Boat trips'),
    ('/destinations/', 'Destinations'),
    ('/blog/', 'Journal'),
    ('/about/', 'About'),
    ('/contact/', 'Plan a day'),
    ('/privacy-policy/', 'Privacy'),
]

def footer():
    tours = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in FOOT_TOURS)
    pages = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in FOOT_PAGES)
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="foot-top">
      {BRAND}
      <p class="foot-line">Private days out for groups, in Lisbon, Sintra and across Portugal.</p>
    </div>
    <div class="foot-grid">
      <div><h2 class="foot-h">Tours</h2><ul class="foot-links foot-j">{tours}</ul></div>
      <div><h2 class="foot-h">Pages</h2><ul class="foot-links">{pages}</ul></div>
      <div><h2 class="foot-h">Write to us</h2>
        <p><a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></p>
        <p class="muted">Lisbon, Portugal. We reply personally, usually the same day.</p>
      </div>
    </div>
    <div class="foot-small">
      <span>© Lisbon Sintra Tours 2026</span>
      <span><a href="/privacy-policy/">Privacy</a> · <a href="https://incremento.eu/" rel="noopener">Website by Incremento</a></span>
    </div>
  </div>
</footer>
<script src="/js/site.js?v=1" defer></script>
</body>
</html>"""
