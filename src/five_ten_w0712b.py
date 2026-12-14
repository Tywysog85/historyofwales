"""Ten-minute top-up, batch w0712b (7 December 2026): the town page Flemingston (Trefflemin).
Lines go after the earlier top-up in five_b11c.py."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig")
_IOLO = ("Iolo Morganwg and the Romantic Tradition in Wales, 1740–1918, University of Wales Centre for Advanced Welsh "
         "and Celtic Studies",
         "Iolo Morganwg a’r Traddodiad Rhamantaidd yng Nghymru, 1740–1918, Canolfan Uwchefrydiau Cymreig a Cheltaidd "
         "Prifysgol Cymru")
_IO = "https://iolomorganwg.cymru.ac.uk/"

# ---------------------------------------------------------------- sources
_c("fw0712b-cadw-church", ("Cadw", "Cadw"), "Church of St Michael the Archangel, Flemingston (listed building 83115, "
   "Grade II*)", _CADW,
   ("Designated 3 September 2004; perhaps thirteenth century in origin, much of the core walling medieval, with much "
    "rebuilding in the Victorian restoration of 1858, probably by John Prichard, the diocesan architect; the south chapel "
    "was built as a funerary chapel for the Fleming family in the early fourteenth century; the timber roofs are of the "
    "fifteenth century, arched braced collar trusses with three tiers of curved windbraces, the bay above the rood screen "
    "ceiled, a collar purlin with carved bosses; the bells date from 1858; the font is a square late thirteenth-century "
    "one on a circular stem; windows by Clayton and Bell; a fine early fourteenth-century monument in a colonnetted niche "
    "in the south chapel to Joan le Fleming; a monument to Edward Williams (Iolo Morganwg, stonemason, bard and antiquary, "
    "died 1826) erected in 1858; listed as a medieval church which, despite a heavy Victorian restoration, survives with "
    "good character and a fine roof.",
    "Dynodwyd 3 Medi 2004; o’r drydedd ganrif ar ddeg yn wreiddiol efallai, a llawer o graidd y muriau’n ganoloesol, gyda "
    "llawer o ailgodi yn adferiad Fictoraidd 1858, gan John Prichard, pensaer yr esgobaeth, fwy na thebyg; codwyd y capel "
    "deheuol yn gapel claddu i deulu Fleming yn gynnar yn y bedwaredd ganrif ar ddeg; mae’r toeau pren o’r bymthegfed "
    "ganrif, cyplau coler â bresys bwaog a thair rhes o wyntfresys crwm, y bae uwchben y groglofft wedi’i nenfydu, a "
    "thulath goler â bothau cerfiedig; mae’r clychau o 1858; bedyddfaen sgwâr o ddiwedd y drydedd ganrif ar ddeg ar "
    "goes gron; ffenestri gan Clayton and Bell; cofeb gain o ddechrau’r bedwaredd ganrif ar ddeg mewn cilfach "
    "golofnog yn y capel deheuol i Joan le Fleming; cofeb i Edward Williams (Iolo Morganwg, saer maen, bardd a "
    "hynafiaethydd, bu farw 1826) a godwyd yn 1858; rhestrwyd fel eglwys ganoloesol sydd, er gwaethaf adferiad "
    "Fictoraidd trwm, wedi cadw’i chymeriad a tho gwych."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=83115")

_c("fw0712b-cadw-ruins", ("Cadw", "Cadw"), "Garden wall and house ruins at Flemingston Manor (listed building 83119)",
   _CADW,
   ("On the north boundary of Flemingston Court, between it and the churchyard; a castellated wall about 3.5m high on the "
    "boundary, with an arched doorway and a stile into the churchyard, incorporating the remains of an early sixteenth-"
    "century building, possibly a pre-Reformation rectory; on the upper floor a two-centred doorway, presumably to a "
    "garderobe, and a very large dressed stone fireplace showing that the room was an upper hall; the later section, "
    "still roofed, is known to have a corner stone stair and a bread oven.",
    "Ar ffin ogleddol Flemingston Court, rhyngddo a’r fynwent; mur castellog tua 3.5m o uchder ar y ffin, gyda drws bwaog "
    "a chamfa i’r fynwent, ac ynddo olion adeilad o ddechrau’r unfed ganrif ar bymtheg, rheithordy o’r cyfnod cyn y "
    "Diwygiad efallai; ar y llawr uchaf drws dwyganol, i dŷ bach fwy na thebyg, a lle tân mawr iawn o gerrig nadd sy’n "
    "dangos mai neuadd uchaf oedd yr ystafell; mae’n hysbys bod gan y rhan ddiweddarach, sydd â tho o hyd, risiau cerrig "
    "yn y gornel a ffwrn fara."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=83119")

_c("fw0712b-dwb-iolo", ("DWB", "Y Bywgraffiadur"), "Williams, Edward (Iolo Morganwg, 1747–1826), poet and antiquary",
   _DWB,
   ("He married in 1781 and in 1783 settled at Llandaff; later he farmed land given him by his father-in-law in the parish "
    "of Tredelerch (Rumney) near Cardiff; he was in Cardiff prison in 1787 and afterwards returned to Trefflemin; he was in "
    "London 1791–1795 and returned to Trefflemin in 1795; in 1796 he was given work under the Board of Agriculture, to "
    "describe the condition of the land and farms of Glamorgan and Carmarthenshire, and later assisted Walter Davies "
    "(Gwallter Mechain) with his report on the agriculture of Wales; he was one of the editors of The Myvyrian Archaiology "
    "of Wales and in 1799 journeyed through north Wales to collect the materials; he was the leading spirit when a "
    "Unitarian Association was formed in south Wales in 1802 and drew up its Rheolau a Threfniadau, published in 1803; the "
    "men of the provincial societies regarded him as one of the principal authorities on the history and literature of "
    "Wales; in his old age he was arranging to publish Cyfrinach Beirdd Ynys Prydain; he died at Trefflemin on 18 "
    "December 1826 and had four children, his son Taliesin becoming a prominent literary figure; his hymns were published "
    "in 1812, 1827 and 1834 as Salmau yr Eglwys yn yr Anialwch; his papers, bound by Taliesin, are in the National "
    "Library.",
    "Priododd yn 1781 ac yn 1783 ymsefydlodd yn Llandaf; yn ddiweddarach bu’n ffermio tir a roddodd ei dad-yng-nghyfraith "
    "iddo ym mhlwyf Tredelerch ger Caerdydd; roedd yng ngharchar Caerdydd yn 1787 ac wedyn dychwelodd i Drefflemin; bu yn "
    "Llundain 1791–1795 a dychwelodd i Drefflemin yn 1795; yn 1796 cafodd waith dan y Bwrdd Amaeth, i ddisgrifio cyflwr "
    "tir a ffermydd Morgannwg a Sir Gaerfyrddin, ac yn ddiweddarach cynorthwyodd Walter Davies (Gwallter Mechain) gyda’i "
    "adroddiad ar amaethyddiaeth Cymru; roedd yn un o olygyddion The Myvyrian Archaiology of Wales ac yn 1799 teithiodd "
    "drwy’r gogledd i gasglu’r defnyddiau; ef oedd y prif ysgogydd pan ffurfiwyd Cymdeithas Undodaidd yn y de yn 1802 ac "
    "ef a luniodd ei Rheolau a Threfniadau, a gyhoeddwyd yn 1803; ystyriai gwŷr y cymdeithasau taleithiol ef yn un o’r "
    "prif awdurdodau ar hanes a llenyddiaeth Cymru; yn ei henaint roedd yn trefnu cyhoeddi Cyfrinach Beirdd Ynys Prydain; "
    "bu farw yn Nhrefflemin ar 18 Rhagfyr 1826 ac roedd ganddo bedwar o blant, a daeth ei fab Taliesin yn ffigur "
    "llenyddol amlwg; cyhoeddwyd ei emynau yn 1812, 1827 ac 1834 fel Salmau yr Eglwys yn yr Anialwch; mae ei bapurau, a "
    "rwymodd Taliesin, yn y Llyfrgell Genedlaethol."),
   "https://biography.wales/article/s-WILL-EDW-1747")

_c("fw0712b-dwb-taliesin", ("DWB", "Y Bywgraffiadur"), "Williams, Taliesin (Taliesin ab Iolo, 1787–1847)", _DWB,
   ("Son of Iolo Morganwg; born, according to tradition in the Vale of Glamorgan, in Cardiff prison on 9 July 1787, and "
    "christened at Flimston on 16 September; educated at a school at Cowbridge, then worked with his father as stonemason "
    "and carver of gravestones; kept a school at Gileston, was assistant in a school at Neath about 1813, and in 1816 "
    "opened a school at Merthyr Tydfil, where he remained until his death on 16 February 1847; he assisted his father to "
    "publish Cyfrinach Beirdd Ynys Prydain, which appeared in 1829; he won a prize at the Abergavenny eisteddfod of 1838 "
    "for an essay on Coelbren y Beirdd, and the chair at the Cardiff eisteddfod of 1834 for an awdl on ‘Y Derwyddon’; his "
    "contemporaries spoke of him as a likeable, pleasant and friendly man, remarkably successful as a schoolmaster.",
    "Mab Iolo Morganwg; ganed ef, yn ôl traddodiad ym Mro Morgannwg, yng ngharchar Caerdydd ar 9 Gorffennaf 1787, a’i "
    "fedyddio yn Nhrefflemin ar 16 Medi; cafodd addysg mewn ysgol yn y Bont-faen, ac wedyn bu’n gweithio gyda’i dad yn "
    "saer maen ac yn cerfio cerrig beddau; cadwodd ysgol yn Silstwn, bu’n gynorthwyydd mewn ysgol yng Nghastell-nedd tua "
    "1813, ac yn 1816 agorodd ysgol ym Merthyr Tudful, lle bu hyd ei farw ar 16 Chwefror 1847; helpodd ei dad i "
    "gyhoeddi Cyfrinach Beirdd Ynys Prydain, a ymddangosodd yn 1829; enillodd wobr yn eisteddfod y Fenni yn 1838 am "
    "draethawd ar Goelbren y Beirdd, a’r gadair yn eisteddfod Caerdydd yn 1834 am awdl ar ‘Y Derwyddon’; soniai ei "
    "gyfoeswyr amdano fel dyn hoffus, dymunol a chyfeillgar, ac athro hynod lwyddiannus."),
   "https://biography.wales/article/s-WILL-TAL-1787")

_c("fw0712b-iolo-cottage", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Flemingston / Flimston (Trefflemin): "
   "Iolo’s cottage", _IOLO,
   ("By 1815 Iolo complained that his cottage ‘is now in a ruinous state uninhabited and uninhabitable’ (NLW 21410E); after "
    "his death his daughter Margaret (Peggy) composed an English poem on her father’s dilapidated cottage (NLW 21377B, "
    "pp. 30–1), which looks in vain for the hazel bower and the flowering shrubs of her father’s garden, and ends: ‘Dear "
    "flimston fare thee well adieu / Since all I lov’d in thee / Are borne off on the stream of time / Thou hast no charm "
    "for me / One wish I feel and only one / One boon I humbly crave / That I may be when life’s no more / Laid in my "  # feelings-ok (quotation)
    "Father’s grave.’",
    "Erbyn 1815 cwynai Iolo fod ei fwthyn ‘now in a ruinous state uninhabited and uninhabitable’ (LlGC 21410E); wedi ei "
    "farw lluniodd ei ferch Margaret (Peggy) gerdd Saesneg am fwthyn adfeiliedig ei thad (LlGC 21377B, tt. 30–1), sy’n "
    "chwilio’n ofer am y deildy cyll a llwyni blodeuog gardd ei thad, ac sy’n gorffen: ‘Dear flimston fare thee well "
    "adieu / Since all I lov’d in thee / Are borne off on the stream of time / Thou hast no charm for me / One wish I feel "  # feelings-ok (quotation)
    "and only one / One boon I humbly crave / That I may be when life’s no more / Laid in my Father’s grave.’"),
   _IO + "bro-trefflemin.php?lang=en")

_c("fw0712b-iolo-mason", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "The Stonemason", _IOLO,
   ("Iolo and his brothers were raised to their father’s trade and worked together in Glamorgan; after his mother’s death "
    "in 1770 he worked as a journeyman mason in south-west England; from the mid-1770s he had a business in Glamorgan, "
    "and ran his brother Thomas’s workshop in Wells for a short time in 1785; his advertisements offered chimney pieces, "
    "memorials and gravestones in stone and marble; surviving examples include a memorial for Anthony Jones, Llantwit "
    "Major, the tombstone of his father-in-law Rees Robert(s), St Mary Church, and work in Gileston; his sketches include "
    "a plan for the ideal cottage and a sketch of his home in Flemingston; Taliesin also learned the craft, and a handbill "
    "advertising their work from about 1805 survives (NLW 21418E); around 1789 Iolo discovered the Samson pillar-stone in "
    "the graveyard of St Illtud’s church, Llantwit Major.",
    "Magwyd Iolo a’i frodyr i grefft eu tad a buont yn gweithio gyda’i gilydd ym Morgannwg; wedi marw ei fam yn 1770 bu’n "
    "saer maen teithiol yn ne-orllewin Lloegr; o ganol y 1770au roedd ganddo fusnes ym Morgannwg, a bu’n rhedeg gweithdy "
    "ei frawd Thomas yn Wells am gyfnod byr yn 1785; cynigiai ei hysbysebion fanteli simnai, cofebion a cherrig beddau "
    "mewn carreg a marmor; ymhlith yr enghreifftiau sydd wedi goroesi mae cofeb i Anthony Jones, Llanilltud Fawr, carreg "
    "fedd ei dad-yng-nghyfraith Rees Robert(s), Llan-fair, a gwaith yn Silstwn; ymhlith ei frasluniau mae cynllun ar "
    "gyfer y bwthyn delfrydol a braslun o’i gartref yn Nhrefflemin; dysgodd Taliesin y grefft hefyd, ac mae hysbyslen o "
    "tua 1805 yn hysbysebu eu gwaith wedi goroesi (LlGC 21418E); tua 1789 darganfu Iolo garreg golofn Samson ym mynwent "
    "eglwys Illtud, Llanilltud Fawr."),
   _IO + "bywyd-saermaen.php?lang=en")

_c("fw0712b-iolo-gileston", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Gileston (Silstwn)", _IOLO,
   ("Iolo’s father, Edward Williams senior, lived at Gileston before he married and moved to Pennon, where Iolo was born; "
    "a grave in the churchyard is possibly an example of Iolo’s craftsmanship; Taliesin Williams kept a school in the "
    "village at one time.",
    "Roedd tad Iolo, Edward Williams yr hynaf, yn byw yn Silstwn cyn priodi a symud i Bennon, lle ganed Iolo; mae bedd "
    "yn y fynwent efallai’n enghraifft o grefftwaith Iolo; cadwodd Taliesin Williams ysgol yn y pentref am gyfnod."),
   _IO + "bro-silstwn.php?lang=en")

_c("fw0712b-iolo-shop", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Cowbridge (Y Bont-faen)", _IOLO,
   ("Cowbridge was a busy market town in Iolo’s time; he kept a bookshop and grocer’s there and wrote an untitled song "
    "advertising it (NLW 21410E, no. 29a), beginning ‘At Cowbridge the name of Ned Wiliams appears, / A shop-keeping Bard, "
    "having choicest of wares’, offering teas, spice, ‘fine American Rice’ and ‘The Christian free sugar from East India "
    "comes’, with ‘Rights of Man by Tom Paine’ for lovers of truth, and ending ‘For all favours due thanks from Ned "
    "Williams the Bard’; Iolo designed the plan for alterations to the town hall; to celebrate the centenary of his "
    "death in 1926 a memorial was erected on the site of his shop.",
    "Roedd y Bont-faen yn dref farchnad brysur yn oes Iolo; cadwodd siop lyfrau a siop groser yno a lluniodd gân "
    "ddideitl i’w hysbysebu (LlGC 21410E, rhif 29a), sy’n dechrau ‘At Cowbridge the name of Ned Wiliams appears, / A "
    "shop-keeping Bard, having choicest of wares’, gan gynnig te, sbeis, ‘fine American Rice’ a ‘The Christian free sugar "
    "from East India comes’, gyda ‘Rights of Man by Tom Paine’ i gariadon y gwir, ac sy’n gorffen ‘For all favours due "
    "thanks from Ned Williams the Bard’; Iolo a luniodd y cynllun i addasu neuadd y dref; i ddathlu canmlwyddiant ei "
    "farw yn 1926 codwyd cofeb ar safle ei siop."),
   _IO + "bro-bontfaen.php?lang=en")

_c("fw0712b-iolo-farmer", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "The agricultural commentator and farmer",
   _IOLO,
   ("In 1796 Iolo offered his services to the Board of Agriculture, which wanted a report on the agricultural economy of "
    "south Wales; he had read the Board’s first reports (1792 and 1794) and knew the country from his journeys collecting "
    "and copying manuscripts; he had inherited land from his father-in-law Rees Robert(s) in 1781 and two years later "
    "rented more land in Llandaff; as a farmer he experimented with Indian corn and followed the new techniques of Arthur "
    "Young and William Marshall; the farming came to an end when he was imprisoned for debt in August 1786; Walter Davies "
    "(Gwallter Mechain) wrote the report on south Wales, and from 1801 Iolo was persuaded to assist him; Davies relied "
    "heavily on Iolo’s papers, so that Iolo was to a large degree the unofficial co-author of A General View of the "
    "Agriculture and Domestic Economy of South Wales (2 vols, London, 1815).",
    "Yn 1796 cynigiodd Iolo ei wasanaeth i’r Bwrdd Amaeth, a oedd am gael adroddiad ar economi amaethyddol de Cymru; "
    "roedd wedi darllen adroddiadau cyntaf y Bwrdd (1792 ac 1794) ac yn adnabod y wlad o’i deithiau’n casglu a chopïo "
    "llawysgrifau; etifeddodd dir gan ei dad-yng-nghyfraith Rees Robert(s) yn 1781 a dwy flynedd wedyn rhentodd ragor o "
    "dir yn Llandaf; fel ffermwr arbrofodd ag india-corn a dilynodd ddulliau newydd Arthur Young a William Marshall; daeth "
    "y ffermio i ben pan garcharwyd ef am ddyled ym mis Awst 1786; Walter Davies (Gwallter Mechain) a ysgrifennodd yr "
    "adroddiad ar y de, ac o 1801 perswadiwyd Iolo i’w gynorthwyo; dibynnodd Davies yn drwm ar bapurau Iolo, fel mai Iolo "
    "i raddau helaeth oedd cyd-awdur answyddogol A General View of the Agriculture and Domestic Economy of South Wales "
    "(2 gyf., Llundain, 1815)."),
   _IO + "bywyd-sylwebydd.php?lang=en")

_c("fw0712b-iolo-unitarian", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Iolo Morganwg: the Unitarian", _IOLO,
   ("Iolo was baptized, married and buried in Anglican churches in the Vale of Glamorgan, yet from the early 1790s until "
    "his death he was a Unitarian, and proudly claimed to have founded the Unitarian Society of South Wales (1802); he "
    "campaigned for it until and after Unitarianism was made legal in 1813, organized preaching tours and published "
    "Salmau yr Eglwys yn yr Anialwch (1812); in Glamorgan and in ‘Y Smotyn Du’ (the Black Spot) of Cardiganshire and "
    "Carmarthenshire he was feted as the ‘father’ of the Unitarian movement; he once wrote: ‘Remember, as I have long "
    "lived so will I die in the unshaken belief of the doctrines of Unitarian Christianity.’",
    "Bedyddiwyd, priodwyd a chladdwyd Iolo mewn eglwysi Anglicanaidd ym Mro Morgannwg, ac eto o ddechrau’r 1790au hyd "
    "ei farw roedd yn Undodwr, a hawliai’n falch mai ef a sefydlodd Gymdeithas Undodaidd De Cymru (1802); ymgyrchodd "
    "drosti cyn ac wedi i Undodiaeth gael ei gwneud yn gyfreithlon yn 1813, trefnodd deithiau pregethu a chyhoeddodd "
    "Salmau yr Eglwys yn yr Anialwch (1812); ym Morgannwg ac yn ‘Y Smotyn Du’ yng Ngheredigion a Sir Gaerfyrddin fe’i "
    "clodforid fel ‘tad’ y mudiad Undodaidd; ysgrifennodd unwaith: ‘Remember, as I have long lived so will I die in the "
    "unshaken belief of the doctrines of Unitarian Christianity.’"),
   _IO + "bywyd-undodwr.php?lang=en")

_c("fw0712b-iolo-poet", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "The Poet and Hymnist", _IOLO,
   ("His early strict-metre poems are mainly love poems in the manner of Dafydd ap Gwilym; many were composed for his "
    "sweetheart ‘Euron’, Margaret (Peggy) Robert(s), whom he married in 1781: ‘Cywydd y Serch’, ‘Cywydd yr Anhun’, "
    "‘Cywydd i anfon y fwyalch at Euron’ and ‘Cywydd i Ddyfalu Serch’; they show clearly that he had mastered cerdd "
    "dafod; his free-metre poems often rework the triban, the verse form of Glamorgan, and praise rural Glamorgan above "
    "the city.",
    "Cerddi serch yn null Dafydd ap Gwilym yw ei gerddi caeth cynnar gan mwyaf; lluniwyd llawer i’w gariad ‘Euron’, "
    "Margaret (Peggy) Robert(s), a briododd yn 1781: ‘Cywydd y Serch’, ‘Cywydd yr Anhun’, ‘Cywydd i anfon y fwyalch at "
    "Euron’ a ‘Cywydd i Ddyfalu Serch’; dangosant yn glir ei fod wedi meistroli cerdd dafod; mae ei gerddi rhydd yn aml "
    "yn ailweithio’r triban, mesur Morgannwg, ac yn canmol Morgannwg wledig uwchlaw’r ddinas."),
   _IO + "bywyd-barddacemymydd.php?lang=en")

_c("fw0712b-iolo-letters", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "The Letter Writer", _IOLO,
   ("From 1770 until his death in 1826 Iolo was a regular correspondent; about 1,400 letters survive in his archive, "
    "about a third (some 430) in his own hand; most are in English; he filled every corner of his paper and wrote on any "
    "paper that came to hand, even flyers and printed advertisements; the letters are kept in six volumes in the "
    "National Library of Wales (NLW 21280E–21286E) and are among the most valuable sources for the cultural history of "
    "eighteenth-century Wales.",
    "O 1770 hyd ei farw yn 1826 bu Iolo’n llythyrwr cyson; mae tua 1,400 o lythyrau wedi goroesi yn ei archif, tua "
    "thraean (rhyw 430) yn ei law ei hun; Saesneg yw’r mwyafrif; llanwai bob cornel o’i bapur ac ysgrifennai ar unrhyw "
    "bapur wrth law, hyd yn oed hysbyslenni a hysbysebion printiedig; cedwir y llythyrau mewn chwe chyfrol yn "
    "Llyfrgell Genedlaethol Cymru (LlGC 21280E–21286E) ac maent ymhlith y ffynonellau mwyaf gwerthfawr i hanes "
    "diwylliannol Cymru’r ddeunawfed ganrif."),
   _IO + "bywyd-llythyrwr.php?lang=en")

_c("fw0712b-iolo-who", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Who was Iolo Morganwg?", _IOLO,
   ("He is considered an architect of the Welsh nation for his part in the eighteenth-century cultural renaissance; he "
    "was the first to suggest that Wales should have its own national institutions: a library, an academy, a museum and "
    "a folk museum; a self-taught polymath whose manuscripts range over poetry, folk songs, antiquities, architecture, "
    "agriculture, geology, language and dialect.",
    "Fe’i hystyrir yn un o benseiri’r genedl Gymreig am ei ran yn y dadeni diwylliannol yn y ddeunawfed ganrif; ef oedd "
    "y cyntaf i awgrymu y dylai Cymru gael ei sefydliadau cenedlaethol ei hun: llyfrgell, academi, amgueddfa ac "
    "amgueddfa werin; amryddawn hunanaddysgedig y mae ei lawysgrifau’n ymestyn dros farddoniaeth, caneuon gwerin, "
    "hynafiaethau, pensaernïaeth, amaethyddiaeth, daeareg, iaith a thafodiaith."),
   _IO + "bywyd.php?lang=en")

_c("fw0712b-iolo-taliesin", ("Iolo Morganwg project", "Prosiect Iolo Morganwg"), "Taliesin Williams (1787–1847)", _IOLO,
   ("Iolo’s only son; he was inaugurated an ovate in absentia at a Gorsedd in London in 1792, when only five years old; "
    "in 1814, at one of the Rocking-stone Gorseddau in Pontypridd, he came of age as a Druid; Iolo’s archive was "
    "entrusted to his care, and through the Cambrian societies that promoted the Gorsedd he kept up the momentum of "
    "Gorsedd meetings after Iolo’s death.",
    "Unig fab Iolo; fe’i hurddwyd yn ofydd yn ei absenoldeb mewn Gorsedd yn Llundain yn 1792, pan nad oedd ond pump oed; "
    "yn 1814, yn un o Orseddau’r Maen Chwŷf ym Mhontypridd, daeth i’w oed fel Derwydd; ymddiriedwyd archif Iolo i’w "
    "ofal, a thrwy’r cymdeithasau Cambriaidd a hyrwyddai’r Orsedd cadwodd gyfarfodydd yr Orsedd i fynd wedi marw Iolo."),
   _IO + "pobl-taliesinwilliams.php?lang=en")

# ---------------------------------------------------------------- Flemingston
ADD["town:town-flemingston"] = dict(
    en=[
        "## The Lady in the Fleming Chapel",
        "Long before Iolo, the village belonged to the Flemings, and they still lie at the heart of it. The church of St "
        "Michael is perhaps of the 1200s in origin, and much of the core of its walls is medieval. Early in the 1300s a "
        "south chapel was built onto it as a burial chapel for the Fleming family, and there, in a niche framed by slender "
        "columns, is the fine early fourteenth-century monument of Joan le Fleming.[[cite:fw0712b-cadw-church]]",
        "Look up, and the roof is the oldest woodwork in the church, for all the furniture is Victorian. The timber roofs of the nave and chancel "
        "are of the 1400s, with arched braces, three tiers of curved windbraces and carved bosses, and the bay that once "
        "stood above the rood screen is still ceiled. The square font, on its round stem, is of the late 1200s. In 1858 "
        "the church was restored, most likely by John Prichard, the diocesan architect; its bells date from that year and "
        "its windows are by Clayton and Bell. Cadw lists it at Grade II* as a medieval church that has kept its good "
        "character and a fine roof.[[cite:fw0712b-cadw-church]]",
        "The same restoration brought Iolo home in stone. In 1858, thirty-two years after his death, a monument was put "
        "up in the church to Edward Williams, Iolo Morganwg, stonemason, bard and antiquary.[[cite:fw0712b-cadw-church]]",
        "Outside, the Flemings’ world can still be traced. Samuel Lewis wrote of the remains of a castellated house by the "
        "churchyard, and today a castellated wall about 3.5 metres high still runs along the boundary between Flemingston "
        "Court and the churchyard, with an arched doorway and a stile into the churchyard. Built into it are the ruins of "
        "a building of the early 1500s: on its upper floor a very large fireplace of dressed stone shows that the room was "
        "an upper hall, and the later part beside it, still roofed, has a stone stair in its corner and a bread "
        "oven.[[cite:f11c-lewis-flemingston,fw0712b-cadw-ruins]]",
        "## Euron and the Hard Years",
        "Into this old village came a young mason with a poet’s heart. Many of Iolo’s early love poems in the strict "
        "metres, among them ‘Cywydd y Serch’ and ‘Cywydd i anfon y fwyalch at Euron’, were written for ‘Euron’, Margaret "
        "(Peggy) Roberts, and they show that he had already mastered cerdd dafod, the art of Welsh verse. He married her "
        "in 1781.[[cite:fw0712b-iolo-poet]] That same year he inherited land from her father, Rees Roberts, near Rumney "
        "outside Cardiff, and two years later he rented more at Llandaff, where he tried growing Indian corn and followed "
        "the new methods of the improving farmers of his day.[[cite:fw0712b-iolo-farmer,fw0712b-dwb-iolo]]",
        "Those were hard years. In August 1786 the farming came to an end when Iolo was imprisoned for debt, and by a "
        "tradition of the Vale his only son was born in Cardiff prison on 9 July 1787. The boy, Taliesin, was christened "
        "at Flemingston on 16 September, and afterwards the family came home to the village. Iolo and Peggy had four "
        "children in all.[[cite:fw0712b-iolo-farmer,fw0712b-dwb-taliesin,fw0712b-dwb-iolo]] When Iolo held his Gorsedd in "
        "London in 1792, little Taliesin, only five years old, was made an ovate in his absence.[[cite:fw0712b-iolo-taliesin]]",
        "## The Mason’s Yard",
        "At home in Flemingston, stone was his daily bread. Iolo and his brothers were raised to their father’s trade and "
        "worked together across Glamorgan, and his advertisements offered chimney pieces, memorials and gravestones in "
        "stone and marble. Work of his hand survives: a memorial to Anthony Jones at Llantwit Major, the gravestone of his "
        "father-in-law Rees Roberts at St Mary Church, and work at Gileston, where his father, Edward Williams the elder, "
        "had lived before his marriage.[[cite:fw0712b-iolo-mason,fw0712b-iolo-gileston]]",
        "He thought like an architect too. Among his surviving drawings are a plan for an ideal cottage and a sketch of "
        "his own home at Flemingston, and he drew the plan for altering the town hall of Cowbridge. A handbill of about "
        "1805 advertised the work of father and son together, for Taliesin also learned the mason’s craft. And around "
        "1789 Iolo’s trained eye found the Samson pillar-stone in the churchyard of St Illtud’s at Llantwit "
        "Major.[[cite:fw0712b-iolo-mason,fw0712b-iolo-shop]]",
        "## The Shop-Keeping Bard",
        "In nearby Cowbridge, the busy market town of his day, Iolo kept a bookshop and grocer’s, and he wrote a song to "
        "advertise it: ‘At Cowbridge the name of Ned Wiliams appears, / A shop-keeping Bard, having choicest of wares’. "
        "Its verses offered fragrant teas, spice and ‘fine American Rice’, and promised that ‘The Christian free sugar from "
        "East India comes’, while for lovers of truth there was the ‘Rights of Man by Tom Paine’. It ends with a bow: ‘For "
        "all favours due thanks from Ned Williams the Bard.’ In 1926, a hundred years after his death, a memorial was put "
        "up on the site of the shop.[[cite:fw0712b-iolo-shop]]",
        "## Letters From Flimston",
        "From the cottage, letters went out across Wales and beyond. From 1770 until his death Iolo wrote and received "
        "them without pause, and about 1,400 survive in his archive, some 430 of them in his own hand. Most are in "
        "English, and he filled every corner of the page, writing even on the backs of flyers and printed advertisements. "
        "They are kept in six large volumes in the National Library of Wales, and they are among the most valuable "
        "sources for the life and culture of Wales in the eighteenth century.[[cite:fw0712b-iolo-letters]]",
        "It was from here, too, that he dreamed of what Wales should have of its own. Iolo was the first to suggest that "
        "Wales should have its own national institutions: a library, an academy, a museum and a folk "
        "museum.[[cite:fw0712b-iolo-who]] It is fitting that his own papers, bound into volumes by Taliesin, are kept "
        "today in the National Library.[[cite:fw0712b-dwb-iolo]]",
        "## Fields, Hymns and a Free Mind",
        "When he came home from London in 1795, Iolo turned his mind to the land around him. In 1796 the Board of "
        "Agriculture wanted an account of the farming of south Wales, and Iolo was well "
        "fitted to help: he had read the Board’s first reports and knew the country from his long journeys after "
        "manuscripts. From 1801 he helped Walter Davies, Gwallter Mechain, who leaned so heavily on Iolo’s papers that Iolo "
        "was in large part the unseen co-author of A General View of the Agriculture and Domestic Economy of South Wales, "
        "published in 1815.[[cite:fw0712b-iolo-farmer,fw0712b-dwb-iolo]] In 1799 he set out once more through north "
        "Wales, gathering material for The Myvyrian Archaiology of Wales, of which he was one of the "
        "editors.[[cite:fw0712b-dwb-iolo]]",
        "His faith was his own as well. Baptized, married and at last buried in the churches of the Vale, from the early "
        "1790s Iolo was a Unitarian, and he was the leading spirit when the Unitarian Society of South Wales was founded in "
        "1802; it was he who drew up its rules, Rheolau a Threfniadau, published in 1803. In Glamorgan and in the ‘Black "
        "Spot’ of Cardiganshire and Carmarthenshire he was honoured as the father of the Unitarian cause. ‘Remember,’ he "
        "once wrote, ‘as I have long lived so will I die in the unshaken belief of the doctrines of Unitarian "
        "Christianity.’[[cite:fw0712b-iolo-unitarian,fw0712b-dwb-iolo]]",
        "## Peggy’s Farewell",
        "In his old age the cottage itself was failing. By 1815 Iolo wrote that it was ‘now in a ruinous state uninhabited "
        "and uninhabitable’.[[cite:fw0712b-iolo-cottage]] Yet the work went on. A new generation, the men of the "
        "provincial societies, looked on him as one of the principal authorities on the history and literature of Wales, "
        "and in his last years he was busy preparing Cyfrinach Beirdd Ynys Prydain, which Taliesin helped bring out in "
        "1829.[[cite:fw0712b-dwb-iolo,fw0712b-dwb-taliesin]]",
        "Taliesin kept the flame alight. He won the chair at the Cardiff eisteddfod of 1834 with an awdl on ‘Y Derwyddon’, "
        "the Druids, and in 1838 at Abergavenny the prize for an essay on Coelbren y Beirdd, the alphabet of the bards; "
        "and through the societies that championed the Gorsedd he kept its meetings going after his father was "
        "gone.[[cite:fw0712b-dwb-taliesin,fw0712b-iolo-taliesin]] Remembered as a likeable, friendly man and a remarkably "
        "good schoolmaster, he died at Merthyr Tydfil on 16 February 1847.[[cite:fw0712b-dwb-taliesin]]",
        "Iolo’s daughter Margaret, Peggy, wrote her own farewell to the village. After his death she wrote a poem on her "
        "father’s fallen cottage, looking in vain for the hazel bower and the flowering shrubs of his garden: ‘Dear "
        "flimston fare thee well adieu / Since all I lov’d in thee / Are borne off on the stream of time / Thou hast no "
        "charm for me.’ She asked for one thing only: ‘That I may be when life’s no more / Laid in my Father’s "
        "grave.’[[cite:fw0712b-iolo-cottage]]",
        "So the story of Flemingston runs from the Fleming lady in her niche to the bard remembered on the church wall: a "
        "small village on the high ground of the Vale that gave Wales one of the great makers of its "
        "nationhood.[[cite:fw0712b-iolo-who]]",
    ],
    cy=[
        "## Y Foneddiges yng Nghapel y Flemingiaid",
        "Ymhell cyn Iolo, i’r Flemingiaid y perthynai’r pentref, ac maent yn gorwedd yn ei galon o hyd. Efallai fod eglwys "
        "Sant Mihangel o’r 1200au yn wreiddiol, ac mae llawer o graidd ei muriau’n ganoloesol. Yn gynnar yn y 1300au "
        "codwyd capel deheuol wrthi yn gapel claddu i deulu Fleming, ac yno, mewn cilfach a fframiwyd gan golofnau main, "
        "mae cofeb gain Joan le Fleming o ddechrau’r bedwaredd ganrif ar ddeg.[[cite:fw0712b-cadw-church]]",
        "Edrychwch i fyny, a’r to yw’r gwaith coed hynaf yn yr eglwys, gan mai Fictoraidd yw’r dodrefn i gyd. Mae toeau pren corff yr eglwys a’r "
        "gangell o’r 1400au, gyda bresys bwaog, tair rhes o wyntfresys crwm a bothau cerfiedig, ac mae’r bae a safai "
        "unwaith uwchben y groglen wedi’i nenfydu o hyd. Mae’r bedyddfaen sgwâr, ar ei goes gron, o ddiwedd y 1200au. Yn "
        "1858 adferwyd yr eglwys, gan John Prichard, pensaer yr esgobaeth, fwy na thebyg; o’r flwyddyn honno y daw’r "
        "clychau, ac mae’r ffenestri gan Clayton and Bell. Mae Cadw yn ei rhestru ar Radd II* fel eglwys ganoloesol sydd "
        "wedi cadw’i chymeriad a tho gwych.[[cite:fw0712b-cadw-church]]",
        "Daeth yr un adferiad ag Iolo adref mewn carreg. Yn 1858, ddeuddeng mlynedd ar hugain wedi ei farw, codwyd cofeb "
        "yn yr eglwys i Edward Williams, Iolo Morganwg, saer maen, bardd a hynafiaethydd.[[cite:fw0712b-cadw-church]]",
        "Y tu allan, gellir olrhain byd y Flemingiaid o hyd. Ysgrifennodd Samuel Lewis am olion tŷ castellog ger y "
        "fynwent, a heddiw mae mur castellog tua 3.5 metr o uchder yn rhedeg o hyd ar hyd y ffin rhwng Flemingston Court "
        "a’r fynwent, gyda drws bwaog a chamfa i’r fynwent. Yn rhan ohono mae adfeilion adeilad o ddechrau’r 1500au: ar ei "
        "lawr uchaf mae lle tân mawr iawn o gerrig nadd yn dangos mai neuadd uchaf oedd yr ystafell, ac mae gan y rhan "
        "ddiweddarach wrth ei ochr, sydd â tho o hyd, risiau cerrig yn ei chornel a ffwrn "
        "fara.[[cite:f11c-lewis-flemingston,fw0712b-cadw-ruins]]",
        "## Euron a’r Blynyddoedd Caled",
        "I’r hen bentref hwn daeth saer maen ifanc â chalon bardd. Lluniwyd llawer o gerddi serch caeth cynnar Iolo, yn eu "
        "plith ‘Cywydd y Serch’ a ‘Cywydd i anfon y fwyalch at Euron’, i ‘Euron’, Margaret (Peggy) Roberts, ac maent yn "
        "dangos ei fod eisoes wedi meistroli cerdd dafod. Priododd hi yn 1781.[[cite:fw0712b-iolo-poet]] Yr un flwyddyn "
        "etifeddodd dir gan ei thad, Rees Roberts, yn Nhredelerch ger Caerdydd, a dwy flynedd wedyn rhentodd ragor yn "
        "Llandaf, lle rhoddodd gynnig ar dyfu india-corn a dilyn dulliau newydd ffermwyr blaengar ei "
        "ddydd.[[cite:fw0712b-iolo-farmer,fw0712b-dwb-iolo]]",
        "Blynyddoedd caled oedd y rhain. Ym mis Awst 1786 daeth y ffermio i ben pan garcharwyd Iolo am ddyled, ac yn ôl "
        "traddodiad yn y Fro ganed ei unig fab yng ngharchar Caerdydd ar 9 Gorffennaf 1787. Bedyddiwyd y bachgen, "
        "Taliesin, yn Nhrefflemin ar 16 Medi, ac wedyn daeth y teulu adref i’r pentref. Cafodd Iolo a Peggy bedwar o blant "
        "i gyd.[[cite:fw0712b-iolo-farmer,fw0712b-dwb-taliesin,fw0712b-dwb-iolo]] Pan gynhaliodd Iolo ei Orsedd yn "
        "Llundain yn 1792, urddwyd Taliesin bach, nad oedd ond pump oed, yn ofydd yn ei "
        "absenoldeb.[[cite:fw0712b-iolo-taliesin]]",
        "## Iard y Saer Maen",
        "Gartref yn Nhrefflemin, carreg oedd ei fara beunyddiol. Magwyd Iolo a’i frodyr i grefft eu tad a buont yn "
        "gweithio gyda’i gilydd ar hyd a lled Morgannwg, a chynigiai ei hysbysebion fanteli simnai, cofebion a cherrig "
        "beddau mewn carreg a marmor. Mae gwaith ei law wedi goroesi: cofeb i Anthony Jones yn Llanilltud Fawr, carreg "
        "fedd ei dad-yng-nghyfraith Rees Roberts yn Llan-fair, a gwaith yn Silstwn, lle bu ei dad, Edward Williams yr "
        "hynaf, yn byw cyn priodi.[[cite:fw0712b-iolo-mason,fw0712b-iolo-gileston]]",
        "Meddyliai fel pensaer hefyd. Ymhlith ei luniadau sydd wedi goroesi mae cynllun ar gyfer bwthyn delfrydol a "
        "braslun o’i gartref ei hun yn Nhrefflemin, ac ef a luniodd y cynllun i addasu neuadd y dref yn y Bont-faen. "
        "Hysbysebai hysbyslen o tua 1805 waith y tad a’r mab gyda’i gilydd, oherwydd dysgodd Taliesin grefft y saer maen "
        "hefyd. A thua 1789 darganfu llygad hyfforddedig Iolo garreg golofn Samson ym mynwent eglwys Illtud yn Llanilltud "
        "Fawr.[[cite:fw0712b-iolo-mason,fw0712b-iolo-shop]]",
        "## Y Bardd yn Cadw Siop",
        "Yn y Bont-faen gerllaw, tref farchnad brysur ei ddydd, cadwai Iolo siop lyfrau a siop groser, a lluniodd gân i’w "
        "hysbysebu: ‘At Cowbridge the name of Ned Wiliams appears, / A shop-keeping Bard, having choicest of wares’. "
        "Cynigiai’r penillion de persawrus, sbeis a ‘fine American Rice’, gan addo bod ‘The Christian free sugar from East "
        "India comes’, ac i gariadon y gwir roedd ‘Rights of Man by Tom Paine’. Mae’n gorffen ag ymgrymiad: ‘For all "
        "favours due thanks from Ned Williams the Bard.’ Yn 1926, gan mlynedd wedi ei farw, codwyd cofeb ar safle’r "
        "siop.[[cite:fw0712b-iolo-shop]]",
        "## Llythyrau o Drefflemin",
        "O’r bwthyn âi llythyrau allan ar draws Cymru a thu hwnt. O 1770 hyd ei farw bu Iolo’n eu hysgrifennu a’u derbyn "
        "yn ddi-baid, ac mae tua 1,400 wedi goroesi yn ei archif, rhyw 430 ohonynt yn ei law ei hun. Saesneg yw’r rhan "
        "fwyaf, a llanwai bob cornel o’r ddalen, gan ysgrifennu hyd yn oed ar gefn hysbyslenni a hysbysebion printiedig. "
        "Fe’u cedwir mewn chwe chyfrol fawr yn Llyfrgell Genedlaethol Cymru, ac maent ymhlith y ffynonellau mwyaf "
        "gwerthfawr i fywyd a diwylliant Cymru yn y ddeunawfed ganrif.[[cite:fw0712b-iolo-letters]]",
        "Oddi yma hefyd y breuddwydiodd am yr hyn a ddylai fod gan Gymru’n eiddo iddi’i hun. Iolo oedd y cyntaf i awgrymu "
        "y dylai Cymru gael ei sefydliadau cenedlaethol ei hun: llyfrgell, academi, amgueddfa ac amgueddfa "
        "werin.[[cite:fw0712b-iolo-who]] Mae’n addas mai yn y Llyfrgell Genedlaethol y cedwir ei bapurau ei hun heddiw, "
        "wedi’u rhwymo’n gyfrolau gan Taliesin.[[cite:fw0712b-dwb-iolo]]",
        "## Caeau, Emynau a Meddwl Rhydd",
        "Pan ddaeth adref o Lundain yn 1795, trodd Iolo ei feddwl at y tir o’i gwmpas. Yn 1796 roedd y "
        "Bwrdd Amaeth am gael disgrifiad o ffermio de Cymru, ac roedd Iolo’n gymwys iawn i helpu: roedd wedi "
        "darllen adroddiadau cyntaf y Bwrdd ac yn adnabod y wlad o’i deithiau hir ar ôl llawysgrifau. O 1801 bu’n "
        "cynorthwyo Walter Davies, Gwallter Mechain, a ddibynnodd mor drwm ar bapurau Iolo nes mai Iolo i raddau helaeth "
        "oedd cyd-awdur cudd A General View of the Agriculture and Domestic Economy of South Wales, a gyhoeddwyd yn "
        "1815.[[cite:fw0712b-iolo-farmer,fw0712b-dwb-iolo]] Yn 1799 aeth unwaith eto drwy’r gogledd, gan gasglu "
        "defnyddiau ar gyfer The Myvyrian Archaiology of Wales, yr oedd yn un o’i "
        "golygyddion.[[cite:fw0712b-dwb-iolo]]",
        "Roedd ei ffydd yn eiddo iddo’i hun hefyd. Er iddo gael ei fedyddio, ei briodi ac yn y diwedd ei gladdu yn "
        "eglwysi’r Fro, o ddechrau’r 1790au roedd Iolo’n Undodwr, ac ef oedd y prif ysgogydd pan sefydlwyd Cymdeithas "
        "Undodaidd De Cymru yn 1802; ef a luniodd ei rheolau, Rheolau a Threfniadau, a gyhoeddwyd yn 1803. Ym Morgannwg "
        "ac yn ‘Y Smotyn Du’ yng Ngheredigion a Sir Gaerfyrddin fe’i clodforid fel tad yr achos Undodaidd. ‘Cofiwch,’ "
        "ysgrifennodd unwaith, ‘fel y bûm fyw cyhyd felly y byddaf farw, yn y gred ddiysgog yn athrawiaethau Cristnogaeth "
        "Undodaidd.’[[cite:fw0712b-iolo-unitarian,fw0712b-dwb-iolo]]",
        "## Ffarwél Peggy",
        "Yn ei henaint roedd y bwthyn ei hun yn dadfeilio. Erbyn 1815 ysgrifennodd Iolo ei fod bellach mewn cyflwr "
        "adfeiliedig, heb neb yn byw ynddo a heb fod yn bosibl byw ynddo.[[cite:fw0712b-iolo-cottage]] Ac eto aeth y "
        "gwaith yn ei flaen. Edrychai cenhedlaeth newydd, gwŷr y cymdeithasau taleithiol, arno fel un o’r prif awdurdodau "
        "ar hanes a llenyddiaeth Cymru, ac yn ei flynyddoedd olaf roedd yn brysur yn paratoi Cyfrinach Beirdd Ynys "
        "Prydain, a helpodd Taliesin i’w dwyn allan yn 1829.[[cite:fw0712b-dwb-iolo,fw0712b-dwb-taliesin]]",
        "Cadwodd Taliesin y fflam ynghyn. Enillodd y gadair yn eisteddfod Caerdydd yn 1834 am awdl ar ‘Y Derwyddon’, ac "
        "yn 1838 yn y Fenni y wobr am draethawd ar Goelbren y Beirdd, gwyddor y beirdd; a thrwy’r cymdeithasau a "
        "hyrwyddai’r Orsedd cadwodd ei chyfarfodydd i fynd wedi i’w dad "
        "fynd.[[cite:fw0712b-dwb-taliesin,fw0712b-iolo-taliesin]] Fe’i cofir fel dyn hoffus a chyfeillgar ac athro hynod "
        "dda, a bu farw ym Merthyr Tudful ar 16 Chwefror 1847.[[cite:fw0712b-dwb-taliesin]]",
        "Lluniodd merch Iolo, Margaret, Peggy, ei ffarwél ei hun i’r pentref. Wedi ei farw ysgrifennodd gerdd am fwthyn "
        "adfeiliedig ei thad, gan chwilio’n ofer am y deildy cyll a llwyni blodeuog ei ardd: ‘Dear flimston fare thee well "
        "adieu / Since all I lov’d in thee / Are borne off on the stream of time / Thou hast no charm for me’ (Ffarwél, "
        "annwyl Drefflemin, gan fod y cyfan a gerais ynot wedi’u dwyn ymaith ar ffrwd amser, nid oes swyn ynot i mi). Un "
        "peth yn unig a ofynnodd: ‘That I may be when life’s no more / Laid in my Father’s grave’, sef cael ei rhoi, pan "
        "ddôi ei hoes i ben, ym medd ei thad.[[cite:fw0712b-iolo-cottage]]",
        "Felly mae stori Trefflemin yn rhedeg o’r foneddiges Fleming yn ei chilfach i’r bardd a gofir ar fur yr eglwys: "
        "pentref bach ar dir uchel y Fro a roddodd i Gymru un o seiri mawr ei chenedligrwydd.[[cite:fw0712b-iolo-who]]",
    ],
)
