"""The fuller person page of Hywel ap Goronwy (died 1106), Welsh prince of the house of Buellt and lord of Ystrad Tywi,
Kidwelly and Gower (Ifan's own draft and specification, 21 December 2026). He has no Dictionary of Welsh Biography
article, so the page rests on the medieval chronicle and the academic studies that cover him. Same format as
src/person_long.py; his P(...) entry is in src/people2zk.py, his In Brief box in src/inbrief_hywg.py and his questions in
src/faq_hywg.py. Era "medieval" (the Age of Princes), like Owain ap Cadwgan and Morgan ab Owain.

Sources: J. E. Lloyd's History of Wales, vol. II (1911), p. 406 note 31 and pp. 407, 415–416, and Brut y Tywysogion in
Ab Ithel's edition (1860), through the chips already checked for the battle page (b3e- keys, src/battle_long_3min_e.py);
new keys hywg-*: Frank Olding in Brycheiniog 46 (2015), pp. 147–152 (read in full from the copy in the project folder);
David Stephenson in Brycheiniog 44 (2013), pp. 29–30 (read in full); Ben Guy, 'Rheinwg: The Lost Kingdom of South
Wales', Peritia, accepted manuscript pp. 12–14 (read in full); David Stephenson, Medieval Powys (2016), introduction (the
publisher's page); the National Library of Wales page on Peniarth MS 1. Stephenson's 2009 article in CMCS 57, Gruffydd's
edition (1994) and Nerys Ann Jones (1998) are named only as Olding and Guy report them, never as read here.
Kept apart: the later Hywel ap Goronwy of Gwynedd mourned by Bleddyn Fardd (src/welshtexts_v.py) is another man.
Left out: any birth year, mother, wife or burial place, and the name of the son in the chronicle (no source gives them).
"""
from refs import BRUT_Y_TYWYSOGYON
from refs2 import LLOYD
from person_long_common import src, fig, SA2, SA3, PD

CITES, LONG = {}, {}

_OLD_T = "Frank Olding, ‘“In Praise of Hywel ap Goronwy” – an inauguration poem for a king of Brycheiniog?’, Brycheiniog 46 (2015)"
_OLD_URL = ("https://static1.squarespace.com/static/649d4579168838251e67aa8c/t/64e47bd5fe58fc1058b0a4f3/1692695545787/"
            "Brycheiniog_2015.pdf#page=147")

CITES["hywg-olding"] = src(
    "Olding, Brycheiniog 46 (2015), pp. 147–149", "Olding, Brycheiniog 46 (2015), tt. 147–149", _OLD_T,
    "The Brecknock Society, 2015", "Cymdeithas Brycheiniog, 2015",
    "Hywel ap Goronwy was a prince of the ruling house of Buellt in the kingdom of Rhwng Gwy a Hafren; he attacked Pembroke "
    "and Dyfed in the Welsh revolt of 1096, was given Ystrad Tywi with Cydweli and Gower by Henry I in 1102, and in 1106 "
    "was betrayed by Gwgan ap Meurig, foster-father of one of his sons, and killed by the Norman garrison of Rhyd-y-gors "
    "near Carmarthen; the poem is kept in the Black Book of Carmarthen (c. 1250); Gruffydd dated it 1102–1105, Nerys Ann "
    "Jones to the years after 1096, and Olding, following Stephenson (CMCS 57, 2009), to 1101, the year of the death of "
    "Hywel’s father and the most probable occasion of his accession in Brycheiniog, which would make it possibly the "
    "earliest surviving court poem of the Gogynfeirdd; in 1096 Hywel’s cousins Gruffudd and Ifor ab Idnerth destroyed a "
    "Norman army sent from Glamorgan to raid Brycheiniog; the list of lands is more likely the people who came to a "
    "ceremony in which Hywel’s rule was proclaimed; the poet calls him by all four words for ‘king’ current about 1100, "
    "rhi, gwledig, brenin and teyrn, and names royal forefathers among the kings of Gwent and Glamorgan, perhaps through "
    "his mother; it is possible Henry I gave him Ystrad Tywi, Cydweli and Gower in 1102 in recompense for ceding "
    "Brycheiniog; the last king of Brycheiniog named before him is Tewdwr ab Elisedd at Athelstan’s court in 934. "
    "(Page 148 names his father once as ‘Hywel ap Cadwgan’, a slip for Goronwy ap Cadwgan, as the rest of the article and "
    "Lloyd show.)",
    "Tywysog o dŷ llywodraethol Buellt yn nheyrnas Rhwng Gwy a Hafren oedd Hywel ap Goronwy; ymosododd ar Benfro a Dyfed "
    "yng ngwrthryfel 1096, cafodd Ystrad Tywi gyda Chydweli a Gŵyr gan Harri I yn 1102, ac yn 1106 fe’i bradychwyd gan "
    "Wgan ap Meurig, tad maeth un o’i feibion, a’i ladd gan garsiwn Normanaidd Rhyd-y-gors ger Caerfyrddin; cedwir y gerdd "
    "yn Llyfr Du Caerfyrddin (tua 1250); dyddiodd Gruffydd hi i 1102–1105, Nerys Ann Jones i’r blynyddoedd wedi 1096, ac "
    "Olding, gan ddilyn Stephenson (CMCS 57, 2009), i 1101, blwyddyn marw tad Hywel a’r achlysur mwyaf tebygol iddo ddod i "
    "rym ym Mrycheiniog, a fyddai’n ei gwneud o bosibl y gerdd lys hynaf sydd wedi goroesi gan y Gogynfeirdd; yn 1096 "
    "dinistriodd cefndryd Hywel, Gruffudd ac Ifor ab Idnerth, lu Normanaidd a anfonwyd o Forgannwg i anrheithio "
    "Brycheiniog; mae’r rhestr o wledydd yn fwy tebygol o enwi’r bobl a ddaeth i seremoni lle cyhoeddwyd teyrnasiad Hywel; "
    "geilw’r bardd ef wrth bob un o’r pedwar gair am ‘frenin’ a oedd yn fyw tua 1100, rhi, gwledig, brenin a theyrn, ac "
    "enwa gyndeidiau brenhinol ymhlith brenhinoedd Gwent a Morgannwg, drwy ei fam efallai; mae’n bosibl i Harri I roi "
    "Ystrad Tywi, Cydweli a Gŵyr iddo yn 1102 yn dâl am ildio Brycheiniog; y brenin olaf o Frycheiniog a enwir cyn hynny "
    "yw Tewdwr ab Elisedd yn llys Athelstan yn 934.",
    url=_OLD_URL)
CITES["hywg-olding-poem"] = src(
    "Olding, Brycheiniog 46 (2015), pp. 149–152", "Olding, Brycheiniog 46 (2015), tt. 149–152", _OLD_T,
    "The Brecknock Society, 2015", "Cymdeithas Brycheiniog, 2015",
    "The poem in R. Geraint Gruffydd’s Welsh text (1994), in modern spelling, with Olding’s English translation and notes: "
    "line 7 ‘Tir Brycheinawg dy iawn priawd: pawb a’i gwelwy’ (the land of Brycheiniog is your true birthright, may all "
    "see it); lines 8–20 name lands from Ewias, Ergyng, Gwent and Glamorgan, Gower and Ystradwy round by Dyfed, "
    "Ceredigion, Meirionnydd, Llŷn, Aberffraw, Rhos, Tegeingl, Edeirnion, Iâl, Dyffryn Clwyd and Nant Conwy, Powys and "
    "Cyfeiliog, Dyffryn Hafren, Ceri and Dygen, to Elfael, Buellt and Maelienydd; line 23 calls him ‘gorwyr Edwin’, "
    "great-grandson of Edwin, and line 43 great-grandson of Meurig; line 44 ‘o hil Morgant’, of the lineage of Morgan; "
    "line 45 ‘O Forgannwg, o Rieinwg’; the poem ends with wishes for long life, wealth, fame and children (line 49). "
    "Notes name Gruffydd, ‘Awdl fawl ddienw i Hywel ap Goronwy’, in Gwaith Meilyr Brydydd a’i Ddisgynyddion (1994), "
    "pp. 3–21; Jones, Llên Cymru 21 (1998), pp. 1–7; Jarman, Llyfr Du Caerfyrddin (1982), pp. 50–51.",
    "Y gerdd yn nhestun Cymraeg R. Geraint Gruffydd (1994), mewn orgraff fodern, gyda chyfieithiad Saesneg a nodiadau "
    "Olding: llinell 7 ‘Tir Brycheinawg dy iawn priawd: pawb a’i gwelwy’; mae llinellau 8–20 yn enwi gwledydd o Euas, "
    "Erging, Gwent a Morgannwg, Gŵyr ac Ystradwy, drwy Ddyfed, Ceredigion, Meirionnydd, Llŷn, Aberffraw, Rhos, Tegeingl, "
    "Edeirnion, Iâl, Dyffryn Clwyd a Nant Conwy, Powys a Chyfeiliog, Dyffryn Hafren, Ceri a Dygen, hyd Elfael, Buellt a "
    "Maelienydd; geilw llinell 23 ef yn ‘gorwyr Edwin’, a llinell 43 yn orwyr Meurig; llinell 44 ‘o hil Morgant’; "
    "llinell 45 ‘O Forgannwg, o Rieinwg’; gorffen y gerdd â dymuniadau am hoedl hir, cyfoeth, clod a phlant (llinell 49). "
    "Enwa’r nodiadau Gruffydd, ‘Awdl fawl ddienw i Hywel ap Goronwy’, yn Gwaith Meilyr Brydydd a’i Ddisgynyddion (1994), "
    "tt. 3–21; Jones, Llên Cymru 21 (1998), tt. 1–7; Jarman, Llyfr Du Caerfyrddin (1982), tt. 50–51.",
    url=_OLD_URL.replace("#page=147", "#page=149"))
CITES["hywg-steph13"] = src(
    "Stephenson, Brycheiniog 44 (2013), pp. 29–30", "Stephenson, Brycheiniog 44 (2013), tt. 29–30",
    "David Stephenson, ‘Conquerors, Courtiers and Careerists: The Struggle for Supremacy in Brycheiniog, 1093–1282’, "
    "Brycheiniog 44 (2013), pp. 27–51",
    "The Brecknock Society, 2013", "Cymdeithas Brycheiniog, 2013",
    "The Welsh leaders who beat the Anglo-Norman force at Aber Llech in 1096 were of the dynasty of Elystan Glodrydd, "
    "reputed founder of the ruling house of Rhwng Gwy a Hafren (later Radnorshire and the land of Builth); under 1099 "
    "Llywelyn ap Cadwgan was slain by the men of Brycheiniog; in 1101 the chronicle records the death of his brother "
    "Goronwy ap Cadwgan; Stephenson reads this as the establishment of the dynasty in Brycheiniog after it was driven from "
    "much of the land between Wye and Severn by Hugh Mortimer and Philip de Braose, dates Mawl Hywel ap Goronwy to 1101 "
    "to mark Hywel’s accession to Brycheiniog in succession to his father, celebrated in the line ‘the land of Brycheiniog "
    "[is] your true right, may everyone see that’, and judges it likely that when Henry I gave Hywel Ystrad Tywi, Cydweli "
    "and Gower in 1102, after the rebellion of Robert of Bellême, Hywel renounced his interests in Brycheiniog.",
    "Roedd yr arweinwyr Cymreig a drechodd y llu Eingl-Normanaidd yn Aber Llech yn 1096 o linach Elystan Glodrydd, "
    "sylfaenydd tybiedig tŷ llywodraethol Rhwng Gwy a Hafren (sir Faesyfed a gwlad Buellt yn ddiweddarach); dan 1099 "
    "lladdwyd Llywelyn ap Cadwgan gan wŷr Brycheiniog; yn 1101 cofnoda’r cronicl farw ei frawd Goronwy ap Cadwgan; "
    "dehongla Stephenson hyn fel sefydlu’r llinach ym Mrycheiniog wedi ei gyrru o lawer o’r tir rhwng Gwy a Hafren gan Hugh "
    "Mortimer a Philip de Braose, dyddia Fawl Hywel ap Goronwy i 1101 i nodi esgyniad Hywel i Frycheiniog yn olynydd i’w "
    "dad, a ddethlir yn y llinell ‘Tir Brycheinawg dy iawn priawd’, a barna’n debygol i Hywel, pan gafodd Ystrad Tywi, "
    "Cydweli a Gŵyr gan Harri I yn 1102, wedi gwrthryfel Robert o Bellême, ildio ei fuddiannau ym Mrycheiniog.",
    url="https://static1.squarespace.com/static/649d4579168838251e67aa8c/t/64e47e1dec64064331d55653/1692696103000/Brycheiniog_2013.pdf#page=30")
CITES["hywg-guy"] = src(
    "Guy, ‘Rheinwg’, Peritia (accepted manuscript, pp. 12–14)", "Guy, ‘Rheinwg’, Peritia (llawysgrif dderbyniedig, tt. 12–14)",
    "Ben Guy, ‘Rheinwg: The Lost Kingdom of South Wales’, Peritia",
    "Peer-reviewed accepted manuscript, University of Cambridge repository (doi:10.17863/CAM.45002); published by Brepols "
    "(doi:10.1484/J.PERIT.5.120982)",
    "Llawysgrif dderbyniedig a adolygwyd gan gymheiriaid, ystorfa Prifysgol Caergrawnt (doi:10.17863/CAM.45002); "
    "cyhoeddwyd gan Brepols (doi:10.1484/J.PERIT.5.120982)",
    "The poem survives in the Black Book of Carmarthen, written in the middle of the thirteenth century, and has been "
    "dated variously between 1096 and 1105; in 1102 Hywel became one of the most powerful men in south Wales when Henry I "
    "granted him rule over Ystrad Tywi, Cydweli and Gŵyr; he held them three years before he was expelled in 1105 and "
    "killed through treachery in 1106 (Red Book Brut s.a. 1102, recte 1105–06); Gruffydd dated the poem 1102 × 1105, "
    "Nerys Ann Jones to c. 1096, Stephenson to 1101; Guy follows Gruffydd’s 1102 × 1105. Lines 44–45, ‘Terruin am tir, ri "
    "reith kywir, o hil Morgant / O Morccanhvc, o Rieinvc, radev rvytheint’, praise Hywel as ‘a king of righteous rule, "
    "from the lineage of Morgan, from Morgannwg, from Rhieinwg’; Guy takes Morgannwg and Rheinwg to allude to the lands "
    "Hywel ruled, Gŵyr and Cydweli lying in the old Rheinwg.",
    "Mae’r gerdd wedi goroesi yn Llyfr Du Caerfyrddin, a ysgrifennwyd yng nghanol y drydedd ganrif ar ddeg, ac fe’i "
    "dyddiwyd yn amrywiol rhwng 1096 a 1105; yn 1102 daeth Hywel yn un o wŷr grymusaf de Cymru pan roddodd Harri I iddo "
    "reolaeth ar Ystrad Tywi, Cydweli a Gŵyr; daliodd hwy dair blynedd cyn ei yrru allan yn 1105 a’i ladd drwy frad yn "
    "1106; dyddiodd Gruffydd y gerdd i 1102 × 1105, Nerys Ann Jones i tua 1096, Stephenson i 1101; dilyn Guy ddyddiad "
    "Gruffydd. Mae llinellau 44–45, ‘Terruin am tir, ri reith kywir, o hil Morgant / O Morccanhvc, o Rieinvc, radev "
    "rvytheint’, yn moli Hywel fel brenin cyfiawn ei reolaeth, o hil Morgan, o Forgannwg, o Rieinwg; cymer Guy fod "
    "Morgannwg a Rheinwg yn cyfeirio at y tiroedd a reolai Hywel, gyda Gŵyr a Chydweli yn yr hen Rieinwg.",
    url="https://www.repository.cam.ac.uk/handle/1810/297948")
CITES["hywg-powys"] = src(
    "Stephenson, Medieval Powys (2016), introduction", "Stephenson, Medieval Powys (2016), cyflwyniad",
    "David Stephenson, Medieval Powys: Kingdom, Principality and Lordships, 1132–1293, introduction: ‘The problem of "
    "medieval Powys: historiography and sources’, pp. 1–20",
    "Boydell & Brewer, 2016 (ISBN 9781783271405); Cambridge Core", "Boydell & Brewer, 2016 (ISBN 9781783271405); Cambridge Core",
    "Mawl Hywel ap Goronwy, probably composed in 1101, treats Powys as distinct from regions later counted among the "
    "Powysian lands: Iâl, Edeirnion, Cyfeiliog, the Severn valley (probably the greater Arwystli of the day) and Dygen, "
    "the Breiddin country east of Welshpool.",
    "Mae Mawl Hywel ap Goronwy, a ganwyd yn 1101 yn ôl pob tebyg, yn trin Powys ar wahân i ardaloedd a gyfrifwyd yn "
    "ddiweddarach ymhlith tiroedd Powys: Iâl, Edeirnion, Cyfeiliog, Dyffryn Hafren (Arwystli fwyaf y dydd, yn ôl pob "
    "tebyg) a Dygen, gwlad y Breiddin i’r dwyrain o’r Trallwng.",
    url="https://www.cambridge.org/core/books/abs/medieval-powys/introduction-the-problem-of-medieval-powys-historiography-and-sources/54ACAD23FCABA19BF4EA77DF2355D5F1")
CITES["hywg-nlw"] = src(
    "National Library of Wales, Peniarth MS 1", "Llyfrgell Genedlaethol Cymru, Llawysgrif Peniarth 1",
    "The Black Book of Carmarthen (Peniarth MS 1)", "National Library of Wales, digital exhibitions",
    "Llyfrgell Genedlaethol Cymru, arddangosfeydd digidol",
    "Reference Peniarth MS 1; ‘believed to be the earliest surviving complete manuscript written in the Welsh "
    "language’; now thought to be the work of a single scribe writing at different periods of his life before and about "
    "1250; named for the colour of its binding and its link with the Priory of St John the Evangelist and Teulyddog, "
    "Carmarthen; Sir John Price of Brecon found it with the treasurer of St Davids; later at Hengwrt and Peniarth.",
    "Cyfeirnod Peniarth 1; credir mai hi yw’r llawysgrif gyflawn gynharaf sydd wedi goroesi yn yr iaith Gymraeg; credir "
    "bellach mai gwaith un copïydd ydyw, yn ysgrifennu ar wahanol adegau yn ei fywyd cyn tua 1250 ac oddeutu hynny; "
    "enwyd am liw ei rhwymiad a’i chysylltiad â Phriordy Sant Ioan Efengylydd a Theulyddog, Caerfyrddin; cafodd Syr John "
    "Prys o Aberhonddu hi gan drysorydd Tyddewi; yn ddiweddarach yn Hengwrt a Pheniarth.",
    url="https://www.library.wales/discover-learn/digital-exhibitions/manuscripts/the-middle-ages/the-black-book-of-carmarthen")
CITES["hywg-lloyd-dates"] = dict(
    short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapter XII § 2, p. 415, note on the dating of 1102–1114",
    by=("John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive", "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive"),
    note=("Between 1102 and 1114 the copies of the Annales Cambriae disagree; Lloyd follows MS C, which keeps the order "
          "of the first compiler; Brenhinedd y Saeson leaves out the blank year 1104, so that its dates from 1102 (= 1105) "
          "are three years behind until 1118 (= 1121), ‘and these, it is to be remembered, are the dates printed by Ab "
          "Ithel in his edition’ of the Brut.",
          "Rhwng 1102 a 1114 mae copïau’r Annales Cambriae yn anghytuno; dilyn Lloyd Lawysgrif C, sy’n cadw trefn y "
          "casglwr cyntaf; mae Brenhinedd y Saeson yn hepgor y flwyddyn wag 1104, fel bod ei dyddiadau o 1102 (= 1105) "
          "dair blynedd ar ei hôl hi hyd 1118 (= 1121), a’r rhain yw’r dyddiadau a argraffodd Ab Ithel yn ei argraffiad "
          "o’r Brut."),
    url="https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt", lang="en")

_REFS = [BRUT_Y_TYWYSOGYON, LLOYD,
         ("b", "Frank Olding", "‘“In Praise of Hywel ap Goronwy” – an inauguration poem for a king of Brycheiniog?’",
          "Brycheiniog 46 (2015), pp. 147–152",
          "Hywel, his poem and its date, with R. Geraint Gruffydd’s Welsh text and an English translation.",
          "Hywel, ei gerdd a’i dyddiad, gyda thestun Cymraeg R. Geraint Gruffydd a chyfieithiad Saesneg.", _OLD_URL),
         ("b", "David Stephenson", "‘Conquerors, Courtiers and Careerists: The Struggle for Supremacy in Brycheiniog, 1093–1282’",
          "Brycheiniog 44 (2013), pp. 27–51",
          "The house of Elystan Glodrydd in Brycheiniog, 1096–1102, and Hywel’s accession.",
          "Tŷ Elystan Glodrydd ym Mrycheiniog, 1096–1102, ac esgyniad Hywel.", ""),
         ("b", "Ben Guy", "‘Rheinwg: The Lost Kingdom of South Wales’", "Peritia (Brepols); accepted manuscript in the University of Cambridge repository",
          "The old name Rheinwg, and Hywel’s poem as praise of the lord of Gower and Kidwelly.",
          "Yr hen enw Rheinwg, a cherdd Hywel fel moliant i arglwydd Gŵyr a Chydweli.", "https://doi.org/10.17863/CAM.45002"),
         ("b", "David Stephenson", "Medieval Powys: Kingdom, Principality and Lordships, 1132–1293", "Boydell & Brewer, 2016",
          "The lands of Powys, with the evidence of Hywel’s poem for the map of Wales about 1100.",
          "Tiroedd Powys, gyda thystiolaeth cerdd Hywel am fap Cymru tua 1100.", ""),
         ("b", "R. Geraint Gruffydd", "‘Awdl fawl ddienw i Hywel ap Goronwy’",
          "in Gwaith Meilyr Brydydd a’i Ddisgynyddion, Cyfres Beirdd y Tywysogion 1, University of Wales Press, 1994, pp. 3–21",
          "The standard edition of the poem, with a modern Welsh version.", "Golygiad safonol y gerdd, gyda diweddariad.", ""),
         ("b", "Nerys Ann Jones", "‘Golwg arall ar “Fawl Hywel ap Goronwy”’", "Llên Cymru 21 (1998), pp. 1–7",
          "Another reading of the poem and its date.", "Darlleniad arall o’r gerdd a’i dyddiad.", ""),
         ("b", "A. O. H. Jarman (ed.)", "Llyfr Du Caerfyrddin", "University of Wales Press, 1982",
          "The Welsh text of the Black Book of Carmarthen; the poem to Hywel is on pp. 50–51.",
          "Testun Llyfr Du Caerfyrddin; mae’r gerdd i Hywel ar dt. 50–51.", "")]

LONG["hywel-ap-goronwy"] = dict(
    refs=_REFS,
    figs={
        "hywg-cwmhir": fig("Abbey Cwmhir - geograph.org.uk - 8408199.jpg", "John H Darch", SA2,
                           "The walls of Cwmhir Abbey in Maelienydd, the land of Hywel’s kin between Wye and Severn; the abbey itself was founded after his day",
                           "Muriau Abaty Cwm-hir ym Maelienydd, gwlad tylwyth Hywel rhwng Gwy a Hafren; sefydlwyd yr abaty ei hun wedi ei oes ef", 1280, 960),
        "hywg-pembroke": fig("Pembroke Castle - June 2011.jpg", "JKMMX", SA3,
                             "Pembroke Castle on its rock above the river; the great stone castle is later, but on this site stood the castle Hywel and Uchtryd besieged in 1096",
                             "Castell Penfro ar ei graig uwchben yr afon; mae’r castell carreg mawr yn ddiweddarach, ond ar y safle hwn safai’r castell y gwarchaeodd Hywel ac Uchdryd arno yn 1096", 1280, 798),
        "hywg-tywi": fig("Grazing in the Tywi valley (geograph 7153906).jpg", "Alan Hughes", SA2,
                         "The Tywi valley, the heart of Ystrad Tywi, the lordship Henry I gave Hywel in 1102",
                         "Dyffryn Tywi, calon Ystrad Tywi, yr arglwyddiaeth a roddodd Harri I i Hywel yn 1102", 1280, 854),
        "hywg-kidwelly": fig("Kidwelly_castle_whole.JPG", "Iphrit", SA3,
                             "Kidwelly above the Gwendraeth Fach, in Hywel’s lordship: Bishop Roger of Salisbury raised the first castle here about 1106, the year of Hywel’s death, and the stone castle came later",
                             "Cydweli uwchben y Gwendraeth Fach, yn arglwyddiaeth Hywel: cododd yr Esgob Roger o Salisbury y castell cyntaf yma tua 1106, blwyddyn marw Hywel, a daeth y castell carreg yn ddiweddarach", 1280, 960),
        "hywg-carmarthen": fig("Carmarthen castle and town engraving.jpg", "Thomas Pennant", PD,
                               "Carmarthen and the Tywi in an old engraving; Rhyd-y-gors stood on the river about a mile below the town",
                               "Caerfyrddin a Thywi mewn hen engrafiad; safai Rhyd-y-gors ar yr afon tua milltir islaw’r dref", 1280, 647),
    },
    en=[
        "Hywel ap Goronwy was a Welsh prince of the ruling house of Buellt, in the old kingdom of Rhwng Gwy a Hafren, the land between the Wye and the Severn. He fought in the great Welsh rising of 1096, and in 1102 he became lord of Ystrad Tywi, Kidwelly and Gower, one of the most powerful men in south Wales. When the Normans drove him from his lands in 1105, he raised the whole country and won it back. He was betrayed the next year and killed by the Norman garrison of Rhyd-y-gors. His name lives on in Mawl Hywel ap Goronwy, the Praise of Hywel ap Goronwy, an early court poem kept in the Black Book of Carmarthen, which hails Brycheiniog as his by right.[[cite:b3e-lloyd-406n,b3e-lloyd-415,b3e-brut-1102,hywg-olding,hywg-guy]]",
        "|| Name | Hywel ap Goronwy; Hywel ap Gronw; in older English books, Howel son of Goronwy[[cite:b3e-lloyd-415,b3e-brut-1102]]",
        "|| Father | Goronwy ap Cadwgan, who died in 1101[[cite:b3e-lloyd-406n]]",
        "|| Grandfather | Cadwgan, son of Elystan Glodrydd[[cite:b3e-lloyd-406n]]",
        "|| House | The ruling house of Buellt and Rhwng Gwy a Hafren, from which the later princes of Maelienydd and Elfael sprang[[cite:b3e-lloyd-406n,hywg-olding]]",
        "|| Lands | Ystrad Tywi, Kidwelly and Gower, from 1102[[cite:b3e-lloyd-415]]",
        "|| Children | At least one son, fostered by Gwgawn ap Meurig[[cite:b3e-brut-1102]]",
        "|| Died | 1106, killed by the garrison of Rhyd-y-gors near Carmarthen[[cite:b3e-brut-1102,b3e-lloyd-415]]",
        "|| His poem | Mawl Hywel ap Goronwy, in the Black Book of Carmarthen[[cite:hywg-olding,hywg-nlw]]",
        "## A Prince of the Land Between Wye and Severn",
        "Hywel came of one of the great royal families of middle Wales. His father was Goronwy ap Cadwgan, who died in 1101, and his grandfather was Cadwgan, son of Elystan Glodrydd, whom Welsh tradition remembers as the founder of the fifth of the Royal Tribes of Wales. The family’s country was Buellt and Rhwng Gwy a Hafren, the upland realm between the two great rivers, which later became the land of Builth and the county of Radnorshire.[[cite:b3e-lloyd-406n,hywg-steph13]]",
        "Cadwgan had three sons: Goronwy, Hywel’s father; Llywelyn; and Idnerth. Through Idnerth’s son Madog ab Idnerth, who died in 1140, came the later princes of Maelienydd and Elfael, who kept their hills for the Cymry (the Welsh) for generations to come.[[cite:b3e-lloyd-406n]] So Hywel was born into a house that would hold its ground in middle Wales long after his own day.",
        "!! hywg-cwmhir",
        "His father and his uncle Llywelyn were fighting men. In 1075 they rode with Caradog ap Gruffudd against Rhys ab Owain and Rhydderch ap Caradog, who held Deheubarth, in a battle at Camddwr, and in 1077 the sons of Cadwgan met Rhys and Rhydderch again in the battle of Gwennottyll.[[cite:b3e-brut-1073,b3e-brut-1074,b3e-lloyd-406n]] The chronicle does not record the year or the place of Hywel’s birth.",
        "-> battle-camddwr.html | Camddwr, 1075: his father’s battle",
        "-> kings-gwy-a-hafren.html | The kingdom between Wye and Severn",
        "## The Fall of Deheubarth, 1093",
        "In 1093 Rhys ap Tewdwr, king of Deheubarth, was killed by the French who had settled in Brycheiniog, and the Brut wrote that ‘then fell the kingdom of the Britons’. Within two months the Normans had come into Dyfed and Ceredigion, built castles and seized the land.[[cite:b3e-brut-1091]] Among those castles was Rhyd-y-gors, which William fitz Baldwin, sheriff of Devon, planted on the Tywi a mile south of Carmarthen ‘by the command of the king of England’.[[cite:g11-lloyd-struggle,b3e-brut-1094]]",
        "The Cymry did not bear it for long. In 1094 the Britons threw off the rule of the French. They broke the castles of Gwynedd and then every castle in Ceredigion and Dyfed except two, Pembroke and Rhyd-y-gors, and carried off the people and the cattle of Dyfed.[[cite:b3e-brut-1092]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, the last king of Deheubarth before the Normans",
        "## The Welsh Rising of 1096",
        "In 1096 the rising spread to the south-east. William fitz Baldwin died, and the keepers of Rhyd-y-gors left the castle empty. The Britons of Brycheiniog, Gwent and Gwynllŵg rose against the French. A Norman army that marched into Gwent was cut down at Celli Carnant, and another, meaning to lay waste the whole country, was met on its way home by Hywel’s cousins Gruffudd and Ifor, the sons of Idnerth ap Cadwgan, at a place called Aber Llech, and totally routed.[[cite:b3e-brut-1094,b3e-lloyd-406n]] Aber Llech lies about three miles north-east of Ystradgynlais.[[cite:b3e-lloyd-406n]]",
        "That same year Hywel led his own war in the west. With Uchtryd ab Edwin, many other leaders and the war band of Cadwgan ap Bleddyn, he invaded the peninsula of Pembroke and laid siege to the castle. The Welsh took all its cattle, ravaged the country around it and came home with immense booty.[[cite:b3e-brut-1094,b3e-lloyd-407]] J. E. Lloyd called it a notable siege, and in those months it seemed that even Pembroke might fall.[[cite:b3e-lloyd-407]]",
        "!! hywg-pembroke",
        "These victories show the strength of the Cymry only three years after the death of Rhys ap Tewdwr. The house of Elystan Glodrydd stood at the front of the fight, and the leaders who won at Aber Llech were Hywel’s own kin.[[cite:hywg-steph13]]",
        "-> battle-aberllech.html | Aber Llech, 1096: his cousins’ victory",
        "-> person-cadwgan-ap-bleddyn.html | Cadwgan ap Bleddyn, whose war band rode with Hywel",
        "## The Claim to Brycheiniog",
        "In 1099 Hywel’s uncle Llywelyn ap Cadwgan was killed by the men of Brycheiniog, and in 1101 his father Goronwy died.[[cite:b3e-lloyd-406n,hywg-steph13]] At about this time a poet sang for Hywel the poem that has made his name live in the history of Brycheiniog.",
        "The poet sets Brycheiniog before all: ‘Tir Brycheinawg dy iawn priawd: pawb a’i gwelwy’, ‘the land of Brycheiniog is your true birthright, may all see it’. The words priod and priodawr, used in this line and again near the end, are the words for a man who has rightfully succeeded to a kingdom on the death of his father.[[cite:hywg-olding-poem,hywg-olding]]",
        "The historian David Stephenson has dated the poem to 1101 and read it as the song of Hywel’s accession to Brycheiniog in succession to his father. Frank Olding, writing in the Brecknock Society’s journal Brycheiniog in 2015, took this further: he saw it as an inauguration ode, and the long list of lands in it as the people who came from all over Wales to the ceremony at which Hywel was proclaimed king.[[cite:hywg-steph13,hywg-olding]]",
        "Olding drew a striking conclusion. The last king of Brycheiniog named in a charter is Tewdwr ab Elisedd, who sat at King Athelstan’s court in 934. If a poet could hail a king of Brycheiniog in 1101, then the idea of a native kingship of Brycheiniog lived on for well over a century and a half after Tewdwr, down to the coming of the Normans.[[cite:hywg-olding]]",
        "-> kings-brycheiniog.html | The kings of Brycheiniog",
        "## Lord of Ystrad Tywi, Kidwelly and Gower",
        "In 1102 Henry I brought down the greatest Norman lord on the March, Robert of Bellême, and shared out his lands in Wales. Pembroke went to a knight called Saer, ‘while Hywel ap Gronw was to be lord of Ystrad Tywi, Gower and Kidwelly’.[[cite:b3e-lloyd-415]] The Brut calls him the man to whom King Henry had given the keeping of Ystrad Tywi and Rhyd-y-gors.[[cite:b3e-brut-1102]]",
        "It was a great lordship: the rich valley of the Tywi, the coast of Kidwelly and the peninsula of Gower, reaching from the hills down to the sea. Ben Guy, in his study of the lost kingdom of Rheinwg, counts Hywel from that year among the most powerful men in south Wales.[[cite:hywg-guy]]",
        "!! hywg-tywi",
        "Stephenson and Olding see the grant as part of a settlement, in which Hywel gave up his interests in Brycheiniog in return for the lands in the west.[[cite:hywg-steph13,hywg-olding]] Whatever its terms, it placed a Welsh prince in charge of the country around Carmarthen, at the very point where the native lordship of the Cymry and the growing power of the Normans met.",
        "!! hywg-kidwelly",
        "-> place-kidwelly.html | Kidwelly",
        "## The War of 1105",
        "In 1105 Richard fitz Baldwin, William’s brother, came to claim his rights in eastern Dyfed. He rebuilt Rhyd-y-gors, which had stood ruined since 1096, and stored it with men and supplies. Only the river Tywi parted the castle from Hywel’s lands in Kidwelly, and, as Lloyd wrote, war was inevitable.[[cite:b3e-lloyd-415]]",
        "Hywel was driven from his lordship. He answered at once. He gathered spoils, burning houses and laying waste nearly all the districts around, and killed many of the French as they were going home.[[cite:b3e-brut-1102]] Then, as the chronicler tells it, he took back his country:",
        "> He also raised the country on every side, and repossessed it, and the castle remained undisturbed, and its garrison within it. | Brut y Tywysogion, the year 1102, translated by John Williams ab Ithel",
        "The castle held out, but the land around it was Hywel’s again. The Brut, written by Welsh monks, still recorded a Welsh lord of Ystrad Tywi raising the whole country and taking it back from the French.[[cite:b3e-brut-1102]]",
        "!! hywg-carmarthen",
        "-> battle-hywel-ap-goronwys-war.html | Hywel ap Goronwy’s War, 1105",
        "## Betrayal and Death in 1106",
        "Hywel’s enemies turned to treachery. Gwgawn ap Meurig was fostering one of Hywel’s sons, and Hywel trusted him above all men. In 1106 Gwgawn called Hywel to his house, and while he slept there in all confidence, Gwgawn brought the French of Rhyd-y-gors by night.[[cite:b3e-brut-1102,b3e-lloyd-415]]",
        "Hywel woke at their shout. He reached for his sword and his spear and found them gone, and his companions fled. He was taken, and the French cut off his head and carried it to the castle.[[cite:b3e-brut-1102]] Lloyd called it ‘foul treachery’, and judged its meaning plainly: ‘thus one possible rival to Cadwgan was removed by Norman violence’.[[cite:b3e-lloyd-415]]",
        "The chronicle does not name the son whom Gwgawn fostered, and no source records where Hywel was buried.",
        "## The Dates in the Old Chronicle",
        "The printed edition of Brut y Tywysogion by John Williams ab Ithel (1860) places Hywel’s war under the year 1102 and his death under 1103. J. E. Lloyd showed that from 1102 those printed dates run three years behind the true ones, so the war belongs to 1105 and his death to 1106.[[cite:hywg-lloyd-dates,b3e-brut-1102]] This page gives the true years throughout, and the chips beside each fact name the year as Ab Ithel printed it.",
        "## Mawl Hywel ap Goronwy",
        "Hywel’s lasting monument is his poem. Mawl Hywel ap Goronwy is the work of a poet whose name has not come down to us, and it is kept in Llyfr Du Caerfyrddin, the Black Book of Carmarthen.[[cite:hywg-olding,hywg-nlw]]",
        "The Black Book is Peniarth MS 1 in the National Library of Wales. It is thought to be the work of a single scribe, writing at different times of his life before and about 1250, and it is believed to be the earliest surviving complete manuscript written in Cymraeg.[[cite:hywg-nlw]] The poem to Hywel is older than the book that keeps it by about a century and a half.[[cite:hywg-olding]]",
        "Scholars have dated it between 1096 and 1105. R. Geraint Gruffydd, who edited it in 1994, placed it in Hywel’s years as lord of Ystrad Tywi, between 1102 and 1105. Nerys Ann Jones proposed the years after 1096, and David Stephenson and Frank Olding 1101.[[cite:hywg-olding,hywg-guy]] If Stephenson and Olding are right, it may be the earliest surviving court poem of the Gogynfeirdd, Beirdd y Tywysogion, the Poets of the Princes.[[cite:hywg-olding]]",
        "The poem opens with a prayer, asking God to be help and strength to a proud king, ‘Hywel like the sea, the defence of the Welsh’. The poet calls him by all four of the words for a king in use about 1100, rhi, gwledig, brenin and teyrn. He names his forefathers: Hywel is the great-grandson of Edwin, of the royal line of Gwent, and the great-grandson of Meurig, of the line of Glamorgan, perhaps through his mother.[[cite:hywg-olding,hywg-olding-poem]]",
        "Near the end the poet praises him as ‘a king of righteous rule, from the lineage of Morgan, from Morgannwg, from Rhieinwg’. Ben Guy takes Morgannwg and Rheinwg here to point to the lands that Hywel ruled, for Gower and Kidwelly lay in the old Rheinwg. The poem closes with wishes for a long life, for wealth and fame, and for children.[[cite:hywg-guy,hywg-olding-poem]]",
        "-> story-poets-of-brycheiniog.html | The Poets of Brycheiniog",
        "-> book-black.html | The Black Book of Carmarthen",
        "## A Poem That Keeps the Map of Wales",
        "The poem is also a map of Wales about 1100. After Brycheiniog the poet makes a great round of the country: Ewias and Ergyng, Gwent and Glamorgan, Gower and Ystradwy, Dyfed and Ceredigion, Meirionnydd, Llŷn and Aberffraw, Rhos and Tegeingl, Edeirnion and Iâl, Dyffryn Clwyd and Nant Conwy, Powys and Cyfeiliog, the Severn valley, Ceri and Dygen, and home again to Elfael, Builth and Maelienydd.[[cite:hywg-olding-poem]]",
        "Olding takes Ystradwy to be Ystrad Yw, the commote of Crickhowell and the Grwyne valley. He also points out that so wide a list cannot mean that Hywel ruled every land in it.[[cite:hywg-olding]] Its worth is the picture it gives of Wales in Hywel’s day. David Stephenson, in Medieval Powys (2016), notes that the poem sets Powys apart from Iâl, Edeirnion, Cyfeiliog, the Severn valley and Dygen, lands that were later counted as parts of Powys. The poem keeps the shape of an older Wales.[[cite:hywg-powys]]",
        "## Hywel’s Family",
        "From J. E. Lloyd’s note on the house of Elystan Glodrydd, Hywel’s family on his father’s side runs like this:[[cite:b3e-lloyd-406n]]",
        "|| Elystan Glodrydd | Founder of the house[[cite:b3e-lloyd-406n]]",
        "|| Cadwgan ab Elystan | His son[[cite:b3e-lloyd-406n]]",
        "|| Goronwy ap Cadwgan (died 1101) | Hywel’s father[[cite:b3e-lloyd-406n]]",
        "|| Llywelyn ap Cadwgan (died 1099) | Hywel’s uncle[[cite:b3e-lloyd-406n]]",
        "|| Idnerth ap Cadwgan | Hywel’s uncle, father of Gruffudd, Ifor and Madog ab Idnerth (died 1140)[[cite:b3e-lloyd-406n,b3e-brut-1094]]",
        "|| Hywel ap Goronwy (died 1106) | Father of at least one son, named in the Brut only as his son[[cite:b3e-brut-1102]]",
        "The poet adds another line of descent, from Edwin of Gwent and Meurig of Glamorgan, which Olding thinks came to Hywel through his mother. It is a line the poem gives, kept apart here from the father’s line that Lloyd sets out.[[cite:hywg-olding,hywg-olding-poem]]",
        "Another Hywel ap Goronwy, of Gwynedd in the thirteenth century, was mourned by the poet Bleddyn Fardd. He was a different man, and that elegy is not for the Hywel of this page.",
        "## Hywel’s Place in Welsh History",
        "Hywel’s life brings together three great strands of the history of Wales: the fight against the Norman advance, the survival of Welsh lordship over Welsh land, and the rise of the court poetry of the princes.",
        "He was one of the leaders of the rising of 1096. He ruled a great lordship in the south from 1102. When the Normans drove him out in 1105, he raised the country and won it back, and the Normans removed him in the end only by betrayal. His poem keeps the words with which the Cymry hailed their rulers, their right, their forefathers and their land.",
        "More than nine hundred years after his death, the chronicle of the princes and the poem in the Black Book of Carmarthen together keep the memory of Hywel ap Goronwy, prince of the house of Buellt and lord of Ystrad Tywi, and his place in the history of the Cymry.",
    ],
    cy=[
        "Tywysog Cymreig o dŷ llywodraethol Buellt oedd Hywel ap Goronwy, yn hen deyrnas Rhwng Gwy a Hafren. Ymladdodd yng ngwrthryfel mawr y Cymry yn 1096, ac yn 1102 daeth yn arglwydd Ystrad Tywi, Cydweli a Gŵyr, yn un o wŷr grymusaf de Cymru. Pan yrrodd y Normaniaid ef o’i diroedd yn 1105, cododd yr holl wlad a’i hennill yn ôl. Fe’i bradychwyd y flwyddyn ganlynol a’i ladd gan garsiwn Normanaidd Rhyd-y-gors. Mae ei enw’n fyw ym Mawl Hywel ap Goronwy, cerdd lys gynnar a gedwir yn Llyfr Du Caerfyrddin, sy’n cyfarch Brycheiniog fel ei eiddo drwy hawl.[[cite:b3e-lloyd-406n,b3e-lloyd-415,b3e-brut-1102,hywg-olding,hywg-guy]]",
        "|| Enw | Hywel ap Goronwy; Hywel ap Gronw; mewn hen lyfrau Saesneg, Howel son of Goronwy[[cite:b3e-lloyd-415,b3e-brut-1102]]",
        "|| Tad | Goronwy ap Cadwgan, a fu farw yn 1101[[cite:b3e-lloyd-406n]]",
        "|| Taid | Cadwgan fab Elystan Glodrydd[[cite:b3e-lloyd-406n]]",
        "|| Tŷ | Tŷ llywodraethol Buellt a Rhwng Gwy a Hafren, y tarddodd tywysogion diweddarach Maelienydd ac Elfael ohono[[cite:b3e-lloyd-406n,hywg-olding]]",
        "|| Tiroedd | Ystrad Tywi, Cydweli a Gŵyr, o 1102[[cite:b3e-lloyd-415]]",
        "|| Plant | O leiaf un mab, a fagwyd gan Wgawn ap Meurig[[cite:b3e-brut-1102]]",
        "|| Bu farw | 1106, wedi ei ladd gan garsiwn Rhyd-y-gors ger Caerfyrddin[[cite:b3e-brut-1102,b3e-lloyd-415]]",
        "|| Ei gerdd | Mawl Hywel ap Goronwy, yn Llyfr Du Caerfyrddin[[cite:hywg-olding,hywg-nlw]]",
        "## Tywysog y Tir Rhwng Gwy a Hafren",
        "Deuai Hywel o un o deuluoedd brenhinol mawr canolbarth Cymru. Ei dad oedd Goronwy ap Cadwgan, a fu farw yn 1101, a’i daid oedd Cadwgan fab Elystan Glodrydd, a gofir gan draddodiad Cymru fel sylfaenydd y pumed o Lwythau Brenhinol Cymru. Gwlad y teulu oedd Buellt a Rhwng Gwy a Hafren, y deyrnas fynyddig rhwng y ddwy afon fawr, a ddaeth yn ddiweddarach yn wlad Buellt ac yn sir Faesyfed.[[cite:b3e-lloyd-406n,hywg-steph13]]",
        "Roedd gan Gadwgan dri mab: Goronwy, tad Hywel; Llywelyn; ac Idnerth. Drwy fab Idnerth, Madog ab Idnerth, a fu farw yn 1140, y daeth tywysogion diweddarach Maelienydd ac Elfael, a gadwodd eu bryniau i’r Cymry am genedlaethau.[[cite:b3e-lloyd-406n]] Felly ganed Hywel i dŷ a fyddai’n dal ei dir yng nghanolbarth Cymru ymhell wedi ei oes ei hun.",
        "!! hywg-cwmhir",
        "Roedd ei dad a’i ewythr Llywelyn yn rhyfelwyr. Yn 1075 aethant gyda Charadog ap Gruffudd yn erbyn Rhys ab Owain a Rhydderch ap Caradog, a ddaliai Ddeheubarth, mewn brwydr yng Nghamddwr, ac yn 1077 cyfarfu meibion Cadwgan â Rhys a Rhydderch eto ym mrwydr Gwennottyll.[[cite:b3e-brut-1073,b3e-brut-1074,b3e-lloyd-406n]] Nid yw’r cronicl yn cofnodi blwyddyn na man geni Hywel.",
        "-> battle-camddwr.html | Camddwr, 1075: brwydr ei dad",
        "-> kings-gwy-a-hafren.html | Y deyrnas rhwng Gwy a Hafren",
        "## Cwymp Deheubarth, 1093",
        "Yn 1093 lladdwyd Rhys ap Tewdwr, brenin Deheubarth, gan y Ffrancod a oedd wedi ymsefydlu ym Mrycheiniog, ac ysgrifennodd y Brut: ‘Ac yna y dygwydawd teyrnas y Brytanyeit.’ O fewn deufis roedd y Normaniaid wedi dod i Ddyfed a Cheredigion, codi cestyll a meddiannu’r tir.[[cite:b3e-brut-1091]] Ymhlith y cestyll hynny roedd Rhyd-y-gors, a blannodd William fitz Baldwin, siryf Dyfnaint, ar Dywi filltir i’r de o Gaerfyrddin trwy orchymyn brenin Lloegr.[[cite:g11-lloyd-struggle,b3e-brut-1094]]",
        "Ni fu’r Cymry’n hir yn ei oddef. Yn 1094 gwrthododd y Brytaniaid lywodraeth y Ffrancod. Torasant gestyll Gwynedd ac yna bob castell yng Ngheredigion a Dyfed ond dau, Penfro a Rhyd-y-gors, a dwyn pobl ac anifeiliaid Dyfed gyda hwy.[[cite:b3e-brut-1092]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin olaf Deheubarth cyn y Normaniaid",
        "## Gwrthryfel y Cymry yn 1096",
        "Yn 1096 lledodd y gwrthryfel i’r de-ddwyrain. Bu farw William fitz Baldwin, a gadawodd ceidwaid Rhyd-y-gors y castell yn wag. Cododd Brytaniaid Brycheiniog, Gwent a Gwynllŵg yn erbyn y Ffrancod. Lladdwyd byddin Normanaidd a aeth i Went yng Nghelli Carnant, a chyfarfu cefndryd Hywel, Gruffudd ac Ifor, meibion Idnerth ap Cadwgan, â llu arall, a fwriadai ddiffeithio’r holl wlad, ar ei ffordd adref mewn lle a elwir Aber Llech, a’i chwalu’n llwyr.[[cite:b3e-brut-1094,b3e-lloyd-406n]] Saif Aber Llech tua thair milltir i’r gogledd-ddwyrain o Ystradgynlais.[[cite:b3e-lloyd-406n]]",
        "Yr un flwyddyn arweiniodd Hywel ei ryfel ei hun yn y gorllewin. Gydag Uchdryd ab Edwin, llawer o arglwyddi eraill a theulu Cadwgan ap Bleddyn, goresgynnodd benrhyn Penfro a gwarchae ar y castell. Cipiodd y Cymry ei holl anifeiliaid, diffeithio’r wlad o’i gwmpas a dod adref â dirfawr anrhaith.[[cite:b3e-brut-1094,b3e-lloyd-407]] Galwodd J. E. Lloyd ef yn warchae nodedig, ac yn y misoedd hynny ymddangosai y gallai hyd yn oed Penfro syrthio.[[cite:b3e-lloyd-407]]",
        "!! hywg-pembroke",
        "Dengys y buddugoliaethau hyn gryfder y Cymry dair blynedd yn unig wedi marw Rhys ap Tewdwr. Safai tŷ Elystan Glodrydd ar flaen y frwydr, a cheraint Hywel ei hun oedd yr arweinwyr a enillodd yn Aber Llech.[[cite:hywg-steph13]]",
        "-> battle-aberllech.html | Aber Llech, 1096: buddugoliaeth ei gefndryd",
        "-> person-cadwgan-ap-bleddyn.html | Cadwgan ap Bleddyn, y marchogodd ei deulu gyda Hywel",
        "## Yr Hawl i Frycheiniog",
        "Yn 1099 lladdwyd ewythr Hywel, Llywelyn ap Cadwgan, gan wŷr Brycheiniog, ac yn 1101 bu farw ei dad Goronwy.[[cite:b3e-lloyd-406n,hywg-steph13]] Tua’r adeg hon canodd bardd i Hywel y gerdd a gadwodd ei enw’n fyw yn hanes Brycheiniog.",
        "Gesyd y bardd Frycheiniog o flaen pawb: ‘Tir Brycheinawg dy iawn priawd: pawb a’i gwelwy.’ Y geiriau priod a phriodawr, a ddefnyddir yn y llinell hon ac eto tua’r diwedd, yw’r geiriau am ŵr a olynodd yn gyfiawn i deyrnas wedi marw ei dad.[[cite:hywg-olding-poem,hywg-olding]]",
        "Dyddiodd yr hanesydd David Stephenson y gerdd i 1101 a’i darllen fel cân esgyniad Hywel i Frycheiniog yn olynydd i’w dad. Aeth Frank Olding, yng nghylchgrawn Cymdeithas Brycheiniog, Brycheiniog, yn 2015, ymhellach: gwelodd hi fel awdl urddo, a’r rhestr hir o wledydd ynddi fel y bobl a ddaeth o bob rhan o Gymru i’r seremoni lle cyhoeddwyd Hywel yn frenin.[[cite:hywg-steph13,hywg-olding]]",
        "Daeth Olding i gasgliad trawiadol. Y brenin olaf o Frycheiniog a enwir mewn siarter yw Tewdwr ab Elisedd, a eisteddai yn llys y Brenin Athelstan yn 934. Os gallai bardd gyfarch brenin Brycheiniog yn 1101, yna bu syniad brenhiniaeth frodorol Brycheiniog fyw am ymhell dros ganrif a hanner wedi Tewdwr, hyd ddyfodiad y Normaniaid.[[cite:hywg-olding]]",
        "-> kings-brycheiniog.html | Brenhinoedd Brycheiniog",
        "## Arglwydd Ystrad Tywi, Cydweli a Gŵyr",
        "Yn 1102 dymchwelodd Harri I arglwydd Normanaidd mwyaf y Mers, Robert o Bellême, a rhannu ei diroedd yng Nghymru. Aeth Penfro i farchog o’r enw Saer, a Hywel ap Goronwy i fod yn arglwydd Ystrad Tywi, Gŵyr a Chydweli.[[cite:b3e-lloyd-415]] Geilw’r Brut ef y gŵr y rhoddasai’r Brenin Harri iddo gadwraeth Ystrad Tywi a Rhyd-y-gors.[[cite:b3e-brut-1102]]",
        "Roedd yn arglwyddiaeth fawr: dyffryn cyfoethog Tywi, arfordir Cydweli a phenrhyn Gŵyr, yn ymestyn o’r bryniau i’r môr. Mae Ben Guy, yn ei astudiaeth o deyrnas goll Rheinwg, yn cyfrif Hywel o’r flwyddyn honno ymhlith gwŷr grymusaf de Cymru.[[cite:hywg-guy]]",
        "!! hywg-tywi",
        "Gwêl Stephenson ac Olding y rhodd fel rhan o gytundeb, lle’r ildiodd Hywel ei fuddiannau ym Mrycheiniog yn gyfnewid am y tiroedd yn y gorllewin.[[cite:hywg-steph13,hywg-olding]] Beth bynnag ei amodau, gosododd dywysog Cymreig yn ben ar y wlad o gwmpas Caerfyrddin, yn union lle cyfarfyddai arglwyddiaeth frodorol y Cymry a grym cynyddol y Normaniaid.",
        "!! hywg-kidwelly",
        "-> place-kidwelly.html | Cydweli",
        "## Rhyfel 1105",
        "Yn 1105 daeth Richard fitz Baldwin, brawd William, i hawlio’i hawliau yn nwyrain Dyfed. Ailgododd Ryd-y-gors, a fuasai’n adfail er 1096, a’i gyflenwi â gwŷr a bwyd. Dim ond afon Tywi a wahanai’r castell oddi wrth diroedd Hywel yng Nghydweli, ac, fel yr ysgrifennodd Lloyd, roedd rhyfel yn anochel.[[cite:b3e-lloyd-415]]",
        "Gyrrwyd Hywel o’i arglwyddiaeth. Atebodd ar unwaith. Casglodd anrheithiau, gan losgi tai a diffeithio bron yr holl ardaloedd o gwmpas, a lladd llawer o’r Ffrancod wrth iddynt fynd adref.[[cite:b3e-brut-1102]] Yna, fel y dywed y croniclwr, cymerodd ei wlad yn ôl:",
        "> Ac ynteu a gychwynnawd y wlat o bop tu, ac ae hachubawd, ar castell a drigyawd yn digyffro ae wercheitweit yndaw. | Brut y Tywysogion, Llyfr Coch Hergest, y flwyddyn 1102",
        "Daliodd y castell, ond roedd y tir o’i gwmpas yn eiddo i Hywel eto. Cofnododd y Brut, a ysgrifennwyd gan fynachod Cymreig, arglwydd Cymreig o Ystrad Tywi yn codi’r holl wlad a’i hennill yn ôl oddi ar y Ffrancod.[[cite:b3e-brut-1102]]",
        "!! hywg-carmarthen",
        "-> battle-hywel-ap-goronwys-war.html | Rhyfel Hywel ap Goronwy, 1105",
        "## Brad a Marwolaeth yn 1106",
        "Troes gelynion Hywel at frad. Roedd Gwgawn ap Meurig yn magu un o feibion Hywel, ac ymddiriedai Hywel ynddo’n fwy na neb. Yn 1106 galwodd Gwgawn Hywel i’w dŷ, a thra cysgai yno’n gwbl hyderus, daeth Gwgawn â Ffrancod Rhyd-y-gors yno liw nos.[[cite:b3e-brut-1102,b3e-lloyd-415]]",
        "Deffrôdd Hywel wrth eu bloedd. Estynnodd am ei gleddyf a’i waywffon a chael eu bod wedi mynd, a ffodd ei gymdeithion. Fe’i daliwyd, a thorrodd y Ffrancod ei ben a’i gludo i’r castell.[[cite:b3e-brut-1102]] Galwodd Lloyd ef yn frad ffiaidd, a barnodd ei ystyr yn blaen: felly y symudwyd un a allai fod yn wrthwynebydd i Gadwgan drwy drais y Normaniaid.[[cite:b3e-lloyd-415]]",
        "Nid yw’r cronicl yn enwi’r mab a fagai Gwgawn, ac nid oes ffynhonnell yn cofnodi ble y claddwyd Hywel.",
        "## Y Dyddiadau yn yr Hen Gronicl",
        "Mae argraffiad John Williams ab Ithel o Frut y Tywysogion (1860) yn gosod rhyfel Hywel dan y flwyddyn 1102 a’i farwolaeth dan 1103. Dangosodd J. E. Lloyd fod y dyddiadau printiedig hynny, o 1102 ymlaen, dair blynedd ar ôl y rhai cywir, felly perthyn y rhyfel i 1105 a’i farwolaeth i 1106.[[cite:hywg-lloyd-dates,b3e-brut-1102]] Mae’r dudalen hon yn rhoi’r blynyddoedd cywir drwyddi draw, ac mae’r sglodion wrth bob ffaith yn enwi’r flwyddyn fel yr argraffodd Ab Ithel hi.",
        "## Mawl Hywel ap Goronwy",
        "Cofeb barhaol Hywel yw ei gerdd. Gwaith bardd na ddaeth ei enw i lawr atom yw Mawl Hywel ap Goronwy, ac fe’i cedwir yn Llyfr Du Caerfyrddin.[[cite:hywg-olding,hywg-nlw]]",
        "Llawysgrif Peniarth 1 yn Llyfrgell Genedlaethol Cymru yw’r Llyfr Du. Credir mai gwaith un copïydd ydyw, yn ysgrifennu ar wahanol adegau yn ei fywyd cyn tua 1250 ac oddeutu hynny, a chredir mai hi yw’r llawysgrif gyflawn gynharaf sydd wedi goroesi yn Gymraeg.[[cite:hywg-nlw]] Mae’r gerdd i Hywel yn hŷn na’r llyfr sy’n ei chadw o ryw ganrif a hanner.[[cite:hywg-olding]]",
        "Mae ysgolheigion wedi ei dyddio rhwng 1096 a 1105. Gosododd R. Geraint Gruffydd, a’i golygodd yn 1994, hi ym mlynyddoedd Hywel fel arglwydd Ystrad Tywi, rhwng 1102 a 1105. Cynigiodd Nerys Ann Jones y blynyddoedd wedi 1096, a David Stephenson a Frank Olding 1101.[[cite:hywg-olding,hywg-guy]] Os yw Stephenson ac Olding yn iawn, gall mai hi yw’r gerdd lys hynaf sydd wedi goroesi gan y Gogynfeirdd, Beirdd y Tywysogion.[[cite:hywg-olding]]",
        "Agorir y gerdd â gweddi, yn gofyn i Dduw fod yn gymorth ac yn nerth i frenin balch, ‘Hywel fal môr, Cymru oror’. Geilw’r bardd ef wrth bob un o’r pedwar gair am frenin a oedd ar arfer tua 1100, rhi, gwledig, brenin a theyrn. Enwa ei gyndeidiau: mae Hywel yn orwyr Edwin, o linach frenhinol Gwent, ac yn orwyr Meurig, o linach Morgannwg, drwy ei fam efallai.[[cite:hywg-olding,hywg-olding-poem]]",
        "Tua’r diwedd mola’r bardd ef fel ‘rhi rhaith cywir o hil Morgant, o Forgannwg, o Rieinwg’. Cymer Ben Guy fod Morgannwg a Rheinwg yma’n cyfeirio at y tiroedd a reolai Hywel, oherwydd yn yr hen Rieinwg y gorweddai Gŵyr a Chydweli. Gorffen y gerdd â dymuniadau am hoedl hir, am gyfoeth a chlod, ac am blant.[[cite:hywg-guy,hywg-olding-poem]]",
        "-> story-poets-of-brycheiniog.html | Beirdd Brycheiniog",
        "-> book-black.html | Llyfr Du Caerfyrddin",
        "## Cerdd Sy’n Cadw Map Cymru",
        "Mae’r gerdd hefyd yn fap o Gymru tua 1100. Wedi Brycheiniog mae’r bardd yn mynd ar gylch mawr o’r wlad: Euas ac Erging, Gwent a Morgannwg, Gŵyr ac Ystradwy, Dyfed a Cheredigion, Meirionnydd, Llŷn ac Aberffraw, Rhos a Thegeingl, Edeirnion ac Iâl, Dyffryn Clwyd a Nant Conwy, Powys a Chyfeiliog, Dyffryn Hafren, Ceri a Dygen, ac adref eto i Elfael, Buellt a Maelienydd.[[cite:hywg-olding-poem]]",
        "Cymer Olding mai Ystrad Yw yw Ystradwy, cwmwd Crucywel a dyffryn Grwyne. Noda hefyd na all rhestr mor eang olygu bod Hywel yn rheoli pob gwlad ynddi.[[cite:hywg-olding]] Ei gwerth yw’r darlun a rydd o Gymru yn oes Hywel. Noda David Stephenson, yn Medieval Powys (2016), fod y gerdd yn gosod Powys ar wahân i Iâl, Edeirnion, Cyfeiliog, Dyffryn Hafren a Dygen, gwledydd a gyfrifwyd yn ddiweddarach yn rhannau o Bowys. Mae’r gerdd yn cadw siâp Cymru hŷn.[[cite:hywg-powys]]",
        "## Teulu Hywel",
        "O nodyn J. E. Lloyd ar dŷ Elystan Glodrydd, dyma deulu Hywel ar ochr ei dad:[[cite:b3e-lloyd-406n]]",
        "|| Elystan Glodrydd | Sylfaenydd y tŷ[[cite:b3e-lloyd-406n]]",
        "|| Cadwgan ab Elystan | Ei fab[[cite:b3e-lloyd-406n]]",
        "|| Goronwy ap Cadwgan (bu farw 1101) | Tad Hywel[[cite:b3e-lloyd-406n]]",
        "|| Llywelyn ap Cadwgan (bu farw 1099) | Ewythr Hywel[[cite:b3e-lloyd-406n]]",
        "|| Idnerth ap Cadwgan | Ewythr Hywel, tad Gruffudd, Ifor a Madog ab Idnerth (bu farw 1140)[[cite:b3e-lloyd-406n,b3e-brut-1094]]",
        "|| Hywel ap Goronwy (bu farw 1106) | Tad o leiaf un mab, a enwir yn y Brut yn unig fel ei fab[[cite:b3e-brut-1102]]",
        "Mae’r bardd yn ychwanegu llinach arall, o Edwin o Went a Meurig o Forgannwg, a ddaeth i Hywel drwy ei fam ym marn Olding. Llinach a rydd y gerdd yw hon, a gedwir yma ar wahân i linach y tad a osodir allan gan Lloyd.[[cite:hywg-olding,hywg-olding-poem]]",
        "Galarwyd am Hywel ap Goronwy arall, o Wynedd yn y drydedd ganrif ar ddeg, gan y bardd Bleddyn Fardd. Gŵr gwahanol oedd hwnnw, ac nid i Hywel y dudalen hon y mae’r farwnad honno.",
        "## Lle Hywel yn Hanes Cymru",
        "Daw tair edefyn mawr o hanes Cymru ynghyd ym mywyd Hywel: y frwydr yn erbyn cynnydd y Normaniaid, parhad arglwyddiaeth Gymreig ar dir Cymru, a thwf canu llys y tywysogion.",
        "Roedd yn un o arweinwyr gwrthryfel 1096. Rheolodd arglwyddiaeth fawr yn y de o 1102. Pan yrrodd y Normaniaid ef allan yn 1105, cododd y wlad a’i hennill yn ôl, a dim ond drwy frad y llwyddodd y Normaniaid i’w symud yn y diwedd. Mae ei gerdd yn cadw’r geiriau y cyfarchai’r Cymry eu llywodraethwyr â hwy, eu hawl, eu cyndeidiau a’u tir.",
        "Dros naw can mlynedd wedi ei farwolaeth, mae cronicl y tywysogion a’r gerdd yn Llyfr Du Caerfyrddin gyda’i gilydd yn cadw cof Hywel ap Goronwy, tywysog o dŷ Buellt ac arglwydd Ystrad Tywi, a’i le yn hanes y Cymry.",
    ],
)
