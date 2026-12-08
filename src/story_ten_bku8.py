"""Long-read grow, batch bku8 (8 December 2026): the Druids (src/druids.py, story-druids.html) gains a section on the
island in the north of Hecataeus and Abaris, the friend of Pythagoras, woven in after "Philosophers the Greeks
admired" (before "Judges and peacemakers"), not at the end, so ADD stays empty and the lines go into druids.STORY in
place. Druids rule: only what they taught; nothing on sacrifice. Read for this (all before 1925):
  Diodorus, trans. G. Booth, The Historical Library (London 1814), vol. I, book II, ch. III, pp. 138-139 (II.47);
  Herodotus IV.36, trans. G. Rawlinson, History of Herodotus, vol. III (1860), p. 25;
  Iamblichus, Life of Pythagoras, trans. Thomas Taylor (London 1818), ch. XIX, pp. 66-68.
"""
import druids as _D

CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)   # short/by/note are (en, cy) pairs


_c("tbku8-dr-diodorus", ("Diodorus II.47 (Booth, 1814), pp. 138–139", "Diodorus II.47 (Booth, 1814), tt. 138–139"),
   "The Historical Library, book II, chapter III: of the Hyperboreans",
   ("Diodorus the Sicilian, trans. G. Booth, The Historical Library, vol. I, London, 1814",
    "Diodorus o Sisili, cyf. G. Booth, The Historical Library, cyf. I, Llundain, 1814"),
   ("‘Hecateus and some others say, that there is an island in the ocean over against Gaul, (as big as Sicily) under the arctic pole, where the Hyperboreans inhabit; so called, because they lie beyond the breezes of the north wind’; the soil rich, ‘two crops in the year’; they worship Apollo above all gods, who ‘has there a stately grove and renowned temple, of a round form’; a city whose ‘citizens are most of them harpers’; they have ‘a special kindness for the Grecians’; Greeks left ‘divers presents, inscribed with Greek characters’; ‘Abaris formerly travelled thence into Greece, and renewed the antient league of friendship with the Delians’; ‘Apollo once in nineteen years comes into the island; in which space of time the stars perform their courses, and return to the same point; and therefore the Greeks call the revolution of nineteen years the Great Year’.",
    "‘Hecateus and some others say, that there is an island in the ocean over against Gaul, (as big as Sicily) under the arctic pole, where the Hyperboreans inhabit’; pridd cyfoethog, ‘two crops in the year’; addolant Apolo uwchlaw pob duw, a chanddo yno ‘a stately grove and renowned temple, of a round form’; dinas a’i ‘citizens are most of them harpers’; gadawodd Groegiaid ‘divers presents, inscribed with Greek characters’; ‘Abaris formerly travelled thence into Greece’; ‘Apollo once in nineteen years comes into the island; in which space of time the stars perform their courses, and return to the same point; and therefore the Greeks call the revolution of nineteen years the Great Year’."),
   "https://archive.org/details/historicallibra01bootgoog")
_c("tbku8-dr-herodotus", ("Herodotus IV.36 (Rawlinson)", "Herodotus IV.36 (Rawlinson)"),
   "History of Herodotus, book IV, chapter 36",
   ("Herodotus, trans. George Rawlinson, History of Herodotus, vol. III, New York, 1860",
    "Herodotus, cyf. George Rawlinson, History of Herodotus, cyf. III, Efrog Newydd, 1860"),
   ("‘the tale of Abaris, who is said to have been a Hyperborean, and to have gone with his arrow all round the world without once eating’.",
    "‘the tale of Abaris, who is said to have been a Hyperborean, and to have gone with his arrow all round the world without once eating’."),
   "https://archive.org/details/historyofherod03hero")
_c("tbku8-dr-iamblichus", ("Iamblichus, Life of Pythagoras (Taylor, 1818), ch. XIX", "Iamblichus, Life of Pythagoras (Taylor, 1818), pen. XIX"),
   "Iamblichus’ Life of Pythagoras, chapter XIX",
   ("Iamblichus, trans. Thomas Taylor, Life of Pythagoras, London, 1818", "Iamblichus, cyf. Thomas Taylor, Life of Pythagoras, Llundain, 1818"),
   ("‘Abaris came from the Hyperboreans, being a priest of the Apollo who is there worshipped, an elderly man, and most wise in sacred concerns’; returning from Greece to consecrate gold in the god’s temple among the Hyperboreans, he passed through Italy and met Pythagoras, whom he likened to the god; Pythagoras instructed him ‘in the shortest way in his treatise On Nature, and in another treatise On the Gods’, and ‘unfolded to Abaris … physiology and theology in a compendious way’, and ‘delivered to him the art of prognosticating through numbers’.",
    "‘Abaris came from the Hyperboreans, being a priest of the Apollo who is there worshipped, an elderly man, and most wise in sacred concerns’; ar ei ffordd adref o Roeg i gysegru aur yn nheml y duw, aeth drwy’r Eidal a chyfarfod Pythagoras; dysgodd Pythagoras iddo ‘in the shortest way’ ei draethawd Ar Natur ac un arall Ar y Duwiau, a ‘delivered to him the art of prognosticating through numbers’."),
   "https://archive.org/details/b29318610")

_EN = [
    "## The Island in the North and the Friend of Pythagoras",
    "The Greeks had heard of a wise island in the north long before Caesar came. Diodorus of Sicily kept what Hecataeus, a Greek writer of about 300 BC, and others had said of it: ‘there is an island in the ocean over against Gaul, (as big as Sicily) under the arctic pole, where the Hyperboreans inhabit; so called, because they lie beyond the breezes of the north wind’. Its soil, they said, was so rich that it gave two crops in the year.[[cite:tbku8-dr-diodorus]]",
    "Its people honoured Apollo, the god of light, music and learning, above all others, and sang his praises every day. He had there ‘a stately grove and renowned temple, of a round form’, and a city whose ‘citizens are most of them harpers’, who sang sacred hymns to the harp. An island facing Gaul, as large as Sicily, under the northern stars, with a holy grove, a round temple and a people of harpers: many have seen Britain in Diodorus’s island, though the great stone circles were raised long before the Druids.[[cite:tbku8-dr-diodorus]]",
    "!! trea-welsh-harp",
    "The island’s learning was the learning of the sky. Diodorus goes on:",
    "> Apollo once in nineteen years comes into the island; in which space of time the stars perform their courses, and return to the same point; and therefore the Greeks call the revolution of nineteen years the Great Year. | Diodorus of Sicily, book II, from Hecataeus, translated by G. Booth, 1814",
    "Nineteen years is the span after which the new moon falls again on the same day of the sun’s year: the very problem the bronze calendar of Coligny was made to solve, and the kind of knowledge Caesar meant when he said the Druids taught ‘the stars and their motion’. The people of the island, Diodorus adds, had long been friends of the Greeks, and Greeks had left gifts there ‘inscribed with Greek characters’, the same letters Caesar saw the Druids use.[[cite:tbku8-dr-diodorus]]",
    "From that island, Diodorus says, a wise man named Abaris once travelled into Greece. Herodotus, writing about 430 BC, had already heard of ‘Abaris, who is said to have been a Hyperborean’, a traveller who went ‘with his arrow all round the world’. Iamblichus, the Greek philosopher who wrote the life of Pythagoras about AD 300, tells more: Abaris came from the Hyperboreans, ‘a priest of the Apollo who is there worshipped, an elderly man, and most wise in sacred concerns’.[[cite:tbku8-dr-diodorus,tbku8-dr-herodotus,tbku8-dr-iamblichus]]",
    "On his way home, Iamblichus says, Abaris passed through Italy and met Pythagoras, and saw in him the very likeness of the god he served. Pythagoras did not make him wait through the years of silence he asked of other pupils, but taught him straight away, ‘in the shortest way’, his books On Nature and On the Gods, and gave him ‘the art of prognosticating through numbers’.[[cite:tbku8-dr-iamblichus]]",
    "So the Greeks remembered a learned man from the island in the north who sat with Pythagoras and shared his teaching. Centuries later the Greek and Roman writers said the same of the Druids: that the teaching of Pythagoras, that the soul does not die, held among them, and that they could foretell what was to come ‘from calculations and numbers by the Pythagorean art’. In the minds of the old writers, the sages of the far west and the school of Pythagoras were kin.[[cite:dr-diodorus,dr-hippolytus,tbku8-dr-iamblichus]]",
]
_CY = [
    "## Yr Ynys yn y Gogledd a Chyfaill Pythagoras",
    "Roedd y Groegiaid wedi clywed am ynys ddoeth yn y gogledd ymhell cyn i Gesar ddod. Cadwodd Diodorus o Sisili yr hyn a ddywedodd Hecataeus, awdur Groeg tua 300 CC, ac eraill amdani: ‘there is an island in the ocean over against Gaul, (as big as Sicily) under the arctic pole, where the Hyperboreans inhabit; so called, because they lie beyond the breezes of the north wind’. Roedd ei phridd, meddent, mor gyfoethog nes rhoi dau gnwd y flwyddyn.[[cite:tbku8-dr-diodorus]]",
    "Anrhydeddai ei phobl Apolo, duw goleuni, cerdd a dysg, uwchlaw pawb arall, a chanent ei glod bob dydd. Roedd ganddo yno ‘a stately grove and renowned temple, of a round form’, a dinas a’i ‘citizens are most of them harpers’, a ganai emynau cysegredig i’r delyn. Ynys yn wynebu Gâl, cyn fawred â Sisili, dan sêr y gogledd, â llwyn sanctaidd, teml gron a phobl o delynorion: mae llawer wedi gweld Prydain yn ynys Diodorus, er i’r cylchoedd cerrig mawr gael eu codi ymhell cyn y Derwyddon.[[cite:tbku8-dr-diodorus]]",
    "!! trea-welsh-harp",
    "Dysg yr awyr oedd dysg yr ynys. Mae Diodorus yn mynd yn ei flaen:",
    "> Apollo once in nineteen years comes into the island; in which space of time the stars perform their courses, and return to the same point; and therefore the Greeks call the revolution of nineteen years the Great Year. | Diodorus o Sisili, llyfr II, o Hecataeus, cyfieithiad G. Booth, 1814",
    "Pedair blynedd ar bymtheg yw’r cyfnod y daw’r lleuad newydd wedyn eto ar yr un dydd o flwyddyn yr haul: yr union broblem y gwnaed calendr efydd Coligny i’w datrys, a’r math o wybodaeth a olygai Cesar pan ddywedodd fod y Derwyddon yn dysgu ‘y sêr a’u symudiad’. Bu pobl yr ynys, ychwanega Diodorus, yn gyfeillion i’r Groegiaid ers amser maith, a gadawsai Groegiaid roddion yno ‘inscribed with Greek characters’, yr un llythrennau ag a welodd Cesar y Derwyddon yn eu defnyddio.[[cite:tbku8-dr-diodorus]]",
    "O’r ynys honno, medd Diodorus, teithiodd gŵr doeth o’r enw Abaris unwaith i Roeg. Roedd Herodotus, tua 430 CC, eisoes wedi clywed am ‘Abaris, who is said to have been a Hyperborean’, teithiwr a aeth ‘with his arrow all round the world’. Mae Iamblichus, yr athronydd Groeg a ysgrifennodd fywyd Pythagoras tua 300 OC, yn dweud mwy: daeth Abaris o blith yr Hyperboreaid, ‘a priest of the Apollo who is there worshipped, an elderly man, and most wise in sacred concerns’.[[cite:tbku8-dr-diodorus,tbku8-dr-herodotus,tbku8-dr-iamblichus]]",
    "Ar ei ffordd adref, medd Iamblichus, aeth Abaris drwy’r Eidal a chyfarfod Pythagoras, a gwelodd ynddo union lun y duw a wasanaethai. Ni wnaeth Pythagoras iddo aros drwy’r blynyddoedd o ddistawrwydd a ofynnai gan ddisgyblion eraill, ond dysgodd iddo ar unwaith, ‘in the shortest way’, ei lyfrau Ar Natur ac Ar y Duwiau, a rhoi iddo ‘the art of prognosticating through numbers’.[[cite:tbku8-dr-iamblichus]]",
    "Felly cofiai’r Groegiaid ŵr dysgedig o’r ynys yn y gogledd a eisteddodd gyda Pythagoras a rhannu ei ddysg. Ganrifoedd yn ddiweddarach dywedodd awduron Groeg a Rhufain yr un peth am y Derwyddon: fod dysgeidiaeth Pythagoras, nad yw’r enaid yn marw, yn dal yn eu plith, ac y gallent ragweld yr hyn a ddeuai ‘o gyfrifon a rhifau drwy’r gelfyddyd Bythagoraidd’. Ym meddwl yr hen awduron, roedd doethion y gorllewin pell ac ysgol Pythagoras yn perthyn.[[cite:dr-diodorus,dr-hippolytus,tbku8-dr-iamblichus]]",
]

# weave the section in after "Philosophers the Greeks admired" (story_ten.py reads ADD only; this edits the long read itself)
_S = _D.STORY
if _EN[0] not in _S["pEn"]:
    _at = _S["pEn"].index("## Judges and peacemakers")
    assert _S["pCy"][_at] == "## Barnwyr a thangnefeddwyr"
    _S["pEn"][_at:_at] = _EN
    _S["pCy"][_at:_at] = _CY
    _S["mins"] = max(_S.get("mins", 17), 20)
    _S["links"].append(("story-ynys-wen-white-island.html", "Ynys Wen: the old names of Britain", "Ynys Wen: hen enwau Ynys Prydain"))
    _S["links"].append(("story-the-welsh-harp.html", "The Welsh harp", "Y delyn Gymreig"))
