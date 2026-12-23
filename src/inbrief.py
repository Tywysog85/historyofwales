""""In Brief" boxes: two or three plain sentences with the key dates and names near the top of a page, plus hidden
schema.org labels (who, when, where, sources) that AI tools and search engines read (Ifan, 7 Dec 2026).

Ifan OKed the Owain Glyndŵr preview on 7 Dec 2026 and asked for more: add pages to BRIEF in batches. The story text and the hero and
intro wording stay exactly as they are (they are Ifan's own); the box goes just above "What the labels mean".
build.py calls add(name, text) on every page before the English/Cymraeg split, and ld(name, text) after it.
"""
import html, json, re

# page -> dict(en, cy: the In Brief sentences; about: who, when, where for the hidden labels)
BRIEF = {
    "person-owain-glyndwr.html": dict(
        en="Owain Glyndŵr (c. 1359–c. 1415), heir of the royal houses of Powys and Deheubarth, was proclaimed Prince of Wales in "
           "September 1400 and led the greatest rising for the freedom of Wales since Llywelyn ap Gruffudd. By 1404 he held almost "
           "the whole country: he took Harlech and Aberystwyth, held a parliament at Machynlleth and made a treaty with France. "
           "In the Pennal Letter of 31 March 1406 he set out plans for an independent Welsh Church and two universities, and he was "
           "never captured or betrayed.",
        cy="Cyhoeddwyd Owain Glyndŵr (tua 1359–tua 1415), etifedd tai brenhinol Powys a Deheubarth, yn Dywysog Cymru ym mis Medi "
           "1400, ac arweiniodd y gwrthryfel mwyaf dros ryddid Cymru ers dyddiau Llywelyn ap Gruffudd. Erbyn 1404 roedd yn dal bron "
           "y wlad gyfan: cipiodd Harlech ac Aberystwyth, cynhaliodd senedd ym Machynlleth a gwnaeth gytundeb â Ffrainc. Yn Llythyr "
           "Pennal, 31 Mawrth 1406, cynlluniodd Eglwys Gymreig annibynnol a dwy brifysgol, ac ni chafodd ei ddal na’i fradychu erioed.",
        about=dict(alternateName=["Owain ap Gruffudd", "Owain Glyn Dŵr"], jobTitle="Prince of Wales",
                   homeLocation=["Sycharth", "Glyndyfrdwy"],
                   events=[("Proclaimed Prince of Wales", "1400-09", "Glyndyfrdwy"),
                           ("The parliament at Machynlleth", "1404-06", "Machynlleth"),
                           ("The Pennal Letter", "1406-03-31", "Pennal")])),
}

def _p(en, cy, job=None, events=None, alt=None, home=None):
    return dict(en=en, cy=cy, about=dict(jobTitle=job, events=events or [], alternateName=alt, homeLocation=home))


BRIEF.update({
    "person-rhodri-mawr.html": _p(
        "Rhodri Mawr (died 878) became king of Gwynedd in 844 and, through inheritance and marriage, added Powys and Seisyllwg, "
        "ruling most of Wales. In 856 Rhodri killed the Viking leader Horm, in the years when the Danes were raiding Anglesey, a victory praised as far "
        "away as the court of Charles the Bald. He fell fighting the English in 878, and his descendants ruled Gwynedd, Powys and "
        "Deheubarth for four hundred years.",
        "Daeth Rhodri Mawr (bu farw 878) yn frenin Gwynedd yn 844, a thrwy etifeddiaeth a phriodas ychwanegodd Bowys a Seisyllwg, "
        "gan reoli’r rhan fwyaf o Gymru. Yn 856 lladdodd Rhodri arweinydd y Llychlynwyr, Horm, yn y blynyddoedd pan oedd y Daniaid yn ysbeilio Môn, buddugoliaeth a "
        "ganmolwyd hyd yn oed yn llys Siarl Foel. Syrthiodd wrth ymladd yn erbyn y Saeson yn 878, a bu ei ddisgynyddion yn rheoli "
        "Gwynedd, Powys a Deheubarth am bedwar can mlynedd.",
        "King of Gwynedd, Powys and Seisyllwg", [("Victory over the Vikings and death of Horm", "0856", "Wales")]),
    "person-hywel-dda.html": _p(
        "Hywel Dda (died 950), grandson of Rhodri Mawr, joined Seisyllwg and Dyfed into the kingdom of Deheubarth and by 942 ruled "
        "most of Wales. He made the pilgrimage to Rome in 928 and called the assembly at Whitland that set down the laws of Wales "
        "in one code. Cyfraith Hywel, known for women’s property rights and compensation in place of vengeance, remained the law "
        "of Wales for six hundred years.",
        "Unodd Hywel Dda (bu farw 950), ŵyr Rhodri Mawr, Seisyllwg a Dyfed yn deyrnas Deheubarth, ac erbyn 942 roedd yn rheoli’r "
        "rhan fwyaf o Gymru. Aeth ar bererindod i Rufain yn 928 a galwodd y cynulliad yn Hendy-gwyn a osododd gyfreithiau Cymru "
        "mewn un llyfr. Bu Cyfraith Hywel, sy’n enwog am hawliau eiddo menywod ac am iawndal yn lle dial, yn gyfraith Cymru am "
        "chwe chan mlynedd.",
        "King of Deheubarth", [("Pilgrimage to Rome", "0928", "Rome"), ("The assembly that made the laws of Wales", "0940", "Whitland")]),
    "person-gruffudd-ap-llywelyn.html": _p(
        "Gruffudd ap Llywelyn (died 1063) became king of Gwynedd and Powys in 1039, the year he defeated the Mercians at "
        "Rhyd-y-groes on the Severn. In 1055 he won Deheubarth and burned Hereford, and from then he ruled the whole of Wales, "
        "the only king ever to do so. He was killed by his own men on 5 August 1063.",
        "Daeth Gruffudd ap Llywelyn (bu farw 1063) yn frenin Gwynedd a Phowys yn 1039, y flwyddyn y trechodd y Mersiaid yn "
        "Rhyd-y-groes ar Hafren. Yn 1055 enillodd Ddeheubarth a llosgi Henffordd, ac o hynny ymlaen bu’n rheoli Cymru gyfan, yr "
        "unig frenin erioed i wneud hynny. Fe’i lladdwyd gan ei wŷr ei hun ar 5 Awst 1063.",
        "King of all Wales", [("Battle of Rhyd-y-groes", "1039", "Rhyd-y-groes"), ("Burning of Hereford", "1055-10-24", "Hereford")]),
    "person-owain-gwynedd.html": _p(
        "Owain Gwynedd (c. 1100–1170), son of Gruffudd ap Cynan, ruled Gwynedd from 1137 and pushed its border east to the Dee. "
        "In 1165 he led the princes of Wales against the great army of Henry II, which was driven back from the Berwyn mountains "
        "by Welsh resistance and storms. He was the first ruler to call himself Prince of the Cymry, and he wrote to the King of "
        "France as an equal.",
        "Bu Owain Gwynedd (tua 1100–1170), mab Gruffudd ap Cynan, yn rheoli Gwynedd o 1137 a gwthiodd ei ffin i’r dwyrain hyd "
        "afon Dyfrdwy. Yn 1165 arweiniodd dywysogion Cymru yn erbyn byddin fawr Harri II, a yrrwyd yn ôl o’r Berwyn gan wrthsafiad "
        "y Cymry a’r stormydd. Ef oedd y rheolwr cyntaf i’w alw ei hun yn Dywysog y Cymry, ac ysgrifennodd at Frenin Ffrainc fel "
        "un cydradd ag ef.",
        "King of Gwynedd, Prince of the Cymry", [("Henry II turned back at the Berwyn", "1165", "Berwyn")]),
    "person-gwenllian.html": _p(
        "Gwenllian ferch Gruffydd (c. 1100–1136), daughter of Gruffudd ap Cynan of Gwynedd and wife of Gruffydd ap Rhys of "
        "Deheubarth, led an army against the Norman castle of Kidwelly in 1136 while her husband sought help in Gwynedd. She died "
        "fighting at the place still called Maes Gwenllian, and her son Morgan fell with her. Her death sparked the Great Revolt "
        "across Wales; she was the mother of the Lord Rhys.",
        "Arweiniodd Gwenllian ferch Gruffydd (tua 1100–1136), merch Gruffudd ap Cynan o Wynedd a gwraig Gruffydd ap Rhys o "
        "Ddeheubarth, fyddin yn erbyn castell Normanaidd Cydweli yn 1136 tra oedd ei gŵr yn ceisio cymorth yng Ngwynedd. Bu farw "
        "yn ymladd yn y lle a elwir hyd heddiw yn Faes Gwenllian, a syrthiodd ei mab Morgan gyda hi. Taniodd ei marwolaeth y "
        "Gwrthryfel Mawr drwy Gymru; hi oedd mam yr Arglwydd Rhys.",
        "Princess of Deheubarth", [("Battle at Kidwelly (Maes Gwenllian)", "1136", "Kidwelly")]),
    "person-llywelyn-fawr.html": _p(
        "Llywelyn ab Iorwerth, Llywelyn Fawr (c. 1173–1240), held all of Gwynedd by 1200 and ruled for forty years as the leader "
        "of the princes of Wales. He married Joan, daughter of King John, won rights for Wales in Magna Carta in 1215, and at "
        "Aberdyfi in 1216 shared out the lands of the south among the Welsh princes as their overlord. He died at the abbey of "
        "Aberconwy in 1240.",
        "Roedd Llywelyn ab Iorwerth, Llywelyn Fawr (tua 1173–1240), yn dal Gwynedd gyfan erbyn 1200 a bu’n rheoli am ddeugain "
        "mlynedd fel arweinydd tywysogion Cymru. Priododd Siwan, merch y Brenin John, enillodd hawliau i Gymru yn y Magna Carta "
        "yn 1215, ac yn Aberdyfi yn 1216 rhannodd diroedd y de rhwng tywysogion Cymru fel eu penarglwydd. Bu farw yn abaty "
        "Aberconwy yn 1240.",
        "Prince of Gwynedd", [("The council of Aberdyfi", "1216", "Aberdyfi")]),
    "person-llywelyn-ap-gruffudd.html": _p(
        "Llywelyn ap Gruffudd (c. 1223–1282), grandson of Llywelyn Fawr, won Gwynedd at the battle of Bryn Derwin in 1255 and "
        "united the Welsh princes under him. In the Treaty of Montgomery of 1267 the English crown recognised him as Prince of "
        "Wales. Betrayed near Builth, he was killed at Cilmeri on 11 December 1282, and he is remembered as Ein Llyw Olaf, Our "
        "Last Leader.",
        "Enillodd Llywelyn ap Gruffudd (tua 1223–1282), ŵyr Llywelyn Fawr, Wynedd ym mrwydr Bryn Derwin yn 1255 ac unodd "
        "dywysogion Cymru dan ei arweiniad. Yng Nghytundeb Trefaldwyn yn 1267 cydnabu coron Lloegr ef yn Dywysog Cymru. Wedi ei "
        "fradychu ger Llanfair-ym-Muallt, fe’i lladdwyd yng Nghilmeri ar 11 Rhagfyr 1282, a chofir amdano fel Ein Llyw Olaf.",
        "Prince of Wales", [("Battle of Bryn Derwin", "1255", "Bryn Derwin"), ("Treaty of Montgomery", "1267-09-29", "Montgomery"),
                            ("Death at Cilmeri", "1282-12-11", "Cilmeri")]),
    "person-dewi-sant.html": _p(
        "Dewi Sant, Saint David (died c. 589), the patron saint of Wales, was born to Saint Non near the place now called St "
        "Davids and founded his monastery at Glyn Rhosyn. Rhygyfarch’s Life records that at the synod of Brefi the ground rose "
        "beneath him as he preached. He died on 1 March, now Saint David’s Day, and his last words are remembered as ‘Gwnewch y "
        "pethau bychain’: do the little things.",
        "Ganwyd Dewi Sant (bu farw tua 589), nawddsant Cymru, i Non ger y lle a elwir heddiw yn Dyddewi, a sefydlodd ei fynachlog "
        "yng Nglyn Rhosyn. Yn ôl Buchedd Rhygyfarch, cododd y tir dano wrth iddo bregethu yn synod Brefi. Bu farw ar 1 Mawrth, "
        "Dydd Gŵyl Dewi heddiw, a chofir ei eiriau olaf fel ‘Gwnewch y pethau bychain’.",
        "Patron saint of Wales", [("The synod of Brefi", "0545", "Llanddewi Brefi")], alt=["Saint David", "Dewi"]),
    "person-harri-tudur.html": _p(
        "Harri Tudur (1457–1509), grandson of Owain Tudur of Anglesey, was born at Pembroke Castle and spent fourteen years in "
        "exile, mostly in Brittany. He landed at Mill Bay in Pembrokeshire on 7 August 1485, marched through Wales gathering the Cymry to "
        "him, and won the crown at Bosworth on 22 August under the banner of the red dragon. As King Henry VII he founded the "
        "Tudor dynasty, and the poets hailed him as the Son of Prophecy.",
        "Ganwyd Harri Tudur (1457–1509), ŵyr Owain Tudur o Fôn, yng nghastell Penfro, a bu’n alltud am bedair blynedd "
        "ar ddeg, yn Llydaw gan mwyaf. Glaniodd ym Mae’r Felin yn Sir Benfro ar 7 Awst 1485, gorymdeithiodd drwy Gymru gan gasglu’r Cymry ato, ac "
        "enillodd y goron ym Mosworth ar 22 Awst dan faner y ddraig goch. Fel y Brenin Harri VII sefydlodd linach y Tuduriaid, a "
        "chanodd y beirdd iddo fel y Mab Darogan.",
        "King of England", [("Landing at Mill Bay", "1485-08-07", "Mill Bay, Pembrokeshire"), ("Battle of Bosworth", "1485-08-22", "Bosworth")],
        alt=["Henry VII", "Henry Tudor"]),
    "person-william-morgan.html": _p(
        "William Morgan (c. 1545–1604), born at Tŷ Mawr Wybrnant near Penmachno, translated the whole Bible into Cymraeg while "
        "vicar of Llanrhaeadr-ym-Mochnant. It was printed in 1588, and its prose became the standard for written Cymraeg, keeping "
        "the language strong through the centuries. He became Bishop of Llandaff in 1595 and of St Asaph in 1601.",
        "Cyfieithodd William Morgan (tua 1545–1604), a aned yn Nhŷ Mawr Wybrnant ger Penmachno, y Beibl cyfan i’r Gymraeg tra "
        "oedd yn ficer Llanrhaeadr-ym-Mochnant. Fe’i hargraffwyd yn 1588, a daeth ei ryddiaith yn safon y Gymraeg ysgrifenedig, "
        "gan gadw’r iaith yn gryf drwy’r canrifoedd. Daeth yn Esgob Llandaf yn 1595 ac yn Esgob Llanelwy yn 1601.",
        "Bishop and translator of the Bible", [("The Welsh Bible printed", "1588", "London")], home=["Tŷ Mawr Wybrnant"]),
})


# More boxes live in src/inbrief_*.py files (each with its own BRIEF dict, same shape), one file per batch, so
# threads that grow pages to 10 minutes can add a file without touching this one (Ifan, 7 Dec 2026).
import glob as _glob, importlib as _il, os as _os
for _f in sorted(_glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "inbrief_*.py"))):
    for _k, _v in _il.import_module(_os.path.basename(_f)[:-3]).BRIEF.items():
        BRIEF.setdefault(_k, _v)

CSS = """.in-brief{background:var(--slate);border:1px solid var(--edge);border-left:4px solid var(--red);border-radius:12px;padding:1rem 1.2rem;margin:0 0 1.4rem}
.in-brief .eyebrow{margin:0 0 .35rem}
.in-brief p.ib-txt{margin:0;font-size:1.05rem;line-height:1.6}
"""

_AT = '<details class="evi-what">'
SHOW = True   # Ifan OKed the preview on 7 Dec 2026 and asked for more pages


def add(name, text):
    """Puts the In Brief box on the page, just above "What the labels mean" (or after the hero if that is missing)."""
    b = BRIEF.get(name) if SHOW else None
    at = '<i class="ib-at"></i>'   # a page that says where its box goes (person pages, 7 Dec 2026)
    if not b or 'class="in-brief"' in text:
        return text.replace(at, "")
    box = ('<aside class="in-brief" aria-label="In brief"><p class="eyebrow"><span class="l-en" lang="en">In Brief</span>'
           '<span class="l-cy" lang="cy">Yn Gryno</span></p>'
           f'<p class="ib-txt"><span class="l-en" lang="en">{html.escape(b["en"], False)}</span>'
           f'<span class="l-cy" lang="cy">{html.escape(b["cy"], False)}</span></p></aside>')
    if at in text:
        return text.replace(at, box, 1)
    if _AT in text:
        return text.replace(_AT, box + _AT, 1)
    i = text.find("</header>")
    return text if i < 0 else text[:i + 9] + '<section><div class="wrap">' + box + "</div></section>" + text[i + 9:]


_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
_REFS = re.compile(r'<section class="tight page-refs".*?</section>', re.S)
_LI = re.compile(r"<li\b[^>]*>(.*?)</li>", re.S)


def _sources(text):
    """The page's own reference list, as plain lines (at most 40)."""
    m = _REFS.search(text)
    out = []
    for li in _LI.findall(m.group(0) if m else ""):
        li = re.sub(r'<a\b[^>]*class="[^"]*\b(bs|buy)[^"]*".*?</a>', "", li, flags=re.S)
        s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", li)))
        s = re.sub(r"Buy on Bookshop\.org\s*→|↗", "", s)
        s = re.sub(r"\s+([,.;:)])", r"\1", re.sub(r"\s+", " ", s)).strip(" ·")
        if s and s not in out:
            out.append(s[:300])
    return out[:40]


def _countries():
    with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "place_country.tsv"), encoding="utf-8") as fh:
        return dict(ln.rstrip("\r\n").split("\t") for ln in fh if ln.strip() and not ln.startswith("#"))


COUNTRY = _countries()   # home place -> country code, "-" for an old kingdom or land (Ifan's list, 22 Dec 2026, item 34)
NO_CODE = set()          # places met in this build that are not in the list: named in the build's report


def _home(place):
    """A home place for the hidden labels: its name as written, and its country only where that has been checked."""
    if place not in COUNTRY:
        NO_CODE.add(place)
    c = COUNTRY.get(place, "-")
    return {"@type": "Place", "name": place, **({"address": {"@type": "PostalAddress", "addressCountry": c}} if c != "-" else {})}


_DATE = re.compile(r"^(-?)(\d{1,4})(-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12]\d|3[01]))?)?$")


def _date(d):
    """'578' -> '0578', '1404–1406' -> '1404/1406'; None for words ('Age of Arthur', 'c. 619'): the labels never state as
    exact what the page gives as a tradition or as about."""
    parts = [x.strip() for x in re.split(r"[–/]", str(d))]
    out = []
    for x in parts:
        m = _DATE.match(x)
        if not m:
            return None
        out.append(f"{m.group(1)}{int(m.group(2)):04d}{m.group(3) or ''}")
    return "/".join(out) if len(out) <= 2 else None


def _event(e, d, p):
    d = _date(d)
    return {"@type": "Event", "name": e, **({"startDate": d.split("/")[0]} if d else {}), **({"endDate": d.split("/")[1]} if d and "/" in d else {}),
            **({"location": {"@type": "Place", "name": p}} if str(p or "").strip() else {})}


def _names(v):
    """A list of names; one name written without its list brackets is one name, never its letters."""
    return [x.strip() for x in ([v] if isinstance(v, str) else v or []) if x and x.strip()]


def check():
    """After ld() has run: an In Brief box with its text missing in one language stops the build; home places with no
    country yet are listed."""
    bad = [k for k, b in BRIEF.items() if not (b.get("en") or "").strip() or not (b.get("cy") or "").strip()]
    if bad:
        raise SystemExit(f"IN BRIEF TEXT MISSING in one language on {len(bad)} page(s) (src/inbrief.py): " + ", ".join(bad[:20]))
    if NO_CODE:
        print("Home places with no country yet (check and add them to src/place_country.tsv): " + ", ".join(sorted(NO_CODE)))


def ld(name, text):
    """Adds the hidden labels to the page's structured data: the In Brief as the page's abstract, who/when/where, and
    the sources. name is the page name after the split ('cy/...' for the Cymraeg twin)."""
    cy = name.startswith("cy/")
    b = BRIEF.get(name[3:] if cy else name)
    m = _LD.search(text) if b else None
    if not m:
        return text
    try:
        data = json.loads(m.group(2))
    except ValueError:
        return text
    graph = data.get("@graph") or []
    if not graph:
        return text
    main = graph[0]
    a = b.get("about") or {}
    main["abstract"] = b["cy" if cy else "en"]
    if main.get("@type") == "Person":
        for k in ("alternateName", "jobTitle"):
            if a.get(k):
                main.setdefault(k, _names(a[k]) if k == "alternateName" else a[k])
        if a.get("homeLocation"):
            main.setdefault("homeLocation", [_home(p) for p in _names(a["homeLocation"])])
        if a.get("events"):
            main["subjectOf"] = [_event(e, d, p) for e, d, p in a["events"] if str(e or "").strip()]
    src = _sources(text)
    if src:
        main["citation"] = src
    new = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return text[:m.start(2)] + new + text[m.end(2):]
