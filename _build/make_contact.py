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

PTA = 'https://portugaltravelagency.com/enquire/'

TOURS  = ['Lisbon', 'Sintra', 'Central Portugal', 'Alentejo', 'Boat trip']
EXTRAS = [('winery', 'Winery visit', 'A tasting, usually the afternoon of a Sintra day'),
          ('photographer', 'Photographer', 'Someone to photograph the day')]

BK_T = """{
  datePick: "Choose a date", locale: "en-GB", thanks: "/thank-you/",
  noGuests: "No guests yet", guest: " guest", guests: " guests",
  adult: " adult", adults: " adults", senior: " senior", seniors: " seniors",
  youthLabel: "Youth", childLabel: "Child", childOne: " child", childrenWord: " children",
  agedWord: "aged", agesWord: " ages",
  seatBaby: "baby seat", seatChild: "child seat", seatBooster: "booster seat",
  seatNone: "no seat needed",
  youth617: " youth (6-17)", plus65: " (65+)", under6: " under 6", youth: " youth",
  sumTours: "Tours", sumDate: "Date", sumGuests: "Guests", sumExtras: "Also",
  sumGuide: "Guide", sumGuideVal: "Dedicated guide, coming inside with you",
  sending: "Sending\\u2026",
  failed: "Sorry, something went wrong. Please email us directly at contact@lisbonsintratours.com",
  steps: ['Your trip', 'How the day works', 'Your details']
}"""


def pills():
    return ''.join(f'<button type="button" class="tour-pill-btn" data-tour="{t}">{t}</button>'
                   for t in TOURS)


def extras():
    out = []
    for key, name, note in EXTRAS:
        out.append(f'<label class="choice"><input type="checkbox" data-extra="{key}">'
                   f'<span><b>{name}</b><i>{note}</i></span></label>')
    return ''.join(out)


FORM = f"""<form class="enquiry" id="lst-book" data-multistep novalidate>
<span id="bk-stepname" hidden></span>

<fieldset>
<legend>Tour date</legend>
<div class="fields"><div class="field full">
<input id="f-dates" type="date" name="dates" aria-label="Tour date">
<div class="bk-datesaid" id="date-said"></div>
<div class="bk-err" id="e-date">Please choose a date.</div>
</div></div>
</fieldset>

<fieldset>
<legend>Who is coming?</legend>
<p class="hint">Ages tell us which child seats to fit.</p>
<div class="party">
<div class="prow"><span><b>Adults</b><i>18&ndash;64</i></span><input type="number" min="0" max="60" placeholder="0" id="p-adults" aria-label="Adults"></div>
<div class="prow"><span><b>Seniors</b><i>65 and over</i></span><input type="number" min="0" max="60" placeholder="0" id="p-seniors" aria-label="Seniors"></div>
<div class="prow"><span><b>Children</b><i>under 18</i></span><input type="number" min="0" max="20" placeholder="0" id="p-children" aria-label="Children"></div>
</div>
<div id="bk-ages"></div>
<div class="bk-total" id="bk-total"></div>
<div class="bk-err" id="e-party">Please tell us who is coming.</div>
</fieldset>

<fieldset>
<legend>Tours of interest</legend>
<p class="hint">Choose as many as you like &mdash; we will shape them into one journey.</p>
<div class="tour-type-toggle">
<button type="button" class="tour-type-tab is-active" id="tab-single" onclick="switchTourTab('single')">Day tours</button>
<button type="button" class="tour-type-tab" id="tab-multi" onclick="switchTourTab('multi')">Multi-day</button>
</div>
<div class="choices pills" id="tour-group-single">{pills()}</div>
<div id="tour-group-multi" style="display:none">
<p class="hint">Trips of more than one day are Portugal Travel Agency&#x27;s, our sister company. Their form asks what a longer trip turns on &mdash; how many days, which regions, which month.</p>
<a class="btn" href="{PTA}">Plan a longer trip</a>
</div>
<input type="hidden" name="tour" id="tour-hidden">
<div class="bk-err" id="e-tour">Please choose at least one tour.</div>
</fieldset>

<fieldset>
<legend>Anything to add?</legend>
<div class="choices">{extras()}</div>
</fieldset>

<fieldset>
<legend>Your details</legend>
<div class="fields">
<div class="field full">
<label for="f-name">Full name</label>
<input id="f-name" type="text" name="name" autocomplete="name">
<div class="bk-err" id="e-name">Please enter your name.</div>
</div>
<div class="field full">
<label for="f-email">Email address</label>
<input id="f-email" type="email" name="email" autocomplete="email">
<div class="bk-err" id="e-email">Please enter a valid email address.</div>
</div>
<div class="field full">
<label for="f-phone">Phone, with the country code <span class="opt">(optional)</span></label>
<input id="f-phone" type="tel" name="phone" autocomplete="tel">
<label class="tick"><input type="checkbox" id="f-whatsapp"><span>This number has WhatsApp</span></label>
</div>
<div class="field full">
<label for="f-pickup">Where are you staying in Lisbon? <span class="opt">(optional)</span></label>
<p class="hint">So we know where to collect you &mdash; an area is enough if you have not booked yet.</p>
<input id="f-pickup" type="text" name="pickup">
</div>
<div class="field full">
<label for="f-message">Anything else? <span class="opt">(optional)</span></label>
<p class="hint">Special interests, an occasion, mobility needs &mdash; anything that helps us plan.</p>
<textarea id="f-message" name="message" rows="4"></textarea>
</div>
</div>
</fieldset>

<div class="bk-summary" id="bk-summary"></div>
<div class="form-foot"><button type="submit" class="btn">Send enquiry</button></div>
<p id="bk-partner-note" class="hint" style="display:none">For smaller groups, a trusted partner guide may contact you directly about your tour. See our <a href="/privacy-policy/">privacy policy</a>.</p>
</form>"""


SCRIPTS = f"""<script>window.BK_T = {BK_T};
function switchTourTab(t){{document.getElementById('tour-group-single').style.display=t==='single'?'flex':'none';document.getElementById('tour-group-multi').style.display=t==='multi'?'block':'none';document.getElementById('tab-single').classList.toggle('is-active',t==='single');document.getElementById('tab-multi').classList.toggle('is-active',t==='multi');}}</script>
<script src="/js/lst-book.js?v={shell.CSS_V}" defer></script>
"""

PAGE = f"""{shell.head(
  'Contact &mdash; Lisbon Sintra Tours',
  'Begin planning your private tour of Portugal. Get in touch with our team '
  '&mdash; we reply within one working day and tailor every itinerary from scratch.',
  '/contact/')}
{shell.header('/contact/')}
<main id="main">
<section class="page-head"><div class="wrap"><div class="page-head-grid">
<h1>Tell us about your Portugal.</h1>
<div class="page-aside"><p class="lede">A few details &mdash; we&#x27;ll write back within one working day with thoughts, an outline, and a quiet recommendation or two.</p></div>
</div></div></section>

<section class="sect-tight" style="padding-top:0"><div class="wrap cols">
<div class="main main-wide">{FORM}</div>
<div class="side side-narrow sticky">
<div class="aside-box"><h2>Some journeys begin with a letter.</h2><p><a href="mailto:contact@lisbonsintratours.com">contact@lisbonsintratours.com</a></p></div>
<div class="aside-box"><h2>Office hours</h2><p>Mon&ndash;Sat, 09:00 &ndash; 19:00 WET</p></div>
<div class="aside-box"><h2>Atelier</h2><p>Lisbon, Portugal</p></div>
</div>
</div></section>
</main>
{shell.footer().replace('</body>', SCRIPTS + '</body>')}"""

if __name__ == '__main__':
    io.open('contact/index.html', 'w', encoding='utf-8').write(PAGE)
    print('contact/index.html written:', len(PAGE), 'bytes')
