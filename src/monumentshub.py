"""Monuments of Wales (Ifan, 13 December 2026: "a page on Gwal y Filiast and all the other historical monuments in Wales").
The hub page monuments.html: the cromlech, standing stone, stone circle, inscribed stone and cross pages as cards at
the top (newest first within each group), the story of the monuments below (hub rule: cards at top, story below).
Each new monument page joins by adding its place id to the right group in GROUPS. The pages still to write are listed
in notes/monuments-todo.md (595 Cadw scheduled monuments on 13 Dec 2026). Cites are the pages' own (m01-, m02-, ...).
"""
g = {}


def setup(build_globals):
    g.update(build_globals)


GROUPS = [  # (heading EN, heading CY, place ids, newest first)
    ("Burial Chambers and Cromlechs", "Siambrau Claddu a Chromlechi",
     ["ty-illtyd-and-the-circles-of-brycheiniog", "graig-fawr-and-coed-y-cwm-tombs", "tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe", "beddau-folau-clyro-and-the-cists-of-rhayader", "gwernvale-garn-coch-and-bailey-bach", "long-barrows-of-gwernyfed-and-llanigon", "long-barrows-of-talgarth-and-llangors", "penally-cross-knightston-and-llan", "inscribed-stones-of-maenclochog-and-morvil", "inscribed-stones-of-sealyham-and-llangwarren", "ogham-stones-of-cilgerran-and-bridell", "stones-and-crosses-of-crymych-and-boncath", "crosses-of-eglwyswrw-and-nevern", "rhos-y-clegyrn-and-the-crosses-of-pencaer", "crosses-and-holy-well-of-cwm-gwaun", "stones-and-crosses-of-dinas", "standing-stones-and-crosses-of-dewisland", "harold-stone-and-the-stones-of-rhos", "devils-quoits-of-stackpole", "standing-stones-of-hayscastle-and-wolfscastle", "waun-mawn-and-the-stones-of-tafarn-y-bwlch", "standing-stones-of-mynachlog-ddu", "bedd-morris-and-the-stones-of-cwm-gwaun", "standing-stones-of-maenclochog", "dyffryn-circle-and-the-stones-of-puncheston", "ffyst-samson-and-the-stones-of-pencaer", "trellyffaint-and-the-cup-marked-stones", "tre-wallter-llwyd-and-the-tombs-of-mathry", "devils-quoit-and-the-tombs-of-the-haven", "tombs-of-dewisland", "bedd-yr-afanc-and-mountain-tombs", "garn-turne-and-the-tombs-of-wolfscastle", "garn-wen-and-pen-rhiw-tombs-of-goodwick", "gwern-y-cleppa-long-barrow", "carn-llechart-and-pen-yr-alltwen", "heston-brake-and-thornwell-long-barrows", "gaer-llwyd-burial-chamber",
      "standing-stones-of-east-anglesey", "hwylfar-ceirw-and-the-great-orme", "standing-stones-of-eifionydd",
      "standing-stones-of-the-alaw", "standing-stones-of-llanfechell", "henblas-and-the-stone-of-malltraeth",
      "standing-stones-of-glynllifon", "bwlch-y-ddeufaen-and-the-old-road", "sling-and-the-stones-of-arfon",
      "maen-chwyf-and-the-stones-of-rhosybol", "hendrefor-and-the-stones-of-cwm-cadnant", "bryn-yr-hen-bobl-and-the-tombs-of-plas-newydd",
      "pant-y-saer-and-the-tombs-of-benllech", "tombs-and-stones-of-four-crosses", "tombs-and-stones-of-west-llyn",
      "tombs-of-eifionydd", "bachwen-and-the-monuments-of-clynnog", "carneddau-hengwm-and-the-circles-of-ardudwy",
      "tombs-of-dyffryn-ardudwy-and-llanfair", "tyddyn-bleiddyn-and-ffynnon-fair-cefn", "monuments-of-llandrillo",
      "monuments-of-the-upper-conwy", "hendre-waelod-and-llety-r-filiast", "maen-y-bardd-and-the-stones-of-tal-y-fan",
      "monuments-of-llandovery-and-llangadog", "stones-of-mynydd-llangyndeyrn", "morfa-bychan-burial-chambers",
      "stones-of-llansteffan-and-llangain", "stones-of-cynwyl-elfed-and-llangeler", "stones-of-efailwen-and-the-taf",
      "cromlechs-coity-tythegston-creigiau", "llech-y-drybedd-nevern", "cerrig-y-gof-newport", "carn-wnda-llanwnda", "garn-gilfach-pencaer",
      "carn-llidi-burial-chambers", "gwal-y-filiast-llanglydwen", "twlc-y-filiast-llangynog", "kings-quoit-manorbier", "coetan-arthur-st-davids-head",
      "cefnamwlch-coetan-arthur",
      "pentreifan", "carregsamson", "carreg-coetan-arthur-chambered-tomb", "st-lythans-chambered-tomb", "tinkinswood",
      "maenceti", "parclebreos", "brynceliddu", "barclodiad", "lligwy-burial-chamber", "trefignath-chambered-tomb",
      "bodowyr-chambered-tomb", "presaddfed-chambered-tomb", "din-dryfol-chambered-tomb", "ty-newydd-chambered-tomb",
      "dyffryn-ardudwy-chambered-tomb", "capel-garmon-chambered-tomb"]),
    ("Standing Stones, Circles and Cairns", "Meini Hirion, Cylchoedd a Charneddau",
     ["stones-of-abermarlais-cilgwyn-and-garn-fawr", "stones-of-pen-y-coed-banc-wernwgan-and-st-dyfans-well", "stones-of-pentre-ynys-bancycapel-and-vaynor-henge", "stones-of-ramsey-skomer-pen-cnwc-and-rosepool", "stones-of-llygad-y-cleddau-summerton-and-tre-seisyllt", "standing-stones-of-the-ponterwyd-uplands", "amroth-longstone-parc-y-garreg-and-the-love-stone", "stones-of-carn-ingli-and-the-preseli-foothills", "maen-llwyd-standing-stone-gadair-fawr", "saith-maen-and-the-dorwen-stone-of-the-upper-tawe", "gelligaer-common-stone-and-the-tegernacus-stone", "sampsons-jack-and-the-standing-stones-of-west-gower", "hyddgen-stone-row-and-the-standing-stones-of-arwystli", "standing-stones-of-st-harmon-abbey-cwmhir-and-llanwrtyd", "maen-beuno-and-the-standing-stones-of-mochnant", "carreg-lwyd-and-the-stone-rows-of-carno", "four-stones-of-old-radnor-and-the-stones-of-the-wye", "standing-stones-of-llanwrthwl-llanelwedd-and-aberedw", "fish-stone-and-the-standing-stones-of-crickhowell", "standing-stones-of-llangynidr-talybont-and-llanhamlach", "battle-stone-maen-richard-and-the-stones-of-brecon", "standing-stones-of-llywel-and-the-cray", "saith-maen-and-the-standing-stones-of-llanafanfawr", "maen-serth-and-the-stone-rows-of-rhayader", "burry-stones-and-newton-henge-gower", "standing-stones-of-llannon-llanedi-and-swansea", "court-stones-and-the-standing-stones-of-glascwm", "standing-stones-of-llanegwad-llanpumsaint-and-llanwinio", "hirfaen-and-the-standing-stones-of-the-teifi", "stone-rows-of-hiraethog-and-carreg-y-llech", "standing-stones-of-tregaron-and-the-ceredigion-uplands", "llech-gron-and-the-standing-stones-of-the-ceredigion-coast", "llech-idris-and-the-standing-stones-of-meirionnydd", "standing-stones-of-llangyndeyrn-and-kidwelly", "standing-stones-of-st-clears-laugharne-and-llangynog", "standing-stones-of-llandrindod-glascwm-and-radnor-forest", "carreg-bica-and-the-standing-stones-of-neath-and-margam", "buwch-ar-llo-and-the-standing-stones-of-north-ceredigion", "standing-stones-of-llanbedr-and-fonlief-hir", "grey-hill-and-the-standing-stones-of-gwent", "eglwys-gwyddelod-and-the-stones-of-tywyn", "stone-rows-of-arthog-and-cregennen", "standing-stones-of-cilycwm-and-mynydd-mallaen", "standing-stones-of-myddfai-dyffryn-cennen-and-caeo", "maen-cattwg-and-the-cup-marked-stones-of-glamorgan", "stone-circles-of-the-usk-headwaters", "six-stones-the-fedw-and-y-capel-circles", "stone-circles-of-clocaenog-eglwyseg-and-cynwyd", "cwmbiga-kerry-hill-and-the-llwyn-wron-cursus", "rhos-y-beddau-and-the-stones-of-the-tanat-and-vyrnwy", "stone-circles-of-radnor-and-builth", "stone-circles-of-the-ceredigion-hills", "stone-circles-of-llanbrynmair-and-llyn-y-tarw", "meini-gwyr-castell-garw-and-ffynnon-newydd", "maen-llia-standing-stone", "cerrig-duon-stone-circle", "bryn-cader-faner-cairn-circle", "ty-mawr-standing-stone",
      "penrhosfeilw-standing-stones", "harolds-stones-trellech", "gors-fawr-stone-circle", "druids-circle-penmaenmawr",
      "carn-menyn-bluestones", "castell-bryngwyn-prehistoric-enclosure"]),
    # (review list 9, no. 208) the inscribed stones and crosses, from pages already on the site
    ("Inscribed Stones and Crosses", "Cerrig Arysgrifenedig a Chroesau",
     ["holy-wells-of-carncwn-llanfyrnach-new-moat-and-st-caradog", "carno-cross-and-the-church-of-st-john", "cilymaenllwyd-cross-pwll", "st-georges-well-abergele", "hanmer-churchyard-cross", "carantacus-stone-llandissilio", "ffynnon-gybi-holy-well-llangybi", "ffynnon-gwenfaen-and-ffynnon-allgo", "holy-wells-of-gwent-angoeron-cybi-and-the-virtuous-well", "carved-stones-of-court-herbert-llanmihangel-and-tarren-deusant", "llandough-pillar-cross-and-the-penarth-cross", "holy-wells-of-strata-florida-and-ystrad-meurig", "crosses-of-llangan-and-st-brides-major", "early-crosses-of-llangennith-llanmadoc-and-llangyfelach", "churchyard-crosses-of-llanwern-marshfield-machen-and-llantarnam", "maen-madoc-and-the-early-stones-of-defynnog-and-llanfrynach", "st-meiligs-cross-and-the-crosses-of-llowes-cwmdu-and-partrishow", "churchyard-crosses-of-llanvetherine-llanvapley-and-llanfoist", "churchyard-crosses-of-dingestow-llangovan-and-trellech", "churchyard-crosses-of-magor-undy-portskewett-and-penterry", "cross-stones-of-nefyn-pistyll-and-llangybi", "inscribed-stones-of-llanaelhaearn-dolbenmaen-and-talsarnau", "inscribed-stones-of-llanfaelog-aberffraw-and-llangaffo", "churchyard-crosses-of-llanarth-bettws-newydd-and-raglan", "churchyard-crosses-of-llanover-llanwenarth-and-cwmyoy", "crosses-of-mitchel-troy-penallt-kilgwrrwg-and-st-arvans", "crosses-of-corwen-derwen-llandrillo-and-llanrhudd", "crosses-and-stones-of-whitford-rhuddlan-and-trelawnyd", "inscribed-stones-of-bardsey-llangian-and-aberdaron", "inscribed-stones-of-llanwnnws-llanllyr-and-llanilar", "corbalengus-stone-of-penbryn-and-the-silian-stone", "inscribed-stones-of-gwytherin-and-llangernyw", "churchyard-crosses-of-bedwas-bedwellty-and-st-mellons", "inscribed-stones-of-cenarth-llanfihangel-ar-arth-and-llanpumsaint", "stones-and-crosses-of-llanglydwen-henllanfallteg-and-llansadurnen", "inscribed-stones-and-crosses-of-merthyr-mawr", "coychurch-crosses-and-the-stones-of-nottage-and-pyle", "inscribed-stones-of-penmachno-and-voelas", "carewcross", "maenachwyfan", "eliseg", "margam", "nanhyfer"]),
]

READS = [  # (link, label EN, label CY, title EN, title CY, line EN, line CY)
    ("story-stones.html", "Long read", "Erthygl", "The Standing Stones of Wales", "Meini Hirion Cymru",
     "The tall stones raised across Wales in the Bronze Age, and what they marked.",
     "Y meini tal a godwyd ar draws Cymru yn yr Oes Efydd, a’r hyn a nodent."),
    ("story-inscribed.html", "Long read", "Erthygl", "The Inscribed Stones of Wales", "Cerrig Arysgrifenedig Cymru",
     "The stones carved with the names of the Britons after Rome, in Latin and in ogham.",
     "Y cerrig a naddwyd ag enwau’r Brythoniaid wedi Rhufain, yn Lladin ac mewn ogam."),
    ("sites.html", "Map", "Map", "Scheduled Monuments Map", "Map Henebion Cofrestredig",
     "Every scheduled monument of Wales on one map.",
     "Pob heneb gofrestredig yng Nghymru ar un map."),
]

STORY_EN = [
    "## The Oldest Buildings in Wales",
    "Long before the first castle or church, the first farmers of Wales raised great tombs of stone. Cadw dates the chambered tombs of Wales to the Neolithic, roughly 4,400 to 2,900 BC, when farming communities built and used them over long periods of time.[[cite:m01-cadw-gwal,m02-cadw-ca]] A cromlech is what is left when the earth or stones of the mound have gone: a huge capstone on its uprights, standing in a field, on a cliff top or above a river, where it has stood for five thousand years.",
    "After the tombs came the standing stones, the stone circles and the ring cairns of the Bronze Age, and after Rome the inscribed stones that carry the names of the Britons in Latin and ogham, and the crosses of the age of the saints. Together they are the monuments of Wales, and Cadw protects thousands of them by law as scheduled monuments.",
    "## Arthur’s Name on the Stones",
    "The people of Wales gave these stones their own names, and many of the names remember Arthur. Writing in Archaeologia Cambrensis in 1872, E. L. Barnwell said that there was hardly a cromlech in Wales that was not called by Arthur’s name, and that a traveller who asked for Arthur’s Stone would at once be understood.[[cite:m01-barnwell]] So there is Coetan Arthur, Arthur’s quoit, on St Davids Head, at Cefnamwlch in Llŷn and at Newport in Pembrokeshire, and Bwrdd Arthur, Arthur’s table, at Gwal y Filiast by the Taf.",
    "Other names keep the old animals of Welsh story. Gwal y Filiast, the lair of the greyhound bitch, is the name of two tombs, one by the Taf at Llanglydwen and one at St Lythans near Cardiff, and Twlc y Filiast, the greyhound bitch’s kennel, stands at Llangynog.",
    "## A Page for Every Monument",
    "I am adding every monument of Wales to the site, one by one, each as a full page in English and Cymraeg: the burial chambers and cromlechs first, then the stone circles, the standing stones, the inscribed stones and crosses, and the holy wells. Where a single stone has too little written about it for its own page, it joins the other stones of its district on a shared page. As each page is written, it joins the cards at the top of this page.",
]

STORY_CY = [
    "## Adeiladau Hynaf Cymru",
    "Ymhell cyn y castell neu’r eglwys gyntaf, cododd ffermwyr cyntaf Cymru feddrodau mawr o gerrig. Mae Cadw yn dyddio beddrodau siambr Cymru i’r cyfnod Neolithig, tua 4,400 i 2,900 CC, pan oedd cymunedau ffermio yn eu codi a’u defnyddio dros gyfnodau hir.[[cite:m01-cadw-gwal,m02-cadw-ca]] Cromlech yw’r hyn sy’n weddill pan fo pridd neu gerrig y twmpath wedi mynd: maen capan enfawr ar ei feini unionsyth, mewn cae, ar ben clogwyn neu uwchben afon, lle mae wedi sefyll ers pum mil o flynyddoedd.",
    "Wedi’r beddrodau daeth meini hirion, cylchoedd cerrig a charneddau cylch yr Oes Efydd, ac wedi Rhufain y cerrig arysgrifenedig sy’n cario enwau’r Brythoniaid mewn Lladin ac ogam, a chroesau oes y saint. Gyda’i gilydd dyma henebion Cymru, ac mae Cadw yn gwarchod miloedd ohonynt drwy gyfraith fel henebion cofrestredig.",
    "## Enw Arthur ar y Meini",
    "Rhoddodd pobl Cymru eu henwau eu hunain i’r meini hyn, ac mae llawer o’r enwau yn cofio Arthur. Wrth ysgrifennu yn Archaeologia Cambrensis yn 1872, dywedodd E. L. Barnwell mai prin oedd cromlech yng Nghymru heb enw Arthur arni, ac y byddai teithiwr a holai am Faen Arthur yn cael ei ddeall ar unwaith.[[cite:m01-barnwell]] Felly mae Coetan Arthur ar Benmaen Dewi, yng Nghefnamwlch yn Llŷn ac yn Nhrefdraeth yn Sir Benfro, a Bwrdd Arthur yng Ngwâl y Filiast ger afon Taf.",
    "Mae enwau eraill yn cadw hen anifeiliaid y chwedlau Cymreig. Gwâl y Filiast yw enw dau feddrod, un ger afon Taf yn Llanglydwen ac un yn Llwyneliddon ger Caerdydd, ac mae Twlc y Filiast yn sefyll yn Llangynog.",
    "## Tudalen i Bob Heneb",
    "Rwy’n ychwanegu pob heneb yng Nghymru at y wefan, fesul un, pob un yn dudalen lawn yn Saesneg a Chymraeg: y siambrau claddu a’r cromlechi yn gyntaf, yna’r cylchoedd cerrig, y meini hirion, y cerrig arysgrifenedig a’r croesau, a’r ffynhonnau sanctaidd. Lle nad oes digon wedi’i ysgrifennu am un maen i gael tudalen ei hun, mae’n ymuno â meini eraill ei ardal ar dudalen a rennir. Wrth i bob tudalen gael ei hysgrifennu, mae’n ymuno â’r cardiau ar frig y dudalen hon.",
]


def _cards(ids):
    D, bi, e = g["D"], g["bi"], g["e"]
    place = {p["id"]: p for p in D.PLACES}
    out = []
    for k in ids:
        p = place.get(k)
        if p:
            out.append(f'<a href="place-{k}.html" data-era="{p["era"]}">{g["see_pic"]([f"place-{k}.html"])}<b>{bi(p["en"], p["cy"])}</b>'
                       f'<span class="dt">{e(p.get("year", ""))}</span><span class="d">{bi(p["dEn"], p["dCy"])}</span></a>')
    return f'<div class="tp-people">{"".join(out)}</div>'


def page():
    bi, section = g["bi"], g["section"]
    reads = "".join(f'<a href="{h}"><span class="n">{bi(le, lc)}</span><b>{bi(te, tc)}</b><span class="d">{bi(de, dc)}</span></a>'
                    for h, le, lc, te, tc, de, dc in READS)
    groups = "".join(section(_cards(ids), he, hc, top=(i == 0)) for i, (he, hc, ids) in enumerate(GROUPS))
    main = (g["hero"]("ancient", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places Overview", "Trosolwg o’r Lleoedd")}</a>', "book",
                      "Places", "Lleoedd", "Monuments of Wales", "Henebion Cymru",
                      "The cromlechs, standing stones, stone circles, inscribed stones and crosses of Wales, from Gwal y Filiast by the Taf to Coetan Arthur on St Davids Head, each with its own story.",
                      "Cromlechi, meini hirion, cylchoedd cerrig, cerrig arysgrifenedig a chroesau Cymru, o Wâl y Filiast ger afon Taf i Goetan Arthur ar Benmaen Dewi, pob un â’i stori ei hun.", art="arches")
            + groups
            + section(f'<div class="ref-desk tp-reads">{reads}</div>', "Read the Stories", "Darllen y Straeon")
            + section(g["prose_bi"](STORY_EN, STORY_CY, "story prose"), "The Story of the Monuments", "Hanes yr Henebion"))
    return g["page"]("monuments.html", "Monuments of Wales: cromlechs, standing stones and circles · History of Wales",
                     "Every Welsh monument on the site: cromlechs and burial chambers like Gwal y Filiast, standing stones, stone circles, inscribed stones and crosses, each with its own page.",
                     main, era="ancient", og_type="website", ld=g["RP"].ld_article("Monuments of Wales", "The cromlechs, standing stones, stone circles and inscribed stones of Wales"),
                     track="page:monuments")
