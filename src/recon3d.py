"""Ifan's own 3D reconstructions (castles, abbeys, monuments), made by him and put on the site from his folder
(Ifan, 23 November 2026: "yes I would like it and others I make added"). SKILLS.md, "Ifan's 3D reconstructions".

Each one lives in src/static/recon/<id>/ (written by tools/add_recon.py from his outputs folder) and is shown:
- on its place page, in a box "In 3D" (place_block), which loads the viewer only when the reader taps the button,
  because the model is 20 MB or more;
- as a card on courts.html, under Map, with the other places in 3D (cards);
- on a page of its own, court-<id>.html = /en/3d/<id> and /cy/3d/<id>, with the site's header, footer and Welsh twin
  (build.py recon_page). The bare viewer at /recon/<id>/ is noindex, so search engines show the site pages instead.
To add one: run tools/add_recon.py, then add its line below. Text in "I" (EDITORIAL.md): it is Ifan's own work.
"""
import os
import thumbs as TH   # 600 x 400 copies of the posters for the cards (seventh site check, 25 Nov 2026)

RECONS = [
    dict(id="harlech", place="harlech", era="medieval", mb=57,
         title=("Harlech Castle, c. 1325", "Castell Harlech tua 1325"),
         card=("Walk round Harlech high on its rock, above the sea, as it stood in about 1325.",
               "Crwydrwch o amgylch Harlech yn uchel ar ei graig uwchben y môr, fel yr oedd tua 1325."),
         about=[
             ("I made this 3D reconstruction of Harlech myself. It shows the castle in about 1325, with the great gatehouse, "
              "the inner ward and its hall, the outer wall round Castle Rock, the steps down to the Water Gate on the shore, the small postern gate to Castle Rock, "
              "the eastern bridge works of 1323 and 1324, and the timber hall brought in about 1307 from the court of the princes at Ystumgwern.",
              "Gwnes i’r ailgread 3D hwn o Harlech fy hun. Mae’n dangos y castell tua 1325, gyda’r porthdy mawr, "
              "y ward fewnol a’i neuadd, y mur allanol o amgylch Craig y Castell, y grisiau i lawr at Borth y Dŵr ar y lan, y porth bach cefn i Graig y Castell, "
              "gwaith y bont ddwyreiniol yn 1323 a 1324, a’r neuadd bren a ddaeth tua 1307 o lys y tywysogion yn Ystumgwern."),
             ("The towers, ranges, gateways and bridge piers stand where Cadw’s phased ground plan puts them, and the shape "
              "follows Cadw’s picture of Harlech in about 1325. I checked the stonework against photographs and films of the "
              "castle today. The roofs, the upper rooms, the wall heads, the timber bridge and the shore of the time are my "
              "reconstruction; the boat, the landing stage and the houses of the town show how the place may have been used.",
              "Mae’r tyrau, y rhesi adeiladau, y pyrth a philerau’r bont yn sefyll lle mae cynllun llawr fesul cyfnod Cadw "
              "yn eu rhoi, ac mae’r siâp yn dilyn llun Cadw o Harlech tua 1325. Gwiriais y gwaith cerrig yn erbyn ffotograffau "
              "a ffilmiau o’r castell heddiw. Fy ailgread i yw’r toeau, yr ystafelloedd uchaf, pennau’r muriau, y bont bren a "
              "glan y môr bryd hynny; mae’r cwch, y lanfa a thai’r dref yn dangos sut y gallai’r lle fod wedi’i ddefnyddio."),
         ],
         srcs=[("Cadw, Castell Harlech", "https://cadw.gov.wales/visit/places-to-visit/castell-harlech"),
               ("Cadw, Castles and Town Walls of King Edward in Gwynedd: Management Plan (reconstruction p. 67, phased plan p. 184)",
                "https://cadw.gov.wales/sites/default/files/2019-05/Castles%20and%20Town%20Walls%20of%20King%20Edward%20-%20MP%20-%20ENG.pdf"),
               ("Cadw, listed building record 25500", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=25500&lang=en"),
               ("Jeremy Ashbee, ‘The Great Gatehouse at Harlech Castle’, Archaeologia Cambrensis 170",
                "https://archaeologydataservice.ac.uk/archiveDS/archiveDownload?t=arch-3493-1%2Fdissemination%2F169-170%2F08-Arch_Camb_170_Ashbee_193-229.pdf")]),
    dict(id="caerphilly", place="caerffili", era="medieval", mb=61,
         title=("Caerphilly Castle, c. 1326", "Castell Caerffili tua 1326"),
         card=("Cross the lakes and the great dams to Caerphilly, the largest castle in Wales, as it stood in about 1326.",
               "Croeswch y llynnoedd a’r argaeau mawr i Gaerffili, castell mwyaf Cymru, fel yr oedd tua 1326."),
         about=[
             ("I made this 3D reconstruction of Caerphilly myself. It shows the castle in about 1326, when the Great Hall was being "
              "made new: the two rings of walls on the castle island, the great east gatehouse, the hall seen from the courtyard, the "
              "western island with its earthwork, and the dams and lakes that held every approach under water.",
              "Gwnes i’r ailgread 3D hwn o Gaerffili fy hun. Mae’n dangos y castell tua 1326, pan oedd y Neuadd Fawr yn cael ei "
              "gwneud o’r newydd: dau gylch y muriau ar ynys y castell, y porthdy dwyreiniol mawr, y neuadd o’r cwrt, yr ynys "
              "orllewinol a’i gwrthglawdd, a’r argaeau a’r llynnoedd a gadwai bob ffordd i mewn dan ddŵr."),
             ("The walls, the four corner towers of the inner ward, the gates, the ranges, the well and the fortified dams stand where "
              "Cadw’s ground plan puts them, and the water follows Derek Renn’s plan of the site. The south-east tower is shown upright "
              "and the ranges roofed. The heights, the roofs, the bridges’ timberwork and the small group of houses to the east are my "
              "reconstruction; the cart, the windlass on the well and the yard fences show how the place may have been used.",
              "Mae’r muriau, pedwar tŵr cornel y ward fewnol, y pyrth, y rhesi adeiladau, y ffynnon a’r argaeau caerog yn sefyll lle mae "
              "cynllun llawr Cadw yn eu rhoi, ac mae’r dŵr yn dilyn cynllun Derek Renn o’r safle. Dangosir y tŵr de-ddwyreiniol yn "
              "syth a’r rhesi adeiladau gyda’u toeau. Fy ailgread i yw’r uchderau, y toeau, gwaith pren y pontydd a’r tai bach i’r "
              "dwyrain; mae’r drol, y dirwynydd ar y ffynnon a ffensys yr iard yn dangos sut y gallai’r lle fod wedi’i ddefnyddio."),
         ],
         srcs=[("Cadw, listed building record 13539", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13539"),
               ("Cadw, scheduled monument record (the water defences)", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=2848&lang=en"),
               ("Cadw, ground plan of Caerphilly Castle", "https://cadw.gov.wales/media/1115"),
               ("Derek Renn, Caerphilly Castle (1997), plan reproduced in the Castle Studies Trust’s Leybourne survey, figure 110",
                "https://castlestudiestrust.org/docs/CST-Leybourne-building-survey-final.pdf#page=118"),
               ("Heneb, the Great Hall (remodelled in 1325 and 1326)", "https://archwilio.org.uk/her/chi3/report/page.php?watprn=GGATE008294"),
               ("Archaeology Wales, Caerphilly Castle", "https://coflein.gov.uk/media/7/614/565/aent74.pdf")]),
    dict(id="conwy", place="conwy", era="medieval", mb=109,
         title=("Conwy Castle, c. 1290", "Castell Conwy tua 1290"),
         card=("Walk round Conwy and its walled town above the estuary, new-built in about 1290.",
               "Crwydrwch o amgylch Conwy a’i thref gaerog uwchben yr aber, newydd ei chodi tua 1290."),
         about=[
             ("I made this 3D reconstruction of Conwy myself. It shows the castle and town in about 1290, soon after they were finished: "
              "the eight round towers on the rock above the estuary, the West Barbican, the Great Hall, the royal apartments of the inner "
              "ward, the lost Water Gate down to the river, and the town inside its walls, with twenty-one towers and three gates.",
              "Gwnes i’r ailgread 3D hwn o Gonwy fy hun. Mae’n dangos y castell a’r dref tua 1290, yn fuan wedi iddynt gael eu "
              "gorffen: yr wyth tŵr crwn ar y graig uwchben yr aber, y Barbican Gorllewinol, y Neuadd Fawr, ystafelloedd brenhinol y "
              "ward fewnol, Porth y Dŵr a gollwyd i lawr at yr afon, a’r dref o fewn ei muriau, gydag un tŵr ar hugain a thri phorth."),
             ("The towers, the barbicans, the wards and the line of the hall and the royal ranges follow Cadw’s measured plans, and the "
              "town wall follows its circuit. The Great Hall has a steep timber roof, since its stone arches came only in 1346 and 1347. "
              "The roofs, the upper floors, the banners, the Water Gate and the path to the shore are my reconstruction; the houses, the "
              "gardens, the market stalls, the quay and the boats show how the borough may have looked. The parish church stands for "
              "the church of the old abbey of Aberconwy.",
              "Mae’r tyrau, y barbicanau, y wardiau a llinell y neuadd a’r rhesi brenhinol yn dilyn cynlluniau mesur Cadw, ac mae mur y "
              "dref yn dilyn ei gylch. Mae gan y Neuadd Fawr do pren serth, gan mai dim ond yn 1346 a 1347 y daeth ei bwâu cerrig. Fy "
              "ailgread i yw’r toeau, y lloriau uchaf, y baneri, Porth y Dŵr a’r llwybr at y lan; mae’r tai, y gerddi, stondinau’r "
              "farchnad, y cei a’r cychod yn dangos sut y gallai’r fwrdeistref fod wedi edrych. Mae eglwys y plwyf yn sefyll yn lle "
              "eglwys hen abaty Aberconwy."),
         ],
         srcs=[("Cadw, Castles and Town Walls of King Edward in Gwynedd: Management Plan (castle and town-wall plans)",
                "https://cadw.gov.wales/sites/default/files/2019-05/Castles%20and%20Town%20Walls%20of%20King%20Edward%20-%20MP%20-%20ENG.pdf#page=182"),
               ("Cadw, listed building record 3250", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3250"),
               ("Cadw, scheduled monument CN004", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3411&lang=en"),
               ("Royal Commission (Coflein), Conwy town walls, 95280", "https://coflein.gov.uk/en/sites/95280"),
               ("Royal Commission (Coflein), St Mary and All Saints, Conwy, 43768", "https://coflein.gov.uk/en/sites/43768")]),
    dict(id="dinefwr", place="dinefwr", era="medieval", mb=67,
         title=("Dinefwr Castle, c. 1257", "Castell Dinefwr tua 1257"),
         card=("Climb to Dinefwr, the royal seat of Deheubarth, high on its crag above the Tywi, as it stood in about 1257.",
               "Dringwch i Ddinefwr, llys brenhinol Deheubarth, yn uchel ar ei graig uwchben Tywi, fel yr oedd tua 1257."),
         about=[
             ("I made this 3D reconstruction of Dinefwr myself. It shows the castle in about 1257, when it was a stronghold of the princes "
              "of Deheubarth: the great round keep at one end of the five-sided inner ward, the Welsh gateway beside it, the outer ward "
              "along the ridge, and the wide Tywi valley below. The great round keep is usually given to Rhys Gryg, who died in 1234.",
              "Gwnes i’r ailgread 3D hwn o Ddinefwr fy hun. Mae’n dangos y castell tua 1257, pan oedd yn gadarnle i dywysogion "
              "Deheubarth: y gorthwr crwn mawr ar un pen i’r ward fewnol bum ochr, y porth Cymreig wrth ei ymyl, y beili allanol ar "
              "hyd y grib, a dyffryn llydan Tywi islaw. Rhoddir y gorthwr crwn mawr fel arfer i Rys Gryg, a fu farw yn 1234."),
             ("The ridge, the wards and the walls that still stand guide the plan: an inner ward of about 50 by 28 metres and a keep "
              "about 13.5 metres across, with its raised doorway and sloping base. The smaller north-west tower is shown in its early round "
              "form. The upper storeys, the roofs, the wall tops, the limewashed stone hall, the gates and the buildings of the outer ward are my "
              "reconstruction; the river, the woods and the banks show the land as it was before the later park.",
              "Mae’r grib, y wardiau a’r muriau sy’n dal i sefyll yn arwain y cynllun: ward fewnol tua 50 wrth 28 metr a gorthwr tua "
              "13.5 metr ar draws, gyda’i ddrws uchel a’i waelod ar oledd. Dangosir y tŵr llai yn y gogledd-orllewin ar ei ffurf gron "
              "gynnar. Fy ailgread i yw’r lloriau uchaf, y toeau, pennau’r muriau, y neuadd gerrig wyngalchog, y pyrth ac adeiladau’r beili "
              "allanol; mae’r afon, y coed a’r cloddiau yn dangos y tir fel yr oedd cyn y parc diweddarach."),
         ],
         srcs=[("Cadw, Castell Dinefwr", "https://cadw.gov.wales/visit/places-to-visit/castell-dinefwr"),
               ("Cadw, scheduled monument CM029", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=678&lang=en"),
               ("Siân Rees and Chris Caple, the Cadw guide to Dinefwr and Dryslwyn, at Castles of Wales", "https://www.castlewales.com/dinefwr.html"),
               ("Royal Commission (Coflein), Dinefwr Castle, 425", "https://coflein.gov.uk/en/sites/425"),
               ("Medieval Heritage, Dinefwr Castle (phased plan)", "https://medievalheritage.eu/en/main-page/heritage/wales/dinefwr-castle/")]),
    dict(id="dolbadarn", place="dolbadarn", era="medieval", mb=80,
         title=("Dolbadarn Castle, c. 1270", "Castell Dolbadarn tua 1270"),
         card=("Stand on the rock above the lakes at Dolbadarn, the castle of the princes of Gwynedd, in about 1270.",
               "Safwch ar y graig uwchben y llynnoedd yn Nolbadarn, castell tywysogion Gwynedd, tua 1270."),
         about=[
             ("I made this 3D reconstruction of Dolbadarn myself. It shows the castle in about 1270, when it belonged to Llywelyn ap "
              "Gruffudd, Prince of Wales, and guarded the road through the Llanberis Pass: the round keep, probably built in the 1230s, its timber stair "
              "to the raised door, the upper chamber with its fireplace, the hall on the north side, and the lakes below. From 1255 until 1277 "
              "Llywelyn’s brother Owain Goch was held here.",
              "Gwnes i’r ailgread 3D hwn o Ddolbadarn fy hun. Mae’n dangos y castell tua 1270, pan oedd yn eiddo i Lywelyn ap Gruffudd, "
              "Tywysog Cymru, ac yn gwarchod y ffordd drwy Fwlch Llanberis: y gorthwr crwn, a godwyd yn y 1230au yn ôl pob tebyg, ei risiau pren at y "
              "drws uchel, yr ystafell uchaf a’i lle tân, y neuadd ar yr ochr ogleddol, a’r llynnoedd islaw. O 1255 hyd 1277 "
              "cadwyd Owain Goch, brawd Llywelyn, yma."),
             ("The walls follow Cadw’s plan of the castle, with the hall, two smaller square towers and the keep; the later building "
              "on the east is left out. The Royal Commission’s record gives the timber stair, the portcullis, the floors and the "
              "fireplaces. In 1284 timber from Dolbadarn was taken to Caernarfon. The roofs, the battlements, the height of the walls, "
              "the gate and the furnishings are my reconstruction, and the valley is shown as it was before the quarries.",
              "Mae’r muriau yn dilyn cynllun Cadw o’r castell, gyda’r neuadd, dau dŵr sgwâr llai a’r gorthwr; gadewir yr adeilad "
              "diweddarach ar y dwyrain allan. Mae cofnod y Comisiwn Brenhinol yn rhoi’r grisiau pren, y porthcwlis, y lloriau a’r "
              "lleoedd tân. Yn 1284 aed â choed o Ddolbadarn i Gaernarfon. Fy ailgread i yw’r toeau, y murfylchau, uchder y muriau, y "
              "porth a’r dodrefn, a dangosir y dyffryn fel yr oedd cyn y chwareli."),
         ],
         srcs=[("Cadw, Castell Dolbadarn", "https://cadw.gov.wales/visit/places-to-visit/castell-dolbadarn"),
               ("Royal Commission (Coflein), Dolbadarn Castle, 93541", "https://coflein.gov.uk/en/sites/93541"),
               ("Heneb, Dolbadarn Castle", "https://archwilio.org.uk/her/chi3/report/page.php?watprn=GAT5550"),
               ("The Spiral Stair: Origins and Role (Cadw’s plan, figure 62)", "https://castellscatalans.cat/documents/The_spiral_stair_origins_and_role.pdf#page=185")]),
    dict(id="dolforwyn", place="dolforwyn", era="medieval", mb=41,
         title=("Dolforwyn Castle, spring 1277", "Castell Dolforwyn, gwanwyn 1277"),
         card=("Walk Llywelyn ap Gruffudd’s castle above the Severn in spring 1277, with its market on the ridge outside the gate.",
               "Cerddwch drwy gastell Llywelyn ap Gruffudd uwchben Hafren yng ngwanwyn 1277, gyda’i farchnad ar y grib y tu allan i’r porth."),
         about=[
             ("I made this 3D reconstruction of Dolforwyn myself. It shows the castle in spring 1277, just before the siege at the end of "
              "March. Llywelyn ap Gruffudd, Prince of Wales, began building here in 1273, on a ridge above the Severn looking towards Montgomery, "
              "and founded a market beside it. When Edward I ordered the work to stop, Llywelyn answered that he could build on his own land. "
              "You can cross the oak bridge over the rock-cut ditch, climb the stair to the prince’s chamber in the square keep, and walk on "
              "to the Welsh hall, the round tower and the view over Cedewain.",
              "Gwnes i’r ailgread 3D hwn o Ddolforwyn fy hun. Mae’n dangos y castell yng ngwanwyn 1277, ychydig cyn y gwarchae ddiwedd mis "
              "Mawrth. Dechreuodd Llywelyn ap Gruffudd, Tywysog Cymru, adeiladu yma yn 1273, ar grib uwchben Hafren yn edrych tua Threfaldwyn, "
              "a sefydlodd farchnad wrth ei ymyl. Pan orchmynnodd Edward I i’r gwaith ddod i ben, atebodd Llywelyn y gallai adeiladu ar ei dir "
              "ei hun. Gallwch groesi’r bont dderw dros y ffos yn y graig, dringo’r grisiau at ystafell y tywysog yn y gorthwr sgwâr, a cherdded "
              "ymlaen at y neuadd Gymreig, y tŵr crwn a’r olygfa dros Gedewain."),
             ("The excavated plan gives the three towers, the curtain wall, the main gate, the south wicket and the ditch cut between the two "
              "wards, the keep with its raised first-floor entrance, and the two-storey north range. The roofs, battlements, bridge timbers, "
              "room fittings and market buildings are my reconstruction, and the later buildings of the Mortimers are left out.",
              "Mae’r cynllun a gloddiwyd yn rhoi’r tri thŵr, y llenfur, y prif borth, y wiced ddeheuol a’r ffos a dorrwyd rhwng y ddwy ward, "
              "y gorthwr a’i fynedfa uchel ar y llawr cyntaf, a’r rhes ogleddol ddeulawr. Fy ailgread i yw’r toeau, y murfylchau, coed y bont, "
              "celfi’r ystafelloedd ac adeiladau’r farchnad, a gadewir adeiladau diweddarach y Mortimeriaid allan."),
         ],
         srcs=[("Royal Commission (Coflein), Dolforwyn Castle, 300392", "https://coflein.gov.uk/en/site/300392/"),
               ("Heneb, Dolforwyn Castle", "https://archwilio.org.uk/her/chi3/report/page.php?watprn=CPAT50092"),
               ("L. Butler and C. J. Arnold, Dolforwyn Castle site guide", "https://walesher1974.org/herumd.php?docid=301449572&group=CPAT&level=3"),
               ("Cadw, Llywelyn’s keep and entrance at Dolforwyn (pp. 22–23)", "https://senedd.wales/media/fb3owhsv/bus-guide-n0000000000000000000000000039591-english.pdf")]),
    dict(id="strata-florida", place="strataflorida", era="medieval", mb=84, group="abbey",
         title=("Strata Florida Abbey, c. 1270", "Abaty Ystrad Fflur tua 1270"),
         card=("Walk into Strata Florida beside the Teifi, the great abbey of the princes of Deheubarth, as it stood in about 1270.",
               "Cerddwch i mewn i Ystrad Fflur ger Teifi, abaty mawr tywysogion Deheubarth, fel yr oedd tua 1270."),
         about=[
             ("I made this 3D reconstruction of Strata Florida myself. It shows the abbey in about 1270: the church, finished by about "
              "1201, with its great west doorway of round mouldings, the seven-bay nave, the square-ended presbytery and three chapels in "
              "each transept; the cloister beside it; and the chapter house with the monks’ benches. The community bought a great bell "
              "in 1255.",
              "Gwnes i’r ailgread 3D hwn o Ystrad Fflur fy hun. Mae’n dangos yr abaty tua 1270: yr eglwys, a orffennwyd tua 1201, "
              "gyda’i drws gorllewinol mawr o fowldiau crwn, corff yr eglwys o saith bae, y gangell sgwâr a thri chapel ym mhob "
              "croes; y clas wrth ei hymyl; a’r cabidyldy gyda meinciau’r mynaich. Prynodd y gymuned gloch fawr yn 1255."),
             ("The church is about 65 metres long, and its plan, the west doorway, the bases of the nave piers, the six chapels and the "
              "chapter house follow what survives and what has been dug. Carved ribs found on the site show the church had stone vaults. "
              "The heights, the belfry over the crossing, the roofs, the glass, the cloister walks and the furnishings are my "
              "reconstruction. The famous figured tiles came in the 1300s, so here the church has a plain stone floor.",
              "Mae’r eglwys tua 65 metr o hyd, ac mae ei chynllun, y drws gorllewinol, gwaelodion pileri’r corff, y chwe chapel a’r "
              "cabidyldy yn dilyn yr hyn sydd wedi goroesi a’r hyn a gloddiwyd. Mae asennau cerfiedig a gafwyd ar y safle yn dangos bod "
              "gan yr eglwys gromenni carreg. Fy ailgread i yw’r uchderau, y clochdy dros y groesfa, y toeau, y gwydr, rhodfeydd y clas "
              "a’r dodrefn. Daeth y teils enwog â lluniau arnynt yn y 1300au, felly yma mae gan yr eglwys lawr carreg plaen."),
         ],
         srcs=[("Cadw, Strata Florida Abbey", "https://cadw.gov.wales/visit/places-to-visit/strata-florida-abbey"),
               ("Cadw, listed building record 9913", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=9913"),
               ("Royal Commission (Coflein), fieldwork report on the church", "https://coflein.gov.uk/media/340/753/hrs011_003_009.pdf"),
               ("Monastic Wales, Strata Florida", "https://monasticwales.org/article/showarticle.php?articleID=30&func=showarticle"),
               ("S. Harrison and D. M. Robinson, ‘Cistercian Cloisters in England and Wales’ (2006), pp. 201–202",
                "https://www.academia.edu/28394643/_Cistercian_Cloisters_in_England_and_Wales_Journal_of_the_British_Archaeological_Association_159_2006_131_207"),
               ("Strata Florida Archaeology Field School, 2025 excavation report",
                "https://www.strataflorida.org.uk/uploads/1/4/1/7/141719033/sfafs_excavation_2025_-_interim_report_-_v2_-compressed.pdf")]),
    dict(id="dryslwyn", place="dryslwyn", era="medieval", mb=67,
         title=("Dryslwyn Castle in May 1287", "Castell Dryslwyn ym mis Mai 1287"),
         card=("Cross the Tywi ford and climb through the ridge town into Dryslwyn, castle of the princes of Deheubarth, in May 1287.",
               "Croeswch ryd Tywi a dringo drwy’r dref ar y grib i Ddryslwyn, castell tywysogion Deheubarth, ym mis Mai 1287."),
         about=[
             ("I made this 3D reconstruction of Dryslwyn myself. It shows the castle in May 1287, while Rhys ap Maredudd, of the line of "
              "the Lord Rhys, still held it, a month before he rose for the freedom of Deheubarth. You can cross the ford over the Tywi, "
              "walk up the street of the walled town on the ridge, and go through the outer and middle wards to the lord’s inner ward, "
              "with its round keep, chapel and great hall.",
              "Gwnes i’r ailgread 3D hwn o Ddryslwyn fy hun. Mae’n dangos y castell ym mis Mai 1287, tra oedd Rhys ap Maredudd, o linach "
              "yr Arglwydd Rhys, yn dal i’w gadw, fis cyn iddo godi dros ryddid Deheubarth. Gallwch groesi’r rhyd dros Dywi, cerdded i "
              "fyny stryd y dref gaerog ar y grib, a mynd drwy’r beili allanol a’r beili canol i ward fewnol yr arglwydd, gyda’i "
              "gorthwr crwn, ei gapel a’i neuadd fawr."),
             ("The round keep, the inner gate and the ranges round the three wards follow Chris Caple’s excavations of 1980 to 1995, and "
              "the ridge and the floodplain follow modern surveys. The great hall is shown with the extra storey it gained in the 1280s. "
              "The height of the town wall, its gates and the homes inside it, the colours, banners, stairs, roofs and furnishings, "
              "and the course of the river are my reconstruction.",
              "Mae’r gorthwr crwn, y porth mewnol a’r adeiladau o amgylch y tair ward yn dilyn cloddiadau Chris Caple rhwng 1980 a 1995, "
              "ac mae’r grib a gorlifdir Tywi yn dilyn arolygon modern. Dangosir y neuadd fawr gyda’r llawr ychwanegol a gafodd yn y "
              "1280au. Fy ailgread i yw uchder mur y dref, ei phyrth a’r cartrefi o’i mewn, y lliwiau, y baneri, y grisiau, y toeau a’r "
              "dodrefn, a chwrs yr afon."),
         ],
         srcs=[("Cadw, Castell Dryslwyn", "https://cadw.gov.wales/visit/places-to-visit/castell-dryslwyn"),
               ("Cadw, listed building record 10934", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=10934"),
               ("Siân Rees and Chris Caple, the Cadw guide to Dinefwr and Dryslwyn, at Castles of Wales", "https://www.castlewales.com/dryslwyn.html"),
               ("The figures adapt Lee Perry-Smith’s Infinite 3D Head Scan (CC BY 3.0)", "https://creativecommons.org/licenses/by/3.0/")]),
    dict(id="cwmhir", place="cwmhir", era="medieval", mb=375, group="abbey",
         title=("Abbey Cwmhir in 1282", "Abaty Cwm-hir yn 1282"),
         card=("Walk into the great nave of Abbey Cwmhir, fourteen bays long, in 1282, and stand with the monks at the burial of Llywelyn ap Gruffudd.",
               "Cerddwch i mewn i gorff mawr Abaty Cwm-hir, pedwar bae ar ddeg o hyd, yn 1282, a sefwch gyda’r mynaich wrth gladdu Llywelyn ap Gruffudd."),
         about=[
             ("I made this 3D reconstruction of Abbey Cwmhir myself. It shows the abbey in the summer of 1282, a few months before "
              "Llywelyn ap Gruffudd was killed: the abbey grounds in their valley above the Clywedog Brook, the west door beneath its "
              "bell, the nave of fourteen bays with its clustered piers and carved capitals, the wall that closed off the monks’ choir, "
              "the brothers singing in their oak stalls, the open chant book, and the cloister and refectory to the south. The last stop "
              "moves to December 1282, when the monks buried Llywelyn here and gathered by candlelight before the high altar.",
              "Gwnes i’r ailgread 3D hwn o Abaty Cwm-hir fy hun. Mae’n dangos yr abaty yn haf 1282, ychydig fisoedd cyn lladd "
              "Llywelyn ap Gruffudd: tir yr abaty yn ei ddyffryn uwchben Nant Clywedog, y drws gorllewinol o dan ei gloch, corff yr "
              "eglwys o bedwar bae ar ddeg gyda’i phileri clwstwr a’i phennau colofn cerfiedig, y mur a gaeai gôr y mynaich, y brodyr "
              "yn canu yn eu seddau derw, y llyfr siant agored, a’r clas a’r ffreutur i’r de. Mae’r arhosfan olaf yn symud i Ragfyr "
              "1282, pan gladdodd y mynaich Lywelyn yma ac ymgasglu yng ngolau canhwyllau o flaen yr allor uchel."),
             ("The nave, about 250 feet long and the longest in Wales, follows the arcade bases and wall shafts that survive and the "
              "surveys of the site, and the piers and capitals follow the five arches and six capitals taken to St Idloes church in "
              "Llanidloes. The carved doorway copies the worn stone that Cadw reads as the Ascension of Christ. The valley sides and "
              "the brook follow the ground today. The roof, the windows, the way the east end was closed, the cloister buildings, the "
              "monks and the furnishings are my reconstruction.",
              "Mae corff yr eglwys, tua 250 troedfedd o hyd a’r hiraf yng Nghymru, yn dilyn gwaelodion yr arcêd a’r siafftiau sydd wedi "
              "goroesi ac arolygon o’r safle, ac mae’r pileri a phennau’r colofnau yn dilyn y pum bwa a’r chwe phen colofn a aeth i "
              "eglwys Sant Idloes yn Llanidloes. Mae’r drws cerfiedig yn copïo’r garreg dreuliedig y mae Cadw yn ei darllen fel "
              "Esgyniad Crist. Mae ochrau’r cwm a’r nant yn dilyn y tir heddiw. Fy ailgread i yw’r to, y ffenestri, y ffordd y caewyd "
              "y pen dwyreiniol, adeiladau’r clas, y mynaich a’r dodrefn."),
         ],
         srcs=[("Cadw, listed building record 8717", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=8717"),
               ("Cadw, scheduled monument record 2578", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=2578&lang=en"),
               ("Heneb, historic environment record CPAT245", "https://archwilio.org.uk/her/chi3/report/page.php?watprn=CPAT245"),
               ("CPAT, survey of St Idloes church, Llanidloes", "https://heneb.org.uk/archive/cpat/Archive/churches/montgom/16880.htm"),
               ("Roger Coward, catalogue of the carved stones (Abbey Cwmhir Heritage Trust, 2022)",
                "https://abbeycwmhir.org/wp-content/uploads/2024/04/TRS-2022-Roger-Coward-Carvings-copy.pdf"),
               ("Abbey Cwmhir Heritage Trust, the death of Llywelyn ap Gruffudd", "https://abbeycwmhir.org/discussion/the-death-of-llywelyn-ap-gruffudd/"),
               ("The monks’ faces adapt Lee Perry-Smith’s Infinite 3D Head Scan (CC BY 3.0)", "https://creativecommons.org/licenses/by/3.0/")]),
    dict(id="pentre-ifan", place="pentreifan", era="ancient", mb=51, group="ancient",
         title=("Pentre Ifan, c. 3600 BC", "Pentre Ifan tua 3600 CC"),
         card=("See Pentre Ifan whole, its great capstone crowning a long stone cairn on the slopes of Preseli, in about 3600 BC.",
               "Gwelwch Bentre Ifan yn gyfan, ei faen capan mawr ar ben carnedd hir o gerrig ar lethrau’r Preseli, tua 3600 CC."),
         about=[
             ("I made this 3D reconstruction of Pentre Ifan myself. It shows the tomb in about 3600 BC, when the chamber had been made "
              "into a long cairn: the five-metre capstone on its three pointed uprights, the doorway facing south with its blocking slab, "
              "the curved stone-faced forecourt, the long mound running back up the hill, and the wooded slopes around. The Chamber "
              "cutaway button lifts away half the mound so you can see the stones holding up the capstone.",
              "Gwnes i’r ailgread 3D hwn o Bentre Ifan fy hun. Mae’n dangos y siambr tua 3600 CC, pan oedd wedi’i gwneud yn garnedd "
              "hir: y maen capan pum metr ar ei dri maen unionsyth pigfain, y drws yn wynebu’r de gyda’i lech gau, y blaengwrt crwm "
              "â wyneb o gerrig, y twmpath hir yn rhedeg yn ôl i fyny’r bryn, a’r llethrau coediog o amgylch. Mae’r botwm Torlun y "
              "siambr yn codi hanner y twmpath i ffwrdd er mwyn i chi weld y cerrig sy’n dal y maen capan."),
             ("The stones that still stand anchor the model, as Cadw’s record describes them. Timothy Darvill and Geoffrey Wainwright "
              "date the long cairn to about 3600 BC and give it about 40 metres; the Royal Commission gives about 30, and I have made it "
              "about 34. Excavators found traces of the mound and its front. Its full height, its covering and the woods are my "
              "reconstruction.",
              "Mae’r cerrig sy’n dal i sefyll yn angori’r model, fel y mae cofnod Cadw yn eu disgrifio. Mae Timothy Darvill a Geoffrey "
              "Wainwright yn dyddio’r garnedd hir i tua 3600 CC ac yn rhoi tua 40 metr iddi; mae’r Comisiwn Brenhinol yn rhoi tua 30, "
              "ac rwyf wedi’i gwneud tua 34. Cafodd y cloddwyr olion o’r twmpath a’i flaen. Fy ailgread i yw ei huchder llawn, ei "
              "gorchudd a’r coed."),
         ],
         srcs=[("Cadw, scheduled monument PE008", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3705&lang=en"),
               ("Cadw, Pentre Ifan Burial Chamber", "https://cadw.gov.wales/visit/places-to-visit/pentre-ifan-chambered-tomb"),
               ("Timothy Darvill and Geoffrey Wainwright, Neolithic and Bronze Age Pembrokeshire (2016), pp. 85–87",
                "https://eprints.bournemouth.ac.uk/26806/1/Darvill%20%26%20Wainwright%202016.pdf"),
               ("Royal Commission (Coflein), Pentre Ifan, 101450", "https://coflein.gov.uk/en/sites/101450")]),
    dict(id="sycharth", place="sycharth", era="glyndwr", mb=138, group="court",
         title=("Sycharth, c. 1400", "Sycharth tua 1400"),
         card=("Cross the bridge into Owain Glyndŵr’s court on its green mound, with its hall, mill and fishpond, in the summer of 1400.",
               "Croeswch y bont i lys Owain Glyndŵr ar ei domen werdd, gyda’i neuadd, ei felin a’i bysgodlyn, yn haf 1400."),
         about=[
             ("I made this 3D reconstruction of Sycharth myself. It shows the court of Owain Glyndŵr and Marged, his wife, in the "
              "summer of 1400, in the Cynllaith valley: the bridge and the gate, the great hall in the lower court, the upper chambers "
              "and the lodging on the mound, the kitchen and bakehouse, the barn, the corn mill and the wider estate. Iolo Goch had "
              "praised its welcome some ten years before, and the court was burned in 1403.",
              "Gwnes i’r ailgread 3D hwn o Sycharth fy hun. Mae’n dangos llys Owain Glyndŵr a Marged ei wraig yn haf 1400, yn "
              "nyffryn Cynllaith: y bont a’r porth, y neuadd fawr yn y llys isaf, yr ystafelloedd uchaf a’r llety ar y domen, y gegin "
              "a’r popty, yr ysgubor, y felin ŷd a’r ystad ehangach. Roedd Iolo Goch wedi canmol ei chroeso ryw ddeng mlynedd "
              "ynghynt, a llosgwyd y llys yn 1403."),
             ("The earthworks follow Cadw’s record: a mound about 50 metres across and 10.6 metres high, with a summit of 26 metres and "
              "a lower court about 64 metres across on its south-west side. Digging on the summit found two timber buildings, with "
              "window glass, lead, nails and blue roofing slate, and the great hall stands in the lower court as Cadw reads it. Iolo’s "
              "poem gives the joined roof timbers, the chambers, the chimneys, the bridge, the gate and the oven, the orchard, the "
              "vineyard, the dovecote, the mill, the fishpond and the deer park. The heights, the roofs, the palisades and the "
              "layout of the estate are my reconstruction; the hangings in the hall carry the four lions of Owain’s Great Seal.",
              "Mae’r gwrthgloddiau yn dilyn cofnod Cadw: tomen tua 50 metr ar draws a 10.6 metr o uchder, gyda chopa o 26 metr a "
              "llys isaf tua 64 metr ar draws ar ei hochr dde-orllewinol. Cafodd cloddio ar y copa hyd i ddau adeilad pren, gyda "
              "gwydr ffenestri, plwm, hoelion a llechi to glas, ac mae’r neuadd fawr yn sefyll yn y llys isaf fel y mae Cadw yn ei "
              "ddarllen. Mae cerdd Iolo yn rhoi’r coed to cydiedig, yr ystafelloedd, y simneiau, y bont, y porth a’r popty, y "
              "berllan, y winllan, y golomendy, y felin, y pysgodlyn a’r parc ceirw. Fy ailgread i yw’r uchderau, y toeau, y "
              "pyst-ffensys a chynllun yr ystad; mae’r llenni yn y neuadd yn dwyn pedwar llew Sêl Fawr Owain."),
         ],
         srcs=[("Cadw, scheduled monument record (the earthworks measured)", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3668&lang=en"),
               ("Cadw, Owain Glyndŵr interpretation plan, section 9.2.1", "https://cadw.gov.wales/sites/default/files/2019-04/InterpplanOwainGlyndwr_EN.pdf#page=36"),
               ("Royal Commission, On the trail of Owain Glyndŵr: Sycharth and Machynlleth", "https://rcahmw.gov.uk/on-the-trail-of-owain-glyndwr-sycharth-and-machynlleth/"),
               ("Iolo Goch, his poem to Sycharth, in English", "https://www.owain-glyndwr.wales/pdf_files/IoloGochPoemSycharth.pdf"),
               ("Museum Wales, the Great Seal of Owain Glyndŵr", "https://museum.wales/collections/online/object/c6b1a516-5cc0-3173-a5e9-5b764dd82af1/Seal-impression-Owain-Glyn-Dwr-Great-Seal/")]),
    dict(id="glyndyfrdwy", place="glyndyfrdwy", lat=52.9782, lon=-3.3026, era="glyndwr", mb=223, group="court",
         story=("person-owain-glyndwr.html", "Owain Glyndŵr: the full story", "Owain Glyndŵr: yr hanes yn llawn"),
         title=("Glyndyfrdwy, c. 1400", "Glyndyfrdwy tua 1400"),
         card=("Stand in the Dee valley on 16 September 1400, the day Owain Glyndŵr was proclaimed Prince of Wales, with his moated manor beyond the lane.",
               "Safwch yn nyffryn Dyfrdwy ar 16 Medi 1400, y diwrnod y cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru, gyda’i faenor yn ei ffos y tu hwnt i’r lôn."),
         about=[
             ("I made this 3D reconstruction of Glyndyfrdwy myself. It shows Owain Glyndŵr’s manor in the Dee valley on 16 September "
              "1400, the day he was proclaimed Prince of Wales here. The tour opens across the valley, with the sheep on the left, the "
              "moated manor beyond the lane and the harvest field in front of you. From there you can walk to the gate of the manor, "
              "the stream that feeds its moat, the farmyard, the park with its deer and its timber lodge, and Owain Glyndŵr’s Mount, the old mound to the west. "
              "Prince Henry burned the house and the lodge in its park in 1403.",
              "Gwnes i’r ailgread 3D hwn o Lyndyfrdwy fy hun. Mae’n dangos maenor Owain Glyndŵr yn nyffryn Dyfrdwy ar 16 Medi 1400, y "
              "diwrnod y cyhoeddwyd ef yn Dywysog Cymru yma. Mae’r daith yn agor ar draws y dyffryn, gyda’r defaid ar y chwith, y faenor "
              "yn ei ffos y tu hwnt i’r lôn a chae’r cynhaeaf o’ch blaen. Oddi yno gallwch gerdded at borth y faenor, y nant sy’n bwydo’r "
              "ffos, y buarth, y parc gyda’i geirw a’i borthordy pren, a Mwnt Owain Glyndŵr, yr hen domen i’r gorllewin. Llosgodd y Tywysog Harri y tŷ a’r "
              "porthordy yn ei barc yn 1403."),
             ("The earthworks follow Cadw’s record: a mound rising about 6.5 metres above the field to the north, with an oval summit "
              "about 12 metres across, and about 180 metres to the east, in a hollow, a wet moat round a platform some 40 metres across, "
              "fed by a leat from the north-east. Cadw reads that platform as the site of the timber house burned in 1403, and the "
              "plaque at the site gives it a palisade and a gate. The hall is drawn after Llwyn Celyn in Monmouthshire, a hall house of "
              "about 1420, with its screens passage, service rooms and private wing, and its hangings carry the four lions of Owain’s "
              "Great Seal, as at Sycharth. The heights, the roofs, the rooms, the farms and the bounds of the park are my reconstruction.",
              "Mae’r gwrthgloddiau yn dilyn cofnod Cadw: tomen yn codi tua 6.5 metr uwchben y cae i’r gogledd, gyda chopa hirgrwn tua 12 "
              "metr ar draws, a thua 180 metr i’r dwyrain, mewn pant, ffos wlyb o gwmpas llwyfan tua 40 metr ar draws, wedi’i bwydo gan "
              "ffrwd o’r gogledd-ddwyrain. Mae Cadw yn darllen y llwyfan hwnnw fel safle’r tŷ pren a losgwyd yn 1403, ac mae’r plac ar y "
              "safle yn rhoi palis a phorth iddo. Mae’r neuadd wedi’i thynnu ar batrwm Llwyn Celyn yn Sir Fynwy, neuadd-dŷ o tua 1420, "
              "gyda’i chyntedd, ei hystafelloedd gwasanaeth a’i hadain breifat, ac mae’r llenni yn dwyn pedwar llew Sêl Fawr Owain, fel "
              "yn Sycharth. Fy ailgread i yw’r uchderau, y toeau, yr ystafelloedd, y ffermydd a therfynau’r parc."),
         ],
         srcs=[("Cadw, scheduled monument ME017, Owain Glyndŵr’s Mount", "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3665"),
               ("Cadw, Owain Glyndŵr interpretation plan", "https://cadw.gov.wales/sites/default/files/2019-04/InterpplanOwainGlyndwr_EN.pdf"),
               ("Royal Commission, In the steps of Owain Glyndŵr", "https://rcahmw.gov.uk/in-the-steps-of-owain-glyndwr/"),
               ("Llangollen Museum, Glyndŵr’s mound and lodge", "https://llangollenmuseum.org.uk/glyndwrs-mound-and-lodge/"),
               ("The Landmark Trust, the history of Llwyn Celyn", "https://www.landmarktrust.org.uk/search-and-book/historic-llwyn-celyn/history-of-llwyn-celyn/"),
               ("Heneb, Glyndyfrdwy Park, historic environment record", "https://archwilio.org.uk/her/chi3/report/page.php?watprn=CPAT130095"),
               ("The Glyndyfrdwy site plaque, transcribed (page 4)", "https://castlewales.com/Wales%202006.pdf#page=4")]),
    dict(id="aber", place="garthcelyn", era="medieval", mb=120, group="court",
         title=("Garth Celyn in 1282", "Garth Celyn yn 1282"),
         card=("Walk into Llywelyn the Last’s court at Aber on 11 November 1282, the day he wrote his answer to Archbishop Peckham.",
               "Cerddwch i mewn i lys Llywelyn ein Llyw Olaf yn Aber ar 11 Tachwedd 1282, y diwrnod yr ysgrifennodd ei ateb i’r Archesgob Peckham."),
         about=[
             ("I made this 3D reconstruction of Garth Celyn myself. It shows the court of Llywelyn ap Gruffudd at Abergwyngregyn on "
              "11 November 1282, the feast of St Martin, when he sent his answer to Archbishop John Peckham, dated “at Garth Celyn”: the "
              "terms offered him, he wrote, endangered his people and his lands. You can walk up from the ford through the gatehouse, into "
              "the limewashed hall with its four lions above the high table, and on to the chamber, the kitchen, the stable, the chapel, "
              "the barn and the kiln, then follow the river up to Rhaeadr Fawr and out to the Lafan Sands. Across the river stands Pen y "
              "Mwd, the old mound, with the stone hall found beside it.",
              "Gwnes i’r ailgread 3D hwn o Garth Celyn fy hun. Mae’n dangos llys Llywelyn ap Gruffudd yn Abergwyngregyn ar 11 Tachwedd "
              "1282, gŵyl Sant Martin, pan anfonodd ei ateb at yr Archesgob John Peckham, wedi’i ddyddio “yng Ngarth Celyn”: roedd y "
              "telerau a gynigiwyd iddo, meddai, yn peryglu ei bobl a’i diroedd. Gallwch gerdded i fyny o’r rhyd drwy’r porthdy, i mewn "
              "i’r neuadd wyngalchog a’i phedwar llew uwchben y bwrdd uchel, ac ymlaen i’r ystafell, y gegin, y stabl, y capel, yr "
              "ysgubor a’r odyn, yna dilyn yr afon i fyny at Raeadr Fawr ac allan i Draeth Lafan. Ar draws yr afon saif Pen y Mwd, yr "
              "hen domen, gyda’r neuadd gerrig a gafwyd wrth ei hymyl."),
             ("The court stands on the Pen y Bryn terrace, where earthworks about 90 to 100 metres across are recorded, and the tour "
              "also takes you to Tŷ’n y Mwd beside Pen y Mwd, where Gwynedd Archaeological Trust dug in 1993 and found a hall on stone "
              "footings 11.2 by 8 metres inside, with finds of the 1200s and 1300s; the Royal Commission records that hall as the llys. "
              "The hall, chamber, kitchen, stable, kennel, barn, kiln and privy are the buildings the Laws of Hywel Dda name at a "
              "prince’s court, and Aber’s own dues of food and fodder explain the stores and the horses. Llys Rhosyr, rebuilt at St "
              "Fagans, guided the open hall and its roof. The heights, the roofs, the gatehouse, the wall and the furnishings are my "
              "reconstruction.",
              "Mae’r llys yn sefyll ar deras Pen y Bryn, lle cofnodir gwrthgloddiau tua 90 i 100 metr ar draws, ac mae’r daith hefyd "
              "yn mynd â chi i Dŷ’n y Mwd ger Pen y Mwd, lle bu Ymddiriedolaeth Archaeolegol Gwynedd yn cloddio yn 1993 a chael neuadd "
              "ar sylfeini cerrig 11.2 wrth 8 metr y tu mewn, gyda darganfyddiadau o’r 1200au a’r 1300au; mae’r Comisiwn Brenhinol yn "
              "cofnodi’r neuadd honno fel y llys. Y neuadd, yr ystafell, y gegin, y stabl, y cwndy, yr ysgubor, yr odyn a’r geudy yw’r "
              "adeiladau y mae Cyfraith Hywel Dda yn eu henwi mewn llys tywysog, ac mae dyledion bwyd a phorthiant Aber ei hun yn "
              "esbonio’r storfeydd a’r ceffylau. Bu Llys Rhosyr, a ailgodwyd yn Sain Ffagan, yn arweiniad i’r neuadd agored a’i tho. Fy "
              "ailgread i yw’r uchderau, y toeau, y porthdy, y mur a’r dodrefn."),
         ],
         srcs=[("Royal Commission (Coflein), the llys at Aber, the house excavated at Pen y Mwd", "https://coflein.gov.uk/en/site/309171"),
               ("Royal Commission (Coflein), the Pen y Bryn enclosure", "https://coflein.gov.uk/en/site/93697"),
               ("Gwynedd Archaeological Trust, report 86: Tŷ’n y Mwd excavation and plans", "https://www.walesher1974.org/her/groups/GAT/media/GAT_Reports/GATreport_086_compressed.pdf"),
               ("Gwynedd Archaeological Trust, report 1562: the hall building sequence", "https://www.walesher1974.org/her/groups/GAT/media/GAT_Reports/GATreport_1562_compressed.pdf#page=40"),
               ("Cadw, North Wales and Snowdonia trail: Aber’s llys and maerdref", "https://cadw.gov.wales/sites/default/files/2019-05/North%20Wales%20Snowdonia%20National%20Park_EN.pdf#page=4"),
               ("C. T. Martin (ed.), Registrum Epistolarum Fratris Johannis Peckham, vol. II, letter CCCLVII", "https://books.google.com/books?id=hSYBAAAAQAAJ"),
               ("Amgueddfa Cymru, Llys Llywelyn, the medieval court at St Fagans", "https://museum.wales/collections/historic-buildings/19/Llys-Llywelyn--Medieval-Court/")]),
]
BY_PLACE = {r["place"]: r for r in RECONS}
BY_ID = {r["id"]: r for r in RECONS}
_STATIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "recon")


def _v(rid):
    """A number that changes when the viewer does, so browsers fetch the new one."""
    p = os.path.join(_STATIC, rid, "index.html")
    if not os.path.exists(p):
        return "0"
    import hashlib
    with open(p, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:10]


def _pv(rid):
    """A number that changes when the front picture does, so browsers fetch the new one."""
    p = os.path.join(_STATIC, rid, "poster.webp")
    if not os.path.exists(p):
        return "0"
    import hashlib
    with open(p, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]


def ready(grp=None):
    """The reconstructions whose files are in place. grp "castle", "court", "abbey" or "ancient" gives one group."""
    return [r for r in RECONS if os.path.exists(os.path.join(_STATIC, r["id"], "index.html"))
            and (grp is None or r.get("group", "castle") == grp)]


def place_block(pid, bi, e):
    """The "In 3D" box for a place page ('' when the place has none). On a Welsh page JS adds "cy" to the viewer's address,
    so the viewer, in the page or full screen, shows its notes, stop words and help in Cymraeg (tools/recon_cy/, 4 Dec 2026)."""
    r = BY_PLACE.get(pid)
    if not r or r not in ready():
        return ""
    rid, url = r["id"], f'/recon/{r["id"]}/index.html?v={_v(r["id"])}'
    about = "".join(f"<p>{bi(a, b)}</p>" for a, b in r["about"])
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)} ↗</a></li>' for t, u in r["srcs"])
    return (f'<div class="rc-box" id="in-3d"><h2 class="sub-h">{bi("In 3D: " + r["title"][0], r["title"][1] + ", mewn 3D")}</h2>'
            f'<div class="rc-stage" data-src="{e(url)}"><img src="recon/{rid}/poster.webp?v={_pv(rid)}" alt="{e("In 3D: " + r["title"][0] + "‖" + r["title"][1] + ", mewn 3D")}" width="1200" height="800" loading="lazy" decoding="async">'
            f'<div class="rc-go"><button type="button" class="btn solid">{bi("Explore in 3D", "Crwydro mewn 3D")} →</button>'
            f'<a class="btn" href="{e(url)}#go" target="_blank" rel="noopener">{bi("Open full screen", "Agor ar y sgrin gyfan")} ↗</a>'
            f'<small class="rc-full">{bi("Best Viewed on a PC in Full Screen", "Gorau ar Gyfrifiadur ar Sgrin Gyfan")}</small>'   # Ifan, 3 Dec 2026: on every 3D box ("on a PC in", 5 Dec)
            f'<small>{bi(f"About {r["mb"]} MB to load: best on Wi-Fi.", f"Tua {r["mb"]} MB i’w lwytho: gorau ar Wi-Fi.")}</small></div></div>'
            f'{about}<p>{bi("What I built it from:", "O beth y’i hadeiladais:")}</p><ul class="rc-srcs">{srcs}</ul></div>')


def cards(bi, e, grp="castle"):
    """Cards for courts.html, one per reconstruction in the group, linking to its own page court-<id>.html (/en/3d/<id>)."""
    return "".join(cards_one(r, bi, e) for r in ready(grp))


def near_cards(lat, lon, places, bi, e, within=10):
    """Town pages: a card for each reconstruction within `within` km of the town (Ifan, 25 Nov 2026: put each one on its
    relevant pages). places maps place id -> place row (lat, lon). '' when none is near."""
    import math
    out = ""
    for r in ready():
        p = places.get(r["place"]) or (r if "lat" in r else None)  # a model with no place page gives its own lat/lon
        if not p or p.get("lat") is None:
            continue
        if math.hypot((lat - p["lat"]) * 111.2, (lon - p["lon"]) * 111.2 * math.cos(math.radians(lat))) <= within:
            out += cards_one(r, bi, e)
    return f'<div class="play-grid">{out}</div>' if out else ""


def cards_one(r, bi, e):
    return (f'<a class="p-card rv p-llys" href="court-{r["id"]}.html" data-era="{r["era"]}"><span class="p-pic">'
            f'<img src="{TH.thumb(f"recon/{r["id"]}/poster.webp", 400)}?v={_pv(r["id"])}" alt="" loading="lazy" decoding="async"></span>'
            f'<span class="p-ico" aria-hidden="true">3D</span>'
            f'<div class="p-txt"><h3>{bi(*r["title"])}</h3><p>{bi(*r["card"])}</p></div></a>')


JS = """<script>if(/^\\/cy\\//.test(location.pathname))document.querySelectorAll('.rc-stage,a[href*="/recon/"]').forEach(function(x){
var k=x.dataset&&x.dataset.src?'src':'href',u=k=='src'?x.dataset.src:x.getAttribute('href');if(/[?#&]cy\\b/.test(u))return;var i=u.indexOf('#');
u=i<0?u+(u.indexOf('?')<0?'?':'&')+'cy':u.slice(0,i)+(u.slice(0,i).indexOf('?')<0?'?':'&')+'cy'+u.slice(i);k=='src'?x.dataset.src=u:x.setAttribute('href',u);});
document.querySelectorAll('.rc-stage').forEach(function(s){var b=s.querySelector('button');b&&b.addEventListener('click',function(){
var f=document.createElement('iframe');f.src=s.dataset.src;f.title=s.querySelector('img').alt;f.allow='fullscreen';f.setAttribute('allowfullscreen','');
s.innerHTML='';s.appendChild(f);s.classList.add('on');document.documentElement.classList.add('r3d-on');f.focus();});});
/* While a 3D viewer (or its notes, which sit inside it) is on screen, the page's floating chapter bar and back-to-top button
   step aside so they never cover the model, its words or its buttons (outside audit, 6 Dec 2026). */
(function(){var st=document.querySelectorAll('.rc-stage');if(!st.length||!('IntersectionObserver' in window))return;var on=new Set();
var io=new IntersectionObserver(function(es){es.forEach(function(x){x.isIntersecting?on.add(x.target):on.delete(x.target);});
document.documentElement.classList.toggle('r3d-in-view',on.size>0);},{threshold:0.05});st.forEach(function(s){io.observe(s);});})();</script>"""

CSS = """
.rc-box { margin: 2.2rem 0 }
.rc-stage { position: relative; aspect-ratio: 16 / 9; border-radius: 10px; overflow: hidden; background: #1a211c }
.rc-stage img { width: 100%; height: 100%; object-fit: cover; display: block }
.rc-go { position: absolute; inset: auto 0 0; display: flex; flex-wrap: wrap; gap: .6rem; align-items: center; padding: 1rem; background: linear-gradient(0deg, #101918e6, transparent) }
.rc-go small { color: #f1eadb; width: 100% }
.rc-go small.rc-full { font-weight: 700; margin-bottom: -.4rem }
html:not(.js) .rc-go { display: none }  /* without JavaScript the viewer cannot run: the picture and the words stay (audit, 11 Dec 2026) */
.rc-stage.on { aspect-ratio: auto; height: min(82vh, 760px) }
.rc-stage iframe { width: 100%; height: 100%; border: 0; display: block }
@media (max-width: 700px) { .rc-stage.on { height: 80vh } .rc-stage { aspect-ratio: 4 / 3 } }
html.r3d-in-view .toc-pill, html.r3d-in-view .to-top { display: none !important }  /* never over a 3D viewer (audit 6 Dec 2026) */
@media (max-width: 900px) { html.r3d-on .nav { position: relative } }  /* once a viewer is open on a phone, the menu bar stops floating over its notes and Close button (whole-site audit, 16 Dec 2026, M02) */
.rc-credit { margin: .6rem 0 1rem }
.rc-srcs { display: grid; gap: .4rem; padding-left: 1.2rem; font-size: .95rem }
"""
