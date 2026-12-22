"""Evidence labels: a small tag that says how we know about an event or a person (Ifan, 14 November 2026).

There are exactly three labels, in Ifan's words. Do not add others, and never use "myth", "legend",
"tradition", "later account" or "literary character" as a label (EDITORIAL.md):

  archaeology      known from what has been found in the ground and the monuments that still stand
  early chronicle  handed down in the early chronicles, poems, stories, genealogies and Lives of the saints
  recorded         written down at the time or soon after (inscriptions of the time count as recorded)

Where the labels show:
  - teachers' worksheets: the "match the event to the date" sheets, the pack timelines and the card sort (on screen and printed)
  - the People page cards and the top of every person page
  - the timeline rows of the first five ages (to 1100), on timeline.html and the age pages; after 1100 nearly everything is recorded

How an item gets its label: the defaults below by age, then the lists of exceptions. A new event or person
in the first five ages that does not fit its age's default goes into one of the lists, by its English title
(events) or its slug (people). Everything from 1100 on is "recorded" unless it is in a list.
"""

LABELS = {
    "a": ("archaeology", "archaeoleg"),
    "c": ("early chronicle", "cronicl cynnar"),
    "r": ("recorded", "wedi’i gofnodi"),
    "m": ("Mabinogi", "Mabinogi"),   # Ifan, 4 Dec 2026: Teyrnon only (PERSON_MABINOGI); a label, never a doubt
}
# people who wear "Mabinogi" instead of "early chronicle" (Ifan chose it for Teyrnon after the site review of 4 Dec 2026)
PERSON_MABINOGI = {"teyrnon"}

KEY_EN = [("archaeology", "known from what has been found in the ground and the monuments that still stand"),
          ("early chronicle", "handed down in the early chronicles, poems, stories, genealogies and Lives of the saints (the source and when it was written are named beside the label)"),
          ("recorded", "written down at the time or soon after"),
          ("Mabinogi", "told in the Four Branches of the Mabinogi, the great old prose of the Cymry, kept in the White Book of Rhydderch and the Red Book of Hergest")]
KEY_CY = [("archaeoleg", "yr hyn a wyddom o’r hyn a gafwyd yn y ddaear a’r henebion sy’n dal i sefyll"),
          ("cronicl cynnar", "wedi’i drosglwyddo yn y croniclau cynnar, y cerddi, y storïau, yr achau a bucheddau’r seintiau (enwir y ffynhonnell a phryd y’i hysgrifennwyd wrth ymyl y label)"),
          ("wedi’i gofnodi", "wedi’i ysgrifennu ar y pryd neu’n fuan wedyn"),
          ("Mabinogi", "wedi’i adrodd ym Mhedair Cainc y Mabinogi, hen ryddiaith fawr y Cymry, a gedwir yn Llyfr Gwyn Rhydderch a Llyfr Coch Hergest")]

# The ages where the timeline rows wear a label (before 1100).
# ---------- the Timeline challenge: dates that Welsh (or other) tradition gives (outside recheck, 8 Dec 2026) ----------
# By English title. The game shows the label beside the date, e.g. "c. AD 63 (Glastonbury tradition holds)".
# Never "legend", "myth" or "tale" (EDITORIAL.md).
TRADITION_LABELS = {
    "w": ("Welsh tradition holds", "yn ôl traddodiad Cymru"),
    "g": ("Glastonbury tradition holds", "yn ôl traddodiad Ynys Wydrin"),
    "t": ("tradition holds", "yn ôl traddodiad"),
}
EVENT_TRADITION = {
    "Brutus comes to the Island of Britain": "w",
    "Brân Fendigaid brings the faith from Rome": "w",
    "Joseph of Arimathea comes to Ynys Wydrin": "g",
    "Cunedda comes to Gwynedd": "t",
    "Melangell at Pennant": "t",
    "Gwenfrewi’s well": "t",
    "Madog sails west": "w",
}

EARLY = ("ancient", "britons", "roman", "saints", "kings")

# ---------- events: default by age ----------
EVENT_DEFAULT = {"ancient": "a", "britons": "a", "roman": "r", "saints": "c", "kings": "r"}

# ---------- events: exceptions, by English title ----------
EVENT_CHRONICLE = {
    "Brutus comes to the Island of Britain", "The faith of Christ reaches Britain",
    "Brân Fendigaid brings the faith from Rome", "Joseph of Arimathea comes to Ynys Wydrin",
    "King Lleurwg sends to Rome", "Julius and Aaron", "The Déisi in Dyfed",
    "The songs of Heledd", "Madog sails west", "The laws of Hywel Dda",
}
EVENT_RECORDED = {
    # Britons: Caesar, Tacitus and the Roman writers
    "Caswallon against Caesar", "Caesar writes of the Druids of Britain", "The druids of Môn", "The peoples of Wales",
    # the Age of Saints: writings and inscriptions of the time
    "Rome lets go", "Pelagius", "Patrick goes to Ireland", "A bishop of the Britons in Gaul",
    "Riothamus, king of the Britons, crosses to Gaul", "Gildas writes", "The wisest of kings", "The Tywyn stone",
    "Wales accepts the Roman Easter",
}
EVENT_ARCHAEOLOGY = {
    # Rome's forts, towns, roads and mines
    "A fortress at Usk", "The fortress at Caerleon", "The fort of Segontium", "Roman gold at Dolaucothi",
    "The amphitheatre at Caerleon", "Sarn Helen", "Caerwent, town of the Silures", "A fort at Cardiff", "Caer Gybi",
    # the Age of Saints
    "Offa’s Dyke",
}

# ---------- people: default by age ----------
PERSON_DEFAULT = {"ancient": "a", "britons": "c", "roman": "c", "saints": "c", "kings": "r"}

# ---------- people: exceptions, by slug ----------
PERSON_RECORDED = {
    "caswallon", "cynfelyn",  # Caesar; the coins and the Roman writers
    "caratacus", "buddug", "macsen-wledig", "pelagius",
    "riothamus", "patrick", "gildas", "maelgwn-gwynedd", "samson",
    "garmon",  # Germanus of Auxerre: Prosper of Aquitaine and the Life by Constantius, of his own century
}
PERSON_CHRONICLE = {"madog", "camber"}  # Madog ab Owain Gwynedd; Camber son of Brutus (Geoffrey)
PERSON_ARCHAEOLOGY = {"red-lady-of-paviland"}


# ---------- where an "early chronicle" item comes from, and when it was written (site audit, November 2026) ----------
# "Early chronicle" covers chronicles, poems, stories, genealogies and Lives of the saints. Beside the label we name the
# source itself and when it was written (or the date of the oldest book that holds it), so pupils can see how far
# after the events it was set down. The label words stay Ifan's three; the source line only adds a name and a date.
# Each name below is a real, datable source. An item with no line here simply shows the label alone.
SOURCES = {
    "hb": ("Historia Brittonum, 829", "Historia Brittonum, 829"),
    "ac": ("Annales Cambriae, 10th century", "Annales Cambriae, y 10fed ganrif"),
    "gen": ("Welsh genealogies, 10th–13th century", "achau Cymreig, y 10fed–13eg ganrif"),
    "gildas": ("Gildas, 6th century", "Gildas, y 6ed ganrif"),
    "bede": ("Bede, 731", "Beda, 731"),
    "germanus": ("Life of Germanus, c. 480", "Buchedd Garmon, tua 480"),
    "libpont": ("Liber Pontificalis, 6th century", "Liber Pontificalis, y 6ed ganrif"),
    "glast": ("the history of Glastonbury, 13th century", "hanes Glastonbury, y 13eg ganrif"),
    "lawbooks": ("prefaces of the Welsh law books, 13th century", "rhagymadroddion llyfrau cyfraith Cymru, y 13eg ganrif"),
    "myv": ("Welsh Triads, Myvyrian Archaiology, 1801", "Trioedd Ynys Prydain, Myvyrian Archaiology, 1801"),
    "deisi": ("The Expulsion of the Déisi, 8th century", "Diarddel y Déisi, yr 8fed ganrif"),
    "brychan": ("De Situ Brecheniauc, c. 1200", "De Situ Brecheniauc, tua 1200"),
    "llandaf": ("Book of Llandaf, c. 1125", "Llyfr Llandaf, tua 1125"),
    "samson": ("Life of Samson, 7th–8th century", "Buchedd Samson, y 7fed–8fed ganrif"),
    "cadog": ("Lifris, Life of Cadog, c. 1100", "Lifris, Buchedd Cadog, tua 1100"),
    "dewi": ("Rhygyfarch, Life of David, c. 1090", "Rhygyfarch, Buchedd Dewi, tua 1090"),
    "padarn": ("Life of Padarn, c. 1120", "Buchedd Padarn, tua 1120"),
    "kentigern": ("Jocelyn, Life of Kentigern, c. 1185", "Jocelyn, Buchedd Cyndeyrn, tua 1185"),
    "adomnan": ("Adomnán, Life of Columba, c. 700", "Adomnán, Buchedd Colum Cille, tua 700"),
    "taliesin": ("Book of Taliesin, c. 1350", "Llyfr Taliesin, tua 1350"),
    "aneirin": ("Book of Aneirin, c. 1250", "Llyfr Aneirin, tua 1250"),
    "blackbook": ("Black Book of Carmarthen, c. 1250", "Llyfr Du Caerfyrddin, tua 1250"),
    "redbook": ("Red Book of Hergest, c. 1400", "Llyfr Coch Hergest, tua 1400"),
    "fourbr": ("Four Branches of the Mabinogi, White Book of Rhydderch, c. 1350", "Pedair Cainc y Mabinogi, Llyfr Gwyn Rhydderch, tua 1350"),
    "culhwch": ("Culhwch and Olwen, White Book of Rhydderch, c. 1350", "Culhwch ac Olwen, Llyfr Gwyn Rhydderch, tua 1350"),
    "peredur": ("Peredur, White Book of Rhydderch, c. 1350", "Peredur, Llyfr Gwyn Rhydderch, tua 1350"),
    "geraint": ("Geraint son of Erbin, White Book of Rhydderch, c. 1350", "Geraint fab Erbin, Llyfr Gwyn Rhydderch, tua 1350"),
    "owain": ("Owain, or the Lady of the Fountain, White Book of Rhydderch, c. 1350", "Owain, neu Iarlles y Ffynnon, Llyfr Gwyn Rhydderch, tua 1350"),
    "lludd": ("Lludd and Llefelys, White Book of Rhydderch, c. 1350", "Cyfranc Lludd a Llefelys, Llyfr Gwyn Rhydderch, tua 1350"),
    "macsen": ("The Dream of Macsen Wledig, White Book of Rhydderch, c. 1350", "Breuddwyd Macsen Wledig, Llyfr Gwyn Rhydderch, tua 1350"),
    "triads": ("Welsh Triads, 13th century", "Trioedd Ynys Prydain, y 13eg ganrif"),
    "bonedd": ("Bonedd y Saint, 13th century", "Bonedd y Saint, y 13eg ganrif"),
    "geoffrey": ("Geoffrey of Monmouth, c. 1136", "Sieffre o Fynwy, tua 1136"),
    "hanestal": ("Elis Gruffydd, Hanes Taliesin, 16th century", "Elis Gruffydd, Hanes Taliesin, yr 16eg ganrif"),
    "beuno": ("Life of Beuno, 1346", "Buchedd Beuno, 1346"),
    "gwenfrewi": ("Life of Gwenfrewi, 12th century", "Buchedd Gwenfrewi, y 12fed ganrif"),
    "melangell": ("Life of Melangell, late Middle Ages", "Buchedd Melangell, diwedd yr Oesoedd Canol"),
    "paul": ("Wrmonoc, Life of Paul Aurelian, 884", "Wrmonoc, Buchedd Pol Aurelian, 884"),
    "gwenole": ("Wrdisten, Life of Gwenole, c. 880", "Wrdisten, Buchedd Gwenole, tua 880"),
    "malo": ("Bili, Life of Malo, 9th century", "Bili, Buchedd Malo, y 9fed ganrif"),
    "gwynllyw": ("Life of Gwynllyw, c. 1120", "Buchedd Gwynllyw, tua 1120"),
    "tathan": ("Life of Tathan, 12th century", "Buchedd Tathan, y 12fed ganrif"),
    "brioc": ("Life of Brioc, 11th century", "Buchedd Brioc, yr 11eg ganrif"),
    "carannog": ("Life of Carannog, 12th century", "Buchedd Carannog, y 12fed ganrif"),
    "brynach": ("Life of Brynach, 12th century", "Buchedd Brynach, y 12fed ganrif"),
    "cybi": ("Life of Cybi, 12th century", "Buchedd Cybi, y 12fed ganrif"),
    "petroc": ("Life of Pedrog, 12th century", "Buchedd Pedrog, y 12fed ganrif"),
    "cennydd": ("Life of Cennydd, 14th century", "Buchedd Cennydd, y 14eg ganrif"),
    "maredudd": ("Maredudd ap Rhys, poem, 15th century", "Maredudd ap Rhys, cerdd, y 15fed ganrif"),
    "powel": ("David Powel, Historie of Cambria, 1584", "David Powel, Historie of Cambria, 1584"),
}

# events, by English title (the early-chronicle ones)
EVENT_SRC = {
    "Brutus comes to the Island of Britain": "hb", "The faith of Christ reaches Britain": "gildas",
    "Brân Fendigaid brings the faith from Rome": "myv", "Joseph of Arimathea comes to Ynys Wydrin": "glast",
    "King Lleurwg sends to Rome": "libpont", "Julius and Aaron": "gildas", "The Déisi in Dyfed": "deisi",
    "The Alleluia victory": "germanus", "Cunedda comes to Gwynedd": "hb", "Brychan’s kingdom": "brychan",
    "Saint Dyfrig": "llandaf", "The victory at Badon": ("gildas", "ac"), "The school of Illtud": "samson",
    "Samson sails to Brittany": "samson", "Cadog at Llancarfan": "cadog", "Camlann": "ac",
    "The synod at Llanddewi Brefi": "dewi", "Deiniol at Bangor": "ac", "Maelgwn and the yellow plague": "ac",
    "Padarn at Llanbadarn Fawr": "padarn", "Teilo of Llandeilo": "llandaf", "Llanelwy": "kentigern",
    "Taliesin sings for Urien": "taliesin", "The battle of Arfderydd": "ac", "Death of Saint David": "ac",
    "Urien besieges Lindisfarne": "hb", "Y Gododdin": "aneirin", "The bishops of the Britons stand firm": "bede",
    "Battle of Chester": ("bede", "ac"), "Beuno at Clynnog Fawr": "beuno", "Tewdrig at Tintern": "llandaf",
    "Cadwallon defeats Northumbria": ("bede", "ac"), "Melangell at Pennant": "melangell",
    "Gwenfrewi’s well": "gwenfrewi", "Cadwaladr": "ac", "The songs of Heledd": "redbook",
    "Madog sails west": ("maredudd", "powel"), "The laws of Hywel Dda": "lawbooks",
}

# people, by slug (the early-chronicle ones)
_FOUR = ("pwyll rhiannon pryderi arawn teyrnon cigfa branwen manawydan matholwch efnysien math gwydion gilfaethwy goewin "
         "arianrhod dylan-ail-don lleu blodeuwedd gronw-pebr llwyd-fab-cil-coed").split()
_CULHWCH = "gwenhwyfar gwydre gwalchmai culhwch olwen cai bedwyr glewlwyd mabon gwrhyr menw gwyn-ap-nudd ysbaddaden caw-o-brydyn".split()
PERSON_SRC = dict({s: "fourbr" for s in _FOUR}, **{s: "culhwch" for s in _CULHWCH}, **{
    "beli-mawr": "gen", "lludd": "lludd", "llefelys": "lludd", "bran-fendigaid": ("fourbr", "myv"),
    "lleurwg": "libpont", "julius-and-aaron": "gildas", "cynan-meiriadog": "macsen", "coel-hen": "gen", "arthwys-ap-mar": "gen", "arthur-ap-pedr": "gen", "owain-ddantgwyn": "gen", "cynlas-goch": "gen", "elen-luyddog": "macsen",
    "cunedda": "hb", "brychan": "brychan", "dwynwen": "brychan", "emrys-wledig": ("gildas", "hb"),
    "gwynllyw": "gwynllyw", "gwladys": "gwynllyw", "tathan": "tathan", "briog": "brioc", "gwenole": "gwenole",
    "carannog": "carannog", "pol": "paul", "cadog": "cadog", "brynach": "brynach", "dyfrig": "llandaf",
    "rhun-ap-maelgwn": "gen", "dogfael": "bonedd", "tysul": "bonedd", "seiriol": "bonedd", "tudno": "bonedd",
    "cennydd": "cennydd", "elli": "cadog", "malo": "malo", "pedrog": "petroc", "illtud": "samson",
    "cadwallon-lawhir": "gen", "pabo-post-prydain": "gen", "dyfnwal-hen": "gen", "gwenddolau": "ac",
    "deiniol": "ac", "dewi-sant": "dewi", "non": "dewi", "teilo": "llandaf", "padarn": "padarn", "cybi": "cybi",
    "geraint-fab-erbin": "blackbook", "brochwel-ysgithrog": "gen", "gwrthefyr": "gildas", "clydno-eidyn": "gen",
    "gwyddno-garanhir": "blackbook", "elffin": "hanestal", "cynon-ap-clydno": "aneirin", "cynfarch-oer": "gen",
    "nudd-hael": "triads", "mordaf-hael": "triads", "elidir-mwynfawr": "gen", "eliffer-gosgorddfawr": "gen",
    "talhaearn": "hb", "dunod-fawr": "ac", "aneirin": "hb", "tewdrig": "llandaf", "mynyddog-mwynfawr": "aneirin",
    "asa": "kentigern", "euddogwy": "llandaf", "cyndeyrn": "kentigern", "rhydderch-hael": "adomnan",
    "ceredig-ap-gwallog": "ac", "taliesin": "hb", "urien-rheged": "hb", "owain-ab-urien": "taliesin",
    "myrddin": "blackbook", "cynan-garwyn": "taliesin", "gwallog": "hb", "llywarch-hen": "redbook",
    "cadwallon": "bede", "beuno": "beuno", "rhiainfellt": "hb", "owain-ap-beli": "aneirin",
    "arthur": ("hb", "llandaf"), "meurig-ap-tewdrig": "llandaf", "onbrawst": "llandaf", "rhun-ab-urien": "hb",
    "uthr-bendragon": "taliesin", "eigr": "geoffrey", "madog-ap-uthr": "taliesin", "llacheu": "blackbook",
    "amr": "hb", "medrawd": "ac", "caradog-freichfras": "triads", "tegau-eurfron": "triads", "peredur": "peredur",
    "enid": "geraint", "luned": "owain", "ceridwen": "taliesin", "cadwaladr": "ac", "melangell": "melangell",
    "gwenfrewi": "gwenfrewi", "morgan-mwynfawr": "llandaf", "madog": ("maredudd", "powel"),
})


def _src_text(keys):
    keys = (keys,) if isinstance(keys, str) else keys
    return "; ".join(SOURCES[k][0] for k in keys), "; ".join(SOURCES[k][1] for k in keys)


def _keys(k):
    return k if isinstance(k, str) else "+".join(k)


def event_src_key(ev):
    """The same as event_src, as source keys ("hb", or "gildas+ac") for the browser's copy (DATA.EVSRC + DATA.SRCN)."""
    k = EVENT_SRC.get(ev[5])
    return _keys(k) if k and event_kind(ev) == "c" else None


def person_src_key(p):
    k = PERSON_SRC.get(p[0])
    return _keys(k) if k and person_kind(p) in "cm" else None


def event_src(ev):
    """(English, Welsh) source line for an early-chronicle event, or None."""
    k = EVENT_SRC.get(ev[5])
    return _src_text(k) if k and event_kind(ev) == "c" else None


def person_src(p):
    """(English, Welsh) source line for an early-chronicle person, or None."""
    k = PERSON_SRC.get(p[0])
    return _src_text(k) if k and person_kind(p) in "cm" else None


def event_kind(ev):
    """'a', 'c' or 'r' for an event tuple of data.py."""
    t = ev[5]
    if t in EVENT_CHRONICLE:
        return "c"
    if t in EVENT_RECORDED:
        return "r"
    if t in EVENT_ARCHAEOLOGY:
        return "a"
    return EVENT_DEFAULT.get(ev[0], "r")


def person_kind(p):
    """'a', 'c' or 'r' for a person tuple of data.py."""
    s = p[0]
    if s in PERSON_MABINOGI:
        return "m"
    if s in PERSON_CHRONICLE:
        return "c"
    if s in PERSON_RECORDED:
        return "r"
    if s in PERSON_ARCHAEOLOGY:
        return "a"
    return PERSON_DEFAULT.get(p[1], "r")


def tag(kind, bi, src=None):
    """The small tag, in both languages (bi from build.py). src: the (English, Welsh) source line from event_src/person_src,
    shown in small letters just after the tag: "early chronicle · Annales Cambriae, 10th century"."""
    en, cy = LABELS[kind]
    # hidden brackets, so a screen reader (or a copy) gives "Pontnewydd (archaeology)", not "Pontnewyddarchaeology"
    if not src:
        return f'<span class="evi" data-k="{kind}"><span class="vh"> (</span>{bi(en, cy)}<span class="vh">)</span></span>'
    return (f'<span class="evi" data-k="{kind}"><span class="vh"> (</span>{bi(en, cy)}<span class="vh">: </span></span>'
            f'<span class="evi-src">{bi(*src)}<span class="vh">)</span></span>')


def key(bi):
    """One line that says what the three labels mean (for the worksheets, the People page and the timeline)."""
    def one(items):
        return " · ".join(f'<span class="evi" data-k="{k}">{t}</span> {d}' for k, (t, d) in zip("acrm", items))
    return (f'<p class="evi-key"><span class="l-en" lang="en"><b>How we know:</b> {one(KEY_EN)}.</span>'
            f'<span class="l-cy" lang="cy"><b>Sut rydyn ni’n gwybod:</b> {one(KEY_CY)}.</span></p>')


def what(bi, kind=None):
    """"What the labels mean": a small note that opens under the label on a person page (Ifan, 4 Dec 2026, after the site
    review). Each label explained plainly, side by side, with no ranking. The label on this page comes first."""
    order = "acrm"
    if kind in order:
        order = kind + order.replace(kind, "")
    def li(items):
        m = dict(zip("acrm", items))
        return "".join(f'<li><span class="evi" data-k="{k}">{m[k][0]}</span> {m[k][1]}</li>' for k in order)
    return (f'<details class="evi-what"><summary>{bi("What the labels mean", "Beth mae’r labeli’n ei olygu")}</summary>'
            f'<ul class="l-en" lang="en">{li(KEY_EN)}</ul><ul class="l-cy" lang="cy">{li(KEY_CY)}</ul></details>')


def check(events, people):
    """Stop the build if an exception names an event or person that no longer exists (a title changed)."""
    titles = {ev[5] for ev in events}
    slugs = {p[0] for p in people}
    bad = [t for t in EVENT_CHRONICLE | EVENT_RECORDED | EVENT_ARCHAEOLOGY if t not in titles]
    bad += [s for s in PERSON_RECORDED | PERSON_CHRONICLE | PERSON_ARCHAEOLOGY if s not in slugs]
    bad += [t for t in EVENT_SRC if t not in titles] + [s for s in PERSON_SRC if s not in slugs]
    for k in list(EVENT_SRC.values()) + list(PERSON_SRC.values()):
        bad += [x for x in ((k,) if isinstance(k, str) else k) if x not in SOURCES]
    if bad:
        raise SystemExit("src/evidence.py names events or people that are not on the site: " + ", ".join(sorted(bad)))


CSS = """
.evi { display: inline-block; vertical-align: .1em; font-family: var(--f-mono); font-size: .7rem; font-weight: 400; letter-spacing: .02em; line-height: 1.3;
  padding: .08rem .45rem; border-radius: 999px; border: 1px solid currentColor; white-space: nowrap; font-style: normal; text-transform: none }
.evi[data-k="a"] { color: #8fc3a0 }
.evi[data-k="c"], .evi[data-k="m"] { color: #e8c65a }
.evi[data-k="r"] { color: #9fb8d8 }
.evi-key { font-size: .88rem; color: var(--muted); line-height: 1.8; margin: .4rem 0 1rem }
.evi-key .evi { margin: 0 .15rem }
.evi-what { font-size: .86rem; color: var(--muted); margin: .5rem 0 .2rem; line-height: 1.6 }
.evi-what summary { cursor: pointer; text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--line); width: max-content; max-width: 100% }
.evi-what ul { list-style: none; margin: .4rem 0 0; padding: 0; display: grid; gap: .3rem }
.evi-what .evi { margin-right: .35rem }
.evi-src::before { content: "· "; content: "· " / "" }
.evi-src { font-size: .74rem; font-weight: 400; font-style: italic; color: var(--muted); margin-left: .35rem; letter-spacing: 0; text-transform: none; line-height: 1.35 }
.pk-card .evi-src { display: block; text-align: center; margin: .25rem 0 0 }
.plaque > .evi-src { margin: -.2rem 0 0 }
h3 .evi, h4 .evi, b + .evi, a + .evi { margin-left: .45rem }
.plaque > .evi { justify-self: start }
.person-meta .evi { align-self: center; font-size: .78rem }
.pk-card .evi { display: block; margin: .4rem auto 0; width: max-content }
@media print {
  .evi { color: #000 !important; border-color: #000 !important }
  .evi[data-k="c"], .evi[data-k="m"] { border-style: dashed !important }
  .evi[data-k="a"] { border-style: dotted !important }
  .evi-key, .evi-src { color: #000 !important }
}
"""
