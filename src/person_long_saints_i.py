"""The fuller person pages of Arthur's circle, part I (22 December 2026, Arthurian pages night 2, writer B): Cywryd
Gwent, father of Gwenhwyfar, the first of Arthur's Three Great Queens in the Triads. See src/person_long.py for the
format; the entry is in src/people2am2b.py. House rules (EDITORIAL.md): Arthur is a king; Welsh tradition holds that he
was Athrwys ap Meurig, king of Gwent and Glywysing. Sources: the Hergest Triads (Mary Jones's library, from Bromwich),
Bartrum's Welsh Classical Dictionary, Englynion y Clywaid (the site's Library of old texts), the Book of Llandaff
(Rees), Lloyd's History of Wales, Geoffrey of Monmouth (Evans) and the Welsh romances (Guest). The sources shared with
the grown Gwenhwyfar page (am2b-tri-queens, am2b-wcd-gwythyr, am2b-wcd-ogrfan, am2b-geof-crown) are in
src/person_long_saints_d.py; every source is merged into one list by src/cites.py.
"""
from refs import P, B, TRIADS, GEOFFREY, LLANDAFF, GUEST_MABINOGION
from refs2 import BARTRUM_EWGT, BROMWICH_ARTHUR
from person_long_common import fig, SA2, PD

CITES = {}
LONG = {}

_WCD = ("A Welsh Classical Dictionary", "A Welsh Classical Dictionary")
_WCDBY = ("Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, National Library of Wales, 1993",
          "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, Llyfrgell Genedlaethol Cymru, 1993")
_WCDURL = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"


def _wcd(key, head, en, cy):
    CITES[key] = dict(short=_WCD, t="A Welsh Classical Dictionary: " + head, by=_WCDBY, note=(en, cy), url=_WCDURL, lang="en")


_wcd("am2b-wcd-cywryd", "Cywryd Ceint, Cywryd Gwent (p. 211)",
     "He is mentioned in a triad (TYP no. 56) as the father of one of the three Gwenhwyfars, all of whom are said to be wives of Arthur; several manuscripts write Gwryd; see TYP p. 325 for a discussion on the proper form of the name; a proverb is ascribed to him in ‘Englynion y Clyweid’, where he is called ‘Kywryt Keint, who suffered much sickness’ (no. 69 in BBCS 3, p. 15).",
     "Fe’i crybwyllir mewn triawd (TYP rhif 56) yn dad i un o’r tair Gwenhwyfar, y dywedir eu bod i gyd yn wragedd i Arthur; mae sawl llawysgrif yn ysgrifennu Gwryd; gweler TYP t. 325 am drafodaeth ar ffurf gywir yr enw; priodolir dihareb iddo yn ‘Englynion y Clyweid’, lle’i gelwir yn ‘Kywryt Keint, a oddefodd lawer o haint’ (rhif 69 yn BBCS 3, t. 15).")
_wcd("am2b-wcd-cywryd-others", "Cywryd, bard of Dunod; Cywryd ap Crydon (p. 211)",
     "Cywryd, bard of Dunod, is mentioned in a poem by Gwilym Ddu of Arfon (c. 1330): ‘The great memory is mine … like the polished memorial of Kywryt vard Dunawt’, which commemorates a famous elegy to Dunawd, the lost work of one of the Cynfeirdd; Cywryd ap Crydon is mentioned in a triad (TYP no. 78) as the father of Gwen, one of the ‘Three Fair Maidens’ of Ynys Prydain, and appears as a link in the pedigree of Beli Mawr, variously called Cerwyd or Cywryd ap Crydon ap Dyfnfarch.",
     "Crybwyllir Cywryd, bardd Dunod, mewn cerdd gan Wilym Ddu o Arfon (tua 1330): ‘Mae’r cof mawr yn eiddo i mi … fel cof caboledig Kywryt vard Dunawt’, sy’n coffáu marwnad enwog i Ddunawd, gwaith coll un o’r Cynfeirdd; crybwyllir Cywryd ap Crydon mewn triawd (TYP rhif 78) yn dad i Wen, un o ‘Dair Gwenriain’ Ynys Prydain, ac mae’n ddolen yn ach Beli Mawr, dan yr enw Cerwyd neu Cywryd ap Crydon ap Dyfnfarch.")

CITES["am2b-clywaid"] = dict(short=("Englynion y Clywaid", "Englynion y Clywaid"),
    t="The stanzas of ‘Have you heard?’ (Englynion y Clywaid), from the Red Book of Talgarth (Llanstephan MS 27)",
    by=("The History of Wales Library of old Welsh texts, with the Welsh of the manuscript as Mary Jones gives it", "Llyfrgell hen destunau Cymraeg Hanes Cymru, gyda Chymraeg y llawysgrif fel y’i rhydd Mary Jones"),
    note=("Made about 1200; copied about 1350 and 1400; every stanza begins with the same question, ‘A glyweist di a gant …?’, Have you heard what … sang?; the stanza of Cywryd reads: ‘A glyweisti a gant Cywryd Ceint / A oddefawdd lawer heint / Gwae ieuangc a eiddun heneint’, Have you heard what Cywryd Ceint sang, who suffered many a sickness? Woe to the young man who longs for old age.",
          "Fe’u lluniwyd tua 1200; copïwyd tua 1350 a 1400; mae pob englyn yn dechrau â’r un cwestiwn, ‘A glyweist di a gant …?’; englyn Cywryd yw: ‘A glyweisti a gant Cywryd Ceint / A oddefawdd lawer heint / Gwae ieuangc a eiddun heneint’."),
    url="https://historyofwales.cymru/en/texts/clywaid", url_cy="https://historyofwales.cymru/cy/testunau/clywaid", lang="cy")

_LLBY = ("J. Gwenogvryn Evans and John Rhys (eds), The Text of the Book of Llan Dâv, 1893, and W. J. Rees’s translation, Liber Landavensis, 1840",
         "J. Gwenogvryn Evans a John Rhys (gol.), The Text of the Book of Llan Dâv, 1893, a chyfieithiad W. J. Rees, Liber Landavensis, 1840")
CITES["am2b-bld-ystrad"] = dict(short=("Book of Llandaff", "Llyfr Llandaf"), t="The Book of Llandaff: the church of Ystrad Hafren", by=_LLBY,
    note=("‘After an interval of time, King Hywel son of Rhys, restored to God, and to St. Dubricius, St. Teilo, and St. Oudoceus, in the hand of Bishop Nudd, and all Bishops of Llandaff for ever, the church of Ystrad-hafren, with its boundaries … and free from all service and claim, as it was in its best state in the time of Morgan son of Athrwys, King of Glewyssig, contemporary with Berthgwyn, Bishop of Llandaff’ (Latin: ‘tempore morcanti regis gleuissicg filii athruis’).",
          "Wedi ysbaid o amser adferodd y Brenin Hywel fab Rhys i Dduw, i Sant Dyfrig, Sant Teilo a Sant Euddogwy, i law’r Esgob Nudd a holl esgobion Llandaf am byth, eglwys Ystrad Hafren gyda’i therfynau, yn rhydd o bob gwasanaeth a hawl, fel yr oedd ar ei gorau yn amser Morgan fab Athrwys, brenin Glywysing, cyfoeswr Berthwyn, esgob Llandaf (Lladin: ‘tempore morcanti regis gleuissicg filii athruis’)."),
    url="https://archive.org/details/liberlandavensi00reesgoog", lang="en")

_WCD_REF = (B, "P. C. Bartrum", "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000", "National Library of Wales, 1993",
            "An entry for every person in the early Welsh texts and pedigrees, with the sources for each.",
            "Cofnod i bob person yn yr hen destunau a’r achau Cymraeg, gyda’r ffynonellau i bob un.")
_TRIADS_MJ = (P, "Mary Jones’s library of old Welsh texts", "The Hergest Triads, in English, from Rachel Bromwich’s Trioedd Ynys Prydein",
              "maryjones.us/ctexts/triads1.html", "The Triads of the Red Book of Hergest, one after another.",
              "Trioedd Llyfr Coch Hergest, y naill ar ôl y llall.")

# ---------------------------------------------------------------------------------------------------------------------
# Cywryd Gwent
# ---------------------------------------------------------------------------------------------------------------------
LONG["cywryd-gwent"] = dict(
    refs=[TRIADS, _TRIADS_MJ, _WCD_REF, LLANDAFF, GEOFFREY, GUEST_MABINOGION, BARTRUM_EWGT, BROMWICH_ARTHUR],
    figs={
        "am2b-walls": fig("Roman Walls, Caerwent - geograph.org.uk - 2955840.jpg", "Chris Andrews", SA2,
                          "The walls of Caerwent, Venta, the old town that gave Gwent its name, the land of Cywryd Gwent",
                          "Muriau Caer-went, Venta, yr hen dref a roddodd ei henw i Went, gwlad Cywryd Gwent", 1052, 732),
        "am2b-bld": fig("Book of Llandaff page.jpg", "Unknown medieval scribe", PD,
                        "A page of the Book of Llandaff: the charter for Ystrad Hafren, in the left-hand column, names ‘morcanti regis gleuissicg filii athruis’, Morgan, king of Glywysing, son of Athrwys",
                        "Tudalen o Lyfr Llandaf: mae siarter Ystrad Hafren, yn y golofn chwith, yn enwi ‘morcanti regis gleuissicg filii athruis’, Morgan, brenin Glywysing, fab Athrwys", 660, 1000),
    },
    en=[
        "Cywryd Gwent was the father of a queen. The Welsh Triads name him as the father of Gwenhwyfar, the first of the Three Great Queens of King Arthur, and his name carries the name of a kingdom: Cywryd of Gwent, the land between the Usk and the Wye. Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing, and so the Triads give Arthur a queen from the heart of his own country.[[cite:am2b-tri-queens,am2b-wcd-cywryd,g37-lloyd-gwent,holy-kingdom]]",
        "|| When | Age of Arthur",
        "|| Name | Cywryd Gwent; Cywryd Ceint; written Gwryd in several manuscripts[[cite:am2b-wcd-cywryd]]",
        "|| Daughter | Gwenhwyfar, first of Arthur’s Three Great Queens[[cite:am2b-tri-queens]]",
        "|| Land | Gwent, between the Usk and the Wye[[cite:g37-lloyd-gwent]]",
        "|| Saying | ‘Woe to the young man who longs for old age’[[cite:am2b-clywaid]]",
        "## The Triad of the Three Great Queens",
        "The Red Book of Hergest keeps the Triads of the Island of Britain, the old learning of the bards set out in threes, and part of the way through it begins a fresh run of them with the words ‘These Are the Noble Triads’. The first triad of that run is about the queens of Arthur. In the English of the edition: ‘Three Great Queens of Arthur: Gwennhwyfar daughter of Cywryd Gwent, and Gwenhwyfar daughter of Gwythyr son of Greidiawl, and Gwenhwyfar daughter of Gogfran the Giant.’[[cite:am2b-tri-queens]]",
        "Rachel Bromwich gave it the number 56 in her great edition of the Triads, Trioedd Ynys Prydein, and Peter Bartrum keeps that number. Every queen in it bears the same name, and each is known by her father. Cywryd’s daughter stands first of the three.[[cite:am2b-wcd-cywryd,am2b-tri-queens]]",
        "That is the way of the Triads. In the same book the Three Harmful Blows name Branwen daughter of Llŷr, and the Three Amazons of the Island of Britain name Llewei daughter of Seitwed: a woman of the old stories is named by her father. So it is through his daughter that Cywryd comes into the record, and the record remembers him as the father of a queen of the Island of Britain.[[cite:am2b-tri-queens]]",
        "## His Name",
        "Peter Bartrum, whose Welsh Classical Dictionary gives an entry to every person in the early Welsh texts and pedigrees, heads his entry ‘Cywryd Ceint, Cywryd Gwent’, taking the two names together as one man. He notes that several manuscripts of the Triads write the name Gwryd, and he points to Rachel Bromwich’s discussion of the proper form of the name in her edition.[[cite:am2b-wcd-cywryd]]",
        "Cywryd was a name with a place in early Welsh learning. Bartrum gives entries of their own to two other men who carried it. One is Cywryd, the bard of Dunod, whose famous elegy, the work of one of the first poets of the Cymry, was still remembered about 1330, when Gwilym Ddu of Arfon wrote of ‘the polished memorial of Kywryt vard Dunawt’. The other is Cywryd son of Crydon, father of Gwen, one of the Three Fair Maidens of the Island of Britain in the Triads, who stands as a link in the old pedigree of Beli Mawr.[[cite:am2b-wcd-cywryd-others]]",
        "The name rings out at the very start of the Stanzas of the Graves in the Black Book of Carmarthen as well. The poet asks whose graves the rain bedews, and the first answer he gives is a roll of three names: ‘Cerwyd, and Cywryd, and Caw.’ The stanza gives that Cywryd neither a father nor a country.[[cite:pt1222a-skene-graves]]",
        "## The Saying of Cywryd Ceint",
        "Englynion y Clywaid, the stanzas of ‘Have you heard?’, were made about 1200 and copied about 1350 and 1400. Every stanza begins with the same question, ‘A glyweist di a gant…?’, Have you heard what… sang?, and then gives the saying of a saint, a king or a wise man of the past. One of those wise men is Cywryd Ceint.[[cite:am2b-clywaid]]",
        "> A glyweisti a gant Cywryd Ceint / A oddefawdd lawer heint / Gwae ieuangc a eiddun heneint | Englynion y Clywaid",
        "In English: Have you heard what Cywryd Ceint sang, who suffered many a sickness? Woe to the young man who longs for old age. It is the counsel of a man who had come through hard years: the young should value the strength they have and not wish their youth away. Bartrum sets this saying of ‘Kywryt Keint’ in his entry for Cywryd Gwent, so the father of Arthur’s first queen is remembered in Welsh verse with a piece of plain good sense.[[cite:am2b-clywaid,am2b-wcd-cywryd]]",
        "-> text-clywaid.html | Englynion y Clywaid, the whole poem",
        "## Gwent, the Land of His Name",
        "!! am2b-walls",
        "Gwent was the land between the Usk and the Wye. J. E. Lloyd, the historian of early Wales, explains that it was known as Gwent from the ancient tribal centre of Venta, Caerwent, and that about 630 Meurig ap Tewdrig held it together with Glywysing to the west.[[cite:g37-lloyd-gwent]] The name Venta Silurum shows that Caerwent was the centre of the Silures before Rome came, and its massive walls closed in 40 acres within 10 miles of Caerleon.[[cite:g43-lloyd-caerwent]] They still stand up to 17 feet high.[[cite:g09-cadw-caerwent]]",
        "The forest of Gwent parted the kingdom into two, Gwent Iscoed below the wood and Gwent Uchcoed above it. The seaboard country of Gwent Iscoed was the smaller but the more important, famed for its fertility: the wheat and the bees of Maes Gwenith on the Troggy passed into a proverb through the whole of Wales, and here the kings of Gwent held their court. Caerwent itself became a centre of the church, where Saint Tathan, revered by all the men of Gwent as the father of their land, founded his great school.[[cite:f26c-lloyd1-gwent]]",
        "-> place-caerwent.html | Caerwent, the walled town of Gwent",
        "## The Kings of Gwent",
        "!! am2b-bld",
        "The Book of Llandaff, the great book of charters written at Llandaff in the twelfth century, records the kings of this land and their gifts to the church. In one charter, ‘Athrwys, King of the region of Gwent’, gives the church of Cynfarch, the disciple of Saint Dyfrig, with all its land, into the hand of Bishop Comereg, and the king walks the whole boundary of the gift, sprinkling dust from the grave of Saint Cynfarch along it.[[cite:am1a-bld-athrwys,llandav-nlw]]",
        "Another charter remembers his son. King Hywel son of Rhys gave back the church of Ystrad Hafren to Llandaff, free from all service, ‘as it was in its best state in the time of Morgan son of Athrwys, King of Glewyssig, contemporary with Berthgwyn, Bishop of Llandaff’. The very page of the Book of Llandaff that carries those words is shown here, with Morgan and his father Athrwys named in its Latin.[[cite:am2b-bld-ystrad]]",
        "Welsh tradition holds that Athrwys ap Meurig was King Arthur. Read with that tradition, the triad says something plain and proud: of Arthur’s three queens, the first one named is a daughter of Gwent, a queen from the king’s own land, and her father carries the name of the kingdom that Athrwys ruled.[[cite:holy-kingdom,am2b-tri-queens,am1a-bld-athrwys]]",
        "-> story-arthur-ii.html | Arthur II: Athrwys son of Meurig, King of Gwent and Glamorgan",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, king of Gwent and Glywysing",
        "## Arthur’s Court on the Usk",
        "The old writers set Arthur’s greatest court in the same country. Geoffrey of Monmouth chose the City of Legions for Arthur’s crowning, ‘situate in a passing pleasant position on the river Usk in Glamorgan, not far from the Severn sea’, and there, he writes, the queen was led ‘crowned with laurel and wearing her own ensigns’ to the church of the virgins dedicate.[[cite:am2b-geof-crown]]",
        "The Welsh romances agree. In Peredur, ‘Arthur was at Caerlleon upon Usk, his principal palace’, and Geraint son of Erbin says that Arthur held his court there ‘for Caerlleon was the place most easy of access in his dominions’.[[cite:am1b-peredur,g65-gereint]] Caerleon lies within 10 miles of the walls of Caerwent.[[cite:g43-lloyd-caerwent]] In the stories, then, Gwenhwyfar keeps her court a short ride from the old town that gave her father’s country its name.",
        "## The Three Fathers",
        "The two other fathers in the triad belong to other parts of the old stories. Gwythyr son of Greidiol is a warrior of Arthur’s court in Culhwch and Olwen, the man who fights Gwyn ap Nudd for the hand of Creiddylad every first of May until the day of doom.[[cite:am2b-wcd-gwythyr]] Gogfran Gawr, Ogrfan in the poets of the princes, is the father of Gwenhwyfar whom the poets and the border country remember best, with his castle at Knucklas, Castell y Cnwclas, on the Teme.[[cite:am2b-wcd-ogrfan]]",
        "Set beside them, Cywryd Gwent gives the queen a home in the south-east, in the kingdom between the Usk and the Wye. The old books give him three things: a daughter who was a queen, a country that was the heart of Arthur’s kingdom in Welsh tradition, and a saying of good counsel kept by the poets. Through those three things the name of Cywryd Gwent has lasted more than a thousand years, and every telling of Arthur’s Three Great Queens still begins with his daughter, Gwenhwyfar of Gwent.[[cite:am2b-tri-queens,am2b-clywaid,holy-kingdom]]",
        "-> person-gwenhwyfar.html | Gwenhwyfar, his daughter, Arthur’s queen",
        "-> person-gwythyr-ap-greidiol.html | Gwythyr ap Greidiol, father of the second Gwenhwyfar",
        "-> person-gogfran-gawr.html | Gogfran Gawr, father of the third Gwenhwyfar",
        "-> person-arthur.html | Arthur, King of the Britons",
        "-> triads.html | The Welsh Triads",
    ],
    cy=[
        "Tad i frenhines oedd Cywryd Gwent. Mae Trioedd Ynys Prydain yn ei enwi’n dad Gwenhwyfar, y gyntaf o Dair Prif Frenhines y Brenin Arthur, ac mae ei enw’n dwyn enw teyrnas: Cywryd o Went, y wlad rhwng Wysg a Gwy. Yn ôl traddodiad Cymru Athrwys ap Meurig, brenin Gwent a Glywysing, oedd Arthur, ac felly mae’r Trioedd yn rhoi i Arthur frenhines o galon ei wlad ei hun.[[cite:am2b-tri-queens,am2b-wcd-cywryd,g37-lloyd-gwent,holy-kingdom]]",
        "|| Pryd | Oes Arthur",
        "|| Enw | Cywryd Gwent; Cywryd Ceint; Gwryd mewn sawl llawysgrif[[cite:am2b-wcd-cywryd]]",
        "|| Merch | Gwenhwyfar, y gyntaf o Dair Prif Frenhines Arthur[[cite:am2b-tri-queens]]",
        "|| Gwlad | Gwent, rhwng Wysg a Gwy[[cite:g37-lloyd-gwent]]",
        "|| Dywediad | ‘Gwae ieuangc a eiddun heneint’[[cite:am2b-clywaid]]",
        "## Triawd y Tair Prif Frenhines",
        "Mae Llyfr Coch Hergest yn cadw Trioedd Ynys Prydain, hen ddysg y beirdd wedi’i gosod yn drioedd, a hanner ffordd drwyddynt mae’n dechrau cyfres newydd dan y pennawd sydd yn Saesneg y golygiad yn ‘These Are the Noble Triads’. Am freninesau Arthur y mae triawd cyntaf y gyfres honno: ‘Tair Prif Frenhines Arthur: Gwenhwyfar ferch Gywryd Gwent, a Gwenhwyfar ferch Wythyr fab Greidiawl, a Gwenhwyfar ferch Ogfran Gawr.’[[cite:am2b-tri-queens]]",
        "Rhoddodd Rachel Bromwich y rhif 56 iddo yn ei golygiad mawr o’r Trioedd, Trioedd Ynys Prydein, ac mae Peter Bartrum yn cadw’r rhif hwnnw. Mae pob brenhines ynddo’n dwyn yr un enw, ac adwaenir pob un wrth ei thad. Merch Cywryd sy’n sefyll gyntaf o’r tair.[[cite:am2b-wcd-cywryd,am2b-tri-queens]]",
        "Dyna ffordd y Trioedd. Yn yr un llyfr mae’r Tair Gwith Balfawd yn enwi Branwen ferch Llŷr, ac mae Tair Rhiain Ryfelgar Ynys Prydain yn enwi Llewei ferch Seitwed: wrth ei thad yr enwir gwraig yr hen straeon. Felly drwy ei ferch y daw Cywryd i’r cofnod, ac mae’r cofnod yn ei gofio’n dad i frenhines Ynys Prydain.[[cite:am2b-tri-queens]]",
        "## Ei Enw",
        "Mae Peter Bartrum, y mae ei Welsh Classical Dictionary yn rhoi cofnod i bob person yn yr hen destunau a’r achau Cymraeg, yn rhoi ‘Cywryd Ceint, Cywryd Gwent’ yn bennawd i’w gofnod, gan gymryd y ddau enw ynghyd yn un gŵr. Noda fod sawl llawysgrif o’r Trioedd yn ysgrifennu’r enw’n Gwryd, a chyfeiria at drafodaeth Rachel Bromwich ar ffurf gywir yr enw yn ei golygiad hi.[[cite:am2b-wcd-cywryd]]",
        "Roedd i’r enw Cywryd ei le yn hen ddysg Cymru. Mae Bartrum yn rhoi cofnodion eu hunain i ddau ŵr arall a’i dygai. Un yw Cywryd, bardd Dunod, yr oedd ei farwnad enwog, gwaith un o feirdd cyntaf y Cymry, yn dal ar gof tua 1330, pan ysgrifennodd Gwilym Ddu o Arfon am ‘gof caboledig Kywryt vard Dunawt’. Y llall yw Cywryd fab Crydon, tad Gwen, un o Dair Gwenriain Ynys Prydain yn y Trioedd, sy’n sefyll yn ddolen yn hen ach Beli Mawr.[[cite:am2b-wcd-cywryd-others]]",
        "Mae’r enw’n canu ar ddechrau Englynion y Beddau yn Llyfr Du Caerfyrddin hefyd. Mae’r bardd yn gofyn pwy biau’r beddau a wlych y glaw, a’r ateb cyntaf a rydd yw rhestr o dri enw: ‘Cerwyd, a Chywryd, a Chaw.’ Nid yw’r englyn yn rhoi na thad na gwlad i’r Cywryd hwnnw.[[cite:pt1222a-skene-graves]]",
        "## Dywediad Cywryd Ceint",
        "Lluniwyd Englynion y Clywaid tua 1200 a’u copïo tua 1350 a 1400. Mae pob englyn yn dechrau â’r un cwestiwn, ‘A glyweist di a gant…?’, ac yna’n rhoi dywediad sant, brenin neu ŵr doeth o’r gorffennol. Un o’r gwŷr doeth hynny yw Cywryd Ceint.[[cite:am2b-clywaid]]",
        "> A glyweisti a gant Cywryd Ceint / A oddefawdd lawer heint / Gwae ieuangc a eiddun heneint | Englynion y Clywaid",
        "Cyngor gŵr a ddaeth drwy flynyddoedd caled yw hwn: dylai’r ifanc brisio’r nerth sydd ganddynt a pheidio â dymuno i’w hieuenctid fynd heibio. Mae Bartrum yn gosod y dywediad hwn gan ‘Kywryt Keint’ yn ei gofnod am Gywryd Gwent, felly cofir tad brenhines gyntaf Arthur ym marddoniaeth Gymraeg gyda darn o synnwyr da plaen.[[cite:am2b-clywaid,am2b-wcd-cywryd]]",
        "-> text-clywaid.html | Englynion y Clywaid, y gerdd gyfan",
        "## Gwent, Gwlad ei Enw",
        "!! am2b-walls",
        "Gwent oedd y wlad rhwng Wysg a Gwy. Esbonia J. E. Lloyd, hanesydd Cymru gynnar, yr adwaenid hi fel Gwent ar ôl hen ganolfan llwyth Venta, Caer-went, ac i Feurig ap Tewdrig tua 630 ei dal ynghyd â Glywysing i’r gorllewin.[[cite:g37-lloyd-gwent]] Dengys yr enw Venta Silurum mai Caer-went oedd canolfan y Silwriaid cyn i Rufain ddod, ac roedd ei muriau cadarn yn cau 40 erw o fewn 10 milltir i Gaerllion.[[cite:g43-lloyd-caerwent]] Maent yn dal i sefyll hyd at 17 troedfedd o uchder.[[cite:g09-cadw-caerwent]]",
        "Rhannai coedwig Gwent y deyrnas yn ddwy, Gwent Is Coed islaw’r coed a Gwent Uwch Coed uwch ei ben. Gwlad glan y môr Gwent Is Coed oedd y lleiaf ond y pwysicaf, yn enwog am ei ffrwythlondeb: aeth gwenith a gwenyn Maes Gwenith ar lan y Troggy yn ddihareb drwy Gymru gyfan, ac yma y cadwai brenhinoedd Gwent eu llys. Daeth Caer-went ei hun yn ganolfan i’r eglwys, lle sefydlodd Sant Tathan, a berchid gan holl wŷr Gwent yn dad eu gwlad, ei ysgol fawr.[[cite:f26c-lloyd1-gwent]]",
        "-> place-caerwent.html | Caer-went, tref gaerog Gwent",
        "## Brenhinoedd Gwent",
        "!! am2b-bld",
        "Mae Llyfr Llandaf, llyfr mawr y siarteri a ysgrifennwyd yn Llandaf yn y ddeuddegfed ganrif, yn cofnodi brenhinoedd y wlad hon a’u rhoddion i’r eglwys. Mewn un siarter mae ‘Athrwys, brenin gwlad Gwent’, yn rhoi eglwys Cynfarch, disgybl Sant Dyfrig, gyda’i holl dir, i law’r Esgob Comereg, ac mae’r brenin yn cerdded holl derfyn y rhodd, gan daenu llwch o fedd Sant Cynfarch ar ei hyd.[[cite:am1a-bld-athrwys,llandav-nlw]]",
        "Mae siarter arall yn cofio ei fab. Rhoddodd y Brenin Hywel fab Rhys eglwys Ystrad Hafren yn ôl i Landaf, yn rhydd o bob gwasanaeth, ‘fel yr oedd ar ei gorau yn amser Morgan fab Athrwys, brenin Glywysing, cyfoeswr Berthwyn, esgob Llandaf’. Dangosir yma union dudalen Llyfr Llandaf sy’n cario’r geiriau hynny, a Morgan a’i dad Athrwys wedi eu henwi yn ei Lladin.[[cite:am2b-bld-ystrad]]",
        "Yn ôl traddodiad Cymru Athrwys ap Meurig oedd y Brenin Arthur. O’i ddarllen gyda’r traddodiad hwnnw, mae’r triawd yn dweud rhywbeth plaen a balch: o dair brenhines Arthur, merch o Went yw’r gyntaf a enwir, brenhines o wlad y brenin ei hun, ac mae ei thad yn dwyn enw’r deyrnas a lywodraethai Athrwys.[[cite:holy-kingdom,am2b-tri-queens,am1a-bld-athrwys]]",
        "-> story-arthur-ii.html | Arthur II: Athrwys Fab Meurig, Brenin Gwent a Morgannwg",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, brenin Gwent a Glywysing",
        "## Llys Arthur ar Wysg",
        "Mae’r hen awduron yn gosod llys mwyaf Arthur yn yr un wlad. Dewisodd Sieffre o Fynwy Gaerllion ar Wysg ar gyfer coroni Arthur, dinas ‘mewn lle tra hyfryd ar afon Wysg ym Morgannwg, heb fod ymhell o Fôr Hafren’, ac yno, medd ef, arweiniwyd y frenhines ‘wedi’i choroni â llawryf ac yn gwisgo’i harwyddion ei hun’ i eglwys y gwyryfon cysegredig.[[cite:am2b-geof-crown]]",
        "Mae’r rhamantau Cymraeg yn cytuno. Yn Peredur, ‘Roedd Arthur yng Nghaerllion ar Wysg, ei brif lys’, a dywed Geraint fab Erbin i Arthur gadw ei lys yno ‘oherwydd Caerllion oedd y lle hawsaf ei gyrraedd yn ei holl deyrnas’.[[cite:am1b-peredur,g65-gereint]] Saif Caerllion o fewn 10 milltir i furiau Caer-went.[[cite:g43-lloyd-caerwent]] Yn y straeon, felly, mae Gwenhwyfar yn cadw ei llys o fewn taith fer i’r hen dref a roddodd ei henw i wlad ei thad.",
        "## Y Tri Thad",
        "Perthyn y ddau dad arall yn y triawd i rannau eraill o’r hen straeon. Rhyfelwr o lys Arthur yn Culhwch ac Olwen yw Gwythyr fab Greidiol, y gŵr sy’n ymladd â Gwyn ap Nudd am law Creiddylad bob Calan Mai hyd ddydd brawd.[[cite:am2b-wcd-gwythyr]] Gogfran Gawr, Ogrfan ym marddoniaeth beirdd y tywysogion, yw’r tad y mae’r beirdd a’r gororau’n ei gofio orau i Wenhwyfar, gyda’i gastell yng Nghnwclas ar lan Tefeidiad.[[cite:am2b-wcd-ogrfan]]",
        "Wrth eu hochr, mae Cywryd Gwent yn rhoi cartref i’r frenhines yn y de-ddwyrain, yn y deyrnas rhwng Wysg a Gwy. Rhydd yr hen lyfrau dri pheth iddo: merch a oedd yn frenhines, gwlad a oedd yn galon teyrnas Arthur yn nhraddodiad Cymru, a dywediad o gyngor da a gadwyd gan y beirdd. Drwy’r tri pheth hynny mae enw Cywryd Gwent wedi para dros fil o flynyddoedd, ac mae pob adrodd am Dair Prif Frenhines Arthur yn dal i ddechrau gyda’i ferch, Gwenhwyfar o Went.[[cite:am2b-tri-queens,am2b-clywaid,holy-kingdom]]",
        "-> person-gwenhwyfar.html | Gwenhwyfar, ei ferch, brenhines Arthur",
        "-> person-gwythyr-ap-greidiol.html | Gwythyr ap Greidiol, tad yr ail Wenhwyfar",
        "-> person-gogfran-gawr.html | Gogfran Gawr, tad y drydedd Wenhwyfar",
        "-> person-arthur.html | Arthur, Brenin y Brythoniaid",
        "-> triads.html | Trioedd Ynys Prydain",
    ],
)
