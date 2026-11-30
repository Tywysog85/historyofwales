"""Five-minute top-ups, batch b34b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_WCD = ("https://archive.org/download/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000/"
        "A%20Welsh%20Classical%20Dictionary%3B%20People%20in%20History%20and%20Legend%20up%20to%20about%20A.D.%201000_djvu.txt#from=")
_WCD_BY = ("Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, National Library of Wales, 1993",
           "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, Llyfrgell Genedlaethol Cymru, 1993")
_WCD_S = ("A Welsh Classical Dictionary", "A Welsh Classical Dictionary")


def _wcd(key, entry, frm, en, cy):
    _c(key, _WCD_S, "A Welsh Classical Dictionary: " + entry, _WCD_BY, (en, cy), _WCD + frm)


_ASSER_S = ("Asser, Life of King Alfred", "Asser, Buchedd y Brenin Alfred")
_ASSER_BY = ("Asser’s Life of King Alfred, translated by Albert S. Cook, Ginn and Company, 1906",
             "Asser’s Life of King Alfred, cyfieithiad Albert S. Cook, Ginn and Company, 1906")
_ASSER_URL = "https://archive.org/details/asserslifeofking00asseiala"
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LL_BY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, Longmans, Green and Co., 1911",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II, Longmans, Green and Co., 1911")

# ---------- sources ----------
_c("f34b-asser-names", _ASSER_S, "Asser’s Life of King Alfred, chapters 1, 9, 49, 55 and 57", _ASSER_BY,
   ("Asser gives the Welsh names of places in Wessex: Thanet is Ruim in the Welsh language; the district of Wareham, Thornsæta in "
    "Saxon, is Durngueir in Welsh; Exeter, Exanceastre, is Cairwisc in Welsh; Selwood is Coit Maur in Welsh, where Alfred met his "
    "people before the battle of Edington; Cirencester is called in Welsh Cairceri; and Alfred’s forefather Gewis is the man ‘from "
    "whom the Welsh name all that people Gegwis’.",
    "Rhydd Asser enwau Cymraeg lleoedd yn Wessex: Ruim yw Thanet yn yr iaith Gymraeg; Durngueir yw ardal Wareham, Thornsæta yn "
    "Saesneg; Cairwisc yw Caerwysg, Exanceastre; Coit Maur yw Selwood yn Gymraeg, lle y cyfarfu Alfred â’i bobl cyn brwydr "
    "Edington; Cairceri yw Cirencester yn Gymraeg; a Gewis, un o hynafiaid Alfred, yw’r gŵr ‘yr enwa’r Cymry’r holl bobl honno "
    "Gegwis ar ei ôl’."),
   _ASSER_URL)
_c("f34b-asser-76", _ASSER_S, "Asser’s Life of King Alfred, chapter 76, ‘Alfred’s varied pursuits’", _ASSER_BY,
   ("Many Franks, Frisians, Gauls, heathen, Welsh, Irish and Bretons, noble and simple, submitted of their own will to Alfred’s "
    "lordship, and he ruled, loved, honoured and enriched them all with money and power, as if they had been his own people.",
    "Ymostyngodd llawer o Ffranciaid, Ffrisiaid, Galiaid, paganiaid, Cymry, Gwyddyl a Llydawyr, bonedd a gwreng, o’u gwirfodd i "
    "arglwyddiaeth Alfred, a rheolodd, carodd ac anrhydeddodd hwy oll, a’u cyfoethogi ag arian a grym, fel pe baent ei bobl ei hun."),
   _ASSER_URL)

_wcd("f34b-wcd-ceredig", "Ceredig (Cerdic) of Elfed; Ceredig ap Gwallog", "520000",
     "Bede, telling of St Hilda, says her father Hereric, Edwin’s nephew, was living in exile sub rege Brettonum Cerdice, having "
     "taken refuge from the persecutions of Æthelfrith; Hilda was born in 614. The Historia Brittonum (§63) spells the name Certic; "
     "the Cambridge group of its manuscripts gives Cerdicelmet in §37, which suggests he was known as Cerdic Elmet, Ceredig Elfed "
     "(compare Madog Elfed). Plummer (1896) thought him the Ceretic of the Annales Cambriae, 616, a few years too early (Lloyd, "
     "Chadwick); as Edwin came to the throne in 617, Bartrum suggests about 620. A triad makes Ceredig ap Gwallog owner of "
     "Gwelwgan Gohoewgein, one of the three Lovers’ Horses, given in an earlier version to Morfran ail Tegid; Elfed may have begun, "
     "like Catraeth, with an intrusion of the Men of the North, especially the family of Coel: as Urien carved out Catraeth in "
     "Deira, so Gwallog may have carved out Elfed; Loth thought him perhaps Ceredig of the Gododdin; ‘in fact we cannot identify "
     "all three Ceredigs’.",
     "Wrth sôn am Santes Hild, dywed Beda fod ei thad Hereric, nai Edwin, yn byw’n alltud sub rege Brettonum Cerdice, wedi ffoi "
     "rhag erledigaeth Æthelfrith; ganed Hild yn 614. Certic yw’r enw yn yr Historia Brittonum (§63); rhydd grŵp Caergrawnt o’i "
     "llawysgrifau Cerdicelmet yn §37, sy’n awgrymu mai Cerdic Elmet, Ceredig Elfed, oedd ei enw (cymharer Madog Elfed). Credai "
     "Plummer (1896) mai ef oedd y Ceretic yn Annales Cambriae, 616, ychydig flynyddoedd yn rhy gynnar (Lloyd, Chadwick); gan i "
     "Edwin ddod i’r orsedd yn 617, awgryma Bartrum tua 620. Mewn triawd perchennog Gwelwgan Gohoewgein, un o’r tri Gorderchfarch, "
     "yw Ceredig ap Gwallog, a Morfran ail Tegid biau’r march mewn fersiwn cynharach; efallai i Elfed ddechrau, fel Catraeth, "
     "drwy ymwthiad Gwŷr y Gogledd, yn enwedig llinach Coel: fel y cerfiodd Urien Gatraeth yn Deifr, efallai i Wallog gerfio "
     "Elfed; credai Loth mai ef efallai oedd Ceredig y Gododdin; ‘mewn gwirionedd ni allwn uniaethu’r tri Cheredig’.")
_wcd("f34b-wcd-gwallog", "Gwallog ap Lleenog", "1240000",
     "Two poems in the Book of Taliesin, probably Taliesin’s own: the first mainly a list of Gwallog’s battles; the second says "
     "‘From Caer Glud (Dumbarton) to Caer Garadawg … O Gwallawg, all the kings are silent and peaceful’ and ‘he was named a judge "
     "over Elmet’, evidence that his kingdom was Elfed; Gwallog and his son Ceredig probably carved out Elfed as Urien conquered "
     "Catraeth, and Ceredig probably succeeded him there. Moliant Cadwallawn seems to connect him with ‘the sorrow of Catraeth, "
     "great and renowned’, perhaps an allusion to Aneirin, perhaps Gwallog’s nephew. Bonedd y Saint makes his daughter Onnen Grec "
     "mother of St Elaeth by Meurig ab Idno. Variant triads make him one of the Three Battle-Leaders, in Urien’s place. In Geraint "
     "and Enid Arthur goes surety for Edern ap Nudd with Caradog Freichfras, Gwallawc uab Lleenawc, Gwalchmai and many others; in "
     "Geoffrey (HRB IX.12) Galluc of Salisbury is at Arthur’s coronation at Caerleon and is later slain in the last battle between "
     "Arthur and the Romans. The Black Book of Carmarthen spells the father’s name Lleinauc, and Gwallauc ap Lleinauc appears in the last line of several stanzas of one of its poems.",
     "Dwy gerdd yn Llyfr Taliesin, gwaith Taliesin ei hun yn ôl pob tebyg: rhestr o frwydrau Gwallog yw’r gyntaf yn bennaf; dywed "
     "yr ail ‘O Gaer Glud hyd Gaer Garadawg … Gwallawg, mae’r holl frenhinoedd yn ddistaw a heddychlon’ ac ‘a enwyd yn farnwr ar "
     "Elfed’, tystiolaeth mai Elfed oedd ei deyrnas; mae’n debyg i Wallog a’i fab Ceredig gerfio Elfed fel y gorchfygodd Urien "
     "Gatraeth, ac i Geredig ei olynu yno. Ymddengys fod Moliant Cadwallawn yn ei gysylltu â ‘gofid Catraeth, mawr a chlodfawr’, "
     "cyfeiriad at Aneirin efallai, nai Gwallog efallai. Yn ôl Bonedd y Saint ei ferch Onnen Grec oedd mam Sant Elaeth i Feurig ab "
     "Idno. Mewn fersiynau eraill o’r trioedd mae’n un o’r Tri Chadfarchog, yn lle Urien. Yn Geraint ac Enid aiff Arthur yn feichiau "
     "dros Edern ap Nudd gyda Charadog Freichfras, Gwallawc uab Lleenawc, Gwalchmai a llawer eraill; gan Sieffre (HRB IX.12) mae "
     "Galluc o Salisbury yng nghoroni Arthur yng Nghaerllion, a lleddir ef wedyn ym mrwydr olaf Arthur yn erbyn y Rhufeiniaid. Sillafa Llyfr Du Caerfyrddin enw’r tad yn Lleinauc, ac ymddengys Gwallauc ap Lleinauc yn llinell olaf sawl pennill yn un o’i gerddi.")
_wcd("f34b-wcd-dwywai", "Dwywai ferch Lleenog; Lleenog", "865000",
     "By Bonedd y Saint Dwywai daughter of Lleenog was the mother of St Deiniol; ‘the song of the son of Dwywei’ is mentioned in "
     "the Gododdin of Aneirin, which has led to the suggestion that she was the mother of Aneirin. Of Lleenog, father of Gwallog: "
     "the archaic spelling Lleenawc appears in Bonedd y Saint and the Book of Taliesin, always as the name of Gwallog’s father; "
     "nothing is known about Lleenog.",
     "Yn ôl Bonedd y Saint Dwywai ferch Lleenog oedd mam Sant Deiniol; sonnir am ‘gerdd mab Dwywei’ yng Ngododdin Aneirin, a "
     "awgrymodd mai hi oedd mam Aneirin. Am Leenog, tad Gwallog: ceir yr hen sillafiad Lleenawc ym Monedd y Saint ac yn Llyfr "
     "Taliesin, bob amser fel enw tad Gwallog; ni wyddys dim am Leenog.")
_wcd("f34b-wcd-elaeth", "Elaeth Frenin ap Meurig", "950000",
     "The saint of Amlwch in Anglesey, commemorated on 10 November; by Bonedd y Saint the son of Meurig ab Idno by Onnengreg "
     "daughter of Gwallog ap Lleenog.",
     "Sant Amlwch ym Môn, a gofir ar 10 Tachwedd; yn ôl Bonedd y Saint mab Meurig ab Idno o Onnengreg ferch Gwallog ap Lleenog.")
_wcd("f34b-wcd-nudd", "Nudd Hael ap Senyllt; Mordaf Hael ap Serwan", "2070000",
     "The Chirk codex of the laws (about 1200) tells how Nudd Hael, with Mordaf Hael, Rhydderch Hael and Clydno Eidyn, invaded "
     "Arfon to avenge Elidir Mwynfawr. Bonedd y Saint gives his line as Nudd Hael ap Senyllt ap Cedig, so that he was first "
     "cousin to Rhydderch Hael and Mordaf Hael; evidently a prince of North Britain, though not named in Bonedd Gwŷr y Gogledd, "
     "which does give the ancestry of Mordaf ap Serwan. Two sons, Dingad and Dryon. The Yarrow stone was once thought to be set up "
     "to the sons of ‘Nodus Liberalis’; a new reading appeared in 1957, and Jackson and Radford agreed on the translation and dated "
     "it to the early sixth century, too early for sons of Nudd Hael, though it could refer to earlier members of the same family.",
     "Mae Llyfr Cyfraith y Waun (tua 1200) yn adrodd sut y goresgynnodd Nudd Hael, gyda Mordaf Hael, Rhydderch Hael a Chlydno "
     "Eidyn, Arfon i ddial Elidir Mwynfawr. Rhydd Bonedd y Saint ei ach fel Nudd Hael ap Senyllt ap Cedig, felly roedd yn gefnder "
     "cyfan i Rydderch Hael a Mordaf Hael; tywysog o Ogledd Prydain yn amlwg, er nad yw ym Monedd Gwŷr y Gogledd, sy’n rhoi ach "
     "Mordaf ap Serwan. Dau fab, Dingad a Dryon. Credid unwaith i garreg Yarrow gael ei chodi i feibion ‘Nodus Liberalis’; "
     "cyhoeddwyd darlleniad newydd yn 1957, a chytunodd Jackson a Radford ar y cyfieithiad a’i dyddio i ddechrau’r chweched ganrif, "
     "yn rhy gynnar i feibion Nudd Hael, er y gallai gyfeirio at aelodau cynharach o’r un teulu.")
_wcd("f34b-wcd-dingad", "Dingad ap Nudd Hael; Dryon ap Nudd; Baglan, Eleri, Lleuddad, Tyfriog and Tygwy ap Dingad", "830000",
     "A triad makes the retinue of Dryon one of the Three Noble Retinues, another version that of Dreon Lew at Rhodwydd Arderydd. "
     "Dingad married Tenoi daughter of Lleuddun Luyddog of Dinas Eidyn, and Bonedd y Saint makes him father of Lleuddad, Baglan, "
     "Eleri, Tygwy and Tyfriog; a late Life calls him king of Bryn Buga (Usk) with twelve children, improbable for a man of the "
     "North. Baglan’s foundation is Llanfaglan in Arfon. Lleuddad ‘in Enlli’ went to Bardsey, where Cadfan was abbot, became a "
     "monk, and Cadfan, about to die, nominated him to succeed him; Lewis Glyn Cothi wrote a cywydd in his honour. Eleri is the "
     "saint of Gwytherin in Rhufoniog; by Robert of Shrewsbury’s Life of St Winifred he was abbot there while his mother Tenoi was "
     "abbess, Gwenfrewy then came to Gwytherin, and he buried her there. Tyfriog is the saint of Llandyfriog and Tygwy of "
     "Llandygwydd, both in Ceredigion.",
     "Mewn triawd mae gosgordd Dryon yn un o’r Tair Gosgordd Fonheddig, ac mewn fersiwn arall gosgordd Dreon Lew yn Rhodwydd "
     "Arderydd. Priododd Dingad â Thenoi ferch Lleuddun Luyddog o Ddinas Eidyn, a gwna Bonedd y Saint ef yn dad Lleuddad, Baglan, "
     "Eleri, Tygwy a Thyfriog; geilw Buchedd ddiweddar ef yn frenin Bryn Buga gyda deuddeg o blant, peth annhebygol i ŵr o’r "
     "Gogledd. Llanfaglan yn Arfon yw sefydliad Baglan. Aeth Lleuddad ‘yn Enlli’ i Enlli, lle’r oedd Cadfan yn abad, a dod yn fynach, "
     "ac enwodd Cadfan, ac yntau ar fin marw, ef yn olynydd iddo; canodd Lewis Glyn Cothi gywydd iddo. Eleri yw sant Gwytherin yn "
     "Rhufoniog; yn ôl Buchedd Gwenfrewy gan Robert o’r Amwythig roedd yn abad yno a’i fam Tenoi yn abades, daeth Gwenfrewy i "
     "Wytherin bryd hynny, ac ef a’i claddodd yno. Tyfriog yw sant Llandyfriog a Thygwy sant Llandygwydd, y ddwy yng Ngheredigion.")
_wcd("f34b-wcd-rhiainfellt", "Rhieinfellt ferch Rhwyth", "2255000",
     "The Historia Brittonum (§57): ‘Oswy had two wives, of whom one was called Riemmelth filia Royth filia Rum’; the modern forms "
     "are Rhieinfellt ferch Rhwyth ap Rhun, and this Rhun is probably Rhun ab Urien. The Chadwicks identified her with Regnmeld in a "
     "list of queens in the Durham Liber Vitae (ed. Henry Sweet, The Oldest English Texts, 1885). Oswy married Eanfled soon after "
     "642 and she was living as joint abbess of Whitby in 685, so she must have been his second wife; Bede mentions only Eanfled. "
     "She may have been heiress to Rheged, which probably became gradually occupied by the English as a result of the marriage, "
     "not by conquest (Kenneth Jackson); she was probably the mother of Alhfrith, king of Deira 655–664.",
     "Yr Historia Brittonum (§57): ‘roedd gan Oswy ddwy wraig, ac un ohonynt a elwid Riemmelth filia Royth filia Rum’; y ffurfiau "
     "diweddar yw Rhieinfellt ferch Rhwyth ap Rhun, a Rhun ab Urien yw’r Rhun hwn yn ôl pob tebyg. Uniaethodd y Chadwickiaid hi â "
     "Regnmeld mewn rhestr o freninesau yn Liber Vitae Durham (gol. Henry Sweet, The Oldest English Texts, 1885). Priododd Oswy ag "
     "Eanfled yn fuan wedi 642 ac roedd hi’n fyw yn gyd-abades Whitby yn 685, felly rhaid mai hi oedd yr ail wraig; Eanfled yn unig "
     "a enwa Beda. Efallai mai hi oedd aeres Rheged, a ddaeth yn raddol i ddwylo’r Saeson o ganlyniad i’r briodas, nid drwy goncwest "
     "(Kenneth Jackson); hi yn ôl pob tebyg oedd mam Alhfrith, brenin Deifr 655–664.")
_wcd("f34b-wcd-rhun", "Rhun ab Urien Rheged", "2300000",
     "The Historia Brittonum (§63) says that Rum map Urbgen baptised Edwin of Northumbria, repeated in the Annales Cambriae under "
     "626; Bede gives the baptism in 627 to Paulinus, and we can assume that Rhun at least aided him and possibly did the actual "
     "baptising; it has also been suggested that he baptised Edwin while in exile in Gwynedd. The Chartres fragment of the "
     "Historia Brittonum is headed ‘Here begin excerpts of the son of Urien found in the book of St Germanus’, generally agreed to "
     "be Rhun. In the Llywarch Hen poetry Llywarch, after the death of Urien, speaks of presents given him by Rhun, most naturally "
     "Rhun ab Urien; a poem about Mechydd ap Llywarch Hen refers to Owain Rheged and to ‘Rhun’s fight with another hero’, probably the son of Urien. Kenneth Jackson: if Rhun fought with his father against Bernicia in his youth, he could have entered the church in his old age. The Hanesyn Hen tract includes Rhun in its list of the sons of Urien.",
     "Dywed yr Historia Brittonum (§63) mai Rum map Urbgen a fedyddiodd Edwin o Northumbria, ac fe’i hailadroddir yn Annales "
     "Cambriae dan 626; rhydd Beda’r bedydd yn 627 i Paulinus, a gallwn dybio i Run o leiaf ei gynorthwyo, ac efallai mai ef a "
     "fedyddiodd mewn gwirionedd; awgrymwyd hefyd iddo fedyddio Edwin pan oedd yn alltud yng Ngwynedd. Pennawd darn Chartres o’r "
     "Historia Brittonum yw ‘Yma y dechreua dyfyniadau mab Urien a gafwyd yn llyfr Sant Garmon’, a chytunir yn gyffredinol mai Rhun "
     "yw hwn. Ym marddoniaeth Llywarch Hen sonia Llywarch, wedi marw Urien, am roddion a gafodd gan Run, Rhun ab Urien yn fwyaf naturiol; mae cerdd am Fechydd ap Llywarch Hen yn cyfeirio at Owain Rheged ac at ‘ymladd Rhun ag arwr arall’, mab Urien yn ôl pob tebyg. Kenneth Jackson: os ymladdodd Rhun gyda’i dad yn erbyn Brynaich yn ei ieuenctid, gallai fod wedi mynd i’r eglwys yn ei henaint. Mae tract Hanesyn Hen yn cynnwys Rhun yn ei restr o feibion Urien.")
_wcd("f34b-wcd-elian", "Elian Geimiad, St", "980000",
     "The saint of Llaneilian in Môn and Llaneilian in Rhos; owing to confusion with St Hilary of Poitiers his festival appears in "
     "the Welsh Calendars as 13 January, but wakes were held in August.",
     "Sant Llaneilian ym Môn a Llaneilian yn Rhos; oherwydd cymysgu â Sant Hilari o Poitiers ymddengys ei ŵyl yn y calendrau "
     "Cymreig ar 13 Ionawr, ond cynhelid y gwyliau mabsant ym mis Awst.")
_wcd("f34b-wcd-llacheu", "Llacheu ab Arthur", "1630000",
     "Bleddyn Fardd (about 1270): ‘as Llacheu was slain below Llechysgar’; Lewis Morris said Llechysgar was the site of the court "
     "of Madog ap Maredudd of Powys, and Ifor Williams agreed. In the margin of Gwyneddon 3 beside this line: ‘Llacheu was son of "
     "Arthur. He was slain at Llongborth’, the last sentence crossed out; the same text and gloss in BL Add. MS 14,866, written by "
     "David Johns in 1587, not crossed out; quoted by Lewis Morris and stated by William Owen Pughe in his Cambrian Biography "
     "(1803), so the idea that he was slain at Llongborth was popularised. Two streams near Caerleon-on-Usk named Lechou and Amir "
     "in the Book of Llandaf correspond to Llacheu and Amhar, two sons of Arthur (Wade-Evans); Lechou is named again in the same book. The idea of Llongborth perhaps came from identifying the place with Portsmouth, and the battle with the Anglo-Saxon Chronicle’s entry for 501, when Port and his sons landed at Portsmouth and slew a young Briton of very high rank.",
     "Bleddyn Fardd (tua 1270): ‘Val e llas Llachev îs Llechysgar’; dywedodd Lewis Morris mai Llechysgar oedd safle llys Madog ap "
     "Maredudd o Bowys, a chytunodd Ifor Williams. Yn ymyl Gwyneddon 3 wrth y llinell hon: ‘Llacheu fu … mab Arthur, ef a las yn "
     "Llongborth’, a’r frawddeg olaf wedi’i chroesi allan; yr un testun a’r nodyn yn BL Add. MS 14,866, a ysgrifennwyd gan David "
     "Johns yn 1587, heb ei groesi; fe’i dyfynnwyd gan Lewis Morris a’i nodi gan William Owen Pughe yn ei Cambrian Biography (1803), "
     "ac felly lledodd y syniad iddo gael ei ladd yn Llongborth. Mae dwy nant ger Caerllion ar Wysg o’r enw Lechou ac Amir yn Llyfr "
     "Llandaf yn cyfateb i Lacheu ac Amhar, dau fab Arthur (Wade-Evans); enwir Lechou eto yn yr un llyfr. Efallai i syniad Llongborth darddu o uniaethu’r lle â Portsmouth, a’r frwydr â chofnod Cronicl yr Eingl-Sacsoniaid am 501, pan laniodd Port a’i feibion yn Portsmouth a lladd Brython ifanc o dras uchel iawn.")
_wcd("f34b-wcd-menw", "Menw ap Teirgwaedd; Menwaedd of Arllechwedd; Coll ap Collfrewy", "1910000",
     "Menw is named by Dafydd ap Gwilym, Iolo Goch, and by Cynddelw as Mynw. Menwaedd of Arllechwedd is called one of the Three "
     "Battle-Horsemen, and in another version Menedd, one of the Three Favourites of Arthur’s Court; the name is reminiscent of "
     "Menw ap Teirgwaedd, which suggests the two are ultimately identical (TYP p.458), and following John Rhŷs Menwaedd can be "
     "translated ‘Little-Cry’. In the triad of Coll ap Collfrewy the sow Henwen at Rhiw Gyferthwch in Eryri dropped a wolf-cub and "
     "an eagle-chick; the wolf was given to Menwaedd of Arllechwedd and became known as Menwaedd’s Wolf.",
     "Enwir Menw gan Ddafydd ap Gwilym, Iolo Goch, a chan Gynddelw fel Mynw. Gelwir Menwaedd o Arllechwedd yn un o’r Tri "
     "Chadfarchog, ac mewn fersiwn arall Menedd, un o Dri Thlws Llys Arthur; mae’r enw’n debyg i Menw ap Teirgwaedd, sy’n awgrymu "
     "mai’r un ydynt yn y bôn (TYP t.458), ac yn ôl John Rhŷs gellir trosi Menwaedd yn ‘Bychan-Waedd’. Yn nhriawd Coll ap Collfrewy "
     "bwriodd yr hwch Henwen genau blaidd a chyw eryr yn Rhiw Gyferthwch yn Eryri; rhoddwyd y blaidd i Fenwaedd o Arllechwedd, a’i "
     "alw’n Flaidd Menwaedd.")
_c("f34b-guest-cul2", ("Culhwch and Olwen, trans. Guest", "Culhwch ac Olwen, cyf. Guest"),
   "Kilhwch and Olwen, part two: the castle of Yspaddaden Penkawr (Lady Charlotte Guest’s translation)",
   ("Lady Charlotte Guest, The Mabinogion, 1849, at maryjones.us",
    "Lady Charlotte Guest, The Mabinogion, 1849, yng nghasgliad Mary Jones"),
   ("Before the castle they saw a boundless flock of sheep and a herdsman on a mound, with a shaggy mastiff larger than a steed "
    "nine winters old, which burnt the dead trees and bushes with its breath; Kai bade Gwrhyr go and salute the man; Menw son of "
    "Teirgwaedd said, ‘Fear not to go thither, for I will cast a spell upon the dog, so that he shall injure no one’; the herdsman "
    "was Custennin son of Dyfnedig, brother of Yspaddaden Penkawr.",
    "O flaen y gaer gwelsant braidd diderfyn o ddefaid a bugail ar dwmpath, gyda gafaelgi blewog mwy na march naw gaeaf oed, a "
    "losgai’r coed a’r prysgwydd crin â’i anadl; gofynnodd Cai i Wrhyr fynd i gyfarch y gŵr; dywedodd Menw fab Teirgwaedd, ‘Paid ag "
    "ofni mynd yno, oherwydd bwriaf hud ar y ci fel na wnaiff niwed i neb’; y bugail oedd Custennin fab Dyfnedig, brawd Ysbaddaden "
    "Bencawr."),
   "https://www.maryjones.us/ctexts/culhwch2.html")
_c("f34b-lbs-elian", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, pp. 435–440: S. Elian, Confessor",
   ("S. Baring-Gould and John Fisher, The Lives of the British Saints, vol. II, Honourable Society of Cymmrodorion, 1908",
    "S. Baring-Gould a John Fisher, The Lives of the British Saints, cyf. II, Anrhydeddus Gymdeithas y Cymmrodorion, 1908"),
   ("Elian Geimiad was son of Alltu Redegog ab Carcludwys ab Cyngu ab Yspwys ab Cadrod Calchfynydd; his mother is given as Tegfan "
    "and as Cenaf, daughters of Tewdwr Mawr; he was brother to S. Tegfan of Anglesey. The name is most probably from the Latin "
    "Aelianus; in Anglesey it is pronounced Eilian, the correct literary form, but always Elian in the pedigrees, a difference of "
    "dialect, as Anglesey ceiniog and ceiliog become ceniog and celiog in Denbighshire. His epithet Ceimiad has been changed into "
    "Cannaid, ‘the Bright’, to answer to Hilarius; he is constantly confused with S. Hilary of Poitiers, and the Life of Cybi, who "
    "met Elian on the Continent, makes Cybi associate with Hilary there. Late copies in Latin and Welsh of the grant, ‘Charter "
    "Elian’, cannot be copies of the original; it is said to have been confirmed by Edward IV in 1465; the bounds of the hart’s "
    "run: Dulas his Hill, the Mountain of Yngen, Gorsedd Reigitt, Bodnerrey, the Hart’s Leap, Llam y Carw, and thence across the "
    "sea to Porth Ychen. Tradition says the doe leapt a chasm, hence Llam y Carw; the marks of the oxen’s feet were shown in the "
    "rocks where he landed, and the doe’s story was in painted glass in a church window. Caswallon had a residence in Creuddin on "
    "the Conwy, near which Elian founded Llanelian. The chapel was called the Myfyr, the Place of Meditation, with a place for a "
    "small bell; people at the wake crawled into the shrine, and whoever could turn within it would be cured. Those who bathed in "
    "the well offered in the Cyff, opened once a year on St Thomas’s Day; the farms of Tan y Fynwent in Llaneilian and Gwenithfryn "
    "in Llanfechell were bought with the offerings and their rents kept church and chapel in repair, and later the offerings went "
    "to the poor. The altar is dated 1634; a painting of the saint at prayer by a seventeenth-century Italian artist hung on the "
    "west wall.",
    "Roedd Elian Geimiad yn fab i Alltu Redegog ab Carcludwys ab Cyngu ab Yspwys ab Cadrod Calchfynydd; rhoddir ei fam fel Tegfan "
    "ac fel Cenaf, merched Tewdwr Mawr; roedd yn frawd i Sant Tegfan o Fôn. O’r Lladin Aelianus y daw’r enw yn ôl pob tebyg; ym Môn "
    "fe’i hynganir yn Eilian, y ffurf lenyddol gywir, ond Elian bob amser yn yr achau, gwahaniaeth tafodiaith, fel y daw ceiniog a "
    "ceiliog Môn yn ceniog a celiog yn sir Ddinbych. Newidiwyd ei epithet Ceimiad yn Cannaid i gyfateb i Hilarius; cymysgir ef yn "
    "gyson â Sant Hilari o Poitiers, ac yn Muchedd Cybi, a gyfarfu ag Elian ar y Cyfandir, gwneir i Gybi gyfeillachu â Hilari yno. "
    "Ni all copïau diweddar Lladin a Chymraeg o’r rhodd, ‘Siarter Elian’, fod yn gopïau o’r gwreiddiol; dywedir i Edward IV ei "
    "chadarnhau yn 1465; ffiniau rhediad yr hydd: bryn Dulas, mynydd Yngen, Gorsedd Reigitt, Bodnerrey, Llam y Carw, ac oddi yno dros "
    "y môr i Borth Ychen. Dywed traddodiad i’r ewig neidio hollt, ac felly Llam y Carw; dangosid olion traed ei ychen yn y creigiau "
    "lle glaniodd, ac roedd hanes yr ewig mewn gwydr lliw yn ffenestr yr eglwys. Roedd gan Gaswallon lys yn y Creuddin ar lan "
    "Conwy, a gerllaw sefydlodd Elian Lanelian. Y Myfyr oedd enw’r capel, gyda lle i gloch fach; ymlusgai pobl i’r gysegrfa yn y "
    "wylmabsant, a phwy bynnag a allai droi ynddi a iachâi. Rhoddai’r rhai a ymdrochai yn y ffynnon eu hoffrwm yn y Cyff, a agorid "
    "unwaith y flwyddyn ar Ddydd Sant Tomos; prynwyd ffermydd Tan y Fynwent yn Llaneilian a Gwenithfryn yn Llanfechell â’r offrymau, "
    "a’u rhenti’n cynnal yr eglwys a’r capel, ac wedyn rhoddid yr offrymau i’r tlodion. Mae’r allor wedi’i dyddio 1634; roedd darlun "
    "o’r sant yn gweddïo gan arlunydd Eidalaidd o’r ail ganrif ar bymtheg ar y mur gorllewinol."),
   "https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt")
_c("f34b-lloyd2-cyfeiliog", ("Lloyd, History of Wales II", "Lloyd, History of Wales II"),
   "A History of Wales, vol. II, pp. 509, 533, 553 and 599", _LL_BY,
   ("In 1162 Owain was in possession of Cyfeiliog and its castle of Tafolwern; Hywel ab Ieuaf of Arwystli took the castle by "
    "surprise but was driven out by the prince of Gwynedd. The poetic movement of the age influenced men of action: skill on the "
    "harp was widely spread, each uchelwr had a harp among his most valuable possessions, and Hywel ab Owain Gwynedd and Owain "
    "Cyfeiliog were among the singers of the age. At the council of Oxford in 1177 nearly every Welsh prince met the king; from "
    "Powys came Owain Cyfeiliog, well known at the English court for his ready wit and highly esteemed by his people as a just and "
    "enlightened ruler. On 22 July 1170 a colony of Whitland was settled on a site given by Owain in Ystrad Marchell, and the "
    "abbey received lands in Penllyn, Edeyrnion and Cyfeiliog, where the grange of Talerddig lay among the broad grazing-grounds "
    "around the head waters of the Severn.",
    "Yn 1162 roedd Cyfeiliog a’i chastell, Tafolwern, ym meddiant Owain; cipiodd Hywel ab Ieuaf o Arwystli y castell yn ddirybudd "
    "ond fe’i gyrrwyd allan gan dywysog Gwynedd. Dylanwadodd mudiad barddol yr oes ar wŷr y cleddyf: roedd medr ar y delyn yn "
    "gyffredin, roedd gan bob uchelwr delyn ymhlith ei bethau gwerthfawrocaf, ac roedd Hywel ab Owain Gwynedd ac Owain Cyfeiliog "
    "ymhlith beirdd yr oes. Yng nghyngor Rhydychen yn 1177 cyfarfu bron pob tywysog Cymreig â’r brenin; o Bowys daeth Owain "
    "Cyfeiliog, yn adnabyddus yn y llys Seisnig am ei ffraethineb parod ac yn uchel ei barch gan ei bobl fel rheolwr cyfiawn a "
    "goleuedig. Ar 22 Gorffennaf 1170 sefydlwyd cangen o Hendy-gwyn ar safle a roddodd Owain yn Ystrad Marchell, a chafodd yr abaty "
    "diroedd ym Mhenllyn, Edeirnion a Chyfeiliog, lle safai grange Talerddig ymysg y porfeydd eang o gylch blaenau Hafren."),
   _LL2)

# ---------- pages ----------
ADD["person:asser"] = dict(
    en=[
        "## A Cymro’s Map of Wessex",
        "Stevenson’s edition lets us hear Asser’s own voice, and again and again it is the voice of a man of Dyfed. When he names a place in the lands of Alfred, he often gives its name in the British tongue as well, the Cymraeg of his day.[[cite:f34b-asser-names]]",
        "The island of Thanet, he writes, is called Ruim in Welsh. The country round Wareham, which the Saxons called Thornsæta, is Durngueir. Exeter, Exanceastre to the Saxons, is Cairwisc, and Cirencester is Cairceri. The great forest of Selwood, where Alfred gathered the men of Somerset, Wiltshire and Hampshire before the battle of Edington, is Coit Maur, the great wood.[[cite:f34b-asser-names]]",
        "He even tells his readers what the Welsh called Alfred’s own people. In the line of the king’s forefathers he names Gewis, ‘from whom the Welsh name all that people Gegwis’.[[cite:f34b-asser-names]] To Asser the old British names still lay under the English ones, and through his book they were kept for every reader of Alfred’s story.",
        "## Strangers at a King’s Court",
        "Asser was not the only man from beyond Wessex at Alfred’s side. He writes that Franks, Frisians, Gauls, Welsh, Irish and Bretons, noble and simple, came of their own will under the king’s lordship, and that Alfred ruled, loved and honoured them all, and gave them wealth and power, as if they had been his own people.[[cite:f34b-asser-76]]",
        "Among them the scholar of St Davids stood high. Sir John Edward Lloyd saw Asser as in every way a child of the Welsh monasteries: brought up in the famous house of Dewi, he rose there from scholar to priest and to the highest rank the place could give. It is to the credit of St Davids, Lloyd wrote, that when Alfred set out to bring learning back to Wessex, a man like Asser was there to be found.[[cite:f16c-lloyd1-asser]]",
        "So the first life of an English king was the work of a Cymro, trained in the oldest school of learning in Wales, who never forgot the names his own people gave to the land.",
    ],
    cy=[
        "## Map Cymro o Wessex",
        "Mae argraffiad Stevenson yn gadael i ni glywed llais Asser ei hun, a dro ar ôl tro llais gŵr o Ddyfed ydyw. Pan enwa le yn nhiroedd Alfred, mae’n aml yn rhoi ei enw yn yr iaith Frythoneg hefyd, Cymraeg ei oes.[[cite:f34b-asser-names]]",
        "Ruim, meddai, yw enw ynys Thanet yn Gymraeg. Durngueir yw’r wlad o gwmpas Wareham, a alwai’r Sacsoniaid yn Thornsæta. Cairwisc yw Caerwysg, Exanceastre i’r Sacsoniaid, a Cairceri yw Cirencester. Coit Maur, y coed mawr, yw fforest fawr Selwood, lle y casglodd Alfred wŷr Gwlad yr Haf, Wiltshire a Hampshire cyn brwydr Edington.[[cite:f34b-asser-names]]",
        "Mae hyd yn oed yn dweud wrth ei ddarllenwyr beth a alwai’r Cymry bobl Alfred ei hun. Yn llinach hynafiaid y brenin enwa Gewis, ‘yr enwa’r Cymry’r holl bobl honno Gegwis ar ei ôl’.[[cite:f34b-asser-names]] I Asser roedd yr hen enwau Brythoneg yn dal i orwedd dan y rhai Saesneg, a thrwy ei lyfr fe’u cadwyd i bob un a ddarllenai hanes Alfred.",
        "## Dieithriaid yn llys brenin",
        "Nid Asser oedd yr unig ŵr o’r tu hwnt i Wessex wrth ochr Alfred. Ysgrifenna fod Ffranciaid, Ffrisiaid, Galiaid, Cymry, Gwyddyl a Llydawyr, bonedd a gwreng, wedi dod o’u gwirfodd dan arglwyddiaeth y brenin, a bod Alfred wedi eu rheoli, eu caru a’u hanrhydeddu oll, a rhoi iddynt gyfoeth a grym, fel pe baent ei bobl ei hun.[[cite:f34b-asser-76]]",
        "Yn eu plith safai ysgolhaig Tyddewi yn uchel. Gwelai Syr John Edward Lloyd Asser ym mhob ffordd yn blentyn i fynachlogydd Cymru: fe’i magwyd yn nhŷ enwog Dewi, a chododd yno o ysgolhaig i offeiriad ac i’r safle uchaf y gallai’r lle ei roi. Mae’n glod i Dyddewi, meddai Lloyd, pan aeth Alfred ati i adfer dysg yn Wessex, fod gŵr fel Asser i’w gael yno.[[cite:f16c-lloyd1-asser]]",
        "Felly gwaith Cymro oedd buchedd gyntaf brenin o Sais, gŵr a hyfforddwyd yn ysgol ddysg hynaf Cymru, na anghofiodd erioed yr enwau a roddodd ei bobl ei hun i’r tir.",
    ],
)

ADD["person:ceredig-ap-gwallog"] = dict(
    en=[
        "## A Shelter for an Exile",
        "The stone of Aliortus shows that men of Elfed were known far from their own valleys, and Bede shows how far the name of their king travelled. In his account of the abbess Hild, Bede says that her father Hereric was living in exile ‘under Cerdic, king of the Britons’, at the time she was born.[[cite:f34b-wcd-ceredig]]",
        "Hereric was a nephew of Edwin. He had fled from the persecutions of Æthelfrith of Northumbria and found a refuge in the British kingdom of Elfed. Hild herself was born in AD 614.[[cite:f34b-wcd-ceredig]] So for a time the kingdom of Ceredig sheltered a prince of the very house that would one day drive him from his throne.",
        "## Ceredig Elfed",
        "His name came down in more than one form. The History of the Britons spells it Certic when it tells of his fall. In one group of its manuscripts, the Cambridge group, the name of an interpreter of Gwrtheyrn is written Cerdicelmet, a slip that came from mixing him up with the king of Elmet. Yet the slip is useful, wrote Peter Bartrum: it suggests that the king was known as Cerdic Elmet, in modern form Ceredig Elfed, just as another man was called Madog Elfed.[[cite:f34b-wcd-ceredig]]",
        "Charles Plummer, in his edition of Bede in 1896, took him to be the Ceretic whose death the Welsh Annals record in AD 616. That date seemed a few years too early to Sir John Edward Lloyd and to H. M. Chadwick, and since Edwin came to the throne in AD 617, Bartrum suggested about AD 620 for the death of Ceredig.[[cite:f34b-wcd-ceredig]]",
        "## The Horse of Ceredig",
        "The Triads remember Ceredig son of Gwallog too. One of them names the three Lovers’ Horses of the Island of Britain, and Ceredig son of Gwallog is the owner of one of them, Gwelwgan Gohoewgein. In an earlier version of the same triad the horse belonged to Morfran ail Tegid.[[cite:f34b-wcd-ceredig]]",
        "Scholars have long asked whether the Ceredig of the Triads and the king of Elfed were one man, and Bartrum thought the dates fitted well. The French scholar Joseph Loth wondered whether he was rather the Ceredig of the Gododdin, a warrior praised in two of its stanzas as a ‘friend of the arts’.[[cite:f34b-wcd-ceredig,r3a-wcd-ceredig]] All three cannot be the same man; in fact, Bartrum wrote, no one can make all three Ceredigs into one.[[cite:f34b-wcd-ceredig]]",
        "## How Elfed Was Won",
        "If the king and the son of Gwallog are one, the story of Elfed takes shape. H. M. Chadwick and others suggested that the kingdom began in the same way as Catraeth, when the Men of the North, and above all the line of Coel, pushed into the lands of the Angles. As Urien seems to have carved out Catraeth in Deira, so his kinsman Gwallog may have carved out Elfed.[[cite:f34b-wcd-ceredig]]",
        "It was no small country. Its full size is not known, but it took in Barwick-in-Elmet, 6 miles north-east of Leeds, and Sherburn-in-Elmet, 12 miles east of Leeds, and it seems to have covered all or a great part of the West Riding of Yorkshire.[[cite:r3a-wcd-elfed]]",
        "Bartrum thought it probable that Ceredig fought beside his father in that work, and that he followed Gwallog as king of Elfed.[[cite:f34b-wcd-gwallog]] For a generation the son of Gwallog held the hills around Leeds for the Britons. When at last Edwin seized Elmet and drove out its king, the kingdom that father and son had won passed into the hands of Northumbria.[[cite:ho-hb]]",
    ],
    cy=[
        "## Lloches i alltud",
        "Mae carreg Aliortus yn dangos bod gwŷr Elfed yn hysbys ymhell o’u cymoedd eu hunain, a dengys Beda pa mor bell yr aeth enw eu brenin. Yn ei hanes am yr abades Hild, dywed Beda fod ei thad Hereric yn byw’n alltud ‘dan Cerdic, brenin y Brythoniaid’, pan aned hi.[[cite:f34b-wcd-ceredig]]",
        "Nai i Edwin oedd Hereric. Roedd wedi ffoi rhag erledigaeth Æthelfrith o Northumbria a chael lloches yn nheyrnas Frythonig Elfed. Ganed Hild ei hun yn 614 OC.[[cite:f34b-wcd-ceredig]] Felly am gyfnod rhoddodd teyrnas Ceredig gysgod i dywysog o’r union dŷ a fyddai un dydd yn ei yrru o’i orsedd.",
        "## Ceredig Elfed",
        "Daeth ei enw i lawr mewn mwy nag un ffurf. Certic yw’r sillafiad yn Hanes y Brythoniaid pan adrodda am ei gwymp. Mewn un grŵp o’i llawysgrifau, grŵp Caergrawnt, ysgrifennir enw un o gyfieithwyr Gwrtheyrn yn Cerdicelmet, llithriad a ddaeth o’i gymysgu â brenin Elmet. Eto mae’r llithriad yn werthfawr, meddai Peter Bartrum: mae’n awgrymu mai Cerdic Elmet oedd enw’r brenin, Ceredig Elfed yn y ffurf ddiweddar, yn union fel y gelwid gŵr arall yn Fadog Elfed.[[cite:f34b-wcd-ceredig]]",
        "Yn ei argraffiad o Beda yn 1896 credai Charles Plummer mai ef oedd y Ceretic y cofnoda Annales Cambriae ei farw yn 616 OC. Ymddangosai’r dyddiad hwnnw ychydig flynyddoedd yn rhy gynnar i Syr John Edward Lloyd ac i H. M. Chadwick, a chan i Edwin ddod i’r orsedd yn 617 OC, awgrymodd Bartrum tua 620 OC ar gyfer marw Ceredig.[[cite:f34b-wcd-ceredig]]",
        "## March Ceredig",
        "Mae’r Trioedd yn cofio Ceredig fab Gwallog hefyd. Mae un ohonynt yn enwi tri Gorderchfarch Ynys Prydain, a Cheredig fab Gwallog biau un ohonynt, Gwelwgan Gohoewgein. Mewn fersiwn cynharach o’r un triawd Morfran ail Tegid biau’r march.[[cite:f34b-wcd-ceredig]]",
        "Mae ysgolheigion wedi gofyn ers tro ai’r un gŵr oedd Ceredig y Trioedd a brenin Elfed, a chredai Bartrum fod y dyddiadau’n cyd-fynd yn dda. Tybiai’r ysgolhaig Ffrengig Joseph Loth mai ef yn hytrach oedd Ceredig y Gododdin, rhyfelwr a glodforir mewn dau o’i benillion yn ‘gyfaill y celfyddydau’.[[cite:f34b-wcd-ceredig,r3a-wcd-ceredig]] Ni all y tri fod yr un gŵr. Mewn gwirionedd, meddai Bartrum, ni all neb wneud y tri Cheredig yn un.[[cite:f34b-wcd-ceredig]]",
        "## Sut yr enillwyd Elfed",
        "Os yr un yw’r brenin a mab Gwallog, daw hanes Elfed yn gliriach. Awgrymodd H. M. Chadwick ac eraill i’r deyrnas ddechrau yn yr un modd â Chatraeth, pan wthiodd Gwŷr y Gogledd, ac yn anad neb llinach Coel, i diroedd yr Eingl. Fel y cerfiodd Urien Gatraeth yn Deifr, efallai i’w berthynas Gwallog gerfio Elfed.[[cite:f34b-wcd-ceredig]]",
        "Nid gwlad fach mohoni. Ni wyddys ei maint llawn, ond cynhwysai Barwick-in-Elmet, 6 milltir i’r gogledd-ddwyrain o Leeds, a Sherburn-in-Elmet, 12 milltir i’r dwyrain o Leeds, ac ymddengys iddi gwmpasu’r cyfan neu ran fawr o Orllewin Swydd Efrog.[[cite:r3a-wcd-elfed]]",
        "Credai Bartrum ei bod yn debygol i Geredig ymladd wrth ochr ei dad yn y gwaith hwnnw, ac iddo ddilyn Gwallog yn frenin Elfed.[[cite:f34b-wcd-gwallog]] Am genhedlaeth daliodd mab Gwallog y bryniau o gwmpas Leeds dros y Brythoniaid. Pan gipiodd Edwin Elmet o’r diwedd a gyrru ei brenin allan, aeth y deyrnas a enillodd y tad a’r mab i ddwylo Northumbria.[[cite:ho-hb]]",
    ],
)

ADD["person:gwallog"] = dict(
    en=[
        "## The Songs of His Battles",
        "The war against Hussa was only one of Gwallog’s wars, and Taliesin remembered the others. Two poems in the Book of Taliesin, both probably the poet’s own work, are about him. The first is mainly a list of Gwallog’s battles. In the second Taliesin sings that ‘from Caer Glud to Caer Garadawg’, from Dumbarton onwards, ‘all the kings are silent and peaceful’ before him, and that ‘he was named a judge over Elmet’.[[cite:f34b-wcd-gwallog]]",
        "Those words are the best evidence that his kingdom was Elfed. Peter Bartrum thought it probable that Gwallog and his son Ceredig carved out the kingdom in the lands of the enemy, as Urien Rheged had won Catraeth, and that Ceredig ruled there after him.[[cite:f34b-wcd-gwallog]]",
        "## The Kin of Aneirin",
        "Gwallog’s family reached into the poetry of the North in another way too. His sister Dwywai, daughter of Lleenog, was the mother of Saint Deiniol, and the Gododdin of Aneirin speaks of ‘the song of the son of Dwywei’. From this some scholars have suggested that Dwywai was the mother of Aneirin himself.[[cite:f34b-wcd-dwywai]]",
        "If they are right, the poet of Catraeth was Gwallog’s nephew. An old poem in praise of Cadwallon ap Cadfan, Moliant Cadwallawn, seems to join Gwallog’s name to ‘the sorrow of Catraeth, great and renowned’, and Bartrum wondered whether this was a glance at Aneirin, who sang of that battle.[[cite:f34b-wcd-gwallog]] Of their forefather Lleenog nothing more is known. His name, in the old spelling Lleenawc, is found in Bonedd y Saint and the Book of Taliesin, and always as the name of Gwallog’s father.[[cite:f34b-wcd-dwywai]] The Black Book of Carmarthen spells it in a later way, Lleinauc, and in one of its poems the words ‘Gwallauc son of Lleinauc’ close several stanzas.[[cite:f34b-wcd-gwallog]]",
        "## A Daughter and a Royal Saint",
        "Bonedd y Saint, the old pedigrees of the saints of Wales, names a daughter of Gwallog as well, Onnen Grec. She married Meurig ab Idno, and their son was Saint Elaeth Frenin, Elaeth the King, the saint of Amlwch in Môn, who is remembered on 10 November.[[cite:f34b-wcd-gwallog,f34b-wcd-elaeth]] So the blood of the king of Elfed came to Gwynedd, and his grandson is honoured on the north coast of Môn to this day.",
        "The Triads kept raising Gwallog higher. Besides naming him one of the Three Pillars of Battle, later versions of another triad put him among the Three Battle-Leaders of the Island of Britain, in the place that Urien holds in the earlier versions.[[cite:f34b-wcd-gwallog]] His son was not forgotten either: another triad names Ceredig son of Gwallog as the owner of Gwelwgan Gohoewgein, one of the three Lovers’ Horses of the Island of Britain.[[cite:f34b-wcd-ceredig]]",
        "## At the Court of Arthur",
        "In time the writers of Wales brought Gwallog to the court of Arthur. In Geraint and Enid, when Edern son of Nudd comes to Arthur’s court after his defeat by Geraint, the Welsh writer adds a passage of his own: Arthur himself stands surety for Edern, together with Caradog Freichfras, Gwallawg son of Lleenawg, Gwalchmai and many others.[[cite:f34b-wcd-gwallog]]",
        "Geoffrey of Monmouth knew him as Galluc of Salisbury, one of the great men at Arthur’s crowning at Caerleon, who fell at last in Arthur’s final battle against the Romans.[[cite:f34b-wcd-gwallog]] So the king who had held Elfed against the Angles came to stand beside Arthur, among the heroes the Cymry never forgot.",
    ],
    cy=[
        "## Caneuon ei frwydrau",
        "Dim ond un o ryfeloedd Gwallog oedd y rhyfel yn erbyn Hussa, a chofiodd Taliesin y lleill. Mae dwy gerdd yn Llyfr Taliesin, gwaith y bardd ei hun yn ôl pob tebyg, amdano. Rhestr o frwydrau Gwallog yw’r gyntaf yn bennaf. Yn yr ail cân Taliesin fod ‘o Gaer Glud hyd Gaer Garadawg’, o Ddinas y Brythoniaid ymlaen, ‘yr holl frenhinoedd yn ddistaw a heddychlon’ ger ei fron, ac ‘a enwyd yn farnwr ar Elfed’.[[cite:f34b-wcd-gwallog]]",
        "Y geiriau hynny yw’r dystiolaeth orau mai Elfed oedd ei deyrnas. Credai Peter Bartrum ei bod yn debygol i Wallog a’i fab Ceredig gerfio’r deyrnas yn nhiroedd y gelyn, fel yr enillodd Urien Rheged Gatraeth, ac i Geredig deyrnasu yno ar ei ôl.[[cite:f34b-wcd-gwallog]]",
        "## Perthnasau Aneirin",
        "Cyrhaeddodd teulu Gwallog farddoniaeth y Gogledd mewn ffordd arall hefyd. Ei chwaer Dwywai ferch Lleenog oedd mam Sant Deiniol, ac mae Gododdin Aneirin yn sôn am ‘gerdd mab Dwywei’. O hyn mae rhai ysgolheigion wedi awgrymu mai Dwywai oedd mam Aneirin ei hun.[[cite:f34b-wcd-dwywai]]",
        "Os ydynt yn iawn, nai Gwallog oedd bardd Catraeth. Ymddengys fod hen gerdd i Gadwallon ap Cadfan, Moliant Cadwallawn, yn cysylltu enw Gwallog â ‘gofid Catraeth, mawr a chlodfawr’, a thybiai Bartrum tybed ai cyfeiriad at Aneirin, a ganodd am y frwydr honno, oedd hyn.[[cite:f34b-wcd-gwallog]] Am eu hynafiad Lleenog ni wyddys dim rhagor. Ceir ei enw, yn yr hen sillafiad Lleenawc, ym Monedd y Saint ac yn Llyfr Taliesin, a hynny bob amser fel enw tad Gwallog.[[cite:f34b-wcd-dwywai]] Sillafa Llyfr Du Caerfyrddin ef mewn ffordd ddiweddarach, Lleinauc, ac yn un o’i gerddi mae’r geiriau ‘Gwallauc fab Lleinauc’ yn cloi sawl pennill.[[cite:f34b-wcd-gwallog]]",
        "## Merch a sant brenhinol",
        "Mae Bonedd y Saint, hen achau saint Cymru, yn enwi merch i Wallog hefyd, Onnen Grec. Priododd hi â Meurig ab Idno, a’u mab oedd Sant Elaeth Frenin, sant Amlwch ym Môn, a gofir ar 10 Tachwedd.[[cite:f34b-wcd-gwallog,f34b-wcd-elaeth]] Felly daeth gwaed brenin Elfed i Wynedd, ac anrhydeddir ei ŵyr ar arfordir gogleddol Môn hyd heddiw.",
        "Dal i godi Gwallog yn uwch a wnâi’r Trioedd. Yn ogystal â’i enwi’n un o Dri Phost Cad, mae fersiynau diweddarach o driawd arall yn ei osod ymhlith Tri Chadfarchog Ynys Prydain, yn y lle sydd gan Urien yn y fersiynau cynharach.[[cite:f34b-wcd-gwallog]] Ni anghofiwyd ei fab chwaith: mae triawd arall yn enwi Ceredig fab Gwallog yn berchen Gwelwgan Gohoewgein, un o dri Gorderchfarch Ynys Prydain.[[cite:f34b-wcd-ceredig]]",
        "## Yn llys Arthur",
        "Ymhen amser daeth awduron Cymru â Gwallog i lys Arthur. Yn Geraint ac Enid, pan ddaw Edern fab Nudd i lys Arthur wedi i Geraint ei drechu, mae’r awdur Cymraeg yn ychwanegu darn o’i eiddo ei hun: Arthur ei hun sy’n mynd yn feichiau dros Edern, ynghyd â Charadog Freichfras, Gwallawg fab Lleenawg, Gwalchmai a llawer eraill.[[cite:f34b-wcd-gwallog]]",
        "Adwaenai Sieffre o Fynwy ef fel Galluc o Salisbury, un o’r gwŷr mawr yng nghoroni Arthur yng Nghaerllion, a syrthiodd o’r diwedd ym mrwydr olaf Arthur yn erbyn y Rhufeiniaid.[[cite:f34b-wcd-gwallog]] Felly daeth y brenin a ddaliodd Elfed yn erbyn yr Eingl i sefyll wrth ochr Arthur, ymhlith yr arwyr na anghofiodd y Cymry fyth.",
    ],
)

ADD["person:nudd-hael"] = dict(
    en=[
        "## The Line of Cedig",
        "The open hand that Gerald saw in Wales had its pattern in the North, in the family of Nudd. The kings who rode south to Arfon were close kin. Bonedd y Saint gives Nudd’s line as Nudd Hael son of Senyllt son of Cedig, which made him a first cousin of Rhydderch Hael and of Mordaf Hael, the two men who stand beside him in the Triad of the Generous Men.[[cite:f34b-wcd-nudd]]",
        "The story of the raid on Arfon is kept in the Chirk Codex of the laws of Gwynedd, written about 1200. It names Nudd Hael, Mordaf Hael, Rhydderch Hael and Clydno Eidyn among the men who came to avenge Elidir Mwynfawr. Mordaf was a son of Serwan, and his ancestry is given in Bonedd Gwŷr y Gogledd, the pedigree of the Men of the North. Nudd is not named there, though he was clearly a prince of North Britain.[[cite:f34b-wcd-nudd]]",
        "## The Stone at Yarrow, Read Again",
        "The Yarrow stone, too, has a story of its own. When scholars first studied it, it was thought to have been raised to the sons of ‘Nodus Liberalis’, Nudd the Generous himself. A new reading of the inscription was printed in 1957, and Kenneth Jackson and Ralegh Radford agreed on its words and dated it to the early sixth century.[[cite:f34b-wcd-nudd]]",
        "That date is too early for the stone to remember sons of Nudd Hael. But, as Peter Bartrum wrote, it could well remember earlier members of the same family, so that the name Nudd and the praise of the ‘generous one’ may have run in this house of the North for generations.[[cite:f34b-wcd-nudd]]",
        "## The Sons of Nudd",
        "Two sons of Nudd are remembered, Dingad and Dryon.[[cite:f34b-wcd-nudd]] A triad counts the retinue of Dryon among the Three Noble Retinues of the Island of Britain, and another version calls it the retinue of Dreon the Brave at Rhodwydd Arderydd.[[cite:f34b-wcd-dingad]]",
        "Dingad married Tenoi, daughter of Lleuddun Luyddog of Dinas Eidyn, and Bonedd y Saint makes him the father of a whole family of saints. A later Life even calls Dingad a king of Bryn Buga, the town of Usk, with twelve children, though Bartrum thought that unlikely for a man of the North.[[cite:f34b-wcd-dingad]]",
        "## The Saints of the House of Nudd",
        "Through Dingad the house of the most generous man of the North gave Wales its saints. Baglan founded Llanfaglan in Arfon. Lleuddad went to Ynys Enlli, Bardsey, where he became a monk under Abbot Cadfan, and Cadfan, before he died, named Lleuddad to follow him. The poet Lewis Glyn Cothi sang a cywydd in his honour.[[cite:f34b-wcd-dingad]]",
        "Eleri is the saint of Gwytherin in Rhufoniog. By the Life of Saint Gwenfrewy written by Robert of Shrewsbury, Eleri was abbot there while his mother Tenoi was abbess; it was then that Gwenfrewy came to Gwytherin, and it was Eleri who buried her there. Tyfriog is the saint of Llandyfriog and Tygwy of Llandygwydd, both in Ceredigion.[[cite:f34b-wcd-dingad]]",
        "So the open hand of Nudd was matched by the faith of his grandsons. When the poets of Wales called a patron ‘a second Nudd’, they praised a man whose family had left its name on churches from Arfon to Ceredigion.",
    ],
    cy=[
        "## Llinach Cedig",
        "Roedd patrwm y llaw agored a welodd Gerallt yng Nghymru yn y Gogledd, yn nheulu Nudd. Roedd y brenhinoedd a farchogodd i’r de i Arfon yn perthyn yn agos. Rhydd Bonedd y Saint ach Nudd fel Nudd Hael fab Senyllt fab Cedig, a’i gwnâi’n gefnder cyfan i Rydderch Hael ac i Fordaf Hael, y ddau ŵr sy’n sefyll wrth ei ochr yn Nhriawd y Tri Hael.[[cite:f34b-wcd-nudd]]",
        "Cedwir hanes y cyrch ar Arfon yn Llyfr Cyfraith y Waun, cyfreithiau Gwynedd, a ysgrifennwyd tua 1200. Mae’n enwi Nudd Hael, Mordaf Hael, Rhydderch Hael a Chlydno Eidyn ymhlith y gwŷr a ddaeth i ddial Elidir Mwynfawr. Mab i Serwan oedd Mordaf, a rhoddir ei ach ym Monedd Gwŷr y Gogledd. Nid enwir Nudd yno, er ei fod yn amlwg yn dywysog o Ogledd Prydain.[[cite:f34b-wcd-nudd]]",
        "## Ailddarllen carreg Yarrow",
        "Mae gan garreg Yarrow hefyd ei hanes ei hun. Pan astudiodd ysgolheigion hi gyntaf, credid iddi gael ei chodi i feibion ‘Nodus Liberalis’, Nudd Hael ei hun. Cyhoeddwyd darlleniad newydd o’r arysgrif yn 1957, a chytunodd Kenneth Jackson a Ralegh Radford ar ei geiriau a’i dyddio i ddechrau’r chweched ganrif.[[cite:f34b-wcd-nudd]]",
        "Mae’r dyddiad hwnnw’n rhy gynnar i’r garreg gofio meibion Nudd Hael. Ond, fel yr ysgrifennodd Peter Bartrum, gallai’n hawdd gofio aelodau cynharach o’r un teulu, fel y gallai’r enw Nudd a chlod yr ‘un hael’ fod wedi rhedeg yn y tŷ hwn o’r Gogledd am genedlaethau.[[cite:f34b-wcd-nudd]]",
        "## Meibion Nudd",
        "Cofir dau fab i Nudd, Dingad a Dryon.[[cite:f34b-wcd-nudd]] Mae triawd yn cyfrif gosgordd Dryon ymhlith Tair Gosgordd Fonheddig Ynys Prydain, a geilw fersiwn arall hi’n osgordd Dreon Lew yn Rhodwydd Arderydd.[[cite:f34b-wcd-dingad]]",
        "Priododd Dingad â Thenoi ferch Lleuddun Luyddog o Ddinas Eidyn, a gwna Bonedd y Saint ef yn dad i deulu cyfan o saint. Mae Buchedd ddiweddarach hyd yn oed yn galw Dingad yn frenin Bryn Buga, gyda deuddeg o blant, er y tybiai Bartrum fod hynny’n annhebygol i ŵr o’r Gogledd.[[cite:f34b-wcd-dingad]]",
        "## Saint tŷ Nudd",
        "Drwy Ddingad rhoddodd tŷ gŵr haelaf y Gogledd ei saint i Gymru. Sefydlodd Baglan Lanfaglan yn Arfon. Aeth Lleuddad i Ynys Enlli, lle daeth yn fynach dan yr Abad Cadfan, ac enwodd Cadfan, cyn marw, Leuddad i’w ddilyn. Canodd y bardd Lewis Glyn Cothi gywydd iddo.[[cite:f34b-wcd-dingad]]",
        "Eleri yw sant Gwytherin yn Rhufoniog. Yn ôl Buchedd Gwenfrewy a ysgrifennodd Robert o’r Amwythig, roedd Eleri yn abad yno a’i fam Tenoi yn abades; bryd hynny y daeth Gwenfrewy i Wytherin, ac Eleri a’i claddodd yno. Tyfriog yw sant Llandyfriog a Thygwy sant Llandygwydd, y ddwy yng Ngheredigion.[[cite:f34b-wcd-dingad]]",
        "Felly cyfatebai ffydd ei wyrion i law agored Nudd. Pan alwai beirdd Cymru noddwr yn ‘ail Nudd’, roeddent yn clodfori gŵr y gadawodd ei deulu ei enw ar eglwysi o Arfon i Geredigion.",
    ],
)

ADD["person:rhiainfellt"] = dict(
    en=[
        "## Mother of a King of Deira",
        "Alhfrith was more than a friend of the Church. He ruled Deira, the southern part of Northumbria, as its king from AD 655 to 664, and Peter Bartrum thought that Rhiainfellt was probably his mother.[[cite:f34b-wcd-rhiainfellt]] If so, a great-great-grandson of Urien Rheged sat on a throne of the Angles, and the patron of Wilfrid and Ripon carried the blood of the Britons of the North.",
        "## The First Wife",
        "Bede, the great historian of Northumbria, names only one wife of Oswiu, Eanflæd. But the dates show which wife came first. Oswiu married Eanflæd soon after AD 642, and she was still living, as joint abbess of Whitby, in AD 685, long after his death. So, Bartrum reasoned, Eanflæd must have been his second wife, and Rhiainfellt the first.[[cite:f34b-wcd-rhiainfellt]]",
        "Her name is pure Cymraeg. The History of the Britons writes it in the old way, Riemmelth daughter of Royth son of Rum; in modern Cymraeg it is Rhieinfellt daughter of Rhwyth son of Rhun, and that Rhun is very probably Rhun son of Urien.[[cite:f34b-wcd-rhiainfellt]] One more record may keep her name. H. M. and N. K. Chadwick identified her with Regnmeld, who appears in a list of queens in the Liber Vitae, the Book of Life, of Durham, printed by Henry Sweet in 1885.[[cite:f34b-wcd-rhiainfellt]] Bede, writing in Northumbria itself, says nothing of her; it is the History of the Britons, the book kept in Wales, that saved the name of the first queen.[[cite:f34b-wcd-rhiainfellt]]",
        "## Her Grandfather Rhun",
        "Rhun son of Urien was a man of the Church as well as a prince. The History of the Britons says that it was Rhun son of Urien who baptised Edwin of Northumbria, and the Welsh Annals repeat it under AD 626. Bede gives the baptism of AD 627 to Paulinus, but Bartrum thought that Rhun at least helped him and may have done the baptising himself; others have suggested that Rhun baptised Edwin earlier, while Edwin was an exile in Gwynedd.[[cite:f34b-wcd-rhun]]",
        "Rhun may even have had a hand in the History itself. The Chartres copy of the History of the Britons begins with a heading that speaks of excerpts ‘of the son of Urien found in the book of Saint Germanus’, and it is generally agreed that this son of Urien is Rhun. In the poems of Llywarch Hen, Llywarch, mourning Urien, remembers the gifts that Rhun gave him.[[cite:f34b-wcd-rhun]] So Rhiainfellt came of a house that served both the sword and the book.",
        "Rhun was a warrior too. The Hanesyn Hen, an old tract of the families of the North, counts him among the sons of Urien, and a poem about Mechydd son of Llywarch Hen speaks of Owain Rheged and of ‘Rhun’s fight with another hero’, most probably the same son of Urien. Kenneth Jackson thought that if Rhun had fought beside his father against Bernicia in his youth, he could well have entered the Church in his old age.[[cite:f34b-wcd-rhun]] So the man who may have baptised a king of Northumbria had once ridden with Urien against the Angles, and his granddaughter in time became the wife of one of their kings.",
        "## How Rheged Passed",
        "Her marriage may have changed the map of Britain. Kenneth Jackson thought that she may have been the heiress of the kingdom of Rheged, and that its lands probably passed gradually to the English as a result of the marriage, not by conquest.[[cite:f34b-wcd-rhiainfellt]] In that view no army carried the lands of Urien into Northumbria. They came to it with the marriage of Rhiainfellt and Oswiu, slowly, as the heiress of Rheged and her children took their place in the royal house of the Angles.[[cite:f34b-wcd-rhiainfellt]]",
        "If Jackson was right, Rheged, the kingdom of Urien and Owain, was not won in battle. It passed instead through a princess of its own royal house, the great-granddaughter of Urien, whose name the Welsh book kept when the English histories forgot it.",
    ],
    cy=[
        "## Mam brenin Deifr",
        "Roedd Alhfrith yn fwy na chyfaill i’r Eglwys. Bu’n frenin Deifr, rhan ddeheuol Northumbria, o 655 hyd 664 OC, a chredai Peter Bartrum mai Rhiainfellt oedd ei fam yn ôl pob tebyg.[[cite:f34b-wcd-rhiainfellt]] Os felly, eisteddai gor-or-ŵyr i Urien Rheged ar un o orseddau’r Eingl, a chariai noddwr Wilfrid a Ripon waed Brythoniaid y Gogledd.",
        "## Y wraig gyntaf",
        "Un wraig yn unig i Oswiu a enwa Beda, hanesydd mawr Northumbria, sef Eanflæd. Ond dengys y dyddiadau pa wraig a ddaeth gyntaf. Priododd Oswiu ag Eanflæd yn fuan wedi 642 OC, ac roedd hi’n fyw o hyd, yn gyd-abades Whitby, yn 685 OC, ymhell wedi ei farw. Felly, rhesymodd Bartrum, rhaid mai Eanflæd oedd ei ail wraig, a Rhiainfellt y gyntaf.[[cite:f34b-wcd-rhiainfellt]]",
        "Cymraeg pur yw ei henw. Mae Hanes y Brythoniaid yn ei ysgrifennu yn yr hen ffordd, Riemmelth ferch Royth fab Rum; yn Gymraeg diweddar Rhieinfellt ferch Rhwyth fab Rhun ydyw, a Rhun fab Urien yw’r Rhun hwnnw yn ôl pob tebyg.[[cite:f34b-wcd-rhiainfellt]] Efallai fod un cofnod arall yn cadw ei henw. Uniaethodd H. M. ac N. K. Chadwick hi â Regnmeld, sy’n ymddangos mewn rhestr o freninesau yn Liber Vitae, Llyfr y Bywyd, Durham, a argraffwyd gan Henry Sweet yn 1885.[[cite:f34b-wcd-rhiainfellt]] Ni ddywed Beda, a ysgrifennai yn Northumbria ei hun, ddim amdani; Hanes y Brythoniaid, y llyfr a gadwyd yng Nghymru, a achubodd enw’r frenhines gyntaf.[[cite:f34b-wcd-rhiainfellt]]",
        "## Ei thaid Rhun",
        "Roedd Rhun fab Urien yn ŵr eglwysig yn ogystal â thywysog. Dywed Hanes y Brythoniaid mai Rhun fab Urien a fedyddiodd Edwin o Northumbria, ac ailadrodda Annales Cambriae hynny dan 626 OC. Rhydd Beda fedydd 627 OC i Paulinus, ond credai Bartrum i Run o leiaf ei gynorthwyo, ac efallai mai ef a fedyddiodd; awgrymodd eraill i Run fedyddio Edwin yn gynharach, pan oedd Edwin yn alltud yng Ngwynedd.[[cite:f34b-wcd-rhun]]",
        "Efallai fod gan Run law yn yr Hanes ei hun. Mae copi Chartres o Hanes y Brythoniaid yn dechrau â phennawd sy’n sôn am ddyfyniadau ‘mab Urien a gafwyd yn llyfr Sant Garmon’, a chytunir yn gyffredinol mai Rhun yw’r mab hwn i Urien. Yng ngherddi Llywarch Hen, mae Llywarch, wrth alaru am Urien, yn cofio’r rhoddion a roddodd Rhun iddo.[[cite:f34b-wcd-rhun]] Felly hanai Rhiainfellt o dŷ a wasanaethai’r cleddyf a’r llyfr fel ei gilydd.",
        "Rhyfelwr oedd Rhun hefyd. Mae Hanesyn Hen, hen dract am deuluoedd y Gogledd, yn ei gyfrif ymhlith meibion Urien, ac mae cerdd am Fechydd fab Llywarch Hen yn sôn am Owain Rheged ac am ‘ymladd Rhun ag arwr arall’, yr un mab i Urien yn ôl pob tebyg. Credai Kenneth Jackson, os ymladdodd Rhun wrth ochr ei dad yn erbyn Brynaich yn ei ieuenctid, y gallai’n hawdd fod wedi mynd i’r Eglwys yn ei henaint.[[cite:f34b-wcd-rhun]] Felly roedd y gŵr a fedyddiodd frenin Northumbria, efallai, wedi marchogaeth unwaith gydag Urien yn erbyn yr Eingl, a daeth ei wyres ymhen amser yn wraig i un o’u brenhinoedd.",
        "## Sut yr aeth Rheged",
        "Efallai i’w phriodas newid map Prydain. Credai Kenneth Jackson efallai mai hi oedd aeres teyrnas Rheged, ac mai’n raddol, o ganlyniad i’r briodas, ac nid drwy goncwest, yr aeth ei thiroedd i ddwylo’r Saeson yn ôl pob tebyg.[[cite:f34b-wcd-rhiainfellt]] Yn ôl y farn honno ni chariodd unrhyw fyddin diroedd Urien i Northumbria. Daethant iddi gyda phriodas Rhiainfellt ac Oswiu, yn araf, wrth i aeres Rheged a’i phlant gymryd eu lle yn nhŷ brenhinol yr Eingl.[[cite:f34b-wcd-rhiainfellt]]",
        "Os oedd Jackson yn iawn, nid mewn brwydr yr enillwyd Rheged, teyrnas Urien ac Owain. Aeth yn hytrach drwy dywysoges o’i thŷ brenhinol ei hun, gor-wyres Urien, y cadwodd y llyfr Cymreig ei henw pan anghofiodd hanesion y Saeson ef.",
    ],
)

ADD["person:eilian"] = dict(
    en=[
        "## Eilian’s Family",
        "The names along the shore keep his memory, and the old pedigrees keep his family. Eilian Geimiad, ‘the Pilgrim’, was the son of Alltu Redegog, of the line of Cadrod Calchfynydd, and his mother is named as Cenaf or Tegfan, a daughter of Tewdwr Mawr. Saint Tegfan of Môn was his brother.[[cite:f34b-lbs-elian]]",
        "His name most probably comes from the Latin Aelianus. In Môn it is said Eilian, which is the proper literary form, but the pedigrees always write Elian. The difference, the authors of The Lives of the British Saints explained, is only one of dialect, just as Môn says ceiniog and ceiliog where Denbighshire says ceniog and celiog.[[cite:f34b-lbs-elian]]",
        "## Eilian and Saint Hilary",
        "Because the two names sound alike, Eilian has long been confused with Saint Hilary of Poitiers. His title Ceimiad was even changed to Cannaid, ‘the Bright’, to match the Latin Hilarius, and the Life of Cybi, which tells of his meeting with Eilian on the Continent, has Cybi keep company with Hilary there as well.[[cite:f34b-lbs-elian]]",
        "The same confusion explains his feast. In the Welsh calendars his day is 13 January, which is Hilary’s day, but the wakes of Eilian were held in August.[[cite:f34b-wcd-elian]]",
        "## The Bounds of the Hart",
        "The story of the running deer was written down too. There are late copies, in Latin and Welsh, of a grant called Charter Elian, said to have been confirmed by Edward IV in 1465, though they cannot be copies of the original. In it the saint is called Hilary, and the land is bounded by the run of a hart: from Dulas hill to the mountain of Yngen, to Gorsedd Reigitt, on through Bodnerrey to the Hart’s Leap, Llam y Carw, and from there across the sea to land at Porth yr Ychen.[[cite:f34b-lbs-elian]]",
        "Tradition says the deer bounded along the coast until it came to a chasm and leapt it, and so the place was called Llam y Carw. The marks of the feet of Eilian’s oxen were shown in the rocks where he landed, and the story of the doe was once kept in painted glass in a window of the church. Cadwallon, it is said, also had a home in Creuddin on the banks of the Conwy, and near it Eilian founded his other church, Llanelian.[[cite:f34b-lbs-elian]]",
        "## The Wake at Llaneilian",
        "At the wake the church was full of people. The saint’s chapel was known as the Myfyr, the place of meditation, and it had a place for a small bell. People crawled into the oak shrine and turned round inside it, for it was believed that whoever could turn within it would be cured of any illness.[[cite:f34b-lbs-elian]]",
        "Those who bathed in the well put their offerings in the Cyff Eilian, which was opened only once a year, on St Thomas’s Day. With the offerings two farms were bought, Tan y Fynwent in Llaneilian and Gwenithfryn in Llanfechell, and their rents kept the church and chapel in repair; later the offerings were given each year to the poor. The altar is dated 1634, and a painting of the saint at prayer, by an Italian artist of the seventeenth century, hung on the west wall when the Lives of the British Saints was written.[[cite:f34b-lbs-elian]]",
        "So the pilgrim who came in from the sea with his oxen was honoured in Môn century after century, by a king who gave him land, by the poets who sang of him and by the people of his parish.",
    ],
    cy=[
        "## Teulu Eilian",
        "Mae’r enwau ar hyd y glannau’n cadw ei gof, a’r hen achau’n cadw ei deulu. Mab oedd Eilian Geimiad, ‘y Pererin’, i Alltu Redegog, o linach Cadrod Calchfynydd, ac enwir ei fam yn Genaf neu Degfan, merch Tewdwr Mawr. Ei frawd oedd Sant Tegfan o Fôn.[[cite:f34b-lbs-elian]]",
        "O’r Lladin Aelianus y daw ei enw yn ôl pob tebyg. Ym Môn dywedir Eilian, sef y ffurf lenyddol gywir, ond Elian a ysgrifennir bob amser yn yr achau. Gwahaniaeth tafodiaith yn unig yw hyn, meddai awduron The Lives of the British Saints, yn union fel y dywed Môn ceiniog a ceiliog lle dywed sir Ddinbych ceniog a celiog.[[cite:f34b-lbs-elian]]",
        "## Eilian a Sant Hilari",
        "Gan fod y ddau enw’n swnio’n debyg, cymysgwyd Eilian ers amser maith â Sant Hilari o Poitiers. Newidiwyd hyd yn oed ei deitl Ceimiad yn Cannaid, i gyfateb i’r Lladin Hilarius, ac mae Buchedd Cybi, sy’n adrodd am ei gyfarfod ag Eilian ar y Cyfandir, yn gwneud i Gybi gyfeillachu â Hilari yno hefyd.[[cite:f34b-lbs-elian]]",
        "Yr un cymysgu sy’n esbonio ei ŵyl. Yn y calendrau Cymreig 13 Ionawr yw ei ddydd, sef dydd Hilari, ond ym mis Awst y cynhelid gwyliau mabsant Eilian.[[cite:f34b-wcd-elian]]",
        "## Ffiniau’r hydd",
        "Ysgrifennwyd hanes y carw’n rhedeg hefyd. Ceir copïau diweddar, yn Lladin ac yn Gymraeg, o rodd a elwir Siarter Elian, y dywedir i Edward IV ei chadarnhau yn 1465, er na allant fod yn gopïau o’r gwreiddiol. Hilari yw enw’r sant ynddi, a rhediad hydd yw ffin y tir: o fryn Dulas i fynydd Yngen, i Orsedd Reigitt, ymlaen drwy Bodnerrey i Lam y Carw, ac oddi yno dros y môr i lanio ym Mhorth yr Ychen.[[cite:f34b-lbs-elian]]",
        "Dywed traddodiad i’r carw lamu ar hyd yr arfordir nes dod at hollt a’i neidio, ac felly y galwyd y lle yn Llam y Carw. Dangosid olion traed ychen Eilian yn y creigiau lle glaniodd, a chedwid hanes yr ewig unwaith mewn gwydr lliw yn un o ffenestri’r eglwys. Roedd gan Gadwallon, meddir, gartref hefyd yn y Creuddin ar lannau Conwy, a gerllaw iddo sefydlodd Eilian ei eglwys arall, Llanelian.[[cite:f34b-lbs-elian]]",
        "## Y wylmabsant yn Llaneilian",
        "Adeg y wylmabsant byddai’r eglwys yn llawn pobl. Y Myfyr, man myfyrdod, oedd enw capel y sant, ac roedd lle ynddo i gloch fach. Ymlusgai pobl i’r gysegrfa dderw a throi o’i mewn, oherwydd credid y byddai pwy bynnag a allai droi ynddi yn cael gwellhad o bob clefyd.[[cite:f34b-lbs-elian]]",
        "Rhoddai’r rhai a ymdrochai yn y ffynnon eu hoffrwm yng Nghyff Eilian, a agorid unwaith y flwyddyn yn unig, ar Ddydd Sant Tomos. Â’r offrymau prynwyd dwy fferm, Tan y Fynwent yn Llaneilian a Gwenithfryn yn Llanfechell, a’u rhenti’n cadw’r eglwys a’r capel mewn cyflwr da; yn ddiweddarach rhennid yr offrymau bob blwyddyn i’r tlodion. Mae’r allor wedi’i dyddio 1634, ac roedd darlun o’r sant yn gweddïo, gan arlunydd Eidalaidd o’r ail ganrif ar bymtheg, ar y mur gorllewinol pan ysgrifennwyd The Lives of the British Saints.[[cite:f34b-lbs-elian]]",
        "Felly anrhydeddwyd y pererin a ddaeth o’r môr gyda’i ychen ym Môn o ganrif i ganrif, gan frenin a roddodd dir iddo, gan y beirdd a ganodd amdano a chan bobl ei blwyf.",
    ],
)

ADD["person:llacheu"] = dict(
    en=[
        "## Below Llechysgar",
        "The romances carried Llacheu far from Wales, but at home the poets of the princes did not forget how he died. About 1270 Bleddyn Fardd sang of a death ‘as Llacheu was slain below Llechysgar’.[[cite:f34b-wcd-llacheu]]",
        "Lewis Morris, the great eighteenth-century scholar of Môn, said that Llechysgar was where the court of Madog ap Maredudd, king of Powys, had stood, so that it lay somewhere in Powys, and Ifor Williams agreed with him.[[cite:f34b-wcd-llacheu]]",
        "## The Note in the Margin",
        "A second place was given to his death by a scribe’s note. In the margin of the manuscript Gwyneddon 3, beside Bleddyn’s line, are the words ‘Llacheu was son of Arthur. He was slain at Llongborth’, and the last sentence has been crossed out. The same line and note appear in a British Library manuscript written by David Johns in 1587, and there the last sentence stands.[[cite:f34b-wcd-llacheu]]",
        "Lewis Morris quoted the note, William Owen Pughe repeated it in his Cambrian Biography of 1803, and from then on many writers said that Llacheu fell in the battle of Llongborth.[[cite:f34b-wcd-llacheu]] Bartrum thought the idea may have come from taking Llongborth to be Portsmouth. The Anglo-Saxon Chronicle says that in 501 Port and his sons landed there with two ships and slew a young Briton of very high rank, and later writers may have seen Arthur’s son in that young Briton.[[cite:f34b-wcd-llacheu]]",
        "## A Stream Near Caerleon",
        "His name may lie in the land itself. The Book of Llandaf names two streams near Caerleon on Usk, Lechou and Amir, and A. W. Wade-Evans saw in them the names of Llacheu and Amhar, two sons of Arthur. The stream Lechou is named a second time in the same book.[[cite:f34b-wcd-llacheu]]",
        "Amhar is remembered in the History of the Britons too, as Amr son of Arthur, buried in Ergyng at Llygad Amr, the source of the river Gamber in Herefordshire.[[cite:g45-wcd-amhar]] So from the strands of Tryfrwyd in the old poem to the streams of Gwent, the sons of Arthur left their names on the land of the Britons.",
    ],
    cy=[
        "## Is Llechysgar",
        "Aeth y rhamantau â Llacheu ymhell o Gymru, ond gartref nid anghofiodd beirdd y tywysogion sut y bu farw. Tua 1270 canodd Bleddyn Fardd am farwolaeth ‘fel y lladdwyd Llacheu is Llechysgar’.[[cite:f34b-wcd-llacheu]]",
        "Dywedodd Lewis Morris, ysgolhaig mawr Môn yn y ddeunawfed ganrif, mai yn Llechysgar y safai llys Madog ap Maredudd, brenin Powys, felly ei fod rywle ym Mhowys, a chytunodd Ifor Williams ag ef.[[cite:f34b-wcd-llacheu]]",
        "## Y nodyn yn yr ymyl",
        "Rhoddwyd ail le i’w farwolaeth gan nodyn copïydd. Yn ymyl y llawysgrif Gwyneddon 3, wrth linell Bleddyn, ceir y geiriau ‘Llacheu fu … mab Arthur, ef a las yn Llongborth’, a chroeswyd y frawddeg olaf allan. Ceir yr un llinell a’r un nodyn mewn llawysgrif yn y Llyfrgell Brydeinig a ysgrifennodd David Johns yn 1587, ac yno saif y frawddeg olaf.[[cite:f34b-wcd-llacheu]]",
        "Dyfynnodd Lewis Morris y nodyn, ailadroddodd William Owen Pughe ef yn ei Cambrian Biography yn 1803, ac o hynny ymlaen dywedodd llawer awdur i Lacheu syrthio ym mrwydr Llongborth.[[cite:f34b-wcd-llacheu]] Tybiai Bartrum efallai i’r syniad ddod o gymryd mai Portsmouth oedd Llongborth. Dywed Cronicl yr Eingl-Sacsoniaid i Port a’i feibion lanio yno yn 501 gyda dwy long a lladd Brython ifanc o dras uchel iawn, ac efallai i awduron diweddarach weld mab Arthur yn y Brython ifanc hwnnw.[[cite:f34b-wcd-llacheu]]",
        "## Nant ger Caerllion",
        "Efallai fod ei enw yn y tir ei hun. Mae Llyfr Llandaf yn enwi dwy nant ger Caerllion ar Wysg, Lechou ac Amir, a gwelodd A. W. Wade-Evans ynddynt enwau Llacheu ac Amhar, dau fab Arthur. Enwir nant Lechou yr eilwaith yn yr un llyfr.[[cite:f34b-wcd-llacheu]]",
        "Cofir Amhar yn Hanes y Brythoniaid hefyd, fel Amr fab Arthur, a gladdwyd yn Ergyng yn Llygad Amr, tarddiad afon Gamber yn swydd Henffordd.[[cite:g45-wcd-amhar]] Felly o draethau Tryfrwyd yn yr hen gerdd i nentydd Gwent, gadawodd meibion Arthur eu henwau ar dir y Brythoniaid.",
    ],
)

ADD["person:menw"] = dict(
    en=[
        "## The Spell at the Herdsman’s Mound",
        "Long before those poets, Culhwch ac Olwen had already shown his gift at work. When the six companions came near the fort of Ysbaddaden, they saw a flock of sheep without end, and on a mound a herdsman with a shaggy mastiff beside him, larger than a horse nine winters old, which burnt the dead trees and bushes with its breath.[[cite:f34b-guest-cul2]]",
        "Cai asked Gwrhyr, the interpreter of tongues, to go and greet the man. Then Menw son of Teirgwaedd spoke: ‘Fear not to go thither, for I will cast a spell upon the dog, so that he shall injure no one.’ The herdsman was Custennin son of Dyfnedig, the brother of Ysbaddaden himself, and so the way to Olwen was opened.[[cite:f34b-guest-cul2]]",
        "## Menwaedd of Arllechwedd",
        "Menw’s name has an echo elsewhere in the Triads. They name a Menwaedd of Arllechwedd, one of the Three Battle-Horsemen of the Island of Britain, called in another version Menedd, one of the Three Favourites of Arthur’s Court. The two names are so alike that Rachel Bromwich, the editor of the Triads, thought they were in the end one, and after John Rhŷs the name Menwaedd can be rendered ‘Little-Cry’.[[cite:f34b-wcd-menw]]",
        "Menwaedd has a place in one of the strangest of the triads. When the great sow Henwen, guarded by Coll son of Collfrewy, crossed Britain, she dropped a wolf cub and an eagle chick at Rhiw Gyferthwch in Eryri. The wolf was given to Menwaedd of Arllechwedd, and it was known ever after as Menwaedd’s Wolf.[[cite:f34b-wcd-menw]]",
        "## Mynw of Cynddelw",
        "The poets of the princes kept his name in their own way. Cynddelw Brydydd Mawr, the great poet of the twelfth century, wrote it as Mynw, and Dafydd ap Gwilym and Iolo Goch named him too.[[cite:f34b-wcd-menw]]",
        "So the enchanter of Arthur’s war band, who learned his art from Uthr, who guarded the six companions and flew to Ireland in the shape of a bird, was still a name to conjure with in the halls of Wales, long after Culhwch had won his bride.",
    ],
    cy=[
        "## Yr hud wrth dwmpath y bugail",
        "Ymhell cyn y beirdd hynny, roedd Culhwch ac Olwen eisoes wedi dangos ei ddawn ar waith. Pan ddaeth y chwe chydymaith yn agos at gaer Ysbaddaden, gwelsant braidd o ddefaid heb ddiwedd iddo, ac ar dwmpath fugail a gafaelgi blewog wrth ei ochr, mwy na march naw gaeaf oed, a losgai’r coed a’r prysgwydd crin â’i anadl.[[cite:f34b-guest-cul2]]",
        "Gofynnodd Cai i Wrhyr, dehonglwr yr ieithoedd, fynd i gyfarch y gŵr. Yna llefarodd Menw fab Teirgwaedd: ‘Paid ag ofni mynd yno, oherwydd bwriaf hud ar y ci fel na wnaiff niwed i neb.’ Y bugail oedd Custennin fab Dyfnedig, brawd Ysbaddaden ei hun, ac felly yr agorwyd y ffordd at Olwen.[[cite:f34b-guest-cul2]]",
        "## Menwaedd o Arllechwedd",
        "Mae adlais o enw Menw mewn man arall yn y Trioedd. Enwant Fenwaedd o Arllechwedd, un o Dri Chadfarchog Ynys Prydain, a elwir mewn fersiwn arall yn Fenedd, un o Dri Thlws Llys Arthur. Mae’r ddau enw mor debyg nes i Rachel Bromwich, golygydd y Trioedd, gredu mai’r un ydynt yn y bôn, ac yn ôl John Rhŷs gellir trosi’r enw Menwaedd yn ‘Bychan-Waedd’.[[cite:f34b-wcd-menw]]",
        "Mae gan Fenwaedd le yn un o’r rhyfeddaf o’r trioedd. Pan groesodd yr hwch fawr Henwen Brydain, a Choll fab Collfrewy yn ei gwarchod, bwriodd genau blaidd a chyw eryr yn Rhiw Gyferthwch yn Eryri. Rhoddwyd y blaidd i Fenwaedd o Arllechwedd, a’i alw byth wedyn yn Flaidd Menwaedd.[[cite:f34b-wcd-menw]]",
        "## Mynw Cynddelw",
        "Cadwodd beirdd y tywysogion ei enw yn eu ffordd eu hunain. Ysgrifennodd Cynddelw Brydydd Mawr, bardd mawr y ddeuddegfed ganrif, ef fel Mynw, a’i enwi a wnaeth Dafydd ap Gwilym ac Iolo Goch hefyd.[[cite:f34b-wcd-menw]]",
        "Felly roedd dewin gosgordd Arthur, a ddysgodd ei gelfyddyd gan Uthr, a warchododd y chwe chydymaith ac a hedfanodd i Iwerddon ar lun aderyn, yn dal yn enw o fri yn neuaddau Cymru, ymhell wedi i Gulhwch ennill ei wraig.",
    ],
)

ADD["person:owain-cyfeiliog"] = dict(
    en=[
        "## The Castle of Tafolwern",
        "The abbey was the last work of a long life of rule, and Lloyd’s History of Wales lets us follow that rule from its first years. In 1162, Lloyd records, Owain held Cyfeiliog and its castle of Tafolwern. In that year Hywel ab Ieuaf of the neighbouring cantref of Arwystli took the castle by surprise, and the prince of Gwynedd came and drove him out.[[cite:f34b-lloyd2-cyfeiliog]]",
        "Owain kept his land through all the changes of those years. When Madog’s Powys was divided, Lloyd wrote, its unity was broken for ever, and by 1177 Owain Cyfeiliog was ruling in the south of Powys.[[cite:g83-lloyd-cyfeiliog]]",
        "## A Prince Who Sang",
        "Owain’s gift as a poet was not a strange thing in his age. Lloyd saw the poetry of the twelfth century as a movement so strong that it touched the men of action as well as the bards. Skill on the harp was widely spread in Wales, every uchelwr had a harp among his most valued things, and no gift was prized more highly than the power to play it.[[cite:f34b-lloyd2-cyfeiliog]]",
        "So, Lloyd wrote, there is no need to wonder at finding Hywel ab Owain Gwynedd and Owain Cyfeiliog among the singers of the age.[[cite:f34b-lloyd2-cyfeiliog]] The two princes, one of Gwynedd and one of Powys, stand together as the poet-princes of twelfth-century Wales. Lloyd praised Hirlas Owain as well conceived and skilfully carried out. The prince bids his cupbearer fill ‘the long, blue buffalo-horn of high privilege, set with old silver’ and carry it to each brave comrade in turn, telling each man’s deeds, until, after praising Tudur and Moreiddig, he remembers that they are no more: ‘O Christ! how I grieve for the heavy mischance.’[[cite:g83-lloyd-cyfeiliog]]",
        "## At the Council of Oxford",
        "In 1177 nearly every Welsh prince then ruling met King Henry at a council at Oxford. From Powys came Owain Cyfeiliog, well known at the English court for his ready wit, and highly esteemed by his own people as a just and enlightened ruler.[[cite:f34b-lloyd2-cyfeiliog]] Those words of Lloyd agree with Gerald, who named Owain among the three princes of Wales most famous for justice, wisdom and moderation.[[cite:dwb-owain-cyfeiliog]]",
        "## The Lands of Ystrad Marchell",
        "His abbey of Ystrad Marchell began on 22 July 1170, when a colony of monks came from Whitland to a site that Owain gave in the commote of Ystrad Marchell. The new house received lands in Penllyn, in Edeirnion and in Cyfeiliog, where the grange of Talerddig lay among the broad grazing grounds around the head waters of the Severn.[[cite:f34b-lloyd2-cyfeiliog]]",
        "So the prince who had ruled southern Powys with justice and sung of his war band in Hirlas Owain left behind him a house of prayer and learning, set among the hills of his own land, where at last he chose to end his days.",
    ],
    cy=[
        "## Castell Tafolwern",
        "Yr abaty oedd gwaith olaf oes hir o deyrnasu, ac mae History of Wales Lloyd yn gadael i ni ddilyn y deyrnasiad honno o’i blynyddoedd cyntaf. Yn 1162, cofnoda Lloyd, roedd Cyfeiliog a’i chastell, Tafolwern, gan Owain. Y flwyddyn honno cipiodd Hywel ab Ieuaf o gantref cyfagos Arwystli y castell yn ddirybudd, a daeth tywysog Gwynedd a’i yrru allan.[[cite:f34b-lloyd2-cyfeiliog]]",
        "Cadwodd Owain ei dir drwy holl gyfnewidiadau’r blynyddoedd hynny. Pan rannwyd Powys Madog, meddai Lloyd, torrwyd ei hundod am byth, ac erbyn 1177 Owain Cyfeiliog oedd yn rheoli yn ne Powys.[[cite:g83-lloyd-cyfeiliog]]",
        "## Tywysog a ganai",
        "Nid peth dieithr yn ei oes oedd dawn Owain fel bardd. Gwelai Lloyd farddoniaeth y ddeuddegfed ganrif fel mudiad mor gryf nes iddo gyffwrdd â gwŷr y cleddyf yn ogystal â’r beirdd. Roedd medr ar y delyn yn gyffredin yng Nghymru, roedd gan bob uchelwr delyn ymhlith ei bethau gwerthfawrocaf, ac ni roddid mwy o fri ar unrhyw ddawn na’r gallu i’w chanu.[[cite:f34b-lloyd2-cyfeiliog]]",
        "Felly, meddai Lloyd, nid oes rhaid synnu o weld Hywel ab Owain Gwynedd ac Owain Cyfeiliog ymhlith beirdd yr oes.[[cite:f34b-lloyd2-cyfeiliog]] Saif y ddau dywysog, un o Wynedd ac un o Bowys, gyda’i gilydd fel tywysogion-feirdd Cymru’r ddeuddegfed ganrif. Canmolodd Lloyd Hirlas Owain fel cerdd wedi’i chynllunio’n dda a’i gweithio’n gelfydd. Mae’r tywysog yn gorchymyn i’w fenestr lenwi’r corn hir glas, corn byfflo o fraint uchel wedi’i addurno â hen arian, a’i ddwyn i bob cymrawd dewr yn ei dro, gan adrodd gwrhydri pob gŵr, nes iddo gofio, wedi moli Tudur a Moreiddig, nad ydynt mwyach, a galaru am yr anffawd drom.[[cite:g83-lloyd-cyfeiliog]]",
        "## Yng nghyngor Rhydychen",
        "Yn 1177 cyfarfu bron pob tywysog Cymreig a oedd yn teyrnasu ar y pryd â’r Brenin Harri mewn cyngor yn Rhydychen. O Bowys daeth Owain Cyfeiliog, yn adnabyddus yn y llys Seisnig am ei ffraethineb parod, ac yn uchel ei barch gan ei bobl ei hun fel rheolwr cyfiawn a goleuedig.[[cite:f34b-lloyd2-cyfeiliog]] Mae geiriau Lloyd yn cytuno â Gerallt, a enwodd Owain ymhlith tri thywysog Cymru enwocaf am gyfiawnder, doethineb a chymedroldeb.[[cite:dwb-owain-cyfeiliog]]",
        "## Tiroedd Ystrad Marchell",
        "Dechreuodd ei abaty yn Ystrad Marchell ar 22 Gorffennaf 1170, pan ddaeth cangen o fynachod o Hendy-gwyn i safle a roddodd Owain yng nghwmwd Ystrad Marchell. Cafodd y tŷ newydd diroedd ym Mhenllyn, yn Edeirnion ac yng Nghyfeiliog, lle safai grange Talerddig ymysg y porfeydd eang o gylch blaenau Hafren.[[cite:f34b-lloyd2-cyfeiliog]]",
        "Felly gadawodd y tywysog a reolodd dde Powys yn gyfiawn ac a ganodd i’w osgordd yn Hirlas Owain dŷ gweddi a dysg ar ei ôl, ymysg bryniau ei wlad ei hun, lle y dewisodd o’r diwedd ddiweddu ei ddyddiau.",
    ],
)
