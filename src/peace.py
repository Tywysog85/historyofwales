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
#
# 23 November 2026: "Find them yourself" became "Find the women behind the petition", a research guide (Ifan's brief,
# /mnt/project-files/briefs/peace-petition-research-guide.md). Checked: DWB (Meg Elis) for the conferences, local
# organisers, door-to-door collecting, Annie as honorary treasurer and leader of the deputation, the US not joining;
# the Library's petition site and its help page (search results, the pages themselves block robots) for name and
# address search, county and community-ward filters, surname-only entries, "Outside of Wales", AND/OR/NOT and
# "Jane Jones"; Torf help for 7,500-8,000 sheets in 33 boxes, not in order of place; Nation.Cymru, 19 Sep 2024, for
# the site's launch (240,000 written out, 50,000 checked), Catrin Stevens's 412 organisers, crosses, 'No More War'.
# The return date differs: the Library gives 5 April 2023, NPR 29 March (both said on the page).
# The printable research record is record() below, put in at '!! record' by story_page() in build.py.
# Same day: the guide moved to a page of its own, src/petitionguide.py (Ifan); this page keeps a short section linking there.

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

STORY = dict(id="voice-for-peace", era="modern", art="book", mins=9, figs=FIGS,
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
    "Search the names and addresses of the women who signed, by person, address, county and community ward, with pictures of the handwritten sheets (Welsh: deisebheddwch.llyfrgell.cymru).",
    "Chwilio enwau a chyfeiriadau’r menywod a lofnododd, fesul person, cyfeiriad, sir a ward gymunedol, gyda lluniau o’r dalennau mewn llawysgrifen (Cymraeg: deisebheddwch.llyfrgell.cymru).",
    "https://peacepetition.library.wales"),
   (_W, "Welsh Centre for International Affairs", "#AnniesDiary100: retracing the America Peace Tour of 1924", "wcia.org.uk",
    "The journey of the four women of Wales across America, day by day, from Annie Hughes Griffiths’s diary.",
    "Taith pedair menyw Cymru ar draws America, ddydd wrth ddydd, o ddyddiadur Annie Hughes Griffiths.",
    "https://www.wcia.org.uk/?p=38514"),
   (_W, "Urdd Gobaith Cymru", "Background and history of the Message of Peace and Goodwill", "urdd.cymru",
    "The story of the message and the messages of past years.", "Hanes y neges a negeseuon y blynyddoedd a fu.",
    "https://www.urdd.cymru/en/peace-and-goodwill/archive-message/"),
   (_W, "Meg Elis", "Hughes Griffiths, Annie Jane (1873–1942), peace campaigner", "Dictionary of Welsh Biography, 2023",
    "Her life, the conferences of 1923, the local organisers and the deputation to America.",
    "Ei bywyd, cynadleddau 1923, y trefnwyr lleol a’r ddirprwyaeth i America.",
    "https://biography.wales/article/s14-ELLI-JAN-1873"),
 ]),
}

# ---------------------------------------------------------------- the research record ('!! record' in the text)
RECORD = [("Name as written", "Yr enw fel y’i hysgrifennwyd"), ("Address as written", "Y cyfeiriad fel y’i hysgrifennwyd"),
          ("Petition sheet or picture reference", "Cyfeirnod y ddalen neu’r llun"), ("Link to the record", "Dolen i’r cofnod"),
          ("Letters or readings I am unsure of", "Llythrennau neu ddarlleniadau nad wyf yn sicr ohonynt"),
          ("Possible identification", "Pwy allai hi fod"), ("Other sources that support it", "Ffynonellau eraill sy’n ei gefnogi"),
          ("What is established", "Yr hyn sy’n sicr"), ("What is still uncertain", "Yr hyn sy’n dal yn ansicr"),
          ("Date checked", "Dyddiad gwirio")]


def record(bi):
    """The printable research record: a table of blank lines and a print button (on paper it starts a page of its own)."""
    rows = "".join(f'<tr><th scope="row">{bi(a, b)}</th><td></td></tr>' for a, b in RECORD)
    return (f'<figure class="pp-record" id="record-sheet"><figcaption>{bi("Research record: the Welsh Women’s Peace Petition, 1923–24", "Cofnod ymchwil: Deiseb Heddwch Menywod Cymru, 1923–24")}</figcaption>'
            f'<table><tbody>{rows}</tbody></table>'
            f'<p class="no-print"><button type="button" class="btn" data-print="1">{bi("Print this record or save it as a PDF", "Argraffu’r cofnod neu ei gadw fel PDF")}</button></p></figure>')


CSS = """
.pp-record { margin: 1.4rem 0; background: var(--slate); border: 1px solid var(--line); border-radius: 12px; padding: 1.1rem 1.2rem }
.pp-record figcaption { font-weight: 600; margin-bottom: .6rem }
.pp-record table { width: 100%; border-collapse: collapse; table-layout: fixed }
.pp-record th { text-align: left; font-weight: 500; width: 40%; padding: .7rem .5rem .7rem 0; vertical-align: bottom; overflow-wrap: anywhere }
.pp-record td { border-bottom: 1px solid var(--muted); height: 2.2rem }
.pp-record { font-size: 1rem; line-height: 1.45 }
@media (max-width: 640px) { .pp-record th, .pp-record td { display: block; width: auto } .pp-record th { padding: .8rem 0 0 } .pp-record td { height: 1.8rem } }
@media print { .pp-record { break-before: page; border: 0; padding: 0 } .pp-record td { height: 1.2cm } }
"""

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
         "Ffotograff gan John Thomas o’r dorf yn Nhregaron adeg dadorchuddio cerflun Henry Richard, gan Albert Toft, ar 18 Awst 1893.",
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
    _src("pz-pp-site", "National Library", "Y Llyfrgell Genedlaethol", "The Welsh Women’s Peace Petition: search", *_NLW,
         "Search by person or by address, with County and Community ward fields; some records give only a surname; the address can be outside Wales, for women who were visiting when they signed.",
         "Chwilio fesul person neu fesul cyfeiriad, gyda meysydd Sir a Ward gymunedol; dim ond cyfenw a geir mewn rhai cofnodion; gall y cyfeiriad fod y tu allan i Gymru, i fenywod a oedd ar ymweliad pan lofnodasant.",
         url="https://peacepetition.library.wales/"),
    _src("pz-pp-help", "National Library", "Y Llyfrgell Genedlaethol", "Welsh Women’s Peace Petition website help", *_NLW,
         "The search supports AND, OR and NOT; names in double quotation marks, such as \"Jane Jones\", find only results with the words in that order; addresses outside Wales are grouped as ‘Outside of Wales’ in the Community Ward and County filters.",
         "Mae’r chwilio’n derbyn AND, OR a NOT; mae enwau rhwng dyfynodau dwbl, megis \"Jane Jones\", yn canfod dim ond canlyniadau â’r geiriau yn y drefn honno; casglir cyfeiriadau y tu allan i Gymru fel ‘Outside of Wales’ yn hidlwyr y Ward Gymunedol a’r Sir.",
         url="https://www.library.wales/peacepetition/welsh-womens-peace-petition-website-help"),
    _src("pz-torf-help", "National Library, Torf", "Y Llyfrgell Genedlaethol, Torf", "The Welsh Women’s Peace Petition: help for transcribers", *_NLW,
         "About 390,296 names and addresses on about 7,500 to 8,000 sheets in 33 boxes; sheets from one area are generally together, but the petition is not arranged geographically; transcribers tick a box when they are not confident of a reading.",
         "Tua 390,296 o enwau a chyfeiriadau ar tua 7,500 i 8,000 o ddalennau mewn 33 o focsys; cedwir dalennau o un ardal gyda’i gilydd fel arfer, ond nid yw’r ddeiseb wedi’i threfnu fesul lle; mae trawsgrifwyr yn ticio blwch pan nad ydynt yn sicr o ddarlleniad.",
         url="https://torf2.llyfrgell.cymru/s/peace-petition/cymorth"),
    _src("pz-pp-launch", "Nation.Cymru, 2024", "Nation.Cymru, 2024", "Wales Women’s Peace Petition now searchable on new website",
         "Nation.Cymru, 19 September 2024", "Nation.Cymru, 19 Medi 2024",
         "The National Library’s new website, for searching names, houses, streets and places; over 240,000 names transcribed and 50,000 verified; Catrin Stevens of Women’s Archive Wales on the 412 local organisers, women who signed with a cross, and a signature from Stanley Street, Senghennydd, followed by ‘No More War’.",
         "Gwefan newydd y Llyfrgell Genedlaethol, i chwilio enwau, tai, strydoedd a lleoedd; dros 240,000 o enwau wedi’u trawsgrifio a 50,000 wedi’u gwirio; Catrin Stevens o Archif Menywod Cymru am y 412 o drefnwyr lleol, menywod a lofnododd â chroes, a llofnod o Stanley Street, Senghennydd, a ‘No More War’ ar ei ôl.",
         url="https://nation.cymru/feature/wales-womens-peace-petition-now-searchable-on-new-website"),
    _src("pz-npr-2023", "NPR, 2023", "NPR, 2023", "A forgotten peace petition started after WWI has resurfaced and is inspiring hope", "NPR, 29 April 2023", "NPR, 29 Ebrill 2023",
         "“Both arrived at the National Library of Wales on March 29 this year”: the petition and its oak chest, in 2023.",
         "Yn adrodd i’r ddeiseb a’i chist gyrraedd Llyfrgell Genedlaethol Cymru ar 29 Mawrth 2023.",
         url="https://www.npr.org/2023/04/29/1171794048/war-peace-petition-wales-women-anniversary"),
])
