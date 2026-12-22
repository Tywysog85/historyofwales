"""Seven castles, one shorter page each (Ifan, 7 December 2026: the group C castles, a five-minute page each). File b23:
the Old Bishop's Palace, Llandaff (new place "llandaff-bishops-palace"; the castles-map entry "Bishop's Palace", Q15199454),
Blaenllyfni Castle ("blaenllyfni-castle"), Bleddfa Castle ("bleddfa-castle"), Bron Felin Motte ("bron-felin-motte"),
Bryn Amlwg Castle ("bryn-amlwg-castle"), Bryn Bras Castle ("bryn-bras-castle") and Bryn Castell by Tal-y-cafn
("bryn-castell", the Conwy one, Q20584874, Cadw CN092). None of them had a place, LONG, GROW or ADD entry before.
Same format as src/place_long_castle_b01.py.

New sources, prefix cb23-, each opened and read on 7 December 2026: Cadw scheduled-monument reports 225 (GM073), 808
(BR009), 1928 (RD061), 1987 (MG051) and 3399 (CN092); Cadw listed-building reports 13718 (Llandaff) and 3804 (Bryn
Bras); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Llandaf, Cathedine, Blethva,
Llandinam, Kerry, Llanrûg, Caerhên); G. T. Clark, Mediaeval Military Architecture (1884), vols. I and II; J. E. Lloyd,
A History of Wales (1911), vols. I and II; Jonathan Williams, The History of Radnorshire (1859); the Royal Commission's
Inventory of the County of Montgomery (1911); E. Rowley-Morris, A History of the Parish of Kerry, Montgomeryshire
Collections XXV (1891); the Powysland Museum list in Montgomeryshire Collections VII (1874); Thomas Pennant, Tours in
Wales, vol. III (1883 edition). Older keys (cb18-, cb14-, t1c-, g80-, g2a-, g70-, g76-, u0712a-, tb26-, cbb-, b3g-, g1a-,
g29-, f8c-, ki-, g28-, bk-) are reused for what their notes say.
Left out for want of a source that could be opened: the 1960s dig at Bryn Amlwg (Montgomeryshire Collections LX is
lending-only on the Internet Archive), any written record of Bron Felin or Bryn Castell before Pennant, and the Pipe Roll
of 1195 behind Cadw's first mention of Bleddfa.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CLARK = ("George T. Clark (London: Wyman and Sons, 1884); Internet Archive", "George T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_MONT = ("Powysland Club (London, 1874 and 1891); Internet Archive", "Clwb Powysland (Llundain, 1874 a 1891); Internet Archive")
_L1 = _AO + "historyofwalesfr01lloyuoft"
_L2 = _AO + "historyofwalesfr02lloyuoft"

# ---------- The Old Bishop's Palace, Llandaff ----------
_s("cb23-cadw-llandaff-sam", "Cadw, scheduled monument GM073", "Cadw, heneb gofrestredig GM073",
   "Old Bishop’s Palace, Llandaff: scheduled monument full report (GM073)", *_CADW,
   "The remains of a medieval bishop’s palace; William de Braose, bishop of Llandaff 1266–87, was probably its builder; "
   "it stayed the bishop’s home and seat of administration until attacked and damaged in the Glyndŵr rising in 1404; "
   "afterwards only the gatehouse was habitable, but it was kept in use, and a first-floor window on the west was refashioned "
   "in Tudor times; though called a palace it was built no differently from a small castle of its time, with a strong "
   "curtain wall, gatehouse, towers and buildings inside; the gatehouse, the best-preserved part, stands to first-floor level, "
   "with a deep vaulted passage, a portcullis groove and door jambs halfway along; the room on the right, with an angled "
   "arrowslit, was the guard chamber, and on the left a vaulted room was entered from the courtyard; the curtain, restored in "
   "places, stands to full height on the west; at the north end of the east side are the remains of the great hall, a thick "
   "wall and two large first-floor window openings, with a steep drop beyond to the Taff; the towers in the east and south "
   "corners, of the same date as the curtain, are small and round on the east and larger and square on the south, where a "
   "flagstone stair ends in mid-air and a spiral stair in the wall now leads nowhere.",
   "Gweddillion plas esgob canoloesol; mae’n debyg mai William de Braose, esgob Llandaf 1266–87, a’i cododd; bu’n gartref "
   "i’r esgob ac yn ganolfan ei weinyddiaeth hyd nes yr ymosodwyd arno a’i ddifrodi yng ngwrthryfel Glyndŵr yn 1404; wedyn "
   "dim ond y porthdy oedd yn gyfannedd, ond fe’i cadwyd mewn defnydd, ac ail-luniwyd ffenestr llawr cyntaf ar yr ochr orllewinol "
   "yn oes y Tuduriaid; er mai plas y’i gelwir, fe’i codwyd yn union fel castell bach ei oes, gyda llenfur cryf, porthdy, tyrau "
   "ac adeiladau oddi mewn; mae’r porthdy, y rhan orau ei chyflwr, yn sefyll hyd at y llawr cyntaf, gyda thramwyfa gromennog "
   "ddofn, rhigol porthcwlis a gorsingau drws hanner ffordd ar ei hyd; yr ystafell ar y dde, â saethdwll ar osgo, oedd ystafell "
   "y gwarchodlu, ac ar y chwith roedd ystafell gromennog a agorai o’r cwrt; mae’r llenfur, a adferwyd mewn mannau, yn sefyll i’w "
   "uchder llawn ar y gorllewin; ym mhen gogleddol yr ochr ddwyreiniol mae gweddillion y neuadd fawr, mur trwchus a dau agoriad "
   "ffenestr mawr ar y llawr cyntaf, a chwymp serth y tu hwnt i afon Taf; mae’r tyrau yn y corneli dwyreiniol a deheuol, o’r un "
   "oed â’r llenfur, yn fach a chrwn ar y dwyrain ac yn fwy a sgwâr ar y de, lle mae grisiau llechfaen yn gorffen yn yr awyr a "
   "grisiau tro yn y mur nad ydynt bellach yn arwain i unman.",
   _SAM + "225")
_s("cb23-cadw-llandaff-lb", "Cadw listed building 13718", "Adeilad rhestredig Cadw 13718",
   "Ruins of the Old Bishop’s Palace, Llandaff (listed building 13718, Grade I), full report", *_CADW,
   "At the south-east end of the Cathedral Green; late thirteenth century, probably built by William de Braose (bishop "
   "1266–87), and comparable with work of the time at other South Wales castles, especially Caerphilly; abandoned by the "
   "bishop after the rising led by Owain Glyndŵr in 1402–5, when the bishop moved to Mathern Palace and did not return to live "
   "near his cathedral until 1850; shown complete on John Speed’s plan of 1610, with the gatehouse and four other towers, so "
   "presumably dismantled at the time of the Civil War; a photograph of about 1860 shows little repair since, the main work "
   "being in 1971; the only remaining medieval residence of the leading cathedral clergy at Llandaff; part of the bishop’s "
   "garden while he lived in what is now the Cathedral School (1850–1939); given to the City of Cardiff in 1971, repaired, and "
   "opened as a public garden in 1972; planned as a single-bailey castle with its main defence in the gatehouse and the walls "
   "above the river escarpment; a twin-towered gatehouse, first of two floors over a basement, with an archway of three vaulted "
   "bays, the original moulding, a portcullis slot and a rebate for the surviving ancient oak doors with much iron strapping "
   "and studding; a north-east tower and other towers along the south wall; the curtain most complete on the west; such castles "
   "always had timber buildings in the bailey, as at Caldicot; the south gatehouse tower has a ground-floor room with a hooded "
   "fireplace and arrow loops in three directions, and the square turret behind holds a spacious newel stair to the room above, "
   "the full width of the gatehouse; listed Grade I as an important medieval bishop’s castle, still remarkably well preserved.",
   "Ym mhen de-ddwyreiniol Lawnt yr Eglwys Gadeiriol; diwedd y drydedd ganrif ar ddeg, a godwyd yn ôl pob tebyg gan William de "
   "Braose (esgob 1266–87), ac i’w gymharu â gwaith yr un cyfnod mewn cestyll eraill yn ne Cymru, yn enwedig Caerffili; "
   "gadawyd ef gan yr esgob wedi’r gwrthryfel dan arweiniad Owain Glyndŵr yn 1402–5, pan symudodd yr esgob i Blas Matharn, ac ni "
   "ddychwelodd i fyw ger ei eglwys gadeiriol tan 1850; fe’i dangosir yn gyfan ar gynllun John Speed yn 1610, gyda’r porthdy a "
   "phedwar tŵr arall, felly fe’i datgymalwyd, mae’n debyg, adeg y Rhyfel Cartref; dengys ffotograff o tua 1860 mai ychydig a "
   "drwsiwyd ers hynny, a’r prif waith yn 1971; yr unig breswylfa ganoloesol sydd ar ôl i brif glerigwyr yr eglwys gadeiriol yn "
   "Llandaf; bu’n rhan o ardd yr esgob tra oedd yn byw yn yr hyn sydd bellach yn Ysgol yr Eglwys Gadeiriol (1850–1939); fe’i "
   "rhoddwyd i Ddinas Caerdydd yn 1971, ei drwsio, a’i agor yn ardd gyhoeddus yn 1972; cynlluniwyd ef yn gastell un beili, a’i "
   "brif amddiffynfa yn y porthdy ac yn y muriau uwchben llethr yr afon; porthdy dau dŵr, o ddau lawr uwchben islawr yn wreiddiol, "
   "gyda bwa o dair cromen, y mowldin gwreiddiol, rhigol porthcwlis ac adwy i’r drysau derw hynafol sydd wedi goroesi, â llawer "
   "o strapiau a hoelion haearn; tŵr yn y gogledd-ddwyrain a thyrau eraill ar hyd y mur deheuol; y llenfur gyflawnaf ar y "
   "gorllewin; byddai gan gestyll o’r fath adeiladau pren yn y beili bob amser, fel yng Nghil-y-coed; yn nhŵr deheuol y porthdy "
   "mae ystafell llawr daear â lle tân cwfl a saethdyllau i dri chyfeiriad, ac yn y tyred sgwâr y tu ôl mae grisiau tro eang i’r "
   "ystafell uwchben, cyn lleted â’r porthdy; fe’i rhestrwyd yn Radd I fel castell esgob canoloesol pwysig, sydd mewn cyflwr "
   "rhyfeddol o dda o hyd.",
   _LB + "13718")
_s("cb23-lewis-llandaf-see", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llandaf (the city and the see)", *_LEWIS,
   "The name is a contraction of Llan ar Dâf, ‘the church on the Tâf’; according to an ancient Welsh manuscript the first "
   "church was built by Tewdrig ap Teithfallt, ‘commonly called St. Tewdric the Martyr, grandfather of the renowned King "
   "Arthur’, about the year 450; the first bishop in authentic history was Dubricius (Dyfrig), whose see was endowed by Meurig "
   "son of Tewdrig, king of Gwent; he was followed by St Teilo, who founded a college called Bangor Teilo; the church was "
   "burned by Danes in 987; Marchlwys, bishop in the reign of Hywel Dda, was chosen by the king among those who compiled his "
   "laws; Bledri (993–1022), ‘Bledri the Wise’, set up schools in every church of the diocese; Urban, consecrated in 1108, "
   "found the cathedral in great dilapidation, pulled down the old church, only 28 feet long, and from April 1120 built a new "
   "one, dedicated to St Peter and the first three bishops, Dyfrig, Teilo and Euddogwy; ‘Urban also erected houses for the "
   "residence of himself, the canons, and other members of the establishment’; Gerald of Wales was elected bishop in 1191 "
   "but refused; William de Breos, who died in March 1287, was buried in the cathedral; the cathedral suffered great injury "
   "from the forces of Owain Glyndŵr, ‘who is also said to have spoiled the neighbouring castellated mansion of the bishop’; "
   "Llandaf was then a village of two short streets ending in a square, ‘into which the great gateway of the old palace "
   "formerly opened’.",
   "Talfyriad o’r geiriau Llan ar Dâf, ‘yr eglwys ar afon Taf’, yw’r enw; yn ôl hen lawysgrif Gymraeg codwyd yr eglwys gyntaf gan "
   "Dewdrig ap Teithfallt, ‘a elwir yn gyffredin Sant Tewdrig y Merthyr, taid y Brenin Arthur enwog’, tua’r flwyddyn 450; yr "
   "esgob cyntaf mewn hanes dilys oedd Dubricius (Dyfrig), y gwaddolwyd ei esgobaeth gan Feurig fab Tewdrig, brenin Gwent; ei "
   "olynydd oedd Sant Teilo, a sefydlodd goleg o’r enw Bangor Teilo; llosgwyd yr eglwys gan Ddaniaid yn 987; dewiswyd "
   "Marchlwys, esgob yn nheyrnasiad Hywel Dda, gan y brenin ymhlith y rhai a luniodd ei gyfreithiau; sefydlodd Bledri "
   "(993–1022), ‘Bledri Ddoeth’, ysgolion ym mhob eglwys yn yr esgobaeth; cafodd Urban, a gysegrwyd yn 1108, yr eglwys "
   "gadeiriol mewn cyflwr truenus, tynnodd yr hen eglwys i lawr, dim ond 28 troedfedd o hyd, ac o Ebrill 1120 cododd un newydd, "
   "a gysegrwyd i Sant Pedr a’r tri esgob cyntaf, Dyfrig, Teilo ac Euddogwy; ‘cododd Urban hefyd dai i’w breswylio ef ei hun, "
   "y canoniaid ac aelodau eraill y sefydliad’; etholwyd Gerallt Gymro’n esgob yn 1191 ond gwrthododd; claddwyd William de "
   "Breos, a fu farw ym Mawrth 1287, yn yr eglwys gadeiriol; dioddefodd yr eglwys gadeiriol niwed mawr gan luoedd Owain Glyndŵr, "
   "‘y dywedir hefyd iddo ysbeilio plasty castellog yr esgob gerllaw’; bryd hynny pentref o ddwy stryd fer yn gorffen mewn sgwâr "
   "oedd Llandaf, ‘yr agorai porth mawr yr hen blas iddo gynt’.",
   _BHO + "pp493-505")
_s("cb23-lewis-llandaf-palace", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llandaf (the episcopal palace)", *_LEWIS,
   "‘The episcopal palace, having been spoiled by Owain Glyndwr, was never repaired’; there remain some very interesting "
   "ruins a little to the south-east of the cathedral, the principal entrance gateway and the outer walls, then the property "
   "of the heirs of the late Sir Samuel Romilly; the palace was generally thought to have been built by Bishop Urban, but a "
   "late writer referred it to the thirteenth century, since ‘it presents all the features of the Edwardan period’; Lewis adds "
   "that it was a matter of doubt whether Glyndŵr attacked it.",
   "‘Ni thrwsiwyd plas yr esgob erioed ar ôl i Owain Glyndŵr ei ysbeilio’; mae rhai adfeilion diddorol iawn yn aros ychydig i’r "
   "de-ddwyrain o’r eglwys gadeiriol, y prif borth a’r muriau allanol, eiddo etifeddion y diweddar Syr Samuel Romilly bryd "
   "hynny; credid yn gyffredin mai’r Esgob Urban a’i cododd, ond priodolodd awdur diweddar ef i’r drydedd ganrif ar ddeg, gan fod "
   "‘holl nodweddion oes Edward ynddo’; ychwanega Lewis fod amheuaeth a ymosododd Glyndŵr arno.",
   _BHO + "pp493-505")
_s("cb23-clark-llandaff", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 113, 167 and 364", *_CLARK,
   "P. 113: save those of the lord of Glamorgan, the only castle in the lordship held by a public functionary was that of the "
   "Bishop at Llandaff, ‘which seems to have been always a place of strength, though the gatehouse and enclosing wall still "
   "remaining are probably as late as the reign of Henry III. or Edward I.’ P. 167: mural towers are now and then polygonal, "
   "‘as at Stokesay, Warwick, Cardiff, and the Bishop’s Gatehouse at Llandaff’. P. 364 (Castell Coch): Owain Glyndŵr ‘is "
   "supposed to have descended by this pass when he burned the episcopal palace of Llandaff, and ravaged Cardiff’.",
   "T. 113: ar wahân i rai arglwydd Morgannwg, yr unig gastell yn yr arglwyddiaeth a ddelid gan swyddog cyhoeddus oedd un yr "
   "Esgob yn Llandaf, ‘a fu, mae’n ymddangos, yn lle cadarn erioed, er bod y porthdy a’r mur amgylchynol sy’n aros yn perthyn, "
   "mae’n debyg, i deyrnasiad Harri III neu Edward I.’ T. 167: weithiau mae tyrau mur yn amlochrog, ‘fel yn Stokesay, Warwick, "
   "Caerdydd, a Phorthdy’r Esgob yn Llandaf’. T. 364 (Castell Coch): ‘tybir’ i Owain Glyndŵr ddod i lawr drwy’r bwlch hwn pan "
   "losgodd blas yr esgob yn Llandaf ac anrheithio Caerdydd.",
   _AO + "mediaevalmilitar01claruoft")

# ---------- Blaenllyfni ----------
_s("cb23-cadw-blaen", "Cadw, scheduled monument BR009", "Cadw, heneb gofrestredig BR009",
   "Castell Blaenllynfi: scheduled monument full report (BR009)", *_CADW,
   "Castell Blaenllynfi, a medieval castle in the community of Llanfihangel Cwmdu with Bwlch and Cathedine, Powys, is a "
   "scheduled monument (BR009); its description is being updated.",
   "Mae Castell Blaenllynfi, castell canoloesol yng nghymuned Llanfihangel Cwm Du gyda Bwlch a Chathedin, Powys, yn heneb "
   "gofrestredig (BR009); mae ei disgrifiad yn cael ei ddiweddaru.",
   _SAM + "808")
_s("cb23-clark-blaen", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 499–500 and 503–505: Tretower, Blaen-Llyfni and Crickhowel", *_CLARK,
   "Of the passes between the open country of the upper Usk and the Wye, around Talgarth, Glasbury and Hay, and the valley of "
   "the lower Usk, two were especially dangerous: the pass of the Bwlch, between Buckland and Cefn Moel, and the valley of the "
   "Rhiangoll; the Bwlch was guarded by the castle of Blaen-Llyfni, ‘specially built for the defence of the Bwlch, close to "
   "the north of which it is placed’. Blaen-Llyfni, or Blaen-Llevenny, stands above the Llyfni river, a tributary to Llangorse "
   "Lake; in plan it was a parallelogram within four curtain walls with towers at the angles, and apparently a gatehouse "
   "towards the north-east; part of the north wall stands, the rest is a heap of ruins; it occupied a natural tump about 20 "
   "feet above the outer level, with a ditch round it, in parts wet; it stands on a slope, very steep and strong towards the "
   "north; it was built by, and long belonged to, the Norman lords of Brecknock, and on an attainder or minority was held by "
   "the Crown, so that it appears from time to time in the records of the realm; it seems of the age of Henry III or somewhat "
   "earlier; in Buck’s time, 1741, much of the curtain remained and parts of the tower.",
   "O’r bylchau rhwng gwlad agored Wysg uchaf a Gwy, o gwmpas Talgarth, y Clas-ar-Wy a’r Gelli, a dyffryn Wysg isaf, roedd dau’n "
   "arbennig o beryglus: bwlch y Bwlch, rhwng Bwcland a Chefn Moel, a dyffryn Rhiangoll; gwarchodid y Bwlch gan gastell "
   "Blaenllyfni, ‘a godwyd yn unswydd i amddiffyn y Bwlch, ac sy’n sefyll yn agos i’r gogledd ohono’. Saif Blaenllyfni uwchben "
   "afon Llyfni, un o lednentydd Llyn Syfaddan; ei gynllun oedd paralelogram o fewn pedwar llenfur gyda thyrau ar y corneli, a "
   "phorthdy, mae’n debyg, tua’r gogledd-ddwyrain; mae rhan o’r mur gogleddol yn sefyll, a’r gweddill yn bentwr o adfeilion; "
   "safai ar dwmpath naturiol tua 20 troedfedd uwchlaw’r tir o’i amgylch, â ffos o’i gwmpas, yn wlyb mewn mannau; saif ar "
   "lethr, serth a chryf iawn tua’r gogledd; fe’i codwyd gan arglwyddi Normanaidd Brycheiniog, a fu’n berchen arno am amser "
   "maith, ac ar adeg difreinio neu leiafrif fe’i delid gan y Goron, fel ei fod yn ymddangos o bryd i’w gilydd yng nghofnodion "
   "y deyrnas; ymddengys ei fod o oes Harri III neu ychydig yn gynharach; yn amser Buck, 1741, roedd llawer o’r llenfur a "
   "rhannau o’r tŵr yn aros.",
   _AO + "medivalmilitarya02clar")
_s("cb23-lewis-cathedine", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Cathedine (Tîr y Caeth Adyn)", *_LEWIS,
   "The name, according to Theophilus Jones, means ‘the land of the wretched captive’, the parish having been set aside by "
   "Bernard de Neufmarché for the keep of Gwrgan son of Bleddyn, the deposed ruler, whom he held in Brecon Castle; ‘in a low "
   "situation, commanded on almost every side by more elevated ground, anciently stood the splendid castle of Blaenllynvi, "
   "the head of the lordship of Welsh Talgarth, and of the borough of Blaenllynvi’; its founder is unknown; some writers "
   "thought it was Brecenanmere, stormed by Æthelflæd of Mercia, but there are ‘many forcible objections’; it was probably "
   "built by a lord marcher; it was part of the lands of William de Breos, forfeited under John, who gave it to Peter "
   "FitzHerbert; Giles de Breos took it from him; after Reginald de Breos made his peace it went back to FitzHerbert, and after "
   "him to Walrond de Teys, from whom Peter de Montfort took it; it then passed to the Despensers and Mortimers, and in the "
   "reign of James I was granted to Sir David Williams of Gwernyfed; Leland wrote: ‘The Honor of Blaen Lleueni standing in a "
   "Valley ys in the Walsche Talegarth, wher is yet the Shape of a veri fair Castel now dekeiyng, and by was a Borow Town now "
   "also in Decay … Though Blaine Lleueni be in the Walsch Talegarth, yet the Tenauntes kepe the Engglisch Tenor’; in 1849 "
   "only fragments of an old wall remained, and of the old borough, ‘not even a single vestige’; Llangorse Mere, seven miles "
   "round, washes one side of the parish.",
   "Ystyr yr enw, yn ôl Theophilus Jones, yw ‘tir y caeth adyn’, gan i Bernard de Neufmarché neilltuo’r plwyf i gynnal Gwrgan "
   "fab Bleddyn, y rheolwr a ddiorseddwyd, a gadwai’n garcharor yng nghastell Aberhonddu; ‘mewn safle isel, a thir uwch yn ei "
   "reoli ar bron bob ochr, y safai gynt gastell ysblennydd Blaenllynfi, pen arglwyddiaeth Talgarth Gymreig a bwrdeistref "
   "Blaenllynfi’; ni wyddys pwy a’i sefydlodd; credai rhai awduron mai Brecenanmere ydoedd, a gipiwyd gan Æthelflæd o Fersia, "
   "ond mae ‘llawer o wrthwynebiadau grymus’; mae’n debyg mai arglwydd o’r Mers a’i cododd; roedd yn rhan o diroedd William de "
   "Breos, a fforffedwyd dan John, a’i rhoddodd i Peter FitzHerbert; cymerodd Giles de Breos ef oddi arno; wedi i Reginald de "
   "Breos wneud ei heddwch aeth yn ôl i FitzHerbert, ac ar ei ôl ef i Walrond de Teys, a chymerodd Peter de Montfort ef oddi "
   "arno; aeth wedyn i’r Despenseriaid a’r Mortimeriaid, ac yn nheyrnasiad Iago I fe’i rhoddwyd i Syr David Williams o "
   "Wernyfed; ysgrifennodd Leland: ‘The Honor of Blaen Lleueni standing in a Valley ys in the Walsche Talegarth, wher is yet "
   "the Shape of a veri fair Castel now dekeiyng, and by was a Borow Town now also in Decay … Though Blaine Lleueni be in the "
   "Walsch Talegarth, yet the Tenauntes kepe the Engglisch Tenor’; yn 1849 dim ond darnau o hen fur oedd ar ôl, ac o’r hen "
   "fwrdeistref ‘dim un olion’; mae Llyn Syfaddan, saith milltir o’i amgylch, yn golchi un ochr i’r plwyf.",
   _BHO + "pp228-238")

# ---------- Bleddfa ----------
_s("cb23-cadw-bleddfa", "Cadw, scheduled monument RD061", "Cadw, heneb gofrestredig RD061",
   "Mound and Bailey Castle, Bleddfa: scheduled monument full report (RD061)", *_CADW,
   "The remains of a motte and ditch of the medieval period, in the community of Llangunllo; a mutilated oval mound about 46 "
   "metres north-west to south-east by 36 metres and up to 9 metres high, surrounded by a ditch and counterscarp; traces of "
   "masonry have been noted on the summit; the castle is first mentioned in 1195, when the stone tower may have been built; "
   "it was captured by Llywelyn ap Gruffudd in 1262 and is said to have been derelict by 1304; the bailey probably lay to the "
   "north of the motte, within the outline of the modern field; well preserved, with a strong probability of structural "
   "evidence and intact deposits.",
   "Gweddillion mwnt a ffos o’r Oesoedd Canol, yng nghymuned Llangynllo; twmpath hirgrwn wedi’i anafu, tua 46 metr o’r "
   "gogledd-orllewin i’r de-ddwyrain wrth 36 metr a hyd at 9 metr o uchder, â ffos a gwrthglawdd o’i amgylch; gwelwyd olion "
   "gwaith maen ar y copa; sonnir am y castell gyntaf yn 1195, pan godwyd y tŵr carreg efallai; cipiwyd ef gan Lywelyn ap "
   "Gruffudd yn 1262 a dywedir ei fod yn adfail erbyn 1304; mae’n debyg fod y beili i’r gogledd o’r mwnt, o fewn ffiniau’r cae "
   "presennol; mewn cyflwr da, a phob tebygolrwydd fod olion adeiladau a dyddodion cyfan ynddo.",
   _SAM + "1928")
_s("cb23-lewis-blethva", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Blethva (Bleddva)", *_LEWIS,
   "A parish in the union of Knighton, partly in the hundred of Cefnllys and partly in that of Knighton, 6 miles west-south-west "
   "of Knighton; situated partly in a valley, within the bounds of the forest of Blethva, near the river Lugg; bounded by "
   "Llangunllo, Cascob, Pilleth and Llanfihangel Rhydithon; crossed by the high road from Knighton and Presteigne to Penybont "
   "and Rhayader; about 4,400 acres, half well-cultivated land and half sheepwalks; the petty sessions for the hundred were "
   "sometimes held here; the church, dedicated to St Mary, a large building of nave and chancel.",
   "Plwyf yn undeb Trefyclo, rhan yng nghantref Cefnllys a rhan yn un Trefyclo, 6 milltir i’r gorllewin-dde-orllewin o "
   "Drefyclo; yn rhannol mewn dyffryn, o fewn ffiniau fforest Bleddfa, ger afon Llugwy; yn ffinio â Llangynllo, Casgob, "
   "Pilalau a Llanfihangel Rhydieithon; mae’r briffordd o Drefyclo a Llanandras i Ben-y-bont a Rhaeadr yn ei groesi; tua 4,400 "
   "erw, hanner yn dir wedi’i drin yn dda a hanner yn rhosydd defaid; cynhelid sesiynau bach y cantref yma weithiau; yr eglwys, "
   "a gysegrwyd i’r Santes Fair, yn adeilad mawr o gorff a changell.",
   _BHO + "pp88-92")
_s("cb23-jw-blaiddfa", "Williams, History of Radnorshire", "Williams, History of Radnorshire",
   "The History of Radnorshire, pp. 86 and 260–264: Cefn-y-llys hundred and the parish of Blaiddfa",
   "Jonathan Williams (Tenby: R. Mason, 1859); Internet Archive", "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859); Internet Archive",
   "Cefn-y-llys hundred took its name from the castle of Cefnllys and held nine parishes, Blaiddfa, Cefn-y-llys, Llanbadarn "
   "Fawr, Llandegla, Llanfihangel Rhydieithon, Llangunllo, Llandrindod, Pilleth and Whitton, in the old commotes of "
   "Swydd Wynogion and Swydd yr Allt in the cantref of Elfael (as Williams has it); the county had three forests, Cnwclas, "
   "Blaiddfa and Radnor; the parish of Blaiddfa held more than 4,000 acres, about 1,200 of hills and 400 of wood, and one "
   "forest, ‘in ancient times exposed to the cruel incursions of wolves’, by then a secure and profitable sheep-walk held "
   "from the Crown; Monaughty, an old manor house of 1638 initials, stood in the parish, and part of its estate, called Clog, "
   "had been one of the gifts of Roger Mortimer to Abbey Cwmhir; the church is dedicated to St Mary.",
   "Cafodd cantref Cefn-y-llys ei enw o gastell Cefnllys ac roedd naw plwyf ynddo, Bleddfa, Cefn-y-llys, Llanbadarn Fawr, "
   "Llandeglau, Llanfihangel Rhydieithon, Llangynllo, Llandrindod, Pilalau a Whitton, yn hen gymydau Swydd Wynogion a Swydd yr "
   "Allt yng nghantref Elfael (yn ôl Williams); roedd tair fforest yn y sir, Cnwclas, Bleddfa a Maesyfed; roedd dros 4,000 erw "
   "ym mhlwyf Bleddfa, tua 1,200 ohonynt yn fryniau a 400 yn goed, ac un fforest, ‘a fu gynt yn agored i gyrchoedd creulon "
   "bleiddiaid’, erbyn hynny’n rhostir defaid diogel a phroffidiol a ddelid gan y Goron; safai Mynachdy, hen faenordy, yn y "
   "plwyf, a bu rhan o’i stad, o’r enw Clog, yn un o roddion Roger Mortimer i Abaty Cwm-hir; cysegrwyd yr eglwys i’r Santes Fair.",
   _AO + "historyradnorsh00willgoog")

# ---------- Bron Felin ----------
_s("cb23-rcahm-bronfelin", "RCAHMW, Montgomery Inventory", "CBHC, Rhestr Trefaldwyn",
   "An Inventory of the Ancient and Historical Monuments of the County of Montgomery, pp. 69–70: Llandinam, nos. 335 and 336",
   "Royal Commission on the Ancient and Historical Monuments of Wales and Monmouthshire (London: HMSO, 1911); Internet Archive",
   "Comisiwn Brenhinol Henebion Cymru a Sir Fynwy (Llundain: HMSO, 1911); Internet Archive",
   "No. 335, Bronfelin Mound, listed among castle mounts without enclosures, marked ‘Tumulus’ on the Ordnance map: a mound on "
   "a shelf of rising ground overlooking the valley of the Severn, about half a mile east of Moat Lane Junction; 30 feet high "
   "and 30 feet across the top; no defence but the steepness of its slope, which has been artificially increased, and open "
   "to the rising ground behind; an old trackway passes in front of it, and an earthen rampart at the foot of the slope may "
   "have been meant for defence; the ground behind is swampy; less than a mile from the Moat (no. 336), which is hidden from "
   "it by a projecting hill; like the mound at Aberhafesp across the Severn, and ‘so indefinite that excavation alone can "
   "settle its true character’ (visited 10 September 1909). No. 336, the Moat, ‘a fairly perfect example of the "
   "mound-and-bailey type’, on the south bank of the Severn: a mound about 45 feet high, 175 yards round at its foot, in a wet "
   "moat about 25 feet wide and 12 deep, with an inner and an outer enclosure.",
   "Rhif 335, Twmpath Bronfelin, a restrir ymhlith mwntiau castell heb glostiroedd, ac a nodir yn ‘Tumulus’ ar fap yr Arolwg "
   "Ordnans: twmpath ar silff o dir yn codi uwchben dyffryn Hafren, tua hanner milltir i’r dwyrain o Gyffordd Moat Lane; 30 "
   "troedfedd o uchder a 30 troedfedd ar draws ei gopa; dim amddiffynfa ond serthrwydd ei lethr, a gynyddwyd gan law dyn, ac yn "
   "agored i’r tir sy’n codi y tu ôl iddo; mae hen lwybr yn mynd heibio i’w flaen, a gallai clawdd pridd wrth droed y llethr fod "
   "wedi’i fwriadu i’w amddiffyn; mae’r tir y tu ôl yn gorsiog; llai na milltir o’r Moat (rhif 336), a guddir rhagddo gan fryn "
   "sy’n ymwthio allan; yn debyg i’r twmpath yn Aberhafesb dros Hafren, ac ‘mor amhendant mai cloddio’n unig a all setlo’i "
   "wir natur’ (ymwelwyd 10 Medi 1909). Rhif 336, y Moat, ‘enghraifft weddol berffaith o’r math mwnt a beili’, ar lan ddeheuol "
   "Hafren: twmpath tua 45 troedfedd o uchder, 175 llath o’i amgylch wrth ei droed, mewn ffos wlyb tua 25 troedfedd o led a 12 "
   "o ddyfnder, gyda chlostir mewnol ac allanol.",
   _AO + "inventoryofancie00roya")
_s("cb23-cadw-bronfelin", "Cadw, scheduled monument MG051", "Cadw, heneb gofrestredig MG051",
   "Bron-Felin Mound and Bailey Castle: scheduled monument full report (MG051)", *_CADW,
   "The remains of a motte and bailey castle, a military stronghold of the medieval period, in the community of Llandinam; "
   "of national importance for what it may tell of medieval defence; well preserved, and expected to hold archaeological "
   "evidence of its date, building and use.",
   "Gweddillion castell mwnt a beili, cadarnle milwrol o’r Oesoedd Canol, yng nghymuned Llandinam; o bwys cenedlaethol am yr hyn "
   "y gall ei ddweud am amddiffyn yn yr Oesoedd Canol; mewn cyflwr da, a disgwylir iddo gadw tystiolaeth archaeolegol am ei "
   "oed, ei adeiladu a’i ddefnydd.",
   _SAM + "1987")
_s("cb23-lewis-llandinam", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llandinam", *_LEWIS,
   "A parish in the hundred of Llanidloes, 6½ miles east-north-east of Llanidloes on the road to Newtown; the village stands on "
   "the south-eastern bank of the Severn, in a narrow, well-farmed vale between hanging woods; the waste was allotted under "
   "the Arwystli inclosure act of 1816; the church, dedicated to St Llonio, who lived in the sixth century, is said to have been "
   "built partly with stone from the ruined fortifications of Caersws; within the parish are three old encampments, the most "
   "perfect called the Moat, about a mile south-east of the Roman station at Caersws, joined by a smaller one ending in a high "
   "mound inside a broad, deep moat, and a quarter of a mile off, on a height, a third called Caer Fechan.",
   "Plwyf yng nghantref Llanidloes, 6½ milltir i’r dwyrain-gogledd-ddwyrain o Lanidloes ar y ffordd i’r Drenewydd; saif y pentref "
   "ar lan dde-ddwyreiniol Hafren, mewn dyffryn cul wedi’i ffermio’n dda rhwng coedydd crog; rhannwyd y tir comin dan ddeddf "
   "cau tiroedd Arwystli yn 1816; dywedir i’r eglwys, a gysegrwyd i Sant Llonio, a fu fyw yn y chweched ganrif, gael ei chodi’n "
   "rhannol â cherrig o amddiffynfeydd adfeiliedig Caersŵs; yn y plwyf mae tri hen wersyll, a’r mwyaf perffaith ohonynt yw’r "
   "Moat, tua milltir i’r de-ddwyrain o’r orsaf Rufeinig yng Nghaersŵs, gydag un llai ynghlwm wrtho yn gorffen mewn twmpath uchel "
   "o fewn ffos lydan, ddofn, a chwarter milltir i ffwrdd, ar fryn, drydydd o’r enw Caer Fechan.",
   _BHO + "pp524-536")
_s("cb23-lloyd1-arwystli", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 206 and 249–250", *_LLOYD,
   "Arwystli, ‘the land of the head waters of the Severn’, was a cantref that ‘filled a far larger space in Welsh history’; "
   "originally part of Powys, its rulers were so closely tied to Gwynedd that it was often treated as belonging to Aberffraw "
   "rather than Mathrafal, and it became permanently attached to the bishopric of Bangor; its two commotes were Uwch Coed and "
   "Is Coed, from a stretch of forest in the middle of the cantref, and their royal courts appear to have been at Talgarth near "
   "Trefeglwys and at Caersws; Llandinam was the mother church of Llanidloes and Llanwnnog, had an abbot as late as the twelfth "
   "century and was still held by a group of clergy at the time of the Edwardian conquest (pp. 249–250; also p. 206).",
   "Roedd Arwystli, ‘gwlad blaenddyfroedd Hafren’, yn gantref a ‘lanwai le llawer mwy yn hanes Cymru’; yn rhan o Bowys yn "
   "wreiddiol, roedd ei reolwyr mor glòs wrth Wynedd nes y’i trinid yn aml fel rhan o deyrnas Aberffraw yn hytrach na Mathrafal, "
   "ac fe’i cysylltwyd am byth ag esgobaeth Bangor; ei ddau gwmwd oedd Uwch Coed ac Is Coed, ar ôl darn o fforest yng nghanol y "
   "cantref, ac ymddengys mai yn Nhalgarth ger Trefeglwys ac yng Nghaersŵs yr oedd eu llysoedd brenhinol; Llandinam oedd "
   "mam-eglwys Llanidloes a Llanwnnog, roedd abad ynddi mor ddiweddar â’r ddeuddegfed ganrif, ac roedd yn dal yn nwylo grŵp o "
   "glerigwyr adeg y goncwest Edwardaidd (tt. 249–250; hefyd t. 206).",
   _L1)
_s("cb23-lloyd2-arwystli", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 378, 510, 566 and 584", *_LLOYD,
   "P. 378: Trahaearn ap Caradog, who seized Gwynedd in 1075, had his first seat of power in the cantref of Arwystli, which, "
   "though closely linked with Gwynedd, was locally part of Powys. P. 510: in 1162 Hywel ab Ieuaf of Arwystli took the castle "
   "of Tafolwern by surprise, but Owain Gwynedd drove him out, ravaged his lands as far as Llandinam and beat him with great "
   "slaughter in a pitched battle. P. 566: in Arwystli the house of Trahaearn kept its old place; Hywel ab Ieuaf died in 1185 "
   "and was followed by his son Owain, called Owain o’r Brithdir. P. 584: on Owain’s death in 1197 Gwenwynwyn attached "
   "Arwystli, ‘which had for ages been within Powys, but not of it, ruled by a separate dynasty and a different ecclesiastical "
   "authority’, to his own lands, though it stayed for centuries in the diocese of Bangor.",
   "T. 378: roedd sedd gyntaf grym Trahaearn ap Caradog, a gipiodd Wynedd yn 1075, yng nghantref Arwystli, a oedd, er ei "
   "gysylltiad agos â Gwynedd, yn rhan o Bowys yn lleol. T. 510: yn 1162 cipiodd Hywel ab Ieuaf o Arwystli gastell Tafolwern "
   "yn ddirybudd, ond gyrrodd Owain Gwynedd ef allan, anrheithio ei diroedd hyd Landinam a’i drechu â lladdfa fawr mewn brwydr "
   "agored. T. 566: yn Arwystli cadwodd tylwyth Trahaearn ei hen safle; bu farw Hywel ab Ieuaf yn 1185 a’i olynu gan ei fab "
   "Owain, a elwid Owain o’r Brithdir. T. 584: pan fu farw Owain yn 1197 cysylltodd Gwenwynwyn Arwystli, ‘a fu ers oesoedd o "
   "fewn Powys ond nid yn rhan ohoni, dan linach ar wahân ac awdurdod eglwysig gwahanol’, â’i diroedd ei hun, er iddo aros am "
   "ganrifoedd yn esgobaeth Bangor.",
   _L2)

# ---------- Bryn Amlwg ----------
_s("cb23-rm-kerry", "Rowley-Morris, History of the Parish of Kerry", "Rowley-Morris, History of the Parish of Kerry",
   "‘A History of the Parish of Kerry’, Montgomeryshire Collections XXV (1891), pp. 26–29", "E. Rowley-Morris; " + _MONT[0],
   "E. Rowley-Morris; " + _MONT[1],
   "The boundary between Kerry and the lordship of Clun ran by the Rhyddwr brook, which rises on Kerry Hill; in a suit of "
   "1576 about the bounds of Clun, Morris ap Owen of Reilth, about eighty, said that some sixty years before, when the lords "
   "of Clun and of Kerry each held royal rights in their lordships, he saw two men hanged on the same day, one by the steward "
   "and officers of Clun on one side of the Rhyddwr and the other by those of Kerry on the other side, less than a bowshot "
   "apart; ‘closely adjacent to the spot’ stand the ruins of a small castle, marked on the Ordnance map as ‘Castle Bryn Amlwg’ "
   "or ‘Castell Cefn Vron’, with a local name of its own; it stands on a rise some two or three hundred yards from the "
   "boundary of the lordship of Clun; ‘it has no history’; a mile to the east, on the summit of Gwridd, traces of old hill "
   "cultivation could once be seen; by the Act of 27 Henry VIII the whole of Clun was set in the new county of Montgomery, "
   "though it was later restored to Shropshire, where it was first taxed in the subsidy of 1549–50 (p. 29, note).",
   "Rhedai’r ffin rhwng Ceri ac arglwyddiaeth Colunwy ar hyd nant Rhyddwr, sy’n tarddu ar Fryniau Ceri; mewn achos yn 1576 am "
   "ffiniau Colunwy, dywedodd Morris ab Owen o Reilth, tua phedwar ugain oed, iddo weld tua thrigain mlynedd ynghynt, pan "
   "ddaliai arglwyddi Colunwy a Cheri hawliau brenhinol yn eu harglwyddiaethau, ddau ddyn yn cael eu crogi ar yr un diwrnod, un "
   "gan stiward a swyddogion Colunwy ar un ochr i’r Rhyddwr a’r llall gan rai Ceri ar yr ochr arall, lai nag ergyd bwa oddi wrth "
   "ei gilydd; ‘yn agos iawn i’r fan’ saif adfeilion castell bach, a nodir ar fap yr Arolwg Ordnans yn ‘Castle Bryn Amlwg’ neu "
   "‘Castell Cefn Vron’, ag enw lleol ei hun hefyd; saif ar godiad tir rhyw ddau neu dri chan llath o ffin arglwyddiaeth "
   "Colunwy; ‘nid oes iddo hanes’; filltir i’r dwyrain, ar gopa’r Gwridd, gellid gweld gynt olion hen amaethu ar y bryniau; trwy "
   "Ddeddf 27 Harri VIII gosodwyd Colunwy gyfan yn sir newydd Trefaldwyn, er iddi gael ei rhoi’n ôl i Swydd Amwythig yn "
   "ddiweddarach, lle trethwyd hi gyntaf yng nghymhorthdal 1549–50 (t. 29, nodyn).",
   _AO + "collectionshisto25powyuoft")
_s("cb23-mc7-finds", "Montgomeryshire Collections VII", "Montgomeryshire Collections VII",
   "Montgomeryshire Collections VII (1874): gifts to the Powysland Museum", *_MONT,
   "Among the gifts listed: a bronze celt, 4½ inches long, found at Castle Amlwg; a spear or arrow-head, 3¼ inches long, found "
   "at Castle Amlwg; and a brass ornament with pendants, part of a fifteenth-century horse trapping, found with other articles "
   "at Castle Bryn Amlwg, in Bettws parish.",
   "Ymhlith y rhoddion a restrir: bwyell efydd, 4½ modfedd o hyd, a gafwyd yng Nghastell Amlwg; blaen gwaywffon neu saeth, 3¼ "
   "modfedd o hyd, a gafwyd yng Nghastell Amlwg; ac addurn pres â thlysau crog, rhan o harnais ceffyl o’r bymthegfed ganrif, a "
   "gafwyd gyda phethau eraill yng Nghastell Bryn Amlwg, ym mhlwyf Betws.",
   _AO + "collectionshisto07powy")
_s("cb23-lewis-kerry", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Kerry (Ceri)", *_LEWIS,
   "Kerry, or Ceri, was in old times a commote taking in the parishes of Kerry and Mochdre, its church called Llanfihangel yng "
   "Ngheri; Gerald of Wales, archdeacon of Brecknock, contested the church with Adam, bishop of St Asaph, sending for help to "
   "two lords of the country, Einion Clud and Cadwallon, and, after mass and the ringing of the bells, the bishop and his "
   "party rode off amid the shouts and pelting of the crowd; in 1228 Henry III, after relieving Montgomery, advanced into the "
   "Vale of Kerry against Llywelyn ab Iorwerth, cut down a great wood and began a castle, but the Welsh so harassed him that "
   "after three months he gave it up and agreed to raze the works, ‘since called Hubert’s Folly’; William de Breos was "
   "taken prisoner by the Welsh in one of the fights; the parish, 13 miles long, is bounded on the south by Radnorshire and "
   "Shropshire, and its hills fed 12,000 to 15,000 sheep in summer.",
   "Roedd Ceri gynt yn gwmwd a gynhwysai blwyfi Ceri a Mochdre, a’i eglwys yn Llanfihangel yng Ngheri; ymrysonodd Gerallt Gymro, "
   "archddiacon Brycheiniog, am yr eglwys ag Adda, esgob Llanelwy, gan anfon am gymorth at ddau arglwydd o’r wlad, Einion Clud a "
   "Chadwallon, ac wedi’r offeren a chanu’r clychau, marchogodd yr esgob a’i blaid i ffwrdd ynghanol bloeddio a thaflu’r dyrfa; "
   "yn 1228, wedi achub Trefaldwyn, aeth Harri III i Ddyffryn Ceri yn erbyn Llywelyn ab Iorwerth, torri coedwig fawr a dechrau "
   "castell, ond blinodd y Cymry ef gymaint nes iddo, wedi tri mis, roi’r gorau iddi a chytuno i chwalu’r gwaith, ‘a elwir byth "
   "er hynny’n Ffolineb Hubert’; daliwyd William de Breos yn garcharor gan y Cymry yn un o’r ymladdfeydd; mae’r plwyf, 13 "
   "milltir o hyd, yn ffinio ar y de â Sir Faesyfed a Swydd Amwythig, a bwydai ei fryniau 12,000 i 15,000 o ddefaid yn yr haf.",
   _BHO + "pp445-456")
_s("cb23-lloyd-1228", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 667–668: the Kerry campaign of 1228", *_LLOYD,
   "When the royal host invaded Kerry and Hubert de Burgh began to build there another strong castle, ‘to threaten Llywelyn’s "
   "lands in Arwystli’, the prince of Gwynedd plunged into the fray; the Welsh had the help of the country folk, among them "
   "the men of the Cwm Hir grange at Gwern y Gof, whose house the English burnt; the rough, wooded country, the difficulty of "
   "feeding Henry’s great army and the quarrels of the host all told against the king; William de Breos was captured while "
   "foraging; in October there was ‘a humiliating retreat’, the commote was restored to Welsh rule, and Henry undertook to "
   "raze the half-built castle, for which Llywelyn paid £2,000; the justiciar had called it ‘Hubert’s Folly’. The names Cefn "
   "y Coed, Bron y Coed and Goetre still keep the memory of the great wood; the king was at Kerry from 25 September to 4 "
   "October.",
   "Pan oresgynnodd llu’r brenin Geri ac i Hubert de Burgh ddechrau codi castell cryf arall yno, ‘i fygwth tiroedd Llywelyn yn "
   "Arwystli’, taflodd tywysog Gwynedd ei hun i’r frwydr; cafodd y Cymry gymorth gwerin y wlad, yn eu plith wŷr maenor Cwm-hir "
   "yng Ngwern y Gof, a losgwyd eu tŷ gan y Saeson; roedd y wlad arw, goediog, yr anhawster i fwydo byddin fawr Harri a "
   "chwerylon y llu i gyd yn erbyn y brenin; daliwyd William de Breos wrth chwilota am fwyd; ym mis Hydref cafwyd ‘enciliad "
   "cywilyddus’, adferwyd y cwmwd i reolaeth Gymreig, ac ymrwymodd Harri i chwalu’r castell hanner-codiedig, a thalodd "
   "Llywelyn £2,000 am hynny; roedd yr ustus wedi ei alw’n ‘Ffolineb Hubert’. Cedwir cof am y goedwig fawr yn yr enwau Cefn y "
   "Coed, Bron y Coed a Goetre; bu’r brenin yng Ngheri o 25 Medi hyd 4 Hydref.",
   _L2)

# ---------- Bryn Bras ----------
_s("cb23-cadw-brynbras", "Cadw listed building 3804", "Adeilad rhestredig Cadw 3804",
   "Bryn Bras Castle, Llanrug (listed building 3804, Grade II*), full report", *_CADW,
   "On a triangular site where the road from Cwm-y-glo to Llanrug meets the mountain road from Llanrug to Llanberis; church "
   "records show a large farmhouse here in 1751, the core of the present house; built for Thomas Williams, a Bangor "
   "solicitor, in two stages between 1830 and 1835: the architect of the first (the three-bay central block, 1830–2) is "
   "unknown, but the second (1832–5: the round Flag Tower, the stair turret and the D-shaped north tower, giving the look of a "
   "medieval castle) is almost certainly by Thomas Hopper, then also at work on Penrhyn Castle; castle, outbuildings and lodges "
   "appear in their present form on the tithe map of 1839; after Williams died in 1874 it changed hands often, the chief owners "
   "for the buildings being Captain Frank Stewart Barnard, philanthropist (1897–1917), and Duncan Elliot Alves, a New Zealand "
   "oil magnate (1920–40), whose wheatsheaf crest and motto ‘DEO FAVENTE’ appear on the buildings and on the bridge of 1921–2 "
   "that links the two parts of the site; in the 1920s Lloyd George often visited; the present owners bought it in 1965 and "
   "restored much of the gardens; in the neo-Norman style typical of Hopper, less severe and more domestic than Penrhyn; the "
   "garden front has three round-headed arches with chevron decoration and four slender battlemented turrets; Hopper’s "
   "neo-Norman doorway of three orders opens into an entrance hall of cable, chevron and beak-head mouldings, with a slate "
   "fireplace almost the same as the one in the library at Penrhyn; a staircase hall of about 1920, a dining room with a "
   "massive Hopper slate fireplace; the north tower, burnt out in the 1880s, was restored by Barnard about 1907 as a library, "
   "and from 1940 to 1946 was a Catholic chapel while the house was a school; on the arch over the Llanberis road, a beacon "
   "crowned with a crown of Richard II and heraldic dragons, made by D. J. Williams and Son of Caernarfon in 1925; most of "
   "Hopper’s surviving work is in the Flag Tower.",
   "Ar safle trionglog lle mae’r ffordd o Gwm-y-glo i Lanrug yn cwrdd â ffordd y mynydd o Lanrug i Lanberis; dengys cofnodion "
   "eglwys ffermdy mawr yma yn 1751, craidd y tŷ presennol; fe’i codwyd i Thomas Williams, cyfreithiwr o Fangor, mewn dau gam "
   "rhwng 1830 a 1835: ni wyddys pwy oedd pensaer y cyntaf (y bloc canol tri bae, 1830–2), ond mae’r ail (1832–5: Tŵr y Faner "
   "crwn, y tyred grisiau a’r tŵr gogleddol siâp D, a roddodd iddo olwg castell canoloesol) bron yn sicr yn waith Thomas Hopper, "
   "a oedd ar yr un pryd yn gweithio ar Gastell Penrhyn; mae’r castell, yr adeiladau allan a’r porthdai ar fap y degwm yn 1839 "
   "fel y maent heddiw; wedi i Williams farw yn 1874 newidiodd ddwylo’n aml, a’r prif berchnogion o ran yr adeiladau oedd y "
   "Capten Frank Stewart Barnard, dyngarwr (1897–1917), a Duncan Elliot Alves, gŵr cyfoethog o fyd olew Seland Newydd "
   "(1920–40), y mae ei arfbais ysgub wenith a’i arwyddair ‘DEO FAVENTE’ ar yr adeiladau ac ar bont 1921–2 sy’n cysylltu dwy ran "
   "y safle; yn y 1920au roedd Lloyd George yn ymwelydd cyson; prynodd y perchnogion presennol ef yn 1965 ac adfer llawer o’r "
   "gerddi; yn null neo-Normanaidd nodweddiadol Hopper, llai llym a mwy cartrefol na Phenrhyn; mae gan ffrynt yr ardd dri bwa "
   "pen crwn ag addurn igam-ogam a phedwar tyred main â bylchfuriau; mae drws neo-Normanaidd Hopper o dair urdd yn agor i gyntedd "
   "o fowldinau cebl, igam-ogam a phig-aderyn, gyda lle tân llechen bron yr un fath â’r un yn llyfrgell Penrhyn; neuadd risiau o "
   "tua 1920, ystafell fwyta â lle tân llechen anferth gan Hopper; adferwyd y tŵr gogleddol, a losgwyd yn yr 1880au, gan Barnard "
   "tua 1907 yn llyfrgell, ac o 1940 i 1946 bu’n gapel Catholig tra oedd y tŷ’n ysgol; ar y bwa dros ffordd Llanberis, coelcerth "
   "haearn wedi’i choroni â choron Rhisiart II a dreigiau herodrol, a wnaed gan D. J. Williams a’i Fab, Caernarfon, yn 1925; "
   "mae’r rhan fwyaf o waith Hopper sydd wedi goroesi yn Nhŵr y Faner.",
   _LB + "3804")
_s("cb23-lewis-llanrug", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Llanrûg, or Llanfihangel-yn-Rûg", *_LEWIS,
   "A parish in the hundred of Isgorfai, 3½ miles east of Caernarfon on the new road to Capel Curig; bounded on the north by "
   "the Seiont and on the east and south by Llanberis; 4,105 acres, stony and mountainous, with heights that look over the "
   "Snowdon range and Caernarfon bay; among its good houses ‘Brynbrâs Castle’; it holds the village of Cwm-y-glo; its quarries "
   "gave a reddish or brown slate, the largest, Glyn Rhonwy, belonging to Lord Newborough, and the slates once went down the "
   "Llanberis lakes by boat and then by cart to Caernarfon; the church is dedicated to St Michael.",
   "Plwyf yng nghantref Is Gwyrfai, 3½ milltir i’r dwyrain o Gaernarfon ar y ffordd newydd i Gapel Curig; yn ffinio ar y "
   "gogledd ag afon Seiont ac ar y dwyrain a’r de â Llanberis; 4,105 erw, caregog a mynyddig, â bryniau sy’n edrych dros "
   "fynyddoedd yr Wyddfa a bae Caernarfon; ymhlith ei dai da mae ‘Brynbrâs Castle’; ynddo mae pentref Cwm-y-glo; rhoddai ei "
   "chwareli lechen gochlyd neu frown, a’r fwyaf, Glyn Rhonwy, yn eiddo i’r Arglwydd Newborough, ac âi’r llechi gynt mewn cychod "
   "i lawr llynnoedd Llanberis ac yna mewn certi i Gaernarfon; cysegrwyd yr eglwys i Sant Mihangel.",
   _BHO + "pp85-98")

# ---------- Bryn Castell ----------
_s("cb23-cadw-bryncastell", "Cadw, scheduled monument CN092", "Cadw, heneb gofrestredig CN092",
   "Bryn Castell: scheduled monument full report (CN092)", *_CADW,
   "The remains of a medieval earthwork castle in the community of Caerhun: a motte, a mound just over 100 metres round and "
   "4.5 metres high, its top 16 metres north to south by 10 east to west; stone robbing has taken part of the east side; no "
   "sign of a bailey; ‘the castle was constructed to control access across the important crossing of the Conwy river to the "
   "south’, and its important views when built were in an arc southwards, from east to south-west.",
   "Gweddillion castell pridd canoloesol yng nghymuned Caerhun: mwnt, twmpath ychydig dros 100 metr o’i amgylch a 4.5 metr o "
   "uchder, ei gopa’n 16 metr o’r gogledd i’r de wrth 10 o’r dwyrain i’r gorllewin; mae dwyn cerrig wedi mynd â rhan o’r ochr "
   "ddwyreiniol; dim arwydd o feili; ‘codwyd y castell i reoli’r ffordd dros groesfan bwysig afon Conwy i’r de’, a’r golygfeydd "
   "pwysig pan godwyd ef oedd mewn bwa tua’r de, o’r dwyrain i’r de-orllewin.",
   _SAM + "3399")
_s("cb23-pennant-talycafn", "Pennant, Tours in Wales, iii", "Pennant, Tours in Wales, iii",
   "Tours in Wales, vol. III, pp. 128–130: from Conwy to Caer Hen",
   "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
   "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive",
   "On the road from Conwy towards Caer Hen, Pennant passed near Cymryd, ‘a place noted for a bloody battle in 880, between "
   "Anarawd prince of Wales, and the Saxons’, in which the Britons were victorious and drove the invaders back; Anarawd called "
   "the battle Dial Rodri, the revenge of Rhodri, for his father had been slain by the Saxons; then: ‘Passed by the ferry of "
   "Tal y Cafn. At a small distance from it is a large artificial mount, called Bryn y Castell; probably the site of a "
   "watch-tower belonging to Conovium, and judiciously placed in a very contracted part of the vale, to observe the approach "
   "of an enemy from this side.’ Caer Hen, the old Conovium, lay low near the river, with Roman bricks, one stamped Leg. X, "
   "and the remains of a hypocaust; the Itinerary puts it 24 miles from Segontium; he climbed Pen Caer Helen above Llanbedr, "
   "a stone-walled British fort, and came back across the river ‘in the good ferry at Tal y Cafn’.",
   "Ar y ffordd o Gonwy tua Chaer Hen, aeth Pennant heibio i ymyl Cymryd, ‘lle enwog am frwydr waedlyd yn 880, rhwng Anarawd "
   "tywysog Cymru a’r Sacsoniaid’, pan orfu’r Brythoniaid a gyrru’r goresgynwyr yn ôl; galwodd Anarawd y frwydr yn Dial Rodri, "
   "am i’w dad gael ei ladd gan y Sacsoniaid; yna: ‘Pasio fferi Tal y Cafn. Gerllaw iddi mae twmpath mawr gwneud, o’r enw Bryn "
   "y Castell; safle gwylfa a berthynai i Conovium, mae’n debyg, wedi’i gosod yn ddoeth mewn rhan gul iawn o’r dyffryn, i weld "
   "gelyn yn nesáu o’r ochr hon.’ Gorweddai Caer Hen, yr hen Conovium, yn isel ger yr afon, gyda brics Rhufeinig, un wedi’i "
   "stampio Leg. X, ac olion hypocawst; mae’r Itinerary yn ei gosod 24 milltir o Segontium; dringodd Ben Caer Helen uwchben "
   "Llanbedr, caer Frythonig â muriau cerrig, a dychwelyd dros yr afon ‘yn y fferi dda yn Nhal y Cafn’.",
   _AO + "toursinwales03penn")
_s("cb23-lewis-caerhun", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Caerhên (Caer-Hên, or Caer-Rhun)", *_LEWIS,
   "A parish in the hundred of Llechwedd Isaf, 5 miles south of Conwy; held by all antiquaries to be the Conovium of the "
   "Romans; tradition derives the name from Rhun, who in 560 succeeded his father Maelgwn in the rule of North Wales and "
   "fought a long war with the Saxons; it lies on the west bank of the Conwy, up which the tide runs three miles above it, so "
   "that vessels of 100 tons can come up at spring tides; the church of St Mary stands in the grounds of Caerhun Hall; the "
   "Roman station, a square of 260 feet a side, stood on rising ground north of the church, about 167 yards from the river; "
   "finds include coins, lamps, vases and bricks, one stamped ‘Leg. X’, a villa of five rooms found in 1801, a pottery found in "
   "1824, and a cake of copper with an inscription.",
   "Plwyf yng nghwmwd Llechwedd Isaf, 5 milltir i’r de o Gonwy; mae pob hynafiaethydd yn cytuno mai hwn oedd Conovium y "
   "Rhufeiniaid; yn ôl traddodiad daw’r enw o Run, a olynodd ei dad Maelgwn yn rheolwr Gogledd Cymru yn 560 ac a ymladdodd ryfel "
   "hir â’r Sacsoniaid; saif ar lan orllewinol Conwy, y mae’r llanw’n rhedeg dair milltir uwch ei ben, fel y gall llongau 100 "
   "tunnell ddod i fyny ar y gorllanw; saif eglwys y Santes Fair yn nhir Neuadd Caerhun; safai’r orsaf Rufeinig, sgwâr o 260 "
   "troedfedd bob ochr, ar dir uchel i’r gogledd o’r eglwys, tua 167 llath o’r afon; ymhlith y darganfyddiadau mae darnau arian, "
   "lampau, llestri a brics, un wedi’i stampio ‘Leg. X’, fila o bum ystafell a gafwyd yn 1801, crochendy a gafwyd yn 1824, a "
   "thalp o gopr ag arysgrif.",
   _BHO + "pp139-150")
_s("cb23-lloyd1-caerhun", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 65–66: Caerhun and the road west", *_LLOYD,
   "Of the Roman forts in what became Anglesey, Caernarfonshire and Merioneth, at Caerhun, Caernarfon, Tomen y Mur, Caer Gai "
   "and Pennal, the first ‘protected the passage of the Conway and accordingly took its name of Conovium from that of the "
   "river’; Caerhun must come from the personal name Rhun and cannot be, as Camden and Edward Lhuyd thought, ‘Caer hen’; "
   "Caerhun stands in an amphitheatre of mountains, among the loftiest in Eryri, and the road from Deva to Segontium threaded "
   "them by the pass of Bwlch y Ddeufaen, rising to nearly 1,400 feet, its raised causeway still easily traced.",
   "O’r caerau Rhufeinig yn yr hyn a ddaeth yn Fôn, Sir Gaernarfon a Meirionnydd, yng Nghaerhun, Caernarfon, Tomen y Mur, Caer "
   "Gai a Phennal, roedd y gyntaf ‘yn gwarchod croesfan Conwy, ac felly cafodd ei henw Conovium o enw’r afon’; rhaid i Gaerhun "
   "ddod o’r enw personol Rhun, ac ni all fod, fel y tybiai Camden ac Edward Lhuyd, yn ‘Gaer hen’; saif Caerhun mewn amffitheatr "
   "o fynyddoedd, ymhlith uchaf Eryri, ac âi’r ffordd o Deva i Segontium drwyddynt dros Fwlch y Ddeufaen, gan godi i bron 1,400 "
   "troedfedd, a’i sarn uchel yn hawdd ei holrhain o hyd.",
   _L1)
_s("cb23-lloyd1-arllechwedd", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 235–236 and notes", *_LLOYD,
   "East of Arfon lay Arllechwedd, a rugged, stony land of slopes, as its name says; its two strips of fertile low ground, one "
   "along the sea and one along the Conwy, ‘which was the eastern limit of the cantref’, were the commotes of Arllechwedd Uchaf "
   "and Arllechwedd Isaf, and with them went Nant Conwy, west of the river from Dolgarrog to its source; the royal court of "
   "Arllechwedd was at Aber, a favourite home of the later rulers of Gwynedd; the Church had little foothold there until the "
   "Cistercian abbey of Aberconwy was founded in 1186. A note to p. 235 says the tenants of Is Gwyrfai shared in keeping up "
   "the manor of Dolbadarn (Record of Caernarvon).",
   "I’r dwyrain o Arfon roedd Arllechwedd, gwlad arw, garegog o lethrau, fel y dywed ei henw; ei dwy lain o dir isel ffrwythlon, "
   "un ar hyd y môr ac un ar hyd afon Conwy, ‘a oedd yn ffin ddwyreiniol y cantref’, oedd cymydau Arllechwedd Uchaf ac "
   "Arllechwedd Isaf, a chyda hwy âi Nant Conwy, i’r gorllewin o’r afon o Ddolgarrog i’w tharddiad; roedd llys brenhinol "
   "Arllechwedd yn Abergwyngregyn, hoff gartref rheolwyr diweddarach Gwynedd; prin oedd gafael yr Eglwys yno nes sefydlu abaty "
   "Sistersaidd Aberconwy yn 1186. Dywed nodyn i d. 235 fod tenantiaid Is Gwyrfai yn rhannu’r gwaith o gynnal maenor Dolbadarn "
   "(Record of Caernarvon).",
   _L1)
_s("cb23-lloyd-1211", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 635: King John in Gwynedd, 1211", *_LLOYD,
   "Baffled in his first push of 1211, King John came back in July, set out from Oswestry and made rapidly for the mouth of "
   "the Conwy, ‘driving Llywelyn before him into the wilds of Arllechwedd’; at Aber he humbled the bishop of Bangor, whose "
   "city his troops burned.",
   "Wedi’i rwystro yn ei ymgyrch gyntaf yn 1211, daeth y Brenin John yn ôl ym mis Gorffennaf, cychwyn o Groesoswallt a brysio "
   "am aber Conwy, ‘gan yrru Llywelyn o’i flaen i wylltiroedd Arllechwedd’; yn Abergwyngregyn darostyngodd esgob Bangor, y "
   "llosgodd ei filwyr ei ddinas.",
   _L2)


# =====================================================================
_s("cb23-cadw-brynbras2", "Cadw listed building 3804", "Adeilad rhestredig Cadw 3804",
   "Bryn Bras Castle, Llanrug (listed building 3804, Grade II*), full report: exterior and interior", *_CADW,
   "Listed Grade II* for its very fine interior and its part in the growth of romantic, historicist building in the 1830s, "
   "its two phases (1830–2 and 1832–5) marking the move from an ordered, symmetrical design to the more adventurous, "
   "picturesque neo-Romanesque style of Thomas Hopper; built mainly of rubblestone, stuccoed except on the Flag Tower; the "
   "stables over the road were made a ballroom by Alves in the 1920s, and the bridge of 1921–2 replaced the first one, which "
   "fell soon after it was finished in 1836; in the Flag Tower every main room is completely round, the drawing room ringed "
   "by round-headed arcading with carved capitals and carved human heads, its door framed in billet, chevron, ballflower and "
   "cable mouldings; the bedroom above, said to have been slept in by Lloyd George on his visits, has the only Hopper "
   "fireplace left in its first, unpainted state; a stair window of about 1920 holds the thirteenth-century arms of England, "
   "Ireland, Scotland and Wales; the late seventeenth-century panelling in the north tower library was brought in, said to "
   "be from Criccieth, and the 1890s stained glass there shows Faith, Hope and Love.",
   "Rhestredig Gradd II* am ei du mewn gwych iawn a’i ran yn nhwf pensaernïaeth ramantaidd, hanesyddol yr 1830au, ei ddau gyfnod "
   "(1830–2 a 1832–5) yn nodi’r symud o gynllun trefnus, cymesur i arddull neo-Romanésg fwy mentrus a darluniadwy Thomas Hopper; "
   "wedi’i godi’n bennaf o rwbel wedi’i rendro, ac eithrio Tŵr y Faner; trodd Alves y stablau dros y ffordd yn ystafell ddawns "
   "yn yr 1920au, a disodlodd pont 1921–2 yr un gyntaf, a syrthiodd yn fuan wedi’i gorffen yn 1836; yn Nhŵr y Faner mae pob prif "
   "ystafell yn gwbl gron, a’r ystafell groeso wedi’i hamgylchynu gan arcêd o fwâu crwn â phennau colofn cerfiedig a phennau "
   "dynol cerfiedig, a’i drws mewn mowldinau biled, igam-ogam, pelen-flodyn a chebl; mae gan yr ystafell wely uwchben, y dywedir "
   "i Lloyd George gysgu ynddi ar ei ymweliadau, yr unig le tân gan Hopper sydd ar ôl yn ei gyflwr cyntaf heb ei beintio; mae "
   "ffenestr grisiau o tua 1920 yn dal arfbeisiau Lloegr, Iwerddon, yr Alban a Chymru o’r drydedd ganrif ar ddeg; daethpwyd â "
   "phaneli diwedd yr ail ganrif ar bymtheg yn llyfrgell y tŵr gogleddol i mewn, o Gricieth meddir, ac mae’r gwydr lliw o’r "
   "1890au yno’n dangos Ffydd, Gobaith a Chariad.",
   _LB + "3804")

LONG["llandaff-bishops-palace"] = dict(
    en=[
        "Across the green from Llandaff Cathedral, at the top of the steep bank above the River Taff, stand the ruins of a castle that belonged not to a baron but to a bishop. Its twin-towered gatehouse still guards the way in, and its old oak doors, strapped and studded with iron, still hang in the arch. Behind it a walled garden fills the old courtyard. This was the palace of the bishops of Llandaff, and for more than a century it was the bishop’s home and the seat of his rule.[[cite:cb23-cadw-llandaff-sam,cb23-cadw-llandaff-lb]]",
        "|| Stands | At the south-east end of the Cathedral Green, above the River Taff[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "|| Built | Late 1200s, probably by Bishop William de Braose (1266–87)[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "|| Plan | A walled court with a twin-towered gatehouse and corner towers[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "|| Damaged | In the rising of Owain Glyndŵr, about 1404[[cite:cb23-cadw-llandaff-sam,t1c-brad-1402]]",
        "|| Protected | Grade I listed building and scheduled monument GM073[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "## The Church on the Taff",
        "The bishops who built this castle served one of the oldest churches in Britain. The name Llandaff is a shortened form of Llan ar Dâf, the church on the Taff. Samuel Lewis, writing in 1849, recorded that an old Welsh manuscript said the first church here was built by Tewdrig ap Teithfallt, grandfather of King Arthur, about the year 450.[[cite:cb23-lewis-llandaf-see]] The first bishop in history was Dyfrig, and the see was given lands by Meurig son of Tewdrig, king of Gwent. Teilo followed him and founded a college here, Bangor Teilo.[[cite:cb23-lewis-llandaf-see,g80-llandaff-history]]",
        "-> person-teilo.html | Saint Teilo",
        "The church kept its learning through hard times. Lewis told how Marchlwys, bishop in the days of Hywel Dda, was one of the men the king chose to help draw up his laws. Bledri, bishop from 993 to 1022, was called Bledri the Wise, and he set up a school in every church of his diocese. Danes burned the church in 987, yet it rose again.[[cite:cb23-lewis-llandaf-see]]",
        "In 1107 Urban, a Welshman, was made bishop.[[cite:g07-lloyd-urban]] He found the old church only 28 feet long and in poor repair, so from April 1120 he built a new cathedral, dedicated to Saint Peter and to the first three bishops, Dyfrig, Teilo and Euddogwy. He brought the remains of Dyfrig from Bardsey to lie in it.[[cite:cb23-lewis-llandaf-see,g80-llandaff-history]] Lewis added that Urban also built houses for himself and his canons. For a long time people believed that the palace began with him.[[cite:cb23-lewis-llandaf-see,cb23-lewis-llandaf-palace]]",
        "-> event-the-book-of-llandaf.html | The Book of Llandaff",
        "In 1188 Archbishop Baldwin and Gerald of Wales came here to preach the crusade. Gerald noted that the English stood on one side and the Cymry on the other, and that many of both nations took the cross.[[cite:g2a-itin-gwent]] Three years later Gerald himself was elected bishop of Llandaff, but he turned it down.[[cite:cb23-lewis-llandaf-see]]",
        "## A Bishop’s Castle",
        "The palace that stands today is later than Urban. Lewis knew of a writer who saw in it ‘all the features of the Edwardan period’, the time of Edward I.[[cite:cb23-lewis-llandaf-palace]] Cadw dates it to the late thirteenth century and names its builder as most likely William de Braose, bishop from 1266 to 1287. Cadw compares the work with other castles of South Wales at that time, above all Caerphilly.[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]] William de Braose also built the Lady Chapel of the cathedral, and when he died in March 1287 he was buried there.[[cite:g80-llandaff-history,cb23-lewis-llandaf-see]]",
        "Cadw says plainly that, though it is called a palace, it was built no differently from a small castle of its day. It had a strong curtain wall, a gatehouse, towers and buildings inside.[[cite:cb23-cadw-llandaff-sam]] The great Victorian student of castles, G. T. Clark, made the same point. In all the lordship of Glamorgan, apart from the castles of the lord himself, the only castle held by an officer of state was the bishop’s at Llandaff, ‘which seems to have been always a place of strength’. He thought the gatehouse and walls dated from the reign of Henry III or Edward I.[[cite:cb23-clark-llandaff]]",
        "The castle was planned with a single courtyard. Its main defence lay in the gatehouse at the front and in the walls along the top of the river bank at the back. Like other castles of its kind, it would have had buildings of timber inside the walls as well as rooms in the towers.[[cite:cb23-cadw-llandaff-lb]]",
        "## The Gatehouse",
        "The gatehouse is the best-kept part of the castle. Its two towers first held two floors above a basement. The way through runs under three vaulted bays, and the old mouldings, the slot for the portcullis and the rebate for the doors can all still be seen.[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]] Most remarkable of all, the ancient oak doors survive in place, covered with iron straps and studs.[[cite:cb23-cadw-llandaff-lb]]",
        "On the right of the passage was the guard chamber, with an arrowslit set at an angle. On the left was a vaulted room entered from the courtyard.[[cite:cb23-cadw-llandaff-sam]] The south tower has a ground-floor room with a hooded fireplace and arrow loops facing three ways. Behind it a square turret holds a wide spiral stair that led up to a room the full width of the gatehouse.[[cite:cb23-cadw-llandaff-lb]] Clark chose ‘the Bishop’s Gatehouse at Llandaff’ as one of his examples of many-sided towers, alongside Warwick and Cardiff.[[cite:cb23-clark-llandaff]]",
        "## Walls, Towers and Hall",
        "The curtain wall was built soon after the gatehouse. It is best seen on the west side, where it still stands to its full height. In the north end of the east side are the last remains of the great hall: a stretch of thick wall and two large window openings on the first floor. Beyond them the ground drops steeply to the river.[[cite:cb23-cadw-llandaff-sam]]",
        "Two corner towers belong with the curtain. The one on the east is small and round. The one on the south is larger and square, and once held rooms on several floors. In it a flagstone stair now ends in mid-air, and a spiral stair climbs inside the wall to nowhere.[[cite:cb23-cadw-llandaff-sam]] John Speed’s plan of 1610 still shows the walls complete, with the gatehouse and four other towers.[[cite:cb23-cadw-llandaff-lb]]",
        "## Owain Glyndŵr Comes to Llandaff",
        "The castle stayed the bishop’s home and the centre of his business until the war of Owain Glyndŵr. After his victory at Pilleth in 1402, the Prince of Wales turned on Glamorgan. A. G. Bradley wrote that he fell on Cardiff and destroyed the town, sparing only the street of the Franciscan friars, and then sacked and burned the bishop’s palace at Llandaff.[[cite:t1c-brad-1402]] Cadw dates the attack to 1404.[[cite:cb23-cadw-llandaff-sam]]",
        "Clark believed that Owain came down from the hills by the pass at Castell Coch when he burned the palace and laid waste Cardiff.[[cite:cb23-clark-llandaff]] Lewis wrote that the cathedral also suffered from his forces, though he added that some doubted whether Owain attacked the palace himself.[[cite:cb23-lewis-llandaf-see,cb23-lewis-llandaf-palace]] Either way, Lewis recorded the result: the palace was never repaired.[[cite:cb23-lewis-llandaf-palace]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | Glyndŵr’s Rising",
        "## The Bishops Move to Mathern",
        "After the rising the bishops left Llandaff for their palace at Mathern, near Chepstow, and they did not come back to live beside their cathedral until 1850.[[cite:cb23-cadw-llandaff-lb]] Mathern Palace was rebuilt by John de la Zouch, bishop from 1408 to 1423.[[cite:g70-cadw-mathernpalace]] At Llandaff only the gatehouse was still fit to live in. It was kept in use, and in Tudor times a new window was made on its west side.[[cite:cb23-cadw-llandaff-sam]]",
        "-> place-mathern.html | Mathern",
        "The walls seem to have been pulled down at the time of the Civil War.[[cite:cb23-cadw-llandaff-lb]] By 1849 Llandaff was a village of two short streets ending in a square, into which the great gateway of the old palace had once opened. The ruins then belonged to the heirs of Sir Samuel Romilly.[[cite:cb23-lewis-llandaf-see,cb23-lewis-llandaf-palace]]",
        "## A Garden for Everyone",
        "A photograph of about 1860 shows that little has been mended since then. When the bishop came back in 1850 he lived in the house that is now the Cathedral School, and the old castle became part of his garden until 1939.[[cite:cb23-cadw-llandaff-lb]] In 1971 it was given to the City of Cardiff, which repaired the walls, and in 1972 it opened as a public garden.[[cite:cb23-cadw-llandaff-lb]]",
        "It is now a Grade I listed building and a scheduled monument. Cadw calls it an important medieval bishop’s castle, still remarkably well preserved, and the only home of the leading clergy of Llandaff to survive from the Middle Ages.[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]] To walk through its gate today is to follow the bishops of one of the oldest sees in Britain into their own small castle.",
        "## More to Read",
        "-> place-llandaf.html | Llandaff Cathedral",
        "-> place-cardiff-castle.html | Cardiff Castle",
        "-> place-castell-coch.html | Castell Coch, above the pass to Cardiff",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Ar draws y lawnt o Eglwys Gadeiriol Llandaf, ar ben y llethr serth uwchben afon Taf, saif adfeilion castell a berthynai nid i farwn ond i esgob. Mae ei borthdy dau dŵr yn dal i warchod y fynedfa, a’i hen ddrysau derw, â strapiau a hoelion haearn arnynt, yn dal i hongian yn y bwa. Y tu ôl iddo mae gardd furiog yn llenwi’r hen gwrt. Hwn oedd plas esgobion Llandaf, ac am dros ganrif bu’n gartref i’r esgob ac yn ganolfan ei lywodraeth.[[cite:cb23-cadw-llandaff-sam,cb23-cadw-llandaff-lb]]",
        "|| Saif | Ym mhen de-ddwyreiniol Lawnt yr Eglwys Gadeiriol, uwchben afon Taf[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "|| Codwyd | Diwedd y 1200au, gan yr Esgob William de Braose (1266–87) yn ôl pob tebyg[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "|| Cynllun | Cwrt caerog gyda phorthdy dau dŵr a thyrau cornel[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "|| Difrodwyd | Yng ngwrthryfel Owain Glyndŵr, tua 1404[[cite:cb23-cadw-llandaff-sam,t1c-brad-1402]]",
        "|| Gwarchodir | Adeilad rhestredig Gradd I a heneb gofrestredig GM073[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]]",
        "## Yr Eglwys ar Daf",
        "Gwasanaethai’r esgobion a gododd y castell hwn un o eglwysi hynaf Prydain. Ffurf fer ar Llan ar Dâf, yr eglwys ar afon Taf, yw’r enw Llandaf. Cofnododd Samuel Lewis, yn ysgrifennu yn 1849, fod hen lawysgrif Gymraeg yn dweud mai Tewdrig ap Teithfallt, taid y Brenin Arthur, a gododd yr eglwys gyntaf yma tua’r flwyddyn 450.[[cite:cb23-lewis-llandaf-see]] Yr esgob cyntaf mewn hanes oedd Dyfrig, a rhoddodd Meurig fab Tewdrig, brenin Gwent, diroedd i’r esgobaeth. Dilynwyd ef gan Deilo, a sefydlodd goleg yma, Bangor Teilo.[[cite:cb23-lewis-llandaf-see,g80-llandaff-history]]",
        "-> person-teilo.html | Sant Teilo",
        "Cadwodd yr eglwys ei dysg drwy amserau caled. Adroddodd Lewis fod Marchlwys, esgob yn nyddiau Hywel Dda, yn un o’r gwŷr a ddewisodd y brenin i’w helpu i lunio’i gyfreithiau. Galwyd Bledri, esgob o 993 hyd 1022, yn Fledri Ddoeth, a sefydlodd ysgol ym mhob eglwys yn ei esgobaeth. Llosgodd Daniaid yr eglwys yn 987, ond cododd eto.[[cite:cb23-lewis-llandaf-see]]",
        "Yn 1107 gwnaed Urban, Cymro, yn esgob.[[cite:g07-lloyd-urban]] Cafodd yr hen eglwys yn ddim ond 28 troedfedd o hyd ac mewn cyflwr gwael, felly o Ebrill 1120 cododd eglwys gadeiriol newydd, wedi’i chysegru i Sant Pedr ac i’r tri esgob cyntaf, Dyfrig, Teilo ac Euddogwy. Daeth â gweddillion Dyfrig o Enlli i orwedd ynddi.[[cite:cb23-lewis-llandaf-see,g80-llandaff-history]] Ychwanegodd Lewis fod Urban hefyd wedi codi tai iddo’i hun a’i ganoniaid. Am amser hir credai pobl mai gydag ef y dechreuodd y plas.[[cite:cb23-lewis-llandaf-see,cb23-lewis-llandaf-palace]]",
        "-> event-the-book-of-llandaf.html | Llyfr Llandaf",
        "Yn 1188 daeth yr Archesgob Baldwin a Gerallt Gymro yma i bregethu’r groesgad. Nododd Gerallt fod y Saeson yn sefyll ar un ochr a’r Cymry ar y llall, a bod llawer o’r ddwy genedl wedi cymryd y groes.[[cite:g2a-itin-gwent]] Dair blynedd yn ddiweddarach etholwyd Gerallt ei hun yn esgob Llandaf, ond gwrthododd.[[cite:cb23-lewis-llandaf-see]]",
        "## Castell Esgob",
        "Mae’r plas sy’n sefyll heddiw yn ddiweddarach nag Urban. Gwyddai Lewis am awdur a welai ynddo ‘holl nodweddion oes Edward’, sef cyfnod Edward I.[[cite:cb23-lewis-llandaf-palace]] Mae Cadw yn ei ddyddio i ddiwedd y drydedd ganrif ar ddeg ac yn enwi William de Braose, esgob o 1266 hyd 1287, fel yr adeiladydd tebycaf. Mae Cadw yn cymharu’r gwaith â chestyll eraill de Cymru yr un pryd, yn enwedig Caerffili.[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]] Cododd William de Braose Gapel Mair yr eglwys gadeiriol hefyd, a phan fu farw ym Mawrth 1287 fe’i claddwyd yno.[[cite:g80-llandaff-history,cb23-lewis-llandaf-see]]",
        "Dywed Cadw yn blaen, er mai plas y’i gelwir, iddo gael ei godi yn union fel castell bach ei oes. Roedd ganddo lenfur cryf, porthdy, tyrau ac adeiladau oddi mewn.[[cite:cb23-cadw-llandaff-sam]] Gwnaeth G. T. Clark, myfyriwr mawr cestyll oes Fictoria, yr un pwynt. Yn holl arglwyddiaeth Morgannwg, ar wahân i gestyll yr arglwydd ei hun, yr unig gastell a ddelid gan swyddog y wladwriaeth oedd un yr esgob yn Llandaf, ‘a fu, mae’n ymddangos, yn lle cadarn erioed’. Credai fod y porthdy a’r muriau o deyrnasiad Harri III neu Edward I.[[cite:cb23-clark-llandaff]]",
        "Cynlluniwyd y castell ag un cwrt. Roedd ei brif amddiffynfa yn y porthdy yn y blaen ac yn y muriau ar hyd pen glan yr afon yn y cefn. Fel cestyll eraill o’i fath, byddai ganddo adeiladau pren o fewn y muriau yn ogystal ag ystafelloedd yn y tyrau.[[cite:cb23-cadw-llandaff-lb]]",
        "## Y Porthdy",
        "Y porthdy yw’r rhan orau ei chyflwr o’r castell. I ddechrau roedd dau lawr uwchben islawr yn ei ddau dŵr. Mae’r fynedfa’n rhedeg dan dair cromen, a gellir gweld o hyd yr hen fowldinau, y rhigol i’r porthcwlis a’r adwy i’r drysau.[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]] Y peth mwyaf rhyfeddol yw bod y drysau derw hynafol wedi goroesi yn eu lle, yn llawn strapiau a hoelion haearn.[[cite:cb23-cadw-llandaff-lb]]",
        "Ar y dde i’r dramwyfa roedd ystafell y gwarchodlu, â saethdwll ar osgo. Ar y chwith roedd ystafell gromennog a agorai o’r cwrt.[[cite:cb23-cadw-llandaff-sam]] Yn y tŵr deheuol mae ystafell ar y llawr daear â lle tân cwfl a saethdyllau’n wynebu i dri chyfeiriad. Y tu ôl iddo mae tyred sgwâr yn dal grisiau tro llydan a arweiniai i ystafell cyn lleted â’r porthdy.[[cite:cb23-cadw-llandaff-lb]] Dewisodd Clark ‘Borthdy’r Esgob yn Llandaf’ yn un o’i enghreifftiau o dyrau amlochrog, ochr yn ochr â Warwick a Chaerdydd.[[cite:cb23-clark-llandaff]]",
        "## Muriau, Tyrau a Neuadd",
        "Codwyd y llenfur yn fuan ar ôl y porthdy. Fe’i gwelir orau ar yr ochr orllewinol, lle mae’n dal i sefyll i’w uchder llawn. Ym mhen gogleddol yr ochr ddwyreiniol mae olion olaf y neuadd fawr: darn o fur trwchus a dau agoriad ffenestr mawr ar y llawr cyntaf. Y tu hwnt iddynt mae’r tir yn disgyn yn serth i’r afon.[[cite:cb23-cadw-llandaff-sam]]",
        "Mae dau dŵr cornel yn perthyn i’r llenfur. Mae’r un ar y dwyrain yn fach a chrwn. Mae’r un ar y de yn fwy ac yn sgwâr, ac roedd ystafelloedd ar sawl llawr ynddo gynt. Ynddo mae grisiau llechfaen bellach yn gorffen yn yr awyr, a grisiau tro’n dringo y tu mewn i’r mur i unman.[[cite:cb23-cadw-llandaff-sam]] Mae cynllun John Speed yn 1610 yn dal i ddangos y muriau’n gyfan, gyda’r porthdy a phedwar tŵr arall.[[cite:cb23-cadw-llandaff-lb]]",
        "## Owain Glyndŵr yn Dod i Landaf",
        "Arhosodd y castell yn gartref i’r esgob ac yn ganolfan ei fusnes hyd ryfel Owain Glyndŵr. Wedi ei fuddugoliaeth ym Mhilalau yn 1402, trodd Tywysog Cymru ar Forgannwg. Ysgrifennodd A. G. Bradley iddo ddisgyn ar Gaerdydd a dinistrio’r dref, gan arbed stryd y Brodyr Llwydion yn unig, ac yna ysbeilio a llosgi plas yr esgob yn Llandaf.[[cite:t1c-brad-1402]] Mae Cadw yn dyddio’r ymosodiad i 1404.[[cite:cb23-cadw-llandaff-sam]]",
        "Credai Clark i Owain ddod i lawr o’r bryniau drwy’r bwlch wrth Gastell Coch pan losgodd y plas ac anrheithio Caerdydd.[[cite:cb23-clark-llandaff]] Ysgrifennodd Lewis fod yr eglwys gadeiriol hefyd wedi dioddef gan ei luoedd, er iddo ychwanegu bod rhai’n amau a ymosododd Owain ar y plas ei hun.[[cite:cb23-lewis-llandaf-see,cb23-lewis-llandaf-palace]] Y naill ffordd neu’r llall, cofnododd Lewis y canlyniad: ni thrwsiwyd y plas erioed.[[cite:cb23-lewis-llandaf-palace]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Glyndŵr",
        "## Yr Esgobion yn Symud i Fatharn",
        "Wedi’r gwrthryfel gadawodd yr esgobion Landaf am eu plas ym Matharn, ger Cas-gwent, ac ni ddaethant yn ôl i fyw ger eu heglwys gadeiriol tan 1850.[[cite:cb23-cadw-llandaff-lb]] Ailgodwyd Plas Matharn gan John de la Zouch, esgob o 1408 hyd 1423.[[cite:g70-cadw-mathernpalace]] Yn Llandaf dim ond y porthdy oedd yn dal yn addas i fyw ynddo. Fe’i cadwyd mewn defnydd, ac yn oes y Tuduriaid gwnaed ffenestr newydd ar ei ochr orllewinol.[[cite:cb23-cadw-llandaff-sam]]",
        "-> place-mathern.html | Matharn",
        "Ymddengys i’r muriau gael eu tynnu i lawr adeg y Rhyfel Cartref.[[cite:cb23-cadw-llandaff-lb]] Erbyn 1849 pentref o ddwy stryd fer yn gorffen mewn sgwâr oedd Llandaf, a phorth mawr yr hen blas wedi agor iddo gynt. Roedd yr adfeilion bryd hynny’n eiddo i etifeddion Syr Samuel Romilly.[[cite:cb23-lewis-llandaf-see,cb23-lewis-llandaf-palace]]",
        "## Gardd i Bawb",
        "Dengys ffotograff o tua 1860 mai ychydig a drwsiwyd ers hynny. Pan ddaeth yr esgob yn ôl yn 1850 bu’n byw yn y tŷ sydd bellach yn Ysgol yr Eglwys Gadeiriol, a daeth yr hen gastell yn rhan o’i ardd hyd 1939.[[cite:cb23-cadw-llandaff-lb]] Yn 1971 fe’i rhoddwyd i Ddinas Caerdydd, a drwsiodd y muriau, ac yn 1972 agorodd yn ardd gyhoeddus.[[cite:cb23-cadw-llandaff-lb]]",
        "Mae bellach yn adeilad rhestredig Gradd I ac yn heneb gofrestredig. Mae Cadw yn ei alw’n gastell esgob canoloesol pwysig, mewn cyflwr rhyfeddol o dda o hyd, a’r unig gartref i brif glerigwyr Llandaf sydd wedi goroesi o’r Oesoedd Canol.[[cite:cb23-cadw-llandaff-lb,cb23-cadw-llandaff-sam]] Mae cerdded drwy ei borth heddiw yn golygu dilyn esgobion un o esgobaethau hynaf Prydain i’w castell bach eu hunain.",
        "## Rhagor i’w Ddarllen",
        "-> place-llandaf.html | Eglwys Gadeiriol Llandaf",
        "-> place-cardiff-castle.html | Castell Caerdydd",
        "-> place-castell-coch.html | Castell Coch, uwchben y bwlch i Gaerdydd",
        "-> castles.html | Cestyll Cymru",
    ],
)


# =====================================================================
LONG["blaenllyfni-castle"] = dict(
    en=[
        "Blaenllyfni Castle lies in a quiet hollow near the village of Bwlch, between the Usk valley and Llangorse Lake. Today a few broken walls stand on a mound among the fields, but for three hundred years this was the head of a Marcher lordship. Its lords kept watch here over one of the main roads into the heart of Brycheiniog, and its stones saw the Cymry of Brycheiniog rise again and again to win back their land.[[cite:cb23-lewis-cathedine,cb23-clark-blaen,cb23-cadw-blaen]]",
        "|| Stands | Above the Llyfni stream, near Bwlch, in the parish of Cathedine[[cite:cb23-clark-blaen,cb23-lewis-cathedine]]",
        "|| Built | By the Norman lords of Brecknock, before 1208[[cite:cb23-clark-blaen,u0712a-lloyd-1208]]",
        "|| Plan | A walled rectangle with corner towers and a gatehouse[[cite:cb23-clark-blaen]]",
        "|| Lordship | Head of Welsh Talgarth and of the borough of Blaenllyfni[[cite:cb23-lewis-cathedine]]",
        "|| Protected | Scheduled monument BR009[[cite:cb23-cadw-blaen]]",
        "## The Land of the Captive",
        "The castle stands in the parish of Cathedine. Samuel Lewis, following the Breconshire historian Theophilus Jones, explained the name as ‘the land of the wretched captive’. When Bernard de Neufmarché had won Brycheiniog, he set this land aside to keep Gwrgan, son of Bleddyn, the king he had overthrown, while Gwrgan himself was held a prisoner in Brecon Castle.[[cite:cb23-lewis-cathedine]] The story of Blaenllyfni begins, then, with the loss of a Welsh kingdom.",
        "The parish is a fair country. Lewis described woods of oak and ash, the bare ridges of Cefn Moel, and Llangorse Lake, Llyn Syfaddan, seven miles round, washing one side of it.[[cite:cb23-lewis-cathedine]] Some old writers thought that Blaenllyfni, so close to the lake, was the Brecenanmere that Æthelflæd of Mercia attacked long before the Normans came, but Lewis noted ‘many forcible objections’ to the idea.[[cite:cb23-lewis-cathedine]]",
        "-> place-llangorse-crannog.html | The crannog on Llangorse Lake",
        "## Guarding the Bwlch",
        "Why build a castle in a hollow? G. T. Clark gave the answer. Between the open country of the upper Usk and the Wye, around Talgarth and Hay, and the valley of the lower Usk, there were two especially dangerous passes. One was the Bwlch, between Buckland Hill and Cefn Moel. The other was the valley of the Rhiangoll.[[cite:cb23-clark-blaen]] Blaenllyfni, Clark wrote, was ‘specially built for the defence of the Bwlch, close to the north of which it is placed’.[[cite:cb23-clark-blaen]]",
        "The Rhiangoll was watched by Castell Dinas at its head and by Tretower lower down. With Crickhowell and Abergavenny on the Usk, these castles were meant to check the Welsh of Brycheiniog and Radnor as they came down the valleys, and to cut them off as they went home.[[cite:cb23-clark-blaen,cb17-clark-tretower]] That so many castles were needed shows how strong the Cymry of these hills remained.",
        "-> place-castell-dinas-talgarth.html | Castell Dinas, above Talgarth",
        "-> place-tretower.html | Tretower",
        "## The Castle on its Mound",
        "Clark described what was left in the 1880s. The castle was a rectangle inside four curtain walls, with towers at the corners and, it seems, a gatehouse towards the north-east. It stood on a natural mound about 20 feet above the ground round it, with a ditch, wet in places. Towards the north the slope was very steep and strong.[[cite:cb23-clark-blaen]] Clark thought the stonework belonged to the time of Henry III or a little earlier, and noted that when the artist Buck drew it in 1741 much of the curtain wall and parts of the tower still stood.[[cite:cb23-clark-blaen]]",
        "Lewis was struck by its odd position, ‘in a low situation, commanded on almost every side by more elevated ground’. He called it ‘the splendid castle of Blaenllynvi’, the head of the lordship of Welsh Talgarth and of a small borough of the same name.[[cite:cb23-lewis-cathedine]] Clark added that the castle was built by the Norman lords of Brecknock and long belonged to them, but that it often fell to the Crown when a lord was disgraced or a young heir was under age, so that it turns up again and again in the royal records.[[cite:cb23-clark-blaen]]",
        "## A Gift of King John",
        "That is just what happened in 1208. When William de Breos fell from King John’s favour, his great lordship of Brecknock was broken up. Peter fitz Herbert, one of John’s constant companions, received a third of it, with the castle of Blaenllyfni.[[cite:u0712a-lloyd-1208,cb18-lloyd-talgarth]] The historian David Stephenson notes that the lordship of Blaenllyfni was made at this time, in 1208 to 1211, out of the old lordship of Brecon.[[cite:bk-brycheiniog-holds-on-st-lords]]",
        "The Welsh princes saw their chance. Gwenwynwyn of Powys thought the moment right to revive his old plans in Mid Wales and ravaged the lands of the new lord, so that the king had to order the Marcher lords to help Peter.[[cite:u0712a-lloyd-1208]]",
        "## 1215: Won Back with the Welsh",
        "In 1215, when the barons of England rose against King John, the sons of William de Breos struck back in alliance with the Welsh. Brut y Tywysogion tells how Giles de Breos, bishop of Hereford, sent his brother to Brycheiniog, ‘and the good men of Brecheiniog received him honourably’. Then Giles took Brecon, Radnor, Hay, Blaenllyfni and the castle of Builth ‘without any opposition’.[[cite:cbb-brut-buellt]]",
        "J. E. Lloyd described these castles as won back ‘for the family which had held them for so many years’, in close work with the Welsh.[[cite:tb26-lloyd-1215]] Reginald de Breos sealed the alliance by marrying Gwladus Ddu, the daughter of Llywelyn ab Iorwerth.[[cite:g2c-lloyd-1215]] When Reginald later made his peace with the Crown, Blaenllyfni went back to Peter fitz Herbert.[[cite:cb23-lewis-cathedine]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## 1233: Razed to the Ground",
        "Blaenllyfni fell again in 1233. That year Earl Richard Marshal made a treaty with Llywelyn ab Iorwerth and the Welsh princes. With Owain ap Gruffudd, grandson of the Lord Rhys, he raised a great army, and the Brut records that they soon took the towns and castles of Cardiff, Abergavenny, Pencelli, Blaenllyfni and Bwlch y Dinas, ‘and razed them’.[[cite:cb18-brut-1233]] Lloyd adds that the war raged chiefly in the valleys of the Usk and the Wye, and that Llywelyn besieged Brecon for a month.[[cite:cb18-lloyd-1233]]",
        "## The Lords of Dinas and Blaenllyfni",
        "Peter fitz Herbert died in 1235. His son Herbert gave the monks of Brecon the right to fish in Llangorse Lake with one boat three days a week, and every day in Lent, and five marks a year for the tithes of his castle of Blaenllyfni.[[cite:cb18-jones-lords]] When Herbert died without children, the king took Blaenllyfni and Dinas and gave them to Walerand de Teys. In the war of Simon de Montfort they fell to Peter de Montfort.[[cite:cb18-jones-lords,cb23-lewis-cathedine]]",
        "Then came the greatest of the Welsh princes. At the end of 1262 Llywelyn ap Gruffudd took the castles of Maelienydd and pushed on into Brecknock, until the whole lordship was at his feet and his banner flew even in Ystrad Yw, a few miles from Abergavenny. The lord of Dinas and Blaenllyfni at that time was Reginald fitz Peter. In 1273 the king rebuked Reginald for joining the fighting against Llywelyn, and he held the lordship until he died in 1286.[[cite:cb18-lloyd-1262]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## Mortimers and Earls of March",
        "In the fourteenth century the castle passed through the hands of the great families of the March. Theophilus Jones traced them: Roger Mortimer of Chirk as keeper and then owner, the younger Despenser after 1322, and Gilbert Talbot of Goodrich in 1346. Among those who had lost these lands in 1322 was Rhys ap Hywel, a descendant of Bleddyn ap Maenarch, the king from whom Bernard de Neufmarché had taken Brycheiniog.[[cite:cb18-jones-lords,cb19-lewis-crick]]",
        "Roger Mortimer, Earl of March, who died in Burgundy in 1360, held ‘the manors and castles of Blanllyfni and Dinas’.[[cite:cb18-jones-lords]] The last Mortimer earl, Edmund, still drew money from his lordships of Dinas, Talgarth and Blaenllyfni.[[cite:cb18-jones-glyndwr]] In the war of Owain Glyndŵr, the country people burned neighbouring Dinas rather than let Owain hold it.[[cite:cb18-jones-glyndwr]]",
        "## A Fair Castle Decaying",
        "The antiquary John Leland came this way under Henry VIII. He wrote that the honour of Blaenllyfni stood in a valley in Welsh Talgarth, ‘wher is yet the Shape of a veri fair Castel now dekeiyng, and by was a Borow Town now also in Decay’. He added that although Blaenllyfni lay in Welsh Talgarth, its tenants kept English tenure.[[cite:cb23-lewis-cathedine]]",
        "In the reign of James I the Crown sold Dinas and Blaenllyfni, and Blaenllyfni went to Sir David Williams of Gwernyfed.[[cite:cb18-jones-glyndwr,cb23-lewis-cathedine]] By 1849 only fragments of an old wall were left, and of the little borough of Blaenllyfni, Lewis wrote, there was ‘not even a single vestige’.[[cite:cb23-lewis-cathedine]]",
        "## Blaenllyfni Today",
        "The castle is now a scheduled monument, protected by law as Castell Blaenllynfi.[[cite:cb23-cadw-blaen]] Part of its north wall still rises from the mound, above a ditch that once held water.[[cite:cb23-clark-blaen]] From here a traveller can look towards the gap of the Bwlch and understand at once why the lords of Brecknock wanted a castle on this spot, and why the Cymry of Brycheiniog came back for it so often.",
        "## More to Read",
        "-> place-brecon-castle.html | Brecon Castle",
        "-> place-crickhowell-castle.html | Crickhowell Castle",
        "-> place-talgarth.html | Talgarth",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Gorwedd Castell Blaenllyfni mewn pant tawel ger pentref Bwlch, rhwng dyffryn Wysg a Llyn Syfaddan. Heddiw mae ychydig furiau drylliedig yn sefyll ar dwmpath ymhlith y caeau, ond am dri chan mlynedd hwn oedd pen arglwyddiaeth yn y Mers. Cadwai ei arglwyddi wyliadwriaeth yma dros un o’r prif ffyrdd i galon Brycheiniog, a gwelodd ei gerrig Gymry Brycheiniog yn codi dro ar ôl tro i ennill eu tir yn ôl.[[cite:cb23-lewis-cathedine,cb23-clark-blaen,cb23-cadw-blaen]]",
        "|| Saif | Uwchben nant Llyfni, ger Bwlch, ym mhlwyf Cathedin[[cite:cb23-clark-blaen,cb23-lewis-cathedine]]",
        "|| Codwyd | Gan arglwyddi Normanaidd Brycheiniog, cyn 1208[[cite:cb23-clark-blaen,u0712a-lloyd-1208]]",
        "|| Cynllun | Petryal caerog â thyrau cornel a phorthdy[[cite:cb23-clark-blaen]]",
        "|| Arglwyddiaeth | Pen Talgarth Gymreig a bwrdeistref Blaenllyfni[[cite:cb23-lewis-cathedine]]",
        "|| Gwarchodir | Heneb gofrestredig BR009[[cite:cb23-cadw-blaen]]",
        "## Tir y Caeth",
        "Saif y castell ym mhlwyf Cathedin. Esboniodd Samuel Lewis, gan ddilyn hanesydd Brycheiniog Theophilus Jones, mai ‘tir y caeth adyn’ yw ystyr yr enw. Wedi i Bernard de Neufmarché ennill Brycheiniog, neilltuodd y tir hwn i gynnal Gwrgan fab Bleddyn, y brenin yr oedd wedi’i ddymchwel, tra cedwid Gwrgan ei hun yn garcharor yng nghastell Aberhonddu.[[cite:cb23-lewis-cathedine]] Mae hanes Blaenllyfni, felly, yn dechrau â cholli teyrnas Gymreig.",
        "Mae’r plwyf yn wlad deg. Disgrifiodd Lewis goed derw ac onn, cribau moel Cefn Moel, a Llyn Syfaddan, saith milltir o’i amgylch, yn golchi un ochr iddo.[[cite:cb23-lewis-cathedine]] Tybiai rhai hen awduron mai Blaenllyfni, mor agos at y llyn, oedd y Brecenanmere yr ymosododd Æthelflæd o Fersia arno ymhell cyn i’r Normaniaid ddod, ond nododd Lewis ‘lawer o wrthwynebiadau grymus’ i’r syniad.[[cite:cb23-lewis-cathedine]]",
        "-> place-llangorse-crannog.html | Y crannog ar Lyn Syfaddan",
        "## Gwarchod y Bwlch",
        "Pam codi castell mewn pant? Rhoddodd G. T. Clark yr ateb. Rhwng gwlad agored Wysg uchaf a Gwy, o gwmpas Talgarth a’r Gelli, a dyffryn Wysg isaf, roedd dau fwlch arbennig o beryglus. Un oedd y Bwlch, rhwng Mynydd Bwcland a Chefn Moel. Y llall oedd dyffryn Rhiangoll.[[cite:cb23-clark-blaen]] Codwyd Blaenllyfni, meddai Clark, ‘yn unswydd i amddiffyn y Bwlch, ac mae’n sefyll yn agos i’r gogledd ohono’.[[cite:cb23-clark-blaen]]",
        "Gwylid y Rhiangoll gan Gastell Dinas wrth ei blaen a chan Dretŵr yn is i lawr. Gyda Chrucywel a’r Fenni ar afon Wysg, bwriad y cestyll hyn oedd atal Cymry Brycheiniog a Maesyfed wrth iddynt ddod i lawr y dyffrynnoedd, a’u torri i ffwrdd wrth iddynt fynd adref.[[cite:cb23-clark-blaen,cb17-clark-tretower]] Mae’r ffaith fod angen cynifer o gestyll yn dangos mor gryf yr arhosodd Cymry’r bryniau hyn.",
        "-> place-castell-dinas-talgarth.html | Castell Dinas, uwchben Talgarth",
        "-> place-tretower.html | Tretŵr",
        "## Y Castell ar ei Dwmpath",
        "Disgrifiodd Clark yr hyn oedd ar ôl yn yr 1880au. Petryal o fewn pedwar llenfur oedd y castell, â thyrau ar y corneli ac, mae’n debyg, borthdy tua’r gogledd-ddwyrain. Safai ar dwmpath naturiol tua 20 troedfedd uwchlaw’r tir o’i gwmpas, â ffos, yn wlyb mewn mannau. Tua’r gogledd roedd y llethr yn serth a chryf iawn.[[cite:cb23-clark-blaen]] Credai Clark fod y gwaith maen o oes Harri III neu ychydig yn gynharach, a nododd fod llawer o’r llenfur a rhannau o’r tŵr yn dal i sefyll pan luniodd yr arlunydd Buck ef yn 1741.[[cite:cb23-clark-blaen]]",
        "Trawyd Lewis gan ei safle rhyfedd, ‘mewn safle isel, a thir uwch yn ei reoli ar bron bob ochr’. Galwodd ef yn ‘gastell ysblennydd Blaenllynfi’, pen arglwyddiaeth Talgarth Gymreig a bwrdeistref fach o’r un enw.[[cite:cb23-lewis-cathedine]] Ychwanegodd Clark mai arglwyddi Normanaidd Brycheiniog a gododd y castell ac a fu’n berchen arno am amser maith, ond iddo syrthio’n aml i’r Goron pan gâi arglwydd ei ddifreinio neu pan oedd etifedd yn rhy ifanc, fel ei fod yn ymddangos dro ar ôl tro yng nghofnodion y brenin.[[cite:cb23-clark-blaen]]",
        "## Rhodd gan y Brenin John",
        "Dyna’n union a ddigwyddodd yn 1208. Pan gollodd William de Breos ffafr y Brenin John, torrwyd ei arglwyddiaeth fawr ym Mrycheiniog yn ddarnau. Cafodd Peter fitz Herbert, un o gymdeithion cyson John, draean ohoni, gyda chastell Blaenllyfni.[[cite:u0712a-lloyd-1208,cb18-lloyd-talgarth]] Noda’r hanesydd David Stephenson mai yr adeg hon, yn 1208 i 1211, y crëwyd arglwyddiaeth Blaenllyfni o hen arglwyddiaeth Aberhonddu.[[cite:bk-brycheiniog-holds-on-st-lords]]",
        "Gwelodd tywysogion Cymru eu cyfle. Barnodd Gwenwynwyn o Bowys fod yr amser yn iawn i adfywio’i hen gynlluniau yn y Canolbarth ac anrheithiodd diroedd yr arglwydd newydd, nes bod rhaid i’r brenin orchymyn arglwyddi’r Mers i helpu Peter.[[cite:u0712a-lloyd-1208]]",
        "## 1215: Ei Ennill yn Ôl gyda’r Cymry",
        "Yn 1215, pan gododd barwniaid Lloegr yn erbyn y Brenin John, tarodd meibion William de Breos yn ôl mewn cynghrair â’r Cymry. Mae Brut y Tywysogion yn adrodd i Giles de Breos, esgob Henffordd, anfon ei frawd i Frycheiniog, ‘a derbyniodd gwyrda Brycheiniog ef yn anrhydeddus’. Yna cymerodd Giles Aberhonddu, Maesyfed, y Gelli, Blaenllyfni a chastell Buellt ‘heb ddim gwrthwynebiad’.[[cite:cbb-brut-buellt]]",
        "Disgrifiodd J. E. Lloyd y cestyll hyn fel rhai a enillwyd yn ôl ‘i’r teulu a’u daliasai cyhyd’, gan gydweithio’n glòs â’r Cymry.[[cite:tb26-lloyd-1215]] Seliodd Reginald de Breos y cynghrair drwy briodi Gwladus Ddu, merch Llywelyn ab Iorwerth.[[cite:g2c-lloyd-1215]] Pan wnaeth Reginald ei heddwch â’r Goron yn ddiweddarach, aeth Blaenllyfni yn ôl i Peter fitz Herbert.[[cite:cb23-lewis-cathedine]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## 1233: Ei Fwrw i’r Llawr",
        "Syrthiodd Blaenllyfni eto yn 1233. Y flwyddyn honno gwnaeth yr Iarll Rhisiart Marsial gytundeb â Llywelyn ab Iorwerth a thywysogion Cymru. Gydag Owain ap Gruffudd, ŵyr yr Arglwydd Rhys, cododd fyddin fawr, ac mae’r Brut yn cofnodi iddynt gipio’n fuan drefi a chestyll Caerdydd, y Fenni, Pencelli, Blaenllyfni a Bwlch y Dinas, ‘a’u bwrw i’r llawr’.[[cite:cb18-brut-1233]] Ychwanega Lloyd mai yn nyffrynnoedd Wysg a Gwy yr ymladdwyd yn bennaf, a bod Llywelyn wedi gwarchae ar Aberhonddu am fis.[[cite:cb18-lloyd-1233]]",
        "## Arglwyddi Dinas a Blaenllyfni",
        "Bu farw Peter fitz Herbert yn 1235. Rhoddodd ei fab Herbert i fynaich Aberhonddu hawl i bysgota yn Llyn Syfaddan ag un cwch dridiau’r wythnos, a phob dydd o’r Grawys, a phum marc y flwyddyn am ddegwm ei gastell ym Mlaenllyfni.[[cite:cb18-jones-lords]] Pan fu farw Herbert yn ddi-blant, cymerodd y brenin Flaenllyfni a Dinas a’u rhoi i Walerand de Teys. Yn rhyfel Simon de Montfort aethant i Peter de Montfort.[[cite:cb18-jones-lords,cb23-lewis-cathedine]]",
        "Yna daeth y mwyaf o dywysogion Cymru. Ar ddiwedd 1262 cipiodd Llywelyn ap Gruffudd gestyll Maelienydd a gwthio ymlaen i Frycheiniog, nes bod yr holl arglwyddiaeth wrth ei draed a’i faner yn chwifio hyd yn oed yn Ystrad Yw, ychydig filltiroedd o’r Fenni. Arglwydd Dinas a Blaenllyfni bryd hynny oedd Reginald fitz Peter. Yn 1273 ceryddodd y brenin Reginald am ymuno yn yr ymladd yn erbyn Llywelyn, a daliodd yr arglwyddiaeth hyd ei farw yn 1286.[[cite:cb18-lloyd-1262]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Mortimeriaid ac Ieirll y Mers",
        "Yn y bedwaredd ganrif ar ddeg aeth y castell drwy ddwylo teuluoedd mawr y Mers. Olrheiniodd Theophilus Jones hwy: Roger Mortimer o’r Waun yn geidwad ac yna’n berchennog, Despenser yr ieuengaf wedi 1322, a Gilbert Talbot o Goodrich yn 1346. Ymhlith y rhai a gollodd y tiroedd hyn yn 1322 roedd Rhys ap Hywel, un o ddisgynyddion Bleddyn ap Maenarch, y brenin y cipiodd Bernard de Neufmarché Frycheiniog oddi arno.[[cite:cb18-jones-lords,cb19-lewis-crick]]",
        "Daliai Roger Mortimer, Iarll y Mers, a fu farw ym Mwrgwyn yn 1360, ‘faenorau a chestyll Blanllyfni a Dinas’.[[cite:cb18-jones-lords]] Cymerai Edmund, yr iarll olaf o dylwyth Mortimer, arian o’i arglwyddiaethau Dinas, Talgarth a Blaenllyfni o hyd.[[cite:cb18-jones-glyndwr]] Yn rhyfel Owain Glyndŵr, llosgodd pobl y wlad Ddinas gerllaw yn hytrach na gadael i Owain ei ddal.[[cite:cb18-jones-glyndwr]]",
        "## Castell Teg yn Dadfeilio",
        "Daeth yr hynafiaethydd John Leland y ffordd hon dan Harri VIII. Ysgrifennodd fod anrhydedd Blaenllyfni yn sefyll mewn dyffryn yn Nhalgarth Gymreig, ‘wher is yet the Shape of a veri fair Castel now dekeiyng, and by was a Borow Town now also in Decay’. Ychwanegodd, er bod Blaenllyfni yn Nhalgarth Gymreig, fod ei denantiaid yn dal tir dan ddeiliadaeth Seisnig.[[cite:cb23-lewis-cathedine]]",
        "Yn nheyrnasiad Iago I gwerthodd y Goron Ddinas a Blaenllyfni, ac aeth Blaenllyfni i Syr David Williams o Wernyfed.[[cite:cb18-jones-glyndwr,cb23-lewis-cathedine]] Erbyn 1849 dim ond darnau o hen fur oedd ar ôl, ac o fwrdeistref fach Blaenllyfni, meddai Lewis, nid oedd ‘dim un olion’.[[cite:cb23-lewis-cathedine]]",
        "## Blaenllyfni Heddiw",
        "Mae’r castell bellach yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith dan yr enw Castell Blaenllynfi.[[cite:cb23-cadw-blaen]] Mae rhan o’i fur gogleddol yn dal i godi o’r twmpath, uwchben ffos a ddaliai ddŵr gynt.[[cite:cb23-clark-blaen]] O’r fan hon gall teithiwr edrych tua bwlch y Bwlch a deall ar unwaith pam yr oedd arglwyddi Brycheiniog eisiau castell yn y fan hon, a pham y daeth Cymry Brycheiniog yn ôl amdano mor aml.",
        "## Rhagor i’w Ddarllen",
        "-> place-brecon-castle.html | Castell Aberhonddu",
        "-> place-crickhowell-castle.html | Castell Crucywel",
        "-> place-talgarth.html | Talgarth",
        "-> castles.html | Cestyll Cymru",
    ],
)


# =====================================================================
LONG["bleddfa-castle"] = dict(
    en=[
        "Bleddfa is a small village in the hills of Radnorshire, on the road from Knighton and Presteigne to Penybont and Rhayader. Beside it rises a great oval mound ringed by a ditch, all that is left of Bleddfa Castle. It is a quiet place now, but in the twelfth and thirteenth centuries it stood on the front line between the princes of Maelienydd and the Mortimers of Wigmore, and in 1262 it was one of the castles that fell to Llywelyn ap Gruffudd.[[cite:cb23-lewis-blethva,cb23-cadw-bleddfa,b3g-lloyd-1262]]",
        "|| Stands | In the parish of Bleddfa, near the head of the River Lugg[[cite:cb23-lewis-blethva,cb23-cadw-bleddfa]]",
        "|| Type | A motte with a ditch and outer bank; a bailey probably to the north[[cite:cb23-cadw-bleddfa]]",
        "|| First named | 1195[[cite:cb23-cadw-bleddfa]]",
        "|| Taken | 1262, by Llywelyn ap Gruffudd[[cite:cb23-cadw-bleddfa,b3g-lloyd-1262]]",
        "|| Protected | Scheduled monument RD061[[cite:cb23-cadw-bleddfa]]",
        "## The Forest of the Wolf",
        "The historian of Radnorshire, Jonathan Williams, spelled the name Blaiddfa, which holds the Cymraeg word blaidd, a wolf. He wrote that the parish had a forest that was ‘in ancient times exposed to the cruel incursions of wolves’, and that by his day the wolves were long gone and it had become a safe and valuable sheep-walk, held from the Crown.[[cite:cb23-jw-blaiddfa]] It was one of the three forests of the old county, with Knucklas and Radnor.[[cite:cb23-jw-blaiddfa]]",
        "Samuel Lewis described the parish in 1849. It lay partly in a valley within the bounds of the forest, near the River Lugg, and it took in about 4,400 acres, half of them good farmland and half sheep-walks. Its neighbours were Llangunllo, Cascob, Pilleth and Llanfihangel Rhydithon, and the petty sessions for the hundred were sometimes held in the village.[[cite:cb23-lewis-blethva]] It belonged to the Knighton poor-law union, together with Beguildy, Llangunllo, Llanbister and the other hill parishes round about.[[cite:f10c-lewis-knighton]]",
        "## On the Welsh Side of the Dyke",
        "Bleddfa lies a few miles west of Offa’s Dyke. J. E. Lloyd showed that the dyke was a true national border: east of it the village names are English, and west of it they are Welsh, ‘from Rhuddlan and Diserth in the north to Bleddfa and Llangynllo in the south’.[[cite:g29-lloyd-offa]] Bleddfa, in other words, was one of the first Welsh places a traveller met on crossing the dyke from England.",
        "In the Middle Ages this country was part of Maelienydd, the land between the Wye and the Severn. Jonathan Williams placed the parish in the old commote of Swydd yr Allt, in the later hundred of Cefnllys, alongside Pilleth, Llangunllo and Llandrindod.[[cite:cb23-jw-blaiddfa]] That hundred took its name from the castle of Cefnllys, which would play its own part in Bleddfa’s story.[[cite:cb23-jw-blaiddfa]]",
        "## The Princes of Maelienydd",
        "Maelienydd had its own line of Welsh princes. Lloyd traced them from Elystan Glodrydd, ‘the founder of the fifth of the Royal Tribes of Wales’; from his descendant Madog ab Idnerth, who died in 1140, ‘sprang the later princes of Maelienydd and of Elfael’.[[cite:g1a-lloyd2-maelienydd]] The greatest of them was Cadwallon ap Madog, whom Lloyd calls ‘prince of Ceri and Maelienydd’. In 1176 he refounded the abbey of Cwm Hir, and when Gerald of Wales came to Llanbister, the chief church of Maelienydd, Cadwallon came at once to help him.[[cite:g1a-lloyd2-maelienydd]]",
        "-> place-cwmhir.html | Abbey Cwmhir",
        "The Mortimers of Wigmore wanted this land for themselves. In 1179 Cadwallon, coming home from the king’s court under a royal safe-conduct, was killed by followers of Roger Mortimer. Even the king was angry: some of the killers were put to death, others outlawed, and Roger himself was thrown into prison. Cadwallon’s son Maelgwn took his place.[[cite:g1a-lloyd2-maelienydd]]",
        "## A Castle Named in 1195",
        "The year 1195 was a hard one for the sons of Cadwallon. That year, Lloyd wrote, Roger Mortimer attacked Maelienydd and rebuilt the castle of Cymaron, taking much of their inheritance from Maelgwn and Hywel ap Cadwallon. Maelgwn died only two years later, in 1197.[[cite:g1a-lloyd2-maelienydd]] It is in the same year, 1195, that Cadw finds the first mention of Bleddfa Castle, and Cadw suggests that its stone tower may have been built then.[[cite:cb23-cadw-bleddfa]]",
        "The castle is a large earthwork. Its mound is oval, about 46 metres long and 36 metres wide, and up to 9 metres high. A ditch runs round it, with a bank on its outer side. Traces of stonework have been seen on the top, where the tower stood. The bailey, the yard that held the castle’s other buildings, probably lay to the north, where a field now lies.[[cite:cb23-cadw-bleddfa]] Cadw notes that the earthwork has been damaged in places, but is still well preserved and must hold much buried evidence.[[cite:cb23-cadw-bleddfa]]",
        "## The Mortimers Grow Strong",
        "Through the thirteenth century the power of the Mortimers grew. In 1246 Roger, son of Ralph Mortimer, came into the family’s border manors, which, with Maelienydd, Gwerthrynion and Radnor, were raising the family towards the title of Earl of March.[[cite:g1a-lloyd2-maelienydd]] Yet the Welsh pushed back. In 1256 Llywelyn ap Gruffudd took Gwerthrynion from Roger Mortimer and kept it for himself, and in April 1260 his allies from Kerry and Cedewain set fire to Knighton, only six miles from Bleddfa.[[cite:g1a-lloyd2-maelienydd,cb23-lewis-blethva]]",
        "## Llywelyn Takes Bleddfa",
        "For most of the thirteenth century the Mortimers held on. Then, in 1262, the men of Maelienydd struck. On 29 November they took Roger Mortimer’s new castle at Cefnllys by a stratagem and began to pull it down. When Mortimer and Humphrey de Bohun came with an army to repair it, Llywelyn ap Gruffudd arrived with a larger force, surrounded them in the broken fortress and then let them go back across the border.[[cite:b3g-lloyd-1262]]",
        "Llywelyn wanted Maelienydd itself, and he took it quickly. Before Christmas 1262 he had taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne, and added a wide region to his rule. His men raided the lowlands of Herefordshire as far as Weobley and Eardisley, and he went on to win the whole lordship of Brecknock. The bishop of Hereford fled from his city to Gloucester, and in February 1263 the king, just home from France and in poor health, had to call troops to Ludlow and Hereford.[[cite:b3g-lloyd-1262,t3pc-lloyd2-1263]] Cadw records Bleddfa among the castles that Llywelyn captured that year.[[cite:cb23-cadw-bleddfa]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> battle-cefnllys-taken.html | Cefnllys taken, 1262",
        "-> place-cefnllys-castle.html | Cefnllys Castle",
        "## The End of the Castle",
        "Bleddfa was not rebuilt as a great castle after Llywelyn’s war. Cadw notes that it is said to have been derelict by 1304.[[cite:cb23-cadw-bleddfa]] The Mortimers turned to other uses for their lands here. Jonathan Williams recorded that part of the Monaughty estate in the parish, called Clog, had been among the gifts of Roger Mortimer to the monks of Abbey Cwmhir, and that the old manor house of Monaughty still stood near the road.[[cite:cb23-jw-blaiddfa]]",
        "## Pilleth, Next Door",
        "Bleddfa’s neighbour across the hills is Pilleth.[[cite:cb23-lewis-blethva]] There, in 1402, in the narrow valley of the Lugg, the men of Owain Glyndŵr under Rhys Gethin overthrew the army of Edmund Mortimer and took Mortimer prisoner.[[cite:f21c-brad-gethin]] Some 140 years after Llywelyn took Bleddfa, the Cymry of this border once more beat the Mortimers on their own ground.",
        "-> battle-bryn-glas-pilleth.html | The battle of Bryn Glas, Pilleth, 1402",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## Bleddfa Today",
        "The mound is now a scheduled monument, protected by law as an important relic of the medieval landscape.[[cite:cb23-cadw-bleddfa]] The village church, which Lewis and Williams both knew as the church of Saint Mary, stands nearby.[[cite:cb23-lewis-blethva,cb23-jw-blaiddfa]] To stand by the ditch of the old motte is to stand where the princes of Maelienydd and the Mortimers faced each other for a hundred years, and where Llywelyn ap Gruffudd made the border Welsh again.",
        "## More to Read",
        "-> place-pilleth.html | Pilleth",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Pentref bach ym mryniau Maesyfed yw Bleddfa, ar y ffordd o Drefyclo a Llanandras i Ben-y-bont a Rhaeadr. Wrth ei ymyl cyfyd twmpath hirgrwn mawr â ffos o’i amgylch, y cyfan sy’n aros o Gastell Bleddfa. Lle tawel ydyw bellach, ond yn y ddeuddegfed a’r drydedd ganrif ar ddeg safai ar y rheng flaen rhwng tywysogion Maelienydd a Mortimeriaid Wigmore, ac yn 1262 roedd yn un o’r cestyll a syrthiodd i Lywelyn ap Gruffudd.[[cite:cb23-lewis-blethva,cb23-cadw-bleddfa,b3g-lloyd-1262]]",
        "|| Saif | Ym mhlwyf Bleddfa, ger blaenau afon Llugwy[[cite:cb23-lewis-blethva,cb23-cadw-bleddfa]]",
        "|| Math | Mwnt â ffos a chlawdd allanol; beili i’r gogledd, mae’n debyg[[cite:cb23-cadw-bleddfa]]",
        "|| Enwir gyntaf | 1195[[cite:cb23-cadw-bleddfa]]",
        "|| Cipiwyd | 1262, gan Lywelyn ap Gruffudd[[cite:cb23-cadw-bleddfa,b3g-lloyd-1262]]",
        "|| Gwarchodir | Heneb gofrestredig RD061[[cite:cb23-cadw-bleddfa]]",
        "## Fforest y Blaidd",
        "Sillafai hanesydd Sir Faesyfed, Jonathan Williams, yr enw yn Blaiddfa, sy’n cynnwys y gair Cymraeg blaidd. Ysgrifennodd fod gan y plwyf fforest a fu ‘gynt yn agored i gyrchoedd creulon bleiddiaid’, ac erbyn ei ddydd ef fod y bleiddiaid wedi hen fynd a’i bod wedi troi’n rhostir defaid diogel a gwerthfawr, a ddelid gan y Goron.[[cite:cb23-jw-blaiddfa]] Roedd yn un o dair fforest yr hen sir, gyda Chnwclas a Maesyfed.[[cite:cb23-jw-blaiddfa]]",
        "Disgrifiodd Samuel Lewis y plwyf yn 1849. Gorweddai’n rhannol mewn dyffryn o fewn ffiniau’r fforest, ger afon Llugwy, ac roedd tua 4,400 erw ynddo, hanner yn dir ffermio da a hanner yn rhosydd defaid. Ei gymdogion oedd Llangynllo, Casgob, Pilalau a Llanfihangel Rhydieithon, a chynhelid sesiynau bach y cantref yn y pentref weithiau.[[cite:cb23-lewis-blethva]] Roedd yn rhan o undeb deddf y tlodion Trefyclo, ynghyd â Bugeildy, Llangynllo, Llanbister a’r plwyfi mynyddig eraill o gwmpas.[[cite:f10c-lewis-knighton]]",
        "## Ar Ochr Gymreig y Clawdd",
        "Gorwedd Bleddfa ychydig filltiroedd i’r gorllewin o Glawdd Offa. Dangosodd J. E. Lloyd fod y clawdd yn wir ffin genedlaethol: i’r dwyrain ohono mae enwau’r pentrefi’n Saesneg, ac i’r gorllewin yn Gymraeg, ‘o Ruddlan a Diserth yn y gogledd i Fleddfa a Llangynllo yn y de’.[[cite:g29-lloyd-offa]] Roedd Bleddfa, mewn geiriau eraill, yn un o’r lleoedd Cymreig cyntaf a welai teithiwr wrth groesi’r clawdd o Loegr.",
        "Yn yr Oesoedd Canol roedd y wlad hon yn rhan o Faelienydd, y tir rhwng Gwy a Hafren. Gosododd Jonathan Williams y plwyf yn hen gwmwd Swydd yr Allt, yng nghantref diweddarach Cefnllys, ochr yn ochr â Philalau, Llangynllo a Llandrindod.[[cite:cb23-jw-blaiddfa]] Cafodd y cantref hwnnw ei enw o gastell Cefnllys, a fyddai â’i ran ei hun yn hanes Bleddfa.[[cite:cb23-jw-blaiddfa]]",
        "## Tywysogion Maelienydd",
        "Roedd gan Faelienydd ei llinach ei hun o dywysogion Cymreig. Olrheiniodd Lloyd hwy o Elystan Glodrydd, ‘sefydlydd y bumed o Lwythau Brenhinol Cymru’; o’i ddisgynnydd Madog ab Idnerth, a fu farw yn 1140, ‘y tarddodd tywysogion diweddarach Maelienydd ac Elfael’.[[cite:g1a-lloyd2-maelienydd]] Y mwyaf ohonynt oedd Cadwallon ap Madog, a eilw Lloyd yn ‘dywysog Ceri a Maelienydd’. Yn 1176 ailsefydlodd abaty Cwm-hir, a phan ddaeth Gerallt Gymro i Lanbister, prif eglwys Maelienydd, daeth Cadwallon ar unwaith i’w helpu.[[cite:g1a-lloyd2-maelienydd]]",
        "-> place-cwmhir.html | Abaty Cwm-hir",
        "Roedd Mortimeriaid Wigmore eisiau’r tir hwn iddynt eu hunain. Yn 1179 lladdwyd Cadwallon, wrth ddod adref o lys y brenin dan nawdd brenhinol, gan ddilynwyr Roger Mortimer. Roedd hyd yn oed y brenin yn ddig: rhoddwyd rhai o’r lladdwyr i farwolaeth, gwnaed eraill yn herwyr, a thaflwyd Roger ei hun i garchar. Cymerodd Maelgwn, mab Cadwallon, ei le.[[cite:g1a-lloyd2-maelienydd]]",
        "## Castell a Enwir yn 1195",
        "Roedd 1195 yn flwyddyn galed i feibion Cadwallon. Y flwyddyn honno, ysgrifennodd Lloyd, ymosododd Roger Mortimer ar Faelienydd ac ailgodi castell Cymaron, gan ddwyn llawer o’u hetifeddiaeth oddi ar Faelgwn a Hywel ap Cadwallon. Bu farw Maelgwn ddwy flynedd yn unig wedyn, yn 1197.[[cite:g1a-lloyd2-maelienydd]] Yn yr un flwyddyn, 1195, y mae Cadw yn cael y sôn cyntaf am Gastell Bleddfa, ac awgryma Cadw mai bryd hynny efallai y codwyd ei dŵr carreg.[[cite:cb23-cadw-bleddfa]]",
        "Gwrthglawdd mawr yw’r castell. Mae ei dwmpath yn hirgrwn, tua 46 metr o hyd a 36 metr o led, a hyd at 9 metr o uchder. Mae ffos yn rhedeg o’i amgylch, â chlawdd ar ei hochr allanol. Gwelwyd olion gwaith maen ar y copa, lle safai’r tŵr. Mae’n debyg fod y beili, yr iard a ddaliai adeiladau eraill y castell, i’r gogledd, lle mae cae bellach.[[cite:cb23-cadw-bleddfa]] Noda Cadw fod y gwrthglawdd wedi’i niweidio mewn mannau, ond ei fod mewn cyflwr da o hyd ac yn sicr o ddal llawer o dystiolaeth gladdedig.[[cite:cb23-cadw-bleddfa]]",
        "## Twf y Mortimeriaid",
        "Drwy’r drydedd ganrif ar ddeg tyfodd grym y Mortimeriaid. Yn 1246 daeth Roger, mab Ralph Mortimer, i faenorau’r teulu ar y gororau, a oedd, gyda Maelienydd, Gwerthrynion a Maesyfed, yn codi’r teulu tuag at deitl Iarll y Mers.[[cite:g1a-lloyd2-maelienydd]] Eto i gyd gwthiodd y Cymry’n ôl. Yn 1256 cipiodd Llywelyn ap Gruffudd Wrtheyrnion oddi ar Roger Mortimer a’i gadw iddo’i hun, ac ym mis Ebrill 1260 rhoddodd ei gynghreiriaid o Geri a Chedewain Drefyclo ar dân, ddim ond chwe milltir o Fleddfa.[[cite:g1a-lloyd2-maelienydd,cb23-lewis-blethva]]",
        "## Llywelyn yn Cipio Bleddfa",
        "Am y rhan fwyaf o’r drydedd ganrif ar ddeg daliodd y Mortimeriaid eu gafael. Yna, yn 1262, trawodd gwŷr Maelienydd. Ar 29 Tachwedd cipiasant gastell newydd Roger Mortimer yng Nghefnllys drwy ystryw a dechrau ei dynnu i lawr. Pan ddaeth Mortimer a Humphrey de Bohun â byddin i’w atgyweirio, cyrhaeddodd Llywelyn ap Gruffudd â llu mwy, eu hamgylchynu yn y gaer ddrylliedig ac yna gadael iddynt fynd yn ôl dros y ffin.[[cite:b3g-lloyd-1262]]",
        "Roedd Llywelyn eisiau Maelienydd ei hun, a chipiodd hi’n gyflym. Cyn Nadolig 1262 roedd wedi cipio cestyll Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras, ac ychwanegu ardal eang at ei deyrnas. Anrheithiodd ei wŷr iseldiroedd Swydd Henffordd hyd Weobley ac Eardisley, ac aeth ymlaen i ennill holl arglwyddiaeth Brycheiniog. Ffodd esgob Henffordd o’i ddinas i Gaerloyw, ac ym mis Chwefror 1263 bu rhaid i’r brenin, newydd ddod adref o Ffrainc ac mewn iechyd gwael, alw milwyr i Lwydlo a Henffordd.[[cite:b3g-lloyd-1262,t3pc-lloyd2-1263]] Mae Cadw yn cofnodi Bleddfa ymhlith y cestyll a gipiodd Llywelyn y flwyddyn honno.[[cite:cb23-cadw-bleddfa]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> battle-cefnllys-taken.html | Cipio Cefnllys, 1262",
        "-> place-cefnllys-castle.html | Castell Cefnllys",
        "## Diwedd y Castell",
        "Nid ailgodwyd Bleddfa yn gastell mawr wedi rhyfel Llywelyn. Noda Cadw y dywedir ei fod yn adfail erbyn 1304.[[cite:cb23-cadw-bleddfa]] Trodd y Mortimeriaid eu tiroedd yma at ddefnydd arall. Cofnododd Jonathan Williams fod rhan o stad Mynachdy yn y plwyf, o’r enw Clog, wedi bod ymhlith rhoddion Roger Mortimer i fynaich Abaty Cwm-hir, a bod hen faenordy Mynachdy yn dal i sefyll ger y ffordd.[[cite:cb23-jw-blaiddfa]]",
        "## Pilalau, Drws Nesaf",
        "Cymydog Bleddfa dros y bryniau yw Pilalau.[[cite:cb23-lewis-blethva]] Yno, yn 1402, yn nyffryn cul Llugwy, trechodd gwŷr Owain Glyndŵr dan Rys Gethin fyddin Edmund Mortimer a chymryd Mortimer yn garcharor.[[cite:f21c-brad-gethin]] Ryw 140 o flynyddoedd wedi i Lywelyn gipio Bleddfa, curodd Cymry’r gororau hyn y Mortimeriaid ar eu tir eu hunain unwaith eto.",
        "-> battle-bryn-glas-pilleth.html | Brwydr Bryn Glas, Pilalau, 1402",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Bleddfa Heddiw",
        "Mae’r twmpath bellach yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith fel crair pwysig o dirwedd yr Oesoedd Canol.[[cite:cb23-cadw-bleddfa]] Saif eglwys y pentref, a adwaenai Lewis a Williams fel eglwys y Santes Fair, gerllaw.[[cite:cb23-lewis-blethva,cb23-jw-blaiddfa]] Mae sefyll wrth ffos yr hen fwnt yn golygu sefyll lle bu tywysogion Maelienydd a’r Mortimeriaid yn wynebu ei gilydd am gan mlynedd, a lle gwnaeth Llywelyn ap Gruffudd y gororau’n Gymreig eto.",
        "## Rhagor i’w Ddarllen",
        "-> place-pilleth.html | Pilalau",
        "-> castles.html | Cestyll Cymru",
    ],
)


# =====================================================================
LONG["bron-felin-motte"] = dict(
    en=[
        "Bron Felin Motte is a steep earthen mound on a shelf of rising ground above the River Severn, near Caersws in Montgomeryshire. No chronicle names it, and no one knows who raised it. Yet it stands in the heart of Arwystli, the land of the head waters of the Severn, a cantref that, in J. E. Lloyd’s words, ‘filled a far larger space in Welsh history’ than its size might suggest. To understand the mound, it helps to know the land around it.[[cite:cb23-rcahm-bronfelin,cb23-cadw-bronfelin,cb23-lloyd1-arwystli]]",
        "|| Stands | Above the Severn, about half a mile east of Moat Lane, in Llandinam parish[[cite:cb23-rcahm-bronfelin,cb23-cadw-bronfelin]]",
        "|| Type | A castle mound, scheduled as a motte and bailey[[cite:cb23-cadw-bronfelin,cb23-rcahm-bronfelin]]",
        "|| Size | About 30 feet high and 30 feet across the top[[cite:cb23-rcahm-bronfelin]]",
        "|| Cantref | Arwystli, whose lower commote had its court at Caersws[[cite:cb23-lloyd1-arwystli]]",
        "|| Protected | Scheduled monument MG051[[cite:cb23-cadw-bronfelin]]",
        "## A Mound above the Severn",
        "The Royal Commission on Ancient Monuments visited the mound on 10 September 1909 and described it in its Inventory of Montgomeryshire, published in 1911. It stands on a shelf of rising ground looking over the valley of the Severn, about half a mile east of the old railway junction at Moat Lane. It is 30 feet high and 30 feet across the top.[[cite:cb23-rcahm-bronfelin]]",
        "Its only defence was the steepness of its sides, which had been cut back by hand to make them steeper still. Behind, it lay open to the rising ground. An old trackway passed across its front, and at the foot of the slope an earthen bank might once have served for defence. The Commission found no moat, but noted that the ground behind was swampy.[[cite:cb23-rcahm-bronfelin]]",
        "At that time the Ordnance Survey map still marked the mound as a ‘tumulus’, a burial mound. The Commission listed it instead among the castle mounts, but admitted that it was ‘so indefinite that excavation alone can settle its true character’. It compared it with another mound at Aberhafesp, across the Severn.[[cite:cb23-rcahm-bronfelin]] Today Cadw treats Bron Felin as the remains of a motte and bailey castle, a military stronghold of the Middle Ages, of national importance for what it may still tell us.[[cite:cb23-cadw-bronfelin]]",
        "## Its Neighbour, the Moat",
        "Less than a mile away stands a much larger castle, the Moat, though a hill hides each from the other.[[cite:cb23-rcahm-bronfelin]] The Commission called the Moat ‘a fairly perfect example of the mound-and-bailey type’. Its mound is about 45 feet high and 175 yards round at its foot, set in a moat once full of water, 25 feet wide and 12 feet deep, with an inner and an outer enclosure beyond it.[[cite:cb23-rcahm-bronfelin]]",
        "Samuel Lewis knew these earthworks in 1849. He described the Moat as about a mile south-east of the Roman station at Caersws, with a smaller enclosure joined to it ending in a high mound inside a broad, deep moat, and a third work on a height a quarter of a mile away, called Caer Fechan.[[cite:cb23-lewis-llandinam]] Two castle mounds so close together show how much this stretch of the Severn mattered.",
        "## Caersws and the Severn Road",
        "The reason lies in the valley itself. Here the Severn runs through a narrow, rich vale between hanging woods, and the road from Llanidloes to Newtown follows the river.[[cite:cb23-lewis-llandinam]] Close by stood the Roman fort of Caersws. Lewis noted that the church of Llandinam was said to have been built partly with stone taken from the ruined walls of Caersws, and that an urn of ashes had been found near the bridge over the Severn to Caersws.[[cite:cb23-lewis-llandinam]]",
        "Long after the Romans left, Caersws remained a centre of power. J. E. Lloyd explained that Arwystli was divided into two commotes, Uwch Coed and Is Coed, named from a stretch of forest in the middle of the cantref, and that their royal courts seem to have been at Talgarth near Trefeglwys and at Caersws.[[cite:cb23-lloyd1-arwystli]] Bron Felin and the Moat stand within sight of the old court of Is Coed.",
        "## The Cantref of Arwystli",
        "Arwystli was a land apart. It began as part of Powys, but its rulers were so closely tied to Gwynedd that it was often treated as belonging to Aberffraw rather than to Mathrafal, and it was joined for good to the bishopric of Bangor.[[cite:cb23-lloyd1-arwystli]] Its greatest church was Llandinam, the mother church of Llanidloes and Llanwnnog. Llandinam had an abbot as late as the twelfth century and was still held by a group of clergy at the time of the Edwardian conquest.[[cite:cb23-lloyd1-arwystli]] Its saint was Llonio, who lived in the sixth century.[[cite:cb23-lewis-llandinam]]",
        "Arwystli also had its own royal line. Trahaearn ap Caradog, who seized the throne of Gwynedd in 1075, had his first seat of power in this cantref.[[cite:cb23-lloyd2-arwystli]] His house held Arwystli for more than a century after him. Lloyd wrote that Arwystli ‘had for ages been within Powys, but not of it, ruled by a separate dynasty and a different ecclesiastical authority’.[[cite:cb23-lloyd2-arwystli]]",
        "## War in the Valley",
        "The mounds would have looked down on hard fighting. In 1162 Hywel ab Ieuaf, lord of Arwystli, seized the castle of Tafolwern by surprise. Owain Gwynedd drove him out, ravaged his lands as far as Llandinam and beat him with great slaughter in a pitched battle.[[cite:cb23-lloyd2-arwystli]] Hywel kept his lordship all the same, and when he died in 1185 his son Owain, called Owain o’r Brithdir after a hamlet of Arwystli, followed him.[[cite:cb23-lloyd2-arwystli]]",
        "When Owain o’r Brithdir died in 1197, Gwenwynwyn, prince of southern Powys, joined Arwystli to his own lands and so ended its long separate story, though it stayed for centuries in the diocese of Bangor.[[cite:cb23-lloyd2-arwystli]] Later still Arwystli came into the hands of Llywelyn ab Iorwerth. In 1228, when Henry III and his justiciar Hubert de Burgh tried to build a castle in Kerry, Lloyd wrote that it was meant ‘to threaten Llywelyn’s lands in Arwystli’.[[cite:cb23-lloyd-1228]]",
        "That campaign showed the strength of the Welsh in these hills. The country people helped Llywelyn’s men, among them the men of the Cwm Hir grange at Gwern y Gof, whose house the English burned. The rough, wooded land and the trouble of feeding a great army wore the king’s host down. William de Breos was captured while out foraging, and in October the English made what Lloyd called ‘a humiliating retreat’. The commote of Kerry was given back to Welsh rule, and Llywelyn paid for the half-built castle to be razed.[[cite:cb23-lloyd-1228]] Arwystli, just to the west, stayed safe in his hands.",
        "-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> battle-ceri.html | The battle of Ceri, 1228",
        "## Who Built Bron Felin?",
        "No record tells us who raised Bron Felin, or when, and it would be wrong to guess a name. What the evidence does show is a steep castle mound placed above the road and the river, close to the court of Is Coed at Caersws and to the larger castle at the Moat, in a cantref fought over by the princes of Gwynedd and Powys.[[cite:cb23-rcahm-bronfelin,cb23-lloyd1-arwystli,cb23-lloyd2-arwystli]] As the Commission said in 1911, only excavation will tell its full story.[[cite:cb23-rcahm-bronfelin]]",
        "## Bron Felin Today",
        "The mound is a scheduled monument, protected by law. Cadw judges it well preserved and expects it to hold evidence of when and how it was built and used.[[cite:cb23-cadw-bronfelin]] Seen from the valley road, it is a reminder that the quiet fields of the upper Severn were once the borderland of kingdoms.",
        "## More to Read",
        "-> place-mathrafal.html | Mathrafal, the royal seat of Powys",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Twmpath pridd serth ar silff o dir yn codi uwchben afon Hafren, ger Caersŵs yn Sir Drefaldwyn, yw Tomen Bronfelin. Nid oes cronicl yn ei enwi, ac ni ŵyr neb pwy a’i cododd. Eto i gyd saif yng nghalon Arwystli, gwlad blaenddyfroedd Hafren, cantref a ‘lanwai le llawer mwy yn hanes Cymru’, yng ngeiriau J. E. Lloyd, nag y byddai ei faint yn ei awgrymu. I ddeall y domen, mae’n help adnabod y wlad o’i chwmpas.[[cite:cb23-rcahm-bronfelin,cb23-cadw-bronfelin,cb23-lloyd1-arwystli]]",
        "|| Saif | Uwchben Hafren, tua hanner milltir i’r dwyrain o Moat Lane, ym mhlwyf Llandinam[[cite:cb23-rcahm-bronfelin,cb23-cadw-bronfelin]]",
        "|| Math | Twmpath castell, a gofrestrwyd yn fwnt a beili[[cite:cb23-cadw-bronfelin,cb23-rcahm-bronfelin]]",
        "|| Maint | Tua 30 troedfedd o uchder a 30 troedfedd ar draws y copa[[cite:cb23-rcahm-bronfelin]]",
        "|| Cantref | Arwystli, a llys ei gwmwd isaf yng Nghaersŵs[[cite:cb23-lloyd1-arwystli]]",
        "|| Gwarchodir | Heneb gofrestredig MG051[[cite:cb23-cadw-bronfelin]]",
        "## Twmpath uwchben Hafren",
        "Ymwelodd y Comisiwn Brenhinol ar Henebion â’r domen ar 10 Medi 1909 a’i disgrifio yn ei Restr o henebion Sir Drefaldwyn, a gyhoeddwyd yn 1911. Saif ar silff o dir yn codi sy’n edrych dros ddyffryn Hafren, tua hanner milltir i’r dwyrain o’r hen gyffordd reilffordd ym Moat Lane. Mae’n 30 troedfedd o uchder a 30 troedfedd ar draws ei chopa.[[cite:cb23-rcahm-bronfelin]]",
        "Ei hunig amddiffyniad oedd serthrwydd ei hochrau, a dorrwyd â llaw i’w gwneud yn serthach fyth. Y tu ôl, roedd yn agored i’r tir yn codi. Âi hen lwybr ar draws ei blaen, ac wrth droed y llethr efallai i glawdd pridd fod yn amddiffynfa unwaith. Ni chafodd y Comisiwn ffos, ond nododd fod y tir y tu ôl yn gorsiog.[[cite:cb23-rcahm-bronfelin]]",
        "Bryd hynny roedd map yr Arolwg Ordnans yn dal i nodi’r domen yn ‘tumulus’, twmpath claddu. Rhestrodd y Comisiwn hi yn hytrach ymhlith mwntiau castell, ond cyfaddefodd ei bod ‘mor amhendant mai cloddio’n unig a all setlo’i gwir natur’. Cymharodd hi â thwmpath arall yn Aberhafesb, dros Hafren.[[cite:cb23-rcahm-bronfelin]] Heddiw mae Cadw yn trin Bronfelin fel gweddillion castell mwnt a beili, cadarnle milwrol o’r Oesoedd Canol, o bwys cenedlaethol am yr hyn y gall ei ddweud wrthym o hyd.[[cite:cb23-cadw-bronfelin]]",
        "## Ei Chymydog, y Moat",
        "Lai na milltir i ffwrdd saif castell llawer mwy, y Moat, er bod bryn yn cuddio’r naill rhag y llall.[[cite:cb23-rcahm-bronfelin]] Galwodd y Comisiwn y Moat yn ‘enghraifft weddol berffaith o’r math mwnt a beili’. Mae ei dwmpath tua 45 troedfedd o uchder a 175 llath o’i amgylch wrth ei droed, mewn ffos a fu unwaith yn llawn dŵr, 25 troedfedd o led a 12 troedfedd o ddyfnder, gyda chlostir mewnol ac allanol y tu hwnt iddo.[[cite:cb23-rcahm-bronfelin]]",
        "Adwaenai Samuel Lewis y gwrthgloddiau hyn yn 1849. Disgrifiodd y Moat fel tua milltir i’r de-ddwyrain o’r orsaf Rufeinig yng Nghaersŵs, gyda chlostir llai ynghlwm wrtho yn gorffen mewn twmpath uchel o fewn ffos lydan, ddofn, a thrydydd gwaith ar fryn chwarter milltir i ffwrdd, o’r enw Caer Fechan.[[cite:cb23-lewis-llandinam]] Mae dau dwmpath castell mor agos at ei gilydd yn dangos mor bwysig oedd y darn hwn o Hafren.",
        "## Caersŵs a Ffordd Hafren",
        "Mae’r rheswm yn y dyffryn ei hun. Yma mae Hafren yn rhedeg drwy ddyffryn cul, cyfoethog rhwng coedydd crog, a’r ffordd o Lanidloes i’r Drenewydd yn dilyn yr afon.[[cite:cb23-lewis-llandinam]] Gerllaw safai’r gaer Rufeinig yng Nghaersŵs. Nododd Lewis y dywedid i eglwys Llandinam gael ei chodi’n rhannol â cherrig o furiau adfeiliedig Caersŵs, a bod wrn o ludw wedi’i gael ger y bont dros Hafren i Gaersŵs.[[cite:cb23-lewis-llandinam]]",
        "Ymhell wedi i’r Rhufeiniaid adael, arhosodd Caersŵs yn ganolfan grym. Esboniodd J. E. Lloyd fod Arwystli wedi’i rannu’n ddau gwmwd, Uwch Coed ac Is Coed, ar ôl darn o fforest yng nghanol y cantref, ac ymddengys mai yn Nhalgarth ger Trefeglwys ac yng Nghaersŵs yr oedd eu llysoedd brenhinol.[[cite:cb23-lloyd1-arwystli]] Saif Bronfelin a’r Moat o fewn golwg i hen lys Is Coed.",
        "## Cantref Arwystli",
        "Gwlad ar wahân oedd Arwystli. Dechreuodd yn rhan o Bowys, ond roedd ei reolwyr mor glòs wrth Wynedd nes y’i trinid yn aml fel rhan o deyrnas Aberffraw yn hytrach na Mathrafal, ac fe’i cysylltwyd am byth ag esgobaeth Bangor.[[cite:cb23-lloyd1-arwystli]] Ei heglwys fwyaf oedd Llandinam, mam-eglwys Llanidloes a Llanwnnog. Roedd abad yn Llandinam mor ddiweddar â’r ddeuddegfed ganrif, ac roedd yn dal yn nwylo grŵp o glerigwyr adeg y goncwest Edwardaidd.[[cite:cb23-lloyd1-arwystli]] Ei sant oedd Llonio, a fu fyw yn y chweched ganrif.[[cite:cb23-lewis-llandinam]]",
        "Roedd gan Arwystli ei llinach frenhinol ei hun hefyd. Yn y cantref hwn yr oedd sedd gyntaf grym Trahaearn ap Caradog, a gipiodd orsedd Gwynedd yn 1075.[[cite:cb23-lloyd2-arwystli]] Daliodd ei dylwyth Arwystli am dros ganrif ar ei ôl. Ysgrifennodd Lloyd fod Arwystli ‘ers oesoedd o fewn Powys ond nid yn rhan ohoni, dan linach ar wahân ac awdurdod eglwysig gwahanol’.[[cite:cb23-lloyd2-arwystli]]",
        "## Rhyfel yn y Dyffryn",
        "Byddai’r tomenni wedi edrych i lawr ar ymladd caled. Yn 1162 cipiodd Hywel ab Ieuaf, arglwydd Arwystli, gastell Tafolwern yn ddirybudd. Gyrrodd Owain Gwynedd ef allan, anrheithio’i diroedd hyd Landinam a’i drechu â lladdfa fawr mewn brwydr agored.[[cite:cb23-lloyd2-arwystli]] Cadwodd Hywel ei arglwyddiaeth er hynny, a phan fu farw yn 1185 dilynwyd ef gan ei fab Owain, a elwid Owain o’r Brithdir ar ôl un o drefgorddau Arwystli.[[cite:cb23-lloyd2-arwystli]]",
        "Pan fu farw Owain o’r Brithdir yn 1197, cysylltodd Gwenwynwyn, tywysog de Powys, Arwystli â’i diroedd ei hun a dod â’i hanes hir ar wahân i ben, er iddo aros am ganrifoedd yn esgobaeth Bangor.[[cite:cb23-lloyd2-arwystli]] Yn ddiweddarach daeth Arwystli i ddwylo Llywelyn ab Iorwerth. Yn 1228, pan geisiodd Harri III a’i ustus Hubert de Burgh godi castell yng Ngheri, ysgrifennodd Lloyd mai ei fwriad oedd ‘bygwth tiroedd Llywelyn yn Arwystli’.[[cite:cb23-lloyd-1228]]",
        "Dangosodd yr ymgyrch honno gryfder y Cymry yn y bryniau hyn. Helpodd gwerin y wlad wŷr Llywelyn, yn eu plith wŷr maenor Cwm-hir yng Ngwern y Gof, a losgwyd eu tŷ gan y Saeson. Blinodd y wlad arw, goediog a’r drafferth o fwydo byddin fawr lu’r brenin. Daliwyd William de Breos wrth chwilota am fwyd, ac ym mis Hydref gwnaeth y Saeson yr hyn a alwodd Lloyd yn ‘enciliad cywilyddus’. Rhoddwyd cwmwd Ceri yn ôl i reolaeth Gymreig, a thalodd Llywelyn i chwalu’r castell hanner-codiedig.[[cite:cb23-lloyd-1228]] Arhosodd Arwystli, ychydig i’r gorllewin, yn ddiogel yn ei ddwylo.",
        "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "-> battle-ceri.html | Brwydr Ceri, 1228",
        "## Pwy a Gododd Fronfelin?",
        "Nid oes cofnod yn dweud pwy a gododd Fronfelin, na phryd, a byddai’n anghywir dyfalu enw. Yr hyn a ddengys y dystiolaeth yw twmpath castell serth wedi’i osod uwchben y ffordd a’r afon, yn agos at lys Is Coed yng Nghaersŵs ac at y castell mwy yn y Moat, mewn cantref yr ymladdai tywysogion Gwynedd a Phowys drosto.[[cite:cb23-rcahm-bronfelin,cb23-lloyd1-arwystli,cb23-lloyd2-arwystli]] Fel y dywedodd y Comisiwn yn 1911, dim ond cloddio a all adrodd ei hanes llawn.[[cite:cb23-rcahm-bronfelin]]",
        "## Bronfelin Heddiw",
        "Mae’r domen yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith. Barna Cadw ei bod mewn cyflwr da ac y disgwylir iddi ddal tystiolaeth o bryd a sut y’i codwyd a’i defnyddiwyd.[[cite:cb23-cadw-bronfelin]] O ffordd y dyffryn, mae’n ein hatgoffa fod caeau tawel Hafren uchaf unwaith yn ororau rhwng teyrnasoedd.",
        "## Rhagor i’w Ddarllen",
        "-> place-mathrafal.html | Mathrafal, llys brenhinol Powys",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "-> castles.html | Cestyll Cymru",
    ],
)


# =====================================================================
LONG["bryn-amlwg-castle"] = dict(
    en=[
        "High in the bare hills where Kerry meets the old lordship of Clun, near the source of the River Clun, the ruins of a small castle stand on a rise. The Ordnance Survey named it Castle Bryn Amlwg, or Castell Cefn Vron. The historian of the parish of Kerry, E. Rowley-Morris, wrote of it in 1891: ‘It has no history.’ No chronicle names its builder. Yet the ground it stands on has a story of its own, of princes and kings, of a lost royal army, and of a border so sharp that men were once hanged on either side of a brook.[[cite:cb23-rm-kerry]]",
        "|| Stands | On a rise two or three hundred yards from the old boundary of Clun[[cite:cb23-rm-kerry]]",
        "|| Other name | Castell Cefn Vron[[cite:cb23-rm-kerry]]",
        "|| Commote | Ceri, or Kerry, between the Severn and the Shropshire hills[[cite:cb23-lewis-kerry,cb23-rm-kerry]]",
        "|| Finds | A bronze axe-head and spearhead, and a horse ornament of the 1400s[[cite:cb23-mc7-finds]]",
        "## On the Edge of Ceri",
        "The castle belongs to the old commote of Ceri. Samuel Lewis explained that Ceri once took in the parishes of Kerry and Mochdre, and that its church was called Llanfihangel yng Ngheri, Saint Michael’s in Ceri. The parish of Kerry alone is thirteen miles long, running south to the borders of Radnorshire and Shropshire, and in Lewis’s day its hills fed twelve to fifteen thousand sheep in summer.[[cite:cb23-lewis-kerry]]",
        "Bryn Amlwg stands at the far southern end of that country, close to where the Rhyddwr brook rises on Kerry Hill. Rowley-Morris showed that the Rhyddwr marked the boundary between the lordship of Kerry and the lordship of Clun.[[cite:cb23-rm-kerry]] The castle, he wrote, stands on a rise only two or three hundred yards from the Clun boundary.[[cite:cb23-rm-kerry]] It was built to look out over a border.",
        "## The Prince of Ceri and Maelienydd",
        "In the twelfth century Ceri had a Welsh prince. J. E. Lloyd named Cadwallon ap Madog ‘prince of Ceri and Maelienydd’, and credited him with refounding the abbey of Cwm Hir in 1176.[[cite:g1a-lloyd2-maelienydd]] Lewis told a lively story from those years. Gerald of Wales, then archdeacon of Brecknock, quarrelled with the bishop of St Asaph over which of them had the right to the church of Kerry. Gerald sent for help to two lords of the country, Einion Clud and Cadwallon, and hurried to the church, where he said mass and had the bells rung as a sign that it was his.[[cite:cb23-lewis-kerry]]",
        "When the bishop arrived in his mitre with his staff in his hand, Gerald’s clergy came out to meet him in their robes, with lighted candles and a raised cross. Each side began to excommunicate the other. Then Gerald had the bells rung three times, and the bishop and his party mounted their horses and rode off ‘amid the shouts and pelting of the crowd’.[[cite:cb23-lewis-kerry]] The people of Ceri knew whose side they were on.",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> place-cwmhir.html | Abbey Cwmhir",
        "## Hubert’s Folly, 1228",
        "In 1228 Ceri saw one of the great Welsh victories of the age. Henry III, having relieved his castle at Montgomery, marched into the Vale of Kerry against Llywelyn ab Iorwerth. His men spent a long time cutting down a great wood that had often sheltered the Welsh, and the justiciar Hubert de Burgh began to build a castle there.[[cite:cb23-lewis-kerry]] Lloyd wrote that it was meant ‘to threaten Llywelyn’s lands in Arwystli’, and that the prince of Gwynedd ‘plunged without hesitation into the fray’.[[cite:cb23-lloyd-1228]]",
        "Everything went wrong for the king. The country people helped the Welsh. The rough, wooded land and the difficulty of feeding a great army wore his host down, and William de Breos was captured while out foraging. In October the English made ‘a humiliating retreat’. Ceri was given back to Welsh rule, and the half-built castle was pulled down. Hubert had called it, in jest, ‘Hubert’s Folly’, and the name stuck.[[cite:cb23-lloyd-1228,cb23-lewis-kerry]] Lloyd noted that the names Cefn y Coed, Bron y Coed and Goetre still keep the memory of the great wood.[[cite:cb23-lloyd-1228]]",
        "-> battle-ceri.html | The battle of Ceri, 1228",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "The men of Ceri fought on for the princes of Gwynedd. In April 1260, Lloyd recorded, Llywelyn ap Gruffudd’s allies from Kerry and Cedewain set fire to Knighton.[[cite:g1a-lloyd2-maelienydd]]",
        "Seven years later Llywelyn’s work was crowned. On 29 September 1267, at Rhyd Chwima, the ford of Montgomery, the king’s side acknowledged his right to the title of Prince of Wales, for him and his heirs.[[cite:g1a-lloyd2-maelienydd]] Kerry was named among the lands he was to hold, with Cedewain, Builth, Gwerthrynion, Brycheiniog and the Four Cantrefs. Lloyd wrote that since the coming of the Normans no Welsh prince had reached such a height of power, and that from Kerry to Crickhowell he could ‘present a firm front to Roger Mortimer at every point of the border’.[[cite:g1a-lloyd2-maelienydd]] For those years, the hills around Bryn Amlwg were the front line of a Welsh principality.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## Two Men Hanged on One Day",
        "Long after the princes, the line between Kerry and Clun still mattered. In 1576, in a lawsuit about the bounds of Clun, an old man of about eighty named Morris ap Owen of Reilth was asked how he knew where the boundary ran. He said that some sixty years before, when the lords of Clun and the lords of Kerry each held royal powers in their own lordships, he had seen two men hanged on the same day.[[cite:cb23-rm-kerry]]",
        "One was hanged by the steward and officers of Clun on one side of the Rhyddwr brook, and the other by the steward and officers of Kerry on the other side, less than a bowshot apart.[[cite:cb23-rm-kerry]] Rowley-Morris added that the ruins of Bryn Amlwg stand ‘closely adjacent to the spot’.[[cite:cb23-rm-kerry]] Whoever raised the castle chose a place right on the edge between two lordships, and that edge was remembered for centuries.",
        "## Finds from the Castle",
        "Though the castle has no written history, the ground around it has given up some clues. In 1874 the Powysland Museum at Welshpool listed among its gifts a bronze axe-head, 4½ inches long, and a bronze spear or arrow-head found at Castle Amlwg, both far older than any castle.[[cite:cb23-mc7-finds]] It also listed a brass ornament with hanging pendants, part of a horse’s harness of the fifteenth century, found with other things at Castle Bryn Amlwg.[[cite:cb23-mc7-finds]] Someone rode a well-dressed horse up to these ruins in the 1400s.",
        "Rowley-Morris also noted that on the summit of Gwridd, a mile to the east, traces of ancient farming on the hillsides could once be seen, with long ridges following the contours, though modern ploughing had wiped them out.[[cite:cb23-rm-kerry]]",
        "## Clun, Montgomery and Shropshire",
        "When Henry VIII joined Wales to England by law, the old lordship of Clun was set into the new county of Montgomery, and for a few years its taxes were collected under Montgomeryshire. It had been restored to Shropshire by 1549, when its taxes were first collected there.[[cite:cb23-rm-kerry]] So Bryn Amlwg, on the very edge of Kerry, has sat beside a shifting line between counties as well as between lordships.",
        "## Bryn Amlwg Today",
        "The ruins still stand on their rise above the young Clun, in wide, quiet hill country.[[cite:cb23-rm-kerry]] There is much that I cannot tell you: who built the castle, and when, and whether it served the Welsh lords of Ceri or the Marcher lords of Clun. What is certain is that it watched over one of the sharpest borders in Wales, in a land where Cadwallon ap Madog ruled, where Gerald of Wales rang the bells of Kerry, and where Llywelyn ab Iorwerth turned back a king.",
        "## More to Read",
        "-> place-montgomery-castle.html | Montgomery Castle",
        "-> place-dolforwyn.html | Dolforwyn Castle",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Yn uchel yn y bryniau moel lle mae Ceri’n cwrdd â hen arglwyddiaeth Colunwy, ger tarddiad afon Colunwy, saif adfeilion castell bach ar godiad tir. Enwodd yr Arolwg Ordnans ef yn Castle Bryn Amlwg, neu Gastell Cefn Vron. Ysgrifennodd hanesydd plwyf Ceri, E. Rowley-Morris, amdano yn 1891: ‘Nid oes iddo hanes.’ Nid oes cronicl yn enwi’r sawl a’i cododd. Eto mae gan y tir y saif arno ei stori ei hun, am dywysogion a brenhinoedd, am fyddin frenhinol a gollodd, ac am ffin mor finiog nes i ddynion gael eu crogi unwaith bob ochr i nant.[[cite:cb23-rm-kerry]]",
        "|| Saif | Ar godiad tir ddau neu dri chan llath o hen ffin Colunwy[[cite:cb23-rm-kerry]]",
        "|| Enw arall | Castell Cefn Vron[[cite:cb23-rm-kerry]]",
        "|| Cwmwd | Ceri, rhwng Hafren a bryniau Swydd Amwythig[[cite:cb23-lewis-kerry,cb23-rm-kerry]]",
        "|| Darganfyddiadau | Bwyell a phen gwaywffon efydd, ac addurn ceffyl o’r 1400au[[cite:cb23-mc7-finds]]",
        "## Ar Ymyl Ceri",
        "Perthyn y castell i hen gwmwd Ceri. Esboniodd Samuel Lewis fod Ceri gynt yn cynnwys plwyfi Ceri a Mochdre, a bod ei eglwys yn cael ei galw’n Llanfihangel yng Ngheri. Mae plwyf Ceri ar ei ben ei hun yn dair milltir ar ddeg o hyd, yn rhedeg i’r de at ffiniau Sir Faesyfed a Swydd Amwythig, ac yn nyddiau Lewis bwydai ei fryniau ddeuddeg i bymtheg mil o ddefaid yn yr haf.[[cite:cb23-lewis-kerry]]",
        "Saif Bryn Amlwg ym mhen pellaf deheuol y wlad honno, yn agos i’r fan lle mae nant Rhyddwr yn tarddu ar Fryniau Ceri. Dangosodd Rowley-Morris mai’r Rhyddwr oedd y ffin rhwng arglwyddiaeth Ceri ac arglwyddiaeth Colunwy.[[cite:cb23-rm-kerry]] Saif y castell, meddai, ar godiad tir ddim ond dau neu dri chan llath o ffin Colunwy.[[cite:cb23-rm-kerry]] Fe’i codwyd i wylio dros ffin.",
        "## Tywysog Ceri a Maelienydd",
        "Yn y ddeuddegfed ganrif roedd gan Geri dywysog Cymreig. Enwodd J. E. Lloyd Gadwallon ap Madog yn ‘dywysog Ceri a Maelienydd’, a rhoi iddo’r clod am ailsefydlu abaty Cwm-hir yn 1176.[[cite:g1a-lloyd2-maelienydd]] Adroddodd Lewis stori fywiog o’r blynyddoedd hynny. Ffraeodd Gerallt Gymro, archddiacon Brycheiniog bryd hynny, ag esgob Llanelwy ynghylch pa un ohonynt oedd â hawl ar eglwys Ceri. Anfonodd Gerallt am gymorth at ddau arglwydd o’r wlad, Einion Clud a Chadwallon, a brysio i’r eglwys, lle dywedodd yr offeren a pheri canu’r clychau yn arwydd mai ef oedd piau hi.[[cite:cb23-lewis-kerry]]",
        "Pan gyrhaeddodd yr esgob yn ei feitr â’i ffon yn ei law, daeth clerigwyr Gerallt allan i’w gyfarfod yn eu gwisgoedd, â chanhwyllau wedi’u cynnau a chroes wedi’i dyrchafu. Dechreuodd y naill ochr ysgymuno’r llall. Yna peri Gerallt ganu’r clychau deirgwaith, a marchogodd yr esgob a’i blaid i ffwrdd ‘ynghanol bloeddio a thaflu’r dyrfa’.[[cite:cb23-lewis-kerry]] Roedd pobl Ceri’n gwybod ar ba ochr yr oeddent.",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> place-cwmhir.html | Abaty Cwm-hir",
        "## Ffolineb Hubert, 1228",
        "Yn 1228 gwelodd Ceri un o fuddugoliaethau mawr y Cymry yn yr oes honno. Wedi achub ei gastell yn Nhrefaldwyn, gorymdeithiodd Harri III i Ddyffryn Ceri yn erbyn Llywelyn ab Iorwerth. Treuliodd ei wŷr amser hir yn torri coedwig fawr a fu’n gysgod i’r Cymry’n aml, a dechreuodd yr ustus Hubert de Burgh godi castell yno.[[cite:cb23-lewis-kerry]] Ysgrifennodd Lloyd mai ei fwriad oedd ‘bygwth tiroedd Llywelyn yn Arwystli’, ac i dywysog Gwynedd ‘daflu ei hun i’r frwydr heb oedi’.[[cite:cb23-lloyd-1228]]",
        "Aeth popeth o chwith i’r brenin. Helpodd gwerin y wlad y Cymry. Blinodd y wlad arw, goediog a’r anhawster o fwydo byddin fawr ei lu, a daliwyd William de Breos wrth chwilota am fwyd. Ym mis Hydref gwnaeth y Saeson ‘enciliad cywilyddus’. Rhoddwyd Ceri yn ôl i reolaeth Gymreig, a thynnwyd y castell hanner-codiedig i lawr. Roedd Hubert wedi’i alw, yn gellweirus, yn ‘Ffolineb Hubert’, a glynodd yr enw.[[cite:cb23-lloyd-1228,cb23-lewis-kerry]] Nododd Lloyd fod yr enwau Cefn y Coed, Bron y Coed a Goetre yn dal i gadw cof am y goedwig fawr.[[cite:cb23-lloyd-1228]]",
        "-> battle-ceri.html | Brwydr Ceri, 1228",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "Daliodd gwŷr Ceri i ymladd dros dywysogion Gwynedd. Ym mis Ebrill 1260, cofnododd Lloyd, rhoddodd cynghreiriaid Llywelyn ap Gruffudd o Geri a Chedewain Drefyclo ar dân.[[cite:g1a-lloyd2-maelienydd]]",
        "Saith mlynedd yn ddiweddarach coronwyd gwaith Llywelyn. Ar 29 Medi 1267, yn Rhyd Chwima, rhyd Trefaldwyn, cydnabu plaid y brenin ei hawl i deitl Tywysog Cymru, iddo ef a’i etifeddion.[[cite:g1a-lloyd2-maelienydd]] Enwyd Ceri ymhlith y tiroedd a oedd i fod yn eiddo iddo, gyda Chedewain, Buellt, Gwerthrynion, Brycheiniog a’r Pedwar Cantref. Ysgrifennodd Lloyd na chyrhaeddodd unrhyw dywysog Cymreig y fath uchder o rym ers dyfodiad y Normaniaid, ac y gallai, o Geri hyd Grucywel, ‘wynebu Roger Mortimer yn gadarn ar bob pwynt o’r ffin’.[[cite:g1a-lloyd2-maelienydd]] Yn y blynyddoedd hynny, bryniau Bryn Amlwg oedd rheng flaen tywysogaeth Gymreig.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Dau Ddyn wedi’u Crogi ar Un Diwrnod",
        "Ymhell wedi’r tywysogion, roedd y llinell rhwng Ceri a Cholunwy’n dal yn bwysig. Yn 1576, mewn achos cyfreithiol am ffiniau Colunwy, gofynnwyd i hen ŵr tua phedwar ugain oed, Morris ab Owen o Reilth, sut y gwyddai ble roedd y ffin. Dywedodd iddo weld, tua thrigain mlynedd ynghynt, pan ddaliai arglwyddi Colunwy ac arglwyddi Ceri bwerau brenhinol yn eu harglwyddiaethau eu hunain, ddau ddyn yn cael eu crogi ar yr un diwrnod.[[cite:cb23-rm-kerry]]",
        "Crogwyd un gan stiward a swyddogion Colunwy ar un ochr i nant Rhyddwr, a’r llall gan stiward a swyddogion Ceri ar yr ochr arall, lai nag ergyd bwa oddi wrth ei gilydd.[[cite:cb23-rm-kerry]] Ychwanegodd Rowley-Morris fod adfeilion Bryn Amlwg yn sefyll ‘yn agos iawn i’r fan’.[[cite:cb23-rm-kerry]] Pwy bynnag a gododd y castell, dewisodd le ar yr union ymyl rhwng dwy arglwyddiaeth, a chofiwyd yr ymyl honno am ganrifoedd.",
        "## Darganfyddiadau o’r Castell",
        "Er nad oes i’r castell hanes ysgrifenedig, mae’r tir o’i gwmpas wedi rhoi rhai cliwiau. Yn 1874 rhestrodd Amgueddfa Powysland yn y Trallwng ymhlith ei rhoddion fwyell efydd, 4½ modfedd o hyd, a phen gwaywffon neu saeth efydd a gafwyd yng Nghastell Amlwg, y ddau’n llawer hŷn nag unrhyw gastell.[[cite:cb23-mc7-finds]] Rhestrodd hefyd addurn pres â thlysau crog, rhan o harnais ceffyl o’r bymthegfed ganrif, a gafwyd gyda phethau eraill yng Nghastell Bryn Amlwg.[[cite:cb23-mc7-finds]] Marchogodd rhywun geffyl wedi’i harneisio’n gain hyd at yr adfeilion hyn yn y 1400au.",
        "Nododd Rowley-Morris hefyd y gellid gweld gynt, ar gopa’r Gwridd filltir i’r dwyrain, olion hen amaethu ar lethrau’r bryniau, â chefnau hir yn dilyn y tir, er bod aredig diweddar wedi’u dileu.[[cite:cb23-rm-kerry]]",
        "## Colunwy, Trefaldwyn a Swydd Amwythig",
        "Pan unodd Harri VIII Gymru â Lloegr trwy gyfraith, gosodwyd hen arglwyddiaeth Colunwy yn sir newydd Trefaldwyn, ac am rai blynyddoedd casglwyd ei threthi dan Sir Drefaldwyn. Erbyn 1549 roedd wedi’i rhoi’n ôl i Swydd Amwythig, pan gasglwyd ei threthi yno am y tro cyntaf.[[cite:cb23-rm-kerry]] Felly mae Bryn Amlwg, ar union ymyl Ceri, wedi eistedd wrth linell symudol rhwng siroedd yn ogystal â rhwng arglwyddiaethau.",
        "## Bryn Amlwg Heddiw",
        "Mae’r adfeilion yn dal i sefyll ar eu codiad tir uwchben Colunwy ifanc, mewn gwlad fryniog eang, dawel.[[cite:cb23-rm-kerry]] Mae llawer na allaf ei ddweud wrthych: pwy a gododd y castell, a phryd, ac ai arglwyddi Cymreig Ceri ynteu arglwyddi Colunwy o’r Mers a’i defnyddiai. Yr hyn sy’n sicr yw iddo wylio dros un o ffiniau mwyaf miniog Cymru, mewn gwlad lle teyrnasai Cadwallon ap Madog, lle canodd Gerallt Gymro glychau Ceri, a lle trodd Llywelyn ab Iorwerth frenin yn ei ôl.",
        "## Rhagor i’w Ddarllen",
        "-> place-montgomery-castle.html | Castell Trefaldwyn",
        "-> place-dolforwyn.html | Castell Dolforwyn",
        "-> castles.html | Cestyll Cymru",
    ],
)

LONG["bryn-bras-castle"] = dict(
    en=[
        "On a three-cornered piece of ground where the road from Cwm-y-glo to Llanrug meets the mountain road from Llanrug to Llanberis stands a castle that was never meant for war.[[cite:cb23-cadw-brynbras]] Castell Bryn Bras has round towers, battlements and arched Norman doorways, but it was built between 1830 and 1835 as a gentleman’s house.[[cite:cb23-cadw-brynbras]] It belongs to the age of slate, when Thomas Hopper was raising the vast Norman castle of Penrhyn on the profits of the Penrhyn quarries.[[cite:g76-cadw-penrhyncastle]] Bryn Bras is its smaller, gentler cousin, and one of the finest houses of its kind in Wales.",
        "|| Built | 1830–35, for Thomas Williams, a Bangor solicitor[[cite:cb23-cadw-brynbras]]",
        "|| Architect | Almost certainly Thomas Hopper, for the second stage[[cite:cb23-cadw-brynbras]]",
        "|| Style | Neo-Norman, listed Grade II*[[cite:cb23-cadw-brynbras2]]",
        "|| Parish | Llanrug, in the old commote of Is Gwyrfai[[cite:cb23-lewis-llanrug]]",
        "## The Parish of Llanrug",
        "Samuel Lewis described Llanrug in 1849 as a parish 3½ miles east of Caernarfon, on the new road to Capel Curig. The River Seiont bounded it on the north, and the parish of Llanberis on the east and south. Its 4,105 acres were stony and mountainous, and its heights looked out over the Snowdon range and Caernarfon bay.[[cite:cb23-lewis-llanrug]] Among the good houses of the parish Lewis named ‘Brynbrâs Castle’, and he noted that the village of Cwm-y-glo lay within it. The church is dedicated to St Michael.[[cite:cb23-lewis-llanrug]]",
        "This was slate country. Lewis wrote that the quarries of Llanrug gave a reddish or brown slate, and that the largest of them, Glyn Rhonwy, belonged to Lord Newborough. The slates had once gone down the Llanberis lakes by boat, and then by cart to the port of Caernarfon.[[cite:cb23-lewis-llanrug]]",
        "Long before the castle, there was a farm here. Church records show a large farmhouse on the site in 1751, and the main part of that farmhouse still forms the core of the present house.[[cite:cb23-cadw-brynbras]]",
        "## The Old Commote of Is Gwyrfai",
        "In Lewis’s day Llanrug lay in the hundred of Isgorfai, the old commote of Is Gwyrfai.[[cite:cb23-lewis-llanrug]] In the age of the princes of Gwynedd this was royal land. J. E. Lloyd noted, from the Record of Caernarvon, that the tenants of Is Gwyrfai shared in the work of keeping up the manor of Dolbadarn.[[cite:cb23-lloyd1-arllechwedd]]",
        "Dolbadarn was the castle of the princes beside the Llanberis lakes, with its great round tower. So the farmers of this country once gave their labour to a court of the princes of Gwynedd. Bryn Bras is a castle built for show, but it stands in a land where real Welsh castles kept guard.",
        "-> place-dolbadarn.html | Dolbadarn Castle",
        "## Thomas Williams Builds a Castle",
        "The castle was built for Thomas Williams, a solicitor from Bangor, in two stages.[[cite:cb23-cadw-brynbras]] The first stage, from 1830 to 1832, was the central block of three bays, with service rooms behind. No one knows who designed it.[[cite:cb23-cadw-brynbras]] The second stage, from 1832 to 1835, gave the house the look of a medieval castle. It added the round Flag Tower, a square stair turret, the D-shaped north tower and two yards beside the old farmhouse.[[cite:cb23-cadw-brynbras]]",
        "Cadw judges that this second stage is almost certainly the work of Thomas Hopper, who was at that very time at work on Penrhyn Castle.[[cite:cb23-cadw-brynbras]] The two stages show a change of taste. The first was an ordered, balanced design. The second was bolder and more picturesque, in the neo-Romanesque style that Hopper made his own.[[cite:cb23-cadw-brynbras2]] By 1839, when the tithe map was drawn, the castle, its outbuildings and its lodges stood much as they do today.[[cite:cb23-cadw-brynbras]]",
        "## Thomas Hopper",
        "Thomas Hopper lived from 1776 to 1856. He was County Surveyor of Essex and had worked for the Prince Regent at Carlton House. His work in Wales includes Penrhyn Castle and Llanover Court.[[cite:cb14-cadw-margam]] In the same years that Bryn Bras was built, from 1830 to 1835, he was also building Margam Castle in Glamorgan for Christopher Rice Mansel Talbot.[[cite:cb14-cadw-margam]]",
        "Penrhyn was his greatest Welsh work. There, between 1820 and 1837, he built a house in the form of a vast Norman castle for George Hay Dawkins-Pennant.[[cite:g76-cadw-penrhyncastle]] Bryn Bras is in the same neo-Norman style, but Cadw calls it less severe and more homely than Penrhyn.[[cite:cb23-cadw-brynbras]]",
        "-> place-penrhyn.html | Penrhyn Castle",
        "-> place-margam-castle.html | Margam Castle",
        "## A Norman Castle of Slate and Stucco",
        "The castle is built mainly of rubblestone, covered in stucco except on the Flag Tower, where the rough stonework shows.[[cite:cb23-cadw-brynbras2]] The garden front has three wide round-headed arches decorated with zigzag chevrons, and four slender turrets with battlemented tops.[[cite:cb23-cadw-brynbras]] Hopper’s Norman doorway, in three orders, opens into an entrance hall carved with the mouldings of Norman churches: cable, chevron and beak-head. Its slate fireplace is almost the same as the one in the library at Penrhyn.[[cite:cb23-cadw-brynbras]]",
        "Most of Hopper’s surviving work is in the Flag Tower.[[cite:cb23-cadw-brynbras]] Every main room in it is completely round. The drawing room is ringed with round-headed arches on carved capitals, with carved human heads beside the door, and the door itself is framed in billet, chevron, ballflower and cable mouldings.[[cite:cb23-cadw-brynbras2]] The original dining room has a massive slate fireplace by Hopper.[[cite:cb23-cadw-brynbras]] Slate, the great stone of this country, was used for the finest fireplaces in the house.",
        "## Barnard and Alves",
        "Thomas Williams died in 1874, and after that Bryn Bras changed hands often.[[cite:cb23-cadw-brynbras]] Two owners did most to change the buildings. The first was Captain Frank Stewart Barnard, a philanthropist, who held the castle from 1897 to 1917. The north tower had been burnt out in the 1880s, and about 1907 Barnard restored it as a library.[[cite:cb23-cadw-brynbras]] Its carved panelling of the late 1600s was brought in, said to be from Criccieth, and its stained glass of the 1890s shows Faith, Hope and Love.[[cite:cb23-cadw-brynbras2]]",
        "The second was Duncan Elliot Alves, an oil magnate from New Zealand, who owned the castle from 1920 to 1940.[[cite:cb23-cadw-brynbras]] His crest, a wheatsheaf, and his motto ‘DEO FAVENTE’, by God’s favour, appear in many places on the buildings.[[cite:cb23-cadw-brynbras]] He turned the stables across the road into a ballroom, and in 1921–2 built a new bridge to join the two parts of the site. It replaced the first bridge, which had fallen soon after it was finished in 1836.[[cite:cb23-cadw-brynbras2]]",
        "Alves also set a window on the staircase, made about 1920, with the arms of England, Ireland, Scotland and Wales as they were in the thirteenth century.[[cite:cb23-cadw-brynbras2]] On the arch over the Llanberis road he raised an iron beacon, topped by the crown of Richard II and decorated with heraldic dragons. It was made in 1925 by D. J. Williams and Son of Caernarfon.[[cite:cb23-cadw-brynbras]]",
        "## Lloyd George at Bryn Bras",
        "In the 1920s David Lloyd George was a frequent visitor to Bryn Bras.[[cite:cb23-cadw-brynbras]] He had grown up at Llanystumdwy, and he had been the member of Parliament for the Caernarfon Boroughs since April 1890.[[cite:pm-dlg-dwb,ic-lg-dwb]] The bedroom in the Flag Tower is said to have been his on his visits. It has the only Hopper fireplace still in its first, unpainted state.[[cite:cb23-cadw-brynbras2]]",
        "-> person-lloyd-george.html | David Lloyd George",
        "## A School and a Chapel",
        "During the Second World War the castle found a new use. From 1940 to 1946 the house was a school, and the library in the north tower served as a Catholic chapel.[[cite:cb23-cadw-brynbras]]",
        "## Bryn Bras Today",
        "In 1965 new owners bought the castle and restored much of its gardens and grounds.[[cite:cb23-cadw-brynbras]] It is listed at Grade II*, for its very fine interior and for the part it played in the growth of romantic building in the 1830s.[[cite:cb23-cadw-brynbras2]]",
        "Bryn Bras was never besieged and never held for a prince. Yet it shows how the castles of Wales lived on in the imagination. In an age of slate and new fortunes, a Bangor solicitor chose to live in a castle, and a great architect gave him one, in the hills of Is Gwyrfai below Eryri.",
        "## More to Read",
        "-> place-gwrych-castle.html | Gwrych Castle",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Ar ddarn tair-cornel o dir lle mae’r ffordd o Gwm-y-glo i Lanrug yn cwrdd â ffordd y mynydd o Lanrug i Lanberis saif castell na fwriadwyd erioed ar gyfer rhyfel.[[cite:cb23-cadw-brynbras]] Mae gan Gastell Bryn Bras dyrau crwn, bylchfuriau a drysau Normanaidd bwaog, ond fe’i codwyd rhwng 1830 a 1835 yn dŷ i ŵr bonheddig.[[cite:cb23-cadw-brynbras]] Perthyn i oes y llechi, pan oedd Thomas Hopper yn codi castell Normanaidd anferth y Penrhyn ar elw chwareli’r Penrhyn.[[cite:g76-cadw-penrhyncastle]] Bryn Bras yw ei gefnder llai, tynerach, ac un o dai gorau ei fath yng Nghymru.",
        "|| Codwyd | 1830–35, i Thomas Williams, cyfreithiwr o Fangor[[cite:cb23-cadw-brynbras]]",
        "|| Pensaer | Thomas Hopper bron yn sicr, ar gyfer yr ail gyfnod[[cite:cb23-cadw-brynbras]]",
        "|| Arddull | Neo-Normanaidd, rhestredig Gradd II*[[cite:cb23-cadw-brynbras2]]",
        "|| Plwyf | Llanrug, yn hen gwmwd Is Gwyrfai[[cite:cb23-lewis-llanrug]]",
        "## Plwyf Llanrug",
        "Disgrifiodd Samuel Lewis Lanrug yn 1849 fel plwyf 3½ milltir i’r dwyrain o Gaernarfon, ar y ffordd newydd i Gapel Curig. Afon Seiont oedd ei ffin i’r gogledd, a phlwyf Llanberis i’r dwyrain ac i’r de. Roedd ei 4,105 erw yn garegog a mynyddig, ac edrychai ei uchelfannau dros gadwyn yr Wyddfa a bae Caernarfon.[[cite:cb23-lewis-llanrug]] Ymhlith tai da’r plwyf enwodd Lewis ‘Brynbrâs Castle’, a nododd fod pentref Cwm-y-glo o’i fewn. Mae’r eglwys wedi’i chysegru i Sant Mihangel.[[cite:cb23-lewis-llanrug]]",
        "Gwlad y llechi oedd hon. Ysgrifennodd Lewis fod chwareli Llanrug yn rhoi llechen gochlyd neu frown, a bod y fwyaf ohonynt, Glyn Rhonwy, yn eiddo i’r Arglwydd Newborough. Arferai’r llechi fynd i lawr llynnoedd Llanberis mewn cychod, ac yna mewn certi i borthladd Caernarfon.[[cite:cb23-lewis-llanrug]]",
        "Ymhell cyn y castell, roedd fferm yma. Dengys cofnodion yr eglwys ffermdy mawr ar y safle yn 1751, ac mae prif ran y ffermdy hwnnw’n dal yn graidd i’r tŷ presennol.[[cite:cb23-cadw-brynbras]]",
        "## Hen Gwmwd Is Gwyrfai",
        "Yn nyddiau Lewis roedd Llanrug yng nghantref Isgorfai, hen gwmwd Is Gwyrfai.[[cite:cb23-lewis-llanrug]] Yn oes tywysogion Gwynedd tir brenhinol oedd hwn. Nododd J. E. Lloyd, o Record of Caernarvon, fod tenantiaid Is Gwyrfai yn rhannu yn y gwaith o gynnal maenor Dolbadarn.[[cite:cb23-lloyd1-arllechwedd]]",
        "Dolbadarn oedd castell y tywysogion ger llynnoedd Llanberis, â’i dŵr crwn mawr. Felly rhoddai ffermwyr y wlad hon eu llafur gynt i lys un o dywysogion Gwynedd. Castell i’w ddangos yw Bryn Bras, ond saif mewn gwlad lle bu cestyll Cymreig go iawn yn gwarchod.",
        "-> place-dolbadarn.html | Castell Dolbadarn",
        "## Thomas Williams yn Codi Castell",
        "Codwyd y castell i Thomas Williams, cyfreithiwr o Fangor, mewn dau gyfnod.[[cite:cb23-cadw-brynbras]] Y cyfnod cyntaf, o 1830 i 1832, oedd y bloc canol o dri bae, ag ystafelloedd gwasanaeth y tu ôl iddo. Ni ŵyr neb pwy a’i cynlluniodd.[[cite:cb23-cadw-brynbras]] Rhoddodd yr ail gyfnod, o 1832 i 1835, olwg castell canoloesol i’r tŷ. Ychwanegodd y tŵr crwn a elwir Tŵr y Faner, tyred grisiau sgwâr, y tŵr gogleddol siâp D a dwy iard wrth ymyl yr hen ffermdy.[[cite:cb23-cadw-brynbras]]",
        "Barn Cadw yw mai gwaith Thomas Hopper yw’r ail gyfnod hwn bron yn sicr, ac yntau ar yr union adeg honno’n gweithio ar Gastell Penrhyn.[[cite:cb23-cadw-brynbras]] Dengys y ddau gyfnod newid mewn chwaeth. Cynllun trefnus, cytbwys oedd y cyntaf. Roedd yr ail yn fwy beiddgar a darluniadwy, yn yr arddull neo-Romanésg a wnaeth Hopper yn eiddo iddo’i hun.[[cite:cb23-cadw-brynbras2]] Erbyn 1839, pan luniwyd map y degwm, safai’r castell, ei adeiladau allan a’i borthordai fwy neu lai fel y maent heddiw.[[cite:cb23-cadw-brynbras]]",
        "## Thomas Hopper",
        "Bu Thomas Hopper fyw o 1776 i 1856. Roedd yn Syrfëwr Sir Essex a bu’n gweithio i’r Tywysog Rhaglaw yn Carlton House. Mae ei waith yng Nghymru’n cynnwys Castell Penrhyn a Llys Llanofer.[[cite:cb14-cadw-margam]] Yn yr un blynyddoedd ag y codwyd Bryn Bras, o 1830 i 1835, roedd hefyd yn codi Castell Margam ym Morgannwg i Christopher Rice Mansel Talbot.[[cite:cb14-cadw-margam]]",
        "Y Penrhyn oedd ei waith mwyaf yng Nghymru. Yno, rhwng 1820 a 1837, cododd dŷ ar ffurf castell Normanaidd anferth i George Hay Dawkins-Pennant.[[cite:g76-cadw-penrhyncastle]] Mae Bryn Bras yn yr un arddull neo-Normanaidd, ond geilw Cadw ef yn llai llym ac yn fwy cartrefol na’r Penrhyn.[[cite:cb23-cadw-brynbras]]",
        "-> place-penrhyn.html | Castell Penrhyn",
        "-> place-margam-castle.html | Castell Margam",
        "## Castell Normanaidd o Lechen a Stwco",
        "Codwyd y castell yn bennaf o rwbel, wedi’i orchuddio â stwco ac eithrio ar Dŵr y Faner, lle mae’r gwaith cerrig garw i’w weld.[[cite:cb23-cadw-brynbras2]] Mae gan ffrynt yr ardd dri bwa llydan pen crwn ag addurn igam-ogam, a phedwar tyred main â bylchfuriau ar eu pennau.[[cite:cb23-cadw-brynbras]] Mae drws Normanaidd Hopper, o dair urdd, yn agor i gyntedd wedi’i gerfio â mowldinau eglwysi Normanaidd: cebl, igam-ogam a phig-aderyn. Mae ei le tân llechen bron yr un fath â’r un yn llyfrgell y Penrhyn.[[cite:cb23-cadw-brynbras]]",
        "Yn Nhŵr y Faner y mae’r rhan fwyaf o waith Hopper sydd wedi goroesi.[[cite:cb23-cadw-brynbras]] Mae pob prif ystafell ynddo’n gwbl gron. Mae’r ystafell groeso wedi’i hamgylchynu gan fwâu pen crwn ar bennau colofn cerfiedig, â phennau dynol cerfiedig bob ochr i’r drws, ac mae’r drws ei hun mewn mowldinau biled, igam-ogam, pelen-flodyn a chebl.[[cite:cb23-cadw-brynbras2]] Mae gan yr ystafell fwyta wreiddiol le tân llechen anferth gan Hopper.[[cite:cb23-cadw-brynbras]] Llechen, carreg fawr y wlad hon, a ddefnyddiwyd ar gyfer llefydd tân gorau’r tŷ.",
        "## Barnard ac Alves",
        "Bu farw Thomas Williams yn 1874, ac wedi hynny newidiodd Bryn Bras ddwylo’n aml.[[cite:cb23-cadw-brynbras]] Dau berchennog a wnaeth fwyaf i newid yr adeiladau. Y cyntaf oedd y Capten Frank Stewart Barnard, dyngarwr, a ddaliodd y castell o 1897 i 1917. Roedd y tŵr gogleddol wedi’i losgi’n wag yn yr 1880au, a thua 1907 adferodd Barnard ef yn llyfrgell.[[cite:cb23-cadw-brynbras]] Daethpwyd â’i baneli cerfiedig o ddiwedd yr 1600au i mewn, o Gricieth meddir, ac mae ei wydr lliw o’r 1890au yn dangos Ffydd, Gobaith a Chariad.[[cite:cb23-cadw-brynbras2]]",
        "Yr ail oedd Duncan Elliot Alves, dyn olew cyfoethog o Seland Newydd, a fu’n berchen ar y castell o 1920 i 1940.[[cite:cb23-cadw-brynbras]] Mae ei arfbais, ysgub o wenith, a’i arwyddair ‘DEO FAVENTE’, trwy ffafr Duw, i’w gweld mewn llawer man ar yr adeiladau.[[cite:cb23-cadw-brynbras]] Trodd y stablau dros y ffordd yn ystafell ddawns, ac yn 1921–2 cododd bont newydd i uno dwy ran y safle. Disodlodd y bont gyntaf, a oedd wedi syrthio’n fuan wedi’i gorffen yn 1836.[[cite:cb23-cadw-brynbras2]]",
        "Gosododd Alves hefyd ffenestr ar y grisiau, a wnaed tua 1920, ag arfbeisiau Lloegr, Iwerddon, yr Alban a Chymru fel yr oeddent yn y drydedd ganrif ar ddeg.[[cite:cb23-cadw-brynbras2]] Ar y bwa dros ffordd Llanberis cododd goelcerth haearn, â choron Rhisiart II ar ei phen a dreigiau herodrol yn ei haddurno. Fe’i gwnaed yn 1925 gan D. J. Williams a’i Fab o Gaernarfon.[[cite:cb23-cadw-brynbras]]",
        "## Lloyd George ym Mryn Bras",
        "Yn yr 1920au roedd David Lloyd George yn ymwelydd cyson â Bryn Bras.[[cite:cb23-cadw-brynbras]] Roedd wedi’i fagu yn Llanystumdwy, a bu’n aelod seneddol Bwrdeistrefi Caernarfon ers Ebrill 1890.[[cite:pm-dlg-dwb,ic-lg-dwb]] Dywedir mai ef a gysgai yn yr ystafell wely yn Nhŵr y Faner ar ei ymweliadau. Ynddi mae’r unig le tân gan Hopper sy’n dal yn ei gyflwr cyntaf heb ei beintio.[[cite:cb23-cadw-brynbras2]]",
        "-> person-lloyd-george.html | David Lloyd George",
        "## Ysgol a Chapel",
        "Yn ystod yr Ail Ryfel Byd cafodd y castell ddefnydd newydd. O 1940 i 1946 bu’r tŷ’n ysgol, a bu’r llyfrgell yn y tŵr gogleddol yn gapel Catholig.[[cite:cb23-cadw-brynbras]]",
        "## Bryn Bras Heddiw",
        "Yn 1965 prynodd perchnogion newydd y castell ac adfer llawer o’i erddi a’i diroedd.[[cite:cb23-cadw-brynbras]] Mae’n rhestredig Gradd II*, am ei du mewn gwych iawn ac am ei ran yn nhwf pensaernïaeth ramantaidd yr 1830au.[[cite:cb23-cadw-brynbras2]]",
        "Ni fu gwarchae erioed ar Fryn Bras, ac ni chafodd ei ddal erioed dros dywysog. Eto dengys sut y bu cestyll Cymru fyw yn y dychymyg. Mewn oes o lechi a ffortiynau newydd, dewisodd cyfreithiwr o Fangor fyw mewn castell, a rhoddodd pensaer mawr un iddo, ym mryniau Is Gwyrfai islaw Eryri.",
        "## Rhagor i’w Ddarllen",
        "-> place-gwrych-castle.html | Castell Gwrych",
        "-> castles.html | Cestyll Cymru",
    ],
)

LONG["bryn-castell"] = dict(
    en=[
        "Above the River Conwy, close to the old ferry of Tal-y-cafn, rises a large earthen mound. It is a motte, the mound of a medieval castle, and it is known as Bryn Castell.[[cite:cb23-cadw-bryncastell,cb23-pennant-talycafn]] Cadw writes that it was built to control the important crossing of the Conwy to the south.[[cite:cb23-cadw-bryncastell]] No chronicle names its builder. But the ground around it is rich in history: a Roman fort, a road over the mountains, the name of a king of Gwynedd, and the field of one of the proudest Welsh victories of the ninth century.",
        "|| Type | A motte, with no sign of a bailey[[cite:cb23-cadw-bryncastell]]",
        "|| Size | Just over 100 metres round and 4.5 metres high[[cite:cb23-cadw-bryncastell]]",
        "|| Guards | The crossing of the Conwy to the south[[cite:cb23-cadw-bryncastell]]",
        "|| Parish | Caerhun, in the old commote of Arllechwedd Isaf[[cite:cb23-cadw-bryncastell,cb23-lewis-caerhun]]",
        "## The Mound by the River",
        "The motte is a round mound just over 100 metres around its foot and 4.5 metres high. Its flat top measures 16 metres from north to south and 10 metres from east to west.[[cite:cb23-cadw-bryncastell]] Part of the east side has been taken away by stone robbing. There is no sign of a bailey, the outer yard that many mottes had.[[cite:cb23-cadw-bryncastell]]",
        "When the castle was built, its most important views ran in an arc to the south, from the east round to the south-west. That was the way to the river crossing it was meant to guard.[[cite:cb23-cadw-bryncastell]]",
        "## Pennant at Tal-y-cafn",
        "The traveller Thomas Pennant came this way on his tours of Wales. On the road from Conwy towards Caerhun he ‘passed by the ferry of Tal y Cafn’, and wrote: ‘At a small distance from it is a large artificial mount, called Bryn y Castell.’[[cite:cb23-pennant-talycafn]] He thought it was probably a watch-tower belonging to Conovium, the Roman fort close by, ‘judiciously placed in a very contracted part of the vale, to observe the approach of an enemy from this side’.[[cite:cb23-pennant-talycafn]]",
        "Cadw today counts the mound as a medieval castle rather than a Roman work. Yet Pennant and Cadw saw the same purpose in it: to watch the narrow valley and the crossing of the river.[[cite:cb23-cadw-bryncastell,cb23-pennant-talycafn]]",
        "Pennant went on to climb Pen Caer Helen above Llanbedr, a British hillfort walled with stone, and came back over the river ‘in the good ferry at Tal y Cafn’.[[cite:cb23-pennant-talycafn]]",
        "## Canovium and the Roman Road",
        "The Romans had seen the value of this crossing long before. J. E. Lloyd wrote that their fort at Caerhun ‘protected the passage of the Conway’, and so took its name, Conovium, from the river.[[cite:cb23-lloyd1-caerhun]] It stood on a ridge above the river, the last fort in the chain along the coast road from Chester before Caernarfon. It was held, with some breaks, from the campaign of Agricola in AD 77 or 78 into the fourth century.[[cite:g28-coflein-canovium]]",
        "Samuel Lewis described the Roman station as a square of 260 feet a side, on rising ground north of the church, about 167 yards from the river. Coins, lamps, vases and bricks had been found there, one brick stamped ‘Leg. X’, and in 1801 a house of five rooms was uncovered.[[cite:cb23-lewis-caerhun]] Pennant too saw Roman bricks there, and the remains of a hypocaust, the Roman under-floor heating.[[cite:cb23-pennant-talycafn]]",
        "From Caerhun the Roman road to Segontium, at Caernarfon, climbed west into the mountains. Lloyd wrote that the fort stood in an amphitheatre of some of the loftiest mountains of Eryri, and that the road threaded them by the pass of Bwlch y Ddeufaen. It rose to nearly 1,400 feet, and its raised causeway could still be easily traced.[[cite:cb23-lloyd1-caerhun]]",
        "-> place-segontium.html | Segontium",
        "## The Name of Rhun",
        "The parish takes its name from that fort, Caerhun. Lloyd held that the name comes from the personal name Rhun, and not, as Camden and Edward Lhuyd had thought, from ‘Caer hen’, the old fort.[[cite:cb23-lloyd1-caerhun]] Lewis recorded the old account that it was named after Rhun, who in AD 560 followed his father Maelgwn as ruler of North Wales and fought a long war with the Saxons.[[cite:cb23-lewis-caerhun]]",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd",
        "## Vengeance for Rhodri",
        "Close by, on the road from Conwy, lay the field of a great Welsh victory. The Annales Cambriae record that in 877 ‘Rhodri and his son Gwriad’ were killed by the Saxons.[[cite:ki-ac]] A few years later the Saxons came again. Lloyd wrote that in 881 a raid on Eryri led by Æthelred was stopped by Rhodri’s son Anarawd at the mouth of the Conwy. The victory of Cymryd, ‘the day of divine vengeance for Rhodri’, was won with great slaughter of the enemy.[[cite:f8c-lloyd1-881]]",
        "The Annales Cambriae, under the year 880, put it in a few proud words: ‘The battle of Conwy. Vengeance for Rhodri at God’s hand.’[[cite:ki-ac]] Pennant passed near Cymryd, ‘a place noted for a bloody battle in 880, between Anarawd prince of Wales, and the Saxons’. The Britons won and drove the invaders back, and Anarawd called the battle Dial Rhodri, the revenge of Rhodri, for his father had been slain by the Saxons.[[cite:cb23-pennant-talycafn]]",
        "Anarawd later made his peace with Alfred of Wessex, and paid him a formal visit at his court. Lloyd called it ‘the first of the kind on record paid by a Welsh to an English king’, and Alfred received him as befitted his rank and treated him with marked generosity.[[cite:f8c-lloyd1-881]] Anarawd died in 916; the Annales, under the year 915, name him ‘king of the Britons’.[[cite:ki-ac]]",
        "-> event-revenge-for-rhodri.html | Vengeance for Rhodri",
        "-> person-anarawd.html | Anarawd ap Rhodri",
        "-> person-rhodri-mawr.html | Rhodri Mawr",
        "## Arllechwedd and the Conwy",
        "In the age of the princes, Caerhun lay in the cantref of Arllechwedd in Gwynedd. Lloyd explained that the name means a rugged, stony land of slopes. Its two strips of good low ground, one along the sea and one along the Conwy, were the commotes of Arllechwedd Uchaf and Arllechwedd Isaf.[[cite:cb23-lloyd1-arllechwedd]] The Conwy was the eastern limit of the cantref, and Lewis still placed Caerhun in the hundred of Llechwedd Isaf.[[cite:cb23-lloyd1-arllechwedd,cb23-lewis-caerhun]]",
        "The royal court of Arllechwedd was at Aber, a favourite home of the later rulers of Gwynedd.[[cite:cb23-lloyd1-arllechwedd]] So a mound guarding the crossing at Tal-y-cafn stood on the river that marked the eastern edge of the cantref. The Church had little foothold in Arllechwedd until 1186, when the Cistercian abbey of Aberconwy was founded.[[cite:cb23-lloyd1-arllechwedd]]",
        "## King John Comes to the Conwy",
        "The threat from the east was real. In 1211 King John, baffled in his first push into Gwynedd, came back in July. He set out from Oswestry and made fast for the mouth of the Conwy, ‘driving Llywelyn before him into the wilds of Arllechwedd’.[[cite:cb23-lloyd-1211]] At Aber he humbled the bishop of Bangor, whose city his troops burned.[[cite:cb23-lloyd-1211]] The valley of the Conwy was the road into the heart of Gwynedd, and its crossings mattered to every prince who held it.",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## The River and the Tide",
        "Lewis noted that the tide runs up the Conwy three miles above Caerhun, so that at spring tides ships of 100 tons could come up so far.[[cite:cb23-lewis-caerhun]] The parish church of St Mary stands in the grounds of Caerhun Hall, close to the site of the Roman fort.[[cite:cb23-lewis-caerhun]] The river that carried ships so far inland was also a barrier, and Tal-y-cafn was one of the places where it could be crossed.[[cite:cb23-pennant-talycafn,cb23-cadw-bryncastell]]",
        "## Bryn Castell Today",
        "Bryn Castell is a scheduled ancient monument, protected by Cadw.[[cite:cb23-cadw-bryncastell]] It has no written story of its own. But it stands where the valley narrows, near the fort the Romans built to guard the same river, in the parish that bears Rhun’s name, and close to the place where Anarawd avenged his father. Whoever raised the mound understood, as the Romans had, how much this crossing of the Conwy mattered.",
        "## More to Read",
        "-> place-conwy.html | Conwy",
        "-> place-deganwy.html | Deganwy",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Uwchben afon Conwy, yn agos i hen fferi Tal-y-cafn, mae twmpath pridd mawr. Mwnt ydyw, twmpath castell canoloesol, ac fe’i gelwir yn Fryn Castell.[[cite:cb23-cadw-bryncastell,cb23-pennant-talycafn]] Ysgrifenna Cadw iddo gael ei godi i reoli’r groesfan bwysig dros afon Conwy i’r de.[[cite:cb23-cadw-bryncastell]] Nid oes cronicl yn enwi’r sawl a’i cododd. Ond mae’r tir o’i gwmpas yn llawn hanes: caer Rufeinig, ffordd dros y mynyddoedd, enw un o frenhinoedd Gwynedd, a maes un o fuddugoliaethau balchaf y Cymry yn y nawfed ganrif.",
        "|| Math | Mwnt, heb ôl beili[[cite:cb23-cadw-bryncastell]]",
        "|| Maint | Ychydig dros 100 metr o’i gwmpas a 4.5 metr o uchder[[cite:cb23-cadw-bryncastell]]",
        "|| Gwarchod | Y groesfan dros afon Conwy i’r de[[cite:cb23-cadw-bryncastell]]",
        "|| Plwyf | Caerhun, yn hen gwmwd Arllechwedd Isaf[[cite:cb23-cadw-bryncastell,cb23-lewis-caerhun]]",
        "## Y Twmpath wrth yr Afon",
        "Twmpath crwn yw’r mwnt, ychydig dros 100 metr o amgylch ei droed a 4.5 metr o uchder. Mae ei gopa gwastad yn mesur 16 metr o’r gogledd i’r de a 10 metr o’r dwyrain i’r gorllewin.[[cite:cb23-cadw-bryncastell]] Aed â rhan o’r ochr ddwyreiniol gan bobl yn dwyn cerrig. Nid oes ôl beili, yr iard allanol a oedd gan lawer o fwntiau.[[cite:cb23-cadw-bryncastell]]",
        "Pan godwyd y castell, rhedai ei olygfeydd pwysicaf mewn bwa tua’r de, o’r dwyrain hyd y de-orllewin. Dyna’r ffordd at y groesfan dros yr afon y bwriadwyd iddo’i gwarchod.[[cite:cb23-cadw-bryncastell]]",
        "## Pennant yn Nhal-y-cafn",
        "Daeth y teithiwr Thomas Pennant y ffordd hon ar ei deithiau yng Nghymru. Ar y ffordd o Gonwy tua Chaerhun ‘aeth heibio i fferi Tal y Cafn’, ac ysgrifennodd: ‘Ychydig bellter oddi wrthi mae twmpath mawr o waith dyn, a elwir Bryn y Castell.’[[cite:cb23-pennant-talycafn]] Tybiai mai gwylfa yn perthyn i Conovium, y gaer Rufeinig gerllaw, ydoedd fwy na thebyg, ‘wedi’i gosod yn ddoeth mewn rhan gul iawn o’r dyffryn, i wylio dyfodiad gelyn o’r ochr hon’.[[cite:cb23-pennant-talycafn]]",
        "Heddiw mae Cadw’n cyfrif y twmpath yn gastell canoloesol yn hytrach nag yn waith Rhufeinig. Eto gwelodd Pennant a Cadw yr un pwrpas ynddo: gwylio’r dyffryn cul a’r groesfan dros yr afon.[[cite:cb23-cadw-bryncastell,cb23-pennant-talycafn]]",
        "Aeth Pennant ymlaen i ddringo Pen Caer Helen uwchben Llanbedr, bryngaer Frythonig â muriau cerrig, a dychwelodd dros yr afon ‘yn y fferi dda yn Nhal y Cafn’.[[cite:cb23-pennant-talycafn]]",
        "## Canovium a’r Ffordd Rufeinig",
        "Roedd y Rhufeiniaid wedi gweld gwerth y groesfan hon ymhell cynt. Ysgrifennodd J. E. Lloyd fod eu caer yng Nghaerhun ‘yn gwarchod y fynedfa dros afon Conwy’, ac felly iddi gael ei henw, Conovium, oddi wrth yr afon.[[cite:cb23-lloyd1-caerhun]] Safai ar grib uwchben yr afon, y gaer olaf yn y gadwyn ar hyd ffordd yr arfordir o Gaer cyn Caernarfon. Fe’i daliwyd, gyda rhai bylchau, o ymgyrch Agricola yn 77 neu 78 OC hyd y bedwaredd ganrif.[[cite:g28-coflein-canovium]]",
        "Disgrifiodd Samuel Lewis yr orsaf Rufeinig fel sgwâr 260 troedfedd bob ochr, ar dir yn codi i’r gogledd o’r eglwys, tua 167 llath o’r afon. Cafwyd yno ddarnau arian, lampau, llestri a phriddfeini, un ohonynt â’r stamp ‘Leg. X’, ac yn 1801 daethpwyd o hyd i dŷ o bum ystafell.[[cite:cb23-lewis-caerhun]] Gwelodd Pennant hefyd briddfeini Rhufeinig yno, ac olion hypocawst, y gwres dan y llawr Rhufeinig.[[cite:cb23-pennant-talycafn]]",
        "O Gaerhun dringai’r ffordd Rufeinig i Segontium, yng Nghaernarfon, tua’r gorllewin i’r mynyddoedd. Ysgrifennodd Lloyd fod y gaer yn sefyll mewn amffitheatr o rai o fynyddoedd uchaf Eryri, a bod y ffordd yn eu tramwyo trwy fwlch Bwlch y Ddeufaen. Codai i bron 1,400 troedfedd, a gellid dilyn ei sarn uchel yn rhwydd o hyd.[[cite:cb23-lloyd1-caerhun]]",
        "-> place-segontium.html | Segontium",
        "## Enw Rhun",
        "Mae’r plwyf yn cael ei enw o’r gaer honno, Caerhun. Daliai Lloyd fod yr enw’n dod o’r enw personol Rhun, ac nid, fel y tybiodd Camden ac Edward Lhuyd, o ‘Gaer hen’.[[cite:cb23-lloyd1-caerhun]] Cofnododd Lewis yr hen hanes iddi gael ei henwi ar ôl Rhun, a ddilynodd ei dad Maelgwn yn 560 OC yn rheolwr Gogledd Cymru ac a ymladdodd ryfel hir â’r Saeson.[[cite:cb23-lewis-caerhun]]",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd",
        "## Dial Rhodri",
        "Gerllaw, ar y ffordd o Gonwy, roedd maes un o fuddugoliaethau mawr y Cymry. Cofnoda Annales Cambriae i ‘Rodri a’i fab Gwriad’ gael eu lladd gan y Saeson yn 877.[[cite:ki-ac]] Ychydig flynyddoedd yn ddiweddarach daeth y Saeson eto. Ysgrifennodd Lloyd i gyrch ar Eryri dan arweiniad Æthelred yn 881 gael ei atal gan fab Rhodri, Anarawd, wrth aber afon Conwy. Enillwyd buddugoliaeth Cymryd, ‘dydd dial dwyfol am Rodri’, gyda lladdfa fawr ar y gelyn.[[cite:f8c-lloyd1-881]]",
        "Mae Annales Cambriae, dan y flwyddyn 880, yn ei ddweud mewn ychydig eiriau balch: ‘Brwydr Conwy. Dial am Rodri trwy law Duw.’[[cite:ki-ac]] Aeth Pennant heibio i Gymryd, ‘lle sy’n enwog am frwydr waedlyd yn 880, rhwng Anarawd tywysog Cymru a’r Saeson’. Y Brythoniaid a enillodd gan yrru’r goresgynwyr yn ôl, a galwodd Anarawd y frwydr yn Dial Rhodri, am fod ei dad wedi’i ladd gan y Saeson.[[cite:cb23-pennant-talycafn]]",
        "Yn ddiweddarach gwnaeth Anarawd heddwch ag Alffred o Wessex, a thalu ymweliad ffurfiol ag ef yn ei lys. Galwodd Lloyd hwn ‘y cyntaf o’i fath ar gof a chadw gan frenin Cymreig at frenin Seisnig’, a derbyniodd Alffred ef fel y gweddai i’w safle a’i drin â haelioni amlwg.[[cite:f8c-lloyd1-881]] Bu farw Anarawd yn 916; mae’r Annales, dan y flwyddyn 915, yn ei alw’n ‘frenin y Brythoniaid’.[[cite:ki-ac]]",
        "-> event-revenge-for-rhodri.html | Dial Rhodri",
        "-> person-anarawd.html | Anarawd ap Rhodri",
        "-> person-rhodri-mawr.html | Rhodri Mawr",
        "## Arllechwedd ac Afon Conwy",
        "Yn oes y tywysogion roedd Caerhun yng nghantref Arllechwedd yng Ngwynedd. Esboniodd Lloyd fod yr enw’n golygu gwlad arw, garegog o lethrau. Ei dwy lain o dir isel da, un ar hyd y môr ac un ar hyd afon Conwy, oedd cymydau Arllechwedd Uchaf ac Arllechwedd Isaf.[[cite:cb23-lloyd1-arllechwedd]] Afon Conwy oedd ffin ddwyreiniol y cantref, a gosodai Lewis Gaerhun o hyd yng nghantref Llechwedd Isaf.[[cite:cb23-lloyd1-arllechwedd,cb23-lewis-caerhun]]",
        "Yn Aber roedd llys brenhinol Arllechwedd, hoff gartref rheolwyr diweddarach Gwynedd.[[cite:cb23-lloyd1-arllechwedd]] Felly safai twmpath a warchodai’r groesfan yn Nhal-y-cafn ar yr afon a nodai ymyl ddwyreiniol y cantref. Ychydig o afael a oedd gan yr Eglwys yn Arllechwedd hyd 1186, pan sefydlwyd abaty Sistersaidd Aberconwy.[[cite:cb23-lloyd1-arllechwedd]]",
        "## Y Brenin John yn Dod at Afon Conwy",
        "Roedd y bygythiad o’r dwyrain yn real. Yn 1211 daeth y Brenin John yn ôl ym mis Gorffennaf, wedi’i rwystro yn ei gyrch cyntaf i Wynedd. Cychwynnodd o Groesoswallt a brysio am aber afon Conwy, ‘gan yrru Llywelyn o’i flaen i ddiffeithwch Arllechwedd’.[[cite:cb23-lloyd-1211]] Yn Aber darostyngodd esgob Bangor, a llosgodd ei filwyr ei ddinas.[[cite:cb23-lloyd-1211]] Dyffryn Conwy oedd y ffordd i galon Gwynedd, ac roedd ei groesfannau’n bwysig i bob tywysog a’i daliai.",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "## Yr Afon a’r Llanw",
        "Nododd Lewis fod y llanw’n rhedeg i fyny afon Conwy dair milltir uwchlaw Caerhun, fel y gallai llongau 100 tunnell ddod i fyny cyn belled â hynny ar lanw mawr.[[cite:cb23-lewis-caerhun]] Saif eglwys y plwyf, eglwys y Santes Fair, yn nhir Neuadd Caerhun, yn agos i safle’r gaer Rufeinig.[[cite:cb23-lewis-caerhun]] Roedd yr afon a gariai longau mor bell i’r tir hefyd yn rhwystr, ac roedd Tal-y-cafn yn un o’r mannau lle gellid ei chroesi.[[cite:cb23-pennant-talycafn,cb23-cadw-bryncastell]]",
        "## Bryn Castell Heddiw",
        "Mae Bryn Castell yn heneb gofrestredig, wedi’i gwarchod gan Cadw.[[cite:cb23-cadw-bryncastell]] Nid oes iddo hanes ysgrifenedig ei hun. Ond saif lle mae’r dyffryn yn culhau, ger y gaer a gododd y Rhufeiniaid i warchod yr un afon, yn y plwyf sy’n dwyn enw Rhun, ac yn agos i’r fan lle dialodd Anarawd am ei dad. Pwy bynnag a gododd y twmpath, deallai, fel y Rhufeiniaid o’i flaen, mor bwysig oedd y groesfan hon dros afon Conwy.",
        "## Rhagor i’w Ddarllen",
        "-> place-conwy.html | Conwy",
        "-> place-deganwy.html | Deganwy",
        "-> castles.html | Cestyll Cymru",
    ],
)

PLACES = [
    ("llandaff-bishops-palace", "Bishop's Palace, Llandaff", "Llys yr Esgob, Llandaf", "medieval", 51.49461, -3.21758, "late 13th century", "castle", "",
     "The ruined fortified palace of the bishops of Llandaff beside the cathedral green, its gatehouse still standing, wrecked in Owain Glyndŵr’s rising.",
     "Adfail llys caerog esgobion Llandaf wrth ymyl lawnt yr eglwys gadeiriol, a’i borthdy’n dal i sefyll, a ddifrodwyd yng ngwrthryfel Owain Glyndŵr."),
    ("blaenllyfni-castle", "Blaenllyfni Castle", "Castell Blaenllyfni", "medieval", 51.89797, -3.24408, "by 1208", "castle", "",
     "The overgrown ruin of the stone castle that guarded the lordship of Blaenllyfni near Llangorse Lake, held by the Marcher lords and taken and razed in 1233 by Richard Marshal and Owain ap Gruffudd, allies of Llywelyn ab Iorwerth.",
     "Adfail tyfiannol y castell carreg a warchodai arglwyddiaeth Blaenllyfni ger Llyn Syfaddan, a ddaliwyd gan arglwyddi’r Mers ac a gipiwyd ac a chwalwyd yn 1233 gan Risiart Marsial ac Owain ap Gruffudd, cynghreiriaid Llywelyn ab Iorwerth."),
    ("bleddfa-castle", "Bleddfa Castle", "Castell Bleddfa", "medieval", 52.30716, -3.16222, "1195", "castle", "",
     "A castle mound beside the village of Bleddfa in old Maelienydd, first named in 1195 and taken by Llywelyn ap Gruffudd in 1262.",
     "Twmpath castell ger pentref Bleddfa yn hen Faelienydd, a enwir gyntaf yn 1195 ac a gipiwyd gan Lywelyn ap Gruffudd yn 1262."),
    ("bron-felin-motte", "Bron Felin Motte", "Mwnt Bron Felin", "medieval", 52.51085, -3.39793, "", "castle", "",
     "A castle mound on a shelf above the Severn near Llandinam, in the old Welsh land of Arwystli.",
     "Twmpath castell ar silff uwchben Hafren ger Llandinam, yn hen wlad Gymreig Arwystli."),
    ("bryn-amlwg-castle", "Bryn Amlwg Castle", "Castell Bryn Amlwg", "medieval", 52.453, -3.22659, "", "castle", "",
     "The ruins of a small castle high in the hills at the southern edge of Ceri, beside the old boundary of the lordship of Clun.",
     "Adfeilion castell bach yn uchel yn y bryniau ar ymyl ddeheuol Ceri, wrth hen ffin arglwyddiaeth Colunwy."),
    ("bryn-bras-castle", "Bryn Bras Castle", "Castell Bryn Bras", "industrial", 53.1404, -4.17896, "1830s", "castle", "",
     "A neo-Norman castle-house at Llanrug, built in 1830–35 for a Bangor solicitor, almost certainly with the help of Thomas Hopper of Penrhyn Castle.",
     "Plasty ar ddull castell neo-Normanaidd yn Llanrug, a godwyd yn 1830–35 i gyfreithiwr o Fangor, bron yn sicr gyda chymorth Thomas Hopper, pensaer Castell Penrhyn."),
    ("bryn-castell", "Bryn Castell, Tal-y-cafn", "Bryn Castell, Tal-y-cafn", "medieval", 53.23029, -3.82119, "", "castle", "",
     "A medieval castle mound above the Conwy crossing at Tal-y-cafn, near the Roman fort of Canovium and the field of Vengeance for Rhodri.",
     "Twmpath castell canoloesol uwchben croesfan afon Conwy yn Nhal-y-cafn, ger caer Rufeinig Canovium a maes Dial Rhodri."),
]

PHOTOS = {
    "llandaff-bishops-palace": ("Bishop's Palace, Llandaff 2011 5.jpg", "The gatehouse of the Bishop's Palace, Llandaff",
                                "Porthdy Llys yr Esgob, Llandaf", "Mike Peel, CC BY-SA 4.0"),
    "blaenllyfni-castle": ("Part of the remains of Blaenllyfni Castle 3480079 f5566f1b.jpg", "Part of the remains of Blaenllyfni Castle",
                           "Rhan o olion Castell Blaenllyfni", "Jeremy Bolwell, CC BY-SA 2.0"),
    "bleddfa-castle": ("Bleddfa Church - geograph.org.uk - 867347.jpg", "The church of St Mary at Bleddfa, near the castle mound",
                       "Eglwys y Santes Fair ym Mleddfa, ger twmpath y castell", "Whatlep, CC BY-SA 2.0"),
    "bron-felin-motte": ("Motte at Bronfelin, near Newtown - geograph.org.uk - 1384825.jpg", "The motte at Bron Felin",
                         "Y mwnt ym Mron Felin", "Eirian Evans, CC BY-SA 2.0"),
    "bryn-amlwg-castle": ("Bryn Amlwyg Castle.jpg", "The ruins of Bryn Amlwg Castle on their rise",
                          "Adfeilion Castell Bryn Amlwg ar eu codiad tir", "Richard Greenwood, CC BY-SA 2.0"),
    "bryn-bras-castle": ("The front of Castell Bryn Bras - geograph.org.uk - 321216.jpg", "The front of Castell Bryn Bras",
                         "Blaen Castell Bryn Bras", "Eric Jones, CC BY-SA 2.0"),
    "bryn-castell": ("Tal y Cafn at low tide 1 - geograph.org.uk - 1273781.jpg", "The River Conwy at Tal-y-cafn at low tide",
                     "Afon Conwy yn Nhal-y-cafn ar drai", "Jonathan Wilkins, CC BY-SA 2.0"),
}
