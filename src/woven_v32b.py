"""Woven 10-minute pages, night run v32b (31 December 2026): the event pages Cadwaladr, The Annals of Wales,
The Red Book of Hergest and The Alleluia victory, each told as one story in date order, English and Cymraeg line for line.
New sources read for this run: Bede, Ecclesiastical History, book I chapters 17, 18, 19 and 21 (CCEL); Cadw listed building
14998, the Alleluia Monument near Mold. Reused (already on the site): the Annales Cambriae (Fordham), the Dictionary of
Welsh Biography (Cadwallon, Hopcyn ap Tomas, the Vaughans of Hergest, Ab Ithel, Lady Charlotte Guest), Phillimore 1888,
Gough-Cooper 2012, Dumville 2002, Lloyd's History of Wales, the Cardiff Welsh prose manuscripts catalogue (Jesus 111),
Jesus College's Red Book page, Constantius's Life of Germanus (Vortigern Studies), Geoffrey of Monmouth (Evans), Pennant,
H. T. Evans, the Hansard flag answer of 1959.
Pictures in the text: FIGS below (Commons files already in src/photo_files.json); FIGS_BY_PAGE says which page each serves."""


def _c(key, short, t, by, note, url):
    return key, dict(short=short, t=t, by=by, note=note, url=url)


_BEDE_BY = ("Bede, Ecclesiastical History of England, trans. A. M. Sellar (1907), Christian Classics Ethereal Library",
            "Beda, Ecclesiastical History of England, cyf. A. M. Sellar (1907), Christian Classics Ethereal Library")

CITES = dict([
    _c("v32b7-bede-1-17", ("Bede, book I, ch. 17", "Beda, llyfr I, pen. 17"),
       "Ecclesiastical History, book I, chapter 17 (AD 429)", _BEDE_BY,
       ("The Pelagian heresy, brought in by Agricola, son of the Pelagian bishop Severianus, troubled the faith of the Britons, who asked the bishops of Gaul for help; a great synod chose Germanus of Auxerre and Lupus of Troyes; halfway across a storm arose, Germanus, woken, called on Christ and sprinkled water in the name of the Trinity, and the sea was calmed; the bishops preached in churches, streets and fields; at the debate before a great crowd, with wives and children, who acted as judges, the Pelagians spoke first, the bishops answered from Scripture, and the heretics could not reply and confessed their errors.",
        "Blinodd heresi Pelagius, a ddygwyd i mewn gan Agricola, mab yr esgob Pelagaidd Severianus, ffydd y Brythoniaid, a ofynnodd i esgobion Gâl am gymorth; dewisodd synod fawr Armon o Auxerre a Lupus o Troyes; hanner ffordd drosodd cododd storm, a galwodd Garmon, wedi’i ddeffro, ar Grist a thaenellu dŵr yn enw’r Drindod, a thawelodd y môr; pregethodd yr esgobion mewn eglwysi, strydoedd a chaeau; yn y ddadl gerbron tyrfa fawr, gyda gwragedd a phlant, a fu’n farnwyr, siaradodd y Pelagiaid yn gyntaf, atebodd yr esgobion o’r Ysgrythur, ac ni allai’r hereticiaid ateb a chyffesasant eu cyfeiliornadau."),
       "https://ccel.org/ccel/bede/history.v.i.xvi.html"),
    _c("v32b7-bede-1-18", ("Bede, book I, ch. 18", "Beda, llyfr I, pen. 18"),
       "Ecclesiastical History, book I, chapter 18 (AD 429)", _BEDE_BY,
       ("A tribune’s blind ten-year-old daughter is healed when Germanus presses his casket of relics to her eyes; the bishops visit the tomb of St Alban, where Germanus places relics of the Apostles and other martyrs and takes away a handful of dust from the place where the martyr’s blood was shed; many are converted that day.",
        "Iacheir merch ddall deng mlwydd oed i dribiwn pan wasga Garmon ei greirfa at ei llygaid; ymwela’r esgobion â bedd Sant Alban, lle gesyd Garmon greiriau’r Apostolion a merthyron eraill a chymryd llond llaw o bridd o’r fan lle tywalltwyd gwaed y merthyr; troir llawer y diwrnod hwnnw."),
       "https://ccel.org/ccel/bede/history.v.i.xvii.html"),
    _c("v32b7-bede-1-19", ("Bede, book I, ch. 19", "Beda, llyfr I, pen. 19"),
       "Ecclesiastical History, book I, chapter 19 (AD 429)", _BEDE_BY,
       ("Germanus bruised his foot in a fall; a fire broke out in a cottage next to the one where he lay, but ‘the place in which he lay appeared untouched, amid the general conflagration’; he was so perfectly restored that when the day came he set out on his journey with good courage.",
        "Cleisiodd Garmon ei droed wrth syrthio; torrodd tân allan mewn bwthyn wrth ymyl yr un lle gorweddai, ond arhosodd y fan lle gorweddai heb ei gyffwrdd yng nghanol y tân; adferwyd ef mor llwyr nes iddo gychwyn ar ei daith yn llawn hyder."),
       "https://ccel.org/ccel/bede/history.v.i.xviii.html"),
    _c("v32b7-bede-1-21", ("Bede, book I, ch. 21", "Beda, llyfr I, pen. 21"),
       "Ecclesiastical History, book I, chapter 21 (AD 447)", _BEDE_BY,
       ("When the Pelagian heresy sprang up again, Germanus returned with Severus, ‘a man of singular sanctity’, a disciple of Lupus and bishop of the Treveri (Trier); Elafius, ‘a chief of that region’, brought his son, the sinews of whose knee were wasted and shrunk; Germanus touched the knee, ‘the withered limb regained its vigour’, and the youth was restored whole to his father; the heretics were sent to the continent, and ‘the faith in those parts continued long after pure and untainted’.",
        "Pan gododd heresi Pelagius eto, dychwelodd Garmon gyda Severus, gŵr o sancteiddrwydd neilltuol, disgybl i Lupus ac esgob Trier; dygodd Elafius, un o brif wŷr y fro honno, ei fab, a gewynnau ei ben-glin wedi crebachu; cyffyrddodd Garmon â’r pen-glin, adenillodd yr aelod gwyw ei nerth, a rhoddwyd y llanc yn ôl yn gyfan i’w dad; anfonwyd yr hereticiaid i’r cyfandir, a pharhaodd y ffydd yn y parthau hynny’n bur am hir wedyn."),
       "https://ccel.org/ccel/bede/history.v.i.xx.html"),
    _c("v32b7-cadw-alleluia", ("Cadw, listed building 14998", "Cadw, adeilad rhestredig 14998"),
       "Alleluia Monument, Gwernaffield with Pantmwyn (listed building 14998, grade II)", ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
       ("On the brow of a hill in a field south of the Mold–Gwernaffield road, about 250 metres south-east of Rhual; erected in 1736 by Nehemiah Griffiths of Rhual to commemorate the victory held to have been won nearby; a stone obelisk on a square stone plinth with a repaired rubble base; on the north side of the base a Latin inscription with the initials NG and the date MDCCXXXVI; remains of iron cramps in the faces of the upper part; repaired in the 20th century; designated 6 December 1962, listed as a prominent 18th-century landmark and for its associations with Rhual and the Griffiths family.",
        "Ar ael bryn mewn cae i’r de o ffordd yr Wyddgrug–Gwernaffield, tua 250 metr i’r de-ddwyrain o’r Rhual; codwyd yn 1736 gan Nehemiah Griffiths o’r Rhual i goffáu’r fuddugoliaeth a enillwyd gerllaw; obelisg carreg ar blinth carreg sgwâr; ar ochr ogleddol y sylfaen arysgrif Ladin gyda’r llythrennau NG a’r dyddiad MDCCXXXVI; olion clampiau haearn yn y rhan uchaf; atgyweiriwyd yn yr 20fed ganrif; dynodwyd 6 Rhagfyr 1962 fel tirnod amlwg o’r 18fed ganrif ac am ei gysylltiad â’r Rhual a theulu Griffiths."),
       "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=14998"),
])

_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/")
_BY4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
FIGS = {
    "v32b-catamanus": ("Catamanus Stone, in Llangadwaladr church. November 2018.jpg", "Richard Keatinge", *_SA4,
                  "The stone of King Cadfan, Cadwaladr’s grandfather, CATAMANUS REX SAPIENTISIMUS, in the church at Llangadwaladr, Môn",
                  "Carreg y Brenin Cadfan, taid Cadwaladr, CATAMANUS REX SAPIENTISIMUS, yn yr eglwys yn Llangadwaladr, Môn", 1280, 622),
    "v32b-harley": ("Urbgen, from Harley MS 3859 f. 188v.png", "Unknown medieval scribe", *_PD,
                    "A line of the Old Welsh pedigrees that follow the Annals of Wales in Harley MS 3859, naming Urbgen, Urien",
                    "Llinell o’r hen achau Cymraeg sy’n dilyn Blwyddnodau Cymru yn llawysgrif Harley 3859, yn enwi Urbgen, Urien", 815, 272),
    "v32b-hergest": ("Hergest Court, near Kington, Herefordshire. - geograph.org.uk - 3818403.jpg", "Peter Evans", *_SA2,
                     "Hergest Court near Kington, home of the Vaughans, where the Red Book was kept and took its name",
                     "Llys Hergest ger Ceintun, cartref y Fychaniaid, lle cadwyd y Llyfr Coch ac y cafodd ei enw", 1280, 772),
    "v32b-culhwch": ("Jesus-College-MS-111 00179 90r.jpg", "Hywel Fychan ap Hywel Goch and other scribes; Jesus College, Oxford, and the Bodleian Libraries", *_BY4,
                     "A leaf of the Red Book of Hergest (Jesus College MS 111), from which Lady Charlotte Guest’s Mabinogion was taken",
                     "Dalen o Lyfr Coch Hergest (llawysgrif 111 Coleg Iesu), y tynnwyd Mabinogion y Fonesig Charlotte Guest ohono", 620, 1000),
    "v32b-llanfechain": ("Church of St. Garmon, Llanfechain - geograph.org.uk - 5227276.jpg", "Jonathan Thacker", *_SA2,
                         "The church of Saint Garmon at Llanfechain, once Llanarmon ym Mechain, one of his churches in Powys",
                         "Eglwys Sant Garmon yn Llanfechain, gynt Llanarmon ym Mechain, un o’i eglwysi ym Mhowys", 710, 1000),
    "v32b-harmon": ("St. Garmon's Church, St. Harmon, Powys - geograph.org.uk - 4917079.jpg", "Peter Evans", *_SA2,
                    "St Garmon’s Church, St Harmon, Radnorshire, which carries the saint’s name",
                    "Eglwys Sant Garmon, St Harmon, Sir Faesyfed, sy’n dwyn enw’r sant", 1280, 960),
}
FIGS_BY_PAGE = {
    "Cadwaladr": ["v32b-catamanus"],
    "The Annals of Wales": ["v32b-harley"],
    "The Red Book of Hergest": ["v32b-hergest", "v32b-culhwch"],
    "The Alleluia victory": ["v32b-llanfechain", "v32b-harmon"],
}

WOVEN = {}

WOVEN["event:Cadwaladr"] = dict(
    en=[   'In 682, the Annals of Wales record, there was ‘a great plague in Britain, in which Cadwaladr son of Cadwallon dies’. He was king of Gwynedd, and the poets made him the last '
    'crowned king of the Britons, the one who would come again to lead his people to victory.[[cite:sa-ac,g29-dwb-cadwaladr,g29-usk-1401]]',
    '|| When | Died 682',
    '|| Where | Gwynedd; his church is Llangadwaladr on Môn',
    '|| Name | Cadwaladr Fendigaid, ‘the Blessed’',
    '## The House of Cadfan',
    'Cadwaladr was born into the royal house of Gwynedd, whose court stood at Aberffraw on Môn. His family church was Eglwys Ael, where the kings of Gwynedd founded a royal '
    'monastery about 615, and it stayed in the hands of the crown until 1920. In it stands the stone of his grandfather, CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM, '
    '‘King Cadfan, the wisest and most renowned of all kings’.[[cite:g29-nct-llangadwaladr,g29-lbs-cadwaladr]] His father was Cadwallon ap Cadfan, who followed Cadfan as king '
    'about 625. The Dictionary of Welsh Biography tells how Edwin of Deira pushed along the coast of north Wales and took Anglesey, so that Cadwallon was driven into exile with a '
    'faithful band of followers, and how in 631 he narrowly escaped capture on Ynys Seiriol, Priestholm. The next year the tide turned. With the help of Penda of Mercia, '
    'Cadwallon invaded Deira, and on 12 October he beat and slew Edwin at the battle of Hatfield near Doncaster, which Welsh tradition calls Meigen. The victory put Northumbria '
    'at his feet, and it was so great that the hour had come, in the Dictionary’s words, to restore the rule of the Britons over the whole island.[[cite:ps-cadwallon]]',
    'The Annals of Wales keep the same years in their own short lines. They record the besieging of King Cadwallon in the island of Glannauc, then the battle of Meigen, in which '
    'Edwin was killed with his two sons and Cadwallon was the victor, and then the battle of Cantscaul, in which Cadwallon fell.[[cite:sa-ac]] The History of the Britons tells '
    'the same end: Oswald slew Catgublaun, king of Guenedot, in the battle of Catscaul.[[cite:g29-hb-urien]] So the boy Cadwaladr lost his father when Gwynedd stood at the height '
    'of its power, and the hope that his father had raised, that the Britons might rule the island again, passed to him with his name. Few kings of the Britons were born into a '
    'house with so proud a memory: a grandfather called the wisest of all kings on his own gravestone, and a father who had carried the war to the gates of '
    'Northumbria.[[cite:g29-lbs-cadwaladr,ps-cadwallon]]',
    '!! v32b-catamanus',
    '## The Years of Waiting',
    'Cadwaladr came to his crown late, and the years before it were years of great deeds by the Britons. J. E. Lloyd explains that after his father Cadwallon fell, Gwynedd was '
    'ruled by Cadafael son of Cynfedw, while Cadwaladr, still young, had to wait. In those years Penda of Mercia was the chief power in southern Britain, and, so far as can be '
    'judged, he had the support of the Cymry at every turn.[[cite:b3a-lloyd-winwaed]] In 655 the Welsh leaders marched with Penda on Bernicia. Oswy was shut up in the fortress of '
    'Iudeu, near the Firth of Forth, and forced to give up the treasures of his royal hoard, ‘the rich spoils of many a victory over the Britons’, which Penda shared out. ‘The '
    'delight of the Cymry at recovering their ancient possessions,’ Lloyd wrote, ‘made memorable for years to come the Restoration of Iudeu’, Atbret Iudeu, the old word atbret '
    'being the edfryd of modern Cymraeg.[[cite:b3a-lloyd-winwaed]] The Annals of Wales mark the turns of those years in their own few words: in 644 ‘the battle of Cogfry in which '
    'Oswald king of the Northmen and Eawa king of the Mercians fell’, so that the king who had slain Cadwallon fell in his turn, and in 656 ‘the slaughter of Campus Gaius’, the '
    'field where Penda himself was killed.[[cite:sa-ac,b3a-lloyd-winwaed]] It was out of that age of pride and loss that Cadwaladr’s reign began, with Gwynedd still standing and '
    'the crown about to return to the house of Cadfan.',
    '## King and Saint',
    'He came into his own in Gwynedd after Cadafael, whose rule ended, by Lloyd’s account, after the battle of Winwaed, fought as Penda’s army came home in 655. The History of the Britons, gathered in Gwynedd '
    'about 829, names him Catgualart, who was king among the Britons after his father in the time of the great mortality.[[cite:g29-hb-urien,g29-dwb-cadwaladr,b3a-lloyd-winwaed,sd13c7-lloyd-hb]] The Welsh Annals '
    'set that plague, and his death in it, under 682.[[cite:sa-ac]] J. E. Lloyd judged that the plague which took him was the great '
    'pestilence of 664.[[cite:g29-dwb-cadwaladr]] P. C. Bartrum notes that the History of the Britons is the first to name him, reigning among the Britons after his father when '
    'the pestilence came. In Lloyd’s words none of his own deeds is written down, yet the poets of later ages counted his name one to conjure with, and in days of national '
    'trouble foretold his return to lead the Cymry to victory.[[cite:g64-wcd-cadwaladr]]',
    'In Welsh memory he is Cadwaladr Fendigaid, Cadwaladr the Blessed, patron saint of churches in Môn, Denbighshire and Monmouthshire: Llangadwaladr on Môn, Llangadwaladr in '
    'Denbighshire, and Bishton in Gwent, which was once called Llangadwaladr too. A Triad counts him one of the three Blessed Sovereigns, for the shelter he gave to the faithful '
    'who fled from the Saxons.[[cite:g29-dwb-cadwaladr,g29-lbs-cadwaladr]] The pedigrees call him Bendigaid, Bonedd y Saint counts him a saint, his feast is on 12 November, and '
    'another triad makes him one of the three Gold-Fettered Men of the Island of Britain.[[cite:g64-wcd-cadwaladr]] Brut y Tywysogion, the Chronicle of the Princes, opens with '
    'the great mortality of 681, and in that year, it says, ‘Cadwalader the Blessed, son of Cadwallon, son of Cadvan, king of the Britons, died at Rome, on the twelfth day of '
    'May’.[[cite:g29-dwb-cadwaladr,g29-brut-681]]',
    'By the church’s own tradition Cadwaladr spent the close of his life as a monk at Eglwys Ael, and Llangadwaladr claims him as patron and founder.[[cite:g64-wcd-cadwaladr]] '
    'The National Churches Trust tells the story: Cadwaladr retired to Eglwys Ael as a monk, and when he died his body was brought back there, and the church, once Eglwys Ael, '
    'was renamed Llangadwaladr in his honour. Its east window, almost the only medieval stained glass on Anglesey, shows him at its centre.[[cite:g29-nct-llangadwaladr]] So the '
    'king who came late to his crown came to rest at last beside the stone of his grandfather, in the church of his own house, and gave it the name it carries still.',
    '!! annal',
    '## The Angel and Rome',
    'Geoffrey of Monmouth made him the last of the British kings. He writes that after famine and plague Cadwaladr sailed to King Alan in Brittany. When he made ready a fleet to '
    'win Britain back, the voice of an angel forbade him: God had willed that the Britons should not reign in Britain again until the time that Merlin had foretold to Arthur, and '
    'the island would be theirs once more when his relics were brought home from Rome.[[cite:g29-geoffrey-cadwaladr]] So he went to Rome, where Pope Sergius received him, and '
    'there he died.[[cite:g29-geoffrey-cadwaladr,g29-brut-681]] Before he went, Geoffrey adds, he sent his son Ivor and his nephew Ini to rule over the remnant of the Britons, '
    'and the angel’s words carried a promise as well as a parting: the people of the Britons should again possess the island by the merit of their faith when the appointed time '
    'should come. Among Merlin’s prophecies in the same book stands the line ‘Cadwallader shall call unto Conan’, and ‘Cambria shall be filled with '
    'gladness’.[[cite:e14b7-geoffrey-dragons]]',
    '## The Red Dragon',
    'The red dragon that later bore Cadwaladr’s name is older than him in the old histories. The History of the Britons tells how Vortigern tried to build a fortress in Eryri, '
    'where the walls fell each night, until a boy without a father, Ambrosius, Emrys, showed his wise men a pool beneath the hill. In it lay two vases and a folded tent, and in '
    'the tent two serpents, one white and one red. The pool, the boy said, was the emblem of this world and the tent of Vortigern’s kingdom; the red serpent was his dragon, and '
    'the white the dragon of the people who had seized many provinces of Britain, and the boy foretold that in the end the red would drive the white away and its people would '
    'rise.[[cite:g29-hb-urien]] Welsh tradition places that hill at Dinas Emrys, above Beddgelert, where the Museum keeps pottery from the hillfort’s early medieval '
    'life.[[cite:hf-amgueddfa-emrys]]',
    '!! land-dinas-emrys',
    'Geoffrey of Monmouth told the same story at greater length. In his book the two dragons came out of the drained pool and fought, breathing fire; the white drove the red to '
    'the edge of the lake, but the red fell on the white again and forced it back. Merlin said that the white dragon betokened the Saxons and ‘the Red signifieth the race of '
    'Britain’, and he foretold that ‘they that were born in the land be restored unto their own’. When Uther was made king he had two dragons wrought in gold, gave one to the '
    'church at Winchester and kept the other to carry in his wars, and from that day he was called Uther Pendragon, for so the Britons named a dragon’s '
    'head.[[cite:e14b7-geoffrey-dragons]] So by the twelfth century the red dragon stood in the histories for the Britons themselves, and the last king of the Britons, who was to '
    'return and win back the island, became the king of the red dragon. By the seventh century, the BBC’s history of the flag says, the dragon was already known as the red dragon '
    'of Cadwaladr.[[cite:g15-bbc-flagwar]]',
    '## The One Who Will Return',
    'In Armes Prydein, the Prophecy of Britain, the great poem of about 930 in the Book of Taliesin, Cynan and Cadwaladr lead the Cymry and their allies to drive the English out '
    'of Britain: ‘the armies of Cadwaladyr, mighty they come’, and he stands with Cynan, ‘mighty in armies’, when the Cymry rise again.[[cite:g10-mj-armes,dr-armes,g65-wcd-myrddin]] That '
    'Cadwaladr would return to lead his people to victory over the Saxons became a commonplace of the cywyddau brud.[[cite:g29-dwb-cadwaladr]] In 1401 Owain Glyndŵr wrote to '
    'Robert III of Scotland that the line of Camber ‘reigned royally down to Cadwalladar, who was the last crowned king of my people, and from whom I, your simple cousin, am '
    'descended in direct line’.[[cite:g29-usk-1401,gl-ogs-1401]] The hope that gathered round Cadwaladr’s name passed from poet to poet down the centuries. Edward Owen showed '
    'that the bards’ prophecies of an Owain who was to deliver his nation had a powerful hold on the Cymry, and prepared the way for Owain Glyndŵr and for Henry VII, the grandson '
    'of Owain Tudur. After the death of Owain Lawgoch, one poet mourned ‘the son from Aberffraw’, yet said that another Owain was his heir, and the deliverer had not yet '
    'come.[[cite:g80-owen-lawgoch]]',
    'H. T. Evans found the same in the poems of the Wars of the Roses: after 1469 the poets set their hopes on Jasper Tudor and his young nephew Henry, sometimes calling the '
    'coming saviour ‘Owen the Deliverer’. ‘The cherished belief of the medieval Welsh sage,’ he wrote, ‘that a Welshman would one day ascend the throne of Britain, found its '
    'fulfilment in the person of Henry Tudor.’[[cite:g80-evans-prophecy]] The dragon came back into the poems with that hope. In an ode to Owen Tudor after Mortimer’s Cross, '
    'Robin Ddu, the Anglesey poet, foretold the victory of the red dragon over the dishonoured white: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’. And as the day '
    'of Henry drew near the same poet could sing ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’, lines of longing for Harri and of hope for the language of the '
    'Cymry.[[cite:f30c-evans-dragon]]',
    '## Bosworth and the Flag of Wales',
    'When Harri Tudur marched through Wales to Bosworth in 1485, he flew the red dragon of Cadwaladr, from whom he claimed descent, and after the victory it was one of the three '
    'standards he offered at St Paul’s.[[cite:g15-bbc-flagwar,g29-dwb-cadwaladr]] Henry VII claimed descent from him ‘in the twenty second degree’.[[cite:g29-dwb-cadwaladr]] '
    'Evans explains why the banner mattered: Henry knew that his descent from Cadwaladr and the kings of old would win him support, and that the sight of a fiery red dragon would '
    'fire the spirit of the Cymry.[[cite:f30c-evans-dragon]] Thomas Pennant describes the standard as a red dragon painted on white and green silk, borne in memory of Cadwaladr, '
    'who carried a red dragon on his ensign, and writes that it gave rise to the office of Rouge Dragon among the heralds. As king, Henry bore the dragon as the badge of his '
    'house, and the dragon and the greyhound became the supporters of the royal arms under Henry VII and for part of the reign of Henry VIII; Pennant saw them carved over the '
    'arches of St Winefride’s Well at Holywell.[[cite:f30c-pen1-dragon]] So the old hope of Cadwaladr’s return was answered in his descendant, and the red dragon of the last king '
    'of the Britons flew on the field where a grandson of Owain Tudur won the crown.',
    'The dragon never left Wales after that. In March 1953 the Queen approved that the Red Dragon Badge, a royal badge for Wales for over 150 years, should be honourably '
    'augmented, and in February 1959 she directed that in future the Red Dragon on a green and white flag, and not the flag of the augmented badge, should be the one flown on '
    'government buildings in Wales and, where fitting, in London.[[cite:g15-hansard-flag1959,g15-visitwales-dragon]] From the stone of Cadfan at Eglwys Ael to the flag over Cardiff, the line runs unbroken. Cadwaladr’s '
    'own deeds were never written down, yet his name became the name of the hope of the Cymry: the king who would come again, the blessed founder of a church on Môn, and the '
    'bearer of the red dragon that flies across Wales today. Few kings have left so little on the page and so much in the memory of a '
    'nation.[[cite:g64-wcd-cadwaladr,g15-bbc-flagwar]]'],
    cy=[   'Yn 682, medd Blwyddnodau Cymru, bu pla mawr ym Mhrydain, y bu farw Cadwaladr fab Cadwallon ynddo. Roedd yn frenin Gwynedd, a gwnaeth y beirdd ef yn frenin coronog olaf y '
    'Brythoniaid, yr un a ddeuai’n ôl i arwain ei bobl i fuddugoliaeth.[[cite:sa-ac,g29-dwb-cadwaladr,g29-usk-1401]]',
    '|| Pryd | Bu farw 682',
    '|| Ble | Gwynedd; ei eglwys yw Llangadwaladr ym Môn',
    '|| Enw | Cadwaladr Fendigaid',
    '## Tŷ Cadfan',
    'Ganed Cadwaladr i dŷ brenhinol Gwynedd, a’i lys yn Aberffraw ym Môn. Eglwys ei deulu oedd Eglwys Ael, lle sefydlodd brenhinoedd Gwynedd fynachlog frenhinol tua 615, ac '
    'arhosodd yn nwylo’r goron hyd 1920. Ynddi saif carreg ei daid, CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM, ‘Cadfan Frenin, doethaf a mwyaf clodfawr yr holl '
    'frenhinoedd’.[[cite:g29-nct-llangadwaladr,g29-lbs-cadwaladr]] Ei dad oedd Cadwallon ap Cadfan, a ddilynodd Gadfan yn frenin tua 625. Mae’r Bywgraffiadur yn adrodd sut y '
    'gwthiodd Edwin o Deifr ar hyd arfordir gogledd Cymru a chipio Môn, fel y gyrrwyd Cadwallon i alltudiaeth gyda mintai ffyddlon o ddilynwyr, a sut y dihangodd o drwch blewyn '
    'rhag ei ddal ar Ynys Seiriol yn 631. Y flwyddyn ganlynol trodd y llanw. Gyda chymorth Penda o Fersia ymosododd Cadwallon ar Ddeifr, ac ar 12 Hydref trechodd a lladdodd Edwin '
    'ym mrwydr Hatfield ger Doncaster, a elwir yn nhraddodiad Cymru yn Feigen. Rhoddodd y fuddugoliaeth Northumbria wrth ei draed, ac roedd mor fawr fel bod yr awr wedi dod, yng '
    'ngeiriau’r Bywgraffiadur, i adfer llywodraeth y Brythoniaid dros yr ynys gyfan.[[cite:ps-cadwallon]]',
    'Mae Blwyddnodau Cymru yn cadw’r un blynyddoedd yn eu llinellau byr eu hunain. Maent yn cofnodi gwarchae’r Brenin Cadwallon yn ynys Glannauc, yna brwydr Meigen, lle lladdwyd '
    'Edwin gyda’i ddau fab ac y bu Cadwallon yn fuddugol, ac yna brwydr Cantscaul, lle syrthiodd Cadwallon.[[cite:sa-ac]] Mae Hanes y Brythoniaid yn adrodd yr un diwedd: lladdodd '
    'Oswallt Gatgublaun, brenin Guenedot, ym mrwydr Catscaul.[[cite:g29-hb-urien]] Felly collodd y bachgen Cadwaladr ei dad pan safai Gwynedd ar anterth ei grym, a throsglwyddwyd '
    'iddo, gyda’i enw, y gobaith a gododd ei dad, y gallai’r Brythoniaid deyrnasu ar yr ynys eto. Ychydig o frenhinoedd y Brythoniaid a aned i dŷ â chof mor falch: taid a elwid '
    'yn ddoethaf o’r holl frenhinoedd ar ei garreg fedd ei hun, a thad a ddygodd y rhyfel hyd byrth Northumbria.[[cite:g29-lbs-cadwaladr,ps-cadwallon]]',
    '!! v32b-catamanus',
    '## Y Blynyddoedd o Aros',
    'Daeth Cadwaladr i’w goron yn hwyr, a blynyddoedd o gampau mawr gan y Brythoniaid oedd y blynyddoedd cyn hynny. Mae J. E. Lloyd yn egluro i Wynedd, wedi i’w dad Cadwallon '
    'syrthio, gael ei llywodraethu gan Gadafael fab Cynfedw, tra bu’n rhaid i Gadwaladr, yn ifanc o hyd, aros. Yn y blynyddoedd hynny Penda o Fersia oedd y prif rym yn ne '
    'Prydain, ac, hyd y gellir barnu, roedd ganddo gefnogaeth y Cymry bob cam.[[cite:b3a-lloyd-winwaed]] Yn 655 gorymdeithiodd arweinwyr Cymru gyda Phenda ar Fryneich. Caewyd '
    'Oswy i mewn yng nghaer Iudeu, ger Moryd Forth, a’i orfodi i ildio trysorau ei gelc brenhinol, ‘the rich spoils of many a victory over the Britons’, a rannodd Penda. ‘The '
    'delight of the Cymry at recovering their ancient possessions,’ ysgrifennodd Lloyd, ‘made memorable for years to come the Restoration of Iudeu’, Atbret Iudeu, a’r hen air '
    'atbret yw edfryd y Gymraeg ddiweddar.[[cite:b3a-lloyd-winwaed]] Mae Blwyddnodau Cymru yn nodi troeon y blynyddoedd hynny yn eu hychydig eiriau eu hunain: yn 644 brwydr '
    'Cogfry, lle syrthiodd Oswallt brenin y Gogleddwyr ac Eawa brenin Mersia, fel y syrthiodd yntau a laddodd Gadwallon, ac yn 656 lladdfa Campus Gaius, y maes lle lladdwyd Penda '
    'ei hun.[[cite:sa-ac,b3a-lloyd-winwaed]] O’r oes honno o falchder a cholled y dechreuodd teyrnasiad Cadwaladr, a Gwynedd yn sefyll o hyd a’r goron ar fin dychwelyd i dŷ Cadfan.',
    '## Brenin a Sant',
    'Daeth i’w deyrnas yng Ngwynedd ar ôl Cadafael, y daeth ei deyrnasiad i ben, yn ôl hanes Lloyd, wedi brwydr Winwaed, a ymladdwyd wrth i fyddin Penda ddychwelyd yn 655. Mae Hanes y Brythoniaid, a gasglwyd yng Ngwynedd '
    'tua 829, yn ei enwi’n Catgualart, a fu’n frenin ymhlith y Brythoniaid ar ôl ei dad yn amser y marwolaeth mawr.[[cite:g29-hb-urien,g29-dwb-cadwaladr,b3a-lloyd-winwaed,sd13c7-lloyd-hb]] Mae Blwyddnodau Cymru '
    'yn gosod y pla hwnnw, a’i farw ef ynddo, dan 682.[[cite:sa-ac]] Barnai J. E. Lloyd mai haint mawr 664 a’i cymerodd.[[cite:g29-dwb-cadwaladr]] '
    'Mae P. C. Bartrum yn nodi mai’r Historia Brittonum yw’r cyntaf i’w enwi, yn teyrnasu ymhlith y Brythoniaid wedi ei dad pan ddaeth y pla. Yng ngeiriau Lloyd, ni chofnodwyd yr '
    'un o’i weithredoedd ei hun, ac eto cyfrifai beirdd yr oesoedd diweddarach ei enw’n un i swyno ag ef, ac yn nyddiau cyfyngder y genedl proffwydent ei ddychwelyd i arwain y '
    'Cymry i fuddugoliaeth.[[cite:g64-wcd-cadwaladr]]',
    'Yng nghof y Cymry ef yw Cadwaladr Fendigaid, nawddsant eglwysi ym Môn, Sir Ddinbych a Sir Fynwy: Llangadwaladr ym Môn, Llangadwaladr yn Sir Ddinbych, a Bishton yng Ngwent, a '
    'elwid hefyd yn Llangadwaladr gynt. Mae Triawd yn ei gyfrif yn un o dri Brenin Bendigaid, am y nodded a roddodd i’r ffyddloniaid a ffoai rhag y '
    'Saeson.[[cite:g29-dwb-cadwaladr,g29-lbs-cadwaladr]] Mae’r achau’n ei alw’n Fendigaid, mae Bonedd y Saint yn ei gyfrif yn sant, mae ei ŵyl ar 12 Tachwedd, ac mae triawd arall '
    'yn ei wneud yn un o Dri Eurgaddwynog Ynys Prydain.[[cite:g64-wcd-cadwaladr]] Mae Brut y Tywysogion yn agor â’r marwolaeth mawr yn 681, ac yn y flwyddyn honno, meddai, bu '
    'farw Cadwaladr Fendigaid, mab Cadwallon, mab Cadfan, brenin y Brythoniaid, yn Rhufain, ar y deuddegfed dydd o Fai.[[cite:g29-dwb-cadwaladr,g29-brut-681]]',
    'Yn ôl traddodiad yr eglwys ei hun treuliodd Cadwaladr ddiwedd ei oes yn fynach yn Eglwys Ael, ac mae Llangadwaladr yn ei hawlio’n nawddsant a '
    'sylfaenydd.[[cite:g64-wcd-cadwaladr]] Mae Ymddiriedolaeth yr Eglwysi Cenedlaethol yn adrodd yr hanes: ymneilltuodd Cadwaladr i Eglwys Ael yn fynach, ac wedi iddo farw dygwyd '
    'ei gorff yn ôl yno, ac ailenwyd yr eglwys, Eglwys Ael gynt, yn Llangadwaladr er anrhydedd iddo. Mae ei ffenestr ddwyreiniol, bron yr unig wydr lliw canoloesol ym Môn, yn ei '
    'ddangos yn ei chanol.[[cite:g29-nct-llangadwaladr]] Felly daeth y brenin a ddaeth yn hwyr i’w goron i orffwys o’r diwedd wrth garreg ei daid, yn eglwys ei dŷ ei hun, a rhoi '
    'iddi’r enw a ddwg o hyd.',
    '!! annal',
    '## Yr Angel a Rhufain',
    'Gwnaeth Sieffre o Fynwy ef yn olaf o frenhinoedd y Brythoniaid. Dywed i Gadwaladr, wedi newyn a haint, hwylio at y Brenin Alan yn Llydaw. Pan baratôdd lynges i ennill '
    'Prydain yn ôl, gwaharddodd llais angel ef: mynnai Duw na theyrnasai’r Brythoniaid ym Mhrydain eto hyd yr amser a ragfynegodd Myrddin i Arthur, a byddai’r ynys yn eiddo '
    'iddynt drachefn pan ddygid ei greiriau adref o Rufain.[[cite:g29-geoffrey-cadwaladr]] Felly aeth i Rufain, lle derbyniodd y Pab Sergius ef, ac yno y bu '
    'farw.[[cite:g29-geoffrey-cadwaladr,g29-brut-681]] Cyn mynd, ychwanega Sieffre, anfonodd ei fab Ifor a’i nai Ini i lywodraethu gweddill y Brythoniaid, ac roedd addewid yn '
    'ogystal â ffarwél yng ngeiriau’r angel: câi pobl y Brythoniaid feddiannu’r ynys eto drwy rinwedd eu ffydd pan ddeuai’r amser penodedig. Ymhlith proffwydoliaethau Myrddin yn '
    'yr un llyfr saif y llinell y galwai Cadwaladr ar Gynan, ac y llenwid Cymru â llawenydd.[[cite:e14b7-geoffrey-dragons]]',
    '## Y Ddraig Goch',
    'Mae’r ddraig goch a ddygodd enw Cadwaladr yn ddiweddarach yn hŷn nag ef yn yr hen hanesion. Mae Hanes y Brythoniaid yn adrodd sut y ceisiodd Gwrtheyrn godi caer yn Eryri, '
    'lle syrthiai’r muriau bob nos, nes i fachgen heb dad, Emrys, ddangos i’w ddoethion bwll dan y bryn. Ynddo gorweddai dau lestr a phabell wedi’i phlygu, ac yn y babell ddwy '
    'sarff, un wen ac un goch. Y pwll, meddai’r bachgen, oedd arwydd y byd hwn a’r babell arwydd teyrnas Gwrtheyrn; y sarff goch oedd ei ddraig ef, a’r wen ddraig y bobl a '
    'gipiodd lawer o daleithiau Prydain, a phroffwydodd y bachgen y gyrrai’r goch y wen ymaith yn y diwedd ac y codai ei phobl.[[cite:g29-hb-urien]] Mae traddodiad Cymru yn gosod '
    'y bryn hwnnw yn Ninas Emrys, uwchben Beddgelert, lle mae’r Amgueddfa yn cadw crochenwaith o fywyd y gaer yn yr oesoedd canol cynnar.[[cite:hf-amgueddfa-emrys]]',
    '!! land-dinas-emrys',
    'Adroddodd Sieffre o Fynwy yr un hanes yn helaethach. Yn ei lyfr ef daeth y ddwy ddraig allan o’r pwll a sychwyd ac ymladd, gan chwythu tân; gyrrodd y wen y goch hyd ymyl y '
    'llyn, ond syrthiodd y goch ar y wen eto a’i gyrru’n ôl. Dywedodd Myrddin fod y ddraig wen yn arwyddo’r Saeson a’r goch yn arwyddo hil Prydain, a phroffwydodd yr adferid y '
    'rhai a anwyd yn y wlad i’r hyn oedd yn eiddo iddynt. Pan wnaed Uthr yn frenin peridd wneud dwy ddraig o aur, rhoddodd un i’r eglwys yng Nghaerwynt a chadw’r llall i’w chario '
    'yn ei ryfeloedd, ac o’r dydd hwnnw galwyd ef yn Uthr Bendragon, oherwydd felly yr enwai’r Brythoniaid ben draig.[[cite:e14b7-geoffrey-dragons]] Felly erbyn y ddeuddegfed '
    'ganrif safai’r ddraig goch yn yr hanesion dros y Brythoniaid eu hunain, a daeth brenin olaf y Brythoniaid, a oedd i ddychwelyd ac ennill yr ynys yn ôl, yn frenin y ddraig '
    'goch. Erbyn y seithfed ganrif, medd hanes y faner gan y BBC, adwaenid y ddraig eisoes fel draig goch Cadwaladr.[[cite:g15-bbc-flagwar]]',
    '## Yr Un a Ddaw’n Ôl',
    'Yn Armes Prydein, y gerdd fawr o tua 930 yn Llyfr Taliesin, Cynan a Chadwaladr sy’n arwain y Cymry a’u cynghreiriaid i yrru’r Saeson o Brydain: daw byddinoedd Cadwaladr yn gadarn, '
    'ac mae’n sefyll gyda Chynan, ‘kadyr yn lluyd’, pan gyfyd y Cymry eto.[[cite:g10-mj-armes,dr-armes,g65-wcd-myrddin]] Daeth y gred y dychwelai Cadwaladr i arwain ei bobl i '
    'fuddugoliaeth dros y Saeson yn gyffredin yn y cywyddau brud.[[cite:g29-dwb-cadwaladr]] Yn 1401 ysgrifennodd Owain Glyndŵr at Robert III o’r Alban fod hil Camber wedi '
    'teyrnasu’n frenhinol hyd Gadwaladr, brenin coronog olaf ei bobl, a’i fod yntau, cefnder syml y brenin, yn disgyn ohono mewn llinach union.[[cite:g29-usk-1401,gl-ogs-1401]] '
    'Trosglwyddwyd y gobaith a gasglodd o gylch enw Cadwaladr o fardd i fardd i lawr y canrifoedd. Dangosodd Edward Owen fod proffwydoliaethau’r beirdd am Owain a fyddai’n '
    'gwaredu ei genedl wedi cael gafael gref ar y Cymry, ac wedi paratoi’r ffordd i Owain Glyndŵr ac i Harri VII, ŵyr Owain Tudur. Wedi marw Owain Lawgoch, galarodd un bardd am '
    'y mab o Aberffraw, ac eto dywedodd fod Owain arall yn etifedd iddo, ac nad oedd y gwaredwr wedi dod eto.[[cite:g80-owen-lawgoch]]',
    'Cafodd H. T. Evans yr un peth yng ngherddi Rhyfeloedd y Rhosynnau: wedi 1469 gosododd y beirdd eu gobeithion ar Siasbar Tudur a’i nai ifanc Harri, gan alw’r gwaredwr a oedd '
    'i ddod weithiau’n Owain y Gwaredwr. ‘The cherished belief of the medieval Welsh sage,’ ysgrifennodd, ‘that a Welshman would one day ascend the throne of Britain, found its '
    'fulfilment in the person of Henry Tudor.’[[cite:g80-evans-prophecy]] Daeth y ddraig yn ôl i’r cerddi gyda’r gobaith hwnnw. Mewn awdl i Owain Tudur wedi Mortimer’s Cross '
    'proffwydodd Robin Ddu, bardd Môn, fuddugoliaeth y ddraig goch dros y wen ddibarch: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’. Ac wrth i ddydd Harri nesáu '
    'gallai’r un bardd ganu ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’.[[cite:f30c-evans-dragon]]',
    '## Bosworth a Baner Cymru',
    'Pan orymdeithiodd Harri Tudur drwy Gymru i Bosworth yn 1485, chwifiodd ddraig goch Cadwaladr, yr honnai ei fod yn ddisgynnydd iddo, ac wedi’r fuddugoliaeth roedd yn un o’r '
    'tair baner a offrymodd yn Eglwys Sant Paul.[[cite:g15-bbc-flagwar,g29-dwb-cadwaladr]] Hawliodd Harri VII ei fod yn disgyn ohono yn yr ail radd ar '
    'hugain.[[cite:g29-dwb-cadwaladr]] Mae Evans yn egluro pam yr oedd y faner o bwys: gwyddai Harri y byddai ei dras o Gadwaladr a’r hen frenhinoedd yn ennill cefnogaeth iddo, '
    'ac y byddai gweld draig goch danllyd yn cynnau ysbryd y Cymry.[[cite:f30c-evans-dragon]] Mae Thomas Pennant yn disgrifio’r faner fel draig goch wedi’i phaentio ar sidan gwyn '
    'a gwyrdd, a ddygid er cof am Gadwaladr, a gariai ddraig goch ar ei luman, ac yn ysgrifennu iddi roi bod i swydd Rouge Dragon ymhlith yr herodron. Yn frenin, dygai Harri’r '
    'ddraig yn fathodyn ei dŷ, a daeth y ddraig a’r milgi yn gynheiliaid i’r arfau brenhinol dan Harri VII ac am ran o deyrnasiad Harri VIII; gwelodd Pennant hwy wedi’u cerfio '
    'dros fwâu Ffynnon Gwenfrewi yn Nhreffynnon.[[cite:f30c-pen1-dragon]] Felly atebwyd yr hen obaith am ddychwelyd Cadwaladr yn un o’i ddisgynyddion, a chwifiodd draig goch '
    'brenin olaf y Brythoniaid ar y maes lle’r enillodd ŵyr i Owain Tudur y goron.',
    'Ni adawodd y ddraig Gymru wedi hynny. Ym mis Mawrth 1953 cymeradwyodd y Frenhines fod Bathodyn y Ddraig Goch, bathodyn brenhinol i Gymru ers dros 150 o flynyddoedd, yn cael '
    'ei ychwanegu’n anrhydeddus, ac ym mis Chwefror 1959 gorchmynnodd mai’r Ddraig Goch ar faner werdd a gwyn, ac nid baner y bathodyn estynedig, a gâi chwifio o hynny ymlaen ar adeiladau’r llywodraeth yng '
    'Nghymru ac, lle bo’n briodol, yn Llundain.[[cite:g15-hansard-flag1959,g15-visitwales-dragon]] O garreg Cadfan yn Eglwys Ael hyd y faner dros Gaerdydd, mae’r llinell yn '
    'ddi-dor. Ni chofnodwyd gweithredoedd Cadwaladr ei hun erioed, ac eto daeth ei enw yn enw gobaith y Cymry: y brenin a ddeuai’n ôl, sylfaenydd bendigaid eglwys ym Môn, a '
    'dygiedydd y ddraig goch sy’n chwifio ar draws Cymru heddiw. Ychydig o frenhinoedd a adawodd cyn lleied ar y ddalen a chymaint yng nghof '
    'cenedl.[[cite:g64-wcd-cadwaladr,g15-bbc-flagwar]]'])

WOVEN["event:The Annals of Wales"] = dict(
    en=[   'In the reign of Owain ap Hywel Dda the Annals of Wales were brought together from the annals kept at St Davids: a year-by-year record of the Britons in Latin, whose last '
    'entry in the oldest copy is for 954. They name Arthur at Badon and at Camlann.[[cite:g10-lloyd-sea,g10-ac,g28-ac]]',
    '|| When | The middle of the tenth century',
    '|| Where | St Davids, Mynyw',
    '|| Kept in | Harley 3859, written about 1100',
    '## Year by Year',
    'The Annals give each year a line or two: battles, the deaths of kings and saints, plague. The frame of years in the oldest text begins at 445, and it keeps a count of the years '
    'rather than dates, so that each entry stands at its own place in a long column of years from the time of St Patrick onwards.[[cite:ki-ac,dv-gough,td2711c-dumville]] Many entries are only a few words '
    'long. In 453: ‘Easter altered on the Lord’s Day by Pope Leo, Bishop of Rome.’ In 457: ‘St. Patrick goes to the Lord.’ In 547: ‘The great death in which Maelgwn, king of '
    'Gwynedd, died.’ In 570: ‘Gildas wisest of Britons died.’ In 589: ‘The conversion of Constantine to the Lord.’ In 613: ‘The battle of Caer Legion. And there died Selyf son of '
    'Cynan.’ In 721 the whole entry reads ‘A hot summer.’ In 768: ‘Easter is changed among the Britons on the Lord’s day, Elfoddw, servant of God, emending it.’[[cite:sa-ac]]',
    'Wales is their heart, but they record events in Ireland, Cornwall, England and Scotland as well: the death of St Patrick, the drowning of Dungarth, king of the Cornish, the '
    'beginning of Edwin’s reign and the death of Kenneth, king of the Picts.[[cite:g10-ac]] The Men of the North have their place too. Under 573 the Annals record the battle of '
    'Arfderydd, fought between the sons of Eliffer and Gwenddolau son of Ceidio, in which Gwenddolau fell and Merlin went mad; under 580, ‘Gwrgi and Peredur sons of Elifert '
    'died’; and under 626, ‘Edwin is baptized, and Rhun son of Urien baptized him’.[[cite:sa-ac]] So a reader of these few lines meets Myrddin, Urien’s son Rhun and the kings of '
    'the Old North beside the saints and kings of Wales, all written down by the same hand in the same plain Latin. The short entries hide nothing and flatter no one, and they '
    'waste no words on wonders: they are the bare bones of the history of the Britons, set down year by year.[[cite:sa-ac,g10-ac]]',
    '## Arthur at Badon and Camlann',
    'Among those plain lines stand the two entries that have made the Annals famous. The record names Arthur twice. Its entry for 516 tells of the Battle of Badon, ‘in which '
    'Arthur carried the Cross of our Lord Jesus Christ for three days and three nights on his shoulders and the Britons were the victors’.[[cite:g10-ac]] The History of the '
    'Britons, which comes before the Annals in the same manuscript, records that in his eighth battle, at the castle of Guinnion, Arthur bore the image of the Holy Virgin, and '
    'that Badon was the twelfth of his battles, where ‘nine hundred and forty fell by his hand alone’.[[cite:sa-hb]] Twenty-one years after Badon the Annals record Arthur’s last '
    'battle, Camlann, ‘in which Arthur and Medraut fell’.[[cite:g28-ac]] In the oldest text that entry reads ‘Gueith camlann in qua arthur et medraut corruerunt’, and it goes on, '
    '‘et mortalitas in brittannia et in hibernia fuit’, and there was plague in Britain and in Ireland. Gueith is the old Cymraeg word for a battle, gwaith, standing in the Latin '
    'line.[[cite:dv-gough]] The annalists of St Davids set Arthur among the kings and saints of their own people, at his victory and at his fall, with the same plain words they '
    'gave to Maelgwn and Gildas.[[cite:g28-ac,g10-ac]]',
    '!! cath',
    '## The Chronicle of Mynyw',
    'Read closely, the Annals show again and again where they were kept, for the house of Dewi runs all through them. Under 458 they record that ‘St. David is born in the '
    'thirtieth year after Patrick left Menevia’, and under 601, in the same year as the synod of Urbs Legionis and the death of Pope Gregory, the death of ‘bishop David of Moni '
    'Iudeorum’. In 645 came ‘the hammering of the region of Dyfed, when the monastery of David was burnt’, and in 810 ‘Mynyw burnt’. They note the death in 831 of Sadyrnfyw Hael '
    'of Mynyw, and in 840 that ‘Nobis the bishop ruled Mynyw’.[[cite:b3b-ac-mynyw]] David Dumville describes the whole family of these chronicles as stemming from a text compiled '
    'from many sources at Mynyw, St Davids in Dyfed, not later than the tenth century.[[cite:td2711c-dumville]] Egerton Phillimore came to the same place by another road: the '
    'many mentions of St Davids and its bishops, he wrote, show that the Annals were made there.[[cite:bk3b-phillimore]] Under 873 they record the death of Nobis the bishop and '
    'of Meurig, so that the bishops of Mynyw stand in the record from David himself down to the ninth century.[[cite:sa-ac,b3b-ac-mynyw]]',
    '## The Kings of Gwynedd and the House of Hywel',
    'The Annals follow the great royal houses of Wales through four hundred years. They record the besieging of King Cadwallon in the island of Glannauc, his victory at Meigen, '
    'where Edwin was killed with his two sons, and his fall at Cantscaul; then, under 682, ‘a great plague in Britain, in which Cadwaladr son of Cadwallon dies’. Under 809 they '
    'mark the death of ‘Elfoddw archbishop in the Gwynedd region’, and under 816 they tell how the Saxons invaded the mountains of Eryri and the kingdom of Rhufoniog. Merfyn dies '
    'in 844, and in 880 comes ‘the battle of Conwy’, which the annalist called ‘vengeance for Rhodri at God’s hand’. In 943 Idwal son of Rhodri and his son Elisedd were killed by '
    'the Saxons, and in 950 ‘Hywel king of the Britons, called the Good, died’. The last entry in the oldest text reads: ‘Rhodri son of Hywel dies.’[[cite:sa-ac,ki-ac]]',
    'The Annals also keep the victories of the Britons in the long wars on the border. Under 722 they record that ‘Beli son of Elffin dies’, and that the Britons won three '
    'battles that year, at Hehil, at Garth Maelog and at Pencon. Under 760 comes ‘a battle between the Britons and the Saxons, that is the battle of Hereford’, and the death of '
    'Dyfnwal son of Tewdwr. Under 796 the annalist notes ‘the first coming of the gentiles among the southern Irish’, the first sign of the Norsemen, whose raids the '
    'Annals go on to record: Môn laid waste by the black gentiles in 853, and the Northmen in Brycheiniog, Gwent and Gwynllŵg in 895.[[cite:sa-ac,g10-ac]] Read in order, these lines tell a story that no later writer needed to invent: the Britons holding their own land against the '
    'kingdoms of the English and the raiders from the sea, king after king, battle after battle, until the great reigns of Rhodri and Hywel brought most of Wales under one '
    'house.[[cite:sa-ac,ki-ac]]',
    'In the manuscript the Annals go with a set of pedigrees, and the first of them traces the descent of Owain ap Hywel, Hywel Dda’s son, from Cunedda, Maelgwn and Rhodri the '
    'Great.[[cite:g10-lloyd-sea]] Lloyd held that the chronicle and the pedigrees of the A text were ‘unmistakably compiled in the reign of Owain ap Hywel Dda’. As the sole heir '
    'of Cadell ap Rhodri and of the old line of Dyfed, Owain took special pains to make a lasting record of his claims, and the chronicle was meant to give the story of the '
    'people named in his pedigrees.[[cite:g10-lloyd-sea]] Other pedigrees in the same book go back further still: the line of Dyfed is traced through Maxim Guletic, Macsen '
    'Wledig, to Constantine the Great and to Helen, who, in the pedigree’s own Latin, went out from Britain to seek the cross of Christ as far as Jerusalem.[[cite:an-harleian]] '
    'So the Annals and the pedigrees together set the house of Hywel in a story that ran back to the emperors.',
    '!! v32b-harley',
    'A missing entry helps to date the work. Egerton Phillimore, who printed the oldest text in 1888, noticed that the years are written out as far as 977, but that the last '
    'event is the death of Rhodri ab Hywel Dda in 954. The battle of Llanrwst, fought in the very next year, 955, between the sons of Idwal and the sons of Hywel Dda, is left out by an annalist who '
    'stood with Hywel’s family, and that silence, Phillimore argued, shows that the Annals were finished in 954 or 955. He printed the Annals and the pedigrees together because '
    'both are found only in this one manuscript, both were made at the same time and by the same person in his judgement, and both deal with the same people and '
    'events.[[cite:td2711c-phil-make]] J. E. Lloyd read the same plan from the other end: the A text was compiled from the annals kept at St Davids and was meant to run as far as '
    'the year 977, an aim not quite fulfilled.[[cite:g10-lloyd-sea]]',
    '## A Book That Travelled',
    'The Annals come down in more than one version. The oldest, the A text, is kept with the oldest Welsh pedigrees in Harleian MS 3859, in a copy made later than the text '
    'itself.[[cite:g10-lloyd-sea]] Phillimore showed that the Annals form part of the long additions to one of the oldest copies of the History of the Britons, as though a '
    'copyist wished to carry that history on.[[cite:td2711c-phil-make]] The copyist did not know Cymraeg, and so, copying letter by letter, he kept the old forms of the Welsh '
    'names far older than his own day; the manuscript itself is more than a century later than the making of the Annals.[[cite:bk3b-phillimore]] The manuscript that keeps them '
    'has had a long journey of its own. Lloyd notes that Harley 3859 once belonged to the abbey of Montauban in the south of France, and that it was copied from an older book in '
    'the Hiberno-Saxon hand of the end of the tenth century, with the Welsh names all spelled as they were written in that century. He called it ‘a tenth-century contribution to '
    'the history of Wales’, its annals and pedigrees ‘of high value’.[[cite:f21c-lloyd1-annals]] Dumville adds that from the fourteenth century to the early eighteenth it was in '
    'Italy.[[cite:td2711c-dumville]]',
    '## The Annals Grow in Wales',
    'The later versions kept growing in Wales itself. The B text, the Annals ‘from the founding of the world to 1286’, is in the National Archives, MS E 164/1. It was written in '
    'the late thirteenth century, and the Monastic Wales record links its making with Neath Abbey.[[cite:g10-mw-neath]] Lloyd read it beside the C text, and from those two, with '
    'the Brut, he took the death of Gruffydd ab Owain, king of Gower, slain by the men of Ceredigion in 935.[[cite:g10-lloyd-sea]] Another version, the Cronica de Wallia, is in '
    'Exeter Cathedral Library, MS 3514. Monastic Wales places its making at Whitland Abbey in the late thirteenth century, and it covers the years 1190 to '
    '1266.[[cite:g10-mw-whitland]] Beside the death of Maelgwn in the great mortality of 547, the B text, of about 1300 and linked with Neath, adds words in Cymraeg: ‘hir hun '
    'wailgun en llis Ros’, the long sleep of Maelgwn in the court of Rhos, and ‘tunc fuit lallwelen’, then was the yellow plague.[[cite:dv-gough]]',
    '## In Print',
    'The Annals came into print in the nineteenth century. Their part before the Norman Conquest was first printed in 1848 in the Monumenta Historica Britannica, under Henry '
    'Petrie, and John Williams ab Ithel edited the whole for the Rolls Series in 1860, ‘simply as the completion of what was begun there’.[[cite:ai-annales,td2711c-dumville]] Ab '
    'Ithel, born at Ty-nant, Llangynhafal, on 7 April 1811 and educated at Jesus College, Oxford, was rector of Llan-ym-Mawddwy, a founder of Archaeologia Cambrensis in 1846 and '
    'the organiser of the great Llangollen Eisteddfod of 1858, a priest of wholehearted patriotism. Editing the Annals in 1860, he called them ‘perhaps, the oldest chronicle of '
    'Welsh affairs’.[[cite:ei-dwb-abithel,ai-annales]] Those first editions had blended the oldest text with two much later chronicles, which hid its true '
    'nature.[[cite:td2711c-phil-make]] So the oldest text, from the Harleian manuscript 3859, was printed on its own in Y Cymmrodor in 1888 by Phillimore, in a very precise '
    'edition, and in 1900 J. E. Lloyd printed the later texts side by side.[[cite:g10-lloyd1,g10-ac,td2711c-dumville]]',
    'From the scribes of Mynyw in the reign of Owain ap Hywel Dda to the monks of Neath and Whitland, the Cymry kept their own record of their own years. In a few hundred short '
    'lines the Annals of Wales hold the birth of Dewi, Arthur’s victory at Badon and his fall at Camlann, the death of Maelgwn, the battles of the Men of the North, the wars of '
    'Cadwallon, the deaths of Merfyn and Hywel Dda, and the last line for Rhodri son of Hywel in 954. They are the oldest Welsh annals that survive, and the copy that keeps them, '
    'made about 1100, travelled to France and Italy and at last to London, where Harley 3859 is kept still in the British Library. The later histories of early Wales, from the Brut to the scholars of the '
    'nineteenth century, stand on these few plain words, set down year by year at the house of Dewi. With them, the '
    'names, the battles and the years of the first centuries of Wales stand clear.[[cite:bk3b-phillimore,sa-ac,td2711c-dumville]]'],
    cy=[   'Yn nheyrnasiad Owain ap Hywel Dda casglwyd Blwyddnodau Cymru ynghyd o’r blwyddnodau a gedwid yn Nhyddewi: cofnod o’r Brythoniaid flwyddyn wrth flwyddyn yn Lladin, a’r cofnod '
    'olaf yn y copi hynaf am 954. Maent yn enwi Arthur yn Baddon ac yng Nghamlan.[[cite:g10-lloyd-sea,g10-ac,g28-ac]]',
    '|| Pryd | Canol y ddegfed ganrif',
    '|| Ble | Tyddewi, Mynyw',
    '|| Yn | Harley 3859, a ysgrifennwyd tua 1100',
    '## Flwyddyn wrth Flwyddyn',
    'Mae’r Blwyddnodau’n rhoi llinell neu ddwy i bob blwyddyn: brwydrau, marw brenhinoedd a seintiau, pla. Mae fframwaith blynyddoedd y testun hynaf yn dechrau yn 445, ac mae’n cyfrif y '
    'blynyddoedd yn hytrach na rhoi dyddiadau, fel bod pob cofnod yn sefyll yn ei le ei hun mewn colofn hir o flynyddoedd o amser Sant Padrig ymlaen.[[cite:ki-ac,dv-gough,td2711c-dumville]] '
    'Ychydig eiriau yn unig yw llawer o’r cofnodion. Yn 453: newid y Pasg i ddydd yr Arglwydd gan y Pab Leo, Esgob Rhufain. Yn 457: Sant Padrig yn mynd at yr Arglwydd. Yn 547: y '
    'farwolaeth fawr y bu farw ynddi Maelgwn, brenin Gwynedd. Yn 570: marw Gildas, doethaf y Brytaniaid. Yn 589: troedigaeth Cystennin at yr Arglwydd. Yn 613: brwydr '
    'Caerlleon, ac yno bu farw Selyf fab Cynan. Yn 721 y cofnod cyfan yw haf poeth. Yn 768: newid y Pasg ymhlith y Brytaniaid ar ddydd yr Arglwydd, ac Elfoddw, gwas Duw, yn ei '
    'gywiro.[[cite:sa-ac]]',
    'Cymru yw eu calon, ond maent yn cofnodi digwyddiadau yn Iwerddon, Cernyw, Lloegr a’r Alban hefyd: marw Sant Padrig, boddi Dungarth, brenin y Cernywiaid, dechrau teyrnasiad '
    'Edwin a marw Cenydd, brenin y Pictiaid.[[cite:g10-ac]] Mae gan Wŷr y Gogledd eu lle hefyd. Dan 573 mae’r Blwyddnodau’n cofnodi brwydr Arfderydd, a ymladdwyd rhwng meibion '
    'Eliffer a Gwenddolau fab Ceidio, lle syrthiodd Gwenddolau ac yr aeth Myrddin yn wallgof; dan 580, marw Gwrgi a Pheredur feibion Eliffer; a than 626, bedyddio Edwin, a Rhun '
    'fab Urien a’i bedyddiodd.[[cite:sa-ac]] Felly mae darllenydd y llinellau byr hyn yn cwrdd â Myrddin, Rhun fab Urien a brenhinoedd yr Hen Ogledd ochr yn ochr â seintiau a '
    'brenhinoedd Cymru, oll wedi’u hysgrifennu gan yr un llaw yn yr un Lladin plaen. Nid yw’r cofnodion byr yn cuddio dim nac yn gwenieithio i neb, ac nid ydynt yn gwastraffu '
    'geiriau ar ryfeddodau: esgyrn moel hanes y Brythoniaid ydynt, wedi’u gosod i lawr flwyddyn wrth flwyddyn.[[cite:sa-ac,g10-ac]]',
    '## Arthur yn Baddon a Chamlan',
    'Ymhlith y llinellau plaen hynny saif y ddau gofnod a wnaeth y Blwyddnodau’n enwog. Mae’r cofnod yn enwi Arthur ddwywaith. Mae ei gofnod am 516 yn sôn am Frwydr Baddon, lle '
    'y dygodd Arthur Groes ein Harglwydd Iesu Grist am dri diwrnod a thair nos ar ei ysgwyddau, a’r Brytaniaid a orfu.[[cite:g10-ac]] Mae Historia Brittonum, sy’n dod o flaen y '
    'Blwyddnodau yn yr un llawysgrif, yn adrodd i Arthur, yn ei wythfed frwydr, yng Nghastell Guinnion, ddwyn delw’r Forwyn Sanctaidd, ac mai Baddon oedd y ddeuddegfed o’i '
    'frwydrau, lle syrthiodd naw cant a deugain trwy ei law ef ei hun.[[cite:sa-hb]] Un mlynedd ar hugain wedi Baddon mae’r Blwyddnodau’n cofnodi brwydr olaf Arthur, Camlan, lle '
    'syrthiodd Arthur a Medrawd.[[cite:g28-ac]] Yn y testun hynaf darllen y cofnod hwnnw ‘Gueith camlann in qua arthur et medraut corruerunt’, ac mae’n mynd ymlaen, ‘et '
    'mortalitas in brittannia et in hibernia fuit’, a bu pla ym Mhrydain ac yn Iwerddon. Gueith yw’r hen air Cymraeg am frwydr, gwaith, yn sefyll yn y llinell '
    'Ladin.[[cite:dv-gough]] Gosododd croniclwyr Tyddewi Arthur ymhlith brenhinoedd a seintiau eu pobl eu hunain, yn ei fuddugoliaeth ac yn ei gwymp, gyda’r un geiriau plaen a '
    'roesant i Faelgwn a Gildas.[[cite:g28-ac,g10-ac]]',
    '!! cath',
    '## Cronicl Mynyw',
    'O’u darllen yn ofalus, mae’r Annales yn dangos dro ar ôl tro ble y’u cadwyd, oherwydd mae tŷ Dewi’n rhedeg drwyddynt i gyd. Dan 458 maent yn cofnodi geni ‘St. David … in the '
    'thirtieth year after Patrick left Menevia’, a than 601, yr un flwyddyn â synod Urbs Legionis a marw’r Pab Gregori, farw ‘bishop David of Moni Iudeorum’. Yn 645 daeth '
    'morthwylio gwlad Dyfed, pan losgwyd mynachlog Dewi, ac yn 810 llosgi Mynyw. Maent yn nodi marw Sadyrnfyw Hael o Fynyw yn 831, ac yn 840 mai Nobis yr esgob a '
    'lywodraethai Fynyw.[[cite:b3b-ac-mynyw]] Mae David Dumville yn disgrifio holl deulu’r croniclau hyn fel rhai sy’n tarddu o destun a gasglwyd o ffynonellau lawer ym Mynyw, '
    'Tyddewi yn Nyfed, heb fod yn hwyrach na’r ddegfed ganrif.[[cite:td2711c-dumville]] Daeth Egerton Phillimore i’r un lle ar hyd ffordd arall: mae’r sôn mynych am Dyddewi a’i '
    'hesgobion, ysgrifennodd, yn dangos mai yno y gwnaed y Blwyddnodau.[[cite:bk3b-phillimore]] Dan 873 maent yn cofnodi marw Nobis yr esgob a Meurig, fel bod esgobion Mynyw yn '
    'sefyll yn y cofnod o Ddewi ei hun hyd y nawfed ganrif.[[cite:sa-ac,b3b-ac-mynyw]]',
    '## Brenhinoedd Gwynedd a Thŷ Hywel',
    'Mae’r Blwyddnodau’n dilyn tai brenhinol mawr Cymru drwy bedwar can mlynedd. Maent yn cofnodi gwarchae’r Brenin Cadwallon yn ynys Glannauc, ei fuddugoliaeth ym Meigen, lle '
    'lladdwyd Edwin gyda’i ddau fab, a’i gwymp yn Cantscaul; yna, dan 682, pla mawr ym Mhrydain, y bu farw Cadwaladr fab Cadwallon ynddo. Dan 809 maent yn nodi marw Elfoddw, '
    'archesgob yng ngwlad Gwynedd, a than 816 maent yn adrodd sut y goresgynnodd y Saeson fynyddoedd Eryri a theyrnas Rhufoniog. Bu farw Merfyn yn 844, ac yn 880 daw brwydr '
    'Conwy, a alwodd y croniclydd yn ddial am Rodri trwy law Duw. Yn 943 lladdwyd Idwal fab Rhodri a’i fab Elisedd gan y Saeson, ac yn 950 bu farw Hywel, brenin y Brythoniaid, a '
    'elwid yn Dda. Y cofnod olaf yn y testun hynaf yw: bu farw Rhodri fab Hywel.[[cite:sa-ac,ki-ac]]',
    'Mae’r Blwyddnodau hefyd yn cadw buddugoliaethau’r Brythoniaid yn y rhyfeloedd hir ar y ffin. Dan 722 maent yn cofnodi marw Beli fab Elffin, ac i’r Brythoniaid ennill tair '
    'brwydr y flwyddyn honno, yn Hehil, yng Ngarth Maelog ac ym Mhencon. Dan 760 daw brwydr rhwng y Brythoniaid a’r Saeson, sef brwydr Henffordd, a marw Dyfnwal fab Tewdwr. Dan '
    '796 mae’r croniclydd yn nodi dyfodiad cyntaf y paganiaid ymhlith Gwyddyl y de, yr arwydd cyntaf o’r Llychlynwyr, y mae’r '
    'Blwyddnodau’n cofnodi eu cyrchoedd wedyn: anrheithio Môn gan y paganiaid duon yn 853, a’r Gogleddwyr ym Mrycheiniog, Gwent a Gwynllŵg yn 895.[[cite:sa-ac,g10-ac]] O’u darllen yn eu trefn, mae’r llinellau hyn yn adrodd hanes nad oedd angen i’r un awdur diweddarach ei ddyfeisio: y Brythoniaid yn dal eu tir eu '
    'hunain yn erbyn teyrnasoedd y Saeson a’r ysbeilwyr o’r môr, brenin ar ôl brenin, brwydr ar ôl brwydr, nes i deyrnasiadau mawr Rhodri a Hywel ddwyn y rhan fwyaf o Gymru dan '
    'un tŷ.[[cite:sa-ac,ki-ac]]',
    'Yn y llawysgrif daw cyfres o achau gyda’r Blwyddnodau, ac mae’r gyntaf ohonynt yn olrhain llinach Owain ap Hywel, mab Hywel Dda, o Gunedda, Maelgwn a Rhodri '
    'Mawr.[[cite:g10-lloyd-sea]] Daliai Lloyd fod cronicl ac achau testun A yn ddiamau wedi’u llunio yn nheyrnasiad Owain ap Hywel Dda. Fel unig etifedd Cadell ap Rhodri a hen '
    'linach Dyfed, aeth Owain i drafferth arbennig i gadw cofnod parhaol o’i hawliau, a bwriad y cronicl oedd adrodd hanes y bobl a enwir yn ei achau.[[cite:g10-lloyd-sea]] Mae '
    'achau eraill yn yr un llyfr yn mynd yn ôl ymhellach eto: olrheinir llinach Dyfed drwy Maxim Guletic, Macsen Wledig, at Gystennin Fawr ac at Elen, a aeth allan o Brydain i '
    'geisio croes Crist hyd Gaersalem.[[cite:an-harleian]] Felly mae’r Blwyddnodau a’r achau gyda’i gilydd yn gosod tŷ Hywel mewn hanes a redai’n ôl at yr ymerawdwyr.',
    '!! v32b-harley',
    'Mae cofnod coll yn helpu i ddyddio’r gwaith. Sylwodd Egerton Phillimore, a argraffodd y testun hynaf yn 1888, fod y blynyddoedd wedi’u hysgrifennu cyn belled â 977, ond '
    'mai’r digwyddiad olaf yw marw Rhodri ab Hywel Dda yn 954. Gadewir brwydr Llanrwst, a ymladdwyd y flwyddyn nesaf un, 955, rhwng meibion Idwal a meibion Hywel Dda, allan gan groniclydd a safai '
    'gyda theulu Hywel, a dengys y tawelwch hwnnw, dadleuai Phillimore, i’r Annales gael eu gorffen yn 954 neu 955. Argraffodd yr Annales a’r achau gyda’i gilydd am mai yn yr un '
    'llawysgrif hon yn unig y ceir y ddau, am iddynt gael eu llunio yr un pryd a chan yr un person yn ei farn ef, ac am fod y ddau’n ymdrin â’r un bobl a’r un '
    'digwyddiadau.[[cite:td2711c-phil-make]] Darllenodd J. E. Lloyd yr un cynllun o’r pen arall: lluniwyd testun A o’r annalau a gedwid yn Nhyddewi, a’i fwriadu i redeg hyd y '
    'flwyddyn 977, bwriad na chyflawnwyd yn llwyr.[[cite:g10-lloyd-sea]]',
    '## Llyfr a Deithiodd',
    'Daeth yr Annales i lawr atom mewn mwy nag un fersiwn. Cedwir yr hynaf, testun A, gyda’r achau Cymreig hynaf yn Llawysgrif Harley 3859, mewn copi a wnaed yn ddiweddarach na’r '
    'testun ei hun.[[cite:g10-lloyd-sea]] Dangosodd Phillimore fod yr Annales yn rhan o’r ychwanegiadau hir at un o’r copïau hynaf o Hanes y Brythoniaid, fel pe bai copïydd am '
    'barhau’r hanes hwnnw.[[cite:td2711c-phil-make]] Nid oedd y copïydd yn medru’r Gymraeg, ac felly, wrth gopïo lythyren wrth lythyren, cadwodd hen ffurfiau’r enwau Cymraeg '
    'ymhell yn hŷn na’i ddydd ei hun; mae’r llawysgrif ei hun fwy na chanrif yn ddiweddarach na llunio’r Annales.[[cite:bk3b-phillimore]] Bu taith hir gan y llawysgrif sy’n eu '
    'cadw. Mae Lloyd yn nodi i Harley 3859 berthyn ar un adeg i abaty Montauban yn ne Ffrainc, a’i bod wedi’i chopïo o lyfr hŷn yn y llaw Hiberno-Sacsonaidd o ddiwedd y ddegfed '
    'ganrif, gyda’r enwau Cymraeg i gyd yn eu ffurf Hen Gymraeg. Galwodd hi’n ‘a tenth-century contribution to the history of Wales’, ei hannales a’i hachau’n ‘of high '
    'value’.[[cite:f21c-lloyd1-annals]] Ychwanega Dumville iddi fod yn yr Eidal o’r bedwaredd ganrif ar ddeg hyd ddechrau’r ddeunawfed.[[cite:td2711c-dumville]]',
    '## Y Blwyddnodau’n Tyfu yng Nghymru',
    'Parhâi’r fersiynau diweddarach i dyfu yng Nghymru ei hun. Mae testun B, yr Annales o greu’r byd hyd 1286, yn yr Archifau Cenedlaethol, MS E 164/1. Fe’i hysgrifennwyd '
    'ddiwedd y drydedd ganrif ar ddeg, ac mae cofnod Mynachlogydd Cymru yn cysylltu ei lunio ag Abaty Castell-nedd.[[cite:g10-mw-neath]] Darllenai Lloyd ef ochr yn ochr â thestun '
    'C, ac o’r ddau hynny, gyda’r Brut, y cymerodd farw Gruffudd ab Owain, brenin Gŵyr, a laddwyd gan wŷr Ceredigion yn 935.[[cite:g10-lloyd-sea]] Mae fersiwn arall, y Cronica de '
    'Wallia, yn Llyfrgell Eglwys Gadeiriol Caerwysg, MS 3514. Mae Mynachlogydd Cymru yn gosod ei lunio yn Abaty Hendy-gwyn ddiwedd y drydedd ganrif ar ddeg, ac mae’n rhychwantu’r '
    'blynyddoedd 1190 hyd 1266.[[cite:g10-mw-whitland]] Wrth ymyl marw Maelgwn yn y farwolaeth fawr yn 547, mae testun B, o tua 1300 ac yn gysylltiedig â Chastell-nedd, yn '
    'ychwanegu geiriau Cymraeg: ‘hir hun wailgun en llis Ros’, a ‘tunc fuit lallwelen’, yna y bu’r fad felen.[[cite:dv-gough]]',
    '## Mewn Print',
    'Daeth y Blwyddnodau i brint yn y bedwaredd ganrif ar bymtheg. Argraffwyd eu rhan cyn y Goresgyniad Normanaidd gyntaf yn 1848 yn y Monumenta Historica Britannica, dan Henry '
    'Petrie, a golygodd John Williams ab Ithel y cyfan ar gyfer y Rolls Series yn 1860, fel cwblhau’r hyn a ddechreuwyd yno.[[cite:ai-annales,td2711c-dumville]] Ganed Ab Ithel yn '
    'Nhy-nant, Llangynhafal, ar 7 Ebrill 1811, a chafodd ei addysg yng Ngholeg Iesu, Rhydychen; bu’n rheithor Llanymawddwy, yn un o sylfaenwyr Archaeologia Cambrensis yn 1846 ac '
    'yn drefnydd Eisteddfod fawr Llangollen yn 1858, offeiriad o wladgarwch llwyr. Galwodd hwy, wrth olygu’r Annales yn 1860, yn ‘perhaps, the oldest chronicle of Welsh '
    'affairs’.[[cite:ei-dwb-abithel,ai-annales]] Roedd yr argraffiadau cyntaf hynny wedi cymysgu’r testun hynaf â dau gronicl llawer diweddarach, a guddiai ei wir '
    'natur.[[cite:td2711c-phil-make]] Felly argraffwyd y testun hynaf, o lawysgrif Harley 3859, ar ei ben ei hun yn Y Cymmrodor yn 1888 gan Phillimore, mewn argraffiad manwl '
    'iawn, ac yn 1900 argraffodd J. E. Lloyd y testunau diweddarach ochr yn ochr.[[cite:g10-lloyd1,g10-ac,td2711c-dumville]]',
    'O ysgrifwyr Mynyw yn nheyrnasiad Owain ap Hywel Dda i fynaich Castell-nedd a Hendy-gwyn, cadwodd y Cymry eu cofnod eu hunain o’u blynyddoedd eu hunain. Mewn ychydig gannoedd '
    'o linellau byr mae Blwyddnodau Cymru yn dal geni Dewi, buddugoliaeth Arthur yn Baddon a’i gwymp yng Nghamlan, marw Maelgwn, brwydrau Gwŷr y Gogledd, rhyfeloedd Cadwallon, '
    'marw Merfyn a Hywel Dda, a’r llinell olaf am Rodri fab Hywel yn 954. Hwy yw’r blwyddnodau Cymreig hynaf sydd wedi goroesi, a theithiodd y copi sy’n eu cadw, a wnaed tua 1100, i '
    'Ffrainc a’r Eidal ac o’r diwedd i Lundain, lle cedwir Harley 3859 o hyd yn y Llyfrgell Brydeinig. Saif hanesion diweddarach Cymru gynnar, o’r Brut hyd ysgolheigion y bedwaredd ganrif ar bymtheg, '
    'ar y geiriau plaen hyn, a osodwyd i lawr flwyddyn wrth flwyddyn yn nhŷ Dewi. Gyda hwy, saif enwau, brwydrau a '
    'blynyddoedd canrifoedd cyntaf Cymru yn glir.[[cite:bk3b-phillimore,sa-ac,td2711c-dumville]]'])

WOVEN["event:The Red Book of Hergest"] = dict(
    en=[   'Around 1400 the scribe Hywel Fychan ap Hywel Goch of Buellt, with two other scribes, wrote a great book of Welsh learning for his patron Hopcyn ap Tomas. It runs to 362 '
    'leaves.[[cite:g31-mj-redbook-scribe,g11-rhyddiaith-redbook,g19-evans-redbook]]',
    '|| Written | Around 1400',
    '|| Scribe | Hywel Fychan ap Hywel Goch of Buellt',
    '|| Kept | Jesus College, Oxford (MS 111)',
    '## A Book for Hopcyn ap Tomas',
    'The story of the Red Book begins in the house of a patron of the poets in the south. Jesus College, Oxford, which owns the book, records that three scribes worked together '
    'to make it for their patron Hopcyn ap Tomas ab Einion, of Ynysforgan near Swansea, and that it was written on vellum around 1400.[[cite:g3b7-jesus-redbook]] The chief of the '
    'three was Hywel Fychan, son of Hywel Goch, of Buellt in the upper Wye valley, and the bulk of the writing falls between about 1375 and '
    '1425.[[cite:g31-mj-redbook-scribe,g19-mj-redbook]] Hopcyn was born about 1330, the son of Tomas ab Einion, and lived at Ynysdawy in the parish of '
    'Llangyfelach.[[cite:bk-hopcyn-dwb]] No fewer than five awdlau to him are in the book, by Llywelyn Goch ap Meurig Hen, Dafydd y Coed, Madog Dwygraig, Meurig ab Iorwerth and '
    'Ieuan Llwyd ab y Gargam.[[cite:g19-evans-redbook,bk-hopcyn-dwb]] The odes show that Hopcyn was not only one of the chief patrons of the poets of the south but a man who '
    'cared for their craft and collected Welsh manuscripts.[[cite:bk-hopcyn-dwb]]',
    'Hopcyn’s learning was famous in his own day. In July 1403, at Carmarthen, Owain Glyndŵr himself sought him out to learn what the old prophecies foretold, for Hopcyn was '
    'known as a ‘Maister of Brut’, an authority on the old prophecies.[[cite:bk-hopcyn-dwb,gl-ogs-1403]] The book made for him is the library of such a man: the histories of the Britons from Troy to the last '
    'princes, the prophecies of Myrddin, the old poems and the stories, written out in one great volume so that nothing of the learning of the Cymry should be lost. That Owain '
    'turned to the owner of such a book, in the very years when the Red Book was being written, shows how closely the old history and the hopes of the nation were bound together '
    'at the end of the fourteenth century.[[cite:bk-hopcyn-dwb,g19-mj-redbook]] Hywel Fychan’s own hand can be followed through the volume: the Cardiff University catalogue of '
    'the book gives him most of its middle, from folio 122 to folio 253 with few breaks, and so the stories of the Mabinogion are his work. His link with Hopcyn is written in his '
    'own words, for in another book he copied, now Philadelphia 8680, Hywel Fychan names Hopcyn in his closing note, writing that he made it at the command of his master. Beside the awdlau to Hopcyn, the Red Book also holds '
    'a poem to his son, Tomas ap Hopcyn.[[cite:g19-rhyddiaith-redbook-en,g11-rhyddiaith-redbook,g31-mj-redbook-scribe]]',
    '## A Library in One Book',
    'What the three scribes made was, in J. Gwenogvryn Evans’s words, ‘a fairly good mediaeval Welsh library’ in a single binding: the largest vellum manuscript in Welsh, 362 '
    'folios written in two columns.[[cite:g19-evans-redbook]] Daniel Huws calls it ‘by far the heaviest of the medieval books in Welsh, the largest in its dimensions … and the '
    'thickest’, and it has been called ‘the richest single manuscript compilation of medieval Welsh literature’.[[cite:g19-rhyddiaith-redbook-en]] Its leaves measure 13 by 8½ '
    'inches, and its columns are numbered from 1 to 1442. It holds a very great part of the Welsh literature in being about 1400; its chief omissions are the laws, the older '
    'poetry and the works of Dafydd ap Gwilym.[[cite:bk3b-evans-red]] The book opens with history. Dares Phrygius, the story of Troy, fills columns 1 to 30; the history of the '
    'kings of the Britons, Ystorya Brenhined y Brytanyeit, runs from column 31 to 230; and from column 230 to 376 comes Brut y Tywysogion, the Chronicle of the Princes, whose '
    'first words count ‘four score years and six hundred from the age of Christ’.[[cite:bk3b-evans-red,nlw-chronicle]]',
    'The history of the kings ends in the Red Book with Geoffrey’s own farewell: the kings who came after in Wales he leaves to Caradog of Llancarfan, his fellow student, and the '
    'kings of the English to William of Malmesbury and Henry of Huntingdon, who should keep silent about the kings of the Britons, since they had not the book that Walter, '
    'archdeacon of Oxford, translated.[[cite:bk3b-ithel-preface]] Then the chronicle of the princes takes up the story, so that in one book a reader could go from Troy to the '
    'last princes of Wales without a break. Beside the histories it holds all eleven texts of the Mabinogion, including Breuddwyd Rhonabwy, the elegy for Llywelyn ap Gruffudd, '
    'the poems of Heledd, Brut y Brenhinedd, Ystorya Dared, the stories of Charlemagne, the Triads, a grammar for the bards and a collection of Welsh '
    'proverbs.[[cite:g11-rhyddiaith-redbook,me-elegy-dwb,g10-nation-heledd,g19-rhyddiaith-redbook-en,g19-mj-redbook]] There too are the englynion of Llywarch Hen and the poems of '
    'Myrddin.[[cite:g19-mj-redbook,ps-llywarch]]',
    '!! cols',
    'The pages themselves are handsome. Each is written in two columns of 36 to 52 lines, in the rounded book hands of the late fourteenth century, with large initials in red '
    'ink, some of them with faces or fish drawn into the letters, and line drawings in the margins. Beside the famous texts stand many that are less known today: the Seven Sages '
    'of Rome, the romance of Bown of Hampton, Amlyn and Amig, an image of the world, a book of husbandry, the prophecy of the Sibyl, a list of the cantrefi and commotes of Wales, '
    'Brut y Saeson and the Grammar of the Chief Poets. Daniel Huws judged that the patron chose the classics of Welsh literature and left out the law and the religious texts, '
    'which he had already.[[cite:g19-rhyddiaith-redbook-en]] That choice is why the book reads as a library of the best: history, story, poetry and learning, chosen by a man who '
    'knew what he wanted kept for those who came after.',
    'The book also keeps some five hundred remedies of the Physicians of Myddfai. The first of them, Rhiwallon, was physician to Rhys Gryg, and the old account holds that his '
    'descendants carried on his work in an unbroken line until the eighteenth century.[[cite:g06-nbgw-myddfai,g19-rhyddiaith-redbook-en]] Jesus College counts these herbal '
    'remedies among the treasures of the book, beside the Mabinogion, the history of the kings of Britain and the works of the Poets of the Princes, and it names the Red Book as '
    'one of the Four Ancient Books of Wales.[[cite:g3b7-jesus-redbook]] The other three are the Black Book of Carmarthen, the Book of Aneirin and the Book of Taliesin, and the '
    'National Library of Wales once brought all four together in one exhibition, ‘Welsh Icons United’.[[cite:e5-nlw-4books]] Of the four, the Red Book is the latest and by far '
    'the largest, and it alone keeps the prose stories together with the chronicles, the poetry and the learning of the physicians, so that it is the nearest thing to a whole '
    'library of medieval Wales in one volume.[[cite:g19-evans-redbook,g19-rhyddiaith-redbook-en]]',
    '## Hergest and the Vaughans',
    'The book takes its name from Hergest in Herefordshire, its old home. After Hopcyn’s day it passed to the Vaughan family of Hergest Court, near Kington, and it was there, in '
    'the sixteenth century, that it was first described as ‘Llyfr Coch Hergest’, the Red Book of Hergest.[[cite:g19-evans-redbook,g3b7-jesus-redbook]] It lived for generations in '
    'a house that was itself a centre of Welsh poetry. The first of the Vaughans to live at Hergest was Thomas ap Roger Vaughan, son of Roger Vaughan of Bredwardine and of '
    'Gwladys, daughter of Dafydd Gam. He was constable of Huntington castle, some two miles from Hergest, in 1422. When he fell at Edgecote in 1469, Lewys Glyn Cothi wrote '
    'elegies for him, and his body was brought home to Kington, where his widow raised an alabaster tomb that still survives.[[cite:f12c-dwb-vaughan-hergest]]',
    '!! v32b-hergest',
    'His heir Watkin Vaughan kept up the tradition that made Hergest a resort of the greatest Welsh poets of the fifteenth century, and for three generations Welsh culture found '
    'a home there. Tudur Penllyn praised Watkin as a constable on the banks of both Vyrnwy and Wye. At Hergest were kept both the Red Book and the White Book of Hergest, largely '
    'the work of Lewys Glyn Cothi in the Dictionary’s account.[[cite:f12c-dwb-vaughan-hergest]] Lewys left his mark in the Red Book too, for four columns of it are, in Evans’s '
    'judgement, in the hand of the poet himself.[[cite:g19-evans-redbook]] The book came to the Vaughans through the wars of the fifteenth century. Hopcyn ap Rhys, who had stood '
    'by Jasper Tudor, forfeited it in 1465 to the Vaughans of Tretower, and from about that year it was kept at Hergest Court, where it stayed until about the middle of the '
    'sixteenth century.[[cite:g19-rhyddiaith-redbook-en]] A great poet writing in the great book of the house where he was welcomed: few things show better how the poets and the '
    'gentry of the March kept the learning of the Cymry alive together in the century after Glyndŵr.[[cite:f12c-dwb-vaughan-hergest,g19-evans-redbook]]',
    '## The Road to Oxford',
    'From Hergest the book travelled through the hands of some of the great men of Wales and the March. William Salesbury, the translator of the New Testament into Cymraeg, saw '
    'it about 1565 to 1568 with Sir Henry Sidney at Ludlow, and by the early seventeenth century it was with the Mansels of Margam, so that the book came home at last to '
    'Glamorgan, not far from Hopcyn’s own country.[[cite:g19-rhyddiaith-redbook-en]] It was lent to the Glamorgan antiquary Thomas Wilkins the elder, rector of St Mary Church, and after '
    'his death in 1699 his son, also called Thomas Wilkins, of Llanblethian, presented it to Jesus College, Oxford, on 17 February '
    '1701.[[cite:g19-rhyddiaith-redbook-en,g19-evans-redbook,g31-mj-redbook-scribe,n197-dwb-wilkins,g3b7-jesus-redbook]] It did not reach the college shelves at once. In February '
    '1701 Edward Lhuyd paid to have it bound, and it stayed among his books for years afterwards; in 1714 Wilkins set down in writing that Lhuyd could claim no title to '
    'it.[[cite:g19-evans-redbook]] Once in the college it was kept in the Fellows’ Library, and there it stayed until 1886, when the college decided to deposit it in the Bodleian '
    'Library so that scholars could reach it more easily.[[cite:g3b7-jesus-redbook]] Today it is strongly bound in red morocco, a binding made in 1851, the red cover that suits '
    'its old name.[[cite:g19-evans-redbook,g3b7-jesus-redbook]]',
    '## The Scholars and the Mabinogion',
    'In Oxford the book became a quarry for the scholars who brought old Welsh poetry back to life. Evan Evans, Ieuan Fardd, a pupil of Lewis Morris and a friend of Goronwy Owen, '
    'spent three months at Oxford early in 1757 copying Welsh poetry from the Red Book of Hergest. From that work came his Some Specimens of the Poetry of the Antient Welsh Bards '
    'in 1764, which made his name: a systematic and remarkably successful effort to interpret the poets of the Age of the Princes.[[cite:pv-ieuan-dwb]] The texts of the '
    'Mabinogion went out into the world from these same pages. Lady Charlotte Guest, wife of the Dowlais ironmaster, began to learn Middle Welsh within days of coming to Dowlais, '
    'and with the help of Carnhuanawc and Tegid she transcribed and translated the medieval texts of the Mabinogion, drawing chiefly on the Red Book of Hergest. Her edition also '
    'included material from other manuscripts.[[cite:pi-cguest-dwb]]',
    '!! v32b-culhwch',
    'Her journal for 30 November 1837 records that Mr Justice Bosanquet had lent her, through Tegid, his copy of the Red Book. Tegid copied one text at a time in modern spelling '
    'for her to translate. The work was printed by W. Rees of Llandovery in seven parts between 1838 and 1849 and bound in three volumes, and Tennyson told one of her daughters '
    'that it was the first book he read after his marriage, and that it inspired his Idylls of the King.[[cite:g13-phillips-guest]] The first part, The Lady of the Fountain, '
    'appeared in 1838, and eleven years later the collected stories came out as The Mabinogion in a lavishly illustrated edition. Sioned Davies writes that since that achievement '
    'the stories have ‘taken on a life of their own, and earned their place on the European and world stage’.[[cite:pi-cguest-dwb]] So the pages that Hywel Fychan wrote at the '
    'end of the fourteenth century reached readers in every land, in English as well as in the Cymraeg of their first making.',
    '## Letter by Letter, Page by Page',
    'Last came the scholars who printed the book exactly as its scribes had written it. John Gwenogvryn Evans of Llanybydder, inspired by the lectures of John Rhŷs at Oxford, set '
    'out to study and transcribe the Red Book of Hergest. From that came a series of diplomatic editions, among them The Text of the Mabinogion in 1887 and The Text of the Bruts '
    'in 1890.[[cite:b3c-dwb-gwenogvryn]] In 1911 he printed all the poetry of the manuscript, letter by letter and column by column.[[cite:rb-evans]] In this century the book has '
    'gone further still. It belongs to Jesus College, Oxford, and its pages can be seen on Digital Bodleian, where any reader in the world can turn its '
    'leaves.[[cite:g11-bodleian-redbook,g19-evans-redbook,g3b7-jesus-redbook]] The college keeps raising money to photograph its old manuscripts and make the pictures freely '
    'available, so the book that once lay in a single house in the March is now open to all.[[cite:g3b7-jesus-redbook]]',
    'The Red Book of Hergest gathers the whole story of the Cymry between two covers. It was written for Hopcyn ap Tomas, the ‘Maister of Brut’ whom Owain Glyndŵr consulted, by '
    'Hywel Fychan of Buellt and his fellow scribes; it was treasured for three generations by the Vaughans of Hergest, where Lewys Glyn Cothi wrote in its columns; it came by '
    'Thomas Wilkins of Llanblethian to Jesus College; and from its pages Ieuan Fardd, Lady Charlotte Guest and Gwenogvryn Evans gave the poetry of the princes and the stories of '
    'the Mabinogion back to the nation and to the world. Troy and the kings of the Britons, the princes and their poets, the physicians of Myddfai and the proverbs of the people '
    'all stand in it still, in the hand of the men who wrote them down around 1400. More than six hundred years after Hywel Fychan laid down his pen, the Red Book stands beside '
    'the Black Book of Carmarthen, the Book of Aneirin and the Book of Taliesin as one of the Four Ancient Books of Wales, and it remains the fullest witness to what the Cymry of '
    'the Middle Ages read, sang and remembered.[[cite:g19-evans-redbook,bk-hopcyn-dwb,f12c-dwb-vaughan-hergest,pi-cguest-dwb,e5-nlw-4books]]'],
    cy=[   'Tua 1400 ysgrifennodd y copïydd Hywel Fychan ap Hywel Goch o Fuellt, gyda dau gopïydd arall, lyfr mawr o ddysg Gymraeg i’w noddwr Hopcyn ap Tomas. Mae’n 362 o '
    'ddalennau.[[cite:g31-mj-redbook-scribe,g11-rhyddiaith-redbook,g19-evans-redbook]]',
    '|| Ysgrifennwyd | Tua 1400',
    '|| Copïydd | Hywel Fychan ap Hywel Goch o Fuellt',
    '|| Fe’i cedwir | Coleg Iesu, Rhydychen (llsgr. 111)',
    '## Llyfr i Hopcyn ap Tomas',
    'Mae hanes y Llyfr Coch yn dechrau yn nhŷ un o noddwyr y beirdd yn y De. Mae Coleg Iesu, Rhydychen, sydd biau’r llyfr, yn cofnodi i dri chopïydd gydweithio i’w wneud i’w '
    'noddwr Hopcyn ap Tomas ab Einion, o Ynysforgan ger Abertawe, ac iddo gael ei ysgrifennu ar femrwn tua 1400.[[cite:g3b7-jesus-redbook]] Pennaf y tri oedd Hywel Fychan, mab '
    'Hywel Goch, o Fuellt yn nyffryn uchaf Gwy, ac mae corff yr ysgrifennu rhwng tua 1375 a 1425.[[cite:g31-mj-redbook-scribe,g19-mj-redbook]] Ganed Hopcyn tua 1330, yn fab i '
    'Domas ab Einion, a thrigai yn Ynysdawy ym mhlwyf Llangyfelach.[[cite:bk-hopcyn-dwb]] Mae dim llai na phum awdl iddo yn y llyfr, gan Lywelyn Goch ap Meurig Hen, Dafydd y '
    'Coed, Madog Dwygraig, Meurig ab Iorwerth ac Ieuan Llwyd ab y Gargam.[[cite:g19-evans-redbook,bk-hopcyn-dwb]] Mae’r awdlau’n dangos bod Hopcyn nid yn unig yn un o brif '
    'noddwyr beirdd y De ond hefyd yn ŵr a ymddiddorai yn eu celfyddyd ac a gasglai lawysgrifau Cymraeg.[[cite:bk-hopcyn-dwb]]',
    'Roedd dysg Hopcyn yn enwog yn ei ddydd ei hun. Ym mis Gorffennaf 1403, yng Nghaerfyrddin, ceisiodd Owain Glyndŵr ei hun ef i glywed beth a ragwelai’r hen broffwydoliaethau, '
    'oherwydd adwaenid Hopcyn fel ‘Maister of Brut’, awdurdod ar yr hen broffwydoliaethau.[[cite:bk-hopcyn-dwb,gl-ogs-1403]] Llyfrgell gŵr felly yw’r llyfr a wnaed iddo: hanesion y Brythoniaid o Droea hyd y '
    'tywysogion olaf, proffwydoliaethau Myrddin, yr hen gerddi a’r straeon, wedi’u hysgrifennu mewn un gyfrol fawr fel na chollid dim o ddysg y Cymry. Mae’r ffaith i Owain droi '
    'at berchennog llyfr o’r fath, yn yr union flynyddoedd pan oedd y Llyfr Coch yn cael ei ysgrifennu, yn dangos mor glòs y rhwymwyd yr hen hanes a gobeithion y genedl ar '
    'ddiwedd y bedwaredd ganrif ar ddeg.[[cite:bk-hopcyn-dwb,g19-mj-redbook]] Gellir dilyn llaw Hywel Fychan ei hun drwy’r gyfrol: mae catalog Prifysgol Caerdydd o’r llyfr yn '
    'rhoi iddo’r rhan fwyaf o’i ganol, o ffolio 122 hyd ffolio 253 heb lawer o fylchau, ac felly ei waith ef yw straeon y Mabinogion. Mae ei gyswllt â Hopcyn wedi’i ysgrifennu yn '
    'ei eiriau ei hun, oherwydd mewn llyfr arall a gopïodd, Philadelphia 8680 heddiw, mae Hywel Fychan yn enwi Hopcyn yn ei nodyn olaf, gan ddweud iddo ei wneud ar arch a gorchymyn ei feistr. Wrth ymyl yr awdlau i Hopcyn, mae’r Llyfr Coch hefyd yn cadw '
    'cerdd i’w fab, Tomas ap Hopcyn.[[cite:g19-rhyddiaith-redbook-en,g11-rhyddiaith-redbook,g31-mj-redbook-scribe]]',
    '## Llyfrgell mewn Un Llyfr',
    'Yr hyn a wnaeth y tri chopïydd oedd, yng ngeiriau J. Gwenogvryn Evans, ‘a fairly good mediaeval Welsh library’ mewn un rhwymiad: y llawysgrif femrwn fwyaf yn Gymraeg, 362 o '
    'ffolios wedi’u hysgrifennu mewn dwy golofn.[[cite:g19-evans-redbook]] Geilw Daniel Huws ef o bell ffordd y trymaf o lyfrau canoloesol Cymraeg, y mwyaf ei faint a’r '
    'trwchusaf, ac fe’i galwyd y casgliad unigol cyfoethocaf o lenyddiaeth Gymraeg yr Oesoedd Canol.[[cite:g19-rhyddiaith-redbook-en]] Mae ei ddalennau’n mesur 13 wrth 8½ '
    'modfedd, a rhifir ei golofnau o 1 hyd 1442. Mae’n cadw rhan fawr iawn o’r llenyddiaeth Gymraeg a oedd mewn bod tua 1400; y prif fylchau yw’r cyfreithiau, yr hen farddoniaeth '
    'a gwaith Dafydd ap Gwilym.[[cite:bk3b-evans-red]] Mae’r llyfr yn agor â hanes. Mae Dares Phrygius, hanes Troea, yn llenwi colofnau 1 i 30; mae hanes brenhinoedd y '
    'Brythoniaid, Ystorya Brenhined y Brytanyeit, yn rhedeg o golofn 31 hyd 230; ac o golofn 230 hyd 376 daw Brut y Tywysogion, a’i eiriau cyntaf yn cyfrif pedwar ugain mlynedd a '
    'chwe chant o oed Crist.[[cite:bk3b-evans-red,nlw-chronicle]]',
    'Mae hanes y brenhinoedd yn diweddu yn y Llyfr Coch â ffarwél Sieffre ei hun: mae’n gadael y brenhinoedd a ddaeth wedyn yng Nghymru i Garadog o Lancarfan, ei gyd-fyfyriwr, a '
    'brenhinoedd y Saeson i William o Malmesbury a Henry o Huntingdon, a ddylai dewi am frenhinoedd y Brythoniaid, gan nad oedd ganddynt y llyfr a gyfieithodd Walter, archddiacon '
    'Rhydychen.[[cite:bk3b-ithel-preface]] Yna mae cronicl y tywysogion yn cydio yn yr hanes, fel y gallai darllenydd mewn un llyfr fynd o Droea hyd dywysogion olaf Cymru heb '
    'fwlch. Yn ogystal â’r hanesion mae ynddo un stori ar ddeg y Mabinogion, gan gynnwys Breuddwyd Rhonabwy, y farwnad i Lywelyn ap Gruffudd, canu Heledd, Brut y Brenhinedd, '
    'Ystorya Dared, hanesion Siarlymaen, y Trioedd, gramadeg y beirdd a chasgliad o ddiarhebion '
    'Cymraeg.[[cite:g11-rhyddiaith-redbook,me-elegy-dwb,g10-nation-heledd,g19-rhyddiaith-redbook-en,g19-mj-redbook]] Yno hefyd mae englynion Llywarch Hen a cherddi '
    'Myrddin.[[cite:g19-mj-redbook,ps-llywarch]]',
    '!! cols',
    'Mae’r tudalennau eu hunain yn hardd. Ysgrifennwyd pob un mewn dwy golofn o 36 i 52 llinell, yn llawysgrifen grwn llyfrau diwedd y bedwaredd ganrif ar ddeg, gyda '
    'phriflythrennau mawr mewn inc coch, rhai ag wynebau neu bysgod wedi’u tynnu i mewn i’r llythrennau, a lluniau llinell ar yr ymylon. Wrth ochr y testunau enwog saif llawer '
    'sy’n llai adnabyddus heddiw: Saith Doethion Rhufain, rhamant Bown o Hamtwn, Amlyn ac Amig, Delw’r Byd, llyfr hwsmonaeth, Proffwydoliaeth Sibli Ddoeth, rhestr o gantrefi a '
    'chymydau Cymru, Brut y Saeson a Gramadeg y Penceirddiaid. Barnai Daniel Huws i’r noddwr ddewis clasuron llenyddiaeth Gymraeg a gadael allan y gyfraith a’r testunau '
    'crefyddol, a oedd ganddo eisoes.[[cite:g19-rhyddiaith-redbook-en]] Y dewis hwnnw sy’n gwneud i’r llyfr ddarllen fel llyfrgell o’r goreuon: hanes, stori, barddoniaeth a dysg, '
    'wedi’u dewis gan ŵr a wyddai beth a fynnai ei gadw i’r rhai a ddeuai ar ei ôl.',
    'Mae’r llyfr hefyd yn cadw rhyw bum cant o feddyginiaethau Meddygon Myddfai. Y cyntaf ohonynt, Rhiwallon, oedd meddyg Rhys Gryg, a dywed yr hen hanes i’w ddisgynyddion gynnal '
    'ei waith mewn llinach ddi-dor hyd y ddeunawfed ganrif.[[cite:g06-nbgw-myddfai,g19-rhyddiaith-redbook-en]] Mae Coleg Iesu yn cyfrif y meddyginiaethau llysieuol hyn ymhlith '
    'trysorau’r llyfr, ochr yn ochr â’r Mabinogion, hanes brenhinoedd Prydain a gwaith Beirdd y Tywysogion, ac mae’n enwi’r Llyfr Coch yn un o Bedwar Llyfr Hynafol '
    'Cymru.[[cite:g3b7-jesus-redbook]] Y tri arall yw Llyfr Du Caerfyrddin, Llyfr Aneirin a Llyfr Taliesin, a daeth Llyfrgell Genedlaethol Cymru â’r pedwar ynghyd unwaith mewn un '
    'arddangosfa, ‘Welsh Icons United’.[[cite:e5-nlw-4books]] O’r pedwar, y Llyfr Coch yw’r diweddaraf a’r mwyaf o bell ffordd, a dim ond ef sy’n cadw’r straeon rhyddiaith ynghyd '
    'â’r croniclau, y farddoniaeth a dysg y meddygon, fel mai ef yw’r peth agosaf at lyfrgell gyfan o Gymru’r Oesoedd Canol mewn un '
    'gyfrol.[[cite:g19-evans-redbook,g19-rhyddiaith-redbook-en]]',
    '## Hergest a’r Fychaniaid',
    'Cafodd y llyfr ei enw o Hergest yn swydd Henffordd, ei hen gartref. Wedi dyddiau Hopcyn aeth i deulu’r Fychaniaid yn Llys Hergest, ger Ceintun, ac yno, yn yr unfed ganrif ar '
    'bymtheg, y disgrifiwyd ef gyntaf fel ‘Llyfr Coch Hergest’.[[cite:g19-evans-redbook,g3b7-jesus-redbook]] Bu’n byw am genedlaethau mewn tŷ a oedd ei hun yn ganolfan '
    'barddoniaeth Gymraeg. Y cyntaf o’r Fychaniaid i fyw yn Hergest oedd Tomas ap Rhosier Fychan, mab Rhosier Fychan o Fredwardin a Gwladys, merch Dafydd Gam. Roedd yn gwnstabl '
    'castell Huntington, tua dwy filltir o Hergest, yn 1422. Pan syrthiodd ym Mrwydr Edgecote yn 1469, canodd Lewys Glyn Cothi farwnadau iddo, a dygwyd ei gorff adref i Geintun, '
    'lle cododd ei weddw feddrod alabaster sy’n goroesi o hyd.[[cite:f12c-dwb-vaughan-hergest]]',
    '!! v32b-hergest',
    'Cadwodd ei etifedd Watcyn Fychan y traddodiad a wnaeth Hergest yn gyrchfan i feirdd Cymraeg mwyaf y bymthegfed ganrif, ac am dair cenhedlaeth cafodd diwylliant Cymru gartref '
    'yno. Canmolodd Tudur Penllyn Watcyn fel cwnstabl ar lannau Efyrnwy a Gwy. Yn Hergest cedwid Llyfr Coch Hergest a Llyfr Gwyn Hergest, gwaith Lewys Glyn Cothi gan mwyaf yn ôl '
    'y Bywgraffiadur.[[cite:f12c-dwb-vaughan-hergest]] Gadawodd Lewys ei ôl ar y Llyfr Coch hefyd, oherwydd mae pedair colofn ohono, ym marn Evans, yn llaw’r bardd ei '
    'hun.[[cite:g19-evans-redbook]] Daeth y llyfr i’r Fychaniaid drwy ryfeloedd y bymthegfed ganrif. Fforffedodd Hopcyn ap Rhys, a safodd gyda Siasbar Tudur, ef yn 1465 i '
    'Fychaniaid Tretŵr, ac o tua’r flwyddyn honno fe’i cadwyd yn Llys Hergest, lle’r arhosodd hyd tua chanol yr unfed ganrif ar bymtheg.[[cite:g19-rhyddiaith-redbook-en]] Bardd '
    'mawr yn ysgrifennu yn llyfr mawr y tŷ lle câi groeso: prin fod dim sy’n dangos yn well sut y cadwodd beirdd a bonedd y Mers ddysg y Cymry’n fyw gyda’i gilydd yn y ganrif '
    'wedi Glyndŵr.[[cite:f12c-dwb-vaughan-hergest,g19-evans-redbook]]',
    '## Y Ffordd i Rydychen',
    'O Hergest teithiodd y llyfr drwy ddwylo rhai o wŷr mawr Cymru a’r Mers. Gwelodd William Salesbury, cyfieithydd y Testament Newydd i’r Gymraeg, ef tua 1565 i 1568 gyda Syr '
    'Henry Sidney yn Llwydlo, ac erbyn dechrau’r ail ganrif ar bymtheg roedd gyda Manseliaid Margam, fel y daeth y llyfr adref o’r diwedd i Forgannwg, heb fod ymhell o wlad '
    'Hopcyn ei hun.[[cite:g19-rhyddiaith-redbook-en]] Fe’i benthyciwyd i’r hynafiaethydd o Forgannwg Thomas Wilkins yr hynaf, rheithor Llan-fair, ac wedi ei farw yn 1699 rhoddodd ei '
    'fab, Thomas Wilkins arall, o Lanfleiddan, ef i Goleg Iesu, Rhydychen, ar 17 Chwefror '
    '1701.[[cite:g19-rhyddiaith-redbook-en,g19-evans-redbook,g31-mj-redbook-scribe,n197-dwb-wilkins,g3b7-jesus-redbook]] Ni chyrhaeddodd silffoedd y coleg ar unwaith. Ym mis '
    'Chwefror 1701 talodd Edward Lhuyd am ei rwymo, ac arhosodd ymhlith ei lyfrau am flynyddoedd wedyn; yn 1714 cofnododd Wilkins yn ysgrifenedig na allai Lhuyd hawlio dim '
    'arno.[[cite:g19-evans-redbook]] Unwaith yn y coleg fe’i cadwyd yn Llyfrgell y Cymrodyr, ac yno yr arhosodd hyd 1886, pan benderfynodd y coleg ei adneuo yn Llyfrgell Bodley '
    'fel y gallai ysgolheigion ei gyrraedd yn haws.[[cite:g3b7-jesus-redbook]] Heddiw mae wedi’i rwymo’n gadarn mewn morocco coch, rhwymiad a wnaed yn 1851, y clawr coch sy’n '
    'gweddu i’w hen enw.[[cite:g19-evans-redbook,g3b7-jesus-redbook]]',
    '## Yr Ysgolheigion a’r Mabinogion',
    'Yn Rhydychen daeth y llyfr yn chwarel i’r ysgolheigion a roddodd fywyd newydd i hen farddoniaeth Gymraeg. Treuliodd Evan Evans, Ieuan Fardd, disgybl i Lewis Morris a '
    'chyfaill i Goronwy Owen, dri mis yn Rhydychen yn gynnar yn 1757 yn copïo barddoniaeth Gymraeg o Lyfr Coch Hergest. O’r gwaith hwnnw daeth ei Some Specimens of the Poetry of '
    'the Antient Welsh Bards yn 1764, a wnaeth ei enw: ymdrech drefnus a hynod lwyddiannus i ddehongli beirdd Oes y Tywysogion.[[cite:pv-ieuan-dwb]] O’r un tudalennau yr aeth '
    'testunau’r Mabinogion allan i’r byd. Dechreuodd y Fonesig Charlotte Guest, gwraig meistr haearn Dowlais, ddysgu Cymraeg Canol o fewn dyddiau i gyrraedd Dowlais, a chyda '
    'chymorth Carnhuanawc a Thegid trawsgrifiodd a chyfieithodd destunau Cymraeg canoloesol y Mabinogion, gan dynnu’n bennaf ar Lyfr Coch Hergest. Roedd ei hargraffiad hefyd yn '
    'cynnwys deunydd o lawysgrifau eraill.[[cite:pi-cguest-dwb]]',
    '!! v32b-culhwch',
    'Cofnoda’i dyddlyfr am 30 Tachwedd 1837 fod yr Ustus Bosanquet wedi rhoi benthyg iddi, drwy Degid, ei gopi o’r Llyfr Coch. Copïai Tegid un testun ar y tro mewn orgraff fodern '
    'iddi ei gyfieithu. Argraffwyd y gwaith gan W. Rees o Lanymddyfri mewn saith rhan rhwng 1838 a 1849 a’i rwymo mewn tair cyfrol, a dywedodd Tennyson wrth un o’i merched mai '
    'dyna’r llyfr cyntaf a ddarllenodd wedi ei briodas, ac mai ohono y daeth ysbrydoliaeth ei Idylls of the King.[[cite:g13-phillips-guest]] Ymddangosodd y rhan gyntaf, The Lady '
    'of the Fountain, yn 1838, ac un mlynedd ar ddeg yn ddiweddarach daeth y straeon ynghyd fel The Mabinogion mewn argraffiad wedi’i ddarlunio’n hael. Mae Sioned Davies yn '
    'ysgrifennu i’r straeon, ers y gamp honno, gymryd bywyd eu hunain ac ennill eu lle ar lwyfan Ewrop a’r byd.[[cite:pi-cguest-dwb]] Felly cyrhaeddodd y tudalennau a '
    'ysgrifennodd Hywel Fychan ar ddiwedd y bedwaredd ganrif ar ddeg ddarllenwyr ym mhob gwlad, yn Saesneg yn ogystal ag yn y Gymraeg y’u lluniwyd ynddi gyntaf.',
    '## Llythyren wrth Lythyren, Tudalen wrth Dudalen',
    'Yn olaf daeth yr ysgolheigion a argraffodd y llyfr yn union fel yr ysgrifennodd ei gopïwyr ef. Ysbrydolwyd John Gwenogvryn Evans o Lanybydder gan ddarlithiau John Rhŷs yn '
    'Rhydychen i astudio a thrawsgrifio Llyfr Coch Hergest. O hynny daeth cyfres o argraffiadau diplomatig, yn eu plith The Text of the Mabinogion yn 1887 a The Text of the Bruts '
    'yn 1890.[[cite:b3c-dwb-gwenogvryn]] Yn 1911 argraffodd holl farddoniaeth y llawysgrif, lythyren wrth lythyren a cholofn wrth golofn.[[cite:rb-evans]] Yn y ganrif hon mae’r '
    'llyfr wedi mynd ymhellach eto. Coleg Iesu, Rhydychen, biau’r llyfr, a gellir gweld ei dudalennau ar Digital Bodleian, lle gall unrhyw ddarllenydd yn y byd droi ei '
    'ddalennau.[[cite:g11-bodleian-redbook,g19-evans-redbook,g3b7-jesus-redbook]] Mae’r coleg yn dal i godi arian i dynnu lluniau o’i hen lawysgrifau a’u rhoi ar gael yn rhad ac '
    'am ddim, fel bod y llyfr a orweddai unwaith mewn un tŷ yn y Mers bellach yn agored i bawb.[[cite:g3b7-jesus-redbook]]',
    'Mae Llyfr Coch Hergest yn casglu holl hanes y Cymry rhwng dau glawr. Fe’i hysgrifennwyd i Hopcyn ap Tomas, y ‘Maister of Brut’ yr ymgynghorodd Owain Glyndŵr ag ef, gan '
    'Hywel Fychan o Fuellt a’i gyd-gopïwyr; fe’i trysorwyd am dair cenhedlaeth gan Fychaniaid Hergest, lle’r ysgrifennodd Lewys Glyn Cothi yn ei golofnau; daeth drwy Thomas '
    'Wilkins o Lanfleiddan i Goleg Iesu; ac o’i dudalennau rhoddodd Ieuan Fardd, y Fonesig Charlotte Guest a Gwenogvryn Evans farddoniaeth y tywysogion a straeon y Mabinogion yn '
    'ôl i’r genedl ac i’r byd. Mae Troea a brenhinoedd y Brythoniaid, y tywysogion a’u beirdd, meddygon Myddfai a diarhebion y bobl oll yn sefyll ynddo o hyd, yn llaw’r gwŷr a’u '
    'hysgrifennodd tua 1400. Fwy na chwe chan mlynedd wedi i Hywel Fychan roi ei ysgrifbin i lawr, saif y Llyfr Coch gyda Llyfr Du Caerfyrddin, Llyfr Aneirin a Llyfr Taliesin yn '
    'un o Bedwar Llyfr Hynafol Cymru, ac mae’n dal yn dyst llawnaf i’r hyn a ddarllenai, a ganai ac a gofiai Cymry’r Oesoedd '
    'Canol.[[cite:g19-evans-redbook,bk-hopcyn-dwb,f12c-dwb-vaughan-hergest,pi-cguest-dwb,e5-nlw-4books]]'])

WOVEN["event:The Alleluia victory"] = dict(
    en=[   'In 429 two bishops from Gaul, Germanus of Auxerre and Lupus of Troyes, came to Britain to argue against the teaching of Pelagius. While they were here, an army of Saxons and '
    'Picts attacked, and Germanus led the Britons to a victory won with a single word: Alleluia.[[cite:g38-ce-pelagius,g38-constantius]]',
    '|| When | About 429, at Easter',
    '|| Where | Welsh tradition places it at Maes Garmon, near Mold',
    '|| Who | Germanus of Auxerre, Garmon to the Welsh',
    '## The Call from Britain',
    'The story begins with a plea from the Britons themselves. Bede tells how the teaching of Pelagius, brought to Britain by Agricola, son of the Pelagian bishop Severianus, '
    'troubled the faith of the island, and how the Britons, unable to answer it by argument, sent to the bishops of Gaul for help. A great synod chose two men to go: Germanus, '
    'bishop of Auxerre, and Lupus, bishop of Troyes.[[cite:v32b7-bede-1-17]] Constantius of Lyon, who wrote the Life of Germanus, calls them ‘the leading lights of religion’. '
    'Halfway across the sea a storm fell on their ship and the crew were overcome; Lupus woke Germanus, who called on Christ and sprinkled the waves with oil in the name of the '
    'Trinity, and the sea grew calm.[[cite:g38-constantius,v32b7-bede-1-17]] Crowds were waiting where they landed, and the two bishops preached to the Britons ‘at the '
    'crossroads, in the fields, and in the lanes’, so that the faithful were made strong and the wavering turned back.[[cite:g28-constantius,v32b7-bede-1-17]]',
    'The teacher whose name the dispute carried was himself a son of this island. Augustine, Orosius, Prosper and Marius Mercator all give Britain as the country of Pelagius, and '
    'he was called Brito or Britannicus, the Briton. In Rome he had a name for strict and simple living, and Augustine himself called him ‘a saintly man’. His teaching on grace '
    'and free will was heard by a synod of fourteen bishops at Diospolis, the ancient Lydda, in December 415, which let him go; but the Council of Carthage condemned it on 1 May '
    '418, the emperor Honorius banished its followers from the cities of Italy, and Pope Zosimus condemned its two leaders.[[cite:g38-ce-pelagius]] So the argument that brought '
    'Germanus to Britain was one that a Briton had begun, and it was the Britons who asked for it to be settled among them.',
    'Then came the great debate. The followers of Pelagius came to it, in Constantius’s words, ‘flaunting their wealth, in dazzling robes’, before a vast crowd of people, wives '
    'and children among them, who stood as both spectators and judges. The Pelagians spoke first and at length; the bishops answered them from the Scriptures, and their opponents '
    'had no reply. Bede writes that the heretics were silenced and confessed their errors.[[cite:g28-constantius,v32b7-bede-1-17]] It was a victory of argument before it was a '
    'victory of arms, and it was won before the ordinary people of Britain, who were trusted to judge for themselves which teaching was true. The faith that the Britons held, and '
    'that they would carry into the centuries of the saints, came out of that meeting stronger than before.[[cite:v32b7-bede-1-17]]',
    '## Miracles in Britain',
    'The Life of Germanus tells of more than a battle. A man ‘of high military rank’, a tribune, came forward with his wife and put his blind daughter, ten years old, into the '
    'arms of the bishops, and Germanus touched her eyes with the reliquary that always hung at his side, and she saw.[[cite:g28-constantius]] When the false teaching had been '
    'rooted out, the bishops went to the shrine of the blessed martyr Alban to give thanks to God.[[cite:g28-constantius]] Bede adds that at Alban’s tomb Germanus laid relics of '
    'the Apostles and of other martyrs, and took away a handful of dust from the place where the martyr’s blood had been shed, and that many were turned to the Lord that '
    'day.[[cite:v32b7-bede-1-18]] Soon afterwards Germanus fell and hurt his foot. While he lay in a cottage, a fire broke out in the house next to it and swept through the '
    'village, yet the place where he lay was left untouched in the middle of the flames, and in time he was so fully restored that he set out on his journey again with good '
    'courage.[[cite:v32b7-bede-1-19,g28-constantius]]',
    '## The Battle Without Bloodshed',
    'It was then that the war came. ‘The Saxons and the Picts had joined forces to make war upon the Britons’, Constantius writes, and the Britons called on the holy bishops for '
    'help.[[cite:g38-constantius,sa-bede-1-20]] It was the season of Lent, and the bishops preached to the army every day. Bede tells the story in his Ecclesiastical History, '
    'from the Life of Germanus written by Constantius of Lyon in the later 400s. The army of the Britons ‘came together eagerly to receive the grace of baptism’, and a great '
    'multitude of the soldiers asked to be baptised. For Easter a church was made in the camp, a wattled church, which Constantius describes as built of leafy branches, and there '
    'the soldiers were baptised.[[cite:sa-bede-1-20,g28-constantius]] At Easter ‘the greater part of the army, fresh from the font, began to take up arms’. Germanus ‘offered to '
    'be their leader’; Constantius calls him the dux proelii, the leader for this battle.[[cite:sa-bede-1-20,g28-constantius]]',
    'Scouts brought word of the enemy’s approach. Germanus chose the most active men and set them in a valley among hills of moderate height. As the enemy came on, ‘the bishops '
    'three times cried, “Hallelujah”’, the army took up the shout, and ‘the echoes from the surrounding hills gave back the cry on all sides’. The enemy ‘fled in disorder, '
    'casting away their arms’, and many were drowned in the river they had crossed. ‘The prelates thus triumphed over the enemy without '
    'bloodshed.’[[cite:sa-bede-1-20,g28-constantius]] The Britons gathered up the spoils that lay on the field without striking a blow, and the bishops, their work done, sailed '
    'home to Gaul, with the intercession of Alban the martyr, as Constantius has it, to give them a calm voyage.[[cite:sa-bede-1-20,g38-constantius]]',
    '> The echoes from the surrounding hills gave back the cry on all sides. | Bede, Ecclesiastical History, book I, chapter 20',
    'J. E. Lloyd read the Alleluia victory itself as a picture of a Christian Britain. In the Life of Germanus, written by Constantius some forty or fifty years later, the '
    'bishops arrive in the middle of an invasion and fill the British soldiers with new heart, so that the enemy, drawn into a narrow valley between high hills, are scattered by '
    'the mere sound of ‘Alleluia’ ringing down from the rocks above.[[cite:f26c-lloyd1-germanus]] The many soldiers who asked for baptism did not, he showed, mean that the army '
    'had been heathen, for in that age Christians often put off their baptism until late in life.[[cite:f26c-lloyd1-germanus]] Constantius himself was a friend of Sidonius '
    'Apollinaris, is last named in a letter of 480, and dedicated his Life to Censurius, bishop of Auxerre from 472 to 502, so his account was written while men who remembered '
    'Germanus were still alive.[[cite:g38-bg-germanus]]',
    '## Maes Garmon',
    'Bede names no place. Welsh tradition sets the battle at Maes Garmon, ‘Garmon’s field’, near Mold in Flintshire. The Welsh remembered Germanus as Garmon, and his name is on '
    'churches and places across the north, such as Llanarmon and Capel Garmon.'
    '[[cite:g38-bg-germanus,g24-lewis-mold]] Samuel Lewis, in his Topographical Dictionary of Wales, describes Maes Garmon, ‘the field of Germanus’, within a mile of the town '
    'of Mold, where the bishops led the newly baptised people against the Saxons and Picts, who fled at the shout of ‘Alleluiah’; he names it the Victoria '
    'Alleluiatica.[[cite:g24-lewis-mold]] The field has its own monument. On the brow of a hill, in a field south of the road from Mold to Gwernaffield and a short walk '
    'south-east of the house of Rhual, stands the Alleluia Monument, a stone obelisk on a square stone plinth, raised in 1736 by Nehemiah Griffiths of Rhual to mark the '
    'victory.[[cite:v32b7-cadw-alleluia]]',
    'On the north side of its base is a Latin inscription with the initials NG and the date MDCCXXXVI, 1736, and the remains of iron cramps can still be seen in the faces of the '
    'obelisk’s upper part. Cadw listed it in 1962 as a prominent landmark of the eighteenth century, for its links with Rhual and the Griffiths family, and it was repaired in the '
    'twentieth century.[[cite:v32b7-cadw-alleluia]] So for nearly three hundred years a stone has stood in the fields outside Mold to keep the memory of the day when the '
    'hills rang with Alleluia. The field-name Maes Garmon, the old churches of the saint around it, and the obelisk of Rhual together carry the story of 429 into the landscape of '
    'Flintshire, where it is still told as a victory of the Britons and of their faith.[[cite:v32b7-cadw-alleluia,g24-lewis-mold]]',
    '## The Second Visit',
    'Germanus came to Britain a second time, in 447, with Severus, bishop of Trier.[[cite:g28-ce-germanus]] News had reached Gaul that the teaching of Pelagius was being preached '
    'again, and Constantius writes that this time the powers of evil no longer dared to stand against him. Elafius, ‘one of the leading men in the country’, came to meet them '
    'with his son, crippled since early youth, and Germanus healed the boy before the eyes of all, so that the whole province held fast to the faith. Bede, who tells the same '
    'story, names Severus as a disciple of Lupus and a man of singular holiness; the sinews of the boy’s knee were wasted and shrunk, and when Germanus passed his hand over the '
    'knee, the withered limb regained its strength, and the boy was given back whole to his father.[[cite:v32b7-bede-1-21]] The preachers of the false teaching were banished from '
    'the island, ‘and even now the faith is persisting intact in those parts’, and the bishops made a prosperous journey back to their own '
    'country.[[cite:g28-constantius,v32b7-bede-1-21]]',
    'Germanus died at Ravenna, where he had gone to plead with the empress Galla Placidia for mercy for the people of Armorica, and won it. As he asked when dying, his body was '
    'brought home to Auxerre, where the great abbey of Saint-Germain rose over his grave. He has always been the patron of Auxerre, and he was honoured in Cornwall and at St '
    'Albans as well.[[cite:g28-ce-germanus]] His feast is kept on 31 July. His body came to Auxerre from Ravenna on 22 September and was buried there on 1 '
    'October.[[cite:g28-bg-germanus]] In Wales, as Garmon, his name is on the churches of Llanarmon-yn-Iâl, Llanarmon Dyffryn Ceiriog, Capel Garmon, Betws Garmon, Llanfechain and '
    'Castell Caereinion, and Llanarmon-yn-Iâl was once a place of great pilgrimage to him.[[cite:g28-bg-germanus]] Llanfechain was itself once Llanarmon ym Mechain, and St '
    'Harmon’s in Radnorshire carries his name in another form. At Llanarmon-yn-Iâl the Valor of 1535 records offerings made before the image of Saint Garmon, and John Leland '
    'wrote of ‘greate pilgremage and offering’ to him there.[[cite:g28-bg-germanus]] So the bishop of Auxerre who led the Britons at Easter in 429 became one of the saints of '
    'Wales, honoured in the churches of the north and of Powys for more than a thousand years.',
    '!! v32b-llanfechain',
    '## Garmon and the House of Powys',
    'The History of the Britons, written in Wales in the ninth century, remembers him too: ‘St. Germanus, distinguished for his numerous virtues, came to preach in Britain’, and '
    '‘the Blessed man was unanimously chosen commander against the Saxons’.[[cite:sa-hb,g38-constantius]] It tells how Germanus came to the city of Benlli, a tyrant king, and '
    'found its gates shut against him.[[cite:f26c-nennius-benlli]] One of the king’s servants took the saint in. J. E. Lloyd tells the story as it ran: he was Benlli’s swineherd, '
    'and he gave the men of God the shelter of his cottage and killed the calf of his only cow for their supper.[[cite:f26c-lloyd1-powys]] Fire from heaven, the story says, '
    'destroyed the citadel of Benlli, which Lloyd placed on Moel Fenlli in the Clwydian hills. The servant was baptized with his sons and all the people of that country, and '
    'Germanus blessed him: ‘a king shall not be wanting of thy seed for ever’.[[cite:f26c-lloyd1-powys,f26c-nennius-benlli]]',
    'His name was Cadell Ddyrnllug. ‘From a servant he became a king,’ the History says, ‘all his sons were kings, and from their offspring the whole country of Powys has been '
    'governed to this day.’[[cite:f26c-nennius-benlli]] Lloyd wrote that it is certain that the family which ruled Powys from about 600 to 850 traced its line to Cadell. Not far '
    'from Moel Fenlli stands a Llanarmon, a church of Garmon.[[cite:f26c-lloyd1-powys]] In Iâl stood the old church of Llanarmon-yn-Iâl, which kept the memory of all that Garmon '
    'had done for the founder of the house of Powys; in Lloyd’s reading it was the Llanarmon to which Gruffudd ap Cynan left ten shillings on his '
    'death-bed.[[cite:f26c-lloyd1-powys,f26c-gc-life]] The five chief churches of Garmon all lie within the old bounds of Powys, and the saint was named in the inscription on the '
    'Pillar of Elise, which told of the valour of King Elise in that same country of Iâl.[[cite:f26c-lloyd1-powys]]',
    '!! v32b-harmon',
    '## Buchedd Garmon',
    'In 1937 Saunders Lewis wrote the Welsh radio play Buchedd Garmon, in which Emrys likens Wales to a vineyard handed down from generation to generation and calls: ‘Sefwch gyda '
    'mi yn y bwlch’, stand with me in the breach.[[cite:pm-slew-dwb,mx-slewis-dwb]] Saunders Lewis wrote for a Wales that had remembered Garmon since its earliest histories: the '
    'bishop who answered the call of the Britons, who stood with them in the field and gave them victory without a drop of blood, and who blessed the founder of a royal house. So '
    'the victory without bloodshed was won by a Christian people of Britain, and in the churches of Garmon across Powys, in the field of Maes Garmon and the obelisk of Rhual near '
    'Mold, and in the play that Saunders Lewis wrote in 1937, the Cymry have kept it as their own. In Wales the name of Garmon is still '
    'spoken in the names of its churches and fields.[[cite:f26c-lloyd1-germanus,f26c-lloyd1-powys,v32b7-cadw-alleluia]]'],
    cy=[   'Yn 429 daeth dau esgob o Âl, Garmon o Auxerre a Lupus o Troyes, i Brydain i ddadlau yn erbyn dysgeidiaeth Pelagius. Tra oeddent yma, ymosododd byddin o Saeson a Phictiaid, '
    'ac arweiniodd Garmon y Brythoniaid i fuddugoliaeth a enillwyd ag un gair: Haleliwia.[[cite:g38-ce-pelagius,g38-constantius]]',
    '|| Pryd | Tua 429, adeg y Pasg',
    '|| Ble | Mae traddodiad Cymru yn ei gosod ym Maes Garmon, ger yr Wyddgrug',
    '|| Pwy | Germanus o Auxerre, Garmon i’r Cymry',
    '## Yr Alwad o Brydain',
    'Mae’r hanes yn dechrau ag apêl gan y Brythoniaid eu hunain. Mae Beda’n adrodd sut y blinodd dysgeidiaeth Pelagius ffydd yr ynys, wedi i Agricola, mab yr esgob Pelagaidd '
    'Severianus, ei dwyn i Brydain, a sut yr anfonodd y Brythoniaid, heb allu ei hateb mewn dadl, at esgobion Gâl am gymorth. Dewisodd synod fawr ddau ŵr i fynd: Garmon, esgob '
    'Auxerre, a Lupus, esgob Troyes.[[cite:v32b7-bede-1-17]] Mae Constantius o Lyon, a ysgrifennodd Fuchedd Garmon, yn eu galw’n brif oleuadau crefydd. Hanner ffordd dros y môr '
    'disgynnodd storm ar eu llong a threchwyd y criw; deffrôdd Lupus Armon, a alwodd ar Grist a thaenellu’r tonnau ag olew yn enw’r Drindod, a thawelodd y '
    'môr.[[cite:g38-constantius,v32b7-bede-1-17]] Roedd tyrfaoedd yn aros lle glaniasant, a phregethodd y ddau esgob i’r Brythoniaid ar y croesffyrdd, yn y caeau ac yn y lonydd, '
    'fel y cryfhawyd y ffyddloniaid ac y trodd y petrus yn ôl.[[cite:g28-constantius,v32b7-bede-1-17]]',
    'Roedd yr athro a roddodd ei enw i’r ddadl ei hun yn fab i’r ynys hon. Mae Awstin, Orosius, Prosper a Marius Mercator i gyd yn rhoi Prydain yn wlad Pelagius, a gelwid ef yn '
    'Brito neu Britannicus, y Brython. Yn Rhufain roedd ganddo enw am fyw’n llym a syml, a galwodd Awstin ei hun ef yn ŵr sanctaidd. Gwrandawyd ar ei ddysgeidiaeth am ras ac '
    'ewyllys rydd gan synod o bedwar esgob ar ddeg yn Diospolis, yr hen Lydda, ym mis Rhagfyr 415, a’i gollyngodd yn rhydd; ond condemniodd Cyngor Carthago hi ar 1 Mai 418, '
    'alltudiodd yr ymerawdwr Honorius ei dilynwyr o ddinasoedd yr Eidal, a chondemniodd y Pab Zosimus ei dau arweinydd.[[cite:g38-ce-pelagius]] Felly dadl a ddechreuodd Brython a '
    'ddaeth â Garmon i Brydain, a’r Brythoniaid eu hunain a ofynnodd am ei setlo yn eu plith.',
    'Yna daeth y ddadl fawr. Daeth dilynwyr Pelagius iddi, yng ngeiriau Constantius, yn arddangos eu cyfoeth mewn gwisgoedd disglair, gerbron tyrfa enfawr o bobl, gwragedd a '
    'phlant yn eu plith, a safai’n wylwyr ac yn farnwyr. Siaradodd y Pelagiaid yn gyntaf ac yn hir; atebodd yr esgobion hwy o’r Ysgrythurau, ac nid oedd gan eu gwrthwynebwyr '
    'ateb. Dywed Beda i’r hereticiaid gael eu tewi a chyffesu eu cyfeiliornadau.[[cite:g28-constantius,v32b7-bede-1-17]] Buddugoliaeth dadl ydoedd cyn bod yn fuddugoliaeth arfau, '
    'ac fe’i henillwyd gerbron pobl gyffredin Prydain, y ymddiriedwyd ynddynt i farnu drostynt eu hunain pa ddysgeidiaeth oedd yn wir. Daeth y ffydd a ddaliai’r Brythoniaid, ac a '
    'ddygent i ganrifoedd y seintiau, allan o’r cyfarfod hwnnw’n gryfach nag o’r blaen.[[cite:v32b7-bede-1-17]]',
    '## Gwyrthiau ym Mhrydain',
    'Mae Buchedd Garmon yn adrodd mwy na brwydr. Daeth gŵr o radd filwrol uchel, tribiwn, ymlaen gyda’i wraig a rhoi ei ferch ddall, deng mlwydd oed, ym mreichiau’r esgobion, a '
    'chyffyrddodd Garmon â’i llygaid â’r greirfa a grogai bob amser wrth ei ochr, a gwelodd hi.[[cite:g28-constantius]] Wedi diwreiddio’r ddysgeidiaeth gau, aeth yr esgobion i '
    'gysegrfa’r merthyr gwynfydedig Alban i ddiolch i Dduw.[[cite:g28-constantius]] Ychwanega Beda i Armon osod creiriau’r Apostolion a merthyron eraill wrth fedd Alban, a '
    'chymryd llond llaw o bridd o’r fan lle tywalltwyd gwaed y merthyr, ac i lawer droi at yr Arglwydd y diwrnod hwnnw.[[cite:v32b7-bede-1-18]] Yn fuan wedyn syrthiodd Garmon ac '
    'anafu ei droed. Tra gorweddai mewn bwthyn, torrodd tân allan yn y tŷ nesaf ato ac ysgubo drwy’r pentref, ac eto gadawyd y fan lle gorweddai heb ei gyffwrdd yng nghanol y '
    'fflamau, ac ymhen amser adferwyd ef mor llwyr nes iddo gychwyn ar ei daith eto’n llawn hyder.[[cite:v32b7-bede-1-19,g28-constantius]]',
    '## Y Frwydr heb Waed',
    'Yna y daeth y rhyfel. Roedd y Saeson a’r Pictiaid wedi uno i ryfela yn erbyn y Brythoniaid, medd Constantius, a galwodd y Brythoniaid ar yr esgobion sanctaidd am '
    'gymorth.[[cite:g38-constantius,sa-bede-1-20]] Tymor y Grawys ydoedd, a phregethai’r esgobion i’r fyddin bob dydd. Mae Beda’n adrodd yr hanes yn ei Hanes Eglwysig, o Fuchedd '
    'Garmon a ysgrifennodd Constantius o Lyon yn ail hanner y 400au. Daeth byddin y Brythoniaid ynghyd yn eiddgar i dderbyn gras bedydd, a gofynnodd tyrfa fawr o’r milwyr am gael '
    'eu bedyddio. Erbyn y Pasg codwyd eglwys yn y gwersyll, eglwys o blethwaith, a ddisgrifia Constantius fel un o ganghennau deiliog, ac yno y bedyddiwyd y '
    'milwyr.[[cite:sa-bede-1-20,g28-constantius]] Adeg y Pasg cymerodd y rhan fwyaf o’r fyddin, yn ffres o’r bedyddfaen, eu harfau. Cynigiodd Garmon fod yn arweinydd iddynt; '
    'geilw Constantius ef yn dux proelii, arweinydd y frwydr hon.[[cite:sa-bede-1-20,g28-constantius]]',
    'Daeth sgowtiaid â newydd am ddynesiad y gelyn. Dewisodd Garmon y gwŷr mwyaf heini a’u gosod mewn dyffryn rhwng bryniau cymedrol eu huchder. Wrth i’r gelyn nesáu, gwaeddodd '
    'yr esgobion dair gwaith ‘Haleliwia’, cododd y fyddin y waedd, ac atseiniodd y bryniau o amgylch hi o bob tu. Ffodd y gelyn yn bendramwnwgl gan daflu eu harfau, a boddwyd '
    'llawer yn yr afon a groeswyd ganddynt. Felly gorchfygodd yr esgobion y gelyn heb dywallt gwaed.[[cite:sa-bede-1-20,g28-constantius]] Casglodd y Brythoniaid yr ysbail a '
    'orweddai ar y maes heb daro ergyd, a hwyliodd yr esgobion, eu gwaith wedi’i wneud, adref i Âl, gydag eiriolaeth Alban y merthyr, fel y dywed Constantius, yn rhoi mordaith '
    'dawel iddynt.[[cite:sa-bede-1-20,g38-constantius]]',
    '> The echoes from the surrounding hills gave back the cry on all sides. | Beda, Hanes Eglwysig, llyfr I, pennod 20, cyfieithiad Saesneg A. M. Sellar',
    'Darllenai Lloyd fuddugoliaeth yr Haleliwia ei hun fel darlun o Brydain Gristnogol. Ym Muchedd Garmon, a ysgrifennodd Constantius ryw ddeugain neu hanner can mlynedd wedyn, '
    'daw’r esgobion yng nghanol goresgyniad a llenwi milwyr y Brythoniaid â chalon newydd, fel y gwasgerir y gelyn, wedi ei ddenu i gwm cul rhwng bryniau uchel, gan sŵn '
    '‘Haleliwia’ yn unig yn atseinio o’r creigiau uwchben.[[cite:f26c-lloyd1-germanus]] Nid oedd y milwyr niferus a ofynnodd am fedydd, fel y dangosodd ef, yn golygu mai byddin '
    'baganaidd oedd hi, oherwydd yn yr oes honno byddai Cristnogion yn aml yn gohirio’u bedydd hyd yn hwyr yn eu bywyd.[[cite:f26c-lloyd1-germanus]] Roedd Constantius ei hun yn '
    'gyfaill i Sidonius Apollinaris, fe’i henwir ddiwethaf mewn llythyr o 480, a chyflwynodd ei Fuchedd i Censurius, esgob Auxerre o 472 hyd 502, felly ysgrifennwyd ei hanes tra '
    'oedd gwŷr a gofiai Armon yn fyw o hyd.[[cite:g38-bg-germanus]]',
    '## Maes Garmon',
    'Nid yw Beda’n enwi lle. Mae traddodiad Cymru yn gosod y frwydr ym Maes Garmon, ger yr Wyddgrug yn Sir y Fflint. Cofiai’r Cymry Germanus fel Garmon, ac mae ei enw ar eglwysi '
    'a lleoedd drwy’r gogledd, megis Llanarmon a Chapel Garmon.[[cite:g38-bg-germanus,g24-lewis-mold]] Mae '
    'Samuel Lewis, yn ei Topographical Dictionary of Wales, yn disgrifio Maes Garmon, maes Garmon, o fewn milltir i dref yr Wyddgrug, lle’r arweiniodd yr esgobion y bobl newydd '
    'eu bedyddio yn erbyn y Saeson a’r Pictiaid, a ffodd wrth y waedd ‘Alleluiah’; mae’n ei henwi’n Victoria Alleluiatica.[[cite:g24-lewis-mold]] Mae gan y maes ei gofeb ei hun. '
    'Ar ael bryn, mewn cae i’r de o’r ffordd o’r Wyddgrug i Gwernaffield, ac ychydig gamau i’r de-ddwyrain o blasty’r Rhual, saif Cofeb Haleliwia, obelisg carreg ar blinth carreg '
    'sgwâr, a godwyd yn 1736 gan Nehemiah Griffiths o’r Rhual i nodi’r fuddugoliaeth.[[cite:v32b7-cadw-alleluia]]',
    'Ar ochr ogleddol ei sylfaen mae arysgrif Ladin gyda’r llythrennau NG a’r dyddiad MDCCXXXVI, 1736, a gellir gweld olion clampiau haearn yn wynebau rhan uchaf yr obelisg o '
    'hyd. Rhestrodd Cadw hi yn 1962 fel tirnod amlwg o’r ddeunawfed ganrif, am ei chysylltiad â’r Rhual a theulu Griffiths, ac fe’i hatgyweiriwyd yn yr ugeinfed '
    'ganrif.[[cite:v32b7-cadw-alleluia]] Felly ers bron i dri chan mlynedd mae carreg wedi sefyll yn y caeau y tu allan i’r Wyddgrug i gadw cof y dydd pan atseiniodd y bryniau â '
    'Haleliwia. Mae’r enw Maes Garmon, hen eglwysi’r sant o’i gwmpas, ac obelisg y Rhual gyda’i gilydd yn dwyn hanes 429 i dirwedd Sir y Fflint, lle caiff ei adrodd o hyd fel '
    'buddugoliaeth i’r Brythoniaid ac i’w ffydd.[[cite:v32b7-cadw-alleluia,g24-lewis-mold]]',
    '## Yr Ail Ymweliad',
    'Daeth Garmon i Brydain eilwaith, yn 447, gyda Severus, esgob Trier.[[cite:g28-ce-germanus]] Roedd newydd wedi cyrraedd Gâl fod dysgeidiaeth Pelagius yn cael ei phregethu '
    'eto, ac mae Constantius yn ysgrifennu na feiddiai pwerau’r drwg sefyll yn ei erbyn y tro hwn. Daeth Elafius, un o brif wŷr y wlad, i’w cyfarfod gyda’i fab, a fuasai’n '
    'gloff er yn ifanc, ac iachaodd Garmon y bachgen yng ngŵydd pawb, fel y daliodd yr holl dalaith yn gadarn yn y ffydd. Mae Beda, sy’n adrodd yr un hanes, yn enwi Severus yn '
    'ddisgybl i Lupus ac yn ŵr o sancteiddrwydd neilltuol; roedd gewynnau pen-glin y bachgen wedi crebachu, a phan dynnodd Garmon ei law dros y pen-glin, adenillodd yr aelod gwyw '
    'ei nerth, a rhoddwyd y bachgen yn ôl yn gyfan i’w dad.[[cite:v32b7-bede-1-21]] Alltudiwyd pregethwyr y ddysgeidiaeth gau o’r ynys, ac mae’r ffydd, meddai, yn parhau’n gyfan '
    'yn y parthau hynny hyd heddiw, a chafodd yr esgobion daith lwyddiannus yn ôl i’w gwlad eu hunain.[[cite:g28-constantius,v32b7-bede-1-21]]',
    'Bu farw Garmon yn Ravenna, lle’r aethai i erfyn ar yr ymerodres Galla Placidia am drugaredd i bobl Armorica, a’i chael. Fel y gofynnodd wrth farw, dygwyd ei gorff adref i '
    'Auxerre, lle cododd abaty mawr Saint-Germain dros ei fedd. Bu’n nawddsant Auxerre erioed, ac fe’i hanrhydeddwyd yng Nghernyw ac yn St Albans hefyd.[[cite:g28-ce-germanus]] '
    'Cedwir ei ŵyl ar 31 Gorffennaf. Daeth ei gorff i Auxerre o Ravenna ar 22 Medi a’i gladdu yno ar 1 Hydref.[[cite:g28-bg-germanus]] Yng Nghymru mae ei enw ar eglwysi '
    'Llanarmon-yn-Iâl, Llanarmon Dyffryn Ceiriog, Capel Garmon, Betws Garmon, Llanfechain a Chastell Caereinion, a bu Llanarmon-yn-Iâl unwaith yn gyrchfan pererindod fawr '
    'iddo.[[cite:g28-bg-germanus]] Llanarmon ym Mechain oedd Llanfechain gynt, ac mae St Harmon’s yn Sir Faesyfed yn dwyn ei enw mewn ffurf arall. Yn Llanarmon-yn-Iâl mae’r Valor '
    'yn 1535 yn cofnodi offrymau a wnaed o flaen delw Sant Garmon, ac ysgrifennodd John Leland am ‘greate pilgremage and offering’ iddo yno.[[cite:g28-bg-germanus]] Felly daeth '
    'esgob Auxerre a arweiniodd y Brythoniaid adeg y Pasg yn 429 yn un o seintiau Cymru, a anrhydeddwyd yn eglwysi’r gogledd a Phowys am fwy na mil o flynyddoedd.',
    '!! v32b-llanfechain',
    '## Garmon a Thŷ Powys',
    'Mae’r Historia Brittonum, a ysgrifennwyd yng Nghymru yn y nawfed ganrif, yn ei gofio hefyd: daeth Garmon, a oedd yn nodedig am ei rinweddau lu, i bregethu ym Mhrydain, a '
    'dewiswyd y gŵr bendigaid yn unfrydol yn gadlywydd yn erbyn y Saeson.[[cite:sa-hb,g38-constantius]] Dywed sut y daeth Garmon i ddinas Benlli, brenin gormesol, a chael ei '
    'phyrth wedi eu cau yn ei erbyn.[[cite:f26c-nennius-benlli]] Derbyniodd un o weision y brenin y sant. Adrodda J. E. Lloyd yr hanes fel yr âi: meichiad Benlli ydoedd, a '
    'rhoddodd gysgod ei fwthyn i wŷr Duw a lladd llo ei unig fuwch i’w swper.[[cite:f26c-lloyd1-powys]] Difaodd tân o’r nef, medd yr hanes, gaer Benlli, a osododd Lloyd ar Foel '
    'Fenlli ym Mryniau Clwyd. Bedyddiwyd y gwas gyda’i feibion a holl bobl y wlad honno, a bendithiodd Garmon ef: ni bydd eisiau brenin o’th had '
    'fyth.[[cite:f26c-lloyd1-powys,f26c-nennius-benlli]]',
    'Cadell Ddyrnllug oedd ei enw. O was daeth yn frenin, medd yr Hanes; bu ei holl feibion yn frenhinoedd, ac o’u hil hwy y llywodraethwyd holl wlad Powys hyd '
    'heddiw.[[cite:f26c-nennius-benlli]] Ysgrifennodd Lloyd ei bod yn sicr i’r teulu a lywodraethai Bowys o tua 600 hyd 850 olrhain ei dras i Gadell. Heb fod ymhell o Foel Fenlli '
    'saif Llanarmon, eglwys Garmon.[[cite:f26c-lloyd1-powys]] Yn Iâl safai hen eglwys Llanarmon-yn-Iâl, a gadwai gof y cyfan a wnaeth Garmon dros sylfaenydd tŷ Powys; yn ôl '
    'darlleniad Lloyd hon oedd y Llanarmon y gadawodd Gruffudd ap Cynan ddeg swllt iddi ar ei wely angau.[[cite:f26c-lloyd1-powys,f26c-gc-life]] Mae pum prif eglwys Garmon oll o '
    'fewn hen derfynau Powys, ac enwid y sant yn yr arysgrif ar Biler Elise, a adroddai am wrhydri y Brenin Elise yn yr un wlad, Iâl.[[cite:f26c-lloyd1-powys]]',
    '!! v32b-harmon',
    '## Buchedd Garmon',
    'Yn 1937 ysgrifennodd Saunders Lewis y ddrama radio Gymraeg Buchedd Garmon, lle mae Emrys yn cyffelybu Cymru i winllan a drosglwyddwyd o genhedlaeth i genhedlaeth ac yn galw: '
    '‘Sefwch gyda mi yn y bwlch’.[[cite:pm-slew-dwb,mx-slewis-dwb]] Ysgrifennodd Saunders Lewis i Gymru a gofiasai Garmon er ei hanesion cynharaf: yr esgob a atebodd alwad y '
    'Brythoniaid, a safodd gyda hwy ar y maes a rhoi iddynt fuddugoliaeth heb ddiferyn o waed, ac a fendithiodd sylfaenydd tŷ brenhinol. Felly pobl Gristnogol o Brydain a '
    'enillodd y fuddugoliaeth ddi-waed, ac yn eglwysi Garmon ar draws Powys, ym Maes Garmon ac obelisg y Rhual ger yr Wyddgrug, ac yn y ddrama a ysgrifennodd Saunders Lewis yn '
    '1937, cadwodd y Cymry hi’n eiddo iddynt eu hunain. Yng Nghymru mae enw Garmon i’w glywed o hyd yn enwau ei '
    'heglwysi a’i chaeau.[[cite:f26c-lloyd1-germanus,f26c-lloyd1-powys,v32b7-cadw-alleluia]]'])
