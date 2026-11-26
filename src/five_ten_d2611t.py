"""Ten-minute top-up, batch d2611t (26 November 2026): the sources for the new parts of the Tryweryn, MAC and
Free Wales Army long reads (the new paragraphs themselves are in src/tryweryn.py and src/mac.py)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("td2611t-dp-lastdays", ("Daily Post, 2015", "Daily Post, 2015"),
   "Tryweryn: the last days of the village school and chapel remembered (Eryl Crump, 14 October 2015)",
   ("North Wales Live / Daily Post", "North Wales Live / Daily Post"),
   ("The people of Cwm Tryweryn began packing and moving out in early 1963; the village school closed in July 1963, "
    "and its teacher Martha Roberts said the children could all trace their ancestors in the school register; the last "
    "service in the chapel was held that September; Mabel Evans: ‘Christmas it may be, but there is sadness in our "
    "hearts’; Aeron Prysor Jones, then about ten, remembered his home Ty’n y Bont flattened to the ground; the "
    "children went on to Ysgol Cwm Tirmynach and Ysgol Maesywaen; a new chapel was built on the eastern shore.",
    "Dechreuodd pobl Cwm Tryweryn bacio a gadael yn gynnar yn 1963; caeodd ysgol y pentref ym mis Gorffennaf 1963, a "
    "dywedodd ei hathrawes Martha Roberts y gallai’r plant i gyd olrhain eu hynafiaid yng nghofrestr yr ysgol; "
    "cynhaliwyd yr oedfa olaf yn y capel y mis Medi hwnnw; Mabel Evans: ‘Nadolig yw hi, ond mae tristwch yn ein "
    "calonnau’; cofiai Aeron Prysor Jones, tua deg oed ar y pryd, weld ei gartref, Ty’n y Bont, yn cael ei chwalu i’r "
    "llawr; aeth y plant i Ysgol Cwm Tirmynach ac Ysgol Maesywaen; codwyd capel newydd ar y lan ddwyreiniol."),
   "https://www.dailypost.co.uk/news/north-wales-news/tryweryn-last-days-village-school-10256873")

_c("td2611t-dp-heatwave", ("Daily Post, 2022", "Daily Post, 2022"),
   "Heatwave uncovers ghostly remains of Welsh village flooded to create reservoir (23 July 2022)",
   ("North Wales Live / Daily Post", "North Wales Live / Daily Post"),
   ("In the hot summer of 2022 the level of Llyn Celyn fell and uncovered the place where Capel Celyn stood: "
    "photographs by Rhodri Owen showed dry, cracked ground, tree stumps and pieces of crockery; the village had a post "
    "office, a school and a chapel with a cemetery, and twelve houses and farms went under the water.",
    "Yn haf poeth 2022 gostyngodd lefel Llyn Celyn a dadorchuddio’r man lle safai Capel Celyn: dangosai lluniau Rhodri "
    "Owen dir sych, craciog, bonion coed a darnau o lestri; roedd gan y pentref swyddfa bost, ysgol a chapel â mynwent, "
    "ac aeth deuddeg o dai a ffermydd o dan y dŵr."),
   "https://www.dailypost.co.uk/news/north-wales-news/heatwave-uncovers-ghostly-remains-welsh-24570106")

_c("td2611t-dp-millward", ("Daily Post, 2020", "Daily Post, 2020"),
   "Prince Charles ‘deeply saddened’ at death of lecturer who gave him Welsh lessons (Sarah Hodgson, 28 April 2020)",
   ("North Wales Live / Daily Post", "North Wales Live / Daily Post"),
   ("Dr Tedi Millward of Aberystwyth, born in Cardiff in 1930, co-founder of the Welsh Language Society (credited with "
    "helping to win legal standing for Cymraeg in 1967) and a Plaid Cymru candidate in Cardiganshire, tutored Prince "
    "Charles in Cymraeg before the investiture of 1969; he was against the investiture (‘I wasn’t in favour of him "
    "becoming Prince of Wales. And he knew it’) but in the end got on well with him; the prince wrote that he had "
    "‘learned an immense amount from him about the Welsh language and about the history of Wales’.",
    "Bu Dr Tedi Millward o Aberystwyth, a aned yng Nghaerdydd yn 1930, un o sefydlwyr Cymdeithas yr Iaith (a gaiff glod "
    "am helpu i ennill statws cyfreithiol i’r Gymraeg yn 1967) ac ymgeisydd Plaid Cymru yng Ngheredigion, yn dysgu "
    "Cymraeg i’r Tywysog Charles cyn Arwisgo 1969; roedd yn erbyn yr Arwisgo ond daeth ymlaen yn dda ag ef yn y diwedd; "
    "ysgrifennodd y tywysog iddo ddysgu llawer iawn ganddo am yr iaith Gymraeg ac am hanes Cymru."),
   "https://www.dailypost.co.uk/news/north-wales-news/aberystwyth-lecturer-who-gave-prince-18161119")

_c("td2611t-poa1936", ("Public Order Act 1936", "Deddf Trefn Gyhoeddus 1936"),
   "Public Order Act 1936, section 1: prohibition of uniforms in connection with political objects",
   ("legislation.gov.uk (The National Archives)", "legislation.gov.uk (Yr Archifau Cenedlaethol)"),
   ("Anyone who in a public place or at a public meeting wears uniform signifying his association with any political "
    "organisation or with the promotion of any political object is guilty of an offence; a chief officer of police may, "
    "with a Secretary of State’s consent, allow such a uniform on a ceremonial or special occasion.",
    "Mae unrhyw un sy’n gwisgo, mewn man cyhoeddus neu mewn cyfarfod cyhoeddus, lifrai sy’n dangos ei gysylltiad ag "
    "unrhyw fudiad gwleidyddol neu â hyrwyddo unrhyw amcan gwleidyddol yn euog o drosedd; gall prif swyddog yr heddlu, "
    "gyda chaniatâd Ysgrifennydd Gwladol, ganiatáu lifrai o’r fath ar achlysur seremonïol neu arbennig."),
   "https://www.legislation.gov.uk/ukpga/Edw8and1Geo6/1/6/section/1")
