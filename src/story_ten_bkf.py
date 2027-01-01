"""Long-read top-up, batch bkf (Breconshire day 2, 7 December 2026): new lines for drowned-valleys.

drowned-valleys is already grown in src/story_ten_a.py, and src/story_ten.py stops on a long read grown twice, so this
file adds its lines to that entry (at the front, before 'Claerwen: the Last Dam', in date order) instead of making a
second ADD key. Read for this (COPYRIGHT, facts only, credited): Gwyneth Evans, 'The drowning of Cwm Taf and the impact
on the way of life of its inhabitants', Brycheiniog 45 (2014), pp. 115 ff.; Glyn Mathias, 'Roland Mathias',
Brycheiniog 42 (2011), pp. 19 ff."""
import story_ten_a as _A

CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)   # short/by/note are (en, cy) pairs


_c("stbkf-cwmtaf", ("G. Evans, Brycheiniog 45 (2014), pp. 115–17", "G. Evans, Brycheiniog 45 (2014), tt. 115–17"),
   "The drowning of Cwm Taf and the impact on the way of life of its inhabitants",
   ("Gwyneth Evans, Brycheiniog 45 (2014), pp. 115 ff.", "Gwyneth Evans, Brycheiniog 45 (2014), tt. 115 ymlaen"),
   ("A little over a hundred years ago Cwm Taf had two hamlets, Nantddu and Ynysyfelin, 37 farms, cottages, four public houses, a chapel, church and school, ‘full of young people’; it was all in Breconshire until 1974; after the cholera of 1849 Cardiff needed clean water, its people numbering 82,671 in 1881, 128,915 in 1891 and 202,700 in 1921; the Cardiff Corporation Act of 1884 allowed the impounding of the Taf Fawr; Cantref reservoir (1892) took five sheep farms, Glan Crew, Crew Isaf, Crew Uchaf, Aber Crew and Blaen Tâf, ‘Crew’ coming from carw, a stag; Beacons reservoir (1897) lies at 1,357 feet, just south of the Storey Arms; Llwyn-on, the largest, 144 acres, was delayed by the First World War to 1926 and drowned the hamlet of Ynysyfelin, with five holdings and two inns, the Farmers’ Arms and the Red Lion; a plaque from its chapel hangs in Bethel Chapel, and the bridge Pont ar Dâf reappears when the water is low.",
    "Ychydig dros gan mlynedd yn ôl roedd gan Gwm Taf ddau bentrefan, Nantddu ac Ynysyfelin, 37 o ffermydd, bythynnod, pedair tafarn, capel, eglwys ac ysgol, yn ‘llawn o bobl ifanc’; roedd i gyd yn sir Frycheiniog hyd 1974; wedi colera 1849 roedd ar Gaerdydd angen dŵr glân, a’i phoblogaeth yn 82,671 yn 1881, 128,915 yn 1891 a 202,700 yn 1921; caniataodd Deddf Corfforaeth Caerdydd 1884 gronni dŵr y Taf Fawr; cymerodd cronfa Cantref (1892) bum fferm ddefaid, Glan Crew, Crew Isaf, Crew Uchaf, Aber Crew a Blaen Taf, a daw ‘Crew’ o carw; mae cronfa’r Bannau (1897) 1,357 troedfedd uwchlaw’r môr, ychydig i’r de o’r Storey Arms; gohiriwyd Llwyn-onn, y fwyaf, 144 erw, gan y Rhyfel Byd Cyntaf hyd 1926, a boddodd bentrefan Ynysyfelin, gyda phum daliad a dwy dafarn, y Farmers’ Arms a’r Red Lion; mae plac o’i gapel yng Nghapel Bethel, a daw Pont ar Daf i’r golwg pan fo’r dŵr yn isel."),
   "")
_c("stbkf-mathias", ("G. Mathias, Brycheiniog 42 (2011), p. 21", "G. Mathias, Brycheiniog 42 (2011), t. 21"),
   "Roland Mathias",
   ("Glyn Mathias, ‘Roland Mathias’, Brycheiniog 42 (2011), pp. 19 ff.", "Glyn Mathias, ‘Roland Mathias’, Brycheiniog 42 (2011), tt. 19 ymlaen"),
   ("Roland Mathias was born at Ffynnon Fawr, where his mother was then living, on 4 September 1915; the valley was flooded in the 1930s to supply Newport with water, the dam completed by 1938; Ffynnon Fawr was left empty at the water’s edge and pulled down in the early 1950s; the loss gave the poet an overwhelming sense of grief, and his poem The Flooded Valley begins with his empty house.",
    "Ganed Roland Mathias yn Ffynnon Fawr, lle roedd ei fam yn byw ar y pryd, ar 4 Medi 1915; boddwyd y cwm yn y 1930au i gyflenwi dŵr i Gasnewydd, a gorffennwyd yr argae erbyn 1938; gadawyd Ffynnon Fawr yn wag ar fin y dŵr a’i chwalu ddechrau’r 1950au; rhoddodd y golled ymdeimlad llethol o alar i’r bardd, ac mae ei gerdd The Flooded Valley yn dechrau gyda’i dŷ gwag."),
   "")

_EN = [
    "## Cwm Taf and Talybont: The Drowned Farms of Breconshire",
    "Long before Tryweryn, the cities of the south were filling the valleys of Brycheiniog. After the cholera of 1849, Cardiff needed clean water for a town that grew from 82,761 people in 1881 to 202,700 in 1921, and in 1884 an Act of Parliament gave it the waters of the Taf Fawr, in Cwm Taf, then wholly in Breconshire. Gwyneth Evans has told what that meant in the Brecknock Society’s journal. Cantref reservoir, opened in 1892, took five sheep farms, Glan Crew, Crew Isaf, Crew Uchaf, Aber Crew and Blaen Tâf, whose name came from carw, the stag. Beacons reservoir followed in 1897, 1,357 feet up, just south of the Storey Arms. The largest, Llwyn-on, held up by the First World War until 1926, drowned the hamlet of Ynysyfelin, its farms, its two inns and its chapel. Where there had been thirty-seven farms and a valley ‘full of young people’, only four farms are left. A plaque from the old chapel hangs in Bethel today, and in a dry summer the old bridge, Pont ar Dâf, rises out of the water.[[cite:stbkf-cwmtaf]]",
    "Above Talybont-on-Usk it happened again. In the 1930s the valley was flooded for Newport, and the dam was finished by 1938. At its edge stood Ffynnon Fawr, where the poet Roland Mathias was born in 1915. The farm was left empty by the water and pulled down in the early 1950s, and his son Glyn Mathias writes that it left his father with an overwhelming sense of loss; it is the empty house at the start of his poem The Flooded Valley.[[cite:stbkf-mathias]]",
]
_CY = [
    "## Cwm Taf a Thal-y-bont: Ffermydd Boddedig Sir Frycheiniog",
    "Ymhell cyn Tryweryn, roedd dinasoedd y de yn llenwi cymoedd Brycheiniog. Wedi colera 1849, roedd ar Gaerdydd angen dŵr glân i dref a dyfodd o 82,761 o bobl yn 1881 i 202,700 yn 1921, ac yn 1884 rhoddodd Deddf Seneddol ddyfroedd y Taf Fawr iddi, yng Nghwm Taf, a oedd y pryd hwnnw’n gyfan gwbl yn sir Frycheiniog. Adroddodd Gwyneth Evans beth a olygai hynny yng nghylchgrawn Cymdeithas Brycheiniog. Cymerodd cronfa Cantref, a agorwyd yn 1892, bum fferm ddefaid, Glan Crew, Crew Isaf, Crew Uchaf, Aber Crew a Blaen Taf, a daeth eu henw o carw. Dilynodd cronfa’r Bannau yn 1897, 1,357 troedfedd i fyny, ychydig i’r de o’r Storey Arms. Boddodd y fwyaf, Llwyn-onn, a ohiriwyd gan y Rhyfel Byd Cyntaf hyd 1926, bentrefan Ynysyfelin, ei ffermydd, ei ddwy dafarn a’i gapel. Lle bu tri deg saith o ffermydd a chwm ‘llawn o bobl ifanc’, dim ond pedair fferm sydd ar ôl. Mae plac o’r hen gapel yng Nghapel Bethel heddiw, ac mewn haf sych cwyd yr hen bont, Pont ar Daf, o’r dŵr.[[cite:stbkf-cwmtaf]]",
    "Uwchlaw Tal-y-bont ar Wysg digwyddodd eto. Yn y 1930au boddwyd y cwm i Gasnewydd, a gorffennwyd yr argae erbyn 1938. Ar ei fin safai Ffynnon Fawr, lle ganed y bardd Roland Mathias yn 1915. Gadawyd y fferm yn wag wrth y dŵr a’i chwalu ddechrau’r 1950au, ac ysgrifenna ei fab Glyn Mathias fod y golled wedi llethu ei dad; y tŷ gwag hwnnw sydd ar ddechrau ei gerdd The Flooded Valley.[[cite:stbkf-mathias]]",
]

# put the new lines at the front of story_ten_a's drowned-valleys entry (story_ten.py reads that dict after importing
# every story_ten_*.py, so the lines are in place before grow() runs)
_D = _A.ADD["drowned-valleys"]
if _EN[0] not in _D["en"]:
    _D["en"][0:0] = _EN
    _D["cy"][0:0] = _CY
