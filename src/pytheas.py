# Did Pytheas call the Britons Celts? What Strabo really wrote (story-pytheas.html, /en/long-reads/pytheas,
# /cy/erthyglau/pytheas-a-r-brythoniaid: CY_NAMES in src/routes.py).
# Ifan asked, 20 November 2026, for a ten-minute-plus page on Patrick Sims-Williams, "'Celtic Britain' in Pre-Roman
# Archaeology, Reconsidered" (Oxford Journal of Archaeology 44.4, 2025, DOI 10.1111/ojoa.70002), showing how the claim
# that Pytheas called the Britons "Keltoi" is overstated. The coordinator added: give his post at Aberystwyth as plain
# context, keep the page about the evidence, not about motives, and present him fairly and respectfully.
#
# Checked 20 November 2026 (through the built-in browser on Ifan's PC, since the cloud cannot reach these sites):
#  - Strabo 2.1.18: Greek from Perseus (Meineke's Teubner text): "οὓς ἐκεῖνος μὲν ἔτι Κελτοὺς ὑπολαμβάνει, ἐγὼ δ᾽ οἶμαι
#    Βρεττανοὺς εἶναι"; and "οὗτος δὲ Πυθέᾳ πιστεύων κατὰ τὰ ἀρκτικώτερα τῆς Βρεττανικῆς τὴν οἴκησιν ταύτην τίθησι".
#    English from LacusCurtius (H. L. Jones, Loeb 1917): "whom Hipparchus assumes still to be Celts, though I think they
#    are Britons"; Jones has "farther south than Britain" where Meineke's Greek has "more northerly" (said on the page).
#  - Sims-Williams: the abstract and details from Crossref (the article is CC BY 4.0; Wiley and the Aberystwyth file
#    were behind a robot check, so the full text was NOT read: the page gives his case from his own summary only).
#    Aberystwyth profile: Emeritus Professor, Department of Welsh & Celtic Studies; FBA; Datblygiad yr Iaith Gymraeg.
#  - Christian Marx, arXiv 1412.3150 (Mathematics and Mechanics of Complex Systems 3, 2015): Hipparchus gave Celtica a
#    southern and a northern latitude and "did not distinguish between the Celtic and the Germanic coast" (after Dicks
#    1960, pp. 185, 188); the 6,300-stadia figure carries a 2° error (Dicks); Hipparchus put Britain north of the
#    19-hour parallel. Dicks is cited through Marx (not read here).
#  - Caesar BG 1.1 quoted in Latin; BG 5.12 and Tacitus, Agricola 11, told in my own words.
# House rules (EDITORIAL.md): the Welsh are never called Celts; "Celts" here only as the ancient word under discussion
# and in real titles. "I" voice; "AD" only before 1000; the one allowed line "Other historians may see it differently."

from pytheas_en import P as _EN
from pytheas_cy import P as _CY
from refs import P as _P, B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "pytheas": _f("Pythéas.jpg", "Rvalette", _SA3,
                  "Pytheas of Massalia, by Auguste Ottin, on the front of the Palais de la Bourse in Marseille",
                  "Pytheas o Massalia, gan Auguste Ottin, ar flaen y Palais de la Bourse yn Marseille", 1964, 3146),
    "strabo": _f("Strabo.jpg", "André Thévet, 1584", _PD,
                 "Strabo the geographer, as André Thévet pictured him in 1584",
                 "Strabo’r daearyddwr, fel y darluniodd André Thévet ef yn 1584", 1657, 2001),
    "manuscript": _f("Parisinus gr 1397 f.162 pytheas of massalia from Strabo 7.3.1.jpg", "Mellangoose", _SA4,
                     "“Pytheas of Massalia” in the oldest manuscript of Strabo’s Geography, Paris, BnF grec 1397",
                     "“Pytheas o Massalia” yn llawysgrif hynaf Daearyddiaeth Strabo, Paris, BnF grec 1397", 1449, 610),
    "marseille": _f("Vieux-Port de Marseille, France.jpg", "Clément Bardot", _SA4,
                    "The Old Port of Marseille, the Greek city of Massalia, from which Pytheas sailed",
                    "Hen Borthladd Marseille, dinas Roegaidd Massalia, yr hwyliodd Pytheas ohoni", 5873, 3818),
}
TOP = "Walls of Tre'r Ceiri, looking towards Nefyn.jpg"
TOP_CREDIT = ("Ellievking1", "CC BY-SA 4.0", _SA4[1],
              "The walls of Tre’r Ceiri on Llŷn, a town of the Britons in the age of Pytheas, looking towards Nefyn",
              "Muriau Tre’r Ceiri ar Lŷn, tref y Brythoniaid yn oes Pytheas, yn edrych tua Nefyn")

STORY = dict(id="pytheas", era="ancient", art="ship", mins=13, figs=FIGS,
  people=["edward-lhuyd", "simon-james", "john-collis", "william-betham", "r-w-morgan"],
  places=["trerceiri"],
  links=[("story-celts.html", "Britons, not Celts: how Edward Lhuyd gave us a new name", "Brythoniaid, nid Celtiaid: sut y cawsom enw newydd gan Edward Lhuyd"),
         ("story-first-britons.html", "Where the first Britons came from", "O ble y daeth y Brythoniaid cyntaf"),
         ("story-wales-against-rome.html", "Wales against Rome", "Cymru yn erbyn Rhufain"),
         ("person-simon-james.html", "Simon James and The Atlantic Celts (1999)", "Simon James a The Atlantic Celts (1999)"),
         ("person-john-collis.html", "John Collis and The Celts: Origins, Myths and Inventions (2003)", "John Collis a The Celts: Origins, Myths and Inventions (2003)"),
         ("person-william-betham.html", "Sir William Betham, who said the Cymry are not Celts (1834)", "Syr William Betham, a ddywedodd nad Celtiaid yw’r Cymry (1834)")],
  en="Did Pytheas call the Britons Celts? What Strabo really wrote",
  cy="A alwodd Pytheas y Brythoniaid yn Geltiaid? Beth a ysgrifennodd Strabo mewn gwirionedd",
  sumEn="A 2025 article says the explorer Pytheas called the Britons “Keltoi” about 320 BC. No surviving text has him say so. The one source is Strabo, who reports that Hipparchus assumed some far-northern people were Celts, and adds, “though I think they are Britons”. The Greek, read line by line.",
  sumCy="Dywed erthygl yn 2025 i’r fforiwr Pytheas alw’r Brythoniaid yn “Keltoi” tua 320 CC. Nid oes yr un testun sydd wedi goroesi yn dweud hynny. Yr unig ffynhonnell yw Strabo, sy’n adrodd i Hipparchus dybio mai Celtiaid oedd rhyw bobl bell yn y gogledd, ac yn ychwanegu, “ond credaf i mai Brythoniaid ydynt”. Y Roeg, linell wrth linell.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "pytheas": dict(items=[
   (_P, "Strabo", "Geography, book 2, chapter 1, section 18", "about AD 20; translated by H. L. Jones, Loeb Classical Library, 1917",
    "The one passage behind the claim, in English, on LacusCurtius.",
    "Yr un darn y tu ôl i’r honiad, yn Saesneg, ar LacusCurtius.",
    "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Strabo/2A1*.html"),
   (_P, "Strabo", "Geographica, book 2 (Greek text)", "edited by A. Meineke, Teubner, 1877; Perseus Digital Library",
    "The same passage in Strabo’s own Greek.",
    "Yr un darn yng Ngroeg Strabo ei hun.",
    "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0197:book=2:chapter=1:section=18"),
   (_P, "Julius Caesar", "The Gallic War (De Bello Gallico)", "about 50 BC; Latin text, The Latin Library",
    "Book 1 says who the Celtae were; book 5 describes the Britons.",
    "Mae llyfr 1 yn dweud pwy oedd y Celtae; mae llyfr 5 yn disgrifio’r Brythoniaid.",
    "https://www.thelatinlibrary.com/caesar/gall1.shtml"),
   (_W, "Patrick Sims-Williams", "‘Celtic Britain’ in Pre-Roman Archaeology, Reconsidered", "Oxford Journal of Archaeology 44.4 (2025), pp. 446–461",
    "The article that makes the claim. Free to read (CC BY 4.0).",
    "Yr erthygl sy’n gwneud yr honiad. Am ddim i’w darllen (CC BY 4.0).",
    "https://doi.org/10.1111/ojoa.70002"),
   (_W, "Christian Marx", "Analysis of the latitudinal data of Eratosthenes and Hipparchus", "Mathematics and Mechanics of Complex Systems 3 (2015), pp. 309–339",
    "Reads Hipparchus’s ‘Celts’ as the people of his northern Celtica. Free to read on arXiv.",
    "Mae’n darllen ‘Celtiaid’ Hipparchus fel pobl ei Geltica ogleddol. Am ddim i’w ddarllen ar arXiv.",
    "https://arxiv.org/abs/1412.3150"),
   (_B, "D. R. Dicks", "The Geographical Fragments of Hipparchus", "Athlone Press, 1960",
    "Hipparchus’s geography, gathered and explained.",
    "Daearyddiaeth Hipparchus, wedi’i chasglu a’i hesbonio."),
   (_B, "Barry Cunliffe", "The Extraordinary Voyage of Pytheas the Greek", "Allen Lane, 2001",
    "The voyage of Pytheas told in full.",
    "Mordaith Pytheas wedi’i hadrodd yn llawn."),
   (_B, "Simon James", "The Atlantic Celts: Ancient People or Modern Invention?", "British Museum Press, 1999",
    "No ancient writer called the Britons Celts.",
    "Ni alwodd yr un awdur hynafol y Brythoniaid yn Geltiaid."),
   (_B, "John Collis", "The Celts: Origins, Myths and Inventions", "Tempus, 2003",
    "How the name came to be given to the peoples of Britain and Ireland.",
    "Sut y daeth yr enw i gael ei roi ar bobloedd Prydain ac Iwerddon."),
 ]),
}

# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("pk-strabo", "Strabo, Geography 2.1.18", "Strabo, Daearyddiaeth 2.1.18",
         "Geography, book 2, chapter 1, section 18",
         "Strabo, about AD 20; translated by H. L. Jones, Loeb Classical Library, 1917; Greek text ed. A. Meineke (Perseus)",
         "Strabo, tua 20 OC; cyfieithiad H. L. Jones, Loeb Classical Library, 1917; testun Groeg gol. A. Meineke (Perseus)",
         "Hipparchus says the summer light and low winter sun are more marked among the people 6,300 stadia from Massalia, “whom Hipparchus assumes still to be Celts, though I think they are Britons” (Greek: οὓς ἐκεῖνος μὲν ἔτι Κελτοὺς ὑπολαμβάνει, ἐγὼ δ᾽ οἶμαι Βρεττανοὺς εἶναι). The next sentence, on where Hipparchus, trusting Pytheas, put a further inhabited country, reads “more northerly than Britain” in Meineke’s Greek and “farther south than Britain” in Jones’s translation.",
         "Dywed Hipparchus fod golau’r haf a haul isel y gaeaf yn amlycach ymysg y bobl 6,300 stadia o Massalia, “y mae Hipparchus yn dal i’w tybio’n Geltiaid, ond credaf i mai Brythoniaid ydynt” (Groeg: οὓς ἐκεῖνος μὲν ἔτι Κελτοὺς ὑπολαμβάνει, ἐγὼ δ᾽ οἶμαι Βρεττανοὺς εἶναι). Mae’r frawddeg nesaf, ar ble y gosododd Hipparchus, gan ymddiried yn Pytheas, wlad gyfannedd bellach, yn darllen “yn fwy gogleddol na Phrydain” yng Ngroeg Meineke ac “ymhellach i’r de na Phrydain” yng nghyfieithiad Jones.",
         url="https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Strabo/2A1*.html"),
    _src("pk-sims", "Sims-Williams, 2025", "Sims-Williams, 2025",
         "‘Celtic Britain’ in Pre-Roman Archaeology, Reconsidered",
         "Patrick Sims-Williams, Department of Welsh and Celtic Studies, Aberystwyth University; Oxford Journal of Archaeology 44.4 (2025), pp. 446–461; published online 22 August 2025",
         "Patrick Sims-Williams, Adran y Gymraeg ac Astudiaethau Celtaidd, Prifysgol Aberystwyth; Oxford Journal of Archaeology 44.4 (2025), tt. 446–461; ar-lein 22 Awst 2025",
         "Summary: archaeologists have avoided calling pre-Roman Britain ‘Celtic’ for forty years on the grounds that contemporaries never did; the author says this is incorrect, because Hipparchus quotes Pytheas (c. 320 BC) as having referred to Britons as ‘Keltoi’; Pytheas is the only writer before Caesar known to have travelled in Britain; it does not prove the Britons were wholly like Caesar’s Gauls.",
         "Crynodeb: mae archaeolegwyr wedi osgoi galw Prydain cyn y Rhufeiniaid yn ‘Geltaidd’ ers deugain mlynedd ar y sail na wnaeth eu cyfoeswyr hynny; dywed yr awdur fod hyn yn anghywir, am fod Hipparchus yn dyfynnu Pytheas (tua 320 CC) fel un a gyfeiriodd at y Brythoniaid fel ‘Keltoi’; Pytheas yw’r unig awdur cyn Cesar y gwyddys iddo deithio ym Mhrydain; nid yw’n profi bod y Brythoniaid yn gwbl debyg i Âliaid Cesar.",
         url="https://doi.org/10.1111/ojoa.70002"),
    _src("pk-aber", "Aberystwyth University", "Prifysgol Aberystwyth",
         "Patrick Sims-Williams: research profile",
         "Aberystwyth University research portal", "Porth ymchwil Prifysgol Aberystwyth",
         "Emeritus Professor, Department of Welsh & Celtic Studies; Fellow of the British Academy; director of the Academy’s project on the Development of the Welsh Language (Datblygiad yr Iaith Gymraeg); work on the early inscribed stones of Wales.",
         "Athro Emeritws, Adran y Gymraeg ac Astudiaethau Celtaidd; Cymrawd o’r Academi Brydeinig; cyfarwyddwr prosiect yr Academi ar Ddatblygiad yr Iaith Gymraeg; gwaith ar gerrig arysgrifedig cynnar Cymru.",
         url="https://research.aber.ac.uk/en/persons/patrick-sims-williams/"),
    _src("pk-marx", "Marx, 2015", "Marx, 2015",
         "Analysis of the latitudinal data of Eratosthenes and Hipparchus",
         "Christian Marx, Mathematics and Mechanics of Complex Systems 3 (2015), pp. 309–339; arXiv 1412.3150",
         "Christian Marx, Mathematics and Mechanics of Complex Systems 3 (2015), tt. 309–339; arXiv 1412.3150",
         "Hipparchus gave Celtica, a land of great extent from south to north, a southern and a northern latitude, and did not distinguish between the Celtic and the Germanic coast (after D. R. Dicks, The Geographical Fragments of Hipparchus, 1960, pp. 185, 188); the people 6,300 stadia from Massalia are those of his northern Celtica, as Strabo’s remark that Hipparchus took them to be “still Celts” shows; the 6,300 figure carries an error of about 2°; Hipparchus put Britain north of the 19-hour parallel.",
         "Rhoddodd Hipparchus i Geltica, gwlad fawr o’r de i’r gogledd, ledred deheuol ac un gogleddol, ac ni wahaniaethodd rhwng yr arfordir Celtaidd a’r arfordir Germanaidd (ar ôl D. R. Dicks, The Geographical Fragments of Hipparchus, 1960, tt. 185, 188); pobl ei Geltica ogleddol yw’r bobl 6,300 stadia o Massalia, fel y dengys sylw Strabo fod Hipparchus yn eu cymryd i fod “yn dal yn Geltiaid”; mae gwall o tua 2° yn y ffigur 6,300; gosododd Hipparchus Brydain i’r gogledd o linell y 19 awr.",
         url="https://arxiv.org/abs/1412.3150"),
    _src("pk-cunliffe", "Cunliffe, 2001", "Cunliffe, 2001",
         "The Extraordinary Voyage of Pytheas the Greek",
         "Barry Cunliffe (London: Allen Lane, 2001)", "Barry Cunliffe (Llundain: Allen Lane, 2001)",
         "Pytheas of Massalia sailed round Britain about 320 BC and wrote On the Ocean, now lost and known only from later writers; he measured the sun’s height to fix latitudes; the Greek name Prettanikē, the land of the Pretani, is taken to go back to him.",
         "Hwyliodd Pytheas o Massalia o amgylch Prydain tua 320 CC ac ysgrifennodd Am y Cefnfor, sydd bellach ar goll ac yn hysbys o awduron diweddarach yn unig; mesurodd uchder yr haul i bennu lledredau; credir bod yr enw Groeg Prettanikē, gwlad y Pretani, yn mynd yn ôl ato ef."),
    _src("pk-caesar", "Caesar, Gallic War 1.1 and 5.12", "Cesar, Rhyfel Gâl 1.1 a 5.12",
         "The Gallic War (De Bello Gallico), book 1, chapter 1, and book 5, chapter 12",
         "Julius Caesar, about 50 BC; Latin text, The Latin Library", "Iŵl Cesar, tua 50 CC; testun Lladin, The Latin Library",
         "1.1: Gaul is divided into three parts, of the Belgae, the Aquitani, and those called Celtae in their own language and Galli in Latin. 5.12: the inner part of Britain is held by those who by their own tradition were born in the island; the coast by people who crossed from the Belgae.",
         "1.1: mae Gâl wedi’i rhannu’n dair rhan, rhan y Belgae, yr Aquitani, a’r rhai a elwir yn Celtae yn eu hiaith eu hunain ac yn Galli yn Lladin. 5.12: mae rhan fewnol Prydain yn nwylo’r rhai a aned yn yr ynys yn ôl eu traddodiad eu hunain; yr arfordir yn nwylo pobl a groesodd o blith y Belgae.",
         url="https://www.thelatinlibrary.com/caesar/gall1.shtml", lang="la"),
    _src("pk-tacitus", "Tacitus, Agricola 11", "Tacitus, Agricola 11",
         "Agricola, chapter 11", "Tacitus, about AD 98; Latin text, The Latin Library",
         "Tacitus, tua 98 OC; testun Lladin, The Latin Library",
         "Who the first people of Britain were is not known; the Britons nearest Gaul are like the Gauls, and their language differs little; Tacitus calls them Britanni throughout.",
         "Nid yw’n hysbys pwy oedd pobl gyntaf Prydain; mae’r Brythoniaid agosaf at Âl yn debyg i’r Âliaid, ac nid yw eu hiaith yn wahanol iawn; Britanni yw enw Tacitus arnynt drwyddi draw.",
         url="https://www.thelatinlibrary.com/tacitus/tac.agri.shtml", lang="la"),
])
