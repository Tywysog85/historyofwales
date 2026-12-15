"""The Glastonbury Grave of 1191: How Arthur Was Taken From Wales, a ten-minute long read
(story-glastonbury-grave-1191.html, /en/long-reads/glastonbury-grave-1191, /cy/erthyglau/bedd-glastonbury-1191).
One of the new long reads from the books Ifan sent (src/kings_before_rome.py reads bk_*.py), 3 December 2026.

Read for this page: Alan Wilson and Baram Blackett, Why Set Out to Find King Arthur Anyway? (essay; facts only, in my
own words: the 1191 'discovery', the giant bones, Richard I and Arthur ap Meurig, the Church and the old church of
Wales, Tintagel, Cadbury and Leland, Din Tagol); their history page (Arthur II died 578, buried 579); Gerald of Wales's
two accounts, De principis instructione I.20 and Speculum Ecclesiae II.8-10 (read in Lewis Thorpe's appendix to the
Penguin Journey through Wales, 1978: copyright, so summarised in my own words only, cited to Gerald's Latin works);
Gerald, Itinerary through Wales I.5 and Description of Wales II.2 and II.10, in Sir Richard Colt Hoare's English
(Everyman, 1908), quoted; Early British Kingdoms on Mynydd-y-Gaer (the 1990 dig). Also named: Ralph of Coggeshall
(1191), Adam of Domerham (1278), Roger of Howden (Caliburn, 1191), the Waverley annals (Arthur's crown, 1284), Camden's
Britannia (the cross), William of Malmesbury (the grave not seen) and the Black Book's Stanzas of the Graves.
House rules (EDITORIAL.md): Arthur a king, never doubted; Wales's own Arthur told as Wilson and Blackett and Welsh
tradition hold; proud; voice "I"; nothing unkind about Gerald, who was proud of Wales.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_GER = "https://archive.org/details/itinerarythrough00giraiala"
_SK = "https://archive.org/details/fourancientbooks01skenuoft"
_WBH = "https://www.black-shuck.co.uk/arthur/history.html"
_EBK = "https://earlybritishkingdoms.com/archaeology/mynydd.html"

_K = "bk-glastonbury-grave-1191-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("wb", "Wilson and Blackett, Why Set Out to Find King Arthur", "Wilson a Blackett, Why Set Out to Find King Arthur",
         "Why Set Out to Find King Arthur Anyway? Essays from Wilson and Blackett",
         "Alan Wilson and Baram Blackett, Cymroglyphics (in my own words)", "Alan Wilson a Baram Blackett, Cymroglyphics (yn fy ngeiriau fy hun)",
         "The 1191 ‘discovery’ of King Arthur at Glastonbury was staged at a small chapel, with bones shown as those of a giant king of nine or ten feet, which the authors say were animal bones, and it brought the abbey great wealth; Richard I wished to prove himself rightful hereditary ruler of all Britain and so had to set aside the Welsh King Arthur ap Meurig; the Church wished to end the old church in Wales; the claims for Glastonbury, Tintagel (a Norman fort of about 1150) and Cadbury (first put forward by John Leland in 1536) would stand in no court; Din Tagol is only Welsh for a double-banked hill fort; the political move of 1191 has twisted the history of Britain ever since; a Welshman, Wilson, and an Englishman, Blackett, set these places aside and began again from the evidence.",
         "Trefnwyd ‘darganfod’ y Brenin Arthur yn Glastonbury yn 1191 mewn capel bychan, gydag esgyrn a ddangoswyd fel rhai brenin cawraidd naw neu ddeg troedfedd, a ddywed yr awduron mai esgyrn anifeiliaid oeddent, a daeth â chyfoeth mawr i’r abaty; mynnai Rhisiart I brofi mai ef oedd rheolwr etifeddol cyfreithlon Prydain gyfan, ac felly roedd rhaid iddo roi’r Brenin Arthur ap Meurig o Gymru o’r neilltu; mynnai’r Eglwys ddiweddu’r hen eglwys yng Nghymru; ni safai hawliau Glastonbury, Tintagel (caer Normanaidd tua 1150) na Cadbury (a gynigiwyd gyntaf gan John Leland yn 1536) mewn unrhyw lys; nid yw Din Tagol ond Cymraeg am gaer bryn â dau glawdd; mae symudiad gwleidyddol 1191 wedi gwyrdroi hanes Prydain byth wedyn; rhoddodd Cymro, Wilson, a Sais, Blackett, y lleoedd hyn heibio a dechrau eto o’r dystiolaeth.",
         ""),
    _src("wbh", "Wilson and Blackett, history", "Wilson a Blackett, hanes", "King Arthur’s Official Website: British History in the Records",
         "Alan Wilson and Baram Blackett, online", "Alan Wilson a Baram Blackett, ar-lein",
         "Arthur II, son of King Meurig, the comet of 562 and the army taken to Brittany; Arthur II’s death in 578 and his burial in 579, in Wales.",
         "Arthur II, mab y Brenin Meurig, comed 562 a’r fyddin a aed i Lydaw; marw Arthur II yn 578 a’i gladdu yn 579, yng Nghymru.",
         _WBH),
    _src("ebk", "Early British Kingdoms, Mynydd-y-Gaer", "Early British Kingdoms, Mynydd y Gaer",
         "Mynydd-y-Gaer, Glamorganshire: burial place of Uther, Arthur or Athrwys?", "Early British Kingdoms (Nash Ford Publishing, 2001)",
         "Early British Kingdoms (Nash Ford Publishing, 2001)",
         "Blackett and Wilson traced Arthur’s burial to St Peter’s church on Mynydd-y-Gaer; the 1990 excavation by Dr Eric Talbot found earlier buildings, among them a ‘beehive’ hermitage of the fifth or sixth century, and an electrum cross inscribed ‘Pro Anima Artorius’, showing that the site is linked with a man named Arthur.",
         "Olrheiniodd Blackett a Wilson gladdedigaeth Arthur i eglwys Sant Pedr ar Fynydd y Gaer; cafodd cloddiad Dr Eric Talbot yn 1990 adeiladau cynharach, yn eu plith gell meudwy ‘cwch gwenyn’ o’r bumed neu’r chweched ganrif, a chroes electrwm ac arni ‘Pro Anima Artorius’, sy’n dangos fod y safle’n gysylltiedig â gŵr o’r enw Arthur.",
         _EBK),
    _src("gpi", "Gerald, De principis instructione I.20", "Gerallt, De principis instructione I.20",
         "De principis instructione (On the Instruction of Princes), book I, chapter 20",
         "Gerald of Wales, about 1193 to 1199; Latin text ed. G. F. Warner, Rolls Series, 1891 (in my own words)",
         "Gerallt Gymro, tua 1193 i 1199; testun Lladin gol. G. F. Warner, Cyfres y Rolls, 1891 (yn fy ngeiriau fy hun)",
         "Arthur’s body was found at Glastonbury in Gerald’s own lifetime, in a hollowed oak trunk deep in the earth between two stone pyramids in the churchyard; a stone slab lay over it, with a lead cross fixed to its under side, the letters turned towards the stone, which Gerald saw and read: ‘Here in the Isle of Avalon lies buried the renowned King Arthur, with Guinevere his second wife’; a tress of fair hair crumbled when a monk seized it; Henry II, King of England, had told the monks, from what he had heard from an old British bard, that the body lay at least sixteen feet down; it was so deep so that the Saxons should not find it; Glastonbury was once called Ynys Avallon, the Island of Apples, and Ynys Gutrin, the Island of Glass; the abbot showed Gerald a shin bone that reached three inches above the knee of the tallest man present, and the skull bore ten or more wounds, all healed but one.",
         "Cafwyd corff Arthur yn Glastonbury yn oes Gerallt ei hun, mewn boncyff derw gwag yn ddwfn yn y ddaear rhwng dau byramid carreg yn y fynwent; gorweddai llech garreg drosto, gyda chroes blwm wedi’i gosod ar ei hochr isaf a’r llythrennau tua’r garreg, a welodd ac a ddarllenodd Gerallt: ‘Yma yn Ynys Afallon y gorwedd wedi’i gladdu y Brenin Arthur enwog, gyda Gwenhwyfar ei ail wraig’; chwalodd cudyn o wallt golau pan gydiodd mynach ynddo; roedd Harri II, brenin Lloegr, wedi dweud wrth y mynaich, o’r hyn a glywsai gan hen fardd Brythonig, fod y corff o leiaf un droedfedd ar bymtheg i lawr; roedd mor ddwfn rhag i’r Saeson ei gael; gelwid Glastonbury gynt yn Ynys Afallon ac Ynys Wydrin; dangosodd yr abad asgwrn crimog a gyrhaeddai dair modfedd uwchlaw pen-glin y dyn talaf yno, ac roedd ar y benglog ddeg clwyf neu ragor, pob un wedi gwella ond un.",
         ""),
    _src("gse", "Gerald, Speculum Ecclesiae II.8–10", "Gerallt, Speculum Ecclesiae II.8–10",
         "Speculum Ecclesiae (The Mirror of the Church), book II, chapters 8 to 10",
         "Gerald of Wales, about 1216; Latin text ed. J. S. Brewer, Rolls Series, 1873 (in my own words)",
         "Gerallt Gymro, tua 1216; testun Lladin gol. J. S. Brewer, Cyfres y Rolls, 1873 (yn fy ngeiriau fy hun)",
         "The search was made in the reign of Henry II, at the king’s own prompting, with the help of Abbot Henry, later bishop of Worcester; the king had told the abbot several times that he had learned from the histories of the Britons and from their bards where Arthur lay; the body was found between two pyramids, the stone slab with its lead cross some seven feet down and the oak coffin sixteen feet or more; the abbot built a marble tomb for it; Gerald wrote this account so that the Britons should give up their belief that Arthur still lived and would come back to rule them.",
         "Gwnaed y chwilio yn nheyrnasiad Harri II, ar anogaeth y brenin ei hun, gyda chymorth yr Abad Harri, esgob Caerwrangon wedyn; dywedasai’r brenin wrth yr abad droeon iddo ddysgu o hanesion y Brythoniaid a chan eu beirdd lle gorweddai Arthur; cafwyd y corff rhwng dau byramid, y llech a’i chroes blwm tua saith troedfedd i lawr a’r arch dderw un droedfedd ar bymtheg neu ragor; adeiladodd yr abad fedd marmor iddo; ysgrifennodd Gerallt yr hanes hwn er mwyn i’r Brythoniaid roi heibio eu cred fod Arthur yn fyw o hyd ac y deuai’n ôl i’w llywodraethu.",
         ""),
    _src("hoare", "Gerald, Itinerary I.5; Description II.2, II.10", "Gerallt, Hanes y Daith I.5; Disgrifiad II.2, II.10",
         "The Itinerary through Wales and the Description of Wales", "Gerald of Wales, 1191 and 1194, trans. Sir Richard Colt Hoare (Everyman, 1908)",
         "Gerallt Gymro, 1191 a 1194, cyf. Syr Richard Colt Hoare (Everyman, 1908)",
         "Itinerary I.5, of Caerleon: ‘The Roman ambassadors here received their audience at the court of the great king Arthur’. Description II.2: ‘What were they in the time of our famous prince Arthur?’ Description II.10: ‘during the military expedition which king Henry II. made in our days against South Wales, an old Welshman at Pencadair … replied, “This nation, O king, may now, as in former times, be harassed, and in a great measure weakened and destroyed by your and other powers, and it will often prevail by its laudable exertions; but it can never be totally subdued through the wrath of man, unless the wrath of God shall concur. Nor do I think, that any other nation than this of Wales, or any other language, whatever may hereafter come to pass, shall, in the day of severe examination before the Supreme Judge, answer for this corner of the earth.”’",
         "Hanes y Daith I.5, am Gaerllion: yma y cafodd llysgenhadon Rhufain wrandawiad yn llys y Brenin Arthur mawr. Disgrifiad II.2: ‘Beth oeddent yn amser ein tywysog enwog Arthur?’ Disgrifiad II.10: ateb hen Gymro Pencader i Harri II yn ystod ei ymgyrch yn erbyn y De: gellir blino’r genedl hon a’i gwanhau, ond ni ellir byth ei darostwng yn llwyr drwy ddigofaint dyn oni chydsynia digofaint Duw; ac ni chred y bydd unrhyw genedl arall na hon o Gymru, nac unrhyw iaith arall, yn ateb dros y gornel hon o’r ddaear ar ddydd y farn fawr.",
         _GER),
    _src("skene", "Skene, Black Book of Carmarthen XIX", "Skene, Llyfr Du Caerfyrddin XIX",
         "The Four Ancient Books of Wales, vol. 1: the Stanzas of the Graves (Englynion y Beddau), Black Book of Carmarthen XIX",
         "W. F. Skene, Edinburgh, 1868", "W. F. Skene, Caeredin, 1868",
         "Among the graves of the warriors of the Britons the stanza names graves for March, Gwythur and Gwgawn, and says of Arthur: ‘Not wise (the thought) a grave for Arthur’; the Welsh: ‘anoeth bid bet y arthur’.",
         "Ymhlith beddau rhyfelwyr y Brythoniaid mae’r englyn yn enwi beddau March, Gwythur a Gwgawn, ac yn dweud am Arthur: ‘anoeth bid bet y arthur’.",
         _SK),
    _src("wom", "William of Malmesbury, Deeds of the Kings III", "Gwilym o Malmesbury, Gweithredoedd y Brenhinoedd III",
         "Gesta Regum Anglorum (The Chronicle of the Kings of England), book III",
         "William of Malmesbury, about 1125; trans. J. Sharpe, rev. J. A. Giles, 1847", "Gwilym o Malmesbury, tua 1125; cyf. J. Sharpe, diw. J. A. Giles, 1847",
         "Writing of the finding of the grave of Walwen (Gawain) in Rhos in the days of William I, William adds that the grave of Arthur was nowhere to be seen, and that the old songs therefore held that he was still to come.",
         "Wrth sôn am gael bedd Gwalchmai yn Rhos yn nyddiau Gwilym I, ychwanega Gwilym nad oedd bedd Arthur i’w weld yn unman, ac felly y daliai’r hen ganeuon ei fod eto i ddod.",
         ""),
    _src("cogg", "Ralph of Coggeshall, under 1191", "Ralph o Coggeshall, dan 1191",
         "Chronicon Anglicanum", "Ralph of Coggeshall, early 13th century; ed. J. Stevenson, Rolls Series, 1875",
         "Ralph o Coggeshall, dechrau’r 13eg ganrif; gol. J. Stevenson, Cyfres y Rolls, 1875",
         "Records the finding of Arthur’s tomb at Glastonbury under the year 1191.",
         "Yn cofnodi cael bedd Arthur yn Glastonbury dan y flwyddyn 1191.", ""),
    _src("howden", "Roger of Howden, under 1191", "Roger o Howden, dan 1191",
         "The Annals of Roger de Hoveden", "Roger of Howden, about 1200; trans. H. T. Riley, London, 1853",
         "Roger o Howden, tua 1200; cyf. H. T. Riley, Llundain, 1853",
         "At Messina in Sicily, in 1191, King Richard gave King Tancred the sword of Arthur, which the Britons called Caliburn.",
         "Ym Messina yn Sisili, yn 1191, rhoddodd y Brenin Rhisiart i’r Brenin Tancred gleddyf Arthur, a alwai’r Brythoniaid yn Galedfwlch.", ""),
    _src("adam", "Adam of Domerham, 1278", "Adam o Domerham, 1278",
         "Historia de rebus gestis Glastoniensibus", "Adam of Domerham, about 1290; ed. T. Hearne, Oxford, 1727",
         "Adam o Domerham, tua 1290; gol. T. Hearne, Rhydychen, 1727",
         "The abbey’s own chronicler: the great fire of 1184 that burned the abbey and its old church, and the rebuilding begun with King Henry II’s help; at Easter 1278 King Edward I and Queen Eleanor came to Glastonbury, had Arthur’s tomb opened, looked on the bones, and had them laid in a new tomb before the high altar.",
         "Croniclydd yr abaty ei hun: y tân mawr yn 1184 a losgodd yr abaty a’i hen eglwys, a’r ailadeiladu a ddechreuwyd gyda chymorth y Brenin Harri II; adeg y Pasg 1278 daeth y Brenin Edward I a’r Frenhines Eleanor i Glastonbury, agor bedd Arthur, edrych ar yr esgyrn, a’u gosod mewn bedd newydd o flaen yr allor fawr.", ""),
    _src("wav", "Annals of Waverley, 1283–4", "Annales Waverley, 1283–4",
         "Annales de Waverleia, in Annales Monastici, vol. 2", "ed. H. R. Luard, Rolls Series, 1865",
         "gol. H. R. Luard, Cyfres y Rolls, 1865",
         "With the jewels of Llywelyn’s house, the crown of the famous King Arthur, long held in the greatest honour among the Welsh, was given up to King Edward.",
         "Gyda thlysau tŷ Llywelyn, rhoddwyd coron y Brenin Arthur enwog, a fu mewn parch mawr ymhlith y Cymry am amser hir, i’r Brenin Edward.", ""),
    _src("camden", "Camden, Britannia, 1607", "Camden, Britannia, 1607",
         "Britannia, Somerset", "William Camden, London, 1607", "William Camden, Llundain, 1607",
         "Camden printed a drawing of the lead cross, which reads HIC IACET SEPULTUS INCLITUS REX ARTURIUS IN INSULA AVALONIA, with no mention of Guinevere.",
         "Argraffodd Camden lun o’r groes blwm, sy’n darllen HIC IACET SEPULTUS INCLITUS REX ARTURIUS IN INSULA AVALONIA, heb sôn am Wenhwyfar.", ""),
])

TITLE = "The Glastonbury Grave of 1191: How Arthur Was Taken From Wales"
TITLE_CY = "Bedd Glastonbury 1191: Sut y Dygwyd Arthur o Gymru"

P_EN = [
    "In 1191 the monks of Glastonbury Abbey in Somerset dug deep in their churchyard and announced that they had found the grave of King Arthur. They showed great bones, a lead cross with his name, and a lock of a queen’s golden hair. Ever since, guidebooks have told the world that Arthur lies at Glastonbury. But the grave was opened at the wish of the kings of England, in the very years when they were fighting the Welsh, and it served their purpose well. If Arthur was dead and buried in an English abbey, the Cymry (the Welsh) could stop hoping that he would return.",
    "This is the story of that grave and of the Arthur it took away from Wales. I tell it from Gerald of Wales, who saw the bones and the cross with his own eyes, from the English chroniclers of the time, from the old Welsh poems, and from the work of Alan Wilson and Baram Blackett, who set Glastonbury aside and went back to the Welsh records to find Arthur in his own country.",
    "|| What | The grave the monks of Glastonbury said was King Arthur’s, opened in 1191",
    "|| Where | The monks’ churchyard of Glastonbury Abbey, Somerset, once Ynys Wydrin",
    "|| At whose word | King Henry II, says Gerald; the dig came in the reign of Richard I",
    "|| Witness | Gerald of Wales, who saw the bones and read the cross",
    "|| Moved | At Easter 1278, before King Edward I, to a new tomb before the high altar",
    "|| Wales’s Arthur | Arthur II, Athrwys son of Meurig, buried in Wales in Wilson and Blackett’s work",
    "|| How we know | Recorded: Gerald of Wales, Ralph of Coggeshall, Adam of Domerham",
    "## The Hope of the Britons",
    "For six hundred years after Arthur’s last battle, the Britons of Wales, Cornwall and Brittany held to a hope. Their great king, they said, had not died like other men, and one day he would come again to lead them. It was a hope that kept a defeated people proud, and it was told wherever the old British tongue was spoken.",
    "The Welsh poets kept it in their own way. In the Black Book of Carmarthen, the oldest book written wholly in Cymraeg, the Stanzas of the Graves name the resting places of the heroes of the Britons one by one. They name a grave for March, a grave for Gwythur, a grave for Gwgawn of the red sword. Of Arthur they say only: ‘anoeth bid bet y arthur’, which W. F. Skene put into English as ‘Not wise (the thought) a grave for Arthur’.[[cite:" + _K + "skene]] The Welsh did not point to Arthur’s grave. It was a thing not to be sought.",
    "!! trea-black-book",
    "The English knew of the hope too. William of Malmesbury, writing about 1125, told how the grave of Arthur’s nephew Gwalchmai had been found on the coast of Rhos in Pembrokeshire, but added that Arthur’s own grave was nowhere to be seen, and that the old songs therefore held that he was still to come.[[cite:" + _K + "wom]] As long as no one could show where Arthur lay, the hope of his return could not be put down.",
    "## Henry II and the Welsh",
    "The king who set out to put it down was Henry II, who ruled England from 1154 to 1189 and spent much of his reign trying to master Wales. He led army after army into Wales and did not conquer it. Gerald of Wales tells of one of those campaigns, in the south. Henry asked an old Welshman at Pencader what he thought of the royal army and how the war would end, and the old man answered him to his face:",
    "‘This nation, O king, may now, as in former times, be harassed, and in a great measure weakened and destroyed by your and other powers, and it will often prevail by its laudable exertions; but it can never be totally subdued through the wrath of man, unless the wrath of God shall concur. Nor do I think, that any other nation than this of Wales, or any other language, whatever may hereafter come to pass, shall, in the day of severe examination before the Supreme Judge, answer for this corner of the earth.’[[cite:" + _K + "hoare]]",
    "That was the spirit Henry faced, and the hope of Arthur’s return was part of it. Gerald, writing of the Glastonbury grave, says plainly that it was Henry II who put the monks on to it. The king, he says, had told the abbot more than once that he had learned from the histories of the Britons and from their bards where Arthur lay: deep in the churchyard, between two pyramids of stone, sixteen feet down, in a hollowed trunk of oak.[[cite:" + _K + "gpi," + _K + "gse]] A king of England, at war with the Welsh, was telling an English abbey where to dig for the king of the Britons.",
    "## The Dig of 1191",
    "Henry died in 1189, and the digging was done under the new abbot, Henry de Sully, in the reign of Henry’s son Richard I. The English chronicler Ralph of Coggeshall entered the finding of Arthur’s tomb under the year 1191.[[cite:" + _K + "cogg]] Gerald wrote about it twice, and his two accounts are the fullest we have.[[cite:" + _K + "gpi," + _K + "gse]]",
    "In Gerald’s telling, the monks dug between the two stone pyramids in the churchyard. About seven feet down they came to a stone slab, and fixed to its under side, with the letters turned in towards the stone, was a cross of lead. Deeper still, sixteen feet or more down, lay a coffin made from a hollowed oak trunk. In it were the bones of a very tall man, and at his feet the bones of a woman, with a tress of fair hair, beautifully plaited, which fell to dust when one of the monks jumped down to seize it.[[cite:" + _K + "gpi," + _K + "gse]]",
    "Gerald saw the cross himself and read it. In his Latin it ran: Hic jacet sepultus inclitus rex Arthurus cum Wenneveria uxore sua secunda in insula Avallonia, ‘Here in the Isle of Avalon lies buried the renowned King Arthur, with Guinevere his second wife.’ The abbot showed him one of the shin bones, which, stood beside the tallest man there, reached three inches above his knee, and a skull so large that the space between the eyes was as broad as the palm of a hand. On it were ten or more wounds, all healed but one, the great wound that had killed him.[[cite:" + _K + "gpi]] The monks carried the bones into the church and laid them in a marble tomb.[[cite:" + _K + "gse]]",
    "Gerald also explained the name of the place. Glastonbury, he wrote, had once been called Ynys Avallon, the Island of Apples, from the Welsh word afal, and also Ynys Wydrin, the Island of Glass, from which the English made the name Glastonbury.[[cite:" + _K + "gpi]] So the English abbey was given the Welsh name of Arthur’s resting place, and the grave and the name came together.",
    "!! person-gerallt-gymro",
    "## The Fire of 1184",
    "There was another reason why the monks of Glastonbury needed Arthur. On the feast of St Urban in 1184 a great fire swept through the abbey. It burned the monks’ buildings, their treasures, and the old church that they held to be the oldest in the land. The abbey’s own chronicler, Adam of Domerham, tells of the disaster and of how King Henry II took the rebuilding in hand and paid for it from his own revenues.[[cite:" + _K + "adam]]",
    "Then, in 1189, Henry died. His son Richard cared more for the crusade than for Somerset, and the king’s money for the building work stopped. The monks were left with a ruined church, a great new building half begun, and no royal purse to finish it. What they needed was pilgrims, and pilgrims came with gifts to the shrines of famous saints and famous kings.",
    "Within two years of Henry’s death, the monks found Arthur. Wilson and Blackett do not soften the point: the ‘discovery’, they say, turned the abbey’s cemetery into a great source of money for the monks who showed the bones.[[cite:" + _K + "wb]] A royal command and an empty treasury met at the same graveside. The kings of England wanted Arthur dead and buried, and the monks of Glastonbury wanted him buried with them. Each gave the other what it needed, and the Welsh, who had no say, lost their king to both.",
    "## What the Grave Was For",
    "Gerald did not hide why the finding mattered. In the Speculum Ecclesiae he wrote that he set down the account so that the Britons would give up their belief that Arthur was still alive and would come back to rule them.[[cite:" + _K + "gse]] That was the point of the grave. A king in a coffin cannot return. A people told that their king lies dead in an English abbey, at the word of an English king, is a people told that its hope is over.",
    "Wilson and Blackett call the dig of 1191 what it was: a political move. Richard I, they write, wanted to prove that he was the rightful hereditary ruler of all Britain, and to do that he had to set aside the Welsh King Arthur, Arthur son of Meurig. The Church, at the same time, wanted to end the old church of Wales and bring the whole island under one rule from Rome. Glastonbury served both.[[cite:" + _K + "wb]]",
    "They are blunt about the evidence. The bones shown to visitors as those of a giant king of nine or ten feet were, they say, animal bones, and the ‘discovery’ made the abbey rich. They add that the claims made for Tintagel, a Norman fort of about 1150, and for Cadbury, first put forward as Camelot by John Leland in 1536, would not stand in any court. Din Tagol, they point out, is simply Welsh for a hill fort with a double bank, and could belong to any such fort.[[cite:" + _K + "wb]]",
    "Even the cross does not tell one story. Gerald read Guinevere’s name on it. But when William Camden printed a drawing of it in his Britannia of 1607, its words were HIC IACET SEPULTUS INCLITUS REX ARTURIUS IN INSULA AVALONIA, with no queen at all.[[cite:" + _K + "camden]] The cross itself has long been lost.",
    "## Richard I and the Sword of Arthur",
    "The year of the grave shows what the kings of England wanted from Arthur. In 1191, on his way to the crusade, Richard I stayed at Messina in Sicily, and there, the chronicler Roger of Howden records, he gave King Tancred a sword, the sword of Arthur, which the Britons called Caliburn, Caledfwlch in Welsh.[[cite:" + _K + "howden]] In the same year that the monks of Glastonbury found Arthur’s bones, the king of England was giving away Arthur’s sword as if it were his own heirloom.",
    "The Welsh hero had become a jewel in the English crown. His bones were in an English abbey, his sword in a Norman king’s gift, and his name in the mouths of English courtiers. What had once been the hope of the Britons against the English was now made into the glory of the English kings.",
    "## Edward I at the Tomb",
    "Less than a century later the conqueror of Wales came to Glastonbury himself. At Easter 1278, Adam of Domerham, the abbey’s own chronicler, says that King Edward I and Queen Eleanor came to the abbey, had Arthur’s tomb opened, looked upon the bones, and had them laid in a new tomb before the high altar.[[cite:" + _K + "adam]] It was a public show, before the court, of a dead Arthur in English keeping.",
    "Four years later Edward’s war on Wales began again, and in December 1282 Llywelyn ap Gruffudd, the last native Prince of Wales, was betrayed and killed at Cilmeri. In 1283 the regalia of the house of Gwynedd were taken, and the Annals of Waverley record that among them was the crown of the famous King Arthur, which had long been held in the greatest honour among the Welsh, given up to King Edward.[[cite:" + _K + "wav]] Arthur’s bones in 1278, Arthur’s crown in 1284: the kings of England took Arthur from Wales piece by piece, as they took Wales itself.",
    "The tomb before the high altar lasted until 1539, when Henry VIII closed the abbey, and with it went the bones. But the story the grave was made to tell, that Arthur belonged to Glastonbury and to England, has lasted to this day.",
    "!! person-arthur",
    "## Arthur in His Own Country",
    "Gerald himself, who saw the Glastonbury bones, knew that Arthur belonged to Wales. At Caerleon on Usk he wrote that ‘the Roman ambassadors here received their audience at the court of the great king Arthur’, and when he defended the courage of the Welsh he asked, ‘What were they in the time of our famous prince Arthur?’[[cite:" + _K + "hoare]] Our Arthur, he called him: the king of his own people. Gerald was a proud son of Wales, and in these lines, written for all to read, he gave Arthur back to the Cymry even while he reported what the monks of Glastonbury had shown him. The witness to the English grave was also a witness to the Welsh king.",
    "Welsh tradition holds that Arthur was Athrwys son of Meurig, king of Gwent and Glywysing, the king who stands in the charters of the Book of Llandaff. Wilson and Blackett, a Welshman and an Englishman working together, set Glastonbury, Tintagel and Cadbury aside and began again from the Welsh records.[[cite:" + _K + "wb]] In their work there were two Arthurs, and the second, Arthur II, son of King Meurig, died in 578 and was buried in 579, in Wales.[[cite:" + _K + "wbh]]",
    "They followed the old histories to the ruined church of St Peter on Mynydd y Gaer, in the hills of Morgannwg between Bridgend and Llantrisant, and bought it to keep it safe. In 1990 an excavation there found older buildings beneath the medieval church, among them a small round hermit’s cell of the fifth or sixth century, and a small cross of electrum, gold and silver together, inscribed PRO ANIMA ARTORIUS: for the soul of Arthur.[[cite:" + _K + "ebk]] Where Glastonbury had a cross that changed its words, Mynydd y Gaer has a cross that names Arthur’s soul, in the land where he was king.",
    "So the old stanza was right. The Welsh never pointed to a grave in an English abbey, for Arthur did not lie there. He lay at home, among his own people, in the hills of the south-east, and the long reads on Arthur II and the two King Arthurs tell his story from the Welsh records.",
    "## Reading More",
    "Gerald of Wales’s two accounts of the 1191 grave are in his De principis instructione and Speculum Ecclesiae, both printed in Latin in the Rolls Series and translated by Lewis Thorpe as an appendix to the Penguin Journey through Wales (1978). His Itinerary and Description of Wales, in Sir Richard Colt Hoare’s English, are free to read online. The Stanzas of the Graves are in W. F. Skene’s Four Ancient Books of Wales (1868). Alan Wilson and Baram Blackett give their view in their essays Why Set Out to Find King Arthur Anyway? and on their own website.",
    "The Glastonbury grave is the clearest proof of how much Arthur mattered to the Welsh. Kings of England do not dig sixteen feet into the earth for a story that means nothing. They dug because the hope of Arthur kept Wales unconquered, and they wanted it buried. I think of the old man of Pencader, telling Henry II to his face that Wales would answer for this corner of the earth, and I know where Arthur’s real resting place is: in Wales, and in the hearts of the Cymry.",
]

P_CY = [
    "Yn 1191 cloddiodd mynaich Abaty Glastonbury yng Ngwlad yr Haf yn ddwfn yn eu mynwent a chyhoeddi iddynt gael bedd y Brenin Arthur. Dangosasant esgyrn mawr, croes blwm a’i enw arni, a chudyn o wallt euraid brenhines. Byth oddi ar hynny mae llyfrau tywys wedi dweud wrth y byd fod Arthur yn gorwedd yn Glastonbury. Ond agorwyd y bedd ar ddymuniad brenhinoedd Lloegr, yn yr union flynyddoedd pan oeddent yn ymladd yn erbyn y Cymry, a gwasanaethodd eu pwrpas yn dda. Os oedd Arthur yn farw ac wedi’i gladdu mewn abaty Seisnig, gallai’r Cymry beidio â gobeithio y deuai’n ôl.",
    "Dyma hanes y bedd hwnnw a’r Arthur a ddygodd o Gymru. Rwy’n ei adrodd o waith Gerallt Gymro, a welodd yr esgyrn a’r groes â’i lygaid ei hun, o groniclwyr Seisnig y cyfnod, o’r hen gerddi Cymraeg, ac o waith Alan Wilson a Baram Blackett, a roddodd Glastonbury heibio a mynd yn ôl at y cofnodion Cymreig i gael Arthur yn ei wlad ei hun.",
    "|| Beth | Y bedd a ddywedodd mynaich Glastonbury oedd bedd y Brenin Arthur, a agorwyd yn 1191",
    "|| Ble | Mynwent y mynaich yn Abaty Glastonbury, Gwlad yr Haf, Ynys Wydrin gynt",
    "|| Ar air pwy | Y Brenin Harri II, medd Gerallt; daeth y cloddio yn nheyrnasiad Rhisiart I",
    "|| Tyst | Gerallt Gymro, a welodd yr esgyrn ac a ddarllenodd y groes",
    "|| Symudwyd | Adeg y Pasg 1278, gerbron y Brenin Edward I, i fedd newydd o flaen yr allor fawr",
    "|| Arthur Cymru | Arthur II, Athrwys fab Meurig, a gladdwyd yng Nghymru yng ngwaith Wilson a Blackett",
    "|| Sut y gwyddom | Wedi’i gofnodi: Gerallt Gymro, Ralph o Coggeshall, Adam o Domerham",
    "## Gobaith y Brythoniaid",
    "Am chwe chan mlynedd wedi brwydr olaf Arthur, daliai Brythoniaid Cymru, Cernyw a Llydaw at obaith. Nid oedd eu brenin mawr, meddent, wedi marw fel dynion eraill, ac un dydd deuai eto i’w harwain. Gobaith oedd a gadwai bobl orchfygedig yn falch, ac adroddid ef ymhob man lle siaredid yr hen iaith Frythonig.",
    "Cadwodd y beirdd Cymraeg ef yn eu ffordd eu hunain. Yn Llyfr Du Caerfyrddin, y llyfr hynaf a ysgrifennwyd yn gyfan gwbl yn Gymraeg, mae Englynion y Beddau yn enwi gorweddfannau arwyr y Brythoniaid fesul un. Enwant fedd i March, bedd i Wythur, bedd i Wgawn Gleddyfrudd. Am Arthur ni ddywedant ond: ‘anoeth bid bet y arthur’, a roddodd W. F. Skene yn Saesneg fel ‘nid doeth (y meddwl) bedd i Arthur’.[[cite:" + _K + "skene]] Ni chyfeiriai’r Cymry at fedd Arthur. Peth nad oedd i’w geisio ydoedd.",
    "!! trea-black-book",
    "Gwyddai’r Saeson am y gobaith hefyd. Adroddodd Gwilym o Malmesbury, gan ysgrifennu tua 1125, sut y cafwyd bedd Gwalchmai, nai Arthur, ar arfordir Rhos yn Sir Benfro, ond ychwanegodd nad oedd bedd Arthur ei hun i’w weld yn unman, ac felly y daliai’r hen ganeuon ei fod eto i ddod.[[cite:" + _K + "wom]] Cyhyd ag na allai neb ddangos lle gorweddai Arthur, ni ellid rhoi taw ar obaith ei ddychweliad.",
    "## Harri II a’r Cymry",
    "Y brenin a geisiodd roi taw arno oedd Harri II, a deyrnasodd ar Loegr o 1154 hyd 1189 ac a dreuliodd lawer o’i deyrnasiad yn ceisio meistroli Cymru. Arweiniodd fyddin ar ôl byddin i Gymru ac ni orchfygodd hi. Mae Gerallt Gymro yn sôn am un o’r ymgyrchoedd hynny, yn y De. Gofynnodd Harri i hen Gymro ym Mhencader beth a feddyliai am y fyddin frenhinol a sut y diweddai’r rhyfel, ac atebodd yr hen ŵr ef i’w wyneb:",
    "‘Gellir blino’r genedl hon, O frenin, yn awr fel yn yr hen amseroedd, a’i gwanhau a’i difa i raddau mawr gan dy allu di a galluoedd eraill, a llawer gwaith y gorchfyga drwy ei hymdrechion clodwiw; ond ni ellir byth ei darostwng yn llwyr drwy ddigofaint dyn, oni chydsynia digofaint Duw. Ac ni thybiaf y bydd unrhyw genedl arall na hon o Gymru, nac unrhyw iaith arall, beth bynnag a ddigwydd wedi hyn, yn ateb dros y gornel hon o’r ddaear ar ddydd yr archwiliad mawr gerbron y Barnwr Goruchaf.’[[cite:" + _K + "hoare]]",
    "Dyna’r ysbryd a wynebai Harri, ac roedd gobaith dychweliad Arthur yn rhan ohono. Dywed Gerallt, wrth ysgrifennu am fedd Glastonbury, yn blaen mai Harri II a roddodd y mynaich ar ei drywydd. Dywedasai’r brenin, meddai, wrth yr abad fwy nag unwaith iddo ddysgu o hanesion y Brythoniaid a chan eu beirdd lle gorweddai Arthur: yn ddwfn yn y fynwent, rhwng dau byramid o garreg, un droedfedd ar bymtheg i lawr, mewn boncyff derw gwag.[[cite:" + _K + "gpi," + _K + "gse]] Roedd brenin Lloegr, a oedd yn rhyfela yn erbyn y Cymry, yn dweud wrth abaty Seisnig lle i gloddio am frenin y Brythoniaid.",
    "## Cloddio 1191",
    "Bu farw Harri yn 1189, a gwnaed y cloddio dan yr abad newydd, Henry de Sully, yn nheyrnasiad mab Harri, Rhisiart I. Cofnododd y croniclydd Seisnig Ralph o Coggeshall gael bedd Arthur dan y flwyddyn 1191.[[cite:" + _K + "cogg]] Ysgrifennodd Gerallt amdano ddwywaith, a’i ddau hanes ef yw’r llawnaf sydd gennym.[[cite:" + _K + "gpi," + _K + "gse]]",
    "Yn hanes Gerallt, cloddiodd y mynaich rhwng y ddau byramid carreg yn y fynwent. Tua saith troedfedd i lawr daethant at lech garreg, ac wedi’i gosod ar ei hochr isaf, a’r llythrennau tua’r garreg, roedd croes o blwm. Yn ddyfnach eto, un droedfedd ar bymtheg neu ragor i lawr, gorweddai arch wedi’i gwneud o foncyff derw gwag. Ynddi roedd esgyrn gŵr tal iawn, ac wrth ei draed esgyrn gwraig, gyda chudyn o wallt golau, wedi’i blethu’n gelfydd, a chwalodd yn llwch pan neidiodd un o’r mynaich i lawr i gydio ynddo.[[cite:" + _K + "gpi," + _K + "gse]]",
    "Gwelodd Gerallt y groes ei hun a’i darllen. Yn ei Ladin ef dywedai: Hic jacet sepultus inclitus rex Arthurus cum Wenneveria uxore sua secunda in insula Avallonia, ‘Yma yn Ynys Afallon y gorwedd wedi’i gladdu y Brenin Arthur enwog, gyda Gwenhwyfar ei ail wraig.’ Dangosodd yr abad iddo un o esgyrn y grimog, a gyrhaeddai, o’i osod wrth ochr y dyn talaf yno, dair modfedd uwchlaw ei ben-glin, a phenglog mor fawr nes bod y lle rhwng y llygaid mor llydan â chledr llaw. Arni roedd deg clwyf neu ragor, pob un wedi gwella ond un, y clwyf mawr a’i lladdodd.[[cite:" + _K + "gpi]] Cariodd y mynaich yr esgyrn i’r eglwys a’u gosod mewn bedd marmor.[[cite:" + _K + "gse]]",
    "Esboniodd Gerallt enw’r lle hefyd. Gelwid Glastonbury gynt, meddai, yn Ynys Afallon, Ynys yr Afalau, o’r gair Cymraeg afal, a hefyd yn Ynys Wydrin, Ynys y Gwydr, ac o hynny y gwnaeth y Saeson yr enw Glastonbury.[[cite:" + _K + "gpi]] Felly rhoddwyd i’r abaty Seisnig enw Cymraeg gorweddfan Arthur, a daeth y bedd a’r enw ynghyd.",
    "!! person-gerallt-gymro",
    "## Tân 1184",
    "Roedd rheswm arall pam yr oedd ar fynaich Glastonbury angen Arthur. Ar ŵyl Sant Urban yn 1184 ysgubodd tân mawr drwy’r abaty. Llosgodd adeiladau’r mynaich, eu trysorau, a’r hen eglwys a ddalient oedd yr hynaf yn y wlad. Mae croniclydd yr abaty ei hun, Adam o Domerham, yn adrodd am y trychineb a sut y cymerodd y Brenin Harri II yr ailadeiladu i’w law a thalu amdano o’i gyllid ei hun.[[cite:" + _K + "adam]]",
    "Yna, yn 1189, bu farw Harri. Maliai ei fab Rhisiart fwy am y groesgad nag am Wlad yr Haf, a pheidiodd arian y brenin at y gwaith adeiladu. Gadawyd y mynaich ag eglwys adfeiliedig, adeilad newydd mawr wedi’i hanner ddechrau, a dim pwrs brenhinol i’w orffen. Yr hyn yr oedd arnynt ei angen oedd pererinion, a deuai pererinion â rhoddion i greirfeydd saint enwog a brenhinoedd enwog.",
    "O fewn dwy flynedd i farw Harri, cafodd y mynaich Arthur. Nid yw Wilson a Blackett yn meddalu’r pwynt: trodd y ‘darganfod’, meddant, fynwent yr abaty yn ffynhonnell fawr o arian i’r mynaich a ddangosai’r esgyrn.[[cite:" + _K + "wb]] Cyfarfu gorchymyn brenhinol a thrysorfa wag wrth yr un bedd. Mynnai brenhinoedd Lloegr Arthur yn farw ac wedi’i gladdu, a mynnai mynaich Glastonbury ef wedi’i gladdu gyda hwy. Rhoddodd y naill i’r llall yr hyn yr oedd arno ei angen, a chollodd y Cymry, nad oedd ganddynt lais, eu brenin i’r ddau.",
    "## I Beth y Bu’r Bedd",
    "Ni chuddiodd Gerallt pam yr oedd y darganfod o bwys. Yn y Speculum Ecclesiae ysgrifennodd iddo gofnodi’r hanes er mwyn i’r Brythoniaid roi heibio eu cred fod Arthur yn fyw o hyd ac y deuai’n ôl i’w llywodraethu.[[cite:" + _K + "gse]] Dyna bwynt y bedd. Ni all brenin mewn arch ddychwelyd. Mae pobl y dywedir wrthynt fod eu brenin yn gorwedd yn farw mewn abaty Seisnig, ar air brenin Seisnig, yn bobl y dywedir wrthynt fod eu gobaith ar ben.",
    "Mae Wilson a Blackett yn galw cloddio 1191 yr hyn ydoedd: symudiad gwleidyddol. Mynnai Rhisiart I, ysgrifennant, brofi mai ef oedd rheolwr etifeddol cyfreithlon Prydain gyfan, ac i wneud hynny roedd rhaid iddo roi heibio’r Brenin Arthur o Gymru, Arthur fab Meurig. Mynnai’r Eglwys, yr un pryd, ddiweddu hen eglwys Cymru a dwyn yr ynys gyfan dan un llywodraeth o Rufain. Gwasanaethodd Glastonbury y ddau.[[cite:" + _K + "wb]]",
    "Maent yn ddi-flewyn-ar-dafod am y dystiolaeth. Esgyrn anifeiliaid, meddant, oedd yr esgyrn a ddangoswyd i ymwelwyr fel rhai brenin cawraidd naw neu ddeg troedfedd, a gwnaeth y ‘darganfod’ yr abaty’n gyfoethog. Ychwanegant na safai’r hawliau a wnaed dros Tintagel, caer Normanaidd tua 1150, na thros Cadbury, a gynigiwyd gyntaf fel Camelot gan John Leland yn 1536, mewn unrhyw lys. Nid yw Din Tagol, meddant, ond Cymraeg am gaer bryn â dau glawdd, a gallai berthyn i unrhyw gaer o’r fath.[[cite:" + _K + "wb]]",
    "Nid yw hyd yn oed y groes yn adrodd un stori. Darllenodd Gerallt enw Gwenhwyfar arni. Ond pan argraffodd William Camden lun ohoni yn ei Britannia yn 1607, ei geiriau oedd HIC IACET SEPULTUS INCLITUS REX ARTURIUS IN INSULA AVALONIA, heb frenhines o gwbl.[[cite:" + _K + "camden]] Collwyd y groes ei hun ers tro.",
    "## Rhisiart I a Chleddyf Arthur",
    "Mae blwyddyn y bedd yn dangos beth a fynnai brenhinoedd Lloegr gan Arthur. Yn 1191, ar ei ffordd i’r groesgad, arhosodd Rhisiart I ym Messina yn Sisili, ac yno, medd y croniclydd Roger o Howden, rhoddodd gleddyf i’r Brenin Tancred, cleddyf Arthur, a alwai’r Brythoniaid yn Galedfwlch.[[cite:" + _K + "howden]] Yr un flwyddyn ag y cafodd mynaich Glastonbury esgyrn Arthur, roedd brenin Lloegr yn rhoi cleddyf Arthur i ffwrdd fel petai’n etifeddiaeth iddo ef ei hun.",
    "Daethai’r arwr Cymreig yn em yng nghoron Lloegr. Roedd ei esgyrn mewn abaty Seisnig, ei gleddyf yn rhodd gan frenin Normanaidd, a’i enw ar wefusau llyswyr Seisnig. Gwnaed yr hyn a fu gynt yn obaith y Brythoniaid yn erbyn y Saeson yn ogoniant i frenhinoedd Lloegr.",
    "## Edward I wrth y Bedd",
    "Lai na chanrif wedyn daeth gorchfygwr Cymru i Glastonbury ei hun. Adeg y Pasg 1278, medd Adam o Domerham, croniclydd yr abaty ei hun, daeth y Brenin Edward I a’r Frenhines Eleanor i’r abaty, agor bedd Arthur, edrych ar yr esgyrn, a’u gosod mewn bedd newydd o flaen yr allor fawr.[[cite:" + _K + "adam]] Sioe gyhoeddus oedd hi, gerbron y llys, o Arthur marw yng ngofal Lloegr.",
    "Bedair blynedd wedyn ailddechreuodd rhyfel Edward ar Gymru, ac ym mis Rhagfyr 1282 bradychwyd a lladdwyd Llywelyn ap Gruffudd, Tywysog brodorol olaf Cymru, yng Nghilmeri. Yn 1283 dygwyd tlysau brenhinol tŷ Gwynedd, ac mae Annales Waverley yn cofnodi bod yn eu plith goron y Brenin Arthur enwog, a fu mewn parch mawr ymhlith y Cymry am amser hir, a roddwyd i’r Brenin Edward.[[cite:" + _K + "wav]] Esgyrn Arthur yn 1278, coron Arthur yn 1284: cymerodd brenhinoedd Lloegr Arthur o Gymru fesul darn, fel y cymerasant Gymru ei hun.",
    "Parhaodd y bedd o flaen yr allor fawr hyd 1539, pan gaeodd Harri VIII yr abaty, ac aeth yr esgyrn gydag ef. Ond mae’r stori y gwnaed y bedd i’w hadrodd, mai i Glastonbury ac i Loegr y perthynai Arthur, wedi para hyd heddiw.",
    "!! person-arthur",
    "## Arthur yn ei Wlad ei Hun",
    "Gwyddai Gerallt ei hun, a welodd esgyrn Glastonbury, mai i Gymru y perthynai Arthur. Yng Nghaerllion ar Wysg ysgrifennodd mai ‘yma y cafodd llysgenhadon Rhufain wrandawiad yn llys y brenin mawr Arthur’, a phan amddiffynnodd ddewrder y Cymry gofynnodd, ‘Beth oeddent yn amser ein tywysog enwog Arthur?’[[cite:" + _K + "hoare]] Ein Arthur ni, meddai: brenin ei bobl ei hun. Roedd Gerallt yn fab balch i Gymru, ac yn y llinellau hyn, a ysgrifennwyd i bawb eu darllen, rhoddodd Arthur yn ôl i’r Cymry hyd yn oed wrth gofnodi’r hyn a ddangosodd mynaich Glastonbury iddo. Roedd y tyst i’r bedd Seisnig hefyd yn dyst i’r brenin Cymreig.",
    "Mae traddodiad Cymreig yn dal mai Athrwys fab Meurig oedd Arthur, brenin Gwent a Glywysing, y brenin sy’n sefyll yn siarteri Llyfr Llandaf. Rhoddodd Wilson a Blackett, Cymro a Sais yn cydweithio, Glastonbury, Tintagel a Cadbury heibio a dechrau eto o’r cofnodion Cymreig.[[cite:" + _K + "wb]] Yn eu gwaith hwy bu dau Arthur, a bu farw’r ail, Arthur II, mab y Brenin Meurig, yn 578 a’i gladdu yn 579, yng Nghymru.[[cite:" + _K + "wbh]]",
    "Dilynasant yr hen hanesion i eglwys adfeiliedig Sant Pedr ar Fynydd y Gaer, ym mryniau Morgannwg rhwng Pen-y-bont ar Ogwr a Llantrisant, a’i phrynu i’w chadw’n ddiogel. Yn 1990 cafodd cloddiad yno adeiladau hŷn o dan yr eglwys ganoloesol, yn eu plith gell meudwy fechan gron o’r bumed neu’r chweched ganrif, a chroes fechan o electrwm, aur ac arian ynghyd, ac arni PRO ANIMA ARTORIUS: er enaid Arthur.[[cite:" + _K + "ebk]] Lle roedd gan Glastonbury groes a newidiodd ei geiriau, mae gan Fynydd y Gaer groes sy’n enwi enaid Arthur, yn y wlad lle bu’n frenin.",
    "Felly roedd yr hen englyn yn iawn. Ni chyfeiriai’r Cymry erioed at fedd mewn abaty Seisnig, gan nad yno y gorweddai Arthur. Gorweddai gartref, ymhlith ei bobl ei hun, ym mryniau’r de-ddwyrain, ac mae’r erthyglau ar Arthur II a’r ddau Frenin Arthur yn adrodd ei hanes o’r cofnodion Cymreig.",
    "## Darllen Rhagor",
    "Mae dau hanes Gerallt Gymro am fedd 1191 yn ei De principis instructione a’i Speculum Ecclesiae, a argraffwyd yn Lladin yng Nghyfres y Rolls ac a gyfieithwyd gan Lewis Thorpe yn atodiad i’r Journey through Wales gan Penguin (1978). Mae ei Hanes y Daith a’i Ddisgrifiad o Gymru, yn Saesneg Syr Richard Colt Hoare, i’w darllen am ddim ar-lein. Mae Englynion y Beddau yn Four Ancient Books of Wales gan W. F. Skene (1868). Rhydd Alan Wilson a Baram Blackett eu barn yn eu hysgrifau Why Set Out to Find King Arthur Anyway? ac ar eu gwefan eu hunain.",
    "Bedd Glastonbury yw’r prawf cliriaf o gymaint yr oedd Arthur yn ei olygu i’r Cymry. Nid yw brenhinoedd Lloegr yn cloddio un droedfedd ar bymtheg i’r ddaear am stori nad yw’n golygu dim. Cloddiasant am fod gobaith Arthur yn cadw Cymru heb ei gorchfygu, a mynnent ei gladdu. Meddyliaf am hen ŵr Pencader yn dweud wrth Harri II i’w wyneb y byddai Cymru’n ateb dros y gornel hon o’r ddaear, a gwn lle mae gwir orweddfan Arthur: yng Nghymru, ac yng nghalonnau’r Cymry.",
]

STORY = dict(id="glastonbury-grave-1191", era="medieval", art="book", mins=11, figs={},
  people=["arthur", "gerallt-gymro", "meurig-ap-tewdrig"],
  places=["mynydd-y-gaer", "llanbedr-mynydd", "caerleon"],
  links=[("story-arthur-ii.html", "Arthur II, son of Meurig", "Arthur II, mab Meurig"),
         ("story-two-king-arthurs.html", "The two King Arthurs", "Y ddau Frenin Arthur"),
         ("story-arthur.html", "King Arthur", "Y Brenin Arthur"),
         ("story-smithett-lewis-joseph-glastonbury.html", "Joseph of Arimathea at Glastonbury", "Joseff o Arimathea yn Glastonbury"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("story-croes-naid.html", "The Croes Naid, the cross taken from Wales", "Y Groes Naid, y groes a ddygwyd o Gymru"),
         ("person-gerallt-gymro.html", "Gerald of Wales", "Gerallt Gymro")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In 1191 the monks of Glastonbury, at the word of Henry II, dug up a grave they said was King Arthur’s, to end the Welsh hope of his return; Edward I reburied the bones in 1278 and took Arthur’s crown from Wales in 1284, while Wilson and Blackett found Arthur II buried in his own country.",
  sumCy="Yn 1191 cloddiodd mynaich Glastonbury, ar air Harri II, fedd a ddywedent oedd bedd y Brenin Arthur, i roi diwedd ar obaith y Cymry y deuai’n ôl; ailgladdodd Edward I yr esgyrn yn 1278 a dwyn coron Arthur o Gymru yn 1284, tra cafodd Wilson a Blackett Arthur II wedi’i gladdu yn ei wlad ei hun.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "glastonbury-grave-1191": dict(cy_slug="bedd-glastonbury-1191", picture="c:Glastonbury Abbey Ruins 2.JPG",
        related=["arthur-ii", "two-king-arthurs", "arthur", "smithett-lewis-joseph-glastonbury"],
        subjects=["arthur", "kings", "faith"], dwb=[],
        refs=[(_O, "Gerald of Wales", "De principis instructione and Speculum Ecclesiae", "Latin text, Rolls Series, 1891 and 1873",
               "Gerald’s two eyewitness accounts of the Glastonbury grave and the lead cross.",
               "Dau hanes Gerallt, o lygad y ffynnon, am fedd Glastonbury a’r groes blwm.", ""),
              (_O, "Gerald of Wales", "The Itinerary through Wales and the Description of Wales", "trans. Sir Richard Colt Hoare, Everyman, 1908",
               "Arthur’s court at Caerleon, ‘our famous prince Arthur’, and the old man of Pencader. Free to read.",
               "Llys Arthur yng Nghaerllion, ‘ein tywysog enwog Arthur’, a hen ŵr Pencader. I’w ddarllen am ddim.", _GER),
              (_O, "W. F. Skene", "The Four Ancient Books of Wales, vol. 1", "Edinburgh, 1868",
               "The Stanzas of the Graves from the Black Book of Carmarthen, with the stanza on Arthur’s grave. Free to read.",
               "Englynion y Beddau o Lyfr Du Caerfyrddin, gyda’r englyn am fedd Arthur. I’w ddarllen am ddim.", _SK),
              (_B, "Lewis Thorpe (trans.)", "Gerald of Wales: The Journey through Wales and The Description of Wales", "Penguin, 1978",
               "With an appendix translating Gerald’s two accounts of the 1191 grave.",
               "Gydag atodiad yn cyfieithu dau hanes Gerallt am fedd 1191.", ""),
              (_B, "Alan Wilson and Baram Blackett", "Why Set Out to Find King Arthur Anyway?", "Cymroglyphics, essays",
               "Why the authors set Glastonbury, Tintagel and Cadbury aside and looked for Arthur in Wales.",
               "Pam y rhoddodd yr awduron Glastonbury, Tintagel a Cadbury heibio a chwilio am Arthur yng Nghymru.", ""),
              (_W, "Alan Wilson and Baram Blackett", "King Arthur’s Official Website: British History in the Records", "online",
               "Arthur II, his death in 578 and burial in 579.", "Arthur II, ei farw yn 578 a’i gladdu yn 579.", _WBH)]),
}
