"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b10:
Newcastle Emlyn Castle (new place "newcastle-emlyn-castle"), Newport Castle in Pembrokeshire, Castell Trefdraeth (new place
"newport-castle-pembrokeshire"), Penrhyn Castle (place id "penrhyn", place-penrhyn.html) and Penrice Castle in Gower (new
place "penrice-castle"). Same format as src/place_long.py. The old LONG/GROW/ADD text for Penrhyn was rewritten whole here
and taken out of place_long_industrial.py, place_grow_industrial_b.py, five_tenb.py and five_b1c.py (their CITES stay).

New sources, prefix cb10-, each opened and read on 2 December 2026: Samuel Lewis, A Topographical Dictionary of Wales (1849,
British History Online: Newcastle-Emlyn, Newport, Penrice); J. E. Lloyd, A History of Wales (1911), vol. II; J. R. Phillips,
Memoirs of the Civil War in Wales and the Marches (1874), vol. I; Richard Fenton, A Historical Tour through Pembrokeshire
(1811); Thomas Pennant, Tours in Wales, vol. III (1883 edition); G. T. Clark, Mediaeval Military Architecture in England
(1884), vol. II; Cadw's full listed-building reports 3659 (Penrhyn Castle), 13083 (Newport Castle), 11543 (Penrice Castle
ruins) and 11531 (Penrice Castle mansion); Glamorgan-Gwent Archaeological Trust, Gower historic landscape areas 046
(Penrice) and 047 (Penrice Park). Older keys (f21a-, f15a-, g03-, ch3-, g76-, tb10-, cb07- ...) are reused for what their
notes say. Penrice and Newport have fewer sources than the other two; both pages keep to what the sources hold.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="
_GG = "https://heneb.org.uk/archive/ggat/cadw/historic_landscape/gower/english/Gower_"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")
_FEN = ("Richard Fenton (London: Longman, Hurst, Rees, Orme, 1811); Internet Archive", "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme, 1811); Internet Archive")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_GGAT = ("Glamorgan-Gwent Archaeological Trust for Cadw (now Heneb)", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent i Cadw (Heneb erbyn hyn)")

# ---------- Newcastle Emlyn ----------
_s("cb10-lewis-emlyn", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Newcastle-Emlyn", *_LEWIS,
   "Newcastle Emlyn, a market town in the parish of Cenarth, on the south bank of the Teifi; its modern name is thought to come "
   "from a new castle built in the reign of Henry VII by Sir Rhys ap Thomas on the site of an older fortress; in the reign of "
   "Edward I the castle was besieged by Rhys ap Maredudd; the castle passed to Sir Rhys’s grandson Rhys ap Gruffudd, was "
   "forfeited to the Crown on his attainder under Henry VIII, and was granted to the Vaughans of Golden Grove, of whom Richard "
   "Vaughan was made Earl of Carbery and Baron Emlyn; in the Civil War it was garrisoned for the king; it later passed to Lord "
   "Cawdor; the ruins stand on a ridge east of the town in a loop of the Teifi, which flows almost to the walls, turns back, and "
   "so gives the castle ‘a magnificent natural moat’, double on one side; they consist chiefly of the gateway, about fourteen feet "
   "high, between two octagonal towers; the Teifi was famous for salmon and sewin, fished from coracles; a three-arched stone "
   "bridge joins the town to Atpar.",
   "Tref farchnad ym mhlwyf Cenarth ar lan ddeheuol Teifi; credir bod yr enw’n dod o gastell newydd a godwyd yn nheyrnasiad "
   "Harri VII gan Syr Rhys ap Thomas ar safle hen gaer; yn nheyrnasiad Edward I bu Rhys ap Maredudd yn gwarchae arno; aeth i ŵyr "
   "Syr Rhys, Rhys ap Gruffudd, fe’i fforffedwyd i’r Goron dan Harri VIII, a’i roi i Fychaniaid y Gelli Aur, ac Iarll Carbery a "
   "Barwn Emlyn oedd Richard Vaughan; yn y Rhyfel Cartref roedd garsiwn dros y brenin ynddo; mae’r adfeilion ar grib i’r dwyrain "
   "o’r dref mewn dolen o Deifi, sy’n rhoi iddo ‘ffos naturiol wych’; porth tua phedair troedfedd ar ddeg o uchder rhwng dau dŵr "
   "wythochrog yw’r prif weddillion; roedd Teifi’n enwog am eog a sewin a bysgotid o gyryglau.",
   _BHO + "pp255-271")
_s("cb10-lloyd-1258", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 724–726", *_LLOYD,
   "Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were together in Emlyn, where a conference "
   "was proposed with Maredudd ap Rhys, who was at Cardigan with Patrick of Chaworth and a large force from the marcher lordships "
   "of west Wales; the meeting was to be at Cilgerran, but Patrick dealt treacherously and on the evening of 4 September attacked "
   "them; the Welsh met the onslaught, and in the rout the lord of Kidwelly was slain; Lloyd notes that Brut y Tywysogion means "
   "the cantref of Emlyn, ‘and not (as implied in Lewis, Top. Dict.) the present Newcastle Emlyn’, and that ‘Castelh Nowid’ first "
   "appears in the Welsh annals in 1259, when Llywelyn released Maredudd ap Rhys on receiving his two castles of Dinefwr and "
   "Newcastle as pledges.",
   "Ddechrau Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan gyda’i gilydd yn Emlyn, lle cynigiwyd "
   "cynhadledd gyda Maredudd ap Rhys, a oedd yn Aberteifi gyda Patrick de Chaworth a llu mawr; roedd y cyfarfod i fod yng "
   "Nghilgerran, ond bradychodd Patrick hwy gan ymosod gyda’r nos ar 4 Medi; safodd y Cymry, ac yn y ffoi lladdwyd arglwydd "
   "Cydweli; dywed Lloyd mai cantref Emlyn a olygir gan Frut y Tywysogion, ‘ac nid (fel yr awgryma Lewis) Castellnewydd Emlyn "
   "heddiw’, ac mai yn 1259 y gwelir ‘Castelh Nowid’ gyntaf yn yr annalau, pan gafodd Llywelyn gestyll Dinefwr a’r Castell "
   "Newydd yn wystlon gan Faredudd ap Rhys.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb10-phil-1644", "Phillips, Civil War", "Phillips, Civil War",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 233–234 and 276–278", *_PHIL,
   "In the summer of 1644 Colonel Charles Gerard, after taking Cardigan, ‘falling next upon Newcastle-Emlyn, he took that place "
   "also’ and left garrisons at both before marching into Pembrokeshire; in December 1644 the castles of Aberystwyth, Cardigan "
   "and Newcastle Emlyn were all held by the Cavaliers; after taking Cardigan, Rowland Laugharne left a garrison there under "
   "Lieutenant-Colonel Powell, ‘intending next to proceed against Newcastle-Emlyn’.",
   "Yn haf 1644 cipiodd y Cyrnol Charles Gerard Aberteifi, ac yna ‘syrthio ar Gastellnewydd Emlyn’ a’i gipio hefyd, gan adael "
   "garsiynau yn y ddau le cyn mynd i Sir Benfro; ym mis Rhagfyr 1644 roedd cestyll Aberystwyth, Aberteifi a Chastellnewydd "
   "Emlyn yn nwylo’r Brenhinwyr; wedi cipio Aberteifi gadawodd Rowland Laugharne garsiwn yno gan fwriadu mynd nesaf yn erbyn "
   "Castellnewydd Emlyn.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb10-phil-1645", "Phillips, Civil War", "Phillips, Civil War",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 292–293 and 337–339", *_PHIL,
   "On 23 April 1645 Gerard, coming from Tregaron and Lampeter, ‘came quite suddenly upon Laugharne’s forces before "
   "Newcastle-Emlyn, and completely routed them’, killing 150 on the spot by the Royalist account; the beaten men fled through "
   "Clydau and Cilrhedyn towards Haverfordwest, and nearly 500 prisoners, over 100 horse and many arms were taken; the next "
   "morning Gerard marched on Haverfordwest; in November 1645 the horse under Lovelace and Stradling went to Newcastle Emlyn, "
   "which with Aberystwyth was one of the only garrisons left for the king in the south-west; the task of taking it fell to "
   "Colonel James Lewes of Coedmore, who won it about the middle of December 1645.",
   "Ar 23 Ebrill 1645 daeth Gerard, o Dregaron a Llanbedr, ‘yn gwbl ddisymwth ar luoedd Laugharne o flaen Castellnewydd "
   "Emlyn’ a’u chwalu, gan ladd 150 yn y fan yn ôl y Brenhinwyr; ffodd y gweddill drwy Glydau a Chilrhedyn tua Hwlffordd, a "
   "daliwyd bron 500 o garcharorion a dros 100 o geffylau; ym mis Tachwedd 1645 aeth gwŷr meirch Lovelace a Stradling i "
   "Gastellnewydd Emlyn, un o’r ychydig garsiynau a oedd ar ôl i’r brenin yn y de-orllewin; y Cyrnol James Lewes o Goedmor a’i "
   "henillodd tua chanol Rhagfyr 1645.",
   _AO + "memoirsofcivilwa01philiala")

# ---------- Newport (Trefdraeth) ----------
_s("cb10-cadw-lb-newport", "Cadw", "Cadw", "Listed Building 13083: Newport Castle (Grade I), full report", *_CADW,
   "A medieval castle, mostly of the late 13th century, standing prominently over the town; founded by William Fitz Martin, "
   "3rd lord of Cemais, in 1191 after the loss of Nevern Castle; most of the present remains probably date from the 6th lord, "
   "William Fitz Martin (1257–1324), who inherited in 1282, and from a rebuilding after damage in the rising of Owain Glyndŵr "
   "about 1405; from 1326 to 1543 the Lords Audley held the barony but rarely lived there, and by the 16th century, when it was "
   "sold to the Owens of Henllys, the castle had been ‘in utter ruin for a long time’; the plan has a north-east gatehouse with "
   "flanking towers, the north-west Hunters’ Tower still partly standing to full height, the south-west Kitchen Tower largely "
   "gone, and the Great Tower whose ground floor survives with a fine pointed entry; north of it is the basement of a large "
   "building, possibly a chapel, with a vaulted undercroft of four cells on a central eight-sided pier; in 1859 the gatehouse "
   "was made into a house for Sir Thomas Lloyd of Bronwydd, 25th lord of Cemais; the east gate tower collapsed in the early "
   "19th century and was rebuilt flat-fronted; the west tower keeps its round form on a battered base; vaults survive on both "
   "sides of the old gate passage; listed Grade I as an outstanding survival of Anglo-Norman castle building in west Wales, "
   "and the house within as an unusual example of 19th-century romanticism tied to Sir Thomas Lloyd’s revival of the customs "
   "of the barony; the unoccupied parts are a scheduled monument.",
   "Castell canoloesol, o ddiwedd y 13eg ganrif yn bennaf, uwchben y dref; fe’i sefydlwyd gan William Fitz Martin, trydydd "
   "arglwydd Cemais, yn 1191 wedi colli castell Nanhyfer; daw’r rhan fwyaf o’r gweddillion o amser y chweched arglwydd, William "
   "Fitz Martin (1257–1324), ac o ailadeiladu wedi difrod yng ngwrthryfel Owain Glyndŵr tua 1405; o 1326 i 1543 daliwyd y "
   "farwniaeth gan yr Arglwyddi Audley, ac erbyn yr 16eg ganrif, pan werthwyd hi i Oweniaid Henllys, roedd y castell ‘yn adfail "
   "llwyr ers amser maith’; porthdy gyda thyrau ar bob ochr yn y gogledd-ddwyrain, Tŵr yr Helwyr yn y gogledd-orllewin, Tŵr y "
   "Gegin yn y de-orllewin a’r Tŵr Mawr; seler gladdgellog o bedair cell ar biler wythochrog, capel efallai; yn 1859 gwnaed y "
   "porthdy’n dŷ i Syr Thomas Lloyd o Fronwydd, pumed arglwydd ar hugain Cemais; rhestredig Gradd I.",
   _LB + "13083")
_s("cb10-fenton-newport", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 540–553 and 561–562", *_FEN,
   "Fenton held that Nevern had been the temporary home of the Norman lords of Cemais, often disturbed by the Welsh princes, "
   "and that it was only after Sir William Martin married a daughter of the Lord Rhys, and ‘in compliment to the dignity of such "
   "alliance’, that the castle of Newport was built and the new borough created; he judged that the Lord Rhys’s taking of "
   "Nevern might be seen ‘in a new and more favourable light’, since the castle was an heirloom of the princes of Dyfed; "
   "Cemais was a true lordship marcher: its lords were summoned to parliament, the castle of Newport was the ‘caput "
   "baroniae’, and they had a jail within the castle precinct and a gallows between the town’s end and Capel Dewi; "
   "William Martin gave the lands round the town to his 280 burgesses, four and a half acres to each burgage, with pasture "
   "for 4,000 sheep, fuel, a fishery from the Clydach to the sea and rights in his woods; the town once had streets crossing at "
   "right angles; about the beginning of the sixteenth century it was very populous with a large woollen trade, but a great "
   "mortality, probably the sweating sickness, emptied it, and its market went to Fishguard; after Owain Glyndŵr’s rising the "
   "castle was no longer needed, and the lords lived at Henllys instead.",
   "Daliai Fenton mai cartref dros dro arglwyddi Normanaidd Cemais oedd Nanhyfer, a mai wedi i Syr William Martin briodi merch "
   "yr Arglwydd Rhys, ac i anrhydeddu’r briodas honno, y codwyd castell Trefdraeth a’r fwrdeistref newydd; barnai y gellid "
   "gweld cipio Nanhyfer gan yr Arglwydd Rhys ‘mewn goleuni newydd a mwy ffafriol’; roedd Cemais yn arglwyddiaeth y Mers go "
   "iawn, gyda’r castell yn ‘caput baroniae’, carchar o fewn ei ffiniau a chrocbren rhwng pen y dref a Chapel Dewi; rhoddodd "
   "William Martin y tir o gwmpas y dref i’w 280 bwrdais, pedair erw a hanner i bob bwrdais, gyda phorfa i 4,000 o ddefaid; "
   "tua dechrau’r 16eg ganrif roedd masnach wlân fawr yno, ond gwagiwyd y dref gan haint, y chwysglwyf efallai, ac aeth y "
   "farchnad i Abergwaun; wedi gwrthryfel Glyndŵr nid oedd angen y castell, a byw yn Henllys a wnâi’r arglwyddi.",
   _AO + "b22013179")
_s("cb10-lloyd-cemais", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 425–426, 576, 648–649 and 711", *_LLOYD,
   "By tradition the first Norman lord of Cemais was Martin of Tours, but Robert fitz Martin is the first found in possession, "
   "about 1115; the central stronghold was at Nanhyfer (Nevern), with great earthworks on the hill above St Brynach’s church; "
   "William fitz Martin, lord of Cemais, had married a daughter of the Lord Rhys; in 1191 Rhys attacked Nanhyfer, ‘the principal "
   "castle of Cemais’, held by his son-in-law, captured it and gave it to his son Gruffudd; in December 1215, after Carmarthen, "
   "Llywelyn ab Iorwerth made himself master of the castles of Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and "
   "Newport, and ‘the Welsh returned joyfully to their homes, but the French, driven out of all their holds, wandered hither "
   "and thither like birds in melancholy wise’; in the mid-1240s ‘Cemais itself had been recovered for English rule by Nicholas "
   "fitz Martin’; Lloyd notes that Trefdraeth (‘Strand Hamlet’) had since 1195 taken the "
   "place of Nevern as the seat of the lords of Cemais, and that ‘the new port, or borough, was founded by William fitz Martin’.",
   "Yn ôl traddodiad Martin o Tours oedd arglwydd Normanaidd cyntaf Cemais, ond Robert fitz Martin yw’r cyntaf a welir yno, tua "
   "1115; ym Nanhyfer roedd y prif gadarnle; roedd William fitz Martin wedi priodi merch yr Arglwydd Rhys; yn 1191 ymosododd Rhys "
   "ar Nanhyfer, ‘prif gastell Cemais’, a’i gipio a’i roi i’w fab Gruffudd; ym mis Rhagfyr 1215 enillodd Llywelyn ab Iorwerth "
   "gestyll Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth a Threfdraeth; dywed Lloyd fod Trefdraeth wedi cymryd lle Nanhyfer "
   "yn sedd arglwyddi Cemais er 1195, ac mai William fitz Martin a sefydlodd y fwrdeistref newydd.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb10-lewis-newport-castle", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Newport (the castle)", *_LEWIS,
   "On a knoll rising sharply at the end of the main street stood the remains of the castle: chiefly one of the round "
   "bastions that guarded the great gateway, the other having fallen in recent years, and parts of the dungeons, from which a "
   "secret passage to the town, flagged at the bottom and lined and roofed with smooth stones, had been found not many years "
   "before; the castle had a moat, and the ruins suggested ‘a seat of baronial magnificence rather than ... a fortress’, "
   "combining strength with elegance; in 1215 the castle was taken by Llywelyn ab Iorwerth; the lordship was independent of "
   "Pembroke; Newport bay, between the headlands of Dinas and Ceibwr, opens in front, and Carn Ingli rises behind.",
   "Ar fryncyn ym mhen draw’r brif stryd safai gweddillion y castell: un o’r bastiynau crwn a warchodai’r porth mawr yn bennaf, "
   "wedi i’r llall gwympo, a rhannau o’r dwnsiynau, ac o’r rheini cafwyd twnnel cudd i’r dref, â llawr o lechi a muriau a tho o "
   "gerrig llyfn; roedd ffos o’i gwmpas, ac roedd yr adfeilion yn awgrymu ‘plas barwn mawreddog yn hytrach na chaer’; yn 1215 "
   "cipiwyd y castell gan Lywelyn ab Iorwerth; o’i flaen mae bae Trefdraeth rhwng Dinas a Cheibwr, a thu ôl iddo Garn Ingli.",
   _BHO + "pp255-271")

# ---------- Penrhyn ----------
_s("cb10-cadw-penrhyn", "Cadw", "Cadw", "Listed Building 3659: Penrhyn Castle (Grade I), full report", *_CADW,
   "The old house was a medieval manor house of 14th-century origin, given a licence to crenellate at a date between 1410 and "
   "1431; about 1782 Samuel Wyatt remodelled it for Richard Pennant in castellated Gothick style, with yellow mathematical tiles, "
   "and its great hall is now the drawing room; Hopper’s castle (1820–37) was sited and built so that it could be seen from the "
   "quarries and most of the estate; it is of local rubble lined with brick and faced in tooled Anglesey limestone; Cadw notes "
   "that it ‘actually looks defensible’, safe from Pugin’s jibe of 1841 at sham castles; the Grand Hall is entered by a narrow "
   "cloister-like gallery; the library has bosses and glass on the ancestry of the Dawkins and Pennant families and four "
   "chimneypieces of polished Anglesey ‘marble’; the drawing room ceiling has 2,000 gilt Maltese crosses; the ebony room has a "
   "spiral stair from the medieval house; the Grand Staircase, carved in two stones, took ten years; a secondary stair was built "
   "beside it so that family or guests should not meet staff on the same stair; the dining-room ceiling borrows from the "
   "Romanesque church of Kilpeck; the room with the famous slate bed has a red Mona marble chimneypiece; the chapel has tiles "
   "probably reused from the old medieval chapel and glass by David Evans (about 1833); the kitchen range is flanked by slabs of "
   "Penrhyn slate and the stables have slate-partitioned stalls; listed Grade I as one of the most important large country "
   "houses in Wales and generally regarded as Hopper’s masterpiece.",
   "Plasty canoloesol o’r 14eg ganrif oedd yr hen dŷ, a gafodd drwydded i godi bylchfuriau rywbryd rhwng 1410 ac 1431; tua 1782 "
   "ail-luniodd Samuel Wyatt ef i Richard Pennant, a’i neuadd fawr yw’r ystafell groeso heddiw; codwyd castell Hopper fel y "
   "gellid ei weld o’r chwareli a’r rhan fwyaf o’r ystad; mae wedi’i wynebu â chalchfaen Môn; mae 2,000 o groesau Malta goreurog "
   "ar nenfwd yr ystafell groeso; cymerodd y Grisiau Mawr ddeng mlynedd; codwyd grisiau eraill wrth eu hochr fel na fyddai’r "
   "teulu na’r gweision yn cwrdd; mae lle tân o farmor coch Môn yn ystafell y gwely llechi; teils o’r hen gapel canoloesol, "
   "mae’n debyg, sydd yn y capel; mae llechi’r Penrhyn yn y gegin a’r stablau; Gradd I fel campwaith Hopper.",
   _LB + "3659")
_s("cb10-pennant-penrhyn", "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. III, pp. 82–87: Port Penrhyn and Penrhyn", *_PEN,
   "From Aber Cegid many millions of slates were exported each year from the quarries near Nant Ffrancon; when Lord Penrhyn "
   "first came to the estate not a thousand tons were exported, but in 1792 over twelve thousand tons went out, to Liverpool, "
   "Hull, Ireland, Flanders and the West Indies; at Port Penrhyn 130,000 writing slates were made in a year; Penrhyn, ‘an "
   "antient house, once beautifully embosomed with venerable oaks’, was said to stand on the site of a palace of Rhodri "
   "Molwynog (who began his reign in 720), levelled in 987 by Maredudd ab Owain; Llywelyn the Great gave it with the hundred "
   "of Llechwedd Uchaf to Iarddur ap Trahaearn; an heiress of his line brought it to Gruffudd ap Heilyn, of the line of Ednyfed "
   "Fychan; Wiliam Fychan, son of Gwilym ap Gruffudd, became chamberlain of North Wales, and was made a denizen of England on "
   "condition that he should not marry a Welshwoman; Piers Gruffydd sailed from Beaumaris on 20 April 1588 to join Drake "
   "against the Armada, later sailed with Drake and Raleigh, and was forced to mortgage the estate; it was bought in 1616 and "
   "sold in 1622 to Lord Keeper Williams, who left it to his nephew Griffith Williams; it came to Richard Pennant through his "
   "marriage with the heiress of General Warburton; the house stood round a court with gateway, chapel, tower and vast hall; it "
   "was rebuilt under Henry VI by Gwilym ap Gruffudd, whose Stanley arms were in the hall windows till 1764, and repaired by Sir "
   "Rhys Gruffydd in 1575; Pennant drank from Piers Gruffydd’s silver-mounted drinking horn.",
   "O Aber Cegid allforid miliynau o lechi bob blwyddyn; pan ddaeth Arglwydd Penrhyn i’r ystad nid oedd mil o dunelli’n mynd "
   "allan, ond yn 1792 aeth dros ddeuddeng mil; gwnaed 130,000 o lechi ysgrifennu ym Mhorth Penrhyn mewn blwyddyn; dywedid bod "
   "y Penrhyn ar safle llys Rhodri Molwynog, a chwalwyd yn 987 gan Faredudd ab Owain; rhoddodd Llywelyn Fawr ef i Iarddur ap "
   "Trahaearn; daeth i Ruffudd ap Heilyn o linach Ednyfed Fychan; gwnaed Wiliam Fychan yn ddinesydd Lloegr ar yr amod na "
   "phriodai Gymraes; hwyliodd Piers Gruffydd o Fiwmares ar 20 Ebrill 1588 i ymuno â Drake yn erbyn yr Armada; prynwyd yr ystad "
   "yn 1622 gan yr Arglwydd Geidwad Williams; ailgododd Gwilym ap Gruffudd y tŷ dan Harri VI, ac atgyweiriodd Syr Rhys Gruffydd "
   "ef yn 1575; yfodd Pennant o gorn yfed Piers Gruffydd.",
   _AO + "toursinwales03penn")
_s("cb10-pennant-williams", "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. III, pp. 125–126: the measures of Archbishop Williams", *_PEN,
   "When Archbishop Williams went home to Wales in 1642 the loyalists came to him; he had the king’s charge of North Wales and of "
   "Conwy castle; ‘He began with fortifying his house at Penrhyn’, and at great cost strengthened Conwy, where the gentry of the "
   "country left their deeds, plate and valuables in his keeping, each with a receipt.",
   "Pan aeth yr Archesgob Williams adref i Gymru yn 1642 daeth y Brenhinwyr ato; roedd ganddo ofal Gogledd Cymru a chastell Conwy "
   "dros y brenin; ‘dechreuodd drwy gadarnhau ei dŷ ym Mhenrhyn’, a chryfhau Conwy, lle gadawodd y bonedd eu gweithredoedd a’u "
   "llestri arian dan ei ofal.",
   _AO + "toursinwales03penn")

# ---------- Penrice ----------
_s("cb10-clark-penrice", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 353–357: The Castle of Penrice, in Gower", *_CLARK,
   "Penrice, anciently Penrees, is inferior only to Caerphilly, Cardiff and Coity in its area and ‘second to none in its strong, "
   "commanding, and picturesque position’, a mile within the shore of Oxwich Bay and about 150 feet above the sea, with a small "
   "lake below and Cefn Bryn behind; cliffs of 10 to 40 feet guard the south and east, and the level north side was made the "
   "strongest front; the court is about 60 by 80 yards; the curtain is 30 to 40 feet high outside and 8 to 9 feet thick, with "
   "solid half-round buttresses forming little places of arms on the rampart; a hollow buttress tower near the south-east angle "
   "was later fitted up as a dovecote; the north front of about 70 yards held the gatehouse, a square mural tower, the hall and "
   "the drum-tower; the drum-tower at the north-west angle is about 36 feet across with walls 8 feet thick, of three floors, the "
   "top floor with no door or opening at all, reached by a trap-door; against it is a ‘chemisette’, a part-ring of wall, with a "
   "squint in the jamb of its door; a three-storey block with fireplaces and garderobes was added outside; a small building "
   "running nearly north and south may have been a chapel; the round tower and the east curtain are the oldest parts, the tower "
   "‘probably of very late Norman date’ and a very rare early round tower; Norman moulded stones had lately been dug up near it; "
   "the north front was ‘certainly ... blown down by gunpowder, probably during the occupation of Gower by Cromwell’; half a mile "
   "south-west, near the church, is a ring earthwork, ‘a very perfect, and evidently a very early work’; the church has a Norman "
   "chancel arch and an early Decorated porch; the lords of Penrice took their name from the estate, were probably followers of "
   "the Beaumonts, and built the earliest part before the end of the twelfth century; the castle passed by a Penrice heiress to "
   "the Mansels and so to Mr Talbot.",
   "Dim ond Caerffili, Caerdydd a Choety sy’n fwy na Phen-rhys, ac nid oes un mewn safle cryfach na harddach, filltir o lan bae "
   "Oxwich a tua 150 troedfedd uwchben y môr, gyda llyn bach odano a Chefn Bryn y tu ôl; mae’r llys tua 60 wrth 80 llath; mae’r "
   "llenfur 30 i 40 troedfedd o uchder ac 8 i 9 troedfedd o drwch, gyda bwtresi hanner crwn; trowyd tŵr gwag yn golomendy; mae’r "
   "tŵr crwn yn y gogledd-orllewin tua 36 troedfedd ar draws, o dri llawr, a’r llawr uchaf heb ddrws na ffenestr; y tŵr crwn a’r "
   "llenfur dwyreiniol yw’r rhannau hynaf, ‘o ddiwedd y cyfnod Normanaidd’; chwythwyd y ffrynt gogleddol i lawr â phowdr gwn, "
   "‘yn ystod meddiannu Gŵyr gan Cromwell, mae’n debyg’; hanner milltir i’r de-orllewin mae cylchwaith cynnar iawn ger yr eglwys; "
   "aeth y castell drwy aeres o deulu Penrice i’r Manseliaid ac felly i Mr Talbot.",
   _AO + "mediaevalmilitar02clar")
_s("cb10-lewis-penrice", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Penrice", *_LEWIS,
   "Penrice, or Pen-rhys, a parish on the western shore of Oxwich Bay, thirteen miles west-south-west of Swansea; the name, ‘the "
   "head of Rhys’, is thought to come from Rhys ap Caradog ab Iestyn being slain here defending his lands against Norman "
   "invaders, though others derive it from the Penrice family; the castle is supposed to have been one of the fortresses raised "
   "by the Earl of Warwick to hold Gower; it was conveyed with the lordship by the marriage of Isabel, daughter and heiress of "
   "Sir John Penrice, to Sir Hugh Mansel in the time of Henry V, and stayed with the Mansels till 1750, when it passed to the "
   "second son of Mary, youngest daughter of Sir Thomas (afterwards Lord) Mansel, and John Ivory Talbot of Lacock Abbey; near the old castle stands the modern villa called Penrice "
   "Castle, built by the late Mr Talbot with stone from the Margam quarries, in grounds laid out with great taste around a "
   "large lake well stocked with fish; Mr Talbot embanked and drained Oxwich marsh, over 200 acres; fairs were held on 17 May, "
   "20 June, 17 July and 17 September; the church of St Andrew is a Norman cross-shaped building with a lofty tower.",
   "Plwyf ar lan orllewinol bae Oxwich, tair milltir ar ddeg i’r gorllewin-dde-orllewin o Abertawe; tybir bod yr enw, ‘pen "
   "Rhys’, yn dod o ladd Rhys ap Caradog ab Iestyn yma yn amddiffyn ei diroedd rhag y Normaniaid, er bod eraill yn ei gael o "
   "enw teulu Penrice; tybid mai Iarll Warwick a gododd y castell; aeth gyda’r arglwyddiaeth drwy briodas Isabel, aeres Syr John "
   "Penrice, â Syr Hugh Mansel yn amser Harri V, ac arhosodd gyda’r Manseliaid tan 1750, pan aeth i fab Mary Mansel a John Ivory "
   "Talbot; ger yr hen gastell mae’r fila fodern o’r enw Castell Pen-rhys, a godwyd gan Mr Talbot â cherrig o chwareli Margam, "
   "mewn tiroedd hardd o gwmpas llyn mawr; sychodd Mr Talbot gors Oxwich, dros 200 erw; mae eglwys Sant Andreas yn Normanaidd.",
   _BHO + "pp308-318")
_s("cb10-ggat-penrice", "GGAT, Gower landscape", "YAMG, tirwedd Gŵyr", "Gower historic landscape characterisation: HLCA 046 Penrice", *_GGAT,
   "The fief of Mounty Brough, later Penrice and Horton, is thought to have been set up in 1099 by Henry de Beaumont, who is "
   "credited with the ringwork called Mounty Brough and the church of St Andrew, thought a twelfth-century foundation; the "
   "Penres family gave the church to the Knights Hospitaller of Slebech in the time of Bishop David of St Davids (1147–76), "
   "confirmed about 1180 by John de Penres and about 1200 by Robert de Penres; the ringwork is the third largest in Gower and "
   "the most massively built; Penrice is one of the twelve ‘ancient knights’ fees’ held before 1135 listed in a charter of "
   "1306; the ringwork was left during the twelfth century for the stone castle to the north-east; the de Penres family stayed "
   "until the early fifteenth century, when the lordship passed to the Mansels by marriage; the village of cottages and farms "
   "round the church is little changed since an estate plan of 1785.",
   "Credir mai Henry de Beaumont a sefydlodd ffi Mounty Brough yn 1099, gyda’r cylchwaith o’r un enw ac eglwys Sant Andreas; "
   "rhoddodd teulu Penres yr eglwys i Farchogion yr Ysbyty yn Slebets yn amser yr Esgob David (1147–76); y cylchwaith yw’r "
   "trydydd mwyaf yng Ngŵyr; mae Pen-rhys yn un o’r deuddeg ‘hen ffi marchog’ a enwir mewn siarter yn 1306; gadawyd y cylchwaith "
   "yn y 12fed ganrif am y castell carreg i’r gogledd-ddwyrain; arhosodd teulu Penres tan ddechrau’r 15fed ganrif, pan aeth yr "
   "arglwyddiaeth i’r Manseliaid drwy briodas.",
   _GG + "046.htm")
_s("cb10-ggat-penricepark", "GGAT, Gower landscape", "YAMG, tirwedd Gŵyr", "Gower historic landscape characterisation: HLCA 047 Penrice Park", *_GGAT,
   "The stone castle (listed 11543) is thought to be of Norman origin but has almost no datable detail; much of its stonework "
   "seems thirteenth-century, including a window with seats in the north-west gatehouse; it was abandoned for Oxwich Castle in "
   "the late Middle Ages and fell into ruin; it was slighted by Cromwell; in Buck’s engraving of about 1735 the curtain still "
   "had its battlements; the ruins were probably lowered for picturesque effect in the late eighteenth century; the mansion "
   "was built in 1773–7 for Thomas Mansel Talbot to the design of Anthony Keck, with masonry by William Gubbings and "
   "plasterwork by Thomas Keyte; it was much extended in the nineteenth century, but the extensions were pulled down in "
   "1967–8; the park and fields are much as on the estate plan of 1785.",
   "Credir bod y castell carreg o darddiad Normanaidd, ond prin yw’r manylion i’w ddyddio; o’r 13eg ganrif y daw llawer o’r "
   "gwaith carreg; fe’i gadawyd am gastell Oxwich ar ddiwedd yr Oesoedd Canol; fe’i difrodwyd gan Cromwell; yn engrafiad Buck "
   "tua 1735 roedd bylchfuriau ar y llenfur o hyd; codwyd y plasty yn 1773–7 i Thomas Mansel Talbot gan Anthony Keck; "
   "dymchwelwyd estyniadau’r 19eg ganrif yn 1967–8.",
   _GG + "047.htm")
_s("cb10-cadw-lb-penrice", "Cadw", "Cadw", "Listed Building 11543: Penrice Castle (Ruins) (Grade II*), full report", *_CADW,
   "Possibly of Norman origin but almost without datable detail; much of the remaining stonework is probably 13th-century, and "
   "a window with seats in the north-west gatehouse overlooking the ward and the pointed arches suggest that date; the castle was "
   "abandoned for Oxwich in the late Middle Ages, fell into ruin and was slighted by Cromwell; in Buck’s engraving of about 1735 "
   "the curtain still had its battlements; the ruins were probably reduced for picturesque effect in the late 18th century; a "
   "drum-tower keep about 12 metres across, standing about three storeys, with a large ward to the east, a gatehouse with "
   "flanking turrets, and a conical dovecote attached outside (listed separately); the ward wall stands about 3 to 5 metres "
   "high; listed Grade II* as a substantial ruin of a probably 13th-century castle serving as a feature in an 18th-century park; "
   "scheduled ancient monument GM047.",
   "Efallai o darddiad Normanaidd ond heb fawr ddim i’w ddyddio; o’r 13eg ganrif y daw llawer o’r gwaith carreg, fel ffenestr â "
   "seddau yn y porthdy; gadawyd ef am Oxwich ar ddiwedd yr Oesoedd Canol a’i ddifrodi gan Cromwell; yn engrafiad Buck tua 1735 "
   "roedd bylchfuriau ar y llenfur o hyd; gorthwr crwn tua 12 metr ar draws, beili mawr, porthdy a cholomendy conigol; Gradd II* "
   "a heneb gofrestredig GM047.",
   _LB + "11543")
_s("cb10-cadw-lb-penrice-house", "Cadw", "Cadw", "Listed Building 11531: Penrice Castle (Mansion) (Grade I), full report", *_CADW,
   "Built in 1773–7 for Thomas Mansel Talbot to the design of Anthony Keck of King’s Stanley, whose practice was mainly in the "
   "Welsh Marches, with plain outsides and interiors in the Adam tradition; records name Bath stone and stone ‘brought from the "
   "quarries at Margam’; masonry by William Gubbings, plasterwork by Thomas Keyte; two chimneypieces Talbot bought in Italy were "
   "put in in 1780, one signed by Cesare Aguatti of Rome, the other by Carlo Albacini with gilt bronze garlands by Louis "
   "Valadier; the plan is like Keck’s grander house for John Symmons at Slebech; the 19th-century extensions were pulled down "
   "in 1967–8; a house of three storeys in fine ashlar, five windows wide, with a small Roman Doric porch; listed Grade I as a "
   "regionally important house with outstanding interiors.",
   "Codwyd yn 1773–7 i Thomas Mansel Talbot gan Anthony Keck o King’s Stanley; cerrig Caerfaddon a cherrig ‘o chwareli "
   "Margam’; gwaith maen gan William Gubbings a phlastr gan Thomas Keyte; gosodwyd dau le tân a brynodd Talbot yn yr Eidal yn "
   "1780, un gan Cesare Aguatti o Rufain, a’r llall gan Carlo Albacini; dymchwelwyd estyniadau’r 19eg ganrif yn 1967–8; tŷ "
   "tri llawr o gerrig nadd cain; Gradd I am ei du mewn rhagorol.",
   _LB + "11531")
_s("cb10-lloyd-gower", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 430 and 644–652", *_LLOYD,
   "Henry I granted Gower to Earl Henry of Warwick, who fixed the centre of the lordship at the mouth of the Tawe and so founded "
   "Swansea; through the coming of English settlers the southern or peninsular half of the commote lost its Welsh features, and "
   "the lasting distinction arose between Welsh and English Gower; Henry died in 1119; in 1215 Rhys Ieuanc took four castles in "
   "Gower, Loughor, ‘Castell Hu’, Oystermouth and ‘Seinhenyd’; in 1217 Llywelyn ab Iorwerth marched down the Tawe valley for "
   "Gower, and Reginald de Breos surrendered Swansea to him.",
   "Rhoddodd Harri I Gŵyr i’r Iarll Harri o Warwick, a osododd ganol yr arglwyddiaeth wrth aber Tawe a sefydlu Abertawe felly; "
   "gyda dyfodiad gwladfawyr o Loegr collodd hanner deheuol y cwmwd ei nodweddion Cymreig, a daeth y gwahaniaeth parhaol rhwng "
   "Gŵyr Gymreig a Gŵyr Seisnig; yn 1215 cipiodd Rhys Ieuanc bedwar castell yng Ngŵyr, Llwchwr, ‘Castell Hu’, Ystumllwynarth a "
   "‘Seinhenyd’; yn 1217 daeth Llywelyn ab Iorwerth i lawr dyffryn Tawe am Ŵyr, ac ildiodd Reginald de Breos Abertawe iddo.",
   _AO + "historyofwalesfr02lloyuoft")


# ============================================================ Newcastle Emlyn
LONG["newcastle-emlyn-castle"] = dict(
    en=[
        "Newcastle Emlyn Castle stands on a ridge in a great loop of the river Teifi, at the eastern end of the little market town that took its name. The river runs almost to its walls, turns back on itself and sweeps around the meadow below, so that the castle has, in Samuel Lewis’s words, ‘a magnificent natural moat’.[[cite:cb10-lewis-emlyn]] It was built about 1240 by a prince of the line of the Lord Rhys, Maredudd ap Rhys Gryg,.[[cite:f21a-lloyd2-newcastle]] In its six hundred years it was the last stronghold of his son Rhys ap Maredudd, a prize of Owain Glyndŵr, the rebuilt home of Sir Rhys ap Thomas, and a garrison fought over in the Civil War.",
        "|| Stands | On a ridge in a loop of the Teifi, east of the town of Newcastle Emlyn[[cite:cb10-lewis-emlyn]]",
        "|| Built | About 1240, by Maredudd ap Rhys Gryg[[cite:f21a-lloyd2-newcastle]]",
        "|| First named | ‘Castelh Nowid’ in the Welsh annals, in 1259[[cite:cb10-lloyd-1258]]",
        "|| Rebuilt | In the reign of Henry VII, by Sir Rhys ap Thomas[[cite:cb10-lewis-emlyn,t3b-morgan-emlyn]]",
        "|| What remains | The gateway between two eight-sided towers, and stretches of wall[[cite:cb10-lewis-emlyn]]",
        "## The Cantref of Emlyn",
        "The castle took its name from an old land. J. E. Lloyd counted Emlyn as the seventh cantref of Dyfed, lying on the south bank of the Teifi opposite Ceredigion. The little river Cuch divided it into two commotes, Uwch Cuch and Is Cuch, and in time the Cuch became the boundary between Pembrokeshire and Carmarthenshire.[[cite:f21a-lloyd1-emlyn]] The most famous church of the cantref was Cenarth on the Teifi, the church of St Llawddog, where there was a salmon-leap that people said the holy man had made himself.[[cite:f21a-lloyd1-emlyn]]",
        "The name Emlyn has been read in more than one way. Thomas Morgan, who wrote on the place-names of Wales, thought the likeliest meaning came from am, ‘round about’, and glynu, ‘to cling’, for the river wraps itself around the town and seems in its slow course to prefer to cling to the place rather than hurry on to the sea.[[cite:t3b-morgan-emlyn]] Anyone who stands on the castle ridge and watches the Teifi bend back below the walls can see why.",
        "## The Old Castle and the New",
        "The first castle of Emlyn was not here at all. When the Normans pushed into Dyfed, Emlyn was probably seized by Gerald of Pembroke, whose heirs held the lordship later in the twelfth century, and its lords set their keep on the rock of Cilgerran, high above the wooded gorge of the Teifi.[[cite:f21a-lloyd2-newcastle]] That was the ‘old’ castle of Emlyn. So when a second castle rose a few miles upstream, people called it simply the new castle, Castell Newydd, and the name has stayed with the town ever since.[[cite:f21a-lloyd2-newcastle,t3b-morgan-emlyn]]",
        "-> place-cilgerran-castle.html | Cilgerran Castle, the ‘old’ castle of Emlyn",
        "In the long wars of the twelfth and thirteenth centuries Emlyn changed hands many times. At the great council of Aberdyfi in 1216, when Llywelyn ab Iorwerth shared out the lands of the south among the princes of Deheubarth, Maelgwn ap Rhys was given three cantrefs of Dyfed, Cantref Gwarthaf, Cemais and Emlyn, together with Cilgerran.[[cite:ch3-brut-1216]] The princes of the line of the Lord Rhys counted these lands as their own inheritance, and they would build on them again.",
        "## Maredudd ap Rhys Gryg Builds",
        "The builder of the new castle was Maredudd ap Rhys Gryg, a grandson of the Lord Rhys. In about 1240 he was invested by Gilbert Marshal with the commotes of Emlyn above Cuch and Ystlwyf, and a document of the time names his work as ‘the new castle of Emlyn above the Cuch’.[[cite:f21a-lloyd2-newcastle]] He held the commote first of Gilbert Marshal and then of the Cantilupes, and Lloyd thought that the very name of the castle showed that he had chosen a fresh site rather than rebuilding an older one.[[cite:f21a-lloyd2-newcastle]]",
        "It was a fine choice. The ridge stands in the neck of a long bend of the Teifi, so that water guarded it on three sides, and only the narrow ground towards the town needed a deep ditch and a strong gate. Lewis described how the river ‘flows in a direct course till it almost reaches the walls’, then turns back on itself, leaving a long meadow in front of the castle, before forcing its way over a rocky bed on the far side.[[cite:cb10-lewis-emlyn]] From here Maredudd could watch the crossing of the Teifi between Ceredigion and the lands of Dyfed.",
        "## The Castle of Pledges",
        "Maredudd lived in a hard age, between the power of the princes of Gwynedd and the power of the English Crown, and he did not always stand on the same side. In September 1258 the Welsh leaders Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were together in Emlyn, and a meeting was arranged with Maredudd ap Rhys, who was then at Cardigan with Patrick of Chaworth and a large force from the March. On the evening of 4 September Patrick broke faith and attacked the Welsh, but they stood firm, and in the rout that followed the lord of Kidwelly himself was killed.[[cite:cb10-lloyd-1258]]",
        "The next year Llywelyn ap Gruffudd showed that he was truly prince of Wales. Maredudd ap Rhys was tried by his peers at a council in Arwystli and held in Cricieth Castle until Christmas, when Llywelyn set him free on receiving his eldest son and his two castles, Dinefwr and the new castle of Emlyn, as pledges. It is here, in 1259, that ‘Castelh Nowid’ first appears by name in the Welsh annals.[[cite:cr-lloyd-725,cb10-lloyd-1258]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-dinefwr.html | Dinefwr, the other castle of pledges",
        "## Rhys ap Maredudd’s Castle",
        "The castle’s greatest story belongs to Maredudd’s son, Rhys ap Maredudd, lord of Dryslwyn and heir of the Lord Rhys. In June 1285 he married Ada, sister of John de Hastings, lord of Abergavenny, and with her he received the castle of Emlyn.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]] After 1283 the king had recognised him as lord of Ystrad Tywi, but he was soon at odds with the king’s justiciar, Robert Tibetot, over his rights in his own lands.[[cite:g19-dwb-rhysapm,b3g-morris-dryslwyn]]",
        "On 8 June 1287 Rhys rose. He overran Is Cennen, took Dinefwr, Carreg Cennen and Llandovery, and carried his war as far as Llanbadarn.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]] A huge royal army, nearly eleven thousand foot, came against him and laid siege to Dryslwyn, which fell about the beginning of September. But Rhys would not let himself be caught inside a castle, and he slipped away to the hills.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]]",
        "-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd",
        "-> place-dryslwyn.html | Dryslwyn Castle",
        "Early in November 1287 he broke out again and seized the new castle of Emlyn, which had been part of his wife’s dower, and he made its keeper, Roger Mortimer, his prisoner.[[cite:f21a-morris-emlyn]] For two months the castle on the Teifi was the last stronghold of the old royal line of Deheubarth.",
        "## The Siege of 1288",
        "The justiciar gathered a great force. By 1 January 1288 William de Braose’s men were already blockading the castle so that no one could come out. The great siege engine that had battered Dryslwyn was dragged by way of St Clears and Cilgerran to Cardigan by forty oxen and four wagons, mended there, and hauled by sixty oxen into the camp before Emlyn by 10 January.[[cite:f21a-morris-emlyn]]",
        "Stones were needed for it. Men gathered 480 of them on the beach below Cardigan, sent them by boat up the river to Llechryd, and carried them on 120 packhorses to the camp. Ten Welsh craftsmen and twenty-four woodcutters made a bridge and hurdles for an assault. By then sixteen heavy and thirty-eight light horsemen, twenty-one crossbowmen and 923 paid foot soldiers lay before the walls, with the men of Cardigan beside them.[[cite:f21a-morris-emlyn]]",
        "The castle fell by 20 January 1288. J. E. Morris, who found all this in the pay rolls, noticed that not one paid man was missing, and he thought the surrender had been a peaceful one.[[cite:f21a-morris-emlyn,g19-dwb-rhysapm]] Rhys himself was not taken there. He stayed free for years, and in 1289 a royal writ feared that he might escape to Ireland. In the end he was caught and put to death at York in 1292.[[cite:g19-dwb-rhysapm]]",
        "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd, lord of Dryslwyn",
        "## A King Passes Through",
        "Seven years later a king came to Emlyn. In the rising of 1295 the Welsh pressed hard upon Llanbadarn in the spring, but they melted away before the royal army. On 2 and 3 June Edward I was at Cardigan, then at Emlyn, and in another week he had crossed Carmarthenshire towards Brecknock.[[cite:f21a-morris-1295]]",
        "## Owain Glyndŵr Takes Emlyn",
        "A century later the castle opened its gates to a prince of Wales once more. In July 1403 Owain Glyndŵr came down the Tywi valley in a summer campaign. On 4 July the whole of Carmarthenshire had joined him, that night he slept in Dryslwyn castle, and on 6 July he took Carmarthen itself.[[cite:b3h-wylie-1403,gl-ogs-1403]] In the same days Emlyn surrendered to him, and Llansteffan was taken, and many of the landowners of the country came over to his side.[[cite:b3h-wylie-1403,b3h-ogs-carm]] Owain now held himself sure of the castles of Kidwelly, Gower and Glamorgan, for the people of those lands had promised to besiege them until they were won.[[cite:b3h-wylie-1403]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "## Sir Rhys ap Thomas Builds Again",
        "The castle that stands in ruins today is mostly the work of another great Welshman. Lewis wrote that the town’s name came from a new castle built in the reign of Henry VII by Sir Rhys ap Thomas, on the site of the old fortress, and Thomas Morgan said the same.[[cite:cb10-lewis-emlyn,t3b-morgan-emlyn]] Sir Rhys had brought his men to Henry Tudor’s side in 1485, and was knighted on the field of Bosworth.[[cite:g03-pcnp-millbay,f30c-evans-bosworth]] At Emlyn he made the old castle of the princes into a fitting house for a Tudor knight.",
        "-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas",
        "The castle passed to his grandson, Rhys ap Gruffudd. When Rhys ap Gruffudd was attainted under Henry VIII, it was forfeited to the Crown and granted to the Vaughans of Golden Grove. One of them, Richard Vaughan, was made Earl of Carbery and Baron Emlyn by Charles I, and the castle stayed with the Vaughans until the last of them left it to the family of Lord Cawdor.[[cite:cb10-lewis-emlyn]]",
        "## The Civil War",
        "The castle saw war again in the 1640s. In the summer of 1644 the Royalist commander Colonel Charles Gerard swept through south Wales. After taking Cardigan, he fell next on Newcastle Emlyn, took it, and left garrisons in both places before marching into Pembrokeshire.[[cite:cb10-phil-1644]] By December the castles of Aberystwyth, Cardigan and Newcastle Emlyn were all held for the king, and when Rowland Laugharne won back Cardigan for Parliament, he meant to go next against Newcastle Emlyn.[[cite:cb10-phil-1644]]",
        "In the spring of 1645 Laugharne’s men lay before the castle. Then, on 23 April, Gerard came over the hills from Tregaron and Lampeter and fell on them without warning. By the Royalist account a hundred and fifty were killed on the spot, and the rest fled through Clydau and Cilrhedyn towards Haverfordwest, leaving nearly five hundred prisoners, more than a hundred horses and a great store of arms.[[cite:cb10-phil-1645]] Lewis, writing later, gave higher numbers still.[[cite:cb10-lewis-emlyn]]",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "The tide turned that autumn. In November 1645 the Royalist horse under Lovelace and Stradling went to strengthen the garrison at Newcastle Emlyn, which, with Aberystwyth, was by then one of the last places in the south-west still holding out for the king. The task of taking it fell to Colonel James Lewes of Coedmore, near Cardigan, and about the middle of December 1645 he won it.[[cite:cb10-phil-1645]] After that the castle’s fighting days were over.",
        "## The Town by the Teifi",
        "Below the castle the town grew into a busy place. In Lewis’s day it was mostly one long street, nearly a mile from end to end, joined by a three-arched stone bridge to the suburb of Atpar on the Cardiganshire bank. Its Friday market was known for the number of pigs brought to it for sale, and the Teifi was famous for its salmon and sewin, caught by men in coracles.[[cite:cb10-lewis-emlyn]]",
        "Across the bridge, Atpar had its own old dignity. It was said to be a borough by ancient custom, once governed by a portreeve, a recorder and two bailiffs, and its people believed its charter had been lost in a fire. It shared in sending a member to parliament until the Commons took away its vote in 1742, and the Reform Act gave it back, so that it joined Cardigan, Aberystwyth and Lampeter in returning one member.[[cite:t3b-lewis-atpar]]",
        "The town has a proud place in the story of the Welsh book. In 1718 Isaac Carter set up a press at Trefhedyn, or Atpar, across the bridge from the castle, the first lasting printing press on Welsh soil, and its first two books were ballads in Cymraeg.[[cite:td2611f-ij-1718,k7-alban-dwb]] It grew from a circle of writers around Newcastle Emlyn who wanted to see Welsh books printed and spread among the people.[[cite:q5-dwb-nthomas,k7-alban-dwb]]",
        "-> person-isaac-carter.html | Isaac Carter, the first printer in Wales",
        "## The Castle Today",
        "What a visitor sees today is the gateway of Sir Rhys ap Thomas’s castle, about fourteen feet high, between two eight-sided towers. Lewis praised its lightness and elegance and its fine position right above the river.[[cite:cb10-lewis-emlyn]] Behind it the ridge runs on inside the loop of the Teifi, with low walls and banks marking where the halls and towers once stood. From several points, Lewis wrote, the town, the winding river and the castle rising from its banks make a strikingly beautiful view.[[cite:cb10-lewis-emlyn]]",
        "So in one bend of a river stand the story of an old cantref of Dyfed, the new castle of Maredudd ap Rhys Gryg, the last stand of his son Rhys, the summer when Owain Glyndŵr held the south, and the Tudor house of Sir Rhys ap Thomas.",
        "## More to Read",
        "-> town-newcastle-emlyn.html | The town of Newcastle Emlyn",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, ancestor of the builders",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
    ],
    cy=[
        "Saif Castell Newydd Emlyn ar grib mewn dolen fawr o afon Teifi, ym mhen dwyreiniol y dref farchnad fach a gymerodd ei enw. Mae’r afon yn rhedeg bron at ei furiau, yn troi’n ôl arni ei hun ac yn ysgubo o gwmpas y ddôl islaw, fel bod gan y castell, yng ngeiriau Samuel Lewis, ‘ffos naturiol wych’.[[cite:cb10-lewis-emlyn]] Fe’i codwyd tua 1240 gan dywysog o linach yr Arglwydd Rhys, Maredudd ap Rhys Gryg.[[cite:f21a-lloyd2-newcastle]] Yn ei chwe chan mlynedd bu’n gadarnle olaf ei fab Rhys ap Maredudd, yn wobr i Owain Glyndŵr, yn gartref newydd i Syr Rhys ap Thomas, ac yn garsiwn yr ymladdwyd drosto yn y Rhyfel Cartref.",
        "|| Saif | Ar grib mewn dolen o Deifi, i’r dwyrain o dref Castellnewydd Emlyn[[cite:cb10-lewis-emlyn]]",
        "|| Codwyd | Tua 1240, gan Faredudd ap Rhys Gryg[[cite:f21a-lloyd2-newcastle]]",
        "|| Enwyd gyntaf | ‘Castelh Nowid’ yn yr annalau Cymreig, yn 1259[[cite:cb10-lloyd-1258]]",
        "|| Ailgodwyd | Yn nheyrnasiad Harri VII, gan Syr Rhys ap Thomas[[cite:cb10-lewis-emlyn,t3b-morgan-emlyn]]",
        "|| Beth sydd ar ôl | Y porth rhwng dau dŵr wythochrog, a darnau o fur[[cite:cb10-lewis-emlyn]]",
        "## Cantref Emlyn",
        "Cafodd y castell ei enw o hen wlad. Cyfrifai J. E. Lloyd Emlyn yn seithfed cantref Dyfed, ar lan ddeheuol Teifi gyferbyn â Cheredigion. Rhannai afon fach Cuch ef yn ddau gwmwd, Uwch Cuch ac Is Cuch, a chyda’r amser daeth Cuch yn ffin rhwng Sir Benfro a Sir Gaerfyrddin.[[cite:f21a-lloyd1-emlyn]] Eglwys enwocaf y cantref oedd Cenarth ar Deifi, eglwys Sant Llawddog, lle roedd naid eogiaid y dywedai pobl mai’r gŵr sanctaidd ei hun a’i gwnaeth.[[cite:f21a-lloyd1-emlyn]]",
        "Darllenwyd yr enw Emlyn mewn mwy nag un ffordd. Credai Thomas Morgan, a ysgrifennodd am enwau lleoedd Cymru, mai’r ystyr debycaf oedd am, ‘o amgylch’, a glynu, am fod yr afon yn ei lapio’i hun am y dref ac fel petai, yn ei llif araf, yn dewis glynu wrth y lle yn hytrach na brysio i’r môr.[[cite:t3b-morgan-emlyn]] Gall unrhyw un sy’n sefyll ar grib y castell ac yn gwylio Teifi’n troi’n ôl dan y muriau weld pam.",
        "## Yr Hen Gastell a’r Newydd",
        "Nid yma yr oedd castell cyntaf Emlyn o gwbl. Pan wthiodd y Normaniaid i mewn i Ddyfed, mae’n debyg mai Gerald o Benfro a gipiodd Emlyn, ac roedd ei etifeddion yn dal yr arglwyddiaeth yn ddiweddarach yn y ddeuddegfed ganrif; gosododd ei harglwyddi eu gorthwr ar graig Cilgerran, yn uchel uwchben ceunant coediog Teifi.[[cite:f21a-lloyd2-newcastle]] Hwnnw oedd ‘hen’ gastell Emlyn. Felly pan gododd ail gastell ychydig filltiroedd i fyny’r afon, fe’i galwodd pobl yn syml y castell newydd, a glynodd yr enw wrth y dref byth oddi ar hynny.[[cite:f21a-lloyd2-newcastle,t3b-morgan-emlyn]]",
        "-> place-cilgerran-castle.html | Castell Cilgerran, ‘hen’ gastell Emlyn",
        "Yn rhyfeloedd hir y ddeuddegfed a’r drydedd ganrif ar ddeg newidiodd Emlyn ddwylo lawer gwaith. Yng nghyngor mawr Aberdyfi yn 1216, pan rannodd Llywelyn ab Iorwerth diroedd y de rhwng tywysogion Deheubarth, rhoddwyd i Faelgwn ap Rhys dri chantref yn Nyfed, Cantref Gwarthaf, Cemais ac Emlyn, gyda Chilgerran.[[cite:ch3-brut-1216]] Cyfrifai tywysogion llinach yr Arglwydd Rhys y tiroedd hyn yn etifeddiaeth iddynt, a byddent yn codi arnynt eto.",
        "## Maredudd ap Rhys Gryg yn Codi",
        "Adeiladydd y castell newydd oedd Maredudd ap Rhys Gryg, ŵyr i’r Arglwydd Rhys. Tua 1240 fe’i harwisgwyd gan Gilbert Marshal â chymydau Emlyn uwch Cuch ac Ystlwyf, ac mae dogfen o’r cyfnod yn enwi ei waith yn ‘gastell newydd Emlyn uwchben Cuch’.[[cite:f21a-lloyd2-newcastle]] Daliai’r cwmwd yn gyntaf dan Gilbert Marshal ac yna dan y Cantilupes, a chredai Lloyd fod enw’r castell ei hun yn dangos iddo ddewis safle newydd yn hytrach nag ailgodi hen un.[[cite:f21a-lloyd2-newcastle]]",
        "Roedd yn ddewis gwych. Saif y grib yng ngwddf tro hir yn afon Teifi, fel bod dŵr yn ei gwarchod ar dair ochr, a dim ond y tir cul tua’r dref oedd angen ffos ddofn a phorth cryf. Disgrifiodd Lewis sut mae’r afon ‘yn llifo’n syth nes cyrraedd bron at y muriau’, yna’n troi’n ôl, gan adael dôl hir o flaen y castell, cyn gwthio’i ffordd dros wely creigiog yr ochr draw.[[cite:cb10-lewis-emlyn]] O’r fan hon gallai Maredudd wylio’r groesfan dros Deifi rhwng Ceredigion a thiroedd Dyfed.",
        "## Castell y Gwystlon",
        "Roedd Maredudd yn byw mewn oes galed, rhwng grym tywysogion Gwynedd a grym Coron Lloegr, ac ni safai bob amser ar yr un ochr. Ym mis Medi 1258 roedd yr arweinwyr Cymreig Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan gyda’i gilydd yn Emlyn, a threfnwyd cyfarfod gyda Maredudd ap Rhys, a oedd ar y pryd yn Aberteifi gyda Patrick de Chaworth a llu mawr o’r Mers. Gyda’r nos ar 4 Medi torrodd Patrick ei air ac ymosod ar y Cymry, ond safasant yn gadarn, ac yn y ffoi a ddilynodd lladdwyd arglwydd Cydweli ei hun.[[cite:cb10-lloyd-1258]]",
        "Y flwyddyn ganlynol dangosodd Llywelyn ap Gruffudd ei fod yn dywysog Cymru go iawn. Profwyd Maredudd ap Rhys gan ei gyfoedion mewn cyngor yn Arwystli a’i gadw yng nghastell Cricieth tan y Nadolig, pan ryddhaodd Llywelyn ef ar ôl cael yn wystlon ei fab hynaf a’i ddau gastell, Dinefwr a chastell newydd Emlyn. Yma, yn 1259, y gwelir ‘Castelh Nowid’ wrth ei enw am y tro cyntaf yn yr annalau Cymreig.[[cite:cr-lloyd-725,cb10-lloyd-1258]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-dinefwr.html | Dinefwr, castell arall y gwystlon",
        "## Castell Rhys ap Maredudd",
        "Mae stori fwyaf y castell yn perthyn i fab Maredudd, Rhys ap Maredudd, arglwydd Dryslwyn ac etifedd yr Arglwydd Rhys. Ym Mehefin 1285 priododd ag Ada, chwaer John de Hastings, arglwydd y Fenni, a chyda hi cafodd gastell Emlyn.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]] Wedi 1283 roedd y brenin wedi’i gydnabod yn arglwydd Ystrad Tywi, ond buan yr aeth yn groes i ustus y brenin, Robert Tibetot, ynghylch ei hawliau yn ei diroedd ei hun.[[cite:g19-dwb-rhysapm,b3g-morris-dryslwyn]]",
        "Ar 8 Mehefin 1287 cododd Rhys. Goresgynnodd Is Cennen, cipiodd Ddinefwr, Carreg Cennen a Llanymddyfri, a dygodd ei ryfel cyn belled â Llanbadarn.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]] Daeth byddin frenhinol enfawr, bron un fil ar ddeg o wŷr traed, yn ei erbyn a gwarchae ar Ddryslwyn, a syrthiodd tua dechrau Medi. Ond ni adawai Rhys iddo’i hun gael ei ddal mewn castell, a llithrodd ymaith i’r bryniau.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]]",
        "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd",
        "-> place-dryslwyn.html | Castell Dryslwyn",
        "Yn gynnar ym mis Tachwedd 1287 torrodd allan eto a chipio castell newydd Emlyn, a fu’n rhan o waddol ei wraig, a gwnaeth ei geidwad, Roger Mortimer, yn garcharor.[[cite:f21a-morris-emlyn]] Am ddeufis y castell ar Deifi oedd cadarnle olaf hen linach frenhinol Deheubarth.",
        "## Gwarchae 1288",
        "Casglodd yr ustus lu mawr. Erbyn 1 Ionawr 1288 roedd gwŷr William de Braose eisoes yn cau am y castell fel na allai neb ddod allan. Llusgwyd y peiriant gwarchae mawr a fu’n pwnio Dryslwyn drwy Sanclêr a Chilgerran i Aberteifi gan ddeugain o ychen a phedair wagen, ei drwsio yno, a’i dynnu gan drigain o ychen i’r gwersyll o flaen Emlyn erbyn 10 Ionawr.[[cite:f21a-morris-emlyn]]",
        "Roedd angen cerrig iddo. Casglodd dynion 480 ohonynt ar y traeth islaw Aberteifi, eu hanfon mewn cwch i fyny’r afon i Lechryd, a’u cario ar 120 o geffylau pwn i’r gwersyll. Gwnaeth deg crefftwr o Gymry a phedwar ar hugain o dorwyr coed bont a chlwydi ar gyfer ymosodiad. Erbyn hynny gorweddai un ar bymtheg o farchogion trwm a deunaw ar hugain o farchogion ysgafn, un ar hugain o saethwyr bwa croes a 923 o wŷr traed cyflogedig o flaen y muriau, gyda gwŷr Aberteifi wrth eu hochr.[[cite:f21a-morris-emlyn]]",
        "Syrthiodd y castell erbyn 20 Ionawr 1288. Sylwodd J. E. Morris, a gafodd hyn i gyd yn y rholiau tâl, nad oedd yr un gŵr cyflogedig ar goll, a chredai mai ildio heddychlon a fu.[[cite:f21a-morris-emlyn,g19-dwb-rhysapm]] Ni ddaliwyd Rhys ei hun yno. Arhosodd yn rhydd am flynyddoedd, ac yn 1289 ofnai gwrit brenhinol y gallai ddianc i Iwerddon. Yn y diwedd fe’i daliwyd a’i ladd yng Nghaerefrog yn 1292.[[cite:g19-dwb-rhysapm]]",
        "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd, arglwydd Dryslwyn",
        "## Brenin yn Mynd Heibio",
        "Saith mlynedd yn ddiweddarach daeth brenin i Emlyn. Yng ngwrthryfel 1295 pwysodd y Cymry’n drwm ar Lanbadarn yn y gwanwyn, ond diflannu a wnaethant o flaen y fyddin frenhinol. Ar 2 a 3 Mehefin roedd Edward I yn Aberteifi, yna yn Emlyn, ac ymhen wythnos arall roedd wedi croesi Sir Gaerfyrddin tua Brycheiniog.[[cite:f21a-morris-1295]]",
        "## Owain Glyndŵr yn Cipio Emlyn",
        "Ganrif yn ddiweddarach agorodd y castell ei byrth i dywysog Cymru unwaith eto. Yng Ngorffennaf 1403 daeth Owain Glyndŵr i lawr dyffryn Tywi mewn ymgyrch haf. Ar 4 Gorffennaf roedd Sir Gaerfyrddin gyfan wedi ymuno ag ef, y noson honno cysgodd yng nghastell Dryslwyn, ac ar 6 Gorffennaf cipiodd Gaerfyrddin ei hun.[[cite:b3h-wylie-1403,gl-ogs-1403]] Yn yr un dyddiau ildiodd Emlyn iddo, cipiwyd Llansteffan, a daeth llawer o dirfeddianwyr y wlad drosodd i’w ochr.[[cite:b3h-wylie-1403,b3h-ogs-carm]] Daliai Owain bellach ei fod yn sicr o gestyll Cydweli, Gŵyr a Morgannwg, oherwydd roedd pobl y gwledydd hynny wedi addo gwarchae arnynt nes eu hennill.[[cite:b3h-wylie-1403]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "## Syr Rhys ap Thomas yn Codi Eto",
        "Gwaith Cymro mawr arall yw’r rhan fwyaf o’r castell sy’n adfail heddiw. Ysgrifennodd Lewis fod enw’r dref yn dod o gastell newydd a godwyd yn nheyrnasiad Harri VII gan Syr Rhys ap Thomas, ar safle’r hen gaer, a dywedodd Thomas Morgan yr un peth.[[cite:cb10-lewis-emlyn,t3b-morgan-emlyn]] Roedd Syr Rhys wedi dod â’i wŷr at Harri Tudur yn 1485, a chafodd ei urddo’n farchog ar faes Bosworth.[[cite:g03-pcnp-millbay,f30c-evans-bosworth]] Yn Emlyn gwnaeth hen gastell y tywysogion yn dŷ teilwng i farchog Tuduraidd.",
        "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas",
        "Aeth y castell i’w ŵyr, Rhys ap Gruffudd. Pan gondemniwyd Rhys ap Gruffudd dan Harri VIII, fforffedwyd y castell i’r Goron a’i roi i Fychaniaid y Gelli Aur. Gwnaed un ohonynt, Richard Vaughan, yn Iarll Carbery ac yn Farwn Emlyn gan Siarl I, ac arhosodd y castell gyda’r Fychaniaid nes i’r olaf ohonynt ei adael i deulu’r Arglwydd Cawdor.[[cite:cb10-lewis-emlyn]]",
        "## Y Rhyfel Cartref",
        "Gwelodd y castell ryfel eto yn y 1640au. Yn haf 1644 ysgubodd y cadlywydd Brenhinol, y Cyrnol Charles Gerard, drwy dde Cymru. Ar ôl cipio Aberteifi syrthiodd nesaf ar Gastellnewydd Emlyn, ei gipio, a gadael garsiynau yn y ddau le cyn mynd i mewn i Sir Benfro.[[cite:cb10-phil-1644]] Erbyn Rhagfyr roedd cestyll Aberystwyth, Aberteifi a Chastellnewydd Emlyn i gyd yn cael eu dal dros y brenin, a phan enillodd Rowland Laugharne Aberteifi’n ôl i’r Senedd, ei fwriad oedd mynd nesaf yn erbyn Castellnewydd Emlyn.[[cite:cb10-phil-1644]]",
        "Yng ngwanwyn 1645 gorweddai gwŷr Laugharne o flaen y castell. Yna, ar 23 Ebrill, daeth Gerard dros y bryniau o Dregaron a Llanbedr Pont Steffan a syrthio arnynt yn ddirybudd. Yn ôl y Brenhinwyr lladdwyd cant a hanner yn y fan, a ffodd y gweddill drwy Glydau a Chilrhedyn tua Hwlffordd, gan adael bron bum cant o garcharorion, dros gant o geffylau a stôr fawr o arfau.[[cite:cb10-phil-1645]] Rhoddodd Lewis, yn ysgrifennu’n ddiweddarach, rifau uwch eto.[[cite:cb10-lewis-emlyn]]",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "Trodd y llanw yr hydref hwnnw. Ym mis Tachwedd 1645 aeth gwŷr meirch Brenhinol dan Lovelace a Stradling i gryfhau’r garsiwn yng Nghastellnewydd Emlyn, a oedd, gydag Aberystwyth, erbyn hynny yn un o’r lleoedd olaf yn y de-orllewin i ddal allan dros y brenin. Syrthiodd y gwaith o’i gipio i’r Cyrnol James Lewes o Goedmor, ger Aberteifi, a thua chanol Rhagfyr 1645 enillodd ef.[[cite:cb10-phil-1645]] Wedi hynny daeth dyddiau ymladd y castell i ben.",
        "## Y Dref ar Lan Teifi",
        "O dan y castell tyfodd y dref yn lle prysur. Yn nyddiau Lewis un stryd hir oedd hi’n bennaf, bron filltir o un pen i’r llall, wedi’i chysylltu gan bont garreg dri bwa â maestref Adpar ar lan Ceredigion. Roedd ei marchnad ddydd Gwener yn enwog am y nifer o foch a ddygid yno i’w gwerthu, a Theifi’n enwog am ei heog a’i sewin, a ddelid gan ddynion mewn cyryglau.[[cite:cb10-lewis-emlyn]]",
        "Dros y bont roedd gan Adpar ei hurddas hen ei hun. Dywedid ei bod yn fwrdeistref drwy hen arfer, a fu unwaith dan borthfaer, cofiadur a dau feili, a chredai ei phobl fod ei siarter wedi’i cholli mewn tân. Bu’n rhannu yn y gwaith o anfon aelod i’r senedd nes i Dŷ’r Cyffredin ddwyn ei phleidlais yn 1742, a rhoddodd y Ddeddf Ddiwygio hi’n ôl, fel yr ymunodd ag Aberteifi, Aberystwyth a Llanbedr Pont Steffan i ddychwelyd un aelod.[[cite:t3b-lewis-atpar]]",
        "Mae gan y dref le balch yn hanes y llyfr Cymraeg. Yn 1718 sefydlodd Isaac Carter wasg yn Nhrefhedyn, neu Adpar, dros y bont o’r castell, y wasg argraffu barhaol gyntaf ar dir Cymru, a baledi Cymraeg oedd ei dau lyfr cyntaf.[[cite:td2611f-ij-1718,k7-alban-dwb]] Tyfodd o gylch o lenorion o gwmpas Castellnewydd Emlyn a oedd am weld llyfrau Cymraeg yn cael eu hargraffu a’u lledaenu ymhlith y bobl.[[cite:q5-dwb-nthomas,k7-alban-dwb]]",
        "-> person-isaac-carter.html | Isaac Carter, argraffydd cyntaf Cymru",
        "## Y Castell Heddiw",
        "Yr hyn a wêl ymwelydd heddiw yw porth castell Syr Rhys ap Thomas, tua phedair troedfedd ar ddeg o uchder, rhwng dau dŵr wythochrog. Canmolodd Lewis ei ysgafnder a’i geinder a’i safle braf yn union uwchben yr afon.[[cite:cb10-lewis-emlyn]] Y tu ôl iddo mae’r grib yn rhedeg ymlaen o fewn dolen Teifi, gyda muriau a chloddiau isel yn dangos lle safai’r neuaddau a’r tyrau gynt. O sawl man, ysgrifennodd Lewis, mae’r dref, yr afon droellog a’r castell yn codi o’i glannau yn olygfa hynod o hardd.[[cite:cb10-lewis-emlyn]]",
        "Felly mewn un tro o afon saif hanes hen gantref yn Nyfed, castell newydd Maredudd ap Rhys Gryg, safiad olaf ei fab Rhys, yr haf pan ddaliai Owain Glyndŵr y de, a thŷ Tuduraidd Syr Rhys ap Thomas.",
        "## Rhagor i’w Ddarllen",
        "-> town-newcastle-emlyn.html | Tref Castellnewydd Emlyn",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, hynafiad yr adeiladwyr",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
    ],
)


# ============================================================ Newport (Trefdraeth)
LONG["newport-castle-pembrokeshire"] = dict(
    en=[
        "Newport Castle stands on a knoll above the little town of Newport in north Pembrokeshire, which in Cymraeg is Trefdraeth, ‘the town on the sands’. Before it the town runs down to the mouth of the Nevern and the wide bay between Dinas and Ceibwr, and behind it rises the rocky height of Carn Ingli.[[cite:f15a-lewis-newport,cb10-lewis-newport-castle]] For three hundred years it was the head of the barony of Cemais, a lordship whose lords held their own courts and issued writs in their own names. It was broken by Llywelyn ab Iorwerth in 1215 and again by the princes of the south in 1257, damaged in the rising of Owain Glyndŵr, and in 1859 its gatehouse became a home.[[cite:cb10-cadw-lb-newport,g03-heneb-newport]]",
        "|| Stands | On a knoll at the top of the town of Newport (Trefdraeth), Pembrokeshire[[cite:cb10-lewis-newport-castle]]",
        "|| Founded | In the 1190s, by William fitz Martin, lord of Cemais[[cite:cb10-cadw-lb-newport,cb10-lloyd-cemais]]",
        "|| Broken | By Llywelyn ab Iorwerth in 1215 and by Llywelyn ap Gruffudd’s allies in 1257[[cite:g03-heneb-newport,ch3-brut-1257]]",
        "|| Made a house | 1859, for Sir Thomas Lloyd of Bronwydd[[cite:cb10-cadw-lb-newport]]",
        "|| Listed | Grade I, and a scheduled monument[[cite:cb10-cadw-lb-newport]]",
        "## The Land of Cemais",
        "Cemais was one of the cantrefs of Dyfed, a land of hills and river valleys between the Preseli mountains and the sea. Its first Norman lord, by tradition, was Martin of Tours, but J. E. Lloyd found nothing to show that the district was conquered in his time rather than in that of his son, Robert fitz Martin, who held it by about 1115.[[cite:cb10-lloyd-cemais]] The country was cut off from southern Dyfed by the mountains, and Lloyd thought it unlikely that the Normans held it for good until they had taken Ceredigion and put a Norman bishop at St Davids.[[cite:cb10-lloyd-cemais]]",
        "The first stronghold of the lords of Cemais was not at Newport but up the river at Nevern, Nanhyfer, where great earthworks still stand on the hill above the old church of St Brynach.[[cite:cb10-lloyd-cemais,f24b-lewis-nevern]] Brynach was a saint of the sixth century, said to have founded the church himself, and the churchyard keeps a tall carved cross more than thirteen feet high.[[cite:f31b-lewis-nevern,f33c-lewis-nevern]]",
        "-> town-nevern.html | Nevern, the first seat of the lords of Cemais",
        "-> person-brynach.html | Saint Brynach",
        "## The Lord Rhys and Nevern",
        "In the late twelfth century the whole of the south-west turned on one man, the Lord Rhys, prince of Deheubarth. Ceredigion, Cantref Mawr, Cantref Bychan and Emlyn were his, and his influence reached far beyond them. Even the Norman lord of Cemais, William fitz Martin, thought it wise to take a daughter of Rhys as his wife.[[cite:cb10-lloyd-cemais]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "Then, in 1191, Rhys struck. Brut y Tywysogion records simply: ‘the lord Rhys took the castle of Nyver’.[[cite:ch3-brut-1191]] Lloyd called Nanhyfer ‘the principal castle of Cemais’, and Rhys gave it to his son Gruffudd.[[cite:cb10-lloyd-cemais]] Richard Fenton, the historian of Pembrokeshire, thought the deed should be seen ‘in a new and more favourable light’, for Nevern had long been counted a prize of the princes of Dyfed, an heirloom of the crown of the south that the princes were quick to take back.[[cite:cb10-fenton-newport]] Three years later the castle of Nevern, by then held by Rhys’s son Maelgwn, was thrown down.[[cite:ch3-brut-1194]]",
        "## A New Castle by the Sands",
        "With Nevern lost, the lords of Cemais needed a new home. The sources do not quite agree on the year. Cadw dates the founding of Newport Castle to 1191, after the loss of Nevern; Lloyd wrote that Trefdraeth had taken the place of Nevern as the seat of the lords of Cemais since 1195; and Dyfed Archaeological Trust says that after the Lord Rhys died in 1197 William fitz Martin won back Cemais and, rather than fortify Nevern again, founded a new castle and town at Newport.[[cite:cb10-cadw-lb-newport,cb10-lloyd-cemais,g03-heneb-newport]] Coflein gives the FitzMartins as lords of Cemais from about 1197.[[cite:g03-coflein-newport-town]]",
        "Fenton told it another way. He believed that the lords had lived at Nevern only for a time, often disturbed by the princes, and that it was after William fitz Martin married the daughter of the Lord Rhys, and to honour that alliance, that the castle of Newport was built and the new borough made.[[cite:cb10-fenton-newport]] Whichever story is closest to the truth, all agree that a Welsh princess stood at the beginning of the new castle and its town.",
        "The site was well chosen. The knoll rises sharply at the top of the main street, and from it the lords could look out over the whole of Newport bay to the headlands of Dinas and Ceibwr. Lewis saw that the ruins suggested ‘a seat of baronial magnificence rather than ... a fortress’, though built to serve as both, with strength joined to elegance.[[cite:cb10-lewis-newport-castle]]",
        "## The Borough of Trefdraeth",
        "Beneath the castle William fitz Martin laid out a new town. He gave its people a charter, with a mayor and burgesses, lands, a weekly market and many freedoms, and his son Nicholas confirmed it, adding that the burgesses ‘ought to have a bailiff and common council’.[[cite:f15a-lewis-newport]] Dyfed Archaeological Trust dates Nicholas’s charter to about 1241.[[cite:g03-heneb-newport]]",
        "Fenton read the old grants closely. William gave his 280 burgesses most of the lands around the town, four and a half acres to each burgage, with pasture in his park for four thousand sheep and many cattle and horses, fuel for the poor, a fishery in the river from the Clydach to the sea, and rights in his woods.[[cite:cb10-fenton-newport]] The town was planned with streets crossing at right angles, and Fenton thought it must have been a considerable place from the first.[[cite:cb10-fenton-newport]]",
        "The barony was a little kingdom of its own. Its lords were summoned to parliament, their castle of Newport was the ‘caput baroniae’, the head of the barony, and they had a jail within the castle precinct and a gallows between the end of the town and Capel Dewi.[[cite:cb10-fenton-newport]] The lordship stood quite apart from the earldom of Pembroke. Its lord held his courts in Newport Castle and issued writs in his own name, and so it went on until the time of Henry VIII.[[cite:f15a-lewis-newport]]",
        "## Llywelyn ab Iorwerth, 1215",
        "The new castle was not left in peace for long. In December 1215, when Llywelyn ab Iorwerth led the princes of Wales through the south, Carmarthen fell to him in five days, and then the castles of Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and Newport.[[cite:cb10-lloyd-cemais]] Brut y Tywysogion tells how ‘the men of Cemaes did homage to Llywelyn, son of Iorwerth, and the castle of Trevdraeth was delivered to him which, by general consent, was shattered’.[[cite:ch3-brut-1215]]",
        "The chronicler wrote with pride that the Welsh went home rejoicing, while the French, ‘driven out of all their holds, wandered hither and thither like birds’.[[cite:cb10-lloyd-cemais]] The next year, at the council of Aberdyfi, Llywelyn shared the lands of the south among the princes of Deheubarth, and Maelgwn ap Rhys received the cantrefs of Cantref Gwarthaf, Cemais and Emlyn.[[cite:ch3-brut-1216]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "But the FitzMartins came back. By the middle of the 1240s Cemais had been recovered for the English Crown by Nicholas fitz Martin, and the castle on the knoll rose again.[[cite:cb10-lloyd-cemais,g03-coflein-newport-town]]",
        "## The Princes Return, 1257",
        "In 1257 the whole of Wales seemed to rise behind Llywelyn ap Gruffudd. That summer the royal army was destroyed at Cymerau in the Tywi valley, and the Welsh stormed Laugharne, Llansteffan and Narberth. At midsummer Llywelyn came south to lead the war himself.[[cite:b3g-lloyd-1257]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
        "Brut y Tywysogion tells what happened next: ‘Llywelyn, son of Gruffudd, subdued Cemaes. And after that ... Maredudd, son of Rhys was reconciled to Rhys Mechyll the Little, his nephew. And jointly from thence they attacked Trevdraeth, and demolished the castle.’ From Newport they went on to burn Rhos up to the walls of Haverfordwest, and then into Glamorgan.[[cite:ch3-brut-1257,b3g-lloyd-1257]] Twice in one century the Cymry had thrown the castle down, and twice it had been quickly built up again.[[cite:g03-coflein-newport-town]]",
        "-> battle-newport-castle-broken.html | Newport castle broken, 1257",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Castle of the Later Lords",
        "Most of what stands today belongs to the time after these wars. Cadw thinks the greater part of the castle dates from the sixth lord, William fitz Martin, who lived from 1257 to 1324 and inherited the barony in 1282, the year of the fall of Llywelyn ap Gruffudd.[[cite:cb10-cadw-lb-newport]]",
        "His castle was a ring of towers round a court. On the north-east side stood the gatehouse, with a round tower on each side of the gate passage. On the north-west rose the Hunters’ Tower, still partly standing to its full height; on the south-west the Kitchen Tower, now almost gone; and to the north-east the Great Tower, whose ground floor survives with a fine pointed doorway onto an open court. North of the Great Tower is the basement of a large building, perhaps a chapel, with a vaulted undercroft of four cells resting on a single eight-sided pillar.[[cite:cb10-cadw-lb-newport]]",
        "The castle had a moat, and in Lewis’s time people had found a secret passage running from its dungeons down to the town, flagged at the bottom and walled and roofed with smooth stones.[[cite:cb10-lewis-newport-castle]] Its fields lay all around. The farm of Bury, on a wooded hill across the river, was in old times the chief grange of the castle, the best and most fruitful land within sight of its walls.[[cite:cb10-fenton-newport]]",
        "## Owain Glyndŵr and the Long Ruin",
        "The last war the castle saw was the rising of Owain Glyndŵr. Cadw records that it was damaged about 1405 and rebuilt after.[[cite:cb10-cadw-lb-newport]] But Fenton wrote that once Glyndŵr’s rising was over the castle was no longer needed and was far too costly to keep up, and the lords of Cemais made their home instead at Henllys, near Nevern.[[cite:cb10-fenton-newport]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "From 1326 to 1543 the barony belonged to the Lords Audley, who seldom came to Cemais.[[cite:cb10-cadw-lb-newport]] In 1543 it was bought from John Tuchet, Lord Audley, by the lawyer William Owen, who became lord of Cemais. By then, as Cadw quotes, the castle had been ‘in utter ruin for a long time’.[[cite:d3b-owen-dwb,cb10-cadw-lb-newport]]",
        "## George Owen of Henllys",
        "William Owen’s son, George Owen, born at Henllys about 1552, became the most influential squire of north Pembrokeshire and one of the great antiquaries of Wales. He was twice sheriff of the county, deputy vice-admiral for Pembroke and Cardigan, a friend and helper of William Camden, and a patron who kept open house for the bards.[[cite:d3b-owen-dwb,f10b-dwb-gowen]] In 1603 he wrote The Description of Penbrokshire, one of the finest accounts of any Welsh county.[[cite:te2711b-owen-cnapan]]",
        "In it he described the game of cnapan, ‘both rare to heare, troblesome to discribe, and painefull to practise’, played between whole parishes. One of its great days was Shrove Tuesday at the Bury lands between the parishes of Nevern and Newport, below the old castle, and at the greatest matches two thousand men on foot might take part, besides horsemen.[[cite:te2711b-owen-cnapan]]",
        "## Wool, Sickness and the Sea",
        "Under its lords the town grew rich on wool. About the beginning of the sixteenth century Newport was very populous and carried on a large woollen trade.[[cite:f15a-lewis-newport,cb10-fenton-newport]] Then a great sickness struck, probably the sweating sickness, Fenton thought, and so many died that the market was given up and moved to Fishguard, which had escaped the plague.[[cite:cb10-fenton-newport]]",
        "Newport lived on by the sea. From the sixteenth century its little port sent out cloth and wool, and when the river mouth silted up a new quay was made at the Parrog, with shipbuilding, storehouses and limekilns; in 1884 no fewer than 97 vessels called there.[[cite:g03-heneb-newport]] Under the town a medieval pottery kiln has been found, the only one left whole in Britain, and the ten thousand pieces of pottery found with it show that it may have fired as many as 1,200 pots at a time.[[cite:g03-bbc-kiln-2017,g03-bbc-kiln-2018]]",
        "## Sir Thomas Lloyd’s House",
        "In the nineteenth century the lordship of Cemais came to the Lloyds of Bronwydd, and in Lewis’s day Thomas Lloyd of Bronwydd was lord of the manor.[[cite:f15a-lewis-newport]] One of the two round towers of the gatehouse had fallen early in the century.[[cite:cb10-lewis-newport-castle,cb10-cadw-lb-newport]] Then, in 1859, Sir Thomas Lloyd, the twenty-fifth lord of Cemais, made the gatehouse into a house for himself, as part of his revival of the old customs of the barony.[[cite:cb10-cadw-lb-newport]]",
        "The house is built into the back of the gatehouse. Its front faces south over the old court, while on the north side its windows are cut through the medieval walls. The fallen east tower was rebuilt with a flat front, and the west tower keeps its round shape on a sloping base. Inside, pointed vaults survive on both sides of the old gate passage, and the stair of the house rises from the level of the medieval entrance.[[cite:cb10-cadw-lb-newport]] Cadw lists it at Grade I, as an outstanding survival of Anglo-Norman castle building in west Wales, and the house within as a rare example of nineteenth-century romance.[[cite:cb10-cadw-lb-newport]]",
        "## The Mayor and the Bounds",
        "Through all these changes the town kept the way of government its first charters had given it. In Lewis’s day the mayor was still chosen by the lord of the borough from two burgesses put forward by a jury, and the aldermen were those who had already served as mayor. The bounds of the borough were walked at set times, and the freemen had rights of common on the waste lands around.[[cite:f15a-lewis-newport]]",
        "So the castle that Llywelyn ab Iorwerth shattered in 1215, and that the princes of the south broke open again in 1257, still looks down on a town that chooses its mayor and walks its bounds in the old way, with Carn Ingli behind and the sands of Newport bay before.",
        "## More to Read",
        "-> town-newport-pembrokeshire.html | The town of Newport, Pembrokeshire",
        "-> place-cilgerran-castle.html | Cilgerran Castle, on the Teifi",
        "-> place-newcastle-emlyn-castle.html | Newcastle Emlyn Castle, a castle of the princes",
    ],
    cy=[
        "Saif Castell Trefdraeth ar fryncyn uwchben tref fach Trefdraeth yng ngogledd Sir Benfro, ‘y dref ar y traeth’. O’i flaen mae’r dref yn rhedeg i lawr at aber Nyfer a’r bae llydan rhwng Dinas a Cheibwr, a thu ôl iddo cyfyd uchder creigiog Carn Ingli.[[cite:f15a-lewis-newport,cb10-lewis-newport-castle]] Am dri chan mlynedd hwn oedd pen barwniaeth Cemais, arglwyddiaeth y cynhaliai ei harglwyddi eu llysoedd eu hunain a chyhoeddi gwritiau yn eu henwau eu hunain. Fe’i torrwyd gan Lywelyn ab Iorwerth yn 1215 ac eto gan dywysogion y de yn 1257, fe’i difrodwyd yng ngwrthryfel Owain Glyndŵr, ac yn 1859 aeth ei borthdy yn gartref.[[cite:cb10-cadw-lb-newport,g03-heneb-newport]]",
        "|| Saif | Ar fryncyn ym mhen uchaf tref Trefdraeth, Sir Benfro[[cite:cb10-lewis-newport-castle]]",
        "|| Sefydlwyd | Yn y 1190au, gan William fitz Martin, arglwydd Cemais[[cite:cb10-cadw-lb-newport,cb10-lloyd-cemais]]",
        "|| Torrwyd | Gan Lywelyn ab Iorwerth yn 1215 a chan gynghreiriaid Llywelyn ap Gruffudd yn 1257[[cite:g03-heneb-newport,ch3-brut-1257]]",
        "|| Gwnaed yn dŷ | 1859, i Syr Thomas Lloyd o Fronwydd[[cite:cb10-cadw-lb-newport]]",
        "|| Rhestredig | Gradd I, a heneb gofrestredig[[cite:cb10-cadw-lb-newport]]",
        "## Gwlad Cemais",
        "Roedd Cemais yn un o gantrefi Dyfed, gwlad o fryniau a dyffrynnoedd rhwng Mynyddoedd y Preseli a’r môr. Yn ôl traddodiad Martin o Tours oedd ei harglwydd Normanaidd cyntaf, ond ni chafodd J. E. Lloyd ddim i ddangos i’r ardal gael ei goresgyn yn ei amser ef yn hytrach nag yn amser ei fab, Robert fitz Martin, a’i daliai erbyn tua 1115.[[cite:cb10-lloyd-cemais]] Roedd y mynyddoedd yn torri’r wlad oddi wrth dde Dyfed, a chredai Lloyd nad oedd yn debyg i’r Normaniaid ei dal am byth nes iddynt gipio Ceredigion a gosod esgob Normanaidd yn Nhyddewi.[[cite:cb10-lloyd-cemais]]",
        "Nid yn Nhrefdraeth yr oedd cadarnle cyntaf arglwyddi Cemais ond i fyny’r afon yn Nanhyfer, lle saif gwrthgloddiau mawr o hyd ar y bryn uwchben hen eglwys Sant Brynach.[[cite:cb10-lloyd-cemais,f24b-lewis-nevern]] Sant o’r chweched ganrif oedd Brynach, y dywedir iddo sefydlu’r eglwys ei hun, ac mae’r fynwent yn cadw croes gerfiedig dal dros dair troedfedd ar ddeg o uchder.[[cite:f31b-lewis-nevern,f33c-lewis-nevern]]",
        "-> town-nevern.html | Nanhyfer, sedd gyntaf arglwyddi Cemais",
        "-> person-brynach.html | Sant Brynach",
        "## Yr Arglwydd Rhys a Nanhyfer",
        "Ar ddiwedd y ddeuddegfed ganrif trôi’r de-orllewin i gyd ar un gŵr, yr Arglwydd Rhys, tywysog Deheubarth. Ef oedd piau Ceredigion, y Cantref Mawr, y Cantref Bychan ac Emlyn, ac ymestynnai ei ddylanwad ymhell y tu hwnt iddynt. Barnodd hyd yn oed arglwydd Normanaidd Cemais, William fitz Martin, mai doeth fyddai cymryd merch i Rys yn wraig.[[cite:cb10-lloyd-cemais]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "Yna, yn 1191, trawodd Rhys. Mae Brut y Tywysogion yn cofnodi’n syml: ‘Ac y goresgynnawd yr arglwyd Rys gastell Niuer’.[[cite:ch3-brut-1191]] Galwodd Lloyd Nanhyfer yn ‘brif gastell Cemais’, a rhoddodd Rhys ef i’w fab Gruffudd.[[cite:cb10-lloyd-cemais]] Credai Richard Fenton, hanesydd Sir Benfro, y dylid gweld y weithred ‘mewn goleuni newydd a mwy ffafriol’, gan fod Nanhyfer ers tro yn wobr i dywysogion Dyfed, yn drysor teuluol coron y de yr oedd y tywysogion yn barod iawn i’w adennill.[[cite:cb10-fenton-newport]] Dair blynedd yn ddiweddarach bwriwyd castell Nanhyfer i lawr, ac yntau erbyn hynny yn nwylo Maelgwn fab Rhys.[[cite:ch3-brut-1194]]",
        "## Castell Newydd ger y Traeth",
        "A Nanhyfer wedi’i golli, roedd angen cartref newydd ar arglwyddi Cemais. Nid yw’r ffynonellau’n cytuno’n llwyr ar y flwyddyn. Mae Cadw yn dyddio sefydlu castell Trefdraeth i 1191, wedi colli Nanhyfer; ysgrifennodd Lloyd fod Trefdraeth wedi cymryd lle Nanhyfer yn sedd arglwyddi Cemais er 1195; a dywed Ymddiriedolaeth Archaeolegol Dyfed i William fitz Martin, wedi marw’r Arglwydd Rhys yn 1197, adennill Cemais a sefydlu castell a thref newydd yn Nhrefdraeth yn hytrach nag ailgadarnhau Nanhyfer.[[cite:cb10-cadw-lb-newport,cb10-lloyd-cemais,g03-heneb-newport]] Mae Coflein yn rhoi’r FitzMartiniaid yn arglwyddi Cemais o tua 1197.[[cite:g03-coflein-newport-town]]",
        "Adroddodd Fenton y peth mewn ffordd arall. Credai mai dros dro yn unig y bu’r arglwyddi’n byw yn Nanhyfer, a’r tywysogion yn aml yn tarfu arnynt, ac mai wedi i William fitz Martin briodi merch yr Arglwydd Rhys, ac i anrhydeddu’r gynghrair honno, y codwyd castell Trefdraeth a gwneud y fwrdeistref newydd.[[cite:cb10-fenton-newport]] Pa stori bynnag sydd agosaf at y gwir, mae pawb yn cytuno bod tywysoges o Gymraes yn sefyll wrth ddechrau’r castell newydd a’i dref.",
        "Dewiswyd y safle’n dda. Cyfyd y bryncyn yn serth ym mhen uchaf y brif stryd, ac oddi yno gallai’r arglwyddi edrych dros fae Trefdraeth i gyd at bentiroedd Dinas a Cheibwr. Gwelodd Lewis fod yr adfeilion yn awgrymu ‘plas barwn mawreddog yn hytrach na chaer’, er iddo gael ei godi i wasanaethu’r ddau ddiben, gyda chryfder ynghyd â cheinder.[[cite:cb10-lewis-newport-castle]]",
        "## Bwrdeistref Trefdraeth",
        "O dan y castell gosododd William fitz Martin dref newydd. Rhoddodd siarter i’w phobl, gyda maer a bwrdeisiaid, tiroedd, marchnad wythnosol a llawer o freintiau, a chadarnhaodd ei fab Nicholas hi, gan ychwanegu y ‘dylai’r bwrdeisiaid gael beili a chyngor cyffredin’.[[cite:f15a-lewis-newport]] Mae Ymddiriedolaeth Archaeolegol Dyfed yn dyddio siarter Nicholas i tua 1241.[[cite:g03-heneb-newport]]",
        "Darllenodd Fenton yr hen roddion yn ofalus. Rhoddodd William y rhan fwyaf o’r tiroedd o gwmpas y dref i’w 280 bwrdais, pedair erw a hanner i bob bwrdais, gyda phorfa yn ei barc i bedair mil o ddefaid a llawer o wartheg a cheffylau, tanwydd i’r tlodion, pysgodfa yn yr afon o Glydach i’r môr, a hawliau yn ei goedwigoedd.[[cite:cb10-fenton-newport]] Cynlluniwyd y dref gyda strydoedd yn croesi ar onglau sgwâr, a chredai Fenton ei bod yn lle sylweddol o’r dechrau.[[cite:cb10-fenton-newport]]",
        "Roedd y farwniaeth yn deyrnas fach ar ei phen ei hun. Gelwid ei harglwyddi i’r senedd, castell Trefdraeth oedd y ‘caput baroniae’, pen y farwniaeth, ac roedd ganddynt garchar o fewn ffiniau’r castell a chrocbren rhwng pen y dref a Chapel Dewi.[[cite:cb10-fenton-newport]] Safai’r arglwyddiaeth yn gwbl ar wahân i iarllaeth Penfro. Cynhaliai ei harglwydd ei lysoedd yng nghastell Trefdraeth a chyhoeddi gwritiau yn ei enw ei hun, ac felly y bu hyd amser Harri VIII.[[cite:f15a-lewis-newport]]",
        "## Llywelyn ab Iorwerth, 1215",
        "Ni chafodd y castell newydd lonydd yn hir. Ym mis Rhagfyr 1215, pan arweiniodd Llywelyn ab Iorwerth dywysogion Cymru drwy’r de, syrthiodd Caerfyrddin iddo mewn pum niwrnod, ac yna cestyll Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth a Threfdraeth.[[cite:cb10-lloyd-cemais]] Mae Brut y Tywysogion yn adrodd sut y gwnaeth gwŷr Cemais wrogaeth i Lywelyn ab Iorwerth, ac y rhoddwyd castell Trefdraeth iddo, ‘a hwnnw o gyffredin gyghor a yssigwyt’.[[cite:ch3-brut-1215]]",
        "Ysgrifennodd y croniclydd gyda balchder i’r Cymry fynd adref yn llawen, tra crwydrai’r Ffrancod, ‘wedi’u gyrru o’u holl gadarnleoedd, yma ac acw fel adar’.[[cite:cb10-lloyd-cemais]] Y flwyddyn wedyn, yng nghyngor Aberdyfi, rhannodd Llywelyn diroedd y de rhwng tywysogion Deheubarth, a chafodd Maelgwn ap Rhys gantrefi Cantref Gwarthaf, Cemais ac Emlyn.[[cite:ch3-brut-1216]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "Ond daeth y FitzMartiniaid yn ôl. Erbyn canol y 1240au roedd Nicholas fitz Martin wedi adennill Cemais i Goron Lloegr, a chododd y castell ar y bryncyn eto.[[cite:cb10-lloyd-cemais,g03-coflein-newport-town]]",
        "## Y Tywysogion yn Dychwelyd, 1257",
        "Yn 1257 roedd Cymru gyfan fel petai’n codi y tu ôl i Lywelyn ap Gruffudd. Yr haf hwnnw dinistriwyd y fyddin frenhinol yng Nghymerau yn nyffryn Tywi, a chipiodd y Cymry Dalacharn, Llansteffan ac Arberth. Ganol haf daeth Llywelyn i’r de i arwain y rhyfel ei hun.[[cite:b3g-lloyd-1257]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
        "Mae Brut y Tywysogion yn adrodd beth a ddigwyddodd nesaf: goresgynnodd Llywelyn ap Gruffudd Gemais, a chymododd Maredudd ap Rhys â’i nai Rhys Fychan, ‘ac odyno yngyfun y kyrchassant Drefdraeth, ac y briwassant y castell’. O Drefdraeth aethant ymlaen i losgi Rhos hyd at furiau Hwlffordd, ac yna i Forgannwg.[[cite:ch3-brut-1257,b3g-lloyd-1257]] Ddwywaith mewn un ganrif roedd y Cymry wedi bwrw’r castell i lawr, a dwywaith fe’i codwyd yn gyflym eto.[[cite:g03-coflein-newport-town]]",
        "-> battle-newport-castle-broken.html | Torri castell Trefdraeth, 1257",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Castell yr Arglwyddi Diweddarach",
        "Perthyn y rhan fwyaf o’r hyn sy’n sefyll heddiw i’r cyfnod wedi’r rhyfeloedd hyn. Cred Cadw fod y rhan helaethaf o’r castell yn dyddio o amser y chweched arglwydd, William fitz Martin, a fu fyw o 1257 i 1324 ac a etifeddodd y farwniaeth yn 1282, blwyddyn cwymp Llywelyn ap Gruffudd.[[cite:cb10-cadw-lb-newport]]",
        "Cylch o dyrau o gwmpas llys oedd ei gastell ef. Ar yr ochr ogledd-ddwyreiniol safai’r porthdy, gyda thŵr crwn bob ochr i’r fynedfa. Yn y gogledd-orllewin codai Tŵr yr Helwyr, sy’n dal i sefyll yn rhannol i’w lawn uchder; yn y de-orllewin Tŵr y Gegin, sydd bron wedi diflannu; ac i’r gogledd-ddwyrain y Tŵr Mawr, y mae ei lawr isaf wedi goroesi gyda drws pigfain cain yn agor ar lys agored. I’r gogledd o’r Tŵr Mawr mae seler adeilad mawr, capel efallai, gyda chladdgell o bedair cell yn gorffwys ar un piler wythochrog.[[cite:cb10-cadw-lb-newport]]",
        "Roedd ffos o gwmpas y castell, ac yn amser Lewis roedd pobl wedi cael twnnel cudd yn rhedeg o’i ddwnsiynau i lawr i’r dref, â llawr o lechi a muriau a tho o gerrig llyfn.[[cite:cb10-lewis-newport-castle]] Roedd ei gaeau o’i gwmpas ym mhob man. Fferm y Bury, ar fryn coediog dros yr afon, oedd prif fferm y castell gynt, y tir gorau a mwyaf ffrwythlon o fewn golwg i’w furiau.[[cite:cb10-fenton-newport]]",
        "## Owain Glyndŵr a’r Adfail Hir",
        "Y rhyfel olaf a welodd y castell oedd gwrthryfel Owain Glyndŵr. Mae Cadw yn cofnodi iddo gael ei ddifrodi tua 1405 a’i ailgodi wedyn.[[cite:cb10-cadw-lb-newport]] Ond ysgrifennodd Fenton, wedi i wrthryfel Glyndŵr ddod i ben, nad oedd angen y castell mwyach a’i fod yn llawer rhy gostus i’w gynnal, a gwnaeth arglwyddi Cemais eu cartref yn Henllys, ger Nanhyfer, yn lle hynny.[[cite:cb10-fenton-newport]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "O 1326 i 1543 roedd y farwniaeth yn eiddo i’r Arglwyddi Audley, nad oeddent yn dod i Gemais ond anaml.[[cite:cb10-cadw-lb-newport]] Yn 1543 prynwyd hi oddi wrth John Tuchet, Arglwydd Audley, gan y cyfreithiwr William Owen, a ddaeth yn arglwydd Cemais. Erbyn hynny, fel y dyfynna Cadw, roedd y castell ‘yn adfail llwyr ers amser maith’.[[cite:d3b-owen-dwb,cb10-cadw-lb-newport]]",
        "## George Owen o Henllys",
        "Daeth mab William Owen, George Owen, a aned yn Henllys tua 1552, yn yswain mwyaf dylanwadol gogledd Sir Benfro ac yn un o hynafiaethwyr mawr Cymru. Bu ddwywaith yn siryf y sir, yn ddirprwy is-lyngesydd dros Benfro ac Aberteifi, yn gyfaill ac yn gynorthwywr i William Camden, ac yn noddwr a gadwai dŷ agored i’r beirdd.[[cite:d3b-owen-dwb,f10b-dwb-gowen]] Yn 1603 ysgrifennodd The Description of Penbrokshire, un o’r disgrifiadau gorau o unrhyw sir yng Nghymru.[[cite:te2711b-owen-cnapan]]",
        "Ynddo disgrifiodd gêm y cnapan, ‘both rare to heare, troblesome to discribe, and painefull to practise’, a chwaraeid rhwng plwyfi cyfan. Un o’i diwrnodau mawr oedd Dydd Mawrth Ynyd ar diroedd y Bury rhwng plwyfi Nanhyfer a Threfdraeth, o dan yr hen gastell, ac yn y gemau mwyaf gallai dwy fil o wŷr traed gymryd rhan, heblaw’r marchogion.[[cite:te2711b-owen-cnapan]]",
        "## Gwlân, Haint a’r Môr",
        "Dan ei harglwyddi tyfodd y dref yn gyfoethog ar wlân. Tua dechrau’r unfed ganrif ar bymtheg roedd Trefdraeth yn llawn pobl ac yn cynnal masnach wlân fawr.[[cite:f15a-lewis-newport,cb10-fenton-newport]] Yna trawodd haint mawr, y chwysglwyf yn ôl pob tebyg, meddai Fenton, a bu farw cynifer nes rhoi’r gorau i’r farchnad a’i symud i Abergwaun, a oedd wedi dianc rhag y pla.[[cite:cb10-fenton-newport]]",
        "Bu Trefdraeth fyw ar y môr. O’r unfed ganrif ar bymtheg allforiai ei phorthladd bach frethyn a gwlân, a phan lenwodd aber yr afon â thywod gwnaed cei newydd ar y Parrog, gydag adeiladu llongau, stordai ac odynau calch; yn 1884 galwodd dim llai na 97 o longau yno.[[cite:g03-heneb-newport]] O dan y dref cafwyd odyn grochenwaith ganoloesol, yr unig un sydd wedi goroesi’n gyfan ym Mhrydain, ac mae’r deng mil o ddarnau o grochenwaith a gafwyd gyda hi yn dangos y gallai fod wedi tanio cymaint â 1,200 o lestri ar y tro.[[cite:g03-bbc-kiln-2017,g03-bbc-kiln-2018]]",
        "## Tŷ Syr Thomas Lloyd",
        "Yn y bedwaredd ganrif ar bymtheg daeth arglwyddiaeth Cemais i deulu Lloyd o Fronwydd, ac yn nyddiau Lewis Thomas Lloyd o Fronwydd oedd arglwydd y faenor.[[cite:f15a-lewis-newport]] Roedd un o ddau dŵr crwn y porthdy wedi cwympo’n gynnar yn y ganrif.[[cite:cb10-lewis-newport-castle,cb10-cadw-lb-newport]] Yna, yn 1859, gwnaeth Syr Thomas Lloyd, pumed arglwydd ar hugain Cemais, y porthdy yn dŷ iddo’i hun, yn rhan o’i adfywiad o hen arferion y farwniaeth.[[cite:cb10-cadw-lb-newport]]",
        "Mae’r tŷ wedi’i godi i mewn i gefn y porthdy. Mae ei ffrynt yn wynebu’r de dros yr hen lys, ac ar yr ochr ogleddol mae ei ffenestri wedi’u torri drwy’r muriau canoloesol. Ailgodwyd y tŵr dwyreiniol a gwympodd â ffrynt gwastad, ac mae’r tŵr gorllewinol yn cadw ei siâp crwn ar sylfaen oleddf. Y tu mewn mae claddgelloedd pigfain wedi goroesi bob ochr i’r hen fynedfa, ac mae grisiau’r tŷ yn codi o lefel y porth canoloesol.[[cite:cb10-cadw-lb-newport]] Mae Cadw yn ei restru’n Radd I, fel enghraifft ragorol o adeiladu cestyll Eingl-Normanaidd yng ngorllewin Cymru, a’r tŷ oddi mewn fel enghraifft brin o ramant y bedwaredd ganrif ar bymtheg.[[cite:cb10-cadw-lb-newport]]",
        "## Y Maer a’r Terfynau",
        "Drwy’r holl newidiadau hyn cadwodd y dref y drefn lywodraeth a roddodd ei siarteri cyntaf iddi. Yn nyddiau Lewis dewisid y maer o hyd gan arglwydd y fwrdeistref o ddau fwrdais a gyflwynid gan reithgor, a’r henaduriaid oedd y rhai a fu eisoes yn feiri. Cerddid terfynau’r fwrdeistref ar adegau penodol, ac roedd gan y rhyddfreinwyr hawliau comin ar y tiroedd diffaith o gwmpas.[[cite:f15a-lewis-newport]]",
        "Felly mae’r castell a chwalodd Llywelyn ab Iorwerth yn 1215, ac a dorrodd tywysogion y de ar agor eto yn 1257, yn dal i edrych i lawr ar dref sy’n dewis ei maer ac yn cerdded ei therfynau yn yr hen ffordd, gyda Charn Ingli y tu ôl a thraethau bae Trefdraeth o’i blaen.",
        "## Rhagor i’w Ddarllen",
        "-> town-newport-pembrokeshire.html | Tref Trefdraeth, Sir Benfro",
        "-> place-cilgerran-castle.html | Castell Cilgerran, ar Deifi",
        "-> place-newcastle-emlyn-castle.html | Castell Newydd Emlyn, castell y tywysogion",
    ],
)


# ============================================================ Penrhyn
LONG["penrhyn"] = dict(
    en=[
        "Penrhyn Castle stands on a hill at Llandygai, just outside Bangor, looking out over the Menai Strait to Anglesey and up the Ogwen valley to the slate quarry that paid for it. It looks like a great Norman fortress, with a keep 124 feet high, but it was built between 1820 and 1837 by the architect Thomas Hopper for George Hay Dawkins-Pennant.[[cite:g72-cadw-penrhyn,cb10-cadw-penrhyn]] Beneath it lies a far older story: a house of the descendants of Ednyfed Fychan, steward of Llywelyn the Great, a sea captain who sailed against the Armada, an archbishop who bought back the home of his fathers, and the quarrymen of Bethesda, whose stand of 1900 to 1903 is one of the proudest chapters in the history of Welsh labour.[[cite:g76-dwb-ednyfed,cb10-pennant-penrhyn,tb10-dwb-jwilliams,g12-pcw-lockout]]",
        "|| Stands | In Penrhyn Park, Llandygai, near Bangor[[cite:cb10-cadw-penrhyn]]",
        "|| Built | 1820–1837, by Thomas Hopper for George Hay Dawkins-Pennant[[cite:g76-cadw-penrhyncastle]]",
        "|| Older house | A medieval manor house, given a licence to be fortified in the 15th century[[cite:cb10-cadw-penrhyn,lp-penrhyn-coflein]]",
        "|| Listed | Grade I[[cite:cb10-cadw-penrhyn]]",
        "|| National Trust | Since 1951[[cite:g76-cadw-penrhyncastle]]",
        "## A Place of the Old Kings",
        "When Thomas Pennant came to Penrhyn on his tours in the 1770s, he found ‘an antient house, once beautifully embosomed with venerable oaks’, on a hill near the sea. He recorded that it was said to stand on the site of a palace of Rhodri Molwynog, king of Gwynedd, who began his reign in AD 720, and that it was levelled to the ground in AD 987 by Maredudd ab Owain when he invaded the north.[[cite:cb10-pennant-penrhyn]] In the time of Llywelyn the Great, Pennant wrote, Penrhyn was given with the whole hundred of Llechwedd Uchaf to Iarddur ap Trahaearn, a man of rank of that age.[[cite:cb10-pennant-penrhyn]]",
        "The ground around is older still. On the level land between the rivers Cegin and Ogwen, digging in 1966 and 1967 found two henges of the New Stone Age and a cursus that seems to line up on Llandygai church, and within the larger henge a later settlement centred on the largest roundhouse known in Wales.[[cite:g40-coflein-llandygai]]",
        "-> event-the-henges-of-llandygai.html | The henges of Llandygai",
        "## The Line of Ednyfed Fychan",
        "The estate that the National Trust cares for today grew from the lands of a great family of medieval Gwynedd. Ednyfed Fychan, who died in 1246, was steward of Gwynedd to Llywelyn the Great, and the lands of his descendants held the heart of the later Penrhyn estate.[[cite:g76-dwb-ednyfed]] Pennant tells how an heiress of Iarddur’s line, who had Penrhyn as her share, brought it in marriage to Gruffudd ap Heilyn, of the line of Ednyfed Fychan.[[cite:cb10-pennant-penrhyn]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, steward of Llywelyn the Great",
        "The true founder of the family’s fortune was Gwilym ap Gruffudd, who lived from about 1370 to 1431. He seems to have come into Penrhyn itself through his first wife, Morfydd, daughter of Goronwy ap Tudur of Penmynydd, of the family from which the Tudors sprang.[[cite:g76-dwb-ednyfed]] Slate was already being dug on his lands. The Penrhyn quarry is mentioned in the thirteenth century, and in 1413 and 1450 the tenants of Gwilym ap Gruffudd and of his son, Wiliam Fychan, were paid for quarrying there.[[cite:g81-guto-cilgwyn]]",
        "## Gwilym ap Gruffudd’s House",
        "Gwilym built a new house at Penrhyn. Pennant wrote that it was rebuilt in the reign of Henry VI by Gwilym ap Gruffudd, and that the arms of his wife’s family, the Stanleys, could be seen in the hall windows until 1764.[[cite:cb10-pennant-penrhyn]] Coflein records that the house was given a royal licence in 1438 to be crenellated and to have a fortified tower, while Cadw places the licence between 1410 and 1431; either way, Penrhyn became a strong house of the fifteenth century. It was praised in a poem by Rhys Goch Eryri.[[cite:lp-penrhyn-coflein,cb10-cadw-penrhyn]]",
        "Pennant saw what was left of it. The buildings stood round a court, with a gateway, a chapel, a tower and a vast hall, and ruins showed that it had once been larger still. The initials R. G. and the date 1575 showed that Sir Rhys Gruffydd had repaired it in that year.[[cite:cb10-pennant-penrhyn]] Parts of that house still live inside the castle: its great hall became the drawing room, and a spiral stair from the medieval house still turns at the door of the Ebony Room.[[cite:cb10-cadw-penrhyn,lp-penrhyn-coflein]]",
        "Gwilym’s son, Wiliam Fychan, rose high in the king’s service and became chamberlain of North Wales. Pennant noted how harsh the laws against the Welsh still were in his day: Wiliam was made a denizen of England only on condition that he should not marry a Welshwoman.[[cite:cb10-pennant-penrhyn]]",
        "## Piers Gruffydd and the Armada",
        "The most daring of the old lords of Penrhyn was Piers Gruffydd. In the reign of Elizabeth he sailed from Beaumaris on 20 April 1588 and reached Plymouth on 4 May, where Sir Francis Drake received him with honour, and he shared in the defeat of the Spanish Armada. Afterwards he sailed with Drake and Sir Walter Raleigh against the Spaniards in the West Indies.[[cite:cb10-pennant-penrhyn]] It was said that he built or repaired his ships in Aber Cegid, below the house.[[cite:cb10-pennant-penrhyn]]",
        "When peace came under James I and Piers went on fighting the Spaniards, he was called to account and so harassed that he had to mortgage his estate. It was bought up in 1616 and sold again in 1622.[[cite:cb10-pennant-penrhyn]] Pennant himself drank from Piers Gruffydd’s drinking horn, the last old treasure of the house, a great ox horn mounted in carved silver with a silver chain, bearing the initials of Piers and of his father and mother, Rhys and Catherine.[[cite:cb10-pennant-penrhyn]]",
        "## The Archbishop Who Bought Back Penrhyn",
        "The buyer in 1622 was a son of the old line. John Williams was born at Conwy on 22 March 1582, descended on his father’s side from the houses of Cochwillan and Penrhyn and on his mother’s from the Wynns of Gwydir. A sermon before King James in 1611 won him the king’s favour; he became dean of Westminster in 1620, lord keeper of the great seal and bishop of Lincoln in 1621, and archbishop of York in 1641.[[cite:tb10-dwb-jwilliams]] In his years of good fortune he bought back Penrhyn, the house of his forefathers.[[cite:tb10-dwb-jwilliams,cb10-pennant-penrhyn]]",
        "When the Civil War came he went home to Wales. The king gave him the charge of North Wales and of Conwy castle, and Pennant wrote that ‘he began with fortifying his house at Penrhyn’ before repairing Conwy at his own cost.[[cite:cb10-pennant-williams,tb10-dwb-jwilliams]] He died on 25 March 1650 at Gloddaeth and was buried in Llandygai church, close to Penrhyn, where his rusted helmet and spurs still hang beside his monument.[[cite:tb10-dwb-jwilliams,cw-dwb-williams]]",
        "-> person-john-williams-archbishop.html | John Williams, archbishop of York",
        "The archbishop left Penrhyn to Griffith Williams, the son of his eldest brother, who was made a baronet in 1661. Sir Robert Williams was the last of the family to live there, and his estate was shared among his three daughters. In the end one half was bought by John Pennant, and his son Richard Pennant held the whole through his marriage with Anne Susannah, heiress of General Warburton.[[cite:cb10-pennant-penrhyn]]",
        "## Richard Pennant and the Slate",
        "Richard Pennant’s parents had both inherited plantations in Jamaica, and money from their sugar and rum went into the slate of Penrhyn. He became Baron Penrhyn in 1783.[[cite:g49-bbc-pennant]] Large-scale quarrying began in 1770, and from 1782 the first Lord Penrhyn put money into the quarry until it became the largest and most productive slate quarry in the world.[[cite:g34-coflein-penrhyn,g13-coflein-penrhyn]] The quarry’s system of benched galleries, cut in great steps up the mountain at the end of the eighteenth century, is now used in quarries all over the world.[[cite:g34-coflein-penrhyn]]",
        "-> person-richard-pennant.html | Richard Pennant, Lord Penrhyn",
        "-> place-penrhyn-quarry.html | The Penrhyn slate quarry",
        "Pennant saw the change with his own eyes. When Lord Penrhyn first came to the estate, not a thousand tons of slate were sent out, and the roads were little better than bad horse paths. By 1792 more than twelve thousand tons a year went down to the sea, carried in over a hundred carts to the port at Aber Cegid, and on to Liverpool, Hull, Ireland, Flanders and the West Indies.[[cite:cb10-pennant-penrhyn]] By 1790 Lord Penrhyn had made a harbour there, Port Penrhyn.[[cite:g49-bbc-pennant]] It even had a factory of writing slates for schoolchildren, which made 130,000 in a year.[[cite:cb10-pennant-penrhyn]]",
        "A tramway was opened to the port in 1798 and became the Penrhyn Railway in 1801, carrying slate from Bethesda to the wharf until July 1962; parts of its route are now the Lôn Las Ogwen cycle path.[[cite:g76-dp-pqr2017]] On the quay worked John Jones, Ioan Bryngwyn Bach, a slate loader from 1848, who made two telescopes for himself, owned twenty-six dictionaries and read the Scriptures in Welsh, English, Greek and Hebrew at his breakfast table.[[cite:pi-jjser-dwb]]",
        "## Wyatt’s Gothic House",
        "Richard Pennant also rebuilt the old house. In about 1782 the architect Samuel Wyatt made it into a castellated Gothic mansion, faced with yellow mathematical tiles, keeping the vaulted undercroft, the tower with its spiral stair and the great hall.[[cite:cb10-cadw-penrhyn,lp-penrhyn-coflein]] Wyatt also designed the quarrymen’s cottages around the estate and the lodge at Ogwen Bank, where Lord Penrhyn brought his friends to see the quarries.[[cite:cb10-pennant-penrhyn]]",
        "## Hopper’s Castle",
        "Richard Pennant had no children, and his estates passed to a cousin’s son, George Hay Dawkins-Pennant.[[cite:g49-bbc-pennant]] It was he who swept the Gothic house away. Between 1820 and 1837 Thomas Hopper built in its place a vast castle in the Norman style, which Cadw calls Hopper’s masterpiece.[[cite:cb10-cadw-penrhyn,g76-cadw-penrhyncastle]] It was sited so that it could be seen from the quarries and from most of the estate around.[[cite:cb10-cadw-penrhyn]]",
        "The scale is hard to take in. The castle is about two hundred yards long, and its seventy roofs cover more than an acre. The great keep, 124 feet high and modelled on Hedingham Castle in Essex, held the family’s rooms on four floors. The walls are of local rubble lined with brick, faced all over in finely tooled Anglesey limestone.[[cite:g72-cadw-penrhyn,cb10-cadw-penrhyn]] The full cost is not known, but Cadw says it cannot have been less than the £123,000 claimed in 1839.[[cite:g72-cadw-penrhyn]]",
        "Unlike many castles of its age, Penrhyn really looks as if it could stand a siege. Cadw notes that it is safe from the famous jibe of the architect Pugin in 1841 at the sham castles of his day: ‘Who would hammer against nailed portals, when he could kick his way through the greenhouse?’[[cite:cb10-cadw-penrhyn]]",
        "## Inside the Castle",
        "Visitors enter by a narrow gallery like a cloister, made to heighten the surprise of the Grand Hall beyond. The hall is shaped like the transept of a Norman cathedral, with clustered columns and stained glass of the signs of the zodiac and the months of the year by Thomas Willement, finished in 1835.[[cite:cb10-cadw-penrhyn,g72-cadw-penrhyn]] The library has the air of a London club, with carved bosses and glass telling the ancestry of the Dawkins and Pennant families, and four fireplaces of polished Anglesey ‘marble’.[[cite:cb10-cadw-penrhyn]]",
        "The drawing room, which was the great hall of the old house, has a lighter touch, with two thousand gilt Maltese crosses on its vaulted ceiling. The Grand Staircase, carved in two contrasting stones, took ten years to finish, and beside it Hopper built a second stair so that the family and their guests should never meet the servants on the same steps. The dining room ceiling copies carvings from the Romanesque church at Kilpeck in Herefordshire.[[cite:cb10-cadw-penrhyn,g72-cadw-penrhyn]]",
        "Slate is everywhere. A great bed of slate was made for the castle, and Queen Victoria and Prince Albert stayed here in 1859; its room has a fireplace of red Mona marble. The kitchen range is flanked by tall slabs of Penrhyn slate, and the horses stood in stalls divided by slate.[[cite:lp-penrhyn-coflein,cb10-cadw-penrhyn]] The chapel keeps tiles probably taken from the old medieval chapel, and glass by David Evans of about 1833.[[cite:cb10-cadw-penrhyn]]",
        "## The Quarrymen of Bethesda",
        "Up the Ogwen valley, at the gates of the quarry, the quarrymen built a town of their own and named it after their chapel, Bethesda, built in about 1820 to 1823.[[cite:tb10-cadw-bethesda]] By 1898 the quarry employed 2,809 men.[[cite:g13-coflein-penrhyn]] In 1874 W. J. Parry of Bethesda helped to found the North Wales Quarrymen’s Union and became its first secretary.[[cite:tb10-dwb-wjparry]]",
        "-> town-bethesda.html | Bethesda",
        "-> person-w-j-parry.html | W. J. Parry, the quarrymen’s champion",
        "On 22 November 1900 some 2,800 men walked out of the quarry, and the dispute that followed lasted three years, the longest in the industrial history of Britain. At its heart was the men’s right to an effective union.[[cite:g12-pcw-lockout,g12-coflein-penrhyn]] Homes all over Bethesda put a card in the window: Nid oes bradwr yn y tŷ hwn, there is no traitor in this house. Most of the cards stayed in the windows for over two years.[[cite:pd-pcw-card]]",
        "The quarrymen carried their cause across Britain in song. Their choirs travelled to Brighton, to Mountsorrel and to London to raise money for the Penrhyn Lock-Out Fund, and concerts were held for them far and wide.[[cite:tb10-bangor-choir1,tb10-pcw-concert]] From the chapel in Bethesda to the concert halls of England, the men of the Ogwen valley showed what a Cymraeg-speaking community could do when it stood together.",
        "-> event-the-penrhyn-lockout.html | The Penrhyn lockout",
        "-> story-penrhyn-dispute.html | Slate, solidarity and survival",
        "## Llandygai Church",
        "Near the castle gates stands the church of St Tegai at Llandygai. It was much restored in 1853 at the cost of the first Baron Penrhyn, and it holds the memorial of Archbishop John Williams and Richard Westmacott’s monument of 1821 to Richard Pennant.[[cite:g40-cadw-llandygai-church]]",
        "## The Railway Museum",
        "The castle has had its own railway museum. By 1963, when the whole Penrhyn quarry railway was about to close, the quarry engine Charles had gone there, and in 1969 it was joined by Fire Queen, built in 1848 as one of the first engines of the Padarn Railway at Llanberis.[[cite:g76-irs-1963,g16-irr-firequeen]]",
        "## Penrhyn Today",
        "Since 1951 the castle has belonged to the National Trust, together with more than 40,000 acres of the family estates around Ysbyty Ifan and the Ogwen valley.[[cite:g72-cadw-penrhyn]] Inside is one of the finest collections of paintings in Wales, and the Trust tells the stories of the quarry and the plantations as well as of the family.[[cite:lp-penrhyn-coflein,pl-nt-penrhyn]] From its towers a visitor can still see what Hopper meant them to see: the sea, the mountains, and the great steps of the quarry where the wealth of Penrhyn was won by the men of Bethesda.[[cite:cb10-cadw-penrhyn,g34-coflein-penrhyn]]",
        "## More to Read",
        "-> person-george-douglas-pennant.html | George Douglas-Pennant, Lord Penrhyn",
        "-> person-thomas-pennant.html | Thomas Pennant, who described the old house",
        "-> place-bangor.html | Bangor",
    ],
    cy=[
        "Saif Castell Penrhyn ar fryn yn Llandygái, ychydig y tu allan i Fangor, yn edrych dros y Fenai i Fôn ac i fyny dyffryn Ogwen at y chwarel lechi a dalodd amdano. Mae’n edrych fel caer Normanaidd fawr, gyda gorthwr 124 troedfedd o uchder, ond fe’i codwyd rhwng 1820 ac 1837 gan y pensaer Thomas Hopper i George Hay Dawkins-Pennant.[[cite:g72-cadw-penrhyn,cb10-cadw-penrhyn]] Odano mae stori llawer hŷn: tŷ disgynyddion Ednyfed Fychan, distain Llywelyn Fawr, capten llong a hwyliodd yn erbyn yr Armada, archesgob a brynodd gartref ei dadau’n ôl, a chwarelwyr Bethesda, y mae eu safiad o 1900 i 1903 yn un o benodau balchaf hanes llafur Cymru.[[cite:g76-dwb-ednyfed,cb10-pennant-penrhyn,tb10-dwb-jwilliams,g12-pcw-lockout]]",
        "|| Saif | Ym Mharc Penrhyn, Llandygái, ger Bangor[[cite:cb10-cadw-penrhyn]]",
        "|| Codwyd | 1820–1837, gan Thomas Hopper i George Hay Dawkins-Pennant[[cite:g76-cadw-penrhyncastle]]",
        "|| Hen dŷ | Plasty canoloesol a gafodd drwydded i’w gadarnhau yn y 15fed ganrif[[cite:cb10-cadw-penrhyn,lp-penrhyn-coflein]]",
        "|| Rhestredig | Gradd I[[cite:cb10-cadw-penrhyn]]",
        "|| Yr Ymddiriedolaeth Genedlaethol | Er 1951[[cite:g76-cadw-penrhyncastle]]",
        "## Lle’r Hen Frenhinoedd",
        "Pan ddaeth Thomas Pennant i’r Penrhyn ar ei deithiau yn y 1770au, cafodd ‘hen dŷ, a fu unwaith yn swatio’n hardd ymhlith derw hybarch’, ar fryn ger y môr. Cofnododd y dywedid ei fod ar safle llys Rhodri Molwynog, brenin Gwynedd, a ddechreuodd deyrnasu yn 720 OC, a’i fod wedi’i chwalu i’r llawr yn 987 OC gan Faredudd ab Owain pan oresgynnodd y gogledd.[[cite:cb10-pennant-penrhyn]] Yn amser Llywelyn Fawr, ysgrifennodd Pennant, rhoddwyd y Penrhyn gyda chwmwd Llechwedd Uchaf i gyd i Iarddur ap Trahaearn, gŵr o fri yn yr oes honno.[[cite:cb10-pennant-penrhyn]]",
        "Mae’r tir o gwmpas yn hŷn eto. Ar y tir gwastad rhwng afonydd Cegin ac Ogwen, cafwyd mewn cloddio yn 1966 ac 1967 ddau gylch defodol o Oes Newydd y Cerrig a chwrsws sydd fel petai’n anelu at eglwys Llandygái, ac o fewn y cylch mwyaf anheddiad diweddarach o gwmpas y tŷ crwn mwyaf a wyddys amdano yng Nghymru.[[cite:g40-coflein-llandygai]]",
        "-> event-the-henges-of-llandygai.html | Cylchoedd defodol Llandygái",
        "## Llinach Ednyfed Fychan",
        "Tyfodd yr ystad y mae’r Ymddiriedolaeth Genedlaethol yn gofalu amdani heddiw o diroedd teulu mawr yng Ngwynedd yr Oesoedd Canol. Roedd Ednyfed Fychan, a fu farw yn 1246, yn ddistain Gwynedd i Lywelyn Fawr, ac roedd tiroedd ei ddisgynyddion yn cynnwys calon ystad ddiweddarach y Penrhyn.[[cite:g76-dwb-ednyfed]] Mae Pennant yn adrodd sut y daeth aeres o linach Iarddur, a gafodd y Penrhyn yn gyfran iddi, ag ef drwy briodas i Ruffudd ap Heilyn, o linach Ednyfed Fychan.[[cite:cb10-pennant-penrhyn]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, distain Llywelyn Fawr",
        "Gwir sylfaenydd ffortiwn y teulu oedd Gwilym ap Gruffudd, a fu fyw o tua 1370 i 1431. Mae’n debyg iddo ddod i feddiant y Penrhyn ei hun drwy ei wraig gyntaf, Morfudd, merch Goronwy ap Tudur o Benmynydd, o’r teulu y tarddodd y Tuduriaid ohono.[[cite:g76-dwb-ednyfed]] Roedd llechi eisoes yn cael eu cloddio ar ei diroedd. Sonnir am chwarel y Penrhyn yn y drydedd ganrif ar ddeg, ac yn 1413 ac 1450 talwyd tenantiaid Gwilym ap Gruffudd a’i fab, Wiliam Fychan, am chwarela yno.[[cite:g81-guto-cilgwyn]]",
        "## Tŷ Gwilym ap Gruffudd",
        "Cododd Gwilym dŷ newydd yn y Penrhyn. Ysgrifennodd Pennant iddo gael ei ailgodi yn nheyrnasiad Harri VI gan Wilym ap Gruffudd, a bod arfau teulu ei wraig, y Stanleys, i’w gweld yn ffenestri’r neuadd hyd 1764.[[cite:cb10-pennant-penrhyn]] Mae Coflein yn cofnodi i’r tŷ gael trwydded frenhinol yn 1438 i godi bylchfuriau a thŵr caerog, tra bo Cadw yn gosod y drwydded rhwng 1410 ac 1431; y naill ffordd neu’r llall, daeth y Penrhyn yn dŷ cadarn yn y bymthegfed ganrif. Fe’i canmolwyd mewn cerdd gan Rys Goch Eryri.[[cite:lp-penrhyn-coflein,cb10-cadw-penrhyn]]",
        "Gwelodd Pennant yr hyn oedd ar ôl ohono. Safai’r adeiladau o gwmpas cwrt, gyda phorth, capel, tŵr a neuadd anferth, ac roedd adfeilion yn dangos iddo fod yn fwy fyth gynt. Dangosai’r llythrennau R. G. a’r dyddiad 1575 fod Syr Rhys Gruffydd wedi’i atgyweirio y flwyddyn honno.[[cite:cb10-pennant-penrhyn]] Mae rhannau o’r tŷ hwnnw’n dal i fyw y tu mewn i’r castell: aeth ei neuadd fawr yn ystafell groeso, ac mae grisiau tro o’r tŷ canoloesol yn dal i droi wrth ddrws yr Ystafell Eboni.[[cite:cb10-cadw-penrhyn,lp-penrhyn-coflein]]",
        "Cododd mab Gwilym, Wiliam Fychan, yn uchel yng ngwasanaeth y brenin a daeth yn siambrlen Gogledd Cymru. Nododd Pennant mor llym oedd y deddfau yn erbyn y Cymry o hyd yn ei ddydd ef: gwnaed Wiliam yn ddinesydd Lloegr dim ond ar yr amod na phriodai Gymraes.[[cite:cb10-pennant-penrhyn]]",
        "## Piers Gruffydd a’r Armada",
        "Y mwyaf mentrus o hen arglwyddi’r Penrhyn oedd Piers Gruffydd. Yn nheyrnasiad Elisabeth hwyliodd o Fiwmares ar 20 Ebrill 1588 a chyrraedd Plymouth ar 4 Mai, lle croesawodd Syr Francis Drake ef ag anrhydedd, a bu â rhan yn y fuddugoliaeth dros yr Armada Sbaenaidd. Wedi hynny hwyliodd gyda Drake a Syr Walter Raleigh yn erbyn y Sbaenwyr yn India’r Gorllewin.[[cite:cb10-pennant-penrhyn]] Dywedid iddo godi neu drwsio ei longau yn Aber Cegid, islaw’r tŷ.[[cite:cb10-pennant-penrhyn]]",
        "Pan ddaeth heddwch dan Iago I a Piers yn dal i ymladd y Sbaenwyr, galwyd ef i gyfrif a’i boeni gymaint nes gorfod morgeisio ei ystad. Fe’i prynwyd yn 1616 a’i gwerthu eto yn 1622.[[cite:cb10-pennant-penrhyn]] Yfodd Pennant ei hun o gorn yfed Piers Gruffydd, trysor hen olaf y tŷ, corn ych mawr wedi’i addurno ag arian cerfiedig a chadwyn arian, yn dwyn llythrennau Piers a’i dad a’i fam, Rhys a Chatrin.[[cite:cb10-pennant-penrhyn]]",
        "## Yr Archesgob a Brynodd y Penrhyn yn Ôl",
        "Mab o’r hen linach oedd y prynwr yn 1622. Ganed John Williams yng Nghonwy ar 22 Mawrth 1582, o dai Cochwillan a’r Penrhyn ar ochr ei dad ac o Wyniaid Gwydir ar ochr ei fam. Enillodd bregeth gerbron y Brenin Iago yn 1611 ffafr y brenin iddo; daeth yn ddeon Westminster yn 1620, yn geidwad y sêl fawr ac yn esgob Lincoln yn 1621, ac yn archesgob Caerefrog yn 1641.[[cite:tb10-dwb-jwilliams]] Yn ei flynyddoedd llwyddiannus prynodd y Penrhyn yn ôl, tŷ ei hynafiaid.[[cite:tb10-dwb-jwilliams,cb10-pennant-penrhyn]]",
        "Pan ddaeth y Rhyfel Cartref aeth adref i Gymru. Rhoddodd y brenin ofal Gogledd Cymru a chastell Conwy iddo, ac ysgrifennodd Pennant iddo ‘ddechrau drwy gadarnhau ei dŷ ym Mhenrhyn’ cyn trwsio Conwy ar ei gost ei hun.[[cite:cb10-pennant-williams,tb10-dwb-jwilliams]] Bu farw ar 25 Mawrth 1650 yn y Gloddaeth a’i gladdu yn eglwys Llandygái, yn ymyl y Penrhyn, lle mae ei helm a’i ysbardunau rhydlyd yn dal i hongian wrth ei gofeb.[[cite:tb10-dwb-jwilliams,cw-dwb-williams]]",
        "-> person-john-williams-archbishop.html | John Williams, archesgob Caerefrog",
        "Gadawodd yr archesgob y Penrhyn i Griffith Williams, mab ei frawd hynaf, a wnaed yn farwnig yn 1661. Syr Robert Williams oedd yr olaf o’r teulu i fyw yno, a rhannwyd ei ystad rhwng ei dair merch. Yn y diwedd prynwyd un hanner gan John Pennant, a daliai ei fab Richard Pennant y cyfan drwy ei briodas ag Anne Susannah, aeres y Cadfridog Warburton.[[cite:cb10-pennant-penrhyn]]",
        "## Richard Pennant a’r Llechi",
        "Roedd rhieni Richard Pennant ill dau wedi etifeddu planhigfeydd yn Jamaica, ac aeth arian o’u siwgr a’u rym i lechi’r Penrhyn. Daeth yn Farwn Penrhyn yn 1783.[[cite:g49-bbc-pennant]] Dechreuodd chwarela ar raddfa fawr yn 1770, ac o 1782 rhoddodd yr Arglwydd Penrhyn cyntaf arian yn y chwarel nes iddi ddod yn chwarel lechi fwyaf a mwyaf cynhyrchiol y byd.[[cite:g34-coflein-penrhyn,g13-coflein-penrhyn]] Mae trefn ponciau’r chwarel, wedi’u torri’n risiau mawr i fyny’r mynydd ar ddiwedd y ddeunawfed ganrif, yn cael ei defnyddio mewn chwareli ar draws y byd heddiw.[[cite:g34-coflein-penrhyn]]",
        "-> person-richard-pennant.html | Richard Pennant, Arglwydd Penrhyn",
        "-> place-penrhyn-quarry.html | Chwarel lechi’r Penrhyn",
        "Gwelodd Pennant y newid â’i lygaid ei hun. Pan ddaeth yr Arglwydd Penrhyn i’r ystad gyntaf, nid oedd mil o dunelli o lechi’n cael eu hanfon allan, ac nid oedd y ffyrdd fawr gwell na llwybrau ceffyl gwael. Erbyn 1792 âi dros ddeuddeng mil o dunelli’r flwyddyn i lawr i’r môr, mewn dros gant o gertiau i’r porthladd yn Aber Cegid, ac ymlaen i Lerpwl, Hull, Iwerddon, Fflandrys ac India’r Gorllewin.[[cite:cb10-pennant-penrhyn]] Erbyn 1790 roedd yr Arglwydd Penrhyn wedi gwneud harbwr yno, Porth Penrhyn.[[cite:g49-bbc-pennant]] Roedd yno hyd yn oed ffatri llechi ysgrifennu i blant ysgol, a wnâi 130,000 mewn blwyddyn.[[cite:cb10-pennant-penrhyn]]",
        "Agorwyd tramffordd i’r porthladd yn 1798 a daeth yn Rheilffordd y Penrhyn yn 1801, yn cario llechi o Fethesda i’r cei hyd Gorffennaf 1962; mae rhannau o’i llwybr bellach yn llwybr beicio Lôn Las Ogwen.[[cite:g76-dp-pqr2017]] Ar y cei gweithiai John Jones, Ioan Bryngwyn Bach, llwythwr llechi o 1848, a wnaeth ddau delesgop iddo’i hun, a oedd yn berchen ar chwe geiriadur ar hugain ac a ddarllenai’r Ysgrythurau yn Gymraeg, Saesneg, Groeg a Hebraeg wrth fwrdd ei frecwast.[[cite:pi-jjser-dwb]]",
        "## Tŷ Gothig Wyatt",
        "Ailgododd Richard Pennant yr hen dŷ hefyd. Tua 1782 gwnaeth y pensaer Samuel Wyatt ef yn blasty Gothig castellog, wedi’i wynebu â theils mathemategol melyn, gan gadw’r gladdgell, y tŵr a’i risiau tro a’r neuadd fawr.[[cite:cb10-cadw-penrhyn,lp-penrhyn-coflein]] Cynlluniodd Wyatt hefyd fythynnod y chwarelwyr o gwmpas yr ystad a’r porthordy yn Ogwen Bank, lle deuai’r Arglwydd Penrhyn â’i gyfeillion i weld y chwareli.[[cite:cb10-pennant-penrhyn]]",
        "## Castell Hopper",
        "Nid oedd plant gan Richard Pennant, ac aeth ei ystadau i fab ei gefnder, George Hay Dawkins-Pennant.[[cite:g49-bbc-pennant]] Ef a ysgubodd y tŷ Gothig ymaith. Rhwng 1820 ac 1837 cododd Thomas Hopper yn ei le gastell anferth yn y dull Normanaidd, y mae Cadw yn ei alw’n gampwaith Hopper.[[cite:cb10-cadw-penrhyn,g76-cadw-penrhyncastle]] Fe’i gosodwyd fel y gellid ei weld o’r chwareli ac o’r rhan fwyaf o’r ystad o’i gwmpas.[[cite:cb10-cadw-penrhyn]]",
        "Mae’n anodd amgyffred ei faint. Mae’r castell tua dau gan llath o hyd, ac mae ei ddeg to a thrigain yn gorchuddio mwy nag erw. Daliai’r gorthwr mawr, 124 troedfedd o uchder ac wedi’i seilio ar Gastell Hedingham yn Essex, ystafelloedd y teulu ar bedwar llawr. Mae’r muriau o rwbel lleol wedi’u leinio â brics, a’u hwynebu drostynt â chalchfaen Môn wedi’i naddu’n gain.[[cite:g72-cadw-penrhyn,cb10-cadw-penrhyn]] Nid yw’r gost lawn yn hysbys, ond dywed Cadw na allai fod yn llai na’r £123,000 a hawliwyd yn 1839.[[cite:g72-cadw-penrhyn]]",
        "Yn wahanol i lawer castell o’i oes, mae’r Penrhyn wir yn edrych fel petai’n gallu dal gwarchae. Noda Cadw ei fod yn ddiogel rhag gwawd enwog y pensaer Pugin yn 1841 am gestyll ffug ei ddydd: ‘Who would hammer against nailed portals, when he could kick his way through the greenhouse?’[[cite:cb10-cadw-penrhyn]]",
        "## Y Tu Mewn i’r Castell",
        "Daw ymwelwyr i mewn drwy oriel gul fel clwystr, a wnaed i ddwysáu syndod y Neuadd Fawr y tu hwnt. Mae’r neuadd ar ffurf croesfa eglwys gadeiriol Normanaidd, gyda cholofnau clwstwr a gwydr lliw o arwyddion y Sidydd a misoedd y flwyddyn gan Thomas Willement, a orffennwyd yn 1835.[[cite:cb10-cadw-penrhyn,g72-cadw-penrhyn]] Mae naws clwb yn Llundain ar y llyfrgell, gyda bosiau cerfiedig a gwydr yn adrodd achau teuluoedd Dawkins a Pennant, a phedwar lle tân o ‘farmor’ Môn caboledig.[[cite:cb10-cadw-penrhyn]]",
        "Mae cyffyrddiad ysgafnach yn yr ystafell groeso, sef neuadd fawr yr hen dŷ, gyda dwy fil o groesau Malta goreurog ar ei nenfwd bwaog. Cymerodd y Grisiau Mawr, wedi’u cerfio mewn dwy garreg wahanol, ddeng mlynedd i’w gorffen, ac wrth eu hochr cododd Hopper ail risiau fel na fyddai’r teulu a’u gwesteion byth yn cwrdd â’r gweision ar yr un grisiau. Mae nenfwd yr ystafell fwyta yn copïo cerfiadau o eglwys Romanésg Kilpeck yn Swydd Henffordd.[[cite:cb10-cadw-penrhyn,g72-cadw-penrhyn]]",
        "Mae llechi ym mhob man. Gwnaed gwely mawr o lechen i’r castell, ac arhosodd y Frenhines Victoria a’r Tywysog Albert yma yn 1859; mae lle tân o farmor coch Môn yn ei ystafell. Mae slabiau tal o lechi’r Penrhyn bob ochr i’r ffwrn yn y gegin, a safai’r ceffylau mewn stalau wedi’u rhannu â llechi.[[cite:lp-penrhyn-coflein,cb10-cadw-penrhyn]] Mae’r capel yn cadw teils a gymerwyd, mae’n debyg, o’r hen gapel canoloesol, a gwydr gan David Evans o tua 1833.[[cite:cb10-cadw-penrhyn]]",
        "## Chwarelwyr Bethesda",
        "I fyny dyffryn Ogwen, wrth byrth y chwarel, cododd y chwarelwyr dref eu hunain a’i henwi ar ôl eu capel, Bethesda, a godwyd tua 1820 i 1823.[[cite:tb10-cadw-bethesda]] Erbyn 1898 roedd y chwarel yn cyflogi 2,809 o ddynion.[[cite:g13-coflein-penrhyn]] Yn 1874 helpodd W. J. Parry o Fethesda i sefydlu Undeb Chwarelwyr Gogledd Cymru a daeth yn ysgrifennydd cyntaf iddo.[[cite:tb10-dwb-wjparry]]",
        "-> town-bethesda.html | Bethesda",
        "-> person-w-j-parry.html | W. J. Parry, pencampwr y chwarelwyr",
        "Ar 22 Tachwedd 1900 cerddodd tua 2,800 o ddynion allan o’r chwarel, a pharhaodd yr anghydfod a ddilynodd am dair blynedd, yr hwyaf yn hanes diwydiannol Prydain. Wrth ei wraidd roedd hawl y dynion i undeb effeithiol.[[cite:g12-pcw-lockout,g12-coflein-penrhyn]] Rhoddodd cartrefi ar hyd a lled Bethesda gerdyn yn y ffenestr: Nid oes bradwr yn y tŷ hwn. Arhosodd y rhan fwyaf o’r cardiau yn y ffenestri am dros ddwy flynedd.[[cite:pd-pcw-card]]",
        "Cariodd y chwarelwyr eu hachos ar draws Prydain mewn cân. Teithiodd eu corau i Brighton, i Mountsorrel ac i Lundain i godi arian i Gronfa Cloi Allan y Penrhyn, a chynhaliwyd cyngherddau iddynt ymhell ac agos.[[cite:tb10-bangor-choir1,tb10-pcw-concert]] O’r capel ym Methesda i neuaddau cyngerdd Lloegr, dangosodd dynion dyffryn Ogwen beth allai cymdeithas Gymraeg ei iaith ei wneud pan safai gyda’i gilydd.",
        "-> event-the-penrhyn-lockout.html | Cloi allan y Penrhyn",
        "-> story-penrhyn-dispute.html | Llechi, undod a goroesi",
        "## Eglwys Llandygái",
        "Ger pyrth y castell saif eglwys Sant Tegai yn Llandygái. Fe’i hadnewyddwyd yn helaeth yn 1853 ar gost y Barwn Penrhyn cyntaf, ac mae’n cadw cofeb yr Archesgob John Williams a chofeb Richard Westmacott o 1821 i Richard Pennant.[[cite:g40-cadw-llandygai-church]]",
        "## Yr Amgueddfa Reilffordd",
        "Bu gan y castell ei amgueddfa reilffordd ei hun. Erbyn 1963, pan oedd holl reilffordd chwarel y Penrhyn ar fin cau, roedd injan y chwarel Charles wedi mynd yno, ac yn 1969 ymunodd Fire Queen â hi, a adeiladwyd yn 1848 yn un o beiriannau cyntaf Rheilffordd Padarn yn Llanberis.[[cite:g76-irs-1963,g16-irr-firequeen]]",
        "## Y Penrhyn Heddiw",
        "Er 1951 mae’r castell yn eiddo i’r Ymddiriedolaeth Genedlaethol, ynghyd â dros 40,000 erw o ystadau’r teulu o gwmpas Ysbyty Ifan a dyffryn Ogwen.[[cite:g72-cadw-penrhyn]] Y tu mewn mae un o’r casgliadau gorau o luniau yng Nghymru, ac mae’r Ymddiriedolaeth yn adrodd hanes y chwarel a’r planhigfeydd yn ogystal â’r teulu.[[cite:lp-penrhyn-coflein,pl-nt-penrhyn]] O’i dyrau gall ymwelydd weld o hyd yr hyn yr oedd Hopper am iddynt ei weld: y môr, y mynyddoedd, a grisiau mawr y chwarel lle enillwyd cyfoeth y Penrhyn gan ddynion Bethesda.[[cite:cb10-cadw-penrhyn,g34-coflein-penrhyn]]",
        "## Rhagor i’w Ddarllen",
        "-> person-george-douglas-pennant.html | George Douglas-Pennant, Arglwydd Penrhyn",
        "-> person-thomas-pennant.html | Thomas Pennant, a ddisgrifiodd yr hen dŷ",
        "-> place-bangor.html | Bangor",
    ],
)


# ============================================================ Penrice (Gower)
LONG["penrice-castle"] = dict(
    en=[
        "Penrice Castle stands on a rocky crest above Oxwich Bay in Gower, a mile inland and about 150 feet above the sea, with a small lake below it and the long ridge of Cefn Bryn behind. G. T. Clark, who studied the castles of Glamorgan more closely than anyone of his age, wrote that it was inferior only to Caerphilly, Cardiff and Coity in the ground its walls enclosed, and ‘second to none in its strong, commanding, and picturesque position’.[[cite:cb10-clark-penrice]] It was the home of the Penrice family for some three hundred years, one of the ‘three keys of Gower’ in the hands of the Mansels, and the old ruin in the park of a fine Georgian house built by Thomas Mansel Talbot.[[cite:cb07-cartae-mansel,cb10-cadw-lb-penrice-house]]",
        "|| Stands | Above Oxwich Bay, a mile within the shore, in Penrice Park, Gower[[cite:cb10-clark-penrice]]",
        "|| Built | The round tower probably late in the 12th century; most of the walls 13th century[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]]",
        "|| Lords | The Penrice family, then the Mansels, then the Talbots[[cite:cb10-lewis-penrice]]",
        "|| Listed | Grade II*, and scheduled monument GM047[[cite:cb10-cadw-lb-penrice]]",
        "|| The new house | Penrice Castle mansion, 1773–7, Grade I[[cite:cb10-cadw-lb-penrice-house]]",
        "## The Head of Rhys",
        "The Welsh name of the place is Pen-rhys, and Samuel Lewis recorded the old belief that it meant ‘the head of Rhys’, because Rhys ap Caradog ab Iestyn had fallen here while defending his lands against the Norman invaders. Others, he added, took the name from the family of Penrice, who held the place for so long.[[cite:cb10-lewis-penrice]] The Glamorgan-Gwent Archaeological Trust thinks it more likely that the family took their name from the place, and Clark agreed that the lords of Penrice ‘derived their surname from their estate’.[[cite:cb10-ggat-penrice,cb10-clark-penrice]]",
        "## Gower Under the Normans",
        "Gower was an old Welsh commote. Early in the twelfth century Henry I gave it to his friend Earl Henry of Warwick, who set the centre of his new lordship at the mouth of the Tawe and so founded Swansea.[[cite:cb10-lloyd-gower]] English settlers came into the southern half of the peninsula, and from that time people spoke of English Gower, in the south, and Welsh Gower, in the north, a difference J. E. Lloyd saw still alive in his own day.[[cite:cb10-lloyd-gower]]",
        "-> place-swansea-castle.html | Swansea Castle, the head of the lordship",
        "Lewis wrote that Penrice Castle was supposed to have been one of the strongholds raised by the Earl of Warwick to hold Gower, though some writers thought he had only enlarged an older British fortress.[[cite:cb10-lewis-penrice]] Clark thought the lords of Penrice were followers of the Beaumonts, the earl’s family, and among the first Norman settlers in Gower.[[cite:cb10-clark-penrice]]",
        "## Mounty Brough, the First Castle",
        "The first castle of Penrice was not on the crest at all, but half a mile to the south-west, beside the parish church. There Clark found a round earthwork, a single bank with a ditch outside and an entrance on the north-west, about a hundred feet across inside, ‘a very perfect, and evidently a very early work’, which he believed had once carried a timber stockade.[[cite:cb10-clark-penrice]]",
        "It is called Mounty Brough. The archaeologists of the Glamorgan-Gwent Trust think that Henry de Beaumont set up the fief of Mounty Brough in 1099, and that the ringwork and the church of St Andrew beside it are his work. The ringwork is the third largest in Gower and the most massively built, and Penrice is one of the twelve ‘ancient knights’ fees’ said in a charter of 1306 to have been held by knight service before 1135.[[cite:cb10-ggat-penrice]] Some time in the twelfth century the lords left the ringwork and moved to the stronger site on the crest to the north-east.[[cite:cb10-ggat-penrice,cb10-ggat-penricepark]]",
        "The church stands on a strong hill of its own. Clark found in it a Norman arch between nave and chancel, a south porch of early Decorated work and a south door of Early English date, and in the porch a holy-water stoup hollowed out of a stone seat.[[cite:cb10-clark-penrice]] Lewis described it as a Norman cross-shaped church with a lofty tower, half covered with ivy, which could be seen from the sea and from the grounds of the castle.[[cite:cb10-lewis-penrice]]",
        "## The Penres Family",
        "The family who took their name from Penrice, written in old deeds as Penres or Penrees, held it for some three centuries. In the time of David, bishop of St Davids from 1147 to 1176, they gave Penrice church to the Knights Hospitaller of Slebech in Pembrokeshire, and the gift was confirmed about 1180 by John de Penres and about 1200 by Robert de Penres.[[cite:cb10-ggat-penrice]]",
        "They were great men in Gower. In 1323 Sir Robert de Penres made over his goods in the manor of Oxwich to the rector there, and in 1352, in the court of John de Mowbray, lord of Gower, at Swansea, the manor and church of Oxwich were settled on John, son of Robert de Penres, and his wife Johanna. In 1383 John de Penrees, lord of Oxwich, was granted the site of a burgage within the castle bailey of Swansea itself.[[cite:cb07-cartae-penres]]",
        "## The Princes in Gower",
        "Gower did not belong to the Normans in peace. Again and again the princes of Deheubarth came over the Loughor into it. In 1215 Rhys Ieuanc took four castles in Gower, Loughor, ‘Castell Hu’, Oystermouth and ‘Seinhenyd’, and two years later Llywelyn ab Iorwerth marched down the valley of the Tawe, and Reginald de Breos came out to meet him and gave up Swansea.[[cite:cb10-lloyd-gower]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "In such a land a lord needed a refuge. Clark saw Penrice as a place that could hold out in an attack, ‘either from the Welsh or from pirates’, until help came from the garrisons of Pennard, Landimore, Weobley or Loughor, or from Swansea and Oystermouth further off.[[cite:cb10-clark-penrice]]",
        "-> place-pennard-castle.html | Pennard Castle",
        "-> place-oystermouth-castle.html | Oystermouth Castle",
        "## The Round Tower",
        "The oldest part of the castle on the crest is its great round tower, at the north-west corner. It is about thirty-six feet across, with walls eight feet thick, and it rose three floors. The lowest was entered from the side of the hall and the first floor by two doors. The top floor is a puzzle: it has no door and no opening in its walls at all, and Clark thought it must have been reached by a trap-door.[[cite:cb10-clark-penrice]] Cadw gives its width as about twelve metres.[[cite:cb10-cadw-lb-penrice]]",
        "Clark judged the tower ‘probably of very late Norman date’, and he thought a round tower so early ‘a very rare feature’. Stones from a Norman door-jamb, with a simple rounded moulding, had lately been dug up beside it, and he wrote that ‘it is something to have found mouldings of the Norman period’. Its size, he noted, was close to that of the round tower of Bronllys.[[cite:cb10-clark-penrice]]",
        "Later a curved wall, which Clark called a ‘chemisette’, was built against one side of the tower and into the court, entered by a door beneath the hall, perhaps as a prison or a cellar. In the jamb of its door is a curious curved opening, a squint, with a rebate for a wooden shutter.[[cite:cb10-clark-penrice]]",
        "## The Great Court",
        "Around the tower the lords of Penrice built one of the largest courts in Glamorgan, about sixty yards by eighty. On the east and south the curtain wall runs along the top of a cliff ten to forty feet high. Outside it stands thirty to forty feet tall and eight or nine feet thick, and it is strengthened by solid half-round buttresses that rise to the rampart and form small fighting platforms along the wall walk.[[cite:cb10-clark-penrice]]",
        "The weakest side was the north, where the ground is level, so the builders made it the strongest front. Along it, for about seventy yards, ran the gatehouse at the east end, a square tower in the middle, the hall and the round tower at the west end.[[cite:cb10-clark-penrice]] The gatehouse had two bold flanking towers and a single portcullis, and Cadw notes a window with seats in it, looking over the court, and pointed arches that suggest the thirteenth century.[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]] Outside the round tower a block of three storeys was added, with fireplaces and garderobes, and a small building in the court, lit by three windows, may have been the chapel.[[cite:cb10-clark-penrice]]",
        "## The Mansels and the Three Keys of Gower",
        "Early in the fifteenth century the long line of the Penres family came to an end. Isabel, daughter and heiress of Sir John Penrice, married Sir Hugh Mansel, and in the time of Henry V the castle and the lordship passed to him.[[cite:cb10-lewis-penrice,cb10-ggat-penrice]] Hugh was the son of Richard Mansel and Lucy Scurlage of Scurlage Castle in Gower, and by his marriage, as an old note on the family puts it, he ‘acquired Penrice Castle, one of the three keys of Gower, and became the chief of the local landowners’.[[cite:cb07-cartae-mansel]]",
        "The Mansels did not stay at Penrice. They made their home at Oxwich, on the bay, and the old castle on the crest was left and fell into ruin.[[cite:cb07-cartae-mansel,cb10-cadw-lb-penrice]] Soon after the Reformation Sir Rice Mansel bought the lands of the dissolved abbey of Margam and built a great Tudor house there, and Margam became the family’s chief seat.[[cite:cb07-cartae-mansel,g08-blb-margamabbey]] By the seventeenth century Sir Edward Mansel held the manors of Oxwich, Penrice, Port Eynon and many more across Gower.[[cite:cb10-ggat-penrice]]",
        "-> place-oxwich-castle.html | Oxwich Castle, the Mansels’ house on the bay",
        "-> place-margam.html | Margam",
        "## Gunpowder and Picturesque Ruin",
        "The castle’s north front came down with a bang. Clark found that its wall had ‘certainly been blown down by gunpowder, probably during the occupation of Gower by Cromwell’, and Cadw records that the castle was slighted by Cromwell.[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]] Even so, when the brothers Buck drew it about 1735, the curtain wall still had its battlements.[[cite:cb10-cadw-lb-penrice]]",
        "A hollow tower near the south-east corner was fitted up as a dovecote, and a round conical dovecote was built against the outside of the east wall, where it still stands.[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]] Late in the eighteenth century, once the new mansion had been built close by, the ruins were probably lowered on purpose, so that they would make a more picturesque view from the house.[[cite:cb10-cadw-lb-penrice,cb10-ggat-penricepark]]",
        "## The Talbots and the New Penrice Castle",
        "In 1750, with no Mansel heirs left in the male line, the estates passed to the second son of Mary Mansel, daughter of Lord Mansel, and her husband John Ivory Talbot of Lacock Abbey in Wiltshire.[[cite:cb10-lewis-penrice,g76-margampark-chron]] In time they came to Thomas Mansel Talbot, and it was at Penrice that he chose to build.[[cite:cb10-cadw-lb-penrice-house]]",
        "Between 1773 and 1777 he built a new house about a hundred metres south of the old castle, to the design of Anthony Keck of King’s Stanley in Gloucestershire. It is of fine ashlar, three storeys high and five windows wide, with a small Roman Doric porch. The masonry was by William Gubbings and the plasterwork by Thomas Keyte, and the records speak of Bath stone and of stone ‘brought from the quarries at Margam’.[[cite:cb10-cadw-lb-penrice-house]] It took the old name, and it too is called Penrice Castle.[[cite:cb10-lewis-penrice]]",
        "Talbot had travelled in Italy, and in 1780 he set in the house two chimneypieces he had brought home: one signed by Cesare Aguatti of Rome, the other by Carlo Albacini, with garlands of gilt bronze by Louis Valadier. Cadw lists the house at Grade I for its outstanding interiors.[[cite:cb10-cadw-lb-penrice-house]] Keck went on to build for Talbot the great orangery at Margam, finished by 1793, the longest orangery in Britain.[[cite:g4c-mg-orangery]]",
        "Talbot reshaped the land around the house as well. He laid out the grounds with great taste around a large lake well stocked with fish, and he built an embankment to keep the sea off Oxwich marsh, more than two hundred acres, and drained it with a broad ditch and floodgates.[[cite:cb10-lewis-penrice]] The house was greatly enlarged in the nineteenth century, but those additions were pulled down in 1967 and 1968, and the park and fields are still much as they appear on an estate plan of 1785.[[cite:cb10-ggat-penricepark]]",
        "## The Talbots and the Red Lady",
        "The family at Penrice played a part in one of the great finds of Welsh archaeology. In 1822 the surgeon and the curate of Port Eynon explored Goat’s Hole at Paviland, on the Gower cliffs, and found a mammoth’s tusk. The Talbots of Penrice were told, and on 27 December 1822 Miss Mary Theresa Talbot found ‘bones of elephants’ there.[[cite:g40-ba-paviland]] She and Lewis Weston Dillwyn carried the tusk, part of the skull and baskets of bones back to Penrice Castle, and William Buckland came at once to Wales.[[cite:g13-buckland-1823]]",
        "Buckland reached the cave on 18 January 1823 and worked there for a week. He found a burial stained with red ochre, with rods and rings of mammoth ivory and handfuls of shells. It is now known to be a young man of the Ice Age, and Paviland is the earliest of Europe’s ceremonial burials of that age with a firm date measured on the bone itself.[[cite:g40-ba-paviland,g13-buckland-1823]]",
        "-> place-paviland.html | Paviland Cave",
        "-> event-the-red-lady-of-paviland.html | The Red Lady of Paviland",
        "Another daughter of the house, Emma Talbot of Margam and Penrice, married John Dillwyn Llewelyn of Penllergaer in 1833. She was a cousin of the photography pioneer William Henry Fox Talbot, and her husband became one of the first great photographers of Wales.[[cite:mu1-mw-jdl]]",
        "## The Village of Penrice",
        "Below the castle the old village of Penrice still gathers round its church. Its cottages and farms are laid out much as they were on the estate plan of 1785, and the strips of the medieval open field can still be traced in the land around. Pitt Farm was built in the middle of the seventeenth century, probably by David Bennet, whose monument is in the church.[[cite:cb10-ggat-penrice]] Penrice once had its own market, and Lewis found four fairs still held each year, in May, June, July and September.[[cite:cb10-lewis-penrice]]",
        "## Penrice Today",
        "The ruin stands on its hilltop in the parkland of the mansion, south of the main road through Gower. Its walls still rise three to five metres round the great court, and the round tower stands about three storeys high, though much of it is overgrown.[[cite:cb10-cadw-lb-penrice]] Cadw lists it as a substantial ruin of a probably thirteenth-century castle, kept as a feature in an eighteenth-century park.[[cite:cb10-cadw-lb-penrice]]",
        "So on one green hill above Oxwich Bay stand the earthwork of Mounty Brough, the round tower of the Penres lords, the long walls of a castle that was a key of Gower, and the Georgian house of the Talbots, with the sea in front and Cefn Bryn behind, just as Clark saw them.",
        "## More to Read",
        "-> place-swansea-castle.html | Swansea Castle",
        "-> place-oxwich-castle.html | Oxwich Castle",
        "-> place-newcastle-emlyn-castle.html | Newcastle Emlyn Castle",
    ],
    cy=[
        "Saif Castell Pen-rhys ar grib greigiog uwchben bae Oxwich yng Ngŵyr, filltir o’r lan a tua 150 troedfedd uwchben y môr, gyda llyn bach odano a chefnen hir Cefn Bryn y tu ôl iddo. Ysgrifennodd G. T. Clark, a astudiodd gestyll Morgannwg yn fanylach na neb yn ei oes, mai dim ond Caerffili, Caerdydd a Choety oedd yn fwy o ran y tir a gaeai ei furiau, ac nad oedd ‘yr un yn rhagori arno o ran safle cryf, uchel a hardd’.[[cite:cb10-clark-penrice]] Bu’n gartref i deulu Penrice am ryw dri chan mlynedd, yn un o ‘dair allwedd Gŵyr’ yn nwylo’r Manseliaid, ac yn hen adfail ym mharc plasty Sioraidd cain a godwyd gan Thomas Mansel Talbot.[[cite:cb07-cartae-mansel,cb10-cadw-lb-penrice-house]]",
        "|| Saif | Uwchben bae Oxwich, filltir o’r lan, ym Mharc Pen-rhys, Gŵyr[[cite:cb10-clark-penrice]]",
        "|| Codwyd | Y tŵr crwn ar ddiwedd y 12fed ganrif yn ôl pob tebyg; y rhan fwyaf o’r muriau yn y 13eg ganrif[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]]",
        "|| Arglwyddi | Teulu Penrice, yna’r Manseliaid, yna’r Talbotiaid[[cite:cb10-lewis-penrice]]",
        "|| Rhestredig | Gradd II*, a heneb gofrestredig GM047[[cite:cb10-cadw-lb-penrice]]",
        "|| Y tŷ newydd | Plasty Castell Pen-rhys, 1773–7, Gradd I[[cite:cb10-cadw-lb-penrice-house]]",
        "## Pen Rhys",
        "Pen-rhys yw enw Cymraeg y lle, a chofnododd Samuel Lewis yr hen gred mai ‘pen Rhys’ oedd ei ystyr, am i Rys ap Caradog ab Iestyn syrthio yma wrth amddiffyn ei diroedd rhag y goresgynwyr Normanaidd. Cymerai eraill, ychwanegodd, yr enw o deulu Penrice, a ddaliodd y lle cyhyd.[[cite:cb10-lewis-penrice]] Cred Ymddiriedolaeth Archaeolegol Morgannwg-Gwent ei bod yn fwy tebygol mai’r teulu a gymerodd ei enw o’r lle, a chytunai Clark fod arglwyddi Penrice ‘wedi cael eu cyfenw o’u hystad’.[[cite:cb10-ggat-penrice,cb10-clark-penrice]]",
        "## Gŵyr dan y Normaniaid",
        "Hen gwmwd Cymreig oedd Gŵyr. Yn gynnar yn y ddeuddegfed ganrif rhoddodd Harri I ef i’w gyfaill yr Iarll Harri o Warwick, a osododd ganol ei arglwyddiaeth newydd wrth aber Tawe a sefydlu Abertawe felly.[[cite:cb10-lloyd-gower]] Daeth gwladfawyr o Loegr i hanner deheuol y penrhyn, ac o hynny ymlaen soniai pobl am Ŵyr Seisnig, yn y de, a Gŵyr Gymreig, yn y gogledd, gwahaniaeth a welai J. E. Lloyd yn fyw o hyd yn ei ddydd ei hun.[[cite:cb10-lloyd-gower]]",
        "-> place-swansea-castle.html | Castell Abertawe, pen yr arglwyddiaeth",
        "Ysgrifennodd Lewis y tybid bod Castell Pen-rhys yn un o’r cadarnleoedd a godwyd gan Iarll Warwick i ddal Gŵyr, er bod rhai awduron yn credu mai dim ond helaethu hen gaer Frythonig a wnaeth.[[cite:cb10-lewis-penrice]] Credai Clark fod arglwyddi Penrice yn ddilynwyr i’r Beaumontiaid, teulu’r iarll, ac ymhlith y gwladfawyr Normanaidd cyntaf yng Ngŵyr.[[cite:cb10-clark-penrice]]",
        "## Mounty Brough, y Castell Cyntaf",
        "Nid ar y grib yr oedd castell cyntaf Pen-rhys o gwbl, ond hanner milltir i’r de-orllewin, wrth eglwys y plwyf. Yno cafodd Clark wrthglawdd crwn, un clawdd gyda ffos y tu allan a mynedfa yn y gogledd-orllewin, tua chan troedfedd ar draws y tu mewn, ‘gwaith perffaith iawn, ac yn amlwg yn gynnar iawn’, a gariai unwaith, yn ei farn ef, balisâd pren.[[cite:cb10-clark-penrice]]",
        "Mounty Brough yw ei enw. Cred archaeolegwyr Ymddiriedolaeth Morgannwg-Gwent mai Henry de Beaumont a sefydlodd ffi Mounty Brough yn 1099, ac mai ei waith ef yw’r cylchwaith ac eglwys Sant Andreas wrth ei ymyl. Y cylchwaith yw’r trydydd mwyaf yng Ngŵyr a’r un a godwyd fwyaf cadarn, ac mae Pen-rhys yn un o’r deuddeg ‘hen ffi marchog’ y dywed siarter yn 1306 eu bod wedi’u dal drwy wasanaeth marchog cyn 1135.[[cite:cb10-ggat-penrice]] Rywbryd yn y ddeuddegfed ganrif gadawodd yr arglwyddi’r cylchwaith a symud i’r safle cryfach ar y grib i’r gogledd-ddwyrain.[[cite:cb10-ggat-penrice,cb10-ggat-penricepark]]",
        "Saif yr eglwys ar fryn cadarn ei hun. Cafodd Clark ynddi fwa Normanaidd rhwng corff yr eglwys a’r gangell, cyntedd deheuol o waith Addurnedig cynnar a drws deheuol o’r cyfnod Seisnig Cynnar, ac yn y cyntedd lestr dŵr sanctaidd wedi’i gafnu o sedd garreg.[[cite:cb10-clark-penrice]] Disgrifiodd Lewis hi fel eglwys Normanaidd ar ffurf croes gyda thŵr uchel, hanner dan eiddew, y gellid ei gweld o’r môr ac o diroedd y castell.[[cite:cb10-lewis-penrice]]",
        "## Teulu Penres",
        "Daliodd y teulu a gymerodd ei enw o Ben-rhys, Penres neu Penrees mewn hen weithredoedd, y lle am ryw dair canrif. Yn amser David, esgob Tyddewi o 1147 i 1176, rhoesant eglwys Pen-rhys i Farchogion yr Ysbyty yn Slebets yn Sir Benfro, a chadarnhawyd y rhodd tua 1180 gan John de Penres a thua 1200 gan Robert de Penres.[[cite:cb10-ggat-penrice]]",
        "Roeddent yn wŷr mawr yng Ngŵyr. Yn 1323 trosglwyddodd Syr Robert de Penres ei eiddo ym maenor Oxwich i’r rheithor yno, ac yn 1352, yn llys John de Mowbray, arglwydd Gŵyr, yn Abertawe, sicrhawyd maenor ac eglwys Oxwich i John, mab Robert de Penres, a’i wraig Johanna. Yn 1383 cafodd John de Penrees, arglwydd Oxwich, safle bwrdais o fewn beili castell Abertawe ei hun.[[cite:cb07-cartae-penres]]",
        "## Y Tywysogion yng Ngŵyr",
        "Ni pherthynai Gŵyr i’r Normaniaid mewn heddwch. Dro ar ôl tro daeth tywysogion Deheubarth dros afon Llwchwr i mewn iddo. Yn 1215 cipiodd Rhys Ieuanc bedwar castell yng Ngŵyr, Llwchwr, ‘Castell Hu’, Ystumllwynarth a ‘Seinhenyd’, a dwy flynedd yn ddiweddarach daeth Llywelyn ab Iorwerth i lawr dyffryn Tawe, a daeth Reginald de Breos allan i’w gyfarfod ac ildio Abertawe.[[cite:cb10-lloyd-gower]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth, Llywelyn Fawr",
        "Mewn gwlad felly roedd angen lloches ar arglwydd. Gwelai Clark Ben-rhys yn lle a allai ddal allan mewn ymosodiad, ‘naill ai gan y Cymry neu gan fôr-ladron’, nes dôi help o garsiynau Pennard, Landimôr, Weble neu Lwchwr, neu o Abertawe ac Ystumllwynarth ymhellach i ffwrdd.[[cite:cb10-clark-penrice]]",
        "-> place-pennard-castle.html | Castell Pennard",
        "-> place-oystermouth-castle.html | Castell Ystumllwynarth",
        "## Y Tŵr Crwn",
        "Rhan hynaf y castell ar y grib yw ei dŵr crwn mawr, yn y gornel ogledd-orllewinol. Mae tua thri deg chwe throedfedd ar draws, gyda muriau wyth troedfedd o drwch, ac roedd iddo dri llawr. Deuid i mewn i’r isaf o ochr y neuadd ac i’r llawr cyntaf drwy ddau ddrws. Mae’r llawr uchaf yn ddirgelwch: nid oes drws nac agoriad o unrhyw fath yn ei furiau, a chredai Clark fod rhaid mai drwy ddrws trap yr eid iddo.[[cite:cb10-clark-penrice]] Mae Cadw yn rhoi ei led yn tua deuddeg metr.[[cite:cb10-cadw-lb-penrice]]",
        "Barnai Clark fod y tŵr ‘o ddiwedd y cyfnod Normanaidd, yn ôl pob tebyg’, a chredai fod tŵr crwn mor gynnar yn ‘nodwedd brin iawn’. Roedd cerrig o ystlys drws Normanaidd, gyda mowldin crwn syml, newydd gael eu codi o’r ddaear wrth ei ymyl, ac ysgrifennodd ei bod ‘yn rhywbeth cael hyd i fowldinau o’r cyfnod Normanaidd’. Roedd ei faint, nododd, yn agos at faint tŵr crwn Brynllys.[[cite:cb10-clark-penrice]]",
        "Yn ddiweddarach codwyd mur crwm, a alwai Clark yn ‘chemisette’, yn erbyn un ochr i’r tŵr ac i mewn i’r llys, gyda drws iddo o dan y neuadd, yn garchar neu’n seler efallai. Yn ystlys ei ddrws mae agoriad crwm rhyfedd, ffenestr sbecian, gyda rhigol i gaead pren.[[cite:cb10-clark-penrice]]",
        "## Y Llys Mawr",
        "O gwmpas y tŵr cododd arglwyddi Penrice un o’r llysoedd mwyaf ym Morgannwg, tua thrigain llath wrth bedwar ugain. Ar y dwyrain a’r de mae’r llenfur yn rhedeg ar hyd pen clogwyn deg i ddeugain troedfedd o uchder. Y tu allan saif yn ddeg ar hugain i ddeugain troedfedd o uchder ac wyth neu naw troedfedd o drwch, ac fe’i cryfheir gan fwtresi hanner crwn solet sy’n codi at y rhagfur ac yn ffurfio llwyfannau ymladd bach ar hyd rhodfa’r mur.[[cite:cb10-clark-penrice]]",
        "Y gogledd oedd yr ochr wannaf, lle mae’r tir yn wastad, felly gwnaeth yr adeiladwyr hi’n ffrynt cryfaf. Ar ei hyd, am tua deg llath a thrigain, safai’r porthdy yn y pen dwyreiniol, tŵr sgwâr yn y canol, y neuadd a’r tŵr crwn yn y pen gorllewinol.[[cite:cb10-clark-penrice]] Roedd dau dŵr cadarn bob ochr i’r porthdy ac un porthcwlis, a noda Cadw ffenestr â seddau ynddo, yn edrych dros y llys, a bwâu pigfain sy’n awgrymu’r drydedd ganrif ar ddeg.[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]] Y tu allan i’r tŵr crwn ychwanegwyd adeilad tri llawr, gyda lleoedd tân a geudai, ac efallai mai’r capel oedd adeilad bach yn y llys, a oleuid gan dair ffenestr.[[cite:cb10-clark-penrice]]",
        "## Y Manseliaid a Thair Allwedd Gŵyr",
        "Yn gynnar yn y bymthegfed ganrif daeth llinach hir teulu Penres i ben. Priododd Isabel, merch ac aeres Syr John Penrice, â Syr Hugh Mansel, ac yn amser Harri V aeth y castell a’r arglwyddiaeth iddo ef.[[cite:cb10-lewis-penrice,cb10-ggat-penrice]] Roedd Hugh yn fab i Richard Mansel a Lucy Scurlage o Gastell Scurlage yng Ngŵyr, a thrwy ei briodas, fel y dywed hen nodyn am y teulu, ‘cafodd Gastell Pen-rhys, un o dair allwedd Gŵyr, a daeth yn bennaf o’r tirfeddianwyr lleol’.[[cite:cb07-cartae-mansel]]",
        "Nid arhosodd y Manseliaid ym Mhen-rhys. Gwnaethant eu cartref yn Oxwich, ar y bae, a gadawyd yr hen gastell ar y grib i adfeilio.[[cite:cb07-cartae-mansel,cb10-cadw-lb-penrice]] Yn fuan wedi’r Diwygiad prynodd Syr Rhys Mansel diroedd abaty Margam wedi’i ddiddymu a chodi tŷ Tuduraidd mawr yno, a daeth Margam yn brif gartref y teulu.[[cite:cb07-cartae-mansel,g08-blb-margamabbey]] Erbyn yr ail ganrif ar bymtheg daliai Syr Edward Mansel faenorau Oxwich, Pen-rhys, Porth Einon a llawer mwy ar draws Gŵyr.[[cite:cb10-ggat-penrice]]",
        "-> place-oxwich-castle.html | Castell Oxwich, tŷ’r Manseliaid ar y bae",
        "-> place-margam.html | Margam",
        "## Powdr Gwn ac Adfail Hardd",
        "Daeth ffrynt gogleddol y castell i lawr â chlec. Cafodd Clark fod ei fur ‘yn sicr wedi’i chwythu i lawr â phowdr gwn, yn ystod meddiannu Gŵyr gan Cromwell mae’n debyg’, ac mae Cadw yn cofnodi i’r castell gael ei ddifrodi gan Cromwell.[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]] Er hynny, pan dynnodd y brodyr Buck ei lun tua 1735, roedd bylchfuriau ar y llenfur o hyd.[[cite:cb10-cadw-lb-penrice]]",
        "Gwnaed tŵr gwag ger y gornel dde-ddwyreiniol yn golomendy, a chodwyd colomendy crwn conigol yn erbyn tu allan y mur dwyreiniol, lle mae’n dal i sefyll.[[cite:cb10-clark-penrice,cb10-cadw-lb-penrice]] Ar ddiwedd y ddeunawfed ganrif, wedi codi’r plasty newydd gerllaw, mae’n debyg i’r adfeilion gael eu gostwng yn fwriadol, er mwyn gwneud golygfa harddach o’r tŷ.[[cite:cb10-cadw-lb-penrice,cb10-ggat-penricepark]]",
        "## Y Talbotiaid a’r Castell Pen-rhys Newydd",
        "Yn 1750, heb etifeddion gwrywaidd i’r Manseliaid, aeth yr ystadau i ail fab Mary Mansel, merch yr Arglwydd Mansel, a’i gŵr John Ivory Talbot o Abaty Lacock yn Wiltshire.[[cite:cb10-lewis-penrice,g76-margampark-chron]] Ymhen amser daethant i Thomas Mansel Talbot, ac ym Mhen-rhys y dewisodd ef godi tŷ.[[cite:cb10-cadw-lb-penrice-house]]",
        "Rhwng 1773 ac 1777 cododd dŷ newydd tua chan metr i’r de o’r hen gastell, i gynllun Anthony Keck o King’s Stanley yn Swydd Gaerloyw. Mae o gerrig nadd cain, tri llawr o uchder a phum ffenestr o led, gyda chyntedd Dorig Rhufeinig bach. William Gubbings a wnaeth y gwaith maen a Thomas Keyte y plastr, ac mae’r cofnodion yn sôn am gerrig Caerfaddon ac am gerrig ‘a ddygwyd o’r chwareli ym Margam’.[[cite:cb10-cadw-lb-penrice-house]] Cymerodd yr hen enw, a Chastell Pen-rhys y’i gelwir yntau hefyd.[[cite:cb10-lewis-penrice]]",
        "Roedd Talbot wedi teithio yn yr Eidal, ac yn 1780 gosododd yn y tŷ ddau le tân a ddygodd adref: un wedi’i lofnodi gan Cesare Aguatti o Rufain, a’r llall gan Carlo Albacini, gyda garlantau o efydd goreurog gan Louis Valadier. Mae Cadw yn rhestru’r tŷ’n Radd I am ei du mewn rhagorol.[[cite:cb10-cadw-lb-penrice-house]] Aeth Keck ymlaen i godi i Talbot yr orendy mawr ym Margam, a orffennwyd erbyn 1793, yr orendy hiraf ym Mhrydain.[[cite:g4c-mg-orangery]]",
        "Ail-luniodd Talbot y tir o gwmpas y tŷ hefyd. Gosododd y tiroedd yn chwaethus iawn o gwmpas llyn mawr yn llawn pysgod, a chododd forglawdd i gadw’r môr oddi ar gors Oxwich, dros ddau gan erw, a’i sychu â ffos lydan a llifddorau.[[cite:cb10-lewis-penrice]] Helaethwyd y tŷ yn fawr yn y bedwaredd ganrif ar bymtheg, ond tynnwyd yr ychwanegiadau hynny i lawr yn 1967 ac 1968, ac mae’r parc a’r caeau o hyd yn debyg iawn i’r hyn a welir ar gynllun ystad 1785.[[cite:cb10-ggat-penricepark]]",
        "## Y Talbotiaid a’r Fenyw Goch",
        "Chwaraeodd y teulu ym Mhen-rhys ran yn un o ddarganfyddiadau mawr archaeoleg Cymru. Yn 1822 archwiliodd meddyg a churad Porth Einon Dwll yr Afr ym Mhafiland, ar glogwyni Gŵyr, a chael ysgithr mamoth. Rhoddwyd gwybod i Dalbotiaid Pen-rhys, ac ar 27 Rhagfyr 1822 cafodd Miss Mary Theresa Talbot ‘esgyrn eliffantod’ yno.[[cite:g40-ba-paviland]] Cariodd hi a Lewis Weston Dillwyn yr ysgithr, rhan o’r benglog a basgedi o esgyrn yn ôl i Gastell Pen-rhys, a daeth William Buckland i Gymru ar unwaith.[[cite:g13-buckland-1823]]",
        "Cyrhaeddodd Buckland yr ogof ar 18 Ionawr 1823 a gweithio yno am wythnos. Cafodd gladdedigaeth wedi’i lliwio ag ocr coch, gyda gwiail a modrwyau o ifori mamoth a llond dwrn o gregyn. Gwyddys bellach mai dyn ifanc o Oes yr Iâ ydoedd, a Phafiland yw’r gynharaf o gladdedigaethau seremonïol Ewrop o’r oes honno sydd â dyddiad cadarn wedi’i fesur ar yr asgwrn ei hun.[[cite:g40-ba-paviland,g13-buckland-1823]]",
        "-> place-paviland.html | Ogof Pafiland",
        "-> event-the-red-lady-of-paviland.html | Dynes Goch Pafiland",
        "Priododd merch arall o’r tŷ, Emma Talbot o Fargam a Phen-rhys, â John Dillwyn Llewelyn o Benllergaer yn 1833. Roedd hi’n gyfnither i’r arloeswr ffotograffiaeth William Henry Fox Talbot, a daeth ei gŵr yn un o ffotograffwyr mawr cyntaf Cymru.[[cite:mu1-mw-jdl]]",
        "## Pentref Pen-rhys",
        "O dan y castell mae hen bentref Pen-rhys yn dal i glystyru o gwmpas ei eglwys. Mae ei fythynnod a’i ffermydd wedi’u gosod yn debyg iawn i’r hyn oeddent ar gynllun ystad 1785, a gellir olrhain lleiniau’r cae agored canoloesol o hyd yn y tir o gwmpas. Codwyd fferm Pitt yng nghanol yr ail ganrif ar bymtheg, gan David Bennet yn ôl pob tebyg, y mae ei gofeb yn yr eglwys.[[cite:cb10-ggat-penrice]] Bu gan Ben-rhys ei marchnad ei hun unwaith, a chafodd Lewis bedair ffair yn dal i gael eu cynnal bob blwyddyn, ym Mai, Mehefin, Gorffennaf a Medi.[[cite:cb10-lewis-penrice]]",
        "## Pen-rhys Heddiw",
        "Saif yr adfail ar ben ei fryn ym mharcdir y plasty, i’r de o’r brif ffordd drwy Ŵyr. Mae ei furiau’n dal i godi tri i bum metr o gwmpas y llys mawr, ac mae’r tŵr crwn yn sefyll tua thri llawr o uchder, er bod llawer ohono dan dyfiant.[[cite:cb10-cadw-lb-penrice]] Mae Cadw yn ei restru fel adfail sylweddol castell o’r drydedd ganrif ar ddeg yn ôl pob tebyg, a gadwyd yn nodwedd mewn parc o’r ddeunawfed ganrif.[[cite:cb10-cadw-lb-penrice]]",
        "Felly ar un bryn gwyrdd uwchben bae Oxwich saif gwrthglawdd Mounty Brough, tŵr crwn arglwyddi Penres, muriau hir castell a fu’n allwedd i Ŵyr, a thŷ Sioraidd y Talbotiaid, gyda’r môr o’u blaen a Chefn Bryn y tu ôl, yn union fel y gwelodd Clark hwy.",
        "## Rhagor i’w Ddarllen",
        "-> place-swansea-castle.html | Castell Abertawe",
        "-> place-oxwich-castle.html | Castell Oxwich",
        "-> place-newcastle-emlyn-castle.html | Castell Newydd Emlyn",
    ],
)


PLACES = [
    ("newcastle-emlyn-castle", "Newcastle Emlyn Castle", "Castell Newydd Emlyn", "medieval", 52.0391, -4.4634, "c. 1240", "castle", "",
     "The castle of Maredudd ap Rhys Gryg in a loop of the Teifi: the last stronghold of his son Rhys ap Maredudd in 1288, taken by Owain Glyndŵr in 1403, rebuilt by Sir Rhys ap Thomas and fought over in the Civil War.",
     "Castell Maredudd ap Rhys Gryg mewn dolen o afon Teifi: cadarnle olaf ei fab Rhys ap Maredudd yn 1288, a gipiwyd gan Owain Glyndŵr yn 1403, a ailgodwyd gan Syr Rhys ap Thomas ac yr ymladdwyd drosto yn y Rhyfel Cartref."),
    ("newport-castle-pembrokeshire", "Newport Castle (Pembrokeshire)", "Castell Trefdraeth", "medieval", 52.0142, -4.8327, "1190s", "castle", "",
     "The castle of the lords of Cemais above Newport and its bay: shattered by Llywelyn ab Iorwerth in 1215 and broken again by the princes of the south in 1257, its gatehouse made a house in 1859.",
     "Castell arglwyddi Cemais uwchben Trefdraeth a’i bae: a chwalwyd gan Lywelyn ab Iorwerth yn 1215 ac a dorrwyd eto gan dywysogion y de yn 1257, a’i borthdy’n dŷ er 1859."),
    ("penrice-castle", "Penrice Castle", "Castell Pen-rhys", "medieval", 51.5752, -4.1708, "c. 1200", "castle", "",
     "The great walled court of the Penrice family above Oxwich Bay in Gower, with a rare early round tower, one of the ‘three keys of Gower’, standing in the park of Thomas Mansel Talbot’s house of 1773–7.",
     "Llys caerog mawr teulu Penrice uwchben bae Oxwich yng Ngŵyr, gyda thŵr crwn cynnar prin, un o ‘dair allwedd Gŵyr’, yn sefyll ym mharc tŷ Thomas Mansel Talbot o 1773–7."),
]

PHOTOS = {
    "newcastle-emlyn-castle": ("New_Castle,_in_Emlyn,_Cardiganshire.jpeg", "The castle of Newcastle Emlyn above the Teifi, in an old engraving",
                               "Castell Newydd Emlyn uwchben Teifi, mewn hen engrafiad", "Richard Salway Booth, public domain"),
    "newport-castle-pembrokeshire": ("Castell_Drefdraeth-Newport_castle_in_summertime_-_geograph.org.uk_-_516303.jpg",
                                     "Newport Castle, with the house of 1859 in its gatehouse, above the town",
                                     "Castell Trefdraeth, a thŷ 1859 yn ei borthdy, uwchben y dref", "ceridwen, CC BY-SA 2.0"),
    "penrice-castle": ("Castell_Penrhys,_Penrice_Castle_(geograph_2440793).jpg", "Penrice Castle in Gower",
                       "Castell Pen-rhys yng Ngŵyr", "Alan Richards, CC BY-SA 2.0"),
}
