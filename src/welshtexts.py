"""The old Welsh texts: one list of every early Welsh text, poem, tale, chronicle and record, each linked to its page,
and a page of its own (text-<id>.html) for every text that had none.

Ifan asked (16 November 2026), after comparing the site with Mary Jones's index of Welsh texts (maryjones.us/ctexts):
"i want them and everything else Welsh on our site", and "name them all on our site" for the single poems of the old books.

  GROUPS   the sections of texts.html, in order. Each item is (English title, Welsh title, page) where page is a page that
           already exists on the site, or "text-<id>" for a page made here (an "#part" may follow).
  TEXTS    one dict per page made here: id, en, cy, date, dateCy, era, sumEn, sumCy, kept (en, cy), pic (page-top picture).
  PAGES    the words of each page, in the long-read codes ("## " heading, "|| L | R" fact row, "!! key" picture or box,
           [[cite:key]] source), in src/welshtexts_a.py, _b.py and _c.py.
  POEMS    the single poems of the old books, named one by one on texts.html (src/welshtexts_poems.py).
EDITORIAL.md applies: the Welsh are Britons or the Cymry, never "Celts"; Arthur and the old tales are told as Welsh
tradition holds, never "myth" or "legend"; Iolo Morganwg is written of proudly; nothing negative about figures of
Welsh history (Walter Map's chapter on the Welsh is told as the devotion and daring it describes).
"""
from person_long_common import wp, src  # noqa: F401

import welshtexts_a as _A
import welshtexts_b as _B
import welshtexts_c as _C
import welshtexts_d as _D
import welshtexts_e as _E
import welshtexts_f as _F
import welshtexts_g as _G
import welshtexts_h as _H
import welshtexts_i as _I
import welshtexts_j as _J
import welshtexts_k as _K
import welshtexts_l as _L
import welshtexts_m as _M
import welshtexts_n as _N
import welshtexts_o as _O
import welshtexts_p as _Q
import welshtexts_q as _R
import welshtexts_r as _S
import welshtexts_s as _T
import welshtexts_t as _U
import welshtexts_u as _V
import welshtexts_v as _W
import welshtexts_w as _X
import welshtexts_x as _Y
import welshtexts_fp as _FP
import welshtexts_pp as _PP
import welshtexts_poems as _P

TEXTS = _A.TEXTS + _B.TEXTS + _C.TEXTS + _D.TEXTS + _E.TEXTS + _F.TEXTS + _G.TEXTS + _H.TEXTS + _I.TEXTS + _J.TEXTS + _K.TEXTS + _L.TEXTS + _M.TEXTS + _N.TEXTS + _O.TEXTS + _Q.TEXTS + _R.TEXTS + _S.TEXTS + _T.TEXTS + _U.TEXTS + _V.TEXTS + _W.TEXTS + _X.TEXTS + _Y.TEXTS + _FP.TEXTS + _PP.TEXTS
PAGES = {**_A.PAGES, **_B.PAGES, **_C.PAGES, **_D.PAGES, **_E.PAGES, **_F.PAGES, **_G.PAGES, **_H.PAGES, **_I.PAGES, **_J.PAGES, **_K.PAGES, **_L.PAGES, **_M.PAGES, **_N.PAGES, **_O.PAGES, **_Q.PAGES, **_R.PAGES, **_S.PAGES, **_T.PAGES, **_U.PAGES, **_V.PAGES, **_W.PAGES, **_X.PAGES, **_Y.PAGES, **_FP.PAGES, **_PP.PAGES}
FIGS = {**_A.FIGS, **_B.FIGS, **_C.FIGS, **_D.FIGS, **_E.FIGS, **_F.FIGS, **_G.FIGS, **_H.FIGS, **_I.FIGS, **_J.FIGS, **_K.FIGS, **_L.FIGS, **_M.FIGS, **_N.FIGS, **_O.FIGS, **_Q.FIGS, **_R.FIGS, **_S.FIGS, **_T.FIGS, **_U.FIGS, **_V.FIGS, **_W.FIGS, **_X.FIGS, **_Y.FIGS, **_FP.FIGS, **_PP.FIGS}
CITES = {**_A.CITES, **_B.CITES, **_C.CITES, **_D.CITES, **_E.CITES, **_F.CITES, **_G.CITES, **_H.CITES, **_I.CITES, **_J.CITES, **_K.CITES, **_L.CITES, **_M.CITES, **_N.CITES, **_O.CITES, **_Q.CITES, **_R.CITES, **_S.CITES, **_T.CITES, **_U.CITES, **_V.CITES, **_W.CITES, **_X.CITES, **_Y.CITES, **_FP.CITES, **_PP.CITES}
REFS = {**_A.REFS, **_B.REFS, **_C.REFS, **_D.REFS, **_E.REFS, **_F.REFS, **_G.REFS, **_H.REFS, **_I.REFS, **_J.REFS, **_K.REFS, **_L.REFS, **_M.REFS, **_N.REFS, **_O.REFS, **_Q.REFS, **_R.REFS, **_S.REFS, **_T.REFS, **_U.REFS, **_V.REFS, **_W.REFS, **_X.REFS, **_Y.REFS, **_FP.REFS, **_PP.REFS}
POEMS = _P.POEMS
for _k, (_en, _cy) in {**_N.EXTRA, **_O.EXTRA, **_Q.EXTRA, **_R.EXTRA, **_S.EXTRA, **_T.EXTRA, **_U.EXTRA, **_V.EXTRA, **_W.EXTRA, **_X.EXTRA, **_Y.EXTRA}.items():  # the whole Welsh text added to pages that were already on the site
    PAGES[_k] = dict(PAGES[_k], pEn=PAGES[_k]["pEn"] + _en, pCy=PAGES[_k]["pCy"] + _cy)
BY_ID = {t["id"]: t for t in TEXTS}
for _t in TEXTS:
    assert _t["id"] in PAGES, f"welshtexts: no PAGES entry for {_t['id']}"
    assert len(PAGES[_t["id"]]["pEn"]) == len(PAGES[_t["id"]]["pCy"]), f"welshtexts: {_t['id']} has different numbers of English and Welsh paragraphs"

import welshtexts_redprose as _RP  # noqa: E402  the short Red Book prose pieces (Ifan, 18 Nov 2026)
TEXTS = TEXTS + _RP.TEXTS
PAGES = {**PAGES, **_RP.PAGES}
FIGS = {**FIGS, **_RP.FIGS}
CITES = {**CITES, **_RP.CITES}
REFS = {**REFS, **_RP.REFS}
BY_ID.update({t["id"]: t for t in _RP.TEXTS})
import os as _os  # noqa: E402
import poembox as _PB  # noqa: E402
_EN_DIR = _os.path.join(_os.path.dirname(__file__), "poems_en")
# My own English for the Poets of the Princes (Ifan, 18 Nov 2026): src/poems_en/<id>.en, the same number of lines as the
# Welsh, a blank line between groups; the Welsh is split at the same places so each group sits beside its English.
for _f in sorted(_os.listdir(_EN_DIR)) if _os.path.isdir(_EN_DIR) else []:
    _id = _f[:-3]
    _key = f"gg-{_id}"
    _en = open(_os.path.join(_EN_DIR, _f), encoding="utf-8").read().strip("\n").split("\n")
    _title, _w, _tr, _where, _url, _kw = _PB.ARGS[FIGS[_key]]
    _w = [x for x in _w if x]
    assert len([x for x in _en if x]) == len(_w), f"poems_en/{_f}: {len([x for x in _en if x])} English lines, {len(_w)} Welsh"
    _it = iter(_w)
    _w2 = [next(_it) if x else "" for x in _en]
    FIGS[_key] = _PB.full(_title, _w2, _en, (_where[0] + "; English translation my own", _where[1] + "; cyfieithiad Saesneg gennyf i"), _url,
                          key=("The whole poem: the Welsh, then my English translation", "Y gerdd gyfan: y Gymraeg, yna fy nghyfieithiad Saesneg"))
    PAGES[_id] = dict(PAGES[_id],
                      pEn=[x.replace("No English translation stands beside it: the guide at the top of the page says what the poem is about.",
                                     "The English beside it is my own, made for this page: close and plain, and in the hardest lines a careful best reading.") for x in PAGES[_id]["pEn"]],
                      pCy=[x.replace("Nid oes cyfieithiad Saesneg wrth ei ochr: mae’r arweiniad ar ben y dudalen yn dweud am beth y mae’r gerdd.",
                                     "Fy nghyfieithiad i yw’r Saesneg wrth ei ochr, a wnaed i’r dudalen hon: agos a phlaen, ac yn y llinellau anoddaf y darlleniad gorau y gallaf ei roi.") for x in PAGES[_id]["pCy"]])
# Evan Evans (Ieuan Fardd) printed English prose versions of these poems in Some Specimens of the Poetry of the Antient
# Welsh Bards, 1764 (Gwalchmai 28 Nov 2026; the other six checked against the book 21 Dec 2026): credited, my English kept.
for _id in ("gwalchmai-tal-moelfre", "hirlas", "benfras-gwr-a-wnaeth", "einion-ap-gwgon-llywelyn", "einion-gwalchmai-marwnad-nest",
            "prydydd-moch-canu-mawr", "llygad-gwr-bymhawdl"):
    if _id in PAGES:
        PAGES[_id] = dict(PAGES[_id],
            pEn=[x.replace("The English beside it is my own, made for this page: close and plain, and in the hardest lines a careful best reading.", "Evan Evans, Ieuan Fardd, printed an English prose version of it in 1764, in his Some Specimens of the Poetry of the Antient Welsh Bards.[[cite:ev-specimens-1764]] " + "The English beside it is my own, made for this page: close and plain, and in the hardest lines a careful best reading.") for x in PAGES[_id]["pEn"]],
            pCy=[x.replace("Fy nghyfieithiad i yw’r Saesneg wrth ei ochr, a wnaed i’r dudalen hon: agos a phlaen, ac yn y llinellau anoddaf y darlleniad gorau y gallaf ei roi.", "Argraffodd Evan Evans, Ieuan Fardd, fersiwn Saesneg ohoni mewn rhyddiaith yn 1764, yn ei Some Specimens of the Poetry of the Antient Welsh Bards.[[cite:ev-specimens-1764]] " + "Fy nghyfieithiad i yw’r Saesneg wrth ei ochr, a wnaed i’r dudalen hon: agos a phlaen, ac yn y llinellau anoddaf y darlleniad gorau y gallaf ei roi.") for x in PAGES[_id]["pCy"]])
import welshtexts_full as _WF  # noqa: E402  whole texts added to pages that had only a guide (Ifan, 18 Nov 2026)
FIGS = {**FIGS, **_WF.FIGS}
for _k, (_en, _cy) in _WF.EXTRA.items():
    PAGES[_k] = dict(PAGES[_k], pEn=PAGES[_k]["pEn"] + _en, pCy=PAGES[_k]["pCy"] + _cy)
# Older English versions credited before my own English (sycharth: fact-check p2-04, 7 Dec 2026; the rest read in the books, 22 Dec 2026)
_OLDER = {
    "sycharth": ("George Borrow printed a free English verse version of it in Wild Wales in 1862.",
                 "Argraffodd George Borrow fersiwn Saesneg rhydd ar fydr ohono yn Wild Wales yn 1862."),
    "third-triads": ("William Probert printed an English translation of these triads in The Ancient Laws of Cambria in 1823.[[cite:wpr-title]]",
                     "Argraffodd William Probert gyfieithiad Saesneg o’r trioedd hyn yn The Ancient Laws of Cambria yn 1823.[[cite:wpr-title]]"),
    "llafurwr": ("Alfred Perceval Graves printed an English verse version of it, The Labourer, in Welsh Poetry Old and New in 1912.[[cite:wf-graves-labourer]]",
                 "Argraffodd Alfred Perceval Graves fersiwn Saesneg ar fydr ohono, The Labourer, yn Welsh Poetry Old and New yn 1912.[[cite:wf-graves-labourer]]"),
}
CITES["wf-graves-labourer"] = dict(
    short=("Graves, Welsh Poetry Old and New, 1912", "Graves, Welsh Poetry Old and New, 1912"), t="The Labourer",
    by=("Alfred Perceval Graves, Welsh Poetry Old and New in English Verse, Longmans, 1912", "Alfred Perceval Graves, Welsh Poetry Old and New in English Verse, Longmans, 1912"),
    note=("Iolo Goch’s poem in English verse, pp. 34–36.", "Cerdd Iolo Goch ar fydr yn Saesneg, tt. 34–36."),
    url="https://archive.org/details/welshpoetryoldne00graviala", lang="en")
for _k, (_en, _cy) in _OLDER.items():
    _a, _b = "The English beside it is my own: a plain", "Fy nghyfieithiad i yw’r Saesneg wrth ei ochr: trosiad plaen"
    assert sum(_a in x for x in PAGES[_k]["pEn"]) == 1 and sum(_b in x for x in PAGES[_k]["pCy"]) == 1, f"welshtexts: {_k} has no 'my own English' line"
    PAGES[_k] = dict(PAGES[_k], pEn=[x.replace(_a, f"{_en} {_a}") for x in PAGES[_k]["pEn"]], pCy=[x.replace(_b, f"{_cy} {_b}") for x in PAGES[_k]["pCy"]])
if "marwnad-llywelyn" in PAGES:  # Richard Williams's abridged English verse in Edward Jones's Bardic Museum, 1809, p. 42 (Ifan, 10 Dec 2026)
    PAGES["marwnad-llywelyn"] = dict(PAGES["marwnad-llywelyn"],
        pEn=[x.replace("The English beside it is my own, made for this page: close and plain, and in the hardest lines a careful best reading.",
                       "An abridged English verse translation was in print by 1809.[[cite:ml-bardic-1809]] The English alongside the full Cymraeg text here is my own.") for x in PAGES["marwnad-llywelyn"]["pEn"]],
        pCy=[x.replace("Fy nghyfieithiad i yw’r Saesneg wrth ei ochr, a wnaed i’r dudalen hon: agos a phlaen, ac yn y llinellau anoddaf y darlleniad gorau y gallaf ei roi.",
                       "Roedd cyfieithiad Saesneg byrrach ar fydr mewn print erbyn 1809.[[cite:ml-bardic-1809]] Fy Saesneg fy hun yw’r Saesneg ochr yn ochr â’r testun Cymraeg llawn yma.") for x in PAGES["marwnad-llywelyn"]["pCy"]])
import treasures_text as _TT  # noqa: E402  the fuller page on the Thirteen Treasures text (Ifan, 19 Nov 2026)
FIGS = {**FIGS, **_TT.FIGS}
CITES = {**CITES, **_TT.CITES}
REFS["text-treasures"] = dict(items=_TT.REFS + [i for i in REFS["text-treasures"]["items"] if i not in _TT.REFS])
import ms_images as _MS  # noqa: E402  photographs of the manuscript pages that hold the texts
FIGS = {**FIGS, **_MS.FIGS}
CITES = {**CITES, **_MS.CITES}
for _k, (_en, _cy) in _MS.EXTRA.items():
    if _k == "treasures":  # printed in 1802; the page shows the manuscript in its own words (src/treasures_text.py)
        continue
    PAGES[_k] = dict(PAGES[_k], pEn=PAGES[_k]["pEn"] + _en, pCy=PAGES[_k]["pCy"] + _cy)
import textintro as _TI  # noqa: E402  companion introductions before the old texts (Ifan, 23 Nov 2026), src/textintro_*.py
CITES = {**CITES, **_TI.CITES}
for _k, _v in _TI.INTRO.items():
    if _k not in PAGES:
        raise SystemExit(f"src/textintro_*.py: no old-text page '{_k}' to introduce")
    PAGES[_k] = _TI.insert(PAGES[_k], _v)

# page-top pictures: a picture ref, or the name of another page whose picture to share
PICS = {t["id"]: t["pic"] for t in TEXTS}

T = lambda i: f"text-{i}"  # noqa: E731

GROUPS = [
    dict(id="oldwelsh", en="The oldest written Welsh", cy="Yr Hen Gymraeg ysgrifenedig hynaf", era="saints",
         introEn="Before the great books of the Middle Ages, Welsh was already being written: verses in the margins of Latin books, notes between the lines, words cut in stone.",
         introCy="Cyn llyfrau mawr yr Oesoedd Canol, roedd y Gymraeg eisoes yn cael ei hysgrifennu: penillion ar ymylon llyfrau Lladin, nodiadau rhwng y llinellau, geiriau wedi’u torri mewn carreg.",
         items=[("The Juvencus englynion", "Englynion y Juvencus", "book-juvencus"),
                ("The englyn on Padarn’s staff", "Englyn ffon Padarn", T("padarn")),
                ("Snow on the mountain: an Old Welsh englyn", "Eiry mynydd: englyn Hen Gymraeg", T("eiri")),
                ("The Surexit memorandum in the St Chad Gospels", "Cofnod Surexit yn Efengylau Teilo", "book-llandeilo"),
                ("Breint Teilo, the privilege of Teilo", "Breint Teilo", T("teilo")),
                ("The Computus Fragment", "Darn y Cyfrifiadur", "book-computus"),
                ("The Welsh notes on weights and measures", "Y nodiadau Cymraeg ar bwysau a mesurau", T("demensuris")),
                ("The Tywyn stone", "Carreg Tywyn", "event-the-tywyn-stone"),
                ("The Pillar of Eliseg", "Colofn Eliseg", "place-eliseg")]),
    dict(id="books", en="The great books", cy="Y llyfrau mawr", era="medieval",
         introEn="The manuscripts that kept the poems and stories of the Welsh. Every single poem in them is named further down this page.",
         introCy="Y llawysgrifau a gadwodd gerddi a chwedlau’r Cymry. Enwir pob cerdd unigol ynddynt yn is i lawr y dudalen hon.",
         items=[("The Book of Aneirin", "Llyfr Aneirin", "book-aneirin"),
                ("The Book of Taliesin", "Llyfr Taliesin", "book-taliesin"),
                ("The Black Book of Carmarthen", "Llyfr Du Caerfyrddin", "book-black"),
                ("The White Book of Rhydderch", "Llyfr Gwyn Rhydderch", "book-white"),
                ("The Red Book of Hergest", "Llyfr Coch Hergest", "book-red")]),
    dict(id="mabinogion", en="The Mabinogion", cy="Y Mabinogion", era="medieval",
         introEn="The eleven great stories of medieval Wales, each with its own guide.",
         introCy="Un chwedl ar ddeg fawr Cymru’r Oesoedd Canol, pob un â’i chanllaw ei hun.",
         items=[("Pwyll, Prince of Dyfed", "Pwyll Pendefig Dyfed", "mabinogi-pwyll"),
                ("Branwen, daughter of Llŷr", "Branwen ferch Llŷr", "mabinogi-branwen"),
                ("Manawydan, son of Llŷr", "Manawydan fab Llŷr", "mabinogi-manawydan"),
                ("Math, son of Mathonwy", "Math fab Mathonwy", "mabinogi-math"),
                ("Lludd and Llefelys", "Cyfranc Lludd a Llefelys", "mabinogi-lludd"),
                ("The Dream of Macsen Wledig", "Breuddwyd Macsen Wledig", "mabinogi-macsen"),
                ("Culhwch and Olwen", "Culhwch ac Olwen", "mabinogi-culhwch"),
                ("The Dream of Rhonabwy", "Breuddwyd Rhonabwy", "mabinogi-rhonabwy"),
                ("Owain, or the Lady of the Fountain", "Owain, neu Iarlles y Ffynnon", "mabinogi-owain"),
                ("Peredur, son of Efrog", "Peredur fab Efrog", "mabinogi-peredur"),
                ("Geraint, son of Erbin", "Geraint fab Erbin", "mabinogi-geraint")]),
    dict(id="tales", en="More stories of the old Welsh", cy="Rhagor o chwedlau’r hen Gymry", era="saints",
         introEn="Shorter stories kept in the manuscripts beside the Mabinogion: of Arthur, Taliesin, Maelgwn and the heroes of the North.",
         introCy="Chwedlau byrrach a gadwyd yn y llawysgrifau wrth ochr y Mabinogion: am Arthur, Taliesin, Maelgwn ac arwyr y Gogledd.",
         items=[("The deceiving of Huan", "Twyll Huan", T("huan")),
                ("Arthur and Caledfwlch", "Arthur a Chaledfwlch", T("caledfwlch")),
                ("The grave of Arthur", "Bedd Arthur", T("burial")),
                ("The Holy Oil", "Yr Olew Bendigaid", T("oil")),
                ("Hanes Taliesin", "Hanes Taliesin", "mabinogi-taliesin"),
                ("King March’s ears", "Clustiau March", T("march")),
                ("Trystan and Esyllt", "Trystan ac Esyllt", T("trystan")),
                ("Urien and Modron", "Urien a Modron", T("modron")),
                ("The Life of Collen", "Buchedd Collen", T("collen")),
                ("Myrddin the Wild", "Myrddin Wyllt", T("myrddin-wyllt")),
                ("Arthur and Huail son of Caw", "Arthur a Huail fab Caw", T("huail")),
                ("How Maelgwn became king", "Am ddewis brenin", T("maelgwn")),
                ("The privileges of Arfon", "Breiniau Arfon", T("arfon")),
                ("The death of Drudwas", "Marwnad Drudwas", T("drudwas")),
                ("The death of Maelgwn Gwynedd", "Marwolaeth Maelgwn Gwynedd", "event-maelgwn-and-the-yellow-plague"),
                ("The cause of the battle of Arfderydd", "Achos brwydr Arfderydd", "event-the-battle-of-arfderydd"),
                ("The answer of Dunod", "Ateb Dunod", T("dunod")),
                ("Iolo Goch’s speech", "Araith Iolo Goch", "person-iolo-goch"),
                ("The giants of Wales", "Cewri Cymru", T("giants")),
                ("The oldest animals", "Yr Anifeiliaid Hynaf", T("animals"))]),
    dict(id="saints-lives", en="The lives of the saints", cy="Bucheddau’r saint", era="saints",
         introEn="The Lives of the Welsh saints, written in Latin and in Welsh in the Middle Ages: Dewi and Beuno, Gwenfrewi and her well, Cadog, Illtud and their schools, and the saints of the sea coasts.",
         introCy="Bucheddau’r saint Cymreig, a ysgrifennwyd yn Lladin ac yn Gymraeg yn yr Oesoedd Canol: Dewi a Beuno, Gwenfrewi a’i ffynnon, Cadog, Illtud a’u hysgolion, a saint glannau’r môr.",
         items=[("The Welsh Life of Dewi", "Buchedd Dewi", T("buchedd-dewi")),
                ("Rhygyfarch’s Life of Dewi", "Buchedd Dewi gan Rygyfarch", T("vita-davidis")),
                ("The Welsh Life of Beuno", "Buchedd Beuno", T("buchedd-beuno")),
                ("The Life of Gwenfrewi", "Buchedd Gwenfrewi", T("vita-gwenfrewi")),
                ("Lifris’s Life of Cadog", "Buchedd Cadog gan Lifris", T("vita-cadoci")),
                ("The Life of Gwynllyw", "Buchedd Gwynllyw", T("vita-gwynllyw")),
                ("The Life of Tathyw", "Buchedd Tathyw", T("vita-tathyw")),
                ("The Life of Illtud", "Buchedd Illtud", T("vita-illtud")),
                ("The Life of Padarn", "Buchedd Padarn", T("vita-padarn")),
                ("The Life of Cybi", "Buchedd Cybi", T("vita-cybi")),
                ("The Life of Brynach", "Buchedd Brynach", T("vita-brynach")),
                ("The Life of Carannog", "Buchedd Carannog", T("vita-carannog")),
                ("The Life of Collen", "Buchedd Collen", T("collen")),
                ("The descent of the saints", "Bonedd y Saint", T("saints-descent"))]),
    dict(id="foreign", en="Stories from abroad, told in Welsh", cy="Chwedlau o dramor, yn Gymraeg", era="medieval",
         introEn="The scholars of medieval Wales put the great stories of Europe into Welsh: the Seven Sages, Charlemagne and Roland, the Holy Grail, Bevis, Troilus.",
         introCy="Rhoddodd ysgolheigion Cymru’r Oesoedd Canol storïau mawr Ewrop yn Gymraeg: y Saith Doethion, Siarlymaen a Rolant, y Greal Sanctaidd, Bown, Troelus.",
         items=[("The Seven Sages of Rome", "Chwedlau Seith Doethon Rufein", T("sages")),
                ("The Prophecy of the Sibyl", "Proffwydoliaeth Sibli Ddoeth", T("sibyl")),
                ("The Chronicle of Turpin", "Cronicl Turpin", T("charlemagne") + "#turpin"),
                ("The Romance of Otuel", "Rhamant Otfel", T("charlemagne") + "#otfel"),
                ("The Song of Roland", "Cân Rolant", T("charlemagne") + "#rolant"),
                ("The Pilgrimage of Charlemagne", "Pererindod Siarlymaen", T("charlemagne") + "#pererindod"),
                ("Amlyn and Amig", "Cymdeithas Amlyn ac Amig", T("amlyn")),
                ("The Holy Grail", "Y Seint Greal", T("greal")),
                ("Bevis of Hampton", "Ystorya Bown de Hamtwn", T("bown")),
                ("The Land of Prester John", "Gwlad Ieuan Fendigaid", T("prester")),
                ("Troilus and Cressida", "Troelus a Chresyd", T("troelus"))]),
    dict(id="map", en="The Welsh stories of Walter Map", cy="Chwedlau Cymreig Walter Map", era="medieval",
         introEn="Walter Map, a man of the March who called the Welsh his fellow countrymen, wrote down these stories about 1180 in his Courtiers’ Trifles.",
         introCy="Ysgrifennodd Walter Map, gŵr o’r Mers a alwai’r Cymry yn gydwladwyr iddo, y chwedlau hyn tua 1180 yn ei Fân Chwedlau’r Llyswyr.",
         items=[("King Herla", "Y Brenin Herla", T("walter-map") + "#herla"),
                ("Elias the hermit", "Elias y meudwy", T("walter-map") + "#elias"),
                ("Cadog the king", "Cadog Frenin", T("walter-map") + "#cadog"),
                ("The devotion of the Welsh", "Defosiwn y Cymry", T("walter-map") + "#devotion"),
                ("Gwestin and the maidens of the lake", "Gwestin a morwynion y llyn", T("walter-map") + "#gwestin"),
                ("Gado the valiant", "Gado ddewr", T("walter-map") + "#gado")]),
    dict(id="later", en="Stories of the land", cy="Straeon y tir", era="revival",
         items=[("The drowning of Cantre’r Gwaelod", "Boddi Cantre’r Gwaelod", "legend-cantre"),
                ("Amaethon son of Dôn and the Battle of the Trees", "Amaethon fab Dôn a Chad Goddau", T("amaethon"))]),
    dict(id="poems", en="Short poems and wise sayings", cy="Cerddi byrion a dywediadau doeth", era="kings",
         introEn="Englynion and gnomic verse: the months of the year, the graves of the heroes, the signs of the weather, the sayings of the wise.",
         introCy="Englynion a chanu gwirebol: misoedd y flwyddyn, beddau’r arwyr, arwyddion y tywydd, dywediadau’r doethion.",
         items=[("Peiryan Faban, a poem in the voice of Myrddin", "Peiryan Faban", T("peirian")),
                ("Coronog Faban, the crowned child", "Coronog Faban", T("coronog")),
                ("Arthur and the eagle", "Ymddiddan Arthur a’r Eryr", T("eagle")),
                ("The death of Duran son of Arthur", "Marwnad Duran", T("duran")),
                ("Melwas and Gwenhwyfar", "Ymddiddan Melwas a Gwenhwyfar", T("melwas")),
                ("The stanzas of the Battle of the Trees", "Englynion Cad Goddau", T("amaethon")),
                ("The stanzas of ‘Have you heard?’", "Englynion y Clywaid", T("clywaid")),
                ("The stanzas of the months", "Englynion y Misoedd", T("months")),
                ("The stanzas of the graves", "Englynion y Beddau", T("graves")),
                ("I heard a crane", "Clywais garan", T("crane")),
                ("The Bidiau", "Y Bidiau", T("bidiau")),
                ("The death of Cynddylan", "Marwnad Cynddylan", T("cynddylan")),
                ("In praise of Cadwallon", "Moliant Cadwallon", T("cadwallon")),
                ("The flood of the Braint", "Gofara Braint", T("braint")),
                ("The counsel of Addaon", "Cyssul Addaon", T("addaon")),
                ("The signs of the year", "Arwyddion y flwyddyn", T("auguries")),
                ("The Thirteen Treasures of the Island of Britain", "Tri Thlws ar Ddeg Ynys Prydain", T("treasures")),
                ("The horn of Brân Galed", "Corn Brân Galed o’r Gogledd", T("branhorn")),
                ("A charm to Gwyn ap Nudd", "Gweddi i Wyn ap Nudd", T("gwyn"))]),
    dict(id="triads", en="The Triads", cy="Y Trioedd", era="medieval",
         items=[("The Triads of the Horses", "Trioedd y Meirch", T("horses")),
                ("The Triads of the Red Book", "Trioedd y Llyfr Coch", "triads"),
                ("The Triads of Peniarth 54", "Trioedd Peniarth 54", T("pen54")),
                ("The Triads of the North", "Trioedd y Gogledd", "story-hen-ogledd"),
                ("The twenty-four knights of Arthur’s court", "Pedwar marchog ar hugain llys Arthur", T("knights")),
                ("The triads of music", "Trioedd Cerdd", T("bardic"))]),
    dict(id="poets", en="The first poets", cy="Y beirdd cyntaf", era="saints",
         items=[("Aneirin", "Aneirin", "person-aneirin"),
                ("Taliesin", "Taliesin", "person-taliesin"),
                ("Myrddin", "Myrddin", "person-myrddin"),
                ("Llywarch Hen", "Llywarch Hen", "person-llywarch-hen"),
                ("The poet of the Juvencus", "Bardd y Juvencus", "book-juvencus"),
                ("Saint Elaeth, king and poet", "Sant Elaeth, brenin a bardd", T("elaeth")),
                ("Dafydd ap Gwilym", "Dafydd ap Gwilym", "person-dafydd-ap-gwilym")]),
    dict(id="princes", en="The Poets of the Princes", cy="Beirdd y Tywysogion", era="medieval",
         introEn="The court poets who sang for the princes of Gwynedd, Powys and Deheubarth, from Meilyr Brydydd in the days of Gruffudd ap Cynan to the elegies for Llywelyn in 1282.",
         introCy="Y beirdd llys a ganai i dywysogion Gwynedd, Powys a’r Deheubarth, o Feilyr Brydydd yn oes Gruffudd ap Cynan hyd y marwnadau i Lywelyn yn 1282.",
         items=[("The Hendregadredd Manuscript", "Llawysgrif Hendregadredd", "book-hendregadredd"),
                ("Meilyr’s elegy for Gruffudd ap Cynan", "Marwnad Gruffudd ap Cynan", T("meilyr-gruffudd")),
                ("Meilyr’s deathbed poem", "Marwysgafn Meilyr Brydydd", T("marwysgafn-meilyr")),
                ("Gwalchmai’s boast", "Gorhoffedd Gwalchmai", T("gorhoffedd-gwalchmai")),
                ("Hywel ab Owain Gwynedd’s boast", "Gorhoffedd Hywel ab Owain Gwynedd", T("gorhoffedd-hywel")),
                ("The Hirlas of Owain", "Hirlas Owain", T("hirlas")),
                ("Cynddelw’s elegy for Madog ap Maredudd", "Marwnad Madog ap Maredudd", T("marwnad-madog")),
                ("Gwynfardd’s song to Dewi", "Canu i Ddewi", T("canu-dewi")),
                ("Prydydd y Moch’s songs to Llywelyn the Great", "Canu Prydydd y Moch i Lywelyn Fawr", T("canu-llywelyn")),
                ("The poems of Dafydd Benfras", "Gwaith Dafydd Benfras", T("benfras")),
                ("The Birth of Christ, by Madog ap Gwallter", "Geni Crist, gan Madog ap Gwallter", T("geni-crist")),
                ("Hywel Foel’s poems for Owain Goch", "Awdlau Hywel Foel i Owain Goch", T("owain-goch")),
                ("Bleddyn Fardd’s elegies for the last princes", "Marwnadau Bleddyn Fardd i’r tywysogion olaf", T("bleddyn")),
                ("The elegy for Llywelyn ap Gruffudd", "Marwnad Llywelyn ap Gruffudd", T("marwnad-llywelyn"))]),
    dict(id="cywyddwyr", en="The cywyddwyr, poem by poem", cy="Y cywyddwyr, cerdd wrth gerdd", era="glyndwr",
         introEn="The Poets of the Nobility, who sang in cywyddau for the Welsh gentry after the princes fell, from Dafydd ap Gwilym and Iolo Goch to the poets of the Tudor age.",
         introCy="Beirdd yr Uchelwyr, a ganai gywyddau i uchelwyr Cymru wedi cwymp y tywysogion, o Ddafydd ap Gwilym ac Iolo Goch hyd feirdd oes y Tuduriaid.",
         items=[("Dafydd ap Gwilym and his poems", "Dafydd ap Gwilym a’i gerddi", "event-dafydd-ap-gwilym"),
                ("Iolo Goch’s Sycharth", "Sycharth, gan Iolo Goch", T("sycharth")),
                ("Iolo Goch’s poem of Owain Glyndŵr’s lineage", "Achau Owain Glyndŵr, gan Iolo Goch", T("achau-owain")),
                ("The Ploughman, by Iolo Goch", "Y Llafurwr, gan Iolo Goch", T("llafurwr")),
                ("Iolo Goch’s elegy for Dafydd ap Gwilym", "Marwnad Dafydd ap Gwilym, gan Iolo Goch", T("marwnad-dafydd")),
                ("Iolo Goch’s praise of Sir Hywel y Fwyall", "Moliant Syr Hywel y Fwyall, gan Iolo Goch", T("hywel-fwyall")),
                ("The burial of Ithel ap Robert, by Iolo Goch", "Claddu Ithel ap Robert, gan Iolo Goch", T("claddu-ithel")),
                ("The elegy for Lleucu Llwyd, by Llywelyn Goch", "Marwnad Lleucu Llwyd, gan Lywelyn Goch", T("lleucu-llwyd")),
                ("Siôn Cent’s The Vanity of the World", "Gwagedd y Byd, gan Siôn Cent", T("gwagedd")),
                ("Siôn Cent’s The World and Life", "Byd a Bywyd, gan Siôn Cent", T("byd-a-bywyd")),
                ("Lewys Glyn Cothi’s lament for his son Siôn", "Marwnad Siôn y Glyn, gan Lewys Glyn Cothi", T("sion-y-glyn")),
                ("Dafydd ab Edmwnd’s elegy for Siôn Eos", "Marwnad Siôn Eos, gan Dafydd ab Edmwnd", T("sion-eos")),
                ("Dafydd Nanmor’s poem to Llio’s hair", "I wallt Llio, gan Dafydd Nanmor", T("gwallt-llio")),
                ("Tudur Aled’s poem asking for a horse", "I ofyn march, gan Dudur Aled", T("gofyn-march")),
                ("Tudur Aled’s Wheel of Truth", "Troell y Gwir, gan Dudur Aled", T("troell-y-gwir")),
                ("Gruffudd Hiraethog’s song thrush", "Ceiliog Bronfraith, gan Gruffudd Hiraethog", T("ceiliog-bronfraith"))]),
    dict(id="genealogies", en="The family lines", cy="Yr achau", era="kings",
         items=[("The descent of the men of the North", "Bonedd Gwŷr y Gogledd", T("bonedd")),
                ("The Harleian genealogies", "Achau Harley", T("harleian")),
                ("The genealogies of Jesus College 20", "Achau Coleg Iesu 20", "book-jesus-20"),
                ("The genealogies of Mostyn 117", "Achau Mostyn 117", T("mostyn")),
                ("The descent of the saints", "Bonedd y Saint", T("saints-descent"))]),
    dict(id="histories", en="The histories", cy="Yr hanesion", era="medieval",
         items=[("The history of Dares the Phrygian", "Ystorya Dared", T("dares")),
                ("The history of the kings of Britain", "Brut y Brenhinedd", "book-brut-brenhinedd"),
                ("The chronicle of the princes", "Brut y Tywysogion", "book-brut-tywysogion"),
                ("The Brut of Tysilio", "Brut Tysilio", T("tysilio")),
                ("The history of Gruffudd ap Cynan", "Hanes Gruffudd ap Cynan", "book-peniarth-17"),
                ("From Vortigern to King John", "O oes Gwrtheyrn hyd y Brenin Ieuan", T("vortigern")),
                ("Elis Gruffydd’s chronicle of the six ages", "Cronicl y Chwe Oes", T("six-ages")),
                ("Ystorie Kymru", "Ystorie Kymru", T("ystorie"))]),
    dict(id="law", en="The laws", cy="Y cyfreithiau", era="kings",
         introEn="The law of Hywel Dda lived on in the lawbooks of Gwynedd, Deheubarth and Gwent, in Welsh and in Latin, copied and added to by the lawyers of Wales for three hundred years.",
         introCy="Bu cyfraith Hywel Dda fyw yn llyfrau cyfraith Gwynedd, Deheubarth a Gwent, yn Gymraeg ac yn Lladin, wedi’u copïo a’u helaethu gan gyfreithwyr Cymru am dri chan mlynedd.",
         items=[("The laws of Hywel Dda", "Cyfraith Hywel Dda", "laws"),
                ("The Book of Cyfnerth", "Llyfr Cyfnerth", T("llyfr-cyfnerth")),
                ("The Book of Iorwerth", "Llyfr Iorwerth", T("llyfr-iorwerth")),
                ("The Book of Blegywryd", "Llyfr Blegywryd", T("llyfr-blegywryd")),
                ("The Book of Colan", "Llyfr Colan", T("llyfr-colan")),
                ("The Latin lawbooks", "Y llyfrau cyfraith Lladin", T("leges-wallicae")),
                ("The Judges’ Test Book", "Llyfr Prawf Ynad", T("llyfr-prawf")),
                ("The worth of wild and tame", "Gwerth gwyllt a dof", T("gwerth-gwyllt-a-dof")),
                ("The law of women", "Cyfraith y gwragedd", T("cyfraith-y-gwragedd")),
                ("The later law collections", "Y casgliadau cyfraith diweddarach", T("hen-gyfreithiau")),
                ("The Laws in Wales Act of 1535", "Deddf Cyfreithiau yng Nghymru 1535", "event-the-laws-in-wales-acts"),
                ("The Laws in Wales Act of 1542", "Deddf Cyfreithiau yng Nghymru 1542", "event-the-laws-in-wales-acts"),
                ("Law and union: the long read on the Acts", "Cyfraith ac uno: yr erthygl ar y Deddfau", "story-laws-in-wales-acts")]),
    dict(id="letters", en="Letters of the princes", cy="Llythyrau’r tywysogion", era="medieval",
         items=[("Llywelyn ab Iorwerth to Stephen de Segrave", "Llywelyn ab Iorwerth at Stephen de Segrave", T("segrave")),
                ("The Pennal letter", "Llythyr Pennal", "event-the-pennal-letter"),
                ("Owain Glyndŵr to the king of Scotland", "Owain Glyndŵr at frenin yr Alban", "event-owain-writes-to-scotland-and-ireland"),
                ("Owain Glyndŵr to the lords of Ireland", "Owain Glyndŵr at arglwyddi Iwerddon", "event-owain-writes-to-scotland-and-ireland"),
                ("The annals of Owain Glyndŵr", "Annales Oweni Glyndwr", T("annales-glyndwr"))]),
    dict(id="iolo", en="The work of Iolo Morganwg", cy="Gwaith Iolo Morganwg", era="revival",
         items=[("The third series of Triads", "Y drydedd gyfres o Drioedd", T("third-triads")),
                ("The Book of Saint Cadog", "Llyfr Sant Catwg", T("cattwg")),
                ("The Iolo Manuscripts", "Iolo Manuscripts", "story-iolo"),
                ("Poems, Lyric and Pastoral", "Poems, Lyric and Pastoral", T("iolo-poems"))]),
    dict(id="later-tales", en="Written down after 1600", cy="Ysgrifennwyd ar ôl 1600", era="revival",
         introEn="Stories the people told for generations, until scholars and writers put them on paper.",
         introCy="Straeon a adroddodd y bobl am genedlaethau, nes i ysgolheigion ac awduron eu rhoi ar bapur.",
         subs=[dict(id="lhuyd", en="Edward Lhuyd’s stories of Eryri", cy="Straeon Eryri Edward Lhuyd", era="revival",
                    introEn="In 1693 the great scholar Edward Lhuyd wrote down what the people of Eryri told him about their places.",
                    introCy="Yn 1693 ysgrifennodd yr ysgolhaig mawr Edward Lhuyd yr hyn a ddywedodd pobl Eryri wrtho am eu lleoedd.",
                    items=[("Cricieth", "Cricieth", T("lhuyd") + "#cricieth"),
                       ("The hairy man", "Y dyn blewog", T("lhuyd") + "#blewog"),
                       ("Llyn Dinas and Sir Owen", "Llyn Dinas a Syr Owain", T("lhuyd") + "#owain"),
                       ("Trystan and Esyllt", "Trystan ac Esyllt", T("lhuyd") + "#trystan"),
                       ("Gwynen chapel", "Capel Gwynen", T("lhuyd") + "#gwynen"),
                       ("Hafod Lwyfog", "Hafod Lwyfog", T("lhuyd") + "#hafod"),
                       ("Nanhwynen", "Nanhwynen", T("lhuyd") + "#nanhwynen")]),
               dict(id="glasynys", en="Glasynys’s stories of the Tylwyth Teg", cy="Straeon y Tylwyth Teg gan Glasynys", era="industrial",
                    introEn="Owen Wynne Jones, Glasynys, a quarryman’s son from Rhostryfan, gathered the stories of the fair folk of Eryri in the 1860s.",
                    introCy="Casglodd Owen Wynne Jones, Glasynys, mab i chwarelwr o Rostryfan, straeon tylwyth teg Eryri yn y 1860au.",
                    items=[("The Gors Goch", "Y Gors Goch", T("glasynys") + "#gorsgoch"),
                       ("William Ellis at Llyn Cwm Silyn", "William Ellis yn Llyn Cwm Silyn", T("glasynys") + "#ellis"),
                       ("Llyn y Ffynhonnau", "Llyn y Ffynhonnau", T("glasynys") + "#ffynhonnau"),
                       ("Einion and Olwen", "Einion ac Olwen", T("glasynys") + "#einion"),
                       ("Cwm Llan of the Tylwyth Teg", "Cwm Llan y Tylwyth Teg", T("glasynys") + "#cwmllan"),
                       ("The mermaid", "Y forforwyn", T("glasynys") + "#morforwyn")]),
               dict(id="llynyfan", en="The lady of the lake", cy="Arglwyddes y llyn", era="industrial",
                    introEn="The story of Llyn y Fan Fach and the physicians of Myddfai, told in the Black Mountain and first printed in 1861.",
                    introCy="Stori Llyn y Fan Fach a meddygon Myddfai, a adroddwyd yn y Mynydd Du ac a argraffwyd gyntaf yn 1861.",
                    items=[("The lady of Llyn y Fan Fach and the physicians of Myddfai", "Arglwyddes Llyn y Fan Fach a meddygon Myddfai", "legend-llynyfan")])]),
]
for _g in GROUPS:  # the poets' poems pages (src/welshtexts_pp.py) join the cywyddwyr list
    if _g["id"] == "cywyddwyr":
        _g["items"] = _g["items"] + _PP.ITEMS
if _PP.LATER:  # poets and hymn-writers of the 1700s and after (Ifan's poems plan, 7 Dec 2026)
    _i = next(i for i, g in enumerate(GROUPS) if g["id"] == "cywyddwyr")
    GROUPS.insert(_i + 1, dict(id="later-poets", en="The later poets and hymn-writers", cy="Y beirdd a’r emynwyr diweddarach", era="revival",
                               introEn="The poets and hymn-writers of the 1700s and after, from Goronwy Owen to Pantycelyn and Ann Griffiths, each poem whole.",
                               introCy="Beirdd ac emynwyr y 1700au a wedyn, o Goronwy Owen i Bantycelyn ac Ann Griffiths, pob cerdd yn gyfan.",
                               items=_PP.LATER))

for _g in GROUPS:  # a group with sub-sections lists all their items too, so every other use of GROUPS sees them
    if _g.get("subs"):
        _g["items"] = [it for _s in _g["subs"] for it in _s["items"]]
for _g in GROUPS:
    for _it in _g["items"]:
        _p = _it[2].split("#")[0]
        if _p.startswith("text-"):
            assert _p[5:] in BY_ID, f"welshtexts: {_p} is named in GROUPS but has no TEXTS entry"

# Five-minute top-ups for the old text pages (src/five_*.py, kind "text", key = the text's id; 30 Nov 2026):
# put before the page's "The whole poem / text" or "The manuscript" part, so the story comes first and the text last.
import five as _five  # noqa: E402
for _k, _v in _five.adds("text").items():
    if _k not in PAGES:
        raise SystemExit(f"src/five_*.py: text '{_k}' has no page in src/welshtexts_*.py to add to")
    _en, _cy = PAGES[_k]["pEn"], PAGES[_k]["pCy"]
    _at = next((j for j, x in enumerate(_en) if x.startswith(("## The whole", "## The manuscript", "## The full", "## The text", "## The original"))), len(_en))
    PAGES[_k] = dict(PAGES[_k], pEn=_en[:_at] + list(_v["en"]) + _en[_at:], pCy=_cy[:_at] + list(_v["cy"]) + _cy[_at:])
# Woven (7 Dec 2026): the companion story before the old text rewritten as one story; the old text itself is never touched
for _k, _v in _five.woven("text").items():
    if _k not in PAGES:
        raise SystemExit(f"src/woven_*.py: text '{_k}' has no page in src/welshtexts_*.py")
    _en, _cy = PAGES[_k]["pEn"], PAGES[_k]["pCy"]
    _a = next((j for j, x in enumerate(_en) if x.startswith(("## The whole", "## The manuscript", "## The full", "## The text", "## The original"))), len(_en))
    if len(_en) != len(_cy):
        raise SystemExit(f"src/woven_*.py: text '{_k}': its English and Welsh pages differ in length, so the old text can't be kept safely")
    PAGES[_k] = dict(PAGES[_k], pEn=list(_v["en"]) + _en[_a:], pCy=list(_v["cy"]) + _cy[_a:])
# Thin sections joined into full chapters (src/joined.py, Ifan 29 Dec 2026)
import joined as _joined  # noqa: E402
_joined.apply(PAGES, "text", "pEn", "pCy")
# Old-text guard (Ifan, 18 Dec 2026): stop the build if any poem / old-text page lost its old text, verse boxes,
# fact rows, quotations, sources or reading list against src/texts_guard_snapshot.json (src/texts_guard.py)
import texts_guard as _TG  # noqa: E402
if not _os.environ.get("TEXTS_GUARD_SNAPSHOT"):
    _TG.check(PAGES, FIGS, REFS, CITES, BY_ID)
