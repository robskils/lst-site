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

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import langmenu
import locales

SITE = 'https://lisbonsintratours.com'
EMAIL = 'contact@lisbonsintratours.com'
CSS_V = '8'
JS_V = '2'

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


# head() is told this page's twins and header() is not, though the language
# menu in the header needs them. head() always runs first, so it leaves them here.
_TWINS = {}
CLOSE = {'': 'Close', 'pt': 'Fechar', 'es': 'Cerrar', 'fr': 'Fermer'}


def twins(here='', loc=''):
    """This page in every language, in menu order. Where a language has no
    version of it, its journal if this is a journal page, and otherwise its
    home page: a real address either way."""
    journal = here.startswith((f'/{loc}/blog/' if loc else '/blog/'))
    base = {'en': '/', 'pt': '/pt/', 'es': '/es/', 'fr': '/fr/'}
    return {k: _TWINS.get(k) or (home + 'blog/' if journal else home)
            for k, home in base.items()}


def head(title, desc, path='/', og_image='/images/hero-sintra.jpg', preload=(),
         alts=None, og_type='website', noindex=False, loc=''):
    t = locales.of(loc)
    url = SITE + path
    # alts=None means the three locale homepages; a dict names this page's own
    # twins; an EMPTY dict means the page has none, which the English-only
    # landing pages pass. `alts or ALTS_HOME` would have quietly turned that
    # last case back into the homepages.
    alt = dict(ALTS_HOME if alts is None else alts)
    # A page is its own language's version of itself, and x-default is the
    # English one. Written out rather than assumed, because on a translated
    # page they are not the same URL: hreflang="en" on /pt/sobre-nos/ has to
    # point at /about/, and before the shell knew about languages there was
    # no way for it to say so.
    alt[loc or 'en'] = path
    _TWINS.clear()
    _TWINS.update(alt)
    alines = ''.join(f'\n<link rel="alternate" hreflang="{k}" href="{SITE}{v}">'
                     for k, v in sorted(alt.items()))
    xdefault = alt.get('en', path)
    pre = ''.join(f'<link rel="preload" as="image" href="{p}">' for p in preload)
    # The thank-you page, the counting switch and the 404 are for people who
    # are already here. None of them should be a search result.
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    return f"""<!doctype html>
<html lang="{t['lang']}">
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
<meta property="og:locale" content="{t['lang'].replace('-', '_')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{PAPER}">{robots}
<link rel="icon" href="/favicon.ico?v=5" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=5" type="image/svg+xml">
<link rel="icon" href="/favicon-192.png?v=5" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/favicon-180.png?v=5">
<link rel="preload" href="/fonts/BodoniModa.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/Jost.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
{alines}
<link rel="alternate" hreflang="x-default" href="{SITE}{xdefault}">
{GA}
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>"""

def brand(loc=''):
    t = locales.of(loc)
    return (f'<a class="brand" href="{t["home"]}" aria-label="{t["brand_aria"]}">'
            '<img class="monogram" src="/images/monogram.svg" alt="" width="100" height="100">'
            '<span class="brand-name">Lisbon Sintra Tours</span></a>')


BRAND = brand()


def header(here='', loc=''):
    """The same header in four languages. A menu only ever names pages that
    exist in the language it is written in - the group pages are English
    only, which is why they are not in the Portuguese one. The language menu
    beside it goes to this page's own twins (see twins())."""
    t = locales.of(loc)

    def a(href, label, cls=''):
        cur = ' aria-current="page"' if href == here else ''
        c = f' class="{cls}"' if cls else ''
        return f'<li><a{c} href="{href}"{cur}>{label}</a></li>'

    left = ''.join(a(h, l) for h, l in t['nav_l'])
    right = ''.join(a(h, l) for h, l in t['nav_r'])
    right += f'<li><a class="btn btn-small" href="{t["cta"][0]}">{t["cta"][1]}</a></li>'
    menu = ''.join(a(h, l) for h, l in t['m_nav'])
    return f"""<header class="site-head">
  <div class="wrap head-inner">
    <nav class="site-nav" aria-label="Main"><ul class="nav-l">{left}</ul></nav>
    {brand(loc)}
    <div class="head-end">
      <nav class="site-nav" aria-label="More"><ul class="nav-r">{right}</ul></nav>
      {langmenu.dropdown(loc or 'en', twins(here, loc))}
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="m-nav" data-close="{CLOSE[loc]}">{t['menu']}</button>
    </div>
  </div>
  <nav id="m-nav" class="m-nav" aria-label="Menu"><ul>{menu}</ul><p class="muted">{t['m_write']} <a href="mailto:{EMAIL}">{EMAIL}</a></p></nav>
</header>"""


def band(loc='', second=None):
    """The closing invitation. Each language's own, taken from the line that
    closed its home page; the English one also carries the sentence under it,
    because the translated pages never had one and inventing four of them is
    not this file's job."""
    t = locales.of(loc)
    href, label = t['band_cta']
    extra = f'<a href="{second[1]}">{second[0]}</a>' if second else ''
    p = f'<p>{t["band_p"]}</p>' if t['band_p'] else ''
    return ('<section class="band sect"><div class="wrap"><div class="plate">'
            f'<div class="band-grid"><h2>{t["band_h"]}</h2>'
            f'<div class="band-body">{p}'
            f'<div class="actions"><a class="btn btn-light" href="{href}">{label}</a>'
            f'{extra}</div></div></div></div></div></section>')


def footer(loc=''):
    t = locales.of(loc)
    tours = ''.join(f'<li><a href="{h}">{l}</a></li>' for h, l in t['tours'])
    pages = ''.join(f'<li><a href="{h}">{l}</a></li>' for h, l in t['pages'])
    th, ph, wh = t['foot_h']
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="foot-top">
      {brand(loc)}
      <p class="foot-line">{t['strap']}</p>
    </div>
    <div class="foot-grid">
      <div><h2 class="foot-h">{th}</h2><ul class="foot-links foot-j">{tours}</ul></div>
      <div><h2 class="foot-h">{ph}</h2><ul class="foot-links">{pages}</ul></div>
      <div><h2 class="foot-h">{wh}</h2>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p class="muted">{t['place']}</p>
      </div>
    </div>
    <div class="foot-small">
      <span>{t['rights']}</span>
      <span><a href="{t['privacy'][0]}">{t['privacy'][1]}</a> · <a href="https://incremento.eu/" rel="noopener">{t['by']}</a></span>
    </div>
  </div>
</footer>
<script src="/js/site.js?v={JS_V}" defer></script>
</body>
</html>"""

