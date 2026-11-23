"""Five-minute top-ups, batch b1b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LIME = ("The Eisteddfod Archive (LIME), Llangollen International Eisteddfod", "Archif yr Eisteddfod (LIME), Eisteddfod Ryngwladol Llangollen")

# ---------------------------------------------------------------- sources
_c("f1b-lewis-llangollen", ("Samuel Lewis, 1849", "Samuel Lewis, 1849"), "A Topographical Dictionary of Wales: Llangollen", _LEWIS,
   ("A charter of Edward I to Roger Mortimer, 16 July 1284, gave the manor a Sunday market and two three-day fairs; in 1390 Castell Dinas Brân was the home of Myfanwy Fychan, of the line of Tudur Trefor, praised in an ode still extant by her poet suitor Einion Lygliw; it was fought over in Glyndŵr’s time and Leland found it ruinous; the ruins fill the summit, 190 by 140 ft, the hill 1,045 ft high, the easiest side cut off by a rock-cut trench; the bridge of 1345 has five pointed arches, the largest 25 ft, the two smallest in the centre, on triangular piers on slippery rock; the town lies on the Shrewsbury–Holyhead road, diverted near Chirk along the mountainside, and visitors stay in summer; the Vale has more variety than probably any other valley in Wales; Mr Turner’s power-loom cotton factory, later flannel, and two other flannel factories employing about 130, 80 and 12; lime-works, coal and ironstone, 26 tons of lead ore in 1846; Saturday corn market and five fairs; St Collen’s church with carved oak roof and east window by Eginton, English service only on the second Sunday of the month; sixteen Sunday schools; Pontfadog church begun June 1845 with 322 free sittings; the churchyard view of town, bridge and Dinas Brân.",
    "Siarter gan Edward I i Roger Mortimer, 16 Gorffennaf 1284, yn rhoi marchnad ar y Sul a dwy ffair dridiau; yn 1390 Castell Dinas Brân oedd cartref Myfanwy Fychan, o linach Tudur Trefor, a folwyd mewn awdl sy’n dal ar glawr gan ei bardd o gariad, Einion Lygliw; ymladdwyd amdano yn amser Glyndŵr a chafodd Leland ef yn adfail; mae’r adfeilion yn llenwi’r copa, 190 wrth 140 tr, y bryn 1,045 tr; ffos wedi’i thorri yn y graig; pont 1345 â phum bwa pigfain, y mwyaf yn 25 tr; y dref ar ffordd Amwythig–Caergybi; tair ffatri wlanen; gwaith calch a mwyn plwm; eglwys Sant Collen â tho derw cerfiedig a ffenestr gan Eginton, gwasanaeth Saesneg ar ail Sul y mis yn unig; eglwys Pontfadog, Mehefin 1845, 322 o seddau rhydd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp36-47")

_c("f1b-bbc-final", ("BBC Sport", "BBC Sport"), "Bradford 0–5 Swansea (24 February 2013)", ("BBC Sport", "BBC Sport"),
   ("Match report: Wembley awash with the claret and amber of Bradford; Dyer scored after Duke pushed out Michu’s shot; Pablo Hernández played in Michu, who used Carl McHugh as a shield and passed the ball through his legs past Duke; Dyer scored two minutes after the restart after a one-two with Wayne Routledge, and Laudrup punched the air; Duke was sent off for tripping De Guzmán, who scored the penalty past substitute Jon McLaughlin and added a fifth in stoppage time; Bradford’s supporters rose to acclaim their team; Ashley Williams, captain on the day, and club captain Garry Monk lifted the trophy.",
    "Adroddiad y gêm: Wembley’n llawn lliwiau Bradford; Dyer yn sgorio wedi i Duke wthio ergyd Michu allan; Hernández yn rhyddhau Michu, a sgoriodd rhwng coesau amddiffynnwr; Dyer yn sgorio eto wedi’r egwyl; Duke yn cael ei anfon o’r maes a De Guzmán yn sgorio o’r smotyn ac eto yn yr amser ychwanegol; cefnogwyr Bradford yn cymeradwyo eu tîm; Ashley Williams a Garry Monk yn codi’r cwpan."),
   "https://www.bbc.co.uk/sport/football/21489673")

_c("f1b-swanscity-parade", ("Swansea City AFC", "Clwb Pêl-droed Dinas Abertawe"), "Swans’ Victory Parade (27 February 2013)", ("Swansea City AFC", "Clwb Pêl-droed Dinas Abertawe"),
   ("The parade started from the Dragon Hotel and made its way to the Guildhall, with the Jack Army lining the streets; Swansea Council held a civic reception for the squad at the Guildhall; the club thanked the Jack Army for a fantastic turnout.",
    "Dechreuodd yr orymdaith o Westy’r Ddraig a theithio i Neuadd y Ddinas, gyda’r Jacks ar hyd y strydoedd; cynhaliodd y cyngor dderbyniad dinesig i’r garfan; diolchodd y clwb i’r cefnogwyr."),
   "https://www.swanseacity.com/news/swans-victory-parade")

_c("f1b-swans100", ("Swans 100", "Swans 100"), "A history of the club", ("Swansea City centenary history", "Hanes canmlwyddiant Dinas Abertawe"),
   ("The Swans won the Third Division (South) in 1925; in 1925–26 they reached the FA Cup semi-final, beating Arsenal 2–1 at the Vetch, before losing to Bolton at White Hart Lane; Ivor Allchurch, a local lad, ushered in a golden age, with three pairs of brothers in one season (the Beeches, the Allchurches and the Joneses); in 1961 the Welsh Cup made Swansea the first Welsh club in any European competition, losing to Motor Jena; in the Cup Winners’ Cup they beat Braga and then Sliema Wanderers 12–0, the club’s record competitive win, before Paris St Germain; Prince Rainier of Monaco was the first royal head of state to visit the Vetch; Welsh Cups in 1989 and 1991.",
    "Enillodd yr Elyrch y Drydedd Adran (De) yn 1925; yn 1925–26 cyrhaeddon nhw rownd gynderfynol Cwpan FA, gan guro Arsenal 2–1; Ivor Allchurch a’r oes aur; yn 1961 y clwb Cymreig cyntaf mewn cystadleuaeth Ewropeaidd; 12–0 yn erbyn Sliema Wanderers; y Tywysog Rainier ar y Vetch; Cwpan Cymru 1989 a 1991."),
   "https://swans100.com/history/a-history-of-the-club/")

_c("f1b-lewis-llanfihangel", ("Samuel Lewis, 1849", "Samuel Lewis, 1849"), "A Topographical Dictionary of Wales: Llanvihangel (Llan-fihangel-yn-Ngwynfa)", _LEWIS,
   ("Named from its church of St Michael and from Gwynfa, a district of ancient Powys; more commonly called Llanvihangel-y-Gwynt, St Michael’s the Windy, from its bleak surface; twelve townships, about 10,000 acres; views of Hirnant and the Llanwddyn river; peat the chief fuel; Llwydiarth Hall, once a seat of ancestors of Sir W. W. Wynn, rebuilt as a farmhouse; fairs on 9 May, 21 July and the last Friday of October; the church on a lofty summit, 70 by 22 ft, about 260 sittings, the Llwydiarth pew with a canopy bearing the family arms; chapels of Independents, Calvinistic Methodists and Wesleyans and five Sunday schools; the Roman road from Caersws to Chester passed through the parish.",
    "Wedi’i enwi ar ôl eglwys Sant Mihangel a Gwynfa, ardal ym Mhowys gynt; a elwir yn amlach Llanfihangel-y-Gwynt am fod y tir mor llwm; deuddeg trefgordd, tua 10,000 erw; mawn yn brif danwydd; Neuadd Llwydiarth wedi’i hailgodi’n ffermdy; tair ffair; yr eglwys ar gopa uchel, 70 wrth 22 tr, tua 260 o seddau, sedd Llwydiarth â chanopi ac arfbeisiau; capeli’r Annibynwyr, y Methodistiaid Calfinaidd a’r Wesleaid a phum ysgol Sul; y ffordd Rufeinig o Gaersws i Gaer."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp129-147")

_c("f1b-dwb-vaughan", ("DWB", "Y Bywgraffiadur"), "VAUGHAN family of Llwydiarth, Montgomeryshire", _DWB,
   ("Celynin’s first wife Gwladus was heir of Llwydiarth and descended on both sides from the princes of Powys; Gruffudd, his great-great-grandson, was an adherent of Owain Glyndŵr; Llwydiarth passed through Eleanor, daughter of Sir Robert Vaughan, and her daughter to Edward Vaughan of Glan-llyn, sheriff in 1688 and long a Member of Parliament for the county, and through his daughter Anne to Sir Watkin Williams Wynn, 3rd baronet, of Wynnstay; thirty armorial shields were on the Vaughan pew in the church of Llanfihangel-yng-Ngwynfa, later moved to the Wynnstay chapel.",
    "Roedd Gwladus, gwraig gyntaf Celynin, yn aeres Llwydiarth ac yn disgyn o dywysogion Powys; roedd Gruffudd, gor-or-ŵyr iddo, yn un o ddilynwyr Owain Glyndŵr; aeth Llwydiarth drwy Eleanor a’i merch i Edward Vaughan o Lanllyn, aelod seneddol y sir am flynyddoedd, a thrwy Anne ei ferch i Syr Watkin Williams Wynn o Wynnstay; roedd deg ar hugain o arfbeisiau ar sedd y teulu yn eglwys Llanfihangel-yng-Ngwynfa, a symudwyd wedyn i gapel Wynnstay."),
   "https://biography.wales/article/s-VAUG-LLW-1325")

_c("f1b-dwb-johnhughes", ("DWB", "Y Bywgraffiadur"), "HUGHES, JOHN (1775 - 1854), Calvinistic Methodist minister, author, and hymn-writer", _DWB,
   ("Born at Penyfigin, Llanfihangel-yng-Ngwynfa, 22 February 1775; a weaver; after hearing Thomas Jones of Llanwnnog and joining the society at Penllys he became a teacher in Thomas Charles’s circulating schools; he lodged at Dolwar Fach and corresponded with Ann Griffiths from 1800 to 1805; began preaching 1802, ordained at Bala 1814, lived at Pontrobert chapel house; in 1805 married Ruth Evans, maid at Dolwar, and they saved Ann Griffiths’s hymns and letters for the nation; his memoir of her appeared in Y Traethodydd in 1846 and as a book in 1854; he died 3 August 1854 and was buried at Pontrobert.",
    "Ganed ym Mhenyfigin, Llanfihangel-yng-Ngwynfa, 22 Chwefror 1775; gwehydd; athro yn ysgolion cylchynol Thomas Charles; bu’n lletya yn Nolwar Fach ac yn gohebu ag Ann Griffiths o 1800 hyd 1805; dechreuodd bregethu yn 1802, ordeiniwyd yn y Bala yn 1814, ac aeth i fyw i dŷ capel Pontrobert; priododd Ruth Evans, morwyn Dolwar, yn 1805, ac achubodd y ddau emynau a llythyrau Ann i’r genedl; cofiant iddi yn Y Traethodydd, 1846, ac yn llyfr yn 1854; bu farw 3 Awst 1854."),
   "https://biography.wales/article/s-HUGH-JOH-1775")

_c("f1b-dwb-janehughes", ("DWB", "Y Bywgraffiadur"), "HUGHES, JANE (Deborah Maldwyn; 1811 - 1878), hymnist", _DWB,
   ("Daughter of John Hughes of Pontrobert and Ruth his wife, born 25 June 1811; active as a writer from 1846 to 1877; some fifteen published works of hymns and religious verse.",
    "Merch John Hughes, Pontrobert, a Ruth ei wraig, ganed 25 Mehefin 1811; bu’n cyhoeddi o 1846 hyd 1877; tua phymtheg o weithiau o emynau a cherddi crefyddol."),
   "https://biography.wales/article/s-HUGH-JAN-1811")

_c("f1b-dwb-johndavies", ("DWB", "Y Bywgraffiadur"), "DAVIES, JOHN (1772 - 1855), school teacher and missionary", _DWB,
   ("Born 11 July 1772 at Pendugwm, a little farm in Llanfihangel-yng-Ngwynfa, a weaver’s son; educated in Madam Bevan’s schools and kept a school at Llanrhaeadr-ym-Mochnant; joined the Methodists and worshipped at Penllys; volunteered for Tahiti and sailed on 5 May 1800; missionary for the London Missionary Society in the South Sea Islands for fifty-five unbroken years; wrote a Tahitian dictionary and grammar and translated the Pilgrim’s Progress and much of the New Testament and Psalms; wrote often to Ann Griffiths’s brother John and to John Hughes, and some of his work is in O. M. Edwards’s edition of her hymns; blind in his last ten years; died 19 August 1855.",
    "Ganed 11 Gorffennaf 1772 ym Mhendugwm, Llanfihangel-yng-Ngwynfa, mab i wehydd; ysgolion Madam Bevan; ysgol yn Llanrhaeadr-ym-Mochnant; ymunodd â’r Methodistiaid; hwyliodd am Tahiti ar 5 Mai 1800 a bu’n genhadwr yno am bum mlynedd a deugain ar ddeg; geiriadur a gramadeg Tahitieg a chyfieithiadau; gohebu â John, brawd Ann Griffiths, ac â John Hughes; yn ddall yn ei ddeng mlynedd olaf; bu farw 19 Awst 1855."),
   "https://biography.wales/article/s-DAVI-JOH-1772")

_c("f1b-dt-chronology", ("DylanThomas.com", "DylanThomas.com"), "Under Milk Wood: a chronology", ("Dylan Thomas Centre, Swansea Council", "Canolfan Dylan Thomas, Cyngor Abertawe"),
   ("1932: Thomas discusses with Bert Trick a play about a small Welsh seaside town; 1933: he reads an outline, then called Llareggub, to Bert and Nell Trick in their bungalow at Caswell; c. 1934 the name Llareggub appears in early stories; 1939 he tells Richard Hughes that Laugharne needs a play about its well-known characters, played by themselves; the working title The Town That Was Mad; 1944–45 at New Quay he writes Quite Early One Morning, a precursor, which has Mrs Ogmore-Pritchard and her line about the sun wiping his shoes; October 1951 letter to Marguerite Caetani on ‘a play, an impression for voices, an entertainment out of the town I live in’; April 1952 first half printed in Botteghe Oscure; 14 May 1953 he wrote the very end in a back room as Liz Reitell copied it, and six copies went to the actors; 15 October 1953 the script went to Douglas Cleverdon, the original was lost over a weekend and Cleverdon traced it to a Soho pub; 1954 book: 13,000 copies in the first month, 53,000 in the first year; never out of print, translated into around thirty languages, into Welsh as Dan y Wenallt by T. James Jones in 1968; Captain Cat, Polly Garter, the Rev Eli Jenkins and No Good Boyo among the best-loved characters in literature; Burton, Hopkins, Philip Madoc and Matthew Rhys among those who have starred; the first annual Dylan Thomas Festival in 1998.",
    "1932: Thomas yn trafod â Bert Trick ddrama am dref fach glan môr yng Nghymru; 1933: amlinelliad o’r enw Llareggub yn cael ei ddarllen yn Caswell; 1939: dywedodd fod angen drama am gymeriadau Talacharn; Quite Early One Morning yng Nghei Newydd, 1944–45; llythyr Hydref 1951; hanner cyntaf yn Botteghe Oscure, Ebrill 1952; ysgrifennu’r diwedd ar 14 Mai 1953; y sgript at Douglas Cleverdon, Hydref 1953; 13,000 o gopïau yn y mis cyntaf; tua deg ar hugain o ieithoedd, Dan y Wenallt yn 1968; Gŵyl Dylan Thomas flynyddol o 1998."),
   "https://www.dylanthomas.com/dylan/dylans-work/milk-wood-chronology/")

_c("f1b-dwb-dylan", ("DWB", "Y Bywgraffiadur"), "THOMAS, DYLAN MARLAIS (1914 - 1953), poet", _DWB,
   ("Laugharne was now his inspiration, and he called it the ‘setting of a radio play I am writing’, Under Milk Wood; inspired by a short wartime radio essay about New Quay in 1944, it developed its full form via the larger dramatis personae provided by Laugharne; he completed it in New York in May and November 1953 and gave the definitive performance as narrator; he died in New York on 9 November 1953 and was buried at St Martin’s Church, Laugharne, on 24 November 1953; on St David’s Day 1982 a memorial stone was unveiled in Westminster Abbey.",
    "Talacharn oedd ei ysbrydoliaeth bellach, a galwodd hi’n ‘gefndir drama radio rwy’n ei hysgrifennu’; ysbrydolwyd hi gan ysgrif radio fer am Gei Newydd yn 1944 a thyfodd gyda chymeriadau Talacharn; bu farw yn Efrog Newydd ar 9 Tachwedd 1953 a’i gladdu yn eglwys Sant Martin, Talacharn, ar 24 Tachwedd; ar Ddydd Gŵyl Dewi 1982 dadorchuddiwyd carreg goffa iddo yn Abaty Westminster."),
   "https://biography.wales/article/s10-THOM-MAR-1914")

_c("f1b-lewis-llantrisant", ("Samuel Lewis, 1849", "Samuel Lewis, 1849"), "A Topographical Dictionary of Wales: Llantrissent", _LEWIS,
   ("Named from the dedication of its church to three saints, Dyfnog, Iddog and Menw, a spacious ancient church in the Norman style on the summit of the hill; the castle among those for which Gilbert de Clare, ‘the Red’, did homage to Edward I; the town in a pass between two hills, with whitewashed houses and the dismantled castle tower; from the hill the whole Vale of Glamorgan to the mouth of the Ogmore and the Bristol Channel; much coal; the Park lead mine a mile south, with galena in a vein running east to west; a tramroad from the Dinas colliery to Newbridge, where the Taff Vale Railway and Glamorganshire Canal ran, and the corn market had moved there; Friday market and four cattle fairs; charter of the 20th of Edward III; the corporation of constable of the castle, steward, portreeve, twelve aldermen and burgesses, with town-clerk and serjeant-at-mace; courts leet in May and October choosing overseers, constables and the portreeve; common of about 300 acres; one of eight contributory boroughs, and from 1832 grouped with Cardiff and Cowbridge; the castle of two wards, its dungeon found in 1829, which Leland called the prison of Miskin and Glynrhondda; camps including Caerau; Castella, old home of the Trahernes; Sir Leoline Jenkins born in the parish, buried in Jesus College chapel and regarded as its second founder; he left £20 in clothing every fourth year for the poor, had Tal-y-garn chapel bought and repaired, endowed it with £10 a year and gave it the chalice he had used at Nijmegen.",
    "Wedi’i enwi ar ôl tri sant, Dyfnog, Iddog a Menw, a’u heglwys Normanaidd ar ben y bryn; Gilbert de Clare ‘y Coch’ yn gwneud gwrogaeth am y castell; y dref mewn bwlch rhwng dau fryn, â’i thai gwyngalch; golygfa dros Fro Morgannwg; glo a mwynglawdd plwm y Parc; tramffordd i Newbridge; siarter 20 Edward III; cwnstabl, stiward, porthfaer, deuddeg henadur a sarsiant y byrllysg; llysoedd lît ym Mai a Hydref; tua 300 erw o dir comin; daeargell y castell wedi’i chanfod yn 1829; gwersyll Caerau; Castella; Syr Leoline Jenkins, a aned yn y plwyf, a’i roddion i’r tlodion ac i gapel Tal-y-garn, gan gynnwys y cwpan a ddefnyddiodd yn Nijmegen."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp98-111")

_c("f1b-dwb-leoline", ("DWB", "Y Bywgraffiadur"), "JENKINS, Sir LEOLINE (1625 - 1685), civil lawyer, diplomat, benefactor of Jesus College, Oxford", _DWB,
   ("Born at Llantrisant, apparently in 1625; Cowbridge School and Jesus College, Oxford; principal of the college from 1661 to 1673; judge of the High Court of Admiralty, one of the three principal builders of prize law; principal mediator at the Congress of Nijmegen, 1675–9; Secretary of State, 1680–84; asked at the French court for a specimen of his native language, he answered with the proverb ‘Nid wrth ei big y mae adnabod cyffylog’.",
    "Ganed yn Llantrisant, yn 1625 mae’n debyg; Ysgol y Bont-faen a Choleg Iesu, Rhydychen; prifathro’r coleg 1661–73; barnwr y Morlys ac un o brif adeiladwyr cyfraith ysbail môr; prif gyfryngwr Cynhadledd Nijmegen 1675–9; Ysgrifennydd Gwladol 1680–84; atebodd lys Ffrainc â’r ddihareb ‘Nid wrth ei big y mae adnabod cyffylog’."),
   "https://biography.wales/article/s-JENK-LEO-1625")

_c("f1b-thomas-grove", ("Transactions of the Cymmrodorion", "Trafodion y Cymmrodorion"), "W. R. Grove, the Fuel Cell and the Hydrogen Economy",
   ("Sir John Meurig Thomas, Transactions of the Honourable Society of Cymmrodorion", "Syr John Meurig Thomas, Trafodion Anrhydeddus Gymdeithas y Cymmrodorion"),
   ("Grove’s letter to Faraday of October 1842 described ‘a curious voltaic pile’ of alternate tubes of oxygen and hydrogen, each with platina foil dipping into water acidulated with sulphuric acid; hydrogen and oxygen with powdered platinum combine explosively, but his cell combined them silently and efficiently, with platinum as catalyst; he showed carbon monoxide, ethylene, ethane, sulphur and phosphorus could serve as fuels; Mond and Langer named it the fuel cell in 1889; Ostwald in 1894 predicted it would displace internal combustion; NASA chose the hydrogen–oxygen cell for power and drinking water, and Gemini and Apollo relied on extensions of Grove’s cell; fuel cells now serve vehicles, buses, boats, fork lifts and submarines, fridge-freezer-sized home units in Japan, and a variant of the breathalyser; hydrogen from water using renewable power; Grove remarked ‘Science to me generally ceases to be interesting as it becomes useful’; tutored by the Rev. Eli Griffiths; the Swansea Literary and Philosophical Society, forerunner of the Royal Institution of South Wales, still in existence; a statue and plaque in Swansea; ‘one of the very few Welshmen who made major and everlasting contributions to the physical sciences’.",
    "Disgrifiodd llythyr Grove at Faraday, Hydref 1842, ‘bentwr foltaidd chwilfrydig’ o diwbiau ocsigen a hydrogen â ffoil platinwm; cyfunai’r nwyon yn dawel; dangosodd fod tanwyddau eraill yn gweithio; Mond a Langer a roddodd yr enw fuel cell yn 1889; rhagwelodd Ostwald yn 1894 y byddai’n disodli peiriannau tanio; Gemini ac Apollo; ceir, bysiau, llongau tanfor, unedau cartref yn Japan; dywedodd Grove fod gwyddoniaeth yn peidio â’i ddiddori wrth ddod yn ddefnyddiol; Cymdeithas Lenyddol ac Athronyddol Abertawe; cerflun a phlac yn Abertawe."),
   "https://www.cymmrodorion.org/wp-content/uploads/2018/06/8-W.-R.-GROVE-THE-FUEL-CELL-AND-THE-HYDROGEN-ECONOMY.pdf")

_c("f1b-lime-hospitality", ("LIME archive", "Archif LIME"), "The Triumph of Hospitality", _LIME,
   ("In 1947 competitors had free food and lodging and their travel paid from their point of entry into the UK; the Hospitality Committee was made up entirely of women; about a thousand beds were needed in 1947 and up to 5,000 by the mid-1950s, in homes, halls and schoolrooms, the search stretching beyond Chester and towards Shrewsbury and Bala; householders often refused the small recompense; friendships extended down generations, with gifts and letters; each non-UK group had a local host; the Welsh tourist board took up the slogan ‘Llangollen – where Wales welcomes the world’.",
    "Yn 1947 cafodd y cystadleuwyr fwyd a llety am ddim a’u teithio wedi’i dalu; pwyllgor croeso o fenywod; tua mil o welyau yn 1947 a hyd at 5,000 erbyn canol y 1950au; cyfeillgarwch ar draws cenedlaethau; gwesteiwr lleol i bob grŵp; ‘Llangollen – lle mae Cymru’n croesawu’r byd’."),
   "https://www.limearchive.org.uk/eisteddfod-story/hospitality/")

_c("f1b-lime-peace", ("LIME archive", "Archif LIME"), "The Llangollen Peace Message", _LIME,
   ("The idea of a message of peace from the children of Wales came from the Rev. Gwilym Davies, first given at the Urdd Eisteddfod in 1922 and broadcast internationally from 1924; from 1949 a pupil of Dinas Brân School in Welsh costume gave the message in English and Welsh from the Llangollen stage to 6,000 or more; the first was Llinos Roberts; after 1983 whole schools devised and presented it; it is now repeated on Children’s Day as the festival’s central humanitarian message.",
    "Syniad y Parch. Gwilym Davies oedd Neges Heddwch plant Cymru, a roddwyd gyntaf yn Eisteddfod yr Urdd yn 1922; o 1949 rhoddai disgybl o Ysgol Dinas Brân y neges yn Llangollen; Llinos Roberts oedd y gyntaf; ar ôl 1983 ysgolion cyfan a’i lluniai; mae bellach wrth galon Diwrnod y Plant."),
   "https://www.limearchive.org.uk/eisteddfod-story/the-llangollen-peace-message/")

_c("f1b-dwb-owain", ("DWB", "Y Bywgraffiadur"), "OWAIN GWYNEDD (c. 1100 - 1170), king of Gwynedd", _DWB,
   ("In 1120–30 with his elder brother Cadwallon he restored the prosperity of Gwynedd for their ageing father and added Meirionnydd, Rhos, Rhufoniog and Dyffryn Clwyd; full kingship on Gruffudd’s death in 1137; victory with Gruffydd ap Rhys over the Normans at Crug Mawr in 1136; Mold submitted in 1146, Tegeingl and Iâl annexed in 1149; after 1157 he did homage to Henry II and apparently changed his style from king to prince; he regarded himself as no ordinary vassal (note his attitude to elections in the see of Bangor); after the rising of 1165 he destroyed the royal strongholds of Tegeingl and re-established the power of Aberffraw along the Dee estuary; died 28 November 1170, buried in Bangor cathedral; praises by contemporary poets and by public figures not predisposed in his favour; the progress of the arts of peace and war in 12th-century Wales owed much to the genius of ‘Owain the Great’.",
    "Yn y 1120au, gyda’i frawd Cadwallon, adferodd Owain ffyniant Gwynedd ac ychwanegu Meirionnydd, Rhos, Rhufoniog a Dyffryn Clwyd; brenin llawn yn 1137; buddugoliaeth Crug Mawr 1136; yr Wyddgrug yn 1146, Tegeingl ac Iâl yn 1149; gwrogaeth i Harri II wedi 1157; nid fassal cyffredin mohono; wedi 1165 dymchwelodd gestyll Tegeingl; bu farw 28 Tachwedd 1170 a’i gladdu yn eglwys gadeiriol Bangor; ‘Owain Fawr’."),
   "https://biography.wales/article/s-OWAI-GWY-1100")

_c("f1b-dwb-gwalchmai", ("DWB", "Y Bywgraffiadur"), "GWALCHMAI ap MEILYR (fl. 1130-1180), an Anglesey court poet", _DWB,
   ("He sang to Owain Gwynedd; his father Meilyr was court poet to Gruffudd ap Cynan; his poems to Owain refer to the campaigns in South-west Wales in 1136–8 and give a remarkable description of the battle of Tal Moelfre (1157).",
    "Canodd i Owain Gwynedd; roedd ei dad Meilyr yn bencerdd Gruffudd ap Cynan; mae ei gerddi’n sôn am ymgyrchoedd y de yn 1136–8 ac yn disgrifio brwydr Tal Moelfre (1157)."),
   "https://biography.wales/article/s-GWAL-APM-1130")

_c("f1b-dwb-cynddelw", ("DWB", "Y Bywgraffiadur"), "CYNDDELW BRYDYDD MAWR (fl. 1155-1200), the leading 12th century Welsh court poet", _DWB,
   ("After Madog ap Maredudd he turned to sing the praises of Owain Gwynedd, and his gifts are seen at their height in the ‘Elegy to Owain’, 1170; he sang to princes of Gwynedd, Powys and Deheubarth, the earliest poet known to have taken the whole of Wales as his field.",
    "Wedi Madog ap Maredudd troes i foli Owain Gwynedd, a gwelir ei ddawn ar ei huchaf yn ei ‘Farwnad Owain’, 1170; canodd i dywysogion Gwynedd, Powys a Deheubarth, y bardd cynharaf y gwyddys iddo gymryd Cymru gyfan yn faes iddo."),
   "https://biography.wales/article/s-CYND-BRY-1155")

# ---------------------------------------------------------------- pages
_L = "[[cite:f1b-lewis-llangollen]]"
ADD["place:llangollen"] = dict(
    en=[
        "## A market by royal charter",
        "Long before the holidaymakers came, Llangollen was a market town. A charter of 16 July 1284 granted the manor a weekly market, held on a Sunday, and two fairs a year, each lasting three days." + _L,
        "By 1849 the market, chiefly for corn, was held on a Saturday, and fairs for horses, cattle, pigs, butter and cheese came five times a year: on the last Friday in January, and on 17 March, 31 May, 21 August and 22 November." + _L,
        "Up on its hill, Castell Dinas Brân was in 1390 the home of Myfanwy Fychan, of the line of Tudur Trefor, whose beauty was praised in an ode by her poet suitor, named by Lewis as Einion Lygliw, an ode still kept today. In the days of Owain Glyndŵr the castle was fought over again and again, and by the time of Leland, under Henry VIII, it lay in ruins." + _L,
        "Its ruins fill the whole top of the hill, a four-sided court 190 feet long and 140 feet broad, 1,045 feet above the sea, and the one easy way up was cut off by a deep ditch hewn through the solid rock." + _L,
        "## The wonder on the Dee",
        "Bishop John Trevor’s bridge had five pointed arches, the widest 25 feet across, with the two smallest in the middle. Its piers were three-sided and stood on a bed of slippery rock in the river." + _L,
        "Because the town lay on the road from Shrewsbury to Holyhead, travellers passed through all year round, and in summer many stayed for weeks to enjoy the scenery. Near Chirk the road had been lifted out of the valley floor and carried along the side of the mountain on cuttings and banks." + _L,
        "Lewis thought that no valley in Wales held, for its size, a greater variety of beauty than the Vale of Llangollen, with the Dee now broad and calm, now rushing over shelves of rock, and the Eglwyseg rocks rising tier upon tier above Valle Crucis to 1,500 feet." + _L,
        "## Flannel, lime and lead",
        "Llangollen worked as well as it welcomed. On the banks of the Dee stood a large factory where a Mr Turner made the first attempt to weave fancy cotton goods by power-loom. It later turned to flannel, and with two other flannel factories in the parish it gave work to more than 200 people." + _L,
        "Limestone was quarried in plenty in the townships of Trefor, there were large lime-works beside the Holyhead road, coal and ironstone lay beneath the ground, and about 26 tons of lead ore were raised near the town in 1846." + _L,
        "## The church of St Collen",
        "St Collen’s church had a nave with one aisle and a chancel, under a roof of oak, panelled and richly carved. Its east window showed the figure of Christ in stained glass by Eginton." + _L,
        "It was a Welsh church at heart: in 1849 a service in English was held only on the second Sunday of each month. Sixteen Sunday schools were kept in the parish, and in June 1845 the first stone was laid of a new church at Pontfadog, with 322 seats, every one of them free." + _L,
        "From the high churchyard, Lewis wrote, there was a fine view of the town and the bridge, with the hill of Castell Dinas Brân rising above them, the same view that greets the singers and dancers who come to the town from all over the world today." + _L,
    ],
    cy=[
        "## Marchnad drwy siarter frenhinol",
        "Ymhell cyn i’r ymwelwyr ddod, tref farchnad oedd Llangollen. Rhoddodd siarter ar 16 Gorffennaf 1284 farchnad wythnosol i’r faenor, a gynhelid ar y Sul, a dwy ffair y flwyddyn, pob un yn para tridiau." + _L,
        "Erbyn 1849 cynhelid y farchnad, ŷd yn bennaf, ar ddydd Sadwrn, a deuai ffeiriau ceffylau, gwartheg, moch, menyn a chaws bum gwaith y flwyddyn: ar ddydd Gwener olaf Ionawr, ac ar 17 Mawrth, 31 Mai, 21 Awst a 22 Tachwedd." + _L,
        "Ar ei bryn, Castell Dinas Brân oedd cartref Myfanwy Fychan yn 1390, o linach Tudur Trefor. Canmolwyd ei harddwch mewn awdl gan ei bardd o gariad, a enwir gan Lewis yn Einion Lygliw, awdl sy’n dal ar glawr heddiw. Yn nyddiau Owain Glyndŵr ymladdwyd am y castell dro ar ôl tro, ac erbyn amser Leland, dan Harri VIII, roedd yn adfail." + _L,
        "Mae’r adfeilion yn llenwi copa’r bryn i gyd, cwrt pedair ochr 190 troedfedd o hyd a 140 troedfedd o led, 1,045 troedfedd uwchben y môr, a thorrwyd yr unig ffordd hawdd i fyny gan ffos ddofn a naddwyd drwy’r graig." + _L,
        "## Y rhyfeddod ar Ddyfrdwy",
        "Roedd gan bont yr Esgob John Trefor bum bwa pigfain, y lletaf yn 25 troedfedd, a’r ddau leiaf yn y canol. Pileri tair ochr oedd ganddi, yn sefyll ar wely o graig lithrig yn yr afon." + _L,
        "Gan fod y dref ar y ffordd o Amwythig i Gaergybi, âi teithwyr drwyddi drwy’r flwyddyn, ac yn yr haf arhosai llawer am wythnosau i fwynhau’r golygfeydd. Ger y Waun codwyd y ffordd o lawr y dyffryn a’i chario ar hyd ochr y mynydd ar doriadau a chloddiau." + _L,
        "Credai Lewis nad oedd un dyffryn yng Nghymru, o ystyried ei faint, â mwy o amrywiaeth o harddwch na Dyffryn Llangollen, â’r Ddyfrdwy weithiau’n llydan a thawel, weithiau’n rhuthro dros silffoedd o graig, a chreigiau Eglwyseg yn codi’n rhes ar res uwchben Glyn y Groes i 1,500 troedfedd." + _L,
        "## Gwlanen, calch a phlwm",
        "Roedd Llangollen yn gweithio yn ogystal â chroesawu. Ar lan Dyfrdwy safai ffatri fawr lle gwnaeth rhyw Mr Turner yr ymgais gyntaf i wehyddu nwyddau cotwm addurnol ar wŷdd pŵer. Troes wedyn at wlanen, a chyda dwy ffatri wlanen arall yn y plwyf rhoddai waith i fwy na 200 o bobl." + _L,
        "Cloddid digonedd o galchfaen yn nhrefgorddau Trefor, roedd gwaith calch mawr wrth ffordd Caergybi, gorweddai glo a mwyn haearn dan y ddaear, a chodwyd tua 26 tunnell o fwyn plwm ger y dref yn 1846." + _L,
        "## Eglwys Sant Collen",
        "Roedd gan eglwys Sant Collen gorff ag un ystlys a changell, dan do o dderw, wedi’i baneli a’i gerfio’n gyfoethog. Yn ffenestr y dwyrain roedd llun o Grist mewn gwydr lliw gan Eginton." + _L,
        "Eglwys Gymraeg oedd hi yn ei chalon: yn 1849 dim ond ar ail Sul pob mis y cynhelid gwasanaeth Saesneg. Cedwid un ar bymtheg o ysgolion Sul yn y plwyf, ac ym Mehefin 1845 gosodwyd carreg gyntaf eglwys newydd ym Mhontfadog, â 322 o seddau, pob un ohonynt yn rhad ac am ddim." + _L,
        "O’r fynwent uchel, meddai Lewis, roedd golygfa braf o’r dref a’r bont, â bryn Castell Dinas Brân yn codi uwch eu pennau, yr un olygfa sy’n croesawu’r cantorion a’r dawnswyr a ddaw i’r dref o bob rhan o’r byd heddiw." + _L,
    ],
)

_B = "[[cite:f1b-bbc-final]]"
_S = "[[cite:f1b-swans100]]"
ADD["event:Swansea lift the League Cup"] = dict(
    en=[
        "## The afternoon at Wembley",
        "Wembley was bright with colour before the kick-off, much of it the claret and amber of the Bradford supporters, who had come to enjoy a day few of them could have dreamed of at the start of the season." + _B,
        "Swansea soon took hold of the game with their patient passing. Just after a quarter of an hour the Bradford goalkeeper, Matt Duke, could only push out a shot from Michu, and Nathan Dyer reacted first to score from a tight angle." + _B,
        "Before half-time Pablo Hernández, one of the finest players on the field, sent Michu through, and the Spaniard used a defender as a shield before slipping the ball between his legs and past Duke." + _B,
        "Two minutes after the restart Dyer played the ball to Wayne Routledge, took the return and struck it home. Even Michael Laudrup, usually so calm, punched the air in delight." + _B,
        "On the hour Duke brought down Jonathan de Guzmán as he went round him, and was sent off. De Guzmán scored from the spot past the substitute goalkeeper, Jon McLaughlin, and added the fifth himself in stoppage time." + _B,
        "At the final whistle Ashley Williams, captain on the day, and Garry Monk, the club captain, lifted the cup together. The Bradford supporters rose to cheer their own team as they went up for their medals, for they had given their city much to be proud of." + _B,
        "## Home to Swansea",
        "That week the team brought the cup home. An open-top bus set out from the Dragon Hotel and made its way through streets lined with the Jack Army to the Guildhall, where the city council gave the players a civic reception, and thousands turned out to share the day.[[cite:f1b-swanscity-parade,g39-c4-swansea]]",
        "It was a fitting homecoming for a club that had so nearly fallen out of the Football League only ten years before, and the club thanked the Jack Army for a fantastic turnout.[[cite:f1b-swanscity-parade]]",
        "## Cups before the cup",
        "The League Cup was the first major honour, but the Swans had known proud days before. Their first title came in 1925, when they won the Third Division (South) and rose to the Second Division. The next season they ran all the way to the semi-final of the FA Cup, beating Arsenal 2–1 at the Vetch on the way, before losing to Bolton at White Hart Lane." + _S,
        "Later a local boy, Ivor Allchurch, the ‘Golden Boy’, led a golden age at the Vetch, when the bond between town and team was as close as it could be. In one season three pairs of brothers played for the club: Ivor and Len Allchurch, Gilbert and Cyril Beech, and Cliff and Brin Jones." + _S,
        "In 1961 the Swans won the Welsh Cup and so became the first Welsh club to enter any European competition, the new Cup Winners’ Cup. They went out in the first round to Motor Jena of East Germany, but they had opened a door for Wales." + _S,
        "Welsh Cup wins took them back into Europe again and again. On one campaign they beat Braga and then Sliema Wanderers of Malta 12–0 at the Vetch, still the club’s biggest win in a competitive match, before Paris Saint-Germain ended the run. Prince Rainier of Monaco came to watch his team at the Vetch, the first royal head of state ever to visit the ground, and the Welsh Cup came home again in 1989 and in 1991." + _S,
        "So the League Cup of 2013 crowned a long story, and it was only fitting that it carried the Swans back into Europe once more.[[cite:g17-bbc-lc-final]]",
    ],
    cy=[
        "## Y prynhawn yn Wembley",
        "Roedd Wembley’n llawn lliw cyn y gic gyntaf, llawer ohono’n farŵn ac ambr cefnogwyr Bradford, a oedd wedi dod i fwynhau diwrnod na allai llawer ohonynt fod wedi breuddwydio amdano ar ddechrau’r tymor." + _B,
        "Cyn hir roedd Abertawe’n rheoli’r gêm â’u pasio amyneddgar. Ychydig wedi chwarter awr, dim ond gwthio ergyd Michu allan y gallodd gôl-geidwad Bradford, Matt Duke, ac ymatebodd Nathan Dyer gyntaf i sgorio o ongl gul." + _B,
        "Cyn yr egwyl rhyddhaodd Pablo Hernández, un o chwaraewyr gorau’r maes, Michu, a defnyddiodd y Sbaenwr amddiffynnwr fel tarian cyn llithro’r bêl rhwng ei goesau a heibio i Duke." + _B,
        "Ddau funud wedi’r ailddechrau pasiodd Dyer y bêl i Wayne Routledge, cael y bêl yn ôl a’i tharo i’r rhwyd. Bu hyd yn oed Michael Laudrup, mor bwyllog fel arfer, yn dyrnu’r awyr yn ei lawenydd." + _B,
        "Ar yr awr baglodd Duke Jonathan de Guzmán wrth iddo fynd heibio iddo, ac fe’i hanfonwyd o’r maes. Sgoriodd De Guzmán o’r smotyn heibio i’r gôl-geidwad eilydd, Jon McLaughlin, ac ychwanegodd y bumed ei hun yn yr amser a ganiateir am anafiadau." + _B,
        "Ar y chwiban olaf cododd Ashley Williams, capten y dydd, a Garry Monk, capten y clwb, y cwpan gyda’i gilydd. Cododd cefnogwyr Bradford i gymeradwyo eu tîm eu hunain wrth iddynt fynd i nôl eu medalau, oherwydd roedden nhw wedi rhoi llawer i’w dinas ymfalchïo ynddo." + _B,
        "## Adref i Abertawe",
        "Yr wythnos honno daeth y tîm â’r cwpan adref. Cychwynnodd bws to agored o Westy’r Ddraig a theithio drwy strydoedd yn llawn o’r Jack Army i Neuadd y Ddinas, lle rhoddodd y cyngor dderbyniad dinesig i’r chwaraewyr, a daeth miloedd allan i rannu’r diwrnod.[[cite:f1b-swanscity-parade,g39-c4-swansea]]",
        "Roedd yn groeso adref teilwng i glwb a fu mor agos at syrthio allan o’r Gynghrair Bêl-droed ddeng mlynedd ynghynt, a diolchodd y clwb i’r Jack Army am ddod allan yn eu miloedd.[[cite:f1b-swanscity-parade]]",
        "## Cwpanau cyn y cwpan",
        "Cwpan y Gynghrair oedd yr anrhydedd fawr gyntaf, ond roedd yr Elyrch wedi gweld dyddiau balch o’r blaen. Daeth eu teitl cyntaf yn 1925, pan enillon nhw’r Drydedd Adran (De) a chodi i’r Ail Adran. Y tymor wedyn aethon nhw’r holl ffordd i rownd gynderfynol Cwpan FA Lloegr, gan guro Arsenal 2–1 ar y Vetch ar y ffordd, cyn colli i Bolton yn White Hart Lane." + _S,
        "Yn ddiweddarach arweiniodd bachgen lleol, Ivor Allchurch, y ‘Bachgen Euraid’, oes aur ar y Vetch, pan oedd y cwlwm rhwng tref a thîm mor glòs ag y gallai fod. Mewn un tymor chwaraeodd tri phâr o frodyr i’r clwb: Ivor a Len Allchurch, Gilbert a Cyril Beech, a Cliff a Brin Jones." + _S,
        "Yn 1961 enillodd yr Elyrch Gwpan Cymru, a dod felly y clwb Cymreig cyntaf i gystadlu mewn unrhyw gystadleuaeth Ewropeaidd, sef Cwpan Enillwyr y Cwpanau newydd. Aethon nhw allan yn y rownd gyntaf i Motor Jena o Ddwyrain yr Almaen, ond roedden nhw wedi agor drws i Gymru." + _S,
        "Aeth buddugoliaethau yng Nghwpan Cymru â hwy’n ôl i Ewrop dro ar ôl tro. Ar un ymgyrch curon nhw Braga ac yna Sliema Wanderers o Malta 12–0 ar y Vetch, buddugoliaeth fwyaf y clwb mewn gêm gystadleuol hyd heddiw, cyn i Paris Saint-Germain ddod â’r rhediad i ben. Daeth y Tywysog Rainier o Monaco i wylio ei dîm ar y Vetch, y pennaeth gwladwriaeth brenhinol cyntaf erioed i ymweld â’r maes, a daeth Cwpan Cymru adref eto yn 1989 ac yn 1991." + _S,
        "Felly coronodd Cwpan y Gynghrair 2013 stori hir, ac roedd yn gwbl addas iddo fynd â’r Elyrch yn ôl i Ewrop unwaith eto.[[cite:g17-bbc-lc-final]]",
    ],
)

_LV = "[[cite:f1b-lewis-llanfihangel]]"
_VA = "[[cite:f1b-dwb-vaughan]]"
_JH = "[[cite:f1b-dwb-johnhughes]]"
_JD = "[[cite:f1b-dwb-johndavies]]"
ADD["town:town-llanfihangel-yng-ngwynfa"] = dict(
    en=[
        "## Llanfihangel of the wind",
        "The parish takes its name from its church of St Michael, and the words ‘yng Ngwynfa’ from Gwynfa, a district of old Powys. Its people often called it Llanfihangel-y-Gwynt, St Michael’s of the wind, because its high ground was so bare and bleak." + _LV,
        "In 1849 it held twelve townships across about 10,000 acres of hill farms, pasture and sheep-walk, with views to the heights of Hirnant and the windings of the Llanwddyn river. Peat cut on the hills was the chief fuel of its homes, fairs were held three times a year, and the old Roman road from Caersws to Chester ran through the parish." + _LV,
        "The church stood on the top of a high hill, a plain old building seventy feet long with about 260 seats. Around it the parish had chapels of the Independents, the Calvinistic Methodists and the Wesleyans, and the chapels kept five Sunday schools." + _LV,
        "## The Vaughans of Llwydiarth",
        "The great house of the parish was Llwydiarth. Its family, the Vaughans, began when Celynin married Gwladus, heiress of Llwydiarth, who was descended on both sides from the princes of Powys. Gruffudd, Celynin’s great-great-grandson, stood with Owain Glyndŵr." + _VA,
        "In time Llwydiarth passed through Eleanor Vaughan and her daughter to Edward Vaughan of Glan-llyn, who sat for the county in Parliament for many years, and then through his daughter Anne to Sir Watkin Williams Wynn of Wynnstay." + _VA,
        "The family’s pew in the parish church bore their shields of arms beneath a canopy, thirty of them in all, until they were moved to the chapel at Wynnstay. By 1849 Llwydiarth Hall itself had been rebuilt as a farmhouse.[[cite:f1b-dwb-vaughan,f1b-lewis-llanfihangel]]",
        "## The weaver who saved the hymns",
        "Ann’s hymns survive because of a neighbour. John Hughes was born at Penyfigin in this parish on 22 February 1775, and was a weaver by trade. After hearing Thomas Jones of Llanwnnog preach he joined the Methodist society at Penllys, and Thomas Charles of Bala made him a teacher in his circulating schools." + _JH,
        "He lodged for a time at Dolwar Fach, and from 1800 until her death he and Ann wrote to each other a great deal. He began to preach in 1802, and in 1805 he married Ruth Evans, the maid at Dolwar. It was he and his wife who saved Ann’s hymns and letters for the nation." + _JH,
        "He was ordained at the Bala Association in 1814 and made his home in the chapel house at Pontrobert. He wrote hymns and sermons of his own, and his memoir of Ann, printed in Y Traethodydd in 1846 and as a book in 1854, is the most celebrated of his works. He died on 3 August 1854 and was buried at Pontrobert." + _JH,
        "Their daughter Jane, born in 1811 and known by her bardic name Deborah Maldwyn, became a hymn-writer too, and published some fifteen books of hymns and religious verse between 1846 and 1877.[[cite:f1b-dwb-janehughes]]",
        "## From Pendugwm to Tahiti",
        "One of John Hughes’s boyhood friends carried the faith of this parish to the far side of the world. John Davies was born on 11 July 1772 at Pendugwm, a small farm in Llanfihangel-yng-Ngwynfa, the son of a weaver. He had a little schooling in Madam Bevan’s schools, and then set up a school of his own at Llanrhaeadr-ym-Mochnant." + _JD,
        "He joined the Methodists and worshipped at Penllys. When a call went out for teachers for the island of Tahiti he offered himself, and on 5 May 1800 he set sail for the South Seas with the London Missionary Society." + _JD,
        "He served there for fifty-five years without a break. He wrote a dictionary and a grammar of the Tahitian language, and put into it the Pilgrim’s Progress and large parts of the New Testament and the Psalms. He wrote often to Ann’s brother John and to John Hughes, and some of his work appears in O. M. Edwards’s edition of her hymns." + _JD,
        "Even when he lost his sight in his last ten years he carried on his work, and he died on 19 August 1855. So a parish of windy hill farms gave Wales its greatest woman poet, and gave the far Pacific a scholar of its own language." + _JD,
    ],
    cy=[
        "## Llanfihangel-y-Gwynt",
        "Mae’r plwyf yn cael ei enw o’i eglwys i Sant Mihangel, a’r geiriau ‘yng Ngwynfa’ o Wynfa, ardal ym Mhowys gynt. Byddai ei bobl yn aml yn ei alw’n Llanfihangel-y-Gwynt, am fod ei dir uchel mor llwm ac agored." + _LV,
        "Yn 1849 roedd ganddo ddeuddeg trefgordd ar draws tua 10,000 erw o ffermydd mynydd, porfa a defaid-dir, â golygfeydd at uchelderau Hirnant a throeon afon Llanwddyn. Mawn o’r bryniau oedd prif danwydd ei gartrefi, cynhelid ffeiriau dair gwaith y flwyddyn, a rhedai’r hen ffordd Rufeinig o Gaersws i Gaer drwy’r plwyf." + _LV,
        "Safai’r eglwys ar ben bryn uchel, adeilad hen a phlaen saith deg troedfedd o hyd â thua 260 o seddau. O’i chwmpas roedd gan y plwyf gapeli’r Annibynwyr, y Methodistiaid Calfinaidd a’r Wesleaid, a chadwai’r capeli bum ysgol Sul." + _LV,
        "## Teulu Fychan, Llwydiarth",
        "Llwydiarth oedd plas mawr y plwyf. Dechreuodd ei deulu, y Fychaniaid, pan briododd Celynin â Gwladus, aeres Llwydiarth, a oedd yn disgyn o dywysogion Powys o’r ddwy ochr. Safodd Gruffudd, gor-or-ŵyr Celynin, gydag Owain Glyndŵr." + _VA,
        "Ymhen amser aeth Llwydiarth drwy Eleanor Vaughan a’i merch i Edward Vaughan o Lanllyn, a fu’n cynrychioli’r sir yn y Senedd am flynyddoedd lawer, ac yna drwy ei ferch Anne i Syr Watkin Williams Wynn o Wynnstay." + _VA,
        "Roedd sedd y teulu yn eglwys y plwyf yn dwyn eu harfbeisiau dan ganopi, deg ar hugain ohonynt i gyd, nes eu symud i’r capel yn Wynnstay. Erbyn 1849 roedd Neuadd Llwydiarth ei hun wedi’i hailgodi’n ffermdy.[[cite:f1b-dwb-vaughan,f1b-lewis-llanfihangel]]",
        "## Y gwehydd a achubodd yr emynau",
        "Mae emynau Ann wedi goroesi oherwydd cymydog. Ganed John Hughes ym Mhenyfigin yn y plwyf hwn ar 22 Chwefror 1775, a gwehydd oedd wrth ei grefft. Wedi clywed Thomas Jones o Lanwnnog yn pregethu ymunodd â seiat y Methodistiaid ym Mhenllys, a gwnaeth Thomas Charles o’r Bala ef yn athro yn ei ysgolion cylchynol." + _JH,
        "Bu’n lletya am gyfnod yn Nolwar Fach, ac o 1800 hyd ei marwolaeth bu ef ac Ann yn ysgrifennu llawer at ei gilydd. Dechreuodd bregethu yn 1802, ac yn 1805 priododd Ruth Evans, y forwyn yn Nolwar. Ef a’i wraig a achubodd emynau a llythyrau Ann i’r genedl." + _JH,
        "Fe’i hordeiniwyd yng Nghymdeithasfa’r Bala yn 1814 ac aeth i fyw i dŷ capel Pontrobert. Ysgrifennodd emynau a phregethau ei hun, a’i gofiant i Ann, a argraffwyd yn Y Traethodydd yn 1846 ac yn llyfr yn 1854, yw’r enwocaf o’i weithiau. Bu farw ar 3 Awst 1854 a’i gladdu ym Mhontrobert." + _JH,
        "Daeth eu merch Jane, a aned yn 1811 ac a adwaenid wrth ei henw barddol Deborah Maldwyn, yn emynydd hefyd, a chyhoeddodd tua phymtheg o lyfrau o emynau a cherddi crefyddol rhwng 1846 a 1877.[[cite:f1b-dwb-janehughes]]",
        "## O Bendugwm i Tahiti",
        "Aeth un o gyfeillion bore oes John Hughes â ffydd y plwyf hwn i ben draw’r byd. Ganed John Davies ar 11 Gorffennaf 1772 ym Mhendugwm, fferm fach yn Llanfihangel-yng-Ngwynfa, yn fab i wehydd. Cafodd ychydig o ysgol yn ysgolion Madam Bevan, ac yna agorodd ysgol ei hun yn Llanrhaeadr-ym-Mochnant." + _JD,
        "Ymunodd â’r Methodistiaid ac addoli ym Mhenllys. Pan ddaeth galwad am athrawon i ynys Tahiti cynigiodd ei hun, ac ar 5 Mai 1800 hwyliodd am Foroedd y De gyda Chymdeithas Genhadol Llundain." + _JD,
        "Gwasanaethodd yno am bum mlynedd a deugain ar ddeg heb seibiant. Ysgrifennodd eiriadur a gramadeg o iaith Tahiti, a throsi iddi Daith y Pererin a rhannau mawr o’r Testament Newydd a’r Salmau. Ysgrifennai’n aml at John, brawd Ann, ac at John Hughes, ac mae peth o’i waith yn argraffiad O. M. Edwards o’i hemynau." + _JD,
        "Hyd yn oed pan gollodd ei olwg yn ei ddeng mlynedd olaf daliodd ati â’i waith, a bu farw ar 19 Awst 1855. Felly rhoddodd plwyf o ffermydd mynydd gwyntog i Gymru ei bardd benywaidd fwyaf, ac i’r Môr Tawel pell ysgolhaig yn ei iaith ei hun." + _JD,
    ],
)

_C = "[[cite:f1b-dt-chronology]]"
_D = "[[cite:f1b-dwb-dylan]]"
ADD["event:Under Milk Wood"] = dict(
    en=[
        "## Twenty years in the making",
        "The idea was an old one. In 1932, while he still lived in Swansea, Thomas talked with his friend Bert Trick about writing a play about a small Welsh seaside town, and the next year he read an outline to Bert and Nell Trick by the stove of their bungalow at Caswell. Even then it was called Llareggub, and it began with the people of a terraced street coming out of their doors and greeting one another." + _C,
        "The name Llareggub appeared in his early stories about 1934. In 1939 he told the writer Richard Hughes that what Laugharne really needed was a play about its well-known characters, with all of them playing themselves, and for some years the working title was The Town That Was Mad." + _C,
        "## Quite Early One Morning",
        "At New Quay in 1944–45 he wrote the radio piece Quite Early One Morning, a walk through a small Welsh seaside town on a winter morning. Its lyrical voice is close to that of the First and Second Voices of Under Milk Wood, and it already has Mrs Ogmore-Pritchard, with her famous line: ‘And before you let the sun in, mind he wipes his shoes.’" + _C,
        "The Dictionary of Welsh Biography sums up the journey: inspired by that short wartime radio essay about New Quay, the play grew to its full form with the larger company of people that Laugharne gave it, and Thomas himself called Laugharne the ‘setting of a radio play I am writing’." + _D,
        "In October 1951 he set out his aim in a letter: to write ‘a play, an impression for voices, an entertainment out of the town I live in’, simply, warmly and comically, so that the listener would come to know the town as one of its own people. The first half was printed in Marguerite Caetani’s magazine Botteghe Oscure in April 1952." + _C,
        "## The last pages",
        "The ending was written at the very last moment. On the night of 14 May 1953 in New York, half an hour before the curtain rose, Thomas wrote the closing scenes in a back room while Liz Reitell copied them out, and six copies were handed to the actors as they reached the theatre." + _C,
        "In October 1953 he gave the finished script to Douglas Cleverdon of the BBC. He mislaid the original over a weekend before leaving for America, and told Cleverdon he could keep it if he found it; a few days later Cleverdon tracked it down in a Soho pub." + _C,
        "Thomas died in New York on 9 November 1953 and was buried at St Martin’s Church in Laugharne on 24 November. On St David’s Day 1982 a memorial stone to him was unveiled in Westminster Abbey." + _D,
        "## Around the world",
        "When the play came out as a book in 1954, 13,000 copies were sold in the first month and 53,000 in the first year. It has never been out of print, and it has been put into some thirty languages, among them Welsh, as Dan y Wenallt, in 1968." + _C,
        "Its people are among the best loved in all literature, from blind Captain Cat to Polly Garter, the Reverend Eli Jenkins and No Good Boyo. Anthony Hopkins, Philip Madoc and Matthew Rhys are among those who have spoken its lines since Richard Burton, and since 1998 Swansea has held a Dylan Thomas Festival every year." + _C,
    ],
    cy=[
        "## Ugain mlynedd yn y gwneud",
        "Hen syniad oedd hwn. Yn 1932, pan oedd yn dal i fyw yn Abertawe, bu Thomas yn sôn wrth ei gyfaill Bert Trick am ysgrifennu drama am dref fach glan môr yng Nghymru, a’r flwyddyn wedyn darllenodd amlinelliad i Bert a Nell Trick wrth stôf eu byngalo yn Caswell. Hyd yn oed bryd hynny Llareggub oedd ei henw, ac roedd yn dechrau â phobl stryd o dai teras yn dod allan o’u drysau ac yn cyfarch ei gilydd." + _C,
        "Ymddangosodd yr enw Llareggub yn ei storïau cynnar tua 1934. Yn 1939 dywedodd wrth yr awdur Richard Hughes mai’r hyn yr oedd ei wir angen ar Dalacharn oedd drama am ei chymeriadau adnabyddus, â phob un ohonynt yn chwarae ei hun, ac am rai blynyddoedd The Town That Was Mad oedd y teitl gwaith." + _C,
        "## Quite Early One Morning",
        "Yng Nghei Newydd yn 1944–45 ysgrifennodd y darn radio Quite Early One Morning, taith drwy dref fach glan môr yng Nghymru ar fore o aeaf. Mae ei lais telynegol yn agos at Lais Cyntaf ac Ail Lais Under Milk Wood, ac mae Mrs Ogmore-Pritchard ynddo eisoes, â’i llinell enwog: ‘And before you let the sun in, mind he wipes his shoes.’" + _C,
        "Mae’r Bywgraffiadur yn crynhoi’r daith: wedi’i hysbrydoli gan yr ysgrif radio fer honno o’r rhyfel am Gei Newydd, tyfodd y ddrama i’w ffurf lawn gyda’r cwmni mwy o bobl a roddodd Talacharn iddi, a galwodd Thomas ei hun Dalacharn yn ‘gefndir drama radio rwy’n ei hysgrifennu’." + _D,
        "Ym mis Hydref 1951 eglurodd ei nod mewn llythyr: ysgrifennu ‘drama, argraff i leisiau, adloniant allan o’r dref rwy’n byw ynddi’, yn syml, yn gynnes ac yn ddoniol, fel y deuai’r gwrandäwr i adnabod y dref fel un o’i phobl ei hun. Argraffwyd yr hanner cyntaf yng nghylchgrawn Marguerite Caetani, Botteghe Oscure, ym mis Ebrill 1952." + _C,
        "## Y tudalennau olaf",
        "Ysgrifennwyd y diwedd ar y funud olaf un. Ar noson 14 Mai 1953 yn Efrog Newydd, hanner awr cyn i’r llen godi, ysgrifennodd Thomas y golygfeydd olaf mewn ystafell gefn tra oedd Liz Reitell yn eu copïo, a rhoddwyd chwe chopi i’r actorion wrth iddynt gyrraedd y theatr." + _C,
        "Ym mis Hydref 1953 rhoddodd y sgript orffenedig i Douglas Cleverdon o’r BBC. Collodd y gwreiddiol dros benwythnos cyn gadael am America, a dywedodd wrth Cleverdon y câi ei gadw pe bai’n dod o hyd iddo; ymhen ychydig ddyddiau daeth Cleverdon o hyd iddo mewn tafarn yn Soho." + _C,
        "Bu farw Thomas yn Efrog Newydd ar 9 Tachwedd 1953 a’i gladdu yn eglwys Sant Martin yn Nhalacharn ar 24 Tachwedd. Ar Ddydd Gŵyl Dewi 1982 dadorchuddiwyd carreg goffa iddo yn Abaty Westminster." + _D,
        "## O amgylch y byd",
        "Pan ddaeth y ddrama allan yn llyfr yn 1954, gwerthwyd 13,000 o gopïau yn y mis cyntaf a 53,000 yn y flwyddyn gyntaf. Nid yw erioed wedi bod allan o brint, ac fe’i troswyd i ryw ddeg ar hugain o ieithoedd, yn eu plith y Gymraeg, fel Dan y Wenallt, yn 1968." + _C,
        "Mae ei phobl ymhlith cymeriadau mwyaf annwyl llenyddiaeth, o Gapten Cat ddall i Polly Garter, y Parchedig Eli Jenkins a No Good Boyo. Mae Anthony Hopkins, Philip Madoc a Matthew Rhys ymhlith y rhai a lefarodd ei llinellau ers Richard Burton, ac ers 1998 mae Abertawe wedi cynnal Gŵyl Dylan Thomas bob blwyddyn." + _C,
    ],
)

_T = "[[cite:f1b-lewis-llantrisant]]"
_J = "[[cite:f1b-dwb-leoline]]"
ADD["town:town-llantrisant"] = dict(
    en=[
        "## The three saints and the hill",
        "The church that gave the town its name is dedicated to three saints, Dyfnog, Iddog and Menw. It is a large old church in the Norman style, standing on the very top of the hill above the town." + _T,
        "Lewis’s dictionary of 1849 paints the town in a pass between two high hills, its houses whitewashed and the broken tower of its castle standing out as travellers came towards the mountains. From the brow of the hill, it says, the whole Vale of Glamorgan could be seen, from its eastern end to the mouth of the Ogmore, with the Bristol Channel beyond." + _T,
        "The castle had two wards and was a place of great strength. It was among the castles for which Gilbert de Clare, ‘the Red’, lord of Glamorgan, did homage to Edward I. In 1829 workmen clearing its foundations found the dungeon, which Leland had described as the prison for the lands of Miskin and Glynrhondda." + _T,
        "Within the parish lay several old camps, the largest called Caerau, ‘the fortifications’, and Castella, the old home of the Traherne family, whose name suggests it was built on the site of an outpost of the castle." + _T,
        "## Portreeve and serjeant-at-mace",
        "The borough held a charter dated in the twentieth year of Edward III, that is 1346. Under it the town was ruled by the constable of the castle, a steward, a portreeve, twelve aldermen and the burgesses, with a town clerk and a serjeant-at-mace." + _T,
        "Twice a year, in May and October, the portreeve called a court leet. In May the jury named the overseers of the markets and of the commons, and eight constables; in October they put forward three aldermen, from whom the constable of the castle chose the next portreeve. The freemen had a right of common over about 300 acres of open land." + _T,
        "Llantrisant also shared in sending a member to Parliament, first as one of eight Glamorgan boroughs, with Cardiff, Cowbridge, Aberavon, Kenfig, Neath, Swansea and Loughor, and after 1832 as one of three, with Cardiff and Cowbridge." + _T,
        "## Coal, lead and the road to Newbridge",
        "The parish was rich in coal, worked on a great scale for the ironworks of the valleys and for shipping away. Lead had been mined too, at the Park mine about a mile south of the town, where the ore, called galena, lay in a vein running from east to west." + _T,
        "A tramroad ran from the Dinas colliery to Newbridge, where the Taff Vale Railway and the Glamorganshire Canal passed, and the corn market had moved there. Llantrisant kept its Friday market for food, and its great cattle fairs four times a year." + _T,
        "## Sir Leoline Jenkins",
        "The parish’s most famous son was Sir Leoline Jenkins, born at Llantrisant in about 1625. He went to Cowbridge School and to Jesus College, Oxford, and after the Restoration he became principal of the college, from 1661 to 1673." + _J,
        "He became one of the great lawyers of his age. As judge of the High Court of Admiralty he is counted one of the three chief builders of the law of prize at sea. He was the principal mediator at the Congress of Nijmegen from 1675 to 1679, and from 1680 to 1684 he was Secretary of State." + _J,
        "At the French court a curious courtier asked him for a sample of his native tongue, and he answered with a Welsh proverb: ‘Nid wrth ei big y mae adnabod cyffylog’, you cannot know a woodcock by its beak." + _J,
        "He always remembered his home. He left money to clothe the poor of the parish every fourth year, had the little chapel of Tal-y-garn bought and repaired, endowed it with £10 a year and gave it the chalice he had used at Nijmegen. He was buried in the chapel of Jesus College, which looked on him almost as its second founder." + _T,
    ],
    cy=[
        "## Y tri sant a’r bryn",
        "Mae’r eglwys a roddodd ei henw i’r dref wedi’i chysegru i dri sant, Dyfnog, Iddog a Menw. Eglwys hen a helaeth yn y dull Normanaidd yw hi, yn sefyll ar gopa’r bryn uwchben y dref." + _T,
        "Mae geiriadur Lewis yn 1849 yn darlunio’r dref mewn bwlch rhwng dau fryn uchel, â’i thai wedi’u gwyngalchu a thŵr drylliedig ei chastell i’w weld yn glir wrth i deithwyr nesáu at y mynyddoedd. O ael y bryn, meddai, gellid gweld Bro Morgannwg i gyd, o’i phen dwyreiniol i aber Ogwr, â Môr Hafren y tu hwnt." + _T,
        "Roedd gan y castell ddwy ward ac roedd yn lle cadarn iawn. Roedd ymhlith y cestyll y gwnaeth Gilbert de Clare, ‘y Coch’, arglwydd Morgannwg, wrogaeth amdanynt i Edward I. Yn 1829 daeth gweithwyr a oedd yn clirio’i sylfeini o hyd i’r ddaeargell, a ddisgrifiwyd gan Leland fel carchar tiroedd Meisgyn a Glynrhondda." + _T,
        "O fewn y plwyf roedd sawl hen wersyll, y mwyaf ohonynt o’r enw Caerau, a Chastella, hen gartref teulu Traherne, y mae ei enw’n awgrymu iddo gael ei godi ar safle allbost i’r castell." + _T,
        "## Porthfaer a sarsiant y byrllysg",
        "Roedd gan y fwrdeistref siarter a ddyddiwyd yn ugeinfed flwyddyn Edward III, sef 1346. Dani câi’r dref ei rheoli gan gwnstabl y castell, stiward, porthfaer, deuddeg henadur a’r bwrdeisiaid, gyda chlerc y dref a sarsiant y byrllysg." + _T,
        "Ddwywaith y flwyddyn, ym Mai a Hydref, galwai’r porthfaer lys lît. Ym mis Mai enwai’r rheithgor arolygwyr y marchnadoedd a’r tiroedd comin, ac wyth cwnstabl; ym mis Hydref cynigient dri henadur, a dewisai cwnstabl y castell y porthfaer nesaf o’u plith. Roedd gan y rhyddfreinwyr hawl comin dros tua 300 erw o dir agored." + _T,
        "Roedd Llantrisant hefyd yn rhannu yn yr hawl i anfon aelod i’r Senedd, yn gyntaf yn un o wyth bwrdeistref ym Morgannwg, gyda Chaerdydd, y Bont-faen, Aberafan, Cynffig, Castell-nedd, Abertawe a Chasllwchwr, ac ar ôl 1832 yn un o dair, gyda Chaerdydd a’r Bont-faen." + _T,
        "## Glo, plwm a’r ffordd i Newbridge",
        "Roedd y plwyf yn gyfoethog mewn glo, a gloddid ar raddfa fawr i weithfeydd haearn y cymoedd ac i’w allforio. Bu cloddio am blwm hefyd, yng ngwaith y Parc tua milltir i’r de o’r dref, lle gorweddai’r mwyn, galena, mewn gwythïen yn rhedeg o’r dwyrain i’r gorllewin." + _T,
        "Rhedai tramffordd o lofa’r Dinas i Newbridge, lle’r âi Rheilffordd Cwm Taf a Chamlas Morgannwg heibio, ac roedd y farchnad ŷd wedi symud yno. Cadwodd Llantrisant ei marchnad fwyd ar ddydd Gwener, a’i ffeiriau gwartheg mawr bedair gwaith y flwyddyn." + _T,
        "## Syr Leoline Jenkins",
        "Mab enwocaf y plwyf oedd Syr Leoline Jenkins, a aned yn Llantrisant tua 1625. Aeth i Ysgol y Bont-faen ac i Goleg Iesu, Rhydychen, ac wedi’r Adferiad daeth yn brifathro’r coleg, o 1661 hyd 1673." + _J,
        "Daeth yn un o gyfreithwyr mawr ei oes. Fel barnwr Uchel Lys y Morlys fe’i cyfrifir yn un o dri phrif adeiladydd cyfraith ysbail ar y môr. Ef oedd prif gyfryngwr Cynhadledd Nijmegen o 1675 hyd 1679, ac o 1680 hyd 1684 bu’n Ysgrifennydd Gwladol." + _J,
        "Yn llys Ffrainc gofynnodd rhyw lyswr chwilfrydig iddo am sampl o’i famiaith, ac atebodd â dihareb Gymraeg: ‘Nid wrth ei big y mae adnabod cyffylog’." + _J,
        "Nid anghofiodd ei gartref. Gadawodd arian i ddilladu tlodion y plwyf bob pedair blynedd, trefnodd i brynu ac atgyweirio capel bach Tal-y-garn, gwaddolodd ef â £10 y flwyddyn a rhoi iddo’r cwpan cymun a ddefnyddiodd yn Nijmegen. Fe’i claddwyd yng nghapel Coleg Iesu, a’i hystyriai bron yn ail sylfaenydd iddo." + _T,
    ],
)

_G = "[[cite:f1b-thomas-grove]]"
ADD["event:The fuel cell"] = dict(
    en=[
        "## How the gas battery worked",
        "Grove’s letter to Faraday told of ‘a curious voltaic pile’. It was made of tubes of oxygen and hydrogen side by side, each with a strip of platinum foil running through it and dipping into water sharpened with sulphuric acid." + _G,
        "When hydrogen and oxygen meet beside powdered platinum they join with explosive force. Grove’s cell made them join quietly, in separate compartments, with the platinum helping each step, and the work they did flowed away as an electric current. He showed that other fuels would serve as well, among them carbon monoxide, ethylene and ethane, and even sulphur and phosphorus." + _G,
        "His invention was given the name it bears today in 1889, when Ludwig Mond and Langer called it a fuel cell, and in 1894 the German chemist Ostwald foresaw that it would one day take the place of the engines that burn their fuel." + _G,
        "## From Grove to the hydrogen age",
        "In the twentieth century the American space programme chose the hydrogen and oxygen cell, which gave both power and drinking water to the astronauts, and the Gemini and Apollo craft relied on cells grown from Grove’s idea." + _G,
        "Today fuel cells drive cars, buses, boats, forklift trucks and submarines. In Japan, units the size of a fridge-freezer make power for homes, and one kind of breath-test for alcohol works on the same principle. Hydrogen made from water with the power of the sun and the wind could feed them without making carbon dioxide." + _G,
        "Grove himself once remarked that science generally ceased to interest him as it became useful. The world has found his idea very useful indeed." + _G,
        "## Swansea remembers",
        "Grove was taught first at home by private tutors, chief among them the Reverend Eli Griffiths. The Swansea Literary and Philosophical Society, which he helped to found, grew into the Royal Institution of South Wales, a body still alive today, and a statue and a plaque now honour him in his home town." + _G,
        "When the chemist Sir John Meurig Thomas wrote of him for the Cymmrodorion, he called Grove one of the very few Welshmen who made major and everlasting contributions to the physical sciences, and said that, like Grove, he too had begun his own life in science in Swansea." + _G,
    ],
    cy=[
        "## Sut roedd y batri nwy’n gweithio",
        "Soniai llythyr Grove at Faraday am ‘bentwr foltaidd chwilfrydig’. Fe’i gwnaed o diwbiau o ocsigen a hydrogen ochr yn ochr, pob un â llain o ffoil platinwm yn rhedeg drwyddo ac yn trochi i ddŵr wedi’i fileinio ag asid sylffwrig." + _G,
        "Pan fydd hydrogen ac ocsigen yn cyfarfod wrth ymyl platinwm mân maent yn uno â grym ffrwydrol. Gwnâi cell Grove iddynt uno’n dawel, mewn adrannau ar wahân, â’r platinwm yn helpu pob cam, a llifai’r gwaith a wnaent i ffwrdd fel cerrynt trydan. Dangosodd y byddai tanwyddau eraill yn gwneud y tro hefyd, yn eu plith carbon monocsid, ethylen ac ethan, a hyd yn oed sylffwr a ffosfforws." + _G,
        "Cafodd ei ddyfais yr enw sydd arni heddiw yn 1889, pan alwodd Ludwig Mond a Langer hi’n fuel cell, sef cell danwydd, ac yn 1894 rhagwelodd y cemegydd Almaenig Ostwald y byddai un dydd yn cymryd lle’r peiriannau sy’n llosgi eu tanwydd." + _G,
        "## O Grove i oes yr hydrogen",
        "Yn yr ugeinfed ganrif dewisodd rhaglen ofod America y gell hydrogen ac ocsigen, a roddai bŵer a dŵr yfed i’r gofodwyr, ac roedd llongau Gemini ac Apollo yn dibynnu ar gelloedd a dyfodd o syniad Grove." + _G,
        "Heddiw mae celloedd tanwydd yn gyrru ceir, bysiau, cychod, wagenni fforch godi a llongau tanfor. Yn Japan mae unedau maint oergell-rewgell yn gwneud pŵer i gartrefi, ac mae un math o brawf anadl am alcohol yn gweithio ar yr un egwyddor. Gallai hydrogen a wneir o ddŵr â phŵer yr haul a’r gwynt eu bwydo heb greu carbon deuocsid." + _G,
        "Dywedodd Grove ei hun unwaith fod gwyddoniaeth fel arfer yn peidio â’i ddiddori wrth iddi ddod yn ddefnyddiol. Mae’r byd wedi cael ei syniad yn ddefnyddiol dros ben." + _G,
        "## Abertawe’n cofio",
        "Cafodd Grove ei addysg gyntaf gartref gan diwtoriaid preifat, yn bennaf y Parchedig Eli Griffiths. Tyfodd Cymdeithas Lenyddol ac Athronyddol Abertawe, y bu’n helpu i’w sefydlu, yn Sefydliad Brenhinol De Cymru, corff sy’n dal yn fyw heddiw, ac mae cerflun a phlac yn ei anrhydeddu yn ei dref enedigol." + _G,
        "Pan ysgrifennodd y cemegydd Syr John Meurig Thomas amdano i’r Cymmrodorion, galwodd Grove yn un o’r ychydig iawn o Gymry a wnaeth gyfraniadau mawr a pharhaol i’r gwyddorau ffisegol, a dywedodd ei fod yntau, fel Grove, wedi dechrau ei fywyd mewn gwyddoniaeth yn Abertawe." + _G,
    ],
)

_H = "[[cite:f1b-lime-hospitality]]"
_P = "[[cite:f1b-lime-peace]]"
ADD["event:The Llangollen International Eisteddfod"] = dict(
    en=[
        "## A bed in every village",
        "From the start Llangollen took its visitors into its homes. In 1947 the organisers gave every competitor free food and lodging, and paid their travel from the moment they landed in Britain. The Hospitality Committee that saw to it all was made up entirely of women." + _H,
        "About a thousand beds were needed that first year, and by the middle of the 1950s as many as 5,000. Choirs slept in homes, halls and schoolrooms in Llangollen and the villages around, and the search for beds reached beyond Chester and out towards Shrewsbury and Bala. Householders were offered a small payment, and often refused it." + _H,
        "Friendships grew that have lasted for generations, with letters and gifts going back and forth. Each group from overseas was given a local host to look after it, and the welcome gave the Welsh tourist board its slogan: ‘Llangollen, where Wales welcomes the world’." + _H,
        "## A message of peace",
        "Since 1949 the children of the town have sent out a message of peace from the Eisteddfod stage. The idea came from the Reverend Gwilym Davies, whose message from the children of Wales to the children of the world was first given at the Urdd Eisteddfod in 1922." + _P,
        "The first to give it at Llangollen was Llinos Roberts, a pupil of Ysgol Dinas Brân, who spoke in Welsh costume and in Welsh and English before an audience of 6,000 or more in the great tent. After 1983 whole schools wrote and performed the message, and it is now at the heart of the festival’s Children’s Day." + _P,
    ],
    cy=[
        "## Gwely ym mhob pentref",
        "O’r dechrau, croesawodd Llangollen ei hymwelwyr i’w chartrefi. Yn 1947 rhoddodd y trefnwyr fwyd a llety am ddim i bob cystadleuydd, a thalu am eu taith o’r funud y glanient ym Mhrydain. Menywod yn unig oedd ar y Pwyllgor Croeso a drefnai’r cyfan." + _H,
        "Roedd angen tua mil o welyau y flwyddyn gyntaf honno, ac erbyn canol y 1950au hyd at 5,000. Cysgai’r côrau mewn cartrefi, neuaddau ac ystafelloedd ysgol yn Llangollen a’r pentrefi cyfagos, ac âi’r chwilio am welyau y tu hwnt i Gaer ac allan tua’r Amwythig a’r Bala. Cynigid tâl bach i’r teuluoedd, ac yn aml gwrthodent ef." + _H,
        "Tyfodd cyfeillgarwch sydd wedi para am genedlaethau, â llythyrau ac anrhegion yn mynd yn ôl ac ymlaen. Câi pob grŵp o dramor westeiwr lleol i ofalu amdano, a rhoddodd y croeso ei slogan i fwrdd croeso Cymru: ‘Llangollen, lle mae Cymru’n croesawu’r byd’." + _H,
        "## Neges heddwch",
        "Ers 1949 mae plant y dref wedi anfon neges heddwch o lwyfan yr Eisteddfod. Daeth y syniad gan y Parchedig Gwilym Davies, y rhoddwyd ei neges gan blant Cymru i blant y byd gyntaf yn Eisteddfod yr Urdd yn 1922." + _P,
        "Y gyntaf i’w rhoi yn Llangollen oedd Llinos Roberts, disgybl yn Ysgol Dinas Brân, a lefarodd mewn gwisg Gymreig ac yn Gymraeg a Saesneg o flaen cynulleidfa o 6,000 a mwy yn y babell fawr. Ar ôl 1983 byddai ysgolion cyfan yn llunio ac yn perfformio’r neges, ac mae bellach wrth galon Diwrnod y Plant yr ŵyl." + _P,
    ],
)

_O = "[[cite:f1b-dwb-owain]]"
ADD["event:The king who became prince"] = dict(
    en=[
        "## Building a kingdom",
        "Owain’s greatness was built over many years. In the 1120s, with his elder brother Cadwallon, he helped his ageing father, Gruffudd ap Cynan, to restore the prosperity of Gwynedd, and together they added to it the cantrefs of Meirionnydd, Rhos, Rhufoniog and Dyffryn Clwyd." + _O,
        "He became king in full on his father’s death in 1137. The year before, he had joined Gruffudd ap Rhys and others to beat the Normans at Crug Mawr, and in the years that followed Mold and its lands submitted to him in 1146, and Tegeingl and Iâl were joined to Gwynedd in 1149." + _O,
        "## No ordinary vassal",
        "After Henry II’s campaign of 1157 Owain did homage to Henry, judging wisely the great power of the new Angevin kings. Yet he never saw himself as an ordinary vassal, as his firm stand over the choosing of the bishops of Bangor shows. After the rising of all Wales in 1165 he pulled down the king’s castles in Tegeingl and set the power of Aberffraw once more along the estuary of the Dee." + _O,
        "## Praised by the poets",
        "The poets of his court sang his praise. Gwalchmai ap Meilyr, whose father Meilyr had sung to Gruffudd ap Cynan, celebrated Owain’s campaigns in the south in 1136–38 and left a remarkable account of the battle of Tal Moelfre in 1157.[[cite:f1b-dwb-gwalchmai]]",
        "When Owain died on 28 November 1170 and was buried in the cathedral church of Bangor, Cynddelw Brydydd Mawr, the leading court poet of the age, sang his elegy, which shows his gifts at their height. Cynddelw went on to sing to the princes of Gwynedd, Powys and Deheubarth alike, the first poet known to take the whole of Wales as his field.[[cite:f1b-dwb-cynddelw,f1b-dwb-owain]]",
        "The praise of the poets, and of public men who had no reason to favour him, rings true. The Dictionary of Welsh Biography holds that the growth of the arts of peace and war in twelfth-century Wales was owed in large measure to the genius of ‘Owain the Great’." + _O,
    ],
    cy=[
        "## Adeiladu teyrnas",
        "Adeiladwyd mawredd Owain dros flynyddoedd lawer. Yn y 1120au, gyda’i frawd hŷn Cadwallon, helpodd ei dad oedrannus, Gruffudd ap Cynan, i adfer ffyniant Gwynedd, a chyda’i gilydd ychwanegwyd ati gantrefi Meirionnydd, Rhos, Rhufoniog a Dyffryn Clwyd." + _O,
        "Daeth yn frenin llawn ar farwolaeth ei dad yn 1137. Y flwyddyn cynt roedd wedi ymuno â Gruffudd ap Rhys ac eraill i drechu’r Normaniaid yng Nghrug Mawr, ac yn y blynyddoedd wedyn ymostyngodd yr Wyddgrug a’i thiroedd iddo yn 1146, ac ychwanegwyd Tegeingl ac Iâl at Wynedd yn 1149." + _O,
        "## Nid fassal cyffredin",
        "Wedi ymgyrch Harri II yn 1157 gwnaeth Owain wrogaeth i Harri, gan bwyso’n ddoeth rym mawr y brenhinoedd Angefin newydd. Eto nid ystyriai ei hun yn fassal cyffredin, fel y dengys ei safiad cadarn dros ddewis esgobion Bangor. Wedi gwrthryfel Cymru gyfan yn 1165 dymchwelodd gestyll y brenin yn Nhegeingl a sefydlu grym Aberffraw unwaith eto ar hyd aber Dyfrdwy." + _O,
        "## Wedi’i foli gan y beirdd",
        "Canodd beirdd ei lys ei glod. Dathlodd Gwalchmai ap Meilyr, y bu ei dad Meilyr yn canu i Ruffudd ap Cynan, ymgyrchoedd Owain yn y de yn 1136–38, a gadawodd ddisgrifiad hynod o frwydr Tal Moelfre yn 1157.[[cite:f1b-dwb-gwalchmai]]",
        "Pan fu farw Owain ar 28 Tachwedd 1170 a’i gladdu yn eglwys gadeiriol Bangor, canodd Cynddelw Brydydd Mawr, prif fardd llys yr oes, ei farwnad, sy’n dangos ei ddawn ar ei huchaf. Aeth Cynddelw ymlaen i ganu i dywysogion Gwynedd, Powys a Deheubarth fel ei gilydd, y bardd cyntaf y gwyddys iddo gymryd Cymru gyfan yn faes iddo.[[cite:f1b-dwb-cynddelw,f1b-dwb-owain]]",
        "Mae clod y beirdd, a chlod gwŷr cyhoeddus nad oedd ganddynt reswm i’w ffafrio, yn canu’n wir. Barn y Bywgraffiadur yw mai i athrylith ‘Owain Fawr’ i raddau helaeth y mae’r diolch am dwf celfyddydau heddwch a rhyfel yng Nghymru’r ddeuddegfed ganrif." + _O,
    ],
)
