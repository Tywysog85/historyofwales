"""Edward II's flight into south Wales and his capture at Pant-y-Brâd near Llantrisant, 16 November 1326: the ten-minute
event page. See src/event_long.py for the format. The event itself is in EVENTS_MORE in src/more.py.

Sources (prefix e2-), each opened and read on 30 November 2026: the Chronicon of Geoffrey le Baker, ed. E. M. Thompson
(1889), with Thompson's notes quoting the Annales Paulini, Knighton, the English Brut and Orleton's answers; Adam
Murimuth's Continuatio Chronicarum, ed. E. M. Thompson (Rolls Series, 1889); the Dictionary of Welsh Biography on Rhys
ap Gruffudd (d. 1356) and Sir Gruffudd Llwyd (d. 1335); the 1909 marble plaque at Pant-y-Brâd (Alan Hughes's Geograph
photograph). The king's rolls and Lewis are the cp- sources in src/place_long_castle_caerphilly.py. The siege of
Caerffili has its own page (event-the-siege-of-caerphilly.html), so this page tells it only in passing.
Left out for want of a source that could be opened: the exact spot of the capture beyond the plaque's own words, and the
names of the men of Glamorgan who were with the king when he was taken.
Editorial: Edward was made Prince of Wales in 1301, aged sixteen, never "as a baby". Rhys ap Hywel and the men of the
hills are told without blame; the Welsh who stood by Edward are told with pride.
"""
from refs import R_R_DAVIES_AGE, JOHN_DAVIES
from refs2 import DWB
from event_long_glyndwr import fig, PD, CC0
from person_long_castle_caerphilly import CLARK_MORGAN
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_s("e2-baker", "Geoffrey le Baker, Chronicon", "Geoffrey le Baker, Chronicon",
   "Chronicon Galfridi le Baker de Swynebroke, ed. Edward Maunde Thompson, pp. 22–26 and 33–34",
   "Clarendon Press, Oxford, 1889", "Clarendon Press, Rhydychen, 1889",
   "Written in the 1340s and 1350s. The king went from Chepstow by ship meaning to reach the island of Lundy, ‘two miles "
   "long every way’; a contrary wind stopped him, and ‘scarce avoiding the cruel tempests of the sea’ he landed in "
   "Glamorgan and went to the abbey and castle of Neath, trusting the Welsh, ‘who promised that they would share life and "
   "death with him’. The queen stayed a month at Hereford and sent Henry, Earl of Leicester, and Master Rhys ap Hywel, a "
   "clerk, Welsh by nation, ‘very well known in all that country’, both with lands near where the king lay. The king, the "
   "younger Despenser, Robert de Baldock and Simon of Reading were taken; the king was given into the Earl of Leicester’s "
   "keeping and brought to Kenilworth, where he stayed all winter ‘in fairly honourable company’. The younger Despenser "
   "was drawn, hanged, beheaded and quartered at Hereford, his head sent to London Bridge. Baker calls Edward ‘the glorious "
   "king Edward’ and, at his death at Berkeley, ‘a most valiant knight’, whose cry woke many in Berkeley to pray for his "
   "soul.",
   "Ysgrifennwyd yn y 1340au a’r 1350au. Aeth y brenin o Gas-gwent ar long gan feddwl cyrraedd Ynys Wair, ‘dwy filltir o "
   "hyd bob ffordd’; rhwystrodd gwynt croes ef, ac ‘prin yn osgoi stormydd creulon y môr’ glaniodd ym Morgannwg ac aeth i "
   "abaty a chastell Castell-nedd, gan ymddiried yn y Cymry, ‘a addawodd y rhannent fywyd ac angau ag ef’. Arhosodd y "
   "frenhines fis yn Henffordd ac anfon Henry, Iarll Caerlŷr, a Meistr Rhys ap Hywel, clerc, Cymro o genedl, ‘adnabyddus "
   "iawn yn yr holl wlad honno’, y ddau â thiroedd ger lle’r oedd y brenin. Daliwyd y brenin, y Despenser ieuengaf, Robert "
   "de Baldock a Simon o Reading; rhoddwyd y brenin yng ngofal Iarll Caerlŷr a’i ddwyn i Kenilworth, lle bu drwy’r gaeaf "
   "‘mewn cwmni go anrhydeddus’. Llusgwyd, crogwyd, torrwyd pen a chwarterwyd y Despenser ieuengaf yn Henffordd, a’i ben "
   "yn cael ei anfon i Bont Llundain. Geilw Baker Edward yn ‘y brenin gogoneddus Edward’ ac, wrth ei farw yn Berkeley, yn "
   "‘farchog dewr iawn’, y deffrodd ei gri lawer yn Berkeley i weddïo dros ei enaid.",
   _AO + "chronicongalfrid00bakeuoft")

_s("e2-notes", "Thompson’s notes to Baker, 1889", "Nodiadau Thompson i Baker, 1889",
   "Chronicon Galfridi le Baker, ed. E. M. Thompson, notes, pp. 196–201",
   "E. M. Thompson, Clarendon Press, 1889", "E. M. Thompson, Clarendon Press, 1889",
   "Thompson quotes the other chronicles. Annales Paulini: on 16 November ‘the lord king Edward, fleeing into Wales, was "
   "taken by the Welsh and led to the castle of Lantrosin near Neath in Wales’; the younger Despenser was taken close by "
   "‘in a certain wood’, with Robert de Baldock, the king’s chancellor, Sir Thomas Wyther, Simon of Reading and many "
   "others, and all were led to Hereford. Edward was at Neath from 5 to 10 November; he gave up the great seal at Hereford "
   "on 20 November, was at Ledbury at the end of November and at Kenilworth on 5 December. Knighton: the Earl of Arundel "
   "was put to death at Hereford on 17 November; crowds met Despenser at Hereford with horns and shouting, and he and "
   "Baldock were dressed with their arms reversed and a crown of nettles. The English Brut: Despenser would eat and drink "
   "nothing after he was taken; ‘chaplettis of sharpe nettelis’ were set on their heads and two squires blew great bugle "
   "horns in their ears; Simon of Reading was hanged on the same gallows. Despenser was put to death on 24 November. "
   "Parliament met on 7 January 1327. Annales Paulini: Simon of Reading, a serjeant ‘who carried the mace before the king’, suffered as Despenser did; Walsingham: he was hanged on the same gallows ten feet lower. Knighton: Baldock was sent to Newgate, where he died the next year. Froissart has the king’s friends say, ‘send to Wales: the Welsh will not fail you’. Jean le Bel: for nine days the wind drove the king’s boat back within sight of shore. Orleton: on Despenser’s capture the king came willingly to the Earl of Lancaster. The queen came by Bury St Edmunds, Cambridge and Dunstable; Edward left London on 2 October; the queen took Bristol on 26 October.",
   "Mae Thompson yn dyfynnu’r croniclau eraill. Annales Paulini: ar 16 Tachwedd ‘daliwyd yr arglwydd frenin Edward, yn "
   "ffoi i Gymru, gan y Cymry a’i arwain i gastell Lantrosin ger Castell-nedd yng Nghymru’; daliwyd y Despenser ieuengaf "
   "gerllaw ‘mewn rhyw goedwig’, gyda Robert de Baldock, canghellor y brenin, Syr Thomas Wyther, Simon o Reading a llawer "
   "eraill, ac arweiniwyd hwy oll i Henffordd. Roedd Edward yng Nghastell-nedd o 5 hyd 10 Tachwedd; ildiodd y sêl fawr yn "
   "Henffordd ar 20 Tachwedd, roedd yn Ledbury ddiwedd Tachwedd ac yn Kenilworth ar 5 Rhagfyr. Knighton: rhoddwyd Iarll "
   "Arundel i farwolaeth yn Henffordd ar 17 Tachwedd; daeth tyrfaoedd i gwrdd â Despenser yn Henffordd â chyrn a bloeddio, "
   "a gwisgwyd ef a Baldock â’u harfau o chwith a choron o ddanadl. Y Brut Saesneg: ni fwytâi nac yfai Despenser ddim wedi "
   "ei ddal; gosodwyd coronau o ddanadl poethion ar eu pennau a chwythodd dau yswain gyrn bual mawr yn eu clustiau; crogwyd "
   "Simon o Reading ar yr un crocbren. Rhoddwyd Despenser i farwolaeth ar 24 Tachwedd. Cyfarfu’r senedd ar 7 Ionawr 1327. Annales Paulini: dioddefodd Simon o Reading, sarsiant ‘a gariai’r byrllysg o flaen y brenin’, fel Despenser; Walsingham: fe’i crogwyd ar yr un crocbren ddeg troedfedd yn is. Knighton: anfonwyd Baldock i Newgate, lle bu farw’r flwyddyn wedyn. Mae Froissart yn rhoi i gyfeillion y brenin y geiriau ‘anfonwch i Gymru: ni fydd y Cymry’n eich siomi’. Jean le Bel: am naw diwrnod gyrrodd y gwynt gwch y brenin yn ôl o fewn golwg i’r lan. Orleton: wedi dal Despenser daeth y brenin o’i wirfodd at Iarll Lancaster. Daeth y frenhines drwy Bury St Edmunds, Caergrawnt a Dunstable; gadawodd Edward Lundain ar 2 Hydref; cipiodd y frenhines Fryste ar 26 Hydref.",
   _AO + "chronicongalfrid00bakeuoft")

_s("e2-murimuth", "Adam Murimuth, Continuatio", "Adam Murimuth, Continuatio",
   "Adae Murimuth Continuatio Chronicarum, ed. E. M. Thompson, Rolls Series 93, pp. 48–54",
   "Eyre and Spottiswoode for HMSO, 1889", "Eyre and Spottiswoode i HMSO, 1889",
   "Murimuth was a clerk of the time. The queen followed the counsel of Roger Mortimer in all things. The elder Despenser was hanged at Bristol. The king lay hidden with a few men on the "
   "Severn, wishing to cross to far parts, but the wind was against him; he landed in Glamorgan and went to the abbey and "
   "castle of Neath, and hid there, trusting the promise of the Welsh. The queen stayed almost a month at Hereford and sent "
   "into Wales the Earl of Lancaster, William la Zouche and Master Rhys ap Hywel, lately freed from prison in London, "
   "‘because they were known in those parts’ and had lands in Wales near where the king lay. They took the king, the "
   "younger Despenser, Robert de Baldock and Simon of Reading, and gave the king to the Earl of Lancaster, his cousin, who "
   "led him ‘by Monmouth and Ledbury and other places’ to his castle of Kenilworth, where he stayed all winter. Later he "
   "was given to Thomas de Berkeley and John Maltravers, taken secretly to Berkeley and moved by night to Corfe and other "
   "places, because they feared that some would come to free him. He died in Berkeley castle on the tenth day before the "
   "kalends of October 1327.",
   "Clerc o’r cyfnod oedd Murimuth. Dilynai’r frenhines gyngor Roger Mortimer ym mhopeth. Crogwyd y Despenser hynaf ym Mryste. Llechai’r brenin gydag ychydig wŷr ar Hafren, yn "
   "dymuno croesi i wledydd pell, ond roedd y gwynt yn ei erbyn; glaniodd ym Morgannwg ac aeth i abaty a chastell "
   "Castell-nedd, a llechu yno, gan ymddiried yn addewid y Cymry. Arhosodd y frenhines bron fis yn Henffordd ac anfon i "
   "Gymru Iarll Lancaster, William la Zouche a Meistr Rhys ap Hywel, a ryddhawyd yn ddiweddar o garchar yn Llundain, ‘am "
   "eu bod yn adnabyddus yn y parthau hynny’ a bod ganddynt diroedd yng Nghymru ger lle’r oedd y brenin. Daliasant y "
   "brenin, y Despenser ieuengaf, Robert de Baldock a Simon o Reading, a rhoi’r brenin i Iarll Lancaster, ei gefnder, a’i "
   "harweiniodd ‘drwy Drefynwy a Ledbury a lleoedd eraill’ i’w gastell yn Kenilworth, lle bu drwy’r gaeaf. Wedyn "
   "rhoddwyd ef i Thomas de Berkeley a John Maltravers, a’i ddwyn yn ddirgel i Berkeley a’i symud liw nos i Corfe a "
   "lleoedd eraill, am eu bod yn ofni y deuai rhai i’w ryddhau. Bu farw yng nghastell Berkeley ar y degfed dydd cyn "
   "calannau Hydref 1327.",
   _AO + "admurimuthconti00robegoog")

_s("e2-dwb-rhys", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
   "RHYS ap GRUFFYDD or ‘Syr RHYS’ (died 1356), nobleman", "Thomas Jones Pierce, Dictionary of Welsh Biography",
   "Thomas Jones Pierce, Y Bywgraffiadur Cymreig",
   "Of the line of Ednyfed Fychan, lord of Llansadwrn in Cantref Mawr, ‘the wealthiest and most influential figure among "
   "the native gentry of the 14th century’. His support of the Despensers made him in 1322 deputy justice of South Wales, "
   "keeper of Dinefwr and Dryslwyn, lord of Narberth and sheriff of Carmarthen. ‘In consequence he was deeply involved in "
   "the crisis over the abdication of Edward II in 1327, and may only have escaped complete destruction by a hasty flight "
   "to Scotland.’ Later restored, he led the Welsh levies of the south-west in Scotland and France, was knighted in 1346, "
   "perhaps after Crécy, and died at Carmarthen on 10 May 1356.",
   "O linach Ednyfed Fychan, arglwydd Llansadwrn yn y Cantref Mawr, ‘y ffigur cyfoethocaf a mwyaf dylanwadol ymysg "
   "uchelwyr brodorol y 14eg ganrif’. Oherwydd ei gefnogaeth i’r Despenseriaid fe’i gwnaed yn 1322 yn ddirprwy ustus De "
   "Cymru, yn geidwad Dinefwr a’r Dryslwyn, yn arglwydd Arberth ac yn siryf Caerfyrddin. Yn sgil hynny bu ganddo ran ddofn "
   "yn yr argyfwng pan ddiorseddwyd Edward II yn 1327, ac efallai mai ffoi ar frys i’r Alban yn unig a’i hachubodd. Wedi "
   "ei adfer, arweiniodd wŷr y de-orllewin yn yr Alban a Ffrainc, fe’i hurddwyd yn farchog yn 1346, efallai wedi Crécy, a "
   "bu farw yng Nghaerfyrddin ar 10 Mai 1356.",
   "https://biography.wales/article/s-RHYS-APG-1356")

_s("e2-dwb-gllwyd", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
   "GRUFFYDD LLWYD, Sir (died 1335)", "J. Goronwy Edwards, Dictionary of Welsh Biography",
   "J. Goronwy Edwards, Y Bywgraffiadur Cymreig",
   "Great-grandson of Ednyfed Fychan, lord of Tregarnedd in Anglesey. A knight when in 1301 he did homage to Edward of "
   "Caernarfon as the new Prince of Wales, he became a member of the prince’s household. The first Welshman to be widely "
   "used as sheriff in North Wales. ‘Edward of Caernarvon, both as prince and as king, put great trust in him.’ In January "
   "1322, at the king’s word, he took the castles of Holt, Welshpool and Chirk. ‘He remained a consistent partisan of "
   "Edward II to the end: in 1327 he evaded appearing as one of the Merionethshire representatives in the Parliament "
   "which saw the final formalities of the king’s overthrow.’ He died shortly before 12 July 1335.",
   "Gorŵyr i Ednyfed Fychan, arglwydd Tregarnedd ym Môn. Roedd yn farchog pan dalodd wrogaeth yn 1301 i Edward o "
   "Gaernarfon fel Tywysog Cymru newydd, a daeth yn aelod o lys y tywysog. Y Cymro cyntaf i’w ddefnyddio’n eang yn siryf "
   "yng Ngogledd Cymru. Rhoddodd Edward o Gaernarfon, yn dywysog ac yn frenin, ymddiriedaeth fawr ynddo. Ym mis Ionawr "
   "1322, ar air y brenin, cipiodd gestyll Holt, y Trallwng a’r Waun. Arhosodd yn gefnogwr ffyddlon i Edward II hyd y "
   "diwedd: yn 1327 llwyddodd i osgoi bod yn un o gynrychiolwyr Meirionnydd yn y senedd a welodd ddiorseddu’r brenin. Bu "
   "farw ychydig cyn 12 Gorffennaf 1335.",
   "https://biography.wales/article/s-GRUF-LLW-1335")

_s("e2-plaque", "The Pant-y-Brâd stone, 1909", "Carreg Pant-y-Brâd, 1909",
   "Pant y Brad plaque (photograph, Geograph ST0287)", "Alan Hughes, Geograph Britain and Ireland",
   "Alan Hughes, Geograph Britain and Ireland",
   "A marble plaque set in a wall on the old road between Tonyrefail and Llantrisant. It reads: ‘Pant-y-Brâd opposite, "
   "on Nov. 16th 1326, was captured King Edward 2nd (Edward of Caernarvon). The guide of captors was Rev. Rhys Hywel "
   "(Rhys o’r Mynydd). Nov. 16th 1909.’",
   "Plac marmor mewn wal ar yr hen ffordd rhwng Tonyrefail a Llantrisant. Mae’n dweud (yn Saesneg): ‘Pant-y-Brâd "
   "gyferbyn, ar 16 Tachwedd 1326, y daliwyd y Brenin Edward II (Edward o Gaernarfon). Tywysydd y rhai a’i daliodd oedd y "
   "Parch. Rhys Hywel (Rhys o’r Mynydd). 16 Tachwedd 1909.’",
   "https://www.geograph.org.uk/photo/6532521")

_EDWARD = fig("Edward II - British Library Royal 20 A ii f10 (detail).jpg", "Unknown medieval artist", PD,
              "Edward II receives his crown, from a chronicle of England made in the early fourteenth century (British Library, Royal MS 20 A ii)",
              "Edward II yn derbyn ei goron, o gronicl o Loegr a wnaed ddechrau’r bedwaredd ganrif ar ddeg (Y Llyfrgell Brydeinig, Royal MS 20 A ii)", 957, 944)
_NEATH = fig("74 Neath Abbey 6th Nov 2010 (5) (6378219687).jpg", "Gareth Lovering Photography", _SA2,
             "The ruins of Neath Abbey, where the king hid from 5 to 10 November 1326",
             "Adfeilion Abaty Nedd, lle llechodd y brenin o 5 hyd 10 Tachwedd 1326", 1600, 1200)
_PLAQUE = fig("Pant y Brad plaque - geograph.org.uk - 6532521.jpg", "Alan Hughes", _SA2,
              "The marble stone of 1909 at Pant-y-Brâd, on the old road between Tonyrefail and Llantrisant",
              "Carreg farmor 1909 ym Mhant-y-Brâd, ar yr hen ffordd rhwng Tonyrefail a Llantrisant", 2010, 1565)
_LLANT = fig("Llantrisant Castle - geograph.org.uk - 6329169.jpg", "Alan Hughes", _SA2,
             "What is left of Llantrisant Castle, which the king had put in the keeping of three Welshmen",
             "Yr hyn sy’n weddill o Gastell Llantrisant, a roddodd y brenin yng ngofal tri Chymro", 1536, 2048)
_HUGH = fig("BNMsFr2643FroissartFol97vExecHughDespenser.jpg", "Loyset Liédet", PD,
            "The death of Hugh Despenser at Hereford, painted in a fifteenth-century copy of Froissart’s chronicles",
            "Marwolaeth Hugh Despenser yn Henffordd, wedi’i phaentio mewn copi o groniclau Froissart o’r bymthegfed ganrif", 1414, 1380)
_TOMB = fig("Tomb of Edward II, Gloucester Cathedral 02.jpg", "Poliphilo", CC0,
            "The tomb of Edward of Caernarfon in Gloucester Cathedral",
            "Beddrod Edward o Gaernarfon yn Eglwys Gadeiriol Caerloyw", 3670, 4894)

LONG["The capture of Edward II in Wales"] = dict(
    top="edward",
    figs={"edward": _EDWARD, "neath": _NEATH, "plaque": _PLAQUE, "llant": _LLANT, "hugh": _HUGH, "tomb": _TOMB},
    refs=[CLARK_MORGAN, DWB, R_R_DAVIES_AGE, JOHN_DAVIES],
    en=[
        "In the autumn of 1326 a king of England rode into the hills of Glamorgan looking for friends. He was Edward II, called in his own day Edward of Caernarfon, because he had been born in Wales. His queen had raised an army against him and his favourite, Hugh Despenser. Every road in England was closing. So he turned to Wales, the land of his birth and of his first title, and he trusted the Welsh to keep him safe.[[cite:e2-baker,e2-murimuth]]",
        "For six weeks he moved from castle to abbey across south Wales: Chepstow, Cardiff, Caerffili, Margam and Neath. On 16 November 1326, in the hills between Neath and Llantrisant, he was taken. A marble stone beside the old road near Tonyrefail still marks the place, which has been called Pant-y-Brâd ever since. This is the story of those weeks, told from the chronicles of the time and the king’s own letters.[[cite:e2-notes,e2-plaque,cp-cpr-1326]]",
        "|| The king | Edward II, Edward of Caernarfon, born at Caernarfon in 1284, Prince of Wales from 1301[[cite:g05-cadw-caernarfon-more]]",
        "|| His road | Gloucester, Tintern, Chepstow, Cardiff, Caerffili, Margam, Neath[[cite:cp-cpr-1326]]",
        "|| Taken | 16 November 1326, at Pant-y-Brâd near Llantrisant[[cite:e2-notes,e2-plaque]]",
        "|| With him | Hugh Despenser, lord of Glamorgan; Robert de Baldock, his chancellor; Simon of Reading[[cite:e2-notes]]",
        "## A Prince Born in Wales",
        "To understand why Edward fled to Wales, begin with his birth. He was born in the new castle at Caernarfon on 25 April 1284, less than two years after the death of Llywelyn ap Gruffudd. He was not made Prince of Wales as a baby. That came in 1301, when he was sixteen, and in that year he was presented to the Welsh nobility as a prince ‘that was borne in Wales and could speak never a word of English’.[[cite:g05-cadw-caernarfon-more]]",
        "The men of Wales came to know him as their prince. Sir Gruffudd Llwyd of Tregarnedd in Môn, a great-grandson of Ednyfed Fychan, did homage to Edward of Caernarfon in 1301 and became a member of his household. The Dictionary of Welsh Biography says that Edward, ‘both as prince and as king, put great trust in him’.[[cite:e2-dwb-gllwyd]]",
        "That trust was repaid. In 1321 the great lords of the March, led by Roger Mortimer of Chirk, turned against the king. In January 1322, at Edward’s word, Gruffudd Llwyd raised the men of north Wales and took the castles of Holt, Welshpool and Chirk, and the Mortimers gave in.[[cite:e2-dwb-gllwyd]] In the south, Rhys ap Gruffudd of Llansadwrn, of the same proud line of Ednyfed Fychan, rose high in the king’s service. In 1322 he became deputy justice of South Wales, keeper of Dinefwr and Dryslwyn, and sheriff of Carmarthen.[[cite:e2-dwb-rhys]]",
        "So when the storm broke over Edward in 1326, he had good reason to look west. Froissart, writing later in France, puts these words into the mouths of the king’s friends: send for help, and above all to Wales, for the Welsh will not fail you.[[cite:e2-notes]]",
        "## The Queen’s Army",
        "The storm came from his own family. Queen Isabella, a daughter of the king of France, came against her husband with an army. With her was their eldest son, the young Edward, and at her side was Roger Mortimer, lord of Wigmore, whose counsel she followed in everything, says Murimuth. The king’s own letters of those weeks call them simply ‘the invaders’.[[cite:e2-murimuth,cp-cpr-1326]]",
        "Their quarrel was with the Despensers, father and son, both named Hugh, the men closest to the king. The younger Hugh was lord of Glamorgan through his wife, Eleanor de Clare, and held the great castles of Cardiff and Caerffili.[[cite:cp-cpr-1326,cp-lom-157]] Few in England would fight for him. The queen’s army came on through Bury St Edmunds, Cambridge and Dunstable, and the king left London on 2 October.[[cite:e2-notes]]",
        "## West Across the Severn",
        "The king’s letters, each dated where it was sealed, trace his road. He was at Gloucester on 11 October and at Tintern on 14 October, beside the abbey in the Wye valley. He was at Chepstow on 20 October.[[cite:cp-cpr-1326]] He left the elder Despenser to hold Bristol. The queen took Bristol on 26 October, and there the old man was hanged.[[cite:e2-notes,e2-murimuth]]",
        "At Chepstow the king took ship, with the younger Despenser, Robert de Baldock and a few men. Geoffrey le Baker says he meant to sail to the island of Lundy, out in the Bristol Channel, ‘two miles long every way’, rich in pasture and rabbits and pigeons, with fresh springs and only one way up from the sea, where two men could hardly walk side by side.[[cite:e2-baker]]",
        "The wind was against him. Murimuth says the king lay hidden with a few men on the Severn, wishing to cross to far parts, but could not. Baker says that, ‘scarce avoiding the cruel tempests of the sea’, he came to land in Glamorgan.[[cite:e2-murimuth,e2-baker]] A French writer, Jean le Bel, later made a miracle of it: for nine days the little boat was driven back each time within sight of the shore.[[cite:e2-notes]]",
        "## Six Days at Caerffili",
        "By 27 October the king was at Cardiff, in Despenser’s chief castle, and from 29 October to 2 November his letters are dated at Caerffili.[[cite:cp-cpr-1326]] From there he called on the Welsh. Welshmen were named to raise the people of Machen and Gwynllŵg, Senghennydd, Usk, Meisgyn and Glyn Rhondda ‘against the invaders’, and Rhys ap Gruffudd was to bring the men of Pembroke.[[cite:cp-cpr-1326]]",
        "One order matters for the end of this story. The keeping of the castle of Llantrisant, on its hilltop above the Vale, was given to three Welshmen: Dafydd ap Meurig, Hywel Sais and Gruffudd ap Ieuan.[[cite:cp-cpr-1326]] The king was putting his trust in the men of Glamorgan. He also sent the abbot of Neath, with Rhys ap Gruffudd and others, to speak with the queen and his son.[[cite:cp-cpr-1326]] Nothing came of it. The great castle of Caerffili was left strongly held, and it would hold out for him long after he was taken. Its siege has a page of its own.[[cite:cp-cpr-1326,cp-cpr-1327]]",
        "!! neath",
        "## Hiding at Neath Abbey",
        "On 4 November the king was at Margam, the great Cistercian abbey by the sea. From 5 to 10 November his letters are dated at Neath.[[cite:cp-cpr-1326,e2-notes]] Both chroniclers say the same thing about why he went there. Murimuth says he went to ‘the abbey and castle of Neath’ and hid there, trusting the promise of the Welsh.[[cite:e2-murimuth]] Baker says more. The Welsh, he writes, ‘promised that they would share life and death with him’.[[cite:e2-baker]]",
        "Those are proud words to find in an English chronicle. A king of England, driven out of his own kingdom, put his life in the hands of the Cymry of Glamorgan, and they gave him their word. For a week he lay among the monks of Neath, in the abbey founded about 1129 by Richard de Granville, while the queen’s army gathered on the border.[[cite:e2-baker,e2-murimuth]]",
        "It was the last week of his reign in which he was truly free. Across Glamorgan his officers were still at work. The rolls of those days order men to guard the coast between the Taff and the Tawe, and tell Roger Graunt, constable of Cardiff, to give that castle up to no one without the word of the king or of Despenser himself.[[cite:cp-cpr-1326]]",
        "## The Search in the Hills",
        "Queen Isabella had come to Hereford, where she stayed almost a month. From there she sent a small force into Wales to find the king. Murimuth names its leaders: Henry, Earl of Lancaster, the king’s own cousin; William la Zouche; and Master Rhys ap Hywel, who had lately been freed from prison in London. They were chosen, he says, ‘because they were known in those parts’, and each of them held lands in Wales near where the king lay.[[cite:e2-murimuth,e2-baker]]",
        "Rhys ap Hywel was a Welshman and a man of learning. Baker calls him a clerk, ‘Welsh by nation’, very well known in all that country.[[cite:e2-baker]] He had been caught up in the lords’ rising against the Despensers in 1322, and had been sent prisoner to Dover.[[cite:e2-notes]] He knew the hills and their people, and the people knew him. Local memory gave him another name, Rhys o’r Mynydd, Rhys of the Mountain.[[cite:e2-plaque]]",
        "The king did not stay at Neath. After 10 November he left the abbey, and he was next found in the hills near Llantrisant, the castle he had put in Welsh keeping only days before.[[cite:e2-notes,cp-cpr-1326]] The searchers came after him with the help of men of the country.[[cite:e2-murimuth]]",
        "!! plaque",
        "## Taken at Pant-y-Brâd",
        "The end came on 16 November 1326. The Annales Paulini, written in London at the time, say that on that day ‘the lord king Edward, fleeing into Wales, was taken by the Welsh and led to the castle of Lantrosin near Neath’. Lantrosin is Llantrisant. Hugh Despenser was taken close by, ‘in a certain wood’, and with them Robert de Baldock, the king’s chancellor, Sir Thomas Wyther, Simon of Reading and many others.[[cite:e2-notes]]",
        "Murimuth tells the same story more briefly: the earl and his companions took the king, Despenser, Baldock and Simon of Reading, and did not trouble themselves with the rest of the king’s household.[[cite:e2-murimuth]] Samuel Lewis, in 1834, also writes that the two were taken at or near Llantrisant.[[cite:cp-lewis]]",
        "The people of the valley kept the place in memory. On 16 November 1909, 583 years to the day, they set a marble stone in a wall on the old road between Tonyrefail and Llantrisant. It reads: ‘Pant-y-Brâd opposite, on Nov. 16th 1326, was captured King Edward 2nd (Edward of Caernarvon). The guide of captors was Rev. Rhys Hywel (Rhys o’r Mynydd).’[[cite:e2-plaque]]",
        "Pant-y-Brâd means the Hollow of Treachery. The name keeps the sorrow of that day. The king of England had trusted the Welsh hills to hide him, and it was a man of those hills who led the searchers to him. The Welsh did not forget either the trust or its end.[[cite:e2-plaque,e2-baker]]",
        "!! llant",
        "## From Llantrisant to Kenilworth",
        "The prisoners were taken first to Llantrisant castle, and then out of Wales. The king was given into the keeping of the Earl of Lancaster, who led him, says Murimuth, ‘by Monmouth and Ledbury and other places’ to his castle of Kenilworth.[[cite:e2-murimuth,e2-notes]] On 20 November, at Hereford, the great seal of England was taken from him. He was at Ledbury at the end of November, and at Kenilworth by 5 December.[[cite:e2-notes]]",
        "There he stayed all winter. Even Baker, who loved the queen’s party little, says he was kept ‘in fairly honourable company’, and no worse than a captive king ought to be.[[cite:e2-baker]] Adam Orleton, Bishop of Hereford, later said that the king had come willingly to his cousin of Lancaster once Despenser was taken, as if freed from the man who had held him captive.[[cite:e2-notes]]",
        "## The End of Hugh Despenser",
        "For Despenser there was no mercy. The Earl of Arundel, one of his friends, had already been put to death at Hereford on 17 November.[[cite:e2-notes]] The English Brut says that after he was taken Despenser would eat nothing and drink nothing, ‘for he wiste to have no mercie’, and that he grew so weak from fasting that he was judged at Hereford and not in London.[[cite:e2-notes]]",
        "Knighton tells of the day he was brought into Hereford. Crowds came out from every side, blowing horns and shouting, so that no great man had ever been met with such a noise. Despenser and Baldock were dressed in coats bearing their arms reversed, with a crown of nettles on their heads, and verses from the psalm ‘Why boastest thou thyself in mischief?’ were written on their clothes.[[cite:e2-notes]]",
        "On 24 November Hugh Despenser was drawn, hanged, beheaded and quartered at Hereford. His head was sent to London Bridge and his quarters to four towns of England.[[cite:e2-baker,e2-notes]] Simon of Reading, who had carried the king’s mace, was hanged on the same gallows, ten feet below him. Robert de Baldock was sent to prison in London, where he died the next year.[[cite:e2-notes]]",
        "!! hugh",
        "## Llywelyn Bren Remembered",
        "In Glamorgan, Despenser’s fall was remembered beside another death. Ten years before, Llywelyn Bren, lord in Senghennydd, had risen against the king’s keeper of Glamorgan, and had given himself up to save his people, with a promise of grace. Despenser and his father took him to Cardiff and put him to death there, though they had no lawful right to judge him.[[cite:cp-gesta-1321]]",
        "Now the man who had killed Llywelyn Bren had died the same death. After Edward II was put from his throne, on 11 February 1327, Llywelyn’s sons, Gruffudd, John, Meurig, Roger, William and Llywelyn, won back their father’s lands in Senghennydd.[[cite:pg-bren-dwb]] The line of Ifor Bach returned to the hills above Caerffili.",
        "## The Welsh Who Stood by Edward",
        "Not all of Wales turned from Edward of Caernarfon. His old friend Sir Gruffudd Llwyd stayed loyal to the end. In January 1327 parliament met at Westminster to put the king from his throne.[[cite:e2-notes]] Gruffudd Llwyd was one of the men chosen to speak for Merioneth, and he found a way not to be there. The Dictionary of Welsh Biography calls him ‘a consistent partisan of Edward II to the end’.[[cite:e2-dwb-gllwyd]]",
        "In the south, Rhys ap Gruffudd of Llansadwrn was ‘deeply involved in the crisis over the abdication of Edward II in 1327’, and had to flee to Scotland to save himself.[[cite:e2-dwb-rhys]] He came back, won back his lands, and lived to be the greatest of the Welsh captains of his day, at Crécy and beyond.[[cite:e2-dwb-rhys]]",
        "The new rulers knew that the captive king still had friends. Murimuth says that in the spring of 1327 Edward was taken secretly from Kenilworth to Berkeley castle, and then moved by night to Corfe and other hidden places, because his keepers ‘feared that some would come to free him’.[[cite:e2-murimuth]]",
        "## Berkeley and Gloucester",
        "In January 1327 parliament accepted the young Edward, about fifteen years old, as king in his father’s place, and on 1 February he was crowned at Westminster as Edward III.[[cite:e2-baker,e2-notes]] His father was kept at Berkeley, a month at a time by Thomas de Berkeley, who treated him kindly, and by John Maltravers, who did not.[[cite:e2-murimuth]]",
        "Edward of Caernarfon died in Berkeley castle in September 1327. Murimuth gives the day as the tenth before the kalends of October.[[cite:e2-murimuth]] Baker, who wrote some years later, tells of a cruel death, and of a cry that woke many in the town of Berkeley to pray for his soul. He calls Edward ‘a most valiant knight’, and the glorious king.[[cite:e2-baker]]",
        "Treasure of his was found afterwards at Caerffili. Out of ‘the king’s money lately found in Kaerfilli castle’, £500 was paid to Thomas de Berkeley towards the costs of ‘the late king’.[[cite:cp-ccr-1327]] The prince born at Caernarfon was laid to rest in the abbey church at Gloucester, now Gloucester Cathedral, where his tomb still stands.",
        "!! tomb",
        "## What the Story Tells Us",
        "The flight of 1326 shows something often forgotten. Some forty years after the conquest of 1282–3, a king of England, in his hour of need, turned not to England but to Wales. He was born at Caernarfon, he had been Prince of Wales, and Welshmen such as Gruffudd Llwyd and Rhys ap Gruffudd had served him well.[[cite:e2-dwb-gllwyd,e2-dwb-rhys]]",
        "It shows, too, how much power the Welsh gentry of the fourteenth century held. Welshmen kept the castle of Llantrisant, raised the men of the valleys and spoke for the king to the queen.[[cite:cp-cpr-1326]] And a Welshman, Rhys ap Hywel, knew the country well enough to find a king hidden in it.[[cite:e2-baker]] Every side in the struggle of 1326 needed the Cymry.",
        "## Visiting Today",
        "The places of the story can still be seen. The ruins of Neath Abbey stand on the west side of Neath. Llantrisant castle, where the king was first held, is a broken tower on the hilltop by the parish church. The marble stone of Pant-y-Brâd is set in a wall on the old road between Tonyrefail and Llantrisant, a short way north of the town.[[cite:e2-plaque]] At Caerffili, Despenser’s great hall still stands in the inner ward.[[cite:cp-cadw-lb]] Edward’s tomb is in Gloucester Cathedral.",
        "## More on This Story",
        "-> event-the-siege-of-caerphilly.html | The siege of Caerffili, 1326–1327",
        "-> town-llantrisant.html | Llantrisant",
        "-> place-neathabbey.html | Neath Abbey",
        "-> place-caerffili.html | Caerphilly Castle",
        "-> place-margam.html | Margam Abbey",
        "-> person-llywelyn-bren.html | Llywelyn Bren, lord in Senghennydd",
    ],
    cy=[
        "Yn hydref 1326 marchogodd brenin Lloegr i fryniau Morgannwg i chwilio am gyfeillion. Edward II oedd hwnnw, a elwid yn ei ddydd yn Edward o Gaernarfon, am iddo gael ei eni yng Nghymru. Roedd ei frenhines wedi codi byddin yn ei erbyn ef a’i ffefryn, Hugh Despenser. Roedd pob ffordd yn Lloegr yn cau. Felly trodd at Gymru, gwlad ei eni a’i deitl cyntaf, ac ymddiried yn y Cymry i’w gadw’n ddiogel.[[cite:e2-baker,e2-murimuth]]",
        "Am chwe wythnos symudodd o gastell i abaty ar draws de Cymru: Cas-gwent, Caerdydd, Caerffili, Margam a Chastell-nedd. Ar 16 Tachwedd 1326, yn y bryniau rhwng Castell-nedd a Llantrisant, fe’i daliwyd. Mae carreg farmor ger yr hen ffordd yn ymyl Tonyrefail yn dal i nodi’r fan, a elwir yn Bant-y-Brâd byth ers hynny. Dyma hanes yr wythnosau hynny, o groniclau’r cyfnod a llythyrau’r brenin ei hun.[[cite:e2-notes,e2-plaque,cp-cpr-1326]]",
        "|| Y brenin | Edward II, Edward o Gaernarfon, a anwyd yng Nghaernarfon yn 1284, Tywysog Cymru o 1301[[cite:g05-cadw-caernarfon-more]]",
        "|| Ei daith | Caerloyw, Tyndyrn, Cas-gwent, Caerdydd, Caerffili, Margam, Castell-nedd[[cite:cp-cpr-1326]]",
        "|| Ei ddal | 16 Tachwedd 1326, ym Mhant-y-Brâd ger Llantrisant[[cite:e2-notes,e2-plaque]]",
        "|| Gydag ef | Hugh Despenser, arglwydd Morgannwg; Robert de Baldock, ei ganghellor; Simon o Reading[[cite:e2-notes]]",
        "## Tywysog a Anwyd yng Nghymru",
        "I ddeall pam y ffodd Edward i Gymru, rhaid dechrau gyda’i eni. Fe’i ganed yn y castell newydd yng Nghaernarfon ar 25 Ebrill 1284, lai na dwy flynedd wedi marw Llywelyn ap Gruffudd. Ni wnaed ef yn Dywysog Cymru yn faban. Daeth hynny yn 1301, pan oedd yn un ar bymtheg oed, ac yn y flwyddyn honno fe’i cyflwynwyd i uchelwyr Cymru fel tywysog ‘that was borne in Wales and could speak never a word of English’.[[cite:g05-cadw-caernarfon-more]]",
        "Daeth gwŷr Cymru i’w adnabod fel eu tywysog. Talodd Syr Gruffudd Llwyd o Dregarnedd ym Môn, gorŵyr i Ednyfed Fychan, wrogaeth i Edward o Gaernarfon yn 1301 a dod yn aelod o’i lys. Dywed y Bywgraffiadur Cymreig i Edward, yn dywysog ac yn frenin, roi ymddiriedaeth fawr ynddo.[[cite:e2-dwb-gllwyd]]",
        "Talwyd yr ymddiriedaeth honno’n ôl. Yn 1321 trodd arglwyddi mawr y Mers, dan arweiniad Roger Mortimer o’r Waun, yn erbyn y brenin. Ym mis Ionawr 1322, ar air Edward, cododd Gruffudd Llwyd wŷr gogledd Cymru a chipio cestyll Holt, y Trallwng a’r Waun, ac ildiodd y Mortimeriaid.[[cite:e2-dwb-gllwyd]] Yn y de, cododd Rhys ap Gruffudd o Lansadwrn, o’r un llinach falch ag Ednyfed Fychan, yn uchel yng ngwasanaeth y brenin. Yn 1322 daeth yn ddirprwy ustus De Cymru, yn geidwad Dinefwr a’r Dryslwyn, ac yn siryf Caerfyrddin.[[cite:e2-dwb-rhys]]",
        "Felly pan dorrodd y storm dros Edward yn 1326, roedd ganddo reswm da i edrych tua’r gorllewin. Mae Froissart, a ysgrifennai’n ddiweddarach yn Ffrainc, yn rhoi’r geiriau hyn yng ngenau cyfeillion y brenin: anfonwch am help, ac yn anad dim i Gymru, oherwydd ni fydd y Cymry’n eich siomi.[[cite:e2-notes]]",
        "## Byddin y Frenhines",
        "Daeth y storm o’i deulu ei hun. Daeth y Frenhines Isabella, merch i frenin Ffrainc, yn erbyn ei gŵr gyda byddin. Gyda hi roedd eu mab hynaf, yr Edward ifanc, ac wrth ei hochr roedd Roger Mortimer, arglwydd Wigmore, y dilynai ei gyngor ym mhopeth, medd Murimuth. Mae llythyrau’r brenin ei hun yn yr wythnosau hynny’n eu galw’n syml yn ‘oresgynwyr’.[[cite:e2-murimuth,cp-cpr-1326]]",
        "Roedd eu cweryl â’r Despenseriaid, tad a mab, y ddau o’r enw Hugh, y gwŷr agosaf at y brenin. Roedd yr Hugh ieuengaf yn arglwydd Morgannwg drwy ei wraig, Eleanor de Clare, ac yn dal cestyll mawr Caerdydd a Chaerffili.[[cite:cp-cpr-1326,cp-lom-157]] Prin oedd y rhai yn Lloegr a ymladdai drosto. Daeth byddin y frenhines drwy Bury St Edmunds, Caergrawnt a Dunstable, a gadawodd y brenin Lundain ar 2 Hydref.[[cite:e2-notes]]",
        "## Tua’r Gorllewin dros Hafren",
        "Mae llythyrau’r brenin, pob un wedi’i ddyddio lle’i seliwyd, yn olrhain ei daith. Roedd yng Nghaerloyw ar 11 Hydref ac yn Nhyndyrn ar 14 Hydref, ger yr abaty yn nyffryn Gwy. Roedd yng Nghas-gwent ar 20 Hydref.[[cite:cp-cpr-1326]] Gadawodd y Despenser hynaf i ddal Bryste. Cipiodd y frenhines Fryste ar 26 Hydref, ac yno crogwyd yr hen ŵr.[[cite:e2-notes,e2-murimuth]]",
        "Yng Nghas-gwent aeth y brenin ar long, gyda’r Despenser ieuengaf, Robert de Baldock ac ychydig wŷr. Dywed Geoffrey le Baker ei fod yn bwriadu hwylio i Ynys Wair, allan ym Môr Hafren, ‘dwy filltir o hyd bob ffordd’, yn gyfoethog o borfa, cwningod a cholomennod, gyda ffynhonnau croyw ac un ffordd yn unig i fyny o’r môr, lle prin y gallai dau ddyn gerdded ochr yn ochr.[[cite:e2-baker]]",
        "Roedd y gwynt yn ei erbyn. Dywed Murimuth fod y brenin yn llechu gydag ychydig wŷr ar Hafren, yn dymuno croesi i wledydd pell, ond na allai. Dywed Baker iddo, ‘prin yn osgoi stormydd creulon y môr’, ddod i dir ym Morgannwg.[[cite:e2-murimuth,e2-baker]] Gwnaeth awdur o Ffrancwr, Jean le Bel, wyrth ohono’n ddiweddarach: am naw diwrnod gyrrwyd y cwch bach yn ôl bob tro o fewn golwg i’r lan.[[cite:e2-notes]]",
        "## Chwe Diwrnod yng Nghaerffili",
        "Erbyn 27 Hydref roedd y brenin yng Nghaerdydd, ym mhrif gastell Despenser, ac o 29 Hydref hyd 2 Tachwedd mae ei lythyrau wedi’u dyddio yng Nghaerffili.[[cite:cp-cpr-1326]] Oddi yno galwodd ar y Cymry. Enwyd Cymry i godi pobl Machen a Gwynllŵg, Senghennydd, Brynbuga, Meisgyn a Glynrhondda ‘yn erbyn y goresgynwyr’, ac roedd Rhys ap Gruffudd i ddod â gwŷr Penfro.[[cite:cp-cpr-1326]]",
        "Mae un gorchymyn yn bwysig i ddiwedd yr hanes hwn. Rhoddwyd castell Llantrisant, ar ben ei fryn uwchben y Fro, yng ngofal tri Chymro: Dafydd ap Meurig, Hywel Sais a Gruffudd ap Ieuan.[[cite:cp-cpr-1326]] Roedd y brenin yn rhoi ei ffydd yng ngwŷr Morgannwg. Anfonodd hefyd abad Castell-nedd, gyda Rhys ap Gruffudd ac eraill, i siarad â’r frenhines a’i fab.[[cite:cp-cpr-1326]] Ni ddaeth dim o hynny. Gadawyd castell mawr Caerffili dan warchodaeth gref, a byddai’n dal allan drosto ymhell wedi ei ddal. Mae gan ei warchae dudalen ei hun.[[cite:cp-cpr-1326,cp-cpr-1327]]",
        "!! neath",
        "## Llechu yn Abaty Nedd",
        "Ar 4 Tachwedd roedd y brenin ym Margam, yr abaty Sistersaidd mawr ger y môr. O 5 hyd 10 Tachwedd mae ei lythyrau wedi’u dyddio yng Nghastell-nedd.[[cite:cp-cpr-1326,e2-notes]] Mae’r ddau groniclydd yn dweud yr un peth am pam yr aeth yno. Dywed Murimuth iddo fynd i ‘abaty a chastell Castell-nedd’ a llechu yno, gan ymddiried yn addewid y Cymry.[[cite:e2-murimuth]] Dywed Baker fwy. Roedd y Cymry, meddai, wedi addo ‘y rhannent fywyd ac angau ag ef’.[[cite:e2-baker]]",
        "Dyna eiriau balch i’w cael mewn cronicl Saesneg. Rhoddodd brenin Lloegr, wedi’i yrru o’i deyrnas ei hun, ei fywyd yn nwylo Cymry Morgannwg, a rhoesant hwythau eu gair iddo. Am wythnos bu ymhlith mynaich Nedd, yn yr abaty a sefydlwyd tua 1129 gan Richard de Granville, tra oedd byddin y frenhines yn ymgasglu ar y ffin.[[cite:e2-baker,e2-murimuth]]",
        "Hon oedd yr wythnos olaf o’i deyrnasiad pan oedd yn wirioneddol rydd. Ar draws Morgannwg roedd ei swyddogion wrth eu gwaith o hyd. Mae rholiau’r dyddiau hynny’n gorchymyn gwŷr i warchod yr arfordir rhwng Taf a Thawe, ac yn dweud wrth Roger Graunt, cwnstabl Caerdydd, am beidio ag ildio’r castell hwnnw i neb heb air y brenin neu Despenser ei hun.[[cite:cp-cpr-1326]]",
        "## Chwilio yn y Bryniau",
        "Roedd y Frenhines Isabella wedi dod i Henffordd, lle bu bron fis. Oddi yno anfonodd lu bach i Gymru i ddod o hyd i’r brenin. Mae Murimuth yn enwi ei arweinwyr: Henry, Iarll Lancaster, cefnder y brenin ei hun; William la Zouche; a Meistr Rhys ap Hywel, a ryddhawyd yn ddiweddar o garchar yn Llundain. Fe’u dewiswyd, meddai, ‘am eu bod yn adnabyddus yn y parthau hynny’, ac roedd gan bob un ohonynt diroedd yng Nghymru ger lle’r oedd y brenin.[[cite:e2-murimuth,e2-baker]]",
        "Cymro a gŵr dysgedig oedd Rhys ap Hywel. Geilw Baker ef yn glerc, ‘Cymro o genedl’, adnabyddus iawn yn yr holl wlad honno.[[cite:e2-baker]] Roedd wedi bod yng ngwrthryfel yr arglwyddi yn erbyn y Despenseriaid yn 1322, a’i anfon yn garcharor i Dover.[[cite:e2-notes]] Roedd yn adnabod y bryniau a’u pobl, a’r bobl yn ei adnabod yntau. Rhoes y cof lleol enw arall iddo, Rhys o’r Mynydd.[[cite:e2-plaque]]",
        "Nid arhosodd y brenin yng Nghastell-nedd. Wedi 10 Tachwedd gadawodd yr abaty, a’r tro nesaf y cafwyd ef roedd yn y bryniau ger Llantrisant, y castell a roddasai yng ngofal Cymry ddyddiau ynghynt.[[cite:e2-notes,cp-cpr-1326]] Daeth y chwilwyr ar ei ôl gyda help gwŷr y wlad.[[cite:e2-murimuth]]",
        "!! plaque",
        "## Ei Ddal ym Mhant-y-Brâd",
        "Daeth y diwedd ar 16 Tachwedd 1326. Dywed yr Annales Paulini, a ysgrifennwyd yn Llundain ar y pryd, i’r ‘arglwydd frenin Edward, yn ffoi i Gymru’ y diwrnod hwnnw gael ei ddal gan y Cymry a’i arwain i gastell Lantrosin ger Castell-nedd. Llantrisant yw Lantrosin. Daliwyd Hugh Despenser gerllaw, ‘mewn rhyw goedwig’, a chyda hwy Robert de Baldock, canghellor y brenin, Syr Thomas Wyther, Simon o Reading a llawer eraill.[[cite:e2-notes]]",
        "Mae Murimuth yn adrodd yr un hanes yn fyrrach: daliodd yr iarll a’i gymdeithion y brenin, Despenser, Baldock a Simon o Reading, heb boeni am weddill teulu’r brenin.[[cite:e2-murimuth]] Ysgrifenna Samuel Lewis hefyd, yn 1834, i’r ddau gael eu dal yn Llantrisant neu gerllaw.[[cite:cp-lewis]]",
        "Cadwodd pobl y cwm y fan yn eu cof. Ar 16 Tachwedd 1909, 583 o flynyddoedd i’r diwrnod, gosodasant garreg farmor mewn wal ar yr hen ffordd rhwng Tonyrefail a Llantrisant. Mae’n dweud, yn Saesneg, mai gyferbyn, ym Mhant-y-Brâd, ar 16 Tachwedd 1326, y daliwyd y Brenin Edward II, Edward o Gaernarfon, ac mai tywysydd y rhai a’i daliodd oedd y Parch. Rhys Hywel, Rhys o’r Mynydd.[[cite:e2-plaque]]",
        "Ystyr Pant-y-Brâd yw pant y bradychu. Mae’r enw’n cadw tristwch y dydd hwnnw. Roedd brenin Lloegr wedi ymddiried ym mryniau Cymru i’w guddio, a gŵr o’r bryniau hynny a arweiniodd y chwilwyr ato. Ni anghofiodd y Cymry na’r ymddiriedaeth na’i diwedd.[[cite:e2-plaque,e2-baker]]",
        "!! llant",
        "## O Lantrisant i Kenilworth",
        "Aed â’r carcharorion yn gyntaf i gastell Llantrisant, ac yna allan o Gymru. Rhoddwyd y brenin yng ngofal Iarll Lancaster, a’i harweiniodd, medd Murimuth, ‘drwy Drefynwy a Ledbury a lleoedd eraill’ i’w gastell yn Kenilworth.[[cite:e2-murimuth,e2-notes]] Ar 20 Tachwedd, yn Henffordd, cymerwyd sêl fawr Lloegr oddi arno. Roedd yn Ledbury ddiwedd Tachwedd, ac yn Kenilworth erbyn 5 Rhagfyr.[[cite:e2-notes]]",
        "Yno y bu drwy’r gaeaf. Mae hyd yn oed Baker, nad oedd yn hoff o blaid y frenhines, yn dweud iddo gael ei gadw ‘mewn cwmni go anrhydeddus’, a dim gwaeth nag y dylid cadw brenin caeth.[[cite:e2-baker]] Dywedodd Adam Orleton, Esgob Henffordd, yn ddiweddarach i’r brenin ddod o’i wirfodd at ei gefnder o Lancaster wedi dal Despenser, fel petai wedi’i ryddhau o law’r gŵr a’i daliai’n gaeth.[[cite:e2-notes]]",
        "## Diwedd Hugh Despenser",
        "I Despenser nid oedd trugaredd. Roedd Iarll Arundel, un o’i gyfeillion, eisoes wedi’i roi i farwolaeth yn Henffordd ar 17 Tachwedd.[[cite:e2-notes]] Dywed y Brut Saesneg na fwytâi ac nad yfai Despenser ddim wedi ei ddal, am y gwyddai na châi drugaredd, ac iddo wanhau gymaint o ymprydio nes ei farnu yn Henffordd ac nid yn Llundain.[[cite:e2-notes]]",
        "Mae Knighton yn sôn am y dydd y daethpwyd ag ef i Henffordd. Daeth tyrfaoedd allan o bob cyfeiriad, gan chwythu cyrn a bloeddio, fel na chyfarchwyd yr un gŵr mawr erioed â’r fath sŵn. Gwisgwyd Despenser a Baldock mewn cotiau â’u harfau o chwith, gyda choron o ddanadl ar eu pennau, ac ysgrifennwyd adnodau o’r salm ‘Paham yr ymffrosti mewn drygioni?’ ar eu dillad.[[cite:e2-notes]]",
        "Ar 24 Tachwedd llusgwyd, crogwyd, torrwyd pen a chwarterwyd Hugh Despenser yn Henffordd. Anfonwyd ei ben i Bont Llundain a’i chwarteri i bedair tref yn Lloegr.[[cite:e2-baker,e2-notes]] Crogwyd Simon o Reading, a gariai fyrllysg y brenin, ar yr un crocbren, ddeg troedfedd islaw iddo. Anfonwyd Robert de Baldock i garchar yn Llundain, lle bu farw’r flwyddyn wedyn.[[cite:e2-notes]]",
        "!! hugh",
        "## Cofio Llywelyn Bren",
        "Ym Morgannwg, cofiwyd cwymp Despenser ochr yn ochr â marwolaeth arall. Ddeng mlynedd ynghynt roedd Llywelyn Bren, arglwydd yn Senghennydd, wedi codi yn erbyn ceidwad Morgannwg dros y brenin, ac wedi ildio i achub ei bobl, ar addewid o drugaredd. Aeth Despenser a’i dad ag ef i Gaerdydd a’i roi i farwolaeth yno, er nad oedd ganddynt hawl gyfreithlon i’w farnu.[[cite:cp-gesta-1321]]",
        "Bellach roedd y gŵr a laddodd Lywelyn Bren wedi marw’r un farwolaeth. Wedi diorseddu Edward II, ar 11 Chwefror 1327, adenillodd meibion Llywelyn, Gruffudd, John, Meurig, Roger, William a Llywelyn, diroedd eu tad yn Senghennydd.[[cite:pg-bren-dwb]] Dychwelodd llinach Ifor Bach i’r bryniau uwchben Caerffili.",
        "## Y Cymry a Safodd gydag Edward",
        "Ni throdd Cymru gyfan oddi wrth Edward o Gaernarfon. Arhosodd ei hen gyfaill Syr Gruffudd Llwyd yn ffyddlon hyd y diwedd. Ym mis Ionawr 1327 cyfarfu’r senedd yn Westminster i ddiorseddu’r brenin.[[cite:e2-notes]] Roedd Gruffudd Llwyd yn un o’r gwŷr a ddewiswyd i siarad dros Feirionnydd, a chafodd ffordd i beidio â bod yno. Geilw’r Bywgraffiadur ef yn gefnogwr ffyddlon i Edward II hyd y diwedd.[[cite:e2-dwb-gllwyd]]",
        "Yn y de, roedd gan Rys ap Gruffudd o Lansadwrn ran ddofn yn yr argyfwng pan ddiorseddwyd Edward II yn 1327, a bu’n rhaid iddo ffoi i’r Alban i achub ei hun.[[cite:e2-dwb-rhys]] Daeth yn ôl, adennill ei diroedd, a byw i fod yn bennaf o gapteiniaid Cymreig ei ddydd, yn Crécy a thu hwnt.[[cite:e2-dwb-rhys]]",
        "Gwyddai’r rheolwyr newydd fod gan y brenin caeth gyfeillion o hyd. Dywed Murimuth i Edward, yng ngwanwyn 1327, gael ei ddwyn yn ddirgel o Kenilworth i gastell Berkeley, a’i symud wedyn liw nos i Corfe a lleoedd cudd eraill, am fod ei geidwaid yn ofni y deuai rhai i’w ryddhau.[[cite:e2-murimuth]]",
        "## Berkeley a Chaerloyw",
        "Ym mis Ionawr 1327 derbyniodd y senedd yr Edward ifanc, tua phymtheg oed, yn frenin yn lle ei dad, ac ar 1 Chwefror fe’i coronwyd yn Westminster yn Edward III.[[cite:e2-baker,e2-notes]] Cadwyd ei dad yn Berkeley, fis ar y tro gan Thomas de Berkeley, a’i trinai’n garedig, a chan John Maltravers, nad oedd yn garedig.[[cite:e2-murimuth]]",
        "Bu farw Edward o Gaernarfon yng nghastell Berkeley ym mis Medi 1327. Mae Murimuth yn rhoi’r dydd fel y degfed cyn calannau Hydref.[[cite:e2-murimuth]] Mae Baker, a ysgrifennai rai blynyddoedd wedyn, yn sôn am farwolaeth greulon, ac am gri a ddeffrodd lawer yn nhref Berkeley i weddïo dros ei enaid. Geilw Edward yn ‘farchog dewr iawn’, a’r brenin gogoneddus.[[cite:e2-baker]]",
        "Cafwyd trysor iddo wedyn yng Nghaerffili. O ‘arian y brenin a gafwyd yn ddiweddar yng nghastell Kaerfilli’, talwyd £500 i Thomas de Berkeley tuag at gostau ‘y diweddar frenin’.[[cite:cp-ccr-1327]] Rhoddwyd y tywysog a anwyd yng Nghaernarfon i orwedd yn eglwys yr abaty yng Nghaerloyw, Eglwys Gadeiriol Caerloyw heddiw, lle mae ei feddrod yn sefyll o hyd.",
        "!! tomb",
        "## Beth Mae’r Hanes yn ei Ddweud",
        "Mae ffoad 1326 yn dangos rhywbeth a anghofir yn aml. Tua deugain mlynedd wedi concwest 1282–3, trodd brenin Lloegr, yn awr ei angen, nid at Loegr ond at Gymru. Fe’i ganed yng Nghaernarfon, bu’n Dywysog Cymru, ac roedd Cymry fel Gruffudd Llwyd a Rhys ap Gruffudd wedi ei wasanaethu’n dda.[[cite:e2-dwb-gllwyd,e2-dwb-rhys]]",
        "Mae’n dangos hefyd gymaint o rym oedd gan uchelwyr Cymru yn y bedwaredd ganrif ar ddeg. Cymry a gadwai gastell Llantrisant, a godai wŷr y cymoedd ac a siaradai dros y brenin wrth y frenhines.[[cite:cp-cpr-1326]] A Chymro, Rhys ap Hywel, oedd yn adnabod y wlad yn ddigon da i ddod o hyd i frenin a guddiai ynddi.[[cite:e2-baker]] Roedd angen y Cymry ar bob ochr yn helynt 1326.",
        "## Ymweld Heddiw",
        "Gellir gweld lleoedd yr hanes o hyd. Mae adfeilion Abaty Nedd yn sefyll ar ochr orllewinol Castell-nedd. Tŵr drylliedig ar ben y bryn ger eglwys y plwyf yw castell Llantrisant, lle cadwyd y brenin gyntaf. Mae carreg farmor Pant-y-Brâd mewn wal ar yr hen ffordd rhwng Tonyrefail a Llantrisant, ychydig i’r gogledd o’r dref.[[cite:e2-plaque]] Yng Nghaerffili mae neuadd fawr Despenser yn sefyll yn y ward fewnol o hyd.[[cite:cp-cadw-lb]] Mae beddrod Edward yn Eglwys Gadeiriol Caerloyw.",
        "## Mwy am yr Hanes Hwn",
        "-> event-the-siege-of-caerphilly.html | Gwarchae Caerffili, 1326–1327",
        "-> town-llantrisant.html | Llantrisant",
        "-> place-neathabbey.html | Abaty Nedd",
        "-> place-caerffili.html | Castell Caerffili",
        "-> place-margam.html | Abaty Margam",
        "-> person-llywelyn-bren.html | Llywelyn Bren, arglwydd yn Senghennydd",
    ],
)
