"""Castell Trefynwy, Monmouth Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is
"monmouth-castle" (new in src/places2.py), so the page is place-monmouth-castle.html. The town has its own page,
town-monmouth.html, which is left as it was and linked from here.

The new sources for the whole Monmouth set (the castle, the war of 1233 on battle-grosmont.html, and Agincourt) are all
kept here, prefix mm-: William Coxe, An Historical Tour in Monmouthshire (1801); J. E. Lloyd's History of Wales, vol. II
(1911); Roger of Wendover's Flowers of History, tr. J. A. Giles, vol. II (1849); J. H. Wylie, The Reign of Henry the
Fifth, vols. I and II (1914, 1919); Sir Harris Nicolas, History of the Battle of Agincourt (1833); A. G. Bradley, Owen
Glyndwr (1901); the Glamorgan-Gwent Archaeological Trust's landscape study of Monmouth; Cadw's visitor page and two
Cadw listing reports. The older keys (g04-, g07-, g09-, g11-, g20-, g46-, g63-, g75-, b3d-, b3g-, b3h-, b3i-, bt-,
bt3-, cs-, r3a-, t3c-, cc-) stay where they were and are reused.
House rules (EDITORIAL.md): the Welsh told proudly; Owain Glyndŵr and Dafydd Gam told for what they did. Left out: Coxe's
hard words on Geoffrey's History, Wylie's words against Dafydd Gam and against the Welsh after 1415, Lloyd's remark on
the Welsh foot at Evesham, and Meyrick's story of an affray in Brecon."""
from person_long_common import src
from battle_long_chron1 import brut

LONG, CITES = {}, {}

_COXE = "https://archive.org/details/historicaltourin00coxe"
_LL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_WEND = "https://archive.org/details/rogerofwendovers02roge_0"
_WY1 = "https://archive.org/details/reignofhenryfift01wyliuoft"
_WY2 = "https://archive.org/details/reignofhenryfift02wyliuoft"
_NIC = "https://archive.org/details/historyofbattleo00nico"
_BRAD = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
_GGAT = "https://heneb.org.uk/archive/ggat/cadw/historic_landscape/wye_valley/english/wyevalley_011.htm"
_CADW = "https://cadw.gov.wales/visit/places-to-visit/monmouth-castle"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="

_COXE_BY = ("William Coxe, T. Cadell and W. Davies, London, 1801; Internet Archive",
            "William Coxe, T. Cadell a W. Davies, Llundain, 1801; Internet Archive")
_LL_BY = ("John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
          "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_WY_BY = ("James Hamilton Wylie, Cambridge University Press, 1914–1919; Internet Archive",
          "James Hamilton Wylie, Gwasg Prifysgol Caergrawnt, 1914–1919; Internet Archive")


def _coxe(key, pages, en, cy):
    CITES[key] = src("Coxe, Monmouthshire, 1801", "Coxe, Sir Fynwy, 1801", f"An Historical Tour in Monmouthshire, {pages}",
                     _COXE_BY[0], _COXE_BY[1], en, cy, url=_COXE)


def _ll(key, pages, en, cy):
    CITES[key] = src("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
                     f"A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, {pages}",
                     _LL_BY[0], _LL_BY[1], en, cy, url=_LL)


def _wylie(key, vol, pages, en, cy):
    CITES[key] = src("Wylie, Henry the Fifth", "Wylie, Henry the Fifth", f"The Reign of Henry the Fifth, vol. {vol}, {pages}",
                     _WY_BY[0], _WY_BY[1], en, cy, url=_WY1 if vol == "I" else _WY2)


_coxe("mm-coxe-town", "chapter 31, pp. 290–295",
      "Monmouth is ‘called in Welsh sometimes Aberfyno, which has the same signification as the English name; but more "
      "commonly Trefynwy, or a town on the Monnow and Wy’; over the front of the town hall a niche holds ‘a statue of Henry "
      "the fifth, the glory of Monmouth’; Monmouth caps were much esteemed ‘in the days of Henry the fifth, and in "
      "subsequent times’, Fluellen speaks of the Welshmen ‘wearing leeks in their Monmouth caps’, and an old ballad shows "
      "they were worn by soldiers; the priory church stood on the site of St Mary’s, of which ‘the tower and lower part of "
      "the spire are the only remains of the ancient edifice’; the alien Benedictine priory was ‘founded in the reign of "
      "Henry the first, by Wihenoc, lord of Monmouth, and was a cell to the monastery of St. Florence, near Salmur in "
      "Anjou’; at the Dissolution it was valued at £56 1s. 11d. and Richard Taltbush, the last prior, received a pension; "
      "‘Tradition still points out a small apartment of the priory as the library of Geoffrey of Monmouth; it bears in the "
      "ceiling and windows remains of former magnificence’; Geoffrey was born in the town and consecrated bishop of St "
      "Asaph in 1152; Shakespeare’s King Lear and Milton’s Sabrina come from Geoffrey’s History, by way of Holinshed and "
      "Spenser.",
      "Gelwir Trefynwy yn Gymraeg weithiau yn Aberfyno, sydd â’r un ystyr â’r enw Saesneg, ond yn amlach Trefynwy, sef tref "
      "ar Fynwy a Gwy; mewn cilfach ar flaen neuadd y dref mae cerflun o Harri V, gogoniant Trefynwy; roedd capiau Mynwy’n "
      "uchel eu parch yn nyddiau Harri V ac wedyn, mae Fluellen yn sôn am y Cymry’n gwisgo cennin yn eu capiau Mynwy, a "
      "dengys hen faled mai milwyr a’u gwisgai; safai eglwys y priordy ar safle’r Santes Fair, a’r tŵr a rhan isaf y meindwr "
      "yw’r unig olion o’r hen adeilad; sefydlwyd y priordy Benedictaidd estron yn nheyrnasiad Harri I gan Wihenoc, arglwydd "
      "Trefynwy, yn gell i fynachlog Sant Fflorens ger Saumur yn Anjou; yn y Diddymiad fe’i prisiwyd yn £56 1s. 11c. a "
      "chafodd Richard Taltbush, y prior olaf, bensiwn; mae traddodiad yn dal i ddangos ystafell fach yn y priordy fel "
      "llyfrgell Sieffre o Fynwy, ag olion hen ysblander yn ei nenfwd a’i ffenestri; ganed Sieffre yn y dref a’i gysegru’n "
      "esgob Llanelwy yn 1152; o Hanes Sieffre, drwy Holinshed a Spenser, y daeth Brenin Llŷr Shakespeare a Sabrina Milton.")
_coxe("mm-coxe-castle", "chapter 32, pp. 302–313",
      "Monmouth is supposed by Horsley and the best antiquaries to be the Roman station Blestium of Antoninus; two coins of "
      "Constantine the Great were found in 1767 in the garden of the master of the free school, and one of Carausius was "
      "kept by Mr Parry, late mayor; the ruins of red grit stone stand on a ridge over the Monnow; the room ‘which gave "
      "birth to the Gwentonian hero, was an upper story’, fifty-eight feet long and twenty-four broad, with ornamented "
      "Gothic windows, its floor beams still projecting from walls ‘not less than ten feet in thickness’; beside it a hall "
      "63 by 46 feet, used within living memory for the assizes; Domesday Book: ‘In Castello de Monemude habet Rex in "
      "dominio IIII Carucatas, Willelmus Filius Baderon custodit eas’; his son William and all his successors were "
      "surnamed de Monmouth; in the civil wars of Henry III the castle was besieged and occupied by both sides; Lambarde: "
      "Richard the Earl Marshal fought the king’s men there, and later Simon de Montfort ‘assailed, toke, and raised it to "
      "the ground’; John of Monmouth, having no male heir, resigned the castle and honour to Prince Edward; in 1267 Henry III "
      "granted it to Edmund Crouchback, Earl of Lancaster; it passed to Henry, first Duke of Lancaster, and to John of "
      "Gaunt, husband of Blanche; it was a favourite residence of John of Gaunt and of Henry of Bolingbroke, and the "
      "birthplace of Henry V, ‘who from that circumstance was styled Henry of Monmouth’; Henry V’s mother Mary was sister "
      "and coheiress of Humphrey de Bohun; Thomas de Elmham and Stowe on the prince: he ‘delighted in songs, meeters, and "
      "musical instruments’, and at Shrewsbury, not yet sixteen, was ‘wounded dangerously in the face with an arrow’ and "
      "refused to leave the field; in the fifth year of his reign Edward IV granted the castle to William Lord Herbert, "
      "afterwards Earl of Pembroke, but it returned to the duchy of Lancaster; the first Duke of Beaufort had the "
      "Marchioness of Worcester lie in of her first child in a house lately built within the castle, ‘near that spot of "
      "ground and space of air, where our great hero Henry V. was born’; the Castle House, dated 1673 over the door, built "
      "partly from the remains, has richly ornamented plaster ceilings.",
      "Tybia Horsley a’r hynafiaethwyr gorau mai Trefynwy oedd yr orsaf Rufeinig Blestium; cafwyd dwy geiniog o Gystennin "
      "Fawr yn 1767 yng ngardd meistr yr ysgol rad, a chadwai Mr Parry, cyn-faer, un o Carausius; saif yr adfeilion o garreg "
      "goch ar grib uwchben Mynwy; llawr uchaf oedd yr ystafell lle ganed arwr Gwent, wyth troedfedd a deugain a deg o hyd a "
      "phedair ar hugain o led, gyda ffenestri Gothig addurnedig, a thrawstiau’r llawr yn dal i ymwthio o furiau deg "
      "troedfedd o drwch; wrth ei hymyl neuadd 63 wrth 46 troedfedd, a ddefnyddid o fewn cof i’r brawdlysoedd; Llyfr Domesday: "
      "pedwar aradr o dir yn y castell yn eiddo’r brenin, dan ofal William fab Baderon; cyfenwyd ei fab William a’i holl "
      "olynwyr yn de Monmouth; yn rhyfeloedd cartref Harri III gwarchaewyd a meddiannwyd y castell gan y ddwy ochr; Lambarde: "
      "ymladdodd Richard yr Iarll Marshal â gwŷr y brenin yno, ac wedyn cipiodd Simon de Montfort ef a’i fwrw i’r llawr; "
      "ildiodd John o Drefynwy, heb etifedd gwryw, y castell a’r anrhydedd i’r Tywysog Edward; yn 1267 rhoddodd Harri III ef "
      "i Edmwnd Crouchback, Iarll Lancaster; aeth i Harri, Dug cyntaf Lancaster, ac i John o Gaunt, gŵr Blanche; roedd yn "
      "hoff gartref i John o Gaunt a Harri Bolingbroke, ac yn fan geni Harri V, a elwid felly yn Harri o Fynwy; chwaer a "
      "chyd-aeres Humphrey de Bohun oedd Mary, mam Harri V; Thomas de Elmham a Stowe am y tywysog: hoffai ganeuon, mesurau ac "
      "offerynnau cerdd, ac yn Amwythig, heb fod yn un ar bymtheg, fe’i clwyfwyd yn beryglus yn ei wyneb gan saeth a "
      "gwrthododd adael y maes; ym mhumed flwyddyn ei deyrnasiad rhoddodd Edward IV y castell i William Arglwydd Herbert, "
      "Iarll Penfro wedyn, ond dychwelodd i ddugiaeth Lancaster; trefnodd Dug cyntaf Beaufort i Ardalyddes Caerwrangon eni "
      "ei phlentyn cyntaf mewn tŷ newydd o fewn y castell, ger y fan lle ganed Harri V; mae Tŷ’r Castell, â’r dyddiad 1673 "
      "uwch y drws, a godwyd yn rhannol o’r gweddillion, â nenfydau plastr addurnedig cyfoethog.")
_ll("mm-lloyd-wihenoc", "pp. 396, 443–444 and note 131",
    "In the angle where the Monnow meets the Wye ‘a Norman settlement had taken root, with Earl William’s castle of "
    "Monmouth as its centre. After the catastrophe of 1075, the king had put the place in charge of the Breton Wihenoc, "
    "who, on becoming a monk, had transmitted his position to his brother’s son, William fitz Baderon, ancestor of the "
    "later lords of Monmouth’; William was castellan in 1086; the Book of Llandaf says the castle was built by Earl "
    "William; ‘At Monmouth, the centre of an important marcher lordship, William fitz Baderon was succeeded about 1125 by "
    "his son Baderon’; Monmouth Priory’s founder Wihenoc ‘not only gave the church and much property with it to the abbey "
    "of St. Florent at Saumur on the Loire, but proved at the same time the sincerity of his devotion by renouncing his "
    "worldly honours and entering St. Florent as a monk’.",
    "Yn y gornel lle mae Mynwy’n cwrdd â Gwy roedd anheddiad Normanaidd wedi gwreiddio, a chastell yr Iarll William yn "
    "Nhrefynwy yn ganolfan iddo; wedi trychineb 1075 rhoddodd y brenin y lle yng ngofal y Llydawr Wihenoc, a drosglwyddodd "
    "ei le, wrth fynd yn fynach, i fab ei frawd, William fab Baderon, hynafiad arglwyddi diweddarach Trefynwy; William oedd "
    "ceidwad y castell yn 1086; dywed Llyfr Llandaf mai’r Iarll William a gododd y castell; yn Nhrefynwy, canolfan "
    "arglwyddiaeth bwysig yn y Mers, dilynwyd William fab Baderon tua 1125 gan ei fab Baderon; rhoddodd Wihenoc, sylfaenydd "
    "Priordy Trefynwy, yr eglwys a llawer o eiddo gyda hi i abaty Sant Fflorens yn Saumur ar afon Loire, a dangosodd mor "
    "ddiffuant oedd ei ffydd drwy ymwrthod â’i anrhydeddau bydol a mynd yn fynach i Sant Fflorens.")
_ll("mm-lloyd-geoffrey", "pp. 523–524",
    "Geoffrey of Monmouth ‘was the real fount and source of the vogue of the Arthurian cycle’; his History of the Kings "
    "of Britain ‘broke absolutely new ground in literature and had an immeasurable influence’ on Western Europe; from his "
    "name he was a native of Monmouth; he was commonly known in his own day as Geoffrey Arthur (Gaufridus Artur), a name "
    "he used ‘in the days of his obscurity’, so that his father was perhaps named Arthur, and ‘the presumption would be "
    "strong that Geoffrey was the son of one of the Breton followers of Wihenoc of Monmouth’; ‘Geoffrey makes the insular "
    "often seek the aid of the Armorican Britons’.",
    "Sieffre o Fynwy oedd gwir ffynnon a tharddiad bri cylch Arthur; torrodd ei Hanes Brenhinoedd Prydain dir cwbl newydd "
    "mewn llenyddiaeth, a bu ei ddylanwad ar Orllewin Ewrop yn anfesuradwy; o’i enw, brodor o Drefynwy ydoedd; yn ei ddydd "
    "ei hun fe’i gelwid yn gyffredin Sieffre Arthur (Gaufridus Artur), enw a ddefnyddiai cyn dod yn enwog, felly efallai "
    "mai Arthur oedd enw ei dad, ac yn ôl pob tebyg roedd Sieffre yn fab i un o ddilynwyr Llydewig Wihenoc o Drefynwy; yn "
    "ei lyfr mae Brythoniaid yr ynys yn aml yn ceisio cymorth Brythoniaid Llydaw.")
_ll("mm-lloyd-1265", "pp. 736–737",
    "In 1265 Simon de Montfort, allied with Llywelyn ap Gruffudd, moved south hoping to cross the Severn from Newport; "
    "‘he took Monmouth, Usk, and Newport itself, all Gloucester castles at the time, without much difficulty, and let "
    "Llywelyn loose upon the plains of Gwent’; the king and the earl were at Monmouth on 28 June.",
    "Yn 1265 symudodd Simon de Montfort, yn gynghreiriad i Lywelyn ap Gruffudd, tua’r de gan obeithio croesi Hafren o "
    "Gasnewydd; cipiodd Drefynwy, Brynbuga a Chasnewydd ei hun, i gyd yn gestyll Caerloyw ar y pryd, heb fawr o drafferth, "
    "a gollwng Llywelyn yn rhydd ar wastadeddau Gwent; roedd y brenin a’r iarll yn Nhrefynwy ar 28 Mehefin.")
CITES["mm-wend-1233"] = src("Roger of Wendover", "Roger o Wendover",
    "Roger of Wendover’s Flowers of History, vol. II, pp. 572–581, 587–591 (the years 1233–1234)",
    "Roger of Wendover, translated by J. A. Giles, Henry G. Bohn, London, 1849; Internet Archive",
    "Roger o Wendover, cyfieithiad J. A. Giles, Henry G. Bohn, Llundain, 1849; Internet Archive",
    "The king summoned his knights to Gloucester for the morrow of All Saints; Hubert de Burgh was carried into Wales on "
    "30 October; at Grosmont, ‘a little after dusk on Martinmas day’, the marshal’s confederates ‘with the Welsh chiefs "
    "and a large army’ (the marshal himself refusing to attack the king) fell on the king’s troops asleep in their tents "
    "and took more than five hundred horses, the waggons, money, provisions and arms; ‘the conquerors however did not wish "
    "to wound or make prisoners of any of them, and there were only two knights slain’; the king left the castles of "
    "Wales to his Poitevins and gave the army to John of Monmouth and Ralph de Thoeny; on St Catherine’s day (25 November) "
    "the marshal, riding round Monmouth with a hundred knights to look at the castle, was attacked by Baldwin de Guisnes "
    "with a thousand men; the marshal ‘had never as yet turned his back on his enemies’, fought twelve at once, had his "
    "horse killed, pulled a knight from the saddle and mounted his horse, and was being dragged off by the bridle when a "
    "crossbowman of his company shot Baldwin in the breast; the marshal’s army came up, a bridge near the castle was "
    "found broken, ‘great numbers of them threw themselves into the river and were drowned’; Thomas Siward was taken into "
    "the castle, and fifteen knights of the garrison were carried off; among the slain were ‘Welsh, Poictevins, and other "
    "foreigners’; the marshal told Brother Agnellus he would make no peace without his friends and allies; the day after "
    "Christmas John of Monmouth set out to surprise the marshal, who laid an ambush in a wood and ‘amidst the din of horns "
    "and trumpets’ put them all to flight, John himself barely escaping; in the octaves of the Epiphany the marshal and "
    "‘the Welsh chief Llewellyn’ ravaged the land as far as Shrewsbury and burned the town; the marshal sailed for Ireland "
    "about the Purification with fifteen knights; wounded in battle, he died on 16 April 1234, Palm Sunday, and was buried "
    "at Kilkenny, ‘a noble knight, one skilled in learning and distinguished by his manners and virtues’; the king, "
    "hearing the news at Woodstock, lamented that he had not left his equal in the kingdom.",
    "Galwodd y brenin ei farchogion i Gaerloyw drannoeth Gŵyl yr Holl Saint; cariwyd Hubert de Burgh i Gymru ar 30 "
    "Hydref; yn y Grysmwnt, ychydig wedi’r cyfnos ar ŵyl Martin, ymosododd cynghreiriaid y Marshal gyda phenaethiaid "
    "Cymru a llu mawr (gwrthododd y Marshal ei hun ymosod ar y brenin) ar filwyr y brenin yn cysgu yn eu pebyll, a chymryd "
    "dros bum cant o feirch, y wagenni, yr arian, y bwyd a’r arfau; nid oedd y buddugwyr am glwyfo na chymryd neb yn "
    "garcharor, a dim ond dau farchog a laddwyd; gadawodd y brenin gestyll Cymru i’w wŷr o Poitou a rhoi’r fyddin i John o "
    "Drefynwy a Ralph de Thoeny; ar ŵyl Catrin (25 Tachwedd) ymosododd Baldwin de Guisnes gyda mil o wŷr ar y Marshal, a "
    "farchogai o gwmpas Trefynwy gyda chant o farchogion i weld y castell; ni throesai’r Marshal ei gefn ar elyn erioed; "
    "ymladdodd â deuddeg ar unwaith, lladdwyd ei farch, tynnodd farchog o’r cyfrwy a neidio ar ei geffyl, ac roedd yn cael "
    "ei lusgo ymaith gerfydd y ffrwyn pan saethodd bwasaethwr o’i fintai Baldwin yn ei fron; daeth byddin y Marshal, roedd "
    "pont ger y castell wedi torri, a boddodd llawer yn yr afon; cymerwyd Thomas Siward i’r castell, a dygwyd pymtheg o "
    "farchogion y garsiwn ymaith; ymhlith y meirw roedd Cymry, gwŷr Poitou ac estroniaid eraill; dywedodd y Marshal wrth y "
    "Brawd Agnellus na wnâi heddwch heb ei gyfeillion a’i gynghreiriaid; drannoeth y Nadolig aeth John o Drefynwy i synnu’r "
    "Marshal, a osododd gynllwyn mewn coed ac yng nghanol twrw cyrn ac utgyrn eu gyrru i gyd ar ffo, a John ei hun prin yn "
    "dianc; yn wythnos yr Ystwyll anrheithiodd y Marshal a Llywelyn y wlad hyd Amwythig a llosgi’r dref; hwyliodd y "
    "Marshal i Iwerddon tua Gŵyl Fair y Canhwyllau gyda phymtheg marchog; wedi ei glwyfo mewn brwydr bu farw ar 16 Ebrill "
    "1234, Sul y Blodau, a’i gladdu yn Kilkenny, marchog bonheddig, dysgedig a rhinweddol; galarodd y brenin, o glywed yn "
    "Woodstock, na adawsai ei gyfartal yn y deyrnas.",
    url=_WEND)
_wylie("mm-wylie1-merlin", "I", "pp. 207–208",
       "Henry had always been a special favourite with King Richard II, ‘who had told him as a lad that he believed he was "
       "destined to fulfil the prophecy of Merlin that a prince should be born in Wales, whose praise would one day sound "
       "throughout the world’; Wylie notes that the chroniclers counted Monmouth as in Wales (‘In which Monmouth was "
       "included’, Titus Livius).",
       "Bu Harri erioed yn ffefryn arbennig gan y Brenin Richard II, a ddywedodd wrtho’n fachgen ei fod yn credu mai ef "
       "oedd i gyflawni proffwydoliaeth Myrddin y genid tywysog yng Nghymru y byddai ei glod un dydd yn atseinio drwy’r byd; "
       "noda Wylie fod y croniclwyr yn cyfrif Trefynwy yng Nghymru.")
_wylie("mm-wylie1-wales", "I", "chapter X, pp. 107–114 and notes",
       "In autumn 1413 Hugh Huls and Chief Justice Hankford were sent to North and South Wales to extend the pardons "
       "offered at the king’s accession, and ‘pardons were freely granted and forfeited lands restored’; £120 was paid for "
       "the wages of 10 men-of-arms and 20 archers ‘at Monmouth (apud Montho in Wales)’ at the start of the reign; before "
       "the king set sail for France in August 1415 ‘he authorised Gilbert Talbot to negotiate with the fallen Glendower in "
       "case he should be willing to sue for pardon’, and ‘no record now remains of any pardon received or submission "
       "accepted’; Owain’s son Meredith had his pardon on 30 April 1417 and took service in France in 1419; it is "
       "significant ‘to find many Welsh squires as well as 500 archers from South Wales with genuine Welsh names fighting "
       "side by side with Englishmen at Agincourt’, John Merbury receiving £435 for their wages on 6 June 1415; among the "
       "archers of the Earl of Arundel’s retinue were Yewan ap Griffith ap Madduck ap Meredith, Howel Dewgh, Thomas ap "
       "Griffith Goch, Deyvw ap Philip, Griffith ap Llywelyn and John ap Meredith, probably from his lands in Yale and "
       "Bromfield and around Oswestry.",
       "Yn hydref 1413 anfonwyd Hugh Huls a’r Prif Ustus Hankford i Ogledd a De Cymru i estyn y pardynau a gynigiwyd pan "
       "ddaeth y brenin i’r orsedd, a rhoddwyd pardynau’n hael ac adfer tiroedd a fforffedwyd; talwyd £120 am gyflog 10 gŵr "
       "arfog ac 20 saethwr yn Nhrefynwy (apud Montho in Wales) ar ddechrau’r teyrnasiad; cyn i’r brenin hwylio i Ffrainc ym "
       "mis Awst 1415 awdurdododd Gilbert Talbot i drafod ag Owain Glyndŵr pe bai’n fodlon gofyn am bardwn, ac nid oes cofnod "
       "fod pardwn wedi ei dderbyn na gwrogaeth wedi ei rhoi; cafodd Maredudd fab Owain ei bardwn ar 30 Ebrill 1417 ac aeth "
       "i wasanaethu yn Ffrainc yn 1419; arwyddocaol yw cael llawer o yswain Cymreig a 500 o saethwyr o Dde Cymru ag enwau "
       "Cymraeg dilys yn ymladd ochr yn ochr â’r Saeson yn Agincourt, a John Merbury yn derbyn £435 am eu cyflog ar 6 "
       "Mehefin 1415; ymhlith saethwyr mintai Iarll Arundel roedd Ieuan ap Gruffudd ap Madog ap Maredudd, Hywel Ddu, Thomas "
       "ap Gruffudd Goch, Dai Ddu ap Philip, Gruffudd ap Llywelyn a John ap Maredudd, o’i diroedd yn Iâl a Maelor a chylch "
       "Croesoswallt yn ôl pob tebyg.")
_wylie("mm-wylie2-gam", "II", "pp. 188–189 and notes",
       "Walter Lloyd came from Marchogtir (now Ynys y Marchog) near Trecastle in the upper Usk valley; Dafydd Gam is called "
       "Gamme in his indenture of jewels dated Winchester, 14 July 1415, and ‘David Game de Breconia’ by Adam of Usk; he "
       "came in the retinue of John Merbury ‘with a retinue of three archers only but was knighted on the field’, being one "
       "of the two milites noviter insigniti, newly made knights, of the chroniclers; ‘and is still remembered by his cheery "
       "jest of “enow to be slain and enow to be ta’en and enow to be chievied away”’, a saying that first appears in "
       "Raleigh’s History of the World (1614); Wylie notes ‘the supposition that he saved the king’s life’; he was of Peytyn Gwyn, Garthbrengy, on the Honddu near Brecon; Roger Vaughan "
       "of Tretower married his daughter Gwladys, whose second husband was William ap Thomas of Raglan, and she is buried "
       "with him in the priory church at Abergavenny.",
       "Daeth Walter Lloyd o Farchogtir (Ynys y Marchog heddiw) ger Trecastell yn nyffryn uchaf Wysg; gelwir Dafydd Gam yn "
       "Gamme yn ei gytundeb gemau a ddyddiwyd yng Nghaerwynt, 14 Gorffennaf 1415, a David Game de Breconia gan Adda o "
       "Frynbuga; daeth ym mintai John Merbury gyda dim ond tri saethwr ond fe’i hurddwyd yn farchog ar y maes, un o’r ddau "
       "farchog newydd a enwir gan y croniclwyr; fe’i cofir am ei ateb llawen fod digon i’w lladd, digon i’w dal a digon i’w "
       "hela ymaith, dywediad sy’n ymddangos gyntaf yn History of the World Raleigh (1614); noda Wylie y dybiaeth iddo achub bywyd y brenin; roedd o Beytyn Gwyn, Garthbrengi, "
       "ar afon Honddu ger Aberhonddu; priododd Roger Fychan o Dretŵr ei ferch Gwladys, a’i hail ŵr oedd Wiliam ap Thomas o "
       "Raglan, ac fe’i claddwyd gydag ef yn eglwys y priordy yn y Fenni.")
CITES["mm-nicolas"] = src("Nicolas, Agincourt, 1833", "Nicolas, Agincourt, 1833",
    "History of the Battle of Agincourt, pp. 15, 136, 168, 174–175, 279–280, 369 and appendix p. 60",
    "Sir Harris Nicolas, second edition, Johnson & Co., London, 1833; Internet Archive",
    "Syr Harris Nicolas, ail argraffiad, Johnson & Co., Llundain, 1833; Internet Archive",
    "At the great council of April 1415, besides the army for France, ‘one hundred lances, and two hundred archers, for "
    "South and North Wales’ were set aside for their defence; the English dead whose names are recorded are the Duke of "
    "York, the Earl of Suffolk, Sir Richard Kighley, ‘David Gamme, Esq.’, Thomas Fitz-Henry and John de Peniton; ‘the "
    "tradition that Gamme and one or two others who particularly distinguished themselves were dubbed as they lay "
    "expiring on the field, receives some support from the assertion of the writer who states that among the slain were "
    "two newly made knights’; a London chronicle: ‘on oure syde were sclayn the Duke of York, the Erle of Suffolk, and Sr. "
    "Richard of Kyghle, and David Gamme, Squyer’, and the king said to his little company ‘Sires and felawes, the yonder "
    "men letten us of oure wey … let every man preve hymself a good man this day’; another list: ‘Davy Game, Esquier of "
    "Wales’; appendix (Dr Meyrick): ‘Davydd Gam, i.e. Squint-eyed David, was a native of Brecknockshire, and holding his land of the honor of Hereford, was a strenuous supporter of the Lancastrian interests’; he was son of Llywelyn of the line of Einion Sais, who had land "
    "in Garthbrengy and Llanddew; he was knighted on the field ‘with his two companions in glory and death, Sir Roger Vaughan, of Bedwardine’ and ‘Sir Walter, or rather Watkin Llwyd’; ‘Sir Walter Raleigh has an eulogium upon his bravery and exploits in the field of "
    "Agincourt, in which he compares him to Hannibal’; his descendants, holding ‘that his prowess more than redeemed his "
    "natural defect, took the name of Game’.",
    "Yn y cyngor mawr ym mis Ebrill 1415, ar wahân i’r fyddin i Ffrainc, neilltuwyd cant o wŷr gwaywffon a dau gant o "
    "saethwyr i amddiffyn De a Gogledd Cymru; enwau meirw Lloegr a gofnodwyd yw Dug York, Iarll Suffolk, Syr Richard "
    "Kighley, David Gamme, ysgwier, Thomas Fitz-Henry a John de Peniton; mae’r traddodiad i Gam ac un neu ddau arall a "
    "ragorodd gael eu hurddo’n farchogion wrth iddynt farw ar y maes yn cael peth cefnogaeth gan yr awdur a ddywed fod dau "
    "farchog newydd ymhlith y meirw; cronicl o Lundain: ar ein hochr ni lladdwyd Dug York, Iarll Suffolk, Syr Richard o "
    "Kyghle a David Gamme, ysgwier, a dywedodd y brenin wrth ei fintai fach, ‘Syrs a chymrodyr, mae’r dynion acw yn ein "
    "rhwystro ar ein ffordd … bydded i bob dyn brofi ei hun yn ŵr da heddiw’; rhestr arall: Davy Game, ysgwier o Gymru; "
    "atodiad (Dr Meyrick): Dafydd Gam, sef Dafydd lygatgam, brodor o Frycheiniog a ddaliai ei dir o anrhydedd Henffordd ac a gefnogai achos Lancaster yn gryf; roedd mab Llywelyn o linach Einion Sais, a chanddo dir yng Ngarthbrengi a "
    "Llanddewi; urddwyd ef yn farchog ar y maes gyda’i ddau gydymaith mewn gogoniant ac angau, Syr Roger Fychan a Syr Watcyn Llwyd; canodd Syr Walter Raleigh glod ei ddewrder a’i gampau ym maes Agincourt, gan ei gymharu â Hannibal; "
    "cymerodd ei ddisgynyddion yr enw Games.",
    url=_NIC)
CITES["mm-brad-henry"] = src("Bradley, Owen Glyndwr, 1901", "Bradley, Owen Glyndwr, 1901",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 136–137",
    "A. G. Bradley, G. P. Putnam’s Sons, New York and London, 1901; Internet Archive",
    "A. G. Bradley, G. P. Putnam’s Sons, Efrog Newydd a Llundain, 1901; Internet Archive",
    "Prince Henry’s ‘youth was not spent in frivolity and debauchery in London, but upon the Welsh border, for the most "
    "part, amid the clash of arms or the more trying strain of political responsibility’; ‘One might almost say that Henry "
    "of Monmouth’s whole early manhood was devoted to a fierce and ceaseless struggle with Glyndwr for that allegiance of "
    "the Welsh people to which both laid claim’.",
    "Ni threuliwyd ieuenctid y Tywysog Harri mewn oferedd yn Llundain, ond ar y ffin â Chymru gan amlaf, yng nghanol "
    "twrw arfau neu dan bwysau trymach cyfrifoldeb gwleidyddol; gellid dweud i holl ddyddiau cynnar Harri o Fynwy fynd ar "
    "frwydr ffyrnig a di-baid â Glyndŵr am deyrngarwch pobl Cymru, a hawliai’r ddau.",
    url=_BRAD)
CITES["mm-brad-1405"] = src("Bradley, Owen Glyndwr, 1901", "Bradley, Owen Glyndwr, 1901",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, p. 259",
    "A. G. Bradley, G. P. Putnam’s Sons, New York and London, 1901; Internet Archive",
    "A. G. Bradley, G. P. Putnam’s Sons, Efrog Newydd a Llundain, 1901; Internet Archive",
    "In 1405, while the French and Welsh army was deep in the heart of Wales and the king gathered his forces at Hereford, "
    "‘Prince Henry had already done something to harass the march of the Welsh through Monmouth’.",
    "Yn 1405, a’r fyddin Ffrengig a Chymreig yn ddwfn yng nghanol Cymru a’r brenin yn casglu ei luoedd yn Henffordd, "
    "roedd y Tywysog Harri eisoes wedi aflonyddu ar ymdaith y Cymry drwy Drefynwy.",
    url=_BRAD)
CITES["mm-ggat-hlca"] = src("GGAT, Lower Wye Valley", "GGAT, Dyffryn Gwy Isaf",
    "Lower Wye Valley Historic Landscape Characterisation: HLCA 011 Monmouth",
    "Glamorgan-Gwent Archaeological Trust for Cadw (Heneb archive)", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent i Cadw (archif Heneb)",
    "Monmouth stands on a low hill where the Wye and Monnow meet; ‘it is largely accepted that a Roman fort recorded in "
    "the Antonine Itinerary as Blestium … was located at Monmouth’, and excavations along Monnow Street found further "
    "Roman evidence; between the second and fourth century AD the settlement ‘is likely to have been primarily civilian, "
    "with significant evidence of iron working’; the eighth-century church of St Cadoc, now St Mary’s, was mapped by Speed "
    "as the ‘Monks Church’ and was thought to have been taken into the Benedictine priory from about 1075; William fitz "
    "Osbern founded the castle soon after the Norman invasion and before 1071, at the peak of the hill close to the Forest "
    "of Dean; Norman lords held it as the headquarters of an independent lordship until 1267, when it was granted with the "
    "Three Castles to Edmund Crouchback, Earl of Lancaster; Monnow Street was flourishing by 1086; the town walls and "
    "fortified river crossings were built in the thirteenth century; the fourteenth and fifteenth centuries saw a "
    "setback through plague and rebellion, ‘especially the Glyndwr rebellion’, and Henry VI made it a borough in 1447; in "
    "1875 Great Castle House became headquarters of the Royal Monmouthshire Royal Engineers (Militia), ‘With origins "
    "dating back to 1539, the RMRE is the only modern-day regiment to survive from the Civil War’, and the house is "
    "largely a museum of the military history of Monmouth; Great Castle House, the castle, Monnow Bridge and the Shire "
    "Hall are all listed grade I.",
    "Saif Trefynwy ar fryn isel lle mae Gwy a Mynwy’n cwrdd; derbynnir yn gyffredinol mai yn Nhrefynwy yr oedd y gaer "
    "Rufeinig a gofnodir yn Nheithlyfr Antoninus fel Blestium, a chafwyd rhagor o olion Rhufeinig wrth gloddio yn Stryd "
    "Mynwy; rhwng yr ail a’r bedwaredd ganrif OC sifiliaid oedd y trigolion gan mwyaf, gydag olion sylweddol o weithio "
    "haearn; dangosodd Speed eglwys Sant Cadog o’r wythfed ganrif, safle’r Santes Fair heddiw, fel ‘Eglwys y Mynaich’, a "
    "chredir iddi fynd yn rhan o’r priordy Benedictaidd o tua 1075; sefydlodd William fitz Osbern y castell yn fuan wedi’r "
    "goncwest Normanaidd a chyn 1071, ar gopa’r bryn ger Fforest y Ddena; daliodd arglwyddi Normanaidd ef yn bencadlys "
    "arglwyddiaeth annibynnol hyd 1267, pan roddwyd ef gyda’r Tri Chastell i Edmwnd Crouchback, Iarll Lancaster; roedd "
    "Stryd Mynwy’n ffynnu erbyn 1086; codwyd muriau’r dref a’r croesfannau caerog yn y drydedd ganrif ar ddeg; yn y "
    "bedwaredd a’r bymthegfed ganrif cafodd y dref ergyd gan bla a gwrthryfel, yn enwedig gwrthryfel Glyndŵr, a gwnaeth "
    "Harri VI hi’n fwrdeistref yn 1447; yn 1875 daeth Tŷ Mawr y Castell yn bencadlys Peirianwyr Brenhinol Brenhinol Sir "
    "Fynwy (Milisia), sydd â’i wreiddiau yn 1539, yr unig gatrawd heddiw sydd wedi goroesi o’r Rhyfel Cartref, ac amgueddfa "
    "hanes milwrol Trefynwy yw’r tŷ yn bennaf; mae Tŷ Mawr y Castell, y castell, Pont Mynwy a Neuadd y Sir i gyd ar radd I.",
    url=_GGAT)
CITES["mm-cadw-visit"] = src("Cadw", "Cadw", "Monmouth Castle: visit", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "‘It’s a surprise to find this ruin, tucked away as it is in a lane off Monmouth’s main shopping street’; at the "
    "crossings of the Wye and Monnow, only fragments remain, ruins of the 12th-century Great Tower and 13th-century hall; "
    "founded in the 11th century by William fitz Osbern; by the mid-14th century in the hands of Henry of Grosmont, ‘who "
    "modified the tower with large decorated windows whose outline can still be seen in the east wall’; Henry V was born "
    "here on 16 September 1386; free entry, open all year during reasonable daylight hours, dogs welcome, level access; "
    "park in the town centre, nearest car park in Glendower Street.",
    "Syndod yw cael yr adfail hwn, wedi’i guddio mewn lôn oddi ar brif stryd siopa Trefynwy; wrth groesfannau Gwy a "
    "Mynwy, darnau yn unig sydd ar ôl, adfeilion y Tŵr Mawr o’r ddeuddegfed ganrif a’r neuadd o’r drydedd ganrif ar ddeg; "
    "fe’i sefydlwyd yn yr unfed ganrif ar ddeg gan William fitz Osbern; erbyn canol y bedwaredd ganrif ar ddeg roedd yn "
    "nwylo Harri o’r Grysmwnt, a newidiodd y tŵr â ffenestri mawr addurnedig y gellir gweld eu hamlinell o hyd yn y mur "
    "dwyreiniol; ganed Harri V yma ar 16 Medi 1386; mynediad am ddim, ar agor drwy’r flwyddyn yn ystod oriau rhesymol o "
    "olau dydd, croeso i gŵn, mynediad gwastad; parcio yng nghanol y dref, a’r maes parcio agosaf yn Stryd Glyndŵr.",
    url=_CADW)
CITES["mm-cadw-lb2216"] = src("Cadw listing", "Rhestru Cadw", "Monmouth Castle, listed building 2216: full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Substantial portions remain of the 11th–12th-century Norman castle, developed in the 13th–14th centuries as the "
    "nucleus of the town’s defences; extended and improved by John of Gaunt in the mid 14th century; on the Royalist side "
    "in the Civil War, after which it rapidly became ruinous; ‘The great Round Tower, illustrated by Speed, was demolished "
    "in 1647 to make way for Great Castle House’, built in 1673 with the recovered stone; ‘The Great Hall continued in use "
    "as a courtroom until 1724’; the Great Hall was added in the mid 13th century, possibly 1270, and the Great Tower much "
    "altered about 1360; the Great Tower is a large rectangular one with three clasping buttressed corners; of the hall "
    "the north and west walls survive, the taller with two large windows; listed ‘as the key historic building in the "
    "development of the town of Monmouth’.",
    "Erys rhannau sylweddol o’r castell Normanaidd o’r unfed a’r ddeuddegfed ganrif, a ddatblygwyd yn y drydedd a’r "
    "bedwaredd ganrif ar ddeg yn galon amddiffynfeydd y dref; ei ehangu a’i wella gan John o Gaunt yng nghanol y "
    "bedwaredd ganrif ar ddeg; ar ochr y Brenin yn y Rhyfel Cartref, ac wedyn aeth yn adfail yn gyflym; dymchwelwyd y Tŵr "
    "Crwn mawr, a ddarluniwyd gan Speed, yn 1647 i wneud lle i Dŷ Mawr y Castell, a godwyd yn 1673 o’r cerrig; bu’r "
    "Neuadd Fawr yn llys barn hyd 1724; ychwanegwyd y Neuadd Fawr yng nghanol y drydedd ganrif ar ddeg, efallai yn 1270, a "
    "newidiwyd y Tŵr Mawr yn fawr tua 1360; tŵr petryal mawr yw’r Tŵr Mawr gyda bwtresi am dair cornel; o’r neuadd erys y "
    "muriau gogleddol a gorllewinol, a dwy ffenestr fawr yn yr uchaf; fe’i rhestrwyd fel adeilad hanesyddol allweddol "
    "datblygiad tref Trefynwy.",
    url=_LB + "2216")
CITES["mm-cadw-gch"] = src("Cadw listing", "Rhestru Cadw", "Great Castle House, Monmouth, listed building 2217: full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Built by the first Duke of Beaufort in 1673 (dated), Henry Somerset as he then was, ‘at that time President of the "
    "Council of Wales and the Marches’, on the site of the Great Round Tower and likely of its stone and that of the "
    "gatehouse; a town house for the Beauforts and for ceremony; about 1700 taken over for the Assize Courts, which moved "
    "from the Great Hall of the castle, until 1724, when the courts moved to the new Shire Hall; when Archdeacon Coxe "
    "visited in 1798 it was a girls’ school kept by Mrs Elizabeth Tudor; in 1852 it became headquarters of the "
    "Monmouthshire Militia, and side wings were added in 1863; it passed to the state when the Beauforts sold their "
    "Monmouth estates in 1901; it is the regimental headquarters of the Royal Monmouthshire Royal Engineers (Militia), "
    "‘the senior non-regular unit of the Army’, and the left wing houses the Regimental Museum (opened 1989); old red "
    "sandstone, a fine symmetrical design, ‘more Jacobean than Carolean in character’, the lunette over the entrance "
    "reading ‘1673’.",
    "Fe’i codwyd gan Ddug cyntaf Beaufort yn 1673 (mae’r dyddiad arno), Henry Somerset bryd hynny, Llywydd Cyngor Cymru a’r "
    "Gororau ar y pryd, ar safle’r Tŵr Crwn Mawr ac o’i gerrig ef a cherrig y porthdy yn ôl pob tebyg; tŷ tref i deulu "
    "Beaufort ac i seremonïau; tua 1700 fe’i cymerwyd gan y Brawdlysoedd, a symudodd o Neuadd Fawr y castell, hyd 1724, "
    "pan aethant i Neuadd newydd y Sir; pan ddaeth yr Archddiacon Coxe yn 1798 roedd yn ysgol i ferched dan ofal Mrs "
    "Elizabeth Tudor; yn 1852 daeth yn bencadlys Milisia Sir Fynwy, ac ychwanegwyd adenydd yn 1863; aeth i’r wladwriaeth "
    "pan werthodd teulu Beaufort eu stadau yn Nhrefynwy yn 1901; dyma bencadlys catrodol Peirianwyr Brenhinol Brenhinol Sir "
    "Fynwy (Milisia), uned anghyson hynaf y Fyddin, ac mae’r Amgueddfa Gatrodol (agorwyd 1989) yn yr adain chwith; tywodfaen "
    "coch, cynllun cymesur cain, yn fwy Iacobeaidd na Charolaidd, a’r lunette uwch y fynedfa’n dangos ‘1673’.",
    url=_LB + "2217")

_wylie("mm-wylie2-battle", "II", "pp. 67, 126, 150 and 158",
       "The Earl of Arundel brought 100 men-of-arms and 300 archers; ‘Of the archers, many of whom were Welshmen, 13 died "
       "and 69 were invalided home’, but the gaps were made good and ‘almost the full complement went forward with the "
       "army to Calais’, all present at the battle; on the march the archers ‘carried each a stout oak stake sharpened at "
       "both ends ready to plant at an angle in the ground and break the charge of any mounted men’; at Agincourt each "
       "archer ‘pitched one end of it a-slope into the soft rain-sodden ground beside him, while the other end stood out "
       "knee-high to break the onrush of the mounted French’; the French horsemen ‘got haunched on the stakes, the horses "
       "flounced and plunged and would not face the huzzing arrows but turned tail and galloped back’, tearing huge gaps "
       "in their own vanguard.",
       "Daeth Iarll Arundel â 100 o wŷr arfog a 300 o saethwyr; o’r saethwyr, llawer ohonynt yn Gymry, bu farw 13 ac "
       "anfonwyd 69 adref yn glaf, ond llanwyd y bylchau ac aeth bron y fintai gyfan ymlaen gyda’r fyddin i Calais, a phob un "
       "yn y frwydr; ar yr ymdaith cariai pob saethwr bolyn derw cryf wedi’i hogi’n bigog yn y ddau ben, i’w blannu ar ogwydd "
       "yn y ddaear a thorri rhuthr unrhyw farchogion; yn Agincourt plannodd pob saethwr un pen ar osgo yn y tir meddal "
       "gwlyb wrth ei ochr, a’r pen arall yn sefyll allan at y pen-glin i dorri rhuthr marchogion Ffrainc; aeth marchogion "
       "Ffrainc yn sownd ar y polion, stranciodd y meirch ac ni fynnent wynebu’r saethau suo ond troi a charlamu’n ôl, gan "
       "rwygo bylchau mawr yn eu blaengad eu hunain.")
_ll("mm-lloyd-1234", "pp. 679–682",
    "As late as 14 October 1233 the grant of the manor of Purleigh in Essex to Llywelyn’s son Dafydd showed good "
    "relations with the English court; when Earl Richard retook Usk and his friends in Glamorgan stormed Cardiff, "
    "Llywelyn ‘ranged himself on the side of the baronial opposition’; in March 1234 Henry of Turbeville came with a fleet "
    "from Bristol to raise the siege of Carmarthen, the bridge was broken and ‘the veteran Rhys Gryg was mortally "
    "wounded’; early in February Earl Richard left Wales for Ireland; Llywelyn agreed a truce on 6 March at Brockton, near "
    "Bishop’s Castle; on 9 April the newly consecrated archbishop, Edmund Rich, ‘won a complete victory over Peter of "
    "Winchester’; in June there was a general pacification, Gilbert Marshal became Earl of Pembroke and Peter of Rivaux "
    "was stripped of his Welsh possessions; on 21 June the archbishop and the two bishops met Llywelyn at Middle, half-way "
    "between Ellesmere and Shrewsbury, and made a truce for two years, ratified by the king on 7 July: no new castle to be "
    "built, no ruined one restored, and Llywelyn kept his hold on Cardigan and Builth.",
    "Mor hwyr â 14 Hydref 1233 dangosai rhodd maenor Purleigh yn Essex i Ddafydd, mab Llywelyn, gysylltiad da â llys "
    "Lloegr; pan gipiodd yr Iarll Richard Frynbuga’n ôl ac i’w gyfeillion ym Morgannwg ymosod ar Gaerdydd a’i chymryd, "
    "safodd Llywelyn gyda gwrthblaid y barwniaid; ym mis Mawrth 1234 daeth Henry de Turbeville â llynges o Fryste i godi "
    "gwarchae Caerfyrddin, torrwyd y bont a chlwyfwyd yr hen ryfelwr Rhys Gryg yn angheuol; yn gynnar ym mis Chwefror "
    "gadawodd yr Iarll Richard Gymru am Iwerddon; cytunodd Llywelyn i gadoediad ar 6 Mawrth yn Brockton ger Bishop’s "
    "Castle; ar 9 Ebrill enillodd yr archesgob newydd, Edmund Rich, fuddugoliaeth lwyr dros Peter o Winchester; ym mis "
    "Mehefin cafwyd heddwch cyffredinol, daeth Gilbert Marshal yn Iarll Penfro a thynnwyd ei eiddo yng Nghymru oddi ar "
    "Peter de Rivaux; ar 21 Mehefin cyfarfu’r archesgob a’r ddau esgob â Llywelyn ym Middle, hanner ffordd rhwng Ellesmere "
    "ac Amwythig, a gwneud cadoediad am ddwy flynedd, a gadarnhawyd gan y brenin ar 7 Gorffennaf: dim castell newydd i’w "
    "godi, dim un adfeiliedig i’w adfer, a Llywelyn i gadw ei afael ar Aberteifi a Llanfair-ym-Muallt.")
CITES["mm-cadw-grosmont"] = src("Cadw", "Cadw", "Grosmont Castle: visit", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "One of the ‘Three Castles of Gwent’ with Skenfrith and White Castle; the first earth-and-timber castle was built on a "
    "gros mont, French for ‘big hill’, and later replaced in stone, with a thirteenth-century gatehouse and round towers "
    "and noble apartments a century later; in the fifteenth century it was besieged in the rising of Owain Glyndŵr; free "
    "entry, open 10am to 4pm, closed 24–26 December and 1 January; a short walk over grass to the castle bridge.",
    "Un o ‘Dri Chastell Gwent’ gydag Ynysgynwraidd a’r Castell Gwyn; codwyd y castell pridd a phren cyntaf ar gros mont, "
    "Ffrangeg am ‘fryn mawr’, a daeth castell carreg yn ei le, gyda phorthdy a thyrau crwn o’r drydedd ganrif ar ddeg a "
    "fflatiau bonheddig ganrif yn ddiweddarach; yn y bymthegfed ganrif fe’i gwarchaewyd yng ngwrthryfel Owain Glyndŵr; "
    "mynediad am ddim, ar agor 10 y bore hyd 4 y prynhawn, ar gau 24–26 Rhagfyr ac 1 Ionawr; taith fer dros laswellt at "
    "bont y castell.",
    url="https://cadw.gov.wales/visit/places-to-visit/grosmont-castle")


def _more(key, en, cy):
    n = CITES[key]["note"]
    CITES[key]["note"] = (n[0] + en, n[1] + cy)


_more("mm-wylie2-battle",
      " To the French heralds Henry answered that all the way from Harfleur he had been pressing on towards Calais without "
      "stopping in any walled town, and ‘that there was no need to fix a day or place, for they would find him ready in the "
      "open any day they liked, — and so God’s will be done!’",
      " Atebodd Harri herodron Ffrainc ei fod wedi pwyso ymlaen yr holl ffordd o Harfleur am Calais heb aros mewn un dref "
      "gaerog, ac nad oedd angen pennu dydd na lle, oherwydd fe’i caent yn barod yn y maes agored unrhyw ddydd a fynnent, a "
      "bydded ewyllys Duw.")
_more("mm-lloyd-1234",
      " With the Marshal were Gilbert Turbeville, Raymond Sully, Gilbert Umfraville, John le Sor, John of St Quintin and "
      "Roger Berkrolles; the king’s adherents included John of Monmouth, John fitz Alan, Walter Clifford, Walter Lacy and "
      "Thomas Corbet; Hubert de Burgh was carried off to Chepstow by way of the Aust ferry on his release.",
      " Gyda’r Marshal roedd Gilbert Turbeville, Raymond Sully, Gilbert Umfraville, John le Sor, John o St Quintin a Roger "
      "Berkrolles; ymhlith gwŷr y brenin roedd John o Drefynwy, John fitz Alan, Walter Clifford, Walter Lacy a Thomas "
      "Corbet; cariwyd Hubert de Burgh i Gas-gwent ar fferi Aust pan ryddhawyd ef.")
_more("mm-nicolas",
      " The chronicler Hall thought more than twenty-five English must have fallen, ‘considering that the battle was "
      "earnestly and furiously fought by the space of three long hours’.",
      " Tybiai’r croniclydd Hall fod mwy na phump ar hugain o Saeson wedi syrthio, gan i’r frwydr gael ei hymladd yn daer ac "
      "yn ffyrnig am dair awr hir.")
CITES["mm-nicolas-return"] = src("Nicolas, Agincourt, 1833", "Nicolas, Agincourt, 1833",
    "History of the Battle of Agincourt, pp. 147–156",
    "Sir Harris Nicolas, second edition, Johnson & Co., London, 1833; Internet Archive",
    "Syr Harris Nicolas, ail argraffiad, Johnson & Co., Llundain, 1833; Internet Archive",
    "Henry embarked for England on Saturday 16 November and reached Dover late that day (Walsingham adds, in a heavy fall "
    "of snow); people rushed into the sea and carried him ashore; at Canterbury the archbishop and clergy met him; he slept "
    "at Eltham on 22 November; on 23 November the Mayor, aldermen and citizens, ‘to the number of twenty thousand, all on "
    "horseback’, met him at Blackheath; the pageant at London Bridge and Cheap, with the song ‘Welcome Henry the Fifth, "
    "King of England and of France’, and fourteen bishops at St Paul’s; ‘Henry’s deportment was strikingly modest and "
    "unassuming’: in a purple robe, he would not let his battered Agincourt helmet be shown, ‘nor would he permit the "
    "minstrels to compose or sing songs in his praise, but persisted in attributing the merit of his victory to God alone’.",
    "Hwyliodd Harri am Loegr ddydd Sadwrn 16 Tachwedd a chyrraedd Dover yn hwyr y diwrnod hwnnw (mewn eira trwm, medd "
    "Walsingham); rhuthrodd pobl i’r môr a’i gario i’r lan; yng Nghaergaint daeth yr archesgob a’r clerigwyr i’w gyfarfod; "
    "cysgodd yn Eltham ar 22 Tachwedd; ar 23 Tachwedd daeth y Maer, yr henaduriaid a’r dinasyddion, ugain mil ar gefn "
    "ceffyl, i’w gyfarfod ar Blackheath; y pasiant ar Bont Llundain ac yn Cheap, gyda’r gân ‘Croeso, Harri’r Pumed’, a "
    "phedwar esgob ar ddeg yn Sant Paul; roedd Harri’n wylaidd iawn: mewn mantell borffor, ni adawai i’w helm dolciog o "
    "Agincourt gael ei dangos, na’r cerddorion ganu caneuon yn ei glod, a rhoddodd glod y fuddugoliaeth i Dduw yn unig.",
    url=_NIC)
_more("mm-lloyd-1234",
      " After Middle ‘the truce was renewed from year to year until Llywelyn’s death’ (prolonged 1236, 1237 and 1238), ‘so "
      "that in substance the Pact of Middle was a treaty of peace, the crowning achievement of the prince’s long and "
      "victorious career. He fought no more battles with the English; he had won for himself and for his people a secure and "
      "well-guarded independence’; meanwhile ‘the realms of Gwynedd and Powys lay in profoundest peace’ and ‘Welsh "
      "literature, law and religion quietly prospered’.",
      " Wedi Middle adnewyddwyd y cadoediad o flwyddyn i flwyddyn hyd farw Llywelyn (1236, 1237 a 1238), fel mai cytundeb "
      "heddwch oedd Cytundeb Middle mewn gwirionedd, coron ar yrfa hir a buddugoliaethus y tywysog; ni ymladdodd frwydr "
      "arall â’r Saeson, ac enillodd iddo’i hun ac i’w bobl annibyniaeth ddiogel; yn y cyfamser gorweddai Gwynedd a Phowys "
      "mewn heddwch dwfn a ffynnodd llenyddiaeth, cyfraith a chrefydd Cymru.")
_more("mm-coxe-castle",
      " Henry studied at Oxford under his uncle Cardinal Beaufort; Stowe, from Elmham: ‘This prince exceeded the meane "
      "stature of men, he was beautifull of visage, his necke long, body slender and leane, and his bones small; "
      "nevertheless he was of marvellous great strength, and passing swift in running, insomuch that he with two other of "
      "his lords, without hounds, bow, or other engine, would take a wilde bucke or doe in a large parke’.",
      " Astudiodd Harri yn Rhydychen dan ei ewythr y Cardinal Beaufort; Stowe, o Elmham: roedd yn dalach na’r cyffredin, yn "
      "hardd ei wedd, â gwddf hir, corff main ac esgyrn bychain, ond o nerth rhyfeddol ac mor chwim nes gallai ef a dau "
      "arglwydd arall ddal hydd neu ewig wyllt mewn parc mawr heb gŵn, bwa na dyfais arall.")


CITES["mm-brut-1233"] = brut("1201-1240", "the year 1233",
    "Llywelyn went into Brycheiniog and destroyed all the castles and towns of the country, fought the castle of Brecon "
    "for a month ‘with missiles and engines’ and burned the town to ashes; on his return he burned the town of Clun and "
    "subdued the Vale of Teveidiog, burned Welshpool, razed the Red Castle and burned Oswestry; that year king Henry and "
    "Richard Marshal fell out, and ‘the earl entered into treaty with Llywelyn, son of Iorwerth, and the Welsh princes’; "
    "he and Owain ap Gruffudd ap yr Arglwydd Rhys ‘proceeded against Aber Mynyw, and burned it, and slaughtered the king’s "
    "men, who were there in garrison’.",
    "Aeth Llywelyn i Frycheiniog a dinistrio holl gestyll a threfi’r wlad, ymladd â chastell Aberhonddu am fis â "
    "pheiriannau a llosgi’r dref yn lludw; ar ei ffordd yn ôl llosgodd dref Colunwy a darostwng Dyffryn Tefeidiad, llosgi’r "
    "Trallwng, bwrw’r Castell Coch i’r llawr a llosgi Croesoswallt; y flwyddyn honno bu terfysg rhwng y Brenin Harri a "
    "Richard Marshal, a chytunodd yr iarll â Llywelyn ab Iorwerth a thywysogion Cymru; aeth ef ac Owain ap Gruffudd ap yr "
    "Arglwydd Rhys am ben Aber Mynwy a’i llosgi a lladd gwŷr y brenin a oedd yno’n ei chadw.")


LONG["monmouth-castle"] = dict(
    en=[
        "Castell Trefynwy stands on a low hill above the meeting of two rivers, the Wye and the Monnow, at the eastern gate of Wales.[[cite:mm-ggat-hlca,mm-cadw-visit]] Only a few walls are left: the ruin of a twelfth-century Great Tower and a thirteenth-century hall, tucked away in a lane off the main street.[[cite:mm-cadw-visit]] Yet few castles in Wales have seen so much. A Breton lord founded a priory beside it, the greatest writer on the old kings of Britain grew up in its shadow, the Earl Marshal and the allies of Llywelyn Fawr fought beneath its walls, and in 1386 a king was born in its tower.[[cite:mm-lloyd-wihenoc,g07-dwb-geoffrey,mm-wend-1233,g09-cadw-monmouthcastle]]",
        "|| Roman fort | Blestium, in the Antonine Itinerary[[cite:mm-ggat-hlca]]",
        "|| Castle founded | by William fitz Osbern, before 1071[[cite:mm-ggat-hlca,cs-lloyd-375]]",
        "|| Priory | founded by Wihenoc the Breton, for St Florent of Saumur[[cite:mm-lloyd-wihenoc]]",
        "|| Battles under the walls | 25 November and 26 December 1233[[cite:mm-wend-1233,b3g-lloyd-1233]]",
        "|| Henry V born | 16 September 1386[[cite:g09-cadw-monmouthcastle]]",
        "|| Great Castle House | 1673[[cite:mm-cadw-gch]]",
        "## Where the Wye meets the Monnow",
        "In Welsh the town is Trefynwy, the town on the Monnow. When Archdeacon William Coxe toured the county in 1798, he heard it called sometimes Aberfyno, the mouth of the Monnow, but more often Trefynwy, and the chronicle of the Welsh princes knew it as Aber Mynwy.[[cite:mm-coxe-town,mm-cadw-gch,b3g-brut-1233]]",
        "Long before there was a castle, Rome was here. It is largely accepted that the fort called Blestium in the Antonine Itinerary, the Roman road book, stood at Monmouth, and digs along Monnow Street by the Glamorgan-Gwent Archaeological Trust have found more signs of the Romans.[[cite:mm-ggat-hlca]] The first settlement was probably a military one, around the fort. Between the second and fourth centuries AD the people here were mostly civilians, and they worked so much iron that the place lived largely by industry.[[cite:mm-ggat-hlca]] In 1767 two coins of Constantine the Great turned up in the garden of the master of the free school, and a former mayor kept a coin of Carausius found in the town.[[cite:mm-coxe-castle]]",
        "## Between Gwent and Ergyng",
        "Monmouth stands on an old border inside Wales. To the south and west lay Gwent, the land between the Usk, the Wye, the Monnow and the sea, whose kings held court in the rich lowland by the Severn, where Caerwent gave the kingdom its name.[[cite:cs-lloyd-gwent]] To the north and east, across the Monnow, lay Ergyng, which the English called Archenfield, bounded by the Wye, the Worm and the Monnow. The Welsh saints were honoured all through it: Dewi had a great church at Much Dewchurch, and Dyfrig a group of churches along the banks of the Wye.[[cite:r3a-lloyd1-erging]]",
        "The two lands came together in the line of the kings of Gwent. About 630 Meurig ap Tewdrig held both Glywysing and Gwent.[[cite:b3a-lloyd-gwent]] The charters of the Book of Llandaf name his wife as Onbrawst, daughter of Gwrgan Fawr, king of Ergyng, and their son as Athrwys.[[cite:g63-wcd-meurig,g63-wcd-gwrgan]] Welsh tradition holds that Athrwys ap Meurig, king of Gwent and Ergyng, was King Arthur.[[cite:holy-kingdom,lr3-ebk-athrwys]]",
        "The church came early to Monmouth too. Where St Mary’s stands today there was a church of St Cadog in the eighth century, and John Speed’s map of 1610 still marked it as the Monks’ Church.[[cite:mm-ggat-hlca]] The kings of the south kept their hold on this country to the eve of the Normans. The Book of Llandaf shows Rhydderch ab Iestyn, named as king, witnessing a grant near Llanfocha, St Maughan’s, a few miles from Monmouth, and his son Gruffudd, king of Morgannwg, making another grant on the Monnow.[[cite:b3d-lloyd2-south]]",
        "## William fitz Osbern’s castle",
        "The Normans came within a year of their conquest of England. William fitz Osbern, kinsman and friend of William the Conqueror, was made earl of Hereford early in 1067.[[cite:g11-dwb-fitzosbern]] In four years he did so much that, as J. E. Lloyd wrote, with a longer life he might have won South Wales twenty years sooner. He built strong castles at Wigmore, Clifford, Ewias Harold, Monmouth and Chepstow, each the centre of a Norman settlement, and from his bases at Monmouth and Chepstow he pushed on as far as the Usk.[[cite:cs-lloyd-375]]",
        "Monmouth was among the very first. William fitz Osbern founded it soon after the conquest and before 1071, on the top of the low hill above the two rivers, close to the Forest of Dean, and Norman lords held it as the head of an independent lordship until 1267.[[cite:mm-ggat-hlca]] The earl was wise enough to let many of the Welsh of Gwent keep their lands on the good terms that King Gruffudd ap Llywelyn had given them, and the Welsh reeves kept their places.[[cite:g11-dwb-fitzosbern,cs-lloyd-375]]",
        "He did not live to see much of his work. He left England at the end of 1070 and was killed near Cassel in Flanders on 20 February 1071. His son Roger plotted against the king in 1075, and was punished with prison for life and the loss of all his lands.[[cite:cs-lloyd-375]]",
        "## Wihenoc the Breton",
        "After the fall of Earl Roger the king put Monmouth in the charge of a Breton, Wihenoc.[[cite:mm-lloyd-wihenoc]] He did something that marked the town for ever. He gave the church at Monmouth, with much land, to the great abbey of St Florent at Saumur on the Loire, and then showed how much he meant it by giving up his lordship and entering St Florent as a monk himself.[[cite:mm-lloyd-wihenoc]] So began Monmouth Priory, a house of Benedictine monks, and the old church of St Cadog seems to have been taken into it from about 1075.[[cite:mm-ggat-hlca,mm-coxe-town]]",
        "Wihenoc handed his place to his brother’s son, William fitz Baderon, from whom the later lords of Monmouth came.[[cite:mm-lloyd-wihenoc]] Domesday Book, in 1086, records four ploughlands of the king’s own in the castle of Monmouth in William’s keeping, and by then a town was thriving along Monnow Street below the castle.[[cite:mm-coxe-castle,mm-ggat-hlca]] William’s son Baderon followed him about 1125, and his heirs took the name ‘of Monmouth’ from the castle.[[cite:mm-lloyd-wihenoc,mm-coxe-castle]]",
        "The priory lasted until the Dissolution, when it was valued at a little over £56 a year, and its last prior, Richard Taltbush, was given a pension.[[cite:mm-coxe-town]] When Coxe came, the tower and the lower part of the spire of St Mary’s, the parish church, were still the old priory church.[[cite:mm-coxe-town]]",
        "## Geoffrey of Monmouth",
        "The priory town gave the world one of its most famous writers. Geoffrey of Monmouth was born between 1090 and 1100 and brought up at Monmouth.[[cite:g07-dwb-geoffrey]] In his own day he was often called Geoffrey Arthur, Gaufridus Artur, and he used that name before he was famous. J. E. Lloyd thought his father may have been named Arthur, and that Geoffrey was very likely the son of one of the Bretons who had followed Wihenoc to Monmouth.[[cite:mm-lloyd-geoffrey]] That, Lloyd thought, would explain his deep love for the story of the old British kings, and why in his book the Britons of the island so often look for help to the Britons of Armorica.[[cite:mm-lloyd-geoffrey]]",
        "His History of the Kings of Britain appeared at the beginning of 1136. It tells the story of the Britons from the coming of Brutus to the arrival of the Saxons, and Geoffrey named as his chief source ‘a very ancient book’ in the British tongue, given him by Walter, archdeacon of Oxford.[[cite:g07-dwb-geoffrey]] It was at once widely popular, and about two hundred copies written by hand survive.[[cite:g07-dwb-geoffrey]] Lloyd called him the real fount and source of the fame of King Arthur across Europe, and from his pages, by way of Holinshed and Spenser, came Shakespeare’s King Lear.[[cite:mm-lloyd-geoffrey,mm-coxe-town]]",
        "He was made bishop of St Asaph, ordained priest at Westminster on 11 February 1152 and consecrated at Lambeth on 24 February, and the Welsh chronicles give his death in 1155.[[cite:g04-dwb-geoffrey]] At Monmouth his memory never faded. In Coxe’s day tradition in the town still pointed out a small room of the old priory, with the remains of fine windows and ceiling, as the library of Geoffrey of Monmouth.[[cite:mm-coxe-town]]",
        "-> person-geoffrey-of-monmouth.html | Geoffrey of Monmouth",
        "## The war of 1233",
        "A century later Monmouth stood at the heart of a war in which the Welsh fought beside a great earl of the March. In 1233 Richard Marshal, Earl of Pembroke, ‘a gallant and high-minded knight’, was driven into rebellion by the foreign party around the young King Henry III, and that autumn Llywelyn ab Iorwerth, Llywelyn Fawr, took his side.[[cite:b3g-lloyd-1233]] The Brut tells what came next:",
        "> And then the earl entered into treaty with Llywelyn, son of Iorwerth, and the Welsh princes; and immediately he, and Owain, son of Gruffudd, son of the lord Rhys, assembled a vast army, and proceeded against Aber Mynyw, and burned it, and slaughtered the king’s men, who were there in garrison. | Brut y Tywysogion, the year 1233, translated by John Williams ab Ithel",
        "The castle still held for the king. Roger of Wendover tells how, on St Catherine’s Day, 25 November, the earl rode round the walls with only a hundred knights to look at the defences, and the captain of the castle, Baldwin de Guisnes, came out against him with a thousand men.[[cite:mm-wend-1233]] The earl would not run, for he had never yet turned his back on an enemy. He fought twelve men at once, lost his horse, pulled a knight from the saddle and rode on, and was being dragged away by the bridle when one of his own crossbowmen shot Baldwin through his armour.[[cite:mm-wend-1233]] Then the earl’s army came up, the king’s men broke, and many drowned in the river where a bridge near the castle had been broken.[[cite:mm-wend-1233]]",
        "The day after Christmas John of Monmouth, the lord of the town, came out to surprise the earl, and the earl caught him in an ambush in a wood, with a din of horns and trumpets, and routed him.[[cite:mm-wend-1233,b3g-lloyd-1233]] In January 1234 the earl and Llywelyn together burned their way to the walls of Shrewsbury.[[cite:mm-wend-1233]]",
        "-> battle-grosmont.html | The war of 1233: Grosmont and Monmouth",
        "## The house of Lancaster",
        "The line of the lords of Monmouth did not last. In the civil wars of Henry III’s long reign the castle was taken and retaken, and John of Monmouth, who had no son, gave the castle and honour to the king’s son, the Lord Edward.[[cite:mm-coxe-castle]] In 1265 Simon de Montfort, with Llywelyn ap Gruffudd as his ally, took Monmouth, Usk and Newport, and let Llywelyn loose upon the plains of Gwent.[[cite:mm-lloyd-1265]] The Tudor antiquary William Lambarde wrote that Simon took the castle and razed it to the ground.[[cite:mm-coxe-castle]]",
        "In 1267, the year of the Treaty of Montgomery that recognised Llywelyn as Prince of Wales, Henry III gave Monmouth, with the Three Castles of Grosmont, Skenfrith and White Castle, to his younger son Edmund Crouchback, Earl of Lancaster.[[cite:mm-ggat-hlca,mm-coxe-castle,g05-lloyd-1267]] From then on it was a castle of the house of Lancaster. Its Great Hall was added about this time, in the middle of the thirteenth century, possibly in 1270.[[cite:mm-cadw-lb2216]]",
        "Under Lancaster the town grew strong. Late in the thirteenth century the old timber bridge over the Monnow was replaced by a stone bridge with a gatehouse, part of the strengthening of the town’s defences about 1297 to 1315, when the burgesses also built the town walls. It is now the only bridge gateway of its kind left in Britain.[[cite:g09-cadw-monnow,t3c-cadw-monnowbridge]]",
        "By the middle of the fourteenth century the castle belonged to Henry of Grosmont, first Duke of Lancaster, who remodelled the Great Tower with large decorated windows, whose outline can still be seen in the east wall.[[cite:mm-cadw-visit]] It passed with his daughter Blanche to her husband, John of Gaunt, who extended and improved it, and it became a favourite home of John and of his son Henry Bolingbroke.[[cite:mm-coxe-castle,mm-cadw-lb2216]]",
        "## Henry of Monmouth",
        "On 16 September 1386 a son was born in the tower to Henry Bolingbroke and his wife, Mary de Bohun: the future King Henry V.[[cite:g09-cadw-monmouthcastle,mm-coxe-castle]] About 1800 Coxe was shown the very room, an upper floor fifty-eight feet long and twenty-four wide, with walls ten feet thick and decorated Gothic windows, and the beams of its floor still jutting from the walls.[[cite:mm-coxe-castle]] The boy was known all his life as Henry of Monmouth.[[cite:mm-coxe-castle]]",
        "He was not born to be king, but there was talk of greatness early. King Richard II, his kinsman, was fond of the boy, and told him he believed he was the one to fulfil the prophecy of Merlin, that a prince would be born in Wales whose praise would one day sound throughout the world; the chroniclers counted Monmouth as part of Wales.[[cite:mm-wylie1-merlin]] He grew up gifted. He rode, swam and hunted by the age of ten, and he loved music and wrote church music under the name Roy Henry.[[cite:g46-bbc-harri5,mm-coxe-castle]]",
        "When his father took the throne in 1399, the twelve-year-old Henry was made Prince of Wales.[[cite:g46-bbc-harri5]] His youth, A. G. Bradley wrote, was not spent idling in London but on the Welsh border, amid the clash of arms: his whole early manhood went on a long struggle with Owain Glyndŵr for the loyalty of the Welsh people, which both of them claimed.[[cite:mm-brad-henry]] At Shrewsbury in 1403, before he was sixteen, he was wounded in the face by an arrow and would not leave the field.[[cite:mm-coxe-castle]]",
        "As king he took his army to France in 1415, and the men of Wales went with him. Many Welsh squires and some 500 longbowmen from South Wales, with true Welsh names, were recruited for the campaign, and at Agincourt on 25 October Dafydd Gam of Brecon fell.[[cite:mm-wylie1-wales,bt3-gam-dwb]] In Shakespeare’s play the king, speaking of his birth at Monmouth, tells the Welsh captain Fluellen, ‘I am Welsh, you know, good countryman.’[[cite:bt3-henryv]] Fluellen speaks too of the leeks the Welshmen wore in their Monmouth caps, and the caps were real: knitted in the town, they were much prized in Henry’s day and long worn by soldiers.[[cite:mm-coxe-town]]",
        "In 1792 the town set a statue of Henry, by the sculptor Charles Peart, in a niche on the front of the Shire Hall of 1724 in Agincourt Square.[[cite:g09-cadw-shirehall-mon]]",
        "-> battle-agincourt.html | Agincourt, 1415: Henry of Monmouth and the Welsh longbowmen",
        "-> person-henry-v.html | Henry V, Harri o Fynwy",
        "## Owain Glyndŵr in Gwent",
        "The war of Owain Glyndŵr came to Monmouth’s doorstep. In 1404 Owain, after a hard fight with the Earl of Warwick at Mynydd Cwm-du, followed the earl back to the Herefordshire border and there beat him badly in a pitched battle at Craig-y-dorth, on the road between Chepstow and Monmouth near Trelog common.[[cite:g75-bradley-cwmdu]]",
        "On 11 March 1405 the men of Glamorgan, Usk, Netherwent and Overwent, eight thousand by their own count, burned part of Grosmont, a town ‘within your lordship of Monmouth’, as Prince Henry wrote to his father.[[cite:b3h-brad-grosmont,bt-wylie2-usk]] In May Owain’s son Gruffudd attacked the castle of Usk and was taken at Pwll Melyn.[[cite:bt-pwll-usk]] That summer the French and Welsh army marched east through Wales, and the prince harried the march of the Welsh through Monmouth.[[cite:mm-brad-1405]]",
        "The war left its mark on the town, which suffered in the fourteenth and fifteenth centuries from plague and from the rising, until Henry VI made it a borough in 1447.[[cite:mm-ggat-hlca]] At the start of his reign Henry V still paid a garrison of ten men-at-arms and twenty longbowmen ‘at Monmouth in Wales’.[[cite:mm-wylie1-wales]] And Owain was never far away. Up the Monnow at Kentchurch Court lived his daughter Alice with her husband, John Scudamore, and the family still keep a tower there as the lodging of Owain in his last years.[[cite:cc-bradley-alice]] Before he sailed for France, Henry sent Gilbert Talbot to offer Owain a pardon if he would ask for it. No record remains that Owain ever did.[[cite:mm-wylie1-wales]]",
        "-> battle-craig-y-dorth.html | Craig y Dorth, 1404",
        "## Herberts and Tudors",
        "In the Wars of the Roses the castle passed for a while into Welsh hands. In the fifth year of his reign Edward IV granted it to William Herbert, Lord Herbert, later Earl of Pembroke, the son of Sir William ap Thomas of Raglan and Gwladus, daughter of Dafydd Gam, though in time it came back to the duchy of Lancaster.[[cite:mm-coxe-castle,g20-dwb-herbert]] When Henry VI was restored in 1470, Jasper Tudor came straight back to Wales. He was at Monmouth on 16 December, on his way west to Pembroke and to his nephew, the young Harri Tudur.[[cite:g20-evans-1470]] Under the Act of Union of 1535 Monmouth became the shire town of the new county of Monmouth.[[cite:g09-ggat-wye011]]",
        "## Great Castle House",
        "The castle’s last war was the Civil War. It was held in turn for the king and for Parliament, and fell to Parliament for good in 1645. When Oliver Cromwell came in 1646 he ordered it slighted.[[cite:b3i-ggat-monmouth]] The great round tower that John Speed had drawn was pulled down in 1647.[[cite:mm-cadw-lb2216]]",
        "Out of its stones a new house rose. In 1673 Henry Somerset, later the first Duke of Beaufort and then President of the Council of Wales and the Marches, built Great Castle House on the site of the round tower: a handsome, even-fronted house of old red sandstone, with the date 1673 above its door.[[cite:mm-cadw-gch]] The judges of the assizes had long sat in the castle’s Great Hall. About 1700 they moved into the new house, and in 1724 they moved again, to the new Shire Hall in Agincourt Square.[[cite:mm-cadw-gch,mm-cadw-lb2216]]",
        "The Beauforts never forgot whose birthplace this was. The old duke had his granddaughter, the Marchioness of Worcester, give birth to her first child in the house, ‘near that spot of ground and space of air, where our great hero Henry V. was born’.[[cite:mm-coxe-castle]] When Coxe came in 1798 the house was a school for young ladies, kept by Mrs Elizabeth Tudor.[[cite:mm-cadw-gch]]",
        "## The Royal Monmouthshire Royal Engineers",
        "In 1852 Great Castle House became the headquarters of the Monmouthshire Militia, and side wings were added in 1863.[[cite:mm-cadw-gch]] From 1875 it was the headquarters of the Royal Monmouthshire Royal Engineers (Militia), and when the Beauforts sold their Monmouth lands in 1901 the house passed to the state.[[cite:mm-ggat-hlca,mm-cadw-gch]]",
        "The regiment traces its beginnings to 1539. It is the senior non-regular unit of the British Army, and the only regiment of today that survives from the time of the Civil War.[[cite:mm-ggat-hlca,mm-cadw-gch]] Its regimental museum, opened in 1989 in the left wing of the house, tells the military story of Monmouth.[[cite:mm-cadw-gch,mm-ggat-hlca]]",
        "## Visiting today",
        "Cadw cares for Monmouth Castle, and entry is free. It is open all year during reasonable daylight hours, a few steps from the main street, and the nearest car park is in Glendower Street.[[cite:mm-cadw-visit]] What remains is more than it seems at first: the Great Tower, with buttresses clasping three of its corners and its fourteenth-century windows, and the north and west walls of the Great Hall, the taller with two large windows.[[cite:mm-cadw-lb2216]]",
        "Great Castle House stands beside the ruin, and down the hill the town keeps the rest of the story: the Shire Hall with Henry’s statue, St Mary’s on the site of the priory, and the gate on the Monnow Bridge. All four, with the castle itself, are listed at grade I.[[cite:mm-ggat-hlca,g09-cadw-shirehall-mon,g09-cadw-monnow]]",
        "## More on Monmouth Castle",
        "-> battle-grosmont.html | The war of 1233: Grosmont and Monmouth",
        "-> battle-agincourt.html | Agincourt, 1415",
        "-> person-henry-v.html | Henry V, Harri o Fynwy",
        "-> person-geoffrey-of-monmouth.html | Geoffrey of Monmouth",
        "-> town-monmouth.html | The town of Monmouth",
    ],
    cy=[
        "Saif Castell Trefynwy ar fryn isel uwchben man cyfarfod dwy afon, Gwy a Mynwy, wrth borth dwyreiniol Cymru.[[cite:mm-ggat-hlca,mm-cadw-visit]] Ychydig furiau’n unig sydd ar ôl: adfail Tŵr Mawr o’r ddeuddegfed ganrif a neuadd o’r drydedd ganrif ar ddeg, wedi’u cuddio mewn lôn oddi ar y brif stryd.[[cite:mm-cadw-visit]] Eto ychydig o gestyll Cymru a welodd gymaint. Sefydlodd arglwydd o Lydaw briordy wrth ei ymyl, tyfodd awdur mwyaf hen frenhinoedd Prydain yn ei gysgod, ymladdodd yr Iarll Marshal a chynghreiriaid Llywelyn Fawr dan ei furiau, ac yn 1386 ganed brenin yn ei dŵr.[[cite:mm-lloyd-wihenoc,g07-dwb-geoffrey,mm-wend-1233,g09-cadw-monmouthcastle]]",
        "|| Caer Rufeinig | Blestium, yn Nheithlyfr Antoninus[[cite:mm-ggat-hlca]]",
        "|| Sefydlu’r castell | gan William fitz Osbern, cyn 1071[[cite:mm-ggat-hlca,cs-lloyd-375]]",
        "|| Priordy | a sefydlwyd gan Wihenoc y Llydawr, i Sant Fflorens Saumur[[cite:mm-lloyd-wihenoc]]",
        "|| Brwydrau dan y muriau | 25 Tachwedd a 26 Rhagfyr 1233[[cite:mm-wend-1233,b3g-lloyd-1233]]",
        "|| Geni Harri V | 16 Medi 1386[[cite:g09-cadw-monmouthcastle]]",
        "|| Tŷ Mawr y Castell | 1673[[cite:mm-cadw-gch]]",
        "## Lle mae Gwy yn cwrdd â Mynwy",
        "Trefynwy yw enw’r dref yn Gymraeg, y dref ar afon Mynwy. Pan deithiodd yr Archddiacon William Coxe drwy’r sir yn 1798, clywodd ei galw weithiau’n Aberfyno, aber Mynwy, ond yn amlach Trefynwy, ac Aber Mynwy oedd hi i gronicl tywysogion Cymru.[[cite:mm-coxe-town,mm-cadw-gch,b3g-brut-1233]]",
        "Ymhell cyn bod castell, roedd Rhufain yma. Derbynnir yn gyffredinol mai yn Nhrefynwy y safai’r gaer a elwir Blestium yn Nheithlyfr Antoninus, llyfr ffyrdd y Rhufeiniaid, ac mae cloddio gan Ymddiriedolaeth Archaeolegol Morgannwg-Gwent ar hyd Stryd Mynwy wedi dod o hyd i ragor o olion y Rhufeiniaid.[[cite:mm-ggat-hlca]] Anheddiad milwrol oedd y cyntaf yn ôl pob tebyg, o gwmpas y gaer. Rhwng yr ail a’r bedwaredd ganrif OC sifiliaid oedd y bobl yma gan mwyaf, a gweithient gymaint o haearn nes bod y lle’n byw ar ddiwydiant i raddau helaeth.[[cite:mm-ggat-hlca]] Yn 1767 daeth dwy geiniog o Gystennin Fawr i’r golwg yng ngardd meistr yr ysgol rad, a chadwai cyn-faer geiniog o Carausius a gafwyd yn y dref.[[cite:mm-coxe-castle]]",
        "## Rhwng Gwent ac Ergyng",
        "Saif Trefynwy ar hen ffin o fewn Cymru. I’r de a’r gorllewin roedd Gwent, y wlad rhwng Wysg, Gwy, Mynwy a’r môr, lle cynhaliai ei brenhinoedd lys yn y tir isel ffrwythlon ger Hafren, lle rhoddodd Caer-went ei henw i’r deyrnas.[[cite:cs-lloyd-gwent]] I’r gogledd a’r dwyrain, dros afon Mynwy, roedd Ergyng, a alwai’r Saeson yn Archenfield, rhwng Gwy, Worm a Mynwy. Roedd y saint Cymreig yn cael eu hanrhydeddu drwyddi draw: roedd gan Ddewi eglwys fawr yn Much Dewchurch, a chan Ddyfrig gyfres o eglwysi ar lannau Gwy.[[cite:r3a-lloyd1-erging]]",
        "Daeth y ddwy wlad ynghyd yn llinach brenhinoedd Gwent. Tua 630 daliai Meurig ap Tewdrig Glywysing a Gwent ill dwy.[[cite:b3a-lloyd-gwent]] Mae siarteri Llyfr Llandaf yn enwi ei wraig, Onbrawst, merch Gwrgan Fawr, brenin Ergyng, a’u mab, Athrwys.[[cite:g63-wcd-meurig,g63-wcd-gwrgan]] Yn ôl traddodiad Cymru, Athrwys ap Meurig, brenin Gwent ac Ergyng, oedd y Brenin Arthur.[[cite:holy-kingdom,lr3-ebk-athrwys]]",
        "Daeth yr eglwys yn gynnar i Drefynwy hefyd. Lle saif y Santes Fair heddiw roedd eglwys Sant Cadog yn yr wythfed ganrif, ac roedd map John Speed o 1610 yn dal i’w nodi fel Eglwys y Mynaich.[[cite:mm-ggat-hlca]] Cadwodd brenhinoedd y de eu gafael ar y wlad hon hyd at ddyfodiad y Normaniaid. Dengys Llyfr Llandaf Rydderch ab Iestyn, a enwir yn frenin, yn dyst i rodd o dir ger Llanfocha, ychydig filltiroedd o Drefynwy, a’i fab Gruffudd, brenin Morgannwg, yn rhoi tir arall ar lan Mynwy.[[cite:b3d-lloyd2-south]]",
        "## Castell William fitz Osbern",
        "Daeth y Normaniaid o fewn blwyddyn i’w concwest ar Loegr. Gwnaed William fitz Osbern, perthynas a chyfaill i Wilym Goncwerwr, yn iarll Henffordd yn gynnar yn 1067.[[cite:g11-dwb-fitzosbern]] Mewn pedair blynedd gwnaeth gymaint fel y gallai, meddai J. E. Lloyd, fod wedi ennill De Cymru ugain mlynedd ynghynt pe bai wedi byw’n hwy. Cododd gestyll cryfion yn Wigmore, Clifford, Ewias Harold, Trefynwy a Chas-gwent, pob un yn ganolfan anheddiad Normanaidd, ac o’i ganolfannau yn Nhrefynwy a Chas-gwent gwthiodd ymlaen hyd at afon Wysg.[[cite:cs-lloyd-375]]",
        "Roedd Trefynwy ymhlith y cyntaf un. Sefydlodd William fitz Osbern ef yn fuan wedi’r goncwest a chyn 1071, ar gopa’r bryn isel uwchben y ddwy afon, yn agos at Fforest y Ddena, a daliodd arglwyddi Normanaidd ef yn ben ar arglwyddiaeth annibynnol hyd 1267.[[cite:mm-ggat-hlca]] Roedd yr iarll yn ddigon doeth i adael i lawer o Gymry Gwent gadw eu tiroedd ar y telerau da a roesai’r Brenin Gruffudd ap Llywelyn iddynt, a chadwodd y maerion Cymreig eu swyddi.[[cite:g11-dwb-fitzosbern,cs-lloyd-375]]",
        "Ni chafodd weld llawer o’i waith. Gadawodd Loegr ddiwedd 1070 a’i ladd ger Cassel yn Fflandrys ar 20 Chwefror 1071. Cynllwyniodd ei fab Roger yn erbyn y brenin yn 1075, a’i gosbi â charchar am oes a cholli ei holl diroedd.[[cite:cs-lloyd-375]]",
        "## Wihenoc y Llydawr",
        "Wedi cwymp yr Iarll Roger rhoddodd y brenin Drefynwy yng ngofal Llydawr, Wihenoc.[[cite:mm-lloyd-wihenoc]] Gwnaeth rywbeth a nododd y dref am byth. Rhoddodd yr eglwys yn Nhrefynwy, gyda llawer o dir, i abaty mawr Sant Fflorens yn Saumur ar afon Loire, ac yna dangosodd mor ddifrifol oedd drwy ymwrthod â’i arglwyddiaeth a mynd yn fynach i Sant Fflorens ei hun.[[cite:mm-lloyd-wihenoc]] Felly y dechreuodd Priordy Trefynwy, tŷ o fynaich Benedictaidd, ac ymddengys i hen eglwys Sant Cadog ddod yn rhan ohono o tua 1075.[[cite:mm-ggat-hlca,mm-coxe-town]]",
        "Trosglwyddodd Wihenoc ei le i fab ei frawd, William fab Baderon, a ddaeth arglwyddi diweddarach Trefynwy ohono.[[cite:mm-lloyd-wihenoc]] Yn 1086 mae Llyfr Domesday yn cofnodi pedwar aradr o dir y brenin ei hun yng nghastell Trefynwy dan ofal William, ac erbyn hynny roedd tref yn ffynnu ar hyd Stryd Mynwy islaw’r castell.[[cite:mm-coxe-castle,mm-ggat-hlca]] Dilynwyd William gan ei fab Baderon tua 1125, a chymerodd ei etifeddion yr enw ‘de Monmouth’ o’r castell.[[cite:mm-lloyd-wihenoc,mm-coxe-castle]]",
        "Parhaodd y priordy hyd y Diddymiad, pan brisiwyd ef ychydig dros £56 y flwyddyn, a chafodd ei brior olaf, Richard Taltbush, bensiwn.[[cite:mm-coxe-town]] Pan ddaeth Coxe, roedd tŵr a rhan isaf meindwr y Santes Fair, eglwys y plwyf, yn dal yn hen eglwys y priordy.[[cite:mm-coxe-town]]",
        "## Sieffre o Fynwy",
        "Rhoddodd tref y priordy un o’i hawduron enwocaf i’r byd. Ganed Sieffre o Fynwy rhwng 1090 a 1100 a’i fagu yn Nhrefynwy.[[cite:g07-dwb-geoffrey]] Yn ei ddydd ei hun fe’i gelwid yn aml yn Sieffre Arthur, Gaufridus Artur, a defnyddiai’r enw hwnnw cyn dod yn enwog. Tybiai J. E. Lloyd mai Arthur oedd enw ei dad, a bod Sieffre yn fab, yn ôl pob tebyg, i un o’r Llydawyr a ddilynodd Wihenoc i Drefynwy.[[cite:mm-lloyd-geoffrey]] Byddai hynny, meddai Lloyd, yn egluro ei gariad dwfn at hanes hen frenhinoedd y Brythoniaid, a pham y mae Brythoniaid yr ynys yn ei lyfr mor aml yn troi am gymorth at Frythoniaid Llydaw.[[cite:mm-lloyd-geoffrey]]",
        "Ymddangosodd ei Hanes Brenhinoedd Prydain ar ddechrau 1136. Mae’n adrodd hanes y Brythoniaid o ddyfodiad Brutus hyd at ddyfodiad y Saeson, ac enwodd Sieffre ‘lyfr hynafol iawn’ yn yr iaith Frythoneg, a roddodd Walter, archddiacon Rhydychen, iddo, yn brif ffynhonnell.[[cite:g07-dwb-geoffrey]] Daeth yn boblogaidd ar unwaith, ac mae tua dau gant o gopïau llawysgrif wedi goroesi.[[cite:g07-dwb-geoffrey]] Galwodd Lloyd ef yn wir ffynnon a tharddiad enwogrwydd y Brenin Arthur ar draws Ewrop, ac o’i dudalennau, drwy Holinshed a Spenser, y daeth Brenin Llŷr Shakespeare.[[cite:mm-lloyd-geoffrey,mm-coxe-town]]",
        "Fe’i gwnaed yn esgob Llanelwy, ei ordeinio’n offeiriad yn San Steffan ar 11 Chwefror 1152 a’i gysegru yn Lambeth ar 24 Chwefror, ac mae’r croniclau Cymraeg yn rhoi ei farw yn 1155.[[cite:g04-dwb-geoffrey]] Yn Nhrefynwy ni phylodd y cof amdano. Yn nyddiau Coxe roedd traddodiad y dref yn dal i ddangos ystafell fach yn yr hen briordy, ag olion ffenestri a nenfwd gwych, fel llyfrgell Sieffre o Fynwy.[[cite:mm-coxe-town]]",
        "-> person-geoffrey-of-monmouth.html | Sieffre o Fynwy",
        "## Rhyfel 1233",
        "Ganrif yn ddiweddarach roedd Trefynwy yng nghanol rhyfel lle ymladdodd y Cymry ochr yn ochr ag un o ieirll mawr y Mers. Yn 1233 gyrrwyd Richard Marshal, Iarll Penfro, ‘marchog dewr ac uchelfrydig’, i wrthryfel gan y blaid estron o gwmpas y Brenin Harri III ifanc, a’r hydref hwnnw cymerodd Llywelyn ab Iorwerth, Llywelyn Fawr, ei ochr.[[cite:b3g-lloyd-1233]] Mae’r Brut yn adrodd beth a ddilynodd:",
        "> Ac yna y kytaruolles y iarll a Llywelyn uab Iorwoerth ac a thywyssogyon Kymry. Ac yny lle kynullaw diruawr lu a oruc ef ac Owein ab Gruffud ap yr arglwyd Rys, a chyrchu am ben Aber Mynyw a wnaethant a’e losgi a gwneuthur aerua o wyr y brenhin a oedynt yno yn kadw. | Brut y Tywysogion, Llyfr Coch Hergest, y flwyddyn 1233",
        "Daliai’r castell dros y brenin o hyd. Mae Roger o Wendover yn adrodd sut, ar ŵyl Catrin, 25 Tachwedd, y marchogodd yr iarll o gwmpas y muriau gyda dim ond cant o farchogion i weld yr amddiffynfeydd, a daeth capten y castell, Baldwin de Guisnes, allan yn ei erbyn gyda mil o wŷr.[[cite:mm-wend-1233]] Ni fynnai’r iarll ffoi, oherwydd ni throesai ei gefn ar elyn erioed. Ymladdodd â deuddeg ar unwaith, collodd ei farch, tynnodd farchog o’r cyfrwy a marchogaeth ymlaen, ac roedd yn cael ei lusgo ymaith gerfydd y ffrwyn pan saethodd un o’i fwasaethwyr ei hun Baldwin drwy ei arfwisg.[[cite:mm-wend-1233]] Yna daeth byddin yr iarll, torrodd gwŷr y brenin, a boddodd llawer yn yr afon lle roedd pont ger y castell wedi torri.[[cite:mm-wend-1233]]",
        "Drannoeth y Nadolig daeth John o Drefynwy, arglwydd y dref, allan i synnu’r iarll, a daliodd yr iarll ef mewn cynllwyn mewn coedwig, gyda thwrw cyrn ac utgyrn, a’i yrru ar ffo.[[cite:mm-wend-1233,b3g-lloyd-1233]] Ym mis Ionawr 1234 llosgodd yr iarll a Llywelyn gyda’i gilydd eu ffordd hyd at furiau Amwythig.[[cite:mm-wend-1233]]",
        "-> battle-grosmont.html | Rhyfel 1233: y Grysmwnt a Threfynwy",
        "## Tŷ Lancaster",
        "Ni pharhaodd llinach arglwyddi Trefynwy. Yn rhyfeloedd cartref teyrnasiad hir Harri III cipiwyd y castell a’i ailgipio, a rhoddodd John o Drefynwy, nad oedd ganddo fab, y castell a’r anrhydedd i fab y brenin, yr Arglwydd Edward.[[cite:mm-coxe-castle]] Yn 1265 cipiodd Simon de Montfort, a Llywelyn ap Gruffudd yn gynghreiriad iddo, Drefynwy, Brynbuga a Chasnewydd, a gollwng Llywelyn yn rhydd ar wastadeddau Gwent.[[cite:mm-lloyd-1265]] Ysgrifennodd yr hynafiaethydd Tuduraidd William Lambarde i Simon gipio’r castell a’i fwrw i’r llawr.[[cite:mm-coxe-castle]]",
        "Yn 1267, blwyddyn Cytundeb Trefaldwyn a gydnabu Lywelyn yn Dywysog Cymru, rhoddodd Harri III Drefynwy, gyda Thri Chastell y Grysmwnt, Ynysgynwraidd a’r Castell Gwyn, i’w fab iau Edmwnd Crouchback, Iarll Lancaster.[[cite:mm-ggat-hlca,mm-coxe-castle,g05-lloyd-1267]] O hynny ymlaen castell i dŷ Lancaster ydoedd. Ychwanegwyd ei Neuadd Fawr tua’r adeg hon, yng nghanol y drydedd ganrif ar ddeg, efallai yn 1270.[[cite:mm-cadw-lb2216]]",
        "Dan Lancaster tyfodd y dref yn gryf. Ar ddiwedd y drydedd ganrif ar ddeg rhoddwyd pont garreg a phorthdy yn lle’r hen bont bren dros Fynwy, yn rhan o gryfhau amddiffynfeydd y dref tua 1297 i 1315, pan gododd y bwrdeisiaid furiau’r dref hefyd. Dyma’r unig borth pont o’i fath sydd ar ôl ym Mhrydain bellach.[[cite:g09-cadw-monnow,t3c-cadw-monnowbridge]]",
        "Erbyn canol y bedwaredd ganrif ar ddeg roedd y castell yn eiddo i Harri o’r Grysmwnt, Dug cyntaf Lancaster, a ail-luniodd y Tŵr Mawr â ffenestri mawr addurnedig y gellir gweld eu hamlinell o hyd yn y mur dwyreiniol.[[cite:mm-cadw-visit]] Aeth gyda’i ferch Blanche i’w gŵr, John o Gaunt, a’i ehangodd a’i wella, a daeth yn hoff gartref i John ac i’w fab Harri Bolingbroke.[[cite:mm-coxe-castle,mm-cadw-lb2216]]",
        "## Harri o Fynwy",
        "Ar 16 Medi 1386 ganed mab yn y tŵr i Harri Bolingbroke a’i wraig, Mary de Bohun: y Brenin Harri V a fyddai.[[cite:g09-cadw-monmouthcastle,mm-coxe-castle]] Tua 1800 dangoswyd yr union ystafell i Coxe, llawr uchaf wyth troedfedd a deugain a deg o hyd a phedair ar hugain o led, gyda muriau deg troedfedd o drwch a ffenestri Gothig addurnedig, a thrawstiau ei llawr yn dal i ymwthio o’r muriau.[[cite:mm-coxe-castle]] Harri o Fynwy oedd enw’r bachgen ar hyd ei oes.[[cite:mm-coxe-castle]]",
        "Ni aned ef i fod yn frenin, ond bu sôn am fawredd yn gynnar. Roedd y Brenin Richard II, ei berthynas, yn hoff o’r bachgen, a dywedodd wrtho ei fod yn credu mai ef oedd i gyflawni proffwydoliaeth Myrddin, y genid tywysog yng Nghymru y byddai ei glod un dydd yn atseinio drwy’r byd; roedd y croniclwyr yn cyfrif Trefynwy yn rhan o Gymru.[[cite:mm-wylie1-merlin]] Tyfodd yn fachgen dawnus. Marchogai, nofiai a helai erbyn ei fod yn ddeg oed, a charai gerddoriaeth ac ysgrifennai gerddoriaeth eglwysig dan yr enw Roy Henry.[[cite:g46-bbc-harri5,mm-coxe-castle]]",
        "Pan gipiodd ei dad yr orsedd yn 1399 gwnaed Harri, yn ddeuddeg oed, yn Dywysog Cymru.[[cite:g46-bbc-harri5]] Ni threuliwyd ei ieuenctid, meddai A. G. Bradley, yn segura yn Llundain ond ar y ffin â Chymru, yng nghanol twrw arfau: aeth ei holl ddyddiau cynnar ar frwydr hir ag Owain Glyndŵr am deyrngarwch pobl Cymru, a hawliai’r ddau ohonynt.[[cite:mm-brad-henry]] Yn Amwythig yn 1403, cyn ei fod yn un ar bymtheg, fe’i clwyfwyd yn ei wyneb gan saeth ac ni fynnai adael y maes.[[cite:mm-coxe-castle]]",
        "Yn frenin, aeth â’i fyddin i Ffrainc yn 1415, ac aeth gwŷr Cymru gydag ef. Recriwtiwyd llawer o yswain Cymreig a rhyw 500 o saethwyr bwa hir o Dde Cymru, ag enwau Cymraeg dilys, ar gyfer yr ymgyrch, ac yn Agincourt ar 25 Hydref syrthiodd Dafydd Gam o Aberhonddu.[[cite:mm-wylie1-wales,bt3-gam-dwb]] Yn nrama Shakespeare mae’r brenin, wrth sôn am ei eni yn Nhrefynwy, yn dweud wrth y capten Cymreig Fluellen, ‘Cymro wyf, wyddoch chi, fy nghydwladwr da.’[[cite:bt3-henryv]] Mae Fluellen yn sôn hefyd am y cennin a wisgai’r Cymry yn eu capiau Mynwy, ac roedd y capiau’n bod: wedi’u gweu yn y dref, roedd bri mawr arnynt yn nyddiau Harri a bu milwyr yn eu gwisgo am hir.[[cite:mm-coxe-town]]",
        "Yn 1792 gosododd y dref gerflun o Harri, gan y cerflunydd Charles Peart, mewn cilfach ar flaen Neuadd y Sir o 1724 yn Sgwâr Agincourt.[[cite:g09-cadw-shirehall-mon]]",
        "-> battle-agincourt.html | Agincourt, 1415: Harri o Fynwy a saethwyr bwa hir Cymru",
        "-> person-henry-v.html | Harri V, Harri o Fynwy",
        "## Owain Glyndŵr yng Ngwent",
        "Daeth rhyfel Owain Glyndŵr at garreg drws Trefynwy. Yn 1404, wedi brwydr galed ag Iarll Warwick ar Fynydd Cwm-du, dilynodd Owain yr iarll yn ôl i ffin Swydd Henffordd a’i drechu’n llwyr mewn brwydr yng Nghraig y Dorth, ar y ffordd rhwng Cas-gwent a Threfynwy ger comin Trelog.[[cite:g75-bradley-cwmdu]]",
        "Ar 11 Mawrth 1405 llosgodd gwŷr Morgannwg, Brynbuga, Gwent Is Coed a Gwent Uwch Coed, wyth mil yn ôl eu cyfrif eu hunain, ran o’r Grysmwnt, tref ‘o fewn eich arglwyddiaeth o Drefynwy’, fel yr ysgrifennodd y Tywysog Harri at ei dad.[[cite:b3h-brad-grosmont,bt-wylie2-usk]] Ym mis Mai ymosododd Gruffudd, mab Owain, ar gastell Brynbuga a’i ddal ym Mhwll Melyn.[[cite:bt-pwll-usk]] Yr haf hwnnw ymdeithiodd y fyddin Ffrengig a Chymreig tua’r dwyrain drwy Gymru, ac aflonyddodd y tywysog ar ymdaith y Cymry drwy Drefynwy.[[cite:mm-brad-1405]]",
        "Gadawodd y rhyfel ei ôl ar y dref, a ddioddefodd yn y bedwaredd a’r bymthegfed ganrif gan bla a chan y gwrthryfel, nes i Harri VI ei gwneud yn fwrdeistref yn 1447.[[cite:mm-ggat-hlca]] Ar ddechrau ei deyrnasiad roedd Harri V yn dal i dalu garsiwn o ddeg gŵr arfog ac ugain saethwr bwa hir ‘yn Nhrefynwy yng Nghymru’.[[cite:mm-wylie1-wales]] Ac nid oedd Owain byth ymhell. I fyny afon Mynwy yn Llan-gain (Kentchurch) roedd ei ferch Alis yn byw gyda’i gŵr, John Scudamore, ac mae’r teulu’n dal i gadw tŵr yno fel llety Owain yn ei flynyddoedd olaf.[[cite:cc-bradley-alice]] Cyn hwylio i Ffrainc anfonodd Harri Gilbert Talbot i gynnig pardwn i Owain pe bai’n gofyn amdano. Nid oes cofnod iddo erioed wneud.[[cite:mm-wylie1-wales]]",
        "-> battle-craig-y-dorth.html | Craig y Dorth, 1404",
        "## Herbertiaid a Thuduriaid",
        "Yn Rhyfeloedd y Rhosynnau aeth y castell am gyfnod i ddwylo Cymreig. Ym mhumed flwyddyn ei deyrnasiad rhoddodd Edward IV ef i William Herbert, yr Arglwydd Herbert, Iarll Penfro wedyn, mab Syr Wiliam ap Thomas o Raglan a Gwladus, merch Dafydd Gam, er iddo ddychwelyd ymhen amser i ddugiaeth Lancaster.[[cite:mm-coxe-castle,g20-dwb-herbert]] Pan adferwyd Harri VI yn 1470 daeth Siasbar Tudur yn syth yn ôl i Gymru. Roedd yn Nhrefynwy ar 16 Rhagfyr, ar ei ffordd tua’r gorllewin i Benfro ac at ei nai, Harri Tudur ifanc.[[cite:g20-evans-1470]] Dan Ddeddf Uno 1535 daeth Trefynwy’n dref sirol sir newydd Fynwy.[[cite:g09-ggat-wye011]]",
        "## Tŷ Mawr y Castell",
        "Rhyfel olaf y castell oedd y Rhyfel Cartref. Fe’i daliwyd bob yn ail dros y brenin a thros y Senedd, a syrthiodd i’r Senedd am byth yn 1645. Pan ddaeth Oliver Cromwell yn 1646 gorchmynnodd ei ddifetha.[[cite:b3i-ggat-monmouth]] Tynnwyd y tŵr crwn mawr a ddarluniodd John Speed i lawr yn 1647.[[cite:mm-cadw-lb2216]]",
        "O’i gerrig cododd tŷ newydd. Yn 1673 cododd Henry Somerset, Dug cyntaf Beaufort yn ddiweddarach a Llywydd Cyngor Cymru a’r Gororau ar y pryd, Dŷ Mawr y Castell ar safle’r tŵr crwn: tŷ hardd, cymesur ei wyneb, o dywodfaen coch, a’r dyddiad 1673 uwch ei ddrws.[[cite:mm-cadw-gch]] Bu barnwyr y brawdlys yn eistedd ers tro yn Neuadd Fawr y castell. Tua 1700 symudasant i’r tŷ newydd, ac yn 1724 symudasant eto, i Neuadd newydd y Sir yn Sgwâr Agincourt.[[cite:mm-cadw-gch,mm-cadw-lb2216]]",
        "Nid anghofiodd teulu Beaufort fan geni pwy oedd hwn. Trefnodd yr hen ddug i’w wyres, Ardalyddes Caerwrangon, eni ei phlentyn cyntaf yn y tŷ, ‘ger y llecyn o dir a’r gofod o awyr lle ganed ein harwr mawr Harri V’.[[cite:mm-coxe-castle]] Pan ddaeth Coxe yn 1798 roedd y tŷ’n ysgol i ferched ifanc, dan ofal Mrs Elizabeth Tudor.[[cite:mm-cadw-gch]]",
        "## Peirianwyr Brenhinol Brenhinol Sir Fynwy",
        "Yn 1852 daeth Tŷ Mawr y Castell yn bencadlys Milisia Sir Fynwy, ac ychwanegwyd adenydd yn 1863.[[cite:mm-cadw-gch]] O 1875 bu’n bencadlys Peirianwyr Brenhinol Brenhinol Sir Fynwy (Milisia), a phan werthodd teulu Beaufort eu tiroedd yn Nhrefynwy yn 1901 aeth y tŷ i’r wladwriaeth.[[cite:mm-ggat-hlca,mm-cadw-gch]]",
        "Mae’r gatrawd yn olrhain ei dechreuad i 1539. Hi yw’r uned hynaf o filwyr wrth gefn ym Myddin Prydain, a’r unig gatrawd heddiw sydd wedi goroesi o gyfnod y Rhyfel Cartref.[[cite:mm-ggat-hlca,mm-cadw-gch]] Mae ei hamgueddfa gatrodol, a agorwyd yn 1989 yn adain chwith y tŷ, yn adrodd hanes milwrol Trefynwy.[[cite:mm-cadw-gch,mm-ggat-hlca]]",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am Gastell Trefynwy, ac mae mynediad am ddim. Mae ar agor drwy’r flwyddyn yn ystod oriau rhesymol o olau dydd, ychydig gamau o’r brif stryd, a’r maes parcio agosaf yn Stryd Glyndŵr.[[cite:mm-cadw-visit]] Mae mwy ar ôl nag a dybiech ar yr olwg gyntaf: y Tŵr Mawr, gyda bwtresi am dair o’i gorneli a’i ffenestri o’r bedwaredd ganrif ar ddeg, a muriau gogleddol a gorllewinol y Neuadd Fawr, a dwy ffenestr fawr yn yr uchaf.[[cite:mm-cadw-lb2216]]",
        "Saif Tŷ Mawr y Castell wrth ymyl yr adfail, ac i lawr y bryn mae’r dref yn cadw gweddill yr hanes: Neuadd y Sir a cherflun Harri, y Santes Fair ar safle’r priordy, a’r porth ar Bont Mynwy. Mae’r pedwar, gyda’r castell ei hun, ar radd I.[[cite:mm-ggat-hlca,g09-cadw-shirehall-mon,g09-cadw-monnow]]",
        "## Rhagor am Gastell Trefynwy",
        "-> battle-grosmont.html | Rhyfel 1233: y Grysmwnt a Threfynwy",
        "-> battle-agincourt.html | Agincourt, 1415",
        "-> person-henry-v.html | Harri V, Harri o Fynwy",
        "-> person-geoffrey-of-monmouth.html | Sieffre o Fynwy",
        "-> town-monmouth.html | Tref Trefynwy",
    ],
)
