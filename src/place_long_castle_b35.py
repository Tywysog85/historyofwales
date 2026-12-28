"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b35:
Ystrad Meurig Castle (new place "ystrad-meurig-castle", Gilbert de Clare's castle on the Castle Hill, fought over by the
princes of Deheubarth and Gwynedd; "ystrad-meurig" is the school page and is kept), Trefilan Castle (new place
"trefilan-castle", the motte by the Aeron begun by Maelgwn ap Rhys and finished by Maelgwn Fychan in 1233) and
Tredustan Motte (new place "tredustan-motte", the castle mound near Trefeca in the cantref of Talgarth). Same format as
src/place_long_castle_b34.py, written as (English, Cymraeg) pairs. None of the three had a place, LONG, GROW or ADD
entry before, so nothing old was taken out. New sources, prefix cb35-, each opened and read on 28 December 2026.
"""

from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CARTAE = ("G. T. Clark (Cardiff: William Lewis, 1910); Internet Archive", "G. T. Clark (Caerdydd: William Lewis, 1910); Internet Archive")
_MORGAN = ("G. T. Clark (London: Wyman, 1883); Internet Archive", "G. T. Clark (Llundain: Wyman, 1883); Internet Archive")
_PENNANT = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883); Internet Archive",
            "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive")
_FENTON = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
           "Richard Fenton (Llundain: Longman, Hurst, Rees ac Orme, 1811); Internet Archive")
_RCP = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")
_AC = ("William Llewellin, Archaeologia Cambrensis, 3rd series, vol. X (London, 1864); Internet Archive",
       "William Llewellin, Archaeologia Cambrensis, 3edd gyfres, cyf. X (Llundain, 1864); Internet Archive")

_LLOYD1_URL = _AO + "historyofwalesfr01lloyuoft"
_LLOYD2_URL = _AO + "historyofwalesfr02lloyuoft"
_RCP_URL = _AO + "bwb_KV-186-425"



# ---------- ystrad-meurig-castle ----------
# ---------- ystrad-meurig-castle ----------
# ---------- Ystrad Meurig Castle (fragment for src/place_long_castle_b35.py; uses the b34-style helpers _s, _page, _AO,
# _SAM, _CADW, _LLOYD, _LLOYD2_URL). New place "ystrad-meurig-castle"; "place-ystrad-meurig" is the school page and is
# only linked. New sources, prefix cb35-, each opened and read on 28 December 2026: Cadw scheduled-monument full reports
# CD032 (record 3588) and CD031 (record 761); Brut y Tywysogion, ed. John Williams ab Ithel (1860), English pp. 131, 163,
# 181, 191, 239, 241, 255 and 261; J. E. Lloyd, A History of Wales (1911), vol. II pp. 427, 435, 476, 504, 506, 578,
# 581, 617 and 621; Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (1808), pp. 305, 309-312.
# Older keys reused for what their notes say: cf-uaer-lewis-ystrad, cf-uaer-lloyd-ch8, cf-uaer-lloyd-v2,
# cf-uaer-dwb-rhys, srs-gh-ystradmeurig, srs-lloyd-1193, srs-brut-1163, cb27-lloyd-dinerth, cb28-lloyd2-llanrhystud,
# n27g7-dwb-rhys, n27g7-dwb-gruffudd-rhys, cf-egin-dwb-rhys, pm-maelgwn-dwb, uni-ysm-cadw-school.
# Left out: Meyrick's years (1135, 1150, 1192, 1207) where Lloyd and Cadw differ; his Sir John Rudd, 'captain' of the
# castle, from an unnamed pedigree book; the quarrels of the Lord Rhys's sons in 1194 and 1198 (blinding, imprisonment)
# under the house rule on Welsh figures; Brut 1194 (Maelgwn gave the castle to his brothers for hostages).

_BRUT_YM = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
            "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_MEYRICK = ("Samuel Rush Meyrick (London: Longman, Hurst, Rees and Orme, 1808); Internet Archive",
            "Samuel Rush Meyrick (Llundain: Longman, Hurst, Rees ac Orme, 1808); Internet Archive")

_s("cb35-cadw-ystrad", "Cadw", "Cadw", "Ystrad-Meurig Castle: scheduled monument CD032, full report", *_CADW,
   "Reference CD032, ‘Ystrad-Meurig Castle’; Ceredigion, community of Ystrad Meurig; easting 270259, northing 267519; "
   "Defence, castle, medieval. The remains consist of a rather angular enclosure, about 100m north-south by 82m, "
   "occupying the southern tip of a spur, with traces of a rampart and ditch on the north where it faces level ground, "
   "otherwise defined by scarps above steep natural slopes. In the northern part are the foundations of a massive "
   "rectangular stone tower, 18-20m across, apparently part of a building complex at least 30m across. Within the "
   "south-western corner gentle scarps define an inner oval enclosure, about 35m north-south by 30m. The castle was "
   "established in about 1110 and then destroyed in 1137; it was disputed, besieged and rebuilt through the later "
   "twelfth century and is last recorded in 1208. It is possible that earlier notices refer to a castle mound about a mile "
   "(Cadw gives the metric figure) to the east (SAM CD031). Of national importance for its potential to enhance knowledge of medieval defensive "
   "practices; well preserved; a strong probability of structural evidence and intact deposits.",
   "Cyfeirnod CD032, ‘Ystrad-Meurig Castle’; Ceredigion, cymuned Ystrad Meurig; dwyreiniad 270259, gogleddiad 267519; "
   "amddiffynnol, castell, canoloesol. Clostir go onglog yw’r olion, tua 100m o’r gogledd i’r de ac 82m ar draws, ar "
   "flaen deheuol trwyn o dir, gydag olion rhagfur a ffos ar y gogledd lle mae’n wynebu tir gwastad, a sgarpiau uwchben "
   "llethrau naturiol serth ym mhobman arall. Yn y rhan ogleddol mae sylfeini tŵr carreg petryal enfawr, 18-20m ar "
   "draws, rhan o gasgliad o adeiladau o leiaf 30m ar draws. Yn y gornel dde-orllewinol mae sgarpiau isel yn nodi "
   "clostir hirgrwn mewnol, tua 35m o’r gogledd i’r de wrth 30m. Sefydlwyd y castell tua 1110 a’i ddinistrio yn 1137; "
   "bu ymryson amdano, gwarchae arno ac ailgodi drwy ddiwedd y ddeuddegfed ganrif, a’r cofnod olaf ohono yw 1208. Mae’n "
   "bosibl fod cofnodion cynharach yn cyfeirio at domen castell tua milltir (mae Cadw yn rhoi’r ffigur metrig) i’r dwyrain (heneb CD031). O bwys cenedlaethol am "
   "ei botensial i gyfoethogi gwybodaeth am amddiffynfeydd canoloesol; mewn cyflwr da; tebygolrwydd cryf o olion "
   "adeiladau a dyddodion cyfan.",
   _SAM + "3588")
_s("cb35-cadw-cwmmeurig", "Cadw", "Cadw", "Cwm-Meurig-Isaf Mound and Bailey Castle: scheduled monument CD031, full report",
   *_CADW,
   "Reference CD031; Ceredigion, community of Ystrad Fflur; easting 271861, northing 267762; Defence, motte, medieval "
   "(c. 1066-1540 AD). A steep-sided, flat-topped circular mound, c.23m in diameter and c.5.0m high, with a summit c.10m "
   "across showing the scar of an excavation trench on the east, surrounded by a ditch c.0.5m deep; possible traces of a "
   "curvilinear enclosure 40-50m across on the north; it has been suggested, with no clear evidence, that it might be a "
   "precursor to the more complex castle site (CD032) about a mile (Cadw gives the metric figure) to the west.",
   "Cyfeirnod CD031; Ceredigion, cymuned Ystrad Fflur; dwyreiniad 271861, gogleddiad 267762; amddiffynnol, mwnt, "
   "canoloesol (tua 1066-1540 OC). Twmpath crwn serth â phen gwastad, tua 23m ar draws a thua 5.0m o uchder, a’i gopa "
   "tua 10m ar draws gydag ôl ffos gloddio ar y dwyrain, a ffos tua 0.5m o ddyfnder o’i amgylch; olion posibl clostir "
   "crwm 40-50m ar draws ar y gogledd; awgrymwyd, heb dystiolaeth glir, mai rhagflaenydd i safle’r castell mwy cymhleth "
   "(CD032) tua milltir (mae Cadw yn rhoi’r ffigur metrig) i’r gorllewin ydoedd.",
   _SAM + "761")
_s("cb35-brut-ystrad", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, pp. 131, 163, 181, 191, 239, 241, 255 and 261", *_BRUT_YM,
   "P. 131 (under 1113): the men of Gruffudd ap Rhys surrounded the castle of Razon, the steward of Gilbert, at Ystrad "
   "Peithyll, overpowered it and burned it, and camped at Glasgrug about a mile from the church of St Padarn; Razon, "
   "castellan of Aberystwyth, ‘sent messengers by night to the castle of Ystrad Meurug, which had been before erected by "
   "Gilbert his lord’, and the defenders sent him as many as they could, who came to him by night. P. 163 (under 1136): "
   "the sons of Gruffudd ap Cynan came the third time into Ceredigion and burned the castle of Ystrad Meurug, the castle "
   "of Llanstephan, the castle of Humfrey and Carmarthen. P. 181 (under 1150): Cadell, Maredudd and Rhys, sons of "
   "Gruffudd ap Rhys, ‘repaired the castle of Ystrad Meurug’. P. 191 (under 1157): Roger, earl of Clare, dared not enter "
   "Ceredigion before Rhys had made peace with the king; on a day before the calends of June he came to Ystrad Meurug, "
   "and the day after the calends of June ‘he stored that castle, the castle of Humfrey, the castle of Aberdovey, the "
   "castle of Dineir, and the castle of Rhystud’. P. 239 (1193): on Christmas eve the family (household troops) of "
   "Maelgwn son of Rhys ‘brought missiles with them to break down the castle of Ystrad Meurug, and they gained the "
   "castle’. P. 241 (1195): Rhys and Maredudd, sons of the lord Rhys, were seized that year by their father at Ystrad "
   "Meurug and imprisoned. P. 255 (1198): Gruffudd son of Rhys got possession of his share of his territory from "
   "Maelgwn his brother, excepting two castles, Aberteivi and Ystrad Meurug. P. 261 (under 1207): when Llywelyn son of "
   "Iorwerth took all Gwenwynwyn’s territory, Maelgwn son of Rhys, from fear of Llywelyn, ‘razed the castle of Ystrad "
   "Meurug to the ground, and burned Dineirth and Aberystwyth’; Llywelyn came to Aberystwyth and repaired it, took "
   "the cantref of Penweddig to himself and gave the other portion of Ceredigion above Aeron to his nephews, the sons "
   "of Gruffudd son of Rhys. (The edition’s years 1113, 1136, 1150, 1157 and 1207 are 1116, 1137, 1151, 1158 and 1208 in Lloyd.)",
   "T. 131 (dan 1113): amgylchynodd gwŷr Gruffudd ap Rhys gastell Razon, ystiward Gilbert, yn Ystrad Peithyll, ei orchfygu "
   "a’i losgi, a gwersyllu yng Nglasgrug tua milltir o eglwys Badarn; anfonodd Razon, ceidwad castell Aberystwyth, "
   "‘genhadau liw nos i gastell Ystrad Meurig, a wnaethai Gilbert ei arglwydd cyn hynny’, ac anfonodd y ceidwaid "
   "gymaint ag a allent ato, a daethant ato liw nos. T. 163 (dan 1136): daeth meibion Gruffudd ap Cynan y drydedd waith "
   "i Geredigion a llosgi castell Ystrad Meurig, castell Llansteffan, castell Humphrey a Chaerfyrddin. T. 181 (dan "
   "1150): ‘atgyweiriodd’ Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, ‘gastell Ystrad Meurig’. T. 191 (dan "
   "1157): ni feiddiai Roger, iarll Clare, ddod i Geredigion cyn i Rys wneud heddwch â’r brenin; ddiwrnod cyn calan "
   "Mehefin daeth i Ystrad Meurig, a thrannoeth calan Mehefin llenwodd y castell hwnnw, castell Humphrey, castell "
   "Aberdyfi, castell Dineirth a chastell Rhystud. T. 239 (1193): nos Nadolig daeth teulu (gosgordd) Maelgwn ap Rhys "
   "â pheiriannau i dorri castell Ystrad Meurig, ac enillasant y castell. T. 241 (1195): daliwyd Rhys a Maredudd, "
   "meibion yr arglwydd Rhys, y flwyddyn honno gan eu tad yn Ystrad Meurig a’u carcharu. T. 255 (1198): cafodd Gruffudd "
   "ap Rhys ei ran o’i diriogaeth gan Faelgwn ei frawd, ac eithrio dau gastell, Aberteifi ac Ystrad Meurig. T. 261 (dan "
   "1207): pan gymerodd Llywelyn ab Iorwerth holl gyfoeth Gwenwynwyn, ‘bwriodd’ Maelgwn ap Rhys, rhag ofn Llywelyn, "
   "‘gastell Ystrad Meurig i’r llawr’ a llosgi Dineirth ac Aberystwyth; daeth Llywelyn i Aberystwyth a’i hadeiladu, "
   "cymryd cantref Penweddig iddo’i hun a rhoi’r rhan arall o Geredigion uwch Aeron i’w neiaint, meibion Gruffudd ap "
   "Rhys. (Blynyddoedd yr argraffiad, 1113, 1136, 1150, 1157 a 1207, yw 1116, 1137, 1151, 1158 a 1208 yn Lloyd.)",
   _AO + "brutytywysogiono00cara")
_s("cb35-lloyd-ystrad", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 427, 435, 476, 504, 506, 578, "
   "581, 617 and 621", *_LLOYD,
   "P. 427: Peithyll, Ystrad Meurig and Blaen Porth were fortified places in Gilbert’s day; ‘to no quarter of Wales did "
   "the title of “a land of castles” more truly appertain than to Ceredigion’. P. 435 (1116): Razo, Gilbert’s castellan "
   "at Aberystwyth, drew reinforcements under cover of night from the neighbouring castle of Ystrad Meurig. P. 476: on "
   "their third campaign in Ceredigion the sons of Gruffudd ap Cynan took the eastern route and destroyed in succession "
   "the castles of Ystrad Meurig, Lampeter (if this was ‘Stephen’s Castle’) and Castell Hywel, then known as "
   "Humphrey’s Castle, then crossed the Teifi and took Carmarthen. P. 504: in 1151 the sons of Gruffudd ap Rhys won "
   "most of northern Ceredigion, ‘which they secured by rebuilding the Clare stronghold of Ystrad Meurig’. P. 506 "
   "(1158): at the beginning of June Earl Roger of Hertford appeared in Ceredigion, ‘come after twenty-two years to "
   "claim his father’s inheritance’, and garrisoned the castles so lately held by Rhys at Ystrad Meurig, Castell Hywel, "
   "Aberdyfi, Dineirth and Llanrhystud. P. 578: on Christmas night 1193 the household troops of Maelgwn attacked with "
   "catapults and took by assault the castle of Ystrad Meurig. P. 581: in 1195 the Lord Rhys imprisoned his sons Rhys "
   "and Maredudd in Ystrad Meurig Castle. P. 617: before the end of 1198 Gruffudd ap Rhys had won from Maelgwn all "
   "Ceredigion except the castles of Cardigan and Ystrad Meurig. P. 621 (1208): Maelgwn dismantled the castles of "
   "Aberystwyth, Ystrad Meurig and Dineirth, ‘which if captured might enable an invader to hold the north of the "
   "province against him’; Llywelyn occupied the province as far as the Ystwyth, rebuilt Aberystwyth and handed the "
   "district between the Ystwyth and the Aeron to the sons of Gruffudd ap Rhys.",
   "T. 427: roedd Peithyll, Ystrad Meurig a Blaen Porth yn fannau caerog yn nydd Gilbert; ni pherthynai’r teitl ‘gwlad "
   "y cestyll’ yn fwy gwir i unrhyw ran o Gymru nag i Geredigion. T. 435 (1116): tynnodd Razo, ceidwad castell Gilbert "
   "yn Aberystwyth, atgyfnerthion ato liw nos o gastell cyfagos Ystrad Meurig. T. 476: ar eu trydedd ymgyrch yng "
   "Ngheredigion cymerodd meibion Gruffudd ap Cynan y ffordd ddwyreiniol a dinistrio yn eu tro gestyll Ystrad Meurig, "
   "Llanbedr (os ‘Castell Stephen’ ydoedd) a Chastell Hywel, a elwid bryd hynny yn Gastell Humphrey, yna croesi Teifi a "
   "chipio Caerfyrddin. T. 504: yn 1151 enillodd meibion Gruffudd ap Rhys y rhan fwyaf o ogledd Ceredigion, ‘a’i "
   "diogelu drwy ailgodi cadarnle’r Clariaid yn Ystrad Meurig’. T. 506 (1158): ddechrau Mehefin daeth yr Iarll Roger o "
   "Hertford i Geredigion, ‘wedi dod ar ôl dwy flynedd ar hugain i hawlio etifeddiaeth ei dad’, a gosod gwŷr yn y "
   "cestyll a ddaliai Rhys mor ddiweddar yn Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth a Llanrhystud. T. 578: "
   "ar noson Nadolig 1193 ymosododd gosgordd Maelgwn â pheiriannau tafl a chipio castell Ystrad Meurig. T. 581: yn 1195 "
   "carcharodd yr Arglwydd Rhys ei feibion Rhys a Maredudd yng nghastell Ystrad Meurig. T. 617: cyn diwedd 1198 roedd "
   "Gruffudd ap Rhys wedi ennill Ceredigion gyfan oddi ar Faelgwn ac eithrio cestyll Aberteifi ac Ystrad Meurig. T. 621 "
   "(1208): datgymalodd Maelgwn gestyll Aberystwyth, Ystrad Meurig a Dineirth, ‘a allai, o’u cipio, alluogi goresgynnwr "
   "i ddal gogledd y dalaith yn ei erbyn’; meddiannodd Llywelyn y dalaith hyd Ystwyth, ailgodi Aberystwyth a rhoi’r "
   "ardal rhwng Ystwyth ac Aeron i feibion Gruffudd ap Rhys.",
   _LLOYD2_URL)
_s("cb35-meyrick", "Meyrick, History of Cardigan", "Meyrick, History of Cardigan",
   "The History and Antiquities of the County of Cardigan, pp. 305, 309–312: Spytty Ystradmeirig", *_MEYRICK,
   "P. 305: Spytty Ystradmeirig is so called from having been one of the ancient hospitia of the monks of Strata "
   "Florida, and Ystradmeirig ‘from its situation near the river Meirig’. P. 309: Edward Richard’s favourite walk was "
   "‘along the elevated margin of the Castle Hill, which adjoins the village’; there, in the early morning, ‘with an "
   "extensive prospect of hill and dale, rock and water, before him’, he spent an hour or two composing; his pastoral "
   "on the death of his mother, a dialogue between two shepherds, was finished at the end of the summer of 1765 and "
   "printed the next year in the Welsh almanack, ‘the first pastoral that appeared in his native language’. "
   "Pp. 310–312 (Castle): all that remains is part of the keep, divided by a wall running across it about two thirds "
   "of its length, which is about a third greater than its breadth; the greater division is again divided by another "
   "wall into two equal parts, near which are the remains of a well; the castle was built by Gilbert, Earl of Clare, "
   "‘to protect the pass through the mountains leading to Aberystwyth’; it must have been destroyed by fire, as the "
   "walls bear evident marks to this day, and the floor, made of lime and earth, was covered with ashes two or three "
   "inches deep; in clearing the moat which surrounded the keep an ancient axe-head was found (Meyrick uses the old "
   "antiquaries’ word for a prehistoric axe), but no other relic; it is now the property of John Lloyd, Esq., of "
   "Mabus.",
   "T. 305: gelwir Yspytty Ystradmeirig felly am ei fod yn un o hen ysbytai mynaich Ystrad Fflur, ac Ystradmeirig "
   "‘oherwydd ei safle ger afon Meirig’. T. 309: hoff dro Edward Richard oedd ‘ar hyd ymyl uchel Bryn y Castell, sydd "
   "wrth ymyl y pentref’; yno, yn y bore bach, ‘â golygfa eang o fryn a dôl, craig a dŵr o’i flaen’, treuliai awr neu "
   "ddwy yn cyfansoddi; gorffennwyd ei fugeilgerdd ar farwolaeth ei fam, ymddiddan rhwng dau fugail, ar ddiwedd haf "
   "1765 a’i hargraffu y flwyddyn ganlynol yn yr almanac Cymraeg, ‘y fugeilgerdd gyntaf a ymddangosodd yn ei iaith ei "
   "hun’. Tt. 310–312 (y Castell): y cyfan sy’n aros yw rhan o’r gorthwr, wedi’i rannu gan fur ar ei draws tua dwy ran "
   "o dair o’i hyd, sydd tua thraean yn fwy na’i led; rhennir y rhan fwyaf eto gan fur arall yn ddwy ran gyfartal, a "
   "ger hwnnw mae olion ffynnon; codwyd y castell gan Gilbert, Iarll Clare, ‘i warchod y bwlch drwy’r mynyddoedd tua "
   "Aberystwyth’; rhaid ei fod wedi’i ddinistrio gan dân, gan fod ôl hynny ar y muriau hyd heddiw, ac roedd y llawr, o "
   "galch a phridd, dan ludw dwy neu dair modfedd o ddyfnder; wrth glirio’r ffos o amgylch y gorthwr cafwyd hen ben "
   "bwyell (gair yr hen hynafiaethwyr am fwyell gynhanesyddol sydd gan Meyrick), ond dim arall; mae bellach yn eiddo i "
   "John Lloyd, Ysw., o’r Mabws.",
   _AO + "b22008913")

LONG["ystrad-meurig-castle"] = _page([
    ("Ystrad Meurig Castle stands on the southern tip of a spur beside the village of Ystrad Meurig, in the hill country of northern Ceredigion, 14 miles south-east of Aberystwyth.[[cite:cb35-cadw-ystrad,cf-uaer-lewis-ystrad]] It was raised about 1110 for Gilbert fitz Richard of Clare, and for almost a century the Normans and the princes of Gwynedd and Deheubarth fought over it, until it was last recorded in 1208.[[cite:cb35-cadw-ystrad,cb35-brut-ystrad]] Its earthworks and the footings of a great stone tower are now a scheduled monument, Cadw CD032.[[cite:cb35-cadw-ystrad]]",
     "Saif Castell Ystrad Meurig ar flaen deheuol trwyn o dir wrth ymyl pentref Ystrad Meurig, ym mryniau gogledd Ceredigion, 14 milltir i’r de-ddwyrain o Aberystwyth.[[cite:cb35-cadw-ystrad,cf-uaer-lewis-ystrad]] Fe’i codwyd tua 1110 i Gilbert fab Richard o Clare, ac am bron i ganrif bu’r Normaniaid a thywysogion Gwynedd a Deheubarth yn ymladd amdano, hyd y cofnod olaf ohono yn 1208.[[cite:cb35-cadw-ystrad,cb35-brut-ystrad]] Mae ei wrthgloddiau a sylfeini tŵr carreg mawr bellach yn heneb gofrestredig, Cadw CD032.[[cite:cb35-cadw-ystrad]]"),
    ("|| Stands | On the southern tip of a spur by Ystrad Meurig, 14 miles south-east of Aberystwyth[[cite:cb35-cadw-ystrad,cf-uaer-lewis-ystrad]]",
     "|| Saif | Ar flaen deheuol trwyn o dir ger Ystrad Meurig, 14 milltir i’r de-ddwyrain o Aberystwyth[[cite:cb35-cadw-ystrad,cf-uaer-lewis-ystrad]]"),
    ("|| Built | About 1110, for Gilbert fitz Richard of Clare[[cite:cb35-cadw-ystrad,cb35-brut-ystrad]]",
     "|| Codwyd | Tua 1110, i Gilbert fab Richard o Clare[[cite:cb35-cadw-ystrad,cb35-brut-ystrad]]"),
    ("|| Rebuilt | 1151, by Cadell, Maredudd and Rhys, sons of Gruffudd ap Rhys[[cite:cb35-lloyd-ystrad,cb35-brut-ystrad]]",
     "|| Ailgodwyd | 1151, gan Gadell, Maredudd a Rhys, meibion Gruffudd ap Rhys[[cite:cb35-lloyd-ystrad,cb35-brut-ystrad]]"),
    ("|| Last recorded | 1208, when Maelgwn ap Rhys pulled it down[[cite:cb35-cadw-ystrad,cb35-lloyd-ystrad]]",
     "|| Cofnod olaf | 1208, pan dynnodd Maelgwn ap Rhys ef i lawr[[cite:cb35-cadw-ystrad,cb35-lloyd-ystrad]]"),
    ("|| Protected | A scheduled monument (Cadw CD032)[[cite:cb35-cadw-ystrad]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw CD032)[[cite:cb35-cadw-ystrad]]"),
    ("## The Castle Above the Meurig",
     "## Y Castell uwchben Meurig"),
    ("The village takes its name from the little river Meurig, and the Castle Hill rises right beside it.[[cite:cb35-meyrick]] Samuel Lewis described Ystrad Meurig as a chapelry in the parish of Ysbyty Ystwyth, and wrote that the remains on the summit of its gravelly hill showed that the castle had been a place of great strength.[[cite:cf-uaer-lewis-ystrad]] Samuel Rush Meyrick, the historian of Cardiganshire, wrote in 1808 that it was built to guard the pass through the mountains leading to Aberystwyth.[[cite:cb35-meyrick]]",
     "Mae’r pentref yn cymryd ei enw o afon fach Meurig, ac mae Bryn y Castell yn codi reit wrth ei ymyl.[[cite:cb35-meyrick]] Disgrifiodd Samuel Lewis Ystrad Meurig fel capeliaeth ym mhlwyf Ysbyty Ystwyth, ac ysgrifennodd fod yr olion ar gopa ei fryn graeanog yn dangos i’r castell fod yn lle cadarn iawn.[[cite:cf-uaer-lewis-ystrad]] Ysgrifennodd Samuel Rush Meyrick, hanesydd sir Aberteifi, yn 1808 mai i warchod y bwlch drwy’r mynyddoedd tua Aberystwyth y codwyd ef.[[cite:cb35-meyrick]]"),
    ("The castle belonged to the north of Ceredigion, the country of Uwch Aeron, ‘above the Aeron’, which J. E. Lloyd wrote as Uch Aeron.[[cite:cf-uaer-lloyd-ch8,cb35-lloyd-ystrad]] Its commotes were Mefenydd, along the southern bank of the Ystwyth from the sea to Cwmwd Deuddwr; Anhuniog, reaching to the Aeron; and Pennardd, which took in Tregaron, Llanddewi Brefi and the site of Strata Florida.[[cite:cf-uaer-lloyd-ch8]] Each commote had its own llys, the royal court where the lord received the renders of his people.[[cite:cf-uaer-lloyd-ch8]] The archaeologist David Austin holds that Ystrad Meurig was once such a court, the hall of the kings and princes of Ceredigion and the centre of the estates that later became the first gifts to Strata Florida.[[cite:srs-gh-ystradmeurig]]",
     "Perthynai’r castell i ogledd Ceredigion, gwlad Uwch Aeron, a ysgrifennai J. E. Lloyd fel Uch Aeron.[[cite:cf-uaer-lloyd-ch8,cb35-lloyd-ystrad]] Ei chymydau oedd Mefenydd, ar hyd glan ddeheuol Ystwyth o’r môr hyd Gwmwd Deuddwr; Anhuniog, yn ymestyn hyd Aeron; a Phennardd, a gynhwysai Dregaron, Llanddewi Brefi a safle Ystrad Fflur.[[cite:cf-uaer-lloyd-ch8]] Roedd gan bob cwmwd ei lys ei hun, lle derbyniai’r arglwydd renti ei bobl.[[cite:cf-uaer-lloyd-ch8]] Mae’r archaeolegydd David Austin o’r farn fod llys o’r fath yn Ystrad Meurig unwaith, neuadd brenhinoedd a thywysogion Ceredigion a chanolfan yr ystadau a ddaeth wedyn yn rhoddion cyntaf i Ystrad Fflur.[[cite:srs-gh-ystradmeurig]]"),
    ("## Gilbert’s Castle",
     "## Castell Gilbert"),
    ("In 1110 Gilbert fitz Richard took the whole of Ceredigion and built castles to hold it.[[cite:cb27-lloyd-dinerth]] Peithyll, Ystrad Meurig and Blaenporth were among the fortified places of his lordship, and Lloyd wrote that ‘to no quarter of Wales did the title of “a land of castles” more truly appertain than to Ceredigion’.[[cite:cb35-lloyd-ystrad]]",
     "Yn 1110 cipiodd Gilbert fab Richard Geredigion gyfan a chodi cestyll i’w dal.[[cite:cb27-lloyd-dinerth]] Roedd Peithyll, Ystrad Meurig a Blaenporth ymhlith mannau caerog ei arglwyddiaeth, ac ysgrifennodd Lloyd nad oedd y teitl ‘gwlad y cestyll’ yn perthyn yn fwy gwir i unrhyw ran o Gymru nag i Geredigion.[[cite:cb35-lloyd-ystrad]]"),
    ("The land did not rest under him. In 1116 Gruffudd ap Rhys, the heir of Deheubarth, rose against the Normans.[[cite:n27g7-dwb-gruffudd-rhys]] His men took the castle of Razo, Gilbert’s steward, at Ystrad Peithyll, burned it, and camped at Glasgrug, about a mile from the church of Saint Padarn.[[cite:cb35-brut-ystrad]] Razo held the castle of Aberystwyth. Expecting an attack, he sent messengers by night ‘to the castle of Ystrad Meurug, which had been before erected by Gilbert his lord’. Its garrison sent him as many men as they could, and they reached him in the dark.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]]",
     "Ni chafodd y wlad lonydd dano. Yn 1116 cododd Gruffudd ap Rhys, etifedd Deheubarth, yn erbyn y Normaniaid.[[cite:n27g7-dwb-gruffudd-rhys]] Cipiodd ei wŷr gastell Razo, ystiward Gilbert, yn Ystrad Peithyll, ei losgi, a gwersyllu yng Nglasgrug, tua milltir o eglwys Sant Padarn.[[cite:cb35-brut-ystrad]] Razo oedd yn dal castell Aberystwyth. Gan ddisgwyl ymosodiad, anfonodd negeswyr liw nos ‘i gastell Ystrad Meurig, a wnaethai Gilbert ei arglwydd cyn hynny’. Anfonodd y garsiwn gymaint o wŷr ag a allent ato, a daethant ato yn y tywyllwch.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]]"),
    ("## The Princes of Gwynedd Come South",
     "## Tywysogion Gwynedd yn Dod tua’r De"),
    ("In 1137 the sons of Gruffudd ap Cynan, Owain and Cadwaladr, came into Ceredigion for the third time. Taking the eastern road, they destroyed in turn the castles of Ystrad Meurig, Lampeter and Humphrey’s Castle, then crossed the Teifi and took Carmarthen.[[cite:cb35-lloyd-ystrad,cf-uaer-lloyd-v2]] The chronicle records that they burned Ystrad Meurig.[[cite:cb35-brut-ystrad,cb35-cadw-ystrad]]",
     "Yn 1137 daeth meibion Gruffudd ap Cynan, Owain a Chadwaladr, i Geredigion am y drydedd waith. Gan gymryd y ffordd ddwyreiniol, dinistriasant yn eu tro gestyll Ystrad Meurig, Llanbedr a Chastell Humphrey, yna croesi Teifi a chipio Caerfyrddin.[[cite:cb35-lloyd-ystrad,cf-uaer-lloyd-v2]] Mae’r cronicl yn cofnodi iddynt losgi Ystrad Meurig.[[cite:cb35-brut-ystrad,cb35-cadw-ystrad]]"),
    ("Ceredigion was then shared between the brothers, and Cadwaladr held the northern half, from the Aeron to the Dyfi. In 1149 he built a castle at Llanrhystud and gave it, with his share of the land, to his son Cadfan. In 1150 Hywel ab Owain Gwynedd took that land and castle and became lord of the whole province.[[cite:cf-uaer-lloyd-v2,cb28-lloyd2-llanrhystud]]",
     "Rhannwyd Ceredigion wedyn rhwng y brodyr, a daliai Cadwaladr yr hanner gogleddol, o Aeron hyd Ddyfi. Yn 1149 cododd gastell yn Llanrhystud a’i roi, gyda’i ran o’r wlad, i’w fab Cadfan. Yn 1150 cymerodd Hywel ab Owain Gwynedd y tir a’r castell hwnnw a dod yn arglwydd y dalaith gyfan.[[cite:cf-uaer-lloyd-v2,cb28-lloyd2-llanrhystud]]"),
    ("## The Sons of Gruffudd ap Rhys",
     "## Meibion Gruffudd ap Rhys"),
    ("Then the house of Deheubarth came back. Cadell, Maredudd and Rhys, the sons of Gruffudd ap Rhys, ‘vindicating the ancient territorial rights of their house’, took from Hywel all that he held south of the Aeron.[[cite:cb28-lloyd2-llanrhystud]] In 1151 they won most of northern Ceredigion, ‘which they secured by rebuilding the Clare stronghold of Ystrad Meurig’.[[cite:cb35-lloyd-ystrad]] The chronicle puts it plainly: they ‘repaired the castle of Ystrad Meurug’.[[cite:cb35-brut-ystrad]] Rhys, the youngest of the three, had fought beside Maredudd under Cadell’s lead since the age of thirteen, and in 1155 he became sole ruler of Deheubarth.[[cite:n27g7-dwb-rhys]]",
     "Yna daeth tŷ Deheubarth yn ôl. Cymerodd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, ‘gan amddiffyn hen hawliau tiriogaethol eu tŷ’, bopeth a ddaliai Hywel i’r de o Aeron.[[cite:cb28-lloyd2-llanrhystud]] Yn 1151 enillasant y rhan fwyaf o ogledd Ceredigion, ‘a’i diogelu drwy ailgodi cadarnle’r Clariaid yn Ystrad Meurig’.[[cite:cb35-lloyd-ystrad]] Mae’r cronicl yn ei ddweud yn blaen: ‘atgyweiriasant gastell Ystrad Meurig’.[[cite:cb35-brut-ystrad]] Roedd Rhys, yr ieuengaf o’r tri, wedi ymladd wrth ochr Maredudd dan arweiniad Cadell ers yn dair ar ddeg oed, ac yn 1155 daeth yn unig reolwr Deheubarth.[[cite:n27g7-dwb-rhys]]"),
    ("In 1158 Rhys made peace with Henry II and lost Ceredigion.[[cite:n27g7-dwb-rhys]] Earl Roger of Clare had not dared to enter the land until that peace was made. Then, a day before the first of June, he came to Ystrad Meurig, and on the day after the first of June he stocked that castle, with Humphrey’s Castle, Aberdyfi, Dineirth and Llanrhystud.[[cite:cb35-brut-ystrad]] He had come, Lloyd wrote, ‘after twenty-two years to claim his father’s inheritance’.[[cite:cb35-lloyd-ystrad]]",
     "Yn 1158 gwnaeth Rhys heddwch â Harri II a cholli Ceredigion.[[cite:n27g7-dwb-rhys]] Nid oedd yr Iarll Roger o Clare wedi meiddio dod i’r wlad nes gwneud yr heddwch hwnnw. Yna, ddiwrnod cyn calan Mehefin, daeth i Ystrad Meurig, a thrannoeth calan Mehefin llenwodd y castell hwnnw, gyda Chastell Humphrey, Aberdyfi, Dineirth a Llanrhystud.[[cite:cb35-brut-ystrad]] Roedd wedi dod, meddai Lloyd, ‘ar ôl dwy flynedd ar hugain i hawlio etifeddiaeth ei dad’.[[cite:cb35-lloyd-ystrad]]"),
    ("The earl’s hold did not last. In 1163 Rhys, seeing that the king kept nothing of what he had promised, entered Earl Roger’s land and won back the whole of Ceredigion. In the great rising of 1164 and 1165 he took Ceredigion and Emlyn, and he kept them for the rest of his life.[[cite:srs-brut-1163,n27g7-dwb-rhys,cf-uaer-dwb-rhys]]",
     "Ni pharhaodd gafael yr iarll. Yn 1163, pan welodd Rhys nad oedd y brenin yn cadw dim o’r hyn a addawsai, aeth i dir yr Iarll Roger ac adennill Ceredigion gyfan. Yng ngwrthryfel mawr 1164 a 1165 cipiodd Geredigion ac Emlyn, a’u cadw am weddill ei oes.[[cite:srs-brut-1163,n27g7-dwb-rhys,cf-uaer-dwb-rhys]]"),
    ("## In the Days of the Lord Rhys",
     "## Yn Nyddiau’r Arglwydd Rhys"),
    ("Under Rhys the land of Ystrad Meurig found a new use. He gave the Knights Hospitallers of Slebech the churches of Llanrhystud and Llansantffraid, with land at Ystrad Meurig.[[cite:cf-uaer-lloyd-v2]] Samuel Lewis records that the place belonged to the Hospitallers, who kept a hospice or cell there.[[cite:cf-uaer-lewis-ystrad]]",
     "Dan Rys cafodd tir Ystrad Meurig ddefnydd newydd. Rhoddodd i Farchogion yr Ysbyty yn Slebets eglwysi Llanrhystud a Llansantffraid, gyda thir yn Ystrad Meurig.[[cite:cf-uaer-lloyd-v2]] Cofnoda Samuel Lewis fod y lle’n eiddo i’r Ysbytywyr, a bod ganddynt ysbyty neu gell yno.[[cite:cf-uaer-lewis-ystrad]]"),
    ("The castle stayed with his house. At Christmas 1193 the household troops of his son Maelgwn ap Rhys brought engines to break its walls and took it by storm.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]] In 1195 the Lord Rhys himself held his sons Rhys and Maredudd at Ystrad Meurig. The next year he led his last great campaign: he burned Carmarthen, took Colwyn and Radnor, and forced Painscastle to yield.[[cite:cb35-brut-ystrad,srs-lloyd-1193]] He died on 28 April 1197.[[cite:cf-egin-dwb-rhys]]",
     "Arhosodd y castell gyda’i dŷ. Adeg Nadolig 1193 daeth gosgordd ei fab Maelgwn ap Rhys â pheiriannau i dorri ei furiau a’i gipio drwy ymosod.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]] Yn 1195 cadwodd yr Arglwydd Rhys ei hun ei feibion Rhys a Maredudd yn Ystrad Meurig. Y flwyddyn wedyn arweiniodd ei ymgyrch fawr olaf: llosgodd Gaerfyrddin, cipio Colwyn a Maesyfed, a gorfodi Castell Paen i ildio.[[cite:cb35-brut-ystrad,srs-lloyd-1193]] Bu farw ar 28 Ebrill 1197.[[cite:cf-egin-dwb-rhys]]"),
    ("## Maelgwn and Llywelyn",
     "## Maelgwn a Llywelyn"),
    ("After his death his sons shared his lands. By the end of 1198 Gruffudd ap Rhys had won all Ceredigion except the castles of Cardigan and Ystrad Meurig, which stayed with Maelgwn.[[cite:cb35-lloyd-ystrad,cb35-brut-ystrad]] In 1199 Maelgwn won the lordship of Ceredigion.[[cite:pm-maelgwn-dwb]]",
     "Wedi ei farw rhannodd ei feibion ei diroedd. Erbyn diwedd 1198 roedd Gruffudd ap Rhys wedi ennill Ceredigion gyfan ac eithrio cestyll Aberteifi ac Ystrad Meurig, a arhosodd gyda Maelgwn.[[cite:cb35-lloyd-ystrad,cb35-brut-ystrad]] Yn 1199 enillodd Maelgwn arglwyddiaeth Ceredigion.[[cite:pm-maelgwn-dwb]]"),
    ("In 1208 Llywelyn ab Iorwerth, Llywelyn the Great, took all the lands of Gwenwynwyn in southern Powys. Maelgwn saw that he might come on into Ceredigion, so he pulled the castle of Ystrad Meurig down to the ground and burned Dineirth and Aberystwyth, so that no invader could hold them.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]] Llywelyn came all the same. He rebuilt Aberystwyth, took the cantref of Penweddig for himself, and gave the rest of Ceredigion above the Aeron to the sons of Gruffudd ap Rhys.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]] That was in 1208, and it is the last record of the castle.[[cite:cb35-brut-ystrad,cb35-cadw-ystrad]]",
     "Yn 1208 cymerodd Llywelyn ab Iorwerth, Llywelyn Fawr, holl diroedd Gwenwynwyn yn ne Powys. Gwelodd Maelgwn y gallai ddod ymlaen i Geredigion, felly bwriodd gastell Ystrad Meurig i’r llawr a llosgi Dineirth ac Aberystwyth, fel na allai unrhyw oresgynnwr eu dal.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]] Daeth Llywelyn er hynny. Ailgododd Aberystwyth, cymryd cantref Penweddig iddo’i hun, a rhoi gweddill Ceredigion uwch Aeron i feibion Gruffudd ap Rhys.[[cite:cb35-brut-ystrad,cb35-lloyd-ystrad]] Digwyddodd hyn yn 1208, a dyna gofnod olaf y castell.[[cite:cb35-brut-ystrad,cb35-cadw-ystrad]]"),
    ("## What Remains",
     "## Beth Sy’n Aros"),
    ("The castle covers a rather angular enclosure about 100 metres from north to south and 82 metres across. On the north, where it faces level ground, it keeps traces of a rampart and ditch; on every other side it stands above steep natural slopes.[[cite:cb35-cadw-ystrad]] In its northern part lie the foundations of a massive rectangular stone tower, 18 to 20 metres across, part of a group of buildings at least 30 metres across. In the south-west corner, gentle scarps mark an inner oval enclosure, about 35 metres by 30.[[cite:cb35-cadw-ystrad]]",
     "Mae’r castell yn gorchuddio clostir go onglog tua 100 metr o’r gogledd i’r de ac 82 metr ar draws. Ar y gogledd, lle mae’n wynebu tir gwastad, ceir olion rhagfur a ffos; ar bob ochr arall saif uwchben llethrau naturiol serth.[[cite:cb35-cadw-ystrad]] Yn ei ran ogleddol gorwedd sylfeini tŵr carreg petryal enfawr, 18 i 20 metr ar draws, rhan o gasgliad o adeiladau o leiaf 30 metr ar draws. Yn y gornel dde-orllewinol, mae sgarpiau isel yn nodi clostir hirgrwn mewnol, tua 35 metr wrth 30.[[cite:cb35-cadw-ystrad]]"),
    ("In 1808 Meyrick recorded that part of the keep still stood. A wall ran across it, and the larger part was divided again into two equal parts, with the remains of a well beside the dividing wall. The walls bore the marks of fire, and the floor of lime and earth lay under two or three inches of ash. When the moat round the keep was cleared, an ancient axe-head was found there. The site then belonged to John Lloyd of Mabws.[[cite:cb35-meyrick]]",
     "Cofnododd Meyrick yn 1808 fod rhan o’r gorthwr yn sefyll o hyd. Rhedai mur ar ei draws, a rhannwyd y rhan fwyaf eto yn ddwy ran gyfartal, gydag olion ffynnon wrth y mur rhannu. Roedd ôl tân ar y muriau, a gorweddai’r llawr o galch a phridd dan ddwy neu dair modfedd o ludw. Wrth glirio’r ffos o amgylch y gorthwr, cafwyd hen ben bwyell yno. Roedd y safle bryd hynny yn eiddo i John Lloyd o’r Mabws.[[cite:cb35-meyrick]]"),
    ("About a mile to the east, at Cwm-Meurig-Isaf, stands a second castle mound, steep-sided and flat-topped, about 5 metres high and 23 metres across, with a ditch around it. Cadw protects it too, and its records set the two sites side by side.[[cite:cb35-cadw-cwmmeurig,cb35-cadw-ystrad]]",
     "Tua milltir i’r dwyrain, yng Nghwm-Meurig-Isaf, saif ail domen castell, serth ei hochrau a gwastad ei phen, tua 5 metr o uchder a 23 metr ar draws, â ffos o’i hamgylch. Mae Cadw yn ei gwarchod hithau, ac mae ei gofnodion yn gosod y ddau safle ochr yn ochr.[[cite:cb35-cadw-cwmmeurig,cb35-cadw-ystrad]]"),
    ("## The Castle Hill and the School",
     "## Bryn y Castell a’r Ysgol"),
    ("Ystrad Meurig’s later fame came from learning. Edward Richard (1714–1777), scholar and poet, founded its grammar school, which was first held in the village church.[[cite:uni-ysm-cadw-school]] Meyrick wrote that Richard’s favourite walk was ‘along the elevated margin of the Castle Hill, which adjoins the village’. There, early each morning, with a wide view of hill and dale, rock and water before him, he composed his poems. His pastoral on the death of his mother, a dialogue between two shepherds, was finished at the end of the summer of 1765, and it was the first pastoral to appear in Cymraeg.[[cite:cb35-meyrick]]",
     "Daeth enwogrwydd diweddarach Ystrad Meurig o ddysg. Sefydlodd Edward Richard (1714–1777), ysgolhaig a bardd, ei ysgol ramadeg, a gynhaliwyd gyntaf yn eglwys y pentref.[[cite:uni-ysm-cadw-school]] Ysgrifennodd Meyrick mai hoff dro Richard oedd ar hyd ymyl uchel Bryn y Castell, sydd wrth ymyl y pentref. Yno, yn gynnar bob bore, â golygfa eang o fryn a dôl, craig a dŵr o’i flaen, y cyfansoddai ei gerddi. Gorffennwyd ei fugeilgerdd ar farwolaeth ei fam, ymddiddan rhwng dau fugail, ar ddiwedd haf 1765, a hi oedd y fugeilgerdd gyntaf i ymddangos yn Gymraeg.[[cite:cb35-meyrick]]"),
    ("## A Century on One Hill",
     "## Canrif ar Un Bryn"),
    ("Ystrad Meurig Castle holds a century of Ceredigion’s story on one hill. Gilbert’s garrison went out from it by night to Aberystwyth; the princes of Gwynedd burned it; the sons of Gruffudd ap Rhys rebuilt it and won back the north of the land for Deheubarth; the Lord Rhys and his sons held it; and Maelgwn threw it down rather than let it serve an invader. Its ditches, its scarps and the footings of its great tower are now protected by law, above the village where Edward Richard walked and wrote.[[cite:cb35-cadw-ystrad,cb35-meyrick]]",
     "Mae Castell Ystrad Meurig yn dal canrif o hanes Ceredigion ar un bryn. Aeth garsiwn Gilbert allan ohono liw nos i Aberystwyth; llosgodd tywysogion Gwynedd ef; ailgododd meibion Gruffudd ap Rhys ef ac adennill gogledd y wlad i Ddeheubarth; daliodd yr Arglwydd Rhys a’i feibion ef; a bwriodd Maelgwn ef i lawr yn hytrach na gadael iddo wasanaethu goresgynnwr. Mae ei ffosydd, ei sgarpiau a sylfeini ei dŵr mawr bellach dan warchodaeth y gyfraith, uwchben y pentref lle cerddai ac yr ysgrifennai Edward Richard.[[cite:cb35-cadw-ystrad,cb35-meyrick]]"),
    ("## More to Read",
     "## Mwy i’w Ddarllen"),
    ("-> place-cantref-uwch-aeron.html | The Cantref of Uwch Aeron",
     "-> place-cantref-uwch-aeron.html | Cantref Uwch Aeron"),
    ("-> place-ystrad-meurig.html | Ystrad Meurig School",
     "-> place-ystrad-meurig.html | Ysgol Ystrad Meurig"),
    ("-> place-southern-royal-seats.html | Royal Seats of Powys and the South",
     "-> place-southern-royal-seats.html | Llysoedd Brenhinol Powys a’r De"),
    ("-> place-strataflorida.html | Strata Florida",
     "-> place-strataflorida.html | Ystrad Fflur"),
    ("-> place-gaer-penrhos.html | Gaer Penrhôs, the Castle of Llanrhystud",
     "-> place-gaer-penrhos.html | Caer Penrhos, Castell Llanrhystud"),
    ("-> place-aberystwyth-castle.html | Aberystwyth Castle",
     "-> place-aberystwyth-castle.html | Castell Aberystwyth"),
    ("-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
     "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
     "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys"),
])

# ---------- trefilan-castle ----------
# ---------- trefilan-castle ----------
# ---------- Trefilan Castle (fragment for src/place_long_castle_b35.py; uses the b34 helpers _s, _page, _AO, _BHO,
# _SAM, _CADW, _LLOYD, _LEWIS, _LLOYD1_URL, _LLOYD2_URL). New sources opened and read on 28 December 2026: Cadw
# scheduled-monument full report CD077 (record 2557); Samuel Lewis, A Topographical Dictionary of Wales (1849, British
# History Online: Trêvilan); Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (1808),
# Introduction p. xi and p. 282; J. E. Lloyd, A History of Wales (1911), vol. II pp. 603, 649, 674-675, 680, 695,
# 710; Brut y Tywysogion, 1241-1282, in this site's library. Older keys reused for what their notes say:
# pm-maelgwn-dwb, pm-rhys-dwb, hw5-bj-1215, ch3-brut-1233, m105-rwb-lampeter1878,
# sp-saints-of-cardiff-and-gwent-add-ilan.

_MEYRICK = ("Samuel Rush Meyrick (London: T. Bensley, 1808); Internet Archive",
            "Samuel Rush Meyrick (Llundain: T. Bensley, 1808); Internet Archive")
_MEYRICK_URL = _AO + "b22008913"
_BRUT2 = ("The Red Book of Hergest text with John Williams ab Ithel’s translation (1860); History of Wales library",
          "Testun Llyfr Coch Hergest gyda chyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales")
_BRUT2_URL = "https://historyofwales.cymru/en/library/brut-tywysogion-1241-1282"

_s("cb35-cadw-trefilan", "Cadw", "Cadw", "Castell Trefilan: scheduled monument CD077, full report", *_CADW,
   "Reference CD077, ‘Castell Trefilan’, designated 14/09/1949; Ceredigion, community of Nantcwnlle; Defence, motte, "
   "medieval. A motte is a large conical or pyramidal mound of soil and/or stone, usually ringed by a wet or dry "
   "ditch, and surmounted by a tower of timber or stone. The remains of a motte and ditch of the medieval period (c. 1066–1540 AD); the mound is c. 6m to 6.6m "
   "high and c. 10.5m across the top, surrounded by a broad ditch c. 5m wide and 1.8m deep, with an outer bank rising "
   "c. 3.5m above the ditch and c. 1m above the field; an old trench appears to have been dug across the top. Aerial "
   "reconnaissance of cropmarks has confirmed an outer bailey to the south-west: a ditch some 5m wide runs west in a "
   "shallow arc, with the terminals of a gateway just west of the present road some 75m south-west of the motte, "
   "giving a projected enclosure some 87m wide by 123m long, with the motte at its north-east end. ‘Castell Trefilan "
   "reputedly established in 1233 can be associated with a princely house at Trefilan burnt in 1282 suggestive of a "
   "Llys site.’ The medieval church (now rebuilt), of the Deanery of Ultra-Aeron, lay some 20m north-east of the motte "
   "and may have been contemporary with the foundation of a borough town at Trefilan in the 13th century, this "
   "post-dating a Welsh vill recorded at Trefilan in 1304. Of national importance for its potential to enhance "
   "knowledge of medieval defensive practices; well preserved; an important relic of the medieval landscape.",
   "Cyfeirnod CD077, ‘Castell Trefilan’, dynodwyd 14/09/1949; Ceredigion, cymuned Nantcwnlle; amddiffynnol, mwnt, "
   "canoloesol. Twmpath mawr conigol neu byramidaidd o bridd a/neu garreg yw mwnt, gyda ffos wlyb neu sych o’i "
   "gwmpas fel arfer, a thŵr o bren neu garreg ar ei ben. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 OC); mae’r twmpath tua 6m i 6.6m o uchder a "
   "thua 10.5m ar draws ei ben, a ffos lydan tua 5m o led ac 1.8m o ddyfnder o’i gwmpas, gyda chlawdd allanol yn codi "
   "tua 3.5m uwchben y ffos a thua 1m uwchben y cae; mae’n ymddangos bod hen ffos wedi’i thorri ar draws y copa. "
   "Cadarnhaodd olion cnydau o’r awyr feili allanol i’r de-orllewin: ffos tua 5m o led yn rhedeg tua’r gorllewin mewn "
   "bwa bas, a phennau porth ychydig i’r gorllewin o’r ffordd bresennol tua 75m i’r de-orllewin o’r mwnt, gan roi "
   "lloc tua 87m o led a 123m o hyd, â’r mwnt yn ei ben gogledd-ddwyreiniol. Gellir cysylltu Castell Trefilan, a "
   "sefydlwyd yn ôl y sôn yn 1233, â thŷ tywysogaidd yn Nhrefilan a losgwyd yn 1282, sy’n awgrymu safle llys. Roedd yr "
   "eglwys ganoloesol (a ailgodwyd), yn Neoniaeth Uwch Aeron, tua 20m i’r gogledd-ddwyrain o’r mwnt, a gall berthyn i "
   "gyfnod sefydlu bwrdeistref yn Nhrefilan yn y 13eg ganrif, ar ôl tref Gymreig a gofnodwyd yn Nhrefilan yn 1304. O "
   "bwysigrwydd cenedlaethol; mewn cyflwr da; crair pwysig o’r dirwedd ganoloesol.",
   _SAM + "2557")
_s("cb35-lewis-trefilan", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Trêvilan (Trêf-Ilar)", *_LEWIS,
   "A parish in the union of Lampeter, Lower division of the hundred of Ilar, county of Cardigan, 7 miles (N. by W.) "
   "from Lampeter, with 317 inhabitants and 2,201 acres, ‘pleasantly situated in the Vale of Aëron, on the high road "
   "leading from Lampeter to Aberystwith’; in the south the small village of Tàlsarn on the bank of the Aeron, named "
   "from a branch of a Roman road or causeway, with fairs on 8 September and 7 November; the church dedicated to St "
   "Hilary, from whom the parish is supposed to take the name Trêv-Ilar; the church was taken down in 1806 and rebuilt "
   "smaller, and ‘the ancient font, a square basin upon a round pillar, has been preserved’; ‘Near the churchyard is a "
   "mound surrounded by a moat, called Castle Trêvilan, thought to be the site of a fortress of that name, which was "
   "begun by Maelgwyn ab Rhŷs, and completed by his son Maelgwyn Vychan, in the year 1233.’",
   "Plwyf yn undeb Llanbedr Pont Steffan, rhaniad isaf cantref Ilar, sir Aberteifi, 7 milltir (G. wrth O.) o Lanbedr, "
   "gyda 317 o drigolion a 2,201 erw, mewn safle dymunol yn Nyffryn Aeron, ar y ffordd fawr o Lanbedr i Aberystwyth; "
   "yn y de pentref bach Tal-sarn ar lan Aeron, a enwyd ar ôl cangen o ffordd neu sarn Rufeinig, gyda ffeiriau ar 8 "
   "Medi a 7 Tachwedd; yr eglwys wedi’i chysegru i Sant Hilari, y tybir i’r plwyf gael yr enw Tref-Ilar ohono; "
   "tynnwyd yr eglwys i lawr yn 1806 a’i hailgodi’n llai, a chadwyd y bedyddfaen hynafol, basn sgwâr ar biler crwn; "
   "ger y fynwent mae twmpath â ffos o’i amgylch, o’r enw Castell Trefilan, y credir ei fod yn safle caer o’r enw "
   "hwnnw, a ddechreuwyd gan Faelgwn ap Rhys ac a orffennwyd gan ei fab Maelgwn Fychan yn y flwyddyn 1233.",
   _BHO + "pp405-414")
_s("cb35-meyrick-trefilan", "Meyrick, County of Cardigan", "Meyrick, Sir Aberteifi",
   "The History and Antiquities of the County of Cardigan, Introduction p. xi and p. 282: Trevilan", *_MEYRICK,
   "p. xi: after taking Cardigan castle, ‘Maelgwyn after this finished the castle of Trevilan, which had been begun by "
   "his father’. p. 282 (Hundred of Ilar, Trevilan): the parish lies in the vale of Aeron, on the road from Lampeter "
   "to Aberystwyth; the old church had a nave and north aisle separated by four or five pointed arches, and was pulled "
   "down in May 1806 and a new church of a nave only built, ‘of much smaller dimensions’; dedicated to St Hilary; the "
   "font ‘equally ancient with the church’, a square basin on a round pillar; ‘Near the church is a circular mound of "
   "earth, surrounded by a moat, called Castell Trevilan’, with Powel’s words: ‘About the same time,’ namely, A. D. "
   "1233, ‘Maelgon Fychan, Maelgon ap Rhys’s son, finished Trefilean castle, which was begun in his father’s time’; "
   "about a mile to the south is the village of Tal y sarn, ‘the front or end of the causeway’, and Leland, speaking of "
   "Llanllyr nunnery, says ‘The village hard by it is caullid Talesarne Greene’.",
   "t. xi: wedi cipio castell Aberteifi, gorffennodd Maelgwn gastell Trefilan, a ddechreuwyd gan ei dad. t. 282 "
   "(Cantref Ilar, Trefilan): mae’r plwyf yn Nyffryn Aeron, ar y ffordd o Lanbedr i Aberystwyth; roedd gan yr hen "
   "eglwys gorff ac ystlys ogleddol wedi’u gwahanu gan bedwar neu bum bwa pigfain, a thynnwyd hi i lawr ym Mai 1806 a "
   "chodi eglwys newydd o gorff yn unig, yn llawer llai; wedi’i chysegru i Sant Hilari; y bedyddfaen cyn hyned â’r "
   "eglwys, basn sgwâr ar biler crwn; ger yr eglwys mae twmpath crwn o bridd â ffos o’i amgylch, o’r enw Castell "
   "Trefilan, gyda geiriau Powel: tua’r un amser, sef 1233 OC, gorffennodd Maelgwn Fychan, mab Maelgwn ap Rhys, "
   "gastell Trefilan, a ddechreuwyd yn amser ei dad; tua milltir i’r de mae pentref Tal-y-sarn, ‘pen y sarn’, a "
   "dywed Leland, wrth sôn am leiandy Llanllŷr, fod y pentref gerllaw yn cael ei alw’n Talesarne Greene.",
   _MEYRICK_URL)
_s("cb35-lloyd-llanllyr", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 603: the nunnery of Llanllyr", *_LLOYD,
   "‘Llanllyr, on the southern bank of the Aeron, was founded by Rhys ap Gruffydd as a daughter-house of Strata "
   "Florida’; it was one of two Cistercian nunneries of this period in Wales, which kept their place until the "
   "dissolution of the monasteries under Henry VIII.",
   "Sefydlwyd Llanllŷr, ar lan ddeheuol Aeron, gan Rys ap Gruffudd yn ferch-dŷ i Ystrad Fflur; roedd yn un o ddau "
   "leiandy Sistersaidd o’r cyfnod hwn yng Nghymru, a gadwodd eu lle hyd ddiddymu’r mynachlogydd dan Harri VIII.",
   _LLOYD2_URL)
_s("cb35-lloyd-1216", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 649: the partition at Aberdyfi, 1216", *_LLOYD,
   "Llywelyn made ‘a formal partition of the Welsh districts, a partition in which he wisely took no share for "
   "himself, but which gave him the more valuable status of overlord over the sons and grandsons of the Lord Rhys. It "
   "was made at Aberdovey early in 1216, in the presence of an assembly of magnates, which may be regarded as "
   "virtually a Welsh parliament, the first of its kind’; ‘The justice and moderation with which the delicate task of "
   "division was performed are evinced by the permanence of the results’. Maelgwn received in Dyfed the Uppermost "
   "Cantref (with Carmarthen), Cemais and Emlyn (with Cilgerran), in Ystrad Tywi the commotes of Mallaen and Hirfryn "
   "(with Llandovery), and in Ceredigion the two commotes of Gwinionydd and Mabwnion; Rhys Gryg had Cantref Mawr and "
   "Cantref Bychan with Cydweli and Carnwyllion; Ceredigion with Cardigan castle went to the sons of Gruffydd ap Rhys, "
   "except Maelgwn’s commotes, which lay along the Teifi.",
   "Gwnaeth Llywelyn raniad ffurfiol o’r ardaloedd Cymreig, rhaniad na chymerodd ef ei hun ddim ohono, ond a roddodd "
   "iddo safle gwerthfawrocach arglwydd pennaf ar feibion a wyrion yr Arglwydd Rhys. Fe’i gwnaed yn Aberdyfi yn gynnar "
   "yn 1216 gerbron cynulliad o wŷr mawr y gellir ei gyfrif bron yn senedd Gymreig, y gyntaf o’i bath; dengys "
   "parhad y canlyniadau mor gyfiawn a chymedrol y gwnaed y rhannu. Cafodd Maelgwn yn Nyfed y Cantref Gwarthaf (gyda "
   "Chaerfyrddin), Cemais ac Emlyn (gyda Chilgerran), yn Ystrad Tywi gymydau Mallaen a Hirfryn (gyda Llanymddyfri), ac "
   "yng Ngheredigion ddau gwmwd Gwynionydd a Mabwynion; cafodd Rhys Gryg y Cantref Mawr a’r Cantref Bychan gyda "
   "Chydweli a Charnwyllion; aeth Ceredigion a chastell Aberteifi i feibion Gruffudd ap Rhys, ac eithrio cymydau "
   "Maelgwn ar hyd afon Teifi.",
   _LLOYD2_URL)
_s("cb35-lloyd-1231", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 674–675 and note 110: Maelgwn Fychan and Cardigan, 1231", *_LLOYD,
   "Note 110: Maelgwn ap Rhys last appears on 20 November 1230; by 14 February 1231 his place had been taken by "
   "Maelgwn Fychan; he died at Llannerch Aeron and was buried in the chapter house of Strata Florida; ‘his lands were "
   "chiefly in Ceredigion below Aeron’. Text: ‘Maelgwn the Younger, who had just succeeded to the lands of his father "
   "Maelgwn in Ceredigion, had, with Rhys Gryg and Owain ap Gruffydd, thrown himself with zeal into the great uprising "
   "and had burnt the town of Cardigan to the castle gates. In a few days the castle itself was battered into "
   "surrender’, and Llywelyn ‘snatched from the grasp of the justiciar the proud fortress at the mouth of the Teifi’.",
   "Nodyn 110: mae Maelgwn ap Rhys yn ymddangos ddiwethaf ar 20 Tachwedd 1230; erbyn 14 Chwefror 1231 roedd Maelgwn "
   "Fychan yn ei le; bu farw yn Llannerch Aeron a’i gladdu yng nghabidyldy Ystrad Fflur; roedd ei diroedd yn bennaf "
   "yng Ngheredigion is Aeron. Testun: roedd Maelgwn Fychan, newydd etifeddu tiroedd ei dad yng Ngheredigion, gyda Rhys "
   "Gryg ac Owain ap Gruffudd, wedi taflu ei hun yn frwd i’r gwrthryfel mawr ac wedi llosgi tref Aberteifi hyd byrth y "
   "castell; o fewn ychydig ddyddiau curwyd y castell ei hun i ildio, a chipiodd Llywelyn y gaer falch wrth aber Teifi "
   "o afael yr ustus.",
   _LLOYD2_URL)
_s("cb35-lloyd-fychan", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 680, 695, 710 and 750: Maelgwn Fychan and his grandson Rhys Ieuanc", *_LLOYD,
   "p. 680: the princes of South Wales, Rhys Gryg, Owain ap Gruffydd and Maelgwn Fychan, attacked the town and castle "
   "of Carmarthen and cut it off on the seaward side by building a bridge across the Tywi; in March Henry of "
   "Turbeville came with a fleet from Bristol and the bridge was broken. p. 695: in 1240 Walter Marshal rebuilt the "
   "keep of Cardigan ‘in spite of the resistance of Maelgwn Fychan, the Welsh lord of Southern Ceredigion’. p. 710: "
   "‘Maelgwn was a prince of some energy’, allied by marriage with the rulers of Meirionnydd and Cydewain; in 1246 "
   "Maredudd ap Rhys Gryg and Maredudd ab Owain were sent with Nicholas of Meules against him; he took refuge in north "
   "Wales, and in November was allowed to return to Ceredigion as lord of the two commotes of Geneu’r Glyn and Is Coed; "
   "his men looked to his son Rhys, ‘daily growing into the likeness of the ideal deliverer’, but Rhys died at the end "
   "of June 1255, and he and his two sisters were laid to rest together in the chapter house of Strata Florida; note "
   "86: Maelgwn died in 1257. p. 750: in Ceredigion ‘Maelgwn Fychan was represented by his grandson, Rhys Ieuanc, "
   "who, just before the war of 1277, held the land north of the Ystwyth’ (the cantref of Penweddig); the index "
   "gives ‘Rhys ap Maelgwn. See Rhys Ieuanc’.",
   "t. 680: ymosododd tywysogion y de, Rhys Gryg, Owain ap Gruffudd a Maelgwn Fychan, ar dref a chastell Caerfyrddin, "
   "a’i dorri i ffwrdd ar ochr y môr drwy godi pont ar draws Tywi; ym mis Mawrth daeth Henry de Turbeville â llynges o "
   "Fryste a thorrwyd y bont. t. 695: yn 1240 ailgododd Walter Marshal orthwr Aberteifi er gwaethaf gwrthwynebiad "
   "Maelgwn Fychan, arglwydd Cymreig de Ceredigion. t. 710: roedd Maelgwn yn dywysog egnïol, yn perthyn drwy briodas i "
   "lywodraethwyr Meirionnydd a Chedewain; yn 1246 anfonwyd Maredudd ap Rhys Gryg a Maredudd ab Owain gyda Nicholas de "
   "Meules yn ei erbyn; ciliodd i’r gogledd, ac ym mis Tachwedd cafodd ddychwelyd i Geredigion yn arglwydd dau gwmwd "
   "Genau’r Glyn ac Is Coed; edrychai ei wŷr at ei fab Rhys, ond bu Rhys farw ddiwedd Mehefin 1255, a chladdwyd ef a’i "
   "ddwy chwaer gyda’i gilydd yng nghabidyldy Ystrad Fflur; nodyn 86: bu farw Maelgwn yn 1257. t. 750: yng "
   "Ngheredigion cynrychiolid Maelgwn Fychan gan ei ŵyr, Rhys Ieuanc, a ddaliai’r tir i’r gogledd o Ystwyth "
   "(cantref Penweddig) ychydig cyn rhyfel 1277; mae’r mynegai’n rhoi ‘Rhys ap Maelgwn. See Rhys Ieuanc’.",
   _LLOYD2_URL)
_s("cb35-brut-fychan", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, 1241–1282: the years 1242, 1253, 1254, 1257 and 1282 (in the chronicle’s reckoning)", *_BRUT2,
   "1242: ‘these castles in Wales were strengthened by Maelgwn the Little, Garthgrugyn’ (Welsh: ‘y gan Vaelgwn Vychan "
   "Garthgrugyn’); 1253: Gwenllian, daughter of young Maelgwn, died at Llanfihangel Gelynrod and was buried in the "
   "chapter house of the monks at Strata Florida; 1254: Rhys, only son of young Maelgwn, died after taking the habit "
   "of religion at Strata Florida and was buried there near his sister; 1257: ‘young Maelgwn died, and was buried in "
   "the chapter house of the monks, at Strata Florida’; 1282: on the feast of St Mary of the equinox Gruffudd ap "
   "Maredudd and ‘Rhys, son of Maelgwn the Little, son of Maelgwn, son of the lord Rhys’ took the town and castle of "
   "Aberystwyth, burned them and destroyed the rampart round them, ‘sparing the lives of the garrison, because the "
   "days of the passion were near’; that day Rhys ap Maelgwn won the cantref of Penweddig.",
   "1242: ‘y kadarnhawyt hynn o gestyll Ygkymry, y gan Vaelgwn Vychan Garthgrugyn’; 1253: bu farw Gwenllian ferch "
   "Maelgwn ieuanc yn Llanfihangel Gelynrod a’i chladdu yng nghabidyldy’r mynaich yn Ystrad Fflur; 1254: bu farw Rhys, "
   "unig fab Maelgwn ieuanc, wedi cymryd abid crefydd yn Ystrad Fflur, a’i gladdu yno ger ei chwaer; 1257: ‘y bu uarw "
   "Maelgwn ieuanc ac y cladwyt ygkabidyldy ymyneich yn Ystrat Flur’; 1282: ar ŵyl Fair y Cyhydedd cipiodd Gruffudd ap "
   "Maredudd a Rhys ap Maelgwn Fychan ap Maelgwn ap yr Arglwydd Rhys dref a chastell Aberystwyth, eu llosgi a "
   "distrywio’r gaer o’u cwmpas, ‘drwy arbet y heneideu yr castellwyr, o achaws dydyeu y diodeueint aoedynt yn agos’; "
   "y dydd hwnnw enillodd Rhys ap Maelgwn gantref Penweddig.",
   _BRUT2_URL)

LONG["trefilan-castle"] = _page([
    ("Castell Trefilan is a castle mound of the house of the Lord Rhys, beside the churchyard of Trefilan in the Vale of Aeron in Ceredigion.[[cite:cb35-lewis-trefilan,cb35-cadw-trefilan]] It was begun by Maelgwn ap Rhys, son of the Lord Rhys, and finished by his son Maelgwn Fychan in 1233.[[cite:ch3-brut-1233,cb35-lewis-trefilan]] Its mound still stands about six metres high inside its ditch, and Cadw protects it as a monument of national importance.[[cite:cb35-cadw-trefilan]]",
     "Twmpath castell o dŷ’r Arglwydd Rhys yw Castell Trefilan, wrth ymyl mynwent Trefilan yn Nyffryn Aeron yng Ngheredigion.[[cite:cb35-lewis-trefilan,cb35-cadw-trefilan]] Fe’i dechreuwyd gan Faelgwn ap Rhys, mab yr Arglwydd Rhys, a’i orffen gan ei fab Maelgwn Fychan yn 1233.[[cite:ch3-brut-1233,cb35-lewis-trefilan]] Mae ei dwmpath yn sefyll tua chwe metr o uchder o fewn ei ffos o hyd, ac mae Cadw yn ei warchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cb35-cadw-trefilan]]"),
    ("|| Stands | Beside Trefilan church, in the Vale of Aeron, 7 miles north of Lampeter[[cite:cb35-lewis-trefilan,cb35-cadw-trefilan]]",
     "|| Saif | Wrth eglwys Trefilan, yn Nyffryn Aeron, 7 milltir i’r gogledd o Lanbedr Pont Steffan[[cite:cb35-lewis-trefilan,cb35-cadw-trefilan]]"),
    ("|| Kind | A motte with a ditch, an outer bank and a bailey to the south-west[[cite:cb35-cadw-trefilan]]",
     "|| Math | Mwnt â ffos, clawdd allanol a beili i’r de-orllewin[[cite:cb35-cadw-trefilan]]"),
    ("|| Begun | By Maelgwn ap Rhys, who died in 1230[[cite:ch3-brut-1233,pm-maelgwn-dwb]]",
     "|| Dechreuwyd | Gan Faelgwn ap Rhys, a fu farw yn 1230[[cite:ch3-brut-1233,pm-maelgwn-dwb]]"),
    ("|| Finished | By Maelgwn Fychan, in 1233[[cite:ch3-brut-1233,cb35-lewis-trefilan]]",
     "|| Gorffennwyd | Gan Faelgwn Fychan, yn 1233[[cite:ch3-brut-1233,cb35-lewis-trefilan]]"),
    ("|| Protected | A scheduled monument (Cadw CD077), since 1949[[cite:cb35-cadw-trefilan]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw CD077), ers 1949[[cite:cb35-cadw-trefilan]]"),
    ("## A Mound in the Vale of Aeron",
     "## Twmpath yn Nyffryn Aeron"),
    ("Trefilan lies on the old high road from Lampeter to Aberystwyth, seven miles from Lampeter. Samuel Lewis, in 1849, called the country ‘boldly varied’ and the parish ‘pleasantly situated in the Vale of Aëron’.[[cite:cb35-lewis-trefilan]] About a mile to the south, on the bank of the river, stands the village of Talsarn. Its name means ‘the end of the causeway’, and Lewis tied it to a branch of a Roman road that ended there.[[cite:cb35-meyrick-trefilan,cb35-lewis-trefilan]]",
     "Mae Trefilan ar yr hen ffordd fawr o Lanbedr Pont Steffan i Aberystwyth, saith milltir o Lanbedr. Galwodd Samuel Lewis, yn 1849, y wlad yn amrywiol iawn, a’r plwyf mewn safle dymunol yn Nyffryn Aeron.[[cite:cb35-lewis-trefilan]] Tua milltir i’r de, ar lan yr afon, saif pentref Tal-sarn. Ystyr ei enw yw ‘pen y sarn’, a chysylltodd Lewis ef â changen o ffordd Rufeinig a ddeuai i ben yno.[[cite:cb35-meyrick-trefilan,cb35-lewis-trefilan]]"),
    ("The mound is about six metres high and about 10.5 metres across its flat top. A broad ditch, 5 metres wide and 1.8 metres deep, runs all round it, and beyond the ditch an outer bank rises 3.5 metres above its floor.[[cite:cb35-cadw-trefilan]] A motte of this kind, Cadw explains, was crowned by a tower of timber or stone. An old trench has been dug across the summit at some time.[[cite:cb35-cadw-trefilan]]",
     "Mae’r twmpath tua chwe metr o uchder a thua 10.5 metr ar draws ei ben gwastad. Mae ffos lydan, 5 metr o led ac 1.8 metr o ddyfnder, yn rhedeg o’i gwmpas i gyd, a thu hwnt i’r ffos mae clawdd allanol yn codi 3.5 metr uwchben ei gwaelod.[[cite:cb35-cadw-trefilan]] Ar ben mwnt o’r fath, eglura Cadw, safai tŵr o bren neu garreg. Torrwyd hen ffos ar draws y copa rywbryd.[[cite:cb35-cadw-trefilan]]"),
    ("The castle was larger than the mound alone. Pictures taken from the air have shown the marks of an outer bailey in the crops to the south-west. Its ditch, some 5 metres wide, curves west in a shallow arc, and the two ends of a gateway show just west of the present road, about 75 metres from the mound.[[cite:cb35-cadw-trefilan]] Cadw reckons the whole enclosure at about 87 metres wide and 123 metres long, with the motte at its north-east end.[[cite:cb35-cadw-trefilan]]",
     "Roedd y castell yn fwy na’r twmpath yn unig. Mae lluniau o’r awyr wedi dangos olion beili allanol yn y cnydau i’r de-orllewin. Mae ei ffos, tua 5 metr o led, yn troi tua’r gorllewin mewn bwa bas, ac mae dau ben porth i’w gweld ychydig i’r gorllewin o’r ffordd bresennol, tua 75 metr o’r twmpath.[[cite:cb35-cadw-trefilan]] Mae Cadw yn cyfrif y lloc cyfan tua 87 metr o led a 123 metr o hyd, â’r mwnt yn ei ben gogledd-ddwyreiniol.[[cite:cb35-cadw-trefilan]]"),
    ("Across the river lay one of the gifts of the Lord Rhys to the Church. Llanllyr, on the southern bank of the Aeron, was founded by Rhys ap Gruffudd as a house of nuns and a daughter of Strata Florida.[[cite:cb35-lloyd-llanllyr]] The antiquary John Leland, writing of Llanllyr, called the village beside it ‘Talesarne Greene’.[[cite:cb35-meyrick-trefilan]]",
     "Dros yr afon roedd un o roddion yr Arglwydd Rhys i’r Eglwys. Sefydlwyd Llanllŷr, ar lan ddeheuol Aeron, gan Rys ap Gruffudd yn dŷ lleianod ac yn ferch i Ystrad Fflur.[[cite:cb35-lloyd-llanllyr]] Galwodd yr hynafiaethydd John Leland, wrth ysgrifennu am Lanllŷr, y pentref gerllaw yn ‘Talesarne Greene’.[[cite:cb35-meyrick-trefilan]]"),
    ("## Maelgwn ap Rhys, Son of the Lord Rhys",
     "## Maelgwn ap Rhys, Mab yr Arglwydd Rhys"),
    ("The Lord Rhys ruled Deheubarth until his death on 28 April 1197. With his wife Gwenllian, daughter of Madog ap Maredudd of Powys, he had eight sons, among them Gruffudd, Rhys Gryg and Maelgwn.[[cite:pm-rhys-dwb]] Maelgwn first appears at the siege of Tenby in 1187, and in 1188 he took the cross when Gerald of Wales toured the country.[[cite:pm-maelgwn-dwb]]",
     "Teyrnasodd yr Arglwydd Rhys dros Ddeheubarth hyd ei farw ar 28 Ebrill 1197. Gyda’i wraig Gwenllian, merch Madog ap Maredudd o Bowys, cafodd wyth mab, yn eu plith Gruffudd, Rhys Gryg a Maelgwn.[[cite:pm-rhys-dwb]] Mae Maelgwn yn ymddangos gyntaf yng ngwarchae Dinbych-y-pysgod yn 1187, ac yn 1188 cymerodd y groes pan deithiodd Gerallt Gymro drwy’r wlad.[[cite:pm-maelgwn-dwb]]"),
    ("After his father died, Maelgwn came home from exile to win a large share of the old lands of Deheubarth. In 1199 he became lord of Ceredigion, though in 1207 he lost its northern commotes to Llywelyn ab Iorwerth of Gwynedd.[[cite:pm-maelgwn-dwb]] In time he went over to Llywelyn’s side.[[cite:pm-maelgwn-dwb]]",
     "Wedi marw ei dad, daeth Maelgwn adref o alltudiaeth i ennill rhan fawr o hen diroedd Deheubarth. Yn 1199 daeth yn arglwydd Ceredigion, er iddo golli ei chymydau gogleddol i Lywelyn ab Iorwerth o Wynedd yn 1207.[[cite:pm-maelgwn-dwb]] Ymhen amser aeth i ochr Llywelyn.[[cite:pm-maelgwn-dwb]]"),
    ("## The Share of Land at Aberdyfi",
     "## Y Gyfran o Dir yn Aberdyfi"),
    ("Early in 1216 Llywelyn ab Iorwerth called the princes of Wales and the wise men of Gwynedd to Aberdyfi. There the lands of the Lord Rhys were shared out among his sons and grandsons, in what the chronicle calls ‘cyfran o tir’, a share of land.[[cite:hw5-bj-1215,cb35-lloyd-1216]] J. E. Lloyd wrote that Llywelyn ‘wisely took no share for himself’, and that the assembly ‘may be regarded as virtually a Welsh parliament, the first of its kind’.[[cite:cb35-lloyd-1216]]",
     "Yn gynnar yn 1216 galwodd Llywelyn ab Iorwerth dywysogion Cymru a doethion Gwynedd i Aberdyfi. Yno rhannwyd tiroedd yr Arglwydd Rhys rhwng ei feibion a’i wyrion, yn yr hyn y mae’r cronicl yn ei alw’n ‘gyfran o tir’.[[cite:hw5-bj-1215,cb35-lloyd-1216]] Ysgrifennodd J. E. Lloyd na chymerodd Llywelyn ddim ohono iddo’i hun, ac y gellir cyfrif y cynulliad bron yn senedd Gymreig, y gyntaf o’i bath.[[cite:cb35-lloyd-1216]]"),
    ("Maelgwn’s share was large. In Dyfed he received the Cantref Gwarthaf with Carmarthen, and Cemais and Emlyn with the castle of Cilgerran. In Ystrad Tywi he had the commotes of Mallaen and Hirfryn with Llandovery, and in Ceredigion the two commotes of Gwynionydd and Mabwynion, along the Teifi.[[cite:cb35-lloyd-1216]] Lloyd judged the work well done: ‘The justice and moderation with which the delicate task of division was performed are evinced by the permanence of the results.’[[cite:cb35-lloyd-1216]]",
     "Roedd cyfran Maelgwn yn fawr. Yn Nyfed cafodd y Cantref Gwarthaf gyda Chaerfyrddin, a Chemais ac Emlyn gyda chastell Cilgerran. Yn Ystrad Tywi cafodd gymydau Mallaen a Hirfryn gyda Llanymddyfri, ac yng Ngheredigion ddau gwmwd Gwynionydd a Mabwynion, ar hyd afon Teifi.[[cite:cb35-lloyd-1216]] Barnodd Lloyd fod y gwaith wedi’i wneud yn dda: dengys parhad y canlyniadau mor gyfiawn a chymedrol y cyflawnwyd y dasg dyner o rannu.[[cite:cb35-lloyd-1216]]"),
    ("## Begun by the Father, Finished by the Son",
     "## Dechrau gan y Tad, Gorffen gan y Mab"),
    ("Maelgwn ap Rhys died at Llannerch Aeron, in the same valley, late in 1230. He was buried in the chapter house of Strata Florida.[[cite:pm-maelgwn-dwb,cb35-lloyd-1231]] His lands, Lloyd wrote, lay chiefly in Ceredigion below the Aeron.[[cite:cb35-lloyd-1231]] The last record of him alive is dated 20 November 1230, and by 14 February 1231 his son Maelgwn Fychan had taken his place.[[cite:cb35-lloyd-1231]]",
     "Bu farw Maelgwn ap Rhys yn Llannerch Aeron, yn yr un dyffryn, ddiwedd 1230. Fe’i claddwyd yng nghabidyldy Ystrad Fflur.[[cite:pm-maelgwn-dwb,cb35-lloyd-1231]] Roedd ei diroedd, ysgrifennodd Lloyd, yn bennaf yng Ngheredigion is Aeron.[[cite:cb35-lloyd-1231]] Mae’r cofnod olaf ohono’n fyw wedi’i ddyddio 20 Tachwedd 1230, ac erbyn 14 Chwefror 1231 roedd ei fab Maelgwn Fychan yn ei le.[[cite:cb35-lloyd-1231]]"),
    ("The son lost no time. In 1231, with Rhys Gryg and Owain ap Gruffudd, he joined Llywelyn’s great rising and burnt the town of Cardigan to the castle gates. Within a few days the castle itself was battered into surrender, and Llywelyn won back ‘the proud fortress at the mouth of the Teifi’.[[cite:cb35-lloyd-1231]]",
     "Ni wastraffodd y mab amser. Yn 1231, gyda Rhys Gryg ac Owain ap Gruffudd, ymunodd â gwrthryfel mawr Llywelyn a llosgi tref Aberteifi hyd byrth y castell. O fewn ychydig ddyddiau curwyd y castell ei hun i ildio, ac enillodd Llywelyn yn ôl y gaer falch wrth aber Teifi.[[cite:cb35-lloyd-1231]]"),
    ("In 1233 Maelgwn Fychan marched again. With Owain ap Gruffudd, Rhys Gryg and their sons, the army of Llywelyn and the army of Richard Marshal, earl of Pembroke, he besieged Carmarthen for three months. The besiegers built a bridge across the Tywi to cut the castle off from the sea.[[cite:ch3-brut-1233,cb35-lloyd-fychan]]",
     "Yn 1233 aeth Maelgwn Fychan i ryfel eto. Gydag Owain ap Gruffudd, Rhys Gryg a’u meibion, byddin Llywelyn a byddin Richard Marshal, iarll Penfro, bu’n gwarchae ar Gaerfyrddin am dri mis. Cododd y gwarchaewyr bont ar draws Tywi i dorri’r castell i ffwrdd oddi wrth y môr.[[cite:ch3-brut-1233,cb35-lloyd-fychan]]"),
    ("The same year he finished his father’s work at Trefilan. The chronicle’s words are plain: ‘Y ulwydyn honno y gorffennawd Maelgwn Vychan … adeilat castell Tref Ilan yr hwnn a dechreuassei Uaelgwn y dat kynno hynny’, the same year Maelgwn Fychan completed the building of the castle of Trefilan, which his father Maelgwn had begun before.[[cite:ch3-brut-1233]] The historian David Powel retold it in English, and Samuel Rush Meyrick quoted his words in his history of the county in 1808.[[cite:cb35-meyrick-trefilan]]",
     "Yr un flwyddyn gorffennodd waith ei dad yn Nhrefilan. Mae geiriau’r cronicl yn blaen: ‘Y ulwydyn honno y gorffennawd Maelgwn Vychan … adeilat castell Tref Ilan yr hwnn a dechreuassei Uaelgwn y dat kynno hynny.’[[cite:ch3-brut-1233]] Adroddodd yr hanesydd David Powel yr hanes yn Saesneg, a dyfynnodd Samuel Rush Meyrick ei eiriau yn ei hanes y sir yn 1808.[[cite:cb35-meyrick-trefilan]]"),
    ("## Maelgwn Fychan, Lord of Southern Ceredigion",
     "## Maelgwn Fychan, Arglwydd De Ceredigion"),
    ("Lloyd called Maelgwn Fychan ‘the Welsh lord of Southern Ceredigion’ and ‘a prince of some energy’. He was allied by marriage with the rulers of Meirionnydd and Cydewain.[[cite:cb35-lloyd-fychan]] In 1240 he resisted Walter Marshal when the English rebuilt the keep of Cardigan, and in 1242 the chronicle records that he strengthened the castle of Garthgrugyn.[[cite:cb35-lloyd-fychan,cb35-brut-fychan]]",
     "Galwodd Lloyd Faelgwn Fychan yn arglwydd Cymreig de Ceredigion ac yn dywysog egnïol. Roedd yn perthyn drwy briodas i lywodraethwyr Meirionnydd a Chedewain.[[cite:cb35-lloyd-fychan]] Yn 1240 gwrthwynebodd Walter Marshal pan ailgododd y Saeson orthwr Aberteifi, ac yn 1242 mae’r cronicl yn cofnodi iddo gadarnhau castell Garthgrugyn.[[cite:cb35-lloyd-fychan,cb35-brut-fychan]]"),
    ("In 1246 the king sent Nicholas of Meules, with Maredudd ap Rhys Gryg and Maredudd ab Owain, against him, and he withdrew to north Wales. In November of that year he returned to Ceredigion as lord of the commotes of Geneu’r Glyn and Is Coed.[[cite:cb35-lloyd-fychan]] His people looked to his son Rhys, whom Lloyd describes as ‘daily growing into the likeness of the ideal deliverer’.[[cite:cb35-lloyd-fychan]] Rhys died in 1255, after taking the habit of religion at Strata Florida, and was buried there beside his sister Gwenllian.[[cite:cb35-lloyd-fychan,cb35-brut-fychan]] Maelgwn Fychan died in 1257 and was buried in the chapter house of the monks at Strata Florida, with his father.[[cite:cb35-brut-fychan,cb35-lloyd-fychan]]",
     "Yn 1246 anfonodd y brenin Nicholas de Meules, gyda Maredudd ap Rhys Gryg a Maredudd ab Owain, yn ei erbyn, a chiliodd i’r gogledd. Ym mis Tachwedd y flwyddyn honno dychwelodd i Geredigion yn arglwydd cymydau Genau’r Glyn ac Is Coed.[[cite:cb35-lloyd-fychan]] Edrychai ei bobl at ei fab Rhys, a ddisgrifiodd Lloyd fel un a dyfai bob dydd yn debycach i’r gwaredwr delfrydol.[[cite:cb35-lloyd-fychan]] Bu Rhys farw yn 1255, wedi cymryd abid crefydd yn Ystrad Fflur, a’i gladdu yno wrth ymyl ei chwaer Gwenllian.[[cite:cb35-lloyd-fychan,cb35-brut-fychan]] Bu farw Maelgwn Fychan yn 1257 a’i gladdu yng nghabidyldy’r mynaich yn Ystrad Fflur, gyda’i dad.[[cite:cb35-brut-fychan,cb35-lloyd-fychan]]"),
    ("## A Princely House and a Little Borough",
     "## Tŷ Tywysogaidd a Bwrdeistref Fach"),
    ("Trefilan was more than a fort. Cadw links the castle with a princely house at Trefilan that was burnt in 1282, a sign that a llys, a court of the Welsh lords, stood here.[[cite:cb35-cadw-trefilan]] That was the year of the last war of Llywelyn ap Gruffudd. On the feast of Mary in March, Rhys ap Maelgwn took the town and castle of Aberystwyth with Gruffudd ap Maredudd, ‘sparing the lives of the garrison, because the days of the passion were near’. The same day Rhys won the cantref of Penweddig.[[cite:cb35-brut-fychan]] Lloyd names him Rhys Ieuanc, the grandson of Maelgwn Fychan, who held the land north of the Ystwyth before the war of 1277.[[cite:cb35-lloyd-fychan]]",
     "Roedd Trefilan yn fwy na chaer. Mae Cadw yn cysylltu’r castell â thŷ tywysogaidd yn Nhrefilan a losgwyd yn 1282, arwydd bod llys arglwyddi Cymru yn sefyll yma.[[cite:cb35-cadw-trefilan]] Honno oedd blwyddyn rhyfel olaf Llywelyn ap Gruffudd. Ar ŵyl Fair y Cyhydedd cipiodd Rhys ap Maelgwn dref a chastell Aberystwyth gyda Gruffudd ap Maredudd, ‘drwy arbet y heneideu yr castellwyr, o achaws dydyeu y diodeueint aoedynt yn agos’. Yr un dydd enillodd Rhys gantref Penweddig.[[cite:cb35-brut-fychan]] Mae Lloyd yn ei enwi’n Rhys Ieuanc, ŵyr Maelgwn Fychan, a ddaliai’r tir i’r gogledd o Ystwyth cyn rhyfel 1277.[[cite:cb35-lloyd-fychan]]"),
    ("Cadw records a borough town founded at Trefilan in the 13th century, and a Welsh township there in 1304.[[cite:cb35-cadw-trefilan]] In 1308 Rhys ap Gruffudd, the king’s esquire, was granted the Crown’s rights in the townships of Lampeter, Trefilan, Silian and Nistuinam.[[cite:m105-rwb-lampeter1878]]",
     "Mae Cadw yn cofnodi bwrdeistref a sefydlwyd yn Nhrefilan yn y 13eg ganrif, a thref Gymreig yno yn 1304.[[cite:cb35-cadw-trefilan]] Yn 1308 rhoddwyd i Rys ap Gruffudd, ysgwier y brenin, hawliau’r Goron yn nhrefi Llanbedr Pont Steffan, Trefilan, Silian a Nistuinam.[[cite:m105-rwb-lampeter1878]]"),
    ("## The Church Beside the Mound",
     "## Yr Eglwys Wrth y Twmpath"),
    ("The medieval church stood only about 20 metres north-east of the mound and belonged to the deanery of Uwch Aeron, above the Aeron.[[cite:cb35-cadw-trefilan]] Meyrick described its old nave and north aisle, divided by four or five pointed arches. It was pulled down in May 1806 and a smaller church of a single nave was built in its place.[[cite:cb35-meyrick-trefilan]] The old font, a square basin on a round pillar, was kept.[[cite:cb35-lewis-trefilan,cb35-meyrick-trefilan]]",
     "Safai’r eglwys ganoloesol tua 20 metr yn unig i’r gogledd-ddwyrain o’r twmpath, ac roedd yn perthyn i ddeoniaeth Uwch Aeron.[[cite:cb35-cadw-trefilan]] Disgrifiodd Meyrick ei hen gorff a’i hystlys ogleddol, wedi’u rhannu gan bedwar neu bum bwa pigfain. Fe’i tynnwyd i lawr ym Mai 1806 a chodwyd eglwys lai o un corff yn ei lle.[[cite:cb35-meyrick-trefilan]] Cadwyd yr hen fedyddfaen, basn sgwâr ar biler crwn.[[cite:cb35-lewis-trefilan,cb35-meyrick-trefilan]]"),
    ("Lewis and Meyrick both record the church as dedicated to Saint Hilary, and Lewis gave the parish name as Tref-Ilar.[[cite:cb35-lewis-trefilan,cb35-meyrick-trefilan]] The Lives of the British Saints count Trefilan among the places that bear the name of Ilan, bishop and martyr, the patron of Eglwysilan in Glamorgan.[[cite:sp-saints-of-cardiff-and-gwent-add-ilan]]",
     "Mae Lewis a Meyrick ill dau yn cofnodi bod yr eglwys wedi’i chysegru i Sant Hilari, a rhoddodd Lewis enw’r plwyf fel Tref-Ilar.[[cite:cb35-lewis-trefilan,cb35-meyrick-trefilan]] Mae The Lives of the British Saints yn cyfrif Trefilan ymhlith y lleoedd sy’n dwyn enw Ilan, esgob a merthyr, nawddsant Eglwysilan ym Morgannwg.[[cite:sp-saints-of-cardiff-and-gwent-add-ilan]]"),
    ("## Trefilan Today",
     "## Trefilan Heddiw"),
    ("The mound was scheduled on 14 September 1949, and it lies today in the community of Nantcwnlle.[[cite:cb35-cadw-trefilan]] Cadw describes it as well preserved and an important relic of the medieval landscape, with a strong likelihood that the remains of its buildings and the layers of its daily life survive in the ground.[[cite:cb35-cadw-trefilan]]",
     "Cofrestrwyd y twmpath yn heneb ar 14 Medi 1949, ac mae heddiw yng nghymuned Nantcwnlle.[[cite:cb35-cadw-trefilan]] Mae Cadw yn ei ddisgrifio fel heneb mewn cyflwr da a chrair pwysig o’r dirwedd ganoloesol, gyda phob tebygolrwydd bod olion ei adeiladau a haenau ei fywyd beunyddiol wedi goroesi yn y ddaear.[[cite:cb35-cadw-trefilan]]"),
    ("Trefilan holds the story of one line of the house of the Lord Rhys in one small place. Maelgwn ap Rhys began it in the years after the share of land under Llywelyn ab Iorwerth, his son Maelgwn Fychan finished it in the year he besieged Carmarthen, and Maelgwn Fychan’s grandson Rhys won Aberystwyth and Penweddig in the last war of Llywelyn ap Gruffudd. The mound still rises by the churchyard in the Vale of Aeron, a work of the princes of Deheubarth that has stood for almost 800 years.[[cite:ch3-brut-1233,cb35-brut-fychan,cb35-lloyd-fychan,cb35-cadw-trefilan]]",
     "Mae Trefilan yn dal hanes un gangen o dŷ’r Arglwydd Rhys mewn un lle bach. Dechreuodd Maelgwn ap Rhys ef yn y blynyddoedd wedi’r gyfran o dir dan Lywelyn ab Iorwerth, gorffennodd ei fab Maelgwn Fychan ef yn y flwyddyn y bu’n gwarchae ar Gaerfyrddin, ac enillodd Rhys, ŵyr Maelgwn Fychan, Aberystwyth a Phenweddig yn rhyfel olaf Llywelyn ap Gruffudd. Mae’r twmpath yn codi o hyd wrth y fynwent yn Nyffryn Aeron, gwaith gan dywysogion Deheubarth sydd wedi sefyll ers bron i 800 mlynedd.[[cite:ch3-brut-1233,cb35-brut-fychan,cb35-lloyd-fychan,cb35-cadw-trefilan]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
     "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("-> person-rhys-gryg.html | Rhys Gryg",
     "-> person-rhys-gryg.html | Rhys Gryg"),
    ("-> place-strataflorida.html | Strata Florida Abbey",
     "-> place-strataflorida.html | Abaty Ystrad Fflur"),
    ("-> place-llanerchaeron.html | Llanerchaeron",
     "-> place-llanerchaeron.html | Llanerchaeron"),
    ("-> place-carmarthen-castle.html | Carmarthen Castle",
     "-> place-carmarthen-castle.html | Castell Caerfyrddin"),
    ("-> place-aberystwyth-castle.html | Aberystwyth Castle",
     "-> place-aberystwyth-castle.html | Castell Aberystwyth"),
    ("-> place-cardigan.html | Cardigan",
     "-> place-cardigan.html | Aberteifi"),
])

# ---------- tredustan-motte ----------
# ---------- tredustan-motte ----------
# ---------- Tredustan Motte (fragment for src/place_long_castle_b35.py; uses the b34 helpers _s, _page, _AO, _BHO,
# _SAM, _CADW, _LLOYD, _LEWIS, _LLOYD1_URL, _LLOYD2_URL). New sources opened and read on 28 December 2026: Cadw
# scheduled-monument full reports BR082 (record 793), BR083 (record 1737) and BR015 (record 3820); Theophilus Jones, A
# History of the County of Brecknock, Glanusk edition, vol. I (1909), pp. 60-61 and p. 155, and vol. II (1911),
# pp. 73-74; T. R. Phillips (ed.), The Breconshire Border (Talgarth, 1926), pp. 35-37 and 112-113; Samuel Lewis, A
# Topographical Dictionary of Wales (1849, British History Online: Talgarth). Older keys reused for what their notes
# say: t3b-lloyd-talgarth, cf-talg-lloyd-ch8, tlg-wade-desitu, tlg-lloyd-1088, tlg-lloyd-bernard, cb12-lloyd-bronllys,
# cb18-lewis-talgarth, cb18-lloyd-1262, lh-cpat-midwye, bk-brecon-priory-monasteries-tj-strata.

_JONES1 = ("Theophilus Jones, ed. Lord Glanusk (Brecknock: Blissett, Davies, 1909); Internet Archive",
           "Theophilus Jones, gol. yr Arglwydd Glanusk (Aberhonddu: Blissett, Davies, 1909); Internet Archive")
_JONES2 = ("Theophilus Jones, ed. Lord Glanusk (Brecknock: Blissett, Davies, 1911); Internet Archive",
           "Theophilus Jones, gol. yr Arglwydd Glanusk (Aberhonddu: Blissett, Davies, 1911); Internet Archive")
_PHIL = ("Thomas Richards Phillips, ed. (Talgarth: D. J. Morgan, 1926); Internet Archive",
         "Thomas Richards Phillips, gol. (Talgarth: D. J. Morgan, 1926); Internet Archive")
_PHIL_URL = _AO + "phillips-breconshire-border"

_s("cb35-cadw-tredustan", "Cadw", "Cadw", "Tredustan Castle Mound: scheduled monument BR082, full report", *_CADW,
   "Reference BR082, ‘Tredustan Castle Mound’; Powys, community of Talgarth; easting 314001, northing 232429; Defence, "
   "motte, medieval. The remains of a motte and ditch of the medieval period (c. 1066–1540 AD): a large elongated motte, "
   "orientated N/S, with a long and narrow summit 11m long; its original shape altered by the development of the "
   "adjacent farm; steep sided, around 5m high on the W and 3.5m high on the E, where the surrounding ground is slightly "
   "higher; the surrounding ditch completely filled in; the bailey was probably located to the E. On the opposite side of "
   "the Afon Llynfi from Trefecca Castle Mound (BR083), ‘and together they would have commanded the gorge of the "
   "Llynfi’. Of national importance for its potential to enhance knowledge of medieval defensive practices; "
   "well-preserved and an important relic of the medieval landscape; a strong probability of structural evidence and "
   "intact associated deposits.",
   "Cyfeirnod BR082, ‘Tredustan Castle Mound’; Powys, cymuned Talgarth; dwyreiniad 314001, gogleddiad 232429; "
   "amddiffynnol, mwnt, canoloesol. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 OC): mwnt hirgul mawr, o’r "
   "gogledd i’r de, â chopa hir a chul 11m o hyd; newidiwyd ei siâp gwreiddiol gan ddatblygiad y fferm gyfagos; ochrau "
   "serth, tua 5m o uchder ar y gorllewin a 3.5m ar y dwyrain, lle mae’r tir o’i amgylch ychydig yn uwch; y ffos o’i "
   "amgylch wedi’i llenwi’n llwyr; roedd y beili, mae’n debyg, i’r dwyrain. Ar yr ochr arall i afon Llynfi i Trefecca "
   "Castle Mound (BR083), a gyda’i gilydd byddent wedi rheoli ceunant Llynfi. O bwysigrwydd cenedlaethol am yr hyn y gall "
   "ei ddysgu am ddulliau amddiffyn canoloesol; mewn cyflwr da ac yn grair pwysig o’r dirwedd ganoloesol; tebygolrwydd "
   "cryf bod olion adeiladau a haenau cyflawn wedi goroesi.",
   _SAM + "793")
_s("cb35-cadw-trefecca", "Cadw", "Cadw", "Trefecca Castle Mound: scheduled monument BR083, full report", *_CADW,
   "Reference BR083, ‘Trefecca Castle Mound’; Powys, community of Talgarth; easting 314182, northing 232321 (about 230 yards "
   "from BR082 at easting 314001, northing 232429, by the two grid references); Defence, motte, medieval. The remains of "
   "a motte and ditch of the medieval period (c. 1066–1540 AD): a shapeless mound, 2.4m high, in a private garden to the "
   "E of the Afon Llynfi; much of the W side removed during the building of the railway cutting in the 19th century; the "
   "probable site of the bailey lies to the E, in an area now occupied by a house and garden; of national importance.",
   "Cyfeirnod BR083, ‘Trefecca Castle Mound’; Powys, cymuned Talgarth; dwyreiniad 314182, gogleddiad 232321 (tua 230 llath o "
   "BR082 yn nwyreiniad 314001, gogleddiad 232429, yn ôl y ddau gyfeirnod grid); amddiffynnol, mwnt, canoloesol. Olion "
   "mwnt a ffos canoloesol (tua 1066–1540 OC): twmpath di-siâp, 2.4m o uchder, mewn gardd breifat i’r dwyrain o afon "
   "Llynfi; symudwyd llawer o’r ochr orllewinol wrth dorri ffos y rheilffordd yn y 19eg ganrif; mae safle tebygol y "
   "beili i’r dwyrain, lle mae tŷ a gardd heddiw; o bwysigrwydd cenedlaethol.",
   _SAM + "1737")
_s("cb35-cadw-dinas", "Cadw", "Cadw", "Castell Dinas: scheduled monument BR015, full report", *_CADW,
   "Reference BR015, ‘Castell Dinas’; Powys, community of Talgarth. A multivallate Iron Age hillfort of around 9 "
   "hectares, ‘within which a Medieval Castle was built sometime between AD 1070 and 1075, although the standing remains "
   "probably date to the thirteenth century AD’; on a hilltop overlooking the pass between Mynydd Troed and the Black "
   "Mountains; a stone-built keep with a curtain wall on top of the Iron Age defences, a gatehouse, towers and a well.",
   "Cyfeirnod BR015, ‘Castell Dinas’; Powys, cymuned Talgarth. Bryngaer aml-gloddiog o Oes yr Haearn, tua 9 hectar, a "
   "chastell canoloesol wedi’i godi ynddi rywbryd rhwng 1070 a 1075 OC, er bod yr olion sy’n sefyll yn perthyn i’r "
   "drydedd ganrif ar ddeg, mae’n debyg; ar ben bryn uwchben y bwlch rhwng Mynydd Troed a’r Mynyddoedd Duon; gorthwr "
   "carreg â llenfur ar ben amddiffynfeydd Oes yr Haearn, porthdy, tyrau a ffynnon.",
   _SAM + "3820")
_s("cb35-jones-tredustan", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, Glanusk edition, vol. I, pp. 60–61", *_JONES1,
   "p. 60: after Rhys ap Tewdwr fell, ‘the fury of the battle ceased not till the residence of Bleddin was attacked on "
   "the eastern side, where it was most assailable and where he himself, as we learn from Hugh Thomas as well as some "
   "other MSS., was slain while gallantly defending his life, his liberty, and his country’; ‘Thus fell Bleddin ap "
   "Maenarch, and with him perished the independence of Brecheiniog as a British state or province’; note 3: Bleddin was "
   "buried at Strata Florida; he left two sons, Gwrgan, from whom are descended the Wogans of Pembrokeshire and several "
   "families in Brecknockshire, and Cradoc. p. 61: Bernard Newmarch distributed the land to the knights who came with "
   "him, ‘reserving to himself the principal parts, with the seigniory of the whole’; among them ‘to Sir Humphrey "
   "Sollers, the manor of Tredustan’ (index: ‘Sollers, Sir Humphrey, 61’; ‘Tredustan, manor of, 61’).",
   "t. 60: wedi i Rys ap Tewdwr gwympo, ni pheidiodd y frwydr nes ymosod ar breswylfa Bleddyn ar yr ochr ddwyreiniol, "
   "lle’r oedd hawsaf ei chyrraedd, a lle lladdwyd ef, yn ôl Hugh Thomas a llawysgrifau eraill, ‘while gallantly "
   "defending his life, his liberty, and his country’; ‘Thus fell Bleddin ap Maenarch, and with him perished the "
   "independence of Brecheiniog as a British state or province’; nodyn 3: claddwyd Bleddyn yn Ystrad Fflur; gadawodd "
   "ddau fab, Gwrgan, y disgyn ohono Wogaiaid sir Benfro a sawl teulu ym Mrycheiniog, a Charadog. t. 61: rhannodd "
   "Bernard Newmarch y tir rhwng y marchogion a ddaeth gydag ef, gan gadw’r prif rannau iddo’i hun ac arglwyddiaeth y "
   "cyfan; yn eu plith ‘to Sir Humphrey Sollers, the manor of Tredustan’ (mynegai: ‘Sollers, Sir Humphrey, 61’; "
   "‘Tredustan, manor of, 61’).",
   _AO + "historyofcountyo01jone")
_s("cb35-jones-1854", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, Glanusk edition, vol. I, p. 155", *_JONES1,
   "In 1854 the petty sessional divisions were rearranged: Hay was taken out of Talgarth division, and ‘Llanfillo, "
   "Llandefaelog-Tregraig with the hamlets of Tredustan and Trefeinon (formerly in the Pencelly division) were added to "
   "Talgarth’.",
   "Yn 1854 ad-drefnwyd yr adrannau sesiynau bach: tynnwyd y Gelli o adran Talgarth, ac ychwanegwyd at Dalgarth "
   "Lanfilo, a Llandyfaelog Tre’r-graig gyda phentrefannau Tredwstan a Threfeinon (gynt yn adran Pencelli).",
   _AO + "historyofcountyo01jone")
_s("cb35-jones-family", "Jones, History of Brecknockshire", "Jones, History of Brecknockshire",
   "A History of the County of Brecknock, Glanusk edition, vol. II, pp. 73–74", *_JONES2,
   "p. 73: in the chancel of the Priory church at Brecon: ‘Here lyeth the body of Mary, wife of Thomas Jones of "
   "Tredustan, esq., second daughter of Thomas Boulcott of the borough of Brecon, esq., by Anne his wife. Obiit 1723.’ "
   "p. 74: Thomas Bulcott or Boulcott was sheriff of the county of Brecon in 1679; Mrs Hughes of Tregunter, ‘whose "
   "maternal grandfather, Mr. Thomas Jones of Tredustan, married one of the daughters and coheiresses of the last Thomas "
   "Boulcott, now quarters the arms of the family’.",
   "t. 73: yng nghangell eglwys y Priordy yn Aberhonddu: ‘Here lyeth the body of Mary, wife of Thomas Jones of "
   "Tredustan, esq., second daughter of Thomas Boulcott of the borough of Brecon, esq., by Anne his wife. Obiit 1723.’ "
   "t. 74: bu Thomas Bulcott neu Boulcott yn siryf sir Frycheiniog yn 1679; mae Mrs Hughes o Dregwnter, y priododd ei "
   "thaid ar ochr ei mam, Mr Thomas Jones o Dredwstan, un o ferched a chyd-aeresau’r Thomas Boulcott olaf, yn chwarteru "
   "arfau’r teulu.",
   _AO + "historyofcountyo02jone")
_s("cb35-phillips-conquest", "Phillips, The Breconshire Border", "Phillips, The Breconshire Border",
   "The Breconshire Border: Between Wye and Usk, pp. 35–37", *_PHIL,
   "p. 35: Maenarch ‘married the heiress of Cantref Selyff, and thus united the whole of Breconshire, which had been "
   "divided into two parts since the time of Brychan’s death, into one territory’; his son Bleddin ‘had married a sister "
   "of Rhys ap Tewdwr, the reigning prince of South Wales’. pp. 35–36: Bernard Newmarch entered on the conquest of "
   "Breconshire; a general engagement near Caerbannau, or at Battle near Brecon, in which Bleddin was assisted by Rhys, "
   "‘(about 1093)’; Rhys was slain whilst retreating, ‘while Bleddin fell gallantly defending himself in his residence "
   "against the lawless invaders of his country’; p. 36: Bernard gave his knights manors, among them ‘to Sir Humphrey "
   "Sollers, the manor of Tredustan’; he granted the sons of Bleddin several portions of land for their support, and "
   "treated Gwrgan, the eldest son and rightful heir, ‘with a considerable share of respect’; p. 37: quoting Lloyd, "
   "Bernard entered where between the Black Mountains and the Wye a passage lies open to the Llynfi valley and had "
   "probably occupied Talgarth, ‘the Welsh capital of the district’, when Rhys ap Tewdwr died in 1093.",
   "t. 35: priododd Maenyrch aeres Cantref Selyf, a thrwy hynny uno holl Frycheiniog, a fu’n ddwy ran er marw Brychan, "
   "yn un diriogaeth; roedd ei fab Bleddyn wedi priodi chwaer i Rys ap Tewdwr, tywysog teyrnasol y de. tt. 35–36: aeth "
   "Bernard Newmarch ati i oresgyn Brycheiniog; brwydr ger Caerbannau, neu yn y Batel ger Aberhonddu, lle cynorthwyid "
   "Bleddyn gan Rys, ‘(tua 1093)’; lladdwyd Rhys wrth gilio, a chwympodd Bleddyn ‘gallantly defending himself in his "
   "residence against the lawless invaders of his country’; t. 36: rhoddodd Bernard faenorau i’w farchogion, yn eu plith "
   "‘to Sir Humphrey Sollers, the manor of Tredustan’; rhoddodd sawl darn o dir i feibion Bleddyn i’w cynnal, a thrin "
   "Gwrgan, y mab hynaf a’r etifedd cyfiawn, â chryn barch; t. 37: gan ddyfynnu Lloyd, daeth Bernard i mewn lle mae bwlch "
   "rhwng y Mynyddoedd Duon a Gwy i ddyffryn Llynfi, a meddiannu Talgarth, ‘prifddinas Gymreig yr ardal’, pan fu farw "
   "Rhys ap Tewdwr yn 1093.",
   _PHIL_URL)
_s("cb35-phillips-harris", "Phillips, The Breconshire Border", "Phillips, The Breconshire Border",
   "The Breconshire Border: Between Wye and Usk, pp. 112–113", *_PHIL,
   "Howel Harris kept school at Llangorse for two years and then at Llangasty, lodging at Trebinshwn, ‘where his host "
   "was Mr. Lewis Jones, a cousin to Thomas Jones, of Tredustan, whose daughter became the wife of Howel’s brother, "
   "Joseph’; between Easter and Whitsuntide of 1735 came the crisis of his life, after the Rev. Pryce Davies, vicar of "
   "Talgarth, urged his parishioners to prepare for the Easter Communion.",
   "Cadwodd Hywel Harris ysgol yn Llan-gors am ddwy flynedd ac yna yn Llangasty, gan letya yn Nhrebinsiwn, lle’r oedd "
   "Mr Lewis Jones yn ei groesawu, cefnder i Thomas Jones o Dredwstan, y daeth ei ferch yn wraig i Joseph, brawd Hywel; "
   "rhwng y Pasg a’r Sulgwyn 1735 daeth argyfwng ei fywyd, wedi i’r Parch. Pryce Davies, ficer Talgarth, annog ei "
   "blwyfolion i baratoi at Gymun y Pasg.",
   _PHIL_URL)
_s("cb35-lewis-tredustan", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Talgarth (TÀLGARTH)", *_LEWIS,
   "Talgarth parish, partly in the hundred of Pencelly, 9 miles east-north-east of Brecknock; the village occupies an "
   "eminence rising gently from the river Ennig, which falls into the river Llynvi; ‘The Independents and Calvinistic "
   "Methodists have places of worship: one belonging to the former, at Tredustan, possesses a small endowment, arising "
   "from the sum of £170, raised, as is supposed, by subscription, and secured on a bond from the late Lewis Williams, of "
   "Pentwyn, in the parish of Gwenddwr, bearing interest at 4½ per cent., and dated January 1st, 1797’.",
   "Plwyf Talgarth, yn rhannol yng nghantref Pencelli, 9 milltir i’r dwyrain-gogledd-ddwyrain o Aberhonddu; saif y "
   "pentref ar godiad tir o afon Enig, sy’n llifo i afon Llynfi; mae gan yr Annibynwyr a’r Methodistiaid Calfinaidd "
   "addoldai: mae gan un yr Annibynwyr, yn Nhredwstan, waddol bychan o swm o £170, a gasglwyd drwy danysgrifiad, a "
   "sicrhawyd ar fond gan y diweddar Lewis Williams o Bentwyn, plwyf Gwenddwr, ar log o 4½ y cant, dyddiedig 1 Ionawr "
   "1797.",
   _BHO + "pp384-396")

LONG["tredustan-motte"] = _page([
    ("Tredustan Motte is a castle mound of the Middle Ages beside a farm at Tredustan, near Trefeca in the parish of Talgarth. It stands above the west bank of the river Llynfi, in the heart of the old cantref of Talgarth in Brycheiniog.[[cite:cb35-cadw-tredustan,cb35-cadw-trefecca]] Across the river, about 230 yards away, rises a second mound, and Cadw writes that together the two commanded the gorge of the Llynfi.[[cite:cb35-cadw-tredustan,cb35-cadw-trefecca]] They guarded the valley that led to Talgarth, the chief royal seat of the kings of Brycheiniog before the Normans came.[[cite:t3b-lloyd-talgarth]]",
     "Twmpath castell o’r Oesoedd Canol wrth fferm yn Nhredwstan, ger Trefeca ym mhlwyf Talgarth, yw Mwnt Tredwstan. Saif uwchben glan orllewinol afon Llynfi, yng nghanol hen gantref Talgarth ym Mrycheiniog.[[cite:cb35-cadw-tredustan,cb35-cadw-trefecca]] Ar draws yr afon, tua 230 llath i ffwrdd, mae ail dwmpath yn codi, ac ysgrifenna Cadw fod y ddau gyda’i gilydd yn rheoli ceunant Llynfi.[[cite:cb35-cadw-tredustan,cb35-cadw-trefecca]] Gwarchodent y dyffryn a arweiniai i Dalgarth, prif lys brenhinoedd Brycheiniog cyn i’r Normaniaid ddod.[[cite:t3b-lloyd-talgarth]]"),
    ("|| Stands | Beside a farm at Tredustan, west of the Llynfi, in the community of Talgarth[[cite:cb35-cadw-tredustan]]",
     "|| Saif | Wrth fferm yn Nhredwstan, i’r gorllewin o Lynfi, yng nghymuned Talgarth[[cite:cb35-cadw-tredustan]]"),
    ("|| Kind | A motte, about 5 metres high, with a summit 11 metres long[[cite:cb35-cadw-tredustan]]",
     "|| Math | Mwnt, tua 5 metr o uchder, â chopa 11 metr o hyd[[cite:cb35-cadw-tredustan]]"),
    ("|| Partner | Trefecca Castle Mound, across the river[[cite:cb35-cadw-trefecca]]",
     "|| Cymar | Mwnt Castell Trefeca, ar draws yr afon[[cite:cb35-cadw-trefecca]]"),
    ("|| Manor | Tredustan, given by Bernard of Neufmarché to Sir Humphrey Sollers[[cite:cb35-jones-tredustan,cb35-phillips-conquest]]",
     "|| Maenor | Tredwstan, a roddwyd gan Bernard de Neufmarché i Syr Humphrey Sollers[[cite:cb35-jones-tredustan,cb35-phillips-conquest]]"),
    ("|| Protected | A scheduled monument (Cadw BR082)[[cite:cb35-cadw-tredustan]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw BR082)[[cite:cb35-cadw-tredustan]]"),
    ("## A Mound Above the Llynfi",
     "## Twmpath uwchben Llynfi"),
    ("Cadw describes a large, long motte, set north to south, with a long and narrow summit 11 metres in length. Its sides are steep. On the west it stands about 5 metres high, and on the east about 3.5 metres, where the ground around it rises a little.[[cite:cb35-cadw-tredustan]] A ditch once ran round its foot. It has been filled in completely, and the growth of the farm beside the mound has changed its first shape.[[cite:cb35-cadw-tredustan]]",
     "Disgrifia Cadw fwnt mawr, hir, yn gorwedd o’r gogledd i’r de, â chopa hir a chul 11 metr o hyd. Mae ei ochrau’n serth. Ar y gorllewin mae tua 5 metr o uchder, ac ar y dwyrain tua 3.5 metr, lle mae’r tir o’i amgylch yn codi ychydig.[[cite:cb35-cadw-tredustan]] Rhedai ffos gynt o amgylch ei droed. Mae wedi’i llenwi’n llwyr, ac mae twf y fferm wrth ymyl y twmpath wedi newid ei siâp cyntaf.[[cite:cb35-cadw-tredustan]]"),
    ("The bailey probably lay on the east side of the mound, towards the river.[[cite:cb35-cadw-tredustan]] Cadw dates the monument to the medieval period, the years from 1066 to 1540. No written record names the man who raised it.[[cite:cb35-cadw-tredustan]]",
     "Mae’n debyg bod y beili ar ochr ddwyreiniol y twmpath, tua’r afon.[[cite:cb35-cadw-tredustan]] Mae Cadw yn dyddio’r heneb i’r cyfnod canoloesol, y blynyddoedd rhwng 1066 a 1540. Nid oes cofnod ysgrifenedig yn enwi’r gŵr a’i cododd.[[cite:cb35-cadw-tredustan]]"),
    ("## Two Mottes at the Gorge",
     "## Dau Fwnt wrth y Ceunant"),
    ("On the far bank, in a private garden east of the Llynfi, stands Trefecca Castle Mound. It is now a shapeless mound 2.4 metres high. Much of its west side was cut away in the nineteenth century, when the railway cutting was made, and a house and garden now cover the probable site of its bailey.[[cite:cb35-cadw-trefecca]] The grid references that Cadw gives for the two mounds set them only about 230 yards apart.[[cite:cb35-cadw-trefecca]]",
     "Ar y lan bellaf, mewn gardd breifat i’r dwyrain o Lynfi, saif Mwnt Castell Trefeca. Twmpath di-siâp 2.4 metr o uchder ydyw heddiw. Torrwyd llawer o’i ochr orllewinol i ffwrdd yn y bedwaredd ganrif ar bymtheg, pan wnaed ffos y rheilffordd, ac mae tŷ a gardd heddiw dros safle tebygol ei feili.[[cite:cb35-cadw-trefecca]] Yn ôl y cyfeirnodau grid a rydd Cadw i’r ddau dwmpath, dim ond tua 230 llath sydd rhyngddynt.[[cite:cb35-cadw-trefecca]]"),
    ("Two castles so close together, one on each bank, stood guard on either side of the valley. Cadw scheduled both mounds as monuments of national importance, for what they can still teach about the defence of the land in the Middle Ages.[[cite:cb35-cadw-tredustan,cb35-cadw-trefecca]]",
     "Safai dau gastell mor agos at ei gilydd, un ar bob glan, yn gwarchod dwy ochr y dyffryn. Cofrestrodd Cadw y ddau dwmpath yn henebion o bwysigrwydd cenedlaethol, am yr hyn y gallant ei ddysgu eto am amddiffyn y wlad yn yr Oesoedd Canol.[[cite:cb35-cadw-tredustan,cb35-cadw-trefecca]]"),
    ("## Brychan’s Royal Seat",
     "## Llys Brenhinol Brychan"),
    ("The valley these mounds guarded was the oldest royal country of Brycheiniog. J. E. Lloyd drew the kingdom between the Epynt range, the Black Mountains of Talgarth and Bannau Brycheiniog, around the fertile valleys of the Usk and the Llynfi. It took its name from Brychan, and from the earliest time of which Welsh tradition speaks it was an independent realm.[[cite:cf-talg-lloyd-ch8]] Its later kings traced their line to Brychan through his son Rhain Dremrudd, and Brycheiniog kept its independence until the tenth century was well advanced.[[cite:cf-talg-lloyd-ch8]]",
     "Y dyffryn a warchodai’r twmpathau hyn oedd gwlad frenhinol hynaf Brycheiniog. Lluniodd J. E. Lloyd y deyrnas rhwng mynydd Epynt, Mynyddoedd Duon Talgarth a Bannau Brycheiniog, o amgylch dyffrynnoedd ffrwythlon Wysg a Llynfi. Cafodd ei henw gan Frychan, ac o’r cyfnod cynharaf y sonia traddodiad Cymru amdano roedd yn deyrnas annibynnol.[[cite:cf-talg-lloyd-ch8]] Olrheiniai ei brenhinoedd diweddarach eu llinach i Frychan drwy ei fab Rhain Dremrudd, a chadwodd Brycheiniog ei hannibyniaeth hyd ymhell i’r ddegfed ganrif.[[cite:cf-talg-lloyd-ch8]]"),
    ("Before the Norman invasion the chief royal residence of the country was Talgarth, where Brychan himself held kingly state. Commanding the vale of the Llynfi, it guarded the road that an invading English army was most likely to take.[[cite:t3b-lloyd-talgarth]] The old account of Brychan’s family, De Situ Brecheniauc, written early in the thirteenth century from a manuscript at least as old as the eleventh, names among his daughters ‘Guen daughter of Brachan in Talgarth’.[[cite:tlg-wade-desitu]]",
     "Cyn goresgyniad y Normaniaid prif lys brenhinol y wlad oedd Talgarth, lle cadwai Brychan ei hun lys brenhinol. Gan reoli dyffryn Llynfi, gwarchodai’r ffordd a fyddai fwyaf tebygol o gael ei dewis gan lu Seisnig ar gyrch.[[cite:t3b-lloyd-talgarth]] Mae’r hen hanes am deulu Brychan, De Situ Brecheniauc, a ysgrifennwyd ddechrau’r drydedd ganrif ar ddeg o lawysgrif o leiaf mor hen â’r unfed ganrif ar ddeg, yn enwi ymhlith ei ferched ‘Guen daughter of Brachan in Talgarth’, Gwen ferch Brychan yn Nhalgarth.[[cite:tlg-wade-desitu]]"),
    ("The kingdom was divided into three cantrefi. An old note beside one list says that Brycheiniog was shared between the three sons of Einon ap Gruffudd ab Elise, and that ‘Einon had the cantref of Talgarth’.[[cite:t3b-lloyd-talgarth,cf-talg-lloyd-ch8]] Tredustan lay in that cantref, within the parish of Talgarth itself.[[cite:cb35-lewis-tredustan]]",
     "Rhannwyd y deyrnas yn dri chantref. Dywed hen nodyn wrth ymyl un rhestr fod Brycheiniog wedi’i rhannu rhwng tri mab Einon ap Gruffudd ab Elise, a bod ‘Einon wedi cael cantref Talgarth’.[[cite:t3b-lloyd-talgarth,cf-talg-lloyd-ch8]] Yn y cantref hwnnw y gorweddai Tredwstan, o fewn plwyf Talgarth ei hun.[[cite:cb35-lewis-tredustan]]"),
    ("## Bleddyn ap Maenyrch and the Year 1093",
     "## Bleddyn ap Maenyrch a’r Flwyddyn 1093"),
    ("The last Welsh lord of the whole kingdom came from the line of Maenyrch. Maenyrch married the heiress of Cantref Selyf, and so united all of Brycheiniog, which had been divided into two parts since Brychan’s death, into one land. His son Bleddyn married a sister of Rhys ap Tewdwr, king of Deheubarth.[[cite:cb35-phillips-conquest]]",
     "O linach Maenyrch y daeth arglwydd Cymreig olaf yr holl deyrnas. Priododd Maenyrch aeres Cantref Selyf, a thrwy hynny uno holl Frycheiniog, a fu’n ddwy ran er marw Brychan, yn un wlad. Priododd ei fab Bleddyn chwaer i Rys ap Tewdwr, brenin Deheubarth.[[cite:cb35-phillips-conquest]]"),
    ("The Norman attack came through the Llynfi valley. By 1088 Bernard of Neufmarché had begun the conquest of Brycheiniog. He entered where a passage lies open between the Black Mountains and the Wye to the Llynfi valley. In Lloyd’s account he had already reached Talgarth, ‘the Welsh capital of the district’, when the death of Rhys ap Tewdwr in 1093 gave him a fuller victory.[[cite:tlg-lloyd-1088]] Bleddyn stood beside Rhys in the battle near Brecon in 1093. Rhys was slain as his army fell back.[[cite:cb35-phillips-conquest]]",
     "Drwy ddyffryn Llynfi y daeth ymosodiad y Normaniaid. Erbyn 1088 roedd Bernard de Neufmarché wedi dechrau goresgyn Brycheiniog. Daeth i mewn lle mae bwlch yn agored rhwng y Mynyddoedd Duon a Gwy i ddyffryn Llynfi. Yn ôl Lloyd roedd eisoes wedi cyrraedd Talgarth, ‘prifddinas Gymreig yr ardal’, pan roddodd marwolaeth Rhys ap Tewdwr yn 1093 fuddugoliaeth lawnach iddo.[[cite:tlg-lloyd-1088]] Safodd Bleddyn wrth ochr Rhys yn y frwydr ger Aberhonddu yn 1093. Lladdwyd Rhys wrth i’w fyddin gilio.[[cite:cb35-phillips-conquest]]"),
    ("Theophilus Jones, the historian of the county, told how the fighting did not stop until Bleddyn’s own home was attacked on its eastern side. There Bleddyn was slain ‘while gallantly defending his life, his liberty, and his country’. ‘Thus fell Bleddin ap Maenarch,’ Jones wrote, ‘and with him perished the independence of Brecheiniog’.[[cite:cb35-jones-tredustan]] He was buried at Strata Florida. His sons were Gwrgan, from whom the Wogans of Pembrokeshire and several families of Brecknockshire descend, and Caradog.[[cite:cb35-jones-tredustan,bk-brecon-priory-monasteries-tj-strata]]",
     "Adroddodd Theophilus Jones, hanesydd y sir, na pheidiodd yr ymladd nes ymosod ar gartref Bleddyn ei hun ar ei ochr ddwyreiniol. Yno lladdwyd Bleddyn ‘while gallantly defending his life, his liberty, and his country’, wrth amddiffyn yn ddewr ei fywyd, ei ryddid a’i wlad. ‘Felly y cwympodd Bleddyn ap Maenyrch,’ ysgrifennodd Jones, ‘a chydag ef y darfu annibyniaeth Brycheiniog’.[[cite:cb35-jones-tredustan]] Claddwyd ef yn Ystrad Fflur. Ei feibion oedd Gwrgan, y disgyn ohono Wogaiaid sir Benfro a sawl teulu ym Mrycheiniog, a Charadog.[[cite:cb35-jones-tredustan,bk-brecon-priory-monasteries-tj-strata]]"),
    ("## The Manor of Tredustan",
     "## Maenor Tredwstan"),
    ("Bernard shared the conquered land among the knights who had come with him, keeping the chief parts and the lordship of the whole for himself.[[cite:cb35-jones-tredustan]] Talgarth, the ancient capital of Brycheiniog, he kept in his own hands.[[cite:tlg-lloyd-bernard]] In the list of these grants that Jones printed, and that Phillips repeated in 1926, the manor of Tredustan went ‘to Sir Humphrey Sollers’.[[cite:cb35-jones-tredustan,cb35-phillips-conquest]] Bernard also granted land to the sons of Bleddyn for their living, and treated Gwrgan, the eldest son and rightful heir, with a large share of respect.[[cite:cb35-phillips-conquest]]",
     "Rhannodd Bernard y tir a orchfygwyd rhwng y marchogion a ddaeth gydag ef, gan gadw’r prif rannau ac arglwyddiaeth y cyfan iddo’i hun.[[cite:cb35-jones-tredustan]] Cadwodd Dalgarth, hen brifddinas Brycheiniog, yn ei law ei hun.[[cite:tlg-lloyd-bernard]] Yn y rhestr o’r rhoddion hyn a argraffodd Jones, ac a ailadroddodd Phillips yn 1926, aeth maenor Tredwstan ‘to Sir Humphrey Sollers’, i Syr Humphrey Sollers.[[cite:cb35-jones-tredustan,cb35-phillips-conquest]] Rhoddodd Bernard dir hefyd i feibion Bleddyn i’w cynnal, a thrin Gwrgan, y mab hynaf a’r etifedd cyfiawn, â chryn barch.[[cite:cb35-phillips-conquest]]"),
    ("Tredustan was one link in a chain of strongholds along the Llynfi and the hills above it. A little to the north, by the middle of the twelfth century, Walter son of Richard fitz Pons ruled Cantref Selyf from his castle of Bronllys, overhanging the Llynfi.[[cite:cb12-lloyd-bronllys]] To the south-east, on a hilltop above the pass between Mynydd Troed and the Black Mountains, Cadw records a castle built inside the Iron Age hillfort of Castell Dinas sometime between 1070 and 1075.[[cite:cb35-cadw-dinas]]",
     "Un ddolen oedd Tredwstan mewn cadwyn o amddiffynfeydd ar hyd Llynfi a’r bryniau uwch ei ben. Ychydig i’r gogledd, erbyn canol y ddeuddegfed ganrif, rheolai Walter fab Richard fitz Pons Gantref Selyf o’i gastell ym Mronllys, uwchben Llynfi.[[cite:cb12-lloyd-bronllys]] I’r de-ddwyrain, ar ben bryn uwchben y bwlch rhwng Mynydd Troed a’r Mynyddoedd Duon, cofnoda Cadw gastell a godwyd o fewn bryngaer Oes yr Haearn Castell Dinas rywbryd rhwng 1070 a 1075.[[cite:cb35-cadw-dinas]]"),
    ("## The Lordships of Talgarth",
     "## Arglwyddiaethau Talgarth"),
    ("In time the country round Talgarth was split into three lesser lordships of the March, called English Talgarth, Welsh Talgarth and Dinas, and Talgarth itself became a borough and market town.[[cite:cb18-lewis-talgarth]] The Clwyd-Powys Archaeological Trust finds a clear gathering of early longhouses in the old Welsh districts of the lordships of Talgarth and Hay, in the foothills of the Black Mountains, where cattle had been reared since the Middle Ages.[[cite:lh-cpat-midwye]]",
     "Ymhen amser rhannwyd y wlad o amgylch Talgarth yn dair arglwyddiaeth fach yn y Mers, sef Talgarth Saesneg, Talgarth Gymreig a Dinas, a daeth Talgarth ei hun yn fwrdeistref ac yn dref farchnad.[[cite:cb18-lewis-talgarth]] Mae Ymddiriedolaeth Archaeolegol Clwyd-Powys yn gweld crynhoad amlwg o dai hir cynnar yn hen ardaloedd Cymreig arglwyddiaethau Talgarth a’r Gelli, yng ngodre’r Mynyddoedd Duon, lle magwyd gwartheg ers yr Oesoedd Canol.[[cite:lh-cpat-midwye]]"),
    ("Talgarth and Llangors later went with the lordship of Blaenllyfni, reckoned a third of the barony of Brecknock. At the end of 1262 Llywelyn ap Gruffudd, Prince of Wales, pushed into Brecknock and soon had the whole lordship at his feet, his banner triumphant even in Ystrad Yw.[[cite:cb18-lloyd-1262]] He held his ground at Brecon until the war of 1277.[[cite:cb18-lloyd-1262]]",
     "Yn ddiweddarach aeth Talgarth a Llan-gors gydag arglwyddiaeth Blaenllyfni, a gyfrifid yn draean o farwniaeth Brycheiniog. Ar ddiwedd 1262 gwthiodd Llywelyn ap Gruffudd, Tywysog Cymru, i Frycheiniog, a chyn hir roedd yr holl arglwyddiaeth wrth ei draed, a’i faner yn fuddugoliaethus hyd yn oed yn Ystrad Yw.[[cite:cb18-lloyd-1262]] Daliodd ei dir yn Aberhonddu hyd ryfel 1277.[[cite:cb18-lloyd-1262]]"),
    ("## Tredustan in Later Times",
     "## Tredwstan yn y Canrifoedd Diweddarach"),
    ("The name lived on in a gentry house. In the chancel of the Priory church at Brecon a stone recorded Mary, wife of Thomas Jones of Tredustan, a daughter of Thomas Boulcott of Brecon, who died in 1723.[[cite:cb35-jones-family]] A cousin of Thomas Jones, Lewis Jones of Trebinshwn, gave lodging to the young Howell Harris while he kept school at Llangasty, and Thomas Jones’s daughter married Howell’s brother Joseph. In 1735, at Talgarth, came the turning point of Harris’s life.[[cite:cb35-phillips-harris]]",
     "Parhaodd yr enw mewn plasty bonedd. Yng nghangell eglwys y Priordy yn Aberhonddu cofnodai carreg Mary, gwraig Thomas Jones o Dredwstan, merch i Thomas Boulcott o Aberhonddu, a fu farw yn 1723.[[cite:cb35-jones-family]] Rhoddodd cefnder i Thomas Jones, Lewis Jones o Drebinsiwn, lety i’r Hywel Harris ifanc tra cadwai ysgol yn Llangasty, a phriododd merch Thomas Jones â Joseph, brawd Hywel. Yn 1735, yn Nhalgarth, daeth trobwynt bywyd Harris.[[cite:cb35-phillips-harris]]"),
    ("Tredustan also had its own chapel. Samuel Lewis recorded a place of worship of the Independents there, with a small endowment from a sum of £170, secured on a bond from Lewis Williams of Pentwyn in the parish of Gwenddwr, at 4½ per cent, dated 1 January 1797.[[cite:cb35-lewis-tredustan]] Tredustan was then a hamlet of its own. In 1854, with Trefeinon, it was moved from the Pencelli petty sessional division into the division of Talgarth.[[cite:cb35-jones-1854]]",
     "Roedd gan Dredwstan ei chapel ei hun hefyd. Cofnododd Samuel Lewis addoldy’r Annibynwyr yno, â gwaddol bychan o swm o £170, wedi’i sicrhau ar fond gan Lewis Williams o Bentwyn ym mhlwyf Gwenddwr, ar log o 4½ y cant, dyddiedig 1 Ionawr 1797.[[cite:cb35-lewis-tredustan]] Pentrefan ar ei ben ei hun oedd Tredwstan bryd hynny. Yn 1854, gyda Threfeinon, symudwyd ef o adran sesiynau bach Pencelli i adran Talgarth.[[cite:cb35-jones-1854]]"),
    ("## The Mound Today",
     "## Y Twmpath Heddiw"),
    ("The motte at Tredustan is a scheduled monument, protected by law. Cadw judges it well preserved, an important relic of the medieval landscape, with a strong chance that remains of its buildings and the layers laid down in its lifetime still lie within it.[[cite:cb35-cadw-tredustan]] It stands beside the farm that has grown up next to it.[[cite:cb35-cadw-tredustan]]",
     "Heneb gofrestredig yw’r mwnt yn Nhredwstan, wedi’i gwarchod gan y gyfraith. Barna Cadw ei fod mewn cyflwr da, yn grair pwysig o’r dirwedd ganoloesol, gyda siawns gref fod olion ei adeiladau a’r haenau a osodwyd yn ystod ei oes yn gorwedd ynddo o hyd.[[cite:cb35-cadw-tredustan]] Saif wrth y fferm a dyfodd wrth ei ymyl.[[cite:cb35-cadw-tredustan]]"),
    ("So this one mound holds the long story of the Llynfi valley. Brychan held court at Talgarth, Einon ruled its cantref, and Bleddyn ap Maenyrch fell defending the kingdom in 1093. Castle mounds rose on both banks of the river, and the lordships of Talgarth grew up around them, while the Cymry of Welsh Talgarth kept their herds and their ways in the foothills. Tredustan and Trefeca still face each other across the gorge, two green mounds that once closed the road to Brychan’s royal seat.[[cite:t3b-lloyd-talgarth,cb35-jones-tredustan,cb35-cadw-tredustan,lh-cpat-midwye]]",
     "Felly mae’r un twmpath hwn yn dal hanes hir dyffryn Llynfi. Cadwai Brychan lys yn Nhalgarth, rheolai Einon ei gantref, a chwympodd Bleddyn ap Maenyrch wrth amddiffyn y deyrnas yn 1093. Cododd twmpathau castell ar ddwy lan yr afon, a thyfodd arglwyddiaethau Talgarth o’u hamgylch, tra cadwai Cymry Talgarth Gymreig eu gyrroedd a’u ffyrdd yn y godre. Mae Tredwstan a Threfeca yn wynebu ei gilydd ar draws y ceunant o hyd, dau dwmpath gwyrdd a fu unwaith yn cau’r ffordd i lys brenhinol Brychan.[[cite:t3b-lloyd-talgarth,cb35-jones-tredustan,cb35-cadw-tredustan,lh-cpat-midwye]]"),
    ("## More to Read",
     "## Darllen Pellach"),
    ("-> place-cantref-talgarth.html | Cantref Talgarth",
     "-> place-cantref-talgarth.html | Cantref Talgarth"),
    ("-> place-talgarth.html | Talgarth, the Royal Seat of Brychan",
     "-> place-talgarth.html | Talgarth, Llys Brenhinol Brychan"),
    ("-> person-brychan.html | Brychan, King of Brycheiniog",
     "-> person-brychan.html | Brychan, Brenin Brycheiniog"),
    ("-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
     "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin Deheubarth"),
    ("-> place-bronllys-castle.html | Bronllys Castle",
     "-> place-bronllys-castle.html | Castell Bronllys"),
    ("-> place-castell-dinas-talgarth.html | Castell Dinas",
     "-> place-castell-dinas-talgarth.html | Castell Dinas"),
    ("-> place-blaenllyfni-castle.html | Blaenllyfni Castle",
     "-> place-blaenllyfni-castle.html | Castell Blaenllyfni"),
    ("-> place-trefeca.html | Trefeca",
     "-> place-trefeca.html | Trefeca"),
    ("-> person-howell-harris.html | Howell Harris",
     "-> person-howell-harris.html | Hywel Harris"),
])


PLACES = [
    ("ystrad-meurig-castle", "Ystrad Meurig Castle", "Castell Ystrad Meurig", "medieval", 52.29047, -3.90370,
         "about 1110", "castle", "",
         "The castle on a spur by Ystrad Meurig in northern Ceredigion, raised for Gilbert of Clare about 1110 and rebuilt in 1151 by the sons of Gruffudd ap Rhys.",
         "Y castell ar drwyn o dir ger Ystrad Meurig yng ngogledd Ceredigion, a godwyd i Gilbert o Clare tua 1110 ac a ailgodwyd yn 1151 gan feibion Gruffudd ap Rhys."),
    ("trefilan-castle", "Trefilan Castle", "Castell Trefilan", "medieval", 52.19306, -4.12425, "1233", "castle", "",
         "The castle mound by Trefilan church in the Vale of Aeron, begun by Maelgwn ap Rhys and finished by his son Maelgwn Fychan in 1233.",
         "Y twmpath castell wrth eglwys Trefilan yn Nyffryn Aeron, a ddechreuwyd gan Faelgwn ap Rhys ac a orffennwyd gan ei fab Maelgwn Fychan yn 1233."),
    ("tredustan-motte", "Tredustan Motte", "Mwnt Tredwstan", "medieval", 51.98363, -3.25365, "1066–1540",
         "castle", "",
         "The medieval castle mound at Tredustan near Trefeca, which with its partner across the river commanded the gorge of the Llynfi below Talgarth.",
         "Y twmpath castell canoloesol yn Nhredwstan ger Trefeca, a reolai, gyda’i gymar ar draws yr afon, geunant Llynfi islaw Talgarth.")

# PHOTO still to find: Wikimedia Commons answered 429 / "search too busy" all through 28 December 2026, so no file
# could be searched or credited. Lead: add {"tredustan-motte": (Commons file name, EN caption, CY caption, "Author, licence")}.,
]

PHOTOS = {
    "tredustan-motte": ("Trefeca 1 (Cartrefi Cymru OME).jpg", "Trefeca, near Tredustan in the parish of Talgarth, from Owen M. Edwards’s Cartrefi Cymru, 1896",
                        "Trefeca, ger Tredwstan ym mhlwyf Talgarth, o Cartrefi Cymru Owen M. Edwards, 1896", "Owen Morgan Edwards, public domain"),
    "ystrad-meurig-castle": ("Church of St John, Ystrad Meurig - geograph.org.uk - 2730421.jpg",
                                 "St John’s church, Ystrad Meurig, in the village beside the Castle Hill",
                                 "Eglwys Sant Ioan, Ystrad Meurig, yn y pentref wrth ymyl Bryn y Castell",
                                 "Phil Champion, CC BY-SA 2.0"),
    "trefilan-castle": ("Trefilan Parish Church - geograph.org.uk - 891870.jpg",
                             "Trefilan church, rebuilt in 1806, which stands beside the castle mound of Maelgwn ap Rhys",
                             "Eglwys Trefilan, a ailgodwyd yn 1806, sy’n sefyll wrth ymyl twmpath castell Maelgwn ap Rhys",
                             "Dylan Moore, CC BY-SA 2.0"),
}
