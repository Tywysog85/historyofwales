"""The fuller person page of the long read Wool, flannel and the looms of Wales (src/wool.py, 19 November 2026):
J. Geraint Jenkins of Llangrannog, curator at St Fagans and historian of the Welsh woollen mills and of the sea.
(He is of the Modern age; the file sits with the other pages of the long read.) See src/person_long.py for the format.
Sources read November 2026 through the PC (no Wikipedia): Meic Stephens's obituary in The Independent (2009) and
Amgueddfa Cymru's pages; the wl-* chips are in src/wool.py. Nothing negative about the figures of Welsh history.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC
from wool import FIGS as _WF

CITES = {}
LONG = {}

_WOOL = ("b", "J. Geraint Jenkins", "The Welsh Woollen Industry", "National Museum of Wales, Welsh Folk Museum, Cardiff, 1969",
         "His great study of the woollen mills of Wales.", "Ei astudiaeth fawr o felinau gwlân Cymru.")
_NETS = ("b", "J. Geraint Jenkins", "Nets and Coracles", "David & Charles, Newton Abbot, 1974",
         "The river and shore fishermen of Wales and Britain, their nets and their boats.",
         "Pysgotwyr afon a glan Cymru a Phrydain, eu rhwydi a’u cychod.")

LONG["j-geraint-jenkins"] = dict(
    en=[
        "J. Geraint Jenkins was a son of the Ceredigion coast who spent his life recording the crafts, the mills and the seafaring of Wales before they were forgotten. His book The Welsh Woollen Industry is still the first word on the subject, and his work led to the National Wool Museum at Dre-fach Felindre.",
        "|| Born | 4 January 1929, Llangrannog, Cardiganshire[[cite:wl-indep-jenkins]]",
        "|| Work | Curator, folk-life scholar and historian of the sea[[cite:wl-indep-jenkins]]",
        "|| Great book | The Welsh Woollen Industry, 1969[[cite:wl-indep-jenkins,wl-mw-research]]",
        "|| Museums | Welsh Folk Museum, St Fagans; Welsh Industrial and Maritime Museum, Cardiff[[cite:wl-indep-jenkins]]",
        "|| Died | 15 August 2009, Carmarthen[[cite:wl-indep-jenkins]]",
        "## A boy of Llangrannog",
        "John Geraint Jenkins was born at Llangrannog in Cardiganshire on 4 January 1929, into a seafaring family. His father worked on the tramp steamers, and the boy was taken to ports in Wales and England to see him; his first wish was to go to sea himself. The district was thoroughly Welsh-speaking, and he kept his love of his first language all his life.[[cite:wl-indep-jenkins]]",
        "He went to the village school and to Cardigan grammar school, read Welsh, economics and geography at Swansea for two years, and then moved to Aberystwyth to study under the geographer E. G. Bowen and the sociologist Alwyn D. Rees. He graduated in geography and anthropology in 1950 and went on to a master’s degree.[[cite:wl-indep-jenkins]]",
        "## Learning the crafts",
        "In 1953 he became an assistant keeper at the Museum of English Rural Life at Reading. To add to a small salary he wrote about country craftsmen for the magazines, beginning with a maker of Windsor chairs in Buckinghamshire, and so found the subject he would write about for the rest of his life: the skill of the people who made things by hand. His first book, The English Farm Wagon, came out in 1961.[[cite:wl-indep-jenkins]]",
        "## Home to St Fagans",
        "He wanted his sons to be educated in Welsh, and in 1960 he came home to Wales as an assistant keeper at the Welsh Folk Museum at St Fagans, appointed by its founder, Iorwerth C. Peate. Almost at once he set a miller, a blacksmith, a cooper, a saddler, a clog maker and a baker to work in the grounds, so that visitors could see the old crafts alive. In 1969 he became Keeper of Material Culture, and for twenty years he edited the journal Folk Life.[[cite:wl-indep-jenkins]]",
        "## The woollen mills",
        "He went from mill to mill across west Wales, talking to the weavers and the owners and recording machines and ways of working that were fast disappearing. The result was The Welsh Woollen Industry, published by the National Museum in 1969, written, like all his work, with great care and in a clear and friendly style, in Welsh and in English.[[cite:wl-indep-jenkins]] Amgueddfa Cymru still names it the main source of information on the Welsh woollen industry.[[cite:wl-mw-research]]",
        "His interest in the mills led in 1976 to the founding of the National Wool Museum at Dre-fach Felindre, in the Teifi valley, the heart of the trade he had studied.[[cite:wl-indep-jenkins]] Today it fills the old Cambrian Mills, with its historic machines and the national collection of Welsh woollen textiles.[[cite:wl-mw-research]]",
        "!! cambrian-mills",
        "## The sea",
        "In 1977 the sea called him, and he moved to the Welsh Industrial and Maritime Museum in Cardiff’s docklands, where he was curator. In 1987 he went back to St Fagans as Curator of the Welsh Folk Museum. He never tired of reminding people that Wales has six hundred miles of coast.[[cite:wl-indep-jenkins]]",
        "He published more than fifty books, many of them on the seafaring people of west Wales: Nets and Coracles (1974), The Inshore Fishermen of Wales (1991) and Welsh Ships and Sailing Men (2005), and in Welsh Crefftwyr Gwlad (1971), Traddodiad y Môr (2004) and Y Cwrwgl (2006). His own story he told in Morwr Tir Sych, ‘dry-land sailor’, in 2007.[[cite:wl-indep-jenkins]]",
        "## Back to Ceredigion",
        "In 1992 he and his wife Nansi went home to Penbryn, near where he had grown up. He served his county on Ceredigion County Council, was High Sheriff in 1994 and chairman of the council in 2002–03, and as a member of the Cadwgan Trust he helped to buy Cardigan Castle, where the first eisteddfod was held in 1176, so that it could be restored.[[cite:wl-indep-jenkins]]",
        "He died at Carmarthen on 15 August 2009. Meic Stephens remembered him as a genial man who found his deepest delight among the country people of Wales and their culture.[[cite:wl-indep-jenkins]] Their crafts, their mills and their boats are remembered because he wrote them down. The story of the mills is told in my long read Wool, flannel and the looms of Wales.",
    ],
    cy=[
        "Mab arfordir Ceredigion oedd J. Geraint Jenkins, a dreuliodd ei oes yn cofnodi crefftau, melinau a morwriaeth Cymru cyn iddynt fynd yn angof. Ei lyfr The Welsh Woollen Industry yw’r gair cyntaf ar y pwnc o hyd, ac arweiniodd ei waith at Amgueddfa Wlân Cymru yn Nre-fach Felindre.",
        "|| Ganed | 4 Ionawr 1929, Llangrannog, Sir Aberteifi[[cite:wl-indep-jenkins]]",
        "|| Gwaith | Curadur, ysgolhaig bywyd gwerin a hanesydd y môr[[cite:wl-indep-jenkins]]",
        "|| Llyfr mawr | The Welsh Woollen Industry, 1969[[cite:wl-indep-jenkins,wl-mw-research]]",
        "|| Amgueddfeydd | Amgueddfa Werin Cymru, Sain Ffagan; Amgueddfa Diwydiant a Môr Cymru, Caerdydd[[cite:wl-indep-jenkins]]",
        "|| Bu farw | 15 Awst 2009, Caerfyrddin[[cite:wl-indep-jenkins]]",
        "## Bachgen o Langrannog",
        "Ganed John Geraint Jenkins yn Llangrannog, Sir Aberteifi, ar 4 Ionawr 1929, i deulu morwrol. Gweithiai ei dad ar y llongau crwydr, a châi’r bachgen ei gludo i borthladdoedd yng Nghymru a Lloegr i’w weld; ei ddymuniad cyntaf oedd mynd i’r môr ei hun. Roedd yr ardal yn drwyadl Gymraeg, a chadwodd ei gariad at ei iaith gyntaf ar hyd ei oes.[[cite:wl-indep-jenkins]]",
        "Aeth i ysgol y pentref ac i ysgol ramadeg Aberteifi, astudiodd Gymraeg, economeg a daearyddiaeth yn Abertawe am ddwy flynedd, ac yna symudodd i Aberystwyth i astudio dan y daearyddwr E. G. Bowen a’r cymdeithasegydd Alwyn D. Rees. Graddiodd mewn daearyddiaeth ac anthropoleg yn 1950 ac aeth ymlaen i radd meistr.[[cite:wl-indep-jenkins]]",
        "## Dysgu’r crefftau",
        "Yn 1953 daeth yn geidwad cynorthwyol yn Amgueddfa Bywyd Gwledig Lloegr yn Reading. I ychwanegu at gyflog bach ysgrifennodd am grefftwyr gwlad i’r cylchgronau, gan ddechrau gyda gwneuthurwr cadeiriau Windsor yn Swydd Buckingham, ac felly y cafodd y pwnc y byddai’n ysgrifennu amdano weddill ei oes: medr y bobl a wnâi bethau â’u dwylo. Daeth ei lyfr cyntaf, The English Farm Wagon, allan yn 1961.[[cite:wl-indep-jenkins]]",
        "## Adref i Sain Ffagan",
        "Roedd am i’w feibion gael addysg Gymraeg, ac yn 1960 daeth adref i Gymru yn geidwad cynorthwyol yn Amgueddfa Werin Cymru yn Sain Ffagan, wedi’i benodi gan ei sylfaenydd, Iorwerth C. Peate. Bron ar unwaith rhoddodd felinydd, gof, cowper, cyfrwywr, gwneuthurwr clocsiau a phobydd i weithio ar y tir, fel y gallai ymwelwyr weld yr hen grefftau’n fyw. Yn 1969 daeth yn Geidwad Diwylliant Materol, ac am ugain mlynedd golygodd y cylchgrawn Folk Life.[[cite:wl-indep-jenkins]]",
        "## Y melinau gwlân",
        "Aeth o felin i felin ar draws gorllewin Cymru, gan siarad â’r gwehyddion a’r perchnogion a chofnodi peiriannau a ffyrdd o weithio a oedd yn diflannu’n gyflym. Y ffrwyth oedd The Welsh Woollen Industry, a gyhoeddwyd gan yr Amgueddfa Genedlaethol yn 1969, wedi’i ysgrifennu, fel ei holl waith, yn ofalus iawn ac mewn arddull glir a chyfeillgar, yn Gymraeg ac yn Saesneg.[[cite:wl-indep-jenkins]] Mae Amgueddfa Cymru yn dal i’w enwi’n brif ffynhonnell gwybodaeth am ddiwydiant gwlân Cymru.[[cite:wl-mw-research]]",
        "Arweiniodd ei ddiddordeb yn y melinau yn 1976 at sefydlu Amgueddfa Wlân Cymru yn Nre-fach Felindre, yn nyffryn Teifi, calon y fasnach a astudiodd.[[cite:wl-indep-jenkins]] Heddiw mae’n llenwi hen Felinau Cambrian, gyda’i pheiriannau hanesyddol a chasgliad cenedlaethol tecstilau gwlân Cymru.[[cite:wl-mw-research]]",
        "!! cambrian-mills",
        "## Y môr",
        "Yn 1977 galwodd y môr arno, a symudodd i Amgueddfa Diwydiant a Môr Cymru yn nociau Caerdydd, lle bu’n guradur. Yn 1987 aeth yn ôl i Sain Ffagan yn Guradur Amgueddfa Werin Cymru. Ni flinodd ar atgoffa pobl fod gan Gymru chwe chan milltir o arfordir.[[cite:wl-indep-jenkins]]",
        "Cyhoeddodd fwy na hanner cant o lyfrau, llawer ohonynt am bobl forwrol gorllewin Cymru: Nets and Coracles (1974), The Inshore Fishermen of Wales (1991) a Welsh Ships and Sailing Men (2005), ac yn Gymraeg Crefftwyr Gwlad (1971), Traddodiad y Môr (2004) ac Y Cwrwgl (2006). Adroddodd ei stori ei hun yn Morwr Tir Sych yn 2007.[[cite:wl-indep-jenkins]]",
        "## Yn ôl i Geredigion",
        "Yn 1992 aeth ef a’i wraig Nansi adref i Benbryn, ger y fro lle magwyd ef. Gwasanaethodd ei sir ar Gyngor Sir Ceredigion, bu’n Uchel Siryf yn 1994 ac yn gadeirydd y cyngor yn 2002–03, ac fel aelod o Ymddiriedolaeth Cadwgan helpodd i brynu Castell Aberteifi, lle cynhaliwyd yr eisteddfod gyntaf yn 1176, er mwyn ei adfer.[[cite:wl-indep-jenkins]]",
        "Bu farw yng Nghaerfyrddin ar 15 Awst 2009. Cofiodd Meic Stephens amdano fel dyn hynaws a gâi ei hyfrydwch dyfnaf ymhlith pobl cefn gwlad Cymru a’u diwylliant.[[cite:wl-indep-jenkins]] Cofir eu crefftau, eu melinau a’u cychod am iddo eu hysgrifennu. Adroddir hanes y melinau yn fy stori hir Gwlân, gwlanen a gwyddiau Cymru.",
    ],
    figs={"cambrian-mills": _WF["cambrian-mills"], "warehouse": _WF["warehouse"]},
    refs=[_WOOL, _NETS,
          ("b", "J. Geraint Jenkins", "Morwr Tir Sych", "2007", "His own life story, in Welsh.", "Hanes ei fywyd ei hun, yn Gymraeg."),
          ("w", "Meic Stephens", "J. Geraint Jenkins: Maritime historian and authority on rural crafts", "The Independent, 24 September 2009",
           "The obituary by his friend, the writer Meic Stephens.", "Yr ysgrif goffa gan ei gyfaill, yr awdur Meic Stephens.",
           "https://www.independent.co.uk/news/obituaries/j-geraint-jenkins-maritime-historian-and-authority-on-rural-crafts-1792723.html"),
          ENCYC],
)
