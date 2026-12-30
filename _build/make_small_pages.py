#!/usr/bin/env python3
"""
make_small_pages.py - the three pages nobody arrives at from Google: the
thank-you after an enquiry, Robin's counting switch, and the 404.

Robin, 30 December 2026: "lets keep going".

All three keep the words they had. All three are noindex, as they were. The
switch at /notrack/ is the one page on the site whose behaviour matters more
than its look - the script in shell.py's head does the work on arrival, and
the only thing here is the message and the way back - so its two states are
both written out and one is hidden, exactly as before.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SEAL = ('<img class="monogram thanks-seal" src="/images/monogram.svg" alt="" '
        'width="100" height="100">')


def card(inner):
    return (f'<section class="sect thanks"><div class="wrap">'
            f'<div class="thanks-card">{SEAL}{inner}</div></div></section>')


def write(path, html):
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out) or ROOT, exist_ok=True)
    io.open(out, 'w', encoding='utf-8').write(html)
    print('  ', path)


def thank_you(loc=''):
    """The page an enquiry lands on. Each language keeps its own words: the
    English one has a line about writing in the meantime and the three
    translated ones never did, so they still do not."""
    where = os.path.join(ROOT, '_build') if not loc \
        else os.path.join(ROOT, '_build', 'l10n', loc)
    cfg = json.load(io.open(os.path.join(where, 'thanks.json'), encoding='utf-8'))
    muted = f'<p class="muted">{cfg["muted"]}</p>' if cfg.get('muted') else ''
    acts = ''.join(
        f'<a class="btn{"" if i == 0 else " btn-line"}" href="{href}">{label}</a>'
        for i, (label, href) in enumerate(cfg['buttons']))
    body = card(
        f'<h1 class="thanks-h">{cfg["h1"]}</h1><span class="orn"></span>'
        f'<p class="lede">{cfg["lede"]}</p>{muted}'
        f'<div class="actions thanks-actions">{acts}</div>')
    return cfg['path'], (
        shell.head(cfg['title'], cfg['meta_desc'], cfg['path'], alts={},
                   noindex=True, loc=loc)
        + shell.header(loc=loc) + '<main id="main">' + body + '</main>'
        + shell.footer(loc))


def notrack():
    body = card(
        '<div class="nt-off"><h1 class="thanks-h">Not counted</h1><span class="orn"></span>'
        '<p class="lede">This browser is no longer counted on lisbonsintratours.com. Google '
        'Analytics and Visitor Tracking will not load here, so your own visits stay out of '
        'the numbers.</p>'
        '<p class="muted">Open this page once in every browser and on every device you use. '
        'Clearing this browser&#x27;s site data switches counting back on.</p>'
        '<div class="actions thanks-actions"><a class="btn" href="/">Go to the home page</a>'
        '<a class="btn btn-line" href="/notrack/?undo=1">Count this browser again</a></div></div>'
        '<div class="nt-on" hidden><h1 class="thanks-h">Counted again</h1><span class="orn"></span>'
        '<p class="lede">This browser is counted again on lisbonsintratours.com. Google '
        'Analytics and Visitor Tracking load as normal from the next page you open.</p>'
        '<div class="actions thanks-actions"><a class="btn" href="/notrack/">Stop counting '
        'this browser</a><a class="btn btn-line" href="/">Go to the home page</a></div></div>')
    script = ("<script>if(/[?&]undo=1/.test(location.search)){"
              "document.querySelector('.nt-off').hidden=true;"
              "document.querySelector('.nt-on').hidden=false;}</script>")
    return (shell.head('Not counted | Lisbon Sintra Tours',
                       'Stop counting this browser.', '/notrack/', alts={}, noindex=True)
            + shell.header() + '<main id="main">' + body + '</main>' + script + shell.footer())


def four_oh_four():
    body = ('<section class="sect lost"><div class="wrap">'
            '<div class="page-head-grid">'
            '<h1>This page has wandered off.</h1>'
            '<div class="page-aside"><p class="lede">The page you were looking for is not '
            'here. It may have moved, or the link that brought you may be out of date. Let us '
            'point you somewhere better.</p>'
            '<div class="actions"><a class="btn" href="/tours/">Browse our tours</a>'
            '<a class="btn btn-line" href="/">Back to home</a>'
            '<a href="/contact/">Contact us</a></div></div>'
            '</div></div></section>')
    return (shell.head('Page not found | Lisbon Sintra Tours',
                       'The page you were looking for is not here.', '/404.html',
                       alts={}, noindex=True)
            + shell.header() + '<main id="main">' + body + '</main>' + shell.footer())


def main():
    for loc in ('', 'pt', 'es', 'fr'):
        path, html = thank_you(loc)
        write(path.strip('/') + '/index.html', html)
    write('notrack/index.html', notrack())
    write('404.html', four_oh_four())


if __name__ == '__main__':
    main()
