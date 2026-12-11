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
 dict(id="glyndwr-war", era="medieval", art="castle", mins=15, figs=FIGS,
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
              "Derbyniodd Owain erthyglau brenin Ffrainc gan ei negeswyr Hugh Eddouyer, o Urdd Sant Dominic, a Maurice Kerry ar 8 Mawrth 1406; dymunai’r brenin iddynt ‘gerdded gyda’i gilydd yn nhŷ yr Arglwydd’; ‘yn unol â thrafodaethau ein cyngor galwyd ynghyd uchelwyr ein hil ac esgobion ein tywysogaeth’; Bened i’w gydnabod; yna’r erthyglau: dileu ceryddon; cadarnhau urddau a theitlau er Gregori XI; adfer Tyddewi’n eglwys archesgobol, gydag enwau pedwar archesgob ar hugain wedi Dewi, a’r esgobaethau Caerwysg, Caerfaddon, Henffordd, Caerwrangon, Caerlŷr (bellach Coventry a Chaerlwytgoed), Llanelwy, Bangor a Llandaf; clerigwyr ‘sydd o leiaf yn hyddysg yn ein hiaith’; dirymu meddiant mynachlogydd a cholegau’r Saeson ar eglwysi plwyf; rhyddid capeli’r tywysogion; ‘dwy brifysgol neu leoedd astudio cyffredinol, sef un yng Ngogledd Cymru a’r llall yn Ne Cymru’; condemnio Harri o Lancaster; maddeuant i’r rhai a ymladdai yn ei erbyn; ‘Rhoddwyd ym Mhennal ar ddydd olaf Mawrth, ym mlwyddyn ein Harglwydd 1406 ac yn chweched flwyddyn ein teyrnasiad.’"),
        url="https://web.archive.org/web/2020/http://www.canolfanglyndwr.org/pennal-2.php", lang="en"),
}
