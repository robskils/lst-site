#!/usr/bin/env python3
"""
outlinks.py - links out to the official source for the places we write about.

Robin, 28 December 2026: "See on what pages and posts we can link out to
relevant governmental or informational sites, venues etc. NOT COMPETITORS. And
then build in the links."

THE SAME FILE LIVES IN lst-site AND ltg-site (_build/outlinks.py). Change one,
copy it to the other.

RULES
- Official sources only: whoever runs the monument, UNESCO, the council, the
  shrine, the nature authority, the EU. Never a tour company, a ticket reseller
  or a private guide site (visitevora.net looks official and is not).
- The first mention in running text (<p>, <li>), never in a heading, a hero, a
  button or an existing link. One link per place per page, and a cap per page.
- New tab, no nofollow: these are real editorial references.
- Safe to run twice. A page that already links to a place is left alone there.

    python3 _build/outlinks.py                 every eligible page (lst-site)
    python3 _build/outlinks.py blog/x/index.html ...   just these

Every address was opened and checked on 28 December 2026. museusemonumentos.pt
and natural.pt answer 200 to ANY address, so a new one must be checked by its
page title, not by its status code.
"""
import os
import re
import sys

PS = "https://www.parquesdesintra.pt/"
MM = "https://www.museusemonumentos.pt/"
WHC = "https://whc.unesco.org/"


def ps(en, pt, fr):
    # Parques de Sintra has no Spanish pages, so Spanish readers get English.
    return {"en": PS + "en/parks-monuments/" + en + "/", "pt": PS + "pt/parques-monumentos/" + pt + "/",
            "fr": PS + "fr/parcs-et-monuments/" + fr + "/"}


def mm(en, pt):
    return {"en": MM + "en/museus-e-monumentos/" + en, "pt": MM + "pt/museus-e-monumentos/" + pt}


# (key, pattern, {lang: url}); a language that is missing falls back to English.
PLACES = [
    ("pena", r"Pena National Palace|(?:National )?Palace of Pena|Pena Palace|Pal[áa]cio (?:Nacional )?da Pena|Palacio (?:Nacional )?(?:de |da )(?:la )?Pena|[Pp]alais (?:national )?(?:de |da )(?:la )?Pena",
     ps("park-and-national-palace-of-pena", "parque-e-palacio-nacional-da-pena", "parc-et-palais-national-de-pena")),
    ("regaleira", r"Quinta da Regaleira",
     {"en": "https://www.regaleira.pt/en/", "pt": "https://www.regaleira.pt/pt/", "es": "https://www.regaleira.pt/es/"}),
    ("sintra-np", r"Sintra National Palace|National Palace of Sintra|(?<!Pena )(?<!Mafra )(?<!Queluz )(?<!Ajuda )National Palace(?! (?:of|and|in) )|Pal[áa]cio Nacional de Sintra|[Pp]alais [Nn]ational de Sintra",
     ps("national-palace-of-sintra", "palacio-nacional-sintra", "palais-national-de-sintra")),
    ("monserrate", r"Monserrate Palace|(?:Park and )?Palace of Monserrate|Pal[áa]cio de Monserrate|[Pp]alais de Monserrate|Monserrate",
     ps("park-and-palace-of-monserrate", "parque-e-palacio-de-monserrate", "parc-et-palais-de-monserrate")),
    ("moorish", r"Moorish Castle|Castelo dos Mouros|Castillo (?:de los Moros|Moro|Morisco|Árabe)|[Cc]hâteau (?:des Maures|maure)",
     ps("the-moorish-castle", "castelo-dos-mouros", "chateau-des-maures")),
    ("queluz", r"Queluz (?:National )?Palace|(?:National )?Palace of Queluz|Pal[áa]cio (?:Nacional )?de Queluz|[Pp]alais (?:national )?de Queluz|Queluz",
     ps("national-palace-and-gardens-of-queluz", "palacio-nacional-e-jardins-de-queluz", "palais-national-et-jardins-de-queluz")),
    ("capuchos", r"Convent of the Capuchos|Capuchos Convent|Convento dos Capuchos|Convento de los Capuchos|[Cc]ouvent des Capuc(?:ins|hos)",
     ps("convent-of-the-capuchos", "convento-dos-capuchos", "couvent-des-capucins")),
    ("cabo-da-roca", r"Cabo da Roca",
     ps("cabo-da-roca-lighthouse", "farol-do-cabo-da-roca", "phare-de-cabo-da-roca")),
    ("jeronimos", r"Jer[óo]nimos Monastery|Monastery of (?:the )?Jer[óo]nimos|Mosteiro dos Jer[óo]nimos|Monasterio de los Jer[óo]nimos|[Mm]onastère des (?:Jer[óo]nimos|Hiéronymites)",
     mm("jeronimos-monastery", "mosteiro-dos-jeronimos-e-capela-de-sao-jeronimo")),
    ("belem-tower", r"Bel[ée]m Tower|Tower of Bel[ée]m|Torre de Bel[ée]m|[Tt]our de Bel[ée]m",
     mm("belem-tower", "torre-de-belem")),
    ("discoveries", r"Monument to the Discoveries|Discoveries Monument|Padrão dos Descobrimentos|Monumento a los Descubrimientos|[Mm]onument (?:aux|des) Découvertes",
     {"en": "https://padraodosdescobrimentos.pt/en/", "pt": "https://padraodosdescobrimentos.pt/"}),
    ("sao-jorge", r"(?:São Jorge|S[ãa]o Jorge|St\.? George(?:'|’|&#x27;)?s?) Castle|Castle of (?:São Jorge|St\.? George)|Castelo de São Jorge|Castillo de San Jorge|[Cc]hâteau (?:de )?Saint-Georges",
     {"en": "https://castelodesaojorge.pt/en/", "pt": "https://castelodesaojorge.pt/", "es": "https://castelodesaojorge.pt/es/", "fr": "https://castelodesaojorge.pt/fr/"}),
    ("ajuda", r"Ajuda (?:National )?Palace|Pal[áa]cio (?:Nacional )?da Ajuda|Palacio (?:Nacional )?de Ajuda|[Pp]alais (?:national )?d(?:'|’|&#x27;)Ajuda",
     mm("ajuda-national-palace", "palacio-nacional-da-ajuda")),
    ("coaches", r"National Coach Museum|Museu Nacional dos Coches", mm("national-coach-museum", "museu-nacional-dos-coches")),
    ("azulejo", r"National (?:Azulejo|Tile) Museum|(?:National )?Tile Museum|Museu Nacional do Azulejo|Museo Nacional del Azulejo|[Mm]usée national de l(?:'|’|&#x27;)[Aa]zulejo",
     mm("national-tile-museum", "museu-nacional-do-azulejo")),
    ("mafra", r"Mafra National Palace|(?:National )?Palace of Mafra|Mafra Library|Mafra Palace|Pal[áa]cio (?:Nacional )?de Mafra|Biblioteca de Mafra|[Pp]alais (?:national )?de Mafra|[Bb]ibliothèque de Mafra",
     mm("national-palace-of-mafra", "palacio-nacional-de-mafra")),
    ("alcobaca", r"Alcobaça Monastery|Monastery of Alcobaça|Mosteiro de Alcobaça|Monasterio de Alcobaça|[Mm]onastère d(?:'|’|&#x27;)Alcobaça",
     mm("alcobaca-monastery", "mosteiro-de-alcobaca")),
    ("batalha", r"Batalha (?:Monastery|Abbey)|Monastery of Batalha|Mosteiro da Batalha|Monasterio de Batalha|[Mm]onastère de Batalha",
     mm("batalha-monastery", "mosteiro-da-batalha")),
    ("tomar", r"Convent of Christ|Convento de Cristo|[Cc]ouvent du Christ", mm("convent-of-christ", "convento-de-cristo")),
    ("sagres", r"Sagres Fortress|Fortress of Sagres|Fortaleza de Sagres|[Ff]orteresse de Sagres", mm("sagres-fortress", "fortaleza-de-sagres")),
    ("fatima", r"(?:Sanctuary|Shrine) (?:of|at) (?:Our Lady of )?F[áa]tima|F[áa]tima (?:Sanctuary|Shrine)|Santu[áa]rio de (?:Nossa Senhora de |Nuestra Señora de )?F[áa]tima|[Ss]anctuaire (?:de )?(?:Notre-Dame de )?F[áa]tima",
     {"en": "https://www.fatima.pt/en", "pt": "https://www.fatima.pt/pt", "es": "https://www.fatima.pt/es", "fr": "https://www.fatima.pt/fr"}),
    ("ossos", r"Chapel of Bones|Capela dos Ossos|Capilla de los Huesos|[Cc]hapelle des Os", {"en": "https://igrejadesaofrancisco.pt/"}),
    ("sintra-park", r"(?:Sintra[- ](?:and )?Cascais) (?:Natural|Nature) Park|Parque Natural (?:de )?Sintra[- ]Cascais|[Pp]arc naturel (?:de )?Sintra[- ]Cascais",
     {"en": "https://natural.pt/protected-areas/parque-natural-sintra-cascais?locale=en", "pt": "https://natural.pt/protected-areas/parque-natural-sintra-cascais?locale=pt"}),
    ("arrabida", r"(?:Serra da )?Arr[áa]bida(?: (?:Natural|Nature) Park)?",
     {"en": "https://natural.pt/protected-areas/parque-natural-arrabida?locale=en", "pt": "https://natural.pt/protected-areas/parque-natural-arrabida?locale=pt"}),
    ("sado", r"Sado [Ee]stuary|[Ee]stu[áa]rio do Sado|[Ee]stuario del Sado|[Ee]stuaire du Sado",
     {"en": "https://natural.pt/protected-areas/reserva-natural-estuario-sado?locale=en", "pt": "https://natural.pt/protected-areas/reserva-natural-estuario-sado?locale=pt"}),
    ("coimbra", r"University of Coimbra|Coimbra University|Universi(?:dade|dad) de Coimbra|[Uu]niversité de Coimbra",
     {"en": "https://visit.uc.pt/en", "pt": "https://visit.uc.pt/pt"}),
    ("bom-jesus", r"Bom Jesus do Monte", {"en": "https://bomjesus.pt/"}),
    ("lello", r"Livraria Lello", {"en": "https://livrarialello.pt/en/", "pt": "https://livrarialello.pt/"}),
    ("serralves", r"Serralves", {"en": "https://www.serralves.pt/en/", "pt": "https://www.serralves.pt/"}),
    ("oceanario", r"Lisbon Oceanarium|Oceanário(?: de Lisboa)?|Oceanarium", {"en": "https://oceanario.pt/en/", "pt": "https://oceanario.pt/"}),
    ("maat", r"\bMAAT\b", {"en": "https://www.maat.pt/en"}),
    ("fado-museum", r"Fado Museum|Museu do Fado|Museo del Fado|[Mm]usée du Fado", {"en": "https://www.museudofado.pt/en", "pt": "https://www.museudofado.pt/"}),
    ("pasteis", r"Pastéis de Belém", {"en": "https://pasteisdebelem.pt/en/", "pt": "https://pasteisdebelem.pt/", "es": "https://pasteisdebelem.pt/es/"}),
    ("etias", r"\bETIAS\b", {l: f"https://travel-europe.europa.eu/{l}/etias" for l in ("en", "pt", "es", "fr")}),
    ("obidos", r"Óbidos", {"en": "https://obidos.pt/"}),
    ("nazare", r"Nazaré", {"en": "https://www.cm-nazare.pt/"}),
    ("cascais", r"(?<!Sintra-)(?<!Sintra )Cascais", {"en": "https://www.visitcascais.com/en", "pt": "https://www.visitcascais.com/pt"}),
]

# "UNESCO" means nothing without a place. It is linked only when the paragraph
# it sits in names exactly one of these, so it can never point at the wrong one.
UNESCO = [(723, r"Sintra"), (505, r"Alcobaça"), (264, r"Batalha"), (265, r"Tomar|Convent of Christ|Convento de Cristo"),
          (361, r"Évora"), (1046, r"Douro"), (1387, r"Coimbra"), (1573, r"Mafra"), (1590, r"Bom Jesus"),
          (263, r"Jer[óo]nimos|Bel[ée]m Tower|Torre de Bel[ée]m|Tower of Bel[ée]m"), (755, r"\bPorto\b|Oporto|Ribeira")]
UNESCO_TEXT = (r"UNESCO World Heritage(?: Sites?)?|World Heritage Site|Património (?:Mundial|da Humanidade)(?: (?:da|pela) UNESCO)?"
               r"|Patrimonio (?:Mundial|de la Humanidad)(?: (?:de|por) la UNESCO)?|patrimoine mondial(?: de l(?:'|’|&#x27;)(?:UNESCO|humanité))?|UNESCO")

BLOCK = re.compile(r"<(p|li)\b[^>]*>.*?</\1>", re.S)
TOKEN = re.compile(r"<[^>]+>|[^<]+")
SHIELD = ("a", "h1", "h2", "h3", "h4", "button", "script", "style", "svg", "time")


def _wrap_first(block, pattern, url):
    """Link the first match in this block's own text, outside anything shielded."""
    out, depth, done = [], 0, False
    for t in TOKEN.findall(block):
        if t.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", t)
            if m and m.group(2).lower() in SHIELD and not t.endswith("/>"):
                depth += -1 if m.group(1) else 1
        elif not done and depth <= 0:
            m = re.search(pattern, t)
            if m:
                t = (t[:m.start()] + f'<a href="{url}" target="_blank" rel="noopener">{m.group(0)}</a>' + t[m.end():])
                done = True
        out.append(t)
    return "".join(out), done


TOWNS = ("cascais", "obidos", "nazare")               # only after the monuments have had their turn
EXTERNAL = re.compile(r'<a [^>]*href="https?://(?!(?:www\.)?(?:lisbonsintratours|lisbontourguide)\.com)[^"]*"')
PER_BLOCK = 3                                          # never a paragraph made of links


def _host(u):
    return re.sub(r"^https?://(www\.)?", "", u).split("/")[0]


def add_links(html, lang="en", cap=6, towns=True):
    """Returns (html, [keys linked]). Links already on the page count towards
    the cap, which is what makes a second run a no-op."""
    present = set(re.findall(r'href="(https?://[^"]+)"', html))
    bare = {p.rstrip("/") for p in present}
    hosts = {_host(u) for u in present}
    shared = ("parquesdesintra.pt", "museusemonumentos.pt", "natural.pt", "whc.unesco.org")
    ours = {_host(u) for _, _, urls in PLACES for u in urls.values()} | {"whc.unesco.org"}
    room = cap - sum(1 for u in present if _host(u) in ours)
    todo = []
    for key, pat, urls in PLACES:
        if any(u.rstrip("/") in bare for u in urls.values()):
            continue
        if _host(urls["en"]) in hosts and _host(urls["en"]) not in shared:
            continue
        todo.append((key, pat, urls.get(lang, urls["en"])))
    used = []
    if "whc.unesco.org" not in hosts:
        todo.append(("unesco", None, None))

    def run(keys, html):
        def do_block(m):
            b = m.group(0)
            if re.search(r"<(?:p|li|ul|ol|button)\b", b[2:]):
                return b                               # a wrapper, not a paragraph
            before = re.sub(r"<a\b[^>]*/>", "", html[:m.start()])
            if max(before.rfind("<a "), before.rfind("<a>")) > before.rfind("</a>"):
                return b                               # inside a card that is itself a link
            text = re.sub(r"<[^>]+>", " ", b)
            if len(text) < 60:
                return b                               # a label or a caption, not prose
            here = len(EXTERNAL.findall(b))
            found = []
            for k, p, u in keys:
                if k in used:
                    continue
                if k == "unesco":
                    ids = [i for i, q in UNESCO if re.search(q, text)]
                    if len(ids) != 1:
                        continue
                    p, u = UNESCO_TEXT, f"{WHC}{lang if lang in ('en', 'fr', 'es') else 'en'}/list/{ids[0]}/"
                hit = re.search(p, text)
                if hit:
                    found.append((hit.start(), k, p, u))
            for _, k, p, u in sorted(found):
                if len(used) >= room or here >= PER_BLOCK:
                    break
                b, ok = _wrap_first(b, p, u)
                if ok:
                    used.append(k)
                    here += 1
            return b
        return BLOCK.sub(do_block, html)

    html = run([t for t in todo if t[0] not in TOWNS], html)
    if towns:
        html = run([t for t in todo if t[0] in TOWNS], html)
    return html, used


# ── lst-site: works on the finished pages ─────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"", "tours", "destinations", "blog", "contact", "about", "privacy-policy", "thank-you", "notrack",
        "group-tour-prices", "pt", "es", "fr", "obrigado", "gracias", "merci", "contacto", "sobre-nos", "sobre-nosotros",
        "a-propos", "politica-de-privacidade", "politica-de-privacidad", "politique-de-confidentialite",
        "destinos", "passeios", "circuitos"}


def parts(rel):
    seg = [x for x in os.path.dirname(rel).split(os.sep) if x and x != "."]
    lang = seg[0] if seg and seg[0] in ("pt", "es", "fr") else "en"
    return lang, seg[1:] if lang != "en" else seg


def do_file(rel):
    lang, seg = parts(rel)
    if not seg or (len(seg) == 1 and seg[0] in SKIP):
        return []
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf-8").read()
    m = re.search(r"<main.*?</main>", s, re.S)
    if not m:
        return []
    main = m.group(0)
    cut = main.find("</section>") + 10                 # the hero is left alone
    body, used = add_links(main[cut:], lang, 6 if len(seg) > 1 else 3, towns=len(seg) > 1)
    # What the hero already links to never matters: nothing up there is a link.
    if used:
        open(p, "w", encoding="utf-8").write(s[:m.start()] + main[:cut] + body + s[m.end():])
    return used


def main(argv):
    rels = [os.path.relpath(os.path.abspath(a), ROOT) for a in argv]
    if not rels:
        for dp, dn, fn in os.walk(ROOT):
            dn[:] = [d for d in dn if d not in (".git", "_build", "node_modules")]
            if "index.html" in fn:
                rels.append(os.path.relpath(os.path.join(dp, "index.html"), ROOT))
    pages = links = 0
    for r in sorted(rels):
        u = do_file(r)
        if u:
            pages += 1; links += len(u); print(f"  {r}: {', '.join(u)}")
    print(f"{links} links on {pages} pages")


if __name__ == "__main__":
    main(sys.argv[1:])
