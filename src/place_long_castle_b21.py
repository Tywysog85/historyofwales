"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b21:
Penhow Castle (new place "penhow-castle"), St Quintin's Castle, Llanblethian (new place "st-quintins-castle"), Weobley
Castle in Gower (new place "weobley-castle") and Newport Castle on the Usk in Gwent (new place "newport-castle-gwent"; the
castle at Newport in Pembrokeshire is the older place "newport-castle-pembrokeshire"). Same format as src/place_long.py.
None of the four had a place, a LONG, a GROW or a five-minute ADD before, so nothing was taken out of other files.

New sources, prefix cb21-, each opened and read on 7 December 2026: Cadw's full listed-building reports 3078 (Penhow), 2997
(Newport), 13146 (St Quintin's) and 11534 (Weobley); Cadw's scheduled-monument reports GM094 (record 3389) and GM010 (record
137); Cadw's visitor pages for Newport and Weobley and "More about Weobley Castle"; William Coxe, An Historical Tour in
Monmouthshire (1801); G. T. Clark, Mediaeval Military Architecture in England (1884), vol. I, and The Land of Morgan (1883);
G. T. Clark, Cartae et alia munimenta ... de Glamorgancia (1910), vols. III–V; J. E. Lloyd, A History of Wales (1911), vol. II;
Brut y Tywysogion, ed. John Williams ab Ithel (1860); Samuel Lewis, A Topographical Dictionary of Wales (1849) and of England
(1848) on British History Online. Older keys (cb18-, cs-, mm-, cf-, nc-, t3c-, cb12-, ddf-, sp-, bk3b-, d4a-, tu-, cb16-,
cb05-, k3-, pm-, ps-) are reused for what their notes say. Left out for want of a source that could be opened: the
excavations at Penhow (Wrathmell, 1976–9), Bradney's account of Penhow, and most of the twentieth-century story of Penhow and
Newport castles; Penhow is shorter than the others for that reason.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHOW = "https://www.british-history.ac.uk/topographical-dict/wales/"
_BHOE = "https://www.british-history.ac.uk/topographical-dict/england/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
         "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_LOM = ("G. T. Clark (London: Wyman and Sons, 1883); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1883); Internet Archive")
_CARTAE = ("ed. G. T. Clark (Cardiff: William Lewis, 2nd edition, 1910); Internet Archive",
           "gol. G. T. Clark (Caerdydd: William Lewis, ail argraffiad, 1910); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWISW = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_LEWISE = ("Samuel Lewis (London, 1848); British History Online", "Samuel Lewis (Llundain, 1848); British History Online")
_BRUT = ("ed. John Williams ab Ithel (London: Longman, 1860); Internet Archive", "gol. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")

# ---------- Penhow ----------
_s("cb21-cadw-penhow", "Cadw listed building 3078", "Adeilad rhestredig Cadw 3078",
   "Penhow Castle (listed building 3078), full report", *_CADW,
   "Set high on a hilltop above the Newport to Chepstow road, beyond the parish church, reached by a drive with relocated "
   "stone gatepiers from Spring Court, Gloucestershire; a later twelfth or early thirteenth-century keep with an added "
   "curtain wall, built as a moated and fortified stone manor house with a central courtyard; improvements in the fourteenth "
   "century, the present hall in the fifteenth, a major enlargement on the north side in the later seventeenth, partly "
   "remodelled in the late eighteenth with a Georgian front; Penhow was first part of the lands of Caradog ap Gruffudd, and "
   "by 1129 a stronghold had been set up by Sir Roger de St Maur; the St Maurs (later Seymour) married into local families "
   "such as Bowles, whose heraldry is in a Great Hall window; in the sixteenth century it passed by marriage to the "
   "Somersets; unlike most Monmouthshire castles it came through the Civil War, and in 1674 it was bought by Thomas Lewis of "
   "St Pierre; bought in 1861 by the Perry-Herrick family and in 1914 by Lord Rhondda; restored by Stephen Weeks from 1973, "
   "with features brought from elsewhere; built of local sandstone rubble; the three-storey buttressed Keep Tower is the "
   "oldest part; the courtyard is entered over a modern drawbridge; the Moat Room has a window from Aberpergwm House, Neath, "
   "and a sixteenth-century ceiling from a house in Devon; the Lower Hall dates from the fifteenth-century work; a spiral "
   "stair leads to the Great Hall with its large fifteenth-century chimneypiece, linked to the first-floor Keep or Garrison "
   "Room, above which is the Seymour Chamber, rebuilt as a medieval bedchamber; the later seventeenth-century Old Parlour and "
   "Dining Room have bolection panelling, marbled and walnut-painted finishes and black and white marble floors, and the "
   "staircase has barley-twist balusters; listed Grade II* as a fortified medieval manor house with exceptionally fine "
   "Restoration interiors.",
   "Yn uchel ar ben bryn uwchben y ffordd o Gasnewydd i Gas-gwent, y tu hwnt i eglwys y plwyf, a’r dreif yn mynd heibio i "
   "bileri giât a symudwyd o Spring Court, swydd Gaerloyw; gorthwr o ddiwedd y ddeuddegfed ganrif neu ddechrau’r drydedd ar "
   "ddeg gyda llenfur wedi’i ychwanegu, a godwyd yn faenordy carreg caerog â ffos a chwrt canolog; gwelliannau yn y "
   "bedwaredd ganrif ar ddeg, y neuadd bresennol yn y bymthegfed, ehangu mawr ar yr ochr ogleddol yn niwedd yr ail ganrif ar "
   "bymtheg, ac ailwampio rhannol yn niwedd y ddeunawfed gyda ffrynt Sioraidd; roedd Pen-hŵ yn rhan o diroedd Caradog ap "
   "Gruffudd i ddechrau, ac erbyn 1129 roedd Syr Roger de St Maur wedi codi amddiffynfa yma; priododd teulu St Maur (Seymour "
   "wedyn) i deuluoedd lleol fel Bowles, y mae eu herodraeth mewn ffenestr yn y Neuadd Fawr; yn yr unfed ganrif ar bymtheg "
   "aeth trwy briodas i deulu Somerset; yn wahanol i’r rhan fwyaf o gestyll sir Fynwy daeth drwy’r Rhyfel Cartref, ac yn "
   "1674 fe’i prynwyd gan Thomas Lewis o St Pierre; fe’i prynwyd yn 1861 gan deulu Perry-Herrick ac yn 1914 gan yr "
   "Arglwydd Rhondda; fe’i hadferwyd gan Stephen Weeks o 1973 ymlaen, gyda nodweddion a ddaeth o fannau eraill; tywodfaen "
   "rwbel lleol; Tŵr y Gorthwr tri llawr â bwtresi yw’r rhan hynaf; eir i’r cwrt dros bont godi fodern; mae gan Ystafell y "
   "Ffos ffenestr o Dŷ Aberpergwm, Castell-nedd, a nenfwd o’r unfed ganrif ar bymtheg o dŷ yn Nyfnaint; o’r gwaith yn y "
   "bymthegfed ganrif y daw’r Neuadd Isaf; mae grisiau tro yn arwain i’r Neuadd Fawr a’i lle tân mawr o’r bymthegfed ganrif, "
   "sy’n cysylltu ag Ystafell y Gorthwr neu’r Garsiwn ar y llawr cyntaf, ac uwch ei phen Siambr Seymour, a ailgodwyd yn "
   "ystafell wely ganoloesol; mae gan y Parlwr Hen a’r Ystafell Fwyta o ddiwedd yr ail ganrif ar bymtheg baneli bolection, "
   "gorffeniad marmor a chnau Ffrengig wedi’i baentio, a lloriau marmor du a gwyn, ac mae balwstrau tro haidd ar y grisiau; "
   "rhestredig Gradd II* fel maenordy caerog canoloesol gyda thu mewn eithriadol o gain o gyfnod yr Adferiad.",
   _LB + "3078")
_s("cb21-coxe-penhow", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapters 4–5, pp. 29–32: the road to Penhow; the castle of Penhow", *_COXE,
   "West of Caerwent Coxe followed the course of the Roman road, the Julia Strata, whose traces he several times saw; the road runs in a valley bounded by ridges of wooded hills, ‘which converge near Penhow, and form a "
   "narrow pass, once commanded by the castle’; the author of the Secret Memoirs of Monmouthshire wrote that six castles "
   "compassed the forest or chase of Wentwood: Dinham, Penhow, Pencoed, Llanfaches, Llanfair and Castroggy; Penhow was ‘the "
   "ancient possession of the illustrious Seymour family’, written St Maur in Camden, from a place of that name in "
   "Normandy; in 1240 Sir William Seymour, by the aid of Gilbert Marshal, earl of Pembroke, won Undy and Penhow; in 1270 Sir "
   "William Seymour lived at the castle and had the right of house-bote and hay-bote belonging to Penhow, and his son Sir "
   "Roger, a juror summoned to Chepstow, had the same for his house at Undy; in the reign of Edward II the family divided: "
   "the elder brother Sir John stayed at Penhow, and the younger, Sir Roger, married Cecilia, co-heiress of John de "
   "Beauchamp, baron of Hache, moved to Somerset and became ancestor of the dukes of Somerset and Northumberland; when the "
   "Penhow line ended, the castle passed to the Bowlays or Bowles family, who bore the Seymour arms, and then through a "
   "daughter to Sir George Somerset of Badmondisfield, Suffolk, third son of Charles, first earl of Worcester; it was bought "
   "by the Lewis family in 1694, and in 1714, seized for a debt to the crown, it was sold to Edward Lloyd of Bristol; in "
   "Coxe’s day part was a farmhouse, with a square battlemented tower and low walls; ‘the situation is wild and romantic’, on "
   "a rise in a retired vale thickly clothed with forests; the little church beside it is dedicated to St John the Baptist, "
   "and in Enderbie’s time the Seymour arms were cut in stone and painted in its glass; Pencoed castle stands about two "
   "miles south-west.",
   "I’r gorllewin o Gaer-went dilynodd Coxe gwrs y ffordd Rufeinig, y Julia Strata, y gwelodd ei holion sawl gwaith; mae’r ffordd yn rhedeg mewn dyffryn rhwng cribau o fryniau coediog ‘sy’n cyfarfod ger Pen-hŵ "
   "ac yn ffurfio bwlch cul a fu unwaith dan reolaeth y castell’; ysgrifennodd awdur y Secret Memoirs of Monmouthshire fod "
   "chwe chastell o amgylch fforest neu helfa Coed Gwent: Dinham, Pen-hŵ, Pencoed, Llanfaches, Llanfair a Chastroggy; roedd "
   "Pen-hŵ yn ‘hen eiddo i deulu enwog Seymour’, a ysgrifennir St Maur gan Camden, o le o’r enw hwnnw yn Normandi; yn 1240 "
   "enillodd Syr William Seymour, gyda chymorth Gilbert Marshal, iarll Penfro, Wndi a Phen-hŵ; yn 1270 roedd Syr William "
   "Seymour yn byw yn y castell ac â hawl i goed tŷ a choed perth a berthynai i Ben-hŵ, a chafodd ei fab Syr Roger, rheithiwr "
   "a wysiwyd i Gas-gwent, yr un hawl i’w dŷ yn Wndi; yn nheyrnasiad Edward II rhannodd y teulu: arhosodd y brawd hŷn, Syr "
   "John, ym Mhen-hŵ, a phriododd yr iau, Syr Roger, Cecilia, cyd-aeres John de Beauchamp, barwn Hache, symud i Wlad yr Haf a "
   "dod yn gyndad i ddugiaid Somerset a Northumberland; pan ddaeth llinach Pen-hŵ i ben aeth y castell i deulu Bowlays neu "
   "Bowles, a ddygai arfau Seymour, ac yna trwy ferch i Syr George Somerset o Badmondisfield, Suffolk, trydydd mab Charles, "
   "iarll cyntaf Caerwrangon; fe’i prynwyd gan deulu Lewis yn 1694, ac yn 1714, wedi’i atafaelu am ddyled i’r goron, fe’i "
   "gwerthwyd i Edward Lloyd o Fryste; yn nyddiau Coxe roedd rhan yn ffermdy, gyda thŵr sgwâr â bylchfuriau a muriau isel; "
   "‘mae’r safle’n wyllt a rhamantus’, ar godiad tir mewn dyffryn diarffordd yn drwch o goed; cysegrwyd yr eglwys fach "
   "wrth ei ymyl i Sant Ioan Fedyddiwr, ac yn nyddiau Enderbie roedd arfau Seymour wedi’u cerfio mewn carreg a’u paentio yn "
   "ei gwydr; saif castell Pencoed tua dwy filltir i’r de-orllewin.",
   _AO + "historicaltourin00coxe")
_s("cb21-clark-penhow", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 112 and 148", *_CLARK,
   "Besides the great castles of Gwent there were ‘several smaller castles or fortified houses, the centre of private "
   "estates’, among them the castles bordering the chase of Wentwood: Dinham, ‘Penhow, the cradle of the House of "
   "Seymour’, Pencoed, Llanfair and Castroggy (p. 112); ‘among the latest rectangular keeps should be mentioned the tower at "
   "Penhow, Monmouthshire, the cradle of the house of Seymour’: small, without pilasters and with scarcely any Norman "
   "features, belonging to the Early English period (p. 148).",
   "Heblaw cestyll mawr Gwent roedd ‘sawl castell llai neu dŷ caerog, canolbwynt ystadau preifat’, yn eu plith y cestyll ar "
   "ffin helfa Coed Gwent: Dinham, ‘Pen-hŵ, crud Tŷ Seymour’, Pencoed, Llanfair a Chastroggy (t. 112); ‘ymhlith y gorthwyr "
   "petryal diweddaraf dylid enwi’r tŵr ym Mhen-hŵ, sir Fynwy, crud tŷ Seymour’: bychan, heb bilastrau a heb fawr ddim o "
   "nodweddion y Normaniaid, yn perthyn i gyfnod y Gothig Seisnig Cynnar (t. 148).",
   _AO + "medivalmilitarya01clar")
_s("cb21-lewis-penhow", "Lewis, Topographical Dictionary of England", "Lewis, Topographical Dictionary of England",
   "A Topographical Dictionary of England (1848): Penhow", *_LEWISE,
   "Penhow (St John the Baptist), a parish in the hundred of Caldicot, county of Monmouth, 5½ miles east by south of "
   "Caerleon, with 252 people; about 1,600 acres, of which 600 are wood; ‘some remains still exist of Penhow Castle, which "
   "belonged to the illustrious family of Seymour’; ‘the situation is exceedingly picturesque, on an eminence above the road "
   "from Chepstow to Newport’.",
   "Pen-hŵ (Sant Ioan Fedyddiwr), plwyf yng nghantref Cil-y-coed, sir Fynwy, 5½ milltir i’r dwyrain wrth y de o Gaerllion, "
   "gyda 252 o bobl; tua 1,600 erw, a 600 ohonynt yn goed; ‘mae peth olion o hyd o Gastell Pen-hŵ, a berthynai i deulu "
   "enwog Seymour’; ‘mae’r safle’n hynod o bictiwrésg, ar godiad tir uwchben y ffordd o Gas-gwent i Gasnewydd’.",
   _BHOE + "pp545-549a")

# ---------- Newport ----------
_s("cb21-cadw-newport", "Cadw listed building 2997", "Adeilad rhestredig Cadw 2997",
   "Newport Castle (listed building 2997), full report", *_CADW,
   "Beside the River Usk, in the angle of Newport Bridge and the Old Green interchange; Newport was the chief town of the "
   "lordship of Wentloog (Gwynllŵg), which was within the lordship of Glamorgan until 1314; the castle was built between "
   "1327 and 1368 by Hugh d’Audele or his son-in-law Ralph, Earl of Stafford, replacing an earlier motte-and-bailey on Stow "
   "Hill near St Woolos’ church, and may never have been finished on the town side; improved in 1436–47 for Humphrey "
   "Stafford, first Duke of Buckingham; after the execution of the third duke in 1521 the castle declined and the town "
   "crept in; late nineteenth-century photographs show a brewery built into the ruins; red sandstone with pale grey banding; "
   "the three towers along the river survive: the semi-octagonal north tower with the remains of the hall beside it, the "
   "great central tower with its water gate, ribbed vaulting with floral bosses and an octagonal turret, and the south tower, "
   "raised by Humphrey Stafford, which held the lord’s rooms; listed Grade II*, with St Woolos ‘virtually the only survivor "
   "from Newport’s medieval past’; scheduled monument MM009.",
   "Ger afon Wysg, yn yr ongl rhwng Pont Casnewydd a chyfnewidfa’r Old Green; Casnewydd oedd prif dref arglwyddiaeth "
   "Gwynllŵg, a oedd o fewn arglwyddiaeth Morgannwg hyd 1314; codwyd y castell rhwng 1327 a 1368 gan Hugh d’Audele neu ei "
   "fab-yng-nghyfraith Ralph, Iarll Stafford, yn lle mwnt a beili cynharach ar Fryn Stow ger eglwys Gwynllyw, ac efallai na "
   "orffennwyd ef byth ar ochr y dref; fe’i gwellwyd yn 1436–47 i Humphrey Stafford, Dug cyntaf Buckingham; wedi dienyddio’r "
   "trydydd dug yn 1521 dirywiodd y castell a chau’r dref amdano; mae lluniau o ddiwedd y bedwaredd ganrif ar bymtheg yn "
   "dangos bragdy wedi’i godi yn yr adfeilion; tywodfaen coch â bandiau llwyd golau; mae’r tri thŵr ar lan yr afon yn aros: "
   "y tŵr gogleddol hanner wythonglog a gweddillion y neuadd wrth ei ymyl, y tŵr canol mawr a’i borth dŵr, ei gromen asennog "
   "â bosau blodeuog a’i dyred wythonglog, a’r tŵr deheuol, a godwyd yn uwch gan Humphrey Stafford, lle roedd ystafelloedd "
   "yr arglwydd; rhestredig Gradd II*, gydag eglwys Gwynllyw ‘bron yr unig oroeswr o orffennol canoloesol Casnewydd’; heneb "
   "gofrestredig MM009.",
   _LB + "2997")
_s("cb21-cadw-newport-visit", "Cadw, Newport Castle", "Cadw, Castell Casnewydd",
   "Newport Castle: visit page", *_CADW,
   "‘Final remains of a significant waterfront fortress’: largely swallowed up by the modern city, the castle is best seen "
   "from the bridge across the Usk, where the central tower with its water dock comes into view, flanked by towers at the "
   "north and south ends; the curtain wall was once surrounded by a deep moat, filled with water at high tide; built in the "
   "fourteenth century, it replaced an earlier motte-and-bailey castle near the cathedral on Stow Hill; free, viewed from "
   "outside; the grounds flood at high tide.",
   "‘Gweddillion olaf caer bwysig ar lan y dŵr’: wedi’i lyncu i raddau helaeth gan y ddinas fodern, gwelir y castell orau o’r "
   "bont dros afon Wysg, lle daw’r tŵr canol a’i ddoc dŵr i’r golwg, gyda thyrau ym mhen gogleddol a deheuol; roedd ffos "
   "ddofn o amgylch y llenfur unwaith, a’i llenwi â dŵr ar lanw uchel; fe’i codwyd yn y bedwaredd ganrif ar ddeg, yn lle "
   "castell mwnt a beili cynharach ger yr eglwys gadeiriol ar Fryn Stow; am ddim, i’w weld o’r tu allan; mae’r tir dan ddŵr "
   "ar lanw uchel.",
   "https://cadw.gov.wales/visit/places-to-visit/newport-castle")
_s("cb21-coxe-newport", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 7, pp. 45–52: Newport, its bridge and castle", *_COXE,
   "The new stone bridge of five arches over the Usk had just been built by David Edwards, son of the builder of the bridge "
   "at Pontypridd, replacing a timber bridge; the usual height of the tide is thirty-six feet and it has risen to forty-two; "
   "‘Newport, anciently called in Welsh Castell Newydd, or New Castle’, probably to tell it from Caerleon, the old port and "
   "the old castle; the shell of the castle stands near the bridge on the right bank of the Usk, built of rubble with hewn "
   "quoins; in the middle of the river side a square tower, flanked with small turrets, holding a vaulted ‘state room’, "
   "with a sally-port beneath to the river under ‘a beautiful gothic arch, once defended by a portcullis, the groove of "
   "which is still visible’; octagon towers at each end, one inhabited; the remains of the baronial hall with a large "
   "fireplace and richly decorated windows; Coxe first thought, with Grose, that it guarded only the river crossing, but "
   "his friend Mr Evans showed that it had a deep moat, recently filled with earth from the canal, and strong walls towards "
   "the town, and a Castle Green, now wharves, joined by a drawbridge; Robert, Earl of Gloucester, probably built the "
   "castle; in 1173 men of the earl’s garrison killed Owain son of Iorwerth as he went to treat with King Henry under safe "
   "conduct, and his father carried fire and sword to the gates of Hereford and Gloucester; after the death of Gilbert de "
   "Clare the castle and town went to his sister Margaret, wife of Hugh de Audley, but she was forced to give them up to "
   "Hugh le Despenser, who obtained a charter for the burgesses; on Despenser’s fall Newport went back to Audley and through "
   "his daughter Margaret to Ralph, Earl of Stafford, who fought at Crécy in the van under the Black Prince, and sixty men "
   "with lances were raised from his lordships of Newport and Netherwent; the Staffords held it until Edward, third Duke of "
   "Buckingham, was executed, when Henry VIII seized it; later it passed to the Herberts of St Julian’s, to Lord Herbert of "
   "Cherbury, to the Earl of Powis, and was sold to Charles Van of Llanwern; the tower by the bridge went by lease to the "
   "Rev. Mr Burgh, whose daughter was the first wife of Thomas Johnes, MP for Cardiganshire, and from them it had lately "
   "been bought by the Marquess of Worcester; the rest was exchanged with William Kemeys of Maindee.",
   "Roedd y bont garreg newydd bum bwa dros afon Wysg newydd ei chodi gan David Edwards, mab adeiladydd y bont ym Mhontypridd, "
   "yn lle pont bren; uchder arferol y llanw yw tri deg chwech troedfedd ac mae wedi codi i bedwar deg dau; ‘gelwid "
   "Casnewydd gynt yn Gymraeg yn Castell Newydd’, i’w wahaniaethu, mae’n debyg, oddi wrth Gaerllion, yr hen borthladd a’r "
   "hen gastell; saif cragen y castell ger y bont ar lan dde afon Wysg, o rwbel â chonglfeini nadd; yng nghanol ochr yr "
   "afon mae tŵr sgwâr â thyredau bach, ac ynddo ‘ystafell wladol’ gromennog, gyda phorth sali oddi tano i’r afon dan ‘fwa "
   "gothig hardd, a amddiffynnwyd unwaith gan borthcwlis, y mae ei rigol i’w gweld o hyd’; tyrau wythonglog ym mhob pen, un "
   "yn gartref; gweddillion y neuadd farwnol gyda lle tân mawr a ffenestri addurnedig; tybiodd Coxe i ddechrau, gyda Grose, "
   "mai gwarchod croesfan yr afon yn unig a wnâi, ond dangosodd ei gyfaill Mr Evans fod ganddo ffos ddofn, a lanwyd yn "
   "ddiweddar â phridd o’r gamlas, a muriau cryf tua’r dref, a Lawnt y Castell, glanfeydd bellach, wedi’i chysylltu â phont "
   "godi; Robert, Iarll Caerloyw, a gododd y castell, yn ôl pob tebyg; yn 1173 lladdodd gwŷr o garsiwn yr iarll Owain fab "
   "Iorwerth wrth iddo fynd i drafod gyda’r Brenin Harri dan addewid diogelwch, a dug ei dad dân a chleddyf hyd byrth "
   "Henffordd a Chaerloyw; wedi marw Gilbert de Clare aeth y castell a’r dref i’w chwaer Margaret, gwraig Hugh de Audley, "
   "ond gorfodwyd hi i’w hildio i Hugh le Despenser, a gafodd siarter i’r bwrdeisiaid; pan gwympodd Despenser aeth "
   "Casnewydd yn ôl i Audley a thrwy ei ferch Margaret i Ralph, Iarll Stafford, a ymladdodd yn Crécy ym mlaen y fyddin dan y "
   "Tywysog Du, a chodwyd trigain o wŷr â gwaywffyn o’i arglwyddiaethau yng Nghasnewydd a Gwent Is Coed; daliodd teulu "
   "Stafford ef nes dienyddio Edward, trydydd Dug Buckingham, pan gipiodd Harri VIII ef; wedyn aeth i Herbertiaid St "
   "Julian’s, i’r Arglwydd Herbert o Cherbury, i Iarll Powis, ac fe’i gwerthwyd i Charles Van o Lanwern; aeth y tŵr ger y "
   "bont ar les i’r Parch. Mr Burgh, yr oedd ei ferch yn wraig gyntaf i Thomas Johnes, AS sir Aberteifi, a newydd ei brynu "
   "ganddynt yr oedd Ardalydd Caerwrangon; cyfnewidiwyd y gweddill â William Kemeys o Faendy.",
   _AO + "historicaltourin00coxe")
_s("cb21-lewis-newport", "Lewis, Topographical Dictionary of England", "Lewis, Topographical Dictionary of England",
   "A Topographical Dictionary of England (1848): Newport, Monmouthshire", *_LEWISE,
   "Newport, in the parish of St Woollos, hundred of Wentlloog; called by Giraldus ‘Novus Burgus’, the New Town, in "
   "contrast to the ancient city of Caerleon; ‘Here Robert, Earl of Gloucester, natural son of Henry I., erected a castle for "
   "the defence of his possessions, denominated Castell Newydd, or New Castle’; it came down through several noble families "
   "until, on the execution of Edward, Duke of Buckingham, it was seized with the lordship by Henry VIII; the town lies on "
   "the Usk about four miles from its junction with the Severn, crossed by a stone bridge; a great dock opened in October "
   "1842; iron and coal were the chief exports; the first charter appears to have been granted by Edward II; the tower of St "
   "Woollos is said to have been built by Henry III as a reward for the townsmen’s resistance to Simon de Montfort.",
   "Casnewydd, ym mhlwyf Gwynllyw, cantref Gwynllŵg; a elwir gan Gerallt ‘Novus Burgus’, y Dref Newydd, mewn cyferbyniad â "
   "hen ddinas Caerllion; ‘Yma cododd Robert, Iarll Caerloyw, mab anghyfreithlon Harri I, gastell i amddiffyn ei eiddo, a "
   "elwid Castell Newydd’; daeth i lawr trwy sawl teulu bonheddig nes, wedi dienyddio Edward, Dug Buckingham, i Harri VIII "
   "ei gipio gyda’r arglwyddiaeth; saif y dref ar afon Wysg tua phedair milltir o’i chymer â Hafren, gyda phont garreg "
   "drosti; agorodd doc mawr yn Hydref 1842; haearn a glo oedd y prif allforion; ymddengys mai Edward II a roddodd y siarter "
   "gyntaf; dywedir i Harri III godi tŵr Gwynllyw yn wobr am wrthwynebiad y trefwyr i Simon de Montfort.",
   _BHOE + "pp398-403")
_s("cb21-brut-1172", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, pp. 218–219 (the year 1172)", *_BRUT,
   "After the king had gone from Cardiff ‘as far as Newcastle upon Usk’ (y Castell Newydd ar Wysg), he sent for Iorwerth "
   "son of Owain to come and discuss peace, with a safe conduct for himself and his sons; as Owain son of Iorwerth, ‘a "
   "finely grown and amiable young man’, was getting ready to go with his father to the king’s court, a man of the earl of "
   "Bristol (Gloucester) met him on the road from Cardiff and killed him; then his father, with his brother Hywel and many "
   "others, no longer trusting the king, laid waste the king’s land as far as Hereford and Gloucester; the king went to "
   "France, ‘after appointing the lord Rhys to be justice over the whole of South Wales’.",
   "Wedi i’r brenin fynd o Gaerdydd ‘hyd y Castell Newydd ar Wysg’, anfonodd at Iorwerth ab Owain i ddod i drafod heddwch, "
   "gydag addewid diogelwch iddo ef a’i feibion; fel yr oedd Owain ab Iorwerth, ‘gŵr ieuanc tal a hawddgar’, yn paratoi i "
   "fynd gyda’i dad i lys y brenin, cyfarfu un o wŷr iarll Bryste (Caerloyw) ag ef ar y ffordd o Gaerdydd a’i ladd; yna "
   "anrheithiodd ei dad, gyda’i frawd Hywel a llawer eraill, heb ymddiried mwy yn y brenin, dir y brenin hyd Henffordd a "
   "Chaerloyw; aeth y brenin i Ffrainc ‘wedi gosod yr arglwydd Rhys yn ustus ar holl Dde Cymru’.",
   _AO + "brutytywysogiono00cara")
_s("cb21-lloyd-1172", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales, vol. II, p. 545 and note 40 on p. 442", *_LLOYD,
   "‘When Henry was passing through Newport in 1172, he had summoned Iorwerth to meet him and discuss his grievances with "
   "him, but the unfortunate murder at this moment of the young Owain ab Iorwerth by men of the Earl of Gloucester from "
   "Cardiff put an end at once to the negotiations’ and drove Iorwerth and his son Hywel to arms again (p. 545); the form "
   "‘y castell newyd ar wysc’ is found in Brut y Tywysogion, and ‘Cas’, as in Cas Gwent and Cas Llychwr, is a short form of "
   "Castell (p. 442, note).",
   "‘Pan oedd Harri’n mynd trwy Gasnewydd yn 1172, roedd wedi galw Iorwerth i’w gyfarfod a thrafod ei gwynion, ond rhoddodd "
   "llofruddiaeth anffodus Owain ab Iorwerth ifanc y funud honno gan wŷr Iarll Caerloyw o Gaerdydd ben ar y trafod’ a gyrru "
   "Iorwerth a’i fab Hywel i’r gad eto (t. 545); ceir y ffurf ‘y castell newyd ar wysc’ ym Mrut y Tywysogion, ac mae ‘Cas’, "
   "fel yn Cas Gwent a Cas Llychwr, yn ffurf fer ar Castell (t. 442, nodyn).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb21-lloyd-1185", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales, vol. II, pp. 571–572: the rising in Glamorgan after the death of Earl William", *_LLOYD,
   "In the rising in Glamorgan of 1184–85 ‘much money was expended in the maintenance of the fabric and the garrison of the "
   "castles of Newport, Rhymni, and Newcastle’; Morgan ap Caradog ab Iestyn was probably a prime mover, and Hywel ab "
   "Iorwerth, now lord of Caerleon, gave his support to the English.",
   "Yng ngwrthryfel Morgannwg yn 1184–85 ‘gwariwyd llawer o arian ar gynnal adeiladwaith a garsiwn cestyll Casnewydd, "
   "Rhymni a’r Castell Newydd’; Morgan ap Caradog ab Iestyn, yn ôl pob tebyg, oedd un o’r prif symbylwyr, a rhoddodd Hywel "
   "ab Iorwerth, arglwydd Caerllion bellach, ei gefnogaeth i’r Saeson.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb21-lloyd-1231", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales, vol. II, pp. 673–675: Llywelyn’s campaign of 1231", *_LLOYD,
   "In 1231 Llywelyn the Great burned Montgomery, Radnor, Hay and Brecon, then went to Caerleon, a Marshal stronghold, where "
   "the town was destroyed though the castle held, and crossed to Neath with the help of the Welsh princes of Glamorgan; "
   "Llywelyn’s challenge was answered by the crown, and ‘steps were taken on 2nd July for the relief of the castle of "
   "Newport, which was said to be hard pressed’ (p. 675; Lloyd’s index places this under Newport on the Usk).",
   "Yn 1231 llosgodd Llywelyn Fawr Drefaldwyn, Maesyfed, y Gelli a Brycheiniog, yna aeth i Gaerllion, un o gadarnleoedd y "
   "Marshal, lle dinistriwyd y dref er i’r castell ddal, a chroesi i Gastell-nedd gyda chymorth tywysogion Cymreig "
   "Morgannwg; atebodd y goron her Llywelyn, a ‘chymerwyd camau ar 2 Gorffennaf i achub castell Casnewydd, y dywedid ei fod "
   "dan bwysau mawr’ (t. 675; mae mynegai Lloyd yn rhoi hyn dan Gasnewydd ar Wysg).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb21-clark-newport", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 111", *_CLARK,
   "Between the Usk and the Wye castles were posted on each river, those of Newport, Usk and Abergavenny on the Usk; "
   "‘Upon the Usk, the old castle of Newport has long been replaced by a later structure’.",
   "Rhwng Wysg a Gwy gosodwyd cestyll ar bob afon, rhai Casnewydd, Brynbuga a’r Fenni ar Wysg; ‘Ar Wysg, mae hen gastell "
   "Casnewydd wedi’i ddisodli ers tro gan adeilad diweddarach’.",
   _AO + "medivalmilitarya01clar")

# ---------- St Quintin's, Llanblethian ----------
_s("cb21-cadw-stq", "Cadw listed building 13146", "Adeilad rhestredig Cadw 13146",
   "St Quintin’s Castle (Llanblethian Castle) (listed building 13146), full report", *_CADW,
   "About 450 metres north-east of Llanblethian church on a spur above a loop in the River Thaw; called St Quintin’s after "
   "the first lords of Llanblethian, but the St Quintins were dispossessed in 1233 by Richard Siward, on whose outlawry in "
   "1245 the castle passed to Richard de Clare, lord of Glamorgan; only the ruined twelfth-century keep can be linked with "
   "the St Quintins; the gatehouse belongs to the newly fortified enclosure probably begun about 1312 by Gilbert III de "
   "Clare, killed at Bannockburn in 1314, with links in style to Caerphilly; from the fifteenth century the castle was used "
   "as a prison; the gatehouse, set forward from the curtain, is of local grey lias with buff Sutton stone dressings, a "
   "central Gothic archway with a portcullis groove between towers with splayed corners, and cross-shaped arrow loops; the "
   "curtain encloses an irregular four-sided court about 52 by 50 metres, with tower foundations at the corners; the remains "
   "of the twelfth-century keep stand in the middle; scheduled monument GM094.",
   "Tua 450 metr i’r gogledd-ddwyrain o eglwys Llanfleiddan ar esgair uwchben dolen yn afon Ddawan; fe’i gelwir yn gastell "
   "St Quintin ar ôl arglwyddi cyntaf Llanfleiddan, ond collodd teulu St Quintin ef yn 1233 i Richard Siward, ac wedi i "
   "Siward gael ei wahardd yn 1245 aeth y castell i Richard de Clare, arglwydd Morgannwg; dim ond y gorthwr adfeiliedig o’r "
   "ddeuddegfed ganrif y gellir ei gysylltu â theulu St Quintin; mae’r porthdy’n perthyn i’r amgaead caerog newydd a "
   "ddechreuwyd tua 1312 gan Gilbert III de Clare, yn ôl pob tebyg, a laddwyd yn Bannockburn yn 1314, ac mae ei arddull yn "
   "debyg i Gaerffili; o’r bymthegfed ganrif ymlaen defnyddiwyd y castell yn garchar; mae’r porthdy, wedi’i osod o flaen y "
   "llenfur, o lias llwyd lleol gyda thrimins o garreg Sutton felynllwyd, bwa Gothig canolog â rhigol porthcwlis rhwng tyrau "
   "â chorneli ar osgo, a saethdyllau ar ffurf croes; mae’r llenfur yn amgáu cwrt pedair ochr afreolaidd tua 52 wrth 50 "
   "metr, gyda sylfeini tyrau yn y corneli; mae olion y gorthwr o’r ddeuddegfed ganrif yn y canol; heneb gofrestredig GM094.",
   _LB + "13146")
_s("cb21-cadw-stq-sam", "Cadw scheduled monument GM094", "Heneb gofrestredig Cadw GM094",
   "Llanblethian Castle (scheduled monument GM094), full report", *_CADW,
   "Llanblethian, also called St Quintin’s, is a large courtyard castle; the massive twin-towered gatehouse and a high "
   "stretch of curtain wall on the north side are the main remains; a ruined low wall surrounds the four-sided ward to the "
   "west; in the centre is a mound with the shell of a thick-walled building, possibly an earlier keep; the gatehouse and "
   "curtain are thought to be early fourteenth century, built by Gilbert de Clare (the last, died 1314).",
   "Castell cwrt mawr yw Llanfleiddan, a elwir hefyd yn St Quintin’s; y porthdy anferth â dau dŵr a darn uchel o lenfur ar "
   "yr ochr ogleddol yw’r prif olion; mae mur isel adfeiliedig o amgylch y beili pedair ochr i’r gorllewin; yn y canol mae "
   "twmpath gyda chragen adeilad â muriau trwchus, gorthwr cynharach efallai; credir bod y porthdy a’r llenfur o ddechrau’r "
   "bedwaredd ganrif ar ddeg, gwaith Gilbert de Clare (yr olaf, a fu farw yn 1314).",
   _SAM + "3389")
_s("cb21-lewis-llanblethian", "Lewis, Topographical Dictionary of Wales", "Lewis, Topographical Dictionary of Wales",
   "A Topographical Dictionary of Wales (1849): Llanblethian", *_LEWISW,
   "After the defeat of Iestyn ap Gwrgant, ‘this portion of his dominions was given by Fitz-Hamon … to Sir Robert St. "
   "Quentin, who erected the castle of Llanblethian, or St. Quentin’; the castle and manor later formed part of the dower of "
   "the widow of Hugh Despenser the younger on her marriage with Guy de Brien; the river Thaw (Ddaw) crosses the parish and "
   "reaches the sea at Aberthaw, six miles off; ‘on the summit of a hill round the foot of which the river flows, are the "
   "remains of the ancient castle of St. Quentin, the chief feature being a gateway, mantled with ivy’; the church, "
   "dedicated to St Bleiddian, stands on the brow of a steep rise.",
   "Wedi trechu Iestyn ap Gwrgant, ‘rhoddwyd y rhan hon o’i deyrnas gan Fitz-Hamon … i Syr Robert St. Quentin, a gododd "
   "gastell Llanfleiddan, neu St. Quentin’; aeth y castell a’r faenor wedyn yn rhan o waddol gweddw Hugh Despenser yr ieuaf "
   "pan briododd Guy de Brien; mae afon Ddawan yn croesi’r plwyf ac yn cyrraedd y môr yn Aberddawan, chwe milltir i ffwrdd; "
   "‘ar gopa bryn y mae’r afon yn llifo o amgylch ei droed, mae olion hen gastell St. Quentin, a’r brif nodwedd yw porth dan "
   "eiddew’; saif yr eglwys, a gysegrwyd i Sant Bleiddian, ar ael llethr serth.",
   _BHOW + "pp493-505")
_s("cb21-lewis-cowbridge", "Lewis, Topographical Dictionary of Wales", "Lewis, Topographical Dictionary of Wales",
   "A Topographical Dictionary of Wales (1849): Cowbridge", *_LEWISW,
   "The Welsh name is Pont-faen; the town ‘is supposed to have been originally an appendage to the castle and lordship of St. "
   "Quentin’, and Lewis has it walled by Robert St Quentin, one of Fitz-Hamon’s knights, with three gates, of which the "
   "south gate remained; the town was governed by ‘the constable of the castle of St. Quentin, two bailiffs, twelve "
   "aldermen, and twelve capital burgesses’, the constable, ‘commonly called mayor’, being appointed by the Stuart family, "
   "Marquesses of Bute.",
   "Yr enw Cymraeg yw’r Bont-faen; ‘tybir mai atodiad i gastell ac arglwyddiaeth St. Quentin oedd y dref yn wreiddiol’, ac "
   "yn ôl Lewis fe’i caewyd â mur gan Robert St Quentin, un o farchogion Fitz-Hamon, gyda thair porth, a’r porth deheuol yn "
   "aros; llywodraethid y dref gan ‘gwnstabl castell St. Quentin, dau feili, deuddeg henadur a deuddeg prif fwrdais’, a’r "
   "cwnstabl, ‘a elwir yn gyffredin yn faer’, yn cael ei benodi gan deulu Stuart, Ardalyddion Bute.",
   _BHOW + "pp262-273")
_s("cb21-lloyd-stq", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii",
   "A History of Wales, vol. II, pp. 440–441 and note 153; p. 679, note 136", *_LLOYD,
   "Among the powerful magnates of the lowlands of Glamorgan under Robert fitz Hamon were William of London at Ogmore, "
   "‘Herbert of St. Quintin’s at Llanblethian, near Cowbridge’, Robert of Umfreville at Penmark and Robert le Sor at "
   "Peterston; Herbert ‘de S. Quintino’ and Robert le Sor witness a charter drawn up in fitz Hamon’s time; by 1126 Richard "
   "had succeeded Herbert of St Quintin (pp. 440–441); in 1233, when the Welsh acted with the Marshal interest, the men with "
   "the Marshals included Gilbert Turbeville, Raymond Sully, Gilbert Umfraville, John le Sor, ‘John of St. Quintin’ and "
   "Roger Berkrolles (p. 679, note 136).",
   "Ymhlith gwŷr grymus iseldir Morgannwg dan Robert fitz Hamon roedd William o Lundain yn Ogwr, ‘Herbert o St. Quintin yn "
   "Llanfleiddan, ger y Bont-faen’, Robert o Umfreville ym Mhen-marc a Robert le Sor yn Llanbedr-y-fro; mae Herbert ‘de S. "
   "Quintino’ a Robert le Sor yn tystio i siarter a luniwyd yn amser fitz Hamon; erbyn 1126 roedd Richard wedi olynu Herbert "
   "o St Quintin (tt. 440–441); yn 1233, pan safodd y Cymry gyda phlaid y Marshal, roedd ymhlith gwŷr y Marshaliaid Gilbert "
   "Turbeville, Raymond Sully, Gilbert Umfraville, John le Sor, ‘John o St. Quintin’ a Roger Berkrolles (t. 679, nodyn 136).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb21-clark-lom-stq", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 31–32 and 96–103: the knightly families; Siward and the Marshal’s war", *_LOM,
   "‘St. Quintin settled at Llanblethian, but they have left no special tradition or mark in the county, from which before "
   "1249 the family was gone, and Syward held their fees’; ‘Syward had the lordship and castle of Talavan, and the sub-manor "
   "of Merthyr Mawr, and, before his fall, in 1249, the castle of Llanblethian’; de Granville, de Turberville, St Quintin and "
   "Syward held member-lordships ‘with powers of life and death and other Marcher privileges’ (pp. 31–32); Richard Siward, ‘a "
   "bold and distinguished soldier’, married Philippa, widow of the Earl of Warwick, and was attached to the Earl Marshal; "
   "in 1233 he and Philip Basset rescued Hubert de Burgh from Devizes and brought him by Aust to Chepstow; Siward was later "
   "made keeper of Glamorgan for a time; when the lordship passed to Gilbert, Earl of Pembroke, in 1235, ‘among those now "
   "restored were John de St. Quintin, who was to have his castle of Llanblethian and other lands in Glamorgan’ "
   "(pp. 96–103).",
   "‘Ymsefydlodd St. Quintin yn Llanfleiddan, ond ni adawsant draddodiad na marc arbennig yn y sir, y diflannodd y teulu "
   "ohoni cyn 1249, a Syward a ddaliai eu ffioedd’; ‘roedd gan Syward arglwyddiaeth a chastell Tal-y-fan, ac is-faenor "
   "Merthyr Mawr, a chyn ei gwymp yn 1249, gastell Llanfleiddan’; daliai de Granville, de Turberville, St Quintin a Syward "
   "aelod-arglwyddiaethau ‘gyda grym bywyd a marwolaeth a breintiau eraill y Mers’ (tt. 31–32); priododd Richard Siward, "
   "‘milwr beiddgar a nodedig’, Philippa, gweddw Iarll Warwick, a glynodd wrth yr Iarll Marshal; yn 1233 achubodd ef a "
   "Philip Basset Hubert de Burgh o Devizes a’i ddwyn trwy Aust i Gas-gwent; gwnaed Siward yn geidwad Morgannwg am gyfnod "
   "wedyn; pan aeth yr arglwyddiaeth i Gilbert, Iarll Penfro, yn 1235, ‘ymhlith y rhai a adferwyd yn awr roedd John de St. "
   "Quintin, a oedd i gael ei gastell yn Llanfleiddan a thiroedd eraill ym Morgannwg’ (tt. 96–103).",
   _AO + "landofmorganbein00clarrich")
_s("cb21-clark-lom-llanb", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 68, 94–95 and 132–133: scutage of 1202–3; Llanblethian church in 1231; the castles of the lordship", *_LOM,
   "In the Pipe Roll of 1202 ‘Herbert de St. Quintin’ paid 3 marks for 10 fees of the Honour of Gloucester, and in the next "
   "roll ‘H. de St. Quintin’ 50 marks on 10 fees (p. 68); in 1231 the abbey of Tewkesbury claimed the church of "
   "Llanblethian, which Ralph Mailoc had held; when the monks sent Brother Eustace to take seizin of it, ‘he found the church "
   "locked and the key carried off to the mountains’, so he took seizin in the porch; ‘the Welsh replied to this by taking "
   "him prisoner on the highway, and keeping him three days in the mountains’; Clark thought the resistance was encouraged "
   "by the coming of Llywelyn, who attacked Brecknock, came down on Caerleon and crossed the hills to Neath (pp. 94–95); "
   "‘Cardiff, Neath, and Swansea, and perhaps the Tower of Lwchwr, were strong enough to defend the lower parts’ of the Taff, Neath, Tawe and Llwchwr, ‘but the other castles and strong houses’, among them Talavan and Llanblethian ‘and a score of others, were intended to guard private domains, and did not command the main passes of the district’; ‘Cowbridge "
   "also was walled. The south gate and wall still remain, and a charter of the 3rd Henry VII refers to a turret or tower "
   "and to the north wall, as then standing’ (pp. 132–133).",
   "Yn Rhôl y Pib 1202 talodd ‘Herbert de St. Quintin’ 3 marc am 10 ffi o Anrhydedd Caerloyw, ac yn y rhôl nesaf ‘H. de St. "
   "Quintin’ 50 marc ar 10 ffi (t. 68); yn 1231 hawliodd abaty Tewkesbury eglwys Llanfleiddan, a fuasai gan Ralph Mailoc; "
   "pan anfonodd y mynaich y Brawd Eustace i gymryd meddiant ohoni, ‘cafodd yr eglwys ar glo a’r allwedd wedi’i chario i’r "
   "mynyddoedd’, felly cymerodd feddiant yn y porth; ‘atebodd y Cymry trwy ei ddal yn garcharor ar y briffordd, a’i gadw "
   "dridiau yn y mynyddoedd’; credai Clark fod y gwrthwynebiad wedi’i galonogi gan ddyfodiad Llywelyn, a ymosododd ar "
   "Frycheiniog, disgyn ar Gaerllion a chroesi’r bryniau i Gastell-nedd (tt. 94–95); ‘roedd Caerdydd, Castell-nedd ac Abertawe, a Thŵr Llwchwr efallai, yn ddigon cryf i amddiffyn rhannau isaf’ Taf, Nedd, Tawe a Llwchwr, "
   "‘ond’ bwriadwyd y cestyll a’r tai cryfion eraill, yn eu plith Tal-y-fan a Llanfleiddan ‘ac ugain arall, i warchod tiroedd preifat, ac ni reolent brif fylchau’r ardal’; ‘Caewyd y Bont-faen hefyd â mur. "
   "Mae’r porth deheuol a’r mur yn aros o hyd, ac mae siarter o 3 Harri VII yn cyfeirio at dyred neu dŵr ac at y mur "
   "gogleddol, fel yr oeddent yn sefyll bryd hynny’ (tt. 132–133).",
   _AO + "landofmorganbein00clarrich")
_s("cb21-clark-mma-stq", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 113", *_CLARK,
   "Among the castles of the Vale of Glamorgan: ‘Llanblethian Castle was the seat of the St. Quintins, Talavan of the "
   "Siwards’; Llanquian, a round tower, was built by the de Wintons; ‘Cowbridge town was an appanage of the chief Lord, and "
   "was walled and strongly fortified’.",
   "Ymhlith cestyll Bro Morgannwg: ‘Castell Llanfleiddan oedd cartref teulu St. Quintin, Tal-y-fan cartref teulu Siward’; "
   "codwyd Llanquian, tŵr crwn, gan deulu de Winton; ‘roedd tref y Bont-faen yn eiddo i’r Prif Arglwydd, wedi’i chau â mur "
   "a’i chryfhau’n gadarn’.",
   _AO + "medivalmilitarya01clar")

# ---------- Weobley ----------
_s("cb21-cadw-weobley", "Cadw listed building 11534", "Adeilad rhestredig Cadw 11534",
   "Weobley Castle (listed building 11534), full report", *_CADW,
   "On a scarp above Llanrhidian (Llandimore) Marsh and the Burry estuary, 250 metres north of the road from Oldwalls to "
   "Landimore; established in the fourteenth century by the de la Bere family, the two earliest building phases attributed "
   "to David de la Bere, about 1304–1327: the hall, parts of the east curtain and two southern towers, with a kitchen under "
   "the hall and a stair turret rising to a lookout; to the east rooms with large fireplaces, to the west a solar over "
   "store rooms and an entrance gatehouse; the changes on the west are taken as a second phase that cut back the plan; in "
   "the late fifteenth century Sir Rhys ap Thomas of Dinefwr owned and improved it, adding a two-storey porch to the Great "
   "Hall and the middle of the south range, which seems to have held a first-floor chapel; the lordship passed to the Crown "
   "under Henry VIII and then to Sir William Herbert, Earl of Pembroke; in official guardianship since 1911; local limestone "
   "with freestone dressings; the hall door has a hole for a drawbar; the east window is a mullion-and-transom window with "
   "cinquefoil heads; the solar is re-roofed and holds an exhibition; the kitchen floor is part-pitched; a carved piscina "
   "was found in the south range; to the east is a round early limekiln, used for building the castle, since the first "
   "masonry overlies it; listed Grade I as ‘an exceptionally well preserved fortified mediaeval manor house, of predominantly "
   "domestic rather than military character, associated in its later period with Sir Rhys ap Thomas’.",
   "Ar sgarp uwchben Morfa Llanrhidian (Landimôr) ac aber Llwchwr, 250 metr i’r gogledd o’r ffordd o Oldwalls i Landimôr; a "
   "sefydlwyd yn y bedwaredd ganrif ar ddeg gan deulu de la Bere, a’r ddau gyfnod adeiladu cynharaf yn waith David de la "
   "Bere, tua 1304–1327: y neuadd, rhannau o’r llenfur dwyreiniol a dau dŵr deheuol, gyda chegin o dan y neuadd a thyred "
   "grisiau yn codi at wylfa; i’r dwyrain ystafelloedd â llefydd tân mawr, i’r gorllewin solar uwchben storfeydd a phorthdy; "
   "ystyrir y newidiadau ar yr ochr orllewinol yn ail gyfnod a gwtogodd y cynllun; yn niwedd y bymthegfed ganrif bu’n eiddo i "
   "Syr Rhys ap Thomas o Ddinefwr, a’i gwellodd, gan ychwanegu porth deulawr i’r Neuadd Fawr a chanol y rhes ddeheuol, lle "
   "roedd capel ar y llawr cyntaf, mae’n debyg; aeth yr arglwyddiaeth i’r Goron dan Harri VIII ac yna i Syr William Herbert, "
   "Iarll Penfro; yng ngofal y wladwriaeth er 1911; calchfaen lleol gyda thrimins o garreg nadd; mae twll i far ar ddrws y "
   "neuadd; ffenestr myliwn a thrawslath yw’r ffenestr ddwyreiniol, â phennau pumdalen; mae to newydd ar y solar ac "
   "arddangosfa ynddi; mae llawr y gegin yn rhannol o gerrig; cafwyd piscina gerfiedig yn y rhes ddeheuol; i’r dwyrain mae "
   "odyn galch gron gynnar, a ddefnyddiwyd i godi’r castell, gan fod y gwaith maen cyntaf yn gorwedd drosti; rhestredig Gradd "
   "I fel ‘maenordy canoloesol caerog wedi’i gadw’n eithriadol o dda, o gymeriad domestig yn hytrach na milwrol yn bennaf, a "
   "gysylltir yn ei gyfnod diweddarach â Syr Rhys ap Thomas’.",
   _LB + "11534")
_s("cb21-cadw-weobley-sam", "Cadw scheduled monument GM010", "Heneb gofrestredig Cadw GM010",
   "Weobley Castle (scheduled monument GM010), full report", *_CADW,
   "The remains of a castle of the medieval period, established in the fourteenth century by the de la Bere family, the two "
   "earliest phases attributed to David de la Bere, about 1304–1327; the earliest work includes the hall, parts of the east "
   "curtain and two southern towers; Sir Rhys ap Thomas of Dinefwr, owner in the late fifteenth century, improved the house, "
   "and his work, the two-storey porch block to the Great Hall and the central section of the south range, may be taken as "
   "a third phase; the lordship passed to the Crown under Henry VIII and then to Sir William Herbert, Earl of Pembroke; of "
   "national importance and well preserved.",
   "Gweddillion castell o’r Oesoedd Canol, a sefydlwyd yn y bedwaredd ganrif ar ddeg gan deulu de la Bere, a’r ddau gyfnod "
   "cynharaf yn waith David de la Bere, tua 1304–1327; mae’r gwaith cynharaf yn cynnwys y neuadd, rhannau o’r llenfur "
   "dwyreiniol a dau dŵr deheuol; gwellodd Syr Rhys ap Thomas o Ddinefwr, y perchennog yn niwedd y bymthegfed ganrif, y tŷ, "
   "a gellir ystyried ei waith, y porth deulawr i’r Neuadd Fawr a chanol y rhes ddeheuol, yn drydydd cyfnod; aeth yr "
   "arglwyddiaeth i’r Goron dan Harri VIII ac yna i Syr William Herbert, Iarll Penfro; o bwysigrwydd cenedlaethol ac wedi’i "
   "chadw’n dda.",
   _SAM + "137")
_s("cb21-cadw-weobley-visit", "Cadw, Weobley Castle", "Cadw, Castell Weble",
   "Weobley Castle: visit page and ‘More about Weobley Castle’", *_CADW,
   "On the windswept north coast of Gower, overlooking marshes and mudflats with the Loughor estuary beyond; ‘this fortified "
   "manor house was raised in stages by the wealthy de la Bere family, stewards to the lords of Gower’; the grand hall, "
   "guest chambers with indoor latrines and the lord’s solar suggest considerable splendour, while the watchtower, "
   "crenellated wall-tops and a south-west tower raised to battlement height show that these were still dangerous times; "
   "‘it was a century later before Weobley suffered serious damage during the uprising of Owain Glyndŵr’; Rhys ap Thomas put "
   "his army of 2,000 men at the disposal of Henry Tudor at Bosworth and was knighted; Weobley passed to him at the end of "
   "the fifteenth century, and though his main seat was Carew, he added the two-storey porch block for a more stately "
   "entrance to the hall; his grandson Rhys ap Gruffudd was executed in the reign of Henry VIII and the castle reverted to "
   "the Crown.",
   "Ar arfordir gogleddol gwyntog Gŵyr, yn edrych dros forfeydd a thraethellau llaid ac aber Llwchwr y tu hwnt; ‘codwyd y "
   "maenordy caerog hwn fesul cam gan deulu cyfoethog de la Bere, stiwardiaid arglwyddi Gŵyr’; mae’r neuadd fawr, siambrau "
   "gwesteion â thai bach dan do, a solar yr arglwydd yn awgrymu cryn ysblander, tra bod y wylfa, y bylchfuriau a’r tŵr "
   "de-orllewinol a godwyd hyd uchder y bylchfuriau yn dangos bod yr amseroedd yn beryglus o hyd; ‘ganrif yn ddiweddarach y "
   "cafodd Weble ddifrod difrifol yn ystod gwrthryfel Owain Glyndŵr’; rhoddodd Rhys ap Thomas ei fyddin o 2,000 o wŷr at "
   "wasanaeth Harri Tudur yn Bosworth a chafodd ei urddo’n farchog; daeth Weble iddo ar ddiwedd y bymthegfed ganrif, ac er "
   "mai Caeriw oedd ei brif gartref, ychwanegodd y porth deulawr i roi mynediad mwy urddasol i’r neuadd; dienyddiwyd ei ŵyr "
   "Rhys ap Gruffudd yn nheyrnasiad Harri VIII ac aeth y castell yn ôl i’r Goron.",
   "https://cadw.gov.wales/more-about-weobley-castle")
_s("cb21-cartae-delabere", "Clark, Cartae Glamorgancia", "Clark, Cartae Glamorgancia",
   "Cartae et alia munimenta quae ad dominium de Glamorgancia pertinent, vol. III, p. 981: the family of de la Bere", *_CARTAE,
   "‘Robertus filius Ber’ witnessed the foundation charter of Neath Abbey about 1129, signing first; ‘In Gower they held land "
   "in Knolston and Weobly of de Braose, and at the latter place had a considerable Castle’; Sir John de la Bere (died 1380) "
   "married Agnes, a co-heiress of the last Turberville of Coity; Richard de la Bere was sheriff in the fifth year of Henry "
   "V; John, eldest son of Sir John, gave a quit-claim of a burgage in the castle bailey of Swansea in 1384 and died in "
   "1409–10 seized of Weobley; the pedigree shows ‘Sir David de la Bere, c. 1300, of Weobly’.",
   "Tystiodd ‘Robertus filius Ber’ i siarter sefydlu Abaty Nedd tua 1129, gan lofnodi’n gyntaf; ‘Yng Ngŵyr daliasant dir yn "
   "Knolston a Weble gan de Braose, ac yn y lle olaf roedd ganddynt Gastell sylweddol’; priododd Syr John de la Bere (bu "
   "farw 1380) Agnes, cyd-aeres Turberville olaf Coety; bu Richard de la Bere yn siryf ym mhumed flwyddyn Harri V; rhoddodd "
   "John, mab hynaf Syr John, ryddhad o fwrdais-dir ym meili castell Abertawe yn 1384 a bu farw yn 1409–10 yn berchen ar "
   "Weble; mae’r ach yn dangos ‘Syr David de la Bere, tua 1300, o Weble’.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb21-cartae-1397", "Clark, Cartae Glamorgancia", "Clark, Cartae Glamorgancia",
   "Cartae, vol. IV, p. 1427: inquisitions in Gower after the death of Sir John de la Bere and others, 1397–8", *_CARTAE,
   "Inquisitions taken at Swansea before John St John, steward of the land of Gower, after the deaths of ‘Johannis de la Bere "
   "militis, de castro de Webbely’, of Rhys ap Gruffudd, knight, of the manors of Penrice and Port Eynon, and of John "
   "Clement of Pennard; the jurors said that Sir John de la Bere held ‘castrum de Webbeley’ of the lord by knight service, "
   "that the castle was worth ten marks a year, that his son and heir John was fifteen, and that Thomas, Earl of Warwick, "
   "had taken its profits since Sir John’s death, by what title they did not know.",
   "Ymholiadau a gymerwyd yn Abertawe gerbron John St John, stiward tir Gŵyr, wedi marw ‘Johannis de la Bere militis, de "
   "castro de Webbely’, Rhys ap Gruffudd, marchog, o faenorau Pen-rhys a Phorth Einon, a John Clement o Bennard; dywedodd y "
   "rheithwyr fod Syr John de la Bere yn dal ‘castrum de Webbeley’ gan yr arglwydd trwy wasanaeth marchog, fod y castell yn "
   "werth deg marc y flwyddyn, fod ei fab a’i etifedd John yn bymtheg oed, a bod Thomas, Iarll Warwick, wedi cymryd ei "
   "elw ers marw Syr John, heb i’r rheithwyr wybod ar ba hawl.",
   _AO + "cartaeetaliamuni04claruoft")
_s("cb21-cartae-1410", "Clark, Cartae Glamorgancia", "Clark, Cartae Glamorgancia",
   "Cartae, vol. IV, p. 1459: inquisition after the death of John de la Bere concerning the fortified manor of Webley, "
   "2 May 1410", *_CARTAE,
   "Taken at Hereford on 2 May 1410: John de la Bere held ‘quoddam manerium batellatum vocatum Webley’, a crenellated manor "
   "called Weobley, in the lordship of Gower, of the castle and lordship of Swansea by knight service; the site was worth "
   "nothing a year beyond outgoings ‘eo quod domus et edificia dicti scitus sunt destructa per diversas accessus rebellium "
   "Wallicorum’, because its houses and buildings had been destroyed by several attacks of the Welsh rebels; the rest of the "
   "manor was worth thirty shillings; John died on 24 September in the fourth year of Henry IV, his son Thomas being nine; "
   "Sir John St John had held the manor since.",
   "Cymerwyd yn Henffordd ar 2 Mai 1410: daliai John de la Bere ‘quoddam manerium batellatum vocatum Webley’, maenor "
   "fylchfuriog o’r enw Weble, yn arglwyddiaeth Gŵyr, gan gastell ac arglwyddiaeth Abertawe trwy wasanaeth marchog; nid "
   "oedd y safle’n werth dim y flwyddyn y tu hwnt i’r costau ‘eo quod domus et edificia dicti scitus sunt destructa per "
   "diversas accessus rebellium Wallicorum’, am fod ei dai a’i adeiladau wedi’u dinistrio gan sawl ymosodiad gan y "
   "gwrthryfelwyr Cymreig; roedd gweddill y faenor yn werth deg swllt ar hugain; bu John farw ar 24 Medi ym mhedwaredd "
   "flwyddyn Harri IV, a’i fab Thomas yn naw oed; daliasai Syr John St John y faenor ers hynny.",
   _AO + "cartaeetaliamuni04claruoft")
_s("cb21-cartae-1558", "Clark, Cartae Glamorgancia", "Clark, Cartae Glamorgancia",
   "Cartae, vol. V, pp. 2034–2037: sale of the manors of Rhossili, Llandimore, Llanrhidian, Weobley and others, 1558–9", *_CARTAE,
   "On 12 July 1558 a schedule was drawn up to sell the manors of Rhossili, Llandimore and Llanrhidian and the manor of "
   "Wybley, part of the jointure of the late Dame Catherine Edgcumbe and once part of the possessions of ‘Recei Griffithe "
   "armigeri attincti’ (Rhys ap Gruffudd, attainted), to Rice Griffith; another copy shows that the sale to him was not "
   "carried out, and on 6 November 1559 the manors were sold to Anthony Mansel by the Queen’s warrant, the manors of "
   "Rhossili, Llandimore, Llanrhidian and Webley to be held in chief by the fortieth part of a knight’s fee.",
   "Ar 12 Gorffennaf 1558 lluniwyd rhestr i werthu maenorau Rhosili, Landimôr a Llanrhidian a maenor Wybley, rhan o "
   "waddol y ddiweddar Fonesig Catherine Edgcumbe ac a fu unwaith yn eiddo i ‘Recei Griffithe armigeri attincti’ (Rhys ap "
   "Gruffudd, a gondemniwyd), i Rice Griffith; mae copi arall yn dangos na chwblhawyd y gwerthu iddo, ac ar 6 Tachwedd 1559 "
   "gwerthwyd y maenorau i Anthony Mansel trwy warant y Frenhines, a maenorau Rhosili, Landimôr, Llanrhidian a Webley i’w "
   "dal yn bennaf trwy ddeugeinfed ran ffi marchog.",
   _AO + "cartaeetaliamuni05claruoft")
_s("cb21-lewis-llanrhidian", "Lewis, Topographical Dictionary of Wales", "Lewis, Topographical Dictionary of Wales",
   "A Topographical Dictionary of Wales (1849): Llanrhidian", *_LEWISW,
   "Llanrhidian, a parish in the peninsula of Gower, eleven miles west by north of Swansea, on the south shore of the Burry, "
   "opposite Llanelli; the church is dedicated to St Illtud; near the western end of the parish, within a quarter of a mile "
   "of the estuary, ‘are the ruins of Weobley or Webley Castle, occupying an eminence commanding the navigable estuary’; "
   "it ‘appears to have been anciently of great strength and extent, to have been the head of a considerable manor’, "
   "supposed the property of the de la Beres, afterwards of Lord Mansel, whose youngest daughter took it to the Talbots; "
   "‘Next to Oystermouth Castle, this is the most interesting Norman structure in Gower. Part of it has been converted into "
   "a farmhouse’; on the hill above the village is the earthwork called Cil Ifor, said to have been raised by Ifor ap "
   "Cadifor about 1110; on Cefn Bryn is the great cromlech called Arthur’s Stone, its capstone fourteen feet long.",
   "Llanrhidian, plwyf ym mhenrhyn Gŵyr, un filltir ar ddeg i’r gorllewin wrth y gogledd o Abertawe, ar lan ddeheuol aber "
   "Llwchwr, gyferbyn â Llanelli; cysegrwyd yr eglwys i Sant Illtud; ger pen gorllewinol y plwyf, o fewn chwarter milltir "
   "i’r aber, ‘mae adfeilion Castell Weobley neu Webley, ar godiad tir sy’n rheoli’r aber mordwyol’; ‘ymddengys iddo fod "
   "gynt yn gryf a helaeth iawn, yn ben ar faenor sylweddol’, eiddo teulu de la Bere yn ôl y dybiaeth, wedyn yr Arglwydd "
   "Mansel, a’i ferch ieuengaf a’i dug i deulu Talbot; ‘Ar ôl Castell Ystumllwynarth, dyma’r adeilad Normanaidd mwyaf "
   "diddorol yng Ngŵyr. Troswyd rhan ohono’n ffermdy’; ar y bryn uwchben y pentref mae’r gwrthglawdd a elwir Cil Ifor, a "
   "godwyd, meddir, gan Ifor ap Cadifor tua 1110; ar Gefn Bryn mae’r gromlech fawr a elwir Maen Ceti, a’i maen capan yn "
   "bedair troedfedd ar ddeg o hyd.",
   _BHOW + "pp75-85")

# =====================================================================
LONG["newport-castle-gwent"] = dict(
    en=[
        "Newport Castle stands with its feet in the tide. Three towers of red sandstone rise straight from the west bank of the River Usk, beside the bridge, and in the middle of them a great arch once let boats sail right into the castle from the river.[[cite:cb21-cadw-newport,cb21-cadw-newport-visit]] It is a small ruin now, squeezed between the road, the railway and the water, but it was the head of a Welsh lordship that had a king and a saint before it had a castle, and its story runs from the sons of Iorwerth ab Owain to the dukes of Buckingham.[[cite:cb21-cadw-newport,cb18-lloyd-gwynllwg]]",
        "|| Stands | On the west bank of the Usk, beside Newport Bridge[[cite:cb21-cadw-newport]]",
        "|| First castle | A motte and bailey on Stow Hill, near St Woolos[[cite:cb21-cadw-newport]]",
        "|| Present castle | Built between 1327 and 1368 by Hugh Audley or Ralph, Earl of Stafford[[cite:cb21-cadw-newport]]",
        "|| Old name | Y Castell Newydd ar Wysg, the New Castle on the Usk[[cite:cb21-brut-1172,cb18-lloyd-gwynllwg]]",
        "|| Listed | Grade II*, and scheduled monument MM009[[cite:cb21-cadw-newport]]",
        "## The Land of Gwynllyw",
        "Long before any castle, this was Gwynllŵg, the land between the Rhymney and the Usk.[[cite:cb18-lloyd-gwynllwg]] It took its name from Gwynllyw the Warrior, who inherited it as the chief seat of his father's kingdom and later turned to the life of a holy man; his son was St Cadog.[[cite:ps-gwynllyw]] On the hill above the river stands the church that tradition says Gwynllyw founded around AD 500; his name, worn down in English mouths, became Woolos, and the church is now Newport Cathedral.[[cite:nc-cadw]] The ground has been sacred here for fifteen hundred years, and the castle came late to it.",
        "The kings of Gwent and Morgannwg held this land into the eleventh century. Caradog ap Gruffudd, whose family's home seems to have been Gwynllŵg and Upper Gwent, swooped on Earl Harold's new hunting lodge at Portskewett in 1065 and destroyed it.[[cite:k3-caradog-dwb]] His son Owain was the ancestor of the later Welsh lords of Caerleon, who would trouble the castle at Newport for a hundred years.[[cite:k3-caradog-dwb]]",
        "-> person-gwynllyw.html | Gwynllyw, king and saint of Gwynllŵg",
        "-> place-newport-cathedral.html | Newport Cathedral, the church of St Woolos",
        "## The New Castle on the Usk",
        "When Robert fitz Hamon took Glamorgan at the end of the eleventh century, Gwynllŵg was made a member of his lordship. It was held under him at first by Robert of Hay, and afterwards kept by the chief lord himself.[[cite:cb18-lloyd-gwynllwg]] Below the height of St Woolos, where the Usk winds through its broad tidal channel to the Severn, the Normans set up the chief castle of the district.[[cite:cb18-lloyd-gwynllwg]] The Cymry called it Y Castell Newydd ar Wysg, or for short Y Cas Newydd, the New Castle on the Usk; the English named it from the little settlement at its foot, the New Port or New Borough.[[cite:cb18-lloyd-gwynllwg,cb21-lloyd-1172]] So the Cymraeg name of the city today, Casnewydd, is the name of its castle.",
        "Lewis says that Robert, Earl of Gloucester, the son of Henry I, built a castle here to defend his lands, and Coxe thought the same.[[cite:cb21-lewis-newport,cb21-coxe-newport]] Gerald of Wales called the place Novus Burgus, the New Town, to tell it from the old Roman city of Caerleon a few miles upstream.[[cite:cb21-lewis-newport]] That first castle was not where the ruin stands now. It was a motte and bailey up on Stow Hill, near St Woolos' church.[[cite:cb21-cadw-newport,cb21-cadw-newport-visit]]",
        "## The Lords of Caerleon",
        "The New Castle had a Welsh neighbour it could never ignore. In the confusion of King Stephen's reign, Morgan ab Owain, grandson of Caradog ap Gruffudd, took back the castle of Usk and made himself lord of Caerleon.[[cite:cb18-lloyd-gwynllwg]] When he was killed in 1158, his brother Iorwerth ab Owain followed him, and held Caerleon in his family's right.[[cite:cb18-lloyd-gwynllwg]] In 1171 Henry II took Caerleon from Iorwerth, and from then on he fought the king's power without rest.[[cite:cb18-lloyd-caerleon]]",
        "In 1172 the king himself came through Newport. Brut y Tywysogion tells how Henry, going from Cardiff ‘as far as Newcastle upon Usk’, sent for Iorwerth to come and talk of peace, with a safe conduct for him and his sons.[[cite:cb21-brut-1172]] Iorwerth's son Owain, ‘a finely grown and amiable young man’, was getting ready to ride with his father to the king's court when a man of the Earl of Gloucester met him on the road from Cardiff and killed him.[[cite:cb21-brut-1172,cb21-lloyd-1172]] The talks ended there. Iorwerth, his son Hywel and many others trusted the king no more, and they carried war through the king's lands as far as Hereford and Gloucester.[[cite:cb21-brut-1172,cb21-coxe-newport]] The king went to France, the Brut adds, ‘after appointing the lord Rhys to be justice over the whole of South Wales’.[[cite:cb21-brut-1172]]",
        "The lords of Caerleon won their hall back. On 21 July 1173 Iorwerth took the keep of Caerleon again, and Hywel raided Nether Went up to the walls of Chepstow.[[cite:cb18-lloyd-caerleon]] At the council of Gloucester in 1175 the Lord Rhys came at the head of the lesser princes of the South, and Iorwerth was put back in Caerleon by his good offices.[[cite:cb18-lloyd-caerleon]] Hywel ab Iorwerth became a wise and trusted lord. When Glamorgan rose in 1184 and 1185, much money was spent keeping up the fabric and garrison of the castles of Newport, Rhymney and Newcastle, and Hywel, now lord of Caerleon, held the castles of Glamorgan and Gwynllŵg for the king.[[cite:cb21-lloyd-1185,cb18-lloyd-caerleon]] Gerald of Wales praised him for winning the trust of both nations by his fairness.[[cite:cb18-lloyd-caerleon]]",
        "-> place-caerleon.html | Caerleon, the city of the legion",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## Llywelyn the Great and the Marshals",
        "In the next century the castle was caught up in the wars of Llywelyn the Great. In 1231 Llywelyn burned Montgomery, Radnor, Hay and Brecon, then came down to Caerleon, where the town was destroyed though the castle held, and crossed the hills to Neath with the help of the Welsh princes of Glamorgan.[[cite:cb21-lloyd-1231]] The crown answered his challenge, and on 2 July orders went out for the relief of the castle of Newport, which was said to be hard pressed.[[cite:cb21-lloyd-1231]]",
        "Two years later the Cymry and the great Marcher house of the Marshals stood on the same side. In 1233 Richard Marshal, Earl of Pembroke, rose against Henry III, and Llywelyn took his part; in the war that followed the earl won Abergavenny, Newport and Monmouth, besides his own castles of Usk, Caerleon and Chepstow.[[cite:cs-lloyd-1233]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> battle-llywelyns-campaign-of-1231.html | Llywelyn's campaign of 1231",
        "## Llywelyn ap Gruffudd at Newport, 1265",
        "Newport saw a Prince of Wales again in 1265. That summer Simon de Montfort, holding the captive Henry III, made a treaty with Llywelyn ap Gruffudd and moved south, hoping to cross the Severn from Newport and so reach Bristol.[[cite:mm-lloyd-1265]] He took Monmouth, Usk and Newport itself, all Gloucester castles at the time, ‘without much difficulty, and let Llywelyn loose upon the plains of Gwent’.[[cite:mm-lloyd-1265]] But the army of the Lord Edward barred the crossing of the river and turned the earl back into the Welsh hills.[[cite:mm-lloyd-1265]] Lewis heard it told in Newport that Henry III built the tower of St Woolos as a reward to the townsmen for standing against Simon de Montfort.[[cite:cb21-lewis-newport]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Clare Inheritance",
        "Through all these years Newport belonged to the earls of Gloucester. From Robert of Gloucester it passed by marriage to the house of Clare, and the Clare earls held it, with the whole lordship of Glamorgan, until 1314.[[cite:cb21-coxe-newport,cb21-cadw-newport]] In that year the young Earl Gilbert de Clare was killed at Bannockburn, and his great lands were shared among his three sisters.[[cite:cb21-coxe-newport,t3c-cow-appraisal]] Gwynllŵg was cut off from Glamorgan and became a lordship of its own, with Newport as its chief town.[[cite:cb21-cadw-newport]]",
        "Newport went to Margaret de Clare and her husband Hugh Audley. Coxe tells how she was forced to give the castle and town up to her sister's husband, Hugh le Despenser the younger, the favourite of Edward II, who won from the king a charter of privileges for his burgesses of Newport.[[cite:cb21-coxe-newport]] Lewis also thought the town's first charter came from Edward II.[[cite:cb21-lewis-newport]] When Despenser fell in 1326, Newport went back to Hugh Audley.[[cite:cb21-coxe-newport]]",
        "## A Castle on the Water",
        "Now the castle came down from the hill to the river. Between 1327 and 1368, Hugh Audley or his son-in-law Ralph, Earl of Stafford, built a new castle on the bank of the Usk, in place of the old motte on Stow Hill.[[cite:cb21-cadw-newport]] It was planned around the river. Its strongest face looked onto the water, with three towers along the bank.[[cite:cb21-cadw-newport,cb21-coxe-newport]] A deep moat ran round the curtain wall, and it filled with water at every high tide.[[cite:cb21-cadw-newport-visit]] Coxe was told that the tide there usually rose thirty-six feet, and sometimes forty-two.[[cite:cb21-coxe-newport]]",
        "In the middle of the river front stood the great central tower. Beneath it was a water gate, so that boats could come in from the Usk under a pointed arch, once closed by a portcullis whose groove Coxe could still see.[[cite:cb21-coxe-newport,cb21-cadw-newport]] Above was a fine vaulted room, which Coxe called the state room; its ribbed vault has bosses carved with flowers, and an eight-sided turret stands in one corner.[[cite:cb21-coxe-newport,cb21-cadw-newport]] The north tower is half an octagon, and beside it are the remains of the hall, with windows and a fireplace between them.[[cite:cb21-cadw-newport]] The south tower held the lord's own rooms, and fireplaces and corbels can still be seen in it.[[cite:cb21-cadw-newport]]",
        "On the town side the castle may never have been finished.[[cite:cb21-cadw-newport]] Coxe at first thought, as Grose had, that it guarded only the crossing of the river, for it had three strong towers to the water but only a plain wall to the town. His friend Mr Evans put him right: there had been a deep moat and strong walls on the town side too, and a piece of ground called the Castle Green that seemed to have been joined to the castle by a drawbridge.[[cite:cb21-coxe-newport]] By Coxe's time the moat had been filled with earth dug out for the canal, and the Castle Green had become wharves.[[cite:cb21-coxe-newport]]",
        "Ralph Stafford was one of the great soldiers of Edward III. He fought at Crécy in the van, under the Black Prince, and sixty men with lances were raised for the king's service from his lordships of Newport and Netherwent.[[cite:cb21-coxe-newport]]",
        "-> battle-crecy.html | The Welsh at Crécy, 1346",
        "## Glyndŵr Takes Newport",
        "Then came the war of Owain Glyndŵr. In the autumn of 1403 Owain's men took the town of Cardiff and its castle, and Caerphilly, Usk, Caerleon and Newport followed.[[cite:cf-wylie-1404]] Some thirty thousand men were reckoned at his call.[[cite:cf-wylie-1404]] Newport was taken in the rising, and when the church of St Woolos was rebuilt in the fifteenth century, with new aisles, a porch and its west tower, it was work done after the rising had passed.[[cite:nc-cadw]] Jasper Tudor is said to have paid for some of that work.[[cite:nc-cadw]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "-> person-jasper-tudor.html | Jasper Tudor",
        "## The Dukes of Buckingham",
        "The Staffords mended their castle. Between 1436 and 1447 it was improved for Humphrey Stafford, the first Duke of Buckingham.[[cite:cb21-cadw-newport]] He raised the south tower by another storey, and a narrow room and a wall-gallery lit by small windows were made beside the central tower.[[cite:cb21-cadw-newport]] For three more generations Newport, its castle and the lordship of Gwynllŵg stayed with his family.[[cite:cb21-coxe-newport]]",
        "The end came in 1521, when Edward Stafford, the third duke, was executed by Henry VIII. The king seized the castle and the lordship.[[cite:cb21-coxe-newport,cb21-lewis-newport,cb21-cadw-newport]] After that no great lord lived in it again, the castle went into decline, and the town slowly crept in around it.[[cite:cb21-cadw-newport]]",
        "## Herberts, Vans and a Brewery",
        "The ruin passed from hand to hand. It was sold or granted to the Herberts of St Julian's, and came through Mary Herbert to Lord Herbert of Cherbury, and later to the Earl of Powis, who sold it to Charles Van of Llanwern.[[cite:cb21-coxe-newport]] Van let the tower next to the bridge on a long lease to the Rev. Mr Burgh, and the rest he exchanged with William Kemeys of Maindee.[[cite:cb21-coxe-newport]] Mr Burgh's daughter was the first wife of Thomas Johnes, the member of parliament for Cardiganshire who made the famous gardens at Hafod, and just before Coxe wrote, the tower had been bought from them by the Marquess of Worcester.[[cite:cb21-coxe-newport]]",
        "Coxe saw the castle in 1801 at a busy moment for Newport. A new stone bridge of five arches, the work of David Edwards, son of the man who built the bridge at Pontypridd, had just been thrown across the Usk in place of the old timber one.[[cite:cb21-coxe-newport]] One of the octagon towers was still lived in.[[cite:cb21-coxe-newport]] Within half a century Newport had a great dock, opened in October 1842, and sent iron and coal from Monmouthshire and Brecknockshire all over the world.[[cite:cb21-lewis-newport]] Photographs from the late nineteenth century show a brewery built into the ruins of the castle.[[cite:cb21-cadw-newport]]",
        "-> person-thomas-johnes.html | Thomas Johnes of Hafod",
        "-> town-newport.html | The city of Newport",
        "-> battle-the-newport-rising.html | The Newport Rising, 1839",
        "## Newport Castle Today",
        "Clark wrote that the old castle of Newport had long been replaced by a later building, and that is what remains: the fourteenth-century river front of the Audleys and Staffords.[[cite:cb21-clark-newport,cb21-cadw-newport]] It is built of red sandstone with bands of pale grey stone.[[cite:cb21-cadw-newport]] Cadw cares for it, and it is listed Grade II*; with St Woolos, it is almost the only part of medieval Newport still standing.[[cite:cb21-cadw-newport]]",
        "The best place to see it is from the bridge across the Usk. From there the central tower with its water dock comes into view, with a tower at each end, much as the boatmen would have seen it six hundred years ago.[[cite:cb21-cadw-newport-visit]] It is free to view from outside, and when the tide is high the water still comes up into the castle grounds.[[cite:cb21-cadw-newport-visit]] Standing there, with the traffic behind and the tide running below, you can still see why the Cymry called this place simply the New Castle on the Usk.[[cite:cb18-lloyd-gwynllwg]]",
        "## More to Read",
        "-> place-newport-castle-pembrokeshire.html | Newport Castle in Pembrokeshire, the other New Castle",
        "-> place-chepstow.html | Chepstow Castle",
        "-> place-usk-castle.html | Usk Castle",
    ],
    cy=[
        "Saif Castell Casnewydd â’i draed yn y llanw. Mae tri thŵr o dywodfaen coch yn codi’n syth o lan orllewinol afon Wysg, ger y bont, ac yn eu canol bu bwa mawr unwaith yn gadael i gychod hwylio’n syth i mewn i’r castell o’r afon.[[cite:cb21-cadw-newport,cb21-cadw-newport-visit]] Adfail bach yw bellach, wedi’i wasgu rhwng y ffordd, y rheilffordd a’r dŵr, ond bu’n ben ar arglwyddiaeth Gymreig a fu â brenin a sant cyn bod ganddi gastell, ac mae ei hanes yn rhedeg o feibion Iorwerth ab Owain i ddugiaid Buckingham.[[cite:cb21-cadw-newport,cb18-lloyd-gwynllwg]]",
        "|| Lleoliad | Ar lan orllewinol afon Wysg, ger Pont Casnewydd[[cite:cb21-cadw-newport]]",
        "|| Y castell cyntaf | Mwnt a beili ar Fryn Stow, ger eglwys Gwynllyw[[cite:cb21-cadw-newport]]",
        "|| Y castell presennol | Fe’i codwyd rhwng 1327 a 1368 gan Hugh Audley neu Ralph, Iarll Stafford[[cite:cb21-cadw-newport]]",
        "|| Hen enw | Y Castell Newydd ar Wysg[[cite:cb21-brut-1172,cb18-lloyd-gwynllwg]]",
        "|| Rhestredig | Gradd II*, a heneb gofrestredig MM009[[cite:cb21-cadw-newport]]",
        "## Gwlad Gwynllyw",
        "Ymhell cyn unrhyw gastell, Gwynllŵg oedd hon, y wlad rhwng Rhymni ac Wysg.[[cite:cb18-lloyd-gwynllwg]] Cafodd ei henw gan Wynllyw Filwr, a’i hetifeddodd yn brif lys teyrnas ei dad ac a drodd wedyn at fywyd gŵr sanctaidd; ei fab oedd Sant Cadog.[[cite:ps-gwynllyw]] Ar y bryn uwchben yr afon saif yr eglwys a sefydlodd Gwynllyw tua 500 OC yn ôl traddodiad; treuliwyd ei enw ar dafod y Saeson yn Woolos, a’r eglwys bellach yw Eglwys Gadeiriol Casnewydd.[[cite:nc-cadw]] Bu’r tir yn sanctaidd yma ers mil a hanner o flynyddoedd, a daeth y castell yn hwyr iddo.",
        "Daliodd brenhinoedd Gwent a Morgannwg y tir hwn hyd yr unfed ganrif ar ddeg. Ymosododd Caradog ap Gruffudd, y mae’n ymddangos mai Gwynllŵg a Gwent Uwch Coed oedd cartref ei deulu, ar borthdy hela newydd yr Iarll Harold ym Mhorth Sgiwed yn 1065 a’i ddinistrio.[[cite:k3-caradog-dwb]] Ei fab Owain oedd cyndad arglwyddi Cymreig diweddarach Caerllion, a fyddai’n poeni’r castell yng Nghasnewydd am gan mlynedd.[[cite:k3-caradog-dwb]]",
        "-> person-gwynllyw.html | Gwynllyw, brenin a sant Gwynllŵg",
        "-> place-newport-cathedral.html | Eglwys Gadeiriol Casnewydd, eglwys Gwynllyw",
        "## Y Castell Newydd ar Wysg",
        "Pan gipiodd Robert fitz Hamon Forgannwg ar ddiwedd yr unfed ganrif ar ddeg, gwnaed Gwynllŵg yn aelod o’i arglwyddiaeth. Fe’i daliwyd dano i ddechrau gan Robert o Hay, ac wedyn fe’i cadwyd gan y prif arglwydd ei hun.[[cite:cb18-lloyd-gwynllwg]] Islaw bryn Gwynllyw, lle mae Wysg yn ymdroelli trwy ei sianel lanwol lydan i Hafren, cododd y Normaniaid brif gastell yr ardal.[[cite:cb18-lloyd-gwynllwg]] Y Castell Newydd ar Wysg oedd enw’r Cymry arno, neu’n fyr Y Cas Newydd; enwodd y Saeson ef ar ôl yr anheddiad bach wrth ei droed, y New Port neu’r New Borough.[[cite:cb18-lloyd-gwynllwg,cb21-lloyd-1172]] Felly enw’r castell yw enw Cymraeg y ddinas heddiw, Casnewydd.",
        "Dywed Lewis mai Robert, Iarll Caerloyw, mab Harri I, a gododd gastell yma i amddiffyn ei diroedd, a dyna farn Coxe hefyd.[[cite:cb21-lewis-newport,cb21-coxe-newport]] Galwodd Gerallt Gymro’r lle yn Novus Burgus, y Dref Newydd, i’w wahaniaethu oddi wrth hen ddinas Rufeinig Caerllion ychydig filltiroedd i fyny’r afon.[[cite:cb21-lewis-newport]] Nid lle mae’r adfail heddiw y safai’r castell cyntaf hwnnw. Mwnt a beili ydoedd, i fyny ar Fryn Stow, ger eglwys Gwynllyw.[[cite:cb21-cadw-newport,cb21-cadw-newport-visit]]",
        "## Arglwyddi Caerllion",
        "Roedd gan y Castell Newydd gymydog Cymreig na allai fyth ei anwybyddu. Yn nryswch teyrnasiad y Brenin Steffan, adfeddiannodd Morgan ab Owain, ŵyr Caradog ap Gruffudd, gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion.[[cite:cb18-lloyd-gwynllwg]] Pan laddwyd ef yn 1158 dilynodd ei frawd Iorwerth ab Owain ef, a dal Caerllion yn hawl ei deulu.[[cite:cb18-lloyd-gwynllwg]] Yn 1171 cymerodd Harri II Gaerllion oddi ar Iorwerth, ac o hynny ymlaen ymladdodd yn erbyn grym y brenin heb orffwys.[[cite:cb18-lloyd-caerleon]]",
        "Yn 1172 daeth y brenin ei hun trwy Gasnewydd. Mae Brut y Tywysogion yn adrodd sut yr anfonodd Harri, wrth fynd o Gaerdydd ‘hyd y Castell Newydd ar Wysg’, at Iorwerth i ddod i siarad am heddwch, gydag addewid diogelwch iddo ef a’i feibion.[[cite:cb21-brut-1172]] Roedd Owain, mab Iorwerth, ‘gŵr ieuanc tal a hawddgar’, yn paratoi i farchogaeth gyda’i dad i lys y brenin pan gyfarfu un o wŷr Iarll Caerloyw ag ef ar y ffordd o Gaerdydd a’i ladd.[[cite:cb21-brut-1172,cb21-lloyd-1172]] Daeth y trafod i ben yno. Nid ymddiriedodd Iorwerth, ei fab Hywel a llawer eraill yn y brenin mwy, a dygasant ryfel trwy diroedd y brenin hyd Henffordd a Chaerloyw.[[cite:cb21-brut-1172,cb21-coxe-newport]] Aeth y brenin i Ffrainc, ychwanega’r Brut, ‘wedi gosod yr arglwydd Rhys yn ustus ar holl Dde Cymru’.[[cite:cb21-brut-1172]]",
        "Enillodd arglwyddi Caerllion eu neuadd yn ôl. Ar 21 Gorffennaf 1173 cipiodd Iorwerth orthwr Caerllion eto, ac ysbeiliodd Hywel Went Is Coed hyd furiau Cas-gwent.[[cite:cb18-lloyd-caerleon]] Yng nghyngor Caerloyw yn 1175 daeth yr Arglwydd Rhys ar ben tywysogion llai’r De, a rhoddwyd Iorwerth yn ôl yng Nghaerllion trwy ei gymwynas ef.[[cite:cb18-lloyd-caerleon]] Daeth Hywel ab Iorwerth yn arglwydd doeth y gellid ymddiried ynddo. Pan gododd Morgannwg yn 1184 a 1185, gwariwyd llawer o arian ar gynnal adeiladwaith a garsiwn cestyll Casnewydd, Rhymni a’r Castell Newydd, a daliodd Hywel, arglwydd Caerllion bellach, gestyll Morgannwg a Gwynllŵg dros y brenin.[[cite:cb21-lloyd-1185,cb18-lloyd-caerleon]] Canmolodd Gerallt Gymro ef am ennill ymddiriedaeth y ddwy genedl trwy ei degwch.[[cite:cb18-lloyd-caerleon]]",
        "-> place-caerleon.html | Caerllion, dinas y lleng",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Llywelyn Fawr a’r Marshaliaid",
        "Yn y ganrif nesaf daliwyd y castell yn rhyfeloedd Llywelyn Fawr. Yn 1231 llosgodd Llywelyn Drefaldwyn, Maesyfed, y Gelli a Brycheiniog, yna daeth i lawr i Gaerllion, lle dinistriwyd y dref er i’r castell ddal, a chroesi’r bryniau i Gastell-nedd gyda chymorth tywysogion Cymreig Morgannwg.[[cite:cb21-lloyd-1231]] Atebodd y goron ei her, ac ar 2 Gorffennaf aeth gorchmynion allan i achub castell Casnewydd, y dywedid ei fod dan bwysau mawr.[[cite:cb21-lloyd-1231]]",
        "Ddwy flynedd yn ddiweddarach safai’r Cymry a thŷ mawr y Marshaliaid o’r Mers ar yr un ochr. Yn 1233 cododd Richard Marshal, Iarll Penfro, yn erbyn Harri III, a chymerodd Llywelyn ei blaid; yn y rhyfel a ddilynodd enillodd yr iarll y Fenni, Casnewydd a Threfynwy, heblaw ei gestyll ei hun ym Mrynbuga, Caerllion a Chas-gwent.[[cite:cs-lloyd-1233]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> battle-llywelyns-campaign-of-1231.html | Ymgyrch Llywelyn yn 1231",
        "## Llywelyn ap Gruffudd yng Nghasnewydd, 1265",
        "Gwelodd Casnewydd Dywysog Cymru eto yn 1265. Yr haf hwnnw gwnaeth Simon de Montfort, a oedd yn dal Harri III yn gaeth, gytundeb â Llywelyn ap Gruffudd a symud tua’r de, gan obeithio croesi Hafren o Gasnewydd a chyrraedd Bryste felly.[[cite:mm-lloyd-1265]] Cipiodd Drefynwy, Brynbuga a Chasnewydd ei hun, cestyll Caerloyw i gyd ar y pryd, ‘heb fawr o drafferth, a gollwng Llywelyn yn rhydd ar wastadeddau Gwent’.[[cite:mm-lloyd-1265]] Ond rhwystrodd byddin yr Arglwydd Edward y groesfan dros yr afon a throi’r iarll yn ôl i fryniau Cymru.[[cite:mm-lloyd-1265]] Clywodd Lewis yng Nghasnewydd mai Harri III a gododd dŵr Gwynllyw yn wobr i’r trefwyr am sefyll yn erbyn Simon de Montfort.[[cite:cb21-lewis-newport]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Etifeddiaeth Clare",
        "Trwy’r holl flynyddoedd hyn perthynai Casnewydd i ieirll Caerloyw. O Robert o Gaerloyw aeth trwy briodas i dŷ Clare, a daliodd ieirll Clare ef, gydag arglwyddiaeth gyfan Morgannwg, hyd 1314.[[cite:cb21-coxe-newport,cb21-cadw-newport]] Y flwyddyn honno lladdwyd yr Iarll ifanc Gilbert de Clare yn Bannockburn, a rhannwyd ei diroedd mawr rhwng ei dair chwaer.[[cite:cb21-coxe-newport,t3c-cow-appraisal]] Torrwyd Gwynllŵg oddi wrth Forgannwg a daeth yn arglwyddiaeth ar ei phen ei hun, a Chasnewydd yn brif dref iddi.[[cite:cb21-cadw-newport]]",
        "Aeth Casnewydd i Margaret de Clare a’i gŵr Hugh Audley. Mae Coxe yn adrodd sut y gorfodwyd hi i ildio’r castell a’r dref i ŵr ei chwaer, Hugh le Despenser yr ieuaf, ffefryn Edward II, a enillodd gan y brenin siarter breintiau i’w fwrdeisiaid yng Nghasnewydd.[[cite:cb21-coxe-newport]] Credai Lewis hefyd mai gan Edward II y daeth siarter gyntaf y dref.[[cite:cb21-lewis-newport]] Pan gwympodd Despenser yn 1326 aeth Casnewydd yn ôl i Hugh Audley.[[cite:cb21-coxe-newport]]",
        "## Castell ar y Dŵr",
        "Yn awr daeth y castell i lawr o’r bryn at yr afon. Rhwng 1327 a 1368 cododd Hugh Audley neu ei fab-yng-nghyfraith Ralph, Iarll Stafford, gastell newydd ar lan Wysg, yn lle’r hen fwnt ar Fryn Stow.[[cite:cb21-cadw-newport]] Fe’i cynlluniwyd o amgylch yr afon. Wynebai ei ochr gryfaf y dŵr, gyda thri thŵr ar hyd y lan.[[cite:cb21-cadw-newport,cb21-coxe-newport]] Rhedai ffos ddofn o amgylch y llenfur, a llenwai â dŵr ar bob llanw uchel.[[cite:cb21-cadw-newport-visit]] Clywodd Coxe fod y llanw yno’n codi tri deg chwech troedfedd fel arfer, a phedwar deg dau weithiau.[[cite:cb21-coxe-newport]]",
        "Yng nghanol ffrynt yr afon safai’r tŵr canol mawr. Oddi tano roedd porth dŵr, fel y gallai cychod ddod i mewn o Wysg dan fwa pigfain, a gaeid unwaith gan borthcwlis y gallai Coxe weld ei rigol o hyd.[[cite:cb21-coxe-newport,cb21-cadw-newport]] Uwchben roedd ystafell gromennog gain, a alwai Coxe yn ystafell wladol; mae gan ei chromen asennog fosau wedi’u cerfio â blodau, a saif tyred wythonglog mewn un gornel.[[cite:cb21-coxe-newport,cb21-cadw-newport]] Hanner wythongl yw’r tŵr gogleddol, ac wrth ei ymyl mae gweddillion y neuadd, gyda ffenestri a lle tân rhyngddynt.[[cite:cb21-cadw-newport]] Yn y tŵr deheuol roedd ystafelloedd yr arglwydd ei hun, a gellir gweld llefydd tân a chorbelau ynddo o hyd.[[cite:cb21-cadw-newport]]",
        "Ar ochr y dref efallai na orffennwyd y castell byth.[[cite:cb21-cadw-newport]] Tybiodd Coxe i ddechrau, fel Grose, mai gwarchod croesfan yr afon yn unig a wnâi, gan fod iddo dri thŵr cryf tua’r dŵr ond dim ond mur plaen tua’r dref. Cywirodd ei gyfaill Mr Evans ef: bu ffos ddofn a muriau cryf ar ochr y dref hefyd, a darn o dir o’r enw Lawnt y Castell a oedd, mae’n debyg, wedi’i gysylltu â’r castell gan bont godi.[[cite:cb21-coxe-newport]] Erbyn dyddiau Coxe roedd y ffos wedi’i llenwi â phridd a gloddiwyd i’r gamlas, a Lawnt y Castell wedi troi’n lanfeydd.[[cite:cb21-coxe-newport]]",
        "Roedd Ralph Stafford yn un o filwyr mawr Edward III. Ymladdodd yn Crécy ym mlaen y fyddin, dan y Tywysog Du, a chodwyd trigain o wŷr â gwaywffyn i wasanaeth y brenin o’i arglwyddiaethau yng Nghasnewydd a Gwent Is Coed.[[cite:cb21-coxe-newport]]",
        "-> battle-crecy.html | Y Cymry yn Crécy, 1346",
        "## Glyndŵr yn Cipio Casnewydd",
        "Yna daeth rhyfel Owain Glyndŵr. Yn hydref 1403 cipiodd gwŷr Owain dref Caerdydd a’i chastell, a dilynodd Caerffili, Brynbuga, Caerllion a Chasnewydd.[[cite:cf-wylie-1404]] Cyfrifid tua deng mil ar hugain o wŷr wrth ei alwad.[[cite:cf-wylie-1404]] Cipiwyd Casnewydd yn y gwrthryfel, a phan ailgodwyd eglwys Gwynllyw yn y bymthegfed ganrif, gydag eiliau newydd, porth a’i thŵr gorllewinol, gwaith wedi i’r gwrthryfel fynd heibio oedd hynny.[[cite:nc-cadw]] Dywedir i Siasbar Tudur dalu am ran o’r gwaith hwnnw.[[cite:nc-cadw]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "-> person-jasper-tudor.html | Siasbar Tudur",
        "## Dugiaid Buckingham",
        "Trwsiodd teulu Stafford eu castell. Rhwng 1436 a 1447 fe’i gwellwyd i Humphrey Stafford, Dug cyntaf Buckingham.[[cite:cb21-cadw-newport]] Cododd y tŵr deheuol lawr arall yn uwch, a gwnaed ystafell gul ac oriel-fur wedi’i goleuo â ffenestri bach wrth ymyl y tŵr canol.[[cite:cb21-cadw-newport]] Am dair cenhedlaeth arall arhosodd Casnewydd, ei gastell ac arglwyddiaeth Gwynllŵg gyda’i deulu.[[cite:cb21-coxe-newport]]",
        "Daeth y diwedd yn 1521, pan ddienyddiwyd Edward Stafford, y trydydd dug, gan Harri VIII. Cipiodd y brenin y castell a’r arglwyddiaeth.[[cite:cb21-coxe-newport,cb21-lewis-newport,cb21-cadw-newport]] Wedi hynny ni fu arglwydd mawr yn byw ynddo byth eto, dirywiodd y castell, ac yn araf cauodd y dref amdano.[[cite:cb21-cadw-newport]]",
        "## Herbertiaid, Teulu Van a Bragdy",
        "Aeth yr adfail o law i law. Fe’i gwerthwyd neu’i roi i Herbertiaid St Julian’s, a daeth trwy Mary Herbert i’r Arglwydd Herbert o Cherbury, ac wedyn i Iarll Powis, a’i gwerthodd i Charles Van o Lanwern.[[cite:cb21-coxe-newport]] Gosododd Van y tŵr nesaf at y bont ar les hir i’r Parch. Mr Burgh, a chyfnewidiodd y gweddill â William Kemeys o Faendy.[[cite:cb21-coxe-newport]] Merch Mr Burgh oedd gwraig gyntaf Thomas Johnes, aelod seneddol sir Aberteifi a greodd y gerddi enwog yn yr Hafod, ac ychydig cyn i Coxe ysgrifennu roedd Ardalydd Caerwrangon wedi prynu’r tŵr ganddynt.[[cite:cb21-coxe-newport]]",
        "Gwelodd Coxe y castell yn 1801 ar adeg brysur i Gasnewydd. Roedd pont garreg newydd bum bwa, gwaith David Edwards, mab y gŵr a gododd y bont ym Mhontypridd, newydd ei chodi dros Wysg yn lle’r hen un bren.[[cite:cb21-coxe-newport]] Roedd rhywun yn dal i fyw yn un o’r tyrau wythonglog.[[cite:cb21-coxe-newport]] O fewn hanner canrif roedd gan Gasnewydd ddoc mawr, a agorwyd yn Hydref 1842, ac anfonai haearn a glo o sir Fynwy a sir Frycheiniog i bedwar ban byd.[[cite:cb21-lewis-newport]] Mae lluniau o ddiwedd y bedwaredd ganrif ar bymtheg yn dangos bragdy wedi’i godi yn adfeilion y castell.[[cite:cb21-cadw-newport]]",
        "-> person-thomas-johnes.html | Thomas Johnes o’r Hafod",
        "-> town-newport.html | Dinas Casnewydd",
        "-> battle-the-newport-rising.html | Gwrthryfel Casnewydd, 1839",
        "## Castell Casnewydd Heddiw",
        "Ysgrifennodd Clark fod hen gastell Casnewydd wedi’i ddisodli ers tro gan adeilad diweddarach, a dyna sy’n aros: ffrynt afon teulu Audley a theulu Stafford o’r bedwaredd ganrif ar ddeg.[[cite:cb21-clark-newport,cb21-cadw-newport]] Fe’i codwyd o dywodfaen coch gyda bandiau o garreg lwyd olau.[[cite:cb21-cadw-newport]] Cadw sy’n gofalu amdano, ac mae’n rhestredig Gradd II*; gydag eglwys Gwynllyw, dyma bron yr unig ran o Gasnewydd ganoloesol sy’n dal i sefyll.[[cite:cb21-cadw-newport]]",
        "Y lle gorau i’w weld yw o’r bont dros Wysg. Oddi yno daw’r tŵr canol a’i ddoc dŵr i’r golwg, gyda thŵr ym mhob pen, yn debyg iawn i’r hyn a welai’r cychwyr chwe chan mlynedd yn ôl.[[cite:cb21-cadw-newport-visit]] Mae am ddim i’w weld o’r tu allan, a phan fo’r llanw’n uchel mae’r dŵr yn dal i ddod i fyny i dir y castell.[[cite:cb21-cadw-newport-visit]] O sefyll yno, a’r traffig y tu ôl a’r llanw’n rhedeg islaw, gallwch weld o hyd pam y galwodd y Cymry’r lle hwn yn syml y Castell Newydd ar Wysg.[[cite:cb18-lloyd-gwynllwg]]",
        "## Rhagor i’w Ddarllen",
        "-> place-newport-castle-pembrokeshire.html | Castell Trefdraeth yn Sir Benfro, y Castell Newydd arall",
        "-> place-chepstow.html | Castell Cas-gwent",
        "-> place-usk-castle.html | Castell Brynbuga",
    ])

# =====================================================================
LONG["st-quintins-castle"] = dict(
    en=[
        "St Quintin's Castle stands on a green spur above a loop of the River Thaw, a short walk from the market town of Cowbridge. What you see first is its gatehouse: two towers with cut-off corners, a tall pointed archway between them, and the groove where a portcullis once dropped.[[cite:cb21-cadw-stq]] Behind it lies a large, quiet court of grass with the stump of a much older keep in the middle.[[cite:cb21-cadw-stq-sam]] The castle has two names, Llanblethian Castle from its parish and St Quintin's from its first lords, and two lives: a small Norman stronghold of the twelfth century, and a great new castle begun just before its builder fell at Bannockburn.[[cite:cb21-cadw-stq,t3c-cow-appraisal]]",
        "|| Stands | About 450 metres north-east of Llanblethian church, above the Thaw[[cite:cb21-cadw-stq]]",
        "|| Built | A keep of the twelfth century; the gatehouse and walls about 1312[[cite:cb21-cadw-stq]]",
        "|| Builders | The St Quintin family; then Gilbert de Clare, Earl of Gloucester[[cite:cb21-cadw-stq]]",
        "|| Court | About 52 by 50 metres inside the curtain wall[[cite:cb21-cadw-stq]]",
        "|| Protected | Listed building and scheduled monument GM094[[cite:cb21-cadw-stq,cb21-cadw-stq-sam]]",
        "## Bleiddian's Parish",
        "The castle takes one of its names from the parish, and the parish from a saint. Llanblethian is Llanfleiddian, the church of Bleiddian, whose name means the young wolf; the Iolo manuscripts make him a bishop who came to this island with St Garmon.[[cite:sp-bleiddian-lbs]] A saying of his was remembered in Glamorgan: ‘To possess reason is to possess everything’, Meddu pwyll meddu'r cyfan.[[cite:sp-bleiddian-lbs]] His church still stands on the brow of a steep slope, a short walk from the castle.[[cite:cb21-lewis-llanblethian]] Llanblethian was the mother church of the district, with chapels at Cowbridge, Llangan and Welsh St Donats.[[cite:t3c-cow-appraisal]]",
        "People had lived on these hills long before. On Llanblethian Hill stands Caer Dynnaf, an early Iron Age hillfort, and at Breach Farm nearby a round cairn of 1400 to 1200 BC held bronze axe-heads and flint arrowheads.[[cite:t3c-cow-appraisal]]",
        "-> person-bleiddian.html | Bleiddian, the saint of Llanblethian",
        "## Iestyn's Land and Fitz Hamon's Knights",
        "This was the heart of Morgannwg, the kingdom of Iestyn ap Gwrgant. When the Normans under Robert fitz Hamon overcame Iestyn at the end of the eleventh century, Lewis wrote, this part of his kingdom was given to a knight called St Quintin, who built the castle of Llanblethian.[[cite:cb21-lewis-llanblethian]] Lloyd names the great men of the lowlands: William of London at Ogmore, Robert of Umfreville at Penmark, Robert le Sor at Peterston, and ‘Herbert of St. Quintin's at Llanblethian, near Cowbridge’.[[cite:cb21-lloyd-stq]]",
        "Herbert de St Quintin is a real man in the records. He and Robert le Sor witness a charter drawn up in fitz Hamon's own time, and by 1126 a Richard had followed Herbert as lord.[[cite:cb21-lloyd-stq]] Clark counted the St Quintins among the few families who held member-lordships in Glamorgan, ‘with powers of life and death and other Marcher privileges’.[[cite:cb21-clark-lom-stq]] Only one part of the castle can be tied to them: the ruined keep of the twelfth century that still stands on its mound in the middle of the court.[[cite:cb21-cadw-stq]] Clark wrote simply, ‘Llanblethian Castle was the seat of the St. Quintins’.[[cite:cb21-clark-mma-stq]] The family still held their ten knights' fees a century later: in the Pipe Roll of 1202 Herbert de St Quintin paid three marks for them, and in the next roll fifty.[[cite:cb21-clark-lom-llanb]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "## The Key Carried to the Mountains",
        "The parish of Llanblethian kept its own spirit under its Norman lords. In 1231 the abbey of Tewkesbury claimed the church of Llanblethian, and the monks sent Brother Eustace to take possession of it. ‘He found the church locked and the key carried off to the mountains’, so he had to take possession standing in the porch.[[cite:cb21-clark-lom-llanb]] Then, Clark tells, ‘the Welsh replied to this by taking him prisoner on the highway, and keeping him three days in the mountains’.[[cite:cb21-clark-lom-llanb]] Clark thought the people of the parish were the bolder because Llywelyn the Great was in the field that summer, attacking Brecknock, coming down on Caerleon and crossing the hills to Neath.[[cite:cb21-clark-lom-llanb,cb21-lloyd-1231]]",
        "## The Marshal's War",
        "The St Quintins did not keep their castle in peace. In 1233 Richard Marshal, Earl of Pembroke, rose against Henry III, Llywelyn the Great took his side, and the Cymry fought alongside the Marshal and the knights of Glamorgan.[[cite:cs-lloyd-1233]] Among the Marshal's men Lloyd lists Gilbert Turbeville, Raymond Sully, Gilbert Umfraville and ‘John of St. Quintin’.[[cite:cb21-lloyd-stq]] In that same year, Cadw records, the St Quintins were turned out of Llanblethian by Richard Siward.[[cite:cb21-cadw-stq]]",
        "Siward was the lord of Talyfan, a few miles to the north, ‘a bold and distinguished soldier’ in Clark's words.[[cite:cb21-clark-lom-stq]] He too was a friend of the Earl Marshal. In 1233 he and Philip Basset rescued Hubert de Burgh from his prison at Devizes and brought him by Aust to Chepstow, and for a time afterwards the king even made Siward keeper of Glamorgan.[[cite:cb21-clark-lom-stq]] When the lordship passed to Gilbert Marshal in 1235, John de St Quintin was among those restored, and was to have his castle of Llanblethian back.[[cite:cb21-clark-lom-stq]] But the family's hold was weak. Clark found that they ‘left no special tradition or mark in the county’, and that before 1249 they were gone and Siward held their lands.[[cite:cb21-clark-lom-stq]] Their line did not vanish, though. Clark traced the blood of the St Quintin heiress, mingled with that of the Fitz Hughs and the Marmions, to the Parrs of Kendal and on to the Herberts of Wilton.[[cite:cb21-clark-lom-stq]]",
        "Siward's own turn came next. On his outlawry in 1245, Cadw says, the castle passed to Richard de Clare, lord of Glamorgan; Clark dates his fall to 1249.[[cite:cb21-cadw-stq,cb21-clark-lom-stq]] Siward was remembered for one more thing: a lawsuit against Gilbert, Earl of Gloucester, which turned on a question that mattered to every lord of the March, how far a man could appeal from the court of a Marcher earl to the king's court at Westminster.[[cite:cb21-clark-lom-stq]] From then on Llanblethian was a castle of the chief lord, the Clare earls of Gloucester, and so it stayed.[[cite:cb21-cadw-stq]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "## The Last of the Clares",
        "The man who gave the castle its great gatehouse was the last Clare earl, Gilbert. He began a new walled enclosure here about 1312.[[cite:cb21-cadw-stq]] The building was still going on in 1314 when he was killed, aged only twenty-three, at the battle of Bannockburn.[[cite:t3c-cow-appraisal]] His death broke up the Clare lands for ever.[[cite:cb21-coxe-newport]]",
        "The work he left shows a lord who knew the best castle builders of his day. The gatehouse has links in style with Caerphilly, the vast castle a few miles to the east.[[cite:cb21-cadw-stq]] Clark put the fine gateways at Neath and Llanblethian in the reigns of Henry III or Edward I, ‘a great age for castle building in Wales’.[[cite:cb12-clark-morgan]]",
        "-> place-caerffili.html | Caerphilly Castle",
        "## What the Castle Was For",
        "Llanblethian was never one of the great royal fortresses that held the roads into Wales. Clark sorted the castles of Glamorgan into two kinds. Cardiff, Neath and Swansea, and perhaps Loughor, guarded the lower valleys of the great rivers; but castles such as Talyfan, Llanblethian and a score of others ‘were intended to guard private domains, and did not command the main passes of the district’.[[cite:cb21-clark-lom-llanb]] It was a lord's house and the centre of his lands, the place where his rents were paid and his court was held, close beside a market town and a mother church.[[cite:cb21-clark-lom-stq,t3c-cow-appraisal]]",
        "## The Gatehouse and the Court",
        "The gatehouse is set forward from the line of the curtain wall.[[cite:cb21-cadw-stq]] It is built of the local grey lias stone, with dressings of buff Sutton stone.[[cite:cb21-cadw-stq]] The central archway is a Gothic one, with a slot for the portcullis, and the towers on each side have their corners cut off at a slant.[[cite:cb21-cadw-stq]] At ground level are cross-shaped arrow loops; most of the dressed stone of the windows and upper loops has been taken away.[[cite:cb21-cadw-stq]] A smaller arch opens on the back of the gatehouse, into the court.[[cite:cb21-cadw-stq]]",
        "The curtain wall encloses an uneven four-sided court about 52 metres by 50.[[cite:cb21-cadw-stq]] There are foundations of towers at its north and south corners, and of a turret to the north-west, and a high stretch of the wall still stands on the north side.[[cite:cb21-cadw-stq,cb21-cadw-stq-sam]] In the middle, on a mound, is the shell of a thick-walled building, probably the old keep of the St Quintins.[[cite:cb21-cadw-stq-sam]] So the two castles still stand one inside the other: the Norman tower in the centre, and the fourteenth-century court built around it.",
        "## Despenser's Widow and Guy de Brien",
        "After Bannockburn the Clare lands were shared among Gilbert's three sisters; the eldest, Eleanor, was the wife of Hugh le Despenser the younger.[[cite:cb21-coxe-newport]] Lewis found that the castle and manor of Llanblethian later formed part of the dower of a Despenser widow when she married Guy de Brien.[[cite:cb21-lewis-llanblethian]] It had become one of the many houses of a great family who lived elsewhere.",
        "## Glyndŵr in the Vale",
        "In the war of Owain Glyndŵr the people of the Vale gathered to him. The manuscripts of Iolo Morganwg record that in his days in Glamorgan Owain won the castle of Cardiff and many more, and that he also pulled down the castles of Penlline, Llandough, Flemingston, Dunraven, Talyfan, Llanblethian, Llanquian, Malefant and Penmark; ‘many of the country people collected round him with one accord’.[[cite:ddf-iolo-glyndwr]] Talyfan, Siward's old castle, and Llanquian, a round tower built by the de Wintons, were Llanblethian's neighbours.[[cite:cb21-clark-mma-stq]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> person-iolo-morganwg.html | Iolo Morganwg",
        "## A Prison and a Mayor",
        "From the fifteenth century on, the castle was used as a prison.[[cite:cb21-cadw-stq]] Its links with the town below lasted far longer. Cowbridge was a borough of the chief lord, walled and strongly fortified.[[cite:cb21-clark-mma-stq]] Its south gate and part of its wall still stand, and a charter of Henry VII's third year speaks of a tower and a north wall then standing.[[cite:cb21-clark-lom-llanb]] The town's North Gate was out of use by 1622, the West Gate was pulled down in 1754, and the East Gate was gone by 1770.[[cite:t3c-cow-appraisal]] The courts of the Hundred of Cowbridge met in its Guildhall, the town laws were written out in 1610, and from 1685 to 1919 its grammar school was governed by Jesus College, Oxford.[[cite:t3c-cow-appraisal]] By the end of the thirteenth century it was second only to Cardiff among the boroughs of Glamorgan, and Welsh burgesses are recorded there by 1315.[[cite:t3c-cow-appraisal]] Lewis thought the town began as a dependency of the castle and lordship of St Quintin.[[cite:cb21-lewis-cowbridge]]",
        "In Lewis's day the head of the town council was still ‘the constable of the castle of St. Quentin’, ‘commonly called mayor’, chosen by the Stuart family, the Marquesses of Bute.[[cite:cb21-lewis-cowbridge]] So for centuries after the last soldier had left it, the castle on the hill still gave the people of Cowbridge their mayor.",
        "-> town-cowbridge.html | Cowbridge, Y Bont-faen",
        "## Llanblethian's Gifts to Wales",
        "The little parish under the castle gave Wales more than stones. The father of Sir Leoline Jenkins, the great lawyer and benefactor of Jesus College, Oxford, was a man of Llanblethian; Leoline went to school at Cowbridge.[[cite:d4a-jenkins-dwb]] Lewis found that Leoline gave Llanblethian a bell worth seventy pounds to complete its ring of bells.[[cite:cb21-lewis-llanblethian]] And it was the Rev. Thomas Wilkins of Llanblethian who gave the Red Book of Hergest, one of the greatest of all Cymraeg manuscripts, to Jesus College.[[cite:bk3b-evans-red]]",
        "-> person-leoline-jenkins.html | Sir Leoline Jenkins",
        "## St Quintin's Castle Today",
        "When Lewis saw the castle it stood ‘on the summit of a hill round the foot of which the river flows’, its chief feature ‘a gateway, mantled with ivy’.[[cite:cb21-lewis-llanblethian]] The ivy has gone, and the ruin is now a scheduled monument, kept for its national importance.[[cite:cb21-cadw-stq-sam]] You can walk up from Cowbridge, pass under Gilbert de Clare's arch, and stand on the old keep mound in the middle of the court, where Herbert de St Quintin's tower looked out over the Vale nine hundred years ago.[[cite:cb21-cadw-stq,cb21-lloyd-stq]]",
        "## More to Read",
        "-> place-cardiff-castle.html | Cardiff Castle, the head of the lordship",
        "-> place-ogmore-castle.html | Ogmore Castle, the seat of William of London",
        "-> place-old-beaupre-castle.html | Old Beaupre Castle, nearby in the Vale",
    ],
    cy=[
        "Saif Castell St Quintin ar esgair werdd uwchben dolen yn afon Ddawan, dafliad carreg o dref farchnad y Bont-faen. Yr hyn a welwch gyntaf yw ei borthdy: dau dŵr â chorneli wedi’u torri, bwa pigfain tal rhyngddynt, a’r rhigol lle disgynnai porthcwlis gynt.[[cite:cb21-cadw-stq]] Y tu ôl iddo mae cwrt mawr tawel o laswellt a bonyn gorthwr llawer hŷn yn ei ganol.[[cite:cb21-cadw-stq-sam]] Mae gan y castell ddau enw, Castell Llanfleiddan o’i blwyf a Chastell St Quintin o’i arglwyddi cyntaf, a dau fywyd: amddiffynfa Normanaidd fach o’r ddeuddegfed ganrif, a chastell newydd mawr a ddechreuwyd ychydig cyn i’w adeiladydd syrthio yn Bannockburn.[[cite:cb21-cadw-stq,t3c-cow-appraisal]]",
        "|| Lleoliad | Tua 450 metr i’r gogledd-ddwyrain o eglwys Llanfleiddan, uwchben Ddawan[[cite:cb21-cadw-stq]]",
        "|| Codwyd | Gorthwr o’r ddeuddegfed ganrif; y porthdy a’r muriau tua 1312[[cite:cb21-cadw-stq]]",
        "|| Adeiladwyr | Teulu St Quintin; wedyn Gilbert de Clare, Iarll Caerloyw[[cite:cb21-cadw-stq]]",
        "|| Cwrt | Tua 52 wrth 50 metr o fewn y llenfur[[cite:cb21-cadw-stq]]",
        "|| Gwarchodaeth | Adeilad rhestredig a heneb gofrestredig GM094[[cite:cb21-cadw-stq,cb21-cadw-stq-sam]]",
        "## Plwyf Bleiddian",
        "Mae’r castell yn cael un o’i enwau gan y plwyf, a’r plwyf gan sant. Llanfleiddian yw Llanblethian, eglwys Bleiddian, y mae ei enw’n golygu’r blaidd ifanc; mae llawysgrifau Iolo yn ei wneud yn esgob a ddaeth i’r ynys hon gyda Sant Garmon.[[cite:sp-bleiddian-lbs]] Cofid un o’i ddywediadau ym Morgannwg: ‘Meddu pwyll meddu’r cyfan’.[[cite:sp-bleiddian-lbs]] Saif ei eglwys o hyd ar ael llethr serth, dafliad carreg o’r castell.[[cite:cb21-lewis-llanblethian]] Llanfleiddan oedd mam-eglwys yr ardal, gyda chapeli yn y Bont-faen, Llan-gan a Llanddunwyd.[[cite:t3c-cow-appraisal]]",
        "Bu pobl yn byw ar y bryniau hyn ymhell cyn hynny. Ar Fryn Llanfleiddan saif Caer Dynnaf, bryngaer o ddechrau Oes yr Haearn, ac yn Breach Farm gerllaw roedd carnedd gron o 1400 i 1200 CC yn dal pennau bwyeill efydd a phennau saethau callestr.[[cite:t3c-cow-appraisal]]",
        "-> person-bleiddian.html | Bleiddian, sant Llanfleiddan",
        "## Tir Iestyn a Marchogion Fitz Hamon",
        "Dyma galon Morgannwg, teyrnas Iestyn ap Gwrgant. Pan drechodd y Normaniaid dan Robert fitz Hamon Iestyn ar ddiwedd yr unfed ganrif ar ddeg, ysgrifennodd Lewis, rhoddwyd y rhan hon o’i deyrnas i farchog o’r enw St Quintin, a gododd gastell Llanfleiddan.[[cite:cb21-lewis-llanblethian]] Mae Lloyd yn enwi gwŷr mawr yr iseldir: William o Lundain yn Ogwr, Robert o Umfreville ym Mhen-marc, Robert le Sor yn Llanbedr-y-fro, a ‘Herbert o St. Quintin yn Llanfleiddan, ger y Bont-faen’.[[cite:cb21-lloyd-stq]]",
        "Mae Herbert de St Quintin yn ŵr go iawn yn y cofnodion. Mae ef a Robert le Sor yn tystio i siarter a luniwyd yn amser fitz Hamon ei hun, ac erbyn 1126 roedd Richard wedi dilyn Herbert yn arglwydd.[[cite:cb21-lloyd-stq]] Cyfrifai Clark deulu St Quintin ymhlith yr ychydig deuluoedd a ddaliai aelod-arglwyddiaethau ym Morgannwg, ‘gyda grym bywyd a marwolaeth a breintiau eraill y Mers’.[[cite:cb21-clark-lom-stq]] Dim ond un rhan o’r castell y gellir ei chysylltu â hwy: y gorthwr adfeiliedig o’r ddeuddegfed ganrif sy’n dal i sefyll ar ei dwmpath yng nghanol y cwrt.[[cite:cb21-cadw-stq]] Ysgrifennodd Clark yn syml, ‘Castell Llanfleiddan oedd cartref teulu St. Quintin’.[[cite:cb21-clark-mma-stq]] Roedd y teulu’n dal eu deg ffi marchog ganrif yn ddiweddarach: yn Rhôl y Pib 1202 talodd Herbert de St Quintin dri marc amdanynt, ac yn y rhôl nesaf hanner cant.[[cite:cb21-clark-lom-llanb]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "## Yr Allwedd i’r Mynyddoedd",
        "Cadwodd plwyf Llanfleiddan ei ysbryd ei hun dan ei arglwyddi Normanaidd. Yn 1231 hawliodd abaty Tewkesbury eglwys Llanfleiddan, ac anfonodd y mynaich y Brawd Eustace i gymryd meddiant ohoni. ‘Cafodd yr eglwys ar glo a’r allwedd wedi’i chario i’r mynyddoedd’, felly bu’n rhaid iddo gymryd meddiant gan sefyll yn y porth.[[cite:cb21-clark-lom-llanb]] Yna, medd Clark, ‘atebodd y Cymry trwy ei ddal yn garcharor ar y briffordd, a’i gadw dridiau yn y mynyddoedd’.[[cite:cb21-clark-lom-llanb]] Credai Clark fod pobl y plwyf yn fwy beiddgar am fod Llywelyn Fawr yn y maes yr haf hwnnw, yn ymosod ar Frycheiniog, yn disgyn ar Gaerllion ac yn croesi’r bryniau i Gastell-nedd.[[cite:cb21-clark-lom-llanb,cb21-lloyd-1231]]",
        "## Rhyfel y Marshal",
        "Ni chadwodd teulu St Quintin eu castell mewn heddwch. Yn 1233 cododd Richard Marshal, Iarll Penfro, yn erbyn Harri III, cymerodd Llywelyn Fawr ei blaid, ac ymladdodd y Cymry ochr yn ochr â’r Marshal a marchogion Morgannwg.[[cite:cs-lloyd-1233]] Ymhlith gwŷr y Marshal mae Lloyd yn enwi Gilbert Turbeville, Raymond Sully, Gilbert Umfraville a ‘John o St. Quintin’.[[cite:cb21-lloyd-stq]] Yr un flwyddyn, yn ôl Cadw, trowyd teulu St Quintin allan o Lanfleiddan gan Richard Siward.[[cite:cb21-cadw-stq]]",
        "Siward oedd arglwydd Tal-y-fan, ychydig filltiroedd i’r gogledd, ‘milwr beiddgar a nodedig’ yng ngeiriau Clark.[[cite:cb21-clark-lom-stq]] Roedd yntau hefyd yn gyfaill i’r Iarll Marshal. Yn 1233 achubodd ef a Philip Basset Hubert de Burgh o’i garchar yn Devizes a’i ddwyn trwy Aust i Gas-gwent, ac am gyfnod wedyn gwnaeth y brenin Siward hyd yn oed yn geidwad Morgannwg.[[cite:cb21-clark-lom-stq]] Pan aeth yr arglwyddiaeth i Gilbert Marshal yn 1235, roedd John de St Quintin ymhlith y rhai a adferwyd, ac roedd i gael ei gastell yn Llanfleiddan yn ôl.[[cite:cb21-clark-lom-stq]] Ond gwan oedd gafael y teulu. Cafodd Clark na ‘adawsant draddodiad na marc arbennig yn y sir’, a’u bod wedi mynd cyn 1249 a Siward yn dal eu tiroedd.[[cite:cb21-clark-lom-stq]] Ond ni ddiflannodd eu llinach. Olrheiniodd Clark waed aeres teulu St Quintin, yn gymysg â gwaed y Fitz Hughs a’r Marmions, i deulu Parr o Kendal ac ymlaen i Herbertiaid Wilton.[[cite:cb21-clark-lom-stq]]",
        "Daeth tro Siward ei hun nesaf. Pan gafodd ei wahardd yn 1245, medd Cadw, aeth y castell i Richard de Clare, arglwydd Morgannwg; mae Clark yn dyddio ei gwymp i 1249.[[cite:cb21-cadw-stq,cb21-clark-lom-stq]] Cofid Siward am un peth arall: achos cyfreithiol yn erbyn Gilbert, Iarll Caerloyw, a drôi ar gwestiwn o bwys i bob arglwydd yn y Mers, sef i ba raddau y gallai dyn apelio o lys iarll y Mers i lys y brenin yn Westminster.[[cite:cb21-clark-lom-stq]] O hynny ymlaen castell y prif arglwydd, ieirll Clare Caerloyw, oedd Llanfleiddan, a felly y bu.[[cite:cb21-cadw-stq]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Yr Olaf o Deulu Clare",
        "Y gŵr a roddodd ei borthdy mawr i’r castell oedd iarll olaf teulu Clare, Gilbert. Dechreuodd amgaead caerog newydd yma tua 1312.[[cite:cb21-cadw-stq]] Roedd yr adeiladu’n dal i fynd yn 1314 pan laddwyd ef, yn ddim ond tair ar hugain oed, ym mrwydr Bannockburn.[[cite:t3c-cow-appraisal]] Chwalodd ei farwolaeth diroedd teulu Clare am byth.[[cite:cb21-coxe-newport]]",
        "Mae’r gwaith a adawodd yn dangos arglwydd a adwaenai adeiladwyr cestyll gorau ei ddydd. Mae arddull y porthdy yn debyg i Gaerffili, y castell anferth ychydig filltiroedd i’r dwyrain.[[cite:cb21-cadw-stq]] Rhoddodd Clark byrth cain Castell-nedd a Llanfleiddan yn nheyrnasiad Harri III neu Edward I, ‘oes fawr i godi cestyll yng Nghymru’.[[cite:cb12-clark-morgan]]",
        "-> place-caerffili.html | Castell Caerffili",
        "## I Beth y Bu’r Castell",
        "Ni fu Llanfleiddan erioed yn un o’r caerau brenhinol mawr a ddaliai’r ffyrdd i Gymru. Rhannodd Clark gestyll Morgannwg yn ddau fath. Gwarchodai Caerdydd, Castell-nedd ac Abertawe, a Chasllwchwr efallai, gymoedd isaf yr afonydd mawr; ond ‘bwriadwyd’ cestyll fel Tal-y-fan, Llanfleiddan ac ugain arall ‘i warchod tiroedd preifat, ac ni reolent brif fylchau’r ardal’.[[cite:cb21-clark-lom-llanb]] Tŷ arglwydd a chanol ei diroedd ydoedd, y lle y telid ei renti ac y cynhelid ei lys, yn ymyl tref farchnad a mam-eglwys.[[cite:cb21-clark-lom-stq,t3c-cow-appraisal]]",
        "## Y Porthdy a’r Cwrt",
        "Mae’r porthdy wedi’i osod o flaen llinell y llenfur.[[cite:cb21-cadw-stq]] Fe’i codwyd o’r garreg lias lwyd leol, gyda thrimins o garreg Sutton felynllwyd.[[cite:cb21-cadw-stq]] Bwa Gothig yw’r porth canol, gyda hollt i’r porthcwlis, ac mae corneli’r tyrau o boptu wedi’u torri ar osgo.[[cite:cb21-cadw-stq]] Ar lefel y llawr mae saethdyllau ar ffurf croes; cymerwyd y rhan fwyaf o gerrig nadd y ffenestri a’r saethdyllau uchaf ymaith.[[cite:cb21-cadw-stq]] Mae bwa llai yn agor yng nghefn y porthdy, i’r cwrt.[[cite:cb21-cadw-stq]]",
        "Mae’r llenfur yn amgáu cwrt pedair ochr anwastad tua 52 metr wrth 50.[[cite:cb21-cadw-stq]] Mae sylfeini tyrau yn ei gorneli gogleddol a deheuol, a thyred i’r gogledd-orllewin, ac mae darn uchel o’r mur yn dal i sefyll ar yr ochr ogleddol.[[cite:cb21-cadw-stq,cb21-cadw-stq-sam]] Yn y canol, ar dwmpath, mae cragen adeilad â muriau trwchus, hen orthwr teulu St Quintin yn ôl pob tebyg.[[cite:cb21-cadw-stq-sam]] Felly mae’r ddau gastell yn sefyll y naill y tu mewn i’r llall o hyd: y tŵr Normanaidd yn y canol, a’r cwrt o’r bedwaredd ganrif ar ddeg wedi’i godi o’i amgylch.",
        "## Gweddw Despenser a Guy de Brien",
        "Wedi Bannockburn rhannwyd tiroedd Clare rhwng tair chwaer Gilbert; yr hynaf, Eleanor, oedd gwraig Hugh le Despenser yr ieuaf.[[cite:cb21-coxe-newport]] Cafodd Lewis fod castell a maenor Llanfleiddan yn rhan, yn ddiweddarach, o waddol un o weddwon teulu Despenser pan briododd Guy de Brien.[[cite:cb21-lewis-llanblethian]] Roedd wedi troi’n un o dai niferus teulu mawr a oedd yn byw yn rhywle arall.",
        "## Glyndŵr yn y Fro",
        "Yn rhyfel Owain Glyndŵr ymgasglodd pobl y Fro ato. Mae llawysgrifau Iolo Morganwg yn cofnodi i Owain, yn ei ddyddiau ym Morgannwg, ennill castell Caerdydd a llawer mwy, a’i fod hefyd wedi tynnu i lawr gestyll Pen-llin, Llandochau, Trefflemin, Dwnrhefn, Tal-y-fan, Llanfleiddan, Llanquian, Malefant a Phen-marc; ‘ymgasglodd llawer o wŷr y wlad ato yn unfryd’.[[cite:ddf-iolo-glyndwr]] Roedd Tal-y-fan, hen gastell Siward, a Llanquian, tŵr crwn a godwyd gan deulu de Winton, yn gymdogion i Lanfleiddan.[[cite:cb21-clark-mma-stq]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> person-iolo-morganwg.html | Iolo Morganwg",
        "## Carchar a Maer",
        "O’r bymthegfed ganrif ymlaen defnyddiwyd y castell yn garchar.[[cite:cb21-cadw-stq]] Parhaodd ei gysylltiad â’r dref islaw yn llawer hwy. Bwrdeistref y prif arglwydd oedd y Bont-faen, wedi’i chau â mur a’i chryfhau’n gadarn.[[cite:cb21-clark-mma-stq]] Mae ei phorth deheuol a rhan o’i mur yn sefyll o hyd, ac mae siarter o drydedd flwyddyn Harri VII yn sôn am dŵr a mur gogleddol a safai bryd hynny.[[cite:cb21-clark-lom-llanb]] Roedd Porth y Gogledd allan o ddefnydd erbyn 1622, tynnwyd Porth y Gorllewin i lawr yn 1754, ac roedd Porth y Dwyrain wedi mynd erbyn 1770.[[cite:t3c-cow-appraisal]] Cyfarfyddai llysoedd Cantref y Bont-faen yn ei Neuadd y Dref, ysgrifennwyd cyfreithiau’r dref yn 1610, ac o 1685 hyd 1919 llywodraethid ei hysgol ramadeg gan Goleg Iesu, Rhydychen.[[cite:t3c-cow-appraisal]] Erbyn diwedd y drydedd ganrif ar ddeg hi oedd yr ail ymhlith bwrdeistrefi Morgannwg, ar ôl Caerdydd yn unig, a cheir cofnod o fwrdeisiaid Cymreig yno erbyn 1315.[[cite:t3c-cow-appraisal]] Credai Lewis i’r dref ddechrau yn atodiad i gastell ac arglwyddiaeth St Quintin.[[cite:cb21-lewis-cowbridge]]",
        "Yn nyddiau Lewis pennaeth cyngor y dref oedd ‘cwnstabl castell St. Quentin’ o hyd, ‘a elwir yn gyffredin yn faer’, a ddewisid gan deulu Stuart, Ardalyddion Bute.[[cite:cb21-lewis-cowbridge]] Felly am ganrifoedd wedi i’r milwr olaf ei adael, roedd y castell ar y bryn yn dal i roi eu maer i bobl y Bont-faen.",
        "-> town-cowbridge.html | Y Bont-faen",
        "## Rhoddion Llanfleiddan i Gymru",
        "Rhoddodd y plwyf bach dan y castell fwy na cherrig i Gymru. Gŵr o Lanfleiddan oedd tad Syr Leoline Jenkins, y cyfreithiwr mawr a chymwynaswr Coleg Iesu, Rhydychen; aeth Leoline i’r ysgol yn y Bont-faen.[[cite:d4a-jenkins-dwb]] Cafodd Lewis i Leoline roi cloch werth saith deg punt i Lanfleiddan i gwblhau ei chylch clychau.[[cite:cb21-lewis-llanblethian]] A’r Parch. Thomas Wilkins o Lanfleiddan a roddodd Lyfr Coch Hergest, un o’r mwyaf o holl lawysgrifau’r Gymraeg, i Goleg Iesu.[[cite:bk3b-evans-red]]",
        "-> person-leoline-jenkins.html | Syr Leoline Jenkins",
        "## Castell St Quintin Heddiw",
        "Pan welodd Lewis y castell safai ‘ar gopa bryn y mae’r afon yn llifo o amgylch ei droed’, a’i brif nodwedd ‘porth dan eiddew’.[[cite:cb21-lewis-llanblethian]] Mae’r eiddew wedi mynd, ac mae’r adfail bellach yn heneb gofrestredig, a gedwir am ei phwysigrwydd cenedlaethol.[[cite:cb21-cadw-stq-sam]] Gallwch gerdded i fyny o’r Bont-faen, mynd dan fwa Gilbert de Clare, a sefyll ar hen dwmpath y gorthwr yng nghanol y cwrt, lle edrychai tŵr Herbert de St Quintin dros y Fro naw can mlynedd yn ôl.[[cite:cb21-cadw-stq,cb21-lloyd-stq]]",
        "## Rhagor i’w Ddarllen",
        "-> place-cardiff-castle.html | Castell Caerdydd, pen yr arglwyddiaeth",
        "-> place-ogmore-castle.html | Castell Ogwr, cartref William o Lundain",
        "-> place-old-beaupre-castle.html | Hen Gastell y Bewpyr, gerllaw yn y Fro",
    ])

# =====================================================================
LONG["weobley-castle"] = dict(
    en=[
        "Weobley Castle sits on the edge of a steep green scarp on the north coast of Gower, looking out over the salt marshes of Llanrhidian and the wide sands of the Loughor estuary.[[cite:cb21-cadw-weobley,cb21-cadw-weobley-visit]] It is not a great fortress but a fortified manor house, built round a square court by a family of knights in the fourteenth century, and its northern rooms still stand almost to their full height.[[cite:cb21-cadw-weobley]] Cadw calls it an exceptionally well preserved house of a medieval lord, ‘of predominantly domestic rather than military character’, and it was later the property of one of the great Welshmen of the age, Sir Rhys ap Thomas.[[cite:cb21-cadw-weobley]]",
        "|| Stands | On a scarp above Llanrhidian Marsh and the Loughor estuary, Gower[[cite:cb21-cadw-weobley]]",
        "|| Built | In stages from about 1304 to 1327, by David de la Bere[[cite:cb21-cadw-weobley]]",
        "|| Later owner | Sir Rhys ap Thomas, who added the porch and chapel range[[cite:cb21-cadw-weobley]]",
        "|| Old names | Webbeley, Webley, Wybley[[cite:cb21-cartae-1397,cb21-cartae-1410,cb21-cartae-1558]]",
        "|| Protected | Grade I, scheduled monument GM010, in State care since 1911[[cite:cb21-cadw-weobley,cb21-cadw-weobley-sam]]",
        "## A Lordship by the Sea",
        "Gower was a lordship of its own, held by the de Braose family and their heirs, with Swansea as its head. Clark named the castles of the peninsula: Swansea, the chief seat, with Oystermouth and Loughor below it, and within Gower Penrice, Oxwich, Pennard, Weobley and Llanrhidian.[[cite:cb05-clark-mma-pennard]] He noticed too that twelve of the sixteen churches of Gower have towers that were plainly built to be defended.[[cite:cb05-clark-mma-pennard]] It was a land where every lord's house had to be ready for trouble from the sea.",
        "Weobley stands in the parish of Llanrhidian, whose church is dedicated to St Illtud.[[cite:cb21-lewis-llanrhidian]] The country round it is full of older marks of the Cymry. On the hill above the village is the earthwork called Cil Ifor, which Lewis was told was raised about 1110 by Ifor ap Cadifor, and on the ridge of Cefn Bryn stands the great chambered tomb called Arthur's Stone, Maen Ceti, its capstone fourteen feet long.[[cite:cb21-lewis-llanrhidian]]",
        "-> place-maenceti.html | Maen Ceti, Arthur's Stone on Cefn Bryn",
        "## The de la Beres",
        "The family who built Weobley came from the West Country. A ‘Robertus filius Ber’ witnessed the foundation charter of Neath Abbey about 1129, signing first among the witnesses, which suggests he was a man of some weight.[[cite:cb21-cartae-delabere]] In Gower the de la Beres held land at Knelston and at Weobley from the de Braose lords, ‘and at the latter place had a considerable Castle’.[[cite:cb21-cartae-delabere]] Cadw describes them as stewards to the lords of Gower: the men who ran the lordship for its absent masters.[[cite:cb21-cadw-weobley-visit]]",
        "The pedigree in Clark's charters shows a Sir David de la Bere of Weobley about 1300.[[cite:cb21-cartae-delabere]] It is to him that the two earliest phases of building are given, between about 1304 and 1327.[[cite:cb21-cadw-weobley,cb21-cadw-weobley-sam]]",
        "## Building the House",
        "David de la Bere began with the hall, the east side of the curtain wall and two towers on the south.[[cite:cb21-cadw-weobley]] Under the hall was a kitchen, and from its north-east corner a stair turret climbed to a lookout high above the marsh.[[cite:cb21-cadw-weobley]] To the east were rooms with large fireplaces on both floors, and to the west a solar, the lord's private chamber, set over store rooms, with an entrance gatehouse beside it.[[cite:cb21-cadw-weobley]]",
        "Then the plan changed. The heavy alterations on the west side are taken to be a second early phase, and they seem to show a decision to make the house less ambitious than first intended.[[cite:cb21-cadw-weobley]] Even so, Weobley was built for comfort and for show. The grand hall, the guest chambers with their own indoor latrines and the lord's solar all speak of real splendour.[[cite:cb21-cadw-weobley-visit]] Yet the watchtower, the battlemented wall-tops and a south-west tower raised to battlement height show that these were still dangerous times, and that luxury and defence had to go hand in hand.[[cite:cb21-cadw-weobley-visit]]",
        "One small find tells how it was built. To the east of the castle is a round, freestanding limekiln, an early one, and the first masonry of the castle lies over it. It must have burned the lime for the mortar of the walls, and then been buried by them.[[cite:cb21-cadw-weobley]]",
        "## Knights of Gower",
        "Through the fourteenth century the de la Beres were among the leading knights of the lordship. Sir John de la Bere married Agnes, one of the co-heiresses of the last Turberville lord of Coity, and a Richard de la Bere was later sheriff.[[cite:cb21-cartae-delabere]] When the jurors of Gower met at Swansea before the steward, John St John, they declared that Sir John de la Bere had held ‘the castle of Webbeley’ of the lord by knight service, that it was worth ten marks a year, and that his son and heir John was fifteen years old.[[cite:cb21-cartae-1397]] At the same sitting they spoke of a Welsh knight, Rhys ap Gruffudd, who had held the manors of Penrice and Port Eynon.[[cite:cb21-cartae-1397]]",
        "The same record shows how a great lord could reach down into a small house. Since Sir John's death, the jurors said, Thomas, Earl of Warwick, had been taking the profits of the castle, and by what right they did not know.[[cite:cb21-cartae-1397]]",
        "-> place-penrice-castle.html | Penrice Castle",
        "## The Rising of Owain Glyndŵr",
        "A century after it was built, Weobley was caught up in the war of Owain Glyndŵr, and that was when it suffered its worst damage.[[cite:cb21-cadw-weobley-visit]] It is known from the dry words of a lawyer's record. On 2 May 1410 a jury at Hereford inquired into the lands of John de la Bere.[[cite:cb21-cartae-1410]] They called his house ‘manerium batellatum vocatum Webley’, a crenellated manor called Weobley, held of the castle and lordship of Swansea.[[cite:cb21-cartae-1410]]",
        "The site of the manor, they said, was worth nothing at all a year, ‘because its houses and buildings have been destroyed by divers attacks of the Welsh rebels’.[[cite:cb21-cartae-1410]] Owain's men had come again and again to this far corner of Gower. The jurors added that John had died on 24 September in the fourth year of Henry IV, that his son Thomas was nine, and that Sir John St John had held the manor ever since.[[cite:cb21-cartae-1410]] The main line of the de la Beres soon came to an end, and their lands passed through two sisters to the St Johns of Fonmon and the Bassetts.[[cite:cb21-cartae-delabere]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "## Sir Rhys ap Thomas",
        "At the end of the fifteenth century Weobley came to the most powerful man in south Wales. Rhys ap Thomas of Dinefwr had joined Henry Tudor near Welshpool in 1485 with the men of the Tywi valley, and he was knighted on the field of Bosworth on 22 August.[[cite:tu-rhys-dwb]] Cadw tells how he placed an army of two thousand men at Henry's service.[[cite:cb21-cadw-weobley-visit]] He was made constable and steward of Brecknock, chamberlain of Carmarthen and Cardigan, and in 1505 a Knight of the Garter, which he celebrated with a great tournament at Carew.[[cite:tu-rhys-dwb]] He fought for the Tudor crown again and again: at Stoke in 1487, in the expedition against Boulogne in 1492, and at Blackheath in 1497.[[cite:f22a-dwb-rhys]]",
        "Carew was his chief seat, but he did not neglect Weobley.[[cite:cb21-cadw-weobley-visit]] He gave the Great Hall a two-storey porch, so that guests came in from the court by a grander door, as his rank demanded.[[cite:cb21-cadw-weobley,cb21-cadw-weobley-visit]] The middle part of the south range is also his work, and it seems to have held a chapel on the first floor; a carved piscina, the stone basin used at Mass, was dug up there.[[cite:cb21-cadw-weobley]] This is the third phase of building at Weobley.[[cite:cb21-cadw-weobley-sam]]",
        "-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas",
        "-> event-victory-at-bosworth.html | Victory at Bosworth",
        "-> place-carew-castle.html | Carew Castle, Sir Rhys's chief seat",
        "## The Fall of the House of Dinefwr",
        "Sir Rhys died in 1525 and was buried at the Greyfriars in Carmarthen; his tomb was later moved to St Peter's church there and restored in 1865.[[cite:tu-rhys-dwb]] His lands went to his grandson, Rhys ap Gruffudd, who was proud enough of his blood to call himself Rice ap Griffith Fitz Urien, as a direct descendant of Urien Rheged.[[cite:cb16-laws-rhys]] He fell foul of Henry VIII, and in 1531 his lands were forfeit to the Crown.[[cite:cb16-cadw-lb-narberth,cb21-cadw-weobley-visit]] Weobley went to the king, and then to Sir William Herbert, Earl of Pembroke.[[cite:cb21-cadw-weobley]]",
        "The family tried to win it back. On 12 July 1558 a schedule was drawn up to sell the manors of Rhossili, Llandimore and Llanrhidian, and the manor of Weobley, once ‘parcel of the possessions of Rhys Griffith, attainted’, to his son Rice Griffith.[[cite:cb21-cartae-1558]] The sale was never carried out. On 6 November 1559 the manors were sold instead to Anthony Mansel, by the Queen's warrant.[[cite:cb21-cartae-1558]]",
        "## Mansels, Talbots and a Farm",
        "So Weobley became part of the great Mansel estate in Gower. Lewis recorded that it came to the hands of Lord Mansel, whose youngest daughter took it to the Talbots.[[cite:cb21-lewis-llanrhidian]] No lord lived there now. Part of the old house was turned into a farmhouse.[[cite:cb21-lewis-llanrhidian]] Lewis still thought it ‘next to Oystermouth Castle … the most interesting Norman structure in Gower’, standing on a rise that commanded the estuary and the country around.[[cite:cb21-lewis-llanrhidian]]",
        "-> place-oxwich-castle.html | Oxwich Castle, the house of the Mansels",
        "## The House Today",
        "The castle fell into decay, and since 1911 it has been in the care of the State.[[cite:cb21-cadw-weobley]] The buildings are of local limestone, roughly coursed, with dressings of better stone.[[cite:cb21-cadw-weobley]] The north side, perched on the edge of the scarp, stands nearly to its full height except for the roofs, ‘a most impressive mass’; the south side survives only at ground level, though the whole plan can be traced.[[cite:cb21-cadw-weobley]]",
        "You come in through the west gatehouse, two storeys high, with large arched doors to the outside and to the court.[[cite:cb21-cadw-weobley]] The hall door at its south-east corner still has the hole for the wooden bar that barred it.[[cite:cb21-cadw-weobley]] The east window of the hall has stone mullions and a transom, with five-lobed heads to its top lights and rebates for shutters.[[cite:cb21-cadw-weobley]] In the kitchen below, part of the floor is cobbled, with hollows for drains, and there are fireplaces in two walls; this room may at first have been the hall itself.[[cite:cb21-cadw-weobley]] The solar has been given a new roof and now holds an exhibition on the castle and the other old monuments of Gower.[[cite:cb21-cadw-weobley]]",
        "The view is the thing most people remember. It must be much as the de la Beres saw it seven hundred years ago: the marshes and mudflats, the wild Loughor estuary, and Carmarthenshire beyond.[[cite:cb21-cadw-weobley-visit]] Across the water lies Llanelli, and from the lookout at the top of the stair turret the whole estuary is spread out below.[[cite:cb21-lewis-llanrhidian,cb21-cadw-weobley]]",
        "## More to Read",
        "-> place-pennard-castle.html | Pennard Castle",
        "-> place-oystermouth-castle.html | Oystermouth Castle",
        "-> place-loughor-castle.html | Loughor Castle",
        "-> town-swansea.html | Swansea, the head of the lordship of Gower",
    ],
    cy=[
        "Saif Castell Weble ar ymyl sgarp werdd serth ar arfordir gogleddol Gŵyr, yn edrych allan dros forfeydd heli Llanrhidian a thywod llydan aber Llwchwr.[[cite:cb21-cadw-weobley,cb21-cadw-weobley-visit]] Nid caer fawr mohono ond maenordy caerog, a godwyd o amgylch cwrt sgwâr gan deulu o farchogion yn y bedwaredd ganrif ar ddeg, ac mae ei ystafelloedd gogleddol yn dal i sefyll bron i’w llawn uchder.[[cite:cb21-cadw-weobley]] Mae Cadw yn ei alw’n dŷ arglwydd canoloesol wedi’i gadw’n eithriadol o dda, ‘o gymeriad domestig yn hytrach na milwrol yn bennaf’, a bu’n eiddo’n ddiweddarach i un o Gymry mawr yr oes, Syr Rhys ap Thomas.[[cite:cb21-cadw-weobley]]",
        "|| Lleoliad | Ar sgarp uwchben Morfa Llanrhidian ac aber Llwchwr, Gŵyr[[cite:cb21-cadw-weobley]]",
        "|| Codwyd | Fesul cam o tua 1304 hyd 1327, gan David de la Bere[[cite:cb21-cadw-weobley]]",
        "|| Perchennog diweddarach | Syr Rhys ap Thomas, a ychwanegodd y porth a’r rhes â’r capel[[cite:cb21-cadw-weobley]]",
        "|| Hen enwau | Webbeley, Webley, Wybley[[cite:cb21-cartae-1397,cb21-cartae-1410,cb21-cartae-1558]]",
        "|| Gwarchodaeth | Gradd I, heneb gofrestredig GM010, yng ngofal y wladwriaeth er 1911[[cite:cb21-cadw-weobley,cb21-cadw-weobley-sam]]",
        "## Arglwyddiaeth ar Lan y Môr",
        "Arglwyddiaeth ar ei phen ei hun oedd Gŵyr, yn nwylo teulu de Braose a’u hetifeddion, ac Abertawe yn ben arni. Enwodd Clark gestyll y penrhyn: Abertawe, y prif gartref, gydag Ystumllwynarth a Chasllwchwr islaw iddo, ac o fewn Gŵyr Pen-rhys, Oxwich, Pennard, Weble a Llanrhidian.[[cite:cb05-clark-mma-pennard]] Sylwodd hefyd fod gan ddeuddeg o un ar bymtheg eglwys Gŵyr dyrau a godwyd yn amlwg i’w hamddiffyn.[[cite:cb05-clark-mma-pennard]] Gwlad oedd hon lle roedd rhaid i dŷ pob arglwydd fod yn barod am helynt o’r môr.",
        "Saif Weble ym mhlwyf Llanrhidian, y mae ei eglwys wedi’i chysegru i Sant Illtud.[[cite:cb21-lewis-llanrhidian]] Mae’r wlad o’i amgylch yn llawn olion hŷn y Cymry. Ar y bryn uwchben y pentref mae’r gwrthglawdd a elwir Cil Ifor, a godwyd, fel y clywodd Lewis, tua 1110 gan Ifor ap Cadifor, ac ar gefnen Cefn Bryn saif y siambr gladdu fawr a elwir Maen Ceti, a’i maen capan yn bedair troedfedd ar ddeg o hyd.[[cite:cb21-lewis-llanrhidian]]",
        "-> place-maenceti.html | Maen Ceti ar Gefn Bryn",
        "## Teulu de la Bere",
        "O Orllewin Lloegr y daeth y teulu a gododd Weble. Tystiodd ‘Robertus filius Ber’ i siarter sefydlu Abaty Nedd tua 1129, gan lofnodi’n gyntaf o’r tystion, sy’n awgrymu ei fod yn ŵr o gryn bwys.[[cite:cb21-cartae-delabere]] Yng Ngŵyr daliai teulu de la Bere dir yn Knelston ac yn Weble gan arglwyddi de Braose, ‘ac yn y lle olaf roedd ganddynt Gastell sylweddol’.[[cite:cb21-cartae-delabere]] Mae Cadw yn eu disgrifio fel stiwardiaid arglwyddi Gŵyr: y gwŷr a redai’r arglwyddiaeth dros ei meistri absennol.[[cite:cb21-cadw-weobley-visit]]",
        "Mae’r ach yn siarteri Clark yn dangos Syr David de la Bere o Weble tua 1300.[[cite:cb21-cartae-delabere]] Iddo ef y rhoddir y ddau gyfnod adeiladu cynharaf, rhwng tua 1304 a 1327.[[cite:cb21-cadw-weobley,cb21-cadw-weobley-sam]]",
        "## Codi’r Tŷ",
        "Dechreuodd David de la Bere gyda’r neuadd, ochr ddwyreiniol y llenfur a dau dŵr yn y de.[[cite:cb21-cadw-weobley]] O dan y neuadd roedd cegin, ac o’i chornel ogledd-ddwyreiniol dringai tyred grisiau at wylfa uchel uwchben y morfa.[[cite:cb21-cadw-weobley]] I’r dwyrain roedd ystafelloedd â llefydd tân mawr ar y ddau lawr, ac i’r gorllewin solar, ystafell breifat yr arglwydd, uwchben storfeydd, gyda phorthdy wrth ei hymyl.[[cite:cb21-cadw-weobley]]",
        "Yna newidiodd y cynllun. Ystyrir y newidiadau mawr ar yr ochr orllewinol yn ail gyfnod cynnar, ac ymddengys eu bod yn dangos penderfyniad i wneud y tŷ’n llai uchelgeisiol na’r bwriad cyntaf.[[cite:cb21-cadw-weobley]] Er hynny, codwyd Weble er cysur ac er mwyn dangos. Mae’r neuadd fawr, y siambrau gwesteion â’u tai bach dan do eu hunain a solar yr arglwydd i gyd yn sôn am ysblander go iawn.[[cite:cb21-cadw-weobley-visit]] Ac eto mae’r wylfa, y bylchfuriau ar ben y muriau a thŵr de-orllewinol a godwyd hyd uchder y bylchfuriau yn dangos bod yr amseroedd yn beryglus o hyd, a bod rhaid i foethusrwydd ac amddiffyn fynd law yn llaw.[[cite:cb21-cadw-weobley-visit]]",
        "Mae un darganfyddiad bach yn dangos sut y codwyd ef. I’r dwyrain o’r castell mae odyn galch gron, ar ei phen ei hun, un gynnar, ac mae gwaith maen cyntaf y castell yn gorwedd drosti. Rhaid mai hi a losgodd y calch i forter y muriau, cyn i’r muriau ei chladdu.[[cite:cb21-cadw-weobley]]",
        "## Marchogion Gŵyr",
        "Trwy’r bedwaredd ganrif ar ddeg roedd teulu de la Bere ymhlith prif farchogion yr arglwyddiaeth. Priododd Syr John de la Bere Agnes, un o gyd-aeresau arglwydd olaf teulu Turberville yng Nghoety, a bu Richard de la Bere yn siryf yn ddiweddarach.[[cite:cb21-cartae-delabere]] Pan gyfarfu rheithwyr Gŵyr yn Abertawe gerbron y stiward, John St John, datganasant fod Syr John de la Bere wedi dal ‘castell Webbeley’ gan yr arglwydd trwy wasanaeth marchog, ei fod yn werth deg marc y flwyddyn, a bod ei fab a’i etifedd John yn bymtheg oed.[[cite:cb21-cartae-1397]] Yn yr un eisteddiad soniasant am farchog Cymreig, Rhys ap Gruffudd, a fu’n dal maenorau Pen-rhys a Phorth Einon.[[cite:cb21-cartae-1397]]",
        "Mae’r un cofnod yn dangos sut y gallai arglwydd mawr estyn i lawr i dŷ bach. Ers marw Syr John, meddai’r rheithwyr, bu Thomas, Iarll Warwick, yn cymryd elw’r castell, ac ar ba hawl ni wyddent.[[cite:cb21-cartae-1397]]",
        "-> place-penrice-castle.html | Castell Pen-rhys",
        "## Gwrthryfel Owain Glyndŵr",
        "Ganrif wedi ei godi, daliwyd Weble yn rhyfel Owain Glyndŵr, a dyna pryd y cafodd ei ddifrod gwaethaf.[[cite:cb21-cadw-weobley-visit]] Gwyddys hynny o eiriau sych cofnod cyfreithiwr. Ar 2 Mai 1410 holodd rheithgor yn Henffordd am diroedd John de la Bere.[[cite:cb21-cartae-1410]] Galwasant ei dŷ yn ‘manerium batellatum vocatum Webley’, maenor fylchfuriog o’r enw Weble, a ddelid gan gastell ac arglwyddiaeth Abertawe.[[cite:cb21-cartae-1410]]",
        "Nid oedd safle’r faenor, meddent, yn werth dim o gwbl y flwyddyn, ‘am fod ei dai a’i adeiladau wedi’u dinistrio gan sawl ymosodiad gan y gwrthryfelwyr Cymreig’.[[cite:cb21-cartae-1410]] Roedd gwŷr Owain wedi dod dro ar ôl tro i’r gornel bell hon o Ŵyr. Ychwanegodd y rheithwyr fod John wedi marw ar 24 Medi ym mhedwaredd flwyddyn Harri IV, fod ei fab Thomas yn naw oed, a bod Syr John St John wedi dal y faenor byth oddi ar hynny.[[cite:cb21-cartae-1410]] Daeth prif linach teulu de la Bere i ben yn fuan, ac aeth eu tiroedd trwy ddwy chwaer i deulu St John o Ffwl-y-mwn a theulu Bassett.[[cite:cb21-cartae-delabere]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "## Syr Rhys ap Thomas",
        "Ar ddiwedd y bymthegfed ganrif daeth Weble i’r gŵr grymusaf yn ne Cymru. Roedd Rhys ap Thomas o Ddinefwr wedi ymuno â Harri Tudur ger y Trallwng yn 1485 gyda gwŷr dyffryn Tywi, ac fe’i hurddwyd yn farchog ar faes Bosworth ar 22 Awst.[[cite:tu-rhys-dwb]] Mae Cadw yn adrodd iddo roi byddin o ddwy fil o wŷr at wasanaeth Harri.[[cite:cb21-cadw-weobley-visit]] Fe’i gwnaed yn gwnstabl a stiward Brycheiniog, yn siambrlen Caerfyrddin ac Aberteifi, ac yn 1505 yn Farchog y Gardas, a dathlodd hynny â thwrnamaint mawr yng Nghaeriw.[[cite:tu-rhys-dwb]] Ymladdodd dros goron y Tuduriaid dro ar ôl tro: yn Stoke yn 1487, yn y fintai yn erbyn Boulogne yn 1492, ac yn Blackheath yn 1497.[[cite:f22a-dwb-rhys]]",
        "Caeriw oedd ei brif gartref, ond nid esgeulusodd Weble.[[cite:cb21-cadw-weobley-visit]] Rhoddodd borth deulawr i’r Neuadd Fawr, fel y deuai gwesteion i mewn o’r cwrt trwy ddrws mwy urddasol, fel y gweddai i’w safle.[[cite:cb21-cadw-weobley,cb21-cadw-weobley-visit]] Ei waith ef hefyd yw rhan ganol y rhes ddeheuol, ac mae’n ymddangos bod capel ynddi ar y llawr cyntaf; cloddiwyd piscina gerfiedig, y basn carreg a ddefnyddid yn yr Offeren, yno.[[cite:cb21-cadw-weobley]] Dyma’r trydydd cyfnod adeiladu yn Weble.[[cite:cb21-cadw-weobley-sam]]",
        "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas",
        "-> event-victory-at-bosworth.html | Buddugoliaeth Bosworth",
        "-> place-carew-castle.html | Castell Caeriw, prif gartref Syr Rhys",
        "## Cwymp Tŷ Dinefwr",
        "Bu farw Syr Rhys yn 1525 a’i gladdu yn y Brodyr Llwydion yng Nghaerfyrddin; symudwyd ei feddrod wedyn i eglwys San Pedr yno a’i adfer yn 1865.[[cite:tu-rhys-dwb]] Aeth ei diroedd i’w ŵyr, Rhys ap Gruffudd, a oedd mor falch o’i waed nes galw ei hun yn Rice ap Griffith Fitz Urien, yn ddisgynnydd uniongyrchol i Urien Rheged.[[cite:cb16-laws-rhys]] Syrthiodd i anfodd Harri VIII, ac yn 1531 fforffedwyd ei diroedd i’r Goron.[[cite:cb16-cadw-lb-narberth,cb21-cadw-weobley-visit]] Aeth Weble i’r brenin, ac yna i Syr William Herbert, Iarll Penfro.[[cite:cb21-cadw-weobley]]",
        "Ceisiodd y teulu ei ennill yn ôl. Ar 12 Gorffennaf 1558 lluniwyd rhestr i werthu maenorau Rhosili, Landimôr a Llanrhidian, a maenor Weble, a fu unwaith ‘yn rhan o eiddo Rhys Griffith, a gondemniwyd’, i’w fab Rice Griffith.[[cite:cb21-cartae-1558]] Ni chwblhawyd y gwerthu. Ar 6 Tachwedd 1559 gwerthwyd y maenorau yn hytrach i Anthony Mansel, trwy warant y Frenhines.[[cite:cb21-cartae-1558]]",
        "## Teulu Mansel, Teulu Talbot a Fferm",
        "Felly daeth Weble yn rhan o ystad fawr teulu Mansel yng Ngŵyr. Cofnododd Lewis iddo ddod i ddwylo’r Arglwydd Mansel, a’i ferch ieuengaf a’i dug i deulu Talbot.[[cite:cb21-lewis-llanrhidian]] Nid oedd arglwydd yn byw yno mwy. Troswyd rhan o’r hen dŷ’n ffermdy.[[cite:cb21-lewis-llanrhidian]] Credai Lewis o hyd mai hwn, ‘ar ôl Castell Ystumllwynarth … yw’r adeilad Normanaidd mwyaf diddorol yng Ngŵyr’, yn sefyll ar godiad tir a reolai’r aber a’r wlad o amgylch.[[cite:cb21-lewis-llanrhidian]]",
        "-> place-oxwich-castle.html | Castell Oxwich, tŷ teulu Mansel",
        "## Y Tŷ Heddiw",
        "Dadfeiliodd y castell, ac er 1911 bu yng ngofal y wladwriaeth.[[cite:cb21-cadw-weobley]] Mae’r adeiladau o galchfaen lleol mewn cyrsiau bras, gyda thrimins o garreg well.[[cite:cb21-cadw-weobley]] Mae’r ochr ogleddol, ar ymyl y sgarp, yn sefyll bron i’w llawn uchder ac eithrio’r toeau, ‘clamp trawiadol iawn’; dim ond ar lefel y llawr y mae’r ochr ddeheuol yn goroesi, er y gellir olrhain y cynllun cyfan.[[cite:cb21-cadw-weobley]]",
        "Deuwch i mewn trwy’r porthdy gorllewinol, deulawr, gyda drysau bwaog mawr i’r tu allan ac i’r cwrt.[[cite:cb21-cadw-weobley]] Mae drws y neuadd yn ei gornel dde-ddwyreiniol yn dal i gadw’r twll i’r bar pren a’i caeai.[[cite:cb21-cadw-weobley]] Mae gan ffenestr ddwyreiniol y neuadd fyliynau a thrawslath o garreg, gyda phennau pumdalen i’w goleuadau uchaf ac adwyon i gaeadau.[[cite:cb21-cadw-weobley]] Yn y gegin islaw mae rhan o’r llawr o gerrig crynion, gyda phantiau i ddraeniau, ac mae llefydd tân mewn dau fur; efallai mai’r ystafell hon oedd y neuadd ei hun i ddechrau.[[cite:cb21-cadw-weobley]] Mae to newydd ar y solar, ac ynddi bellach mae arddangosfa am y castell a henebion eraill Gŵyr.[[cite:cb21-cadw-weobley]]",
        "Yr olygfa yw’r peth y mae’r rhan fwyaf o bobl yn ei gofio. Rhaid ei bod yn debyg iawn i’r hyn a welai teulu de la Bere saith can mlynedd yn ôl: y morfeydd a’r traethellau llaid, aber gwyllt Llwchwr, a sir Gaerfyrddin y tu hwnt.[[cite:cb21-cadw-weobley-visit]] Dros y dŵr mae Llanelli, ac o’r wylfa ar ben y tyred grisiau mae’r aber cyfan yn ymestyn islaw.[[cite:cb21-lewis-llanrhidian,cb21-cadw-weobley]]",
        "## Rhagor i’w Ddarllen",
        "-> place-pennard-castle.html | Castell Pennard",
        "-> place-oystermouth-castle.html | Castell Ystumllwynarth",
        "-> place-loughor-castle.html | Castell Casllwchwr",
        "-> town-swansea.html | Abertawe, pen arglwyddiaeth Gŵyr",
    ])

# =====================================================================
LONG["penhow-castle"] = dict(
    en=[
        "Penhow Castle stands high on a wooded hilltop above the old road from Newport to Chepstow, with the little parish church at its gate.[[cite:cb21-cadw-penhow,cb21-coxe-penhow]] It is a small castle, a square stone keep with a hall and a courtyard round it, but it has had a long and lucky life. It began in the lands of a Welsh king, it was the cradle of the family that became the Seymours, it came through the Civil War unharmed, and it has been lovingly restored in our own time.[[cite:cb21-cadw-penhow,cb21-clark-penhow]]",
        "|| Stands | On a hilltop above the Newport to Chepstow road, beside Penhow church[[cite:cb21-cadw-penhow]]",
        "|| Built | A keep of the later twelfth or early thirteenth century, with later halls[[cite:cb21-cadw-penhow]]",
        "|| Founders | The St Maur family, later called Seymour[[cite:cb21-cadw-penhow,cb21-coxe-penhow]]",
        "|| Kind | A moated and fortified stone manor house round a courtyard[[cite:cb21-cadw-penhow]]",
        "|| Listed | Grade II*[[cite:cb21-cadw-penhow]]",
        "## A Pass Above the Roman Road",
        "West of Caerwent the road to Newport follows the line of the Roman road, the Julia Strata, along a valley between ridges of wooded hills. Near Penhow the ridges close in and make a narrow pass, ‘once commanded by the castle’, as William Coxe wrote in 1801.[[cite:cb21-coxe-penhow]] Coxe made the village inn, the Rock and Fountain, his base for riding out to the castles round about.[[cite:cb21-coxe-penhow]] He found the place ‘wild and romantic’: the castle rose on a hill in a quiet valley thickly clothed with forest, and from some points hardly a single house could be seen.[[cite:cb21-coxe-penhow]] Lewis, fifty years later, still called the site ‘exceedingly picturesque’.[[cite:cb21-lewis-penhow]]",
        "The parish was mostly woodland. Of its sixteen hundred acres, six hundred were still wood in Lewis's time.[[cite:cb21-lewis-penhow]] Penhow lay on the edge of Wentwood, the great forest of Gwent. An old writer, quoted by Coxe, counted six castles round the forest or chase of Wentwood: Dinham, Penhow, Pencoed, Llanfaches, Llanfair and Castroggy, the homes of the chief tenants of the forest.[[cite:cb21-coxe-penhow]] Clark called them the smaller castles or fortified houses of Gwent, each the centre of a private estate.[[cite:cb21-clark-penhow]]",
        "-> place-caerwent.html | Caerwent, the Roman town of Venta Silurum",
        "## The Land of Caradog",
        "Before the Normans came, Penhow was part of the lands of Caradog ap Gruffudd.[[cite:cb21-cadw-penhow]] Caradog's family had its home in Gwynllŵg and Upper Gwent, and he was a bold ruler: in 1065 he swooped on the new hunting lodge that Earl Harold had built at Portskewett, and destroyed it.[[cite:k3-caradog-dwb]] His son Owain was the forefather of the Welsh lords of Caerleon, who held out on the Usk for generations after the Normans had taken the coast.[[cite:k3-caradog-dwb,cb18-lloyd-caerleon]]",
        "-> place-caerleon.html | Caerleon, seat of the Welsh lords of Caerleon",
        "## The St Maurs",
        "By 1129 a stronghold had been set up at Penhow by a Norman knight, Sir Roger de St Maur.[[cite:cb21-cadw-penhow]] His family took their name from a place called St Maur in Normandy; Camden and the early writers spell it so, and in later centuries it became Seymour.[[cite:cb21-coxe-penhow]] Coxe says the family came over at about the time of the Conquest.[[cite:cb21-coxe-penhow]]",
        "Their hold on Penhow was not always secure. Coxe found that in 1240 Sir William Seymour, with the help of Gilbert Marshal, Earl of Pembroke, won Undy and Penhow, and that the family then settled in both places.[[cite:cb21-coxe-penhow]] In 1270 Sir William was living at the castle. He had the old right of house-bote and hay-bote, to take wood from the forest for building and for fencing, which had belonged to Penhow, he said, since the Conquest.[[cite:cb21-coxe-penhow]] His son Sir Roger, one of a jury called to Chepstow, held the same right for his house at Undy.[[cite:cb21-coxe-penhow]]",
        "## The Cradle of the Seymours",
        "In the reign of Edward II the family split into two branches. The elder brother, Sir John Seymour, stayed at Penhow. The younger, Sir Roger, married Cecilia, a co-heiress of John de Beauchamp, baron of Hache, and moved to her great estates in Somerset.[[cite:cb21-coxe-penhow]] From that younger branch, Coxe wrote, came the dukes of Somerset and Northumberland.[[cite:cb21-coxe-penhow]] That is why the historian of castles G. T. Clark called Penhow ‘the cradle of the House of Seymour’.[[cite:cb21-clark-penhow]]",
        "At Penhow itself the line of Sir John ran out without a male heir. The castle passed, by purchase or marriage, to a family called Bowlays or Bowles, who bore the Seymour arms.[[cite:cb21-coxe-penhow]] The heraldry of the Bowles family can still be seen in one of the windows of the Great Hall.[[cite:cb21-cadw-penhow]] When their male line ended in turn, a daughter brought the castle and manor to her husband, Sir George Somerset of Badmondisfield in Suffolk, third son of Charles, first Earl of Worcester.[[cite:cb21-coxe-penhow]] So in the sixteenth century Penhow passed by marriage into the Somerset family.[[cite:cb21-cadw-penhow]]",
        "## The Keep",
        "The oldest part of the castle is the Keep Tower: three storeys high, with buttresses and battlements, rising above the gatehouse.[[cite:cb21-cadw-penhow]] Cadw dates it to the later twelfth or early thirteenth century, and Clark placed it among the latest of the square keeps built in Britain: small, without pilasters, and with hardly any Norman features left in it.[[cite:cb21-cadw-penhow,cb21-clark-penhow]] A curtain wall was added round it, and the whole was built as a moated, fortified stone manor house with a courtyard in the middle.[[cite:cb21-cadw-penhow]] The walls are of local sandstone rubble.[[cite:cb21-cadw-penhow]]",
        "Inside, the first floor of the keep was the garrison room, the place from which the castle was defended; later it became a private dining room.[[cite:cb21-cadw-penhow]] Narrow stairs lead up from it to the Seymour Chamber, which has been made again as a medieval bedchamber.[[cite:cb21-cadw-penhow]]",
        "## The Great Hall",
        "The house grew round the keep. There were improvements in the fourteenth century, and in the fifteenth the present hall was built.[[cite:cb21-cadw-penhow]] The hall stands on the first floor, reached by a spiral stair. It has a large fifteenth-century fireplace, and the beams of the screens passage are old ones used again.[[cite:cb21-cadw-penhow]] Below it the Lower Hall was made at the same time; before that this may have been a store with the hall above it at a lower level, and a blocked doorway in the screens passage shows where the older floor was.[[cite:cb21-cadw-penhow]]",
        "On the courtyard side the hall has windows of the fourteenth and fifteenth centuries, and on the front a three-light window with cusped heads under a Tudor hood.[[cite:cb21-cadw-penhow]] You enter the courtyard today over a modern drawbridge, past the four-centred doorway of the hall, and the old moat still rings the site.[[cite:cb21-cadw-penhow]]",
        "## Through the Civil War",
        "Unlike most of the castles of Monmouthshire, Penhow came through the Civil War.[[cite:cb21-cadw-penhow]] In 1674 it was bought by Thomas Lewis of St Pierre, near Chepstow; Coxe gives the year of the Lewis purchase as 1694.[[cite:cb21-cadw-penhow,cb21-coxe-penhow]] The change of owner may explain the next great building work.[[cite:cb21-cadw-penhow]]",
        "In the later seventeenth century the house was greatly enlarged on the north side, with especially fine rooms.[[cite:cb21-cadw-penhow]] Cadw compares them with Tredegar House. The Old Parlour has marbled decoration, panelling with bold bolection mouldings, pedimented doorcases and a deep plaster ceiling ribbed in circles; the Dining Room next door is panelled too, painted to look like burr walnut.[[cite:cb21-cadw-penhow]] Both rooms have floors of black and white marble, and a fine open staircase rises the full height of the range on twisted ‘barley-sugar’ balusters.[[cite:cb21-cadw-penhow]] Beneath the Dining Room is a brick-vaulted cellar.[[cite:cb21-cadw-penhow]]",
        "## A Farmhouse and a Georgian Front",
        "Fortune turned again in 1714, when the castle, lordship and estate were seized for a debt to the crown and sold to Edward Lloyd of Bristol.[[cite:cb21-coxe-penhow]] In the late eighteenth century the north range was partly remodelled and given a Georgian front of three storeys, with sash windows of sixteen panes.[[cite:cb21-cadw-penhow]] When Coxe came, part of the castle had been turned into a farmhouse, and the rest was a square battlemented tower and some low walls.[[cite:cb21-coxe-penhow]]",
        "The parish church of St John the Baptist stands just beside the castle.[[cite:cb21-coxe-penhow,cb21-lewis-penhow]] In the time of the antiquary Enderbie the arms of the Seymours were carved in its stone and painted in its glass, though little of them was left by 1801.[[cite:cb21-coxe-penhow]]",
        "## Later Owners",
        "In 1861 the castle was bought by the Perry-Herrick family of Leicestershire, and in 1914 by Lord Rhondda.[[cite:cb21-cadw-penhow]] He was David Alfred Thomas, the industrialist and Liberal politician of Ysgubor-wen near Aberdare, whose family had moved to Llanwern near Newport; his only child was Margaret, Lady Rhondda, the campaigner for women's rights.[[cite:pm-lrh-dwb]]",
        "-> person-lady-rhondda.html | Lady Rhondda",
        "## Penhow Today",
        "Since 1973 the castle has been owned and restored by Stephen Weeks.[[cite:cb21-cadw-penhow]] The restoration brought the medieval character of the house back, and added old features rescued from other buildings.[[cite:cb21-cadw-penhow]] The Moat Room has a two-light window with quatrefoil tracery taken from Aberpergwm House near Neath, and a sixteenth-century ceiling from a house in Devon.[[cite:cb21-cadw-penhow]] Even the stone gatepiers at the end of the drive, with their huge stone balls, came from Spring Court in Gloucestershire.[[cite:cb21-cadw-penhow]]",
        "Penhow is listed Grade II*, both as a fortified medieval manor house and for its exceptionally fine rooms of the Restoration period.[[cite:cb21-cadw-penhow]] The battlements of the keep still rise above the gabled gatehouse, as they have for some eight hundred years, and from the terraced garden on the north side there are broad views across the country below.[[cite:cb21-cadw-penhow]]",
        "## More to Read",
        "-> place-chepstow.html | Chepstow Castle",
        "-> place-newport-castle-gwent.html | Newport Castle on the Usk",
        "-> town-newport.html | The city of Newport",
    ],
    cy=[
        "Saif Castell Pen-hŵ yn uchel ar ben bryn coediog uwchben yr hen ffordd o Gasnewydd i Gas-gwent, ac eglwys fach y plwyf wrth ei borth.[[cite:cb21-cadw-penhow,cb21-coxe-penhow]] Castell bach ydyw, gorthwr carreg sgwâr gyda neuadd a chwrt o’i amgylch, ond cafodd fywyd hir a ffodus. Dechreuodd yn nhiroedd brenin Cymreig, bu’n grud i’r teulu a ddaeth yn Seymouriaid, daeth trwy’r Rhyfel Cartref yn ddianaf, ac fe’i hadferwyd yn ofalus yn ein hoes ni.[[cite:cb21-cadw-penhow,cb21-clark-penhow]]",
        "|| Lleoliad | Ar ben bryn uwchben y ffordd o Gasnewydd i Gas-gwent, ger eglwys Pen-hŵ[[cite:cb21-cadw-penhow]]",
        "|| Codwyd | Gorthwr o ddiwedd y ddeuddegfed ganrif neu ddechrau’r drydedd ar ddeg, gyda neuaddau diweddarach[[cite:cb21-cadw-penhow]]",
        "|| Sylfaenwyr | Teulu St Maur, a elwid yn Seymour wedyn[[cite:cb21-cadw-penhow,cb21-coxe-penhow]]",
        "|| Math | Maenordy carreg caerog â ffos o amgylch cwrt[[cite:cb21-cadw-penhow]]",
        "|| Rhestredig | Gradd II*[[cite:cb21-cadw-penhow]]",
        "## Bwlch uwchben y Ffordd Rufeinig",
        "I’r gorllewin o Gaer-went mae’r ffordd i Gasnewydd yn dilyn llinell y ffordd Rufeinig, y Julia Strata, ar hyd dyffryn rhwng cribau o fryniau coediog. Ger Pen-hŵ mae’r cribau’n cau ac yn gwneud bwlch cul, ‘a fu unwaith dan reolaeth y castell’, fel yr ysgrifennodd William Coxe yn 1801.[[cite:cb21-coxe-penhow]] Gwnaeth Coxe dafarn y pentref, y Rock and Fountain, yn ganolfan i farchogaeth allan at y cestyll o amgylch.[[cite:cb21-coxe-penhow]] Cafodd y lle’n ‘wyllt a rhamantus’: codai’r castell ar fryn mewn dyffryn tawel yn drwch o goed, ac o rai mannau prin y gellid gweld un tŷ.[[cite:cb21-coxe-penhow]] Hanner canrif yn ddiweddarach galwai Lewis y safle’n ‘hynod o bictiwrésg’ o hyd.[[cite:cb21-lewis-penhow]]",
        "Coed oedd y rhan fwyaf o’r plwyf. O’i un cant ar bymtheg o erwau, roedd chwe chant yn goed o hyd yn nyddiau Lewis.[[cite:cb21-lewis-penhow]] Gorweddai Pen-hŵ ar ymyl Coed Gwent, fforest fawr Gwent. Cyfrifodd hen awdur, a ddyfynnir gan Coxe, chwe chastell o amgylch fforest neu helfa Coed Gwent: Dinham, Pen-hŵ, Pencoed, Llanfaches, Llanfair a Chastroggy, cartrefi prif denantiaid y fforest.[[cite:cb21-coxe-penhow]] Galwodd Clark hwy’n gestyll llai neu’n dai caerog Gwent, pob un yn ganolbwynt ystad breifat.[[cite:cb21-clark-penhow]]",
        "-> place-caerwent.html | Caer-went, tref Rufeinig Venta Silurum",
        "## Tir Caradog",
        "Cyn i’r Normaniaid ddod, roedd Pen-hŵ yn rhan o diroedd Caradog ap Gruffudd.[[cite:cb21-cadw-penhow]] Yng Ngwynllŵg a Gwent Uwch Coed roedd cartref teulu Caradog, ac roedd yn rheolwr beiddgar: yn 1065 ymosododd ar y porthdy hela newydd a gododd yr Iarll Harold ym Mhorth Sgiwed, a’i ddinistrio.[[cite:k3-caradog-dwb]] Ei fab Owain oedd cyndad arglwyddi Cymreig Caerllion, a ddaliodd eu tir ar Wysg am genedlaethau wedi i’r Normaniaid gipio’r arfordir.[[cite:k3-caradog-dwb,cb18-lloyd-caerleon]]",
        "-> place-caerleon.html | Caerllion, cartref arglwyddi Cymreig Caerllion",
        "## Teulu St Maur",
        "Erbyn 1129 roedd marchog Normanaidd, Syr Roger de St Maur, wedi codi amddiffynfa ym Mhen-hŵ.[[cite:cb21-cadw-penhow]] Cafodd ei deulu ei enw gan le o’r enw St Maur yn Normandi; felly y sillafa Camden a’r hen awduron ef, ac yn y canrifoedd wedyn trodd yn Seymour.[[cite:cb21-coxe-penhow]] Dywed Coxe i’r teulu ddod drosodd tua adeg y Goncwest.[[cite:cb21-coxe-penhow]]",
        "Nid oedd eu gafael ar Ben-hŵ bob amser yn sicr. Cafodd Coxe fod Syr William Seymour, yn 1240, gyda chymorth Gilbert Marshal, Iarll Penfro, wedi ennill Wndi a Phen-hŵ, a bod y teulu wedyn wedi ymsefydlu yn y ddau le.[[cite:cb21-coxe-penhow]] Yn 1270 roedd Syr William yn byw yn y castell. Roedd ganddo’r hen hawl i goed tŷ a choed perth, i gymryd pren o’r fforest i adeiladu ac i godi ffensys, a berthynai i Ben-hŵ, meddai, er y Goncwest.[[cite:cb21-coxe-penhow]] Daliai ei fab Syr Roger, un o reithgor a alwyd i Gas-gwent, yr un hawl i’w dŷ yn Wndi.[[cite:cb21-coxe-penhow]]",
        "## Crud y Seymouriaid",
        "Yn nheyrnasiad Edward II rhannodd y teulu’n ddwy gangen. Arhosodd y brawd hŷn, Syr John Seymour, ym Mhen-hŵ. Priododd yr iau, Syr Roger, Cecilia, cyd-aeres John de Beauchamp, barwn Hache, a symud i’w hystadau mawr yng Ngwlad yr Haf.[[cite:cb21-coxe-penhow]] O’r gangen iau honno, ysgrifennodd Coxe, y daeth dugiaid Somerset a Northumberland.[[cite:cb21-coxe-penhow]] Dyna pam y galwodd hanesydd y cestyll G. T. Clark Ben-hŵ yn ‘grud Tŷ Seymour’.[[cite:cb21-clark-penhow]]",
        "Ym Mhen-hŵ ei hun daeth llinach Syr John i ben heb etifedd gwryw. Aeth y castell, trwy bryniant neu briodas, i deulu o’r enw Bowlays neu Bowles, a ddygai arfau Seymour.[[cite:cb21-coxe-penhow]] Gellir gweld herodraeth teulu Bowles o hyd yn un o ffenestri’r Neuadd Fawr.[[cite:cb21-cadw-penhow]] Pan ddaeth eu llinach wrywaidd hwythau i ben, dug merch y castell a’r faenor i’w gŵr, Syr George Somerset o Badmondisfield yn Suffolk, trydydd mab Charles, Iarll cyntaf Caerwrangon.[[cite:cb21-coxe-penhow]] Felly yn yr unfed ganrif ar bymtheg aeth Pen-hŵ trwy briodas i deulu Somerset.[[cite:cb21-cadw-penhow]]",
        "## Y Gorthwr",
        "Rhan hynaf y castell yw Tŵr y Gorthwr: tri llawr o uchder, â bwtresi a bylchfuriau, yn codi uwchben y porthdy.[[cite:cb21-cadw-penhow]] Mae Cadw yn ei ddyddio i ddiwedd y ddeuddegfed ganrif neu ddechrau’r drydedd ar ddeg, a rhoddodd Clark ef ymhlith y diweddaraf o’r gorthwyr sgwâr a godwyd ym Mhrydain: bychan, heb bilastrau, a heb fawr ddim o nodweddion y Normaniaid ar ôl ynddo.[[cite:cb21-cadw-penhow,cb21-clark-penhow]] Ychwanegwyd llenfur o’i amgylch, a chodwyd y cyfan yn faenordy carreg caerog â ffos a chwrt yn ei ganol.[[cite:cb21-cadw-penhow]] Mae’r muriau o dywodfaen rwbel lleol.[[cite:cb21-cadw-penhow]]",
        "Y tu mewn, llawr cyntaf y gorthwr oedd ystafell y garsiwn, y lle yr amddiffynnid y castell ohono; yn ddiweddarach trodd yn ystafell fwyta breifat.[[cite:cb21-cadw-penhow]] Mae grisiau cul yn arwain i fyny ohoni i Siambr Seymour, a wnaed eto’n ystafell wely ganoloesol.[[cite:cb21-cadw-penhow]]",
        "## Y Neuadd Fawr",
        "Tyfodd y tŷ o amgylch y gorthwr. Bu gwelliannau yn y bedwaredd ganrif ar ddeg, ac yn y bymthegfed codwyd y neuadd bresennol.[[cite:cb21-cadw-penhow]] Saif y neuadd ar y llawr cyntaf, a grisiau tro yn arwain ati. Mae ganddi le tân mawr o’r bymthegfed ganrif, ac mae trawstiau cyntedd y sgrin yn hen rai a ddefnyddiwyd eto.[[cite:cb21-cadw-penhow]] Islaw iddi gwnaed y Neuadd Isaf yr un pryd; cyn hynny efallai mai storfa oedd yma gyda’r neuadd uwch ei phen ar lefel is, ac mae drws wedi’i gau yng nghyntedd y sgrin yn dangos lle roedd yr hen lawr.[[cite:cb21-cadw-penhow]]",
        "Ar ochr y cwrt mae gan y neuadd ffenestri o’r bedwaredd a’r bymthegfed ganrif, ac ar y ffrynt ffenestr dair golau â phennau cwsbog dan gwfl Tuduraidd.[[cite:cb21-cadw-penhow]] Eir i mewn i’r cwrt heddiw dros bont godi fodern, heibio i ddrws pedwar canol y neuadd, ac mae’r hen ffos yn amgylchynu’r safle o hyd.[[cite:cb21-cadw-penhow]]",
        "## Trwy’r Rhyfel Cartref",
        "Yn wahanol i’r rhan fwyaf o gestyll sir Fynwy, daeth Pen-hŵ trwy’r Rhyfel Cartref.[[cite:cb21-cadw-penhow]] Yn 1674 fe’i prynwyd gan Thomas Lewis o St Pierre, ger Cas-gwent; mae Coxe yn rhoi 1694 yn flwyddyn pryniant teulu Lewis.[[cite:cb21-cadw-penhow,cb21-coxe-penhow]] Efallai mai’r newid perchennog sy’n esbonio’r gwaith adeiladu mawr nesaf.[[cite:cb21-cadw-penhow]]",
        "Yn niwedd yr ail ganrif ar bymtheg ehangwyd y tŷ yn fawr ar yr ochr ogleddol, gydag ystafelloedd arbennig o gain.[[cite:cb21-cadw-penhow]] Mae Cadw yn eu cymharu â Thŷ Tredegar. Mae gan y Parlwr Hen addurn marmor, paneli â mowldiau bolection cryf, fframiau drws â phedimentau a nenfwd plastr dwfn ag asennau crwn; mae’r Ystafell Fwyta drws nesaf â phaneli hefyd, wedi’u paentio i edrych fel cnau Ffrengig cnotiog.[[cite:cb21-cadw-penhow]] Mae lloriau marmor du a gwyn yn y ddwy ystafell, ac mae grisiau agored cain yn codi hyd uchder llawn y rhes ar falwstrau tro haidd.[[cite:cb21-cadw-penhow]] O dan yr Ystafell Fwyta mae seler â chromen frics.[[cite:cb21-cadw-penhow]]",
        "## Ffermdy a Ffrynt Sioraidd",
        "Trodd ffawd eto yn 1714, pan atafaelwyd y castell, yr arglwyddiaeth a’r ystad am ddyled i’r goron a’u gwerthu i Edward Lloyd o Fryste.[[cite:cb21-coxe-penhow]] Yn niwedd y ddeunawfed ganrif ailwampiwyd y rhes ogleddol yn rhannol a rhoi iddi ffrynt Sioraidd tri llawr, gyda ffenestri codi un cwarel ar bymtheg.[[cite:cb21-cadw-penhow]] Pan ddaeth Coxe, roedd rhan o’r castell wedi’i throi’n ffermdy, a’r gweddill yn dŵr sgwâr â bylchfuriau a rhai muriau isel.[[cite:cb21-coxe-penhow]]",
        "Saif eglwys y plwyf, Sant Ioan Fedyddiwr, yn union wrth ymyl y castell.[[cite:cb21-coxe-penhow,cb21-lewis-penhow]] Yn amser yr hynafiaethydd Enderbie roedd arfau’r Seymouriaid wedi’u cerfio yn ei charreg a’u paentio yn ei gwydr, er mai ychydig ohonynt oedd ar ôl erbyn 1801.[[cite:cb21-coxe-penhow]]",
        "## Perchnogion Diweddarach",
        "Yn 1861 prynwyd y castell gan deulu Perry-Herrick o swydd Gaerlŷr, ac yn 1914 gan yr Arglwydd Rhondda.[[cite:cb21-cadw-penhow]] David Alfred Thomas oedd ef, y diwydiannwr a’r gwleidydd Rhyddfrydol o Ysgubor-wen ger Aberdâr, yr oedd ei deulu wedi symud i Lanwern ger Casnewydd; ei unig blentyn oedd Margaret, Arglwyddes Rhondda, yr ymgyrchydd dros hawliau menywod.[[cite:pm-lrh-dwb]]",
        "-> person-lady-rhondda.html | Arglwyddes Rhondda",
        "## Pen-hŵ Heddiw",
        "Er 1973 Stephen Weeks sydd wedi bod yn berchen ar y castell ac yn ei adfer.[[cite:cb21-cadw-penhow]] Daeth yr adfer â chymeriad canoloesol y tŷ yn ôl, ac ychwanegu hen nodweddion a achubwyd o adeiladau eraill.[[cite:cb21-cadw-penhow]] Mae gan Ystafell y Ffos ffenestr ddwy olau ag addurn pedeirdalen a ddaeth o Dŷ Aberpergwm ger Castell-nedd, a nenfwd o’r unfed ganrif ar bymtheg o dŷ yn Nyfnaint.[[cite:cb21-cadw-penhow]] Daeth hyd yn oed y pileri giât carreg ym mhen y dreif, a’u peli carreg anferth, o Spring Court yn swydd Gaerloyw.[[cite:cb21-cadw-penhow]]",
        "Mae Pen-hŵ yn rhestredig Gradd II*, fel maenordy canoloesol caerog ac am ei ystafelloedd eithriadol o gain o gyfnod yr Adferiad.[[cite:cb21-cadw-penhow]] Mae bylchfuriau’r gorthwr yn dal i godi uwchben y porthdy talcennog, fel y gwnaethant ers tua wyth can mlynedd, ac o’r ardd deras ar yr ochr ogleddol mae golygfeydd eang dros y wlad islaw.[[cite:cb21-cadw-penhow]]",
        "## Rhagor i’w Ddarllen",
        "-> place-chepstow.html | Castell Cas-gwent",
        "-> place-newport-castle-gwent.html | Castell Casnewydd ar Wysg",
        "-> town-newport.html | Dinas Casnewydd",
    ])

PLACES = [
    ("penhow-castle", "Penhow Castle", "Castell Pen-hŵ", "medieval", 51.6136, -2.83385, "by 1129", "castle", "",
     "A small fortified manor house round a square keep on a hilltop above the Newport to Chepstow road, the cradle of the St Maur or Seymour family, with fine Restoration rooms.",
     "Maenordy caerog bach o amgylch gorthwr sgwâr ar ben bryn uwchben y ffordd o Gasnewydd i Gas-gwent, crud teulu St Maur neu Seymour, gydag ystafelloedd cain o gyfnod yr Adferiad."),
    ("st-quintins-castle", "St Quintin's Castle", "Castell Llanfleiddan", "medieval", 51.4575, -3.45639, "12th century", "castle", "",
     "The castle of the St Quintin lords of Llanblethian above the River Thaw near Cowbridge, with the great gatehouse begun by Gilbert de Clare before he fell at Bannockburn in 1314.",
     "Castell arglwyddi St Quintin yn Llanfleiddan uwchben afon Ddawan ger y Bont-faen, gyda’r porthdy mawr a ddechreuwyd gan Gilbert de Clare cyn iddo syrthio yn Bannockburn yn 1314."),
    ("weobley-castle", "Weobley Castle", "Castell Weble", "medieval", 51.6128, -4.19928, "c. 1304", "castle", "",
     "The fortified manor house of the de la Bere family above the marshes of north Gower, damaged in the rising of Owain Glyndŵr and later improved by Sir Rhys ap Thomas.",
     "Maenordy caerog teulu de la Bere uwchben morfeydd gogledd Gŵyr, a ddifrodwyd yng ngwrthryfel Owain Glyndŵr ac a wellwyd wedyn gan Syr Rhys ap Thomas."),
    ("newport-castle-gwent", "Newport Castle", "Castell Casnewydd", "medieval", 51.5907, -2.99507, "1327–1368", "castle", "",
     "The fourteenth-century river castle of the lords of Gwynllŵg on the Usk at Newport, with its water gate under the central tower, heir to the New Castle on the Usk that gave the city its name.",
     "Castell afon y bedwaredd ganrif ar ddeg i arglwyddi Gwynllŵg ar Wysg yng Nghasnewydd, a’i borth dŵr dan y tŵr canol, etifedd y Castell Newydd ar Wysg a roddodd ei henw i’r ddinas."),
]

# None of these four files is in src/photo_files.json yet: the lead fetches them.
PHOTOS = {
    "penhow-castle": ("Penhow Castle from Church.jpg", "Penhow Castle seen from the churchyard of St John the Baptist",
                      "Castell Pen-hŵ o fynwent Sant Ioan Fedyddiwr", "Brassknocker, CC BY-SA 4.0"),
    "st-quintins-castle": ("Castel Cowbridge - panoramio.jpg", "The ruins of St Quintin's Castle, Llanblethian, near Cowbridge",
                           "Adfeilion Castell Llanfleiddan ger y Bont-faen", "cowbridgeguide.co.uk, CC BY 3.0"),
    "weobley-castle": ("Weobley Castle - geograph.org.uk - 265918.jpg", "Weobley Castle with the Loughor estuary beyond",
                       "Castell Weble ac aber Llwchwr y tu hwnt", "Jennifer Luther Thomas, CC BY-SA 2.0"),
    "newport-castle-gwent": ("Newport Castle.jpg", "Newport Castle on the bank of the River Usk",
                             "Castell Casnewydd ar lan afon Wysg", "Owain (English Wikipedia), CC BY-SA 2.5"),
}
