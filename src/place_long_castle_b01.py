"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b01:
Chirk Castle (place id "chirk", place-chirk.html), Castell Coch (new place "castell-coch" in places2.py), Holt Castle
(new place "holt-castle" in places2.py) and Powis Castle (place id "powis", place-powis.html). Same format as
src/place_long.py. The old LONG/GROW text for Chirk and Powis was rewritten whole here and taken out of
place_long_glyndwr_b.py, place_grow_glyndwr_b.py, place_long_medieval_c.py and place_grow_medieval_c.py (their CITES stay).

New sources, prefix cb01-, each opened and read on 23 November 2026: Margaret Mahler, A History of Chirk Castle and
Chirkland (1912); Thomas Pennant, Tours in Wales, vol. I (1883 edition); Samuel Lewis, A Topographical Dictionary of Wales
(1849, British History Online: Chirk, Holt, Welshpool, Whitchurch); J. E. Lloyd, A History of Wales (1911), vol. II;
J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874), vol. I; G. T. Clark's description of Castell
Coch (1850s, printed with his Caerphilly); Cadw's full listed-building reports 598 (Chirk), 7746 (Powis) and 13644
(Castell Coch) and its page "More about Castell Coch"; Cadw listed building 1595 (Holt) and Rick Turner and Chris
Jones-Jenkins, "The history and digital reconstruction of Holt Castle", Archaeologia Cambrensis 165 (2016). Older keys
(lp-, g24-, g27-, g73-, cp-, cf- ...) are reused for what their notes say. Left out for want of a source that could be
opened: the Castell Coch vineyard. Holt's surrender date differs between sources (Oct 1646 / Jan 1647); the page says so.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_MAH = ("Margaret Mahler (London: G. Bell and Sons, 1912); Internet Archive", "Margaret Mahler (Llundain: G. Bell and Sons, 1912); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")

# ---------- Chirk ----------
_s("cb01-mahler-early", "Mahler, Chirkland", "Mahler, Chirkland",
   "A History of Chirk Castle and Chirkland, pp. 1–13: Introductory; Traces of two early castles", *_MAH,
   "The Anglo-Norman History of Fulk Fitz Warine says William Peverel, in Henry I’s reign, built a tower ‘on the water of "
   "Keyroc (Ceiriog)’; a mound in a private garden in the village is thought to be its motte; the Pipe Roll of 1213 has a "
   "payment for a bretasche (timber tower) for the castle of Chirk; a survey of Chirkland of 1391–2 names a castle in the "
   "township of Crogen Iddon, south of the Ceiriog, and a record of 1398 calls Castle Mill ‘the mill of Crogen’, so Castell "
   "Crogen did not stand where the present castle stands; by Brut y Tywysogion, in 1202 Elise ap Madog was given ‘the castle "
   "of Crogen with seven small townships’; ‘Crogen’ became an English word for a warrior of desperate courage; Chirkland "
   "first appears by name in the Pipe Rolls of 1163.",
   "Dywed The History of Fulk Fitz Warine, cerdd Eingl-Normanaidd, i William Peverel godi tŵr ‘ar ddŵr Keyroc (Ceiriog)’ yn "
   "nheyrnasiad Harri I; credir mai ei fwnt yw twmpath mewn gardd breifat yn y pentref; mae taliad am bretasche (tŵr pren) i "
   "gastell y Waun yn Rhôl y Pib am 1213; mae arolwg o’r Waun yn 1391–2 yn enwi castell yn nhrefgordd Crogen Iddon, i’r de o "
   "Geiriog, a chofnod o 1398 yn galw Castle Mill yn ‘felin Crogen’, felly nid ar safle’r castell presennol y safai Castell "
   "Crogen; yn ôl Brut y Tywysogion, yn 1202 rhoddwyd i Elise ap Madog ‘gastell Crogen gyda saith trefgordd fechan’; aeth "
   "‘Crogen’ yn air Saesneg am filwr o ddewrder enbyd; mae’r enw Chirkland i’w weld gyntaf yn Rholiau’r Pib yn 1163.",
   _AO + "ahistorychirkca00mahlgoog")
_s("cb01-mahler-mortimers", "Mahler, Chirkland", "Mahler, Chirkland",
   "A History of Chirk Castle and Chirkland, pp. 29–41: Chirkland under the Mortimers", *_MAH,
   "In 1236 Gruffudd ap Madog had Chirkland as part of northern Powys; from 1257 he held to the Welsh side until his death "
   "in 1269; the old story that his young sons were given as wards to Roger Mortimer and John de Warenne and never came "
   "home is disproved: all four sons, Madog, Llywelyn, Owain and Gruffudd, grew up and inherited; Gruffudd had Glyndyfrdwy "
   "and was the ancestor of Owain Glyndŵr; Edward I granted Chirkland to Roger Mortimer at Shrewsbury on 2 June 1282, on "
   "the forfeiture of Llywelyn Fychan; the poet Llygad Gŵr sang an ode to Llywelyn ap Gruffudd ap Madog as ‘the dragon of "
   "Chirk’; Roger Mortimer of Chirk (about 1256–1326) was made the king’s lieutenant and justice of Wales, and in January "
   "1308 was given the custody of all Wales with Caernarfon castle; he took up arms against the Despensers in 1321, "
   "surrendered at Shrewsbury in 1322 and died in the Tower on 3 August 1326; Chirk then went to the Earl of Arundel; "
   "Powel says Roger Mortimer ‘builded the castle of Chirk’, and the castle is of the Edwardian type.",
   "Yn 1236 cafodd Gruffudd ap Madog y Waun yn rhan o ogledd Powys; o 1257 safodd gydag ochr y Cymry hyd ei farw yn 1269; "
   "mae’r hen stori i’w feibion ifanc gael eu rhoi’n wardiaid i Roger Mortimer a John de Warenne heb ddod adref byth wedi’i "
   "gwrthbrofi: tyfodd y pedwar mab, Madog, Llywelyn, Owain a Gruffudd, i fyny ac etifeddu; cafodd Gruffudd Lyndyfrdwy a bu’n "
   "gyndad i Owain Glyndŵr; rhoddodd Edward I y Waun i Roger Mortimer yn Amwythig ar 2 Mehefin 1282, wedi fforffedu tir "
   "Llywelyn Fychan; canodd y bardd Llygad Gŵr awdl i Lywelyn ap Gruffudd ap Madog fel ‘draig y Waun’; gwnaed Roger "
   "Mortimer o’r Waun (tua 1256–1326) yn rhaglaw’r brenin ac yn ustus Cymru, ac yn Ionawr 1308 cafodd ofal Cymru gyfan gyda "
   "chastell Caernarfon; cododd yn erbyn y Despenseriaid yn 1321, ildiodd yn Amwythig yn 1322 a bu farw yn y Tŵr ar 3 Awst "
   "1326; aeth y Waun wedyn i Iarll Arundel; dywed Powel mai Roger Mortimer ‘a adeiladodd gastell y Waun’, ac mae’r castell "
   "o’r math Edwardaidd.",
   _AO + "ahistorychirkca00mahlgoog")
_s("cb01-mahler-later", "Mahler, Chirkland", "Mahler, Chirkland",
   "A History of Chirk Castle and Chirkland, pp. 82–109, 136–143: the fifteenth century; Henry VII’s charter", *_MAH,
   "In 1401 a pardon was granted to the people of the Earl of Arundel’s lordship of Chirk and Chirkland after the rising of "
   "Owain Glyndŵr; the Chirk estates were said to be so wasted that the king lent the earl money in 1405; in 1422 the "
   "constable of Chirk castle was told to send fifteen French prisoners from the castle to London; in 1439 the castle and "
   "lordship were granted to Henry Beaufort, Bishop of Winchester; in 1475 Edward IV granted them to Sir William Stanley, "
   "whose action decided Bosworth in Henry Tudor’s favour and who then repaired the castle, which had suffered heavily in the wars; after Stanley’s fall Henry VII gave the people of Chirkland a charter freeing "
   "them from Henry IV’s laws that barred Welshmen from holding land or office in English towns; Elizabeth gave Chirkland "
   "to Robert Dudley, Earl of Leicester, who held it in 1577; after his death it passed to Lord St John of Bletso, whose son "
   "sold it in 1595 to Sir Thomas Myddelton, who with Rowland Heylin brought out in 1630 the first popular Welsh Bible.",
   "Yn 1401 rhoddwyd pardwn i bobl arglwyddiaeth Iarll Arundel yn y Waun wedi gwrthryfel Owain Glyndŵr; dywedid bod ystadau’r "
   "Waun wedi’u difetha cymaint nes i’r brenin roi benthyg arian i’r iarll yn 1405; yn 1422 gorchmynnwyd cwnstabl castell y "
   "Waun i anfon pymtheg o garcharorion Ffrengig o’r castell i Lundain; yn 1439 rhoddwyd y castell a’r arglwyddiaeth i Harri "
   "Beaufort, Esgob Caerwynt; yn 1475 rhoddodd Edward IV hwy i Syr William Stanley, a benderfynodd frwydr Bosworth o blaid Harri Tudur ac a atgyweiriodd y castell wedyn, wedi iddo ddioddef yn drwm yn y rhyfeloedd; wedi "
   "cwymp Stanley rhoddodd Harri VII siarter i bobl y Waun yn eu rhyddhau o ddeddfau Harri IV a waharddai Gymry rhag dal tir "
   "neu swydd mewn trefi Seisnig; rhoddodd Elisabeth y Waun i Robert Dudley, Iarll Caerlŷr, a’i daliai yn 1577; wedi ei farw "
   "aeth i’r Arglwydd St John o Bletso, a’i fab a’i gwerthodd yn 1595 i Syr Thomas Myddelton, a gyhoeddodd gyda Rowland "
   "Heylin yn 1630 y Beibl Cymraeg poblogaidd cyntaf.",
   _AO + "ahistorychirkca00mahlgoog")
_s("cb01-mahler-war", "Mahler, Chirkland", "Mahler, Chirkland",
   "A History of Chirk Castle and Chirkland, pp. 163–195: Chirk and the Civil War", *_MAH,
   "Sir Thomas Myddelton took Parliament’s side from the start; in January 1643 Colonel Ellis seized Chirk Castle for the King "
   "and Sir John Watts was made governor; in June 1643 Parliament made Myddelton Sergeant Major-General for the six counties of North Wales; shortly before Christmas 1644 Myddelton besieged his own castle for three days, "
   "and, by the Royalist newspaper, would not batter it with cannon ‘because it was his own house’; Watts wrote to Prince "
   "Rupert on 25 December that the attackers had worked at the wall under planks and tables and that ‘my stones beat them "
   "off’; in September 1645 Charles I slept one night at Chirk Castle, and the bed he slept in is pictured in the book; early in 1646 Watts left the castle and Myddelton was "
   "made its governor; in August 1659, after Sir George Booth’s rising, General Lambert brought a mortar against the castle, "
   "which surrendered at ten in the morning of 24 August, held by Thomas Myddelton, the general’s son; Parliament ordered it "
   "to be made untenable, and one side was pulled down; Charles II later gave the governor a silver-mounted cabinet, still in "
   "the gallery.",
   "Safodd Syr Thomas Myddelton gyda’r Senedd o’r dechrau; yn Ionawr 1643 cipiodd y Cyrnol Ellis gastell y Waun dros y Brenin "
   "a gwnaed Syr John Watts yn llywodraethwr; ym Mehefin 1643 gwnaeth y Senedd Myddelton yn Uwchfrigadydd dros chwe sir Gogledd Cymru; ychydig cyn Nadolig 1644 bu Myddelton yn gwarchae ar ei gastell ei hun am dri "
   "diwrnod, ac yn ôl papur newydd y Brenhinwyr ni fynnai ei bwnio â magnelau ‘am mai ei dŷ ei hun ydoedd’; ysgrifennodd Watts "
   "at y Tywysog Rupert ar 25 Rhagfyr fod yr ymosodwyr wedi gweithio ar y mur dan blanciau a byrddau ac mai ‘fy ngherrig a’u "
   "curodd yn ôl’; ym Medi 1645 cysgodd Siarl I un noson yng nghastell y Waun, ac mae llun o’r gwely y cysgodd ynddo yn y llyfr; yn gynnar yn 1646 gadawodd Watts y castell a "
   "gwnaed Myddelton yn llywodraethwr; yn Awst 1659, wedi gwrthryfel Syr George Booth, daeth y Cadfridog Lambert â morter yn "
   "erbyn y castell, ac fe ildiodd am ddeg o’r gloch fore 24 Awst, a Thomas Myddelton, mab y cadfridog, yn ei ddal; "
   "gorchmynnodd y Senedd ei wneud yn ddiamddiffyn, a thynnwyd un ochr i lawr; rhoddodd Siarl II gabinet ag arian arno i’r "
   "llywodraethwr wedyn, ac mae’n dal yn yr oriel.",
   _AO + "ahistorychirkca00mahlgoog")
_s("cb01-lloyd-dragon", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 747–748 and note 186", *_LLOYD,
   "North of the Tanat, Powys Fadog was held by the four sons of Gruffudd ap Madog, who in 1270 submitted their mother’s "
   "settlement to Llywelyn ap Gruffudd ‘then prince of Wales’ for his approval; in an ode the poet Llygad Gŵr calls "
   "Llywelyn ap Gruffudd ap Madog ‘dreic y weun’ (the Dragon of Chirk), with his exploits in the Ceiriog valley and "
   "against Whittington and Ellesmere; he held Glyndyfrdwy too, and Llanarmon and Lledrod in Cynllaith.",
   "I’r gogledd o Danat daliwyd Powys Fadog gan bedwar mab Gruffudd ap Madog, a gyflwynodd setliad eu mam i Lywelyn ap "
   "Gruffudd ‘tywysog Cymru ar y pryd’ yn 1270 i’w gymeradwyo; mewn awdl mae’r bardd Llygad Gŵr yn galw Llywelyn ap Gruffudd ap "
   "Madog yn ‘dreic y weun’ (draig y Waun), gyda’i gampau yn Nyffryn Ceiriog ac yn erbyn y Drewen (Whittington) ac "
   "Ellesmere; daliai Lyndyfrdwy hefyd, a Llanarmon a Lledrod yng Nghynllaith.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb01-cadw-chirk", "Cadw, listed building 598", "Cadw, adeilad rhestredig 598",
   "Chirk Castle: full report for listed buildings (598, Grade I)", *_CADW,
   "On a bluff over the Ceiriog valley; probably begun soon after 1295 for Roger Mortimer for the new lordship of Chirkland, "
   "on lands that had been the princedom of Llywelyn ap Gruffudd ap Madog; the plan probably by Master James of St George, "
   "as it resembles Beaumaris and Harlech; the first great stage of building probably ran until Mortimer’s fall in 1322; "
   "Arundels, Beauforts, Sir William Stanley about 1475, large repairs before 1529, Robert Dudley from 1563, Thomas "
   "Myddelton from 1595; the upper parts of the towers were probably pulled down in 1659; the east range was rebuilt in "
   "1673–8; Joseph Turner remodelled the state rooms in 1766–78; A. W. N. Pugin worked here in the 1840s with J. G. Crace, "
   "and E. W. Pugin after him; Blomfield restored the chapel in 1894; Lord Howard de Walden did more in 1912–13; bought for "
   "the nation in 1978. A hollow square with bold round towers at each corner and in the middle of each side; the west side of the "
   "courtyard is still largely medieval, of about 1300, with the medieval Adam Tower; the long gallery in the east wing, "
   "30 m long, was begun in 1670 and finished in 1678; one inner door bears the cut date 1669 and the letters TM.",
   "Ar glogwyn uwchben Dyffryn Ceiriog; dechreuwyd yn fuan wedi 1295 i Roger Mortimer, yn ôl pob tebyg, ar gyfer arglwyddiaeth "
   "newydd y Waun, ar diroedd a fu’n dywysogaeth Llywelyn ap Gruffudd ap Madog; y cynllun gan Feistr James o St George yn ôl "
   "pob tebyg, gan ei fod yn debyg i Fiwmares a Harlech; parhaodd y cam mawr cyntaf hyd gwymp Mortimer yn 1322 mae’n debyg; "
   "teulu Arundel, y Beaufortiaid, Syr William Stanley tua 1475, atgyweirio mawr cyn 1529, Robert Dudley o 1563, Thomas "
   "Myddelton o 1595; tynnwyd rhannau uchaf y tyrau i lawr yn 1659 mae’n debyg; ailgodwyd y rhes ddwyreiniol yn 1673–8; "
   "ail-luniodd Joseph Turner yr ystafelloedd crand yn 1766–78; bu A. W. N. Pugin yn gweithio yma yn y 1840au gyda J. G. "
   "Crace, ac E. W. Pugin ar ei ôl; adferodd Blomfield y capel yn 1894; gwnaeth yr Arglwydd Howard de Walden ragor yn "
   "1912–13; prynwyd i’r genedl yn 1978. Sgwâr gwag gyda thyrau crwn cadarn ar bob cornel ac yng nghanol pob ochr; mae "
   "ochr orllewinol y cwrt yn ganoloesol gan mwyaf o hyd, o tua 1300, gyda Thŵr Adda canoloesol; dechreuwyd yr oriel hir yn "
   "yr adain ddwyreiniol, 30 m o hyd, yn 1670 a’i gorffen yn 1678; mae’r dyddiad 1669 a’r llythrennau TM wedi’u torri ar un o’r drysau mewnol.",
   _LB + "598")
_s("cb01-lewis-chirk", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Chirk", *_LEWIS,
   "Henry II gathered an army at Oswestry while Owain Gwynedd mustered at Corwen; in the Ceiriog valley the king set men to "
   "cut down the woods and a strong party of Welsh fell on them; harassed by Owain, he gave up his design; the place is "
   "called Adwy’r Beddau, ‘the pass of the graves’; John Myddelton told the Society of Antiquaries in 1729 that the front "
   "was 250 feet long, the court 165 by 100, with five round towers 50 feet across and Adam’s Tower 80 feet high, ‘the dungeon as deep as the walls of the castle are high’; William "
   "Maurice’s diary: 15 January 1643 the castle taken by Colonel Ellis; 20 November 1644 Myddelton and Mytton tried to "
   "surprise it by night; the king lay there in September 1645; 13 June 1646 Myddelton came first to his castle after it "
   "was deserted; in 1659 the western side and three of its towers were pulled down, and Sir Thomas Myddelton repaired the "
   "damage within a year.",
   "Casglodd Harri II fyddin yng Nghroesoswallt tra galwodd Owain Gwynedd ei wŷr ynghyd yng Nghorwen; yn Nyffryn Ceiriog rhoes "
   "y brenin ddynion i dorri’r coed a disgynnodd mintai gref o Gymry arnynt; wedi’i flino gan Owain, rhoddodd y gorau i’w "
   "gynllun; gelwir y fan yn Adwy’r Beddau; dywedodd John Myddelton wrth Gymdeithas yr Hynafiaethwyr yn 1729 fod y ffrynt yn "
   "250 troedfedd o hyd, y cwrt yn 165 wrth 100, gyda phum tŵr crwn 50 troedfedd ar draws a Thŵr Adda yn 80 troedfedd o "
   "uchder, ‘a’r dwnsiwn mor ddwfn ag yw muriau’r castell yn uchel’; dyddiadur William Maurice: 15 Ionawr 1643 cipiwyd y castell gan y Cyrnol Ellis; 20 Tachwedd 1644 ceisiodd "
   "Myddelton a Mytton ei synnu liw nos; lletyodd y brenin yno ym Medi 1645; 13 Mehefin 1646 daeth Myddelton i’w gastell am y "
   "tro cyntaf wedi i’r garsiwn ei adael; yn 1659 tynnwyd yr ochr orllewinol a thri o’i thyrau i lawr, a thrwsiodd Syr Thomas "
   "Myddelton y difrod o fewn blwyddyn.",
   _BHO + "pp241-248")
_s("cb01-pennant-chirk", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru", "Tours in Wales, vol. I, pp. 345–351: Chirk Castle", *_PEN,
   "The castle lies about a mile from the village, in the course of Offa’s Dyke, on the summit of a lofty hill projecting "
   "from the Berwyn; before it stood Castell Crogen, and the land around, Tref y Waun, belonged to the lords of Dinas Brân; "
   "Mortimer ‘became the founder of the castle’; Leland says Sir William Stanley ‘repayred it welle’; the castle ‘has much to "
   "boast of in its vast view into seventeen counties’; it is square, with round towers; after Lambert’s siege only one side, "
   "with three towers, was pulled down, which Sir Thomas Myddelton rebuilt in one year; a saloon fifty-six feet by "
   "twenty-seven and a gallery a hundred feet long filled with portraits.",
   "Saif y castell tua milltir o’r pentref, ar linell Clawdd Offa, ar gopa bryn uchel sy’n ymestyn o’r Berwyn; cyn hynny "
   "safai Castell Crogen, a pherthynai’r tir o’i gwmpas, Tref y Waun, i arglwyddi Dinas Brân; Mortimer ‘a fu’n sylfaenydd y "
   "castell’; dywed Leland i Syr William Stanley ei ‘atgyweirio’n dda’; mae gan y castell ‘lawer i ymffrostio ynddo yn ei olwg "
   "eang dros ddwy sir ar bymtheg’; mae’n sgwâr, gyda thyrau crwn; wedi gwarchae Lambert dim ond un ochr, gyda thri thŵr, a "
   "dynnwyd i lawr, ac ailgododd Syr Thomas Myddelton hi mewn blwyddyn; salŵn hanner cant a chwech wrth saith troedfedd ar "
   "hugain ac oriel gan troedfedd o hyd yn llawn portreadau.",
   _AO + "toursinwales01penn")

# ---------- Holt ----------
_s("cb01-pennant-holt", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru", "Tours in Wales, vol. I, pp. 259–271: Holt and Holt Castle", *_PEN,
   "Holt is joined to Farndon by a stone bridge of ten arches, dated 1345 on the Lady’s Arch; Thomas, Earl of Arundel, "
   "granted the town a charter in 1410 from his castle of Lyons; the castle stood close to the river, cut off by a vast foss "
   "hewn through soft red stone, which was quarried for the building; it had five bastions, each the base of a tower, and a "
   "great quay jutting into the Dee; John Norden surveyed it in 1620 while it was still whole; Pennant thought the Welsh "
   "Castell Lleon, ‘castle of the legion’, was mistaken by the English for llewod, lions; under the peace of 1267 the Dee "
   "was the boundary as far as ‘Castrum Leonum, or Holt’; Edward I gave Bromfield to John, Earl Warenne, by a grant dated "
   "at Rhuddlan on 7 October 1281, and Warenne began Holt Castle and left his son William to finish it; it passed to the "
   "Fitzalans in 1347; Richard II lodged treasure there; Henry VII granted it to Sir William Stanley, and on his fall found "
   "forty thousand marks in the castle; in 1534 Henry Fitzroy was given possession at its capital, Holt; Thomas Seymour made "
   "a magazine of arms there; in 1643 it was seized for Parliament and recovered by the Royalists; in 1645–6 Sir Richard Lloyd "
   "of Esclusham defended it vigorously. On Powysland (pp. 261–262): driven from Pengwern, or Shrewsbury, the princes of Powys moved their seat to Mathrafal in the vale of Meifod, and from then the kingdom was called that of Powys or of Mathrafal.",
   "Mae Holt wedi’i chysylltu â Farndon gan bont gerrig o ddeg bwa, â’r dyddiad 1345 ar Fwa’r Arglwyddes; rhoddodd Thomas, "
   "Iarll Arundel, siarter i’r dref yn 1410 o’i gastell Lyons; safai’r castell yn ymyl yr afon, wedi’i dorri ymaith gan ffos "
   "anferth wedi’i naddu trwy garreg goch feddal, a gloddiwyd i’w adeiladu; roedd ganddo bum bastiwn, pob un yn sail i dŵr, "
   "a chei mawr yn ymwthio i afon Dyfrdwy; arolygodd John Norden ef yn 1620 pan oedd yn dal yn gyfan; tybiai Pennant i’r "
   "Saeson gamgymryd y Gymraeg Castell Lleon, ‘castell y lleng’, am lewod; dan heddwch 1267 Dyfrdwy oedd y ffin hyd "
   "‘Castrum Leonum, neu Holt’; rhoddodd Edward I Faelor Gymraeg i John, Iarll Warenne, trwy grant o Ruddlan ar 7 Hydref "
   "1281, a dechreuodd Warenne gastell Holt gan adael i’w fab William ei orffen; aeth i deulu Fitzalan yn 1347; cadwodd "
   "Rhisiart II drysor yno; rhoddodd Harri VII ef i Syr William Stanley, ac wedi ei gwymp cafodd ddeugain mil o farciau yn y "
   "castell; yn 1534 cafodd Harri Fitzroy feddiant yn ei brifddinas, Holt; gwnaeth Thomas Seymour stordy arfau yno; yn 1643 "
   "cipiwyd ef dros y Senedd ac adenillwyd ef gan y Brenhinwyr; yn 1645–6 amddiffynnodd Syr Richard Lloyd o Esclusham ef yn "
   "egnïol. Am Bowys (tt. 261–262): wedi’u gyrru o Bengwern, neu Amwythig, symudodd tywysogion Powys eu llys i Fathrafal yn Nyffryn Meifod, ac o hynny ymlaen gelwid y deyrnas yn deyrnas Powys neu Fathrafal.",
   _AO + "toursinwales01penn")
_s("cb01-lewis-holt", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Holt", *_LEWIS,
   "Some antiquaries held that a Roman outpost of Deva stood here and that the castle took from it the Welsh name Castell "
   "Lleon, which under Earl Warenne became ‘the Castle of Lions’; the castle gave rise to the borough; Richard II stored "
   "plate and jewels worth 200,000 marks and 100,000 marks in money here, delivered with the fortress to Bolingbroke in 1399; "
   "the 1410 charter of Thomas, Earl of Arundel, kept the town’s privileges for Englishmen only; Sir William Stanley "
   "repaired and altered the castle at great expense; Thomas Seymour gathered a great store of arms here before his fall in "
   "1549; in 1643 it was taken for Parliament by Sir William Brereton and Sir Thomas Myddelton and soon retaken; Sir Richard "
   "Lloyd of Esclusham defended it valiantly against Major-General Mytton until it was surrendered on honourable terms in "
   "January 1647, and it was then demolished by order of Parliament; by an act of Henry VIII, ‘Leon, otherwise Holt’ shared "
   "with Denbigh and Ruthin in returning a member of parliament; the bridge of ten arches was built in 1345. The charter "
   "shut out the Welsh, ‘who were ever on the alert to throw off the English yoke’; Holt stands on a gentle rise on the west "
   "bank of the Dee, just above where the Alun joins it; the church of St Chad was built in the reign of Henry VII; the "
   "castle was a strong pentagonal fortress on the top of a rock, ringed on three sides by a broad moat dug in quarrying "
   "stone for it and on the fourth by the Dee; four angles had massive round bastions with slender turrets, and the fifth "
   "angle and the entrance had square towers, one the keep, the gate guarded by a drawbridge and portcullis; coins of "
   "Antoninus and other emperors have been found here.",
   "Daliai rhai hynafiaethwyr fod allbost Rhufeinig i Deva yma ac i’r castell gael ohono’r enw Cymraeg Castell Lleon, a aeth "
   "dan Iarll Warenne yn ‘Gastell y Llewod’; y castell a roes fod i’r fwrdeistref; cadwodd Rhisiart II blât a gemau gwerth "
   "200,000 o farciau a 100,000 o farciau mewn arian yma, a’u rhoi gyda’r gaer i Bolingbroke yn 1399; cadwodd siarter 1410 "
   "Thomas, Iarll Arundel, freintiau’r dref i Saeson yn unig; atgyweiriodd Syr William Stanley y castell a’i newid ar gost "
   "fawr; casglodd Thomas Seymour stôr mawr o arfau yma cyn ei gwymp yn 1549; yn 1643 cipiwyd ef dros y Senedd gan Syr William "
   "Brereton a Syr Thomas Myddelton a’i adennill yn fuan; amddiffynnodd Syr Richard Lloyd o Esclusham ef yn wrol yn erbyn yr "
   "Uwchfrigadydd Mytton nes ei ildio ar delerau anrhydeddus yn Ionawr 1647, a’i ddymchwel wedyn ar orchymyn y Senedd; trwy "
   "ddeddf gan Harri VIII rhannodd ‘Leon, neu Holt’ gyda Dinbych a Rhuthun yr hawl i ethol aelod seneddol; codwyd y bont "
   "ddeg bwa yn 1345. Cadwai’r siarter y Cymry allan, ‘a oedd bob amser ar eu gwyliadwriaeth i daflu iau’r Saeson’; saif "
   "Holt ar godiad tir ysgafn ar lan orllewinol Dyfrdwy, ychydig uwchlaw lle mae Alun yn ymuno â hi; codwyd eglwys Sant Chad "
   "yn nheyrnasiad Harri VII; caer bumochrog gref ar ben craig oedd y castell, â ffos lydan a gloddiwyd wrth chwarela "
   "cerrig iddo ar dair ochr a Dyfrdwy ar y bedwaredd; roedd tyrau crwn cadarn â thyredau main ar bedair cornel, a thyrau "
   "sgwâr ar y bumed gornel ac wrth y fynedfa, un yn orthwr, a’r porth wedi’i warchod gan bont godi a phorthcwlis; cafwyd "
   "darnau arian Antoninus ac ymerawdwyr eraill yma.",
   _BHO + "pp418-430")
_s("cb01-phil-holt", "Phillips, Civil War in Wales", "Phillips, y Rhyfel Cartref yng Nghymru",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 179, 288, 328, 362–363, 380: Holt", *_PHIL,
   "On 7 November 1643 Brereton and Myddelton left Nantwich, joined Sir George Booth’s Lancashire men and fell on Holt, "
   "whose bridge over the Dee was a pass of great importance; the town and castle were held for the King under young John "
   "Robinson of Gwersyllt, with about 1,000 horse and 700 foot; the bridge and part of the town were won, but the Royalists "
   "who fell back into the castle ‘stoutly defended and kept’ it (p. 179). In 1645 Colonel Robinson, Governor of Holt Castle, "
   "was ordered by Prince Maurice to try to relieve Beeston (p. 288). In September 1645 a party under Sir Marmaduke Langdale "
   "marched all night to Holt Castle, where Sir Richard Lloyd of Wrexham, the King’s Attorney-General for North Wales, "
   "commanded (p. 328). In 1646 Holt, ‘naturally a very strong fortress’ with a small garrison under Sir Richard Lloyd of "
   "Esclusham, who had entertained the King at Wrexham in 1643, was besieged after the fall of Chester; a letter said "
   "‘Starving is the only way that we can use against that place’ (pp. 362–363); it did not yield in April, as Whitelock "
   "says, but held out many more months against Colonel Carter, with many sallies and relief, until it capitulated "
   "towards the end of October (p. 380).",
   "Ar 7 Tachwedd 1643 gadawodd Brereton a Myddelton Nantwich, ymuno â gwŷr Swydd Gaerhirfryn dan Syr George Booth a "
   "disgyn ar Holt, y mae ei phont dros Ddyfrdwy’n fwlch o bwys mawr; daliwyd y dref a’r castell dros y Brenin dan y John "
   "Robinson ifanc o Wersyllt, gyda thua 1,000 o farchogion a 700 o wŷr traed; enillwyd y bont a rhan o’r dref, ond y "
   "Brenhinwyr a giliodd i’r castell a’i ‘amddiffynnodd a’i gadw’n gadarn’ (t. 179). Yn 1645 gorchmynnodd y Tywysog Maurice "
   "i’r Cyrnol Robinson, Llywodraethwr Castell Holt, geisio achub Beeston (t. 288). Ym Medi 1645 gorymdeithiodd mintai dan "
   "Syr Marmaduke Langdale drwy’r nos i Gastell Holt, lle roedd Syr Richard Lloyd o Wrecsam, Twrnai Cyffredinol y Brenin "
   "dros Ogledd Cymru, yn ben (t. 328). Yn 1646 gosodwyd gwarchae ar Holt, ‘caer gref iawn o ran natur’ gyda garsiwn bach "
   "dan Syr Richard Lloyd o Esclusham, a groesawodd y Brenin i Wrecsam yn 1643, wedi cwymp Caer; dywedai llythyr mai "
   "‘newynu yw’r unig ffordd y gallwn ei defnyddio yn erbyn y lle hwnnw’ (tt. 362–363); nid ildiodd ym mis Ebrill, fel y "
   "dywed Whitelock, ond daliodd allan am fisoedd lawer yn erbyn y Cyrnol Carter, gyda llawer o ruthrau a chymorth, nes "
   "ildio tua diwedd Hydref (t. 380).",
   _AO + "memoirsofcivilwa01philiala")
_s("cb01-tj-holt", "Turner and Jones-Jenkins, 2016", "Turner a Jones-Jenkins, 2016",
   "The history and digital reconstruction of Holt Castle, Denbighshire, Archaeologia Cambrensis 165 (2016), pp. 241–282",
   "Rick Turner and Chris Jones-Jenkins (Cambrian Archaeological Association); Archaeology Data Service",
   "Rick Turner a Chris Jones-Jenkins (Cymdeithas Hynafiaethau Cymru); Archaeology Data Service",
   "Bromfield and Yale was granted to John de Warenne, sixth earl of Surrey, on 7 October 1282; Dinas Brân’s hilltop made it "
   "unfit to be the new centre, so Holt was built on a new site by an important ferry over the Dee, later replaced by the "
   "bridge; the first mention of the castle, Chastellion, is in 1311, so it was built between 1282 and 1308; it was called "
   "Castrum Leonis or Chastellion, and Castle of Lyon under the Tudors; the 1315 extent noted a park of about 100 acres; "
   "the Black Prince stayed there in July–August 1347; Richard Fitzalan, earl of Arundel, made it ‘his premier castle "
   "treasury in Wales’ (Rees Davies); courts were held before its outer gate every three weeks; Richard II stayed there in "
   "1398, sent 20 masons and 20 carpenters to work on it, and stored his treasure there; Jean Creton said it could not "
   "have been taken by force in ten years, yet in August 1399 it yielded to Henry Bolingbroke’s men without a fight; in "
   "September 1400 Glyndŵr’s forces attacked the borough of Holt but the castle was not besieged; Sir William Stanley "
   "got Holt in 1484, made it his chief home, gave the font to Holt church, marched from Holt in 1485, and after his "
   "beheading in 1495 an inventory was taken on 28 January naming the Glazier’s, Goldsmith’s, Chapel and Kitchen towers, "
   "the hall, great chambers, chapel, Treasure House and ‘Pottrell’s Pitte’; Churchyard praised it in 1587; it was "
   "besieged 9–18 November 1643, blockaded most of 1646 and surrendered on 13 January 1647; its stone was barged down the "
   "Dee in 1675–83 for Eaton Hall; Wrexham County Borough Council and the Holt Local History Society cleared and dug the "
   "site and reopened it in July 2015; the five-sided plan may carry meaning, as the number five does on Gawain’s shield.",
   "Rhoddwyd Brwmffild ac Iâl i John de Warenne, chweched iarll Surrey, ar 7 Hydref 1282; nid oedd copa Dinas Brân yn "
   "addas i fod yn ganolfan newydd, felly codwyd Holt ar safle newydd wrth fferi bwysig dros Ddyfrdwy, a ddisodlwyd yn "
   "ddiweddarach gan y bont; mae’r sôn cyntaf am y castell, Chastellion, yn 1311, felly fe’i codwyd rhwng 1282 a 1308; "
   "gelwid ef Castrum Leonis neu Chastellion, a Castle of Lyon dan y Tuduriaid; nododd stent 1315 barc o tua 100 erw; "
   "arhosodd y Tywysog Du yno yng Ngorffennaf–Awst 1347; gwnaeth Richard Fitzalan, iarll Arundel, ef yn ‘brif drysorfa "
   "gastell iddo yng Nghymru’ (Rees Davies); cynhelid llysoedd o flaen ei borth allanol bob tair wythnos; arhosodd "
   "Rhisiart II yno yn 1398, anfon 20 saer maen ac 20 saer coed i weithio arno, a chadw ei drysor yno; dywedodd Jean "
   "Creton na ellid bod wedi’i gipio trwy rym mewn deng mlynedd, ac eto yn Awst 1399 ildiodd i wŷr Harri Bolingbroke heb "
   "frwydr; ym Medi 1400 ymosododd lluoedd Glyndŵr ar fwrdeistref Holt ond ni osodwyd gwarchae ar y castell; cafodd Syr "
   "William Stanley Holt yn 1484, ei wneud yn brif gartref iddo, rhoi’r bedyddfaen i eglwys Holt, gorymdeithio o Holt yn "
   "1485, ac wedi ei ddienyddio yn 1495 gwnaed rhestr eiddo ar 28 Ionawr yn enwi tŵr y Gwydrwr, tŵr y Gof Aur, tŵr y "
   "Capel a thŵr y Gegin, y neuadd, y siambrau mawr, y capel, y Trysordy a ‘Pottrell’s Pitte’; canmolodd Churchyard ef yn "
   "1587; bu dan warchae 9–18 Tachwedd 1643, dan rwystr y rhan fwyaf o 1646, ac ildiodd ar 13 Ionawr 1647; cludwyd ei "
   "gerrig mewn badau i lawr Dyfrdwy yn 1675–83 ar gyfer Eaton Hall; cliriodd a chloddiodd Cyngor Bwrdeistref Sirol "
   "Wrecsam a Chymdeithas Hanes Lleol Holt y safle a’i ailagor yng Ngorffennaf 2015; efallai fod ystyr i’r cynllun "
   "pumochrog, fel sydd i’r rhif pump ar darian Gawain.",
   "https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-3493-1/dissemination/165-2016/07-ArchCamb165_Turner_and_Jenkins_241-282.pdf")
_s("cb01-cadw-holt", "Cadw, listed building 1595", "Cadw, adeilad rhestredig 1595",
   "Full Report for Listed Buildings: Holt Castle (1595), Grade II*", *_CADW,
   "The remains stand on a boss of red sandstone around which a quarry was later dug; they date from the second Edwardian "
   "campaign of 1282–3, though the site was probably important long before, and Bronze Age remains have been found there; "
   "the castle was built by John de Warenne, earl of Surrey; John Norden in 1620 found it ‘nowe in great decay’, but his "
   "drawings show a single-ward castle planned as a regular pentagon, with buildings against each curtain and a tower at "
   "each angle, four round with watch turrets and battered plinths, and square towers, one a gatehouse barbican; it changed "
   "hands at least twice in the Civil War, and was taken down in 1675–83 to provide stone for Sir Thomas Grosvenor’s "
   "Eaton Hall; the south side is best kept, with a doorway and steps into the interior; it is also a scheduled monument.",
   "Saif yr olion ar dalp o dywodfaen coch y cloddiwyd chwarel o’i amgylch yn ddiweddarach; maent yn dyddio o ail ymgyrch "
   "Edward yn 1282–3, er bod y safle’n bwysig ymhell cyn hynny yn ôl pob tebyg, a chafwyd olion o’r Oes Efydd yno; codwyd y "
   "castell gan John de Warenne, iarll Surrey; yn 1620 cafodd John Norden ef ‘nowe in great decay’, ond dengys ei luniau "
   "gastell un beili ar gynllun pumochrog rheolaidd, ag adeiladau yn erbyn pob llenfur a thŵr ar bob cornel, pedwar yn "
   "grwn gyda thyredau gwylio a gwaelodion goleddog, a thyrau sgwâr, un yn farbican i’r porth; newidiodd ddwylo o leiaf "
   "ddwywaith yn y Rhyfel Cartref, a’i dynnu i lawr yn 1675–83 i roi cerrig i Eaton Hall Syr Thomas Grosvenor; yr ochr "
   "ddeheuol yw’r orau, gyda drws a grisiau i’r tu mewn; mae hefyd yn heneb gofrestredig.",
   _LB + "1595")

# ---------- Powis ----------
_s("cb01-lloyd-pool", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 583–584, 721, 739, 747–750", *_LLOYD,
   "In September 1196 Archbishop Hubert besieged Gwenwynwyn’s castle of Trallwng, ‘known to the English as Pool’, and "
   "entered by undermining it, letting the garrison go with the honours of war; before the year was out Gwenwynwyn had won "
   "it back and let the foe retire unscathed; Gwenwynwyn’s ambition was ‘to reclaim for Powys her old predominance in Central "
   "Wales’; Lloyd notes that Y Castell Coch, ‘as the Welsh style it’, stands in the township of Trallwm Gollen, and doubts "
   "that the early castle of 1196 stood on its site. In 1257 Llywelyn ap Gruffudd burnt the little town round Gruffudd ap "
   "Gwenwynwyn’s castle at Pool; on 12 December 1263 Gruffudd made his peace with Llywelyn, having probably held his castle at "
   "Pool through all; from it he ruled almost the whole of the later Montgomeryshire, and until 1274 was Llywelyn’s cordial "
   "ally, joining the campaign of 1271 against Caerphilly; in 1274 the two fell out, Gruffudd’s family went to Shrewsbury, "
   "the banner of Powys was set ‘streaming from the height of the topmost tower’, and Llywelyn took and destroyed the castle; in 1273 Llywelyn had built Dolforwyn, in Cydewain, on a rock above the Severn.",
   "Ym Medi 1196 bu’r Archesgob Hubert yn gwarchae ar gastell Gwenwynwyn yn y Trallwng, ‘a elwid gan y Saeson yn Pool’, a "
   "mynd i mewn trwy gloddio oddi tano, gan adael i’r garsiwn fynd ag anrhydeddau rhyfel; cyn diwedd y flwyddyn roedd "
   "Gwenwynwyn wedi’i adennill a gadael i’r gelyn gilio’n ddianaf; uchelgais Gwenwynwyn oedd ‘adfer i Bowys ei hen "
   "oruchafiaeth yng nghanolbarth Cymru’; noda Lloyd fod Y Castell Coch, ‘fel y’i geilw’r Cymry’, yn nhrefgordd Trallwm "
   "Gollen, ac mae’n amau mai ar ei safle y safai castell cynnar 1196. Yn 1257 llosgodd Llywelyn ap Gruffudd y dref fechan o "
   "amgylch castell Gruffudd ap Gwenwynwyn yn y Trallwng; ar 12 Rhagfyr 1263 gwnaeth Gruffudd heddwch â Llywelyn, wedi dal ei "
   "gastell yn y Trallwng drwy’r cwbl, mae’n debyg; ohono rheolai bron y cyfan o’r hyn a fu’n sir Drefaldwyn, a hyd 1274 bu’n "
   "gynghreiriad cynnes i Lywelyn, gan ymuno ag ymgyrch 1271 yn erbyn Caerffili; yn 1274 cwerylodd y ddau, aeth teulu Gruffudd "
   "i Amwythig, codwyd baner Powys ‘yn chwifio o uchder y tŵr uchaf’, a chipiodd Llywelyn y castell a’i ddinistrio; yn 1273 roedd Llywelyn wedi codi Dolforwyn, yng Nghedewain, ar graig uwchben Hafren.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb01-lewis-welshpool", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Welshpool", *_LEWIS,
   "The town took its name, Pool, from a lake of great depth now in the park of Powis Castle, Llyn Du, ‘the black lake’; "
   "the castle was called, from the colour of its stone, Y Castell Coch, ‘the red castle’, a name it still kept among the "
   "Welsh; the castle was ‘Gwenwynwyn’s Castle at the Pool’ and became the chief home of that prince and his successors; "
   "Hawys Gadarn, ‘the hardy’, heiress of Owain ap Gruffudd, was given in marriage to John Charlton, made Baron Powys, and "
   "the castle probably then took the name Powys, now Powis; by marriage it passed to Sir John Grey of Heton, killed at "
   "Baugé in 1421, and Edward Grey sold it to Sir Edward Herbert, who was buried in Welshpool church under a handsome monument; in the Civil War Lord Powis garrisoned it for the King, and "
   "it was taken by Sir Thomas Myddelton; an order of the council of 28 April 1660 cancelled the order to demolish the ‘Red "
   "Castle in Wales’, save its outworks and some breaches in the walls; Leland called the town ‘the best market in Powys’.",
   "Cafodd y dref ei henw, Pool, o lyn dwfn iawn sydd bellach ym mharc Castell Powys, Llyn Du; galwyd y castell, o liw ei "
   "garreg, Y Castell Coch, enw a gadwai o hyd ymhlith y Cymry; ‘Castell Gwenwynwyn yn y Trallwng’ ydoedd, a daeth yn brif "
   "gartref y tywysog hwnnw a’i olynwyr; rhoddwyd Hawys Gadarn, aeres Owain ap Gruffudd, yn wraig i John Charlton, a wnaed yn "
   "Farwn Powys, ac mae’n debyg mai bryd hynny y cafodd y castell yr enw Powys; trwy briodas aeth i Syr John Grey o Heton, a "
   "laddwyd yn Baugé yn 1421, a gwerthodd Edward Grey ef i Syr Edward Herbert, a gladdwyd yn eglwys y Trallwng dan gofeb hardd; yn y Rhyfel Cartref rhoddodd yr Arglwydd Powis "
   "garsiwn ynddo dros y Brenin, a chipiwyd ef gan Syr Thomas Myddelton; diddymodd gorchymyn y cyngor ar 28 Ebrill 1660 y "
   "gorchymyn i ddymchwel y ‘Castell Coch yng Nghymru’, ac eithrio’i allfuriau a rhai bylchau yn y muriau; galwodd Leland y "
   "dref yn ‘farchnad orau Powys’.",
   _BHO + "pp419-438")
_s("cb01-phil-powis", "Phillips, Civil War in Wales", "Phillips, y Rhyfel Cartref yng Nghymru",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 264–265: Red Castle taken, October 1644", *_PHIL,
   "Red Castle, the seat of Lord Powis, a strong fortress overlooking Welshpool, held the valuables of the country round, "
   "and many gentry had taken shelter there; Sir Thomas Myddelton came from Montgomery with about 300 horse and 100 foot, "
   "waited for the moon to go down, and at about two in the morning the master gunner, John Arundel, burst the gate with a "
   "petard; Lord Powis, his brother, two sons and many officers were made prisoners, and the castle was found well stored "
   "for a long siege.",
   "Roedd y Castell Coch, cartref yr Arglwydd Powis, caer gref uwchben y Trallwng, yn dal trysorau’r wlad o’i chwmpas, ac "
   "roedd llawer o’r bonedd wedi llochesu yno; daeth Syr Thomas Myddelton o Drefaldwyn gyda thua 300 o farchogion a 100 o "
   "wŷr traed, aros i’r lleuad fachlud, a thua dau o’r gloch y bore chwythodd y prif fagnelwr, John Arundel, y porth ar agor "
   "â phetard; gwnaed yr Arglwydd Powis, ei frawd, dau fab a llawer o swyddogion yn garcharorion, a chafwyd y castell yn llawn "
   "bwyd ar gyfer gwarchae hir.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb01-cadw-powis", "Cadw, listed building 7746", "Cadw, adeilad rhestredig 7746",
   "Powis Castle: full report for listed buildings (7746, Grade I)", *_CADW,
   "A Welsh stronghold, probably of Owain Cyfeiliog and his heirs, from about 1170; sacked about 1275; in 1286 Owain ap "
   "Gruffudd ap Gwenwynwyn did homage to Edward I as Baron de la Pole, and a great rebuilding followed about 1300, which set "
   "the layout of the present building; a curved stretch of the south wall of the inner ward may be part of a late "
   "12th-century shell keep; the twin gate towers belong to the work of about 1300; the east gate tower may have been added "
   "in the 15th century under the Greys; Sir Edward Herbert bought the castle in 1587 and added the long gallery; Powis fell "
   "in a siege of 1644; Baroque remodelling after 1660, the grand staircase of 1674–85 under William Winde; the Herberts went "
   "into exile with James II in 1688 and were restored at Powis in 1722; T. F. Pritchard made a ballroom wing in 1775–7; "
   "Edward, second Lord Clive, inherited in 1801 and Robert Smirke worked here in 1820–30; G. F. Bodley about 1904; given to "
   "the National Trust in 1952. The walls are of red sandstone rubble; the main entrance is between the two spurred drum towers of about 1300, up steps added about 1670; the south front keeps some 13th-century lancet windows; the ballroom range had stood apart after a fire in 1725; Smirke raised the east gate tower by a storey; the late 17th-century east portal has niches with restored statues of Kings Offa and Edgar; Bodley made the dining room from two smaller rooms.",
   "Cadarnle Cymreig, Owain Cyfeiliog a’i etifeddion yn ôl pob tebyg, o tua 1170; anrheithiwyd tua 1275; yn 1286 talodd Owain "
   "ap Gruffudd ap Gwenwynwyn wrogaeth i Edward I fel Barwn de la Pole, a dilynodd ailadeiladu mawr tua 1300, a bennodd "
   "gynllun yr adeilad presennol; gall darn crwm o fur deheuol y ward fewnol fod yn rhan o orthwr cragen o ddiwedd y 12fed "
   "ganrif; perthyn y ddau dŵr porth i waith tua 1300; efallai i’r tŵr porth dwyreiniol gael ei ychwanegu yn y 15fed ganrif "
   "dan deulu Grey; prynodd Syr Edward Herbert y castell yn 1587 ac ychwanegu’r oriel hir; syrthiodd Powis mewn gwarchae yn "
   "1644; ail-lunio Baróc wedi 1660, a’r grisiau mawr yn 1674–85 dan William Winde; aeth teulu Herbert yn alltud gydag Iago II "
   "yn 1688 a’u hadfer ym Mhowis yn 1722; gwnaeth T. F. Pritchard adain ddawnsfa yn 1775–7; etifeddodd Edward, ail Arglwydd "
   "Clive, yn 1801 a bu Robert Smirke yn gweithio yma yn 1820–30; G. F. Bodley tua 1904; rhoddwyd i’r Ymddiriedolaeth "
   "Genedlaethol yn 1952. Mae’r muriau o rwbel tywodfaen coch; mae’r brif fynedfa rhwng y ddau dŵr crwn ysbardunog o tua 1300, i fyny grisiau a ychwanegwyd tua 1670; mae’r ffrynt deheuol yn cadw rhai ffenestri main o’r 13eg ganrif; bu rhes y ddawnsfa ar wahân wedi tân yn 1725; cododd Smirke y tŵr porth dwyreiniol un llawr yn uwch; mae gan y porth dwyreiniol o ddiwedd yr 17eg ganrif gilfachau gyda cherfluniau adferedig o’r Brenhinoedd Offa ac Edgar; gwnaeth Bodley yr ystafell fwyta o ddwy ystafell lai.",
   _LB + "7746")

# ---------- Castell Coch ----------
_s("cb01-clark-coch", "Clark, Castell Coch", "Clark, Castell Coch",
   "A Description and History of the Castles of Kidwelly and Caerphilly, and of Castell Coch: Castell Coch, pp. 1–13; "
   "Caerphilly, pp. 39–40", *("G. T. Clark (Tenby: R. Mason, 1852); Internet Archive", "G. T. Clark (Dinbych-y-pysgod: R. Mason, 1852); Internet Archive"),
   "The heights on each side of the Taff pass must always have been places of great security; above the castle, lines of "
   "defence hewn out of the rock show ‘the value attached to the place, as a fortress, by the Cymry’; lower down, on a "
   "natural platform of limestone, stands the castle, called from the red tint of its stone; it is a triangle with a drum "
   "tower at each angle, each forty feet across, the north tower of three storeys with vaulted rooms and great fireplaces; "
   "a hall between the north and south towers, a great curtain thickened inside by a second wall six feet thick, a gate "
   "between the south and east towers, a moat hewn in the rock, an outer court and a roadway tower; two towers had been "
   "blown apart by mines; no part is Norman, and it is probably of Henry III’s reign, a little earlier than Caerphilly; "
   "‘the Welsh, who certainly were not wanting in courage, did, according to tradition, more than once take this castle’; "
   "being the key of the upper country it must have seen many an inburst of the Welsh down to Owain Glyndŵr; it is called "
   "the Red Castle as against Caerphilly, the ‘Blue Castle’, and by then belonged to the Marquess of Bute.",
   "Rhaid bod y bryniau ar bob ochr i fwlch Taf yn fannau diogel iawn erioed; uwchben y castell mae llinellau amddiffyn "
   "wedi’u naddu o’r graig yn dangos ‘y gwerth a roddai’r Cymry ar y lle fel caer’; yn is i lawr, ar silff naturiol o garreg "
   "galch, saif y castell, a enwyd o liw coch ei gerrig; triongl ydyw gyda thŵr crwn ar bob cornel, pob un yn ddeugain "
   "troedfedd ar draws, a’r tŵr gogleddol yn dri llawr gydag ystafelloedd cromennog a lleoedd tân mawr; neuadd rhwng y tyrau "
   "gogleddol a deheuol, llenfur mawr a dewychwyd y tu mewn gan ail fur chwe throedfedd o drwch, porth rhwng y tyrau deheuol a "
   "dwyreiniol, ffos wedi’i naddu yn y graig, cwrt allanol a thŵr ar y ffordd; roedd dau dŵr wedi’u chwythu ar wahân gan "
   "ffrwydron; nid oes dim ohono’n Normanaidd, ac mae’n debyg mai o deyrnasiad Harri III y mae, ychydig yn gynharach na "
   "Chaerffili; ‘yn ôl traddodiad, cipiodd y Cymry, nad oedd yn brin o wroldeb yn sicr, y castell hwn fwy nag unwaith’; gan "
   "mai ef oedd allwedd y wlad uchaf rhaid iddo weld llawer rhuthr gan y Cymry hyd at Owain Glyndŵr; gelwir ef y Castell Coch "
   "o’i gyferbynnu â Chaerffili, y ‘Castell Glas’, ac erbyn hynny perthynai i Ardalydd Bute.",
   _AO + "descriptionhisto00clariala")
_s("cb01-cadw-coch", "Cadw, listed building 13644", "Cadw, adeilad rhestredig 13644",
   "Castell Coch: full report for listed buildings (13644, Grade I)", *_CADW,
   "Masonry castle of the 12th and 13th centuries, restored and almost entirely rebuilt in 1875–91 to William Burges’s "
   "designs for the 3rd Marquess of Bute; built by the de Clares, lords of Glamorgan, in two phases, first casing an 11th-"
   "century motte in stone with curved shell walls, then adding the hall range and drum towers, with an entrance tower a "
   "little later; probably partly destroyed in the Welsh rising in Glamorgan of 1316; Leland in the 1530s found it ‘all in "
   "ruin..but high’; after an assessment by G. T. Clark and a partial dig by Burges in 1872, the rebuilding used that "
   "evidence, medieval manuscripts and antiquarian research, for ‘occasional occupation in the summer’; after Burges died in "
   "1881, J. S. Chapple and William Frame carried on for ten years; statues by Ceccardo Fucigna (the Virgin) and Thomas "
   "Nicholls (St Lucius); painting designed by H. W. Lonsdale; three towers, the Well Tower, Kitchen Tower and Keep Tower, "
   "round a near-circular court, with a drawbridge and portcullis; the octagonal drawing room with the Three Fates over the "
   "fireplace and a vault painted with birds and stars; Lord Bute’s bedroom and Lady Bute’s circular bedroom; ‘one of the "
   "major historic buildings of Wales’.",
   "Castell maen o’r 12fed a’r 13eg ganrif, wedi’i adfer a’i ailgodi bron yn llwyr yn 1875–91 i gynlluniau William Burges ar "
   "gyfer 3ydd Ardalydd Bute; codwyd gan deulu de Clare, arglwyddi Morgannwg, mewn dau gam, yn gyntaf gan orchuddio mwnt o’r "
   "11eg ganrif â cherrig a muriau cragen crwm, yna ychwanegu rhes y neuadd a thyrau crwn, a thŵr mynediad ychydig wedyn; "
   "dinistriwyd yn rhannol yng ngwrthryfel y Cymry ym Morgannwg yn 1316 mae’n debyg; yn y 1530au cafodd Leland ef ‘yn adfail "
   "i gyd..ond yn uchel’; wedi asesiad gan G. T. Clark a chloddio rhannol gan Burges yn 1872, defnyddiodd yr ailadeiladu’r "
   "dystiolaeth honno, llawysgrifau canoloesol ac ymchwil hynafiaethol, ‘ar gyfer byw ynddo ambell dro yn yr haf’; wedi marw "
   "Burges yn 1881, aeth J. S. Chapple a William Frame ymlaen am ddeng mlynedd; cerfluniau gan Ceccardo Fucigna (y Forwyn) a "
   "Thomas Nicholls (Sant Lucius); paentio wedi’i gynllunio gan H. W. Lonsdale; tri thŵr, Tŵr y Ffynnon, Tŵr y Gegin a Thŵr y "
   "Gorthwr, o amgylch cwrt bron yn grwn, gyda phont godi a phorthcwlis; yr ystafell groeso wythochrog gyda’r Tair Tynged uwch "
   "y lle tân a chromen wedi’i phaentio ag adar a sêr; ystafell wely’r Arglwydd Bute ac ystafell wely gron yr Arglwyddes Bute; "
   "‘un o adeiladau hanesyddol pwysicaf Cymru’.",
   _LB + "13644")
_s("cb01-cadw-cochmore", "Cadw", "Cadw", "More about Castell Coch: partners in fantasy", *_CADW,
   "The third Marquess of Bute inherited as an infant and was said by the time he left Oxford to be the richest man in the "
   "world; William Burges was the son of a successful civil engineer; the two met in 1865 and bonded over a love of medieval "
   "art; work at Cardiff began as soon as the marquess came of age in 1868, and three years later Burges offered two choices "
   "for Castell Coch: leave the ruins, or restore them ‘as a country residence for occasional occupation in the summer’; "
   "around the two great towers and lofty hall of Gilbert de Clare’s 13th-century fortress he rebuilt the gatehouse, raised "
   "the towers and gave them conical roofs with copper-gilt weathervanes, and added a wall-walk and a timber fighting "
   "gallery, with central heating; when he died in 1881 only the banqueting hall was finished, and craftspeople completed the "
   "vaulted drawing room, moving towards the Aesthetic Movement; there is no record of the marquess staying after 1881; "
   "British and American troops were quartered there in the Second World War; more than 60 couples a year marry in the "
   "drawing room.",
   "Etifeddodd trydydd Ardalydd Bute yn faban, a dywedid erbyn iddo adael Rhydychen mai ef oedd y dyn cyfoethocaf yn y byd; "
   "roedd William Burges yn fab i beiriannydd sifil llwyddiannus; cyfarfu’r ddau yn 1865 a chlosio dros eu cariad at gelfyddyd "
   "yr Oesoedd Canol; dechreuodd y gwaith yng Nghaerdydd cyn gynted ag y daeth yr ardalydd i’w oed yn 1868, a thair blynedd "
   "wedyn cynigiodd Burges ddau ddewis i Gastell Coch: gadael yr adfeilion, neu eu hadfer ‘yn gartref gwledig i fyw ynddo ambell "
   "dro yn yr haf’; o amgylch dau dŵr mawr a neuadd uchel caer Gilbert de Clare o’r 13eg ganrif ailgododd y porthdy, codi’r "
   "tyrau’n uwch a rhoi toeau conigol iddynt â cheiliogod gwynt copr euraid, ac ychwanegu rhodfa ar y mur ac oriel ymladd o "
   "bren, gyda gwres canolog; pan fu farw yn 1881 dim ond y neuadd wledda oedd yn orffenedig, a gorffennodd crefftwyr yr "
   "ystafell groeso gromennog, gan symud tuag at y Mudiad Esthetig; nid oes cofnod i’r ardalydd aros yno wedi 1881; lletywyd "
   "milwyr Prydeinig ac Americanaidd yno yn yr Ail Ryfel Byd; mae mwy na 60 o barau’r flwyddyn yn priodi yn yr ystafell groeso.",
   "https://cadw.gov.wales/more-about-castell-coch")
_s("cb01-lewis-whitchurch", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Whitchurch (Glamorgan)", *_LEWIS,
   "From Green Meadow, above the Taff, there is a fine view of ‘the picturesque ruins of Castell Côch, built by Ivor ab "
   "Cadivor (called also Ivor Bâch) to defend the pass up the valley of the Tâf’; the Melin-Griffith iron and tin-plate works "
   "employed about five hundred people, its goods carried by the Glamorganshire canal and the Taff Vale railway.",
   "O Green Meadow, uwchben Taf, ceir golygfa hardd o ‘adfeilion prydferth Castell Côch, a godwyd gan Ifor ap Cadifor (a elwir "
   "hefyd Ifor Bach) i amddiffyn y bwlch i fyny Dyffryn Taf’; cyflogai gwaith haearn a thunplat Melin Gruffydd tua phum cant o "
   "bobl, a chariai camlas Morgannwg a rheilffordd Cwm Taf ei nwyddau.",
   _BHO + "pp419-438")


# ======================================================================= Chirk
LONG["chirk"] = dict(
    en=[
        "Castell y Waun stands on a high bluff above the Ceiriog, where the long ridges of the Berwyn come down to the border. Thomas Pennant said it had ‘much to boast of in its vast view into seventeen counties’.[[cite:cb01-pennant-chirk]] It was begun in the 1290s as the castle of a new Marcher lordship, on land that had belonged to the Welsh lords of northern Powys, and it grew into a great country house, for more than four hundred years the home of one family.[[cite:cb01-cadw-chirk,pl-nt-chirk]]",
        "|| Begun | Soon after 1295, for Roger Mortimer[[cite:cb01-cadw-chirk]]",
        "|| Plan | A hollow square with round towers, like Harlech and Beaumaris[[cite:cb01-cadw-chirk,lp-chirk-coflein]]",
        "|| Home of the Myddeltons | From 1595[[cite:g27-dwb-myddelton]]",
        "|| The Davies gates | 1719[[cite:g75-coflein-chirkgates]]",
        "|| Cared for by | The National Trust, since 1981[[cite:g75-dp-chirk]]",
        "## The moor above the Ceiriog",
        "The Welsh name, Y Waun, means the moor. The English name, Chirk, is thought to be an early English form of the river name Ceiriog, and it was first written in 1164–5, as Castelli de Chirc.[[cite:g72-cpat-chirk]] The land around the castle was called Tref y Waun, and it belonged to the lords of Dinas Brân, the princes of northern Powys.[[cite:cb01-pennant-chirk]]",
        "Chirkland, as the English came to call the lordship, first appears by that name in the royal accounts of 1163. It lay where two roads run between England and Wales, by the Dee and by the Ceiriog, and Margaret Mahler, who wrote its history in 1912, said its castle ‘must often have been one of the keys of the situation’.[[cite:cb01-mahler-early]] The story of the castle begins, then, with the roads, and with the men who fought to hold them.",
        "## Crogen, 1165",
        "The valley below the castle saw one of the proudest days in the history of Wales. In 1165 Henry II gathered a great army at Oswestry to conquer the country, while Owain Gwynedd mustered the Welsh at Corwen.[[cite:cb01-lewis-chirk,bt-lloyd-crogen]] In the woods of the Ceiriog the king set men to cut down the trees, and a band of Welshmen fell on them from the cover of the woods and, in J. E. Lloyd’s words, ‘did no small execution’.[[cite:bt-lloyd-crogen,cb01-lewis-chirk]]",
        "Henry pushed on over the Berwyn, but the rain fell in torrents and he had to turn back. Lloyd wrote that he showed ‘that in his eyes the defeat was final by abandoning the idea of a conquest of Wales’.[[cite:bt-lloyd-crogen]] The place where tradition puts the fight, below the castle, is called Adwy’r Beddau, the pass of the graves, and an oak there, believed to be more than a thousand years old, is called the Oak at the Gate of the Dead.[[cite:cb01-lewis-chirk,g24-pcw-oak]] Mahler found that for years afterwards the English used the word ‘Crogen’ for a warrior of desperate courage.[[cite:cb01-mahler-early]]",
        "-> battle-crogen.html | The battle of Crogen, 1165",
        "-> person-owain-gwynedd.html | Owain Gwynedd, who led the Welsh",
        "## Before the stone castle",
        "There were castles at Chirk before the one we see. An Anglo-Norman poem, The History of Fulk Fitz Warine, says that in the reign of Henry I William Peverel built a tower ‘on the water of Ceiriog’. A mound in a private garden in the village is thought to be its motte, and the royal accounts of 1213 pay for a timber tower, a bretasche, for the castle of Chirk.[[cite:cb01-mahler-early]]",
        "A Welsh castle, Crogen, is named in Brut y Tywysogion. In 1202, the chronicle says, Elise ap Madog was given ‘the castle of Crogen with seven small townships’, though J. E. Lloyd thought that this might be another Crogen, in Penllyn. Writers long believed that Castell Crogen stood where the present castle stands. But a survey of 1391–2 names a castle in the township of Crogen Iddon, south of the river, and a record of 1398 calls Castle Mill ‘the mill of Crogen’, so it most likely stood down by the river, close to the gap in Offa’s Dyke.[[cite:cb01-mahler-early,cb01-pennant-chirk]]",
        "## The dragon of Chirk",
        "In the 1200s the lordship belonged to the princes of northern Powys, Powys Fadog. In 1236 Gruffudd ap Madog had it as part of his inheritance from his father, Madog ap Gruffudd Maelor, who had fought beside Llywelyn the Great.[[cite:cb01-mahler-mortimers]] From 1257 Gruffudd stood on the Welsh side until his death in 1269, and his four sons, Madog, Llywelyn, Owain and Gruffudd, held their lands under Llywelyn ap Gruffudd, Prince of Wales.[[cite:cb01-mahler-mortimers,cb01-lloyd-dragon]]",
        "Chirk fell to the second son, Llywelyn ap Gruffudd ap Madog. A poet of his time, Llygad Gŵr, sang an ode to him that still survives. He calls him ‘dreic y weun’, the dragon of Chirk, and praises his deeds in the Ceiriog valley and against Whittington and Ellesmere. Cadw still describes the land on which the castle was built as the princedom of Llywelyn ap Gruffudd ap Madog.[[cite:cb01-lloyd-dragon,cb01-mahler-mortimers,cb01-cadw-chirk]]",
        "> To thee, the dragon of Chirk, with the obstinate spear | Llygad Gŵr to Llywelyn ap Gruffudd ap Madog, in Margaret Mahler’s translation",
        "In the war of 1282 Llywelyn of Chirk was counted among the king’s enemies, and he and his brother Owain disappear from the records. At Shrewsbury on 2 June 1282, Edward I granted his lands to Roger Mortimer, on the forfeiture, the grant says, of ‘Llewelyn Vaughan, the king’s enemy’.[[cite:cb01-mahler-mortimers]]",
        "-> place-dinasbran.html | Dinas Brân, the castle of his family",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, his grandfather",
        "## Roger Mortimer builds",
        "Roger Mortimer of Chirk was the third son of Roger Mortimer of Wigmore. Cadw thinks his castle was begun soon after 1295, perhaps to a plan by Master James of St George, the king’s master mason, because it is so like Beaumaris and Harlech.[[cite:cb01-mahler-mortimers,cb01-cadw-chirk]] The plan was a hollow square with round towers at the corners and half-round towers along the walls. It was meant to be larger than it was built, and its towers rise no higher than the curtain walls.[[cite:lp-chirk-coflein,cb01-cadw-chirk]]",
        "The west side of the courtyard, with the old Adam Tower, is still largely the work of about 1300.[[cite:cb01-cadw-chirk]] In 1729 John Myddelton told the Society of Antiquaries that the front was 250 feet long, that the five round towers were 50 feet across, and that Adam’s Tower stood 80 feet high, with a dungeon ‘as deep as the walls of the castle are high’.[[cite:cb01-lewis-chirk]]",
        "Roger Mortimer rose high. Under Edward II he was made the king’s lieutenant and justice of Wales, and in January 1308 he was given the keeping of all Wales, north, west and south, with the castle of Caernarfon. One writer said that he ‘ruled Wales like a king’.[[cite:cb01-mahler-mortimers]]",
        "His fall came in 1321, when he took up arms with his nephew against the king’s favourites, the Despensers. Early in 1322 both men surrendered at Shrewsbury and were sent to the Tower of London. The nephew escaped, but Roger of Chirk died there on 3 August 1326, and his lordship went to the Earl of Arundel.[[cite:cb01-mahler-mortimers]] The first great stage of building had probably gone on until his fall.[[cite:cb01-cadw-chirk]]",
        "## The story of the drowned heirs",
        "Later writers told a darker story of how the Mortimers came to Chirk. Pennant wrote that Edward I gave the young sons of the Welsh lord into the keeping of Roger Mortimer and John de Warenne, and that the two guardians had the boys drowned under Holt bridge so that they could keep their lands.[[cite:cb01-pennant-chirk,db2-pennant]] Margaret Mahler went back to the records. She showed that all four sons of Gruffudd ap Madog grew up and inherited their lands, and she was told that Holt bridge had not yet been built when the boys were said to have died.[[cite:cb01-mahler-mortimers]]",
        "One of those sons, Gruffudd, was given Glyndyfrdwy and became the ancestor of Owain Glyndŵr, who would raise all Wales more than a century later.[[cite:cb01-mahler-mortimers,cb01-mahler-later]] So the line of the old lords of Chirk lived on, and its greatest son came out of the hills above the Dee.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, of the same line",
        "## Glyndŵr and Agincourt",
        "Under the Fitzalan earls of Arundel, Chirk was caught up in Glyndŵr’s war. In 1401 a pardon was granted to the people of the earl’s lordship of Chirk and Chirkland for their part in the rising.[[cite:cb01-mahler-later]] The little town was laid waste in those years, and the estates were said to be so wasted that in 1405 the king had to lend the earl money.[[cite:g72-cpat-chirk,cb01-mahler-later]]",
        "The castle saw the wars in France too. In 1422 its constable was ordered to find horses and carts to take fifteen French prisoners from Chirk Castle to London, perhaps men taken at Agincourt. In 1439 the castle and lordship were granted to Henry Beaufort, Bishop of Winchester, one of the great men of the king’s council.[[cite:cb01-mahler-later]]",
        "## Stanley and the Tudors",
        "In 1475 Edward IV granted Chirk to Sir William Stanley, whose men decided the battle of Bosworth for Henry Tudor ten years later. Mahler found that the men of Chirk had helped ‘to turn the scale at Bosworth’.[[cite:cb01-mahler-later,cb01-mahler-early]] Stanley then repaired the castle, which had suffered heavily in the wars, and Leland wrote that he ‘repayred it welle’.[[cite:cb01-mahler-later,cb01-pennant-chirk]]",
        "After Stanley fell, Henry VII gave the people of Chirkland a charter of their own. It freed them from the harsh laws of Henry IV, made in the time of Glyndŵr’s rising, which barred any Welshman from holding land or office in an English town.[[cite:cb01-mahler-later,k5-ogs-penal]] For a Tudor king with Welsh blood, it was a sign that the old laws were passing.",
        "There were large repairs again before 1529. Elizabeth gave the lordship to her favourite, Robert Dudley, Earl of Leicester, who held it from 1563, and after his death it passed to Lord St John of Bletso.[[cite:cb01-cadw-chirk,cb01-mahler-later]]",
        "## The Myddeltons come",
        "In 1595 the castle and lordship were bought for about £5,000 by Thomas Myddelton, a son of the governor of Denbigh castle, who had made his fortune as a London grocer and merchant adventurer. He was knighted and made sheriff of London in 1603 and lord mayor in 1613, and he had a share in the New River that his brother Hugh built to bring water to London.[[cite:g27-dwb-myddelton,cb01-cadw-chirk]]",
        "He never forgot Wales. He sat for Merionethshire in 1597, and near the end of his life he joined Rowland Heylin in paying for the first portable Welsh Bible, of 1630.[[cite:g27-dwb-myddelton]] The Bible of Elizabeth’s time had been scarce and had not reached the people, so this little book carried the scriptures in Welsh into ordinary homes.[[cite:cb01-mahler-later]] His family would live at Chirk for the next four hundred years.[[cite:pl-nt-chirk]]",
        "-> person-hugh-myddelton.html | Sir Hugh Myddelton, his brother",
        "## A castle besieged by its own lord",
        "In the Civil War his son, also Sir Thomas Myddelton, took Parliament’s side from the start, and in June 1643 he was made its major-general for the six counties of North Wales. But the King’s men had already taken his house: on 15 January 1643 Colonel Ellis seized Chirk Castle for Charles I, and Sir John Watts was made governor.[[cite:cb01-mahler-war,cb01-lewis-chirk]]",
        "Shortly before Christmas 1644 Myddelton came to win back his own castle. He would not batter it with cannon, the Royalist newspaper said, ‘because it was his own house’, and his men worked at the foot of the wall under shelters of planks and tables. Watts wrote to Prince Rupert on Christmas Day that ‘my stones beat them off’.[[cite:cb01-mahler-war]]",
        "In September 1645 King Charles himself slept a night at Chirk on his march north, and the bed he slept in was kept.[[cite:cb01-mahler-war,cb01-lewis-chirk]] Early in 1646 Watts left the castle and marched away with his garrison, and on 13 June Sir Thomas came back to his home for the first time in more than three years.[[cite:cb01-mahler-war,cb01-lewis-chirk]]",
        "Sir Thomas grew weary of the new government. In 1659 he joined Sir George Booth’s rising to restore the old constitution, and General Lambert came against Chirk with a mortar. The castle, held by Myddelton’s son Thomas, surrendered at ten in the morning on 24 August 1659.[[cite:cb01-mahler-war,cb01-lewis-chirk]] Parliament ordered it to be made untenable, and the west side with three of its towers was pulled down.[[cite:cb01-mahler-war,cb01-lewis-chirk]]",
        "The next year Charles II came home. Sir Thomas rebuilt the broken side within a year, the King gave his son a cabinet mounted in silver that still stands in the gallery, and the date 1669 with the letters TM is cut on one of the inner doors.[[cite:cb01-pennant-chirk,cb01-lewis-chirk,cb01-mahler-war,cb01-cadw-chirk]]",
        "## From fortress to great house",
        "From then on the castle grew into a great house. The east range was rebuilt in 1673–8, and the long gallery, thirty metres long, was finished in 1678, with carving by Thomas Dugdale.[[cite:cb01-cadw-chirk,lp-chirk-coflein]] In 1766–78 Joseph Turner remodelled the state rooms, and in the 1840s A. W. N. Pugin, the great Gothic architect, worked here with J. G. Crace, and his son E. W. Pugin carried on after him. Sir Arthur Blomfield restored the chapel in 1894.[[cite:cb01-cadw-chirk]] A gasworks of 1857 lit the castle.[[cite:lp-chirk-coflein]]",
        "Pennant admired the saloon, fifty-six feet by twenty-seven, and the gallery, a hundred feet long and filled with portraits.[[cite:cb01-pennant-chirk]] Outside, William Emes landscaped the gardens and the park from 1764.[[cite:lp-chirk-coflein]]",
        "The most famous work at Chirk is in iron. Between 1718 and 1721 two brothers, Robert and John Davies, ironsmiths of Croes Foel near Bersham, made a great screen and gates for the forecourt for Sir Richard Myddelton. Cadw counts them the finest of all their work, fit to compare with Jean Tijou’s ironwork at Hampton Court.[[cite:g75-cadw-chirkgates]] Painted black and gold and crowned with the Myddelton arms, they were moved out to the park in 1770, and since 1888 they have stood between two lodges at the Llwyn-y-Cil entrance.[[cite:g75-coflein-chirkgates,g75-cadw-chirkgates]]",
        "## Offa’s Dyke in the park",
        "Offa’s Dyke runs through the castle’s park. In 2018 the Clwyd-Powys Archaeological Trust dug a stretch near Chirk where little showed above ground, and found the ditch and bank well preserved.[[cite:g29-belford-dykes]] Dates from the dig at Chirk now place the building of the dyke, for the time being, in the late eighth or early ninth century.[[cite:g74-oda-panel13]] The castle stands, in Pennant’s words, ‘in the course of Offa’s dike’, on the old line between two peoples.[[cite:cb01-pennant-chirk]]",
        "-> place-offasdyke.html | Offa’s Dyke",
        "## Lord Howard de Walden",
        "In the twentieth century the castle was for many years the home of Thomas Scott-Ellis, Lord Howard de Walden, whose family came from Wrexham. He was a great patron of drama and music in Wales. He wrote opera books on the old stories of Wales, among them The Children of Don and Dylan, with music by Josef Holbrooke, and he was President of the National Museum of Wales and a governor of the National Library.[[cite:g24-dwb-howarddewalden]] He did more work on the castle in 1912–13.[[cite:cb01-cadw-chirk]]",
        "## For the nation",
        "In 1978 the castle was bought for the nation through the National Land Fund. The Welsh Office repaired it, and in 1981 it passed to the National Trust.[[cite:g75-dp-chirk]] The Myddeltons still kept a home in the castle after that, until at last, after four hundred years, the family left their apartment, because so many visitors came, some 80,000 a year.[[cite:g75-dp-chirk]]",
        "Visitors still come in by the white iron gates of the Davies brothers. The castle and garden are open for a fee, and the estate, with its stretch of Offa’s Dyke, is free to walk.[[cite:pl-nt-chirk]] Below in the valley, by the old oak at the Gate of the Dead, the road still runs where Owain’s men waited in the woods.[[cite:g24-pcw-oak]]",
        "-> town-chirk.html | The town of Chirk",
        "-> place-chirk-aqueduct.html | Chirk Aqueduct and the Horseshoe Falls",
    ],
    cy=[
        "Saif Castell y Waun ar glogwyn uchel uwchben afon Ceiriog, lle daw cefnau hir y Berwyn i lawr at y ffin. Dywedodd Thomas Pennant fod ganddo ‘lawer i ymffrostio ynddo yn ei olwg eang dros ddwy sir ar bymtheg’.[[cite:cb01-pennant-chirk]] Fe’i dechreuwyd yn y 1290au yn gastell i arglwyddiaeth newydd yn y Mers, ar dir a fu’n eiddo i arglwyddi Cymreig gogledd Powys, a thyfodd yn blasty mawr, yn gartref i un teulu am fwy na phedwar can mlynedd.[[cite:cb01-cadw-chirk,pl-nt-chirk]]",
        "|| Dechreuwyd | Yn fuan wedi 1295, i Roger Mortimer[[cite:cb01-cadw-chirk]]",
        "|| Cynllun | Sgwâr gwag gyda thyrau crwn, fel Harlech a Biwmares[[cite:cb01-cadw-chirk,lp-chirk-coflein]]",
        "|| Cartref teulu Myddelton | O 1595[[cite:g27-dwb-myddelton]]",
        "|| Gatiau Davies | 1719[[cite:g75-coflein-chirkgates]]",
        "|| Yng ngofal | Yr Ymddiriedolaeth Genedlaethol, er 1981[[cite:g75-dp-chirk]]",
        "## Y waun uwchben Ceiriog",
        "Ystyr yr enw Cymraeg, Y Waun, yw tir agored y rhos. Credir mai hen ffurf Saesneg ar enw afon Ceiriog yw’r enw Saesneg, Chirk, a’r tro cyntaf iddo gael ei ysgrifennu oedd yn 1164–5, fel Castelli de Chirc.[[cite:g72-cpat-chirk]] Tref y Waun oedd enw’r tir o amgylch y castell, ac roedd yn eiddo i arglwyddi Dinas Brân, tywysogion gogledd Powys.[[cite:cb01-pennant-chirk]]",
        "Mae’r enw Chirkland, fel y daeth y Saeson i alw’r arglwyddiaeth, i’w weld gyntaf yng nghyfrifon y brenin yn 1163. Gorweddai lle mae dwy ffordd yn rhedeg rhwng Lloegr a Chymru, ar hyd Dyfrdwy ac ar hyd Ceiriog, a dywedodd Margaret Mahler, a ysgrifennodd ei hanes yn 1912, fod y castell ‘yn aml, mae’n rhaid, yn un o allweddau’r sefyllfa’.[[cite:cb01-mahler-early]] Gyda’r ffyrdd, felly, y mae stori’r castell yn dechrau, a chyda’r dynion a ymladdodd i’w dal.",
        "## Crogen, 1165",
        "Gwelodd y dyffryn islaw’r castell un o ddyddiau balchaf hanes Cymru. Yn 1165 casglodd Harri II fyddin fawr yng Nghroesoswallt i oresgyn y wlad, tra galwodd Owain Gwynedd y Cymry ynghyd yng Nghorwen.[[cite:cb01-lewis-chirk,bt-lloyd-crogen]] Yng nghoedwigoedd Ceiriog rhoes y brenin ddynion ar waith i dorri’r coed, a disgynnodd mintai o Gymry arnynt o gysgod y coed gan wneud, yng ngeiriau J. E. Lloyd, ‘cryn laddfa’.[[cite:bt-lloyd-crogen,cb01-lewis-chirk]]",
        "Gwthiodd Harri ymlaen dros y Berwyn, ond tywalltodd y glaw a bu’n rhaid iddo droi’n ôl. Ysgrifennodd Lloyd iddo ddangos ‘fod y gorchfygiad yn derfynol yn ei olwg ef, trwy roi’r gorau i’r syniad o oresgyn Cymru’.[[cite:bt-lloyd-crogen]] Adwy’r Beddau yw enw’r fan lle mae traddodiad yn gosod yr ymladd, islaw’r castell, a gelwir derwen yno, y credir ei bod dros fil o flynyddoedd oed, yn Dderwen Adwy’r Beddau.[[cite:cb01-lewis-chirk,g24-pcw-oak]] Canfu Mahler i’r Saeson ddefnyddio’r gair ‘Crogen’ am flynyddoedd wedyn am filwr o ddewrder enbyd.[[cite:cb01-mahler-early]]",
        "-> battle-crogen.html | Brwydr Crogen, 1165",
        "-> person-owain-gwynedd.html | Owain Gwynedd, a arweiniodd y Cymry",
        "## Cyn y castell carreg",
        "Bu cestyll yn y Waun cyn yr un a welwn ni heddiw. Dywed cerdd Eingl-Normanaidd, The History of Fulk Fitz Warine, i William Peverel godi tŵr ‘ar ddŵr Ceiriog’ yn nheyrnasiad Harri I. Credir mai ei fwnt yw twmpath mewn gardd breifat yn y pentref, ac mae cyfrifon y brenin yn 1213 yn talu am dŵr pren, bretasche, i gastell y Waun.[[cite:cb01-mahler-early]]",
        "Enwir castell Cymreig, Crogen, ym Mrut y Tywysogion. Yn 1202, medd y cronicl, rhoddwyd i Elise ap Madog ‘gastell Crogen gyda saith trefgordd fechan’, er i J. E. Lloyd feddwl mai Crogen arall, ym Mhenllyn, oedd hwnnw efallai. Am amser hir credai awduron fod Castell Crogen yn sefyll lle saif y castell presennol. Ond mae arolwg o 1391–2 yn enwi castell yn nhrefgordd Crogen Iddon, i’r de o’r afon, a chofnod o 1398 yn galw Castle Mill yn ‘felin Crogen’, felly i lawr wrth yr afon y safai yn fwyaf tebyg, yn ymyl y bwlch yng Nghlawdd Offa.[[cite:cb01-mahler-early,cb01-pennant-chirk]]",
        "## Draig y Waun",
        "Yn y 1200au perthynai’r arglwyddiaeth i dywysogion gogledd Powys, Powys Fadog. Yn 1236 cafodd Gruffudd ap Madog hi’n rhan o’i etifeddiaeth gan ei dad, Madog ap Gruffudd Maelor, a fu’n ymladd ochr yn ochr â Llywelyn Fawr.[[cite:cb01-mahler-mortimers]] O 1257 safodd Gruffudd gydag ochr y Cymry hyd ei farw yn 1269, a daliai ei bedwar mab, Madog, Llywelyn, Owain a Gruffudd, eu tiroedd dan Lywelyn ap Gruffudd, Tywysog Cymru.[[cite:cb01-mahler-mortimers,cb01-lloyd-dragon]]",
        "Aeth y Waun i’r ail fab, Llywelyn ap Gruffudd ap Madog. Canodd bardd o’i gyfnod, Llygad Gŵr, awdl iddo sydd wedi goroesi. Mae’n ei alw’n ‘dreic y weun’, draig y Waun, ac yn canmol ei gampau yn Nyffryn Ceiriog ac yn erbyn y Drewen ac Ellesmere. Mae Cadw yn dal i ddisgrifio’r tir y codwyd y castell arno fel tywysogaeth Llywelyn ap Gruffudd ap Madog.[[cite:cb01-lloyd-dragon,cb01-mahler-mortimers,cb01-cadw-chirk]]",
        "> I ti, draig y Waun, â’r waywffon ddiildio | Llygad Gŵr i Lywelyn ap Gruffudd ap Madog, o gyfieithiad Saesneg Margaret Mahler",
        "Yn rhyfel 1282 cyfrifid Llywelyn o’r Waun ymhlith gelynion y brenin, ac mae ef a’i frawd Owain yn diflannu o’r cofnodion. Yn Amwythig ar 2 Mehefin 1282 rhoddodd Edward I ei diroedd i Roger Mortimer, am i ‘Llewelyn Vaughan, gelyn y brenin’, eu fforffedu, chwedl y grant.[[cite:cb01-mahler-mortimers]]",
        "-> place-dinasbran.html | Dinas Brân, castell ei deulu",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, ei daid",
        "## Roger Mortimer yn codi castell",
        "Roger Mortimer o’r Waun oedd trydydd mab Roger Mortimer o Wigmore. Cred Cadw i’w gastell gael ei ddechrau yn fuan wedi 1295, efallai i gynllun gan Feistr James o St George, prif saer maen y brenin, gan ei fod mor debyg i Fiwmares a Harlech.[[cite:cb01-mahler-mortimers,cb01-cadw-chirk]] Sgwâr gwag oedd y cynllun, gyda thyrau crwn ar y corneli a hanner tyrau ar hyd y muriau. Bwriadwyd iddo fod yn fwy nag a godwyd, ac nid yw ei dyrau’n codi’n uwch na’r llenfuriau.[[cite:lp-chirk-coflein,cb01-cadw-chirk]]",
        "Mae ochr orllewinol y cwrt, gyda’r hen Dŵr Adda, yn waith o tua 1300 gan mwyaf o hyd.[[cite:cb01-cadw-chirk]] Yn 1729 dywedodd John Myddelton wrth Gymdeithas yr Hynafiaethwyr fod y ffrynt yn 250 troedfedd o hyd, fod y pum tŵr crwn yn 50 troedfedd ar draws, a bod Tŵr Adda’n 80 troedfedd o uchder, gyda dwnsiwn ‘mor ddwfn ag yw muriau’r castell yn uchel’.[[cite:cb01-lewis-chirk]]",
        "Dringodd Roger Mortimer yn uchel. Dan Edward II fe’i gwnaed yn rhaglaw’r brenin ac yn ustus Cymru, ac yn Ionawr 1308 cafodd ofal Cymru gyfan, y gogledd, y gorllewin a’r de, gyda chastell Caernarfon. Dywedodd un awdur iddo ‘reoli Cymru fel brenin’.[[cite:cb01-mahler-mortimers]]",
        "Daeth ei gwymp yn 1321, pan gododd arfau gyda’i nai yn erbyn ffefrynnau’r brenin, y Despenseriaid. Yn gynnar yn 1322 ildiodd y ddau yn Amwythig a’u hanfon i Dŵr Llundain. Dihangodd y nai, ond bu farw Roger o’r Waun yno ar 3 Awst 1326, ac aeth ei arglwyddiaeth i Iarll Arundel.[[cite:cb01-mahler-mortimers]] Mae’n debyg i’r cam mawr cyntaf o adeiladu barhau hyd ei gwymp.[[cite:cb01-cadw-chirk]]",
        "## Stori’r etifeddion a foddwyd",
        "Adroddodd awduron diweddarach stori dywyllach am sut y daeth y Mortimeriaid i’r Waun. Ysgrifennodd Pennant i Edward I roi meibion ifanc yr arglwydd Cymreig yng ngofal Roger Mortimer a John de Warenne, ac i’r ddau warcheidwad beri boddi’r bechgyn dan bont Holt er mwyn cadw eu tiroedd.[[cite:cb01-pennant-chirk,db2-pennant]] Aeth Margaret Mahler yn ôl at y cofnodion. Dangosodd fod pedwar mab Gruffudd ap Madog i gyd wedi tyfu i fyny ac etifeddu eu tiroedd, a chlywodd nad oedd pont Holt wedi’i chodi eto pan ddywedid i’r bechgyn farw.[[cite:cb01-mahler-mortimers]]",
        "Rhoddwyd Glyndyfrdwy i un o’r meibion hynny, Gruffudd, a bu’n gyndad i Owain Glyndŵr, a fyddai’n codi Cymru gyfan dros ganrif yn ddiweddarach.[[cite:cb01-mahler-mortimers,cb01-mahler-later]] Felly bu fyw llinach hen arglwyddi’r Waun, a daeth ei mab mwyaf allan o’r bryniau uwchben Dyfrdwy.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, o’r un llinach",
        "## Glyndŵr ac Agincourt",
        "Dan ieirll Arundel o deulu Fitzalan, cafodd y Waun ei thynnu i ryfel Glyndŵr. Yn 1401 rhoddwyd pardwn i bobl arglwyddiaeth yr iarll yn y Waun am eu rhan yn y gwrthryfel.[[cite:cb01-mahler-later]] Difrodwyd y dref fechan yn y blynyddoedd hynny, a dywedid bod yr ystadau wedi’u difetha cymaint nes i’r brenin orfod rhoi benthyg arian i’r iarll yn 1405.[[cite:g72-cpat-chirk,cb01-mahler-later]]",
        "Gwelodd y castell ryfeloedd Ffrainc hefyd. Yn 1422 gorchmynnwyd ei gwnstabl i gael ceffylau a cheirt i fynd â phymtheg o garcharorion Ffrengig o gastell y Waun i Lundain, dynion a ddaliwyd yn Agincourt efallai. Yn 1439 rhoddwyd y castell a’r arglwyddiaeth i Harri Beaufort, Esgob Caerwynt, un o wŷr mawr cyngor y brenin.[[cite:cb01-mahler-later]]",
        "## Stanley a’r Tuduriaid",
        "Yn 1475 rhoddodd Edward IV y Waun i Syr William Stanley, y penderfynodd ei wŷr frwydr Bosworth o blaid Harri Tudur ddeng mlynedd yn ddiweddarach. Canfu Mahler i wŷr y Waun helpu ‘i droi’r fantol yn Bosworth’.[[cite:cb01-mahler-later,cb01-mahler-early]] Yna atgyweiriodd Stanley y castell, a fu’n dioddef yn drwm yn y rhyfeloedd, ac ysgrifennodd Leland iddo ei ‘atgyweirio’n dda’.[[cite:cb01-mahler-later,cb01-pennant-chirk]]",
        "Wedi cwymp Stanley rhoddodd Harri VII siarter i bobl y Waun. Rhyddhaodd hi hwy o ddeddfau llym Harri IV, a wnaed adeg gwrthryfel Glyndŵr, a waharddai unrhyw Gymro rhag dal tir neu swydd mewn tref Seisnig.[[cite:cb01-mahler-later,k5-ogs-penal]] I frenin Tuduraidd â gwaed Cymreig yn ei wythiennau, roedd yn arwydd fod yr hen ddeddfau’n mynd heibio.",
        "Bu atgyweirio mawr eto cyn 1529. Rhoddodd Elisabeth yr arglwyddiaeth i’w ffefryn, Robert Dudley, Iarll Caerlŷr, a’i daliai o 1563, ac wedi ei farw aeth i’r Arglwydd St John o Bletso.[[cite:cb01-cadw-chirk,cb01-mahler-later]]",
        "## Dyfodiad teulu Myddelton",
        "Yn 1595 prynwyd y castell a’r arglwyddiaeth am tua £5,000 gan Thomas Myddelton, mab i lywodraethwr castell Dinbych, a wnaeth ei ffortiwn yn groser ac yn fasnachwr anturus yn Llundain. Fe’i hurddwyd yn farchog a’i wneud yn siryf Llundain yn 1603 ac yn arglwydd faer yn 1613, ac roedd ganddo gyfran yn yr Afon Newydd a gododd ei frawd Hugh i ddod â dŵr i Lundain.[[cite:g27-dwb-myddelton,cb01-cadw-chirk]]",
        "Nid anghofiodd Gymru. Bu’n aelod dros Sir Feirionnydd yn 1597, a thua diwedd ei oes ymunodd â Rowland Heylin i dalu am y Beibl Cymraeg bychan cyntaf, yn 1630.[[cite:g27-dwb-myddelton]] Roedd Beibl oes Elisabeth yn brin ac nid oedd wedi cyrraedd y bobl, felly aeth y llyfr bach hwn â’r ysgrythurau yn Gymraeg i gartrefi cyffredin.[[cite:cb01-mahler-later]] Byddai ei deulu’n byw yn y Waun am y pedwar can mlynedd nesaf.[[cite:pl-nt-chirk]]",
        "-> person-hugh-myddelton.html | Syr Huw Myddelton, ei frawd",
        "## Castell dan warchae gan ei arglwydd ei hun",
        "Yn y Rhyfel Cartref safodd ei fab, Syr Thomas Myddelton arall, gyda’r Senedd o’r dechrau, ac ym Mehefin 1643 fe’i gwnaed yn uwchfrigadydd iddi dros chwe sir Gogledd Cymru. Ond roedd gwŷr y Brenin eisoes wedi cymryd ei dŷ: ar 15 Ionawr 1643 cipiodd y Cyrnol Ellis gastell y Waun dros Siarl I, a gwnaed Syr John Watts yn llywodraethwr.[[cite:cb01-mahler-war,cb01-lewis-chirk]]",
        "Ychydig cyn Nadolig 1644 daeth Myddelton i ennill ei gastell ei hun yn ôl. Ni fynnai ei bwnio â magnelau, medd papur newydd y Brenhinwyr, ‘am mai ei dŷ ei hun ydoedd’, a bu ei wŷr yn gweithio wrth droed y mur dan gysgod planciau a byrddau. Ysgrifennodd Watts at y Tywysog Rupert ar ddydd Nadolig mai ‘fy ngherrig a’u curodd yn ôl’.[[cite:cb01-mahler-war]]",
        "Ym Medi 1645 cysgodd y Brenin Siarl ei hun noson yn y Waun ar ei daith i’r gogledd, a chadwyd y gwely y cysgodd ynddo.[[cite:cb01-mahler-war,cb01-lewis-chirk]] Yn gynnar yn 1646 gadawodd Watts y castell a gorymdeithio ymaith gyda’i garsiwn, ac ar 13 Mehefin daeth Syr Thomas yn ôl i’w gartref am y tro cyntaf ers dros dair blynedd.[[cite:cb01-mahler-war,cb01-lewis-chirk]]",
        "Blinodd Syr Thomas ar y llywodraeth newydd. Yn 1659 ymunodd â gwrthryfel Syr George Booth i adfer yr hen gyfansoddiad, a daeth y Cadfridog Lambert yn erbyn y Waun gyda morter. Ildiodd y castell, a mab Myddelton, Thomas, yn ei ddal, am ddeg o’r gloch y bore ar 24 Awst 1659.[[cite:cb01-mahler-war,cb01-lewis-chirk]] Gorchmynnodd y Senedd ei wneud yn ddiamddiffyn, a thynnwyd yr ochr orllewinol a thri o’i thyrau i lawr.[[cite:cb01-mahler-war,cb01-lewis-chirk]]",
        "Y flwyddyn wedyn daeth Siarl II adref. Ailgododd Syr Thomas yr ochr ddrylliedig o fewn blwyddyn, rhoddodd y Brenin gabinet ag arian arno i’w fab sy’n dal i sefyll yn yr oriel, ac mae’r dyddiad 1669 a’r llythrennau TM wedi’u torri ar un o’r drysau mewnol.[[cite:cb01-pennant-chirk,cb01-lewis-chirk,cb01-mahler-war,cb01-cadw-chirk]]",
        "## O gaer i blasty",
        "O hynny ymlaen tyfodd y castell yn blasty mawr. Ailgodwyd y rhes ddwyreiniol yn 1673–8, a gorffennwyd yr oriel hir, deg metr ar hugain o hyd, yn 1678, gyda cherfio gan Thomas Dugdale.[[cite:cb01-cadw-chirk,lp-chirk-coflein]] Yn 1766–78 ail-luniodd Joseph Turner yr ystafelloedd crand, ac yn y 1840au bu A. W. N. Pugin, y pensaer Gothig mawr, yn gweithio yma gyda J. G. Crace, ac aeth ei fab E. W. Pugin ymlaen ar ei ôl. Adferodd Syr Arthur Blomfield y capel yn 1894.[[cite:cb01-cadw-chirk]] Goleuwyd y castell gan waith nwy o 1857.[[cite:lp-chirk-coflein]]",
        "Edmygai Pennant y salŵn, hanner cant a chwech wrth saith troedfedd ar hugain, a’r oriel, gan troedfedd o hyd ac yn llawn portreadau.[[cite:cb01-pennant-chirk]] Y tu allan, tirluniodd William Emes y gerddi a’r parc o 1764 ymlaen.[[cite:lp-chirk-coflein]]",
        "Mewn haearn y mae gwaith enwocaf y Waun. Rhwng 1718 a 1721 gwnaeth dau frawd, Robert a John Davies, gofaint haearn o Groes Foel ger Bers, sgrin a gatiau mawr i’r blaengwrt i Syr Richard Myddelton. Cyfrif Cadw mai dyma’r gorau o’u holl waith, yn deilwng o’i gymharu â gwaith haearn Jean Tijou yn Hampton Court.[[cite:g75-cadw-chirkgates]] Wedi’u paentio’n ddu ac aur a’u coroni ag arfbais Myddelton, symudwyd hwy allan i’r parc yn 1770, ac er 1888 maent yn sefyll rhwng dau borthdy wrth fynedfa Llwyn-y-Cil.[[cite:g75-coflein-chirkgates,g75-cadw-chirkgates]]",
        "## Clawdd Offa yn y parc",
        "Mae Clawdd Offa’n rhedeg trwy barc y castell. Yn 2018 cloddiodd Ymddiriedolaeth Archaeolegol Clwyd-Powys ddarn ger y Waun lle nad oedd fawr i’w weld ar yr wyneb, a chafodd y ffos a’r clawdd mewn cyflwr da.[[cite:g29-belford-dykes]] Mae dyddiadau o’r cloddio yn y Waun bellach yn gosod codi’r clawdd, am y tro, ar ddiwedd yr wythfed ganrif neu ddechrau’r nawfed.[[cite:g74-oda-panel13]] Saif y castell, yng ngeiriau Pennant, ‘ar linell Clawdd Offa’, ar yr hen ffin rhwng dwy bobl.[[cite:cb01-pennant-chirk]]",
        "-> place-offasdyke.html | Clawdd Offa",
        "## Yr Arglwydd Howard de Walden",
        "Yn yr ugeinfed ganrif bu’r castell am flynyddoedd yn gartref i Thomas Scott-Ellis, yr Arglwydd Howard de Walden, y daethai ei deulu o Wrecsam. Bu’n noddwr mawr i ddrama a cherddoriaeth yng Nghymru. Ysgrifennodd libretos opera ar hen storïau Cymru, yn eu plith The Children of Don a Dylan, gyda cherddoriaeth gan Josef Holbrooke, a bu’n Llywydd Amgueddfa Genedlaethol Cymru ac yn un o lywodraethwyr y Llyfrgell Genedlaethol.[[cite:g24-dwb-howarddewalden]] Gwnaeth ragor o waith ar y castell yn 1912–13.[[cite:cb01-cadw-chirk]]",
        "## I’r genedl",
        "Yn 1978 prynwyd y castell i’r genedl trwy’r Gronfa Dir Genedlaethol. Fe’i hatgyweiriwyd gan y Swyddfa Gymreig, ac yn 1981 aeth i ofal yr Ymddiriedolaeth Genedlaethol.[[cite:g75-dp-chirk]] Daliodd teulu Myddelton i gadw cartref yn y castell wedi hynny, nes o’r diwedd, wedi pedwar can mlynedd, i’r teulu adael eu fflat, am fod cymaint o ymwelwyr yn dod, tua 80,000 y flwyddyn.[[cite:g75-dp-chirk]]",
        "Mae ymwelwyr yn dal i ddod i mewn trwy gatiau haearn gwyn y brodyr Davies. Mae tâl am y castell a’r ardd, ac mae’r ystad, gyda’i darn o Glawdd Offa, yn rhydd i gerdded ynddi.[[cite:pl-nt-chirk]] I lawr yn y dyffryn, wrth yr hen dderwen yn Adwy’r Beddau, mae’r ffordd yn dal i redeg lle bu gwŷr Owain yn aros yn y coed.[[cite:g24-pcw-oak]]",
        "-> town-chirk.html | Tref y Waun",
        "-> place-chirk-aqueduct.html | Traphont Ddŵr y Waun a Rhaeadr y Bedol",
    ])


# ======================================================================= Powis
LONG["powis"] = dict(
    en=[
        "Castell Powys rises on its long ridge of red rock above Y Trallwng. It was raised not by a Norman baron but by the Welsh princes of Powys, and from their stronghold it grew, without a break, into one of the great houses of Wales, famous for its terraced gardens.[[cite:g19-coflein-powis,cb01-cadw-powis,g73-coflein-powis]]",
        "|| Built by | The princes of Powys Wenwynwyn[[cite:cb01-cadw-powis,g19-coflein-powis]]",
        "|| Welsh name | Y Castell Coch, the red castle[[cite:cb01-lewis-welshpool]]",
        "|| Length along the ridge | About 162 metres[[cite:lp-powis-coflein]]",
        "|| Rebuilt | About 1300, and as a great house from 1587[[cite:cb01-cadw-powis]]",
        "|| Cared for by | The National Trust, since 1952[[cite:cb01-cadw-powis]]",
        "## The red castle by the pool",
        "The town below takes its English name from a pool. Samuel Lewis wrote of a lake of great depth, now in the castle park, called Llyn Du, the black lake, and the town was Pool long before it was Welshpool.[[cite:cb01-lewis-welshpool]] The earliest written names, of 1253–4, are Capella de Trallu’g and the Latin Pola, and Leland first wrote ‘Welshpool’ in about 1530.[[cite:g02-cpat-welshpool]]",
        "The castle had its own name in Welsh. From the colour of its stone it was called Y Castell Coch, the red castle, and Lewis found that the Welsh still called it so in his day.[[cite:cb01-lewis-welshpool]] J. E. Lloyd noted that it stands in the old township of Trallwm Gollen, a little apart from the two townships of the town.[[cite:cb01-lloyd-pool]]",
        "## The princes of Powys",
        "Powys was one of the oldest kingdoms of Wales, and its princes came of the line of Bleddyn ap Cynfyn. In 1111 Bleddyn’s son Cadwgan, restored to southern Powys, was planning to build a castle at Trallwng Llywelyn, the later Welshpool, when he was killed there.[[cite:g02-dwb-cadwgan]] So this place was already chosen as a seat of the princes before the stone castle rose.",
        "The princes of Powys had moved more than once. Pennant wrote that when they were driven from Pengwern, the old name of Shrewsbury, they made their home at Mathrafal in the fertile vale of Meifod, and from then on the kingdom was called the kingdom of Powys or of Mathrafal.[[cite:cb01-pennant-holt]] The ridge above the Pool, closer to the Severn and the border, would become the seat of the southern princes in their turn.",
        "After the death of Madog ap Maredudd, the last king of all Powys, in 1160, the kingdom was shared out. The south came to Owain Cyfeiliog and then to his son Gwenwynwyn, and from Gwenwynwyn’s day it was called Powys Wenwynwyn, broadly the old county of Montgomery, while the north became Powys Fadog, after Madog ap Gruffudd Maelor.[[cite:pm-gwenwynwyn-dwb,dwb-owain-cyfeiliog]]",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn, father of the line",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, the last king of all Powys",
        "## Owain Cyfeiliog, prince and poet",
        "Cadw thinks the ridge was a Welsh stronghold from about 1170, probably of Owain Cyfeiliog and his heirs.[[cite:cb01-cadw-powis]] Owain was lord of Cyfeiliog from 1149 and later of southern Powys. He stood with Owain Gwynedd against Henry II in 1165, and Gerald of Wales named him among the three princes of Wales famed for justice, wisdom and moderation.[[cite:dwb-owain-cyfeiliog]]",
        "He was a fine poet too. The Red Book of Hergest heads his great poem ‘Hirlas owein. Owein kyveiliawc ehun ae cant’, ‘the Hirlas of Owain; Owain Cyfeiliog himself sang it’, and each verse begins ‘Dywallaw di’r corn’, pour the horn, as the prince calls for the long blue drinking horn to be carried to his warriors one by one.[[cite:g83-evans-hirlas]]",
        "In 1170 Owain founded the Cistercian abbey of Strata Marcella, Ystrad Marchell, near Y Trallwng. About 1195 he handed his lands to his son and retired to the abbey, and he died there in 1197.[[cite:dwb-owain-cyfeiliog]] Three hundred years later the abbey was still a home of Welsh poetry: twenty-three poems survive to its abbot Dafydd ab Owain, by at least fourteen poets.[[cite:fin3-gutorglyn-dafydd]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "## Gwenwynwyn wins back his castle",
        "Gwenwynwyn was a fiery leader, and his attacks on the border soon brought the king’s chief minister into the field. In September 1196 Archbishop Hubert laid siege to Gwenwynwyn’s castle at Trallwng, which the English called Pool. His men could not scale the walls, so they dug beneath them, and the garrison was allowed to march out with the honours of war.[[cite:cb01-lloyd-pool]]",
        "Before the year was out Gwenwynwyn had won his castle back, and, in Lloyd’s words, ‘it was now his turn to show magnanimity and allow the foe to retire unscathed in battle array’.[[cite:cb01-lloyd-pool]] Where that first castle stood is not certain. Domen Gastell, a motte and bailey by the flood plain below the town, is first named in that same year, though it may go back to 1111.[[cite:g02-cpat-welshpool,cb01-lloyd-pool]]",
        "Gwenwynwyn then looked south. When he won Arwystli in 1197, almost all the land between the Tanat and the Severn, reaching into the valleys of the Dyfi and the upper Wye, came under his rule. In his early years he made the boldest bid for the leadership of Wales ever made by a prince of the royal house of Powys.[[cite:pm-gwenwynwyn-dwb]] Lloyd wrote that his aim was ‘to reclaim for Powys her old predominance in Central Wales’.[[cite:cb01-lloyd-pool]] He was a generous friend to the monks of Strata Marcella, and the National Library of Wales still keeps his charters to the abbey, from 1185 to 1207.[[cite:pm-gwenwynwyn-dwb]]",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "## Gruffudd ap Gwenwynwyn’s castle",
        "The first castle on this ridge is credited to Gwenwynwyn’s son, Gruffudd ap Gwenwynwyn, in the middle of the 1200s.[[cite:g19-coflein-powis]] A curved stretch of the south wall of the inner ward may be older still, part of a shell keep of the late 1100s.[[cite:cb01-cadw-powis]] The princes may have made the town below into a borough as early as the 1240s, and a market is recorded there in 1252.[[cite:g02-cpat-welshpool]]",
        "From his castle at Pool, Gruffudd ruled almost the whole of what became Montgomeryshire.[[cite:cb01-lloyd-pool]] For years he held to the English crown, and in 1257 Llywelyn ap Gruffudd came down the Severn and burnt the little town around his castle. But on 12 December 1263 he made his peace with Llywelyn as his overlord, and for ten years he was the prince’s firm ally, marching with him against Caerphilly in 1271.[[cite:cb01-lloyd-pool,cp-lloyd-753]]",
        "In 1274 the two princes fell out. Llywelyn summoned Gruffudd to his new castle of Dolforwyn, close by on the Severn, and when Gruffudd’s family left for Shrewsbury, the castle at Pool was manned and the banner of Powys was set ‘streaming from the height of the topmost tower’.[[cite:b3g-brut-1277,cb01-lloyd-pool]] Llywelyn took the castle and almost destroyed it.[[cite:cb01-lloyd-pool,g19-coflein-powis]] After the war of 1277 Gruffudd was given back his lands, and a new castle was soon begun.[[cite:g19-coflein-powis]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-dolforwyn.html | Dolforwyn, Llywelyn’s castle on the Severn",
        "## Baron de la Pole",
        "In 1286 Gruffudd’s son, Owain ap Gruffudd ap Gwenwynwyn, Prince of Powys, did homage to Edward I as Baron de la Pole, the name taken from Pola, the old Latin name of Y Trallwng. A great rebuilding followed in about 1300, and it set the shape of the castle we see today: an outer bailey to the west, and an inner ward round a courtyard, entered between twin gate towers.[[cite:cb01-cadw-powis,g02-cpat-welshpool]]",
        "So the castle passed from princes to barons without a break, still held by the line of Bleddyn ap Cynfyn. Lewis called it, in its first days, ‘Gwenwynwyn’s Castle at the Pool’, the chief home of that prince and those who came after him.[[cite:cb01-lewis-welshpool]]",
        "## Hawys Gadarn",
        "The line of the princes ended in a woman. Owain’s daughter, Hawys, called Gadarn, the hardy, became heiress when her only brother, Gruffudd, died in 1309.[[cite:g73-dwb-hawys,cb01-lewis-welshpool]] Her uncles claimed the land, saying that a woman could not hold it, but she appealed to Edward II, and in that same year she was given in marriage, with the barony of Powys, to John Charlton.[[cite:cb01-lewis-welshpool,g73-dwb-hawys]]",
        "Charlton was made Lord Powys, and it was probably then that the castle took the name of Powys, later written Powis.[[cite:cb01-lewis-welshpool]] Hawys’s sons, John and Owen, carried on the family, and the old lordship of the princes lived on in their line.[[cite:g73-dwb-hawys]]",
        "## Charltons and Greys",
        "The Charltons held the castle for several generations. Then the barony passed by marriage to Sir John Grey of Heton, who was killed at the battle of Baugé in France in 1421.[[cite:cb01-lewis-welshpool]] The eastern gate tower may have been added in the 1400s, when the Greys owned the castle.[[cite:cb01-cadw-powis]] In 1587 Edward Grey sold the ‘Red Castle’ in Powis and its lordship to Sir Edward Herbert.[[cite:g73-dwb-herbertpowis]]",
        "## The Herberts",
        "Sir Edward Herbert was the second son of William Herbert, Earl of Pembroke.[[cite:cb01-lewis-welshpool]] He began to turn the castle into a country house, largely within its medieval walls, and he added the long gallery on the north and west sides of the inner court.[[cite:cb01-cadw-powis]] Tree-ring dating shows that the timber of the state bedroom and the long gallery was felled in 1587, the very year he bought the castle.[[cite:lp-powis-coflein,g73-coflein-powis]] When he died he was buried in the church of Welshpool, where a handsome monument stands to his memory.[[cite:cb01-lewis-welshpool]]",
        "His son William was made a knight at the crowning of James I and was created Lord Powis by Charles I. When the Civil War came, Lord Powis held the castle for the King, and he once entertained Charles there.[[cite:cb01-lewis-welshpool,g73-dwb-herbertpowis]]",
        "## Taken by night, 1644",
        "By 1644 Red Castle was a store of the wealth of the whole country round, and many of the gentry had come to shelter inside its walls. On the last day of September Sir Thomas Myddelton marched from Montgomery to Welshpool with about 300 horse and 100 foot.[[cite:cb01-phil-powis]]",
        "On the night of 2 October the moon shone, and his men waited until about two in the morning for it to go down. Then the master gunner, John Arundel, fixed a petard to the gate and blew it open. After a sharp fight Lord Powis, his brother, two of his sons and many officers were taken, and the castle was found to be well stored for a long siege.[[cite:cb01-phil-powis,g73-dwb-herbertpowis]]",
        "The castle was not given back to the Herberts until the Restoration.[[cite:cb01-cadw-powis]] Parliament had ordered it to be pulled down, but on 28 April 1660 the council cancelled that order for ‘the Red Castle in Wales’, save for its outworks and some breaches in the walls.[[cite:cb01-lewis-welshpool]]",
        "## A Baroque palace and its terraces",
        "After 1660 the Herberts remade the castle in the Baroque style. New pavilions were added beside the west entrance in 1668, and under the architect William Winde the grand staircase was put in between 1674 and 1685. The alcove of the state bedroom was made soon after the Restoration from oak felled in 1663–4.[[cite:cb01-cadw-powis,g73-coflein-powis]]",
        "The family went into exile with James II in 1688, and they were not restored at Powis until 1722, though work on the castle and gardens went on in those years.[[cite:cb01-cadw-powis]] William, the second Marquess, who had the castle back in 1722, completed the great terraces cut into the slope below it. The formal Baroque garden is one of only a few in Britain still in their original form.[[cite:g73-coflein-powis]]",
        "## Clive and Bodley",
        "In the 1770s the castle was showing its age, and the Shrewsbury architect Thomas Farnolls Pritchard remodelled the south-west range as a ballroom wing in 1775–7.[[cite:cb01-cadw-powis]] The estate then passed to Edward Clive, the husband of Henrietta Herbert and eldest son of Robert Clive, who inherited in 1801 and was made Earl of Powis. Through that marriage a great collection from India came to Powis.[[cite:g73-coflein-powis,cb01-cadw-powis]]",
        "With the Clive fortune, Robert Smirke made improvements between 1820 and 1830, and in about 1904 G. F. Bodley remodelled the rooms for the fourth Earl.[[cite:cb01-cadw-powis]] When George Charles Herbert, the fourth Earl, died in 1952, he left the castle to the National Trust, and his family kept the right to live there.[[cite:g73-coflein-powis,cb01-cadw-powis]]",
        "## Reading the walls",
        "For all the changes, the old castle can still be read in the stone. The walls are of the same red sandstone that gave the castle its Welsh name, and the main way in still runs up between the two great drum towers of about 1300, by steps added in about 1670.[[cite:cb01-cadw-powis]] In the south front, where the wall curves gently, there may be the last of the princes’ shell keep, and some narrow lancet windows of the 1200s still look out over the valley.[[cite:cb01-cadw-powis]]",
        "Each age left its mark on the same walls. Smirke put back stone mullioned windows in place of the draughty sashes and raised the east gate tower by a storey to make it look more like a castle. On the late 17th-century portal at the east gate, two niches hold restored statues of two kings, Offa and Edgar. Inside, Bodley made the dining room out of two smaller rooms and redecorated the house throughout.[[cite:cb01-cadw-powis]] So a visitor walks from the gate of a Welsh prince into the rooms of a Baroque earl, and on into the gardens he cut from the rock.",
        "## Visiting",
        "The castle, its rooms and its gardens are in the care of the National Trust. Below it lies the town that the princes made a borough, which Leland called the best market in Powys.[[cite:g02-cpat-welshpool,cb01-lewis-welshpool]] A few miles up the Severn stands Dolforwyn, and to the north-west, in the vale of Meifod, lies Mathrafal, the old court of the kings of Powys.[[cite:cb01-lloyd-pool,cb01-pennant-holt]]",
        "-> town-welshpool.html | The town of Welshpool",
        "-> place-mathrafal.html | Mathrafal, the court of the kings of Powys",
        "-> place-montgomery-castle.html | Montgomery Castle, close by",
    ],
    cy=[
        "Mae Castell Powys yn codi ar ei grib hir o graig goch uwchben y Trallwng. Nid barwn Normanaidd a’i cododd ond tywysogion Cymreig Powys, ac o’u cadarnle hwy tyfodd, heb doriad, yn un o blastai mawr Cymru, yn enwog am ei erddi teras.[[cite:g19-coflein-powis,cb01-cadw-powis,g73-coflein-powis]]",
        "|| Codwyd gan | Dywysogion Powys Wenwynwyn[[cite:cb01-cadw-powis,g19-coflein-powis]]",
        "|| Enw Cymraeg | Y Castell Coch[[cite:cb01-lewis-welshpool]]",
        "|| Hyd ar hyd y grib | Tua 162 metr[[cite:lp-powis-coflein]]",
        "|| Ailgodwyd | Tua 1300, ac yn blasty o 1587[[cite:cb01-cadw-powis]]",
        "|| Yng ngofal | Yr Ymddiriedolaeth Genedlaethol, er 1952[[cite:cb01-cadw-powis]]",
        "## Y castell coch ger y llyn",
        "O lyn y daw enw Saesneg y dref islaw. Ysgrifennodd Samuel Lewis am lyn dwfn iawn, sydd bellach ym mharc y castell, o’r enw Llyn Du, a Pool oedd y dref ymhell cyn iddi fod yn Welshpool.[[cite:cb01-lewis-welshpool]] Yr enwau ysgrifenedig cynharaf, o 1253–4, yw Capella de Trallu’g a’r Lladin Pola, ac ysgrifennodd Leland ‘Welshpool’ am y tro cyntaf tua 1530.[[cite:g02-cpat-welshpool]]",
        "Roedd gan y castell ei enw ei hun yn Gymraeg. O liw ei gerrig fe’i galwyd Y Castell Coch, a chanfu Lewis fod y Cymry’n dal i’w alw felly yn ei ddydd ef.[[cite:cb01-lewis-welshpool]] Nododd J. E. Lloyd ei fod yn sefyll yn hen drefgordd Trallwm Gollen, ychydig ar wahân i ddwy drefgordd y dref.[[cite:cb01-lloyd-pool]]",
        "## Tywysogion Powys",
        "Roedd Powys yn un o deyrnasoedd hynaf Cymru, a deuai ei thywysogion o linach Bleddyn ap Cynfyn. Yn 1111 roedd mab Bleddyn, Cadwgan, wedi’i adfer i dde Powys, yn bwriadu codi castell yn Nhrallwng Llywelyn, y Trallwng wedyn, pan laddwyd ef yno.[[cite:g02-dwb-cadwgan]] Felly roedd y lle eisoes wedi’i ddewis yn llys i’r tywysogion cyn i’r castell carreg godi.",
        "Roedd tywysogion Powys wedi symud fwy nag unwaith. Ysgrifennodd Pennant iddynt, wedi’u gyrru o Bengwern, hen enw Amwythig, wneud eu cartref ym Mathrafal yn Nyffryn ffrwythlon Meifod, ac o hynny ymlaen gelwid y deyrnas yn deyrnas Powys neu Fathrafal.[[cite:cb01-pennant-holt]] Byddai’r grib uwchben y llyn, yn nes at Hafren a’r ffin, yn dod yn llys i dywysogion y de yn eu tro.",
        "Wedi marw Madog ap Maredudd, brenin olaf Powys gyfan, yn 1160, rhannwyd y deyrnas. Daeth y de i Owain Cyfeiliog ac yna i’w fab Gwenwynwyn, ac o ddyddiau Gwenwynwyn fe’i gelwid yn Bowys Wenwynwyn, yn fras hen sir Drefaldwyn, tra daeth y gogledd yn Bowys Fadog, ar ôl Madog ap Gruffudd Maelor.[[cite:pm-gwenwynwyn-dwb,dwb-owain-cyfeiliog]]",
        "-> person-bleddyn-ap-cynfyn.html | Bleddyn ap Cynfyn, tad y llinach",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, brenin olaf Powys gyfan",
        "## Owain Cyfeiliog, tywysog a bardd",
        "Cred Cadw fod y grib yn gadarnle Cymreig o tua 1170, Owain Cyfeiliog a’i etifeddion yn ôl pob tebyg.[[cite:cb01-cadw-powis]] Roedd Owain yn arglwydd Cyfeiliog o 1149 ac wedyn yn arglwydd de Powys. Safodd gydag Owain Gwynedd yn erbyn Harri II yn 1165, ac enwodd Gerallt Gymro ef ymhlith tri thywysog Cymru a oedd yn enwog am gyfiawnder, doethineb a chymedroldeb.[[cite:dwb-owain-cyfeiliog]]",
        "Roedd yn fardd gwych hefyd. Mae Llyfr Coch Hergest yn rhoi’r pennawd ‘Hirlas owein. Owein kyveiliawc ehun ae cant’ i’w gerdd fawr, ac mae pob pennill yn dechrau ‘Dywallaw di’r corn’, wrth i’r tywysog alw am gario’r corn yfed hirlas at ei ryfelwyr bob yn un.[[cite:g83-evans-hirlas]]",
        "Yn 1170 sefydlodd Owain abaty Sistersaidd Ystrad Marchell, ger y Trallwng. Tua 1195 trosglwyddodd ei diroedd i’w fab ac ymneilltuo i’r abaty, a bu farw yno yn 1197.[[cite:dwb-owain-cyfeiliog]] Dri chan mlynedd yn ddiweddarach roedd yr abaty’n gartref i farddoniaeth Gymraeg o hyd: mae tair cerdd ar hugain wedi goroesi i’w abad Dafydd ab Owain, gan o leiaf bedwar bardd ar ddeg.[[cite:fin3-gutorglyn-dafydd]]",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog",
        "## Gwenwynwyn yn adennill ei gastell",
        "Arweinydd tanbaid oedd Gwenwynwyn, a chyn hir daeth ei ymosodiadau ar y ffin â phrif weinidog y brenin i’r maes. Ym Medi 1196 bu’r Archesgob Hubert yn gwarchae ar gastell Gwenwynwyn yn y Trallwng, a alwai’r Saeson yn Pool. Ni allai ei wŷr ddringo’r muriau, felly cloddiasant oddi tanynt, a chafodd y garsiwn fynd allan ag anrhydeddau rhyfel.[[cite:cb01-lloyd-pool]]",
        "Cyn diwedd y flwyddyn roedd Gwenwynwyn wedi ennill ei gastell yn ôl, ac yng ngeiriau Lloyd, ‘ei dro ef oedd hi bellach i ddangos mawrfrydigrwydd a gadael i’r gelyn gilio’n ddianaf yn rhengoedd brwydr’.[[cite:cb01-lloyd-pool]] Nid yw’n sicr ble safai’r castell cyntaf hwnnw. Enwir Domen Gastell, mwnt a beili ger y gorlifdir islaw’r dref, gyntaf yn yr un flwyddyn, er y gall fynd yn ôl i 1111.[[cite:g02-cpat-welshpool,cb01-lloyd-pool]]",
        "Yna trodd Gwenwynwyn ei olygon tua’r de. Pan enillodd Arwystli yn 1197 daeth bron yr holl dir rhwng Tanat a Hafren, gan ymestyn i ddyffrynnoedd Dyfi a Gwy uchaf, dan ei awdurdod. Yn ei flynyddoedd cynnar gwnaeth y cais mwyaf beiddgar am arweinyddiaeth Cymru a wnaed erioed gan dywysog o dŷ brenhinol Powys.[[cite:pm-gwenwynwyn-dwb]] Ysgrifennodd Lloyd mai ei nod oedd ‘adfer i Bowys ei hen oruchafiaeth yng nghanolbarth Cymru’.[[cite:cb01-lloyd-pool]] Bu’n gyfaill hael i fynaich Ystrad Marchell, ac mae Llyfrgell Genedlaethol Cymru yn dal i gadw ei siarteri i’r abaty, o 1185 hyd 1207.[[cite:pm-gwenwynwyn-dwb]]",
        "-> person-gwenwynwyn.html | Gwenwynwyn",
        "## Castell Gruffudd ap Gwenwynwyn",
        "Priodolir y castell cyntaf ar y grib hon i fab Gwenwynwyn, Gruffudd ap Gwenwynwyn, yng nghanol y 1200au.[[cite:g19-coflein-powis]] Gall darn crwm o fur deheuol y ward fewnol fod yn hŷn eto, yn rhan o orthwr cragen o ddiwedd y 1100au.[[cite:cb01-cadw-powis]] Efallai i’r tywysogion wneud y dref islaw yn fwrdeistref mor gynnar â’r 1240au, a chofnodir marchnad yno yn 1252.[[cite:g02-cpat-welshpool]]",
        "O’i gastell yn y Trallwng rheolai Gruffudd bron y cyfan o’r hyn a ddaeth yn sir Drefaldwyn.[[cite:cb01-lloyd-pool]] Am flynyddoedd glynodd wrth goron Lloegr, ac yn 1257 daeth Llywelyn ap Gruffudd i lawr Dyffryn Hafren a llosgi’r dref fechan o gwmpas ei gastell. Ond ar 12 Rhagfyr 1263 gwnaeth heddwch â Llywelyn fel ei arglwydd, ac am ddeng mlynedd bu’n gynghreiriad cadarn i’r tywysog, gan orymdeithio gydag ef yn erbyn Caerffili yn 1271.[[cite:cb01-lloyd-pool,cp-lloyd-753]]",
        "Yn 1274 cwerylodd y ddau dywysog. Galwodd Llywelyn Ruffudd i’w gastell newydd yn Nolforwyn, gerllaw ar lan Hafren, a phan aeth teulu Gruffudd i Amwythig, rhoddwyd gwŷr ar furiau’r castell yn y Trallwng a chodwyd baner Powys ‘yn chwifio o uchder y tŵr uchaf’.[[cite:b3g-brut-1277,cb01-lloyd-pool]] Cipiodd Llywelyn y castell a’i ddinistrio bron yn llwyr.[[cite:cb01-lloyd-pool,g19-coflein-powis]] Wedi rhyfel 1277 cafodd Gruffudd ei diroedd yn ôl, a dechreuwyd castell newydd yn fuan.[[cite:g19-coflein-powis]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-dolforwyn.html | Dolforwyn, castell Llywelyn ar lan Hafren",
        "## Barwn de la Pole",
        "Yn 1286 talodd mab Gruffudd, Owain ap Gruffudd ap Gwenwynwyn, Tywysog Powys, wrogaeth i Edward I fel Barwn de la Pole, enw a gymerwyd o Pola, hen enw Lladin y Trallwng. Dilynodd ailadeiladu mawr tua 1300, a phennodd hwnnw siâp y castell a welwn heddiw: beili allanol i’r gorllewin, a ward fewnol o amgylch cwrt, gyda mynedfa rhwng dau dŵr porth.[[cite:cb01-cadw-powis,g02-cpat-welshpool]]",
        "Felly aeth y castell o dywysogion i farwniaid heb doriad, a llinach Bleddyn ap Cynfyn yn dal i’w ddal. Galwodd Lewis ef, yn ei ddyddiau cyntaf, yn ‘Gastell Gwenwynwyn yn y Trallwng’, prif gartref y tywysog hwnnw a’r rhai a ddaeth ar ei ôl.[[cite:cb01-lewis-welshpool]]",
        "## Hawys Gadarn",
        "Mewn merch y daeth llinach y tywysogion i ben. Daeth merch Owain, Hawys, a elwid Gadarn, yn aeres pan fu farw ei hunig frawd, Gruffudd, yn 1309.[[cite:g73-dwb-hawys,cb01-lewis-welshpool]] Hawliodd ei hewythrod y tir, gan ddweud na allai merch ei ddal, ond apeliodd hi at Edward II, ac yn yr un flwyddyn fe’i rhoddwyd yn wraig, ynghyd â barwniaeth Powys, i John Charlton.[[cite:cb01-lewis-welshpool,g73-dwb-hawys]]",
        "Gwnaed Charlton yn Arglwydd Powys, ac mae’n debyg mai bryd hynny y cafodd y castell yr enw Powys, a ysgrifennwyd wedyn yn Powis.[[cite:cb01-lewis-welshpool]] Aeth meibion Hawys, John ac Owen, â’r teulu ymlaen, a bu fyw hen arglwyddiaeth y tywysogion yn eu llinach hwy.[[cite:g73-dwb-hawys]]",
        "## Teuluoedd Charlton a Grey",
        "Daliodd teulu Charlton y castell am sawl cenhedlaeth. Yna aeth y farwniaeth trwy briodas i Syr John Grey o Heton, a laddwyd ym mrwydr Baugé yn Ffrainc yn 1421.[[cite:cb01-lewis-welshpool]] Efallai i’r tŵr porth dwyreiniol gael ei ychwanegu yn y 1400au, pan oedd y castell yn eiddo i deulu Grey.[[cite:cb01-cadw-powis]] Yn 1587 gwerthodd Edward Grey y ‘Castell Coch’ ym Mhowys a’i arglwyddiaeth i Syr Edward Herbert.[[cite:g73-dwb-herbertpowis]]",
        "## Teulu Herbert",
        "Roedd Syr Edward Herbert yn ail fab i William Herbert, Iarll Penfro.[[cite:cb01-lewis-welshpool]] Dechreuodd droi’r castell yn blasty, o fewn ei furiau canoloesol gan mwyaf, ac ychwanegodd yr oriel hir ar ochrau gogleddol a gorllewinol y cwrt mewnol.[[cite:cb01-cadw-powis]] Dengys dyddio cylchoedd coed i bren ystafell wely’r wladwriaeth a’r oriel hir gael ei gwympo yn 1587, yr union flwyddyn y prynodd y castell.[[cite:lp-powis-coflein,g73-coflein-powis]] Pan fu farw fe’i claddwyd yn eglwys y Trallwng, lle saif cofeb hardd er cof amdano.[[cite:cb01-lewis-welshpool]]",
        "Gwnaed ei fab William yn farchog adeg coroni Iago I, a’i greu’n Arglwydd Powis gan Siarl I. Pan ddaeth y Rhyfel Cartref, daliodd yr Arglwydd Powis y castell dros y Brenin, a bu Siarl yn westai iddo yno unwaith.[[cite:cb01-lewis-welshpool,g73-dwb-herbertpowis]]",
        "## Cipio’r castell liw nos, 1644",
        "Erbyn 1644 roedd y Castell Coch yn stordy i gyfoeth yr holl wlad o’i gwmpas, ac roedd llawer o’r bonedd wedi dod i lochesu o fewn ei furiau. Ar ddiwrnod olaf Medi gorymdeithiodd Syr Thomas Myddelton o Drefaldwyn i’r Trallwng gyda thua 300 o farchogion a 100 o wŷr traed.[[cite:cb01-phil-powis]]",
        "Ar noson 2 Hydref roedd y lleuad yn disgleirio, ac arhosodd ei wŷr tan tua dau o’r gloch y bore iddi fachlud. Yna gosododd y prif fagnelwr, John Arundel, betard wrth y porth a’i chwythu ar agor. Wedi ymladd ffyrnig daliwyd yr Arglwydd Powis, ei frawd, dau o’i feibion a llawer o swyddogion, a chafwyd y castell yn llawn bwyd ar gyfer gwarchae hir.[[cite:cb01-phil-powis,g73-dwb-herbertpowis]]",
        "Ni roddwyd y castell yn ôl i deulu Herbert tan yr Adferiad.[[cite:cb01-cadw-powis]] Roedd y Senedd wedi gorchymyn ei dynnu i lawr, ond ar 28 Ebrill 1660 diddymodd y cyngor y gorchymyn hwnnw i’r ‘Castell Coch yng Nghymru’, ac eithrio’i allfuriau a rhai bylchau yn y muriau.[[cite:cb01-lewis-welshpool]]",
        "## Palas Baróc a’i derasau",
        "Wedi 1660 ail-luniodd teulu Herbert y castell yn null y Baróc. Ychwanegwyd pafiliynau newydd o boptu’r fynedfa orllewinol yn 1668, a than y pensaer William Winde gosodwyd y grisiau mawr rhwng 1674 a 1685. Gwnaed cilfach ystafell wely’r wladwriaeth yn fuan wedi’r Adferiad o dderw a gwympwyd yn 1663–4.[[cite:cb01-cadw-powis,g73-coflein-powis]]",
        "Aeth y teulu’n alltud gydag Iago II yn 1688, ac ni chawsant eu hadfer ym Mhowis tan 1722, er i’r gwaith ar y castell a’r gerddi fynd rhagddo yn y blynyddoedd hynny.[[cite:cb01-cadw-powis]] William, yr ail Ardalydd, a gafodd y castell yn ôl yn 1722, a gwblhaodd y terasau mawr a dorrwyd i’r llethr islaw. Mae’r ardd Faróc ffurfiol yn un o ychydig ym Mhrydain sy’n dal yn eu ffurf wreiddiol.[[cite:g73-coflein-powis]]",
        "## Clive a Bodley",
        "Yn y 1770au roedd y castell yn dangos ei oed, ac ail-luniodd y pensaer o Amwythig Thomas Farnolls Pritchard y rhes dde-orllewinol yn adain ddawnsfa yn 1775–7.[[cite:cb01-cadw-powis]] Yna aeth yr ystad i Edward Clive, gŵr Henrietta Herbert a mab hynaf Robert Clive, a etifeddodd yn 1801 ac a wnaed yn Iarll Powis. Trwy’r briodas honno daeth casgliad mawr o India i Bowis.[[cite:g73-coflein-powis,cb01-cadw-powis]]",
        "Gyda ffortiwn teulu Clive gwnaeth Robert Smirke welliannau rhwng 1820 a 1830, a thua 1904 ail-luniodd G. F. Bodley yr ystafelloedd i’r pedwerydd Iarll.[[cite:cb01-cadw-powis]] Pan fu farw George Charles Herbert, y pedwerydd Iarll, yn 1952, gadawodd y castell i’r Ymddiriedolaeth Genedlaethol, a chadwodd ei deulu’r hawl i fyw yno.[[cite:g73-coflein-powis,cb01-cadw-powis]]",
        "## Darllen y muriau",
        "Er yr holl newidiadau, gellir darllen yr hen gastell yn y garreg o hyd. Mae’r muriau o’r un tywodfaen coch a roddodd i’r castell ei enw Cymraeg, ac mae’r brif ffordd i mewn yn dal i redeg i fyny rhwng y ddau dŵr crwn mawr o tua 1300, ar hyd grisiau a ychwanegwyd tua 1670.[[cite:cb01-cadw-powis]] Yn y ffrynt deheuol, lle mae’r mur yn crymu’n ysgafn, efallai fod gweddillion olaf gorthwr cragen y tywysogion, ac mae rhai ffenestri main cul o’r 1200au yn dal i edrych allan dros y dyffryn.[[cite:cb01-cadw-powis]]",
        "Gadawodd pob oes ei hôl ar yr un muriau. Rhoddodd Smirke ffenestri myliwn carreg yn ôl yn lle’r ffenestri codi drafftiog a chodi’r tŵr porth dwyreiniol un llawr yn uwch i’w wneud yn debycach i gastell. Ar y porth o ddiwedd yr 17eg ganrif wrth y fynedfa ddwyreiniol, mae dwy gilfach yn dal cerfluniau adferedig o ddau frenin, Offa ac Edgar. Y tu mewn, gwnaeth Bodley yr ystafell fwyta o ddwy ystafell lai ac ailaddurno’r tŷ drwyddo draw.[[cite:cb01-cadw-powis]] Felly mae ymwelydd yn cerdded o borth tywysog Cymreig i ystafelloedd iarll Baróc, ac ymlaen i’r gerddi a dorrodd o’r graig.",
        "## Ymweld",
        "Mae’r castell, ei ystafelloedd a’i erddi yng ngofal yr Ymddiriedolaeth Genedlaethol. Islaw iddo gorwedd y dref a wnaeth y tywysogion yn fwrdeistref, a alwodd Leland yn farchnad orau Powys.[[cite:g02-cpat-welshpool,cb01-lewis-welshpool]] Ychydig filltiroedd i fyny Hafren saif Dolforwyn, ac i’r gogledd-orllewin, yn Nyffryn Meifod, gorwedd Mathrafal, hen lys brenhinoedd Powys.[[cite:cb01-lloyd-pool,cb01-pennant-holt]]",
        "-> town-welshpool.html | Tref y Trallwng",
        "-> place-mathrafal.html | Mathrafal, llys brenhinoedd Powys",
        "-> place-montgomery-castle.html | Castell Trefaldwyn, gerllaw",
    ])


# ======================================================================= Castell Coch
LONG["castell-coch"] = dict(
    en=[
        "Castell Coch, the red castle, rises out of the beech woods on the steep side of the Taff gorge above Tongwynlais, its round towers crowned with tall pointed roofs. It looks like a castle from a book of old stories, and in a way it is one: a dream of the Middle Ages built in the 1870s. But beneath it lie the walls of a real castle of the 1200s, set where the Taff breaks out of the hills on to the plain of Cardiff.[[cite:cb01-cadw-coch,g82-cadw-castellcoch]]",
        "|| Stands | On the wooded hillside above the Taff, north of Tongwynlais[[cite:cb01-cadw-coch]]",
        "|| First castle | 12th and 13th centuries, by the de Clares[[cite:cb01-cadw-coch]]",
        "|| Rebuilt | 1875–91, by William Burges for the 3rd Marquess of Bute[[cite:cb01-cadw-coch]]",
        "|| Listed | Grade I, ‘one of the major historic buildings of Wales’[[cite:cb01-cadw-coch]]",
        "|| Cared for by | Cadw[[cite:g82-cadw-castellcoch]]",
        "## The gate of the Taff",
        "Three rivers cut through the long ridge that shuts off the plain of south-east Wales (Gwent and Morgannwg) from the hills: the Ebwy, the Rhymni and the Taff. G. T. Clark, who described the ruins in the 1850s, saw that the heights on each side of the Taff pass ‘must always have been regarded by the inhabitants of the country as places of great security’.[[cite:cb01-clark-coch]]",
        "On the west bank the great sandstone mass of the Garth rises to 981 feet, crowned by two burial mounds that can be seen from the coast of Somerset. The east bank, where the castle stands, is lower but steeper, a hill of mountain limestone with lichen-stained crags.[[cite:cb01-clark-coch]] Near its top, across the north-eastern side, Clark found lines of defence hewn out of the rock, and he wrote that their size showed ‘the value attached to the place, as a fortress, by the Cymry’.[[cite:cb01-clark-coch]]",
        "There was reason in the choice. From this height, Clark wrote, the long ships of raiders from the sea could be seen while still far from the shore, and warning given to the people of the plain. A beacon lit on the headland of Penarth, answered here or on the Garth opposite, would be passed on from the summits of the mountains of Brecon and Carmarthen, and carry the news over the whole southern coast.[[cite:cb01-clark-coch]] The later castle was not built on the summit itself but lower down, on a natural shelf of limestone about two hundred yards long and seventy broad, with an easy way in from the east that probably joined the old road from Cardiff to Rhiwbeina.[[cite:cb01-clark-coch]]",
        "## Ifor Bach’s country",
        "The hills north of the castle were Senghennydd, the land between the Rhymni and the Taff. For more than a century after the Normans came to Glamorgan these hills were still ruled by Welsh lords, and the greatest of them was Ifor ap Meurig, called Ifor Bach for his short height. His wife Nest was a sister of the Lord Rhys of Deheubarth, and in J. E. Lloyd’s words ‘no man excelled him in daring and resource’.[[cite:cp-lloyd-ifor]]",
        "Gerald of Wales tells his famous deed. William, Earl of Gloucester, tried to take land from Ifor, ‘a man of short stature, but of great courage’. Cardiff castle had high walls, a hundred and twenty men-at-arms, many bowmen and a strong watch, yet Ifor scaled the walls in the dead of night, seized the earl, the countess and their only son, and carried them off into the woods. He did not let them go until he had won back all that had been taken from him.[[cite:g08-gerald-cardiff,cp-lloyd-ifor]]",
        "Where was Ifor’s own stronghold? Clark believed that it seems to have been on the high ground above the later Castell Coch, looking down over the plain of Cardiff.[[cite:cf-morgan-ivor]] Samuel Lewis, writing in 1849, said plainly that Castell Coch had been ‘built by Ivor ab Cadivor (called also Ivor Bâch) to defend the pass up the valley of the Tâf’, and a Victorian directory said the castle had been built by the Welsh to hold back the Normans and was long held by Ifor Bach.[[cite:cb01-lewis-whitchurch,g82-genuki-tongwynlais]] So the red castle has always been bound up with Ifor’s name.",
        "-> person-ifor-bach.html | Ifor Bach, lord of Senghennydd",
        "## Ifor’s heirs",
        "Ifor’s family held Senghennydd after him for a hundred years. His son Gruffudd, a nephew of the Lord Rhys, was one of the Welsh lords who went with Rhys to meet Henry II in 1175. Another son, Cadwallon, rose in 1211 and carried the war down into the lowlands of Glamorgan. Gruffudd’s son Rhys was lord of Senghennydd in the 1240s, and after him came his son, Gruffudd ap Rhys.[[cite:cp-lloyd-ifor]]",
        "Gruffudd ap Rhys was, in Lloyd’s words, the ‘last of the ruling house of Senghenydd’. Early in 1267 he was seized at Cardiff, perhaps for favouring Llywelyn ap Gruffudd, and sent across the sea to Kilkenny in Ireland.[[cite:cp-lloyd-753]] Clark wrote that Senghennydd was ‘too strong and too near Cardiff to be left in native hands’.[[cite:cp-lom-130]] Even so, Ifor’s line lived on, and in the time of Edward II one of his descendants was allowed a fortlet on his own ground at Whitchurch, at the foot of the gorge.[[cite:cp-lom-130]]",
        "-> place-senghennydd.html | Senghennydd",
        "## Gilbert de Clare’s castle",
        "Once Senghennydd was in his hands, Gilbert de Clare, Earl of Gloucester and lord of Glamorgan, set out to guard it against Llywelyn ap Gruffudd, Prince of Wales, whose power now reached down the valleys. In 1268 he began the great fortress of Caerffili at the mouth of the Rhymni valley, and he also built Castell Coch to guard the Taff, a round tower at Whitchurch on the plain below, and later Morlais near the head of the Taff.[[cite:cp-lom-130,cp-lloyd-753]]",
        "Cadw’s record of the building finds two stages of work by the de Clares. First an earth mound of the 1000s was cased in stone and ringed with curved walls; then a hall range was added, with round drum towers rising from square bases, and an entrance tower a little later.[[cite:cb01-cadw-coch]] Cadw says the castle was once used by Gilbert de Clare as a hunting lodge.[[cite:g82-cadw-castellcoch]] It was called the red castle from the colour of its stone, and Clark noted that it was named so beside Caerffili, which was called the blue castle.[[cite:cb01-clark-coch]]",
        "-> place-caerffili.html | Caerffili, the great castle of the same earl",
        "## The castle Clark saw",
        "Before Burges came, the castle was a ruin thick with brushwood, and Clark measured what was left. He found a castle shaped like a triangle, with a round tower at each corner, each tower forty feet across. The north tower was the best kept, three storeys high, with vaulted rooms, and its top room had no fewer than three great fireplaces.[[cite:cb01-clark-coch]]",
        "Clark read the north tower room by room. The lowest room, below the level of the court, may have been a dungeon: eighteen feet across, with walls more than ten feet thick and only loopholes for windows, reached by a vaulted passage with steps. The middle room stood level with the court and had a fireplace, its flue carried up inside the wall, and a passage in the thickness of the wall led to a small chamber in a square turret where the tower met the curtain. The top room was reached by an outside stair beside the hall, and had a flat timber roof with ramparts above it.[[cite:cb01-clark-coch]] In the east tower a gallery wound down inside the wall to the room below, and the gate lay between the south tower and a small half-round tower on the curtain, with a portcullis and doors, reached by a causeway over the moat.[[cite:cb01-clark-coch]]",
        "Between the north and south towers ran a vaulted hall, about thirty feet long, with narrow windows high in the outer wall that ‘command a fine view’. On the weakest side, towards the hill, the great curtain wall had been made twice as strong by a second wall six feet thick built against it. A deep, dry moat was hewn in the rock, and beyond it lay an outer court and the footings of more towers guarding the road from the east.[[cite:cb01-clark-coch]]",
        "Two of the towers had been blown apart by mines. Clark judged that no part of the castle was Norman, and that it belonged to the reign of Henry III, a little earlier than Caerffili.[[cite:cb01-clark-coch]] He also recorded what the people of the valley remembered: ‘the Welsh, who certainly were not wanting in courage, did, according to tradition, more than once take this castle’.[[cite:cb01-clark-coch]]",
        "## Llywelyn Bren and after",
        "The castle did not stand long. Cadw thinks it was probably partly destroyed in the Welsh rising in Glamorgan of 1316, the rising of Llywelyn Bren, lord of Senghennydd.[[cite:cb01-cadw-coch]] When the antiquary John Leland passed in the 1530s, he found it ‘all in ruin..but high’.[[cite:cb01-cadw-coch]] Clark thought that, as the key of the upper country, it must have seen many a rush of the Welsh down the valley, as far as the days of Owain Glyndŵr.[[cite:cb01-clark-coch]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "-> event-llywelyn-bren-rises.html | The rising of 1316",
        "The ruin passed with the lordship. In 1551 William Herbert was made Baron Herbert of Cardiff and Earl of Pembroke and given Cardiff Castle with Caerffili and Castell Coch. The Glamorgan lands passed to the Windsors in 1703, and in 1776, by the marriage of Charlotte Jane Windsor to Lord Mountstuart, later the first Marquess of Bute, they came to the Butes.[[cite:cf-cc-herberts]] By Clark’s day the castle was ‘the property of the Marquis of Bute’.[[cite:cb01-clark-coch]]",
        "## Bute and Burges",
        "John Patrick Crichton-Stuart, the third Marquess of Bute, was six months old when his father died in March 1848, and he inherited a vast estate. Cardiff Castle calls him ‘one of the greatest private patrons of architecture this country has seen’.[[cite:cf-cc-butes]] By the time he left Oxford he was said to be the richest man in the world.[[cite:cb01-cadw-cochmore]]",
        "The architect William Burges was the son of a successful civil engineer. The two men met in 1865 and found that they shared a love of medieval art and building.[[cite:cb01-cadw-cochmore]] Work began at Cardiff Castle as soon as Bute came of age in 1868, and Bute set up workshops that employed, in Cardiff Castle’s words, ‘the finest Welsh craftsmen’.[[cite:cb01-cadw-cochmore,cf-cc-butes]]",
        "About three years later Burges turned to Castell Coch. He offered two choices: to leave the ruins as they were, or to restore them ‘as a country residence for occasional occupation in the summer’.[[cite:cb01-cadw-cochmore]] Before any building began, G. T. Clark made an assessment of the site, and in 1872 Burges dug part of it himself. The rebuilding rested on what they found, on medieval painted manuscripts and on the research of the day.[[cite:cb01-cadw-coch]]",
        "-> place-cardiff-castle.html | Cardiff Castle, the Butes’ other great work",
        "## Building the dream",
        "The work ran from 1875 to 1891.[[cite:cb01-cadw-coch]] Around the two great towers and the lofty hall of Gilbert de Clare’s castle, Burges rebuilt the gatehouse, raised the towers and gave them conical roofs topped with copper-gilt weathervanes. He added a wall-walk and a timber fighting gallery, and inside he put in central heating.[[cite:cb01-cadw-cochmore]]",
        "The finished castle has three round towers, the Well Tower, the Kitchen Tower and the Keep Tower, around a near-circular court, with an entrance tower, a working portcullis and a wooden drawbridge. The old stonework can still be told from the new: rough rubble below, dressed and tooled stone above. Over the gate stands a painted statue of the Virgin and Child by Ceccardo Fucigna.[[cite:cb01-cadw-coch]]",
        "## The rooms",
        "Inside, the rooms are among the richest of their age. The banqueting hall has a painted ceiling and walls, portraits and crests of the Bute family, and above its great fireplace a tall painted figure of St Lucius by Thomas Nicholls.[[cite:cb01-cadw-coch]] The drawing room in the Keep Tower is eight-sided. Over its chimneypiece stand the Three Fates, its walls are painted with plants and animals, and its vault is a sky of birds and stars, with butterflies on the ribs.[[cite:cb01-cadw-coch]]",
        "Higher in the towers are Lord Bute’s bedroom, with its painted ceiling and huge chimney breast, and Lady Bute’s bedroom, a perfectly round room under a dome set with mirrors, its fireplace bearing a figure of Psyche holding the Bute shield.[[cite:cb01-cadw-coch]]",
        "Burges did not live to see it finished. When he died suddenly in 1881, only the banqueting hall had been fully decorated and furnished.[[cite:cb01-cadw-cochmore]] His assistant J. S. Chapple and the craftsman William Frame led a team that carried on for another ten years, and the painting was designed by H. W. Lonsdale. As the work went on, the style moved from Burges’s Gothic towards the softer pictures of nature of the Aesthetic Movement.[[cite:cb01-cadw-coch,cb01-cadw-cochmore]]",
        "## The quiet years",
        "For all that work, the castle was little used. There is no record of the marquess staying there after 1881, and some rooms were never finished.[[cite:cb01-cadw-coch,cb01-cadw-cochmore]] In the Second World War British and American troops were quartered in it, surely one of the grandest barracks in the world.[[cite:cb01-cadw-cochmore]] In 1972 Burges’s stone roof tiles were replaced with slates.[[cite:cb01-cadw-coch]]",
        "## Castell Coch today",
        "Castell Coch is now in the care of Cadw, and more than sixty couples a year are married in the drawing room.[[cite:g82-cadw-castellcoch,cb01-cadw-cochmore]] Below it lies Tongwynlais, a village of about two thousand people, where the Taff Trail passes on its way up the valley.[[cite:g82-tcc-tongwynlais]] From the road the towers still rise out of the woods where Ifor Bach once kept watch over the plain, and where the Cymry cut their defences into the rock above the river.[[cite:cf-morgan-ivor,cb01-clark-coch]]",
        "-> town-tongwynlais.html | Tongwynlais, the village below",
        "-> town-cardiff.html | Cardiff",
    ],
    cy=[
        "Mae Castell Coch yn codi o’r coed ffawydd ar ochr serth ceunant Taf uwchben Tongwynlais, a thoeau tal pigfain ar ei dyrau crwn. Mae’n edrych fel castell o lyfr hen storïau, ac mewn ffordd dyna ydyw: breuddwyd o’r Oesoedd Canol a godwyd yn y 1870au. Ond oddi tano gorwedd muriau castell go iawn o’r 1200au, a godwyd lle mae Taf yn torri allan o’r bryniau i wastadedd Caerdydd.[[cite:cb01-cadw-coch,g82-cadw-castellcoch]]",
        "|| Saif | Ar ochr y bryn coediog uwchben Taf, i’r gogledd o Dongwynlais[[cite:cb01-cadw-coch]]",
        "|| Castell cyntaf | 12fed a 13eg ganrif, gan deulu de Clare[[cite:cb01-cadw-coch]]",
        "|| Ailgodwyd | 1875–91, gan William Burges i 3ydd Ardalydd Bute[[cite:cb01-cadw-coch]]",
        "|| Rhestredig | Gradd I, ‘un o adeiladau hanesyddol pwysicaf Cymru’[[cite:cb01-cadw-coch]]",
        "|| Yng ngofal | Cadw[[cite:g82-cadw-castellcoch]]",
        "## Porth Taf",
        "Mae tair afon yn torri trwy’r grib hir sy’n cau gwastadedd de-ddwyrain Cymru (Gwent a Morgannwg) oddi wrth y bryniau: Ebwy, Rhymni a Thaf. Gwelodd G. T. Clark, a ddisgrifiodd yr adfeilion yn y 1850au, fod y bryniau ar bob ochr i fwlch Taf ‘yn sicr wedi’u hystyried erioed gan drigolion y wlad yn fannau diogel iawn’.[[cite:cb01-clark-coch]]",
        "Ar y lan orllewinol mae talp mawr tywodfaen y Garth yn codi i 981 troedfedd, a dwy garnedd gladdu ar ei gopa y gellir eu gweld o arfordir Gwlad yr Haf. Mae’r lan ddwyreiniol, lle saif y castell, yn is ond yn fwy serth, bryn o garreg galch a chreigiau wedi’u staenio gan gen.[[cite:cb01-clark-coch]] Ger ei gopa, ar draws yr ochr ogledd-ddwyreiniol, cafodd Clark linellau amddiffyn wedi’u naddu o’r graig, ac ysgrifennodd fod eu maint yn dangos ‘y gwerth a roddai’r Cymry ar y lle fel caer’.[[cite:cb01-clark-coch]]",
        "Roedd rheswm dros y dewis. O’r uchder hwn, ysgrifennodd Clark, gellid gweld llongau hir ysbeilwyr o’r môr tra oeddent ymhell o’r lan o hyd, a rhoi rhybudd i bobl y gwastadedd. Byddai coelcerth a gyneuid ar bentir Penarth, o’i hateb yma neu ar y Garth gyferbyn, yn cael ei throsglwyddo o gopaon mynyddoedd Brycheiniog a Chaerfyrddin, gan gludo’r newydd dros holl arfordir y de.[[cite:cb01-clark-coch]] Nid ar y copa ei hun y codwyd y castell diweddarach, ond yn is i lawr, ar silff naturiol o garreg galch tua dau gan llath o hyd a saith deg o led, gyda ffordd hawdd i mewn o’r dwyrain a ymunai, yn ôl pob tebyg, â’r hen ffordd o Gaerdydd i Riwbeina.[[cite:cb01-clark-coch]]",
        "## Gwlad Ifor Bach",
        "Senghennydd oedd y bryniau i’r gogledd o’r castell, y tir rhwng Rhymni a Thaf. Am fwy na chanrif wedi i’r Normaniaid ddod i Forgannwg, arglwyddi Cymreig oedd yn dal i reoli’r bryniau hyn, a’r mwyaf ohonynt oedd Ifor ap Meurig, a elwid Ifor Bach am ei fod yn fyr o gorff. Roedd ei wraig Nest yn chwaer i’r Arglwydd Rhys o Ddeheubarth, ac yng ngeiriau J. E. Lloyd ‘nid oedd neb a’i curai mewn beiddgarwch a dyfeisgarwch’.[[cite:cp-lloyd-ifor]]",
        "Mae Gerallt Gymro’n adrodd ei gamp enwog. Ceisiodd William, Iarll Caerloyw, gymryd tir oddi ar Ifor, ‘gŵr byr o gorff, ond o wroldeb mawr’. Roedd gan gastell Caerdydd furiau uchel, cant ac ugain o wŷr arfog, llawer o saethwyr a gwyliadwriaeth gref, ac eto dringodd Ifor y muriau ym marw’r nos, cipio’r iarll, yr iarlles a’u hunig fab, a’u dwyn i’r coed. Ni ollyngodd hwy’n rhydd nes iddo ennill yn ôl y cwbl a gymerwyd oddi arno.[[cite:g08-gerald-cardiff,cp-lloyd-ifor]]",
        "Ble roedd cadarnle Ifor ei hun? Credai Clark ei fod, yn ôl pob golwg, ar y tir uchel uwchben y Castell Coch diweddarach, yn edrych i lawr dros wastadedd Caerdydd.[[cite:cf-morgan-ivor]] Dywedodd Samuel Lewis, yn ysgrifennu yn 1849, yn blaen i Gastell Coch gael ei ‘godi gan Ifor ap Cadifor (a elwir hefyd Ifor Bach) i amddiffyn y bwlch i fyny Dyffryn Taf’, a dywedodd cyfeirlyfr o oes Victoria i’r castell gael ei godi gan y Cymry i ddal y Normaniaid yn ôl a’i ddal yn hir gan Ifor Bach.[[cite:cb01-lewis-whitchurch,g82-genuki-tongwynlais]] Felly mae’r castell coch wedi’i glymu wrth enw Ifor erioed.",
        "-> person-ifor-bach.html | Ifor Bach, arglwydd Senghennydd",
        "## Etifeddion Ifor",
        "Daliodd teulu Ifor Senghennydd ar ei ôl am gan mlynedd. Roedd ei fab Gruffudd, nai i’r Arglwydd Rhys, yn un o’r arglwyddi Cymreig a aeth gyda Rhys i gwrdd â Harri II yn 1175. Cododd mab arall, Cadwallon, yn 1211 a dwyn y rhyfel i lawr i fro Morgannwg. Roedd mab Gruffudd, Rhys, yn arglwydd Senghennydd yn y 1240au, ac ar ei ôl daeth ei fab, Gruffudd ap Rhys.[[cite:cp-lloyd-ifor]]",
        "Gruffudd ap Rhys oedd, yng ngeiriau Lloyd, ‘olaf tŷ llywodraethol Senghennydd’. Yn gynnar yn 1267 fe’i daliwyd yng Nghaerdydd, efallai am ffafrio Llywelyn ap Gruffudd, a’i anfon dros y môr i Kilkenny yn Iwerddon.[[cite:cp-lloyd-753]] Ysgrifennodd Clark fod Senghennydd ‘yn rhy gryf ac yn rhy agos i Gaerdydd i’w adael yn nwylo’r brodorion’.[[cite:cp-lom-130]] Er hynny, bu fyw llinach Ifor, ac yn amser Edward II caniatawyd i un o’i ddisgynyddion amddiffynfa fechan ar ei dir ei hun yn yr Eglwys Newydd, wrth droed y ceunant.[[cite:cp-lom-130]]",
        "-> place-senghennydd.html | Senghennydd",
        "## Castell Gilbert de Clare",
        "Unwaith roedd Senghennydd yn ei ddwylo, aeth Gilbert de Clare, Iarll Caerloyw ac arglwydd Morgannwg, ati i’w warchod rhag Llywelyn ap Gruffudd, Tywysog Cymru, yr oedd ei rym bellach yn cyrraedd i lawr y cymoedd. Yn 1268 dechreuodd gaer fawr Caerffili wrth geg Cwm Rhymni, a chododd hefyd Gastell Coch i warchod Taf, tŵr crwn yn yr Eglwys Newydd ar y gwastadedd islaw, a Morlais yn ddiweddarach ger blaen Taf.[[cite:cp-lom-130,cp-lloyd-753]]",
        "Mae cofnod Cadw o’r adeilad yn canfod dau gam o waith gan deulu de Clare. Yn gyntaf gorchuddiwyd twmpath pridd o’r 1000au â cherrig a’i amgylchynu â muriau crwm; yna ychwanegwyd rhes neuadd, gyda thyrau crwn yn codi o seiliau sgwâr, a thŵr mynediad ychydig wedyn.[[cite:cb01-cadw-coch]] Dywed Cadw i Gilbert de Clare ddefnyddio’r castell unwaith yn borthdy hela.[[cite:g82-cadw-castellcoch]] Fe’i galwyd y castell coch o liw ei gerrig, a nododd Clark iddo gael yr enw hwnnw ochr yn ochr â Chaerffili, a elwid y castell glas.[[cite:cb01-clark-coch]]",
        "-> place-caerffili.html | Caerffili, castell mawr yr un iarll",
        "## Y castell a welodd Clark",
        "Cyn i Burges ddod, adfail yn llawn prysgwydd oedd y castell, a mesurodd Clark yr hyn oedd ar ôl. Cafodd gastell ar ffurf triongl, gyda thŵr crwn ar bob cornel, pob tŵr yn ddeugain troedfedd ar draws. Y tŵr gogleddol oedd yn y cyflwr gorau, yn dri llawr o uchder, gydag ystafelloedd cromennog, ac roedd gan ei ystafell uchaf dri lle tân mawr, dim llai.[[cite:cb01-clark-coch]]",
        "Darllenodd Clark y tŵr gogleddol fesul ystafell. Efallai mai daeargell oedd yr ystafell isaf, islaw lefel y cwrt: deunaw troedfedd ar draws, gyda muriau dros ddeg troedfedd o drwch a dim ond saethdyllau’n ffenestri, a llwybr cromennog â grisiau’n arwain iddi. Safai’r ystafell ganol ar yr un lefel â’r cwrt, ac roedd ganddi le tân, a’i ffliw’n codi y tu mewn i’r mur, ac arweiniai llwybr yn nhrwch y mur at siambr fach mewn tyred sgwâr lle cyfarfyddai’r tŵr â’r llenfur. Cyrhaeddid yr ystafell uchaf ar hyd grisiau allanol wrth ymyl y neuadd, ac roedd ganddi do gwastad o goed a rhagfuriau uwch ei ben.[[cite:cb01-clark-coch]] Yn y tŵr dwyreiniol troellai oriel i lawr y tu mewn i’r mur i’r ystafell isod, ac roedd y porth rhwng y tŵr deheuol a thŵr bach hanner crwn ar y llenfur, gyda phorthcwlis a drysau, a sarn dros y ffos yn arwain ato.[[cite:cb01-clark-coch]]",
        "Rhwng y tyrau gogleddol a deheuol rhedai neuadd gromennog, tua deg troedfedd ar hugain o hyd, gyda ffenestri cul yn uchel yn y mur allanol sy’n ‘rhoi golygfa hardd’. Ar yr ochr wannaf, tua’r bryn, roedd y llenfur mawr wedi’i wneud ddwywaith mor gryf gan ail fur chwe throedfedd o drwch a godwyd yn ei erbyn. Naddwyd ffos ddofn, sych yn y graig, a thu hwnt iddi gorweddai cwrt allanol a seiliau rhagor o dyrau yn gwarchod y ffordd o’r dwyrain.[[cite:cb01-clark-coch]]",
        "Roedd dau o’r tyrau wedi’u chwythu ar wahân gan ffrwydron. Barnodd Clark nad oedd dim o’r castell yn Normanaidd, ac mai i deyrnasiad Harri III y perthynai, ychydig yn gynharach na Chaerffili.[[cite:cb01-clark-coch]] Cofnododd hefyd yr hyn a gofiai pobl y cwm: ‘yn ôl traddodiad, cipiodd y Cymry, nad oedd yn brin o wroldeb yn sicr, y castell hwn fwy nag unwaith’.[[cite:cb01-clark-coch]]",
        "## Llywelyn Bren a’r cyfnod wedyn",
        "Ni safodd y castell yn hir. Cred Cadw iddo gael ei ddinistrio’n rhannol, yn ôl pob tebyg, yng ngwrthryfel y Cymry ym Morgannwg yn 1316, gwrthryfel Llywelyn Bren, arglwydd Senghennydd.[[cite:cb01-cadw-coch]] Pan aeth yr hynafiaethydd John Leland heibio yn y 1530au, cafodd ef ‘yn adfail i gyd..ond yn uchel’.[[cite:cb01-cadw-coch]] Credai Clark, gan mai ef oedd allwedd y wlad uchaf, iddo weld llawer rhuthr gan y Cymry i lawr y cwm, hyd ddyddiau Owain Glyndŵr.[[cite:cb01-clark-coch]]",
        "-> person-llywelyn-bren.html | Llywelyn Bren",
        "-> event-llywelyn-bren-rises.html | Gwrthryfel 1316",
        "Aeth yr adfail gyda’r arglwyddiaeth. Yn 1551 gwnaed William Herbert yn Farwn Herbert o Gaerdydd ac yn Iarll Penfro a rhoi iddo Gastell Caerdydd gyda Chaerffili a Chastell Coch. Aeth tiroedd Morgannwg i deulu Windsor yn 1703, ac yn 1776, trwy briodas Charlotte Jane Windsor â’r Arglwydd Mountstuart, Ardalydd cyntaf Bute wedyn, daethant i deulu Bute.[[cite:cf-cc-herberts]] Erbyn dydd Clark roedd y castell yn ‘eiddo Ardalydd Bute’.[[cite:cb01-clark-coch]]",
        "## Bute a Burges",
        "Roedd John Patrick Crichton-Stuart, trydydd Ardalydd Bute, yn chwe mis oed pan fu farw ei dad ym Mawrth 1848, ac etifeddodd ystad enfawr. Mae Castell Caerdydd yn ei alw’n ‘un o noddwyr preifat mwyaf pensaernïaeth a welodd y wlad hon’.[[cite:cf-cc-butes]] Erbyn iddo adael Rhydychen dywedid mai ef oedd y dyn cyfoethocaf yn y byd.[[cite:cb01-cadw-cochmore]]",
        "Roedd y pensaer William Burges yn fab i beiriannydd sifil llwyddiannus. Cyfarfu’r ddau yn 1865 a chanfod eu bod yn rhannu cariad at gelfyddyd ac adeiladau’r Oesoedd Canol.[[cite:cb01-cadw-cochmore]] Dechreuodd y gwaith yng Nghastell Caerdydd cyn gynted ag y daeth Bute i’w oed yn 1868, a sefydlodd Bute weithdai a gyflogai, yng ngeiriau Castell Caerdydd, ‘y crefftwyr Cymreig gorau’.[[cite:cb01-cadw-cochmore,cf-cc-butes]]",
        "Tua thair blynedd wedyn trodd Burges at Gastell Coch. Cynigiodd ddau ddewis: gadael yr adfeilion fel yr oeddent, neu eu hadfer ‘yn gartref gwledig i fyw ynddo ambell dro yn yr haf’.[[cite:cb01-cadw-cochmore]] Cyn dechrau adeiladu gwnaeth G. T. Clark asesiad o’r safle, ac yn 1872 cloddiodd Burges ran ohono ei hun. Seiliwyd yr ailadeiladu ar yr hyn a gawsant, ar lawysgrifau canoloesol lliwgar ac ar ymchwil y dydd.[[cite:cb01-cadw-coch]]",
        "-> place-cardiff-castle.html | Castell Caerdydd, gwaith mawr arall teulu Bute",
        "## Codi’r freuddwyd",
        "Parhaodd y gwaith o 1875 hyd 1891.[[cite:cb01-cadw-coch]] O amgylch dau dŵr mawr a neuadd uchel castell Gilbert de Clare, ailgododd Burges y porthdy, codi’r tyrau’n uwch a rhoi iddynt doeau conigol â cheiliogod gwynt copr euraid ar eu pennau. Ychwanegodd rodfa ar y mur ac oriel ymladd o bren, a thu mewn gosododd wres canolog.[[cite:cb01-cadw-cochmore]]",
        "Mae gan y castell gorffenedig dri thŵr crwn, Tŵr y Ffynnon, Tŵr y Gegin a Thŵr y Gorthwr, o amgylch cwrt sydd bron yn grwn, gyda thŵr mynediad, porthcwlis sy’n gweithio a phont godi bren. Gellir dweud yr hen gerrig oddi wrth y newydd o hyd: rwbel garw islaw, cerrig wedi’u naddu a’u trin uwchben. Uwchben y porth saif cerflun lliw o’r Forwyn a’r Plentyn gan Ceccardo Fucigna.[[cite:cb01-cadw-coch]]",
        "## Yr ystafelloedd",
        "Y tu mewn, mae’r ystafelloedd ymhlith y cyfoethocaf yn eu hoes. Mae gan y neuadd wledda nenfwd a muriau wedi’u paentio, portreadau ac arfbeisiau teulu Bute, ac uwchben ei lle tân mawr ffigur tal lliwgar o Sant Lucius gan Thomas Nicholls.[[cite:cb01-cadw-coch]] Mae’r ystafell groeso yn Nhŵr y Gorthwr yn wythochrog. Uwchben ei simnai saif y Tair Tynged, mae ei muriau wedi’u paentio â phlanhigion ac anifeiliaid, a’i chromen yn awyr o adar a sêr, gyda gloÿnnod byw ar yr asennau.[[cite:cb01-cadw-coch]]",
        "Yn uwch yn y tyrau mae ystafell wely’r Arglwydd Bute, gyda’i nenfwd wedi’i baentio a’i simnai anferth, ac ystafell wely’r Arglwyddes Bute, ystafell gwbl gron dan gromen wedi’i gosod â drychau, a ffigur o Psyche yn dal tarian Bute ar ei lle tân.[[cite:cb01-cadw-coch]]",
        "Ni fu Burges fyw i’w weld wedi’i orffen. Pan fu farw’n sydyn yn 1881, dim ond y neuadd wledda oedd wedi’i haddurno a’i dodrefnu’n llawn.[[cite:cb01-cadw-cochmore]] Arweiniodd ei gynorthwyydd J. S. Chapple a’r crefftwr William Frame dîm a aeth ymlaen am ddeng mlynedd arall, a chynlluniwyd y paentio gan H. W. Lonsdale. Wrth i’r gwaith fynd rhagddo, symudodd yr arddull o Gothig Burges tuag at luniau tynerach o fyd natur y Mudiad Esthetig.[[cite:cb01-cadw-coch,cb01-cadw-cochmore]]",
        "## Y blynyddoedd tawel",
        "Er yr holl waith, ychydig o ddefnydd a wnaed o’r castell. Nid oes cofnod o’r ardalydd yn aros yno wedi 1881, ac ni orffennwyd rhai ystafelloedd byth.[[cite:cb01-cadw-coch,cb01-cadw-cochmore]] Yn yr Ail Ryfel Byd lletywyd milwyr Prydeinig ac Americanaidd ynddo, un o farics crandiaf y byd, siawns.[[cite:cb01-cadw-cochmore]] Yn 1972 rhoddwyd llechi yn lle teils to carreg Burges.[[cite:cb01-cadw-coch]]",
        "## Castell Coch heddiw",
        "Mae Castell Coch bellach yng ngofal Cadw, ac mae mwy na thrigain o barau’r flwyddyn yn priodi yn yr ystafell groeso.[[cite:g82-cadw-castellcoch,cb01-cadw-cochmore]] Islaw iddo gorwedd Tongwynlais, pentref o tua dwy fil o bobl, lle mae Llwybr Taf yn mynd heibio ar ei ffordd i fyny’r cwm.[[cite:g82-tcc-tongwynlais]] O’r ffordd mae’r tyrau’n dal i godi o’r coed lle bu Ifor Bach unwaith yn gwylio dros y gwastadedd, a lle naddodd y Cymry eu hamddiffynfeydd yn y graig uwchben yr afon.[[cite:cf-morgan-ivor,cb01-clark-coch]]",
        "-> town-tongwynlais.html | Tongwynlais, y pentref islaw",
        "-> town-cardiff.html | Caerdydd",
    ])

LONG["holt-castle"] = dict(
    en=[
        "Holt Castle stands on a pinnacle of red sandstone beside the river Dee, where Wales looks across the water to Cheshire. Little is left today: a few courses of dressed stone, a flight of steps and a single pointed doorway. Yet for four hundred years this was one of the great castles of the March, the head of the lordship of Bromfield and Yale, the strongroom of earls and a king, and in the end one of the last places in Wales to hold out for Charles I.[[cite:cb01-tj-holt,cb01-cadw-holt]] Its stones were carried away down the river, but its story can still be read in the old surveys, in an inventory of every room, and in the rock itself.",
        "|| Stands | On the west bank of the Dee at Holt, beside the old bridge to Farndon[[cite:cb01-lewis-holt]]",
        "|| Built | Between 1282 and about 1308, by John de Warenne, Earl of Surrey[[cite:cb01-tj-holt]]",
        "|| Plan | A regular five-sided castle, with a tower at each corner[[cite:cb01-cadw-holt]]",
        "|| Old names | Castrum Leonis, Chastellion, the Castle of Lyons[[cite:cb01-tj-holt,g24-cpat-holt]]",
        "|| Listed | Grade II*, and a scheduled monument[[cite:cb01-cadw-holt]]",
        "## Before the castle",
        "The place was busy long before the castle. Bronze Age remains have been found on the site.[[cite:cb01-cadw-holt]] In the first to third centuries AD a large Roman works depot lay just north-west of the later town, making tiles and pottery, mainly for the legionary fortress at Chester.[[cite:g24-cpat-holt]] A dig in 2024 by the University of Chester, Heneb and the Portable Antiquities Scheme found a Roman settlement near the tileworks, with a stamped legionary tile, and what is thought to be an early medieval longhouse, a very rare find in north-east Wales (Clwyd).[[cite:g24-chester-holt]] Tiles from Holt travelled far: one in the Roman bath house at Prestatyn still carries the paw prints of a dog that stepped on it while it dried in the sun.[[cite:g24-ptc-bathhouse]]",
        "Pennant saw Roman coins found here, of Antoninus, Gallienus and Constantine, and he guessed that the Welsh had called the place Castell Lleon, the castle of the legion. He thought that English borderers mistook Lleon for the plural of llew, a lion, and so the castle came to be called the Castle of Lions.[[cite:cb01-pennant-holt,cb01-lewis-holt]] Whatever the root, the castle was Castrum Leonis or Chastellion all through the Middle Ages. The name Holt itself, first written Holte in 1326, is Old English holt, a wood.[[cite:cb01-tj-holt,g24-cpat-holt]]",
        "This was the land of Powys. Pennant traced the old bounds of the kingdom, which once ran from the Broxton hills in Cheshire south to Pengwern, the old name of Shrewsbury. When Henry III made peace with Llywelyn ap Gruffudd in 1267, the Dee was agreed to be the border as far as ‘Castrum Leonum, or Holt’.[[cite:cb01-pennant-holt]]",
        "## The princes of Powys Fadog",
        "In time the old kingdom of Powys was divided, and its northern part became Powys Fadog. Pennant listed its lands: the two Maelors, Yale, Hope, Mold, Edeirnion, Glyndyfrdwy and the country around Chirk and Oswestry.[[cite:cb01-pennant-holt]] Its princes ruled from the high crag of Dinas Brân above Llangollen, and Gruffudd ap Madog probably rebuilt that castle in stone in about 1270.[[cite:g73-coflein-dinasbran]] From 1257 until his death Gruffudd held to the Welsh side, and in 1270 his four sons laid their mother’s settlement before Llywelyn ap Gruffudd, ‘then prince of Wales’, for his approval.[[cite:cb01-mahler-mortimers,cb01-lloyd-dragon]]",
        "-> place-dinasbran.html | Dinas Brân, the castle of the princes of Powys Fadog",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, prince of Powys Fadog",
        "-> person-mared-ferch-gruffudd.html | Mared, lady of Bromfield, who fought for her sons’ land",
        "The wars of 1277 and 1282 ended their rule in Bromfield. In 1277 Bromfield and the middle Dee were cleared by the king’s forces, and the keeping of Dinas Brân passed into English hands.[[cite:db2-morris]] Pennant later told a dark tale: that two young heirs of the family were given into the keeping of John de Warenne and Roger Mortimer, and drowned under Holt bridge. Margaret Mahler went back to the records and showed that all four sons of Gruffudd ap Madog grew up and inherited their lands, and Holt bridge was not built until 1345.[[cite:cb01-pennant-holt,cb01-mahler-mortimers,cb01-lewis-holt]] One of those sons, Gruffudd, kept Glyndyfrdwy, and from him came Owain Glyndŵr.[[cite:cb01-mahler-mortimers]]",
        "## A new castle by the ford",
        "On 7 October 1282, towards the end of the second war, Edward I granted the new Marcher lordship of Bromfield and Yale to his close friend John de Warenne, sixth Earl of Surrey. It was one of five new lordships made in north-east Wales (Clwyd) at that time. The lordship came with Dinas Brân, but its hilltop was no place for the centre of a new lordship, so Warenne chose a new site, close to an important ferry across the Dee into Cheshire.[[cite:cb01-tj-holt]] After Holt was built, Dinas Brân was left to fall.[[cite:g19-coflein-dinasbran]]",
        "The castle was first named in a record of 1311, which looks back to a grant of 1308 that required a mounted man-at-arms to serve for forty days at the castle of Chastellion. So it was built between 1282 and 1308. Warenne died in 1304, and his son William had already been killed at a tournament, so the castle was most likely the old earl’s own work.[[cite:cb01-tj-holt]] Pennant gave the same story: Warenne began the castle and left it for his family to finish.[[cite:cb01-pennant-holt]]",
        "The builders did something remarkable. They cut the plan of the castle down into the living rock, so that the lowest storey and the bases of the five towers were carved out of the sandstone itself, and the stone they took out was used to build the walls above. What was left was a deep, broad moat on three sides, with the Dee on the fourth.[[cite:cb01-tj-holt,cb01-pennant-holt,cb01-lewis-holt]] Beside the castle grew a new town of settlers. Its first charter was given in 1285, and by 1315 Holt had 152 burgesses, and a park of about a hundred acres lay to the south of the castle.[[cite:g24-cpat-holt,cb01-tj-holt]]",
        "## Five towers round a five-sided court",
        "Holt was built as a regular pentagon: a single court with ranges of buildings against each of its five walls and a tower at each corner. The corner towers were round, with flared bases and slender watch turrets.[[cite:cb01-cadw-holt,cb01-lewis-holt]] In the moat in front of the gate stood a square tower, called in 1495 the Chequer Tower, reached by a timber bridge; beyond it a drawbridge crossed a rock-cut moat thirty feet deep or more to a second gate, closed by an iron portcullis.[[cite:cb01-tj-holt]] On the river side a great quay jutted into the Dee.[[cite:cb01-pennant-holt]]",
        "By 1495 the five round towers had names: the Glazier’s Tower, the Goldsmith’s Tower, another tower, the Chapel Tower and the Kitchen Tower. Deep beneath the Chapel Tower was a dungeon called Pottrell’s Pit, and a channel cut from the river led to a water gate at its foot.[[cite:cb01-tj-holt]] Few castles in Britain were built to so strict a geometry. Rick Turner and Chris Jones-Jenkins, who made a digital model of Holt, asked whether the number five meant something, as it does on the pentangle shield of Sir Gawain, which stood for the five wounds of Christ and the five joys of the Virgin Mary.[[cite:cb01-tj-holt]]",
        "## The strongroom of the earls",
        "When the last Warenne earl died in 1347, the Black Prince came and stayed at the castle from July into August, and his council told him the lordship was worth two thousand marks a year. But it went to the Fitzalans, earls of Arundel.[[cite:cb01-tj-holt]] The Fitzalans were very rich. The historian Rees Davies wrote that for Richard Fitzalan, the fourth earl, Holt ‘was his premier castle treasury in Wales and stood as a defiant symbol of his power in the area’.[[cite:cb01-tj-holt]] Every three weeks the courts of the lordship were held in front of the outer gate, with a great court every six months.[[cite:cb01-tj-holt]]",
        "## The king’s treasure",
        "In 1397 Richard II had the Earl of Arundel tried and beheaded, and took his lands. The king stayed at Holt in January 1398 and came back again that summer. In July and November he ordered Robert Kyng, his master mason at Chester, and the king’s carpenter to take twenty skilled masons and twenty carpenters to work on the castle.[[cite:cb01-tj-holt]] Over the winter that followed, wagon loads of coin were sent to Holt from London. Pennant and Lewis both record that the king lodged there plate and jewels worth 200,000 marks, and 100,000 marks in money.[[cite:cb01-tj-holt,cb01-pennant-holt,cb01-lewis-holt]]",
        "The Frenchman Jean Creton, who rode with the king, wrote that Holt stood loftily on a rock and was ‘so strong and sound, that in my opinion, considering the height upon which it is seated, it could not have been taken by force in ten years’. But when Henry Bolingbroke came in August 1399, the garrison of a hundred men-at-arms gave up the castle and all its treasure without a fight.[[cite:cb01-tj-holt]]",
        "## Glyndŵr and the charter",
        "The lordship went back to the Fitzalans under Henry IV. Then, in September 1400, Owain Glyndŵr was proclaimed Prince of Wales at Glyndyfrdwy, and within days his men struck at Ruthin, Denbigh, Rhuddlan, Flint, Hawarden, Holt, Oswestry and Welshpool.[[cite:b3h-ogs-1400]] They attacked the borough of Holt, though the castle itself was not besieged.[[cite:cb01-tj-holt]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "The rising left its mark on the town’s charter. When Thomas, Earl of Arundel, gave Holt a new charter in 1410 from his ‘castle of Lyons’, he granted its freedoms only to the burgesses who were Englishmen. Lewis wrote that the earl was wary of the Welsh, ‘who were ever on the alert to throw off the English yoke’.[[cite:cb01-pennant-holt,cb01-lewis-holt]] In the same year the earl let the people of Holt dig coal and turf at Brymbo.[[cite:t3a-lewis-brymbo]]",
        "## Sir William Stanley’s house",
        "After 1415 the lordship was shared among heirs, and in 1484 it passed to Sir William Stanley, partly by purchase. He made Holt his chief home, and in thanks he gave the font in Holt church, carved with the arms of the lords of the place.[[cite:cb01-tj-holt,cb01-pennant-holt]] When Henry Tudor marched across Wales in 1485, Stanley set out with his army from Holt, and his men turned the day at Bosworth.[[cite:cb01-tj-holt]]",
        "-> event-victory-at-bosworth.html | Victory at Bosworth",
        "Ten years later Stanley was beheaded for treason, and the king’s men listed everything in the castle on 28 January 1495. They walked from room to room: the hall, three great chambers, a chamber for strangers, a chamber for gentlewomen, the constable’s chamber, the chapel, a counting house and the Treasure House.[[cite:cb01-tj-holt]] Lewis wrote that Stanley had repaired and altered the castle at great expense, and the king found there more than forty thousand marks in money and plate.[[cite:cb01-lewis-holt,cb01-pennant-holt]]",
        "From the order of the rooms in the inventory, the castle can be rebuilt on paper. Lady Elizabeth Stanley’s rooms were on the ground floor. Sir William lived on the first floor, around the hall, which lay between the Chapel Tower and the Kitchen Tower; food was carried across the court from the kitchen and up the stairs to the low end of the hall. From the high end a door led into the great chamber, and from there into the chapel, the counting house and the Treasure House. In all there were only twenty-six beds in the castle.[[cite:cb01-tj-holt]]",
        "## Tudor years",
        "Holt stayed with the Crown. In 1534 Henry VIII’s son Henry Fitzroy was given possession of the lordship at its capital, Holt, and later Thomas Seymour, the Lord Admiral, stored a great magazine of arms there before his fall in 1549.[[cite:cb01-pennant-holt,cb01-lewis-holt]] When Basingwerk Abbey was closed, the lead from its church roof was used to repair Holt Castle.[[cite:g78-britexp-basingwerk]] In 1587 the poet Thomas Churchyard praised it: ‘The seate is fine, and trimly buylt about, With lodgings fayre, and goodly roums throughout’.[[cite:cb01-tj-holt]]",
        "-> place-basingwerk.html | Basingwerk Abbey",
        "## The Civil War",
        "In the Civil War the bridge at Holt was a pass of great importance over the Dee. On 7 November 1643 Sir William Brereton and Sir Thomas Myddelton came from Nantwich and won the bridge and part of the town, but the Royalists under Colonel John Robinson of Gwersyllt ‘stoutly defended and kept’ the castle.[[cite:cb01-phil-holt]] Two years later Sir Marmaduke Langdale’s men marched all night to Holt, where Sir Richard Lloyd of Esclusham, the King’s Attorney-General for North Wales, now commanded.[[cite:cb01-phil-holt]]",
        "In 1646, after Chester fell, Holt was besieged. A Parliament officer wrote: ‘Holt hath been besieged ever since the taking of Chester. It is a very strong place. Starving is the only way that we can use against that place.’ Sir Richard Lloyd made many sallies and won relief, and held out for months longer.[[cite:cb01-phil-holt,ha-phil-brothers]] The writers do not agree on the day of surrender. Phillips thought it came towards the end of October 1646, while Lewis gives January 1647, and Turner and Jones-Jenkins give 13 January 1647, on terms.[[cite:cb01-phil-holt,cb01-lewis-holt,cb01-tj-holt]] Sir Richard was allowed to go overseas with three hundred pounds, and Parliament ordered the castle to be pulled down.[[cite:cb01-pennant-holt]]",
        "## Stone for Eaton Hall",
        "The end came slowly. Between 1675 and 1683 much of the castle was taken down and its stone was carried by barge down the Dee to build Sir Thomas Grosvenor’s new Eaton Hall near Chester.[[cite:cb01-tj-holt,cb01-cadw-holt]] When John Norden drew the castle in 1620 he had already found it ‘nowe in great decay’, but his plan, with later drawings, still shows how it looked.[[cite:cb01-cadw-holt]]",
        "## Holt Castle today",
        "For a long time the ruin was overgrown. Then, over four years, Wrexham County Borough Council and the Holt Local History Society cleared it, dug trenches across the court and the towers, and opened the court to visitors again in July 2015.[[cite:cb01-tj-holt,g24-wrexhamcom-holtcastle]] The digs proved that the bases of the corner towers had been cut from the bedrock and faced with dressed stone. Today a visitor can stand in the five-sided court and look across the Dee to England, by the old stone bridge of eight arches that stands where a bridge first replaced the ferry in the 1300s.[[cite:cb01-tj-holt,cb01-lewis-holt,g24-cpat-holt]]",
        "-> town-holt.html | The village of Holt",
        "-> place-chirk.html | Chirk Castle, built in the same years",
        "-> town-wrexham.html | Wrexham",
    ],
    cy=[
        "Saif Castell Holt ar binacl o dywodfaen coch ar lan afon Dyfrdwy, lle mae Cymru’n edrych dros y dŵr at Swydd Gaer. Ychydig sydd ar ôl heddiw: ambell gwrs o gerrig nadd, rhes o risiau ac un drws bwaog pigfain. Ac eto am bedwar can mlynedd roedd hwn yn un o gestyll mawr y Mers, pen arglwyddiaeth Brwmffild ac Iâl, cell drysor ieirll a brenin, ac yn y diwedd yn un o’r lleoedd olaf yng Nghymru i ddal allan dros Siarl I.[[cite:cb01-tj-holt,cb01-cadw-holt]] Cludwyd ei gerrig i ffwrdd i lawr yr afon, ond gellir darllen ei stori o hyd yn yr hen arolygon, mewn rhestr o bob ystafell, ac yn y graig ei hun.",
        "|| Saif | Ar lan orllewinol Dyfrdwy yn Holt, wrth ymyl yr hen bont i Farndon[[cite:cb01-lewis-holt]]",
        "|| Codwyd | Rhwng 1282 a thua 1308, gan John de Warenne, Iarll Surrey[[cite:cb01-tj-holt]]",
        "|| Cynllun | Castell pumochrog rheolaidd, â thŵr ar bob cornel[[cite:cb01-cadw-holt]]",
        "|| Hen enwau | Castrum Leonis, Chastellion, Castell Lyons[[cite:cb01-tj-holt,g24-cpat-holt]]",
        "|| Rhestredig | Gradd II*, ac yn heneb gofrestredig[[cite:cb01-cadw-holt]]",
        "## Cyn y castell",
        "Roedd y lle’n brysur ymhell cyn y castell. Cafwyd olion o’r Oes Efydd ar y safle.[[cite:cb01-cadw-holt]] Rhwng y ganrif gyntaf a’r drydedd ganrif roedd depo gwaith Rhufeinig mawr ychydig i’r gogledd-orllewin o’r dref ddiweddarach, yn gwneud teils a chrochenwaith, i gaer y lleng yng Nghaer yn bennaf.[[cite:g24-cpat-holt]] Yn 2024 cafodd cloddiad gan Brifysgol Caer, Heneb a’r Cynllun Henebion Cludadwy anheddiad Rhufeinig ger y gwaith teils, gyda theilsen leng wedi’i stampio, a’r hyn y credir ei fod yn dŷ hir o’r Oesoedd Canol cynnar, peth prin iawn yng ngogledd-ddwyrain Cymru.[[cite:g24-chester-holt]] Teithiodd teils Holt ymhell: mae un ym maddondy Rhufeinig Prestatyn yn dal i ddwyn olion pawennau ci a gamodd arni tra oedd yn sychu yn yr haul.[[cite:g24-ptc-bathhouse]]",
        "Gwelodd Pennant ddarnau arian Rhufeinig a gafwyd yma, o Antoninus, Gallienus a Chystennin, a thybiodd mai Castell Lleon, castell y lleng, oedd enw’r Cymry ar y lle. Credai i wŷr y gororau o Saeson gamgymryd Lleon am luosog llew, ac felly y daeth y castell i gael ei alw’n Gastell y Llewod.[[cite:cb01-pennant-holt,cb01-lewis-holt]] Beth bynnag am wraidd yr enw, Castrum Leonis neu Chastellion oedd y castell drwy’r Oesoedd Canol. Mae’r enw Holt ei hun, a ysgrifennwyd gyntaf yn Holte yn 1326, yn Hen Saesneg holt, coed.[[cite:cb01-tj-holt,g24-cpat-holt]]",
        "Tir Powys oedd hwn. Olrheiniodd Pennant hen ffiniau’r deyrnas, a redai unwaith o fryniau Broxton yn Swydd Gaer i’r de hyd Bengwern, hen enw Amwythig. Pan wnaeth Harri III heddwch â Llywelyn ap Gruffudd yn 1267, cytunwyd mai Dyfrdwy fyddai’r ffin hyd ‘Castrum Leonum, neu Holt’.[[cite:cb01-pennant-holt]]",
        "## Tywysogion Powys Fadog",
        "Ymhen amser rhannwyd hen deyrnas Powys, a daeth ei rhan ogleddol yn Bowys Fadog. Rhestrodd Pennant ei thiroedd: y ddau Faelor, Iâl, yr Hob, yr Wyddgrug, Edeirnion, Glyndyfrdwy a’r wlad o amgylch y Waun a Chroesoswallt.[[cite:cb01-pennant-holt]] Rheolai ei thywysogion o graig uchel Dinas Brân uwchben Llangollen, ac mae’n debyg i Ruffudd ap Madog ailgodi’r castell hwnnw mewn carreg tua 1270.[[cite:g73-coflein-dinasbran]] O 1257 hyd ei farw safodd Gruffudd gyda’r Cymry, ac yn 1270 rhoddodd ei bedwar mab setliad eu mam gerbron Llywelyn ap Gruffudd, ‘tywysog Cymru bryd hynny’, iddo’i gymeradwyo.[[cite:cb01-mahler-mortimers,cb01-lloyd-dragon]]",
        "-> place-dinasbran.html | Dinas Brân, castell tywysogion Powys Fadog",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, tywysog Powys Fadog",
        "-> person-mared-ferch-gruffudd.html | Mared, arglwyddes Maelor Gymraeg, a ymladdodd dros dir ei meibion",
        "Daeth rhyfeloedd 1277 a 1282 â’u rheolaeth ym Mrwmffild i ben. Yn 1277 cliriwyd Brwmffild a chanol Dyfrdwy gan luoedd y brenin, ac aeth gofal Dinas Brân i ddwylo Seisnig.[[cite:db2-morris]] Yn ddiweddarach adroddodd Pennant chwedl dywyll: i ddau etifedd ifanc o’r teulu gael eu rhoi yng ngofal John de Warenne a Roger Mortimer, a’u boddi dan bont Holt. Aeth Margaret Mahler yn ôl at y cofnodion a dangos bod pedwar mab Gruffudd ap Madog i gyd wedi tyfu i fyny ac etifeddu eu tiroedd, ac ni chodwyd pont Holt tan 1345.[[cite:cb01-pennant-holt,cb01-mahler-mortimers,cb01-lewis-holt]] Cadwodd un o’r meibion hynny, Gruffudd, Lyndyfrdwy, ac ohono ef y daeth Owain Glyndŵr.[[cite:cb01-mahler-mortimers]]",
        "## Castell newydd wrth y rhyd",
        "Ar 7 Hydref 1282, tua diwedd yr ail ryfel, rhoddodd Edward I arglwyddiaeth newydd y Mers, Brwmffild ac Iâl, i’w gyfaill agos John de Warenne, chweched Iarll Surrey. Roedd yn un o bum arglwyddiaeth newydd a grëwyd yng ngogledd-ddwyrain Cymru bryd hynny. Daeth Dinas Brân gyda’r arglwyddiaeth, ond nid oedd ei gopa’n lle i ganolfan arglwyddiaeth newydd, felly dewisodd Warenne safle newydd, yn ymyl fferi bwysig dros Ddyfrdwy i Swydd Gaer.[[cite:cb01-tj-holt]] Wedi codi Holt, gadawyd Dinas Brân i ddadfeilio.[[cite:g19-coflein-dinasbran]]",
        "Enwyd y castell gyntaf mewn cofnod o 1311, sy’n edrych yn ôl at rodd o 1308 a fynnai fod gŵr arfog ar farch yn gwasanaethu am ddeugain niwrnod yng nghastell Chastellion. Felly fe’i codwyd rhwng 1282 a 1308. Bu farw Warenne yn 1304, ac roedd ei fab William eisoes wedi’i ladd mewn twrnamaint, felly mae’n fwyaf tebyg mai gwaith yr hen iarll ei hun oedd y castell.[[cite:cb01-tj-holt]] Rhoddodd Pennant yr un stori: dechreuodd Warenne y castell a’i adael i’w deulu ei orffen.[[cite:cb01-pennant-holt]]",
        "Gwnaeth yr adeiladwyr rywbeth rhyfeddol. Torasant gynllun y castell i lawr i’r graig fyw, fel bod y llawr isaf a gwaelodion y pum tŵr wedi’u naddu o’r tywodfaen ei hun, a defnyddiwyd y garreg a godwyd i adeiladu’r muriau uwchben. Yr hyn a adawyd oedd ffos ddofn, lydan ar dair ochr, a Dyfrdwy ar y bedwaredd.[[cite:cb01-tj-holt,cb01-pennant-holt,cb01-lewis-holt]] Wrth ymyl y castell tyfodd tref newydd o ymsefydlwyr. Rhoddwyd ei siarter gyntaf yn 1285, ac erbyn 1315 roedd gan Holt 152 o fwrdeisiaid, a gorweddai parc o tua chan erw i’r de o’r castell.[[cite:g24-cpat-holt,cb01-tj-holt]]",
        "## Pum tŵr o amgylch cwrt pumochrog",
        "Codwyd Holt yn bentagon rheolaidd: un cwrt gyda rhesi o adeiladau yn erbyn pob un o’i bum mur a thŵr ar bob cornel. Roedd tyrau’r corneli’n grwn, gyda gwaelodion ar ledu a thyredau gwylio main.[[cite:cb01-cadw-holt,cb01-lewis-holt]] Yn y ffos o flaen y porth safai tŵr sgwâr, a elwid yn 1495 yn Dŵr y Siecr, gyda phont bren yn arwain ato; y tu hwnt iddo croesai pont godi ffos wedi’i naddu yn y graig, ddeg troedfedd ar hugain neu fwy o ddyfnder, at ail borth a gaeid gan borthcwlis haearn.[[cite:cb01-tj-holt]] Ar ochr yr afon ymwthiai cei mawr i Ddyfrdwy.[[cite:cb01-pennant-holt]]",
        "Erbyn 1495 roedd gan y pum tŵr crwn enwau: Tŵr y Gwydrwr, Tŵr y Gof Aur, tŵr arall, Tŵr y Capel a Thŵr y Gegin. Yn ddwfn dan Dŵr y Capel roedd daeargell o’r enw Pottrell’s Pit, ac arweiniai sianel a dorrwyd o’r afon at borth dŵr wrth ei droed.[[cite:cb01-tj-holt]] Ychydig o gestyll ym Mhrydain a godwyd ar geometreg mor gaeth. Holodd Rick Turner a Chris Jones-Jenkins, a wnaeth fodel digidol o Holt, a oedd ystyr i’r rhif pump, fel sydd iddo ar darian bentagl Syr Gawain, a safai dros bum clwyf Crist a phum llawenydd y Forwyn Fair.[[cite:cb01-tj-holt]]",
        "## Cell drysor yr ieirll",
        "Pan fu farw iarll olaf teulu Warenne yn 1347, daeth y Tywysog Du ac aros yn y castell o fis Gorffennaf i fis Awst, a dywedodd ei gyngor wrtho fod yr arglwyddiaeth yn werth dwy fil o farciau’r flwyddyn. Ond i deulu Fitzalan, ieirll Arundel, yr aeth.[[cite:cb01-tj-holt]] Roedd teulu Fitzalan yn gyfoethog iawn. Ysgrifennodd yr hanesydd Rees Davies mai Holt oedd ‘prif drysorfa gastell’ Richard Fitzalan, y pedwerydd iarll, yng Nghymru, a’i fod yn sefyll ‘yn arwydd herfeiddiol o’i rym yn yr ardal’.[[cite:cb01-tj-holt]] Bob tair wythnos cynhelid llysoedd yr arglwyddiaeth o flaen y porth allanol, gyda llys mawr bob chwe mis.[[cite:cb01-tj-holt]]",
        "## Trysor y brenin",
        "Yn 1397 parodd Rhisiart II roi Iarll Arundel ar brawf a’i ddienyddio, a chymerodd ei diroedd. Arhosodd y brenin yn Holt yn Ionawr 1398 a daeth yn ôl eto’r haf hwnnw. Ym mis Gorffennaf ac ym mis Tachwedd gorchmynnodd i Robert Kyng, ei brif saer maen yng Nghaer, ac i saer coed y brenin gymryd ugain saer maen medrus ac ugain saer coed i weithio ar y castell.[[cite:cb01-tj-holt]] Dros y gaeaf wedyn anfonwyd llwythi wagen o arian i Holt o Lundain. Mae Pennant a Lewis ill dau’n cofnodi i’r brenin gadw yno blât a gemau gwerth 200,000 o farciau, a 100,000 o farciau mewn arian.[[cite:cb01-tj-holt,cb01-pennant-holt,cb01-lewis-holt]]",
        "Ysgrifennodd y Ffrancwr Jean Creton, a farchogai gyda’r brenin, fod Holt yn sefyll yn uchel ar graig a’i fod ‘mor gryf a chadarn fel na ellid, yn fy marn i, o ystyried yr uchder y saif arno, ei gipio trwy rym mewn deng mlynedd’. Ond pan ddaeth Harri Bolingbroke yn Awst 1399, ildiodd y garsiwn o gant o wŷr arfog y castell a’i holl drysor heb frwydr.[[cite:cb01-tj-holt]]",
        "## Glyndŵr a’r siarter",
        "Aeth yr arglwyddiaeth yn ôl i deulu Fitzalan dan Harri IV. Yna, ym Medi 1400, cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru yng Nglyndyfrdwy, ac o fewn dyddiau trawodd ei wŷr Ruthun, Dinbych, Rhuddlan, y Fflint, Penarlâg, Holt, Croesoswallt a’r Trallwng.[[cite:b3h-ogs-1400]] Ymosodasant ar fwrdeistref Holt, er na osodwyd gwarchae ar y castell ei hun.[[cite:cb01-tj-holt]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "Gadawodd y gwrthryfel ei ôl ar siarter y dref. Pan roddodd Thomas, Iarll Arundel, siarter newydd i Holt yn 1410 o’i ‘gastell Lyons’, rhoddodd ei rhyddid i’r bwrdeisiaid a oedd yn Saeson yn unig. Ysgrifennodd Lewis fod yr iarll yn wyliadwrus o’r Cymry, ‘a oedd bob amser ar eu gwyliadwriaeth i daflu iau’r Saeson’.[[cite:cb01-pennant-holt,cb01-lewis-holt]] Yn yr un flwyddyn caniataodd yr iarll i bobl Holt gloddio glo a thyweirch ym Mrymbo.[[cite:t3a-lewis-brymbo]]",
        "## Tŷ Syr William Stanley",
        "Wedi 1415 rhannwyd yr arglwyddiaeth rhwng etifeddion, ac yn 1484 aeth i Syr William Stanley, yn rhannol trwy bryniant. Gwnaeth Holt yn brif gartref iddo, ac mewn diolch rhoddodd y bedyddfaen yn eglwys Holt, wedi’i gerfio ag arfau arglwyddi’r lle.[[cite:cb01-tj-holt,cb01-pennant-holt]] Pan orymdeithiodd Harri Tudur ar draws Cymru yn 1485, cychwynnodd Stanley gyda’i fyddin o Holt, a’i wŷr a drodd y fantol ym Mosworth.[[cite:cb01-tj-holt]]",
        "-> event-victory-at-bosworth.html | Buddugoliaeth Bosworth",
        "Ddeng mlynedd wedyn dienyddiwyd Stanley am deyrnfradwriaeth, a rhestrodd gwŷr y brenin bopeth yn y castell ar 28 Ionawr 1495. Cerddasant o ystafell i ystafell: y neuadd, tair siambr fawr, siambr i ddieithriaid, siambr i foneddigesau, siambr y cwnstabl, y capel, tŷ cyfrif a’r Trysordy.[[cite:cb01-tj-holt]] Ysgrifennodd Lewis fod Stanley wedi atgyweirio a newid y castell ar gost fawr, a chafodd y brenin yno fwy na deugain mil o farciau mewn arian a phlât.[[cite:cb01-lewis-holt,cb01-pennant-holt]]",
        "O drefn yr ystafelloedd yn y rhestr, gellir ailgodi’r castell ar bapur. Roedd ystafelloedd yr Arglwyddes Elizabeth Stanley ar y llawr isaf. Trigai Syr William ar y llawr cyntaf, o amgylch y neuadd, a orweddai rhwng Tŵr y Capel a Thŵr y Gegin; cludid bwyd ar draws y cwrt o’r gegin ac i fyny’r grisiau i ben isaf y neuadd. O’r pen uchaf arweiniai drws i’r siambr fawr, ac oddi yno i’r capel, y tŷ cyfrif a’r Trysordy. At ei gilydd dim ond chwe gwely ar hugain oedd yn y castell.[[cite:cb01-tj-holt]]",
        "## Blynyddoedd y Tuduriaid",
        "Arhosodd Holt gyda’r Goron. Yn 1534 cafodd Harri Fitzroy, mab Harri VIII, feddiant o’r arglwyddiaeth yn ei phrifddinas, Holt, ac yn ddiweddarach cadwodd Thomas Seymour, y Llyngesydd, stôr mawr o arfau yno cyn ei gwymp yn 1549.[[cite:cb01-pennant-holt,cb01-lewis-holt]] Pan gaewyd Abaty Dinas Basing, defnyddiwyd plwm to ei eglwys i drwsio Castell Holt.[[cite:g78-britexp-basingwerk]] Yn 1587 canmolodd y bardd Thomas Churchyard ef: ‘The seate is fine, and trimly buylt about, With lodgings fayre, and goodly roums throughout’.[[cite:cb01-tj-holt]]",
        "-> place-basingwerk.html | Abaty Dinas Basing",
        "## Y Rhyfel Cartref",
        "Yn y Rhyfel Cartref roedd y bont yn Holt yn fwlch o bwys mawr dros Ddyfrdwy. Ar 7 Tachwedd 1643 daeth Syr William Brereton a Syr Thomas Myddelton o Nantwich ac ennill y bont a rhan o’r dref, ond ‘amddiffynnodd a chadwodd’ y Brenhinwyr dan y Cyrnol John Robinson o Wersyllt y castell ‘yn gadarn’.[[cite:cb01-phil-holt]] Ddwy flynedd yn ddiweddarach gorymdeithiodd gwŷr Syr Marmaduke Langdale drwy’r nos i Holt, lle roedd Syr Richard Lloyd o Esclusham, Twrnai Cyffredinol y Brenin dros Ogledd Cymru, bellach yn ben.[[cite:cb01-phil-holt]]",
        "Yn 1646, wedi cwymp Caer, gosodwyd gwarchae ar Holt. Ysgrifennodd swyddog y Senedd: ‘Bu Holt dan warchae byth er cipio Caer. Mae’n lle cryf iawn. Newynu yw’r unig ffordd y gallwn ei defnyddio yn erbyn y lle hwnnw.’ Gwnaeth Syr Richard Lloyd lawer o ruthrau ac ennill cymorth, a daliodd allan am fisoedd eto.[[cite:cb01-phil-holt,ha-phil-brothers]] Nid yw’r awduron yn cytuno ar ddydd yr ildio. Credai Phillips iddo ddod tua diwedd Hydref 1646, tra bod Lewis yn rhoi Ionawr 1647, a Turner a Jones-Jenkins yn rhoi 13 Ionawr 1647, ar delerau.[[cite:cb01-phil-holt,cb01-lewis-holt,cb01-tj-holt]] Cafodd Syr Richard fynd dros y môr gyda thri chan punt, a gorchmynnodd y Senedd dynnu’r castell i lawr.[[cite:cb01-pennant-holt]]",
        "## Cerrig i Eaton Hall",
        "Yn araf y daeth y diwedd. Rhwng 1675 a 1683 tynnwyd llawer o’r castell i lawr a chludwyd ei gerrig mewn badau i lawr Dyfrdwy i godi Eaton Hall newydd Syr Thomas Grosvenor ger Caer.[[cite:cb01-tj-holt,cb01-cadw-holt]] Pan dynnodd John Norden lun o’r castell yn 1620 roedd eisoes wedi’i gael ‘nowe in great decay’, ond mae ei gynllun, gyda lluniau diweddarach, yn dal i ddangos sut yr edrychai.[[cite:cb01-cadw-holt]]",
        "## Castell Holt heddiw",
        "Am amser hir roedd yr adfail wedi tyfu’n wyllt. Yna, dros bedair blynedd, cliriodd Cyngor Bwrdeistref Sirol Wrecsam a Chymdeithas Hanes Lleol Holt ef, cloddio ffosydd ar draws y cwrt a’r tyrau, ac agor y cwrt i ymwelwyr eto yng Ngorffennaf 2015.[[cite:cb01-tj-holt,g24-wrexhamcom-holtcastle]] Profodd y cloddio fod gwaelodion tyrau’r corneli wedi’u torri o’r graig a’u hwynebu â cherrig nadd. Heddiw gall ymwelydd sefyll yn y cwrt pumochrog ac edrych dros Ddyfrdwy i Loegr, wrth yr hen bont gerrig o wyth bwa, lle disodlodd pont gyntaf y fferi yn y 1300au.[[cite:cb01-tj-holt,cb01-lewis-holt,g24-cpat-holt]]",
        "-> town-holt.html | Pentref Holt",
        "-> place-chirk.html | Castell y Waun, a godwyd yn yr un blynyddoedd",
        "-> town-wrexham.html | Wrecsam",
    ])
