"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b31:
Nevern Castle (new place "nevern-castle", the castle on the spur above Saint Brynach's church; the village and church
have their own page "nanhyfer"), Painscastle (new place "painscastle-castle", Castell Paen in Elfael; the battle of 1198
is "painscastle" in the battles) and Pencoed Castle (new place "pencoed-castle", the castle and Tudor house by
Llanmartin near Newport, Monmouthshire). Same format as src/place_long_castle_b01.py, written as (English, Cymraeg)
pairs. None of the three had a place, LONG, GROW or ADD entry before, so nothing old was taken out.

Not written (15 December 2026): Owain Glyndŵr's Mount (it is the mound on the full page "glyndyfrdwy"); Pen y Bryn
(the house with a round tower at Abergwyngregyn, Cadw CN218; it is named on the "garthcelyn" page, and the RCAHMW
Caernarvonshire inventory that describes it cannot be opened here); Pen y Clawdd Castle (Cadw MM145, Crucorney) and
Penlle'r Castell (Cadw GM255, on Mynydd y Betws): no source that can be opened from here holds more than a line on
either.

New sources, prefix cb31-, each opened and read on 15 December 2026: J. E. Lloyd, A History of Wales (1911), vol. II
pp. 425, 576–580, 585–586, 645, 648, 675–677 and 736; Brut y Tywysogion (1860), pp. 15, 237, 241, 253 and 319; Gerald
of Wales, Itinerary, book II chapter 2, with Hoare's notes (1806); Richard Fenton, A Historical Tour through
Pembrokeshire (1811), pp. 529–530, 540–541, 543 and appendix p. 49; Jonathan Williams, The History of Radnorshire (1859),
pp. 207, 216 and 219–220; William Coxe, An Historical Tour in Monmouthshire (1801), pp. 30–33; John Webb, Memorials of
the Civil War ... as it affected Herefordshire (1879), vol. II p. 430; W. R. Williams, The Parliamentary History of
the Principality of Wales (1895), pp. 19, 100 and 174; Samuel Lewis, A Topographical Dictionary of Wales (1849,
British History Online: Nevern, Painscastle, Llanbedr-Painscastle). The Cadw keys give only what Cadw's own list of
scheduled monuments holds for each site (name, number, kind, period, community). Older keys reused for what their
notes say: cb10-lloyd-cemais, cb05-lloyd-1192, cb18-lloyd-elfael, cb18-lloyd-elfael-later, cb18-brut-colwyn,
cb18-brut-1197, cb18-jones-1403, mg-lloyd-pipton.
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
_BRUT = ("Brut y Tywysogion, ed. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "Brut y Tywysogion, gol. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_FENTON = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
           "Richard Fenton (Llundain: Longman, Hurst, Rees ac Orme, 1811); Internet Archive")
_GIR = ("Gerald of Wales, translated by Sir Richard Colt Hoare (London: William Miller, 1806); Internet Archive",
        "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare (Llundain: William Miller, 1806); Internet Archive")
_JWR = ("Jonathan Williams (Tenby: R. Mason, 1859); Internet Archive", "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859); Internet Archive")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_WEBB = ("John Webb, edited by T. W. Webb (London: Longmans, Green, 1879); Internet Archive",
         "John Webb, golygwyd gan T. W. Webb (Llundain: Longmans, Green, 1879); Internet Archive")
_WRW = ("W. R. Williams (Brecknock: Edwin Davies, 1895); Internet Archive", "W. R. Williams (Aberhonddu: Edwin Davies, 1895); Internet Archive")

_LLOYD_URL = _AO + "historyofwalesfr02lloyuoft"
_BRUT_URL = _AO + "brutytywysogiono00cara"

# ---------- Nevern Castle ----------
_s("cb31-cadw-nevern", "Cadw", "Cadw", "Castell Nanhyfer: scheduled monument PE160", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Castell Nanhyfer’, number PE160, as a medieval motte and bailey in the "
   "community of Nevern, Pembrokeshire.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Castell Nanhyfer’, rhif PE160, yn fwnt a beili canoloesol yng "
   "nghymuned Nanhyfer, Sir Benfro.",
   _SAM + "152")
_s("cb31-brut-nevern", "Brut y Tywysogion", "Brut y Tywysogion", "The Chronicle of the Princes, pp. 15, 237 and 241: Nant Nyfer and the castle of Nyfer", *_BRUT,
   "865 (p. 15): ‘Cynan, of Nant Nyver, died’. 1191 (p. 237): Einion o’r Porth was killed by his brother, ‘and the lord "
   "Rhys took the castle of Nyver’. 1194 (p. 241): the Lord Rhys built the castle of Rhaeadr Gwy the second time; ‘that "
   "year Rhys was seized by his sons and imprisoned; and Howel the Saxon released his father, by deceiving Maelgwn, son "
   "of Rhys. And then the sons of Cadwallon demolished the castle of Nyver, which was the property of Maelgwn, and the "
   "castle of Rhaiadr Gwy’.",
   "865 (t. 15): bu farw Cynan o Nant Nyfer. 1191 (t. 237): lladdwyd Einion o’r Porth gan ei frawd, ‘a’r arglwydd Rhys a "
   "oresgynnodd gastell Nyfer’. 1194 (t. 241): cododd yr Arglwydd Rhys gastell Rhaeadr Gwy yr eilwaith; ‘y flwyddyn "
   "honno daliwyd Rhys gan ei feibion a’i garcharu; a rhyddhaodd Hywel Sais ei dad drwy dwyllo Maelgwn ap Rhys. Ac yna "
   "dymchwelodd meibion Cadwallon gastell Nyfer, a oedd yn eiddo i Faelgwn, a chastell Rhaeadr Gwy’.",
   _BRUT_URL)
_s("cb31-lloyd-1194", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 578, 580 and 648: Nanhyfer, 1194–1195", *_LLOYD,
   "In 1194, ‘in a conflict between Hywel and Maelgwn and their father, the latter was defeated and captured, to find a "
   "prison in that castle of Nanhyfer, now held by Maelgwn, of which three years previously Rhys had deprived William "
   "fitz Martin’ (p. 578). Rhys did not long remain a prisoner; ‘Hywel Sais, with a keener sense of filial duty than his "
   "brother, had released him in despite of Maelgwn’. In 1195 William de Breos stormed St Clears and took many of Hywel "
   "Sais’s most trusty followers, and Hywel ‘destroyed the fortifications of Nanhyfer, lest this castle also should slip "
   "from his hands and the enemy thus be enabled to reconquer Cemais’ (p. 580). Note 185 (p. 648): Trefdraeth (Newport) "
   "‘had since 1195 taken the place of Nevern as the seat of the lords of Cemais’; the new borough was founded by "
   "William fitz Martin.",
   "Yn 1194, mewn ymrafael rhwng Hywel a Maelgwn a’u tad, trechwyd a daliwyd Rhys, a’i garcharu yng nghastell Nanhyfer, "
   "a oedd bellach yn nwylo Maelgwn, castell a ddygasai Rhys oddi ar William fitz Martin dair blynedd ynghynt (t. 578). Ni "
   "fu Rhys yn garcharor yn hir; rhyddhaodd Hywel Sais, ‘â mwy o ddyletswydd mab na’i frawd’, ef er gwaethaf Maelgwn. Yn "
   "1195 ymosododd William de Breos ar Sanclêr a dal llawer o ddilynwyr ffyddlonaf Hywel Sais, a dinistriodd Hywel "
   "amddiffynfeydd Nanhyfer rhag i’r castell hwn hefyd lithro o’i ddwylo ac i’r gelyn allu ailgoncro Cemais (t. 580). "
   "Nodyn 185 (t. 648): roedd Trefdraeth ‘er 1195 wedi cymryd lle Nanhyfer yn sedd arglwyddi Cemais’; William fitz "
   "Martin a sefydlodd y fwrdeistref newydd.",
   _LLOYD_URL)
_s("cb31-gir-nevern", "Gerald of Wales, Itinerary", "Gerallt Gymro, Hanes y Daith",
   "The Itinerary of Archbishop Baldwin through Wales, book II, chapter 2, and Hoare’s notes: Lanhever", *_GIR,
   "Gerald writes of ‘the principal castle of Cemmeis at Lanhever’: Rhys son of Gruffudd, urged by his son Gruffudd, "
   "took the castle of Lanhever from William son of Martin, his son-in-law, and gave it to Gruffudd; later it was taken "
   "from Gruffudd and given to his brother Maelgwn; about two years afterwards Rhys was taken prisoner by his sons in "
   "battle and confined in this same castle. Hoare’s note: the ‘castrum apud Lanhever’ was at Nevern, a small village "
   "between Newport and Cardigan on a little river of the same name, which reaches the sea at Newport; ‘on a hill "
   "immediately above the western side of the parish church, is the site of a large castle’.",
   "Mae Gerallt yn sôn am ‘brif gastell Cemais yn Llanhyfer’: cymerodd Rhys ap Gruffudd, ar anogaeth ei fab Gruffudd, "
   "gastell Llanhyfer oddi ar William fab Martin, ei fab-yng-nghyfraith, a’i roi i Ruffudd; wedyn fe’i cymerwyd oddi ar "
   "Ruffudd a’i roi i’w frawd Maelgwn; tua dwy flynedd wedyn daliwyd Rhys gan ei feibion mewn brwydr a’i gaethiwo yn yr "
   "un castell. Nodyn Hoare: roedd y ‘castrum apud Lanhever’ yn Nanhyfer, pentref bach rhwng Trefdraeth ac Aberteifi ar "
   "afon fechan o’r un enw sy’n cyrraedd y môr yn Nhrefdraeth; ‘ar fryn yn union uwchben ochr orllewinol eglwys y plwyf "
   "mae safle castell mawr’.",
   _AO + "itineraryofarchb02girauoft")
_s("cb31-fenton-castle", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 529–530 and 540–541: Nevern castle", *_FENTON,
   "pp. 529–530: Meurig, ‘Regulus of Dyved’, had his palace, it was said, at Nevern in Cemais, ‘occupying the site which "
   "Martin afterwards chose to erect his first castle on’; Pont Cynan over the Nevern most probably took its name from "
   "Cynan Nant Nyver, by whose death, the chronicle says, the Welsh had a great loss, as he was a valiant and successful "
   "opponent of the Saxons. pp. 540–541: above the village on a high hill, sheltered to the north by a higher ridge, "
   "are the slight remains or site of the castle, almost entirely defaced but with ‘marks of great extent and "
   "strength’; on one side the wall followed the edge of a rocky natural ravine, made steeper by art, and on the others "
   "ran ‘a deep foss hewn out of the solid rock’; it seemed to have been a square building with a bastion at each angle, "
   "two of them still to be traced; a castle existed here before the Norman invader of Cemais, who took and repaired it; "
   "only after Sir William Martin married a daughter of the Lord Rhys was the castle of Newport built and the new borough "
   "made, Nevern having been their temporary seat; Maelgwn ap Rhys imprisoned his father here; the castle of Llanhyver "
   "‘seems to have been from a very early period the chief palace of the reguli of Dyved’, and afterwards ‘a sort of "
   "heir-loom in the South Wales diadem, which the princes were jealous of, and quick to vindicate’, which might place "
   "the conduct of the Lord Rhys ‘in a new and more favourable light’ than Gerald gave it.",
   "tt. 529–530: dywedid bod llys Meurig, ‘brenin Dyfed’, yn Nanhyfer yng Nghemais, ‘ar y safle a ddewisodd Martin wedyn i "
   "godi ei gastell cyntaf’; cafodd Pont Cynan dros afon Nyfer ei henw yn ôl pob tebyg o Gynan Nant Nyfer, a’i farw, "
   "medd y cronicl, yn golled fawr i’r Cymry, gan ei fod yn wrthwynebydd dewr a llwyddiannus i’r Saeson. tt. 540–541: "
   "uwchben y pentref ar fryn uchel, a chefnen uwch yn ei gysgodi i’r gogledd, mae olion prin neu safle’r castell, wedi’u "
   "difwyno bron yn llwyr ond â ‘nodau maint a chryfder mawr’; ar un ochr dilynai’r mur ymyl ceunant creigiog naturiol, "
   "wedi’i wneud yn fwy serth, ac ar yr ochrau eraill rhedai ffos ddofn wedi’i naddu o’r graig; ymddengys iddo fod yn "
   "adeilad sgwâr â chadarnle ar bob cornel, a dau ohonynt i’w holrhain o hyd; roedd castell yma cyn dyfodiad goresgynnwr "
   "Normanaidd Cemais, a’i cymerodd a’i atgyweirio; dim ond wedi i Syr William Martin briodi merch yr Arglwydd Rhys y "
   "codwyd castell Trefdraeth a’r fwrdeistref newydd, a Nanhyfer cyn hynny’n gartref dros dro; carcharodd Maelgwn ap "
   "Rhys ei dad yma; ymddengys i gastell Llanhyfer fod ‘o gyfnod cynnar iawn yn brif lys brenhinoedd Dyfed’, ac wedyn yn "
   "fath o drysor etifeddol yng nghoron y De, a’r tywysogion yn eiddigeddus drosto ac yn barod i’w hawlio’n ôl, a allai "
   "ddangos ymddygiad yr Arglwydd Rhys mewn goleuni newydd a ffafriol.",
   _AO + "b22013179")
_s("cb31-fenton-borough", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, p. 543 and appendix p. 49: the borough of Nevern", *_FENTON,
   "p. 543: ‘Nevern, originally the chief borough, even after the creation of Newport, continued to belong to the high "
   "fee. It had a portreeve and courts for its government, and eighteen burgages’. Appendix p. 49, the account of the "
   "barony of Cemais: the lord ‘has two boroughs within the barony, namely Newport and Nevern’, with burgesses governed "
   "by their own reeves (‘Burgos duos habet infra Baroniam, viz. Newport et Nevern’).",
   "t. 543: ‘Nanhyfer, y fwrdeistref bennaf yn wreiddiol, hyd yn oed wedi creu Trefdraeth, a barhaodd i berthyn i’r "
   "ffi uchel. Roedd ganddi borthfaer a llysoedd i’w llywodraethu, a deunaw bwrdais-dir’. Atodiad t. 49, yr hanes am "
   "farwniaeth Cemais: mae gan yr arglwydd ‘ddwy fwrdeistref o fewn y farwniaeth, sef Trefdraeth a Nanhyfer’, a’u "
   "bwrdeisiaid dan eu swyddogion eu hunain (‘Burgos duos habet infra Baroniam, viz. Newport et Nevern’).",
   _AO + "b22013179")
_s("cb31-lewis-nevern", "Lewis, Topographical Dictionary", "Lewis, Geiriadur Topograffig",
   "A Topographical Dictionary of Wales: Nevern", *_LEWIS,
   "Nevern, a parish in the hundred of Kemmes, 2 miles east-north-east of Newport and 8 south-west by west of Cardigan, "
   "with 1,625 people; the name from the river, in Welsh Niver, ‘a number’, from the many streams that join to form it; "
   "Martin de Tours landed his troops at Fishguard and made himself master of the lordship of Kemmes, and to guard it "
   "‘he either erected a fortress at this place, or strengthened one previously built, which he made his residence’, "
   "and which went to his son William; William, having married the daughter of Rhys ap Gruffudd, left this seat of his "
   "father, ‘called Llanhyvor Castle, of which there are some remains on a hill above the church’, for one built on a "
   "grander scale at Newport; the parish reaches from the foot of the Preseli mountains to the shore of Cardigan bay; "
   "the church is said to have been founded in the sixth century by St Brynach.",
   "Nanhyfer, plwyf yng nghantref Cemais, 2 filltir i’r dwyrain-gogledd-ddwyrain o Drefdraeth ac 8 i’r de-orllewin o "
   "Aberteifi, â 1,625 o bobl; daw’r enw o’r afon, Nyfer, ‘nifer’, o’r llu nentydd sy’n ymuno i’w ffurfio; glaniodd "
   "Martin de Tours ei filwyr yn Abergwaun a meistroli arglwyddiaeth Cemais, ac i’w gwarchod naill ai codi caer yma neu "
   "gryfhau un a godwyd o’r blaen, a’i gwneud yn gartref iddo, ac aeth hi i’w fab William; gadawodd William, wedi priodi "
   "merch Rhys ap Gruffudd, y sedd hon, ‘a elwid Castell Llanhyfer, y mae rhai olion ohono ar fryn uwchben yr eglwys’, am "
   "un fwy ysblennydd yn Nhrefdraeth; mae’r plwyf yn ymestyn o droed mynyddoedd y Preseli i lan bae Ceredigion; dywedir "
   "i’r eglwys gael ei sefydlu yn y chweched ganrif gan Sant Brynach.",
   _BHO + "pp242-255")

# ---------- Painscastle ----------
_s("cb31-cadw-pains", "Cadw", "Cadw", "Pain’s Castle: scheduled monument RD006", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Pain’s Castle’, number RD006, as a medieval motte and bailey in the "
   "community of Painscastle, Powys.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Pain’s Castle’, rhif RD006, yn fwnt a beili canoloesol yng "
   "nghymuned Painscastle, Powys.",
   _SAM + "1902")
_s("cb31-lewis-pains", "Lewis, Topographical Dictionary", "Lewis, Geiriadur Topograffig",
   "A Topographical Dictionary of Wales: Painscastle", *_LEWIS,
   "Painscastle, a hamlet and small village in the parish of Llanbedr-Painscastle, hundred of Painscastle, county of "
   "Radnor, 6 miles north-west by west of Hay; in a vale near the northern bank of the Bachwy stream, ‘which nearly "
   "encircles the village’; once of much greater importance, with a castle and a market; the market had ceased, but "
   "fairs were held on 12 May, 22 September and 15 December for cattle, sheep and horses; a polling-place for the "
   "county; the castle, ‘once so considerable as to give name both to the village and hundred’, had no vestige left "
   "but ‘the moat that surrounds the site, near the north-western extremity of the village’.",
   "Painscastle, pentrefan a phentref bach ym mhlwyf Llanbedr Castell-paen, cantref Painscastle, sir Faesyfed, 6 milltir "
   "i’r gogledd-orllewin o’r Gelli; mewn dyffryn ger glan ogleddol nant Bachwy, ‘sydd bron â chylchu’r pentref’; bu "
   "unwaith yn llawer pwysicach, â chastell a marchnad; daethai’r farchnad i ben, ond cynhelid ffeiriau ar 12 Mai, 22 "
   "Medi a 15 Rhagfyr i wartheg, defaid a cheffylau; lle pleidleisio i’r sir; nid oedd dim ar ôl o’r castell, ‘a fu "
   "unwaith mor bwysig nes rhoi ei enw i’r pentref a’r cantref’, ond y ffos sy’n amgylchu’r safle, ger pen gogledd-"
   "orllewinol y pentref.",
   _BHO + "pp274-299")
_s("cb31-lewis-llanbedr", "Lewis, Topographical Dictionary", "Lewis, Geiriadur Topograffig",
   "A Topographical Dictionary of Wales: Llanbedr-Painscastle", *_LEWIS,
   "The parish takes its name from Pain’s Castle, said to have been built by a Norman baron named De Paine, who won "
   "the hundred of Lower Elvael about the time that Bernard Newmarch took Brycheiniog; it occupied the summit of a "
   "steep mound on which the Welsh had earlier raised a strong rampart, ‘termed Caer yn Elvael’, a name changed on the "
   "building of the castle to Pain’s Castle or Elvael Castle; De Paine built a village at the foot of the hill, which "
   "rose into importance and received the grant of a market; the castle passed to the Mortimers and then to William "
   "de Breos; ‘about the end of the twelfth century it was taken from that powerful Norman baron by Rhŷs ab Grufydd, "
   "soon after his capture of Radnor Castle’; nothing remains but the moat; the parish has about 4,000 acres, with "
   "Boughlyn Pool, a sheet of water about a mile round, and its church is dedicated to St Peter.",
   "Mae’r plwyf yn cael ei enw o Gastell Paen, y dywedir i farwn Normanaidd o’r enw De Paine ei godi, a enillodd "
   "gantref Elfael Is Mynydd tua’r adeg y cipiodd Bernard Newmarch Frycheiniog; safai ar ben twmpath serth lle codasai’r "
   "Cymry ragfur cryf o’r blaen, ‘a elwid Caer yn Elfael’, enw a newidiwyd pan godwyd y castell yn Gastell Paen neu "
   "Gastell Elfael; cododd De Paine bentref wrth droed y bryn, a gododd yn bwysig a chael hawl i farchnad; aeth y "
   "castell i’r teulu Mortimer ac yna i William de Breos; ‘tua diwedd y ddeuddegfed ganrif fe’i cymerwyd oddi ar y barwn "
   "Normanaidd nerthol hwnnw gan Rhys ap Gruffudd, yn fuan wedi iddo gipio Castell Maesyfed’; nid oes dim ar ôl ond y "
   "ffos; mae tua 4,000 erw yn y plwyf, gyda Llyn Bychllyn, llyn tua milltir o’i amgylch, ac mae ei eglwys wedi’i "
   "chysegru i Sant Pedr.",
   _BHO + "pp478-493")
_s("cb31-will-pains", "Williams, Radnorshire", "Williams, Sir Faesyfed", "The History of Radnorshire, pp. 207, 216 and 219–220: Pain’s Castle", *_JWR,
   "p. 207: Bernard de Newmarch and ‘Paganus de Cadurcis, or Payne of Cahours’, crossed the Wye and took Glasbury and "
   "Pain’s Castle, and built a strong fortress ‘called after the name of its founder’, which in time gave its name to the "
   "hundred; Pain was later killed in a tournament and buried in Gloucester beside Bernard, under a stone reading ‘Hic "
   "jacet Paganus de Cadurcis’; the land passed to his son Thomas, whose only daughter carried it by marriage to the "
   "family of De Braos. p. 216: an old earthwork about two miles and a half to the east seemed better placed to surprise "
   "an enemy busy at the siege of Pain’s Castle. pp. 219–220: Pain’s Castle is a township united with Llanbedr; in 1801 "
   "it had 78 people; the town had four streets crossing at right angles, with old farmhouses, one called the Castle; "
   "the site of the castle was well chosen to command the country round; it had ‘a very lofty keep, or citadel, "
   "surrounded by a moat twenty feet deep, and encompassing an area of an acre and a half’, and an outer entrenchment "
   "enclosing about twelve acres, its eastern part covered with buildings; it lacked water to fill its trenches; it was "
   "begun by Paganus about 1130 and completed by his son Thomas; it was often taken and retaken in the Welsh wars, "
   "‘particularly by Prince Rhys’, and besieged by Gwenwynwyn, lord of Powys; little was left but a few loose fragments "
   "of its outer walls.",
   "t. 207: croesodd Bernard de Newmarch a ‘Paganus de Cadurcis, neu Payne o Cahors’, afon Gwy a chipio’r Clas a "
   "Chastell Paen, a chodi caer gref ‘a enwyd ar ôl ei sylfaenydd’, a roddodd ei henw i’r cantref ymhen amser; lladdwyd "
   "Paen wedyn mewn twrnamaint a’i gladdu yng Nghaerloyw wrth ochr Bernard, dan garreg ‘Hic jacet Paganus de "
   "Cadurcis’; aeth y tir i’w fab Thomas, a’i unig ferch a’i dug drwy briodas i deulu De Braos. t. 216: roedd hen "
   "wrthglawdd tua dwy filltir a hanner i’r dwyrain mewn lle gwell i synnu gelyn a fyddai’n brysur yn gwarchae ar "
   "Gastell Paen. tt. 219–220: mae Castell Paen yn drefgordd wedi’i huno â Llanbedr; yn 1801 roedd 78 o bobl yno; roedd "
   "pedair stryd yn y dref yn croesi ar ongl sgwâr, gyda hen ffermdai, un o’r enw y Castell; dewiswyd safle’r castell yn "
   "dda i reoli’r wlad o’i gwmpas; roedd iddo ‘orthwr neu gadarnle uchel iawn, â ffos ugain troedfedd o ddyfnder o’i "
   "amgylch, yn amgáu erw a hanner’, a gwrthglawdd allanol yn amgáu tua deuddeg erw, a’i ran ddwyreiniol dan adeiladau; "
   "nid oedd dŵr i lenwi’r ffosydd; fe’i dechreuwyd gan Paganus tua 1130 a’i orffen gan ei fab Thomas; fe’i cymerwyd a’i "
   "ailgymryd yn aml yn rhyfeloedd Cymru, ‘yn enwedig gan y Tywysog Rhys’, a gwarchaeodd Gwenwynwyn, arglwydd Powys, "
   "arno; nid oedd ond ychydig ddarnau rhydd o’i furiau allanol ar ôl.",
   _AO + "historyradnorsh00willgoog")
_s("cb31-lloyd-maud", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 585–586 and 675, notes 56 and 115: Castle Maud", *_LLOYD,
   "Castell Paen, in the valley of the Machawy, was ‘known to the English as “Castrum Matildis” or Castle Maud, no "
   "doubt because it had been stoutly defended against a Welsh attack in 1195 by Maud of St. Valery, the Amazonian wife "
   "of its builder and lord’ (pp. 585–586). Note 56 (p. 586): Camden took ‘Matildis castrum’ to be Colwyn, but the "
   "English and Welsh records of 1198 and 1231 show it was Painscastle; Breconshire tradition kept a lively image of "
   "‘Moll Walbee’, who was believed to have built Hay Castle in a single night. Note 115 (p. 675): the ‘castrum "
   "Matildis’ of the rolls (‘castellum Matildis’ in Wendover, ‘castellum Maud’ in the Tewkesbury annals) is ‘(k)astell "
   "paen’ in Brut y Tywysogion and ‘castellum payn’ in the Chester annals.",
   "Câi Castell Paen, yn nyffryn Machawy, ei adnabod gan y Saeson fel ‘Castrum Matildis’ neu Gastell Maud, am iddo gael "
   "ei amddiffyn yn gadarn rhag ymosodiad gan y Cymry yn 1195 gan Maud de St Valery, gwraig ei adeiladydd a’i arglwydd "
   "(tt. 585–586). Nodyn 56 (t. 586): credai Camden mai Colwyn oedd ‘Matildis castrum’, ond dengys cofnodion Saesneg a "
   "Chymraeg 1198 a 1231 mai Castell Paen ydoedd; cadwodd traddodiad Brycheiniog ddarlun byw o ‘Moll Walbee’, y credid "
   "iddi godi Castell y Gelli mewn un noson. Nodyn 115 (t. 675): ‘castrum Matildis’ y rholiau (‘castellum Matildis’ yn "
   "Wendover, ‘castellum Maud’ yn annalau Tewkesbury) yw ‘(k)astell paen’ ym Mrut y Tywysogion a ‘castellum payn’ yn "
   "annalau Caer.",
   _LLOYD_URL)
_s("cb31-lloyd-1231", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, pp. 675–677: Henry III at Painscastle, 1231", *_LLOYD,
   "In 1231, instead of marching on Llywelyn, the king’s advisers settled down to build a fortress and chose "
   "Painscastle, in Lower Elfael, ‘a spot continually in debate between the Welsh and the house of Breos’, no doubt for "
   "its nearness to Llywelyn’s recent gain of Builth; the army stayed there from 30 July to 22 September while the old "
   "timber defences of ‘Matilda’s Castle’ were ‘elegantly rebuilt in stone and mortar’ (p. 675). One skirmish is "
   "recorded, ‘fought probably on the Wye near Hay’, in which, with the help of a trick played upon the English by a "
   "monk of Cwm Hir, Llywelyn ‘scored a signal success’; Henry burned one of the abbey’s granges and forced the abbot to "
   "pay a fine of 300 marks; when the king withdrew with the approach of winter ‘he had done little to humble the pride "
   "of Llywelyn’, and the new fortress, though imposing, did not stop the prince harrying the lands of the priory of "
   "Leominster (p. 676). Earl Ranulf of Chester ‘had championed his cause at Painscastle in the king’s councils’ and, "
   "effecting nothing, had left the siege (p. 677).",
   "Yn 1231, yn lle gorymdeithio yn erbyn Llywelyn, ymroddodd cynghorwyr y brenin i godi caer a dewis Castell Paen, yn "
   "Elfael Is Mynydd, ‘lle y bu dadlau parhaus amdano rhwng y Cymry a theulu Breos’, oherwydd ei agosrwydd at Lanfair-ym-"
   "Muallt, a enillasai Llywelyn yn ddiweddar; arhosodd y fyddin yno o 30 Gorffennaf hyd 22 Medi tra ailgodwyd hen "
   "amddiffynfeydd pren ‘Castell Matilda’ yn gain ‘mewn carreg a morter’ (t. 675). Cofnodir un ysgarmes, a ymladdwyd yn "
   "ôl pob tebyg ar lan Gwy ger y Gelli, lle enillodd Llywelyn lwyddiant nodedig gyda help tric a chwaraeodd mynach o "
   "Gwm-hir ar y Saeson; llosgodd Harri un o ysguboriau’r abaty a gorfodi’r abad i dalu dirwy o 300 marc; pan giliodd y "
   "brenin wrth i’r gaeaf nesáu, ‘ychydig a wnaethai i ddarostwng balchder Llywelyn’, ac nid ataliodd y gaer newydd, er "
   "mor drawiadol, y tywysog rhag anrheithio tiroedd priordy Llanllieni (t. 676). Roedd yr Iarll Ranulf o Gaer wedi "
   "dadlau achos Llywelyn yng Nghastell Paen yng nghynghorau’r brenin ac, heb ennill dim, wedi gadael y gwarchae (t. 677).",
   _LLOYD_URL)
_s("cb31-brut-1231", "Brut y Tywysogion", "Brut y Tywysogion", "The Chronicle of the Princes, p. 319: 1231", *_BRUT,
   "1231: Maelgwn son of Rhys died at Llanerch Aeron and was buried in the chapter house at Strata Florida; ‘that year, "
   "king Henry built Pain’s Castle in Elvael’; then, because of a quarrel between Llywelyn son of Iorwerth and the king, "
   "Llywelyn burned the town and castle of Baldwin, and Maes Hyfaidd, and the Hay, and Aberhonddu, and razed the "
   "castles to the ground; from there he went into Gwent and reduced Caerleon to ashes.",
   "1231: bu farw Maelgwn ap Rhys yn Llannerch Aeron a’i gladdu yng nghabidyldy Ystrad Fflur; ‘y flwyddyn honno adeiladodd "
   "Harri frenin gastell Paen yn Elfael’; yna, oherwydd ymrafael rhwng Llywelyn ab Iorwerth a’r brenin, llosgodd "
   "Llywelyn dref a chastell Baldwin, a Maesyfed, a’r Gelli, ac Aberhonddu, a bwrw’r cestyll i’r llawr; oddi yno aeth i "
   "Went a llosgi Caerllion yn lludw.",
   _BRUT_URL)
_s("cb31-lloyd-tony", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales, vol. II, p. 736, note: Painscastle and the Tonys", *_LLOYD,
   "‘Henry gave Painscastle in 1233 to Ralph Tony as his lawful inheritance’; in 1239 Ralph died at sea, leaving his "
   "heir Roger under age; Painscastle was later entrusted to the keeping of the Earl of Hereford (20 June 1251); Roger "
   "died in 1264, in possession of the castle and its appurtenances.",
   "‘Rhoddodd Harri Gastell Paen yn 1233 i Ralph Tony fel ei etifeddiaeth gyfreithlon’; yn 1239 bu farw Ralph ar y môr, "
   "gan adael ei etifedd Roger dan oed; wedyn ymddiriedwyd Castell Paen i ofal Iarll Henffordd (20 Mehefin 1251); bu farw "
   "Roger yn 1264, yn dal y castell a’i eiddo.",
   _LLOYD_URL)

# ---------- Pencoed Castle ----------
_s("cb31-cadw-pencoed", "Cadw", "Cadw", "Pencoed Castle: scheduled monument MM274", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Pencoed Castle’, number MM274, as a medieval castle in the community of "
   "Langstone, Newport.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Pencoed Castle’, rhif MM274, yn gastell canoloesol yng nghymuned "
   "Langstone, Casnewydd.",
   _SAM + "3884")
_s("cb31-cadw-pencoedmoat", "Cadw", "Cadw", "Moated Site 250m SW of Pencoed Castle: scheduled monument MM201", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Moated Site 250m SW of Pencoed Castle’, number MM201, as a medieval "
   "moated site in the community of Langstone, Newport.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Moated Site 250m SW of Pencoed Castle’, rhif MM201, yn safle â "
   "ffos ganoloesol yng nghymuned Langstone, Casnewydd.",
   _SAM + "3141")
_s("cb31-coxe-pencoed", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 5, pp. 30–33: the castles of Wentwood and Pencoed", *_COXE,
   "p. 30: the author of the Secret Memoirs of Monmouthshire wrote that ‘there were six castles that compass the forest "
   "or chase of Wentwood, as Dinham, Penhow, Pencoed, Lanvaches, Lanvaire, and Castrogy castles, the seats of, or "
   "belonging to some of the principal tenants of Wentwood’; Coxe thought most were built by the family of Clare to "
   "secure their conquests ‘by a chain of small fortresses, or castellated mansions’. pp. 32–33: Pencoed (‘Pen y Coed, "
   "or the eminence of the woods’) stands south of the high road from Chepstow to Newport, about two miles south-west "
   "of Penhow and five from Caerwent, at the end of a hilly and wooded district near Caldicot Level, with a wide view of "
   "the Bristol Channel and the hills of Somerset and Gloucestershire; it seemed the most ancient of these fortresses; "
   "its chief remains were ‘a gateway with circular arches, flanked by two narrow pentagon turrets, a round embattled "
   "tower, and parts of the ancient wall’; the gateway led into the courtyard of the mansion, which had been the area of "
   "the castle; part of the house was formed from the old castle and part built later, of great size, the size and "
   "height of its rooms showing ‘traces of former magnificence’, with an elegant Gothic porch; it had become a farmhouse; "
   "in 1270 Sir Richard Moore had a right by charter to house-bote and hey-bote for his house at Pencoed; in the 15th "
   "century it was held by a younger branch of the Morgans of Tredegar until the early 17th century, when Sir Walter "
   "Montague owned it; he was sheriff of Monmouthshire in 1608 and by his will of 1614 left an estate to found a "
   "hospital for 10 or 12 poor people and £10 a year for a clergyman to hold service once a month in the chapel of "
   "Pencoed Castle; the hospital was founded but no chaplain was ever provided; the castle went back to the Morgans, and "
   "Sir Edward Morgan was one of the gentlemen who in the reign of Charles I opposed the inclosure of the chase of "
   "Wentwood; he was buried in 1648 in the chapel of Itton (his epitaph gives his death on 11 July 1648); later owners "
   "were Sir Rowland Gwynn, who conveyed it by deeds of 27 and 28 April 1701 to John Jeffreys, whose son sold it in 1749 "
   "to Admiral Matthews, and Colonel Wood of Piercefield, who bought it from John Matthews of Llandaff; Sir Walter "
   "Montague and his lady were buried under an alabaster tomb in the parish church of Llanmartin, by then broken; in the "
   "Morgan pedigree, Sir Morgan John of Tredegar married Mary, daughter of Sir T. Morgan of Pencoed.",
   "t. 30: ysgrifennodd awdur Secret Memoirs of Monmouthshire fod ‘chwe chastell o amgylch fforest neu helfa Coed "
   "Gwent, sef Dinham, Pen-hw, Pencoed, Llanfaches, Llanfair a Chastrogi’, cartrefi rhai o brif denantiaid Coed Gwent; "
   "credai Coxe mai teulu Clare a gododd y rhan fwyaf i ddiogelu eu concwest â chadwyn o gaerau bach neu blasau "
   "castellog. tt. 32–33: saif Pencoed (‘Pen y Coed, sef copa’r coedydd’) i’r de o’r briffordd o Gas-gwent i Gasnewydd, "
   "tua dwy filltir i’r de-orllewin o Ben-hw a phump o Gaer-went, ar ben ardal fryniog a choediog ger Gwastadedd "
   "Cil-y-coed, gyda golygfa eang o Fôr Hafren a bryniau Gwlad yr Haf a Swydd Gaerloyw; ymddangosai’n hynaf o’r caerau "
   "hyn; ei brif olion oedd porth â bwâu crwn rhwng dau dyred cul pumochrog, tŵr crwn â bylchfuriau, a rhannau o’r hen "
   "fur; arweiniai’r porth i fuarth y plasty, a fu’n gwrt y castell; ffurfiwyd rhan o’r tŷ o’r hen gastell a chodwyd "
   "rhan yn ddiweddarach, yn fawr iawn, a maint ac uchder ei ystafelloedd yn dangos olion hen ysblander, gyda chyntedd "
   "Gothig cain; aethai’n ffermdy; yn 1270 roedd gan Syr Richard Moore hawl drwy siarter i bren tŷ a phren gwrych at ei "
   "dŷ ym Mhencoed; yn y 15fed ganrif fe’i daliwyd gan gangen iau o deulu Morgan Tredegar hyd ddechrau’r 17eg ganrif, "
   "pan oedd Syr Walter Montague yn berchen arno; roedd yn siryf Sir Fynwy yn 1608 a thrwy ei ewyllys yn 1614 gadawodd "
   "ystad i sefydlu ysbyty i 10 neu 12 o dlodion a £10 y flwyddyn i offeiriad gynnal gwasanaeth unwaith y mis yng "
   "nghapel Castell Pencoed; sefydlwyd yr ysbyty ond ni chafwyd caplan erioed; aeth y castell yn ôl i deulu Morgan, ac "
   "roedd Syr Edward Morgan yn un o’r boneddigion a wrthwynebodd gau helfa Coed Gwent yn nheyrnasiad Siarl I; fe’i "
   "claddwyd yn 1648 yng nghapel Llanddinol (rhydd ei feddargraff ei farw ar 11 Gorffennaf 1648); perchnogion diweddarach "
   "oedd Syr Rowland Gwynn, a’i trosglwyddodd drwy weithredoedd 27 a 28 Ebrill 1701 i John Jeffreys, a’i fab a’i "
   "gwerthodd yn 1749 i’r Llyngesydd Matthews, a’r Cyrnol Wood o Piercefield, a’i prynodd gan John Matthews o Landaf; "
   "claddwyd Syr Walter Montague a’i wraig dan feddrod alabastr yn eglwys blwyf Llanfarthin, a oedd erbyn hynny wedi "
   "torri; yn ach teulu Morgan, priododd Syr Morgan John o Dredegar Mary, merch Syr T. Morgan o Bencoed.",
   _AO + "historicaltourin00coxe")
_s("cb31-sheriffs-pencoed", "Historical Traditions, Newport", "Traddodiadau Hanesyddol, Casnewydd",
   "Historical Traditions and Facts relating to Newport and Caerleon (Newport: W. N. Johns, 1880), list of sheriffs, pp. 82–84",
   "A member of the Caerleon and Monmouthshire Antiquarian Society; Internet Archive",
   "Aelod o Gymdeithas Hynafiaethol Caerllion a Sir Fynwy; Internet Archive",
   "The list of sheriffs of Monmouthshire gives ‘1549 — Sir Thomas ap Morgan, Knight, Pencoed (also in 1560)’ and "
   "‘1560 — Sir Thomas Morgan, Knight, Pencoed’, and ‘1609 — Walter Montagu, Pencoed’, with a note from Coxe on his "
   "hospital and the chapel of Pencoed Castle.",
   "Mae rhestr siryfion Sir Fynwy yn rhoi ‘1549 — Sir Thomas ap Morgan, Knight, Pencoed (also in 1560)’ a ‘1560 — Sir "
   "Thomas Morgan, Knight, Pencoed’, a ‘1609 — Walter Montagu, Pencoed’, gyda nodyn o Coxe am ei ysbyty a chapel Castell "
   "Pencoed.",
   _AO + "historicaltradi00coungoog")
_s("cb31-webb-pencoed", "Webb, Civil War in Herefordshire", "Webb, y Rhyfel Cartref yn Swydd Henffordd",
   "Memorials of the Civil War ... as it affected Herefordshire, vol. II, p. 430 (note to ii. 282)", *_WEBB,
   "The pamphlet The Gallant Siege (dated 25 May, printed 30 May) tells that ‘Sir T. Williams had drawn 80 men from "
   "Llangibby and as many from Pencoed Castle, with 150 from Chepstow, to garrison Usk’, while Kyrle had a party of horse "
   "and foot near Raglan and Birch was before Goodrich.",
   "Mae’r pamffled The Gallant Siege (dyddiedig 25 Mai, argraffwyd 30 Mai) yn dweud bod Syr T. Williams wedi tynnu 80 o "
   "wŷr o Langybi a chynifer o Gastell Pencoed, gyda 150 o Gas-gwent, i warchod Brynbuga, tra bod gan Kyrle fintai o "
   "wŷr meirch a thraed ger Rhaglan a Birch o flaen Goodrich.",
   _AO + "cu31924088001338")
_s("cb31-wrw-pencoed", "Williams, Parliamentary History", "Williams, Hanes Seneddol",
   "The Parliamentary History of the Principality of Wales, pp. 19, 100 and 174: Jeffreys, Matthews and Gwynne", *_WRW,
   "p. 19: John Jeffreys, fourth son of Watkin Jeffreys of the Bailie, Trecastle, and brother of Sir Jeffrey Jeffreys, a London merchant, also MP for Marlborough 1701–2 and 1705–8, bailiff of Brecon 1695 and 1711, alderman 1689 and 1696, high sheriff of Brecknockshire 1709, MP for Radnorshire 1692–8 and for Brecknockshire 1702–5, ‘bought "
   "Pencoed Castle from Sir Rowland Gwynne by deeds dated 27 and 28 April 1701’, bought the manor of Caerwent the same "
   "year from Sir John Williams of Llangibby, and died at Richmond on 20 October 1715, leaving a charity to the poor of "
   "Llywel; ‘his son sold Pencoed and Caerwent in 1749 to Adm. Thomas Matthews of Llandaff’. p. 100: Thomas Matthews of "
   "Llandaff, elder son of Brigadier-General Edward Matthews of Llandaff, entered the Royal Navy, captain 1703, rear admiral 1727, resident commissioner of the navy at Chatham dockyard 1736–42, commander of a squadron of 12 men-of-war for the West Indies in July 1738, vice admiral of the red February 1742, admiral of the blue August 1743, commander-in-chief of the Mediterranean fleet and minister to Sardinia and the Italian states 1742–4, MP for Glamorgan 1745–7 and Carmarthen from 1747 "
   "until ‘his death at Pencoed Castle, co. Mon., 2 Oct. 1751’; he built Llandaff Court, ‘now the Bishop’s Palace’, and "
   "was a man ‘of undoubted bravery’. p. 174: Sir Rowland Gwynne, knighted 28 May 1680, MP for Radnorshire 1679–81 and "
   "1689–90 and for Brecknockshire, chairman of the Commons committee of privileges and elections 1698–1702, sold Pencoed "
   "Castle to John Jeffreys by the deeds of 27 and 28 April 1701; Macaulay called him ‘an honest country gentleman, and "
   "a sturdy Whig’.",
   "t. 19: prynodd John Jeffreys, pedwerydd mab Watkin Jeffreys o’r Bailie, Trecastell, a brawd Syr Jeffrey Jeffreys, masnachwr yn Llundain, AS Marlborough hefyd 1701–2 a 1705–8, beili Aberhonddu 1695 a 1711, henadur 1689 a 1696, siryf sir Frycheiniog 1709, AS sir Faesyfed 1692–8 a sir Frycheiniog 1702–5, "
   "Gastell Pencoed gan Syr Rowland Gwynne drwy weithredoedd 27 a 28 Ebrill 1701, a maenor Caer-went yr un flwyddyn gan "
   "Syr John Williams o Langybi, a bu farw yn Richmond ar 20 Hydref 1715, gan adael elusen i dlodion Llywel; gwerthodd ei "
   "fab Bencoed a Chaer-went yn 1749 i’r Llyngesydd Thomas Matthews o Landaf. t. 100: Thomas Matthews o Landaf, "
   "mab hynaf y Brigadydd-Gadfridog Edward Matthews o Landaf, a ymunodd â’r Llynges Frenhinol, capten 1703, llyngesydd cefn 1727, comisiynydd y llynges yn iard longau Chatham 1736–42, pennaeth sgwadron o 12 llong ryfel i India’r Gorllewin ym mis Gorffennaf 1738, is-lyngesydd y coch Chwefror 1742, llyngesydd y glas Awst 1743, pennaeth llynges Môr y Canoldir a gweinidog i Sardinia a gwladwriaethau’r Eidal 1742–4, AS Morgannwg 1745–7 a Chaerfyrddin o 1747 hyd ei farw yng "
   "Nghastell Pencoed, Sir Fynwy, ar 2 Hydref 1751; cododd Lys Llandaf, sef Plas yr Esgob bellach, ac roedd yn ddyn ‘o "
   "ddewrder diamheuol’. t. 174: Syr Rowland Gwynne, a urddwyd yn farchog ar 28 Mai 1680, AS sir Faesyfed 1679–81 a "
   "1689–90 a sir Frycheiniog, cadeirydd pwyllgor breintiau ac etholiadau Tŷ’r Cyffredin 1698–1702, a werthodd Gastell "
   "Pencoed i John Jeffreys drwy weithredoedd 27 a 28 Ebrill 1701; galwodd Macaulay ef yn ŵr bonheddig gonest o’r wlad "
   "ac yn Chwig cadarn.",
   _AO + "cu31924030498939")


LONG["nevern-castle"] = _page([
    ("Nevern Castle, Castell Nanhyfer, stands on a high spur above the village of Nevern in north Pembrokeshire, looking down on the church of Saint Brynach.[[cite:cb31-cadw-nevern,cb10-lloyd-cemais]] It was the first head of the Norman lordship of Cemais. In 1191 the Lord Rhys took it, and for a few short years it was a castle of the princes of Deheubarth.[[cite:cb10-lloyd-cemais,cb31-brut-nevern]]",
     "Saif Castell Nanhyfer ar gefnen uchel uwchben pentref Nanhyfer yng ngogledd Sir Benfro, yn edrych i lawr ar eglwys Sant Brynach.[[cite:cb31-cadw-nevern,cb10-lloyd-cemais]] Hwn oedd pen cyntaf arglwyddiaeth Normanaidd Cemais. Yn 1191 cipiodd yr Arglwydd Rhys ef, ac am ychydig flynyddoedd byr bu’n gastell i dywysogion Deheubarth.[[cite:cb10-lloyd-cemais,cb31-brut-nevern]]"),
    ("|| Stands | On a spur above Saint Brynach’s church, Nevern, Pembrokeshire[[cite:cb31-gir-nevern,cb31-lewis-nevern]]",
     "|| Saif | Ar gefnen uwchben eglwys Sant Brynach, Nanhyfer, Sir Benfro[[cite:cb31-gir-nevern,cb31-lewis-nevern]]"),
    ("|| Kind | Motte and bailey[[cite:cb31-cadw-nevern]]",
     "|| Math | Mwnt a beili[[cite:cb31-cadw-nevern]]"),
    ("|| Head of Cemais | From about 1115, under Robert fitz Martin[[cite:cb10-lloyd-cemais]]",
     "|| Pen Cemais | O tua 1115, dan Robert fitz Martin[[cite:cb10-lloyd-cemais]]"),
    ("|| Taken | By the Lord Rhys in 1191[[cite:cb31-brut-nevern]]",
     "|| Cipiwyd | Gan yr Arglwydd Rhys yn 1191[[cite:cb31-brut-nevern]]"),
    ("|| Protected | Scheduled monument PE160[[cite:cb31-cadw-nevern]]",
     "|| Gwarchodir | Heneb gofrestredig PE160[[cite:cb31-cadw-nevern]]"),
    ("## The Valley of the Nyfer",
     "## Dyffryn Nyfer"),
    ("The castle takes its name from the parish, and the parish from its river. Samuel Lewis wrote that the Nyfer is named from the Welsh word for ‘a number’, because so many small streams run together to make it. The parish is very large. It reaches from the foot of the Preseli mountains to the shore of Cardigan Bay.[[cite:cb31-lewis-nevern]]",
     "Mae’r castell yn cael ei enw o’r plwyf, a’r plwyf o’i afon. Ysgrifennodd Samuel Lewis fod Nyfer wedi’i henwi o’r gair ‘nifer’, am fod cynifer o nentydd bach yn rhedeg ynghyd i’w ffurfio. Mae’r plwyf yn fawr iawn. Mae’n ymestyn o droed mynyddoedd y Preseli i lan bae Ceredigion.[[cite:cb31-lewis-nevern]]"),
    ("The valley was a home of the Cymry long before any castle rose in it. The chronicle of the princes records that in AD 865 Cynan of Nant Nyfer died.[[cite:cb31-brut-nevern]] Richard Fenton, who toured Pembrokeshire in the early 19th century, believed that Pont Cynan, the bridge over the Nyfer, took its name from him. He added that the chronicle counted Cynan’s death a great loss to the Cymry, for he was a brave and successful fighter against the Saxons.[[cite:cb31-fenton-castle]]",
     "Bu’r dyffryn yn gartref i’r Cymry ymhell cyn i unrhyw gastell godi ynddo. Mae cronicl y tywysogion yn cofnodi i Gynan o Nant Nyfer farw yn 865 OC.[[cite:cb31-brut-nevern]] Credai Richard Fenton, a deithiodd drwy Sir Benfro ddechrau’r 19eg ganrif, mai ohono ef y cafodd Pont Cynan, y bont dros Nyfer, ei henw. Ychwanegodd fod y cronicl yn cyfrif marw Cynan yn golled fawr i’r Cymry, am ei fod yn ymladdwr dewr a llwyddiannus yn erbyn y Saeson.[[cite:cb31-fenton-castle]]"),
    ("Fenton also wrote down the memory of the district. Meurig, king of Dyfed, had his palace at Nevern, on the very spot that the Normans later chose for their first castle. Fenton held that Nevern had been the chief seat of the kings of Dyfed from a very early time.[[cite:cb31-fenton-castle]]",
     "Cofnododd Fenton hefyd gof yr ardal. Roedd gan Feurig, brenin Dyfed, ei lys yn Nanhyfer, ar yr union fan a ddewisodd y Normaniaid wedyn ar gyfer eu castell cyntaf. Daliai Fenton mai Nanhyfer fu prif sedd brenhinoedd Dyfed o gyfnod cynnar iawn.[[cite:cb31-fenton-castle]]"),
    ("## The Lords of Cemais",
     "## Arglwyddi Cemais"),
    ("Nevern lay in the cantref of Cemais, cut off from southern Dyfed by a range of mountains. Tradition named a knight called Martin of Tours as its first Norman lord. J. E. Lloyd found that his son, Robert fitz Martin, is the first lord known to hold it, in about 1115.[[cite:cb10-lloyd-cemais]] Lewis wrote that Martin landed his men at Fishguard and made himself master of Cemais. To hold it, he either raised a fortress at Nevern or strengthened one that stood there already, and made it his home.[[cite:cb31-lewis-nevern]]",
     "Gorweddai Nanhyfer yng nghantref Cemais, wedi’i dorri oddi wrth dde Dyfed gan gadwyn o fynyddoedd. Enwai traddodiad farchog o’r enw Martin o Tours yn arglwydd Normanaidd cyntaf iddo. Canfu J. E. Lloyd mai ei fab, Robert fitz Martin, yw’r arglwydd cyntaf y gwyddys ei fod yn ei ddal, tua 1115.[[cite:cb10-lloyd-cemais]] Ysgrifennodd Lewis i Martin lanio ei wŷr yn Abergwaun a’i wneud ei hun yn feistr ar Gemais. I’w dal, naill ai cododd gaer yn Nanhyfer neu cryfhaodd un a safai yno eisoes, a’i gwneud yn gartref iddo.[[cite:cb31-lewis-nevern]]"),
    ("Fenton had no doubt that a castle of the Cymry stood here before the Normans came, and that the newcomer took it and repaired it. Lloyd wrote that the central stronghold of Cemais was at Nanhyfer, where great earthworks could still be seen on the hill above the old church of Saint Brynach.[[cite:cb31-fenton-castle,cb10-lloyd-cemais]]",
     "Nid oedd gan Fenton amheuaeth fod castell gan y Cymry yma cyn i’r Normaniaid ddod, ac i’r newydd-ddyfodiad ei gymryd a’i atgyweirio. Ysgrifennodd Lloyd mai yn Nanhyfer roedd prif gadarnle Cemais, lle gellid gweld gwrthgloddiau mawr o hyd ar y bryn uwchben hen eglwys Sant Brynach.[[cite:cb31-fenton-castle,cb10-lloyd-cemais]]"),
    ("## The Castle on the Spur",
     "## Y Castell ar y Gefnen"),
    ("The castle stands on a high hill above the village, sheltered on the north by a higher ridge. When Fenton saw it, little was left but the site, yet it still showed marks of great size and strength. On one side no enemy could climb to it. The wall followed the edge of a rocky ravine, which had been made steeper by hand. On the other sides ran a deep ditch cut out of the solid rock.[[cite:cb31-fenton-castle]]",
     "Saif y castell ar fryn uchel uwchben y pentref, a chefnen uwch yn ei gysgodi i’r gogledd. Pan welodd Fenton ef, nid oedd fawr ar ôl ond y safle, ond dangosai olion maint a chryfder mawr o hyd. Ar un ochr ni allai’r un gelyn ei ddringo. Dilynai’r mur ymyl ceunant creigiog, a wnaed yn fwy serth â llaw. Ar yr ochrau eraill rhedai ffos ddofn wedi’i naddu o’r graig solet.[[cite:cb31-fenton-castle]]"),
    ("From what could still be traced, Fenton judged that the castle had been a square building with a strong tower at each corner. He could see the broken stumps of two of these towers, and they were of no small size.[[cite:cb31-fenton-castle]] Sir Richard Colt Hoare, who translated Gerald of Wales in 1806, placed the site of this large castle on the hill just above the western side of the parish church.[[cite:cb31-gir-nevern]]",
     "O’r hyn y gellid ei olrhain o hyd, barnai Fenton mai adeilad sgwâr fu’r castell, â thŵr cryf ar bob cornel. Gallai weld bonion drylliedig dau o’r tyrau hyn, ac nid bychan mohonynt.[[cite:cb31-fenton-castle]] Gosododd Syr Richard Colt Hoare, a gyfieithodd Gerallt Gymro yn 1806, safle’r castell mawr hwn ar y bryn yn union uwchben ochr orllewinol eglwys y plwyf.[[cite:cb31-gir-nevern]]"),
    ("Cadw records the castle as a motte and bailey of the Middle Ages, the mound and yard of an early castle.[[cite:cb31-cadw-nevern]] Lewis gave it the name Llanhyfer Castle, and noted that some of its remains could still be seen on the hill above the church.[[cite:cb31-lewis-nevern]]",
     "Mae Cadw yn cofnodi’r castell yn fwnt a beili o’r Oesoedd Canol, twmpath a buarth castell cynnar.[[cite:cb31-cadw-nevern]] Rhoddodd Lewis yr enw Castell Llanhyfer arno, a nodi bod rhai o’i olion i’w gweld o hyd ar y bryn uwchben yr eglwys.[[cite:cb31-lewis-nevern]]"),
    ("## The Lord Rhys Takes Nevern, 1191",
     "## Yr Arglwydd Rhys yn Cipio Nanhyfer, 1191"),
    ("By 1189 the Lord Rhys, prince of Deheubarth, was winning back castle after castle in the south-west. He took St Clears and gave it to his son Hywel Sais, and in 1190 he rebuilt the fortress of Kidwelly.[[cite:cb05-lloyd-1192]] Then he turned to Cemais. Its lord, William fitz Martin, had married a daughter of Rhys. Lloyd wrote that in 1191 Rhys attacked Nanhyfer, ‘the principal castle of Cemais’, captured it, and gave it to his son Gruffudd.[[cite:cb10-lloyd-cemais]]",
     "Erbyn 1189 roedd yr Arglwydd Rhys, tywysog Deheubarth, yn ennill castell ar ôl castell yn ôl yn y de-orllewin. Cipiodd Sanclêr a’i roi i’w fab Hywel Sais, ac yn 1190 ailgododd gaer Cydweli.[[cite:cb05-lloyd-1192]] Yna trodd at Gemais. Roedd ei arglwydd, William fitz Martin, wedi priodi merch i Rys. Ysgrifennodd Lloyd i Rys ymosod yn 1191 ar Nanhyfer, ‘prif gastell Cemais’, ei gipio, a’i roi i’w fab Gruffudd.[[cite:cb10-lloyd-cemais]]"),
    ("The chronicle of the princes sets it down in a few words: ‘and the lord Rhys took the castle of Nyver’.[[cite:cb31-brut-nevern]] Gerald of Wales, writing in the same years, also called it ‘the principal castle of Cemmeis at Lanhever’. He told the story from William’s side, and added that the castle was later taken from Gruffudd and given to his brother Maelgwn.[[cite:cb31-gir-nevern]]",
     "Mae cronicl y tywysogion yn ei gofnodi mewn ychydig eiriau: ‘a’r arglwydd Rhys a oresgynnodd gastell Nyfer’.[[cite:cb31-brut-nevern]] Galwodd Gerallt Gymro, a ysgrifennai yn yr un blynyddoedd, ef hefyd yn ‘brif gastell Cemais yn Llanhyfer’. Adroddodd yr hanes o ochr William, ac ychwanegu i’r castell gael ei gymryd wedyn oddi ar Ruffudd a’i roi i’w frawd Maelgwn.[[cite:cb31-gir-nevern]]"),
    ("Richard Fenton answered Gerald six centuries later. Nevern, he wrote, had been the chief palace of the kings of Dyfed. After their line ended it became a kind of heirloom in the crown of the south, which the princes guarded closely and were quick to claim back. Seen in that light, Fenton said, the deed of the Lord Rhys at Nevern stands in a new and more favourable light.[[cite:cb31-fenton-castle]]",
     "Atebodd Richard Fenton Gerallt chwe chanrif yn ddiweddarach. Bu Nanhyfer, meddai, yn brif lys brenhinoedd Dyfed. Wedi i’w llinach ddod i ben daeth yn fath o drysor etifeddol yng nghoron y De, a’r tywysogion yn ei warchod yn ofalus ac yn barod i’w hawlio’n ôl. O’i weld felly, meddai Fenton, saif gweithred yr Arglwydd Rhys yn Nanhyfer mewn goleuni newydd a mwy ffafriol.[[cite:cb31-fenton-castle]]"),
    ("-> battle-nevern-castle-taken.html | Nevern Castle taken, 1191",
     "-> battle-nevern-castle-taken.html | Cipio Castell Nanhyfer, 1191"),
    ("## The Prince Held at Nevern, 1194",
     "## Y Tywysog yn Garcharor yn Nanhyfer, 1194"),
    ("In his last years the Lord Rhys had to deal with strife among his own sons. In 1194, the chronicle says, Rhys was seized by his sons and imprisoned.[[cite:cb31-brut-nevern]] Lloyd tells that Hywel and Maelgwn fought their father and took him, and that he was held in the castle of Nanhyfer, which Maelgwn then held.[[cite:cb31-lloyd-1194]] Gerald, too, wrote that Rhys was confined in this same castle.[[cite:cb31-gir-nevern]]",
     "Yn ei flynyddoedd olaf bu’n rhaid i’r Arglwydd Rhys ddelio ag ymrafael ymhlith ei feibion ei hun. Yn 1194, medd y cronicl, daliwyd Rhys gan ei feibion a’i garcharu.[[cite:cb31-brut-nevern]] Dywed Lloyd i Hywel a Maelgwn ymladd yn erbyn eu tad a’i ddal, ac iddo gael ei gadw yng nghastell Nanhyfer, a oedd yn nwylo Maelgwn ar y pryd.[[cite:cb31-lloyd-1194]] Ysgrifennodd Gerallt yntau i Rys gael ei gaethiwo yn yr un castell.[[cite:cb31-gir-nevern]]"),
    ("Rhys was not a prisoner for long. Hywel Sais set his father free by outwitting Maelgwn.[[cite:cb31-brut-nevern]] Lloyd wrote that Hywel acted ‘with a keener sense of filial duty than his brother’.[[cite:cb31-lloyd-1194]] The chronicle then records that the sons of Cadwallon pulled down the castle of Nyfer, which belonged to Maelgwn.[[cite:cb31-brut-nevern]]",
     "Ni fu Rhys yn garcharor yn hir. Rhyddhaodd Hywel Sais ei dad drwy drechu Maelgwn mewn cyfrwystra.[[cite:cb31-brut-nevern]] Ysgrifennodd Lloyd i Hywel weithredu â mwy o ddyletswydd mab na’i frawd.[[cite:cb31-lloyd-1194]] Yna mae’r cronicl yn cofnodi i feibion Cadwallon dynnu castell Nyfer i lawr, a oedd yn eiddo i Faelgwn.[[cite:cb31-brut-nevern]]"),
    ("In 1195 William de Breos stormed St Clears and captured many of Hywel Sais’s most trusted men. Hywel feared that Nevern too might slip from his hands and open the way for the enemy to win back Cemais. So, Lloyd tells, he destroyed the defences of Nanhyfer himself.[[cite:cb31-lloyd-1194]]",
     "Yn 1195 ymosododd William de Breos ar Sanclêr a dal llawer o wŷr ffyddlonaf Hywel Sais. Ofnai Hywel y gallai Nanhyfer hefyd lithro o’i ddwylo ac agor y ffordd i’r gelyn ennill Cemais yn ôl. Felly, medd Lloyd, dinistriodd amddiffynfeydd Nanhyfer ei hun.[[cite:cb31-lloyd-1194]]"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
     "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys"),
    ("## From Nevern to Newport",
     "## O Nanhyfer i Drefdraeth"),
    ("The castle on the spur was never again the seat of Cemais. Lloyd found that from 1195 Newport, Trefdraeth, took the place of Nevern as the home of its lords, and that William fitz Martin founded the new borough there.[[cite:cb31-lloyd-1194]] Lewis wrote that William left his father’s seat for a castle built on a grander scale at Newport.[[cite:cb31-lewis-nevern]] Fenton linked the move to William’s marriage. He wrote that Newport castle was built in honour of his alliance with the daughter of the Lord Rhys.[[cite:cb31-fenton-castle]]",
     "Ni fu’r castell ar y gefnen fyth wedyn yn sedd Cemais. Canfu Lloyd fod Trefdraeth o 1195 ymlaen wedi cymryd lle Nanhyfer yn gartref i’w harglwyddi, ac mai William fitz Martin a sefydlodd y fwrdeistref newydd yno.[[cite:cb31-lloyd-1194]] Ysgrifennodd Lewis i William adael sedd ei dad am gastell a godwyd ar raddfa fwy yn Nhrefdraeth.[[cite:cb31-lewis-nevern]] Cysylltodd Fenton y symud â phriodas William. Ysgrifennodd i gastell Trefdraeth gael ei godi er anrhydedd i’w gynghrair â merch yr Arglwydd Rhys.[[cite:cb31-fenton-castle]]"),
    ("Nevern still kept its old standing. Fenton wrote that it had been the chief borough at first, and that even after Newport was made it had its own portreeve, its own courts and eighteen burgages.[[cite:cb31-fenton-borough]] The old account of the barony of Cemais, which Fenton printed, names two boroughs in the lordship, Newport and Nevern, each with burgesses under their own officers.[[cite:cb31-fenton-borough]]",
     "Cadwodd Nanhyfer ei hen statws o hyd. Ysgrifennodd Fenton mai hi oedd y brif fwrdeistref ar y dechrau, a bod ganddi, hyd yn oed wedi creu Trefdraeth, ei phorthfaer ei hun, ei llysoedd ei hun a deunaw bwrdais-dir.[[cite:cb31-fenton-borough]] Mae’r hen hanes am farwniaeth Cemais, a argraffodd Fenton, yn enwi dwy fwrdeistref yn yr arglwyddiaeth, Trefdraeth a Nanhyfer, pob un â bwrdeisiaid dan eu swyddogion eu hunain.[[cite:cb31-fenton-borough]]"),
    ("-> place-newport-castle-pembrokeshire.html | Newport Castle, the new seat of Cemais",
     "-> place-newport-castle-pembrokeshire.html | Castell Trefdraeth, sedd newydd Cemais"),
    ("## Nevern Today",
     "## Nanhyfer Heddiw"),
    ("Today Castell Nanhyfer is a scheduled monument, protected by Cadw as a motte and bailey of the Middle Ages.[[cite:cb31-cadw-nevern]] Its rock-cut ditch and broken towers keep the shape that Fenton traced two centuries ago, high on the spur above the church.[[cite:cb31-fenton-castle]] Below it stands Saint Brynach’s church, founded by the saint in the sixth century.[[cite:cb31-lewis-nevern]] Kings of Dyfed ruled from this hill, Norman lords built on it, and in 1191 the Lord Rhys won it back for the princes of Deheubarth.[[cite:cb31-fenton-castle,cb31-brut-nevern]]",
     "Heddiw mae Castell Nanhyfer yn heneb gofrestredig, a warchodir gan Cadw yn fwnt a beili o’r Oesoedd Canol.[[cite:cb31-cadw-nevern]] Mae ei ffos wedi’i naddu o’r graig a’i dyrau drylliedig yn cadw’r siâp a olrheiniodd Fenton ddwy ganrif yn ôl, yn uchel ar y gefnen uwchben yr eglwys.[[cite:cb31-fenton-castle]] Islaw saif eglwys Sant Brynach, a sefydlwyd gan y sant yn y chweched ganrif.[[cite:cb31-lewis-nevern]] O’r bryn hwn y bu brenhinoedd Dyfed yn llywodraethu, adeiladodd arglwyddi Normanaidd arno, ac yn 1191 enillodd yr Arglwydd Rhys ef yn ôl i dywysogion Deheubarth.[[cite:cb31-fenton-castle,cb31-brut-nevern]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-nanhyfer.html | Nevern: Saint Brynach’s church and its crosses",
     "-> place-nanhyfer.html | Nanhyfer: eglwys Sant Brynach a’i chroesau"),
    ("-> person-brynach.html | Saint Brynach",
     "-> person-brynach.html | Sant Brynach"),
    ("-> person-gerallt-gymro.html | Gerald of Wales",
     "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("-> place-cilgerran-castle.html | Cilgerran Castle",
     "-> place-cilgerran-castle.html | Castell Cilgerran"),
])


LONG["painscastle-castle"] = _page([
    ("Painscastle, Castell Paen, is the great castle mound in the village of Painscastle in Radnorshire, in the old cantref of Elfael.[[cite:cb31-cadw-pains,cb18-lloyd-elfael]] For more than a century it was fought over by the princes of Wales and the lords of the March. The Lord Rhys took it in 1196, Gwenwynwyn of Powys besieged it in 1198, and Henry III rebuilt it in stone in 1231 to face Llywelyn ab Iorwerth.[[cite:cb18-brut-colwyn,cb18-brut-1197,cb31-lloyd-1231]]",
     "Castell Paen yw’r twmpath castell mawr ym mhentref Painscastle yn sir Faesyfed, yn hen gantref Elfael.[[cite:cb31-cadw-pains,cb18-lloyd-elfael]] Am dros ganrif bu tywysogion Cymru ac arglwyddi’r Mers yn ymladd amdano. Cipiodd yr Arglwydd Rhys ef yn 1196, gwarchaeodd Gwenwynwyn o Bowys arno yn 1198, ac ailgododd Harri III ef mewn carreg yn 1231 i wynebu Llywelyn ab Iorwerth.[[cite:cb18-brut-colwyn,cb18-brut-1197,cb31-lloyd-1231]]"),
    ("|| Stands | In Painscastle village, about six miles north-west of Hay[[cite:cb31-lewis-pains]]",
     "|| Saif | Ym mhentref Painscastle, tua chwe milltir i’r gogledd-orllewin o’r Gelli[[cite:cb31-lewis-pains]]"),
    ("|| Kind | Motte and bailey[[cite:cb31-cadw-pains]]",
     "|| Math | Mwnt a beili[[cite:cb31-cadw-pains]]"),
    ("|| Names | Castell Paen; to the English, Castle Maud or Castrum Matildis[[cite:cb31-lloyd-maud]]",
     "|| Enwau | Castell Paen; i’r Saeson, Castell Maud neu Castrum Matildis[[cite:cb31-lloyd-maud]]"),
    ("|| Rebuilt | In stone and mortar by Henry III, 1231[[cite:cb31-lloyd-1231]]",
     "|| Ailgodwyd | Mewn carreg a morter gan Harri III, 1231[[cite:cb31-lloyd-1231]]"),
    ("|| Protected | Scheduled monument RD006[[cite:cb31-cadw-pains]]",
     "|| Gwarchodir | Heneb gofrestredig RD006[[cite:cb31-cadw-pains]]"),
    ("## Elfael and Its Princes",
     "## Elfael a’i Thywysogion"),
    ("Elfael was a cantref between the Wye and the hills of Radnor, with two commotes. Its Welsh lords were close kin of the princes of the south. Einion Clud of Elfael was a son-in-law of the Lord Rhys, and his son Einion o’r Porth followed him in 1177.[[cite:cb18-lloyd-elfael]] In 1191 Einion o’r Porth was killed, and the chronicle records his death in the same year that Rhys took Nevern.[[cite:cb31-brut-nevern]]",
     "Cantref rhwng Gwy a bryniau Maesyfed oedd Elfael, â dau gwmwd. Roedd ei harglwyddi Cymreig yn perthyn yn agos i dywysogion y De. Roedd Einion Clud o Elfael yn fab-yng-nghyfraith i’r Arglwydd Rhys, a dilynodd ei fab Einion o’r Porth ef yn 1177.[[cite:cb18-lloyd-elfael]] Yn 1191 lladdwyd Einion o’r Porth, ac mae’r cronicl yn cofnodi ei farw yn yr un flwyddyn ag y cipiodd Rhys Nanhyfer.[[cite:cb31-brut-nevern]]"),
    ("William de Breos, lord of Brecon and Radnor, seized the chance and took Elfael. Lloyd wrote that he built two castles there, one for each commote. One stood in the valley of the Colwyn for Upper Elfael. The other, which the Cymry called Castell Paen, ‘Payn’s Castle’, stood in the valley of the Machawy for Lower Elfael. The two commotes are still remembered as the hundreds of Colwyn and Painscastle.[[cite:cb18-lloyd-elfael]]",
     "Manteisiodd William de Breos, arglwydd Aberhonddu a Maesyfed, ar y cyfle a chipio Elfael. Ysgrifennodd Lloyd iddo godi dau gastell yno, un i bob cwmwd. Safai un yn nyffryn Colwyn ar gyfer Elfael Uwch Mynydd. Safai’r llall, a alwai’r Cymry yn Gastell Paen, yn nyffryn Machawy ar gyfer Elfael Is Mynydd. Cofir y ddau gwmwd o hyd fel cantrefi Colwyn a Painscastle.[[cite:cb18-lloyd-elfael]]"),
    ("-> place-colwyn-castle.html | Colwyn Castle, the castle of Upper Elfael",
     "-> place-colwyn-castle.html | Castell Colwyn, castell Elfael Uwch Mynydd"),
    ("## Payn’s Castle",
     "## Castell Paen"),
    ("The name keeps the memory of a Norman called Payn. Samuel Lewis wrote that a baron named De Paine won Lower Elfael at about the time Bernard de Neufmarché took Brycheiniog. He built his castle on the top of a steep mound where the Cymry had already raised a strong rampart, called Caer yn Elfael. With the new castle the place became Pain’s Castle, or Elfael Castle, and a village grew up at the foot of the hill.[[cite:cb31-lewis-llanbedr]]",
     "Mae’r enw’n cadw cof am Norman o’r enw Paen. Ysgrifennodd Samuel Lewis i farwn o’r enw De Paine ennill Elfael Is Mynydd tua’r adeg y cipiodd Bernard de Neufmarché Frycheiniog. Cododd ei gastell ar ben twmpath serth lle roedd y Cymry eisoes wedi codi rhagfur cryf, a elwid Caer yn Elfael. Gyda’r castell newydd daeth y lle yn Gastell Paen, neu Gastell Elfael, a thyfodd pentref wrth droed y bryn.[[cite:cb31-lewis-llanbedr]]"),
    ("Jonathan Williams, the historian of Radnorshire, named him Paganus de Cadurcis, Payn of Cahors. He wrote that Payn began the castle about 1130 and that his son Thomas finished it. Payn was later killed in a tournament and buried at Gloucester beside Bernard de Neufmarché, under a stone that read ‘Hic jacet Paganus de Cadurcis’, ‘here lies Payn of Cahors’. Thomas’s only daughter carried the castle by marriage to the family of de Breos.[[cite:cb31-will-pains]]",
     "Enwodd Jonathan Williams, hanesydd sir Faesyfed, ef yn Paganus de Cadurcis, Paen o Cahors. Ysgrifennodd i Baen ddechrau’r castell tua 1130 ac i’w fab Thomas ei orffen. Lladdwyd Paen wedyn mewn twrnamaint a’i gladdu yng Nghaerloyw wrth ochr Bernard de Neufmarché, dan garreg a ddywedai ‘Hic jacet Paganus de Cadurcis’, ‘yma y gorwedd Paen o Cahors’. Dug unig ferch Thomas y castell drwy briodas i deulu de Breos.[[cite:cb31-will-pains]]"),
    ("## Castle Maud",
     "## Castell Maud"),
    ("The English had another name for the castle. Lloyd wrote that they called it ‘Castrum Matildis’, Castle Maud, because Maud of St Valery, the wife of William de Breos, had defended it stoutly against a Welsh attack in 1195.[[cite:cb31-lloyd-maud]] The old records use both names. Brut y Tywysogion calls it Castell Paen and the Chester annals ‘castellum payn’, while the king’s rolls call it Castle Maud.[[cite:cb31-lloyd-maud]]",
     "Roedd gan y Saeson enw arall ar y castell. Ysgrifennodd Lloyd iddynt ei alw’n ‘Castrum Matildis’, Castell Maud, am fod Maud de St Valery, gwraig William de Breos, wedi’i amddiffyn yn gadarn rhag ymosodiad gan y Cymry yn 1195.[[cite:cb31-lloyd-maud]] Mae’r hen gofnodion yn defnyddio’r ddau enw. Mae Brut y Tywysogion yn ei alw’n Gastell Paen ac annalau Caer yn ‘castellum payn’, tra bod rholiau’r brenin yn ei alw’n Gastell Maud.[[cite:cb31-lloyd-maud]]"),
    ("William Camden thought that Castle Maud was Colwyn. Lloyd compared the English and Welsh records of 1198 and 1231 and showed that it was Painscastle. He added that the people of Breconshire long remembered Maud as ‘Moll Walbee’, who was believed to have built Hay Castle in a single night.[[cite:cb31-lloyd-maud]]",
     "Credai William Camden mai Colwyn oedd Castell Maud. Cymharodd Lloyd gofnodion Saesneg a Chymraeg 1198 a 1231 a dangos mai Castell Paen ydoedd. Ychwanegodd fod pobl Brycheiniog wedi cofio Maud yn hir fel ‘Moll Walbee’, y credid iddi godi Castell y Gelli mewn un noson.[[cite:cb31-lloyd-maud]]"),
    ("## The Lord Rhys, 1196",
     "## Yr Arglwydd Rhys, 1196"),
    ("In 1196 the Lord Rhys led his last great campaign. He burned Carmarthen and gathered a host from all the south. He took the castle of Colwyn and burned it, and then burned Radnor. Roger Mortimer and Hugh de Say came against him, and he put them to flight, and forty of their knights fell.[[cite:cb18-lloyd-elfael,cb18-brut-colwyn]]",
     "Yn 1196 arweiniodd yr Arglwydd Rhys ei ymgyrch fawr olaf. Llosgodd Gaerfyrddin a chasglu llu o’r De i gyd. Cipiodd gastell Colwyn a’i losgi, ac yna llosgi Maesyfed. Daeth Roger Mortimer a Hugh de Say yn ei erbyn, a’u gyrrodd ar ffo, a syrthiodd deugain o’u marchogion.[[cite:cb18-lloyd-elfael,cb18-brut-colwyn]]"),
    ("Then Rhys turned to Painscastle. The chronicle says that he attacked it ‘with missiles and engines’ and forced it to surrender. After he had won it he made an agreement with William de Breos and gave up the castle in peace.[[cite:cb18-brut-colwyn]] Lloyd wrote that Painscastle would have been razed to its foundations had William not offered terms that Rhys thought it wise to accept.[[cite:cb18-lloyd-elfael]] Lewis recorded the same victory: Rhys took the castle from that powerful baron soon after his capture of Radnor.[[cite:cb31-lewis-llanbedr]]",
     "Yna trodd Rhys at Gastell Paen. Dywed y cronicl iddo ymosod arno ‘â thaflegrau a pheiriannau’ a’i orfodi i ildio. Wedi’i ennill gwnaeth gytundeb â William de Breos a rhoi’r castell i fyny mewn heddwch.[[cite:cb18-brut-colwyn]] Ysgrifennodd Lloyd y byddai Castell Paen wedi’i chwalu i’w sylfeini oni bai i William gynnig telerau a farnai Rhys yn ddoeth eu derbyn.[[cite:cb18-lloyd-elfael]] Cofnododd Lewis yr un fuddugoliaeth: cipiodd Rhys y castell oddi ar y barwn nerthol hwnnw yn fuan wedi iddo gipio Maesyfed.[[cite:cb31-lewis-llanbedr]]"),
    ("-> battle-radnor.html | The battle at Radnor, 1196",
     "-> battle-radnor.html | Y frwydr ym Maesyfed, 1196"),
    ("## Gwenwynwyn’s Siege, 1198",
     "## Gwarchae Gwenwynwyn, 1198"),
    ("Two years later a vast Welsh army came to Painscastle. Near the feast of Saint Mary Magdalene in 1198, the chronicle says, Gwenwynwyn of Powys set out to win back for the Cymry ‘their ancient rights … their original property, and their boundaries’. All the princes of Wales agreed with him. He gathered a vast army and laid siege to Painscastle for nearly three weeks.[[cite:cb18-brut-1197]]",
     "Ddwy flynedd yn ddiweddarach daeth byddin Gymreig enfawr i Gastell Paen. Ger gŵyl Fair Fadlen yn 1198, medd y cronicl, aeth Gwenwynwyn o Bowys ati i adfer i’r Cymry ‘eu hen hawliau … eu priod dir a’u terfynau’. Cytunodd holl dywysogion Cymru ag ef. Casglodd fyddin fawr a gwarchae ar Gastell Paen am bron dair wythnos.[[cite:cb18-brut-1197]]"),
    ("Lloyd wrote that many men of Gwynedd marched with him, ‘willing allies in this patriotic enterprise’. The English government set Gruffudd ap Rhys free to make peace, but the Cymry would not accept it. On 13 August Geoffrey fitz Peter, the king’s justiciar, attacked the Welsh host.[[cite:cb18-lloyd-elfael,cb18-brut-1197]] Anarawd ab Einion, Rhirid ab Iestyn and Rhodri ab Hywel fell in the battle.[[cite:cb18-brut-1197]]",
     "Ysgrifennodd Lloyd fod llawer o wŷr Gwynedd wedi gorymdeithio gydag ef, yn gynghreiriaid parod yn y fenter wladgarol hon. Rhyddhaodd llywodraeth Lloegr Ruffudd ap Rhys i wneud heddwch, ond ni fynnai’r Cymry ei dderbyn. Ar 13 Awst ymosododd Geoffrey fitz Peter, ustus y brenin, ar y llu Cymreig.[[cite:cb18-lloyd-elfael,cb18-brut-1197]] Syrthiodd Anarawd ab Einion, Rhirid ab Iestyn a Rhodri ab Hywel yn y frwydr.[[cite:cb18-brut-1197]]"),
    ("-> battle-painscastle.html | The battle of Painscastle, 1198",
     "-> battle-painscastle.html | Brwydr Castell Paen, 1198"),
    ("-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys",
     "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys"),
    ("## Elfael Under Welsh Lords, 1215",
     "## Elfael Dan Arglwyddi Cymreig, 1215"),
    ("In 1215 Elfael came back to the Cymry. Bishop Giles de Breos joined with the Welsh to win back his family’s lands, and the chronicle says that he left Pain’s castle, the castle of Colwyn and the cantref of Elfael to Gwallter ab Einion Clud, who had won them.[[cite:cb18-brut-colwyn]] Lloyd wrote that the house of Breos and the Cymry, once the most stubborn of foes, now worked together. Reginald de Breos sealed the bond by marrying Gwladus Ddu, the daughter of Llywelyn ab Iorwerth.[[cite:cb18-lloyd-elfael]]",
     "Yn 1215 daeth Elfael yn ôl i’r Cymry. Ymunodd yr Esgob Giles de Breos â’r Cymry i adennill tiroedd ei deulu, a dywed y cronicl iddo adael Castell Paen, castell Colwyn a chantref Elfael i Wallter ab Einion Clud, a’u henillasai.[[cite:cb18-brut-colwyn]] Ysgrifennodd Lloyd fod teulu Breos a’r Cymry, a fu unwaith yn elynion mwyaf ystyfnig, bellach yn cydweithio. Seliodd Reginald de Breos y cwlwm drwy briodi Gwladus Ddu, merch Llywelyn ab Iorwerth.[[cite:cb18-lloyd-elfael]]"),
    ("## Henry III’s Stone Castle, 1231",
     "## Castell Carreg Harri III, 1231"),
    ("In 1231 war broke out again between Llywelyn ab Iorwerth and Henry III. The chronicle records simply: ‘that year, king Henry built Pain’s Castle in Elvael’. Llywelyn answered by burning Montgomery, Radnor, Hay and Brecon and razing their castles, and then he went into Gwent and burned Caerleon.[[cite:cb31-brut-1231]]",
     "Yn 1231 torrodd rhyfel allan eto rhwng Llywelyn ab Iorwerth a Harri III. Mae’r cronicl yn cofnodi’n syml: ‘y flwyddyn honno adeiladodd Harri frenin Gastell Paen yn Elfael’. Atebodd Llywelyn drwy losgi Trefaldwyn, Maesyfed, y Gelli ac Aberhonddu a bwrw eu cestyll i’r llawr, ac yna aeth i Went a llosgi Caerllion.[[cite:cb31-brut-1231]]"),
    ("Lloyd tells the story more fully. Instead of marching on Llywelyn, the king’s advisers chose to build a fortress at Painscastle, a place always in dispute between the Cymry and the house of Breos, close to Builth, which Llywelyn had lately won. The army stayed there from 30 July to 22 September, while the old timber defences were rebuilt in stone and mortar.[[cite:cb31-lloyd-1231]]",
     "Mae Lloyd yn adrodd yr hanes yn llawnach. Yn lle gorymdeithio yn erbyn Llywelyn, dewisodd cynghorwyr y brenin godi caer yng Nghastell Paen, lle y bu dadlau parhaus amdano rhwng y Cymry a theulu Breos, yn agos at Lanfair-ym-Muallt, a enillasai Llywelyn yn ddiweddar. Arhosodd y fyddin yno o 30 Gorffennaf hyd 22 Medi, tra ailgodwyd yr hen amddiffynfeydd pren mewn carreg a morter.[[cite:cb31-lloyd-1231]]"),
    ("Llywelyn won the one fight of that summer that is recorded, helped by a trick that a monk of Cwm Hir played on the English. The king took revenge on the abbey, burning one of its granges and fining the abbot 300 marks. When winter came and Henry withdrew, Lloyd wrote, he had done little to humble the pride of Llywelyn. The new castle did not stop the prince from raiding the lands of Leominster priory.[[cite:cb31-lloyd-1231]] Even the Earl of Chester had spoken up for Llywelyn in the king’s council at Painscastle.[[cite:cb31-lloyd-1231]]",
     "Enillodd Llywelyn yr unig frwydr o’r haf hwnnw a gofnodir, gyda help tric a chwaraeodd mynach o Gwm-hir ar y Saeson. Dialodd y brenin ar yr abaty, gan losgi un o’i ysguboriau a dirwyo’r abad 300 marc. Pan ddaeth y gaeaf ac y ciliodd Harri, ysgrifennodd Lloyd, ychydig a wnaethai i ddarostwng balchder Llywelyn. Nid ataliodd y castell newydd y tywysog rhag anrheithio tiroedd priordy Llanllieni.[[cite:cb31-lloyd-1231]] Roedd hyd yn oed Iarll Caer wedi siarad dros Lywelyn yng nghyngor y brenin yng Nghastell Paen.[[cite:cb31-lloyd-1231]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr"),
    ("## The Prince of Wales and Painscastle",
     "## Tywysog Cymru a Chastell Paen"),
    ("In 1233 Henry III gave Painscastle to Ralph Tony as his lawful inheritance. Ralph died at sea in 1239, and his son Roger held the castle until his death in 1264.[[cite:cb31-lloyd-tony]] The next year Llywelyn ap Gruffudd was close to winning it. At Pipton, near Glasbury, on 19 June 1265, Simon de Montfort promised in the king’s name to recognise him as Prince of Wales and to hand over Painscastle, Hawarden and Whittington.[[cite:mg-lloyd-pipton]]",
     "Yn 1233 rhoddodd Harri III Gastell Paen i Ralph Tony fel ei etifeddiaeth gyfreithlon. Bu farw Ralph ar y môr yn 1239, a daliodd ei fab Roger y castell hyd ei farw yn 1264.[[cite:cb31-lloyd-tony]] Y flwyddyn ganlynol bu Llywelyn ap Gruffudd yn agos at ei ennill. Ym Mhipton, ger y Clas-ar-Wy, ar 19 Mehefin 1265, addawodd Simon de Montfort yn enw’r brenin ei gydnabod yn Dywysog Cymru a throsglwyddo Castell Paen, Penarlâg a Whittington iddo.[[cite:mg-lloyd-pipton]]"),
    ("From 1264 until 1276 Llywelyn held Elfael in his own hands without much trouble, for the Tony heir was still a boy.[[cite:cb18-lloyd-elfael-later]] More than a century later Painscastle was still a place to be guarded. When Owain Glyndŵr rose, the castles of Wales and the March were strengthened, and ‘Payncastle’ was given into the keeping of Thomas, Earl of Warwick.[[cite:cb18-jones-1403]]",
     "O 1264 hyd 1276 daliodd Llywelyn Elfael yn ei law ei hun heb fawr o drafferth, gan fod etifedd Tony yn fachgen o hyd.[[cite:cb18-lloyd-elfael-later]] Dros ganrif yn ddiweddarach roedd Castell Paen yn lle i’w warchod o hyd. Pan gododd Owain Glyndŵr, cryfhawyd cestyll Cymru a’r Mers, a rhoddwyd ‘Payncastle’ yng ngofal Thomas, Iarll Warwick.[[cite:cb18-jones-1403]]"),
    ("## The Mound Today",
     "## Y Twmpath Heddiw"),
    ("Jonathan Williams described the earthworks in the 19th century. The site was well chosen to command the country around. A very tall keep stood on its mound, ringed by a ditch twenty feet deep. Below it a yard of an acre and a half was entrenched in the same way. An outer bank enclosed about twelve acres, and its eastern part was already covered with houses. By his day little stone was left, only a few loose pieces of the outer walls.[[cite:cb31-will-pains]]",
     "Disgrifiodd Jonathan Williams y gwrthgloddiau yn y 19eg ganrif. Dewiswyd y safle’n dda i reoli’r wlad o’i gwmpas. Safai gorthwr uchel iawn ar ei dwmpath, a ffos ugain troedfedd o ddyfnder o’i amgylch. Islaw iddo roedd beili erw a hanner wedi’i amddiffyn yn yr un ffordd. Amgaeai clawdd allanol tua deuddeg erw, ac roedd ei ran ddwyreiniol eisoes dan dai. Erbyn ei ddydd ef nid oedd fawr o gerrig ar ôl, dim ond ychydig ddarnau rhydd o’r muriau allanol.[[cite:cb31-will-pains]]"),
    ("Samuel Lewis wrote that the castle once mattered so much that it gave its name to the village and to the whole hundred. The village lies in a vale near the Bachwy brook, which almost circles it, and its fairs were held on 12 May, 22 September and 15 December.[[cite:cb31-lewis-pains]] Today Pain’s Castle is a scheduled monument, protected by Cadw as a motte and bailey of the Middle Ages.[[cite:cb31-cadw-pains]] Its great mound still rises above the village where the Lord Rhys, Gwenwynwyn and the two Llywelyns all fought for Elfael.[[cite:cb18-lloyd-elfael,mg-lloyd-pipton]]",
     "Ysgrifennodd Samuel Lewis fod y castell unwaith mor bwysig nes rhoi ei enw i’r pentref ac i’r cantref cyfan. Gorwedd y pentref mewn dyffryn ger nant Bachwy, sydd bron â’i gylchu, a chynhelid ei ffeiriau ar 12 Mai, 22 Medi a 15 Rhagfyr.[[cite:cb31-lewis-pains]] Heddiw mae Castell Paen yn heneb gofrestredig, a warchodir gan Cadw yn fwnt a beili o’r Oesoedd Canol.[[cite:cb31-cadw-pains]] Mae ei dwmpath mawr yn dal i godi uwchben y pentref lle bu’r Arglwydd Rhys, Gwenwynwyn a’r ddau Lywelyn i gyd yn ymladd am Elfael.[[cite:cb18-lloyd-elfael,mg-lloyd-pipton]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-gwladus-ddu.html | Gwladus Ddu",
     "-> person-gwladus-ddu.html | Gwladus Ddu"),
    ("-> place-hay-castle.html | Hay Castle",
     "-> place-hay-castle.html | Castell y Gelli"),
    ("-> place-builth-castle.html | Builth Castle",
     "-> place-builth-castle.html | Castell Llanfair-ym-Muallt"),
])


LONG["pencoed-castle"] = _page([
    ("Pencoed Castle stands on the edge of the old forest of Wentwood, between Newport and Chepstow in Monmouthshire. It is a medieval castle with a gatehouse and a round tower, joined to a great Tudor house built by the Morgans of Pencoed.[[cite:cb31-cadw-pencoed,cb31-coxe-pencoed]] Its name, Pen y Coed, means the head of the wood.[[cite:cb31-coxe-pencoed]]",
     "Saif Castell Pencoed ar ymyl hen fforest Coed Gwent, rhwng Casnewydd a Chas-gwent yn Sir Fynwy. Castell canoloesol ydyw, â phorthdy a thŵr crwn, ynghlwm wrth dŷ Tuduraidd mawr a godwyd gan deulu Morgan o Bencoed.[[cite:cb31-cadw-pencoed,cb31-coxe-pencoed]] Ystyr ei enw, Pen y Coed, yw pen y goedwig.[[cite:cb31-coxe-pencoed]]"),
    ("|| Stands | South of the Chepstow to Newport road, about two miles south-west of Penhow[[cite:cb31-coxe-pencoed]]",
     "|| Saif | I’r de o’r ffordd o Gas-gwent i Gasnewydd, tua dwy filltir i’r de-orllewin o Ben-hw[[cite:cb31-coxe-pencoed]]"),
    ("|| Kind | Castle and later mansion[[cite:cb31-cadw-pencoed,cb31-coxe-pencoed]]",
     "|| Math | Castell a phlasty diweddarach[[cite:cb31-cadw-pencoed,cb31-coxe-pencoed]]"),
    ("|| First recorded | 1270, the house of Sir Richard Moore[[cite:cb31-coxe-pencoed]]",
     "|| Cofnod cyntaf | 1270, tŷ Syr Richard Moore[[cite:cb31-coxe-pencoed]]"),
    ("|| Owners | The Morgans of Pencoed, Sir Walter Montague, later Admiral Thomas Matthews[[cite:cb31-coxe-pencoed,cb31-wrw-pencoed]]",
     "|| Perchnogion | Teulu Morgan Pencoed, Syr Walter Montague, wedyn y Llyngesydd Thomas Matthews[[cite:cb31-coxe-pencoed,cb31-wrw-pencoed]]"),
    ("|| Protected | Scheduled monument MM274; a moated site nearby is MM201[[cite:cb31-cadw-pencoed,cb31-cadw-pencoedmoat]]",
     "|| Gwarchodir | Heneb gofrestredig MM274; safle â ffos gerllaw yw MM201[[cite:cb31-cadw-pencoed,cb31-cadw-pencoedmoat]]"),
    ("## The Castles of Wentwood",
     "## Cestyll Coed Gwent"),
    ("Wentwood was a great forest and hunting chase in the south of Gwent. An old account, the Secret Memoirs of Monmouthshire, says that six castles stood round it: Dinham, Penhow, Pencoed, Llanvaches, Llanfair and Castroggi. They were the homes of the chief tenants of Wentwood.[[cite:cb31-coxe-pencoed]]",
     "Fforest fawr a helfa yn ne Gwent oedd Coed Gwent. Dywed hen hanes, y Secret Memoirs of Monmouthshire, fod chwe chastell o’i chwmpas: Dinham, Pen-hw, Pencoed, Llanfaches, Llanfair a Chastrogi. Cartrefi prif denantiaid Coed Gwent oedden nhw.[[cite:cb31-coxe-pencoed]]"),
    ("William Coxe, who toured Monmouthshire in the last years of the 18th century, thought that most of these were built by the family of Clare after they won this part of Gwent. In his view the Clares meant to hold their gains with a chain of small fortresses, or castle-like houses, among a people he called ‘a bold and spirited race’.[[cite:cb31-coxe-pencoed]]",
     "Credai William Coxe, a deithiodd drwy Sir Fynwy ym mlynyddoedd olaf y 18fed ganrif, mai teulu Clare a gododd y rhan fwyaf o’r rhain wedi iddynt ennill y rhan hon o Went. Yn ei farn ef, bwriad teulu Clare oedd dal eu henillion â chadwyn o gaerau bach, neu dai tebyg i gestyll, ymhlith pobl a alwodd yn ‘hil eofn a nwyfus’.[[cite:cb31-coxe-pencoed]]"),
    ("-> place-penhow-castle.html | Penhow Castle, its neighbour",
     "-> place-penhow-castle.html | Castell Pen-hw, ei gymydog"),
    ("## The Castle and the Mansion",
     "## Y Castell a’r Plasty"),
    ("Coxe wrote that Pencoed stands at the end of a hilly, wooded country, not far from the flat land of Caldicot Level. From it there is a wide view over the Bristol Channel to the hills of Somerset and Gloucestershire. Of all the Wentwood castles it seemed to him the oldest.[[cite:cb31-coxe-pencoed]]",
     "Ysgrifennodd Coxe fod Pencoed yn sefyll ar ben gwlad fryniog a choediog, heb fod ymhell o dir gwastad Gwastadedd Cil-y-coed. Ohono mae golygfa eang dros Fôr Hafren at fryniau Gwlad yr Haf a Swydd Gaerloyw. O holl gestyll Coed Gwent, hwn a ymddangosai iddo ef yr hynaf.[[cite:cb31-coxe-pencoed]]"),
    ("The main remains of the castle were a gateway with round arches between two narrow five-sided turrets, a round tower with battlements, and parts of the old wall. The gateway led into the courtyard of the house, which had once been the yard of the castle.[[cite:cb31-coxe-pencoed]]",
     "Prif olion y castell oedd porth â bwâu crwn rhwng dau dyred cul pumochrog, tŵr crwn â bylchfuriau, a rhannau o’r hen fur. Arweiniai’r porth i fuarth y tŷ, a fu unwaith yn fuarth y castell.[[cite:cb31-coxe-pencoed]]"),
    ("Part of the mansion was built from the old castle and part was added later. It was a very large house. Even in decay, the size and height of its rooms showed ‘traces of former magnificence’, and its main door was a fine Gothic porch. By Coxe’s day it had become a farmhouse.[[cite:cb31-coxe-pencoed]]",
     "Codwyd rhan o’r plasty o’r hen gastell ac ychwanegwyd rhan yn ddiweddarach. Roedd yn dŷ mawr iawn. Hyd yn oed yn adfeiliedig, dangosai maint ac uchder ei ystafelloedd olion hen ysblander, a chyntedd Gothig cain oedd ei brif ddrws. Erbyn dyddiau Coxe roedd wedi mynd yn ffermdy.[[cite:cb31-coxe-pencoed]]"),
    ("## The Morgans of Pencoed",
     "## Teulu Morgan Pencoed"),
    ("The first record of the house comes from 1270, when Sir Richard Moore had the right by charter to take wood from the forest for his house at Pencoed. In the 15th century Pencoed belonged to a younger branch of the Morgans of Tredegar, and the family held it until the early 17th century.[[cite:cb31-coxe-pencoed]]",
     "Daw’r cofnod cyntaf o’r tŷ o 1270, pan oedd gan Syr Richard Moore hawl drwy siarter i gymryd coed o’r fforest at ei dŷ ym Mhencoed. Yn y 15fed ganrif roedd Pencoed yn eiddo i gangen iau o deulu Morgan Tredegar, a daliodd y teulu ef hyd ddechrau’r 17eg ganrif.[[cite:cb31-coxe-pencoed]]"),
    ("The Morgans of Pencoed were among the leading men of Gwent. Sir Thomas Morgan of Pencoed was sheriff of Monmouthshire in 1549 and again in 1560.[[cite:cb31-sheriffs-pencoed]] The family was bound by marriage to the main line at Tredegar, for Sir Morgan John of Tredegar married Mary, a daughter of Sir Thomas Morgan of Pencoed.[[cite:cb31-coxe-pencoed]]",
     "Roedd teulu Morgan Pencoed ymhlith gwŷr blaenaf Gwent. Bu Syr Thomas Morgan o Bencoed yn siryf Sir Fynwy yn 1549 ac eto yn 1560.[[cite:cb31-sheriffs-pencoed]] Roedd y teulu ynghlwm drwy briodas wrth y brif linach yn Nhredegar, oherwydd priododd Syr Morgan John o Dredegar Mary, merch i Syr Thomas Morgan o Bencoed.[[cite:cb31-coxe-pencoed]]"),
    ("## Sir Walter Montague and the Chapel",
     "## Syr Walter Montague a’r Capel"),
    ("Early in the 17th century the castle belonged to Sir Walter Montague. Coxe records that he was sheriff of Monmouthshire in 1608.[[cite:cb31-coxe-pencoed]] By his will, dated 1614, he left an estate to found a hospital for ten or twelve poor people, and £10 a year for a clergyman to hold a service in the chapel of Pencoed Castle once a month. The hospital was founded, but no chaplain was ever provided.[[cite:cb31-coxe-pencoed,cb31-sheriffs-pencoed]]",
     "Ddechrau’r 17eg ganrif roedd y castell yn eiddo i Syr Walter Montague. Mae Coxe yn cofnodi iddo fod yn siryf Sir Fynwy yn 1608.[[cite:cb31-coxe-pencoed]] Drwy ei ewyllys, dyddiedig 1614, gadawodd ystad i sefydlu ysbyty i ddeg neu ddeuddeg o dlodion, a £10 y flwyddyn i offeiriad gynnal gwasanaeth yng nghapel Castell Pencoed unwaith y mis. Sefydlwyd yr ysbyty, ond ni chafwyd caplan erioed.[[cite:cb31-coxe-pencoed,cb31-sheriffs-pencoed]]"),
    ("Sir Walter and his wife were buried in the parish church of Llanmartin, under a rich tomb of alabaster. When Coxe came, the roof of their chapel had been taken down, and hardly anything was left of the figures that once lay on the tomb.[[cite:cb31-coxe-pencoed]]",
     "Claddwyd Syr Walter a’i wraig yn eglwys blwyf Llanfarthin, dan feddrod cyfoethog o alabastr. Pan ddaeth Coxe, roedd to eu capel wedi’i dynnu i lawr, a phrin fod dim ar ôl o’r delwau a orweddai unwaith ar y beddrod.[[cite:cb31-coxe-pencoed]]"),
    ("## Sir Edward Morgan and the Civil Wars",
     "## Syr Edward Morgan a’r Rhyfeloedd Cartref"),
    ("After Montague’s death the castle came back to the Morgans. In the reign of Charles I, Sir Edward Morgan of Pencoed was one of the gentlemen of the county who stood against the plan to enclose the chase of Wentwood.[[cite:cb31-coxe-pencoed]]",
     "Wedi marw Montague daeth y castell yn ôl i deulu Morgan. Yn nheyrnasiad Siarl I, roedd Syr Edward Morgan o Bencoed yn un o foneddigion y sir a safodd yn erbyn y cynllun i gau helfa Coed Gwent.[[cite:cb31-coxe-pencoed]]"),
    ("Pencoed also played its part in the wars. A pamphlet of 1646, quoted by the historian of the war in Herefordshire, tells that Sir Trevor Williams drew 80 men from Llangibby and as many again from Pencoed Castle, with 150 from Chepstow, to hold the town of Usk.[[cite:cb31-webb-pencoed]] Sir Edward Morgan died on 11 July 1648 and was buried in the chapel of Itton.[[cite:cb31-coxe-pencoed]]",
     "Chwaraeodd Pencoed ei ran yn y rhyfeloedd hefyd. Dywed pamffled o 1646, a ddyfynnir gan hanesydd y rhyfel yn Swydd Henffordd, i Syr Trevor Williams dynnu 80 o wŷr o Langybi a chynifer eto o Gastell Pencoed, gyda 150 o Gas-gwent, i ddal tref Brynbuga.[[cite:cb31-webb-pencoed]] Bu farw Syr Edward Morgan ar 11 Gorffennaf 1648 a’i gladdu yng nghapel Llanddinol.[[cite:cb31-coxe-pencoed]]"),
    ("-> place-llangibby-castle.html | Llangibby Castle, the home of Sir Trevor Williams",
     "-> place-llangibby-castle.html | Castell Tregrug, cartref Syr Trevor Williams"),
    ("-> place-usk-castle.html | Usk Castle",
     "-> place-usk-castle.html | Castell Brynbuga"),
    ("## Later Owners",
     "## Perchnogion Diweddarach"),
    ("Later in the century the castle passed to Sir Rowland Gwynne, a member of parliament for Radnorshire who was knighted in 1680. Lord Macaulay called him ‘an honest country gentleman, and a sturdy Whig’. By deeds dated 27 and 28 April 1701 Sir Rowland sold Pencoed to John Jeffreys.[[cite:cb31-wrw-pencoed,cb31-coxe-pencoed]]",
     "Yn ddiweddarach yn y ganrif aeth y castell i Syr Rowland Gwynne, aelod seneddol sir Faesyfed a urddwyd yn farchog yn 1680. Galwodd yr Arglwydd Macaulay ef yn ŵr bonheddig gonest o’r wlad ac yn Chwig cadarn. Drwy weithredoedd dyddiedig 27 a 28 Ebrill 1701 gwerthodd Syr Rowland Bencoed i John Jeffreys.[[cite:cb31-wrw-pencoed,cb31-coxe-pencoed]]"),
    ("Sir Rowland was a man of standing in the House of Commons. He sat for Radnorshire in 1679–81 and again in 1689–90, and later for Brecknockshire, and from 1698 to 1702 he was chairman of the committee of privileges and elections.[[cite:cb31-wrw-pencoed]] When he sold Pencoed in 1701, he parted with all his lands in Monmouthshire in the same year.[[cite:cb31-wrw-pencoed]]",
     "Roedd Syr Rowland yn ŵr o bwys yn Nhŷ’r Cyffredin. Bu’n aelod dros sir Faesyfed yn 1679–81 ac eto yn 1689–90, ac yn ddiweddarach dros sir Frycheiniog, ac o 1698 hyd 1702 bu’n gadeirydd pwyllgor breintiau ac etholiadau’r Tŷ.[[cite:cb31-wrw-pencoed]] Pan werthodd Bencoed yn 1701, gwerthodd ei holl diroedd yn Sir Fynwy yn yr un flwyddyn.[[cite:cb31-wrw-pencoed]]"),
    ("John Jeffreys came from a Breconshire family. He was the fourth son of Watkin Jeffreys of the Bailie, near Trecastle, and a brother of Sir Jeffrey Jeffreys. He served the town of Brecon as alderman and twice as its bailiff, in 1695 and 1711, and in 1709 he was high sheriff of Brecknockshire. He also sat in parliament for Marlborough in Wiltshire.[[cite:cb31-wrw-pencoed]]",
     "Daeth John Jeffreys o deulu o sir Frycheiniog. Ef oedd pedwerydd mab Watkin Jeffreys o’r Bailie, ger Trecastell, a brawd i Syr Jeffrey Jeffreys. Gwasanaethodd dref Aberhonddu yn henadur a dwywaith yn feili, yn 1695 a 1711, ac yn 1709 bu’n siryf sir Frycheiniog. Bu hefyd yn aelod seneddol dros Marlborough yn Wiltshire.[[cite:cb31-wrw-pencoed]]"),
    ("Jeffreys was a London merchant and member of parliament for Radnorshire and then Brecknockshire. In the same year he bought the manor of Caerwent from Sir John Williams of Llangibby. He died at Richmond in 1715 and left a charity to the poor of Llywel. In 1749 his son sold Pencoed and Caerwent to Admiral Thomas Matthews of Llandaff.[[cite:cb31-wrw-pencoed]]",
     "Roedd Jeffreys yn fasnachwr yn Llundain ac yn aelod seneddol dros sir Faesyfed ac yna sir Frycheiniog. Yn yr un flwyddyn prynodd faenor Caer-went gan Syr John Williams o Langybi. Bu farw yn Richmond yn 1715 a gadael elusen i dlodion Llywel. Yn 1749 gwerthodd ei fab Bencoed a Chaer-went i’r Llyngesydd Thomas Matthews o Landaf.[[cite:cb31-wrw-pencoed]]"),
    ("Admiral Matthews had a long life at sea before he came to Pencoed. He was the elder son of Brigadier-General Edward Matthews of Llandaff. He became a captain in the Royal Navy in 1703 and a rear admiral in 1727. From 1736 to 1742 he was resident commissioner of the navy at Chatham dockyard, and in 1738 he was given command of a squadron of twelve men-of-war bound for the West Indies. In 1742 he became a vice admiral, and in 1743 an admiral.[[cite:cb31-wrw-pencoed]]",
     "Cafodd y Llyngesydd Matthews fywyd hir ar y môr cyn dod i Bencoed. Ef oedd mab hynaf y Brigadydd-Gadfridog Edward Matthews o Landaf. Daeth yn gapten yn y Llynges Frenhinol yn 1703 ac yn llyngesydd cefn yn 1727. O 1736 hyd 1742 bu’n gomisiynydd y llynges yn iard longau Chatham, ac yn 1738 cafodd reolaeth ar sgwadron o ddeuddeg llong ryfel ar ei ffordd i India’r Gorllewin. Yn 1742 daeth yn is-lyngesydd y coch, ac yn 1743 yn llyngesydd.[[cite:cb31-wrw-pencoed]]"),
    ("As commander-in-chief he led the British fleet in the Mediterranean from 1742 to 1744, and he served at the same time as minister to Sardinia and the states of Italy. He sat in parliament for Glamorgan and then for Carmarthen, and he built Llandaff Court, which later became the Bishop’s Palace. A writer of his day called him a man ‘of undoubted bravery’. He died at Pencoed Castle on 2 October 1751.[[cite:cb31-wrw-pencoed]] His family kept the castle until Colonel Wood of Piercefield bought it from John Matthews of Llandaff.[[cite:cb31-coxe-pencoed]]",
     "Fel pennaeth arweiniodd lynges Prydain ym Môr y Canoldir o 1742 hyd 1744, a gwasanaethodd ar yr un pryd yn weinidog i Sardinia a gwladwriaethau’r Eidal. Bu’n aelod seneddol dros Forgannwg ac yna Caerfyrddin, a chododd Lys Llandaf, a ddaeth wedyn yn Blas yr Esgob. Galwodd awdur o’i oes ef yn ddyn ‘o ddewrder diamheuol’. Bu farw yng Nghastell Pencoed ar 2 Hydref 1751.[[cite:cb31-wrw-pencoed]] Cadwodd ei deulu’r castell nes i’r Cyrnol Wood o Piercefield ei brynu gan John Matthews o Landaf.[[cite:cb31-coxe-pencoed]]"),
    ("## Pencoed Today",
     "## Pencoed Heddiw"),
    ("Today Pencoed Castle is a scheduled monument, protected by Cadw as a medieval castle in the community of Langstone, Newport.[[cite:cb31-cadw-pencoed]] About 250 metres to the south-west lies a medieval moated site, which Cadw protects as well.[[cite:cb31-cadw-pencoedmoat]] The round-arched gateway, the round tower and the great house that Coxe described still stand together at the head of the wood, a home of the Morgans of Gwent for some two hundred years.[[cite:cb31-coxe-pencoed]]",
     "Heddiw mae Castell Pencoed yn heneb gofrestredig, a warchodir gan Cadw yn gastell canoloesol yng nghymuned Langstone, Casnewydd.[[cite:cb31-cadw-pencoed]] Tua 250 metr i’r de-orllewin mae safle canoloesol â ffos, a warchodir gan Cadw hefyd.[[cite:cb31-cadw-pencoedmoat]] Mae’r porth â bwâu crwn, y tŵr crwn a’r tŷ mawr a ddisgrifiodd Coxe yn sefyll gyda’i gilydd o hyd ar ben y goedwig, cartref i deulu Morgan Gwent am ryw ddau gan mlynedd.[[cite:cb31-coxe-pencoed]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-caerwent.html | Caerwent",
     "-> place-caerwent.html | Caer-went"),
    ("-> place-chepstow.html | Chepstow Castle",
     "-> place-chepstow.html | Castell Cas-gwent"),
    ("-> place-caldicot-castle.html | Caldicot Castle",
     "-> place-caldicot-castle.html | Castell Cil-y-coed"),
])


PLACES = [
    ("nevern-castle", "Nevern Castle", "Castell Nanhyfer", "medieval", 52.02652, -4.79696, "1100s", "castle", "",
     "The castle on the spur above Saint Brynach’s church at Nevern, first head of Cemais, taken by the Lord Rhys in 1191.",
     "Y castell ar y gefnen uwchben eglwys Sant Brynach yn Nanhyfer, pen cyntaf Cemais, a gipiwyd gan yr Arglwydd Rhys yn 1191."),
    ("painscastle-castle", "Painscastle", "Castell Paen", "medieval", 52.10738, -3.21859, "1100s", "castle", "",
     "The great castle mound of Elfael, taken by the Lord Rhys in 1196, besieged by Gwenwynwyn in 1198 and rebuilt in stone in 1231.",
     "Twmpath castell mawr Elfael, a gipiwyd gan yr Arglwydd Rhys yn 1196, y gwarchaeodd Gwenwynwyn arno yn 1198 ac a ailgodwyd mewn carreg yn 1231."),
    ("pencoed-castle", "Pencoed Castle", "Castell Pencoed", "medieval", 51.6003, -2.85864, "1200s", "castle", "",
     "A castle gateway and round tower joined to the great house of the Morgans of Pencoed, on the edge of Wentwood near Newport.",
     "Porth castell a thŵr crwn ynghlwm wrth dŷ mawr teulu Morgan Pencoed, ar ymyl Coed Gwent ger Casnewydd."),
]

PHOTOS = {
    "nevern-castle": ("Castell Nanhyfer-Nevern Castle - geograph.org.uk - 284208.jpg", "One of the two mottes of Nevern Castle, seen from the bailey among the beech trees",
                      "Un o ddau dwmpath Castell Nanhyfer, o’r beili rhwng y ffawydd", "ceridwen, CC BY-SA 2.0"),
    "painscastle-castle": ("Painscastle Castle - geograph.org.uk - 4552136.jpg", "The great castle mound of Painscastle in Elfael",
                           "Twmpath mawr Castell Paen yn Elfael", "Paul Wood, CC BY-SA 2.0"),
    "pencoed-castle": ("Mansion of Pencoed (3375011).jpg", "The Mansion of Pencoed, engraved by William Byrne after Sir Richard Colt Hoare for Coxe’s tour of 1801",
                       "Plasty Pencoed, engrafiad gan William Byrne ar ôl Syr Richard Colt Hoare ar gyfer taith Coxe yn 1801", "William Byrne after Richard Colt Hoare, 1800, public domain"),
}
