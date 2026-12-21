# Iron, Power and Protest: Merthyr and the Rising of 1831: the long read (story-merthyr-rising.html, at
# /en/long-reads/merthyr-rising and /cy/erthyglau/merthyr-rising), its map of the ironworks, sources and reading list,
# and the new person page for William Crawshay II.
# Asked for by Ifan, 16 November 2026: "add a page - Iron, Power and Protest: Merthyr and the Rising of 1831", with
# pictures of Cyfarthfa Castle and the ironworks ("a licensed image ... include its date, credit and descriptive alt
# text"), pages for William Crawshay II, Lewsyn yr Heliwr and Dic Penderyn, and his proposal's structure: the resource
# landscape with a small map of the four works, wealth and working lives, a dated timeline, the people, and a section
# on the evidence that shows plainly where accounts differ.
# The words are in src/merthyr_en.py and src/merthyr_cy.py (paragraph for paragraph). features.py adds STORY;
# cites.py adds CITES; build.py adds REFS and draws the map at '!! map' (merthyr_map()); people2.py adds PEOPLE;
# person_long.py reads the Crawshay page from person_long_industrial_g.py.
# House rules (EDITORIAL.md): proud; nothing negative about the people of Welsh history; uncertain points said to be
# uncertain ("often said", "a confession reported") rather than stated as fact or as myth.
# Sources read November 2026: Gwyn A. Williams, "The Merthyr Riots: Settling the Account", National Library of Wales
# Journal XI/2 (1959), on GENUKI; the Dictionary of Welsh Biography entries for Richard Lewis, Lewis Lewis, the Crawshay
# family and Joseph Tregelles Price; the Newgate Calendar account of the trial (from the newspapers of 1831); Cadw and
# GGAT's historic landscape characterisation of Merthyr; Wikipedia on the Rising, the four works, Cyfarthfa Castle,
# Dic Penderyn, Guest, the red flag, Hardie and the Newport Rising; Stephen Kinnock's statement of 16 November 2016;
# Nation.Cymru, 8 May 2023; Historic UK, 2024; the IWA, 2022; School History's fact file on the Rising.
# Pictures: Wikimedia Commons (tools/commons_research.py on GitHub), November 2026.

from merthyr_en import P as _EN
from merthyr_cy import P as _CY

_C = "https://creativecommons.org/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_BYSA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (PAGE in src/pictures.py): Cyfarthfa Castle.
TOP = ("MerthyrTydfilCyfarthfaCastleFrontView.jpg", "Keith Willoughby", _CC0,
       "Cyfarthfa Castle, Merthyr Tydfil, built in 1824–25 for the ironmaster William Crawshay II; photographed from the front lawn in June 2009",
       "Castell Cyfarthfa, Merthyr Tudful, a godwyd yn 1824–25 i’r meistr haearn William Crawshay II; llun o’r lawnt flaen ym Mehefin 2009")

FIGS = {
    "cyfarthfa1817": _f("Penry Williams (1802-1885) - Crawshay's Cyfarthfa Ironworks - 73.23I - National Museum Wales, Department of Industry.jpg",
                        "Penry Williams", _PD,
                        "Crawshay’s Cyfarthfa Ironworks, painted by Penry Williams of Merthyr in 1817: the long range of the works with smoke rising from the furnaces, seen across open fields (Amgueddfa Cymru)",
                        "Gwaith Haearn Cyfarthfa Crawshay, a beintiwyd gan Penry Williams o Ferthyr yn 1817: rhes hir y gweithfeydd a mwg yn codi o’r ffwrneisi, dros gaeau agored (Amgueddfa Cymru)", 1200, 869),
    "night1825": _f("'Cyfarthfa Ironworks Interior at Night', by Penry Williams, (1825).jpg", "Penry Williams", _PD,
                    "Cyfarthfa Ironworks Interior at Night, by Penry Williams, 1825: ironworkers under the great timber roof of the rolling mill, lit by the glow of white-hot iron",
                    "Tu mewn i Waith Haearn Cyfarthfa liw Nos, gan Penry Williams, 1825: gweithwyr haearn dan do pren mawr y felin rolio, yng ngolau’r haearn gwynias", 850, 640),
    "castle": _f("Cyfartha castle June 2018.jpg", "Richard Szwejkowski", _BYSA2,
                 "Cyfarthfa Castle in June 2018: the battlemented front and round towers of the Crawshays’ house, now Merthyr’s museum and art gallery",
                 "Castell Cyfarthfa ym Mehefin 2018: blaen bylchog a thyrau crwn tŷ’r Crawshays, bellach yn amgueddfa ac oriel gelf Merthyr", 6292, 4483),
    "dowlais1840": _f("George Childs Dowlais Ironworks 1840.jpg", "George Childs", _PD,
                      "Dowlais Ironworks, painted by George Childs in 1840: chimneys and furnaces pour out smoke and flame while workers load the trams below",
                      "Gwaith Haearn Dowlais, a beintiwyd gan George Childs yn 1840: simneiau a ffwrneisi’n chwydu mwg a fflam tra bo gweithwyr yn llwytho’r tramiau islaw", 1070, 732),
    "rising": _f("Merthyr Rising.jpg", "Hablot Knight Browne", _PD,
                 "The Merthyr Rising of 1831 as the Victorian illustrator Hablot Knight Browne (1815–1882) pictured it: soldiers and the crowd in the street",
                 "Gwrthryfel Merthyr 1831 fel y’i darluniwyd gan yr arlunydd o oes Victoria Hablot Knight Browne (1815–1882): milwyr a’r dyrfa yn y stryd", 804, 1000),
    "plaque": _f("Dic Penderyn Plaque (8053781082).jpg", "John Levin", _BYSA2,
                 "The blue plaque outside Cardiff Market, on the site of the county gaol, recording that Dic Penderyn was hanged there on 13 August 1831; photographed in May 2012",
                 "Y plac glas y tu allan i Farchnad Caerdydd, ar safle carchar y sir, yn cofnodi i Dic Penderyn gael ei grogi yno ar 13 Awst 1831; llun Mai 2012", 2172, 2560),
    "grave": _f("Grave of Dic Penderyn.jpg", "John Lord", _BYSA2,
                "Dic Penderyn’s grave in St Mary’s churchyard, Aberavon: a stone cross set up by trade unionists in 1966; photographed in July 2011",
                "Bedd Dic Penderyn ym mynwent y Santes Fair, Aberafan: croes garreg a osodwyd gan undebwyr llafur yn 1966; llun Gorffennaf 2011", 3000, 4000),
    "furnaces": _f("Cyfarthfa Ironworks - geograph.org.uk - 880421.jpg", "Stephen Dewhirst", _BYSA2,
                   "The stone bank of the Cyfarthfa blast furnaces, which worked from 1767 to 1919, as it stands today; photographed in June 2004",
                   "Clawdd carreg ffwrneisi chwyth Cyfarthfa, a weithiodd o 1767 hyd 1919, fel y saif heddiw; llun Mehefin 2004", 640, 480),
}

STORY = dict(id="merthyr-rising", era="industrial", art="torch", mins=19,
  people=["dic-penderyn", "lewsyn-yr-heliwr", "william-crawshay-ii", "lady-charlotte-guest", "john-frost", "joseph-parry", "lucy-thomas"],
  places=["merthyr"],
  events=["Iron at Merthyr", "Cyfarthfa", "The Merthyr Rising", "Dowlais, biggest in the world", "Keir Hardie for Merthyr"],
  links=[("person-dic-penderyn.html", "Dic Penderyn", "Dic Penderyn"),
         ("person-lewsyn-yr-heliwr.html", "Lewsyn yr Heliwr", "Lewsyn yr Heliwr"),
         ("person-william-crawshay-ii.html", "William Crawshay II, the Iron King", "William Crawshay II, Brenin yr Haearn"),
         ("place-merthyr.html", "Merthyr Tydfil", "Merthyr Tudful"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol"),
         ("story-protest.html", "Rebels and risings", "Gwrthryfelwyr a gwrthryfeloedd"),
         ("story-coal.html", "Coal", "Glo"),
         ("era-industrial.html", "Industrial Wales", "Cymru ddiwydiannol")],
  en="Iron, Power and Protest: Merthyr and the Rising of 1831",
  cy="Haearn, Grym a Phrotest: Merthyr a Gwrthryfel 1831",
  sumEn="How coal, ironstone and limestone made Merthyr Tydfil the iron capital of the world, the ironmasters and their castle, the debt and hardship that drove its people to rise in June 1831 under the red flag, and the lives of Dic Penderyn and Lewsyn yr Heliwr.",
  sumCy="Sut y gwnaeth glo, mwyn haearn a chalchfaen Ferthyr Tudful yn brifddinas haearn y byd, y meistri haearn a’u castell, y ddyled a’r caledi a yrrodd ei phobl i godi ym Mehefin 1831 dan y faner goch, a hanes Dic Penderyn a Lewsyn yr Heliwr.",
  figs=FIGS, pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the person (people2.py adds PEOPLE; his full page is
# in src/person_long_industrial_g.py, his portrait in PERSON_PHOTOS_MORE in src/photos2.py)
from people2a import P as _P
PEOPLE = [
 _P("william-crawshay-ii", "industrial", "1788–1867", "William Crawshay II", "William Crawshay II", "The Iron King of Cyfarthfa", "Brenin Haearn Cyfarthfa", "William_Crawshay_II", "enterprise",
    "The ironmaster who ran the Cyfarthfa works at Merthyr Tydfil, then the largest in the world, built Cyfarthfa Castle above them, and stood at the centre of the Merthyr Rising of 1831.",
    "Y meistr haearn a redodd waith Cyfarthfa ym Merthyr Tudful, y mwyaf yn y byd bryd hynny, a gododd Gastell Cyfarthfa uwch ei ben, ac a safai yng nghanol Gwrthryfel Merthyr 1831.",
    ["William Crawshay II managed the Cyfarthfa and Hirwaun ironworks from 1810, and under him they grew immensely. He was known as the Iron King, and in 1824–25 he built Cyfarthfa Castle on the hillside above his furnaces.",
     "He retired to Caversham Park in 1847 and died there in 1867; Cyfarthfa passed to his son Robert Thompson Crawshay, and the castle is now Merthyr’s museum and art gallery."],
    ["Rheolodd William Crawshay II weithfeydd haearn Cyfarthfa a Hirwaun o 1810, a than ei law tyfasant yn aruthrol. Fe’i gelwid yn Frenin yr Haearn, ac yn 1824–25 cododd Gastell Cyfarthfa ar lethr y bryn uwchben ei ffwrneisi.",
     "Ymddeolodd i Caversham Park yn 1847 a bu farw yno yn 1867; aeth Cyfarthfa i’w fab Robert Thompson Crawshay, ac mae’r castell bellach yn amgueddfa ac oriel gelf Merthyr."]),
]

# ---------------------------------------------------------------- the map of the iron town ('!! map')
# (en, cy, lat, lon, note en, note cy, link), drawn by merthyr_map() with pin_parts() from build.py. Positions are those
# of the English Wikipedia articles where they have one; the castle, the inn, Penydarren House and the Waun are placed
# from the town plan and are close, not exact. A place with lat None is listed but not pinned.
PINS = [
 ("Dowlais ironworks, 1759", "Gwaith haearn Dowlais, 1759", 51.7604, -3.3499,
  "The Guests’ works, the largest in the world by the 1840s.", "Gwaith y Guests, y mwyaf yn y byd erbyn yr 1840au.", "town-dowlais.html"),
 ("Penydarren ironworks, 1784", "Gwaith haearn Penydarren, 1784", 51.7530, -3.3695,
  "The Homfrays’ works, where Trevithick’s locomotive set off in 1804.", "Gwaith y Homfrays, lle cychwynnodd locomotif Trevithick yn 1804.", None),
 ("Cyfarthfa ironworks, 1765", "Gwaith haearn Cyfarthfa, 1765", 51.7526, -3.3941,
  "The Crawshays’ works; its stone bank of blast furnaces still stands.", "Gwaith y Crawshays; saif ei glawdd carreg o ffwrneisi chwyth o hyd.", None),
 ("Plymouth ironworks, 1763", "Gwaith haearn Plymouth, 1763", 51.7352, -3.3696,
  "The Hills’ works, on land of the Earl of Plymouth.", "Gwaith teulu Hill, ar dir Iarll Plymouth.", None),
 ("Cyfarthfa Castle", "Castell Cyfarthfa", 51.7578, -3.3905,
  "William Crawshay II’s house of 1824–25, looking down on his works.", "Tŷ William Crawshay II o 1824–25, yn edrych i lawr ar ei weithfeydd.", "person-william-crawshay-ii.html"),
 ("The Castle Inn, High Street", "Y Castle Inn, y Stryd Fawr", 51.7468, -3.3776,
  "Where the soldiers fired on the crowd on 3 June 1831.", "Lle taniodd y milwyr ar y dyrfa ar 3 Mehefin 1831.", "event-the-merthyr-rising.html"),
 ("Penydarren House", "Tŷ Penydarren", 51.7515, -3.3740,
  "The ironmaster’s mansion where the authorities held out for eight days.", "Plasty’r meistr haearn lle daliodd yr awdurdodau eu tir am wyth diwrnod.", None),
 ("The Waun above Dowlais", "Y Waun uwchben Dowlais", 51.7700, -3.3420,
  "The common where the workers met on 30 May and 6 June 1831.", "Y comin lle cyfarfu’r gweithwyr ar 30 Mai a 6 Mehefin 1831.", None),
 ("Pont-y-Cafnau, 1793", "Pont-y-Cafnau, 1793", 51.75467, -3.3955,
  "The iron bridge and aqueduct that carried the tramroad and water to Cyfarthfa.", "Y bont a’r ddyfrbont haearn a gludai’r dramffordd a’r dŵr i Gyfarthfa.", None),
 ("Hirwaun, five miles west", "Hirwaun, bum milltir i’r gorllewin", None, None,
  "Crawshay’s other works, where the red flags were dipped in calf’s blood.", "Gwaith arall Crawshay, lle y trochwyd y baneri cochion yng ngwaed llo.", "town-hirwaun.html"),
 ("Hendrebolon woods, near Ystradfellte", "Coed Hendrebolon, ger Ystradfellte", None, None,
  "Where Lewsyn yr Heliwr was caught on 7 June 1831.", "Lle y daliwyd Lewsyn yr Heliwr ar 7 Mehefin 1831.", "person-lewsyn-yr-heliwr.html"),
 ("Cardiff, St Mary Street", "Caerdydd, Heol Eglwys Fair", None, None,
  "Where Dic Penderyn was hanged on 13 August 1831; now the entrance to Cardiff Market.", "Lle crogwyd Dic Penderyn ar 13 Awst 1831; mynedfa Marchnad Caerdydd heddiw.", "person-dic-penderyn.html"),
]

# The River Taf and the roads, as rough lines (lat, lon) for the drawing only.
_TAF = [(51.778, -3.405), (51.762, -3.404), (51.7547, -3.3958), (51.7490, -3.3895), (51.7440, -3.3845), (51.7380, -3.3775),
        (51.7300, -3.3690), (51.7240, -3.3640)]
_ROADS = [("To Brecon", "I Aberhonddu", [(51.7468, -3.3776), (51.7547, -3.3930), (51.762, -3.404), (51.778, -3.412)]),
          ("To Hirwaun and Swansea", "I Hirwaun ac Abertawe", [(51.7468, -3.3776), (51.7459, -3.4028), (51.742, -3.418)]),
          ("To Cardiff", "I Gaerdydd", [(51.7468, -3.3776), (51.7352, -3.3700), (51.724, -3.360)])]
FRAME = dict(minx=-3.420, maxx=-3.335, miny=51.722, maxy=51.778)


def merthyr_map(pin_parts, e, bi):
    """'!! map' in the long read: the iron town of 1831 with its four works, the castle, the inn and Penydarren House."""
    import math
    k = math.cos(math.radians(51.75))
    sc = 600 / ((FRAME["maxx"] - FRAME["minx"]) * k)
    g = dict(sc=sc, k=k, minx=FRAME["minx"], maxy=FRAME["maxy"])
    W, H = 600, round((FRAME["maxy"] - FRAME["miny"]) * sc)
    xy = lambda la, lo: ((lo - FRAME["minx"]) * k * sc, (FRAME["maxy"] - la) * sc)
    line = lambda pts: " ".join(f"{x:.0f},{y:.0f}" for x, y in (xy(*p) for p in pts))
    pins, items = pin_parts(PINS, "mr", g)
    roads = "".join(f'<polyline class="mr-road" points="{line(p)}"/>' for _, _, p in _ROADS)
    lab = ""
    for en, cy, p in _ROADS:
        x, y = xy(*p[-1])
        lab += f'<text class="mr-lab" x="{min(max(x, 70), W - 70):.0f}" y="{min(max(y + 16, 16), H - 6):.0f}">{e(en)}</text>'
    tx, ty = xy(51.7330, -3.3745)
    svg = (f'<svg class="ar-map mr-map" viewBox="-10 -10 {W + 20} {H + 20}" role="img" aria-label="{e("Map of Merthyr Tydfil in 1831: the four ironworks, Cyfarthfa Castle, the Castle Inn, Penydarren House and the Waun‖Map o Ferthyr Tudful yn 1831: y pedwar gwaith haearn, Castell Cyfarthfa, y Castle Inn, Tŷ Penydarren a’r Waun")}">'
           f'<rect class="land" x="0" y="0" width="{W}" height="{H}" rx="14"/>{roads}'
           f'<polyline class="mr-river" points="{line(_TAF)}"/><text class="mr-lab mr-rl" x="{tx:.0f}" y="{ty:.0f}">Taf</text>{lab}{pins}</svg>')
    cap = bi("Merthyr Tydfil in 1831. The four ironworks ring the old village on the Taf; the Castle Inn stood on the High Street. Positions of the inn, the castle, Penydarren House and the Waun are close, not exact.",
             "Merthyr Tudful yn 1831. Mae’r pedwar gwaith haearn o gwmpas yr hen bentref ar lan Taf; safai’r Castle Inn ar y Stryd Fawr. Mae lleoliad y dafarn, y castell, Tŷ Penydarren a’r Waun yn agos, nid yn union.")
    return (f'<figure class="mr-fig"><div class="ar-grid"><div class="ar-mapbox">{svg}</div><ol class="ar-list">{items}</ol></div>'
            f'<figcaption>{cap}</figcaption></figure>')


# ---------------------------------------------------------------- reading list
_O, _B, _W = "p", "b", "w"
REFS = {
 "merthyr-rising": dict(dwb=["dic-penderyn", "lewsyn-yr-heliwr"], items=[
   (_O, "The Cambrian (Swansea)", "Reports of the Merthyr riots and the Cardiff assizes", "June to August 1831",
    "The newspaper of the time, with William Crawshay’s own eyewitness account of the Rising and the reports of the trials.",
    "Papur newydd y cyfnod, gyda hanes llygad-dyst William Crawshay ei hun o’r Gwrthryfel ac adroddiadau’r achosion."),
   (_O, "National Library of Wales", "Cyfarthfa Papers (the papers of the Crawshay family)", "manuscripts, Aberystwyth",
    "The letters and accounts of the Cyfarthfa works, among them the ‘Riot Expences’ kept in June 1831.",
    "Llythyrau a chyfrifon gwaith Cyfarthfa, yn eu plith y ‘Riot Expences’ a gadwyd ym Mehefin 1831."),
   (_B, "Gwyn A. Williams", "The Merthyr Rising", "Croom Helm, 1978; University of Wales Press, 1988",
    "The great book on the Rising, by the Merthyr-born historian from Dowlais.",
    "Y llyfr mawr ar y Gwrthryfel, gan yr hanesydd o Ddowlais."),
   (_B, "Gwyn A. Williams", "The Merthyr Riots: Settling the Account", "National Library of Wales Journal XI/2, 1959",
    "How the authorities paid for the soldiers and the special constables, and what the papers tell us of the days of the Rising.",
    "Sut y talodd yr awdurdodau am y milwyr a’r cwnstabliaid arbennig, a’r hyn a ddywed y papurau am ddyddiau’r Gwrthryfel.",
    "https://www.genuki.org.uk/big/wal/Archives/NLWjournals/Merthyr"),
   (_B, "Harri Webb", "Dic Penderyn and the Merthyr Rising of 1831", "Swansea, 1956",
    "The poet’s short book that did much to bring Dic’s story back to Wales.",
    "Llyfr byr y bardd a wnaeth lawer i ddod â hanes Dic yn ôl i Gymru."),
   (_B, "Joseph Gross", "A Brief History of Merthyr Tydfil", "Starling Press, 1980",
    "The town from its saint to the ironworks and after.",
    "Y dref o’i santes i’r gweithfeydd haearn a wedyn."),
   (_B, "Margaret Stewart Taylor", "The Crawshays of Cyfarthfa Castle: a family history", "Robert Hale, 1967",
    "The four generations of the Crawshays, the Iron Kings of Merthyr.",
    "Pedair cenhedlaeth y Crawshays, Brenhinoedd Haearn Merthyr."),
   (_W, "Dictionary of Welsh Biography", "Crawshay family, of Cyfarthfa", "National Library of Wales",
    "Richard Crawshay and his son and grandson, the masters of Cyfarthfa.",
    "Richard Crawshay a’i fab a’i ŵyr, meistri Cyfarthfa.",
    "https://biography.wales/article/s-CRAW-CYF-1739"),
 ]),
}

# ---------------------------------------------------------------- sources beside the claims
_WP = "https://en.wikipedia.org/wiki/"


def _wp(key, title, slug, en, cy):
    return key, dict(short=("Wikipedia", "Wikipedia"), t=title, by=("Wikipedia", "Wikipedia"), note=(en, cy), url=_WP + slug, lang="en")


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("mr-gaw-1959", "Gwyn A. Williams, 1959", "Gwyn A. Williams, 1959", "The Merthyr Riots: Settling the Account",
         "Gwyn A. Williams, National Library of Wales Journal XI/2 (1959), on GENUKI", "Gwyn A. Williams, Cylchgrawn Llyfrgell Genedlaethol Cymru XI/2 (1959), ar GENUKI",
         "On 2 June 1831, led by the ironstone miners of William Crawshay, the people attacked the houses of ironmasters and bailiffs; next morning a detachment of the 93rd Highland Regiment from Brecon marched to the Castle Inn, where the High Sheriff waited with the masters and magistrates; led by Lewis Lewis the crowd seized their weapons; after a protracted struggle about a hundred were hurt, a score fatally; under sustained sniping the Highlanders withdrew to Penydarren House, for eight days the sole refuge of authority; by 4 June armed insurrection, road-blocks, banners capped with a symbolic loaf and literally dyed in blood; on the Brecon Road they ambushed the 93rd’s baggage train and its escort of forty Glamorgan Yeomanry and beat off a relief force of a hundred cavalry; on the Swansea Road they ambushed and disarmed the Swansea Yeomanry and threw them back to Neath; strikes in north Monmouthshire and the Neath and Swansea valleys; on the 6th 450 troops dispersed the mass meeting on the Waun above Dowlais; Lewis Lewis captured on the 7th; leaders shipped in shackles to Cardiff; ‘with the rising, the pre-history of that movement comes to an end’; the first trade unions on the coalfield and the autumn lock-out over union recognition at Dowlais and Plymouth; an anti-truck society and political unions formed in 1831; much judicial evidence lost; Crawshay wrote the fullest eye-witness account for the Cambrian; the ‘Riot Expences’ roll of 125 items, with 55 requisition orders from Penydarren House, 3 to 11 June.",
         "Ar 2 Mehefin 1831, dan arweiniad glowyr mwyn haearn William Crawshay, ymosododd y bobl ar dai meistri haearn a beilïaid; fore trannoeth martsiodd mintai o’r 93ain Gatrawd Ucheldirol o Aberhonddu i’r Castle Inn, lle’r arhosai’r Uchel Siryf gyda’r meistri a’r ynadon; dan arweiniad Lewis Lewis cipiodd y dyrfa eu harfau; wedi ymrafael hir anafwyd tua chant, ugain yn angheuol; dan saethu cyson enciliodd yr Ucheldirwyr i Dŷ Penydarren, unig loches yr awdurdodau am wyth diwrnod; erbyn 4 Mehefin gwrthryfel arfog, rhwystrau ar y ffyrdd, baneri â thorth ar eu pen ac wedi’u lliwio’n llythrennol mewn gwaed; ar ffordd Aberhonddu ymosodasant ar drên bagiau’r 93ain a’i osgordd o ddeugain o Iwmyn Morgannwg a gyrru ymaith gant o farchfilwyr; ar ffordd Abertawe diarfogwyd Iwmyn Abertawe a’u gyrru’n ôl i Gastell-nedd; streiciau yng ngogledd Sir Fynwy a chymoedd Nedd a Thawe; ar y 6ed chwalodd 450 o filwyr y cyfarfod mawr ar y Waun uwchben Dowlais; daliwyd Lewis Lewis ar y 7fed; anfonwyd yr arweinwyr mewn gefynnau i Gaerdydd; ‘gyda’r gwrthryfel daw cynhanes y mudiad hwnnw i ben’; yr undebau llafur cyntaf ar y maes glo a’r cloi allan yn yr hydref yn Nowlais a Plymouth; cymdeithas yn erbyn y system dryc ac undebau gwleidyddol yn 1831; collwyd llawer o’r dystiolaeth gyfreithiol; ysgrifennodd Crawshay yr hanes llygad-dyst llawnaf i’r Cambrian; rholyn ‘Riot Expences’ o 125 eitem, gyda 55 o orchmynion o Dŷ Penydarren, 3 i 11 Mehefin.",
         url="https://www.genuki.org.uk/big/wal/Archives/NLWjournals/Merthyr"),
    _src("mr-newgate", "Newgate Calendar", "Newgate Calendar", "Lewis Lewis, Richard Lewis, David Hughes, Thomas Vaughan, David Thomas and others: the Merthyr Tydfil rioters, June 1831",
         "The Newgate Calendar, drawn from the newspaper reports of 1831, on Pascal Bonenfant’s site", "Calendr Newgate, o adroddiadau papurau newydd 1831, ar wefan Pascal Bonenfant",
         "An account of the time, written from the masters’ side: the magistrates at the Castle Inn; a detachment of the 93rd under Major Folkes on 3 June; the court’s books and Mr Coffin’s furniture burned in the street; a deputation asked for higher wages; the crowd addressed by the ironmasters in English and Welsh, Mr Crawshay and Mr Guest among them; soldiers at the windows fired; thirteen found dead in the street and others carried off; nearly twenty soldiers wounded; at Hirwaun two red flags were soaked in a basin of calf’s blood; on the Monday meeting at the Waun near Dowlais the Riot Act was read and the Highlanders levelled their muskets, but the word to fire was never given; Lewis Lewis and Richard Lewis sentenced to death at the Cardiff summer assizes.",
         "Hanes o’r cyfnod, wedi’i ysgrifennu o ochr y meistri: yr ynadon yn y Castle Inn; mintai o’r 93ain dan yr Uwchgapten Folkes ar 3 Mehefin; llyfrau’r llys a dodrefn Mr Coffin wedi’u llosgi yn y stryd; dirprwyaeth yn gofyn am gyflogau uwch; y meistri haearn yn annerch y dyrfa yn Saesneg ac yn Gymraeg, Mr Crawshay a Mr Guest yn eu plith; taniodd y milwyr o’r ffenestri; cafwyd tri ar ddeg yn farw yn y stryd a chludwyd eraill ymaith; clwyfwyd bron i ugain o filwyr; yn Hirwaun trochwyd dwy faner goch mewn basn o waed llo; yng nghyfarfod dydd Llun ar y Waun ger Dowlais darllenwyd y Ddeddf Terfysg ac anelodd yr Ucheldirwyr eu mysgedi, ond ni roddwyd y gair i danio; dedfrydwyd Lewis Lewis a Richard Lewis i farwolaeth ym mrawdlys haf Caerdydd.",
         url="https://pascalbonenfant.com/18c/newgatecalendar/lewis_lewis_richard_lewis_david_hughes_thomas_vaughan_david_thomas_and_others.html"),
    _src("mr-ggat", "Cadw and GGAT", "Cadw ac YAMM", "Merthyr Tydfil: historic landscape characterisation",
         "Glamorgan-Gwent Archaeological Trust for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent i Cadw",
         "Dowlais, established in 1759, probably the first works in south Wales to use coke, followed by Plymouth in 1763, Cyfarthfa in 1765 and Penydarren in 1784; the village of Merthyr grew after the first ironworks were set up at the head of the Taff valley, with the great upsurge in the 1780s; coal, ironstone and limestone lay close at hand.",
         "Dowlais, a sefydlwyd yn 1759, y gwaith cyntaf yn ne Cymru i ddefnyddio golosg yn ôl pob tebyg, ac yna Plymouth yn 1763, Cyfarthfa yn 1765 a Phenydarren yn 1784; tyfodd pentref Merthyr wedi sefydlu’r gweithfeydd haearn cyntaf ym mlaen Cwm Taf, gyda’r twf mawr yn yr 1780au; roedd glo, mwyn haearn a chalchfaen wrth law.",
         url="https://heneb.org.uk/archive/ggat/cadw/historic_landscape/Merthyr_Tydfil/English/Merthyr_Main.htm"),
    _src("mr-crawshay-dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Crawshay family, of Cyfarthfa, Glamorganshire, industrialists",
         "Watkin William Price, Dictionary of Welsh Biography, National Library of Wales", "Watkin William Price, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Richard Crawshay (1739–1810), born near Leeds, took over Cyfarthfa and became sole proprietor in 1794; William Crawshay I (1764–1834) ran the London selling house; William Crawshay II (1788–1867) was the actual manager of the Cyfarthfa and Hirwaun works, bought works at Treforest and in the Forest of Dean, was generally called the ‘Iron King’, built Cyfarthfa Castle and Caversham Park; in his time the works grew immensely; Cyfarthfa passed to his son Robert Thompson Crawshay.",
         "Richard Crawshay (1739–1810), a aned ger Leeds, a gymerodd Gyfarthfa a dod yn unig berchennog yn 1794; William Crawshay I (1764–1834) a redai’r tŷ gwerthu yn Llundain; William Crawshay II (1788–1867) oedd gwir reolwr gweithfeydd Cyfarthfa a Hirwaun, prynodd weithfeydd yn Nhrefforest ac yn Fforest y Ddena, fe’i gelwid yn gyffredin yn ‘Frenin yr Haearn’, a chododd Gastell Cyfarthfa a Caversham Park; yn ei amser tyfodd y gweithfeydd yn aruthrol; aeth Cyfarthfa i’w fab Robert Thompson Crawshay.",
         url="https://biography.wales/article/s-CRAW-CYF-1739"),
    _src("mr-crawshay-graces", "Grace’s Guide", "Grace’s Guide", "William Crawshay (1788–1867)",
         "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "Born 1788; from 1810 manager of his father’s Cyfarthfa works, then the world’s largest, and known as the ‘Iron King’; married Elizabeth Homfray in 1808, Isabel Thompson in 1815 and Isabella Johnson in 1828; built Cyfarthfa Castle in the 1820s and Caversham Park in 1850; member of the Institution of Civil Engineers in 1838; retired to Caversham in 1847; died 4 August 1867; his eldest son William drowned crossing the Severn in 1839; Cyfarthfa passed to Robert Thompson Crawshay.",
         "Ganed 1788; o 1810 rheolwr gwaith Cyfarthfa ei dad, y mwyaf yn y byd bryd hynny, ac fe’i gelwid yn ‘Frenin yr Haearn’; priododd Elizabeth Homfray yn 1808, Isabel Thompson yn 1815 ac Isabella Johnson yn 1828; cododd Gastell Cyfarthfa yn yr 1820au a Caversham Park yn 1850; aelod o Sefydliad y Peirianwyr Sifil yn 1838; ymddeolodd i Caversham yn 1847; bu farw 4 Awst 1867; boddwyd ei fab hynaf William wrth groesi Hafren yn 1839; aeth Cyfarthfa i Robert Thompson Crawshay.",
         url="https://www.gracesguide.co.uk/William_Crawshay_(1788-1867)"),
    _wp("mr-castle-wiki", "Cyfarthfa Castle", "Cyfarthfa_Castle",
        "Designed in 1824 by Robert Lugar for William Crawshay II and built for about £30,000 of local stone, with 15 towers and 72 rooms; completed in 1825; sold to the council in 1908, part of the ground floor became the museum and the rest a school from 1913; Cyfarthfa Park is Grade II* on the Cadw/ICOMOS register.",
        "Fe’i cynlluniwyd yn 1824 gan Robert Lugar i William Crawshay II a’i godi am ryw £30,000 o garreg leol, gyda 15 tŵr a 72 ystafell; fe’i gorffennwyd yn 1825; fe’i gwerthwyd i’r cyngor yn 1908, daeth rhan o’r llawr isaf yn amgueddfa a’r gweddill yn ysgol o 1913; mae Parc Cyfarthfa yn Radd II* ar gofrestr Cadw/ICOMOS."),
    _wp("mr-cyfarthfa-wiki", "Cyfarthfa Ironworks", "Cyfarthfa_Ironworks",
        "Begun in 1765 by Anthony Bacon and William Brownrigg; leased to Richard Crawshay from 1786; cannon for the wars; Nelson visited in 1802; by 1819 six blast furnaces making 23,000 tons; the castle of 1824 overlooks the works across the river; the six surviving blast furnaces are the largest and most complete of their type anywhere.",
        "Fe’i dechreuwyd yn 1765 gan Anthony Bacon a William Brownrigg; ar brydles i Richard Crawshay o 1786; gynnau mawr i’r rhyfeloedd; ymwelodd Nelson yn 1802; erbyn 1819 chwe ffwrnais chwyth yn gwneud 23,000 tunnell; mae castell 1824 yn edrych dros y gweithfeydd ar draws yr afon; y chwe ffwrnais chwyth sydd ar ôl yw’r rhai mwyaf a mwyaf cyflawn o’u bath yn unman."),
    _wp("mr-dowlais-wiki", "Dowlais Ironworks", "Dowlais_Ironworks",
        "Founded on 19 September 1759 by nine partners with £4,000, including Isaac Wilkinson of Bersham; John Guest manager from 1767; under Josiah John Guest one of the world’s great industrial concerns; rails for the Stockton and Darlington Railway in 1821; in 1845 eighteen blast furnaces, 7,300 workers and 88,400 tons a year.",
        "Fe’i sefydlwyd ar 19 Medi 1759 gan naw partner gyda £4,000, gan gynnwys Isaac Wilkinson o’r Bers; John Guest yn rheolwr o 1767; dan Josiah John Guest un o fentrau diwydiannol mawr y byd; cledrau Rheilffordd Stockton a Darlington yn 1821; yn 1845 deunaw ffwrnais chwyth, 7,300 o weithwyr ac 88,400 tunnell y flwyddyn."),
    _wp("mr-penydarren-wiki", "Penydarren Ironworks", "Penydarren_Ironworks",
        "Built in 1784 by Samuel, Jeremiah and Thomas Homfray; Samuel built Penydarren House; the tramroad to Abercynon carried Trevithick’s locomotive.",
        "Fe’i codwyd yn 1784 gan Samuel, Jeremiah a Thomas Homfray; cododd Samuel Dŷ Penydarren; cariodd y dramffordd i Abercynon locomotif Trevithick."),
    _wp("mr-plymouth-wiki", "Plymouth Ironworks", "Plymouth_Ironworks",
        "On land leased from the Earl of Plymouth; established by John Guest and Isaac Wilkinson in 1763, passed to Anthony Bacon and then to Richard Hill; its metal was considered the finest in south Wales.",
        "Ar dir a brydleswyd gan Iarll Plymouth; fe’i sefydlwyd gan John Guest ac Isaac Wilkinson yn 1763, ac aeth i Anthony Bacon ac yna i Richard Hill; cyfrifid ei fetel y gorau yn ne Cymru."),
    _wp("mr-guest-wiki", "Josiah John Guest", "Josiah_John_Guest",
        "Born at Dowlais in 1785; could roll a bar or cut a tram of coal as well as any of his workmen; sole owner of Dowlais from 1815; in 1832 he became the first MP for Merthyr Tydfil; husband of Lady Charlotte Guest.",
        "Ganed yn Nowlais yn 1785; gallai rolio bar neu dorri tram o lo cystal ag unrhyw un o’i weithwyr; unig berchennog Dowlais o 1815; yn 1832 daeth yn aelod seneddol cyntaf Merthyr Tudful; gŵr yr Arglwyddes Charlotte Guest."),
    _wp("mr-merthyr-wiki", "Merthyr Tydfil", "Merthyr_Tydfil",
        "The ‘Iron Capital of the World’; the Rising of 1831 was brought on by the collection of debts, wage cuts and truck shops, where workers paid in tokens or credit notes could spend them only at shops owned by their employers; the slum district called China; the Grade I listed Cyfarthfa Castle.",
        "‘Prifddinas Haearn y Byd’; achoswyd Gwrthryfel 1831 gan gasglu dyledion, torri cyflogau a siopau tryc, lle na allai gweithwyr a delid mewn tocynnau neu nodiadau credyd eu gwario ond yn siopau eu cyflogwyr; ardal dlawd China; Castell Cyfarthfa, adeilad rhestredig Gradd I."),
    _wp("mr-redflag", "Red flag (politics)", "Red_flag_(politics)",
        "Two red flags soaked in calf’s blood were flown by marchers in south Wales during the Merthyr Rising of 1831; it is claimed to be the first time the red flag was waved as a banner of workers’ power.",
        "Chwifiwyd dwy faner goch wedi’u trochi mewn gwaed llo gan orymdeithwyr yn ne Cymru yng Ngwrthryfel Merthyr 1831; honnir mai dyna’r tro cyntaf i’r faner goch gael ei chwifio’n faner grym y gweithwyr."),
    _wp("mr-newport", "Newport Rising", "Newport_Rising",
        "On 4 November 1839 some 4,000 Chartists under John Frost marched on Newport.",
        "Ar 4 Tachwedd 1839 gorymdeithiodd rhyw 4,000 o Siartwyr dan John Frost ar Gasnewydd."),
    _wp("mr-hardie", "Keir Hardie", "Keir_Hardie",
        "A founder of the Labour Party and its first parliamentary leader; elected to Parliament for Merthyr Tydfil in 1900.",
        "Un o sylfaenwyr y Blaid Lafur a’i harweinydd seneddol cyntaf; fe’i hetholwyd i’r Senedd dros Ferthyr Tudful yn 1900."),
    _src("mr-price-dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Price, Joseph Tregelles (1784–1854), Quaker and ironmaster",
         "Watkin William Price, Dictionary of Welsh Biography, National Library of Wales", "Watkin William Price, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Of the Neath Abbey ironworks; visited Dic Penderyn in Cardiff gaol, became convinced of his innocence and rode to see Lord Melbourne, winning a short reprieve; founder and first president of the Peace Society of 1816; no cannon, shot or gun was ever to be made by his men.",
         "O waith haearn Abaty Nedd; ymwelodd â Dic Penderyn yng ngharchar Caerdydd, daeth yn argyhoeddedig ei fod yn ddieuog a marchogodd i weld yr Arglwydd Melbourne, gan ennill gohiriad byr; sylfaenydd a llywydd cyntaf Cymdeithas Heddwch 1816; ni chai ei ddynion fyth wneud gynnau mawr, bwledi na gynnau.",
         url="https://biography.wales/article/s-PRIC-TRE-1784"),
    _src("mr-school", "School History", "School History", "Merthyr Rising: fact file",
         "SchoolHistory.co.uk", "SchoolHistory.co.uk",
         "The four great ironworks; housing crammed together with little sanitation, cholera and typhoid; the truck system and ‘tommy shops’; the depression from 1829; the Court of Requests and its bailiffs; Merthyr had no MP; a mass meeting on the Waun on 30 May 1831, considered the largest political meeting of workers held in Wales; Crawshay cut wages at Cyfarthfa and sacked 84 puddlers; the bailiffs took Lewis Lewis’s trunk and a crowd at Hirwaun took it back from the shopkeeper; on 2 June a bailiff’s house ransacked; the magistrates at the Castle Inn with about 70 special constables; the Riot Act read in Welsh and English; Joseph Coffin’s house stormed and the debt records destroyed; the deputation’s demands included the abolition of the Court of Requests and higher wages.",
         "Y pedwar gwaith haearn mawr; tai wedi’u gwasgu at ei gilydd heb fawr o lanweithdra, colera a theiffoid; y system dryc a’r ‘siopau tommy’; y dirwasgiad o 1829; Llys y Ceisiadau a’i feilïaid; nid oedd gan Ferthyr aelod seneddol; cyfarfod mawr ar y Waun ar 30 Mai 1831, a ystyrir y cyfarfod gwleidyddol mwyaf o weithwyr a gynhaliwyd yng Nghymru; torrodd Crawshay gyflogau yng Nghyfarthfa a diswyddo 84 o bwdlwyr; cymerodd y beilïaid gist Lewis Lewis a chymerodd tyrfa yn Hirwaun hi’n ôl gan y siopwr; ar 2 Mehefin ysbeiliwyd tŷ beili; yr ynadon yn y Castle Inn gyda rhyw 70 o gwnstabliaid arbennig; darllenwyd y Ddeddf Terfysg yn Gymraeg ac yn Saesneg; ymosodwyd ar dŷ Joseph Coffin a dinistrio cofnodion y dyledion; roedd gofynion y ddirprwyaeth yn cynnwys diddymu Llys y Ceisiadau a chyflogau uwch.",
         url="https://schoolhistory.co.uk/industrial/merthyr-rising/"),
    _src("mr-iwa", "IWA, 2022", "IWA, 2022", "‘O Arglwydd, dyma Gamwedd’: Remembering the Merthyr Rising",
         "Adam Johannes, Institute of Welsh Affairs, June 2022", "Adam Johannes, Sefydliad Materion Cymreig, Mehefin 2022",
         "The bailiffs were allowed to take a single trunk of Lewis Lewis’s; within a day a crowd from Hirwaun took it back from the shopkeeper who had it; women played a leading part, and Joan Jenkins was sentenced to hard labour for her part in the Rising.",
         "Caniatawyd i’r beilïaid gymryd un gist yn eiddo i Lewis Lewis; o fewn diwrnod cymerodd tyrfa o Hirwaun hi’n ôl gan y siopwr a’i daliai; chwaraeodd menywod ran flaenllaw, a dedfrydwyd Joan Jenkins i lafur caled am ei rhan yn y Gwrthryfel.",
         url="https://www.iwa.wales/agenda/2022/06/injustice-merthyr-rising/"),
    _src("mr-cynon", "Cynon Culture", "Cynon Culture", "Lewis Lewis (Merthyr riots 1831)",
         "Cynon Valley history pages", "Tudalennau hanes Cwm Cynon",
         "Christened 21 March 1793 at Penderyn; a haulier; led the attack on Joseph Coffin’s house on 2 June; caught on 7 June in the woods of Hendrebolon; condemned to death at Cardiff by Mr Justice Bosanquet for riotous assembly and the destruction of the house and property of Joseph Coffin; sentence commuted to transportation for life.",
         "Bedyddiwyd 21 Mawrth 1793 ym Mhenderyn; halier; arweiniodd yr ymosodiad ar dŷ Joseph Coffin ar 2 Mehefin; fe’i daliwyd ar 7 Mehefin yng nghoed Hendrebolon; fe’i dedfrydwyd i farwolaeth yng Nghaerdydd gan yr Ustus Bosanquet am ymgynnull terfysglyd a dinistrio tŷ ac eiddo Joseph Coffin; newidiwyd y ddedfryd i alltudiaeth am oes.",
         url="https://www.cynonculture.co.uk/penderyn/mr-lewis-lewis-lewsyn-yr-heliwr-also-known-as-lewsyn-shanco-lewis/"),
    _src("mr-arbuthnot", "Harriet Arbuthnot’s journal", "Dyddiadur Harriet Arbuthnot", "New petition launched to clear the name of Dic Penderyn",
         "Nation.Cymru, 8 May 2023, quoting the journal of Harriet Arbuthnot, June 1831", "Nation.Cymru, 8 Mai 2023, yn dyfynnu dyddiadur Harriet Arbuthnot, Mehefin 1831",
         "Harriet Arbuthnot wrote in June 1831 of ‘a great riot in Wales’ in which ‘the soldiers have killed 24 people’, and set it beside Peterloo, which the newspapers had written up for weeks while ‘this Welsh riot is scarcely mentioned’.",
         "Ysgrifennodd Harriet Arbuthnot ym Mehefin 1831 am ‘a great riot in Wales’ lle ‘the soldiers have killed 24 people’, a’i gymharu â Peterloo, yr ysgrifennodd y papurau amdano am wythnosau tra ‘this Welsh riot is scarcely mentioned’.",
         url="https://nation.cymru/news/new-petition-launched-to-clear-the-name-of-dic-penderyn"),
    _src("mr-nation-2023", "Nation.Cymru, 2023", "Nation.Cymru, 2023", "New petition launched to clear the name of Dic Penderyn",
         "Nation.Cymru, 8 May 2023", "Nation.Cymru, 8 Mai 2023",
         "A new petition launched over the coronation weekend asked King Charles for a royal pardon for Richard Lewis; earlier attempts include Ann Clwyd’s petition of 2015.",
         "Gofynnodd deiseb newydd a lansiwyd dros benwythnos y coroni i’r Brenin Charles am bardwn brenhinol i Richard Lewis; ymhlith ymdrechion cynharach mae deiseb Ann Clwyd yn 2015.",
         url="https://nation.cymru/news/new-petition-launched-to-clear-the-name-of-dic-penderyn"),
    _src("mr-kinnock", "Stephen Kinnock MP, 2016", "Stephen Kinnock AS, 2016", "Kinnock dismayed at decision not to grant a posthumous pardon for Dic Penderyn",
         "Stephen Kinnock MP, 16 November 2016", "Stephen Kinnock AS, 16 Tachwedd 2016",
         "In July 2016 he led a delegation of Dic Penderyn’s descendants and campaigners from Aberavon and Merthyr to the Ministry of Justice with a petition of 600 names; the Ministry replied that it could add nothing to the 2015 answer, that the Royal Prerogative of Mercy is only used where evidence shows conclusively that the person was innocent; Kinnock said the fight would go on.",
         "Yng Ngorffennaf 2016 arweiniodd ddirprwyaeth o ddisgynyddion Dic Penderyn ac ymgyrchwyr o Aberafan a Merthyr i’r Weinyddiaeth Gyfiawnder gyda deiseb o 600 o enwau; atebodd y Weinyddiaeth na allai ychwanegu dim at ateb 2015, mai dim ond lle bo tystiolaeth yn dangos yn derfynol fod rhywun yn ddieuog y defnyddir Uchelfraint Drugaredd; dywedodd Kinnock y byddai’r frwydr yn parhau.",
         url="https://www.stephenkinnock.co.uk/kinnock-dismayed-at-decision-not-to-grant-a-posthumous-pardon-for-dic-penderyn/"),
    _src("mr-historicuk", "Historic UK", "Historic UK", "Dic Penderyn, Welsh working class martyr",
         "Siôn Williams, Historic UK, 14 June 2024", "Siôn Williams, Historic UK, 14 Mehefin 2024",
         "Hanged outside Cardiff gaol in St Mary Street, now the entrance to Cardiff Market; a plaque stands outside the market near the gallows site; a memorial was set on his grave by trade unionists in 1966; a memorial was unveiled outside Merthyr Tydfil library in 1977.",
         "Fe’i crogwyd y tu allan i garchar Caerdydd yn Heol Eglwys Fair, mynedfa Marchnad Caerdydd heddiw; mae plac y tu allan i’r farchnad ger safle’r crocbren; gosodwyd cofeb ar ei fedd gan undebwyr llafur yn 1966; dadorchuddiwyd cofeb y tu allan i lyfrgell Merthyr Tudful yn 1977.",
         url="https://www.historic-uk.com/HistoryUK/HistoryofWales/Dic-Penderyn-Welsh-Martyr/"),
    _src("mr-penry", "Wikimedia Commons", "Wikimedia Commons", "Cyfarthfa Ironworks Interior at Night, by Penry Williams (1825)",
         "Wikimedia Commons, file record of the painting", "Wikimedia Commons, cofnod y llun",
         "Penry Williams (1802–1885), painter of Merthyr; his Cyfarthfa Ironworks Interior at Night of 1825, and his Crawshay’s Cyfarthfa Ironworks of 1817 (Amgueddfa Cymru); many of his paintings are in Cyfarthfa Castle Museum.",
         "Penry Williams (1802–1885), arlunydd o Ferthyr; ei Du mewn i Waith Haearn Cyfarthfa liw Nos o 1825, a’i Waith Haearn Cyfarthfa Crawshay o 1817 (Amgueddfa Cymru); mae llawer o’i luniau yn Amgueddfa Castell Cyfarthfa.",
         url="https://commons.wikimedia.org/wiki/File:%27Cyfarthfa_Ironworks_Interior_at_Night%27,_by_Penry_Williams,_(1825).jpg"),
    _src("mr-commons-places", "Wikimedia Commons", "Wikimedia Commons", "Photographs of Merthyr’s industrial monuments (Geograph)",
         "Geograph photographs on Wikimedia Commons", "Lluniau Geograph ar Wikimedia Commons",
         "Pont-y-Cafnau, the iron rail bridge and aqueduct of 1793; the old stables of the Dowlais ironworks; the copy of Trevithick’s 1804 locomotive at Cyfarthfa Castle.",
         "Pont-y-Cafnau, y bont reilffordd a’r ddyfrbont haearn o 1793; hen stablau gwaith haearn Dowlais; y copi o locomotif Trevithick 1804 yng Nghastell Cyfarthfa.",
         url="https://commons.wikimedia.org/wiki/Category:Pont-y-Cafnau"),
])
