"""The Cantrefi of Wales, Cantrefi Cymru: the section page (Ifan, 8 December 2026: yes to a hub with a map and one page for
each cantref). Hub rule: the cards at the top, the map of every cantref, then a flowing story. The page is cantrefi.html
(/en/cantrefi, /cy/cantrefi), in the Menu under Places and Maps and in the footer. The cantref pages and the full list are
in src/cantrefs.py. Every claim in the story carries a [[cite:...]] key: the cf-hub- keys below, or keys of the cantref
pages (src/place_long_cantref_*.py). Facts here come only from the sources named in each key's note.
"""
from person_long_common import src
import cantrefs as CF

g = {}
CITES = {}


def setup(glob):
    g.update(glob)


_LLOYD = "https://archive.org/details/historyofwalesfr01lloyuoft"
CITES["cf-hub-lloyd"] = src(
    "Lloyd, History of Wales, 1911, ch. VIII", "Lloyd, History of Wales, 1911, pen. VIII",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. 1, chapter VIII, ‘The Tribal Divisions of Wales’, pp. 229–281",
    "J. E. Lloyd (Longmans, Green, 1911)", "J. E. Lloyd (Longmans, Green, 1911)",
    "The whole chapter goes through the cantrefi land by land: Gwynedd (p. 229), Powys and Rhwng Gwy a Hafren (p. 242), "
    "Deheubarth (p. 256) and Morgannwg (p. 273). Anglesey’s three cantrefi, Cemais, Aberffraw and Rhosyr, were named from "
    "the three chief courts of the island and held six commotes (pp. 229–230); the four cantrefi of the Middle Country "
    "(Y Berfeddwlad) were Rhos, Rhufoniog, Dyffryn Clwyd and Tegeingl (p. 241); Aberffraw became the ‘principal seat’ of Gwynedd (p. 231); Rhwng Gwy a Hafren held the commote of "
    "Gwerthrynion and the cantrefi of Buellt, Elfael and Maelienydd; Ceredigion was ‘always spoken of as a land of four "
    "cantrefs’, best known by its ten commotes (p. 258); Dyfed had seven cantrefi ‘of very diverse physical aspect, from the "
    "barren, rocky moors of Pebidiog to the sandy shores of Penfro … and the rich alluvial meadows of Cantref Gwarthaf’; "
    "Ystrad Tywi had three, Cantref Mawr, Cantref Bychan and Cantref Eginog; Brycheiniog three, two of them Cantref Selyf "
    "and Cantref Tewdos, which suggest a sharing between three co-heirs; Morgannwg, like Dyfed, was reputed a land of seven, "
    "six generally known: Gorfynydd, Penychen, Y Cantref Breiniol (‘the Privileged Cantref’), Gwynllŵg, Gwent Is Coed and "
    "Gwent Uwch Coed, the seventh likeliest in Ergyng and Ewias (p. 273). The note on pp. 280–281 names the four old lists "
    "of cantrefi and commotes: Cottonian MS Domitian viii, the Red Book of Hergest (about 1400), Peniarth MS 50 "
    "(Y Cwta Cyfarwydd, about 1450) and the copy of Gruffudd Hiraethog (1543).",
    "Â’r bennod gyfan drwy’r cantrefi wlad wrth wlad: Gwynedd (t. 229), Powys a Rhwng Gwy a Hafren (t. 242), Deheubarth "
    "(t. 256) a Morgannwg (t. 273). Enwyd tri chantref Môn, Cemais, Aberffraw a Rhosyr, ar ôl tri phrif lys yr ynys, a "
    "chwe chwmwd ynddynt (tt. 229–230); pedwar cantref y Berfeddwlad oedd Rhos, Rhufoniog, Dyffryn Clwyd a Thegeingl "
    "(t. 241); daeth Aberffraw yn brif eisteddfa Gwynedd (t. 231); yn Rhwng Gwy a Hafren roedd cwmwd Gwerthrynion a chantrefi Buellt, Elfael a Maelienydd; sonnid am Geredigion "
    "bob amser fel gwlad pedwar cantref, a’i deg cwmwd oedd fwyaf adnabyddus (t. 258); roedd saith cantref yn Nyfed, o "
    "rosydd creigiog Pebidiog i draethau Penfro a dolydd breision y Cantref Gwarthaf; tri yn Ystrad Tywi, y Cantref Mawr, "
    "y Cantref Bychan a Chantref Eginog; tri ym Mrycheiniog, dau ohonynt yn Gantref Selyf a Chantref Tewdos, sy’n awgrymu "
    "rhannu rhwng tri chyd-etifedd; cyfrifid Morgannwg, fel Dyfed, yn wlad saith cantref, chwech yn hysbys: Gorfynydd, "
    "Penychen, y Cantref Breiniol, Gwynllŵg, Gwent Is Coed a Gwent Uwch Coed, a’r seithfed yn fwyaf tebyg yn Ergyng ac "
    "Ewias (t. 273). Mae’r nodyn ar tt. 280–281 yn enwi pedair hen restr y cantrefi a’r cymydau: llsgr. Cotwm Domitian viii, "
    "Llyfr Coch Hergest (tua 1400), llsgr. Peniarth 50 (Y Cwta Cyfarwydd, tua 1450) a chopi Gruffudd Hiraethog (1543).",
    url=_LLOYD)
CITES["cf-hub-laws"] = src(
    "Ancient Laws of Wales, 1841: Venedotian Code", "Ancient Laws of Wales, 1841: Llyfr Iorwerth",
    "Ancient Laws and Institutes of Wales, Venedotian Code, Book II, chapter XVII, ‘Of measure’",
    "ed. Aneurin Owen (Record Commission, 1841)", "gol. Aneurin Owen (Comisiwn y Cofnodion, 1841)",
    "The measure of land from the barley corn up: four erwau in every tyddyn, four tyddynnod in every rhandir, four "
    "rhandiroedd in every gafael, four gafaelion in every tref, four trefi in every maenol, and twelve maenolau and two "
    "trefi in every cymwd; the two trefi are for the king, one his maerdref and the other his waste and summer pasture; "
    "the same again in the other cymwd, ‘and thus the cantrev is complete’, a hundred trefi in two commotes.",
    "Mesur tir o’r gronyn haidd i fyny: pedair erw ym mhob tyddyn, pedwar tyddyn ym mhob rhandir, pedwar rhandir ym mhob "
    "gafael, pedair gafael ym mhob tref, pedair tref ym mhob maenol, a deuddeg maenol a dwy dref ym mhob cwmwd; mae’r ddwy "
    "dref i’r brenin, un yn faerdref iddo a’r llall yn dir diffaith a haflendir; yr un modd yn y cwmwd arall, ac felly y mae’r "
    "cantref yn gyflawn, cant o drefi mewn dau gwmwd.",
    url="https://archive.org/details/bub_gb_4_qi_6p1ZucC")
CITES["cf-hub-mab"] = src(
    "The Mabinogion, Guest", "Y Mabinogion, Guest",
    "The Mabinogion: Pwyll Prince of Dyfed; Math the son of Mathonwy",
    "translated by Lady Charlotte Guest (Project Gutenberg ebook 5160)", "cyfieithiad yr Arglwyddes Charlotte Guest (e-lyfr Project Gutenberg 5160)",
    "‘Pwyll Prince of Dyved was lord of the seven Cantrevs of Dyved’; Pryderi ‘added unto them the three Cantrevs of Ystrad "
    "Tywi, and the four Cantrevs of Cardigan; and these were called the Seven Cantrevs of Seissyllwch’; in Math, ‘Pryderi the "
    "son of Pwyll was lord over the one-and-twenty Cantrevs of the South; and these were the seven Cantrevs of Dyved, and the "
    "seven Cantrevs of Morganwc, the four Cantrevs of Ceredigiawn, and the three of Ystrad Tywi’; Gwydion’s swine rest in "
    "the commote of Mochnant in Powys and at Mochdrev in the cantref of Rhos.",
    "Pwyll Pendefig Dyfed yn arglwydd ar saith cantref Dyfed; Pryderi yn ychwanegu tri chantref Ystrad Tywi a phedwar "
    "cantref Ceredigion, a elwid saith cantref Seisyllwg; yn Math, Pryderi fab Pwyll yn arglwydd ar un cantref ar hugain y "
    "De: saith cantref Dyfed, saith cantref Morgannwg, pedwar cantref Ceredigion a thri Ystrad Tywi; moch Gwydion yn "
    "aros yng nghwmwd Mochnant ym Mhowys ac ym Mochdre yng nghantref Rhos.",
    url="https://www.gutenberg.org/ebooks/5160")

STORY_EN = [
    "## What a Cantref Was",
    "Long before the shires of Wales were drawn, the land was shared out in cantrefi. The word means ‘a hundred trefi’, a hundred townships, and the Welsh lawbooks set out the sum with care: four trefi in every maenol, twelve maenolau and two trefi in every cymwd, or commote, and two commotes to the cantref, ‘and thus the cantrev is complete’.[[cite:cf-hub-laws]] The two spare trefi of each commote belonged to the king: one was his maerdref, the home farm of his court, and the other his waste and summer pasture.[[cite:cf-hub-laws]]",
    "In real life few cantrefi kept to the sum. Some held two commotes, some three, and Cantref Mawr in Ystrad Tywi held seven.[[cite:cf-hub-lloyd]] What every cantref did have was a court, a llys, where the king or his officers came to hold the law, take the dues of the land and give judgement, and that is how the people of Wales knew their country: not by counties, but by cantref and commote.[[cite:cf-hub-lloyd,cf-hub-laws]]",
    "## The Cantrefi in the Mabinogi",
    "The old stories of Wales are told in cantrefi. The First Branch opens with ‘Pwyll Prince of Dyved was lord of the seven Cantrevs of Dyved’, and his son Pryderi ‘added unto them the three Cantrevs of Ystrad Tywi, and the four Cantrevs of Cardigan; and these were called the Seven Cantrevs of Seissyllwch’.[[cite:cf-hub-mab]] In the Fourth Branch Pryderi rules ‘the one-and-twenty Cantrevs of the South’: seven in Dyfed, seven in Morgannwg, four in Ceredigion and three in Ystrad Tywi.[[cite:cf-hub-mab]] When Gwydion drives the swine of the South to Gwynedd, the places where they rest are named by commote and cantref, Mochnant in Powys and Mochdrev in the cantref of Rhos.[[cite:cf-hub-mab]]",
    "Those numbers match the land as the later lists describe it. Ceredigion was ‘always spoken of as a land of four cantrefs’, Dyfed had seven, Ystrad Tywi three, and Morgannwg, like Dyfed, was reputed a land of seven.[[cite:cf-hub-lloyd]]",
    "## Gwynedd and the Middle Country",
    "In the north, Anglesey was shared between three cantrefi, Cemais, Aberffraw and Rhosyr, each named from one of the three chief courts of the island, with six commotes between them.[[cite:cf-hub-lloyd]] Aberffraw was the principal seat of the kings of Gwynedd.[[cite:cf-hub-lloyd]] Across the Menai lay Arfon, the land ‘over against Môn’, with Llŷn, Arllechwedd, Dunoding and Meirionnydd round it.[[cite:cf-hub-lloyd,cf-arf-lloyd-ch8]]",
    "East of the Conwy lay the Middle Country, Y Berfeddwlad, the land between Gwynedd and Powys. Its four cantrefi were Rhos, Rhufoniog, Dyffryn Clwyd and Tegeingl, and each had its share of the rich corn land of the Vale of Clwyd.[[cite:cf-hub-lloyd]] Tegeingl, on the border with Chester, was long fought over with the earls of Chester, until Owain Gwynedd won it back for the Cymry in the twelfth century.[[cite:cf-teg-lloyd2-owain,cf-teg-lloyd2-princes]]",
    "## Powys and the Land Between Wye and Severn",
    "Powys was a land of strong commotes more than of cantrefi. Penllyn round Llyn Tegid, Mechain in the valley of the Cain, Cydewain by the Rhiw and Arwystli on the upper Severn were cantrefi, and round them lay commotes such as Edeirnion, Mochnant, Caereinion, Cyfeiliog and Mawddwy.[[cite:cf-hub-lloyd]] To the south, the land between the Wye and the Severn, Rhwng Gwy a Hafren, held the commote of Gwerthrynion and the cantrefi of Buellt, Elfael and Maelienydd.[[cite:cf-hub-lloyd]]",
    "## Deheubarth, Brycheiniog and Morgannwg",
    "Dyfed’s seven cantrefi ran ‘from the barren, rocky moors of Pebidiog to the sandy shores of Penfro … and the rich alluvial meadows of Cantref Gwarthaf’.[[cite:cf-hub-lloyd]] Seisyll, king of Ceredigion about AD 730, joined the three cantrefi of Ystrad Tywi to his own four, and the whole was called Seisyllwg after him.[[cite:cf-cm-lloyd1]] Of those three, Cantref Mawr north of the Tywi was the great one: with Dinefwr at its heart, its woods were ‘a stronghold of Welsh independence’, and from them the Lord Rhys won back Deheubarth.[[cite:cf-cm-lloyd1,cf-cm-lloyd2]]",
    "Brycheiniog had three cantrefi, two of them named after men, Cantref Selyf and Cantref Tewdos, which suggests that the land was once shared between three heirs.[[cite:cf-hub-lloyd]] Morgannwg had six cantrefi that everyone knew: Gorfynydd, Penychen, Y Cantref Breiniol, ‘the Privileged Cantref’, Gwynllŵg, Gwent Is Coed and Gwent Uwch Coed, ‘below’ and ‘above the wood’. The seventh most likely lay in Ergyng and Ewias, lands that stayed thoroughly Welsh up to the coming of the Normans.[[cite:cf-hub-lloyd]]",
    "## How the Cantrefi Were Written Down",
    "The cantrefi and their commotes were written down in four old lists. The oldest is in a manuscript in the Cotton collection, whose forms of the names go back to the twelfth or thirteenth century; another is in the Red Book of Hergest, written about 1400; a third in Y Cwta Cyfarwydd, Peniarth MS 50, about 1450; and the fourth was copied by the herald-bard Gruffudd Hiraethog in 1543.[[cite:cf-hub-lloyd]] Read side by side, the lists correct each other, and the Red Book’s Dyfed and Ystrad Tywi are almost without a slip.[[cite:cf-hub-lloyd]]",
    "## What Became of the Cantrefi",
    "When Edward I took the lands of the princes, his Statute of Rhuddlan of 1284 made new shires out of the old cantrefi: the sheriff of Caernarfon was given Arfon, Arllechwedd, Llŷn, Creuddyn and Eifionydd, and the sheriff of Flint the cantref of Tegeingl.[[cite:cf-arf-bowen,cf-teg-bowen]] The commotes lived on as the hundreds of the new counties, so that Uwch Gwyrfai and Is Gwyrfai were still hundreds of Caernarfonshire in the nineteenth century.[[cite:cf-arf-lewis]] Many of the old names are still on the map today, in Arfon, Llŷn, Rhos, Penllyn, Elfael and Gŵyr.",
    "Each cantref on this page gets its own full story: where it lay and what its name means, its commotes and courts, its kings and saints, what the Mabinogi and the chronicles say of it, and what can still be seen there today. The map above shows every cantref of Wales; the cards at the top lead to all forty-three cantref pages, and Rhos, Meirionnydd and Ergyng lead to the pages of the kingdoms that bore their names.",
]

STORY_CY = [
    "## Beth Oedd Cantref",
    "Ymhell cyn tynnu siroedd Cymru, rhennid y wlad yn gantrefi. Ystyr y gair yw ‘cant o drefi’, a gosododd cyfreithiau Cymru’r swm yn ofalus: pedair tref ym mhob maenol, deuddeg maenol a dwy dref ym mhob cwmwd, a dau gwmwd i’r cantref, ac felly y mae’r cantref yn gyflawn.[[cite:cf-hub-laws]] I’r brenin yr oedd dwy dref sbâr pob cwmwd: un yn faerdref iddo, fferm gartref ei lys, a’r llall yn dir diffaith a haflendir.[[cite:cf-hub-laws]]",
    "Mewn gwirionedd ychydig o gantrefi a gadwai at y swm. Roedd dau gwmwd mewn rhai, tri mewn eraill, a saith yn y Cantref Mawr yn Ystrad Tywi.[[cite:cf-hub-lloyd]] Yr hyn oedd gan bob cantref oedd llys, lle deuai’r brenin neu ei swyddogion i gynnal y gyfraith, casglu dyledion y tir a rhoi barn, a dyna sut yr adwaenai pobl Cymru eu gwlad: nid fesul sir, ond fesul cantref a chwmwd.[[cite:cf-hub-lloyd,cf-hub-laws]]",
    "## Y Cantrefi yn y Mabinogi",
    "Mewn cantrefi yr adroddir hen storïau Cymru. Mae’r Gainc Gyntaf yn agor â Phwyll Pendefig Dyfed yn arglwydd ar saith cantref Dyfed, ac ychwanegodd ei fab Pryderi dri chantref Ystrad Tywi a phedwar cantref Ceredigion atynt, a elwid saith cantref Seisyllwg.[[cite:cf-hub-mab]] Yn y Bedwaredd Gainc mae Pryderi yn arglwydd ar un cantref ar hugain y De: saith yn Nyfed, saith ym Morgannwg, pedwar yng Ngheredigion a thri yn Ystrad Tywi.[[cite:cf-hub-mab]] Pan yrr Gwydion foch y De i Wynedd, enwir y mannau lle maent yn aros fesul cwmwd a chantref, Mochnant ym Mhowys a Mochdre yng nghantref Rhos.[[cite:cf-hub-mab]]",
    "Mae’r rhifau hynny’n cyfateb i’r wlad fel y disgrifia’r rhestrau diweddarach hi. Sonnid am Geredigion bob amser fel gwlad pedwar cantref, roedd saith yn Nyfed, tri yn Ystrad Tywi, a chyfrifid Morgannwg, fel Dyfed, yn wlad saith cantref.[[cite:cf-hub-lloyd]]",
    "## Gwynedd a’r Berfeddwlad",
    "Yn y gogledd, rhennid Môn rhwng tri chantref, Cemais, Aberffraw a Rhosyr, pob un wedi’i enwi ar ôl un o dri phrif lys yr ynys, a chwe chwmwd rhyngddynt.[[cite:cf-hub-lloyd]] Aberffraw oedd prif eisteddfa brenhinoedd Gwynedd.[[cite:cf-hub-lloyd]] Dros y Fenai gorweddai Arfon, y wlad ‘gyferbyn â Môn’, a Llŷn, Arllechwedd, Dunoding a Meirionnydd o’i chwmpas.[[cite:cf-hub-lloyd,cf-arf-lloyd-ch8]]",
    "I’r dwyrain o Gonwy gorweddai’r Berfeddwlad, y tir rhwng Gwynedd a Phowys. Ei phedwar cantref oedd Rhos, Rhufoniog, Dyffryn Clwyd a Thegeingl, a chafodd pob un ei gyfran o dir ŷd bras Dyffryn Clwyd.[[cite:cf-hub-lloyd]] Bu ymladd hir am Degeingl, ar y ffin â Chaer, ag ieirll Caer, nes i Owain Gwynedd ei ennill yn ôl i’r Cymry yn y ddeuddegfed ganrif.[[cite:cf-teg-lloyd2-owain,cf-teg-lloyd2-princes]]",
    "## Powys a’r Tir Rhwng Gwy a Hafren",
    "Gwlad cymydau cryfion yn fwy na chantrefi oedd Powys. Cantrefi oedd Penllyn o gwmpas Llyn Tegid, Mechain yn nyffryn Cain, Cedewain wrth Riw ac Arwystli ar Hafren uchaf, ac o’u cwmpas roedd cymydau megis Edeirnion, Mochnant, Caereinion, Cyfeiliog a Mawddwy.[[cite:cf-hub-lloyd]] I’r de, yn y tir rhwng Gwy a Hafren, roedd cwmwd Gwerthrynion a chantrefi Buellt, Elfael a Maelienydd.[[cite:cf-hub-lloyd]]",
    "## Deheubarth, Brycheiniog a Morgannwg",
    "Ymestynnai saith cantref Dyfed o rosydd creigiog llwm Pebidiog i draethau tywodlyd Penfro a dolydd breision y Cantref Gwarthaf.[[cite:cf-hub-lloyd]] Unodd Seisyll, brenin Ceredigion tua 730 OC, dri chantref Ystrad Tywi â’i bedwar ei hun, a galwyd y cwbl yn Seisyllwg ar ei ôl.[[cite:cf-cm-lloyd1]] O’r tri hynny, y Cantref Mawr i’r gogledd o Dywi oedd y mawr: â Dinefwr yn ei galon, roedd ei goedydd yn gadarnle annibyniaeth Cymru, ac ohonynt yr enillodd yr Arglwydd Rhys Ddeheubarth yn ôl.[[cite:cf-cm-lloyd1,cf-cm-lloyd2]]",
    "Roedd tri chantref ym Mrycheiniog, dau ohonynt wedi’u henwi ar ôl dynion, Cantref Selyf a Chantref Tewdos, sy’n awgrymu i’r wlad gael ei rhannu unwaith rhwng tri etifedd.[[cite:cf-hub-lloyd]] Roedd gan Forgannwg chwe chantref yr oedd pawb yn eu hadnabod: Gorfynydd, Penychen, y Cantref Breiniol, Gwynllŵg, Gwent Is Coed a Gwent Uwch Coed. Mae’n fwyaf tebyg mai yn Ergyng ac Ewias yr oedd y seithfed, gwledydd a arhosodd yn gwbl Gymreig hyd ddyfodiad y Normaniaid.[[cite:cf-hub-lloyd]]",
    "## Sut y Cofnodwyd y Cantrefi",
    "Cofnodwyd y cantrefi a’u cymydau mewn pedair hen restr. Mae’r hynaf mewn llawysgrif yng nghasgliad Cotwm, a’i ffurfiau ar yr enwau’n mynd yn ôl i’r ddeuddegfed neu’r drydedd ganrif ar ddeg; un arall yn Llyfr Coch Hergest, a ysgrifennwyd tua 1400; y drydedd yn Y Cwta Cyfarwydd, llawysgrif Peniarth 50, tua 1450; a chopïwyd y bedwaredd gan y bardd-herodr Gruffudd Hiraethog yn 1543.[[cite:cf-hub-lloyd]] O’u darllen ochr yn ochr, mae’r rhestrau’n cywiro’i gilydd, a phrin fod llithriad yn Nyfed ac Ystrad Tywi’r Llyfr Coch.[[cite:cf-hub-lloyd]]",
    "## Beth a Ddaeth o’r Cantrefi",
    "Pan gipiodd Edward I diroedd y tywysogion, gwnaeth ei Statud Rhuddlan yn 1284 siroedd newydd o’r hen gantrefi: rhoddwyd Arfon, Arllechwedd, Llŷn, Creuddyn ac Eifionydd i siryf Caernarfon, a chantref Tegeingl i siryf y Fflint.[[cite:cf-arf-bowen,cf-teg-bowen]] Bu’r cymydau fyw fel hwndrydau’r siroedd newydd, fel bod Uwch Gwyrfai ac Is Gwyrfai yn dal yn hwndrydau sir Gaernarfon yn y bedwaredd ganrif ar bymtheg.[[cite:cf-arf-lewis]] Mae llawer o’r hen enwau ar y map o hyd, yn Arfon, Llŷn, Rhos, Penllyn, Elfael a Gŵyr.",
    "Mae pob cantref ar y dudalen hon yn cael ei stori lawn ei hun: lle’r oedd a beth yw ystyr ei enw, ei gymydau a’i lysoedd, ei frenhinoedd a’i seintiau, yr hyn a ddywed y Mabinogi a’r croniclau amdano, a’r hyn sydd i’w weld yno heddiw. Mae’r map uchod yn dangos pob cantref yng Nghymru; mae’r cardiau ar y brig yn arwain at bob un o’r tair tudalen a deugain, ac mae Rhos, Meirionnydd ac Ergyng yn arwain at dudalennau’r teyrnasoedd a ddygai eu henwau.",
]


def _card(href):
    bi, PX = g["bi"], g["PX"]
    p = g["PLACE"][href[6:-5]]
    return (f'<a class="s-card rv" href="{href}" data-era="{p["era"]}"><span class="art">{PX.card_img(href, p["era"]) or ""}</span>'
            f'<div class="txt"><h3>{bi(p["en"], p["cy"])}</h3><p>{bi(p.get("dEn", ""), p.get("dCy", ""))}</p></div></a>')


def _map():
    """Every cantref on one numbered map: a written page links to itself, a kingdom cantref to its kingdom page."""
    rows = []
    for land_en, land_cy, items in CF.ALL:
        for pid, en, cy, lat, lon, _ce, _cc in items:
            if pid in g["PLACE"]:
                p = g["PLACE"][pid]
                rows.append((en, cy, lat, lon, p.get("dEn", ""), p.get("dCy", ""), f"place-{pid}.html"))
            elif pid in CF.KINGDOM:
                rows.append((en, cy, lat, lon, f"A cantref of {land_en}, whose story is told on its kingdom page.",
                             f"Un o gantrefi {land_cy}, a’i hanes ar dudalen ei deyrnas.", CF.KINGDOM[pid]))
            else:
                rows.append((en, cy, lat, lon, f"A cantref of {land_en}. Its own page is coming soon.",
                             f"Un o gantrefi {land_cy}. Mae ei dudalen ei hun ar y ffordd.", None))
    return g["pin_map"](rows, "cf", "Map of the cantrefi of Wales")


def page():
    bi, section = g["bi"], g["section"]
    main = g["hero"]("kings", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places", "Lleoedd")}</a>', "crown",
                     "Places and Maps", "Lleoedd a Mapiau", "The Cantrefi of Wales", "Cantrefi Cymru",
                     "The cantrefi and commotes into which the kings of Wales shared their land, from Aberffraw and Arfon to Cantref Mawr, Tegeingl and the seven cantrefi of Dyfed, each with its own story.",
                     "Y cantrefi a’r cymydau y rhannodd brenhinoedd Cymru eu tir yn eu plith, o Aberffraw ac Arfon i’r Cantref Mawr, Tegeingl a saith cantref Dyfed, pob un â’i stori ei hun.", art="fort")
    first = True
    for land_en, land_cy, items in CF.ALL:
        hrefs = [f"place-{pid}.html" for pid, *_ in items if pid in g["PLACE"]]
        if hrefs:
            main += section(f'<div class="s-grid">{"".join(_card(h) for h in hrefs)}</div>', land_en, land_cy, top=first)
            first = False
    main += section(_map(), "Every Cantref on the Map", "Pob Cantref ar y Map")
    main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "The Story", "Yr Hanes")
    return g["page"]("cantrefi.html", "The Cantrefi of Wales: Cantrefs and Commotes · History of Wales",
                     "The cantrefi (cantrefs) and commotes of medieval Wales on one map: Arfon, Tegeingl, Cantref Mawr and every other cantref, with the history of each.",
                     main, era="kings", og_type="website",
                     ld=g["RP"].ld_article("The Cantrefi of Wales", "The cantrefi and commotes of medieval Wales"),
                     track="page:cantrefi")
