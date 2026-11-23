# Long read: the cottages of Wales (the croglofft, clom walls and the tŷ unnos). Batch 2 of the historic buildings
# section Ifan asked for on 17 November 2026 ("Also other historic buildings and architecture in Wales").
# Read for it (through tools/text_research_in.json, 17 Nov): Museum Wales pages for Llainfadyn and Nant Wallter (English
# and Welsh), Cadw listing 13853 (Llainfadyn), Pembrokeshire County Council's news on Penrhos Cottage, Coflein 424471,
# the Snowdonia Society's history of Tŷ Hyll, Bangor University's ISWE project on Newtown Mountain and Coflein 410446.
# Left out: the old saying that a tŷ unnos family could also claim the land "an axe's throw" from the door (not in any
# source read); Tŷ Hyll's "robbers" stories. Museum Wales says Llainfadyn was moved in 1956 and opened in 1962; Cadw
# says re-erected 1962: both kept.
from refs import B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


TOP = "Nantwallter Cottage, St Fagans Museum, Cardiff - geograph.org.uk - 5897410.jpg"
TOP_CREDIT = ("David Hallam-Jones", _SA2[0], _SA2[1],
              "Nant Wallter, a farm labourer’s cottage of about 1770 from Taliaris, with walls of clom and a thatched roof, at St Fagans",
              "Nant Wallter, bwthyn gwas fferm o tua 1770 o Daliaris, â waliau clom a tho gwellt, yn Sain Ffagan")

FIGS = {
    "nant": _f("Thatched House St Fagans 1.JPG", "Immanuel Giel", _PD,
               "The thatch of Nant Wallter hangs well over its thick clom walls, so that the rain runs off",
               "Mae to gwellt Nant Wallter yn bargodi ymhell dros ei waliau clom trwchus, fel bod y glaw’n rhedeg i ffwrdd", 2357, 1760),
    "llainfadyn": _f("Llainfadyn Cottage, St Fagans Museum, Cardiff (geograph 5896796).jpg", "David Hallam-Jones", _SA2,
                     "Llainfadyn, a quarryman’s cottage of 1762 from Rhostryfan, built of mountain boulders under a roof of local slate",
                     "Llainfadyn, bwthyn chwarelwr o 1762 o Rostryfan, wedi’i godi o gerrig mawr y mynydd dan do o lechi lleol", 3517, 2867),
    "penrhos": _f("Y Bwthyn Penrhôs - Penrhos Cottage - geograph.org.uk - 7649506.jpg", "Alan Hughes", _SA2,
                  "Penrhos Cottage near Maenclochog, Pembrokeshire’s last surviving tŷ unnos",
                  "Bwthyn Penrhos ger Maenclochog, y tŷ unnos olaf sydd wedi goroesi yn Sir Benfro", 4032, 3024),
    "tyhyll": _f("Ty Hyll, The Ugly House, Capel Curig - geograph.org.uk - 6725742.jpg", "Paul Farmer", _SA2,
                 "Tŷ Hyll, the Ugly House, by the Llugwy near Capel Curig: great boulders laid without mortar",
                 "Tŷ Hyll ger afon Llugwy, Capel Curig: cerrig anferth wedi’u gosod heb forter", 4165, 3663),
}

from cottages_en import P as _EN  # noqa: E402
from cottages_cy import P as _CY  # noqa: E402

STORY = dict(id="cottages", era="industrial", art="hare", mins=10, figs=FIGS,
  people=["iorwerth-peate"],
  places=["stfagans"],
  events=[],
  links=[("place-stfagans.html", "St Fagans, where Llainfadyn and Nant Wallter stand", "Sain Ffagan, lle saif Llainfadyn a Nant Wallter"),
         ("story-slate-roofing-the-world.html", "Slate: roofing the world", "Llechi: toi’r byd"),
         ("story-welsh-longhouse.html", "The Welsh longhouse", "Y tŷ hir"),
         ("topic-buildings.html", "Houses and buildings of Wales: all the pages", "Tai ac adeiladau Cymru: yr holl dudalennau")],
  en="Cottages of Wales: the croglofft, the clom wall and the tŷ unnos",
  cy="Bythynnod Cymru: y groglofft, y wal glom a’r tŷ unnos",
  sumEn="The homes of the quarrymen, shepherds and farmhands of Wales: one room and a half-loft, walls of boulders or clay, and houses built on the common in a single night. Visit Llainfadyn (1762), Nant Wallter, Penrhos Cottage and Tŷ Hyll.",
  sumCy="Cartrefi chwarelwyr, bugeiliaid a gweision fferm Cymru: un ystafell a hanner llofft, waliau o gerrig mawr neu glai, a thai a godwyd ar y comin mewn un noson. Ymwelwch â Llainfadyn (1762), Nant Wallter, Bwthyn Penrhos a Thŷ Hyll.",
  pEn=_EN, pCy=_CY)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, url_cy=None, lang="en"):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
    return key, d


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_MW = ("Amgueddfa Cymru – Museum Wales, St Fagans", "Amgueddfa Cymru, Sain Ffagan")

CITES = dict([
    _src("co-llain-museum", "St Fagans", "Sain Ffagan", "Llainfadyn Cottage and Cae Adda Byre", *_MW,
         "From Snowdonia, built in 1762, the date carved on the right-hand side of the fireplace lintel; built of mountain boulders, with a pair of stout oak trusses holding a roof of small, locally quarried slates; ‘In contrast to farmhouses, cottages were the homes of people who did not own enough land to live off’: farm labourers, craftsmen or, here, quarrymen and their families; divided by furniture into bedrooms and a half-loft for the children, ‘a layout that was commonly found throughout west Wales’; quarrying dangerous but quite well paid, as the good furniture of about 1870 shows; an oak dresser of the early 1700s and a cwpwrdd bara caws original to the cottage; families kept pigs, a cow or two and poultry; a cow shed from Waunfawr added to show a tyddyn; from Llainfadyn, Rhostryfan; moved 1956, opened 1962.",
         "O Eryri, codwyd yn 1762, y dyddiad ar linter y lle tân; cerrig mawr y mynydd, cyplau derw a llechi lleol; roedd bythynnod yn gartrefi i bobl heb ddigon o dir i fyw arno: gweision fferm, crefftwyr neu, yma, chwarelwyr; dodrefn yn rhannu’r tŷ a thaflod i’r plant, patrwm cyffredin yng ngorllewin Cymru; tâl eithaf da’r chwarelwyr; dresel dderw a chwpwrdd bara caws; moch, buwch neu ddwy ac ieir; beudy o’r Waunfawr; symudwyd 1956, agorwyd 1962.",
         url="https://museum.wales/stfagans/buildings/llainfadyn/", url_cy="https://amgueddfa.cymru/sainffagan/adeiladau/llainfadyn/"),
    _src("co-llain-cadw", "Cadw", "Cadw", "Llainfadyn, Museum of Welsh Life, St Fagans (listed building 13853, grade II)",
         "Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig",
         "A mid to late 1700s croglofft cottage from Rhostryfan, probably built in 1762 (dated); the home of quarrymen, who were above-average waged, hence the quality of the furnishings; re-erected at the museum in 1962; whitewashed walls of stone boulders built straight on the earth; a bressumer dated 1762; the croglofft at the south-west end; an earth floor with a slate platform for furniture and a slate slab near the doorway to keep out draughts; the cwpwrdd bara caws is late 1700s; listed as one of the first complete buildings re-erected at the museum.",
         "Bwthyn croglofft o ganol neu ddiwedd y 1700au o Rostryfan, 1762 yn ôl pob tebyg; cartref chwarelwyr a gâi gyflog uwch na’r cyffredin; ailgodwyd 1962; waliau o gerrig mawr wedi’u gwyngalchu; croglofft yn y pen de-orllewinol; llawr pridd â llwyfan o lechen i’r dodrefn a llechen wrth y drws rhag y drafft; un o’r adeiladau cyflawn cyntaf a ailgodwyd.",
         url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13853"),
    _src("co-nant-museum", "St Fagans", "Sain Ffagan", "Nantwallter Cottage", *_MW,
         "A farmworker’s cottage built about 1770 in Taliaris, Carmarthenshire; walls of clom, a mixture of clay, mud and straw on a stone base, applied in layers; a thatched roof overhanging the walls, with heather and gorse beneath the thatch; small unglazed windows; one large room, a wattle partition, a tiny bedroom for the parents and the children in the half-loft or crog loft above; two wooden crucks like a giant letter ‘A’; peat burned on the fire; Morgan David Morgan and his family the first known occupants in 1786, working on the Taliaris estate and renting the cottage from it; by 1886 Evan and Mary Thomas and their eight children; Nan, the eldest daughter, spinning; a pig fattened in summer and killed in winter, its bladder used as a football; moved to St Fagans 1990, three years to rebuild, opened 1993.",
         "Bwthyn gwas fferm o tua 1770 o Daliaris, Sir Gaerfyrddin; waliau clom, clai, mwd a gwellt ar sylfaen garreg, mewn haenau; to gwellt yn bargodi, grug ac eithin oddi tano; ffenestri bach heb wydr; un ystafell, pared o fangorwaith, ystafell wely fach a llofft i’r plant; dwy nenfforch fel ‘A’; mawn ar y tân; Morgan David Morgan a’i deulu yn 1786; Evan a Mary Thomas a’u hwyth plentyn yn 1886; Nan yn nyddu; mochyn a’i bledren yn bêl-droed; symudwyd 1990, agorwyd 1993.",
         url="https://museum.wales/stfagans/buildings/nantwallter/", url_cy="https://amgueddfa.cymru/sainffagan/adeiladau/nantwallter/"),
    _src("co-penrhos-council", "Pembrokeshire County Council", "Cyngor Sir Penfro", "Grant funding secured to restore Pembrokeshire’s last surviving tŷ unnos",
         "Pembrokeshire County Council, newsroom", "Cyngor Sir Penfro, ystafell newyddion",
         "Penrhos Cottage near Llanycefn, Maenclochog, is Pembrokeshire’s last surviving tŷ unnos; tai unnos were traditionally built on common land between sunset and sunrise, often with the support of the local community, as a way of providing shelter for those in need; built in the early 1800s on the edge of the moorland as a modest dwelling and later rebuilt in more durable materials; a family home until 1968, then a museum from the early 1970s; a Pilgrim Trust grant for repairs to the thatch and lime walls; the museum service works with Maenclochog Community Council and the Friends of Penrhos Cottage; Hefin Wyn: its whitewashed walls, thatch, furniture and hearth ‘have been kept as they were when the last occupants lived there’; older people still remember John Williams, Penrhos, and the poets E. Llwyd Williams and Derfel Rees heralded its distinctiveness.",
         "Bwthyn Penrhos ger Llan-y-cefn, Maenclochog, yw tŷ unnos olaf Sir Benfro; codid tai unnos ar dir comin rhwng machlud a gwawr, yn aml gyda chymorth y gymuned; codwyd ar ddechrau’r 1800au ar gyrion y rhostir a’i ailgodi mewn defnyddiau cryfach; cartref teulu tan 1968, amgueddfa o ddechrau’r 1970au; grant i drwsio’r to gwellt a’r waliau calch; Hefin Wyn: y cyfan wedi’i gadw fel yr oedd; cofio John Williams, Penrhos; y beirdd E. Llwyd Williams a Derfel Rees.",
         url="https://newsroom.pembrokeshire.gov.uk/news/grant-funding-secured-to-restore-pembrokeshires-last-surviving-ty-unnos"),
    _src("co-penrhos-coflein", "Coflein", "Coflein", "Penrhos Cottage, Maenclochog (NPRN 424471)", *_RC,
         "Built in the early 19th century; a single-storey, double-fronted, whitewashed cottage with a thatched roof; two rooms, both ceiled, the right-hand room with a fireplace, the left unheated, with a door to a low outbuilding at the left end; restored and used as an exhibit of rural life by Pembrokeshire Museums Service; listed grade II as a well-restored small traditional cottage.",
         "Codwyd ar ddechrau’r bedwaredd ganrif ar bymtheg; bwthyn unllawr gwyngalchog â tho gwellt; dwy ystafell, tân yn yr un ar y dde, adeilad allan isel yn y pen chwith; wedi’i adfer yn arddangosfa o fywyd gwledig; gradd II.",
         url="https://coflein.gov.uk/en/site/424471/", url_cy="https://coflein.gov.uk/cy/safle/424471/"),
    _src("co-tyhyll-society", "Snowdonia Society", "Cymdeithas Eryri", "The history of Tŷ Hyll", "The Snowdonia Society", "Cymdeithas Eryri",
         "Legend says the house was built in the 15th century overnight as a tŷ unnos: ‘a house built during one night on common land, with a chimney smoking by dawn, could be claimed by the builders as their own property’; no one really knows who built it, or when; huge stones tilted out to stop rain entering, no mortar, gaps plugged with moss; the name may come from ‘Llugwy’, or from the rough boulders, as hyll can mean rough or crude as well as ugly; the first known resident the shepherd John Roberts in 1900, with a single living room, a large fireplace and a ladder to a sleeping loft; the Rileys lived there 1928–1961 and welcomed visitors; bought by the Snowdonia Society in 1988 and restored by volunteers; a tearoom and honeybee exhibition since 2012.",
         "Yn ôl y chwedl codwyd y tŷ dros nos yn y bymthegfed ganrif yn dŷ unnos; neb yn gwybod pwy a’i cododd na phryd; cerrig anferth heb forter, mwsogl yn y bylchau; efallai o ‘Llugwy’ neu o’r cerrig garw y daw’r enw; y bugail John Roberts yn 1900; teulu Riley 1928–1961; prynwyd gan Gymdeithas Eryri yn 1988; ystafell de ac arddangosfa gwenyn ers 2012.",
         url="https://snowdonia-society.org.uk/ugly-house/the-history-of-the-ugly-house"),
    _src("co-unnos-bangor", "Bangor University", "Prifysgol Bangor", "A Trajectory of Marginality: the life of the squatter colony on Newtown Mountain, 1848–1909",
         "Institute for the Study of Welsh Estates, Bangor University", "Sefydliad Ymchwil Ystadau Cymru, Prifysgol Bangor",
         "The remains of a 19th-century squatter settlement on Newtown Mountain, Penycae, near Wrexham; ‘Squatters built “tai unnos” on moorland waste. An old Welsh custom said that if you could build a house overnight on common land and have a chimney in action the next morning then the house and a small plot was yours’; the custom had no legal justification, but the squatters were tolerated by the landowner, Sir Watkin Williams Wynn, who seemingly did not charge them rent; Mary, photographed at 105 outside her daughter’s house in Afoneitha, had lived over 25 years on the mountain and is believed to be the ‘barefooted woman with on her head an immense lump of coal’ of Borrow’s Wild Wales (1862, p. 313).",
         "Olion anheddiad sgwatwyr o’r bedwaredd ganrif ar bymtheg ar Fynydd y Drenewydd, Pen-y-cae, ger Wrecsam; codai sgwatwyr dai unnos ar dir diffaith y rhos: os gellid codi tŷ dros nos ar dir comin a chael tân yn y simnai erbyn y bore, eich tŷ chi oedd ef a llain fach o dir; doedd dim sail gyfreithiol i’r arfer, ond goddefodd Syr Watkin Williams Wynn y sgwatwyr heb godi rhent; Mary, 105 oed, y wraig droednoeth â thalp o lo ar ei phen yn Wild Wales Borrow.",
         url="https://bangor.ac.uk/iswe/squatter-settlement-on-newtown-mountain"),
    _src("co-unnos-coflein", "Coflein", "Coflein", "Rhos y Gell and Nant-Arthur Squatter Settlement (NPRN 410446)", *_RC,
         "A dispersed pattern of several extant and derelict cottages, with the earthworks of former cottage sites, in the characteristic pattern of a ‘squatter settlement’ on moorland to the east of Frongoch lead mine; recorded during the Royal Commission’s aerial reconnaissance.",
         "Patrwm gwasgaredig o fythynnod, rhai’n sefyll a rhai’n adfeilion, ac olion hen fythynnod, ym mhatrwm nodweddiadol ‘anheddiad sgwatwyr’ ar y rhos i’r dwyrain o fwynglawdd plwm Frongoch; cofnodwyd o’r awyr gan y Comisiwn Brenhinol.",
         url="https://coflein.gov.uk/en/site/410446/", url_cy="https://coflein.gov.uk/cy/safle/410446/"),
    _src("lr3-dwb-peate", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Peate, Iorwerth Cyfeiliog (1901–1982)",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Born 27 February 1901 at Glan-llyn, Llanbryn-Mair, son and grandson of carpenters; his The Welsh House (1940) was inspired by Åke Campbell’s work on Irish houses; Keeper-in-Charge and later Curator of St Fagans 1948–71, he chose the buildings to be re-erected on the model of Skansen and recorded craft terms and dialects.",
         "Ganed 27 Chwefror 1901 yng Nglan-llyn, Llanbryn-Mair, yn fab ac yn ŵyr i seiri coed; ysbrydolwyd ei The Welsh House (1940) gan waith Åke Campbell ar dai Iwerddon; yn Geidwad ac wedyn yn Guradur Sain Ffagan 1948–71, dewisodd yr adeiladau i’w hailgodi ar batrwm Skansen a chofnododd eirfa crefftau a thafodieithoedd.",
         url="https://biography.wales/article/s6-PEAT-CYF-1901"),
    _src("lr3-stfagans-history", "St Fagans", "Sain Ffagan", "The history of St Fagans", *_MW,
         "St Fagans opened on 1 July 1948 as the UK’s first national open-air museum, on a site given by the Earl of Plymouth, with £50,000 raised by the people of Wales; the first building re-erected was Stryt Lydan Barn (1951), then Esgair Moel (1951), Kennixton (1955), Penrhiw Chapel (1956) and Cilewent (1959); recording of the oral tradition began after an appeal in 1958.",
         "Agorodd Sain Ffagan ar 1 Gorffennaf 1948 fel amgueddfa awyr agored genedlaethol gyntaf y DU, ar safle a roddwyd gan Iarll Plymouth, gyda £50,000 a gasglwyd gan bobl Cymru; yr adeilad cyntaf i’w ailgodi oedd Ysgubor Stryt Lydan (1951), yna Esgair Moel (1951), Kennixton (1955), Capel Penrhiw (1956) a Cilewent (1959); dechreuwyd cofnodi’r traddodiad llafar wedi apêl yn 1958.",
         url="https://museum.wales/stfagans/stfagans-history/"),
])

REFS = {
 "cottages": dict(dwb=["iorwerth-peate"], items=[
   (_B, "Iorwerth C. Peate", "The Welsh House: A Study in Folk Culture", "Y Cymmrodor 47, Honourable Society of Cymmrodorion, 1940",
    "The pioneering study of the homes of the Welsh countryside, cottages among them.", "Yr astudiaeth arloesol o gartrefi cefn gwlad Cymru, gan gynnwys y bythynnod."),
   (_B, "Eurwyn Wiliam", "Home-made Homes: Dwellings of the Rural Poor in Wales", "National Museum of Wales, 1988",
    "The cottages of the poor of Wales, the tŷ unnos among them.", "Bythynnod tlodion Cymru, gan gynnwys y tŷ unnos."),
   (_W, "Amgueddfa Cymru", "Llainfadyn Cottage and Cae Adda Byre", "museum.wales",
    "The quarryman’s cottage of 1762 at St Fagans.", "Bwthyn y chwarelwr o 1762 yn Sain Ffagan.",
    "https://museum.wales/stfagans/buildings/llainfadyn/"),
   (_W, "Amgueddfa Cymru", "Nantwallter Cottage", "museum.wales",
    "The clom cottage from Taliaris and the families who lived in it.", "Y bwthyn clom o Daliaris a’r teuluoedd a fu’n byw ynddo.",
    "https://museum.wales/stfagans/buildings/nantwallter/"),
   (_W, "The Snowdonia Society", "The history of Tŷ Hyll", "snowdonia-society.org.uk",
    "The Ugly House and the people who lived in it.", "Tŷ Hyll a’r bobl a fu’n byw ynddo.",
    "https://snowdonia-society.org.uk/ugly-house/the-history-of-the-ugly-house"),
 ]),
}
