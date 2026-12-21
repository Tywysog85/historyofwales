"""Pengwern, the court of King Cynddylan of Powys: the ten-minute page for "The Royal Palaces of Wales" (30 November 2026).
Same format as src/place_long.py; the place id is "pengwern", so the page is place-pengwern.html.

New sources, prefix pgw- (all read 30 Nov 2026): W. F. Skene, The Four Ancient Books of Wales (1868), vol. I, pp. 448-456
(Red Book of Hergest XVI); William Owen [Pughe], The Heroic Elegies of Llywarç Hen (1792), the elegy on Cynddylan and its
notes; Gerald of Wales, Itinerary I.10 and Description I.4 (Everyman edition, archive.org); J. E. Lloyd, A History of
Wales (1911), vol. I, pp. 73 and 196 n. 10; R. W. Eyton, Antiquities of Shropshire, vol. X (1860), pp. 129-130 (Baschurch);
the Gazetteer of British Place Names on The Berth; Shelagh Norton, Assessing Iron Age Marsh-Forts (Archaeopress, 2021).
Older keys reused: g76-wcd-pengwern, g10-nation-heledd, g10-echard-heledd, lp-mathrafal-coflein.
House rules (EDITORIAL.md): Cynddylan is a king; Heledd and her englynion told proudly, never "tale" or "myth"; the
places that have been proposed for Pengwern are given carefully, none debunked; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["pgw-skene-heledd"] = src(
    "Skene, Four Ancient Books, 1868", "Skene, Four Ancient Books, 1868",
    "The Four Ancient Books of Wales, vol. I, poem LXIII (Red Book of Hergest XVI), pp. 448–456",
    "William F. Skene, Edinburgh, Edmonston and Douglas, 1868; translation by D. Silvan Evans; Internet Archive",
    "William F. Skene, Caeredin, Edmonston and Douglas, 1868; cyfieithiad D. Silvan Evans; Internet Archive",
    "Printed among the ‘Poems connected with Powys’: ‘Stand forth, maidens, and survey the land of Cyndylan; Llys "
    "Pengwern, is it not in flames?’; Cynddylan is ‘bright pillar of his country, chain-bearer, obstinate in fight’, who "
    "‘protected Tren, the town of his father’, and ‘Cyndylan of Powys’, ‘the strangers’ refuge, their life’s anchor’; "
    "‘The Hall of Cyndylan is dark to-night, without fire, without bed! I’ll weep a while, afterwards I shall be "
    "silent’, with the verses ‘without fire, without candle’, ‘dark its roof’, ‘as long as he was living there was no "
    "break in the shingle’, ‘the great gathering din at the fire which I saw at thy fire-hearth’, and ‘since the "
    "destruction by the Loegrians of Cyndylan and Elvan of Powys’; ‘The eagle of Pengwern with the gray horn-beak, very "
    "loud his echoing voice’; ‘The churches of Bassa are close neighbouring to-night to the heir of Cyndrwyn, graveyard "
    "of Cyndylan fair’; ‘The White Town between Tren and Trodwyd’; ‘Have I not gazed from Dinlle Wrecon on the patrimony "
    "of Ffreuer’; ‘Slain were my brothers all at once, Cynan, Cyndylan, Cynwraith, in defending Tren, a town laid waste’; ‘The Hall of Cyndylan is dark to-night, of the children of Cyndrwyn, Cynon and Gwiawn and Gwyn’; Cynddylan ‘would never flinch a foot; his mother nursed no weakling son’.",
    "Wedi’i argraffu ymhlith y ‘Cerddi sy’n gysylltiedig â Phowys’: ‘Sefwch allan, forynion, a syllwch ar wlad Cynddylan; "
    "Llys Pengwern, onid yw’n dân?’; Cynddylan yw ‘colofn ddisglair ei wlad, gŵr y gadwyn, ystyfnig mewn brwydr’, a "
    "‘amddiffynnodd Dren, tref ei dad’, a ‘Chynddylan Powys’, ‘nawdd y dieithriaid, angor eu bywyd’; ‘Stafell Gynddylan "
    "ys tywyll heno, heb dân, heb wely; wylaf wers, tawaf wedyn’, gyda’r penillion ‘heb dân, heb gannwyll’, ‘tywyll ei "
    "nen’, ‘tra fu ef byw nid oedd bwlch yn y to’, ‘y twrf mawr wrth y tân a welais ar dy aelwyd’, ac ‘wedi i’r Lloegrwys "
    "ddifa Cynddylan ac Elfan Powys’; ‘Eryr Pengwern pengarn llwyd, uchel iawn ei lef’; ‘Eglwysau Basa yn gymdogion agos "
    "heno i etifedd Cyndrwyn, mynwent Cynddylan wyn’; ‘Y Dref Wen rhwng Tren a Throdwydd’; ‘Oni syllais o Ddinlle Wrecon ar "
    "dreftadaeth Ffreuer’; ‘Lladdwyd fy mrodyr ar unwaith, Cynan, Cynddylan, Cynwraith, yn amddiffyn Tren, tref "
    "anrheithiedig’; ‘Stafell Gynddylan yn dywyll heno, o blant Cyndrwyn, Cynon a Gwiawn a Gwyn’; ni chiliai Cynddylan droedfedd, ‘ni fagodd ei fam fab gwan’.",
    url="https://archive.org/details/fourancientbooks01skenuoft")

CITES["pgw-pughe-1792"] = src(
    "Owen, Heroic Elegies, 1792", "Owen, Heroic Elegies, 1792",
    "The Heroic Elegies and Other Pieces of Llywarç Hen: Marwnad Cynddylan ab Cyndrwyn, the Elegy on Cynddylan, with notes",
    "William Owen [Pughe], London, J. Owen and E. Williams, 1792; Internet Archive",
    "William Owen [Pughe], Llundain, J. Owen ac E. Williams, 1792; Internet Archive",
    "The Cymraeg text, ‘Llys Pengwern neud tandde!’ and ‘Ystavell Cynddylan ys tywyll heno, Heb dan, heb wely — Wylav "
    "dro, tawav wedy!’, with the translation ‘The royal palace of Pengwern is it not in flames?’ and ‘The hall of "
    "Cynddylan is gloomy this night, Without fire, without bed — I must weep awhile, and then be silent!’; Owen’s note "
    "on Pengwern: ‘now Shrewsbury. The scene of this whole poem lies in the neighbourhood’; on Tren: the name of a town "
    "and a river, perhaps the Trent but ‘more likely Tern, in Shropshire’, and the property of Cyndrwyn, Cynddylan’s "
    "father; on the chain-bearer, the golden torque ‘which was the badge of honour of an ancient British warrior’; on "
    "‘Dinlle Vrecon’, ‘the high-placed city of Wrecon’: ‘The Uriconium of the Romans, now Wroxeter in Shropshire’.",
    "Y testun Cymraeg, ‘Llys Pengwern neud tandde!’ ac ‘Ystavell Cynddylan ys tywyll heno, Heb dan, heb wely — Wylav dro, "
    "tawav wedy!’, gyda’r cyfieithiad ‘The royal palace of Pengwern is it not in flames?’ a ‘The hall of Cynddylan is "
    "gloomy this night…’; nodyn Owen ar Bengwern: ‘Amwythig yn awr. Mae golygfa’r gerdd gyfan yn y gymdogaeth’; ar Dren: "
    "enw tref ac afon, efallai Trent ond ‘yn fwy tebygol Tern, yn swydd Amwythig’, ac eiddo Cyndrwyn, tad Cynddylan; ar ŵr y "
    "gadwyn, y dorch aur ‘a oedd yn arwydd anrhydedd hen ryfelwr Brythonig’; ar ‘Ddinlle Vrecon’, ‘dinas uchel Wrecon’: "
    "‘Uriconium y Rhufeiniaid, Wroxeter yn swydd Amwythig yn awr’.",
    url="https://archive.org/details/bub_gb_xk0AAAAAcAAJ")

CITES["pgw-gerald"] = src(
    "Gerald of Wales", "Gerallt Gymro",
    "The Itinerary through Wales, book I, chapter X, and The Description of Wales, book I, chapter IV",
    "Gerald of Wales, 1191 and 1194; Everyman’s Library edition (Internet Archive)",
    "Gerallt Gymro, 1191 a 1194; argraffiad Everyman’s Library (Internet Archive)",
    "Itinerary: ‘In ancient times, there were three regal palaces in Wales: Dinevor in South Wales, Aberfrau in North "
    "Wales, situated in Anglesea, and Pengwern in Powys, now called Shrewsbury (Slopesburia); Pengwern signifies the "
    "head of a grove of alders.’ Description: ‘the country now called Shropshire formerly belonged to Powys, and the "
    "place where the castle of Shrewsbury stands bore the name of Pengwern, or the head of the Alder Grove’; there were "
    "three royal seats, Dinevor, ‘removed from Caerleon’, Aberfraw and Pengwern in Powys.",
    "Y Daith: ‘Yn yr hen amser roedd tri phalas brenhinol yng Nghymru: Dinefwr yn y De, Aberffraw yn y Gogledd, ym Môn, a "
    "Phengwern ym Mhowys, a elwir yn awr yn Amwythig; ystyr Pengwern yw pen llwyn o wern.’ Y Disgrifiad: ‘roedd y wlad a "
    "elwir yn awr yn swydd Amwythig gynt yn perthyn i Bowys, a’r lle y saif castell Amwythig arno a ddygai’r enw Pengwern, "
    "sef pen y llwyn gwern’; roedd tair sedd frenhinol, Dinefwr, ‘a symudwyd o Gaerllion’, Aberffraw a Phengwern ym Mhowys.",
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")

CITES["pgw-lloyd-pengwern"] = src(
    "Lloyd, History of Wales", "Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter VII, pp. 195–196 and note 10",
    "J. E. Lloyd, London, Longmans, Green, 1911; Internet Archive full text",
    "J. E. Lloyd, Llundain, Longmans, Green, 1911; testun llawn yr Internet Archive",
    "‘There was an ancient tradition that Shrewsbury, which has been long known to Welshmen as “Amwythig,” had once borne "
    "the name of “Pengwern” and that on the site of St. Chad’s Church had stood the palace of Brochwel Ysgythrog, prince "
    "of Powys’, citing Gerald’s Itinerary and Description and the Historia Monacellae; David Powel in his Historie of "
    "Cambria (1584) was the first to say that Offa’s conquest brought about ‘the transference of the capital of Powys from "
    "Pengwern (i.e., Shrewsbury) to Mathrafal on the Vyrnwy’, but nowhere in the older sources is the ruin of Pengwern "
    "put down to Offa; Rhys thought ‘Scrobbesbyrig’ a translation of ‘Pengwern’; the earliest reference to Shrewsbury is "
    "a charter of 901; Wenlock nunnery shows the district was in English hands before the end of the seventh century.",
    "‘Roedd hen draddodiad mai Pengwern oedd enw Amwythig unwaith, ac mai ar safle Eglwys Chad y safai palas Brochwel "
    "Ysgithrog, tywysog Powys’, gan ddyfynnu Taith a Disgrifiad Gerallt a’r Historia Monacellae; David Powel yn ei Historie "
    "of Cambria (1584) oedd y cyntaf i ddweud mai goresgyniad Offa a barodd ‘symud prifddinas Powys o Bengwern (sef "
    "Amwythig) i Fathrafal ar Efyrnwy’, ond nid yw’r ffynonellau hŷn yn unman yn priodoli dinistr Pengwern i Offa; credai "
    "Rhys mai cyfieithiad o ‘Pengwern’ yw ‘Scrobbesbyrig’; ceir y cyfeiriad cynharaf at Amwythig mewn siarter o 901; dengys "
    "lleiandy Wenlock fod yr ardal yn nwylo’r Saeson cyn diwedd y seithfed ganrif.",
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

CITES["pgw-lloyd-wroxeter"] = src(
    "Lloyd, History of Wales", "Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter III, pp. 73–74",
    "J. E. Lloyd, London, Longmans, Green, 1911; Internet Archive full text",
    "J. E. Lloyd, Llundain, Longmans, Green, 1911; testun llawn yr Internet Archive",
    "Wroxeter, the Viroconium of the Romans, was ‘once the most important centre of the district, though long superseded "
    "by Shrewsbury’; a British settlement had stood there before the conquest, by the ford of the Severn, and had "
    "apparently been the tribal centre of the Cornovii; in Roman times it was a straggling town spreading over 170 acres, "
    "enclosed late in the occupation by roughly built walls, with public buildings at its centre.",
    "Wroxeter, Viroconium y Rhufeiniaid, oedd ‘unwaith y ganolfan bwysicaf yn yr ardal, er i Amwythig ei disodli ers "
    "amser maith’; safai anheddiad Brythonig yno cyn y goresgyniad, wrth ryd Hafren, ac ymddengys mai hi oedd canolfan "
    "llwyth y Cornovii; yn oes y Rhufeiniaid roedd yn dref wasgaredig dros 170 erw, a amgaewyd yn hwyr yn y cyfnod gan "
    "furiau garw, gydag adeiladau cyhoeddus yn ei chanol.",
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

CITES["pgw-eyton-baschurch"] = src(
    "Eyton, Antiquities of Shropshire", "Eyton, Antiquities of Shropshire",
    "Antiquities of Shropshire, vol. X, Baschurch, pp. 129–130",
    "R. W. Eyton, London, John Russell Smith, 1860; Internet Archive",
    "R. W. Eyton, Llundain, John Russell Smith, 1860; Internet Archive",
    "‘Somewhat more than a mile to the North-East of Baschurch stands The Berth, one of the most remarkable Fortresses, "
    "of a British æra, to be found in Shropshire or any other County’; the story told of the place is that Cynddylan, "
    "prince of Powys, having left his old dominion of Pengwern, stood at bay among the marshes of this district and, "
    "slain in battle, was buried at Baschurch; Eyton quotes the elegy, ‘Eglwysau Bassa yn wng heno … Tyvlan Cynddylan "
    "wyn’ (‘The Churches of Bassa afford a space this night to the offspring of Cyndrwyn; the grave-house of fair "
    "Cynddylan’), and notes ‘the theory which connects the Berth with the history and fate of Cynddylan’; before "
    "Domesday Earl Roger gave the church of Baschurch to Shrewsbury Abbey.",
    "‘Ychydig dros filltir i’r gogledd-ddwyrain o Baschurch saif The Berth, un o’r caerau mwyaf rhyfeddol, o oes y "
    "Brythoniaid, i’w chael yn swydd Amwythig nac unrhyw sir arall’; y stori a adroddir am y lle yw i Gynddylan, tywysog "
    "Powys, wedi gadael ei hen deyrnas ym Mhengwern, sefyll yn erbyn ei elynion ymhlith corsydd yr ardal hon, ac iddo, wedi "
    "ei ladd mewn brwydr, gael ei gladdu yn Baschurch; dyfynna Eyton y farwnad, ‘Eglwysau Bassa yn wng heno … Tyvlan "
    "Cynddylan wyn’, a sonia am ‘y ddamcaniaeth sy’n cysylltu’r Berth â hanes a thynged Cynddylan’; cyn Domesday rhoddodd "
    "yr Iarll Roger eglwys Baschurch i Abaty Amwythig.",
    url="https://archive.org/details/antiquitiesshro16eytogoog")

CITES["pgw-gbpn-berth"] = src(
    "Gazetteer of British Place Names", "Gazetteer of British Place Names",
    "The Berth, Shropshire (GBPN304882)",
    "Association of British Counties, Gazetteer of British Place Names", "Association of British Counties, Gazetteer of British Place Names",
    "The Berth is a mid Iron Age hillfort near Baschurch, Shropshire; it was originally set on two islands in a mere "
    "with a connecting gravel causeway, though now these are two raised areas in a wet meadow; Historic England "
    "Scheduled Monument 1004770; civil parish of Baschurch; grid reference SJ 4301 2361.",
    "Bryngaer o ganol Oes yr Haearn ger Baschurch, swydd Amwythig, yw The Berth; fe’i gosodwyd yn wreiddiol ar ddwy ynys "
    "mewn llyn gyda sarn o raean yn eu cysylltu, er mai dau ddarn uwch mewn dôl wlyb ydynt bellach; Heneb Gofrestredig "
    "Historic England 1004770; plwyf sifil Baschurch; cyfeirnod grid SJ 4301 2361.",
    url="https://gazetteer.org.uk/place/The_Berth,_Shropshire_304882")

CITES["pgw-norton-berth"] = src(
    "Norton, Assessing Iron Age Marsh-Forts, 2021", "Norton, Assessing Iron Age Marsh-Forts, 2021",
    "Assessing Iron Age Marsh-Forts: With Reference to the Stratigraphy and Palaeoenvironment Surrounding The Berth, North Shropshire",
    "Shelagh Norton, Oxford, Archaeopress, 2021 (publisher’s description)",
    "Shelagh Norton, Rhydychen, Archaeopress, 2021 (disgrifiad y cyhoeddwr)",
    "Iron Age marsh-forts are large monumental structures in low-lying waterscapes; the book presents a case study of the "
    "Berth marsh-fort in North Shropshire, with GIS landscape modelling, radiocarbon dating and the study of plant "
    "remains, beetles and pollen; these monuments ‘appear to have been deliberately constructed to control areas of "
    "marginal wetland and may have played an important role in the ritual landscape’.",
    "Mae caerau corsydd Oes yr Haearn yn adeiladwaith mawr mewn tirweddau dyfrllyd isel; cyflwyna’r llyfr astudiaeth o "
    "gaer gors y Berth yng ngogledd swydd Amwythig, gyda modelu tirwedd GIS, dyddio radiocarbon ac astudio olion "
    "planhigion, chwilod a phaill; ymddengys i’r henebion hyn ‘gael eu codi’n fwriadol i reoli tir gwlyb ymylol, ac efallai "
    "iddynt chwarae rhan bwysig yn y dirwedd ddefodol’.",
    url="https://archaeopress.com/Archaeopress/Products/9781789698633")

LONG["pengwern"] = dict(
    en=[
        "Pengwern was the court of King Cynddylan of Powys, the hall that his sister Heledd saw burning and then stood in, "
        "dark and empty, in one of the best-loved laments of early Cymraeg (Welsh) poetry. Gerald of Wales named it as one of the "
        "three royal seats of old Wales, beside Dinefwr and Aberffraw, and Welsh tradition has long held that it stood where "
        "Shrewsbury, Amwythig, stands today.[[cite:pgw-gerald,g76-wcd-pengwern]]",
        "|| King | Cynddylan ap Cyndrwyn of Powys, in the 7th century[[cite:g10-nation-heledd,pgw-skene-heledd]]",
        "|| Mourned in | Canu Heledd, kept in the Red Book of Hergest, about 1400[[cite:g10-nation-heledd]]",
        "|| Royal seat | One of Gerald’s three royal palaces of Wales, with Dinefwr and Aberffraw[[cite:pgw-gerald]]",
        "|| Where | By tradition Shrewsbury (Amwythig); the Berth near Baschurch has also been proposed[[cite:pgw-lloyd-pengwern,pgw-eyton-baschurch]]",
        "## The Hall Is Dark Tonight",
        "Of all Heledd’s verses, Jerry Hunter counts this among the most powerful: ‘Stafell Gynddylan ys tywyll heno’, the "
        "hall of Cynddylan is dark tonight. It comes from the englynion of Heledd, a cycle of short three-line verses kept in the "
        "Red Book of Hergest of about 1400, and the language of the poems suggests that they were made earlier, perhaps much "
        "earlier.[[cite:g10-nation-heledd]] William Owen, later William Owen Pughe, printed the Cymraeg text with an English "
        "translation in 1792:",
        "> Ystavell Cynddylan ys tywyll heno, / Heb dan, heb wely — / Wylav dro, tawav wedy! (The hall of Cynddylan is gloomy this night, / Without fire, without bed — / I must weep awhile, and then be silent!) | Marwnad Cynddylan, in William Owen, The Heroic Elegies of Llywarç Hen (1792)",
        "In Owen’s book the verse comes round again and again, each time with a new loss: without fire, without candle; "
        "dark its roof; forlorn tonight, since there is no one to own it.[[cite:pgw-pughe-1792,pgw-skene-heledd]] Each "
        "verse begins with the hall, and each ends with Heledd herself. That is how she builds her grief, one stone on "
        "another, until the whole court of Powys stands in front of us, empty.",
        "## Heledd and Her Songs",
        "Heledd is a princess of the old kingdom of Powys, and the poems are hers: a lament for a lost Welsh kingdom, told "
        "by a woman. She has lost her brother Cynddylan, and her brothers Cynan and Cynwraith, all killed at once, and her "
        "sisters too, Gwladus, Gwenddwyn, Ffreuer, Meddwyl and the rest.[[cite:g10-nation-heledd]] Sir Ifor Williams, the "
        "great scholar of early Cymraeg, read the poems as telling of events of the seventh century, seen through the eyes "
        "of the ninth, and Jenny Rowland, who has written more about them than anyone, has given a different time frame.[[cite:g10-nation-heledd]] "
        "Siân Echard, introducing ‘Stafell Gynddylan’, writes that the poem laments the destruction of Cynddylan and his "
        "war band at the hands of the English.[[cite:g10-echard-heledd]]",
        "Her voice did not fall silent with the Red Book. Kate Roberts called her novella of 1962 Tywyll Heno, dark "
        "tonight; Angharad Tomos wrote Wrth fy Nagrau i in 2007, and Tecwyn Ifan made the album Y Dref Wen in 1977, from "
        "Heledd’s ‘white town’. The name Heledd itself has been given to many daughters of Wales in recent years.[[cite:g10-nation-heledd]]",
        "-> person-heledd.html | Heledd, princess of Powys",
        "## Llys Pengwern Is Burning",
        "The court has a name in the very first verse. Heledd calls the maidens out to look: ‘Stand forth, maidens, and "
        "survey the land of Cyndylan; Llys Pengwern, is it not in flames?’[[cite:pgw-skene-heledd]] In the Cymraeg that "
        "Owen printed, the second line is only four words, ‘Llys Pengwern neud tandde!’, the court of Pengwern is ablaze, "
        "and he translated it ‘The royal palace of Pengwern is it not in flames?’[[cite:pgw-pughe-1792]] P. C. Bartrum, in "
        "his Welsh Classical Dictionary, gives Pengwern as the place where Cynddylan held his court according to these "
        "poems, and its destruction as the subject of their very first stanza.[[cite:g76-wcd-pengwern]]",
        "So Pengwern is a llys, a royal court, and it is the court of a king. Heledd calls Cynddylan ‘Cyndylan of Powys’, "
        "‘bright pillar of his country’, ‘the strangers’ refuge, their life’s anchor’, the chain-bearer who protected Tren, "
        "‘the town of his father’.[[cite:pgw-skene-heledd]] Owen explained the chain as the golden torque, ‘the badge of "
        "honour of an ancient British warrior’.[[cite:pgw-pughe-1792]]",
        "Cynddylan did not fall alone. Heledd names Elfan of Powys beside him again and again, and says that the hall "
        "lies dark ‘since the destruction by the Loegrians of Cyndylan and Elvan of Powys’, the Lloegrwys, the men of the "
        "English kingdoms to the east.[[cite:pgw-skene-heledd]] She mourns the children of Cyndrwyn, Cynon, Gwiawn and "
        "Gwyn, and remembers Cynddylan as one who ‘would never flinch a foot’, for ‘his mother nursed no weakling son’.[[cite:pgw-skene-heledd]] "
        "William Owen printed the poem among the works of Llywarch Hen, as the old tradition had it, and gave it the title "
        "Marwnad Cynddylan ab Cyndrwyn, the elegy on Cynddylan son of Cyndrwyn.[[cite:pgw-pughe-1792]]",
        "## What the Hall Was Like",
        "The poem does not describe Pengwern stone by stone, but it lets us see inside. The hall had a roof, which Heledd "
        "now sees dark, and a hearth with a fire: she remembers ‘the great gathering din at the fire which I saw at thy "
        "fire-hearth’.[[cite:pgw-skene-heledd]] It had beds and candles and a company of men and women whom it sheltered. "
        "And one line tells something of how it was built: ‘As long as he was living there was no break in the shingle’, "
        "that is, the king kept his roof whole.[[cite:pgw-skene-heledd]] This was a great hall, with its roof, its fire "
        "and its company, and the roof is part of Heledd’s grief, for without its lord the hall stands open to the sky: ‘without roof, without fire. Dead is my chief, myself "
        "alive!’[[cite:pgw-skene-heledd]]",
        "Here the poem answers a question people often ask about the courts of the Welsh kings. Their glory was not only in "
        "stone. It was in the hall, the fire, the feast, the company and the poet, and Heledd mourns all of them together: "
        "‘without lord, without company, without feast’.[[cite:pgw-skene-heledd]]",
        "## The Eagle of Pengwern",
        "After the hall come the eagles. First the eagle of Eli, and then the eagle of Pengwern: ‘The eagle of Pengwern "
        "with the gray horn-beak, very loud his echoing voice, eager for the flesh’, eager, she says at last, ‘for the "
        "flesh of him I love’.[[cite:pgw-skene-heledd]] The eagle cries over Tren too: ‘Truly will Tren be called the "  # feelings-ok (quotation)
        "ruined town!’[[cite:pgw-skene-heledd]] Owen noted that Tren was the name of a town and of a river, and thought it "
        "most likely the Tern in Shropshire, and the property of Cyndrwyn, father of Cynddylan; the scene of the whole poem, "
        "he wrote, ‘lies in the neighbourhood’ of Pengwern.[[cite:pgw-pughe-1792]]",
        "## Where Was Pengwern?",
        "Now to the question that has filled many books: where did the court stand? Welsh tradition gives one answer above "
        "all others. Gerald of Wales, writing in 1191, said it plainly: ‘In ancient "
        "times, there were three regal palaces in Wales: Dinevor in South Wales, Aberfrau in North Wales, situated in "
        "Anglesea, and Pengwern in Powys, now called Shrewsbury’.[[cite:pgw-gerald]] In his Description of Wales he added "
        "that the land now called Shropshire had once belonged to Powys, and that ‘the place where the castle of "
        "Shrewsbury stands bore the name of Pengwern, or the head of the Alder Grove’.[[cite:pgw-gerald]]",
        "> In ancient times, there were three regal palaces in Wales: Dinevor in South Wales, Aberfrau in North Wales, situated in Anglesea, and Pengwern in Powys, now called Shrewsbury. | Gerald of Wales, The Itinerary through Wales (1191)",
        "J. E. Lloyd, writing in 1911, recorded the same ‘ancient tradition’: that Shrewsbury, ‘long known to Welshmen as "
        "Amwythig’, had once borne the name of Pengwern, and that on the site of St Chad’s Church had stood the palace of "
        "Brochwel Ysgithrog, king of Powys.[[cite:pgw-lloyd-pengwern]] Bartrum adds that the chronicler Ranulph Higden "
        "wrote that Shrewsbury, in the British tongue Penguern, ‘was once the head of the land of Powys’.[[cite:g76-wcd-pengwern]] "
        "Owen Pughe in 1792 simply glossed Pengwern ‘now Shrewsbury’.[[cite:pgw-pughe-1792]] The English name itself may "
        "keep the old one: John Rhŷs thought Scrobbesbyrig a translation of Pengwern.[[cite:pgw-lloyd-pengwern]]",
        "-> person-brochwel-ysgithrog.html | Brochwel Ysgithrog, king of Powys",
        "## The Three Royal Seats",
        "Gerald’s list matters, because it puts Pengwern in the first rank of the courts of Wales. In the Description he "
        "set the three side by side: Dinefwr in the south, ‘removed from Caerleon’, Aberffraw in the north, and Pengwern "
        "in Powys.[[cite:pgw-gerald]] Each of the three great kingdoms of medieval Wales, in other words, had its one chief "
        "court, and for Powys that court was Pengwern. Bartrum notes the same three names, Dinefwr, Aberffraw and Pengwern, "
        "given by Gerald as the royal courts of old.[[cite:g76-wcd-pengwern]] When Gerald wrote, Shrewsbury had long been "
        "an English town with a Norman castle, and yet he still remembered whose court had stood there first, and called "
        "the place by its Cymraeg name.[[cite:pgw-gerald]] That memory, kept for five hundred years after Cynddylan, is "
        "itself a sign of how great a court Pengwern had been.",
        "## The Churches of Bassa",
        "The poems point to other places too, and they must be told carefully. After the eagles Heledd turns to the "
        "graves: ‘The churches of Bassa are close neighbouring to-night to the heir of Cyndrwyn, graveyard of Cyndylan "
        "fair!’[[cite:pgw-skene-heledd]] In Cymraeg these are Eglwysau Basa, and they have long been taken for Baschurch, "
        "in north Shropshire. The Shropshire historian R. W. Eyton, writing in 1860, quoted the "
        "verse and gave the story told of the place: that Cynddylan, having left his old seat at Pengwern, stood at bay "
        "among the marshes of this district, and, slain in battle, was buried at Baschurch.[[cite:pgw-eyton-baschurch]] "
        "Eyton also recorded that before Domesday Earl Roger had given the church of Baschurch to Shrewsbury Abbey.[[cite:pgw-eyton-baschurch]]",
        "## The Berth",
        "A little more than a mile north-east of Baschurch lies the Berth. Eyton called it ‘one of the most remarkable "
        "Fortresses, of a British æra, to be found in Shropshire or any other County’, and he knew already of ‘the theory "
        "which connects the Berth with the history and fate of Cynddylan’.[[cite:pgw-eyton-baschurch]] It is a fort of the "
        "Britons of the middle Iron Age, set first on two islands in a mere and joined by a causeway of gravel; today the "
        "islands are two raised areas in a wet meadow, protected as a scheduled monument.[[cite:pgw-gbpn-berth]] Shelagh "
        "Norton’s study of 2021 treats it as a marsh-fort, one of a group of great works built on purpose to command the "
        "wetlands, and perhaps holy places too.[[cite:pgw-norton-berth]]",
        "Those who place Pengwern at the Berth see a royal stronghold of the Britons, ringed by water, close to the "
        "churches where Heledd laid her brother, and it is easy to see why the idea has lasted. Those who keep to "
        "Shrewsbury have Gerald, Higden and the long Welsh tradition on their side.[[cite:pgw-eyton-baschurch,pgw-gerald,g76-wcd-pengwern]] "
        "I give both, as the sources give them.",
        "## Dinlle Wrecon and the White Town",
        "Heledd looks out from one more height. ‘Have I not gazed from Dinlle Wrecon on the patrimony of Ffreuer?’ she "
        "asks, and then: ‘Slain were my brothers all at once, Cynan, Cyndylan, Cynwraith, in defending Tren, a town laid "
        "waste’.[[cite:pgw-skene-heledd]] Owen took Dinlle Vrecon, ‘the high-placed city of Wrecon’, to be the Uriconium of "
        "the Romans, now Wroxeter.[[cite:pgw-pughe-1792]] Lloyd writes that Wroxeter, Viroconium, had been a settlement of "
        "the Britons before Rome, by the ford of the Severn, the tribal centre of the Cornovii, and then a Roman town of "
        "170 acres, ‘once the most important centre of the district, though long superseded by Shrewsbury’.[[cite:pgw-lloyd-wroxeter]] "
        "For this reason some have looked for Cynddylan’s court near the Wrekin and Wroxeter as well.",
        "Then there is the White Town, y Dref Wen, which Heledd places ‘between Tren and Trodwyd’, its blood on the grass "
        "‘more common than the ploughed fallow’.[[cite:pgw-skene-heledd]] All these names, Pengwern, Tren, Eglwysau Basa, "
        "Dinlle Wrecon and the White Town, lie in the green country between the Severn and the Tern, the heart of old "
        "eastern Powys.[[cite:pgw-pughe-1792,pgw-skene-heledd]]",
        "## From Pengwern to Mathrafal",
        "When Pengwern was lost, the kings of Powys did not vanish. Their seat moved west. Bartrum gives the tradition "
        "simply: ‘Later the royal seat of Powys was said to be at Mathrafal’, in Caereinion.[[cite:g76-wcd-pengwern]] "
        "David Powel, in his Historie of Cambria of 1584, told that the capital of Powys was carried ‘from Pengwern (i.e., "
        "Shrewsbury) to Mathrafal on the Vyrnwy’, and Lloyd notes that the older sources nowhere say who brought the change "
        "about.[[cite:pgw-lloyd-pengwern]] At Mathrafal there is still a great banked and ditched enclosure about a hundred "
        "metres square beside the river Banwy, with a mound in its corner.[[cite:lp-mathrafal-coflein]]",
        "Lloyd also shows how early the land round Shrewsbury passed to the English: the nunnery at Wenlock, founded by "
        "St Milburh, shows that the district was in English hands before the end of the seventh century, and Shrewsbury "
        "itself is first named in a charter of 901.[[cite:pgw-lloyd-pengwern]] That fits Heledd’s story well. Her songs "
        "mourn exactly this: a court of Powys lost in the east, and a people who carried their kingdom on into the hills.",
        "-> place-mathrafal.html | Mathrafal, the later seat of the kings of Powys",
        "## Visiting Pengwern",
        "In Shrewsbury the site that tradition gives to the palace is St Chad’s Church, where Lloyd’s ‘ancient tradition’ "
        "put the palace of Brochwel.[[cite:pgw-lloyd-pengwern]] Gerald named the place where the castle of Shrewsbury "
        "stands as Pengwern itself.[[cite:pgw-gerald]] "
        "North of the town, by Baschurch, the low islands of the Berth rise out of the meadow.[[cite:pgw-gbpn-berth]] Stand "
        "in either place at dusk and read Heledd’s verses aloud: they were made for exactly that.",
        "Pengwern is where the long story of the kings of Wales meets its greatest poem. Cynddylan’s court was one of the "
        "three royal seats of the old land, and when it burned, the kings of Powys carried their line on to Mathrafal."
        " Heledd made sure that the hall would never be forgotten. "
        "Fourteen centuries later, the hall of Cynddylan is still dark tonight, and every Cymro who reads her words still "
        "feels the loss.[[cite:pgw-gerald,g76-wcd-pengwern,g10-nation-heledd]]",
        "-> event-the-songs-of-heledd.html | The songs of Heledd",
        "-> person-llywarch-hen.html | Llywarch Hen",
        "-> place-dinefwr.html | Dinefwr, another of Gerald’s three royal seats",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Pengwern oedd llys y Brenin Cynddylan o Bowys, y neuadd a welodd ei chwaer Heledd yn llosgi ac y safodd ynddi wedyn, "
        "yn dywyll a gwag, yn un o’r marwnadau anwylaf ym marddoniaeth gynnar y Gymraeg. Enwodd Gerallt Gymro hi’n un o dair sedd "
        "frenhinol yr hen Gymru, gyda Dinefwr ac Aberffraw, ac mae traddodiad Cymru wedi dal ers tro mai lle mae Amwythig "
        "heddiw y safai.[[cite:pgw-gerald,g76-wcd-pengwern]]",
        "|| Brenin | Cynddylan ap Cyndrwyn o Bowys, yn y 7fed ganrif[[cite:g10-nation-heledd,pgw-skene-heledd]]",
        "|| Galarwyd yn | Canu Heledd, a gedwir yn Llyfr Coch Hergest, tua 1400[[cite:g10-nation-heledd]]",
        "|| Sedd frenhinol | Un o dri phalas brenhinol Cymru yn ôl Gerallt, gyda Dinefwr ac Aberffraw[[cite:pgw-gerald]]",
        "|| Ble | Yn ôl traddodiad Amwythig; cynigiwyd y Berth ger Baschurch hefyd[[cite:pgw-lloyd-pengwern,pgw-eyton-baschurch]]",
        "## Stafell Gynddylan ys tywyll heno",
        "O holl benillion Heledd, mae Jerry Hunter yn cyfrif hwn ymhlith y grymusaf: ‘Stafell Gynddylan ys tywyll heno’. Daw "
        "o englynion Heledd, cylch o benillion byr tair llinell a gedwir yn Llyfr Coch Hergest o tua 1400, ac mae iaith y "
        "cerddi’n awgrymu iddynt gael eu llunio’n gynharach, efallai’n llawer cynharach.[[cite:g10-nation-heledd]] Argraffodd "
        "William Owen, William Owen Pughe yn ddiweddarach, y testun Cymraeg gyda chyfieithiad Saesneg yn 1792:",
        "> Ystavell Cynddylan ys tywyll heno, / Heb dan, heb wely — / Wylav dro, tawav wedy! | Marwnad Cynddylan, yn William Owen, The Heroic Elegies of Llywarç Hen (1792)",
        "Yn llyfr Owen daw’r pennill yn ôl dro ar ôl tro, bob tro gyda cholled newydd: heb dân, heb gannwyll; tywyll ei nen; digariad "
        "heno, gan nad oes neb biau hi.[[cite:pgw-pughe-1792,pgw-skene-heledd]] Mae pob pennill yn dechrau gyda’r neuadd, "
        "a phob un yn gorffen gyda Heledd ei hun. Dyna sut y mae hi’n adeiladu ei galar, maen ar faen, nes bod llys Powys gyfan "
        "yn sefyll o’n blaen, yn wag.",
        "## Heledd a’i chaneuon",
        "Tywysoges o hen deyrnas Powys yw Heledd, a’i chaneuon hi yw’r cerddi: galar am deyrnas Gymreig a gollwyd, o enau merch. "
        "Collodd ei brawd Cynddylan, a’i brodyr Cynan a Chynwraith, a laddwyd ar unwaith, a’i chwiorydd hefyd, Gwladus, "
        "Gwenddwyn, Ffreuer, Meddwyl a’r lleill.[[cite:g10-nation-heledd]] Darllenodd Syr Ifor Williams, ysgolhaig mawr yr hen "
        "Gymraeg, y cerddi fel hanes digwyddiadau’r seithfed ganrif drwy lygaid y nawfed, a rhoddodd Jenny Rowland, sydd wedi "
        "ysgrifennu mwy amdanynt na neb, amserlen wahanol.[[cite:g10-nation-heledd]] Wrth gyflwyno ‘Stafell Gynddylan’, "
        "ysgrifenna Siân Echard fod y gerdd yn galaru am ddifa Cynddylan a’i osgordd gan y Saeson.[[cite:g10-echard-heledd]]",
        "Ni thawodd ei llais gyda’r Llyfr Coch. Galwodd Kate Roberts ei nofelig yn 1962 yn Tywyll Heno; ysgrifennodd Angharad "
        "Tomos Wrth fy Nagrau i yn 2007, a gwnaeth Tecwyn Ifan yr albwm Y Dref Wen yn 1977, o ‘dref wen’ Heledd. Rhoddwyd yr enw "
        "Heledd ei hun i lawer o ferched Cymru yn y blynyddoedd diwethaf.[[cite:g10-nation-heledd]]",
        "-> person-heledd.html | Heledd, tywysoges Powys",
        "## Llys Pengwern ar dân",
        "Mae enw ar y llys yn y pennill cyntaf un. Geilw Heledd y morynion allan i edrych: ‘Sefwch allan, forynion, a syllwch ar "
        "wlad Cynddylan; Llys Pengwern, onid yw’n dân?’[[cite:pgw-skene-heledd]] Yn y Gymraeg a argraffodd Owen, dim ond pedwar "
        "gair yw’r ail linell, ‘Llys Pengwern neud tandde!’, ac fe’i cyfieithodd ‘The royal palace of Pengwern is it not in "
        "flames?’[[cite:pgw-pughe-1792]] Mae P. C. Bartrum, yn ei Welsh Classical Dictionary, yn rhoi Pengwern fel y lle y "
        "cadwai Cynddylan ei lys yn ôl y cerddi hyn, a’i ddinistr fel testun eu pennill cyntaf un.[[cite:g76-wcd-pengwern]]",
        "Felly llys yw Pengwern, llys brenhinol, a llys brenin. Geilw Heledd Gynddylan yn ‘Gynddylan Powys’, ‘colofn ddisglair ei "
        "wlad’, ‘nawdd y dieithriaid, angor eu bywyd’, gŵr y gadwyn a amddiffynnodd Dren, ‘tref ei dad’.[[cite:pgw-skene-heledd]] "
        "Esboniodd Owen mai’r dorch aur yw’r gadwyn, ‘arwydd anrhydedd hen ryfelwr Brythonig’.[[cite:pgw-pughe-1792]]",
        "Nid ar ei ben ei hun y syrthiodd Cynddylan. Mae Heledd yn enwi Elfan Powys wrth ei ochr dro ar ôl tro, ac yn dweud "
        "bod y neuadd yn dywyll ‘wedi i’r Lloegrwys ddifa Cynddylan ac Elfan Powys’, gwŷr y teyrnasoedd Seisnig i’r "
        "dwyrain.[[cite:pgw-skene-heledd]] Mae’n galaru am blant Cyndrwyn, Cynon, Gwiawn a Gwyn, ac yn cofio Cynddylan fel un "
        "na chiliai fyth hyd troedfedd, oherwydd ‘ni fagodd ei fam fab gwan’.[[cite:pgw-skene-heledd]] "
        "Argraffodd William Owen y gerdd ymhlith gweithiau Llywarch Hen, fel y mynnai’r hen draddodiad, a rhoi iddi’r teitl "
        "Marwnad Cynddylan ab Cyndrwyn.[[cite:pgw-pughe-1792]]",
        "## Sut un oedd y neuadd",
        "Nid yw’r gerdd yn disgrifio Pengwern faen wrth faen, ond mae’n gadael inni weld i mewn. Roedd to ar y neuadd, a wêl "
        "Heledd yn dywyll yn awr, ac aelwyd â thân: mae’n cofio’r ‘twrf mawr wrth y tân a welais ar dy aelwyd’.[[cite:pgw-skene-heledd]] "
        "Roedd ynddi welyau a chanhwyllau a chwmni o wŷr a gwragedd a gâi gysgod ynddi. Ac mae un llinell yn dweud rhywbeth am "
        "sut y’i codwyd: ‘tra fu ef byw nid oedd bwlch yn y to’, hynny yw, cadwodd y brenin ei do yn gyfan.[[cite:pgw-skene-heledd]] "
        "Neuadd fawr oedd hon, â’i tho, ei thân a’i chwmni, ac mae’r to yn "
        "rhan o alar Heledd, oherwydd heb ei harglwydd mae’r neuadd yn agored i’r awyr: ‘heb do, heb dân. Marw fy mhennaeth, a minnau’n "
        "fyw!’[[cite:pgw-skene-heledd]]",
        "Yma mae’r gerdd yn ateb cwestiwn y mae pobl yn ei ofyn yn aml am lysoedd brenhinoedd Cymru. Nid mewn carreg yn unig yr "
        "oedd eu gogoniant. Roedd yn y neuadd, y tân, y wledd, y cwmni a’r bardd, ac mae Heledd yn galaru am y cyfan gyda’i "
        "gilydd: ‘heb arglwydd, heb gwmni, heb wledd’.[[cite:pgw-skene-heledd]]",
        "## Eryr Pengwern",
        "Ar ôl y neuadd daw’r eryrod. Yn gyntaf eryr Eli, ac yna eryr Pengwern: ‘Eryr Pengwern pengarn llwyd, uchel iawn ei lef, "
        "yn chwennych y cnawd’, yn chwennych, medd hi o’r diwedd, ‘gnawd yr un a garaf’.[[cite:pgw-skene-heledd]] Mae’r eryr yn "
        "gweiddi uwch Tren hefyd: ‘Yn wir y gelwir Tren yn dref anrheithiedig!’[[cite:pgw-skene-heledd]] Nododd Owen mai enw tref "
        "ac afon oedd Tren, a thybiai mai Tern yn swydd Amwythig ydoedd yn fwyaf tebygol, ac eiddo Cyndrwyn, tad Cynddylan; mae "
        "golygfa’r gerdd gyfan, ysgrifennodd, ‘yng nghymdogaeth’ Pengwern.[[cite:pgw-pughe-1792]]",
        "## Ble roedd Pengwern?",
        "Yn awr at y cwestiwn a lanwodd lawer o lyfrau: ble safai’r llys? Mae traddodiad Cymru’n rhoi un ateb uwchlaw pob un "
        "arall. Dywedodd Gerallt Gymro, yn ysgrifennu yn 1191, yn blaen: ‘Yn yr hen amser "
        "roedd tri phalas brenhinol yng Nghymru: Dinefwr yn y De, Aberffraw yn y Gogledd, ym Môn, a Phengwern ym Mhowys, a elwir "
        "yn awr yn Amwythig’.[[cite:pgw-gerald]] Yn ei Ddisgrifiad o Gymru ychwanegodd fod y wlad a elwir yn awr yn swydd "
        "Amwythig gynt yn perthyn i Bowys, a bod ‘y lle y saif castell Amwythig arno yn dwyn yr enw Pengwern, sef pen y llwyn "
        "gwern’.[[cite:pgw-gerald]]",
        "> Yn yr hen amser roedd tri phalas brenhinol yng Nghymru: Dinefwr yn y De, Aberffraw yn y Gogledd, ym Môn, a Phengwern ym Mhowys, a elwir yn awr yn Amwythig. | Gerallt Gymro, Y Daith drwy Gymru (1191)",
        "Cofnododd J. E. Lloyd, yn 1911, yr un ‘hen draddodiad’: mai Pengwern oedd enw Amwythig unwaith, ac mai ar safle Eglwys "
        "Chad y safai palas Brochwel Ysgithrog, brenin Powys.[[cite:pgw-lloyd-pengwern]] Ychwanega Bartrum i’r croniclwr Ranulph Higden "
        "ysgrifennu bod Amwythig, Penguern yn y Frythoneg, ‘ar un adeg yn ben ar wlad Powys’.[[cite:g76-wcd-pengwern]] "
        "Yn 1792 esboniodd Owen Pughe Bengwern yn syml fel ‘Amwythig yn awr’.[[cite:pgw-pughe-1792]] Efallai fod yr enw Saesneg "
        "ei hun yn cadw’r hen un: credai John Rhŷs mai cyfieithiad o Bengwern yw Scrobbesbyrig.[[cite:pgw-lloyd-pengwern]]",
        "-> person-brochwel-ysgithrog.html | Brochwel Ysgithrog, brenin Powys",
        "## Y tair sedd frenhinol",
        "Mae rhestr Gerallt yn bwysig, oherwydd mae’n gosod Pengwern yn rheng flaen llysoedd Cymru. Yn y Disgrifiad gosododd y "
        "tri ochr yn ochr: Dinefwr yn y De, ‘a symudwyd o Gaerllion’, Aberffraw yn y Gogledd, a Phengwern ym Mhowys.[[cite:pgw-gerald]] "
        "Roedd gan bob un o dair teyrnas fawr Cymru’r Oesoedd Canol, mewn geiriau eraill, ei hun prif lys, ac i Bowys Pengwern "
        "oedd y llys hwnnw. Noda Bartrum yr un tri enw, Dinefwr, Aberffraw a Phengwern, a roddodd Gerallt fel llysoedd "
        "brenhinol yr hen amser.[[cite:g76-wcd-pengwern]] Pan ysgrifennodd Gerallt, roedd Amwythig ers tro’n dref Seisnig â "
        "chastell Normanaidd, ac eto cofiai o hyd lys pwy a safai yno gyntaf, a galwodd y lle wrth ei enw Cymraeg.[[cite:pgw-gerald]] "
        "Mae’r cof hwnnw, a gadwyd am bum can mlynedd wedi Cynddylan, ynddo’i hun yn arwydd o mor fawr fu llys Pengwern.",
        "## Eglwysau Basa",
        "Mae’r cerddi’n cyfeirio at leoedd eraill hefyd, a rhaid eu hadrodd yn ofalus. Ar ôl yr eryrod try Heledd at y beddau: "
        "‘Eglwysau Basa yn gymdogion agos heno i etifedd Cyndrwyn, mynwent Cynddylan wyn!’[[cite:pgw-skene-heledd]] Ystyrir ers "
        "tro mai Baschurch yng ngogledd swydd Amwythig yw Eglwysau Basa. Dyfynnodd hanesydd swydd "
        "Amwythig, R. W. Eyton, y pennill yn 1860 a rhoi’r stori a adroddid am y lle: i Gynddylan, wedi gadael ei hen sedd ym "
        "Mhengwern, sefyll yn erbyn ei elynion ymhlith corsydd yr ardal hon, ac iddo, wedi ei ladd mewn brwydr, gael ei gladdu "
        "yn Baschurch.[[cite:pgw-eyton-baschurch]] Cofnododd Eyton hefyd i’r Iarll Roger, cyn Domesday, roi eglwys Baschurch i "
        "Abaty Amwythig.[[cite:pgw-eyton-baschurch]]",
        "## Y Berth",
        "Ychydig dros filltir i’r gogledd-ddwyrain o Baschurch mae’r Berth. Galwodd Eyton hi’n ‘un o’r caerau mwyaf rhyfeddol, o "
        "oes y Brythoniaid, i’w chael yn swydd Amwythig nac unrhyw sir arall’, ac roedd eisoes yn gwybod am ‘y ddamcaniaeth sy’n "
        "cysylltu’r Berth â hanes a thynged Cynddylan’.[[cite:pgw-eyton-baschurch]] Caer y Brythoniaid o ganol Oes yr Haearn "
        "ydyw, a osodwyd gyntaf ar ddwy ynys mewn llyn a’u cysylltu â sarn o raean; heddiw mae’r ynysoedd yn ddau ddarn uwch "
        "mewn dôl wlyb, wedi’u gwarchod fel heneb gofrestredig.[[cite:pgw-gbpn-berth]] Mae astudiaeth Shelagh Norton yn 2021 yn "
        "ei thrin fel caer gors, un o grŵp o weithiau mawr a godwyd yn fwriadol i reoli’r tir gwlyb, ac efallai’n lleoedd "
        "sanctaidd hefyd.[[cite:pgw-norton-berth]]",
        "Mae’r rhai sy’n gosod Pengwern yn y Berth yn gweld cadarnle brenhinol y Brythoniaid, wedi’i amgylchynu gan ddŵr, yn "
        "agos at yr eglwysi lle rhoddodd Heledd ei brawd i orwedd, ac mae’n hawdd gweld pam y parhaodd y syniad. Mae gan y "
        "rhai sy’n glynu wrth Amwythig Gerallt, Higden a thraddodiad hir Cymru o’u plaid.[[cite:pgw-eyton-baschurch,pgw-gerald,g76-wcd-pengwern]] "
        "Rhoddaf y ddau, fel y mae’r ffynonellau’n eu rhoi.",
        "## Dinlle Wrecon a’r Dref Wen",
        "Mae Heledd yn edrych allan o un uchelfan arall. ‘Oni syllais o Ddinlle Wrecon ar dreftadaeth Ffreuer?’ gofynna, ac "
        "yna: ‘Lladdwyd fy mrodyr ar unwaith, Cynan, Cynddylan, Cynwraith, yn amddiffyn Tren, tref anrheithiedig’.[[cite:pgw-skene-heledd]] "
        "Tybiai Owen mai Dinlle Vrecon, ‘dinas uchel Wrecon’, oedd Uriconium y Rhufeiniaid, Wroxeter heddiw.[[cite:pgw-pughe-1792]] "
        "Dywed Lloyd fod Wroxeter, Viroconium, wedi bod yn anheddiad i’r Brythoniaid cyn Rhufain, wrth ryd Hafren, canolfan "
        "llwyth y Cornovii, ac yna’n dref Rufeinig 170 erw, ‘unwaith y ganolfan bwysicaf yn yr ardal, er i Amwythig ei disodli "
        "ers amser maith’.[[cite:pgw-lloyd-wroxeter]] Am y rheswm hwn mae rhai wedi chwilio am lys Cynddylan ger y Wrekin a "
        "Wroxeter hefyd.",
        "Yna mae’r Dref Wen, a esyd Heledd ‘rhwng Tren a Throdwydd’, a’i gwaed ar y glaswellt ‘yn amlach na’r tir âr’.[[cite:pgw-skene-heledd]] "
        "Mae’r enwau hyn i gyd, Pengwern, Tren, Eglwysau Basa, Dinlle Wrecon a’r Dref Wen, yn y wlad werdd rhwng Hafren a Thern, "
        "calon hen ddwyrain Powys.[[cite:pgw-pughe-1792,pgw-skene-heledd]]",
        "## O Bengwern i Fathrafal",
        "Pan gollwyd Pengwern, ni ddiflannodd brenhinoedd Powys. Symudodd eu sedd tua’r gorllewin. Rhydd Bartrum y traddodiad yn "
        "syml: ‘Yn ddiweddarach dywedid bod llys brenhinol Powys ym Mathrafal’, yng Nghaereinion.[[cite:g76-wcd-pengwern]] "
        "Dywedodd David Powel, yn ei Historie of Cambria yn 1584, i brifddinas Powys gael ei symud ‘o Bengwern (sef Amwythig) i "
        "Fathrafal ar Efyrnwy’, a noda Lloyd nad yw’r ffynonellau hŷn yn unman yn dweud pwy a barodd y newid.[[cite:pgw-lloyd-pengwern]] "
        "Ym Mathrafal mae lloc mawr â chlawdd a ffos yno o hyd, tua 100 metr wrth 100 metr, ar lan afon Banwy, gyda thwmpath yn ei "
        "gornel.[[cite:lp-mathrafal-coflein]]",
        "Dengys Lloyd hefyd mor gynnar yr aeth y tir o gwmpas Amwythig i’r Saeson: dengys lleiandy Wenlock, a sefydlwyd gan Santes "
        "Milburh, fod yr ardal yn nwylo’r Saeson cyn diwedd y seithfed ganrif, ac enwir Amwythig ei hun gyntaf mewn siarter o "
        "901.[[cite:pgw-lloyd-pengwern]] Mae hynny’n cyd-fynd yn dda â stori Heledd. Am hyn yn union y mae ei chaneuon yn "
        "galaru: llys Powys a gollwyd yn y dwyrain, a phobl a gariodd eu teyrnas ymlaen i’r bryniau.",
        "-> place-mathrafal.html | Mathrafal, sedd ddiweddarach brenhinoedd Powys",
        "## Ymweld â Phengwern",
        "Yn Amwythig, y safle a rydd traddodiad i’r palas yw Eglwys Chad, lle gosododd ‘hen draddodiad’ Lloyd balas "
        "Brochwel.[[cite:pgw-lloyd-pengwern]] Enwodd Gerallt y lle y saif castell Amwythig arno yn Bengwern ei hun.[[cite:pgw-gerald]] "
        "I’r gogledd o’r dref, ger Baschurch, "
        "mae ynysoedd isel y Berth yn codi o’r ddôl.[[cite:pgw-gbpn-berth]] Safwch yn y naill le neu’r llall gyda’r hwyr a "
        "darllenwch benillion Heledd yn uchel: i hynny yn union y’u lluniwyd.",
        "Pengwern yw’r lle y mae stori hir brenhinoedd Cymru’n cwrdd â’i cherdd fwyaf. Roedd llys Cynddylan yn un o dair sedd "
        "frenhinol yr hen wlad, a phan losgodd, cariodd brenhinoedd Powys eu llinach ymlaen i Fathrafal."
        " Gofalodd Heledd na fyddai’r neuadd byth yn cael ei hanghofio. Bedair canrif ar ddeg yn "
        "ddiweddarach, mae stafell Gynddylan yn dal yn dywyll heno, ac mae pob Cymro sy’n darllen ei geiriau’n dal i deimlo’r "
        "golled.[[cite:pgw-gerald,g76-wcd-pengwern,g10-nation-heledd]]",
        "-> event-the-songs-of-heledd.html | Canu Heledd",
        "-> person-llywarch-hen.html | Llywarch Hen",
        "-> place-dinefwr.html | Dinefwr, un arall o dair sedd frenhinol Gerallt",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
