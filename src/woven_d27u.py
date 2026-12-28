"""Woven 10-minute pages, batch d27u (27 December 2026): the person pages Owen Tudor (Owain Tudur), W. H. Davies,
Sir Pryce Pryce-Jones, Llywelyn Siôn and John Elias, each rewoven as one story in date order.
Sources read for the new text: H. T. Evans, Wales and the Wars of the Roses (Cambridge, 1915; Internet Archive),
chapters I, II, IV and VI; Dictionary of Welsh Biography: Owain Tudor, Edmund Tudor, Jasper Tudor, Henry VII,
W. H. Davies, Pryce Pryce-Jones, Llywelyn Siôn, Edward Dafydd, John Elias, Evan Richardson, John Jones of Tal-y-sarn,
William Roos; W. H. Davies, The Autobiography of a Super-Tramp, with Bernard Shaw's preface (1908; Standard Ebooks);
Cadw full reports 8109 (Royal Welsh Warehouse), 8111 (Agriculture House), 11246 (St David's, Laleston) and 5751
(Moriah chapel, Llangefni); Newtown Textile Museum, The Euklisia Rug; BBC News, 25 December 2020.
Old cite keys are reused with the facts they hold. Built from (English, Cymraeg) pairs, line for line.
Two pictures for Owen Tudor and W. H. Davies and one for Pryce Pryce-Jones are in FIGS below (all already in
src/photo_files.json and credited elsewhere in src); they need the usual hook after the weave in src/person_long.py:
    import woven_d27u as _wd27u
    for _k in ("owain-tudur", "w-h-davies", "pryce-pryce-jones"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_wd27u.FIGS)
"""


def _c(key, short, t, by, note, url):
    return key, dict(short=short, t=t, by=by, note=note, url=url, lang="en")


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")

CITES = dict([
    _c("d27u7-cadw-moriah", ("Cadw", "Cadw"), "Moriah Calvinistic Methodist Chapel, Llangefni (listed building 5751, Grade II*)", _CADW,
       ("Built in 1897 at a cost of £5,500, a reworking by Richard Thomas of Menai Bridge of a design by O. M. Roberts of Porthmadog; erected as a memorial chapel to John Elias; an imposing two-storey Classical chapel on Glanhwfa Road, north of the Shire Hall, with a five-bay pedimented front and a schoolroom over the manse behind.",
        "Codwyd yn 1897 am £5,500, fersiwn gan Richard Thomas o Borthaethwy o gynllun gan O. M. Roberts o Borthmadog; capel coffa i John Elias; capel Clasurol deulawr mawreddog ar Ffordd Glanhwfa, i’r gogledd o Neuadd y Sir, â thalcen pum bae a phediment, ac ysgoldy uwchben y tŷ capel y tu ôl."),
       "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5751"),
    _c("d27u7-dwb-richardson", ("DWB", "Y Bywgraffiadur"), "RICHARDSON, EVAN (1759 – 1824), Calvinistic Methodist minister, and schoolmaster",
       ("Robert Thomas Jenkins, Dictionary of Welsh Biography, National Library of Wales", "Robert Thomas Jenkins, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born 1759 at Bryngwyn-bach, Llanfihangel-genau’r-glyn; began preaching in 1781; opened a school at Brynengan in 1782, moved it to Pwllheli, Llangybi and in 1787 to Caernarfon; the school was a place of education for young Calvinistic Methodist exhorters, and its two most famous pupils in its Caernarfon days were John Elias and Sir Hugh Owen; he gave it up in 1817.",
        "Ganed 1759 ym Mryngwyn-bach, Llanfihangel Genau’r Glyn; dechreuodd bregethu yn 1781; agorodd ysgol ym Mrynengan yn 1782, a’i symud i Bwllheli, Llangybi ac yn 1787 i Gaernarfon; bu’n ysgol i gynghorwyr ifanc y Methodistiaid Calfinaidd, a’i dau ddisgybl enwocaf yng Nghaernarfon oedd John Elias a Syr Hugh Owen; rhoddodd hi heibio yn 1817."),
       "https://biography.wales/article/s-RICH-EVA-1759"),
    _c("d27u7-cadw-laleston", ("Cadw", "Cadw"), "Church of St David, Laleston (listed building 11246, Grade I)", _CADW,
       ("Nave and chancel late 13th–14th century, tower and south porch late medieval, restored by Prichard in 1871; successor to the earlier church of St Cewydd at Llangewydd to the north, now ruined; in 1180 William, Earl of Gloucester, granted the land to William Lageles.",
        "Corff a changell o ddiwedd y 13eg–14eg ganrif, tŵr a chyntedd deheuol o ddiwedd yr Oesoedd Canol, adferwyd gan Prichard yn 1871; olynydd i hen eglwys Cewydd yn Llangewydd i’r gogledd, sydd bellach yn adfail; yn 1180 rhoddodd William, Iarll Caerloyw, y tir i William Lageles."),
       "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11246"),
    _c("d27u7-dwb-edwdafydd", ("DWB", "Y Bywgraffiadur"), "DAFYDD, EDWARD (c. 1600 – 1678?), bard, of Margam, Glamorganshire",
       ("Griffith John Williams, Dictionary of Welsh Biography, National Library of Wales", "Griffith John Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born about 1600; a cywydd of his of 1623 survives; Iolo Morganwg said his bardic teacher was Llywelyn Siôn, of the neighbouring parish of Laleston; the most prominent of the Glamorgan bards of the 17th century, and the last of them to be a professional bard; he sang awdlau and cywyddau to the landed gentry of Glamorgan, and his poems show that he had inherited the traditional lore of the bards.",
        "Ganed tua 1600; mae cywydd o’i eiddo o 1623 wedi goroesi; dywedodd Iolo Morganwg mai Llywelyn Siôn, o blwyf cyfagos Trelales, oedd ei athro barddol; amlycaf o feirdd Morgannwg yn yr 17eg ganrif, a’r olaf ohonynt i fod yn fardd wrth ei grefft; canodd awdlau a chywyddau i uchelwyr Morgannwg, ac mae ei gerddi’n dangos iddo etifeddu hen ddysg y beirdd."),
       "https://biography.wales/article/s-DAFY-EDW-1600"),
    _c("d27u7-ntm-euklisia", ("Newtown Textile Museum", "Amgueddfa Tecstilau’r Drenewydd"), "The Euklisia Rug",
       ("Newtown Textile Museum", "Amgueddfa Tecstilau’r Drenewydd"),
       ("Patented by Pryce Jones in 1876, with a sewn-in rubber-lined pillow that was blown up and fasteners to hold it together; a contract for 60,000 rugs for the Russian army was cancelled in 1877 after the siege of Pleven, leaving a surplus of 17,000, sold at home and abroad, with records of its use in the Congo and the Australian outback; shown at the Paris Exhibition of 1878, where the Prince of Wales watched Pryce Jones lie on the floor wrapped in it; a replica made by Jane Beck of Tregaron from the patent is in the museum.",
        "Patentwyd gan Pryce Jones yn 1876, â gobennydd wedi’i leinio â rwber a chwythid i fyny wedi’i wnïo ynddo, a chlymau i’w ddal ynghyd; canslwyd cytundeb am 60,000 o rygiau i fyddin Rwsia yn 1877 ar ôl gwarchae Pleven, gan adael 17,000 dros ben, a werthwyd gartref a thramor, ac mae cofnod o’u defnyddio yn y Congo ac yng nghefn gwlad Awstralia; fe’i dangoswyd yn Arddangosfa Paris 1878, lle gwyliodd Tywysog Cymru Pryce Jones yn gorwedd ar y llawr wedi’i lapio ynddo; mae copi a wnaed gan Jane Beck o Dregaron o’r patent yn yr amgueddfa."),
       "https://newtowntextilemuseum.co.uk/ws/media-library/e10effd1f4828ee401c3cec2e6d67c46/euklisia-rug.pdf"),
])

_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
FIGS = {
    "d27u-hereford-cross": ("Site of the execution of Owen Tudor - geograph.org.uk - 6638150.jpg", "Philip Halling", *_SA2,
                            "High Town, Hereford, where Owen Tudor was put to death in February 1461",
                            "High Town, Henffordd, lle rhoddwyd Owain Tudur i farwolaeth ym mis Chwefror 1461", 1024, 768),
    "d27u-newport-castle": ("The remains of Newport Castle beside the River Usk - geograph.org.uk - 4490631.jpg", "Rod Allday", *_SA2,
                            "Newport Castle beside the River Usk, in the town where W. H. Davies was born in 1871",
                            "Castell Casnewydd ar lan afon Wysg, yn y dref lle ganed W. H. Davies yn 1871", 640, 480),
    "d27u-edward-thomas": ("Edward Thomas.jpg", "Unknown photographer (Hutton/Stringer Archive), c. 1905", *_PD,
                           "The poet Edward Thomas, about 1905, the friend who found W. H. Davies a cottage in Kent",
                           "Y bardd Edward Thomas, tua 1905, y cyfaill a gafodd fwthyn yng Nghaint i W. H. Davies", 371, 480),
    "d27u-newtown": ("Newtown, Wales.jpg", "artq55", *_SA2,
                     "The heart of Newtown, Y Drenewydd, the flannel town of Pryce Pryce-Jones",
                     "Calon y Drenewydd, tref wlanen Pryce Pryce-Jones", 1024, 682),
}


WOVEN = {}

WOVEN["person:owain-tudur"] = dict(
    en=['Owain ap Maredudd ap Tudur, the Welshman of Penmynydd in Môn who married the widowed queen of England, is the man '
 'from whom the Tudor kings took their name. His grandson Henry Tudor won the crown at Bosworth in 1485, and the '
 'line of Ednyfed Fychan, steward of Llywelyn the Great, sat on the throne of England for more than a '
 'century.[[cite:pg-otudur-dwb,g20-bbc-royaldynasty,pt-harri-dwb,pm-ednyfed-dwb]]',
 '|| Born | About 1400',
 '|| Family | The Tudors of Penmynydd, Anglesey',
 '|| Father | Maredudd ap Tudur',
 '|| Wife | Queen Catherine of Valois, widow of Henry V',
 '|| Sons | Edmund, father of Henry VII, and Jasper, earl of Pembroke',
 '|| Died | 2 February 1461, at Hereford',
 '## The Tudors of Môn',
 'Owain came of an old and powerful family. His forefathers had served the princes of Gwynedd as stewards, and his '
 'grandfather Tudur ap Goronwy had married the sister of Helen, the mother of Owain Glyndŵr, who came of the royal '
 'line of Deheubarth. Owain’s father Maredudd and his uncles Rhys and Gwilym, the men who took Conwy Castle on Good '
 'Friday 1401, stood with Glyndŵr in his rising.[[cite:pm-ednyfed-dwb,g19-dwb-ednyfed,gl-owain-dwb,g46-usk-conwy]]',
 'The Tudor story that ended in triumph at Bosworth began on a hill in Anglesey. Samuel Lewis wrote in 1849 that the '
 'name Penmynydd, ‘the summit of the mountain’, came from the church’s place on a high hill, that the lordship had '
 'belonged to the forefathers of Owain ap Maredudd ap Tudur, and that Owain was born '
 'there.[[cite:g23-lewis-penmynydd]] The parish lay two miles east of Llangefni and six west of Beaumaris, on the '
 'old Holyhead road between the rivers Braint and Ceint.[[cite:f14b-lewis-penm]]',
 'From Goronwy, who died in 1382, the estate passed from father to son for seven generations, and another Owain, '
 'Goronwy’s grandson, was the first of that branch to take the surname Tudor. The senior line of the family stayed '
 'among the squires of Anglesey until the early eighteenth century.[[cite:g20-dwb-tudorpen]]',
 'The family church of the Tudors is St Gredifael’s, on the hill. Its chancel and nave were built about 1400, and '
 'the north chapel, the Tudor Chapel, was added early in the fifteenth century. In it lies a fine alabaster tomb of '
 'the late fourteenth century, with the figures of Gronw Fychan and his wife, thought to have come from the friary '
 'church at Llanfaes after the dissolution.[[cite:g23-cadw-penmynydd-church]]',
 'Lewis described the knight in armour and his lady, with angels at their heads and lions at their feet, and noted '
 'that Queen Victoria gave £50 for the Tudor chapel.[[cite:f14b-lewis-penm]] Gronw was the uncle of Owain Tudur, and '
 'so a great-great-uncle of Henry VII.[[cite:g80-bbc-gredifael,g20-dwb-tudorpen]] The chapel window opening dates from the '
 'early fifteenth century. Its later stained glass, remade around 2007, shows a Tudor rose with a motto that plays on the family name: ‘Undeb fel rhosyn yw ar lan '
 'afonydd ac fel tŷ dur ar ben y mynydd’, union is like a rose on a river bank and like a house of steel on a '
 'mountain top.[[cite:g23-cadw-penmynydd-church]]',
 'The Tudors of Penmynydd were patrons of the greatest poets of Wales. Iolo Goch sang an elegy on Tudur Fychan, who '
 'died in 1367, and another on Tudur’s sons Ednyfed and Gronwy.[[cite:fin2-dwb-iologoch]]',
 'Such was the house into which Owain was born, about the year 1400, as the old century turned and Glyndŵr’s rising '
 'began. H. T. Evans writes that his family traced its descent from Cadwaladr, the old king of the Britons, and the '
 'boy grew up among a people who still sang of that line.[[cite:g20-evans-1461]]',
 '## Into the King’s Household',
 'Little is known of Owain’s early years. As a young man he went into the household of Henry V, where his kinsman Maredudd, son of Owain Glyndŵr, was a courtier.[[cite:pg-otudur-dwb]]',
 'The records first find him in the retinue of Sir Walter Hungerford, late in the reign of Henry V. He soon left the '
 'fields of war for the court, and during the infancy of the new king, Henry VI, he was at Windsor, in close '
 'attendance upon Queen Catherine and her child. Evans describes him as tall and handsome, with an extraordinary '
 'charm of manner and a lofty sense of chivalry that stayed with him through all the dangers of his '
 'life.[[cite:g20-evans-1461]]',
 'The young queen had other suitors. Humphrey, Duke of Gloucester, stood against her marriage to Edmund Beaufort, '
 'and an act of parliament, made about 1427–8, declared that no one might marry a queen dowager without special '
 'leave. Catherine chose the Welshman all the same.[[cite:g20-evans-1461,pg-otudur-dwb]]',
 'After the death of Henry V, his widow Catherine of Valois, mother of the boy-king Henry VI, fell in love with her '
 'tall and handsome Welsh attendant. There is no record of the wedding, but all the evidence points to a secret '
 'marriage in 1429. Their children were Edmund, Jasper, Owen, who became a monk of Westminster, and two daughters, '
 'Margaret and Jacina.[[cite:pg-otudur-dwb,g20-bbc-royaldynasty]]',
 'Their sons were brought up in the royal circle. Jasper was born at Hatfield in Hertfordshire, and he and his elder '
 'brother Edmund were raised at the convent of Barking in Essex.[[cite:g20-dwb-jasper]] In 1432 a grant of franchise '
 'was made to Owen ap Meredith, the name by which the records knew him. It was a narrow grant, made under the harsh '
 'laws passed against the Welsh after Glyndŵr’s rising: he still could not be a citizen or a burgess, or hold a '
 'Crown office in any town, but he could bear arms, hold land and serve on a jury.[[cite:g20-evans-1461]]',
 '## Prison and Escape',
 'The quiet years ended with the queen’s death in January 1437. Soon afterwards Owain was summoned before the Privy '
 'Council. He was then at Daventry, and he would not come without a written promise that he might come and go '
 'freely; Gloucester gave his word, but Owain asked to have it in writing. He came up to London, took sanctuary at '
 'Westminster for some days, answered the council, and was allowed to go home to '
 'Wales.[[cite:g20-evans-1461,pg-otudur-dwb]]',
 'The promise was broken. He was arrested, taken to London and shut in Newgate, charged with marrying the queen '
 'dowager without the king’s consent. In February of the next year he and his servant broke out of Newgate ‘in the '
 'night at searching time’, with the help of his priest. Lord Beaumont took him again and was paid twenty marks for '
 'his trouble; the priest was found with £90, which went to the Exchequer. After a time in the keeping of the Duke '
 'of Suffolk at Wallingford, Owain was sent back to Newgate.[[cite:g20-evans-1461]]',
 'In those hard years Wales stood by him. Evans writes that Robin Ddu, the swarthy bard of Anglesey, met Owain when '
 'he withdrew to Wales after his escape from Newgate, and that the poet’s account of the love of Owain and Catherine '
 'is the earliest that survives, heard, as Evans judged, from Owain himself.[[cite:g20-evans-1461]]',
 '## The King’s Favour',
 'Those years of trouble lasted long. Besides Newgate, he was held for a time as a prisoner at Windsor Castle, and his children were taken from his care. But the young Henry VI, his '
 'stepson, pardoned him, and when the king came of age he restored Owain to favour, made him a royal pensioner and '
 'in time gave him offices of profit, among them, in 1460, important rights in the lordship of Denbigh. The king '
 'also made Owain’s sons Edmund and Jasper earls of Richmond and Pembroke, honouring them as his own '
 'half-brothers.[[cite:pg-otudur-dwb,g20-bbc-royaldynasty,g20-dwb-edmund,g20-dwb-jasper]]',
 'The rewards were real. Owain was given an annuity of a hundred pounds from manors in Kent and Surrey, and later '
 'the keeping of Moelwick and other parks in the lordship of Denbigh.[[cite:g20-evans-1461]] In 1452–3 Edmund was '
 'made Earl of Richmond and Jasper Earl of Pembroke, and the grants were confirmed in parliament on 6 March 1453, '
 'the king declaring that he gave them to his half-brothers of his own free will, and that they should take '
 'precedence over all other earls.[[cite:g20-dwb-edmund,g20-evans-1461]]',
 'In 1455 Edmund married Lady Margaret Beaufort, daughter of John Beaufort, Duke of Somerset, and in 1456 he came to '
 'Pembroke to win south Wales for the king. He died at Carmarthen on 3 November 1456 and was buried with the Grey '
 'Friars there; at the Dissolution his remains were carried to St Davids Cathedral. Lewys Glyn Cothi and Dafydd '
 'Nanmor sang elegies on him. His son, Owain’s grandson Henry, was born after his death, in Pembroke Castle, on 28 '
 'January 1457.[[cite:g20-dwb-edmund,pt-harri-dwb,g20-evans-1461]]',
 '!! place-penfro',
 'Jasper took up his brother’s task. He made his home at Pembroke, built a strong base for the house of Lancaster in '
 'south-west Wales and watched over the boy Henry. When war broke out he besieged and took Denbigh in 1460, then '
 'sailed to France to seek help.[[cite:g20-dwb-jasper,pt-harri-dwb]]',
 '## Mortimer’s Cross',
 'The winter of 1460–61 brought the war to the March. The Duke of York was killed at Wakefield on 30 December 1460, '
 'and the news reached his son Edward, Earl of March, a young man of nineteen, at Gloucester. He gathered a large '
 'army in the March and the border counties, where he had known every road since boyhood.[[cite:g20-evans-1461]]',
 'Against him came Jasper, back from France with help from abroad, and the Earl of Wiltshire, and with them old Owen '
 'Tudor himself. Most of their Welsh followers came from Pembrokeshire and Carmarthenshire: Sir Thomas Perrot of '
 'Haverfordwest, two sons of Gruffudd ap Nicholas, Owain and Thomas, Lewis ap Rhys of Carmarthen, Rheinallt Gwynedd '
 'of Harlech and Lewis Powys of Powys among them. The armies met on the Lugg, about six miles north-west of '
 'Leominster, on 2 February 1461, and that morning three suns were seen shining in the sky. The Yorkists had the '
 'greater numbers and won the day; Jasper escaped from the field in disguise.[[cite:g20-evans-1461,g20-dwb-jasper]]',
 'In the Wars of the Roses Owain stood loyally with the house of Lancaster. In February 1461 he was with his son '
 'Jasper’s army, and after the battle of Mortimer’s Cross he was taken and brought to Hereford to be put to death. '
 'He trusted to the last that he would be pardoned, and only when the collar of his red velvet doublet was ripped '
 'off did he understand. He said: “That head shall lie on the stock that was wont to lie on Queen Catherine’s lap”, '
 'and, giving his mind and heart to God, he went meekly to his '
 'death.[[cite:g20-evans-1461,g31-dwb-owaintudor,g46-dwb-jasper]]',
 '> That hede shalle ly on the stocke that wass wonte to ly on Quene Katheryns lappe. | Owain Tudur at Hereford, 2 '
 'February 1461',
 '!! d27u-hereford-cross',
 'It was a countryman of his own, Sir Roger Vaughan, who brought him to the place of execution in the market place '
 'of Hereford.[[cite:g20-evans-1461]]',
 'His head was set on the highest step of the market cross at Hereford, and a woman combed his hair, washed the '
 'blood from his face and set more than a hundred candles burning around him. He was buried in the chapel of the '
 'Grey Friars in Hereford. Twenty-four years later his grandson Henry, born at Pembroke and brought up in his early '
 'years by Jasper, landed in Wales and won the crown at Bosworth, and the Welsh felt that the old prophecies of the '
 'bards had come true.[[cite:g20-evans-1461,pt-harri-dwb]]',
 '## The Grandfather of a King',
 'After Owain’s death at Hereford, the poets turned their hopes to his sons. Robin Ddu, the Anglesey poet, in an ode '
 'to Owen Tudor soon after Mortimer’s Cross, looked to Jasper and foretold ‘the victory of the red dragon over the '
 'dishonoured white’: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’. The historian H. T. Evans saw in '
 'Henry Tudor the fulfilment of the old Welsh belief that a Welshman would one day sit on the throne of '
 'Britain.[[cite:f13a-evans-reddragon]] So the line of the hill above the Ceint, sung by the bards, came at last to '
 'the crown.',
 'The prophecy came true. After long years of exile in Brittany, Henry and Jasper landed at Milford Haven on 7 '
 'August 1485, and on 22 August Henry won the crown at Bosworth, where Richard III was killed. On 18 January 1486 he '
 'married Elizabeth of York, herself descended from Llywelyn ap Iorwerth. Through Owain, the Dictionary of Welsh '
 'Biography writes, Henry was descended from the old royal families of Wales, and the Welsh held that Wales had won '
 'back her ancient freedom, as the bards had foretold.[[cite:pt-harri-dwb]]',
 'Plas Penmynydd is known as the home of the Tudors. The house that stands today was built in 1576 for Richard Owen '
 'Tudor, and a stone set into its walls bears the date and his initials, 1576 R. O. T.; above the old north doorway '
 'is a stone carved with the Tudor arms. The estate was sold in 1722 to Lord Bulkeley of Baron '
 'Hill.[[cite:g20-cadw-plaspenmynydd]]',
 'In recent years its owner, Richard Cuthbertson, spent more than six years restoring the house and its outbuildings '
 'to their old state.[[cite:g20-bbc-plaspenmynydd]] Close by stand the almshouses of Penmynydd, built about 1620 '
 'under the will of Lewis Rogers, which have sheltered local people for four hundred years and keep their great '
 'stone chimneys, stone mullions and leaded windows.[[cite:g80-s4c-elusendai]]',
 'So the story of Owain Tudur runs from the hill of Penmynydd to the court of Windsor, through Newgate and the field '
 'of Mortimer’s Cross to the market place of Hereford, and on to Bosworth. The squire of Môn who won the heart of a '
 'queen and kept his faith to the end gave his name to the house that ruled for more than a century, and the church, '
 'the old house and the almshouses of Penmynydd still keep the memory of the Tudors in the place where the story '
 'began.'],
    cy=['Owain ap Maredudd ap Tudur, y Cymro o Benmynydd ym Môn a briododd frenhines weddw Lloegr, yw’r gŵr y cymerodd '
 'brenhinoedd y Tuduriaid eu henw oddi wrtho. Enillodd ei ŵyr Harri Tudur y goron ym Mosworth yn 1485, ac eisteddodd '
 'llinach Ednyfed Fychan, distain Llywelyn Fawr, ar orsedd Lloegr am fwy na '
 'chanrif.[[cite:pg-otudur-dwb,g20-bbc-royaldynasty,pt-harri-dwb,pm-ednyfed-dwb]]',
 '|| Ganed | Tua 1400',
 '|| Teulu | Tuduriaid Penmynydd, Môn',
 '|| Ei dad | Maredudd ap Tudur',
 '|| Ei wraig | Y Frenhines Catrin o Valois, gweddw Harri V',
 '|| Ei feibion | Edmwnd, tad Harri VII, a Siasbar, iarll Penfro',
 '|| Bu farw | 2 Chwefror 1461, yn Henffordd',
 '## Tuduriaid Môn',
 'Daeth Owain o hen deulu grymus. Bu ei hynafiaid yn ddistain i dywysogion Gwynedd, a phriododd ei daid Tudur ap '
 'Goronwy chwaer Helen, mam Owain Glyndŵr, a oedd o linach frenhinol y Deheubarth. Safodd Maredudd, tad Owain, a’i '
 'ewythrod Rhys a Gwilym, y gwŷr a gipiodd gastell Conwy ar Ddydd Gwener y Groglith 1401, gyda Glyndŵr yn ei '
 'wrthryfel.[[cite:pm-ednyfed-dwb,g19-dwb-ednyfed,gl-owain-dwb,g46-usk-conwy]]',
 'Dechreuodd stori’r Tuduriaid a ddaeth i ben mewn buddugoliaeth ym Mosworth ar fryn ym Môn. Ysgrifennodd Samuel '
 'Lewis yn 1849 fod yr enw Penmynydd, ‘copa’r mynydd’, yn dod o le’r eglwys ar fryn uchel, fod yr arglwyddiaeth wedi '
 'perthyn i hynafiaid Owain ap Maredudd ap Tudur, ac mai yno y ganed Owain.[[cite:g23-lewis-penmynydd]] Gorweddai’r '
 'plwyf ddwy filltir i’r dwyrain o Langefni a chwech i’r gorllewin o Fiwmares, ar yr hen ffordd i Gaergybi rhwng '
 'afonydd Braint a Cheint.[[cite:f14b-lewis-penm]]',
 'O Oronwy, a fu farw yn 1382, aeth yr ystad o dad i fab am saith cenhedlaeth, ac Owain arall, ŵyr Goronwy, oedd y '
 'cyntaf o’r gangen honno i gymryd y cyfenw Tudur. Arhosodd prif linach y teulu ymhlith sgweieriaid Môn tan '
 'ddechrau’r ddeunawfed ganrif.[[cite:g20-dwb-tudorpen]]',
 'Eglwys deulu’r Tuduriaid yw eglwys Sant Gredifael, ar y bryn. Codwyd ei changell a’i chorff tua 1400, ac '
 'ychwanegwyd y capel gogleddol, Capel y Tuduriaid, yn gynnar yn y bymthegfed ganrif. Ynddo gorwedd beddrod alabastr '
 'cain o ddiwedd y bedwaredd ganrif ar ddeg, gyda delwau Gronw Fychan a’i wraig, y credir iddo ddod o eglwys y '
 'brodyr yn Llan-faes ar ôl y diddymu.[[cite:g23-cadw-penmynydd-church]]',
 'Disgrifiodd Lewis y marchog mewn arfwisg a’i arglwyddes, gydag angylion wrth eu pennau a llewod wrth eu traed, a '
 'nododd i’r Frenhines Victoria roi £50 i gapel y Tuduriaid.[[cite:f14b-lewis-penm]] Roedd Gronw’n ewythr i Owain '
 'Tudur, ac felly’n hen hen ewythr i Harri VII.[[cite:g80-bbc-gredifael,g20-dwb-tudorpen]] Mae agoriad ffenestr y capel yn '
 'dyddio o ddechrau’r bymthegfed ganrif. Mae’r gwydr lliw diweddarach, a ailwnaed tua 2007, yn dangos rhosyn Tuduraidd gydag arwyddair sy’n chwarae ar enw’r teulu: ‘Undeb fel '
 'rhosyn yw ar lan afonydd ac fel tŷ dur ar ben y mynydd’.[[cite:g23-cadw-penmynydd-church]]',
 'Roedd Tuduriaid Penmynydd yn noddwyr i feirdd mwyaf Cymru. Canodd Iolo Goch farwnad i Dudur Fychan, a fu farw yn '
 '1367, ac un arall i feibion Tudur, Ednyfed a Gronwy.[[cite:fin2-dwb-iologoch]]',
 'Dyna’r tŷ y ganed Owain iddo, tua’r flwyddyn 1400, wrth i’r hen ganrif droi ac i wrthryfel Glyndŵr gychwyn. Mae H. '
 'T. Evans yn ysgrifennu bod ei deulu’n olrhain ei ach i Gadwaladr, hen frenin y Brythoniaid, a thyfodd y bachgen '
 'ymhlith pobl a ganai o hyd am y llinach honno.[[cite:g20-evans-1461]]',
 '## I Lys y Brenin',
 'Ychydig a wyddys am flynyddoedd cynnar Owain. Yn ŵr ifanc aeth i aelwyd Harri V, lle’r oedd ei gâr Maredudd, mab Owain Glyndŵr, yn llyswr.[[cite:pg-otudur-dwb]]',
 'Mae’r cofnodion yn ei gael gyntaf yng ngosgordd Syr Walter Hungerford, yn niwedd teyrnasiad Harri V. Cyn hir '
 'gadawodd faes y gad am y llys, ac yn ystod mebyd y brenin newydd, Harri VI, roedd yn Windsor, yn gweini’n agos ar '
 'y Frenhines Catrin a’i phlentyn. Mae Evans yn ei ddisgrifio’n ŵr tal a golygus, â swyn anghyffredin yn ei '
 'ymarweddiad ac ymdeimlad uchel o sifalri a arhosodd gydag ef drwy holl beryglon ei fywyd.[[cite:g20-evans-1461]]',
 'Roedd gan y frenhines ifanc eraill yn ei cheisio. Safodd Humphrey, Dug Caerloyw, yn erbyn ei phriodas ag Edmund '
 'Beaufort, a datganodd deddf seneddol, a wnaed tua 1427–8, na châi neb briodi brenhines weddw heb ganiatâd '
 'arbennig. Dewisodd Catrin y Cymro er hynny.[[cite:g20-evans-1461,pg-otudur-dwb]]',
 'Wedi marw Harri V, syrthiodd ei weddw Catrin o Valois, mam y brenin bachgen Harri VI, mewn cariad â’i gwas tal a '
 'golygus o Gymro. Nid oes cofnod o’r briodas, ond mae’r holl dystiolaeth yn dangos iddynt briodi’n ddirgel yn 1429. '
 'Eu plant oedd Edmwnd, Siasbar, Owain, a aeth yn fynach yn Westminster, a dwy ferch, Marged a '
 'Jacina.[[cite:pg-otudur-dwb,g20-bbc-royaldynasty]]',
 'Magwyd eu meibion yng nghylch y brenin. Ganed Siasbar yn Hatfield yn swydd Hertford, a magwyd ef a’i frawd hŷn '
 'Edmwnd yng nghwfaint Barking yn Essex.[[cite:g20-dwb-jasper]] Yn 1432 rhoddwyd rhyddfraint i Owen ap Meredith, yr '
 'enw a roddai’r cofnodion arno. Rhodd gyfyng ydoedd, dan y deddfau llym a basiwyd yn erbyn y Cymry wedi gwrthryfel '
 'Glyndŵr: ni allai o hyd fod yn ddinesydd nac yn fwrdais, na dal swydd y Goron mewn unrhyw dref, ond câi ddwyn '
 'arfau, dal tir a gwasanaethu ar reithgor.[[cite:g20-evans-1461]]',
 '## Carchar a Dihangfa',
 'Daeth y blynyddoedd tawel i ben gyda marwolaeth y frenhines ym mis Ionawr 1437. Yn fuan wedyn galwyd Owain gerbron '
 'y Cyfrin Gyngor. Roedd yn Daventry ar y pryd, ac ni ddeuai heb addewid ysgrifenedig y câi fynd a dod yn rhydd; '
 'rhoddodd Caerloyw ei air, ond gofynnodd Owain amdano ar bapur. Daeth i fyny i Lundain, cymerodd noddfa yn '
 'Westminster am rai dyddiau, atebodd y cyngor, a chafodd fynd adref i Gymru.[[cite:g20-evans-1461,pg-otudur-dwb]]',
 'Torrwyd yr addewid. Fe’i daliwyd, ei ddwyn i Lundain a’i gau yn Newgate, wedi’i gyhuddo o briodi’r frenhines weddw '
 'heb ganiatâd y brenin. Ym mis Chwefror y flwyddyn ganlynol torrodd ef a’i was allan o Newgate ‘yn y nos adeg '
 'chwilio’, gyda help ei offeiriad. Daliodd yr Arglwydd Beaumont ef eto a chael ugain marc am ei drafferth; cafwyd '
 '£90 gan yr offeiriad, ac aeth yr arian i’r Trysorlys. Wedi cyfnod yng ngofal Dug Suffolk yn Wallingford, anfonwyd '
 'Owain yn ôl i Newgate.[[cite:g20-evans-1461]]',
 'Yn y blynyddoedd caled hynny safodd Cymru gydag ef. Mae Evans yn ysgrifennu i Robin Ddu, bardd tywyll Môn, '
 'gyfarfod ag Owain pan giliodd i Gymru wedi’i ddihangfa o Newgate, a bod hanes y bardd am gariad Owain a Chatrin yn '
 'hynaf sydd ar gael, a glywodd, ym marn Evans, gan Owain ei hun.[[cite:g20-evans-1461]]',
 '## Ffafr y Brenin',
 'Parhaodd y blynyddoedd helbulus hynny’n hir. Yn ogystal â Newgate, fe’i daliwyd am gyfnod yn garcharor yng Nghastell Windsor, a chymerwyd ei blant o’i ofal. Ond rhoddodd yr ifanc Harri VI, ei lysfab, '
 'bardwn iddo, a phan ddaeth y brenin i’w oed adferodd Owain i’w ffafr, ei wneud yn bensiynwr brenhinol ac ymhen '
 'amser rhoi iddo swyddi proffidiol, yn eu plith, yn 1460, hawliau pwysig yn arglwyddiaeth Dinbych. Gwnaeth y brenin '
 'hefyd feibion Owain, Edmwnd a Siasbar, yn ieirll Richmond a Phenfro, gan eu hanrhydeddu fel ei hanner brodyr ei '
 'hun.[[cite:pg-otudur-dwb,g20-bbc-royaldynasty,g20-dwb-edmund,g20-dwb-jasper]]',
 'Roedd y gwobrau’n rhai go iawn. Rhoddwyd i Owain flwydd-dâl o gan punt o faenorau yng Nghaint a Surrey, ac yn '
 'ddiweddarach ofal Moelwick a pharciau eraill yn arglwyddiaeth Dinbych.[[cite:g20-evans-1461]] Yn 1452–3 gwnaed '
 'Edmwnd yn Iarll Richmond a Siasbar yn Iarll Penfro, a chadarnhawyd y rhoddion yn y senedd ar 6 Mawrth 1453, a’r '
 'brenin yn datgan iddo eu rhoi i’w hanner brodyr o’i ewyllys rydd ei hun, ac y dylent gael blaenoriaeth ar bob '
 'iarll arall.[[cite:g20-dwb-edmund,g20-evans-1461]]',
 'Yn 1455 priododd Edmwnd yr Arglwyddes Margaret Beaufort, merch John Beaufort, Dug Somerset, ac yn 1456 daeth i '
 'Benfro i ennill de Cymru i’r brenin. Bu farw yng Nghaerfyrddin ar 3 Tachwedd 1456 a’i gladdu gyda’r Brodyr '
 'Llwydion yno; adeg y Diddymu cludwyd ei weddillion i Eglwys Gadeiriol Tyddewi. Canodd Lewys Glyn Cothi a Dafydd '
 'Nanmor farwnadau iddo. Ar ôl marw Edmwnd, ganed ei fab Harri, ŵyr Owain, yng Nghastell Penfro ar 28 Ionawr '
 '1457.[[cite:g20-dwb-edmund,pt-harri-dwb,g20-evans-1461]]',
 '!! place-penfro',
 'Ymgymerodd Siasbar â gorchwyl ei frawd. Gwnaeth ei gartref ym Mhenfro, cododd sylfaen gadarn i blaid Lancaster yn '
 'ne-orllewin Cymru a gwarchod y bachgen Harri. Pan dorrodd y rhyfel allan gwarchaeodd ar Ddinbych a’i chipio yn '
 '1460, yna hwyliodd i Ffrainc i geisio cymorth.[[cite:g20-dwb-jasper,pt-harri-dwb]]',
 '## Croes Mortimer',
 'Daeth gaeaf 1460–61 â’r rhyfel i’r Mers. Lladdwyd Dug Efrog yn Wakefield ar 30 Rhagfyr 1460, a chyrhaeddodd y '
 'newydd ei fab Edward, Iarll y Mers, gŵr ifanc pedair ar bymtheg oed, yng Nghaerloyw. Casglodd fyddin fawr yn y '
 'Mers a’r siroedd ar y ffin, lle’r adwaenai bob ffordd er yn fachgen.[[cite:g20-evans-1461]]',
 'Yn ei erbyn daeth Siasbar, yn ôl o Ffrainc gyda chymorth o dramor, ac Iarll Wiltshire, a chyda hwy yr hen Owain '
 'Tudur ei hun. O sir Benfro a sir Gaerfyrddin y daeth y rhan fwyaf o’u dilynwyr Cymreig: Syr Thomas Perrot o '
 'Hwlffordd, dau o feibion Gruffudd ap Nicolas, Owain a Thomas, Lewis ap Rhys o Gaerfyrddin, Rheinallt Gwynedd o '
 'Harlech a Lewis Powys o Bowys yn eu plith. Cyfarfu’r byddinoedd ar afon Llugwy, tua chwe milltir i’r '
 'gogledd-orllewin o Lanllieni, ar 2 Chwefror 1461, a’r bore hwnnw gwelwyd tri haul yn tywynnu yn yr awyr. Roedd gan '
 'yr Iorciaid fwy o wŷr ac enillasant y dydd; dihangodd Siasbar o’r maes mewn '
 'cuddwisg.[[cite:g20-evans-1461,g20-dwb-jasper]]',
 'Yn Rhyfeloedd y Rhosynnau safodd Owain yn ffyddlon gyda thŷ Lancaster. Ym mis Chwefror 1461 roedd gyda byddin ei '
 'fab Siasbar, ac wedi brwydr Mortimer’s Cross fe’i daliwyd a’i ddwyn i Henffordd i’w roi i farwolaeth. Disgwyliodd '
 'hyd y diwedd y câi bardwn, a dim ond pan rwygwyd coler ei ddwbled melfed coch y deallodd. Dywedodd: ‘Y pen hwn a '
 'osodir ar y blocyn pren a orffwysai gynt yn arffed y frenhines Catrin’, a chan gyflwyno ei feddwl a’i galon i '
 'Dduw, aeth yn llariaidd i’w dranc.[[cite:g20-evans-1461,g31-dwb-owaintudor,g46-dwb-jasper]]',
 '> Y pen hwn a osodir ar y blocyn pren a orffwysai gynt yn arffed y frenhines Catrin. | Owain Tudur yn Henffordd, 2 '
 'Chwefror 1461',
 '!! d27u-hereford-cross',
 'Cydwladwr iddo, Syr Roger Vaughan, a’i dygodd i’r man dienyddio ym marchnadfa Henffordd.[[cite:g20-evans-1461]]',
 'Gosodwyd ei ben ar ris uchaf croes y farchnad yn Henffordd, a chribodd gwraig ei wallt, golchi’r gwaed oddi ar ei '
 'wyneb a chynnau mwy na chant o ganhwyllau o’i gwmpas. Fe’i claddwyd yng nghapel y Brodyr Llwydion yn Henffordd. '
 'Bedair blynedd ar hugain yn ddiweddarach glaniodd ei ŵyr Harri, a aned ym Mhenfro ac a fagwyd yn ei flynyddoedd '
 'cynnar gan Siasbar, yng Nghymru ac ennill y goron ym Mosworth, a theimlai’r Cymry fod hen ddaroganau’r beirdd '
 'wedi’u cyflawni.[[cite:g20-evans-1461,pt-harri-dwb]]',
 '## Taid Brenin',
 'Wedi marw Owain yn Henffordd, trodd y beirdd eu gobeithion at ei feibion. Yn ei awdl i Owain Tudur yn fuan ar ôl '
 'Mortimer’s Cross, edrychodd Robin Ddu, bardd o Fôn, at Siasbar a phroffwydo buddugoliaeth y ddraig goch dros y wen '
 'ddianrhydedd: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’. Gwelodd yr hanesydd H. T. Evans yn '
 'Harri Tudur gyflawni’r hen gred Gymreig y byddai Cymro ryw ddydd yn eistedd ar orsedd '
 'Prydain.[[cite:f13a-evans-reddragon]] Felly daeth llinach y bryn uwchben y Ceint, a ganwyd gan y beirdd, i’r goron '
 'o’r diwedd.',
 'Daeth y broffwydoliaeth yn wir. Wedi blynyddoedd hir o alltudiaeth yn Llydaw, glaniodd Harri a Siasbar yn '
 'Aberdaugleddau ar 7 Awst 1485, ac ar 22 Awst enillodd Harri’r goron ym Mosworth, lle lladdwyd Rhisiart III. Ar 18 '
 'Ionawr 1486 priododd Elisabeth o Efrog, a oedd hithau o hil Llywelyn ab Iorwerth. Drwy Owain, medd y '
 'Bywgraffiadur, roedd Harri o hil hen deuluoedd brenhinol Cymru, a chredai’r Cymry fod Cymru wedi ennill yn ôl ei '
 'hen ryddid, fel y proffwydodd y beirdd.[[cite:pt-harri-dwb]]',
 'Adwaenir Plas Penmynydd fel cartref y Tuduriaid. Codwyd y tŷ sy’n sefyll heddiw yn 1576 i Richard Owen Tudor, ac '
 'mae carreg yn ei furiau’n dwyn y dyddiad a’i lythrennau, 1576 R. O. T.; uwchben yr hen ddrws gogleddol mae carreg '
 'wedi’i cherfio ag arfau’r Tuduriaid. Gwerthwyd yr ystad yn 1722 i’r Arglwydd Bulkeley o Baron '
 'Hill.[[cite:g20-cadw-plaspenmynydd]]',
 'Yn y blynyddoedd diwethaf treuliodd ei berchennog, Richard Cuthbertson, dros chwe blynedd yn adfer y tŷ a’i '
 'adeiladau allan i’w hen gyflwr.[[cite:g20-bbc-plaspenmynydd]] Gerllaw saif elusendai Penmynydd, a godwyd tua 1620 '
 'dan ewyllys Lewis Rogers, sydd wedi rhoi cysgod i bobl leol am bedwar can mlynedd ac sy’n cadw eu simneiau mawr o '
 'gerrig, eu myliynau cerrig a’u ffenestri plwm.[[cite:g80-s4c-elusendai]]',
 'Felly mae hanes Owain Tudur yn rhedeg o fryn Penmynydd i lys Windsor, drwy Newgate a maes Croes Mortimer i '
 'farchnadfa Henffordd, ac ymlaen i Fosworth. Rhoddodd yr uchelwr o Fôn a enillodd galon brenhines ac a gadwodd ei '
 'ffydd hyd y diwedd ei enw i’r tŷ a deyrnasodd am fwy na chanrif, ac mae eglwys, hen blas ac elusendai Penmynydd yn '
 'cadw cof y Tuduriaid o hyd yn y man lle dechreuodd yr hanes.'],
)

WOVEN["person:w-h-davies"] = dict(
    en=['William Henry Davies of Newport, the Super-Tramp, wandered America and Canada as a young man, lost a leg jumping a '
 'train, and came home determined to succeed as a poet. His Autobiography of a Super-Tramp made him famous, and his '
 'poem ‘Leisure’, which begins ‘What is this life if, full of care, we have no time to stand and stare’, is his most '
 'famous work. The Dictionary of Welsh Biography calls him a master of the English '
 'lyric.[[cite:pm-whd-dwb,g51-bbc-whd-glendower,pm-whd-leisure]]',
 '|| Born | 3 July 1871, Pillgwenlly, Newport',
 '|| Travels | Tramped the United States and Canada, 1893–1899',
 '|| First book | The Soul’s Destroyer, 1905',
 '|| Fame | The Autobiography of a Super-Tramp, 1908',
 '|| Honour | D.Litt., University of Wales, 1929',
 '|| Died | 26 September 1940, Nailsworth, Gloucestershire',
 '## A Boy from Pillgwenlly',
 'William Henry Davies was born on 3 July 1871 in Pillgwenlly, the busy dockland of Newport, the son of Francis '
 'Boase Davies, an iron moulder, and his wife Mary Ann. His father died when he was very small, and he, his brother '
 'and his sister were brought up by their grandparents. His grandfather, a Cornishman and a retired sea captain, '
 'kept a public house called the Church House.[[cite:pm-whd-dwb,g51-supertramp,g51-countryfile-whd]]',
 'His mother married again when he was four, and the children went to their grandparents at the inn a few doors up '
 'the same street. He was a high-spirited boy, and his grandparents had their hands full with '
 'him.[[cite:g51-countryfile-whd]]',
 'Newport in those days looked out to sea. Davies remembered a steam packet called the Welsh Prince that sailed '
 'regularly between Newport and Bristol, and his earliest memory was of being taken across on her to Bristol with '
 'his elder brother by his grandfather, who hardly left the bridge, so friendly was he with her captain. His '
 'grandmother came from Somerset, and the family had relatives in Bristol and near '
 'Glastonbury.[[cite:f21b-supertramp]]',
 '!! d27u-newport-castle',
 'At school he grew interested in poetry. He was apprenticed as a carver and gilder of picture '
 'frames.[[cite:pm-whd-dwb]]',
 'He was brought up strictly, led to chapel morning and evening every Sunday, and the only way to more freedom was '
 'to go out to work. He hired himself to an ironmonger for five shillings a week, and the old people began to take a '
 'pride in him. When his apprenticeship to the picture-frame trade was over and his grandmother had died, he went to '
 'live for a while with his mother and her second family, then went to the trustee of his grandmother’s will, was '
 'advanced some fifteen pounds, and sailed for America.[[cite:f21b-supertramp]]',
 '## The Open Road',
 'He sailed from Liverpool to New York, and went on with a companion to a small town in Connecticut with something '
 'like ten dollars between them. America was then in a depression of trade, and many were going home to the old '
 'country, but Davies stayed to see the different states for himself.[[cite:f21b-supertramp]]',
 'He had reached the United States by 1893, and for years he roamed America and Canada, going from one casual job to the next. He worked as a cattleman too, crossing the '
 'Atlantic seven times on cattle ships.[[cite:pm-whd-dwb,g51-countryfile-whd,g51-supertramp]]',
 'The Autobiography follows those roads in detail. He rode the Baltimore and Ohio Railroad to the cattlemen’s office '
 'at Baltimore, where the foremen hired men for the cattle ships; he went down the Mississippi to Memphis, and '
 'through Tennessee, Arkansas, Mississippi and Louisiana; he picked berries, and drifted on a houseboat with '
 'companions he met on the road.[[cite:f21b-supertramp]]',
 'At the cattlemen’s office he found a whole world of the road, men known only by their nicknames, Washington '
 'Shorty, New York Fatty and Philadelphia Slim among them, who crossed with the cattle to England and back for a '
 'small wage and a free passage.[[cite:f21b-supertramp]]',
 'After some five years in the United States he came home. His grandmother had left him a third of the profit of a '
 'small estate, ten shillings a week, and as he had drawn nothing in all that time, more than a hundred pounds stood '
 'to his name. He told the friends he left behind how easily a man could cross on the cattle boats, and soon he was '
 'off again.[[cite:f21b-supertramp]]',
 'In March 1899, drawn by stories of gold in the Klondike, he tried to jump aboard a train at Renfrew in Canada. His '
 'right foot was severed under the wheels, and in a second operation the leg was taken off at the knee. So many kind '
 'townspeople came to see him that the doctors had to turn visitors away. It was after this that he turned to '
 'writing.[[cite:pm-whd-dwb,g51-supertramp,g51-countryfile-whd,g51-bbc-whd-glendower]]',
 'In hospital the doctor, seeing how evenly his body had grown, asked whether he was an athlete; Davies could clear '
 'a height of five feet without training, and he had swum and boxed. The people of the town, strangers to him, sent '
 'books, grapes, bananas and other delicacies, and when the second operation came the whole town was anxious for '
 'him. In the Autobiography he called the Canadians a kindhearted race of people.[[cite:f21b-supertramp,g51-countryfile-whd]]',
 '## Determined to Be a Poet',
 'Back at home, he spent the summer reading and writing in a leafy bower in the garden, learning to walk on an '
 'artificial limb sent from London. A different Klondike, he wrote, had opened before his eyes: he would come home '
 'not with gold from the far West, but with literary fame won in London.[[cite:f21b-supertramp]]',
 'He came home determined to succeed as a poet, and lived for years in London lodging houses. In March 1905, after '
 'many setbacks, he published his first book, The Soul’s Destroyer, at his own cost, and posted copies to people who '
 'might read it. One reached George Bernard Shaw, who bought eight copies and told him to send them to critics and '
 'lovers of verse.[[cite:pm-whd-dwb,g51-supertramp]]',
 'Between the lost leg and the first book lay years of patient struggle, and Davies told them himself in the closing '
 'chapters of the Super-Tramp. What kept him was a small legacy from his grandmother. On his return from the States '
 'it had been reduced from ten shillings to eight shillings a week, and she had left it in the hands of a trustee. '
 'Sitting at home, with manual labour now out of the question, he was grateful for it for the first time, and saw '
 'that the trustee had been lucky for him.[[cite:f21b-supertramp]]',
 'He had been bitter, at the reading of her will, that the property had not come into his own hands to sell or to '
 'spend. Now he saw that, had it done so, he would have had neither property nor income within a year, and that the '
 'old lady had wisely left it with a trustee, for his brother’s sake as well as his own.[[cite:f21b-supertramp]]',
 'Shaw, in his preface, saw the same small income from another side. A fifth of it, he says, Davies gave away to '
 'pension needy friends in his native place.[[cite:f21b-supertramp]]',
 'In London he lived for two years in one lodging house and read the standard works. Then, to send a couple of '
 'shillings a week to someone in need, he moved to a cheaper house kept by the Salvation Army in Southwark Street, '
 'where a bed cost two shillings a week instead of three and sixpence.[[cite:f21b-supertramp]]',
 'In the London lodging houses he wrote without stopping. Thinking that short poems would have a better chance, he '
 'set to work on a hundred sonnets, writing five, and sometimes six, a day. After that came a tragedy, a comedy, a '
 'volume of essays and hundreds of short poems. A publisher offered to print a small book of his poems, but only at '
 'the author’s expense, for twenty-five pounds.[[cite:f21b-supertramp]]',
 'He tried every honest way to raise the money. He took out a pedlar’s certificate at the local police station, '
 'meaning to hawk laces, pins, needles and buttons from one end of the country to the other and save his income for '
 'half a year; but his artificial leg creaked and threatened to break on the rough roads, and a fellow lodger sent '
 'him to the Surgical Aid Society for a wooden one.[[cite:f21b-supertramp]]',
 'He came back to London on the first day of December, after five months on the roads, and that night he was again '
 'by the old coke fire of the Farmhouse. Until the New Year he lived on five shillings a week, half a crown for his '
 'lodging and half a crown for food, and got his poems ready for the press. Even then there were hindrances: a '
 'library in Lambeth that had once set out pens and ink for its readers had taken them away.[[cite:f21b-supertramp]]',
 'So he saved. His trustee promised that if he let his income stand until the New Year he would have ten pounds in '
 'hand, and that he would advance twenty more without interest. A printer had priced two hundred and fifty copies at '
 'nineteen pounds. Davies copied his poems for the press in a public library, and gave as his address the Farmhouse, '
 'a common lodging house, so that the book might be judged for itself. The printer’s reader took great pains with '
 'it, and Davies, honest to the last, said that the closing two lines of his poem ‘The hill side park’ were the '
 'reader’s own.[[cite:f21b-supertramp]]',
 '## Sixty Copies by Post',
 'The printer sent thirty copies or more to the papers, and only two slim reviews came back, from the North. Davies '
 'did not give up. He bought stamps with almost the last of his money and posted a dozen copies to well-known people '
 'that very night. Four kind letters came back, each with the price of the book. Another dozen followed, and in this '
 'way he sent out some sixty copies, until two well-known writers wrote to him and promised their '
 'help.[[cite:f21b-supertramp]] One of those books, sent from the Farmhouse in Kennington, reached Bernard Shaw, and Davies then offered him the story of his life to read in manuscript.[[cite:g51-supertramp]]',
 'Shaw told the same story from his side in the preface he wrote at Ayot St Lawrence in 1907. In 1905 a volume of '
 'poems came to him by post from one William H. Davies, whose address was the Farm House, Kennington. Shaw was '
 'surprised that a farmhouse was left in Kennington, until he learned that the Farmhouse was a lodging house for '
 'single men, a night’s bed costing at most sixpence.[[cite:f21b-supertramp]]',
 'The poet Edward Thomas, then the literary critic of the Daily Chronicle, became his friend. He rented a cottage '
 'for him in Kent, two fields from his own home, and used his connections to help his career. D. H. Lawrence, '
 'Hilaire Belloc and Edith Sitwell were among the many who fell under his spell.[[cite:g51-countryfile-whd]]',
 '!! d27u-edward-thomas',
 '## The Super-Tramp',
 'In 1908 came The Autobiography of a Super-Tramp, the story of his wandering years, with a preface by George '
 'Bernard Shaw, who had read it in manuscript. It won him wide acclaim. By 1911 he was an established poet and '
 'author with eight books to his name, and he was granted a Civil List '
 'pension.[[cite:pm-whd-dwb,g51-countryfile-whd,g51-supertramp,g51-bbc-whd-glendower]]',
 'Shaw’s preface is a small classic of its own. The book, he wrote, was not a bit sensational: it might be the Post '
 'Office Directory for all its fuss, and yet it held the attention from first to last; and he called Davies a true '
 'poet in his disregard for appearances.[[cite:f21b-supertramp]]',
 'Success came in a rush. The first notice of his poems filled a full column in a leading daily paper, with a sketch '
 'of his life and quotations from his work; letters came by every post, and young men called at the house asking for '
 'his photograph. Walking in his native town, he set his heart on an empty four-storeyed villa in Woodland Road, on '
 'a hill from which, on a clear day, he could see the Severn meeting the Bristol Channel; its rose bush, evergreens '
 'and ivied walls fill the last chapter of the Autobiography.[[cite:f21b-supertramp]]',
 'In 1911, in his book Songs of Joy, he published the short poem ‘Leisure’, which became his most famous '
 'work.[[cite:pm-whd-leisure,g51-bbc-whd-glendower]]',
 '> What is this life if, full of care, / We have no time to stand and stare. | W. H. Davies, ‘Leisure’',
 'The opening couplet of ‘Leisure’ is among the most quoted lines in English poetry. The poem goes on in the same '
 'short, clear lines, asking for time to see, when woods we pass, ‘Where squirrels hide their nuts in grass’, and it '
 'closes by coming back to its first thought. Like Wordsworth before him, Davies wrote of the danger that a busy, '
 'crowded world would leave no room for nature or for the human spirit.[[cite:g51-countryfile-whd,pm-whd-leisure]]',
 '## Master of the Lyric',
 'Book followed book, some fifty in all, and his Complete Poems appeared after his death. His great themes were '
 'nature and love, and the Dictionary of Welsh Biography says that at his best his poems compare with the finest '
 'lyrics in the English language.[[cite:pm-whd-dwb]]',
 'Few writers in Britain could describe themselves, truthfully and with pride, as ‘poet, writer and tramp’, as '
 'Davies could, and it was the tramp’s eye, sharpened on the roads of two continents, that gave his poems of birds, '
 'flowers and weather their clearness.[[cite:g51-countryfile-whd]]',
 'His prose was chiefly about his own life, written in a simple, natural style after the manner of Defoe, and the '
 'Dictionary of Welsh Biography names among his chief works the Autobiography of a Super-Tramp, Beggars and Later '
 'Days, with the Complete Poems of 1944. The National Library of Wales keeps his manuscripts, among them a copy of '
 '‘Leisure’ in his own hand, and many of his letters; William Rothenstein drew his portrait.[[cite:pm-whd-dwb]]',
 '## Glendower at Nailsworth',
 'In 1929 the University of Wales made him a Doctor of Letters for his services to literature. He died at Nailsworth '
 'in Gloucestershire on 26 September 1940.[[cite:pm-whd-dwb,g51-bbc-whd-glendower]]',
 'Newport did not forget its poet. The South Wales Argus wrote of him in September 1938, and after his death The '
 'Welsh Review returned to him in 1946 and 1948, among the sources from which his life was later written for the '
 'Dictionary of Welsh Biography.[[cite:pm-whd-dwb]]',
 'The wandering ended in peace. In 1923 he married Helen Payne,[[cite:pm-whd-dwb]] and they lived together until his '
 'death in 1940.[[cite:g51-countryfile-whd]] For his last two years their home was Glendower, an eighteenth-century '
 'cottage at Nailsworth in Gloucestershire, where he died in September 1940.[[cite:g51-bbc-whd-glendower]] The boy '
 'from Pillgwenlly who had crossed the Atlantic on cattle ships, and sold his first poems a dozen at a time by post, '
 'had found at last the quiet he wrote of in ‘Leisure’: time to stand and stare.'],
    cy=['Crwydrodd William Henry Davies o Gasnewydd, y Super-Tramp, ar draws America a Chanada’n ŵr ifanc, collodd goes '
 'wrth neidio ar drên, a daeth adref yn benderfynol o lwyddo’n fardd. Gwnaeth ei Autobiography of a Super-Tramp ef '
 'yn enwog, a’i gerdd ‘Leisure’, sy’n dechrau ‘What is this life if, full of care, we have no time to stand and '
 'stare’, yw ei waith enwocaf. Geilw’r Bywgraffiadur Cymreig ef yn feistr ar y delyneg '
 'Saesneg.[[cite:pm-whd-dwb,g51-bbc-whd-glendower,pm-whd-leisure]]',
 '|| Ganed | 3 Gorffennaf 1871, Pillgwenlli, Casnewydd',
 '|| Teithiau | Crwydrodd yr Unol Daleithiau a Chanada, 1893–1899',
 '|| Llyfr cyntaf | The Soul’s Destroyer, 1905',
 '|| Enwogrwydd | The Autobiography of a Super-Tramp, 1908',
 '|| Anrhydedd | D.Litt., Prifysgol Cymru, 1929',
 '|| Bu farw | 26 Medi 1940, Nailsworth, Swydd Gaerloyw',
 '## Bachgen o Bilgwenlli',
 'Ganed William Henry Davies ar 3 Gorffennaf 1871 ym Mhillgwenlli, ardal brysur dociau Casnewydd, mab Francis Boase '
 'Davies, mowldiwr haearn, a’i wraig Mary Ann. Bu farw ei dad pan oedd yn fachgen bach iawn, ac fe’i magwyd ef a’i '
 'frawd a’i chwaer gan eu taid a’u nain. Cernywiad a chyn-gapten llong oedd ei daid, a chadwai dafarn o’r enw’r '
 'Church House.[[cite:pm-whd-dwb,g51-supertramp,g51-countryfile-whd]]',
 'Ailbriododd ei fam pan oedd yn bedair oed, ac aeth y plant at eu taid a’u nain yn y dafarn ychydig ddrysau i '
 'fyny’r un stryd. Bachgen bywiog ydoedd, a chafodd ei daid a’i nain waith i’w drin.[[cite:g51-countryfile-whd]]',
 'Edrychai Casnewydd tua’r môr yn y dyddiau hynny. Cofiai Davies am long ager o’r enw y Welsh Prince a hwyliai’n '
 'gyson rhwng Casnewydd a Bryste, a’i atgof cynharaf oedd cael ei gludo arni i Fryste gyda’i frawd hŷn gan ei daid, '
 'nad âi fawr oddi ar y bont, mor gyfeillgar oedd â’i chapten. O wlad yr Haf y deuai ei nain, ac roedd gan y teulu '
 'berthnasau ym Mryste a ger Glastonbury.[[cite:f21b-supertramp]]',
 '!! d27u-newport-castle',
 'Yn yr ysgol ymddiddorodd mewn barddoniaeth. Aeth yn brentis cerfiwr ac eurwr fframiau lluniau.[[cite:pm-whd-dwb]]',
 'Fe’i magwyd yn llym, a’i arwain i’r capel fore a hwyr bob Sul, a’r unig ffordd i fwy o ryddid oedd mynd allan i '
 'weithio. Cyflogodd ei hun i haearnwerthwr am bum swllt yr wythnos, a dechreuodd yr hen bobl ymfalchïo ynddo. Pan '
 'ddaeth ei brentisiaeth yn y grefft fframiau lluniau i ben ac wedi i’w nain farw, aeth i fyw am dipyn gyda’i fam '
 'a’i hail deulu, yna aeth at ymddiriedolwr ewyllys ei nain, cafodd flaendal o ryw bymtheg punt, a hwyliodd am '
 'America.[[cite:f21b-supertramp]]',
 '## Y Ffordd Agored',
 'Hwyliodd o Lerpwl i Efrog Newydd, ac aeth ymlaen gyda chydymaith i dref fechan yn Connecticut â rhyw ddeg doler '
 'rhyngddynt. Roedd America ar y pryd mewn dirwasgiad masnach, a llawer yn mynd adref i’r hen wlad, ond arhosodd '
 'Davies i weld y gwahanol daleithiau drosto’i hun.[[cite:f21b-supertramp]]',
 'Roedd wedi cyrraedd yr Unol Daleithiau erbyn 1893, ac am flynyddoedd crwydrodd America a Chanada, gan symud o un gwaith dros dro i’r llall. Bu’n gofalu am wartheg hefyd, '
 'gan groesi’r Iwerydd saith gwaith ar longau gwartheg.[[cite:pm-whd-dwb,g51-countryfile-whd,g51-supertramp]]',
 'Mae’r Hunangofiant yn dilyn y ffyrdd hynny’n fanwl. Teithiodd ar Reilffordd Baltimore ac Ohio i swyddfa’r gwartheg '
 'yn Baltimore, lle cyflogai’r fformyn ddynion i’r llongau gwartheg; aeth i lawr y Mississippi i Memphis, a thrwy '
 'Tennessee, Arkansas, Mississippi a Louisiana; casglodd aeron, a drifftio ar gwch tŷ gyda chymdeithion a gyfarfu ar '
 'y ffordd.[[cite:f21b-supertramp]]',
 'Yn swyddfa’r gwartheg cafodd fyd cyfan y ffordd, dynion a adwaenid wrth eu llysenwau’n unig, Washington Shorty, '
 'New York Fatty a Philadelphia Slim yn eu plith, a groesai gyda’r gwartheg i Loegr ac yn ôl am gyflog bach a thaith '
 'rad ac am ddim.[[cite:f21b-supertramp]]',
 'Wedi rhyw bum mlynedd yn yr Unol Daleithiau daeth adref. Roedd ei nain wedi gadael iddo draean o elw ystad fechan, '
 'deg swllt yr wythnos, a chan na thynnodd ddim yn yr holl amser hwnnw, roedd dros gan punt yn ei enw. Dywedodd wrth '
 'y cyfeillion a adawodd ar ôl mor hawdd y gallai dyn groesi ar y llongau gwartheg, a chyn hir roedd ar ei ffordd '
 'eto.[[cite:f21b-supertramp]]',
 'Ym Mawrth 1899, wedi’i ddenu gan straeon am aur yn y Klondike, ceisiodd neidio ar drên yn Renfrew yng Nghanada. '
 'Torrwyd ei droed dde i ffwrdd dan yr olwynion, ac mewn ail lawdriniaeth tynnwyd ei goes wrth y pen-glin. Daeth '
 'cynifer o bobl garedig y dref i’w weld nes i’r meddygon orfod troi ymwelwyr ymaith. Wedi hyn y trodd at '
 'ysgrifennu.[[cite:pm-whd-dwb,g51-supertramp,g51-countryfile-whd,g51-bbc-whd-glendower]]',
 'Yn yr ysbyty gofynnodd y meddyg, o weld mor gyfartal y tyfodd ei gorff, ai athletwr ydoedd; gallai Davies neidio '
 'dros uchder o bum troedfedd heb ymarfer, ac roedd wedi nofio a phaffio. Anfonodd pobl y dref, a oedd yn '
 'ddieithriaid iddo, lyfrau, grawnwin, bananas a danteithion eraill, a phan ddaeth yr ail lawdriniaeth roedd yr holl '
 'dref yn pryderu amdano. Yn ei hunangofiant galwodd y Canadiaid yn bobl garedig iawn.[[cite:f21b-supertramp,g51-countryfile-whd]]',
 '## Yn Benderfynol o Fod yn Fardd',
 'Yn ôl gartref, treuliodd yr haf yn darllen ac ysgrifennu mewn deildy yn yr ardd, gan ddysgu cerdded ar goes '
 'artiffisial a anfonwyd o Lundain. Roedd Klondike gwahanol, meddai, wedi agor o flaen ei lygaid: deuai adref nid ag '
 'aur o’r Gorllewin pell, ond ag enwogrwydd llenyddol a enillwyd yn Llundain.[[cite:f21b-supertramp]]',
 'Daeth adref yn benderfynol o lwyddo’n fardd, a bu’n byw am flynyddoedd mewn tai lojin yn Llundain. Ym Mawrth 1905, '
 'wedi llawer siom, cyhoeddodd ei lyfr cyntaf, The Soul’s Destroyer, ar ei gost ei hun, a phostio copïau i bobl a '
 'allai ei ddarllen. Cyrhaeddodd un George Bernard Shaw, a brynodd wyth copi a dweud wrtho am eu hanfon at feirniaid '
 'a charwyr barddoniaeth.[[cite:pm-whd-dwb,g51-supertramp]]',
 'Rhwng colli’r goes a’r llyfr cyntaf roedd blynyddoedd o ymdrech amyneddgar, ac adroddodd Davies hwy ei hun ym '
 'mhenodau olaf y Super-Tramp. Etifeddiaeth fechan gan ei nain a’i cynhaliodd. Wedi iddo ddychwelyd o’r Unol '
 'Daleithiau roedd wedi’i thorri o ddeg swllt i wyth swllt yr wythnos, ac roedd hi wedi’i gadael yn nwylo '
 'ymddiriedolwr. Yn eistedd gartref, a llafur corfforol bellach allan o’r cwestiwn, roedd yn ddiolchgar amdani am y '
 'tro cyntaf, a gwelodd mai lwc iddo oedd yr ymddiriedolwr.[[cite:f21b-supertramp]]',
 'Bu’n chwerw, pan ddarllenwyd ei hewyllys, na ddaeth yr eiddo i’w ddwylo ef ei hun i’w werthu neu i’w wario. Yn awr '
 'gwelai, pe bai hynny wedi digwydd, na fyddai ganddo na’r eiddo na’r incwm ymhen blwyddyn, a bod yr hen wraig yn '
 'ddoeth yn ei adael gydag ymddiriedolwr, er mwyn ei frawd yn ogystal ag er ei fwyn ei hun.[[cite:f21b-supertramp]]',
 'Gwelodd Shaw, yn ei ragair, yr un incwm bach o ochr arall. Rhoddai Davies bumed ran ohono, meddai, i gynnal '
 'cyfeillion anghenus yn ei fro enedigol.[[cite:f21b-supertramp]]',
 'Yn Llundain bu’n byw am ddwy flynedd yn yr un tŷ llety a darllen y gweithiau safonol. Yna, er mwyn anfon swllt neu '
 'ddau yr wythnos i rywun mewn angen, symudodd i dŷ rhatach a gedwid gan Fyddin yr Iachawdwriaeth yn Southwark '
 'Street, lle costiai gwely ddau swllt yr wythnos yn lle tri a chwech.[[cite:f21b-supertramp]]',
 'Yn llety Llundain ysgrifennai’n ddi-baid. Gan feddwl y byddai gwell siawns i gerddi byrion, aeth ati i ysgrifennu '
 'cant o sonedau, pump, ac weithiau chwech, y dydd. Wedi hynny daeth trasiedi, comedi, cyfrol o ysgrifau a channoedd '
 'o gerddi byrion. Cynigiodd cyhoeddwr argraffu llyfr bach o’i gerddi, ond dim ond ar draul yr awdur, am bum punt ar '
 'hugain.[[cite:f21b-supertramp]]',
 'Rhoddodd gynnig ar bob ffordd onest o godi’r arian. Cafodd dystysgrif pedler yn yr orsaf heddlu leol, gan fwriadu '
 'gwerthu careiau, pinnau, nodwyddau a botymau o un pen i’r wlad i’r llall a chynilo’i incwm am hanner blwyddyn; ond '
 'gwichiai ei goes artiffisial a bygwth torri ar y ffyrdd garw, ac anfonodd cyd-letywr ef at y Surgical Aid Society '
 'am un bren.[[cite:f21b-supertramp]]',
 'Daeth yn ôl i Lundain ar y diwrnod cyntaf o Ragfyr, wedi pum mis ar y ffyrdd, a’r noson honno roedd eto wrth hen '
 'dân golosg y Farmhouse. Hyd y Flwyddyn Newydd bu’n byw ar bum swllt yr wythnos, hanner coron am ei lety a hanner '
 'coron am fwyd, a pharatoi ei gerddi i’r wasg. Hyd yn oed wedyn roedd rhwystrau: roedd llyfrgell yn Lambeth a fu '
 'unwaith yn gosod pinnau ac inc i’w darllenwyr wedi’u tynnu ymaith.[[cite:f21b-supertramp]]',
 'Felly cynilodd. Addawodd ei ymddiriedolwr, pe gadawai ei incwm tan y Flwyddyn Newydd, y byddai ganddo ddeg punt '
 'wrth law, ac y rhoddai ugain arall heb log. Roedd argraffydd wedi prisio dau gant a hanner o gopïau ar bedair punt '
 'ar bymtheg. Copïodd Davies ei gerddi ar gyfer y wasg mewn llyfrgell gyhoeddus, a rhoddodd yn gyfeiriad y '
 'Farmhouse, llety cyffredin, fel y câi’r llyfr ei farnu ar ei ben ei hun. Cymerodd darllenydd yr argraffydd '
 'drafferth fawr gydag ef, a dywedodd Davies, yn onest hyd y diwedd, mai eiddo’r darllenydd oedd dwy linell olaf ei '
 'gerdd ‘The hill side park’.[[cite:f21b-supertramp]]',
 '## Trigain Copi drwy’r Post',
 'Anfonodd yr argraffydd ddeg ar hugain o gopïau neu ragor at y papurau, a dim ond dau adolygiad tenau a ddaeth yn '
 'ôl, o’r Gogledd. Ni roddodd Davies y gorau iddi. Prynodd stampiau â bron y cwbl o’i arian olaf a phostio dwsin o '
 'gopïau at bobl adnabyddus y noson honno. Daeth pedwar llythyr caredig yn ôl, pob un â phris y llyfr. Dilynodd '
 'dwsin arall, ac felly anfonodd tua thrigain copi allan, nes i ddau awdur adnabyddus ysgrifennu ato ac addo’u '
 'cymorth.[[cite:f21b-supertramp]] Cyrhaeddodd un o’r llyfrau hynny, a anfonwyd o’r Farmhouse yn Kennington, Bernard Shaw, a chynigiodd Davies wedyn iddo ddarllen hanes ei fywyd mewn llawysgrif.[[cite:g51-supertramp]]',
 'Adroddodd Shaw yr un hanes o’i ochr ef yn y rhagair a ysgrifennodd yn Ayot St Lawrence yn 1907. Yn 1905 daeth '
 'cyfrol o gerddi iddo drwy’r post gan un William H. Davies, a’i gyfeiriad oedd y Farm House, Kennington. Synnodd '
 'Shaw fod ffermdy ar ôl yn Kennington, nes deall mai tŷ llety i ddynion sengl oedd y Farmhouse, a gwely am noson yn '
 'costio chwe cheiniog ar y mwyaf.[[cite:f21b-supertramp]]',
 'Daeth y bardd Edward Thomas, beirniad llenyddol y Daily Chronicle ar y pryd, yn gyfaill iddo. Rhentodd fwthyn iddo '
 'yng Nghaint, ddau gae o’i gartref ei hun, a defnyddiodd ei gysylltiadau i hybu ei yrfa. Roedd D. H. Lawrence, '
 'Hilaire Belloc ac Edith Sitwell ymhlith y llu a ddaeth dan ei swyn.[[cite:g51-countryfile-whd]]',
 '!! d27u-edward-thomas',
 '## Yr Uwch-Grwydryn',
 'Yn 1908 daeth The Autobiography of a Super-Tramp, hanes ei flynyddoedd crwydro, gyda rhagair gan George Bernard '
 'Shaw, a oedd wedi ei ddarllen mewn llawysgrif. Enillodd glod mawr iddo. Erbyn 1911 roedd yn fardd ac awdur '
 'cydnabyddedig gydag wyth llyfr i’w enw, a chafodd bensiwn o’r Rhestr '
 'Sifil.[[cite:pm-whd-dwb,g51-countryfile-whd,g51-supertramp,g51-bbc-whd-glendower]]',
 'Mae rhagair Shaw yn glasur bach ynddo’i hun. Nid oedd y llyfr, meddai, yn gyffrous o gwbl: gallai fod yn '
 'Gyfeiriadur y Swyddfa Bost o ran ei ffwdan, ac eto daliai’r sylw o’r dechrau i’r diwedd; a galwodd Davies yn wir '
 'fardd yn ei ddiystyrwch o olwg pethau.[[cite:f21b-supertramp]]',
 'Daeth llwyddiant ar ruthr. Llanwodd yr adolygiad cyntaf o’i gerddi golofn gyfan mewn papur dyddiol blaenllaw, gyda '
 'braslun o’i fywyd a dyfyniadau o’i waith; deuai llythyrau gyda phob post, a galwai dynion ifanc yn y tŷ i ofyn am '
 'ei lun. Wrth gerdded yn ei dref enedigol, rhoddodd ei fryd ar fila wag bedwar llawr yn Woodland Road, ar fryn lle '
 'gallai, ar ddiwrnod clir, weld Hafren yn cwrdd â Môr Hafren; mae ei llwyn rhosod, ei bytholwyrddion a’i muriau '
 'eiddew yn llenwi pennod olaf yr Hunangofiant.[[cite:f21b-supertramp]]',
 'Yn 1911, yn ei lyfr Songs of Joy, cyhoeddodd y gerdd fer ‘Leisure’, a ddaeth yn waith enwocaf '
 'iddo.[[cite:pm-whd-leisure,g51-bbc-whd-glendower]]',
 '> What is this life if, full of care, / We have no time to stand and stare. | W. H. Davies, ‘Leisure’',
 'Mae cwpled agoriadol ‘Leisure’ ymhlith y llinellau a ddyfynnir amlaf ym marddoniaeth Saesneg. Mae’r gerdd yn mynd '
 'rhagddi yn yr un llinellau byr, clir, gan ofyn am amser i weld, wrth fynd heibio i’r coed, ble mae’r gwiwerod yn '
 'cuddio’u cnau yn y glaswellt, ac mae’n cloi drwy ddod yn ôl at ei meddwl cyntaf. Fel Wordsworth o’i flaen, '
 'ysgrifennodd Davies am y perygl y byddai byd prysur, llawn yn gadael dim lle i natur nac i’r ysbryd '
 'dynol.[[cite:g51-countryfile-whd,pm-whd-leisure]]',
 '## Meistr y Delyneg',
 'Dilynodd llyfr ar ôl llyfr, tua hanner cant i gyd, ac ymddangosodd ei Complete Poems wedi ei farw. Natur a chariad '
 'oedd ei themâu mawr, a dywed y Bywgraffiadur Cymreig y gellir cymharu ei gerddi ar eu gorau â thelynegion gorau’r '
 'iaith Saesneg.[[cite:pm-whd-dwb]]',
 'Prin oedd yr awduron ym Mhrydain a allai eu disgrifio’u hunain, yn gywir ac yn falch, yn ‘fardd, awdur a '
 'chrwydryn’, fel y gallai Davies, a llygad y crwydryn, a hogwyd ar ffyrdd dau gyfandir, a roddodd eu heglurder i’w '
 'gerddi am adar, blodau a thywydd.[[cite:g51-countryfile-whd]]',
 'Am ei fywyd ei hun yr ysgrifennai ei ryddiaith yn bennaf, mewn arddull syml, naturiol yn null Defoe, ac mae’r '
 'Bywgraffiadur yn enwi ymhlith ei brif weithiau Autobiography of a Super-Tramp, Beggars a Later Days, gyda’r '
 'Complete Poems yn 1944. Mae Llyfrgell Genedlaethol Cymru yn cadw ei lawysgrifau, yn eu plith gopi o ‘Leisure’ yn '
 'ei law ei hun, a llawer o’i lythyrau; tynnodd William Rothenstein ei bortread.[[cite:pm-whd-dwb]]',
 '## Glendower yn Nailsworth',
 'Yn 1929 gwnaeth Prifysgol Cymru ef yn Ddoethur mewn Llên am ei wasanaeth i lenyddiaeth. Bu farw yn Nailsworth yn '
 'Swydd Gaerloyw ar 26 Medi 1940.[[cite:pm-whd-dwb,g51-bbc-whd-glendower]]',
 'Nid anghofiodd Casnewydd ei bardd. Ysgrifennodd y South Wales Argus amdano ym mis Medi 1938, ac wedi’i farw '
 'dychwelodd The Welsh Review ato yn 1946 a 1948, ymhlith y ffynonellau yr ysgrifennwyd hanes ei fywyd ohonynt wedyn '
 'i’r Bywgraffiadur.[[cite:pm-whd-dwb]]',
 'Daeth y crwydro i ben mewn heddwch. Yn 1923 priododd Helen Payne,[[cite:pm-whd-dwb]] a buont fyw gyda’i gilydd hyd '
 'ei farw yn 1940.[[cite:g51-countryfile-whd]] Am ei ddwy flynedd olaf eu cartref oedd Glendower, bwthyn o’r '
 'ddeunawfed ganrif yn Nailsworth yn Swydd Gaerloyw, lle bu farw ym mis Medi 1940.[[cite:g51-bbc-whd-glendower]] '
 'Roedd y bachgen o Billgwenlli a groesodd yr Iwerydd ar longau gwartheg, ac a werthodd ei gerddi cyntaf ddwsin ar y '
 'tro drwy’r post, wedi cael o’r diwedd y tawelwch y canodd amdano yn ‘Leisure’: amser i sefyll a syllu.'],
)

WOVEN["person:pryce-pryce-jones"] = dict(
    en=['Sir Pryce Pryce-Jones, a draper of Newtown in Montgomeryshire, became a world pioneer of mail order. With the new '
 'national post and the railway he sent the famous Welsh flannel of Newtown to customers across the world, from '
 'cottages in the hills to Queen Victoria and Florence Nightingale. His catalogue of 1861 was among the earliest '
 'anywhere.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020,g41-bbc-legacies-ppj]]',
 '|| Born | 16 October 1834, Newtown',
 '|| Trade | Draper and seller of Welsh flannel',
 '|| First catalogue | 1861',
 '|| Royal Welsh Warehouse | Opened 1879, beside Newtown station',
 '|| Honours | Knighted 1887; MP for the Montgomery Boroughs',
 '|| Died | 11 January 1920, Newtown',
 '## Y Drenewydd, the Flannel Town',
 'Newtown, Y Drenewydd, was founded to replace the settlement around Llywelyn ap Gruffudd’s castle of Dolforwyn '
 'after 1277, and Edward I’s charter of 1279 gave it a weekly Tuesday market, which continues to this day. In the '
 'nineteenth century it became a major centre of handloom weaving, ‘the Leeds of Wales’ by 1835, its people nearly quadrupling and a Flannel Exchange being built; the Newtown Textile Museum is in a block of 1836, with '
 'factory rooms above the houses. In 1838 the first Chartist meeting in Wales was held there. Robert Owen was born '
 'in the town in 1771.[[cite:g02-coflein-newtown,te-cadw-housing,pi-owen-dwb,pi-ppj-dwb]]',
 'The weaving trade had remade the town within living memory. Its people grew from 1,665 to 6,555 in the thirty '
 'years to 1831; the Long Bridge over the Severn was finished in 1827 and new streets climbed the hill at '
 'Penygloddfa, where blocks of brick houses were built back to back with factory rooms above them for the '
 'handlooms.[[cite:te-cadw-housing,g02-coflein-newtown]]',
 '!! person-robert-owen',
 'Robert Owen’s own story had begun the same way. Born at Newtown on 14 May 1771, the son of a saddler and '
 'ironmonger, he left home before he was ten to serve four years as a draper’s apprentice at Stamford. He went on to '
 'Manchester and to the cotton mills of New Lanark in Scotland, where his work made him the pioneer of factory '
 'reform, the father of co-operation and the founder of nursery schools. He came home to Newtown in 1858 and died '
 'there on 17 November that year, when Pryce Jones was a young draper of twenty-four in the same town; he lies in '
 'the old churchyard, where the Co-operative Movement raised a monument to him in 1902.[[cite:pi-owen-dwb]]',
 'This was the town into which Pryce Jones was born, a town of looms and weavers, of Chartists and reformers, and of '
 'the great Robert Owen, whose kinsman he was through his mother. Its flannel, woven from the wool of the '
 'Montgomeryshire hills, was already known far beyond Wales, and it would be the making of '
 'him.[[cite:pi-ppj-dwb,g02-coflein-newtown]]',
 '## A Draper’s Boy',
 'Pryce Jones was born on 16 October 1834 at Newtown, the second son of William Jones, a solicitor. His mother’s '
 'father was a cousin of Robert Owen, the town’s great social reformer. He left school at twelve to be apprenticed '
 'to the Newtown draper John Davies, and took over the business while still in his early '
 'twenties.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020]]',
 'In 1859 he set up his own business and married Eleanor Rowley Morris. That same year the railway reached the '
 'town.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020]]',
 'The railway was the key. The line that reached Newtown in 1859 joined it to the world, and six years after the '
 'railways came to mid Wales the town was linked by train to London. Pryce Jones began by sending price lists to the '
 'people of the district, so that they need not wait until they could get into town to buy, which in those days was '
 'easier said than done.[[cite:g33-bbc-ppj-2020]]',
 '## Flannel by Post',
 'Newtown had long been a town of wool, and its Welsh flannel was the heart of his trade. He began by sending '
 'patterns to the gentry of the district, then lists, and at last printed catalogues to people of every class, '
 'inviting them to order by post. His goods went out by the parcel post and the '
 'railway.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj,g33-bbc-ppj-2020]]',
 'It was a new way to shop. Farmers and families in the hills, too far away or too busy to come into town, could now '
 'choose their cloth at home and have it delivered. In England he could promise delivery the next '
 'day.[[cite:g41-bbc-legacies-ppj]]',
 'The flannel itself was made by the woollen manufacturers of the district, and at first the orders went out by '
 'stage coach; then the trains took over, and a farmer’s wife in a lonely valley could shop as easily as a lady in '
 'town.[[cite:g41-bbc-legacies-ppj]]',
 'His catalogue of 1861 is thought to have been the first mail-order catalogue in the world. It offered the latest '
 'fashions, from bloomers to a three-piece suit, and it went out to customers across Britain and far beyond. John '
 'Evans, curator of the Newtown Textile Museum, told the BBC that he was already sending swatches of his flannel to '
 'his best customers, and when the parcel post came, business boomed; his rail coaches even carried his own livery, '
 'before the Royal Mail.[[cite:g33-bbc-ppj-2020]]',
 '## Customers Around the World',
 'From the early 1860s he showed Newtown flannel at the National Eisteddfod and at great exhibitions in Paris, '
 'Brussels, Berlin, Vienna, Melbourne and Philadelphia, winning many prizes and many orders. By 1880 he had more '
 'than a hundred thousand customers, and in time he claimed over three hundred thousand around the world, among them '
 'Queen Victoria, Florence Nightingale and almost every royal house in '
 'Europe.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj]]',
 'He made great use of the railways, building his own parcel post system and advising the government on the Post '
 'Office Parcels Act of 1882. The London and North Western Railway gave him three parcel vans for daily deliveries '
 'on the line from Newtown to Euston in London.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj]]',
 'He looked after his best customers well. Florence Nightingale liked his goods so much that he named a special '
 'width of flannel after her, the Florence Nightingale flannel, and Queen Victoria was an early customer. By the '
 '1870s he was clothing most of the crowned heads of Europe, the royal houses of Austria, Denmark, Germany, Italy '
 'and Russia among them, and shipping flannel as far as the United States and Australia.[[cite:g33-bbc-ppj-2020]]',
 'The great exhibitions carried the name of Newtown round the world, and the medals came home with him. One won at '
 'the Vienna trade fair of 1873 is kept today, and Vienna and Philadelphia, where he showed in 1876, are both '
 'remembered in the medallions on the front of his warehouse.[[cite:g33-bbc-ppj-2020,f24c-cadw-rww]]',
 'By 1880 his name was well enough known for The Biograph, a magazine of the lives of the famous, to give him a '
 'place among them.[[cite:pi-ppj-dwb]] He had, as the BBC later put it, set up something like a modern online store, '
 'not in a great city or a centre of world trade but in the market town of a rural county in mid '
 'Wales.[[cite:g33-bbc-ppj-2020]]',
 '## The Euklisia Rug',
 'He was an inventor too. In 1876 he patented the Euklisia Rug, described as the world’s first sleeping bag, and won an order for 60,000 of them from the Russian army.[[cite:g33-bbc-euklisia]]',
 'The Newtown Textile Museum calls the Euklisia rug the first sleeping bag in the world to be made for sale. It was '
 'more a folded rug than a bag, thick and warm, with fasteners to hold it together and a pillow sewn into it, lined '
 'with rubber and blown up with air.[[cite:d27u7-ntm-euklisia]]',
 'The Russians had wanted the rugs for their war against the Turkish army, but in 1877, after the siege of Pleven ended in a Turkish defeat, they no longer needed them and cancelled the order. That left him with some 17,000 rugs, which he sold at home and abroad, and records show the rug in use in the Congo and in the Australian outback.[[cite:d27u7-ntm-euklisia]]',
 'He showed the rug at the Paris Exhibition of 1878, where the British catalogue named ‘Jones, Pryce: manufacturer '
 'and inventor, Newtown, Montgomeryshire’, with his Welsh flannel, shawls, tweeds and ‘patent Euklisia blankets for '
 'army, camp and travelling purposes’. A newspaper of the day told how he held the attention of the Prince of Wales, '
 'the future Edward VII, for some time by lying on the floor wrapped in his rug. No rug survives today, but '
 'researchers for the BBC Wales series Wales and the History of the World had a copy made from the original patent '
 'by Jane Beck, a specialist in old cloth from Tregaron, and it is kept in the Newtown Textile '
 'Museum.[[cite:d27u7-ntm-euklisia]]',
 '## The Royal Welsh Warehouse',
 'In 1879 he opened a magnificent new Royal Welsh Warehouse beside Newtown station, which in time had its own post '
 'office. It still stands in the town today, with carvings that recall Queen Victoria and his prizes at the '
 'exhibitions.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj,g33-bbc-ppj-2020]]',
 'The name was an old one in his business. He had called his new drapery shop the Royal Welsh Warehouse as early as '
 '1859, and twenty years later he gave the name to the great building that rose beside the '
 'line.[[cite:g33-bbc-ppj-2020]]',
 'The Royal Welsh Warehouse that Pryce Jones opened in 1879 was built to be seen. Cadw records that it was designed '
 'by David Walker of Liverpool and stands on the street line as the road curves round from Kerry Road towards the '
 'railway station, facing the travellers who came by the railway that carried its parcels. Its seven-bay front of '
 'brick and freestone rises three storeys with an attic, and the stepped gable in the middle carries the words '
 '‘Pryce Jones, Royal Welsh Warehouse’. Over the entrance the Royal Arms crest an open pediment, a figure of '
 'Industry with her daughters fills the space above the door, and pink marble columns stand on either side. On the '
 'pilasters are medallions recalling the exhibitions where Newtown flannel won its prizes, among them Philadelphia '
 'in 1876 and Vienna in 1873.[[cite:f24c-cadw-rww]]',
 'Inside, the building was as grand as its front. A fine imperial staircase climbs to the first and second floors, '
 'and on the first-floor landing a stained-glass window bears the Royal Arms, announcing to every customer the royal '
 'patronage of the house. The floors rest on beams carried by plain cast-iron columns, and iron sliding doors, put '
 'in against fire, divide the old building from the newer wings. Much of the original fitting '
 'survives.[[cite:f24c-cadw-rww]]',
 'It was built to send goods out as fast as possible. John Evans described it to the BBC as the Amazon warehouse of '
 'its day: it stood beside the station with its own railway siding, its own post office and even its own electrical '
 'generating machine to power the factory. Pryce Jones was a lover of new inventions; he is credited with the first '
 'telephone in Wales, joining his house to his factory, and the factory had a sprinkler system against fire. He even '
 'put a picture of the warehouse on tins of his Welsh Cream Toffees.[[cite:g33-bbc-ppj-2020]]',
 'The business kept outgrowing its home. The first building was enlarged in 1886–87, and in 1901 a great new wing of '
 'four storeys was raised towards Kerry Road. This wing held a post office of its own, to handle the immense volume '
 'of orders that came in from all over the world. It was decorated for the age that made the business: plaques with '
 'railway and steamship motifs on the corner, and the Royal Arms of the new king, Edward VII.[[cite:f24c-cadw-rww]]',
 'Opposite the warehouse, where Kerry Road meets the lane to the station, Pryce Jones built a factory in 1895, on '
 'the site of an earlier one. It is a tall building of red brick, five storeys with an attic, with the date 1895 on '
 'one of its gables and, over its corner doorway, a panel of dragons supporting the arms of Gwynedd. A bridge once '
 'crossed the road at third-floor level and joined it to the 1901 wing of the warehouse, linking the place where the '
 'goods were made with the place from which they were sent. In the Second World War the old factory served as an '
 'Admiralty victualling station, and later it became the home of the Agricultural Executive Committee and later of '
 'ADAS, the government’s farming advisers.[[cite:f24c-cadw-aghouse]] Both buildings still stand side by side in '
 'Newtown, the factory and the warehouse of the draper’s boy who sent the flannel of Y Drenewydd round the world.',
 'Cadw listed the warehouse at Grade II on 9 May 1988, on the same day as the old factory across the road, and Cadw recorded it still in use as a department store, more than a century after the first parcels left it for every corner of the world.[[cite:f24c-cadw-rww,f24c-cadw-aghouse]]',
 '## Sir Pryce',
 'Queen Victoria knighted him in her Jubilee Honours of 1887, and he took the name Pryce Pryce-Jones. He sat as '
 'Conservative Member of Parliament for the Montgomery Boroughs in 1885–86 and 1892–95, and was High Sheriff of the '
 'county in 1891.[[cite:pi-ppj-dwb]]',
 'It was a knighthood from one of his own customers: the queen who had worn Newtown flannel now made its maker Sir '
 'Pryce. He lived to the age of eighty-five.[[cite:g33-bbc-ppj-2020,pi-ppj-dwb]]',
 'His family carried the name further. Two of his sons played football for Wales.[[cite:g33-bbc-ppj-2020]] The '
 'business went on after him, through the hard years of the depression of the 1920s and 1930s, until it was taken '
 'over just before the Second World War.[[cite:g33-bbc-ppj-2020]]',
 'Sir Pryce Pryce-Jones died at Newtown on 11 January 1920 and was buried at Llanllwchaearn. The BBC has called him '
 'the mail-order pioneer who started a billion-pound industry.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020]]',
 '!! d27u-newtown',
 'So Newtown gave the world two of its great pioneers within a lifetime: Robert Owen, who showed how a factory could '
 'care for its workers, and Pryce Pryce-Jones, who showed how a shop could reach every home. Both came back to the '
 'town to die, and both lie in its churchyards, Owen in the old churchyard of the town and Sir Pryce at '
 'Llanllwchaearn.[[cite:pi-owen-dwb,pi-ppj-dwb]]',
 'The industry he began is now worth many billions of pounds; the BBC put the world’s mail-order trade at about £75 '
 'billion in 2020, and credited the draper of Newtown as its pioneer.[[cite:g33-bbc-ppj-2020]] Yet the beginning was '
 'simple: a boy who left school at twelve, a town of weavers, a railway line and a bundle of patterns sent out to '
 'the farms of the hills. From that, Pryce Pryce-Jones built a trade that reached queens and soldiers, the Congo and '
 'the outback, and his red-brick warehouse still stands over the station at Y Drenewydd, its Royal Arms and '
 'exhibition medals telling the story of the flannel that went round the world.'],
    cy=['Bu Syr Pryce Pryce-Jones, dilledydd o’r Drenewydd yn Sir Drefaldwyn, yn arloeswr byd ym maes archebu drwy’r post. '
 'Gyda’r post cenedlaethol newydd a’r rheilffordd anfonodd wlanen Gymreig enwog y Drenewydd at gwsmeriaid drwy’r '
 'byd, o fythynnod yn y bryniau i’r Frenhines Victoria a Florence Nightingale. Roedd ei gatalog yn 1861 ymhlith y '
 'cynharaf yn unman.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020,g41-bbc-legacies-ppj]]',
 '|| Ganed | 16 Hydref 1834, y Drenewydd',
 '|| Masnach | Dilledydd a gwerthwr gwlanen Gymreig',
 '|| Catalog cyntaf | 1861',
 '|| Y Warws Gymreig Frenhinol | Agorwyd 1879, ger gorsaf y Drenewydd',
 '|| Anrhydeddau | Marchog 1887; AS Bwrdeistrefi Maldwyn',
 '|| Bu farw | 11 Ionawr 1920, y Drenewydd',
 '## Y Drenewydd, Tref y Wlanen',
 'Sefydlwyd y Drenewydd i gymryd lle’r anheddiad o gwmpas castell Dolforwyn Llywelyn ap Gruffudd ar ôl 1277, a '
 'rhoddodd siarter Edward I yn 1279 farchnad wythnosol bob dydd Mawrth iddi, sy’n parhau hyd heddiw. Yn y bedwaredd '
 'ganrif ar bymtheg daeth yn ganolfan bwysig i wehyddu ar wŷdd llaw, ‘Leeds Cymru’ erbyn 1835, gyda’i phoblogaeth yn cynyddu bron bedair gwaith a Chyfnewidfa Wlanen yn cael ei chodi; mae Amgueddfa Wehyddu’r Drenewydd mewn bloc o '
 '1836, gydag ystafelloedd ffatri uwchben y tai. Yn 1838 cynhaliwyd y cyfarfod Siartaidd cyntaf yng Nghymru yno. '
 'Ganed Robert Owen yn y dref yn 1771.[[cite:g02-coflein-newtown,te-cadw-housing,pi-owen-dwb,pi-ppj-dwb]]',
 'Roedd y fasnach wehyddu wedi ail-lunio’r dref o fewn cof. Tyfodd ei phobl o 1,665 i 6,555 yn y deng mlynedd ar '
 'hugain hyd 1831; gorffennwyd y Bont Hir dros Hafren yn 1827 a dringodd strydoedd newydd y bryn ym Mhenygloddfa, '
 'lle codwyd blociau o dai brics gefn wrth gefn ag ystafelloedd ffatri uwch eu pennau i’r gwyddiau '
 'llaw.[[cite:te-cadw-housing,g02-coflein-newtown]]',
 '!! person-robert-owen',
 'Yr un ffordd y dechreuodd hanes Robert Owen ei hun. Fe’i ganed yn y Drenewydd ar 14 Mai 1771, yn fab i gyfrwywr a '
 'haearnwerthwr, a gadawodd gartref cyn ei fod yn ddeg oed i wasanaethu pedair blynedd yn brentis i ddilledydd yn '
 'Stamford. Aeth ymlaen i Fanceinion ac i felinau cotwm New Lanark yn yr Alban, lle gwnaeth ei waith ef yn arloeswr '
 'diwygio’r ffatrïoedd, yn dad cydweithrediad ac yn sylfaenydd ysgolion meithrin. Daeth adref i’r Drenewydd yn 1858 '
 'a bu farw yno ar 17 Tachwedd y flwyddyn honno, pan oedd Pryce Jones yn ddilledydd ifanc pedair ar hugain oed yn yr '
 'un dref; gorwedd yn yr hen fynwent, lle cododd y Mudiad Cydweithredol gofeb iddo yn 1902.[[cite:pi-owen-dwb]]',
 'Dyma’r dref y ganed Pryce Jones iddi, tref o wyddiau a gwehyddion, o Siartwyr a diwygwyr, ac o’r mawr Robert Owen, '
 'yr oedd yn perthyn iddo drwy ei fam. Roedd ei gwlanen, a wehyddid o wlân bryniau Maldwyn, eisoes yn adnabyddus '
 'ymhell y tu hwnt i Gymru, a hi fyddai ei wneuthuriad ef.[[cite:pi-ppj-dwb,g02-coflein-newtown]]',
 '## Bachgen y Dilledydd',
 'Ganed Pryce Jones ar 16 Hydref 1834 yn y Drenewydd, yn ail fab i William Jones, cyfreithiwr. Roedd tad ei fam yn '
 'gefnder i Robert Owen, diwygiwr cymdeithasol mawr y dref. Gadawodd yr ysgol yn ddeuddeg oed i’w brentisio gyda’r '
 'dilledydd John Davies yn y Drenewydd, a chymerodd y busnes drosodd tra oedd yn dal yn ei ugeiniau '
 'cynnar.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020]]',
 'Yn 1859 sefydlodd ei fusnes ei hun a phriododd Eleanor Rowley Morris. Yr un flwyddyn cyrhaeddodd y rheilffordd y '
 'dref.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020]]',
 'Y rheilffordd oedd yr allwedd. Cysylltodd y lein a gyrhaeddodd y Drenewydd yn 1859 hi â’r byd, a chwe blynedd wedi '
 'i’r rheilffyrdd ddod i ganolbarth Cymru cysylltwyd y dref â Llundain ar y trên. Dechreuodd Pryce Jones drwy anfon '
 'rhestrau prisiau at bobl yr ardal, fel na fyddai raid iddynt aros nes gallu dod i’r dref i brynu, a oedd yn haws '
 'ei ddweud na’i wneud yn y dyddiau hynny.[[cite:g33-bbc-ppj-2020]]',
 '## Gwlanen drwy’r Post',
 'Bu’r Drenewydd yn dref wlân ers tro, a’i gwlanen Gymreig oedd calon ei fasnach. Dechreuodd drwy anfon patrymau i '
 'fonedd yr ardal, yna rhestrau, ac yn y diwedd gatalogau printiedig i bobl o bob dosbarth, yn eu gwahodd i archebu '
 'drwy’r post. Âi ei nwyddau allan gyda’r post parseli a’r '
 'rheilffordd.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj,g33-bbc-ppj-2020]]',
 'Roedd yn ffordd newydd o siopa. Gallai ffermwyr a theuluoedd yn y bryniau, a oedd yn rhy bell neu’n rhy brysur i '
 'ddod i’r dref, ddewis eu brethyn gartref a’i gael wedi’i ddanfon. Yn Lloegr gallai addo danfon '
 'drannoeth.[[cite:g41-bbc-legacies-ppj]]',
 'Gwneuthurwyr gwlân yr ardal a wnâi’r wlanen ei hun, ac ar y dechrau âi’r archebion allan ar y goets fawr; yna '
 'cymerodd y trenau drosodd, a gallai gwraig fferm mewn cwm unig siopa mor hawdd â bonesig yn y '
 'dref.[[cite:g41-bbc-legacies-ppj]]',
 'Credir mai ei gatalog yn 1861 oedd y catalog archebu drwy’r post cyntaf yn y byd. Cynigiai’r ffasiynau diweddaraf, '
 'o flwmers i siwt dri darn, ac aeth allan at gwsmeriaid ar draws Prydain ac ymhell y tu hwnt. Dywedodd John Evans, '
 'curadur Amgueddfa Tecstilau’r Drenewydd, wrth y BBC ei fod eisoes yn anfon samplau o’i wlanen at ei gwsmeriaid '
 'gorau, a phan ddaeth y post parseli, ffynnodd y busnes; roedd ei gerbydau rheilffordd hyd yn oed yn dwyn ei lifrai '
 'ei hun, cyn y Post Brenhinol.[[cite:g33-bbc-ppj-2020]]',
 '## Cwsmeriaid ar Draws y Byd',
 'O ddechrau’r 1860au arddangosodd wlanen y Drenewydd yn yr Eisteddfod Genedlaethol ac mewn arddangosfeydd mawr ym '
 'Mharis, Brwsel, Berlin, Fienna, Melbourne a Philadelphia, gan ennill llawer o wobrau a llawer o archebion. Erbyn '
 '1880 roedd ganddo dros gan mil o gwsmeriaid, ac ymhen amser hawliai dros dri chan mil drwy’r byd, yn eu plith y '
 'Frenhines Victoria, Florence Nightingale a bron pob llys brenhinol yn '
 'Ewrop.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj]]',
 'Gwnaeth ddefnydd helaeth o’r rheilffyrdd, gan adeiladu ei system post parseli ei hun a chynghori’r llywodraeth ar '
 'Ddeddf Parseli’r Post 1882. Rhoddodd Rheilffordd y London and North Western dair fan parseli iddo i ddanfon bob '
 'dydd ar y lein o’r Drenewydd i Euston yn Llundain.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj]]',
 'Gofalai’n dda am ei gwsmeriaid gorau. Hoffai Florence Nightingale ei nwyddau gymaint nes iddo enwi lled arbennig o '
 'wlanen ar ei hôl, gwlanen Florence Nightingale, ac roedd y Frenhines Victoria yn gwsmer cynnar. Erbyn yr 1870au '
 'roedd yn dilladu’r rhan fwyaf o bennau coronog Ewrop, teuluoedd brenhinol Awstria, Denmarc, yr Almaen, yr Eidal a '
 'Rwsia yn eu plith, ac yn anfon gwlanen cyn belled â’r Unol Daleithiau ac Awstralia.[[cite:g33-bbc-ppj-2020]]',
 'Cariodd yr arddangosfeydd mawr enw’r Drenewydd o amgylch y byd, a daeth y medalau adref gydag ef. Cedwir heddiw un '
 'a enillwyd yn ffair fasnach Fienna yn 1873, a chofir Fienna a Philadelphia, lle bu’n arddangos yn 1876, yn y '
 'medaliynau ar flaen ei warws.[[cite:g33-bbc-ppj-2020,f24c-cadw-rww]]',
 'Erbyn 1880 roedd ei enw’n ddigon adnabyddus i The Biograph, cylchgrawn bywydau’r enwog, roi lle iddo yn eu '
 'plith.[[cite:pi-ppj-dwb]] Roedd wedi codi, fel y dywedodd y BBC wedyn, rywbeth tebyg i siop ar-lein heddiw, nid '
 'mewn dinas fawr na chanolfan masnach y byd ond yn nhref farchnad sir wledig yng nghanolbarth '
 'Cymru.[[cite:g33-bbc-ppj-2020]]',
 '## Ryg yr Euklisia',
 'Roedd yn ddyfeisiwr hefyd. Yn 1876 patentodd ryg yr Euklisia, a ddisgrifiwyd fel sach gysgu gyntaf y byd, ac enillodd archeb am 60,000 ohonynt gan fyddin Rwsia.[[cite:g33-bbc-euklisia]]',
 'Mae Amgueddfa Tecstilau’r Drenewydd yn galw ryg yr Euklisia yn sach gysgu gyntaf y byd i’w gwneud i’w gwerthu. Ryg '
 'wedi’i blygu ydoedd yn hytrach na sach, yn drwchus ac yn gynnes, â chlymau i’w ddal ynghyd a gobennydd wedi’i wnïo '
 'ynddo, wedi’i leinio â rwber a’i chwythu i fyny ag aer.[[cite:d27u7-ntm-euklisia]]',
 'Roedd y Rwsiaid wedi bod eisiau’r rygiau ar gyfer eu rhyfel yn erbyn byddin Twrci, ond yn 1877, wedi i warchae Pleven ddod i ben â gorchfygiad i Dwrci, nid oedd eu hangen arnynt mwyach a chanslwyd yr archeb. Gadawodd hynny ryw 17,000 o rygiau ar ei ddwylo, a gwerthodd hwy gartref a thramor; mae cofnodion yn dangos y ryg ar waith yn y Congo ac yng nghefn gwlad Awstralia.[[cite:d27u7-ntm-euklisia]]',
 'Dangosodd y ryg yn Arddangosfa Paris 1878, lle’r enwodd y catalog Prydeinig ‘Jones, Pryce: gwneuthurwr a '
 'dyfeisiwr, y Drenewydd, Sir Drefaldwyn’, gyda’i wlanen Gymreig, ei siolau, ei frethyn a’i ‘flancedi Euklisia '
 'patent i’r fyddin, y gwersyll a theithio’. Adroddodd papur newydd y dydd sut y daliodd sylw Tywysog Cymru, Edward '
 'VII wedyn, am beth amser drwy orwedd ar y llawr wedi’i lapio yn ei ryg. Nid oes ryg wedi goroesi heddiw, ond '
 'trefnodd ymchwilwyr cyfres BBC Cymru Wales and the History of the World i gopi gael ei wneud o’r patent gwreiddiol '
 'gan Jane Beck, arbenigwraig ar hen frethyn o Dregaron, ac fe’i cedwir yn Amgueddfa Tecstilau’r '
 'Drenewydd.[[cite:d27u7-ntm-euklisia]]',
 '## Y Royal Welsh Warehouse',
 'Yn 1879 agorodd Warws Gymreig Frenhinol newydd ysblennydd ger gorsaf y Drenewydd, a gafodd ymhen amser ei swyddfa '
 'bost ei hun. Mae’n dal i sefyll yn y dref heddiw, gyda cherfiadau sy’n cofio’r Frenhines Victoria a’i wobrau yn yr '
 'arddangosfeydd.[[cite:pi-ppj-dwb,g41-bbc-legacies-ppj,g33-bbc-ppj-2020]]',
 'Hen enw yn ei fusnes oedd hwn. Roedd wedi galw ei siop ddillad newydd yn Royal Welsh Warehouse mor gynnar â 1859, '
 'ac ugain mlynedd wedyn rhoddodd yr enw i’r adeilad mawr a gododd wrth y lein.[[cite:g33-bbc-ppj-2020]]',
 'Codwyd y Royal Welsh Warehouse a agorodd Pryce Jones yn 1879 i’w weld. Cofnoda Cadw mai David Walker o Lerpwl a’i '
 'cynlluniodd a’i fod yn sefyll ar linell y stryd wrth i’r ffordd droi o Heol Ceri tua’r orsaf, yn wynebu’r teithwyr '
 'a ddeuai ar y rheilffordd a gludai ei barseli. Mae ei ffrynt saith rhan o frics a charreg nadd yn codi dri llawr a '
 'chroglofft, ac mae’r talcen grisiog yn y canol yn dwyn y geiriau ‘Pryce Jones, Royal Welsh Warehouse’. Uwchben y '
 'fynedfa mae’r Arfau Brenhinol yn coroni pediment agored, ffigur Diwydiant a’i merched sy’n llenwi’r gofod uwch y '
 'drws, a cholofnau o farmor pinc bob ochr. Ar y pilastrau mae medalau sy’n cofio’r arddangosfeydd lle enillodd '
 'gwlanen y Drenewydd ei gwobrau, yn eu plith Philadelphia yn 1876 a Fienna yn 1873.[[cite:f24c-cadw-rww]]',
 'Y tu mewn roedd yr adeilad yr un mor fawreddog â’i ffrynt. Mae grisiau imperial gwych yn dringo i’r llawr cyntaf '
 'a’r ail, ac ar ben y grisiau ar y llawr cyntaf mae ffenestr wydr lliw yn dwyn yr Arfau Brenhinol, gan gyhoeddi i '
 'bob cwsmer nawdd brenhinol y tŷ. Gorwedd y lloriau ar drawstiau a gynhelir gan golofnau haearn bwrw plaen, ac mae '
 'drysau llithro haearn, a osodwyd rhag tân, yn rhannu’r hen adeilad oddi wrth yr adenydd newydd. Mae llawer o’r '
 'gosodiadau gwreiddiol wedi goroesi.[[cite:f24c-cadw-rww]]',
 'Fe’i codwyd i anfon nwyddau allan cyn gynted â phosibl. Disgrifiodd John Evans hi wrth y BBC fel warws Amazon ei '
 'dydd: safai wrth yr orsaf â’i seidin rheilffordd ei hun, ei swyddfa bost ei hun a hyd yn oed ei pheiriant '
 'cynhyrchu trydan ei hun i yrru’r ffatri. Roedd Pryce Jones yn hoff o ddyfeisiadau newydd; caiff y clod am y ffôn '
 'cyntaf yng Nghymru, yn cysylltu ei dŷ â’i ffatri, ac roedd gan y ffatri system chwistrellu rhag tân. Rhoddodd hyd '
 'yn oed lun o’r warws ar duniau ei Welsh Cream Toffees.[[cite:g33-bbc-ppj-2020]]',
 'Roedd y busnes yn dal i dyfu’n rhy fawr i’w gartref. Helaethwyd yr adeilad cyntaf yn 1886–87, ac yn 1901 codwyd '
 'adain fawr newydd bedwar llawr tuag at Heol Ceri. Roedd swyddfa bost ei hun yn yr adain hon, i drin y llif enfawr '
 'o archebion a ddeuai o bob rhan o’r byd. Fe’i haddurnwyd i’r oes a wnaeth y busnes: placiau â lluniau rheilffordd '
 'ac agerlong ar y gornel, ac Arfau Brenhinol y brenin newydd, Edward VII.[[cite:f24c-cadw-rww]]',
 'Gyferbyn â’r warws, lle mae Heol Ceri’n cwrdd â’r lôn i’r orsaf, cododd Pryce Jones ffatri yn 1895, ar safle un '
 'gynharach. Adeilad tal o frics coch ydyw, pum llawr a chroglofft, a’r dyddiad 1895 ar un o’i dalcenni ac, uwch '
 'drws y gornel, banel o ddreigiau’n cynnal arfau Gwynedd. Croesai pont y ffordd ar y trydydd llawr gan ei chysylltu '
 'ag adain 1901 y warws, gan gysylltu’r man lle gwnaed y nwyddau â’r man yr anfonid hwy ohono. Yn yr Ail Ryfel Byd '
 'bu’r hen ffatri’n ganolfan gyflenwi bwyd i’r Morlys, ac yn ddiweddarach daeth yn gartref i’r Pwyllgor Gweithredol Amaethyddol '
 'ac wedyn i ADAS, cynghorwyr ffermio’r llywodraeth.[[cite:f24c-cadw-aghouse]] Saif y ddau adeilad ochr yn ochr yn y '
 'Drenewydd o hyd, ffatri a warws y bachgen o siop ddillad a anfonodd wlanen y Drenewydd o amgylch y byd.',
 'Rhestrodd Cadw’r warws ar Radd II ar 9 Mai 1988, ar yr un diwrnod â’r hen ffatri dros y ffordd, a chofnododd Cadw ei fod yn dal i gael ei ddefnyddio fel siop adrannol, fwy na chanrif wedi i’r parseli cyntaf ei adael am bob cwr o’r byd.[[cite:f24c-cadw-rww,f24c-cadw-aghouse]]',
 '## Syr Pryce',
 'Urddodd y Frenhines Victoria ef yn farchog yn ei Hanrhydeddau Jiwbilî yn 1887, a chymerodd yr enw Pryce '
 'Pryce-Jones. Bu’n Aelod Seneddol Ceidwadol dros Fwrdeistrefi Maldwyn yn 1885–86 ac 1892–95, ac yn Uchel Siryf y '
 'sir yn 1891.[[cite:pi-ppj-dwb]]',
 'Urdd marchog gan un o’i gwsmeriaid ei hun ydoedd: gwnaeth y frenhines a wisgodd wlanen y Drenewydd ei gwneuthurwr '
 'yn Syr Pryce. Bu fyw nes ei fod yn bump a phedwar ugain oed.[[cite:g33-bbc-ppj-2020,pi-ppj-dwb]]',
 'Cariodd ei deulu’r enw ymhellach. Chwaraeodd dau o’i feibion bêl-droed dros Gymru.[[cite:g33-bbc-ppj-2020]] Aeth y '
 'busnes yn ei flaen ar ei ôl, drwy flynyddoedd caled dirwasgiad y 1920au a’r 1930au, nes iddo gael ei gymryd '
 'drosodd ychydig cyn yr Ail Ryfel Byd.[[cite:g33-bbc-ppj-2020]]',
 'Bu farw Syr Pryce Pryce-Jones yn y Drenewydd ar 11 Ionawr 1920 a’i gladdu yn Llanllwchaearn. Galwodd y BBC ef yr '
 'arloeswr archebu drwy’r post a ddechreuodd ddiwydiant gwerth biliwn o '
 'bunnoedd.[[cite:pi-ppj-dwb,g33-bbc-ppj-2020]]',
 '!! d27u-newtown',
 'Felly rhoddodd y Drenewydd i’r byd ddau o’i arloeswyr mawr o fewn un oes: Robert Owen, a ddangosodd sut y gallai '
 'ffatri ofalu am ei gweithwyr, a Pryce Pryce-Jones, a ddangosodd sut y gallai siop gyrraedd pob cartref. Daeth y '
 'ddau yn ôl i’r dref i farw, ac mae’r ddau yn gorwedd yn ei mynwentydd, Owen yn hen fynwent y dref a Syr Pryce yn '
 'Llanllwchaearn.[[cite:pi-owen-dwb,pi-ppj-dwb]]',
 'Mae’r diwydiant a ddechreuodd werth biliynau lawer o bunnoedd erbyn hyn; rhoddodd y BBC fasnach archebu drwy’r '
 'post y byd ar tua £75 biliwn yn 2020, a rhoi’r clod i ddilledydd y Drenewydd fel ei '
 'harloeswr.[[cite:g33-bbc-ppj-2020]] Eto syml oedd y dechrau: bachgen a adawodd yr ysgol yn ddeuddeg oed, tref o '
 'wehyddion, lein reilffordd a bwndel o samplau a anfonwyd at ffermydd y bryniau. O hynny adeiladodd Pryce '
 'Pryce-Jones fasnach a gyrhaeddodd freninesau a milwyr, y Congo a chefn gwlad Awstralia, ac mae ei warws o frics '
 'coch yn sefyll o hyd uwchlaw’r orsaf yn y Drenewydd, a’i Harfbais Frenhinol a’i medalau arddangos yn adrodd hanes '
 'y wlanen a aeth o amgylch y byd.'],
)

WOVEN["person:llywelyn-sion"] = dict(
    en=['Llywelyn Siôn of Llangewydd was a poet, a farmer, a crier of the court and, above all, the greatest professional '
 'copyist of his age. He was one of the leading figures in the lively literary world of Glamorgan in the second half '
 'of the sixteenth century, and thanks to his pen a great part of the poetry of that world survives.[[cite:ls-dwb]]',
 '|| Born | Llangewydd, in the parish of Laleston near Bridgend, 1540',
 '|| Trade | Poet, farmer, crier in the courts, copyist of manuscripts',
 '|| Teachers | Thomas Llywelyn of Rhegoes and Meurig Dafydd of Llanisan, in Barddas',
 '|| Manuscripts | Thirteen in his own hand still survive',
 '|| Died | About 1615; other papers give 1616 or 1617',
 '## Llangewydd and the Bards of Glamorgan',
 'He was born in 1540 at Llangewydd, a farm in the parish of Laleston, Trelales in Welsh, near '
 'Bridgend.[[cite:ls-dwb]] It was a good time and place to be a poet. The Vale of Glamorgan was full of gentry '
 'houses that still kept bards, and its poets met, taught one another and argued in verse.',
 'Llangewydd was old ground. Its church of Saint Cewydd stood to the north of Laleston and lies in ruins today; its '
 'successor is the church of Saint David in Laleston itself, on a rise above the village street, whose nave and '
 'chancel were built in the late thirteenth and fourteenth centuries and whose tower and porch are late medieval. '
 'In 1180 William, Earl of Gloucester, granted the land to William Lageles. John Prichard restored the church in 1871, and its walls carry many engraved monuments of the seventeenth '
 'and eighteenth centuries to the Bennett family of Laleston House.[[cite:d27u7-cadw-laleston]]',
 '!! laleston',
 'The memoir of him in Barddas says that he learned his craft at the usual age from two bards of the chair of '
 'Glamorgan, Thomas Llywelyn of Rhegoes and Meurig Dafydd of Llanisan, who presided in the chair in 1560. It praises '
 'his own poems for their strong and lofty thought, clothed in pure, correct and elegant '
 'Welsh.[[cite:ls-barddas-memoir]]',
 '> His numerous compositions show him to be a poet of vigorous and lofty thoughts, which he, moreover, clothed in '
 'pure, correct, and elegant language. | Barddas, 1862',
 'Barddas sets him in a long line of masters and pupils of the chair of Glamorgan. Among the pupils of Lewys '
 'Morganwg, set down at 1520, it names Meurig Dafydd, who died in 1600, Dafydd Benwyn, Llywelyn Siôn of Llangewydd '
 'and Thomas Llywelyn of Rhegoes, and among those of Dafydd Benwyn it names Llywelyn Siôn again, with Siôn Mawddwy '
 'and Dafydd Llwyd Mathew. In the same table Llywelyn Siôn stands as master in his turn, set down at 1580, with the '
 'note that he died in 1616.[[cite:ls-barddas-preface]]',
 'The chair met in holy places. Barddas records that the chair of Glamorgan was held at Easter in one of the chapter '
 'houses of Llandaff, Margam or Neath, or in the church of Llanilltud; at Whitsun, among other places, in the church '
 'of Pentyrch; and on the feast of Saint John the Baptist in the church of Llancarfan and in the monastery of '
 'Penrhys. The chair of Tir Iarll met in turn in the churches of Betws and Llangynwyd.[[cite:ls-barddas-preface]]',
 'Barddas also says that the chair of Glamorgan held within it the Chair of Baptism, in which no one might be a '
 'teacher who was not baptized and devoted to the faith in Christ, and that priests of the Church were among its '
 'bards, Thomas Roberts and S. Jones of Bryn Llywarch about 1680 among them.[[cite:ls-barddas-preface]]',
 '## Farmer, Crier and Scribe',
 'Poetry alone did not keep a man in sixteenth-century Glamorgan, and Llywelyn had other callings besides the bardic '
 'chair.',
 'Llywelyn farmed his land, and for a time he served as crier in the courts of law.[[cite:ls-dwb]] Barddas gathers '
 'this from the cywyddau that passed between him and his fellow poet Siôn Mawddwy, and tells how the post brought '
 'him into the company of the gentry of the county, who welcomed him into their houses and opened their libraries to '
 'him.[[cite:ls-barddas-memoir]]',
 'Sir Edward Mansel of Margam, in his account of the conquest of Glamorgan written about 1591, '
 'spoke of “Lewelyn John” as a careful and respected writer. Siôn Bradford, a Glamorgan bard of the eighteenth century, described him as a man who did well in the world by selling copies of manuscripts, in poetry and prose, and who won the respect of '
 'every class of people by it.[[cite:ls-barddas-memoir]]',
 'Sir Edward Mansel was himself, the memoir adds, a diligent collector of old Welsh manuscripts, and the two men '
 'shared a love of the records of the county’s past.[[cite:ls-barddas-memoir]]',
 'Taliesin Williams, the son of Iolo Morganwg, who drew on old manuscripts, added that Llywelyn was an antiquary of '
 'great research and ability, as well as a poet.[[cite:ls-barddas-memoir]]',
 '## The Library of Raglan',
 'The greatest of the libraries open to him lay outside Glamorgan, in the castle of the Herberts in Gwent, where the '
 'earls of Pembroke had gathered the books of the old poets of Wales.',
 'Siôn Bradford said that Llywelyn was held in high regard at Raglan Castle, and that he copied most of his writings '
 'there, from the great library of Welsh manuscripts gathered at Raglan, which was later lost to fire in the time of '
 'Oliver Cromwell.[[cite:ls-barddas-memoir]]',
 '!! place-rhaglan',
 'In a passage of Barddas Llywelyn himself thanks “the lord William Herbert, earl of Pembroke” for leave to copy '
 'from the old and rare books in the castle, and he names the books he used: those of Taliesin, Edeyrn Dafod Aur, '
 'Einion Offeiriad, Dafydd Ddu Hiraddug, Siôn Cent, Rhys Goch and '
 'others.[[cite:ls-barddas-memoir,ls-barddas-preface]]',
 'Barddas calls William Herbert, Earl of Pembroke, the great patron of Welsh literature and the founder of the '
 'celebrated library of Welsh manuscripts at Raglan, and it records that a gorsedd was held under his care in 1570 '
 'to bring the old collections of the bards together. Besides the books named above, Llywelyn’s own list adds those '
 'of Ionas Mynyw and Cwtta Cyfarwydd.[[cite:ls-barddas-preface]]',
 '## The Greatest Copyist of His Age',
 'What he learned in those houses and libraries went into his own books, written out in a clear and steady hand.',
 'Copying was his trade. He did not copy as much as John Jones of Gellilyfdy or Robert Vaughan of Hengwrt, but his '
 'books are far more orderly, and he kept clear of the whims of spelling and taste of his day. Thirteen of his '
 'manuscripts still survive: seven of cywyddau and awdlau, one of cwndidau, one of genealogies and four of '
 'prose.[[cite:ls-dwb]]',
 'His busiest years as a copyist were from 1585 to 1595, his golden age 1595 to 1600, and from 1600 to 1613 came his '
 'most important work, the long narrow books: the Long Book of Shrewsbury, the Long Book of Llywarch Reynolds and '
 'the Long Book of Llanharan.[[cite:ls-dwb]] At one point in the Long Book of Llanharan he signed off and the hand '
 'of his pupil takes over.[[cite:ls-barddas-memoir]]',
 '> Fy llaw i, Llywelyn Sion, o Langewydd, hyd ymma, Tach. y 27. 1613. (My hand, Llywelyn Siôn of Llangewydd, up to '
 'here, 27 November 1613.) | The Long Book of Llanharan, in Barddas, 1862',
 'Through his work the poems of the lesser bards of Glamorgan in the later sixteenth century were kept in fairly '
 'full collections, side by side with the poetry of the rest of Wales.[[cite:ls-dwb]]',
 '## The Cwndidau and the Old Prose',
 'His copying reached beyond the strict-metre poems of the gentry, to the songs of the people and the prose of the '
 'old books.',
 'In his hand, in Llanover manuscript B 9, is the fullest collection of cwndidau, the carols and religious songs in '
 'the free metres that the people of Glamorgan sang. It is the chief source for the history of the cwndid and for '
 'the growth of the free-metre poetry of the county in the sixteenth century.[[cite:ls-dwb]]',
 'His prose books matter just as much. His copy of the Drych Cristnogawl of Gruffydd Robert, the Welsh scholar in '
 'Milan, is the only complete copy of all three parts of the book to survive, and it is kept in Cardiff as Singleton '
 'manuscript 1. In Llanover manuscript B 17 is his text of Chwedl Seith Doethon Rufain, the account of the Seven '
 'Sages of Rome, quite different from the nine other copies that survive, and the only Welsh copy of the Gesta '
 'Romanorum, the medieval book of stories of the Romans, is in his writing.[[cite:ls-dwb]]',
 'Together, his books of poetry, carols, genealogy and prose hold the whole range of Welsh learning as it lived in '
 'Glamorgan in his time, from the strict-metre praise of the gentry to the songs of the parish and the stories read '
 'by the fireside.[[cite:ls-dwb]]',
 'Those books still stand on the shelves of the great libraries, among them the Llanover manuscripts B 9 and B 17 '
 'and the Singleton manuscript 1 at Cardiff, each one written out by the same patient hand from '
 'Llangewydd.[[cite:ls-dwb]]',
 '## The Lore of the Bards, in Iolo’s Account',
 'Two centuries after his death his name rose again, in the pages of Iolo Morganwg, and Iolo’s son Taliesin and the '
 'editor John Williams ab Ithel carried it on into Barddas.',
 'To Iolo Morganwg, the great bard of Glamorgan two centuries later, Llywelyn Siôn was the genius who set the '
 'Mysteries of the Bards of the Isle of Britain in order.[[cite:ls-dwb]] In Iolo’s account, a gorsedd held by Sir '
 'Edward Lewis of the Van about 1580 gave its sanction to “the arrangement of the venerable Llywelyn Sion of Llangewydd”, and Llywelyn presided in the chair of Glamorgan that '
 'year.[[cite:ls-barddas-preface,ls-barddas-memoir]]',
 'In his Poems, Lyric and Pastoral of 1794 Iolo printed triads of the bards “from a manuscript collection, by '
 'Llywelyn Sion, a Bard of Glamorgan”, and said that the original was kept by Richard Bradford of Betws, near '
 'Bridgend.[[cite:ls-barddas-preface]] Iolo also printed Cyfrinach Beirdd Ynys Prydain, the treatise on Welsh metre '
 'that Barddas calls part of Llywelyn’s collection, and when Iolo’s papers came out as Barddas in 1862, its editor '
 'John Williams ab Ithel wrote that the collection was made “principally” by Llywelyn '
 'Siôn.[[cite:ls-barddas-memoir,ls-barddas-preface]]',
 'Many of the documents printed in Barddas say that they were taken from the books of the bards of earlier days, '
 'Trahaearn Brydydd Mawr, Hywel Swrdwal and his son Ieuan, Llawdden, Gwilym Tew, Rhys Brydydd, Rhys Brychan, Lewys '
 'Morganwg, Dafydd Benwyn, Dafydd Llwyd Mathew, Siôn Philip and Antoni Powel, and above all from the books of '
 'Llywelyn Siôn, bards who flourished from the fourteenth century to the seventeenth.[[cite:ls-barddas-preface]]',
 'Barddas gives him words on the Coelbren y Beirdd, the alphabet of the bards cut on wood, which is told in its own '
 'long read: many besides the poets, he says, knew the Coelbren until within living memory, and many kept their '
 'household accounts on wood, cut with a knife.[[cite:barddas-1862]] Watkin Powell said that Llywelyn wrote a book '
 'of the knowledge of the old Cymry, on their poetry, genealogy, medicine, farming, law and crafts, and sent it to '
 'London to be printed, but he died in the meantime and the book was lost.[[cite:ls-barddas-memoir]]',
 'The memoir in Barddas gives the lost book its title, Atgofion Gwybodau yr Hen Gymry, ‘Memorials of the Knowledge '
 'of the Old Cymry’, and adds memorials and chemistry to the subjects it covered. Watkin Powell, who told of it, was '
 'himself named in Barddas among the pupils of Llywelyn.[[cite:ls-barddas-memoir]]',
 'Later scholars, G. J. Williams among them, honour Llywelyn above all for the manuscripts in his own hand.[[cite:ls-dwb]]',
 '## His Books Passed On',
 'Siôn Bradford described him as an excellent teacher of many poets and scholars of his day. Some englynion of his '
 'tell that, when he was far on in years, he gave his books to his young pupil Edward Dafydd of Margam, and it is '
 'Edward’s hand that follows his in the Long Book of Llanharan.[[cite:ls-barddas-memoir]] One paper gives his death '
 'in 1615, others in 1616 or 1617.[[cite:ls-barddas-memoir]]',
 'His pupils carried his work on. The table in Barddas names among them Watcyn Powel, Ieuan Thomas, Meilir Mathew, '
 'Dafydd ab Dafydd Mathew, Dafydd Edward of Margam and Edward Dafydd of Margam.[[cite:ls-barddas-preface]]',
 'Edward Dafydd, born about 1600, became the most prominent of the Glamorgan bards of the seventeenth century, and '
 'the last of them to live by his craft. A cywydd of his from 1623 survives; he sang awdlau and cywyddau to the '
 'gentry of Glamorgan, and only rarely went as a wandering bard into the neighbouring counties; his poems show that '
 'he had inherited the old lore of the bards, their rules of verse, their old vocabulary and their store of stories. '
 'Iolo Morganwg said that his bardic teacher was Llywelyn Siôn, of the neighbouring parish of '
 'Laleston.[[cite:d27u7-dwb-edwdafydd]]',
 'The memory of Llywelyn was kept in Glamorgan by a chain of teachers and pupils. Siôn Bradford, whose words about '
 'him the memoir quotes, was the son of a Richard Bradford of Y Pandy, Betws Tir Iarll, and a collector of '
 'manuscripts and a leading figure in the literary revival of upper Glamorgan in the eighteenth century; Iolo '
 'Morganwg was one of his pupils.[[cite:lr-gjg-bra,ls-barddas-memoir]]',
 'In Iolo’s account the work went on after Llywelyn’s death: Edward Dafydd of Margam made a complete revision of the '
 'earlier collections, which received the sanction of a gorsedd held at Beaupré in 1681 under Sir Richard Basset. '
 'Part of that collection, Cyfrinach Beirdd Ynys Prydain, the treatise on the old Welsh metres, was published by Iolo’s son '
 'Taliesin Williams in 1829.[[cite:ls-barddas-preface]]',
 'He lived in an age when the old manuscripts of Wales were being scattered and destroyed. His books give the '
 'fullest picture of the living literary world of Glamorgan in his time, and through his work many treasures of '
 'Welsh literature were kept safe.[[cite:ls-dwb]]',
 'So the farmer of Llangewydd, the crier of the courts and the guest of Raglan, became one of the great keepers of '
 'Welsh literature. The cwndidau of the Glamorgan parishes, the cywyddau of its poets, the stories of the Seven '
 'Sages and the Gesta Romanorum, and the long narrow books of Shrewsbury, Llywarch Reynolds and Llanharan all passed '
 'through his hands, and through his pupils the craft of the bards of Glamorgan lived on into the seventeenth '
 'century, until Iolo Morganwg took up the story again.'],
    cy=['Roedd Llywelyn Siôn o Langewydd yn fardd, yn amaethwr, yn grïwr llys ac, yn anad dim, yn gopïwr proffesiynol mwyaf '
 'ei oes. Roedd yn un o brif ffigurau bywyd llenyddol effro Morgannwg yn ail hanner yr unfed ganrif ar bymtheg, a '
 'diolch i’w bin ef y goroesodd rhan fawr o farddoniaeth y byd hwnnw.[[cite:ls-dwb]]',
 '|| Ganwyd | Llangewydd, ym mhlwyf Trelales ger Pen-y-bont ar Ogwr, 1540',
 '|| Crefft | Bardd, amaethwr, crïwr mewn llys barn, copïwr llawysgrifau',
 '|| Athrawon | Thomas Llywelyn o Regoes a Meurig Dafydd o Lanisien, yn Barddas',
 '|| Llawysgrifau | Erys tair ar ddeg yn ei law ei hun',
 '|| Bu farw | Tua 1615; mae papurau eraill yn rhoi 1616 neu 1617',
 '## Llangewydd a Beirdd Morgannwg',
 'Fe’i ganed yn 1540 yn Llangewydd, fferm ym mhlwyf Trelales ger Pen-y-bont ar Ogwr.[[cite:ls-dwb]] Roedd yn amser a '
 'lle da i fod yn fardd. Roedd Bro Morgannwg yn llawn o dai bonedd a gadwai feirdd o hyd, a byddai ei beirdd yn '
 'cyfarfod, yn dysgu ei gilydd ac yn ymryson ar gân.',
 'Hen dir oedd Llangewydd. Safai ei heglwys, eglwys Cewydd, i’r gogledd o Drelales ac mae’n adfail heddiw; ei '
 'holynydd yw eglwys Dewi Sant yn Nhrelales ei hun, ar godiad tir uwchlaw stryd y pentref, a chodwyd ei chorff a’i '
 'changell yn niwedd y drydedd ganrif ar ddeg a’r bedwaredd ganrif ar ddeg, a’i thŵr a’i chyntedd yn niwedd yr '
 'Oesoedd Canol. Yn 1180 rhoddodd William, Iarll Caerloyw, y tir i William Lageles. Adferodd John Prichard yr eglwys yn 1871, ac mae ei muriau’n dwyn llawer o gofebau wedi’u hysgythru o’r '
 'ail ganrif ar bymtheg a’r ddeunawfed ganrif i deulu Bennett o Laleston House.[[cite:d27u7-cadw-laleston]]',
 '!! laleston',
 'Dywed y cofiant iddo yn Barddas iddo ddysgu ei grefft yn yr oed arferol gan ddau fardd o gadair Morgannwg, Thomas '
 'Llywelyn o Regoes a Meurig Dafydd o Lanisien, a fu’n llywyddu’r gadair yn 1560. Mae’n canmol ei gerddi ef am eu '
 'meddwl cryf ac aruchel, wedi’i wisgo mewn Cymraeg pur, cywir a chain.[[cite:ls-barddas-memoir]]',
 '> Dengys ei gyfansoddiadau niferus ei fod yn fardd o feddyliau grymus ac aruchel, a wisgodd, ar ben hynny, mewn '
 'iaith bur, gywir a chain. | Barddas, 1862',
 'Mae Barddas yn ei osod mewn llinach hir o feistri a disgyblion cadair Morgannwg. Ymhlith disgyblion Lewys '
 'Morganwg, wrth y flwyddyn 1520, mae’n enwi Meurig Dafydd, a fu farw yn 1600, Dafydd Benwyn, Llywelyn Siôn o '
 'Langewydd a Thomas Llywelyn o Regoes, ac ymhlith rhai Dafydd Benwyn mae’n enwi Llywelyn Siôn eto, gyda Siôn '
 'Mawddwy a Dafydd Llwyd Mathew. Yn yr un tabl saif Llywelyn Siôn yn feistr yn ei dro, wrth y flwyddyn 1580, gyda’r '
 'nodyn iddo farw yn 1616.[[cite:ls-barddas-preface]]',
 'Mewn mannau sanctaidd y cyfarfyddai’r gadair. Mae Barddas yn cofnodi y cynhelid cadair Morgannwg adeg y Pasg yn un '
 'o gabidyldai Llandaf, Margam neu Gastell-nedd, neu yn eglwys Llanilltud; adeg y Sulgwyn, ymhlith mannau eraill, yn '
 'eglwys Pentyrch; ac ar ŵyl Ioan Fedyddiwr yn eglwys Llancarfan ac ym mynachlog Penrhys. Cyfarfyddai cadair Tir '
 'Iarll bob yn ail yn eglwysi Betws a Llangynwyd.[[cite:ls-barddas-preface]]',
 'Dywed Barddas hefyd fod cadair Morgannwg yn cynnwys o’i mewn Gadair Bedydd, lle na châi neb fod yn athro heb ei '
 'fedyddio a’i gyflwyno i’r ffydd yng Nghrist, a bod offeiriaid yr Eglwys ymhlith ei beirdd, Thomas Roberts ac S. '
 'Jones o Fryn Llywarch tua 1680 yn eu plith.[[cite:ls-barddas-preface]]',
 '## Ffermwr, Crïwr ac Ysgrifydd',
 'Nid oedd barddoniaeth yn unig yn cynnal dyn ym Morgannwg yr unfed ganrif ar bymtheg, ac roedd gan Llywelyn '
 'alwedigaethau eraill heblaw’r gadair farddol.',
 'Roedd Llywelyn yn ffermio’i dir, ac am gyfnod bu’n grïwr mewn llysoedd barn.[[cite:ls-dwb]] Mae Barddas yn casglu '
 'hyn o’r cywyddau a fu rhyngddo a’i gyd-fardd Siôn Mawddwy, ac yn adrodd sut y daeth y swydd ag ef i gwmni bonedd y '
 'sir, a’i croesawai i’w tai ac agor eu llyfrgelloedd iddo.[[cite:ls-barddas-memoir]]',
 'Soniodd Syr Edward Mansel o Fargam, yn ei hanes am oresgyn Morgannwg a ysgrifennwyd tua 1591, am '
 '“Lewelyn John” fel ysgrifennwr gofalus ac uchel ei barch. Disgrifiodd Siôn Bradford, bardd o Forgannwg yn y ddeunawfed ganrif, ef fel gŵr a '
 'wnaeth yn dda yn y byd drwy werthu copïau o lawysgrifau, mewn barddoniaeth a rhyddiaith, ac a enillodd barch pob '
 'dosbarth o bobl drwy hynny.[[cite:ls-barddas-memoir]]',
 'Roedd Syr Edward Mansel ei hun, ychwanega’r cofiant, yn gasglwr diwyd hen lawysgrifau Cymraeg, ac roedd y ddau ŵr '
 'yn rhannu cariad at gofnodion gorffennol y sir.[[cite:ls-barddas-memoir]]',
 'Ychwanegodd Taliesin Williams, mab Iolo Morganwg, a dynnai ar hen lawysgrifau, fod Llywelyn yn hynafiaethydd o '
 'ymchwil a gallu mawr, yn ogystal â bod yn fardd.[[cite:ls-barddas-memoir]]',
 '## Llyfrgell Rhaglan',
 'Y fwyaf o’r llyfrgelloedd a oedd yn agored iddo oedd y tu allan i Forgannwg, yng nghastell yr Herbertiaid yng '
 'Ngwent, lle casglodd ieirll Penfro lyfrau hen feirdd Cymru.',
 'Dywedai Siôn Bradford fod Llywelyn yn uchel ei barch yng Nghastell Rhaglan, ac mai yno y copïodd y rhan fwyaf o’i '
 'ysgrifeniadau, o’r llyfrgell fawr o lawysgrifau Cymraeg a gasglwyd yn Rhaglan, a gollwyd wedyn i dân yn amser '
 'Oliver Cromwell.[[cite:ls-barddas-memoir]]',
 '!! place-rhaglan',
 'Mewn darn o Barddas mae Llywelyn ei hun yn diolch i’r “arglwydd William Herbert, iarll Penfro” am gael copïo o’r '
 'hen lyfrau prin yn y castell, ac mae’n enwi’r llyfrau a ddefnyddiodd: rhai Taliesin, Edeyrn Dafod Aur, Einion '
 'Offeiriad, Dafydd Ddu Hiraddug, Siôn Cent, Rhys Goch ac eraill.[[cite:ls-barddas-memoir,ls-barddas-preface]]',
 'Mae Barddas yn galw William Herbert, Iarll Penfro, yn noddwr mawr llenyddiaeth Gymraeg ac yn sylfaenydd llyfrgell '
 'enwog llawysgrifau Cymraeg Rhaglan, ac mae’n cofnodi y cynhaliwyd gorsedd dan ei nawdd yn 1570 i ddwyn hen '
 'gasgliadau’r beirdd ynghyd. Heblaw’r llyfrau a enwyd uchod, mae rhestr Llywelyn ei hun yn ychwanegu rhai Ionas '
 'Mynyw a Chwtta Cyfarwydd.[[cite:ls-barddas-preface]]',
 '## Copïydd Mwyaf ei Oes',
 'Aeth yr hyn a ddysgodd yn y tai a’r llyfrgelloedd hynny i’w lyfrau ei hun, wedi’u hysgrifennu mewn llaw glir a '
 'chyson.',
 'Copïo oedd ei grefft. Nid oedd yn copïo cymaint â John Jones o’r Gellilyfdy na Robert Vaughan o Hengwrt, ond mae '
 'llawer mwy o drefn ar ei lyfrau, a chadwodd yn glir o fympwyon orgraff a chwaeth ei ddydd. Erys tair ar ddeg o’i '
 'lawysgrifau: saith o gywyddau ac awdlau, un o gwndidau, un o achau a phedair o ryddiaith.[[cite:ls-dwb]]',
 'Ei flynyddoedd prysuraf fel copïwr oedd 1585 i 1595, ei oes aur 1595 i 1600, ac o 1600 i 1613 daeth ei waith '
 'pwysicaf, y llyfrau hirgul: Llyfr Hir Amwythig, Llyfr Hir Llywarch Reynolds a Llyfr Hir Llanharan.[[cite:ls-dwb]] '
 'Ar un man yn Llyfr Hir Llanharan rhoes ei enw a daw llaw ei ddisgybl yn ei le.[[cite:ls-barddas-memoir]]',
 '> Fy llaw i, Llywelyn Sion, o Langewydd, hyd ymma, Tach. y 27. 1613. | Llyfr Hir Llanharan, yn Barddas, 1862',
 'Trwy ei waith ef y cadwyd cerddi beirdd distadlaf Morgannwg yn hanner olaf yr unfed ganrif ar bymtheg mewn '
 'casgliadau pur gyflawn, ochr yn ochr â barddoniaeth gweddill Cymru.[[cite:ls-dwb]]',
 '## Y Cwndidau a’r Hen Ryddiaith',
 'Cyrhaeddai ei gopïo y tu hwnt i gerddi caeth yr uchelwyr, at ganeuon y bobl a rhyddiaith yr hen lyfrau.',
 'Yn ei law ef, yn llawysgrif Llanofer B 9, y ceir y casgliad cyflawnaf o gwndidau, y carolau a’r caneuon crefyddol '
 'yn y mesurau rhydd a ganai pobl Morgannwg. Dyma brif ffynhonnell hanes y cwndid a thwf canu rhydd y sir yn yr '
 'unfed ganrif ar bymtheg.[[cite:ls-dwb]]',
 'Mae ei lyfrau rhyddiaith yr un mor bwysig. Ei gopi ef o’r Drych Cristnogawl gan Gruffydd Robert, yr ysgolhaig '
 'Cymreig ym Milan, yw’r unig gopi cyflawn o dair rhan y llyfr a oroesodd, ac fe’i cedwir yng Nghaerdydd fel '
 'llawysgrif Singleton 1. Yn llawysgrif Llanofer B 17 mae ei destun o Chwedl Seith Doethon Rufain, sy’n gwbl wahanol '
 'i’r naw copi arall a oroesodd, ac yn ei ysgrifen ef y mae’r unig gopi Cymraeg o’r Gesta Romanorum, llyfr '
 'chwedlau’r Rhufeiniaid yr Oesoedd Canol.[[cite:ls-dwb]]',
 'Gyda’i gilydd, mae ei lyfrau o farddoniaeth, carolau, achau a rhyddiaith yn dal holl ystod dysg Gymraeg fel yr '
 'oedd yn fyw ym Morgannwg yn ei amser, o fawl caeth i’r uchelwyr i ganeuon y plwyf a’r straeon a ddarllenid wrth y '
 'tân.[[cite:ls-dwb]]',
 'Saif y llyfrau hynny o hyd ar silffoedd y llyfrgelloedd mawr, yn eu plith lawysgrifau Llanofer B 9 a B 17 a '
 'llawysgrif Singleton 1 yng Nghaerdydd, pob un wedi’i ysgrifennu gan yr un llaw amyneddgar o '
 'Langewydd.[[cite:ls-dwb]]',
 '## Dysg y Beirdd, yn ôl Iolo',
 'Ddwy ganrif wedi’i farw cododd ei enw eto, yn nhudalennau Iolo Morganwg, a chariodd Taliesin mab Iolo a’r golygydd '
 'John Williams ab Ithel ef ymlaen i Barddas.',
 'I Iolo Morganwg, bardd mawr Morgannwg ddwy ganrif yn ddiweddarach, Llywelyn Siôn oedd yr athrylith a roddodd drefn '
 'ar Gyfrinach Beirdd Ynys Prydain.[[cite:ls-dwb]] Yn ôl hanes Iolo, rhoddodd gorsedd a gynhaliwyd gan Syr Edward '
 'Lewis o’r Fan tua 1580 ei sêl ar “drefniant yr hybarch Llywelyn Siôn o Langewydd”, a Llywelyn a lywyddai gadair '
 'Morgannwg y flwyddyn honno.[[cite:ls-barddas-preface,ls-barddas-memoir]]',
 'Yn ei Poems, Lyric and Pastoral yn 1794 argraffodd Iolo drioedd y beirdd “o gasgliad llawysgrif gan Lywelyn Siôn, '
 'bardd o Forgannwg”, a dweud mai Richard Bradford o Fetws, ger Pen-y-bont ar Ogwr, a gadwai’r '
 'gwreiddiol.[[cite:ls-barddas-preface]] Argraffodd Iolo hefyd Gyfrinach Beirdd Ynys Prydain, y traethawd ar fesurau '
 'Cymraeg y mae Barddas yn ei alw’n rhan o gasgliad Llywelyn, a phan ddaeth papurau Iolo allan fel Barddas yn 1862, '
 'ysgrifennodd ei olygydd John Williams ab Ithel mai Llywelyn Siôn yn “bennaf” a wnaeth y '
 'casgliad.[[cite:ls-barddas-memoir,ls-barddas-preface]]',
 'Mae llawer o’r dogfennau a argraffwyd yn Barddas yn dweud iddynt gael eu codi o lyfrau beirdd y dyddiau gynt, '
 'Trahaearn Brydydd Mawr, Hywel Swrdwal a’i fab Ieuan, Llawdden, Gwilym Tew, Rhys Brydydd, Rhys Brychan, Lewys '
 'Morganwg, Dafydd Benwyn, Dafydd Llwyd Mathew, Siôn Philip ac Antoni Powel, ac yn anad dim o lyfrau Llywelyn Siôn, '
 'beirdd a flodeuodd o’r bedwaredd ganrif ar ddeg hyd yr ail ganrif ar bymtheg.[[cite:ls-barddas-preface]]',
 'Mae Barddas yn rhoi iddo eiriau am Goelbren y Beirdd, gwyddor y beirdd a dorrid ar bren, sy’n cael ei hadrodd yn '
 'ei herthygl hir ei hun: roedd llawer heblaw’r beirdd, meddai, yn gwybod y Goelbren hyd o fewn cof, a llawer yn '
 'cadw cyfrifon y tŷ ar bren, wedi’u torri â chyllell.[[cite:barddas-1862]] Dywedai Watcyn Powel i Lywelyn '
 'ysgrifennu llyfr am wybodau’r hen Gymry, am eu barddoniaeth, eu hachau, eu meddygaeth, eu hamaethyddiaeth, eu '
 'cyfraith a’u crefftau, a’i anfon i Lundain i’w argraffu, ond bu farw yn y cyfamser a chollwyd y '
 'llyfr.[[cite:ls-barddas-memoir]]',
 'Mae’r cofiant yn Barddas yn rhoi i’r llyfr coll ei deitl, Atgofion Gwybodau yr Hen Gymry, ac yn ychwanegu '
 'coffadwriaethau a chemeg at y pynciau a drafodai. Roedd Watcyn Powel, a adroddodd amdano, ei hun wedi’i enwi yn '
 'Barddas ymhlith disgyblion Llywelyn.[[cite:ls-barddas-memoir]]',
 'Mae ysgolheigion diweddarach, G. J. Williams yn eu plith, yn anrhydeddu Llywelyn yn anad dim am y llawysgrifau yn ei law ei hun.[[cite:ls-dwb]]',
 '## Ei Lyfrau’n Mynd Ymlaen',
 'Disgrifiodd Siôn Bradford ef fel athro rhagorol i lawer o feirdd ac ysgolheigion ei ddydd. Mae rhai englynion o’i '
 'eiddo yn adrodd iddo, pan oedd ymhell mewn dyddiau, roi ei lyfrau i’w ddisgybl ifanc Edward Dafydd o Fargam, a '
 'llaw Edward sy’n dilyn ei law ef yn Llyfr Hir Llanharan.[[cite:ls-barddas-memoir]] Mae un papur yn rhoi ei farw yn '
 '1615, eraill yn 1616 neu 1617.[[cite:ls-barddas-memoir]]',
 'Cariodd ei ddisgyblion ei waith ymlaen. Mae’r tabl yn Barddas yn enwi yn eu plith Watcyn Powel, Ieuan Thomas, '
 'Meilir Mathew, Dafydd ab Dafydd Mathew, Dafydd Edward o Fargam ac Edward Dafydd o '
 'Fargam.[[cite:ls-barddas-preface]]',
 'Daeth Edward Dafydd, a aned tua 1600, yn amlycaf o feirdd Morgannwg yn yr ail ganrif ar bymtheg, a’r olaf ohonynt '
 'i fyw ar ei grefft. Mae cywydd o’i eiddo o 1623 wedi goroesi; canodd awdlau a chywyddau i uchelwyr Morgannwg, ac '
 'anaml yr âi’n fardd crwydrol i’r siroedd cyfagos; mae ei gerddi’n dangos iddo etifeddu hen ddysg y beirdd, eu '
 'rheolau cerdd, eu hen eirfa a’u stôr o straeon. Dywedodd Iolo Morganwg mai Llywelyn Siôn, o blwyf cyfagos '
 'Trelales, oedd ei athro barddol.[[cite:d27u7-dwb-edwdafydd]]',
 'Cadwyd cof Llywelyn ym Morgannwg gan gadwyn o athrawon a disgyblion. Roedd Siôn Bradford, y mae’r cofiant yn '
 'dyfynnu ei eiriau amdano, yn fab i ryw Richard Bradford o’r Pandy, Betws Tir Iarll, yn gasglwr llawysgrifau ac yn '
 'ffigur blaenllaw yn adfywiad llenyddol Blaenau Morgannwg yn y ddeunawfed ganrif; roedd Iolo Morganwg yn un o’i '
 'ddisgyblion.[[cite:lr-gjg-bra,ls-barddas-memoir]]',
 'Yn ôl hanes Iolo aeth y gwaith yn ei flaen wedi marw Llywelyn: gwnaeth Edward Dafydd o Fargam adolygiad llawn o’r '
 'casgliadau cynharach, a gafodd sêl gorsedd a gynhaliwyd yn y Bewpyr yn 1681 dan Syr Richard Basset. Argraffwyd '
 'rhan o’r casgliad hwnnw, Cyfrinach Beirdd Ynys Prydain, y traethawd ar yr hen fesurau Cymraeg, gan Daliesin Williams, '
 'mab Iolo, yn 1829.[[cite:ls-barddas-preface]]',
 'Roedd yn byw mewn oes pan oedd hen lawysgrifau Cymru yn cael eu chwalu a’u dinistrio. Yn ei lyfrau ef y ceir y '
 'darlun cyflawnaf o fywyd llenyddol byw Morgannwg yn ei amser, a thrwy ei waith ef y cadwyd llawer o drysorau '
 'llenyddiaeth Gymraeg yn ddiogel.[[cite:ls-dwb]]',
 'Felly daeth ffermwr Llangewydd, crïwr y llysoedd a gwestai Rhaglan, yn un o geidwaid mawr llenyddiaeth Gymraeg. '
 'Aeth cwndidau plwyfi Morgannwg, cywyddau ei beirdd, chwedl y Saith Doethion a’r Gesta Romanorum, a llyfrau hir cul '
 'Amwythig, Llywarch Reynolds a Llanharan oll drwy ei ddwylo, a thrwy ei ddisgyblion bu crefft beirdd Morgannwg fyw '
 'i’r ail ganrif ar bymtheg, nes i Iolo Morganwg ailgydio yn yr hanes.'],
)

WOVEN["person:john-elias"] = dict(
    en=['John Elias was the greatest preacher of his age in Wales. A boy from Llŷn who made his home in Anglesey, he '
 'preached across the north and the south and in the Welsh cities of England, and wherever he preached the crowds '
 'were moved. He was a leader of the Calvinistic Methodists when they became a church of their own, and he helped to '
 'give that church its Confession of Faith.[[cite:d5a-elias-dwb]]',
 '|| Christened | 6 May 1774, at Abererch, near Pwllheli[[cite:d5a-elias-dwb]]',
 '|| Parents | Elias and Jane Jones of Brynllwyn Bach[[cite:d5a-elias-dwb]]',
 '|| Began to preach | Christmas 1794[[cite:d5a-elias-dwb]]',
 '|| Ordained | 1811, at the first ordination of the connexion[[cite:d5a-elias-dwb]]',
 '|| Homes | Llanfechell, then Fron, Llangefni[[cite:d5a-elias-dwb]]',
 '|| Died | 8 June 1841, at Llangefni; buried at Llanfaes, near Beaumaris[[cite:d5a-elias-dwb]]',
 '## A Boy of Llŷn',
 'No one knows the day John Elias was born, but he was christened on 6 May 1774. His parents were Elias and Jane '
 'Jones of Brynllwyn Bach, sometimes written Crynllwyn Bach, in the parish of Abererch near Pwllheli. His younger '
 'brother David Elias, born in 1790, lived until 1856.[[cite:d5a-elias-dwb]]',
 'Abererch lies a mile and a half from Pwllheli, on the shore near the mouth of the River Erch, which gives the '
 'parish its name.[[cite:f15b-lewis-abererch]] Its church belongs to Saint Cawrdaf, a royal saint of the sixth '
 'century. Inside is a fine fifteenth-century group of five stalls with misericords carved with roses and lilies, '
 'said to have come from Clynnog or from Bardsey.[[cite:f15b-cadw-abererch]] The boy grew up in a parish of old '
 'faith.',
 'In Samuel Lewis’s day the parish had 1,613 people. Its church was an ancient and spacious building, twenty-six '
 'yards long and thirteen broad, with a very old figure in armour beside the altar.[[cite:f15b-lewis-abererch]]',
 'His grandfather, John Elias, gave him a religious upbringing. When the young man began to preach, he took his '
 'grandfather’s name as his own, and as John Elias all Wales came to know him.[[cite:d5a-elias-dwb]]',
 '## Called to Preach',
 'At Christmas 1794 he was accepted as a preacher among the Methodists, and his fame as a preacher soon spread '
 'through Wales.[[cite:d5a-elias-dwb]] His preaching journeys took him through the counties of the north, to '
 'Liverpool and Manchester, and to the south.[[cite:d5a-elias-dwb]] For a short time he went to the school kept by '
 'Evan Richardson at Caernarfon.[[cite:d5a-elias-dwb]]',
 'Evan Richardson’s school was the nursery of the Methodist preachers of the north. Richardson, born in 1759 at '
 'Bryngwyn-bach in Cardiganshire, had come under the spell of Daniel Rowland and begun to preach in 1781; he opened '
 'a school at Brynengan in 1782, moved it to Pwllheli and Llangybi, and in 1787 settled it at Caernarfon. Its two '
 'most famous pupils in its Caernarfon days were John Elias and Sir Hugh Owen.[[cite:d27u7-dwb-richardson]]',
 'He joined a movement already nearly sixty years old. The Methodist revival in Wales had begun with Howell Harris '
 'and Daniel Rowland in 1735, and Rowland’s church at Llangeitho became its heart, with thousands coming to '
 'communion on the great Sundays.[[cite:pv-harris-dwb,ag-dwb-rowland]] After the deaths of Rowland and William '
 'Williams of Pantycelyn, Thomas Charles of Bala became the chief leader of the connexion.[[cite:pv-charles-dwb]]',
 '-> event-the-methodist-revival.html | The Methodist revival',
 '## A Home in Anglesey',
 'On 22 February 1799 John Elias married Elizabeth, the daughter of Richard Broadhead of Tre’r Gof, Cemaes, in '
 'Anglesey. He went to live in Anglesey and made his home at Llanfechell, near Cemaes, where his wife kept a '
 'shop.[[cite:d5a-elias-dwb]] They had four children, two of whom died young.[[cite:d5a-elias-dwb]]',
 'Two of their children are named in the Dictionary of Welsh Biography, a son, John, and a daughter, '
 'Phoebe.[[cite:d5a-elias-dwb]]',
 'Llanfechell is an old parish too. Its patron is Mechell, the Welsh name of Saint Malo, who was born at Llancarfan '
 'and became bishop of Alet in Brittany.[[cite:ps-malo]] Cemaes, close by on the north coast, takes its name from '
 'cefn and maes, a high field.[[cite:t3d-morgan-cemaes]] From here, for some thirty years, John Elias went out to '
 'preach across Wales.',
 'The years at Llanfechell were the years in which the Methodists of Wales became a church of their own, and John '
 'Elias stood at the heart of that change.',
 'Until 1811 only priests of the Church of England could give the sacraments among the Welsh '
 'Methodists.[[cite:g13-james-bala]] In that year the Calvinistic Methodists began to ordain ministers of their own. '
 'On 19 June 1811 at Bala Thomas Charles ordained eight of their preachers, and two months later thirteen more were '
 'ordained at Llandeilo. So was born the church that is today the Presbyterian Church of '
 'Wales.[[cite:g32-morgan-vw]]',
 'John Elias was among the first. He was ordained in 1811, at the first ordination service of the '
 'connexion.[[cite:d5a-elias-dwb]]',
 '-> event-the-methodists-break-away.html | The Methodists break away, 1811',
 '## The Preacher',
 'As a preacher he was without doubt the most popular and powerful of his age in Wales. He held the truths of the '
 'gospel with the deepest conviction, he knew the Scriptures through and through, and he had a logical mind to use '
 'them in his preaching. He had a vivid imagination, rare gifts as an orator, a strong face and a powerful '
 'voice.[[cite:d5a-elias-dwb]]',
 'When he preached he gave everything he had, in mind and body. He used his arms, and above all his forefinger, to '
 'drive his words home. His fervour and his deep seriousness had a wonderful effect on those who heard '
 'him.[[cite:d5a-elias-dwb]]',
 'He was not the only great preacher in Anglesey. From Christmas Day 1791 Christmas Evans led the Baptists of the '
 'island from Ebenezer chapel at Llangefni, and from 1794 he was one of the most popular Baptist preachers in Wales.[[cite:pv-cevans-dwb]] William Roos painted Christmas Evans at home in 1835.[[cite:g61-nmw-cevans]] Roos '
 'painted John Elias too, and a picture by Ap Caledfryn put the two men side by side with William Williams of Wern '
 'as “Tri chedyrn Cymru”, the three mighty men of Wales.[[cite:d5a-elias-dwb]]',
 'William Roos, who painted both men, was himself a son of Anglesey, christened at Amlwch on 30 April 1808. He was a '
 'popular portrait painter, and the National Library of Wales holds his portraits in oils of Christmas Evans and '
 'Thomas Charles, among others.[[cite:v25d7-dwb-roos]]',
 '-> person-christmas-evans.html | Christmas Evans',
 'His sermons were printed and read across Wales. In 1819 he published at Denbigh Buddioldeb yr iau i bobl ieuaingc, '
 'a sermon on the words of Lamentations, ‘It is good for a man that he bear the yoke in his youth’. In 1827 he '
 'preached in Jewin Street chapel in London on the death of Thomas Davies of Tir Newydd, in the parish of '
 'Guilsfield, who had died on 18 April that year at the age of twenty-three, and the sermon was printed with a short '
 'life of the young man. The sermon he preached at the Association at Llanrwst on 28 December 1827, on the great '
 'evil of hardening the heart under religious privileges, was printed there the next year.[[cite:d5a-elias-dwb]]',
 '## Faith and Order',
 'His gifts made him one of the foremost leaders of his connexion, and he was a man of strong '
 'will.[[cite:d5a-elias-dwb]] He played a large part in drawing up the Confession of Faith of '
 '1823.[[cite:d5a-elias-dwb]] When it was printed in 1824 it held forty-four articles, drawn above all from the '
 'Westminster Confession of 1646.[[cite:g32-phs-welshcm]]',
 'He also helped to frame the constitutional deed of 1826, which made all the chapels, and every other property, the '
 'property of the connexion as a whole. On his advice that right was bound to belief in the letter of the '
 'Confession.[[cite:d5a-elias-dwb]]',
 'He held the high Calvinist teaching on election and the atonement, and for a time he taught that Christ died for '
 'the elect alone. In this he stood against men of wider views, such as Thomas Jones of Denbigh and John Jones of '
 'Tal-y-sarn.[[cite:d5a-elias-dwb]]',
 'John Jones was a preacher of a new generation. Born on 1 March 1796 at Tan-y-castell, Dolwyddelan, he had worked '
 'on the new road between Capel Curig and Llyn Ogwen and in the quarry at Trefriw; he began to preach in 1821 and '
 'was ordained in 1829, and for twenty-eight years he was one of the most powerful preachers ever known in Wales, '
 'laying stress on the practical side of religion. The two men differed in their teaching, but both gave their lives '
 'to the pulpits of Wales.[[cite:g25-dwb-johnjones]]',
 '## A Voice in Public Life',
 'In politics John Elias was a conservative. He spoke against the Catholic Emancipation Act and the Reform Bill of '
 '1832.[[cite:d5a-elias-dwb]] In 1820 he published the sermon he preached on the death of King George '
 'III.[[cite:d5a-elias-dwb]]',
 'King George III had died on 29 January 1820, in the eighty-second year of his age and the sixtieth of his reign, '
 'and Elias’s sermon, printed at Bala, was a tribute to the memory of a virtuous king.[[cite:d5a-elias-dwb]]',
 'He was a reformer of the people’s ways. His zeal for temperance and for a clean life brought his preaching to bear '
 'on many customs of the time, and it helped put an end to the wakes and to hiring fairs held on Sundays, which he '
 'saw as corrupting the people.[[cite:d5a-elias-dwb]] In 1819 he published Traethawd ar y Sabboth, an essay on '
 'keeping the Sabbath holy.[[cite:d5a-elias-dwb]]',
 'He was a keen supporter of the Bible Society, and he travelled far and wide to found branches of it. He supported '
 'the London Missionary Society too.[[cite:d5a-elias-dwb]] The Bible Society itself had grown from a need in Wales. '
 'The efforts of Thomas Charles and others to give Wales a steady supply of cheap Bibles in Cymraeg led to the '
 'founding of the British and Foreign Bible Society in 1804.[[cite:g78-james-walk]]',
 '-> person-thomas-charles.html | Thomas Charles of Bala',
 '## Fron, Llangefni',
 'Elizabeth Elias died on 2 April 1828. On 10 February 1830, in St David’s Welsh church in Liverpool, John Elias '
 'married Ann, the widow of Sir John Bulkeley of Presaddfed, Bodedern. She had been born Ann Williams, of Aberffraw, '
 'of a humble family. After the marriage they moved to Fron, Llangefni.[[cite:d5a-elias-dwb]]',
 'Llangefni was the market town at the heart of the island. Its market was founded in 1785, and its church of Saint '
 'Cyngar was built in 1824. Calvinistic Methodists, Wesleyans, Baptists and Independents all had chapels there. A '
 'mile away was Tregarnedd, once the home of Ednyfed Fychan, the counsellor of Llywelyn the Great and forefather of '
 'the Tudors.[[cite:t3a-lewis-llangefni]]',
 'Lewis counted 1,755 people in the town. The Cefni almost encircles it and was crossed by two handsome stone '
 'bridges, and on the river stood a small factory for carding, spinning and weaving wool; the market was held on '
 'Thursdays, and Lord Bulkeley gave both the land for the new church and £300 towards it, and from 1818 a National '
 'school met in a large room he built over the market place.[[cite:t3a-lewis-llangefni]]',
 '-> town-llangefni.html | Llangefni',
 'From Fron, in the last decade of his life, he looked to the future of the ministry he had served.',
 'In his later years John Elias called for better education for the ministry. He encouraged Lewis Edwards to open a '
 'school at Bala in 1837 for that purpose.[[cite:d5a-elias-dwb]] Lewis Edwards opened it with his brother-in-law '
 'David Charles, a grandson of Thomas Charles, and it soon became the school that prepared the ministers of the '
 'Calvinistic Methodists.[[cite:g12-dwb-ledwards]]',
 '!! place-ybala',
 'Lewis Edwards had married Jane Charles, a granddaughter of Thomas Charles, on 30 December 1836, and at Bala he '
 'convinced his denomination of the value of an educated ministry.[[cite:g12-dwb-ledwards]]',
 'Among its first students was Thomas Jones of Llangynyw, who sailed in 1840 as the first missionary of the Welsh '
 'Calvinistic Methodists to the Khasi Hills of India.[[cite:tj-dwb]] The college at Bala and the mission in India '
 'both grew from the church that Elias had helped to build.',
 'Thomas Jones, born at Llangynyw on 24 January 1810, reached Cherrapunjee in 1841; there he set the Khasi language '
 'down in writing and translated the Gospel of Saint Matthew into it.[[cite:tj-dwb]]',
 '-> place-ybala.html | Bala',
 '## Death and Remembrance',
 'John Elias died at Fron, Llangefni, on 8 June 1841, and was buried on 15 June at Llanfaes, near '
 'Beaumaris.[[cite:d5a-elias-dwb]] Llanfaes is old and holy ground. Prince Llywelyn ap Iorwerth founded a friary '
 'there, by the tradition of the country over the grave of his wife Joan, who died in '
 '1237.[[cite:bm-pennant-llanfaes]]',
 'The friary there was dedicated to Saint Francis and consecrated by Bishop Hywel, who died in '
 '1240.[[cite:bm-pennant-llanfaes]]',
 '!! place-beaumaris',
 'An elegy by M. R. Ellis, printed at Llanrwst, mourned him as a man who had preached Jesus as Saviour for '
 'forty-eight years.[[cite:d5a-elias-dwb]]',
 '-> place-beaumaris.html | Beaumaris Castle',
 'Wales did not forget him. Edward Morgan published a memoir of him in 1844 and a volume of his letters and essays '
 'in 1847, John Roberts and John Jones wrote a life of him in Cymraeg in 1850, and W. Pritchard wrote John Elias a’i '
 'Oes, John Elias and his age, in 1911.[[cite:d5a-elias-dwb]] Portraits of him were made by William Roos, Hugh '
 'Hughes and Samuel Bellin.[[cite:d5a-elias-dwb]] His own books include a life of the preacher Robert Jones of '
 'Rhoslan, printed at Llanrwst in 1834 with a letter from Thomas Charles.[[cite:d5a-elias-dwb]]',
 'His own book on Robert Jones of Rhoslan honoured an older preacher of Eifionydd who had died on 18 April 1829 '
 'aged eighty-four, in the sixtieth year of his ministry, and it added a choice of his letters and '
 'poems.[[cite:d5a-elias-dwb]] Other writers kept his memory too: David Owen wrote Eliasia, printed at Merthyr '
 'Tydfil in 1844, on his gifts as an orator; Owen Jones gave him a place in Some of the Great Preachers of Wales in '
 '1885; and Richard Parry, Gwalchmai, published his memories of him at Denbigh in 1903.[[cite:d5a-elias-dwb]]',
 'Llangefni raised a chapel in his memory. Moriah, the Calvinistic Methodist chapel on Glanhwfa Road, just north of '
 'the Shire Hall, was built in 1897 at a cost of £5,500 as a memorial chapel to John Elias. Its design was a less '
 'costly reworking, by Richard Thomas of Menai Bridge, of an original plan by O. M. Roberts of Porthmadog. It is an '
 'imposing two-storey chapel in the Classical style, its five-bay front crowned by a pediment, with a schoolroom set '
 'over the manse behind, and Cadw lists it at Grade II*.[[cite:d27u7-cadw-moriah]]',
 'So the boy christened at Abererch in 1774 became the voice of a whole generation. From Llanfechell and Fron he '
 'went out to the crowds of the north and the south and the Welsh of the English cities; he helped to give his '
 'church its ministers, its Confession and its college; and the chapel that bears the name of Moriah in the market '
 'town of Anglesey still stands as his memorial, on the island where he made his home, not far from the old holy ground of '
 'Llanfaes where he lies.'],
    cy=['John Elias oedd pregethwr mwyaf ei oes yng Nghymru. Yn fachgen o Lŷn a wnaeth ei gartref ym Môn, pregethodd ar '
 'draws y gogledd a’r de ac yn ninasoedd Cymreig Lloegr, a lle bynnag y pregethai fe gyffroid y tyrfaoedd. Roedd yn '
 'arweinydd y Methodistiaid Calfinaidd pan ddaethant yn eglwys ar eu pennau eu hunain, a helpodd i roi i’r eglwys '
 'honno ei Chyffes Ffydd.[[cite:d5a-elias-dwb]]',
 '|| Bedyddiwyd | 6 Mai 1774, yn Abererch, ger Pwllheli[[cite:d5a-elias-dwb]]',
 '|| Rhieni | Elias a Jane Jones, Brynllwyn Bach[[cite:d5a-elias-dwb]]',
 '|| Dechreuodd bregethu | Nadolig 1794[[cite:d5a-elias-dwb]]',
 '|| Ordeiniwyd | 1811, yn ordeinio cyntaf y cyfundeb[[cite:d5a-elias-dwb]]',
 '|| Cartrefi | Llanfechell, yna’r Fron, Llangefni[[cite:d5a-elias-dwb]]',
 '|| Bu farw | 8 Mehefin 1841, yn Llangefni; claddwyd yn Llan-faes, ger Biwmares[[cite:d5a-elias-dwb]]',
 '## Bachgen o Lŷn',
 'Ni ŵyr neb ddyddiad geni John Elias, ond bedyddiwyd ef ar 6 Mai 1774. Ei rieni oedd Elias a Jane Jones, Brynllwyn '
 'Bach, a ysgrifennir weithiau’n Crynllwyn Bach, ym mhlwyf Abererch ger Pwllheli. Bu ei frawd iau, David Elias, a '
 'aned yn 1790, fyw hyd 1856.[[cite:d5a-elias-dwb]]',
 'Mae Abererch filltir a hanner o Bwllheli, ar lan y môr ger aber afon Erch, sy’n rhoi ei enw i’r '
 'plwyf.[[cite:f15b-lewis-abererch]] Mae ei eglwys yn eiddo i Sant Cawrdaf, sant brenhinol o’r chweched ganrif. '
 'Ynddi mae grŵp cain o bum sedd o’r bymthegfed ganrif â misericordiau wedi eu cerfio â rhosynnau a lilïau, y '
 'dywedir iddynt ddod o Glynnog neu o Enlli.[[cite:f15b-cadw-abererch]] Tyfodd y bachgen mewn plwyf o hen ffydd.',
 'Yn nyddiau Samuel Lewis roedd 1,613 o bobl yn y plwyf. Adeilad hynafol ac eang oedd ei eglwys, chwe llath ar '
 'hugain o hyd a thair ar ddeg o led, a hen ddelw o ŵr mewn arfwisg wrth ymyl yr allor.[[cite:f15b-lewis-abererch]]',
 'Ei daid, John Elias, a roddodd iddo fagwraeth grefyddol. Pan ddechreuodd y gŵr ifanc bregethu, cymerodd enw ei '
 'daid yn enw iddo’i hun, ac fel John Elias y daeth Cymru gyfan i’w adnabod.[[cite:d5a-elias-dwb]]',
 '## Galwad i Bregethu',
 'Nadolig 1794 derbyniwyd ef yn bregethwr ymhlith y Methodistiaid, ac yn fuan ymledodd ei glod fel pregethwr drwy '
 'Gymru.[[cite:d5a-elias-dwb]] Aeth ei deithiau pregethu ag ef drwy siroedd y gogledd, i Lerpwl a Manceinion, ac i’r '
 'de.[[cite:d5a-elias-dwb]] Am gyfnod byr aeth i’r ysgol a gadwai Evan Richardson yng '
 'Nghaernarfon.[[cite:d5a-elias-dwb]]',
 'Ysgol Evan Richardson oedd meithrinfa pregethwyr Methodistaidd y gogledd. Roedd Richardson, a aned yn 1759 ym '
 'Mryngwyn-bach yng Ngheredigion, wedi dod dan ddylanwad Daniel Rowland a dechrau pregethu yn 1781; agorodd ysgol ym '
 'Mrynengan yn 1782, ei symud i Bwllheli a Llangybi, ac yn 1787 ei sefydlu yng Nghaernarfon. Ei dau ddisgybl enwocaf '
 'yn ei dyddiau yng Nghaernarfon oedd John Elias a Syr Hugh Owen.[[cite:d27u7-dwb-richardson]]',
 'Ymunodd â mudiad a oedd eisoes bron yn drigain oed. Roedd y diwygiad Methodistaidd yng Nghymru wedi dechrau gyda '
 'Howell Harris a Daniel Rowland yn 1735, a daeth eglwys Rowland yn Llangeitho yn galon iddo, gyda miloedd yn dod '
 'i’r cymun ar y Suliau mawr.[[cite:pv-harris-dwb,ag-dwb-rowland]] Wedi marw Rowland a William Williams, Pantycelyn, '
 'daeth Thomas Charles o’r Bala yn brif arweinydd y cyfundeb.[[cite:pv-charles-dwb]]',
 '-> event-the-methodist-revival.html | Y diwygiad Methodistaidd',
 '## Cartref ym Môn',
 'Ar 22 Chwefror 1799 priododd John Elias Elizabeth, merch Richard Broadhead, Tre’r Gof, Cemaes, ym Môn. Aeth i fyw '
 'i Fôn a gwneud ei gartref yn Llanfechell, ger Cemaes, lle cadwai ei wraig siop.[[cite:d5a-elias-dwb]] Bu iddynt '
 'bedwar o blant, a bu dau ohonynt farw’n ieuanc.[[cite:d5a-elias-dwb]]',
 'Mae’r Bywgraffiadur yn enwi dau o’u plant, mab, John, a merch, Phoebe.[[cite:d5a-elias-dwb]]',
 'Mae Llanfechell yn hen blwyf hefyd. Ei nawddsant yw Mechell, enw Cymraeg Sant Malo, a aned yn Llancarfan ac a '
 'ddaeth yn esgob Alet yn Llydaw.[[cite:ps-malo]] Daw enw Cemaes, gerllaw ar yr arfordir gogleddol, o cefn a maes, '
 'maes uchel.[[cite:t3d-morgan-cemaes]] O’r fan hon, am ryw ddeng mlynedd ar hugain, âi John Elias allan i bregethu '
 'ar draws Cymru.',
 'Blynyddoedd Llanfechell oedd y blynyddoedd pan ddaeth Methodistiaid Cymru yn eglwys ar eu pennau eu hunain, a '
 'safai John Elias yng nghanol y newid hwnnw.',
 'Hyd 1811 dim ond offeiriaid Eglwys Loegr a gâi weinyddu’r sacramentau ymhlith Methodistiaid '
 'Cymru.[[cite:g13-james-bala]] Y flwyddyn honno dechreuodd y Methodistiaid Calfinaidd ordeinio gweinidogion o’u '
 'heiddo eu hunain. Ar 19 Mehefin 1811 yn y Bala ordeiniodd Thomas Charles wyth o’u pregethwyr, a deufis yn '
 'ddiweddarach ordeiniwyd tri ar ddeg arall yn Llandeilo. Felly y ganed yr eglwys sydd heddiw’n Eglwys Bresbyteraidd '
 'Cymru.[[cite:g32-morgan-vw]]',
 'Roedd John Elias ymhlith y cyntaf. Ordeiniwyd ef yn 1811, yng ngwasanaeth ordeinio cyntaf y '
 'cyfundeb.[[cite:d5a-elias-dwb]]',
 '-> event-the-methodists-break-away.html | Y Methodistiaid yn ymwahanu, 1811',
 '## Y Pregethwr',
 'Fel pregethwr ef yn ddiamau oedd y mwyaf poblogaidd a nerthol yn ei ddydd yng Nghymru. Daliai wirioneddau’r '
 'efengyl â’r argyhoeddiad dyfnaf, adwaenai’r Ysgrythurau drwyddynt draw, ac roedd ganddo feddwl rhesymegol i’w '
 'defnyddio yn ei bregethu. Roedd ganddo ddychymyg byw, doniau areithio prin, wyneb cryf a llais '
 'nerthol.[[cite:d5a-elias-dwb]]',
 'Pan bregethai rhoddai’r cyfan oedd ganddo, yn feddwl a chorff. Defnyddiai ei freichiau, ac yn fwy na dim ei fys '
 'blaen, i yrru ei eiriau adref. Câi ei wres a’i ddifrifwch dwfn ddylanwad rhyfeddol ar y rhai a’i '
 'clywai.[[cite:d5a-elias-dwb]]',
 'Nid ef oedd yr unig bregethwr mawr ym Môn. O ddydd Nadolig 1791 arweiniai Christmas Evans Fedyddwyr yr ynys o '
 'gapel Ebenezer yn Llangefni, ac o 1794 roedd ymhlith pregethwyr Bedyddiedig mwyaf poblogaidd Cymru.[[cite:pv-cevans-dwb]] Peintiodd William Roos Christmas Evans yn ei gartref yn 1835.[[cite:g61-nmw-cevans]] '
 'Peintiodd Roos John Elias hefyd, a gosododd llun gan Ap Caledfryn y ddau ochr yn ochr â William Williams o’r Wern '
 'fel “Tri chedyrn Cymru”.[[cite:d5a-elias-dwb]]',
 'Roedd William Roos, a beintiodd y ddau ŵr, ei hun yn fab i Fôn, wedi’i fedyddio yn Amlwch ar 30 Ebrill 1808. Roedd '
 'yn arlunydd portreadau poblogaidd, ac mae Llyfrgell Genedlaethol Cymru yn cadw ei bortreadau olew o Christmas '
 'Evans a Thomas Charles, ymhlith eraill.[[cite:v25d7-dwb-roos]]',
 '-> person-christmas-evans.html | Christmas Evans',
 'Argraffwyd ei bregethau a’u darllen ar draws Cymru. Yn 1819 cyhoeddodd yn Ninbych Buddioldeb yr iau i bobl '
 'ieuaingc, pregeth ar eiriau Galarnad, ‘Da yw i ŵr ddwyn yr iau yn ei ieuenctid’. Yn 1827 pregethodd yng nghapel '
 'Jewin Street yn Llundain ar farwolaeth Thomas Davies o’r Tir Newydd, ym mhlwyf Cegidfa, a fu farw ar 18 Ebrill y '
 'flwyddyn honno yn dair ar hugain oed, ac argraffwyd y bregeth gyda chofiant byr i’r gŵr ifanc. Argraffwyd y '
 'bregeth a bregethodd yn y Gymdeithasfa yn Llanrwst ar 28 Rhagfyr 1827, ar fawr ddrwg y pechod o ymgaledu dan '
 'freintiau crefyddol, yno y flwyddyn ganlynol.[[cite:d5a-elias-dwb]]',
 '## Ffydd a Threfn',
 'Gwnaeth ei ddoniau ef yn un o brif arweinwyr ei gyfundeb, ac roedd yn ŵr o ewyllys gref.[[cite:d5a-elias-dwb]] Bu '
 'iddo ran fawr yn llunio Cyffes Ffydd 1823.[[cite:d5a-elias-dwb]] Pan argraffwyd hi yn 1824 roedd ynddi bedair '
 'erthygl a deugain, wedi eu codi’n bennaf o Gyffes Westminster 1646.[[cite:g32-phs-welshcm]]',
 'Helpodd hefyd i lunio gweithred gyfansoddiadol 1826, a wnaeth yr holl gapeli, a phob eiddo arall, yn eiddo i’r '
 'cyfundeb cyfan. Ar ei gyngor ef clymwyd yr hawl honno wrth gred yn llythyren y Gyffes.[[cite:d5a-elias-dwb]]',
 'Daliai’r ddysgeidiaeth Uchel-Galfinaidd am etholedigaeth a’r Iawn, ac am gyfnod dysgai mai dros yr etholedigion yn '
 'unig y bu Crist farw. Yn hyn safai yn erbyn gwŷr o syniadau ehangach, fel Thomas Jones o Ddinbych a John Jones, '
 'Tal-y-sarn.[[cite:d5a-elias-dwb]]',
 'Pregethwr o genhedlaeth newydd oedd John Jones. Fe’i ganed ar 1 Mawrth 1796 yn Nhan-y-castell, Dolwyddelan, a bu’n '
 'gweithio ar y ffordd newydd rhwng Capel Curig a Llyn Ogwen ac yn chwarel Trefriw; dechreuodd bregethu yn 1821 ac fe’i '
 'hordeiniwyd yn 1829, ac am wyth mlynedd ar hugain bu’n un o’r pregethwyr grymusaf a welodd Cymru erioed, gan '
 'bwysleisio ochr ymarferol crefydd. Gwahaniaethai’r ddau ŵr yn eu dysgeidiaeth, ond rhoddodd y ddau eu bywydau i '
 'bulpudau Cymru.[[cite:g25-dwb-johnjones]]',
 '## Llais mewn Bywyd Cyhoeddus',
 'Mewn gwleidyddiaeth roedd John Elias yn geidwadwr. Llefarodd yn erbyn Deddf Rhyddfreinio’r Pabyddion a Mesur '
 'Diwygio 1832.[[cite:d5a-elias-dwb]] Yn 1820 cyhoeddodd y bregeth a draddododd ar farwolaeth y brenin Siôr '
 'III.[[cite:d5a-elias-dwb]]',
 'Bu farw’r Brenin Siôr III ar 29 Ionawr 1820, yn ail flwyddyn a phedwar ugain ei oes a’r chwedegfed o’i deyrnasiad, '
 'a theyrnged i goffadwriaeth brenin rhinweddol oedd pregeth Elias, a argraffwyd yn y Bala.[[cite:d5a-elias-dwb]]',
 'Roedd yn ddiwygiwr ar arferion y bobl. Dygodd ei sêl dros ddirwest a buchedd lân ei bregethu i bwyso ar lawer o '
 'arferion yr oes, a bu’n foddion i roi terfyn ar y gwylmabsantau ac ar ffeiriau cyflogi ar y Sul, a welai’n '
 'llygru’r bobl.[[cite:d5a-elias-dwb]] Yn 1819 cyhoeddodd Traethawd ar y Sabboth, ar gadw’r Saboth yn '
 'sanctaidd.[[cite:d5a-elias-dwb]]',
 'Roedd yn gefnogwr brwd i Gymdeithas y Beiblau, a theithiodd ymhell ac agos i sefydlu canghennau ohoni. Cefnogai '
 'Gymdeithas Genhadol Llundain hefyd.[[cite:d5a-elias-dwb]] Roedd Cymdeithas y Beiblau ei hun wedi tyfu o angen yng '
 'Nghymru. Arweiniodd ymdrechion Thomas Charles ac eraill i roi cyflenwad cyson o Feiblau Cymraeg rhad i Gymru at '
 'sefydlu’r Feibl Gymdeithas Frutanaidd a Thramor yn 1804.[[cite:g78-james-walk]]',
 '-> person-thomas-charles.html | Thomas Charles o’r Bala',
 '## Y Fron, Llangefni',
 'Bu farw Elizabeth Elias ar 2 Ebrill 1828. Ar 10 Chwefror 1830, yn eglwys Gymraeg Dewi Sant yn Lerpwl, priododd '
 'John Elias Ann, gweddw Syr John Bulkeley, Presaddfed, Bodedern. Ann Williams o Aberffraw oedd hi cyn priodi, o '
 'deulu cyffredin. Wedi’r briodas symudasant i’r Fron, Llangefni.[[cite:d5a-elias-dwb]]',
 'Llangefni oedd tref farchnad calon yr ynys. Sefydlwyd ei marchnad yn 1785, a chodwyd ei heglwys, eglwys Sant '
 'Cyngar, yn 1824. Roedd gan y Methodistiaid Calfinaidd, y Wesleaid, y Bedyddwyr a’r Annibynwyr oll gapeli yno. '
 'Filltir i ffwrdd roedd Tregarnedd, cartref Ednyfed Fychan gynt, cynghorydd Llywelyn Fawr a chyndad y '
 'Tuduriaid.[[cite:t3a-lewis-llangefni]]',
 'Cyfrifodd Lewis 1,755 o bobl yn y dref. Mae’r Cefni bron â’i hamgylchynu, ac fe’i croesid gan ddwy bont garreg '
 'hardd, ac ar yr afon safai ffatri fach i gribo, nyddu a gwehyddu gwlân; cynhelid y farchnad ar ddydd Iau, a '
 'rhoddodd yr Arglwydd Bulkeley y tir i’r eglwys newydd a £300 tuag ati, ac o 1818 cyfarfyddai ysgol Genedlaethol '
 'mewn ystafell fawr a gododd uwchben y farchnadfa.[[cite:t3a-lewis-llangefni]]',
 '-> town-llangefni.html | Llangefni',
 'O’r Fron, yn negawd olaf ei oes, edrychodd at ddyfodol y weinidogaeth a wasanaethodd.',
 'Yn ei flynyddoedd olaf galwodd John Elias am well addysg i’r weinidogaeth. Cefnogodd Lewis Edwards i agor ysgol yn '
 'y Bala yn 1837 i’r diben hwnnw.[[cite:d5a-elias-dwb]] Agorodd Lewis Edwards hi gyda’i frawd-yng-nghyfraith David '
 'Charles, ŵyr i Thomas Charles, a daeth yn fuan yn ysgol a baratoai weinidogion y Methodistiaid '
 'Calfinaidd.[[cite:g12-dwb-ledwards]]',
 '!! place-ybala',
 'Roedd Lewis Edwards wedi priodi Jane Charles, wyres i Thomas Charles, ar 30 Rhagfyr 1836, ac yn y Bala '
 'argyhoeddodd ei enwad o werth gweinidogaeth addysgedig.[[cite:g12-dwb-ledwards]]',
 'Ymhlith ei myfyrwyr cyntaf roedd Thomas Jones o Langynyw, a hwyliodd yn 1840 yn genhadwr cyntaf Methodistiaid '
 'Calfinaidd Cymru i Fryniau Khasia yn yr India.[[cite:tj-dwb]] Tyfodd y coleg yn y Bala a’r genhadaeth yn yr India '
 'o’r eglwys yr helpodd Elias i’w hadeiladu.',
 'Cyrhaeddodd Thomas Jones, a aned yn Llangynyw ar 24 Ionawr 1810, Cherrapunjee yn 1841; yno rhoddodd yr iaith Gasi '
 'ar glawr a chyfieithu Efengyl Mathew iddi.[[cite:tj-dwb]]',
 '-> place-ybala.html | Y Bala',
 '## Marw a Choffa',
 'Bu farw John Elias yn y Fron, Llangefni, ar 8 Mehefin 1841, a’i gladdu ar 15 Mehefin yn Llan-faes, ger '
 'Biwmares.[[cite:d5a-elias-dwb]] Tir hen a sanctaidd yw Llan-faes. Sefydlodd y Tywysog Llywelyn ap Iorwerth '
 'frodordy yno, yn ôl traddodiad y wlad dros fedd ei wraig Siwan, a fu farw yn 1237.[[cite:bm-pennant-llanfaes]]',
 'Cysegrwyd y brodordy yno i Sant Ffransis gan yr Esgob Hywel, a fu farw yn 1240.[[cite:bm-pennant-llanfaes]]',
 '!! place-beaumaris',
 'Galarodd marwnad gan M. R. Ellis, a argraffwyd yn Llanrwst, amdano fel gŵr a fu’n pregethu Iesu’n Geidwad am wyth '
 'mlynedd a deugain.[[cite:d5a-elias-dwb]]',
 '-> place-beaumaris.html | Castell Biwmares',
 'Nid anghofiodd Cymru ef. Cyhoeddodd Edward Morgan gofiant iddo yn 1844 a chyfrol o’i lythyrau a’i ysgrifau yn '
 '1847, ysgrifennodd John Roberts a John Jones gofiant Cymraeg iddo yn 1850, ac ysgrifennodd W. Pritchard John Elias '
 'a’i Oes yn 1911.[[cite:d5a-elias-dwb]] Gwnaed portreadau ohono gan William Roos, Hugh Hughes a Samuel '
 'Bellin.[[cite:d5a-elias-dwb]] Ymhlith ei lyfrau ei hun mae cofiant y pregethwr Robert Jones, Rhoslan, a argraffwyd '
 'yn Llanrwst yn 1834 gyda llythyr gan Thomas Charles.[[cite:d5a-elias-dwb]]',
 'Anrhydeddai ei lyfr ei hun ar Robert Jones, Rhoslan, bregethwr hŷn o Eifionydd a fu farw ar 18 Ebrill 1829 yn '
 'bedwar ugain a phedair oed ac yn y chwedegfed flwyddyn o’i weinidogaeth, ac ychwanegai ddetholiad o’i lythyrau a’i '
 'gerddi.[[cite:d5a-elias-dwb]] Cadwodd awduron eraill ei gof hefyd: ysgrifennodd David Owen Eliasia, a argraffwyd '
 'ym Merthyr Tudful yn 1844, ar ei ddoniau fel areithiwr; rhoddodd Owen Jones le iddo yn Some of the Great Preachers '
 'of Wales yn 1885; a chyhoeddodd Richard Parry, Gwalchmai, ei atgofion amdano yn Ninbych yn '
 '1903.[[cite:d5a-elias-dwb]]',
 'Cododd Llangefni gapel er cof amdano. Codwyd Moriah, capel y Methodistiaid Calfinaidd ar Ffordd Glanhwfa, ychydig '
 'i’r gogledd o Neuadd y Sir, yn 1897 am £5,500 yn gapel coffa i John Elias. Fersiwn llai costus o gynllun '
 'gwreiddiol gan O. M. Roberts o Borthmadog, gan Richard Thomas o Borthaethwy, oedd ei gynllun. Capel deulawr '
 'mawreddog yn yr arddull Glasurol ydyw, a phediment yn coroni ei flaen pum bae, ac ysgoldy uwchben y tŷ capel y tu '
 'ôl, ac mae Cadw yn ei restru ar Radd II*.[[cite:d27u7-cadw-moriah]]',
 'Felly daeth y bachgen a fedyddiwyd yn Abererch yn 1774 yn llais cenhedlaeth gyfan. O Lanfechell a’r Fron aeth '
 'allan at dyrfaoedd y gogledd a’r de a Chymry dinasoedd Lloegr; helpodd i roi i’w eglwys ei gweinidogion, ei '
 'Chyffes a’i choleg; ac mae’r capel sy’n dwyn yr enw Moriah yn nhref farchnad Môn yn sefyll o hyd yn gofeb iddo, ar '
 'yr ynys lle gwnaeth ei gartref, heb fod ymhell o hen dir sanctaidd Llanfaes lle mae’n gorwedd.'],
)
