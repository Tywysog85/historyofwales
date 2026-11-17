"""The old Welsh texts (src/welshtexts.py), part ten: the law books of Hywel Dda, one page for each. The three families
of the Welsh lawbooks (Llyfr Iorwerth of Gwynedd, Llyfr Blegywryd of Dyfed, Llyfr Cyfnerth of the borders), Llyfr
Colan and its book of cases, the Latin lawbooks, and four parts that were copied and used on their own: the Judges'
Test Book with the Three Columns of Law, the worth of wild and tame, the law of women, and the later collections that
Aneurin Owen called the Anomalous Laws. The Welsh and the Latin are quoted from Aneurin Owen, Ancient Laws and
Institutes of Wales (1841, read on archive.org) in its own spelling; every translation is the site's own, and
quotations stay short. src/laws.py is the long guide to the law itself; these pages are about the books.
"""
from person_long_common import wp, src
from poembox import poem
from refs import P, B, W


def _cy(title, slug, note_en, note_cy):
    return src("Wicipedia", "Wicipedia", title, "Welsh Wikipedia", "Wicipedia Cymraeg", note_en, note_cy,
               "https://cy.wikipedia.org/wiki/" + slug, lang="cy")


_OWEN_URL = "https://archive.org/details/bub_gb_4_qi_6p1ZucC"


def _owen(title, note_en, note_cy):
    return src("Owen 1841", "Owen 1841", title, "Aneurin Owen, Ancient Laws and Institutes of Wales, 1841",
               "Aneurin Owen, Ancient Laws and Institutes of Wales, 1841", note_en, note_cy, _OWEN_URL, lang="cy")


def _mw(title, lines, tr_en, tr_cy, where):
    """A quotation from a Welsh lawbook."""
    return poem(title, lines, tr_en, tr_cy, where, _OWEN_URL,
                key=("The Welsh of the lawbook, then its meaning", "Cymraeg y llyfr cyfraith, yna’r ystyr"))


def _la(title, lines, tr_en, tr_cy, where):
    """A quotation from a Latin lawbook, marked as Latin."""
    return poem(title, lines, tr_en, tr_cy, where, _OWEN_URL,
                key=("The Latin of the lawbook, then its meaning", "Lladin y llyfr cyfraith, yna’r ystyr")).replace(
        '<span class="pb-o" lang="cy">', '<span class="pb-o" lang="la">')


CITES = {
    "lb-owen-ven": _owen("The Venedotian Code", "Llyfr Iorwerth, printed with an English translation as the Venedotian Code.",
                         "Llyfr Iorwerth, wedi’i argraffu gyda chyfieithiad Saesneg fel y Venedotian Code."),
    "lb-owen-dim": _owen("The Dimetian Code", "Llyfr Blegywryd, printed with an English translation as the Dimetian Code.",
                         "Llyfr Blegywryd, wedi’i argraffu gyda chyfieithiad Saesneg fel y Dimetian Code."),
    "lb-owen-gwe": _owen("The Gwentian Code", "Llyfr Cyfnerth, printed with an English translation as the Gwentian Code.",
                         "Llyfr Cyfnerth, wedi’i argraffu gyda chyfieithiad Saesneg fel y Gwentian Code."),
    "lb-owen-anom": _owen("Anomalous Laws", "The later law collections, printed with an English translation.",
                          "Y casgliadau cyfraith diweddarach, wedi’u hargraffu gyda chyfieithiad Saesneg."),
    "lb-owen-lat": _owen("Leges Wallicae", "The Latin lawbooks, printed in full.", "Y llyfrau cyfraith Lladin, wedi’u hargraffu’n llawn."),
    "lb-wade": src("Wade-Evans 1909", "Wade-Evans 1909", "Welsh Medieval Law", "A. W. Wade-Evans, Welsh Medieval Law, 1909",
                   "A. W. Wade-Evans, Welsh Medieval Law, 1909", "Llyfr Cyfnerth from Harleian MS 4353, with an English translation.",
                   "Llyfr Cyfnerth o Lawysgrif Harley 4353, gyda chyfieithiad Saesneg.", "https://archive.org/details/welshmedievallaw00howeuoft"),
    "lb-iorwerth-wici": _cy("Llyfr Iorwerth", "Llyfr_Iorwerth", "The lawbook of Gwynedd, its marks and its manuscripts.",
                            "Llyfr cyfraith Gwynedd, ei nodweddion a’i lawysgrifau."),
    "lb-blegywryd-wici": _cy("Llyfr Blegywryd", "Llyfr_Blegywryd", "The lawbook of Dyfed, Blegywryd and Dinefwr.",
                             "Llyfr cyfraith Dyfed, Blegywryd a Dinefwr."),
    "lb-cyfnerth-wici": _cy("Llyfr Cyfnerth", "Llyfr_Cyfnerth", "The oldest family of the lawbooks, named after Cyfnerth son of Morgeneu.",
                            "Teulu hynaf y llyfrau cyfraith, a enwyd ar ôl Cyfnerth fab Morgeneu."),
    "lb-colan-wici": _cy("Llyfr Colan", "Llyfr_Colan", "Peniarth 30, its revised Iorwerth text and its Damweiniau.",
                         "Peniarth 30, ei destun Iorwerth diwygiedig a’i Ddamweiniau."),
    "lb-chirk-wici": _cy("Y Llyfr Du o’r Waun", "Y_Llyfr_Du_o%27r_Waun", "The Black Book of Chirk, the oldest copy of the law in Welsh.",
                         "Llyfr Du’r Waun, y copi hynaf o’r gyfraith yn Gymraeg."),
    "lb-chirk-wiki": wp("Black Book of Chirk", "Black_Book_of_Chirk", "Peniarth 29, written in Gwynedd in the 1200s.",
                        "Peniarth 29, a ysgrifennwyd yng Ngwynedd yn y 1200au."),
    "lb-pen28-wici": _cy("Peniarth 28", "Peniarth_28", "The Latin lawbook with its little pictures, and its journey to Canterbury.",
                         "Y llyfr cyfraith Lladin â’i luniau bach, a’i daith i Gaergaint."),
    "lb-pen28-wiki": wp("Peniarth 28", "Peniarth_28", "The illustrated Latin lawbook of the later 1200s.", "Y llyfr cyfraith Lladin darluniadol o ail hanner y 1200au."),
    "lb-colofn-wici": _cy("Tair Colofn Cyfraith", "Tair_Colofn_Cyfraith", "The Three Columns of Law: killing, theft and fire.",
                          "Tair Colofn Cyfraith: galanas, lladrad a thân."),
    "lb-cyfraith-wici": _cy("Cyfraith Hywel", "Cyfraith_Hywel", "The law of Hywel, its books and its history.", "Cyfraith Hywel, ei llyfrau a’i hanes."),
    "lb-welshlaw-wiki": wp("Welsh law", "Welsh_law", "The native law of Wales, from Hywel Dda to the Acts of Union.",
                           "Cyfraith frodorol Cymru, o Hywel Dda hyd y Deddfau Uno."),
    "lb-owen-wici": _cy("Aneurin Owen", "Aneurin_Owen", "The scholar who first printed the lawbooks, in 1841, and sorted them into three families.",
                        "Yr ysgolhaig a argraffodd y llyfrau cyfraith gyntaf, yn 1841, a’u didoli’n dri theulu."),
}

FIGS = {
    "lb-iorwerth-books": _mw(("The books Iorwerth gathered", "Y llyfrau a gasglodd Iorwerth"),
                             ["A’r llyvyr hwn a gynullws Yorwerth vap Madavc", "o lyvyr Kyvnerth vap Morgenev,", "ac o lyvyr Goronwy vap Moreydyc,",
                              "a hen lyvyr y Ty Gwyn"],
                             ["And this book Iorwerth son of Madog gathered", "from the book of Cyfnerth son of Morgeneu,", "and from the book of Goronwy son of Moreiddig,",
                              "and the old book of the White House."],
                             ["A’r llyfr hwn a gasglodd Iorwerth fab Madog", "o lyfr Cyfnerth fab Morgeneu,", "ac o lyfr Goronwy fab Moreiddig,",
                              "a hen lyfr y Tŷ Gwyn."],
                             ("Llyfr Iorwerth, the Judges’ Test Book", "Llyfr Iorwerth, Llyfr Prawf Ynad")),
    "lb-iorwerth-bard": _mw(("The Monarchy of Britain", "Unbeiniaeth Prydain"),
                            ["Ac enteu a dely, pan ranhont er anreyth,", "kanu Unbeynyaeth Prydeyn udunt."],
                            ["And when they share out the spoil,", "he is to sing to them the Monarchy of Britain."],
                            ["Ac wrth iddynt rannu’r ysbail,", "dylai yntau ganu Unbeiniaeth Prydain iddynt."],
                            ("Llyfr Iorwerth, the bard of the war band", "Llyfr Iorwerth, bardd teulu")),
    "lb-blegywryd-saw": _mw(("Hywel saw the Welsh misusing the laws", "Gwelodd Hywel y Cymry’n camarfer y cyfreithiau"),
                            ["Hywel Da, o rat Duw, mab Kadell,", "brenhin Kymry oll, a welas y Gymry", "yn camaruer o’r kyfreitheu a’r deuodeu"],
                            ["Hywel Dda, by the grace of God, son of Cadell,", "king of all Wales, saw the Welsh", "misusing the laws and the customs."],
                            ["Gwelodd Hywel Dda, trwy ras Duw, fab Cadell,", "brenin Cymru oll, y Cymry", "yn camarfer y cyfreithiau a’r arferion."],
                            ("Llyfr Blegywryd, the opening", "Llyfr Blegywryd, yr agoriad")),
    "lb-blegywryd-house": _mw(("A house of white rods", "Tŷ o wiail gwynion"),
                              ["Y ty hwnnw a beris ef y adeilat", "o wyeil gwynnyon yn llety idaw", "wrth hela pan delei y Dyuet;", "ac wrth hynny y gelwit ef y Ty Gwyn."],
                              ["That house he had built", "of white rods, as a lodge for himself", "for hunting when he came to Dyfed;", "and so it was called the White House."],
                              ["Y tŷ hwnnw a barodd ef ei adeiladu", "o wiail gwynion yn llety iddo", "i hela pan ddeuai i Ddyfed;", "ac felly y’i gelwid y Tŷ Gwyn."],
                              ("Llyfr Blegywryd, the opening", "Llyfr Blegywryd, yr agoriad")),
    "lb-cyfnerth-curse": _mw(("The curse on the lawbreaker", "Y felltith ar y torrwr cyfraith"),
                             ["dodi emelldith Duw, ac vn y gynnulleitua honno,", "ac vn Gymry benbaladyr,", "ar y neb a torhei y kyfreitheu hynny."],
                             ["they laid the curse of God, and of that gathering,", "and of all Wales from end to end,", "on anyone who should break those laws."],
                             ["gosod melltith Duw, a melltith y gynulleidfa honno,", "a melltith Cymru benbaladr,", "ar y neb a dorrai’r cyfreithiau hynny."],
                             ("Llyfr Cyfnerth, the opening", "Llyfr Cyfnerth, yr agoriad")),
    "lb-latin-lent": _la(("Forty days on bread and water", "Deugain niwrnod ar fara a dŵr"),
                         ["ad locum qui dicitur Ty Gwyn ar Taf,", "et ibi demorati sunt xl diebus", "et xl noctibus in pane et aqua"],
                         ["to the place called Ty Gwyn ar Daf,", "and there they stayed forty days", "and forty nights on bread and water."],
                         ["i’r lle a elwir Tŷ Gwyn ar Daf,", "ac yno yr arosasant ddeugain niwrnod", "a deugain nos ar fara a dŵr."],
                         ("Leges Wallicae, the prologue", "Leges Wallicae, y rhagair")),
    "lb-latin-court": _la(("Twenty-four officers", "Pedwar swyddog ar hugain"),
                          ["A curia sua rex sumpsit exordium,", "disponens in ea xxiiii ministros officiales,", "quorum primus est Penteylu"],
                          ["The king made his beginning with his court,", "setting in it twenty-four officers,", "of whom the first is the penteulu, the captain of the war band."],
                          ["Dechreuodd y brenin gyda’i lys,", "gan osod ynddo bedwar swyddog ar hugain,", "a’r cyntaf ohonynt yw’r penteulu."],
                          ("Leges Wallicae, the first book", "Leges Wallicae, y llyfr cyntaf")),
    "lb-prawf-name": _mw(("The Test Book", "Y Llyfr Prawf"),
                         ["A’r llyvyr hwn a elwyr e Llyvyr Prawf,", "sef yw hynny, teyr kolovyn kyvreyth", "a gwerth gwyllt a dof", "ac a perthyn ar hynny."],
                         ["And this book is called the Test Book,", "that is, the three columns of law,", "and the worth of wild and tame,", "and all that belongs to them."],
                         ["A’r llyfr hwn a elwir y Llyfr Prawf,", "sef yw hynny, tair colofn cyfraith", "a gwerth gwyllt a dof", "a’r hyn a berthyn iddynt."],
                         ("Llyfr Iorwerth, the Judges’ Test Book", "Llyfr Iorwerth, Llyfr Prawf Ynad")),
    "lb-prawf-tongue": _mw(("The red tongue", "Y tafod rhudd"),
                           ["Nau afeyth galanas.", "Kyntaw yw onadunt, menegi y dyn a ladher", "yr dyn a’y lladho;", "a hwnnw a elwyr yn tavawt rud."],
                           ["The nine accessories of killing.", "The first of them is to point out the man to be killed", "to the man who will kill him;",
                            "and that is called a red tongue."],
                           ["Naw affaith galanas.", "Y cyntaf ohonynt yw dangos y dyn a leddir", "i’r dyn a’i lladd;", "a gelwir hynny yn dafod rhudd."],
                           ("Llyfr Iorwerth, the first column of law", "Llyfr Iorwerth, colofn gyntaf y gyfraith")),
    "lb-cat-worth": _mw(("The worth of a cat", "Gwerth cath"),
                        ["Guerth keneu cath o’r nos y ganer", "hyt yny agoro y lygeit, keinhauc kyfreith;", "ac o hynny hyt yny ladho llygot, duy geinhauc kyfreith;",
                         "a guedy y lladho llygot, pedeyr keinhauc kyfreith."],
                        ["The worth of a kitten, from the night it is born", "until it opens its eyes, a legal penny;", "and from then until it kills mice, two legal pence;",
                         "and once it kills mice, four legal pence."],
                        ["Gwerth cath fach o’r nos y genir hi", "hyd nes yr agoro ei llygaid, ceiniog gyfreithiol;", "ac o hynny hyd nes y lladdo lygod, dwy geiniog gyfreithiol;",
                         "ac wedi iddi ladd llygod, pedair ceiniog gyfreithiol."],
                        ("Llyfr Iorwerth, the worth of wild and tame", "Llyfr Iorwerth, gwerth gwyllt a dof")),
    "lb-old-cat": _mw(("The cat and the heap of wheat", "Y gath a’r twr gwenith"),
                      ["Gwerth cath herwyd hen gyfreith:", "y daly herwyd blaen y llosgwrn,", "a’e thrwyn ar lawr gwastat,", "a dineu grawn gwenith yn y chylch",
                       "yny gudyo blaen y llosgwrn."],
                      ["The worth of a cat by the old law:", "she is held up by the tip of her tail,", "with her nose on a level floor,", "and wheat grain is poured around her",
                       "until it hides the tip of her tail."],
                      ["Gwerth cath yn ôl yr hen gyfraith:", "ei dal gerfydd blaen ei chynffon,", "a’i thrwyn ar lawr gwastad,", "a thywallt grawn gwenith o’i chwmpas",
                       "nes y cuddio flaen ei chynffon."],
                      ("The later law collections", "Y casgliadau cyfraith diweddarach")),
}

_OWEN_KEPT = ("Many manuscripts; printed by Aneurin Owen, 1841", "Llawer o lawysgrifau; argraffwyd gan Aneurin Owen, 1841")

TEXTS = [
    dict(id="llyfr-iorwerth", en="The Book of Iorwerth", cy="Llyfr Iorwerth", date="Made in the early 1200s", dateCy="Fe’i lluniwyd ar ddechrau’r 1200au", era="medieval",
         sumEn="The lawbook of Gwynedd in the age of Llywelyn the Great, the fullest and most carefully ordered of the Welsh lawbooks, with its court of Aberffraw and its Judges’ Test Book.",
         sumCy="Llyfr cyfraith Gwynedd yn oes Llywelyn Fawr, y llawnaf a’r mwyaf trefnus o lyfrau cyfraith Cymru, â’i lys yn Aberffraw a’i Lyfr Prawf Ynad.",
         kept=("The Black Book of Chirk and about 25 other manuscripts", "Llyfr Du’r Waun a thua 25 o lawysgrifau eraill"), pic="c:ChirkCodex.png"),
    dict(id="llyfr-blegywryd", en="The Book of Blegywryd", cy="Llyfr Blegywryd", date="Copied from the later 1200s", dateCy="Copïwyd o ddiwedd y 1200au", era="medieval",
         sumEn="The lawbook of Dyfed and Deheubarth, named after Master Blegywryd, the scholar who wrote down the law for Hywel Dda at the White House on the Taf.",
         sumCy="Llyfr cyfraith Dyfed a Deheubarth, a enwyd ar ôl Meistr Blegywryd, yr ysgolhaig a ysgrifennodd y gyfraith i Hywel Dda yn y Tŷ Gwyn ar Daf.",
         kept=_OWEN_KEPT, pic="c:Boston Welsh Law Ms (f.6.v).jpg"),
    dict(id="llyfr-cyfnerth", en="The Book of Cyfnerth", cy="Llyfr Cyfnerth", date="Taking shape in the later 1100s", dateCy="Yn cymryd ffurf yn niwedd y 1100au", era="medieval",
         sumEn="The oldest family of the Welsh lawbooks, from the borderlands between the Wye and the Severn, named after Cyfnerth son of Morgeneu.",
         sumCy="Teulu hynaf llyfrau cyfraith Cymru, o’r gororau rhwng Gwy a Hafren, a enwyd ar ôl Cyfnerth fab Morgeneu.",
         kept=("Several manuscripts, among them Harleian MS 4353", "Sawl llawysgrif, yn eu plith Llawysgrif Harley 4353"), pic="g:trea-laws-hywel"),
    dict(id="llyfr-colan", en="The Book of Colan", cy="Llyfr Colan", date="Written in the later 1200s", dateCy="Ysgrifennwyd yn niwedd y 1200au", era="medieval",
         sumEn="A Gwynedd lawyer’s own reworking of the Book of Iorwerth, kept in Peniarth 30, with its book of cases, the Damweiniau.",
         sumCy="Diweddariad cyfreithiwr o Wynedd ei hun o Lyfr Iorwerth, a gadwyd yn Peniarth 30, gyda’i lyfr achosion, y Damweiniau.",
         kept=("Peniarth MS 30, National Library of Wales", "Llawysgrif Peniarth 30, Llyfrgell Genedlaethol Cymru"), pic="g:place-aberffraw"),
    dict(id="leges-wallicae", en="The Latin lawbooks", cy="Y llyfrau cyfraith Lladin", date="Written from the 1200s", dateCy="Ysgrifennwyd o’r 1200au ymlaen", era="medieval",
         sumEn="The law of Hywel in Latin, for churchmen and for courts beyond Wales: five versions, one of them in Peniarth 28 with its little pictures of the king and his court.",
         sumCy="Cyfraith Hywel yn Lladin, i wŷr eglwysig ac i lysoedd y tu hwnt i Gymru: pum fersiwn, ac un ohonynt yn Peniarth 28 â’i luniau bach o’r brenin a’i lys.",
         kept=("Peniarth 28 and four other manuscripts", "Peniarth 28 a phedair llawysgrif arall"), pic="c:Laws of Hywel Dda (f.1.v) King Hywel cropped.jpg"),
    dict(id="llyfr-prawf", en="The Judges’ Test Book", cy="Llyfr Prawf Ynad", date="Part of the lawbooks from the 1200s", dateCy="Rhan o’r llyfrau cyfraith o’r 1200au", era="medieval",
         sumEn="What a man had to know before he could sit as a judge in Gwynedd: the Three Columns of Law, on killing, theft and fire, and the worth of wild and tame.",
         sumCy="Yr hyn yr oedd yn rhaid i ŵr ei wybod cyn y gallai eistedd yn ynad yng Ngwynedd: Tair Colofn Cyfraith, ar alanas, lladrad a thân, a gwerth gwyllt a dof.",
         kept=_OWEN_KEPT, pic="c:Laws of Hywel Dda (f.4.r) Judge & Hawker.jpg"),
    dict(id="gwerth-gwyllt-a-dof", en="The worth of wild and tame", cy="Gwerth gwyllt a dof", date="Part of the lawbooks from the 1200s", dateCy="Rhan o’r llyfrau cyfraith o’r 1200au", era="medieval",
         sumEn="The price of every animal, from a kitten to a stallion, and of every tree and tool, with the qualities each one had to have.",
         sumCy="Pris pob anifail, o gath fach i farch, a phob coeden ac arf, gyda’r rhinweddau yr oedd yn rhaid i bob un eu cael.",
         kept=_OWEN_KEPT, pic="g:person-hywel-dda"),
    dict(id="cyfraith-y-gwragedd", en="The law of women", cy="Cyfraith y gwragedd", date="Part of the lawbooks from the 1200s", dateCy="Rhan o’r llyfrau cyfraith o’r 1200au", era="medieval",
         sumEn="The tractate on marriage and women’s property that every family of the lawbooks keeps: the cowyll, the agweddi, and the equal division after seven years.",
         sumCy="Y traethawd ar briodas ac eiddo gwragedd a geir ym mhob teulu o’r llyfrau cyfraith: y cowyll, yr agweddi, a’r rhannu cyfartal wedi saith mlynedd.",
         kept=_OWEN_KEPT, pic="g:place-dinefwr"),
    dict(id="hen-gyfreithiau", en="The later law collections", cy="Y casgliadau cyfraith diweddarach", date="Copied in the 1300s and 1400s", dateCy="Copïwyd yn y 1300au a’r 1400au", era="glyndwr",
         sumEn="The cases, triads and notes that Welsh lawyers went on adding to their books for two centuries after 1282, printed by Aneurin Owen as the Anomalous Laws.",
         sumCy="Yr achosion, y trioedd a’r nodiadau a ychwanegodd cyfreithwyr Cymru at eu llyfrau am ddwy ganrif wedi 1282, a argraffwyd gan Aneurin Owen fel yr Anomalous Laws.",
         kept=_OWEN_KEPT, pic="g:anci-llys-rhosyr"),
]

PAGES = {}

PAGES["llyfr-iorwerth"] = dict(pEn=[
    "|| Family | the lawbooks of Gwynedd",
    "|| Shaped by | Iorwerth ap Madog, a lawyer of Gwynedd, in the early 1200s",
    "|| Oldest copy | the Black Book of Chirk, about 1250",
    "Llyfr Iorwerth is the name scholars give to the law of Hywel as it was written in Gwynedd in the age of the princes. Tradition says it was edited by Iorwerth ap Madog ap Rhahawd, of a family of lawyers who held land in Gwynedd, in the time of Llywelyn the Great. It is the fullest and the best ordered of the three families of the Welsh lawbooks, and about twenty-five manuscripts of it survive. Aneurin Owen printed it in 1841 and called it the Venedotian Code.[[cite:lb-iorwerth-wici,lb-owen-ven]]",
    "## The law of Aberffraw",
    "The book puts the king of Aberffraw, the prince of Gwynedd, above every other king in Wales, and it keeps old stories of the men of Gwynedd, of Maelgwn Gwynedd and of the privileges of the men of Arfon. Scholars see in this the growing strength of Gwynedd and the ambition of its princes to lead all Wales.[[cite:lb-iorwerth-wici]]",
    "## The king’s court",
    "Iorwerth begins with the king’s court and its officers, each with his land, his place in the hall, his clothes and his dues. The chaired poet sang first when a song was wanted, one song to God and one to the king. The bard of the war band had a harp from the king and a gold ring from the queen, sang to the queen in a low voice in her chamber so as not to disturb the hall, and, when the war band shared out its spoil, sang to them the old poem called the Monarchy of Britain.[[cite:lb-owen-ven]]",
    "!! lb-iorwerth-bard",
    "## The book of the judges",
    "Iorwerth adds a third part that the other families do not have in the same form: the Judges’ Test Book, which a young lawyer had to master before he could judge. Its preface tells where the book came from: Iorwerth gathered it from the book of Cyfnerth son of Morgeneu, the book of Gwair son of Rhufawn, the book of Goronwy son of Moreiddig, the old book of the White House, and the best books he could find in Gwynedd, Powys and Deheubarth.[[cite:lb-owen-ven]]",
    "!! lb-iorwerth-books",
    "## The Black Book of Chirk",
    "The oldest copy, the Black Book of Chirk, was written in Gwynedd about the middle of the 1200s. It is the oldest copy of the law in Welsh and one of the oldest books of Welsh prose there is. It is now in the National Library of Wales, as Peniarth 29.[[cite:lb-chirk-wici,lb-chirk-wiki]]",
], pCy=[
    "|| Teulu | llyfrau cyfraith Gwynedd",
    "|| Lluniwyd gan | Iorwerth ap Madog, cyfreithiwr o Wynedd, ar ddechrau’r 1200au",
    "|| Copi hynaf | Llyfr Du’r Waun, tua 1250",
    "Llyfr Iorwerth yw’r enw a rydd ysgolheigion ar gyfraith Hywel fel yr ysgrifennwyd hi yng Ngwynedd yn oes y tywysogion. Yn ôl traddodiad fe’i golygwyd gan Iorwerth ap Madog ap Rhahawd, o deulu o gyfreithwyr a ddaliai dir yng Ngwynedd, yn oes Llywelyn Fawr. Dyma’r llawnaf a’r mwyaf trefnus o dri theulu llyfrau cyfraith Cymru, ac mae tua phump ar hugain o lawysgrifau ohono wedi goroesi. Argraffodd Aneurin Owen ef yn 1841 a’i alw’n Venedotian Code.[[cite:lb-iorwerth-wici,lb-owen-ven]]",
    "## Cyfraith Aberffraw",
    "Mae’r llyfr yn gosod brenin Aberffraw, tywysog Gwynedd, uwchlaw pob brenin arall yng Nghymru, ac mae’n cadw hen straeon am wŷr Gwynedd, am Faelgwn Gwynedd ac am freiniau gwŷr Arfon. Gwêl ysgolheigion yn hyn nerth cynyddol Gwynedd ac uchelgais ei thywysogion i arwain Cymru gyfan.[[cite:lb-iorwerth-wici]]",
    "## Llys y brenin",
    "Mae Iorwerth yn dechrau gyda llys y brenin a’i swyddogion, pob un â’i dir, ei le yn y neuadd, ei ddillad a’i hawliau. Y bardd cadeiriog a ganai gyntaf pan ddymunid cân, un gân i Dduw ac un i’r brenin. Câi bardd teulu delyn gan y brenin a modrwy aur gan y frenhines, canai i’r frenhines â llais isel yn ei hystafell rhag aflonyddu ar y neuadd, a phan rannai’r teulu eu hysbail, canai iddynt yr hen gerdd a elwid Unbeiniaeth Prydain.[[cite:lb-owen-ven]]",
    "!! lb-iorwerth-bard",
    "## Llyfr yr ynadon",
    "Mae Iorwerth yn ychwanegu trydedd ran nad yw gan y teuluoedd eraill yn yr un ffurf: Llyfr Prawf Ynad, y bu’n rhaid i gyfreithiwr ifanc ei feistroli cyn y câi farnu. Mae ei ragair yn dweud o ble daeth y llyfr: casglodd Iorwerth ef o lyfr Cyfnerth fab Morgeneu, llyfr Gwair fab Rhufawn, llyfr Goronwy fab Moreiddig, hen lyfr y Tŷ Gwyn, a’r llyfrau gorau y gallai eu cael yng Ngwynedd, Powys a’r Deheubarth.[[cite:lb-owen-ven]]",
    "!! lb-iorwerth-books",
    "## Llyfr Du’r Waun",
    "Ysgrifennwyd y copi hynaf, Llyfr Du’r Waun, yng Ngwynedd tua chanol y 1200au. Dyma’r copi hynaf o’r gyfraith yn Gymraeg ac un o’r llyfrau rhyddiaith Gymraeg hynaf sydd. Mae bellach yn Llyfrgell Genedlaethol Cymru, fel Peniarth 29.[[cite:lb-chirk-wici,lb-chirk-wiki]]",
], people=["hywel-dda", "llywelyn-fawr", "maelgwn-gwynedd"],
    links=[("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"), ("book-chirk.html", "The Black Book of Chirk", "Llyfr Du’r Waun"),
           ("text-llyfr-prawf.html", "The Judges’ Test Book", "Llyfr Prawf Ynad"), ("court-aberffraw.html", "The court of Aberffraw in 3D", "Llys Aberffraw mewn 3D")])

PAGES["llyfr-blegywryd"] = dict(pEn=[
    "|| Family | the lawbooks of Dyfed and Deheubarth",
    "|| Named after | Master Blegywryd, the scholar of Hywel’s gathering",
    "|| Marks | the court of Dinefwr, the seven bishop-houses of Dyfed, long series of triads",
    "Llyfr Blegywryd is the law of Hywel as it was kept in Dyfed and Deheubarth, Hywel’s own kingdom. It is named after Master Blegywryd, the one scholar among the wise men at the White House, whom these books say Hywel chose to put the law into writing. A Blegywryd son of Einion is named in the Book of Llandaf in the 950s, who may be the same man. Aneurin Owen printed this family in 1841 as the Dimetian Code.[[cite:lb-blegywryd-wici,lb-owen-dim]]",
    "## The White House on the Taf",
    "The book opens with the best known account of how the law was made. Hywel saw the Welsh misusing their laws and customs, so he summoned six men from every commote, and all the churchmen of his kingdom, to the White House on the Taf in Dyfed, near where Whitland stands today. They stayed there all through Lent, praying and fasting, and at the end of Lent Hywel chose twelve of the wisest laymen and Master Blegywryd to set the law in order.[[cite:lb-owen-dim]]",
    "!! lb-blegywryd-saw",
    "!! lb-blegywryd-house",
    "## A book of the south",
    "Blegywryd is the most conservative of the three families in its order and its contents. It gives Dinefwr, the court of the kings of Deheubarth, the place that Iorwerth gives to Aberffraw. It has sections of its own on the church of Dyfed, among them the seven bishop-houses of Dyfed, which suggest that churchmen, perhaps of St Davids, had a hand in it. It also gathers long series of triads, summing up the rules of the law in threes for easy remembering.[[cite:lb-blegywryd-wici]]",
    "## Pocket books",
    "Many copies of Blegywryd are small books, made to be carried to court in a lawyer’s bag. One of them, the Boston manuscript of the 1300s, travelled as far as America before coming home to the National Library of Wales.[[cite:lb-blegywryd-wici,lb-cyfraith-wici]]",
], pCy=[
    "|| Teulu | llyfrau cyfraith Dyfed a’r Deheubarth",
    "|| Enwyd ar ôl | Meistr Blegywryd, ysgolhaig cynulliad Hywel",
    "|| Nodweddion | llys Dinefwr, saith esgobty Dyfed, cyfresi hir o drioedd",
    "Llyfr Blegywryd yw cyfraith Hywel fel y’i cadwyd yn Nyfed a’r Deheubarth, teyrnas Hywel ei hun. Mae wedi’i enwi ar ôl Meistr Blegywryd, yr unig ysgolhaig ymhlith y gwŷr doeth yn y Tŷ Gwyn, a ddewisodd Hywel, medd y llyfrau hyn, i roi’r gyfraith ar glawr. Enwir Blegywryd fab Einion yn Llyfr Llandaf yn y 950au, a gall mai’r un gŵr ydyw. Argraffodd Aneurin Owen y teulu hwn yn 1841 fel y Dimetian Code.[[cite:lb-blegywryd-wici,lb-owen-dim]]",
    "## Y Tŷ Gwyn ar Daf",
    "Mae’r llyfr yn agor â’r hanes enwocaf am wneud y gyfraith. Gwelodd Hywel y Cymry’n camarfer eu cyfreithiau a’u harferion, felly galwodd chwe gŵr o bob cwmwd, a holl wŷr eglwysig ei deyrnas, i’r Tŷ Gwyn ar Daf yn Nyfed, ger y man lle saif Hendy-gwyn heddiw. Arosasant yno drwy’r Grawys gyfan, yn gweddïo ac yn ymprydio, ac ar ddiwedd y Grawys dewisodd Hywel ddeuddeg o’r lleygwyr doethaf a Meistr Blegywryd i roi trefn ar y gyfraith.[[cite:lb-owen-dim]]",
    "!! lb-blegywryd-saw",
    "!! lb-blegywryd-house",
    "## Llyfr y de",
    "Blegywryd yw’r mwyaf ceidwadol o’r tri theulu o ran ei drefn a’i gynnwys. Mae’n rhoi i Ddinefwr, llys brenhinoedd y Deheubarth, y lle a rydd Iorwerth i Aberffraw. Mae ganddo adrannau ei hun ar eglwys Dyfed, yn eu plith saith esgobty Dyfed, sy’n awgrymu bod gan wŷr eglwysig, o Dyddewi efallai, ran ynddo. Mae hefyd yn casglu cyfresi hir o drioedd, yn crynhoi rheolau’r gyfraith fesul tri er mwyn eu cofio’n hawdd.[[cite:lb-blegywryd-wici]]",
    "## Llyfrau poced",
    "Llyfrau bach yw llawer o gopïau Blegywryd, wedi’u gwneud i’w cario i’r llys ym mag cyfreithiwr. Teithiodd un ohonynt, llawysgrif Boston o’r 1300au, cyn belled ag America cyn dod adref i Lyfrgell Genedlaethol Cymru.[[cite:lb-blegywryd-wici,lb-cyfraith-wici]]",
], people=["hywel-dda"],
    links=[("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"), ("place-hendygwyn.html", "Whitland, the White House on the Taf", "Hendy-gwyn, y Tŷ Gwyn ar Daf"),
           ("court-dinefwr.html", "The court of Dinefwr in 3D", "Llys Dinefwr mewn 3D"), ("text-llyfr-iorwerth.html", "The Book of Iorwerth", "Llyfr Iorwerth")])

PAGES["llyfr-cyfnerth"] = dict(pEn=[
    "|| Family | the oldest of the three families of lawbooks",
    "|| Named after | Cyfnerth son of Morgeneu, a lawyer named in a note to its preface",
    "|| Country | the borderlands between the Wye and the Severn",
    "Llyfr Cyfnerth holds the oldest form of the law of Hywel that has come down in Welsh. It is named after Cyfnerth son of Morgeneu, a lawyer named in a note added to its preface, whose book Iorwerth ap Madog also used. Aneurin Owen printed it in 1841 as the Gwentian Code, but the name is misleading: the book belongs rather to the lands between the Wye and the Severn, the borders of Powys and the middle March.[[cite:lb-cyfnerth-wici,lb-owen-gwe]]",
    "## Hywel’s Wales",
    "Its preface remembers how wide Hywel’s rule was: sixty-four cantrefs in Deheubarth, eighteen in Gwynedd, sixty townships beyond the Cyrchell and sixty in Buellt, and within those bounds, it says, no one’s word went above his. It tells how he gathered six men from every commote at the White House on the Taf, with seven score bishops, archbishops, abbots and teachers, to make good laws and to do away with the bad ones that had been before his time.[[cite:lb-owen-gwe]]",
    "## The curse",
    "When the laws were made, the preface says, the gathering laid the curse of God, and of the gathering, and of all Wales, on anyone who should break them.[[cite:lb-owen-gwe]]",
    "!! lb-cyfnerth-curse",
    "## A shorter book",
    "Cyfnerth is shorter and simpler than Iorwerth, and closer, scholars think, to the books the lawyers used in the 1100s. A fine copy of it, Harleian MS 4353 in the British Library, was printed with an English translation by A. W. Wade-Evans in 1909, and it is still one of the easiest ways to read a whole Welsh lawbook from beginning to end.[[cite:lb-wade,lb-cyfnerth-wici]]",
], pCy=[
    "|| Teulu | yr hynaf o dri theulu’r llyfrau cyfraith",
    "|| Enwyd ar ôl | Cyfnerth fab Morgeneu, cyfreithiwr a enwir mewn nodyn i’w ragair",
    "|| Gwlad | y gororau rhwng Gwy a Hafren",
    "Yn Llyfr Cyfnerth y ceir y ffurf hynaf ar gyfraith Hywel sydd wedi goroesi yn Gymraeg. Mae wedi’i enwi ar ôl Cyfnerth fab Morgeneu, cyfreithiwr a enwir mewn nodyn a ychwanegwyd at ei ragair, ac y defnyddiodd Iorwerth ap Madog ei lyfr hefyd. Argraffodd Aneurin Owen ef yn 1841 fel y Gwentian Code, ond mae’r enw’n gamarweiniol: perthyn y llyfr yn hytrach i’r tiroedd rhwng Gwy a Hafren, gororau Powys a chanol y Mers.[[cite:lb-cyfnerth-wici,lb-owen-gwe]]",
    "## Cymru Hywel",
    "Mae ei ragair yn cofio mor eang oedd teyrnas Hywel: pedwar cantref a thrigain yn y Deheubarth, deunaw yng Ngwynedd, trigain tref y tu hwnt i’r Cyrchell a thrigain ym Muellt, ac o fewn y terfynau hynny, medd, nid âi gair neb uwchlaw ei air ef. Mae’n adrodd sut y casglodd chwe gŵr o bob cwmwd i’r Tŷ Gwyn ar Daf, gyda saith ugain o esgobion, archesgobion, abadau ac athrawon, i wneud cyfreithiau da a dileu’r rhai drwg a fu cyn ei amser.[[cite:lb-owen-gwe]]",
    "## Y felltith",
    "Wedi gwneud y cyfreithiau, medd y rhagair, gosododd y gynulleidfa felltith Duw, a’r gynulleidfa, a Chymru gyfan, ar y neb a’u torrai.[[cite:lb-owen-gwe]]",
    "!! lb-cyfnerth-curse",
    "## Llyfr byrrach",
    "Mae Cyfnerth yn fyrrach ac yn symlach nag Iorwerth, ac yn nes, yn ôl ysgolheigion, at y llyfrau a ddefnyddiai’r cyfreithwyr yn y 1100au. Argraffwyd copi gwych ohono, Llawysgrif Harley 4353 yn y Llyfrgell Brydeinig, gyda chyfieithiad Saesneg gan A. W. Wade-Evans yn 1909, ac mae’n un o’r ffyrdd hawsaf o hyd i ddarllen llyfr cyfraith Cymreig cyfan o’i ddechrau i’w ddiwedd.[[cite:lb-wade,lb-cyfnerth-wici]]",
], people=["hywel-dda"],
    links=[("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"), ("text-llyfr-iorwerth.html", "The Book of Iorwerth", "Llyfr Iorwerth"),
           ("text-llyfr-blegywryd.html", "The Book of Blegywryd", "Llyfr Blegywryd")])

PAGES["llyfr-colan"] = dict(pEn=[
    "|| Manuscript | Peniarth 30, in the National Library of Wales",
    "|| Family | the lawbooks of Gwynedd",
    "|| Edited by | Dafydd Jenkins, 1963, and the Damweiniau in 1973",
    "Llyfr Colan is the name scholars give to the lawbook in the first half of Peniarth 30. It is a revised form of the Book of Iorwerth, reworked by a lawyer of Gwynedd who knew the law well and set it out in a new order.[[cite:lb-colan-wici,lb-iorwerth-wici]]",
    "## The book of cases",
    "With it the manuscript keeps a series of Damweiniau, which means happenings or cases. Each one begins “If it happens that…” and then gives the ruling: what the law says if a man’s pig gets into another man’s corn, if a borrowed horse dies on the road, if two men claim the same land. The Damweiniau show the law not as a fixed code but as a living craft, with lawyers working out the answer to each new case and writing it down for the next generation.[[cite:lb-colan-wici,lb-cyfraith-wici]]",
    "## A lawyer’s book",
    "Llyfr Colan is one of the clearest signs that Welsh law was the work of a learned profession. The lawyers of Gwynedd trained in families, passed their books from father to son, and kept adding to them. That is why no two lawbooks are quite alike, and why the law of Hywel was still growing two and a half centuries after his death.[[cite:lb-cyfraith-wici,lb-welshlaw-wiki]]",
], pCy=[
    "|| Llawysgrif | Peniarth 30, yn Llyfrgell Genedlaethol Cymru",
    "|| Teulu | llyfrau cyfraith Gwynedd",
    "|| Golygwyd gan | Dafydd Jenkins, 1963, a’r Damweiniau yn 1973",
    "Llyfr Colan yw’r enw a rydd ysgolheigion ar y llyfr cyfraith yn hanner cyntaf Peniarth 30. Mae’n ffurf ddiwygiedig ar Lyfr Iorwerth, wedi’i ail-lunio gan gyfreithiwr o Wynedd a adwaenai’r gyfraith yn dda ac a’i gosododd mewn trefn newydd.[[cite:lb-colan-wici,lb-iorwerth-wici]]",
    "## Llyfr yr achosion",
    "Gydag ef mae’r llawysgrif yn cadw cyfres o Ddamweiniau, sef digwyddiadau neu achosion. Mae pob un yn dechrau “O derfydd…” ac yna’n rhoi’r dyfarniad: beth a ddywed y gyfraith os â mochyn un gŵr i ŷd gŵr arall, os bydd farw march a fenthycwyd ar y ffordd, os bydd dau ŵr yn hawlio’r un tir. Mae’r Damweiniau’n dangos y gyfraith nid fel côd sefydlog ond fel crefft fyw, gyda chyfreithwyr yn gweithio allan yr ateb i bob achos newydd ac yn ei ysgrifennu i’r genhedlaeth nesaf.[[cite:lb-colan-wici,lb-cyfraith-wici]]",
    "## Llyfr cyfreithiwr",
    "Mae Llyfr Colan yn un o’r arwyddion cliriaf mai gwaith proffesiwn dysgedig oedd cyfraith Cymru. Hyfforddid cyfreithwyr Gwynedd mewn teuluoedd, trosglwyddent eu llyfrau o dad i fab, a daliasant i ychwanegu atynt. Dyna pam nad oes dau lyfr cyfraith yn union yr un fath, a pham yr oedd cyfraith Hywel yn dal i dyfu ddwy ganrif a hanner wedi ei farw.[[cite:lb-cyfraith-wici,lb-welshlaw-wiki]]",
], people=["hywel-dda"],
    links=[("text-llyfr-iorwerth.html", "The Book of Iorwerth", "Llyfr Iorwerth"), ("text-hen-gyfreithiau.html", "The later law collections", "Y casgliadau cyfraith diweddarach"),
           ("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda")])

PAGES["leges-wallicae"] = dict(pEn=[
    "|| Language | Latin",
    "|| Versions | five, known to scholars as Latin A to E",
    "|| Best known copy | Peniarth 28, with its pictures, from the later 1200s",
    "The law of Hywel was written down in Latin as well as in Welsh. Five Latin versions survive, made for churchmen and for courts where Welsh was not understood, and they are full of Welsh words that had no Latin to match them: penteulu, distain, sarhaed, galanas. Aneurin Owen printed them in 1841 as Leges Wallicae, the laws of Wales.[[cite:lb-owen-lat,lb-cyfraith-wici]]",
    "## Forty days at the White House",
    "The Latin prologue tells the same story as the Welsh books: Hywel, who was called the Good, summoned men of authority and learning from every district of his kingdom, with all the bishops, abbots and priests of Wales, to the White House on the Taf. There they stayed forty days and forty nights on bread and water, set a fair price on every thing and a fit judgement for every case, and then the clergy put on their robes, took up their crosses and candles, and cursed whoever should break the laws and blessed whoever should keep them.[[cite:lb-owen-lat]]",
    "!! lb-latin-lent",
    "## The court of the king",
    "The first book begins, like the Welsh books, with the king’s court and its twenty-four officers, from the penteulu, the captain of the war band, and the priest of the household, through the steward, the court judge and the falconer, to the bard of the war band, the doorkeepers, the cook, the physician and the queen’s groom.[[cite:lb-owen-lat]]",
    "!! lb-latin-court",
    "## Peniarth 28",
    "The best known Latin copy is Peniarth 28, a small book of the later 1200s from Gwynedd, with little coloured pictures of the king on his throne, his officers, the animals of the law and ordinary people. By the early 1300s it was in an abbey library in Canterbury, and Daniel Huws has suggested that it may be the very book that Archbishop John Pecham quoted from when he wrote to Llywelyn ap Gruffudd in November 1282. It is now in the National Library of Wales.[[cite:lb-pen28-wici,lb-pen28-wiki]]",
], pCy=[
    "|| Iaith | Lladin",
    "|| Fersiynau | pump, a adwaenir gan ysgolheigion fel Lladin A hyd E",
    "|| Copi enwocaf | Peniarth 28, â’i luniau, o ail hanner y 1200au",
    "Ysgrifennwyd cyfraith Hywel yn Lladin yn ogystal ag yn Gymraeg. Mae pum fersiwn Lladin wedi goroesi, wedi’u gwneud i wŷr eglwysig ac i lysoedd lle na ddeellid y Gymraeg, ac maent yn llawn geiriau Cymraeg nad oedd Lladin i’w cyfateb: penteulu, distain, sarhaed, galanas. Argraffodd Aneurin Owen hwy yn 1841 fel Leges Wallicae, cyfreithiau Cymru.[[cite:lb-owen-lat,lb-cyfraith-wici]]",
    "## Deugain niwrnod yn y Tŷ Gwyn",
    "Mae’r rhagair Lladin yn adrodd yr un stori â’r llyfrau Cymraeg: galwodd Hywel, a elwid y Da, wŷr o awdurdod a dysg o bob ardal yn ei deyrnas, gyda holl esgobion, abadau ac offeiriaid Cymru, i’r Tŷ Gwyn ar Daf. Yno arosasant ddeugain niwrnod a deugain nos ar fara a dŵr, gosod pris teg ar bob peth a barn addas ar bob achos, ac yna gwisgodd y clerigwyr eu gwisgoedd, codi eu croesau a’u canhwyllau, a melltithio’r neb a dorrai’r cyfreithiau a bendithio’r neb a’u cadwai.[[cite:lb-owen-lat]]",
    "!! lb-latin-lent",
    "## Llys y brenin",
    "Mae’r llyfr cyntaf yn dechrau, fel y llyfrau Cymraeg, gyda llys y brenin a’i bedwar swyddog ar hugain, o’r penteulu ac offeiriad y teulu, drwy’r distain, ynad y llys a’r hebogydd, hyd at fardd teulu, y drysorion, y cog, y meddyg a gwastrawd y frenhines.[[cite:lb-owen-lat]]",
    "!! lb-latin-court",
    "## Peniarth 28",
    "Y copi Lladin enwocaf yw Peniarth 28, llyfr bach o ail hanner y 1200au o Wynedd, â lluniau bach lliw o’r brenin ar ei orsedd, ei swyddogion, anifeiliaid y gyfraith a phobl gyffredin. Erbyn dechrau’r 1300au roedd mewn llyfrgell abaty yng Nghaergaint, ac awgrymodd Daniel Huws efallai mai dyma’r union lyfr y dyfynnodd yr Archesgob John Pecham ohono wrth ysgrifennu at Lywelyn ap Gruffudd ym mis Tachwedd 1282. Mae bellach yn Llyfrgell Genedlaethol Cymru.[[cite:lb-pen28-wici,lb-pen28-wiki]]",
], people=["hywel-dda", "llywelyn-ap-gruffudd"],
    links=[("book-peniarth-28.html", "Peniarth 28", "Peniarth 28"), ("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"),
           ("text-llyfr-iorwerth.html", "The Book of Iorwerth", "Llyfr Iorwerth")])

PAGES["llyfr-prawf"] = dict(pEn=[
    "|| Found in | the Book of Iorwerth, and in other forms in the other lawbooks",
    "|| Contents | the Three Columns of Law, and the worth of wild and tame",
    "|| For | the young lawyer who wished to become a judge",
    "In Gwynedd the judge, the ynad, was a trained lawyer, and the Book of Iorwerth sets out what he had to know. Whoever wished to be a judge had first to learn this book. When his teacher thought him ready, he was examined by the judge of the court, then presented to the lord, who gave him his authority, and he paid the court judge twenty-four pence as his fee. The book he had to master was the Llyfr Prawf, the Test Book.[[cite:lb-owen-ven,lb-colofn-wici]]",
    "!! lb-prawf-name",
    "## The Three Columns of Law",
    "The Three Columns of Law are the nine accessories of killing, the nine accessories of theft and the nine accessories of fire. An accessory, affaith, is any share in the deed, from planning it to standing by while it was done, and each had its price. Arranging the law in threes, and threes of nines, made it easier to learn and to remember, as the poets learned their triads.[[cite:lb-colofn-wici,lb-owen-ven]]",
    "!! lb-prawf-tongue",
    "## A curse on the untrained judge",
    "The preface to the Test Book says that the gathering at the White House laid a curse on any lord who gave a man the authority to judge, and on any man who took it, without knowing the three columns of law and the worth of wild and tame. A judge who gave a wrong judgement could lose his tongue, unless he paid its worth in law. The law of Wales took its judges seriously.[[cite:lb-owen-ven]]",
    "## The worth of wild and tame",
    "The second half of the Test Book sets a price on every animal, wild and tame, and on trees, tools and the parts of a house. It has a page of its own on this site.[[cite:lb-owen-ven]]",
], pCy=[
    "|| I’w gael yn | Llyfr Iorwerth, ac mewn ffurfiau eraill yn y llyfrau cyfraith eraill",
    "|| Cynnwys | Tair Colofn Cyfraith, a gwerth gwyllt a dof",
    "|| I | y cyfreithiwr ifanc a fynnai fod yn ynad",
    "Yng Ngwynedd roedd yr ynad yn gyfreithiwr wedi’i hyfforddi, ac mae Llyfr Iorwerth yn nodi’r hyn yr oedd yn rhaid iddo’i wybod. Rhaid i’r neb a fynnai fod yn ynad ddysgu’r llyfr hwn yn gyntaf. Pan dybiai ei athro ei fod yn barod, fe’i holid gan ynad y llys, yna fe’i cyflwynid i’r arglwydd, a roddai iddo ei awdurdod, a thalai bedair ceiniog ar hugain i ynad y llys yn dâl. Y llyfr yr oedd yn rhaid iddo ei feistroli oedd y Llyfr Prawf.[[cite:lb-owen-ven,lb-colofn-wici]]",
    "!! lb-prawf-name",
    "## Tair Colofn Cyfraith",
    "Tair Colofn Cyfraith yw naw affaith galanas, naw affaith lladrad a naw affaith tân. Affaith yw unrhyw ran yn y weithred, o’i chynllunio hyd at sefyll gerllaw tra gwnaed hi, ac roedd pris ar bob un. Roedd trefnu’r gyfraith fesul tri, a thri naw, yn ei gwneud yn haws ei dysgu a’i chofio, fel y dysgai’r beirdd eu trioedd.[[cite:lb-colofn-wici,lb-owen-ven]]",
    "!! lb-prawf-tongue",
    "## Melltith ar yr ynad heb ei hyfforddi",
    "Dywed rhagair y Llyfr Prawf i’r gynulleidfa yn y Tŷ Gwyn osod melltith ar unrhyw arglwydd a roddai awdurdod barnu i ŵr, ac ar unrhyw ŵr a’i cymerai, heb wybod tair colofn cyfraith a gwerth gwyllt a dof. Gallai ynad a roddai farn anghyfiawn golli ei dafod, oni thalai ei werth yn ôl y gyfraith. Roedd cyfraith Cymru o ddifrif am ei hynadon.[[cite:lb-owen-ven]]",
    "## Gwerth gwyllt a dof",
    "Mae ail hanner y Llyfr Prawf yn gosod pris ar bob anifail, gwyllt a dof, ac ar goed, arfau a rhannau tŷ. Mae ganddo dudalen ei hun ar y wefan hon.[[cite:lb-owen-ven]]",
], people=["hywel-dda"],
    links=[("text-gwerth-gwyllt-a-dof.html", "The worth of wild and tame", "Gwerth gwyllt a dof"), ("text-llyfr-iorwerth.html", "The Book of Iorwerth", "Llyfr Iorwerth"),
           ("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda")])

PAGES["gwerth-gwyllt-a-dof"] = dict(pEn=[
    "|| Found in | every family of the lawbooks; in Gwynedd, part of the Judges’ Test Book",
    "|| Contents | the price of animals, birds, trees, tools and houses",
    "|| Also | the teithi, the qualities each animal had to have",
    "So that every loss could be paid for fairly, the lawbooks set a price on almost everything a household might own. The section called the worth of wild and tame goes through the animals one by one: the horse and the stallion, the ox and the cow, the sheep, the goat and the pig, the hound and the hawk, the bees and the cat, and even the wild animals of the forest, with the price of each at every stage of its life.[[cite:lb-owen-ven,lb-owen-dim]]",
    "## The kitten and the cat",
    "The cat is the best loved example. A kitten was worth a legal penny from the night it was born until it opened its eyes, two pence until it killed mice, and four pence once it was a mouser, and so it stayed.[[cite:lb-owen-ven]]",
    "!! lb-cat-worth",
    "## The teithi",
    "Each animal also had its teithi, the qualities it was meant to have, and a buyer was protected if it lacked one. A cat’s teithi were to see, to hear, to kill mice, to have her claws whole, and to rear her kittens and not eat them. If a cat was bought and lacked any of these, a third of her price was to be paid back. The teithi of a goat were worth half her price.[[cite:lb-owen-ven]]",
    "## Hawks, hounds and bees",
    "The king’s hawks and hounds had prices of their own, far above any farmer’s, and a swarm of bees was valued by its age and by the swarms it threw. The price of a tree depended on its kind, and an oak was worth more than any other. The same care went into the parts of a house, the tools of a farm and the clothes of a household, so that a judge could settle almost any claim with a fair price.[[cite:lb-owen-ven,lb-cyfraith-wici]]",
], pCy=[
    "|| I’w gael yn | pob teulu o’r llyfrau cyfraith; yng Ngwynedd, rhan o Lyfr Prawf Ynad",
    "|| Cynnwys | pris anifeiliaid, adar, coed, arfau a thai",
    "|| Hefyd | y teithi, y rhinweddau yr oedd yn rhaid i bob anifail eu cael",
    "Er mwyn talu’n deg am bob colled, mae’r llyfrau cyfraith yn gosod pris ar bron popeth y gallai teulu ei feddu. Mae’r adran a elwir gwerth gwyllt a dof yn mynd drwy’r anifeiliaid fesul un: y ceffyl a’r march, yr ych a’r fuwch, y ddafad, yr afr a’r mochyn, y ci a’r hebog, y gwenyn a’r gath, a hyd yn oed anifeiliaid gwyllt y goedwig, gyda phris pob un ar bob cam o’i fywyd.[[cite:lb-owen-ven,lb-owen-dim]]",
    "## Y gath fach a’r gath",
    "Y gath yw’r enghraifft anwylaf. Roedd cath fach yn werth ceiniog gyfreithiol o’r nos y’i ganed hyd nes yr agorai ei llygaid, dwy geiniog hyd nes y lladdai lygod, a phedair ceiniog wedi iddi ddod yn llygotwraig, ac felly yr arhosai.[[cite:lb-owen-ven]]",
    "!! lb-cat-worth",
    "## Y teithi",
    "Roedd gan bob anifail hefyd ei deithi, y rhinweddau y dylai eu cael, a diogelid prynwr pe bai un ar goll. Teithi cath oedd gweld, clywed, lladd llygod, bod â’i hewinedd yn gyfan, a magu ei chathod bach heb eu bwyta. Pe prynid cath a hithau heb un o’r rhain, roedd traean ei phris i’w dalu’n ôl. Roedd teithi gafr yn werth hanner ei phris.[[cite:lb-owen-ven]]",
    "## Hebogau, cŵn a gwenyn",
    "Roedd gan hebogau a chŵn y brenin eu prisiau eu hunain, ymhell uwchlaw rhai unrhyw ffermwr, a phrisid haid o wenyn yn ôl ei hoed a’r heidiau a fwriai. Dibynnai pris coeden ar ei math, ac roedd derwen yn werth mwy na’r un arall. Rhoddwyd yr un gofal i rannau tŷ, arfau fferm a dillad teulu, fel y gallai ynad setlo bron unrhyw hawl â phris teg.[[cite:lb-owen-ven,lb-cyfraith-wici]]",
], people=["hywel-dda"],
    links=[("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"), ("text-llyfr-prawf.html", "The Judges’ Test Book", "Llyfr Prawf Ynad"),
           ("text-hen-gyfreithiau.html", "The later law collections", "Y casgliadau cyfraith diweddarach")])

PAGES["cyfraith-y-gwragedd"] = dict(pEn=[
    "|| Found in | every family of the lawbooks",
    "|| Contents | marriage, a woman’s property, and what happened if a marriage ended",
    "|| Words | gwaddol, cowyll, agweddi, argyfrau",
    "Every family of the Welsh lawbooks has a tractate on the law of women, Cyfraith y Gwragedd. It sets out what a woman brought into a marriage, what was hers alone, and how a household was shared if the marriage ended. Read beside the other laws of Europe in its day, it is remarkable for how much it gave to women.[[cite:lb-owen-ven,lb-cyfraith-wici]]",
    "## What was hers",
    "A bride brought her gwaddol, her portion from her own family, and her argyfrau, her goods. On the morning after the wedding her husband gave her the cowyll, a gift that was hers alone. Her agweddi was the share that was hers by right if the marriage ended before seven years were out, and it was set by her rank: the lawbook of Gwynedd gives the agweddi of a king’s daughter as twenty-four pounds, and her cowyll as eight.[[cite:lb-owen-ven]]",
    "## After seven years",
    "After seven years a marriage became a partnership of equals. If the couple parted after that, everything they had was shared in halves, as the lawbook says, and the law went through the household item by item: the pigs, the sheep, the corn, the vessels and the bedclothes. The lawbooks also name causes for which a wife could leave her husband and keep what was hers, among them his leprosy and his foul breath.[[cite:lb-owen-ven,lb-cyfraith-wici]]",
    "## A married woman’s rights",
    "A married woman of free birth could give away her own clothes and food without asking her husband, and she had her own honour price, her sarhaed. Scholars have long pointed to these rules as one of the most striking parts of the law of Hywel, and they are told in full in the section on women and marriage in this site’s guide to the laws.[[cite:lb-cyfraith-wici,lb-welshlaw-wiki]]",
], pCy=[
    "|| I’w gael yn | pob teulu o’r llyfrau cyfraith",
    "|| Cynnwys | priodas, eiddo gwraig, a’r hyn a ddigwyddai pe deuai priodas i ben",
    "|| Geiriau | gwaddol, cowyll, agweddi, argyfrau",
    "Mae gan bob teulu o lyfrau cyfraith Cymru draethawd ar gyfraith y gwragedd. Mae’n nodi’r hyn a ddôi gwraig i briodas, beth oedd yn eiddo iddi hi yn unig, a sut y rhennid y cartref pe deuai’r briodas i ben. O’i ddarllen ochr yn ochr â chyfreithiau eraill Ewrop yn ei ddydd, mae’n hynod faint a roddai i wragedd.[[cite:lb-owen-ven,lb-cyfraith-wici]]",
    "## Yr hyn oedd yn eiddo iddi",
    "Dôi priodferch â’i gwaddol, ei chyfran gan ei theulu ei hun, a’i hargyfrau, ei heiddo. Ar y bore wedi’r briodas rhoddai ei gŵr iddi’r cowyll, rhodd a oedd yn eiddo iddi hi yn unig. Ei hagweddi oedd y gyfran a oedd yn eiddo iddi o hawl pe deuai’r briodas i ben cyn pen saith mlynedd, ac fe’i gosodid yn ôl ei thras: mae llyfr cyfraith Gwynedd yn rhoi agweddi merch brenin yn bedair punt ar hugain, a’i chowyll yn wyth.[[cite:lb-owen-ven]]",
    "## Wedi saith mlynedd",
    "Wedi saith mlynedd deuai priodas yn bartneriaeth gyfartal. Pe gwahanai’r pâr wedi hynny, rhennid popeth oedd ganddynt yn ddau hanner, fel y dywed y llyfr cyfraith, ac âi’r gyfraith drwy’r cartref fesul eitem: y moch, y defaid, yr ŷd, y llestri a’r dillad gwely. Mae’r llyfrau cyfraith hefyd yn enwi achosion y gallai gwraig adael ei gŵr o’u herwydd a chadw’r hyn oedd yn eiddo iddi, yn eu plith ei wahanglwyf a’i anadl drewllyd.[[cite:lb-owen-ven,lb-cyfraith-wici]]",
    "## Hawliau gwraig briod",
    "Gallai gwraig briod o dras rydd roi ei dillad a’i bwyd ei hun heb ofyn i’w gŵr, ac roedd ganddi ei sarhaed ei hun. Mae ysgolheigion ers tro wedi tynnu sylw at y rheolau hyn fel un o rannau mwyaf trawiadol cyfraith Hywel, ac fe’u hadroddir yn llawn yn yr adran ar wragedd a phriodas yng nghanllaw’r wefan i’r cyfreithiau.[[cite:lb-cyfraith-wici,lb-welshlaw-wiki]]",
], people=["hywel-dda"],
    links=[("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"), ("text-llyfr-iorwerth.html", "The Book of Iorwerth", "Llyfr Iorwerth"),
           ("text-llyfr-blegywryd.html", "The Book of Blegywryd", "Llyfr Blegywryd")])

PAGES["hen-gyfreithiau"] = dict(pEn=[
    "|| Copied | in the 1300s and 1400s",
    "|| Contents | cases, law triads, notes and old rulings",
    "|| Printed | by Aneurin Owen in 1841, as the Anomalous Laws",
    "The conquest of 1282 did not end the law of Hywel. The Statute of Rhuddlan in 1284 brought English criminal law to the lands of the princes, but in matters of land, family and many disputes the Welsh went on using their own law, and in parts of Wales they did so until the Acts of Union of the 1530s. Welsh lawyers kept copying their books and adding to them: new cases, law triads, notes on procedure, and old rulings that did not fit anywhere else.[[cite:lb-welshlaw-wiki,lb-cyfraith-wici]]",
    "## The Anomalous Laws",
    "When Aneurin Owen printed the lawbooks in 1841, he gathered this later material into fourteen books which he called the Anomalous Laws, because it did not belong to any one of the three families. It is a great mixed store of the law as the lawyers actually used it, case by case, after the princes had gone.[[cite:lb-owen-anom,lb-owen-wici]]",
    "## The cat and the heap of wheat",
    "Among the old rulings kept there is the best known of all the Welsh laws. By the old law, it says, the worth of a cat was found by holding her up by the tip of her tail with her nose on a level floor, and pouring wheat around her until the tip of her tail was hidden. Afterwards, it adds, this was changed, and her worth was set at four legal pence.[[cite:lb-owen-anom]]",
    "!! lb-old-cat",
    "## A law that would not die",
    "These collections show a law that kept growing for two hundred years after the fall of the princes, in the hands of Welsh lawyers who were proud of it. They copied the name of Hywel Dda on every book, and the lawbooks were still being copied and read when the Acts of Union of 1535 and 1542 ended the law of Hywel in the courts.[[cite:lb-welshlaw-wiki,lb-cyfraith-wici]]",
], pCy=[
    "|| Copïwyd | yn y 1300au a’r 1400au",
    "|| Cynnwys | achosion, trioedd cyfraith, nodiadau a hen ddyfarniadau",
    "|| Argraffwyd | gan Aneurin Owen yn 1841, fel yr Anomalous Laws",
    "Ni ddaeth goresgyniad 1282 â chyfraith Hywel i ben. Dug Statud Rhuddlan yn 1284 gyfraith droseddol Lloegr i diroedd y tywysogion, ond mewn materion tir, teulu a llawer o anghydfodau daliodd y Cymry i ddefnyddio eu cyfraith eu hunain, ac mewn rhannau o Gymru gwnaethant hynny hyd y Deddfau Uno yn y 1530au. Daliodd cyfreithwyr Cymru i gopïo eu llyfrau ac ychwanegu atynt: achosion newydd, trioedd cyfraith, nodiadau ar drefn y llys, a hen ddyfarniadau nad oeddent yn ffitio yn unman arall.[[cite:lb-welshlaw-wiki,lb-cyfraith-wici]]",
    "## Yr Anomalous Laws",
    "Pan argraffodd Aneurin Owen y llyfrau cyfraith yn 1841, casglodd y deunydd diweddarach hwn yn bedwar llyfr ar ddeg a alwodd yn Anomalous Laws, am nad oedd yn perthyn i’r un o’r tri theulu. Mae’n stôr fawr gymysg o’r gyfraith fel y’i defnyddiai’r cyfreithwyr mewn gwirionedd, achos wrth achos, wedi i’r tywysogion fynd.[[cite:lb-owen-anom,lb-owen-wici]]",
    "## Y gath a’r twr gwenith",
    "Ymhlith yr hen ddyfarniadau a gadwyd yno mae’r enwocaf o holl gyfreithiau Cymru. Yn ôl yr hen gyfraith, medd, ceid gwerth cath drwy ei dal gerfydd blaen ei chynffon â’i thrwyn ar lawr gwastad, a thywallt gwenith o’i chwmpas nes cuddio blaen ei chynffon. Wedi hynny, ychwanega, newidiwyd hyn, a gosodwyd ei gwerth yn bedair ceiniog gyfreithiol.[[cite:lb-owen-anom]]",
    "!! lb-old-cat",
    "## Cyfraith na fynnai farw",
    "Mae’r casgliadau hyn yn dangos cyfraith a ddaliodd i dyfu am ddau gan mlynedd wedi cwymp y tywysogion, yn nwylo cyfreithwyr Cymreig a oedd yn falch ohoni. Copïent enw Hywel Dda ar bob llyfr, ac roedd y llyfrau cyfraith yn dal i gael eu copïo a’u darllen pan ddaeth Deddfau Uno 1535 a 1542 â chyfraith Hywel i ben yn y llysoedd.[[cite:lb-welshlaw-wiki,lb-cyfraith-wici]]",
], people=["hywel-dda"],
    links=[("laws.html", "The laws of Hywel Dda", "Cyfraith Hywel Dda"), ("text-gwerth-gwyllt-a-dof.html", "The worth of wild and tame", "Gwerth gwyllt a dof"),
           ("event-the-laws-in-wales-acts.html", "The Laws in Wales Acts", "Y Deddfau Cyfreithiau yng Nghymru"), ("text-llyfr-colan.html", "The Book of Colan", "Llyfr Colan")])

_OWEN = (P, "Aneurin Owen (ed. and trans.)", "Ancient Laws and Institutes of Wales", "Record Commission, 1841",
         "The three families of the Welsh lawbooks, the Latin texts and the later collections, in Welsh and Latin with English translations. The text these pages quote.",
         "Tri theulu llyfrau cyfraith Cymru, y testunau Lladin a’r casgliadau diweddarach, yn Gymraeg a Lladin gyda chyfieithiadau Saesneg. Y testun a ddyfynnir ar y tudalennau hyn.", _OWEN_URL)
_WADE = (P, "A. W. Wade-Evans (ed. and trans.)", "Welsh Medieval Law", "Clarendon Press, 1909",
         "Llyfr Cyfnerth from Harleian MS 4353, with an English translation.", "Llyfr Cyfnerth o Lawysgrif Harley 4353, gyda chyfieithiad Saesneg.",
         "https://archive.org/details/welshmedievallaw00howeuoft")
_ARW = (P, "Aled Rhys Wiliam (ed.)", "Llyfr Iorwerth", "University of Wales Press, 1960",
        "The standard edition of the Book of Iorwerth.", "Golygiad safonol Llyfr Iorwerth.")
_BLEG = (P, "Stephen J. Williams and J. Enoch Powell (eds.)", "Llyfr Blegywryd", "University of Wales Press, 1942; second edition 1961",
         "The standard edition of the Book of Blegywryd.", "Golygiad safonol Llyfr Blegywryd.")
_COLAN = (P, "Dafydd Jenkins (ed.)", "Llyfr Colan", "University of Wales Press, 1963",
          "The lawbook of Peniarth 30.", "Llyfr cyfraith Peniarth 30.")
_EMANUEL = (P, "Hywel David Emanuel (ed.)", "The Latin Texts of the Welsh Laws", "University of Wales Press, 1967",
            "All five Latin versions of the law.", "Pob un o’r pum fersiwn Lladin o’r gyfraith.")
_JENKINS = (B, "Dafydd Jenkins (trans.)", "The Law of Hywel Dda: Law Texts from Medieval Wales", "Gomer, 1986",
            "The law of Hywel in English, from the Book of Iorwerth, with notes.", "Cyfraith Hywel yn Saesneg, o Lyfr Iorwerth, gyda nodiadau.")
_WOMEN = (B, "Dafydd Jenkins and Morfydd E. Owen (eds.)", "The Welsh Law of Women", "University of Wales Press, 1980",
          "The law of women, with studies by many scholars.", "Cyfraith y gwragedd, gydag astudiaethau gan lawer o ysgolheigion.")
_PRYCE = (B, "Huw Pryce", "Native Law and the Church in Medieval Wales", "Clarendon Press, 1993",
          "How the law of Hywel and the church lived side by side.", "Sut y bu cyfraith Hywel a’r eglwys fyw ochr yn ochr.")
_CHARLES = (B, "T. M. Charles-Edwards", "The Welsh Laws", "University of Wales Press, Writers of Wales, 1989",
            "A short guide to the lawbooks and how they grew.", "Canllaw byr i’r llyfrau cyfraith a sut y tyfasant.")

REFS = {
    "text-llyfr-iorwerth": dict(dwb=["hywel-dda"], items=[_ARW, _JENKINS, _OWEN, _CHARLES]),
    "text-llyfr-blegywryd": dict(dwb=["hywel-dda"], items=[_BLEG, _OWEN, _CHARLES]),
    "text-llyfr-cyfnerth": dict(dwb=["hywel-dda"], items=[_WADE, _OWEN, _CHARLES]),
    "text-llyfr-colan": dict(items=[_COLAN, _OWEN, _CHARLES]),
    "text-leges-wallicae": dict(dwb=["hywel-dda"], items=[_EMANUEL, _OWEN, _PRYCE]),
    "text-llyfr-prawf": dict(items=[_ARW, _JENKINS, _OWEN]),
    "text-gwerth-gwyllt-a-dof": dict(items=[_JENKINS, _OWEN, _CHARLES]),
    "text-cyfraith-y-gwragedd": dict(items=[_WOMEN, _JENKINS, _OWEN]),
    "text-hen-gyfreithiau": dict(items=[_OWEN, _PRYCE, _CHARLES]),
}
