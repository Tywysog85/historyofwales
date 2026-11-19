"""More for the legend pages still under a three-minute read (Ifan, 18 November 2026: "all pages are meant to be at least
a 3 minute read"). Loaded at the end of src/legend_rich.py and added after each page's "history behind it" sections.
Every source below was read in the research copies of the No Wikipedia job before it went in; each note says only what
these pages take from it.
"""
_WCD_URL = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"
_WCD_BY = ("P. C. Bartrum, National Library of Wales, 1993", "P. C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993")
_WCD = ("A Welsh Classical Dictionary", "A Welsh Classical Dictionary")
_BRADLEY_URL = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt#from=250000"
_BRADLEY_BY = ("A. G. Bradley, G. P. Putnam’s Sons, 1901 (Internet Archive)", "A. G. Bradley, G. P. Putnam’s Sons, 1901 (Internet Archive)")
_BRADLEY = ("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr")
_MONASTIC = ("Monastic Wales", "Cymru Fynachaidd")

CITES = {}
ADD = {}

# ---------------------------------------------------------------- Cadair Idris
CITES["lg3-annales-632"] = dict(short=("Annales Cambriae", "Annales Cambriae"), t="Annales Cambriae (the Welsh annals), the year 632",
    by=("Internet History Sourcebooks Project, Fordham University", "Internet History Sourcebooks Project, Prifysgol Fordham"),
    note=("The entry for 632 reads: ‘The slaughter of the [river] Severn and the death of Idris.’",
          "Y cofnod ar gyfer 632 yw: ‘Lladdfa’r Hafren a marwolaeth Idris.’"),
    url="https://sourcebooks.web.fordham.edu/source/annalescambriae.asp", lang="en")
CITES["lg3-wcd-idris"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Idris ap Gwyddno; Idris Gawr", by=_WCD_BY,
    note=("Idris ap Gwyddno, of the line of Meirionydd, is the Idris whose death in 632 is in Annales Cambriae; his pedigree is in the Harleian and later genealogies; one calls him Idris Arw or Gawr, and an old note says that Idris Arw had a cell or hermitage on the top of Cader Idris, and so the hill bears the name. Peniarth MS 118 (pp. 829–830, edited by Hugh Owen in Y Cymmrodor 27, 1917) makes Idris Gawr king and chief over the other giants of Meirionydd, Yscydion Gawr, Ophrom Gawr and Ysbryn Gawr, and describes Gwely Idris, a bed-shaped form of slabs on the highest crown of the mountain, perhaps his grave: whoever sleeps on it will be a poet of the best kind or go entirely out of his mind.",
          "Idris ap Gwyddno, o linach Meirionnydd, yw’r Idris y mae ei farwolaeth yn 632 yn Annales Cambriae; mae ei ach yn yr achau Harleian a rhai diweddarach; mae un yn ei alw’n Idris Arw neu Gawr, a dywed hen nodyn fod gan Idris Arw gell neu feudwyfa ar ben Cadair Idris, ac mai felly y cafodd y mynydd ei enw. Mae Llawysgrif Peniarth 118 (tt. 829–830, a olygwyd gan Hugh Owen yn Y Cymmrodor 27, 1917) yn gwneud Idris Gawr yn frenin ac yn bennaeth ar gewri eraill Meirionnydd, Ysgydion Gawr, Offrom Gawr ac Ysbryn Gawr, ac yn disgrifio Gwely Idris, ffurf fel gwely o slabiau ar gopa uchaf y mynydd, ei fedd efallai: bydd pwy bynnag a gysga arno yn fardd o’r radd orau neu’n mynd yn llwyr o’i gof."),
    url=_WCD_URL, lang="en")
ADD["cadair"] = dict(en=[
    "## Idris in the old records",
    "The Annales Cambriae, the old Welsh annals, record for the year 632 ‘the slaughter of the Severn and the death of Idris’. Peter Bartrum takes him to be Idris son of Gwyddno, of the royal line of Meirionnydd, whose pedigree is kept in the Harleian genealogies and in later ones. One later pedigree calls him Idris Arw, ‘the Rough’, or Idris Gawr, ‘the Giant’, and an old note says that Idris Arw had a cell, a hermit’s dwelling, on the top of the mountain, and that this is why it bears his name to this day.[[cite:lg3-annales-632,lg3-wcd-idris]]",
    "## Gwely Idris",
    "A manuscript of the Peniarth collection, Peniarth MS 118, tells more of the giant. Idris, it says, was king and chief over the other giants of Meirionnydd, Ysgydion Gawr, Offrom Gawr and Ysbryn Gawr. On the highest crown of the mountain is a form like a bed, long and wide, built of slabs set round about it, called Gwely Idris, Idris’s Bed, and perhaps the grave where he was laid long ago. Whoever lies and sleeps on that bed, the manuscript says, will become either a poet of the best kind or go wholly out of his mind. Hugh Owen printed the passage in Y Cymmrodor in 1917.[[cite:lg3-wcd-idris]]",
], cy=[
    "## Idris yn yr hen gofnodion",
    "Mae Annales Cambriae, hen gronicl Cymru, yn cofnodi ar gyfer y flwyddyn 632 ‘lladdfa’r Hafren a marwolaeth Idris’. Mae Peter Bartrum yn ei gymryd yn Idris fab Gwyddno, o linach frenhinol Meirionnydd, y cedwir ei ach yn yr achau Harleian ac mewn rhai diweddarach. Mae un ach ddiweddarach yn ei alw’n Idris Arw neu’n Idris Gawr, a dywed hen nodyn fod gan Idris Arw gell, sef annedd meudwy, ar ben y mynydd, ac mai dyna pam y mae’n dwyn ei enw hyd heddiw.[[cite:lg3-annales-632,lg3-wcd-idris]]",
    "## Gwely Idris",
    "Mae llawysgrif o gasgliad Peniarth, Llawysgrif Peniarth 118, yn dweud rhagor am y cawr. Roedd Idris, meddai, yn frenin ac yn bennaeth ar gewri eraill Meirionnydd, Ysgydion Gawr, Offrom Gawr ac Ysbryn Gawr. Ar gopa uchaf y mynydd mae ffurf fel gwely, yn hir ac yn llydan, wedi’i hadeiladu o slabiau wedi’u gosod o’i chwmpas, a elwir Gwely Idris, a’r bedd efallai lle y rhoddwyd ef i orwedd ers talwm. Pwy bynnag a orwedd ac a gysga ar y gwely hwnnw, medd y llawysgrif, fe ddaw naill ai’n fardd o’r radd orau neu fe â’n llwyr o’i gof. Argraffodd Hugh Owen y darn yn Y Cymmrodor yn 1917.[[cite:lg3-wcd-idris]]",
])

# ---------------------------------------------------------------- Cantre'r Gwaelod
CITES["lg3-wcd-gwyddno"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Gwyddno Garanhir; Seithennin", by=_WCD_BY,
    note=("The earliest mention of Gwyddno Garanhir is a dialogue between him and Gwyn ap Nudd in the Black Book of Carmarthen; another Black Book poem, on the loss of Maes Gwyddno, curses ‘the maid who released it after the feast; the fountain-cupbearer of the raging sea’ (Rachel Bromwich’s translation), and later stanzas name her Mererid; John Rhys thought she kept a magic well and forgot to replace its lid. Guto’r Glyn, about 1450, in a poem to Rhys, abbot of Ystrad Fflur: ‘The lament of Gwyddno Garanhir, when God rolled the sea over his land’; Lewys Morgannwg (fl. 1520–65): ‘The great land of Garanhir and his castle sank into the water with his chattels and his clan’. The Stanzas of the Graves: ‘The grave of high-minded Seithennin is between Caer Genedr and the shore’. Bonedd y Saint names Tudclyd, Gwynhoedl, Merin, Tudno and Seneuyr, ‘sons of Seithennin, king of Maes Gwyddno; the sea overflowed their land’.",
          "Y sôn cynharaf am Wyddno Garanhir yw ymddiddan rhyngddo a Gwyn ap Nudd yn Llyfr Du Caerfyrddin; mae cerdd arall yn y Llyfr Du, ar golli Maes Gwyddno, yn melltithio’r forwyn a’i gollyngodd wedi’r wledd, menestr ffynnon y môr gwyllt (cyfieithiad Saesneg Rachel Bromwich), ac mae penillion diweddarach yn ei henwi’n Fererid; tybiai John Rhŷs ei bod yn cadw ffynnon hud ac iddi anghofio rhoi’r caead yn ôl. Guto’r Glyn, tua 1450, mewn cerdd i Rys, abad Ystrad Fflur: ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’; Lewys Morgannwg (fl. 1520–65): suddodd tir mawr Garanhir a’i gastell i’r dŵr gyda’i dda a’i dylwyth. Englynion y Beddau: bedd Seithennin falch rhwng Caer Genedr a’r lan. Mae Bonedd y Saint yn enwi Tudglyd, Gwynhoedl, Merin, Tudno a Seneuyr, meibion Seithennin, brenin Maes Gwyddno, y gorlifodd y môr eu tir."),
    url=_WCD_URL, lang="en")
ADD["cantre"] = dict(en=[
    "## Mererid and the fountain",
    "In the Black Book poem the one who let the sea loose is a maiden, ‘the fountain-cupbearer of the raging sea’, who released it after the feast, in Rachel Bromwich’s translation, and later verses name her Mererid. John Rhŷs thought she kept a magic well and forgot to put back its lid. The same book holds a second poem, a dialogue between Gwyddno Garanhir and Gwyn ap Nudd, the earliest place where Gwyddno’s name is found.[[cite:lg3-wcd-gwyddno]]",
    "## The sons of Seithennin",
    "The Stanzas of the Graves in the Black Book say that the grave of high-minded Seithennin lies between Caer Genedr and the shore. Bonedd y Saint, the old roll of the families of the saints, makes him a king and the father of saints: Tudglyd, Gwynhoedl, Merin, Tudno and Seneuyr, ‘sons of Seithennin, king of Maes Gwyddno; the sea overflowed their land’.[[cite:lg3-wcd-gwyddno]]",
    "## In the poets",
    "About 1450 Guto’r Glyn, in a poem to Rhys, abbot of Ystrad Fflur, sang of ‘the lament of Gwyddno Garanhir, when God rolled the sea over his land’, and in the 1500s Lewys Morgannwg wrote that the great land of Garanhir and his castle sank into the water with his goods and his kin.[[cite:lg3-wcd-gwyddno]]",
], cy=[
    "## Mererid a’r ffynnon",
    "Yng ngherdd y Llyfr Du morwyn yw’r un a ollyngodd y môr: hi oedd menestr ffynnon y môr gwyllt, a’i gollyngodd wedi’r wledd, ac mae penillion diweddarach yn ei henwi’n Fererid. Tybiai John Rhŷs ei bod yn cadw ffynnon hud ac iddi anghofio rhoi’r caead yn ôl arni. Mae’r un llyfr yn cadw ail gerdd, ymddiddan rhwng Gwyddno Garanhir a Gwyn ap Nudd, y man cynharaf lle ceir enw Gwyddno.[[cite:lg3-wcd-gwyddno]]",
    "## Meibion Seithennin",
    "Mae Englynion y Beddau yn y Llyfr Du yn dweud bod bedd Seithennin falch rhwng Caer Genedr a’r lan. Mae Bonedd y Saint, hen gofrestr teuluoedd y saint, yn ei wneud yn frenin ac yn dad i saint: Tudglyd, Gwynhoedl, Merin, Tudno a Seneuyr, meibion Seithennin, brenin Maes Gwyddno, y gorlifodd y môr eu tir.[[cite:lg3-wcd-gwyddno]]",
    "## Yng ngwaith y beirdd",
    "Tua 1450 canodd Guto’r Glyn, mewn cerdd i Rys, abad Ystrad Fflur, am ‘Cwynfan Gwyddno Garanir / Y troes Duw’r môr tros ei dir’, ac yn y 1500au ysgrifennodd Lewys Morgannwg i dir mawr Garanhir a’i gastell suddo i’r dŵr gyda’i dda a’i dylwyth.[[cite:lg3-wcd-gwyddno]]",
])

# ---------------------------------------------------------------- Gwenffrewi
CITES["lg3-wcd-gwenfrewy"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Gwenfrewy (Winifred), St.", by=_WCD_BY,
    note=("Her Latin Life is of the late 12th to early 13th century, and part of her story is in the Life of St Beuno; Robert, prior of Shrewsbury, wrote another Life between 1140 and 1167 (earliest MS in the Bodleian, Laud Misc. 114); a Welsh Life, Buchedd Gwenvrewy, in Llanstephan MS 34 (end of the 16th century), is based on Robert’s. The Latin Life: her father Tyfid ab Eiludd held three townships in Tegeingl; Beuno asked her to send him each year a cloak of her own work, which reached him by a wonder at the harbour of Sachlen, and no rain could wet it nor wind move its nap, so he was called Casulsych, ‘dry cloak’; she visited Rome; at the Synod of Wenefred she was chosen to preside over eleven virgins; she was called Candida Wenefreda, ‘White Wenefred’, for the radiance of her wisdom, and died at Gwytherin on 24 June.",
          "Mae ei Buchedd Ladin o ddiwedd y 12fed ganrif neu ddechrau’r 13eg, ac mae rhan o’i hanes ym Muchedd Beuno; ysgrifennodd Robert, prior Amwythig, Fuchedd arall rhwng 1140 a 1167 (y llawysgrif gynharaf yn y Bodleian, Laud Misc. 114); mae Buchedd Gymraeg, Buchedd Gwenfrewy, yn Llawysgrif Llansteffan 34 (diwedd yr 16eg ganrif), yn seiliedig ar un Robert. Y Fuchedd Ladin: daliai ei thad Tyfid ab Eiludd dair tref yn Nhegeingl; gofynnodd Beuno iddi anfon iddo bob blwyddyn fantell o’i gwaith ei hun, a’i cyrhaeddai drwy wyrth yn harbwr Sachlen, ac ni allai glaw ei gwlychu na gwynt symud ei blew, felly fe’i galwyd yn Gasulsych; ymwelodd â Rhufain; yn Synod Gwenffrewi fe’i dewiswyd i lywyddu ar un ar ddeg o forynion; fe’i galwyd yn Candida Wenefreda, Gwenffrewi Wen, am ddisgleirdeb ei doethineb, a bu farw yng Ngwytherin ar 24 Mehefin."),
    url=_WCD_URL, lang="en")
ADD["gwenffrewi"] = dict(en=[
    "## The Lives of Gwenffrewi",
    "Her story was written down more than once. A Latin Life of the late twelfth or early thirteenth century tells it, and part of it is in the Life of Saint Beuno. Robert, prior of Shrewsbury, wrote another between 1140 and 1167, whose oldest copy is in the Bodleian Library, and a Welsh Life, Buchedd Gwenfrewy, copied at the end of the sixteenth century, follows Robert’s.[[cite:lg3-wcd-gwenfrewy]]",
    "## Beuno’s cloak",
    "The Latin Life names her father as Tyfid son of Eiludd, who held three townships in Tegeingl. When Beuno left her, he asked her to send him every year a cloak of her own making. Each year it reached him by a wonder at the harbour of Sachlen, and no rain could wet it nor wind stir it, so that Beuno was called Casulsych, ‘dry cloak’.[[cite:lg3-wcd-gwenfrewy]]",
    "## White Gwenffrewi",
    "The same Life tells that she visited Rome, and that at a gathering of the saints of Wales she was chosen to lead eleven maidens. For the light of her wisdom she was called Candida Wenefreda, White Gwenffrewi, and she died at Gwytherin on 24 June.[[cite:lg3-wcd-gwenfrewy]]",
], cy=[
    "## Bucheddau Gwenffrewi",
    "Ysgrifennwyd ei hanes fwy nag unwaith. Mae Buchedd Ladin o ddiwedd y ddeuddegfed ganrif neu ddechrau’r drydedd ganrif ar ddeg yn ei adrodd, ac mae rhan ohono ym Muchedd Sant Beuno. Ysgrifennodd Robert, prior Amwythig, un arall rhwng 1140 a 1167, y mae ei chopi hynaf yn Llyfrgell Bodley, ac mae Buchedd Gymraeg, Buchedd Gwenfrewy, a gopïwyd ar ddiwedd yr unfed ganrif ar bymtheg, yn dilyn un Robert.[[cite:lg3-wcd-gwenfrewy]]",
    "## Mantell Beuno",
    "Mae’r Fuchedd Ladin yn enwi ei thad yn Tyfid fab Eiludd, a ddaliai dair tref yn Nhegeingl. Pan adawodd Beuno hi, gofynnodd iddi anfon iddo bob blwyddyn fantell o’i gwaith ei hun. Bob blwyddyn fe’i cyrhaeddai drwy wyrth yn harbwr Sachlen, ac ni allai glaw ei gwlychu na gwynt ei chyffwrdd, fel y galwyd Beuno yn Gasulsych, ‘mantell sych’.[[cite:lg3-wcd-gwenfrewy]]",
    "## Gwenffrewi Wen",
    "Mae’r un Fuchedd yn adrodd iddi ymweld â Rhufain, ac iddi gael ei dewis, mewn cynulliad o saint Cymru, i arwain un ar ddeg o forynion. Am oleuni ei doethineb fe’i galwyd yn Candida Wenefreda, Gwenffrewi Wen, a bu farw yng Ngwytherin ar 24 Mehefin.[[cite:lg3-wcd-gwenfrewy]]",
])

# ---------------------------------------------------------------- Dwynwen
CITES["lg3-lbs-dwynwen"] = dict(short=("Lives of the British Saints", "Lives of the British Saints"),
    t="The Lives of the British Saints, vol. II, pp. 387–391: S. Dwyn or Dwynwen, Virgin",
    by=("S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, 1908 (Internet Archive)",
        "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1908 (Internet Archive)"),
    note=("Her name in the oldest list of Brychan’s children (the Vespasian Cognatio) is Dwyn, kept in Llanddwyn and Porthddwyn, her church and port; Dwynwen is Dwyn Wen, ‘the Blessed Dwyn’; Latinised Donwenna, and a figure of her with that name was once in a window of the choir of Bangor Cathedral. Sir Dafydd Trefor, in the late fifteenth century, wrote a cywydd to ‘the holy maid of Brycheiniog’, describing her church, statue, sanctuary and the miracles at her wells, with young men and maidens and the sick flocking there with candles and offerings; in the time of Henry VIII and before, Llanddwyn was one of the richest prebends in Wales. In the Tresillian dingle between Llantwit Major and St Donat’s is the Cave of Dwynwen, where people threw a pebble over its natural arch, her Bow of Destiny, to learn when they would marry. In 1903 a cross about 14 feet high was raised on the island to commemorate her.",
          "Ei henw yn y rhestr hynaf o blant Brychan (y Cognatio Vespasian) yw Dwyn, a gedwir yn Llanddwyn a Phorthddwyn, ei heglwys a’i phorthladd; Dwynwen yw Dwyn Wen, ‘y Fendigaid Dwyn’; yn Lladin Donwenna, a bu llun ohoni dan yr enw hwnnw mewn ffenestr yng nghôr Eglwys Gadeiriol Bangor. Ysgrifennodd Syr Dafydd Trefor, ddiwedd y bymthegfed ganrif, gywydd i ‘santes forwyn Brycheiniog’, yn disgrifio ei heglwys, ei delw, ei noddfa a’r gwyrthiau wrth ei ffynhonnau, gyda llanciau a llancesau a chleifion yn tyrru yno gyda chanhwyllau ac offrymau; yn oes Harri VIII a chynt roedd Llanddwyn yn un o brebendau cyfoethocaf Cymru. Yng nghwm Tresilian rhwng Llanilltud Fawr a Sain Dunwyd mae Ogof Dwynwen, lle y taflai pobl garreg dros ei bwa naturiol, ei Bwa Tynged, i wybod pa bryd y priodent. Yn 1903 codwyd croes tua 14 troedfedd o uchder ar yr ynys er cof amdani."),
    url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt#from=750000", lang="en")
ADD["dwynwen"] = dict(en=[
    "## Dwyn the Blessed",
    "In the oldest list of Brychan’s children, the Cognatio, her name is Dwyn, as it still is in Llanddwyn and Porthddwyn, her church and her harbour. Dwynwen is Dwyn Wen, ‘the blessed Dwyn’. In Latin she was Donwenna, and a window in the choir of Bangor Cathedral once showed her under that name.[[cite:lg3-lbs-dwynwen]]",
    "## Sir Dafydd Trefor’s poem",
    "In the late fifteenth century Sir Dafydd Trefor wrote a cywydd to ‘the holy maid of Brycheiniog’. He describes her church, her image and the wonders at her wells, and the young men and maidens and the sick who came in great numbers, bearing candles and offerings. By the time of Henry VIII, Llanddwyn was one of the richest prebends in Wales.[[cite:lg3-lbs-dwynwen]]",
    "## Her cave in Glamorgan",
    "Dwynwen was honoured in the south too. In the Tresilian dingle, between Llanilltud Fawr and Sain Dunwyd, a great sea cave bears her name, where people once threw a pebble over its natural arch, her Bow of Destiny, to learn when they would marry. In 1903 a cross some fourteen feet high was raised on Llanddwyn in her memory.[[cite:lg3-lbs-dwynwen]]",
], cy=[
    "## Dwyn Wen",
    "Yn y rhestr hynaf o blant Brychan, y Cognatio, ei henw yw Dwyn, fel y mae o hyd yn Llanddwyn a Phorthddwyn, ei heglwys a’i phorthladd. Dwynwen yw Dwyn Wen, ‘y fendigaid Dwyn’. Yn Lladin Donwenna oedd hi, a bu ffenestr yng nghôr Eglwys Gadeiriol Bangor unwaith yn ei dangos dan yr enw hwnnw.[[cite:lg3-lbs-dwynwen]]",
    "## Cywydd Syr Dafydd Trefor",
    "Ddiwedd y bymthegfed ganrif ysgrifennodd Syr Dafydd Trefor gywydd i ‘santes forwyn Brycheiniog’. Mae’n disgrifio ei heglwys, ei delw a’r rhyfeddodau wrth ei ffynhonnau, a’r llanciau, y llancesau a’r cleifion a ddeuai yno’n lluoedd, yn cario canhwyllau ac offrymau. Erbyn oes Harri VIII roedd Llanddwyn yn un o brebendau cyfoethocaf Cymru.[[cite:lg3-lbs-dwynwen]]",
    "## Ei hogof ym Morgannwg",
    "Câi Dwynwen ei hanrhydeddu yn y de hefyd. Yng nghwm Tresilian, rhwng Llanilltud Fawr a Sain Dunwyd, mae ogof fawr ar lan y môr yn dwyn ei henw, lle y taflai pobl gynt garreg dros ei bwa naturiol, ei Bwa Tynged, i wybod pa bryd y priodent. Yn 1903 codwyd croes tua phedair troedfedd ar ddeg o uchder ar Landdwyn er cof amdani.[[cite:lg3-lbs-dwynwen]]",
])

# ---------------------------------------------------------------- The two dragons
CITES["lg3-wcd-emrys"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Emrys Wledig", by=_WCD_BY,
    note=("In the Historia Brittonum the boy found for Vortigern’s tower says ‘I am called Ambrosius’, that is Embreis Guletic, and Vortigern gives him the citadel with all the kingdoms of the western side of Britain (§42); the same book calls Ambrosius ‘king among all the kings of the British nation’ (§48); the citadel is traditionally identified as Dinas Emrys in Snowdonia. Geoffrey of Monmouth kept the boy without a father but generally called him Merlinus, once ‘Merlinus who was also called Ambrosius’; Brut y Brenhinedd has Myrddin Emrys.",
          "Yn yr Historia Brittonum dywed y bachgen a gafwyd ar gyfer tŵr Gwrtheyrn ‘Ambrosius y’m gelwir’, sef Embreis Guletic, a rhydd Gwrtheyrn iddo’r gaer gyda holl deyrnasoedd ochr orllewinol Prydain (§42); mae’r un llyfr yn galw Ambrosius yn ‘frenin ymhlith holl frenhinoedd cenedl y Brytaniaid’ (§48); yn ôl traddodiad Dinas Emrys yn Eryri yw’r gaer. Cadwodd Sieffre o Fynwy’r bachgen heb dad ond ei alw gan amlaf yn Merlinus, unwaith ‘Merlinus a elwid hefyd Ambrosius’; mae gan Frut y Brenhinedd Myrddin Emrys."),
    url=_WCD_URL, lang="en")
CITES["lg3-lludd"] = dict(short=("Lludd and Llefelys", "Cyfranc Lludd a Llefelys"), t="The Adventure of Lludd and Llefelys (Cyfranc Lludd a Llefelys): the second plague",
    by=("translated by Lady Charlotte Guest, with notes by Mary Jones; Mary Jones’s library of old texts (maryjones.us)",
        "cyfieithiad yr Arglwyddes Charlotte Guest, gyda nodiadau Mary Jones; llyfrgell hen destunau Mary Jones (maryjones.us)"),
    note=("Lludd had the Island measured, found the central point in Oxford, and set there a pit with a cauldron of the best mead under a covering of satin; the two dragons fought, fell, drank the mead and slept; Lludd folded the covering round them and hid them in a stone chest (kistvaen) in the securest place he had in Snowdon, ‘after that this spot was called Dinas Emreis, but before that, Dinas Ffaraon’. The notes: the earliest independent copy is in the White Book of Rhydderch.",
          "Parodd Lludd fesur yr Ynys, cael y canolbwynt yn Rhydychen, a gosod yno bwll a phair o’r medd gorau dan orchudd o bali; ymladdodd y ddwy ddraig, syrthio, yfed y medd a chysgu; plygodd Lludd y gorchudd amdanynt a’u cuddio mewn cistfaen yn y lle diogelaf a oedd ganddo yn Eryri, ac wedi hynny gelwid y lle yn Ddinas Emrys, a chyn hynny yn Ddinas Ffaraon. Y nodiadau: mae’r copi annibynnol cynharaf yn Llyfr Gwyn Rhydderch."),
    url="https://maryjones.us/ctexts/lludd.html", lang="en")
ADD["dragons"] = dict(en=[
    "## Emrys Wledig",
    "In the Historia Brittonum the boy tells Gwrtheyrn, ‘I am called Ambrosius’, that is Emrys Wledig, and the king gives him the stronghold together with all the kingdoms of the western side of Britain. The same book calls Ambrosius ‘king among all the kings of the British nation’, and tradition places his stronghold at Dinas Emrys.[[cite:lg3-wcd-emrys]]",
    "## Myrddin Emrys",
    "Geoffrey of Monmouth kept the boy without a father but called him Merlinus, once ‘Merlinus who was also called Ambrosius’, and the Welsh Brut y Brenhinedd names him Myrddin Emrys.[[cite:lg3-wcd-emrys]]",
    "## Lludd’s dragons",
    "Another Welsh text, Cyfranc Lludd a Llefelys, kept in the White Book of Rhydderch, tells how the dragons first came to the hill. King Lludd had the island measured, found its centre at Oxford, and caught the two fighting dragons there with a cauldron of the best mead. When they slept he folded a covering of satin round them and hid them in a stone chest in the safest place he had in Eryri. Until then, it says, the place was called Dinas Ffaraon, and after that Dinas Emrys.[[cite:lg3-lludd]]",
], cy=[
    "## Emrys Wledig",
    "Yn yr Historia Brittonum dywed y bachgen wrth Wrtheyrn, ‘Ambrosius y’m gelwir’, sef Emrys Wledig, ac mae’r brenin yn rhoi iddo’r gaer ynghyd â holl deyrnasoedd ochr orllewinol Prydain. Mae’r un llyfr yn galw Ambrosius yn ‘frenin ymhlith holl frenhinoedd cenedl y Brytaniaid’, ac mae traddodiad yn gosod ei gaer yn Ninas Emrys.[[cite:lg3-wcd-emrys]]",
    "## Myrddin Emrys",
    "Cadwodd Sieffre o Fynwy’r bachgen heb dad ond ei alw’n Merlinus, ac unwaith yn ‘Merlinus a elwid hefyd Ambrosius’, ac mae Brut y Brenhinedd yn Gymraeg yn ei enwi’n Fyrddin Emrys.[[cite:lg3-wcd-emrys]]",
    "## Dreigiau Lludd",
    "Mae testun Cymraeg arall, Cyfranc Lludd a Llefelys, a gedwir yn Llyfr Gwyn Rhydderch, yn adrodd sut y daeth y dreigiau i’r bryn gyntaf. Parodd y Brenin Lludd fesur yr ynys, cael ei chanol yn Rhydychen, a dal y ddwy ddraig a ymladdai yno â phair o’r medd gorau. Pan gysgasant plygodd orchudd o bali amdanynt a’u cuddio mewn cistfaen yn y lle diogelaf a oedd ganddo yn Eryri. Hyd hynny, meddai, Dinas Ffaraon oedd enw’r lle, ac wedi hynny Dinas Emrys.[[cite:lg3-lludd]]",
])

# ---------------------------------------------------------------- Branwen
CITES["lg3-wcd-matholwch"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Matholwch", by=_WCD_BY,
    note=("Branwen bore Matholwch a son, Gwern; to appease Brân, Matholwch promised the kingship of Ireland to Gwern, and Brân accepted it, but war broke out again, and of the British host only seven survived. An early by-form of the name, Mallolwch, occurs in the fragment of ‘Branwen’ in Peniarth MS 6 and in Gogynfeirdd poetry; the name came to be used for any Irish king of old, as in the Life of St Collen.",
          "Ganed i Franwen a Matholwch fab, Gwern; i dawelu Brân, addawodd Matholwch frenhiniaeth Iwerddon i Wern, a derbyniodd Brân hynny, ond torrodd rhyfel allan eto, ac o lu’r Brytaniaid dim ond saith a oroesodd. Ceir ffurf gynnar ar yr enw, Mallolwch, yn y darn o ‘Branwen’ yn Llawysgrif Peniarth 6 ac yng ngwaith y Gogynfeirdd; daeth yr enw i’w ddefnyddio am unrhyw hen frenin Gwyddelig, fel ym Muchedd Sant Collen."),
    url=_WCD_URL, lang="en")
CITES["lg3-guest-head"] = dict(short=("The Second Branch (Guest)", "Yr Ail Gainc (Guest)"), t="Branwen the Daughter of Llyr (the Second Branch of the Mabinogi): the head of Bendigeidfran",
    by=("translated by Lady Charlotte Guest; Mary Jones’s library of old texts (maryjones.us)", "cyfieithiad yr Arglwyddes Charlotte Guest; llyfrgell hen destunau Mary Jones (maryjones.us)"),
    note=("Bendigeidfran bids them cut off his head and bury it in the White Mount in London, facing France; they feast seven years at Harlech while the birds of Rhiannon sing, then fourscore years at Gwales in Penfro, in a hall where they remember no sorrow, until Heilyn son of Gwynn opens the door towards Cornwall; the head is buried in the White Mount, and while it lay there no invasion came across the sea to the island; the branch ends with the blow given to Branwen, ‘the third unhappy blow of this island’.",
          "Mae Bendigeidfran yn gorchymyn torri ei ben a’i gladdu yn y Gwynfryn yn Llundain, a’i wyneb at Ffrainc; maent yn gwledda saith mlynedd yn Harlech tra cân adar Rhiannon, yna bedwar ugain mlynedd yng Ngwales ym Mhenfro, mewn neuadd lle nad ydynt yn cofio unrhyw ofid, nes i Heilyn fab Gwyn agor y drws tua Chernyw; claddir y pen yn y Gwynfryn, a thra bu yno ni ddaeth gormes dros y môr i’r ynys; mae’r gainc yn diweddu gyda’r bonclust a roddwyd i Franwen, y drydedd ergyd anffodus yn yr ynys hon."),
    url="https://maryjones.us/ctexts/branwen.html", lang="en")
ADD["branwen"] = dict(en=[
    "## Gwern",
    "Branwen’s son was Gwern. To make peace, Matholwch promised the kingship of Ireland to the boy, and Brân accepted it, but the war broke out again, and of the host of the Britons only seven came home.[[cite:lg3-wcd-matholwch]]",
    "## The head of Brân",
    "Brân told the seven to cut off his head and carry it to the White Mount in London, to be buried with its face towards France. On the way they feasted seven years at Harlech while the birds of Rhiannon sang to them, and fourscore years at Gwales in Penfro, in a hall where they remembered no sorrow, until Heilyn son of Gwyn opened the door that looked towards Cornwall. The head was buried in the White Mount, and while it lay there no invasion came across the sea to the island.[[cite:lg3-guest-head]]",
    "## Mallolwch",
    "An early form of the Irish king’s name, Mallolwch, is found in the fragment of Branwen in Peniarth MS 6 and in the poetry of the Gogynfeirdd, and in time the name was used for any Irish king of old, as in the Life of Saint Collen.[[cite:lg3-wcd-matholwch]]",
], cy=[
    "## Gwern",
    "Gwern oedd mab Branwen. I wneud heddwch, addawodd Matholwch frenhiniaeth Iwerddon i’r bachgen, a derbyniodd Brân hynny, ond torrodd y rhyfel allan eto, ac o lu’r Brytaniaid dim ond saith a ddaeth adref.[[cite:lg3-wcd-matholwch]]",
    "## Pen Brân",
    "Dywedodd Brân wrth y saith am dorri ei ben a’i gario i’r Gwynfryn yn Llundain, i’w gladdu a’i wyneb tua Ffrainc. Ar y ffordd buont yn gwledda saith mlynedd yn Harlech tra canai adar Rhiannon iddynt, a phedwar ugain mlynedd yng Ngwales ym Mhenfro, mewn neuadd lle nad oeddent yn cofio unrhyw ofid, nes i Heilyn fab Gwyn agor y drws a edrychai tua Chernyw. Claddwyd y pen yn y Gwynfryn, a thra bu yno ni ddaeth gormes dros y môr i’r ynys.[[cite:lg3-guest-head]]",
    "## Mallolwch",
    "Ceir ffurf gynnar ar enw brenin Iwerddon, Mallolwch, yn y darn o Franwen yn Llawysgrif Peniarth 6 ac yng ngwaith y Gogynfeirdd, ac ymhen amser defnyddiwyd yr enw am unrhyw hen frenin Gwyddelig, fel ym Muchedd Sant Collen.[[cite:lg3-wcd-matholwch]]",
])

# Five-minute read for Branwen (Ifan, 19 November 2026: Google quotes this page)
CITES["lg5-branwen"] = dict(short=("The Second Branch", "Yr Ail Gainc"), t="Branwen ferch Llŷr, the Second Branch of the Mabinogi, in Lady Charlotte Guest’s translation",
    by=("this site’s library, from Lady Charlotte Guest’s Mabinogion (1838–1849), with the Welsh of the Red Book of Hergest", "llyfrgell y wefan hon, o Mabinogion yr Arglwyddes Charlotte Guest (1838–1849), gyda Chymraeg Llyfr Coch Hergest"),
    note=("Matholwch is paid for his horses with horses and then with colts, so that the commot was called Talebolion; Bendigeidfran adds a cauldron in which a slain man is made whole by the next day, though he cannot speak; it came from Llasar Llaes Gyfnewid and his wife Cymidei Cymeinfoll, who escaped from the Iron House in Ireland; the starling finds Bendigeidfran at Caer Seiont in Arfon; seven men are left in Edeirnion with Caradog son of Brân as their chief; Efnysien lies among the Irish dead, is cast into the cauldron and stretches himself until it breaks in four pieces and his heart bursts; the seven who came home were Pryderi, Manawydan, Glifieu son of Taran, Taliesin, Ynawg, Gruddieu son of Muriel and Heilyn son of Gwyn Hen; Branwen is buried in a four-sided grave on the bank of the Alaw; five pregnant women in a cave bear five sons, who share the land between them, and from that partition come the five divisions of Ireland.",
          "Telir i Fatholwch am ei feirch â meirch ac yna ag ebolion, fel y galwyd y cwmwd yn Dal-y-bolion; mae Bendigeidfran yn ychwanegu pair y daw gŵr a laddwyd ohono’n holliach drannoeth, ond heb ei leferydd; daeth gan Lasar Llaes Gyfnewid a’i wraig Cymidei Cymeinfoll, a ddihangodd o’r Tŷ Haearn yn Iwerddon; mae’r drudwy’n cael Bendigeidfran yng Nghaer Seiont yn Arfon; gadewir saith gŵr yn Edeirnion a Charadog fab Brân yn ben arnynt; mae Efnysien yn gorwedd ymysg meirw’r Gwyddyl, yn cael ei daflu i’r pair ac yn ymestyn nes ei dorri’n bedwar darn a thorri ei galon ei hun; y saith a ddaeth adref oedd Pryderi, Manawydan, Glifieu eil Taran, Taliesin, Ynawg, Gruddieu fab Muriel a Heilyn fab Gwyn Hen; claddir Branwen mewn bedd petryal ar lan Alaw; mae pum gwraig feichiog mewn ogof yn esgor ar bum mab, sy’n rhannu’r tir rhyngddynt, ac o’r rhannu hwnnw y daw pum rhan Iwerddon."),
    url="https://historyofwales.cymru/en/library/mabinogion-branwen", url_cy="https://historyofwales.cymru/cy/llyfrgell/mabinogion-branwen")
ADD["branwen"]["en"] += [
    "## Talebolion",
    "When Efnysien’s insult was paid for, Matholwch was given a sound horse for every one that had been spoiled, and when the trained horses ran out he was paid in colts. From then on, the Second Branch says, that commot of Ynys Môn was called Talebolion, the payment of colts, and the name lives on in the old commot of Talybolion in the north-west of the island.[[cite:lg5-branwen]]",
    "## The cauldron of rebirth",
    "Brân added a greater gift: a cauldron in which a man slain one day would be whole again the next, though he would never regain his speech. It had come to him from Llasar Llaes Gyfnewid and his wife Cymidei Cymeinfoll, a giant pair who had come out of a lake in Ireland and escaped the Iron House there when it was heated red around them.[[cite:lg5-branwen]]",
    "## The starling at Caer Seiont",
    "Branwen’s starling flew over the sea and found her brother at Caer Seiont in Arfon, the old Roman fort above Caernarfon. It settled on his shoulder and ruffled its feathers until the letter under its wing was seen. Brân summoned the men of the island, and seven were left at home in Edeirnion to keep it, with his son Caradog as their chief.[[cite:lg5-branwen]]",
    "## A forest on the sea",
    "It was not far across the sea, the Second Branch says, and Brân waded through the shallows with the provisions on his own back. Matholwch’s swineherds ran to their lord with marvellous news: a forest was moving on the sea where no tree had ever stood, and beside it a great mountain with a high ridge and a lake on each side of it. Only Branwen could tell them what it was. The forest, she said, was the masts and yards of the ships of the Island of the Mighty, and the mountain was her brother Brân, wading through the shallows, for no ship could hold him; the ridge was his nose and the two lakes were his eyes.[[cite:lg5-branwen]]",
    "## Efnysien’s last deed",
    "In the war the Irish cast their dead into the cauldron each night, and the dead rose again to fight. Efnysien saw that the men of the Island of the Mighty were not rising, and grieved that he had brought them to it. He lay down among the Irish dead and was thrown into the cauldron, and there he stretched himself until the cauldron broke into four pieces, and his own heart burst with it. Only because of that, the Second Branch says, did the Britons win what success they had.[[cite:lg5-branwen]]",
    "## The seven who came home",
    "The seven who came home with the head of Brân were Pryderi, Manawydan, Glifieu son of Taran, Taliesin, Ynawg, Gruddieu son of Muriel and Heilyn son of Gwyn Hen. Taliesin, the great poet of the Britons, is among them. Branwen came ashore with them at Aber Alaw, and there they made her a four-sided grave.[[cite:lg5-branwen]]",
    "## The five mothers of Ireland",
    "In Ireland only five women were left alive, all with child, hiding in a cave in the wilderness. Each bore a son on the same night. The five sons grew up, peopled the land again and shared it out between them, and from that sharing, the Second Branch says, come the five divisions of Ireland. On the old battlefields they found gold and silver, and grew rich.[[cite:lg5-branwen]]",
]
ADD["branwen"]["cy"] += [
    "## Tal-y-bolion",
    "Pan dalwyd am sarhad Efnysien, cafodd Matholwch farch iach am bob un a ddifethwyd, a phan ddarfu’r meirch dof talwyd iddo ag ebolion. O hynny ymlaen, medd yr Ail Gainc, galwyd y cwmwd hwnnw ym Môn yn Dal-ebolion, a deil yr enw yn hen gwmwd Talybolion yng ngogledd-orllewin yr ynys.[[cite:lg5-branwen]]",
    "## Pair y Dadeni",
    "Ychwanegodd Brân rodd fwy: pair y deuai gŵr a laddwyd un diwrnod ohono’n holliach drannoeth, er na châi ei leferydd yn ôl byth. Daeth iddo gan Lasar Llaes Gyfnewid a’i wraig Cymidei Cymeinfoll, pâr anferth a ddaeth allan o lyn yn Iwerddon ac a ddihangodd o’r Tŷ Haearn yno pan wnaed ef yn eirias o’u cwmpas.[[cite:lg5-branwen]]",
    "## Y drudwy yng Nghaer Seiont",
    "Hedodd drudwy Branwen dros y môr a chael ei brawd yng Nghaer Seiont yn Arfon, yr hen gaer Rufeinig uwchben Caernarfon. Disgynnodd ar ei ysgwydd a chrychu ei blu nes gweld y llythyr dan ei adain. Galwodd Brân wŷr yr ynys ynghyd, a gadawyd saith gartref yn Edeirnion i’w gwarchod, a’i fab Caradog yn ben arnynt.[[cite:lg5-branwen]]",
    "## Coedwig ar y môr",
    "Nid oedd yn bell dros y môr, medd yr Ail Gainc, a cherddodd Brân drwy’r bas a’r lluniaeth ar ei gefn ei hun. Rhedodd meichiaid Matholwch at eu harglwydd gyda newyddion rhyfedd: roedd coedwig yn symud ar y môr lle na safodd coeden erioed, ac wrth ei hymyl fynydd mawr a chrib uchel arno a llyn bob ochr i’r grib. Dim ond Branwen a allai ddweud wrthynt beth ydoedd. Hwylbrennau a hwyliathau llongau Ynys y Cedyrn oedd y goedwig, meddai, a’r mynydd oedd ei brawd Brân, yn cerdded drwy’r bas, gan na allai unrhyw long ei ddal; ei drwyn oedd y grib a’i ddau lygad oedd y llynnoedd.[[cite:lg5-branwen]]",
    "## Gweithred olaf Efnysien",
    "Yn y rhyfel taflai’r Gwyddyl eu meirw i’r pair bob nos, a chodai’r meirw eto i ymladd. Gwelodd Efnysien nad oedd gwŷr Ynys y Cedyrn yn codi, a gofidiodd mai ef a’u dygodd i’r fath gyfyngder. Gorweddodd ymysg meirw’r Gwyddyl a chael ei daflu i’r pair, ac yno ymestynnodd nes i’r pair dorri’n bedwar darn, a thorrodd ei galon ei hun gydag ef. Dim ond oherwydd hynny, medd yr Ail Gainc, y cafodd y Brytaniaid y llwyddiant a gawsant.[[cite:lg5-branwen]]",
    "## Y saith a ddaeth adref",
    "Y saith a ddaeth adref gyda phen Brân oedd Pryderi, Manawydan, Glifieu eil Taran, Taliesin, Ynawg, Gruddieu fab Muriel a Heilyn fab Gwyn Hen. Mae Taliesin, bardd mawr y Brytaniaid, yn eu plith. Daeth Branwen i’r lan gyda hwy yn Aber Alaw, ac yno gwnaethant iddi fedd petryal.[[cite:lg5-branwen]]",
    "## Pum mam Iwerddon",
    "Yn Iwerddon dim ond pum gwraig a adawyd yn fyw, pob un yn feichiog, yn cuddio mewn ogof yn y diffeithwch. Ganed mab i bob un yr un noson. Tyfodd y pum mab, ail-boblogi’r wlad a’i rhannu rhyngddynt, ac o’r rhannu hwnnw, medd yr Ail Gainc, y daw pum rhan Iwerddon. Ar yr hen feysydd brwydr cawsant aur ac arian, a dod yn gyfoethog.[[cite:lg5-branwen]]",
]

# ---------------------------------------------------------------- Twm Siôn Cati
CITES["lg3-dc-twm"] = dict(short=("Discover Ceredigion", "Darganfod Ceredigion"), t="Tregaron and area: Twm Sion Cati",
    by=("Ceredigion County Council tourism, Discover Ceredigion", "Twristiaeth Cyngor Sir Ceredigion, Darganfod Ceredigion"),
    note=("Twm Siôn Cati is a popular Welsh hero similar to Robin Hood, said to have used his wit and bravery to outsmart gentry and crooks alike, and for his kindness to the poor; late in life he married a widowed heiress, was appointed Justice of the Peace and became a respected historian and genealogist; the Ceredigion author T. Llew Jones wrote about his adventures, and the 1970s BBC television series Hawkmoor was based on them; a copy of his will can be seen at the Tregaron Heritage Centre.",
          "Mae Twm Siôn Cati yn arwr Cymreig poblogaidd tebyg i Robin Hood, y dywedir iddo ddefnyddio ei ddawn a’i ddewrder i drechu’r bonedd a’r twyllwyr fel ei gilydd, ac am ei garedigrwydd i’r tlodion; yn hwyr yn ei oes priododd aeres weddw, fe’i penodwyd yn Ynad Heddwch a daeth yn hanesydd ac achydd uchel ei barch; ysgrifennodd awdur o Geredigion, T. Llew Jones, am ei anturiaethau, a seiliwyd y gyfres deledu BBC Hawkmoor yn y 1970au arnynt; gellir gweld copi o’i ewyllys yng Nghanolfan Dreftadaeth Tregaron."),
    url="https://www.discoverceredigion.wales/areas-of-ceredigion/cambrian-mountains/communities-of-the-cambrian-mountains/tregaron-and-area/", lang="en")
CITES["lg3-lewis-tregaron"] = dict(short=("Lewis, Topographical Dictionary (1849)", "Lewis, Topographical Dictionary (1849)"), t="A Topographical Dictionary of Wales: Tregaron",
    by=("Samuel Lewis, London, 1849 (British History Online)", "Samuel Lewis, Llundain, 1849 (British History Online)"),
    note=("Thomas Jones, a Welsh antiquary and poet who flourished about the start of the seventeenth century, was born at a house called Porth Fynnon, a little to the east of Tregaron; tradition knows him as Twm Siôn Catti; he married the heiress of Ystrad-ffin by an ingenious stratagem and was afterwards appointed sheriff of the county.",
          "Ganed Thomas Jones, hynafiaethydd a bardd o Gymro a flodeuai tua dechrau’r ail ganrif ar bymtheg, mewn tŷ o’r enw Porth Ffynnon, ychydig i’r dwyrain o Dregaron; mae traddodiad yn ei adnabod fel Twm Siôn Cati; priododd aeres Ystrad-ffin drwy ystryw gyfrwys ac fe’i penodwyd wedyn yn siryf y sir."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp396-405", lang="en")
ADD["twm"] = dict(en=[
    "## Twm in the records",
    "In 1559 the records name him ‘Thomas Johns alias Catty’. He died in 1609 and his will was proved at Carmarthen, and a copy of it can be seen today at the Tregaron Heritage Centre.[[cite:pt-twm-dwb,lg3-dc-twm]]",
    "## A gentleman of Tregaron",
    "Samuel Lewis, in his Topographical Dictionary of Wales of 1849, wrote of Thomas Jones as a Welsh antiquary and poet, born at Porth Ffynnon, a little to the east of Tregaron. Tradition held, Lewis wrote, that he won the heiress of Ystrad-ffin by an ingenious stratagem and was afterwards made sheriff of the county. Late in life he became a Justice of the Peace and a respected historian and genealogist.[[cite:lg3-lewis-tregaron,lg3-dc-twm]]",
    "## The Robin Hood of Wales",
    "In Ceredigion he is remembered as a Welsh hero like Robin Hood, who used his wit and his courage to outsmart the gentry and the cheats alike, and was kind to the poor. The Ceredigion author T. Llew Jones wrote of his adventures, and the BBC television series Hawkmoor, made in the 1970s, was based on them.[[cite:lg3-dc-twm]]",
], cy=[
    "## Twm yn y cofnodion",
    "Yn 1559 mae’r cofnodion yn ei enwi’n ‘Thomas Johns alias Catty’. Bu farw yn 1609 a phrofwyd ei ewyllys yng Nghaerfyrddin, a gellir gweld copi ohoni heddiw yng Nghanolfan Dreftadaeth Tregaron.[[cite:pt-twm-dwb,lg3-dc-twm]]",
    "## Bonheddwr o Dregaron",
    "Ysgrifennodd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1849, am Thomas Jones fel hynafiaethydd a bardd o Gymro, a aned ym Mhorth Ffynnon, ychydig i’r dwyrain o Dregaron. Yn ôl traddodiad, meddai Lewis, enillodd aeres Ystrad-ffin drwy ystryw gyfrwys ac fe’i gwnaed wedyn yn siryf y sir. Yn hwyr yn ei oes daeth yn Ynad Heddwch ac yn hanesydd ac achydd uchel ei barch.[[cite:lg3-lewis-tregaron,lg3-dc-twm]]",
    "## Robin Hood Cymru",
    "Yng Ngheredigion fe’i cofir fel arwr Cymreig tebyg i Robin Hood, a ddefnyddiai ei ddawn a’i ddewrder i drechu’r bonedd a’r twyllwyr fel ei gilydd, ac a oedd yn garedig wrth y tlodion. Ysgrifennodd awdur o Geredigion, T. Llew Jones, am ei anturiaethau, a seiliwyd y gyfres deledu BBC Hawkmoor, a wnaed yn y 1970au, arnynt.[[cite:lg3-dc-twm]]",
])

# ---------------------------------------------------------------- Gelert
CITES["lg3-wcd-celert"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Celert", by=_WCD_BY,
    note=("In a charter of the abbey of Beddgelert of the time of Llywelyn the Great the place is called ‘Beth Kellarth’ (John Rhys); Edward Jones, in the first edition of his Musical and Poetical Relicks of the Welsh Bards, 1784, p. 40, quoted a stanza: ‘Buried is the skilful Cylart / In the borders of Eifionydd; / A dinner ready for his huntsman / He would produce on the day of the stag-hunt.’",
          "Mewn siarter o abaty Beddgelert o oes Llywelyn Fawr gelwir y lle yn ‘Beth Kellarth’ (John Rhŷs); dyfynnodd Edward Jones, yn argraffiad cyntaf ei Musical and Poetical Relicks of the Welsh Bards, 1784, t. 40, bennill: claddwyd y medrus Gylart yng nghyffiniau Eifionydd; byddai’n darparu cinio parod i’w heliwr ar ddydd hela’r carw."),
    url=_WCD_URL, lang="en")
CITES["lg3-monastic-beddgelert"] = dict(short=_MONASTIC, t="Beddgelert (Priory): timeline", by=("Monastic Wales database", "Cronfa ddata Monastic Wales"),
    note=("1258: the prior of Beddgelert, with the prior of Penmon and the abbots of Bardsey and Aberconwy, witnessed Llywelyn ap Gruffudd’s charter pledging his protection to Maredudd ap Rhys; 11 March 1269: Llywelyn ap Gruffudd exchanged lands with the prior and convent, giving them lands nearer the priory; from about 1286 the house was called the priory of the Valley of St Mary of Snowdon; about 1406 the prior of Beddgelert, Matheus, was among those who supported Owain Glyndŵr, and was outlawed by Henry IV.",
          "1258: tystiodd prior Beddgelert, gyda phrior Penmon ac abadau Enlli ac Aberconwy, i siarter Llywelyn ap Gruffudd yn addo ei nawdd i Faredudd ap Rhys; 11 Mawrth 1269: cyfnewidiodd Llywelyn ap Gruffudd diroedd â’r prior a’r gymuned, gan roi iddynt diroedd yn nes at y priordy; o tua 1286 gelwid y tŷ yn briordy Dyffryn y Santes Fair yn Eryri; tua 1406 roedd prior Beddgelert, Matheus, ymhlith cefnogwyr Owain Glyndŵr, a chyhoeddwyd ef yn herwr gan Harri IV."),
    url="https://monasticwales.org/site/42", lang="en")
ADD["gelert"] = dict(en=[
    "## Cylart in the borders of Eifionydd",
    "In a charter of the priory from the time of Llywelyn the Great the place is called Beth Kellarth. In 1784 Edward Jones printed an old verse in his Musical and Poetical Relicks of the Welsh Bards: ‘Buried is the skilful Cylart in the borders of Eifionydd; a dinner ready for his huntsman he would produce on the day of the stag-hunt.’[[cite:lg3-wcd-celert]]",
    "## The priory and the princes",
    "The priory stood close to the princes of Gwynedd. In 1258 its prior witnessed a charter of Llywelyn ap Gruffudd beside the abbots of Bardsey and Aberconwy, and in 1269 Llywelyn exchanged lands with the canons, giving them lands nearer their house. From about 1286 it was called the priory of the Valley of St Mary of Snowdon, and about 1406 its prior, Matheus, stood with Owain Glyndŵr and was outlawed by Henry IV for it.[[cite:lg3-monastic-beddgelert]]",
], cy=[
    "## Cylart yng nghyffiniau Eifionydd",
    "Mewn siarter o’r priordy o oes Llywelyn Fawr gelwir y lle yn Beth Kellarth. Yn 1784 argraffodd Edward Jones hen bennill yn ei Musical and Poetical Relicks of the Welsh Bards: claddwyd y medrus Gylart yng nghyffiniau Eifionydd, a byddai’n darparu cinio parod i’w heliwr ar ddydd hela’r carw.[[cite:lg3-wcd-celert]]",
    "## Y priordy a’r tywysogion",
    "Safai’r priordy’n agos at dywysogion Gwynedd. Yn 1258 tystiodd ei brior i siarter gan Llywelyn ap Gruffudd ochr yn ochr ag abadau Enlli ac Aberconwy, ac yn 1269 cyfnewidiodd Llywelyn diroedd â’r canoniaid, gan roi iddynt diroedd yn nes at eu tŷ. O tua 1286 fe’i gelwid yn briordy Dyffryn y Santes Fair yn Eryri, a thua 1406 safodd ei brior, Matheus, gydag Owain Glyndŵr a chyhoeddwyd ef yn herwr gan Harri IV am hynny.[[cite:lg3-monastic-beddgelert]]",
])

# ---------------------------------------------------------------- Owain Glyndŵr
CITES["lg3-bradley-wander"] = dict(short=_BRADLEY, t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapter on 1406 (pp. 280–281)", by=_BRADLEY_BY,
    note=("All old writers agree on a pause in the midst of Glyndŵr’s career, about 1405 or 1406, when he went about the country alone and in disguise, perhaps to learn the feelings of the people; a cave near the mouth of the Dysynni between Tywyn and Llwyngwril is shown where he was hidden for a time by a friendly native; upon the breast of Moel Hebog another hiding place is connected with his name; a manuscript of the Mostyn collection tells of the abbot of Valle Crucis meeting him alone early one morning on the Berwyn and telling him he had risen a hundred years too soon.",
          "Mae’r hen awduron i gyd yn cytuno ar saib yng nghanol gyrfa Glyndŵr, tua 1405 neu 1406, pan âi o amgylch y wlad ar ei ben ei hun ac mewn cuddwisg, efallai i ddysgu teimladau’r bobl; dangosir ogof ger aber afon Dysynni rhwng Tywyn a Llwyngwril lle cuddiwyd ef am dro gan un o’r brodorion cyfeillgar; ar fron Moel Hebog mae cuddfan arall yn dwyn ei enw; mae llawysgrif o gasgliad Mostyn yn adrodd i abad Glyn y Groes ei gyfarfod ar ei ben ei hun yn fore ar y Berwyn a dweud wrtho iddo godi gan mlynedd yn rhy gynnar."),
    url=_BRADLEY_URL, lang="en")
CITES["lg3-bradley-kentchurch"] = dict(short=_BRADLEY, t="Owen Glyndwr and the Last Struggle for Welsh Independence, chapter XI: Last years of Owen’s life (pp. 303–305)", by=_BRADLEY_BY,
    note=("The most generally accepted tradition of his last years pictures him resting quietly at the home of one or other of his married daughters in Herefordshire; Monnington and Kentchurch both claim the honour; at Kentchurch Court, where his daughter Alice lived with her husband (Thomas) Scudamore, a tower is still cherished as his lodging; the people of Monnington maintain that his dust lies in their churchyard.",
          "Mae’r traddodiad a dderbynnir amlaf am ei flynyddoedd olaf yn ei ddarlunio’n gorffwys yn dawel yng nghartref un o’i ferched priod yn Swydd Henffordd; mae Monnington a Kentchurch ill dwy’n hawlio’r anrhydedd; yn Llys Kentchurch, lle bu ei ferch Alys yn byw gyda’i gŵr (Thomas) Scudamore, mae tŵr yn cael ei drysori o hyd fel ei lety; mae pobl Monnington yn dal mai yn eu mynwent hwy y gorwedd ei lwch."),
    url=_BRADLEY_URL, lang="en")
ADD["owain"] = dict(en=[
    "## His hiding places",
    "A. G. Bradley, who wrote Owain’s life in 1901, found that all the old writers agree on a time, about 1405 or 1406, when Owain went about the country alone and in disguise. A cave near the mouth of the Dysynni, between Tywyn and Llwyngwril, is shown as a place where a friendly local man hid him, and another hiding place on the breast of Moel Hebog bears his name. The meeting with the abbot of Glyn y Groes on the Berwyn comes from a manuscript of the Mostyn collection.[[cite:lg3-bradley-wander]] The prior of Beddgelert in those years, Matheus, stood with Owain and was outlawed by Henry IV for it.[[cite:lg3-monastic-beddgelert]]",
    "## Kentchurch and Monnington",
    "The best-known tradition of his last years, Bradley wrote, is that he lived quietly at the home of one of his married daughters in Herefordshire. At Kentchurch Court, where his daughter Alice lived with her husband Thomas Scudamore, a tower is still cherished as his lodging, and the people of Monnington hold that he lies in their churchyard.[[cite:lg3-bradley-kentchurch]]",
], cy=[
    "## Ei guddfannau",
    "Gwelodd A. G. Bradley, a ysgrifennodd hanes bywyd Owain yn 1901, fod yr hen awduron i gyd yn cytuno ar gyfnod, tua 1405 neu 1406, pan âi Owain o amgylch y wlad ar ei ben ei hun ac mewn cuddwisg. Dangosir ogof ger aber afon Dysynni, rhwng Tywyn a Llwyngwril, fel lle y cuddiodd gŵr lleol cyfeillgar ef, ac mae cuddfan arall ar fron Moel Hebog yn dwyn ei enw. Daw’r cyfarfod ag abad Glyn y Groes ar y Berwyn o lawysgrif yng nghasgliad Mostyn.[[cite:lg3-bradley-wander]] Safodd prior Beddgelert yn y blynyddoedd hynny, Matheus, gydag Owain a chyhoeddwyd ef yn herwr gan Harri IV am hynny.[[cite:lg3-monastic-beddgelert]]",
    "## Kentchurch a Monnington",
    "Y traddodiad mwyaf adnabyddus am ei flynyddoedd olaf, meddai Bradley, yw iddo fyw’n dawel yng nghartref un o’i ferched priod yn Swydd Henffordd. Yn Llys Kentchurch, lle bu ei ferch Alys yn byw gyda’i gŵr Thomas Scudamore, mae tŵr yn cael ei drysori o hyd fel ei lety, ac mae pobl Monnington yn dal mai yn eu mynwent hwy y gorwedd.[[cite:lg3-bradley-kentchurch]]",
])

# ---------------------------------------------------------------- Taliesin
CITES["lg3-wcd-taliesin"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Elffin ap Gwyddno Garanhir; Gwion Bach", by=_WCD_BY,
    note=("The earliest extant version of Hanes Taliesin is by Elis Gruffydd in his Chronicle (mid sixteenth century); in the version of Peniarth MS 11 Gwion Bach is the son of a yeoman of Llanfair Caereinion in Powys. Gwyddno had a weir which gave an exceptionally good harvest of fish once a year, on the strand between the Dyfi and Aberystwyth near Gwyddno’s castle in one version, on the shore of the Conwy in another. Elffin took the boy home and nurtured him; later at the court of Maelgwn at Degannwy he boasted that his bard was as good as the king’s; Taliesin came, confounded Maelgwn’s bards and won Elffin’s release. The Book of Taliesin: ‘I came to Degannwy to contend / With Maelgwn of greatest prerogatives; / I set free my lord in the presence of goodmen, / Elphin, chief of nobles’ (Morris-Jones’s translation); several of the Gogynfeirdd refer to the contest.",
          "Y fersiwn cynharaf sydd ar glawr o Hanes Taliesin yw un Elis Gruffydd yn ei Gronicl (canol yr unfed ganrif ar bymtheg); yn fersiwn Llawysgrif Peniarth 11 mae Gwion Bach yn fab i iwmon o Lanfair Caereinion ym Mhowys. Roedd gan Wyddno gored a roddai helfa eithriadol o bysgod unwaith y flwyddyn, ar y traeth rhwng Dyfi ac Aberystwyth ger castell Gwyddno mewn un fersiwn, ar lan afon Conwy mewn un arall. Aeth Elffin â’r bachgen adref a’i fagu; yn ddiweddarach yn llys Maelgwn yn Negannwy ymffrostiodd fod ei fardd cystal â bardd y brenin; daeth Taliesin, trechu beirdd Maelgwn ac ennill rhyddid Elffin. Llyfr Taliesin: daeth y bardd i Ddegannwy i ymryson â Maelgwn a rhyddhau ei arglwydd Elffin; mae nifer o’r Gogynfeirdd yn cyfeirio at yr ymryson."),
    url=_WCD_URL, lang="en")
ADD["taliesin"] = dict(en=[
    "## Hanes Taliesin",
    "The oldest known telling of the story of Gwion Bach is in the Chronicle of Elis Gruffydd, written in the middle of the sixteenth century. Another, in Peniarth MS 11, makes Gwion the son of a yeoman of Llanfair Caereinion in Powys. Gwyddno’s weir, which gave a great catch of fish once a year, stood on the strand between the Dyfi and Aberystwyth, near Gwyddno’s castle, in one telling, and on the shore of the Conwy in another.[[cite:lg3-wcd-taliesin]]",
    "## At the court of Maelgwn",
    "Elffin raised the boy, and later, at the court of Maelgwn at Degannwy, he boasted that his bard was as good as the king’s. Taliesin came, outdid Maelgwn’s bards and won Elffin’s freedom. A poem in the Book of Taliesin tells it in the poet’s own voice: ‘I came to Degannwy to contend with Maelgwn of greatest prerogatives; I set free my lord in the presence of goodmen, Elphin, chief of nobles.’ Several of the Gogynfeirdd, the poets of the princes, sang of the contest too.[[cite:lg3-wcd-taliesin]]",
], cy=[
    "## Hanes Taliesin",
    "Mae’r adroddiad hynaf y gwyddys amdano o hanes Gwion Bach yng Nghronicl Elis Gruffydd, a ysgrifennwyd yng nghanol yr unfed ganrif ar bymtheg. Mae un arall, yn Llawysgrif Peniarth 11, yn gwneud Gwion yn fab i iwmon o Lanfair Caereinion ym Mhowys. Safai cored Gwyddno, a roddai helfa fawr o bysgod unwaith y flwyddyn, ar y traeth rhwng Dyfi ac Aberystwyth, ger castell Gwyddno, mewn un adroddiad, ac ar lan afon Conwy mewn un arall.[[cite:lg3-wcd-taliesin]]",
    "## Yn llys Maelgwn",
    "Magodd Elffin y bachgen, ac yn ddiweddarach, yn llys Maelgwn yn Negannwy, ymffrostiodd fod ei fardd cystal â bardd y brenin. Daeth Taliesin, rhagori ar feirdd Maelgwn ac ennill rhyddid Elffin. Mae cerdd yn Llyfr Taliesin yn ei adrodd yn llais y bardd ei hun: daeth i Ddegannwy i ymryson â Maelgwn, y mwyaf ei uchelfraint, a rhyddhau ei arglwydd yng ngŵydd gwŷr da, Elffin, pennaf o’r bonedd. Canodd nifer o’r Gogynfeirdd, beirdd y tywysogion, am yr ymryson hefyd.[[cite:lg3-wcd-taliesin]]",
])

# ---------------------------------------------------------------- Blodeuwedd
CITES["lg3-wcd-lleu"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Lleu Llaw Gyffes; Gronwy Befr", by=_WCD_BY,
    note=("The Welsh word lleu, ‘light’, became obsolete at an early date; Llaw Gyffes means ‘skilful hand’. In the branch of Math, Gwydion nurtured Lleu for a time at Dinas Dinlleu; Math gave Lleu the cantref of Dunoding, with his court at Mur Castell in Ardudwy; Gwydion found Lleu as an eagle at Nantlleu and took him to Math’s court at Caer Dathyl, where he was made whole; Lleu then ruled the land prosperously and was lord over Gwynedd. His grave is in the Stanzas of the Graves in the Black Book of Carmarthen: ‘The grave of Lleu Llawgyffes under cover of the sea’. Gronwy Befr was lord of Penllyn; Robert Vaughan of Hengwrt says a hill on the east bank of the Dee near Llyn Tegid bears the name of Grono Befr of Penllyn.",
          "Aeth y gair Cymraeg lleu, ‘goleuni’, yn ddi-ddefnydd yn gynnar; ystyr Llaw Gyffes yw ‘llaw fedrus’. Yng nghainc Math, magodd Gwydion Leu am dro yn Ninas Dinlleu; rhoddodd Math gantref Dunoding i Leu, a’i lys ym Mur Castell yn Ardudwy; cafodd Gwydion Leu ar ffurf eryr yn Nantlleu a’i ddwyn i lys Math yng Nghaer Dathyl, lle y’i gwnaed yn iach; wedyn rheolodd Lleu’r wlad yn llwyddiannus a bu’n arglwydd ar Wynedd. Mae ei fedd yn Englynion y Beddau yn Llyfr Du Caerfyrddin: bedd Lleu Llaw Gyffes dan gysgod y môr. Gronwy Befr oedd arglwydd Penllyn; dywed Robert Vaughan o Hengwrt fod bryn ar lan ddwyreiniol Dyfrdwy ger Llyn Tegid yn dwyn enw Grono Befr o Benllyn."),
    url=_WCD_URL, lang="en")
ADD["blodeuwedd"] = dict(en=[
    "## Lleu of the skilful hand",
    "Lleu’s name is the old Welsh word lleu, ‘light’, and Llaw Gyffes means ‘skilful hand’. The Fourth Branch tells that Gwydion reared him for a time at Dinas Dinlleu, and that Math gave him the cantref of Dunoding. After Gronw’s spear, Gwydion found him as an eagle at Nantlleu and brought him to Math’s court at Caer Dathyl, where he was made whole; then Lleu ruled the land again and was lord over Gwynedd. The Stanzas of the Graves in the Black Book of Carmarthen remember ‘the grave of Lleu Llawgyffes under cover of the sea’.[[cite:lg3-wcd-lleu]]",
    "## Gronw of Penllyn",
    "Gronw Pebr was lord of Penllyn, the land around Llyn Tegid, and the antiquary Robert Vaughan of Hengwrt noted a hill on the east bank of the Dee, near the lake, that bears his name.[[cite:lg3-wcd-lleu]]",
], cy=[
    "## Lleu Llaw Gyffes",
    "Enw Lleu yw’r hen air Cymraeg lleu, ‘goleuni’, ac ystyr Llaw Gyffes yw ‘llaw fedrus’. Mae’r Bedwaredd Gainc yn adrodd i Wydion ei fagu am dro yn Ninas Dinlleu, ac i Fath roi iddo gantref Dunoding. Wedi gwaywffon Gronw, cafodd Gwydion ef ar ffurf eryr yn Nantlleu a’i ddwyn i lys Math yng Nghaer Dathyl, lle y’i gwnaed yn iach; wedyn rheolodd Lleu’r wlad eto a bu’n arglwydd ar Wynedd. Mae Englynion y Beddau yn Llyfr Du Caerfyrddin yn cofio bedd Lleu Llaw Gyffes dan gysgod y môr.[[cite:lg3-wcd-lleu]]",
    "## Gronw o Benllyn",
    "Gronw Pebr oedd arglwydd Penllyn, y wlad o amgylch Llyn Tegid, a nododd yr hynafiaethydd Robert Vaughan o Hengwrt fryn ar lan ddwyreiniol Dyfrdwy, ger y llyn, sy’n dwyn ei enw.[[cite:lg3-wcd-lleu]]",
])

# ---------------------------------------------------------------- Melangell
CITES["lg3-wcd-melangell"] = dict(short=_WCD, t="A Welsh Classical Dictionary: Melangell, St.", by=_WCD_BY,
    note=("The saint of Pennant Melangell in Powys Wenwynwyn; her festival is variously given, but 27 May seems the most probable; Bonedd y Saint makes her the daughter of Rhicwlff ap Tudwal Tudclyd by Ethni Wyddeles (Ethni the Irishwoman); a Latin Life of her, calling her Monacella, survives in various copies, all late.",
          "Santes Pennant Melangell ym Mhowys Wenwynwyn; rhoddir ei gŵyl ar wahanol ddyddiau, ond 27 Mai sydd debycaf; mae Bonedd y Saint yn ei gwneud yn ferch i Rhicwlff ap Tudwal Tudclyd ac Ethni Wyddeles; mae Buchedd Ladin iddi, sy’n ei galw’n Monacella, ar glawr mewn amryw gopïau, pob un yn ddiweddar."),
    url=_WCD_URL, lang="en")
CITES["lg3-cpat-melangell"] = dict(short=("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"), t="Montgomeryshire Churches Survey: Church of St Melangell, Pennant Melangell (HER 19470)",
    by=("Clwyd-Powys Archaeological Trust (now Heneb)", "Ymddiriedolaeth Archaeolegol Clwyd-Powys (Heneb erbyn hyn)"),
    note=("Excavation has revealed an earlier graveyard, with Bronze Age burials beside it, and elements of the twelfth-century church, its font and shrine; the church keeps a twelfth-century font; in 1751 the Cell-y-bedd was built in place of the old apse, and the large unhewn slate slab traditionally marking the grave of St Melangell was set in a cobbled floor above a stone-edged grave.",
          "Mae cloddio wedi datgelu mynwent gynharach, gyda chladdedigaethau o’r Oes Efydd yn ei hymyl, a rhannau o eglwys y ddeuddegfed ganrif, ei bedyddfaen a’i chysegrfa; mae’r eglwys yn cadw bedyddfaen o’r ddeuddegfed ganrif; yn 1751 codwyd Cell-y-bedd yn lle’r hen apse, a gosodwyd y slab llechfaen mawr heb ei naddu sydd yn ôl traddodiad yn nodi bedd Santes Melangell mewn llawr cerrig crynion uwchben bedd ag ymyl o gerrig."),
    url="https://cpat.org.uk/Archive/churches/montgom/19470.htm", lang="en")
CITES["lg3-pererindod"] = dict(short=("Visit Mid Wales", "Croeso Canolbarth Cymru"), t="Pererindod Melangell Walk",
    by=("Visit Mid Wales; the walk is managed by Powys County Council", "Croeso Canolbarth Cymru; Cyngor Sir Powys sy’n rheoli’r daith"),
    note=("The Pererindod Melangell Walk traces a route between the Vyrnwy and Tanat valleys, trodden in centuries past by pilgrims, quarrymen and drovers; it starts by the Pont Llogel car park in the Dyfnant Forest and finishes at Llangynog, 15 miles (24 km), passing Lake Vyrnwy and leading to the shrine at Pennant Melangell.",
          "Mae Taith Pererindod Melangell yn dilyn llwybr rhwng dyffrynnoedd Efyrnwy a Thanat, a gerddwyd ers canrifoedd gan bererinion, chwarelwyr a phorthmyn; mae’n cychwyn wrth faes parcio Pont Llogel yng Nghoedwig Dyfnant ac yn gorffen yn Llangynog, 15 milltir (24 km), heibio i Lyn Efyrnwy ac at y gysegrfa ym Mhennant Melangell."),
    url="https://www.visitmidwales.co.uk/things-to-do/pererindod-melangell-walk-p1740421", lang="en")
ADD["melangell"] = dict(en=[
    "## Her family and her feast",
    "Bonedd y Saint makes her the daughter of Rhicwlff son of Tudwal Tudclyd and of Ethni the Irishwoman, and her feast day is most likely 27 May. Her Latin Life, which calls her Monacella, comes down in several copies.[[cite:lg3-wcd-melangell]]",
    "## The grave and the font",
    "Digging at the church has found an earlier graveyard, with Bronze Age burials beside it, and the church keeps a font of the 1100s. In 1751 the Cell-y-bedd was rebuilt, and a great slab of slate, by tradition marking her grave, was set in its floor above a grave edged with stone.[[cite:lg3-cpat-melangell]]",
    "## Pererindod Melangell",
    "Today a pilgrims’ path, Pererindod Melangell, runs fifteen miles from Pont Llogel in the Dyfnant Forest, past Lake Vyrnwy and over the moors to Llangynog, on a way trodden for centuries by pilgrims, quarrymen and drovers.[[cite:lg3-pererindod]]",
], cy=[
    "## Ei theulu a’i gŵyl",
    "Mae Bonedd y Saint yn ei gwneud yn ferch i Rhicwlff fab Tudwal Tudclyd ac i Ethni Wyddeles, a 27 Mai yw ei dydd gŵyl yn fwyaf tebyg. Mae ei Buchedd Ladin, sy’n ei galw’n Monacella, wedi dod i lawr mewn sawl copi.[[cite:lg3-wcd-melangell]]",
    "## Y bedd a’r bedyddfaen",
    "Mae cloddio yn yr eglwys wedi dod o hyd i fynwent gynharach, gyda chladdedigaethau o’r Oes Efydd yn ei hymyl, ac mae’r eglwys yn cadw bedyddfaen o’r 1100au. Yn 1751 ailgodwyd Cell-y-bedd, a gosodwyd slab mawr o lechfaen, sydd yn ôl traddodiad yn nodi ei bedd, yn ei llawr uwchben bedd ag ymyl o gerrig.[[cite:lg3-cpat-melangell]]",
    "## Pererindod Melangell",
    "Heddiw mae llwybr pererinion, Pererindod Melangell, yn rhedeg pymtheg milltir o Bont Llogel yng Nghoedwig Dyfnant, heibio i Lyn Efyrnwy a thros y rhosydd i Langynog, ar hyd ffordd a gerddwyd ers canrifoedd gan bererinion, chwarelwyr a phorthmyn.[[cite:lg3-pererindod]]",
])

# ---------------------------------------------------------------- Llyn y Fan Fach
CITES["lg3-genuki-myddfai"] = dict(short=("Myddfai: Its Land and Peoples", "Myddfai: Its Land and Peoples"), t="Myddfai: Its Land and Peoples (extracts), on GENUKI",
    by=("GENUKI: Myddfai, Carmarthenshire", "GENUKI: Myddfai, Sir Gaerfyrddin"),
    note=("The first written, if very brief, reference to the story is in the diary Richard Fenton kept when he visited Myddfai in 1809; a more comprehensive version appeared as a letter in the Cambro-Briton, a short-lived periodical published in London, in 1821; the fullest version is the preface to Meddygon Myddvai, published at Llandovery in 1861. Of the nine or ten cairns on Mynydd Bach, the two largest are called Tomen y Rhos and Carn Pant Meddygon.",
          "Mae’r cyfeiriad ysgrifenedig cyntaf, er yn fyr iawn, at y stori yn y dyddiadur a gadwodd Richard Fenton pan ymwelodd â Myddfai yn 1809; ymddangosodd fersiwn llawnach fel llythyr yn y Cambro-Briton, cylchgrawn byrhoedlog a gyhoeddid yn Llundain, yn 1821; y fersiwn llawnaf yw’r rhagair i Meddygon Myddvai, a gyhoeddwyd yn Llanymddyfri yn 1861. O’r naw neu ddeg carnedd ar Fynydd Bach, gelwir y ddwy fwyaf yn Domen y Rhos a Charn Pant Meddygon."),
    url="https://www.genuki.org.uk/big/wal/CMN/Mothvey/Myddfaisnips1", lang="en")
CITES["lg3-mj-pant"] = dict(short=("The Physicians of Myddfai, 1861", "Meddygon Myddfai, 1861"), t="The Physicians of Myddfai: the legend of their origin (Pant y Meddygon)",
    by=("From the Welsh Manuscripts Society’s edition of 1861, Celtic Literature Collective", "O argraffiad Cymdeithas y Llawysgrifau Cymreig, 1861, Celtic Literature Collective"),
    note=("The mother met her eldest son Rhiwallon at the mountain gate still called Llidiad y Meddygon, the Physicians’ Gate; once she went with her sons as far as a place still called Pant-y-Meddygon, the dingle of the Physicians, and showed them the plants and herbs growing there and their healing virtues.",
          "Cyfarfu’r fam â’i mab hynaf Rhiwallon wrth borth y mynydd a elwir o hyd yn Llidiad y Meddygon; unwaith aeth gyda’i meibion hyd at le a elwir o hyd yn Bant-y-Meddygon, a dangos iddynt y planhigion a’r llysiau a dyfai yno a’u rhinweddau iachusol."),
    url="https://maryjones.us/ctexts/myddfai.html", lang="en")
ADD["llynyfan"] = dict(en=[
    "## The story written down",
    "The first written mention of the story, though a very brief one, is in the diary Richard Fenton kept on his visit to Myddfai in 1809. A fuller telling appeared in 1821 as a letter in the Cambro-Briton, a London periodical, forty years before the full version of 1861.[[cite:lg3-genuki-myddfai]]",
    "## The Physicians’ places",
    "The lady, the story says, met her eldest son Rhiwallon at Llidiad y Meddygon, the Physicians’ Gate, and showed her sons the healing herbs at Pant y Meddygon, the Physicians’ Dingle.[[cite:lg3-mj-pant]] A cairn on Mynydd Bach is still called Carn Pant Meddygon.[[cite:lg3-genuki-myddfai]]",
], cy=[
    "## Ysgrifennu’r stori",
    "Mae’r sôn ysgrifenedig cyntaf am y stori, er yn fyr iawn, yn y dyddiadur a gadwodd Richard Fenton ar ei ymweliad â Myddfai yn 1809. Ymddangosodd adroddiad llawnach yn 1821 fel llythyr yn y Cambro-Briton, cylchgrawn o Lundain, ddeugain mlynedd cyn y fersiwn llawn yn 1861.[[cite:lg3-genuki-myddfai]]",
    "## Mannau’r Meddygon",
    "Cyfarfu’r arglwyddes, medd y stori, â’i mab hynaf Rhiwallon yn Llidiad y Meddygon, a dangos y llysiau iachusol i’w meibion ym Mhant y Meddygon.[[cite:lg3-mj-pant]] Gelwir carnedd ar Fynydd Bach o hyd yn Garn Pant Meddygon.[[cite:lg3-genuki-myddfai]]",
])
