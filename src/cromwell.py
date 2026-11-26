# Oliver Cromwell's Welsh roots (story-cromwell-welsh-roots.html, /en/long-reads/cromwell-welsh-roots,
# /cy/erthyglau/gwreiddiau-cymreig-cromwell). Ifan asked, 26 November 2026: "Oliver Cromwell's Welsh roots and include
# about his surname. 10 minutes plus, flows and reads like a book. Add pictures if you can".
# features.py adds STORY to the long reads, build.py adds REFS to refs.REFS, cites.py adds CITES.
# Sources read November 2026 (no Wikipedia):
#  - R. B. Merriman, Life and Letters of Thomas Cromwell (1902), vol. 1, ch. 1 and 3: Walter Cromwell alias Smyth of
#    Putney, the Cromwells from Norwell (Notts); Katherine (b. c.1477) married "a young Welshman named Morgan Williams,
#    whose family had come to Putney from Llanishen in Glamorganshire"; John Williams, steward to Lord Scales; the 1529
#    will naming nephew Richard, servant of the Marquess of Dorset; Richard's monastic lands incl. Neath Abbey.
#  - Mark Noble, Memoirs of the Protectoral-House of Cromwell (1787), vol. 1: the pedigree (Gloddian, Gwaethfoed, Ieuan ap
#    Morgan of the New Church near Cardiff), Richard born at Llanishen, grants "Williams alias Cromwell" by 1538, the
#    family writing "Williams, alias Cromwell" into the 1600s, the ap names, the May 1540 jousts, Fuller's diamond story.
#    (Noble's slighting words about early Wales are not used.)
#  - Lloyd Bowen, 'Oliver Cromwell (alias Williams) and Wales' (2009), as reported in Cromwelliana 2023: Morgan a small
#    freeholder of Whitchurch; William ap Evan servant of Jasper Tudor; the 1602 pedigree and Hinchingbrooke heraldry;
#    Oliver ALWAYS SIGNED "Oliver Cromwell" but legal documents (marriage bond, August 1620) say "alias Williams";
#    the Protector's arms (silver lion, lion and dragon supporters), seal and funeral; the two visits; the 1642 petitions;
#    the 1648 lands; Philip Jones, Walter Cradock, John Ellis, Morgan Llwyd.
#  Correction to the brief: Oliver did not sign himself "alias Williams"; the documents named him so.

from person_long_common import src as _src
from refs import P as _P, B as _B, W as _W
from cromwell_en import PEN
from cromwell_cy import PCY

_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (src/pictures.py EXTRA / PAGE)
TOP = "Oliver Cromwell by Samuel Cooper.jpg"
TOP_CREDIT = ("After Samuel Cooper, original of 1656", "Public domain", _PD[1],
              "Oliver Cromwell, Lord Protector, after the portrait by Samuel Cooper of 1656",
              "Oliver Cromwell, yr Arglwydd Amddiffynnydd, ar ôl portread Samuel Cooper o 1656")

FIGS = {
    "llanishen": _f("St Isans Church, Llanishen.jpg", "John Lord", _SA2,
                    "St Isan’s church, Llanishen, north of Cardiff: the parish where Richard Williams, later Sir Richard Cromwell, was born",
                    "Eglwys Sant Isan, Llanisien, i’r gogledd o Gaerdydd: y plwyf lle ganed Richard Williams, Syr Richard Cromwell yn ddiweddarach", 640, 480),
    "thomas": _f("Thomas Cromwell, Earl of Essex by Hans Holbein the Younger.jpg", "After Hans Holbein the Younger, 16th century", _PD,
                 "Thomas Cromwell, Earl of Essex, uncle of Richard Williams, after Holbein",
                 "Thomas Cromwell, Iarll Essex, ewythr Richard Williams, ar ôl Holbein", 600, 804),
    "neath": "holy-neath-abbey",
    "hinch": _f("North front of Hinchinbrook.jpg", "Mark Noble, Memoirs of the Protectoral-House of Cromwell, 1787", _PD,
                "The north front of Hinchingbrooke, home of Sir Henry Williams alias Cromwell, Oliver’s grandfather, from Noble’s Memoirs of 1787",
                "Ffrynt gogleddol Hinchingbrooke, cartref Syr Henry Williams alias Cromwell, taid Oliver, o Gofiannau Noble, 1787", 555, 332),
    "walker": _f("Oliver Cromwell by Robert Walker.jpg", "Robert Walker, 1649", _PD,
                 "Oliver Cromwell in armour, painted by Robert Walker in 1649",
                 "Oliver Cromwell mewn arfwisg, wedi’i baentio gan Robert Walker yn 1649", 800, 994),
    "pembroke": "place-penfro",
}

STORY = dict(id="cromwell-welsh-roots", era="tudor", art="book", mins=14, figs=FIGS,
  people=["jasper-tudor", "john-price", "rowland-laugharne", "john-poyer", "morgan-llwyd"],
  places=["penfro"],
  events=["The Propagation Act"],
  links=[("story-civil-war.html", "The Civil War in Wales, 1642–1660", "Y Rhyfel Cartref yng Nghymru, 1642–1660"),
         ("story-second-war.html", "The second war of 1648", "Ail ryfel 1648"),
         ("battle-the-siege-of-pembroke-1648.html", "The siege of Pembroke, 1648", "Gwarchae Penfro, 1648"),
         ("story-laws-in-wales-acts.html", "Law and union: the Laws in Wales Acts", "Cyfraith ac uno: y Deddfau Uno"),
         ("person-jasper-tudor.html", "Jasper Tudor", "Siasbar Tudur"),
         ("person-john-price.html", "Sir John Price of Brecon", "Syr John Price o Aberhonddu"),
         ("place-neathabbey.html", "Neath Abbey", "Abaty Nedd"),
         ("story-welsh-presidents.html", "The presidents of America with Welsh roots", "Arlywyddion America o dras Gymreig")],
  en="Oliver Cromwell’s Welsh roots: the Williams family of Glamorgan",
  cy="Gwreiddiau Cymreig Oliver Cromwell: teulu Williams o Forgannwg",
  sumEn="Oliver Cromwell’s real family name was Williams. His great-great-grandfather was Morgan ap William of Llanishen and Whitchurch, north of Cardiff, who married Thomas Cromwell’s sister. How ap William became Williams and then Cromwell, and why the lawyers still wrote ‘Oliver Cromwell alias Williams’ in 1620.",
  sumCy="Williams oedd gwir enw teulu Oliver Cromwell. Ei hen hen daid oedd Morgan ap William o Lanisien a’r Eglwys Newydd, i’r gogledd o Gaerdydd, a briododd chwaer Thomas Cromwell. Sut y daeth enw Cymreig yn Cromwell, a pham yr ysgrifennai’r cyfreithwyr ‘Oliver Cromwell alias Williams’ o hyd yn 1620.",
  pEn=PEN, pCy=PCY,
)

CITES = {
    "ocw-merriman": _src("Merriman, Thomas Cromwell, 1902", "Merriman, Thomas Cromwell, 1902", "Life and Letters of Thomas Cromwell, vol. 1",
        "Roger Bigelow Merriman, Clarendon Press, Oxford, 1902", "Roger Bigelow Merriman, Clarendon Press, Rhydychen, 1902",
        "From the Putney and Wimbledon court rolls: Walter Cromwell alias Smyth, blacksmith, fuller and brewer, of a family from Norwell in Nottinghamshire; his elder daughter Katherine ‘married a young Welshman named Morgan Williams, whose family had come to Putney from Llanishen in Glamorganshire’; Morgan’s brother John, steward to Lord Scales; Thomas Cromwell’s will of 1529 naming his nephew Richard; Sir Richard’s abbey lands, including Neath Abbey.",
        "O roliau llys Putney a Wimbledon: Walter Cromwell alias Smyth, gof, pannwr a bragwr, o deulu o Norwell yn swydd Nottingham; priododd ei ferch hynaf Katherine ‘a young Welshman named Morgan Williams, whose family had come to Putney from Llanishen in Glamorganshire’; John, brawd Morgan, stiward yr Arglwydd Scales; ewyllys Thomas Cromwell yn 1529 yn enwi ei nai Richard; tiroedd abatai Syr Richard, gan gynnwys Abaty Nedd.",
        "https://archive.org/details/lifelettersoftho01merruoft"),
    "ocw-noble": _src("Noble, Protectoral-House of Cromwell, 1787", "Noble, Protectoral-House of Cromwell, 1787", "Memoirs of the Protectoral-House of Cromwell, vol. 1",
        "Mark Noble, third edition, London, 1787", "Mark Noble, trydydd argraffiad, Llundain, 1787",
        "The family pedigree from Gloddian and Gwaethfoed; Ieuan ap Morgan of the New Church near Cardiff; Sir Richard Williams alias Cromwell born at Llanishen; the ap names; grants to him as ‘Williams, alias Cromwell’ by 1538, and the family writing themselves so ‘in almost all their deeds and wills’ into the 1600s; the jousts of May 1540 and Henry VIII’s ‘my diamond’, from Fuller.",
        "Ach y teulu o Gloddian a Gwaethfoed; Ieuan ap Morgan o’r Eglwys Newydd ger Caerdydd; Syr Richard Williams alias Cromwell wedi’i eni yn Llanisien; yr enwau ap; grantiau iddo fel ‘Williams, alias Cromwell’ erbyn 1538, a’r teulu’n ysgrifennu felly ‘in almost all their deeds and wills’ hyd at y 1600au; twrnameint Mai 1540 a ‘my diamond’ Harri VIII, o Fuller.",
        "https://archive.org/details/bim_eighteenth-century_memoirs-of-the-protector_noble-mark_1787_1"),
    "ocw-bowen": _src("Bowen, Cromwell (alias Williams) and Wales, 2009", "Bowen, Cromwell (alias Williams) and Wales, 2009", "Oliver Cromwell (alias Williams) and Wales",
        "Lloyd Bowen, in Patrick Little (ed.), Oliver Cromwell: New Perspectives, Palgrave Macmillan, 2009, pp. 168–94", "Lloyd Bowen, yn Patrick Little (gol.), Oliver Cromwell: New Perspectives, Palgrave Macmillan, 2009, tt. 168–94",
        "The fullest study of Cromwell’s Welsh descent and his dealings with Wales: Morgan Williams of Whitchurch, the Hinchingbrooke pedigree and heraldry, ‘Oliver Cromwell alias Williams’ in legal documents, the Protector’s arms, and religion in Wales.",
        "Yr astudiaeth lawnaf o dras Gymreig Cromwell a’i ymwneud â Chymru: Morgan Williams o’r Eglwys Newydd, ach a herodraeth Hinchingbrooke, ‘Oliver Cromwell alias Williams’ mewn dogfennau cyfreithiol, arfau’r Amddiffynnydd, a chrefydd yng Nghymru.",
        None),
    "ocw-cromwelliana": _src("Cromwelliana, 2023", "Cromwelliana, 2023", "A Nation under Siege: Wales and the Welsh in the Civil Wars of the 1640s – overview",
        "Cromwelliana: The Journal of the Cromwell Association, 2023, pp. 21–24 (Lloyd Bowen’s talk) and p. 79", "Cromwelliana: Cylchgrawn Cymdeithas Cromwell, 2023, tt. 21–24 (darlith Lloyd Bowen) a t. 79",
        "Morgan Williams ‘a small freeholder from Whitchurch near Cardiff’, son of William ap Evan, a servant of Jasper Tudor; the 1602 pedigree to Gwaethfoed and Gloddian; Oliver ‘only ever signed himself “Oliver Cromwell”’ but was ‘Oliver Cromwell alias Williams’ in legal documents such as his marriage bond of August 1620; the lion and dragon; the 1642 petitions, the 1648 lands, Philip Jones and Walter Cradock.",
        "Morgan Williams ‘a small freeholder from Whitchurch near Cardiff’, mab William ap Evan, gwas i Siasbar Tudur; ach 1602 at Waethfoed a Gloddian; llofnodai Oliver ‘Oliver Cromwell’ bob amser ond roedd yn ‘Oliver Cromwell alias Williams’ mewn dogfennau cyfreithiol megis ei fond priodas ym mis Awst 1620; y llew a’r ddraig; deisebau 1642, tiroedd 1648, Philip Jones a Walter Cradock.",
        "https://www.olivercromwell.org/wordpress/wp-content/uploads/2023/07/Cromwelliana%202023.pdf"),
}

REFS = {
    "cromwell-welsh-roots": dict(dwb=["john-price", "morgan-llwyd", "john-poyer"], items=[
        (_P, "Mark Noble", "Memoirs of the Protectoral-House of Cromwell", "third edition, London, 1787",
         "The old history of the Cromwell family, with the Welsh pedigree and the Williams alias Cromwell papers.",
         "Hen hanes teulu Cromwell, gyda’r ach Gymreig a phapurau Williams alias Cromwell.",
         "https://archive.org/details/bim_eighteenth-century_memoirs-of-the-protector_noble-mark_1787_1"),
        (_B, "Roger Bigelow Merriman", "Life and Letters of Thomas Cromwell", "Clarendon Press, Oxford, 1902",
         "Thomas Cromwell’s family from the Putney court rolls, and his sister’s marriage to Morgan Williams.",
         "Teulu Thomas Cromwell o roliau llys Putney, a phriodas ei chwaer â Morgan Williams.",
         "https://archive.org/details/lifelettersoftho01merruoft"),
        (_B, "Lloyd Bowen", "‘Oliver Cromwell (alias Williams) and Wales’, in Patrick Little (ed.), Oliver Cromwell: New Perspectives", "Palgrave Macmillan, 2009",
         "The fullest study of Cromwell’s Welsh roots and his dealings with Wales.",
         "Yr astudiaeth lawnaf o wreiddiau Cymreig Cromwell a’i ymwneud â Chymru."),
        (_B, "Lloyd Bowen", "John Poyer, the Civil Wars in Pembrokeshire and the British Revolutions", "University of Wales Press, Cardiff, 2020",
         "Pembroke in 1648, when Cromwell came to Wales as a soldier.",
         "Penfro yn 1648, pan ddaeth Cromwell i Gymru fel milwr."),
        (_W, "The Cromwell Association", "Cromwelliana 2023: Wales and the Welsh in the Civil Wars", "olivercromwell.org",
         "Reports of a day of talks on Wales and the Civil Wars, including Cromwell’s Welsh ancestry.",
         "Adroddiadau am ddiwrnod o ddarlithoedd ar Gymru a’r Rhyfeloedd Cartref, gan gynnwys tras Gymreig Cromwell.",
         "https://www.olivercromwell.org/wordpress/wp-content/uploads/2023/07/Cromwelliana%202023.pdf")]),
}
