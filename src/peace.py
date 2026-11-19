# The voice of Wales for peace, 1848–1938: the long read that joins Henry Richard and the Peace Society, the
# Woodrow Wilson Chair at Aberystwyth, the Message of Peace and Goodwill, the Women's Peace Petition and the Temple
# of Peace (story-voice-for-peace.html, /en/long-reads/voice-for-peace, /cy/erthyglau/llais-dros-heddwch: CY_NAMES in
# src/routes.py). From Ifan's pasted draft (19 November 2026), every fact checked again the same day.
#
# Kept short where the site already has the detail: the petition's tour of America is on the event page "The women’s
# peace petition" (src/event_more_modern.py), Henry Richard's life on person-henry-richard.html, the Temple on the
# event page "Bomb at the Temple of Peace" (its cites g36-*, g16-* are reused here).
# Corrections to the draft:
#  - Henry Richard was a Congregational minister (Old Kent Road), son of a Calvinistic Methodist minister (DWB).
#  - The DWB on Lord Davies does not say "first of its kind in Great Britain": that difference is left out. It says he
#    raised and commanded the 14th Royal Welch Fusiliers at home and in France until 1916 (not "the trenches").
#  - The draft's WCIA timeline, Minnie James, Aberystwyth history, Hansard and NLW archives addresses could not be
#    confirmed: not used. Hansard vote figures are not given; DWB says only that he "carried" the motion.
#  - The 1856 Treaty of Paris memorial is left out, as the draft advised.
#  - The petition website does not yet have every name typed: volunteers are transcribing them (NLW, 2024).
#  - "From 1923 every 18 May" is not certain (WCIA has a Goodwill Day in May 1922): the page says it "came to be".
#  - Jones, Wales and the Quest for Peace: the publisher dates it 1970 (catalogues say 1969).

from peace_en import P as _EN
from peace_cy import P as _CY
from refs import B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "richard": _f("Portrait of Henry Richard (4674579).jpg", "Charles William Walton; National Library of Wales", _PD,
                  "Henry Richard of Tregaron, the Apostle of Peace, secretary of the Peace Society and member for Merthyr Tydfil",
                  "Henry Richard o Dregaron, Apostol Heddwch, ysgrifennydd y Gymdeithas Heddwch ac aelod dros Ferthyr Tudful", 719, 1000),
    "oldcollege": _f("Aberystwyth University Old College 02.jpg", "Jopparn", _SA4,
                     "The Old College at Aberystwyth, home of the first department of international politics in the world, founded in 1919",
                     "Yr Hen Goleg yn Aberystwyth, cartref yr adran gwleidyddiaeth ryngwladol gyntaf yn y byd, a sefydlwyd yn 1919", 1280, 853),
    "annie": _f("Annie Jane Hughes-Griffiths (5227587).jpg", "Gyde & Pickford; National Library of Wales", _PD,
                "Annie Hughes Griffiths of Llangeitho, who carried the women’s peace petition to America in 1924",
                "Annie Hughes Griffiths o Langeitho, a gariodd ddeiseb heddwch y menywod i America yn 1924", 624, 1000),
    "temple": _f("Interior of the Cardiff Temple of Peace.jpg", "BristolIcarus", _SA4,
                 "Inside the Temple of Peace in Cathays Park, Cardiff, opened on 23 November 1938",
                 "Y tu mewn i’r Deml Heddwch ym Mharc Cathays, Caerdydd, a agorwyd ar 23 Tachwedd 1938", 1280, 853),
}
TOP = "Temple of Peace and Health, Cardiff.JPG"
TOP_CREDIT = ("Ham", "CC BY-SA 3.0", _SA3[1],
              "The Temple of Peace and Health in Cathays Park, Cardiff, built by Lord Davies and opened in 1938",
              "Y Deml Heddwch ac Iechyd ym Mharc Cathays, Caerdydd, a adeiladwyd gan yr Arglwydd Davies ac a agorwyd yn 1938")

STORY = dict(id="voice-for-peace", era="modern", art="book", mins=7, figs=FIGS,
  people=["henry-richard", "annie-hughes-griffiths", "gwendoline-margaret-davies", "david-davies-llandinam"],
  places=[],
  events=["The women’s peace petition", "The Urdd is founded"],
  links=[("person-henry-richard.html", "Henry Richard, the Apostle of Peace", "Henry Richard, Apostol Heddwch"),
         ("person-annie-hughes-griffiths.html", "Annie Hughes Griffiths", "Annie Hughes Griffiths"),
         ("person-gwendoline-margaret-davies.html", "Gwendoline and Margaret Davies", "Gwendoline a Margaret Davies"),
         ("story-wales-at-war.html", "Wales at War", "Cymru yn y Rhyfel")],
  en="The voice of Wales for peace, 1848–1938",
  cy="Llais Cymru dros heddwch, 1848–1938",
  sumEn="From Henry Richard of Tregaron to 390,296 women who signed their names for peace: how Wales gave the world its first department of international politics, a children’s message sent out since 1922, and a Temple of Peace opened by a mother from Dowlais.",
  sumCy="O Henry Richard o Dregaron i 390,296 o fenywod a lofnododd eu henwau dros heddwch: sut y rhoddodd Cymru i’r byd ei adran gyntaf mewn gwleidyddiaeth ryngwladol, neges gan blant a anfonwyd ers 1922, a Theml Heddwch a agorwyd gan fam o Ddowlais.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "voice-for-peace": dict(dwb=["henry-richard", "annie-hughes-griffiths"], items=[
   (_B, "Goronwy J. Jones", "Wales and the Quest for Peace: from the close of the Napoleonic Wars to the outbreak of the Second World War",
    "University of Wales Press, Cardiff, 1970",
    "The history of the Welsh peace movement, from Henry Richard to the League of Nations.",
    "Hanes mudiad heddwch Cymru, o Henry Richard i Gynghrair y Cenhedloedd.",
    "https://www.uwp.co.uk/book/wales-and-the-quest-for-peace/"),
   (_W, "National Library of Wales", "The Welsh Women’s Peace Petition", "peacepetition.library.wales",
    "Pictures of every handwritten page, with the names being written out by volunteers so they can be searched by place.",
    "Lluniau o bob tudalen mewn llawysgrifen, gyda’r enwau’n cael eu hysgrifennu gan wirfoddolwyr fel y gellir eu chwilio fesul lle.",
    "https://peacepetition.library.wales"),
   (_W, "Welsh Centre for International Affairs", "#AnniesDiary100: retracing the America Peace Tour of 1924", "wcia.org.uk",
    "The journey of the four women of Wales across America, day by day, from Annie Hughes Griffiths’s diary.",
    "Taith pedair menyw Cymru ar draws America, ddydd wrth ddydd, o ddyddiadur Annie Hughes Griffiths.",
    "https://www.wcia.org.uk/?p=38514"),
   (_W, "Urdd Gobaith Cymru", "Background and history of the Message of Peace and Goodwill", "urdd.cymru",
    "The story of the message and the messages of past years.", "Hanes y neges a negeseuon y blynyddoedd a fu.",
    "https://www.urdd.cymru/en/peace-and-goodwill/archive-message/"),
 ]),
}

# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_NLW = ("National Library of Wales", "Llyfrgell Genedlaethol Cymru")
_ABER = ("Aberystwyth University", "Prifysgol Aberystwyth")
CITES = dict([
    _src("pz-dnb-richard", "Dictionary of National Biography", "Dictionary of National Biography", "Richard, Henry (1812–1888)",
         "Dictionary of National Biography, vol. 48, 1896", "Dictionary of National Biography, cyf. 48, 1896",
         "Elected for Merthyr Tydfil in 1868; his care for Welsh affairs won him the name of “the Member for Wales”.",
         "Etholwyd dros Ferthyr Tudful yn 1868; enillodd ei ofal am faterion Cymru yr enw “the Member for Wales” iddo."),
    _src("pz-pcw-statue", "People’s Collection Wales", "Casgliad y Werin Cymru", "The unveiling of the Henry Richard statue, Tregaron, 18 August 1893",
         "People’s Collection Wales, from the National Library of Wales", "Casgliad y Werin Cymru, o Lyfrgell Genedlaethol Cymru",
         "A photograph by John Thomas of the crowd in Tregaron at the unveiling of Henry Richard’s statue, by Albert Toft, on 18 August 1893.",
         "Ffotograff gan John Thomas o’r dorf yn Nhregaron yn nadorchuddio cerflun Henry Richard, gan Albert Toft, ar 18 Awst 1893.",
         url="https://www.peoplescollection.wales/items/9423"),
    _src("pz-aber-dept", "Aberystwyth University", "Prifysgol Aberystwyth", "Department of International Politics: about us", *_ABER,
         "Founded in 1919 with an endowment of £20,000 from David Davies, as a memorial to the students of the college killed and wounded in the First World War; the first department of International Politics in the world, with the Woodrow Wilson Chair.",
         "Sefydlwyd yn 1919 â gwaddol o £20,000 gan David Davies, yn gofeb i fyfyrwyr y coleg a laddwyd ac a glwyfwyd yn y Rhyfel Byd Cyntaf; yr adran Gwleidyddiaeth Ryngwladol gyntaf yn y byd, gyda Chadair Woodrow Wilson.",
         url="https://www.aber.ac.uk/en/interpol/about/"),
    _src("pz-dwb-lorddavies", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Davies, David, of Llandinam (1880–1944), first Baron Davies (created 1932)",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "In the First World War he raised and commanded the 14th Battalion of the Royal Welch Fusiliers, at home and in France until 1916, when he became parliamentary secretary to Lloyd George; from 1919 he worked for international peace, following the Welsh pioneers Richard Price, Robert Owen and Henry Richard; created Baron Davies in 1932.",
         "Yn y Rhyfel Byd Cyntaf cododd a gorchmynnodd 14eg Bataliwn y Ffiwsilwyr Cymreig, gartref ac yn Ffrainc hyd 1916, pan ddaeth yn ysgrifennydd seneddol i Lloyd George; o 1919 gweithiodd dros heddwch rhyngwladol, gan ddilyn yr arloeswyr Cymreig Richard Price, Robert Owen a Henry Richard; fe’i gwnaed yn Farwn Davies yn 1932.",
         url="https://biography.wales/article/s2-DAVI-DAV-1880"),
    _src("pz-urdd-message", "Urdd Gobaith Cymru", "Urdd Gobaith Cymru", "Background and history of the Message", "Urdd Gobaith Cymru", "Urdd Gobaith Cymru",
         "The Message of Peace and Goodwill from the young people of Wales, first sent by the Rev. Gwilym Davies in 1922; shared every year on 18 May, the date of the first peace conference at The Hague in 1899; since the 1950s the Urdd has written and sent it out.",
         "Neges Heddwch ac Ewyllys Da pobl ifanc Cymru, a anfonwyd gyntaf gan y Parch. Gwilym Davies yn 1922; fe’i rhennir bob blwyddyn ar 18 Mai, dyddiad cynhadledd heddwch gyntaf yr Hâg yn 1899; ers y 1950au mae’r Urdd wedi’i hysgrifennu a’i hanfon allan.",
         url="https://www.urdd.cymru/en/peace-and-goodwill/archive-message/"),
    _src("pz-aber-1923", "Aberystwyth University, 2024", "Prifysgol Aberystwyth, 2024", "A century ago, the women of Wales made an audacious appeal for world peace: this is their story", *_ABER,
         "The petition began at a public conference on the women of Wales and world peace at Aberystwyth on Tuesday 23 May 1923; two paid officers and 400 local organisers gathered the names; 390,296 signatures, one in three women in Wales; Annie Hughes Griffiths at the White House with the petition on 21 February 1924, with the three other delegates.",
         "Dechreuodd y ddeiseb mewn cynhadledd gyhoeddus ar fenywod Cymru a heddwch y byd yn Aberystwyth ddydd Mawrth 23 Mai 1923; casglodd dau swyddog cyflogedig a 400 o drefnwyr lleol yr enwau; 390,296 o lofnodion, un o bob tair menyw yng Nghymru; Annie Hughes Griffiths yn y Tŷ Gwyn gyda’r ddeiseb ar 21 Chwefror 1924, gyda’r tair cynrychiolydd arall.",
         url="https://www.aber.ac.uk/en/news/archive/2024/05/title-271350-en.html"),
    _src("pz-wcia-diary", "WCIA, 2024", "WCIA, 2024", "#AnniesDiary100: retracing the America Peace Tour of 1924",
         "Welsh Centre for International Affairs", "Canolfan Materion Rhyngwladol Cymru",
         "Annie Hughes Griffiths’s diary of the tour, day by day: the voyage on the Cedric, the Biltmore luncheon in New York on 19 February 1924 and the White House on 21 February 1924.",
         "Dyddiadur Annie Hughes Griffiths o’r daith, ddydd wrth ddydd: y fordaith ar y Cedric, y cinio yn y Biltmore yn Efrog Newydd ar 19 Chwefror 1924 a’r Tŷ Gwyn ar 21 Chwefror 1924.",
         url="https://www.wcia.org.uk/?p=38514"),
    _src("pz-nlw-home", "National Library, 2023", "Y Llyfrgell Genedlaethol, 2023", "Welsh peace petition arrives home as funding announced to bring its story to life", *_NLW,
         "The petition and its oak chest came home from the Smithsonian in Washington to the National Library of Wales in 2023.",
         "Daeth y ddeiseb a’i chist dderw adref o’r Smithsonian yn Washington i Lyfrgell Genedlaethol Cymru yn 2023.",
         url="https://www.library.wales/about-nlw/press-and-news/press-releases/2023-press-releases/welsh-peace-petition-arrives-home-as-funding-announced-to-bring-its-story-to-life"),
    _src("pz-nlw-digitised", "National Library", "Y Llyfrgell Genedlaethol", "All pages digitised: another milestone for the Welsh Women’s Peace Petition project", *_NLW,
         "Every page of the petition is digitised and online; 390,296 signatures, one in three women in Wales; volunteers transcribe the names so they can be searched.",
         "Mae pob tudalen o’r ddeiseb wedi’i digido ac ar-lein; 390,296 o lofnodion, un o bob tair menyw yng Nghymru; mae gwirfoddolwyr yn trawsgrifio’r enwau fel y gellir eu chwilio.",
         url="https://www.library.wales/news/article/all-pages-digitised-another-milestone-for-the-welsh-womens-peace-petition-project"),
    _src("pz-nlw-exhibition", "National Library, 2025", "Y Llyfrgell Genedlaethol, 2025", "Women, Peace, History: new permanent exhibition opened at the National Library", *_NLW,
         "A permanent exhibition of the Welsh Women’s Peace Petition, with the oak chest, opened at the National Library on 2 October 2025.",
         "Agorodd arddangosfa barhaol o Ddeiseb Heddwch Menywod Cymru, gyda’r gist dderw, yn y Llyfrgell Genedlaethol ar 2 Hydref 2025.",
         url="https://www.library.wales/news/article/women-peace-history-new-permanent-exhibition-opened-at-the-national-library"),
    _src("pz-jones-quest", "Jones, 1970", "Jones, 1970", "Wales and the Quest for Peace", "Goronwy J. Jones, University of Wales Press, 1970", "Goronwy J. Jones, Gwasg Prifysgol Cymru, 1970",
         "The Welsh peace movement from the close of the Napoleonic Wars to the outbreak of the Second World War.",
         "Mudiad heddwch Cymru o ddiwedd Rhyfeloedd Napoleon hyd ddechrau’r Ail Ryfel Byd.",
         url="https://www.uwp.co.uk/book/wales-and-the-quest-for-peace/"),
])
