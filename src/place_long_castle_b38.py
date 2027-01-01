"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b38:
Tomen y Rhodwydd (new place "tomen-y-rhodwydd", Owain Gwynedd's castle of 1149 in Iâl), Tomen yr Allt (new place
"tomen-yr-allt", the mound of Bodyddon by Llanfyllin) and Tump Terret (new place "tump-terret", the castle mound of
Trellech). Same format as src/place_long_castle_b37.py, written as (English, Cymraeg) pairs. None had a place, LONG,
GROW or ADD entry before. New sources, prefix cb38-, each opened and read on 1 January 2027. Tomen yr Allt uses
cb37- keys from the Tomen y Cefnlloer page in b37.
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





# ---------- tomen-y-rhodwydd ----------
# ---------- Tomen y Rhodwydd (fragment for src/place_long_castle_b38.py; uses the b36 helpers _s, _page, _AO, _BHO,
# _SAM, _CADW, _LLOYD, _LEWIS, _PENNANT, _LLOYD2_URL). New place "tomen-y-rhodwydd", the motte and bailey at the head of
# the Nant y Garth Pass south-west of Llandegla, raised by Owain Gwynedd in Iâl in 1149 and burned by Iorwerth Goch in
# 1157. No place, LONG, GROW or ADD entry existed before (only a row in src/castles_data.json, Q20600781), so nothing
# old is taken out. New sources, prefix cb38-, each opened and read on 1 January 2027: Cadw scheduled-monument full
# report DE018 (record 2923); Lloyd, History of Wales, vol. 2, p. 492 n. 23 and p. 500; Brut y Tywysogion, ed. Williams
# ab Ithel (1860), pp. 176-177, 188-189; Archaeologia Cambrensis, new series, vol. II (1851), pp. 54-58 (John Lloyd of
# Ruthin to Edward Lhuyd, 29 December 1693); Pennant, Tours in Wales, ed. Rhys (1883), vol. II, pp. 12-15 and 25;
# Lewis, Topographical Dictionary (1849), Llanarmon and Llandegla; Clwyd-Powys Archaeological Trust, Historic
# Settlement Survey, Denbighshire (2014), Llandegla.
# Older keys reused for what their notes say: b3f-lloyd-1150, b3f-brut-1146 (src/battle_long_3min_f.py); ch2-brut-1156,
# g81-brut-corwen (the Brut 1136-1170 library text); pm-madogm-dwb; g04-dwb-owaingwynedd; pt1223f-lloyd-iorwerth;
# cf-pfad-lloyd-ch8, cf-pfad-lloyd-madog (src/place_long_cantref_powys_fadog.py); srs-lloyd-mochnant; f15c-lbs-garmon.
# Left out: King John's refortifying in 1212. Cadw's DE018 report does not give it (it records only building in 1149
# and destruction in 1157); Cadw's DE006 report gives the 1212 restoring to Tomen y Faerdre, and the only source on the
# site that puts 1212 here is the castlewales.com chip srs-cw-rhodwydd, a secondary website. Also left out: Lloyd's
# remark on the Ordnance Survey name "Castell yr Adwy" (Cadw uses that name) and Rhys's note on the word "rhodwydd".

_s("cb38-cadw-rhodwydd", "Cadw", "Cadw", "Tomen y Rhodwydd (Castell yr Adwy) Mound and Bailey Castle: scheduled "
   "monument DE018, full report", *_CADW,
   "Reference DE018, ‘Tomen y Rhodwydd (Castell yr Adwy) Mound and Bailey Castle’; Denbighshire, community of "
   "Llandegla; easting 317696, northing 351606; Defence, motte and bailey, medieval. The monument comprises the remains "
   "of a motte and bailey castle, lying at the head of the Nant y Garth Pass, south-west of the village of Llandegla. "
   "The ditched motte lies to the north-east, and stands between 38 and 42m in diameter and between 4.9 and 7.8m high. "
   "The crescentic bailey is approximately 57m from east to west by 46m, and is defined by a bank and ditch. There is a "
   "continuous counterscarp around both the motte and the bailey. The castle’s construction is recorded in AD 1149, and "
   "its destruction in 1157. The monument is of national importance for its potential to enhance our knowledge of "
   "medieval defensive practices; it is an important relic of a wider medieval landscape, and retains significant "
   "archaeological potential, with a strong probability of the presence of both structural evidence and intact "
   "associated deposits.",
   "Cyfeirnod DE018, ‘Tomen y Rhodwydd (Castell yr Adwy) Mound and Bailey Castle’; Sir Ddinbych, cymuned Llandegla; "
   "dwyreiniad 317696, gogleddiad 351606; Amddiffyn, mwnt a beili, canoloesol. Olion castell mwnt a beili yw’r heneb, "
   "ym mhen Bwlch Nant y Garth, i’r de-orllewin o bentref Llandegla. Mae’r mwnt ffosedig i’r gogledd-ddwyrain, rhwng "
   "38 a 42m ar draws a rhwng 4.9 a 7.8m o uchder. Mae’r beili ar ffurf cilgant, tua 57m o’r dwyrain i’r gorllewin a "
   "46m o led, wedi’i ffinio â chlawdd a ffos. Mae gwrthglawdd di-dor o gylch y mwnt a’r beili. Cofnodir codi’r castell "
   "yn 1149 a’i ddinistrio yn 1157. Mae’r heneb o bwysigrwydd cenedlaethol am y gall ychwanegu at ein gwybodaeth am "
   "amddiffyn yn yr Oesoedd Canol; mae’n grair pwysig o dirlun canoloesol ehangach, ac mae’n debygol iawn o gadw "
   "tystiolaeth o adeiladau a haenau cysylltiedig cyfan.",
   _SAM + "2923")

_s("cb38-lloyd-rhodwydd", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. 2, ch. XIV, ‘Owain Gwynedd’, p. 492 and note 23, and p. 500", *_LLOYD,
   "By his conquest of Moldsdale or Ystrad Alun Owain had Iâl within his grasp, and in 1149 he built at Buddugre within "
   "its borders a castle which commanded the pass from Dyffryn Clwyd (p. 492). Note 23: ‘This was the well-known "
   "Castell (or Tomen) y Rhodwydd, in the township of Bodigre’r Iarll and the parish of Llanarmon. The identification "
   "will be found in Powel (147, marginal note) and was adopted by Pennant (ii. 13). In Leland’s day (Wales, pp. 70-1) "
   "the place was used as a sheepfold; he knew it as Castell Cefn Du and had heard it belonged to Owain Glyndwr — no "
   "doubt a popular mistake for Owain Gwynedd. The Rev. John Lloyd of Ruthin visited it in 1693 and gave Edward Llwyd "
   "an account of it (Arch. Camb. II. ii. [1851], 57).’ Buddugre was at a later period divided between the lord of the "
   "commote and Valle Crucis Abbey (Bodigre’r Iarll and Bodigre’r Abbot). After the peace of 1157 ‘Owain lost his "
   "recent acquisitions between the Clwyd and the Dee’, and ‘after Henry’s departure, Iorwerth the Red of Powys "
   "attacked and destroyed the castle in Iâl which had been built in 1149 in token of the ascendancy of Gwynedd’ "
   "(p. 500).",
   "Drwy ennill Ystrad Alun roedd Iâl o fewn gafael Owain, ac yn 1149 cododd ym Muddugre o fewn ei ffiniau gastell a "
   "reolai’r bwlch o Ddyffryn Clwyd (t. 492). Nodyn 23: dyma Gastell (neu Domen) y Rhodwydd adnabyddus, yn nhrefgordd "
   "Bodigre’r Iarll ym mhlwyf Llanarmon; ceir yr uniaethu gan Powel a mabwysiadodd Pennant ef; yn nydd Leland gorlan "
   "ddefaid oedd y lle, a’i adnabod fel Castell Cefn Du, a chlywsai ei fod yn eiddo i Owain Glyndŵr, camgymeriad "
   "poblogaidd am Owain Gwynedd; ymwelodd y Parch. John Lloyd o Ruthun ag ef yn 1693 a rhoi hanes ohono i Edward Lhuyd. "
   "Rhannwyd Buddugre wedyn rhwng arglwydd y cwmwd ac Abaty Glyn y Groes (Bodigre’r Iarll a Bodigre’r Abad). Wedi "
   "heddwch 1157 collodd Owain ei diroedd newydd rhwng Clwyd a Dyfrdwy, ac wedi i Harri ymadael ymosododd Iorwerth Goch "
   "o Bowys ar y castell yn Iâl a godwyd yn 1149 yn arwydd o oruchafiaeth Gwynedd a’i ddinistrio (t. 500).",
   _LLOYD2_URL)

_s("cb38-brut-rhodwydd", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, pp. 176–177 and 188–189 (the castle in Iâl)",
   "ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
   "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive",
   "Under 1148 (p. 177): ‘The ensuing year, Owain, son of Gruffudd, son of Cynan, built a castle in Yale’; Welsh text "
   "(p. 176): ‘Y vlwydyn rac wyneb y dadeilawd Owein uab Grufud ab Kynan gastell yn Ial’. After the king made peace "
   "with Owain, Cadwaladr had his territory restored to him and the king returned to England (p. 189): ‘Then Iorwerth "
   "the Red, son of Maredudd, returned to the castle of Yale, and burned it’; Welsh text (p. 188): ‘Ac yna yd "
   "ymchoelawd Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.",
   "Dan 1148 (t. 176): ‘Y vlwydyn rac wyneb y dadeilawd Owein uab Grufud ab Kynan gastell yn Ial’. Wedi i’r brenin "
   "hedychu ag Owain, cafodd Cadwaladr ei gyfoeth yn ôl a dychwelodd y brenin i Loegr (t. 188): ‘Ac yna yd ymchoelawd "
   "Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.",
   _AO + "brutytywysogiono00cara")

_s("cb38-lhwyd-rhodwydd", "Archaeologia Cambrensis (1851)", "Archaeologia Cambrensis (1851)",
   "‘Letters from and to E. Lhwyd’: John Lloyd to Edward Lhuyd, Ruthin, 29 December 1693, Archaeologia Cambrensis, "
   "new series, vol. II (1851), pp. 54–58",
   "Cambrian Archaeological Association (London: W. Pickering, 1851); Internet Archive",
   "Cymdeithas Hynafiaethau Cymru (Llundain: W. Pickering, 1851); Internet Archive",
   "‘Mr. Jn Lloyd’s letter to Edw. Lhwyd. Ruthin, Dec. 29th, 93’, addressed ‘For Mr. Edward Lloyd, at the Museum "
   "Ashmoliani in Oxford’ (pp. 54, 58). ‘This draught of Castell yr Hudwydd or Tomen Rhydwydd you shall have from the "
   "original, for I am writing on the top of it. Castell Roderick, says my Guide … and there is a field hard by called "
   "Acre ’r Rhydwydh. The Township is called Bodigre ’r Yarll … The great ditch around the highest mount is 16 or 17 "
   "yards from the Bottom to the top and as steep as earth and rubbish can stand; the Area is 20 yards Diameter and "
   "round. At the East end is the entrance of 6 or 7 yards bredth and about as many arising steps. On the East End "
   "betwene the 2 Areas, the upper tomen falls 12 yard to the lower Area which contains about 50 yards diameter.’ "
   "Near it his guide showed him Gwaen ’r Ymryson and Mynydd Deuwydd, ‘the boundary betwene Yale and Dyffrin Clwyd’, "
   "and a little further on he called at Cwrt ’r Abbat, ‘viz. of Valla Crucis’, in Bodigre ’r Abbat (p. 57).",
   "Llythyr Mr John Lloyd at Edward Lhuyd, Rhuthun, 29 Rhagfyr 1693, at ‘Mr. Edward Lloyd, at the Museum Ashmoliani in "
   "Oxford’ (tt. 54, 58). Anfonodd lun o ‘Gastell yr Hudwydd neu Domen Rhydwydd’, a luniodd, meddai, ar ei phen; "
   "Castell Roderick oedd enw ei dywysydd arno, ac roedd cae gerllaw o’r enw Acre’r Rhydwydh, yn nhrefgordd Bodigre’r "
   "Yarll. Roedd y ffos fawr o gylch y domen uchaf yn 16 neu 17 llath o’r gwaelod i’r brig, ‘as steep as earth and "
   "rubbish can stand’; roedd y llawr yn grwn, 20 llath ar draws; roedd y fynedfa ar y pen dwyreiniol, 6 neu 7 llath o "
   "led â thua chynifer o risiau; disgynnai’r domen uchaf 12 llath i’r llawr isaf, tua 50 llath ar draws. Gerllaw "
   "dangoswyd iddo Waen’r Ymryson a Mynydd Deuwydd, y ffin rhwng Iâl a Dyffryn Clwyd, ac ychydig ymhellach galwodd yng "
   "Nghwrt yr Abad, abad Glyn y Groes, ym Modigre’r Abad (t. 57).",
   _AO + "sim_archaeologia-cambrensis_1851-01_2_5")

_s("cb38-pennant-rhodwydd", "Pennant, Tours in Wales", "Pennant, Tours in Wales",
   "Tours in Wales, vol. II, pp. 12–15 and 25: Tommen y Rhodwydd, wooden castles, Llandegla and Tommen y Vardra",
   *_PENNANT,
   "After crossing the Alyn, ‘Leave, a little to the left, a place called Hafod yr Abad, the site of one of the "
   "country-seats of the abbot of Valle Crucis. Close to the road-side lies Tommen y Rhodwydd, once a fortress known by "
   "the name of the castle of Yale, built by Owen Gwynedd, about the year 1148. This is the place Leland, mistakenly, "
   "calls a castle belonging to Owen Glyndwr. It consists of a vast artificial mount, with another still loftier near "
   "one end, the keep of the place. These are surrounded with a great foss and rampart; and have only a single "
   "entrance. At present, there are not the least reliques of the superstructure: which was probably of wood; for we "
   "are told, that this short-lived castelet was burnt nine years after its erection, by Jorwerth Goch ap Meredydd.’ "
   "Many Welsh castles whose names are kept in history have vanished because they were made of wood and destroyed by "
   "fire (pp. 13–14). ‘From Tommen y Rhodwydd I crossed the country for about two miles to the village of Llandegla, "
   "noted for its vast fairs for black cattle’; the church is dedicated to St Tecla; about two hundred yards from the "
   "church rises a small spring held to be beneficial in the Clwyf Tegla, the falling-sickness (pp. 14–15). ‘Upon the "
   "bank of the river, near the village of Llanarmon, is a vast artificial mount, called Tommen y Vardra, once the "
   "site of a castelet’ (p. 25).",
   "Wedi croesi’r Alun, gadawodd Pennant ychydig ar y chwith Hafod yr Abad, safle un o dai gwledig abad Glyn y Groes. "
   "Ar fin y ffordd mae Tomen y Rhodwydd, caer a elwid gynt yn gastell Iâl, a gododd Owain Gwynedd tua 1148; dyma’r lle "
   "a eilw Leland, ar gam, yn gastell Owain Glyndŵr. Twmpath mawr o waith dyn ydyw, ac un uwch fyth ger un pen, gorthwr "
   "y lle; mae ffos a rhagfur mawr o’u cwmpas, ac un fynedfa yn unig. Nid oes dim o’r adeilad ar ei ben yn aros, a oedd "
   "o bren yn ôl pob tebyg, oherwydd llosgwyd y gaer fer ei hoes hon naw mlynedd wedi ei chodi gan Iorwerth Goch ap "
   "Maredudd. Diflannodd llawer o gestyll Cymru a gofir mewn hanes am mai o bren y’u codwyd ac i dân eu difa (tt. 13–14). "
   "O Domen y Rhodwydd croesodd y wlad am tua dwy filltir i bentref Llandegla, a oedd yn enwog am ei ffeiriau mawr "
   "gwartheg duon; cysegrwyd yr eglwys i Degla; tua dau gan llath o’r eglwys mae ffynnon fechan a gredid yn llesol at "
   "Glwyf Tegla, yr haint digwydd (tt. 14–15). Ar lan yr afon ger Llanarmon mae twmpath mawr o waith dyn, Tomen y "
   "Faerdre, safle caer fechan gynt (t. 25).",
   _AO + "toursinwales02penn")

_s("cb38-lewis-rhodwydd", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanarmon (Yale), pp. 473–478", *_LEWIS,
   "‘About a mile and a half from the village are two artificial mounts of large dimensions, on the summit of the "
   "loftier of which stood the castle of Iâl, built by Owain Gwynedd in 1148, of which not a fragment now remains, "
   "except some traces of the rampart and fosse that surrounded it. On the summit of a rocky knoll, near "
   "Tommen-y-Rhodwydd, is a spring dedicated to St. Garmon; the water is said neither to increase nor diminish at any "
   "time, nor has it any visible inlet or outlet.’",
   "Tua milltir a hanner o bentref Llanarmon mae dau dwmpath mawr o waith dyn, ac ar ben yr uchaf safai castell Iâl, a "
   "gododd Owain Gwynedd yn 1148; nid oes dim ohono’n aros ond olion y rhagfur a’r ffos o’i gwmpas. Ar ben bryncyn "
   "creigiog ger Tomen y Rhodwydd mae ffynnon wedi’i chysegru i Garmon; dywedir na chynydda ac na leihâ ei dŵr byth, "
   "ac nid oes iddi fynedfa nac allfa weladwy.",
   _BHO + "pp473-478")

_s("cb38-lewis-llandegla", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llandegla, pp. 511–524", *_LEWIS,
   "Llandegla, a parish in the union of Ruthin, hundred of Yale, county of Denbigh, 6 miles south-east of Ruthin, with "
   "417 inhabitants; named from the dedication of its church to St Tecla, under whose care the waters of a spring near "
   "by were long held to cure the falling sickness, ‘Clwyv Tecla’; the patient washed in the well, made an offering of "
   "fourpence and, after ceremonies never begun till after sunset, passed the night in the chancel of the church; the "
   "village is pleasantly situated on the river Alyn; fairs, chiefly for black cattle, were held five times a year.",
   "Llandegla, plwyf yn undeb Rhuthun, cantref Iâl, Sir Ddinbych, 6 milltir i’r de-ddwyrain o Ruthun, â 417 o "
   "drigolion; fe’i henwyd ar ôl cysegru ei eglwys i Degla, y credid dan ei nawdd hi fod dyfroedd ffynnon gerllaw yn "
   "gwella’r haint digwydd, ‘Clwyf Tegla’; ymolchai’r claf yn y ffynnon, offrymu pedair ceiniog ac, wedi defodau na "
   "ddechreuid cyn machlud haul, treulio’r nos yng nghangell yr eglwys; saif y pentref yn hyfryd ar afon Alun; cynhelid "
   "ffeiriau, gwartheg duon yn bennaf, bum gwaith y flwyddyn.",
   _BHO + "pp511-524")

_s("cb38-cpat-llandegla", "Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys",
   "Historic Settlement Survey, Denbighshire (2014): Llandegla",
   "Clwyd-Powys Archaeological Trust (2014); archive of Heneb, the Trust for Welsh Archaeology",
   "Ymddiriedolaeth Archaeolegol Clwyd-Powys (2014); archif Heneb, Ymddiriedolaeth Archaeoleg Cymru",
   "Llandegla lies on the eastern slopes of the Clwydians in the upper valley of the River Alyn, with the church on its "
   "eastern bank; the church of Tegla appears as landeglan in 1277-8, Llanddegla in 1284 and Landegla in 1291; in the "
   "13th century Llandegla was little more than a chapelry dependent on the former mother church at Llangollen, and as "
   "such belonged to the Abbey of Valle Crucis; John Leland in the 1530s named it, after Llanarmon, the most famous of "
   "the parishes of Iâl; St Tecla’s Well (Ffynnon Degla), about 200m south-west of the church, was frequented for a "
   "cure for ‘Tegla’s malady’, epilepsy, into the 19th century.",
   "Saif Llandegla ar lethrau dwyreiniol Bryniau Clwyd yn nyffryn uchaf afon Alun, a’r eglwys ar ei glan ddwyreiniol; "
   "ceir eglwys Tegla fel landeglan yn 1277-8, Llanddegla yn 1284 a Landegla yn 1291; yn y 13eg ganrif nid oedd "
   "Llandegla fawr mwy na chapelaeth dan yr hen fam-eglwys yn Llangollen, ac felly’n eiddo i Abaty Glyn y Groes; enwodd "
   "John Leland yn y 1530au hi, ar ôl Llanarmon, yn enwocaf o blwyfi Iâl; cyrchid Ffynnon Degla, tua 200m i’r "
   "de-orllewin o’r eglwys, am wellhad o ‘Glwyf Tegla’, yr epilepsi, hyd y 19eg ganrif.",
   "https://heneb.org.uk/archive/cpat/ycom/denbigh/llandegla.pdf")


LONG["tomen-y-rhodwydd"] = _page([
    ("Tomen y Rhodwydd is the castle that Owain Gwynedd raised in Iâl in 1149: a great motte and bailey of earth at the head of the Nant y Garth Pass, south-west of the village of Llandegla, set to hold the way from Dyffryn Clwyd into the uplands of Powys.[[cite:cb38-cadw-rhodwydd,b3f-lloyd-1150]] Eight years later, in 1157, Iorwerth Goch son of Maredudd came back to the castle of Iâl and burned it, and Powys had its land of Iâl again.[[cite:cb38-brut-rhodwydd,pm-madogm-dwb]] Nothing of its buildings remains, but the mound, the bailey and their ditches still stand almost whole, and Cadw protects them as a monument of national importance.[[cite:cb38-pennant-rhodwydd,cb38-cadw-rhodwydd]]",
     "Tomen y Rhodwydd yw’r castell a gododd Owain Gwynedd yn Iâl yn 1149: mwnt a beili mawr o bridd ym mhen Bwlch Nant y Garth, i’r de-orllewin o bentref Llandegla, i ddal y ffordd o Ddyffryn Clwyd i ucheldir Powys.[[cite:cb38-cadw-rhodwydd,b3f-lloyd-1150]] Wyth mlynedd yn ddiweddarach, yn 1157, daeth Iorwerth Goch fab Maredudd yn ôl i gastell Iâl a’i losgi, a chafodd Powys ei thir yn Iâl yn ôl.[[cite:cb38-brut-rhodwydd,pm-madogm-dwb]] Nid oes dim o’i adeiladau’n aros, ond mae’r domen, y beili a’u ffosydd yn sefyll bron yn gyfan o hyd, ac mae Cadw yn eu gwarchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cb38-pennant-rhodwydd,cb38-cadw-rhodwydd]]"),
    ("|| Stands | At the head of the Nant y Garth Pass, south-west of Llandegla, Denbighshire[[cite:cb38-cadw-rhodwydd]]",
     "|| Saif | Ym mhen Bwlch Nant y Garth, i’r de-orllewin o Landegla, Sir Ddinbych[[cite:cb38-cadw-rhodwydd]]"),
    ("|| Kind | A motte and bailey, with a ditch and a continuous counterscarp round both[[cite:cb38-cadw-rhodwydd]]",
     "|| Math | Mwnt a beili, â ffos a gwrthglawdd di-dor o gylch y ddau[[cite:cb38-cadw-rhodwydd]]"),
    ("|| Size | Motte 38 to 42 metres across and up to 7.8 metres high; bailey about 57 by 46 metres[[cite:cb38-cadw-rhodwydd]]",
     "|| Maint | Y mwnt 38 i 42 metr ar draws a hyd at 7.8 metr o uchder; y beili tua 57 wrth 46 metr[[cite:cb38-cadw-rhodwydd]]"),
    ("|| Recorded | Built by Owain Gwynedd in 1149; burned by Iorwerth Goch in 1157[[cite:cb38-brut-rhodwydd,cb38-lloyd-rhodwydd]]",
     "|| Cofnodwyd | Codwyd gan Owain Gwynedd yn 1149; llosgwyd gan Iorwerth Goch yn 1157[[cite:cb38-brut-rhodwydd,cb38-lloyd-rhodwydd]]"),
    ("|| Protected | A scheduled monument (Cadw DE018)[[cite:cb38-cadw-rhodwydd]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw DE018)[[cite:cb38-cadw-rhodwydd]]"),
    ("## Owain Gwynedd Comes into Iâl",
     "## Owain Gwynedd yn Dod i Iâl"),
    ("The commote of Iâl was a long strip of upland, taking in the western side of the valley of the Alun and running south to the Dee at the gorges of Llangollen, and it was counted the heart of northern Powys.[[cite:cf-pfad-lloyd-ch8]] In the middle of the twelfth century Owain Gwynedd, son of Gruffudd ap Cynan and king of Gwynedd since 1137, was carrying his borders east towards the Dee. In 1146 his men took the castle of Mold, which had stood against many attacks before, and the news lifted Owain out of his grief at the death of his son Rhun.[[cite:b3f-brut-1146,g04-dwb-owaingwynedd]] With Mold and the valley of the Alun in his hands, the way into Iâl lay open.[[cite:cb38-lloyd-rhodwydd]]",
     "Llain hir o ucheldir oedd cwmwd Iâl, yn cynnwys ochr orllewinol dyffryn Alun ac yn ymestyn tua’r de at Ddyfrdwy wrth geunentydd Llangollen, ac fe’i cyfrifid yn galon gogledd Powys.[[cite:cf-pfad-lloyd-ch8]] Yng nghanol y ddeuddegfed ganrif roedd Owain Gwynedd, mab Gruffudd ap Cynan a brenin Gwynedd er 1137, yn gwthio ei ffiniau tua’r dwyrain at Ddyfrdwy. Yn 1146 cipiodd ei wŷr gastell yr Wyddgrug, a safasai yn erbyn llawer ymosodiad cyn hynny, a chododd y newydd Owain o’i alar am farw ei fab Rhun.[[cite:b3f-brut-1146,g04-dwb-owaingwynedd]] Gyda’r Wyddgrug a dyffryn Alun yn ei ddwylo, roedd y ffordd i Iâl yn agored.[[cite:cb38-lloyd-rhodwydd]]"),
    ("In 1149 Owain built a castle at Buddugre, inside the borders of Iâl, where it commanded the pass from Dyffryn Clwyd. The Brut gives it one line: ‘Owain, son of Gruffudd, son of Cynan, built a castle in Yale’.[[cite:cb38-brut-rhodwydd,b3f-lloyd-1150]] J. E. Lloyd, following David Powel and Thomas Pennant, identified it as the well-known Castell or Tomen y Rhodwydd, in the township of Bodigre’r Iarll and the parish of Llanarmon, and the Dictionary of Welsh Biography records that Owain took Tegeingl and Iâl that year.[[cite:cb38-lloyd-rhodwydd,g04-dwb-owaingwynedd]] The new castle roused Madog ap Maredudd, the last king of all Powys, whose chief care from 1149 to 1157 was to defend his kingdom against Owain. Madog and Ranulf, earl of Chester, came against Owain at Coleshill in 1150, and Owain won the day and made sure of Iâl.[[cite:pm-madogm-dwb,b3f-lloyd-1150]]",
     "Yn 1149 cododd Owain gastell ym Muddugre, o fewn ffiniau Iâl, lle rheolai’r bwlch o Ddyffryn Clwyd. Un llinell a rydd y Brut iddo: ‘y dadeilawd Owein uab Grufud ab Kynan gastell yn Ial’.[[cite:cb38-brut-rhodwydd,b3f-lloyd-1150]] Gan ddilyn David Powel a Thomas Pennant, uniaethodd J. E. Lloyd ef â Chastell neu Domen y Rhodwydd adnabyddus, yn nhrefgordd Bodigre’r Iarll ym mhlwyf Llanarmon, ac mae’r Bywgraffiadur yn cofnodi i Owain gipio Tegeingl ac Iâl y flwyddyn honno.[[cite:cb38-lloyd-rhodwydd,g04-dwb-owaingwynedd]] Cynhyrfodd y castell newydd Fadog ap Maredudd, brenin olaf Powys gyfan, a’i brif ofal o 1149 hyd 1157 oedd amddiffyn ei deyrnas rhag Owain. Daeth Madog a Ranulf, iarll Caer, yn erbyn Owain yng Nghynsyllt yn 1150, ac Owain a enillodd y dydd a sicrhau Iâl.[[cite:pm-madogm-dwb,b3f-lloyd-1150]]"),
    ("## The Castle at the Head of the Pass",
     "## Y Castell ym Mhen y Bwlch"),
    ("The castle was built to watch the pass of Nant y Garth. Its ditched motte lies on the north-east side, between 38 and 42 metres across and between 4.9 and 7.8 metres high. Beside it is a crescent-shaped bailey about 57 metres from east to west and 46 metres wide, closed by a bank and ditch, and a continuous counterscarp runs round both motte and bailey.[[cite:cb38-cadw-rhodwydd]] The land of Buddugre around it was later divided between the lord of the commote and the monks of Valle Crucis, and the two halves kept the names Bodigre’r Iarll, for the earl, and Bodigre’r Abad, for the abbot.[[cite:cb38-lloyd-rhodwydd]] Close by stood Hafod yr Abad, a country seat of the abbots of Valle Crucis.[[cite:cb38-pennant-rhodwydd]]",
     "Codwyd y castell i wylio bwlch Nant y Garth. Mae ei fwnt ffosedig ar yr ochr ogledd-ddwyreiniol, rhwng 38 a 42 metr ar draws a rhwng 4.9 a 7.8 metr o uchder. Wrth ei ymyl mae beili ar ffurf cilgant, tua 57 metr o’r dwyrain i’r gorllewin a 46 metr o led, wedi’i gau â chlawdd a ffos, ac mae gwrthglawdd di-dor yn rhedeg o gylch y mwnt a’r beili.[[cite:cb38-cadw-rhodwydd]] Rhannwyd tir Buddugre o’i gwmpas wedyn rhwng arglwydd y cwmwd a mynaich Glyn y Groes, a chadwodd y ddau hanner yr enwau Bodigre’r Iarll, ar ôl yr iarll, a Bodigre’r Abad, ar ôl yr abad.[[cite:cb38-lloyd-rhodwydd]] Gerllaw safai Hafod yr Abad, un o dai gwledig abadau Glyn y Groes.[[cite:cb38-pennant-rhodwydd]]"),
    ("Thomas Pennant found the mound close to the roadside and wrote that it was ‘once a fortress known by the name of the castle of Yale’. He described ‘a vast artificial mount, with another still loftier near one end, the keep of the place’, the two ‘surrounded with a great foss and rampart’ and reached by a single entrance. Nothing of the buildings on top remained, and he judged that they had been of wood. Many Welsh castles whose names are kept in history had vanished in the same way, he explained, because they were built of timber and destroyed by fire.[[cite:cb38-pennant-rhodwydd]] In 1849 Samuel Lewis also set the castle of Iâl on the loftier of two great mounds, with traces of its rampart and fosse still to be seen around it.[[cite:cb38-lewis-rhodwydd]]",
     "Cafodd Thomas Pennant y domen ar fin y ffordd, ac ysgrifennodd mai caer a elwid gynt yn gastell Iâl ydoedd. Disgrifiodd dwmpath mawr o waith dyn, ac un uwch fyth ger un pen, sef gorthwr y lle, a’r ddau â ffos a rhagfur mawr o’u cwmpas ac un fynedfa yn unig. Nid oedd dim o’r adeiladau ar eu pen yn aros, a barnodd mai o bren y’u codwyd. Diflannodd llawer o gestyll Cymru a gofir mewn hanes yn yr un modd, eglurodd, am mai o goed y’u gwnaed ac i dân eu difa.[[cite:cb38-pennant-rhodwydd]] Yn 1849 gosododd Samuel Lewis hefyd gastell Iâl ar yr uchaf o ddau dwmpath mawr, ac olion ei ragfur a’i ffos i’w gweld o’i gwmpas o hyd.[[cite:cb38-lewis-rhodwydd]]"),
    ("## Iorwerth Goch and the Burning of 1157",
     "## Iorwerth Goch a Llosgi 1157"),
    ("In 1157 Henry II brought a great army against Owain Gwynedd, and Madog ap Maredudd and his brother Iorwerth the Red stood with the king.[[cite:pt1223f-lloyd-iorwerth]] Owain held his ground at Basingwerk, and his sons Dafydd and Cynan caught the king in the wood of Cennadlog, where, the Brut says, ‘after having many of his men killed’ he ‘scarcely escaped into the champaign land again’. The king’s fleet landed on Môn and was beaten by the men of the island. King and prince then made peace, Cadwaladr had his lands restored, and the king went home to England.[[cite:ch2-brut-1156]] By the terms of that peace Owain gave up his new lands between the Clwyd and the Dee.[[cite:cb38-lloyd-rhodwydd]]",
     "Yn 1157 daeth Harri II â byddin fawr yn erbyn Owain Gwynedd, a safodd Madog ap Maredudd a’i frawd Iorwerth Goch gyda’r brenin.[[cite:pt1223f-lloyd-iorwerth]] Daliodd Owain ei dir yn Ninas Basing, a daliodd ei feibion Dafydd a Chynan y brenin yng nghoed Cennadlog, lle, medd y Brut, wedi colli llawer o’i wŷr, prin y dihangodd yn ôl i’r tir agored. Glaniodd llynges y brenin ym Môn a’i threchu gan wŷr yr ynys. Yna gwnaeth brenin a thywysog heddwch, cafodd Cadwaladr ei diroedd yn ôl, ac aeth y brenin adref i Loegr.[[cite:ch2-brut-1156]] Dan amodau’r heddwch hwnnw ildiodd Owain ei diroedd newydd rhwng Clwyd a Dyfrdwy.[[cite:cb38-lloyd-rhodwydd]]"),
    ("Then the Brut closes the year with a single sentence: ‘Then Iorwerth the Red, son of Maredudd, returned to the castle of Yale, and burned it’, in the Welsh of the Red Book ‘Ac yna yd ymchoelawd Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.[[cite:cb38-brut-rhodwydd]] Lloyd wrote that the castle had been built ‘in token of the ascendancy of Gwynedd’, and Pennant, who dated its building to about 1148, called it a ‘short-lived castelet’ burnt nine years after it was raised.[[cite:cb38-lloyd-rhodwydd,cb38-pennant-rhodwydd]] Iorwerth was a son of Maredudd ap Bleddyn and a brother of Madog; the Dream of Rhonabwy makes him Madog’s penteulu, the captain of his guard. The Dictionary of Welsh Biography records that Madog won back his lands in Iâl that same year.[[cite:pt1223f-lloyd-iorwerth,pm-madogm-dwb]]",
     "Yna mae’r Brut yn cloi’r flwyddyn ag un frawddeg: ‘Ac yna yd ymchoelawd Iorwoerth Goch uab Maredud y gastell Ial ac y llosges’.[[cite:cb38-brut-rhodwydd]] Ysgrifennodd Lloyd i’r castell gael ei godi yn arwydd o oruchafiaeth Gwynedd, a galwodd Pennant, a ddyddiai ei godi i tua 1148, ef yn gaer fer ei hoes a losgwyd naw mlynedd wedi ei chodi.[[cite:cb38-lloyd-rhodwydd,cb38-pennant-rhodwydd]] Roedd Iorwerth yn fab i Faredudd ap Bleddyn ac yn frawd i Fadog; mae Breuddwyd Rhonabwy yn ei wneud yn benteulu i Fadog, capten ei osgordd. Mae’r Bywgraffiadur yn cofnodi i Fadog ennill ei diroedd yn Iâl yn ôl yr un flwyddyn.[[cite:pt1223f-lloyd-iorwerth,pm-madogm-dwb]]"),
    ("The strife between Gwynedd and Powys gave way before the next great danger. Madog died in 1160, and Powys was shared between Owain Cyfeiliog, Iorwerth Goch and Madog’s sons, never again to be ruled by one prince.[[cite:cf-pfad-lloyd-madog]] Iâl passed with Maelor to Madog’s son Gruffudd, who was ruler of Maelor and Iâl at the Council of Oxford in 1177.[[cite:srs-lloyd-mochnant]] In 1165, when Henry II came against Wales again, Owain Gwynedd, the Lord Rhys, Owain Cyfeiliog, Iorwerth the Red and the sons of Madog all came together and, in the words of the Brut, ‘together, united and undaunted, they came into Edeyrnion, and encamped at Corwen’.[[cite:g81-brut-corwen]]",
     "Ciliodd yr ymryson rhwng Gwynedd a Phowys o flaen y perygl mawr nesaf. Bu farw Madog yn 1160, a rhannwyd Powys rhwng Owain Cyfeiliog, Iorwerth Goch a meibion Madog, ac ni reolwyd hi gan un tywysog byth wedyn.[[cite:cf-pfad-lloyd-madog]] Aeth Iâl gyda Maelor i Ruffudd fab Madog, a oedd yn rheolwr Maelor ac Iâl yng Nghyngor Rhydychen yn 1177.[[cite:srs-lloyd-mochnant]] Yn 1165, pan ddaeth Harri II yn erbyn Cymru eto, daeth Owain Gwynedd, yr Arglwydd Rhys, Owain Cyfeiliog, Iorwerth Goch a meibion Madog ynghyd, ac yng ngeiriau’r Brut, ‘ygyt yn gyfun diergrynedic y doethant hyt Yneideirnawn, a phebyllu a wnaethant Yghoruaen’.[[cite:g81-brut-corwen]]"),
    ("## The Mound Remembered",
     "## Cofio’r Domen"),
    ("Later writers kept the place in mind. In John Leland’s day, in the sixteenth century, the mound served as a sheepfold; he knew it as Castell Cefn Du and had heard that it belonged to Owain Glyndŵr, which Lloyd took for a popular slip for Owain Gwynedd.[[cite:cb38-lloyd-rhodwydd]] On 29 December 1693 John Lloyd of Ruthin wrote to Edward Lhuyd at the Ashmolean Museum in Oxford and sent him a drawing of ‘Castell yr Hudwydd or Tomen Rhydwydd’, made, as he said, while ‘writing on the top of it’. His guide called the place Castell Roderick, and a field close by was named Acre’r Rhydwydh, in the township of Bodigre’r Yarll.[[cite:cb38-lhwyd-rhodwydd]]",
     "Cadwodd awduron diweddarach y lle mewn cof. Yn nydd John Leland, yn yr unfed ganrif ar bymtheg, gorlan ddefaid oedd y domen; adwaenai ef hi fel Castell Cefn Du a chlywsai ei bod yn eiddo i Owain Glyndŵr, a barnodd Lloyd mai llithriad poblogaidd am Owain Gwynedd oedd hynny.[[cite:cb38-lloyd-rhodwydd]] Ar 29 Rhagfyr 1693 ysgrifennodd John Lloyd o Ruthun at Edward Lhuyd yn Amgueddfa Ashmole yn Rhydychen ac anfon iddo lun o ‘Gastell yr Hudwydd neu Domen Rhydwydd’, a dynnwyd, meddai, wrth ysgrifennu ar ei phen. Castell Roderick oedd enw ei dywysydd ar y lle, a gelwid cae gerllaw yn Acre’r Rhydwydh, yn nhrefgordd Bodigre’r Yarll.[[cite:cb38-lhwyd-rhodwydd]]"),
    ("John Lloyd measured what he saw. The great ditch round the highest mound was 16 or 17 yards from bottom to top, ‘as steep as earth and rubbish can stand’, and its summit was round and 20 yards across. The entrance was at the east end, 6 or 7 yards broad, with about as many rising steps, and from the upper mound the ground fell 12 yards to the lower enclosure, about 50 yards across. Nearby his guide showed him Mynydd Deuwydd, ‘the boundary betwene Yale and Dyffrin Clwyd’, and a little further on he called at Cwrt yr Abad, the court of the abbot of Valle Crucis, in Bodigre’r Abad.[[cite:cb38-lhwyd-rhodwydd]]",
     "Mesurodd John Lloyd yr hyn a welodd. Roedd y ffos fawr o gylch y domen uchaf yn 16 neu 17 llath o’r gwaelod i’r brig, mor serth ag y gall pridd a rwbel sefyll, a’i phen yn grwn ac yn 20 llath ar draws. Roedd y fynedfa ar y pen dwyreiniol, 6 neu 7 llath o led, â thua chynifer o risiau’n codi, ac o’r domen uchaf disgynnai’r tir 12 llath i’r llawr isaf, tua 50 llath ar draws. Gerllaw dangosodd ei dywysydd iddo Fynydd Deuwydd, y ffin rhwng Iâl a Dyffryn Clwyd, ac ychydig ymhellach galwodd yng Nghwrt yr Abad, llys abad Glyn y Groes, ym Modigre’r Abad.[[cite:cb38-lhwyd-rhodwydd]]"),
    ("## Garmon, Tegla and the Commote of Iâl",
     "## Garmon, Tegla a Chwmwd Iâl"),
    ("The mound stands in a countryside of saints and fairs. On a rocky knoll near Tomen y Rhodwydd is Ffynnon Armon, the well of St Garmon, whose water was said never to rise or fall and to have no inlet or outlet that anyone could see.[[cite:cb38-lewis-rhodwydd,f15c-lbs-garmon]] From the mound Pennant crossed the country for about two miles to Llandegla, ‘noted for its vast fairs for black cattle’, where the church is dedicated to Tegla. Her well, a little way from the church, was long held to cure Clwyf Tegla, the falling sickness, and the sick who came to it began their rites after sunset and spent the night in the church.[[cite:cb38-pennant-rhodwydd,cb38-lewis-llandegla]] In the thirteenth century Llandegla was a chapelry of the mother church of Llangollen and belonged to Valle Crucis, and John Leland counted it the most famous parish of Iâl after Llanarmon.[[cite:cb38-cpat-llandegla]]",
     "Saif y domen mewn bro o saint a ffeiriau. Ar fryncyn creigiog ger Tomen y Rhodwydd mae Ffynnon Armon, ffynnon Sant Garmon, y dywedid na chodai ac na ostyngai ei dŵr byth ac nad oedd iddi fynedfa nac allfa y gallai neb ei gweld.[[cite:cb38-lewis-rhodwydd,f15c-lbs-garmon]] O’r domen croesodd Pennant y wlad am tua dwy filltir i Landegla, a oedd yn enwog am ei ffeiriau mawr gwartheg duon, lle cysegrwyd yr eglwys i Degla. Credid ers tro fod ei ffynnon, ychydig o ffordd o’r eglwys, yn gwella Clwyf Tegla, yr haint digwydd, a byddai’r cleifion a ddeuai ati yn dechrau eu defodau wedi machlud haul ac yn treulio’r nos yn yr eglwys.[[cite:cb38-pennant-rhodwydd,cb38-lewis-llandegla]] Yn y drydedd ganrif ar ddeg capelaeth dan fam-eglwys Llangollen oedd Llandegla, yn eiddo i Lyn y Groes, a chyfrifai John Leland hi yn blwyf enwocaf Iâl ar ôl Llanarmon.[[cite:cb38-cpat-llandegla]]"),
    ("Another castle mound of the commote, Tomen y Faerdre, rises on the bank of the Alun near Llanarmon-yn-Iâl, a vast artificial mount that Pennant described as once the site of a castelet.[[cite:cb38-pennant-rhodwydd]] Tomen y Rhodwydd itself stands today much as John Lloyd drew it, its motte, bailey, ditches and counterscarp still whole at the head of the pass. Cadw counts it of national importance for what it can add to knowledge of medieval defence, an important relic of the wider medieval landscape with a strong likelihood of structural evidence and undisturbed layers beneath the turf.[[cite:cb38-lhwyd-rhodwydd,cb38-cadw-rhodwydd]] It marks the years when Owain Gwynedd carried Gwynedd to the edge of the Dee, and Powys, under Madog and Iorwerth, won Iâl back.[[cite:g04-dwb-owaingwynedd,pm-madogm-dwb]]",
     "Mae tomen gastell arall yn y cwmwd, Tomen y Faerdre, yn codi ar lan afon Alun ger Llanarmon-yn-Iâl, twmpath mawr o waith dyn a ddisgrifiodd Pennant fel safle caer fechan gynt.[[cite:cb38-pennant-rhodwydd]] Saif Tomen y Rhodwydd ei hun heddiw fwy neu lai fel y’i lluniodd John Lloyd, a’i mwnt, ei beili, ei ffosydd a’i gwrthglawdd yn gyfan o hyd ym mhen y bwlch. Mae Cadw yn ei chyfrif o bwysigrwydd cenedlaethol am yr hyn y gall ei ychwanegu at ein gwybodaeth am amddiffyn yn yr Oesoedd Canol, yn grair pwysig o’r tirlun canoloesol ehangach, ac yn debygol iawn o gadw tystiolaeth o adeiladau a haenau cyfan dan y dywarchen.[[cite:cb38-lhwyd-rhodwydd,cb38-cadw-rhodwydd]] Mae’n nodi’r blynyddoedd pan ddygodd Owain Gwynedd Wynedd hyd at fin Dyfrdwy, a phan enillodd Powys, dan Fadog ac Iorwerth, Iâl yn ôl.[[cite:g04-dwb-owaingwynedd,pm-madogm-dwb]]"),
    ("## More to Read",
     "## Darllen Pellach"),
    ("-> battle-ial-castle-burned.html | Iâl castle burned, 1157",
     "-> battle-ial-castle-burned.html | Llosgi castell Iâl, 1157"),
    ("-> battle-coleshill-cynsyllt.html | Coleshill (Cynsyllt), 1150",
     "-> battle-coleshill-cynsyllt.html | Cynsyllt, 1150"),
    ("-> battle-mold-castle-taken.html | Mold Castle taken, 1146",
     "-> battle-mold-castle-taken.html | Cipio Castell yr Wyddgrug, 1146"),
    ("-> person-owain-gwynedd.html | Owain Gwynedd",
     "-> person-owain-gwynedd.html | Owain Gwynedd"),
    ("-> person-madog-ap-maredudd.html | Madog ap Maredudd",
     "-> person-madog-ap-maredudd.html | Madog ap Maredudd"),
    ("-> text-cynddelw-marwnad-iorwerth-goch.html | Cynddelw’s elegy for Iorwerth Goch",
     "-> text-cynddelw-marwnad-iorwerth-goch.html | Marwnad Iorwerth Goch gan Gynddelw"),
    ("-> place-tomen-y-faerdre.html | Tomen y Faerdre",
     "-> place-tomen-y-faerdre.html | Tomen y Faerdre"),
    ("-> place-cantref-powys-fadog.html | Powys Fadog",
     "-> place-cantref-powys-fadog.html | Powys Fadog"),
    ("-> place-southern-royal-seats.html | Royal seats of Powys and Deheubarth",
     "-> place-southern-royal-seats.html | Llysoedd brenhinol Powys a Deheubarth"),
    ("-> place-vallecrucis.html | Valle Crucis Abbey",
     "-> place-vallecrucis.html | Abaty Glyn y Groes"),
    ("-> person-tegla.html | Tegla",
     "-> person-tegla.html | Tegla"),
    ("-> person-garmon.html | Garmon",
     "-> person-garmon.html | Garmon"),
])

_PLACE_1 = ("tomen-y-rhodwydd", "Tomen y Rhodwydd", "Tomen y Rhodwydd", "medieval", 53.0554, -3.2295, "1149", "castle", "",
         "The motte and bailey at the head of the Nant y Garth Pass near Llandegla, raised by Owain Gwynedd in Iâl in 1149 and burned by Iorwerth Goch of Powys in 1157.",
         "Y mwnt a beili ym mhen Bwlch Nant y Garth ger Llandegla, a godwyd gan Owain Gwynedd yn Iâl yn 1149 ac a losgwyd gan Iorwerth Goch o Bowys yn 1157.")

_PHOTO_1 = {"tomen-y-rhodwydd": ("Castell y Rhodwydd - geograph.org.uk - 127753.jpg",
                              "Tomen y Rhodwydd, the motte and bailey Owain Gwynedd raised in Iâl in 1149 to hold the pass from the Vale of Clwyd",
                              "Tomen y Rhodwydd, y mwnt a beili a gododd Owain Gwynedd yn Iâl yn 1149 i ddal y bwlch o Ddyffryn Clwyd",
                              "Eirian Evans, CC BY-SA 2.0")}


# ---------- tomen-yr-allt ----------
# ---------- Tomen yr Allt (fragment for src/place_long_castle_b38.py; uses the b36 helpers _s, _page, _AO, _BHO, _SAM,
# _CADW, _LLOYD, _LLOYD2_URL). New place "tomen-yr-allt". No place, LONG, GROW or ADD entry existed before (grep
# 'tomen-yr-allt' in src/ found nothing; the castle is Q19828409 in castles_data.json), so nothing old was taken out.
# New sources, prefix cb38-, each opened and read on 1 January 2027: Cadw scheduled-monument full report MG027 (record
# 3534); RCAHMW, Inventory of the County of Montgomery (1911), nos. 483-487 and 495 (pp. 95-97); Robert Williams, 'A
# History of the Parish of Llanfyllin', Montgomeryshire Collections vol. 3 (1870), pp. 51-52, 58-60, 65-66; J. E. Lloyd,
# A History of Wales (1911), vol. 2, pp. 716-720 with n. 22; Brut y Tywysogion (Williams ab Ithel, 1860), pp. 340-343.
# Older keys reused for what their notes say: cb37-cadw-allt, cb37-cadw-myllin, cb37-rcm-frochas, cb37-williams-tomen,
# cb37-lloyd-mochnant, cf-mech-lloyd-ch8, cf-mech-lloyd-v2, cf-mech-brut, cf-mech-dwb-owain, cf-mech-lewis-llanfyllin,
# cf-pwen-dwb-gruff, cf-arwy-dwb-llywelyn.
# Not found from the cloud: Coflein (403); Commons API rate-limited (429), so the picture is one already on the site.
# Left out: Robert Williams's reading of the tomenau as refuges for cattle raiders, and the rhyme he printed with it
# (belittling, and his surmise only); the Royal Commission's 'somewhat fanciful' verdict on his engraving; the acreage
# of Bodyddon township (the table in the scan is garbled); the date on the Abernaint gable (garbled in the scan); the
# reign of the Llanfyllin charter (Lewis says Edward I, Williams Edward II, so no reign is given).

_MC38 = ("Robert Williams, Collections Historical and Archaeological relating to Montgomeryshire, vol. 3 (London: "
         "Powys-land Club, 1870); Internet Archive",
         "Robert Williams, Collections Historical and Archaeological relating to Montgomeryshire, cyf. 3 (Llundain: "
         "Clwb Powys-land, 1870); Internet Archive")
_RCM38 = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1911); "
          "Internet Archive",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1911); Internet Archive")

_s("cb38-cadw-allt-myllin", "Cadw", "Cadw", "Tomen yr Allt Castle Mound: scheduled monument MG027, full report", *_CADW,
   "Reference MG027, ‘Tomen yr Allt Castle Mound’; Powys, community of Llanfyllin; easting 312670, northing 321118; "
   "Defence, motte, medieval. ‘The monument comprises the remains of a motte and ditch, dating to the medieval period "
   "(c. 1066–1540 AD).’ Of national importance for its potential to enhance knowledge of medieval defensive practices; "
   "well preserved and an important relic of the medieval landscape; it retains significant archaeological potential, "
   "with a strong probability of both structural evidence and intact associated deposits. Set beside the grid reference "
   "of St Myllin’s Church, Llanfyllin (Cadw listed building 8590: 314177, 319566), this puts the mound about 2,165 "
   "metres, some one and a third miles, north-west of the church.",
   "Cyfeirnod MG027, ‘Tomen yr Allt Castle Mound’; Powys, cymuned Llanfyllin; dwyreiniad 312670, gogleddiad 321118; "
   "amddiffynnol, mwnt, canoloesol. Olion mwnt a ffos o’r cyfnod canoloesol (tua 1066–1540 OC). O bwysigrwydd "
   "cenedlaethol am ei botensial i ehangu ein gwybodaeth am ddulliau amddiffyn canoloesol; wedi’i gadw’n dda ac yn "
   "grair pwysig o’r dirwedd ganoloesol; mae iddo botensial archaeolegol mawr, gyda thebygolrwydd cryf o dystiolaeth "
   "adeileddol a dyddodion cysylltiedig cyfan. O’i osod wrth gyfeirnod grid Eglwys Sant Myllin, Llanfyllin (adeilad "
   "rhestredig 8590 Cadw: 314177, 319566), mae hyn yn rhoi’r domen tua milltir a thraean i’r gogledd-orllewin o’r "
   "eglwys.",
   _SAM + "3534")

_s("cb38-rcm-allt", "RCAHMW, Montgomery (1911)", "CBHC, Trefaldwyn (1911)",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire: I. County of Montgomery, parish of Llanfyllin, "
   "nos. 483–487 and 495", *_RCM38,
   "P. 95, no. 483, under ‘Castle mounts, without enclosures’: Domen yr Allt, 6-inch Ordnance sheet Mont. 9 N.E., "
   "lat. 52° 46′ 49″; owner and occupier Mr J. Lomax, Bodfach, Llanfyllin. ‘A fine and perfect mound castle, with deep "
   "fosse. It stands on the highest point of a densely wooded enclosure called Coed yr Allt, about two miles north-west "
   "of the town of Llanfyllin. The height of the mound from the bottom of the fosse is about 60 feet. The counter-scarp "
   "varies in height, with an average of 10 feet. The fosse is between 35 and 40 feet in width at the crest of the "
   "counter-scarp. The slope of the mound is extremely sharp, and the fall of the hill is almost equally abrupt, except "
   "towards the south. The circumference of the rampart is just 200 yards. It was originally brought up to a narrow "
   "crest, though it has been much trodden down in places. There does not appear to have been any exterior defences, "
   "but the east side is occupied by a cultivated field, and the thick undergrowth effectively hides the other "
   "directions.’ Visited 13 June 1910. An illustration and sectional plan are in Mont. Coll., 1870, iii, 58. No. 484: "
   "Abernaint, a brick farmhouse whose gable faces the high road from Llanrhaeadr-ym-Mochnant to Llanfyllin; the plain "
   "oaken staircase of the earlier house survives. No. 485: Bodfach, ‘the old home of the Kyffin family’, from whom it "
   "passed by marriage to the Prices and so to Bell Lloyd; inscriptions in Cymraeg over the hall door record "
   "the new building added to the old house by Siôn Kyffin in 1661 and its renewal by B. Ll. in 1761. P. 96, no. 487: the parish church of St Myllin; townships of "
   "Camen, Rhiwnachor, Bodyddon, Bodran, Nant Halan, Globwll, Bodfach, Garthgell, Bachie, Brynelltyn, Rhysgog and Town. "
   "P. 97, no. 495: remains of a Roman road are said (Mont. Coll., 1870, iii, 59) to have existed at a place called "
   "‘Street’ in the township of Bodyddon; nothing of them could be gleaned in the parish in 1910.",
   "T. 95, rhif 483, dan ‘Castle mounts, without enclosures’: Domen yr Allt, dalen 6 modfedd yr Arolwg Ordnans Mont. "
   "9 N.E.; perchennog a deiliad Mr J. Lomax, Bodfach, Llanfyllin. Castell mwnt gwych a chyflawn, â ffos ddofn, ar fan "
   "uchaf lloc coediog trwchus o’r enw Coed yr Allt, tua dwy filltir i’r gogledd-orllewin o dref Llanfyllin. Mae’r "
   "twmpath tua 60 troedfedd o uchder o waelod y ffos; mae’r gwrthsgarp yn amrywio, 10 troedfedd ar gyfartaledd; mae’r "
   "ffos rhwng 35 a 40 troedfedd o led ar grib y gwrthsgarp. Mae llethr y twmpath yn serth iawn, a chwymp y bryn bron "
   "mor serth, ond tua’r de. Mae cylchedd y rhagfur yn union 200 llath; fe’i codwyd yn wreiddiol yn grib gul, er iddo "
   "gael ei sathru mewn mannau. Nid ymddengys fod amddiffynfeydd allanol, ond mae cae wedi’i drin ar yr ochr ddwyreiniol "
   "a thyfiant trwchus yn cuddio’r cyfeiriadau eraill. Ymwelwyd 13 Mehefin 1910. Mae darlun a chynllun trawstoriad yn "
   "Mont. Coll., 1870, iii, 58. Rhif 484: Abernaint, ffermdy brics a’i dalcen yn wynebu’r ffordd fawr o "
   "Lanrhaeadr-ym-Mochnant i Lanfyllin; mae grisiau derw plaen y tŷ cynharach wedi goroesi. Rhif 485: Bodfach, hen "
   "gartref teulu Kyffin, a aeth drwy briodas i deulu Price ac felly i Bell Lloyd; mae arysgrifau Cymraeg uwch drws y "
   "neuadd yn cofnodi’r adeilad newydd a ychwanegodd Siôn Kyffin at yr hen dŷ yn 1661 a’i adnewyddu gan B. Ll. yn 1761. T. 96, rhif 487: eglwys blwyf Sant Myllin; "
   "trefgorddau Camen, Rhiwnachor, Bodyddon, Bodran, Nant Halan, Globwll, Bodfach, Garthgell, Bachie, Brynelltyn, "
   "Rhysgog a’r Dref. T. 97, rhif 495: dywedir (Mont. Coll., 1870, iii, 59) fod olion ffordd Rufeinig mewn lle o’r enw "
   "‘Street’ yn nhrefgordd Bodyddon; ni ellid cael dim ohonynt yn y plwyf yn 1910.",
   _AO + "inventoryofancie00roya")

_s("cb38-williams-allt", "Mont. Coll., 3 (1870)", "Mont. Coll., 3 (1870)",
   "Robert Williams, ‘A History of the Parish of Llanfyllin’, pp. 51–52, 58–59, 65–66", *_MC38,
   "By the Rev. Robert Williams, M.A., rector of the parish. Pp. 51–52: the parish takes its name from Myllin, a saint "
   "of the seventh century; tradition places his hall near his well, Ffynnon Myllin, and ‘the well was in the township "
   "of Bodyddon’; the parish is divided into twelve townships, among them ‘Bodyddon — The stag’s abode’. P. 58: ‘There "
   "are several earthworks, or tomenau, not, however, requiring particular notice, with the exception of that called "
   "“Tomen yr Allt,” about one-and-a-half mile from the town on the road to Bala (see engraving). This is a very "
   "perfect one, and amply repays the labour of climbing up to it. It is circular with agger and fosse. The crest of "
   "the former is 205 yards in circumference, and from the bottom of the fosse to the apex of the conical mound is from "
   "16 to 18 yards in perpendicular height. It appears to be one of a series of entrenched camps, extending from the "
   "mouth of the defile by Llansaintffraid, where is the extensive encampment of “y Foel,” up to the hill country.’ "
   "P. 59: in the township of Bodyddon, at a place called the ‘Street’, there are said to be remains of a Roman road, "
   "and in the same division an ancient British encampment and the well called Ffynnon Coed y Llan or Ffynnon Myllin. "
   "P. 65: Abernaint was the residence of a respectable family of the name of Lloyd; bought in 1852 by Thomas Openshaw "
   "of Bury. P. 66: ‘Bodyddon-canol also seems to have been the residence of an Uchelwr in former times’; Lewis Morris "
   "wrote a letter to the then owner of Bodyddon; Pennant on Bodfach: the Kyffins ‘were descended from Einion Evell … "
   "sons of Madoc ap Meredydd ap Bleddyn ap Cynfyn, Prince of Powys, who gave Einion his portion in this country’.",
   "Gan y Parch. Robert Williams, M.A., rheithor y plwyf. Tt. 51–52: daw enw’r plwyf o Fyllin, sant o’r seithfed "
   "ganrif; yn ôl traddodiad safai ei neuadd ger ei ffynnon, Ffynnon Myllin, ac roedd y ffynnon yn nhrefgordd Bodyddon; "
   "rhennir y plwyf yn ddeuddeg trefgordd, yn eu plith ‘Bodyddon — The stag’s abode’. T. 58: mae sawl gwrthglawdd neu "
   "domen yn y plwyf nad oes angen sylw arbennig arnynt, ac eithrio Tomen yr Allt, tua milltir a hanner o’r dref ar y "
   "ffordd i’r Bala; mae’n un gyflawn iawn ac yn talu’n dda am y llafur o’i dringo; mae’n gylchog ag agger a ffos; mae "
   "crib y cyntaf yn 205 llath o gylchedd, ac o waelod y ffos i frig y twmpath conigol mae rhwng 16 a 18 llath o uchder "
   "unionsyth; ymddengys ei bod yn un o gyfres o wersylloedd â ffosydd o geg y bwlch ger Llansanffraid, lle mae gwersyll "
   "mawr ‘y Foel’, i fyny i’r bryniau. T. 59: yn nhrefgordd Bodyddon, mewn lle a elwir y ‘Street’, dywedir bod olion "
   "ffordd Rufeinig, ac yn yr un rhan hen wersyll Brythonig a’r ffynnon a elwir Ffynnon Coed y Llan neu Ffynnon Myllin. "
   "T. 65: Abernaint oedd cartref teulu parchus o’r enw Lloyd; fe’i prynwyd yn 1852 gan Thomas Openshaw o Bury. T. 66: "
   "ymddengys fod Bodyddon-canol hefyd yn gartref i uchelwr gynt; ysgrifennodd Lewis Morris lythyr at berchennog "
   "Bodyddon ar y pryd; Pennant ar Fodfach: disgynnai’r Kyffiniaid o Einion Efell, mab Madog ap Maredudd ap Bleddyn ap "
   "Cynfyn, tywysog Powys, a roddodd i Einion ei gyfran yn y wlad hon.",
   _AO + "collectionshist06unkngoog")

_s("cb38-lloyd-allt", "Lloyd, History of Wales, vol. 2", "Lloyd, History of Wales, cyf. 2",
   "A History of Wales, vol. 2, pp. 716–720 and n. 22", *_LLOYD,
   "Pp. 716–717: the Welshmen of the Four Cantrefs rose against Edward’s officer Geoffrey Langley and summoned the "
   "prince of Gwynedd; Llywelyn, taking Maredudd ap Rhys Gryg with him, crossed the Conwy (about 1 November 1256) ‘and "
   "within one week had extended Gwynedd to its old bounds’. P. 718: at the beginning of December he invaded "
   "Meirionydd, then Ceredigion, giving the lands around Llanbadarn and the cantref of Buellt to Maredudd ab Owain. "
   "P. 719: in Ystrad Tywi Maredudd ap Rhys gained the Great and the Little Cantref; Gwerthrynion was taken from Roger "
   "Mortimer; Llywelyn ‘followed the judicious policy of his grandfather and used his acquisitions to reward his "
   "allies’; in January 1257 he turned to Powys; ‘Gruffydd ap Gwenwynwyn was now made to suffer for his adherence to "
   "the cause of the crown; Llywelyn invaded the valley of the Severn, occupied the country as far as Pool and burnt "
   "the little town which clustered round Gruffydd’s castle at that place’; Gruffudd withdrew beyond the Severn, and "
   "his English allies ‘could do nothing, however, but hold Montgomery’; in February and March the northern army won "
   "the Welsh of Gower, Kidwelly and Carnwyllion to Llywelyn’s obedience. P. 720: Llywelyn returned to Gwynedd before "
   "Easter, ‘and in May won a minor success in Mechain Uwchcoed, where he took the castle of Bodyddon, not far from "
   "Llanfyllin’; at the beginning of June followed the crushing defeat of the English in the valley of the Towy "
   "(Cymerau). N. 22: ‘Bodyddon, locally known as “Bydyfon,” is a township in the parish of Llanfyllin, and within it "
   "is Tomen yr Allt, near Abernaint, which may well be the castle mound.’",
   "Tt. 716–717: cododd Cymry’r Pedwar Cantref yn erbyn swyddog Edward, Geoffrey Langley, a galw ar dywysog Gwynedd; "
   "croesodd Llywelyn, gyda Maredudd ap Rhys Gryg, afon Conwy (tua 1 Tachwedd 1256) ac o fewn wythnos estynnodd "
   "Wynedd i’w hen derfynau. T. 718: ddechrau Rhagfyr aeth i Feirionnydd, yna i Geredigion, gan roi’r tiroedd o "
   "amgylch Llanbadarn a chantref Buellt i Faredudd ab Owain. T. 719: yn Ystrad Tywi cafodd Maredudd ap Rhys y Cantref "
   "Mawr a’r Cantref Bychan; cymerwyd Gwrtheyrnion oddi ar Roger Mortimer; dilynodd Llywelyn bolisi doeth ei daid gan "
   "ddefnyddio’i enillion i wobrwyo ei gynghreiriaid; ym Ionawr 1257 trodd at Bowys; dioddefodd Gruffudd ap Gwenwynwyn "
   "am lynu wrth achos y goron; aeth Llywelyn i ddyffryn Hafren, meddiannu’r wlad hyd y Trallwng a llosgi’r dref fach "
   "o amgylch castell Gruffudd yno; ciliodd Gruffudd dros Hafren, ac ni allai ei gynghreiriaid o Saeson wneud dim ond "
   "dal Trefaldwyn; yn Chwefror a Mawrth enillodd byddin y gogledd Gymry Gŵyr, Cydweli a Charnwyllion i ufudd-dod "
   "Llywelyn. T. 720: dychwelodd Llywelyn i Wynedd cyn y Pasg, ac ym Mai enillodd lwyddiant bychan ym Mechain Uwch "
   "Coed, lle cipiodd gastell Bodyddon, heb fod ymhell o Lanfyllin; ddechrau Mehefin daeth gorchfygiad llethol y "
   "Saeson yn nyffryn Tywi (Cymerau). N. 22: trefgordd ym mhlwyf Llanfyllin yw Bodyddon, ‘Bydyfon’ ar lafar, ac ynddi "
   "mae Tomen yr Allt, ger Abernaint, a allai’n hawdd fod yn domen y castell.",
   _LLOYD2_URL)

_s("cb38-brut-allt", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or the Chronicle of the Princes, years 1255 and 1256, pp. 340–343",
   "John Williams ab Ithel (ed.) (London: Longman, 1860), Rolls Series; Internet Archive",
   "John Williams ab Ithel (gol.) (Llundain: Longman, 1860), Cyfres y Rolls; Internet Archive",
   "Pp. 340–341 (Brut year 1255): after Edward’s visit ‘the nobles of Wales came to Llywelyn, son of Gruffudd, having "
   "been robbed of their liberty, and made captives, and complainingly declared to him that they would rather be killed "
   "in war for their liberty, than suffer themselves to be trodden down by strangers in bondage’; with Maredudd son of "
   "Rhys Gryg he ‘invaded the midland country, and subdued it all before the end of the week’, keeping nothing of the "
   "conquered lands for himself ‘other than fame and reward’. Pp. 342–343 (Brut year 1256): ‘Llywelyn, son of Gruffudd, "
   "and Maredudd, son of Rhys the Hoarse, and Maredudd, son of Owain, accompanied by many other nobles, entered the "
   "territory of Gruffudd, son of Gwenwynwyn, and subdued the whole, except the castle of Trallwng, and part of the "
   "Vale of Severn, with a little of Caereinion; and he destroyed the castle of Bydydon’ (Welsh text: ‘A distryw "
   "awnaeth gastell Bydydon’).",
   "Tt. 340–341 (blwyddyn 1255 y Brut): wedi ymweliad Edward ‘y doeth dylyedogyon Kymry att Lywelyn ab Gruffud wedy y "
   "hyspeilaw oe rydit ae keithiwaw, a menegi idaw yn gwynuanus bot yn well gantunt eu llad yn ryfel dros y rydit, no "
   "godef y sathru gan estronyon drwy geithiwet’; gyda Maredudd ap Rhys Gryg cyrchodd y Berfeddwlad a’i goresgyn oll cyn "
   "pen yr wythnos, heb gadw dim iddo’i hun o’r tiroedd ond clod a gwobr. Tt. 342–343 (blwyddyn 1256 y Brut): ‘y "
   "kyrchawd Llywelyn ab Grufud, a Maredud uab Rys Gryc, a Maredud uab Owein, a llawer o dylyedogyon ereill y gyt ac ef "
   "y gyuoeth Gruffud ab Gwennwynwyn, ac y goresgynnawd oll eithyr castell y Trallwg a rann o dyffryn Hafren ac ychydic "
   "o Gaereinawn. A distryw awnaeth gastell Bydydon’ (orgraff y testun printiedig).",
   _AO + "brutytywysogiono00cara")


LONG["tomen-yr-allt"] = _page([
    ("Tomen yr Allt is a castle mound of the princes of Powys, high in the wood of Coed yr Allt above Abernaint, in the "
     "parish of Llanfyllin. It stands about a mile and a third north-west of St Myllin’s church, in the old commote of "
     "Mechain Uwch Coed, and Cadw protects it as a monument of national importance.[[cite:cb38-cadw-allt-myllin,cb38-rcm-allt]] "
     "J. E. Lloyd, the historian of medieval Wales, pointed to it as the mound of the castle of Bodyddon, which Llywelyn "
     "ap Gruffudd took in May 1257, in the war in which he drove Gruffudd ap Gwenwynwyn out of Southern Powys and "
     "brought the princes of Wales to his side.[[cite:cb38-lloyd-allt,cf-mech-lloyd-v2]] The Royal Commission, which surveyed it in 1910, "
     "called it ‘a fine and perfect mound castle, with deep fosse’, rising about 60 feet from the bottom of its "
     "ditch.[[cite:cb38-rcm-allt]]",
     "Twmpath castell o oes tywysogion Powys yw Tomen yr Allt, yn uchel yng nghoed Coed yr Allt uwchben Abernaint, ym "
     "mhlwyf Llanfyllin. Saif tua milltir a thraean i’r gogledd-orllewin o eglwys Sant Myllin, yn hen gwmwd Mechain Uwch "
     "Coed, ac mae Cadw yn ei warchod fel heneb o bwysigrwydd cenedlaethol.[[cite:cb38-cadw-allt-myllin,cb38-rcm-allt]] "
     "Cyfeiriodd J. E. Lloyd, hanesydd Cymru’r Oesoedd Canol, ato fel twmpath castell Bodyddon, a gipiodd Llywelyn ap "
     "Gruffudd ym Mai 1257, yn y rhyfel pan yrrodd Gruffudd ap Gwenwynwyn o Dde Powys a "
     "dwyn tywysogion Cymru i’w ochr.[[cite:cb38-lloyd-allt,cf-mech-lloyd-v2]] Galwodd y Comisiwn Brenhinol, a’i harchwiliodd yn 1910, y domen yn ‘a "
     "fine and perfect mound castle, with deep fosse’, yn codi tua 60 troedfedd o waelod ei ffos.[[cite:cb38-rcm-allt]]"),
    ("|| Stands | On the highest point of Coed yr Allt, near Abernaint, north-west of Llanfyllin[[cite:cb38-rcm-allt,cb38-cadw-allt-myllin]]",
     "|| Saif | Ar fan uchaf Coed yr Allt, ger Abernaint, i’r gogledd-orllewin o Lanfyllin[[cite:cb38-rcm-allt,cb38-cadw-allt-myllin]]"),
    ("|| Kind | A motte with a deep ditch, about 60 feet high from the bottom of the ditch[[cite:cb38-cadw-allt-myllin,cb38-rcm-allt]]",
     "|| Math | Mwnt â ffos ddofn, tua 60 troedfedd o uchder o waelod y ffos[[cite:cb38-cadw-allt-myllin,cb38-rcm-allt]]"),
    ("|| Taken | The castle of Bodyddon, as Lloyd pointed to it, taken by Llywelyn ap Gruffudd in May 1257[[cite:cb38-lloyd-allt,cb38-brut-allt]]",
     "|| Cipiwyd | Castell Bodyddon, fel y nododd Lloyd, a gipiwyd gan Lywelyn ap Gruffudd ym Mai 1257[[cite:cb38-lloyd-allt,cb38-brut-allt]]"),
    ("|| Commote | Mechain Uwch Coed, in the cantref of Mechain; later Montgomeryshire, now Powys[[cite:cf-mech-lloyd-ch8,cb38-lloyd-allt]]",
     "|| Cwmwd | Mechain Uwch Coed, yng nghantref Mechain; sir Drefaldwyn wedyn, Powys heddiw[[cite:cf-mech-lloyd-ch8,cb38-lloyd-allt]]"),
    ("|| Protected | A scheduled monument (Cadw MG027)[[cite:cb38-cadw-allt-myllin]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw MG027)[[cite:cb38-cadw-allt-myllin]]"),

    ("## Mechain Above the Wood",
     "## Mechain Uwch Coed"),
    ("Mechain was one of the old cantrefi of Powys, the whole valley of the river Cain, bounded on the south by the "
     "Vyrnwy. A great forest stood in its centre and split it into two commotes, Mechain Uwch Coed and Mechain Is Coed, "
     "above and below the wood. Lloyd counted it among the most desirable parts of Powys, with good land for the plough "
     "and no lack of fish and game, and its court, Llys Fechain, stood on the banks of the Cain east of "
     "Llanfyllin.[[cite:cf-mech-lloyd-ch8]] When Madog ap Maredudd, the last prince of all Powys, died in 1160, his lands "
     "were shared out, and Mechain fell to his son Owain Fychan, lord of Mechain, Cynllaith and Mochnant Is "
     "Rhaeadr.[[cite:cf-mech-lloyd-v2,cf-mech-dwb-owain]] Owain Fychan’s line ruled on in Mechain until the end of the "
     "thirteenth century, but their share grew smaller, and by about 1270 only Mechain Is Coed, below the wood, was "
     "left to them.[[cite:cf-mech-dwb-owain,cf-mech-lloyd-v2]]",
     "Roedd Mechain yn un o hen gantrefi Powys, sef dyffryn cyfan afon Cain, â’r Efyrnwy yn ffin iddo ar y de. Safai "
     "fforest fawr yn ei ganol a’i rhannu’n ddau gwmwd, Mechain Uwch Coed a Mechain Is Coed. Cyfrifai Lloyd ef ymhlith "
     "rhannau mwyaf dymunol Powys, gyda thir da i’r aradr a dim prinder pysgod a helwriaeth, a safai ei lys, Llys "
     "Fechain, ar lan Cain i’r dwyrain o Lanfyllin.[[cite:cf-mech-lloyd-ch8]] Pan fu farw Madog ap Maredudd, tywysog "
     "olaf Powys gyfan, yn 1160, rhannwyd ei diroedd, a syrthiodd Mechain i’w fab Owain Fychan, arglwydd Mechain, "
     "Cynllaith a Mochnant Is Rhaeadr.[[cite:cf-mech-lloyd-v2,cf-mech-dwb-owain]] Parhaodd llinach Owain Fychan i reoli "
     "ym Mechain hyd ddiwedd y drydedd ganrif ar ddeg, ond aeth eu cyfran yn llai, ac erbyn tua 1270 dim ond Mechain Is "
     "Coed a oedd ar ôl iddynt.[[cite:cf-mech-dwb-owain,cf-mech-lloyd-v2]]"),
    ("Mechain Uwch Coed, with Llanfyllin and the wood of Coed yr Allt, lay in the lands of the house of Gwenwynwyn. In "
     "1241 Henry III invested Gruffudd ap Gwenwynwyn with the family lands in Arwystli, Cyfeiliog, Mawddwy, Caereinion, "
     "Y Tair Swydd and Upper Mochnant, and from his castle at Pool Gruffudd came to hold almost the whole of the modern "
     "Montgomeryshire, south of the Tanat, except Mawddwy and the heirs of Owain Fychan in Mechain below the "
     "Forest.[[cite:cf-pwen-dwb-gruff,cf-mech-lloyd-v2]] The township of Bodyddon, where Tomen yr Allt stands, was one "
     "of the twelve townships of Llanfyllin parish. Its name, as the rector Robert Williams gave it in 1870, means ‘the "
     "stag’s abode’, and in Lloyd’s day it was still known locally as ‘Bydyfon’.[[cite:cb38-williams-allt,cb38-rcm-allt,cb38-lloyd-allt]] "
     "The well of St Myllin, Ffynnon Myllin, where tradition placed the saint’s hall, was in the same "
     "township.[[cite:cb38-williams-allt]]",
     "Roedd Mechain Uwch Coed, gyda Llanfyllin a choed Coed yr Allt, yn nhiroedd tŷ Gwenwynwyn. Yn 1241 rhoddodd Harri "
     "III i Ruffudd ap Gwenwynwyn diroedd y teulu yn Arwystli, Cyfeiliog, Mawddwy, Caereinion, y Tair Swydd a Mochnant "
     "Uwch Rhaeadr, ac o’i gastell yn y Trallwng daeth Gruffudd i ddal bron y cyfan o sir Drefaldwyn heddiw, i’r de o "
     "Danad, ac eithrio Mawddwy ac etifeddion Owain Fychan ym Mechain Is Coed.[[cite:cf-pwen-dwb-gruff,cf-mech-lloyd-v2]] "
     "Roedd trefgordd Bodyddon, lle saif Tomen yr Allt, yn un o ddeuddeg trefgordd plwyf Llanfyllin. Ystyr ei henw, fel "
     "y’i rhoddodd y rheithor Robert Williams yn 1870, yw ‘cartref y carw’, ac yn nyddiau Lloyd fe’i gelwid o hyd yn "
     "‘Bydyfon’ ar lafar.[[cite:cb38-williams-allt,cb38-rcm-allt,cb38-lloyd-allt]] Roedd ffynnon Sant Myllin, Ffynnon "
     "Myllin, lle gosodai traddodiad neuadd y sant, yn yr un drefgordd.[[cite:cb38-williams-allt]]"),

    ("## Llywelyn’s War of 1256 and 1257",
     "## Rhyfel Llywelyn yn 1256 a 1257"),
    ("The castle of Bodyddon fell in one of the great campaigns of Welsh history. As the Brut records, the nobles "
     "of Wales came to Llywelyn ap Gruffudd, ‘having been robbed of their liberty’, and told him they would rather be "
     "killed in war for their liberty than be trodden down by strangers in bondage.[[cite:cb38-brut-allt]] Llywelyn "
     "crossed the Conwy about the start of November 1256, and within one week, in Lloyd’s words, ‘had extended Gwynedd "
     "to its old bounds’. In December he went on into Meirionydd, Ceredigion and Ystrad Tywi, and took Gwerthrynion from "
     "Roger Mortimer, which he kept in his own hand. Everywhere else, like his grandfather Llywelyn ab Iorwerth, he used "
     "his gains to reward his allies, and of those lands, the Brut says, he kept nothing for himself ‘other than fame "
     "and reward’.[[cite:cb38-lloyd-allt,cb38-brut-allt]]",
     "Syrthiodd castell Bodyddon yn un o ymgyrchoedd mawr hanes Cymru. Fel y cofnoda’r Brut, daeth uchelwyr Cymru at "
     "Lywelyn ap Gruffudd wedi eu hysbeilio o’u rhyddid, a dweud wrtho y byddai’n well ganddynt gael eu lladd mewn rhyfel "
     "dros eu rhyddid na goddef eu sathru gan estroniaid mewn caethiwed.[[cite:cb38-brut-allt]] Croesodd Llywelyn afon "
     "Conwy tua dechrau Tachwedd 1256, ac o fewn wythnos, yng ngeiriau Lloyd, roedd wedi estyn Gwynedd i’w hen derfynau. "
     "Ym mis Rhagfyr aeth ymlaen i Feirionnydd, Ceredigion ac Ystrad Tywi, a chymryd Gwrtheyrnion oddi ar Roger "
     "Mortimer, a’i gadw yn ei law ei hun. Ym mhob man arall, fel ei daid Llywelyn ab Iorwerth, defnyddiodd ei enillion "
     "i wobrwyo ei gynghreiriaid, ac o’r tiroedd hynny, medd y Brut, ni chadwodd ddim iddo’i hun ond clod a "
     "gwobr.[[cite:cb38-lloyd-allt,cb38-brut-allt]]"),
    ("In January 1257 the prince turned to Powys. Gruffudd ap Gwenwynwyn held to the English crown, and Llywelyn "
     "marched into the valley of the Severn, occupied the country as far as Pool and burnt the little town round "
     "Gruffudd’s castle there. Gruffudd withdrew beyond the Severn, and his English allies could do no more than hold "
     "Montgomery.[[cite:cb38-lloyd-allt]] The Brut tells it in a few words: Llywelyn, with Maredudd ap Rhys Gryg, "
     "Maredudd ab Owain and many other nobles, ‘entered the territory of Gruffudd, son of Gwenwynwyn, and subdued the "
     "whole, except the castle of Trallwng, and part of the Vale of Severn, with a little of Caereinion; and he destroyed "
     "the castle of Bydydon’.[[cite:cb38-brut-allt,cf-mech-brut]] That was Gruffudd’s second exile.[[cite:cf-pwen-dwb-gruff]] "
     "In February and March the northern army won the Cymry of Gower, Kidwelly and Carnwyllion to Llywelyn’s "
     "obedience.[[cite:cb38-lloyd-allt]]",
     "Ym mis Ionawr 1257 trodd y tywysog at Bowys. Glynai Gruffudd ap Gwenwynwyn wrth goron Lloegr, a gorymdeithiodd "
     "Llywelyn i ddyffryn Hafren, meddiannu’r wlad hyd y Trallwng a llosgi’r dref fach o amgylch castell Gruffudd yno. "
     "Ciliodd Gruffudd dros Hafren, ac ni allai ei gynghreiriaid o Saeson wneud mwy na dal Trefaldwyn.[[cite:cb38-lloyd-allt]] "
     "Mae’r Brut yn ei adrodd mewn ychydig eiriau: aeth Llywelyn, gyda Maredudd ap Rhys Gryg, Maredudd ab Owain a llawer "
     "o uchelwyr eraill, i gyfoeth Gruffudd ap Gwenwynwyn a’i oresgyn oll ond castell y Trallwng, rhan o ddyffryn "
     "Hafren ac ychydig o Gaereinion, ‘a distryw a wnaeth gastell Bydydon’.[[cite:cb38-brut-allt,cf-mech-brut]] Dyna ail "
     "alltudiaeth Gruffudd.[[cite:cf-pwen-dwb-gruff]] Yn Chwefror a Mawrth enillodd byddin y gogledd Gymry Gŵyr, Cydweli "
     "a Charnwyllion i ufudd-dod Llywelyn.[[cite:cb38-lloyd-allt]]"),

    ("## The Castle of Bodyddon",
     "## Castell Bodyddon"),
    ("Llywelyn was back in Gwynedd before Easter, and in May 1257, Lloyd wrote, he ‘won a minor success in Mechain "
     "Uwchcoed, where he took the castle of Bodyddon, not far from Llanfyllin’. The Brut, which sets these events under "
     "the year 1256, names it the castle of Bydydon.[[cite:cb38-lloyd-allt,cb38-brut-allt]] In a note Lloyd placed the "
     "castle: Bodyddon is a township of Llanfyllin parish, and within it, near Abernaint, is Tomen yr Allt, which he "
     "pointed to as the castle mound.[[cite:cb38-lloyd-allt]] A few weeks later, at the beginning of June, came the "
     "crushing defeat of the English army in the valley of the Tywi, at Cymerau.[[cite:cb38-lloyd-allt]] In 1258 the "
     "other princes of Wales gave their homage to Llywelyn, and on 12 December 1263 Gruffudd ap Gwenwynwyn himself came "
     "to terms, took Llywelyn as his lord and received back his lands; until 1274 he stood beside the prince as his "
     "ally.[[cite:cf-arwy-dwb-llywelyn,cb37-lloyd-mochnant]]",
     "Roedd Llywelyn yn ôl yng Ngwynedd cyn y Pasg, ac ym Mai 1257, ysgrifennodd Lloyd, enillodd lwyddiant bychan ym "
     "Mechain Uwch Coed, lle cipiodd gastell Bodyddon, heb fod ymhell o Lanfyllin. Mae’r Brut, sy’n gosod y digwyddiadau "
     "hyn dan y flwyddyn 1256, yn ei alw’n gastell Bydydon.[[cite:cb38-lloyd-allt,cb38-brut-allt]] Mewn nodyn rhoddodd "
     "Lloyd y castell ar y map: trefgordd ym mhlwyf Llanfyllin yw Bodyddon, ac ynddi, ger Abernaint, mae Tomen yr Allt, "
     "a nododd ef fel twmpath y castell.[[cite:cb38-lloyd-allt]] Ychydig wythnosau wedyn, ddechrau Mehefin, daeth "
     "gorchfygiad llethol byddin y Saeson yn nyffryn Tywi, yng Nghymerau.[[cite:cb38-lloyd-allt]] Yn 1258 rhoddodd "
     "tywysogion eraill Cymru eu gwrogaeth i Lywelyn, ac ar 12 Rhagfyr 1263 daeth Gruffudd ap Gwenwynwyn ei hun i "
     "gytundeb, cymryd Llywelyn yn arglwydd a chael ei diroedd yn ôl; hyd 1274 safodd gyda’r tywysog fel ei "
     "gynghreiriad.[[cite:cf-arwy-dwb-llywelyn,cb37-lloyd-mochnant]]"),

    ("## The Mound in Coed yr Allt",
     "## Y Twmpath yng Nghoed yr Allt"),
    ("The mound stands on the highest point of Coed yr Allt, a densely wooded enclosure when the Royal Commission came "
     "on 13 June 1910. Its slopes are extremely sharp, and the hill falls away almost as steeply on every side but the "
     "south. The ditch round it is 35 to 40 feet wide at the crest of its outer bank, and that bank averages 10 feet "
     "high. The rampart runs just 200 yards round and was first brought up to a narrow crest, though it has been trodden "
     "down in places. No outer defences could be seen, but a cultivated field lay on the east and thick undergrowth hid "
     "the rest.[[cite:cb38-rcm-allt]] Cadw describes it as the remains of a motte and ditch, well preserved, with a "
     "strong likelihood that the remains of its buildings and the layers laid down in its days still lie within "
     "it.[[cite:cb38-cadw-allt-myllin]]",
     "Saif y twmpath ar fan uchaf Coed yr Allt, lloc coediog trwchus pan ddaeth y Comisiwn Brenhinol ar 13 Mehefin "
     "1910. Mae ei lethrau’n serth iawn, a’r bryn yn disgyn bron mor serth ar bob ochr ond y de. Mae’r ffos o’i amgylch "
     "rhwng 35 a 40 troedfedd o led ar grib ei chlawdd allanol, ac mae’r clawdd hwnnw tua 10 troedfedd o uchder ar "
     "gyfartaledd. Mae’r rhagfur yn union 200 llath o gwmpas ac fe’i codwyd gyntaf yn grib gul, er iddo gael ei sathru "
     "mewn mannau. Ni welwyd amddiffynfeydd allanol, ond roedd cae wedi’i drin ar y dwyrain a thyfiant trwchus yn cuddio’r "
     "gweddill.[[cite:cb38-rcm-allt]] Disgrifia Cadw ef fel olion mwnt a ffos, wedi’i gadw’n dda, gyda thebygolrwydd "
     "cryf fod olion ei adeiladau a’r haenau a osodwyd yn ei ddyddiau yn gorwedd ynddo o hyd.[[cite:cb38-cadw-allt-myllin]]"),
    ("Forty years before the Commission, the rector of Llanfyllin, Robert Williams, had written of it in his history of "
     "the parish. Of all the earthworks of the parish, he said, only Tomen yr Allt, about a mile and a half from the "
     "town on the road to Bala, needed particular notice. He called it ‘a very perfect one’ that ‘amply repays the "
     "labour of climbing up to it’, circular, with bank and ditch; the crest of the bank was 205 yards round, and from "
     "the bottom of the ditch to the top of the mound was 16 to 18 yards. He saw it as one of a line of earthworks "
     "running from the great camp of y Foel, at the mouth of the valley by Llansantffraid, up into the hill "
     "country.[[cite:cb38-williams-allt]] In 1871 J. Graham Williams, seeing drawings of Tomen yr Allt and its "
     "neighbour, compared them with Tomen y Mur and the tomenni of Dolbenmaen and Nefyn.[[cite:cb37-williams-tomen]]",
     "Ddeugain mlynedd cyn y Comisiwn, roedd rheithor Llanfyllin, Robert Williams, wedi ysgrifennu amdano yn ei hanes "
     "y plwyf. O holl wrthgloddiau’r plwyf, meddai, dim ond Tomen yr Allt, tua milltir a hanner o’r dref ar y ffordd i’r "
     "Bala, oedd yn haeddu sylw arbennig. Galwodd hi’n un gyflawn iawn sy’n talu’n dda am y llafur o’i dringo, yn gron, "
     "â chlawdd a ffos; roedd crib y clawdd yn 205 llath o gwmpas, ac o waelod y ffos i ben y twmpath roedd rhwng 16 a "
     "18 llath. Gwelai hi’n un o linell o wrthgloddiau yn rhedeg o wersyll mawr y Foel, yng ngheg y dyffryn ger "
     "Llansanffraid, i fyny i’r bryniau.[[cite:cb38-williams-allt]] Yn 1871 cymharodd J. Graham Williams, wedi gweld "
     "lluniau o Domen yr Allt a’i chymydog, hwy â Thomen y Mur a thomenni Dolbenmaen a Nefyn.[[cite:cb37-williams-tomen]]"),

    ("## Bodyddon and Its Neighbours",
     "## Bodyddon a’i Chymdogion"),
    ("Tomen yr Allt has a neighbour. About a mile to the north-north-west, across the parish line in Mochnant, stands "
     "Tomen y Cefnlloer on the ridge of Moel Frochas, and the Royal Commission surveyed the two mounds on the same "
     "day.[[cite:cb37-cadw-allt,cb37-rcm-frochas]] Below the wood lies Abernaint, a farmhouse whose gable faces the "
     "high road from Llanrhaeadr-ym-Mochnant to Llanfyllin, long the home of a family named Lloyd.[[cite:cb38-rcm-allt,cb38-williams-allt]] "
     "Bodyddon-canol, in the same township, was the seat of an uchelwr in former times, and when the Commission came in "
     "1910 the mound itself belonged to the owner of Bodfach. That house was the old home of the Kyffins, who, as "
     "Pennant recorded, came down from Einion Efell, a son of Madog ap Maredudd, prince of Powys, who gave Einion his "
     "portion in this country. Over the hall door an inscription in Cymraeg records the new building that Siôn Kyffin "
     "added to the old house in 1661.[[cite:cb38-williams-allt,cb38-rcm-allt]]",
     "Mae gan Domen yr Allt gymydog. Tua milltir i’r gogledd-gogledd-orllewin, dros ffin y plwyf ym Mochnant, saif Tomen "
     "y Cefnlloer ar grib Moel Frochas, ac archwiliodd y Comisiwn Brenhinol y ddwy domen ar yr un diwrnod.[[cite:cb37-cadw-allt,cb37-rcm-frochas]] "
     "Islaw’r coed mae Abernaint, ffermdy a’i dalcen yn wynebu’r ffordd fawr o Lanrhaeadr-ym-Mochnant i Lanfyllin, "
     "cartref teulu o’r enw Lloyd am amser maith.[[cite:cb38-rcm-allt,cb38-williams-allt]] Roedd Bodyddon-canol, yn yr "
     "un drefgordd, yn gartref i uchelwr gynt, a phan ddaeth y Comisiwn yn 1910 perthynai’r domen ei hun i berchennog "
     "Bodfach. Hwnnw oedd hen gartref y Kyffiniaid, a ddisgynnai, fel y cofnododd Pennant, o Einion Efell, mab i Fadog ap "
     "Maredudd, tywysog Powys, a roddodd i Einion ei gyfran yn y wlad hon. Uwch drws y neuadd mae arysgrif Gymraeg yn "
     "cofnodi’r adeilad newydd a ychwanegodd Siôn Kyffin at yr hen dŷ yn 1661.[[cite:cb38-williams-allt,cb38-rcm-allt]]"),
    ("The house of Gwenwynwyn left its own mark on Llanfyllin. The town received its first charter of incorporation "
     "from Llywelyn ap Gruffudd ap Gwenwynwyn, son of the lord whose castle of Bodyddon had fallen in 1257. The charter "
     "let the burgesses pursue thieves for a league from the town, and it was confirmed by Edward de Charlton, lord of "
     "Powys, in the sixth year of Henry V, and again by Queen Elizabeth.[[cite:cf-mech-lewis-llanfyllin,cb38-williams-allt]] "
     "In the same township of Bodyddon the rector recorded a place called the ‘Street’, where remains of a Roman road "
     "were said to lie, and an old camp near the well of Coed y Llan; the Royal Commission could learn nothing more of "
     "the road in 1910.[[cite:cb38-williams-allt,cb38-rcm-allt]]",
     "Gadawodd tŷ Gwenwynwyn ei ôl ei hun ar Lanfyllin. Cafodd y dref ei siarter ymgorffori gyntaf gan Lywelyn ap "
     "Gruffudd ap Gwenwynwyn, mab yr arglwydd y syrthiodd ei gastell ym Modyddon yn 1257. Caniatâi’r siarter i’r "
     "bwrdeisiaid ymlid lladron hyd at tua thair milltir o’r dref, ac fe’i cadarnhawyd gan Edward de Charlton, arglwydd Powys, yn "
     "chweched flwyddyn Harri V, ac eto gan y Frenhines Elisabeth.[[cite:cf-mech-lewis-llanfyllin,cb38-williams-allt]] "
     "Yn yr un drefgordd, Bodyddon, cofnododd y rheithor le o’r enw’r ‘Street’, lle dywedid bod olion ffordd Rufeinig, a "
     "hen wersyll ger ffynnon Coed y Llan; ni allai’r Comisiwn Brenhinol gael gwybod dim mwy am y ffordd yn "
     "1910.[[cite:cb38-williams-allt,cb38-rcm-allt]]"),

    ("## A Castle of the Princes’ War",
     "## Castell o Ryfel y Tywysogion"),
    ("Tomen yr Allt still stands on the crown of its wooded hill above Abernaint, its sharp slopes and deep ditch much as "
     "the surveyors found them in 1910, and Cadw guards it for the evidence that lies within it.[[cite:cb38-rcm-allt,cb38-cadw-allt-myllin]] "
     "It belongs to Mechain Uwch Coed, the commote above the wood, in the cantref that took its name from the Cain and "
     "came down from Madog ap Maredudd to the princes of Powys.[[cite:cf-mech-lloyd-ch8,cf-mech-lloyd-v2]] Lloyd pointed "
     "to it as the mound of Bodyddon, the castle that Llywelyn ap Gruffudd took in May 1257, in the months when he "
     "carried the arms of Gwynedd from the Conwy to Gower and made himself the leader of the princes of Wales. The mound "
     "in Coed yr Allt keeps that campaign on the map of Llanfyllin.[[cite:cb38-lloyd-allt,cb38-brut-allt,cf-arwy-dwb-llywelyn]]",
     "Saif Tomen yr Allt o hyd ar gopa ei bryn coediog uwchben Abernaint, a’i llethrau serth a’i ffos ddofn fwy neu lai "
     "fel y’u cafodd yr archwilwyr yn 1910, ac mae Cadw yn ei gwarchod am y dystiolaeth sydd ynddi.[[cite:cb38-rcm-allt,cb38-cadw-allt-myllin]] "
     "Perthyn i Fechain Uwch Coed, y cwmwd uwchlaw’r coed, yn y cantref a gafodd ei enw o afon Cain ac a ddaeth o Fadog ap "
     "Maredudd i dywysogion Powys.[[cite:cf-mech-lloyd-ch8,cf-mech-lloyd-v2]] Cyfeiriodd Lloyd ati fel twmpath Bodyddon, "
     "y castell a gipiodd Llywelyn ap Gruffudd ym Mai 1257, yn y misoedd pan gariodd arfau Gwynedd o afon Conwy i Ŵyr a "
     "gwneud ei hun yn arweinydd tywysogion Cymru. Mae’r twmpath yng Nghoed yr Allt yn cadw’r ymgyrch honno ar fap "
     "Llanfyllin.[[cite:cb38-lloyd-allt,cb38-brut-allt,cf-arwy-dwb-llywelyn]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-tomen-y-cefnlloer.html | Tomen y Cefnlloer",
     "-> place-tomen-y-cefnlloer.html | Tomen y Cefnlloer"),
    ("-> town-llanfyllin.html | Llanfyllin",
     "-> town-llanfyllin.html | Llanfyllin"),
    ("-> place-cantref-mechain.html | The Cantref of Mechain",
     "-> place-cantref-mechain.html | Cantref Mechain"),
    ("-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn",
     "-> place-cantref-powys-wenwynwyn.html | Powys Wenwynwyn"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd"),
    ("-> person-madog-ap-maredudd.html | Madog ap Maredudd",
     "-> person-madog-ap-maredudd.html | Madog ap Maredudd"),
    ("-> person-gwenwynwyn.html | Gwenwynwyn",
     "-> person-gwenwynwyn.html | Gwenwynwyn"),
    ("-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau",
     "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau"),
    ("-> place-mathrafal.html | Mathrafal",
     "-> place-mathrafal.html | Mathrafal"),
])

_PLACE_2 = ("tomen-yr-allt", "Tomen yr Allt", "Tomen yr Allt", "medieval", 52.78055, -3.29617,
         "1257", "castle", "",
         "The castle mound in Coed yr Allt above Abernaint, north-west of Llanfyllin, which J. E. Lloyd pointed to as the castle of Bodyddon, taken by Llywelyn ap Gruffudd in May 1257.",
         "Y twmpath castell yng Nghoed yr Allt uwchben Abernaint, i’r gogledd-orllewin o Lanfyllin, a nododd J. E. Lloyd fel castell Bodyddon, a gipiwyd gan Lywelyn ap Gruffudd ym Mai 1257.")

_PHOTO_2 = {"tomen-yr-allt": ("Afon Cain south of Llanfechain - geograph.org.uk - 601546.jpg",
                           "The river Cain, which gave its name to Mechain, the cantref of Tomen yr Allt",
                           "Afon Cain, a roddodd ei henw i Fechain, cantref Tomen yr Allt",
                           "Penny Mayes, CC BY-SA 2.0")}


# ---------- tump-terret ----------
# ---------- Tump Terret (fragment for src/place_long_castle_b38.py; uses the b36 helpers _s, _page, _AO, _SAM,
# _CADW, _LLOYD, _LLOYD2_URL). New place "tump-terret", the castle mound of the medieval town of Trellech, Gwent.
# No place, LONG, GROW or ADD entry existed before, so nothing old is taken out. The long read
# src/lr_trellech.py (story-trellech-lost-town) tells the town; this page tells the mound and keeps to that page's
# facts and keys. New sources, prefix cb38-, each opened and read on 1 January 2027: Cadw scheduled-monument full
# report MM016 (record 1139); Coxe, Historical Tour in Monmouthshire (1801), pp. 126-129 and 322-324; Lewis,
# Topographical Dictionary of England (1848), Trelleck, on British History Online; Archaeologia Cambrensis 1857
# (3rd series, vol. III, pp. 415-416) and 1909 (6th series, vol. IX, pp. 67-70); the Liber Landavensis, ed. Rees
# (1840), pp. 452-453 and 474-475; Lloyd, History of Wales, vol. II, pp. 672-675.
# Older keys reused for what their notes say: g82-coflein-tumpterret, t3e-coflein-tumpterret, trl-mcc-caa, trl-baas,
# trl-sundial, t3e-coflein-trellech-town (src/lr_trellech.py and others); cf-guco-lloyd-ch8
# (src/place_long_cantref_gwent_uwch_coed.py); b3b-wcd-ithel; sp-cg-synod; psk-lloyd2-1065; cs-lloyd-clare.
# Where sources differ: Cadw gives the mound 5 m high, the Royal Commission 5.5 m; the page gives both, each in its
# source's name. The sundial's move into the church: the 1909 report says 1902, lr_trellech (Sundial Society) 1895;
# the page gives no year. Bradney's History of Monmouthshire, vol. 2 (the Hundred of Trelech) is on archive.org only as
# a lending copy with no text, so it was not read and is not cited.
# Left out: King Nowy's killing of Arcoed in the sanctuary of Mainuon (the Book of Llandaff's reason for his gift);
# Coxe's guess of a Roman "exploratory camp"; Colonel Morgan's guess that a Clare built it under Henry I (an opinion,
# not a record).

_s("cb38-cadw-terret", "Cadw", "Cadw", "Tump Terrett Castle Mound: scheduled monument MM016, full report", *_CADW,
   "Reference MM016, ‘Tump Terrett Castle Mound’; Monmouthshire, community of Trellech United; easting 349990, "
   "northing 205359; Defence, motte, medieval. The monument comprises the remains of a motte and ditch of the medieval "
   "period (about 1066-1540): a large steep-sided mound, 5m high, with a flat summit 14m in diameter. On the south and "
   "west sides there is no trace of a ditch; on the north side there is a wide, flat-bottomed ditch 4m wide and 2.2m "
   "deep, and on the east a slight trace of a ditch 0.7m deep. Little is known of the history of the castle, but it is "
   "recorded as being in existence in 1231. It is of national importance for its potential to enhance knowledge of "
   "medieval defensive practices; it is well preserved, an important relic of the medieval landscape, with a strong "
   "probability of structural evidence and intact associated deposits.",
   "Cyfeirnod MM016, ‘Tump Terrett Castle Mound’; Sir Fynwy, cymuned Trellech United; dwyreiniad 349990, gogleddiad "
   "205359; Amddiffyn, mwnt, canoloesol. Mae’r heneb yn cynnwys olion mwnt a ffos o’r cyfnod canoloesol (tua "
   "1066-1540): twmpath mawr ag ochrau serth, 5m o uchder, â chopa gwastad 14m ar draws. Ar yr ochrau deheuol a "
   "gorllewinol nid oes ôl ffos; ar yr ochr ogleddol mae ffos lydan â gwaelod gwastad, 4m o led a 2.2m o ddyfnder, ac "
   "ar y dwyrain ychydig o ôl ffos 0.7m o ddyfnder. Ychydig a wyddys am hanes y castell, ond fe’i cofnodir yn bodoli "
   "yn 1231. Mae o bwysigrwydd cenedlaethol am ei botensial i ehangu gwybodaeth am ddulliau amddiffyn canoloesol; mae "
   "wedi’i gadw’n dda, yn grair pwysig o’r dirwedd ganoloesol, ac mae’n debygol iawn fod tystiolaeth adeileddol a "
   "dyddodion cysylltiedig cyfan ynddo.",
   _SAM + "1139")

_s("cb38-coxe-terret", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 33, pp. 322-324: the excursion to Trelech",
   "William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
   "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive",
   "From Monmouth Coxe made an excursion to Trelech, remarkable for its three stones, ‘which the natives call "
   "Harold’s stones’. p. 323: ‘In the garden of Mrs. Rumsey, in the midst of the village, is a tumulus or barrow, "
   "enclosed by a moat, about four hundred and fifty feet in circumference, with traces of extensive entrenchments. By "
   "some this mound is supposed to be an ancient barrow or burial place; by others, the keep of the castle, which "
   "belonged to the earls of Clare, and was conveyed in the same manner as the castle of Usk, through the families of "
   "de Burgh, Mortimer, and York, to the crown. Subsequent to them, I find a branch of the Seymours established at "
   "Trelech, and afterwards the Rumseys, an ancient family in Monmouthshire, who were long settled in this place’; the "
   "sundial on three sides shows the tumulus, the chalybeate well and the three stones: above the tumulus ‘magna mole’ "
   "and beneath ‘o quot hic sepulti’; the stones marked 14, 10 and 8 feet, ‘major saxis’ over them and, p. 324, ‘hic "
   "fuit victor haraldus’ under them.",
   "O Drefynwy aeth Coxe ar daith i Dryleg, sy’n nodedig am ei thri maen, ‘which the natives call Harold’s stones’. "
   "t. 323: yng ngardd Mrs Rumsey, yng nghanol y pentref, mae tomen neu garnedd wedi’i hamgylchynu gan ffos, tua "
   "450 troedfedd o amgylch, ag olion gwrthgloddiau helaeth; myn rhai mai hen gladdfa ydyw, eraill mai gorthwr "
   "castell iarllod Clare ydyw, a aeth, fel castell Brynbuga, drwy deuluoedd de Burgh, Mortimer a York i’r Goron; wedi "
   "hynny cangen o’r Seymouriaid, ac yna’r Rumseys, hen deulu yn Sir Fynwy, a fu’n byw yno’n hir; ar dair ochr y deial "
   "haul mae’r domen, y ffynnon haearnaidd a’r tri maen: uwchben y domen ‘magna mole’ ac oddi tani ‘o quot hic "
   "sepulti’; y meini â’r marciau 14, 10 ac 8 troedfedd, ‘major saxis’ uwch eu pennau a, t. 324, ‘hic fuit victor "
   "haraldus’ oddi tanynt.",
   _AO + "historicaltourin00coxe")

_s("cb38-coxe-usk-terret", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 14, pp. 126-129: the charter of Usk and the owners of Usk Castle",
   "William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
   "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive",
   "p. 126: the charter of Usk was confirmed by Roger de Mortimer, earl of March, by a deed dated at his castle of Usk "
   "in 1398, ‘in which he stiles himself earl of March and Ulster, lord of Usk, Trelegg, Tregrucke, Carlyon, Edlogan, "
   "and Labeneth, in Wales’. pp. 127-128: the earliest account of Usk Castle has it belonging to Richard de Clare, earl "
   "of Gloucester and Hereford, who died in 1262; ‘On the death of Gilbert de Clare, last earl of Gloucester, of that "
   "line, in 1314, his sister Elizabeth conveyed the castle of Usk, together with his other vast possessions, to her "
   "husband John de Burgh’; their granddaughter Elizabeth married Lionel duke of Clarence, whose daughter Philippa "
   "married Edmund Mortimer, earl of March; the inheritance passed to Richard duke of York. p. 129, pedigree: Gilbert, "
   "‘slain at the battle of Bannocksburn, 1314’.",
   "t. 126: cadarnhawyd siarter Brynbuga gan Roger de Mortimer, iarll March, mewn gweithred a ddyddiwyd yn ei gastell "
   "ym Mrynbuga yn 1398, lle geilw ei hun yn ‘lord of Usk, Trelegg, Tregrucke, Carlyon, Edlogan, and Labeneth, in "
   "Wales’. tt. 127-128: yn yr hanes cynharaf roedd castell Brynbuga’n eiddo i Richard de Clare, iarll Caerloyw a "
   "Henffordd, a fu farw yn 1262; wedi marw Gilbert de Clare, iarll olaf Caerloyw o’r llinach honno, yn 1314, aeth "
   "castell Brynbuga a’i holl eiddo mawr gyda’i chwaer Elizabeth i’w gŵr John de Burgh; priododd eu hwyres Elizabeth "
   "â Lionel dug Clarence, a phriododd eu merch Philippa ag Edmund Mortimer, iarll March; aeth yr etifeddiaeth i "
   "Richard dug York. t. 129, ach: Gilbert, a laddwyd ym mrwydr Bannockburn, 1314.",
   _AO + "historicaltourin00coxe")

_s("cb38-lewis-terret", "Lewis, Topographical Dictionary of England", "Lewis, Topographical Dictionary of England",
   "A Topographical Dictionary of England (1848): Trelleck",
   "Samuel Lewis (London, 1848); British History Online", "Samuel Lewis (Llundain, 1848); British History Online",
   "Trelleck (St Nicholas), a parish in the division of Trelleck, hundred of Raglan, county of Monmouth, 5 miles south "
   "of Monmouth, with 1,122 inhabitants, 135 of them in the township; the name, anciently written Tre lech, from three "
   "massive upright stones called Harold’s Stones; about 5,500 acres; near the village several springs strongly "
   "impregnated with iron, which, from the cinders of ancient bloomeries, appears to have been wrought here at an early "
   "period. ‘In the garden of a house in the village is a large tumulus surrounded by a deep fosse, about 450 feet in "
   "circumference, supposed by some to be the site of a castle that belonged to the earls of Clare. By others it is "
   "thought to be a barrow raised over the bodies of the Britons slain in some battle near the spot, and to have been "
   "subsequently occupied by the English, previously to the battle of Craig-y-Dorth, in which Owain Glyndwr defeated "
   "the royal forces and pursued them to the gate of Monmouth.’ Trelleck-Grange: ‘a chapelry, in the parish and division of Trelleck’, 6 miles north-west by north of Chepstow, its church belonging to Tintern Abbey.",
   "Trelleck (Sant Nicolas), plwyf yn adran Trelleck, cantref Rhaglan, Sir Fynwy, 5 milltir i’r de o Drefynwy, â 1,122 "
   "o drigolion, 135 ohonynt yn y drefgordd; daw’r enw, a ysgrifennid gynt Tre lech, o dri maen mawr unionsyth a elwir "
   "Cerrig Harold; tua 5,500 erw; ger y pentref mae sawl ffynnon yn llawn haearn, a weithid yma’n gynnar, yn ôl "
   "sindrys hen ffwrneisi blŵm. Yng ngardd tŷ yn y pentref mae tomen fawr â ffos ddofn o’i chwmpas, tua 450 troedfedd "
   "o amgylch, y tybia rhai mai safle castell a berthynai i iarllod Clare ydyw; eraill mai carnedd dros gyrff y "
   "Brythoniaid a laddwyd mewn brwydr gerllaw ydyw, a ddaliwyd wedyn gan y Saeson cyn brwydr Craig y Dorth, pan "
   "drechodd Owain Glyndŵr luoedd y brenin a’u hymlid hyd at borth Trefynwy. Trelleck-Grange: capelaeth ym mhlwyf ac adran Trelleck, 6 milltir i’r gogledd-orllewin o Gas-gwent, a’i heglwys yn eiddo i Abaty Tyndyrn.",
   "https://www.british-history.ac.uk/topographical-dict/england/pp386-390")

_s("cb38-ac1857-terret", "Archaeologia Cambrensis, 1857", "Archaeologia Cambrensis, 1857",
   "Cambrian Archaeological Association, Monmouth meeting, 1857: report, pp. 415-416",
   "Archaeologia Cambrensis, 3rd series, vol. III, no. XII (London, October 1857); Internet Archive",
   "Archaeologia Cambrensis, 3edd gyfres, cyf. III, rhif XII (Llundain, Hydref 1857); Internet Archive",
   "p. 415: from Troy House the carriages went to Trellech; in a garden near the church a small sundial dated 1689 "
   "shows the curiosities of the place, ‘the tumulus, the three stones, and the well’; ‘From hence the excursionists "
   "proceeded to the tumulus, which is evidently a military work, formerly surmounted with a wooden structure. The "
   "remains of the fosse at the bottom of the tumulus are tolerably perfect’; some members thought it of druidical "
   "character; ‘It was said that the De Clare family had formerly a castle here, but no tradition points out the "
   "site’; irregularities in the field between the tumulus and the stones. p. 416: at the evening meeting the "
   "President said it ‘had every appearance of being a simple military work, with its fosse and ditch surrounding the "
   "base, and its wooden superstructure on the summit’; Mr Barnwell compared the earthwork in Yale called Tomen y "
   "Rhodwy, built for the defence of the pass.",
   "t. 415: o Troy House aeth y cerbydau i Dryleg; mewn gardd ger yr eglwys mae deial haul bach dyddiedig 1689 yn "
   "dangos rhyfeddodau’r lle, y domen, y tri maen a’r ffynnon; aeth y teithwyr at y domen, ‘which is evidently a "
   "military work, formerly surmounted with a wooden structure’, ac olion y ffos wrth ei throed yn weddol gyfan; "
   "tybiai rhai aelodau ei bod o natur dderwyddol; dywedid fod gan deulu De Clare gastell yno gynt, ond nid oedd "
   "traddodiad yn dangos y safle; tir anwastad yn y cae rhwng y domen a’r meini. t. 416: yn y cyfarfod hwyrol dywedodd "
   "y Llywydd fod iddi bob golwg gwaith milwrol syml, â’i ffos o amgylch ei gwaelod a’i hadeilad pren ar y copa; "
   "cymharodd Mr Barnwell wrthglawdd Tomen y Rhodwydd yn Iâl, a godwyd i amddiffyn y bwlch.",
   _AO + "sim_archaeologia-cambrensis_1857-10_3_12")

_s("cb38-ac1909-terret", "Archaeologia Cambrensis, 1909", "Archaeologia Cambrensis, 1909",
   "Cambrian Archaeological Association, Monmouth meeting, 1908: report, pp. 67-70",
   "Archaeologia Cambrensis, 6th series, vol. IX (London: Chas. J. Clark, 1909); Internet Archive",
   "Archaeologia Cambrensis, 6ed gyfres, cyf. IX (Llundain: Chas. J. Clark, 1909); Internet Archive",
   "pp. 67-68: the Association reached Trelleck at 10.30; the vicar, Rev. T. Davies, showed the church; the sundial, "
   "dated 1689, erected by Magdalen, wife of Sir George Probert of the Argoed; on its pedestal ‘MAGNA MOLE’ with a "
   "mound or tumulus and ‘O QUOT HIC SEPULTI’; the vicar read it that the place was ‘great’ on account of the tumulus, "
   "‘where the good lady believed so many of Harold’s opponents were buried’, greater for the three stones and "
   "greatest for the well. p. 69: Archdeacon Thomas cited the Liber Landavensis for the older names, ‘Mainuon in podo "
   "trilek’ and ‘Ecclesia Trylec Lann Mainuon’; ‘First, the Mound or Tumulus, close to the church’. pp. 69-70: "
   "Colonel Morgan: ‘There can be no shadow of doubt … that the supposed tumulus is in reality a good specimen of a "
   "moated mound. There are no traces of a base court, but it is quite possible that they have been obliterated by the "
   "farm buildings’; ‘The mound is well preserved, except that the top has been levelled off, and (at some time) a "
   "small summer-house was erected in the centre. The remains of the stone flooring is still to be seen. The circle at "
   "the summit is 17 yards in diameter and was planted with firs by Mr. Rumsey.’",
   "tt. 67-68: cyrhaeddodd y Gymdeithas Dryleg am 10.30; dangosodd y ficer, y Parch. T. Davies, yr eglwys; y deial "
   "haul, dyddiedig 1689, a godwyd gan Magdalen, gwraig Syr George Probert o’r Argoed; ar ei droed ‘MAGNA MOLE’ â "
   "llun twmpath neu garnedd ac ‘O QUOT HIC SEPULTI’; darllenai’r ficer fod y lle’n ‘fawr’ oherwydd y domen, lle credai’r "
   "foneddiges fod cynifer o elynion Harold wedi’u claddu, yn fwy oherwydd y tri maen, ac yn fwyaf oherwydd y ffynnon. "
   "t. 69: dyfynnodd yr Archddiacon Thomas Liber Landavensis am yr enwau hŷn, ‘Mainuon in podo trilek’ ac ‘Ecclesia "
   "Trylec Lann Mainuon’; yn gyntaf, y domen, yn agos at yr eglwys. tt. 69-70: y Cyrnol Morgan: nid oes amheuaeth nad "
   "yw’r domen dybiedig mewn gwirionedd yn enghraifft dda o fwnt â ffos; nid oes olion beili, ond gallai adeiladau’r "
   "fferm fod wedi’u dileu; mae’r domen wedi’i chadw’n dda, heblaw bod ei phen wedi’i lefelu a thŷ haf bach wedi’i godi "
   "yn ei chanol, ac mae olion y llawr carreg i’w gweld o hyd; mae’r cylch ar y copa yn 17 llath ar draws, a phlannodd "
   "Mr Rumsey ffynidwydd arno.",
   _AO + "archaeologiacamb1909camb")

_s("cb38-ll-terret", "Book of Llandaff", "Llyfr Llandaf",
   "Liber Landavensis: ‘Church of Trylec Lann Mainuon’ and ‘Church of Mainuon, that is, the village of Guicon’, "
   "pp. 452-453 and 474-475",
   "The Liber Landavensis, ed. and trans. W. J. Rees (Llandovery: Welsh MSS Society, 1840); Internet Archive",
   "Liber Landavensis, gol. a chyf. W. J. Rees (Llanymddyfri: Cymdeithas Llawysgrifau Cymreig, 1840); Internet Archive",
   "pp. 452-453: ‘King Ffernwael being penitent in heart and mind, granted in alms to St. Dubricius, St. Teilo, and "
   "St. Oudoceus, and in the hand of Bishop Trychan … the church of Trylec, with three modii of land, and with all its "
   "liberty, as an island in the sea’ (Latin ‘Rex Femuail … ecclesiam Trilec’); ‘after a long time Meurig son of "
   "Arthfael liberated this church from laical possession, before his sons Brochwael and Ffernwael, and restored it "
   "free … to the Church of Llandaff’; Rees’s note: Trelech, in the upper division of the hundred of Raglan, its "
   "church 6 miles south of Monmouth; a modius about 27 acres. pp. 474-475: in the time of Bishop Pater, King Nowi "
   "son of Gwriad was in ‘the mansion of Mainuon, in the middle of Trelech’ (Latin ‘in podo Mainuon, in medio "
   "Trilec’); before Bishop Pater and the synod in the church of Mainuon he ‘granted in alms to God … and to all the "
   "Bishops of Llandaff, the village Guidcon, with all its territory, that is three modii of land’.",
   "tt. 452-453: rhoddodd y Brenin Ffernfael, yn edifeiriol ei galon a’i feddwl, yn elusen i Ddyfrig, Teilo ac "
   "Euddogwy, i law’r Esgob Trychan, eglwys Trylec â thri modius o dir a’i holl ryddid, ‘fel ynys yn y môr’ (Lladin "
   "‘Rex Femuail … ecclesiam Trilec’); ymhen amser maith rhyddhaodd Meurig fab Arthfael yr eglwys o afael lleygwyr, "
   "gerbron ei feibion Brochfael a Ffernfael, a’i rhoi’n rhydd yn ôl i Eglwys Llandaf; nodyn Rees: Tryleg, yn adran "
   "uchaf cantref Rhaglan, ei heglwys 6 milltir i’r de o Drefynwy; modius tua 27 erw. tt. 474-475: yn amser yr Esgob "
   "Pater roedd y Brenin Nowy fab Gwriad ym maenor Mainuon ‘yng nghanol Trylec’ (Lladin ‘in podo Mainuon, in medio "
   "Trilec’); gerbron yr Esgob Pater a’r synod yn eglwys Mainuon rhoddodd yn elusen i Dduw ac i holl esgobion Llandaf "
   "bentref Guidcon â’i holl diriogaeth, sef tri modius o dir.",
   _AO + "liberlandavensi00reesgoog")

_s("cb38-lloyd-1231-terret", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 672-675: Hubert de Burgh and the war of 1231", *_LLOYD,
   "pp. 672-673: Hubert de Burgh, the justiciar, held the three castles of Upper Gwent and built up a great power in "
   "south Wales; ‘About the same time the death of Earl Gilbert of Gloucester in Britanny, leaving his wide "
   "possessions to an heir of eight, opened up a fresh opportunity; Hubert obtained the custody of lands and heir and "
   "thus became virtual lord of Glamorgan’ (n. 98: Gilbert died on 25 October 1230; his eldest son Richard was born on "
   "4 August 1222). pp. 673-674: at the beginning of June 1231 Llywelyn ab Iorwerth ‘kindled the flames of revolt "
   "throughout the length and breadth of South Wales’; he burned the new settlement at Montgomery, Radnor with its "
   "castle, and the towns of Hay and Brecon; at Caerleon the town was destroyed but the castle held; with the Welsh "
   "princes of Glamorgan he took and razed the castle of Neath, then Kidwelly, and Cardigan castle surrendered. p. 675: "
   "on 2 July steps were taken for the relief of the castle of Newport, ‘which was said to be hard pressed’; p. 676: "
   "a truce was made on 30 November 1231.",
   "tt. 672-673: daliai Hubert de Burgh, y prif ustus, dri chastell Gwent Uwch Coed a chododd rym mawr yn ne Cymru; tua’r "
   "un adeg bu farw’r Iarll Gilbert o Gaerloyw yn Llydaw, gan adael ei diroedd eang i etifedd wyth oed; cafodd Hubert "
   "ofal y tiroedd a’r etifedd, a daeth felly bron yn arglwydd Morgannwg (n. 98: bu farw Gilbert ar 25 Hydref 1230; "
   "ganed ei fab hynaf Richard ar 4 Awst 1222). tt. 673-674: ddechrau Mehefin 1231 cyneuodd Llywelyn ab Iorwerth fflamau "
   "gwrthryfel drwy dde Cymru gyfan; llosgodd y dref newydd yn Nhrefaldwyn, Maesyfed a’i chastell, a threfi’r Gelli a "
   "Brycheiniog; yng Nghaerllion dinistriwyd y dref ond safodd y castell; gyda thywysogion Cymreig Morgannwg cipiodd a "
   "chwalodd gastell Castell-nedd, yna Gydweli, ac ildiodd castell Aberteifi. t. 675: ar 2 Gorffennaf trefnwyd i "
   "achub castell Casnewydd, y dywedid ei fod dan bwysau mawr; t. 676: gwnaed cadoediad ar 30 Tachwedd 1231.",
   _LLOYD2_URL + "/page/672")


LONG["tump-terret"] = _page([
    ("Tump Terret is the castle mound of the medieval town of Trellech, on the high ground between the Wye and the Usk in Monmouthshire. It is a steep-sided mound with a flat top and a wide ditch on its north side, and Cadw protects it as a monument of national importance. Its castle is on record in 1231, when the town around it belonged to the de Clares, and by 1306 it was already called the site of an old castle. The sundial of Trellech, carved in 1689, counts the mound as the first of the three wonders of the place, beside the standing stones and the healing well.[[cite:cb38-cadw-terret,g82-coflein-tumpterret,trl-mcc-caa,trl-sundial]]",
     "Twmpath Terret yw tomen gastell tref ganoloesol Tryleg, ar y tir uchel rhwng Gwy a Wysg yn Sir Fynwy. Mae’n dwmpath ag ochrau serth, pen gwastad a ffos lydan ar ei ochr ogleddol, ac mae Cadw yn ei warchod fel heneb o bwysigrwydd cenedlaethol. Mae ei gastell ar gofnod yn 1231, pan oedd y dref o’i gwmpas yn eiddo i deulu de Clare, ac erbyn 1306 fe’i gelwid eisoes yn safle hen gastell. Mae deial haul Tryleg, a gerfiwyd yn 1689, yn cyfrif y domen yn gyntaf o dri rhyfeddod y lle, ochr yn ochr â’r meini hirion a’r ffynnon iacháu.[[cite:cb38-cadw-terret,g82-coflein-tumpterret,trl-mcc-caa,trl-sundial]]"),
    ("|| Stands | In the village of Trellech, just north of Court Farm, community of Trellech United, Monmouthshire[[cite:cb38-cadw-terret,trl-mcc-caa]]",
     "|| Saif | Ym mhentref Tryleg, ychydig i’r gogledd o Court Farm, cymuned Trellech United, Sir Fynwy[[cite:cb38-cadw-terret,trl-mcc-caa]]"),
    ("|| Kind | A motte, about 36 metres across and 5 to 5.5 metres high, ditched on the north and east[[cite:cb38-cadw-terret,g82-coflein-tumpterret]]",
     "|| Math | Mwnt, tua 36 metr ar draws a 5 i 5.5 metr o uchder, â ffos ar y gogledd a’r dwyrain[[cite:cb38-cadw-terret,g82-coflein-tumpterret]]"),
    ("|| Land | The old kingdom of Gwent, in the uplands north of Wentwood; later the lordship of Usk and Trellech[[cite:cf-guco-lloyd-ch8,cb38-coxe-usk-terret]]",
     "|| Gwlad | Hen deyrnas Gwent, yn yr ucheldir i’r gogledd o Goed Gwent; wedyn arglwyddiaeth Brynbuga a Thryleg[[cite:cf-guco-lloyd-ch8,cb38-coxe-usk-terret]]"),
    ("|| On record | 1231; ‘the site of an old castle’ by 1306[[cite:cb38-cadw-terret,trl-mcc-caa]]",
     "|| Ar gofnod | 1231; ‘safle hen gastell’ erbyn 1306[[cite:cb38-cadw-terret,trl-mcc-caa]]"),
    ("|| Protected | A scheduled monument (Cadw MM016)[[cite:cb38-cadw-terret]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw MM016)[[cite:cb38-cadw-terret]]"),
    ("## A Castle Mound in the Town of Trellech",
     "## Tomen Gastell yn Nhref Tryleg"),
    ("The mound stands in the heart of the village, close to the church of St Nicholas and just north of Court Farm, the house that was first known as the Manor House. Cadw describes a large, steep-sided mound about 5 metres high with a flat summit 14 metres across. On the north side a wide, flat-bottomed ditch, 4 metres wide and 2.2 metres deep, still runs round its foot; on the east there is a slight trace of a ditch, and on the south and west none can be seen. The Royal Commission measures the mound at about 36 metres across and 5.5 metres high, with traces of a counterscarp bank beyond the ditch.[[cite:cb38-cadw-terret,g82-coflein-tumpterret,trl-mcc-caa]]",
     "Saif y domen yng nghanol y pentref, yn agos at eglwys Sant Nicolas ac ychydig i’r gogledd o Court Farm, y tŷ a elwid gyntaf y Manor House. Disgrifia Cadw dwmpath mawr ag ochrau serth tua 5 metr o uchder, â chopa gwastad 14 metr ar draws. Ar yr ochr ogleddol mae ffos lydan â gwaelod gwastad, 4 metr o led a 2.2 metr o ddyfnder, yn dal i redeg o gwmpas ei throed; ar y dwyrain mae ychydig o ôl ffos, ac ar y de a’r gorllewin nid oes dim i’w weld. Mesura’r Comisiwn Brenhinol y domen yn tua 36 metr ar draws a 5.5 metr o uchder, ag olion clawdd allanol y tu hwnt i’r ffos.[[cite:cb38-cadw-terret,g82-coflein-tumpterret,trl-mcc-caa]]"),
    ("A castle mound of this kind carried a tower on its summit, and below it lay a bailey, a yard for the lord’s men and buildings. At Trellech a survey beneath the grass has found the remains of buildings in the bailey to the north and north-east of the mound. When Neill Phillips dug at the mound in 2002 and 2003, he found the traces of a trestle bridge that once crossed the north ditch, the way in to the top.[[cite:t3e-coflein-tumpterret,trl-baas]] Cadw counts the mound well preserved and rich in what still lies buried: a strong probability of structural evidence and of intact deposits from the life of the castle.[[cite:cb38-cadw-terret]]",
     "Cariai tomen gastell o’r math hwn tŵr ar ei chopa, ac islaw iddi roedd beili, buarth i wŷr ac adeiladau’r arglwydd. Yn Nhryleg mae arolwg o dan y glaswellt wedi dod o hyd i olion adeiladau yn y beili i’r gogledd a’r gogledd-ddwyrain o’r domen. Pan gloddiodd Neill Phillips wrth y domen yn 2002 a 2003, cafodd olion pont drestl a groesai’r ffos ogleddol gynt, y ffordd i mewn i’r copa.[[cite:t3e-coflein-tumpterret,trl-baas]] Cyfrifa Cadw fod y domen wedi’i chadw’n dda ac yn gyfoethog yn yr hyn sy’n dal wedi’i gladdu: mae’n debygol iawn fod tystiolaeth adeileddol a dyddodion cyfan o fywyd y castell ynddi.[[cite:cb38-cadw-terret]]"),
    ("## The Kings of Gwent at Trellech",
     "## Brenhinoedd Gwent yn Nhryleg"),
    ("Long before the castle, Trellech lay in the Welsh kingdom of Gwent, the land between the Usk, the Wye, the Monnow and the sea. The great forest of Wentwood divided it into Gwent Is Coed by the Severn and Gwent Uwch Coed in the uplands, and Trellech stands in those uplands, the ‘thriving land, dotted over with churches’ of J. E. Lloyd’s history. Gwent had kings of its own: Ffernfael ab Ithel, who died in AD 775, and his line after him until AD 848, and about AD 870 Meurig ab Arthfael, whose sons Brochfael and Ffernfael were kings of Gwent in their turn.[[cite:cf-guco-lloyd-ch8,b3b-wcd-ithel]]",
     "Ymhell cyn y castell, gorweddai Tryleg yn nheyrnas Gymreig Gwent, y wlad rhwng Wysg, Gwy, Mynwy a’r môr. Rhannai fforest fawr Coed Gwent hi’n Went Is Coed ger Hafren a Gwent Uwch Coed yn yr ucheldir, ac yn yr ucheldir hwnnw y saif Tryleg, y ‘thriving land, dotted over with churches’ yn hanes J. E. Lloyd. Roedd gan Went ei brenhinoedd ei hun: Ffernfael ab Ithel, a fu farw yn 775 OC, a’i linach ar ei ôl hyd 848 OC, a thua 870 OC Meurig ab Arthfael, y bu ei feibion Brochfael a Ffernfael yn frenhinoedd Gwent yn eu tro.[[cite:cf-guco-lloyd-ch8,b3b-wcd-ithel]]"),
    ("The Book of Llandaff keeps the gifts of these kings at Trellech. A King Ffernfael gave the church of Trylec, with three modii of land, to the church of Llandaff, free ‘as an island in the sea’, and long afterwards Meurig ab Arthfael, with his sons Brochfael and Ffernfael standing by, freed that church from lay hands and gave it back to Llandaff. In the tenth century King Nowy ap Gwriad, who was ruling Gwent in 955, stood before Bishop Pater and his synod in the church of Mainuon, in ‘the mansion of Mainuon, in the middle of Trelech’, and there gave the village of Guidcon to the church.[[cite:cb38-ll-terret,sp-cg-synod]] W. J. Rees placed these churches in the parish of Trellech, and the Monmouthshire record of the village shows that the landmarks of the tenth-century charter fit the church at Trellech Grange, a chapelry of the same parish a few miles away.[[cite:cb38-ll-terret,trl-mcc-caa,cb38-lewis-terret]]",
     "Ceidw Llyfr Llandaf roddion y brenhinoedd hyn yn Nhryleg. Rhoddodd Brenin Ffernfael eglwys Trylec, â thri modius o dir, i eglwys Llandaf, yn rhydd ‘fel ynys yn y môr’, ac ymhen hir amser rhyddhaodd Meurig ab Arthfael, a’i feibion Brochfael a Ffernfael yn sefyll gerllaw, yr eglwys honno o afael lleygwyr a’i rhoi’n ôl i Landaf. Yn y ddegfed ganrif safodd y Brenin Nowy ap Gwriad, a oedd yn teyrnasu yng Ngwent yn 955, gerbron yr Esgob Pater a’i synod yn eglwys Mainuon, ym ‘maenor Mainuon, yng nghanol Trylec’, ac yno rhoddodd bentref Guidcon i’r eglwys.[[cite:cb38-ll-terret,sp-cg-synod]] Gosododd W. J. Rees yr eglwysi hyn ym mhlwyf Tryleg, ac mae cofnod Sir Fynwy am y pentref yn dangos bod tirnodau siarter y ddegfed ganrif yn gweddu i’r eglwys yn Trellech Grange, capelaeth yn yr un plwyf ychydig filltiroedd i ffwrdd.[[cite:cb38-ll-terret,trl-mcc-caa,cb38-lewis-terret]]"),
    ("The last great Welsh ruler of the uplands before the Normans was Caradog ap Gruffudd ap Rhydderch, who held Gwynllŵg and Upper Gwent. In 1065 Earl Harold had a hunting lodge built for King Edward at Portskewett, in the lowlands of Gwent. On 24 August, while the builders were still at work, Caradog came down from the hills, slew the workmen and their few defenders and carried off the food and drink gathered for the royal household. No vengeance followed, and in Lloyd’s words ‘the spirit of the Welsh was still unbroken’. Twenty years later, four vills in Gwent were still waste from the raid of ‘King Caradog’.[[cite:psk-lloyd2-1065]]",
     "Yr olaf o reolwyr mawr Cymreig yr ucheldir cyn y Normaniaid oedd Caradog ap Gruffudd ap Rhydderch, a ddaliai Wynllŵg a Gwent Uwch Coed. Yn 1065 cododd yr Iarll Harold borthdy hela i’r Brenin Edward ym Mhorthysgewin, yn iseldir Gwent. Ar 24 Awst, a’r adeiladwyr wrth eu gwaith o hyd, daeth Caradog i lawr o’r bryniau, lladd y gweithwyr a’u hychydig amddiffynwyr a chario ymaith y bwyd a’r ddiod a gasglwyd i’r llys brenhinol. Ni ddaeth dial, ac yng ngeiriau Lloyd roedd ysbryd y Cymry heb ei dorri o hyd. Ugain mlynedd yn ddiweddarach roedd pedair tref yng Ngwent yn dal yn ddiffaith ar ôl cyrch ‘y Brenin Caradog’.[[cite:psk-lloyd2-1065]]"),
    ("## The de Clares and the Castle of 1231",
     "## Teulu de Clare a Chastell 1231"),
    ("After the Normans came, Henry I gave the lowlands of Gwent to Walter fitz Richard before 1119, and so set the Clare family between the Usk and the Wye, with Chepstow as their stronghold.[[cite:cs-lloyd-clare]] The de Clares held Usk, and Trellech went with it: in 1398 Roger Mortimer, their heir, still called himself ‘lord of Usk, Trelegg, Tregrucke, Carlyon’.[[cite:cb38-coxe-usk-terret]] On the plateau the de Clares laid out a planned town with the castle and the church inside a rectangle of streets, and the town grew on the iron of the hills. By 1288 it had 378 burgage plots and was one of the largest towns in Wales.[[cite:trl-mcc-caa,t3e-coflein-trellech-town]] The story of that lost town is told on its own page.",
     "Wedi i’r Normaniaid ddod, rhoddodd Harri I iseldir Gwent i Walter fitz Richard cyn 1119, a gosod teulu Clare felly rhwng Wysg a Gwy, â Chas-gwent yn gadarnle iddynt.[[cite:cs-lloyd-clare]] Daliai teulu de Clare Frynbuga, ac âi Tryleg gydag ef: yn 1398 roedd Roger Mortimer, eu hetifedd, yn dal i alw ei hun yn ‘lord of Usk, Trelegg, Tregrucke, Carlyon’.[[cite:cb38-coxe-usk-terret]] Ar yr ucheldir gosododd teulu de Clare dref gynlluniedig, â’r castell a’r eglwys o fewn petryal o strydoedd, a thyfodd y dref ar haearn y bryniau. Erbyn 1288 roedd ganddi 378 o leiniau bwrdais, ac roedd yn un o drefi mwyaf Cymru.[[cite:trl-mcc-caa,t3e-coflein-trellech-town]] Adroddir hanes y dref goll honno ar ei thudalen ei hun."),
    ("-> story-trellech-lost-town.html | Trellech: the Lost Town",
     "-> story-trellech-lost-town.html | Tryleg: y Dref Goll"),
    ("The castle first appears in the records in 1231.[[cite:cb38-cadw-terret,g82-coflein-tumpterret]] Its lord then was a boy: Earl Gilbert de Clare had died in October 1230, leaving his lands to an heir of eight, and the justiciar Hubert de Burgh had taken both the lands and the heir into his keeping. That summer Llywelyn ab Iorwerth, prince of Gwynedd, rose against Hubert and set the whole of south Wales alight. He burned Montgomery, Radnor, Hay and Brecon, destroyed the town of Caerleon, and with the Welsh princes of Glamorgan razed the castle of Neath; in July the king’s men had to be sent to relieve the castle of Newport.[[cite:cb38-lloyd-1231-terret]]",
     "Mae’r castell yn ymddangos gyntaf yn y cofnodion yn 1231.[[cite:cb38-cadw-terret,g82-coflein-tumpterret]] Bachgen oedd ei arglwydd bryd hynny: roedd yr Iarll Gilbert de Clare wedi marw ym mis Hydref 1230, gan adael ei diroedd i etifedd wyth oed, ac roedd y prif ustus Hubert de Burgh wedi cymryd y tiroedd a’r etifedd i’w ofal. Yr haf hwnnw cododd Llywelyn ab Iorwerth, tywysog Gwynedd, yn erbyn Hubert a rhoi de Cymru gyfan ar dân. Llosgodd Drefaldwyn, Maesyfed, y Gelli a Brycheiniog, dinistriodd dref Caerllion, a chyda thywysogion Cymreig Morgannwg chwalodd gastell Castell-nedd; ym mis Gorffennaf bu’n rhaid anfon gwŷr y brenin i achub castell Casnewydd.[[cite:cb38-lloyd-1231-terret]]"),
    ("The castle did not last long. The Royal Commission records that the town was largely destroyed in 1291, in a raid after a quarrel over deer, and the Monmouthshire record adds an attack by the Cymry (the Welsh) in 1296. In 1306 the castle was described as ‘the site of an old castle’.[[cite:t3e-coflein-trellech-town,trl-mcc-caa,g82-coflein-tumpterret]] In 1314 Gilbert de Clare, the last earl of his line, was killed at Bannockburn, and his lands passed with his sister Elizabeth to John de Burgh, and from them to the Mortimers, the dukes of York and the Crown. William Coxe wrote in 1801 that the castle of Trellech went down the same line as the castle of Usk.[[cite:cb38-coxe-usk-terret,cb38-coxe-terret,trl-mcc-caa]]",
     "Ni pharhaodd y castell yn hir. Cofnoda’r Comisiwn Brenhinol i’r dref gael ei dinistrio i raddau helaeth yn 1291, mewn cyrch wedi ffrae am geirw, ac ychwanega cofnod Sir Fynwy ymosodiad gan y Cymry yn 1296. Yn 1306 disgrifiwyd y castell fel ‘safle hen gastell’.[[cite:t3e-coflein-trellech-town,trl-mcc-caa,g82-coflein-tumpterret]] Yn 1314 lladdwyd Gilbert de Clare, iarll olaf ei linach, ym Mannockburn, ac aeth ei diroedd gyda’i chwaer Elizabeth i John de Burgh, ac oddi wrthynt hwy i’r Mortimeriaid, i ddugiaid York ac i’r Goron. Ysgrifennodd William Coxe yn 1801 fod castell Tryleg wedi mynd ar hyd yr un llinach â chastell Brynbuga.[[cite:cb38-coxe-usk-terret,cb38-coxe-terret,trl-mcc-caa]]"),
    ("## Great in Its Mound",
     "## Mawr yn ei Domen"),
    ("When the castle was forgotten, the mound became a wonder. In 1689 Lady Probert, widow of Sir George Probert of the Argoed, set up the sundial of Trellech. On one face it shows the mound with the words Magna mole, ‘great in its mound’, and O quot hic sepulti, ‘O, how many are buried here’; on another the three stones, with Maior saxis, ‘greater in its stones’; on the third the well, with Maxima fonte, ‘greatest in its spring’.[[cite:trl-sundial,cb38-ac1909-terret]] The vicar of Trellech explained in 1908 that the lady believed so many of Harold’s opponents lay buried in the mound, and the face of the stones carries the words Hic fuit victor Haraldus, ‘here Harold was victor’.[[cite:cb38-ac1909-terret,cb38-coxe-terret]]",
     "Pan anghofiwyd y castell, aeth y domen yn rhyfeddod. Yn 1689 cododd yr Arglwyddes Probert, gweddw Syr George Probert o’r Argoed, ddeial haul Tryleg. Ar un wyneb mae’n dangos y domen â’r geiriau Magna mole, ‘mawr yn ei domen’, ac O quot hic sepulti, ‘O, faint sydd wedi’u claddu yma’; ar un arall y tri maen, â Maior saxis, ‘mwy yn ei meini’; ar y trydydd y ffynnon, â Maxima fonte, ‘mwyaf yn ei ffynnon’.[[cite:trl-sundial,cb38-ac1909-terret]] Eglurodd ficer Tryleg yn 1908 fod y foneddiges yn credu bod cynifer o elynion Harold wedi’u claddu yn y domen, ac ar wyneb y meini mae’r geiriau Hic fuit victor Haraldus, ‘yma y bu Harold yn fuddugol’.[[cite:cb38-ac1909-terret,cb38-coxe-terret]]"),
    ("-> place-harolds-stones-trellech.html | Harold’s Stones",
     "-> place-harolds-stones-trellech.html | Cerrig Harold"),
    ("William Coxe came to Trellech from Monmouth for his Historical Tour of 1801. He found the mound ‘in the garden of Mrs. Rumsey, in the midst of the village’, a mound enclosed by a moat about 450 feet round, with traces of wide entrenchments, and he set it down with the castle of the earls of Clare; after the Clares and their heirs, Coxe found a branch of the Seymours at Trellech, and then the Rumseys, long settled there.[[cite:cb38-coxe-terret]] Samuel Lewis in 1848 named the mound as the site of a castle of the earls of Clare, with a fosse about 450 feet round, and set down the account that the English had held it before the battle of Craig y Dorth, ‘in which Owain Glyndwr defeated the royal forces and pursued them to the gate of Monmouth’.[[cite:cb38-lewis-terret]]",
     "Daeth William Coxe i Dryleg o Drefynwy ar gyfer ei Historical Tour yn 1801. Cafodd y domen ‘in the garden of Mrs. Rumsey, in the midst of the village’, tomen â ffos o’i chwmpas tua 450 troedfedd o amgylch, ag olion gwrthgloddiau helaeth, a chysylltodd hi â chastell iarllod Clare; ar ôl teulu Clare a’u hetifeddion, cafodd Coxe gangen o’r Seymouriaid yn Nhryleg, ac yna’r Rumseys, a fu’n byw yno’n hir.[[cite:cb38-coxe-terret]] Enwodd Samuel Lewis yn 1848 y domen yn safle castell a berthynai i iarllod Clare, â ffos tua 450 troedfedd o amgylch, a chofnododd yr hanes fod y Saeson wedi’i dal cyn brwydr Craig y Dorth, ‘in which Owain Glyndwr defeated the royal forces and pursued them to the gate of Monmouth’.[[cite:cb38-lewis-terret]]"),
    ("-> battle-craig-y-dorth.html | Craig y Dorth, 1404",
     "-> battle-craig-y-dorth.html | Craig y Dorth, 1404"),
    ("## The Antiquaries at the Mound",
     "## Yr Hynafiaethwyr wrth y Domen"),
    ("The Cambrian Archaeological Association came to Trellech from Monmouth in 1857. Its members walked from the sundial to the mound and judged it ‘evidently a military work, formerly surmounted with a wooden structure’, with the fosse at its foot ‘tolerably perfect’. That evening the President called it ‘a simple military work, with its fosse and ditch surrounding the base, and its wooden superstructure on the summit’, and Mr Barnwell set it beside Tomen y Rhodwydd in Iâl, raised to guard a pass.[[cite:cb38-ac1857-terret]]",
     "Daeth Cymdeithas Hynafiaethau Cymru i Dryleg o Drefynwy yn 1857. Cerddodd yr aelodau o’r deial haul at y domen a barnu ei bod ‘evidently a military work, formerly surmounted with a wooden structure’, a’r ffos wrth ei throed yn weddol gyfan. Y noson honno galwodd y Llywydd hi’n waith milwrol syml, â’i ffos o amgylch ei gwaelod a’i hadeilad pren ar y copa, a gosododd Mr Barnwell hi ochr yn ochr â Thomen y Rhodwydd yn Iâl, a godwyd i warchod bwlch.[[cite:cb38-ac1857-terret]]"),
    ("The Association came again in August 1908, and its report, printed in 1909, gave the mound its full description. Colonel Morgan wrote that it was ‘a good specimen of a moated mound’; no trace of its bailey could be seen, but the farm buildings might have covered it. The top had been levelled, a small summer house had been built in the centre, and its stone floor could still be seen. The circle on the summit was 17 yards across, and Mr Rumsey had planted it with firs.[[cite:cb38-ac1909-terret]] The Royal Commission today reads the features on the top as the remains of that nineteenth-century summer house.[[cite:t3e-coflein-tumpterret]]",
     "Daeth y Gymdeithas eto ym mis Awst 1908, a rhoddodd ei hadroddiad, a argraffwyd yn 1909, ddisgrifiad llawn o’r domen. Ysgrifennodd y Cyrnol Morgan ei bod yn ‘a good specimen of a moated mound’; ni welid ôl ei beili, ond gallai adeiladau’r fferm fod wedi’i orchuddio. Roedd y pen wedi’i lefelu, tŷ haf bach wedi’i godi yn ei ganol, a’i lawr carreg i’w weld o hyd. Roedd y cylch ar y copa yn 17 llath ar draws, ac roedd Mr Rumsey wedi plannu ffynidwydd arno.[[cite:cb38-ac1909-terret]] Heddiw dehongla’r Comisiwn Brenhinol y nodweddion ar y copa fel olion y tŷ haf hwnnw o’r bedwaredd ganrif ar bymtheg.[[cite:t3e-coflein-tumpterret]]"),
    ("## Tump Terret Today",
     "## Twmpath Terret Heddiw"),
    ("Tump Terret still rises in the middle of Trellech, a steep, flat-topped mound with its ditch on the north, a scheduled monument in the care of the law.[[cite:cb38-cadw-terret]] From Harold’s Stones there is a clear line of sight to the mound, with the church of St Nicholas behind it.[[cite:trl-mcc-caa]] In one view stand the ancient stones of Gwent, the mound of the castle the de Clares raised in the Welsh uplands, and the church of the town that grew around it. The kings of Gwent gave their churches here, the princes of Wales fought for the March around it, and the people of Trellech carved its mound on their sundial as the first of their wonders.[[cite:cb38-ll-terret,cb38-lloyd-1231-terret,trl-sundial]]",
     "Mae Twmpath Terret yn dal i godi yng nghanol Tryleg, twmpath serth pen-gwastad â’i ffos ar y gogledd, heneb gofrestredig dan warchodaeth y gyfraith.[[cite:cb38-cadw-terret]] O Gerrig Harold mae golwg glir ar y domen, ag eglwys Sant Nicolas y tu ôl iddi.[[cite:trl-mcc-caa]] Mewn un olygfa saif hen feini Gwent, tomen y castell a gododd teulu de Clare yn ucheldir Cymru, ac eglwys y dref a dyfodd o’i gwmpas. Rhoddodd brenhinoedd Gwent eu heglwysi yma, ymladdodd tywysogion Cymru dros y Mers o’i chwmpas, a cherfiodd pobl Tryleg ei thomen ar eu deial haul yn gyntaf o’u rhyfeddodau.[[cite:cb38-ll-terret,cb38-lloyd-1231-terret,trl-sundial]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-trellech.html | Trellech",
     "-> town-trellech.html | Tryleg"),
    ("-> story-trellech-lost-town.html | Trellech: the Lost Town",
     "-> story-trellech-lost-town.html | Tryleg: y Dref Goll"),
    ("-> place-harolds-stones-trellech.html | Harold’s Stones",
     "-> place-harolds-stones-trellech.html | Cerrig Harold"),
    ("-> place-churchyard-crosses-of-dingestow-llangovan-and-trellech.html | The Churchyard Crosses of Dingestow, Llangovan and Trellech",
     "-> place-churchyard-crosses-of-dingestow-llangovan-and-trellech.html | Croesau Mynwentydd Llanddingad, Llangofen a Thryleg"),
    ("-> place-cantref-gwent-uwch-coed.html | Gwent Uwch Coed",
     "-> place-cantref-gwent-uwch-coed.html | Gwent Uwch Coed"),
    ("-> kings-gwent.html | The Kings of Gwent",
     "-> kings-gwent.html | Brenhinoedd Gwent"),
    ("-> place-usk-castle.html | Usk Castle",
     "-> place-usk-castle.html | Castell Brynbuga"),
    ("-> battle-craig-y-dorth.html | Craig y Dorth, 1404",
     "-> battle-craig-y-dorth.html | Craig y Dorth, 1404"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr",
     "-> person-owain-glyndwr.html | Owain Glyndŵr"),
    ("-> story-castles.html | The Castles of Wales",
     "-> story-castles.html | Cestyll Cymru"),
])

_PLACE_3 = ("tump-terret", "Tump Terret", "Twmpath Terret", "medieval", 51.74468, -2.72575, "1231", "castle", "",
         "The castle mound of the medieval town of Trellech in Gwent, on record in 1231 under the de Clares and counted on the village sundial of 1689 as the first of its three wonders.",
         "Tomen gastell tref ganoloesol Tryleg yng Ngwent, ar gofnod yn 1231 dan deulu de Clare, a’r gyntaf o dri rhyfeddod y pentref ar ei ddeial haul o 1689.")

_PHOTO_3 = {"tump-terret": ("Trellech - Tump Terret Castle Mound - geograph.org.uk - 473817.jpg",
                         "Tump Terret, the castle mound of the medieval town of Trellech",
                         "Twmpath Terret, tomen gastell tref ganoloesol Tryleg",
                         "Roy Parkhouse, CC BY-SA 2.0")}


PLACES = [_PLACE_1, _PLACE_2, _PLACE_3]

PHOTOS = {**_PHOTO_1, **_PHOTO_2, **_PHOTO_3}
