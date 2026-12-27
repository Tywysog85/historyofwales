"""The courts of Wales in 3D: walk through the courts of the kings and princes, one page each (court-<id>.html).

Asked for by Ifan, 14 November 2026: "Can we add more 3D courts such as Sycharth", and "research how it and the
other courts would have looked". Llys Rhosyr (src/llys.py, llys-rhosyr.html) was the first; these follow it.

HOW A COURT IS MADE
  - The words: one entry in COURTS below: its stops (English and Welsh), the sources each stop rests on, a note on
    what is known and what is imagined, and the page's title and description. The stops are printed on the page as
    ordinary text too, for readers without 3D and for search engines.
  - The 3D: tools/court-<id>.src.js builds the scene (land, buildings, where you stand at each stop) on the shared
    court engine, bundled into src/static/court-<id>.js (see SKILLS.md, "More courts in 3D").
  - The sources: CITES below, keyed "ct-...". A [[cite:key]] marker after a sentence becomes a § chip on the page
    (src/cites.py). The 3D panel shows the same sources by name under each stop.

RULES (EDITORIAL.md): proud and true. Say what the dig found, what the poet says, and what we have imagined, and keep
those apart. Kings are kings; Owain Glyndŵr is Prince of Wales.
"""
import json
import os
import re

g = {}

_MARK = re.compile(r"\[\[cite:[a-z0-9,\- ]+\]\]")


def _plain(s):
    return _MARK.sub("", s)


# ---------- the sources ----------
CITES = {
    "ct-coflein-sycharth": dict(
        short=("Coflein", "Coflein"), t="Sycharth Castle (NPRN 306999)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("The national record of the site: a ditched motte about 50 m across and 10.6 m high with a summit 26 m across, a crescent-shaped bailey 64 m by 32 m on the south-west, "
              "two timber-framed buildings found on the motte top in 1962–63, and the mill, fishponds, warren and deer park of the poem.",
              "Cofnod cenedlaethol y safle: tomen â ffos o’i chwmpas, tua 50 m ar draws a 10.6 m o uchder, â chopa 26 m ar draws, beili ar ffurf cilgant 64 m wrth 32 m i’r de-orllewin, "
              "dau adeilad ffrâm bren a ganfuwyd ar ben y domen yn 1962–63, a melin, pysgodlynnoedd, cwningar a pharc ceirw’r gerdd."),
        url="https://coflein.gov.uk/en/site/306999", url_cy="https://coflein.gov.uk/cy/safle/306999"),
    "ct-hague-1966": dict(
        short=("Hague and Warhurst, 1966", "Hague a Warhurst, 1966"), t="Excavations at Sycharth Castle, Denbighshire, 1962–63",
        by=("D. B. Hague and C. Warhurst, Archaeologia Cambrensis 115 (1966), pp. 108–127", "D. B. Hague a C. Warhurst, Archaeologia Cambrensis 115 (1966), tt. 108–127"),
        note=("The excavation report: the remains of two timber buildings on the motte top, burnt oak from the fire of 1403, and blue roofing slates.",
              "Adroddiad y cloddio: olion dau adeilad pren ar ben y domen, derw wedi’i losgi yn nhân 1403, a llechi to gleision."),
        url=None, lang="en"),
    "ct-williams-pba": dict(
        short=("Proceedings of the British Academy", "Proceedings of the British Academy"),
        t="More than ‘skimble-skamble stuff’: the medieval Welsh poetry associated with Owain Glyndŵr",
        by=("Gruffydd Aled Williams, Proceedings of the British Academy 181 (2012), pp. 1–33", "Gruffydd Aled Williams, Proceedings of the British Academy 181 (2012), tt. 1–33"),
        note=("Reads Iolo Goch’s poem on Sycharth line by line beside the archaeology: the moat, the bridge, the gate for a hundred loads, the timber “couples”, the tiled roof that was most likely slate, the chimney, "
              "the glass windows, the cloister of Westminster and the bell tower of St Patrick’s, and “the fairest timber court” in the kingdom.",
              "Darllen cerdd Iolo Goch i Sycharth fesul llinell ochr yn ochr â’r archaeoleg: y ffos, y bont, y porth i gant o lwythi, y “cyplau” pren, y to teils a oedd yn fwyaf tebyg yn llechi, y simnai, "
              "y ffenestri gwydr, clostr Westminster a chlochdy Padrig, a “thecaf llys bren” y deyrnas."),
        url="https://www.thebritishacademy.ac.uk/documents/2088/pba181p001.pdf", lang="en"),
    "ct-williams-bar": dict(
        short=("British Academy Review, 2011", "British Academy Review, 2011"), t="The Welsh poetry associated with Owain Glyndŵr (the Sir John Rhŷs Memorial Lecture, 2010)",
        by=("Gruffydd Aled Williams, British Academy Review 17 (March 2011), pp. 18–22", "Gruffydd Aled Williams, British Academy Review 17 (Mawrth 2011), tt. 18–22"),
        note=("The house on the motte had a “likely H-shaped plan, consisting of a central hall with flanking wings”; the digging of the 1960s suggests that Iolo’s tiles were in fact slates.",
              "Roedd gan y tŷ ar y domen “gynllun siâp H tebygol”, neuadd ganol ag adain bob ochr; mae cloddio’r 1960au yn awgrymu mai llechi oedd teils Iolo mewn gwirionedd."),
        url="https://www.thebritishacademy.ac.uk/documents/778/BAR17-08-Williams.pdf", lang="en"),
    "ct-iolo-sycharth": dict(
        short=("Iolo Goch, c. 1390", "Iolo Goch, tua 1390"), t="Llys Owain Glyndŵr yn Sycharth",
        by=("Iolo Goch, edited by Dafydd Johnston in Gwaith Iolo Goch (University of Wales Press, 1988), poem X, and with a translation in Iolo Goch: Poems (Gomer, 1993)",
            "Iolo Goch, golygwyd gan Dafydd Johnston yn Gwaith Iolo Goch (Gwasg Prifysgol Cymru, 1988), cerdd X, a chyda chyfieithiad yn Iolo Goch: Poems (Gomer, 1993)"),
        note=("The poem itself, sung at Sycharth before the rising: the moat, the bridge and the gate, the court on the green hill, the lofts, the chimney and the glass, the church-like hall, "
              "the orchard, vineyard, mill, dovecot, fishpond, warren and deer park, Margaret and the children, and a house where no lock was needed.",
              "Y gerdd ei hun, a ganwyd yn Sycharth cyn y gwrthryfel: y ffos, y bont a’r porth, y llys ar y bryn gwyrdd, y llofftydd, y simnai a’r gwydr, y neuadd fel eglwys, "
              "y berllan, y winllan, y felin, y colomendy, y pysgodlyn, y gwningar a’r parc ceirw, Marged a’r plant, a thŷ lle nad oedd angen clo."),
        url="https://en.wikipedia.org/wiki/Owain_Glynd%C5%B5r%27s_Court", lang="en"),
    "ct-hague-drawing": dict(
        short=("RCAHMW drawing", "Llun CBHC"), t="Reconstruction of Sycharth Castle, Llansilin",
        by=("Douglas Hague, ink drawing, Royal Commission on the Ancient and Historical Monuments of Wales (People’s Collection Wales)", "Douglas Hague, llun inc, Comisiwn Brenhinol Henebion Cymru (Casgliad y Werin Cymru)"),
        note=("The excavator’s own picture of how Sycharth may have looked, drawn after the dig.",
              "Llun y cloddiwr ei hun o sut olwg a allai fod ar Sycharth, a dynnwyd wedi’r cloddio."),
        url="https://www.peoplescollection.wales/items/27855", lang="en"),
    "ct-museum-timber": dict(
        short=("Amgueddfa Cymru, 2017", "Amgueddfa Cymru, 2017"), t="Owain Glyndŵr and a timber from Sycharth",
        by=("Dafydd Wiliam, Principal Curator of Historic Buildings, Amgueddfa Cymru – Museum Wales, 15 September 2017", "Dafydd Wiliam, Prif Guradur Adeiladau Hanesyddol, Amgueddfa Cymru, 15 Medi 2017"),
        note=("A great oak beam, with a mortice cut in it, was found when the moat was drained in the 1890s. The museum holds part of it; it may be from the bridge over the moat.",
              "Cafwyd trawst derw mawr, â mortais wedi’i dorri ynddo, pan sychwyd y ffos yn yr 1890au. Mae rhan ohono gan yr amgueddfa; gall ddod o’r bont dros y ffos."),
        url="https://museum.wales/blog/1842/Owain-Glyndr-and-a-timber-from-Sycharth/", lang="en"),
    "ct-gatehouse-sycharth": dict(
        short=("Gatehouse", "Gatehouse"), t="Sycharth Castle, Llansilin",
        by=("The Gatehouse record of castles in Wales, drawing on the Cadw scheduling report and the Clwyd-Powys Archaeological Trust record",
            "Cofnod Gatehouse o gestyll Cymru, yn seiliedig ar adroddiad rhestru Cadw a chofnod Ymddiriedolaeth Archaeolegol Clwyd-Powys"),
        note=("The house in the poem was framed with posts and trusses, with upper rooms, a tiled roof and a chimney; a geophysical survey in 2009 found a second enclosure to the north.",
              "Roedd y tŷ yn y gerdd wedi’i fframio â physt a thrawstiau, ag ystafelloedd uchaf, to teils a simnai; canfu arolwg geoffisegol yn 2009 ail glostir i’r gogledd."),
        url="https://gatehouse-gazetteer.info/Welshsites/292.html", lang="en"),
    "ct-coflein-aber-llys": dict(
        short=("Coflein", "Coflein"), t="Llys at Aber, Abergwyngregyn (NPRN 309171)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("One of the main residences of the princes of Gwynedd in the 13th century: a hall with a cross-wing at either end, 11.2 m by 8.0 m inside, found by excavation in 1993 at the foot of the castle mound, with 13th- and 14th-century material; "
              "repairs recorded in 1289 and 1303; remains still visible in the early 16th century; parchmarks photographed from the air in July 2006.",
              "Un o brif gartrefi tywysogion Gwynedd yn y drydedd ganrif ar ddeg: neuadd ag adain groes ym mhob pen, 11.2 m wrth 8.0 m y tu mewn, a ganfuwyd wrth gloddio yn 1993 wrth droed y domen, gyda deunydd o’r drydedd a’r bedwaredd ganrif ar ddeg; "
              "atgyweiriadau yn 1289 a 1303; olion i’w gweld o hyd ar ddechrau’r unfed ganrif ar bymtheg; ôl sychder a dynnwyd o’r awyr ym mis Gorffennaf 2006."),
        url="https://coflein.gov.uk/en/site/309171", url_cy="https://coflein.gov.uk/cy/safle/309171"),
    "ct-coflein-aber-mound": dict(
        short=("Coflein", "Coflein"), t="Aber Castle Mound, Pen y Mwd (NPRN 95692)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("A steep-sided mound about 36 m across and 6.6 m high, with a level summit about 17 m by 14 m and traces of a ditch on the south side; the excavated hall lies at its foot to the south-east.",
              "Tomen serth tua 36 m ar draws a 6.6 m o uchder, â chopa gwastad tua 17 m wrth 14 m ac olion ffos ar yr ochr ddeheuol; mae’r neuadd a gloddiwyd wrth ei throed i’r de-ddwyrain."),
        url="https://coflein.gov.uk/en/site/95692", url_cy="https://coflein.gov.uk/cy/safle/95692"),
    "ct-coflein-aber": dict(
        short=("Coflein", "Coflein"), t="Aber, Abergwyngregyn (NPRN 33000)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("A settlement of importance before the conquest, guarding the crossing to Anglesey over the Lafan Sands, where the Roman road from Chester crossed the river; the seat of Llywelyn ap Gruffudd, where Gwenllian was born and Eleanor died in 1282; Dafydd ap Gruffudd was captured on the nearby Bera mountain in 1283.",
              "Anheddiad o bwys cyn y goresgyniad, yn gwarchod y groesfan i Fôn dros Draeth Lafan, lle croesai’r ffordd Rufeinig o Gaer yr afon; cartref Llywelyn ap Gruffudd, lle ganed Gwenllian a lle bu farw Elinor yn 1282; daliwyd Dafydd ap Gruffudd ar fynydd y Bera gerllaw yn 1283."),
        url="https://coflein.gov.uk/en/site/33000", url_cy="https://coflein.gov.uk/cy/safle/33000"),
    "ct-johnstone-aber": dict(
        short=("Johnstone, 1993 and 1997", "Johnstone, 1993 a 1997"), t="The royal courts of thirteenth-century Gwynedd",
        by=("Neil Johnstone, Archaeology in Wales 33 (1993), pp. 68–69, and ‘An investigation into the location of the royal courts of thirteenth-century Gwynedd’, in N. Edwards (ed.), Landscape and Settlement in Medieval Wales (Oxbow, 1997)",
            "Neil Johnstone, Archaeology in Wales 33 (1993), tt. 68–69, ac ‘An investigation into the location of the royal courts of thirteenth-century Gwynedd’, yn N. Edwards (gol.), Landscape and Settlement in Medieval Wales (Oxbow, 1997)"),
        note=("The report of the 1993 dig at Aber, which found the hall with its cross-wings, and the search for the courts of the princes across Gwynedd.",
              "Adroddiad cloddio 1993 yn Aber, a ganfu’r neuadd a’i hadenydd croes, a’r chwilio am lysoedd y tywysogion ar draws Gwynedd."),
        url=None, lang="en"),
    "ct-aber-2010": dict(
        short=("Medievalists.net, 2010", "Medievalists.net, 2010"), t="Finding traces of the Princes of Gwynedd",
        by=("Medievalists.net, October 2010, on the excavation led by John G. Roberts of the Snowdonia National Park with Gwynedd Archaeological Trust and the Aber heritage partnership, supported by Cadw",
            "Medievalists.net, Hydref 2010, am y cloddio dan arweiniad John G. Roberts o Barc Cenedlaethol Eryri gydag Ymddiriedolaeth Archaeolegol Gwynedd a phartneriaeth dreftadaeth Aber, gyda chefnogaeth Cadw"),
        note=("“We have opened a large portion of field near the motte and the foundations of a medieval hall”: pottery and a brooch date it to the 13th and 14th centuries, and the site proved more complex and extensive than first thought.",
              "Agorwyd rhan fawr o’r cae ger y domen a sylfeini neuadd ganoloesol: mae crochenwaith a thlws yn ei dyddio i’r drydedd a’r bedwaredd ganrif ar ddeg, a phrofodd y safle’n fwy cymhleth ac eang na’r disgwyl."),
        url="https://www.medievalists.net/2010/10/finding-traces-of-the-princes-of-gwynedd/", lang="en"),
    "ct-gatehouse-aber": dict(
        short=("Gatehouse", "Gatehouse"), t="Aber Castle, Pen-y-Mwd, and Ty’n-y-Mwd llys",
        by=("The Gatehouse record of castles in Wales", "Cofnod Gatehouse o gestyll Cymru"),
        note=("Brings together the records of the mound and the court: the mound never excavated, attributed by some to Hugh of Avranches and Robert of Rhuddlan in the late 11th century and by others to the princes; Leland in the 16th century saw part of the building still standing; the debate over Pen y Bryn.",
              "Yn dwyn ynghyd gofnodion y domen a’r llys: ni chloddiwyd y domen erioed, ac fe’i priodolir gan rai i Hugh o Avranches a Robert o Ruddlan ddiwedd yr unfed ganrif ar ddeg a chan eraill i’r tywysogion; gwelodd Leland yn yr unfed ganrif ar bymtheg ran o’r adeilad yn sefyll o hyd; y ddadl am Ben y Bryn."),
        url="https://gatehouse-gazetteer.info/Welshsites/86.html", lang="en"),
    "ct-gatehouse-penybryn": dict(
        short=("Gatehouse", "Gatehouse"), t="Pen-y-bryn, Aber (Twr Llewelyn, Garth Celyn)",
        by=("The Gatehouse record of castles in Wales, with the Cadw scheduling and listing records", "Cofnod Gatehouse o gestyll Cymru, gyda chofnodion rhestru Cadw"),
        note=("A scheduled monument and a listed building on the rising ground east of the Afon Aber: a house with a round tower of four storeys at its west end, its main range tree-ring dated to 1619–24; some sources hold the tower to be mostly medieval, and Paul Remfry proposes an early llys here.",
              "Heneb gofrestredig ac adeilad rhestredig ar y tir sy’n codi i’r dwyrain o afon Aber: tŷ â thŵr crwn pedwar llawr yn ei ben gorllewinol, a’i brif ran wedi’i dyddio drwy gylchoedd coed i 1619–24; mae rhai ffynonellau’n credu bod y tŵr yn ganoloesol gan mwyaf, ac mae Paul Remfry yn cynnig llys cynnar yma."),
        url="https://www.gatehouse-gazetteer.info/Welshsites/1148.html", lang="en"),
    "ct-wiki-garthcelyn": dict(
        short=("Wikipedia", "Wikipedia"), t="Garth Celyn",
        by=("Wikipedia", "Wikipedia"),
        note=("Pen y Bryn within the double bank and ditch of Garth Celyn, an enclosure 90–100 m across; the Garth Celyn Trust’s view that the royal court stood here; Llywelyn ap Gruffudd’s letters of November 1282 to the Archbishop of Canterbury, dated at “Garth Kelyn”; Leland’s palace by “the Moode”.",
              "Pen y Bryn o fewn clawdd dwbl a ffos Garth Celyn, lloc 90–100 m ar draws; barn Ymddiriedolaeth Garth Celyn mai yma y safai’r llys brenhinol; llythyrau Llywelyn ap Gruffudd at Archesgob Caergaint ym mis Tachwedd 1282, wedi’u dyddio yn “Garth Kelyn”; plas Leland ger “the Moode”."),
        url="https://en.wikipedia.org/wiki/Garth_Celyn", lang="en"),
    "ct-hurlock": dict(
        short=("Hurlock, 2011", "Hurlock, 2011"), t="Wales and the Crusades, c. 1095–1291",
        by=("Kathryn Hurlock, University of Wales Press, 2011, pp. 111–112 and 193–199", "Kathryn Hurlock, Gwasg Prifysgol Cymru, 2011, tt. 111–112 a 193–199"),
        note=("Archbishop Peckham’s terms of November 1282: an estate in England for Llywelyn if he gave up Wales, and the crusade for Dafydd; Llywelyn’s refusal to abandon the people his forefathers had protected since “the days of Kamber son of Brutus”.",
              "Telerau’r Archesgob Peckham ym mis Tachwedd 1282: ystad yn Lloegr i Lywelyn pe rhoddai Gymru i fyny, a’r groesgad i Ddafydd; gwrthodiad Llywelyn i gefnu ar y bobl a amddiffynnodd ei gyndadau ers “dyddiau Camber fab Brutus”."),
        url=None, lang="en"),
    "ct-peckham": dict(
        short=("Registrum Peckham", "Registrum Peckham"), t="Registrum Epistolarum Fratris Johannis Peckham, Archiepiscopi Cantuariensis",
        by=("edited by C. Trice Martin, volume 2 (Rolls Series, 1884)", "golygwyd gan C. Trice Martin, cyfrol 2 (Rolls Series, 1884)"),
        note=("The archbishop’s own letter book, which keeps the answers of Llywelyn, his council and the men of Snowdon in November 1282.",
              "Llyfr llythyrau’r archesgob ei hun, sy’n cadw atebion Llywelyn, ei gyngor a gwŷr Eryri ym mis Tachwedd 1282."),
        url=None, lang="la"),
    "ct-laws": dict(
        short=("The Law of Hywel Dda", "Cyfraith Hywel Dda"), t="The Law of Hywel Dda: Law Texts from Mediaeval Wales",
        by=("Dafydd Jenkins (translator and editor), Gomer, 1986: the Laws of the Court", "Dafydd Jenkins (cyfieithydd a golygydd), Gomer, 1986: Cyfraith y Llys"),
        note=("The twenty-four officers of the court and their places in the hall: the edling facing the king across the fire, the judge of the court by the pillar, the priest of the household and the pencerdd beside them, the penteulu and the household troop at the far end.",
              "Pedwar swyddog ar hugain y llys a’u lleoedd yn y neuadd: yr edling gyferbyn â’r brenin ar draws y tân, ynad llys wrth y golofn, offeiriad teulu a’r pencerdd yn eu hymyl, y penteulu a’r osgordd yn y pen draw."),
        url=None, lang="en"),
    "ct-wiki-dafydd": dict(
        short=("Wikipedia", "Wikipedia"), t="Dafydd ap Llywelyn",
        by=("Wikipedia", "Wikipedia"),
        note=("Son of Llywelyn the Great and Siwan; ruler of Gwynedd from 1240; styled himself Prince of Wales from 1244; died at Abergwyngregyn in February 1246 and was buried at Aberconwy.",
              "Mab Llywelyn Fawr a Siwan; rheolwr Gwynedd o 1240; galwai ei hun yn Dywysog Cymru o 1244; bu farw yn Abergwyngregyn ym mis Chwefror 1246 a’i gladdu yn Aberconwy."),
        url="https://en.wikipedia.org/wiki/Dafydd_ap_Llywelyn", url_cy="https://cy.wikipedia.org/wiki/Dafydd_ap_Llywelyn", lang="en"),
    "ct-wiki-dafyddg": dict(
        short=("Wikipedia", "Wikipedia"), t="Dafydd ap Gruffydd",
        by=("Wikipedia", "Wikipedia"),
        note=("Brother of Llywelyn ap Gruffudd; Prince of Wales after Llywelyn’s death in December 1282; captured in the mountains of Snowdonia in June 1283 and put to death at Shrewsbury that October.",
              "Brawd Llywelyn ap Gruffudd; Tywysog Cymru wedi marw Llywelyn ym mis Rhagfyr 1282; daliwyd ym mynyddoedd Eryri ym mis Mehefin 1283 a’i ladd yn Amwythig y mis Hydref hwnnw."),
        url="https://en.wikipedia.org/wiki/Dafydd_ap_Gruffydd", url_cy="https://cy.wikipedia.org/wiki/Dafydd_ap_Gruffudd", lang="en"),
    "ct-coflein-dolwyddelan": dict(
        short=("Coflein", "Coflein"), t="Dolwyddelan Castle (NPRN 95299)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("Begun by Llywelyn ab Iorwerth as a squat stone keep on a rocky outcrop above the Lledr, guarding the main routes through Snowdonia with Dolbadarn and Castell y Bere, and replacing Tomen Castell; "
              "repaired by Edward I after 1283; two rectangular towers joined by an irregular curtain wall, with ditches and banks on the north-east and south-west.",
              "Wedi’i ddechrau gan Lywelyn ab Iorwerth yn orthwr carreg sgwat ar frigiad creigiog uwchben afon Lledr, yn gwarchod prif ffyrdd Eryri gyda Dolbadarn a Chastell y Bere, ac yn cymryd lle Tomen Castell; "
              "atgyweiriwyd gan Edward I wedi 1283; dau dŵr petryal wedi’u cysylltu gan lenfur afreolaidd, gyda ffosydd a chloddiau ar y gogledd-ddwyrain a’r de-orllewin."),
        url="https://coflein.gov.uk/en/site/95299", url_cy="https://coflein.gov.uk/cy/safle/95299"),
    "ct-coflein-tomen": dict(
        short=("Coflein", "Coflein"), t="Tomen Castell, Dolwyddelan (NPRN 303046)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("A stone keep on a rocky outcrop above the floodplain and the mountain road from Conwy to Ardudwy, found by excavation in 1962–63 to be about 8.8 by 9.5 m with walls 2.3–2.95 m thick, with a ditch at the western foot of the rock; "
              "one of a small group of early stone castles of Gwynedd from the end of the 12th century; probably the birthplace of Llywelyn ab Iorwerth, around 1173.",
              "Gorthwr carreg ar frigiad creigiog uwchben gorlifdir yr afon a’r ffordd fynydd o Gonwy i Ardudwy, a ganfuwyd wrth gloddio yn 1962–63 yn tua 8.8 wrth 9.5 m â muriau 2.3–2.95 m o drwch, â ffos wrth droed orllewinol y graig; "
              "un o grŵp bach o gestyll carreg cynnar Gwynedd o ddiwedd y ddeuddegfed ganrif; man geni Llywelyn ab Iorwerth yn ôl pob tebyg, tua 1173."),
        url="https://coflein.gov.uk/en/site/303046", url_cy="https://coflein.gov.uk/cy/safle/303046"),
    "ct-gatehouse-dolwyddelan": dict(
        short=("Gatehouse", "Gatehouse"), t="Dolwyddelan Castle",
        by=("The Gatehouse record of castles in Wales, with the Cadw listing record (18253)", "Cofnod Gatehouse o gestyll Cymru, gyda chofnod rhestru Cadw (18253)"),
        note=("A rectangular keep of local grit and slate rubble on a gently battered base on the rock, with two large chambers, one to each floor, over a basement reached by a trapdoor; the upper part largely rebuilt; a much-ruined rectangular west tower.",
              "Gorthwr petryal o rwbel grut a llechi lleol ar sylfaen sy’n goleddu’n raddol ar y graig, â dwy siambr fawr, un ar bob llawr, uwchben islawr a gyrhaeddid drwy ddrws trap; y rhan uchaf wedi’i hailgodi gan mwyaf; tŵr gorllewinol petryal adfeiliedig."),
        url="https://www.gatehouse-gazetteer.info/Welshsites/103.html", lang="en"),
    "ct-castlewales-dolw": dict(
        short=("Castles of Wales", "Castles of Wales"), t="Dolwyddelan Castle",
        by=("Jeffrey L. Thomas, Castles of Wales (castlewales.com)", "Jeffrey L. Thomas, Castles of Wales (castlewales.com)"),
        note=("Two rectangular towers joined by an irregular curtain on the highest point of a narrow rocky ridge, cut off by rock-cut ditches; the first-floor door of the keep defended by a porch with a drawbridge at the head of the outer stairs; "
              "the main room with its large fireplace, its latrine and its steep roof; the west tower with sandstone dressings, its upper room with a large fireplace and its own latrines; no stone steps to the wall-walk.",
              "Dau dŵr petryal wedi’u cysylltu gan lenfur afreolaidd ar fan uchaf crib gul greigiog, wedi’u torri i ffwrdd gan ffosydd yn y graig; drws llawr cyntaf y gorthwr wedi’i amddiffyn gan borth a phont godi ar ben y grisiau allanol; "
              "yr ystafell fawr â’i lle tân mawr, ei geudy a’i tho serth; y tŵr gorllewinol â cherrig nadd o dywodfaen, ei ystafell uchaf â lle tân mawr a’i geudai ei hun; dim grisiau carreg i rodfa’r mur."),
        url="https://www.castlewales.com/dolw.html", lang="en"),
    "ct-wiki-dolwyddelan": dict(
        short=("Wikipedia", "Wikipedia"), t="Dolwyddelan Castle",
        by=("Wikipedia, drawing on R. Avent, Dolwyddelan Castle, Dolbadarn Castle, Castell y Bere (Cadw, 2004) and the Royal Commission’s Caernarvonshire Inventory (1956)", "Wikipedia, ar sail R. Avent, Dolwyddelan Castle, Dolbadarn Castle, Castell y Bere (Cadw, 2004) a Rhestr Sir Gaernarfon y Comisiwn Brenhinol (1956)"),
        note=("Built by Llywelyn ab Iorwerth on the summer pasture of Ffriddgelli, on the road from Nant Conwy to Meirionnydd; the keep first, then the curtain and the west tower; the gate in the north-east wall by a timber bridge over a rock-cut ditch; "
              "the oven in the southern corner; taken on 18 January 1283, the garrison given white cloth and stockings for the winter; repaired 1283–92; leased by Maredudd ab Ieuan in 1488; restored 1848–50 by Lord Willoughby de Eresby.",
              "Wedi’i godi gan Lywelyn ab Iorwerth ar hafod Ffriddgelli, ar y ffordd o Nant Conwy i Feirionnydd; y gorthwr yn gyntaf, yna’r llenfur a’r tŵr gorllewinol; y porth yn y mur gogledd-ddwyreiniol drwy bont bren dros ffos yn y graig; "
              "y popty yn y gornel ddeheuol; cipiwyd ar 18 Ionawr 1283, a rhoddwyd brethyn a hosanau gwyn i’r garsiwn ar gyfer y gaeaf; atgyweiriwyd 1283–92; prydleswyd gan Faredudd ab Ieuan yn 1488; adferwyd 1848–50 gan yr Arglwydd Willoughby de Eresby."),
        url="https://en.wikipedia.org/wiki/Dolwyddelan_Castle", url_cy="https://cy.wikipedia.org/wiki/Castell_Dolwyddelan", lang="en"),
    "ct-am-dinefwr": dict(
        short=("Cadw", "Cadw"), t="Old Dynefwr Castle (scheduled monument CM029)",
        by=("Cadw’s scheduling description, on Ancient Monuments UK", "Disgrifiad amserlennu Cadw, ar Ancient Monuments UK"),
        note=("On a rocky crag with commanding views over the wide Tywi valley; two enclosures defined on three open sides by a deep rock-cut ditch; the outer ward divided into upper and lower terraced areas, the lower closed by a bank and ditch and probably holding stables, a smithy and a bakehouse; "
              "a middle gate and a long, narrow entrance passage protected by a high wall to the inner gate; the great round keep on the east side, with a battered base, a heavy roll-moulded string course, its first-floor door and a trapdoor to a dark basement; timber buildings probably against the west curtain; the north tower probably after 1277; the Welsh town perhaps on the flat ground north of the castle.",
              "Ar graig â golygfeydd dros ddyffryn llydan Tywi; dau gaeadle wedi’u diffinio ar dair ochr agored gan ffos ddofn wedi’i thorri yn y graig; y ward allanol wedi’i rhannu’n deras uchaf a theras isaf, a’r isaf wedi’i chau gan glawdd a ffos ac yn dal stablau, gefail a becws yn ôl pob tebyg; "
              "porth canol a thramwyfa fynediad hir a chul wedi’i gwarchod gan fur uchel at y porth mewnol; y gorthwr crwn mawr ar yr ochr ddwyreiniol, â gwaelod goleddol, cwrs llinyn crwn trwm, ei ddrws ar y llawr cyntaf a drws trap i islawr tywyll; adeiladau pren yn erbyn y llenfur gorllewinol yn ôl pob tebyg; y tŵr gogleddol wedi 1277 yn ôl pob tebyg; y dref Gymreig efallai ar y tir gwastad i’r gogledd o’r castell."),
        url="https://ancientmonuments.uk/130831-old-dynefwr-castle-cyngor-bro-dyffryn-cennen", lang="en"),
    "ct-gatehouse-dinefwr": dict(
        short=("Gatehouse", "Gatehouse"), t="Dinefwr Castle",
        by=("The Gatehouse record of castles in Wales, with the Cadw listing record (11117)", "Cofnod Gatehouse o gestyll Cymru, gyda chofnod rhestru Cadw (11117)"),
        note=("Two enclosures separated by deep rock-hewn ditches across the summit of the ridge; the inner with a high curtain; the great round tower about 12 m across at the south-east angle; probably founded in the later 12th century by the Lord Rhys; the upper town first recorded in 1281 and the lower town, Newton, in 1297; the siege by Owain Glyndŵr’s forces in 1403.",
              "Dau gaeadle wedi’u gwahanu gan ffosydd dwfn wedi’u naddu yn y graig ar draws copa’r grib; llenfur uchel o gylch yr un mewnol; y tŵr crwn mawr tua 12 m ar draws yn y gornel dde-ddwyreiniol; wedi’i sefydlu gan yr Arglwydd Rhys yn niwedd y ddeuddegfed ganrif yn ôl pob tebyg; y dref uchaf wedi’i chofnodi gyntaf yn 1281 a’r dref isaf, y Drenewydd, yn 1297; gwarchae lluoedd Owain Glyndŵr yn 1403."),
        url="https://www.gatehouse-gazetteer.info/Welshsites/216.html", lang="en"),
    "ct-castlewales-dinefwr": dict(
        short=("Castles of Wales", "Castles of Wales"), t="Dinefwr Castle",
        by=("Jeffrey L. Thomas, Castles of Wales (castlewales.com), quoting S. E. Rees and C. Caple, Dinefwr Castle, Dryslwyn Castle (Cadw, 1999)", "Jeffrey L. Thomas, Castles of Wales (castlewales.com), gan ddyfynnu S. E. Rees a C. Caple, Dinefwr Castle, Dryslwyn Castle (Cadw, 1999)"),
        note=("A long ridge defended on three open sides by a rock-cut ditch; by the later 12th century two enclosures side by side along the crag; the great circular keep one of a group with Bronllys, Skenfrith, Tretower and Dryslwyn, conventionally of about the 1230s and perhaps the work of Rhys Gryg; walls and a tower strong enough to withstand siege engines in 1213; "
              "the Welsh gate perhaps linked with the keep; buildings within the defences of timber or stone, their form unknown; the hall a later addition; the keep’s top rebuilt as a summerhouse in the late 17th century.",
              "Crib hir wedi’i hamddiffyn ar dair ochr agored gan ffos yn y graig; erbyn diwedd y ddeuddegfed ganrif dau gaeadle ochr yn ochr ar hyd y graig; y gorthwr crwn mawr yn un o grŵp gyda Bronllys, Ynysgynwraidd, Tretŵr a Dryslwyn, o tua’r 1230au yn ôl y farn gyffredin ac efallai’n waith Rhys Gryg; muriau a thŵr yn ddigon cryf i wrthsefyll peiriannau gwarchae yn 1213; "
              "y porth Cymreig efallai’n gysylltiedig â’r gorthwr; adeiladau o fewn yr amddiffynfeydd o bren neu garreg, eu ffurf yn anhysbys; y neuadd yn ychwanegiad diweddarach; pen y gorthwr wedi’i ailgodi’n dŷ haf yn niwedd yr ail ganrif ar bymtheg."),
        url="https://www.castlewales.com/dinefwr.html", lang="en"),
    "ct-wiki-dinefwr": dict(
        short=("Wikipedia", "Wikipedia"), t="Dinefwr Castle",
        by=("Wikipedia, drawing on R. Gittins, Dinefwr Castle (Gomer, 1984), Cadw and Coflein", "Wikipedia, ar sail R. Gittins, Dinefwr Castle (Gomer, 1984), Cadw a Coflein"),
        note=("On a ridge on the north bank of the Tywi near Llandeilo, with a drop of about 100 feet to the river; Hywel Dda’s chief seat; thought to have been rebuilt by Rhys ap Gruffudd; the earliest parts of the present castle from the time of Rhys Gryg; held by Llywelyn the Great until 1240; burned in 1316; besieged without success by Owain Glyndŵr’s forces in 1403; rebuilt by Sir Rhys ap Thomas; Newton House built in 1660 and the keep made a summer house.",
              "Ar grib ar lan ogleddol Tywi ger Llandeilo, a chwymp o tua 100 troedfedd i’r afon; prif lys Hywel Dda; ailgodwyd gan Rys ap Gruffudd yn ôl y gred; rhannau cynharaf y castell presennol o oes Rhys Gryg; yn nwylo Llywelyn Fawr hyd 1240; llosgwyd yn 1316; gwarchaewyd yn aflwyddiannus gan luoedd Owain Glyndŵr yn 1403; ailgodwyd gan Syr Rhys ap Thomas; codwyd Tŷ Newton yn 1660 a gwnaed y gorthwr yn dŷ haf."),
        url="https://en.wikipedia.org/wiki/Dinefwr_Castle", url_cy="https://cy.wikipedia.org/wiki/Castell_Dinefwr", lang="en"),
    "ct-wiki-dinefwr-park": dict(
        short=("Wikipedia", "Wikipedia"), t="Dinefwr Park",
        by=("Wikipedia, drawing on the National Trust", "Wikipedia, ar sail yr Ymddiriedolaeth Genedlaethol"),
        note=("White Park cattle have been in the area for over a thousand years and appear in the Laws of Hywel Dda; two overlapping Roman forts found in the park by ground radar in 2003; a medieval town plot under Newton House, a mansion of 1660 rebuilt in the 1850s.",
              "Mae gwartheg gwynion y parc wedi bod yn yr ardal ers dros fil o flynyddoedd ac maent i’w gweld yng Nghyfreithiau Hywel Dda; dwy gaer Rufeinig sy’n gorgyffwrdd wedi’u canfod yn y parc â radar yn 2003; llain tref ganoloesol dan Dŷ Newton, plasty o 1660 a ailgodwyd yn y 1850au."),
        url="https://en.wikipedia.org/wiki/Dinefwr_Park", lang="en"),
    "ct-coflein-aberffraw": dict(
        short=("Coflein", "Coflein"), t="Aberffraw, excavated features, rejected Roman fort and suggested llys site (NPRN 401126)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
        note=("Excavations in 1973–74, 1979 and 1987–88 found part of a rectilinear enclosure with at least one rounded corner, its ditch recut at least once and traced for 70 m north-north-east to south-south-west; first thought a Roman fort, with a radiocarbon date of about AD 27–387 but almost no Roman finds; the probable site of the medieval llys, partly dismantled in 1317; the traditional site, about 650 m west-south-west, gave only remains of the 1700s; two possibly 13th-century sculptured heads from the village.",
              "Cafwyd mewn cloddiadau yn 1973–74, 1979 a 1987–88 ran o gaeadle petryal ag o leiaf un gornel gron, ei ffos wedi’i hailgloddio o leiaf unwaith a’i dilyn am 70 m o’r gogledd-gogledd-ddwyrain i’r de-de-orllewin; tybiwyd gyntaf mai caer Rufeinig ydoedd, â dyddiad radiocarbon o tua 27–387 OC ond bron dim darganfyddiadau Rhufeinig; safle tebygol y llys canoloesol, a ddatgymalwyd yn rhannol yn 1317; ni chafwyd ond olion o’r 1700au ar y safle traddodiadol, tua 650 m i’r gorllewin-de-orllewin; dau ben cerfiedig o’r drydedd ganrif ar ddeg efallai o’r pentref."),
        url="https://coflein.gov.uk/en/site/401126", url_cy="https://coflein.gov.uk/cy/safle/401126"),
    "ct-gatehouse-aberffraw": dict(
        short=("Gatehouse", "Gatehouse"), t="Aberffraw llys and motte",
        by=("The Gatehouse record of castles in Wales, after R. White (1979) and R. White and D. Longley (1995)", "Cofnod Gatehouse o gestyll Cymru, ar sail R. White (1979) ac R. White a D. Longley (1995)"),
        note=("The probable site of a medieval llys, partly dismantled in 1317; excavation in 1973–74 and 1979, with further work in 1987–88; part of a rectilinear enclosure with at least one rounded corner, its ditch recut and traced for 70 m; the curving corner may suggest a castle mound.",
              "Safle tebygol llys canoloesol, a ddatgymalwyd yn rhannol yn 1317; cloddio yn 1973–74 a 1979, a rhagor o waith yn 1987–88; rhan o gaeadle petryal ag o leiaf un gornel gron, ei ffos wedi’i hailgloddio a’i dilyn am 70 m; gall y gornel grom awgrymu tomen castell."),
        url="https://www.gatehouse-gazetteer.info/Welshsites/966.html", lang="en"),
    "ct-wiki-aberffraw": dict(
        short=("Wikipedia", "Wikipedia"), t="Aberffraw",
        by=("Wikipedia, drawing on Coflein, the Royal Commission’s Anglesey Inventory (1937) and M. Redknap, ‘The Vikings in Wales’ (2008)", "Wikipedia, ar sail Coflein, Rhestr Môn y Comisiwn Brenhinol (1937) ac M. Redknap, ‘The Vikings in Wales’ (2008)"),
        note=("The village on the west bank of the Afon Ffraw, at its mouth; the principal seat of the early kings of Gwynedd; a Viking raid in 968; the court dismantled in 1317 to provide building materials for Caernarfon Castle; the dunes of 883 acres, one of the largest dune habitats in Britain.",
              "Y pentref ar lan orllewinol afon Ffraw, wrth ei haber; prif lys brenhinoedd cynnar Gwynedd; cyrch gan y Llychlynwyr yn 968; datgymalwyd y llys yn 1317 i roi defnyddiau adeiladu i Gastell Caernarfon; y twyni o 883 erw, un o’r cynefinoedd twyni mwyaf ym Mhrydain."),
        url="https://en.wikipedia.org/wiki/Aberffraw", url_cy="https://cy.wikipedia.org/wiki/Aberffraw", lang="en"),
    "ct-wiki-beuno-aberffraw": dict(
        short=("Wikipedia", "Wikipedia"), t="St Beuno’s Church, Aberffraw",
        by=("Wikipedia, drawing on Cadw’s listing (5270) and the guides to the churches of Anglesey", "Wikipedia, ar sail rhestriad Cadw (5270) a’r tywyslyfrau i eglwysi Môn"),
        note=("A church founded on the site in the 7th century; the south wall of the nave and part of the west wall of the 1100s; a 12th-century arch in the west wall, found blocked in 1840, with chevrons and the heads of 25 rams and bulls; the north aisle added in the 1500s; a 13th-century font.",
              "Eglwys a sefydlwyd ar y safle yn y seithfed ganrif; mur deheuol corff yr eglwys a rhan o’r mur gorllewinol o’r 1100au; bwa o’r ddeuddegfed ganrif yn y mur gorllewinol, a ganfuwyd wedi’i gau yn 1840, â siefronau a phennau 25 o hyrddod a theirw; yr ystlys ogleddol wedi’i hychwanegu yn y 1500au; bedyddfaen o’r drydedd ganrif ar ddeg."),
        url="https://en.wikipedia.org/wiki/St_Beuno%27s_Church,_Aberffraw", lang="en"),
    "ct-mabinogi-branwen": dict(
        short=("The Mabinogi", "Y Mabinogi"), t="Branwen daughter of Llŷr, the Second Branch of the Mabinogi",
        by=("The Mabinogion, translated by Sioned Davies (Oxford, 2007)", "Pedair Cainc y Mabinogi; cyfieithiad Saesneg Sioned Davies (Rhydychen, 2007)"),
        note=("Bendigeidfran gives his sister Branwen to Matholwch, king of Ireland, and the marriage feast is held at Aberffraw, in tents, for no house could ever hold Bendigeidfran; there Efnysien maims the Irish horses.",
              "Mae Bendigeidfran yn rhoi ei chwaer Branwen i Fatholwch, brenin Iwerddon, a chynhelir y wledd briodas yn Aberffraw, mewn pebyll, gan na allai’r un tŷ fyth ddal Bendigeidfran; yno mae Efnysien yn anffurfio meirch y Gwyddyl."),
        url="https://en.wikipedia.org/wiki/Branwen,_Daughter_of_Ll%C5%B7r", lang="en"),
    "ct-coflein-glyn-mount": dict(
        short=("Coflein", "Coflein"), t="Owain Glyndŵr’s Mount (NPRN 300518)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein, after the History of Merioneth II (2001)", "Comisiwn Brenhinol Henebion Cymru, Coflein, ar sail History of Merioneth II (2001)"),
        note=("A ditched mound on a hillock above the river cliff of the Dee, traditionally Owain Glyndŵr’s ancestral castle; 36 m across and 6.5 m high, with a level top 12 m across; no trace of a bailey or other outworks; the moat and Owain Glyndŵr’s house about 180 m to the east.",
              "Tomen â ffos ar fryncyn uwchben clogwyn afon Dyfrdwy, castell hynafiaid Owain Glyndŵr yn ôl traddodiad; 36 m ar draws a 6.5 m o uchder, â chopa gwastad 12 m ar draws; dim olion beili na gwaith amddiffynnol arall; y ffos a thŷ Owain Glyndŵr tua 180 m i’r dwyrain."),
        url="https://coflein.gov.uk/en/site/300518", url_cy="https://coflein.gov.uk/cy/safle/300518"),
    "ct-coflein-glyn-moat": dict(
        short=("Coflein", "Coflein"), t="Owain Glyndŵr’s House, Glyndyfrdwy (NPRN 306829)",
        by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein (description by John Wiles, 2007)", "Comisiwn Brenhinol Henebion Cymru, Coflein (disgrifiad gan John Wiles, 2007)"),
        note=("A moat round a roughly triangular platform, about 40 m north–south by 14–40 m east–west, traditionally the site of one of Owain Glyndŵr’s houses, destroyed in 1403; in a fold of ground on a terrace south of the Dee; the moat generally 10–15 m wide, up to 22.5 m on the north-east, where it still holds water; on the south the scarp of an east–west terrace.",
              "Ffos o gwmpas llwyfan tua thrionglog, tua 40 m o’r gogledd i’r de a 14–40 m o’r dwyrain i’r gorllewin, safle un o dai Owain Glyndŵr yn ôl traddodiad, a ddinistriwyd yn 1403; mewn pant ar deras i’r de o afon Dyfrdwy; y ffos fel arfer 10–15 m o led, hyd at 22.5 m ar y gogledd-ddwyrain, lle mae’n dal dŵr o hyd; ar y de llethr teras sy’n rhedeg o’r dwyrain i’r gorllewin."),
        url="https://coflein.gov.uk/en/site/306829", url_cy="https://coflein.gov.uk/cy/safle/306829"),
    "ct-am-glyn": dict(
        short=("Cadw", "Cadw"), t="Owain Glyndŵr’s Mount and moated site, Corwen (scheduled monument)",
        by=("Cadw’s scheduling description, on Ancient Monuments UK", "Disgrifiad amserlennu Cadw, ar Ancient Monuments UK"),
        note=("The motte on a low glacial hillock on the southern flank of the Dee valley, some 6.5 m high, its oval top about 12 m across, with no trace of a bailey; in a hollow about 180 m to the east, a wet, flat-bottomed ditch round a level platform about 40 m square, the site of a medieval manor house, assumed to be Owain Glyndŵr’s timber mansion destroyed by English forces in 1403; a feeder leat to the north-east.",
              "Y domen ar fryncyn rhewlifol isel ar ochr ddeheuol dyffryn Dyfrdwy, tua 6.5 m o uchder, ei chopa hirgrwn tua 12 m ar draws, heb olion beili; mewn pant tua 180 m i’r dwyrain, ffos wlyb â gwaelod gwastad o gwmpas llwyfan gwastad tua 40 m wrth 40 m, safle maenordy canoloesol, plasty pren Owain Glyndŵr yn ôl y dybiaeth, a ddinistriwyd gan luoedd Lloegr yn 1403; ffrwd fwydo i’r gogledd-ddwyrain."),
        url="https://ancientmonuments.uk/130843-owain-glyndwrs-mount-corwen", lang="en"),
    "ct-gatehouse-glyn": dict(
        short=("Gatehouse", "Gatehouse"), t="Owain Glyndŵr’s House (Glyndyfrdwy)",
        by=("The Gatehouse record of castles in Wales, with J. Wiles, ‘Glyndŵr’s peacocks’, Landscapes 17.1 (2016), pp. 23–44", "Cofnod Gatehouse o gestyll Cymru, gyda J. Wiles, ‘Glyndŵr’s peacocks’, Landscapes 17.1 (2016), tt. 23–44"),
        note=("A probable fortified manor house: a moat round a roughly triangular platform, traditionally one of Owain Glyndŵr’s houses, destroyed in 1403; the castle mound about 180 m to the west may go with it; the house may have stood nearer the mound, and the moat may have held a garden or pleasance.",
              "Maenordy caerog tebygol: ffos o gwmpas llwyfan tua thrionglog, un o dai Owain Glyndŵr yn ôl traddodiad, a ddinistriwyd yn 1403; gall y domen tua 180 m i’r gorllewin berthyn iddo; gall fod y tŷ wedi sefyll yn nes at y domen, a’r ffos wedi cau gardd neu lain bleser."),
        url="https://www.gatehouse-gazetteer.info/Welshsites/522.html", lang="en"),
    "ct-castlewales-glyn": dict(
        short=("Castles of Wales", "Castles of Wales"), t="Glyndyfrdwy Castle (Owain Glyndŵr’s Mount)",
        by=("Jeffrey L. Thomas, Castles of Wales (castlewales.com), quoting Cadw’s plaque at the site and Helen Burnham", "Jeffrey L. Thomas, Castles of Wales (castlewales.com), gan ddyfynnu plac Cadw ar y safle a Helen Burnham"),
        note=("The mount 6.5 m high, 36 m across at the base and 12 m across the top, with a ditch 1 m deep on its west and south-west sides, towards the road; a 12th-century motte built to command the route along the Dee valley; Cadw’s plaque: Owain proclaimed himself Prince of Wales at his manor of Glyndyfrdwy on 16 September 1400, and the manor was probably the square moated site across the field, defended by a water-filled moat, a palisade and a gate.",
              "Y domen 6.5 m o uchder, 36 m ar draws wrth ei gwaelod a 12 m ar draws ei chopa, â ffos 1 m o ddyfnder ar ei hochrau gorllewinol a de-orllewinol, tua’r ffordd; tomen o’r ddeuddegfed ganrif a godwyd i reoli’r ffordd ar hyd dyffryn Dyfrdwy; plac Cadw: cyhoeddodd Owain ei hun yn Dywysog Cymru yn ei faenor yng Nglyndyfrdwy ar 16 Medi 1400, ac roedd y faenor yn ôl pob tebyg ar y safle sgwâr ffosog ar draws y cae, wedi’i amddiffyn gan ffos o ddŵr, palis a phorth."),
        url="https://www.castlewales.com/gldwr_mt.html", lang="en"),
    "ct-wiki-glyndyfrdwy": dict(
        short=("Wikipedia", "Wikipedia"), t="Glyndyfrdwy",
        by=("Wikipedia, drawing on Cadw and Coflein", "Wikipedia, ar sail Cadw a Coflein"),
        note=("The village on the A5 between Corwen and Llangollen in the Dee valley; a motte of the 12th century, built to command the route through the valley, known as Owain Glyndŵr’s Mount; his manor hall likely a square moated building with a moat, palisade and gate; Owain proclaimed Prince of Wales at his manor of Glyndyfrdwy, beginning the rising; the site devastated in 1403 by the forces of Henry of Monmouth.",
              "Y pentref ar yr A5 rhwng Corwen a Llangollen yn nyffryn Dyfrdwy; tomen o’r ddeuddegfed ganrif, a godwyd i reoli’r ffordd drwy’r dyffryn, a elwir yn Fwnt Owain Glyndŵr; ei neuadd faenor yn debygol yn adeilad sgwâr ffosog â ffos, palis a phorth; cyhoeddi Owain yn Dywysog Cymru yn ei faenor yng Nglyndyfrdwy, dechrau’r gwrthryfel; difrodi’r safle yn 1403 gan luoedd Harri o Fynwy."),
        url="https://en.wikipedia.org/wiki/Glyndyfrdwy", url_cy="https://cy.wikipedia.org/wiki/Glyndyfrdwy", lang="en"),
    "ct-wiki-owain": dict(
        short=("Wikipedia", "Wikipedia"), t="Owain Glyndŵr",
        by=("Wikipedia, drawing on R. R. Davies, The Revolt of Owain Glyn Dŵr (Oxford, 1995), and the Dictionary of Welsh Biography", "Wikipedia, ar sail R. R. Davies, The Revolt of Owain Glyn Dŵr (Rhydychen, 1995), a’r Bywgraffiadur Cymreig"),
        note=("His name from Glyndyfrdwy; his father Gruffudd Fychan died shortly before 1370, leaving Owain his estates in Cynllaith and Glyndyfrdwy; descended through his father from Madog ap Maredudd, the last ruler of a united Powys; Prince Henry burned his houses at Sycharth and Glyndyfrdwy in 1403.",
              "Ei enw o Lyndyfrdwy; bu farw ei dad Gruffudd Fychan ychydig cyn 1370, gan adael i Owain ei diroedd yng Nghynllaith a Glyndyfrdwy; disgynnai drwy ei dad o Fadog ap Maredudd, rheolwr olaf Powys unedig; llosgodd y Tywysog Harri ei dai yn Sycharth a Glyndyfrdwy yn 1403."),
        url="https://en.wikipedia.org/wiki/Owain_Glynd%C5%B5r", url_cy="https://cy.wikipedia.org/wiki/Owain_Glynd%C5%B5r", lang="en"),
    "ct-wiki-rising": dict(
        short=("Wikipedia", "Wikipedia"), t="The Glyndŵr Rising",
        by=("Wikipedia, drawing on R. R. Davies, The Revolt of Owain Glyn Dŵr (Oxford, 1995)", "Wikipedia, ar sail R. R. Davies, The Revolt of Owain Glyn Dŵr (Rhydychen, 1995)"),
        note=("On 16 September 1400 Owain was proclaimed Prince of Wales by a small band of followers, among them his eldest son, his brothers-in-law and the Dean of St Asaph; on 18 September the town of Ruthin and Lord Grey’s castle there were attacked; in 1403 Henry of Monmouth burned Owain’s homes at Glyndyfrdwy and Sycharth.",
              "Ar 16 Medi 1400 cyhoeddwyd Owain yn Dywysog Cymru gan griw bach o ddilynwyr, yn eu plith ei fab hynaf, ei frodyr yng nghyfraith a Deon Llanelwy; ar 18 Medi ymosodwyd ar dref Rhuthun a chastell yr Arglwydd Grey yno; yn 1403 llosgodd Harri o Fynwy gartrefi Owain yng Nglyndyfrdwy a Sycharth."),
        url="https://en.wikipedia.org/wiki/Welsh_Revolt", lang="en"),
    "ct-nation-llys": dict(
        short=("Nation.Cymru", "Nation.Cymru"), t="Llys Glyndŵr: the men and women who made the rebellion possible",
        by=("Nation.Cymru", "Nation.Cymru"),
        note=("Fifteen leading men met at Owain’s home at Glyndyfrdwy on 16 September 1400 and together decided to begin the rising; among them Hywel Cyffin, Dean of St Asaph, and Gruffudd and Philip Hanmer, sons of a former senior judge.",
              "Daeth pymtheg o wŷr blaenllaw ynghyd yng nghartref Owain yng Nglyndyfrdwy ar 16 Medi 1400 a phenderfynu gyda’i gilydd ddechrau’r gwrthryfel; yn eu plith Hywel Cyffin, Deon Llanelwy, a Gruffudd a Philip Hanmer, meibion hen farnwr uchel."),
        url="https://nation.cymru/feature/llys-glyndwr-the-men-and-women-who-made-the-rebellion-possible", lang="en"),
}

# ---------- the courts ----------
COURTS = [
    dict(
        id="sycharth", era="medieval", lat=52.8245, lon=-3.1808, year="c. 1390",
        name=("Sycharth", "Sycharth"),
        title=("Sycharth: the court of Owain Glyndŵr, a walk-through tour", "Sycharth: llys Owain Glyndŵr, taith gerdded"),
        eyebrow=("Walk through it in 3D", "Cerddwch drwyddo mewn 3D"),
        sub=("Cross the moat, climb the green hill and step inside the timber court that Iolo Goch sang about, as it stood around 1390, before the rising.",
             "Croeswch y ffos, dringwch y bryn gwyrdd a chamwch i mewn i’r llys pren y canodd Iolo Goch iddo, fel y safai tua 1390, cyn y gwrthryfel."),
        crumbs=("era-medieval.html", "The age of the princes", "Oes y tywysogion"),
        seo=("Sycharth: a Walk-Through Tour of Owain Glyndŵr’s Court in 3D · History of Wales",
             "Walk through Sycharth, the moated timber court of Owain Glyndŵr, Prince of Wales, in 3D: the bridge, the bailey, the house on the motte, the fishpond and the deer park, with Iolo Goch’s poem and what the excavators found."),
        card=("Sycharth: a Walk-Through Tour", "Sycharth: Taith Gerdded",
              "Cross the moat into Owain Glyndŵr’s timber court on its green hill, as Iolo Goch sang it.",
              "Croeswch y ffos i lys pren Owain Glyndŵr ar ei fryn gwyrdd, fel y canodd Iolo Goch iddo."),
        more=[("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"), ("person-iolo-goch.html", "Iolo Goch", "Iolo Goch"),
              ("place-sycharth.html", "Visit Sycharth", "Ymweld â Sycharth"), ("ride-glyndwr.html", "Ride with Glyndŵr, 1400", "Marchogaeth gyda Glyndŵr, 1400")],
        stops=[
            dict(id="bridge", t=("The bridge over the moat", "Y bont dros y ffos"), src=["ct-williams-pba", "ct-museum-timber"],
                 p=(["You are in the valley of the Cynllaith, in the lordship of Cynllaith in Powys, around 1390. Ahead is Sycharth, the chief house of Owain Glyndŵr, lord of Glyndyfrdwy and Cynllaith, heir of the princes of Powys.",
                     "The poet Iolo Goch came here as a guest and made a poem of what he saw. It begins with the water. A moat rings the court, a bridge crosses it, and the gate is wide enough, he says, for a hundred loads to pass.[[cite:ct-williams-pba]]",
                     "When the moat was drained in the 1890s a great oak beam was found in it, with a mortice cut for a joint. It may be from this bridge.[[cite:ct-museum-timber]]"],
                    ["Rydych yn nyffryn Cynllaith, yn arglwyddiaeth Cynllaith ym Mhowys, tua 1390. O’ch blaen mae Sycharth, prif dŷ Owain Glyndŵr, arglwydd Glyndyfrdwy a Chynllaith, etifedd tywysogion Powys.",
                     "Daeth y bardd Iolo Goch yma’n westai a chanu cerdd i’r hyn a welodd. Mae’n dechrau â’r dŵr. Mae ffos o amgylch y llys, mae pont drosti, ac mae’r porth yn ddigon llydan, meddai, i gant o lwythi fynd drwyddo.[[cite:ct-williams-pba]]",
                     "Pan sychwyd y ffos yn yr 1890au cafwyd ynddi drawst derw mawr, â mortais wedi’i thorri ar gyfer uniad. Efallai ei fod o’r bont hon.[[cite:ct-museum-timber]]"])),
            dict(id="bailey", t=("The bailey", "Y beili"), src=["ct-coflein-sycharth", "ct-williams-pba"],
                 p=(["Inside the gate is the bailey, a crescent of level ground 64 metres across, wrapped around the foot of the mound.[[cite:ct-coflein-sycharth]] Here stood the kitchen and bakehouse, the stables, and lodgings for the household and guests.",
                     "Iolo reached for the finest buildings he knew to praise them: the bell tower of St Patrick’s in Dublin, “fruit of French workmanship”, and the cloister of Westminster, “a gentle enclosure”. "
                     "He sings of nine halls alike, and a wardrobe by each one: nine was the poets’ number for plenty.[[cite:ct-williams-pba]]"],
                    ["Y tu mewn i’r porth mae’r beili, cilgant o dir gwastad 64 metr ar draws, wedi’i lapio am droed y domen.[[cite:ct-coflein-sycharth]] Yma safai’r gegin a’r popty, y stablau, a llety i’r teulu a’r gwesteion.",
                     "Estynnodd Iolo am yr adeiladau gorau a wyddai i’w canmol: clochdy Padrig yn Nulyn, “Ffrengig ffrwyth”, a chlostr Westminster, “clostir esmwyth”. "
                     "Mae’n canu am naw neuadd gyfartal, a chwpwrdd dillad wrth bob un: naw oedd rhif y beirdd am ddigonedd.[[cite:ct-williams-pba]]"])),
            dict(id="motte", t=("The court on the green hill", "Y llys ar y bryn gwyrdd"), src=["ct-coflein-sycharth", "ct-hague-1966", "ct-williams-pba"],
                 p=(["Above the bailey rises the motte, an earthen mound about 50 metres across and more than 10 metres high, with its own ditch. On its flat top, 26 metres across, stands Owain’s house.[[cite:ct-coflein-sycharth]]",
                     "The excavators found the remains of two timber buildings up here, one about 13 metres (43 feet) long.[[cite:ct-coflein-sycharth,ct-hague-1966]] "
                     "Iolo called it “tecaf llys bren o’r deyrnas”, the fairest timber court in the kingdom.[[cite:ct-williams-pba]]"],
                    ["Uwchben y beili mae’r domen, twmpath pridd tua 50 metr ar draws a mwy na 10 metr o uchder, â’i ffos ei hun. Ar ei phen gwastad, 26 metr ar draws, saif tŷ Owain.[[cite:ct-coflein-sycharth]]",
                     "Canfu’r cloddwyr olion dau adeilad pren yma, un tua 13 metr (43 troedfedd) o hyd.[[cite:ct-coflein-sycharth,ct-hague-1966]] "
                     "Galwodd Iolo ef yn “decaf llys bren o’r deyrnas”.[[cite:ct-williams-pba]]"])),
            dict(id="frame", t=("Coupled work", "Gwaith cwplws"), src=["ct-williams-pba", "ct-williams-bar", "ct-gatehouse-sycharth"],
                 p=(["Look at the timber. Iolo did: “Cyplau sydd, gwaith cwplws ŷnt, / Cwpledig pob cwpl ydynt”, there are couples, they are coupled work, each couple joined to the next.[[cite:ct-williams-pba]] "
                     "The frame is of posts and trusses, every joint pegged: the carpenter’s masterpiece, and Owain’s pride.[[cite:ct-gatehouse-sycharth]]",
                     "The house most likely had an H-shaped plan: a hall in the middle with a wing at each end.[[cite:ct-williams-bar]] To Iolo it was shaped like a church, “croes eglwys”, with its arms.[[cite:ct-williams-pba]]"],
                    ["Edrychwch ar y pren. Dyna a wnaeth Iolo: “Cyplau sydd, gwaith cwplws ŷnt, / Cwpledig pob cwpl ydynt”.[[cite:ct-williams-pba]] "
                     "Mae’r ffrâm o byst a thrawstiau, a phob uniad wedi’i begio: campwaith y saer, a balchder Owain.[[cite:ct-gatehouse-sycharth]]",
                     "Mae’n fwyaf tebyg fod gan y tŷ gynllun siâp H: neuadd yn y canol ag adain ym mhob pen.[[cite:ct-williams-bar]] I Iolo roedd ar ffurf eglwys, “croes eglwys”, â’i breichiau.[[cite:ct-williams-pba]]"])),
            dict(id="hall", t=("The hall, the chimney and the glass", "Y neuadd, y simnai a’r gwydr"), src=["ct-williams-pba", "ct-williams-bar", "ct-hague-1966"],
                 p=(["Step inside. Most halls of the time had a fire in the middle of the floor, with the smoke left to find its own way out. Owain’s house has a chimney, a mark of a great house.[[cite:ct-williams-pba]]",
                     "The windows are glazed, “capelau â gwydrau gwiw”, chapels with fine glass, Iolo says: glass was common in churches but a rare luxury in a home.[[cite:ct-williams-pba]] "
                     "Every roof, he says, was tiled. The diggers found blue roofing slates, and Iolo’s “tiles” were most likely slate.[[cite:ct-williams-bar,ct-hague-1966]]"],
                    ["Camwch i mewn. Roedd tân yng nghanol y llawr yn y rhan fwyaf o neuaddau’r cyfnod, a’r mwg yn cael canfod ei ffordd ei hun allan. Mae simnai yn nhŷ Owain, arwydd o dŷ mawr.[[cite:ct-williams-pba]]",
                     "Mae gwydr yn y ffenestri, “capelau â gwydrau gwiw”, medd Iolo: roedd gwydr yn gyffredin mewn eglwysi ond yn foethusrwydd prin mewn cartref.[[cite:ct-williams-pba]] "
                     "Roedd teils ar bob to, meddai. Canfu’r cloddwyr lechi to gleision, ac mae’n fwyaf tebyg mai llechi oedd “teils” Iolo.[[cite:ct-williams-bar,ct-hague-1966]]"])),
            dict(id="lofts", t=("Lofts for the poets", "Llofftydd y beirdd"), src=["ct-williams-pba"],
                 p=(["“Llys barwn, lle syberwyd, / Lle daw beirdd aml, lle da byd”: a lord’s court, a place of courtesy, where many poets come, a place of the good life.[[cite:ct-williams-pba]]",
                     "High on the timber pillars were lofts, where guests slept. Iolo says there were four, and that they had become eight, so many poets came: there was a bed for every one.[[cite:ct-williams-pba]]"],
                    ["“Llys barwn, lle syberwyd, / Lle daw beirdd aml, lle da byd.”[[cite:ct-williams-pba]]",
                     "Yn uchel ar y pileri pren roedd llofftydd, lle cysgai’r gwesteion. Mae Iolo’n dweud bod pedair, ac iddynt ddod yn wyth, cymaint o feirdd a ddeuai: roedd gwely i bob un.[[cite:ct-williams-pba]]"])),
            dict(id="table", t=("No hunger, no thirst", "Dim newyn, dim syched"), src=["ct-williams-pba"],
                 p=(["At Owain’s table there was wine and mead, ale, white bread and meat, and the kitchen was never idle. Iolo says you would rarely see a latch or a lock at Sycharth, and no one there ever knew hunger or thirst.[[cite:ct-williams-pba]]",
                     "Here lived Margaret, Owain’s wife, daughter of Sir David Hanmer. Iolo sang of her: “A gwraig orau o’r gwragedd, / Gwyn fy myd o’i gwin a’i medd!”, the best of women, and blessed am I by her wine and mead. "
                     "Their children were “nythaid teg o benaethau”, a fair nest of lords.[[cite:ct-williams-pba]]"],
                    ["Wrth fwrdd Owain roedd gwin a medd, cwrw, bara gwyn a chig, ac nid oedd y gegin byth yn segur. Dywed Iolo mai anaml y gwelech glicied neu glo yn Sycharth, ac na wyddai neb yno erioed beth oedd newyn na syched.[[cite:ct-williams-pba]]",
                     "Yma y bu Marged yn byw, gwraig Owain, merch Syr Dafydd Hanmer. Canodd Iolo amdani: “A gwraig orau o’r gwragedd, / Gwyn fy myd o’i gwin a’i medd!” "
                     "Roedd eu plant yn “nythaid teg o benaethau”.[[cite:ct-williams-pba]]"])),
            dict(id="estate", t=("Fishpond, mill and dovecot", "Pysgodlyn, melin a cholomendy"), src=["ct-coflein-sycharth", "ct-williams-pba"],
                 p=(["From the top of the motte you see the whole estate, as Iolo walked it in his poem. Below is the fishpond, deep and full of fish; its banks can still be seen today.[[cite:ct-williams-pba]] "
                     "On the river stood the mill, and there was a stone dovecot, an orchard and a vineyard, with peacocks in the yard.[[cite:ct-williams-pba,ct-coflein-sycharth]]",
                     "A woollen mill later stood by the Cynllaith just west of here, probably on the site of Sycharth’s own corn mill.[[cite:ct-coflein-sycharth]]"],
                    ["O ben y domen gwelwch yr ystad gyfan, fel y cerddodd Iolo hi yn ei gerdd. Islaw mae’r pysgodlyn, yn ddwfn ac yn llawn pysgod; gellir gweld ei gloddiau heddiw.[[cite:ct-williams-pba]] "
                     "Ar yr afon safai’r felin, ac roedd colomendy carreg, perllan a gwinllan, a pheunod ar y buarth.[[cite:ct-williams-pba,ct-coflein-sycharth]]",
                     "Yn ddiweddarach safai melin wlân ar lan y Cynllaith ychydig i’r gorllewin, yn ôl pob tebyg ar safle melin ŷd Sycharth ei hun.[[cite:ct-coflein-sycharth]]"])),
            dict(id="park", t=("The deer park", "Y parc ceirw"), src=["ct-coflein-sycharth"],
                 p=(["Look east, up the wooded hill. That is the deer park, with a lodge in it, and below it a rabbit warren.[[cite:ct-coflein-sycharth]]",
                     "The woods on that hill are still called Parc Sycharth."],
                    ["Edrychwch tua’r dwyrain, i fyny’r bryn coediog. Dyna’r parc ceirw, â chaban hela ynddo, ac islaw iddo gwningar.[[cite:ct-coflein-sycharth]]",
                     "Parc Sycharth yw enw’r coed ar y bryn hwnnw o hyd."])),
            dict(id="prince", t=("Owain, Prince of Wales", "Owain, Tywysog Cymru"), src=["ct-williams-pba"],
                 p=(["Owain ap Gruffudd Fychan was descended from the princes of Powys through his father and from the line of the Lord Rhys of Deheubarth through his mother, Elen. Iolo calls him “gorau Cymro”, the best of Welshmen.[[cite:ct-williams-pba]]",
                     "On 16 September 1400 his followers proclaimed him Prince of Wales at Glyndyfrdwy, his other house, across the Berwyn. Within four years he held most of Wales, called a Senedd at Machynlleth and wrote to the King of France as an equal."],
                    ["Roedd Owain ap Gruffudd Fychan yn disgyn o dywysogion Powys drwy ei dad, ac o linach yr Arglwydd Rhys o Ddeheubarth drwy ei fam, Elen. Mae Iolo’n ei alw’n “orau Cymro”.[[cite:ct-williams-pba]]",
                     "Ar 16 Medi 1400 cyhoeddodd ei ddilynwyr ef yn Dywysog Cymru yng Nglyndyfrdwy, ei dŷ arall, dros y Berwyn. O fewn pedair blynedd daliai’r rhan fwyaf o Gymru, galwodd Senedd ym Machynlleth ac ysgrifennodd at Frenin Ffrainc fel cydradd."])),
            dict(id="fire", t=("May 1403", "Mai 1403"), src=["g19-bradley-1403", "ct-williams-pba"],
                 p=(["In May 1403 Henry, the English king’s eldest son, marched up the valley with an army to take Owain. He found Sycharth empty. He burned the whole place, and the houses of Owain’s tenants around it, and went on to burn a fine lodge in Owain’s park at Glyndyfrdwy too, as he wrote to his father.[[cite:g19-bradley-1403,ct-williams-pba]]",
                     "Owain was not there to be taken. He fought on for years, and was never captured and never betrayed. Sycharth was never rebuilt, but the court lives on in Iolo’s poem."],
                    ["Ym Mai 1403 gorymdeithiodd Harri, mab hynaf brenin Lloegr, i fyny’r dyffryn â byddin i ddal Owain. Cafodd Sycharth yn wag. Llosgodd y lle i gyd, a thai deiliaid Owain o’i amgylch, ac aeth ymlaen i losgi caban hela braf ym mharc Owain yng Nglyndyfrdwy hefyd, fel yr ysgrifennodd at ei dad.[[cite:g19-bradley-1403,ct-williams-pba]]",
                     "Nid oedd Owain yno i’w ddal. Ymladdodd ymlaen am flynyddoedd, ac ni chafodd ei ddal na’i fradychu erioed. Ni chodwyd Sycharth eto, ond mae’r llys yn byw yng ngherdd Iolo."])),
            dict(id="spade", t=("What the spade found", "Yr hyn a ganfu’r rhaw"), src=["ct-hague-1966", "ct-coflein-sycharth", "ct-gatehouse-sycharth", "ct-hague-drawing"],
                 p=(["In 1962 and 1963 the archaeologists Douglas Hague and C. Warhurst dug part of the top of the motte. They found the remains of two timber buildings, burnt oak from the fire, and blue roofing slates.[[cite:ct-hague-1966,ct-williams-pba]] "
                     "Surveys with instruments since then have found traces of buildings in the bailey and a second enclosure to the north.[[cite:ct-gatehouse-sycharth]]",
                     "Cadw looks after the mound today. Stand on it and you are standing where Owain’s house stood, with the fishpond banks below and Parc Sycharth on the hill."],
                    ["Yn 1962 a 1963 cloddiodd yr archaeolegwyr Douglas Hague a C. Warhurst ran o ben y domen. Canfuwyd olion dau adeilad pren, derw wedi’i losgi yn y tân, a llechi to gleision.[[cite:ct-hague-1966,ct-williams-pba]] "
                     "Ers hynny mae arolygon ag offerynnau wedi canfod olion adeiladau yn y beili ac ail glostir i’r gogledd.[[cite:ct-gatehouse-sycharth]]",
                     "Cadw sy’n gofalu am y domen heddiw. Safwch arni ac rydych yn sefyll lle safai tŷ Owain, â chloddiau’r pysgodlyn islaw a Pharc Sycharth ar y bryn."])),
        ],
        known=(["Known from the ground: the motte, its ditch, the crescent bailey and the fishpond banks, measured by the Royal Commission and Cadw; two timber buildings on the motte top, burnt oak and roofing slates, found in 1962–63.",
                "Known from the poem: the moat and bridge, the gate, the timber frame with its lofts, the chimney, glass windows and tiled (slate) roofs, the H-shaped house, and the mill, dovecot, orchard, vineyard, fishpond, warren and deer park.",
                "Imagined: the exact size and height of each building, the layout of the bailey, and where the mill, dovecot and orchard stood. I have kept to the plan of a hall with a wing at each end, set on the motte top within the size the excavators found, and drawn the bailey buildings after other Welsh courts of the time."],
               ["Yn hysbys o’r tir: y domen, ei ffos, y beili cilgant a chloddiau’r pysgodlyn, wedi’u mesur gan y Comisiwn Brenhinol a Cadw; dau adeilad pren ar ben y domen, derw wedi’i losgi a llechi to, a ganfuwyd yn 1962–63.",
                "Yn hysbys o’r gerdd: y ffos a’r bont, y porth, y ffrâm bren a’i llofftydd, y simnai, y ffenestri gwydr a’r toeau teils (llechi), y tŷ siâp H, a’r felin, y colomendy, y berllan, y winllan, y pysgodlyn, y gwningar a’r parc ceirw.",
                "Wedi’i ddychmygu: union faint ac uchder pob adeilad, trefn y beili, a lle safai’r felin, y colomendy a’r berllan. Rwyf wedi cadw at gynllun neuadd ag adain ym mhob pen, ar ben y domen o fewn y maint a ganfu’r cloddwyr, ac wedi tynnu adeiladau’r beili ar sail llysoedd Cymreig eraill y cyfnod."]),
        ld=dict(name="Sycharth", description="The moated court of Owain Glyndŵr, Prince of Wales, on a motte in the Cynllaith valley, praised by Iolo Goch about 1390 and burned in 1403."),
    ),
    dict(
        id="aber", era="medieval", lat=53.2337, lon=-4.0139, year="c. 1280",
        name=("Garth Celyn", "Garth Celyn"),
        title=("Garth Celyn: the princes’ court at Aber", "Garth Celyn: llys y tywysogion yn Aber"),
        eyebrow=("Walk through it in 3D", "Cerddwch drwyddo mewn 3D"),
        sub=("Walk into the hall at Abergwyngregyn, between the mountains and the sea, where Siwan died, Gwenllian was born and Llywelyn, Prince of Wales, gave his answer in 1282.",
             "Cerddwch i mewn i’r neuadd yn Abergwyngregyn, rhwng y mynyddoedd a’r môr, lle bu farw Siwan, lle ganed Gwenllian, ac o ble rhoddodd Llywelyn, Tywysog Cymru, ei ateb yn 1282."),
        crumbs=("era-medieval.html", "The age of the princes", "Oes y tywysogion"),
        seo=("Garth Celyn in 3D: the princes’ court at Aber · History of Wales",
             "Walk through the court of the princes of Gwynedd at Abergwyngregyn in 3D: the hall with its two wings found by excavation, the mound Pen y Mwd, Pen y Bryn on the hill, and the stories of Siwan, Eleanor, Gwenllian and Llywelyn’s answer of 1282."),
        card=("Garth Celyn in 3D", "Garth Celyn mewn 3D",
              "Walk into the princes’ hall at Aber, between the mountains and the sea, where Llywelyn gave his answer in 1282.",
              "Cerddwch i neuadd y tywysogion yn Aber, rhwng y mynyddoedd a’r môr, lle rhoddodd Llywelyn ei ateb yn 1282."),
        more=[("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd", "Llywelyn ap Gruffudd"), ("person-siwan.html", "Siwan", "Siwan"),
              ("person-eleanor-de-montfort.html", "Eleanor de Montfort", "Elinor de Montfort"), ("person-gwenllian-ferch-llywelyn.html", "Gwenllian", "Gwenllian"),
              ("place-garthcelyn.html", "Visit Aber", "Ymweld ag Aber")],
        stops=[
            dict(id="arrive", t=("Between the mountains and the sea", "Rhwng y mynyddoedd a’r môr"), src=["ct-coflein-aber", "ct-coflein-aber-llys"],
                 p=(["You are at Abergwyngregyn, Aber for short, on the north coast of Gwynedd, around 1280. Behind you rise the Carneddau. In front of you the land falls to the Menai and the Lafan Sands, and across the water lies Ynys Môn.[[cite:ct-coflein-aber]]",
                     "Roads meet here. The Roman road from Chester crossed the river at Aber, and at low tide travellers went out over the Lafan Sands to cross to Môn.[[cite:ct-coflein-aber]] "
                     "Here the princes of Gwynedd kept a court, a llys, which they called Garth Celyn.",
                     "The princes moved with their household from court to court through the year. In the 1200s Aber was one of their chief homes.[[cite:ct-coflein-aber-llys]]"],
                    ["Rydych yn Abergwyngregyn, neu Aber, ar arfordir gogledd Gwynedd, tua 1280. Y tu ôl i chi mae’r Carneddau. O’ch blaen mae’r tir yn disgyn at y Fenai a Thraeth Lafan, a dros y dŵr mae Ynys Môn.[[cite:ct-coflein-aber]]",
                     "Mae ffyrdd yn cyfarfod yma. Croesai’r ffordd Rufeinig o Gaer yr afon yn Aber, ac ar drai âi teithwyr allan dros Draeth Lafan i groesi i Fôn.[[cite:ct-coflein-aber]] "
                     "Yma cadwai tywysogion Gwynedd lys, a’i alw’n Garth Celyn.",
                     "Symudai’r tywysogion gyda’u llys o lys i lys drwy’r flwyddyn. Yn y drydedd ganrif ar ddeg roedd Aber yn un o’u prif gartrefi.[[cite:ct-coflein-aber-llys]]"])),
            dict(id="hall", t=("The hall and its two wings", "Y neuadd a’i dwy adain"), src=["ct-coflein-aber-llys", "ct-johnstone-aber", "ct-aber-2010"],
                 p=(["In 1993 archaeologists digging in the field at the foot of the mound found the stone footings of a hall with a cross-wing at each end. Inside, the hall measured 11.2 by 8 metres, and the pottery and a brooch found with it date it to the 1200s and 1300s.[[cite:ct-coflein-aber-llys,ct-johnstone-aber,ct-aber-2010]]",
                     "A hall in the middle and a wing at each end was the plan of a great house: the hall for the household, one wing for the prince’s own chamber, the other for the food and drink. This was a palace, not a castle: a place to live, to feast and to govern."],
                    ["Yn 1993 canfu archaeolegwyr a oedd yn cloddio yn y cae wrth droed y domen sylfeini carreg neuadd ag adain groes ym mhob pen. Y tu mewn roedd y neuadd yn 11.2 wrth 8 metr, ac mae’r crochenwaith a’r tlws a gafwyd gyda hi yn ei dyddio i’r 1200au a’r 1300au.[[cite:ct-coflein-aber-llys,ct-johnstone-aber,ct-aber-2010]]",
                     "Neuadd yn y canol ac adain ym mhob pen oedd cynllun tŷ mawr: y neuadd i’r teulu a’r osgordd, un adain i ystafell y tywysog ei hun, a’r llall i’r bwyd a’r ddiod. Plas oedd hwn, nid castell: lle i fyw, i wledda ac i lywodraethu."])),
            dict(id="mound", t=("Pen y Mwd", "Pen y Mwd"), src=["ct-coflein-aber-mound", "ct-gatehouse-aber", "ct-coflein-aber-llys"],
                 p=(["Beside the court rises the mound called Pen y Mwd, about 36 metres across and 6.6 metres high, with a level top about 17 by 14 metres. There are traces of a ditch on its south side.[[cite:ct-coflein-aber-mound]]",
                     "No one has ever dug into it, so no one knows who raised it. Some say the Normans threw it up in the 1090s, in the few years when they pushed into Gwynedd before the Welsh drove them out; others that the princes built it themselves.[[cite:ct-gatehouse-aber]] "
                     "Either way, the princes made it part of their court, as at Castell Prysor, Crogen and Rhug, where a house stood at the foot of a mound that gave it standing and a place of refuge.[[cite:ct-coflein-aber-llys]]",
                     "The look-out tower on its top is my own imagining."],
                    ["Wrth ymyl y llys cyfyd y domen a elwir Pen y Mwd, tua 36 metr ar draws a 6.6 metr o uchder, â phen gwastad tua 17 wrth 14 metr. Mae olion ffos ar ei hochr ddeheuol.[[cite:ct-coflein-aber-mound]]",
                     "Ni chloddiodd neb iddi erioed, felly ni ŵyr neb pwy a’i cododd. Dywed rhai i’r Normaniaid ei chodi yn y 1090au, yn yr ychydig flynyddoedd pan wthion nhw i Wynedd cyn i’r Cymry eu gyrru allan; eraill mai’r tywysogion eu hunain a’i cododd.[[cite:ct-gatehouse-aber]] "
                     "Y naill ffordd neu’r llall, gwnaeth y tywysogion hi’n rhan o’u llys, fel yng Nghastell Prysor, Crogen a’r Rhug, lle safai tŷ wrth droed tomen a roddai fri iddo a lle i lochesu.[[cite:ct-coflein-aber-llys]]",
                     "Fy nychymyg i yw’r tŵr gwylio ar ei phen."])),
            dict(id="siwan", t=("Across the water to Llan-faes", "Dros y dŵr i Lan-faes"), src=["dwb-siwan", "g05-monwales-llanfaes"],
                 p=(["From the top of the mound you look out over the Lafan Sands to Ynys Môn. Over there, on the shore near where Beaumaris stands today, is Llan-faes.",
                     "Siwan, wife of Llywelyn the Great and daughter of King John of England, died here at Aber on 2 February 1237. She had been Llywelyn’s partner in ruling and his envoy to the English court time and again. "
                     "He had her buried across the water at Llan-faes, and there he founded a friary of Franciscans in her memory.[[cite:dwb-siwan,g05-monwales-llanfaes]]",
                     "What is thought to be her tombstone survives, and can be seen today in the church at Beaumaris.[[cite:g05-monwales-llanfaes]]"],
                    ["O ben y domen edrychwch dros Draeth Lafan at Ynys Môn. Draw acw, ar y lan yn ymyl lle saif Biwmares heddiw, mae Llan-faes.",
                     "Bu farw Siwan, gwraig Llywelyn Fawr a merch y Brenin John o Loegr, yma yn Aber ar 2 Chwefror 1237. Bu’n gymar i Lywelyn wrth reoli, ac yn gennad drosto i lys Lloegr dro ar ôl tro. "
                     "Claddodd ef hi dros y dŵr yn Llan-faes, a sefydlodd yno frodordy o Ffransisiaid er cof amdani.[[cite:dwb-siwan,g05-monwales-llanfaes]]",
                     "Mae’r garreg y credir mai carreg ei bedd hi ydyw wedi goroesi, ac mae i’w gweld heddiw yn eglwys Biwmares.[[cite:g05-monwales-llanfaes]]"])),
            dict(id="dafydd", t=("Dafydd, Prince of Wales", "Dafydd, Tywysog Cymru"), src=["me-dafydd-dwb", "g05-dwb-dafydd1"],
                 p=(["Siwan’s son, Dafydd ap Llywelyn, followed his father as ruler of Gwynedd in 1240, and at Gloucester Henry III knighted him and set on his head the talaith, the diadem of princely rank. In 1244 he put his case to the Pope, saying that his parents had placed him under the protection of the Holy See, and he won some success.[[cite:me-dafydd-dwb,g05-dwb-dafydd1]]",
                     "He rallied nearly all the princes of Wales, won back Mold in 1245 and held Henry’s great army at Degannwy until the king withdrew, but he died young, here at his manor of Aber, on 25 February 1246, and was buried beside his father at Aberconwy.[[cite:me-dafydd-dwb,g05-dwb-dafydd1]]",
                     "The west wing, beyond the dais, held the prince’s own chamber, with a room above it. Its plan is from the dig; its height and its windows are imagined."],
                    ["Dilynodd mab Siwan, Dafydd ap Llywelyn, ei dad yn rheolwr Gwynedd yn 1240, ac yng Nghaerloyw urddodd Harri III ef yn farchog a gosod ar ei ben y dalaith, coron tywysog. Yn 1244 cyflwynodd ei achos i’r Pab, gan ddweud bod ei rieni wedi’i osod dan nawdd y Sanctaidd Sedd, a chafodd beth llwyddiant.[[cite:me-dafydd-dwb,g05-dwb-dafydd1]]",
                     "Cynullodd bron holl dywysogion Cymru, ennill yr Wyddgrug yn ôl yn 1245 a dal byddin fawr Harri yn Negannwy nes i’r brenin gilio, ond bu farw’n ifanc, yma yn ei faenor yn Aber, ar 25 Chwefror 1246, a’i gladdu wrth ochr ei dad yn Aberconwy.[[cite:me-dafydd-dwb,g05-dwb-dafydd1]]",
                     "Yn yr adain orllewinol, y tu hwnt i’r llwyfan, roedd ystafell y tywysog ei hun, ac ystafell uwch ei phen. O’r cloddio y daw ei chynllun; dychmygwyd ei huchder a’i ffenestri."])),
            dict(id="inside", t=("Inside the hall", "Y tu mewn i’r neuadd"), src=["ct-laws"],
                 p=(["Step inside. The fire burns on a hearth in the middle of the floor, and the smoke finds its way out through a louvre in the roof. At the upper end, on the dais, sat the prince. At the lower end are the doors to the buttery and the pantry.",
                     "The Laws of Hywel Dda give everyone at court a place in the hall. The edling, the heir, sat facing the prince across the fire. Between the edling and the nearest pillar sat the judge of the court, then the priest of the household, then the pencerdd, the chief poet, who sang first in the hall. "
                     "At the far end sat the penteulu, the captain of the household troop, with his warband around him.[[cite:ct-laws]]",
                     "Twenty-four officers served the court, from the steward and the chief falconer to the cook and the doorkeeper, each with his own seat, his own share of the meat and mead, and his own gifts from the prince at the great feasts.[[cite:ct-laws]]"],
                    ["Camwch i mewn. Mae’r tân yn llosgi ar aelwyd yng nghanol y llawr, a’r mwg yn canfod ei ffordd allan drwy lwfer yn y to. Yn y pen uchaf, ar y llwyfan, eisteddai’r tywysog. Yn y pen isaf mae’r drysau i’r bwtri a’r pantri.",
                     "Mae Cyfraith Hywel Dda yn rhoi ei le yn y neuadd i bawb yn y llys. Eisteddai’r edling, yr etifedd, gyferbyn â’r tywysog ar draws y tân. Rhwng yr edling a’r golofn agosaf eisteddai ynad llys, yna offeiriad teulu, yna’r pencerdd, a ganai gyntaf yn y neuadd. "
                     "Yn y pen draw eisteddai’r penteulu, capten gosgordd y llys, a’r osgordd o’i amgylch.[[cite:ct-laws]]",
                     "Roedd pedwar swyddog ar hugain yn gwasanaethu’r llys, o’r distain a’r penhebogydd i’r cog a’r drysor, pob un â’i sedd ei hun, ei gyfran ei hun o’r cig a’r medd, a’i roddion ei hun gan y tywysog ar y gwyliau mawr.[[cite:ct-laws]]"])),
            dict(id="eleanor", t=("Eleanor and Gwenllian, June 1282", "Elinor a Gwenllian, Mehefin 1282"), src=["pl-dwb-eleanor", "ct-coflein-aber"],
                 p=(["Llywelyn ap Gruffudd, Prince of Wales, married Eleanor de Montfort, daughter of Simon de Montfort, at Worcester in 1278. She had been promised to him years before, but when she sailed to join him in 1275 English ships took her at sea, and she was held for three years before she could come to Wales.[[cite:pl-dwb-eleanor]]",
                     "Here at Aber, on 19 June 1282, Eleanor gave birth to their daughter, Gwenllian, and died. She was buried at the friary of Llan-faes, the house Llywelyn the Great had founded for Siwan.[[cite:pl-dwb-eleanor,ct-coflein-aber]]",
                     "The cradle by the bed is my own picture of that summer."],
                    ["Priododd Llywelyn ap Gruffudd, Tywysog Cymru, ag Elinor de Montfort, merch Simon de Montfort, yng Nghaerwrangon yn 1278. Roedd hi wedi’i haddo iddo flynyddoedd ynghynt, ond pan hwyliodd i ymuno ag ef yn 1275 cipiwyd hi ar y môr gan longau Lloegr, a’i chadw am dair blynedd cyn y gallai ddod i Gymru.[[cite:pl-dwb-eleanor]]",
                     "Yma yn Aber, ar 19 Mehefin 1282, ganed eu merch, Gwenllian, a bu farw Elinor. Claddwyd hi ym mrodordy Llan-faes, y tŷ a sefydlodd Llywelyn Fawr er cof am Siwan.[[cite:pl-dwb-eleanor,ct-coflein-aber]]",
                     "Fy narlun i o’r haf hwnnw yw’r crud wrth y gwely."])),
            dict(id="letters", t=("Garth Celyn, November 1282", "Garth Celyn, Tachwedd 1282"), src=["ct-hurlock", "ct-peckham", "pl-dwb-llywelyn"],
                 p=(["In the autumn of 1282 Wales was at war. John Peckham, Archbishop of Canterbury, came into Snowdonia to make peace. He offered Llywelyn a great estate in England if he would give Wales up to King Edward.[[cite:ct-hurlock]]",
                     "Llywelyn dated his answers to the archbishop here, at “Garth Kelyn”.[[cite:ct-peckham]] He would not abandon the people whom his forefathers had protected since “the days of Kamber son of Brutus”. His reply has been compared to the Declaration of Arbroath.[[cite:ct-hurlock]]",
                     "The men of Snowdon sent their own answer: even if their prince should give them up to the king, they would not do homage to any stranger, whose language, customs and laws they did not know.[[cite:ct-peckham]]",
                     "A month later, on 11 December 1282, Llywelyn was killed near Builth.[[cite:pl-dwb-llywelyn]]"],
                    ["Yn hydref 1282 roedd Cymru mewn rhyfel. Daeth John Peckham, Archesgob Caergaint, i Eryri i geisio heddwch. Cynigiodd ystad fawr yn Lloegr i Lywelyn pe rhoddai Gymru i fyny i’r Brenin Edward.[[cite:ct-hurlock]]",
                     "Dyddiodd Llywelyn ei atebion i’r archesgob yma, yn “Garth Kelyn”.[[cite:ct-peckham]] Ni fynnai gefnu ar y bobl a amddiffynnodd ei gyndadau ers “dyddiau Camber fab Brutus”. Cymharwyd ei ateb â Datganiad Arbroath.[[cite:ct-hurlock]]",
                     "Anfonodd gwŷr Eryri eu hateb eu hunain: hyd yn oed pe rhoddai eu tywysog hwy i fyny i’r brenin, ni wnaent wrogaeth i unrhyw estron nad adwaenent ei iaith, ei arferion na’i gyfreithiau.[[cite:ct-peckham]]",
                     "Fis yn ddiweddarach, ar 11 Rhagfyr 1282, lladdwyd Llywelyn ger Llanfair-ym-Muallt.[[cite:pl-dwb-llywelyn]]"])),
            dict(id="garthcelyn", t=("Pen y Bryn", "Pen y Bryn"), src=["ct-gatehouse-penybryn"],
                 p=(["Look across the river to the hill. That is Pen y Bryn, a house on the rising ground east of the Afon Aber, which is protected both as a scheduled monument and as a listed building.[[cite:ct-gatehouse-penybryn]]",
                     "Some hold that the princes’ court stood here, on the hill, and that this is Garth Celyn itself. The house has a round stone tower four storeys high, which some believe is medieval at heart.[[cite:ct-gatehouse-penybryn]]",
                     "Where exactly the court stood, in the valley by the mound or on the hill, is still argued over, and both places belong to the story of Aber. I have drawn the hall where the excavators found it, and a stone house and tower on the hill, as many believe stood there. Pen y Bryn is a private home today."],
                    ["Edrychwch dros yr afon at y bryn. Dyna Ben y Bryn, tŷ ar y tir sy’n codi i’r dwyrain o afon Aber, a warchodir yn heneb gofrestredig ac yn adeilad rhestredig.[[cite:ct-gatehouse-penybryn]]",
                     "Mae rhai’n credu mai yma, ar y bryn, y safai llys y tywysogion, ac mai dyma Garth Celyn ei hun. Mae gan y tŷ dŵr carreg crwn pedwar llawr o uchder, ac mae rhai’n credu ei fod yn ganoloesol yn ei galon.[[cite:ct-gatehouse-penybryn]]",
                     "Mae dadlau o hyd am union safle’r llys, yn y dyffryn wrth y domen neu ar y bryn, ac mae’r ddau le’n perthyn i hanes Aber. Rwyf wedi tynnu’r neuadd lle cafodd y cloddwyr hi, a thŷ a thŵr carreg ar y bryn, fel y cred llawer y safent yno. Cartref preifat yw Pen y Bryn heddiw."])),
            dict(id="bera", t=("Dafydd on the Bera, June 1283", "Dafydd ar y Bera, Mehefin 1283"), src=["ct-coflein-aber", "g05-dwb-dafydd3"],
                 p=(["Look south-east, up the valley towards the mountains. After Llywelyn fell, his brother Dafydd ap Gruffudd took up the fight as Prince of Wales, and held out in the mountains of Snowdonia into the summer of 1283.[[cite:g05-dwb-dafydd3]]",
                     "In June 1283 he was taken on the Bera, the mountain above this valley.[[cite:ct-coflein-aber]] He was brought to Shrewsbury and put to death there on 3 October.[[cite:g05-dwb-dafydd3]]",
                     "Up this valley too is Rhaeadr Fawr, the Aber Falls, at the end of a path the princes’ people knew."],
                    ["Edrychwch tua’r de-ddwyrain, i fyny’r dyffryn tua’r mynyddoedd. Wedi i Lywelyn syrthio, cododd ei frawd Dafydd ap Gruffudd y frwydr yn Dywysog Cymru, a daliodd ei dir ym mynyddoedd Eryri hyd haf 1283.[[cite:g05-dwb-dafydd3]]",
                     "Ym mis Mehefin 1283 daliwyd ef ar y Bera, y mynydd uwchben y dyffryn hwn.[[cite:ct-coflein-aber]] Aed ag ef i Amwythig a’i ladd yno ar 3 Hydref.[[cite:g05-dwb-dafydd3]]",
                     "I fyny’r dyffryn hwn hefyd mae Rhaeadr Fawr, ar ben llwybr a adwaenai pobl y tywysogion."])),
            dict(id="spade", t=("What the spade found", "Yr hyn a ganfu’r rhaw"), src=["ct-coflein-aber-llys", "ct-gatehouse-aber", "ct-johnstone-aber", "ct-aber-2010"],
                 p=(["The court was not forgotten. After the conquest it was kept in repair: work is recorded in 1289 and 1303, and when John Leland came by in the 1530s part of the building was still standing.[[cite:ct-coflein-aber-llys,ct-gatehouse-aber]]",
                     "In 1993 the hall with its cross-wings was found in the field beside Pen y Mwd. In the dry summer of 2006 its lines showed in the grass and were photographed from the air, and in 2010 and 2011 the Snowdonia National Park, Gwynedd Archaeological Trust and Cadw dug again, with the schoolchildren of the area coming to watch. "
                     "The site proved larger and more complex than anyone had thought.[[cite:ct-coflein-aber-llys,ct-johnstone-aber,ct-aber-2010]]",
                     "The remains have been covered over again to keep them safe. Stand in the field by the mound, and you are standing in the court of the princes of Gwynedd."],
                    ["Nid anghofiwyd y llys. Wedi’r goresgyniad fe’i cadwyd mewn cyflwr da: cofnodir gwaith yn 1289 a 1303, a phan ddaeth John Leland heibio yn y 1530au roedd rhan o’r adeilad yn sefyll o hyd.[[cite:ct-coflein-aber-llys,ct-gatehouse-aber]]",
                     "Yn 1993 cafwyd y neuadd a’i hadenydd croes yn y cae wrth ymyl Pen y Mwd. Yn haf sych 2006 dangosodd ei llinellau yn y glaswellt a thynnwyd eu llun o’r awyr, ac yn 2010 a 2011 cloddiodd Parc Cenedlaethol Eryri, Ymddiriedolaeth Archaeolegol Gwynedd a Cadw eto, a phlant ysgol yr ardal yn dod i wylio. "
                     "Profodd y safle’n fwy ac yn fwy cymhleth nag a feddyliodd neb.[[cite:ct-coflein-aber-llys,ct-johnstone-aber,ct-aber-2010]]",
                     "Mae’r olion wedi’u gorchuddio eto i’w cadw’n ddiogel. Safwch yn y cae wrth y domen, ac rydych yn sefyll yn llys tywysogion Gwynedd."])),
        ],
        known=(["Known from the ground: the mound Pen y Mwd and the ditch on its south side, measured by the Royal Commission; a stone hall with a cross-wing at each end, 11.2 by 8 metres inside, found in 1993 and dug again in 2010–11, with pottery and a brooch of the 1200s and 1300s; the double bank and ditch round Pen y Bryn on the hill across the river.",
                "Known from the records: Siwan’s death at Aber in 1237, Dafydd ap Llywelyn’s in 1246, and Eleanor’s in 1282 after Gwenllian was born; Llywelyn’s answers of November 1282 dated at Garth Celyn; Dafydd ap Gruffudd taken on the Bera in 1283; repairs in 1289 and 1303; part of the building still standing in the 1530s.",
                "Imagined: which way the hall ran, how high its walls stood and what its roofs were made of; the upper rooms of the wings; the yard, its fence, the kitchen, the stable, the oven and the forge; the look-out on the mound; the houses of the township, the church, the mill and the bridge; and the house and tower on Pen y Bryn, drawn as many believe they stood. I have limewashed the walls and roofed the hall with slate from the hills nearby."],
               ["Yn hysbys o’r tir: y domen Pen y Mwd a’r ffos ar ei hochr ddeheuol, wedi’u mesur gan y Comisiwn Brenhinol; neuadd garreg ag adain groes ym mhob pen, 11.2 wrth 8 metr y tu mewn, a ganfuwyd yn 1993 ac a gloddiwyd eto yn 2010–11, gyda chrochenwaith a thlws o’r 1200au a’r 1300au; y clawdd dwbl a’r ffos o amgylch Pen y Bryn ar y bryn dros yr afon.",
                "Yn hysbys o’r cofnodion: marw Siwan yn Aber yn 1237, marw Dafydd ap Llywelyn yn 1246, a marw Elinor yn 1282 wedi geni Gwenllian; atebion Llywelyn ym mis Tachwedd 1282 wedi’u dyddio yng Ngarth Celyn; dal Dafydd ap Gruffudd ar y Bera yn 1283; atgyweirio yn 1289 a 1303; rhan o’r adeilad yn sefyll o hyd yn y 1530au.",
                "Wedi’i ddychmygu: i ba gyfeiriad y rhedai’r neuadd, pa mor uchel oedd ei muriau ac o beth y gwnaed ei thoeau; ystafelloedd uchaf yr adenydd; y buarth, ei ffens, y gegin, y stabl, y popty a’r efail; y tŵr gwylio ar y domen; tai’r drefgordd, yr eglwys, y felin a’r bont; a’r tŷ a’r tŵr ar Ben y Bryn, fel y cred llawer y safent. Rwyf wedi gwyngalchu’r muriau a thoi’r neuadd â llechi o’r bryniau gerllaw."]),
        ld=dict(name="Garth Celyn, Abergwyngregyn", description="The court of the princes of Gwynedd at Aber, between Snowdonia and the Menai: a stone hall with two cross-wings found by excavation beside the mound Pen y Mwd, where Siwan died in 1237 and Gwenllian was born in 1282."),
    ),
    dict(
        id="dolwyddelan", era="medieval", lat=53.0529, lon=-3.9082, year="c. 1280",
        name=("Dolwyddelan", "Dolwyddelan"),
        title=("Dolwyddelan: the castle on the rock", "Dolwyddelan: y castell ar y graig"),
        eyebrow=("Walk through it in 3D", "Cerddwch drwyddo mewn 3D"),
        sub=("Cross the bridge into Llywelyn the Great’s castle on its ridge above the Lledr, climb to the great room of the keep, and look down to the rock where he was born.",
             "Croeswch y bont i gastell Llywelyn Fawr ar ei grib uwchben afon Lledr, dringwch i ystafell fawr y gorthwr, ac edrychwch i lawr at y graig lle ganed ef."),
        crumbs=("era-medieval.html", "The age of the princes", "Oes y tywysogion"),
        seo=("Dolwyddelan Castle in 3D: Llywelyn the Great’s castle · History of Wales",
             "Walk through Dolwyddelan Castle in 3D as it might have looked about 1280: the keep of Llywelyn the Great, the rock-cut ditches, the bridge and gate, the west tower, Tomen Castell where Llywelyn was born, and the fall of the castle in January 1283."),
        card=("Dolwyddelan in 3D", "Dolwyddelan mewn 3D",
              "Climb into Llywelyn the Great’s keep on its rock above the Lledr, with Moel Siabod behind.",
              "Dringwch i orthwr Llywelyn Fawr ar ei graig uwchben afon Lledr, a Moel Siabod y tu ôl iddo."),
        more=[("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr"), ("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd", "Llywelyn ap Gruffudd"),
              ("person-dafydd-ap-gruffudd.html", "Dafydd ap Gruffudd", "Dafydd ap Gruffudd"), ("place-dolwyddelan.html", "Visit Dolwyddelan", "Ymweld â Dolwyddelan")],
        stops=[
            dict(id="arrive", t=("Guarding the pass", "Gwarchod y bwlch"), src=["ct-coflein-dolwyddelan", "g05-cadw-dolwyddelan", "pl-cadw-dolwyddelan"],
                 p=(["You are on the old road through the Lledr valley in Snowdonia, around 1280. Ahead of you, on the top of a narrow ridge of rock, stands Dolwyddelan, a castle of the princes of Gwynedd.[[cite:ct-coflein-dolwyddelan]]",
                     "This is the mountain road from Conwy to Ardudwy, and whoever held this rock held the way through the heart of Gwynedd.[[cite:ct-coflein-tomen]] With Dolbadarn and Castell y Bere, Dolwyddelan guarded the main roads through Snowdonia.[[cite:ct-coflein-dolwyddelan]]",
                     "It was begun by Llywelyn ab Iorwerth, Llywelyn the Great, ruler of Gwynedd from 1201 to 1240, probably between about 1210 and 1240, and it is his lasting memorial.[[cite:g05-cadw-dolwyddelan,pl-cadw-dolwyddelan]]"],
                    ["Rydych ar yr hen ffordd drwy ddyffryn Lledr yn Eryri, tua 1280. O’ch blaen, ar ben crib gul o graig, saif Dolwyddelan, un o gestyll tywysogion Gwynedd.[[cite:ct-coflein-dolwyddelan]]",
                     "Dyma ffordd y mynydd o Gonwy i Ardudwy, a phwy bynnag a ddaliai’r graig hon a ddaliai’r ffordd drwy galon Gwynedd.[[cite:ct-coflein-tomen]] Gyda Dolbadarn a Chastell y Bere, gwarchodai Dolwyddelan brif ffyrdd Eryri.[[cite:ct-coflein-dolwyddelan]]",
                     "Fe’i dechreuwyd gan Lywelyn ab Iorwerth, Llywelyn Fawr, rheolwr Gwynedd o 1201 hyd 1240, rywbryd rhwng tua 1210 a 1240 yn ôl pob tebyg, ac mae’n gofeb barhaol iddo.[[cite:g05-cadw-dolwyddelan,pl-cadw-dolwyddelan]]"])),
            dict(id="ditch", t=("Cut in the rock", "Wedi’i dorri yn y graig"), src=["ct-coflein-dolwyddelan", "ct-castlewales-dolw", "ct-gatehouse-dolwyddelan"],
                 p=(["The castle stands on the highest point of the ridge. To cut it off from the rest of the ridge, ditches were hewn across the rock at both ends, here on the south-west and again on the north-east, with banks thrown up beyond them.[[cite:ct-coflein-dolwyddelan,ct-castlewales-dolw]]",
                     "On the other sides the rock falls away steeply. The walls follow its edge, so the castle takes the shape of the rock itself.[[cite:ct-castlewales-dolw]]",
                     "The stone is the rock of the valley: local grit and slate rubble, laid on a gently sloping base on the rock.[[cite:ct-gatehouse-dolwyddelan]]"],
                    ["Saif y castell ar fan uchaf y grib. I’w dorri i ffwrdd oddi wrth weddill y grib, naddwyd ffosydd ar draws y graig yn y ddau ben, yma ar y de-orllewin ac eto ar y gogledd-ddwyrain, a chodwyd cloddiau y tu hwnt iddynt.[[cite:ct-coflein-dolwyddelan,ct-castlewales-dolw]]",
                     "Ar yr ochrau eraill mae’r graig yn disgyn yn serth. Dilyn ei hymyl a wna’r muriau, felly mae’r castell ar ffurf y graig ei hun.[[cite:ct-castlewales-dolw]]",
                     "Carreg y dyffryn yw’r garreg: grut a rwbel llechi lleol, wedi’u gosod ar sylfaen sy’n goleddu’n raddol ar y graig.[[cite:ct-gatehouse-dolwyddelan]]"])),
            dict(id="bridge", t=("The bridge and the gate", "Y bont a’r porth"), src=["ct-castlewales-dolw", "g30-cadw-sam-dolw"],
                 p=(["There was no great gatehouse here: the entrance was very simple. The way in was at the north-east corner, by a wooden bridge over the ditch cut in the rock, on the line of the path you take today.[[cite:ct-castlewales-dolw,g30-cadw-sam-dolw]]",
                     "A bridge of wood could be taken up or burned if an enemy came, and the gate is overlooked by the keep, so anyone coming in came under its walls.",
                     "There is also a small postern, a back door with deeply splayed sides, leading out of the enclosure.[[cite:g30-cadw-sam-dolw]]"],
                    ["Nid oedd porthdy mawr yma: mynedfa syml iawn oedd hi. Roedd y ffordd i mewn yn y gornel ogledd-ddwyreiniol, dros bont bren uwchben y ffos a dorrwyd yn y graig, ar linell y llwybr a gerddwch heddiw.[[cite:ct-castlewales-dolw,g30-cadw-sam-dolw]]",
                     "Gellid codi neu losgi pont bren pe deuai gelyn, ac mae’r gorthwr yn edrych i lawr ar y porth, felly deuai pawb a ddeuai i mewn dan ei furiau.",
                     "Mae yma hefyd borth cefn bach, drws ag ochrau llydan ar oledd, yn arwain allan o’r caeadle.[[cite:g30-cadw-sam-dolw]]"])),
            dict(id="ward", t=("Inside the walls", "O fewn y muriau"), src=["g30-cadw-sam-dolw", "ct-castlewales-dolw"],
                 p=(["The curtain wall, four and a half to five and a half feet thick, closes in the top of the rock between the two towers. It is very ruined, but near the keep it still stands about eight feet high.[[cite:g30-cadw-sam-dolw]]",
                     "There were no stone steps up to the wall-walk, so wooden stairs must have been used.[[cite:ct-castlewales-dolw]] Two latrine chutes can be seen at the north corner. They are now reached from inside the west tower, but they are older than it.[[cite:ct-castlewales-dolw]]",
                     "The sheds against the walls, the kitchen and the stable are my own picture of the castle in the time of Llywelyn ap Gruffudd."],
                    ["Mae’r llenfur, rhwng pedair troedfedd a hanner a phum troedfedd a hanner o drwch, yn cau pen y graig rhwng y ddau dŵr. Mae’n adfail mawr, ond ger y gorthwr mae’n dal i sefyll tua wyth troedfedd o uchder.[[cite:g30-cadw-sam-dolw]]",
                     "Nid oedd grisiau carreg i fyny i rodfa’r mur, felly mae’n rhaid mai grisiau pren a ddefnyddid.[[cite:ct-castlewales-dolw]] Gellir gweld dwy gwter geudy yn y gornel ogleddol. Fe’u cyrhaeddir bellach o’r tu mewn i’r tŵr gorllewinol, ond maent yn hŷn nag ef.[[cite:ct-castlewales-dolw]]",
                     "Fy narlun i o’r castell yn oes Llywelyn ap Gruffudd yw’r siediau yn erbyn y muriau, y gegin a’r stabl."])),
            dict(id="westtower", t=("The west tower", "Y tŵr gorllewinol"), src=["ct-castlewales-dolw", "g05-cadw-dolwyddelan", "ct-coflein-dolwyddelan"],
                 p=(["At the far end of the ward stands the west tower, a little larger than the keep. It was built after the curtain wall, against which its walls are set.[[cite:ct-castlewales-dolw,g30-cadw-sam-dolw]]",
                     "Its upper room had a large fireplace and latrines of its own.[[cite:ct-castlewales-dolw]] Its door and window frames are of sandstone, the only stone in the castle brought from elsewhere.[[cite:ct-castlewales-dolw]]",
                     "Who built it is not known for certain. The records suggest that it was added after the castle was taken in 1283, as a camera, a private chamber, and in 1284 money was paid for repairs to the castle’s ‘diverse chambers’.[[cite:g05-cadw-dolwyddelan,ct-coflein-dolwyddelan]] I have shown it standing in the time of Llywelyn ap Gruffudd."],
                    ["Ym mhen draw’r beili saif y tŵr gorllewinol, ychydig yn fwy na’r gorthwr. Fe’i codwyd ar ôl y llenfur, ac mae ei furiau wedi’u gosod yn ei erbyn.[[cite:ct-castlewales-dolw,g30-cadw-sam-dolw]]",
                     "Yn ei ystafell uchaf roedd lle tân mawr a’i geudai ei hun.[[cite:ct-castlewales-dolw]] Tywodfaen yw fframiau ei ddrws a’i ffenestri, yr unig garreg yn y castell a ddaeth o bell.[[cite:ct-castlewales-dolw]]",
                     "Ni wyddys i sicrwydd pwy a’i cododd. Awgryma’r cofnodion iddo gael ei ychwanegu wedi cipio’r castell yn 1283, fel camera, siambr breifat, ac yn 1284 talwyd arian am atgyweirio ‘siambrau amrywiol’ y castell.[[cite:g05-cadw-dolwyddelan,ct-coflein-dolwyddelan]] Rwyf wedi’i ddangos yn sefyll yn oes Llywelyn ap Gruffudd."])),
            dict(id="steps", t=("Up to the door", "I fyny at y drws"), src=["g05-cadw-dolwyddelan", "ct-castlewales-dolw", "ct-gatehouse-dolwyddelan"],
                 p=(["The keep had no door at ground level. You climbed a flight of stone steps to a door on the first floor, guarded by a forebuilding.[[cite:g05-cadw-dolwyddelan]]",
                     "At the head of the steps a drawbridge crossed a pit. The forebuilding has since fallen, and the pit can be seen today.[[cite:ct-castlewales-dolw]]",
                     "Below the great room was a basement, which could be reached only through a trapdoor from above.[[cite:ct-gatehouse-dolwyddelan,ct-castlewales-dolw]]"],
                    ["Nid oedd drws i’r gorthwr ar lefel y llawr. Dringech res o risiau carreg at ddrws ar y llawr cyntaf, a blaenadeilad yn ei warchod.[[cite:g05-cadw-dolwyddelan]]",
                     "Ar ben y grisiau croesai pont godi dros bydew. Mae’r blaenadeilad wedi syrthio ers hynny, ac mae’r pydew i’w weld heddiw.[[cite:ct-castlewales-dolw]]",
                     "O dan yr ystafell fawr roedd islawr, na ellid ei gyrraedd ond drwy ddrws trap oddi uchod.[[cite:ct-gatehouse-dolwyddelan,ct-castlewales-dolw]]"])),
            dict(id="hall", t=("The great room", "Yr ystafell fawr"), src=["g05-cadw-dolwyddelan", "ct-castlewales-dolw"],
                 p=(["This one room was the heart of the keep. It had a wide fireplace with a corbelled breast, and a passage in the south-west wall to a latrine.[[cite:g05-cadw-dolwyddelan,ct-castlewales-dolw]]",
                     "Above you the roof rose steep and high.[[cite:ct-castlewales-dolw]] Beside the fireplace a stair in the thickness of the wall leads up to the roof and the battlements, though it may have been added in the late 1400s.[[cite:g05-cadw-dolwyddelan]]",
                     "The prince and his court travelled from llys to llys through the year, and his castles were held for him by a constable and his men. The table and the bed here are my own picture."],
                    ["Yr un ystafell hon oedd calon y gorthwr. Roedd ynddi le tân llydan â bron ar gorbelau, a thramwyfa yn y mur de-orllewinol at geudy.[[cite:g05-cadw-dolwyddelan,ct-castlewales-dolw]]",
                     "Uwch eich pen codai’r to yn serth ac yn uchel.[[cite:ct-castlewales-dolw]] Wrth ymyl y lle tân mae grisiau yn nhrwch y mur yn arwain i fyny at y to a’r bylchfuriau, er y gallent fod wedi’u hychwanegu ddiwedd y 1400au.[[cite:g05-cadw-dolwyddelan]]",
                     "Teithiai’r tywysog a’i lys o lys i lys drwy’r flwyddyn, a chedwid ei gestyll iddo gan gwnstabl a’i wŷr. Fy narlun i yw’r bwrdd a’r gwely yma."])),
            dict(id="top", t=("From the top of the keep", "O ben y gorthwr"), src=["ct-coflein-tomen", "g30-cadw-sam-dolw", "ct-castlewales-dolw"],
                 p=(["From the wall-walk you look down the Lledr valley towards Dolwyddelan village and Betws-y-Coed. Below you, on an outcrop of rock between the castle and the river, is Tomen Castell.[[cite:ct-coflein-tomen]]",
                     "The castle stands on the southern slopes of Moel Siabod and covers two routes into Snowdonia; the old road from Nant Conwy to Meirionnydd climbs out of the valley just here.[[cite:g30-cadw-sam-dolw,ct-castlewales-dolw]]",
                     "The battlements on the keep today were added in the 1800s. In Llywelyn’s time the keep was lower, for it was raised after 1283, and its steep roof rose above the walls.[[cite:g05-cadw-dolwyddelan,ct-coflein-dolwyddelan,ct-castlewales-dolw]]"],
                    ["O rodfa’r mur edrychwch i lawr dyffryn Lledr tua phentref Dolwyddelan a Betws-y-Coed. Oddi tanoch, ar frigiad o graig rhwng y castell a’r afon, mae Tomen Castell.[[cite:ct-coflein-tomen]]",
                     "Saif y castell ar lethrau deheuol Moel Siabod ac mae’n gwylio dwy ffordd i mewn i Eryri; mae’r hen ffordd o Nant Conwy i Feirionnydd yn dringo o’r dyffryn yn union yma.[[cite:g30-cadw-sam-dolw,ct-castlewales-dolw]]",
                     "Ychwanegwyd y bylchfuriau sydd ar y gorthwr heddiw yn y 1800au. Yn oes Llywelyn roedd y gorthwr yn is, oherwydd fe’i codwyd yn uwch wedi 1283, a’i do serth yn codi uwchben y muriau.[[cite:g05-cadw-dolwyddelan,ct-coflein-dolwyddelan,ct-castlewales-dolw]]"])),
            dict(id="tomen", t=("Tomen Castell, where Llywelyn was born", "Tomen Castell, lle ganed Llywelyn"), src=["ct-coflein-tomen", "g05-cadw-dolwyddelan"],
                 p=(["This knoll of rock on the valley floor carried an older stone tower, about 8.8 by 9.5 metres, with walls 2.3 to 2.95 metres thick, found by excavation in 1962–63. A ditch cut at the western foot of the rock made it stronger.[[cite:ct-coflein-tomen]]",
                     "It is one of a small group of early stone castles built in Gwynedd at the end of the 1100s, after Owain Gwynedd died in 1170 and his lands were shared among his sons: a statement of a prince’s power and lordship.[[cite:ct-coflein-tomen]]",
                     "Here, around 1173, Llywelyn ab Iorwerth, grandson of Owain Gwynedd, was most probably born: the boy who would become Llywelyn the Great.[[cite:ct-coflein-tomen,g05-cadw-dolwyddelan]] When he built his new castle on the ridge above, the old tower was left behind. I have drawn it already old."],
                    ["Ar y bryncyn creigiog hwn ar lawr y dyffryn safai tŵr carreg hŷn, tua 8.8 wrth 9.5 metr, â muriau 2.3 i 2.95 metr o drwch, a ganfuwyd wrth gloddio yn 1962–63. Gwnâi ffos a dorrwyd wrth droed orllewinol y graig ef yn gryfach.[[cite:ct-coflein-tomen]]",
                     "Mae’n un o grŵp bach o gestyll carreg cynnar a godwyd yng Ngwynedd ddiwedd y 1100au, wedi i Owain Gwynedd farw yn 1170 a’i diroedd gael eu rhannu rhwng ei feibion: datganiad o rym ac arglwyddiaeth tywysog.[[cite:ct-coflein-tomen]]",
                     "Yma, tua 1173, y ganed Llywelyn ab Iorwerth, ŵyr Owain Gwynedd, yn ôl pob tebyg: y bachgen a ddeuai’n Llywelyn Fawr.[[cite:ct-coflein-tomen,g05-cadw-dolwyddelan]] Pan gododd ei gastell newydd ar y grib uwchben, gadawyd yr hen dŵr ar ôl. Rwyf wedi’i dynnu’n hen eisoes."])),
            dict(id="pass", t=("Moel Siabod and the roads of Gwynedd", "Moel Siabod a ffyrdd Gwynedd"), src=["ct-coflein-dolwyddelan", "pl-cadw-dolbadarn", "lp-dolbadarn-coflein"],
                 p=(["Look north-west, over the nearer hills, to the top of Moel Siabod, 872 metres high, on the eastern edge of the mountains of Snowdon.",
                     "Through these valleys ran the roads of Gwynedd. Dolwyddelan watched the way from Nant Conwy to Meirionnydd, Dolbadarn the way inland from Caernarfon, and Castell y Bere the south. Together they held the passes of the mountains.[[cite:ct-coflein-dolwyddelan,pl-cadw-dolbadarn]]",
                     "All three were begun by Llywelyn ab Iorwerth in the early 1200s to defend the passes into Snowdonia: the princes’ own castles, on the rock of their own land.[[cite:lp-dolbadarn-coflein]]"],
                    ["Edrychwch tua’r gogledd-orllewin, dros y bryniau agosaf, at gopa Moel Siabod, 872 metr o uchder, ar ymyl ddwyreiniol mynyddoedd yr Wyddfa.",
                     "Drwy’r dyffrynnoedd hyn rhedai ffyrdd Gwynedd. Gwyliai Dolwyddelan y ffordd o Nant Conwy i Feirionnydd, Dolbadarn y ffordd i’r tir o Gaernarfon, a Chastell y Bere y de. Gyda’i gilydd daliasant fylchau’r mynyddoedd.[[cite:ct-coflein-dolwyddelan,pl-cadw-dolbadarn]]",
                     "Dechreuwyd y tri gan Lywelyn ab Iorwerth yn gynnar yn y 1200au i amddiffyn y bylchau i Eryri: cestyll y tywysogion eu hunain, ar graig eu tir eu hunain.[[cite:lp-dolbadarn-coflein]]"])),
            dict(id="siege", t=("January 1283", "Ionawr 1283"), src=["ct-castlewales-dolw", "g30-cadw-sam-dolw", "pl-cadw-dolwyddelan", "g05-dwb-dafydd3"],
                 p=(["Dolwyddelan had been Llywelyn ap Gruffudd’s royal seat in the war. In the winter after he was killed, on 18 January 1283, it fell to the English, perhaps through treachery, and its loss was a turning point of Edward I’s campaign.[[cite:ct-castlewales-dolw,g30-cadw-sam-dolw]]",
                     "The English made it their own at once. Its new garrison was hastily given white tunics, to hide them in a winter war in the mountains, and Edward installed a siege engine with stone balls to throw.[[cite:pl-cadw-dolwyddelan,ct-castlewales-dolw]]",
                     "Dafydd ap Gruffudd, Prince of Wales after his brother, held out in the mountains until the following June.[[cite:g05-dwb-dafydd3]] The castle was repaired: in 1284 money was paid for work on its chambers, and between 1290 and 1292 Robert Belvoir, Chamberlain of North Wales, paid for more.[[cite:g05-cadw-dolwyddelan]]"],
                    ["Dolwyddelan oedd llys brenhinol Llywelyn ap Gruffudd yn y rhyfel. Yn y gaeaf wedi ei ladd, ar 18 Ionawr 1283, syrthiodd i’r Saeson, drwy frad efallai, a bu ei golli’n drobwynt yn ymgyrch Edward I.[[cite:ct-castlewales-dolw,g30-cadw-sam-dolw]]",
                     "Gwnaeth y Saeson ef yn eiddo iddynt eu hunain ar unwaith. Rhoddwyd tiwnigau gwyn ar frys i’w garsiwn newydd, i’w cuddio mewn rhyfel gaeaf yn y mynyddoedd, a gosododd Edward beiriant gwarchae a pheli carreg i’w taflu.[[cite:pl-cadw-dolwyddelan,ct-castlewales-dolw]]",
                     "Ymladdodd Dafydd ap Gruffudd, Tywysog Cymru ar ôl ei frawd, ymlaen yn y mynyddoedd hyd y mis Mehefin canlynol.[[cite:g05-dwb-dafydd3]] Atgyweiriwyd y castell: yn 1284 talwyd arian am waith ar ei siambrau, a rhwng 1290 a 1292 talodd Robert Belvoir, Siambrlen Gogledd Cymru, am ragor.[[cite:g05-cadw-dolwyddelan]]"])),
            dict(id="today", t=("What stands today", "Yr hyn sy’n sefyll heddiw"), src=["g05-cadw-dolwyddelan", "g30-dwb-wynn", "pl-cadw-dolwyddelan"],
                 p=(["In 1488 Maredudd ab Ieuan ap Robert bought the lease of the castle and made it fit to live in again. About 1500 he bought Gwydir, and when his family moved there the castle was left empty.[[cite:g05-cadw-dolwyddelan,g30-dwb-wynn]]",
                     "Between 1848 and 1850 Lord Willoughby de Eresby of Gwydir restored the keep, repairing it and giving it the battlements it has today.[[cite:g05-cadw-dolwyddelan,ct-coflein-dolwyddelan]] Llywelyn’s rougher stonework below can still be told apart from the later work above.",
                     "Today Cadw looks after it.[[cite:pl-cadw-dolwyddelan]] Climb up to its rock, and you are standing in the castle of Llywelyn the Great."],
                    ["Yn 1488 prynodd Maredudd ab Ieuan ap Robert brydles y castell a’i wneud yn gyfannedd eto. Tua 1500 prynodd Wydir, a phan symudodd ei deulu yno gadawyd y castell yn wag.[[cite:g05-cadw-dolwyddelan,g30-dwb-wynn]]",
                     "Rhwng 1848 a 1850 adferodd yr Arglwydd Willoughby de Eresby o Wydir y gorthwr, gan ei atgyweirio a rhoi iddo’r bylchfuriau sydd arno heddiw.[[cite:g05-cadw-dolwyddelan,ct-coflein-dolwyddelan]] Gellir adnabod gwaith maen garwach Llywelyn islaw o hyd, ar wahân i’r gwaith diweddarach uwchben.",
                     "Cadw sy’n gofalu amdano heddiw.[[cite:pl-cadw-dolwyddelan]] Dringwch i fyny i’w graig, ac rydych yn sefyll yng nghastell Llywelyn Fawr."])),
        ],
        known=(["Known from the ground: the castle on the top of its rocky ridge, two rectangular towers joined by an irregular curtain wall up to 2 metres thick, the rock-cut ditches and banks on the north-east and south-west, the gate in the north-east wall and the postern, the oven in the southern corner, the keep’s basement, its first-floor door with the pit of its drawbridge, its fireplace and the line of its first steep roof; Tomen Castell’s tower below, found in 1962–63.",
                "Known from the records: the castle begun by Llywelyn ab Iorwerth; taken on 18 January 1283; repaired, with a new bridge and mill, between 1283 and 1292; leased by Maredudd ab Ieuan in 1488; restored between 1848 and 1850.",
                "Imagined: the exact size of the towers and the line of the walls, drawn to the proportions of the plan rather than measured; how high the walls stood in 1280 and what the roofs were made of; the sheds, the kitchen and the stable in the ward; the timber stairs and the bridge; the huts by the river; and Tomen Castell, drawn as an old ruin."],
               ["Yn hysbys o’r tir: y castell ar ben ei grib greigiog, dau dŵr petryal wedi’u cysylltu gan lenfur afreolaidd hyd at 2 fetr o drwch, y ffosydd a’r cloddiau yn y graig ar y gogledd-ddwyrain a’r de-orllewin, y porth yn y mur gogledd-ddwyreiniol a’r porth cefn, y popty yn y gornel ddeheuol, islawr y gorthwr, ei ddrws ar y llawr cyntaf a phydew ei bont godi, ei le tân a llinell ei do serth cyntaf; tŵr Tomen Castell islaw, a ganfuwyd yn 1962–63.",
                "Yn hysbys o’r cofnodion: y castell wedi’i ddechrau gan Lywelyn ab Iorwerth; ei gipio ar 18 Ionawr 1283; ei atgyweirio, gyda phont a melin newydd, rhwng 1283 a 1292; ei brydlesu gan Faredudd ab Ieuan yn 1488; ei adfer rhwng 1848 a 1850.",
                "Wedi’i ddychmygu: union faint y tyrau a llinell y muriau, wedi’u tynnu ar gyfrannedd y cynllun yn hytrach na’u mesur; pa mor uchel oedd y muriau yn 1280 ac o beth y gwnaed y toeau; y siediau, y gegin a’r stabl yn y beili; y grisiau pren a’r bont; y cytiau wrth yr afon; a Thomen Castell, wedi’i dynnu’n adfail hen."]),
        ld=dict(name="Dolwyddelan Castle", description="The castle of Llywelyn the Great on its rocky ridge above the Lledr valley in Snowdonia: a keep, a curtain wall and a west tower, cut off by rock-cut ditches, taken by Edward I in January 1283."),
    ),
    dict(
        id="dinefwr", era="medieval", lat=51.8768, lon=-4.0184, year="c. 1250",
        name=("Dinefwr", "Dinefwr"),
        title=("Dinefwr: the seat of the south, a walk-through tour", "Dinefwr: llys y de, taith gerdded"),
        eyebrow=("Walk through it in 3D", "Cerddwch drwyddo mewn 3D"),
        sub=("Ride along the ridge to the chief seat of Deheubarth, pass under the great round keep into the inner ward, and look down the Tywi from its top.",
             "Marchogwch ar hyd y grib at brif lys Deheubarth, ewch heibio i’r gorthwr crwn mawr i’r beili mewnol, ac edrychwch i lawr dyffryn Tywi o’i ben."),
        crumbs=("era-medieval.html", "The age of the princes", "Oes y tywysogion"),
        seo=("Dinefwr Castle: a Walk-Through Tour in 3D · History of Wales",
             "Walk through Dinefwr Castle in 3D as it might have looked about 1250: the royal seat of the south, the round keep of Rhys Gryg, the long passage to the inner gate, the outer ward, the white cattle of the park and the Tywi below."),
        card=("Dinefwr: a Walk-Through Tour", "Dinefwr: Taith Gerdded",
              "Walk into the seat of the Lord Rhys’s line on its crag above the Tywi, and climb the round keep.",
              "Cerddwch i lys llinach yr Arglwydd Rhys ar ei graig uwchben Tywi, a dringwch y gorthwr crwn."),
        more=[("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys"), ("person-rhys-gryg.html", "Rhys Gryg", "Rhys Gryg"),
              ("person-hywel-dda.html", "Hywel Dda", "Hywel Dda"), ("place-dinefwr.html", "Visit Dinefwr", "Ymweld â Dinefwr")],
        stops=[
            dict(id="arrive", t=("The royal seat of the south", "Llys brenhinol y de"), src=["pl-gerald-seats", "pl-dwb-rhys", "ct-am-dinefwr"],
                 p=(["You come along the ridge from the east. Ahead, on its crag above the wide Tywi valley, stands Dinefwr, the chief seat of Deheubarth, the kingdom of the south-west.[[cite:ct-am-dinefwr]]",
                     "Gerald of Wales, writing in the 1190s, named three royal seats of Wales: Dinefwr in the south, Aberffraw in the north and Pengwern in Powys.[[cite:pl-gerald-seats]] Welsh tradition holds Dinefwr to be the ancient capital of the south.[[cite:pl-dwb-rhys,g04-coflein-dinefwr]]",
                     "I show it about 1250, when the castle of the Lord Rhys had been made strong in stone by his sons and grandsons."],
                    ["Rydych yn dod ar hyd y grib o’r dwyrain. O’ch blaen, ar ei graig uwchben dyffryn llydan Tywi, saif Dinefwr, prif lys Deheubarth, teyrnas y de-orllewin.[[cite:ct-am-dinefwr]]",
                     "Yn y 1190au enwodd Gerallt Gymro dri llys brenhinol Cymru: Dinefwr yn y de, Aberffraw yn y gogledd a Phengwern ym Mhowys.[[cite:pl-gerald-seats]] Yn ôl traddodiad Cymru, Dinefwr oedd prifddinas hynafol y de.[[cite:pl-dwb-rhys,g04-coflein-dinefwr]]",
                     "Rwy’n ei ddangos tua 1250, pan oedd meibion ac wyrion yr Arglwydd Rhys wedi gwneud ei gastell yn gadarn mewn carreg."])),
            dict(id="outergate", t=("The bank, the ditch and the outer gate", "Y clawdd, y ffos a’r porth allanol"), src=["ct-am-dinefwr", "ct-castlewales-dinefwr"],
                 p=(["On three open sides the castle was cut off by a deep ditch hewn in the rock. Here at the east end, a bank and ditch closed the outer ward.[[cite:ct-am-dinefwr,ct-castlewales-dinefwr]]",
                     "The way in crossed the ditch on a causeway to the outer gate. I have drawn the gate as a timber tower on the bank, behind a palisade: how it was really built is not known."],
                    ["Ar dair ochr agored roedd y castell wedi’i dorri i ffwrdd gan ffos ddofn wedi’i naddu yn y graig. Yma yn y pen dwyreiniol, roedd clawdd a ffos yn cau’r beili allanol.[[cite:ct-am-dinefwr,ct-castlewales-dinefwr]]",
                     "Croesai’r ffordd i mewn y ffos ar sarn at y porth allanol. Rwyf wedi tynnu’r porth yn dŵr pren ar y clawdd, y tu ôl i balis: ni wyddys sut y’i codwyd mewn gwirionedd."])),
            dict(id="outer", t=("The outer ward", "Y beili allanol"), src=["ct-am-dinefwr", "ct-castlewales-dinefwr"],
                 p=(["The outer ward lay along the ridge in two terraces, an upper and a lower. The lower terrace probably held the working buildings of the castle: stables, a smithy and a bakehouse.[[cite:ct-am-dinefwr]]",
                     "By the later 1100s the two enclosures already stood side by side along the crag.[[cite:ct-castlewales-dinefwr]] Ahead, over the upper terrace, rises the great round keep of the inner ward."],
                    ["Gorweddai’r beili allanol ar hyd y grib mewn dau deras, un uchaf ac un isaf. Ar y teras isaf, yn ôl pob tebyg, roedd adeiladau gwaith y castell: stablau, gefail a becws.[[cite:ct-am-dinefwr]]",
                     "Erbyn diwedd y 1100au roedd y ddau gaeadle eisoes yn sefyll ochr yn ochr ar hyd y graig.[[cite:ct-castlewales-dinefwr]] O’ch blaen, dros y teras uchaf, cwyd gorthwr crwn mawr y beili mewnol."])),
            dict(id="bridge", t=("Over the ditch to the middle gate", "Dros y ffos at y porth canol"), src=["ct-gatehouse-dinefwr", "ct-am-dinefwr"],
                 p=(["Between the two wards a deep ditch was hewn across the top of the ridge.[[cite:ct-gatehouse-dinefwr]] A bridge crosses it to the middle gate.",
                     "Only fragments of the middle gate remain today.[[cite:ct-am-dinefwr]] The bridge, of timber on trestles, is my own picture."],
                    ["Rhwng y ddau feili naddwyd ffos ddofn ar draws pen y grib.[[cite:ct-gatehouse-dinefwr]] Mae pont yn ei chroesi at y porth canol.",
                     "Dim ond darnau o’r porth canol sy’n weddill heddiw.[[cite:ct-am-dinefwr]] Fy narlun i yw’r bont, o bren ar drestlau."])),
            dict(id="passage", t=("The long passage", "Y dramwyfa hir"), src=["ct-am-dinefwr", "ct-castlewales-dinefwr"],
                 p=(["Through the middle gate you are in a long, narrow passage, with a high wall on the side of the cliff, leading to the inner gate.[[cite:ct-am-dinefwr]]",
                     "Above you, all the way, stands the keep. Anyone coming in had to pass beneath it, and the first Welsh gate here may have been built with it.[[cite:ct-castlewales-dinefwr]]",
                     "In the 1280s the English remodelled this way in and built a new gatehouse.[[cite:ct-castlewales-dinefwr]] I show the simpler gate of the Welsh castle before it."],
                    ["Drwy’r porth canol rydych mewn tramwyfa hir a chul, â mur uchel ar ochr y clogwyn, yn arwain at y porth mewnol.[[cite:ct-am-dinefwr]]",
                     "Uwch eich pen, yr holl ffordd, saif y gorthwr. Rhaid oedd i bawb a ddeuai i mewn fynd oddi tano, ac efallai i’r porth Cymreig cyntaf yma gael ei godi gydag ef.[[cite:ct-castlewales-dinefwr]]",
                     "Yn yr 1280au ail-luniodd y Saeson y ffordd hon i mewn a chodi porthdy newydd.[[cite:ct-castlewales-dinefwr]] Rwy’n dangos porth symlach y castell Cymreig o’i flaen."])),
            dict(id="ward", t=("The inner ward", "Y beili mewnol"), src=["ct-gatehouse-dinefwr", "ct-castlewales-dinefwr", "ct-am-dinefwr"],
                 p=(["Inside the inner gate, a high, angular curtain wall closes in the top of the crag.[[cite:ct-gatehouse-dinefwr,ct-am-dinefwr]]",
                     "In 1213 its walls and a tower were strong enough to stand against siege engines.[[cite:ct-castlewales-dinefwr]] In 1216, at Aberdyfi, Llywelyn the Great shared out the lands of the house of Dinefwr among the princes of the south, and Rhys Gryg, son of the Lord Rhys, was given Ystrad Tywi with the ancient royal seat of Dinefwr.[[cite:me-llew-dwb,g05-cadw-dryslwyn]]",
                     "Timber buildings probably stood against the west curtain.[[cite:ct-am-dinefwr]] The kitchen there, the well and the oven are my own picture."],
                    ["Y tu mewn i’r porth mewnol, mae llenfur uchel onglog yn cau pen y graig.[[cite:ct-gatehouse-dinefwr,ct-am-dinefwr]]",
                     "Yn 1213 roedd ei muriau a thŵr yn ddigon cryf i sefyll yn erbyn peiriannau gwarchae.[[cite:ct-castlewales-dinefwr]] Yn 1216, yn Aberdyfi, rhannodd Llywelyn Fawr diroedd tŷ Dinefwr rhwng tywysogion y de, a rhoddwyd Ystrad Tywi i Rys Gryg, mab yr Arglwydd Rhys, ynghyd â hen lys brenhinol Dinefwr.[[cite:me-llew-dwb,g05-cadw-dryslwyn]]",
                     "Yn ôl pob tebyg safai adeiladau pren yn erbyn y llenfur gorllewinol.[[cite:ct-am-dinefwr]] Fy narlun i yw’r gegin yno, y ffynnon a’r popty."])),
            dict(id="keep", t=("The great round keep", "Y gorthwr crwn mawr"), src=["ct-am-dinefwr", "ct-gatehouse-dinefwr", "ct-castlewales-dinefwr"],
                 p=(["The great round keep, about 12 metres across, stands on the east side of the ward.[[cite:ct-gatehouse-dinefwr,ct-am-dinefwr]] Its foot spreads out onto the rock in a battered base, with a heavy roll-moulded string course above it.[[cite:ct-am-dinefwr]]",
                     "There was no door at ground level. You climbed to a door on the first floor, and below, reached only by a trapdoor, was a large dark basement.[[cite:ct-am-dinefwr]]",
                     "It belongs to a family of round towers with Bronllys, Skenfrith, Tretower and Dryslwyn, usually dated to about the 1230s, and may be the work of Rhys Gryg, son of the Lord Rhys, who died in 1234.[[cite:ct-castlewales-dinefwr]] The timber stair is my own picture."],
                    ["Saif y gorthwr crwn mawr, tua 12 metr ar draws, ar ochr ddwyreiniol y beili.[[cite:ct-gatehouse-dinefwr,ct-am-dinefwr]] Mae ei droed yn lledu ar y graig mewn gwaelod goleddol, a chwrs llinyn crwn trwm uwch ei ben.[[cite:ct-am-dinefwr]]",
                     "Nid oedd drws ar lefel y llawr. Dringech at ddrws ar y llawr cyntaf, ac oddi tano, na ellid ei gyrraedd ond drwy ddrws trap, roedd islawr mawr tywyll.[[cite:ct-am-dinefwr]]",
                     "Mae’n perthyn i deulu o dyrau crwn gyda Bronllys, Ynysgynwraidd, Tretŵr a Dryslwyn, a ddyddir fel arfer i tua’r 1230au, a gall mai gwaith Rhys Gryg ydyw, mab yr Arglwydd Rhys, a fu farw yn 1234.[[cite:ct-castlewales-dinefwr]] Fy narlun i yw’r grisiau pren."])),
            dict(id="hall", t=("In the hall", "Yn y neuadd"), src=["ct-castlewales-dinefwr", "ct-laws", "pl-cadw-dinefwr", "pl-dwb-rhys"],
                 p=(["The stone hall whose ruins stand on the north side today is later than this.[[cite:ct-castlewales-dinefwr]] What stood here in 1250 is not known: its buildings may have been of timber or of stone.[[cite:ct-castlewales-dinefwr]] I have built a timber hall on stone footings.",
                     "The Laws of Hywel Dda give every officer of the court a place in the hall: the edling, the heir, facing the king across the fire, the judge of the court by the pillar, the priest and the chief poet beside them, and the household troop at the far end.[[cite:ct-laws]]",
                     "This was the line of the Lord Rhys, under whom Welsh music and poetry flowered, and who held the great gathering of poets and musicians at Cardigan in 1176.[[cite:pl-cadw-dinefwr,pl-dwb-rhys]]"],
                    ["Mae’r neuadd garreg y mae ei hadfeilion ar yr ochr ogleddol heddiw yn ddiweddarach na hyn.[[cite:ct-castlewales-dinefwr]] Ni wyddys beth a safai yma yn 1250: gallai ei adeiladau fod o bren neu o garreg.[[cite:ct-castlewales-dinefwr]] Rwyf wedi codi neuadd bren ar sylfeini carreg.",
                     "Mae Cyfreithiau Hywel Dda yn rhoi lle yn y neuadd i bob swyddog o’r llys: yr edling, yr etifedd, gyferbyn â’r brenin ar draws y tân, ynad llys wrth y golofn, yr offeiriad a’r pencerdd yn eu hymyl, a’r osgordd yn y pen draw.[[cite:ct-laws]]",
                     "Llinach yr Arglwydd Rhys oedd hon, y blodeuodd cerddoriaeth a barddoniaeth Gymraeg dano, ac a gynhaliodd gynulliad mawr y beirdd a’r cerddorion yn Aberteifi yn 1176.[[cite:pl-cadw-dinefwr,pl-dwb-rhys]]"])),
            dict(id="top", t=("From the top of the keep", "O ben y gorthwr"), src=["ct-am-dinefwr", "pl-cadw-dryslwyn", "ct-castlewales-dinefwr"],
                 p=(["From the wall-walk you look out over the wide Tywi valley, the heart of the old kingdom.[[cite:ct-am-dinefwr]] Downstream, to the west, the river runs on towards Dryslwyn, another castle of the kings of Deheubarth.[[cite:pl-cadw-dryslwyn]]",
                     "Below you the crag falls in cliffs to the meadows. Nobody could come at the castle from the south or the west.",
                     "The round top you see on the keep today is a summerhouse of the late 1600s.[[cite:ct-castlewales-dinefwr]] I have drawn a wall-walk and a low roof, as on other round towers of the time."],
                    ["O rodfa’r mur edrychwch dros ddyffryn llydan Tywi, calon yr hen deyrnas.[[cite:ct-am-dinefwr]] I lawr yr afon, tua’r gorllewin, rhed yr afon ymlaen tua Dryslwyn, castell arall brenhinoedd Deheubarth.[[cite:pl-cadw-dryslwyn]]",
                     "Oddi tanoch mae’r graig yn disgyn yn glogwyni at y dolydd. Ni allai neb ymosod ar y castell o’r de nac o’r gorllewin.",
                     "Tŷ haf o ddiwedd y 1600au yw’r pen crwn a welwch ar y gorthwr heddiw.[[cite:ct-castlewales-dinefwr]] Rwyf wedi tynnu rhodfa mur a tho isel, fel ar dyrau crwn eraill y cyfnod."])),
            dict(id="river", t=("Above the Tywi", "Uwchben Tywi"), src=["g30-cadw-dinefwr", "ct-am-dinefwr"],
                 p=(["From the meadows by the Tywi, the castle stands high on its rocky, wooded ridge above the river.[[cite:g30-cadw-dinefwr,ct-am-dinefwr]]",
                     "The valley floor was rich land: hay meadows and grazing, with the river winding through it. Whoever held Dinefwr held the Tywi valley.[[cite:ct-am-dinefwr]]",
                     "The herdsmen’s huts here are my own picture."],
                    ["O’r dolydd wrth afon Tywi, saif y castell yn uchel ar ei grib goediog greigiog uwchben yr afon.[[cite:g30-cadw-dinefwr,ct-am-dinefwr]]",
                     "Roedd llawr y dyffryn yn dir cyfoethog: dolydd gwair a phorfa, a’r afon yn ymdroelli drwyddynt. Pwy bynnag a ddaliai Ddinefwr a ddaliai ddyffryn Tywi.[[cite:ct-am-dinefwr]]",
                     "Fy narlun i yw cytiau’r bugeiliaid yma."])),
            dict(id="park", t=("The white cattle of Dinefwr", "Gwartheg gwynion Dinefwr"), src=["g03-nt-whitepark", "g03-heneb-llandeilo-forts", "ct-am-dinefwr", "ct-gatehouse-dinefwr"],
                 p=(["White Park cattle, probably the most ancient breed native to these islands, have been linked with Dinefwr since the ninth century, and in early times fines were paid to the lords of Dinefwr in these cattle.[[cite:g03-nt-whitepark]] The herd still grazes the park today.",
                     "The Welsh town of Dinefwr may have stood on the flat ground north of the castle; the upper town is first recorded in 1281.[[cite:ct-am-dinefwr,ct-gatehouse-dinefwr]] The houses here are my own picture.",
                     "Long before the castle, the Romans built two forts in what is now the park. They were found by survey and excavation between 2003 and 2007.[[cite:g03-heneb-llandeilo-forts]]"],
                    ["Mae’r Gwartheg Gwynion, y brid hynaf o wartheg brodorol yr ynysoedd hyn yn ôl pob tebyg, wedi’u cysylltu â Dinefwr ers y nawfed ganrif, ac yn y dyddiau cynnar telid dirwyon i arglwyddi Dinefwr yn y gwartheg hyn.[[cite:g03-nt-whitepark]] Mae’r fuches yn pori’r parc o hyd heddiw.",
                     "Efallai fod tref Gymreig Dinefwr yn sefyll ar y tir gwastad i’r gogledd o’r castell; cofnodir y dref uchaf gyntaf yn 1281.[[cite:ct-am-dinefwr,ct-gatehouse-dinefwr]] Fy narlun i yw’r tai yma.",
                     "Ymhell cyn y castell, cododd y Rhufeiniaid ddwy gaer yn yr hyn sy’n barc heddiw. Fe’u canfuwyd drwy arolwg a chloddio rhwng 2003 a 2007.[[cite:g03-heneb-llandeilo-forts]]"])),
            dict(id="today", t=("Dinefwr through the centuries", "Dinefwr drwy’r canrifoedd"), src=["pl-cadw-dinefwr", "g30-cadw-dinefwr", "ct-gatehouse-dinefwr", "g26-dwb-rhys", "g04-coflein-dinefwr", "pl-nt-dinefwr"],
                 p=(["Dinefwr was in English hands from 1287, and the English remodelled it, with a gatehouse on the south and a tower on the north.[[cite:pl-cadw-dinefwr,g30-cadw-dinefwr]] In 1403 Owain Glyndŵr’s army came to win it back and laid siege to it.[[cite:pl-cadw-dinefwr,ct-gatehouse-dinefwr]]",
                     "Sir Rhys ap Thomas, who helped Harri Tudur to the crown in 1485, added to the castle; his grandfather Gruffudd ap Nicolas had leased the lordship of Dinefwr in 1440. In time the castle gave way to Newton House, a little to the north in the park, and by the later 1600s the top of the great round keep had been made into a summerhouse.[[cite:g30-cadw-dinefwr,g26-dwb-rhys,g04-coflein-dinefwr]]",
                     "Today Cadw looks after the castle, and the National Trust the park, Newton House and the white cattle.[[cite:pl-cadw-dinefwr,pl-nt-dinefwr]] From its walls you can still see far along the Tywi, the valley of the kings of the south."],
                    ["Roedd Dinefwr yn nwylo’r Saeson o 1287, ac fe’i hail-luniwyd ganddynt, gyda phorthdy ar y de a thŵr ar y gogledd.[[cite:pl-cadw-dinefwr,g30-cadw-dinefwr]] Yn 1403 daeth byddin Owain Glyndŵr i’w ennill yn ôl a gwarchae arno.[[cite:pl-cadw-dinefwr,ct-gatehouse-dinefwr]]",
                     "Ychwanegodd Syr Rhys ap Thomas, a helpodd Harri Tudur i’r goron yn 1485, at y castell; roedd ei daid Gruffudd ap Nicolas wedi prydlesu arglwyddiaeth Dinefwr yn 1440. Ymhen amser daeth Tŷ Newton, ychydig i’r gogledd yn y parc, yn lle’r castell, ac erbyn diwedd y 1600au roedd pen y gorthwr crwn mawr wedi’i wneud yn dŷ haf.[[cite:g30-cadw-dinefwr,g26-dwb-rhys,g04-coflein-dinefwr]]",
                     "Heddiw mae Cadw yn gofalu am y castell, a’r Ymddiriedolaeth Genedlaethol am y parc, Tŷ Newton a’r gwartheg gwynion.[[cite:pl-cadw-dinefwr,pl-nt-dinefwr]] O’i furiau gallwch weld ymhell ar hyd Tywi o hyd, dyffryn brenhinoedd y de."])),
        ],
        known=(["Known from the ground: the castle on its crag above the Tywi, the two enclosures side by side, the rock-cut ditches on the three open sides, the outer ward on its upper and lower terraces with the bank and ditch round the lower, the middle gate and the long, narrow passage to the inner gate, the high, angular curtain of the inner ward, and the great round keep, about 12 metres across, with its battered base, its string course, its first-floor door and its basement.",
                "Known from the records: Dinefwr named a royal seat by Gerald of Wales; the siege of 1213; the castle held by Llywelyn the Great until 1240; in English hands from 1287; burned in 1316; besieged by Owain Glyndŵr’s army in 1403; the upper town recorded in 1281; Newton House built in 1660.",
                "Imagined: the exact line of the walls, drawn to the proportions of the plan rather than measured; how high the walls and the keep stood in 1250 and how they were roofed; the hall, the kitchen, the stable, the smithy, the bakehouse and the barn; the gates of timber and the bridges; the town’s houses."],
               ["Yn hysbys o’r tir: y castell ar ei graig uwchben Tywi, y ddau gaeadle ochr yn ochr, y ffosydd yn y graig ar y tair ochr agored, y beili allanol ar ei deras uchaf a’i deras isaf a’r clawdd a’r ffos o gylch yr isaf, y porth canol a’r dramwyfa hir a chul at y porth mewnol, llenfur uchel onglog y beili mewnol, a’r gorthwr crwn mawr, tua 12 metr ar draws, â’i waelod goleddol, ei gwrs llinyn, ei ddrws ar y llawr cyntaf a’i islawr.",
                "Yn hysbys o’r cofnodion: Dinefwr wedi’i enwi’n llys brenhinol gan Gerallt Gymro; gwarchae 1213; y castell yn nwylo Llywelyn Fawr hyd 1240; yn nwylo’r Saeson o 1287; ei losgi yn 1316; gwarchae byddin Owain Glyndŵr yn 1403; y dref uchaf wedi’i chofnodi yn 1281; codi Tŷ Newton yn 1660.",
                "Wedi’i ddychmygu: union linell y muriau, wedi’u tynnu ar gyfrannedd y cynllun yn hytrach na’u mesur; pa mor uchel oedd y muriau a’r gorthwr yn 1250 a sut y’u toeid; y neuadd, y gegin, y stabl, yr efail, y becws a’r ysgubor; y pyrth pren a’r pontydd; tai’r dref."]),
        ld=dict(name="Dinefwr Castle", description="The chief seat of the kings of Deheubarth on its crag above the Tywi near Llandeilo: two wards cut off by rock-cut ditches, a long passage to the inner gate and the great round keep of the 1230s."),
    ),
    dict(
        id="aberffraw", era="medieval", lat=53.1919, lon=-4.4645, year="c. 1230",
        name=("Aberffraw", "Aberffraw"),
        title=("Aberffraw: the royal seat of the north", "Aberffraw: llys brenhinol y gogledd"),
        eyebrow=("Walk through it in 3D", "Cerddwch drwyddo mewn 3D"),
        sub=("Cross the Ffraw to the chief court of the kings of Gwynedd on Môn, sit in its hall, visit St Beuno’s church, and look across the water to Eryri.",
             "Croeswch afon Ffraw at brif lys brenhinoedd Gwynedd ym Môn, eisteddwch yn ei neuadd, ymwelwch ag eglwys Beuno, ac edrychwch dros y dŵr at Eryri."),
        crumbs=("era-medieval.html", "The age of the princes", "Oes y tywysogion"),
        seo=("Aberffraw in 3D: the royal court of the kings of Gwynedd · History of Wales",
             "Walk through Aberffraw on Ynys Môn as it might have looked about 1230, when Llywelyn the Great was Prince of Aberffraw and Lord of Snowdon: the court in its ditched enclosure found by excavation, the hall and chamber, St Beuno’s church, the village, the Ffraw and the dunes, and Eryri across the water."),
        card=("Aberffraw in 3D", "Aberffraw mewn 3D",
              "Walk into the chief court of Gwynedd on Môn, where Llywelyn the Great was Prince of Aberffraw.",
              "Cerddwch i brif lys Gwynedd ym Môn, lle’r oedd Llywelyn Fawr yn Dywysog Aberffraw."),
        more=[("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr"), ("legend-branwen.html", "Branwen daughter of Llŷr", "Branwen ferch Llŷr"),
              ("llys-rhosyr.html", "Llys Rhosyr in 3D", "Llys Rhosyr mewn 3D"), ("place-aberffraw.html", "Visit Aberffraw", "Ymweld ag Aberffraw")],
        stops=[
            dict(id="arrive", t=("The royal seat of the north", "Llys brenhinol y gogledd"), src=["pl-gerald-seats", "g10-coflein-aberffraw", "g04-lloyd-titles"],
                 p=(["You cross the Ffraw at the ford. Here on the river Ffraw stands Aberffraw, by tradition the chief seat of the early kings of Gwynedd.[[cite:g10-coflein-aberffraw]]",
                     "Gerald of Wales, writing in the 1190s, named three royal seats of Wales: Dinefwr in the south, Aberffraw in the north and Pengwern in Powys.[[cite:pl-gerald-seats]]",
                     "I show it about 1230. From that year Llywelyn the Great called himself Prince of Aberffraw and Lord of Snowdon: the name of this small place on Môn stood for the whole of Gwynedd.[[cite:g04-lloyd-titles]]"],
                    ["Rydych yn croesi afon Ffraw wrth y rhyd. Yma ar afon Ffraw saif Aberffraw, prif lys brenhinoedd cynnar Gwynedd yn ôl traddodiad.[[cite:g10-coflein-aberffraw]]",
                     "Yn y 1190au enwodd Gerallt Gymro dri llys brenhinol Cymru: Dinefwr yn y de, Aberffraw yn y gogledd a Phengwern ym Mhowys.[[cite:pl-gerald-seats]]",
                     "Rwy’n ei ddangos tua 1230. O’r flwyddyn honno galwai Llywelyn Fawr ei hun yn Dywysog Aberffraw ac Arglwydd Eryri: daeth enw’r lle bychan hwn ym Môn i olygu Gwynedd gyfan.[[cite:g04-lloyd-titles]]"])),
            dict(id="gate", t=("The gate of the court", "Porth y llys"), src=["ct-coflein-aberffraw", "pl-cadw-llysrhosyr"],
                 p=(["No building of the court at Aberffraw has yet been found, and its exact place is not certain.[[cite:ct-coflein-aberffraw]]",
                     "So I have drawn it after Llys Rhosyr, the court of the same princes a few miles to the south-east, the only llys whose remains have been dug and can be seen.[[cite:pl-cadw-llysrhosyr]] Its wall, its gate and its buildings here are my own picture."],
                    ["Nid oes yr un o adeiladau llys Aberffraw wedi’i ganfod eto, ac nid yw ei union le’n sicr.[[cite:ct-coflein-aberffraw]]",
                     "Felly rwyf wedi’i dynnu ar batrwm Llys Rhosyr, llys yr un tywysogion ychydig filltiroedd i’r de-ddwyrain, yr unig lys y cloddiwyd ei olion ac y gellir eu gweld.[[cite:pl-cadw-llysrhosyr]] Fy narlun i yw ei fur, ei borth a’i adeiladau yma."])),
            dict(id="ditch", t=("The ditch the diggers found", "Y ffos a ganfu’r cloddwyr"), src=["ct-coflein-aberffraw", "ct-gatehouse-aberffraw"],
                 p=(["In 1973–74, 1979 and 1987–88 archaeologists dug here in the village. They found part of an enclosure with straight sides and at least one rounded corner. Its ditch had been dug out again at least once, and they followed it for 70 metres, running north-north-east.[[cite:ct-coflein-aberffraw,ct-gatehouse-aberffraw]]",
                     "It was first thought to be a Roman fort. A radiocarbon date puts it somewhere between about AD 27 and 387, but almost nothing Roman was found, so it may be an older native enclosure, used again.[[cite:ct-coflein-aberffraw]]",
                     "This is thought the most likely site of the court of the kings.[[cite:ct-coflein-aberffraw]] I have drawn the court inside it, with the ditch and a bank."],
                    ["Yn 1973–74, 1979 a 1987–88 bu archaeolegwyr yn cloddio yma yn y pentref. Cawsant ran o gaeadle ag ochrau syth ac o leiaf un gornel gron. Roedd ei ffos wedi’i chloddio eto o leiaf unwaith, a buont yn ei dilyn am 70 metr, yn rhedeg tua’r gogledd-gogledd-ddwyrain.[[cite:ct-coflein-aberffraw,ct-gatehouse-aberffraw]]",
                     "Tybiwyd gyntaf mai caer Rufeinig ydoedd. Mae dyddiad radiocarbon yn ei osod rywle rhwng tua 27 a 387 OC, ond ni chafwyd bron ddim byd Rhufeinig, felly gall mai caeadle brodorol hŷn ydyw, wedi’i ddefnyddio eto.[[cite:ct-coflein-aberffraw]]",
                     "Credir mai dyma safle mwyaf tebygol llys y brenhinoedd.[[cite:ct-coflein-aberffraw]] Rwyf wedi tynnu’r llys y tu mewn iddo, gyda’r ffos a chlawdd."])),
            dict(id="court", t=("Inside the court", "Y tu mewn i’r llys"), src=["pl-cadw-llysrhosyr", "ct-laws"],
                 p=(["Inside the wall stand the hall, the prince’s chamber, and round the yard the kitchen, the stable, the store, the brewhouse and the latrine: the buildings of a court as they were found at Llys Rhosyr.[[cite:pl-cadw-llysrhosyr]]",
                     "The court was the centre of the prince’s rule in this part of Môn. The Laws of Hywel Dda name the officers who served it, from the steward and the judge to the groom and the cook.[[cite:ct-laws]]"],
                    ["O fewn y mur saif y neuadd, ystafell y tywysog, ac o gwmpas y buarth y gegin, y stabl, yr ystordy, y bragdy a’r geudy: adeiladau llys fel y’u canfuwyd yn Llys Rhosyr.[[cite:pl-cadw-llysrhosyr]]",
                     "Y llys oedd canolfan rheolaeth y tywysog yn y rhan hon o Fôn. Mae Cyfreithiau Hywel Dda yn enwi’r swyddogion a’i gwasanaethai, o’r distain a’r ynad i’r gwas march a’r cog.[[cite:ct-laws]]"])),
            dict(id="hall", t=("In the hall", "Yn y neuadd"), src=["ct-laws"],
                 p=(["The Laws of Hywel Dda give every officer of the court a place in the hall: the edling, the heir, facing the king across the fire, the judge of the court by the pillar, the priest and the chief poet beside them, and the household troop at the far end.[[cite:ct-laws]]",
                     "Here the prince sat at his table on the dais, with the lady of the court beside him, while a bard played the harp and the fire burned on the hearth in the middle of the floor.",
                     "The size of the hall, its aisle posts and its slate roof are my own picture, after the halls of the princes that have been dug."],
                    ["Mae Cyfreithiau Hywel Dda yn rhoi lle yn y neuadd i bob swyddog o’r llys: yr edling, yr etifedd, gyferbyn â’r brenin ar draws y tân, ynad llys wrth y golofn, yr offeiriad a’r pencerdd yn eu hymyl, a’r osgordd yn y pen draw.[[cite:ct-laws]]",
                     "Yma yr eisteddai’r tywysog wrth ei fwrdd ar y llwyfan, ac arglwyddes y llys wrth ei ochr, tra canai bardd y delyn a llosgai’r tân ar yr aelwyd yng nghanol y llawr.",
                     "Fy narlun i yw maint y neuadd, ei physt a’i tho llechi, ar batrwm neuaddau’r tywysogion a gloddiwyd."])),
            dict(id="ystafell", t=("The prince’s chamber", "Ystafell y tywysog"), src=["ct-laws", "pl-cadw-llysrhosyr"],
                 p=(["Beside the hall stood the ystafell, the chamber, where the prince and his family slept and talked apart from the noise of the hall. The chamberlain was one of the officers of the court.[[cite:ct-laws]]",
                     "At Llys Rhosyr the chamber stood close to the hall.[[cite:pl-cadw-llysrhosyr]] The fire, the bed, the chest and the hangings here are imagined."],
                    ["Wrth ymyl y neuadd safai’r ystafell, lle cysgai’r tywysog a’i deulu a lle siaradent ar wahân i sŵn y neuadd. Roedd y gwas ystafell yn un o swyddogion y llys.[[cite:ct-laws]]",
                     "Yn Llys Rhosyr safai’r ystafell yn agos at y neuadd.[[cite:pl-cadw-llysrhosyr]] Wedi’u dychmygu mae’r tân, y gwely, y gist a’r llenni yma."])),
            dict(id="church", t=("St Beuno’s church", "Eglwys Beuno"), src=["g23-cadw-aberffraw-beuno", "g23-lewis-aberffraw"],
                 p=(["In the village stands the church of St Beuno, whose oldest parts date from the 1100s.[[cite:g23-cadw-aberffraw-beuno]]",
                     "In the west wall is a round arch of the 1100s, set there again, carved with chevrons and a row of animal heads. It came to light during the restorations of 1840, and probably formed the chancel arch of the first church.[[cite:g23-cadw-aberffraw-beuno,g23-lewis-aberffraw]]",
                     "The princes of Aberffraw would have known it new. I have drawn the arch as a west door."],
                    ["Yn y pentref saif eglwys Beuno, y mae ei rhannau hynaf o’r 1100au.[[cite:g23-cadw-aberffraw-beuno]]",
                     "Yn y mur gorllewinol mae bwa crwn o’r 1100au, wedi’i ailosod yno, wedi’i gerfio â siefronau a rhes o bennau anifeiliaid. Daeth i’r golwg wrth adfer yr eglwys yn 1840, ac yn ôl pob tebyg bwa cangell yr eglwys gyntaf ydoedd.[[cite:g23-cadw-aberffraw-beuno,g23-lewis-aberffraw]]",
                     "Byddai tywysogion Aberffraw wedi’i adnabod yn newydd. Rwyf wedi tynnu’r bwa yn ddrws gorllewinol."])),
            dict(id="village", t=("The village of the court", "Pentref y llys"), src=["ct-coflein-aberffraw"],
                 p=(["Round the court lived the people who served it and farmed its land. Two carved stone heads, perhaps of the 1200s, have been found in the village.[[cite:ct-coflein-aberffraw]]",
                     "Their houses, the street and the strips of the open fields are my own picture."],
                    ["O amgylch y llys trigai’r bobl a’i gwasanaethai ac a ffermiai ei dir. Cafwyd dau ben carreg cerfiedig, o’r 1200au efallai, yn y pentref.[[cite:ct-coflein-aberffraw]]",
                     "Fy narlun i yw eu tai, y stryd a lleiniau’r caeau agored."])),
            dict(id="meadow", t=("Branwen’s wedding feast", "Gwledd briodas Branwen"), src=["g01-parker-branwen", "g11-guest-branwen"],
                 p=(["In the Second Branch of the Mabinogi, Bendigeidfran gives his sister Branwen in marriage to Matholwch, king of Ireland, and the wedding feast is held here at Aberffraw.[[cite:g01-parker-branwen,g11-guest-branwen]]",
                     "The feast is held in tents, for no house could ever hold Bendigeidfran. And here Efnysien, angry that he was not asked, maimed the horses of the Irish: the start of the sorrow of the text.[[cite:g01-parker-branwen,g11-guest-branwen]]"],
                    ["Yn Ail Gainc y Mabinogi, mae Bendigeidfran yn rhoi ei chwaer Branwen yn wraig i Fatholwch, brenin Iwerddon, a chynhelir y wledd briodas yma yn Aberffraw.[[cite:g01-parker-branwen,g11-guest-branwen]]",
                     "Cynhelir y wledd mewn pebyll, gan na allai’r un tŷ fyth ddal Bendigeidfran. Ac yma yr anffurfiodd Efnysien, yn ddig na ofynnwyd iddo, feirch y Gwyddyl: dechrau tristwch y chwedl.[[cite:g01-parker-branwen,g11-guest-branwen]]"])),
            dict(id="shore", t=("The dunes and the bay", "Y twyni a’r bae"), src=["g10-coflein-aberffraw", "g30-brut-ithel"],
                 p=(["Below the village the Ffraw runs out through the dunes to the bay. Aberffraw was a busy sea port until the great storm of 1331 changed the coast.[[cite:g10-coflein-aberffraw]]",
                     "The sea brought danger as well as trade, and Aberffraw knew war: the Chronicle of the Princes records that it was laid waste in the year that Rhodri son of Idwal was slain, which it sets in 966.[[cite:g30-brut-ithel]]",
                     "Across the water to the south lie the hills of Llŷn, with Yr Eifl at their head."],
                    ["Islaw’r pentref mae afon Ffraw yn rhedeg allan drwy’r twyni i’r bae. Roedd Aberffraw yn borthladd prysur nes i storm fawr 1331 newid yr arfordir.[[cite:g10-coflein-aberffraw]]",
                     "Deuai perygl yn ogystal â masnach o’r môr, a gwyddai Aberffraw am ryfel: cofnoda Brut y Tywysogion iddi gael ei diffeithio yn y flwyddyn y lladdwyd Rhodri fab Idwal, a esyd yn 966.[[cite:g30-brut-ithel]]",
                     "Dros y dŵr i’r de mae bryniau Llŷn, ac Yr Eifl ar eu pen."])),
            dict(id="eryri", t=("Lord of Snowdon", "Arglwydd Eryri"), src=["g04-lloyd-titles"],
                 p=(["Look east-south-east, across the Ffraw and the low land of Môn, to the mountains of Eryri, with Yr Wyddfa at their heart.",
                     "Llywelyn the Great’s title joined the two: Prince of Aberffraw and Lord of Snowdon.[[cite:g04-lloyd-titles]] Môn, the corn land, fed Gwynedd; the mountains were its fortress."],
                    ["Edrychwch tua’r dwyrain-de-ddwyrain, dros afon Ffraw a thir isel Môn, at fynyddoedd Eryri, a’r Wyddfa yn eu canol.",
                     "Unodd teitl Llywelyn Fawr y ddau: Tywysog Aberffraw ac Arglwydd Eryri.[[cite:g04-lloyd-titles]] Môn, gwlad yr ŷd, a fwydai Wynedd; y mynyddoedd oedd ei chaer."])),
            dict(id="today", t=("What became of the court", "Beth a ddaeth o’r llys"), src=["ct-coflein-aberffraw", "ct-gatehouse-aberffraw"],
                 p=(["After the conquest of 1283 the court fell out of use, and in 1317 it was partly taken down.[[cite:ct-coflein-aberffraw,ct-gatehouse-aberffraw]]",
                     "Its place was forgotten. Digging at the site long called the llys, about 650 metres to the west-south-west, found only remains of the 1700s.[[cite:ct-coflein-aberffraw]]",
                     "Today Aberffraw is a quiet village by the sea. But for four hundred years the kings of Gwynedd took their title from it."],
                    ["Wedi’r goncwest yn 1283 aeth y llys yn segur, ac yn 1317 fe’i tynnwyd i lawr yn rhannol.[[cite:ct-coflein-aberffraw,ct-gatehouse-aberffraw]]",
                     "Anghofiwyd ei le. Wrth gloddio ar y safle a elwid yn hir yn llys, tua 650 metr i’r gorllewin-de-orllewin, ni chafwyd ond olion o’r 1700au.[[cite:ct-coflein-aberffraw]]",
                     "Heddiw mae Aberffraw yn bentref tawel ger y môr. Ond am bedwar can mlynedd cymerodd brenhinoedd Gwynedd eu teitl ohono."])),
        ],
        known=(["Known from the ground: the enclosure with straight sides and a rounded corner, its ditch recut and traced for 70 metres north-north-east, found by excavation in 1973–74, 1979 and 1987–88 and thought the most likely site of the court; St Beuno’s church, with walls and a carved arch of the 1100s.",
                "Known from the records: Aberffraw named a royal seat by Gerald of Wales; Llywelyn the Great’s title, Prince of Aberffraw and Lord of Snowdon, from 1230; the Viking raid of 968; the court taken down in 1317 for Caernarfon Castle.",
                "Imagined: everything inside the enclosure, drawn after Llys Rhosyr: the wall and gate, the hall, the chamber, the kitchen, the stable, the store, the brewhouse and the latrine; the size of the enclosure; the village houses, the street and the fields; the ford. Eryri and Llŷn are drawn as a far skyline at their true bearings, a little higher than they would measure."],
               ["Yn hysbys o’r tir: y caeadle ag ochrau syth a chornel gron, ei ffos wedi’i hailgloddio a’i dilyn am 70 metr tua’r gogledd-gogledd-ddwyrain, a ganfuwyd wrth gloddio yn 1973–74, 1979 a 1987–88 ac y credir mai dyma safle mwyaf tebygol y llys; eglwys Beuno, â muriau a bwa cerfiedig o’r 1100au.",
                "Yn hysbys o’r cofnodion: Aberffraw wedi’i enwi’n llys brenhinol gan Gerallt Gymro; teitl Llywelyn Fawr, Tywysog Aberffraw ac Arglwydd Eryri, o 1230; cyrch y Llychlynwyr yn 968; tynnu’r llys i lawr yn 1317 ar gyfer Castell Caernarfon.",
                "Wedi’i ddychmygu: popeth y tu mewn i’r caeadle, wedi’i dynnu ar batrwm Llys Rhosyr: y mur a’r porth, y neuadd, yr ystafell, y gegin, y stabl, yr ystordy, y bragdy a’r geudy; maint y caeadle; tai’r pentref, y stryd a’r caeau; y rhyd. Mae Eryri a Llŷn wedi’u tynnu’n orwel pell ar eu gwir gyfeiriad, ychydig yn uwch nag y byddent o’u mesur."]),
        ld=dict(name="Aberffraw", description="The chief court of the kings of Gwynedd on Ynys Môn, named a royal seat by Gerald of Wales; its probable site is a ditched enclosure found by excavation in the village; the court was taken down in 1317 for Caernarfon Castle."),
    ),
    dict(
        id="glyndyfrdwy", era="medieval", lat=52.9782, lon=-3.3026, year="1400",
        name=("Glyndyfrdwy", "Glyndyfrdwy"),
        title=("Glyndyfrdwy: where Owain became Prince of Wales", "Glyndyfrdwy: lle daeth Owain yn Dywysog Cymru"),
        eyebrow=("Walk through it in 3D", "Cerddwch drwyddo mewn 3D"),
        sub=("Come down the Dee valley to Owain Glyndŵr’s house in its moat, on the day in September 1400 when his people proclaimed him Prince of Wales.",
             "Dewch i lawr dyffryn Dyfrdwy at dŷ Owain Glyndŵr yn ei ffos, ar y diwrnod ym mis Medi 1400 pan gyhoeddodd ei bobl ef yn Dywysog Cymru."),
        crumbs=("era-medieval.html", "The age of the princes", "Oes y tywysogion"),
        seo=("Glyndyfrdwy: a Walk-Through Tour of Where Owain Glyndŵr Was Proclaimed Prince of Wales · History of Wales",
             "Walk through Glyndyfrdwy in the Dee valley as it might have looked on 16 September 1400, when Owain Glyndŵr was proclaimed Prince of Wales: Owain Glyndŵr’s Mount, the moated platform of his house, the hall, the gathering, the ford, the park and the Dee."),
        card=("Glyndyfrdwy: a Walk-Through Tour", "Glyndyfrdwy: Taith Gerdded",
              "Stand in the Dee valley on 16 September 1400, the day Owain Glyndŵr was proclaimed Prince of Wales.",
              "Safwch yn nyffryn Dyfrdwy ar 16 Medi 1400, y diwrnod y cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru."),
        more=[("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"), ("court-sycharth.html", "Sycharth in 3D", "Sycharth mewn 3D"),
              ("ride-glyndwr.html", "Ride with Glyndŵr, 1400", "Marchogaeth gyda Glyndŵr, 1400"), ("place-caerdrewyn.html", "Caer Drewyn", "Caer Drewyn"), ("court-glyndyfrdwy.html", "Glyndyfrdwy in about 1400, in 3D", "Glyndyfrdwy tua 1400, mewn 3D")],
        stops=[
            dict(id="arrive", t=("Down the Dee valley", "I lawr dyffryn Dyfrdwy"), src=["ct-castlewales-glyn", "ct-coflein-glyn-moat", "gl-owain-dwb", "g19-bradley-sycharth"],
                 p=(["You come down the Dee valley on the old road from Corwen towards Llangollen, the way the A5 runs today. Ahead, on a terrace above the river, is Glyndyfrdwy.[[cite:ct-castlewales-glyn,ct-coflein-glyn-moat]]",
                     "This was one of the two chief houses of Owain ap Gruffudd Fychan. He was the son and heir of Gruffudd Fychan, lord of Glyndyfrdwy and Cynllaith, and his other house was Sycharth, in Cynllaith over the hills to the south-east.[[cite:gl-owain-dwb,g19-bradley-sycharth]]",
                     "I show it on 16 September 1400. On that day, here at his manor of Glyndyfrdwy, Owain was proclaimed Prince of Wales.[[cite:ct-castlewales-glyn]]"],
                    ["Rydych yn dod i lawr dyffryn Dyfrdwy ar yr hen ffordd o Gorwen tua Llangollen, lle mae’r A5 heddiw. O’ch blaen, ar deras uwchben yr afon, mae Glyndyfrdwy.[[cite:ct-castlewales-glyn,ct-coflein-glyn-moat]]",
                     "Dyma un o ddau brif dŷ Owain ap Gruffudd Fychan. Roedd yn fab ac etifedd i Ruffudd Fychan, arglwydd Glyndyfrdwy a Chynllaith, a’i dŷ arall oedd Sycharth, yng Nghynllaith dros y bryniau i’r de-ddwyrain.[[cite:gl-owain-dwb,g19-bradley-sycharth]]",
                     "Rwy’n ei ddangos ar 16 Medi 1400. Y diwrnod hwnnw, yma yn ei faenor yng Nglyndyfrdwy, cyhoeddwyd Owain yn Dywysog Cymru.[[cite:ct-castlewales-glyn]]"])),
            dict(id="gate", t=("The bridge and the gate", "Y bont a’r porth"), src=["ct-castlewales-glyn"],
                 p=(["Cadw’s board at the mound says the manor was defended by a water-filled moat, a palisade and a gate.[[cite:ct-castlewales-glyn]]",
                     "So I have drawn a palisade of oak round the edge of the platform, and a gate with a timber bridge over the moat. Where the gate and the bridge stood is not known: I have put them on the south side, facing the road."],
                    ["Dywed bwrdd Cadw wrth y domen fod y faenor wedi’i hamddiffyn gan ffos o ddŵr, palis a phorth.[[cite:ct-castlewales-glyn]]",
                     "Felly rwyf wedi tynnu palis o dderw o gwmpas ymyl y llwyfan, a phorth â phont bren dros y ffos. Ni wyddys ble safai’r porth a’r bont: rwyf wedi’u rhoi ar yr ochr ddeheuol, yn wynebu’r ffordd."])),
            dict(id="moat", t=("The moat", "Y ffos"), src=["ct-coflein-glyn-moat", "ct-am-glyn", "ct-gatehouse-glyn"],
                 p=(["Across the field, in a fold of the ground, a broad moat runs round a platform. The moat is 10 to 15 metres wide, and up to 22.5 metres on the north-east side, where it still holds water today.[[cite:ct-coflein-glyn-moat]]",
                     "The platform inside is roughly a triangle, about 40 metres from north to south. Its south side runs along the scarp of a terrace. A stream fed the moat from the north-east.[[cite:ct-coflein-glyn-moat,ct-am-glyn]]",
                     "This is held to be the site of Owain’s house.[[cite:ct-am-glyn,ct-gatehouse-glyn]] I have drawn the moat full, as it was meant to be."],
                    ["Ar draws y cae, mewn pant yn y tir, mae ffos lydan yn rhedeg o gwmpas llwyfan. Mae’r ffos rhwng 10 a 15 metr o led, a hyd at 22.5 metr ar yr ochr ogledd-ddwyreiniol, lle mae’n dal dŵr hyd heddiw.[[cite:ct-coflein-glyn-moat]]",
                     "Mae’r llwyfan y tu mewn tua siâp triongl, tua 40 metr o’r gogledd i’r de. Mae ei ochr ddeheuol yn rhedeg ar hyd llethr teras. Bwydai nant y ffos o’r gogledd-ddwyrain.[[cite:ct-coflein-glyn-moat,ct-am-glyn]]",
                     "Credir mai dyma safle tŷ Owain.[[cite:ct-am-glyn,ct-gatehouse-glyn]] Rwyf wedi tynnu’r ffos yn llawn, fel y bwriadwyd iddi fod."])),
            dict(id="hall", t=("Owain’s hall", "Neuadd Owain"), src=["ct-gatehouse-glyn", "ct-williams-pba", "ct-williams-bar"],
                 p=(["No building of the house has been dug, and the Gatehouse record notes that the house may even have stood nearer the mound, with the moat round a garden.[[cite:ct-gatehouse-glyn]]",
                     "So I have drawn it after Sycharth, the house Iolo Goch praised: a timber-framed hall, open to its roof of “couples”, with a chamber wing of two storeys at the upper end, slates on the roofs and glass in the windows.[[cite:ct-williams-pba,ct-williams-bar]]",
                     "Here the steward sat at the high table on the dais, and the harper played by the fire."],
                    ["Nid oes yr un o adeiladau’r tŷ wedi’i gloddio, a noda cofnod Gatehouse y gall fod y tŷ hyd yn oed wedi sefyll yn nes at y domen, a’r ffos o gwmpas gardd.[[cite:ct-gatehouse-glyn]]",
                     "Felly rwyf wedi’i dynnu ar batrwm Sycharth, y tŷ a ganmolodd Iolo Goch: neuadd ffrâm bren, yn agored i’w tho o “gyplau”, ag adain ystafell ddeulawr yn y pen uchaf, llechi ar y toeau a gwydr yn y ffenestri.[[cite:ct-williams-pba,ct-williams-bar]]",
                     "Yma roedd y distain yn eistedd wrth y bwrdd uchel ar y llwyfan, a’r telynor yn canu wrth y tân."])),
            dict(id="proclaim", t=("16 September 1400", "16 Medi 1400"), src=["ct-castlewales-glyn", "ct-nation-llys", "gl-owain-dwb"],
                 p=(["On 16 September 1400 Owain’s people gathered here at his manor and proclaimed him Prince of Wales, and together they resolved to begin the rising.[[cite:ct-castlewales-glyn,ct-nation-llys]]",
                     "One account names fifteen leading men, among them Hywel Cyffin, the Dean, and Gruffudd and Philip Hanmer, the brothers of Owain’s wife Margaret.[[cite:ct-nation-llys]]",
                     "Owain was descended through his father from Madog ap Maredudd, the last king of all Powys, and through his mother from the royal house of Deheubarth.[[cite:gl-owain-dwb]] As prince he bore the banner of the four lions, gold and red. Where exactly they met is not recorded: I have set his banner in the courtyard of the house."],
                    ["Ar 16 Medi 1400 daeth pobl Owain ynghyd yma yn ei faenor a’i gyhoeddi’n Dywysog Cymru, a phenderfynu gyda’i gilydd gychwyn y gwrthryfel.[[cite:ct-castlewales-glyn,ct-nation-llys]]",
                     "Mae un hanes yn enwi pymtheg o wŷr blaenllaw, yn eu plith Hywel Cyffin, y Deon, a Gruffudd a Philip Hanmer, brodyr Marged, gwraig Owain.[[cite:ct-nation-llys]]",
                     "Disgynnai Owain drwy ei dad o Fadog ap Maredudd, brenin olaf Powys gyfan, a thrwy ei fam o dŷ brenhinol Deheubarth.[[cite:gl-owain-dwb]] Fel tywysog dygai faner y pedwar llew, aur a choch. Ni chofnodwyd ble yn union y daethant ynghyd: rwyf wedi gosod ei faner ym muarth y tŷ."])),
            dict(id="ruthin", t=("To Ruthin", "I Ruthun"), src=["gl-owain-dwb", "g19-bradley-1400"],
                 p=(["Then Owain and his kinsmen fell on Ruthin, the town of his neighbour and enemy Lord Grey, on a fair day, and attacks on the other boroughs of the neighbourhood followed.[[cite:gl-owain-dwb,g19-bradley-1400]]",
                     "Ruthin lies over the hills to the north, and the way there crossed the Dee at this ford. Within days the towns of the north-east were in Owain’s hands, and the war for Wales had begun."],
                    ["Yna ymosododd Owain a’i geraint ar Ruthun, tref ei gymydog a’i elyn yr Arglwydd Grey, ar ddiwrnod ffair, a dilynodd ymosodiadau ar fwrdeistrefi eraill y cylch.[[cite:gl-owain-dwb,g19-bradley-1400]]",
                     "Mae Rhuthun dros y bryniau i’r gogledd, ac âi’r ffordd yno ar draws Dyfrdwy wrth y rhyd hon. O fewn dyddiau roedd trefi’r gogledd-ddwyrain yn nwylo Owain, ac roedd y rhyfel dros Gymru wedi dechrau."])),
            dict(id="dee", t=("Owain of the Dee valley", "Owain o ddyffryn Dyfrdwy"), src=["gl-owain-dwb", "g19-bradley-sycharth"],
                 p=(["Dyfrdwy is the Welsh name of the river Dee, and Glyndyfrdwy is its glen.",
                     "From this valley, the lordship of his fathers, Owain took the name by which all Wales knows him: Glyndŵr, from Glyndyfrdwy.[[cite:gl-owain-dwb]]",
                     "Look west, up the valley towards Corwen. The meadows by the river fed the cattle of the lordship, and the wooded slopes gave timber for the house."],
                    ["Dyfrdwy yw enw Cymraeg yr afon, a Glyndyfrdwy yw ei glyn.",
                     "O’r dyffryn hwn, arglwyddiaeth ei dadau, y cymerodd Owain yr enw y mae Cymru gyfan yn ei adnabod wrtho: Glyndŵr, o Lyndyfrdwy.[[cite:gl-owain-dwb]]",
                     "Edrychwch i’r gorllewin, i fyny’r dyffryn tua Chorwen. Porthai dolydd yr afon wartheg yr arglwyddiaeth, a rhoddai’r llethrau coediog bren i’r tŷ."])),
            dict(id="park", t=("The park", "Y parc"), src=["g19-bradley-1403"],
                 p=(["Owain had a park here, a stretch of woodland and pasture closed with a pale, where deer were kept for hunting. We know it from his enemy: in 1403 Prince Henry wrote that he burned “a fine lodge in his park”.[[cite:g19-bradley-1403]]",
                     "Its bounds are not known. I have drawn it on the slope south of the road, with its pale of cleft oak."],
                    ["Roedd gan Owain barc yma, darn o goetir a phorfa wedi’i gau â pheilon, lle cedwid ceirw i’w hela. Fe wyddom amdano gan ei elyn: yn 1403 ysgrifennodd y Tywysog Harri iddo losgi “porthordy hardd yn ei barc”.[[cite:g19-bradley-1403]]",
                     "Ni wyddys ei derfynau. Rwyf wedi’i dynnu ar y llethr i’r de o’r ffordd, â’i beilon o dderw hollt."])),
            dict(id="fire", t=("May 1403", "Mai 1403"), src=["g19-bradley-1403", "ct-coflein-glyn-moat"],
                 p=(["In May 1403 Henry, the English king’s eldest son, came with an army to take Owain. He burned Sycharth, then went straight to “his other place of Glyndyfrdwy” to look for him.[[cite:g19-bradley-1403]]",
                     "Owain was not there. Henry burned the lodge in the park and laid waste all the country around it.[[cite:g19-bradley-1403]] The house in its moat was destroyed in the same year.[[cite:ct-coflein-glyn-moat]]",
                     "Owain was never taken. He fought on for years, and his house in the Dee valley was never rebuilt."],
                    ["Ym mis Mai 1403 daeth Harri, mab hynaf brenin Lloegr, â byddin i ddal Owain. Llosgodd Sycharth, yna aeth yn syth at “ei le arall yng Nglyndyfrdwy” i chwilio amdano.[[cite:g19-bradley-1403]]",
                     "Nid oedd Owain yno. Llosgodd Harri’r porthordy yn y parc a diffeithio’r holl wlad o’i gwmpas.[[cite:g19-bradley-1403]] Dinistriwyd y tŷ yn ei ffos yr un flwyddyn.[[cite:ct-coflein-glyn-moat]]",
                     "Ni ddaliwyd Owain erioed. Ymladdodd ymlaen am flynyddoedd, ac ni chodwyd ei dŷ yn nyffryn Dyfrdwy byth eto."])),
            dict(id="today", t=("Glyndyfrdwy today", "Glyndyfrdwy heddiw"), src=["ct-castlewales-glyn", "ct-am-glyn"],
                 p=(["Today the mound stands in a field beside the A5, between Corwen and Llangollen, with a small lay-by across the road and a stile to reach it. Cadw’s board tells its story.[[cite:ct-castlewales-glyn]]",
                     "The moat lies across the same field, out of sight of the road, still wet on its north-east side. Both are scheduled monuments.[[cite:ct-castlewales-glyn,ct-am-glyn]]",
                     "Every year on 16 September, Owain Glyndŵr Day, people across Wales remember what began here."],
                    ["Heddiw saif y domen mewn cae wrth ymyl yr A5, rhwng Corwen a Llangollen, â chilfan fach dros y ffordd a sticil i’w chyrraedd. Mae bwrdd Cadw yn adrodd ei hanes.[[cite:ct-castlewales-glyn]]",
                     "Mae’r ffos ar draws yr un cae, o’r golwg o’r ffordd, yn wlyb o hyd ar ei hochr ogledd-ddwyreiniol. Mae’r ddwy’n henebion cofrestredig.[[cite:ct-castlewales-glyn,ct-am-glyn]]",
                     "Bob blwyddyn ar 16 Medi, Diwrnod Owain Glyndŵr, mae pobl ledled Cymru’n cofio’r hyn a ddechreuodd yma."])),
            dict(id="mound", t=("Owain Glyndŵr’s Mount", "Mwnt Owain Glyndŵr"), src=["ct-coflein-glyn-mount", "ct-castlewales-glyn", "ct-am-glyn"],
                 p=(["Beside the road stands a great round mound of earth. It is 36 metres across and 6.5 metres high, with a level top 12 metres across, on a hillock above the river cliff of the Dee.[[cite:ct-coflein-glyn-mount]]",
                     "It is a motte, the mound of an early castle, thought to have been raised in the 1100s to command the road along the valley. A shallow ditch runs round its west and south-west sides, towards the road. No bailey has ever been found.[[cite:ct-castlewales-glyn,ct-coflein-glyn-mount]]",
                     "It has always been called Owain Glyndŵr’s Mount, and it was the old castle of his forefathers, the lords of this valley.[[cite:ct-coflein-glyn-mount,ct-am-glyn]]"],
                    ["Wrth ymyl y ffordd saif tomen fawr gron o bridd. Mae’n 36 metr ar draws a 6.5 metr o uchder, â chopa gwastad 12 metr ar draws, ar fryncyn uwchben clogwyn afon Dyfrdwy.[[cite:ct-coflein-glyn-mount]]",
                     "Mwnt yw hi, tomen castell cynnar, a godwyd yn y 1100au yn ôl y gred i reoli’r ffordd ar hyd y dyffryn. Mae ffos fas yn rhedeg o gwmpas ei hochrau gorllewinol a de-orllewinol, tua’r ffordd. Ni chafwyd beili erioed.[[cite:ct-castlewales-glyn,ct-coflein-glyn-mount]]",
                     "Fe’i gelwir erioed yn Fwnt Owain Glyndŵr, a hi oedd hen gastell ei hynafiaid, arglwyddi’r dyffryn hwn.[[cite:ct-coflein-glyn-mount,ct-am-glyn]]"])),
            dict(id="top", t=("On top of the mound", "Ar ben y domen"), src=["ct-castlewales-glyn", "ct-coflein-glyn-mount"],
                 p=(["From the top you see why it was built here. The whole valley lies open, east towards Llangollen and west towards Corwen, and nothing could pass along the road below unseen.[[cite:ct-castlewales-glyn]]",
                     "By Owain’s day the mound was already old, and his house stood in its moat a short walk to the east.[[cite:ct-coflein-glyn-mount]] From up here a watchman could see anyone coming along the valley."],
                    ["O’r copa fe welwch pam y’i codwyd yma. Mae’r dyffryn i gyd yn agored, tua’r dwyrain at Langollen ac i’r gorllewin at Gorwen, ac ni allai dim fynd heibio ar hyd y ffordd islaw heb ei weld.[[cite:ct-castlewales-glyn]]",
                     "Erbyn dyddiau Owain roedd y domen eisoes yn hen, a’i dŷ’n sefyll yn ei ffos daith fer i’r dwyrain.[[cite:ct-coflein-glyn-mount]] O’r fan hon gallai gwyliwr weld unrhyw un yn dod ar hyd y dyffryn."])),
        ],
        known=(["Known from the ground: the motte, 36 metres across and 6.5 metres high with a level top 12 metres across and a shallow ditch on its west and south-west sides; about 200 metres to the east, the wet moat 10 to 15 metres wide, up to 22.5 metres on the north-east, round a roughly triangular platform about 40 metres north to south, held to be the site of Owain’s house.",
                "Known from the records: Owain’s inheritance of Glyndyfrdwy before 1370; his proclamation as Prince of Wales on 16 September 1400, with his eldest son, his brothers-in-law and the Dean of St Asaph; the attack on Ruthin on 18 September; Prince Henry’s letter of May 1403 on burning the lodge in the park and the country round; the house destroyed in 1403.",
                "Imagined: every building on the platform, drawn after Sycharth; the palisade, the gate and the bridge, and where they stood; the bounds of the park; the course of the Dee in its meadows, drawn from the shape of the land; the tenants’ houses, the ford and the banner. The real land of the valley is shown, from survey heights."],
               ["Yn hysbys o’r tir: y domen, 36 metr ar draws a 6.5 metr o uchder â chopa gwastad 12 metr ar draws a ffos fas ar ei hochrau gorllewinol a de-orllewinol; tua 200 metr i’r dwyrain, y ffos wlyb 10 i 15 metr o led, hyd at 22.5 metr ar y gogledd-ddwyrain, o gwmpas llwyfan tua thrionglog tua 40 metr o’r gogledd i’r de, y credir mai dyma safle tŷ Owain.",
                "Yn hysbys o’r cofnodion: Owain yn etifeddu Glyndyfrdwy cyn 1370; ei gyhoeddi’n Dywysog Cymru ar 16 Medi 1400, gyda’i fab hynaf, ei frodyr yng nghyfraith a Deon Llanelwy; yr ymosodiad ar Ruthun ar 18 Medi; llythyr y Tywysog Harri ym Mai 1403 am losgi’r porthordy yn y parc a’r wlad o gwmpas; dinistrio’r tŷ yn 1403.",
                "Wedi’i ddychmygu: pob adeilad ar y llwyfan, wedi’i dynnu ar batrwm Sycharth; y palis, y porth a’r bont, a ble y safent; terfynau’r parc; cwrs Dyfrdwy yn ei dolydd, wedi’i dynnu o siâp y tir; tai’r deiliaid, y rhyd a’r faner. Dangosir tir go iawn y dyffryn, o uchderau arolwg."]),
        ld=dict(name="Glyndyfrdwy", description="Owain Glyndŵr’s manor in the Dee valley, where he was proclaimed Prince of Wales on 16 September 1400: a 12th-century motte, Owain Glyndŵr’s Mount, and the moated platform of his house, burned in 1403."),
    ),
]

BY_ID = {c["id"]: c for c in COURTS}
# Ifan's own Dinefwr model (src/recon3d.py) took /en/3d/dinefwr on 25 Nov 2026; he kept the older tour too, at its own
# address /en/3d/dinefwr-tour, in a group "Walk-Through Tours" at the foot of Wales in 3D (group "tour").
TOUR_IDS = ("dinefwr",)
PAGE_OF = {"dinefwr": "court-dinefwr-tour.html", "sycharth": "court-sycharth-tour.html",  # Ifan's Sycharth model took /en/3d/sycharth too (25 Nov)
           "glyndyfrdwy": "court-glyndyfrdwy-tour.html"}  # and his Glyndyfrdwy model /en/3d/glyndyfrdwy (27 Nov 2026)
# When one of Ifan's own models replaces a tour, the old tour comes off the site (Ifan, 27 Nov 2026); its data stays here,
# and its old addresses forward to his model (src/static/_redirects).
RETIRED = ("dinefwr", "sycharth", "glyndyfrdwy", "aber", "dolwyddelan", "aberffraw")  # Dolwyddelan, Aberffraw (and Llys Rhosyr, src/llys.py) taken off 17 Dec 2026: Ifan is making his own 3D of them
# (aber: Ifan’s own Garth Celyn model took court-aber.html, 30 Nov 2026)
LIVE = [c for c in COURTS if c["id"] not in RETIRED]


def pname(cid):
    """The page a tour is built as (court-<id>.html, unless PAGE_OF gives another)."""
    return PAGE_OF.get(cid, f"court-{cid}.html")
# Measures the 3D toolbar, which wraps onto two rows on a narrow phone, so the restore button and text box sit below it
# (whole-site audit, 16 Dec 2026, M01): sets --llbar-b on the stage to the bar's bottom edge.
BAR_JS = ("<script>(function(){var s=document.getElementById('ll-stage');if(!s||!window.ResizeObserver)return;"
          "function f(){var b=s.querySelector('.ll-bar');if(!b||!b.offsetHeight)return;var t=s.getBoundingClientRect().top,m=0;"
          "[b].concat([].slice.call(s.querySelectorAll('.ll-vol'))).forEach(function(e){var r=e.getBoundingClientRect();if(r.height)m=Math.max(m,r.bottom-t);});"
          "var v=Math.round(m)+'px';if(s.style.getPropertyValue('--llbar-b')!==v)s.style.setProperty('--llbar-b',v);}"
          "var ro=new ResizeObserver(f);new MutationObserver(function(){var b=s.querySelector('.ll-bar');if(b&&!b._hw){b._hw=1;ro.observe(b);}f();})"
          ".observe(s,{childList:true,subtree:true,attributes:true,attributeFilter:['class','hidden']});})();</script>\n")
POEM_COURTS = {"sycharth", "glyndyfrdwy"}   # the courts whose 3D draws on a poem (Iolo Goch's Sycharth); the rest: excavation and records
CASTLE_IDS = ("dolwyddelan", "dinefwr")  # stone castles: shown with the castles in 3D on courts.html (Ifan, 24 Nov 2026)
MOUND_IDS = ()   # Sycharth and Glyndyfrdwy were a "Courts on a Mound" group for a while; Ifan put them back with the princes' courts (24 Nov 2026)


GROUP_MORE = {"castle": ("More castles in 3D", "Rhagor o gestyll mewn 3D"), "tour": ("More castles in 3D", "Rhagor o gestyll mewn 3D"), "mound": ("More courts on a mound in 3D", "Rhagor o lysoedd ar domen mewn 3D"),
              "court": ("More courts in 3D", "Rhagor o lysoedd mewn 3D")}


def group(cid):
    """'castle', 'mound' or 'court': which group of Wales in 3D (courts.html) a tour belongs to."""
    return "tour" if cid in TOUR_IDS else "castle" if cid in CASTLE_IDS else "mound" if cid in MOUND_IDS else "court"

UI = dict(
    drag=("Drag to look all round you", "Llusgwch i edrych o’ch cwmpas"),
    canvas=("A 3D picture of {name}. The stops below tell the same story in words.", "Llun 3D o {name}. Mae’r arosfannau isod yn adrodd yr un hanes mewn geiriau."),
    tour=("Next stop", "Yr arhosfan nesaf"), next=("Next", "Nesaf"), prev=("Back", "Yn ôl"), again=("Back to the start", "Yn ôl i’r dechrau"),
    close=("Close", "Cau"), hide=("Hide", "Cuddio"), show=("Show text", "Dangos y testun"), move=("Drag to move", "Llusgwch i’w symud"), fs=("Full screen", "Sgrin lawn"), soundOn=("Sound on", "Sain ymlaen"), soundOff=("Sound off", "Diffodd y sain"), vol=("Volume", "Lefel y sain"), stop=("Stop {n} of {of}", "Arhosfan {n} o {of}"), src=("Sources", "Ffynonellau"),
    help=("Walk with W A S D or the arrow keys. Drag to look around. Click a gold marker to go to it.",
          "Cerddwch gyda W A S D neu’r bysellau saeth. Llusgwch i edrych o gwmpas. Cliciwch ar nod aur i fynd ato."),
    helpTouch=("Walk with the circle. Drag to look around. Tap a gold marker to go to it.",
               "Cerddwch gyda’r cylch. Llusgwch i edrych o gwmpas. Tapiwch nod aur i fynd ato."),
)

# The start screen: "Enter the court" loads the 3D. "See it in pictures" (and every device that cannot or should not
# draw 3D: no WebGL, data saver, a slow connection, 1 GB of memory or less) shows the still pictures made from the 3D
# (src/static/court/<id>-<stop>.webp, made by tools/court_stills.js) with the same words, one stop at a time.
START_JS = """addEventListener("DOMContentLoaded",function(){var s=document.getElementById("ll-stage"),b=document.getElementById("ll-go"),pb=document.getElementById("ll-pics");if(!s||!b)return;
var cy=document.documentElement.lang==="cy",T=function(p){return cy?p[1]:p[0]},ok=false;try{var c=document.createElement("canvas");ok=!!(window.WebGLRenderingContext&&(c.getContext("webgl2")||c.getContext("webgl")))}catch(e){}
var n=navigator.connection||{},slow=n.saveData||/(^|-)(2g|3g)$/.test(n.effectiveType||"")||(navigator.deviceMemory&&navigator.deviceMemory<=1);
function esc(t){return t.replace(/[&<>]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;"}[c]})}
function pano(cv){var gl=cv.getContext("webgl");if(!gl)return null;function sh(t,src){var o=gl.createShader(t);gl.shaderSource(o,src);gl.compileShader(o);return o}
var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,"attribute vec2 p;varying vec2 v;void main(){v=p;gl_Position=vec4(p,0.,1.);}"));
gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,"precision highp float;varying vec2 v;uniform sampler2D t;uniform float yw,pt,f,a;void main(){vec3 d=normalize(vec3(v.x*a*f,v.y*f,-1.));float c=cos(pt),s=sin(pt);d=vec3(d.x,d.y*c-d.z*s,d.y*s+d.z*c);c=cos(yw);s=sin(yw);d=vec3(d.x*c-d.z*s,d.y,d.x*s+d.z*c);gl_FragColor=texture2D(t,vec2(.5+atan(d.x,-d.z)/6.2831853,.5+asin(clamp(d.y,-1.,1.))/3.1415927));}"));
gl.linkProgram(pr);gl.useProgram(pr);var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
var lp=gl.getAttribLocation(pr,"p");gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);var tx=gl.createTexture(),U=function(n){return gl.getUniformLocation(pr,n)};
var V={yw:0,pt:0,fov:75,ok:false},raf=0;function draw(){raf=0;var w=cv.clientWidth*(devicePixelRatio||1),h=cv.clientHeight*(devicePixelRatio||1);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}gl.viewport(0,0,cv.width,cv.height);
if(!V.ok)return;gl.uniform1f(U("yw"),V.yw);gl.uniform1f(U("pt"),V.pt);gl.uniform1f(U("f"),Math.tan(V.fov*Math.PI/360));gl.uniform1f(U("a"),cv.width/Math.max(1,cv.height));gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
function ask(){if(!raf)raf=requestAnimationFrame(draw)}var dn=null;cv.addEventListener("pointerdown",function(e){dn=[e.clientX,e.clientY,V.yw,V.pt];cv.setPointerCapture(e.pointerId)});
cv.addEventListener("pointermove",function(e){if(!dn)return;var k=V.fov/cv.clientHeight*Math.PI/180;V.yw=dn[2]-(e.clientX-dn[0])*k;V.pt=Math.max(-1.4,Math.min(1.4,dn[3]+(e.clientY-dn[1])*k));ask()});
cv.addEventListener("pointerup",function(){dn=null});var lm=document.createElement("p");lm.className="ll-load";lm.textContent=cy?"Wrthi’n llwytho…":"Loading…";cv.after(lm);if(window.ResizeObserver)new ResizeObserver(ask).observe(cv);cv.addEventListener("wheel",function(e){e.preventDefault();V.fov=Math.max(35,Math.min(100,V.fov+e.deltaY*.05));ask()},{passive:false});addEventListener("resize",ask);
var cur="",tries=0,R={load:function(src,again){cur=src;if(!again)tries=0;V.ok=false;lm.hidden=false;ask();var im=new Image();im.onerror=function(){if(src===cur&&tries++<2)setTimeout(function(){pv_retry(src)},800)};function pv_retry(u){if(u===cur)P.load(u+(u.indexOf("?")<0?"?":"&")+"r="+tries,true)}im.onload=function(){if(src!==cur)return;var mx=gl.getParameter(gl.MAX_TEXTURE_SIZE)||4096,sr=im;if(im.width>mx){var c2=document.createElement("canvas");c2.width=mx;c2.height=mx/2;c2.getContext("2d").drawImage(im,0,0,mx,mx/2);sr=c2}gl.bindTexture(gl.TEXTURE_2D,tx);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,sr);lm.hidden=true;
gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);V.ok=true;ask();setTimeout(ask,300)};im.src=src;V.yw=0;V.pt=0;V.fov=75}};var P=R;return P}
function pics(real){var i=0,st=LLYS.stops,box=document.createElement("div");box.className="ll-ui ll-stills"+(real?" ll-real":"");
box.innerHTML=(real?'<canvas class="ll-still ll-pano"></canvas><p class="ll-drag">'+T(LLYS.ui.drag)+'</p>':'<img class="ll-still" alt="">')+'<div class="ll-panel"><p class="ll-n"></p><h2 tabindex="-1"></h2><div class="ll-txt"></div><p class="ll-src"></p><div class="ll-btns"><button type="button" class="btn" data-k="prev">← '+T(LLYS.ui.prev)+'</button><button type="button" class="btn solid" data-k="next">'+T(LLYS.ui.next)+' →</button></div></div>';
s.appendChild(box);s.classList.add("ready","pics");var im=box.querySelector("img"),pv=real&&pano(box.querySelector("canvas"));
function show(k){i=(k+st.length)%st.length;var q=st[i];if(pv)pv.load("court/pano/"+LLYS.id+"-"+q.id+".webp"+(q.pv?"?v="+q.pv:""));else{im.src="court/"+LLYS.id+"-"+q.id+".webp"+(q.v?"?v="+q.v:"");im.alt=T(q.t)}box.querySelector(".ll-n").textContent=T(LLYS.ui.stop).replace("{n}",i+1).replace("{of}",st.length);
box.querySelector("h2").textContent=T(q.t);box.querySelector(".ll-txt").innerHTML=T(q.p).map(function(p){return"<p>"+esc(p)+"</p>"}).join("");
box.querySelector(".ll-src").textContent=q.src?T(LLYS.ui.src)+": "+T(q.src).join(" · "):"";box.querySelector('[data-k="prev"]').disabled=i===0;box.querySelector('[data-k="next"]').textContent=(i===st.length-1?T(LLYS.ui.again):T(LLYS.ui.next))+" →"}
box.addEventListener("click",function(e){var t=e.target.closest("button");if(!t)return;show(i+(t.dataset.k==="prev"?-1:1));box.querySelector("h2").focus({preventScroll:true})});show(0)}
pb.onclick=function(){pics(false)};var rb=document.getElementById("ll-real");if(rb)rb.onclick=function(){pics(true)};if(!ok){s.classList.add("fail");pics(false);return}if(slow)s.classList.add("slow");
b.onclick=function(){b.disabled=true;b.textContent=cy?"Wrthi’n llwytho…":"Loading…";s.classList.add("on");LLYS.cy=cy;import("__JS__").then(function(m){m.start(s,LLYS)}).catch(function(){s.classList.add("fail");pics(false)})}})"""


def setup(build_globals):
    g.update(build_globals)


def games(grp=None):
    """Rows for TOURS in build.py (courts.html, under Map), one per court. grp="castle", "mound" or "court" gives only
    that group (see group()), None all of them."""
    return [(pname(c["id"]), "llys", c["card"][0], c["card"][1], c["card"][2], c["card"][3], "Explore in 3D", "Crwydro mewn 3D", c["era"]) for c in LIVE
            if grp is None or group(c["id"]) == grp]


def _src_name(k, cy):
    s = g["CITE"].S.get(k) if g.get("CITE") else None
    if not s:
        return k
    return s["short"][1 if cy else 0]


def _has_pano(cid):
    """True when every stop of the court has its 360° picture rendered in Blender (src/static/court/pano/<id>-<stop>.webp)."""
    c = BY_ID[cid]
    return all(os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "court", "pano", f"{cid}-{st['id']}.webp")) for st in c["stops"])


def _pano_v(cid, sid):
    try:
        return g["_static_fp"](f"court/pano/{cid}-{sid}.webp")
    except OSError:
        return ""


def _still_v(cid, sid):
    """The still picture's fingerprint, for its ?v= number: pictures are kept by browsers for 30 days, so a new picture
    under the same name would not be seen without it."""
    try:
        return g["_static_fp"](f"court/{cid}-{sid}.webp")
    except OSError:
        return ""


def page(c):
    import placename_rule as PLN
    bi, section, hero, SITE, e = g["bi"], g["section"], g["hero"], g["SITE"], g["e"]
    cid = c["id"]
    what = ("castle", "castell") if cid in CASTLE_IDS else ("court", "llys")   # Dolwyddelan is a castle (whole-site audit, 16 Dec 2026, item 48)
    top = hero(c["era"], f'<a href="index.html">{SITE}</a> / <a href="map.html">{bi("Places and Kingdoms", "Lleoedd a Theyrnasoedd")}</a> / <a href="courts.html">{bi("Wales in 3D", "Cymru mewn 3D")}</a>', "book",
               c["eyebrow"][0], c["eyebrow"][1], c["title"][0], c["title"][1], c["sub"][0], c["sub"][1], art="castle")
    stage = (f'<div class="ll-stage ct" id="ll-stage"><img class="ll-poster" src="court/{cid}-poster.webp?v={_still_v(cid, "poster")}" alt="" width="1200" height="675" loading="lazy" decoding="async">'
             f'<div class="ll-start"><p>{bi(f"The {what[0]} is drawn on your device, so it takes a moment to load. On a slow connection, look at it in pictures instead.", f"Caiff y {what[1]} ei dynnu ar eich dyfais, felly mae’n cymryd eiliad i lwytho. Ar gysylltiad araf, edrychwch arno mewn lluniau yn lle hynny.")}</p>'
             f'<p class="ll-gos"><button type="button" class="btn solid ll-go" id="ll-go">{bi(f"Enter the {what[0]}", f"Mynd i mewn i’r {what[1]}")} →</button> '
             + (f'<button type="button" class="btn solid ll-real" id="ll-real">{bi("See it as in real life (360°)", "Ei weld fel mewn bywyd go iawn (360°)")}</button> ' if _has_pano(cid) else '')
             + f'<button type="button" class="btn ll-pics" id="ll-pics">{bi("See it in pictures", "Ei weld mewn lluniau")}</button>'
             + '</p></div>'
             f'<p class="ll-fail-msg">{bi("Your browser cannot show 3D here, so here it is in pictures.", "Ni all eich porwr ddangos 3D yma, felly dyma fe mewn lluniau.")}</p></div>'
             + (f'<p class="muted ll-note">{bi("Pictures drawn in 3D on this site, from the excavation, the records and the poem. See below for what is known and what I have imagined.", "Lluniau 3D a dynnwyd ar y wefan hon, o’r cloddio, y cofnodion a’r gerdd. Gweler isod yr hyn sy’n hysbys a’r hyn a ddychmygais.")}</p>' if cid in POEM_COURTS else
              f'<p class="muted ll-note">{bi("These 3D pictures draw on archaeological evidence and the records. See below for what is known and what I have imagined.", "Mae’r lluniau 3D hyn yn seiliedig ar dystiolaeth archaeolegol a’r cofnodion. Gweler isod yr hyn sy’n hysbys a’r hyn a ddychmygais.")}</p>'))
    words = "".join(f'<li id="stop-{s["id"]}"><h3>{bi(*s["t"])}</h3>' + "".join(f"<p>{bi(a, b)}</p>" for a, b in zip(*s["p"])) + "</li>" for s in c["stops"])
    known = "".join(f"<li>{bi(a, b)}</li>" for a, b in zip(*c["known"]))
    keys = []
    for s in c["stops"]:
        for k in s["src"]:
            if k not in keys:
                keys.append(k)
    S = g["CITE"].S
    srcs = "".join(
        f'<li><a href="{e(S[k]["url"])}" target="_blank" rel="noopener"><cite>{e(S[k]["t"])}</cite> ↗</a>, {bi(*S[k]["by"])}. {bi(*S[k]["note"])}</li>' if S[k].get("url")
        else f'<li><cite>{e(S[k]["t"])}</cite>, {bi(*S[k]["by"])}. {bi(*S[k]["note"])}</li>' for k in keys if k in S)
    more = '<p class="more-row">' + " ".join(f'<a class="btn" href="{h}">{bi(a, b)} →</a>' for h, a, b in c["more"]) + "</p>"
    # Each tour sits in its group: castles (with Harlech), courts on a mound, or the princes' courts (Ifan, 24 Nov 2026)
    grp = group(cid)
    mine = [(pname(o["id"]), o["card"][0], o["card"][1]) for o in LIVE if group(o["id"]) == grp]
    if grp == "tour":  # the walk-through tours come after the castles, one after another
        mine = [(pname(o["id"]), o["card"][0], o["card"][1]) for o in LIVE if group(o["id"]) == "castle"] + mine
    if grp in ("castle", "tour"):
        R3D = g.get("R3D")
        chain = ([(f"court-{r['id']}.html", r["title"][0].split(", c. ")[0].split(" in about")[0] + " in 3D", r["title"][1].split(" tua")[0] + " mewn 3D") for r in R3D.ready("castle")] if R3D else []) + mine
    elif grp == "court":
        chain = [("llys-rhosyr.html", "Llys Rhosyr in 3D", "Llys Rhosyr mewn 3D")] + mine
    else:
        chain = mine
    here = pname(cid)
    other = '<p class="more-row">' + " ".join(f'<a class="btn" href="{h}">{bi(a, b)} →</a>' for h, a, b in chain if h != here) + "</p>"
    k = [h for h, a, b in chain].index(here)   # the courts (or the castles) in order, one after another (outside review, 24 Nov 2026)
    pv, nx = chain[k - 1], chain[(k + 1) % len(chain)]
    pager = (f'<div class="pager"><a class="btn" href="{pv[0]}">← {bi(pv[1], pv[2])}</a>'
             f'<a class="btn solid" href="{nx[0]}">{bi(nx[1], nx[2])} →</a></div>')
    n = len(c["stops"])
    main = (top + f'<section class="game-sec"><div class="wrap">{stage}</div></section>'
            + section(f'<ol class="ll-stops">{words}</ol>{more}', f"The {n} stops", f"Y {n} arhosfan")
            + section(f'<ul class="ct-known">{known}</ul>', "What is known, and what I have imagined", "Yr hyn sy’n hysbys, a’r hyn a ddychmygais")
            + section(f'<ol class="ct-srcs">{srcs}</ol>', "How we know", "Sut y gwyddom")
            + section(other, *GROUP_MORE[grp])
            + section(pager))
    data = dict(name=list(c["name"]),
                stops=[dict(id=s["id"], v=_still_v(cid, s["id"]), pv=_pano_v(cid, s["id"]), t=list(s["t"]), p=[[PLN.fix_text(_plain(x)) for x in s["p"][0]], [_plain(x) for x in s["p"][1]]],   # the printed English place names in the live walk too (audit, 16 Dec 2026, item 49)
                            src=[[_src_name(k, False) for k in s["src"]], [_src_name(k, True) for k in s["src"]]]) for s in c["stops"]],
                ui={k: [v[0].replace("{name}", c["name"][0]), v[1].replace("{name}", c["name"][1])] for k, v in UI.items()})
    v = g["_static_fp"](f"court-{cid}.js")
    extra = (f'<script>var LLYS={json.dumps(data, ensure_ascii=False, separators=(",", ":"))};LLYS.id="{cid}";</script>\n' + BAR_JS
             + '<script>' + START_JS.replace("__JS__", f"./court-{cid}.js?v={v}") + '</script>\n')
    ld = {"@context": "https://schema.org", "@type": "LandmarksOrHistoricalBuildings", "name": c["ld"]["name"], "description": c["ld"]["description"],
          "geo": {"@type": "GeoCoordinates", "latitude": c["lat"], "longitude": c["lon"]}}
    return g["page"](pname(cid), c["seo"][0], c["seo"][1], main, era=c["era"], ld=ld, active="map.html", track=f"game:court-{cid}", extra=extra)


def pages():
    return {pname(c["id"]): page(c) for c in LIVE}


CSS = """
.ct .ll-bar { right: 11rem }
.ct .ll-panel { max-height: calc(100% - 9.6rem) }
@media (pointer: coarse) and (min-width: 701px) { .ct .ll-panel { top: 8.8rem; max-height: calc(100% - 9.6rem) } .ct .ll-tab { top: 8.8rem } }
@media (max-width: 700px) { .ct .ll-bar { right: .7rem; flex-wrap: wrap; gap: .35rem } .ct .ll-bar .btn { padding: .38rem .62rem; font-size: .8rem; white-space: nowrap }
  .ct .ll-panel { top: calc(var(--llbar-b, 2.7rem) + 2.9rem) } .ct .ll-tab { top: calc(var(--llbar-b, 2.7rem) + .6rem); max-width: calc(100% - 1.4rem); white-space: normal; text-align: center } }   /* the toolbar wraps on a narrow phone; the restore button and the text box sit below its whole height (whole-site audit, 16 Dec 2026, M01) */
@media (max-width: 700px) and (pointer: coarse) { .ct .ll-panel { max-height: calc(100% - var(--llbar-b, 2.7rem) - 2.9rem - 110px - 1.6rem); z-index: 2 } }   /* phones: the text box (and its Back button) stops above the walking stick (audit 14 Dec 2026) */
.ct-known { display: grid; gap: .7rem; padding-left: 1.2rem; max-width: 52rem }
.ct-known li { line-height: 1.6 }
.ct-srcs { display: grid; gap: .8rem; padding-left: 1.4rem; max-width: 56rem; font-size: .95rem; line-height: 1.55 }
.ll-src { font-size: .8rem; color: var(--muted, #b9b2a3); margin: .2rem 0 0 }
.ll-gos { display: flex; flex-wrap: wrap; gap: .6rem; margin: 0 }
.ll-pics { font-size: 1rem; padding: .85rem 1.2rem; backdrop-filter: blur(6px) }
.ll-stage.slow .ll-pics { order: -1 }
.ll-stage.pics .ll-poster, .ll-stage.pics .ll-start, .ll-stage.pics .ll-fail-msg { display: none }
.ll-still { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover }
.ll-pano { display: block; touch-action: none; cursor: grab; background: #10141d }
.ll-load { position: absolute; left: 50%; top: 40%; transform: translateX(-50%); margin: 0; padding: .35rem .9rem; border-radius: 99px; background: rgba(16, 20, 29, .75); color: #fff; font-size: .95rem; pointer-events: none }
.ll-load[hidden] { display: none }
.ll-drag { position: absolute; left: 50%; top: .8rem; transform: translateX(-50%); margin: 0; padding: .25rem .7rem; border-radius: 99px; background: rgba(16, 20, 29, .7); color: #fff; font-size: .85rem; pointer-events: none }
.ll-stills .ll-panel { pointer-events: auto }
@media (max-width: 700px) { .ll-stage.pics { aspect-ratio: auto; display: grid } .ll-stage.pics .ll-stills { position: static; display: grid } .ll-stage.pics .ll-still { position: static; aspect-ratio: 16 / 9; height: auto }
  .ll-stage.pics .ll-panel { position: static; width: auto; max-height: none; border-radius: 0; border: 0 } }
"""
