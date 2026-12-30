#!/usr/bin/env python3
"""
make_contact.py - the enquiry page, on the group's stylesheet.

Robin, 28 December 2026: "let's revisit the form though and make it more like
the one on PTA in terms of style."

PTA's form is a stack of <fieldset><legend> sections: one question at the top
of each, a hint under it where one helps, and the answers as square tiles or
plain fields. Nothing is a pill, nothing is rounded, and the questions carry
the page rather than a row of labels does. That shape is already in
css/site.css, ported with the rest of the sheet - .enquiry, .choices, .choice,
.fields, .field, .hint, .opt, .form-foot - so this page mostly stops fighting
it.

EVERY WORD IS ROBIN'S, lifted off the old contact page, including the error
messages, the hints and the pill names. Two changes, both marked below.

WHAT JS/LST-BOOK.JS NEEDS, AND MUST KEEP WORKING
  ids       lst-book f-dates f-name f-email f-phone f-whatsapp f-pickup
            f-message tour-hidden p-adults p-seniors p-children bk-ages
            bk-total bk-summary bk-stepname bk-partner-note date-said
            e-date e-party e-tour e-name e-email
  classes   .tour-pill-btn (with data-tour), [data-extra] checkboxes whose
            label contains a <b>, .bk-err, button[type=submit]
  other     data-multistep on the form, so the site-wide handler stands down,
            and window.BK_T before the script.
The date field is replaced at runtime by our own Monday-first picker, which
builds <button class="lst-input dp-field">, so .lst-input is styled in the
LST-only block of css/site.css.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell
import form

PAGE = f"""{shell.head(
  'Contact - Lisbon Sintra Tours',
  'Begin planning your private tour of Portugal. Get in touch with our team '
  '- we reply within one working day and tailor every itinerary from scratch.',
  '/contact/',
  alts={'pt': '/pt/contacto/', 'es': '/es/contacto/', 'fr': '/fr/contact/'})}
{shell.header('/contact/')}
<main id="main">
<section class="page-head"><div class="wrap"><div class="page-head-grid">
<h1>Tell us about your Portugal.</h1>
<div class="page-aside"><p class="lede">A few details - we&#x27;ll write back within one working day with thoughts, an outline, and a quiet recommendation or two.</p></div>
</div></div></section>

<section class="sect-tight" style="padding-top:0"><div class="wrap cols">
<div class="main main-wide">{form.FORM}</div>
<div class="side side-narrow sticky">
<div class="aside-box"><h2>Some journeys begin with a letter.</h2><p><a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></p></div>
<div class="aside-box"><h2>Office hours</h2><p>Mon&ndash;Sat, 09:00 &ndash; 19:00 WET</p></div>
<div class="aside-box"><h2>Atelier</h2><p>Lisbon, Portugal</p></div>
</div>
</div></section>
</main>
{shell.footer().replace('</body>', form.SCRIPTS + '</body>')}"""

if __name__ == '__main__':
    io.open('contact/index.html', 'w', encoding='utf-8').write(PAGE)
    print('contact/index.html written:', len(PAGE), 'bytes')
