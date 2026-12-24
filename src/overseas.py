"""The Welsh overseas, Y Cymry tramor: a landing page for the story of the Welsh who crossed the oceans (welsh-overseas.html,
/en/welsh-overseas, /cy/welsh-overseas). Ifan, 22 November 2026, from his "Section blueprint: The Welsh overseas" ("include
anything from this that we don't already have"). Where it goes in the Menu waits for Ifan, so for now the page is reached from
the topic guide The Welsh abroad, the A to Z, the quick answers, the Y Wladfa story and the pages of its people.

Also here:
  EVENTS  dated moments of Y Wladfa for the timeline (data.py adds them). Each one is "folded" into the full Y Wladfa story
          (src/eventpages.py FOLD), so it needs no short page of its own: "Read about it" opens event-y-wladfa.html.
  OTD     On this day rows (src/onthisday.py adds them), with OTD_CITES.
The quiz takes its questions from the timeline and the people, so the new events and the five new or fuller people pages
(src/person_long_overseas_a/b/c.py) go into it by themselves; the landing page has its own "Test yourself" too.

Every claim sits beside a source the site already has (src/event_long_wladfa.py, the person pages); no Wikipedia.
"""

# ---------- the timeline (same shape as EVENTS in data.py) ----------
# (era, year, circa, endYear, day 'MM-DD' or '', titleEn, titleCy, bodyEn, bodyCy, key, placeId, wikipediaTitle)
EVENTS = [
    ("industrial", 1855, 0, 0, "", "Patagonia is named for a Welsh colony", "Enwi Patagonia ar gyfer gwladfa Gymreig",
     "At a meeting of Welshmen at the gold fields of Camptonville in California, Patagonia is chosen as the place for a Welsh colony, the first time it is named in public for such a plan. Among them is the young Edwyn Cynrig Roberts of Flintshire.[[cite:wl-dwb-edwyn]]",
     "Mewn cyfarfod o Gymry ym meysydd aur Camptonville yng Nghaliffornia, dewisir Patagonia yn lle ar gyfer gwladfa Gymreig, y tro cyntaf iddi gael ei henwi’n gyhoeddus ar gyfer cynllun o’r fath. Yn eu plith mae’r Edwyn Cynrig Roberts ifanc o Sir y Fflint.[[cite:wl-dwb-edwyn]]", 0, "", ""),
    ("industrial", 1862, 0, 0, "", "Lewis Jones and Love Jones-Parry go to see Patagonia", "Lewis Jones a Love Jones-Parry yn mynd i weld Patagonia",
     "In December Lewis Jones of Caernarfon and Love Jones-Parry of Madryn sail for Buenos Aires to see the land for a Welsh colony. Early in 1863 they reach the river Chubut and name a sheltered bay Porth Madryn, after Jones-Parry’s home in Llŷn.[[cite:wl-merco-2005,g33-dp-lewisjones]]",
     "Ym mis Rhagfyr hwylia Lewis Jones o Gaernarfon a Love Jones-Parry o Fadryn am Buenos Aires i weld y tir ar gyfer gwladfa Gymreig. Yn gynnar yn 1863 cyrhaeddant afon Camwy ac enwi bae cysgodol yn Borth Madryn, ar ôl cartref Jones-Parry yn Llŷn.[[cite:wl-merco-2005,g33-dp-lewisjones]]", 0, "", ""),
    ("industrial", 1865, 0, 0, "06-14", "The advance party reaches New Bay", "Y fintai flaen yn cyrraedd y Bae Newydd",
     "Lewis Jones and Edwyn Cynrig Roberts reach New Bay from Patagones with sheep, food and tools, to make the shore ready for the settlers. Edwyn digs the first well himself.[[cite:wl-dwb-edwyn,wl-merco-2005]]",
     "Mae Lewis Jones ac Edwyn Cynrig Roberts yn cyrraedd y Bae Newydd o Patagones gyda defaid, bwyd ac offer, i baratoi’r traeth ar gyfer yr ymfudwyr. Mae Edwyn yn cloddio’r ffynnon gyntaf ei hun.[[cite:wl-dwb-edwyn,wl-merco-2005]]", 0, "", ""),
    ("industrial", 1865, 0, 0, "08-01", "Caer Antur on the Camwy", "Caer Antur ar lan Camwy",
     "Edwyn Cynrig Roberts leads the first party of young men across the plain from the bay to an old fort on the river Chubut, the Camwy, and names it Caer Antur, the Fort of Adventure. Around it grows Rawson, the first town of the colony.[[cite:wl-dwb-edwyn,wl-merco-2005]]",
     "Mae Edwyn Cynrig Roberts yn arwain y fintai gyntaf o ddynion ifanc ar draws y paith o’r bae i hen gaer ar lan afon Camwy, ac yn ei henwi’n Gaer Antur. O’i chwmpas tyf Rawson, tref gyntaf y Wladfa.[[cite:wl-dwb-edwyn,wl-merco-2005]]", 0, "", ""),
    ("industrial", 1866, 0, 0, "", "Friends on the plain", "Cyfeillion ar y paith",
     "In April the first of the Tehuelche people ride up to the fort on the Camwy. Trade and friendship follow: they teach the settlers to hunt on the open plain and give them horses, and in the first years they help the colony to live.[[cite:wl-merco-2005,ib-walescom]]",
     "Ym mis Ebrill daw’r cyntaf o bobl y Tehuelche ar gefn eu ceffylau at y gaer ar lan Camwy. Daw masnach a chyfeillgarwch: dysgant yr ymfudwyr i hela ar y paith agored a rhoi ceffylau iddynt, ac yn y blynyddoedd cyntaf helpant y Wladfa i fyw.[[cite:wl-merco-2005,ib-walescom]]", 0, "", ""),
    ("industrial", 1867, 0, 0, "", "Water from the river", "Dŵr o’r afon",
     "In November, on the advice of his wife Rachel, Aaron Jenkins of Mountain Ash cuts a gap in the bank of the Camwy and leads the water onto his field of wheat. By March he has a fine harvest, and the canals that made the valley green begin here.[[cite:wl-merco-2005,ib-walescom]]",
     "Ym mis Tachwedd, ar gyngor ei wraig Rachel, mae Aaron Jenkins o Aberpennar yn torri bwlch yng nglan Camwy ac yn arwain y dŵr i’w gae gwenith. Erbyn mis Mawrth mae ganddo gynhaeaf da, ac yma y dechreua’r camlesi a wnaeth y dyffryn yn wyrdd.[[cite:wl-merco-2005,ib-walescom]]", 0, "", ""),
    ("industrial", 1875, 0, 0, "", "The land is theirs", "Y tir yn eiddo iddynt",
     "Argentina gives the settlers of the Chubut valley title to their land, and over five hundred more people come out from Wales in 1875 and 1876. With so many hands a great network of canals is dug along the lower valley.[[cite:g41-bbc-patagonia]]",
     "Mae’r Ariannin yn rhoi hawl ar eu tir i ymfudwyr dyffryn Camwy, a daw dros bum cant yn rhagor allan o Gymru yn 1875 ac 1876. Gyda chymaint o ddwylo cloddir rhwydwaith mawr o gamlesi ar hyd y dyffryn isaf.[[cite:g41-bbc-patagonia]]", 0, "", ""),
    ("industrial", 1885, 0, 0, "", "Cwm Hyfryd, the pleasant valley", "Cwm Hyfryd",
     "The Rifleros del Chubut, 19 Welsh settlers with Governor Luis Jorge Fontana and a few others, ride west to the Andes and come down into a wide green valley under the mountains. The Welsh call it Cwm Hyfryd; there Trevelin will grow.[[cite:wl-chubut-1902,wl-dwb-jde]]",
     "Mae’r Rifleros del Chubut, 19 o ymsefydlwyr Cymreig gyda’r Llywodraethwr Luis Jorge Fontana ac ychydig eraill, yn marchogaeth tua’r gorllewin i’r Andes ac yn dod i lawr i ddyffryn gwyrdd llydan dan y mynyddoedd. Cwm Hyfryd yw enw’r Cymry arno; yno y tyf Trevelin.[[cite:wl-chubut-1902,wl-dwb-jde]]", 0, "", ""),
    ("industrial", 1886, 0, 0, "", "The railway to the valley, and Trelew", "Y rheilffordd i’r dyffryn, a Threlew",
     "Work begins on the railway Lewis Jones pressed for, from Porth Madryn to the Chubut valley. It opens three years later, and the town at the end of the line is named Trelew, Lewis’s town, in his honour.[[cite:g33-pcw-lewisjones]]",
     "Dechreuir ar y rheilffordd y bu Lewis Jones yn pwyso amdani, o Borth Madryn i ddyffryn Camwy. Fe’i hagorir dair blynedd wedyn, ac enwir y dref ar ben y lein yn Nhrelew, tref Lewis, er anrhydedd iddo.[[cite:g33-pcw-lewisjones]]", 0, "", ""),
    ("industrial", 1891, 0, 0, "", "Y Drafod", "Y Drafod",
     "Lewis Jones starts Y Drafod, the Welsh newspaper of Y Wladfa, printed in the colony on its own press. It long outlives him.[[cite:pi-ljp-dwb,g33-pcw-lewisjones]]",
     "Mae Lewis Jones yn cychwyn Y Drafod, papur newydd Cymraeg y Wladfa, a argraffwyd yn y Wladfa ar ei gwasg ei hun. Mae’n byw ymhell ar ei ôl.[[cite:pi-ljp-dwb,g33-pcw-lewisjones]]", 0, "", ""),
    ("industrial", 1902, 0, 0, "04-30", "The vote at the school", "Y bleidlais yn yr ysgol",
     "At School No. 18 at Río Corintos the Welsh of Cwm Hyfryd meet Sir Thomas Holdich, sent by King Edward VII to settle the border between Argentina and Chile. They sing a welcome in Welsh and tell him they have lived under the flag of Argentina, and the valley stays in Argentina.[[cite:wl-chubut-1902]]",
     "Yn Ysgol Rhif 18 yn Río Corintos mae Cymry Cwm Hyfryd yn cyfarfod Syr Thomas Holdich, a anfonwyd gan y Brenin Edward VII i bennu’r ffin rhwng yr Ariannin a Chile. Canant groeso yn Gymraeg a dweud wrtho iddynt fyw dan faner yr Ariannin, ac erys y cwm yn yr Ariannin.[[cite:wl-chubut-1902]]", 0, "", ""),
    ("today", 1997, 0, 0, "", "Teachers from Wales for Y Wladfa", "Athrawon o Gymru i’r Wladfa",
     "The Welsh Language Project begins sending teachers from Wales to teach Welsh in the Chubut valley and the Andes, where bilingual Welsh and Spanish schools now stand.[[cite:ib-walescom,patagonia-wales]]",
     "Mae Cynllun yr Iaith Gymraeg yn dechrau anfon athrawon o Gymru i ddysgu Cymraeg yn nyffryn Camwy a’r Andes, lle saif ysgolion dwyieithog Cymraeg a Sbaeneg heddiw.[[cite:ib-walescom,patagonia-wales]]", 0, "", ""),
    ("today", 2015, 0, 0, "", "A hundred and fifty years of Y Wladfa", "Cant a hanner o flynyddoedd y Wladfa",
     "The First Minister of Wales, Carwyn Jones, goes out to Chubut for the hundred and fiftieth anniversary of the landing. He hears Welsh widely spoken, visits three bilingual schools and lays a wreath at the tomb of Lewis Jones.[[cite:g41-gov-fmpatagonia]]",
     "Mae Prif Weinidog Cymru, Carwyn Jones, yn mynd allan i Chubut ar gyfer pen-blwydd y glanio yn 150. Mae’n clywed y Gymraeg yn cael ei siarad yn eang, yn ymweld â thair ysgol ddwyieithog ac yn gosod torch ar fedd Lewis Jones.[[cite:g41-gov-fmpatagonia]]", 0, "", ""),
]
FOLD = {ev[5]: "y-wladfa" for ev in EVENTS}   # each opens the full Y Wladfa story (src/eventpages.py)
# ...at the part of the story that tells it (outside review, 24 Nov 2026): title -> the English heading of that part
# in src/event_long_wladfa.py, whose id the page gives it (the build stops if one is missing).
FOLD_AT = {
    "Patagonia is named for a Welsh colony": "Why Patagonia?",
    "Lewis Jones and Love Jones-Parry go to see Patagonia": "The scouting voyage",
    "The advance party reaches New Bay": "Getting the shore ready",
    "Caer Antur on the Camwy": "Landing at New Bay",
    "Friends on the plain": "Friends on the plain",
    "Water from the river": "Rachel Jenkins and the water",
    "The land is theirs": "Rachel Jenkins and the water",
    "Cwm Hyfryd, the pleasant valley": "Riding to the Andes",
    "The railway to the valley, and Trelew": "Towns, chapels and a printing press",
    "Y Drafod": "Towns, chapels and a printing press",
    "The vote at the school": "The vote at the school, 1902",
    "Teachers from Wales for Y Wladfa": "Welsh in Argentina today",
    "A hundred and fifty years of Y Wladfa": "Welsh in Argentina today",
}


# ---------- On this day (same shape as OTD in src/onthisday.py, with sources) ----------
OTD_CITES = {
    "ov-otd-aaron": dict(short=("El Chubut, 2015", "El Chubut, 2015"), t="Destacan la figura de Aaron Jenkins a 136 años de su muerte",
        by=("El Chubut (Trelew), 16 June 2015", "El Chubut (Trelew), 16 Mehefin 2015"),
        note=("Aaron Jenkins, born 31 August 1831, pioneer, explorer and coal miner; after the great drought of 1867 he and his wife Rachel saw that the river Chubut ran higher than the sown land, opened a ditch and saw the water reach the fields, and the Welsh turned to farming; he was killed on 16 June 1879 while guarding a prisoner, the first martyr of the Welsh colony; a monolith to him and his wife stands at Glyn Du, south of Trelew, near Capel Moriah, where the Jenkins farm was, a few metres from the first irrigation canal.",
              "Aaron Jenkins, a aned 31 Awst 1831, arloeswr, fforiwr a glöwr; wedi sychder mawr 1867 gwelodd ef a’i wraig Rachel fod afon Camwy yn llifo’n uwch na’r tir a heuwyd, agorasant ffos a gweld y dŵr yn cyrraedd y caeau, a throdd y Cymry at ffermio; fe’i lladdwyd ar 16 Mehefin 1879 wrth warchod carcharor, merthyr cyntaf y Wladfa; saif carreg goffa iddo ef a’i wraig yng Nglyn Du, i’r de o Drelew, ger Capel Moriah, lle’r oedd fferm y Jenkinsiaid, ychydig fetrau o’r gamlas ddyfrhau gyntaf."),
        url="https://www.elchubut.com.ar/regionales/2015-6-16-destacan-la-figura-de-aaron-jenkins-a-136-anos-de-su-muerte", lang="es"),
}
OTD = [
    ("02-28", 1837, "born", "Edwyn Cynrig Roberts", "Edwyn Cynrig Roberts",
     "The pioneer of Y Wladfa is born on Bryn farm between Cilcain and Nannerch in Flintshire. He would fly the Red Dragon on the shore of Patagonia to welcome the Mimosa.",
     "Ganed arloeswr y Wladfa ar fferm y Bryn rhwng Cilcain a Nannerch yn Sir y Fflint. Byddai’n chwifio’r Ddraig Goch ar draeth Patagonia i groesawu’r Mimosa.",
     "person-edwyn-cynrig-roberts.html", "wl-dwb-edwyn"),
    ("06-16", 1879, "died", "Aaron Jenkins", "Aaron Jenkins",
     "Aaron Jenkins of Mountain Ash, who with his wife Rachel first led the water of the Camwy onto the fields of Y Wladfa, dies guarding a prisoner. The colony remembers him as its first martyr.",
     "Bu farw Aaron Jenkins o Aberpennar, a arweiniodd gyda’i wraig Rachel ddŵr Camwy i gaeau’r Wladfa gyntaf, wrth warchod carcharor. Mae’r Wladfa’n ei gofio fel ei merthyr cyntaf.",
     "person-rachel-jenkins.html", "ov-otd-aaron"),
]


# ---------- the landing page ----------
g = {}


def setup(build_globals):
    g.update(build_globals)


READS = [  # (link, label EN, label CY, title EN, title CY, line EN, line CY)
    ("event-y-wladfa.html", "The full story · 13 min", "Y stori lawn · 13 mun", "Y Wladfa: the Welsh in Patagonia", "Y Wladfa: y Cymry ym Mhatagonia",
     "A preacher’s dream, a ship from Liverpool, a desert shore, the friendship of the Tehuelche and the water that saved a colony.",
     "Breuddwyd pregethwr, llong o Lerpwl, traeth anial, cyfeillgarwch y Tehuelche a’r dŵr a achubodd wladfa."),
    ("event-the-welsh-tract.html", "Pennsylvania, 1680s", "Pennsylvania, 1680au", "The Welsh Tract", "Y Tir Cymreig",
     "The Welsh Quakers who hoped for a barony of their own in Pennsylvania, and left Merion, Haverford and Radnor on the map.",
     "Y Crynwyr Cymreig a obeithiai am farwniaeth eu hunain ym Mhennsylvania, ac a adawodd Merion, Haverford a Radnor ar y map."),
    ("story-madog.html", "Long read", "Erthygl", "Madog and the Welsh Indians", "Madog a’r Indiaid Cymreig",
     "Welsh tradition holds that Madog ab Owain Gwynedd sailed west and found a land beyond the ocean, three centuries before Columbus.",
     "Yn ôl traddodiad Cymru hwyliodd Madog ab Owain Gwynedd tua’r gorllewin a chanfod gwlad dros y môr, dair canrif cyn Columbus."),
    ("story-world.html", "Long read", "Erthygl", "Wales and the wider world", "Cymru a’r byd mawr",
     "From the saints of Llydaw to the engineers of Yuzovka and the missionaries of the Khasi Hills: the Welsh around the world.",
     "O seintiau Llydaw i beirianwyr Yuzovka a chenhadon Bryniau Khasia: y Cymry o amgylch y byd."),
    ("story-brittany.html", "Long read", "Erthygl", "Brittany: the Britons over the sea", "Llydaw: y Brythoniaid dros y môr",
     "The first Welsh overseas: the Britons who crossed to Armorica in the 400s and 500s and gave it a new name.",
     "Y Cymry tramor cyntaf: y Brythoniaid a groesodd i Armorica yn yr 400au a’r 500au a rhoi enw newydd iddi."),
    ("family-history.html", "Guide", "Canllaw", "Finding your Welsh family", "Dod o hyd i’ch teulu Cymreig",
     "For the great-grandchildren of the Welsh who left: how to trace a family back to Wales.",
     "I or-wyrion y Cymry a adawodd: sut i olrhain teulu’n ôl i Gymru."),
    ("story-griffith-park-griffith-j-griffith.html", "Los Angeles, 1896", "Los Angeles, 1896", "Griffith Park: the farm boy from Bettws", "Parc Griffith: bachgen fferm o Fetws",
     "At Christmas in 1896 a man from a farm near Bridgend gave the people of Los Angeles five square miles of mountain for a park, and he left the money for its famous observatory.",
     "Adeg Nadolig 1896 rhoddodd gŵr o fferm ger Pen-y-bont ar Ogwr bum milltir sgwâr o fynydd yn barc i bobl Los Angeles, a gadawodd yr arian at ei harsyllfa enwog."),
    ("story-old-bill-williams-mountain-man.html", "The Rocky Mountains, 1787–1849", "Y Mynyddoedd Creigiog, 1787–1849", "Old Bill Williams, mountain man of a Welsh family", "Old Bill Williams, gŵr y mynyddoedd o deulu Cymreig",
     "The red-headed preacher who lived among the Osage, trapped beaver in the Rocky Mountains and gave his name to a mountain in Arizona.",
     "Y pregethwr pengoch a fu’n byw ymhlith yr Osage, a drapiai afancod yn y Mynyddoedd Creigiog ac a roddodd ei enw i fynydd yn Arizona."),
]

PEOPLE = [  # the five of Y Wladfa first, then others who crossed the sea
    "michael-d-jones", "lewis-jones-patagonia", "edwyn-cynrig-roberts", "rachel-jenkins", "love-jones-parry",
    "llwyd-ap-iwan", "madog", "john-evans-waunfawr", "samson", "morgan-john-rhys", "john-hughes-yuzovka",
]

STATS = [  # (big figure, line EN, line CY, source keys)
    ("1865", "the Mimosa sails from Liverpool, 28 May", "y Mimosa’n hwylio o Lerpwl, 28 Mai", "wl-merco-2005,wl-howat"),
    ("c. 150", "settlers land at New Bay, 28 July", "o ymfudwyr yn glanio yn y Bae Newydd, 28 Gorffennaf", "g33-bbc-patagonia,wl-howat"),
    ("40,000", "acres of the Welsh Tract in Pennsylvania", "erw o’r Tir Cymreig ym Mhennsylvania", "g27-glenn-merion"),
    ("c. 5,000", "people in Chubut who may speak Welsh today", "o bobl yn Chubut a all siarad Cymraeg heddiw", "g33-bbc-mag-wladfa"),
]

WORDS = [  # (word, say it, EN, CY)
    ("Y Wladfa", "uh WLAD-va", "“The colony”: the Welsh settlement in Patagonia.", "Y wladfa Gymreig ym Mhatagonia."),
    ("Camwy", "KAM-wee", "The Welsh name of the river Chubut, the winding river.", "Enw Cymraeg afon Chubut, yr afon droellog."),
    ("Cwm Hyfryd", "koom HUV-rid", "“The pleasant valley” under the Andes, where Trevelin and Esquel stand.", "Y cwm dan yr Andes lle saif Trevelin ac Esquel."),
    ("Trelew", "treh-LEH-oo", "“Lewis’s town”, named after Lewis Jones of Caernarfon.", "“Tref Lewis”, a enwyd ar ôl Lewis Jones o Gaernarfon."),
    ("Gŵyl y Glaniad", "gooil uh GLAN-yad", "The Festival of the Landing, kept every 28 July.", "Gŵyl y glanio, a gedwir bob 28 Gorffennaf."),
]

QUIZ = [  # (question EN, CY, answer EN, CY, link)
    ("What was the name of the ship that carried the first settlers to Patagonia in 1865?", "Beth oedd enw’r llong a gludodd yr ymfudwyr cyntaf i Batagonia yn 1865?",
     "The Mimosa, a tea clipper that sailed from Liverpool on 28 May 1865.", "Y Mimosa, llong de a hwyliodd o Lerpwl ar 28 Mai 1865.", "event-y-wladfa.html#the-voyage-of-the-mimosa"),
    ("Which town in Argentina is named after a printer from Caernarfon?", "Pa dref yn yr Ariannin a enwyd ar ôl argraffydd o Gaernarfon?",
     "Trelew, Lewis’s town, after Lewis Jones.", "Trelew, tref Lewis, ar ôl Lewis Jones.", "person-lewis-jones-patagonia.html"),
    ("Whose idea, the colony remembers, was it to lead the river onto the dry fields?", "Syniad pwy, yn ôl cof y Wladfa, oedd arwain yr afon i’r caeau sych?",
     "Rachel Jenkins of Mountain Ash, whose husband Aaron cut the first ditch in 1867.", "Rachel Jenkins o Aberpennar, y torrodd ei gŵr Aaron y ffos gyntaf yn 1867.", "person-rachel-jenkins.html"),
    ("What did Edwyn Cynrig Roberts name the old fort on the Camwy?", "Beth a enwodd Edwyn Cynrig Roberts yr hen gaer ar lan Camwy?",
     "Caer Antur, the Fort of Adventure.", "Caer Antur.", "person-edwyn-cynrig-roberts.html"),
    ("Where is Porth Madryn’s name from?", "O ble daw enw Porth Madryn?",
     "From Madryn in Llŷn, the home of Love Jones-Parry, who went out with Lewis Jones in 1862.", "O Fadryn yn Llŷn, cartref Love Jones-Parry, a aeth allan gyda Lewis Jones yn 1862.", "person-love-jones-parry.html"),
    ("In which year did the Welsh of Cwm Hyfryd meet the border commission at the school?", "Ym mha flwyddyn y cyfarfu Cymry Cwm Hyfryd â chomisiwn y ffin yn yr ysgol?",
     "1902, on 30 April, at School No. 18 at Río Corintos.", "1902, ar 30 Ebrill, yn Ysgol Rhif 18 yn Río Corintos.", "event-y-wladfa.html#the-vote-at-the-school-1902"),
]

INTRO_EN = [
    "## Who were the Welsh who left?",
    "For as long as there has been a Wales, its people have crossed the sea. In the 400s and 500s Britons from Wales and Cornwall sailed to Armorica and gave it a new name, Brittany, and a language that is a sister of Welsh. Welsh tradition holds that Madog ab Owain Gwynedd sailed west in 1170 and found a land beyond the ocean.[[cite:powel-1584]] In the 1680s Welsh Quakers bought about forty thousand acres in Pennsylvania, hoping to govern themselves in their own faith and language, and their names are still on the map at Merion, Haverford and Radnor.[[cite:g27-glenn-merion]]",
    "In the century of coal and slate, thousands more followed the work to the mines and quarries of America, to Australia and to Canada. Most went one family at a time, and within a generation or two many of their grandchildren spoke only English. One man set out to change that. Michael D. Jones of Llanuwchllyn and Bala, who had seen the Welsh of America losing their language, asked a bold question: what if the Welsh went together, to land of their own, and built a country where Welsh would be the language of the chapel, the school, the court and the market?[[cite:pi-mdj-dwb,g33-bbc-mag-wladfa]]",
    "## A new Wales in Patagonia",
    "His answer was Y Wladfa. On 28 July 1865 a little over a hundred and fifty settlers came ashore from the Mimosa at New Bay in Patagonia, met on the hilltop by Edwyn Cynrig Roberts flying the Red Dragon.[[cite:wl-dwb-edwyn,g33-bbc-patagonia]] The first years were hard, and they lived through them with the friendship of the Tehuelche, who taught them to hunt on the plain, and with the water of the Camwy, which Rachel and Aaron Jenkins first led onto the fields in 1867.[[cite:wl-merco-2005]] From that ditch grew the canals of the valley, the towns of Rawson, Gaiman, Trelew and Dolavon, the chapels, the eisteddfod and the newspaper Y Drafod, and in the Andes the settlements of Cwm Hyfryd.[[cite:ib-walescom,wl-chubut-1902]]",
    "It worked. More than a century and a half later Welsh is still spoken, sung and taught in the valley of the Camwy and under the Andes, and every 28 July the Welsh of Chubut keep Gŵyl y Glaniad, the festival of the landing.[[cite:g33-bbc-mag-wladfa,wl-merco-2021]] On this page are the stories, the people and the dates of the Wales that went overseas.",
]
INTRO_CY = [
    "## Pwy oedd y Cymry a adawodd?",
    "Cyhyd ag y bu Cymru, mae ei phobl wedi croesi’r môr. Yn yr 400au a’r 500au hwyliodd Brythoniaid o Gymru a Chernyw i Armorica a rhoi enw newydd iddi, Llydaw, ac iaith sy’n chwaer i’r Gymraeg. Yn ôl traddodiad Cymru hwyliodd Madog ab Owain Gwynedd tua’r gorllewin yn 1170 a chanfod gwlad dros y môr.[[cite:powel-1584]] Yn yr 1680au prynodd Crynwyr o Gymru tua deugain mil o erwau ym Mhennsylvania, gan obeithio llywodraethu eu hunain yn eu ffydd a’u hiaith eu hunain, ac mae eu henwau ar y map o hyd yn Merion, Haverford a Radnor.[[cite:g27-glenn-merion]]",
    "Yng nghanrif y glo a’r llechi dilynodd miloedd yn rhagor y gwaith i fwyngloddiau a chwareli America, i Awstralia ac i Ganada. Aeth y rhan fwyaf fesul teulu, ac o fewn cenhedlaeth neu ddwy nid oedd gan lawer o’u hwyrion ond Saesneg. Aeth un dyn ati i newid hynny. Gofynnodd Michael D. Jones o Lanuwchllyn a’r Bala, a welsai Gymry America yn colli eu hiaith, gwestiwn mentrus: beth pe bai’r Cymry’n mynd gyda’i gilydd, i dir eu hunain, a chodi gwlad lle byddai’r Gymraeg yn iaith y capel, yr ysgol, y llys a’r farchnad?[[cite:pi-mdj-dwb,g33-bbc-mag-wladfa]]",
    "## Cymru newydd ym Mhatagonia",
    "Y Wladfa oedd ei ateb. Ar 28 Gorffennaf 1865 daeth ychydig dros gant a hanner o ymfudwyr i’r lan o’r Mimosa yn y Bae Newydd ym Mhatagonia, a’u croesawu ar ben y bryn gan Edwyn Cynrig Roberts yn chwifio’r Ddraig Goch.[[cite:wl-dwb-edwyn,g33-bbc-patagonia]] Roedd y blynyddoedd cyntaf yn galed, a daethant drwyddynt gyda chyfeillgarwch y Tehuelche, a’u dysgodd i hela ar y paith, a gyda dŵr Camwy, a arweiniwyd i’r caeau gyntaf gan Rachel ac Aaron Jenkins yn 1867.[[cite:wl-merco-2005]] O’r ffos honno tyfodd camlesi’r dyffryn, trefi Rawson, y Gaiman, Trelew a Dolavon, y capeli, yr eisteddfod a’r papur newydd Y Drafod, ac yn yr Andes aneddiadau Cwm Hyfryd.[[cite:ib-walescom,wl-chubut-1902]]",
    "Fe lwyddodd. Fwy na chanrif a hanner yn ddiweddarach siaredir, cenir a dysgir y Gymraeg o hyd yn nyffryn Camwy a than yr Andes, a phob 28 Gorffennaf mae Cymry Chubut yn cadw Gŵyl y Glaniad.[[cite:g33-bbc-mag-wladfa,wl-merco-2021]] Ar y dudalen hon mae straeon, pobl a dyddiadau’r Gymru a aeth dros y môr.",
]
DYK = ("There is a town in Argentina called Trelew, Lewis’s town, named after Lewis Jones of Caernarfon, and Trelew and Caernarfon are twinned today.[[cite:g33-pcw-lewisjones,wl-merco-2021]]",
       "Mae tref yn yr Ariannin o’r enw Trelew, tref Lewis, a enwyd ar ôl Lewis Jones o Gaernarfon, ac mae Trelew a Chaernarfon wedi’u gefeillio heddiw.[[cite:g33-pcw-lewisjones,wl-merco-2021]]")

CSS = """
.ov-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.8rem;margin:1.4rem 0 0}
.ov-stats div{border:1px solid var(--line);border-radius:12px;padding:.9rem 1rem;background:var(--slate)}
.ov-stats b{display:block;font:600 1.9rem/1.1 var(--f-display);color:var(--gold,#e8c65a)}
.ov-stats span{font-size:.92rem;line-height:1.45;color:var(--muted)}
.ov-dyk{max-width:46rem;border-left:3px solid var(--gold,#e8c65a);padding:.6rem 1rem;margin:0;font-size:1.08rem;line-height:1.6}
.ov-quiz{max-width:46rem;display:grid;gap:.6rem}
.ov-quiz details{border:1px solid var(--line);border-radius:10px;padding:.7rem .95rem;background:var(--slate)}
.ov-quiz summary{cursor:pointer;font-weight:600;line-height:1.45}
.ov-quiz p{margin:.6rem 0 0;line-height:1.55}
"""


def _people_cards():
    D = g["D"]
    person = {p[0]: p for p in D.PEOPLE}
    bi, e = g["bi"], g["e"]
    out = []
    for s in PEOPLE:
        p = person.get(s)
        if p:
            out.append(f'<a href="person-{p[0]}.html" data-era="{p[1]}">{g["see_pic"]([f"person-{p[0]}.html"])}<b>{bi(p[3], p[4])}</b>'
                       f'<span class="dt">{e(p[2])}</span><span class="d">{bi(p[5], p[6])}</span></a>')
    return f'<div class="tp-people">{"".join(out)}</div>'


def _moments():
    bi, yl = g["bi"], g["year_label"]
    D, EP = g["D"], g["EP"]
    want = {ev[5] for ev in EVENTS} | {"Y Wladfa", "The Welsh Tract", "Madog sails west"}
    evs = [ev for ev in D.EVENTS if ev[5] in want]
    lis = "".join(f'<li><time>{bi(yl(ev), yl(ev, True))}</time><div><b><a href="{EP.href(ev)}">{bi(ev[5], ev[6])}</a></b><p>{bi(ev[7], ev[8])}</p></div></li>' for ev in evs)
    return f'<ol class="tp-ev">{lis}</ol><p><a class="btn" href="timeline.html">{bi("The whole timeline", "Y llinell amser gyfan")} →</a></p>'


def page():
    bi, e, section = g["bi"], g["e"], g["section"]
    reads = "".join(f'<a href="{h}"><span class="n">{bi(len_, lcy)}</span><b>{bi(ten, tcy)}</b><span class="d">{bi(den, dcy)}</span></a>'
                    for h, len_, lcy, ten, tcy, den, dcy in READS)
    stats = "".join(f'<div><b>{e(n)}</b><span>{bi(en + f"[[cite:{k}]]", cy + f"[[cite:{k}]]")}</span></div>' for n, en, cy, k in STATS)
    words = "".join(f'<dt>{e(w)} <small>({e(say)})</small></dt><dd>{bi(en, cy)}</dd>' for w, say, en, cy in WORDS)
    quiz = "".join(f'<details><summary>{bi(qen, qcy)}</summary><p><a href="{h}">{bi(aen, acy)}</a></p></details>'
                   for qen, qcy, aen, acy, h in QUIZ)
    main = (g["hero"]("industrial", f'<a href="index.html">{g["SITE"]}</a> / <a href="topic-abroad.html">{bi("The Welsh abroad", "Y Cymry ar wasgar")}</a>', "book",
                      "The Welsh overseas", "Y Cymry tramor", "The Welsh overseas", "Y Cymry tramor",
                      "How the people of Wales took their language, their chapels and their songs across the oceans, and built a new Wales in Patagonia.",
                      "Sut yr aeth pobl Cymru â’u hiaith, eu capeli a’u caneuon dros y moroedd, a chodi Cymru newydd ym Mhatagonia.", art="ship")
            + section(g["prose_bi"](INTRO_EN, INTRO_CY, "story prose") + f'<div class="ov-stats">{stats}</div>', top=True)
            + section(f'<div class="ref-desk tp-reads">{reads}</div>', "Read the stories", "Darllen y straeon")
            + section(_people_cards(), "The people who went", "Y bobl a aeth")
            + section(f'<p class="ov-dyk">{bi(*DYK)}</p>', "Did you know?", "Wyddech chi?")
            + section(_moments(), "Key moments", "Eiliadau allweddol")
            + section(f'<div class="tp-two"><div><h3 class="tp-h">{bi("Words to know", "Geiriau i’w gwybod")}</h3><dl class="tp-az">{words}</dl></div>'
                      f'<div><h3 class="tp-h">{bi("Test yourself", "Profwch eich hun")}</h3><div class="ov-quiz">{quiz}</div>'
                      f'<p><a class="btn" href="quiz.html">{bi("The full quiz", "Y cwis llawn")} →</a></p></div></div>', "Look it up", "Chwilio’r hanes"))
    return g["page"]("welsh-overseas.html", "The Welsh overseas: Y Cymry tramor · History of Wales",
                     "The Welsh who crossed the oceans: Y Wladfa in Patagonia, the Welsh Tract in Pennsylvania, Madog, Brittany, and the people who went, with the key dates.",
                     main, era="industrial", og_type="website", ld=g["RP"].ld_article("The Welsh overseas", "The Welsh who crossed the oceans, and Y Wladfa in Patagonia"),
                     track="page:welsh-overseas")
