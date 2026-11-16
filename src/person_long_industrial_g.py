"""The fuller person pages of the Industrial Age, part seven: William Crawshay II, the Iron King of Cyfarthfa, written
with the Merthyr Rising long read (src/merthyr.py) at Ifan's request, 16 November 2026 ("add pages on William Crawshay
II, Lewsyn yr Heliwr, and Dic Penderyn"; the other two are in person_long_industrial_b.py and _c.py). See
src/person_long.py for the format. House rules (EDITORIAL.md): proud and fair; where accounts of 1831 differ, say so.
Sources read November 2026: the Dictionary of Welsh Biography (Crawshay family), Grace's Guide, Wikipedia on William
Crawshay II, Richard Crawshay, Cyfarthfa Castle and the Cyfarthfa Ironworks, Gwyn A. Williams (1959), the Newgate
Calendar and School History; the mr-* chips are in src/merthyr.py.
"""
from refs import B
from person_long_common import wp
from merthyr import FIGS as _MF

CITES = {}
LONG = {}

CITES["pi-wcrawshay-wiki"] = wp("William Crawshay II", "William_Crawshay_II",
    "William Crawshay II (27 March 1788 – 4 August 1867), son of William Crawshay I, the owner of the Cyfarthfa Ironworks in Merthyr Tydfil; he became an ironmaster when he took over the business from his father and was known as the ‘Iron King’; his employees took part in the protests that led to the Merthyr Rising of 1831; he built Cyfarthfa Castle, now a museum, in the 1820s; in 1847 he retired to Caversham Park, where he died twenty years later; after a fire in 1850 Caversham Park was rebuilt to a design by Horace Jones, who later designed Tower Bridge; his son Robert Thompson Crawshay carried on the business in south Wales.",
    "William Crawshay II (27 Mawrth 1788 – 4 Awst 1867), mab William Crawshay I, perchennog Gwaith Haearn Cyfarthfa ym Merthyr Tudful; daeth yn feistr haearn pan gymerodd y busnes oddi wrth ei dad, ac fe’i gelwid yn ‘Frenin yr Haearn’; cymerodd ei weithwyr ran yn y protestiadau a arweiniodd at Wrthryfel Merthyr 1831; cododd Gastell Cyfarthfa, amgueddfa heddiw, yn yr 1820au; yn 1847 ymddeolodd i Caversham Park, lle bu farw ugain mlynedd wedyn; wedi tân yn 1850 ailgodwyd Caversham Park i gynllun gan Horace Jones, a gynlluniodd Tower Bridge yn ddiweddarach; parhaodd ei fab Robert Thompson Crawshay â’r busnes yn ne Cymru.")
CITES["pi-rcrawshay-wiki"] = wp("Richard Crawshay", "Richard_Crawshay",
    "Born at Normanton in the West Riding of Yorkshire on 1 October 1739; from the age of sixteen he worked in a bar-iron warehouse in London and became its sole proprietor in 1763; by the 1770s a leading London iron merchant; from 1777 a partner of Anthony Bacon in casting cannon at Cyfarthfa; in 1786, after Bacon’s death, he took over the whole of the Cyfarthfa works; one of ten known British millionaires in 1799; died 27 June 1810.",
    "Ganed yn Normanton yng Ngorllewin Swydd Efrog ar 1 Hydref 1739; o un ar bymtheg oed gweithiodd mewn warws haearn bar yn Llundain a daeth yn unig berchennog arno yn 1763; erbyn yr 1770au roedd yn un o brif fasnachwyr haearn Llundain; o 1777 yn bartner i Anthony Bacon yn bwrw gynnau mawr yng Nghyfarthfa; yn 1786, wedi marw Bacon, cymerodd waith Cyfarthfa i gyd; un o ddeg miliwnydd hysbys Prydain yn 1799; bu farw 27 Mehefin 1810.")

_TAYLOR = (B, "Margaret Stewart Taylor", "The Crawshays of Cyfarthfa Castle: a family history", "Robert Hale, 1967",
           "The four generations of the Crawshays, the Iron Kings of Merthyr, from Richard to the last of the works.",
           "Pedair cenhedlaeth y Crawshays, Brenhinoedd Haearn Merthyr, o Richard hyd ddiwedd y gweithfeydd.")
_GAW = (B, "Gwyn A. Williams", "The Merthyr Rising", "Croom Helm, 1978; University of Wales Press, 1988",
        "The great book on the Rising, with Crawshay at the heart of it.",
        "Y llyfr mawr ar y Gwrthryfel, a Crawshay yn ei ganol.")

LONG["william-crawshay-ii"] = dict(
    en=[
        "William Crawshay II, the Iron King, ran the Cyfarthfa ironworks at Merthyr Tydfil for nearly forty years, when they were the largest in the world, and built Cyfarthfa Castle on the hill above them. In his time the works grew immensely and Merthyr became the iron capital of the world. He stood at the centre of the Merthyr Rising of June 1831, and his own eyewitness account of those days is one of the fullest that survives.[[cite:mr-crawshay-dwb,mr-crawshay-graces,pi-wcrawshay-wiki]]",
        "|| Born | 27 March 1788",
        "|| Father | William Crawshay I, iron merchant of London",
        "|| Master of Cyfarthfa | From 1810, with the Hirwaun works",
        "|| Cyfarthfa Castle | Built 1824–25, designed by Robert Lugar",
        "|| Retired | 1847, to Caversham Park",
        "|| Died | 4 August 1867, Caversham Park",
        "## The family from Yorkshire",
        "The Crawshay fortune began with William’s grandfather, Richard Crawshay, born at Normanton near Leeds in 1739. He left home at sixteen, went to London and worked in a warehouse selling iron, and by 1763 the business was his. He came into the ironworks of Merthyr by casting cannon at Cyfarthfa with Anthony Bacon, took the works over after Bacon’s death in 1786, and was sole owner by 1794. He brought in the new puddling furnaces and rolling mills, was one of the chief promoters of the Glamorgan Canal, opened from Merthyr to Cardiff in 1794, and by 1799 he was one of the few millionaires in Britain. He died in 1810 and was buried at Llandaff.[[cite:pi-rcrawshay-wiki,mr-crawshay-dwb]]",
        "## The young master of Cyfarthfa",
        "William was born on 27 March 1788, the son of William Crawshay I, who looked after the family’s selling house at George Yard in Upper Thames Street, London, and in time bought out his partners to become sole owner of the works. The father stayed in London, and from 1810, at twenty-two, the son became the actual manager of Cyfarthfa and of the works at Hirwaun.[[cite:mr-crawshay-dwb,mr-crawshay-graces]]",
        "!! cyfarthfa1817",
        "## The Iron King",
        "Under William the works grew immensely. Enormous quantities of iron were made at Cyfarthfa and great quantities of coal raised to feed its furnaces; by 1819 there were six blast furnaces there, making some twenty-three thousand tons of iron a year. He bought more works at Treforest and in the Forest of Dean, held many shares in the Taff Vale Railway, and in 1838 became a member of the Institution of Civil Engineers. Of all the Crawshays, it is he who is generally called the Iron King.[[cite:mr-crawshay-dwb,mr-cyfarthfa-wiki,mr-crawshay-graces]]",
        "## A castle above the works",
        "In 1824 he had the architect Robert Lugar design him a house on the hillside across the Taf from the furnaces. Cyfarthfa Castle was built of local stone for about thirty thousand pounds, with fifteen towers and seventy-two rooms, and it was finished in 1825. From its windows the Iron King could look down on the works that paid for it.[[cite:mr-castle-wiki,mr-cyfarthfa-wiki]]",
        "!! castle",
        "## June 1831",
        "In the hard spring of 1831 wages were cut at Cyfarthfa and eighty-four puddlers were laid off, and on 2 June it was Crawshay’s own ironstone miners who led the first day of the Rising. On 3 June he was among the masters and magistrates with the High Sheriff at the Castle Inn, and the ironmasters spoke to the crowd outside in English and in Welsh, Crawshay and Josiah John Guest among them, before the soldiers fired.[[cite:mr-school,mr-gaw-1959,mr-newgate]]",
        "Afterwards Crawshay wrote the fullest eyewitness account of the Rising for the Cambrian newspaper, and among his papers was kept the ‘Riot Expences’, the record of what the authorities spent on the soldiers and special constables in those days. The Crawshay papers are now in the National Library of Wales, and historians have read the Rising through them ever since.[[cite:mr-gaw-1959]]",
        "## Three marriages",
        "In 1808 he married Elizabeth Homfray, daughter of Francis Homfray of the Hyde, of the ironmaking family; they had three sons, and she died in 1813. In 1815 he married Isabel Thompson, whose uncle William Thompson was a partner in the Penydarren works and Lord Mayor of London; they had two sons and seven daughters before she died in 1827. In 1828 he married Isabella Johnson, sister of a partner in the Bute ironworks at Rhymney. His eldest son William, who was to have had Cyfarthfa, was drowned crossing the Severn in 1839.[[cite:mr-crawshay-graces]]",
        "## Caversham",
        "In 1847 the Iron King retired to Caversham Park, near Reading. When the house burned in 1850 he rebuilt it to the design of Horace Jones, the architect who later designed Tower Bridge in London. He died there on 4 August 1867, at seventy-nine.[[cite:pi-wcrawshay-wiki,mr-crawshay-graces]]",
        "## What he left",
        "He left Treforest to his son Francis, the Forest of Dean to Henry, and Cyfarthfa and its castle to Robert Thompson Crawshay, born at Cyfarthfa in 1817, who kept the works going until the coming of steel; Robert and his wife Rose Mary gave schools and books to the people of the town. In 1908 Cyfarthfa Castle was sold to the town, and it is now Merthyr’s museum and art gallery, a Grade I listed building, while across the river the six great blast furnaces of the works still stand, the largest and most complete of their kind anywhere.[[cite:mr-crawshay-dwb,mr-castle-wiki,mr-merthyr-wiki,mr-cyfarthfa-wiki]]",
        "!! furnaces",
    ],
    cy=[
        "William Crawshay II, Brenin yr Haearn, a redodd waith haearn Cyfarthfa ym Merthyr Tudful am bron i ddeugain mlynedd, pan oedd yn fwyaf yn y byd, ac a gododd Gastell Cyfarthfa ar y bryn uwch ei ben. Yn ei amser ef tyfodd y gweithfeydd yn aruthrol a daeth Merthyr yn brifddinas haearn y byd. Safai yng nghanol Gwrthryfel Merthyr ym Mehefin 1831, ac mae ei hanes llygad-dyst ei hun o’r dyddiau hynny ymhlith y llawnaf sydd ar gael.[[cite:mr-crawshay-dwb,mr-crawshay-graces,pi-wcrawshay-wiki]]",
        "|| Ganed | 27 Mawrth 1788",
        "|| Tad | William Crawshay I, masnachwr haearn yn Llundain",
        "|| Meistr Cyfarthfa | O 1810, gyda gwaith Hirwaun",
        "|| Castell Cyfarthfa | Codwyd 1824–25, cynllun Robert Lugar",
        "|| Ymddeolodd | 1847, i Caversham Park",
        "|| Bu farw | 4 Awst 1867, Caversham Park",
        "## Y teulu o Swydd Efrog",
        "Dechreuodd ffortiwn y Crawshays gyda thaid William, Richard Crawshay, a aned yn Normanton ger Leeds yn 1739. Gadawodd gartref yn un ar bymtheg oed, aeth i Lundain a gweithio mewn warws yn gwerthu haearn, ac erbyn 1763 ei eiddo ef oedd y busnes. Daeth i weithfeydd haearn Merthyr drwy fwrw gynnau mawr yng Nghyfarthfa gydag Anthony Bacon, cymerodd y gwaith wedi marw Bacon yn 1786, ac roedd yn unig berchennog erbyn 1794. Daeth â’r ffwrneisi pwdlo a’r melinau rholio newydd i mewn, roedd yn un o brif hyrwyddwyr Camlas Morgannwg, a agorwyd o Ferthyr i Gaerdydd yn 1794, ac erbyn 1799 roedd yn un o’r ychydig filiwnyddion ym Mhrydain. Bu farw yn 1810 a’i gladdu yn Llandaf.[[cite:pi-rcrawshay-wiki,mr-crawshay-dwb]]",
        "## Meistr ifanc Cyfarthfa",
        "Ganed William ar 27 Mawrth 1788, yn fab i William Crawshay I, a ofalai am dŷ gwerthu’r teulu yn George Yard yn Upper Thames Street, Llundain, ac a brynodd ei bartneriaid allan ymhen amser i ddod yn unig berchennog y gwaith. Arhosodd y tad yn Llundain, ac o 1810, yn ddwy ar hugain oed, y mab oedd gwir reolwr Cyfarthfa a gwaith Hirwaun.[[cite:mr-crawshay-dwb,mr-crawshay-graces]]",
        "!! cyfarthfa1817",
        "## Brenin yr Haearn",
        "Dan William tyfodd y gweithfeydd yn aruthrol. Gwnaed meintiau enfawr o haearn yng Nghyfarthfa a chodwyd llawer iawn o lo i fwydo’i ffwrneisi; erbyn 1819 roedd yno chwe ffwrnais chwyth, yn gwneud rhyw dair mil ar hugain o dunelli o haearn y flwyddyn. Prynodd ragor o weithfeydd yn Nhrefforest ac yn Fforest y Ddena, roedd ganddo lawer o gyfranddaliadau yn Rheilffordd Cwm Taf, ac yn 1838 daeth yn aelod o Sefydliad y Peirianwyr Sifil. O’r Crawshays i gyd, ef a elwir yn gyffredin yn Frenin yr Haearn.[[cite:mr-crawshay-dwb,mr-cyfarthfa-wiki,mr-crawshay-graces]]",
        "## Castell uwchben y gwaith",
        "Yn 1824 cafodd y pensaer Robert Lugar i gynllunio tŷ iddo ar lethr y bryn yr ochr draw i Daf o’r ffwrneisi. Codwyd Castell Cyfarthfa o garreg leol am ryw ddeng mil ar hugain o bunnoedd, gyda phymtheg tŵr a deuddeg ystafell a thrigain, ac fe’i gorffennwyd yn 1825. O’i ffenestri gallai Brenin yr Haearn edrych i lawr ar y gweithfeydd a dalodd amdano.[[cite:mr-castle-wiki,mr-cyfarthfa-wiki]]",
        "!! castle",
        "## Mehefin 1831",
        "Yng ngwanwyn caled 1831 torrwyd cyflogau yng Nghyfarthfa a diswyddwyd wyth deg pedwar o bwdlwyr, ac ar 2 Mehefin glowyr mwyn haearn Crawshay ei hun a arweiniodd ddiwrnod cyntaf y Gwrthryfel. Ar 3 Mehefin roedd ymhlith y meistri a’r ynadon gyda’r Uchel Siryf yn y Castle Inn, a siaradodd y meistri haearn â’r dyrfa y tu allan yn Saesneg ac yn Gymraeg, Crawshay a Josiah John Guest yn eu plith, cyn i’r milwyr danio.[[cite:mr-school,mr-gaw-1959,mr-newgate]]",
        "Wedyn ysgrifennodd Crawshay yr hanes llygad-dyst llawnaf o’r Gwrthryfel i bapur newydd y Cambrian, ac ymhlith ei bapurau cadwyd y ‘Riot Expences’, cofnod yr hyn a wariodd yr awdurdodau ar y milwyr a’r cwnstabliaid arbennig yn y dyddiau hynny. Mae papurau’r Crawshays bellach yn y Llyfrgell Genedlaethol, ac mae haneswyr wedi darllen y Gwrthryfel drwyddynt byth ers hynny.[[cite:mr-gaw-1959]]",
        "## Tair priodas",
        "Yn 1808 priododd Elizabeth Homfray, merch Francis Homfray o’r Hyde, o’r teulu gwneud haearn; cawsant dri mab, a bu hi farw yn 1813. Yn 1815 priododd Isabel Thompson, yr oedd ei hewythr William Thompson yn bartner yng ngwaith Penydarren ac yn Arglwydd Faer Llundain; cawsant ddau fab a saith merch cyn iddi farw yn 1827. Yn 1828 priododd Isabella Johnson, chwaer i bartner yng ngwaith haearn Bute yn Rhymni. Boddwyd ei fab hynaf William, a oedd i fod i gael Cyfarthfa, wrth groesi Hafren yn 1839.[[cite:mr-crawshay-graces]]",
        "## Caversham",
        "Yn 1847 ymddeolodd Brenin yr Haearn i Caversham Park, ger Reading. Pan losgodd y tŷ yn 1850 ailgododd ef i gynllun Horace Jones, y pensaer a gynlluniodd Tower Bridge yn Llundain yn ddiweddarach. Bu farw yno ar 4 Awst 1867, yn naw a thrigain oed.[[cite:pi-wcrawshay-wiki,mr-crawshay-graces]]",
        "## Yr hyn a adawodd",
        "Gadawodd Drefforest i’w fab Francis, Fforest y Ddena i Henry, a Chyfarthfa a’i chastell i Robert Thompson Crawshay, a aned yng Nghyfarthfa yn 1817, a gadwodd y gwaith i fynd hyd ddyfodiad dur; rhoddodd Robert a’i wraig Rose Mary ysgolion a llyfrau i bobl y dref. Yn 1908 gwerthwyd Castell Cyfarthfa i’r dref, a bellach mae’n amgueddfa ac oriel gelf Merthyr, adeilad rhestredig Gradd I, tra saif chwe ffwrnais chwyth fawr y gwaith o hyd yr ochr draw i’r afon, y rhai mwyaf a mwyaf cyflawn o’u bath yn unman.[[cite:mr-crawshay-dwb,mr-castle-wiki,mr-merthyr-wiki,mr-cyfarthfa-wiki]]",
        "!! furnaces",
    ],
    figs={k: _MF[k] for k in ("cyfarthfa1817", "castle", "furnaces")},
    refs=[_TAYLOR, _GAW],
)
