# The first home of the faith: south-east Wales and the beginning of Christianity in Britain (story-first-home.html,
# /en/long-reads/first-home, /cy/erthyglau/cartref-cyntaf-y-ffydd: CY_NAMES in src/routes.py).
# Ifan asked, 29 November 2026, for a long read making the case that Gwent and Morgannwg were the first power base of
# Christianity in Britain, with person pages for Ffagan, Dyfan, Elfan and Medwy (src/saintpages_04la..d.py) and a page
# on St Peter's, Llanbedr-ar-fynydd (src/place_long_cathedral_llanbedr_mynydd.py).
# The words are in src/firsthome_en.py and src/firsthome_cy.py. Most sources are shared keys already in src/cites.py
# (lr2-, ro-, lm-, g-, fc-); the new ones (fh-) are below.
# House rules (EDITORIAL.md): Lucius told proudly, never "myth" or "legend"; the Britons and the Cymry, never "Celts";
# "AD" only before 1000; miles; "I" voice.

from firsthome_en import P as _EN
from firsthome_cy import P as _CY
from refs import P as _P, B as _B

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "caerleon": _f("Caerleon Amphitheatre (3536172266).jpg", "Alun Salt", _SA2,
                   "The amphitheatre at Caerleon, the City of the Legions, where Julius and Aaron died for the faith",
                   "Yr amffitheatr yng Nghaerllion, Dinas y Llengoedd, lle bu farw Julius ac Aaron dros y ffydd", 2848, 2136),
    "llanilltud": _f("Llantwit Major - St Illtud's Church - geograph.org.uk - 6660878.jpg", "Colin Smith", _SA2,
                     "St Illtud’s Church, Llanilltud Fawr, on the site of Illtud’s school, the most famous in Britain",
                     "Eglwys Sant Illtud, Llanilltud Fawr, ar safle ysgol Illtud, yr enwocaf ym Mhrydain", 1400, 1050),
}
TOP = "Caerwent Roman Town, Eastern Roman walls - geograph.org.uk - 5742244.jpg"
TOP_CREDIT = ("Michael Garlick", "CC BY-SA 2.0", _SA2[1],
              "The Roman walls of Caerwent, Venta Silurum, where a bowl marked with the Chi-Rho was buried in the 300s",
              "Muriau Rhufeinig Caer-went, Venta Silurum, lle claddwyd powlen â’r Chi-Rho arni yn y bedwaredd ganrif")

STORY = dict(id="first-home", era="roman", art="cross", mins=14, figs=FIGS,
  people=["lleurwg", "ffagan", "dyfan", "elfan", "medwy", "julius-and-aaron", "dyfrig", "illtud", "cadog", "gildas"],
  places=["caerleon", "caerwent", "llandaf", "llanilltud", "llancarfan", "stfagans", "llanbedr-mynydd"],
  events=["King Lleurwg sends to Rome", "Julius and Aaron die at Caerleon", "British bishops at Arles",
          "The Chi-Rho bowl of Caerwent", "The schools of Illtud and Cadog"],
  links=[("story-christianity.html", "The first Christians of Britain", "Cristnogion cyntaf Prydain"),
         ("story-lucius.html", "King Lleurwg and the letter to Rome", "Y Brenin Lleurwg a’r llythyr at Rufain"),
         ("story-first-church.html", "Among the first churches in the world", "Ymhlith eglwysi cyntaf y byd"),
         ("story-inscribed.html", "The inscribed stones of Wales", "Meini arysgrifedig Cymru"),
         ("place-llanbedr-mynydd.html", "St Peter’s, Llanbedr-ar-fynydd", "Eglwys Sant Pedr, Llanbedr-ar-fynydd"),
         ("library-liber-landavensis-2.html", "Read the Book of Llandaf on Lucius", "Darllen Llyfr Llandaf am Leurwg"),
         ("saints-morgannwg.html", "The saints of Morgannwg", "Seintiau Morgannwg"),
         ("saints-gwent.html", "The saints of Gwent", "Seintiau Gwent")],
  en="The first home of the faith: how south-east Wales became the cradle of Christianity in Britain",
  cy="Cartref cyntaf y ffydd: sut y daeth de-ddwyrain Cymru yn grud Cristnogaeth ym Mhrydain",
  sumEn="Where did the faith of Christ first make its home in Britain? In Gwent and Morgannwg: the envoys of King Lleurwg, the four teachers Ffagan, Dyfan, Elfan and Medwy, the martyrs of Caerleon, the Chi-Rho bowl of Caerwent, and the schools of Dyfrig, Illtud and Cadog. The case, witness by witness.",
  sumCy="Ble gwnaeth ffydd Crist ei chartref cyntaf ym Mhrydain? Yng Ngwent a Morgannwg: cenhadon y Brenin Lleurwg, y pedwar athro Ffagan, Dyfan, Elfan a Medwy, merthyron Caerllion, powlen Chi-Rho Caer-went, ac ysgolion Dyfrig, Illtud a Chadog. Yr achos, fesul tyst.",
  pEn=_EN, pCy=_CY)

_LL = "https://archive.org/details/liberlandavensi00reesgoog"
_IOLO = "https://archive.org/details/iolomanuscriptss00willuoft"

# ---------------------------------------------------------------- reading list
REFS = {
 "first-home": dict(items=[
   (_P, "W. J. Rees (ed. and trans.)", "The Liber Landavensis, Llyfr Teilo", "Llandovery, 1840",
    "The Book of Llandaf, with its chapter on the first state of the church of Llandaf, the Lives of Dyfrig and Teilo, and the charters. In the library of this site.",
    "Llyfr Llandaf, gyda’i bennod ar gyflwr cyntaf eglwys Llandaf, Bucheddau Dyfrig a Theilo, a’r siarteri. Yn llyfrgell y wefan hon.", _LL),
   (_P, "Taliesin Williams (ed.)", "Iolo Manuscripts", "Llandovery, 1848",
    "The Welsh lists of the saints and their churches, with English translations.",
    "Rhestrau Cymraeg y saint a’u heglwysi, gyda chyfieithiadau Saesneg.", _IOLO),
   (_P, "Gildas, trans. J. A. Giles", "On the Ruin of Britain, in Six Old English Chronicles", "London, 1848",
    "The oldest historian of the Britons, on the martyrs of the City of the Legions.",
    "Hanesydd hynaf y Brythoniaid, ar ferthyron Dinas y Llengoedd.", "https://archive.org/details/sixoldenglishchr00gileuoft"),
   (_P, "Giraldus Cambrensis, trans. Sir Richard Colt Hoare", "The Itinerary through Wales and the Description of Wales", "Everyman, 1908",
    "Gerald at Caerleon, and on the antiquity of the faith of the Welsh.",
    "Gerallt yng Nghaerllion, ac ar hynafiaeth ffydd y Cymry.", "https://archive.org/details/itinerarythroug00girauoft"),
   (_P, "S. Baring-Gould and John Fisher", "The Lives of the British Saints", "London, 1907–1913",
    "Ffagan, Dyfan, Elfan, Medwy, Dyfrig, Cadog and the martyrs of Caerleon.",
    "Ffagan, Dyfan, Elfan, Medwy, Dyfrig, Cadog a merthyron Caerllion.", "https://archive.org/details/livesofbritishsa02bariuoft"),
   (_P, "John Edward Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest, volume I", "London, 1911",
    "Chapter IV, on the beginnings of the church in Wales.",
    "Pennod IV, ar ddechreuadau’r eglwys yng Nghymru.", "https://archive.org/details/historyofwalesfr01lloyuoft"),
   (_P, "R. G. Collingwood, R. P. Wright and others", "The Roman Inscriptions of Britain, volume II", "Oxford, 1990–1995",
    "The Chi-Rho bowl of Caerwent (RIB II 2417.38) and the Gwent spoon (RIB II 2420.57), online.",
    "Powlen Chi-Rho Caer-went (RIB II 2417.38) a llwy Gwent (RIB II 2420.57), ar-lein.", "https://romaninscriptionsofbritain.org/"),
 ]),
}


# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)
def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("fh-rib-caerwent-bowl", "RIB II 2417.38", "RIB II 2417.38", "Pewter bowl with the Chi-Rho, Caerwent",
         "The Roman Inscriptions of Britain, II, 2417.38", "The Roman Inscriptions of Britain, II, 2417.38",
         "A pewter bowl with the Chi-Rho scratched on its base, found in 1906 in House VII N (Room 17) at Caerwent, with a second pewter vessel and pots of the mid-fourth century, sealed in a large jar under an inverted mortarium (Boon 1961–62); now in Newport Museum.",
         "Powlen biwter â’r Chi-Rho wedi’i chrafu ar ei gwaelod, a gafwyd yn 1906 yn Nhŷ VII N (Ystafell 17) yng Nghaer-went, gydag ail lestr piwter a photiau o ganol y bedwaredd ganrif, wedi’u selio mewn jar fawr dan forter â’i ben i waered (Boon 1961–62); bellach yn Amgueddfa Casnewydd.",
         "https://romaninscriptionsofbritain.org/inscriptions/2417.38"),
    _src("fh-rib-gwent-spoon", "RIB II 2420.57", "RIB II 2420.57", "Spoon with Alpha, Chi-Rho and Omega, Gwent",
         "The Roman Inscriptions of Britain, II, 2420.57", "The Roman Inscriptions of Britain, II, 2420.57",
         "A spoon engraved with the Alpha, the Chi-Rho and the Omega, found near Roman remains in Gwent before 1911; now in the National Museum, Cardiff.",
         "Llwy ag Alffa, Chi-Rho ac Omega wedi’u hysgythru arni, a gafwyd ger olion Rhufeinig yng Ngwent cyn 1911; bellach yn Amgueddfa Genedlaethol Caerdydd.",
         "https://romaninscriptionsofbritain.org/inscriptions/2420.57"),
    _src("fh-coflein-llanbad", "Coflein, NPRN 307634", "Coflein, NPRN 307634", "St Peter’s Church, Llanbad (Peterston-super-Montem)",
         "Coflein, the National Monuments Record of Wales, NPRN 307634", "Coflein, Cofnod Henebion Cenedlaethol Cymru, NPRN 307634",
         "The ruined church of St Peter, Llanbad: nave, chancel and south porch, about 22 metres east to west, the nave about 8.5 metres wide, rubble-built; in a churchyard enclosure about 56 by 30 metres; still in use in the eighteenth century, and the yard used for markets (J. Wiles, 2003).",
         "Adfail eglwys Sant Pedr, Llanbad: corff, cangell a phorth deheuol, tua 22 metr o’r dwyrain i’r gorllewin, y corff tua 8.5 metr o led, wedi’i godi o rwbel; mewn mynwent tua 56 wrth 30 metr; yn dal i’w defnyddio yn y ddeunawfed ganrif, a’r fynwent yn fan marchnad (J. Wiles, 2003).",
         "https://coflein.gov.uk/en/site/307634/"),
])
