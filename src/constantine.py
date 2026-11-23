# Constantine the Great, his mother Helena (Elen), and the Croes Naid (Ifan, 18 November 2026: "Constantine the Great
# and a page on his mother. Make it at least 5-minute read", then "I want a page on the Cross Naid ... and Edward first
# taking it and other important artifacts").
#
# This file holds: PEOPLE (two person pages; people2.py adds them), STORY (the long read story-croes-naid.html;
# features.py adds it), REFS (its reading list; build.py adds it), CITES (the sources beside the claims for all three
# pages and for the new sections on Llywelyn's and Dafydd's pages; cites.py adds them), TOP (the long read's picture)
# and SEE (person pages that link to one another; build.py shows them under the dates).
# The person pages' full text is in src/person_long_roman_b.py; the treasures Edward took are a section on the pages of
# Llywelyn ap Gruffudd and Dafydd ap Gruffudd (src/princes2.py).
#
# House rules (EDITORIAL.md): history and tradition kept apart and both told with pride; Welsh tradition in its own
# words; no Wikipedia. The cloud container could not open archive.org, the National Library or St George's Chapel on
# 18 November 2026, so the modern pages below were read through search results; the old texts are cited by book and
# chapter. Any sentence a source did not back was left out (for example the story that a priest called Neot brought the
# Croes Naid to Wales, which only blogs give).

from people2a import P as _P
from refs import P as _O, B as _B, W as _W
from refs2 import JBS, BARING, BARTRUM_EWGT, GILDAS  # noqa: F401  (GILDAS kept for the reading lists' house style)
from refs import NENNIUS, GEOFFREY, MABINOGION, JOHN_DAVIES, R_R_DAVIES_AGE


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    # ---------------------------------------------------------------- the old texts on Constantine and Helena
    _src("cn-eutropius", "Eutropius", "Eutropius",
         "Breviarium historiae Romanae, book X, chapters 1–2",
         "Eutropius, Abridgement of Roman History (about AD 369), translated by J. S. Watson (1853)",
         "Eutropius, Crynodeb o Hanes Rhufain (tua 369 OC), cyfieithiad J. S. Watson (1853)",
         "Constantius, a man of great mildness, died in Britain at York (Eboracum) in the thirteenth year of his reign, and was enrolled among the gods; Constantine, his son by a wife of humble birth, was made emperor in Britain, and succeeded his father as a most desirable ruler.",
         "Bu farw Constantius, gŵr tirion iawn, ym Mhrydain yn Efrog (Eboracum) yn y drydedd flwyddyn ar ddeg o’i deyrnasiad; gwnaed Cystennin, ei fab o wraig o dras ddi-nod, yn ymerawdwr ym Mhrydain, a dilynodd ei dad yn rheolwr dymunol iawn."),
    _src("cn-eusebius-vc", "Eusebius, Life of Constantine", "Eusebius, Buchedd Cystennin",
         "Life of Constantine, book I chapters 21–22 and 28–31, book III chapters 41–47",
         "Eusebius of Caesarea (about 339), translated by E. C. Richardson, Nicene and Post-Nicene Fathers, second series, vol. 1 (1890); New Advent",
         "Eusebius o Cesarea (tua 339), cyfieithiad E. C. Richardson, Nicene and Post-Nicene Fathers, ail gyfres, cyf. 1 (1890); New Advent",
         "I.21–22: Constantius died with his son beside him and the army at once proclaimed Constantine emperor. I.28–31: before the battle with Maxentius Constantine saw a cross of light in the sky with the words ‘by this conquer’, and had the sign made into a standard, the labarum. III.41–47: his mother Helena, though old, travelled to the Holy Land, built churches at the cave of the Nativity in Bethlehem and on the Mount of Olives, gave freely to the poor, the soldiers and prisoners, and died aged about eighty with her son beside her; he had made her Augusta and coins bore her image.",
         "I.21–22: bu farw Constantius â’i fab wrth ei ochr a chyhoeddodd y fyddin Gystennin yn ymerawdwr ar unwaith. I.28–31: cyn y frwydr â Maxentius gwelodd Cystennin groes o oleuni yn yr awyr gyda’r geiriau ‘trwy hwn gorchfyga’, a gwnaeth yr arwydd yn faner, y labarum. III.41–47: teithiodd ei fam Helena, er yn hen, i’r Wlad Sanctaidd, cododd eglwysi wrth ogof y Geni ym Methlehem ac ar Fynydd yr Olewydd, rhoddodd yn hael i’r tlodion, y milwyr a’r carcharorion, a bu farw tua phedwar ugain oed â’i mab wrth ei hochr; roedd ef wedi’i gwneud yn Augusta, a dygai darnau arian ei llun.",
         url="https://www.newadvent.org/fathers/25023.htm"),
    _src("cn-socrates", "Socrates, Church History", "Socrates, Hanes yr Eglwys",
         "Ecclesiastical History, book I, chapter 17",
         "Socrates Scholasticus (about 440), translated by A. C. Zenos, Nicene and Post-Nicene Fathers, second series, vol. 2 (1890); New Advent",
         "Socrates Scholasticus (tua 440), cyfieithiad A. C. Zenos, Nicene and Post-Nicene Fathers, ail gyfres, cyf. 2 (1890); New Advent",
         "Helena, going to Jerusalem, found the place of the tomb and three crosses in it; the true Cross was known when a sick woman was healed by its touch; she left part of it in a silver case at Jerusalem as a memorial and sent the other part to her son, and also sent him the nails; she built the church at the Holy Sepulchre and others at Bethlehem and on the Mount of Olives.",
         "Aeth Helena i Jerwsalem, a chafodd le’r bedd a thair croes ynddo; adnabuwyd y wir Groes pan iachawyd gwraig glaf trwy ei chyffwrdd; gadawodd ran ohoni mewn cas arian yn Jerwsalem yn goffadwriaeth ac anfon y rhan arall at ei mab, ac anfonodd yr hoelion ato hefyd; cododd yr eglwys wrth y Bedd Sanctaidd ac eraill ym Methlehem ac ar Fynydd yr Olewydd.",
         url="https://www.newadvent.org/fathers/26011.htm"),
    _src("cn-ambrose", "Ambrose, on Theodosius", "Ambrose, ar Theodosius",
         "De obitu Theodosii (Funeral oration for Theodosius), chapters 40–49",
         "Ambrose of Milan, 395; translated in R. J. Deferrari (ed.), Funeral Orations by Saint Gregory Nazianzen and Saint Ambrose (Fathers of the Church 22, 1953)",
         "Ambrose o Milan, 395; cyfieithiad yn R. J. Deferrari (gol.), Funeral Orations by Saint Gregory Nazianzen and Saint Ambrose (Fathers of the Church 22, 1953)",
         "The earliest telling of Helena’s finding of the Cross, in 395: she searched Golgotha, found three crosses, knew the Lord’s by the title set over it, and had the nails worked into a bridle and a diadem for her son; Ambrose praises her as a ‘good stable-maid’ who became an empress and sought the manger of the Lord.",
         "Yr hanes cynharaf am Helena’n cael y Groes, yn 395: chwiliodd Golgotha, cafodd dair croes, adnabu groes yr Arglwydd wrth y teitl uwch ei phen, a gwnaeth yr hoelion yn ffrwyn ac yn goron i’w mab; mae Ambrose yn ei chanmol fel ‘morwyn stabl dda’ a ddaeth yn ymerodres ac a geisiodd breseb yr Arglwydd."),
    _src("cn-catholic-helena", "Catholic Encyclopedia", "Catholic Encyclopedia",
         "St. Helena",
         "J. P. Kirsch, The Catholic Encyclopedia, vol. 7 (1910); New Advent",
         "J. P. Kirsch, The Catholic Encyclopedia, cyf. 7 (1910); New Advent",
         "Born about 248, probably at Drepanum in Bithynia, which Constantine renamed Helenopolis in her honour; wife of Constantius Chlorus, who put her aside in 292 to marry Theodora; mother of Constantine, who named her Augusta; she journeyed to Palestine after 324, built churches at Bethlehem and on the Mount of Olives, and died about 330; her porphyry sarcophagus is in the Vatican Museum.",
         "Ganed tua 248, yn Drepanum ym Mithynia yn ôl pob tebyg, a ailenwyd gan Gystennin yn Helenopolis er anrhydedd iddi; gwraig Constantius Chlorus, a’i rhoddodd heibio yn 292 i briodi Theodora; mam Cystennin, a’i henwodd yn Augusta; teithiodd i Balesteina wedi 324, cododd eglwysi ym Methlehem ac ar Fynydd yr Olewydd, a bu farw tua 330; mae ei harch borffyri yn Amgueddfa’r Fatican.",
         url="https://www.newadvent.org/cathen/07202b.htm"),
    _src("cn-catholic-constantine", "Catholic Encyclopedia", "Catholic Encyclopedia",
         "Constantine the Great",
         "C. Herbermann and G. Grupp, The Catholic Encyclopedia, vol. 4 (1908); New Advent",
         "C. Herbermann a G. Grupp, The Catholic Encyclopedia, cyf. 4 (1908); New Advent",
         "Born at Naissus in Upper Moesia, son of Constantius Chlorus and Helena; proclaimed emperor by the army at York in 306 on his father’s death; defeated Maxentius at the Milvian Bridge on 28 October 312 after the vision of the cross; with Licinius granted freedom of worship to the Christians at Milan in 313; sole emperor from 324; called the Council of Nicaea in 325; dedicated Constantinople in 330; baptised shortly before his death near Nicomedia on 22 May 337.",
         "Ganed yn Naissus ym Moesia Uchaf, mab Constantius Chlorus a Helena; cyhoeddwyd yn ymerawdwr gan y fyddin yn Efrog yn 306 wedi marw ei dad; trechodd Maxentius wrth Bont Milvius ar 28 Hydref 312 wedi gweledigaeth y groes; gyda Licinius rhoddodd ryddid addoli i’r Cristnogion ym Milan yn 313; unig ymerawdwr o 324; galwodd Gyngor Nicaea yn 325; cysegrodd Gaergystennin yn 330; bedyddiwyd ychydig cyn ei farw ger Nicomedia ar 22 Mai 337.",
         url="https://www.newadvent.org/cathen/04295c.htm"),
    # ---------------------------------------------------------------- the Welsh and British telling
    _src("cn-hb25", "Historia Brittonum", "Historia Brittonum",
         "Historia Brittonum (Nennius), chapter 25",
         "Historia Brittonum, about 829, translated by J. A. Giles (1848); Fordham Medieval Sourcebook",
         "Historia Brittonum, tua 829, cyfieithiad J. A. Giles (1848); Fordham Medieval Sourcebook",
         "Constantius, the father of Constantine the Great, came to Britain and died here; his tomb, as the inscription shows, is still to be seen near Cair Segont (Caernarfon); he sowed three seeds, of gold, silver and brass, in the pavement of that city, that no poor person might ever be found in it.",
         "Daeth Constantius, tad Cystennin Fawr, i Brydain a bu farw yma; mae ei fedd, fel y dengys yr arysgrif, i’w weld o hyd ger Caer Segeint (Caernarfon); heuodd dri had, o aur, arian a phres, ym mhalmant y ddinas honno, fel na cheid neb tlawd ynddi byth.",
         url="https://sourcebooks.web.fordham.edu/basis/nennius-full.asp"),
    _src("cn-geoffrey", "Geoffrey of Monmouth", "Sieffre o Fynwy",
         "Histories of the Kings of Britain, book V, chapters 6–8",
         "Geoffrey of Monmouth (about 1136), translated by Sebastian Evans (Everyman’s Library); Internet Archive",
         "Sieffre o Fynwy (tua 1136), cyfieithiad Sebastian Evans (Everyman’s Library); Internet Archive",
         "Coel, duke of Colchester, became king of Britain; Constantius, sent by the Senate, made peace with him and on Coel’s death married his only daughter Helen, whose beauty surpassed all the maidens of the land and who was skilled in music and the liberal arts; their son Constantine became king of Britain at his father’s death at York, and went to Rome to free it from Maxentius, taking with him Helen’s three uncles, Ioelinus, Trahern and Marius.",
         "Daeth Coel, dug Colchester, yn frenin Prydain; gwnaeth Constantius, a anfonwyd gan y Senedd, heddwch ag ef ac ar farw Coel priododd ei unig ferch Elen, a ragorai mewn prydferthwch ar holl forynion y wlad ac a oedd yn hyddysg mewn cerddoriaeth a’r celfyddydau breiniol; daeth eu mab Cystennin yn frenin Prydain pan fu farw ei dad yn Efrog, ac aeth i Rufain i’w rhyddhau rhag Maxentius, gan fynd â thri ewythr Elen gydag ef, Ioelinus, Trahern a Marius.",
         url="https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt"),
    _src("cn-huntingdon", "Henry of Huntingdon", "Henry o Huntingdon",
         "Historia Anglorum, book I, chapter 37",
         "Henry of Huntingdon (about 1129–1154), edited and translated by Diana Greenway (Oxford Medieval Texts, 1996)",
         "Henry o Huntingdon (tua 1129–1154), golygiad a chyfieithiad Diana Greenway (Oxford Medieval Texts, 1996)",
         "Before Geoffrey, Henry already told that Constantius married Helena, daughter of Coel, king of Britain, the builder of Colchester, and that their son Constantine was the flower of Britain, born of a British mother.",
         "Cyn Sieffre, adroddodd Henry eisoes i Constantius briodi Helena, merch Coel, brenin Prydain, adeiladydd Colchester, ac mai eu mab Cystennin oedd blodeuyn Prydain, wedi’i eni o fam Frythonig."),
    _src("cn-wcd", "A Welsh Classical Dictionary", "A Welsh Classical Dictionary",
         "A Welsh Classical Dictionary: Custennin Fawr; Elen, mother of Constantine; Elen Luyddog",
         "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, National Library of Wales, 1993",
         "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, Llyfrgell Genedlaethol Cymru, 1993",
         "Welsh writers called the emperor Custennin Fawr and his mother Elen; in later Welsh tradition the mother of Constantine and Elen Luyddog, the wife of Macsen, were often taken for one woman, and the old Welsh tract of the mightiest kings already gives Macsen and Elen a son called Custennin.",
         "Galwai awduron Cymraeg yr ymerawdwr yn Gustennin Fawr a’i fam yn Elen; yn nhraddodiad diweddarach Cymru cymerwyd mam Cystennin ac Elen Luyddog, gwraig Macsen, yn aml yn un wraig, ac mae’r hen dract am y brenhinoedd cadarnaf eisoes yn rhoi i Facsen ac Elen fab o’r enw Custennin.",
         url="https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"),
    _src("cn-flores-1283", "Flores Historiarum", "Flores Historiarum",
         "Flores Historiarum, the year 1283",
         "Flores Historiarum, edited by H. R. Luard (Rolls Series, 1890), vol. III",
         "Flores Historiarum, golygiad H. R. Luard (Rolls Series, 1890), cyf. III",
         "At Caernarfon in 1283 the body of Maximus, prince, father of the noble emperor Constantine, was found, and at the king’s command was laid with honour in the church.",
         "Yng Nghaernarfon yn 1283 cafwyd corff Maximus, tywysog, tad yr ymerawdwr bonheddig Cystennin, ac ar orchymyn y brenin fe’i gosodwyd yn anrhydeddus yn yr eglwys."),
    _src("cn-coflein-llanelen", "Coflein", "Coflein",
         "Llanelen, Llanrhidian, Gower",
         "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
         "Comisiwn Brenhinol Henebion Cymru, Coflein",
         "The early church site of Llan-Elen in north Gower, excavated between 1973 and 1985; its saint is taken to be Elen.",
         "Safle eglwys gynnar Llan-Elen yng ngogledd Gŵyr, a gloddiwyd rhwng 1973 a 1985; cymerir mai Elen yw ei santes.",
         url="https://coflein.gov.uk/en/site/305611"),
    _src("cn-genuki-llanellen", "GENUKI", "GENUKI",
         "Llanellen, Monmouthshire",
         "GENUKI: UK and Ireland Genealogy",
         "GENUKI: Achyddiaeth y DU ac Iwerddon",
         "The parish church of Llanellen, south of Abergavenny, is dedicated to St Helen.",
         "Mae eglwys plwyf Llanelen, i’r de o’r Fenni, wedi’i chysegru i Santes Helen.",
         url="https://www.genuki.org.uk/big/wal/MON/Llanellen"),
    # ---------------------------------------------------------------- the Croes Naid and Edward's spoils
    _src("cn-stgeorge-spoils", "St George’s Chapel Archives", "Archifau Capel San Siôr",
         "Spoils of war: the Cross Gneth",
         "College of St George, Windsor Castle, archives and chapter library",
         "Coleg San Siôr, Castell Windsor, yr archifau a llyfrgell y cabidwl",
         "The Cross Gneth, a relic believed to be a piece of the True Cross, had belonged to the native Prince of North Wales and was part of the spoils given over to Edward I at the close of the campaign against Llywelyn and the Welsh in 1283; Edward III gave it to his new college at Windsor, where it became the chapel’s chief relic and the focus of pilgrimage and devotion for over two hundred years, until Edward VI’s commissioners took it in 1552; its final fate is unknown.",
         "Roedd y Groes Naid, crair y credid ei bod yn ddarn o’r Wir Groes, wedi perthyn i Dywysog brodorol Gogledd Cymru ac roedd yn rhan o’r ysbail a roddwyd i Edward I ar ddiwedd yr ymgyrch yn erbyn Llywelyn a’r Cymry yn 1283; rhoddodd Edward III hi i’w goleg newydd yn Windsor, lle daeth yn brif grair y capel ac yn ganolbwynt pererindod a defosiwn am dros ddau gan mlynedd, nes i gomisiynwyr Edward VI ei chymryd yn 1552; ni wyddys beth fu ei thynged yn y diwedd.",
         url="https://www.stgeorges-windsor.org/spoils-of-war-the-cross-gneth/"),
    _src("cn-stgeorge-boss", "St George’s Chapel Archives", "Archifau Capel San Siôr",
         "Image of the month: the Cross Gneth",
         "College of St George, Windsor Castle, archives and chapter library",
         "Coleg San Siôr, Castell Windsor, yr archifau a llyfrgell y cabidwl",
         "A carved roof boss in the South Quire Aisle of St George’s Chapel shows King Edward IV and Bishop Richard Beauchamp kneeling before the Cross Gneth; the offerings of the pilgrims who came to pray before it were a great part of the chapel’s income.",
         "Mae bos to cerfiedig yn Eil Ddeheuol y Côr yng Nghapel San Siôr yn dangos y Brenin Edward IV a’r Esgob Richard Beauchamp yn penlinio o flaen y Groes Naid; roedd offrymau’r pererinion a ddôi i weddïo o’i blaen yn rhan fawr o incwm y capel.",
         url="https://www.stgeorges-windsor.org/image_of_the_month/the-cross-gneth/"),
    _src("cn-friends-1943", "Friends of St George’s, 1943", "Cyfeillion San Siôr, 1943",
         "The Cross Gneth, in the Report of the Society of the Friends of St George’s, vol. I (1943)",
         "The Society of the Friends of St George’s and the Descendants of the Knights of the Garter, Windsor",
         "Cymdeithas Cyfeillion San Siôr a Disgynyddion Marchogion y Gardys, Windsor",
         "A letter of Edward I dated 25 June 1283 at Rhuddlan records that the cross was delivered to him at Aberconwy and names seven Welshmen who brought it, who were granted privileges for themselves and their heirs; it was kept in the Tower until 1352, when Edward III gave it to Windsor; the Wardrobe accounts of Edward III pay for its repair.",
         "Mae llythyr gan Edward I dyddiedig 25 Mehefin 1283 yn Rhuddlan yn cofnodi i’r groes gael ei rhoi iddo yn Aberconwy ac yn enwi saith Cymro a’i dygodd, a gafodd freintiau iddynt eu hunain a’u hetifeddion; fe’i cadwyd yn y Tŵr hyd 1352, pan roddodd Edward III hi i Windsor; mae cyfrifon y Wardrob dan Edward III yn talu am ei thrwsio.",
         url="https://www.stgeorges-windsor.org/wp-content/uploads/2019/02/FR-Vol-1_1943.pdf"),
    _src("cn-and", "Anglo-Norman Dictionary", "Anglo-Norman Dictionary",
         "Word of the Month: the Croes Naid",
         "Anglo-Norman Dictionary, Aberystwyth University",
         "Anglo-Norman Dictionary, Prifysgol Aberystwyth",
         "The English records write the name of the cross as crois Neit or Neyth; the Welsh name is better given as Naid than Nawdd; the accounts of Richard de Grymesby pay for repairs to the cross in 1351–53, and the expression lived on in Welsh long after the cross was gone.",
         "Mae cofnodion Lloegr yn ysgrifennu enw’r groes fel crois Neit neu Neyth; gwell rhoi’r enw Cymraeg fel Naid na Nawdd; mae cyfrifon Richard de Grymesby yn talu am drwsio’r groes yn 1351–53, a pharhaodd yr ymadrodd yn y Gymraeg ymhell wedi i’r groes fynd.",
         url="https://anglo-norman.net/word-of-the-month-the-croes-naid/"),
    _src("cn-davies-ou", "R. R. Davies, Edward I and Wales", "R. R. Davies, Edward I and Wales",
         "Edward I and Wales",
         "R. R. Davies, in Edward I and Wales, ed. T. Herbert and G. E. Jones (University of Wales Press, 1988); The Open University, OpenLearn",
         "R. R. Davies, yn Edward I and Wales, gol. T. Herbert a G. E. Jones (Gwasg Prifysgol Cymru, 1988); Y Brifysgol Agored, OpenLearn",
         "Edward took into his hands the symbols of the independence of the princes of Wales: Llywelyn’s coronet, the matrix of his seal, the jewel or crown of Arthur and, above all, the Croes Naid, the piece of the True Cross that was the most cherished relic in Wales; the coronet was presented at the shrine of St Edward at Westminster.",
         "Cymerodd Edward i’w ddwylo symbolau annibyniaeth tywysogion Cymru: talaith Llywelyn, matrics ei sêl, tlws neu goron Arthur ac, yn anad dim, y Groes Naid, y darn o’r Wir Groes a oedd yn grair mwyaf annwyl Cymru; cyflwynwyd y dalaith wrth greirfa Sant Edward yn Westminster.",
         url="https://www.open.edu/openlearn/pluginfile.php/59855/mod_oucontent/oucontent/369/6a0adbe5/2e0db876/edwardiandwales.pdf"),
    _src("cn-jbs", "J. Beverley Smith", "J. Beverley Smith",
         "Llywelyn ap Gruffudd, Prince of Wales",
         "J. Beverley Smith (University of Wales Press, 1998)",
         "J. Beverley Smith (Gwasg Prifysgol Cymru, 1998)",
         "The surrender of the Croes Naid and the princes’ regalia in 1283; the matrices of the seals of Llywelyn, of Eleanor and of Dafydd melted down to make a chalice, which Edward gave to his abbey of Vale Royal; the chronicler William Rishanger’s account that the cross was brought to the king by Dafydd’s clerk.",
         "Ildio’r Groes Naid a regalia’r tywysogion yn 1283; toddi matricsau seliau Llywelyn, Elinor a Dafydd i wneud cwpan cymun, a roddodd Edward i’w abaty yn Vale Royal; hanes y croniclydd William Rishanger mai clerc Dafydd a ddaeth â’r groes at y brenin."),
])


# ---------------------------------------------------------------- the people (people2.py adds PEOPLE)
PEOPLE = [
 _P("constantine-the-great", "roman", "c. 272–337", "Constantine the Great", "Cystennin Fawr", "Emperor proclaimed in Britain", "Ymerawdwr a gyhoeddwyd ym Mhrydain", "", "rulers",
    "Proclaimed emperor at York in 306, he became the first Christian emperor of Rome and founded Constantinople. Welsh tradition made his mother Elen a daughter of Britain and linked his line with Caernarfon.",
    "Fe’i cyhoeddwyd yn ymerawdwr yn Efrog yn 306, a daeth yn ymerawdwr Cristnogol cyntaf Rhufain ac yn sylfaenydd Caergystennin. Gwnaeth traddodiad Cymru ei fam Elen yn ferch i Brydain a chysylltu ei linach â Chaernarfon.",
    ["Constantine was proclaimed emperor by the army of Britain at York in 306. He went on to rule the whole Roman world, gave the Christians freedom of worship and built Constantinople.",
     "Welsh tradition counts him as a son of Britain: Geoffrey of Monmouth made his mother Elen the daughter of King Coel, and Caernarfon remembered his father’s tomb."],
    ["Cyhoeddwyd Cystennin yn ymerawdwr gan fyddin Prydain yn Efrog yn 306. Aeth ymlaen i reoli’r holl fyd Rhufeinig, rhoddodd ryddid addoli i’r Cristnogion a chododd Gaergystennin.",
     "Mae traddodiad Cymru’n ei gyfrif yn fab i Brydain: gwnaeth Sieffre o Fynwy ei fam Elen yn ferch i’r Brenin Coel, a chofiai Caernarfon fedd ei dad."]),
 _P("helena", "roman", "c. 248–c. 329", "Saint Helena", "Santes Elen", "Empress who found the Cross", "Ymerodres a gafodd y Groes", "", "faith",
    "Mother of Constantine the Great, empress and pilgrim. The early Church told how she found the Cross of Christ in Jerusalem, and Welsh tradition knows her as Elen, a daughter of Britain.",
    "Mam Cystennin Fawr, ymerodres a phererin. Adroddai’r Eglwys fore sut y cafodd hi Groes Crist yn Jerwsalem, ac mae traddodiad Cymru’n ei hadnabod fel Elen, merch i Brydain.",
    ["Helena was the mother of Constantine the Great. In her old age she travelled to the Holy Land and built churches at Bethlehem and on the Mount of Olives.",
     "The Church remembers her as the finder of the Cross, and in Britain and Wales she became Elen, daughter of King Coel."],
    ["Helena oedd mam Cystennin Fawr. Yn ei henaint teithiodd i’r Wlad Sanctaidd a chodi eglwysi ym Methlehem ac ar Fynydd yr Olewydd.",
     "Mae’r Eglwys yn ei chofio fel yr un a gafodd y Groes, ac ym Mhrydain a Chymru daeth yn Elen, merch y Brenin Coel."]),
]

# Person pages that link to one another (build.py, under the dates on each page)
SEE = {
    "constantine-the-great": ["helena", "macsen-wledig", "elen-luyddog", "coel-hen"],
    "helena": ["constantine-the-great", "elen-luyddog", "macsen-wledig", "coel-hen"],
    "macsen-wledig": ["constantine-the-great", "helena"],
    "elen-luyddog": ["helena", "constantine-the-great"],
    "coel-hen": ["helena", "constantine-the-great"],
    "rowland-jones": ["william-owen-pughe", "theophilus-evans", "edward-lhuyd"],   # src/rowlandjones.py
    "william-owen-pughe": ["rowland-jones"],
    "theophilus-evans": ["rowland-jones"],
    "joe-calzaghe": ["lauren-price", "nathan-cleverly", "enzo-maccarinelli", "johnny-owen", "freddie-welsh"],   # src/person_long_boxers.py
    "johnny-owen": ["howard-winstone", "colin-jones", "robbie-regan", "joe-calzaghe", "jimmy-wilde"],
    "lauren-price": ["joe-calzaghe", "nathan-cleverly", "colin-jones", "johnny-owen", "howard-winstone"],
    "freddie-welsh": ["jim-driscoll", "jimmy-wilde", "nathan-cleverly", "enzo-maccarinelli", "tommy-farr"],   # src/person_long_boxers_b.py
    "jim-driscoll": ["freddie-welsh", "steve-robinson", "jimmy-wilde", "tommy-farr", "howard-winstone"],
    "jimmy-wilde": ["jim-driscoll", "freddie-welsh", "robbie-regan", "tommy-farr", "howard-winstone"],
    "tommy-farr": ["jimmy-wilde", "jim-driscoll", "howard-winstone", "johnny-owen"],
    "howard-winstone": ["johnny-owen", "colin-jones", "steve-robinson", "jimmy-wilde", "joe-calzaghe"],
    "colin-jones": ["howard-winstone", "johnny-owen", "enzo-maccarinelli", "steve-robinson", "joe-calzaghe"],   # src/person_long_boxers_c.py, _d.py
    "steve-robinson": ["robbie-regan", "howard-winstone", "jim-driscoll", "colin-jones", "joe-calzaghe"],
    "robbie-regan": ["nathan-cleverly", "steve-robinson", "johnny-owen", "jimmy-wilde", "joe-calzaghe"],
    "enzo-maccarinelli": ["joe-calzaghe", "nathan-cleverly", "colin-jones", "freddie-welsh", "steve-robinson"],
    "nathan-cleverly": ["joe-calzaghe", "robbie-regan", "enzo-maccarinelli", "freddie-welsh", "lauren-price"],
}
# The long read that each person page points to (build.py, in the same line)
SEE_STORY = {
    "helena": "croes-naid", "llywelyn-ap-gruffudd": "croes-naid", "dafydd-ap-gruffudd": "croes-naid",
    "rowland-jones": "celts",
}


# ---------------------------------------------------------------- the long read: the Croes Naid
TOP = "Conwy Castle, water view1.jpg"
TOP_CREDIT = ("Andrew Woodvine", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
              "Conwy, where the abbey of Aberconwy stood: here the Croes Naid was handed to Edward I in 1283, and his castle rose on the abbey’s ground",
              "Conwy, lle safai abaty Aberconwy: yma y rhoddwyd y Groes Naid i Edward I yn 1283, a chododd ei gastell ar dir yr abaty")

_EN = [
    "For the princes of Gwynedd, one treasure stood above all the rest. It was a cross of gold, set with jewels, and inside it was kept a piece of wood believed to be from the Cross on which Christ died. The Welsh called it Y Groes Naid. When the last war of the princes was lost, it was handed to Edward I, and it spent the next three centuries as the most precious relic of the kings of England.[[cite:cn-davies-ou,cn-stgeorge-spoils]]",
    "|| What | A reliquary cross holding a piece of the True Cross",
    "|| Welsh name | Y Groes Naid; the English records wrote it Neith, Neyth or Gneth",
    "|| Kept by | The princes of Gwynedd, the house of Aberffraw",
    "|| Taken | 1283, handed to Edward I at Aberconwy",
    "|| Later home | The Tower of London, then St George’s Chapel, Windsor, from about 1352",
    "|| Last seen | 1552, taken by the commissioners of Edward VI",
    "## The wood of the Cross",
    "Every relic of the True Cross in medieval Europe was traced back to one woman: Helena, the mother of Constantine the Great, whom Wales knew as Elen. In 395 Saint Ambrose of Milan told how she searched Golgotha and found the Cross, and the historian Socrates wrote that she left part of it in a silver case at Jerusalem and sent the rest to her son.[[cite:cn-ambrose,cn-socrates]] From Jerusalem and Constantinople small pieces went out across Christendom, and kings and churches treasured them above gold.",
    "How the piece that became the Croes Naid first came to Wales, no record of the princes’ time tells. What the records do show is that by the thirteenth century it belonged to the princes of Gwynedd, and that it was the most cherished relic in Wales.[[cite:cn-davies-ou,cn-stgeorge-spoils]] To the Welsh it was the cross of Elen’s finding, kept by their own princes in their own land.",
    "## Cross of destiny",
    "Its name has been read in two ways. The English clerks wrote it crois Neit or Neyth. Welsh writers have heard in it naid, a word of fate and fortune, so that it was the cross of destiny, or nawdd, protection, the cross of sanctuary. The Anglo-Norman Dictionary, at Aberystwyth, judges that the spelling of the records fits Naid better than Nawdd.[[cite:cn-and]]",
    "Whichever it meant, the cross stood for the rule of the princes. It was carried by them and kept by them, and to hold it was to hold the blessing that went with Gwynedd’s crown.",
    "## The fall of the princes",
    "On 11 December 1282 Llywelyn ap Gruffudd, the last prince of independent Wales, was killed near Cilmeri. His brother Dafydd took up the title Prince of Wales and fought on from the mountains of Eryri. Through the first months of 1283 Edward’s armies closed in; Dolwyddelan fell in January, and in June Dafydd was taken on the Bera above Aber.",
    "That year the Croes Naid passed into Edward’s hands. A letter of the king, dated 25 June 1283 at Rhuddlan, records that it was delivered to him at Aberconwy, the abbey where the princes of Gwynedd were buried, and names seven Welshmen who brought it. They and their heirs were granted privileges for it.[[cite:cn-friends-1943,cn-stgeorge-spoils]] The chronicler William Rishanger says that it was brought to the king by Dafydd’s own clerk.[[cite:cn-jbs]]",
    "## The spoils of Gwynedd",
    "The cross was not the only treasure Edward took. With it went the other signs of the princes’ rule: Llywelyn’s coronet, the matrix of his seal, and the jewel that the Welsh called the crown of Arthur. The coronet Edward presented at the shrine of Saint Edward the Confessor at Westminster, as an offering of victory.[[cite:cn-davies-ou]] The seal matrices of Llywelyn, of his wife Eleanor and of Dafydd were melted down, and the silver was made into a chalice which the king gave to his abbey of Vale Royal in Cheshire.[[cite:cn-jbs]]",
    "Even the princes themselves were not spared. Llywelyn’s head was sent to London and set over the Tower, and Dafydd’s head was set beside it in 1283. Edward knew what these things meant to the Welsh, and he meant to carry the crown, the seal and the cross of Wales away with him. The story is told on the pages of the two brothers, Llywelyn ap Gruffudd and Dafydd ap Gruffudd.",
    "## A Welsh relic in English hands",
    "Edward kept the Croes Naid as his own. It went with the king and was kept among the treasures of the crown in the Tower of London.[[cite:cn-friends-1943]] In about 1352 his grandson, Edward III, who had founded the Order of the Garter, gave it to his new College of Saint George at Windsor Castle.[[cite:cn-stgeorge-spoils,cn-friends-1943]]",
    "At Windsor the cross of the Welsh princes became the chief relic of the chapel. Pilgrims came in a constant stream to pray before it, and their offerings were a great part of the chapel’s income for more than two hundred years. Richard de Grymesby was paid to repair it in 1351 to 1353.[[cite:cn-stgeorge-spoils,cn-stgeorge-boss,cn-and]]",
    "## Carved in stone at Windsor",
    "The cross can still be seen at Windsor, carved in stone. In the south aisle of the choir of St George’s Chapel a roof boss shows King Edward IV and Richard Beauchamp, bishop of Salisbury, kneeling in prayer before the Croes Naid. The chapel holds a second picture of it in the nave.[[cite:cn-stgeorge-boss]]",
    "## Lost in 1552",
    "In 1552, in the reign of Edward VI, royal commissioners came to Windsor and took away the chapel’s relics and treasures. The Croes Naid went with them, and after that no record speaks of it. Much of the gold and silver taken that year was weighed and melted down for coin in the Tower. What became of the cross itself, and of the wood inside it, is not known.[[cite:cn-stgeorge-spoils]]",
    "## What the Croes Naid means",
    "For a thousand years the Cross that Elen found was honoured across the Christian world, and for a time a piece of it was the treasure of the princes of Wales. Its story ties together the mother of Constantine, the princes of Gwynedd at Aberconwy and the last stand of Llywelyn and Dafydd. The words lived on in Welsh long after the cross was gone.[[cite:cn-and]] When people in Wales ask for the return of the treasures of the princes, it is the Croes Naid they name first.",
]

_CY = [
    "I dywysogion Gwynedd, roedd un trysor uwchlaw’r lleill i gyd. Croes o aur oedd hi, wedi’i gosod â gemau, a thu mewn iddi cedwid darn o bren y credid ei fod o’r Groes y bu Crist farw arni. Y Groes Naid oedd ei henw gan y Cymry. Pan gollwyd rhyfel olaf y tywysogion, fe’i rhoddwyd i Edward I, a bu am y tair canrif nesaf yn grair gwerthfawrocaf brenhinoedd Lloegr.[[cite:cn-davies-ou,cn-stgeorge-spoils]]",
    "|| Beth | Croes-greirfa yn dal darn o’r Wir Groes",
    "|| Enw Cymraeg | Y Groes Naid; ysgrifennai cofnodion Lloegr Neith, Neyth neu Gneth",
    "|| Ceidwaid | Tywysogion Gwynedd, tŷ Aberffraw",
    "|| Cymerwyd | 1283, fe’i rhoddwyd i Edward I yn Aberconwy",
    "|| Cartref wedyn | Tŵr Llundain, yna Capel San Siôr, Windsor, o tua 1352",
    "|| Gwelwyd ddiwethaf | 1552, cymerwyd gan gomisiynwyr Edward VI",
    "## Pren y Groes",
    "Olrheiniwyd pob crair o’r Wir Groes yn Ewrop yr Oesoedd Canol yn ôl at un wraig: Helena, mam Cystennin Fawr, a adwaenai Cymru fel Elen. Yn 395 adroddodd Sant Ambrose o Milan sut y chwiliodd hi Golgotha a chael y Groes, ac ysgrifennodd yr hanesydd Socrates iddi adael rhan ohoni mewn cas arian yn Jerwsalem ac anfon y gweddill at ei mab.[[cite:cn-ambrose,cn-socrates]] O Jerwsalem a Chaergystennin aeth darnau bach allan ar draws y byd Cristnogol, a thrysorai brenhinoedd ac eglwysi hwy’n fwy nag aur.",
    "Sut y daeth y darn a ddaeth yn Groes Naid i Gymru gyntaf, nid yw unrhyw gofnod o oes y tywysogion yn dweud. Yr hyn a ddengys y cofnodion yw ei bod erbyn y drydedd ganrif ar ddeg yn eiddo i dywysogion Gwynedd, a’i bod yn grair mwyaf annwyl Cymru.[[cite:cn-davies-ou,cn-stgeorge-spoils]] I’r Cymry, croes darganfyddiad Elen oedd hi, yn cael ei chadw gan eu tywysogion eu hunain yn eu gwlad eu hunain.",
    "## Croes y dynged",
    "Darllenwyd ei henw mewn dwy ffordd. Ysgrifennai clercod Lloegr crois Neit neu Neyth. Clywodd awduron Cymraeg ynddo naid, gair am dynged a ffawd, fel mai croes y dynged oedd hi, neu nawdd, croes y noddfa. Barn yr Anglo-Norman Dictionary, yn Aberystwyth, yw bod sillafiad y cofnodion yn gweddu’n well i Naid nag i Nawdd.[[cite:cn-and]]",
    "Beth bynnag oedd ei ystyr, safai’r groes dros reolaeth y tywysogion. Hwy a’i cariai a hwy a’i cadwai, a dal y groes oedd dal y fendith a âi gyda choron Gwynedd.",
    "## Cwymp y tywysogion",
    "Ar 11 Rhagfyr 1282 lladdwyd Llywelyn ap Gruffudd, tywysog olaf Cymru annibynnol, ger Cilmeri. Cymerodd ei frawd Dafydd y teitl Tywysog Cymru ac ymladd ymlaen o fynyddoedd Eryri. Drwy fisoedd cyntaf 1283 caeodd byddinoedd Edward amdano; syrthiodd Dolwyddelan ym mis Ionawr, ac ym mis Mehefin daliwyd Dafydd ar y Bera uwchben Aber.",
    "Y flwyddyn honno aeth y Groes Naid i ddwylo Edward. Mae llythyr gan y brenin, dyddiedig 25 Mehefin 1283 yn Rhuddlan, yn cofnodi iddi gael ei rhoi iddo yn Aberconwy, yr abaty lle claddwyd tywysogion Gwynedd, ac yn enwi saith Cymro a’i dygodd. Cawsant hwy a’u hetifeddion freintiau amdani.[[cite:cn-friends-1943,cn-stgeorge-spoils]] Dywed y croniclydd William Rishanger mai clerc Dafydd ei hun a ddaeth â hi at y brenin.[[cite:cn-jbs]]",
    "## Ysbail Gwynedd",
    "Nid y groes oedd yr unig drysor a gymerodd Edward. Gyda hi aeth arwyddion eraill rheolaeth y tywysogion: talaith Llywelyn, matrics ei sêl, a’r tlws a alwai’r Cymry yn goron Arthur. Cyflwynodd Edward y dalaith wrth greirfa Sant Edward y Cyffeswr yn Westminster, yn offrwm buddugoliaeth.[[cite:cn-davies-ou]] Toddwyd matricsau seliau Llywelyn, ei wraig Elinor a Dafydd, a gwnaed yr arian yn gwpan cymun a roddodd y brenin i’w abaty yn Vale Royal yn swydd Gaer.[[cite:cn-jbs]]",
    "Nid arbedwyd hyd yn oed y tywysogion eu hunain. Anfonwyd pen Llywelyn i Lundain a’i osod uwchben y Tŵr, a gosodwyd pen Dafydd wrth ei ochr yn 1283. Gwyddai Edward beth oedd y pethau hyn i’r Cymry, a mynnai gludo coron, sêl a chroes Cymru ymaith gydag ef. Adroddir yr hanes ar dudalennau’r ddau frawd, Llywelyn ap Gruffudd a Dafydd ap Gruffudd.",
    "## Crair Cymreig mewn dwylo Seisnig",
    "Cadwodd Edward y Groes Naid yn eiddo iddo’i hun. Âi gyda’r brenin, ac fe’i cadwyd ymhlith trysorau’r goron yn Nhŵr Llundain.[[cite:cn-friends-1943]] Tua 1352 rhoddodd ei ŵyr, Edward III, a sefydlodd Urdd y Gardys, hi i’w Goleg San Siôr newydd yng Nghastell Windsor.[[cite:cn-stgeorge-spoils,cn-friends-1943]]",
    "Yn Windsor daeth croes tywysogion Cymru yn brif grair y capel. Deuai pererinion yn ffrwd gyson i weddïo o’i blaen, ac roedd eu hoffrymau’n rhan fawr o incwm y capel am fwy na dau gan mlynedd. Talwyd i Richard de Grymesby i’w thrwsio yn 1351 i 1353.[[cite:cn-stgeorge-spoils,cn-stgeorge-boss,cn-and]]",
    "## Wedi’i cherfio mewn carreg yn Windsor",
    "Gellir gweld y groes yn Windsor o hyd, wedi’i cherfio mewn carreg. Yn eil ddeheuol côr Capel San Siôr mae bos to yn dangos y Brenin Edward IV a Richard Beauchamp, esgob Caersallog, yn penlinio mewn gweddi o flaen y Groes Naid. Mae gan y capel ail lun ohoni yng nghorff yr eglwys.[[cite:cn-stgeorge-boss]]",
    "## Ar goll yn 1552",
    "Yn 1552, yn nheyrnasiad Edward VI, daeth comisiynwyr y brenin i Windsor a chymryd creiriau a thrysorau’r capel. Aeth y Groes Naid gyda hwy, ac wedi hynny nid oes cofnod yn sôn amdani. Pwyswyd llawer o aur ac arian y flwyddyn honno a’i doddi’n arian bath yn y Tŵr. Ni wyddys beth fu tynged y groes ei hun, na’r pren oedd ynddi.[[cite:cn-stgeorge-spoils]]",
    "## Ystyr y Groes Naid",
    "Am fil o flynyddoedd anrhydeddwyd y Groes a gafodd Elen ar draws y byd Cristnogol, ac am gyfnod roedd darn ohoni’n drysor i dywysogion Cymru. Mae ei hanes yn clymu ynghyd fam Cystennin, tywysogion Gwynedd yn Aberconwy a safiad olaf Llywelyn a Dafydd. Bu’r geiriau fyw yn y Gymraeg ymhell wedi i’r groes fynd.[[cite:cn-and]] Pan fydd pobl yng Nghymru’n gofyn am gael trysorau’r tywysogion yn ôl, y Groes Naid a enwant gyntaf.",
]

STORY = dict(id="croes-naid", era="medieval", art="castle", mins=6,
  people=["llywelyn-ap-gruffudd", "dafydd-ap-gruffudd", "helena", "constantine-the-great"],
  places=[],
  events=["Death at Cilmeri", "Dafydd fights on", "Edward’s ring of iron"],
  links=[("person-helena.html", "Saint Helena, Elen, who found the Cross", "Santes Elen, a gafodd y Groes"),
         ("person-constantine-the-great.html", "Constantine the Great", "Cystennin Fawr"),
         ("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd, our Last Leader", "Llywelyn ap Gruffudd, ein Llyw Olaf"),
         ("person-dafydd-ap-gruffudd.html", "Dafydd ap Gruffudd, the last prince", "Dafydd ap Gruffudd, y tywysog olaf"),
         ("era-medieval.html", "The Age of Princes", "Oes y Tywysogion")],
  en="The Croes Naid: the cross of the princes of Wales",
  cy="Y Groes Naid: croes tywysogion Cymru",
  sumEn="A piece of the True Cross, set in gold and jewels, was the greatest treasure of the princes of Gwynedd. In 1283, as the last war of the princes ended, it was handed to Edward I at Aberconwy, and Llywelyn’s coronet and the crown of Arthur went with it. It became the chief relic of St George’s Chapel at Windsor, and was lost in 1552.",
  sumCy="Darn o’r Wir Groes, wedi’i osod mewn aur a gemau, oedd trysor mwyaf tywysogion Gwynedd. Yn 1283, wrth i ryfel olaf y tywysogion ddod i ben, fe’i rhoddwyd i Edward I yn Aberconwy, ac aeth talaith Llywelyn a choron Arthur gyda hi. Daeth yn brif grair Capel San Siôr yn Windsor, ac fe’i collwyd yn 1552.",
  pEn=_EN, pCy=_CY)

REFS = {
 "croes-naid": dict(dwb=["llywelyn-ap-gruffudd", "dafydd-ap-gruffudd"], items=[
   (_O, "J. G. Edwards (ed.)", "Calendar of Ancient Correspondence concerning Wales", "University of Wales Press, 1935",
    "The letters of the princes and of Edward’s officials in the years of the conquest.",
    "Llythyrau’r tywysogion a swyddogion Edward ym mlynyddoedd y goresgyniad."),
   JBS, R_R_DAVIES_AGE,
   (_B, "T. Herbert and G. E. Jones (eds.)", "Edward I and Wales", "University of Wales Press, 1988",
    "Essays and documents on the conquest, including R. R. Davies on Edward and the symbols of the princes.",
    "Ysgrifau a dogfennau ar y goresgyniad, gan gynnwys R. R. Davies ar Edward a symbolau’r tywysogion.",
    "https://www.open.edu/openlearn/pluginfile.php/59855/mod_oucontent/oucontent/369/6a0adbe5/2e0db876/edwardiandwales.pdf"),
   (_W, "College of St George, Windsor", "Spoils of war: the Cross Gneth", "stgeorges-windsor.org",
    "The chapel archives on the cross at Windsor, its pilgrims and its loss in 1552.",
    "Archifau’r capel ar y groes yn Windsor, ei phererinion a’i cholli yn 1552.",
    "https://www.stgeorges-windsor.org/spoils-of-war-the-cross-gneth/"),
   (_W, "Anglo-Norman Dictionary", "Word of the Month: the Croes Naid", "anglo-norman.net",
    "What the old records call the cross, and what its name means.", "Beth y geilw’r hen gofnodion y groes, a beth yw ystyr ei henw.",
    "https://anglo-norman.net/word-of-the-month-the-croes-naid/"),
   JOHN_DAVIES,
 ]),
}

# Reading lists for the two person pages (person_long_roman_b.py uses them)
EUSEBIUS = (_O, "Eusebius of Caesarea", "Life of Constantine", "translated by Averil Cameron and Stuart G. Hall, Clarendon Press, 1999",
            "Written by the bishop who knew Constantine, soon after his death; the main source for Helena’s pilgrimage.",
            "Wedi’i ysgrifennu gan yr esgob a adwaenai Gystennin, yn fuan wedi ei farw; y brif ffynhonnell am bererindod Helena.")
DRIJVERS = (_B, "Jan Willem Drijvers", "Helena Augusta: The Mother of Constantine the Great and the Legend of Her Finding of the True Cross", "Brill, 1992",
            "The standard study of Helena’s life and of how the story of the Cross grew.",
            "Yr astudiaeth safonol o fywyd Helena a sut y tyfodd hanes y Groes.")
BARNES = (_B, "Timothy D. Barnes", "Constantine and Eusebius", "Harvard University Press, 1981",
          "The life and reign of Constantine, from York to Constantinople.", "Bywyd a theyrnasiad Cystennin, o Efrog i Gaergystennin.")
REFS_CONSTANTINE = [EUSEBIUS, NENNIUS, GEOFFREY, BARNES, BARTRUM_EWGT, JOHN_DAVIES]
REFS_HELENA = [EUSEBIUS, GEOFFREY, MABINOGION, DRIJVERS, BARING, JOHN_DAVIES]
