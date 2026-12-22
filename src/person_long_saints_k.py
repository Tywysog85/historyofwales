"""The fuller person pages of Arthur's circle, part K (22 December 2026, Arthurian pages night 3): Duran son of Arthur,
remembered in the englyn of Mostyn MS 131, and Cydfan son of Arthur, named in Bonedd yr Arwyr. See src/person_long.py
for the format; entries in src/people2am3b.py, In Brief in src/inbrief_am3b.py, questions in src/faq_am3b.py.
House rules (EDITORIAL.md): Arthur is a king; Welsh tradition holds that he was Athrwys ap Meurig. Sources: the englyn
in Mostyn MS 131 (J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language I, 1898; Mary Jones's edition;
Jenny Rowland, Early Welsh Saga Poetry), Bartrum's Welsh Classical Dictionary and Early Welsh Genealogical Tracts,
Culhwch ac Olwen and the other stories in Lady Charlotte Guest's translation (the site's Library), the Book of Llandaff
(Rees, the Library), Nennius (Giles, the Library), Skene's Four Ancient Books (the Library), Geiriadur Prifysgol Cymru.
"""
from refs import P, B, TRIADS, MABINOGION, GUEST_MABINOGION
from refs2 import BARTRUM_EWGT
from person_long_common import fig, SA2, PD

CITES = {}
LONG = {}

CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")

# ---------------------------------------------------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------------------------------------------------
_LIB = "https://historyofwales.cymru/en/library/"
_LIB_CY = "https://historyofwales.cymru/cy/llyfrgell/"
_GUEST_BY = ("Lady Charlotte Guest’s translation, with the Welsh of the Red Book of Hergest, in the History of Wales Library",
             "Cyfieithiad yr Arglwyddes Charlotte Guest, gyda Chymraeg Llyfr Coch Hergest, yn Llyfrgell Hanes Cymru")


def _lib(key, story, t, en, cy):
    CITES[key] = dict(short=("The Mabinogion, the Library", "Y Mabinogion, y Llyfrgell"), t=t, by=_GUEST_BY, note=(en, cy),
                      url=_LIB + "mabinogion-" + story, url_cy=_LIB_CY + "mabinogion-" + story, lang="en")


_lib("am3b-cul-sandde", "culhwch", "Culhwch and Olwen: the roll of Arthur’s court, the three who escaped from Camlan",
     "‘Morvran the son of Tegid (no one struck him in the battle of Camlan by reason of his ugliness; all thought he was an auxiliary devil …). And Sandde Bryd Angel (no one touched him with a spear in the battle of Camlan because of his beauty; all thought he was a ministering angel). And Kynwyl Sant (the third man that escaped from the battle of Camlan, and he was the last who parted from Arthur on Hengroen his horse).’",
     "Morfran fab Tegid: ni thrawodd neb ef ym mrwydr Camlan oherwydd ei hagrwch, gan y tybiai pawb mai cythraul cynorthwyol ydoedd. Sandde Bryd Angel: ni chyffyrddodd neb ag ef â gwaywffon ym mrwydr Camlan oherwydd ei harddwch, gan y tybiai pawb mai angel gwasanaethgar ydoedd. Cynwyl Sant: y trydydd gŵr a ddihangodd o frwydr Camlan, a’r olaf a ymadawodd ag Arthur, ar ei farch Hengroen.")
_lib("am3b-cul-iaen", "culhwch", "Culhwch and Olwen: the roll of Arthur’s court, the sons of Iaen and the sons of Caw",
     "‘… and Teregud the son of Iaen, and Sulyen the son of Iaen, and Bradwen the son of Iaen, and Moren the son of Iaen, and Siawn the son of Iaen, and Cradawc the son of Iaen. (They were men of Caerdathal, of Arthur’s kindred on his father’s side.) Dirmyg the son of Kaw, and Justic the son of Kaw …’. The Welsh of the Red Book: ‘Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat.’",
     "‘… a Theregud fab Iaen, a Sulien fab Iaen, a Bradwen fab Iaen, a Moren fab Iaen, a Siawn fab Iaen, a Charadog fab Iaen’; Cymraeg y Llyfr Coch: ‘Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat’, gwŷr Caer Dathal oeddynt, cenedl i Arthur o blaid ei dad; yna’n syth meibion Caw: Dirmyg fab Caw, Iustig fab Caw ac eraill.")
_lib("am3b-cul-gwydre", "culhwch", "Culhwch and Olwen: the hunt at Cwm Cerwyn",
     "At Cwm Kerwyn the boar stood at bay and slew four of Arthur’s champions; ‘and after he had slain these men, he made a second stand in the same place. And there he slew Gwydre the son of Arthur, and Garselit Wyddel, and Glew the son of Ysgawd, and Iscawyn the son of Panon; and there he himself was wounded.’",
     "Yng Nghwm Cerwyn safodd y twrch a lladd pedwar o hyrwyr Arthur; ac wedi lladd y gwŷr hynny, safodd eilwaith yn yr un lle, ac yno lladdodd Wydre fab Arthur, Garselit Wyddel, Glew fab Ysgawd ac Ysgawyn fab Panon; ac yno y clwyfwyd ef ei hun.")
_lib("am3b-geraint", "geraint", "Geraint son of Erbin: the four pages who guarded Arthur’s couch",
     "‘Arthur called the attendants, who guarded his couch. And these were four pages, whose names were Cadyrnerth the son of Porthawr Gandwy, and Ambreu the son of Bedwor, and Amhar the son of Arthur, and Goreu the son of Custennin.’",
     "Galwodd Arthur y gweision a warchodai ei wely, sef pedwar llanc: Cadyrnerth fab Porthawr Gandwy, Ambreu fab Bedwor, Amhar fab Arthur a Goreu fab Custennin.")
_lib("am3b-peredur", "peredur", "Peredur son of Efrawg: Arthur at Caerleon",
     "‘Arthur was at Caerlleon upon Usk, his principal palace; and in the centre of the floor of the hall were four men sitting on a carpet of velvet …’.",
     "Roedd Arthur yng Nghaerllion ar Wysg, ei brif lys, ac ar ganol llawr y neuadd eisteddai pedwar gŵr ar len o bali.")
_lib("am3b-math", "math", "Math son of Mathonwy: the court at Caer Dathyl",
     "‘And Math dwelt always at Caer Dathyl, in Arvon, and was not able to go the circuit of the land, but Gilvaethwy the son of Don, and Eneyd the son of Don, his nephews, the sons of his sisters, with his household, went the circuit of the land’; later Gwydion and his men ‘proceeded to Math the son of Mathonwy, at Caer Dathyl’.",
     "Trigai Math bob amser yng Nghaer Dathyl yn Arfon, ac ni allai fynd o amgylch y wlad, ond âi Gilfaethwy fab Dôn ac Eneyd fab Dôn, ei neiaint, meibion ei chwiorydd, gyda’i osgordd, o amgylch y wlad; yn nes ymlaen aeth Gwydion a’i wŷr at Fath fab Mathonwy yng Nghaer Dathyl.")

_WCDBY = ("Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, National Library of Wales, 1993",
          "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, Llyfrgell Genedlaethol Cymru, 1993")
_WCDURL = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"


def _wcd(key, head, en, cy):
    CITES[key] = dict(short=("A Welsh Classical Dictionary", "A Welsh Classical Dictionary"), t="A Welsh Classical Dictionary: " + head,
                      by=_WCDBY, note=(en, cy), url=_WCDURL, lang="en")


_wcd("am3b-wcd-arthur", "Arthur ab Uthr, Arthurian Legend (the table of Arthur’s family)",
     "A poem in the Black Book of Carmarthen ‘describes a conversation between Arthur and Glewlwyd Gafaelfawr, porter of some castle, in which Arthur describes some of the past deeds of himself and his followers’; the table of Arthur’s relations gives: Father Uthr Bendragon; Mother Eigr; Wife Gwenhwyfar; Sons Amhar, Gwydre, Llacheu, Cydfan; Daughter Archfedd; Courts Caerllion ar Wysg, Celliwig, Penrhyn Rhionydd.",
     "Mae cerdd yn Llyfr Du Caerfyrddin yn ymddiddan rhwng Arthur a Glewlwyd Gafaelfawr, porthor rhyw gaer, lle mae Arthur yn disgrifio rhai o gampau’r gorffennol a wnaeth ef a’i ddilynwyr; mae tabl teulu Arthur yn rhoi: Tad Uthr Bendragon; Mam Eigr; Gwraig Gwenhwyfar; Meibion Amhar, Gwydre, Llacheu, Cydfan; Merch Archfedd; Llysoedd Caerllion ar Wysg, Celli Wig, Penrhyn Rhionydd.")
_wcd("am3b-wcd-iaen", "Iaen; Eleirch ferch Iaen; Cydfan ab Arthur",
     "Cydfan ab Arthur: ‘See Iaen.’ Iaen: a list of the sons of Iaen at Arthur’s court is given in Culhwch and Olwen (WM 461, RM 107): Teregud, Sulien, Bradwen, Morien, Siawn and Caradog, ‘said to be men of Caer Dathal, kindred to Arthur on his father’s side, or perhaps “on their father’s side” (CO(2) p.77)’. ‘In the “Hanesyn Hen” tract there is a list of the children of Iaen as follows (ByA §2 in EWGT p.85): Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy, Llychlyn, and a daughter, Eleirch, mother of Cydfan ab Arthur. Note that only two names, Siawn and Caradog, are common to the two lists.’ ‘Garthiaen is a township in the parish of Llandrillo-yn-Edeirnion (WATU). Caer Dathal is presumably Caer Dathyl in Arfon mentioned in the Mabinogi branch of “Math”.’ Eleirch ferch Iaen: ‘Mother of Cydfan ab Arthur (ByA §2 in EWGT p.85).’",
     "Cydfan ab Arthur: ‘Gweler Iaen.’ Iaen: rhoddir rhestr o feibion Iaen yn llys Arthur yn Culhwch ac Olwen: Teregud, Sulien, Bradwen, Morien, Siawn a Charadog, y dywedir eu bod yn wŷr Caer Dathal, yn genedl i Arthur o ochr ei dad, neu efallai ‘o ochr eu tad’. Yn nhraethawd ‘Hanesyn Hen’ ceir rhestr o blant Iaen (ByA §2 yn EWGT t. 85): Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy, Llychlyn, a merch, Eleirch, mam Cydfan ab Arthur; dim ond dau enw, Siawn a Charadog, sy’n gyffredin i’r ddwy restr. Trefgordd ym mhlwyf Llandrillo yn Edeirnion yw Garthiaen. Caer Dathyl yn Arfon, a enwir yng nghainc ‘Math’, yw Caer Dathal yn ôl pob tebyg. Eleirch ferch Iaen: mam Cydfan ab Arthur.")
_wcd("am3b-wcd-hanesyn", "the ‘Hanesyn Hen’ tract (ByA) in the entries for Amlawdd Wledig, Cyndrwyn, Caw, Llywarch Hen, Cynfarch, Urien and Dôn",
     "Bartrum cites the ‘Hanesyn Hen’ tract, printed as Bonedd yr Arwyr (ByA) in EWGT, for the list of the children of Cyndrwyn (ByA §1, EWGT p.85), the children of Iaen (§2, p.85), the sons of Caw (§3, p.85), the sons of Llywarch Hen (§5, p.86), the sons of Cynfarch ap Meirchion (§6, p.87), the sons of Urien ap Cynfarch (§7, p.87) and the children of Dôn (§25); of a pedigree of Amlawdd Wledig first recorded by Gutun Owain (d. c.1498) he writes that ‘it does not rank with the “Hanesyn Hen” texts, but it has respectable authority’.",
     "Mae Bartrum yn dyfynnu traethawd ‘Hanesyn Hen’, a argraffwyd fel Bonedd yr Arwyr (ByA) yn EWGT, am restr plant Cyndrwyn (ByA §1, EWGT t. 85), plant Iaen (§2, t. 85), meibion Caw (§3, t. 85), meibion Llywarch Hen (§5, t. 86), meibion Cynfarch ap Meirchion (§6, t. 87), meibion Urien ap Cynfarch (§7, t. 87) a phlant Dôn (§25); am ach i Amlawdd Wledig a gofnodwyd gyntaf gan Gutun Owain (m. tua 1498) dywed nad yw’n cyfateb i destunau ‘Hanesyn Hen’, ond bod iddi awdurdod parchus.")
_wcd("am3b-wcd-sandde", "Sandde Bryd Angel; Sandde ap Llywarch Hen",
     "Sandde Bryd Angel, ‘S. Angel’s Form’: at Arthur’s court in Culhwch and Olwen; one of the three men who escaped from the Battle of Camlan; no one attacked him with a spear there because of his beauty, all thinking him a ministering angel (WM 462–3, RM 108); in a late triad (TYP App. IV.7) he is one of the ‘Three Offensive Knights’ of Arthur’s court ‘because no one could refuse them anything; Sandde because of his beauty’; ‘He is also included as one of the seven men who escaped from the Battle of Camlan in Mostyn MS.144 p.314 (this part dated 1656).’ Sandde ap Llywarch Hen: in the genealogies ‘he is called Sandde Bryd Engyl or Bryd Angel, “Angel’s Form”, which properly belongs to another person’.",
     "Sandde Bryd Angel, ‘S. Ffurf Angel’: yn llys Arthur yn Culhwch ac Olwen; un o’r tri gŵr a ddihangodd o frwydr Camlan; ni ymosododd neb arno â gwaywffon yno oherwydd ei harddwch, gan y tybiai pawb mai angel gwasanaethgar ydoedd; mewn triawd diweddar mae’n un o dri marchog llys Arthur na allai neb wrthod dim iddynt, Sandde oherwydd ei harddwch; fe’i rhestrir hefyd ymhlith y saith gŵr a ddihangodd o frwydr Camlan yn Llawysgrif Mostyn 144, t. 314 (rhan a ddyddiwyd 1656). Sandde ap Llywarch Hen: yn yr achau fe’i gelwir yn Sandde Bryd Engyl neu Bryd Angel, ‘Ffurf Angel’, enw sy’n perthyn yn iawn i berson arall.")
_wcd("am3b-wcd-llacheu", "Llacheu ab Arthur",
     "Mentioned twice in the Black Book of Carmarthen: in ‘Who is the Porter?’, ‘Cai Gwyn and Llacheu made slaughter’, and in the Dialogue of Gwyddno Garanhir and Gwyn ap Nudd: ‘I have been where Llacheu was slain, Arthur’s son, renowned for his arts, When ravens croaked over blood’; one of Arthur’s counsellors in Rhonabwy’s Dream; one of the ‘Three Well-Endowed Men’ in the Triads (TYP no. 4); his death is referred to by Bleddyn Fardd (c.1270): ‘Val e llas Llachev îs Llechysgar’, ‘As Llacheu was slain below Llechysgar’; Lewis Morris placed Llechysgar in Powys, and Ifor Williams agreed.",
     "Fe’i henwir ddwywaith yn Llyfr Du Caerfyrddin: yn ‘Pa Gŵr yw’r Porthor?’, ‘Cai Gwyn a Llacheu a laddasant’, ac yn Ymddiddan Gwyddno Garanhir a Gwyn ap Nudd: ‘Mi a fûm lle lladdwyd Llacheu, mab Arthur, enwog am ei gampau, pan grawciai brain ar waed’; un o gynghorwyr Arthur ym Mreuddwyd Rhonabwy; un o Dri Deifniog Ynys Prydain yn y Trioedd; cyfeiria Bleddyn Fardd (tua 1270) at ei farw: ‘Val e llas Llachev îs Llechysgar’; gosododd Lewis Morris Lechysgar ym Mhowys, a chytunodd Ifor Williams.")
_wcd("am3b-wcd-amhar", "Amhar ab Arthur; Gwydre ab Arthur",
     "Amhar: one of the four servants who guarded Arthur’s bed in ‘Geraint and Enid’ (WM 388, RM 246); probably the same as Amr son of Arthur in HB §73, buried at Llygad Amr, the source of the river Gamber, now Gamber Head in Herefordshire; ‘Amhyr appears as a personal name in the Book of Llandaf (BLD 277) and in the same manuscript Amir and Humir or Humri appear as the names of two rivers, one the Gamber … the other a stream near Caerleon (BLD 183–4, 226, 374). Lechou also occurs as the name of a stream near Caerleon (BLD 226). This corresponds to Llacheu (q.v.), another son of Arthur, as pointed out by A.W.Wade-Evans.’ Gwydre ab Arthur: ‘mentioned in the tale of “Culhwch and Olwen” as having been slain at Cwm Cerwyn near Preseleu by the boar Trwyth (RM 138)’.",
     "Amhar: un o’r pedwar gwas a warchodai wely Arthur yn ‘Geraint ac Enid’; yr un, yn ôl pob tebyg, ag Amr fab Arthur yn HB §73, a gladdwyd yn Llygad Amr, tarddiad afon Gamber, Gamber Head heddiw yn swydd Henffordd; mae Amhyr yn enw personol yn Llyfr Llandaf, ac yn yr un llawysgrif mae Amir a Humir neu Humri yn enwau dwy afon, y naill yn Gamber a’r llall yn nant ger Caerllion; ceir Lechou hefyd yn enw nant ger Caerllion (t. 226), sy’n cyfateb i Lacheu, mab arall i Arthur, fel y nododd A. W. Wade-Evans. Gwydre ab Arthur: fe’i henwir yn Culhwch ac Olwen fel un a laddwyd yng Nghwm Cerwyn ger y Preseli gan y Twrch Trwyth.")

_MJ_DURAN = "https://www.maryjones.us/ctexts/duran.html"
CITES["am3b-mj-duran"] = dict(
    short=("Mary Jones, Duran", "Mary Jones, Duran"), t="The Death of Duran son of Arthur (Marwnad Duran ap Arthur)",
    by=("Mary Jones’s library of old Welsh texts (maryjones.us), from Mostyn MS 131 p. 770 as printed in Evans’s Report on Manuscripts in the Welsh Language I p. 95, and Jenny Rowland, Early Welsh Saga Poetry (1990), pp. 250–1",
        "Llyfrgell hen destunau Mary Jones (maryjones.us), o Lawysgrif Mostyn 131 t. 770 fel yr argraffwyd yn Report on Manuscripts in the Welsh Language I t. 95 Evans, a Jenny Rowland, Early Welsh Saga Poetry (1990), tt. 250–1"),
    url=_MJ_DURAN, lang="en",
    note=("‘Sandde gyr y vran / odd i ar wyneb dvran / kv anwyl i magodd i vam. / Arthvr’; ‘Sandde [Bryd Angel] drive the crow off the face of Duran [son of Arthur]. Dearly and belovedly his mother raised him. Arthur [sang it]’. Note: ‘Duran is given as the son of Arthur, but like Arthur’s other sons Amr and Llacheu, he is slain early in his career.’",
          "‘Sandde gyr y vran / odd i ar wyneb dvran / kv anwyl i magodd i vam. / Arthvr’; Sanddef, gyr y frân oddi ar wyneb Duran; yn gu ac yn annwyl y magodd ei fam ef; Arthur a’i canodd. Nodyn: rhoddir Duran yn fab i Arthur, ond fel meibion eraill Arthur, Amr a Llacheu, fe’i lleddir yn gynnar yn ei fywyd."))
CITES["am3b-evans-131"] = dict(
    short=("Report on Manuscripts in the Welsh Language I", "Report on Manuscripts in the Welsh Language I"),
    t="Report on Manuscripts in the Welsh Language, volume I (Mostyn Hall), Mostyn MS 131, pp. 88–95",
    by=("J. Gwenogvryn Evans, Historical Manuscripts Commission, London, 1898; the scanned copy on archive.org",
        "J. Gwenogvryn Evans, y Comisiwn Llawysgrifau Hanesyddol, Llundain, 1898; y copi wedi’i sganio ar archive.org"),
    url="https://archive.org/details/repmanuscwelsh01greauoft", lang="en",
    note=("‘MS. 131. Llyvyr Englynion Gelli Lyvdy from the Cors y Gedol Library; Paper; … pages 3–164 and 1–874; written by John Jones of Gelli Lyvdy between 1605 and 1618, bound in white vellum.’ Pages 3–140: an index to the first line of every englyn in the book; page 1: ‘Llyfr Sion ap Wiliam ap Sion o Englynion’; at page 328 ‘Yr ail bann or Lyfr Englynion hunn’: ‘In this Second part the Englynion are arranged in alphabetical order.’ On p. 95 of the Report: 768 ‘Svl, Grwener, Mercher am warchad &c.’; 770 ‘Sandde gyrr y vran / odd i ar wyneb dvran / kv anwyl i magodd i vam’, credited to ‘Arthvr’; 772 ‘Syr Edward Pilstun sy rydain &c.’; the poets named on the same page include Dafydd Nanmor, Tudur Aled and Dafydd ap Gwilym.",
          "‘MS. 131. Llyvyr Englynion Gelli Lyvdy o Lyfrgell Corsygedol; papur; tudalennau 3–164 a 1–874; ysgrifennwyd gan John Jones o Gellilyfdy rhwng 1605 a 1618, wedi’i rwymo mewn memrwn gwyn.’ Tudalennau 3–140: mynegai i linell gyntaf pob englyn yn y llyfr; tudalen 1: ‘Llyfr Sion ap Wiliam ap Sion o Englynion’; ar dudalen 328 ‘Yr ail bann or Lyfr Englynion hunn’, lle trefnir yr englynion yn ôl yr wyddor. Ar d. 95 yr Adroddiad: 768 ‘Svl, Grwener, Mercher am warchad &c.’; 770 ‘Sandde gyrr y vran / odd i ar wyneb dvran / kv anwyl i magodd i vam’, a briodolir i ‘Arthvr’; 772 ‘Syr Edward Pilstun sy rydain &c.’; ymhlith y beirdd a enwir ar yr un dudalen mae Dafydd Nanmor, Tudur Aled a Dafydd ap Gwilym."))
CITES["am3b-gpc-alarch"] = dict(
    short=("Geiriadur Prifysgol Cymru", "Geiriadur Prifysgol Cymru"), t="alarch",
    by=("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language, online", "Geiriadur Prifysgol Cymru, ar-lein"),
    url="https://geiriadur.ac.uk/gpc/gpc.html?alarch", lang="cy",
    note=("alarch, ‘swan’, plural eleirch, elyrch, alarchod; among the early examples, from the Book of Aneirin (thirteenth century): ‘Gosgord gododin e ar ravn rin. meirch eiliv eleirch a seirch gwehin’, horses the colour of swans.",
          "alarch, lluosog eleirch, elyrch, alarchod; ymhlith yr enghreifftiau cynnar, o Lyfr Aneirin (y drydedd ganrif ar ddeg): ‘Gosgord gododin e ar ravn rin. meirch eiliv eleirch a seirch gwehin’, meirch o liw elyrch."))

_GILES_BY = ("J. A. Giles, Six Old English Chronicles and his edition of Nennius, the History of the Britons, in the History of Wales Library",
             "J. A. Giles, ei argraffiad o Nennius, Hanes y Brythoniaid, yn Llyfrgell Hanes Cymru")
CITES["am3b-hb-amr"] = dict(
    short=("Nennius, the Library", "Nennius, y Llyfrgell"), t="Nennius, The History of the Britons: the Wonders of Britain, the grave of Amr",
    by=_GILES_BY, url=_LIB + "giles-documents-nennius-2", url_cy=_LIB_CY + "giles-documents-nennius-2", lang="en",
    note=("‘In regione Ercing habetur sepulchrum juxta fontem qui vocatur Oculus Amr: et viri nomen qui sepultus est in tumulo sic vocabatur Amr: filius Arturi militis erat’; men come to measure the mound, and ‘in qua mensura metieris eum in ista vice, iterum non invenies eum in una mensura’: whatever length you find it one time, you will not find it the same again.",
          "Yng ngwlad Ergyng mae bedd wrth ffynnon a elwir Llygad Amr, ac enw’r gŵr a gladdwyd yn y twmpath oedd Amr, mab Arthur filwr; daw dynion i fesur y twmpath, a pha hyd bynnag a fesurwch un tro, ni chewch ef yr un hyd eto."))
CITES["am3b-sk-gwyn"] = dict(
    short=("Four Ancient Books of Wales", "Pedwar Hen Lyfr Cymru"), t="The Black Book of Carmarthen: the Dialogue of Gwyddno Garanhir and Gwyn ap Nudd",
    by=("W. F. Skene, The Four Ancient Books of Wales (Edinburgh, 1868), Welsh text and English translation, in the Library of this site",
        "W. F. Skene, The Four Ancient Books of Wales (Caeredin, 1868), testun Cymraeg a chyfieithiad Saesneg, yn Llyfrgell y wefan hon"),
    url=_LIB + "four-ancient-books-2", url_cy=_LIB_CY + "four-ancient-books-2", lang="en",
    note=("‘I have been where Gwendolen was slain, the son of Ceidaw, the pillar of songs, when the ravens screamed over blood … I have been where Llachau was slain, the son of Arthur, extolled in songs, when the ravens screamed over blood.’",
          "Bûm lle lladdwyd Gwenddolau, mab Ceidio, colofn y cerddi, pan sgrechiai’r brain ar waed … Bûm lle lladdwyd Llacheu, mab Arthur, a folwyd mewn cerddi, pan sgrechiai’r brain ar waed."))
_LL_BY = ("W. J. Rees, The Liber Landavensis (Llandovery, 1840), in Rees’s English, in the History of Wales Library",
          "W. J. Rees, The Liber Landavensis (Llanymddyfri, 1840), yn Saesneg Rees, yn Llyfrgell Hanes Cymru")
CITES["am3b-ll-julius"] = dict(
    short=("Book of Llandaff, the Library", "Llyfr Llandaf, y Llyfrgell"), t="The Liber Landavensis: Of the martyrs Julius and Aaron, and its bounds",
    by=_LL_BY, url=_LIB + "liber-landavensis-8", url_cy=_LIB_CY + "liber-landavensis-8", lang="en",
    note=("The sons of Beli restore to Bishop Nudd ‘all the territory of the holy martyrs Julius and Aaron’, with Meurig and his sons Brochwael and Ffernwael among the lay witnesses; ‘Its boundary is, — The head of the dike on the Usk, following along the dike to the breast of the hill, along the dike to the source of the brook Merthyr, that is Amir, from its source to the hollow upwards, to the source of the brook Lechou, following Lechou downwards to the gorge of the hollow on the right side … along the brook to the Usk, along Usk with its wears to the head of the dike, where it began.’",
          "Mae meibion Beli yn adfer i’r Esgob Nudd holl diriogaeth y merthyron sanctaidd Iŵl ac Aaron; ei therfyn yw pen y clawdd ar Wysg, ar hyd y clawdd i fron y bryn, ar hyd y clawdd i darddiad nant Merthyr, sef Amir, o’i tharddiad i fyny’r pant, i darddiad nant Lechou, ac i lawr ar hyd Lechou i geunant y pant ar y llaw dde … ar hyd y nant i Wysg, ac ar hyd Wysg a’i choredau i ben y clawdd, lle dechreuodd."))
CITES["am3b-ll-morgan"] = dict(
    short=("Book of Llandaff, the Library", "Llyfr Llandaf, y Llyfrgell"), t="The Liber Landavensis: the church of Ystrad Hafren, given by Morgan son of Athrwys",
    by=_LL_BY, url=_LIB + "liber-landavensis-6", url_cy=_LIB_CY + "liber-landavensis-6", lang="en",
    note=("‘Be it known that Morgan son of Athrwys gave the church of Ystrat-hafren, with an uncia of land, to God, and to St. Dubricius, and St. Teilo, and in the hand of Bishop Berthgwyn’; ‘Afterwards King Ithael son of Morgan, when the aforesaid church with its land was taken away from the Church of Llandaff … restored it to the same Bishop Berthgwyn, and his successors for ever’.",
          "Bydded hysbys i Forgan fab Athrwys roi eglwys Ystrad Hafren, ag uncia o dir, i Dduw, i Sant Dyfrig a Sant Teilo, ac yn llaw’r Esgob Berthgwyn; wedi hynny adferodd y Brenin Ithael fab Morgan hi i’r un esgob a’i olynwyr am byth, pan gymerwyd yr eglwys a’i thir oddi ar Eglwys Llandaf."))

_WCD_REF = (B, "P. C. Bartrum", "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000", "National Library of Wales, 1993",
            "An entry for every person in the early Welsh texts and pedigrees, with the sources for each.",
            "Cofnod i bob person yn yr hen destunau a’r achau Cymraeg, gyda’r ffynonellau i bob un.")
_ROWLAND = (B, "Jenny Rowland", "Early Welsh Saga Poetry: A Study and Edition of the Englynion", "D. S. Brewer, Cambridge, 1990",
            "The edition of the old saga englynion, the single stanzas among them; the englyn of Duran on pp. 250–1.",
            "Argraffiad yr hen englynion saga, a’r penillion unigol yn eu plith; englyn Duran ar dd. 250–1.")
_EVANS = (P, "J. Gwenogvryn Evans", "Report on Manuscripts in the Welsh Language, volume I", "Historical Manuscripts Commission, London, 1898",
          "The catalogue of the Welsh manuscripts at Mostyn Hall and elsewhere, with the first lines of the poems in each.",
          "Catalog y llawysgrifau Cymraeg yn Neuadd Mostyn a mannau eraill, gyda llinellau cyntaf y cerddi ym mhob un.")
_LIBRARY = (P, "History of Wales Library", "The Mabinogion (Lady Charlotte Guest), the Liber Landavensis (W. J. Rees), Nennius (J. A. Giles) and The Four Ancient Books of Wales (W. F. Skene)",
            "historyofwales.cymru/en/library", "The old texts read in full, with Welsh and English side by side where the book has both.",
            "Yr hen destunau’n llawn, y Gymraeg a’r Saesneg ochr yn ochr lle mae’r ddwy yn y llyfr.")

# ---------------------------------------------------------------------------------------------------------------------
# Duran son of Arthur
# ---------------------------------------------------------------------------------------------------------------------
LONG["duran-ap-arthur"] = dict(
    refs=[_ROWLAND, _EVANS, _WCD_REF, TRIADS, GUEST_MABINOGION, MABINOGION, BARTRUM_EWGT, _LIBRARY],
    figs={
        "am3b-blackbook": fig("Black Book of Carmarthen (f.29.v).jpg", "National Library of Wales", CC0,
                              "A page of the Black Book of Carmarthen, the book of about 1250 that keeps the poems in which Arthur’s son Llacheu is praised and mourned",
                              "Tudalen o Lyfr Du Caerfyrddin, y llyfr o tua 1250 sy’n cadw’r cerddi lle molir ac y galerir Llacheu, mab Arthur", 735, 900),
        "am3b-gamber": fig("Oak at Gamber Head - geograph.org.uk - 1864742.jpg", "Jonathan Billinger", SA2,
                           "Gamber Head in Ergyng, the spring the History of the Britons calls Llygad Amr, beside the grave of Amr son of Arthur",
                           "Gamber Head yn Ergyng, y ffynnon y mae Hanes y Brythoniaid yn ei galw’n Llygad Amr, wrth fedd Amr fab Arthur", 640, 427),
    },
    en=[
        "Duran son of Arthur is remembered in three lines of Welsh verse. They make a single englyn, spoken over a young man fallen on the field, and the book that keeps them names the speaker as Arthur himself: a king asking one of his men to drive the crow from the face of his son, and remembering the mother who reared him. Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing, and Duran stands with Llacheu, Amr, Gwydre and Cydfan among the sons that the old Welsh books give him.[[cite:am3b-mj-duran,am3b-wcd-arthur]]",
        "|| When | Age of Arthur",
        "|| Father | Arthur, king of the Britons[[cite:am3b-mj-duran]]",
        "|| Mother | Not named; the englyn says she reared him dearly and lovingly[[cite:am3b-mj-duran]]",
        "|| Remembered in | A three-line englyn credited to Arthur[[cite:am3b-evans-131]]",
        "|| Kept in | Mostyn MS 131, page 770, written by John Jones of Gellilyfdy between 1605 and 1618[[cite:am3b-evans-131]]",
        "|| Called on | Sanddef Bryd Angel, ‘Angel-Face’, of Arthur’s court[[cite:am3b-mj-duran,am3b-wcd-sandde]]",
        "## The Three Lines",
        "John Jones of Gellilyfdy wrote the englyn down in the spelling of his day: ‘Sandde gyrr y vran / odd i ar wyneb dvran / kv anwyl i magodd i vam.’ He set the name Arthvr, Arthur, beside it as the name of its author, in the same way that the englynion around it carry the names of their poets.[[cite:am3b-evans-131]] In modern Cymraeg (Welsh) the lines read: ‘Sanddef, gyr y frân oddi ar wyneb Duran; yn gu ac yn annwyl y magodd ei fam ef.’ In English: ‘Sanddef, drive the crow from the face of Duran: dearly and lovingly his mother reared him.’[[cite:am3b-mj-duran]]",
        "The first two lines belong to the field. The crow has come down among the fallen, and the father’s first thought is to keep it from the face of his son, so he calls by name on a man who stands beside him. The third line turns from the field to home. Cu and annwyl are two old Welsh words for dear and beloved, and together they say that Duran was a son greatly loved from his childhood. The englyn names no battle and no enemy. The place where Duran fell is the field where the crows came down, and the verse keeps no other name for it.[[cite:am3b-mj-duran]]",
        "Mary Jones, who gives the englyn in her library of old Welsh texts, titles it The Death of Duran son of Arthur, and notes that Duran, like Arthur’s other sons Amr and Llacheu, falls early in his life. Jenny Rowland printed it in Early Welsh Saga Poetry in 1990, on pages 250 and 251, in her edition of the englynion of the old Welsh stories.[[cite:am3b-mj-duran]]",
        "-> text-duran.html | The Death of Duran son of Arthur, the englyn itself",
        "## Arthur’s Own Voice",
        "The englynion of the old Welsh stories are often spoken by someone inside the story, at the moment when it matters most. The stanzas of Llywarch Hen and Heledd are of this kind, and so is the Duran englyn: it is the voice of a person in the story, and the person is Arthur.[[cite:am3b-mj-duran]]",
        "This is not the only place where the old poets let Arthur speak. In Pa Gŵr yw’r Porthor?, in the Black Book of Carmarthen, Arthur stands at a gate and talks with the gatekeeper Glewlwyd Gafaelfawr, and tells him of the past deeds of himself and his men.[[cite:am3b-wcd-arthur]] There he is the king who names his warriors; in the Duran englyn he is the father who names his son. Both pictures come from the same Welsh memory of Arthur and his court.",
        "-> person-arthur.html | Arthur, King of the Britons",
        "-> person-glewlwyd.html | Glewlwyd Gafaelfawr, the gatekeeper Arthur speaks to in Pa Gŵr",
        "## Sanddef of the Angel’s Face",
        "The man Arthur calls on is Sanddef, and the stories know him well. Culhwch ac Olwen names him in the roll of Arthur’s court as Sandde Bryd Angel, Angel-Face, and tells why. ‘No one touched him with a spear in the battle of Camlan because of his beauty; all thought he was a ministering angel.’ Beside him in the roll stand the two others who came through Camlan: Morfran son of Tegid, whom no one struck because all took him for a devil, and Cynwyl Sant, the last man to part from Arthur, on his horse Hengroen.[[cite:am3b-cul-sandde]]",
        "Peter Bartrum gathered what else the Welsh books say of him. A later triad counts Sandde among the three knights of Arthur’s court whom no one could refuse anything, Sandde because of his beauty. Mostyn MS 144, in a part written in 1656, names him among seven men who escaped from the battle of Camlan. His name was so well known that the pedigree writers gave the title Bryd Angel to another Sandde as well, a son of Llywarch Hen.[[cite:am3b-wcd-sandde]] So in the Duran englyn Arthur turns to the one man on whom no enemy would lay a hand, and asks him to guard the face of his son.",
        "-> battle-camlan.html | Camlan, the battle that Sanddef came through",
        "## The Book That Keeps Him",
        "Duran is known from one book. Mostyn MS 131 is Llyfr Englynion Gellilyfdy, the book of englynion of Gellilyfdy: a paper book of more than a thousand pages, bound in white vellum, written by John Jones of Gellilyfdy between 1605 and 1618. It came to the library at Mostyn Hall from the library of Corsygedol in Merioneth.[[cite:am3b-evans-131]] John Jones was the friend of Robert Vaughan of Hengwrt, and the two of them saved and copied many of the old books of Wales.",
        "The book opens with an index of the first line of every englyn in it, and its first part begins with the englyn book of Siôn ap Wiliam ap Siôn. In the second part, from page 328, John Jones set the englynion in the order of the alphabet. That is why the Duran englyn, which begins with Sandde, stands on page 770 between an englyn beginning ‘Svl, Grwener, Mercher’ and one beginning ‘Syr Edward Pilstun’, on pages that also carry the work of Dafydd Nanmor, Tudur Aled and Dafydd ap Gwilym.[[cite:am3b-evans-131]] J. Gwenogvryn Evans printed the three lines in full in his Report on Manuscripts in the Welsh Language in 1898, and Mary Jones’s edition gives them from his page.[[cite:am3b-evans-131,am3b-mj-duran]]",
        "-> person-robert-vaughan-hengwrt.html | Robert Vaughan of Hengwrt, John Jones’s friend among the keepers of the old books",
        "## When the Ravens Cried over Blood",
        "!! am3b-blackbook",
        "The crow over Duran belongs to the oldest language of Welsh verse about Arthur’s sons. In the Black Book of Carmarthen, Gwyn ap Nudd tells Gwyddno Garanhir of the battles he has seen, and one of them is the fall of Arthur’s son: ‘I have been where Llachau was slain, the son of Arthur, extolled in songs, when the ravens screamed over blood.’ The same words are said of Gwenddolau son of Ceidio, ‘the pillar of songs’, so the cry of the ravens is the poets’ way of marking the death of a great man.[[cite:am3b-sk-gwyn]]",
        "Llacheu’s death was still remembered by the poets of the princes. Bleddyn Fardd, about 1270, sang of a fall ‘as Llacheu was slain below Llechysgar’, and Lewis Morris and Ifor Williams placed Llechysgar in Powys.[[cite:am3b-wcd-llacheu]] Llacheu has his place and his ravens; Duran has his crow and his father’s voice. The two sons are remembered in the same way, at the moment of their fall.",
        "-> person-llacheu.html | Llacheu son of Arthur, mourned in the Black Book of Carmarthen",
        "-> person-gwyn-ap-nudd.html | Gwyn ap Nudd, who saw where Llacheu was slain",
        "## The Sons of Arthur",
        "The Welsh books give Arthur a line of sons, and each is remembered in his own place. Llacheu fought beside Cai in Pa Gŵr and sat among his father’s counsellors in Rhonabwy’s Dream, and the Triads count him one of the Three Well-Endowed Men of the Island of Britain.[[cite:am3b-wcd-llacheu]] Gwydre fell at Cwm Cerwyn in Mynydd Preseli, where the boar Twrch Trwyth made a second stand and ‘slew Gwydre the son of Arthur’.[[cite:am3b-cul-gwydre]]",
        "!! am3b-gamber",
        "Amr lies in Ergyng. The History of the Britons, among its Wonders of Britain, tells of a grave beside a spring called Llygad Amr, the Eye of Amr, where ‘Amr, the son of Arthur the soldier’ was buried, a grave that is never found the same length twice.[[cite:am3b-hb-amr]] Bartrum took him to be the Amhar son of Arthur who, in the story of Geraint, is one of the four young men who guard Arthur’s bed at his court.[[cite:am3b-wcd-amhar,am3b-geraint]] Cydfan is named in the pedigrees, as the son of Arthur and Eleirch daughter of Iaen.[[cite:am3b-wcd-iaen]]",
        "Peter Bartrum’s table of Arthur’s family lists four sons: Amhar, Gwydre, Llacheu and Cydfan.[[cite:am3b-wcd-arthur]] Duran comes from a different kind of source from all of them. He is not in a story, a chronicle or a pedigree, but in a single englyn copied into a book of englynion, and he is known by his father’s grief rather than by his own deeds.[[cite:am3b-mj-duran]]",
        "-> person-amr.html | Amr son of Arthur, buried at Llygad Amr",
        "-> person-gwydre.html | Gwydre son of Arthur, who fell at Cwm Cerwyn",
        "-> person-cydfan-ap-arthur.html | Cydfan son of Arthur, named in Bonedd yr Arwyr",
        "## By the Usk at Caerleon",
        "The stories set Arthur’s chief court at Caerleon. In Peredur, ‘Arthur was at Caerlleon upon Usk, his principal palace’.[[cite:am3b-peredur]] The Book of Llandaff, written at Llandaff in the twelfth century, records the bounds of the land of the martyrs Julius and Aaron there, and the bounds follow two brooks: ‘the brook Merthyr, that is Amir’, and ‘the brook Lechou’.[[cite:am3b-ll-julius]] A. W. Wade-Evans saw that these are the names of two of Arthur’s sons, Amr and Llacheu, written on the streams beside Arthur’s court.[[cite:am3b-wcd-amhar]]",
        "The same book names a son of Athrwys outright. ‘Morgan son of Athrwys gave the church of Ystrat-hafren’ to Saint Dyfrig and Saint Teilo, in the hand of Bishop Berthgwyn, and after him King Ithael son of Morgan restored that church to the bishop.[[cite:am3b-ll-morgan]] Morgan became king of Glywysing and Gwent. Duran, Llacheu, Amr, Gwydre and Cydfan are the sons whom Welsh tradition remembers at the places where they fell or in the lines that name them.",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, son of Athrwys, king of Glywysing and Gwent",
        "-> story-arthur-ii.html | Athrwys son of Meurig, Arthur, in the Book of Llandaff",
        "## A Father’s Englyn",
        "Everything Wales knows of Duran is held in three lines. A crow on the field, a king who calls his fairest warrior to drive it away, and a mother who reared her son dearly and lovingly: that is the whole of his story, kept by a copyist of Gellilyfdy in a book finished in 1618. J. Gwenogvryn Evans printed the three lines in his report in 1898.[[cite:am3b-evans-131,am3b-mj-duran]] The englyn gives Duran a father, a mother and a place among the sons of Arthur, Llacheu, Amr, Gwydre and Cydfan. It gives Arthur something no chronicle gives him: the voice of a father standing over his son.",
    ],
    cy=[
        "Cofir Duran fab Arthur mewn tair llinell o farddoniaeth Gymraeg. Un englyn ydynt, wedi’i lefaru uwchben gŵr ifanc a syrthiodd ar y maes, ac mae’r llyfr sy’n eu cadw yn enwi Arthur ei hun yn llefarydd: brenin yn gofyn i un o’i wŷr yrru’r frân oddi ar wyneb ei fab, ac yn cofio’r fam a’i magodd. Yn ôl traddodiad Cymru Athrwys ap Meurig, brenin Gwent a Glywysing, oedd Arthur, ac mae Duran yn sefyll gyda Llacheu, Amr, Gwydre a Chydfan ymhlith y meibion y mae’r hen lyfrau Cymraeg yn eu rhoi iddo.[[cite:am3b-mj-duran,am3b-wcd-arthur]]",
        "|| Pryd | Oes Arthur",
        "|| Tad | Arthur, brenin y Brythoniaid[[cite:am3b-mj-duran]]",
        "|| Mam | Heb ei henwi; dywed yr englyn iddi ei fagu’n gu ac yn annwyl[[cite:am3b-mj-duran]]",
        "|| Cofir yn | Englyn tair llinell a briodolir i Arthur[[cite:am3b-evans-131]]",
        "|| Cedwir yn | Llawysgrif Mostyn 131, tudalen 770, a ysgrifennwyd gan John Jones o Gellilyfdy rhwng 1605 a 1618[[cite:am3b-evans-131]]",
        "|| Y gŵr y geilw arno | Sanddef Bryd Angel, o lys Arthur[[cite:am3b-mj-duran,am3b-wcd-sandde]]",
        "## Y Tair Llinell",
        "Ysgrifennodd John Jones o Gellilyfdy yr englyn yn orgraff ei oes: ‘Sandde gyrr y vran / odd i ar wyneb dvran / kv anwyl i magodd i vam.’ Gosododd yr enw Arthvr, Arthur, wrth ei ochr yn enw ei awdur, yn yr un modd ag y mae’r englynion o’i gwmpas yn dwyn enwau eu beirdd.[[cite:am3b-evans-131]] Mewn Cymraeg heddiw mae’r llinellau’n darllen: ‘Sanddef, gyr y frân oddi ar wyneb Duran; yn gu ac yn annwyl y magodd ei fam ef.’ Yn Saesneg: ‘Sanddef, drive the crow from the face of Duran: dearly and lovingly his mother reared him.’[[cite:am3b-mj-duran]]",
        "I’r maes y perthyn y ddwy linell gyntaf. Mae’r frân wedi disgyn ymhlith y meirw, a meddwl cyntaf y tad yw ei chadw oddi ar wyneb ei fab, felly mae’n galw wrth ei enw ar ŵr sy’n sefyll wrth ei ochr. Mae’r drydedd linell yn troi o’r maes i’r cartref. Dau hen air Cymraeg am rywun hoff ac annwyl yw cu ac annwyl, a gyda’i gilydd maent yn dweud mai mab a garwyd yn fawr o’i blentyndod oedd Duran. Nid yw’r englyn yn enwi na brwydr na gelyn. Y man lle syrthiodd Duran yw’r maes lle disgynnodd y brain, ac nid yw’r pennill yn cadw’r un enw arall arno.[[cite:am3b-mj-duran]]",
        "Mae Mary Jones, sy’n rhoi’r englyn yn ei llyfrgell o hen destunau Cymraeg, yn ei alw’n Farwnad Duran fab Arthur, ac yn nodi bod Duran, fel meibion eraill Arthur, Amr a Llacheu, yn syrthio’n gynnar yn ei fywyd. Argraffodd Jenny Rowland ef yn Early Welsh Saga Poetry yn 1990, ar dudalennau 250 a 251, yn ei hargraffiad o englynion yr hen straeon Cymraeg.[[cite:am3b-mj-duran]]",
        "-> text-duran.html | Marwnad Duran, yr englyn ei hun",
        "## Llais Arthur ei Hun",
        "Yn aml llefarir englynion yr hen straeon Cymraeg gan rywun o fewn y stori, ar yr awr pan mae fwyaf o bwys. O’r math hwn y mae penillion Llywarch Hen a Heledd, ac felly englyn Duran hefyd: llais person yn y stori ydyw, a’r person hwnnw yw Arthur.[[cite:am3b-mj-duran]]",
        "Nid dyma’r unig fan lle mae’r hen feirdd yn gadael i Arthur siarad. Yn Pa Gŵr yw’r Porthor?, yn Llyfr Du Caerfyrddin, mae Arthur yn sefyll wrth borth ac yn ymddiddan â’r porthor Glewlwyd Gafaelfawr, ac yn adrodd wrtho gampau’r gorffennol a wnaeth ef a’i wŷr.[[cite:am3b-wcd-arthur]] Yno ef yw’r brenin sy’n enwi ei ryfelwyr; yn englyn Duran ef yw’r tad sy’n enwi ei fab. O’r un cof Cymreig am Arthur a’i lys y daw’r ddau ddarlun.",
        "-> person-arthur.html | Arthur, Brenin y Brythoniaid",
        "-> person-glewlwyd.html | Glewlwyd Gafaelfawr, y porthor y mae Arthur yn siarad ag ef yn Pa Gŵr",
        "## Sanddef Wyneb Angel",
        "Sanddef yw’r gŵr y mae Arthur yn galw arno, ac mae’r straeon yn ei adnabod yn dda. Mae Culhwch ac Olwen yn ei enwi yn rhestr llys Arthur fel Sandde Bryd Angel, ac yn dweud pam. Ni chyffyrddodd neb ag ef â gwaywffon ym mrwydr Camlan oherwydd ei harddwch, gan y tybiai pawb mai angel gwasanaethgar ydoedd. Wrth ei ochr yn y rhestr saif y ddau arall a ddaeth drwy Gamlan: Morfran fab Tegid, na thrawodd neb ef am y tybiai pawb mai cythraul ydoedd, a Chynwyl Sant, y gŵr olaf i ymadael ag Arthur, ar ei farch Hengroen.[[cite:am3b-cul-sandde]]",
        "Casglodd Peter Bartrum yr hyn arall a ddywed y llyfrau Cymraeg amdano. Mae triawd diweddarach yn cyfrif Sandde ymhlith tri marchog llys Arthur na allai neb wrthod dim iddynt, Sandde oherwydd ei harddwch. Mae Llawysgrif Mostyn 144, mewn rhan a ysgrifennwyd yn 1656, yn ei enwi ymhlith saith gŵr a ddihangodd o frwydr Camlan. Roedd ei enw mor adnabyddus fel y rhoddodd ysgrifenwyr yr achau y teitl Bryd Angel i Sandde arall hefyd, mab i Lywarch Hen.[[cite:am3b-wcd-sandde]] Felly yn englyn Duran mae Arthur yn troi at yr un gŵr na roddai’r un gelyn law arno, ac yn gofyn iddo warchod wyneb ei fab.",
        "-> battle-camlan.html | Camlan, y frwydr y daeth Sanddef drwyddi",
        "## Y Llyfr sy’n ei Gadw",
        "O un llyfr yr adwaenir Duran. Llawysgrif Mostyn 131 yw Llyfr Englynion Gellilyfdy: llyfr papur o fwy na mil o dudalennau, wedi’i rwymo mewn memrwn gwyn, a ysgrifennwyd gan John Jones o Gellilyfdy rhwng 1605 a 1618. Daeth i’r llyfrgell yn Neuadd Mostyn o lyfrgell Corsygedol ym Meirionnydd.[[cite:am3b-evans-131]] Roedd John Jones yn gyfaill i Robert Vaughan o Hengwrt, ac achubodd a chopïodd y ddau lawer o hen lyfrau Cymru.",
        "Mae’r llyfr yn agor â mynegai i linell gyntaf pob englyn sydd ynddo, ac mae ei ran gyntaf yn dechrau â llyfr englynion Siôn ap Wiliam ap Siôn. Yn yr ail ran, o dudalen 328 ymlaen, gosododd John Jones yr englynion yn nhrefn yr wyddor. Dyna pam y mae englyn Duran, sy’n dechrau â Sandde, yn sefyll ar dudalen 770 rhwng englyn sy’n dechrau ‘Svl, Grwener, Mercher’ ac un sy’n dechrau ‘Syr Edward Pilstun’, ar dudalennau sydd hefyd yn cario gwaith Dafydd Nanmor, Tudur Aled a Dafydd ap Gwilym.[[cite:am3b-evans-131]] Argraffodd J. Gwenogvryn Evans y tair llinell yn llawn yn ei Report on Manuscripts in the Welsh Language yn 1898, ac o’i dudalen ef y mae argraffiad Mary Jones yn eu rhoi.[[cite:am3b-evans-131,am3b-mj-duran]]",
        "-> person-robert-vaughan-hengwrt.html | Robert Vaughan o Hengwrt, cyfaill John Jones ymhlith ceidwaid yr hen lyfrau",
        "## Pan Sgrechiai’r Brain ar Waed",
        "!! am3b-blackbook",
        "Mae’r frân uwchben Duran yn perthyn i iaith hynaf barddoniaeth Gymraeg am feibion Arthur. Yn Llyfr Du Caerfyrddin, mae Gwyn ap Nudd yn adrodd wrth Wyddno Garanhir am y brwydrau a welodd, ac un ohonynt yw cwymp mab Arthur: ‘Mi a fûm lle lladdwyd Llacheu, mab Arthur, a folwyd mewn cerddi, pan sgrechiai’r brain ar waed.’ Dywedir yr un geiriau am Wenddolau fab Ceidio, ‘colofn y cerddi’, felly sgrech y brain yw ffordd y beirdd o nodi marw gŵr mawr.[[cite:am3b-sk-gwyn]]",
        "Roedd beirdd y tywysogion yn dal i gofio marw Llacheu. Canodd Bleddyn Fardd, tua 1270, am gwymp ‘fal y llas Llacheu is Llechysgar’, a gosododd Lewis Morris ac Ifor Williams Lechysgar ym Mhowys.[[cite:am3b-wcd-llacheu]] Mae gan Lacheu ei le a’i frain; mae gan Duran ei frân a llais ei dad. Cofir y ddau fab yn yr un modd, ar awr eu cwymp.",
        "-> person-llacheu.html | Llacheu fab Arthur, y galerir amdano yn Llyfr Du Caerfyrddin",
        "-> person-gwyn-ap-nudd.html | Gwyn ap Nudd, a welodd y man lle lladdwyd Llacheu",
        "## Meibion Arthur",
        "Mae’r llyfrau Cymraeg yn rhoi i Arthur linach o feibion, a chofir pob un yn ei le ei hun. Ymladdodd Llacheu wrth ochr Cai yn Pa Gŵr ac eisteddodd ymhlith cynghorwyr ei dad ym Mreuddwyd Rhonabwy, ac mae’r Trioedd yn ei gyfrif yn un o Dri Deifniog Ynys Prydain.[[cite:am3b-wcd-llacheu]] Syrthiodd Gwydre yng Nghwm Cerwyn ym Mynydd Preseli, lle safodd y Twrch Trwyth eilwaith ac y lladdodd ‘Wydre fab Arthur’.[[cite:am3b-cul-gwydre]]",
        "!! am3b-gamber",
        "Yn Ergyng y gorwedd Amr. Mae Hanes y Brythoniaid, ymhlith ei Ryfeddodau Prydain, yn sôn am fedd wrth ffynnon a elwir Llygad Amr, lle claddwyd ‘Amr, mab Arthur filwr’, bedd na cheir byth yr un hyd ddwywaith.[[cite:am3b-hb-amr]] Cymerodd Bartrum mai ef yw Amhar fab Arthur sydd, yn stori Geraint, yn un o’r pedwar llanc sy’n gwarchod gwely Arthur yn ei lys.[[cite:am3b-wcd-amhar,am3b-geraint]] Enwir Cydfan yn yr achau, yn fab i Arthur ac Eleirch ferch Iaen.[[cite:am3b-wcd-iaen]]",
        "Mae tabl Peter Bartrum o deulu Arthur yn rhestru pedwar mab: Amhar, Gwydre, Llacheu a Chydfan.[[cite:am3b-wcd-arthur]] Daw Duran o fath gwahanol o ffynhonnell i bob un ohonynt. Nid mewn stori, cronicl nac ach y mae, ond mewn un englyn a gopïwyd i lyfr englynion, ac fe’i hadwaenir drwy alar ei dad yn hytrach na thrwy ei gampau ei hun.[[cite:am3b-mj-duran]]",
        "-> person-amr.html | Amr fab Arthur, a gladdwyd yn Llygad Amr",
        "-> person-gwydre.html | Gwydre fab Arthur, a syrthiodd yng Nghwm Cerwyn",
        "-> person-cydfan-ap-arthur.html | Cydfan fab Arthur, a enwir ym Monedd yr Arwyr",
        "## Wrth Wysg yng Nghaerllion",
        "Mae’r straeon yn gosod prif lys Arthur yng Nghaerllion. Yn Peredur, roedd Arthur ‘yng Nghaerllion ar Wysg, ei brif lys’.[[cite:am3b-peredur]] Mae Llyfr Llandaf, a ysgrifennwyd yn Llandaf yn y ddeuddegfed ganrif, yn cofnodi terfynau tir y merthyron Iŵl ac Aaron yno, ac mae’r terfynau’n dilyn dwy nant: ‘nant Merthyr, sef Amir’, a ‘nant Lechou’.[[cite:am3b-ll-julius]] Gwelodd A. W. Wade-Evans mai enwau dau o feibion Arthur, Amr a Llacheu, yw’r rhain, wedi’u hysgrifennu ar y nentydd wrth ymyl llys Arthur.[[cite:am3b-wcd-amhar]]",
        "Mae’r un llyfr yn enwi mab i Athrwys yn blaen. Rhoddodd ‘Morgan fab Athrwys’ eglwys Ystrad Hafren i Sant Dyfrig a Sant Teilo, yn llaw’r Esgob Berthgwyn, ac ar ei ôl adferodd y Brenin Ithael fab Morgan yr eglwys honno i’r esgob.[[cite:am3b-ll-morgan]] Daeth Morgan yn frenin Glywysing a Gwent. Duran, Llacheu, Amr, Gwydre a Chydfan yw’r meibion y mae traddodiad Cymru yn eu cofio yn y mannau lle syrthiasant neu yn y llinellau sy’n eu henwi.",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, mab Athrwys, brenin Glywysing a Gwent",
        "-> story-arthur-ii.html | Athrwys fab Meurig, Arthur, yn Llyfr Llandaf",
        "## Englyn Tad",
        "Mae popeth y mae Cymru’n ei wybod am Duran wedi’i gadw mewn tair llinell. Brân ar y maes, brenin sy’n galw ar y tecaf o’i ryfelwyr i’w gyrru ymaith, a mam a fagodd ei mab yn gu ac yn annwyl: dyna’r cyfan o’i stori, wedi’i chadw gan gopïwr o Gellilyfdy mewn llyfr a orffennwyd yn 1618. Argraffodd J. Gwenogvryn Evans y tair llinell yn ei adroddiad yn 1898.[[cite:am3b-evans-131,am3b-mj-duran]] Mae’r englyn yn rhoi i Duran dad, mam a lle ymhlith meibion Arthur, Llacheu, Amr, Gwydre a Chydfan. Mae’n rhoi i Arthur rywbeth na rydd yr un cronicl iddo: llais tad yn sefyll uwchben ei fab.",
    ],
)

# ---------------------------------------------------------------------------------------------------------------------
# Cydfan son of Arthur
# ---------------------------------------------------------------------------------------------------------------------
LONG["cydfan-ap-arthur"] = dict(
    refs=[BARTRUM_EWGT, _WCD_REF, GUEST_MABINOGION, MABINOGION, TRIADS, _ROWLAND, _LIBRARY],
    figs={
        "am3b-berwyn": fig("Cadair Berwyn.jpg", "Stemonitis", PD,
                           "The Berwyn hills at Cadair Berwyn: Llandrillo in Edeirnion, where a township bears the name Garthiaen, lies at the foot of the range",
                           "Mynydd y Berwyn yng Nghadair Berwyn: mae Llandrillo yn Edeirnion, lle mae trefgordd yn dwyn yr enw Garthiaen, wrth droed y mynydd", 644, 450),
        "am3b-caerleon": fig("Caerleon Amphitheatre (3536172266).jpg", "Alun Salt", SA2,
                             "The Roman amphitheatre at Caerleon on the Usk, the town the Welsh stories call Arthur’s principal court",
                             "Yr amffitheatr Rufeinig yng Nghaerllion ar Wysg, y dref y mae’r straeon Cymraeg yn ei galw’n brif lys Arthur", 1280, 960),
    },
    en=[
        "Cydfan son of Arthur is named in the old Welsh pedigrees of the heroes. The tract that Peter Bartrum printed as part of Bonedd yr Arwyr, the Descent of the Heroes, lists the children of Iaen, and at the end of the list it names Iaen’s daughter Eleirch as the mother of Cydfan son of Arthur. With that line Cydfan takes his place among the sons that the Welsh books give to Arthur, beside Llacheu, Amr, Gwydre and Duran. Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing.[[cite:am3b-wcd-iaen,am3b-wcd-arthur]]",
        "|| When | Age of Arthur",
        "|| Father | Arthur, king of the Britons[[cite:am3b-wcd-iaen]]",
        "|| Mother | Eleirch daughter of Iaen[[cite:am3b-wcd-iaen]]",
        "|| Grandfather | Iaen, whose sons stand at Arthur’s court in Culhwch ac Olwen[[cite:am3b-wcd-iaen,am3b-cul-iaen]]",
        "|| Mother’s brothers | Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy and Llychlyn[[cite:am3b-wcd-iaen]]",
        "|| Named in | The Hanesyn Hen tract, Bonedd yr Arwyr section 2, in Bartrum’s Early Welsh Genealogical Tracts, page 85[[cite:am3b-wcd-iaen]]",
        "## The Line That Names Him",
        "Everything the old books say of Cydfan is in one entry of a pedigree. It sets out the family of Iaen: his sons Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy and Llychlyn, and a daughter, Eleirch, mother of Cydfan son of Arthur.[[cite:am3b-wcd-iaen]] The line gives Cydfan a father, a mother, a grandfather and six uncles, and so places him in a whole family at Arthur’s side.",
        "Peter Bartrum gave Cydfan a headword of his own in his Welsh Classical Dictionary, ‘Cydfan ab Arthur’, and sent the reader from it to Iaen, where the pedigree is set out. In the dictionary’s table of Arthur’s family he lists Arthur’s sons as Amhar, Gwydre, Llacheu and Cydfan.[[cite:am3b-wcd-iaen,am3b-wcd-arthur]] So Cydfan stands in Bartrum’s table beside Llacheu of the Black Book and Gwydre of the great hunt, one of the four sons of Arthur in that table.",
        "-> person-arthur.html | Arthur, King of the Britons",
        "## The Hanesyn Hen",
        "The tract that names Cydfan is the one Bartrum called the Hanesyn Hen, the old short history, the first part of the collection he printed in 1966 as Bonedd yr Arwyr in his Early Welsh Genealogical Tracts. It is a book of the families of the heroes. Its first section gives the children of Cyndrwyn, the father of Cynddylan of Powys; the second gives the children of Iaen; the third the sons of Caw; and others follow for the sons of Llywarch Hen, of Cynfarch, of Urien and the children of Dôn.[[cite:am3b-wcd-hanesyn,am3b-wcd-iaen]]",
        "These are the great families of the old Welsh stories and poems, the households of Powys, of the North and of the Mabinogi, and Cydfan’s mother’s family stands second among them. Bartrum used the Hanesyn Hen texts as a measure for the other pedigrees: writing of a line of Arthur’s grandfather Amlawdd Wledig first recorded by the poet Gutun Owain, he judged that ‘it does not rank with the “Hanesyn Hen” texts, but it has respectable authority’.[[cite:am3b-wcd-hanesyn]]",
        "-> person-caw-o-brydyn.html | Caw of Prydyn, whose sons follow the children of Iaen in the same tract",
        "-> person-llywarch-hen.html | Llywarch Hen, whose sons are listed in the Hanesyn Hen",
        "-> person-urien-rheged.html | Urien of Rheged, whose sons are listed in the Hanesyn Hen",
        "## Eleirch, the Swans",
        "Cydfan’s mother has one of the loveliest names in the pedigrees. Eleirch is an old plural of alarch, swan, so her name means swans.[[cite:am3b-gpc-alarch]] Geiriadur Prifysgol Cymru, the great dictionary of Cymraeg (Welsh), gives among its early examples of the word a line from the Book of Aneirin about the war band of the Gododdin, whose horses were ‘eiliv eleirch’, the colour of swans.[[cite:am3b-gpc-alarch]]",
        "The pedigree names her only as Iaen’s daughter and Cydfan’s mother. Bartrum gave her an entry of her own, ‘Eleirch ferch Iaen, mother of Cydfan ab Arthur’, and through her the family of Iaen is joined to the family of Arthur.[[cite:am3b-wcd-iaen]]",
        "## The Sons of Iaen at Arthur’s Court",
        "Iaen’s sons are at Arthur’s court in Culhwch ac Olwen, the oldest long story of Arthur. In the great roll of Arthur’s men the story names ‘Teregud the son of Iaen, and Sulyen the son of Iaen, and Bradwen the son of Iaen, and Moren the son of Iaen, and Siawn the son of Iaen, and Cradawc the son of Iaen’, and adds of them: ‘They were men of Caerdathal, of Arthur’s kindred on his father’s side.’ The Welsh of the Red Book of Hergest reads ‘Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat.’[[cite:am3b-cul-iaen]]",
        "Bartrum noted that the Welsh words can also be read ‘on their father’s side’, and that two names, Siawn and Caradog, stand in both lists of Iaen’s sons, the story’s and the pedigree’s.[[cite:am3b-wcd-iaen]] Both lists keep the same order of families, too: in Culhwch ac Olwen the sons of Caw follow straight after the sons of Iaen, and in the Hanesyn Hen the sons of Caw come in the section after the children of Iaen.[[cite:am3b-cul-iaen,am3b-wcd-hanesyn]] So Cydfan’s uncles belonged to the company of Arthur’s court, and his mother’s people were Arthur’s own kindred.",
        "-> person-culhwch.html | Culhwch, the hero of the story that names the sons of Iaen",
        "-> legend-culhwch.html | Culhwch and Olwen, the whole story",
        "## Caer Dathyl and Garthiaen",
        "The story calls Iaen’s sons men of Caer Dathal, and Bartrum took this to be Caer Dathyl in Arfon.[[cite:am3b-wcd-iaen]] That is the court of Math son of Mathonwy in the Fourth Branch of the Mabinogi: ‘Math dwelt always at Caer Dathyl, in Arvon’, while his nephews Gilfaethwy and Eneyd, sons of Dôn, went the circuit of the land, and it was to Math at Caer Dathyl that Gwydion and his men came home.[[cite:am3b-math]] Through his mother, then, Cydfan was tied in the stories to the royal seat of Gwynedd in the Mabinogi.",
        "!! am3b-berwyn",
        "Bartrum noted one more place that carries Iaen’s name. Garthiaen is a township in the parish of Llandrillo in Edeirnion, at the foot of the Berwyn hills.[[cite:am3b-wcd-iaen]] Between Arfon in the west and Edeirnion on the Dee, the names of Iaen’s family are written across the north of Wales.",
        "-> person-math.html | Math son of Mathonwy, whose court was Caer Dathyl",
        "-> person-gwydion.html | Gwydion son of Dôn, who came home to Caer Dathyl",
        "## Arthur’s Sons in the Welsh Books",
        "Cydfan is one of a line of sons. Llacheu is praised and mourned in the Black Book of Carmarthen: he fought beside Cai, and Gwyn ap Nudd tells of the place ‘where Llachau was slain, the son of Arthur, extolled in songs, when the ravens screamed over blood’.[[cite:am3b-wcd-llacheu,am3b-sk-gwyn]] Gwydre fell at Cwm Cerwyn in the hunt of the Twrch Trwyth.[[cite:am3b-cul-gwydre]] Amr lies in Ergyng, by the spring of Llygad Amr, in a grave that is never found the same length twice.[[cite:am3b-hb-amr]]",
        "Duran is remembered in a single englyn that Mostyn MS 131 gives to Arthur himself: ‘Sanddef, drive the crow from the face of Duran: dearly and lovingly his mother reared him.’[[cite:am3b-mj-duran]] Each son comes to us from a different kind of text, a poem, a story, a list of wonders, an englyn. Cydfan comes from the pedigrees, and the pedigree names his mother.[[cite:am3b-wcd-iaen,am3b-wcd-arthur]]",
        "-> person-llacheu.html | Llacheu son of Arthur, mourned in the Black Book of Carmarthen",
        "-> person-gwydre.html | Gwydre son of Arthur, who fell at Cwm Cerwyn",
        "-> person-amr.html | Amr son of Arthur, buried at Llygad Amr",
        "-> person-duran-ap-arthur.html | Duran son of Arthur, in the englyn given to Arthur",
        "## By the Usk at Caerleon",
        "!! am3b-caerleon",
        "The Welsh stories place Arthur’s principal court at Caerleon on the Usk.[[cite:am3b-peredur]] The Book of Llandaff, written at Llandaff in the twelfth century, records the bounds of the land of the martyrs Julius and Aaron at Caerleon, and the bounds run by ‘the brook Merthyr, that is Amir’ and ‘the brook Lechou’.[[cite:am3b-ll-julius]] A. W. Wade-Evans saw in these the names of two of Arthur’s sons, Amr and Llacheu, kept on the streams of Gwent beside Arthur’s court.[[cite:am3b-wcd-amhar]]",
        "The same book names a son of Athrwys in a charter: ‘Morgan son of Athrwys gave the church of Ystrat-hafren’ to Saint Dyfrig and Saint Teilo, and King Ithael son of Morgan later restored it to the church of Llandaff.[[cite:am3b-ll-morgan]] Morgan became king of Glywysing and Gwent. Cydfan, like Llacheu, Amr, Gwydre and Duran, is one of the sons whom the Welsh books remember beside him.",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, son of Athrwys, king of Glywysing and Gwent",
        "-> story-arthur-ii.html | Athrwys son of Meurig, Arthur, in the Book of Llandaff",
        "## A Son in the Pedigrees",
        "Cydfan’s whole record is a single line, but it is a line in good company. It stands in the Hanesyn Hen beside the families of Cyndrwyn, Caw, Llywarch Hen and Urien; it names his mother Eleirch, the swans, and her brothers, two of whom stand at Arthur’s court in Culhwch ac Olwen as Arthur’s kindred.[[cite:am3b-wcd-iaen,am3b-wcd-hanesyn,am3b-cul-iaen]] Peter Bartrum, the editor of the early Welsh pedigrees, set him in the table of Arthur’s family as one of the four sons of Arthur.[[cite:am3b-wcd-arthur]] In that one line the son of Arthur has a mother by name, a grandfather, and a family of uncles at his father’s court, and so Cydfan son of Arthur keeps his place in the memory of the Cymry.",
    ],
    cy=[
        "Enwir Cydfan fab Arthur yn hen achau Cymraeg yr arwyr. Mae’r traethawd a argraffodd Peter Bartrum yn rhan o Fonedd yr Arwyr yn rhestru plant Iaen, ac ar ddiwedd y rhestr mae’n enwi Eleirch, merch Iaen, yn fam i Gydfan fab Arthur. Gyda’r llinell honno mae Cydfan yn cymryd ei le ymhlith y meibion y mae’r llyfrau Cymraeg yn eu rhoi i Arthur, wrth ochr Llacheu, Amr, Gwydre a Duran. Yn ôl traddodiad Cymru Athrwys ap Meurig, brenin Gwent a Glywysing, oedd Arthur.[[cite:am3b-wcd-iaen,am3b-wcd-arthur]]",
        "|| Pryd | Oes Arthur",
        "|| Tad | Arthur, brenin y Brythoniaid[[cite:am3b-wcd-iaen]]",
        "|| Mam | Eleirch ferch Iaen[[cite:am3b-wcd-iaen]]",
        "|| Taid | Iaen, y mae ei feibion yn llys Arthur yn Culhwch ac Olwen[[cite:am3b-wcd-iaen,am3b-cul-iaen]]",
        "|| Brodyr ei fam | Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy a Llychlyn[[cite:am3b-wcd-iaen]]",
        "|| Enwir yn | Traethawd Hanesyn Hen, Bonedd yr Arwyr adran 2, yn Early Welsh Genealogical Tracts Bartrum, tudalen 85[[cite:am3b-wcd-iaen]]",
        "## Y Llinell sy’n ei Enwi",
        "Mae popeth a ddywed yr hen lyfrau am Gydfan mewn un cofnod mewn ach. Mae’n gosod allan deulu Iaen: ei feibion Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy a Llychlyn, a merch, Eleirch, mam Cydfan fab Arthur.[[cite:am3b-wcd-iaen]] Mae’r llinell yn rhoi i Gydfan dad, mam, taid a chwe ewythr, ac felly’n ei osod mewn teulu cyfan wrth ochr Arthur.",
        "Rhoddodd Peter Bartrum air pennawd ei hun i Gydfan yn ei Welsh Classical Dictionary, ‘Cydfan ab Arthur’, ac anfon y darllenydd oddi yno at Iaen, lle gosodir yr ach allan. Yn nhabl y geiriadur o deulu Arthur mae’n rhestru meibion Arthur fel Amhar, Gwydre, Llacheu a Chydfan.[[cite:am3b-wcd-iaen,am3b-wcd-arthur]] Felly saif Cydfan yn nhabl Bartrum wrth ochr Llacheu y Llyfr Du a Gwydre’r helfa fawr, un o bedwar mab Arthur yn y tabl hwnnw.",
        "-> person-arthur.html | Arthur, Brenin y Brythoniaid",
        "## Yr Hanesyn Hen",
        "Y traethawd sy’n enwi Cydfan yw’r un a alwodd Bartrum yn Hanesyn Hen, rhan gyntaf y casgliad a argraffodd yn 1966 fel Bonedd yr Arwyr yn ei Early Welsh Genealogical Tracts. Llyfr teuluoedd yr arwyr ydyw. Mae ei adran gyntaf yn rhoi plant Cyndrwyn, tad Cynddylan o Bowys; mae’r ail yn rhoi plant Iaen; y drydedd feibion Caw; a daw eraill ar eu hôl am feibion Llywarch Hen, Cynfarch ac Urien a phlant Dôn.[[cite:am3b-wcd-hanesyn,am3b-wcd-iaen]]",
        "Dyma deuluoedd mawr yr hen straeon a’r cerddi Cymraeg, tylwythau Powys, y Gogledd a’r Mabinogi, ac mae teulu mam Cydfan yn ail yn eu plith. Defnyddiai Bartrum destunau’r Hanesyn Hen yn llinyn mesur i’r achau eraill: wrth sôn am ach i Amlawdd Wledig, taid Arthur, a gofnodwyd gyntaf gan y bardd Gutun Owain, barnodd nad yw’n cyfateb i destunau’r ‘Hanesyn Hen’, ond bod iddi awdurdod parchus.[[cite:am3b-wcd-hanesyn]]",
        "-> person-caw-o-brydyn.html | Caw o Brydyn, y mae ei feibion yn dilyn plant Iaen yn yr un traethawd",
        "-> person-llywarch-hen.html | Llywarch Hen, y rhestrir ei feibion yn yr Hanesyn Hen",
        "-> person-urien-rheged.html | Urien Rheged, y rhestrir ei feibion yn yr Hanesyn Hen",
        "## Eleirch, yr Elyrch",
        "Mae gan fam Cydfan un o’r enwau tlysaf yn yr achau. Hen luosog alarch yw eleirch, felly ystyr ei henw yw elyrch.[[cite:am3b-gpc-alarch]] Mae Geiriadur Prifysgol Cymru yn rhoi ymhlith ei enghreifftiau cynnar o’r gair linell o Lyfr Aneirin am osgordd y Gododdin, a’u meirch ‘eiliv eleirch’, o liw elyrch.[[cite:am3b-gpc-alarch]]",
        "Fel merch Iaen a mam Cydfan yn unig yr enwa’r ach hi. Rhoddodd Bartrum gofnod ei hun iddi, ‘Eleirch ferch Iaen, mam Cydfan ab Arthur’, a thrwyddi hi unir teulu Iaen â theulu Arthur.[[cite:am3b-wcd-iaen]]",
        "## Meibion Iaen yn Llys Arthur",
        "Mae meibion Iaen yn llys Arthur yn Culhwch ac Olwen, y stori hir hynaf am Arthur. Yn rhestr fawr gwŷr Arthur mae’r stori’n enwi Teregud fab Iaen, Sulien fab Iaen, Bradwen fab Iaen, Moren fab Iaen, Siawn fab Iaen a Charadog fab Iaen, ac yn ychwanegu amdanynt: ‘Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat’, gwŷr Caer Dathal oeddynt, cenedl i Arthur o blaid ei dad.[[cite:am3b-cul-iaen]]",
        "Nododd Bartrum y gellir darllen y geiriau Cymraeg hefyd fel ‘o blaid eu tad’, a bod dau enw, Siawn a Charadog, yn sefyll yn y ddwy restr o feibion Iaen, rhestr y stori a rhestr yr ach.[[cite:am3b-wcd-iaen]] Mae’r ddwy restr yn cadw’r un drefn o deuluoedd hefyd: yn Culhwch ac Olwen daw meibion Caw yn syth ar ôl meibion Iaen, ac yn yr Hanesyn Hen daw meibion Caw yn yr adran ar ôl plant Iaen.[[cite:am3b-cul-iaen,am3b-wcd-hanesyn]] Felly roedd ewythrod Cydfan yn perthyn i gwmni llys Arthur, a phobl ei fam yn genedl i Arthur ei hun.",
        "-> person-culhwch.html | Culhwch, arwr y stori sy’n enwi meibion Iaen",
        "-> legend-culhwch.html | Culhwch ac Olwen, y stori gyfan",
        "## Caer Dathyl a Garthiaen",
        "Mae’r stori’n galw meibion Iaen yn wŷr Caer Dathal, a chymerodd Bartrum mai Caer Dathyl yn Arfon yw hon.[[cite:am3b-wcd-iaen]] Dyna lys Math fab Mathonwy ym Mhedwaredd Gainc y Mabinogi: trigai Math bob amser yng Nghaer Dathyl yn Arfon, tra âi ei neiaint Gilfaethwy ac Eneyd, meibion Dôn, o amgylch y wlad, ac at Fath yng Nghaer Dathyl y daeth Gwydion a’i wŷr adref.[[cite:am3b-math]] Drwy ei fam, felly, roedd Cydfan wedi’i glymu yn y straeon wrth sedd frenhinol Gwynedd yn y Mabinogi.",
        "!! am3b-berwyn",
        "Nododd Bartrum un lle arall sy’n cario enw Iaen. Trefgordd ym mhlwyf Llandrillo yn Edeirnion, wrth droed mynydd y Berwyn, yw Garthiaen.[[cite:am3b-wcd-iaen]] Rhwng Arfon yn y gorllewin ac Edeirnion ar lan Dyfrdwy, mae enwau teulu Iaen wedi’u hysgrifennu ar draws gogledd Cymru.",
        "-> person-math.html | Math fab Mathonwy, a’i lys yng Nghaer Dathyl",
        "-> person-gwydion.html | Gwydion fab Dôn, a ddaeth adref i Gaer Dathyl",
        "## Meibion Arthur yn y Llyfrau Cymraeg",
        "Un o linach o feibion yw Cydfan. Molir a galerir Llacheu yn Llyfr Du Caerfyrddin: ymladdodd wrth ochr Cai, ac mae Gwyn ap Nudd yn sôn am y man ‘lle lladdwyd Llacheu, mab Arthur, a folwyd mewn cerddi, pan sgrechiai’r brain ar waed’.[[cite:am3b-wcd-llacheu,am3b-sk-gwyn]] Syrthiodd Gwydre yng Nghwm Cerwyn yn helfa’r Twrch Trwyth.[[cite:am3b-cul-gwydre]] Yn Ergyng y gorwedd Amr, wrth ffynnon Llygad Amr, mewn bedd na cheir byth yr un hyd ddwywaith.[[cite:am3b-hb-amr]]",
        "Cofir Duran mewn un englyn y mae Llawysgrif Mostyn 131 yn ei roi i Arthur ei hun: ‘Sanddef, gyr y frân oddi ar wyneb Duran; yn gu ac yn annwyl y magodd ei fam ef.’[[cite:am3b-mj-duran]] Daw pob mab atom o fath gwahanol o destun, cerdd, stori, rhestr o ryfeddodau, englyn. O’r achau y daw Cydfan, ac mae’r ach yn enwi ei fam.[[cite:am3b-wcd-iaen,am3b-wcd-arthur]]",
        "-> person-llacheu.html | Llacheu fab Arthur, y galerir amdano yn Llyfr Du Caerfyrddin",
        "-> person-gwydre.html | Gwydre fab Arthur, a syrthiodd yng Nghwm Cerwyn",
        "-> person-amr.html | Amr fab Arthur, a gladdwyd yn Llygad Amr",
        "-> person-duran-ap-arthur.html | Duran fab Arthur, yn yr englyn a roddir i Arthur",
        "## Wrth Wysg yng Nghaerllion",
        "!! am3b-caerleon",
        "Mae’r straeon Cymraeg yn gosod prif lys Arthur yng Nghaerllion ar Wysg.[[cite:am3b-peredur]] Mae Llyfr Llandaf, a ysgrifennwyd yn Llandaf yn y ddeuddegfed ganrif, yn cofnodi terfynau tir y merthyron Iŵl ac Aaron yng Nghaerllion, ac mae’r terfynau’n rhedeg ar hyd ‘nant Merthyr, sef Amir’ a ‘nant Lechou’.[[cite:am3b-ll-julius]] Gwelodd A. W. Wade-Evans yn y rhain enwau dau o feibion Arthur, Amr a Llacheu, wedi’u cadw ar nentydd Gwent wrth ymyl llys Arthur.[[cite:am3b-wcd-amhar]]",
        "Mae’r un llyfr yn enwi mab i Athrwys mewn siarter: rhoddodd ‘Morgan fab Athrwys’ eglwys Ystrad Hafren i Sant Dyfrig a Sant Teilo, ac yn ddiweddarach adferodd y Brenin Ithael fab Morgan hi i eglwys Llandaf.[[cite:am3b-ll-morgan]] Daeth Morgan yn frenin Glywysing a Gwent. Mae Cydfan, fel Llacheu, Amr, Gwydre a Duran, yn un o’r meibion y mae’r llyfrau Cymraeg yn eu cofio wrth ei ochr.",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, mab Athrwys, brenin Glywysing a Gwent",
        "-> story-arthur-ii.html | Athrwys fab Meurig, Arthur, yn Llyfr Llandaf",
        "## Mab yn yr Achau",
        "Un llinell yw holl gofnod Cydfan, ond mae’n llinell mewn cwmni da. Saif yn yr Hanesyn Hen wrth ochr teuluoedd Cyndrwyn, Caw, Llywarch Hen ac Urien; mae’n enwi ei fam Eleirch, yr elyrch, a’i brodyr, a saif dau ohonynt yn llys Arthur yn Culhwch ac Olwen fel cenedl i Arthur.[[cite:am3b-wcd-iaen,am3b-wcd-hanesyn,am3b-cul-iaen]] Gosododd Peter Bartrum, golygydd yr hen achau Cymraeg, ef yn nhabl teulu Arthur yn un o bedwar mab Arthur.[[cite:am3b-wcd-arthur]] Yn yr un llinell honno mae gan fab Arthur fam wrth ei henw, taid, a theulu o ewythrod yn llys ei dad, ac felly mae Cydfan fab Arthur yn cadw ei le yng nghof y Cymry.",
    ],
)
