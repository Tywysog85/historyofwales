# Two long reads on Owain Glyndŵr, asked for by Ifan on 22 November 2026 (with his AI-written drafts) and written
# overnight 23 November 2026:
#  - "Owain Glyndŵr’s War of Independence, 1400–1415" (story-glyndwr-war: /en/long-reads/glyndwr-war,
#    /cy/erthyglau/rhyfel-annibyniaeth-glyndwr), the whole war told as one story, from Glyndyfrdwy to Maredudd’s pardon.
#  - "The Pennal Letter, 1406" (story-pennal-letter: /en/long-reads/pennal-letter, /cy/erthyglau/llythyr-pennal), the
#    letter article by article, from the translation of 1910 that Canolfan Owain Glyndŵr published, EN and CY.
# They sit beside the older long read "The letters of Owain Glyndŵr" (story-glyndwr, src/pride.py) and the event pages
# (src/event_long_glyndwr.py, src/event_more_glyndwr.py), which link to them. Words: src/glyndwrwar_en.py and _cy.py.
#
# Fact check of Ifan's drafts (sources in CITES below and in the event pages; no Wikipedia):
#  - Owain born about 1354 (Dictionary of Welsh Biography), not "c. 1359".
#  - "Four per commote" was for the Harlech parliament of 1405, after Hywel Dda's example (Owain Glyndŵr Society);
#    Bradley says four from each cantref. The page says commote for Harlech and gives the source.
#  - Crowned at Machynlleth "in the presence of French, Scottish and Castilian envoys": BBC Wales says "perhaps"; so does the page.
#  - Margaret Hanmer "died in the Tower": not found in the sources read; the page says only that she was taken to London.
#  - Grey's withheld summons: told as Bradley tells it ("in the story as A. G. Bradley told it").
#  - Pennal archive references: Canolfan Owain Glyndŵr gives J516 B.40 and J516.29 (the draft's "J.516 A.29 / J.623" left out).
#  - Pennal suffragans: the letter names Exeter, Bath, Hereford, Worcester and Leicester (now Coventry and Lichfield) as well
#    as St Asaph, Bangor and Llandaff.
#  - 2009 facsimiles given to six Welsh institutions (Golwg 360); the draft's "laser scans" left out (not found).
#  - The draft's "Peter R. Roberts, Owain Glyn Dŵr and the Pennal Policy (2011)" could not be found, so it is not listed.
#  - The "contested interpretations" tables were not used: the pages tell the story in the proud voice (EDITORIAL.md).

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0")
_BY25 = ("CC BY 2.5", _C + "licenses/by/2.5")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# All of these pictures are already on the Glyndŵr event pages, so their copies exist.
FIGS = {
    "seal": _f("Seal impression - Owain Glyndŵr Great Seal (Horseback).jpg", "Hogyncymru", _SA4,
               "Owain Glyndŵr on horseback on his Great Seal, an impression kept in Hereford Museum",
               "Owain Glyndŵr ar gefn ei farch ar ei Sêl Fawr, argraff a gedwir yn Amgueddfa Henffordd", 1724, 1800),
    "conwy": _f("Conwy Castle (7989).jpg", "Nilfanion", _SA4,
                "Conwy Castle, taken for Owain by Rhys and Gwilym ap Tudur on Good Friday 1401",
                "Castell Conwy, a gipiwyd dros Owain gan Rys a Gwilym ap Tudur ar Ddydd Gwener y Groglith 1401", 4288, 2848),
    "hill": _f("Bryn Glâs and Pilleth Church - geograph.org.uk - 1861670.jpg", "Ian Paterson", _SA2,
               "Bryn Glas and the church of Pilleth, where Owain won his great victory in June 1402",
               "Bryn Glas ac eglwys Pyllalai, lle’r enillodd Owain ei fuddugoliaeth fawr ym Mehefin 1402", 1672, 1254),
    "aber": _f("Aberystwyth Castle (gcf02174).jpg", "Alfred Worthington", _PD,
               "Aberystwyth Castle by the sea, held by Owain from 1404 to 1408: a painting by Alfred Worthington in the National Library of Wales",
               "Castell Aberystwyth ger y môr, a ddaliwyd gan Owain o 1404 hyd 1408: paentiad gan Alfred Worthington yn y Llyfrgell Genedlaethol", 1200, 773),
    "parliament": _f("Owain Glyndŵr at Cardiff City Hall.jpg", "Seth Whales", _PD,
                     "The marble statue of Owain Glyndŵr in the Marble Hall of Cardiff City Hall",
                     "Cerflun marmor Owain Glyndŵr yn Neuadd y Marmor, Neuadd y Ddinas, Caerdydd", 1966, 2816),
    "map": _f("Triparte division of England and Wales.png", "Llywelyn2000", _SA4,
              "Map of the three shares of the Tripartite Indenture of 1405, with Owain’s greater Wales in the west",
              "Map o dair cyfran y Cytundeb Tridarn yn 1405, gyda Chymru fawr Owain yn y gorllewin", 613, 755),
    "statue": _f("Kentchurch Court - geograph.org.uk - 7394458.jpg", "Philip Halling", _SA2,
                 "Kentchurch Court in Herefordshire, home of Owain’s daughter Alice and the Scudamores",
                 "Kentchurch Court yn swydd Henffordd, cartref Alys, merch Owain, a’r Scudamoriaid", 1600, 1069),
    "church": _f("St. Peter ad Vincula, Pennal - geograph.org.uk - 4276739.jpg", "nick macneill", _SA2,
                 "The church of St Peter ad Vincula at Pennal, Owain’s chapel royal in Lent 1406",
                 "Eglwys Sant Pedr ad Vincula ym Mhennal, capel brenhinol Owain yn y Grawys 1406", 1600, 1069),
    "copy": _f("Ffacsimili Llythyr Pennal, Senedd-dy Owain Glyndŵr, Machynlleth.jpg", "Tipcake", _SA4,
               "A facsimile of the Pennal Letter in Owain Glyndŵr’s Parliament House at Machynlleth",
               "Ffacsimili o Lythyr Pennal yn Senedd-dŷ Owain Glyndŵr ym Machynlleth", 3187, 4999),
    "privy": _f("Sceau de majesté de Owain Glyndŵr- Archives nationales - SC-D10136.jpg", "Archives nationales (France)", _SA4,
                "Owain Glyndŵr’s seal of majesty, kept in the national archives of France with the Pennal Letter",
                "Sêl fawredd Owain Glyndŵr, a gedwir yn archifau cenedlaethol Ffrainc gyda Llythyr Pennal", 982, 1054),
}

from glyndwrwar_en import WAR as _WEN, PENNAL as _PEN  # noqa: E402
from glyndwrwar_cy import WAR as _WCY, PENNAL as _PCY  # noqa: E402
from refs import P as _O, W as _W, JOHN_DAVIES  # noqa: E402
from refs2 import REVOLT  # noqa: E402

# The Pennal page shows the seal of majesty kept in Paris; the war page the great seal on horseback.
_PFIGS = dict(FIGS, seal=FIGS["privy"])

_LINKS_COMMON = [
    ("story-glyndwr.html", "The letters of Owain Glyndŵr", "Llythyrau Owain Glyndŵr"),
    ("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"),
    ("court-sycharth.html", "Walk through Sycharth in 3D", "Cerdded drwy Sycharth mewn 3D"),
    ("ride-glyndwr.html", "Ride with Glyndŵr, 1400", "Marchogaeth gyda Glyndŵr, 1400"),
]

STORIES = [
 dict(id="glyndwr-war", era="medieval", art="castle", mins=23, figs=FIGS,
  people=["owain-glyndwr", "catrin-glyndwr", "maredudd-ab-owain", "adam-of-usk", "iolo-goch", "owain-lawgoch",
          "llywelyn-ap-gruffudd-fychan", "lewys-glyn-cothi", "hywel-dda"],
  places=[],
  events=["Glyndŵr’s rising", "Conwy taken on Good Friday", "Victory at Hyddgen", "Owain writes to Scotland and Ireland",
          "Battle of Bryn Glas", "Owain sweeps the south", "Harlech and Aberystwyth", "Parliament at Machynlleth",
          "Wales and France make a treaty", "The Tripartite Indenture", "The French land", "The Pennal Letter",
          "Owain is never taken"],
  links=[("story-pennal-letter.html", "The Pennal Letter, 1406: Owain Glyndŵr’s vision for Wales", "Llythyr Pennal, 1406: gweledigaeth Owain Glyndŵr i Gymru")]
        + _LINKS_COMMON + [
         ("battle-bryn-glas-pilleth.html", "The battle of Bryn Glas, 1402", "Brwydr Bryn Glas, 1402"),
         ("battle-shrewsbury-1403.html", "The battle of Shrewsbury, 1403", "Brwydr yr Amwythig, 1403"),
         ("battle-pwll-melyn.html", "The battle of Pwll Melyn, 1405", "Brwydr Pwll Melyn, 1405"),
         ("place-machynlleth.html", "Machynlleth", "Machynlleth"),
         ("place-harlech.html", "Harlech", "Harlech")],
  en="Owain Glyndŵr’s War of Independence, 1400–1415",
  cy="Rhyfel Annibyniaeth Owain Glyndŵr, 1400–1415",
  sumEn="The whole story of the last great war for the freedom of Wales: from the proclamation at Glyndyfrdwy, Hyddgen and Bryn Glas, through Harlech, the parliaments at Machynlleth and Harlech, the French alliance and the Tripartite Indenture, to the prince in the mountains who was never captured and never betrayed.",
  sumCy="Holl hanes y rhyfel mawr olaf dros ryddid Cymru: o’r cyhoeddi yng Nglyndyfrdwy, Hyddgen a Bryn Glas, drwy Harlech, y seneddau ym Machynlleth a Harlech, y cynghrair â Ffrainc a’r Cytundeb Tridarn, at y tywysog yn y mynyddoedd na ddaliwyd ac na fradychwyd erioed.",
  pEn=_WEN, pCy=_WCY),
 dict(id="pennal-letter", era="medieval", art="book", mins=11, figs=_PFIGS,
  people=["owain-glyndwr", "adam-of-usk"],
  places=[],
  events=["The Pennal Letter", "Parliament at Machynlleth", "Wales and France make a treaty", "The Tripartite Indenture"],
  links=[("story-glyndwr-war.html", "Owain Glyndŵr’s War of Independence, 1400–1415", "Rhyfel Annibyniaeth Owain Glyndŵr, 1400–1415"),
         ("event-the-pennal-letter.html", "The Pennal Letter on the timeline", "Llythyr Pennal ar y llinell amser")]
        + _LINKS_COMMON + [
         ("place-pennal.html", "Pennal", "Pennal"),
         ("place-machynlleth.html", "Machynlleth", "Machynlleth")],
  en="The Pennal Letter, 1406: Owain Glyndŵr’s vision for Wales",
  cy="Llythyr Pennal, 1406: gweledigaeth Owain Glyndŵr i Gymru",
  sumEn="Sealed at Pennal on 31 March 1406, Owain’s letter to the King of France asked for an archbishop at St Davids, clergy who know the Welsh language and two universities, one in the north and one in the south: the letter article by article, and how Wales built what he asked for.",
  sumCy="Wedi’i selio ym Mhennal ar 31 Mawrth 1406, gofynnodd llythyr Owain at frenin Ffrainc am archesgob yn Nhyddewi, clerigwyr sy’n gwybod y Gymraeg a dwy brifysgol, un yn y gogledd ac un yn y de: y llythyr fesul erthygl, a sut yr adeiladodd Cymru yr hyn a ofynnodd.",
  pEn=_PEN, pCy=_PCY),
]

# ---------------------------------------------------------------- reading lists
_IA = "https://archive.org/details/"
BRADLEY = (_O, "A. G. Bradley", "Owen Glyndwr and the Last Struggle for Welsh Independence", "G. P. Putnam’s Sons, 1901",
           "An old, warm and readable life of Owain, with the Pennal Letter and the laws of 1401–02, free to read online.",
           "Bywyd hen, cynnes a darllenadwy o Owain, gyda Llythyr Pennal a chyfreithiau 1401–02, am ddim i’w ddarllen ar-lein.",
           _IA + "owenglyndwrlasts00brad")
_USK = (_O, "Adam of Usk, ed. and trans. E. Maunde Thompson", "Chronicon Adae de Usk, A.D. 1377–1421", "Henry Frowde, 1904",
        "The chronicle of a Welshman who lived through the war, with Owain’s letters to Scotland and Ireland.",
        "Cronicl Cymro a fu fyw drwy’r rhyfel, gyda llythyrau Owain at yr Alban ac Iwerddon.",
        _IA + "chroniconadaedeu00adamuoft")
_CANOLFAN = (_W, "Canolfan Owain Glyndŵr, Machynlleth", "The Pennal Letter / Llythyr Pennal", "canolfanglyndwr.org (archived)",
             "The whole letter in English and in Welsh, from the translation of 1910.",
             "Y llythyr cyfan yn Saesneg ac yn Gymraeg, o gyfieithiad 1910.",
             "https://web.archive.org/web/2020/http://www.canolfanglyndwr.org/pennal-letter.php")
_OGS = (_W, "The Owain Glyndŵr Society", "Owain Glyndŵr: the timeline, the parliaments and the Pennal Letter", "owain-glyndwr.wales",
        "Owain’s rising year by year, with the places to visit.",
        "Gwrthryfel Owain flwyddyn wrth flwyddyn, gyda’r lleoedd i ymweld â nhw.",
        "https://owain-glyndwr.wales/pennal_letter.html")
_DWB = (_W, "Dictionary of Welsh Biography", "Owain Glyndŵr (c. 1354–1416), ‘Prince of Wales’", "biography.wales",
        "The life of Owain by T. Jones Pierce, from the National Library of Wales.",
        "Bywyd Owain gan T. Jones Pierce, o’r Llyfrgell Genedlaethol.",
        "https://biography.wales/article/s-OWAI-GLY-1354")
REFS = {
 "glyndwr-war": dict(dwb=["owain-glyndwr", "adam-of-usk", "catrin-glyndwr"], items=[_USK, BRADLEY, REVOLT, _DWB, _OGS, JOHN_DAVIES]),
 "pennal-letter": dict(dwb=["owain-glyndwr"], items=[_CANOLFAN, BRADLEY, REVOLT, _DWB, _OGS, JOHN_DAVIES]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
_BRAD = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
_BRADBY = ("A. G. Bradley, G. P. Putnam’s Sons, 1901", "A. G. Bradley, G. P. Putnam’s Sons, 1901")
_BRADSHORT = ("A. G. Bradley, 1901", "A. G. Bradley, 1901")
CITES = {
    "wi-brad-grey": dict(short=_BRADSHORT,
        t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapter IV (pp. 114–115): Glyndwr and Lord Grey", by=_BRADBY,
        note=("Bradley writes that when Henry IV prepared his expedition against the Scots in July 1400, the summons to Owain was sent through Lord Grey as chief Marcher in North Wales, and Grey kept him in ignorance of it until it was too late, so that Owain was credited at court with being a malcontent and a rebel; ‘There is no evidence that Owen had stirred.’",
              "Dywed Bradley, pan baratôdd Harri IV ei ymgyrch yn erbyn yr Albanwyr yng Ngorffennaf 1400, i’r wŷs at Owain gael ei hanfon drwy’r arglwydd Grey fel prif arglwydd y Mers yng Ngogledd Cymru, ac i Grey ei chadw oddi wrtho nes ei bod yn rhy hwyr, fel yr ystyrid Owain yn y llys yn anfodlon ac yn wrthryfelwr; ‘Nid oes tystiolaeth fod Owain wedi symud.’"),
        url=_BRAD, lang="en"),
    "wi-brad-oxford": dict(short=_BRADSHORT,
        t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapter IV (pp. 133–134): the Welsh at Oxford", by=_BRADBY,
        note=("Welshmen at the university and working the fields of England heard of friends selling their stock to buy arms and harness and began to steal home; ‘Oxford, particularly, sent many recruits to Owen’; the Welsh scholars had suffered riots in the town, halls broken into and books and harps stolen; the Rolls of Parliament name some who joined him, among them ‘Howel Kethin (Gethin), bachelor of law, dwelling in Myghell Hall’ and ‘Maister Morres Stove, of the College of Excestre’.",
              "Clywodd Cymry yn y brifysgol ac ar feysydd Lloegr fod eu ceraint yn gwerthu eu stoc i brynu arfau a harnais, a dechreuasant droi adref; ‘anfonodd Rhydychen yn arbennig lawer at Owain’; bu terfysg yn erbyn ysgolheigion Cymru yn y dref, eu neuaddau wedi’u torri a’u llyfrau a’u telynau wedi’u dwyn; mae Rholiau’r Senedd yn enwi rhai a ymunodd ag ef, yn eu plith Hywel Gethin, baglor yn y gyfraith o Myghell Hall, a Meistr Morres Stove o Goleg Caerwysg."),
        url=_BRAD, lang="en"),
    "wi-brad-1401laws": dict(short=_BRADSHORT,
        t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapter IV (pp. 130–131): the laws of 1401", by=_BRADBY,
        note=("‘Adam of Usk, one of the few lay chroniclers of this period, was himself present at the Parliament of 1401 and heard “many harsh things” to be put in force against the Welsh: among others, “that they should not marry with English, nor get them wealth, nor dwell in England.”’ The gifts collected for the bards, ‘Cwmwrth’, were forbidden, and no meetings of the Welsh were to be held without leave.",
              "‘Roedd Adda o Frynbuga, un o’r ychydig groniclwyr lleyg yn y cyfnod hwn, yn bresennol ei hun yn Senedd 1401 a chlywodd “lawer o bethau caled” i’w gweithredu yn erbyn y Cymry: yn eu plith, “na chaent briodi â’r Saeson, na chasglu cyfoeth, na byw yn Lloegr.”’ Gwaharddwyd y ‘cymorth’ a gesglid i’r beirdd, ac nid oedd y Cymry i ymgynnull heb ganiatâd."),
        url=_BRAD, lang="en"),
    "wi-brad-pennal": dict(short=_BRADSHORT,
        t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapter IX (pp. 269–273): the letter from Pennal", by=_BRADBY,
        note=("Owain’s headquarters in the spring of 1406 seem to have been at Machynlleth, and the letter was written from Pennal, about four miles away; the French of the previous year were just leaving Wales; Owain, after holding a council of the ‘princes of his race’, prelates and other clergy, decided to acknowledge the Avignon pope, and asked that St Davids be restored as a metropolitan church; ‘none but Welsh-speaking clergy should be appointed, from the metropolitan down to the curate’, in language ‘so often and so vainly repeated’ in later centuries; the two universities are ‘one of many bits of evidence that Owen … possessed the art of constructive statesmanship had he been given the opportunity to prove it’.",
              "Ymddengys fod pencadlys Owain yng ngwanwyn 1406 ym Machynlleth, ac ysgrifennwyd y llythyr o Bennal, tua phedair milltir i ffwrdd; roedd Ffrancwyr y flwyddyn gynt newydd adael Cymru; wedi cynnal cyngor o ‘dywysogion ei hil’, esgobion a chlerigwyr eraill, penderfynodd Owain gydnabod pab Avignon, a gofynnodd am adfer Tyddewi’n eglwys archesgobol; nid oedd neb ond clerigwyr a siaradai Gymraeg i’w penodi, o’r archesgob i lawr at y curad; mae’r ddwy brifysgol yn ‘un o lawer o brofion’ fod gan Owain ddawn gwladweinydd adeiladol, pe câi’r cyfle."),
        url=_BRAD, lang="en"),
    "wi-brad-1421": dict(short=_BRADSHORT,
        t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapters X–XI (pp. 299–306): Harlech, the pardons, Maredudd", by=_BRADBY,
        note=("At the fall of Harlech, Mortimer’s wife and children and ‘Glyndwr’s own consort’ fell into the king’s hands and seem to have been taken to London; Henry V offered Owain a pardon through Gilbert Talbot in 1415, and renewed it in February 1416, ‘commissioning this time not only Talbot but Glyndwr’s own son, Meredith, as envoys’; in the Rolls of Henry V, 1421: ‘Pardon of Meredith son of Owynus de Glendordy according to the sacred precept that the son shall not bear the iniquities of the father’; Lewys Glyn Cothi wrote to Owain’s daughter Gwenllian: ‘Your father was a potent prince, all Wales was in his council.’",
              "Pan syrthiodd Harlech, daeth gwraig a phlant Mortimer a ‘gwraig Glyndŵr ei hun’ i ddwylo’r brenin, ac ymddengys iddynt gael eu dwyn i Lundain; cynigiodd Harri V bardwn i Owain drwy Gilbert Talbot yn 1415, a’i adnewyddu ym mis Chwefror 1416, gan anfon y tro hwn nid Talbot yn unig ond mab Owain ei hun, Maredudd; yn Rholiau Harri V, 1421: pardwn i Faredudd fab Owain ‘yn ôl y gorchymyn sanctaidd na ddwg y mab gamweddau’r tad’; canodd Lewys Glyn Cothi i Wenllian, merch Owain: roedd ei thad yn dywysog nerthol, a Chymru gyfan yn ei gyngor."),
        url=_BRAD, lang="en"),
    "wi-canolfan-pennal2": dict(short=("Canolfan Owain Glyndŵr", "Canolfan Owain Glyndŵr"),
        t="The Pennal Letter, part two: the letters patent of 31 March 1406 (translation of 1910)",
        by=("Canolfan Owain Glyndŵr, Machynlleth (archived)", "Canolfan Owain Glyndŵr, Machynlleth (archif)"),
        note=("Owain received the French king’s articles from his envoys Hugh Eddowyer, of the Order of Preachers, and Morris Kery on 8 March 1406; the king wished that ‘as they are bound and united in temporal matters, so also will they be united in spiritual things’; ‘following the advice of our council, we have called together the nobles of our race, the prelates of our Principality and others’; Benedict to be recognised; then the articles: censures lifted; orders and titles since Gregory XI confirmed; St Davids restored as a metropolitan church, with the names of twenty-four archbishops after David, and the suffragans Exeter, Bath, Hereford, Worcester, Leicester (now Coventry and Lichfield), St Asaph, Bangor and Llandaff; prelates and clergy ‘who know our language’; appropriations to English monasteries and colleges annulled; the princes’ chapels free; ‘two universities or places of general study, namely, one in north Wales and the other in south Wales’; Henry of Lancaster condemned; remission of sins for those who fight him; ‘Given at Pennal on the thirty-first day of March, A.D. 1406, and in the sixth year of our rule.’",
              "Derbyniodd Owain erthyglau brenin Ffrainc gan ei negeswyr Hugh Eddouyer, o Urdd Sant Dominic, a Maurice Kerry ar 8 Mawrth 1406; dymunai’r brenin iddynt ‘gerdded gyda’i gilydd yn nhŷ yr Arglwydd’; ‘yn unol â thrafodaethau ein cyngor galwyd ynghyd uchelwyr ein hil ac esgobion ein tywysogaeth’; Bened i’w gydnabod; yna’r erthyglau: dileu ceryddon; cadarnhau urddau a theitlau er Gregori XI; adfer Tyddewi’n eglwys archesgobol, gydag enwau pedwar archesgob ar hugain wedi Dewi, a’r esgobaethau Caerwysg, Caerfaddon, Henffordd, Caerwrangon, Caerlŷr (bellach Coventry a Chaerlwytgoed), Llanelwy, Bangor a Llandaf; clerigwyr ‘sydd o leiaf yn hyddysg yn ein hiaith’; dirymu meddiant mynachlogydd a cholegau’r Saeson ar eglwysi plwyf; rhyddid capeli’r tywysogion; ‘dwy brifysgol neu leoedd astudio cyffredinol, sef un yng ngogledd Cymru a’r llall yn ne Cymru’; condemnio Harri o Lancaster; maddeuant i’r rhai a ymladdai yn ei erbyn; ‘Rhoddwyd ym Mhennal ar ddydd olaf Mawrth, ym mlwyddyn ein Harglwydd 1406 ac yn chweched flwyddyn ein teyrnasiad.’"),
        url="https://web.archive.org/web/2020/http://www.canolfanglyndwr.org/pennal-2.php", lang="en"),
}

# ---------------------------------------------------------------- 14 December 2026: the war long read grown to 20+ minutes
_OGSBY = ("The Owain Glyndŵr Society, owain-glyndwr.wales", "Cymdeithas Owain Glyndŵr, owain-glyndwr.wales")
_OGSSH = ("Owain Glyndŵr Society", "Cymdeithas Owain Glyndŵr")
_USKBY = ("Adam of Usk, trans. E. Maunde Thompson, Henry Frowde, 1904", "Adda o Frynbuga, cyf. E. Maunde Thompson, Henry Frowde, 1904")
_USKURL = "https://archive.org/stream/chroniconadaedeu00adamuoft/chroniconadaedeu00adamuoft_djvu.txt"


def _gogs(t, path, en, cy):
    return dict(short=_OGSSH, t=t, by=_OGSBY, note=(en, cy), url="https://www.owain-glyndwr.wales/timeline/" + path, lang="en")


def _gbrad(t, en, cy):
    return dict(short=_BRADSHORT, t="Owen Glyndwr and the Last Struggle for Welsh Independence, " + t, by=_BRADBY,
                note=(en, cy), url=_BRAD, lang="en")


CITES.update({
    "gw-ogs-1400": _gogs("Owain Glyndŵr timeline: 1400", "timeline_1400.html",
        "24 September 1400: Glyndŵr and his men were defeated at the battle of Vyrnwy, near Welshpool, by an army led by Hugh Burnell; 28 September: Henry IV left Shrewsbury to invade north Wales on his first ‘Royal Expedition’; 15 October: Henry IV returned to Shrewsbury with little to show for his efforts; 8 November: Henry IV confiscated Glyndŵr’s estates and gave them to John Beaufort, his half-brother.",
        "24 Medi 1400: trechwyd Glyndŵr a’i wŷr ym mrwydr Efyrnwy, ger y Trallwng, gan fyddin dan Hugh Burnell; 28 Medi: gadawodd Harri IV Amwythig i oresgyn gogledd Cymru ar ei ‘daith frenhinol’ gyntaf; 15 Hydref: dychwelodd Harri IV i Amwythig heb fawr i’w ddangos am ei ymdrech; 8 Tachwedd: atafaelodd Harri IV ystadau Glyndŵr a’u rhoi i John Beaufort, ei hanner brawd."),
    "gw-ogs-1403": _gogs("Owain Glyndŵr timeline: 1403", "timeline_1403.html",
        "24 June 1403: the Welsh of Brycheiniog attacked Brecon Castle; 3 July: at Llandeilo Fawr Glyndŵr joined Henry Dwn, who had attacked Dinefwr Castle; 13 August: Henry Dwn and his son led an attack on Kidwelly Castle; November: a French fleet joined Glyndŵr in attacking Caernarfon Castle.",
        "24 Mehefin 1403: ymosododd Cymry Brycheiniog ar gastell Aberhonddu; 3 Gorffennaf: yn Llandeilo Fawr ymunodd Glyndŵr â Henry Dwn, a oedd wedi ymosod ar gastell Dinefwr; 13 Awst: arweiniodd Henry Dwn a’i fab ymosodiad ar gastell Cydweli; Tachwedd: ymunodd llynges o Ffrainc â Glyndŵr i ymosod ar gastell Caernarfon."),
    "gw-ogs-1404": _gogs("Owain Glyndŵr timeline: 1404", "timeline_1404.html",
        "20 August 1404: after a heavy defeat at the battle of Campstone Hill (near Grosmont), Glyndŵr’s men won the battle of Craig-y-Dorth (near Monmouth); September 1404: Beaumaris Castle was captured by a Welsh force.",
        "20 Awst 1404: wedi colled drom ym mrwydr Campstone Hill (ger y Grysmwnt), enillodd gwŷr Glyndŵr frwydr Craig-y-Dorth (ger Trefynwy); Medi 1404: cipiwyd castell Biwmares gan lu Cymreig."),
    "gw-ogs-1405": _gogs("Owain Glyndŵr timeline: 1405", "timeline_1405.html",
        "August 1405: Cardigan Castle was captured, which allowed Glyndŵr an escape route up the west coast; November 1405: the people of Pembroke paid Glyndŵr £200 in silver not to attack them.",
        "Awst 1405: cipiwyd castell Aberteifi, a roddodd i Lyndŵr ffordd ddihangfa i fyny arfordir y gorllewin; Tachwedd 1405: talodd pobl Penfro £200 mewn arian i Lyndŵr rhag iddo ymosod arnynt."),
    "gw-ogs-1406": _gogs("Owain Glyndŵr timeline: 1406–1409", "timeline_1406-1409.html",
        "4 April 1406: Robert III of Scotland died, he had been a supporter of Glyndŵr; October 1406: Gower, the Towy valley and most of Ceredigion surrendered to Henry IV, probably due to pardons offered by Prince Henry; 18 November 1406: Glyndŵr’s men attacked Rhuddlan; 23 November 1407: the assassination of the duc d’Orléans in Paris, a supporter of Glyndŵr.",
        "4 Ebrill 1406: bu farw Robert III, brenin yr Alban, a fu’n gefnogwr i Lyndŵr; Hydref 1406: ildiodd Gŵyr, dyffryn Tywi a’r rhan fwyaf o Geredigion i Harri IV, oherwydd y pardynau a gynigiodd y tywysog Harri, mae’n debyg; 18 Tachwedd 1406: ymosododd gwŷr Glyndŵr ar Ruddlan; 23 Tachwedd 1407: llofruddiwyd dug Orléans ym Mharis, un o gefnogwyr Glyndŵr."),
    "gw-ogs-1410": _gogs("Owain Glyndŵr timeline: 1410–1416", "timeline_1410-1416.html",
        "Spring 1412: Dafydd Gam was captured and then held for ransom by Glyndŵr; 9 April 1413: Henry V was crowned, Catrin Glyndŵr and her children had died in the Tower of London before this date; 10 March 1414: the earl of Arundel, Sir Edward Charleton and David Holbache supervised the surrender of 600 of Glyndŵr’s army at Bala.",
        "Gwanwyn 1412: daliwyd Dafydd Gam a’i gadw am bridwerth gan Lyndŵr; 9 Ebrill 1413: coronwyd Harri V, ac roedd Catrin Glyndŵr a’i phlant wedi marw yn Nhŵr Llundain cyn hynny; 10 Mawrth 1414: goruchwyliodd iarll Arundel, Syr Edward Charleton a David Holbache ildio 600 o fyddin Glyndŵr yn y Bala."),
    "gw-brad-1401exp": _gbrad("chapter IV (pp. 148–151): the king at Strata Florida, 1401",
        "In October 1401 the king’s army went to Bangor and Caernarfon, round the western edge of the Snowdon mountains, and into Cardiganshire to Strata Florida, where eleven Welsh princes lay under forty yew trees; Henry let the abbey be plundered, turned out the monks and stabled his horses at the high altar; Llewelyn ab Griffith Vychan of Cayo, who used sixteen casks of wine a year, offered to guide the troops to Owain, misled them, declared that two of his sons were with Glyndwr, and was executed; Henry disbanded his army at Shrewsbury before the end of October and pardoned the ‘Commons of Cardigan’, allowing them to keep their language.",
        "Ym mis Hydref 1401 aeth byddin y brenin i Fangor a Chaernarfon, o amgylch ymyl orllewinol mynyddoedd Eryri, ac i Geredigion i Ystrad Fflur, lle gorweddai un ar ddeg o dywysogion Cymru dan ddeugain ywen; gadawodd Harri i’r abaty gael ei ysbeilio, troi’r mynachod allan a stablu ei geffylau wrth yr allor fawr; cynigiodd Llywelyn ap Gruffudd Fychan o Gaeo, a yfai un gasgen ar bymtheg o win y flwyddyn, arwain y milwyr at Owain, eu camarwain, datgan bod dau o’i feibion gyda Glyndŵr, a chafodd ei ddienyddio; chwalodd Harri ei fyddin yn Amwythig cyn diwedd Hydref a rhoi pardwn i ‘Gyffredin Aberteifi’, gan adael iddynt gadw eu hiaith."),
    "gw-brad-1402storm": _gbrad("chapter V (pp. 177–181): the storms of September 1402",
        "Three great armies were to assemble on 27 August 1402 at Chester, Shrewsbury and Hereford under the Prince of Wales, the king and the earl of Warwick, and crossed the border in the first week of September; ‘Never within man’s memory had there been such a September in the Welsh mountains’; Dee, Usk and Wye ‘roared bank-high’; the royal tent was blown flat and Henry escaped injury by being in full armour; Hardyng: the king ‘Had never but tempest foule and raine As long as he was ay in Wales grounde’; by 22 September ‘there was not an Englishman in Wales outside the castles’; Shakespeare’s Glendower: ‘Thrice from the banks of Wye And sandy-bottomed Severn have I sent Him bootless home, and weather-beaten back’, and Bradley: ‘Shakespeare is accurate enough so far’.",
        "Roedd tair byddin fawr i ymgynnull ar 27 Awst 1402 yng Nghaer, Amwythig a Henffordd dan dywysog Cymru, y brenin ac iarll Warwick, a chroesasant y ffin yn wythnos gyntaf Medi; ‘Ni fu erioed o fewn cof dyn y fath Fedi ym mynyddoedd Cymru’; rhuodd Dyfrdwy, Wysg a Gwy dros eu glannau; chwythwyd pabell y brenin i’r llawr a dihangodd Harri rhag niwed am ei fod mewn arfwisg lawn; Hardyng: ni chafodd y brenin ddim ond tymestl a glaw tra bu yng Nghymru; erbyn 22 Medi nid oedd Sais yng Nghymru y tu allan i’r cestyll; Glendower Shakespeare: deirgwaith yr anfonodd Harri Bolingbroke adref yn waglaw ac wedi’i guro gan y tywydd, a Bradley: mae Shakespeare yn ddigon cywir hyd yma."),
    "gw-brad-mortimer": _gbrad("chapter V (pp. 183–184): Mortimer’s letter of 13 December 1402",
        "The marriage was celebrated ‘about the end of November’; ‘A fortnight afterwards Mortimer wrote to his Radnor tenants this letter in French’: ‘Oweyn Glyndwr has raised a quarrel of which the object is, if King Richard be alive, to restore him to his crown; and if not that, my honoured nephew, who is the right heir to the said crown, shall be King of England, and that the said Oweyn will assert his right in Wales … the said quarrel is good and reasonable’; ‘Written at Melenyth the 13th day of December’, to John Greyndor, Howell Vaughan and all the gentles and commons of Radnor and Presteigne.",
        "Dathlwyd y briodas ‘tua diwedd Tachwedd’; bythefnos wedyn ysgrifennodd Mortimer y llythyr hwn yn Ffrangeg at ei denantiaid ym Maesyfed: bod Owain Glyndŵr wedi codi cweryl er mwyn adfer y brenin Richard i’w goron os oedd yn fyw, ac os nad oedd, er mwyn i’w nai anrhydeddus, gwir etifedd y goron, fod yn frenin Lloegr, ac y byddai Owain yn hawlio ei hawl yng Nghymru; bod y cweryl yn ‘dda a rhesymol’; ‘Ysgrifennwyd ym Maelienydd y 13eg dydd o Ragfyr’, at John Greyndor, Hywel Fychan a holl foneddigion a chyffredin Maesyfed a Llanandras."),
    "gw-brad-hopcyn": _gbrad("chapter VI (pp. 197–198): Hopkyn ap Thomas of Gower",
        "While lying at Carmarthen, Owain sent for a Welshman out of Gower famed for forecasting and ‘skill in interpreting the Brut’: ‘Hopkyn ap Thomas was the name of this prophet of Gower’, who told him that ‘within a short time he would be taken prisoner under a black banner between Carmarthen and Gower’; Bradley calls him ‘a false prophet, as it so turned out’.",
        "Tra oedd yng Nghaerfyrddin, anfonodd Owain am Gymro o Ŵyr a oedd yn enwog am ragweld y dyfodol ac am ei ‘fedr yn dehongli’r Brut’: Hopcyn ap Tomas oedd enw’r proffwyd hwn o Ŵyr, a dywedodd wrtho y byddai cyn hir yn cael ei ddal dan faner ddu rhwng Caerfyrddin a Gŵyr; geilw Bradley ef yn ‘broffwyd gau, fel y digwyddodd’."),
    "gw-brad-morgannwg": _gbrad("chapter VIII (p. 245): Owain in Morgannwg",
        "From the manuscripts collected by Iolo Morganwg, ‘an apparently contemporaneous though anonymous writer’: Owain came to Cardiff, ‘destroyed it and won the castle’; ‘The country people collected round him with one accord’; Glyndwr ‘took away from the rich and powerful and distributed the plunder among the weak and poor’; ‘A bloody battle took place at Bryn Owen (Stallingdown) near Cowbridge’.",
        "O’r llawysgrifau a gasglodd Iolo Morganwg, gan ‘awdur dienw a oedd, mae’n debyg, yn byw ar y pryd’: daeth Owain i Gaerdydd, ‘ei distrywio ac ennill y castell’; ymgasglodd pobl y wlad o’i amgylch ‘yn unfryd’; ‘cymerodd oddi ar y cyfoethog a’r grymus a rhannu’r ysbail rhwng y gwan a’r tlawd’; bu brwydr waedlyd ym Mryn Owain (Stalling Down) ger y Bont-faen."),
    "gw-usk-caernarfon": dict(short=("Adam of Usk", "Adda o Frynbuga"), t="Chronicon Adae de Usk, A.D. 1377–1421, pp. 238–239", by=_USKBY,
        note=("‘The commons of Cardigan, being pardoned their lives, deserted Owen … being allowed to use the Welsh tongue, although its destruction had been determined on by the English’; ‘On the morrow of All Hallows (2nd November), Owen, seeking to lay siege to Caernarvon, there, in the midst of a great host, unfurled his standard, a golden dragon on a white field’; David ap Jevan Goz of Cardigan, who for twenty years had fought against the Saracens with the king of Cyprus, sent by the king of France to the king of Scotland on Owen’s behalf, was taken by English sailors and imprisoned in the Tower of London; Owen’s messengers bearing letters to the king of Scotland and lords of Ireland were taken in Ireland and beheaded.",
              "Gadawodd cyffredin Aberteifi Owain wedi cael pardwn am eu bywydau, a chawsant ddefnyddio’r iaith Gymraeg er bod y Saeson wedi penderfynu ei dinistrio; drannoeth Gŵyl yr Holl Saint (2 Tachwedd), wrth geisio gwarchae ar Gaernarfon, dadlennodd Owain ei faner yng nghanol llu mawr, ‘draig aur ar faes gwyn’; daliwyd Dafydd ab Ieuan Goch o Geredigion, a fu’n ymladd am ugain mlynedd yn erbyn y Saraseniaid gyda brenin Cyprus, ac a anfonwyd gan frenin Ffrainc at frenin yr Alban ar ran Owain, gan forwyr Seisnig a’i garcharu yn Nhŵr Llundain; daliwyd negeswyr Owain â llythyrau at frenin yr Alban ac arglwyddi Iwerddon yn Iwerddon a’u dienyddio."),
        url=_USKURL, lang="en"),
    "gw-usk-letters": dict(short=("Adam of Usk", "Adda o Frynbuga"), t="Chronicon Adae de Usk, A.D. 1377–1421, pp. 239–241: Owain’s letters to Scotland and Ireland", by=_USKBY,
        note=("To the king of Scots: ‘Brutus, your most noble ancestor and mine … begat three sons, to wit: Albanact, Locrine, and Camber … the issue of the same Camber reigned royally down to Cadwalladar, who was the last crowned king of my people, and from whom I, your simple cousin, am descended in direct line … under the tyranny and bondage of mine and your mortal foes the Saxons … the prophecy saith that I shall be delivered by the aid and succour of your royal majesty’. To the lords of Ireland: a war ‘which we have manfully waged now for nearly two years past’; ‘you and yours, our well-beloved cousins in Ireland’; ‘our people who now this long while are oppressed by our said foes and yours’.",
              "At frenin yr Alban: bod Brutus, ‘eich cyndad ardderchocaf chi a minnau’, wedi cenhedlu tri mab, Albanact, Locrinus a Chamber; bod hil Camber wedi teyrnasu hyd Gadwaladr, ‘brenin coronog olaf fy mhobl’, ac yntau, ‘eich cefnder syml’, yn disgyn ohono mewn llinell union; dan ormes a chaethiwed ‘eich gelynion marwol chi a minnau, y Saeson’; bod y broffwydoliaeth yn dweud y câi ei waredu drwy gymorth ei fawrhydi. At arglwyddi Iwerddon: rhyfel ‘a ymladdasom yn wrol ers bron i ddwy flynedd’; ‘chwi a’ch pobl, ein cefndryd annwyl yn Iwerddon’; ‘ein pobl a orthrymwyd ers amser maith gan ein gelynion ni a chwithau’."),
        url=_USKURL, lang="en"),
})

_BY20 = ("CC BY 2.0", _C + "licenses/by/2.0")
FIGS.update({
    "mount": _f("Owain Glyndwr's Mount from the A5 road - geograph.org.uk - 1862225.jpg", "Jeremy Bolwell", _SA2,
                "Owain Glyndŵr’s Mount by the Dee at Glyndyfrdwy, where he was proclaimed Prince of Wales on 16 September 1400",
                "Tomen Owain Glyndŵr ger afon Dyfrdwy yng Nglyndyfrdwy, lle cyhoeddwyd ef yn Dywysog Cymru ar 16 Medi 1400", 640, 480),
    "hyddgen": _f("Hyddgen.jpg", "Lyn Léwis Dafis", _BY25,
                  "The memorial stone to the battle of Hyddgen on Pumlumon, where Owain won his first great victory in 1401",
                  "Y gofeb i frwydr Hyddgen ar Bumlumon, lle’r enillodd Owain ei fuddugoliaeth fawr gyntaf yn 1401", 1280, 960),
    "mach": _f("Central Machynlleth, June 2016.jpg", "Celuici", _SA4,
               "Machynlleth on the Dyfi, where Owain called his first parliament in June 1404",
               "Machynlleth ar lan Dyfi, lle galwodd Owain ei senedd gyntaf ym Mehefin 1404", 1280, 853),
    "woodbury": _f("Woodbury Hill - geograph.org.uk - 417775.jpg", "Philip Halling", _SA2,
                   "Woodbury Hill near Worcester, where the army of Wales and France camped in August 1405",
                   "Woodbury Hill ger Caerwrangon, lle gwersyllodd byddin Cymru a Ffrainc ym mis Awst 1405", 640, 426),
    "harlech": _f("Harlech Castle, Merionethshire, Wales - 25-06-2017.jpg", "Cmao20", _SA4,
                  "Harlech Castle on its rock, Owain’s court from 1404, which held out for him until early 1409",
                  "Castell Harlech ar ei graig, llys Owain o 1404, a ddaliodd drosto hyd ddechrau 1409", 1280, 657),
})
