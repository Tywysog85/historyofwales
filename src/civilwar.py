# The Civil War in Wales, 1642–1660: four long reads (story-civil-war.html, the way in; story-kingdom-divided.html;
# story-war-in-the-valleys.html; story-second-war.html; Welsh addresses in CY_NAMES in src/routes.py), their pictures,
# sources and reading lists, six new person pages (Rowland Laugharne, John Poyer, Sir John Owen, the Marquess of
# Worcester, Archbishop John Williams, the Earl of Carbery), one new place (Golden Grove) and four new timeline events
# (the Council at Ludlow falls silent 1641–2, Poyer shot 1649, the Propagation Act 1650, the Act of Uniformity 1662).
# Fuller pages: person_long_tudor_f.py, place_long_tudor_c.py, event_long_tudor_c.py.
# Ifan's drafts (written with another AI tool) of 19 November 2026: a blueprint, a hub, three long reads, a visiting
# guide and cards. The eight Civil War battle pages, Llanfaches, Morgan Llwyd, Henry Vaughan, William Wroth and John ap
# John already had pages; they are linked, not repeated.
#
# How the draft was fitted to the site:
#  - The draft's hub at /en/topics/civil-war became the long read "The Civil War in Wales, 1642–1660" (topic guides are
#    gathered automatically in src/ref_topics.py; the War topic links the four reads). The visiting guide is its
#    section "Where to see it today", so it is not a thin page of its own. The trail waits for the Monday trails, as
#    the number of trails must stay a multiple of six (src/trails.py). Colby Moor, Y Dalar Hir and Denbigh already
#    have battle and town pages, so they did not get place cards. The "clubmen rise" and "Wales chooses the king"
#    cards were not made: the sources are too thin for a page of their own; both are told in the long reads.
#  - Welsh addresses follow the site: /cy/erthyglau/y-rhyfel-cartref, teyrnas-ranedig ("Teyrnas yn rhannu" is not good
#    Welsh), y-rhyfel-yn-y-cymoedd, yr-ail-ryfel. The Act is "Y Ddeddf Taenu’r Efengyl" (not "Deddf Lledaenu"), the
#    Ejection is told in plain words, not as "Yr Alltudiad Mawr".
#
# Checked against the sources, 19 November 2026, and corrected where the record differs (Ifan was told each one):
#  - The Council in the Marches was not "abolished in 1641": its powers were struck down in 1641 and by mid-1642 it was
#    "brought to its knees", but it was never formally abolished (Lloyd Bowen, English Historical Review, 2007). It sat
#    again from 1660 and was abolished in 1689. The event is "The Council at Ludlow falls silent", 1641–1642.
#  - Rice Powell did not "hold Tenby for the king" in 1642: he came from Ireland to fight for Parliament in 1642 and
#    became governor of Tenby in April 1646; he declared for the king with Poyer on 10 April 1648 (DWB).
#  - Morgan Llwyd and Vavasor Powell were "approvers" under the 1650 Act, not commissioners (DWB; the Act).
#  - The Act's "six parts of the tithes" and the "petition of more than a thousand hands" could not be found in a
#    source and are left out; so are Carbery's "£4,500 fine", Sir John Owen's part in "Booth's rising" and his
#    "Vice-Admiral of North Wales", "the king rode from Abergavenny", the "Tudor panelling from a cow shed" (it is in
#    Cadw's guide, but belongs to the Raglan battle page) and "Welsh regiments at Marston Moor".
#  - The Earl of Carbery was born about 1606, not about 1600 (DWB, Vaughan of Golden Grove). Laugharne died in 1676 or
#    so (DWB: "died 1676?"), not 1675. Harlech's surrender is given as 1647, as Cadw has it (the draft's "16 March"
#    could not be confirmed). The Marquess of Worcester was born about 1577 and died a prisoner about 18 December 1646.
#  - The draft's "Prince of Wales" in 1648 is "the king’s son, Prince Charles", as the DWB has it.
#  - "Did I do well?" (Poyer and the child) is hearsay and left out; the lots are told as the DWB tells them, with the
#    "Life given by God" papers given as the story told since.
#  - Tone (EDITORIAL.md): "died in poverty", "never a natural soldier", "changed sides", "the war was savage" and the
#    "no romance" rule are not used. The cost of the war to ordinary people is told plainly; every figure of Welsh
#    history is told by what he did. Sir John Owen's monument at Penmorfa is from about 1700 (Friends of Friendless
#    Churches).
#  - Army sizes are the battle pages' own (Montgomery 7,000–8,000; St Fagans about 11,000; Laugharne 500 horse and
#    7,500 foot; Horton about 3,000), with their sources.
#  - Not used: the draft's launch plan, newsletter, social posts, hreflang and translator notes (the site does these its
#    own way), and its "debate" table (the long reads tell what happened).
# Sources: biography.wales, british-history.ac.uk and historyofparliamentonline.org cannot be opened from the cloud;
# they were read through web search (EDITORIAL.md allows this). The b3i-*, bt4-*, g27-*, g80-* chips are the battle
# pages’ own, read when those pages were written.

from civilwar_en import HUB as _HEN, DIVIDED as _DEN, FIRST as _FEN, SECOND as _SEN
from civilwar_cy import HUB as _HCY, DIVIDED as _DCY, FIRST as _FCY, SECOND as _SCY
from refs import P as _O, B as _B, W as _W, JOHN_DAVIES

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_BY2 = ("CC BY 2.0", _C + "by/2.0")
_BY4 = ("CC BY 4.0", _C + "by/4.0")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# Pictures: Wikimedia Commons copies the site already has (src/photo_files.json), credits from src/commons_credits.json.
FIGS = {
    "raglan": _f("Raglan Castle, Monmouthshire 01.JPG", "Tyssil", _SA3,
                 "Raglan Castle, held for the king by the Marquess of Worcester through ten weeks of siege in 1646",
                 "Castell Rhaglan, a ddaliwyd dros y brenin gan Ardalydd Caerwrangon drwy ddeg wythnos o warchae yn 1646", 1280, 822),
    "pembroke": _f("Pembroke Castle and Main Street, Pembrokeshire, Wales.jpg", "JKMMX", _BY4,
                   "Pembroke Castle above the town, held for Parliament by John Poyer in the first war and against Cromwell in 1648",
                   "Castell Penfro uwchben y dref, a ddaliwyd dros y Senedd gan John Poyer yn y rhyfel cyntaf ac yn erbyn Cromwell yn 1648", 1280, 720),
    "pembroke-old": _f("Pembroke Castle (4702569).jpg", "William Daniell", _PD,
                       "Pembroke Castle, drawn by William Daniell in the early nineteenth century",
                       "Castell Penfro, a luniwyd gan William Daniell ar ddechrau’r bedwaredd ganrif ar bymtheg", 1200, 747),
    "llanfaches": _f("Tabernacle Chapel, Llanvaches.jpg", "Richard Waller", _SA4,
                     "The Tabernacle chapel at Llanfaches, where the first Nonconformist church in Wales was gathered in 1639",
                     "Capel y Tabernacl yn Llanfaches, lle casglwyd yr eglwys Anghydffurfiol gyntaf yng Nghymru yn 1639", 1280, 848),
    "harlech": _f("Harlech Castle, Merionethshire, Wales - 25-06-2017.jpg", "Cmao20", _SA4,
                  "Harlech Castle, the last stronghold to hold out for King Charles, in 1647",
                  "Castell Harlech, y cadarnle olaf i ddal dros y Brenin Siarl, yn 1647", 1280, 657),
    "conwy": _f("Conwy Castle (7989).jpg", "Nilfanion", _SA4,
                "Conwy Castle, held for the king by Sir John Owen of Clenennau until 9 November 1646",
                "Castell Conwy, a ddaliwyd dros y brenin gan Syr John Owen o Glenennau hyd 9 Tachwedd 1646", 1280, 850),
    "stfagans": _f("St Mary's Church, St Fagans.jpg", "Peter Broster", _BY2,
                   "St Mary’s church, St Fagans: sixty-five men of the parish fell in the battle of 1648",
                   "Eglwys y Santes Fair, Sain Ffagan: syrthiodd chwe deg a phump o wŷr y plwyf ym mrwydr 1648", 1280, 960),
    "ludlow": _f("Ludlow Castle at sunset.JPG", "John Chapman", _SA3,
                 "Ludlow Castle, the seat of the Council in the Marches, the court and government of Wales",
                 "Castell Llwydlo, sedd Cyngor y Gororau, llys a llywodraeth Cymru", 1280, 853),
}
TOPS = {
    "story-civil-war.html": ("raglan", "50% 50%"),
    "story-kingdom-divided.html": ("ludlow", "50% 50%"),
    "story-war-in-the-valleys.html": ("conwy", "50% 50%"),
    "story-second-war.html": ("pembroke-old", "50% 50%"),
}

_SAGA = [("story-civil-war.html", "The Civil War in Wales, 1642–1660", "Y Rhyfel Cartref yng Nghymru, 1642–1660"),
         ("story-kingdom-divided.html", "A kingdom divided: Wales and the coming of the Civil War", "Teyrnas ranedig: Cymru a dyfodiad y Rhyfel Cartref"),
         ("story-war-in-the-valleys.html", "The war in the valleys: Wales, 1642–1647", "Y rhyfel yn y cymoedd: Cymru, 1642–1647"),
         ("story-second-war.html", "The second war and the Puritan experiment, 1648–1662", "Yr ail ryfel a’r arbrawf Piwritanaidd, 1648–1662")]
_BATTLES = [("battle-montgomery.html", "Montgomery, 1644", "Trefaldwyn, 1644"),
            ("battle-colby-moor.html", "Colby Moor, 1645", "Rhos Colby, 1645"),
            ("battle-denbigh-green.html", "Denbigh Green, 1645", "Lawnt Dinbych, 1645"),
            ("battle-the-siege-of-raglan.html", "The siege of Raglan, 1646", "Gwarchae Rhaglan, 1646"),
            ("battle-harlech-the-last-castle.html", "Harlech, the last castle, 1647", "Harlech, y castell olaf, 1647"),
            ("battle-st-fagans.html", "St Fagans, 1648", "Sain Ffagan, 1648"),
            ("battle-the-siege-of-pembroke-1648.html", "The siege of Pembroke, 1648", "Gwarchae Penfro, 1648"),
            ("battle-y-dalar-hir.html", "Y Dalar Hir, 1648", "Y Dalar Hir, 1648"),
            ("battle-red-hill-beaumaris.html", "Red Hill, Beaumaris, 1648", "Red Hill, Biwmares, 1648")]
_PEOPLE = [("person-rowland-laugharne.html", "Rowland Laugharne", "Rowland Laugharne"),
           ("person-john-poyer.html", "John Poyer, mayor of Pembroke", "John Poyer, maer Penfro"),
           ("person-sir-john-owen.html", "Sir John Owen of Clenennau", "Syr John Owen o Glenennau"),
           ("person-henry-somerset-worcester.html", "Henry Somerset, Marquess of Worcester", "Henry Somerset, Ardalydd Caerwrangon"),
           ("person-john-williams-archbishop.html", "Archbishop John Williams", "Yr Archesgob John Williams"),
           ("person-richard-vaughan-carbery.html", "Richard Vaughan, Earl of Carbery", "Richard Vaughan, Iarll Carbery")]
_MORE = [("event-the-first-chapel-at-llanfaches.html", "The first chapel at Llanfaches, 1639", "Y capel cyntaf yn Llanfaches, 1639"),
         ("person-morgan-llwyd.html", "Morgan Llwyd", "Morgan Llwyd"),
         ("person-henry-vaughan.html", "Henry Vaughan", "Henry Vaughan"),
         ("person-william-wroth.html", "William Wroth", "William Wroth"),
         ("place-golden-grove.html", "Golden Grove (Gelli Aur)", "Y Gelli Aur"),
         ("topic-war.html", "War and defence: the topic guide", "Rhyfel ac amddiffyn: y canllaw pwnc"),
         ("era-tudor.html", "The Tudor and Stuart age", "Oes y Tuduriaid a’r Stiwartiaid")]


def _links(me):
    return [x for x in _SAGA if x[0] != f"story-{me}.html"]


_PPL = ["rowland-laugharne", "john-poyer", "sir-john-owen", "henry-somerset-worcester", "john-williams-archbishop", "richard-vaughan-carbery"]
_EVS = ["The Council at Ludlow falls silent", "Battle of St Fagans", "Poyer is shot", "The Propagation Act", "The Book of the Three Birds", "The Act of Uniformity"]

STORIES = [
    dict(id="civil-war", era="tudor", art="sword", mins=10, figs=FIGS,
         people=_PPL + ["morgan-llwyd", "henry-vaughan", "william-wroth"],
         places=["rhaglan", "penfro", "harlech", "conwy", "chirk", "stfagans", "llanfaches", "golden-grove"],
         events=_EVS,
         links=_links("civil-war") + _BATTLES + _PEOPLE + _MORE,
         en="The Civil War in Wales, 1642–1660", cy="Y Rhyfel Cartref yng Nghymru, 1642–1660",
         sumEn="Why Wales stood by the king, how the war was fought in sieges from Pembroke to Harlech, the rising of 1648 and the largest battle ever fought in Wales, the Puritan years and the road to the chapels, and where to see it all today.",
         sumCy="Pam y safodd Cymru gyda’r brenin, sut yr ymladdwyd y rhyfel mewn gwarchaeau o Benfro i Harlech, gwrthryfel 1648 a’r frwydr fwyaf a ymladdwyd erioed yng Nghymru, y blynyddoedd Piwritanaidd a’r ffordd i’r capeli, a ble i weld y cyfan heddiw.",
         pEn=_HEN, pCy=_HCY),
    dict(id="kingdom-divided", era="tudor", art="senedd", mins=10, figs=FIGS,
         people=["william-wroth", "morgan-llwyd", "john-williams-archbishop", "richard-vaughan-carbery", "henry-somerset-worcester", "john-poyer", "rowland-laugharne", "sir-john-owen"],
         places=["llanfaches", "rhaglan", "penfro", "golden-grove"],
         events=["The first chapel at Llanfaches", "The Council at Ludlow falls silent"],
         links=_links("kingdom-divided") + [("event-the-first-chapel-at-llanfaches.html", "The first chapel at Llanfaches, 1639", "Y capel cyntaf yn Llanfaches, 1639"),
                                            ("story-laws-in-wales-acts.html", "Law and union: the Laws in Wales Acts", "Cyfraith ac uno: y Deddfau Uno")] + _PEOPLE + _MORE[1:],
         en="A kingdom divided: Wales and the coming of the Civil War", cy="Teyrnas ranedig: Cymru a dyfodiad y Rhyfel Cartref",
         sumEn="The Tudor inheritance, the Church of William Morgan’s Bible, the court at Ludlow and the Puritans of Llanfaches: how the gentry of Wales came to stand by the king in 1642, and why Pembroke did not.",
         sumCy="Etifeddiaeth y Tuduriaid, Eglwys Beibl William Morgan, y llys yn Llwydlo a Phiwritaniaid Llanfaches: sut y daeth boneddigion Cymru i sefyll gyda’r brenin yn 1642, a pham na wnaeth Penfro.",
         pEn=_DEN, pCy=_DCY),
    dict(id="war-in-the-valleys", era="tudor", art="castle", mins=10, figs=FIGS,
         people=["rowland-laugharne", "john-poyer", "sir-john-owen", "henry-somerset-worcester", "john-williams-archbishop", "richard-vaughan-carbery"],
         places=["rhaglan", "harlech", "conwy", "chirk", "penfro"],
         events=["The Council at Ludlow falls silent"],
         links=_links("war-in-the-valleys") + _BATTLES[:5] + _PEOPLE + [("town-denbigh.html", "Denbigh", "Dinbych"), ("town-haverfordwest.html", "Haverfordwest", "Hwlffordd")] + _MORE[5:],
         en="The war in the valleys: Wales, 1642–1647", cy="Y rhyfel yn y cymoedd: Cymru, 1642–1647",
         sumEn="The first Civil War in Wales: Pembroke against the king’s south-west, the powder at Newtown and the battle of Montgomery, the king at Raglan and Denbigh, the cost to the country, and the last castles from Raglan to Harlech.",
         sumCy="Y Rhyfel Cartref cyntaf yng Nghymru: Penfro yn erbyn de-orllewin y brenin, y powdr yn y Drenewydd a brwydr Trefaldwyn, y brenin yn Rhaglan a Dinbych, y gost i’r wlad, a’r cestyll olaf o Raglan i Harlech.",
         pEn=_FEN, pCy=_FCY),
    dict(id="second-war", era="tudor", art="book", mins=10, figs=FIGS,
         people=["john-poyer", "rowland-laugharne", "sir-john-owen", "morgan-llwyd", "henry-vaughan", "john-ap-john", "richard-vaughan-carbery"],
         places=["stfagans", "penfro", "llanfaches", "golden-grove"],
         events=["Battle of St Fagans", "Poyer is shot", "The Propagation Act", "Silex Scintillans", "The Book of the Three Birds", "The Act of Uniformity"],
         links=_links("second-war") + _BATTLES[5:] + _PEOPLE[:3] + [("person-morgan-llwyd.html", "Morgan Llwyd", "Morgan Llwyd"),
                ("person-henry-vaughan.html", "Henry Vaughan", "Henry Vaughan"), ("person-john-ap-john.html", "John ap John", "John ap John"),
                ("story-chapels.html", "Chapels of Wales: from Maesyronnen to the Tabernacl", "Capeli Cymru: o Faesyronnen i’r Tabernacl")] + _MORE[5:],
         en="The second war and the Puritan experiment, 1648–1662", cy="Yr ail ryfel a’r arbrawf Piwritanaidd, 1648–1662",
         sumEn="The unpaid soldiers of Pembroke and the rising of 1648, St Fagans and Y Dalar Hir, the lots drawn in London, the Propagation Act and the Book of the Three Birds, and the Act of Uniformity that sent the Puritans out to found the meeting houses.",
         sumCy="Milwyr Penfro heb eu talu a gwrthryfel 1648, Sain Ffagan a’r Dalar Hir, y coelbrennau yn Llundain, y Ddeddf Taenu’r Efengyl a Llyfr y Tri Aderyn, a Deddf Unffurfiaeth a yrrodd y Piwritaniaid allan i sefydlu’r tai cwrdd.",
         pEn=_SEN, pCy=_SCY),
]

# ---------------------------------------------------------------- the people (people2.py adds PEOPLE; the fuller
# pages are in src/person_long_tudor_f.py)
from people2a import P as _P
PEOPLE = [
 _P("rowland-laugharne", "tudor", "died c. 1676", "Rowland Laugharne", "Rowland Laugharne", "General of the war in Pembrokeshire", "Cadfridog y rhyfel yn Sir Benfro", "", "heroes",
    "Pembrokeshire soldier of St Brides who held the south-west for Parliament, won at Colby Moor in 1645 and had all west Wales in his hands by 1646, then led the rising of 1648 at St Fagans; pardoned, he sat for Pembroke after the Restoration.",
    "Milwr o Sir Benfro, o Lansanffraid, a ddaliodd y de-orllewin dros y Senedd, a enillodd ar Ros Colby yn 1645 ac a gafodd holl orllewin Cymru i’w ddwylo erbyn 1646, ac yna a arweiniodd wrthryfel 1648 yn Sain Ffagan; cafodd bardwn, ac eisteddodd dros Benfro wedi’r Adferiad.",
    ["Rowland Laugharne, son of John Laugharne of St Brides, was a page to the Earl of Essex in his youth. He commanded for Parliament in Pembrokeshire and won the battle of Colby Moor in 1645.",
     "In 1648 he led the rising of the unpaid soldiers of south Wales, was wounded at St Fagans and held Pembroke against Cromwell. Condemned with Poyer and Powell, he was pardoned, and he sat for Pembroke after 1660."],
    ["Roedd Rowland Laugharne, mab John Laugharne o Lansanffraid, yn was bach i Iarll Essex yn ei ieuenctid. Bu’n rheoli dros y Senedd yn Sir Benfro ac enillodd frwydr Rhos Colby yn 1645.",
     "Yn 1648 arweiniodd wrthryfel milwyr de Cymru heb eu talu, cafodd ei glwyfo yn Sain Ffagan a daliodd Benfro yn erbyn Cromwell. Wedi’i gondemnio gyda Poyer a Powell, cafodd bardwn, ac eisteddodd dros Benfro wedi 1660."]),
 _P("john-poyer", "tudor", "died 1649", "John Poyer", "John Poyer", "Mayor of Pembroke who held its castle", "Maer Penfro a ddaliodd ei gastell", "", "heroes",
    "Merchant and mayor of Pembroke who held its castle for Parliament through the first Civil War, and in 1648, when his men were left unpaid, declared for the king and began the second war in Wales; he drew the losing lot and was shot in Covent Garden.",
    "Masnachwr a maer Penfro a ddaliodd ei chastell dros y Senedd drwy’r Rhyfel Cartref cyntaf, ac yn 1648, pan adawyd ei wŷr heb eu talu, a gyhoeddodd dros y brenin a dechrau’r ail ryfel yng Nghymru; tynnodd y coelbren colli a’i saethu yn Covent Garden.",
    ["John Poyer was a leading merchant of Pembroke. When the war came he organised the defence of the town and castle and became governor of Pembroke Castle, the one stronghold in the south-west that never fell to the king.",
     "In 1648 he would not give up the castle while his men were unpaid, declared for the king, and held Pembroke against Cromwell until 11 July. He drew the losing lot and was shot in Covent Garden on 25 April 1649."],
    ["Roedd John Poyer yn un o fasnachwyr blaenaf Penfro. Pan ddaeth y rhyfel trefnodd amddiffyn y dref a’r castell a dod yn llywodraethwr Castell Penfro, yr unig gadarnle yn y de-orllewin na syrthiodd erioed i’r brenin.",
     "Yn 1648 ni roddai’r castell i fyny tra oedd ei wŷr heb eu talu, cyhoeddodd dros y brenin, a daliodd Benfro yn erbyn Cromwell hyd 11 Gorffennaf. Tynnodd y coelbren colli a’i saethu yn Covent Garden ar 25 Ebrill 1649."]),
 _P("sir-john-owen", "tudor", "1600–1666", "Sir John Owen of Clenennau", "Syr John Owen o Glenennau", "Royalist commander of Gwynedd", "Cadlywydd Brenhinol Gwynedd", "", "heroes",
    "Royalist commander of Clenennau in Eifionydd who raised a regiment from the three shires of Gwynedd, was wounded at Bristol, held Conwy Castle until November 1646, rose again in 1648 and was taken at Y Dalar Hir; condemned in 1649, he was reprieved.",
    "Cadlywydd Brenhinol o Glenennau yn Eifionydd a gododd gatrawd o dair sir Gwynedd, a glwyfwyd ym Mryste, a ddaliodd Gastell Conwy hyd Dachwedd 1646, a gododd eto yn 1648 ac a ddaliwyd yn Y Dalar Hir; wedi’i gondemnio yn 1649, cafodd ohiriad.",
    ["Sir John Owen was born at Clenennau near Dolbenmaen in 1600. He raised a regiment for the king, was wounded at Bristol in 1643, became governor of Conwy and held its castle until 9 November 1646.",
     "In 1648 he rose again and was taken at Y Dalar Hir on 5 June. He defended himself at his trial without counsel, was condemned and reprieved, and lived to see the Restoration. He lies in Penmorfa church."],
    ["Ganed Syr John Owen yng Nghlenennau ger Dolbenmaen yn 1600. Cododd gatrawd dros y brenin, cafodd ei glwyfo ym Mryste yn 1643, daeth yn llywodraethwr Conwy a daliodd ei chastell hyd 9 Tachwedd 1646.",
     "Yn 1648 cododd eto a’i ddal yn Y Dalar Hir ar 5 Mehefin. Amddiffynnodd ei hun yn ei brawf heb gwnsler, fe’i condemniwyd a chafodd ohiriad, a bu fyw i weld yr Adferiad. Gorwedd yn eglwys Penmorfa."]),
 _P("henry-somerset-worcester", "tudor", "c. 1577–1646", "Henry Somerset, Marquess of Worcester", "Henry Somerset, Ardalydd Caerwrangon", "The defender of Raglan", "Amddiffynnwr Rhaglan", "", "rulers",
    "Lord of Raglan, Chepstow and much of Gwent, who put his family’s great wealth at the king’s service, was made a marquess in 1642, received Charles I at Raglan and held the castle through ten weeks of siege until 19 August 1646.",
    "Arglwydd Rhaglan, Cas-gwent a llawer o Went, a roddodd gyfoeth mawr ei deulu at wasanaeth y brenin, a wnaed yn ardalydd yn 1642, a groesawodd Siarl I i Raglan ac a ddaliodd y castell drwy ddeg wythnos o warchae hyd 19 Awst 1646.",
    ["Henry Somerset, fifth Earl and first Marquess of Worcester, was educated at Magdalen College, Oxford, and served on the Council of Wales. Charles I made him a marquess in November 1642.",
     "He paid for the defence of Raglan himself and held it through ten weeks of siege in 1646, one of the last places in Britain to fly the king’s flag. He died a prisoner in December 1646 and was buried at Windsor."],
    ["Addysgwyd Henry Somerset, pumed Iarll ac Ardalydd cyntaf Caerwrangon, yng Ngholeg Magdalen, Rhydychen, a gwasanaethodd ar Gyngor Cymru. Gwnaeth Siarl I ef yn ardalydd ym mis Tachwedd 1642.",
     "Talodd am amddiffyn Rhaglan ei hun a’i dal drwy ddeg wythnos o warchae yn 1646, un o’r lleoedd olaf ym Mhrydain i chwifio baner y brenin. Bu farw’n garcharor ym mis Rhagfyr 1646 a’i gladdu yn Windsor."]),
 _P("john-williams-archbishop", "tudor", "1582–1650", "Archbishop John Williams", "Yr Archesgob John Williams", "Conwy’s archbishop of York", "Archesgob Caerefrog o Gonwy", "", "faith",
    "Conwy-born churchman who rose to be Dean of Westminster, Lord Keeper of the Great Seal and Archbishop of York, and came home to defend north Wales in the Civil War; he died at Gloddaeth in 1650 and lies at Llandygai.",
    "Eglwyswr a aned yng Nghonwy a gododd yn Ddeon Westminster, yn Geidwad y Sêl Fawr ac yn Archesgob Caerefrog, ac a ddaeth adref i amddiffyn gogledd Cymru yn y Rhyfel Cartref; bu farw yn y Gloddaith yn 1650 ac mae’n gorwedd yn Llandygái.",
    ["John Williams was born at Conwy on 22 March 1582, of the houses of Cochwillan, Penrhyn and Gwydir. He went from Ruthin school to Cambridge, became Dean of Westminster, Lord Keeper of the Great Seal and, in 1641, Archbishop of York.",
     "In the war he came home to Conwy and was the go-between of the Royalists of Wales and Ireland. In 1646 he came to terms with Parliament’s commander Mytton. He died at Gloddaeth on 25 March 1650."],
    ["Ganed John Williams yng Nghonwy ar 22 Mawrth 1582, o dai Cochwillan, y Penrhyn a Gwydir. Aeth o ysgol Rhuthun i Gaergrawnt, daeth yn Ddeon Westminster, yn Geidwad y Sêl Fawr ac, yn 1641, yn Archesgob Caerefrog.",
     "Yn y rhyfel daeth adref i Gonwy a bu’n ddolen rhwng Brenhinwyr Cymru ac Iwerddon. Yn 1646 daeth i delerau â Mytton, cadlywydd y Senedd. Bu farw yn y Gloddaith ar 25 Mawrth 1650."]),
 _P("richard-vaughan-carbery", "tudor", "c. 1606–1686", "Richard Vaughan, Earl of Carbery", "Richard Vaughan, Iarll Carbery", "Lord of Golden Grove, Lord President of Wales", "Arglwydd y Gelli Aur, Arglwydd Lywydd Cymru", "", "politics",
    "Lord of Golden Grove in the Tywi valley who led the king’s cause in south-west Wales (Dyfed), sheltered the writer Jeremy Taylor in the 1650s, and after the Restoration was Lord President of the Council in the Marches at Ludlow.",
    "Arglwydd y Gelli Aur yn nyffryn Tywi a arweiniodd achos y brenin yn ne-orllewin Cymru (Dyfed), a roddodd loches i’r awdur Jeremy Taylor yn y 1650au, ac a fu wedi’r Adferiad yn Arglwydd Lywydd Cyngor y Gororau yn Llwydlo.",
    ["Richard Vaughan of Golden Grove, second Earl of Carbery, sat for Carmarthenshire in Parliament in the 1620s and led the king’s cause in the south-west in the Civil War until 1644.",
     "At Golden Grove he gave shelter to Jeremy Taylor, who dedicated Holy Living and Holy Dying to him. From 1660 he was Lord President of Wales at Ludlow. He died in December 1686."],
    ["Eisteddodd Richard Vaughan o’r Gelli Aur, ail Iarll Carbery, dros Sir Gaerfyrddin yn y Senedd yn y 1620au ac arweiniodd achos y brenin yn y de-orllewin yn y Rhyfel Cartref hyd 1644.",
     "Yn y Gelli Aur rhoddodd loches i Jeremy Taylor, a gyflwynodd Holy Living a Holy Dying iddo. O 1660 bu’n Arglwydd Lywydd Cymru yn Llwydlo. Bu farw ym mis Rhagfyr 1686."]),
]
# Portraits (PERSON_PHOTOS_MORE in src/photos2.py takes these): (Commons file, caption EN, caption CY, credit)
PHOTOS = {
 "rowland-laugharne": ("Carew Castle Summer 2018.jpg", "Carew Castle, which Rowland Laugharne took for Parliament in 1644 and again after Colby Moor in 1645",
                       "Castell Caeriw, a gipiodd Rowland Laugharne dros y Senedd yn 1644 ac eto wedi Rhos Colby yn 1645", "Karen Sawyer, CC BY-SA 4.0"),
 "john-poyer": ("Pembroke Castle - June 2011.jpg", "Pembroke Castle, which John Poyer held for Parliament and then for the king",
                "Castell Penfro, a ddaliodd John Poyer dros y Senedd ac yna dros y brenin", "JKMMX, CC BY-SA 3.0"),
 "sir-john-owen": ("Portrait of Sir John Owen Knt (4670239).jpg", "Sir John Owen of Clenennau, in a portrait print in the National Library of Wales",
                   "Syr John Owen o Glenennau, mewn print portread yn Llyfrgell Genedlaethol Cymru", "National Library of Wales, Public domain"),
 "henry-somerset-worcester": ("Portrait of Henry Somerset, First Marquis of Worcester OB 1646 (4669949).jpg",
                              "Henry Somerset, first Marquess of Worcester, defender of Raglan, in a portrait print in the National Library of Wales",
                              "Henry Somerset, Ardalydd cyntaf Caerwrangon, amddiffynnwr Rhaglan, mewn print portread yn Llyfrgell Genedlaethol Cymru", "National Library of Wales, Public domain"),
 "john-williams-archbishop": ("Archbishop John Williams.jpg", "Archbishop John Williams of Conwy (1582–1650)", "Yr Archesgob John Williams o Gonwy (1582–1650)", "Public domain"),
 "richard-vaughan-carbery": ("2ndEarlOfCarbery.jpg", "Richard Vaughan, second Earl of Carbery, of Golden Grove", "Richard Vaughan, ail Iarll Carbery, o’r Gelli Aur", "Public domain"),
}

# ---------------------------------------------------------------- the map (places3.py adds these with its P()).
# Golden Grove mansion: Cadw listed building 11138? not used; Coflein NPRN 17391 (Golden Grove; Gelli Aur), 51.8721 N 4.0263 W
PLACES = [
 ("golden-grove", "Golden Grove (Gelli Aur)", "Y Gelli Aur", "tudor", 51.8721, -4.0263, "1650", "house", "",
  "The home of the Vaughans, Earls of Carbery, in the Tywi valley near Llandeilo, where Jeremy Taylor found shelter and wrote Holy Living and Holy Dying in the 1650s; the house of 1826 and its park stand on the estate today.",
  "Cartref teulu Vaughan, Ieirll Carbery, yn nyffryn Tywi ger Llandeilo, lle cafodd Jeremy Taylor loches ac ysgrifennu Holy Living a Holy Dying yn y 1650au; saif y tŷ o 1826 a’i barc ar yr ystad heddiw."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages
# are in src/event_long_tudor_c.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY,
# key, place, Wikipedia title)
EVENTS = [
 ("tudor", 1641, 0, 1642, "", "The Council at Ludlow falls silent", "Tewi’r Cyngor yn Llwydlo",
  "The Long Parliament strikes down the powers of the Council in the Marches at Ludlow, the court and government of Wales; by the summer of 1642 it has stopped working.",
  "Mae’r Senedd Hir yn diddymu grymoedd Cyngor y Gororau yn Llwydlo, llys a llywodraeth Cymru; erbyn haf 1642 mae wedi peidio â gweithio.",
  0, "", ""),
 ("tudor", 1649, 0, 0, "04-25", "Poyer is shot", "Saethu Poyer",
  "John Poyer, Rowland Laugharne and Rice Powell, the leaders of the rising of 1648, are condemned and draw lots for their lives. Poyer draws the losing lot and is shot in Covent Garden.",
  "Mae John Poyer, Rowland Laugharne a Rice Powell, arweinwyr gwrthryfel 1648, yn cael eu condemnio ac yn tynnu coelbren am eu bywydau. Poyer sy’n tynnu’r coelbren colli, a saethir ef yn Covent Garden.",
  0, "penfro", ""),
 ("tudor", 1650, 0, 1653, "02-22", "The Propagation Act", "Y Ddeddf Taenu’r Efengyl",
  "Parliament passes the Act for the better Propagation and Preaching of the Gospel in Wales. Morgan Llwyd and Vavasor Powell are among the approvers, and travelling preachers go out across Wales.",
  "Mae’r Senedd yn pasio’r Ddeddf er Taenu a Phregethu’r Efengyl yn well yng Nghymru. Mae Morgan Llwyd a Vavasor Powell ymhlith y cymeradwywyr, ac mae pregethwyr teithiol yn mynd allan ar draws Cymru.",
  0, "", ""),
 ("tudor", 1662, 0, 0, "08-24", "The Act of Uniformity", "Deddf Unffurfiaeth",
  "Ministers who will not accept the Book of Common Prayer by St Bartholomew’s Day lose their livings. From the Puritans put out of the churches of Wales come the meeting houses and, in time, the chapels.",
  "Mae gweinidogion na dderbyniant y Llyfr Gweddi Gyffredin erbyn Gŵyl Bartholomew yn colli eu bywoliaethau. O’r Piwritaniaid a fwriwyd allan o eglwysi Cymru y daw’r tai cwrdd ac, ymhen amser, y capeli.",
  0, "llanfaches", ""),
]

# ---------------------------------------------------------------- reading lists
PHILLIPS = (_O, "John Roland Phillips", "Memoirs of the Civil War in Wales and the Marches, 1642–1649", "Longmans, Green, London, 1874 (two volumes)",
            "The great old history of the war in Wales, with the letters and reports of the day printed in full.",
            "Hen hanes mawr y rhyfel yng Nghymru, gyda llythyrau ac adroddiadau’r dydd wedi’u hargraffu’n llawn.")
LAWS = (_O, "Edward Laws", "The History of Little England beyond Wales", "George Bell, London, 1888",
        "The war in Pembrokeshire, Poyer, Laugharne and Powell, and the siege of Pembroke.",
        "Y rhyfel yn Sir Benfro, Poyer, Laugharne a Powell, a gwarchae Penfro.")
BOWEN = (_B, "Lloyd Bowen", "John Poyer, the Civil Wars in Pembrokeshire and the British Revolutions", "University of Wales Press, Cardiff, 2020",
         "The life of the mayor of Pembroke, and the war in the far south-west.",
         "Bywyd maer Penfro, a’r rhyfel yn y de-orllewin pell.")
ACTS = (_O, "C. H. Firth and R. S. Rait (eds.)", "Acts and Ordinances of the Interregnum, 1642–1660", "HMSO, London, 1911",
        "The Act for the better Propagation and Preaching of the Gospel in Wales (22 February 1650), in full.",
        "Y Ddeddf er Taenu a Phregethu’r Efengyl yn well yng Nghymru (22 Chwefror 1650), yn llawn.",
        "https://www.british-history.ac.uk/no-series/acts-ordinances-interregnum")
_DWB = (_W, "Dictionary of Welsh Biography", "Laugharne, Poyer, Rice Powell, Sir John Owen, Archbishop Williams, Vaughan of Golden Grove, Vavasor Powell", "biography.wales",
        "The lives of the men of the war, by J. F. Rees, Barbara Dew Roberts, R. Tudur Jones and others.",
        "Bywydau gwŷr y rhyfel, gan J. F. Rees, Barbara Dew Roberts, R. Tudur Jones ac eraill.", "https://biography.wales/")
_CADW = (_W, "Cadw", "Raglan, Harlech, Denbigh and Conwy castles", "cadw.gov.wales",
         "The castles of the war, their sieges and how to visit them.", "Cestyll y rhyfel, eu gwarchaeau a sut i ymweld â hwy.",
         "https://cadw.gov.wales/visit/places-to-visit/raglan-castle")
REFS = {
 "civil-war": dict(dwb=["morgan-llwyd", "william-wroth", "henry-vaughan"], items=[PHILLIPS, LAWS, ACTS, BOWEN, JOHN_DAVIES, _DWB, _CADW]),
 "kingdom-divided": dict(dwb=["william-wroth", "morgan-llwyd"], items=[
   (_B, "Lloyd Bowen", "Dismantling prerogative government: the Council in the Marches and the Long Parliament", "English Historical Review 122 (2007), 1258–1286",
    "How the court at Ludlow was brought down in 1641 and 1642.", "Sut y dygwyd y llys yn Llwydlo i lawr yn 1641 a 1642.",
    "https://orca.cardiff.ac.uk/id/eprint/32539/"),
   PHILLIPS, JOHN_DAVIES, _DWB]),
 "war-in-the-valleys": dict(items=[PHILLIPS, LAWS, JOHN_DAVIES, _DWB, _CADW]),
 "second-war": dict(dwb=["morgan-llwyd", "henry-vaughan", "john-ap-john"], items=[ACTS, LAWS, PHILLIPS, BOWEN, JOHN_DAVIES, _DWB]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_DW = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")
CITES = dict([
    _src("cw-dwb-laugharne", *_DW, "LAUGHARNE, ROWLAND (died 1676?), Parliamentary major-general",
         "J. F. Rees, Dictionary of Welsh Biography (1959)", "J. F. Rees, Y Bywgraffiadur Cymreig (1959)",
         "Son of John Laugharne of St Brides, Pembrokeshire; in his youth page to Robert Devereux, third earl of Essex; captured the fort the Royalists were building at Pill (23 February 1644); by 1646, with the surrender of Aberystwyth castle, all west Wales was in his hands, and he was made commander-in-chief in Pembroke, Cardigan, Carmarthen and Glamorgan; caught up in the dispute over disbanding, he was routed at St Fagans on 8 May 1648 and wounded, held Pembroke against Cromwell until it surrendered on 11 July 1648, and was sentenced to death with Poyer and Powell, the penalty being inflicted on Poyer only; pardoned; at the Restoration elected member of Parliament for Pembroke and granted a small pension.",
         "Mab John Laugharne o Lansanffraid, Sir Benfro; yn ei ieuenctid yn was bach i Robert Devereux, trydydd iarll Essex; cipiodd y gaer yr oedd y Brenhinwyr yn ei chodi yn Pill (23 Chwefror 1644); erbyn 1646, gydag ildio castell Aberystwyth, roedd holl orllewin Cymru yn ei ddwylo, a’i wneud yn brif gadlywydd yn siroedd Penfro, Aberteifi, Caerfyrddin a Morgannwg; wedi’i ddal yn y ffrae am chwalu’r fyddin, fe’i trechwyd yn Sain Ffagan ar 8 Mai 1648 a’i glwyfo, daliodd Benfro yn erbyn Cromwell nes iddi ildio ar 11 Gorffennaf 1648, a’i ddedfrydu i farwolaeth gyda Poyer a Powell, ond ar Poyer yn unig y gweithredwyd y gosb; cafodd bardwn; adeg yr Adferiad etholwyd ef yn aelod seneddol dros Benfro a chafodd bensiwn bach.",
         url="https://biography.wales/article/s-LAUG-ROW-1676"),
    _src("cw-dwb-poyer", *_DW, "POYER, JOHN (died 1649), mayor of Pembroke",
         "J. F. Rees, Dictionary of Welsh Biography", "J. F. Rees, Y Bywgraffiadur Cymreig",
         "A leading merchant of Pembroke, active in the town’s affairs; when the Civil War broke out he organised the defence of the town and castle, kept the mayoralty by force and became governor of the castle; he held out against the Royalists in 1643; in 1647, when Parliament moved to disband its supernumerary troops, he refused to give up the castle; he was in contact with Prince Charles and received a commission from him in April 1648; after Cromwell’s siege ended in surrender in July 1648, he was condemned to death with Rowland Laugharne and Rice Powell; lots were drawn as to which should be executed, and Poyer was shot at Covent Garden on 25 April 1649. Further reading: Lloyd Bowen, John Poyer (2020).",
         "Un o fasnachwyr blaenaf Penfro, yn weithgar ym materion y dref; pan dorrodd y Rhyfel Cartref allan trefnodd amddiffyn y dref a’r castell, cadwodd y faeriaeth drwy rym a dod yn llywodraethwr y castell; daliodd allan yn erbyn y Brenhinwyr yn 1643; yn 1647, pan geisiodd y Senedd chwalu ei milwyr ychwanegol, gwrthododd roi’r castell i fyny; roedd mewn cysylltiad â’r Tywysog Siarl a chafodd gomisiwn ganddo ym mis Ebrill 1648; wedi i warchae Cromwell orffen ag ildio ym mis Gorffennaf 1648, fe’i condemniwyd i farwolaeth gyda Rowland Laugharne a Rice Powell; tynnwyd coelbren i ddewis pa un a ddienyddid, a saethwyd Poyer yn Covent Garden ar 25 Ebrill 1649.",
         url="https://biography.wales/article/s-POYE-JOH-1649"),
    _src("cw-dwb-powell", *_DW, "POWELL, RICE (fl. 1641–1665), colonel in the Parliamentary army",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "In April 1646 he became governor of Tenby; early in 1648, while Laugharne was in London, he commanded the forces in west Wales when Parliament ordered the supernumeraries disbanded; he sided with Poyer, and on 10 April they jointly issued a declaration for the king; he held out against Horton at Tenby until 31 May, when he surrendered unconditionally; tried by court martial and condemned to death, he was pardoned on 7 May 1649.",
         "Ym mis Ebrill 1646 daeth yn llywodraethwr Dinbych-y-pysgod; yn gynnar yn 1648, tra oedd Laugharne yn Llundain, ef oedd yn rheoli’r lluoedd yng ngorllewin Cymru pan orchmynnodd y Senedd chwalu’r milwyr ychwanegol; ochrodd gyda Poyer, ac ar 10 Ebrill cyhoeddasant ddatganiad ar y cyd dros y brenin; daliodd allan yn erbyn Horton yn Ninbych-y-pysgod hyd 31 Mai, pan ildiodd yn ddiamod; fe’i profwyd gan lys milwrol a’i gondemnio i farwolaeth, a chafodd bardwn ar 7 Mai 1649.",
         url="https://biography.wales/article/s-POWE-RIC-1641"),
    _src("cw-dwb-williams", *_DW, "WILLIAMS, JOHN (1582–1650), dean of Westminster, lord keeper of the great seal, archbishop of York",
         "Barbara Dew Roberts, Dictionary of Welsh Biography", "Barbara Dew Roberts, Y Bywgraffiadur Cymreig",
         "Born 22 March 1582 at Conway, second son of Edmund and Mary Williams; on his father’s side of the houses of Cochwillan and Penrhyn, on his mother’s of Wynn of Gwydir; at Ruthin grammar school and from 1598 at Cambridge; dean of Westminster, lord keeper of the great seal, archbishop of York from 1641; in the war he acted as intermediary between the English and Welsh Royalists and Ormonde in Ireland; he negotiated with Mytton, Parliament’s commander in north Wales, and took an active part in his storming of Conway in August 1646; he died 25 March 1650 at the Mostyn royalist house of Gloddaeth and is buried in Llandygai church, near Penrhyn. See Dew Roberts, Mitre and Musket (1938).",
         "Ganed 22 Mawrth 1582 yng Nghonwy, ail fab Edmund a Mary Williams; o du ei dad o dai Cochwillan a’r Penrhyn, o du ei fam o Wyniaid Gwydir; yn ysgol ramadeg Rhuthun ac o 1598 yng Nghaergrawnt; deon Westminster, ceidwad y sêl fawr, archesgob Caerefrog o 1641; yn y rhyfel bu’n ddolen rhwng Brenhinwyr Lloegr a Chymru ac Ormonde yn Iwerddon; trafododd â Mytton, cadlywydd y Senedd yng ngogledd Cymru, a chymerodd ran weithgar yn ei ymosodiad ar Gonwy ym mis Awst 1646; bu farw 25 Mawrth 1650 yn y Gloddaith, tŷ Brenhinol y Mostyniaid, ac fe’i claddwyd yn eglwys Llandygái, ger y Penrhyn.",
         url="https://biography.wales/article/s-WILL-JOH-1582"),
    _src("cw-dwb-golden-grove", *_DW, "VAUGHAN family, of Golden Grove, Carmarthenshire",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Richard Vaughan (c. 1606–1686), second earl of Carbery, sat for Carmarthenshire in 1624–9; in the Civil War he took the Royalist side, and Parliament moved to impeach him in 1643; he left the county in 1644 after his Pembrokeshire campaign failed; Jeremy Taylor sheltered at Golden Grove and dedicated Holy Living and Holy Dying to him as his patron; after the Restoration he was lord president of the Council in the Marches at Ludlow, where Samuel Butler was his secretary, until 1672; he died in December 1686; his son John, third earl, was president of the Royal Society 1686–9.",
         "Eisteddodd Richard Vaughan (tua 1606–1686), ail iarll Carbery, dros Sir Gaerfyrddin yn 1624–9; yn y Rhyfel Cartref ochrodd gyda’r Brenhinwyr, a cheisiodd y Senedd ei uchelgyhuddo yn 1643; gadawodd y sir yn 1644 wedi i’w ymgyrch yn Sir Benfro fethu; cafodd Jeremy Taylor loches yn y Gelli Aur a chyflwynodd Holy Living a Holy Dying iddo fel ei noddwr; wedi’r Adferiad bu’n arglwydd lywydd Cyngor y Gororau yn Llwydlo, lle bu Samuel Butler yn ysgrifennydd iddo, hyd 1672; bu farw ym mis Rhagfyr 1686; bu ei fab John, y trydydd iarll, yn llywydd y Gymdeithas Frenhinol 1686–9.",
         url="https://biography.wales/article/s-VAUG-GEL-1500"),
    _src("cw-dwb-somerset", *_DW, "SOMERSET family, of Raglan, Chepstow and Troy",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Henry Somerset, fifth earl and first marquess of Worcester (c. 1577–1646), second but eldest surviving son of the fourth earl, was educated at Magdalen College, Oxford; as Lord Herbert of Chepstow he held offices in Monmouthshire and on the Council of Wales; a Protestant in early youth, he returned to the ancestral faith on the grand tour; Charles I made him a marquess in November 1642 and governor of Raglan in 1644, and he put the family’s wealth at the king’s service; he helped organise and paid for the defence of Raglan in 1646; already aged and ailing, he died a prisoner c. 18 December 1646 and was given a state burial in the Beaufort chapel at Windsor.",
         "Addysgwyd Henry Somerset, pumed iarll ac ardalydd cyntaf Caerwrangon (tua 1577–1646), ail fab ond mab hynaf y pedwerydd iarll a oroesodd, yng Ngholeg Magdalen, Rhydychen; fel Arglwydd Herbert o Gas-gwent daliodd swyddi yn Sir Fynwy ac ar Gyngor Cymru; yn Brotestant yn ifanc, dychwelodd at ffydd ei hynafiaid ar ei daith fawr; gwnaeth Siarl I ef yn ardalydd ym mis Tachwedd 1642 ac yn llywodraethwr Rhaglan yn 1644, a rhoddodd gyfoeth y teulu at wasanaeth y brenin; helpodd i drefnu a thalodd am amddiffyn Rhaglan yn 1646; yn hen ac yn wael, bu farw’n garcharor tua 18 Rhagfyr 1646 a chafodd gladdedigaeth wladol yng nghapel Beaufort yn Windsor.",
         url="https://biography.wales/article/s-SOME-RAG-1450"),
    _src("cw-dwb-vavasor", *_DW, "POWELL, VAVASOR (1617–1670), Puritan divine",
         "R. Tudur Jones, Dictionary of Welsh Biography", "R. Tudur Jones, Y Bywgraffiadur Cymreig",
         "Under the Act for the Propagation of the Gospel in Wales he was an approver, and his name was closely linked with the institution of itinerant preachers; after the Restoration he was in the Fleet prison by September 1661, then at Southsea castle from 1662; committed to the Fleet again on 24 May 1669; he died after a painful illness on 27 October 1670, aged 53, and was buried at Bunhill Fields.",
         "Dan y Ddeddf er Taenu’r Efengyl yng Nghymru bu’n brofwr, a chysylltid ei enw’n agos â threfn y pregethwyr teithiol; wedi’r Adferiad roedd yng ngharchar y Fleet erbyn Medi 1661, yna yng nghastell Southsea o 1662; fe’i traddodwyd i’r Fleet eto ar 24 Mai 1669; bu farw wedi salwch poenus ar 27 Hydref 1670, yn 53 oed, a’i gladdu yn Bunhill Fields.",
         url="https://biography.wales/article/s-POWE-VAV-1617"),
    _src("cw-dwb-samuel-jones", *_DW, "JONES, SAMUEL (1628–1697), Nonconformist minister and schoolmaster",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Vicar of Llangynwyd from about 1657; he refused to conform under the Act of Uniformity in 1662 and lost the living; he then kept a well-known academy at Brynllywarch in the same parish, which became a ‘university’ for early Nonconformist ministers.",
         "Ficer Llangynwyd o tua 1657; gwrthododd gydymffurfio dan Ddeddf Unffurfiaeth yn 1662 a chollodd y fywoliaeth; yna cadwodd academi enwog ym Mrynllywarch yn yr un plwyf, a ddaeth yn ‘brifysgol’ i weinidogion Anghydffurfiol cynnar.",
         url="https://biography.wales/article/s-JONE-SAM-1628"),
    _src("cw-bowen-council", "English Historical Review, 2007", "English Historical Review, 2007",
         "Dismantling prerogative government: the Council in the Marches and the Long Parliament",
         "Lloyd Bowen, English Historical Review 122:499 (2007), 1258–1286", "Lloyd Bowen, English Historical Review 122:499 (2007), 1258–1286",
         "A powerful coalition in the Long Parliament brought the Marcher Council, the court and government of Wales and the March at Ludlow, to its knees by mid-1642, although it was never formally abolished; it was revived in 1660 and abolished by Act of Parliament in 1689.",
         "Daeth cynghrair grymus yn y Senedd Hir â Chyngor y Gororau, llys a llywodraeth Cymru a’r Mers yn Llwydlo, ar ei liniau erbyn canol 1642, er na chafodd erioed ei ddiddymu’n ffurfiol; fe’i hadfywiwyd yn 1660 a’i ddiddymu drwy Ddeddf Seneddol yn 1689.",
         url="https://orca.cardiff.ac.uk/id/eprint/32539/"),
    _src("cw-act-1650", "Acts and Ordinances of the Interregnum", "Acts and Ordinances of the Interregnum",
         "An Act for the better Propagation and Preaching of the Gospel in Wales [22 February 1649/50]",
         "C. H. Firth and R. S. Rait (eds.), Acts and Ordinances of the Interregnum, 1642–1660 (1911), pp. 342–348", "C. H. Firth a R. S. Rait (gol.), Acts and Ordinances of the Interregnum, 1642–1660 (1911), tt. 342–348",
         "The Act, dated 22 February 1649/50 (1650 in today’s reckoning), names commissioners for the propagation of the Gospel in Wales, Vavasor Powell among the ministers named, and gives them power to examine and eject scandalous, malignant and non-resident ministers and schoolmasters, with approvers to try and approve the godly preachers sent in their place; it was to run for three years.",
         "Mae’r Ddeddf, dyddiedig 22 Chwefror 1649/50 (1650 yn ôl ein cyfrif ni), yn enwi comisiynwyr i daenu’r Efengyl yng Nghymru, gyda Vavasor Powell ymhlith y gweinidogion a enwir, ac yn rhoi grym iddynt holi a bwrw allan weinidogion ac ysgolfeistri gwarthus, maleisus ac absennol, gyda phrofwyr i brofi a chymeradwyo’r pregethwyr duwiol a anfonid yn eu lle; roedd i barhau am dair blynedd.",
         url="https://www.british-history.ac.uk/node/48046"),
    _src("cw-cj-1650", "Journal of the House of Commons", "Journal of the House of Commons",
         "House of Commons Journal Volume 6: 22 February 1650", "British History Online", "British History Online",
         "The Act for the better Propagation and Preaching of the Gospel in Wales ‘was this Day read the Third time; and, upon the Question, passed; and ordered to be printed and published’.",
         "Cofnod y Tŷ ar 22 Chwefror 1650: darllenwyd y Ddeddf er Taenu a Phregethu’r Efengyl yn well yng Nghymru y drydedd waith, ei phasio, a gorchymyn ei hargraffu a’i chyhoeddi.",
         url="https://www.british-history.ac.uk/node/18996"),
    _src("cw-csp-1645", "Calendar of State Papers", "Calendar of State Papers",
         "Calendar of State Papers Domestic: Charles I, 1645–7, preface", "British History Online", "British History Online",
         "After Naseby (14 June 1645) the king withdrew to Hereford and went into south Wales to raise new forces; he was at Raglan Castle in July 1645 when news reached him of the defeat at Langport (10 July).",
         "Wedi Naseby (14 Mehefin 1645) ciliodd y brenin i Henffordd ac aeth i dde Cymru i godi lluoedd newydd; roedd yng Nghastell Rhaglan ym mis Gorffennaf 1645 pan gyrhaeddodd y newydd am y golled yn Langport (10 Gorffennaf).",
         url="https://www.british-history.ac.uk/cal-state-papers/domestic/chas1/1645-7/i-lxiv"),
    _src("cw-spartacus-glam", "Spartacus Educational", "Spartacus Educational", "Wales and the Civil War",
         "John Simkin, Spartacus Educational", "John Simkin, Spartacus Educational",
         "Men in Glamorgan formed a ‘Peaceable Army’ to protect themselves against Gerard’s Royalist troops, and the king agreed to meet their representatives near Cardiff on 29 July 1645; a Royalist officer’s diary records their propositions (the removal of Gerard’s soldiers and of a £7,000 levy, and a governor of their own) and the king’s acceptance of them.",
         "Ffurfiodd gwŷr Morgannwg ‘Fyddin Heddychlon’ i’w hamddiffyn eu hunain rhag milwyr Brenhinol Gerard, a chytunodd y brenin i gyfarfod â’u cynrychiolwyr ger Caerdydd ar 29 Gorffennaf 1645; mae dyddiadur swyddog Brenhinol yn cofnodi eu cynigion (symud milwyr Gerard a dileu ardoll o £7,000, a llywodraethwr o’u heiddo eu hunain) a bod y brenin wedi’u derbyn.",
         url="https://spartacus-educational.com/STUwalesCW.htm"),
    _src("cw-brady-1662", "Banner of Truth, 2012", "Banner of Truth, 2012", "How many were ejected in 1662?",
         "Gary Brady, author of The Great Ejection 1662 (2012)", "Gary Brady, awdur The Great Ejection 1662 (2012)",
         "About 2,000 ministers and others in England and Wales were silenced or ejected in 1662 for failing to conform to the Act of Uniformity; among the Independents ejected, 24 were in Wales, and 11 of the 19 Baptists.",
         "Tawelwyd neu fwriwyd allan tua 2,000 o weinidogion ac eraill yng Nghymru a Lloegr yn 1662 am fethu cydymffurfio â Deddf Unffurfiaeth; ymhlith yr Annibynwyr a fwriwyd allan roedd 24 yng Nghymru, ac 11 o’r 19 Bedyddiwr.",
         url="https://banneroftruth.org/uk/resources/articles/2012/how-many-were-ejected-in-1662/"),
    _src("cw-ffc-penmorfa", "Friends of Friendless Churches", "Friends of Friendless Churches", "St Beuno’s Church, Penmorfa",
         "Friends of Friendless Churches", "Friends of Friendless Churches",
         "Sir John Owen of Clenennau, the Royalist commander, is commemorated in the church by an alabaster cartouche, the work of Robert Wynne of Ruthin, put up about 1700 by his granddaughter.",
         "Coffeir Syr John Owen o Glenennau, y cadlywydd Brenhinol, yn yr eglwys gan gartouche alabastr, gwaith Robert Wynne o Ruthun, a godwyd tua 1700 gan ei wyres.",
         url="https://friendsoffriendlesschurches.org.uk/?p=7622"),
    _src("cw-executed-today", "Executed Today, 2009", "Executed Today, 2009", "1649: John Poyer, the lucky winner",
         "ExecutedToday.com, 25 April 2009", "ExecutedToday.com, 25 Ebrill 2009",
         "The story of the lots: when the three refused to draw for their own lives, a child was given the slips to hand out; two read ‘Life given by God’, and Poyer’s was blank; it quotes The Declaration and Speech of Colonell John Poyer Immediately Before his Execution in Covent-Garden … the 25 of this instant April, 1649.",
         "Stori’r coelbrennau: pan wrthododd y tri dynnu am eu bywydau eu hunain, rhoddwyd y papurau i blentyn i’w rhannu; ‘Life given by God’ oedd ar ddau, ac roedd un Poyer yn wag; mae’n dyfynnu The Declaration and Speech of Colonell John Poyer Immediately Before his Execution in Covent-Garden … 25 Ebrill 1649.",
         url="https://www.executedtoday.com/2009/04/25/1649-john-poyer-the-lucky-winner/"),
    _src("lr2-phil-money", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 44–47",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Charles’s demands of 1626: the Monmouthshire justices said the county had not a ship of thirty tons; Pembrokeshire, asked for a pinnace, failed to get Cardiganshire to go halves and told the Council it could not furnish it; for the forced loan Haverfordwest needed ‘much persuasion’ but paid the whole at once to avoid carrying money to London twice; very few defaulted in Pembrokeshire; a letter from Golden Grove said the Carmarthenshire subsidy men ‘with all cheerful and dutiful hearts had paid’, ‘probably the only instance on record where a tax was paid with a cheerful heart’; Cardiganshire alleged the decay of their estates and ‘their fear that the unusual demand might be drawn into a precedent’, and 194 refused.",
         "Gofynion Siarl yn 1626: dywedodd ynadon Sir Fynwy nad oedd gan y sir long o dri deg tunnell; methodd Sir Benfro, pan ofynnwyd am binas, gael Sir Aberteifi i rannu’r gost a dywedodd wrth y Cyngor na allai ei darparu; at y benthyciad gorfod bu angen ‘llawer o berswâd’ yn Hwlffordd ond talwyd y cyfan ar unwaith; ychydig iawn a fethodd dalu yn Sir Benfro; dywedodd llythyr o’r Gelli Aur fod gwŷr y cymhorthdal yn Sir Gaerfyrddin wedi talu â chalonnau llawen; pleidiodd Sir Aberteifi ddirywiad eu hystadau a’u hofn o greu cynsail, a gwrthododd 194.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/44"),
    _src("lr2-phil-bushell", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 115–117",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Thomas Bushell, lessee of the Cardiganshire silver mines after Sir Hugh Myddelton, had a royal grant to establish a mint at Aberystwyth; at Shrewsbury he provided clothing for the soldiers, supplied a hundred tons of lead ‘without being paid one farthing, when the King hitherto had had to pay twenty pounds a ton’, furnished guns for the walls of Chester and Shrewsbury, and invented silver badges to reward the forlorn hope, supplied at his own cost.",
         "Roedd gan Thomas Bushell, lesddeiliad mwyngloddiau arian Sir Aberteifi ar ôl Syr Hugh Myddelton, hawl frenhinol i sefydlu bathdy yn Aberystwyth; yn Amwythig rhoddodd ddillad i’r milwyr, can tunnell o blwm heb dâl pan fu’r brenin yn talu ugain punt y dunnell, gynnau i furiau Caer ac Amwythig, a bathodynnau arian i’r forlorn hope ar ei gost ei hun.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/115"),
    _src("lr2-phil-wrexham", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 125–126",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "On 7 October 1642 Charles visited Wrexham for the second time and knighted his attorney-general, Richard Lloyd, whose guest he had been before; he returned the same night to Shrewsbury; when Lloyd pressed him to stay, citing the journey of some forty miles and the weather, he said: ‘Gentlemen, go you and take your rests; for you have houses and homes to go to, and beds of your own to lodge in; and God grant you may long enjoy them.’",
         "Ar 7 Hydref 1642 ymwelodd Siarl â Wrecsam am yr eildro ac urddo ei dwrnai cyffredinol, Richard Lloyd, yn farchog; dychwelodd yr un noson i Amwythig; pan bwysodd Lloyd arno i aros, atebodd: ‘go you and take your rests; for you have houses and homes to go to…’.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/125"),
    _src("lr2-phil-edgehill", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 128–129",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "The Welsh at Edgehill: ‘with scythes, pitchforks, and even sickles in their hands, they cheerfully took the field’ (a contemporary manuscript); many families of Wales were represented, some holding commissions and others as volunteers; William Herbert of Cogan Pill, member for Cardiff, was slain and Sir Edward Stradling of St Donat’s taken prisoner; Warburton says the Welshmen ‘with their cudgels fought bravely, and proved themselves most valorous’.",
         "Y Cymry yn Edgehill: aethant i’r maes yn llawen â phladuriau, picffyrch a chrymanau (llawysgrif gyfoes); roedd llawer o deuluoedd Cymru yno, rhai â chomisiynau a rhai’n wirfoddolwyr; lladdwyd William Herbert o Cogan Pill, aelod Caerdydd, a daliwyd Syr Edward Stradling o Sain Dunwyd; dywed Warburton i’r Cymry ymladd yn ddewr â’u pastynau a phrofi eu hunain yn wrol dros ben.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/128"),
    _src("lr2-phil-hertford", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 131–133",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "The Marquis of Hertford crossed the Channel, occupied Cardiff Castle and, aided by the Marquis of Worcester, raised forces in Glamorgan and Monmouthshire; rumour said ten thousand, their opponents about seven thousand, ‘well armed at the expense of the House of Raglan’; about 4 November they quitted Cardiff Castle ‘with colours flying and drums beating’ to join the king.",
         "Croesodd Ardalydd Hertford y môr, meddiannu Castell Caerdydd a, gyda chymorth Ardalydd Caerwrangon, codi lluoedd ym Morgannwg a Sir Fynwy; deng mil yn ôl y sôn, tua saith mil yn ôl eu gwrthwynebwyr, wedi’u harfogi ar draul Tŷ Rhaglan; tua 4 Tachwedd gadawsant Gastell Caerdydd â baneri’n chwifio a drymiau’n curo.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/131"),
    _src("lr2-phil-swanley", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 216–217",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Captain Swanley’s ships at Milford had contributed in no small degree to Parliament’s successes; the Pembrokeshire gentry petitioned that he be sent back speedily; Swanley was called to the bar of the House to be thanked and voted a chain of gold worth £200, and Captain Smith, his vice-admiral, one of £100; the Leopard, the Swallow and the Providence were to be refitted and sent to Wales.",
         "Bu llongau’r Capten Swanley yn Aberdaugleddau yn gymorth mawr i lwyddiannau’r Senedd; deisebodd boneddigion Sir Benfro am ei anfon yn ôl yn fuan; galwyd Swanley at far y Tŷ i gael diolch a chadwyn aur gwerth £200, a’r Capten Smith, ei is-lyngesydd, un gwerth £100; roedd y Leopard, y Swallow a’r Providence i’w paratoi a’u hanfon i Gymru.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/216"),
    _src("lr2-phil-raglan", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 368–375",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Raglan in 1646: deep moats that could be flooded, a powder mill making a barrel a day, the loyal gentry sheltering within; the Marquis ‘content to live a quiet neighbour amongst them’; Laugharne with some 600 horse and foot idle at Abergavenny ‘without any manner of encouragement’ until paid £1,500 arrears and £500 on 10 June; Morgan’s first summons on 3 June, refused without the king’s own authority; Fairfax’s summons on 7 August and the Marquis’s ‘calm letter’; mortars with twelve-inch grenades under Captain Hooper; terms agreed at Mr Oates’s house; on 19 August about 500 marched out ‘colours flying, drums beating, trumpets sounding, match lighted at both ends, bullets in their mouths’; six colonels and thirty-two captains among them; ‘some months longer than any English garrison’; corn, malt, wine and beer in store, the horses forced to eat their halters.",
         "Rhaglan yn 1646: ffosydd dwfn, melin bowdr a wnâi gasgen y dydd, y boneddigion teyrngar yn llochesu yno; yr Ardalydd yn fodlon byw yn gymydog tawel; Laugharne a rhyw 600 o wŷr yn segur yn y Fenni nes cael £1,500 o ôl-dâl a £500 ar 10 Mehefin; gwŷs gyntaf Morgan ar 3 Mehefin; gwŷs Fairfax ar 7 Awst a ‘llythyr tawel’ yr Ardalydd; morterau dan y Capten Hooper; telerau yn nhŷ Mr Oates; ar 19 Awst gorymdeithiodd tua 500 allan â baneri’n chwifio a drymiau’n curo; rai misoedd yn hwy nag unrhyw garsiwn yn Lloegr; y ceffylau’n bwyta eu penffrwynau.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/368"),
    _src("lr2-phil-conwy", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 375–376",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Conwy, Denbigh, Rhuddlan and Harlech still held out in 1646; Archbishop John Williams had repaired and strengthened Conwy castle ‘entirely at his own expense, as well as the walls of the town’, had ‘spent quite a fortune in the royal cause’, and Conwy became the headquarters of the Royalist clergy, who flocked there from Yorkshire and every part of Wales.",
         "Daliai Conwy, Dinbych, Rhuddlan a Harlech allan yn 1646; roedd yr Archesgob John Williams wedi trwsio a chryfhau castell Conwy a muriau’r dref yn gyfan gwbl ar ei draul ei hun ac wedi gwario ffortiwn yn achos y brenin, a daeth Conwy yn bencadlys clerigwyr Brenhinol o Swydd Efrog a phob rhan o Gymru.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/375"),
    _src("lr2-phil-lastcastles", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 379–380",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Colonel Salesbury sent Eubule Thelwall to tell the king that Denbigh had been closely besieged for months; the king thanked ‘the loyal governor for his constancie’ and promised to remember him; then Salesbury yielded; ‘the two last fortresses in England or Wales which were held for the King, were under the governorship of two brothers’: Sir John Owen at Conwy and Colonel William Owen of Brogyntyn at Harlech, not delivered up before 13 March 1647, ‘and even then only on very honourable conditions’, assisted by Sir Arthur Blayney and Captain William Edwards of Chirk.",
         "Anfonodd y Cyrnol Salesbury Eubule Thelwall at y brenin, a diolchodd y brenin iddo am ei ‘constancie’; yna ildiodd Dinbych; dau frawd oedd yn llywodraethu’r ddwy gaer olaf a ddaliwyd dros y brenin: Syr John Owen yng Nghonwy a’r Cyrnol William Owen o Frogyntyn yn Harlech, nas ildiwyd cyn 13 Mawrth 1647, a hynny ar amodau anrhydeddus iawn, gyda chymorth Syr Arthur Blayney a’r Capten William Edwards o’r Waun.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/379"),
    _src("lr2-phil-cromwell", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 403–410",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Cromwell set out on 3 May 1648 with five regiments, two of horse and three of foot; Poyer said he would be the first man to charge the Ironsides, ‘that if Cromwell had a back of steel and a breast of iron, he durst and would encounter with him’; Pride’s men took Chepstow town, Ewer was left before the castle, and on the 15th Cromwell was at Cardiff; Ewer, with guns from Gloucester, breached the wall on 25 May; Sir Nicholas Kemeys refused to yield unless allowed to march out, and fell in the fray; 120 taken; Flintshire and Denbighshire resolved for Parliament at Wrexham on 9 May, Montgomeryshire by a declaration of 20 May.",
         "Cychwynnodd Cromwell ar 3 Mai 1648 gyda phum catrawd; dywedodd Poyer mai ef fyddai’r cyntaf i ruthro ar yr Ironsides; cipiodd gwŷr Pride dref Cas-gwent, gadawyd Ewer o flaen y castell, ac ar y 15fed roedd Cromwell yng Nghaerdydd; torrodd Ewer fwlch yn y mur ar 25 Mai; gwrthododd Syr Nicholas Kemeys ildio oni châi orymdeithio allan, a syrthiodd yn yr ymladd; daliwyd 120; penderfynodd Sir y Fflint a Sir Ddinbych dros y Senedd yn Wrecsam ar 9 Mai, a Sir Drefaldwyn ar 20 Mai.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/403"),
    _src("lr2-phil-pembroke", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 411–413",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Before Pembroke Cromwell faced men ‘resolved to endure to the uttermost extremity’, ‘very many of them … gentlemen of quality and men thoroughly resolved’; the country ‘miserably exhausted’, the foot’s sustenance ‘but bread and water’; the guns from Gloucester stranded at Berkeley; shells and shot cast ‘in the iron furnaces of the County of Carmarthen’; an assault failed, ‘the ladders were too short, and those within too active’; when the besiegers entered the town Laugharne, recovered from his wounds at St Fagans, came in the rear and forced them out; the garrison took Cromwell’s salute for news from Kent as a sign that Prince Charles and the revolted ships were coming.",
         "O flaen Penfro wynebai Cromwell wŷr penderfynol, ‘llawer iawn ohonynt yn foneddigion o fri’; y wlad wedi’i disbyddu, a bara a dŵr yn unig i’r gwŷr traed; aeth y gynnau o Gaerloyw yn sownd yn Berkeley; bwriwyd pelenni yn ffwrneisi haearn Sir Gaerfyrddin; methodd ymosodiad gan fod yr ysgolion yn rhy fyr; daeth Laugharne, wedi gwella, ar y gwarchaewyr o’r tu ôl; tybiodd y garsiwn fod saliwt Cromwell yn arwydd fod y Tywysog Siarl a’r llongau’n dod.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/411"),
    _src("lr2-phil-glam", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 305–307",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "Glamorgan in 1645: about five thousand assembled and lay in the field at Cefn On, a hill between the Taff and the Rhymney within four miles of Cardiff; asked their cause by the king, they answered ‘for the preservation of their country’, and he said he was for that too; they asked for the English garrison to be removed from Cardiff and a governor and garrison of their own put in, and for £7,000 of arrears demanded by Gerard to be remitted; they held a warrant under the Broad Seal for £800 a month, yet Gerard showed them the king’s hand for £1,600; they sent ten gentlemen and ten countrymen, warning the gentry not to engage them without their consent; at the foot of Cefn On, in the parish of Llanishen, was born Richard Williams alias Cromwell (Phillips calls him great-great-grandfather of Oliver Cromwell; by the line Robert, Sir Henry, Sir Richard he was Oliver’s great-grandfather).",
         "Morgannwg yn 1645: ymgasglodd tua phum mil ar Gefn Onn, rhwng Taf a Rhymni o fewn pedair milltir i Gaerdydd; dywedasant wrth y brenin mai er diogelu eu gwlad yr oeddent; gofynasant am symud y garsiwn Seisnig o Gaerdydd ac am faddau £7,000 o ôl-ddyledion Gerard; roedd ganddynt warant am £800 y mis ond dangosodd Gerard law’r brenin am £1,600; anfonasant ddeg o foneddigion a deg o wŷr gwlad; wrth droed Cefn Onn, ym mhlwyf Llanisien, y ganed Richard Williams alias Cromwell, hen daid Oliver Cromwell.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/305"),
    _src("lr2-phil-pembroke2", "Phillips, 1874", "Phillips, 1874",
         "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I, pp. 414–416",
         "John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874",
         "About 1 July 1648 the guns from Wallingford and Gloucester came down the Severn and were landed at Milford Haven; the besieged had their water cut off and lived on rain water and a little biscuit; Cromwell’s last summons on 10 July asked for an answer within two hours; on 11 July Poyer accepted; Laugharne, Poyer and a few others were left to the mercy of Parliament; those who had always been for the king, among them Sir Charles Kemeys, Sir Henry Stradling and Miles Button, were to go into exile for two years; the rest could go home and the town was not to be plundered; Phillips calls the terms ‘fair and even generous’.",
         "Tua 1 Gorffennaf 1648 daeth y gynnau o Wallingford a Chaerloyw i lawr Hafren a’u glanio yn Aberdaugleddau; torrwyd dŵr y gwarchaeedig a byw a wnaethant ar ddŵr glaw ac ychydig fisgedi; gwŷs olaf Cromwell ar 10 Gorffennaf; ar 11 Gorffennaf derbyniodd Poyer; gadawyd Laugharne, Poyer ac ychydig eraill ar drugaredd y Senedd; roedd y rhai a fu erioed dros y brenin, yn eu plith Syr Charles Kemeys, Syr Henry Stradling a Miles Button, i fynd yn alltud am ddwy flynedd; câi’r lleill fynd adref; telerau ‘teg a hyd yn oed hael’ yn ôl Phillips.",
         url="https://archive.org/details/memoirsofcivilwa01philiala/page/414"),
])
