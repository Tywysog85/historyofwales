"""The fuller event pages of Wales today, part one (age "today": from the Yes vote of 1997 to Welsh made official, 2011):
see src/event_long.py for the format.
Every source in CITES was opened and read before it went in (EDITORIAL.md, "Sources beside the claims").
"""
from refs import P, B, W, JOHN_DAVIES, JOHNES
from refs2 import (ENCYC, KOM)
from ylolfa import (TRYWERYN_DAWN)
from event_long_modern_c import (ABERFAN_BOOK, ANCIENT_TONGUE)

C = "https://creativecommons.org/licenses/"
SA3, SA4, SA2, SA25, SA1, BY3, BY4, BY2, BY25 = (
    ("CC BY-SA 3.0", C + "by-sa/3.0"), ("CC BY-SA 4.0", C + "by-sa/4.0"), ("CC BY-SA 2.0", C + "by-sa/2.0"),
    ("CC BY-SA 2.5", C + "by-sa/2.5"), ("CC BY-SA 1.0", C + "by-sa/1.0"), ("CC BY 3.0", C + "by/3.0"),
    ("CC BY 4.0", C + "by/4.0"), ("CC BY 2.0", C + "by/2.0"), ("CC BY 2.5", C + "by/2.5"))
PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/deed.en")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


def _wiki(t, note_en, note_cy, slug):
    return dict(short=("Wikipedia", "Wikipedia"), t=t, by=("Wikipedia", "Wikipedia"), note=(note_en, note_cy),
                url="https://en.wikipedia.org/wiki/" + slug, lang="en")






WALES_SAYS_YES = (B, "Richard Wyn Jones and Roger Scully", "Wales Says Yes: Devolution and the 2011 Welsh Referendum",
                  "University of Wales Press, 2012",
                  "The referendum that gave the Assembly its full law-making powers.",
                  "Y refferendwm a roddodd ei bwerau deddfu llawn i’r Cynulliad.")
REDESIGNING = (B, "Kevin Morgan and Geoff Mungham", "Redesigning Democracy: The Making of the Welsh Assembly", "Seren, 2000",
               "From the narrow Yes of 1997 to the first Assembly.",
               "O’r Ie o drwch blewyn yn 1997 hyd at y Cynulliad cyntaf.")
SENEDD_SITE = (W, "Senedd Cymru", "The Welsh Parliament", "senedd.wales",
               "The Senedd’s own pages on its work, its building and its history.",
               "Tudalennau’r Senedd ei hun ar ei gwaith, ei hadeilad a’i hanes.", "https://senedd.wales/")
LEWIS_WMC = (W, "Gwyneth Lewis", "Wales Millennium Centre", "gwynethlewis.com",
             "The poet on the words she wrote for the front of the Centre.",
             "Y bardd ar y geiriau a ysgrifennodd ar gyfer blaen y Ganolfan.",
             "https://gwynethlewis.com/site/wales-millennium-centre-gwyneth-lewis/")
UNESCO_PONT = (W, "UNESCO World Heritage Centre", "Pontcysyllte Aqueduct and Canal", "whc.unesco.org",
               "The World Heritage listing of Telford’s aqueduct and eleven miles of canal.",
               "Rhestriad Treftadaeth y Byd traphont Telford ac un filltir ar ddeg o gamlas.",
               "https://whc.unesco.org/en/list/1303")



CITES = {
    "ta-yes97-wiki": _wiki(
        "1997 Welsh devolution referendum",
        "Held on 18 September 1997; voters chose between “I agree there should be a Welsh Assembly” and its opposite; 559,419 voted Yes, 50.30 per cent, and 552,698 No, 49.70 per cent, a majority of 6,721, on a turnout of 50.22 per cent; 11 of the 22 council areas voted Yes; Carmarthenshire, 65.5 per cent Yes, was the area on which “everything in fact hung”; Ron Davies had guided Labour’s policy on the Assembly; the result led to the Government of Wales Act 1998 and the National Assembly in 1999.",
        "Fe’i cynhaliwyd ar 18 Medi 1997; dewisai’r pleidleiswyr rhwng “Rwy’n cytuno y dylid cael Cynulliad i Gymru” a’i wrthwyneb; pleidleisiodd 559,419 Ie, 50.30 y cant, a 552,698 Na, 49.70 y cant, mwyafrif o 6,721, gyda 50.22 y cant yn pleidleisio; pleidleisiodd 11 o’r 22 ardal cyngor Ie; Sir Gaerfyrddin, 65.5 y cant Ie, oedd yr ardal y dibynnai popeth arni; Ron Davies a lywiodd bolisi Llafur ar y Cynulliad; arweiniodd y canlyniad at Ddeddf Llywodraeth Cymru 1998 a’r Cynulliad Cenedlaethol yn 1999.",
        "1997_Welsh_devolution_referendum"),
    "ta-aberfan-wiki": _wiki(
        "Aberfan disaster",
        "£150,000 was taken from the disaster fund towards removing the tips; the trustees accepted because there was no other way to have the tips removed, and S. O. Davies voted against and resigned; in 1997 Ron Davies, Secretary of State for Wales in the new Labour government, repaid the £150,000, with nothing for inflation or interest; in 2007 the Welsh Government gave £1.5 million to the Aberfan Memorial Charity and £500,000 to the Aberfan Education Charity.",
        "Cymerwyd £150,000 o gronfa’r trychineb at symud y tomenni; cytunodd yr ymddiriedolwyr am nad oedd ffordd arall o gael gwared â’r tomenni, a phleidleisiodd S. O. Davies yn erbyn ac ymddiswyddo; yn 1997 talodd Ron Davies, Ysgrifennydd Gwladol Cymru yn y llywodraeth Lafur newydd, y £150,000 yn ôl, heb ddim am chwyddiant na llog; yn 2007 rhoddodd Llywodraeth Cymru £1.5 miliwn i Elusen Goffa Aberfan a £500,000 i Elusen Addysg Aberfan.",
        "Aberfan_disaster"),
    "ta-gowa-wiki": _wiki(
        "Government of Wales Act 1998",
        "The Act became law on 31 July 1998; it created the National Assembly for Wales as a corporate body, with 40 members elected for constituencies by first past the post and 20 from regional lists, 60 in all; it could make secondary legislation in devolved fields, such as health, education, housing and transport, taking over powers that had belonged to the Secretary of State for Wales; it also created the Auditor General for Wales; full primary law-making powers came later, through the Government of Wales Act 2006.",
        "Daeth y Ddeddf yn gyfraith ar 31 Gorffennaf 1998; creodd Gynulliad Cenedlaethol Cymru yn gorff corfforaethol, gyda 40 aelod wedi’u hethol dros etholaethau drwy’r cyntaf i’r felin ac 20 o restrau rhanbarthol, 60 i gyd; gallai wneud is-ddeddfwriaeth mewn meysydd datganoledig, fel iechyd, addysg, tai a thrafnidiaeth, gan gymryd pwerau a fu gan Ysgrifennydd Gwladol Cymru; creodd hefyd Archwilydd Cyffredinol Cymru; daeth pwerau deddfu llawn yn ddiweddarach, drwy Ddeddf Llywodraeth Cymru 2006.",
        "Government_of_Wales_Act_1998"),
    "ta-99-wiki": _wiki(
        "1999 National Assembly for Wales election",
        "Held on Thursday 6 May 1999, with a turnout of 46.3 per cent; Labour won 28 of the 60 seats, Plaid Cymru 17, the Conservatives 9 and the Liberal Democrats 6; Plaid Cymru took the Labour heartlands of Rhondda, Islwyn and Llanelli; Alun Michael of Labour became the first First Secretary.",
        "Fe’i cynhaliwyd ddydd Iau 6 Mai 1999, gyda 46.3 y cant yn pleidleisio; enillodd Llafur 28 o’r 60 sedd, Plaid Cymru 17, y Ceidwadwyr 9 a’r Democratiaid Rhyddfrydol 6; cipiodd Plaid Cymru gadarnleoedd Llafur y Rhondda, Islwyn a Llanelli; daeth Alun Michael o’r Blaid Lafur yn Brif Ysgrifennydd cyntaf.",
        "1999_National_Assembly_for_Wales_election"),
    "ta-stadium-wiki": _wiki(
        "Millennium Stadium",
        "Opened on 26 June 1999, when Wales beat South Africa 29–19 before 29,000 people; built on the site of the National Stadium at Cardiff Arms Park and turned from west–east to north–south; it seats 73,931; its retractable roof made it the second stadium in Europe with one, after the Amsterdam Arena; it cost £121 million, £46 million from the Millennium Commission; it held seven matches of the 1999 Rugby World Cup, including the final, in which Australia beat France 35–12; it hosted the FA Cup finals from 2001 to 2006 while Wembley was rebuilt; since 2016 it has been called the Principality Stadium.",
        "Agorwyd ar 26 Mehefin 1999, pan gurodd Cymru Dde Affrica 29–19 o flaen 29,000 o bobl; fe’i codwyd ar safle’r Stadiwm Cenedlaethol ym Mharc yr Arfau a’i throi o’r gorllewin–dwyrain i’r gogledd–de; mae’n dal 73,931; gyda’i tho sy’n cau hi oedd yr ail stadiwm yn Ewrop ag un, ar ôl Arena Amsterdam; costiodd £121 miliwn, £46 miliwn gan Gomisiwn y Mileniwm; cynhaliodd saith gêm yng Nghwpan Rygbi’r Byd 1999, gan gynnwys y rownd derfynol, pan gurodd Awstralia Ffrainc 35–12; cynhaliodd rowndiau terfynol Cwpan FA Lloegr o 2001 hyd 2006 tra ailgodwyd Wembley; ers 2016 fe’i gelwir yn Stadiwm Principality.",
        "Millennium_Stadium"),
    "ta-03-wiki": _wiki(
        "2003 National Assembly for Wales election",
        "Held on 1 May 2003; Labour won 30 seats, Plaid Cymru 12, the Conservatives 11, the Liberal Democrats 6 and John Marek’s party 1; “Of the 60 members elected, 30 were male and 30 were female”; Rhodri Morgan stayed First Minister.",
        "Fe’i cynhaliwyd ar 1 Mai 2003; enillodd Llafur 30 sedd, Plaid Cymru 12, y Ceidwadwyr 11, y Democratiaid Rhyddfrydol 6 a phlaid John Marek 1; o’r 60 aelod a etholwyd, roedd 30 yn ddynion a 30 yn fenywod; parhaodd Rhodri Morgan yn Brif Weinidog.",
        "2003_National_Assembly_for_Wales_election"),
    "ta-senedd-women": dict(
        short=("Senedd Cymru", "Senedd Cymru"), t="Failure as a nation to celebrate the contribution of our women",
        by=("Elin Jones AM, Llywydd, Senedd blog", "Elin Jones AC, y Llywydd, blog y Senedd"),
        note=("“In 2003, our Assembly was the first legislature in the world to elect the same number of women and men”; equal opportunities were among the founding principles of the Assembly in 1999.",
              "Yn 2003 ein Cynulliad ni oedd y ddeddfwrfa gyntaf yn y byd i ethol yr un nifer o fenywod a dynion; roedd cyfle cyfartal ymhlith egwyddorion sylfaenol y Cynulliad yn 1999."),
        url="https://senedd.wales/senedd-now/senedd-blog/failure-as-a-nation-to-celebrate-the-contribution-of-our-women-y-llywydd-elin-jones-am/", lang="en"),
    "ta-wmc-wiki": _wiki(
        "Wales Millennium Centre",
        "The first phase opened over the weekend of 26–28 November 2004; designed by Jonathan Adams of Percy Thomas Architects; its walls are of Welsh slate in many colours, purple from Penrhyn, blue from Cwt y Bugail, green from Nantlle, grey from Llechwedd and black from Corris, under a dome of stainless steel; above the entrance are Gwyneth Lewis’s lines “CREU GWIR FEL GWYDR O FFWRNAIS AWEN” and “IN THESE STONES HORIZONS SING”; it is home to Welsh National Opera, the BBC National Orchestra of Wales, National Dance Company Wales, Literature Wales, the Urdd and others; the Donald Gordon Theatre seats about 1,897.",
        "Agorodd y rhan gyntaf dros benwythnos 26–28 Tachwedd 2004; fe’i cynlluniwyd gan Jonathan Adams o Percy Thomas Architects; mae ei waliau o lechi Cymru o sawl lliw, porffor o’r Penrhyn, glas o Gwt y Bugail, gwyrdd o Nantlle, llwyd o Lechwedd a du o Gorris, dan gromen o ddur gwrthstaen; uwchben y fynedfa mae llinellau Gwyneth Lewis, “CREU GWIR FEL GWYDR O FFWRNAIS AWEN” ac “IN THESE STONES HORIZONS SING”; mae’n gartref i Opera Cenedlaethol Cymru, Cerddorfa Genedlaethol Gymreig y BBC, Cwmni Dawns Cenedlaethol Cymru, Llenyddiaeth Cymru, yr Urdd ac eraill; mae Theatr Donald Gordon yn dal tua 1,897.",
        "Wales_Millennium_Centre"),
    "ta-wmc-lewis": dict(
        short=("Gwyneth Lewis", "Gwyneth Lewis"), t="Wales Millennium Centre",
        by=("Gwyneth Lewis, gwynethlewis.com", "Gwyneth Lewis, gwynethlewis.com"),
        note=("“My biggest poem”; the Welsh means “Creating truth like glass from inspiration’s furnace”; the English words “should not simply be a translation of the Welsh” but have their own message; the slate front reminded her of “the horizons just beyond Penarth Head”; the windows that make the letters stand for a poetry that is clear, fragile and precious.",
              "“Fy ngherdd fwyaf”; ystyr y Gymraeg yw creu gwirionedd fel gwydr o ffwrnais yr awen; ni ddylai’r geiriau Saesneg fod yn gyfieithiad yn unig o’r Gymraeg ond bod â’u neges eu hunain; atgoffodd y llechi ar y blaen hi o’r gorwelion y tu hwnt i Drwyn Penarth; mae’r ffenestri sy’n ffurfio’r llythrennau’n cynrychioli barddoniaeth glir, fregus a gwerthfawr."),
        url="https://gwynethlewis.com/site/wales-millennium-centre-gwyneth-lewis/", lang="en"),
    "ta-05-wiki": _wiki(
        "2005 Six Nations Championship",
        "Wales won all five matches, 151 points for and 77 against, and “won the Grand Slam, their first since 1978”, their ninth, with their eighteenth Triple Crown; they beat England on 5 February at the Millennium Stadium, their first win over England since 1999, and Ireland on 19 March, their first win over Ireland at the Millennium Stadium; Gareth Thomas was captain and Mike Ruddock coach.",
        "Enillodd Cymru bob un o’r pum gêm, 151 o bwyntiau o blaid a 77 yn erbyn, ac ennill y Gamp Lawn, y gyntaf ers 1978, eu nawfed, gyda’u deunawfed Goron Driphlyg; curwyd Lloegr ar 5 Chwefror yn Stadiwm y Mileniwm, y fuddugoliaeth gyntaf dros Loegr ers 1999, ac Iwerddon ar 19 Mawrth, y fuddugoliaeth gyntaf dros Iwerddon yn Stadiwm y Mileniwm; Gareth Thomas oedd y capten a Mike Ruddock yr hyfforddwr.",
        "2005_Six_Nations_Championship"),
    "ta-05-nzherald": dict(
        short=("New Zealand Herald", "New Zealand Herald"), t="Welsh win first grand slam in 27 years",
        by=("New Zealand Herald, March 2005", "New Zealand Herald, Mawrth 2005"),
        note=("Wales beat Ireland 32–20 at the Millennium Stadium before “a raucous home crowd of 74,500”, with Stephen Jones scoring 16 points; on the way they beat England 11–9, Italy 38–8 in Rome, France 24–18 in Paris after coming from behind, and Scotland 46–22 at Murrayfield; Mike Ruddock’s side played with “attacking flair”, and against Scotland gave “a first-half performance of pace and brio”.",
              "Curodd Cymru Iwerddon 32–20 yn Stadiwm y Mileniwm o flaen torf gartref swnllyd o 74,500, a Stephen Jones yn sgorio 16 pwynt; ar y ffordd curwyd Lloegr 11–9, yr Eidal 38–8 yn Rhufain, Ffrainc 24–18 ym Mharis ar ôl bod ar ei hôl hi, a’r Alban 46–22 yn Murrayfield; chwaraeai tîm Mike Ruddock gyda dawn ymosodol, ac yn erbyn yr Alban rhoesant hanner cyntaf llawn cyflymder a hwyl."),
        url="https://nzherald.co.nz/sport/rugby/welsh-win-first-grand-slam-in-27-years/I2NR4TEUZPO4UXIA2OVN43CRRI", lang="en"),
    "ta-seneddbldg-wiki": _wiki(
        "Senedd building",
        "Designed by the Richard Rogers Partnership after an international competition; opened by Queen Elizabeth II on St David’s Day, 1 March 2006; about 1,000 tonnes of Welsh slate were used, the rolling ceiling is of western red cedar from Canada, and the members’ desks and the seats of the public gallery are of Welsh oak; a wind-driven cowl above the roof turns to air the circular debating chamber, the Siambr; rainwater from the roof flushes the toilets, pipes 100 metres down draw on the warmth of the earth, and a boiler burns waste wood; the architects aimed for a transparent, open design, and the first and second floors are open to the public; it cost £69.6 million.",
        "Fe’i cynlluniwyd gan Richard Rogers Partnership wedi cystadleuaeth ryngwladol; fe’i hagorwyd gan y Frenhines Elizabeth II ar Ddydd Gŵyl Dewi, 1 Mawrth 2006; defnyddiwyd tua 1,000 tunnell o lechi Cymru, mae’r nenfwd tonnog o gedrwydd coch gorllewinol o Ganada, ac mae desgiau’r aelodau a seddau’r oriel gyhoeddus o dderw Cymreig; mae cwfl uwchben y to’n troi gyda’r gwynt i awyru’r siambr drafod gron, y Siambr; mae dŵr glaw o’r to’n fflysio’r toiledau, mae pibellau 100 metr i lawr yn tynnu ar wres y ddaear, ac mae boeler yn llosgi pren gwastraff; anelodd y penseiri at gynllun tryloyw ac agored, ac mae’r llawr cyntaf a’r ail ar agor i’r cyhoedd; costiodd £69.6 miliwn.",
        "Senedd_building"),
    "ta-rx-sochealth": dict(
        short=("Socialist Health Association", "Y Gymdeithas Iechyd Sosialaidd"), t="The first ten years of free prescriptions in Wales",
        by=("Vaughan Gething, Cabinet Secretary for Health, April 2017", "Vaughan Gething, Ysgrifennydd y Cabinet dros Iechyd, Ebrill 2017"),
        note=("“Wales was the first health service in the UK to abolish prescription charges in 2007”; “I’m proud that we were the first of the home nations to take the step”; the NHS in Scotland and Northern Ireland later did the same.",
              "Cymru oedd y gwasanaeth iechyd cyntaf yn y Deyrnas Unedig i ddileu taliadau presgripsiwn, yn 2007; balch ein bod ni’n gyntaf o wledydd Prydain i gymryd y cam; yn ddiweddarach gwnaeth y GIG yn yr Alban a Gogledd Iwerddon yr un peth."),
        url="https://sochealth.co.uk/2017/04/20/first-ten-years-free-prescriptions-wales", lang="en"),
    "ta-rx-wiki": _wiki(
        "Prescription charges",
        "“Charges were abolished by NHS Wales in 2007”; Northern Ireland followed in 2010 and Scotland in 2011, while England still charges for each item.",
        "Diddymwyd y taliadau gan GIG Cymru yn 2007; dilynodd Gogledd Iwerddon yn 2010 a’r Alban yn 2011, tra bo Lloegr yn dal i godi tâl am bob eitem.",
        "Prescription_charges"),
    "ta-08-wiki": _wiki(
        "2008 Six Nations Championship",
        "Wales won all five matches, 148 points for and 66 against, for their tenth Grand Slam and nineteenth Triple Crown, under the coach Warren Gatland and the captain Ryan Jones; their win at Twickenham was their first there for 20 years; they conceded only two tries, “the tightest ever defence in the Six Nations”; the Grand Slam was sealed against France in Cardiff on 15 March 2008; Shane Williams scored six tries, was Player of the Championship, and against France scored his 41st try for Wales, a new record.",
        "Enillodd Cymru bob un o’r pum gêm, 148 o bwyntiau o blaid a 66 yn erbyn, am eu degfed Camp Lawn a’u pedwaredd Goron Driphlyg ar bymtheg, dan yr hyfforddwr Warren Gatland a’r capten Ryan Jones; eu buddugoliaeth yn Twickenham oedd y gyntaf yno ers 20 mlynedd; dim ond dau gais a ildiwyd, yr amddiffyn tynnaf erioed yn y Chwe Gwlad; selwyd y Gamp Lawn yn erbyn Ffrainc yng Nghaerdydd ar 15 Mawrth 2008; sgoriodd Shane Williams chwe chais, ef oedd Chwaraewr y Bencampwriaeth, ac yn erbyn Ffrainc sgoriodd ei 41ain cais dros Gymru, record newydd.",
        "2008_Six_Nations_Championship"),
    "ta-ryder-wiki": _wiki(
        "2010 Ryder Cup",
        "Played from 1 to 4 October 2010 on the Twenty Ten Course at the Celtic Manor Resort, Newport, the first Ryder Cup held in Wales; Europe, captained by Colin Montgomerie, beat the United States, captained by Corey Pavin, by 14½ to 13½; heavy rain meant the last session was played on a Monday, a first in the history of the Ryder Cup; Graeme McDowell beat Hunter Mahan 3 & 1 to win back the Cup for Europe.",
        "Fe’i chwaraewyd o 1 hyd 4 Hydref 2010 ar gwrs y Twenty Ten yng Ngwesty’r Celtic Manor, Casnewydd, y Cwpan Ryder cyntaf yng Nghymru; curodd Ewrop, dan gapteiniaeth Colin Montgomerie, yr Unol Daleithiau, dan Corey Pavin, o 14½ i 13½; oherwydd glaw trwm chwaraewyd y sesiwn olaf ar ddydd Llun, y tro cyntaf yn hanes Cwpan Ryder; curodd Graeme McDowell Hunter Mahan 3 a 1 i ennill y Cwpan yn ôl i Ewrop.",
        "2010_Ryder_Cup"),
    "ta-11-wiki": _wiki(
        "2011 Welsh devolution referendum",
        "Held on 3 March 2011 on the question “Do you want the Assembly now to be able to make laws on all matters in the 20 subject areas it has powers for?”; 517,132 voted Yes, 63.49 per cent, and 297,380 No; 21 of the 22 council areas voted Yes, Monmouthshire voting No by 320 votes, and Gwynedd gave the highest Yes, 76.03 per cent; the Assembly could now make laws in all its 20 subject areas without the agreement of the UK Parliament; the First Minister, Carwyn Jones, said: “Today an old nation came of age.”",
        "Fe’i cynhaliwyd ar 3 Mawrth 2011 ar y cwestiwn a ddylai’r Cynulliad allu gwneud deddfau ar bob mater yn yr 20 maes pwnc y mae ganddo bwerau drostynt; pleidleisiodd 517,132 Ie, 63.49 y cant, a 297,380 Na; pleidleisiodd 21 o’r 22 ardal cyngor Ie, a Sir Fynwy yn pleidleisio Na o 320 o bleidleisiau, a Gwynedd a roddodd yr Ie uchaf, 76.03 y cant; gallai’r Cynulliad yn awr wneud deddfau yn ei holl 20 maes heb gytundeb Senedd y Deyrnas Unedig; meddai’r Prif Weinidog, Carwyn Jones: “Today an old nation came of age.”",
        "2011_Welsh_devolution_referendum"),
    "ta-measure-wiki": _wiki(
        "Welsh Language (Wales) Measure 2011",
        "Passed unanimously by the Assembly on 7 December 2010 and given Royal Assent on 9 February 2011; it gave Welsh official status in Wales and laid down that “the Welsh language must not be treated less favourably than the English language”; it abolished the Welsh Language Board and created a Welsh Language Commissioner, the first being Meri Huws, appointed on 5 October 2011; language standards were to replace the Welsh language schemes of 1993; Bethan Williams of Cymdeithas yr Iaith said: “Through this measure we have won official status for the language.”",
        "Fe’i pasiwyd yn unfrydol gan y Cynulliad ar 7 Rhagfyr 2010 a chafodd Gydsyniad Brenhinol ar 9 Chwefror 2011; rhoddodd statws swyddogol i’r Gymraeg yng Nghymru a gosod na ddylid trin y Gymraeg yn llai ffafriol na’r Saesneg; diddymodd Fwrdd yr Iaith Gymraeg a chreu Comisiynydd y Gymraeg, a’r cyntaf oedd Meri Huws, a benodwyd ar 5 Hydref 2011; roedd safonau iaith i ddisodli cynlluniau iaith 1993; meddai Bethan Williams o Gymdeithas yr Iaith: drwy’r mesur hwn rydym wedi ennill statws swyddogol i’r iaith.",
        "Welsh_Language_(Wales)_Measure_2011"),
    "ta-pont-wiki": _wiki(
        "Pontcysyllte Aqueduct",
        "Inscribed on the UNESCO World Heritage List on 27 June 2009 as “Pontcysyllte Aqueduct and Canal”; the site is about 11 miles (18 km) of unbroken waterway, from the Horseshoe Falls on the Dee near Llangollen to Gledrid Bridge near Rhoswiel, and takes in the older Chirk Aqueduct; the aqueduct is 307 metres long and 39 metres above the river, with a cast-iron trough on iron arched ribs, and its mortar was made of lime, water and ox blood; it is “the longest aqueduct in Great Britain” and the highest canal aqueduct in the world.",
        "Fe’i rhoddwyd ar Restr Treftadaeth y Byd UNESCO ar 27 Mehefin 2009 fel “Traphont Ddŵr a Chamlas Pontcysyllte”; mae’r safle’n tua 11 milltir (18 km) o ddyfrffordd ddi-dor, o Raeadr y Bedol ar Ddyfrdwy ger Llangollen hyd Bont Gledrid ger Rhoswiel, ac mae’n cynnwys Traphont y Waun, sy’n hŷn; mae’r draphont yn 307 metr o hyd a 39 metr uwchben yr afon, gyda chafn haearn bwrw ar asennau bwaog o haearn, a gwnaed ei morter o galch, dŵr a gwaed ych; hi yw’r draphont ddŵr hwyaf ym Mhrydain a’r draphont gamlas uchaf yn y byd.",
        "Pontcysyllte_Aqueduct"),
}

LONG = {}

LONG["Yes to devolution"] = dict(
    top="map",
    figs={
        'map': fig('Welsh devolution referendum result by county, 1997.png', 'Paasikivi', SA4, 'How each county voted in the referendum of 1997', 'Sut y pleidleisiodd pob sir yn refferendwm 1997', 857, 1024),
        'tenyears': fig('10 Years Since Referendum on Devolution, 18 September 2007 10 Mlynedd Ers y Refferendwm ar Ddatganoli 18 Medi 2007 (6305687403).jpg', 'Senedd Cymru', BY2, 'Marking ten years since the referendum, at the Assembly, 18 September 2007', 'Nodi deng mlynedd ers y refferendwm, yn y Cynulliad, 18 Medi 2007', 2896, 1944),
        'sails': fig('Sails 1997 by Richard Thornton - Cardiff Bay - geograph.org.uk - 1612101.jpg', 'Mick Lobb', SA2, 'Sails 1997, by Richard Thornton, in Cardiff Bay', 'Hwyliau 1997, gan Richard Thornton, ym Mae Caerdydd', 425, 640),
    },
    en=[
        "On 18 September 1997 the people of Wales were asked once more whether they wanted an Assembly of their own. This time, by the narrowest of margins, they said yes.[[cite:ta-yes97-wiki]]",
        "|| Polling day | 18 September 1997",
        "|| Yes | 559,419, or 50.3 per cent",
        "|| No | 552,698, or 49.7 per cent",
        "|| Majority | 6,721 votes",
        "## Eighteen years after 1979",
        "In 1979 four out of five voters had turned an Assembly down. Now the two sides were almost level, and the Yes side won by 6,721 votes on a turnout of just over half.[[cite:mc-79-wiki]][[cite:ta-yes97-wiki]]",
        "!! tenyears",
        "## Carmarthenshire decides",
        "Eleven of the twenty-two council areas voted Yes. The count came down to Carmarthenshire, the area on which “everything in fact hung”, and it voted Yes by 65.5 per cent.[[cite:ta-yes97-wiki]]",
        "!! sails",
        "## What followed",
        "Ron Davies had shaped Labour’s plans for the Assembly. The vote led to the Government of Wales Act 1998 and to the first National Assembly in 1999.[[cite:ta-yes97-wiki]]",
    ],
    cy=[
        "Ar 18 Medi 1997 gofynnwyd i bobl Cymru unwaith eto a oeddent am gael Cynulliad eu hunain. Y tro hwn, o drwch blewyn, dywedasant ie.[[cite:ta-yes97-wiki]]",
        "|| Diwrnod pleidleisio | 18 Medi 1997",
        "|| Ie | 559,419, neu 50.3 y cant",
        "|| Na | 552,698, neu 49.7 y cant",
        "|| Mwyafrif | 6,721 o bleidleisiau",
        "## Deunaw mlynedd wedi 1979",
        "Yn 1979 roedd pedwar o bob pum pleidleisiwr wedi gwrthod Cynulliad. Erbyn hyn roedd y ddwy ochr bron yn gyfartal, ac enillodd yr Ie o 6,721 o bleidleisiau, gydag ychydig dros hanner yn pleidleisio.[[cite:mc-79-wiki]][[cite:ta-yes97-wiki]]",
        "!! tenyears",
        "## Sir Gaerfyrddin sy’n penderfynu",
        "Pleidleisiodd un ar ddeg o’r dwy ardal cyngor ar hugain Ie. Daeth y cyfrif i lawr i Sir Gaerfyrddin, yr ardal y dibynnai popeth arni, a phleidleisiodd hi Ie o 65.5 y cant.[[cite:ta-yes97-wiki]]",
        "!! sails",
        "## Yr hyn a ddilynodd",
        "Ron Davies oedd wedi llunio cynlluniau Llafur ar gyfer y Cynulliad. Arweiniodd y bleidlais at Ddeddf Llywodraeth Cymru 1998 a’r Cynulliad Cenedlaethol cyntaf yn 1999.[[cite:ta-yes97-wiki]]",
    ],
    refs=[REDESIGNING, JOHNES, JOHN_DAVIES],
)

LONG["Aberfan’s money returned"] = dict(
    top="plaque",
    figs={
        'plaque': fig('Aberfan Memorial Garden, Pantglas 2.jpg', 'Angela llewellyn', SA4, 'A wall plaque in the memorial garden at Pantglas', 'Plac ar wal yr ardd goffa ym Mhantglas', 2304, 1728),
        'rain': fig('Mynwent Aberfan Cemetery, Wales on a rainy day - Sept 2024 10.png', 'Llywelyn2000', SA4, 'Aberfan cemetery on a day of rain, 2024', 'Mynwent Aberfan ar ddiwrnod glawog, 2024', 3840, 2160),
        'dedication': fig('Aberfan Memorial Garden dedication plaque - 3031769 afe588eb.jpg', 'Jaggery', SA2, 'The plaque that dedicates the memorial garden', 'Y plac sy’n cysegru’r ardd goffa', 640, 356),
    },
    en=[
        "In 1997 Ron Davies, the new Secretary of State for Wales, paid back to the Aberfan Disaster Fund the £150,000 that had been taken from it to clear away the tips.[[cite:ta-aberfan-wiki]]",
        "|| Taken | £150,000, to remove the tips",
        "|| Paid back | 1997, by Ron Davies",
        "|| Interest | None",
        "|| In 2007 | £2 million from the Assembly",
        "## Money given for the children",
        "People everywhere gave to the fund after the disaster, and it reached £1.75 million. From it £150,000 was taken towards the cost of removing the tips that still stood above the village.[[cite:aberfan-bar]][[cite:ta-aberfan-wiki]]",
        "The trustees agreed only because there was no other way to have the tips taken away. One of them, S. O. Davies, voted against and resigned.[[cite:ta-aberfan-wiki]]",
        "!! rain",
        "## Repaid at last",
        "Nearly thirty years on, Ron Davies returned the £150,000, though nothing was added for inflation or interest.[[cite:ta-aberfan-wiki]]",
        "In 2007 the Assembly made up the difference, giving £1.5 million to the Aberfan Memorial Charity and £500,000 to the Aberfan Education Charity.[[cite:aberfan-oxford-2007]][[cite:ta-aberfan-wiki]]",
        "!! dedication",
    ],
    cy=[
        "Yn 1997 talodd Ron Davies, Ysgrifennydd Gwladol newydd Cymru, yn ôl i Gronfa Trychineb Aberfan y £150,000 a gymerwyd ohoni i glirio’r tomenni.[[cite:ta-aberfan-wiki]]",
        "|| Cymerwyd | £150,000, i symud y tomenni",
        "|| Talwyd yn ôl | 1997, gan Ron Davies",
        "|| Llog | Dim",
        "|| Yn 2007 | £2 filiwn gan y Cynulliad",
        "## Arian a roddwyd dros y plant",
        "Rhoddodd pobl ym mhobman i’r gronfa wedi’r trychineb, a chyrhaeddodd £1.75 miliwn. Ohoni cymerwyd £150,000 at gost symud y tomenni a safai o hyd uwchben y pentref.[[cite:aberfan-bar]][[cite:ta-aberfan-wiki]]",
        "Cytunodd yr ymddiriedolwyr dim ond am nad oedd ffordd arall o gael gwared â’r tomenni. Pleidleisiodd un ohonynt, S. O. Davies, yn erbyn ac ymddiswyddo.[[cite:ta-aberfan-wiki]]",
        "!! rain",
        "## Wedi’i dalu’n ôl o’r diwedd",
        "Bron i ddeng mlynedd ar hugain yn ddiweddarach, talodd Ron Davies y £150,000 yn ôl, er na ychwanegwyd dim am chwyddiant na llog.[[cite:ta-aberfan-wiki]]",
        "Yn 2007 gwnaeth y Cynulliad iawn am y gwahaniaeth, gan roi £1.5 miliwn i Elusen Goffa Aberfan a £500,000 i Elusen Addysg Aberfan.[[cite:aberfan-oxford-2007]][[cite:ta-aberfan-wiki]]",
        "!! dedication",
    ],
    refs=[ABERFAN_BOOK, JOHNES],
)

LONG["The Government of Wales Act"] = dict(
    top="tyhywel",
    figs={
        'tyhywel': fig('Tŷ Hywel, Cardiff Bay - geograph.org.uk - 1971836.jpg', 'Jaggery', SA2, 'Tŷ Hywel in Cardiff Bay, the Assembly’s first home', 'Tŷ Hywel ym Mae Caerdydd, cartref cyntaf y Cynulliad', 640, 612),
        'siambrhywel': fig('Siambr Hywel debating chamber, Tŷ Hywel.jpg', 'National Assembly for Wales', BY2, 'Siambr Hywel, the chamber inside Tŷ Hywel', 'Siambr Hywel, y siambr y tu mewn i Dŷ Hywel', 5184, 3456),
    },
    en=[
        "On 31 July 1998 the Government of Wales Act became law, and the National Assembly for Wales was brought into being.[[cite:ta-gowa-wiki]]",
        "|| Became law | 31 July 1998",
        "|| Created | The National Assembly for Wales",
        "|| Members | 60: 40 for constituencies, 20 from regional lists",
        "|| Also created | The Auditor General for Wales",
        "## Sixty members",
        "Forty members were to be elected for constituencies by first past the post, and twenty more from regional lists, sixty in all.[[cite:ta-gowa-wiki]]",
        "!! siambrhywel",
        "## The powers of the Secretary of State",
        "The Assembly took over powers that had belonged to the Secretary of State for Wales, in fields such as health, education, housing and transport, and could make secondary legislation in them.[[cite:ta-gowa-wiki]]",
        "## A first step",
        "Primary laws were still made at Westminster. Full law-making powers came later, beginning with the Government of Wales Act 2006.[[cite:ta-gowa-wiki]]",
    ],
    cy=[
        "Ar 31 Gorffennaf 1998 daeth Deddf Llywodraeth Cymru yn gyfraith, a chrëwyd Cynulliad Cenedlaethol Cymru.[[cite:ta-gowa-wiki]]",
        "|| Daeth yn gyfraith | 31 Gorffennaf 1998",
        "|| Creodd | Gynulliad Cenedlaethol Cymru",
        "|| Aelodau | 60: 40 dros etholaethau, 20 o restrau rhanbarthol",
        "|| Creodd hefyd | Archwilydd Cyffredinol Cymru",
        "## Trigain aelod",
        "Roedd deugain aelod i’w hethol dros etholaethau drwy’r cyntaf i’r felin, ac ugain arall o restrau rhanbarthol, trigain i gyd.[[cite:ta-gowa-wiki]]",
        "!! siambrhywel",
        "## Pwerau’r Ysgrifennydd Gwladol",
        "Cymerodd y Cynulliad bwerau a fu gan Ysgrifennydd Gwladol Cymru, mewn meysydd fel iechyd, addysg, tai a thrafnidiaeth, a gallai wneud is-ddeddfwriaeth ynddynt.[[cite:ta-gowa-wiki]]",
        "## Cam cyntaf",
        "Yn San Steffan y gwneid y prif ddeddfau o hyd. Daeth pwerau deddfu llawn yn ddiweddarach, gan ddechrau gyda Deddf Llywodraeth Cymru 2006.[[cite:ta-gowa-wiki]]",
    ],
    refs=[REDESIGNING, SENEDD_SITE, JOHN_DAVIES],
)

LONG["The first Assembly election"] = dict(
    top="cynulliad",
    figs={
        'cynulliad': fig('Cynulliad Cenedlaethol Cymru, Tŷ Hywel, Bae Caerdydd.jpg', 'Senedd Cymru', BY2, 'Tŷ Hywel, where the Assembly first sat', 'Tŷ Hywel, lle bu’r Cynulliad yn eistedd gyntaf', 800, 533),
        'bridges': fig('Bridges between Senedd and Crickhowell House.jpg', 'Seth Whales', PD, 'The bridges joining Tŷ Hywel to the Senedd', 'Y pontydd sy’n cysylltu Tŷ Hywel â’r Senedd', 2816, 2112),
    },
    en=[
        "On Thursday 6 May 1999 Wales went to the polls to elect a national body of its own for the very first time.[[cite:ta-99-wiki]]",
        "|| Polling day | 6 May 1999",
        "|| Turnout | 46.3 per cent",
        "|| Seats | Labour 28, Plaid Cymru 17, Conservatives 9, Liberal Democrats 6",
        "|| First Secretary | Alun Michael",
        "## Sixty members",
        "Labour won 28 of the 60 seats, three short of a majority. Plaid Cymru won 17, the Conservatives 9 and the Liberal Democrats 6.[[cite:ta-99-wiki]]",
        "## Plaid in the valleys",
        "The great surprise came in the Labour heartlands, where Plaid Cymru took Rhondda, Islwyn and Llanelli.[[cite:ta-99-wiki]]",
        "!! bridges",
        "## The first First Secretary",
        "Alun Michael of Labour became the first to lead the new Assembly’s government, with the title of First Secretary.[[cite:ta-99-wiki]]",
    ],
    cy=[
        "Ddydd Iau 6 Mai 1999 aeth Cymru i’r blychau pleidleisio i ethol corff cenedlaethol ei hun am y tro cyntaf erioed.[[cite:ta-99-wiki]]",
        "|| Diwrnod pleidleisio | 6 Mai 1999",
        "|| Pleidleisiodd | 46.3 y cant",
        "|| Seddau | Llafur 28, Plaid Cymru 17, Ceidwadwyr 9, Democratiaid Rhyddfrydol 6",
        "|| Prif Ysgrifennydd | Alun Michael",
        "## Trigain aelod",
        "Enillodd Llafur 28 o’r 60 sedd, dair yn brin o fwyafrif. Enillodd Plaid Cymru 17, y Ceidwadwyr 9 a’r Democratiaid Rhyddfrydol 6.[[cite:ta-99-wiki]]",
        "## Y Blaid yn y cymoedd",
        "Daeth y syndod mawr yng nghadarnleoedd Llafur, lle cipiodd Plaid Cymru y Rhondda, Islwyn a Llanelli.[[cite:ta-99-wiki]]",
        "!! bridges",
        "## Y Prif Ysgrifennydd cyntaf",
        "Alun Michael o’r Blaid Lafur oedd y cyntaf i arwain llywodraeth y Cynulliad newydd, gyda’r teitl Prif Ysgrifennydd.[[cite:ta-99-wiki]]",
    ],
    refs=[REDESIGNING, SENEDD_SITE, JOHNES],
)

LONG["The Millennium Stadium"] = dict(
    top="stadiwm",
    figs={
        'stadiwm': fig('Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg', 'Peter Broster', BY2, 'The Millennium Stadium, Stadiwm y Mileniwm, in 2005', 'Stadiwm y Mileniwm yn 2005', 1280, 960),
        'building': fig('Construction of Millennium Stadium, Cardiff.jpg', 'Mooganic', BY2, 'The stadium beside the Taff', 'Y stadiwm ar lan Taf', 2076, 1460),
    },
    en=[
        "On 26 June 1999 the Millennium Stadium opened in the heart of Cardiff, and Wales marked the day by beating South Africa 29–19.[[cite:ta-stadium-wiki]]",
        "|| Opened | 26 June 1999",
        "|| Seats | 73,931",
        "|| Roof | Closes over the pitch",
        "|| Cost | £121 million",
        "## On the old Arms Park",
        "The stadium was built where the National Stadium at Cardiff Arms Park had stood, and was turned round to lie north to south instead of west to east.[[cite:ta-stadium-wiki]]",
        "!! building",
        "## A roof that closes",
        "Its roof can be drawn across the pitch, which made it only the second stadium in Europe able to do so, after the Amsterdam Arena.[[cite:ta-stadium-wiki]]",
        "## The world comes to Cardiff",
        "That autumn it held seven matches of the Rugby World Cup, the final among them, won by Australia against France. From 2001 to 2006, while Wembley was being rebuilt, the FA Cup final was played here too.[[cite:ta-stadium-wiki]]",
    ],
    cy=[
        "Ar 26 Mehefin 1999 agorodd Stadiwm y Mileniwm yng nghanol Caerdydd, a nododd Cymru’r diwrnod drwy guro De Affrica 29–19.[[cite:ta-stadium-wiki]]",
        "|| Agorwyd | 26 Mehefin 1999",
        "|| Seddau | 73,931",
        "|| To | Yn cau dros y cae",
        "|| Cost | £121 miliwn",
        "## Ar yr hen Barc yr Arfau",
        "Codwyd y stadiwm lle safai’r Stadiwm Cenedlaethol ym Mharc yr Arfau, a’i throi i orwedd o’r gogledd i’r de yn hytrach nag o’r gorllewin i’r dwyrain.[[cite:ta-stadium-wiki]]",
        "!! building",
        "## To sy’n cau",
        "Gellir tynnu ei tho dros y cae, ac felly hi oedd yr ail stadiwm yn unig yn Ewrop a allai wneud hynny, ar ôl Arena Amsterdam.[[cite:ta-stadium-wiki]]",
        "## Y byd yn dod i Gaerdydd",
        "Yr hydref hwnnw cynhaliodd saith gêm yng Nghwpan Rygbi’r Byd, gan gynnwys y rownd derfynol, a enillwyd gan Awstralia yn erbyn Ffrainc. O 2001 hyd 2006, tra oedd Wembley’n cael ei hailgodi, chwaraewyd rownd derfynol Cwpan FA Lloegr yma hefyd.[[cite:ta-stadium-wiki]]",
    ],
    refs=[JOHNES, ENCYC],
)

LONG["Half and half"] = dict(
    top="chamber",
    figs={
        'chamber': fig('Debating chamber of the Welsh Assembly (2006).jpg', 'UKWiki at English Wikipedia', PD, 'The debating chamber of the Assembly in 2006', 'Siambr drafod y Cynulliad yn 2006', 2304, 1728),
        'siambr': fig('Senedd Cymru siambr.jpg', 'Senedd Cymru', BY4, 'The Siambr of the Senedd today', 'Siambr y Senedd heddiw', 8162, 5441),
    },
    en=[
        "At the Assembly election of 1 May 2003 Wales elected thirty women and thirty men, and so became the first legislature in the world to elect equal numbers of each.[[cite:ta-03-wiki]][[cite:ta-senedd-women]]",
        "|| Polling day | 1 May 2003",
        "|| Women | 30 of 60",
        "|| Men | 30 of 60",
        "|| A world first | Equal numbers in a legislature",
        "## Thirty and thirty",
        "“Of the 60 members elected, 30 were male and 30 were female.” Labour won 30 seats, Plaid Cymru 12, the Conservatives 11 and the Liberal Democrats 6, and Rhodri Morgan stayed on as First Minister.[[cite:ta-03-wiki]]",
        "!! siambr",
        "## Equal from the start",
        "Equal opportunities had been among the founding principles of the Assembly in 1999. Since 2003, the Llywydd Elin Jones has written, the Assembly has always had a higher share of women members than the House of Commons, the Scottish Parliament or the Northern Ireland Assembly.[[cite:ta-senedd-women]]",
    ],
    cy=[
        "Yn etholiad y Cynulliad ar 1 Mai 2003 etholodd Cymru ddeg ar hugain o fenywod a deg ar hugain o ddynion, a dod felly’n ddeddfwrfa gyntaf y byd i ethol yr un nifer o’r ddau.[[cite:ta-03-wiki]][[cite:ta-senedd-women]]",
        "|| Diwrnod pleidleisio | 1 Mai 2003",
        "|| Menywod | 30 o 60",
        "|| Dynion | 30 o 60",
        "|| Y cyntaf yn y byd | Niferoedd cyfartal mewn deddfwrfa",
        "## Deg ar hugain a deg ar hugain",
        "O’r 60 aelod a etholwyd, roedd 30 yn ddynion a 30 yn fenywod. Enillodd Llafur 30 sedd, Plaid Cymru 12, y Ceidwadwyr 11 a’r Democratiaid Rhyddfrydol 6, ac arhosodd Rhodri Morgan yn Brif Weinidog.[[cite:ta-03-wiki]]",
        "!! siambr",
        "## Cyfartal o’r dechrau",
        "Roedd cyfle cyfartal ymhlith egwyddorion sylfaenol y Cynulliad yn 1999. Ers 2003, ysgrifennodd y Llywydd Elin Jones, mae cyfran y menywod yn y Cynulliad wedi bod yn uwch bob amser nag yn Nhŷ’r Cyffredin, Senedd yr Alban neu Gynulliad Gogledd Iwerddon.[[cite:ta-senedd-women]]",
    ],
    refs=[SENEDD_SITE, JOHNES],
)

LONG["The Wales Millennium Centre"] = dict(
    top="centre",
    figs={
        'centre': fig('Wales Millennium Centre, Cardiff Bay.jpg', 'The wub', SA4, 'The Wales Millennium Centre, Cardiff Bay', 'Canolfan Mileniwm Cymru, Bae Caerdydd', 3535, 1988),
        'welsh': fig('Wales Millennium Centre at Night (Welsh).jpg', 'Michael', PD, 'Creu gwir fel gwydr o ffwrnais awen, lit up at night', 'Creu gwir fel gwydr o ffwrnais awen, wedi’i oleuo gyda’r nos', 4032, 2268),
        'english': fig('Wales Millennium Centre at Night (English).jpg', 'Michael', PD, 'In these stones horizons sing, the English line', 'In these stones horizons sing, y llinell Saesneg', 4032, 2268),
    },
    en=[
        "Over the weekend of 26 to 28 November 2004 the Wales Millennium Centre opened in Cardiff Bay, a home for the arts built of the slate of Wales.[[cite:ta-wmc-wiki]]",
        "|| Opened | 26–28 November 2004",
        "|| Architect | Jonathan Adams, of Percy Thomas Architects",
        "|| Walls | Welsh slate from five quarries",
        "|| Words | By Gwyneth Lewis",
        "## Slate from every quarter",
        "The walls are banded with slate of many colours: purple from Penrhyn, blue from Cwt y Bugail, green from Nantlle, grey from Llechwedd and black from Corris, under a dome of steel.[[cite:ta-wmc-wiki]]",
        "## Creu gwir fel gwydr",
        "Across the front, in letters made of windows, runs the poet Gwyneth Lewis’s Welsh line, Creu gwir fel gwydr o ffwrnais awen, “Creating truth like glass from inspiration’s furnace”. She called it “my biggest poem”.[[cite:ta-wmc-lewis]][[cite:ta-wmc-wiki]]",
        "!! welsh",
        "Beside it is a line in English, In these stones horizons sing. It is not a translation: she wanted the English to carry a message of its own, and the layers of slate reminded her of “the horizons just beyond Penarth Head”.[[cite:ta-wmc-lewis]]",
        "!! english",
        "## A home for the arts",
        "The Centre is home to Welsh National Opera, the BBC National Orchestra of Wales, National Dance Company Wales, Literature Wales and the Urdd, among others.[[cite:ta-wmc-wiki]]",
    ],
    cy=[
        "Dros benwythnos 26 i 28 Tachwedd 2004 agorodd Canolfan Mileniwm Cymru ym Mae Caerdydd, cartref i’r celfyddydau wedi’i godi o lechi Cymru.[[cite:ta-wmc-wiki]]",
        "|| Agorwyd | 26–28 Tachwedd 2004",
        "|| Pensaer | Jonathan Adams, o Percy Thomas Architects",
        "|| Waliau | Llechi Cymru o bum chwarel",
        "|| Geiriau | Gan Gwyneth Lewis",
        "## Llechi o bob cwr",
        "Mae’r waliau’n stribedi o lechi o sawl lliw: porffor o’r Penrhyn, glas o Gwt y Bugail, gwyrdd o Nantlle, llwyd o Lechwedd a du o Gorris, dan gromen o ddur.[[cite:ta-wmc-wiki]]",
        "## Creu gwir fel gwydr",
        "Ar draws y blaen, mewn llythrennau o ffenestri, mae llinell Gymraeg y bardd Gwyneth Lewis, Creu gwir fel gwydr o ffwrnais awen. Ei cherdd fwyaf, meddai hi.[[cite:ta-wmc-lewis]][[cite:ta-wmc-wiki]]",
        "!! welsh",
        "Wrth ei hochr mae llinell Saesneg, In these stones horizons sing. Nid cyfieithiad mohoni: roedd am i’r Saesneg gario’i neges ei hun, ac atgoffodd haenau’r llechi hi o’r gorwelion y tu hwnt i Drwyn Penarth.[[cite:ta-wmc-lewis]]",
        "!! english",
        "## Cartref i’r celfyddydau",
        "Mae’r Ganolfan yn gartref i Opera Cenedlaethol Cymru, Cerddorfa Genedlaethol Gymreig y BBC, Cwmni Dawns Cenedlaethol Cymru, Llenyddiaeth Cymru a’r Urdd, ymhlith eraill.[[cite:ta-wmc-wiki]]",
    ],
    refs=[LEWIS_WMC, ENCYC],
)

LONG["Grand Slam"] = dict(
    top="arms",
    figs={
        'arms': fig('"Principality" Stadium, Cardiff, Wales - geograph.org.uk - 5895691.jpg', 'David Hallam-Jones', SA2, 'The national stadium in Cardiff, from the river', 'Y stadiwm cenedlaethol yng Nghaerdydd, o’r afon', 3019, 1794),
        'westgate': fig('Principality Stadium view from Westgate Street, Cardiff.jpg', 'Dominic Nelson', SA4, 'The stadium from Westgate Street', 'Y stadiwm o Heol y Porth', 3806, 2592),
    },
    en=[
        "On 19 March 2005 Wales beat Ireland 32–20 in Cardiff and won their first Grand Slam since 1978, ending a wait of twenty-seven years.[[cite:ta-05-nzherald]][[cite:ta-05-wiki]]",
        "|| Final match | Wales 32, Ireland 20, 19 March 2005",
        "|| Captain | Gareth Thomas",
        "|| Coach | Mike Ruddock",
        "|| Points | 151 for, 77 against",
        "## Five from five",
        "The campaign began with an 11–9 win over England on 5 February, Wales’s first against them since 1999. Italy were beaten 38–8 in Rome, France 24–18 in Paris after Wales had come from behind, and Scotland 46–22 at Murrayfield.[[cite:ta-05-nzherald]][[cite:ta-05-wiki]]",
        "!! westgate",
        "## The last day",
        "Before “a raucous home crowd of 74,500” at the Millennium Stadium, Wales beat Ireland 32–20, with Stephen Jones scoring 16 points. It was their ninth Grand Slam, and it came with their eighteenth Triple Crown.[[cite:ta-05-nzherald]][[cite:ta-05-wiki]]",
        "## Rugby with flair",
        "Mike Ruddock’s side won it with “attacking flair”, and in Scotland their first half was “a performance of pace and brio”.[[cite:ta-05-nzherald]]",
    ],
    cy=[
        "Ar 19 Mawrth 2005 curodd Cymru Iwerddon 32–20 yng Nghaerdydd ac ennill eu Camp Lawn gyntaf ers 1978, gan roi diwedd ar aros o saith mlynedd ar hugain.[[cite:ta-05-nzherald]][[cite:ta-05-wiki]]",
        "|| Gêm olaf | Cymru 32, Iwerddon 20, 19 Mawrth 2005",
        "|| Capten | Gareth Thomas",
        "|| Hyfforddwr | Mike Ruddock",
        "|| Pwyntiau | 151 o blaid, 77 yn erbyn",
        "## Pump o bump",
        "Dechreuodd yr ymgyrch gyda buddugoliaeth 11–9 dros Loegr ar 5 Chwefror, y gyntaf yn eu herbyn ers 1999. Curwyd yr Eidal 38–8 yn Rhufain, Ffrainc 24–18 ym Mharis wedi i Gymru ddod o’r tu ôl, a’r Alban 46–22 yn Murrayfield.[[cite:ta-05-nzherald]][[cite:ta-05-wiki]]",
        "!! westgate",
        "## Y diwrnod olaf",
        "O flaen torf swnllyd o 74,500 yn Stadiwm y Mileniwm, curodd Cymru Iwerddon 32–20, a Stephen Jones yn sgorio 16 pwynt. Hon oedd eu nawfed Camp Lawn, a daeth gyda’u deunawfed Goron Driphlyg.[[cite:ta-05-nzherald]][[cite:ta-05-wiki]]",
        "## Rygbi â dawn",
        "Enillodd tîm Mike Ruddock hi gyda dawn ymosodol, ac yn yr Alban roedd eu hanner cyntaf yn llawn cyflymder a hwyl.[[cite:ta-05-nzherald]]",
    ],
    refs=[JOHNES, ENCYC],
)


LONG["Liverpool says sorry"] = dict(
    top="dam",
    figs={
        'dam': fig('Llyn Celyn dam and tower w.JPG', 'Velela', PD, 'Llyn Celyn, with its dam and tower', 'Llyn Celyn, gyda’i argae a’i dŵr', 1296, 972),
        'chapel': fig('Memorial chapel and gravestones of Capel Celyn, drowned in Tryweryn valley (1537163).jpg', 'Geoff Charles', SA4, 'The memorial chapel and gravestones of Capel Celyn, photographed by Geoff Charles in 1973', 'Capel coffa a cherrig beddau Capel Celyn, wedi’u tynnu gan Geoff Charles yn 1973', 1828, 1200),
        'townhall': fig('Liverpool Town Hall front 2018.jpg', 'Rodhullandemu', SA4, 'Liverpool Town Hall', 'Neuadd y Dref Lerpwl', 4498, 3413),
    },
    en=[
        "On 19 October 2005, forty years after Llyn Celyn was opened, Liverpool City Council voted to apologise to Wales for the drowning of the Tryweryn valley.[[cite:bbc-tryweryn-2005]][[cite:mb-tryweryn-wiki]]",
        "|| Date | 19 October 2005",
        "|| The vote | Unanimous",
        "|| Forty years on | Llyn Celyn was opened in October 1965",
        "|| Welcomed by | The First Minister, Rhodri Morgan",
        "## What Wales remembered",
        "Liverpool had taken its scheme through Parliament by a private bill, so that it would not need planning consent from Welsh councils. Of the 36 Welsh MPs, 35 opposed it and the other did not vote.[[cite:mb-tryweryn-wiki]]",
        "When the lake was opened in October 1965, the ceremony lasted less than three minutes, because protesters had cut the microphone wires.[[cite:mb-llyncelyn-wiki]]",
        "!! chapel",
        "## “The right time to say sorry”",
        "Mike Storey, the leader of the council, said: “What happened to the people in the valleys was wrong and I think now is the right time to say sorry.”[[cite:bbc-tryweryn-roderick]]",
        "The council voted for the apology unanimously. Rhodri Morgan welcomed it, and Elfyn Llwyd said it should be accepted in the way it was offered.[[cite:bbc-tryweryn-2005]]",
        "!! townhall",
        "## Where the road began",
        "The BBC’s Vaughan Roderick wrote that week: “It would not be an exaggeration to say that the road to the National Assembly for Wales began in Tryweryn.”[[cite:bbc-tryweryn-roderick]]",
    ],
    cy=[
        "Ar 19 Hydref 2005, ddeugain mlynedd wedi agor Llyn Celyn, pleidleisiodd Cyngor Dinas Lerpwl i ymddiheuro i Gymru am foddi cwm Tryweryn.[[cite:bbc-tryweryn-2005]][[cite:mb-tryweryn-wiki]]",
        "|| Dyddiad | 19 Hydref 2005",
        "|| Y bleidlais | Unfrydol",
        "|| Deugain mlynedd wedyn | Agorwyd Llyn Celyn ym mis Hydref 1965",
        "|| Croesawyd gan | Y Prif Weinidog, Rhodri Morgan",
        "## Yr hyn a gofiai Cymru",
        "Roedd Lerpwl wedi gyrru ei chynllun drwy’r Senedd drwy fesur preifat, fel na fyddai angen caniatâd cynllunio gan gynghorau Cymru. O’r 36 aelod seneddol Cymreig, gwrthwynebodd 35 ac ni phleidleisiodd y llall.[[cite:mb-tryweryn-wiki]]",
        "Pan agorwyd y llyn ym mis Hydref 1965, parodd y seremoni lai na thri munud, am fod protestwyr wedi torri gwifrau’r meicroffon.[[cite:mb-llyncelyn-wiki]]",
        "!! chapel",
        "## “Yr amser iawn i ddweud sori”",
        "Meddai Mike Storey, arweinydd y cyngor: “What happened to the people in the valleys was wrong and I think now is the right time to say sorry”, roedd yr hyn a ddigwyddodd i bobl y cymoedd yn anghywir, a dyma’r amser iawn i ymddiheuro.[[cite:bbc-tryweryn-roderick]]",
        "Pleidleisiodd y cyngor dros yr ymddiheuriad yn unfrydol. Croesawodd Rhodri Morgan ef, a dywedodd Elfyn Llwyd y dylid ei dderbyn yn y modd y’i cynigiwyd.[[cite:bbc-tryweryn-2005]]",
        "!! townhall",
        "## Lle dechreuodd y ffordd",
        "Ysgrifennodd Vaughan Roderick o’r BBC yr wythnos honno na fyddai’n gor-ddweud honni mai yn Nhryweryn y dechreuodd y ffordd i Gynulliad Cenedlaethol Cymru.[[cite:bbc-tryweryn-roderick]]",
    ],
    refs=[TRYWERYN_DAWN, JOHNES],
)

LONG["The Senedd building opens"] = dict(
    top="front",
    figs={
        'front': fig('The Senedd, Cardiff Bay, South Wales. Frontage.jpg', 'Rosser1954', SA4, 'The front of the Senedd, Cardiff Bay', 'Blaen y Senedd, Bae Caerdydd', 4896, 2752),
        'ceiling': fig('Nenfwd y Senedd - The Senedd ceiling - geograph.org.uk - 1341800.jpg', 'Ceri Thomas', SA2, 'The timber ceiling of the Senedd', 'Nenfwd pren y Senedd', 640, 465),
        'inside': fig('Senedd building interior (53217215243).jpg', 'Senedd Cymru', BY2, 'Inside the Senedd building', 'Y tu mewn i adeilad y Senedd', 3648, 3522),
    },
    en=[
        "On St David’s Day, 1 March 2006, the Senedd building was opened in Cardiff Bay, a new home for the debates of the nation, made of Welsh slate and timber.[[cite:ta-seneddbldg-wiki]]",
        "|| Opened | 1 March 2006, St David’s Day",
        "|| Architects | Richard Rogers Partnership",
        "|| Slate | About 1,000 tonnes from Wales",
        "|| Chamber | The Siambr, round, under a turning cowl",
        "## Slate, cedar and Welsh oak",
        "Some 1,000 tonnes of Welsh slate went into the building. The rolling ceiling is of western red cedar, and the members’ desks and the seats of the public gallery are made of Welsh oak.[[cite:ta-seneddbldg-wiki]]",
        "!! ceiling",
        "## Open to the people",
        "The architects wanted a building that people could see into. The first and second floors are open to the public, and from the gallery anyone can look down into the round Siambr where the members debate.[[cite:ta-seneddbldg-wiki]]",
        "!! inside",
        "## Built to last",
        "Above the chamber a cowl turns with the wind to let in fresh air. Rain from the roof flushes the toilets, pipes a hundred metres down draw on the warmth of the earth, and a boiler burns waste wood.[[cite:ta-seneddbldg-wiki]]",
    ],
    cy=[
        "Ar Ddydd Gŵyl Dewi, 1 Mawrth 2006, agorwyd adeilad y Senedd ym Mae Caerdydd, cartref newydd i drafodaethau’r genedl, wedi’i wneud o lechi a phren.[[cite:ta-seneddbldg-wiki]]",
        "|| Agorwyd | 1 Mawrth 2006, Dydd Gŵyl Dewi",
        "|| Penseiri | Richard Rogers Partnership",
        "|| Llechi | Tua 1,000 tunnell o Gymru",
        "|| Siambr | Y Siambr, yn grwn, dan gwfl sy’n troi",
        "## Llechi, cedrwydd a derw Cymreig",
        "Aeth tua 1,000 tunnell o lechi Cymru i’r adeilad. Mae’r nenfwd tonnog o gedrwydd coch gorllewinol, a desgiau’r aelodau a seddau’r oriel gyhoeddus wedi’u gwneud o dderw Cymreig.[[cite:ta-seneddbldg-wiki]]",
        "!! ceiling",
        "## Ar agor i’r bobl",
        "Roedd y penseiri am gael adeilad y gallai pobl weld i mewn iddo. Mae’r llawr cyntaf a’r ail ar agor i’r cyhoedd, ac o’r oriel gall unrhyw un edrych i lawr i’r Siambr gron lle mae’r aelodau’n trafod.[[cite:ta-seneddbldg-wiki]]",
        "!! inside",
        "## Wedi’i adeiladu i bara",
        "Uwchben y siambr mae cwfl yn troi gyda’r gwynt i adael awyr iach i mewn. Mae glaw o’r to’n fflysio’r toiledau, pibellau gan metr i lawr yn tynnu ar wres y ddaear, a boeler yn llosgi pren gwastraff.[[cite:ta-seneddbldg-wiki]]",
    ],
    refs=[SENEDD_SITE, JOHNES],
)

LONG["Free prescriptions"] = dict(
    top="llandysul",
    figs={
        'llandysul': fig('Allied Pharmacy Llandysul.jpg', 'Sionk', SA4, 'A pharmacy in Llandysul, Ceredigion', 'Fferyllfa yn Llandysul, Ceredigion', 1200, 900),
        'crynant': fig('M W Phillips Chemist shop in Crynant - geograph.org.uk - 6359196.jpg', 'Jaggery', SA2, 'The chemist’s shop in Crynant', 'Siop fferyllydd y Creunant', 1503, 1600),
    },
    en=[
        "In 2007 Wales abolished prescription charges, the first health service in the United Kingdom to make every prescription free.[[cite:ta-rx-sochealth]][[cite:ta-rx-wiki]]",
        "|| Charges ended | 2007",
        "|| First | Of the four home nations",
        "|| Northern Ireland | Followed in 2010",
        "|| Scotland | Followed in 2011",
        "## First of the home nations",
        "Looking back after ten years, the health secretary Vaughan Gething wrote: “I’m proud that we were the first of the home nations to take the step.”[[cite:ta-rx-sochealth]]",
        "!! crynant",
        "## Others follow",
        "Northern Ireland did the same in 2010 and Scotland in 2011. In England a charge is still made for each item.[[cite:ta-rx-wiki]]",
    ],
    cy=[
        "Yn 2007 diddymodd Cymru daliadau presgripsiwn, y gwasanaeth iechyd cyntaf yn y Deyrnas Unedig i wneud pob presgripsiwn yn rhad ac am ddim.[[cite:ta-rx-sochealth]][[cite:ta-rx-wiki]]",
        "|| Daeth y taliadau i ben | 2007",
        "|| Cyntaf | O bedair gwlad Prydain",
        "|| Gogledd Iwerddon | Dilynodd yn 2010",
        "|| Yr Alban | Dilynodd yn 2011",
        "## Y gyntaf o wledydd Prydain",
        "Wrth edrych yn ôl wedi deng mlynedd, ysgrifennodd yr Ysgrifennydd Iechyd Vaughan Gething ei fod yn falch mai ni oedd y gyntaf o wledydd Prydain i gymryd y cam.[[cite:ta-rx-sochealth]]",
        "!! crynant",
        "## Eraill yn dilyn",
        "Gwnaeth Gogledd Iwerddon yr un peth yn 2010 a’r Alban yn 2011. Yn Lloegr codir tâl o hyd am bob eitem.[[cite:ta-rx-wiki]]",
    ],
    refs=[JOHNES, SENEDD_SITE],
)

LONG["Grand Slam 2008"] = dict(
    top="team",
    figs={
        'team': fig('Wales rugby team.jpg', 'ezioman', BY2, 'The Wales team at the Millennium Stadium, February 2008', 'Tîm Cymru yn Stadiwm y Mileniwm, Chwefror 2008', 3072, 2304),
        'shane': fig('Shane Williams - David Griffiths.jpg', 'David Griffiths', BY4, 'Shane Williams, the top try scorer of 2008', 'Shane Williams, prif sgoriwr ceisiau 2008', 4654, 6366),
    },
    en=[
        "On 15 March 2008 Wales beat France in Cardiff to complete the Grand Slam, their second in four seasons.[[cite:ta-08-wiki]][[cite:ta-05-wiki]]",
        "|| Sealed | 15 March 2008, against France in Cardiff",
        "|| Coach | Warren Gatland",
        "|| Captain | Ryan Jones",
        "|| Tries conceded | Two",
        "## Twickenham at last",
        "At Twickenham Wales won for the first time in twenty years.[[cite:ta-08-wiki]]",
        "## A wall in defence",
        "In five matches Wales let in only two tries, the tightest defence the Six Nations had ever seen. They scored 148 points and conceded 66.[[cite:ta-08-wiki]]",
        "!! shane",
        "## Shane Williams",
        "Shane Williams scored six tries and was named Player of the Championship. Against France he scored his 41st try for Wales, more than any Welshman before him.[[cite:ta-08-wiki]]",
    ],
    cy=[
        "Ar 15 Mawrth 2008 curodd Cymru Ffrainc yng Nghaerdydd i gwblhau’r Gamp Lawn, eu hail mewn pedwar tymor.[[cite:ta-08-wiki]][[cite:ta-05-wiki]]",
        "|| Selwyd | 15 Mawrth 2008, yn erbyn Ffrainc yng Nghaerdydd",
        "|| Hyfforddwr | Warren Gatland",
        "|| Capten | Ryan Jones",
        "|| Ceisiau a ildiwyd | Dau",
        "## Twickenham o’r diwedd",
        "Yn Twickenham enillodd Cymru am y tro cyntaf ers ugain mlynedd.[[cite:ta-08-wiki]]",
        "## Mur wrth amddiffyn",
        "Mewn pum gêm dim ond dau gais a ildiodd Cymru, yr amddiffyn tynnaf a welodd y Chwe Gwlad erioed. Sgoriasant 148 o bwyntiau ac ildio 66.[[cite:ta-08-wiki]]",
        "!! shane",
        "## Shane Williams",
        "Sgoriodd Shane Williams chwe chais a’i enwi’n Chwaraewr y Bencampwriaeth. Yn erbyn Ffrainc sgoriodd ei 41ain cais dros Gymru, mwy nag unrhyw Gymro o’i flaen.[[cite:ta-08-wiki]]",
    ],
    refs=[JOHNES, ENCYC],
)

LONG["Pontcysyllte, World Heritage"] = dict(
    top="aqueduct",
    figs={
        'aqueduct': fig('Pontcysyllte Aqueduct from the south end.jpg', 'DeFacto', SA4, 'Pontcysyllte Aqueduct from its south end', 'Traphont Pontcysyllte o’i phen deheuol', 4517, 3019),
        'chirk': fig('Chirk Aqueduct.jpg', 'DeFacto', SA4, 'The Chirk Aqueduct, also part of the World Heritage Site', 'Traphont y Waun, sydd hefyd yn rhan o Safle Treftadaeth y Byd', 4829, 3082),
        'smile': fig('"Smile please" The Pontcysyllte Aqueduct - geograph.org.uk - 2981680.jpg', 'John M Wheatley', SA2, 'Pontcysyllte Aqueduct in 2008', 'Traphont Pontcysyllte yn 2008', 1600, 1191),
    },
    en=[
        "On 27 June 2009 UNESCO named Pontcysyllte Aqueduct and eleven miles of the canal around it a World Heritage Site.[[cite:ta-pont-wiki]]",
        "|| Inscribed | 27 June 2009",
        "|| Site | About 11 miles of canal, Horseshoe Falls to Gledrid Bridge",
        "|| Aqueduct | 307 metres long, 39 metres high",
        "|| Built | 1795–1805, by Thomas Telford and William Jessop",
        "## A masterpiece in iron",
        "UNESCO called Telford’s aqueduct “a pioneering masterpiece of engineering”. Its cast-iron trough rides on iron arches 39 metres above the Dee, and the mortar of its piers was mixed from lime, water and ox blood.[[cite:unesco-pontcysyllte]][[cite:ta-pont-wiki]][[cite:in-pontcysyllte-wiki]]",
        "!! smile",
        "## Eleven miles of water",
        "The World Heritage Site runs from the Horseshoe Falls near Llangollen to Gledrid Bridge near Rhoswiel, and takes in the older Chirk Aqueduct on the way.[[cite:ta-pont-wiki]]",
        "!! chirk",
        "## Highest in the world",
        "Pontcysyllte is the longest aqueduct in Britain and the highest canal aqueduct in the world.[[cite:ta-pont-wiki]]",
    ],
    cy=[
        "Ar 27 Mehefin 2009 enwodd UNESCO Draphont Ddŵr Pontcysyllte ac un filltir ar ddeg o’r gamlas o’i chwmpas yn Safle Treftadaeth y Byd.[[cite:ta-pont-wiki]]",
        "|| Arysgrifwyd | 27 Mehefin 2009",
        "|| Safle | Tua 11 milltir o gamlas, Rhaeadr y Bedol i Bont Gledrid",
        "|| Traphont | 307 metr o hyd, 39 metr o uchder",
        "|| Codwyd | 1795–1805, gan Thomas Telford a William Jessop",
        "## Campwaith mewn haearn",
        "Galwodd UNESCO draphont Telford yn gampwaith peirianneg arloesol. Mae ei chafn haearn bwrw’n gorwedd ar fwâu haearn 39 metr uwchben Dyfrdwy, a chymysgwyd morter ei phileri o galch, dŵr a gwaed ych.[[cite:unesco-pontcysyllte]][[cite:ta-pont-wiki]][[cite:in-pontcysyllte-wiki]]",
        "!! smile",
        "## Un filltir ar ddeg o ddŵr",
        "Mae Safle Treftadaeth y Byd yn ymestyn o Raeadr y Bedol ger Llangollen hyd Bont Gledrid ger Rhoswiel, gan gynnwys Traphont y Waun, sy’n hŷn, ar y ffordd.[[cite:ta-pont-wiki]]",
        "!! chirk",
        "## Yr uchaf yn y byd",
        "Pontcysyllte yw’r draphont ddŵr hwyaf ym Mhrydain a’r draphont gamlas uchaf yn y byd.[[cite:ta-pont-wiki]]",
    ],
    refs=[UNESCO_PONT, ENCYC],
)

LONG["The Ryder Cup in Wales"] = dict(
    top="flags",
    figs={
        'flags': fig('Ryder Cup flags, Newport - geograph.org.uk - 2089009.jpg', 'Jaggery', SA2, 'Ryder Cup flags in Newport, September 2010', 'Baneri Cwpan Ryder yng Nghasnewydd, Medi 2010', 640, 480),
        'bridge': fig('The Twenty Ten Bridge, Celtic Manor Resort.jpg', 'John Grayson', SA2, 'The Twenty Ten Bridge, Celtic Manor', 'Pont y Twenty Ten, y Celtic Manor', 640, 480),
        'screen': fig('Watching Ryder Cup golf, Newport - geograph.org.uk - 2097221.jpg', 'Jaggery', SA2, 'Watching the Ryder Cup in Newport', 'Gwylio Cwpan Ryder yng Nghasnewydd', 640, 480),
    },
    en=[
        "From 1 to 4 October 2010 the Ryder Cup was played on the Twenty Ten Course at the Celtic Manor near Newport, the first time Wales had hosted it.[[cite:ta-ryder-wiki]]",
        "|| Dates | 1–4 October 2010",
        "|| Course | The Twenty Ten, Celtic Manor Resort, Newport",
        "|| Result | Europe 14½, United States 13½",
        "|| Captains | Colin Montgomerie and Corey Pavin",
        "## Rain in Gwent",
        "Heavy rain held up play so often that the last session had to be played on the Monday, the first time in the history of the Ryder Cup.[[cite:ta-ryder-wiki]]",
        "!! bridge",
        "## The last putt",
        "It came down to the final singles match, in which Graeme McDowell beat Hunter Mahan 3 & 1 to win back the Cup for Europe by 14½ points to 13½.[[cite:ta-ryder-wiki]]",
        "!! screen",
    ],
    cy=[
        "O 1 hyd 4 Hydref 2010 chwaraewyd Cwpan Ryder ar gwrs y Twenty Ten yn y Celtic Manor ger Casnewydd, y tro cyntaf i Gymru ei gynnal.[[cite:ta-ryder-wiki]]",
        "|| Dyddiadau | 1–4 Hydref 2010",
        "|| Cwrs | Y Twenty Ten, y Celtic Manor, Casnewydd",
        "|| Canlyniad | Ewrop 14½, yr Unol Daleithiau 13½",
        "|| Capteiniaid | Colin Montgomerie a Corey Pavin",
        "## Glaw yng Ngwent",
        "Ataliodd glaw trwm y chwarae mor aml fel y bu’n rhaid chwarae’r sesiwn olaf ar y dydd Llun, y tro cyntaf yn hanes Cwpan Ryder.[[cite:ta-ryder-wiki]]",
        "!! bridge",
        "## Y pyt olaf",
        "Daeth i lawr i’r gêm senglau olaf, pan gurodd Graeme McDowell Hunter Mahan 3 a 1 i ennill y Cwpan yn ôl i Ewrop o 14½ pwynt i 13½.[[cite:ta-ryder-wiki]]",
        "!! screen",
    ],
    refs=[JOHNES],
)

LONG["Law-making powers"] = dict(
    top="map",
    figs={
        'map': fig('Welsh devolution referendum, 2011.svg', 'MrPenguin20', SA4, 'How each area voted in the referendum of 2011', 'Sut y pleidleisiodd pob ardal yn refferendwm 2011', 1047, 1251),
        'siambr': fig('Y Siambr The Chamber (51845941381).jpg', 'Senedd Cymru', BY2, 'The Siambr, where Wales makes its laws', 'Y Siambr, lle mae Cymru’n gwneud ei chyfreithiau', 4256, 2832),
    },
    en=[
        "On 3 March 2011 Wales voted by almost two to one to give its Assembly the power to make laws in every field it looked after, without asking Westminster.[[cite:ta-11-wiki]]",
        "|| Polling day | 3 March 2011",
        "|| Yes | 517,132, or 63.5 per cent",
        "|| No | 297,380",
        "|| Areas voting Yes | 21 of 22",
        "## The question",
        "Voters were asked: “Do you want the Assembly now to be able to make laws on all matters in the 20 subject areas it has powers for?”[[cite:ta-11-wiki]]",
        "## Nearly every county",
        "Twenty-one of the twenty-two council areas voted Yes. Gwynedd gave the strongest Yes, 76 per cent, and only Monmouthshire said No, by 320 votes.[[cite:ta-11-wiki]]",
        "!! siambr",
        "## “An old nation came of age”",
        "From then on the Assembly could make laws in all twenty fields without the agreement of the UK Parliament. The First Minister, Carwyn Jones, said: “Today an old nation came of age.”[[cite:ta-11-wiki]]",
    ],
    cy=[
        "Ar 3 Mawrth 2011 pleidleisiodd Cymru o bron i ddau i un i roi’r pŵer i’w Chynulliad wneud deddfau ym mhob maes yr oedd yn gofalu amdano, heb ofyn i San Steffan.[[cite:ta-11-wiki]]",
        "|| Diwrnod pleidleisio | 3 Mawrth 2011",
        "|| Ie | 517,132, neu 63.5 y cant",
        "|| Na | 297,380",
        "|| Ardaloedd a bleidleisiodd Ie | 21 o 22",
        "## Y cwestiwn",
        "Gofynnwyd i’r pleidleiswyr a oeddent am i’r Cynulliad allu gwneud deddfau yn awr ar bob mater yn yr 20 maes pwnc y mae ganddo bwerau drostynt.[[cite:ta-11-wiki]]",
        "## Bron pob sir",
        "Pleidleisiodd un ar hugain o’r dwy ardal cyngor ar hugain Ie. Gwynedd a roddodd yr Ie cryfaf, 76 y cant, a dim ond Sir Fynwy a ddywedodd Na, o 320 o bleidleisiau.[[cite:ta-11-wiki]]",
        "!! siambr",
        "## “Daeth hen genedl i’w hoed”",
        "O hynny ymlaen gallai’r Cynulliad wneud deddfau yn yr ugain maes i gyd heb gytundeb Senedd y Deyrnas Unedig. Meddai’r Prif Weinidog, Carwyn Jones: “Today an old nation came of age”, heddiw daeth hen genedl i’w hoed.[[cite:ta-11-wiki]]",
    ],
    refs=[WALES_SAYS_YES, SENEDD_SITE, JOHNES],
)

LONG["Welsh made official"] = dict(
    top="brecon",
    figs={
        'brecon': fig('Bilingual street name sign in Brecon - geograph.org.uk - 5964880.jpg', 'Jaggery', SA2, 'A street name in Welsh and English, Brecon', 'Enw stryd yn Gymraeg ac yn Saesneg, Aberhonddu', 1024, 711),
        'sign': fig('Bilingual Sign - geograph.org.uk - 2152124.jpg', 'Keith Evans', SA2, 'A sign in Welsh and English', 'Arwydd yn Gymraeg ac yn Saesneg', 1600, 1200),
    },
    en=[
        "In February 2011 the Welsh Language Measure became law, and its first section said it plainly: “The Welsh language has official status in Wales.”[[cite:wn-measure]][[cite:ta-measure-wiki]]",
        "|| Passed by the Assembly | 7 December 2010, unanimously",
        "|| Royal Assent | 9 February 2011",
        "|| Created | The Welsh Language Commissioner",
        "|| First Commissioner | Meri Huws",
        "## Never less favourably",
        "The Measure laid down that “the Welsh language must not be treated less favourably than the English language”. Language standards were to take the place of the Welsh language schemes of 1993.[[cite:ta-measure-wiki]][[cite:mc-act93-wiki]]",
        "!! sign",
        "## A Commissioner for Welsh",
        "The Welsh Language Board was wound up, and a Welsh Language Commissioner took its place. The first was Meri Huws, appointed on 5 October 2011.[[cite:ta-measure-wiki]]",
        "## Won by the campaigners",
        "Bethan Williams, chair of Cymdeithas yr Iaith, said: “Through this measure we have won official status for the language.”[[cite:ta-measure-wiki]]",
    ],
    cy=[
        "Ym mis Chwefror 2011 daeth Mesur y Gymraeg yn gyfraith, ac roedd ei adran gyntaf yn ei ddweud yn blaen: mae statws swyddogol i’r Gymraeg yng Nghymru.[[cite:wn-measure]][[cite:ta-measure-wiki]]",
        "|| Pasiwyd gan y Cynulliad | 7 Rhagfyr 2010, yn unfrydol",
        "|| Cydsyniad Brenhinol | 9 Chwefror 2011",
        "|| Creodd | Gomisiynydd y Gymraeg",
        "|| Comisiynydd cyntaf | Meri Huws",
        "## Byth yn llai ffafriol",
        "Gosododd y Mesur na ddylid trin y Gymraeg yn llai ffafriol na’r Saesneg. Roedd safonau iaith i gymryd lle cynlluniau iaith Gymraeg 1993.[[cite:ta-measure-wiki]][[cite:mc-act93-wiki]]",
        "!! sign",
        "## Comisiynydd i’r Gymraeg",
        "Daeth Bwrdd yr Iaith Gymraeg i ben, a daeth Comisiynydd y Gymraeg yn ei le. Y cyntaf oedd Meri Huws, a benodwyd ar 5 Hydref 2011.[[cite:ta-measure-wiki]]",
        "## Wedi’i ennill gan yr ymgyrchwyr",
        "Meddai Bethan Williams, cadeirydd Cymdeithas yr Iaith: drwy’r mesur hwn rydym wedi ennill statws swyddogol i’r iaith.[[cite:ta-measure-wiki]]",
    ],
    refs=[ANCIENT_TONGUE, SENEDD_SITE],
)
