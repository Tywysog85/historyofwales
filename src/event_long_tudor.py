"""The fuller event pages of Tudor and Stuart Wales (age "tudor": from Harri Tudur's landing at Dale to the Welsh
Tract in Pennsylvania, 1485–1682): see src/event_long.py for the format.
Every source in CITES was opened and read before it went in (EDITORIAL.md, "Sources beside the claims").
Kings are kings and princes are princes. Where only Welsh tradition tells a thing (Madog's voyage, the tales of Twm
Siôn Cati), it is told as "Welsh tradition holds".
"""
from refs import P, B, W, JOHN_DAVIES, LAND_OF_MY_FATHERS, CADW
from refs2 import (GLANMOR, GHJ_FOUND, GWYN_WILLIAMS, CONCISE, PARRY, JOHNSTON, GUIDE, ENCYC, BOWEN, DWB, NLW,
                   LOFMARK, OXF_VERSE)

C = "https://creativecommons.org/licenses/"
SA3, SA4, SA2, BY3, BY4, BY2, BY25 = (
    ("CC BY-SA 3.0", C + "by-sa/3.0"), ("CC BY-SA 4.0", C + "by-sa/4.0"), ("CC BY-SA 2.0", C + "by-sa/2.0"),
    ("CC BY 3.0", C + "by/3.0"), ("CC BY 4.0", C + "by/4.0"), ("CC BY 2.0", C + "by/2.0"), ("CC BY 2.5", C + "by/2.5"))
PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/deed.en")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


GRIFFITHS_TUDOR = (B, "Ralph A. Griffiths and Roger S. Thomas", "The Making of the Tudor Dynasty", "Alan Sutton, 1985",
                   "How a family of Anglesey came to the throne, from Owain Tudur to Bosworth.",
                   "Sut y daeth teulu o Fôn i’r orsedd, o Owain Tudur i Bosworth.")
BEIBL = (B, "Prys Morgan", "Beibl i Gymru / A Bible for Wales", "Cymdeithas y Beibl, 1988",
         "The story of the Welsh Bible, told for its four-hundredth year, in Welsh and English.",
         "Hanes y Beibl Cymraeg, a adroddwyd ar ei bedwar canmlwyddiant, yn Gymraeg a Saesneg.")
RECORDE_BK = (B, "Gareth Roberts and Fenny Smith (eds.)", "Robert Recorde: The Life and Times of a Tudor Mathematician",
              "University of Wales Press, 2012",
              "Essays on the Tenby man who gave the world the equals sign.",
              "Ysgrifau ar y gŵr o Ddinbych-y-pysgod a roddodd yr arwydd hafal i’r byd.")
GAUNT = (B, "Peter Gaunt", "A Nation Under Siege: The Civil War in Wales, 1642–48", "HMSO for Cadw, 1991",
         "The Civil Wars in Wales, with the battle of St Fagans and the sieges that followed.",
         "Y Rhyfeloedd Cartref yng Nghymru, gyda brwydr Sain Ffagan a’r gwarchaeau a’u dilynodd.")
POPE = (B, "Dudley Pope", "Harry Morgan’s Way: The Biography of Sir Henry Morgan, 1635–1684", "Secker & Warburg, 1977",
        "A full life of the Monmouthshire man who took Panama.",
        "Bywyd llawn y gŵr o Sir Fynwy a gymerodd Panama.")
VAUGHAN_POEMS = (P, "Alan Rudrum (ed.)", "Henry Vaughan: The Complete Poems", "Penguin, 1976",
                 "Every poem of the Silurist, Silex Scintillans among them.",
                 "Pob cerdd gan y Silwriad, Silex Scintillans yn eu plith.")
WYNN_LLWYD = (B, "M. Wynn Thomas", "Morgan Llwyd", "University of Wales Press (Writers of Wales), 1984",
              "A short study of the Wrexham Puritan and his Book of the Three Birds.",
              "Astudiaeth fer o Biwritan Wrecsam a’i Lyfr y Tri Aderyn.")
BROWNING = (B, "Charles H. Browning", "Welsh Settlement of Pennsylvania", "William J. Campbell, Philadelphia, 1912",
            "The Welsh Quakers, the barony Penn promised them and the townships they built.",
            "Y Crynwyr Cymreig, y farwniaeth a addawodd Penn iddynt a’r trefgorddau a godwyd ganddynt.")


def _wiki(t, note_en, note_cy, slug):
    return dict(short=("Wikipedia", "Wikipedia"), t=t, by=("Wikipedia", "Wikipedia"), note=(note_en, note_cy),
                url="https://en.wikipedia.org/wiki/" + slug, lang="en")


def _dwb(t, by_en, by_cy, note_en, note_cy, slug):
    return dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t=t, by=(by_en, by_cy),
                note=(note_en, note_cy), url="https://biography.wales/article/" + slug, lang="en")


def _nlw(t, note_en, note_cy, path):
    return dict(short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), t=t,
                by=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), note=(note_en, note_cy),
                url="https://www.library.wales/" + path, lang="en")


CITES = {
    # ---------- biographies and libraries ----------
    "tu-rhys-dwb": _dwb(
        "Rhys ap Thomas, Sir (1449–1525), the chief Welsh supporter of Henry VII",
        "Sir James Frederick Rees, Dictionary of Welsh Biography, 1959", "Syr James Frederick Rees, Y Bywgraffiadur Cymreig, 1959",
        "He was in touch with Henry while Henry was an exile in Brittany; when Henry landed he joined him near Welshpool with levies from the Tywi valley and was knighted on the field of Bosworth, 22 August 1485; in November 1485 he was made constable and steward of Brecknock, chamberlain of Carmarthen and Cardigan and steward of Builth; Knight of the Garter on 22 April 1505, he held “a great tournament to celebrate his admission to the Order of the Garter” at Carew, with the leading families of Wales invited; he died in 1525 and was buried at the Greyfriars, Carmarthen, and later moved to St Peter’s, where the tomb was restored in 1865.",
        "Bu mewn cysylltiad â Harri tra oedd Harri’n alltud yn Llydaw; pan laniodd Harri ymunodd ag ef ger y Trallwng gyda gwŷr o ddyffryn Tywi, ac fe’i hurddwyd yn farchog ar faes Bosworth, 22 Awst 1485; ym mis Tachwedd 1485 fe’i gwnaed yn gwnstabl a stiward arglwyddiaeth Brycheiniog, siambrlen Caerfyrddin ac Aberteifi a stiward Buallt; yn Farchog y Gardas ar 22 Ebrill 1505, cynhaliodd dwrnamaint mawr yng Nghaeriw i ddathlu ei dderbyn i Urdd y Gardas, gan wahodd prif deuluoedd Cymru; bu farw yn 1525 a’i gladdu yn y Brodyr Llwydion, Caerfyrddin, ac yn ddiweddarach symudwyd ef i eglwys San Pedr, lle adferwyd y beddrod yn 1865.",
        "s-RHYS-APT-1449"),
    "tu-aled-dwb": _dwb(
        "Tudur Aled (fl. 1480–1526), poet",
        "J. E. Caerwyn Williams, Dictionary of Welsh Biography, 1959", "J. E. Caerwyn Williams, Y Bywgraffiadur Cymreig, 1959",
        "Born in the parish of Llansannan, a pupil of Dafydd ab Edmwnd; he was “one of the two bards responsible for the holding” of the Caerwys eisteddfod, which the article dates 1524, held “to bring into order, and establish some form of control over, the poets and their craft”, and he was made a chaired teacher there; Sir Rhys ap Thomas was among his patrons; he died at Carmarthen and was buried in the friars’ graveyard in the habit of a Grey Friar.",
        "Ganed ym mhlwyf Llansannan, disgybl i Ddafydd ab Edmwnd; roedd yn un o’r ddau fardd a fu’n gyfrifol am gynnal eisteddfod Caerwys, a ddyddir yn 1524 yn yr erthygl, i ddwyn trefn ar y beirdd a’u crefft; fe’i gwnaed yn athro cadeiriog yno; roedd Syr Rhys ap Thomas ymhlith ei noddwyr; bu farw yng Nghaerfyrddin a’i gladdu ym mynwent y brodyr yn abid Brawd Llwyd.",
        "s-TUDU-ALE-1480"),
    "tu-sdr-dwb": _dwb(
        "Rhys, John David (Siôn Dafydd Rhys, 1534–1609?), physician and grammarian",
        "Sir Thomas Parry, Dictionary of Welsh Biography, 1959", "Syr Thomas Parry, Y Bywgraffiadur Cymreig, 1959",
        "“Born in Llanfaethlu, Anglesey, of a humble family”; he spent time at Christ Church, Oxford, left for the Continent about 1555 and became “a member of the University of Siena, where he graduated as a doctor of medicine”; he taught at a school in Pistoia and printed De Italica Pronunciatione at Padua in 1569, “probably intended for the use of Welshmen visiting Italy”; back in Wales by 1579, a physician at Cardiff by 1583, he settled at Clun Hir in Brecknock; his Cambrobrytannicae Cymraecaeve Linguae Institutiones et Rudimenta (1592), paid for by Sir Edward Stradling of St Donats, was written in Latin to make the Welsh language and the bardic tradition known beyond Wales; beside the grammar it holds “a lengthy and laborious discussion of Welsh prosody”, much of it taken from the bardic treatises, and knowledge found nowhere else.",
        "Ganed yn Llanfaethlu, Môn, o deulu cyffredin; bu yng Ngholeg Christ Church, Rhydychen, aeth i’r Cyfandir tua 1555 a dod yn aelod o Brifysgol Siena, lle graddiodd yn feddyg; bu’n athro mewn ysgol yn Pistoia ac argraffodd De Italica Pronunciatione yn Padua yn 1569, at ddefnydd Cymry yn yr Eidal yn ôl pob tebyg; yn ôl yng Nghymru erbyn 1579, yn feddyg yng Nghaerdydd erbyn 1583, ymsefydlodd yng Nghlun Hir ym Mrycheiniog; ysgrifennwyd ei Cambrobrytannicae Cymraecaeve Linguae Institutiones et Rudimenta (1592), a dalwyd amdano gan Syr Edward Stradling o Sain Dunwyd, mewn Lladin i wneud yr iaith Gymraeg a thraddodiad y beirdd yn hysbys y tu hwnt i Gymru; ochr yn ochr â’r gramadeg mae ynddo drafodaeth hir ar gerdd dafod, llawer ohoni o ddosbarthiadau’r beirdd, a gwybodaeth na cheir mohoni yn unman arall.",
        "s-RHYS-DAV-1534"),
    "tu-prichard-dwb": _dwb(
        "Prichard, Rhys (‘Yr Hen Ficer’; 1579?–1644), cleric and poet",
        "David Gwenallt Jones, Dictionary of Welsh Biography, 1959", "David Gwenallt Jones, Y Bywgraffiadur Cymreig, 1959",
        "Born “in all probability at Llandovery”; given the living of Llandovery in 1602 and made chancellor of St Davids on 14 September 1626; he died about December 1644; Stephen Hughes printed his verses in parts, in 1659 and with a fourth part in 1672, and in 1681 brought out the first complete edition, under the title Canwyll y Cymry.",
        "Ganed yn Llanymddyfri yn ôl pob tebyg; cafodd fywoliaeth Llanymddyfri yn 1602 ac fe’i gwnaed yn ganghellor Tyddewi ar 14 Medi 1626; bu farw tua Rhagfyr 1644; argraffodd Stephen Hughes ei benillion fesul rhan, yn 1659 a chyda phedwaredd ran yn 1672, ac yn 1681 cyhoeddodd yr argraffiad cyflawn cyntaf, dan y teitl Canwyll y Cymry.",
        "s-PRIC-RHY-1579"),
    "tu-harp-nlw": _nlw(
        "Wales’s first eisteddfodic trophy visits the National Library",
        "Under the bardic rules called the Statute of Gruffudd ap Cynan the best harper received a silver harp; at Caerwys in 1523 Rhisiart ap Hywel of Mostyn was “to give the badge of the silver harp to the best harper of North Wales”, and in 1567 his grandson William Mostyn “had the gift and bestowing of the silver harp”; the gatherings were meant to tell true bards from mere entertainers and beggars; kept at Mostyn Hall, the harp is “the earliest surviving Welsh eisteddfodic trophy”.",
        "Dan y rheolau barddol a elwir Statud Gruffudd ap Cynan câi’r telynor gorau delyn arian; yng Nghaerwys yn 1523 roedd Rhisiart ap Hywel o Fostyn i roi bathodyn y delyn arian i delynor gorau Gogledd Cymru, ac yn 1567 gan ei ŵyr William Mostyn yr oedd yr hawl i roi’r delyn arian; bwriad y cynulliadau oedd gwahanu’r gwir feirdd oddi wrth ddiddanwyr a chardotwyr; fe’i cadwyd ym Mhlas Mostyn, a dyma’r tlws eisteddfodol Cymreig hynaf sydd wedi goroesi.",
        "about-nlw/press-and-news/press-releases/2018-press-releases/waless-first-eisteddfodic-trophy-visits-the-national-library"),
    "tu-mostyn": dict(
        short=("Mostyn Estates", "Ystadau Mostyn"), t="The Caerwys Eisteddfodau of 1523 and 1567/8",
        by=("Mostyn Estates", "Ystadau Mostyn"),
        note=("Richard ap Hywel of Mostyn (c.1468–1540) was the lead commissioner of the eisteddfod of 1523, and William Mostyn (c.1521–76) prepared that of 1567/8, under a commission “granted under the authority of Elizabeth I” and still kept at Mostyn Hall; the gatherings set the trained masters of the bardic crafts apart from unskilled performers, and those found worthy received a licence or degree to carry on their art.",
              "Rhisiart ap Hywel o Fostyn (c.1468–1540) oedd prif gomisiynydd eisteddfod 1523, a William Mostyn (c.1521–76) a baratôdd un 1567/8, dan gomisiwn a roddwyd dan awdurdod Elisabeth I ac a gedwir o hyd ym Mhlas Mostyn; gosododd y cynulliadau feistri hyfforddedig y crefftau barddol ar wahân i berfformwyr di-grefft, a chafodd y rhai teilwng drwydded neu radd i ddal ati â’u celfyddyd."),
        url="https://www.mostynestates.co.uk/the-caerwys-eisteddfodau-of-1523-and-15678/", lang="en"),
    "tu-nt-nlw": _nlw(
        "William Salesbury’s New Testament",
        "A law of 1563 directed the bishops of the Welsh dioceses and the bishop of Hereford to have the Bible and the Book of Common Prayer translated into Welsh “by 1st March 1567”; the Welsh Prayer Book came out on 6 May 1567 and the New Testament on 7 October 1567, published by Humphrey Toy and printed in London by Henry Denham; Salesbury translated the whole Prayer Book and most of the New Testament, with parts by Richard Davies and Thomas Huet; he spelled many words to look like their Latin roots.",
        "Gorchmynnodd deddf 1563 i esgobion esgobaethau Cymru ac esgob Henffordd drefnu cyfieithu’r Beibl a’r Llyfr Gweddi Gyffredin i’r Gymraeg erbyn 1 Mawrth 1567; daeth y Llyfr Gweddi allan ar 6 Mai 1567 a’r Testament Newydd ar 7 Hydref 1567, wedi’u cyhoeddi gan Humphrey Toy a’u hargraffu yn Llundain gan Henry Denham; cyfieithodd Salesbury y Llyfr Gweddi cyfan a’r rhan fwyaf o’r Testament Newydd, gyda rhannau gan Richard Davies a Thomas Huet; sillafodd lawer o eiriau i edrych fel eu gwreiddiau Lladin.",
        "discover/digital-gallery/printed-material/william-salesburys-new-testament"),
    "tu-1588-nlw": _nlw(
        "The 1588 Welsh Bible",
        "The Act of 1563 wanted the Welsh Bible and Prayer Book by “Saint David’s Day, 1567”; William Morgan “appears to have taken it upon himself to undertake the huge task in about 1578”, translating from the Hebrew and Greek and adapting Salesbury’s New Testament; the folio of 1588 was “printed in black letter by the deputies of Christopher Barker, the Queen’s Printer”, for use in churches; it is “the foundation stone on which modern Welsh literature has been based”, and Morgan shaped the classical language of the poets into the literary Welsh used today.",
        "Roedd Deddf 1563 am weld y Beibl a’r Llyfr Gweddi yn Gymraeg erbyn Gŵyl Ddewi 1567; ymgymerodd William Morgan â’r gwaith mawr ei hun tua 1578, gan gyfieithu o’r Hebraeg a’r Groeg ac addasu Testament Newydd Salesbury; argraffwyd ffolio 1588 mewn llythyren ddu gan ddirprwyon Christopher Barker, Argraffydd y Frenhines, i’w ddefnyddio yn yr eglwysi; dyma’r maen sylfaen y codwyd llenyddiaeth Gymraeg fodern arno, a lluniodd Morgan iaith glasurol y beirdd yn Gymraeg llenyddol a ddefnyddir heddiw.",
        "discover/digital-gallery/printed-material/1588-welsh-bible/"),
}


CITES.update({
    # ---------- Wikipedia articles, each opened and read ----------
    "tu-henry7-wiki": _wiki(
        "Henry VII of England",
        "Henry sailed “with a small French and Scottish force” and landed “at Mill Bay near Dale, Pembrokeshire”, marching with his uncle Jasper and the earl of Oxford; Wales was “historically a Lancastrian stronghold” and Henry “owed the support he gathered to his Welsh birth and ancestry”; his family, “an old, established Anglesey family”, claimed descent from Cadwaladr; he gathered “about 5,000–6,000 soldiers” and won at Bosworth on 22 August 1485; he carried the red dragon with the standard of St George “on his procession through London after the victory”; his son Arthur, born 19 September 1486, was “named after the legendary King Arthur”.",
        "Hwyliodd Harri gyda llu bychan o Ffrainc a’r Alban a glanio ym Mill Bay ger Dale, Sir Benfro, gan orymdeithio gyda’i ewythr Siasbar ac iarll Rhydychen; roedd Cymru’n gadarnle i Lancaster, ac i’w eni a’i dras Gymreig y talai Harri am y gefnogaeth a gafodd; hawliai ei deulu, hen deulu o Fôn, eu bod yn disgyn o Gadwaladr; casglodd tua 5,000–6,000 o filwyr ac enillodd ym Mosworth ar 22 Awst 1485; cariodd y ddraig goch gyda baner San Siôr yn ei orymdaith drwy Lundain wedi’r fuddugoliaeth; ei fab Arthur, a anwyd 19 Medi 1486, a enwyd ar ôl y Brenin Arthur.",
        "Henry_VII_of_England"),
    "tu-bosworth-wiki": _wiki(
        "Battle of Bosworth Field",
        "Henry “landed in his native Wales, at Mill Bay (near Dale)” on 7 August 1485 and took Dale Castle; at Haverfordwest Sir Walter Herbert failed to move against him and two of his officers went over to Henry; Henry marched by Aberystwyth while Rhys ap Thomas, “the leading figure in West Wales”, took a southern road, recruiting as he went, with a force “variously estimated at 500 or 2,000 men”; Henry had offered him the lieutenancy of all Wales; they met at Cefn Digoll, Welshpool, and by 15 or 16 August were making for Shrewsbury; the battle was fought on 22 August 1485; the Burgundian chronicler Molinet wrote that “a Welshman struck the death-blow with a halberd”, and Guto’r Glyn’s poem suggests men led by Rhys ap Thomas; Henry was proclaimed king on Crown Hill near Stoke Golding.",
        "Glaniodd Harri yn ei Gymru enedigol, ym Mill Bay ger Dale, ar 7 Awst 1485 a chymryd castell Dale; yn Hwlffordd methodd Syr Walter Herbert â symud yn ei erbyn ac aeth dau o’i swyddogion drosodd at Harri; gorymdeithiodd Harri drwy Aberystwyth tra cymerodd Rhys ap Thomas, prif ŵr gorllewin Cymru, ffordd ddeheuol, gan godi gwŷr ar ei daith, gyda llu o 500 neu 2,000 yn ôl gwahanol amcangyfrifon; roedd Harri wedi cynnig iddo raglawiaeth Cymru gyfan; cyfarfuant ar Gefn Digoll, y Trallwng, ac erbyn 15 neu 16 Awst roeddent ar eu ffordd i’r Amwythig; ymladdwyd y frwydr ar 22 Awst 1485; ysgrifennodd y croniclwr Molinet mai Cymro a darodd yr ergyd angheuol â halbard, ac awgryma cerdd Guto’r Glyn mai gwŷr dan Rhys ap Thomas a wnaeth; cyhoeddwyd Harri’n frenin ar Crown Hill ger Stoke Golding.",
        "Battle_of_Bosworth_Field"),
    "tu-rhys-wiki": _wiki(
        "Rhys ap Thomas",
        "Sir Rhys ap Thomas (c. 1449–1525) was “instrumental in the victory of Henry Tudor” at Bosworth, where by a ballad of the time his men stopped the duke of Norfolk’s attack; he was made a knight banneret after taking Lord Audley in 1497 and a Knight of the Garter in 1505, which he celebrated with “a great tournament at Carew Castle in 1507”; he was justiciar of South Wales; he died at Carmarthen Priory in 1525, and his tomb was later moved to St Peter’s Church, Carmarthen.",
        "Bu Syr Rhys ap Thomas (c. 1449–1525) yn allweddol i fuddugoliaeth Harri Tudur ym Mosworth, lle, yn ôl baled o’r cyfnod, yr ataliodd ei wŷr ymosodiad dug Norfolk; fe’i gwnaed yn farchog baner wedi iddo ddal yr Arglwydd Audley yn 1497 ac yn Farchog y Gardas yn 1505, a dathlodd hynny â thwrnamaint mawr yng nghastell Caeriw yn 1507; bu’n ustus De Cymru; bu farw ym Mhriordy Caerfyrddin yn 1525, a symudwyd ei feddrod yn ddiweddarach i eglwys San Pedr, Caerfyrddin.",
        "Rhys_ap_Thomas"),
    "tu-carew-wiki": _wiki(
        "Carew Castle",
        "Rhys ap Thomas came by Carew when the de Carews mortgaged it; in the late fifteenth century he “extended the castle with luxurious apartments with many Tudor features”, remodelling the great hall and building the lesser hall; Sir John Perrot took the castle in 1558 and built the long north range; Carew’s tidal mill is “the only restored tidal mill in Wales”.",
        "Daeth Caeriw i Rhys ap Thomas pan forgeisiodd teulu de Carew ef; ar ddiwedd y bymthegfed ganrif estynnodd y castell â fflatiau moethus gyda llawer o nodweddion Tuduraidd, gan ail-lunio’r neuadd fawr a chodi’r neuadd lai; cymerodd Syr John Perrot y castell yn 1558 a chodi’r adain hir ogleddol; melin lanw Caeriw yw’r unig felin lanw a adferwyd yng Nghymru.",
        "Carew_Castle"),
    "tu-arthur-wiki": _wiki(
        "Arthur, Prince of Wales",
        "Arthur was born on the night of 19/20 September 1486 at St Swithun’s Priory in Winchester, which was identified with Camelot; the name and the place were chosen to “emphasise the Welsh origin of the Tudors”; the Council of Wales and the Marches was set up for him in 1490 under Jasper Tudor, and by 1493 he lived at Ludlow; he married Catherine of Aragon at St Paul’s on 14 November 1501, died at Ludlow on 2 April 1502, six months short of sixteen, and was buried in Worcester Cathedral.",
        "Ganed Arthur ar noson 19/20 Medi 1486 ym Mhriordy San Swithun yng Nghaerwynt, a gysylltid â Chamelot; dewiswyd yr enw a’r lle i bwysleisio tras Gymreig y Tuduriaid; sefydlwyd Cyngor Cymru a’r Gororau ar ei gyfer yn 1490 dan Siasbar Tudur, ac erbyn 1493 roedd yn byw yn Llwydlo; priododd Gatrin o Aragon yn eglwys Sant Paul ar 14 Tachwedd 1501, bu farw yn Llwydlo ar 2 Ebrill 1502, chwe mis cyn ei ben-blwydd yn un ar bymtheg, a’i gladdu yn Eglwys Gadeiriol Caerwrangon.",
        "Arthur,_Prince_of_Wales"),
    "tu-amerike-wiki": _wiki(
        "Richard Amerike",
        "Richard Amerike or ap Meryk (c. 1440–1503), merchant, king’s customs officer at Bristol from 1486 and later sheriff of Bristol; his name is the Welsh ap Meurig, “son of Meurig”, and the one record of his day says he came from Chepstow; with Arthur Kemys he paid John Cabot the £20 a year granted to him on 13 December 1497, as the Cabot Roll shows; the antiquary Alfred Hudd proposed in 1908 that America took its name from him; historians have found no document proving that he paid for the voyages, and most hold that America is named after Amerigo Vespucci.",
        "Richard Amerike neu ap Meryk (c. 1440–1503), masnachwr, swyddog tollau’r brenin ym Mryste o 1486 ac yn ddiweddarach siryf Bryste; ap Meurig yw ei enw yn Gymraeg, a dywed yr unig gofnod o’i ddydd mai o Gas-gwent y deuai; gydag Arthur Kemys talodd i John Cabot yr £20 y flwyddyn a roddwyd iddo ar 13 Rhagfyr 1497, fel y dengys Rhôl Cabot; cynigiodd yr hynafiaethydd Alfred Hudd yn 1908 mai ohono ef y cafodd America ei henw; ni chafodd haneswyr ddogfen sy’n profi iddo dalu am y mordeithiau, a daliai’r rhan fwyaf mai ar ôl Amerigo Vespucci yr enwyd America.",
        "Richard_Amerike"),
    "tu-caerwys-wiki": _wiki(
        "Caerwys",
        "Tudur Aled was present at the Caerwys eisteddfod of 1523, in the reign of Henry VIII; Elizabeth I “sanctioned” a second in 1567, and Simwnt Fychan was made pencerdd, chief bard; Domesday Book calls Caerwys a “small market town”.",
        "Roedd Tudur Aled yn eisteddfod Caerwys yn 1523, yn nheyrnasiad Harri VIII; caniataodd Elisabeth I ail eisteddfod yn 1567, a gwnaed Simwnt Fychan yn bencerdd; mae Llyfr Domesday yn galw Caerwys yn dref farchnad fechan.",
        "Caerwys"),
    "tu-acts-wiki": _wiki(
        "Laws in Wales Acts 1535 and 1542",
        "The Act of 1535 had royal assent on 14 April 1536: Wales was to be “incorporated, united and annexed to and with this his Realm of England”, and the Act set out to “utterly to extirp all and singular the sinister Usages and Customs” that differed from English law; the marcher lordships were ended and five new counties made, Monmouth, Brecknock, Radnor, Montgomery and Denbigh, giving thirteen; Wales sent members to Parliament; “All courts in Wales were to be conducted in the English language, not Welsh”; the Council of Wales and the Marches was put on a legal footing and the Court of Great Sessions set up; the Welsh gentry “saw the acts as bringing legal equality with English citizens”; the Act was repealed in 1993.",
        "Cafodd Deddf 1535 gydsyniad brenhinol ar 14 Ebrill 1536: roedd Cymru i’w hymgorffori, ei huno a’i chysylltu â theyrnas Lloegr, a cheisiai’r Ddeddf ddileu’n llwyr bob arfer ac arferiad a wahaniaethai oddi wrth gyfraith Lloegr; daeth arglwyddiaethau’r Mers i ben a gwnaed pum sir newydd, Mynwy, Brycheiniog, Maesyfed, Trefaldwyn a Dinbych, gan roi tair ar ddeg; anfonai Cymru aelodau i’r Senedd; roedd pob llys yng Nghymru i’w gynnal yn Saesneg, nid yn Gymraeg; rhoddwyd Cyngor Cymru a’r Gororau ar sail gyfreithiol a sefydlwyd Llys y Sesiwn Fawr; gwelai uchelwyr Cymru’r deddfau’n dod â chydraddoldeb cyfreithiol â dinasyddion Lloegr; diddymwyd y Ddeddf yn 1993.",
        "Laws_in_Wales_Acts_1535_and_1542"),
    "tu-sessions-wiki": _wiki(
        "Court of Great Sessions in Wales",
        "Set up under the Laws in Wales Act 1542, the court met twice a year in each county on four circuits: Chester (Flint, Denbigh, Montgomery), North Wales (Anglesey, Caernarfon, Merioneth), Brecon (Brecon, Glamorgan, Radnor) and Carmarthen (Carmarthen, Cardigan, Pembroke), while Monmouthshire went to the Oxford circuit of the English assizes; it gave English law in the English language; it sat until its abolition in 1830, and the National Library of Wales keeps its records.",
        "Sefydlwyd dan Ddeddf Cyfreithiau yng Nghymru 1542, a chyfarfu’r llys ddwywaith y flwyddyn ym mhob sir ar bedair cylchdaith: Caer (y Fflint, Dinbych, Trefaldwyn), Gogledd Cymru (Môn, Caernarfon, Meirionnydd), Aberhonddu (Brycheiniog, Morgannwg, Maesyfed) a Chaerfyrddin (Caerfyrddin, Aberteifi, Penfro), tra aeth Sir Fynwy i gylchdaith Rhydychen brawdlysoedd Lloegr; rhoddai gyfraith Lloegr yn yr iaith Saesneg; eisteddodd hyd ei ddiddymu yn 1830, a cheidw’r Llyfrgell Genedlaethol ei gofnodion.",
        "Court_of_Great_Sessions_in_Wales"),
    "tu-yny-wiki": _wiki(
        "Yny lhyvyr hwnn",
        "The first book printed in Welsh, printed in London in 1546 by Edward Whitchurch for Sir John Price of Brecon, secretary of the Council of Wales and the Marches; it holds the first printed Welsh alphabet, a calendar of saints, a monthly forecast for farmers and prayers like those of the primers of the day; the National Library of Wales has the only known copy, given by Sir John Williams in 1908.",
        "Y llyfr cyntaf a argraffwyd yn Gymraeg, a argraffwyd yn Llundain yn 1546 gan Edward Whitchurch i Syr John Price o Aberhonddu, ysgrifennydd Cyngor Cymru a’r Gororau; ynddo mae’r wyddor Gymraeg brintiedig gyntaf, calendr o seintiau, rhagolwg misol i ffermwyr a gweddïau tebyg i rai llyfrau gweddi’r dydd; ceidw’r Llyfrgell Genedlaethol yr unig gopi y gwyddys amdano, rhodd Syr John Williams yn 1908.",
        "Yny_lhyvyr_hwnn"),
    "tu-salesbury-wiki": _wiki(
        "William Salesbury",
        "Born before 1520 in the parish of Llansannan, he learned Hebrew, Greek and Latin at Oxford, and by 1540 lived at Plas Isa, Llanrwst; his A dictionary in Englyshe and Welshe was printed in 1547 by John Waley “at London in Foster Lane”; the same year he printed Oll synnwyr pen Kembero ygyd, 930 Welsh proverbs gathered by Gruffudd Hiraethog, and urged the Welsh, “mynwch yr yscrythur lan yn ych iaith”, insist on having Holy Scripture in your language; his New Testament came out on 7 October 1567, with parts by Richard Davies and Thomas Huet, and he translated the Book of Common Prayer; critics found his spelling full of “Latinisms”; he died about 1580.",
        "Ganed cyn 1520 ym mhlwyf Llansannan, dysgodd Hebraeg, Groeg a Lladin yn Rhydychen, ac erbyn 1540 roedd yn byw ym Mhlas Isa, Llanrwst; argraffwyd ei A dictionary in Englyshe and Welshe yn 1547 gan John Waley yn Foster Lane, Llundain; yr un flwyddyn argraffodd Oll synnwyr pen Kembero ygyd, 930 o ddiarhebion Cymraeg a gasglwyd gan Ruffudd Hiraethog, ac anogodd y Cymry: “mynwch yr yscrythur lan yn ych iaith”; daeth ei Destament Newydd allan ar 7 Hydref 1567, gyda rhannau gan Richard Davies a Thomas Huet, a chyfieithodd y Llyfr Gweddi Gyffredin; teimlai beirniaid fod ei sillafu’n llawn Lladinaethau; bu farw tua 1580.",
        "William_Salesbury"),
    "tu-recorde-wiki": _wiki(
        "Robert Recorde",
        "Born at Tenby about 1510; at Oxford from about 1525, he took his doctorate of medicine at Cambridge in 1545; physician and mathematician, controller of the Royal Mint and comptroller of mines and monies in Ireland; he wrote The Grounde of Artes (1543), the first English-language book on algebra, The Pathway to Knowledge (1551), The Castle of Knowledge (1556) and The Whetstone of Witte (1557), where the equals sign first appears in print, “bicause noe .2. thynges, can be moare equalle”; in 1557 he brought the plus and minus signs to English readers; arrested for debt, he died in the King’s Bench prison, Southwark, by the middle of June 1558.",
        "Ganed yn Ninbych-y-pysgod tua 1510; yn Rhydychen o tua 1525, cymerodd ddoethuriaeth mewn meddygaeth yng Nghaergrawnt yn 1545; meddyg a mathemategydd, rheolwr y Bathdy Brenhinol a rheolwr mwyngloddiau ac arian yn Iwerddon; ysgrifennodd The Grounde of Artes (1543), y llyfr algebra cyntaf yn Saesneg, The Pathway to Knowledge (1551), The Castle of Knowledge (1556) a The Whetstone of Witte (1557), lle mae’r arwydd hafal yn ymddangos mewn print gyntaf, “am na all dim dau beth fod yn fwy hafal”; yn 1557 cyflwynodd yr arwyddion plws a minws i ddarllenwyr Saesneg; wedi’i ddal am ddyled, bu farw yng ngharchar King’s Bench, Southwark, erbyn canol Mehefin 1558.",
        "Robert_Recorde"),
    "tu-twm-wiki": _wiki(
        "Twm Siôn Cati",
        "Thomas Jones was born at Porth y Ffynnon near Tregaron, in August 1532 by the record of John Dee; he fled to Geneva in 1557 and was “pardoned of his offences in 1559”; a bard whose manuscripts begin about 1570, he helped George Owen, Lewys Dwnn and “the officers of the Heralds College” with the pedigrees of Welsh families, and his manuscripts are at the National Library; in 1607 he married Joan, widow of Thomas Williams of Ystrad-ffin; he died in 1609; the tales make him a trickster who robbed the rich and helped the poor, “The Welsh Robin Hood”, with a cave at Ystrad-ffin near Rhandir-mwyn; T. J. Llewelyn Prichard’s novel of his adventures came out in 1828.",
        "Ganed Thomas Jones ym Mhorth y Ffynnon ger Tregaron, ym mis Awst 1532 yn ôl cofnod John Dee; ffodd i Genefa yn 1557 a chafodd bardwn am ei droseddau yn 1559; bardd y mae ei lawysgrifau’n dechrau tua 1570, helpodd George Owen, Lewys Dwnn a swyddogion Coleg yr Herodron gydag achau teuluoedd Cymru, ac mae ei lawysgrifau yn y Llyfrgell Genedlaethol; yn 1607 priododd Joan, gweddw Thomas Williams o Ystrad-ffin; bu farw yn 1609; yn y chwedlau mae’n gnaf a ddygai oddi ar y cyfoethog a helpu’r tlawd, “Robin Hood Cymru”, gydag ogof yn Ystrad-ffin ger Rhandir-mwyn; cyhoeddwyd nofel T. J. Llewelyn Prichard am ei anturiaethau yn 1828.",
        "Twm_Siôn_Cati"),
    "tu-bible-wiki": _wiki(
        "Bible translations into Welsh",
        "An Act of 1563 told “the Anglican Bishops in Wales and Hereford” to see to translations of the Bible and the Prayer Book; Salesbury’s New Testament “was issued on 7 October 1567”; William Morgan’s whole Bible of 1588 was the Welsh Bible most used for centuries; Richard Parry and John Davies revised it, polishing the language and bringing it closer to the King James Version of 1611, and their revision “was published in 1620”; in 1630 the smaller “Y Beibl Bach”, the little Bible, was “intended for use in the home”; the Bible and Prayer Book gave Welsh standing as a language of worship and helped it live on as the everyday tongue.",
        "Gorchmynnodd Deddf 1563 i esgobion Cymru a Henffordd drefnu cyfieithu’r Beibl a’r Llyfr Gweddi; cyhoeddwyd Testament Newydd Salesbury ar 7 Hydref 1567; Beibl cyfan William Morgan yn 1588 oedd y Beibl Cymraeg a ddefnyddiwyd fwyaf am ganrifoedd; diwygiodd Richard Parry a John Davies ef, gan goethi’r iaith a’i dwyn yn nes at Fersiwn y Brenin Iago 1611, a chyhoeddwyd eu diwygiad yn 1620; yn 1630 bwriadwyd Y Beibl Bach, llai o faint, i’w ddefnyddio ar yr aelwyd; rhoddodd y Beibl a’r Llyfr Gweddi statws i’r Gymraeg fel iaith addoli a’i helpu i fyw fel iaith bob dydd.",
        "Bible_translations_into_Welsh"),
    "tu-robert-wiki": _wiki(
        "Gruffydd Robert",
        "Gruffydd Robert (1527–1598), of Caernarfonshire, MA of Christ Church, Oxford, in 1555 and archdeacon of Anglesey in 1558, kept the old faith and left Wales with his uncle Morys Clynnog after Elizabeth came to the throne; in Rome by January 1563, he was ordained and served the English Hospice; by 1567 he was in Milan in the service of Cardinal Borromeo; the first part of his grammar, Dosbarth Byrr ar y rhann gyntaf i ramadeg Cymraeg, came out in Milan on St David’s Day 1567, written as a talk between Gruffydd and Clynnog in a vineyard; he died in the archbishop’s palace at Milan on 15 May 1598.",
        "Cadwodd Gruffydd Robert (1527–1598), o Sir Gaernarfon, MA o Christ Church, Rhydychen, yn 1555 ac archddiacon Môn yn 1558, yr hen ffydd a gadael Cymru gyda’i ewythr Morys Clynnog wedi i Elisabeth ddod i’r orsedd; yn Rhufain erbyn Ionawr 1563, fe’i hordeiniwyd a bu’n gwasanaethu’r Ysbyty Seisnig; erbyn 1567 roedd ym Milan yng ngwasanaeth y Cardinal Borromeo; daeth rhan gyntaf ei ramadeg, Dosbarth Byrr ar y rhann gyntaf i ramadeg Cymraeg, allan ym Milan ar Ddydd Gŵyl Dewi 1567, ar ffurf sgwrs rhwng Gruffydd a Chlynnog mewn gwinllan; bu farw ym mhalas yr archesgob ym Milan ar 15 Mai 1598.",
        "Gruffydd_Robert"),
    "tu-jesus-wiki": _wiki(
        "Jesus College, Oxford",
        "Founded by royal charter of Elizabeth I on 27 June 1571; Hugh Price, “a churchman from Brecon”, asked the queen for a college “that he might bestow his estate of the maintenance of certain scholars of Wales”; “often referred to as ‘the Welsh college’”, it was “the pinnacle of the academic ambition of the young men of Wales”, and from 1571 to 1915 only one principal was not Welsh or of Welsh descent; its Jesus Professor of Celtic is the only such chair at an English university; the Red Book of Hergest belongs to the college; David Powel, thought to be its first graduate, published the first printed history of Wales in 1584.",
        "Sefydlwyd drwy siarter frenhinol Elisabeth I ar 27 Mehefin 1571; gofynnodd Hugh Price, eglwyswr o Aberhonddu, i’r frenhines am goleg er mwyn rhoi ei ystad at gynnal ysgolheigion o Gymru; gelwir ef yn aml yn ‘goleg y Cymry’, a dyma oedd pinacl uchelgais ysgolheigaidd dynion ifanc Cymru; o 1571 hyd 1915 dim ond un pennaeth nad oedd yn Gymro neu o dras Gymreig; ei Athro Celteg Iesu yw’r unig gadair o’r fath mewn prifysgol yn Lloegr; i’r coleg y perthyn Llyfr Coch Hergest; cyhoeddodd David Powel, y credir mai ef oedd ei raddedig cyntaf, yr hanes printiedig cyntaf o Gymru yn 1584.",
        "Jesus_College,_Oxford"),
    "tu-llwyd-wiki": _wiki(
        "Humphrey Llwyd",
        "Born in 1527 at Foxhall, Denbigh; Brasenose College, Oxford; physician to the earl of Arundel; MP for East Grinstead in 1559 and Denbigh Boroughs in 1563; he made “the first printed map of Wales” for Ortelius, a map that stayed in use into the eighteenth century; his Cronica Walliae (1559) was an English version of Brut y Tywysogion, and his Commentarioli Britannicae Descriptionis Fragmentum (1568) coined the term “British Empire”; he died at Denbigh on 31 August 1568 and lies in St Marcella’s, Yr Eglwys Wen.",
        "Ganed yn 1527 yn Foxhall, Dinbych; Coleg Brasenose, Rhydychen; meddyg i iarll Arundel; AS dros East Grinstead yn 1559 a bwrdeistrefi Dinbych yn 1563; lluniodd fap printiedig cyntaf Cymru i Ortelius, map a fu mewn defnydd hyd y ddeunawfed ganrif; fersiwn Saesneg o Frut y Tywysogion oedd ei Cronica Walliae (1559), a bathodd ei Commentarioli Britannicae Descriptionis Fragmentum (1568) y term “British Empire”; bu farw yn Ninbych ar 31 Awst 1568 ac mae’n gorwedd yn Eglwys Sant Marchell, yr Eglwys Wen.",
        "Humphrey_Llwyd"),
    "tu-cambriae-wiki": _wiki(
        "Cambriae Typus",
        "“Made by Elizabethan polymath Humphrey Llwyd” and published by Abraham Ortelius in the Additamentum of 1573 to his atlas Theatrum Orbis Terrarum (the National Library of Wales suggests 1574), it is “the first printed map to show Wales as a separate country”; its names are in Latin, English and Welsh; it has a ship in Cardigan Bay and a sea monster in the Irish Sea; Mercator used it in his atlas of 1607, and it went through five revisions.",
        "Wedi’i wneud gan Humphrey Llwyd, polymath o oes Elisabeth, a’i gyhoeddi gan Abraham Ortelius yn Additamentum 1573 i’w atlas Theatrum Orbis Terrarum (awgryma’r Llyfrgell Genedlaethol 1574), dyma’r map printiedig cyntaf i ddangos Cymru fel gwlad ar wahân; mae’r enwau mewn Lladin, Saesneg a Chymraeg; mae llong ym Mae Ceredigion ac anghenfil môr ym Môr Iwerddon; defnyddiodd Mercator ef yn ei atlas yn 1607, ac aeth drwy bum diwygiad.",
        "Cambriae_Typus"),
    "tu-gwyn-wiki": _wiki(
        "Richard Gwyn",
        "Born about 1537 at Llanidloes; he went to Oxford and then to St John’s College, Cambridge, where he “lived on the charity of the College”; he taught school at Gresford, Overton-on-Dee and elsewhere, and later in secret at Erbistock; arrested in 1579, he escaped from Wrexham gaol, was taken again in 1580 and held at Ruthin, Wrexham and Denbigh; tried at Wrexham in October 1584, he was executed there on 15 October 1584, his last words in Welsh, “Iesu, trugarha wrthyf!”, Jesus, have mercy on me; beatified in 1929, he was made a saint on 25 October 1970, one of the Forty Martyrs of England and Wales; he is patron of the diocese of Wrexham, and his relics are in Wrexham Cathedral; six of his Welsh poems survive.",
        "Ganed tua 1537 yn Llanidloes; aeth i Rydychen ac yna i Goleg Sant Ioan, Caergrawnt, lle bu’n byw ar elusen y coleg; bu’n athro ysgol yn yr Orsedd, Owrtyn a mannau eraill, ac yn ddiweddarach yn ddirgel yn Erbistog; wedi’i ddal yn 1579, dihangodd o garchar Wrecsam, fe’i daliwyd eto yn 1580 a’i gadw yn Rhuthun, Wrecsam a Dinbych; fe’i profwyd yn Wrecsam ym mis Hydref 1584 a’i ddienyddio yno ar 15 Hydref 1584, a’i eiriau olaf yn Gymraeg: “Iesu, trugarha wrthyf!”; fe’i gwynfydwyd yn 1929 a’i wneud yn sant ar 25 Hydref 1970, un o Ddeugain Merthyr Cymru a Lloegr; mae’n nawddsant esgobaeth Wrecsam, ac mae ei greiriau yn Eglwys Gadeiriol Wrecsam; mae chwech o’i gerddi Cymraeg wedi goroesi.",
        "Richard_Gwyn"),
    "tu-aberdulais-wiki": _wiki(
        "Aberdulais Falls",
        "The falls, where the Dulais pours over hard Pennant sandstone, have given power “since 1584”, when they “first provided energy used in the manufacture of copper”, from “ore imported from Cornwall”; copper ended early in the seventeenth century and the site went on to corn-milling and a tinplate works; its modern wheel is “the largest waterwheel generating electricity in Europe”; the National Trust cares for it.",
        "Mae’r rhaeadr, lle mae’r Dulais yn tywallt dros dywodfaen Pennant caled, wedi rhoi pŵer er 1584, pan roddodd ynni gyntaf i wneud copr, o fwyn a fewnforiwyd o Gernyw; daeth y copr i ben yn gynnar yn yr ail ganrif ar bymtheg ac aeth y safle ymlaen i falu ŷd ac i waith tunplat; ei olwyn fodern yw’r olwyn ddŵr fwyaf yn Ewrop sy’n cynhyrchu trydan; yr Ymddiriedolaeth Genedlaethol sy’n gofalu amdano.",
        "Aberdulais_Falls"),
    "tu-powel-wiki": _wiki(
        "David Powel",
        "Powel (c. 1549/52–1598), vicar of Ruabon, went to Jesus College when it was founded and “is thought to have been the college’s first graduate”; he took up Humphrey Llwyd’s English translation of the medieval Welsh chronicles and enlarged it as The Historie of Cambria, now called Wales (1584), the first printed history of Wales; the book spread the story that Madog had reached America about 1170, a story “used to justify English encroachments on the territory of Spanish America”, as in Hakluyt’s Discourse on Western Planting; he also edited Gerald of Wales’s Journey and Description.",
        "Aeth Powel (c. 1549/52–1598), ficer Rhiwabon, i Goleg Iesu pan sefydlwyd ef, a chredir mai ef oedd raddedig cyntaf y coleg; cymerodd gyfieithiad Saesneg Humphrey Llwyd o’r croniclau Cymraeg canoloesol a’i ehangu yn The Historie of Cambria, now called Wales (1584), yr hanes printiedig cyntaf o Gymru; lledaenodd y llyfr yr hanes i Fadog gyrraedd America tua 1170, hanes a ddefnyddiwyd i gyfiawnhau ymwthio Lloegr i diroedd Sbaen yn America, fel yn Discourse on Western Planting Hakluyt; golygodd hefyd Daith a Disgrifiad Gerallt Gymro.",
        "David_Powel"),
    "tu-morgan-wiki": _wiki(
        "William Morgan (bishop)",
        "Born about 1545 at Tŷ Mawr Wybrnant in the parish of Penmachno, probably schooled at Gwydir, then at St John’s College, Cambridge (BA 1568, DD 1583); vicar of Llanrhaeadr-ym-Mochnant from 1578, where he made his translation; his Bible of 1588, the Old Testament from the Hebrew with a revision of Salesbury’s New Testament, is “a major monument in the history of the Welsh language” and let the Welsh read the Bible in their own tongue; bishop of Llandaff in 1595 and of St Asaph in 1601, he died on 10 September 1604; the National Trust keeps Tŷ Mawr as a museum.",
        "Ganed tua 1545 yn Nhŷ Mawr Wybrnant ym mhlwyf Penmachno, cafodd ei addysg yng Ngwydir yn ôl pob tebyg, yna yng Ngholeg Sant Ioan, Caergrawnt (BA 1568, DD 1583); ficer Llanrhaeadr-ym-Mochnant o 1578, lle gwnaeth ei gyfieithiad; mae ei Feibl yn 1588, yr Hen Destament o’r Hebraeg gyda diwygiad o Destament Newydd Salesbury, yn gofeb fawr yn hanes yr iaith Gymraeg ac fe alluogodd y Cymry i ddarllen y Beibl yn eu hiaith eu hunain; yn esgob Llandaf yn 1595 a Llanelwy yn 1601, bu farw ar 10 Medi 1604; ceidw’r Ymddiriedolaeth Genedlaethol Dŷ Mawr yn amgueddfa.",
        "William_Morgan_(bishop)"),
})


CITES.update({
    "tu-button-wiki": _wiki(
        "Thomas Button",
        "Thomas Button (c. 1575–1634), fourth son of Miles Button of Worlton in Glamorgan; in April 1612 he took the ships Resolution and Discovery to look for Henry Hudson and for the North West Passage; he wintered at what is now Port Nelson and named the river the Nelson “after the ship’s master, who had died”; he named the west coast of Hudson Bay “New Wales”; the Resolution was lost to the ice; knighted on 30 August 1616, he became “Admiral of the Irish Coasts”; he was buried at St Margaret’s, Westminster, on 8 April 1634.",
        "Thomas Button (c. 1575–1634), pedwerydd mab Miles Button o Worlton ym Morgannwg; ym mis Ebrill 1612 aeth â’r llongau Resolution a Discovery i chwilio am Henry Hudson ac am Fwlch y Gogledd-orllewin; gaeafodd lle mae Port Nelson heddiw ac enwodd yr afon yn Nelson ar ôl meistr y llong, a fu farw; enwodd arfordir gorllewinol Bae Hudson yn “New Wales”; collwyd y Resolution i’r rhew; fe’i hurddwyd yn farchog ar 30 Awst 1616 a daeth yn Llyngesydd Glannau Iwerddon; fe’i claddwyd yn St Margaret’s, Westminster, ar 8 Ebrill 1634.",
        "Thomas_Button"),
    "tu-myddelton-wiki": _wiki(
        "Hugh Myddelton",
        "Born in 1560 at Galch Hill, Denbighshire; apprenticed to a London goldsmith and later royal jeweller to James I; the New River was dug from 1608 to 1613 and opened on 29 September 1613, “originally some 42 miles (68 km) long”, with the king’s money helping it through in 1612; in 1617 he made great profits from the lead and silver mines of Cardiganshire, Cwmsymlog among them; MP for Denbigh Boroughs; made a baronet on 22 October 1622; he died on 10 December 1631; his statue stands on Islington Green.",
        "Ganed yn 1560 yn y Galch Hill, Sir Ddinbych; prentis i eurych yn Llundain ac yn ddiweddarach gemydd brenhinol i Iago I; cloddiwyd yr Afon Newydd o 1608 hyd 1613 a’i hagor ar 29 Medi 1613, tua 42 milltir (68 km) o hyd yn wreiddiol, gydag arian y brenin yn ei dwyn i ben yn 1612; yn 1617 gwnaeth elw mawr o fwyngloddiau plwm ac arian Sir Aberteifi, Cwmsymlog yn eu plith; AS dros fwrdeistrefi Dinbych; fe’i gwnaed yn farwnig ar 22 Hydref 1622; bu farw ar 10 Rhagfyr 1631; saif ei gerflun ar Islington Green.",
        "Hugh_Myddelton"),
    "tu-davies-wiki": _wiki(
        "John Davies (Mallwyd)",
        "John Davies (c. 1567–1644), a weaver’s son from Llanferres, rector of Mallwyd from 1604 until his death; he is believed to have been the “main editor and reviser of the 1620 edition” of the Welsh Bible and worked on the Prayer Book of 1621; he published a Welsh grammar in Latin, Antiquae linguae Britannicae, in 1621, and in 1632 his dictionary, Antiquae linguae Britannicae … et linguae Latinae dictionarium duplex, Welsh–Latin and Latin–Welsh; “one of the leading scholars of the late Renaissance in Wales”, he died on 15 May 1644 and was buried at Mallwyd.",
        "John Davies (c. 1567–1644), mab gwehydd o Lanferres, rheithor Mallwyd o 1604 hyd ei farw; credir mai ef oedd prif olygydd a diwygiwr argraffiad 1620 o’r Beibl Cymraeg, a bu’n gweithio ar Lyfr Gweddi 1621; cyhoeddodd ramadeg Cymraeg yn Lladin, Antiquae linguae Britannicae, yn 1621, ac yn 1632 ei eiriadur, Antiquae linguae Britannicae … et linguae Latinae dictionarium duplex, Cymraeg–Lladin a Lladin–Cymraeg; yn un o brif ysgolheigion y Dadeni diweddar yng Nghymru, bu farw ar 15 Mai 1644 a’i gladdu ym Mallwyd.",
        "John_Davies_(Mallwyd)"),
    "tu-parry-wiki": _wiki(
        "Richard Parry (bishop)",
        "Richard Parry (1560–1623), son of John ap Harri of Pwllhalog, Cwm, Flintshire, and of Ruthin, bishop of St Asaph; his brother-in-law John Davies “assisted him with the revision of the Welsh Bible and Book of Common Prayer”.",
        "Richard Parry (1560–1623), mab John ap Harri o Bwllhalog, Cwm, Sir y Fflint, a Rhuthun, esgob Llanelwy; bu ei frawd-yng-nghyfraith John Davies yn ei helpu i ddiwygio’r Beibl Cymraeg a’r Llyfr Gweddi Gyffredin.",
        "Richard_Parry_(bishop)"),
    "tu-prys-wiki": _wiki(
        "Edmund Prys",
        "Edmwnd Prys (1542/3–1623), born at Llanrwst, rector of Ffestiniog with its chapel of Maentwrog from 1573 and archdeacon of Merioneth from 5 November 1576; his metrical psalter was added to the new Welsh Book of Common Prayer of 1621; he set aside the strict bardic metres to make the psalms “suitable for congregational singing”; his long contest in verse with Wiliam Cynwal, fifty-four poems, is a key text of the Welsh Renaissance; he was buried at Maentwrog.",
        "Edmwnd Prys (1542/3–1623), a aned yn Llanrwst, rheithor Ffestiniog gyda’i chapel ym Maentwrog o 1573 ac archddiacon Meirionnydd o 5 Tachwedd 1576; ychwanegwyd ei salmau cân at Lyfr Gweddi Gyffredin newydd 1621; rhoddodd y mesurau caeth o’r neilltu i wneud y salmau’n addas i’r gynulleidfa eu canu; mae ei ymryson hir â Wiliam Cynwal, pedair cerdd a hanner cant, yn destun allweddol o’r Dadeni yng Nghymru; fe’i claddwyd ym Maentwrog.",
        "Edmund_Prys"),
    "tu-heylyn-wiki": _wiki(
        "Rowland Heylyn",
        "Rowland Heylyn (1562–1631), son of David Heylyn of Pentreheylin in Powys, schooled at Shrewsbury; with Thomas Myddelton he backed the Welsh Bible of 1630, bound with the Welsh Prayer Book and Edmwnd Prys’s psalms; he also saw John Davies’s Welsh–Latin dictionary into print, and Rowland Vaughan’s Welsh translation of Bayly’s Practice of Piety.",
        "Rowland Heylyn (1562–1631), mab David Heylyn o Bentreheylin ym Mhowys, a gafodd ei addysg yn yr Amwythig; gyda Thomas Myddelton cefnogodd Feibl Cymraeg 1630, wedi’i rwymo gyda’r Llyfr Gweddi Cymraeg a salmau Edmwnd Prys; gofalodd hefyd am argraffu geiriadur Cymraeg–Lladin John Davies, a chyfieithiad Cymraeg Rowland Vaughan o Practice of Piety Bayly.",
        "Rowland_Heylyn"),
    "tu-llanvaches-wiki": _wiki(
        "Llanvaches",
        "“The first Independent Church in Wales was founded at Llanvaches in 1638 by William Wroth”, rector there since 1617, with the help of “the leading Dissenter, Henry Jessey”; Wroth and Walter Cradock had left their church posts in 1638 but kept on preaching; the chapel, built “according to the New England pattern”, was finished in 1639, and “The historic meeting at Llanvaches in November 1639 marked the real beginning of Non-conformity in Wales”.",
        "Sefydlwyd yr Eglwys Annibynnol gyntaf yng Nghymru yn Llanfaches yn 1638 gan William Wroth, rheithor yno er 1617, gyda help yr Anghydffurfiwr blaenllaw Henry Jessey; roedd Wroth a Walter Cradock wedi gadael eu swyddi eglwysig yn 1638 ond dal ati i bregethu; gorffennwyd y capel, a godwyd ar batrwm Lloegr Newydd, yn 1639, ac roedd y cyfarfod hanesyddol yn Llanfaches ym mis Tachwedd 1639 yn ddechrau gwirioneddol Anghydffurfiaeth yng Nghymru.",
        "Llanvaches"),
    "tu-stfagans-wiki": _wiki(
        "Battle of St Fagans",
        "Fought on 8 May 1648, in the Second Civil War; the rising began in Pembrokeshire among soldiers who “had not been paid for months” and feared being disbanded without their pay, led by Rowland Laugharne, John Poyer and Rice Powell, commanders who had turned against Parliament; the royalist side had some 7,500 foot and 500 horse, against Colonel Thomas Horton’s 900 horse, 800 dragoons and 1,000 foot; the royalists lost over 200 killed and more than 3,000 taken; Laugharne fell back to Pembroke, Horton besieged Tenby, and Cromwell himself besieged Pembroke before marching on to Preston.",
        "Ymladdwyd ar 8 Mai 1648, yn yr Ail Ryfel Cartref; dechreuodd y gwrthryfel yn Sir Benfro ymhlith milwyr na chawsent eu talu ers misoedd ac a ofnai gael eu chwalu heb eu cyflog, dan arweiniad Rowland Laugharne, John Poyer a Rice Powell, cadlywyddion a drodd yn erbyn y Senedd; roedd gan ochr y brenin tua 7,500 o wŷr traed a 500 o wŷr meirch, yn erbyn 900 o wŷr meirch, 800 o ddragwniaid a 1,000 o wŷr traed y Cyrnol Thomas Horton; collodd ochr y brenin dros 200 yn farw a mwy na 3,000 yn garcharorion; ciliodd Laugharne i Benfro, gwarchaeodd Horton ar Ddinbych-y-pysgod, a gwarchaeodd Cromwell ei hun ar Benfro cyn gorymdeithio ymlaen i Preston.",
        "Battle_of_St_Fagans"),
    "tu-vaughan-wiki": _wiki(
        "Henry Vaughan",
        "Henry Vaughan (1621–1695) was born at Newton by Usk in the parish of Llansantffraed, Brecknockshire, twin brother of the philosopher Thomas Vaughan; he called himself the “Silurist” for the Silures, the ancient people of south-east Wales, out of love for the mountains and the Usk valley; a physician; the first part of Silex Scintillans came out in 1650 and the second in 1655; his poem The World begins “I saw Eternity the other night”; George Herbert’s poems led him to give up “idle verse”; Thomas wrote that “English is a Language the Author was not born to”; he died on 23 April 1695 and lies in the churchyard of Llansantffraed.",
        "Ganed Henry Vaughan (1621–1695) yn Newton ar Wysg ym mhlwyf Llansantffraed, Brycheiniog, gefell i’r athronydd Thomas Vaughan; galwodd ei hun yn “Silurist” ar ôl y Silwriaid, hen bobl de-ddwyrain Cymru, o gariad at y mynyddoedd a dyffryn Wysg; meddyg; daeth rhan gyntaf Silex Scintillans allan yn 1650 a’r ail yn 1655; mae ei gerdd The World yn dechrau “I saw Eternity the other night”; arweiniodd cerddi George Herbert ef i roi’r gorau i “idle verse”; ysgrifennodd Thomas nad oedd Saesneg yn iaith y ganed yr awdur iddi; bu farw ar 23 Ebrill 1695 ac mae’n gorwedd ym mynwent Llansantffraed.",
        "Henry_Vaughan"),
    "tu-mllwyd-wiki": _wiki(
        "Morgan Llwyd",
        "Morgan Llwyd (1619–1659), born in the parish of Maentwrog, was schooled at Wrexham, where the preaching of Walter Cradock woke his faith, and followed Cradock to Llanfaches; he served as a chaplain in the New Model Army and settled as minister at Wrexham in 1656; Llyfr y Tri Aderyn is his greatest prose work: the Raven stands for the High Church and royalists, the Eagle for Cromwell’s government and the Dove for the Puritans; the writer John Gwilym Jones owned an “immense” debt to it; he also wrote Llythyr i’r Cymry Cariadus; he died at Wrexham on 3 June 1659 and lies in the Dissenters’ burial ground at Rhosddu.",
        "Ganed Morgan Llwyd (1619–1659) ym mhlwyf Maentwrog, cafodd ei addysg yn Wrecsam, lle deffrôdd pregethu Walter Cradock ei ffydd, a dilynodd Cradock i Lanfaches; bu’n gaplan ym Myddin y Model Newydd ac ymsefydlodd yn weinidog yn Wrecsam yn 1656; Llyfr y Tri Aderyn yw ei waith rhyddiaith mwyaf: mae’r Gigfran yn sefyll dros yr Eglwys uchel a’r brenhinwyr, yr Eryr dros lywodraeth Cromwell a’r Golomen dros y Piwritaniaid; cydnabu John Gwilym Jones ddyled aruthrol iddo; ysgrifennodd hefyd Llythyr i’r Cymry Cariadus; bu farw yn Wrecsam ar 3 Mehefin 1659 ac mae’n gorwedd ym mynwent yr Anghydffurfwyr yn Rhosddu.",
        "Morgan_Llwyd"),
    "tu-hmorgan-wiki": _wiki(
        "Henry Morgan",
        "Born about 1635 at Llanrumney or Pencarn in Monmouthshire; in 1667 Governor Thomas Modyford of Jamaica commissioned him to “draw together the English privateers and take prisoners of the Spanish nation”; for Panama he had some 36 to 38 ships and about 1,800 to 2,000 men; after taking Chagres he went up the Chagres River by canoe and crossed the rest of the isthmus on foot, reached Old Panama on 27 January 1671 and won the battle the next day against far larger Spanish forces; the governor had ordered the city burned if it fell; to calm Spain, Charles II’s government brought him to London in 1672, but he was charged with nothing and was knighted in November 1674; as lieutenant governor of Jamaica he acted as governor three times; he died on 25 August 1688 at Lawrencefield, Jamaica, and was buried at Port Royal, where the earthquake of 1692 took the graveyard into the sea.",
        "Ganed tua 1635 yn Llanrhymni neu Bencarn yn Sir Fynwy; yn 1667 comisiynodd y Llywodraethwr Thomas Modyford o Jamaica ef i gasglu’r preifatîrs Seisnig a dal carcharorion o Sbaen; i Panama roedd ganddo tua 36 i 38 o longau a thua 1,800 i 2,000 o wŷr; wedi cymryd Chagres aeth i fyny afon Chagres mewn canŵod a chroesi gweddill yr isthmws ar droed, cyrraedd Hen Banama ar 27 Ionawr 1671 ac ennill y frwydr drannoeth yn erbyn lluoedd Sbaenaidd llawer mwy; roedd y llywodraethwr wedi gorchymyn llosgi’r ddinas os syrthiai; i dawelu Sbaen dygodd llywodraeth Siarl II ef i Lundain yn 1672, ond ni chyhuddwyd ef o ddim ac fe’i hurddwyd yn farchog ym mis Tachwedd 1674; yn is-lywodraethwr Jamaica bu’n llywodraethwr dros dro deirgwaith; bu farw ar 25 Awst 1688 yn Lawrencefield, Jamaica, a’i gladdu yn Port Royal, lle llyncodd y môr y fynwent yn naeargryn 1692.",
        "Henry_Morgan"),
    "tu-prichard-wiki": _wiki(
        "Rhys Prichard",
        "Rhys Prichard (1579–1644) was born in Llandovery, was vicar of Llandovery and was made chancellor of St Davids in 1626; his religious poems won him his “greatest fame” as Cannwyll y Cymry, “usually translated as The Welshman’s Candle”.",
        "Ganed Rhys Prichard (1579–1644) yn Llanymddyfri, bu’n ficer Llanymddyfri ac fe’i gwnaed yn ganghellor Tyddewi yn 1626; daeth ei fri mwyaf o’i gerddi crefyddol fel Canwyll y Cymry.",
        "Rhys_Prichard"),
    "tu-tract-wiki": _wiki(
        "Welsh Tract",
        "About 1681 Welsh Quakers “met with William Penn to secure a land grant” of some 40,000 acres, to be a county of its own where they could run their affairs in Welsh; the agreement was dated 1684 and the bounds were set in 1687, but by the 1690s the land had been split between counties and the Tract “never gained self-government”; Lower and Upper Merion, Radnor and Haverford are named for places in Wales, as are Gwynedd, Narberth and Bala Cynwyd, and Bryn Mawr took its name in 1869.",
        "Tua 1681 cyfarfu Crynwyr Cymreig â William Penn i sicrhau grant o tua 40,000 erw, i fod yn sir ar ei phen ei hun lle gallent drin eu materion yn Gymraeg; dyddiwyd y cytundeb yn 1684 a gosodwyd y ffiniau yn 1687, ond erbyn y 1690au rhannwyd y tir rhwng siroedd ac ni chafodd y Rhandir hunanlywodraeth erioed; enwyd Lower ac Upper Merion, Radnor a Haverford ar ôl lleoedd yng Nghymru, fel Gwynedd, Narberth a Bala Cynwyd, a chafodd Bryn Mawr ei enw yn 1869.",
        "Welsh_Tract"),
})



LONG = {}

LONG["A Welsh king"] = dict(
    top="millbay",
    figs={
    'millbay': fig('Mill Bay - geograph.org.uk - 7309314.jpg', 'Eirian Evans', SA2, 'Mill Bay, near Dale, where Harri Tudur came ashore on 7 August 1485', 'Mill Bay, ger Dale, lle daeth Harri Tudur i’r lan ar 7 Awst 1485', 3829, 2871),
    'dalecastle': fig('Dale Castle and village, Pembrokeshire - geograph.org.uk - 1841551.jpg', 'Jeremy Bolwell', SA2, 'Dale Castle and village, taken by Harri’s men on the day they landed', 'Castell a phentref Dale, a gymerwyd gan wŷr Harri y dydd y glaniasant', 640, 480),
    },
    en=[
        "On 7 August 1485 Harri Tudur came home. He sailed from France with a small force and landed at Mill Bay, on the north shore of Milford Haven near Dale, in the land of his birth.[[cite:g39-evans-bosworth,g26-pcnp-millbay,pt-harri-dwb]]",
        "|| Landed | Mill Bay, near Dale, 7 August 1485",
        "|| With him | His uncle Jasper Tudor and the earl of Oxford",
        "|| Army at Bosworth | About 5,000–6,000",
        "## Home to Wales",
        "Harri had been born at Pembroke Castle and had left Wales as a boy of fourteen. His family were the Tudors of Anglesey, and he knew that his descent from Cadwaladr and the kings of old would win him the support of the Welsh.[[cite:pt-harri-dwb,g19-dwb-ednyfed,g39-evans-bosworth]]",
        "His uncle Jasper Tudor landed with him.[[cite:gl-jasper-dwb]]",
        "!! dalecastle",
        "## The march through Wales",
        "He took Dale that night, and at first light marched to Haverfordwest, where he met no opposition. Men came over to him on the road: Richard Griffith, “a man of high parentage”, who had stood with Sir Walter Herbert, the king’s man, brought reinforcements from Carmarthen, and Sir John Morgan came in with a few followers.[[cite:g39-vergil-25,g39-evans-bosworth]]",
        "Harri marched north through Wales, while Rhys ap Thomas, the great man of west Wales, raised the men of the Tywi valley and came across mid Wales by another road. Rhys joined him near Welshpool about 12 or 13 August, two days’ march from Shrewsbury, and the army went on over the border.[[cite:g39-evans-bosworth,tu-rhys-dwb,g39-vergil-25]]",
        "Two weeks after he landed, Harri was king.[[cite:pt-harri-dwb]]",
    ],
    cy=[
        "Ar 7 Awst 1485 daeth Harri Tudur adref. Hwyliodd o Ffrainc gyda llu bychan a glanio ym Mill Bay, ar lan ogleddol Aberdaugleddau ger Dale, yng ngwlad ei eni.[[cite:g39-evans-bosworth,g26-pcnp-millbay,pt-harri-dwb]]",
        "|| Glaniodd | Mill Bay, ger Dale, 7 Awst 1485",
        "|| Gydag ef | Ei ewythr Siasbar Tudur ac iarll Rhydychen",
        "|| Byddin ym Mosworth | Tua 5,000–6,000",
        "## Adref i Gymru",
        "Ganed Harri yng nghastell Penfro a gadawodd Gymru’n fachgen pedair ar ddeg oed. Tuduriaid Môn oedd ei deulu, a gwyddai y byddai ei dras o Gadwaladr a’r hen frenhinoedd yn ennill iddo gefnogaeth y Cymry.[[cite:pt-harri-dwb,g19-dwb-ednyfed,g39-evans-bosworth]]",
        "Glaniodd ei ewythr Siasbar Tudur gydag ef.[[cite:gl-jasper-dwb]]",
        "!! dalecastle",
        "## Yr ymdaith drwy Gymru",
        "Cymerodd Dale y noson honno, ac ar doriad gwawr aeth i Hwlffordd heb wrthwynebiad. Daeth gwŷr drosodd ato ar y ffordd: daeth Richard Griffith, “gŵr o dras uchel” a fu’n sefyll gyda Syr Walter Herbert, gŵr y brenin, ag atgyfnerthion o Gaerfyrddin, a daeth Syr John Morgan ag ychydig ddilynwyr.[[cite:g39-vergil-25,g39-evans-bosworth]]",
        "Gorymdeithiodd Harri tua’r gogledd drwy Gymru, tra cododd Rhys ap Thomas, gŵr mawr gorllewin Cymru, wŷr dyffryn Tywi a dod ar draws canolbarth Cymru ar hyd ffordd arall. Ymunodd Rhys ag ef ger y Trallwng tua 12 neu 13 Awst, ddeuddydd o daith o’r Amwythig, ac aeth y fyddin ymlaen dros y ffin.[[cite:g39-evans-bosworth,tu-rhys-dwb,g39-vergil-25]]",
        "Bythefnos wedi iddo lanio, roedd Harri’n frenin.[[cite:pt-harri-dwb]]",
    ],
    refs=[GRIFFITHS_TUDOR, GLANMOR, JOHN_DAVIES],
)

LONG["Victory at Bosworth"] = dict(
    top="lout",
    figs={
    'lout': fig('Battle of Bosworth by Philip James de Loutherbourg.jpg', 'Philip James de Loutherbourg', PD, 'The Battle of Bosworth, painted by Philip James de Loutherbourg in 1804', 'Brwydr Bosworth, wedi’i phaentio gan Philip James de Loutherbourg yn 1804', 1172, 884),
    'rhys': fig('Portrait of Sir Rhys ab Thomas, Knight Banneret & K-G (4672073).jpg', 'John Augustus Atkinson', PD, 'Sir Rhys ap Thomas, Knight of the Garter, from the Welsh Portrait Collection at the National Library of Wales', 'Syr Rhys ap Thomas, Marchog y Gardas, o Gasgliad Portreadau Cymreig y Llyfrgell Genedlaethol', 915, 1335),
    'ambion': fig('Ambion Hill view.jpg', 'Daveleicuk', SA4, 'The fields of Bosworth today, looking south-west from Ambion Hill', 'Caeau Bosworth heddiw, o Ambion Hill tua’r de-orllewin', 1200, 797),
    },
    en=[
        "On 22 August 1485, at Bosworth in Leicestershire, Harri Tudur’s army beat King Richard III. Richard was killed, and Harri was proclaimed king on the field.[[cite:pt-harri-dwb,g39-vergil-25,g39-evans-bosworth]]",
        "|| Date | 22 August 1485",
        "|| Welsh leader | Rhys ap Thomas, knighted on the field",
        "|| Banner | The red dragon",
        "## Rhys ap Thomas and the men of the south",
        "Harri had won Rhys ap Thomas with the offer of the lieutenancy of all Wales. Rhys brought the men of the Tywi valley and crossed mid Wales with “a great bande of soldiers” under his standard of the black raven.[[cite:g39-vergil-25,g39-evans-bosworth,tu-rhys-dwb]]",
        "An English ballad of Tudor times, the Ballad of the Lady Bessy, says that he brought eight thousand spears and that “Sir Rhys ap Thomas shall break the array”. Rhys was knighted on the field of Bosworth.[[cite:g39-evans-bosworth,tu-rhys-dwb]]",
        "!! rhys",
        "## The death of Richard",
        "Richard charged to try to kill Harri, lost his horse in the marsh and was cut down “in the thickest press of his foes”. A poem by Guto’r Glyn in praise of Rhys ap Thomas, made within weeks of the battle, tells of the killing of the king and how his head was “shaved”, and the wounds on Richard’s skull bear it out.[[cite:g39-bosworth-centre,g26-bbc-richardpoem,g26-guto-rhys]]",
        "## The dragon in London",
        "Harri was proclaimed king on Crown Hill near Stoke Golding. Afterwards his standard of the red dragon was offered at St Paul’s in London.[[cite:g39-guardian-bosworth,g39-bosworth-centre,g39-evans-bosworth,g15-visitwales-dragon]]",
        "The Welsh poets had foretold his coming: “Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni”, sang Robin Ddu, we look forward to the coming of Harri, our nation puts its trust in him. In Wales it was felt that the old independence had come back, as the bards had foretold. A king of Welsh blood sat on the throne.[[cite:g39-evans-bosworth,pt-harri-dwb]]",
        "!! ambion",
    ],
    cy=[
        "Ar 22 Awst 1485, ym Mosworth yn swydd Gaerlŷr, trechodd byddin Harri Tudur y Brenin Richard III. Lladdwyd Richard, a chyhoeddwyd Harri’n frenin ar y maes.[[cite:pt-harri-dwb,g39-vergil-25,g39-evans-bosworth]]",
        "|| Dyddiad | 22 Awst 1485",
        "|| Arweinydd o Gymro | Rhys ap Thomas, a urddwyd yn farchog ar y maes",
        "|| Baner | Y ddraig goch",
        "## Rhys ap Thomas a gwŷr y de",
        "Roedd Harri wedi ennill Rhys ap Thomas drwy gynnig iddo raglawiaeth Cymru gyfan. Daeth Rhys â gwŷr dyffryn Tywi a chroesi canolbarth Cymru gyda “mintai fawr o filwyr” dan ei faner, y gigfran ddu.[[cite:g39-vergil-25,g39-evans-bosworth,tu-rhys-dwb]]",
        "Dywed baled Saesneg o oes y Tuduriaid, baled y Lady Bessy, iddo ddod ag wyth mil o waywffyn ac y byddai Syr Rhys ap Thomas yn torri rhengoedd y gelyn. Urddwyd Rhys yn farchog ar faes Bosworth.[[cite:g39-evans-bosworth,tu-rhys-dwb]]",
        "!! rhys",
        "## Marw Richard",
        "Rhuthrodd Richard i geisio lladd Harri, collodd ei geffyl yn y gors a chael ei dorri i lawr yng nghanol ei elynion. Mae cerdd gan Guto’r Glyn i foli Rhys ap Thomas, a luniwyd o fewn wythnosau i’r frwydr, yn sôn am ladd y brenin ac am “eillio” ei ben, ac mae’r clwyfau ar benglog Richard yn cadarnhau hynny.[[cite:g39-bosworth-centre,g26-bbc-richardpoem,g26-guto-rhys]]",
        "## Y ddraig yn Llundain",
        "Cyhoeddwyd Harri’n frenin ar Crown Hill ger Stoke Golding. Wedi hynny offrymwyd ei faner, y ddraig goch, yn eglwys Sant Paul yn Llundain.[[cite:g39-guardian-bosworth,g39-bosworth-centre,g39-evans-bosworth,g15-visitwales-dragon]]",
        "Roedd beirdd Cymru wedi darogan ei ddyfodiad: “Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni”, canodd Robin Ddu. Teimlid yng Nghymru fod yr hen annibyniaeth wedi dod yn ôl, fel y darogenasai’r beirdd. Roedd brenin o waed Cymreig ar yr orsedd.[[cite:g39-evans-bosworth,pt-harri-dwb]]",
        "!! ambion",
    ],
    refs=[GRIFFITHS_TUDOR, LOFMARK, GLANMOR],
)

LONG["A prince called Arthur"] = dict(
    top="arthur",
    figs={
    'arthur': fig('Arthur Prince of Wales c 1500.jpg', 'Unknown artist', PD, 'Arthur, Prince of Wales, about 1500, wearing a collar of red and white roses', 'Arthur, Tywysog Cymru, tua 1500, yn gwisgo coler o rosynnau coch a gwyn', 1633, 2287),
    'ludlow': fig('Ludlow Castle at sunset.JPG', 'John Chapman', SA3, 'Ludlow Castle, where Arthur kept his court as Prince of Wales and where he died in 1502', 'Castell Llwydlo, lle cadwodd Arthur ei lys yn Dywysog Cymru ac lle bu farw yn 1502', 4608, 3072),
    },
    en=[
        "In September 1486 Harri’s first son was born, and he was named Arthur.[[cite:g39-bacon-h7,g39-worcester-arthur]]",
        "|| Born | September 1486",
        "|| Prince of Wales | Kept his court at Ludlow",
        "|| Died | Ludlow, 2 April 1502",
        "## Why Arthur",
        "Francis Bacon wrote that the king chose the name “in honour of the British race, of which himself was”, after Arthur, the ancient king of the Britons. The birth of a prince of that name was a sign of hope and unity for a land worn down by the Wars of the Roses.[[cite:g39-bacon-h7,g39-worcester-arthur]]",
        "The Welsh bards had foretold Harri’s coming, and now the name of Arthur came back to the royal house.[[cite:g39-evans-bosworth,g39-bacon-h7]]",
        "## The prince at Ludlow",
        "As Prince of Wales, Arthur was sent to keep his court at Ludlow Castle in 1492, when he was six. Sir Rhys ap Thomas was named his guardian, and Rhys’s son Griffith became the prince’s close friend and his Master of the Horse.[[cite:g39-cms-griffith,g39-bacon-h7]]",
        "!! ludlow",
        "On 14 November 1501 Arthur married Catherine of Aragon at St Paul’s, and the two made their home at Ludlow. A few months later both fell ill with the sweating sickness, and on 2 April 1502 Arthur died there, aged only fifteen. He lies in Worcester Cathedral.[[cite:g39-bacon-h7,g39-worcester-arthur,g39-artnews-arthur]]",
    ],
    cy=[
        "Ym Medi 1486 ganed mab cyntaf Harri, ac fe’i henwyd yn Arthur.[[cite:g39-bacon-h7,g39-worcester-arthur]]",
        "|| Ganed | Medi 1486",
        "|| Tywysog Cymru | Cadwodd ei lys yn Llwydlo",
        "|| Bu farw | Llwydlo, 2 Ebrill 1502",
        "## Pam Arthur",
        "Ysgrifennodd Francis Bacon i’r brenin ddewis yr enw “er anrhydedd i hil y Brythoniaid, yr oedd ef ei hun ohoni”, ar ôl Arthur, hen frenin y Brythoniaid. Roedd geni tywysog o’r enw hwnnw’n arwydd o obaith ac undod i wlad a ddrylliwyd gan Ryfeloedd y Rhosynnau.[[cite:g39-bacon-h7,g39-worcester-arthur]]",
        "Roedd beirdd Cymru wedi darogan dyfodiad Harri, ac yn awr daeth enw Arthur yn ôl i’r tŷ brenhinol.[[cite:g39-evans-bosworth,g39-bacon-h7]]",
        "## Y tywysog yn Llwydlo",
        "Fel Tywysog Cymru anfonwyd Arthur i gadw ei lys yng nghastell Llwydlo yn 1492, pan oedd yn chwech oed. Penodwyd Syr Rhys ap Thomas yn warcheidwad iddo, a daeth Gruffudd, mab Rhys, yn gyfaill agos i’r tywysog ac yn Feistr y Meirch iddo.[[cite:g39-cms-griffith,g39-bacon-h7]]",
        "!! ludlow",
        "Ar 14 Tachwedd 1501 priododd Arthur Gatrin o Aragon yn eglwys Sant Paul, ac aeth y ddau i fyw i Lwydlo. Ychydig fisoedd wedyn cafodd y ddau’r chwyschwys, ac ar 2 Ebrill 1502 bu farw Arthur yno, yn ddim ond pymtheg oed. Mae’n gorwedd yn Eglwys Gadeiriol Caerwrangon.[[cite:g39-bacon-h7,g39-worcester-arthur,g39-artnews-arthur]]",
    ],
    refs=[GRIFFITHS_TUDOR, GLANMOR],
)

LONG["Richard Amerike and Cabot"] = dict(
    top="matthew",
    figs={
    'matthew': fig('Matthew in Bristol Floating Harbour.jpg', 'Chris Mitchell', SA4, 'A replica of John Cabot’s ship the Matthew in Bristol harbour', 'Copi o long John Cabot, y Matthew, yn harbwr Bryste', 2592, 1944),
    'names': fig('Richard Ap Meryk name variants.jpg', 'Evan T Jones', SA4, 'The ways Richard ap Meryk’s name was written in the records of his day', 'Y ffyrdd yr ysgrifennwyd enw Richard ap Meryk yng nghofnodion ei ddydd', 850, 500),
    },
    en=[
        "Richard Amerike was a Bristol merchant of Welsh blood. In Welsh he was Richard ap Meryk, Richard son of Meurig, and the historian Peter Macdonald traces his family to the old earls of Gwent.[[cite:g39-bbc-namingamerica,g39-bbc-amerike2002]]",
        "|| Name | Richard ap Meryk (ap Meurig)",
        "|| Office | King’s customs officer at Bristol, 1486–1502",
        "|| Died | About 1503",
        "!! names",
        "## The Cabot Roll",
        "In 1486 he was made the king’s customs officer at Bristol, and by 1497 he was sheriff of the town. He gave more than anyone else towards building Cabot’s ship, the Matthew. When King Henry VII granted John Cabot £20 a year on 13 December 1497, after his voyage to North America, the pension was paid from the customs of the port of Bristol, as the Cabot Roll shows.[[cite:g39-bbc-namingamerica,g26-bris-cabotroll,g26-waalt-bristol]]",
        "## America?",
        "Writers such as Rodney Broome, in his book Amerike: The Briton Who Gave America its Name, have argued that America took its name from Amerike, ap Meryk, the chief sponsor of Cabot’s voyage.[[cite:g39-bbc-amerike2002,g39-bbc-namingamerica]]",
        "The usual view is that America is named after the explorer Amerigo Vespucci. But Amerike’s name, and the Welsh ap Meurig within it, stands in the records of Bristol beside the men who sailed to the new land.[[cite:g39-bbc-amerike2002,g26-waalt-bristol]]",
    ],
    cy=[
        "Masnachwr o Fryste o waed Cymreig oedd Richard Amerike. Yn Gymraeg Richard ap Meryk ydoedd, Richard fab Meurig, ac mae’r hanesydd Peter Macdonald yn olrhain ei deulu i hen ieirll Gwent.[[cite:g39-bbc-namingamerica,g39-bbc-amerike2002]]",
        "|| Enw | Richard ap Meryk (ap Meurig)",
        "|| Swydd | Swyddog tollau’r brenin ym Mryste, 1486–1502",
        "|| Bu farw | Tua 1503",
        "!! names",
        "## Rhôl Cabot",
        "Yn 1486 fe’i gwnaed yn swyddog tollau’r brenin ym Mryste, ac erbyn 1497 roedd yn siryf y dref. Rhoddodd fwy na neb arall at adeiladu llong Cabot, y Matthew. Pan roddodd y Brenin Harri VII £20 y flwyddyn i John Cabot ar 13 Rhagfyr 1497, wedi’i fordaith i Ogledd America, talwyd y pensiwn o dollau porthladd Bryste, fel y dengys Rhôl Cabot.[[cite:g39-bbc-namingamerica,g26-bris-cabotroll,g26-waalt-bristol]]",
        "## America?",
        "Mae awduron megis Rodney Broome, yn ei lyfr Amerike: The Briton Who Gave America its Name, wedi dadlau mai o Amerike, ap Meryk, prif noddwr mordaith Cabot, y cafodd America ei henw.[[cite:g39-bbc-amerike2002,g39-bbc-namingamerica]]",
        "Y farn arferol yw mai ar ôl y fforiwr Amerigo Vespucci yr enwyd America. Ond saif enw Amerike, a’r ap Meurig Cymraeg ynddo, yng nghofnodion Bryste wrth ochr y dynion a hwyliodd i’r wlad newydd.[[cite:g39-bbc-amerike2002,g26-waalt-bristol]]",
    ],
    refs=[GLANMOR, ENCYC],
)

LONG["The tournament at Carew"] = dict(
    top="g:cast-carew",
    figs={
    'effigy': fig('Sir Rhys ap Thomas KG effigy detail.jpg', 'Tipcake', SA4, 'The tomb effigy of Sir Rhys ap Thomas, now in St Peter’s Church, Carmarthen', 'Delw Syr Rhys ap Thomas ar ei feddrod, yn eglwys San Pedr, Caerfyrddin, heddiw', 1710, 2008),
    'carew1779': fig('Carew castle Oct 1st 1779.jpeg', 'Paul Sandby, engraved by Richard Bernard Godfrey', PD, 'Carew Castle in 1779, after Paul Sandby', 'Castell Caeriw yn 1779, ar ôl Paul Sandby', 631, 800),
    },
    en=[
        "On 22 April 1505 Sir Rhys ap Thomas was made a Knight of the Garter. To celebrate he held a great tournament at his castle of Carew in Pembrokeshire, in 1507, and invited the leading families of all Wales.[[cite:tu-rhys-dwb,g39-cadw-carew,g06-coflein-carewcastle]]",
        "|| Host | Sir Rhys ap Thomas, KG",
        "|| Place | Carew Castle, Pembrokeshire",
        "|| Year | 1507",
        "## The king’s man in Wales",
        "Rhys had stood by Harri Tudur at Bosworth and was knighted on the field. After it he held the chief offices in the king’s gift in the south: constable and steward of Brecknock, chamberlain of Carmarthen and Cardigan, and steward of Builth. In 1497 he took Lord Audley in battle and was made a knight banneret.[[cite:tu-rhys-dwb,g26-dwb-rhys]]",
        "!! effigy",
        "## A Tudor castle",
        "Rhys came by Carew when the de Carews mortgaged it to him. He made the old castle a great house, with fine Tudor rooms, a remodelled great hall and a new lesser hall.[[cite:tu-rhys-dwb,g39-cadw-carew]]",
        "!! carew1779",
        "Rhys died in 1525 and was buried at the Greyfriars in Carmarthen. When the friary was closed his tomb was moved to St Peter’s Church, where it was restored in 1865.[[cite:tu-rhys-dwb]]",
    ],
    cy=[
        "Ar 22 Ebrill 1505 gwnaed Syr Rhys ap Thomas yn Farchog y Gardas. I ddathlu cynhaliodd dwrnamaint mawr yn ei gastell yng Nghaeriw yn Sir Benfro, yn 1507, a gwahodd prif deuluoedd Cymru gyfan.[[cite:tu-rhys-dwb,g39-cadw-carew,g06-coflein-carewcastle]]",
        "|| Gwesteiwr | Syr Rhys ap Thomas, KG",
        "|| Lle | Castell Caeriw, Sir Benfro",
        "|| Blwyddyn | 1507",
        "## Gŵr y brenin yng Nghymru",
        "Safodd Rhys gyda Harri Tudur ym Mosworth ac fe’i hurddwyd yn farchog ar y maes. Wedi hynny daliodd brif swyddi’r brenin yn y de: cwnstabl a stiward Brycheiniog, siambrlen Caerfyrddin ac Aberteifi, a stiward Buallt. Yn 1497 daliodd yr Arglwydd Audley mewn brwydr ac fe’i gwnaed yn farchog baner.[[cite:tu-rhys-dwb,g26-dwb-rhys]]",
        "!! effigy",
        "## Castell Tuduraidd",
        "Daeth Caeriw i Rhys pan forgeisiodd teulu de Carew ef iddo. Gwnaeth yr hen gastell yn blasty mawr, gydag ystafelloedd Tuduraidd gwych, neuadd fawr wedi’i hail-lunio a neuadd lai newydd.[[cite:tu-rhys-dwb,g39-cadw-carew]]",
        "!! carew1779",
        "Bu farw Rhys yn 1525 a’i gladdu yn y Brodyr Llwydion yng Nghaerfyrddin. Pan gaewyd y brodordy symudwyd ei feddrod i eglwys San Pedr, lle’i hadferwyd yn 1865.[[cite:tu-rhys-dwb]]",
    ],
    refs=[GRIFFITHS_TUDOR, CADW, GLANMOR],
)

LONG["The Caerwys eisteddfod"] = dict(
    top="air",
    figs={
    'air': fig("Caerwys Sir y Fflint o'r awyr - Caerwys, Flintshire, Wales, from the air - July 2026 02.jpg", 'Llywelyn2000', SA4, 'Caerwys in Flintshire from the air', 'Caerwys yn Sir y Fflint o’r awyr', 3501, 2393),
    'square': fig('Caerwys Town Square.jpg', 'George Lloyd', SA2, 'The town square at Caerwys', 'Sgwâr y dref yng Nghaerwys', 640, 480),
    },
    en=[
        "In 1523 the poets and harpers of north Wales gathered at Caerwys in Flintshire, under a commission led by Richard ap Hywel of Mostyn. Their task was to bring order to the poets and their craft.[[cite:tu-mostyn,tu-aled-dwb]]",
        "|| Place | Caerwys, Flintshire",
        "|| Held | 1523, and again in 1567",
        "|| Prize | The silver harp",
        "## Order among the poets",
        "The gathering set the trained masters of poetry and music apart from unskilled performers. Those found worthy were given a licence or a degree to carry on their art.[[cite:tu-mostyn,tu-harp-nlw]]",
        "The great poet Tudur Aled of Llansannan was one of the two bards who led the eisteddfod, and he was made a chaired teacher there. The Dictionary of Welsh Biography dates it 1524.[[cite:tu-aled-dwb]]",
        "!! square",
        "## The silver harp",
        "By the old bardic rules called the Statute of Gruffudd ap Cynan, the best harper won a silver harp. At Caerwys Richard ap Hywel was to give “the badge of the silver harp to the best harper of North Wales”. The harp is still kept by the Mostyn family, the oldest Welsh eisteddfod trophy to survive.[[cite:tu-harp-nlw]]",
        "## The second Caerwys",
        "By a commission granted under Elizabeth I in 1567, a second eisteddfod met at Caerwys in 1568, prepared by William Mostyn. Simwnt Fychan was made pencerdd, chief poet.[[cite:tu-mostyn,g24-lewis-caerwys,g24-dwb-simwnt]]",
    ],
    cy=[
        "Yn 1523 ymgasglodd beirdd a thelynorion gogledd Cymru yng Nghaerwys yn Sir y Fflint, dan gomisiwn a arweiniwyd gan Risiart ap Hywel o Fostyn. Eu gwaith oedd dwyn trefn ar y beirdd a’u crefft.[[cite:tu-mostyn,tu-aled-dwb]]",
        "|| Lle | Caerwys, Sir y Fflint",
        "|| Cynhaliwyd | 1523, ac eto yn 1567",
        "|| Gwobr | Y delyn arian",
        "## Trefn ar y beirdd",
        "Gosododd y cynulliad feistri hyfforddedig cerdd dafod a cherdd dant ar wahân i berfformwyr di-grefft. Câi’r rhai teilwng drwydded neu radd i ddal ati â’u celfyddyd.[[cite:tu-mostyn,tu-harp-nlw]]",
        "Roedd y bardd mawr Tudur Aled o Lansannan yn un o’r ddau fardd a arweiniodd yr eisteddfod, ac fe’i gwnaed yn athro cadeiriog yno. Mae’r Bywgraffiadur yn ei dyddio’n 1524.[[cite:tu-aled-dwb]]",
        "!! square",
        "## Y delyn arian",
        "Yn ôl yr hen reolau barddol a elwir Statud Gruffudd ap Cynan, câi’r telynor gorau delyn arian. Yng Nghaerwys roedd Rhisiart ap Hywel i roi bathodyn y delyn arian i delynor gorau Gogledd Cymru. Mae teulu Mostyn yn dal i gadw’r delyn, y tlws eisteddfodol Cymreig hynaf sydd wedi goroesi.[[cite:tu-harp-nlw]]",
        "## Yr ail Gaerwys",
        "Drwy gomisiwn a roddwyd dan Elisabeth I yn 1567, cyfarfu ail eisteddfod yng Nghaerwys yn 1568, wedi’i pharatoi gan William Mostyn. Gwnaed Simwnt Fychan yn bencerdd.[[cite:tu-mostyn,g24-lewis-caerwys,g24-dwb-simwnt]]",
    ],
    refs=[PARRY, GUIDE, GLANMOR],
)


LONG["The Laws in Wales Acts"] = dict(
    top="map16",
    figs={
    'map16': fig('Wales 16C Map.png', 'XrysD', SA4, 'Wales in the sixteenth century, with the thirteen counties made under the Acts', 'Cymru yn yr unfed ganrif ar bymtheg, gyda’r tair sir ar ddeg a wnaed dan y Deddfau', 3399, 3610),
    'ludlow2': fig('Ludlow Castle from Whitcliffe, 2011.jpg', 'Ian Capper', SA2, 'Ludlow Castle, seat of the Council of Wales and the Marches', 'Castell Llwydlo, cartref Cyngor Cymru a’r Gororau', 640, 425),
    },
    en=[
        "In 1536 Parliament passed an Act under Henry VIII which declared Wales “incorporated, annexed, united” to the crown of England. A second Act followed in 1543. Together they are the Laws in Wales Acts.[[cite:g26-act1535-text,g26-leg-1535,g26-emw-greatsessions]]",
        "|| First Act | Royal assent 14 April 1536",
        "|| Second Act | 1543",
        "|| Repealed | 1993",
        "## One law for Wales",
        "The Acts ended the lordships of the March as units of rule. Five new counties were made, Monmouth, Brecknock, Radnor, Montgomery and Denbigh, so that Wales had thirteen. For the first time Wales sent members to Parliament.[[cite:g26-leg-1535,g26-bowen-statutes,g26-emw-greatsessions]]",
        "The first Act gave everyone born in Wales all the freedoms, rights and laws of the king’s subjects in England, and the second was passed “at the humble suit” of the king’s subjects in Wales. Wales was given its own higher courts, the Great Sessions.[[cite:g26-act1535-text,g26-bowen-statutes,g26-emw-greatsessions]]",
        "!! ludlow2",
        "## The language clause",
        "The Act set out to root out every “sinister” usage and custom that differed from English law. English was made the language of the law in Wales.[[cite:g26-act1535-text,g17-senedd-history]]",
        "Yet only twenty-seven years later Parliament itself ordered the Bible and the Prayer Book to be put into Welsh. The Act of 1536 was finally repealed in 1993.[[cite:tu-nt-nlw,g26-leg-1535]]",
    ],
    cy=[
        "Yn 1536 pasiodd y Senedd Ddeddf dan Harri VIII a ddatganai fod Cymru wedi’i hymgorffori, ei chysylltu a’i huno â choron Lloegr. Dilynodd ail Ddeddf yn 1543. Gyda’i gilydd dyma’r Deddfau Cyfreithiau yng Nghymru, neu’r Deddfau Uno.[[cite:g26-act1535-text,g26-leg-1535,g26-emw-greatsessions]]",
        "|| Deddf gyntaf | Cydsyniad brenhinol 14 Ebrill 1536",
        "|| Ail Ddeddf | 1543",
        "|| Diddymwyd | 1993",
        "## Un gyfraith i Gymru",
        "Daeth y Deddfau ag arglwyddiaethau’r Mers i ben fel unedau llywodraeth. Gwnaed pum sir newydd, Mynwy, Brycheiniog, Maesyfed, Trefaldwyn a Dinbych, fel bod gan Gymru dair ar ddeg. Am y tro cyntaf anfonai Cymru aelodau i’r Senedd.[[cite:g26-leg-1535,g26-bowen-statutes,g26-emw-greatsessions]]",
        "Rhoddodd y Ddeddf gyntaf i bawb a aned yng Nghymru holl ryddid, hawliau a chyfreithiau deiliaid y brenin yn Lloegr, a phasiwyd yr ail “ar gais gostyngedig” deiliaid y brenin yng Nghymru. Cafodd Cymru ei llysoedd uwch ei hun, y Sesiwn Fawr.[[cite:g26-act1535-text,g26-bowen-statutes,g26-emw-greatsessions]]",
        "!! ludlow2",
        "## Cymal yr iaith",
        "Ceisiai’r Ddeddf ddileu pob arfer ac arferiad ‘sinistr’ a wahaniaethai oddi wrth gyfraith Lloegr. Gwnaed y Saesneg yn iaith y gyfraith yng Nghymru.[[cite:g26-act1535-text,g17-senedd-history]]",
        "Eto, saith mlynedd ar hugain yn unig yn ddiweddarach, gorchmynnodd y Senedd ei hun roi’r Beibl a’r Llyfr Gweddi yn Gymraeg. Diddymwyd Deddf 1536 o’r diwedd yn 1993.[[cite:tu-nt-nlw,g26-leg-1535]]",
    ],
    refs=[BOWEN, GLANMOR, JOHN_DAVIES, LAND_OF_MY_FATHERS],
)

LONG["The Court of Great Sessions"] = dict(
    top="brecon",
    figs={
    'brecon': fig('Brecknockshire Shire Hall, Brecon.jpg', 'Peterjamesb', SA4, 'The Shire Hall at Brecon, built in 1842 for the courts of the county', 'Neuadd y Sir yn Aberhonddu, a godwyd yn 1842 i lysoedd y sir', 2823, 1372),
    'beaumaris': fig('Beaumaris Courthouse.jpg', 'Necrothesp', SA3, 'The old courthouse at Beaumaris, where the Great Sessions sat for Anglesey', 'Hen lys Biwmares, lle’r eisteddai’r Sesiwn Fawr dros Fôn', 1280, 960),
    },
    en=[
        "Under the Act of 1543 Wales was given higher courts of its own, the Court of Great Sessions. They sat in Wales for almost three hundred years, until 1830.[[cite:g26-emw-greatsessions,g26-bowen-statutes]]",
        "|| Set up | Under the Act of 1543",
        "|| Sat | Twice a year in every county",
        "|| Ended | 1830",
        "## Four circuits",
        "The judges rode four circuits, three counties to each, and sat twice a year in every county:[[cite:g26-emw-greatsessions,g26-bowen-statutes]]",
        "|| Chester | Flint, Denbigh, Montgomery",
        "|| North Wales | Anglesey, Caernarfon, Merioneth",
        "|| Brecon | Brecon, Glamorgan, Radnor",
        "|| Carmarthen | Carmarthen, Cardigan, Pembroke",
        "Monmouthshire alone was sent to the Oxford circuit of the English assizes.[[cite:g26-emw-greatsessions]]",
        "!! beaumaris",
        "## A Welsh court in English",
        "The Great Sessions were a system found only in Wales. They gave English law, officially in English, though interpreters were widely used.[[cite:g26-emw-greatsessions,g26-walliss]]",
        "The court was abolished in 1830. Its surviving records are kept at the National Library of Wales.[[cite:g26-walliss,g26-emw-greatsessions]]",
    ],
    cy=[
        "Dan Ddeddf 1543 cafodd Cymru ei llysoedd uwch ei hun, Llys y Sesiwn Fawr. Eisteddodd yng Nghymru am bron i dri chan mlynedd, hyd 1830.[[cite:g26-emw-greatsessions,g26-bowen-statutes]]",
        "|| Sefydlwyd | Dan Ddeddf 1543",
        "|| Eisteddai | Ddwywaith y flwyddyn ym mhob sir",
        "|| Daeth i ben | 1830",
        "## Pedair cylchdaith",
        "Marchogai’r barnwyr bedair cylchdaith, tair sir i bob un, gan eistedd ddwywaith y flwyddyn ym mhob sir:[[cite:g26-emw-greatsessions,g26-bowen-statutes]]",
        "|| Caer | Y Fflint, Dinbych, Trefaldwyn",
        "|| Gogledd Cymru | Môn, Caernarfon, Meirionnydd",
        "|| Aberhonddu | Brycheiniog, Morgannwg, Maesyfed",
        "|| Caerfyrddin | Caerfyrddin, Aberteifi, Penfro",
        "Dim ond Sir Fynwy a anfonwyd i gylchdaith Rhydychen brawdlysoedd Lloegr.[[cite:g26-emw-greatsessions]]",
        "!! beaumaris",
        "## Llys Cymreig yn Saesneg",
        "System a geid yng Nghymru yn unig oedd y Sesiwn Fawr. Rhoddai gyfraith Lloegr, yn swyddogol yn Saesneg, er bod defnydd helaeth o gyfieithwyr.[[cite:g26-emw-greatsessions,g26-walliss]]",
        "Diddymwyd y llys yn 1830. Cedwir ei gofnodion sydd wedi goroesi yn y Llyfrgell Genedlaethol.[[cite:g26-walliss,g26-emw-greatsessions]]",
    ],
    refs=[BOWEN, GLANMOR, JOHN_DAVIES],
)

LONG["The first Welsh book"] = dict(
    top="title",
    figs={
    'title': fig('Yny Lhyvyr hwnn title page.jpg', 'Sir John Price', CC0, 'The title page of Yny lhyvyr hwnn, 1546, the first book printed in Welsh', 'Wynebddalen Yny lhyvyr hwnn, 1546, y llyfr cyntaf a argraffwyd yn Gymraeg', 1450, 2253),
    'alpha': fig('Yny Lhyvyr hwnn p. 20 - alphabet.png', 'Sir John Price', CC0, 'The Welsh alphabet printed in Yny lhyvyr hwnn', 'Yr wyddor Gymraeg a argraffwyd yn Yny lhyvyr hwnn', 1212, 698),
    },
    en=[
        "In 1546 the first book printed in Welsh came from the press of Edward Whitchurch. It is known by its first words, Yny lhyvyr hwnn, “In this book”.[[cite:bk-yny-nlw,g45-dwb-johnprice,g39-walescom-nlw]]",
        "|| Printed | 1546",
        "|| By | Sir John Price of Brecon",
        "|| Copies known | One, at the National Library of Wales",
        "## Sir John Price",
        "The book was the work of Sir John Price of Brecon, secretary of the Council of Wales and the Marches. He was one of the first collectors of Welsh manuscripts, kept close to the bards all his life, and defended the British history of Brutus and Arthur against Polydore Vergil.[[cite:pt-price-dwb,bk-yny-nlw]]",
        "## What is in it",
        "In it are the Lord’s Prayer, the Creed and the Ten Commandments in Welsh, a calendar that gives the farmer’s work month by month and the rules for finding Easter, and the Tree of Vices, which fills much of the book.[[cite:g45-dwb-johnprice,bk-yny-nlw]]",
        "!! alpha",
        "Only one copy is known, and it is at the National Library of Wales, which counts it among the nation’s treasures.[[cite:bk-yny-nlw,g39-walescom-nlw]]",
    ],
    cy=[
        "Yn 1546 daeth y llyfr cyntaf a argraffwyd yn Gymraeg o wasg Edward Whitchurch. Fe’i gelwir wrth ei eiriau cyntaf, Yny lhyvyr hwnn, ‘Yn y llyfr hwn’.[[cite:bk-yny-nlw,g45-dwb-johnprice,g39-walescom-nlw]]",
        "|| Argraffwyd | 1546",
        "|| Gan | Syr John Price o Aberhonddu",
        "|| Copïau hysbys | Un, yn y Llyfrgell Genedlaethol",
        "## Syr John Price",
        "Gwaith Syr John Price o Aberhonddu, ysgrifennydd Cyngor Cymru a’r Gororau, oedd y llyfr. Roedd ymhlith y cyntaf i gasglu llawysgrifau Cymreig, cadwodd yn agos at y beirdd ar hyd ei oes, ac amddiffynnodd hanes y Brython, Brutus ac Arthur, yn erbyn Polydore Vergil.[[cite:pt-price-dwb,bk-yny-nlw]]",
        "## Beth sydd ynddo",
        "Ynddo mae Gweddi’r Arglwydd, y Credo a’r Deg Gorchymyn yn Gymraeg, calendr sy’n rhoi gwaith y ffermwr fesul mis a’r rheolau i ganfod y Pasg, a Phren y Pechodau, sy’n llenwi llawer o’r llyfr.[[cite:g45-dwb-johnprice,bk-yny-nlw]]",
        "!! alpha",
        "Dim ond un copi a wyddys amdano, ac mae yn y Llyfrgell Genedlaethol, sy’n ei gyfrif ymhlith trysorau’r genedl.[[cite:bk-yny-nlw,g39-walescom-nlw]]",
    ],
    refs=[GLANMOR, PARRY, NLW],
)

LONG["The first Welsh dictionary"] = dict(
    top="statue",
    figs={
    'statue': fig("William Salesbury at Gofeb y Cyfieithwyr; Salesbury on the Translators' Memorial at St Asaph 02.jpg", 'Llywelyn2000', SA4, 'William Salesbury on the Translators’ Memorial at St Asaph', 'William Salesbury ar Gofeb y Cyfieithwyr yn Llanelwy', 2587, 3880),
    'plasisa': fig('Anthropos-Gwroniaid y Ffydd (Plas Isa, Llanrwst).jpg', 'Robert David Rowland (Anthropos)', PD, 'Plas Isa, Llanrwst, William Salesbury’s home, in an old engraving', 'Plas Isa, Llanrwst, cartref William Salesbury, mewn hen engrafiad', 1507, 981),
    },
    en=[
        "In 1547 William Salesbury published A dictionary in Englyshe and Welshe, printed “at London in Foster lane” for John Waley. It was the first Welsh–English dictionary.[[cite:g26-mml-dict,pt-sales-dwb]]",
        "|| Published | London, 1547",
        "|| Author | William Salesbury of Llansannan and Llanrwst",
        "## A scholar of Llansannan",
        "Salesbury was born about 1520 at Llansannan in Denbighshire and spent most of his life at Plas Isa in Llanrwst. He was educated at Oxford, and became the most learned Welshman of his day, at home in Hebrew, Greek and Latin.[[cite:pt-sales-dwb]]",
        "!! plasisa",
        "## Insist on the scriptures",
        "About the same time he printed Oll synnwyr pen Kembero ygyd, the Welsh proverbs gathered by the poet Gruffudd Hiraethog, and praised the collection for saving the language from everlasting loss. All his life he worked to give the Welsh the Holy Scriptures in their own tongue.[[cite:g26-dwb-hiraethog,pt-sales-dwb]]",
        "Twenty years later, in 1567, his own Welsh Prayer Book and New Testament came out, the first New Testament in Welsh.[[cite:tu-nt-nlw,pt-sales-dwb]]",
    ],
    cy=[
        "Yn 1547 cyhoeddodd William Salesbury A dictionary in Englyshe and Welshe, a argraffwyd yn Foster Lane, Llundain, i John Waley. Dyma’r geiriadur Cymraeg–Saesneg cyntaf.[[cite:g26-mml-dict,pt-sales-dwb]]",
        "|| Cyhoeddwyd | Llundain, 1547",
        "|| Awdur | William Salesbury o Lansannan a Llanrwst",
        "## Ysgolhaig o Lansannan",
        "Ganed Salesbury tua 1520 yn Llansannan yn Sir Ddinbych a threuliodd y rhan fwyaf o’i oes ym Mhlas Isa yn Llanrwst. Fe’i haddysgwyd yn Rhydychen, a daeth yn Gymro mwyaf dysgedig ei ddydd, yn hyddysg mewn Hebraeg, Groeg a Lladin.[[cite:pt-sales-dwb]]",
        "!! plasisa",
        "## Mynnwch yr ysgrythur",
        "Tua’r un adeg argraffodd Oll synnwyr pen Kembero ygyd, y diarhebion Cymraeg a gasglwyd gan y bardd Gruffudd Hiraethog, a chanmol y casgliad am arbed yr iaith rhag colled dragwyddol. Ar hyd ei oes gweithiodd i roi’r Ysgrythurau Sanctaidd i’r Cymry yn eu hiaith eu hunain.[[cite:g26-dwb-hiraethog,pt-sales-dwb]]",
        "Ugain mlynedd yn ddiweddarach, yn 1567, daeth ei Lyfr Gweddi a’i Destament Newydd Cymraeg ei hun allan, y Testament Newydd Cymraeg cyntaf.[[cite:tu-nt-nlw,pt-sales-dwb]]",
    ],
    refs=[BEIBL, GLANMOR, PARRY],
)

LONG["The equals sign"] = dict(
    top="portrait",
    figs={
    'portrait': fig('Robert Recorde (uncropped).jpg', 'Unknown painter', PD, 'Robert Recorde of Tenby', 'Robert Recorde o Ddinbych-y-pysgod', 400, 606),
    'equals': fig('Equals sign in Robert Recorde, The Whetstone of Witte, London 1557, p.238.png', 'Robert Recorde', PD, 'The first equals signs in print, in The Whetstone of Witte, 1557', 'Yr arwyddion hafal cyntaf mewn print, yn The Whetstone of Witte, 1557', 725, 375),
    },
    en=[
        "In 1557 Robert Recorde of Tenby wrote two short parallel lines in his book The Whetstone of Witte. It was the first equals sign ever printed, and he chose it “bicause noe .2. thynges, can be moare equalle”.[[cite:dwb-recorde,g26-ars-recorde]]",
        "|| Born | Tenby, about 1510",
        "|| Book | The Whetstone of Witte, 1557",
        "|| Gave the world | The sign =",
        "!! equals",
        "## A doctor of Tenby",
        "Recorde was born at Tenby about 1512. He went to Oxford in 1525, aged thirteen, and took his doctorate in medicine at Cambridge in 1545. He was a physician and a mathematician, comptroller of the mints at Durham House and Bristol, and surveyor of the Mines and Monies in Ireland.[[cite:pt-recorde-dwb]]",
        "## Books for learners",
        "His books were The Grounde of Artes (1543), on arithmetic, The Pathway to Knowledge, on geometry, The Castle of Knowledge (1556), on the heavens, and The Whetstone of Witte (1557), on algebra. He wrote them in English for readers who had no Latin, and he brought the plus and minus signs to English readers.[[cite:pt-recorde-dwb,g26-ars-recorde,dwb-recorde]]",
        "Under Queen Mary, as a Protestant scholar, he came to fear for his safety, and his health began to suffer. He died in 1558.[[cite:pt-recorde-dwb]]",
        "!! person-robert-recorde",
    ],
    cy=[
        "Yn 1557 ysgrifennodd Robert Recorde o Ddinbych-y-pysgod ddwy linell fer gyfochrog yn ei lyfr The Whetstone of Witte. Dyma’r arwydd hafal cyntaf erioed mewn print, a’i ddewis “am na all dim dau beth fod yn fwy hafal”.[[cite:dwb-recorde,g26-ars-recorde]]",
        "|| Ganed | Dinbych-y-pysgod, tua 1510",
        "|| Llyfr | The Whetstone of Witte, 1557",
        "|| Rhoddodd i’r byd | Yr arwydd =",
        "!! equals",
        "## Meddyg o Ddinbych-y-pysgod",
        "Ganed Recorde yn Ninbych-y-pysgod tua 1512. Aeth i Rydychen yn 1525, yn dair ar ddeg oed, a chymryd doethuriaeth mewn meddygaeth yng Nghaergrawnt yn 1545. Meddyg a mathemategydd ydoedd, rheolwr bathdai Durham House a Bryste, ac arolygydd Mwyngloddiau ac Arian Iwerddon.[[cite:pt-recorde-dwb]]",
        "## Llyfrau i ddysgwyr",
        "Ei lyfrau oedd The Grounde of Artes (1543), ar rifyddeg, The Pathway to Knowledge, ar geometreg, The Castle of Knowledge (1556), ar y nefoedd, a The Whetstone of Witte (1557), ar algebra. Fe’u hysgrifennodd yn Saesneg i ddarllenwyr heb Ladin, a chyflwynodd yr arwyddion plws a minws i ddarllenwyr Saesneg.[[cite:pt-recorde-dwb,g26-ars-recorde,dwb-recorde]]",
        "Dan y Frenhines Mari, ac yntau’n ysgolhaig Protestannaidd, daeth i ofni am ei ddiogelwch, a dechreuodd ei iechyd ddioddef. Bu farw yn 1558.[[cite:pt-recorde-dwb]]",
        "!! person-robert-recorde",
    ],
    refs=[RECORDE_BK, ENCYC, DWB],
)

LONG["Twm Siôn Cati"] = dict(
    top="cave",
    figs={
    'cave': fig("Twm Sion Cati's cave - geograph.org.uk - 522176.jpg", 'Hywel Williams', SA2, 'Twm Siôn Cati’s cave above the Tywi near Rhandir-mwyn', 'Ogof Twm Siôn Cati uwchben afon Tywi ger Rhandir-mwyn', 480, 640),
    'cave1900': fig("Twm Sion Cati's cave, near Llanymddyfri NLW3361729.jpg", 'John Thomas', PD, 'The cave near Llandovery in an early photograph by John Thomas', 'Yr ogof ger Llanymddyfri mewn ffotograff cynnar gan John Thomas', 597, 449),
    },
    en=[
        "Thomas Jones of Tregaron, Twm Siôn Cati, received a royal pardon from Queen Elizabeth I, and in 1559 the records name him “Thomas Johns alias Catty”. He became a keeper of the pedigrees of the families of Wales, and Welsh tradition made him the Robin Hood of Wales.[[cite:pt-twm-dwb,g26-walesonline-twm,g02-discover-tregaron]]",
        "|| Born | Porth y Ffynnon, near Tregaron, 1532",
        "|| Pardoned | by Queen Elizabeth I",
        "|| Died | 1609",
        "## The herald",
        "John Dee wrote down his birth in August 1532, at Porth y Ffynnon, Fountain Gate, near Tregaron. Dee called him “my cousin”, and Twm visited him in London in 1590 and in Manchester in 1596.[[cite:pt-twm-dwb]]",
        "He was a poet, and his manuscripts begin about 1570. He helped George Owen, Lewys Dwnn and the officers of the Heralds’ College with the pedigrees of the families of Wales, and his manuscripts are kept at the National Library.[[cite:pt-twm-dwb,g26-walesonline-twm]]",
        "In 1607 he married Joan, widow of Thomas Williams of Ystrad-ffin. He died in 1609.[[cite:pt-twm-dwb]]",
        "## The Welsh Robin Hood",
        "Welsh tradition holds that Twm was a clever trickster who outwitted gentry and crooks alike and was kind to the poor, and that he hid in a cave at Ystrad-ffin while he courted the widow of Ystrad-ffin. He is remembered as the Welsh Robin Hood, and T. J. Llewelyn Prichard told his adventures in a book in 1828.[[cite:g02-discover-tregaron,lg-twmcave-coflein,g26-walesonline-twm]]",
        "!! cave1900",
        "The cave near Rhandir-mwyn now lies within the RSPB’s Gwenffrwd-Dinas reserve.[[cite:lg-twmcave-coflein,lg-dinas-walk]]",
    ],
    cy=[
        "Cafodd Thomas Jones o Dregaron, Twm Siôn Cati, bardwn brenhinol gan y Frenhines Elisabeth I, ac yn 1559 mae’r cofnodion yn ei enwi’n “Thomas Johns alias Catty”. Daeth yn geidwad achau teuluoedd Cymru, a gwnaeth traddodiad Cymreig ef yn Robin Hood Cymru.[[cite:pt-twm-dwb,g26-walesonline-twm,g02-discover-tregaron]]",
        "|| Ganed | Porth y Ffynnon, ger Tregaron, 1532",
        "|| Pardwn | gan y Frenhines Elisabeth I",
        "|| Bu farw | 1609",
        "## Yr herodr",
        "Cofnododd John Dee ei eni ym mis Awst 1532, ym Mhorth y Ffynnon ger Tregaron. Galwai Dee ef yn “my cousin”, ac ymwelodd Twm ag ef yn Llundain yn 1590 ac ym Manceinion yn 1596.[[cite:pt-twm-dwb]]",
        "Bardd ydoedd, ac mae ei lawysgrifau’n dechrau tua 1570. Helpodd George Owen, Lewys Dwnn a swyddogion Coleg yr Herodron gydag achau teuluoedd Cymru, a chedwir ei lawysgrifau yn y Llyfrgell Genedlaethol.[[cite:pt-twm-dwb,g26-walesonline-twm]]",
        "Yn 1607 priododd Joan, gweddw Thomas Williams o Ystrad-ffin. Bu farw yn 1609.[[cite:pt-twm-dwb]]",
        "## Robin Hood Cymru",
        "Yn ôl traddodiad Cymreig roedd Twm yn gnaf clyfar a drechai’r bonedd a’r twyllwyr fel ei gilydd ac a oedd yn garedig wrth y tlawd, ac fe guddiai mewn ogof yn Ystrad-ffin tra oedd yn caru gweddw Ystrad-ffin. Fe’i cofir fel Robin Hood Cymru, ac adroddodd T. J. Llewelyn Prichard ei anturiaethau mewn llyfr yn 1828.[[cite:g02-discover-tregaron,lg-twmcave-coflein,g26-walesonline-twm]]",
        "!! cave1900",
        "Mae’r ogof ger Rhandir-mwyn bellach o fewn gwarchodfa Gwenffrwd-Dinas yr RSPB.[[cite:lg-twmcave-coflein,lg-dinas-walk]]",
    ],
    refs=[ENCYC, DWB, GLANMOR],
)


LONG["An Act for the Bible in Welsh"] = dict(
    top="davies",
    figs={
    'davies': fig('Richard Davies Esgob Llanelwy a Thyddewi Bishp of St Davids, Wales (d. 1581) 01.jpg', 'Llywelyn2000', SA4, 'Bishop Richard Davies on the Translators’ Memorial at St Asaph', 'Yr Esgob Richard Davies ar Gofeb y Cyfieithwyr yn Llanelwy', 2639, 3960),
    'bcp': fig('Welsh Book of Common Prayer, 1567.jpg', 'William Salesbury (translator), Humphrey Toy (publisher)', PD, 'The first Book of Common Prayer in Welsh, 1567', 'Y Llyfr Gweddi Gyffredin cyntaf yn Gymraeg, 1567', 215, 368),
    },
    en=[
        "In 1563 Parliament passed an Act ordering the bishops of the Welsh dioceses and the bishop of Hereford to have the Bible and the Book of Common Prayer translated into Welsh. The work was to be done by St David’s Day, 1 March 1567.[[cite:tu-nt-nlw,tu-1588-nlw]]",
        "|| Passed | 1563",
        "|| Charged | The bishops of Wales and Hereford",
        "|| Deadline | St David’s Day, 1567",
        "## Scripture in the people’s tongue",
        "Only twenty-seven years after the Act of 1536 had made English the language of the courts, the law of the land now called for Welsh to be the language of worship in Wales.[[cite:g17-senedd-history,tu-nt-nlw]]",
        "## The men who did it",
        "William Salesbury of Llanrwst, who had long called for the scriptures in Welsh, did most of the work, with Richard Davies, bishop of St Davids, beside him.[[cite:tu-nt-nlw,pt-sales-dwb,pt-davies-dwb]]",
        "The deadline was missed, but not by much. The Welsh Prayer Book came out on 6 May 1567 and the New Testament on 7 October.[[cite:tu-nt-nlw,tu-1588-nlw]]",
        "!! bcp",
        "The Bible and the Prayer Book made Welsh the language of worship in Wales, and gave it a recognised, standard written form.[[cite:tu-nt-nlw,g27-stdavids-bible]]",
    ],
    cy=[
        "Yn 1563 pasiodd y Senedd Ddeddf a orchmynnai i esgobion esgobaethau Cymru ac esgob Henffordd drefnu cyfieithu’r Beibl a’r Llyfr Gweddi Gyffredin i’r Gymraeg. Roedd y gwaith i’w orffen erbyn Gŵyl Ddewi, 1 Mawrth 1567.[[cite:tu-nt-nlw,tu-1588-nlw]]",
        "|| Pasiwyd | 1563",
        "|| Cyfrifoldeb | Esgobion Cymru a Henffordd",
        "|| Dyddiad olaf | Gŵyl Ddewi, 1567",
        "## Yr ysgrythur yn iaith y bobl",
        "Dim ond saith mlynedd ar hugain wedi i Ddeddf 1536 wneud y Saesneg yn iaith y llysoedd, roedd cyfraith y wlad yn awr yn galw am i’r Gymraeg fod yn iaith addoli yng Nghymru.[[cite:g17-senedd-history,tu-nt-nlw]]",
        "## Y gwŷr a’i gwnaeth",
        "William Salesbury o Lanrwst, a fu’n galw am yr ysgrythurau yn Gymraeg ers tro, a wnaeth y rhan fwyaf o’r gwaith, gyda Richard Davies, esgob Tyddewi, wrth ei ochr.[[cite:tu-nt-nlw,pt-sales-dwb,pt-davies-dwb]]",
        "Methwyd y dyddiad, ond nid o lawer. Daeth y Llyfr Gweddi Cymraeg allan ar 6 Mai 1567 a’r Testament Newydd ar 7 Hydref.[[cite:tu-nt-nlw,tu-1588-nlw]]",
        "!! bcp",
        "Gwnaeth y Beibl a’r Llyfr Gweddi y Gymraeg yn iaith addoli yng Nghymru, a rhoi iddi ffurf ysgrifenedig safonol, gydnabyddedig.[[cite:tu-nt-nlw,g27-stdavids-bible]]",
    ],
    refs=[BEIBL, GLANMOR, BOWEN],
)

LONG["The New Testament in Welsh"] = dict(
    top="memorial",
    figs={
    'memorial': fig("Translator's Memorial, St Asaph - geograph.org.uk - 609060.jpg", 'Eirian Evans', SA2, 'The Translators’ Memorial at St Asaph, which honours Salesbury, Davies, Morgan and the men who followed them', 'Cofeb y Cyfieithwyr yn Llanelwy, sy’n anrhydeddu Salesbury, Davies, Morgan a’r rhai a’u dilynodd', 570, 640),
    'sales2': fig("William Salesbury at Gofeb y Cyfieithwyr; Salesbury on the Translators' Memorial at St Asaph 02.jpg", 'Llywelyn2000', SA4, 'William Salesbury, carved on the Translators’ Memorial', 'William Salesbury, wedi’i gerfio ar Gofeb y Cyfieithwyr', 2587, 3880),
    },
    en=[
        "On 7 October 1567 the New Testament came out in Welsh, the first New Testament in the language. It was published by Humphrey Toy and printed in London by Henry Denham.[[cite:tu-nt-nlw,pt-sales-dwb]]",
        "|| Published | 7 October 1567",
        "|| Chief translator | William Salesbury",
        "|| With him | Bishop Richard Davies and Thomas Huet",
        "## Salesbury’s work",
        "Most of the New Testament was the work of William Salesbury. Richard Davies, bishop of St Davids, translated 1 Timothy, Hebrews, James and the two letters of Peter, and Thomas Huet the book of Revelation.[[cite:pt-sales-dwb,tu-nt-nlw]]",
        "Five months earlier, on 6 May 1567, Salesbury’s translation of the whole Book of Common Prayer had come out, so that the services of the church could be heard in Welsh.[[cite:tu-nt-nlw]]",
        "!! sales2",
        "## Words like Latin",
        "Salesbury was a scholar, and he spelled many Welsh words to look like their Latin roots. Some readers of his day found his Welsh hard to follow.[[cite:tu-nt-nlw,pt-sales-dwb]]",
        "But the way was open. Twenty-one years later William Morgan built on Salesbury’s New Testament for the whole Welsh Bible.[[cite:tu-1588-nlw]]",
    ],
    cy=[
        "Ar 7 Hydref 1567 daeth y Testament Newydd allan yn Gymraeg, y Testament Newydd cyntaf yn yr iaith. Fe’i cyhoeddwyd gan Humphrey Toy a’i argraffu yn Llundain gan Henry Denham.[[cite:tu-nt-nlw,pt-sales-dwb]]",
        "|| Cyhoeddwyd | 7 Hydref 1567",
        "|| Prif gyfieithydd | William Salesbury",
        "|| Gydag ef | Yr Esgob Richard Davies a Thomas Huet",
        "## Gwaith Salesbury",
        "Gwaith William Salesbury oedd y rhan fwyaf o’r Testament Newydd. Cyfieithodd Richard Davies, esgob Tyddewi, 1 Timotheus, yr Hebreaid, Iago a dau lythyr Pedr, a Thomas Huet lyfr y Datguddiad.[[cite:pt-sales-dwb,tu-nt-nlw]]",
        "Bum mis ynghynt, ar 6 Mai 1567, roedd cyfieithiad Salesbury o’r Llyfr Gweddi Gyffredin cyfan wedi dod allan, fel y gellid clywed gwasanaethau’r eglwys yn Gymraeg.[[cite:tu-nt-nlw]]",
        "!! sales2",
        "## Geiriau fel Lladin",
        "Ysgolhaig oedd Salesbury, a sillafodd lawer o eiriau Cymraeg i edrych fel eu gwreiddiau Lladin. Câi rhai o ddarllenwyr ei ddydd ei Gymraeg yn anodd ei dilyn.[[cite:tu-nt-nlw,pt-sales-dwb]]",
        "Ond roedd y ffordd yn agored. Un mlynedd ar hugain yn ddiweddarach adeiladodd William Morgan ar Destament Newydd Salesbury i wneud y Beibl Cymraeg cyfan.[[cite:tu-1588-nlw]]",
    ],
    refs=[BEIBL, PARRY, GLANMOR],
)

LONG["A Welsh grammar in Milan"] = dict(
    top="milan",
    figs={
    'milan': fig('20110724 Milan Cathedral 5260.jpg', 'Jakub Hałun', SA4, 'Milan Cathedral, the church of Cardinal Borromeo, whom Gruffydd Robert served', 'Eglwys Gadeiriol Milan, eglwys y Cardinal Borromeo, y bu Gruffydd Robert yn ei wasanaethu', 3140, 2728),
    'milan1895': fig('Bemberg Fondation Toulouse - La cathédrale de Milan 1895 - Walter Sickert 23.7x15.9.jpg', 'Walter Sickert (photo: Didier Descouens)', PD, 'Milan Cathedral, painted by Walter Sickert in 1895', 'Eglwys Gadeiriol Milan, wedi’i phaentio gan Walter Sickert yn 1895', 3965, 6068),
    },
    en=[
        "In 1567, in Milan, Gruffydd Robert published the first part of his Welsh grammar, Dosparth Byrr ar y rhan gyntaf i ramadeg cymraeg, a short treatise on the first part of Welsh grammar, printed at the press of Vincenzo Girardoni.[[cite:pt-grobert-dwb]]",
        "|| Published | Milan, 1567",
        "|| Author | Gruffydd Robert, archdeacon of Anglesey",
        "|| Written as | A talk between teacher and pupil",
        "## An exile for his faith",
        "Gruffydd Robert was a Caernarfonshire man, educated at Oxford, and in November 1558 he was made archdeacon of Anglesey. He would not accept Queen Elizabeth’s authority in matters of the spirit, and about 1560 he went abroad, perhaps with his uncle Morys Clynnog.[[cite:pt-grobert-dwb]]",
        "By 1563 they were both in Rome, where he was ordained priest. From there he went to Milan, where the great archbishop Cardinal Carlo Borromeo chose him as one of his confessors, and in 1567 he was made theologian of the cathedral.[[cite:pt-grobert-dwb]]",
        "## A grammar in a vineyard",
        "He wrote his grammar as a talk between teacher and pupil, himself and Clynnog. The second part, on the parts of speech, followed about 1584, and the parts on cynghanedd and the metres before 1594.[[cite:pt-grobert-dwb]]",
        "!! milan1895",
        "He died at Milan on 15 May 1598, aged about seventy-one, and was buried close by the cathedral.[[cite:pt-grobert-dwb]]",
    ],
    cy=[
        "Yn 1567, ym Milan, cyhoeddodd Gruffydd Robert ran gyntaf ei ramadeg Cymraeg, Dosparth Byrr ar y rhan gyntaf i ramadeg cymraeg, a argraffwyd yng ngwasg Vincenzo Girardoni.[[cite:pt-grobert-dwb]]",
        "|| Cyhoeddwyd | Milan, 1567",
        "|| Awdur | Gruffydd Robert, archddiacon Môn",
        "|| Ar ffurf | Sgwrs rhwng athro a disgybl",
        "## Alltud dros ei ffydd",
        "Gŵr o Sir Gaernarfon oedd Gruffydd Robert, a addysgwyd yn Rhydychen, ac yn Nhachwedd 1558 fe’i penodwyd yn archddiacon Môn. Gwrthododd gydnabod awdurdod y Frenhines Elisabeth mewn materion ysbrydol, ac oddeutu 1560 aeth i’r Cyfandir, efallai gyda’i ewythr Morys Clynnog.[[cite:pt-grobert-dwb]]",
        "Erbyn 1563 roedd y ddau yn Rhufain, lle’i hordeiniwyd yn offeiriad. Oddi yno aeth i Filan, lle dewisodd yr archesgob mawr, y Cardinal Carlo Borromeo, ef yn un o’i gyffeswyr, ac yn 1567 fe’i penodwyd yn ddiwinydd yr eglwys gadeiriol.[[cite:pt-grobert-dwb]]",
        "## Gramadeg mewn gwinllan",
        "Ysgrifennodd ei ramadeg ar ffurf sgwrs rhwng athro a disgybl, ef ei hun a Chlynnog. Dilynodd yr ail ran, ar rannau ymadrodd, tua 1584, a’r rhannau ar y gynghanedd a’r mesurau cyn 1594.[[cite:pt-grobert-dwb]]",
        "!! milan1895",
        "Bu farw ym Milan ar 15 Mai 1598, tua un ar ddeg a thrigain oed, a’i gladdu ger yr eglwys gadeiriol.[[cite:pt-grobert-dwb]]",
    ],
    refs=[PARRY, GUIDE, GLANMOR],
)

LONG["Jesus College, Oxford"] = dict(
    top="quad",
    figs={
    'quad': fig('JesusCollegeFirstQuadSpire.png', 'Quadrangleditor', SA4, 'The first quadrangle of Jesus College, Oxford', 'Pedrongl cyntaf Coleg Iesu, Rhydychen', 1416, 1054),
    'price': fig('Hans Holbein the younger (c.1497-1543) (school of) - Hugh Price (c.1495–1574) - PCF17 - Jesus College.jpg', 'School of Hans Holbein the Younger', PD, 'Hugh Price, founder of the college, in a portrait of the school of Holbein', 'Hugh Price, sylfaenydd y coleg, mewn portread o ysgol Holbein', 881, 1200),
    },
    en=[
        "On 27 June 1571 Queen Elizabeth I gave letters patent for a new college at Oxford, Jesus College. It was founded at the asking of Dr Hugh Price of Brecon, a Welsh lawyer and churchman, who left it a bequest of sixty pounds a year.[[cite:g26-vch-jesus,g02-dwb-hughprice,g26-jesus-about]]",
        "|| Founded | 27 June 1571",
        "|| Founder | Hugh Price of Brecon",
        "|| Known as | The Welsh college",
        "!! price",
        "## The Welsh college",
        "From the first its students were almost all Welsh: in its first fifty years 233 came from Wales and 70 more from the Welsh border, against 84 Englishmen. From 1571 to 1915 every principal but one came from Wales or was of Welsh descent, and it is still called the Welsh college at Oxford, keeping St David’s Day every year.[[cite:g26-vch-jesus,g39-jesus-welsh,g26-jesus-about]]",
        "Its first graduate is thought to have been David Powel, in 1573, who in 1584 published The Historie of Cambria, the book on which nearly every writer on Welsh history leaned until 1911.[[cite:g24-dwb-powel,powel-1584]]",
        "## Treasures of Wales",
        "The college owns some of the greatest Welsh manuscripts, the Red Book of Hergest among them, kept at the Bodleian Library since 1886. Its Jesus Professor of Celtic has been based there from the start, and the first, Sir John Rhŷs, appointed in 1877, was also its Principal from 1895 until his death in 1915.[[cite:g26-vch-jesus,g19-evans-redbook,g39-jesus-welsh,pi-rhys-dwb]]",
    ],
    cy=[
        "Ar 27 Mehefin 1571 rhoddodd y Frenhines Elisabeth I lythyrau breinio i goleg newydd yn Rhydychen, Coleg Iesu. Fe’i sefydlwyd ar gais Dr Hugh Price o Aberhonddu, cyfreithiwr ac eglwyswr o Gymro, a adawodd gymynrodd o drigain punt y flwyddyn iddo.[[cite:g26-vch-jesus,g02-dwb-hughprice,g26-jesus-about]]",
        "|| Sefydlwyd | 27 Mehefin 1571",
        "|| Sylfaenydd | Hugh Price o Aberhonddu",
        "|| Fe’i gelwir | Coleg y Cymry",
        "!! price",
        "## Coleg y Cymry",
        "O’r cychwyn Cymry oedd bron y cyfan o’i fyfyrwyr: yn ei hanner can mlynedd cyntaf daeth 233 o Gymru a 70 arall o’r gororau, o’u cymharu ag 84 o Saeson. O 1571 hyd 1915 roedd pob prifathro ond un yn dod o Gymru neu o dras Gymreig, ac fe’i gelwir o hyd yn goleg y Cymry yn Rhydychen, sy’n cadw Gŵyl Ddewi bob blwyddyn.[[cite:g26-vch-jesus,g39-jesus-welsh,g26-jesus-about]]",
        "Credir mai ei raddedig cyntaf oedd David Powel, yn 1573, a gyhoeddodd yn 1584 The Historie of Cambria, y llyfr y pwysai bron pob awdur ar hanes Cymru arno hyd 1911.[[cite:g24-dwb-powel,powel-1584]]",
        "## Trysorau Cymru",
        "Mae’r coleg yn berchen ar rai o’r llawysgrifau Cymraeg mwyaf, Llyfr Coch Hergest yn eu plith, a gedwir yn Llyfrgell Bodley ers 1886. Bu ei Athro Celteg Iesu yno o’r cychwyn, ac roedd y cyntaf, Syr John Rhŷs, a benodwyd yn 1877, hefyd yn Brifathro arno o 1895 hyd ei farw yn 1915.[[cite:g26-vch-jesus,g19-evans-redbook,g39-jesus-welsh,pi-rhys-dwb]]",
    ],
    refs=[GLANMOR, ENCYC],
)

LONG["The first map of Wales"] = dict(
    top="map",
    figs={
    'map': fig('Cambriae Typus NLW.jpg', 'Humphrey Llwyd', PD, 'Cambriae Typus, Humphrey Llwyd’s map of Wales, from the atlas of Ortelius', 'Cambriae Typus, map Humphrey Llwyd o Gymru, o atlas Ortelius', 5832, 4409),
    'llwyd': fig('Humphrey Lhuyd.jpg', 'Unknown artist', PD, 'Humphrey Llwyd, from a painting at the National Library of Wales', 'Humphrey Llwyd, o baentiad yn y Llyfrgell Genedlaethol', 1200, 1364),
    'tomb': fig("St Marcella's church, Denbigh - monument to Humphrey Llwyd - geograph.org.uk - 3064133.jpg", 'Mike Searle', SA2, 'Humphrey Llwyd’s monument in St Marcella’s Church, Denbigh', 'Cofeb Humphrey Llwyd yn Eglwys Sant Marchell, Dinbych', 421, 640),
    },
    en=[
        "In 1573 the great mapmaker Abraham Ortelius printed Cambriae Typus, a map of Wales by Humphrey Llwyd of Denbigh, in a new supplement to his atlas Theatrum Orbis Terrarum. It was the first printed map of Wales, and the first to show Wales as a region of its own.[[cite:pt-hllwyd-dwb,g26-rmg-cambriae,g26-mwm-llwyd]]",
        "|| Made by | Humphrey Llwyd of Denbigh",
        "|| Printed | 1573, in the atlas of Ortelius",
        "|| Names | In Welsh, Latin and English",
        "## Humphrey Llwyd",
        "Llwyd was born about 1527 at Denbigh, of the family of Foxhall. After Oxford he served the earl of Arundel as his physician, and he sat in Parliament for Denbigh, where he is said to have helped the Bill for the Bible in Welsh. His Cronica Walliae of 1559 put a Welsh chronicle of the princes into English.[[cite:pt-hllwyd-dwb,g26-bbc-llwyd,g26-mwm-llwyd]]",
        "!! llwyd",
        "## The map",
        "The names on the map are given in Latin, English and “British”, the Welsh tongue. The map proved very popular, was reprinted many times, and was still being published in 1741.[[cite:g26-rmg-cambriae,pt-hllwyd-dwb,g26-bbc-llwyd]]",
        "Llwyd did not live to see it printed. He died at Denbigh on 21 August 1568 and lies in St Marcella’s Church, Yr Eglwys Wen.[[cite:pt-hllwyd-dwb,g26-bbc-llwyd]]",
        "!! tomb",
    ],
    cy=[
        "Yn 1573 argraffodd y mapiwr mawr Abraham Ortelius Cambriae Typus, map o Gymru gan Humphrey Llwyd o Ddinbych, mewn atodiad newydd i’w atlas Theatrum Orbis Terrarum. Dyma’r map printiedig cyntaf o Gymru, a’r cyntaf i ddangos Cymru fel tiriogaeth ar ei phen ei hun.[[cite:pt-hllwyd-dwb,g26-rmg-cambriae,g26-mwm-llwyd]]",
        "|| Gwnaed gan | Humphrey Llwyd o Ddinbych",
        "|| Argraffwyd | 1573, yn atlas Ortelius",
        "|| Enwau | Yn Gymraeg, Lladin a Saesneg",
        "## Humphrey Llwyd",
        "Ganed Llwyd tua 1527 yn Ninbych, o deulu Foxhall. Wedi Rhydychen bu’n feddyg i iarll Arundel, ac yn aelod seneddol dros Ddinbych, lle dywedir iddo gynorthwyo’r Mesur dros y Beibl Cymraeg. Yn ei Cronica Walliae (1559) troes gronicl Cymraeg o’r tywysogion i’r Saesneg.[[cite:pt-hllwyd-dwb,g26-bbc-llwyd,g26-mwm-llwyd]]",
        "!! llwyd",
        "## Y map",
        "Rhoddir yr enwau ar y map yn Lladin, Saesneg a “Brytaneg”, sef y Gymraeg. Bu’r map yn boblogaidd iawn, fe’i hailargraffwyd lawer gwaith, ac roedd yn dal i gael ei gyhoeddi yn 1741.[[cite:g26-rmg-cambriae,pt-hllwyd-dwb,g26-bbc-llwyd]]",
        "Ni fu Llwyd fyw i’w weld mewn print. Bu farw yn Ninbych ar 21 Awst 1568 ac mae’n gorwedd yn Eglwys Sant Marchell, yr Eglwys Wen.[[cite:pt-hllwyd-dwb,g26-bbc-llwyd]]",
        "!! tomb",
    ],
    refs=[GLANMOR, ENCYC, NLW],
)

LONG["Richard Gwyn executed"] = dict(
    top="cathedral",
    figs={
    'cathedral': fig('Wrexham Cathedral (geograph 5518262 cropped).jpg', 'Roger Cornfoot', SA2, 'Wrexham Cathedral, where relics of St Richard Gwyn are kept', 'Eglwys Gadeiriol Wrecsam, lle cedwir creiriau Sant Richard Gwyn', 555, 740),
    },
    en=[
        "On 15 October 1584, at Wrexham, the schoolmaster and poet Richard Gwyn was put to death for holding to the Catholic faith. His last words were in Welsh: “Iesu, trugarha wrthyf!”, Jesus, have mercy on me.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-wrexhamhist-gwyn,g27-nce-gwyn]]",
        "|| Born | Llanidloes, about 1537",
        "|| Died | Wrexham, 15 October 1584",
        "|| Made a saint | 25 October 1970",
        "## The schoolmaster",
        "Richard Gwyn was born at Llanidloes about 1537. He went first to Oxford and then to St John’s College, Cambridge, where the master, Dr Bullock, supported him. In 1562 he came home to Wales and turned to teaching, keeping school at Overton, Wrexham and other places, and later at Erbistock.[[cite:pt-gwyn-dwb,g27-nce-gwyn,g27-cathenc-gwyn,g24-rlhb-gwyn]]",
        "## Faithful to the end",
        "He was taken at Wrexham in 1579 and escaped, but was arrested again in 1580. For four years he was held in prison at Ruthin and Wrexham and brought from assize to assize. In October 1584 he was tried at Wrexham and condemned.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-cathenc-gwyn]]",
        "Five carols and a funeral ode that he wrote in Welsh survive, poems in defence of the Catholic faith.[[cite:g27-cathenc-gwyn,pt-gwyn-dwb]]",
        "## Saint Richard Gwyn",
        "He was beatified on 13 December 1929, and on 25 October 1970 Pope Paul VI declared him a saint, one of the Forty Martyrs of England and Wales. Each year Catholics walk in procession to the Beast Market at Wrexham in his memory, and a pilgrimage Mass is said in Wrexham cathedral near his feast day.[[cite:g24-rlhb-gwyn,g27-wrexhamhist-gwyn,g27-lms-wrexham]]",
    ],
    cy=[
        "Ar 15 Hydref 1584, yn Wrecsam, rhoddwyd yr athro ysgol a’r bardd Richard Gwyn i farwolaeth am lynu wrth y ffydd Gatholig. Yn Gymraeg yr oedd ei eiriau olaf: “Iesu, trugarha wrthyf!”[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-wrexhamhist-gwyn,g27-nce-gwyn]]",
        "|| Ganed | Llanidloes, tua 1537",
        "|| Bu farw | Wrecsam, 15 Hydref 1584",
        "|| Gwnaed yn sant | 25 Hydref 1970",
        "## Yr athro ysgol",
        "Ganed Richard Gwyn yn Llanidloes tua 1537. Aeth yn gyntaf i Rydychen ac yna i Goleg Sant Ioan, Caergrawnt, lle cafodd gymorth y meistr, Dr Bullock. Yn 1562 daeth adref i Gymru a throi at ddysgu, gan gadw ysgol yn Owrtyn, Wrecsam a mannau eraill, ac yn ddiweddarach yn Erbistog.[[cite:pt-gwyn-dwb,g27-nce-gwyn,g27-cathenc-gwyn,g24-rlhb-gwyn]]",
        "## Ffyddlon hyd y diwedd",
        "Fe’i daliwyd yn Wrecsam yn 1579 a dihangodd, ond fe’i restiwyd eto yn 1580. Am bedair blynedd fe’i cadwyd yng ngharchar yn Rhuthun a Wrecsam a’i ddwyn o frawdlys i frawdlys. Ym mis Hydref 1584 fe’i profwyd yn Wrecsam a’i gondemnio.[[cite:pt-gwyn-dwb,g24-rlhb-gwyn,g27-cathenc-gwyn]]",
        "Mae pum carol a marwnad a ysgrifennodd yn Gymraeg wedi goroesi, cerddi yn amddiffyn y ffydd Gatholig.[[cite:g27-cathenc-gwyn,pt-gwyn-dwb]]",
        "## Sant Richard Gwyn",
        "Fe’i gwynfydwyd ar 13 Rhagfyr 1929, ac ar 25 Hydref 1970 cyhoeddodd y Pab Pawl VI ef yn sant, un o Ddeugain Merthyr Cymru a Lloegr. Bob blwyddyn mae Catholigion yn gorymdeithio i’r Farchnad Anifeiliaid yn Wrecsam er cof amdano, a dywedir Offeren bererindod yn eglwys gadeiriol Wrecsam ger dydd ei ŵyl.[[cite:g24-rlhb-gwyn,g27-wrexhamhist-gwyn,g27-lms-wrexham]]",
    ],
    refs=[GLANMOR, DWB],
)

LONG["Copper at Aberdulais"] = dict(
    top="falls",
    figs={
    'falls': fig('Aberdulais Falls (4987).jpg', 'Nilfanion', SA4, 'The falls at Aberdulais, which have given power to industry since 1584', 'Y rhaeadr yn Aberdulais, a roddodd bŵer i ddiwydiant er 1584', 4288, 2848),
    'mill': fig('Aberdylis, vale of Neath.jpeg', 'George Orleans Delamotte', PD, 'The mill at Aberdulais in a print by George Orleans Delamotte', 'Y felin yn Aberdulais mewn print gan George Orleans Delamotte', 700, 511),
    'wheel': fig('Waterwheel at Aberdulais Tin Works (5038).jpg', 'Nilfanion', SA4, 'The waterwheel at Aberdulais today', 'Yr olwyn ddŵr yn Aberdulais heddiw', 4288, 2848),
    },
    en=[
        "In 1584 the falls at Aberdulais, near Neath, began to drive the works of a copper smelter, set up by the German engineer Ulrich Frosse to turn copper into coin for Queen Elizabeth I. The river gave the power.[[cite:g27-britexp-aberdulais,g39-nt-aberdulais,k6-aberdulais-nt]]",
        "|| Began | 1584",
        "|| Built by | Ulrich Frosse",
        "|| Today | National Trust",
        "## Water and stone",
        "At Aberdulais the river Dulais tumbles down a narrow gorge outside Neath, and more than 160 million litres of water can pass over the falls in a day. That fall of water, with timber and coal close at hand, gave the power that drove the works.[[cite:g27-britexp-aberdulais,g39-nt-aberdulais]]",
        "!! mill",
        "## Four hundred years of work",
        "After the copper, the falls drove ironworking, textile and corn mills, and above all a tinplate works, whose tinplate went all over the world in the nineteenth century.[[cite:g39-nt-aberdulais,g27-britexp-aberdulais]]",
        "Since 1980 the National Trust has cared for the falls and the old works, and a wheel turns there again, Europe’s largest generating waterwheel, making green energy.[[cite:g39-nt-aberdulais,k6-aberdulais-nt]]",
        "!! wheel",
    ],
    cy=[
        "Yn 1584 dechreuodd y rhaeadr yn Aberdulais, ger Castell-nedd, yrru gwaith toddi copr, a sefydlwyd gan y peiriannydd o’r Almaen Ulrich Frosse i droi copr yn arian bath i’r Frenhines Elisabeth I. Yr afon a roddai’r pŵer.[[cite:g27-britexp-aberdulais,g39-nt-aberdulais,k6-aberdulais-nt]]",
        "|| Dechreuodd | 1584",
        "|| Codwyd gan | Ulrich Frosse",
        "|| Heddiw | Yr Ymddiriedolaeth Genedlaethol",
        "## Dŵr a charreg",
        "Yn Aberdulais mae afon Dulais yn disgyn drwy geunant cul y tu allan i Gastell-nedd, a gall dros 160 miliwn litr o ddŵr lifo dros y rhaeadr mewn diwrnod. Y cwymp dŵr hwnnw, gyda choed a glo wrth law, a roddai’r pŵer i yrru’r gwaith.[[cite:g27-britexp-aberdulais,g39-nt-aberdulais]]",
        "!! mill",
        "## Pedair canrif o waith",
        "Wedi’r copr, gyrrodd y rhaeadr waith haearn, melinau tecstilau ac ŷd, ac yn bennaf oll waith tunplat, yr âi ei dunplat dros y byd i gyd yn y bedwaredd ganrif ar bymtheg.[[cite:g39-nt-aberdulais,g27-britexp-aberdulais]]",
        "Ers 1980 mae’r Ymddiriedolaeth Genedlaethol yn gofalu am y rhaeadr a’r hen waith, ac mae olwyn yn troi yno eto, yr olwyn ddŵr gynhyrchu fwyaf yn Ewrop, yn creu ynni gwyrdd.[[cite:g39-nt-aberdulais,k6-aberdulais-nt]]",
        "!! wheel",
    ],
    refs=[GLANMOR, CADW, ENCYC],
)

LONG["Madog’s voyage in print"] = dict(
    top="owain",
    figs={
    'owain': fig('OwainGwynedd HistorieofCambria.png', 'David Powel, Humphrey Llwyd', PD, 'Owain Gwynedd, Madog’s father, as drawn in The Historie of Cambria, 1584', 'Owain Gwynedd, tad Madog, fel y’i lluniwyd yn The Historie of Cambria, 1584', 496, 503),
    },
    en=[
        "In 1584 David Powel published The Historie of Cambria, now called Wales, the history on which nearly every writer on Wales before 1282 would lean until 1911. In it, for the first time in print, was the Welsh tradition that Madog ab Owain Gwynedd sailed west about 1170 and came to a land unknown.[[cite:g24-dwb-powel,powel-1584,g04-eoa-madoc]]",
        "|| Book | The Historie of Cambria, 1584",
        "|| Editor | David Powel, vicar of Ruabon",
        "|| From the work of | Humphrey Llwyd of Denbigh",
        "## Llwyd and Powel",
        "Humphrey Llwyd of Denbigh had put Brut y Tywysogion, the chronicle of the princes, into English. In 1583 Sir Henry Sidney asked his chaplain David Powel, vicar of Ruabon and thought to be the first graduate of Jesus College, to prepare it for the press, and Powel enlarged it and printed it.[[cite:g24-dwb-powel,pt-hllwyd-dwb]]",
        "## Madog sails west",
        "Welsh tradition holds that Madog, son of King Owain Gwynedd, “sought adventures by seas, sailing west … that he came to a land unknown”.[[cite:powel-1584]]",
        "## Britain’s claim to America",
        "The story was soon taken up as Britain’s claim to the New World: John Dee in 1580 and George Peckham in 1583 used it to argue that England’s claim to the Americas came first.[[cite:g04-eoa-madoc]]",
        "In 1585 Powel also published Gerald of Wales’s Journey through Wales and Description of Wales, the first printed text of Gerald.[[cite:g24-dwb-powel]]",
    ],
    cy=[
        "Yn 1584 cyhoeddodd David Powel The Historie of Cambria, now called Wales, yr hanes y pwysai bron pob awdur ar Gymru cyn 1282 arno hyd 1911. Ynddo, am y tro cyntaf mewn print, roedd y traddodiad Cymreig i Fadog ab Owain Gwynedd hwylio tua’r gorllewin tua 1170 a dod i wlad anhysbys.[[cite:g24-dwb-powel,powel-1584,g04-eoa-madoc]]",
        "|| Llyfr | The Historie of Cambria, 1584",
        "|| Golygydd | David Powel, ficer Rhiwabon",
        "|| O waith | Humphrey Llwyd o Ddinbych",
        "## Llwyd a Powel",
        "Roedd Humphrey Llwyd o Ddinbych wedi rhoi Brut y Tywysogion yn Saesneg. Yn 1583 gofynnodd Syr Henry Sidney i’w gaplan David Powel, ficer Rhiwabon, y credir mai ef oedd graddedig cyntaf Coleg Iesu, ei baratoi i’r wasg, ac ehangodd Powel ef a’i argraffu.[[cite:g24-dwb-powel,pt-hllwyd-dwb]]",
        "## Madog yn hwylio tua’r gorllewin",
        "Yn ôl traddodiad Cymreig aeth Madog, mab y Brenin Owain Gwynedd, i chwilio am anturiaethau ar y môr, gan hwylio tua’r gorllewin nes dod i wlad anhysbys.[[cite:powel-1584]]",
        "## Hawl Prydain ar America",
        "Cymerwyd yr hanes yn fuan fel hawl Prydain ar y Byd Newydd: defnyddiodd John Dee yn 1580 a George Peckham yn 1583 ef i ddadlau mai hawl Lloegr ar yr Amerig oedd y gyntaf.[[cite:g04-eoa-madoc]]",
        "Yn 1585 cyhoeddodd Powel hefyd Daith drwy Gymru a Disgrifiad o Gymru Gerallt Gymro, y testun printiedig cyntaf o waith Gerallt.[[cite:g24-dwb-powel]]",
    ],
    refs=[GLANMOR, PARRY, ENCYC],
)


LONG["The Welsh Bible"] = dict(
    top="g:trea-bible-1588",
    figs={
    'tymawr': fig('Tŷ Mawr Wybrnant ger Penmachno, Betws-y-coed, Conwy, Cymru Wales - home of William Morgan 01.jpg', 'Llywelyn2000', SA4, 'Tŷ Mawr Wybrnant, near Penmachno, where William Morgan was born', 'Tŷ Mawr Wybrnant, ger Penmachno, lle ganed William Morgan', 5327, 4120),
    'genesis': fig('1588 First Welsh Bible f.1.r Genesis.jpg', 'William Morgan', CC0, 'The first page of Genesis in the Bible of 1588', 'Tudalen gyntaf Genesis ym Meibl 1588', 759, 1200),
    },
    en=[
        "In 1588 the whole Bible came out in Welsh, the work of William Morgan, vicar of Llanrhaeadr-ym-Mochnant. The National Library of Wales calls it “the foundation stone on which modern Welsh literature has been based”.[[cite:tu-1588-nlw,g27-stdavids-bible]]",
        "|| Published | 1588",
        "|| Translator | William Morgan",
        "|| Printed by | The deputies of Christopher Barker, the Queen’s Printer",
        "## A boy from Wybrnant",
        "William Morgan was born about 1545 at Tŷ Mawr Wybrnant, in the parish of Penmachno, the son of a tenant on the Gwydir estates. He is said to have been taught first by a former monk, and went on to St John’s College, Cambridge, where he became a doctor of divinity in 1583.[[cite:pt-morgan-dwb,lp-tymawrw-coflein,g27-venn-morgan]]",
        "!! tymawr",
        "## The great task",
        "In 1578 he became vicar of Llanrhaeadr-ym-Mochnant, and there, about the same year, he took the huge task on himself. He translated the Old Testament from the Hebrew, and revised Salesbury’s New Testament from the Greek.[[cite:tu-1588-nlw,pt-morgan-dwb,g27-venn-morgan]]",
        "!! place-llanrhaeadr",
        "The great folio was printed in black letter, to stand in the churches of Wales.[[cite:tu-1588-nlw]]",
        "!! genesis",
        "## The language of a nation",
        "Morgan took the rich classical Welsh of the poets and made of it the literary Welsh still used today. His Bible let the Welsh read the scriptures in their own tongue, and it is a great monument in the history of the language.[[cite:tu-1588-nlw,g27-stdavids-bible]]",
        "He became bishop of Llandaff in 1595 and of St Asaph in 1601, and died on 10 September 1604. Tŷ Mawr is kept by the National Trust.[[cite:g27-venn-morgan,pl-nt-wybrnant]]",
    ],
    cy=[
        "Yn 1588 daeth y Beibl cyfan allan yn Gymraeg, gwaith William Morgan, ficer Llanrhaeadr-ym-Mochnant. Geilw’r Llyfrgell Genedlaethol ef yn faen sylfaen y codwyd llenyddiaeth Gymraeg fodern arno.[[cite:tu-1588-nlw,g27-stdavids-bible]]",
        "|| Cyhoeddwyd | 1588",
        "|| Cyfieithydd | William Morgan",
        "|| Argraffwyd gan | Ddirprwyon Christopher Barker, Argraffydd y Frenhines",
        "## Bachgen o Wybrnant",
        "Ganed William Morgan tua 1545 yn Nhŷ Mawr Wybrnant, ym mhlwyf Penmachno, yn fab i un o ddeiliaid ystad Gwydir. Dywedir mai cyn-fynach a’i dysgodd gyntaf, ac aeth ymlaen i Goleg Sant Ioan, Caergrawnt, lle daeth yn ddoethur mewn diwinyddiaeth yn 1583.[[cite:pt-morgan-dwb,lp-tymawrw-coflein,g27-venn-morgan]]",
        "!! tymawr",
        "## Y gwaith mawr",
        "Yn 1578 daeth yn ficer Llanrhaeadr-ym-Mochnant, ac yno, tua’r un flwyddyn, ymgymerodd â’r gwaith mawr ei hun. Cyfieithodd yr Hen Destament o’r Hebraeg, a diwygio Testament Newydd Salesbury o’r Groeg.[[cite:tu-1588-nlw,pt-morgan-dwb,g27-venn-morgan]]",
        "!! place-llanrhaeadr",
        "Argraffwyd y ffolio mawr mewn llythyren ddu, i sefyll yn eglwysi Cymru.[[cite:tu-1588-nlw]]",
        "!! genesis",
        "## Iaith cenedl",
        "Cymerodd Morgan Gymraeg clasurol cyfoethog y beirdd a gwneud ohoni’r Gymraeg llenyddol a ddefnyddir heddiw. Galluogodd ei Feibl y Cymry i ddarllen yr ysgrythurau yn eu hiaith eu hunain, ac mae’n gofeb fawr yn hanes yr iaith.[[cite:tu-1588-nlw,g27-stdavids-bible]]",
        "Daeth yn esgob Llandaf yn 1595 ac yn esgob Llanelwy yn 1601, a bu farw ar 10 Medi 1604. Cedwir Tŷ Mawr gan yr Ymddiriedolaeth Genedlaethol.[[cite:g27-venn-morgan,pl-nt-wybrnant]]",
    ],
    refs=[BEIBL, GLANMOR, PARRY, NLW],
)

LONG["Siôn Dafydd Rhys’s grammar"] = dict(
    top="title",
    figs={
    'title': fig('Cambrobrytannicae Cymraecaeve Linguae Institutiones et Rudimenta 1592 title page.jpg', 'Siôn Dafydd Rhys', PD, 'The title page of Siôn Dafydd Rhys’s grammar, 1592', 'Wynebddalen gramadeg Siôn Dafydd Rhys, 1592', 387, 600),
    'alpha': fig('Alphabet of Siôn Dafydd Rhys.png', 'Siôn Dafydd Rhys', PD, 'The Welsh alphabet as Siôn Dafydd Rhys set it out', 'Yr wyddor Gymraeg fel y’i gosododd Siôn Dafydd Rhys', 2396, 360),
    'memorial': fig('Memorial to the Catholic Recusant, Sion Dafydd Rhys - geograph.org.uk - 1392427.jpg', 'Eric Jones', SA2, 'The memorial to Siôn Dafydd Rhys at Llanfaethlu, where he was born', 'Y gofeb i Siôn Dafydd Rhys yn Llanfaethlu, lle ganed ef', 640, 541),
    },
    en=[
        "In 1592 Siôn Dafydd Rhys published a great grammar of Welsh written in Latin, Cambrobrytannicae Cymraecaeve Linguae Institutiones et Rudimenta. He wrote it in Latin so that the scholars of Europe could learn of the Welsh language and the art of its poets.[[cite:tu-sdr-dwb]]",
        "|| Published | 1592",
        "|| Paid for by | Sir Edward Stradling of St Donats",
        "|| Language | Latin",
        "## From Llanfaethlu to Siena",
        "He was born in 1534 at Llanfaethlu in Anglesey, of a humble family. After Christ Church, Oxford, he left for the Continent about 1555 and graduated as a doctor of medicine at the University of Siena. He taught at a school in Pistoia, and at Padua in 1569 printed a book on Italian pronunciation, probably for Welshmen visiting Italy.[[cite:tu-sdr-dwb]]",
        "!! memorial",
        "## The grammar",
        "Back in Wales, he practised as a physician at Cardiff and later settled at Clun Hir in Brecknock. Sir Edward Stradling of St Donats paid for the printing of his grammar.[[cite:tu-sdr-dwb]]",
        "Beside the grammar the book holds a long study of Welsh prosody, the rules of strict-metre poetry, drawn from the treatises of the bards. It keeps knowledge found nowhere else.[[cite:tu-sdr-dwb]]",
        "!! alpha",
    ],
    cy=[
        "Yn 1592 cyhoeddodd Siôn Dafydd Rhys ramadeg mawr o’r Gymraeg wedi’i ysgrifennu mewn Lladin, Cambrobrytannicae Cymraecaeve Linguae Institutiones et Rudimenta. Ysgrifennodd ef mewn Lladin fel y gallai ysgolheigion Ewrop ddysgu am yr iaith Gymraeg a chelfyddyd ei beirdd.[[cite:tu-sdr-dwb]]",
        "|| Cyhoeddwyd | 1592",
        "|| Talwyd gan | Syr Edward Stradling o Sain Dunwyd",
        "|| Iaith | Lladin",
        "## O Lanfaethlu i Siena",
        "Ganed ef yn 1534 yn Llanfaethlu ym Môn, o deulu cyffredin. Wedi Christ Church, Rhydychen, aeth i’r Cyfandir tua 1555 a graddio’n feddyg ym Mhrifysgol Siena. Bu’n athro mewn ysgol yn Pistoia, ac yn Padua yn 1569 argraffodd lyfr ar ynganu’r Eidaleg, i Gymry yn yr Eidal yn ôl pob tebyg.[[cite:tu-sdr-dwb]]",
        "!! memorial",
        "## Y gramadeg",
        "Yn ôl yng Nghymru, bu’n feddyg yng Nghaerdydd ac yn ddiweddarach ymsefydlodd yng Nghlun Hir ym Mrycheiniog. Talodd Syr Edward Stradling o Sain Dunwyd am argraffu ei ramadeg.[[cite:tu-sdr-dwb]]",
        "Ochr yn ochr â’r gramadeg mae’r llyfr yn cynnwys astudiaeth hir o gerdd dafod, rheolau’r mesurau caeth, wedi’i thynnu o ddosbarthiadau’r beirdd. Mae’n cadw gwybodaeth na cheir mohoni yn unman arall.[[cite:tu-sdr-dwb]]",
        "!! alpha",
    ],
    refs=[PARRY, GUIDE, DWB],
)

LONG["Thomas Button in Hudson Bay"] = dict(
    top="button",
    figs={
    'button': fig('Thomas Button.png', 'Unidentified painter', PD, 'Sir Thomas Button', 'Syr Thomas Button', 1944, 2303),
    'nelson': fig('Nelson River near Norway House, from the air.jpg', 'US Mission Canada', BY2, 'The Nelson River, which Button named, seen from the air', 'Afon Nelson, a enwyd gan Button, o’r awyr', 3648, 2736),
    },
    en=[
        "About the beginning of May 1612 Thomas Button of Glamorgan sailed with the ships Resolution and Discovery to learn the fate of the explorer Henry Hudson and to search for the North West Passage. He crossed Hudson Bay and wintered at the mouth of a great river.[[cite:g27-mhs-button,pt-button-dwb,g27-dcb-button]]",
        "|| Sailed | May 1612",
        "|| Ships | Resolution and Discovery",
        "|| Named | The Nelson River and New Wales",
        "## New Wales",
        "Button was the fourth son of Miles Button of Worleton, in the parish of St Lythans, Glamorgan. He wintered where Port Nelson stands today, and named the river after Robert Nelson, master of the Resolution, who died there.[[cite:pt-button-dwb,g27-dcb-button,g27-mhs-button]]",
        "He named the land New Wales, and he is credited with the first claim for his country to the west coast of Hudson Bay.[[cite:g27-mhs-button]]",
        "!! nelson",
        "## Admiral",
        "In 1613 he sailed north and named Mansel Island after his kinsman Sir Robert Mansel, and he came home that September. He was knighted at Dublin in 1616 and served for the rest of his long career as Admiral of the King’s ships on the coast of Ireland. He died in 1634.[[cite:g27-mhs-button,pt-button-dwb]]",
    ],
    cy=[
        "Tua dechrau Mai 1612 hwyliodd Thomas Button o Forgannwg gyda’r llongau Resolution a Discovery i gael gwybod beth a ddaeth o’r fforiwr Henry Hudson ac i chwilio am Fwlch y Gogledd-orllewin. Croesodd Fae Hudson a gaeafu wrth geg afon fawr.[[cite:g27-mhs-button,pt-button-dwb,g27-dcb-button]]",
        "|| Hwyliodd | Mai 1612",
        "|| Llongau | Resolution a Discovery",
        "|| Enwodd | Afon Nelson a New Wales",
        "## Cymru Newydd",
        "Button oedd pedwerydd mab Miles Button o Worleton, ym mhlwyf Llwyneliddon, Morgannwg. Gaeafodd lle saif Port Nelson heddiw, ac enwodd yr afon ar ôl Robert Nelson, meistr y Resolution, a fu farw yno.[[cite:pt-button-dwb,g27-dcb-button,g27-mhs-button]]",
        "Enwodd y tir yn New Wales, Cymru Newydd, a rhoddir iddo’r clod am hawlio arfordir gorllewinol Bae Hudson gyntaf dros ei wlad.[[cite:g27-mhs-button]]",
        "!! nelson",
        "## Llyngesydd",
        "Yn 1613 hwyliodd tua’r gogledd ac enwi Ynys Mansel ar ôl ei berthynas Syr Robert Mansel, a daeth adref y mis Medi hwnnw. Fe’i hurddwyd yn farchog yn Nulyn yn 1616, a bu weddill ei yrfa hir yn Llyngesydd llongau’r Brenin ar arfordir Iwerddon. Bu farw yn 1634.[[cite:g27-mhs-button,pt-button-dwb]]",
    ],
    refs=[ENCYC, DWB],
)

LONG["The New River"] = dict(
    top="hugh",
    figs={
    'hugh': fig('Sir Hugh Myddelton, 1st Bt by Cornelius Johnson.jpg', 'Cornelius Johnson', PD, 'Sir Hugh Myddelton, painted by Cornelius Johnson', 'Syr Hugh Myddelton, wedi’i baentio gan Cornelius Johnson', 2400, 3062),
    'river': fig('New River Loop 02.jpg', 'James Cracknell', SA4, 'The New River at Enfield, still flowing four hundred years on', 'Yr Afon Newydd yn Enfield, yn llifo o hyd bedair canrif yn ddiweddarach', 2400, 1800),
    'statue': fig('Statue of Sir Hugh Myddelton - geograph.org.uk - 3847607.jpg', 'N Chadwick', SA2, 'The statue of Sir Hugh Myddelton on Islington Green', 'Cerflun Syr Hugh Myddelton ar Islington Green', 640, 430),
    },
    en=[
        "In 1613 the New River was finished, bringing fresh water to London from springs near Ware along a channel some forty miles long, following the lie of the land with a gentle fall all the way. It was the work of Hugh Myddelton of Denbigh.[[cite:g27-tla-newriver,g27-dwb-myddelton]]",
        "|| Finished | 1613",
        "|| Length | About 38–42 miles",
        "|| Builder | Hugh Myddelton of Denbigh",
        "## A goldsmith from Denbigh",
        "Hugh Myddelton was born in 1560, the youngest son of Richard Myddelton of Denbigh. He was apprenticed to a London goldsmith and grew rich in the trade. He helped Denbigh win its new charter in 1596 and sat in Parliament for the borough from 1603 to 1628.[[cite:g27-dwb-myddelton]]",
        "## Water for London",
        "The work began in 1609, paid for out of his own profits as a goldsmith. In 1613 the Crown came in with him, and in 1619 the New River Company was formed, one of the first joint-stock companies to supply a public service.[[cite:g27-dwb-myddelton,g27-tla-newriver]]",
        "!! river",
        "## Mines in Cardiganshire",
        "In 1617 Myddelton leased the lead and silver mines of Cardiganshire, Cwmsymlog among them, worked them with success, and gave silver cups to Denbigh and Ruthin. He was made a baronet in 1622 and died on 10 December 1631.[[cite:g27-dwb-myddelton,sv-darren]]",
        "!! statue",
    ],
    cy=[
        "Yn 1613 gorffennwyd yr Afon Newydd, gan ddod â dŵr glân i Lundain o ffynhonnau ger Ware ar hyd sianel tua deugain milltir o hyd, yn dilyn tro’r tir gyda chwymp graddol yr holl ffordd. Gwaith Hugh Myddelton o Ddinbych ydoedd.[[cite:g27-tla-newriver,g27-dwb-myddelton]]",
        "|| Gorffennwyd | 1613",
        "|| Hyd | Tua 38–42 milltir",
        "|| Adeiladydd | Hugh Myddelton o Ddinbych",
        "## Eurych o Ddinbych",
        "Ganed Hugh Myddelton yn 1560, mab ieuengaf Richard Myddelton o Ddinbych. Bu’n brentis i eurych yn Llundain a daeth yn gyfoethog yn y grefft. Helpodd Ddinbych i ennill ei siarter newydd yn 1596 a bu’n aelod seneddol dros y fwrdeistref o 1603 hyd 1628.[[cite:g27-dwb-myddelton]]",
        "## Dŵr i Lundain",
        "Dechreuodd y gwaith yn 1609, wedi’i dalu o’i elw ei hun fel eurych. Yn 1613 ymunodd y Goron ag ef, ac yn 1619 ffurfiwyd Cwmni’r Afon Newydd, un o’r cwmnïau cyd-stoc cyntaf i ddarparu gwasanaeth cyhoeddus.[[cite:g27-dwb-myddelton,g27-tla-newriver]]",
        "!! river",
        "## Mwyngloddiau Ceredigion",
        "Yn 1617 cymerodd Myddelton fwyngloddiau plwm ac arian Sir Aberteifi ar brydles, Cwmsymlog yn eu plith, a’u gweithio’n llwyddiannus, a rhoddodd gwpanau arian i Ddinbych a Rhuthun. Fe’i gwnaed yn farwnig yn 1622 a bu farw ar 10 Rhagfyr 1631.[[cite:g27-dwb-myddelton,sv-darren]]",
        "!! statue",
    ],
    refs=[ENCYC, DWB, GLANMOR],
)

LONG["The Bible revised"] = dict(
    top="parry",
    figs={
    'parry': fig('Richard Parry, Cofeb Llanelwy, St Asaph 07.jpg', 'Llywelyn2000', SA4, 'Bishop Richard Parry on the Translators’ Memorial at St Asaph', 'Yr Esgob Richard Parry ar Gofeb y Cyfieithwyr yn Llanelwy', 2848, 4272),
    'page': fig('Y bibl cyssegr-lan (page 583 crop).jpg', 'William Morgan, Richard Parry and John Davies', PD, 'A page of the 1620 text, as it was still printed in 1900', 'Tudalen o destun 1620, fel yr argreffid ef o hyd yn 1900', 934, 1372),
    },
    en=[
        "In 1620 a revised Welsh Bible was published, the work of Richard Parry, bishop of St Asaph, and his brother-in-law John Davies, rector of Mallwyd.[[cite:k6-parry-dwb,pt-jdm-dwb,g27-gtj-rudimenta]]",
        "|| Published | 1620",
        "|| Revisers | Bishop Richard Parry and Dr John Davies of Mallwyd",
        "|| Built on | William Morgan’s Bible of 1588",
        "## Polishing Morgan’s Welsh",
        "After William Morgan died in 1604, Parry and Davies took up his Bible again and revised it, together with the Book of Common Prayer that followed in 1621.[[cite:k6-parry-dwb,g27-gtj-rudimenta]]",
        "John Davies, one of the great scholars of Wales, is believed to have been the main editor of the work, and much of the credit for the uniformity and correctness of its Welsh is given to him.[[cite:pt-jdm-dwb,k6-parry-dwb]]",
        "!! page",
        "## A Bible for the home",
        "Ten years later, in 1630, came Y Beibl Bach, the little Bible, the first Welsh Bible small enough to carry, paid for by Rowland Heylyn and Sir Thomas Myddelton.[[cite:g27-dwb-myddelton,k6-heylyn-dwb]]",
    ],
    cy=[
        "Yn 1620 cyhoeddwyd Beibl Cymraeg diwygiedig, gwaith Richard Parry, esgob Llanelwy, a’i frawd-yng-nghyfraith John Davies, rheithor Mallwyd.[[cite:k6-parry-dwb,pt-jdm-dwb,g27-gtj-rudimenta]]",
        "|| Cyhoeddwyd | 1620",
        "|| Diwygwyr | Yr Esgob Richard Parry a Dr John Davies, Mallwyd",
        "|| Yn seiliedig ar | Feibl William Morgan, 1588",
        "## Coethi Cymraeg Morgan",
        "Wedi i William Morgan farw yn 1604, cymerodd Parry a Davies ei Feibl eto a’i ddiwygio, ynghyd â’r Llyfr Gweddi Gyffredin a ddilynodd yn 1621.[[cite:k6-parry-dwb,g27-gtj-rudimenta]]",
        "Credir mai John Davies, un o ysgolheigion mawr Cymru, oedd prif olygydd y gwaith, a rhoddir iddo lawer o’r clod am gysondeb a chywirdeb ei Gymraeg.[[cite:pt-jdm-dwb,k6-parry-dwb]]",
        "!! page",
        "## Beibl i’r aelwyd",
        "Ddeng mlynedd yn ddiweddarach, yn 1630, daeth Y Beibl Bach, y Beibl Cymraeg cyntaf digon bach i’w gario, wedi’i dalu amdano gan Rowland Heylyn a Syr Thomas Myddelton.[[cite:g27-dwb-myddelton,k6-heylyn-dwb]]",
    ],
    refs=[BEIBL, GLANMOR, PARRY],
)

LONG["The psalms in song"] = dict(
    top="prys",
    figs={
    'prys': fig('Edmund Prys, cofeb y cyfieithwyr, Llanelwy - St Asaph 02.jpg', 'Llywelyn2000', SA4, 'Edmwnd Prys on the Translators’ Memorial at St Asaph', 'Edmwnd Prys ar Gofeb y Cyfieithwyr yn Llanelwy', 2690, 4035),
    'maentwrog': fig("Eglwys Sant Twrog, Maentwrog St Twrog's church, Maentwrog, Gwynedd, Cymru, Wales 18.JPG", 'Llywelyn2000', SA4, 'St Twrog’s Church, Maentwrog, where Prys was rector and where he lies', 'Eglwys Sant Twrog, Maentwrog, lle bu Prys yn rheithor ac lle mae’n gorwedd', 4002, 2668),
    },
    en=[
        "In 1621 Edmwnd Prys’s psalms in Welsh metre, Salmau Cân, were printed in London with the Welsh Book of Common Prayer. He set them in a metre better suited to music than any before, so that they could be sung, and the book held tunes too: the first Welsh book in which music was printed.[[cite:pt-prys-dwb]]",
        "|| Published | 1621",
        "|| Poet | Edmwnd Prys, archdeacon of Merioneth",
        "|| Printed with | The Welsh Book of Common Prayer",
        "## The archdeacon of Merioneth",
        "Edmwnd Prys was born in 1544, perhaps at Y Gydros in the parish of Llanfor, Meirionnydd, and went from the St Asaph cathedral school to St John’s College, Cambridge. From 1572 he held Ffestiniog with Maentwrog, from 1576 he was archdeacon of Merioneth, and in 1602 he became a canon of St Asaph.[[cite:pt-prys-dwb,g27-venn-prys]]",
        "## Poet of the old school",
        "Prys wrote much poetry in the strict metres himself. His best-known contest in verse was the long one with the poet Wiliam Cynwal, the new learning of the universities against the old learning of the bards.[[cite:pt-prys-dwb,g27-dwb-cynwal]]",
        "But for the psalms he chose a simpler metre, fit for singing, and his Salmau Cân were printed again many times.[[cite:pt-prys-dwb]]",
        "!! maentwrog",
        "He died in 1623 and was buried at Maentwrog.[[cite:pt-prys-dwb,g27-venn-prys]]",
    ],
    cy=[
        "Yn 1621 argraffwyd salmau cân Edmwnd Prys, Salmau Cân, yn Llundain gyda’r Llyfr Gweddi Gyffredin Cymraeg. Fe’u gosododd ar fesur gwell i’w ganu nag unrhyw un o’u blaen, fel y gellid eu canu, ac roedd tonau yn y llyfr hefyd: y llyfr Cymraeg cyntaf i gynnwys cerddoriaeth brintiedig.[[cite:pt-prys-dwb]]",
        "|| Cyhoeddwyd | 1621",
        "|| Bardd | Edmwnd Prys, archddiacon Meirionnydd",
        "|| Argraffwyd gyda | Y Llyfr Gweddi Gyffredin Cymraeg",
        "## Archddiacon Meirionnydd",
        "Ganed Edmwnd Prys yn 1544, efallai yn Y Gydros ym mhlwyf Llanfor, Meirionnydd, ac aeth o ysgol eglwys gadeiriol Llanelwy i Goleg Sant Ioan, Caergrawnt. O 1572 daliodd Ffestiniog gyda Maentwrog, o 1576 bu’n archddiacon Meirionnydd, ac yn 1602 daeth yn ganon yn Llanelwy.[[cite:pt-prys-dwb,g27-venn-prys]]",
        "## Bardd o’r hen ysgol",
        "Ysgrifennodd Prys lawer o farddoniaeth yn y mesurau caeth ei hun. Ei ymryson enwocaf ar gân oedd yr un hir â’r bardd Wiliam Cynwal, dysg newydd y prifysgolion yn erbyn hen ddysg y beirdd.[[cite:pt-prys-dwb,g27-dwb-cynwal]]",
        "Ond i’r salmau dewisodd fesur symlach, addas i’w ganu, ac argraffwyd ei Salmau Cân eto lawer gwaith.[[cite:pt-prys-dwb]]",
        "!! maentwrog",
        "Bu farw yn 1623 a’i gladdu ym Maentwrog.[[cite:pt-prys-dwb,g27-venn-prys]]",
    ],
    refs=[PARRY, GUIDE, OXF_VERSE],
)

LONG["Y Beibl Bach"] = dict(
    top="worn",
    figs={
    'worn': fig('Still surviving... - geograph.org.uk - 406078.jpg', 'ceridwen', SA2, 'A well-worn Welsh family Bible', 'Beibl teuluol Cymraeg wedi’i hen ddefnyddio', 640, 480),
    },
    en=[
        "In 1630 a smaller Welsh Bible was printed, Y Beibl Bach, the little Bible. William Morgan’s great folio of 1588 had been made for the churches. The little Bible was the first Welsh Bible small enough to carry.[[cite:g27-dwb-myddelton,tu-1588-nlw,k6-heylyn-dwb]]",
        "|| Printed | 1630",
        "|| Paid for by | Rowland Heylyn and Thomas Myddelton",
        "## The men behind it",
        "The Bible was paid for by Rowland Heylyn, a London ironmonger of the old Powys family of Heylin of Pentreheylin, and by Sir Thomas Myddelton. It was bound with the Welsh Prayer Book and Edmwnd Prys’s psalms, so that one book held scripture, prayer and psalm together.[[cite:g39-dwb-heylyn,g27-dwb-myddelton]]",
        "Heylyn also helped to print John Davies’s great dictionary and a Welsh translation of The Practice of Piety.[[cite:g39-dwb-heylyn]]",
        "## Scripture at the hearth",
        "With the little Bible the scriptures could be carried out of the church and into the home. The Welsh Bible had given the language a recognised, standard written form.[[cite:g27-dwb-myddelton,g27-stdavids-bible]]",
        "!! trea-bible-1588",
    ],
    cy=[
        "Yn 1630 argraffwyd Beibl Cymraeg llai, Y Beibl Bach. Ar gyfer yr eglwysi y gwnaed ffolio mawr William Morgan yn 1588. Y Beibl Bach oedd y Beibl Cymraeg cyntaf digon bach i’w gario.[[cite:g27-dwb-myddelton,tu-1588-nlw,k6-heylyn-dwb]]",
        "|| Argraffwyd | 1630",
        "|| Talwyd gan | Rowland Heylyn a Thomas Myddelton",
        "## Y gwŷr y tu ôl iddo",
        "Talwyd am y Beibl gan Rowland Heylyn, haearnwerthwr yn Llundain o hen deulu Heylin o Bentreheylin ym Mhowys, a chan Syr Thomas Myddelton. Fe’i rhwymwyd gyda’r Llyfr Gweddi Cymraeg a salmau Edmwnd Prys, fel bod un llyfr yn dal ysgrythur, gweddi a salm ynghyd.[[cite:g39-dwb-heylyn,g27-dwb-myddelton]]",
        "Helpodd Heylyn hefyd i argraffu geiriadur mawr John Davies a chyfieithiad Cymraeg o The Practice of Piety.[[cite:g39-dwb-heylyn]]",
        "## Yr ysgrythur ar yr aelwyd",
        "Gyda’r Beibl Bach gellid cario’r ysgrythurau o’r eglwys i’r cartref. Roedd y Beibl Cymraeg wedi rhoi i’r iaith ffurf ysgrifenedig safonol, gydnabyddedig.[[cite:g27-dwb-myddelton,g27-stdavids-bible]]",
        "!! trea-bible-1588",
    ],
    refs=[BEIBL, GLANMOR],
)

LONG["John Davies’s dictionary"] = dict(
    top="davies",
    figs={
    'davies': fig("Statue of John Davies, Translators' Memorial, St Asaph 12.jpg", 'Llywelyn2000', SA4, 'John Davies of Mallwyd on the Translators’ Memorial at St Asaph', 'John Davies, Mallwyd, ar Gofeb y Cyfieithwyr yn Llanelwy', 2554, 4045),
    'mallwyd': fig('St Tydechos Church, Mallwyd (geograph 2406369).jpg', 'Bill Boaden', SA2, 'St Tydecho’s Church, Mallwyd, where Davies was rector for forty years', 'Eglwys Sant Tydecho, Mallwyd, lle bu Davies yn rheithor am ddeugain mlynedd', 3872, 2592),
    },
    en=[
        "In 1632 Dr John Davies of Mallwyd published his great dictionary, Welsh to Latin and Latin to Welsh, the Dictionarium Duplex. It crowned the work of one of the greatest of Welsh scholars.[[cite:pt-jdm-dwb,g27-gtj-rudimenta]]",
        "|| Published | 1632",
        "|| Author | John Davies, rector of Mallwyd",
        "|| Also wrote | A Welsh grammar in Latin, 1621",
        "## The weaver’s son",
        "John Davies was born in the parish of Llanferres in Denbighshire, the son of a man said to have been a weaver. He was rector of Mallwyd in Merioneth from about 1604 until his death, forty years on, and seldom left it.[[cite:pt-jdm-dwb]]",
        "!! mallwyd",
        "## A life for the language",
        "He is believed to have been the main editor of the revised Welsh Bible of 1620, and he worked on the Welsh Prayer Book of 1621. In 1621 he published a grammar of Welsh written in Latin, Antiquae linguae Britannicae, the ancient British tongue.[[cite:pt-jdm-dwb,g27-gtj-rudimenta,k6-parry-dwb]]",
        "His dictionary of 1632 crowned it all: its Welsh–Latin part was his own work, begun in 1593. He died on 15 May 1644 and lies at Mallwyd.[[cite:pt-jdm-dwb]]",
    ],
    cy=[
        "Yn 1632 cyhoeddodd Dr John Davies, Mallwyd, ei eiriadur mawr, Cymraeg–Lladin a Lladin–Cymraeg, y Dictionarium Duplex. Coronodd waith un o ysgolheigion mwyaf Cymru.[[cite:pt-jdm-dwb,g27-gtj-rudimenta]]",
        "|| Cyhoeddwyd | 1632",
        "|| Awdur | John Davies, rheithor Mallwyd",
        "|| Ysgrifennodd hefyd | Ramadeg Cymraeg mewn Lladin, 1621",
        "## Mab y gwehydd",
        "Ganed John Davies ym mhlwyf Llanferres yn Sir Ddinbych, yn fab i ŵr y dywedir ei fod yn wehydd. Bu’n rheithor Mallwyd ym Meirionnydd o tua 1604 hyd ei farw, ddeugain mlynedd yn ddiweddarach, a phrin y gadawai’r lle.[[cite:pt-jdm-dwb]]",
        "!! mallwyd",
        "## Bywyd i’r iaith",
        "Credir mai ef oedd prif olygydd Beibl Cymraeg diwygiedig 1620, a bu’n gweithio ar Lyfr Gweddi Cymraeg 1621. Yn 1621 cyhoeddodd ramadeg o’r Gymraeg wedi’i ysgrifennu mewn Lladin, Antiquae linguae Britannicae, yr hen iaith Frythoneg.[[cite:pt-jdm-dwb,g27-gtj-rudimenta,k6-parry-dwb]]",
        "Coronodd ei eiriadur yn 1632 y cyfan: ei waith ei hun oedd y rhan Gymraeg–Lladin, a ddechreuwyd yn 1593. Bu farw ar 15 Mai 1644 ac mae’n gorwedd ym Mallwyd.[[cite:pt-jdm-dwb]]",
    ],
    refs=[PARRY, GUIDE, BEIBL],
)


LONG["The first chapel at Llanfaches"] = dict(
    top="church",
    figs={
    'church': fig('Llanvaches church.jpg', 'Colin Bates', SA2, 'St Dubritius’ Church, Llanfaches, where William Wroth was rector', 'Eglwys Sant Dyfrig, Llanfaches, lle bu William Wroth yn rheithor', 640, 481),
    'tablet': fig('Tablet on the east side of Tabernacle United Reformed Church, Llanvaches - geograph.org.uk - 7037489.jpg', 'Jaggery', SA2, 'The tablet on Tabernacle chapel at Llanfaches', 'Y llechen ar gapel y Tabernacl yn Llanfaches', 1023, 1024),
    },
    en=[
        "In November 1639 the Puritan preacher Henry Jessey came from London to Llanfaches in Monmouthshire and formed the followers of William Wroth into a church, the first Independent church in Wales.[[cite:pt-wroth-dwb,lp-llanfaches-coflein]]",
        "|| Founded | November 1639",
        "|| Founder | William Wroth",
        "|| Helped by | Henry Jessey",
        "## William Wroth",
        "Wroth had been rector of Llanfaches since 1611 or 1617. Called before the Court of High Commission in 1635, he submitted in 1638 and most likely gave up the rectory that year, calling himself only “Preacher of God’s Word”, but he went on gathering a congregation of his own.[[cite:pt-wroth-dwb]]",
        "Jessey formed them into a church “in the New England Way”. Its members met in houses and barns, it was nicknamed the Jerusalem of Wales, and within two years it had branches at Mynydd Islwyn, Cardiff and Swansea.[[cite:pt-wroth-dwb,lp-llanfaches-coflein]]",
        "!! tablet",
        "## The seed of the chapels",
        "Among those drawn to Llanfaches was the young Morgan Llwyd, whose faith had been woken by Cradock’s preaching at Wrexham and who followed him there.[[cite:pt-mllwyd-dwb]]",
        "Walter Cradock followed Wroth as its minister in 1642. Tabernacle chapel stands at Llanfaches today, remodelled in 1924 when the William Wroth memorial hall was added, and its south wall is said to hold pieces of the first chapel.[[cite:lp-llanfaches-coflein]]",
    ],
    cy=[
        "Ym mis Tachwedd 1639 daeth y pregethwr Piwritanaidd Henry Jessey o Lundain i Lanfaches yn Sir Fynwy a ffurfio dilynwyr William Wroth yn eglwys, yr eglwys Annibynnol gyntaf yng Nghymru.[[cite:pt-wroth-dwb,lp-llanfaches-coflein]]",
        "|| Sefydlwyd | Tachwedd 1639",
        "|| Sylfaenydd | William Wroth",
        "|| Gyda help | Henry Jessey",
        "## William Wroth",
        "Bu Wroth yn rheithor Llanfaches er 1611 neu 1617. Wedi’i alw gerbron Llys yr Uchel Gomisiwn yn 1635, ymostyngodd yn 1638 a rhoi’r gorau i’r rheithoriaeth y flwyddyn honno yn ôl pob tebyg, gan alw ei hun yn ddim ond “Preacher of God’s Word”, ond daliodd ati i gasglu cynulleidfa ei hun.[[cite:pt-wroth-dwb]]",
        "Ffurfiodd Jessey hwy’n eglwys “in the New England Way”. Cyfarfu’r aelodau mewn tai ac ysguboriau, cafodd y llysenw Jerwsalem Cymru, ac o fewn dwy flynedd roedd ganddi ganghennau ym Mynydd Islwyn, Caerdydd ac Abertawe.[[cite:pt-wroth-dwb,lp-llanfaches-coflein]]",
        "!! tablet",
        "## Hedyn y capeli",
        "Ymhlith y rhai a ddenwyd i Lanfaches roedd y Morgan Llwyd ifanc, y deffrowyd ei ffydd gan bregethu Cradock yn Wrecsam ac a’i dilynodd yno.[[cite:pt-mllwyd-dwb]]",
        "Dilynodd Walter Cradock Wroth yn weinidog yn 1642. Saif capel y Tabernacl yn Llanfaches heddiw, wedi’i ail-lunio yn 1924 pan ychwanegwyd neuadd goffa William Wroth, a dywedir bod darnau o’r capel cyntaf yn ei wal ddeheuol.[[cite:lp-llanfaches-coflein]]",
    ],
    refs=[GHJ_FOUND, GLANMOR, JOHN_DAVIES],
)

LONG["Battle of St Fagans"] = dict(
    top="site",
    figs={
    'site': fig('Site of Battle of St.Fagans - geograph.org.uk - 4833514.jpg', 'Alan Hughes', SA2, 'The fields near St Fagans where the battle was fought', 'Y caeau ger Sain Ffagan lle bu’r frwydr', 5472, 3648),
    'laugharne': fig('Portrait of Coll. Langhorne (4673350) (cropped).jpg', 'Samuel Harding', PD, 'Rowland Laugharne, who led the army of the rising', 'Rowland Laugharne, a arweiniodd fyddin y gwrthryfel', 561, 723),
    },
    en=[
        "On 8 May 1648, in the fields near St Fagans outside Cardiff, the army of a rising in south Wales met the troops of Parliament under Colonel Thomas Horton. The rising was broken.[[cite:g27-bcw-1648,g27-huk-stfagans]]",
        "|| Date | 8 May 1648",
        "|| Rising led by | Rowland Laugharne, John Poyer and Rice Powell",
        "|| Parliament’s commander | Colonel Thomas Horton",
        "## Soldiers without pay",
        "The rising began among Parliament’s own soldiers in south Wales, who were ordered to disband without the pay owed to them, and it grew when officers and gentry of Pembrokeshire joined them. Its leaders, Rowland Laugharne, John Poyer and Rice Powell, had been commanders for Parliament, but now turned against it.[[cite:g27-bcw-1648,g27-huk-stfagans]]",
        "!! laugharne",
        "## The battle",
        "Laugharne’s army was far the larger, some 7,500 foot and 500 horse. Horton had about 3,000 men, about half of them horse and dragoons. Yet Parliament won: within two hours the rising was routed, with 300 killed and more than 3,000 taken.[[cite:g27-bcw-1648,g27-huk-stfagans]]",
        "## After the battle",
        "Laugharne fell back to join Poyer at Pembroke, and Horton besieged Powell in Tenby. Cromwell himself came to besiege Pembroke. It held out until 11 July, and only then could Cromwell hurry north against the Scots.[[cite:g27-bcw-1648]]",
    ],
    cy=[
        "Ar 8 Mai 1648, yn y caeau ger Sain Ffagan y tu allan i Gaerdydd, cyfarfu byddin gwrthryfel yn ne Cymru â milwyr y Senedd dan y Cyrnol Thomas Horton. Drylliwyd y gwrthryfel.[[cite:g27-bcw-1648,g27-huk-stfagans]]",
        "|| Dyddiad | 8 Mai 1648",
        "|| Arweinwyr y gwrthryfel | Rowland Laugharne, John Poyer a Rice Powell",
        "|| Cadlywydd y Senedd | Y Cyrnol Thomas Horton",
        "## Milwyr heb eu cyflog",
        "Dechreuodd y gwrthryfel ymhlith milwyr y Senedd ei hun yn ne Cymru, a orchmynnwyd i chwalu heb y cyflog oedd yn ddyledus iddynt, a thyfodd pan ymunodd swyddogion a boneddigion Sir Benfro â hwy. Bu ei arweinwyr, Rowland Laugharne, John Poyer a Rice Powell, yn gadlywyddion dros y Senedd, ond yn awr troesant yn ei herbyn.[[cite:g27-bcw-1648,g27-huk-stfagans]]",
        "!! laugharne",
        "## Y frwydr",
        "Roedd byddin Laugharne yn llawer mwy, tua 7,500 o wŷr traed a 500 o wŷr meirch. Roedd gan Horton tua 3,000 o wŷr, tua’u hanner yn wŷr meirch a dragwniaid. Ond y Senedd a orfu: o fewn dwy awr chwalwyd y gwrthryfel, a lladdwyd 300 a daliwyd mwy na 3,000.[[cite:g27-bcw-1648,g27-huk-stfagans]]",
        "## Wedi’r frwydr",
        "Ciliodd Laugharne i ymuno â Poyer ym Mhenfro, a gwarchaeodd Horton ar Powell yn Ninbych-y-pysgod. Daeth Cromwell ei hun i warchae ar Benfro. Daliodd y castell hyd 11 Gorffennaf, a dim ond wedyn y gallai Cromwell frysio tua’r gogledd yn erbyn yr Albanwyr.[[cite:g27-bcw-1648]]",
    ],
    refs=[GAUNT, GHJ_FOUND, JOHN_DAVIES],
)

LONG["Silex Scintillans"] = dict(
    top="title",
    figs={
    'title': fig('Vaughan Silex Scintillans.jpg', 'Henry Vaughan', PD, 'The title page of Silex Scintillans', 'Wynebddalen Silex Scintillans', 1059, 1884),
    'grave': fig('Gravestone of Henry Vaughan, Llansantffraed - geograph.org.uk - 7170999.jpg', 'Derek Harper', SA2, 'Henry Vaughan’s grave at Llansantffraed, by the Usk', 'Bedd Henry Vaughan yn Llansantffraed, ger afon Wysg', 3199, 2454),
    },
    en=[
        "In 1650 Henry Vaughan of the Usk valley published Silex Scintillans, one of his chief works. It came about the time he turned to a religious life.[[cite:pt-vaughan-dwb]]",
        "|| Published | 1650",
        "|| Poet | Henry Vaughan (1621–1695)",
        "|| Home | Newton by Usk, Llansantffraed",
        "## Of the Usk valley",
        "Henry Vaughan was born in 1621 at Newton, Trenewydd, in the parish of Llansantffraed in Brecknockshire, of the Vaughans of Tretower Court. His twin brother Thomas was an alchemist and poet. Henry loved the quiet valley of the Usk where he was born, and his poetry shows it.[[cite:pt-vaughan-dwb]]",
        "He was bilingual, and there are traces of Welsh in his poetry. His twin Thomas counted himself a Welshman and said Welsh was his native tongue.[[cite:pt-vaughan-dwb]]",
        "## Poems of light",
        "About 1650, under the influence of George Herbert, Vaughan turned to a religious life and to devotional reading. One of his poems begins:[[cite:pt-vaughan-dwb]]",
        "> I saw Eternity the other night | Henry Vaughan, The World",
        "## A doctor in the valley",
        "Vaughan worked as a physician in his home country. He died on 23 April 1695 and was buried at Llansantffraed.[[cite:pt-vaughan-dwb]]",
        "!! grave",
    ],
    cy=[
        "Yn 1650 cyhoeddodd Henry Vaughan o ddyffryn Wysg Silex Scintillans, un o’i brif weithiau. Daeth tua’r adeg y trodd at fywyd crefyddol.[[cite:pt-vaughan-dwb]]",
        "|| Cyhoeddwyd | 1650",
        "|| Bardd | Henry Vaughan (1621–1695)",
        "|| Cartref | Newton ar Wysg, Llansantffraed",
        "## O ddyffryn Wysg",
        "Ganed Henry Vaughan yn 1621 yn Nhrenewydd (Newton), ym mhlwyf Llansantffraed ym Mrycheiniog, o deulu Vaughaniaid Tretŵr. Alcemydd a bardd oedd ei efaill Thomas. Carai Henry ddyffryn tawel Wysg lle’i ganed, ac mae ei farddoniaeth yn dangos hynny.[[cite:pt-vaughan-dwb]]",
        "Roedd yn ddwyieithog, ac mae olion y Gymraeg yn ei farddoniaeth. Ystyriai ei efaill Thomas ei hun yn Gymro, a dywedai mai’r Gymraeg oedd ei famiaith.[[cite:pt-vaughan-dwb]]",
        "## Cerddi goleuni",
        "Tua 1650, dan ddylanwad George Herbert, trodd Vaughan at fywyd crefyddol ac at ddarllen llyfrau defosiynol. Mae un o’i gerddi’n dechrau:[[cite:pt-vaughan-dwb]]",
        "> I saw Eternity the other night | Henry Vaughan, The World",
        "## Meddyg yn y dyffryn",
        "Bu Vaughan yn feddyg yn ei fro ei hun. Bu farw ar 23 Ebrill 1695 a’i gladdu yn Llansantffraed.[[cite:pt-vaughan-dwb]]",
        "!! grave",
    ],
    refs=[VAUGHAN_POEMS, JOHNSTON, PARRY],
)

LONG["The Book of the Three Birds"] = dict(
    top="title",
    figs={
    'title': fig('Llyfr y Tri Aderyn.jpg', 'Photograph by Anatiomaros', SA4, 'The title page of Llyfr y Tri Aderyn, from the fourth edition, Wrexham, 1778', 'Wynebddalen Llyfr y Tri Aderyn, o’r pedwerydd argraffiad, Wrecsam, 1778', 612, 960),
    'memorial': fig('Cofeb Morgan Llwyd, 1619-1659.jpg', 'GeraintTudur2', SA3, 'The memorial to Morgan Llwyd', 'Y gofeb i Morgan Llwyd', 4000, 6000),
    },
    en=[
        "Among the books in Welsh and English of Morgan Llwyd of Wrexham is the famous classic Llyfr y Tri Aderyn, the Book of the Three Birds.[[cite:pt-mllwyd-dwb]]",
        "|| Collected works | University of Wales, 1899 and 1908",
        "|| Author | Morgan Llwyd of Maentwrog and Wrexham",
        "|| Died | June 1659, Wrexham",
        "## Prose and verse",
        "Llwyd wrote much poetry too, putting many of the Psalms and parts of the Song of Songs into metre, and he translated some of the works of the German mystic Jacob Boehme.[[cite:pt-mllwyd-dwb]]",
        "## Morgan Llwyd",
        "Llwyd was born in 1619 at Cynfal in the parish of Maentwrog. At school in Wrexham the ministry of Walter Cradock woke his faith, and he followed Cradock to Llanfaches. He served with Parliament’s forces in the Civil Wars, settled at Wrexham in 1647, and in 1656 was approved as its minister.[[cite:pt-mllwyd-dwb]]",
        "!! memorial",
        "## A master of Welsh prose",
        "His work lasted. The University of Wales published his writings in two volumes, in 1899 and 1908, and in 1963 John Gwilym Jones’s play Hanes Rhyw Gymro brought him to the stage of the National Eisteddfod at Llandudno, with Ryan Davies as Morgan Llwyd.[[cite:pt-mllwyd-dwb,g27-pcw-hanes]]",
        "Llwyd died in June 1659 and lies in the Dissenters’ burial ground at Rhos-ddu, Wrexham, where a memorial to him was unveiled in 1912.[[cite:pt-mllwyd-dwb]]",
    ],
    cy=[
        "Ymhlith llyfrau Cymraeg a Saesneg Morgan Llwyd o Wrecsam mae’r clasur enwog Llyfr y Tri Aderyn.[[cite:pt-mllwyd-dwb]]",
        "|| Gweithiau | Prifysgol Cymru, 1899 a 1908",
        "|| Awdur | Morgan Llwyd o Faentwrog a Wrecsam",
        "|| Bu farw | Mehefin 1659, Wrecsam",
        "## Rhyddiaith a cherdd",
        "Ysgrifennodd Llwyd lawer o farddoniaeth hefyd, gan droi llawer o’r Salmau a rhannau o Ganiad Solomon ar fydr, a chyfieithodd rai o weithiau’r cyfrinydd Almaenig Jacob Boehme.[[cite:pt-mllwyd-dwb]]",
        "## Morgan Llwyd",
        "Ganed Llwyd yn 1619 yng Nghynfal ym mhlwyf Maentwrog. Yn yr ysgol yn Wrecsam deffrôdd gweinidogaeth Walter Cradock ei ffydd, a dilynodd Cradock i Lanfaches. Gwasanaethodd gyda lluoedd y Senedd yn y Rhyfeloedd Cartref, ymsefydlodd yn Wrecsam yn 1647, ac yn 1656 fe’i cymeradwywyd yn weinidog yno.[[cite:pt-mllwyd-dwb]]",
        "!! memorial",
        "## Meistr ar ryddiaith Gymraeg",
        "Parhaodd ei waith. Cyhoeddodd Prifysgol Cymru ei weithiau mewn dwy gyfrol, yn 1899 a 1908, ac yn 1963 daeth drama John Gwilym Jones, Hanes Rhyw Gymro, ag ef i lwyfan yr Eisteddfod Genedlaethol yn Llandudno, gyda Ryan Davies yn Morgan Llwyd.[[cite:pt-mllwyd-dwb,g27-pcw-hanes]]",
        "Bu farw Llwyd ym Mehefin 1659 ac mae’n gorwedd ym mynwent yr Anghydffurfwyr yn Rhos-ddu, Wrecsam, lle dadorchuddiwyd cofeb iddo yn 1912.[[cite:pt-mllwyd-dwb]]",
    ],
    refs=[WYNN_LLWYD, PARRY, GHJ_FOUND],
)

LONG["Henry Morgan at Panama"] = dict(
    top="morgan",
    figs={
    'morgan': fig('Morgan,Henry.jpg', 'From Exquemelin, Piratas de la America, 1681', PD, 'Henry Morgan, from Exquemelin’s book of the buccaneers', 'Harri Morgan, o lyfr Exquemelin am y bycaniriaid', 597, 760),
    'battle': fig('Panama 1671 Morgan.jpg', 'Dutch School, eighteenth century', PD, 'The battle before Panama in 1671, in an eighteenth-century Dutch painting', 'Y frwydr o flaen Panama yn 1671, mewn paentiad Iseldiraidd o’r ddeunawfed ganrif', 896, 588),
    'ruins': fig('Ruins of Panama Viejo - Original Settlement Sacked by Henry Morgan in 1671.jpg', 'Adam Jones', SA2, 'The ruins of Panamá Viejo, the old city Morgan took', 'Adfeilion Panamá Viejo, yr hen ddinas a gymerodd Morgan', 3648, 2736),
    },
    en=[
        "In 1671 Henry Morgan of Monmouthshire marched his men across the isthmus of Panama from the Caribbean and took the Spanish city of that name. It was the greatest exploit of his life.[[cite:pt-hmorgan-dwb,g27-gleaner-morgan]]",
        "|| Taken | 1671",
        "|| Force | 36 ships and about 2,000 men",
        "|| Later | Sir Henry Morgan, deputy governor of Jamaica",
        "## Harri Morgan",
        "Morgan was born about 1635, of an old Welsh family of Monmouthshire. In 1655, when he was about twenty, he went out to Barbados, and from there to Jamaica to seek new fortunes. The governor of Jamaica, Sir Thomas Modyford, gave him commissions as a privateer.[[cite:pt-hmorgan-dwb,g27-gleaner-morgan]]",
        "## Across the isthmus",
        "Some two thousand buccaneers on thirty-six ships joined him for Panama. From the Caribbean shore he led them for sixteen hard days through jungle that could scarcely be passed.[[cite:g27-gleaner-morgan]]",
        "!! battle",
        "The Spanish were ready for him, with six hundred horsemen and a stampede of two thousand bulls. But Morgan’s men held their ground, the Spanish were forced back, and the city was his.[[cite:g27-gleaner-morgan]]",
        "!! ruins",
        "## Sir Henry",
        "The raid embarrassed the government in London, and Morgan was taken to England as a prisoner. But he soon won the favour of King Charles II, and on 23 January 1674 he was made deputy governor of Jamaica, and seems to have been knighted at the same time.[[cite:pt-hmorgan-dwb]]",
        "He died in Jamaica on 25 August 1688 and was buried at Port Royal the next day.[[cite:pt-hmorgan-dwb,g27-gleaner-morgan]]",
    ],
    cy=[
        "Yn 1671 arweiniodd Harri Morgan o Sir Fynwy ei wŷr ar draws isthmws Panama o’r Caribî a chymryd y ddinas Sbaenaidd o’r un enw. Dyna gamp fwyaf ei fywyd.[[cite:pt-hmorgan-dwb,g27-gleaner-morgan]]",
        "|| Cymerwyd | 1671",
        "|| Llu | 36 o longau a thua 2,000 o wŷr",
        "|| Yn ddiweddarach | Syr Harri Morgan, dirprwy lywodraethwr Jamaica",
        "## Harri Morgan",
        "Ganed Morgan tua 1635, o hen deulu Cymreig yn Sir Fynwy. Yn 1655, ac yntau tua ugain oed, aeth i Barbados, ac oddi yno i Jamaica i geisio’i ffortiwn. Rhoddodd llywodraethwr Jamaica, Syr Thomas Modyford, gomisiynau iddo fel herwlongwr.[[cite:pt-hmorgan-dwb,g27-gleaner-morgan]]",
        "## Ar draws yr isthmws",
        "Ymunodd tua dwy fil o fycaniriaid ar dri deg chwech o longau ag ef i fynd am Panama. O lan y Caribî arweiniodd hwy am un diwrnod ar bymtheg caled drwy jyngl prin y gellid ei thramwyo.[[cite:g27-gleaner-morgan]]",
        "!! battle",
        "Roedd y Sbaenwyr yn barod amdano, gyda chwe chant o wŷr meirch a rhuthr o ddwy fil o deirw. Ond safodd gwŷr Morgan eu tir, gyrrwyd y Sbaenwyr yn ôl, a’i eiddo ef oedd y ddinas.[[cite:g27-gleaner-morgan]]",
        "!! ruins",
        "## Syr Harri",
        "Codai’r cyrch gywilydd ar y llywodraeth yn Llundain, a dygwyd Morgan i Loegr yn garcharor. Ond buan yr enillodd ffafr y Brenin Siarl II, ac ar 23 Ionawr 1674 fe’i gwnaed yn ddirprwy lywodraethwr Jamaica, ac mae’n debyg iddo gael ei urddo’n farchog yr un pryd.[[cite:pt-hmorgan-dwb]]",
        "Bu farw yn Jamaica ar 25 Awst 1688 a’i gladdu yn Port Royal drannoeth.[[cite:pt-hmorgan-dwb,g27-gleaner-morgan]]",
    ],
    refs=[POPE, ENCYC, DWB],
)

LONG["Canwyll y Cymry"] = dict(
    top="neuadd",
    figs={
    'neuadd': fig('Y Neuadd, Llanymddyfri, Gynt Annedd y Parch. Rhys Prichard, 1644 (1133348).jpg', 'W. Rees, printed by C. Hullmandel', CC0, 'Y Neuadd, Llandovery, once the home of Rhys Prichard, in a print of 1833', 'Y Neuadd, Llanymddyfri, cartref Rhys Prichard gynt, mewn print o 1833', 1000, 616),
    'book': fig('Canwyll y Cymry 1807.png', 'Llywelyn2000', SA4, 'Canwyll y Cymry, in an edition of 1807', 'Canwyll y Cymry, mewn argraffiad o 1807', 474, 805),
    'dingat': fig("St Dingat's Church, Llandovery - geograph.org.uk - 3158337.jpg", 'Jaggery', SA2, 'St Dingat’s Church, Llandovery', 'Eglwys Sant Dingad, Llanymddyfri', 640, 435),
    },
    en=[
        "In 1681 Stephen Hughes published the first complete edition of the verses of Rhys Prichard, the old vicar of Llandovery, and gave it the title Canwyll y Cymry, usually put into English as The Welshman’s Candle.[[cite:tu-prichard-dwb,g27-gtj-candle]]",
        "|| Published | 1681, the first complete edition",
        "|| Poet | Rhys Prichard, Yr Hen Ficer",
        "|| Editor | Stephen Hughes",
        "## Yr Hen Ficer",
        "Rhys Prichard was born about 1579, most probably at Llandovery. He was given the living of Llandovery in 1602, and in 1626 he was made chancellor of St Davids. He died about December 1644. He is known as Yr Hen Ficer, the Old Vicar.[[cite:tu-prichard-dwb]]",
        "!! dingat",
        "## The candle lit",
        "Stephen Hughes printed the vicar’s religious verses part by part, in 1659 and again in 1672, before bringing them all together in 1681. Canwyll y Cymry became as important to the people of Wales as Taith y Pererin.[[cite:tu-prichard-dwb,g27-gtj-candle]]",
        "!! book",
    ],
    cy=[
        "Yn 1681 cyhoeddodd Stephen Hughes yr argraffiad cyflawn cyntaf o benillion Rhys Prichard, hen ficer Llanymddyfri, a rhoi iddo’r teitl Canwyll y Cymry.[[cite:tu-prichard-dwb,g27-gtj-candle]]",
        "|| Cyhoeddwyd | 1681, yr argraffiad cyflawn cyntaf",
        "|| Bardd | Rhys Prichard, yr Hen Ficer",
        "|| Golygydd | Stephen Hughes",
        "## Yr Hen Ficer",
        "Ganed Rhys Prichard tua 1579, yn Llanymddyfri yn ôl pob tebyg. Cafodd fywoliaeth Llanymddyfri yn 1602, ac yn 1626 fe’i gwnaed yn ganghellor Tyddewi. Bu farw tua Rhagfyr 1644. Fe’i hadwaenir fel yr Hen Ficer.[[cite:tu-prichard-dwb]]",
        "!! dingat",
        "## Cynnau’r gannwyll",
        "Argraffodd Stephen Hughes benillion crefyddol y ficer fesul rhan, yn 1659 ac eto yn 1672, cyn eu dwyn ynghyd yn 1681. Daeth Canwyll y Cymry mor bwysig i bobl Cymru â Thaith y Pererin.[[cite:tu-prichard-dwb,g27-gtj-candle]]",
        "!! book",
    ],
    refs=[PARRY, GHJ_FOUND, DWB],
)

LONG["The Welsh Tract"] = dict(
    top="holme",
    figs={
    'holme': fig('A mapp of ye improved part of Pensilvania in America, divided into countyes townships and lotts - cropped, curves.jpg', 'Thomas Holme', PD, 'Thomas Holme’s map of Pennsylvania, with the lands of the Welsh settlers', 'Map Thomas Holme o Bennsylvania, gyda thiroedd y gwladfawyr Cymreig', 6466, 4806),
    'merion': fig('Merion Friends Meeting House, 615 Montgomery Avenue (changed from Montgomery Avenue & Meetinghouse Lane), Merion Station (Montgomery County, Pennsylvania).jpg', 'Historic American Buildings Survey', PD, 'Merion Friends Meeting House, built by the Welsh Quakers', 'Tŷ Cwrdd y Crynwyr yn Merion, a godwyd gan y Crynwyr Cymreig', 4699, 3237),
    'radnor': fig('St.David’s (Radnor) 2009.jpg', 'Piledhigheranddeeper', SA3, 'St David’s Church, Radnor, Pennsylvania', 'Eglwys Dewi Sant, Radnor, Pennsylvania', 3472, 2604),
    },
    en=[
        "Late in 1681 Welsh Quakers met William Penn, most likely in London, to secure land in his new colony of Pennsylvania, about 40,000 acres, where they could worship freely and be governed by people of their own faith and language.[[cite:g27-glenn-merion]]",
        "|| Penn’s warrant | 1684",
        "|| Land | About 40,000 acres",
        "|| Names they left | Merion, Haverford, Radnor, Uwchland",
        "## A Welsh barony in America",
        "The Welsh hoped for a barony of their own. In 1684 Penn ordered that their lands, about forty thousand acres, be laid out together as one barony west of the Schuylkill river, for he was minded to favour them with “any reasonable Conveniency and priviledge”.[[cite:g27-glenn-merion]]",
        "!! merion",
        "## Names on the land",
        "And the Welsh left their names on the land. Their first townships were Merion, Haverford and Radnor, the settlers of Merion coming chiefly from around Bala, and the three were still known as the Great Welsh Tract at the time of the American Revolution. The Friends’ meeting house the Welsh began at Merion about 1695 is still in use.[[cite:g27-glenn-merion,g27-nhl-merion]]",
        "!! radnor",
    ],
    cy=[
        "Yn hwyr yn 1681 cyfarfu Crynwyr o Gymru â William Penn, yn Llundain yn ôl pob tebyg, i sicrhau tir yn ei drefedigaeth newydd, Pennsylvania, tua 40,000 erw, lle caent addoli’n rhydd a chael eu llywodraethu gan bobl o’u ffydd a’u hiaith eu hunain.[[cite:g27-glenn-merion]]",
        "|| Gwarant Penn | 1684",
        "|| Tir | Tua 40,000 erw",
        "|| Enwau a adawsant | Merion, Haverford, Radnor, Uwchland",
        "## Barwniaeth Gymreig yn America",
        "Gobeithiai’r Cymry am farwniaeth eu hunain. Yn 1684 gorchmynnodd Penn osod eu tiroedd, tua deugain mil o erwau, ynghyd yn un farwniaeth i’r gorllewin o afon Schuylkill, gan ei fod am roi iddynt “any reasonable Conveniency and priviledge”.[[cite:g27-glenn-merion]]",
        "!! merion",
        "## Enwau ar y tir",
        "A gadawodd y Cymry eu henwau ar y tir. Eu trefgorddau cyntaf oedd Merion, Haverford a Radnor, gydag ymsefydlwyr Merion yn dod yn bennaf o gyffiniau’r Bala, a pharhawyd i alw’r tair yn Great Welsh Tract adeg Chwyldro America. Mae tŷ cwrdd y Cyfeillion a ddechreuodd y Cymry yn Merion tua 1695 yn dal i gael ei ddefnyddio.[[cite:g27-glenn-merion,g27-nhl-merion]]",
        "!! radnor",
    ],
    refs=[BROWNING, GHJ_FOUND, ENCYC],
)

