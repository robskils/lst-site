#!/usr/bin/env python3
"""
make_contact.py - the enquiry page, in four languages.

Robin, 28 December 2026: "let's revisit the form though and make it more like
the one on PTA in terms of style."

PTA's form is a stack of <fieldset><legend> sections: one question at the top
of each, a hint under it where one helps, and the answers as square tiles or
plain fields. Nothing is a pill, nothing is rounded, and the questions carry
the page rather than a row of labels does. That shape is already in
css/site.css, ported with the rest of the sheet - .enquiry, .choices, .choice,
.fields, .field, .hint, .opt, .form-foot - so this page mostly stops fighting
it.

EVERY WORD IS ROBIN'S, lifted off the old pages in each language, the error
messages, the hints and the tour names included. The form itself is in
form.py, which reads its strings out of _build/form.json and
_build/l10n/<loc>/form.json.

The translated pages had an eyebrow reading "Contacte-nos directly" - a
Portuguese page with an English word in the middle of it - and the Spanish and
French ones the same. The stylesheet has no eyebrow, so all three are gone.

NOT CHANGED, AND WORTH A WORD: all four pages say office hours, against
Robin's rule that the tour sites never state hours. Asked once on 29 December
and not yet answered, so all four still say what they said.

WHAT JS/LST-BOOK.JS NEEDS is listed in form.py, which builds the form.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell
import form

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = {'': '/contact/', 'pt': '/pt/contacto/', 'es': '/es/contacto/',
        'fr': '/fr/contact/'}


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def page(cfg, loc):
    here = PATH[loc]
    boxes = (f'<div class="aside-box"><h2>{cfg["letter"]}</h2>'
             f'<p><a href="mailto:{shell.EMAIL}">{shell.EMAIL}</a></p></div>')
    for head, body, href in cfg['boxes']:
        inner = f'<a href="{href}">{body}</a>' if href else body
        boxes += f'<div class="aside-box"><h2>{head}</h2><p>{inner}</p></div>'

    out = [shell.head(cfg['title'], cfg['meta_desc'], here,
                      alts=cfg.get('alts') or {}, loc=loc)]
    out.append(shell.header(here, loc))
    out.append('<main id="main">')
    out.append('<section class="page-head"><div class="wrap"><div class="page-head-grid">'
               f'<h1>{cfg["h1"]}</h1>'
               f'<div class="page-aside"><p class="lede">{cfg["lede"]}</p></div>'
               '</div></div></section>')
    out.append('<section class="sect-tight" style="padding-top:0"><div class="wrap cols">'
               f'<div class="main main-wide">{form.form(loc)}</div>'
               f'<div class="side side-narrow sticky">{boxes}</div>'
               '</div></section>')
    out.append('</main>')
    out.append(shell.footer(loc).replace('</body>', form.scripts(loc) + '</body>'))
    return '\n'.join(out)


def main():
    for loc in ('', 'pt', 'es', 'fr'):
        where = os.path.join(ROOT, '_build') if not loc \
            else os.path.join(ROOT, '_build', 'l10n', loc)
        cfg = json.load(io.open(os.path.join(where, 'contact.json'), encoding='utf-8'))
        io.open(os.path.join(ROOT, PATH[loc].strip('/'), 'index.html'), 'w',
                encoding='utf-8').write(page(cfg, loc))
        print('  ', PATH[loc])


if __name__ == '__main__':
    main()
