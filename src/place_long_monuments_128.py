"""The fuller place pages, monuments of Wales, batch 52, part 128 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for two scheduled holy wells of Anglesey: Ffynnon Gwenfaen at Rhoscolyn
on Holy Island (AN055) and Ffynnon Allgo at Llanallgo, in Cadw's community of Moelfre (AN068).
Page id "ffynnon-gwenfaen-and-ffynnon-allgo", pinned at AN055.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /mnt/project-files/monuments/night52.md because Cadw and Coflein are blocked from the
cloud; no Coflein record could be opened, so no Coflein cite is given) and printed accounts read on the Internet
Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, 'Rhoscolyn' and 'Llanallgo';
Angharad Llwyd, A History of the Island of Mona (Ruthin, 1833), pp. 214-215 ('Llanallgo'); Henry Rowlands, Mona
Antiqua Restaurata, 2nd edition (London, 1766), p. 155; The Lives of the British Saints, vol. I pp. 145-147 (Gallgo,
the site's key sp-eugrad-gallgo) and vol. III pp. 184-185 (Gwenfaen, the site's key sp-gwenfaen-lbs). Facts on
Gwenfaen's family use the saint page's keys (sp-gwenfaen-lbs, sp-gwenfaen-peulan, sp-gwenfaen-myv, sp-gwenfaen-enw);
facts on Cybi and Seiriol use the site's keys g63-lbs-cybi, g62-lbs-cybi-clorach and g62-lbs-seiriol; the Royal Charter
uses the keys of woven_sd12c.py (g32-coflein-charter, g41-coflein-llanallgo-memorial, g25-telegraph-charter).
Care taken: the two wells are not tied to each other, or to any person, beyond what a source says; Rowlands's derivation
of the name Rhoscolyn from a Roman column is told as his and Lewis's; Rowlands's 'Palken of the Isle of Man' for
Gwenfaen's father is left out, as the site gives Paul Hen of Manaw on the Firth of Forth; Lewis's 'supposed' date of
about 630 for Rhoscolyn church and his 'about the commencement of the seventh century' for Llanallgo, and Llwyd's
'about the year 605', are left as theirs; the Lives of the British Saints' line that nothing is known of Gwenfaen's
history, and its guesses that Gallgo was forced to leave Anglesey, are left out; Llwyd's 'in popish times' is left out.
Distances from lat/lon (Cadw: AN055 53.24733,-4.61005; AN068 53.33852,-4.25595; site pins: Caer Gybi 53.311,-4.633;
Trefignath 53.293,-4.614; Lligwy burial chamber 53.350,-4.253; Din Lligwy 53.350,-4.259; Penmon 53.305,-4.056): Caer
Gybi to Ffynnon Gwenfaen 4.5 SSE; Trefignath to Ffynnon Gwenfaen 3.2 S; Ffynnon Gwenfaen to Ffynnon Allgo 15.9 ENE;
Ffynnon Allgo to the Lligwy burial chamber 0.8 N and to Din Lligwy 0.8 N; Penmon to Ffynnon Allgo 8.6 WNW; Caer Gybi to
Ffynnon Allgo 15.7 E.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
(feet only where an old writer gave them); the site speaks as "I" and never says how "I" feels; no opening times or
prices. New sources have the prefix m128-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LLWYD = ("Angharad Llwyd (scan on the Internet Archive)", "Angharad Llwyd (sgan ar yr Internet Archive)")
_ROW = ("Henry Rowlands (scan on the Internet Archive)", "Henry Rowlands (sgan ar yr Internet Archive)")

_CW = "m128-cadw-an055"
_CA = "m128-cadw-an068"
_LR = "m128-lewis-rhoscolyn"
_LA = "m128-lewis-llanallgo"
_LL = "m128-llwyd-llanallgo"
_RW = "m128-rowlands-gwenfaen"
_GL = "sp-gwenfaen-lbs"
_GP = "sp-gwenfaen-peulan"
_GM = "sp-gwenfaen-myv"
_GE = "sp-gwenfaen-enw"
_GG = "sp-eugrad-gallgo"
_CYB = "g63-lbs-cybi"
_CLO = "g62-lbs-cybi-clorach"
_SEI = "g62-lbs-seiriol"
_RC1 = "g32-coflein-charter"
_RC2 = "g41-coflein-llanallgo-memorial"
_RC3 = "g25-telegraph-charter"
_AB = "hwl-abithel"
_ALL = ",".join([_CW, _CA])


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CW] = src(
    "Cadw: AN055", "Cadw: AN055", "Ffynnon Gwenfaen, Rhoscolyn, scheduled monument AN055", *_CADW,
    "Cadw’s description: a medieval or post-medieval holy well, Ffynnon Gwenfaen, on the cliff between the farm boundary wall and the sea. A paved forecourt with stone slab seats across the corners, reached by three narrow steps down; the well is a rectangular tank opposite the steps. A second tank lies outside the wall across the back of the well, with steps down to it on either side; the water then flows away as a small stream.",
    "Disgrifiad Cadw: ffynnon sanctaidd o’r oesoedd canol neu’r cyfnod ôl-ganoloesol, Ffynnon Gwenfaen, ar y clogwyn rhwng wal derfyn y fferm a’r môr. Blaengwrt wedi’i balmantu â seddau o slabiau cerrig ar draws y corneli, a thri gris cul yn arwain i lawr iddo; tanc petryal gyferbyn â’r grisiau yw’r ffynnon. Mae ail danc y tu allan i’r wal ar draws cefn y ffynnon, â grisiau i lawr ato bob ochr; yna mae’r dŵr yn llifo ymaith yn nant fach.",
    url=_AM + "129606-ffynnon-gwenfaen-rhoscolyn")
CITES[_CA] = src(
    "Cadw: AN068", "Cadw: AN068", "Ffynnon Allgo, Moelfre, scheduled monument AN068", *_CADW,
    "Cadw’s description: the remains of a holy well, probably medieval or post-medieval: a rectangular sunken tank with paving beside it and walling around; a projecting middle level on the long sides may have been seating. The outflow from the north-west corner joins a stream a short distance away.",
    "Disgrifiad Cadw: olion ffynnon sanctaidd, o’r oesoedd canol neu’r cyfnod ôl-ganoloesol yn ôl pob tebyg: tanc petryal suddedig â phalmant wrth ei ochr a walio o’i gwmpas; gall fod lefel ganol yn ymwthio ar yr ochrau hir wedi bod yn seddau. Mae’r dŵr sy’n llifo o’r gornel ogledd-orllewinol yn ymuno â nant ychydig bellter i ffwrdd.",
    url=_AM + "129601-ffynnon-allgo-moelfre")
CITES[_LR] = src(
    "Lewis, Topographical Dictionary of Wales, 1834, ‘Rhoscolyn’", "Lewis, Topographical Dictionary of Wales, 1834, ‘Rhoscolyn’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Rhoscolyn’, a parish in the hundred of Menai, Anglesey", *_LEWIS,
    "Rhoscolyn, a parish in the hundred of Menai, county of Anglesey, 5 miles (S.S.E.) from Holyhead, with 495 inhabitants. The author of the Mona Antiqua Restaurata derives the name from one of the columns the Romans raised to mark their victories, and states that Gwenvaen, daughter of Pawl hen, had a religious house or cloister here, from which came the parish church, called Llan-wenvaen, ‘the church of Gwenvaen’, a name that for some time superseded the original name of Rhoscolyn, ‘the Moor of the Column’. ‘The site of the ancient cloister is still distinguishable by the number of human bones found whenever the ground is turned up by the spade or the plough.’ The parish forms the southern half of Holy Island, joined to Holyhead by a narrow isthmus along which runs the old London road. ‘Near Bodior, an ancient mansion in this parish, is found in great abundance the beautiful variegated marble called verd antique, of which the specimens obtained here, in the diversity and brilliancy of the colours, surpass those of Italy’; in the same quarries are veins of asbestos of soft silky texture. ‘The church, dedicated to St. Gwenvaen, is a small edifice, supposed originally to have been erected about the year 630’.",
    "Rhoscolyn, plwyf yng nghwmwd Menai, Sir Fôn, 5 milltir i’r de-dde-ddwyrain o Gaergybi, â 495 o drigolion. Mae awdur Mona Antiqua Restaurata yn tarddu’r enw o un o’r colofnau a gododd y Rhufeiniaid i nodi eu buddugoliaethau, ac yn dweud bod gan Wenfaen, merch Pawl Hen, dŷ crefydd neu glas yma, ac mai ohono y daeth eglwys y plwyf, a elwid Llanwenfaen, eglwys Gwenfaen, enw a ddisodlodd am beth amser yr enw gwreiddiol Rhoscolyn, rhos y golofn. Gellir adnabod safle’r hen glas o hyd wrth yr esgyrn dynol lawer a geir bob tro y troir y tir â rhaw neu aradr. Mae’r plwyf yn hanner deheuol Ynys Gybi, wedi’i gysylltu â Chaergybi gan wddf cul o dir y rhed yr hen ffordd o Lundain ar ei hyd. Ger Bodior, hen blasty yn y plwyf, ceir digonedd o’r marmor amryliw hardd a elwir verd antique, y mae’r darnau a gafwyd yma, o ran amrywiaeth a disgleirdeb eu lliwiau, yn rhagori ar rai’r Eidal; yn yr un chwareli ceir gwythiennau o asbestos meddal fel sidan. Mae’r eglwys, a gysegrwyd i Santes Gwenfaen, yn adeilad bychan, y tybir iddo gael ei godi’n wreiddiol tua’r flwyddyn 630.",
    url=_IA + "topographicaldic12lewi")
CITES[_LA] = src(
    "Lewis, Topographical Dictionary of Wales, 1834, ‘Llanallgo’", "Lewis, Topographical Dictionary of Wales, 1834, ‘Llanallgo’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanallgo (Llan-Allgov)’, a parish in the hundred of Twrcelyn, Anglesey", *_LEWIS,
    "Llanallgo, a parish in the hundred of Twrcelyn, Anglesey, 7 miles (E. by N.) from Llanerchymedd, with 417 inhabitants; it ‘derives its name from the dedication of its church to St. Alltgo, son of Caw o Vrydain, by whom it was originally founded, about the commencement of the seventh century’; on the coast of the Irish Sea; the great range of limestone that runs along the northern shore of Anglesey ‘terminates at Moelvre, in this parish’, where are extensive quarries of clouded or variegated marble, ‘in considerable estimation for the variety and brilliancy of its colours, and the high polish of which it is susceptible’, shipped to various parts of Great Britain; other quarries of black and grey marble ‘afforded materials for the construction of the pier and the erection of the lighthouse at Holyhead’; the living annexed to the rectory of Llaneugrad; ‘The church, dedicated to St. Gallgov, is a small but handsome cruciform structure’, with fragments of ancient stained glass in the east window of the chancel, thoroughly repaired in 1831; ‘Near it is Fynnon Gallgov, or “St. Gallgov’s Well:” its waters, which are strongly impregnated with sulphate of lime, were formerly held in high veneration for the miraculous cures ascribed to them, and are still regarded as highly beneficial in some chronic diseases.’ Adjoining the west front of the church is Capel Fynnon, ‘the chapel of the Well’, a small neat building formerly set apart for the votaries of the patron of the spring. In the adjoining parish of Llaneugrad are the ruins of an ancient chapel, formerly belonging to the church of this parish, still called Capel Lligwy, from the farm on which it stands.",
    "Llanallgo, plwyf yng nghwmwd Twrcelyn, Môn, 7 milltir i’r dwyrain wrth ogledd o Lannerch-y-medd, â 417 o drigolion; mae’n cael ei enw o gysegru ei eglwys i Sant Allgo, mab Caw o Brydain, a’i sefydlodd yn wreiddiol tua dechrau’r seithfed ganrif; ar lan Môr Iwerddon; mae’r rhes fawr o galchfaen sy’n rhedeg ar hyd glan ogleddol Môn yn darfod ym Moelfre, yn y plwyf hwn, lle mae chwareli helaeth o farmor cymylog neu amryliw, a fawr gyfrifid am amrywiaeth a disgleirdeb ei liwiau a’r sglein uchel a gymer, ac a gludid i sawl rhan o Brydain; rhoddodd chwareli eraill o farmor du a llwyd ddefnyddiau i godi’r pier a’r goleudy yng Nghaergybi; y fywoliaeth ynghlwm wrth reithoriaeth Llaneugrad; mae’r eglwys, a gysegrwyd i Sant Gallgo, yn adeilad bychan ond hardd ar ffurf croes, â darnau o hen wydr lliw yn ffenestr ddwyreiniol y gangell, a atgyweiriwyd yn drwyadl yn 1831; gerllaw mae Ffynnon Gallgo; bu parch mawr gynt i’w dyfroedd, sy’n llawn sylffad calch, am y gwyrthiau iacháu a briodolid iddynt, ac fe’u cyfrifir o hyd yn llesol iawn mewn rhai afiechydon hir. Wrth dalcen gorllewinol yr eglwys mae Capel Ffynnon, capel y ffynnon, adeilad bychan destlus a neilltuwyd gynt i ddefosiwn y rhai a ddeuai at nawddsant y ffynnon. Ym mhlwyf cyfagos Llaneugrad mae adfeilion hen gapel a berthynai gynt i eglwys y plwyf hwn, a elwir o hyd yn Gapel Lligwy, ar ôl y fferm y saif arni.",
    url=_IA + "topographicaldic12lewi")
CITES[_LL] = src(
    "Llwyd, History of the Island of Mona, 1833, pp. 214–15", "Llwyd, History of the Island of Mona, 1833, tt. 214–15",
    "Angharad Llwyd, A History of the Island of Mona, or Anglesey (Ruthin, 1833), pp. 214–215, ‘Llanallgo’", *_LLWYD,
    "Llanallgo, or Llanallgov, joins Llaneugrad, on the Irish coast, seven miles from Llannerchymedd, with 392 people in 1821 and 417 in 1831; ‘The church, dedicated to Gallgov, the son of Caw of Prydain, is said to have been built about the year 605. The festival called wakes, is kept in honour of this saint, on the first Sunday in May.’ The church is a small but handsome structure, with fragments of ancient stained glass in the east window of the chancel, thoroughly repaired in 1831. ‘Near it is “Ffynon Gallgov,” St. Gallgov’s well. Its waters, which are strongly impregnated with sulphate of lime, were formerly held in high veneration for the miraculous cures ascribed to them, and are still regarded as highly beneficial in some chronic diseases. Adjoining the west front of the church is “Capel Ffynon,” i. e. the Chapel of the Well, a small neat edifice, formerly appropriated to the use of the votaries of the patron saint’. There is a cromlech in the neighbourhood.",
    "Mae Llanallgo, neu Lanallgof, yn ffinio â Llaneugrad, ar arfordir Môr Iwerddon, saith milltir o Lannerch-y-medd, â 392 o bobl yn 1821 a 417 yn 1831; dywedir i’r eglwys, a gysegrwyd i Allgo, mab Caw o Brydain, gael ei chodi tua’r flwyddyn 605, a chedwir yr ŵyl a elwir y wylmabsant er anrhydedd i’r sant ar y Sul cyntaf ym Mai. Mae’r eglwys yn adeilad bychan ond hardd, â darnau o hen wydr lliw yn ffenestr ddwyreiniol y gangell, a atgyweiriwyd yn drwyadl yn 1831. Gerllaw mae Ffynnon Gallgo; bu parch mawr gynt i’w dyfroedd, sy’n llawn sylffad calch, am y gwyrthiau iacháu a briodolid iddynt, ac fe’u cyfrifir o hyd yn llesol iawn mewn rhai afiechydon hir. Wrth dalcen gorllewinol yr eglwys mae Capel Ffynnon, capel y ffynnon, adeilad bychan destlus a neilltuwyd gynt i ddefosiwn y rhai a ddeuai at y nawddsant. Mae cromlech yn y gymdogaeth.",
    url=_IA + "b22010580")
CITES[_RW] = src(
    "Rowlands, Mona Antiqua Restaurata, 1766, p. 155", "Rowlands, Mona Antiqua Restaurata, 1766, t. 155",
    "Henry Rowlands, Mona Antiqua Restaurata: An Archaeological Discourse on the Antiquities, Natural and Historical, of the Isle of Anglesey, 2nd edition (London, 1766), p. 155", *_ROW,
    "Among the saints of Anglesey and their churches: Gwenfaen, daughter of the father of Peulan, ‘had her cloister at Rhoscolyn, which after became a parish church called Llan Gwenfaen, as her brother’s cloister was called Llan Beulan.’",
    "Ymhlith saint Môn a’u heglwysi: roedd gan Wenfaen, merch tad Peulan, ei chlas yn Rhoscolyn, a ddaeth wedyn yn eglwys blwyf a elwid Llanwenfaen, fel y gelwid clas ei brawd yn Llanbeulan.",
    url=_IA + "monaantiquarest00rowlgoog")


# ---------- the page ----------
LONG["ffynnon-gwenfaen-and-ffynnon-allgo"] = _page([
    ("Two holy wells at opposite ends of Anglesey are scheduled as ancient monuments, and this page tells them together. Ffynnon Gwenfaen, the well of Saint Gwenfaen, lies on the cliff at Rhoscolyn on Holy Island, between a farm boundary wall and the sea: a paved forecourt with seats of stone slabs across its corners, three narrow steps down to it, and a rectangular tank opposite the steps, with a second tank behind. Ffynnon Allgo, the well of Saint Gallgo, lies 15.9 miles to the east-north-east, near the church of Llanallgo by Moelfre: a rectangular sunken tank with paving beside it and walling round it. Cadw dates both as medieval or post-medieval.[[cite:" + _ALL + "]]",
     "Mae dwy ffynnon sanctaidd ym mhennau pellaf Môn wedi’u cofrestru’n henebion, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Mae Ffynnon Gwenfaen, ffynnon Santes Gwenfaen, ar y clogwyn yn Rhoscolyn ar Ynys Gybi, rhwng wal derfyn fferm a’r môr: blaengwrt wedi’i balmantu â seddau o slabiau cerrig ar draws ei gorneli, tri gris cul i lawr iddo, a thanc petryal gyferbyn â’r grisiau, ac ail danc y tu ôl. Mae Ffynnon Allgo, ffynnon Sant Gallgo, 15.9 milltir i’r dwyrain-gogledd-ddwyrain, ger eglwys Llanallgo wrth Foelfre: tanc petryal suddedig â phalmant wrth ei ochr a mur o’i gwmpas. Mae Cadw yn dyddio’r ddwy i’r oesoedd canol neu’r cyfnod ôl-ganoloesol.[[cite:" + _ALL + "]]"),
    ("I tell them from Cadw’s records and from the writers who described Anglesey and its saints: Henry Rowlands, whose Mona Antiqua Restaurata first appeared in 1723 and again in 1766; Angharad Llwyd’s History of the Island of Mona of 1833; Samuel Lewis’s Topographical Dictionary of Wales of 1834; and the Lives of the British Saints of Baring-Gould and Fisher.[[cite:" + _RW + "," + _LL + "," + _LR + "," + _LA + "," + _GL + "," + _GG + "]]",
     "Rwy’n eu hadrodd o gofnodion Cadw ac o eiriau’r awduron a ddisgrifiodd Fôn a’i saint: Henry Rowlands, yr ymddangosodd ei Mona Antiqua Restaurata gyntaf yn 1723 ac eto yn 1766; History of the Island of Mona Angharad Llwyd yn 1833; Topographical Dictionary of Wales Samuel Lewis yn 1834; a Lives of the British Saints Baring-Gould a Fisher.[[cite:" + _RW + "," + _LL + "," + _LR + "," + _LA + "," + _GL + "," + _GG + "]]"),
    ("|| Kind | Two holy wells: a paved well forecourt with slab seats and two tanks, and a sunken tank with paving and walling[[cite:" + _ALL + "]]",
     "|| Math | Dwy ffynnon sanctaidd: blaengwrt wedi’i balmantu â seddau o slabiau a dau danc, a thanc suddedig â phalmant a waliau.[[cite:" + _ALL + "]]"),
    ("|| Monuments | Ffynnon Gwenfaen, Rhoscolyn (AN055); Ffynnon Allgo, Moelfre (AN068)[[cite:" + _ALL + "]]",
     "|| Henebion | Ffynnon Gwenfaen, Rhoscolyn (AN055); Ffynnon Allgo, Moelfre (AN068)[[cite:" + _ALL + "]]"),
    ("|| Where | Ffynnon Gwenfaen: on the cliff at Rhoscolyn, Holy Island, 4.5 miles south-south-east of Caer Gybi; Ffynnon Allgo: near Llanallgo church, in Cadw’s community of Moelfre, 0.8 miles south of the Lligwy burial chamber; the wells are 15.9 miles apart. Ffynnon Allgo is within Glanrafon Uchaf Caravan Park. Check access with the park before travelling.[[cite:" + _ALL + "," + _LA + "]]",
     "|| Ble | Ffynnon Gwenfaen: ar y clogwyn yn Rhoscolyn, Ynys Gybi, 4.5 milltir i’r de-dde-ddwyrain o Gaer Gybi; Ffynnon Allgo: ger eglwys Llanallgo, yng nghymuned Moelfre yn ôl Cadw, 0.8 milltir i’r de o Siambr Gladdu Llugwy; mae’r ffynhonnau 15.9 milltir oddi wrth ei gilydd. Mae Ffynnon Allgo ym Mharc Carafanau Glanrafon Uchaf. Holwch y parc am fynediad cyn teithio.[[cite:" + _ALL + "," + _LA + "]]"),
    ("|| Date | Cadw: Ffynnon Gwenfaen medieval or post-medieval; Ffynnon Allgo probably medieval or post-medieval[[cite:" + _ALL + "]]",
     "|| Dyddiad | Cadw: Ffynnon Gwenfaen o’r oesoedd canol neu’r cyfnod ôl-ganoloesol; Ffynnon Allgo o’r oesoedd canol neu’r cyfnod ôl-ganoloesol yn ôl pob tebyg[[cite:" + _ALL + "]]"),
    ("|| Evidence | Archaeology: Cadw’s records; recorded: Llwyd 1833, Lewis 1834[[cite:" + _ALL + "," + _LL + "," + _LA + "]]",
     "|| Tystiolaeth | Archaeoleg: cofnodion Cadw; wedi’i gofnodi: Llwyd 1833, Lewis 1834[[cite:" + _ALL + "," + _LL + "," + _LA + "]]"),

    ("## Where Are the Two Wells?",
     "## Ble Mae’r Ddwy Ffynnon?"),
    ("Ffynnon Gwenfaen lies on Holy Island, Ynys Gybi, off the west coast of Anglesey. Samuel Lewis described the parish of Rhoscolyn in 1834 as the southern half of Holy Island, joined to the parish of Holyhead, the other half, by a narrow isthmus along which ran the old London road. He put the parish 5 miles south-south-east of Holyhead; measured from the coordinates of Cadw’s record, the well is 4.5 miles south-south-east of the Roman fort of Caer Gybi, and 3.2 miles south of the chambered tomb of Trefignath.[[cite:" + _LR + "," + _CW + "]]",
     "Mae Ffynnon Gwenfaen ar Ynys Gybi, oddi ar arfordir gorllewinol Môn. Disgrifiodd Samuel Lewis blwyf Rhoscolyn yn 1834 fel hanner deheuol Ynys Gybi, wedi’i gysylltu â phlwyf Caergybi, yr hanner arall, gan wddf cul o dir y rhedai’r hen ffordd o Lundain ar ei hyd. Rhoddodd y plwyf 5 milltir i’r de-dde-ddwyrain o Gaergybi; o’i mesur o gyfesurynnau cofnod Cadw, mae’r ffynnon 4.5 milltir i’r de-dde-ddwyrain o gaer Rufeinig Caer Gybi, a 3.2 milltir i’r de o feddrod siambr Trefignath.[[cite:" + _LR + "," + _CW + "]]"),
    ("-> town-holyhead.html | Holyhead",
     "-> town-holyhead.html | Caergybi"),
    ("-> place-trefignath-chambered-tomb.html | Trefignath Chambered Tomb",
     "-> place-trefignath-chambered-tomb.html | Beddrod Siambr Trefignath"),
    ("Ffynnon Allgo lies on the other side of the island, in the north-east, 15.9 miles east-north-east of Ffynnon Gwenfaen and 15.7 miles east of Caer Gybi. Lewis placed the parish of Llanallgo in the hundred of Twrcelyn, 7 miles east by north of Llanerchymedd, on the coast of the Irish Sea, and wrote that the great band of limestone along the northern shore of Anglesey ‘terminates at Moelvre, in this parish’. Cadw names the community as Moelfre. Lewis and Angharad Llwyd both place the well near the church.[[cite:" + _LA + "," + _LL + "," + _CA + "]]",
     "Mae Ffynnon Allgo ar ochr arall yr ynys, yn y gogledd-ddwyrain, 15.9 milltir i’r dwyrain-gogledd-ddwyrain o Ffynnon Gwenfaen a 15.7 milltir i’r dwyrain o Gaer Gybi. Gosododd Lewis blwyf Llanallgo yng nghwmwd Twrcelyn, 7 milltir i’r dwyrain wrth ogledd o Lannerch-y-medd, ar lan Môr Iwerddon, ac ysgrifennodd fod y rhes fawr o galchfaen ar hyd glan ogleddol Môn yn darfod ym Moelfre, yn y plwyf hwn. Mae Cadw yn enwi’r gymuned yn Foelfre. Mae Lewis ac Angharad Llwyd ill dau yn gosod y ffynnon ger yr eglwys.[[cite:" + _LA + "," + _LL + "," + _CA + "]]"),
    ("-> town-moelfre.html | Moelfre",
     "-> town-moelfre.html | Moelfre"),

    ("## Rhoscolyn and Llanwenfaen",
     "## Rhoscolyn a Llanwenfaen"),
    ("The parish of Gwenfaen’s well has carried two names. Henry Rowlands wrote in his Mona Antiqua Restaurata that Gwenfaen ‘had her cloister at Rhoscolyn, which after became a parish church called Llan Gwenfaen, as her brother’s cloister was called Llan Beulan.’ Lewis followed him: the church took the name Llanwenfaen, ‘the church of Gwenvaen’, from its founder, and that name for some time replaced the old one of Rhoscolyn, which Rowlands derived from one of the columns the Romans raised to mark their conquests, ‘the Moor of the Column’.[[cite:" + _RW + "," + _LR + "]]",
     "Bu dau enw ar blwyf ffynnon Gwenfaen. Ysgrifennodd Henry Rowlands yn ei Mona Antiqua Restaurata fod gan Wenfaen ei chlas yn Rhoscolyn, a ddaeth wedyn yn eglwys blwyf a elwid Llanwenfaen, fel y gelwid clas ei brawd yn Llanbeulan. Dilynodd Lewis ef: cymerodd yr eglwys yr enw Llanwenfaen, eglwys Gwenfaen, oddi wrth ei sylfaenydd, a disodlodd yr enw hwnnw am beth amser yr hen enw Rhoscolyn, a darddai Rowlands o un o’r colofnau a gododd y Rhufeiniaid i nodi eu concwestau, rhos y golofn.[[cite:" + _RW + "," + _LR + "]]"),
    ("!! mon-rhoscolyn-head-cliffs", "!! mon-rhoscolyn-head-cliffs"),
    ("Lewis added that ‘The site of the ancient cloister is still distinguishable by the number of human bones found whenever the ground is turned up by the spade or the plough.’ The church, dedicated to St Gwenfaen, was in his words ‘a small edifice, supposed originally to have been erected about the year 630’. The Lives of the British Saints record that the site of her original church was still pointed out, and that her church at Rhoscolyn is the only one dedicated to her.[[cite:" + _LR + "," + _GL + "]]",
     "Ychwanegodd Lewis y gellir adnabod safle’r hen glas o hyd wrth yr esgyrn dynol lawer a geir bob tro y troir y tir â rhaw neu aradr. Roedd yr eglwys, a gysegrwyd i Santes Gwenfaen, yn ei eiriau ef yn adeilad bychan, y tybir iddo gael ei godi’n wreiddiol tua’r flwyddyn 630. Mae Lives of the British Saints yn cofnodi bod safle ei heglwys wreiddiol yn cael ei dangos o hyd, ac mai ei heglwys yn Rhoscolyn yw’r unig un a gysegrwyd iddi.[[cite:" + _LR + "," + _GL + "]]"),
    ("The old Welsh catalogue of the saints, printed in the Myvyrian Archaiology, ties the saint, her chapel and her well together in one line: ‘Gwenvaen Santes, chwaer Peulan. — Cappel Gwenfaen, yn Rhoscolun, a ffynnon Wenvaen’, Saint Gwenfaen, sister of Peulan; Gwenfaen’s chapel, in Rhoscolyn, and Gwenfaen’s well.[[cite:" + _GM + "]]",
     "Mae’r hen gatalog Cymraeg o’r saint, a argraffwyd yn y Myvyrian Archaiology, yn clymu’r santes, ei chapel a’i ffynnon ynghyd mewn un llinell: ‘Gwenvaen Santes, chwaer Peulan. — Cappel Gwenfaen, yn Rhoscolun, a ffynnon Wenvaen’.[[cite:" + _GM + "]]"),
    ("Lewis found the parish rich in stone of its own. ‘Near Bodior, an ancient mansion in this parish’, he wrote, ‘is found in great abundance the beautiful variegated marble called verd antique, of which the specimens obtained here, in the diversity and brilliancy of the colours, surpass those of Italy’, and in the same quarries ran veins of asbestos of a soft, silky texture. In 1834 the parish had 495 people.[[cite:" + _LR + "]]",
     "Cafodd Lewis y plwyf yn gyfoethog o’i garreg ei hun. Ger Bodior, hen blasty yn y plwyf, ysgrifennodd, ceir digonedd o’r marmor amryliw hardd a elwir verd antique, y mae’r darnau a gafwyd yma, o ran amrywiaeth a disgleirdeb eu lliwiau, yn rhagori ar rai’r Eidal, ac yn yr un chwareli rhedai gwythiennau o asbestos meddal fel sidan. Yn 1834 roedd 495 o bobl yn y plwyf.[[cite:" + _LR + "]]"),

    ("## Saint Gwenfaen",
     "## Santes Gwenfaen"),
    ("Gwenfaen was the daughter of Paul Hen, Paul the Old, called in the oldest copy of the family’s pedigree ‘Pevl Hen o Vanaw’, of Manaw, the land on the Firth of Forth, and in other copies a man ‘of the North’. Her brothers were Peulan, the patron of Llanbeulan in Anglesey, and Gwyngeneu, whose chapel, Capel Gwyngeneu, stood in the parish of Holyhead. Enwogion Cymru, the dictionary of eminent Welshmen of 1852, says that she flourished in the early part of the sixth century and founded the church of Rhoscolyn.[[cite:" + _GL + "," + _GP + "," + _GE + "]]",
     "Roedd Gwenfaen yn ferch i Baul Hen, a elwir yn y copi hynaf o ach y teulu yn ‘Pevl Hen o Vanaw’, o Fanaw, y wlad ar Foryd Forth, ac mewn copïau eraill yn ŵr o’r Gogledd. Ei brodyr oedd Peulan, nawddsant Llanbeulan ym Môn, a Gwyngeneu, y safai ei gapel, Capel Gwyngeneu, ym mhlwyf Caergybi. Dywed Enwogion Cymru, geiriadur gwŷr enwog Cymru o 1852, iddi flodeuo yn rhan gynnar y chweched ganrif a sefydlu eglwys Rhoscolyn.[[cite:" + _GL + "," + _GP + "," + _GE + "]]"),
    ("Her family was bound up with Saint Cybi of Holyhead. Peulan was a disciple of Cybi who followed his master to Anglesey, one of the ten disciples named in the Life of Cybi with Maelog, Llibio and Cyngar, and the churches of Maelog, Llibio and Peulan in Anglesey lie close to each other, as do those of Gwenfaen and Gwyngeneu. Gwenfaen’s feast is 5 November, in the calendar of John Edwards of Chirkland of 1481, in Browne Willis and in Nicholas Owen; the calendar in Peniarth MS 186 keeps it on the 4th. Her life and family are told in full on her own page.[[cite:" + _GP + "," + _CYB + "," + _GL + "]]",
     "Roedd ei theulu ynghlwm wrth Sant Cybi o Gaergybi. Roedd Peulan yn ddisgybl i Gybi a ddilynodd ei feistr i Fôn, yn un o’r deg disgybl a enwir ym Muchedd Cybi gyda Maelog, Llibio a Chyngar, ac mae eglwysi Maelog, Llibio a Pheulan ym Môn yn agos at ei gilydd, fel rhai Gwenfaen a Gwyngeneu. Gŵyl Gwenfaen yw 5 Tachwedd, yng nghalendr John Edwards o’r Waun o 1481, gan Browne Willis a chan Nicholas Owen; mae’r calendr yn Llawysgrif Peniarth 186 yn ei chadw ar y 4ydd. Adroddir ei bywyd a’i theulu’n llawn ar ei thudalen ei hun.[[cite:" + _GP + "," + _CYB + "," + _GL + "]]"),
    ("-> person-gwenfaen.html | Saint Gwenfaen",
     "-> person-gwenfaen.html | Santes Gwenfaen"),
    ("-> person-cybi.html | Saint Cybi",
     "-> person-cybi.html | Sant Cybi"),

    ("## Ffynnon Gwenfaen on the Cliff",
     "## Ffynnon Gwenfaen ar y Clogwyn"),
    ("Cadw’s record sets the well on the cliff, between the boundary wall of the farm and the sea. It is entered from above: three narrow steps lead down into a paved forecourt, and across the corners of the forecourt stone slabs are set as seats. Opposite the steps is the well itself, a rectangular tank.[[cite:" + _CW + "]]",
     "Mae cofnod Cadw yn gosod y ffynnon ar y clogwyn, rhwng wal derfyn y fferm a’r môr. Eir i mewn iddi oddi uchod: mae tri gris cul yn arwain i lawr i flaengwrt wedi’i balmantu, ac ar draws corneli’r blaengwrt mae slabiau cerrig wedi’u gosod yn seddau. Gyferbyn â’r grisiau mae’r ffynnon ei hun, tanc petryal.[[cite:" + _CW + "]]"),
    ("Behind it the water passes on to a second basin. Outside the wall that runs across the back of the well lies a second tank, with steps leading down to it on either side, and from there the water flows away as a small stream. Cadw dates the well as medieval or post-medieval.[[cite:" + _CW + "]]",
     "Y tu ôl iddi mae’r dŵr yn mynd ymlaen i ail fasn. Y tu allan i’r wal sy’n rhedeg ar draws cefn y ffynnon mae ail danc, â grisiau’n arwain i lawr ato bob ochr, ac oddi yno mae’r dŵr yn llifo ymaith yn nant fach. Mae Cadw yn dyddio’r ffynnon i’r oesoedd canol neu’r cyfnod ôl-ganoloesol.[[cite:" + _CW + "]]"),
    ("The Lives of the British Saints, in 1911, described the same well on Rhoscolyn Head as oblong, ‘after the fashion of a bath’, built of slabs of stone and roughly paved, with the water about four feet below the ground round it. Three steps led the bather down into the water, two triangular seats were set into the corners for those waiting their turn, and the well chamber did not appear to have been covered over. The water came in from a spring outside one end, left by a small conduit under one of the steps, filled a small basin made by hand, and then ran on to lose itself in the sea at a place called Porth y Saint, the Saints’ Haven.[[cite:" + _GL + "]]",
     "Disgrifiodd Lives of the British Saints, yn 1911, yr un ffynnon ar Ben Rhoscolyn yn hirgul, ar ddull baddon, wedi’i chodi o slabiau cerrig a’i phalmantu’n fras, a’r dŵr tua phedair troedfedd islaw’r tir o’i chwmpas. Arweiniai tri gris yr ymdrochwr i lawr i’r dŵr, gosodwyd dwy sedd drionglog yn y corneli i’r rhai a ddisgwyliai eu tro, ac nid ymddangosai i siambr y ffynnon gael ei thoi erioed. Deuai’r dŵr i mewn o ffynnon y tu allan i un pen, gadael drwy gwter fach dan un o’r grisiau, llenwi basn bychan wedi’i wneud â llaw, ac yna rhedeg ymlaen i ymgolli yn y môr mewn lle o’r enw Porth y Saint.[[cite:" + _GL + "]]"),
    ("Both accounts give steps down into an open, paved well, seats of stone in its corners for those who waited, and the water led on from the well into a second basin before it ran on to the sea.[[cite:" + _CW + "," + _GL + "]]",
     "Mae’r ddau hanes yn rhoi grisiau i lawr i ffynnon agored wedi’i phalmantu, seddau o gerrig yn ei chorneli i’r rhai a ddisgwyliai, a’r dŵr yn cael ei arwain ymlaen o’r ffynnon i ail fasn cyn rhedeg i’r môr.[[cite:" + _CW + "," + _GL + "]]"),

    ("## Lewis Morris and the White Pebbles",
     "## Lewis Morris a’r Cerrig Gwynion"),
    ("Ffynnon Gwenfaen had its own powers. Lewis Morris, the antiquary of the eighteenth century, lived for some years at Holyhead, and in one of his poems he mentions the well. From his lines, the Lives of the British Saints record, it is known that the well ‘was used as a charm against mental disorders, and two white spar pebbles were cast in as an oblation, or perhaps for the sake of divination.’ The account of the poem was set out by Edward Owen in his ‘Holyhead Antiquities’, in the North Wales Chronicle of 19 September 1903. Where Ffynnon Allgo was sought for the body, Ffynnon Gwenfaen was sought for the mind.[[cite:" + _GL + "," + _LA + "]]",
     "Roedd rhinweddau ei hun gan Ffynnon Gwenfaen. Bu Lewis Morris, hynafiaethydd y ddeunawfed ganrif, yn byw am rai blynyddoedd yng Nghaergybi, ac yn un o’i gerddi mae’n sôn am y ffynnon. O’i linellau, medd Lives of the British Saints, gwyddys y defnyddid y ffynnon yn swyn rhag anhwylderau’r meddwl, ac y teflid dwy garreg wen o spar iddi yn offrwm, neu efallai er mwyn darogan. Gosodwyd hanes y gerdd gan Edward Owen yn ei ‘Holyhead Antiquities’, yn y North Wales Chronicle ar 19 Medi 1903. Lle y cyrchid at Ffynnon Allgo er mwyn y corff, cyrchid at Ffynnon Gwenfaen er mwyn y meddwl.[[cite:" + _GL + "," + _LA + "]]"),

    ("## Llanallgo and Moelfre",
     "## Llanallgo a Moelfre"),
    ("Ffynnon Allgo belongs to the parish of Llanallgo, on the north-east coast of Anglesey. Lewis wrote that the parish, though small, was rich in mineral treasures. At Moelfre were extensive quarries of clouded or variegated marble, ‘in considerable estimation for the variety and brilliancy of its colours, and the high polish of which it is susceptible’, shipped to many parts of Britain, and other quarries of black and grey marble ‘afforded materials for the construction of the pier and the erection of the lighthouse at Holyhead’. The living was joined to the rectory of the neighbouring parish of Llaneugrad.[[cite:" + _LA + "]]",
     "Mae Ffynnon Allgo yn perthyn i blwyf Llanallgo, ar arfordir gogledd-ddwyrain Môn. Ysgrifennodd Lewis fod y plwyf, er yn fychan, yn gyfoethog o fwynau. Ym Moelfre roedd chwareli helaeth o farmor cymylog neu amryliw, a fawr gyfrifid am amrywiaeth a disgleirdeb ei liwiau a’r sglein uchel a gymer, ac a gludid i sawl rhan o Brydain, a rhoddodd chwareli eraill o farmor du a llwyd ddefnyddiau i godi’r pier a’r goleudy yng Nghaergybi. Roedd y fywoliaeth ynghlwm wrth reithoriaeth plwyf cyfagos Llaneugrad.[[cite:" + _LA + "]]"),
    ("!! mon-st-gallgo-llanallgo", "!! mon-st-gallgo-llanallgo"),
    ("The church, dedicated to St Gallgo, was in Lewis’s words ‘a small but handsome cruciform structure’, with fragments of ancient stained glass in the east window of the chancel, and it had been thoroughly repaired in 1831. Angharad Llwyd, a year before him, gave the same account, and counted 392 people in the parish in 1821 and 417 in 1831.[[cite:" + _LA + "," + _LL + "]]",
     "Roedd yr eglwys, a gysegrwyd i Sant Gallgo, yng ngeiriau Lewis yn adeilad bychan ond hardd ar ffurf croes, â darnau o hen wydr lliw yn ffenestr ddwyreiniol y gangell, ac fe’i hatgyweiriwyd yn drwyadl yn 1831. Rhoddodd Angharad Llwyd, flwyddyn o’i flaen, yr un hanes, a chyfrif 392 o bobl yn y plwyf yn 1821 a 417 yn 1831.[[cite:" + _LA + "," + _LL + "]]"),
    ("The church of Gallgo has a place in the story of Moelfre too. When the Royal Charter was wrecked off Moelfre on 26 October 1859, St Gallgo’s church at Llanallgo took in the dead, and 140 of them lie in its churchyard, where an obelisk stands in their memory. Its rector, Mr Hughes, recorded the features and clothing of the bodies so that families could know them.[[cite:" + _RC1 + "," + _RC2 + "," + _RC3 + "]]",
     "Mae lle i eglwys Gallgo yn stori Moelfre hefyd. Pan ddrylliwyd y Royal Charter oddi ar Foelfre ar 26 Hydref 1859, derbyniodd eglwys Sant Gallgo yn Llanallgo y meirw, ac mae 140 ohonynt yn gorwedd yn ei mynwent, lle saif obelisg er cof amdanynt. Cofnododd ei rheithor, Mr Hughes, wedd a dillad y cyrff er mwyn i deuluoedd eu hadnabod.[[cite:" + _RC1 + "," + _RC2 + "," + _RC3 + "]]"),

    ("## Saint Gallgo",
     "## Sant Gallgo"),
    ("The well’s saint was a son of Caw and a brother of Gildas. The Lives of the British Saints identify him with the Alleccus of the Life of Gildas written by the monk of Rhuys, which says of Gildas’s brothers Mailocus, Alleccus and Egreas, with their saintly sister, that after scorning all the wealth and luxuries of the world they ‘devoted their lives to fastings and prayers’, and were buried ‘in the oratories which they had built, and are preserved there, famous and illustrious for their constant miracles’.[[cite:" + _GG + "]]",
     "Roedd sant y ffynnon yn fab i Caw ac yn frawd i Gildas. Mae Lives of the British Saints yn ei uniaethu ag Alleccus Buchedd Gildas a ysgrifennwyd gan fynach Rhuys, sy’n dweud am frodyr Gildas, Mailocus, Alleccus ac Egreas, gyda’u chwaer sanctaidd, iddynt, wedi dirmygu holl gyfoeth a moethau’r byd, roi eu bywydau i ymprydiau a gweddïau, ac iddynt gael eu claddu yn y mannau gweddi a godasant, lle cedwir hwy, yn enwog am eu gwyrthiau parhaus.[[cite:" + _GG + "]]"),
    ("In the Welsh pedigrees he is Gallgo, Gallgof ab Caw, and Llanallgo was a chapel under the church of his brother Eugrad at Llaneugrad. The Iolo Manuscripts make him for a while a saint at Llanilltud Fawr and Llancarfan, and he appears to be the Calcas son of Caw who served King Arthur in the story of Culhwch and Olwen. His day is 27 November in most of the Welsh calendars from the fifteenth century, but the wake at Llanallgo, the parish’s own festival of its saint, was held on the first Sunday in May.[[cite:" + _GG + "]]",
     "Yn achau Cymru Gallgo ydyw, Gallgof ap Caw, ac roedd Llanallgo yn gapel dan eglwys ei frawd Eugrad yn Llaneugrad. Mae Llawysgrifau Iolo yn ei wneud am gyfnod yn sant yn Llanilltud Fawr a Llancarfan, ac ymddengys mai ef yw Calcas fab Caw a wasanaethai’r Brenin Arthur yn stori Culhwch ac Olwen. Ei ddydd yw 27 Tachwedd yn y rhan fwyaf o galendrau Cymru o’r bymthegfed ganrif, ond cynhelid y wylmabsant yn Llanallgo, gŵyl y plwyf i’w sant, ar y Sul cyntaf ym Mai.[[cite:" + _GG + "]]"),
    ("Lewis wrote that Llanallgo took its name from the dedication of its church to Gallgo, ‘son of Caw o Vrydain, by whom it was originally founded, about the commencement of the seventh century’; Angharad Llwyd wrote that the church ‘is said to have been built about the year 605’. The life of his brother, and of the other children of Caw who settled in this corner of Anglesey, is told on the page of Saint Eugrad.[[cite:" + _LA + "," + _LL + "," + _GG + "]]",
     "Ysgrifennodd Lewis fod Llanallgo yn cael ei enw o gysegru ei eglwys i Allgo, mab Caw o Brydain, a’i sefydlodd yn wreiddiol tua dechrau’r seithfed ganrif; ysgrifennodd Angharad Llwyd y dywedir i’r eglwys gael ei chodi tua’r flwyddyn 605. Adroddir hanes ei frawd, a phlant eraill Caw a ymsefydlodd yn y gornel hon o Fôn, ar dudalen Sant Eugrad.[[cite:" + _LA + "," + _LL + "," + _GG + "]]"),
    ("-> person-eugrad.html | Saint Eugrad",
     "-> person-eugrad.html | Sant Eugrad"),

    ("## Ffynnon Allgo and the Well Chapel",
     "## Ffynnon Allgo a Chapel y Ffynnon"),
    ("Cadw records the remains of the well as a rectangular sunken tank, with paving beside it and walling all round. On the long sides a middle level projects, and Cadw notes that it may have served as seating. The water leaves from the north-west corner and joins a stream a short distance away. Cadw dates the well as probably medieval or post-medieval.[[cite:" + _CA + "]]",
     "Mae Cadw yn cofnodi olion y ffynnon fel tanc petryal suddedig, â phalmant wrth ei ochr a mur o’i gwmpas. Ar yr ochrau hir mae lefel ganol yn ymwthio allan, ac mae Cadw yn nodi y gallai fod wedi gwasanaethu’n seddau. Mae’r dŵr yn gadael o’r gornel ogledd-orllewinol ac yn ymuno â nant ychydig bellter i ffwrdd. Mae Cadw yn dyddio’r ffynnon i’r oesoedd canol neu’r cyfnod ôl-ganoloesol yn ôl pob tebyg.[[cite:" + _CA + "]]"),
    ("Angharad Llwyd, in 1833, set down the well’s fame: ‘Near it is “Ffynon Gallgov,” St. Gallgov’s well. Its waters, which are strongly impregnated with sulphate of lime, were formerly held in high veneration for the miraculous cures ascribed to them, and are still regarded as highly beneficial in some chronic diseases.’ Lewis printed almost the same words a year later, and the Lives of the British Saints repeated them under Gallgo’s name.[[cite:" + _LL + "," + _LA + "," + _GG + "]]",
     "Cofnododd Angharad Llwyd, yn 1833, fri’r ffynnon: gerllaw’r eglwys, meddai, mae Ffynnon Gallgo; bu parch mawr gynt i’w dyfroedd, sy’n llawn sylffad calch, am y gwyrthiau iacháu a briodolid iddynt, ac fe’u cyfrifir o hyd yn llesol iawn mewn rhai afiechydon hir. Argraffodd Lewis bron yr un geiriau flwyddyn yn ddiweddarach, ac ailadroddodd Lives of the British Saints hwy dan enw Gallgo.[[cite:" + _LL + "," + _LA + "," + _GG + "]]"),
    ("The well had its own chapel. ‘Adjoining the west front of the church’, Llwyd wrote, ‘is “Capel Ffynon,” i. e. the Chapel of the Well, a small neat edifice, formerly appropriated to the use of the votaries of the patron saint’. Lewis gave the chapel in the same words, and the Lives of the British Saints name it Capel y Ffynnon, the Well Chapel, set apart of old for those who came to the patron of the spring.[[cite:" + _LL + "," + _LA + "," + _GG + "]]",
     "Roedd capel ei hun gan y ffynnon. Wrth dalcen gorllewinol yr eglwys, ysgrifennodd Llwyd, mae Capel Ffynnon, sef capel y ffynnon, adeilad bychan destlus a neilltuwyd gynt i ddefosiwn y rhai a ddeuai at y nawddsant. Rhoddodd Lewis y capel yn yr un geiriau, ac mae Lives of the British Saints yn ei enwi’n Gapel y Ffynnon, a neilltuwyd gynt i’r rhai a ddeuai at nawddsant y ffynnon.[[cite:" + _LL + "," + _LA + "," + _GG + "]]"),

    ("Set side by side in Cadw’s records, the two wells share the same parts in different forms. At Rhoscolyn the seats are stone slabs set across the corners of a paved forecourt, reached down three narrow steps, and the water passes from the well tank to a second tank and away as a small stream. At Llanallgo the tank is sunk within paving and walls, a projecting middle level on its long sides may have been seating, and the water runs out at the north-west corner to join a stream a short distance away.[[cite:" + _ALL + "]]",
     "O’u gosod ochr yn ochr yng nghofnodion Cadw, mae gan y ddwy ffynnon yr un rhannau ar wahanol ffurf. Yn Rhoscolyn slabiau cerrig ar draws corneli blaengwrt wedi’i balmantu yw’r seddau, a thri gris cul yn arwain i lawr iddo, ac mae’r dŵr yn mynd o danc y ffynnon i ail danc ac ymaith yn nant fach. Yn Llanallgo mae’r tanc wedi’i suddo o fewn palmant a muriau, gall lefel ganol yn ymwthio ar ei ochrau hir fod wedi bod yn seddau, ac mae’r dŵr yn rhedeg allan yn y gornel ogledd-orllewinol i ymuno â nant ychydig bellter i ffwrdd.[[cite:" + _ALL + "]]"),

    ("## The Neighbours of Ffynnon Allgo",
     "## Cymdogion Ffynnon Allgo"),
    ("Ffynnon Allgo lies in a country of older monuments. 0.8 miles to the north lie the Lligwy burial chamber and Din Lligwy, both told on their own pages. Angharad Llwyd noted a cromlech in the neighbourhood of Llanallgo, and Lewis recorded that in the next parish, Llaneugrad, stood the ruins of an ancient chapel that had once belonged to the church of Llanallgo, ‘still called Capel Lligwy, from the name of the farm on which it is situated’.[[cite:" + _CA + "," + _LL + "," + _LA + "]]",
     "Mae Ffynnon Allgo mewn gwlad o henebion hŷn. 0.8 milltir i’r gogledd mae Siambr Gladdu Llugwy a Din Lligwy, a adroddir ill dau ar eu tudalennau eu hunain. Nododd Angharad Llwyd gromlech yng nghymdogaeth Llanallgo, a chofnododd Lewis fod adfeilion hen gapel yn y plwyf nesaf, Llaneugrad, a berthynai gynt i eglwys Llanallgo, a elwir o hyd yn Gapel Lligwy, ar ôl y fferm y saif arni.[[cite:" + _CA + "," + _LL + "," + _LA + "]]"),
    ("-> place-lligwy-burial-chamber.html | Lligwy Burial Chamber",
     "-> place-lligwy-burial-chamber.html | Siambr Gladdu Llugwy"),
    ("-> place-dinlligwy.html | Din Lligwy",
     "-> place-dinlligwy.html | Din Lligwy"),

    ("## The Holy Wells of the Saints of Môn",
     "## Ffynhonnau Sanctaidd Saint Môn"),
    ("Gwenfaen and Gallgo are not the only saints of Anglesey remembered at a spring. Anglesey tradition tells that Cybi of Holyhead and Seiriol of Penmon used to meet at midday at the wells of Clorach, about midway between their two churches, where Ffynnon Gybi and Ffynnon Seiriol stood face to face on either side of the road; Cybi, walking with the sun in his face, grew tanned, and Seiriol, with the sun at his back, kept fair, so that they are called Cybi Felyn and Seiriol Wyn.[[cite:" + _CLO + "," + _CYB + "]]",
     "Nid Gwenfaen a Gallgo yw’r unig saint ym Môn a gofir wrth ffynnon. Mae traddodiad Môn yn adrodd y byddai Cybi o Gaergybi a Seiriol o Benmon yn cyfarfod ganol dydd wrth ffynhonnau Clorach, tua hanner ffordd rhwng eu dwy eglwys, lle safai Ffynnon Gybi a Ffynnon Seiriol wyneb yn wyneb o boptu’r ffordd; melynodd Cybi, a gerddai â’r haul yn ei wyneb, a chadwodd Seiriol, â’r haul ar ei gefn, yn wyn, fel y’u gelwir yn Gybi Felyn a Seiriol Wyn.[[cite:" + _CLO + "," + _CYB + "]]"),
    ("Seiriol’s own holy well lies under a rock near the church and priory of Penmon, 8.6 miles east-south-east of Ffynnon Allgo, and is told with the priory on its own page.[[cite:" + _SEI + "," + _CA + "]]",
     "Mae ffynnon sanctaidd Seiriol ei hun dan graig ger eglwys a phriordy Penmon, 8.6 milltir i’r dwyrain-de-ddwyrain o Ffynnon Allgo, ac fe’i hadroddir gyda’r priordy ar ei thudalen ei hun.[[cite:" + _SEI + "," + _CA + "]]"),
    ("-> person-seiriol.html | Saint Seiriol",
     "-> person-seiriol.html | Sant Seiriol"),
    ("-> place-penmon.html | Penmon Priory and St Seiriol’s Well",
     "-> place-penmon.html | Priordy Penmon a Ffynnon Seiriol"),
    ("All of these wells answer to the words of Ab Ithel in the first volume of Archaeologia Cambrensis in 1846, that many a parish in Wales had its sacred well, bearing generally the name of the saint who founded the church. Llanwenfaen and Ffynnon Wenfaen, Llanallgo and Ffynnon Allgo carry the names of their saints in both church and spring.[[cite:" + _AB + "," + _LR + "," + _LA + "]]",
     "Mae’r holl ffynhonnau hyn yn ateb i eiriau Ab Ithel yng nghyfrol gyntaf Archaeologia Cambrensis yn 1846, fod gan lawer plwyf yng Nghymru ei ffynnon gysegredig, yn dwyn fel arfer enw’r sant a sefydlodd yr eglwys. Mae Llanwenfaen a Ffynnon Wenfaen, Llanallgo a Ffynnon Allgo yn cario enwau eu saint yn yr eglwys a’r ffynnon fel ei gilydd.[[cite:" + _AB + "," + _LR + "," + _LA + "]]"),
    ("-> story-holy-wells-1846.html | The Holy Wells of Wales in 1846",
     "-> story-holy-wells-1846.html | Ffynhonnau Sanctaidd Cymru yn 1846"),
    ("-> place-ffynnon-gybi-holy-well-llangybi.html | Ffynnon Gybi, the Holy Well of Llangybi",
     "-> place-ffynnon-gybi-holy-well-llangybi.html | Ffynnon Gybi, Llangybi"),

    ("## Two Wells of Môn",
     "## Dwy Ffynnon ym Môn"),
    ("Across 15.9 miles of Anglesey, the two wells keep the names of two saints of the early church. On the cliff at Rhoscolyn, by the sea of Holy Island, Gwenfaen’s well still has its steps, its paved forecourt and its seats of stone, with a second tank behind and a stream running down to Porth y Saint; there, Lewis Morris’s lines tell, people came with two white pebbles to ease troubles of the mind. Near the church of Llanallgo, Gallgo’s well still lies sunken in its paving and walls, and the sick once came to it for cures of the body, with a chapel of the well beside the church.[[cite:" + _CW + "," + _GL + "," + _CA + "," + _LL + "]]",
     "Ar draws 15.9 milltir o Fôn, mae’r ddwy ffynnon yn cadw enwau dau o saint yr eglwys fore. Ar y clogwyn yn Rhoscolyn, wrth fôr Ynys Gybi, mae ffynnon Gwenfaen yn cadw ei grisiau, ei blaengwrt wedi’i balmantu a’i seddau o gerrig, ag ail danc y tu ôl a nant yn rhedeg i lawr i Borth y Saint; yno, medd llinellau Lewis Morris, deuai pobl â dwy garreg wen i leddfu anhwylderau’r meddwl. Ger eglwys Llanallgo, mae ffynnon Gallgo yn gorwedd yn suddedig yn ei phalmant a’i muriau o hyd, a deuai’r cleifion ati gynt am iachâd y corff, a chapel y ffynnon wrth ymyl yr eglwys.[[cite:" + _CW + "," + _GL + "," + _CA + "," + _LL + "]]"),
    ("One saint was a daughter of Paul Hen of Manaw, sister of a disciple of Cybi; the other a son of Caw and brother of Gildas, and the Calcas son of Caw who appears in the story of Culhwch and Olwen in the service of King Arthur. Their churches gave their names to Llanwenfaen and Llanallgo, and their wells, kept today by Cadw as scheduled monuments, still carry those names: Ffynnon Gwenfaen at the western edge of Môn, and Ffynnon Allgo on its north-eastern shore.[[cite:" + _GL + "," + _GP + "," + _GG + "," + _ALL + "]]",
     "Roedd y naill yn ferch i Baul Hen o Fanaw, chwaer i ddisgybl Cybi; a’r llall yn fab i Caw ac yn frawd i Gildas, a’r Calcas fab Caw sy’n ymddangos yn stori Culhwch ac Olwen yng ngwasanaeth y Brenin Arthur. Rhoddodd eu heglwysi eu henwau i Lanwenfaen a Llanallgo, ac mae eu ffynhonnau, a gedwir heddiw gan Cadw yn henebion cofrestredig, yn dal i gario’r enwau hynny: Ffynnon Gwenfaen ar ymyl orllewinol Môn, a Ffynnon Allgo ar ei glan ogledd-ddwyreiniol.[[cite:" + _GL + "," + _GP + "," + _GG + "," + _ALL + "]]"),
])

PLACES = [
    ("ffynnon-gwenfaen-and-ffynnon-allgo", "Ffynnon Gwenfaen and Ffynnon Allgo: Holy Wells of Anglesey", "Ffynnon Gwenfaen a Ffynnon Allgo: Ffynhonnau Sanctaidd Môn", "medieval", 53.24733, -4.61005,
     "Medieval", "cross", "",
     "Two scheduled holy wells of Anglesey: Ffynnon Gwenfaen on the cliff at Rhoscolyn, with its steps, paved forecourt, slab seats and two tanks, once sought against troubles of the mind, and Ffynnon Allgo, the sunken well of Saint Gallgo near Llanallgo church by Moelfre.",
     "Dwy ffynnon sanctaidd gofrestredig ym Môn: Ffynnon Gwenfaen ar y clogwyn yn Rhoscolyn, â’i grisiau, ei blaengwrt wedi’i balmantu, ei seddau o slabiau cerrig a’i dau danc, y cyrchid ati gynt rhag anhwylderau’r meddwl, a Ffynnon Allgo, ffynnon suddedig Sant Gallgo ger eglwys Llanallgo wrth Foelfre."),
]

PHOTOS = {
 'ffynnon-gwenfaen-and-ffynnon-allgo': ('St Gwenfaens Well (geograph 3934202).jpg', 'Ffynnon Gwenfaen on the cliffs of Rhoscolyn', 'Ffynnon Gwenfaen ar glogwyni Rhoscolyn', 'Chris Andrews, CC BY-SA 2.0'),
}
