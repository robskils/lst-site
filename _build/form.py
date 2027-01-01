#!/usr/bin/env python3
"""
form.py - the enquiry form, in one place, in four languages.

It is on /contact/ and at the foot of the homepage, as PTA's is, and two
copies of it in two files would drift apart on the first edit. Robin,
28 December 2026: "we can have a form at the bottom of homepage like on pta
... Basically PTA has the right idea!"

Only ONE copy may be rendered per page: js/lst-book.js finds its fields by id.

EVERY WORD IS ROBIN'S. The English strings are the ones off the old contact
page; the Portuguese, Spanish and French ones are lifted off /pt/contacto/,
/es/contacto/ and /fr/contact/, which already carried this whole form
translated, window.BK_T and all. They live in _build/form.json and
_build/l10n/<loc>/form.json.

Three words were not on any page and are mine, because the alternative was
English in a translated form:
  - the marker on an optional field, "(opcional)" and "(facultatif)". The old
    translated pages marked the required ones with a gold asterisk instead.
  - the summary's label for the extras, "Tambem" / "Tambien" / "Aussi".
    js/lst-book.js prints T.sumExtras || 'Also', and no translated page set
    it, so all three summaries said "Also" in English.
Robin to overrule either if he would rather have other words.

WHAT LST-BOOK.JS NEEDS, AND MUST KEEP WORKING
  ids       lst-book f-dates f-name f-email f-phone f-whatsapp f-pickup
            f-message tour-hidden p-adults p-seniors p-children bk-ages
            bk-total bk-summary bk-stepname bk-partner-note date-said
            e-date e-party e-tour e-name e-email
  classes   .tour-pill-btn (with data-tour), [data-extra] checkboxes whose
            label contains a <b>, .bk-err, button[type=submit]
  other     data-multistep on the form, and window.BK_T before the script.
  data-tour CARRIES THE ENGLISH TOUR NAME IN EVERY LANGUAGE. It is what the
            CRM is sent; only the button's text is translated.
"""
import io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PTA = 'https://portugaltravelagency.com/enquire/'


def strings(loc=''):
    where = os.path.join(ROOT, '_build') if not loc \
        else os.path.join(ROOT, '_build', 'l10n', loc)
    t = json.load(io.open(os.path.join(where, 'form.json'), encoding='utf-8'))
    if 'sumExtras' not in t['bk_t']:
        t['bk_t'] = t['bk_t'].replace('{', '{\n  sumExtras: "%s",' % t['also'], 1)
    return t


def pills(t):
    return ''.join(f'<button type="button" class="tour-pill-btn" data-tour="{value}">'
                   f'{label}</button>' for value, label in t['pills'])


def extras(t):
    return ''.join(f'<label class="choice"><input type="checkbox" data-extra="{key}">'
                   f'<span><b>{name}</b><i>{note}</i></span></label>'
                   for key, name, note in t['extras'])


def party(t):
    ids = (('p-adults', 60), ('p-seniors', 60), ('p-children', 20))
    rows = ''
    for (name, note), (pid, cap) in zip(t['party'], ids):
        rows += (f'<div class="prow"><span><b>{name}</b><i>{note}</i></span>'
                 f'<input type="number" min="0" max="{cap}" placeholder="0" '
                 f'id="{pid}" aria-label="{name}"></div>')
    return rows


def form(loc=''):
    t = strings(loc)
    opt = f'<span class="opt">{t["optional"]}</span>'
    partner = t['partner']
    if '<a ' not in partner:
        # The translated pages wrote the privacy link into the sentence; the
        # extractor kept the words and the href apart, so put them back.
        for word in ('política de privacidade', 'política de privacidad',
                     'politique de confidentialité', 'privacy policy'):
            if word in partner:
                partner = partner.replace(
                    word, f'<a href="{t["privacy"]}">{word}</a>', 1)
                break
    return f"""<form data-check="0x4AAAAAAHNAIOnWI3KN-M_L" data-check-action="enquiry" class="enquiry" id="lst-book" data-multistep novalidate>
<span id="bk-stepname" hidden></span>

<fieldset>
<legend>{t['q_date']}</legend>
<div class="fields"><div class="field full">
<input id="f-dates" type="date" name="dates" aria-label="{t['q_date']}">
<div class="bk-datesaid" id="date-said"></div>
<div class="bk-err" id="e-date">{t['e-date']}</div>
</div></div>
</fieldset>

<fieldset>
<legend>{t['q_party']}</legend>
<p class="hint">{t['hint_party']}</p>
<div class="party">{party(t)}</div>
<div id="bk-ages"></div>
<div class="bk-total" id="bk-total"></div>
<div class="bk-err" id="e-party">{t['e-party']}</div>
</fieldset>

<fieldset>
<legend>{t['q_tours']}</legend>
<p class="hint">{t['hint_tours']}</p>
<div class="tour-type-toggle">
<button type="button" class="tour-type-tab is-active" id="tab-single" onclick="switchTourTab('single')">{t['tabs'][0]}</button>
<button type="button" class="tour-type-tab" id="tab-multi" onclick="switchTourTab('multi')">{t['tabs'][1]}</button>
</div>
<div class="choices pills" id="tour-group-single">{pills(t)}</div>
<div id="tour-group-multi" style="display:none">
<p class="hint">{t['pta_hint']}</p>
<a class="btn" href="{PTA}">{t['pta_btn']}</a>
</div>
<input type="hidden" name="tour" id="tour-hidden">
<div class="bk-err" id="e-tour">{t['e-tour']}</div>
</fieldset>

<fieldset>
<legend>{t['q_extras']}</legend>
<div class="choices">{extras(t)}</div>
</fieldset>

<fieldset>
<legend>{t['q_details']}</legend>
<div class="fields">
<div class="field full">
<label for="f-name">{t['label_f-name']}</label>
<input id="f-name" type="text" name="name" autocomplete="name">
<div class="bk-err" id="e-name">{t['e-name']}</div>
</div>
<div class="field full">
<label for="f-email">{t['label_f-email']}</label>
<input id="f-email" type="email" name="email" autocomplete="email">
<div class="bk-err" id="e-email">{t['e-email']}</div>
</div>
<div class="field full">
<label for="f-phone">{t['label_f-phone']} {opt}</label>
<input id="f-phone" type="tel" name="phone" autocomplete="tel">
<label class="tick"><input type="checkbox" id="f-whatsapp"><span>{t['whatsapp']}</span></label>
</div>
<div class="field full">
<label for="f-pickup">{t['label_f-pickup']} {opt}</label>
<p class="hint">{t['hint_pickup']}</p>
<input id="f-pickup" type="text" name="pickup">
</div>
<div class="field full">
<label for="f-message">{t['label_f-message']} {opt}</label>
<p class="hint">{t['hint_message']}</p>
<textarea id="f-message" name="message" rows="4"></textarea>
</div>
</div>
</fieldset>

<div class="bk-summary" id="bk-summary"></div>
<div class="form-foot"><button type="submit" class="btn">{t['submit']}</button></div>
<p id="bk-partner-note" class="hint" style="display:none">{partner}</p>
</form>"""


def scripts(loc=''):
    t = strings(loc)
    return f"""<script>window.BK_T = {t['bk_t']};
function switchTourTab(t){{document.getElementById('tour-group-single').style.display=t==='single'?'flex':'none';document.getElementById('tour-group-multi').style.display=t==='multi'?'block':'none';document.getElementById('tab-single').classList.toggle('is-active',t==='single');document.getElementById('tab-multi').classList.toggle('is-active',t==='multi');}}</script>
<script src="/js/form-check.js?v=1" defer></script>
<script src="/js/lst-book.js?v=9" defer></script>
"""


# The English page's form and scripts, so that make_home.py and anything else
# written before this file spoke four languages keeps working unchanged.
FORM = form()
SCRIPTS = scripts()
