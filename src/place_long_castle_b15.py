"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every group B castle to a ten-minute page). Group B, file b15:
Wiston Castle in Pembrokeshire (new place "wiston-castle"), Aberdyfi Castle, the Lord Rhys's castle on the Dyfi (new place
"aberdyfi-castle"), Brecon Castle (new place "brecon-castle") and Dolforwyn Castle (place id "dolforwyn", place-dolforwyn.html).
Same format as src/place_long.py. The old text for Dolforwyn (LONG in place_long_medieval_b.py, GROW in
place_grow_medieval_b.py, ADD["place:dolforwyn"] in five_b23b.py and five_tenp3a.py) was rewritten whole here and taken out
of those files (their CITES stay).

New sources, prefix cb15-, each opened and read on 3 December 2026: J. E. Lloyd, A History of Wales (1911), vol. II; Richard
Fenton, A Historical Tour through Pembrokeshire (1811); Edward Laws, The History of Little England beyond Wales (1888);
J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874), vol. I; Samuel Lewis, A Topographical Dictionary
of Wales (1849, British History Online: Wiston, Brecknock, Scybor-y-coed); Theophilus Jones, A History of the County of
Brecknock, Glanusk edition (1909), vols I and II. Older keys (f17b-, ch1-, ch2-, b3f-, b3g-, cb05-, g04-, g05-, g06-,
g07-, t3e-, t3pa-, cw-, f13a-, f13c-, me-, hw5-, pm-, ...) are reused for what their notes say. Aberdyfi Castle itself
is barely named in the records: its page tells what the chronicle and Lloyd say of it, and the story of the Dyfi crossing
it guarded, with the council of 1216 held at Aberdyfi.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_FEN = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
        "Richard Fenton (Llundain: Longman, Hurst, Rees and Orme, 1811); Internet Archive")
_LAWS = ("Edward Laws (London: George Bell and Sons, 1888); Internet Archive", "Edward Laws (Llundain: George Bell and Sons, 1888); Internet Archive")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive", "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")
_TJ = ("Theophilus Jones, enlarged by Sir Joseph Russell Bailey, Lord Glanusk (Brecknock: Blissett, Davies and Co., 1909); Internet Archive",
       "Theophilus Jones, ehangwyd gan Syr Joseph Russell Bailey, Arglwydd Glanusk (Aberhonddu: Blissett, Davies and Co., 1909); Internet Archive")
_L2 = _AO + "historyofwalesfr02lloyuoft"

# ---------- Wiston ----------
_s("cb15-lloyd-wizo", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, ch. XII: the Norman conquest, second stage", *_LLOYD,
   "The Flemings were settled in Rhos, the date 1108 being that of the local chroniclers; ‘Deugleddyf fell mainly into the hands "
   "of a Fleming named Wizo, who built the castle of Wiston, known to the Welsh as Castell Gwis, and was succeeded there by his son "
   "Walter’; the Pipe Roll of 1130 includes payments made by Walter fitz Wizo of Deugleddyf; Bishop Wilfrid of St Davids (died "
   "1115) wrote to the abbot of St Peter’s, Gloucester, promising to protect the rights the abbey had gained in the church of Wiston.",
   "Gosodwyd y Ffleminiaid yn Rhos, a 1108 yw dyddiad y croniclwyr lleol; ‘syrthiodd Deugleddyf yn bennaf i ddwylo Ffleming o’r enw "
   "Wizo, a gododd gastell Cas-wis, a adwaenid gan y Cymry fel Castell Gwis, a’i fab Walter a’i dilynodd yno’; mae Rhôl y Pib 1130 yn "
   "cynnwys taliadau gan Walter fab Wizo o Ddeugleddyf; ysgrifennodd yr Esgob Wilfrid o Dyddewi (bu farw 1115) at abad Sant Pedr, "
   "Caerloyw, gan addo gwarchod hawliau’r abaty yn eglwys Cas-wis.", _L2)
_s("cb15-lloyd-1147", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, ch. XIV: the sons of Gruffudd ap Rhys", *_LLOYD,
   "Strife arose between William fitz Gerald and Walter fitz Wizo, the lord of Deugleddyf, and William, ‘half Welshman as he was’, "
   "turned to Cadell and his brothers for aid; Cadell, Maredudd and Rhys came, and Hywel ab Owain also, and ‘the destruction of "
   "Walter’s castle of Wiston, or Castell Gwis, as it was called by the Welsh, removed one more obstacle to the spread of Welsh "
   "influence in Dyfed’; Lloyd follows Brut y Tywysogion, supported by the Annales Cambriae (MS. B), and notes that the Brenhinedd "
   "y Saesson makes William and Hywel defenders of the castle instead.",
   "Cododd cynnen rhwng William fab Gerallt a Walter fab Wizo, arglwydd Deugleddyf, a throdd William, ‘hanner Cymro fel yr oedd’, at "
   "Gadell a’i frodyr am gymorth; daeth Cadell, Maredudd a Rhys, a Hywel ab Owain hefyd, a ‘symudodd dinistr castell Walter yng "
   "Nghas-wis, neu Gastell Gwis fel y’i gelwid gan y Cymry, un rhwystr arall i ledu dylanwad Cymreig yn Nyfed’; mae Lloyd yn dilyn "
   "Brut y Tywysogion, gyda chefnogaeth Annales Cambriae (llsgr. B), ac yn nodi bod Brenhinedd y Saesson yn gwneud William a Hywel yn "
   "amddiffynwyr y castell yn hytrach.", _L2)
_s("cb15-lloyd-1193", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, ch. XV: the Lord Rhys", *_LLOYD,
   "In 1193 ‘yet another castle fell into Welsh hands. Hywel Sais surprised Wiston and with it its lord, Philip fitz Wizo, with his "
   "family, thus adding Deugleddyf to the regions conquered from the foreigner’; the victors had taken more castles than they could "
   "hold; in 1195, a year of reaction, ‘On Whit Sunday a Flemish army recaptured Wiston and thus restored Deugleddyf to its former "
   "owners’; the Lord Rhys made gifts to the commandery of the Knights Hospitallers at Slebech, ‘founded by Walter fitz Wizo on the "
   "banks of the eastern Cleddau’.",
   "Yn 1193 ‘syrthiodd castell arall eto i ddwylo’r Cymry. Daeth Hywel Sais yn ddirybudd ar Gas-wis a chipio gydag ef ei arglwydd, "
   "Philip fab Wizo, a’i deulu, gan ychwanegu Deugleddyf at y tiroedd a enillwyd oddi ar yr estron’; roedd y buddugwyr wedi cipio mwy "
   "o gestyll nag y gallent eu dal; yn 1195, ‘ar Sul y Pentecost adfeddiannodd byddin o Ffleminiaid Gas-wis’; rhoddodd yr Arglwydd "
   "Rhys roddion i gomandri Marchogion yr Ysbyty yn Slebets, ‘a sefydlwyd gan Walter fab Wizo ar lannau’r Cleddau Ddu’.", _L2)
_s("cb15-fenton-wiston", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 320–323: Wiston", *_FEN,
   "Wiston, in Welsh Castell Gwys, head of the barony of Daugleddau, the land between the two Cleddau rivers, was granted to a "
   "Norman or Fleming named Wiz; the daughter and heiress of his grandson Sir Philip Gwys married Gwgan ap Bleddyn, founder of the "
   "Wogan family, of whom Sir John Wogan was Chief Justice in Ireland under Edward I; little more than a truncated ruin of the keep "
   "remained, though part of the mansion and an old gateway may be relics of the castle; in 1146 the sons of Gruffudd ap Rhys, with "
   "Hywel ab Owain Gwynedd, ‘celebrated for his valour and military skill’, used battering engines and engines for throwing stones "
   "and took it after an obstinate siege; in 1193 Hywel Sais, son of the Lord Rhys, surprised it and took Philip de Gwys, his wife and "
   "two sons; in 1220 Llywelyn razed it; it was never attacked again and never restored to its former strength; the estate was sold "
   "to Lord Cawdor; from the ruined keep there is a view of the mountains to the north; old people said the ruins had looked the "
   "same for nearly a century; on a wide moor nearby pieces of armour had been dug up, by tradition from a Civil War skirmish.",
   "Rhoddwyd Cas-wis, Castell Gwys yn Gymraeg, pen barwniaeth Daugleddau, y tir rhwng y ddwy afon Cleddau, i Norman neu Ffleming o’r "
   "enw Wiz; priododd merch ac aeres ei ŵyr Syr Philip Gwys â Gwgan ap Bleddyn, sylfaenydd teulu Wogan, a Syr John Wogan ohonynt yn "
   "Brif Ustus yn Iwerddon dan Edward I; prin fod mwy nag adfail cwta o’r gorthwr ar ôl, er y gall rhan o’r plasty a hen borth fod yn "
   "weddillion y castell; yn 1146 defnyddiodd meibion Gruffudd ap Rhys, gyda Hywel ab Owain Gwynedd, ‘enwog am ei wrhydri a’i fedr "
   "milwrol’, beiriannau hyrddio a pheiriannau taflu cerrig a’i gipio ar ôl gwarchae caled; yn 1193 daeth Hywel Sais, mab yr Arglwydd "
   "Rhys, yn ddirybudd arno a chipio Philip de Gwys, ei wraig a’u dau fab; yn 1220 dymchwelodd Llywelyn ef; ni ymosodwyd arno byth "
   "wedyn ac ni adferwyd ei hen gryfder; gwerthwyd yr ystad i’r Arglwydd Cawdor; o’r gorthwr adfeiliedig ceir golygfa o’r mynyddoedd i’r "
   "gogledd; dywedai’r hen bobl fod yr adfeilion yr un fath ers bron i ganrif; ar rostir llydan gerllaw cloddiwyd darnau o arfwisg, yn "
   "ôl traddodiad o ysgarmes yn y Rhyfel Cartref.", _AO + "b22013179")
_s("cb15-lewis-wiston", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Wiston", *_LEWIS,
   "A borough and parish 5 miles east-north-east of Haverfordwest, with 775 people; its Welsh name Castell Gwys came from its first "
   "Norman or Flemish lord, Gwys or Wiz, who made it the head of his barony of Daugleddau; the daughter of his grandson Sir Philip "
   "Gwys married Gwrgan ab Bleddyn, ‘a native chieftain’, from whom came the Wogans, who held it until the 19th century, when Earl "
   "Cawdor bought castle and borough; in 1146 the three sons of Gruffudd ap Rhys with Hywel ab Owain Gwynedd took it with stones "
   "thrown by machines and with battering-rams; in 1193 Hywel ap Rhys took Philip de Gwys and his wife prisoner; in 1220 Llywelyn "
   "razed it; after the marriage with Gwrgan the Welsh left the family in undisturbed possession; a borough by prescription, whose "
   "mayor, elected each year by the court leet, was often a poor man given the tolls of the fair (£8 to £12) as relief, and was "
   "called alderman for a year after; a fair on 20 October; it voted with Pembroke and Tenby for a member of parliament, a right "
   "confirmed by the House of Commons in 1712; the church of St Mary a plain Norman building with a small tower.",
   "Bwrdeistref a phlwyf 5 milltir i’r dwyrain-gogledd-ddwyrain o Hwlffordd, â 775 o bobl; daeth ei henw Cymraeg Castell Gwys o’i "
   "harglwydd Normanaidd neu Ffleminaidd cyntaf, Gwys neu Wiz, a’i gwnaeth yn ben ar ei farwniaeth Daugleddau; priododd merch ei ŵyr "
   "Syr Philip Gwys â Gwrgan ab Bleddyn, ‘pendefig brodorol’, ac ohono y daeth teulu Wogan, a’i daliodd hyd y 19eg ganrif, pan "
   "brynodd Iarll Cawdor y castell a’r fwrdeistref; yn 1146 cipiodd tri mab Gruffudd ap Rhys gyda Hywel ab Owain Gwynedd ef â cherrig "
   "a daflwyd gan beiriannau ac â hyrddod; yn 1193 cipiodd Hywel ap Rhys Philip de Gwys a’i wraig; yn 1220 dymchwelodd Llywelyn ef; "
   "wedi’r briodas â Gwrgan gadawodd y Cymry’r teulu mewn heddwch; bwrdeistref drwy arfer, a’i maer, a etholid bob blwyddyn gan y llys "
   "lit, yn aml yn ddyn tlawd a gâi dollau’r ffair (£8 i £12) yn gymorth, ac a elwid yn henadur am flwyddyn wedyn; ffair ar 20 "
   "Hydref; pleidleisiai gyda Phenfro a Dinbych-y-pysgod dros aelod seneddol, hawl a gadarnhawyd gan Dŷ’r Cyffredin yn 1712; eglwys "
   "y Santes Fair yn adeilad Normanaidd plaen â thŵr bychan.", _BHO + "pp419-438")
_s("cb15-laws-wiston", "Laws, Little England beyond Wales", "Laws, Little England beyond Wales",
   "The History of Little England beyond Wales, chs. on the Welsh princes and the subjugation of Wales", *_LAWS,
   "After Llywelyn destroyed Narberth and Wiston in 1220 and burnt Haverfordwest up to the castle walls, the king wrote to the "
   "knights and tenants of Pembroke telling them to help their earl rebuild ‘the castles of Narberth and Wiston which had been "
   "destroyed’; lower Pembrokeshire was girdled by a chain of castles, Dale, Benton, Haverfordwest, Picton, Wiston, Llawhaden, "
   "Narberth, St Clears, Llansteffan and Laugharne, and ‘Wiston or Castle Gwys was probably an earthwork’.",
   "Wedi i Lywelyn ddinistrio Arberth a Chas-wis yn 1220 a llosgi Hwlffordd hyd at furiau’r castell, ysgrifennodd y brenin at "
   "farchogion a deiliaid Penfro yn dweud wrthynt am helpu eu hiarll i ailgodi ‘cestyll Arberth a Chas-wis a ddinistriwyd’; roedd "
   "cadwyn o gestyll o amgylch de Sir Benfro, Dale, Benton, Hwlffordd, Picton, Cas-wis, Llanhuadain, Arberth, Sanclêr, Llansteffan a "
   "Thalacharn, ac ‘mae’n debyg mai gwrthglawdd oedd Cas-wis neu Gastell Gwys’.", _AO + "b21781023")
_s("cb15-laws-tottyll", "Laws, Little England beyond Wales", "Laws, Little England beyond Wales",
   "The History of Little England beyond Wales: printers and publishers", *_LAWS,
   "Richard Tottyll, ‘the leading London printer’, lived at Wiston; for forty years he traded at ‘The Hand and Star, Fleet Street’, "
   "sending out seventy-eight works, mostly on law; in 1562 he published An Abridgement of the Chronicles of England, written by his "
   "father-in-law Richard Grafton; he retired to Wiston in 1583.",
   "Roedd Richard Tottyll, ‘prif argraffydd Llundain’, yn byw yng Nghas-wis; am ddeugain mlynedd bu’n masnachu yn ‘The Hand and "
   "Star, Fleet Street’, gan gyhoeddi saith deg wyth o weithiau, y rhan fwyaf ar y gyfraith; yn 1562 cyhoeddodd An Abridgement of the "
   "Chronicles of England, gwaith ei dad-yng-nghyfraith Richard Grafton; ymddeolodd i Gas-wis yn 1583.", _AO + "b21781023")
_s("cb15-phil-colby", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 309–310", *_PHIL,
   "On 28 July 1645 Laugharne drew out about 550 foot and 200 horse from Tenby and Pembroke towards Haverfordwest, and was joined by "
   "about 150 seamen landed at Milford; on Friday 1 August Stradling and Egerton drew their forces out onto Colby Moor; the fight "
   "began about six in the evening and lasted about an hour, ending in the rout of the Royalists, with about 150 slain and about 700 "
   "taken; Phillips notes that some seventy years before he wrote, many relics of the fight were turned up by the plough on the moor, "
   "and that Fenton, who mentions them, doubted the tradition of a battle there.",
   "Ar 28 Gorffennaf 1645 tynnodd Laugharne tua 550 o wŷr traed a 200 o farchogion o Ddinbych-y-pysgod a Phenfro tua Hwlffordd, ac "
   "ymunodd tua 150 o forwyr a laniwyd yn Aberdaugleddau ag ef; ddydd Gwener 1 Awst tynnodd Stradling ac Egerton eu lluoedd allan i "
   "Ros Colby; dechreuodd yr ymladd tua chwech yr hwyr a pharhau am ryw awr, gan orffen â chwalu’r Brenhinwyr, tua 150 wedi’u lladd a "
   "thua 700 wedi’u dal; noda Phillips i’r aradr droi llawer o greiriau’r frwydr i fyny ar y rhos ryw saith deg mlynedd cyn ei amser "
   "ef, ac i Fenton, a’u crybwyllodd, amau’r traddodiad am frwydr yno.", _AO + "memoirsofcivilwa01philiala")

# ---------- Aberdyfi ----------
_s("cb15-lloyd-tomenlas", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, ch. XIV, pp. 504–505: Owain Gwynedd", *_LLOYD,
   "Maredudd and Rhys, sons of Gruffudd ap Rhys, gained entire possession of Penweddig, the northernmost cantref of Ceredigion, which "
   "was once again joined to Deheubarth; ‘there was, indeed, some talk of an invasion by Owain Gwynedd in 1156, but Rhys forestalled "
   "matters by building a castle at the mouth of the Dovey, probably at Tomen Las (Green Mound), near Glandovey, where there is an "
   "ancient ford across the river, and thus warded off the threatened blow’; Maredudd, who had won a name for valour, wisdom, justice "
   "and clemency, died in 1155 aged twenty-five, leaving Rhys sole ruler of Deheubarth.",
   "Enillodd Maredudd a Rhys, meibion Gruffudd ap Rhys, Benweddig i gyd, cantref mwyaf gogleddol Ceredigion, a unwyd unwaith eto â "
   "Deheubarth; ‘bu peth sôn am ymosodiad gan Owain Gwynedd yn 1156, ond achubodd Rhys y blaen drwy godi castell yn aber Dyfi, yn "
   "Nhomen Las (y Domen Las) ger Glandyfi mae’n debyg, lle mae rhyd hynafol dros yr afon, a thrwy hynny osgoi’r ergyd’; bu farw "
   "Maredudd, a enillodd enw am ei wrhydri, ei ddoethineb, ei gyfiawnder a’i drugaredd, yn 1155 yn bump ar hugain oed, gan adael Rhys "
   "yn unig reolwr Deheubarth.", _L2)
_s("cb15-lloyd-ship", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, ch. XII: Owain ap Cadwgan", *_LLOYD,
   "When the king’s allies harried Ceredigion, Owain and Cadwgan ‘found a hiding-place from the storm in an Irish merchant-vessel "
   "which was anchored in the estuary of the Dovey’, and at the first chance Owain escaped across the sea to the court of King "
   "Muirchertach in Ireland; in 1136 Richard fitz Gilbert, lord of Ceredigion, ‘the mightiest of the Norman magnates of Western "
   "Wales’, was cut down in an ambush by the Welsh of Gwent under Iorwerth ab Owain, and Owain Gwynedd and Cadwaladr, already "
   "established in Meirionnydd on the northern side of the Dovey estuary, prepared to invade Ceredigion.",
   "Pan anrheithiodd cynghreiriaid y brenin Geredigion, cafodd Owain a Chadwgan ‘loches rhag y storm mewn llong fasnach o Iwerddon a "
   "oedd wedi angori yn aber Dyfi’, a chyn gynted ag y gallai dihangodd Owain dros y môr i lys y Brenin Muirchertach yn Iwerddon; yn "
   "1136 lladdwyd Richard fab Gilbert, arglwydd Ceredigion, ‘y grymusaf o fawrion Normanaidd Gorllewin Cymru’, mewn cudd-ymosodiad gan "
   "Gymry Gwent dan Iorwerth ab Owain, a pharatôdd Owain Gwynedd a Chadwaladr, a oedd eisoes wedi ymsefydlu ym Meirionnydd ar ochr "
   "ogleddol aber Dyfi, i oresgyn Ceredigion.", _L2)
_s("cb15-lewis-glandyfi", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Scybor-y-coed", *_LEWIS,
   "A township of 651 people in the parish of Llanfihangel Genau’r Glyn, Cardiganshire, 12 miles north-east of Aberystwyth, on the "
   "road from Aberystwyth to Machynlleth and on the river Dyfi; well wooded, with fine views of the estuary; its chief house Glandyfi "
   "overlooks the Vale of Dyfi and St George’s Channel; here stood the smelting-houses and refining mills called the ‘Silver-mills’ "
   "of the company that worked the royal mines in Cardiganshire; the river was navigable to Garreg for ships of three hundred tons, "
   "and the people traded out lead ore and bark and brought in timber, coal and limestone; the township held the chapel of "
   "Eglwys-fach, dedicated to St Michael.",
   "Trefgordd o 651 o bobl ym mhlwyf Llanfihangel Genau’r Glyn, Sir Aberteifi, 12 milltir i’r gogledd-ddwyrain o Aberystwyth, ar y "
   "ffordd o Aberystwyth i Fachynlleth ac ar afon Dyfi; coediog, â golygfeydd braf o’r aber; mae ei phrif dŷ, Glandyfi, yn edrych dros "
   "Ddyffryn Dyfi a Môr Sant Siôr; yma safai tai toddi a melinau puro’r ‘Silver-mills’ a berthynai i’r cwmni a weithiai’r mwyngloddiau "
   "brenhinol yn Sir Aberteifi; gallai llongau tri chan tunnell hwylio’r afon hyd y Garreg, a’r bobl yn allforio mwyn plwm a rhisgl ac "
   "yn mewnforio coed, glo a chalch; yn y drefgordd roedd capel Eglwys-fach, wedi’i gysegru i Sant Mihangel.", _BHO + "pp368-374")

# ---------- Brecon ----------
_s("cb15-lewis-brecon", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Brecknock", *_LEWIS,
   "Bernard de Neufmarché demolished Caer Bannau and used its materials to build a castle three miles lower down the Usk, at the "
   "influx of the Honddu, which became his chief residence and the head of his lordship; by the advice of his confessor Roger, a monk "
   "of Battle, he founded a Benedictine priory outside the castle walls and endowed it with, among much else, the chapel within the "
   "castle; in 1217 Llywelyn ab Iorwerth came to Brecknock meaning to destroy it, but at the earnest intercession of his nephew Rhys "
   "spared the town, taking hostages and a hundred marks; about 1233 he besieged the castle for a month without success and burned "
   "the town; Llywelyn ap Gruffudd came to Brecknock ‘on the invitation of the inhabitants, who voluntarily tendered their "
   "submission’, and by the peace of 1267 kept the lordship and castle; the de Bohuns lived there in great splendour, and in Edward "
   "III’s reign the castle was much enlarged and beautified, and Brecknock became ‘the grand mart of South Wales’; in 1404 Lord "
   "Audley and the Earl of Warwick were commissioned to defend castle, town and lordship for a year with a hundred men-at-arms and "
   "three hundred mounted longbowmen; in the fourteenth year of his reign Henry IV granted the burgesses their first royal charter, confirmed and enlarged by Henry V; the Duke of Buckingham withdrew to the castle, where John Morton, Bishop of Ely, had been placed "
   "in his custody, and Richard III ordered Sir Thomas Vaughan of Tretower to raise the country and attack it; in the Civil War the "
   "inhabitants destroyed the castle and razed the town walls, so as not to be burdened with a garrison or a siege; the castle bridge "
   "of two arches has a massive pier that once carried a drawbridge; the county gaol was in the castle until 1690; balls were held at "
   "the Castle Inn.",
   "Dymchwelodd Bernard de Neufmarché Gaer Bannau a defnyddio’i deunyddiau i godi castell dair milltir yn is i lawr afon Wysg, lle "
   "llifa Honddu iddi, a ddaeth yn brif gartref iddo ac yn ben ar ei arglwyddiaeth; ar gyngor ei gyffeswr Roger, mynach o Battle, "
   "sefydlodd briordy Benedictaidd y tu allan i furiau’r castell a rhoi iddo, ymhlith llawer peth arall, y capel o fewn y castell; yn "
   "1217 daeth Llywelyn ab Iorwerth i Aberhonddu â’i fryd ar ei dinistrio, ond ar daer erfyniad ei nai Rhys arbedodd y dref, gan gymryd "
   "gwystlon a chan marc; tua 1233 bu’n gwarchae ar y castell am fis heb lwyddo a llosgodd y dref; daeth Llywelyn ap Gruffudd i "
   "Aberhonddu ‘ar wahoddiad y trigolion, a ymostyngodd o’u gwirfodd’, a thrwy heddwch 1267 cadwodd yr arglwyddiaeth a’r castell; bu "
   "teulu de Bohun yn byw yno mewn rhwysg mawr, ac yn nheyrnasiad Edward III helaethwyd a harddwyd y castell yn fawr, ac aeth "
   "Aberhonddu yn ‘brif farchnad De Cymru’; yn 1404 comisiynwyd yr Arglwydd Audley ac Iarll Warwick i amddiffyn y castell, y dref a’r "
   "arglwyddiaeth am flwyddyn â chant o wŷr arfog a thri chant o saethwyr bwa hir ar geffylau; yn y bedwaredd flwyddyn ar ddeg o’i deyrnasiad rhoddodd Harri IV i’r bwrdeisiaid eu siarter frenhinol gyntaf, a gadarnhawyd ac a helaethwyd gan Harri V; ciliodd Dug Buckingham i’r castell, lle "
   "rhoddwyd John Morton, Esgob Ely, yn ei ofal, a gorchmynnodd Rhisiart III i Syr Thomas Vaughan o Dretŵr godi’r wlad ac ymosod arno; "
   "yn y Rhyfel Cartref dinistriodd y trigolion y castell a dymchwel muriau’r dref, rhag gorfod cynnal garsiwn neu ddioddef gwarchae; "
   "mae gan bont y castell, o ddau fwa, biler enfawr a gynhaliai bont godi gynt; roedd carchar y sir yn y castell hyd 1690; cynhelid "
   "dawnsfeydd yn y Castle Inn.", _BHO + "pp92-125")
_s("cb15-tj-castle", "Jones, Brecknockshire", "Jones, Sir Frycheiniog",
   "A History of the County of Brecknock, vol. II, pp. 135–136: the Brecknock castle", *_TJ,
   "The castle of Brecknock was ‘undoubtedly’ the earliest stone castle in the county, built by Bernard about 1094, and its remaining "
   "walls are part of his work, thicker even than those of the Roman camp at the Gaer; it was an oblong of a hundred yards by eighty, "
   "the Honddu washing its walls on the east and south-east and a deep ravine on the north; on a raised mound to the north-east stood "
   "the keep, ‘since the confinement of Morton bishop of Ely, called Ely tower’; two more fosses on the north were filled from the "
   "Maendu well, which also supplied the castle; the main gate was on the west and the postern on the east, which gave the Postrwm "
   "its name; a stone bridge of two arches, once a drawbridge, led to the town; on the west lay the green mound of Baili Glas, where "
   "the courts of the lords of Brecknock were held, as late as 1694; there was a chapel of St Nicholas in the castle, served by the "
   "monks of St John’s, and Gerald of Wales told of a vision seen by its priest Hugh when William de Breos withheld its lands; the old hall fell into ruin towards the middle of the 18th century and the modern dwelling succeeded it; the "
   "castle was the seat of justice under the lords marcher, the king’s audit and the county gaol, until its demolition in the time of "
   "Charles I.",
   "Castell Aberhonddu oedd ‘yn ddiau’ y castell carreg cyntaf yn y sir, a godwyd gan Bernard tua 1094, ac mae ei furiau sy’n aros "
   "yn rhan o’i waith, yn fwy trwchus hyd yn oed na rhai’r gaer Rufeinig yn y Gaer; petryal oedd, gan llath wrth wyth deg, â Honddu’n "
   "golchi ei furiau ar y dwyrain a’r de-ddwyrain a cheunant dwfn ar y gogledd; ar dwmpath i’r gogledd-ddwyrain safai’r gorthwr, ‘a "
   "elwir yn dŵr Ely er pan garcharwyd Morton esgob Ely’; llenwid dwy ffos arall ar y gogledd o ffynnon Maendu, a gyflenwai’r castell "
   "hefyd; roedd y prif borth ar y gorllewin a’r porth cefn ar y dwyrain, a roddodd ei enw i’r Postrwm; arweiniai pont garreg o ddau "
   "fwa, pont godi gynt, i’r dref; ar y gorllewin roedd twmpath gwyrdd Baili Glas, lle cynhelid llysoedd arglwyddi Brycheiniog, mor "
   "ddiweddar â 1694; roedd capel Sant Nicolas yn y castell, a wasanaethid gan fynachod Sant Ioan, ac adroddodd Gerallt Gymro am "
   "weledigaeth a gafodd ei offeiriad Hugh pan ddaliodd William de Breos ei diroedd yn ôl; dadfeiliodd yr hen neuadd tua chanol y 18fed ganrif a daeth y tŷ modern yn ei lle; y castell oedd sedd y gyfraith dan "
   "arglwyddi’r Mers, archwiliad y brenin a charchar y sir, hyd ei ddymchwel yn amser Siarl I.", _AO + "historyofcountyo02jone")
_s("cb15-tj-town", "Jones, Brecknockshire", "Jones, Sir Frycheiniog",
   "A History of the County of Brecknock, vol. II, pp. 52–54: the town of Brecon", *_TJ,
   "Hugh Thomas, writing in 1698, saw west of the Honddu ‘the ruin of a large and spacious castle built four square upon a very high "
   "mount, having two watch towers at each corner; which castle had a passage over the river Honddu into the town by a stone bridge "
   "of two arches, one of them being to be drawn up at pleasure’; an anonymous chronicle in Leland says ‘Franci aedificant Castellum "
   "in Brekniauc’, and the castle seems not to have been finished before 1094; the town wall, with ten towers, was perfect until the "
   "demolition of the castle in the time of Charles I.",
   "Gwelodd Hugh Thomas, yn ysgrifennu yn 1698, i’r gorllewin o Honddu ‘adfail castell mawr ac eang wedi’i godi’n sgwâr ar fwnt uchel "
   "iawn, â dau dŵr gwylio ar bob cornel; ac roedd i’r castell ffordd dros afon Honddu i’r dref ar bont garreg o ddau fwa, ac un ohonynt "
   "i’w chodi yn ôl y galw’; dywed cronicl dienw yn Leland ‘Franci aedificant Castellum in Brekniauc’ (mae’r Ffrancod yn codi castell "
   "ym Mrycheiniog), ac nid yw’n ymddangos i’r castell gael ei orffen cyn 1094; roedd mur y dref, â deg tŵr, yn gyfan hyd ddymchwel y "
   "castell yn amser Siarl I.", _AO + "historyofcountyo02jone")
_s("cb15-tj-morton", "Jones, Brecknockshire", "Jones, Sir Frycheiniog",
   "A History of the County of Brecknock, vol. I: Bishop Morton prisoner at Brecknock Castle", *_TJ,
   "The Duke of Buckingham withdrew from court and ‘shut himself up in his castle of Brecknock’, where Richard III had committed to "
   "his charge John Morton, Bishop of Ely; Stow and Speed preserved at length the conversation between the duke and the bishop in "
   "the castle; Morton then escaped to Flanders to work for the Earl of Richmond, the future Henry VII; the king commanded the duke "
   "to come to court, and when he would not, ordered Sir Thomas Vaughan, son of Sir Roger Vaughan of Tretower, to raise the country and "
   "attack the castle the moment he left Brecknock.",
   "Ciliodd Dug Buckingham o’r llys a’i ‘gau ei hun yn ei gastell yn Aberhonddu’, lle roedd Rhisiart III wedi rhoi John Morton, Esgob "
   "Ely, yn ei ofal; cadwodd Stow a Speed yn llawn y sgwrs rhwng y dug a’r esgob yn y castell; yna dihangodd Morton i Fflandrys i "
   "weithio dros Iarll Richmond, Harri VII wedyn; gorchmynnodd y brenin i’r dug ddod i’r llys, a phan wrthododd, gorchmynnodd i Syr "
   "Thomas Vaughan, mab Syr Roger Vaughan o Dretŵr, godi’r wlad ac ymosod ar y castell cyn gynted ag y gadawai’r dug Aberhonddu.",
   _AO + "historyofcountyo01jone")


LONG["wiston-castle"] = dict(
    en=[
        "Wiston Castle stands on a round green mound beside the village of Wiston, in the heart of Pembrokeshire, about five miles east-north-east of Haverfordwest. Cadw counts it one of the best-preserved motte-and-bailey castles in Wales, and on the top of its motte the ring of a stone shell keep still stands up to 13 feet high.[[cite:f17b-cadw-wiston,cb15-lewis-wiston]] It is a small place with a large story. Three times in seventy-five years the princes of Wales came to this castle and took it: the sons of Gruffudd ap Rhys with Hywel ab Owain Gwynedd in 1146, Hywel Sais, son of the Lord Rhys, in 1193, and Llywelyn Fawr in 1220.[[cite:f17b-cadw-wiston,ch1-brut-wiston,cb15-lloyd-1193]]",
        "|| Stands | On a mound at Wiston, about five miles east-north-east of Haverfordwest[[cite:cb15-lewis-wiston]]",
        "|| Built | In the early 1100s, by a Fleming named Wizo[[cite:cb15-lloyd-wizo,f17b-cadw-wiston]]",
        "|| Cymraeg name | Castell Gwys, after its first lord[[cite:cb15-lloyd-wizo,cb15-lewis-wiston]]",
        "|| Taken by the princes | 1146, 1193 and 1220[[cite:ch1-brut-wiston,cb15-lloyd-1193,b3g-brut-1220]]",
        "|| Today | A motte and bailey with a stone shell keep, in Cadw’s care[[cite:f17b-cadw-wiston]]",
        "## The Land Between the Two Cleddau",
        "Wiston stood at the head of Daugleddau, the land between the two rivers Cleddau, which run down from the hills of the north to meet in Milford Haven.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]] People had held this ground long before any castle. A Roman fort was excavated at Wiston in 2013, and for years it was the only Roman fort known in Pembrokeshire, until another of the same form and size was found in 2024.[[cite:cf-irishtimes]] So the ridge where Wiston stands was already a place to hold the country from, more than a thousand years before the castle was raised.",
        "In the old kingdom of Deheubarth this was part of Dyfed. Its last king before the Normans came was Rhys ap Tewdwr, and when he was killed near Brecon in 1093 the invaders pushed west into his lands. In that same year Arnulf of Montgomery fixed his centre at Pembroke, and the castle there never fell to the Welsh.[[cite:g11-lloyd-struggle]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, the last king of all Deheubarth",
        "## Wizo the Fleming",
        "In the years after 1100 King Henry I planted settlers from Flanders in the south-west of Wales. J. E. Lloyd followed the local chroniclers in placing their coming in 1108. Daugleddau, or Deugleddyf, ‘fell mainly into the hands of a Fleming named Wizo, who built the castle of Wiston, known to the Welsh as Castell Gwis, and was succeeded there by his son Walter’.[[cite:cb15-lloyd-wizo]] The castle and the village kept his name. Wiston is ‘Wizo’s town’, and the Cymraeg name, Castell Gwys, is his name too.[[cite:cb15-lewis-wiston,cb15-fenton-wiston]]",
        "Wizo’s castle was a motte and bailey: an earthen mound, with a timber tower on top, and a yard below it closed by a bank and a ditch. Cadw thinks it was probably built by Wizo himself.[[cite:f17b-cadw-wiston]] The church came early too. Before 1115 Bishop Wilfrid of St Davids wrote to the abbot of St Peter’s at Gloucester and promised to protect the rights the abbey had gained in the church of Wiston.[[cite:cb15-lloyd-wizo]] By 1130 Walter fitz Wizo was paying money into the king’s treasury as lord of Deugleddyf, and it is in the Pipe Roll of that year that his name appears.[[cite:cb15-lloyd-wizo]]",
        "Walter is remembered most for a gift. On the banks of the Eastern Cleddau he founded the house of the Knights Hospitallers at Slebech. In time the Welsh princes favoured it as well, and the Lord Rhys himself made gifts to the knights of Slebech.[[cite:cb15-lloyd-1193]]",
        "## The Siege of 1146",
        "In the 1140s the young princes of Deheubarth began to win back the lands of their grandfather. Cadell ap Gruffudd and his brothers Maredudd and Rhys, the future Lord Rhys, were the sons of Gruffudd ap Rhys and Gwenllian, and in 1146, when Rhys was only thirteen, they rode at the head of the armies of the south.[[cite:b3f-lloyd-1146,g2a-dwb-rhys]] That year they took Carmarthen and Llansteffan, and the Welsh became masters of eastern Dyfed.[[cite:b3f-lloyd-1146]]",
        "Then a quarrel broke out among the settlers themselves. William fitz Gerald, son of the famous Nest, fell out with Walter fitz Wizo, and turned to Cadell and his brothers for help. Lloyd wrote that William was ‘half Welshman as he was’.[[cite:cb15-lloyd-1147]] Brut y Tywysogion tells what followed. The brothers raised an army against the castle of Gwys, and when they doubted their own strength they called on Hywel ab Owain Gwynedd, ‘who was the readiest in conflicts, and the wisest in council’.[[cite:ch1-brut-wiston]]",
        "Hywel came south, and ‘all the concerns of the war were executed from his counsel and design’. Every man there strove for glory, the chronicle says, and the castle was overcome through his advice, ‘with extreme emulation and fighting. And from thence Howel returned back victorious.’[[cite:ch1-brut-wiston,g04-bj-1145]] Fenton and Lewis add that the princes used engines to batter the walls and to hurl stones into the castle, and took it only after a hard siege.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]] For Lloyd, the fall of Wiston ‘removed one more obstacle to the spread of Welsh influence in Dyfed’.[[cite:cb15-lloyd-1147]]",
        "The Brut puts these events in 1146, and Cadw and Lloyd date the attack to 1147.[[cite:ch1-brut-wiston,f17b-cadw-wiston,cb15-lloyd-1147]] Either way, it was a victory shared between the two great houses of Wales, the house of Deheubarth and the house of Gwynedd. Hywel ab Owain was not only a soldier. He was the son of Owain Gwynedd, and the Dictionary of Welsh Biography calls him the foremost lyric poet of his day.[[cite:pm-hywel-dwb]]",
        "-> battle-wiston-castle-stormed.html | Wiston Castle stormed, 1147",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, prince and poet",
        "## Hywel Sais, 1193",
        "The Normans and Flemings came back to Wiston, but the sons of the Lord Rhys had not forgotten it. In the years after 1189 Rhys won back castle after castle in the south-west. He took St Clears and gave it to his son Hywel Sais, and in 1192 his son Gruffudd took Llawhaden, the castle of the bishop of St Davids, which opened the way into Deugleddyf.[[cite:cb05-lloyd-1192]]",
        "In 1193 Hywel Sais struck. Lloyd wrote that ‘yet another castle fell into Welsh hands. Hywel Sais surprised Wiston and with it its lord, Philip fitz Wizo, with his family, thus adding Deugleddyf to the regions conquered from the foreigner.’[[cite:cb15-lloyd-1193]] Fenton says that Philip, his wife and their two sons were all taken prisoner.[[cite:cb15-fenton-wiston]] Cadw tells the same story: the second Welsh attack on Wiston was led by Hywel Sais, son of the Lord Rhys, ruler of this part of Wales.[[cite:f17b-cadw-wiston]]",
        "The princes had now won more castles than they could hold. In 1195, on Whit Sunday, a Flemish army took Wiston back, and Deugleddyf returned to its old lords.[[cite:cb15-lloyd-1193]] But the lesson of 1146 and 1193 was plain. The castle of the Flemings stood on land that the princes of Deheubarth still called their own.",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "## Llywelyn Fawr, 1220",
        "The last blow came from the north. By 1220 Llywelyn ab Iorwerth, Llywelyn Fawr, was the leader of all Wales. He complained more than once that the earl’s tenants in Pembrokeshire, regardless of the truce, raided the Welsh of Dyfed, drove off their cattle, burned their churches and carried off captives.[[cite:b3g-lloyd-1220]] In August 1220 he marched south with most of the princes of Wales behind him.[[cite:b3g-brut-1220,b3g-lloyd-1220]]",
        "The Brut gives the days one by one. On the first day Llywelyn took Narberth and threw it down. ‘And the following day he destroyed the castle of Gwys, and burned the town.’ On the third day he burned Haverfordwest up to the castle gate, and in five days he went round Rhos and Daugleddau, and made a truce with the Flemings until the first of May.[[cite:ch1-brut-wiston,b3g-brut-1220]] From the priory of Pill on Milford Haven he threatened Pembroke itself, and its men bought him off with a promise of £100.[[cite:b3g-lloyd-1220]]",
        "Rhys Gryg rode with Llywelyn on that march. The court poet Prydydd y Moch sang of it in an ode to him, and one line has come down to us: ‘Kastell gwis kystyngeist yn gleu’, ‘You boldly brought low the castle of Gwys.’[[cite:b3g-lloyd-1220]] King Henry III wrote to the knights and tenants of Pembroke and told them to help their earl rebuild ‘the castles of Narberth and Wiston which had been destroyed’.[[cite:cb15-laws-wiston]] Cadw notes that a section of the shell keep on the north side is broken down, and that this may be the work of Llywelyn’s attack.[[cite:f17b-cadw-wiston]]",
        "After 1220, Fenton wrote, the castle was never attacked or besieged again, and it was never restored to its former strength.[[cite:cb15-fenton-wiston]]",
        "-> battle-narberth-and-wiston.html | Narberth and Wiston, 1220",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "## The Shell Keep",
        "What stands today is the work of the castle’s later lords. On top of the motte the old timber tower gave way to a shell keep: a ring wall of stone, built round the top of the mound, with rooms set against its inner face. Cadw calls it a later addition to the motte. Its walls still stand up to 13 feet high, unbroken all the way round except for the section to the north.[[cite:f17b-cadw-wiston]]",
        "Edward Laws, the historian of south Pembrokeshire, counted Wiston in the chain of castles that girdled the lower part of the county: Dale, Benton, Haverfordwest, Picton, Wiston, Llawhaden, Narberth, St Clears, Llansteffan and Laugharne. He thought Wiston, or Castle Gwys, was probably an earthwork for much of its life.[[cite:cb15-laws-wiston]] When Fenton came in about 1810 he found ‘very little more than a truncated ruin of the keep’, and old people told him the ruins had looked the same for nearly a century. He thought part of the mansion at Wiston, with its thick walls and an old gateway, might be a relic of the castle, and from the ruined keep he looked north to the mountains.[[cite:cb15-fenton-wiston]]",
        "## Gwgan and the Wogans",
        "The story of Wiston after Llywelyn is a Welsh one. Fenton and Lewis both tell that the daughter and heiress of Sir Philip Gwys married Gwgan ap Bleddyn, a Welshman, and from him came the family of Wogan.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]] Lewis wrote that after this marriage the Welsh left the family in undisturbed possession of the place.[[cite:cb15-lewis-wiston]] The Wogans held Wiston for some five hundred years, until the last of the line died out and Wiston was sold to Lord Cawdor.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]]",
        "They became, in Fenton’s words, men of the greatest eminence in Pembrokeshire and in Ireland. Sir John Wogan was Chief Justice of Ireland in the time of Edward I.[[cite:cb15-fenton-wiston]] In 1507 Sir William Wogan of Wiston rode to Carew among the old friends of Sir Rhys ap Thomas, for the great tournament held there in honour of the patron saint of the Order of the Garter.[[cite:f29a-laws-tournament]]",
        "-> place-carew-castle.html | Carew Castle, where the tournament was held",
        "-> place-picton-castle.html | Picton Castle, the Wogans’ other seat",
        "## The Printer of Wiston",
        "Wiston had one more famous resident. Richard Tottyll, whom Laws called ‘the leading London printer’, kept his shop for forty years at the sign of The Hand and Star in Fleet Street, and sent out seventy-eight works, most of them books of law.[[cite:cb15-laws-tottyll]] In 1562 he published An Abridgement of the Chronicles of England, written by his father-in-law Richard Grafton. In 1583 Tottyll left London and retired to Wiston.[[cite:cb15-laws-tottyll]]",
        "## Colby Moor, 1645",
        "The Civil War came close to Wiston. On his way to the village Fenton passed a wide moor where pieces of armour had been dug up, which local tradition put down to a skirmish between the king’s men and Parliament’s. He doubted the story, because he could find no account of it in the printed news of the day.[[cite:cb15-fenton-wiston]] John Roland Phillips set the record straight. On Friday 1 August 1645 the Royalist commanders Stradling and Egerton drew their forces out onto Colby Moor, and Rowland Laugharne, with about 550 foot, 200 horse and 150 seamen landed at Milford, met them there.[[cite:cb15-phil-colby]]",
        "The fight began about six in the evening and lasted about an hour, and the Royalists broke and fled for Haverfordwest. About 150 were killed and some 700 taken prisoner. Phillips noted that the relics turned up by the plough on the moor, which Fenton had heard of, came from that very fight.[[cite:cb15-phil-colby,f22c-laws-colby]]",
        "-> battle-colby-moor.html | The battle of Colby Moor, 1645",
        "## A Borough With a Mayor",
        "Wiston kept the rank of a borough long after its castle fell. Lewis found that it was a borough by prescription, with no charter left to show. Its mayor was chosen every year by the jury of the court leet, and he was often a poor man, given the office so that he could take the tolls of the October fair, worth eight to twelve pounds a year. For a year after his time he was called alderman.[[cite:cb15-lewis-wiston]]",
        "Small as it was, Wiston helped to choose a member of parliament, with Pembroke and Tenby, and in 1712 the House of Commons confirmed the right of its mayor and burgesses to vote.[[cite:cb15-lewis-wiston,cb15-fenton-wiston]] The church of St Mary, a plain Norman building with a small tower, stands near the old manor house of the Wogans, which in Lewis’s day was a farmhouse.[[cite:cb15-lewis-wiston]]",
        "## The Castle Today",
        "Wiston Castle is cared for by Cadw and is open every day of the year from 10am to 4pm, except over Christmas and on New Year’s Day. Steps with a handrail climb the motte to the shell keep, and Cadw warns that the cattle of the neighbouring farm often roam around the site and that the path can be muddy in wet weather.[[cite:f17b-cadw-wiston]]",
        "From the top of the mound the whole of the old barony lies around. To the west is Haverfordwest, which Llywelyn burned to its castle gate; to the east are Narberth and Llawhaden, taken by the princes of the south; and far to the north rise the hills from which the princes came.[[cite:b3g-brut-1220,cb05-lloyd-1192,cb15-fenton-wiston]] On the north the shell keep is still broken, the stretch that Cadw links with Llywelyn Fawr’s attack of 1220.[[cite:f17b-cadw-wiston]]",
        "## More to Read",
        "-> town-haverfordwest.html | Haverfordwest",
        "-> place-llawhaden-castle.html | Llawhaden Castle",
        "-> person-gwenllian.html | Gwenllian, mother of the princes of 1146",
    ],
    cy=[
        "Saif Castell Cas-wis ar dwmpath crwn gwyrdd wrth ymyl pentref Cas-wis, yng nghanol Sir Benfro, tua phum milltir i’r dwyrain-gogledd-ddwyrain o Hwlffordd. Mae Cadw yn ei gyfrif yn un o’r cestyll mwnt a beili sydd wedi’u cadw orau yng Nghymru, ac ar ben ei fwnt mae cylch gorthwr cragen o gerrig yn dal i sefyll hyd at 13 troedfedd o uchder.[[cite:f17b-cadw-wiston,cb15-lewis-wiston]] Lle bach yw hwn â stori fawr. Deirgwaith mewn saith deg pum mlynedd daeth tywysogion Cymru i’r castell hwn a’i gipio: meibion Gruffudd ap Rhys gyda Hywel ab Owain Gwynedd yn 1146, Hywel Sais, mab yr Arglwydd Rhys, yn 1193, a Llywelyn Fawr yn 1220.[[cite:f17b-cadw-wiston,ch1-brut-wiston,cb15-lloyd-1193]]",
        "|| Saif | Ar dwmpath yng Nghas-wis, tua phum milltir i’r dwyrain-gogledd-ddwyrain o Hwlffordd[[cite:cb15-lewis-wiston]]",
        "|| Codwyd | Yn gynnar yn yr 1100au, gan Ffleming o’r enw Wizo[[cite:cb15-lloyd-wizo,f17b-cadw-wiston]]",
        "|| Enw Cymraeg | Castell Gwys, ar ôl ei arglwydd cyntaf[[cite:cb15-lloyd-wizo,cb15-lewis-wiston]]",
        "|| Cipiwyd gan y tywysogion | 1146, 1193 a 1220[[cite:ch1-brut-wiston,cb15-lloyd-1193,b3g-brut-1220]]",
        "|| Heddiw | Mwnt a beili â gorthwr cragen o gerrig, yng ngofal Cadw[[cite:f17b-cadw-wiston]]",
        "## Y Tir Rhwng y Ddwy Gleddau",
        "Safai Cas-wis ar ben Daugleddau, y tir rhwng y ddwy afon Cleddau, sy’n llifo i lawr o fryniau’r gogledd i gyfarfod yn Aberdaugleddau.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]] Roedd pobl wedi dal y tir hwn ymhell cyn unrhyw gastell. Cloddiwyd caer Rufeinig yng Nghas-wis yn 2013, ac am flynyddoedd hi oedd yr unig gaer Rufeinig y gwyddid amdani yn Sir Benfro, nes cael hyd i un arall o’r un ffurf a maint yn 2024.[[cite:cf-irishtimes]] Felly roedd y grib lle saif Cas-wis eisoes yn lle i ddal y wlad ohono, fwy na mil o flynyddoedd cyn codi’r castell.",
        "Yn hen deyrnas Deheubarth roedd hyn yn rhan o Ddyfed. Ei brenin olaf cyn dyfodiad y Normaniaid oedd Rhys ap Tewdwr, a phan laddwyd ef ger Aberhonddu yn 1093 gwthiodd y goresgynwyr tua’r gorllewin i’w diroedd. Yr un flwyddyn gosododd Arnulf o Drefaldwyn ei ganolfan ym Mhenfro, ac ni syrthiodd y castell yno erioed i’r Cymry.[[cite:g11-lloyd-struggle]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin olaf Deheubarth gyfan",
        "## Wizo’r Ffleming",
        "Yn y blynyddoedd wedi 1100 gosododd y Brenin Harri I ymsefydlwyr o Fflandrys yn ne-orllewin Cymru. Dilynodd J. E. Lloyd y croniclwyr lleol wrth osod eu dyfodiad yn 1108. Syrthiodd Daugleddau, neu Ddeugleddyf, ‘yn bennaf i ddwylo Ffleming o’r enw Wizo, a gododd gastell Cas-wis, a adwaenid gan y Cymry fel Castell Gwis, a’i fab Walter a’i dilynodd yno’.[[cite:cb15-lloyd-wizo]] Cadwodd y castell a’r pentref ei enw. Ystyr Wiston yw ‘tref Wizo’, a’i enw ef yw’r enw Cymraeg, Castell Gwys, hefyd.[[cite:cb15-lewis-wiston,cb15-fenton-wiston]]",
        "Mwnt a beili oedd castell Wizo: twmpath o bridd, â thŵr pren ar ei ben, a buarth oddi tano wedi’i gau gan glawdd a ffos. Cred Cadw mai Wizo ei hun a’i cododd, mae’n debyg.[[cite:f17b-cadw-wiston]] Daeth yr eglwys yn gynnar hefyd. Cyn 1115 ysgrifennodd yr Esgob Wilfrid o Dyddewi at abad Sant Pedr yng Nghaerloyw ac addo gwarchod yr hawliau a enillodd yr abaty yn eglwys Cas-wis.[[cite:cb15-lloyd-wizo]] Erbyn 1130 roedd Walter fab Wizo yn talu arian i drysorfa’r brenin fel arglwydd Deugleddyf, ac yn Rhôl y Pib y flwyddyn honno y mae ei enw i’w weld.[[cite:cb15-lloyd-wizo]]",
        "Am rodd y cofir Walter yn bennaf. Ar lannau’r Gleddau Ddu sefydlodd dŷ Marchogion yr Ysbyty yn Slebets. Ymhen amser bu tywysogion Cymru yn hael wrtho hefyd, a rhoddodd yr Arglwydd Rhys ei hun roddion i farchogion Slebets.[[cite:cb15-lloyd-1193]]",
        "## Gwarchae 1146",
        "Yn yr 1140au dechreuodd tywysogion ifanc Deheubarth ennill tiroedd eu taid yn ôl. Meibion Gruffudd ap Rhys a Gwenllian oedd Cadell ap Gruffudd a’i frodyr Maredudd a Rhys, yr Arglwydd Rhys wedyn, ac yn 1146, pan nad oedd Rhys ond tair ar ddeg oed, roeddent yn arwain byddinoedd y de.[[cite:b3f-lloyd-1146,g2a-dwb-rhys]] Y flwyddyn honno cipiwyd Caerfyrddin a Llansteffan, ac aeth y Cymry’n feistri ar ddwyrain Dyfed.[[cite:b3f-lloyd-1146]]",
        "Yna torrodd ffrae allan ymhlith yr ymsefydlwyr eu hunain. Cwerylodd William fab Gerallt, mab Nest enwog, â Walter fab Wizo, a throi at Gadell a’i frodyr am help. Ysgrifennodd Lloyd fod William yn ‘hanner Cymro fel yr oedd’.[[cite:cb15-lloyd-1147]] Mae Brut y Tywysogion yn adrodd beth ddigwyddodd wedyn. Cododd y brodyr fyddin yn erbyn castell Gwys, a phan amheuent eu nerth eu hunain galwasant ar Hywel ab Owain Gwynedd, ‘y parotaf mewn brwydr, a’r doethaf mewn cyngor’.[[cite:ch1-brut-wiston]]",
        "Daeth Hywel tua’r de, a ‘gwnaed holl orchwylion y rhyfel o’i gyngor a’i gynllun ef’. Ymdrechai pob dyn yno am fri, medd y cronicl, a gorchfygwyd y castell drwy ei gyngor ef, ‘ag ymgiprys ac ymladd enbyd. Ac oddi yno dychwelodd Hywel yn fuddugol.’[[cite:ch1-brut-wiston,g04-bj-1145]] Ychwanega Fenton a Lewis i’r tywysogion ddefnyddio peiriannau i hyrddio’r muriau ac i daflu cerrig i’r castell, a’i gipio dim ond ar ôl gwarchae caled.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]] I Lloyd, ‘symudodd’ cwymp Cas-wis ‘un rhwystr arall i ledu dylanwad Cymreig yn Nyfed’.[[cite:cb15-lloyd-1147]]",
        "Mae’r Brut yn gosod y digwyddiadau hyn yn 1146, a Cadw a Lloyd yn dyddio’r ymosodiad i 1147.[[cite:ch1-brut-wiston,f17b-cadw-wiston,cb15-lloyd-1147]] Y naill ffordd neu’r llall, buddugoliaeth oedd hi a rannwyd rhwng dau dŷ mawr Cymru, tŷ Deheubarth a thŷ Gwynedd. Nid milwr yn unig oedd Hywel ab Owain. Mab Owain Gwynedd oedd ef, ac mae’r Bywgraffiadur Cymreig yn ei alw’n brif fardd telynegol ei ddydd.[[cite:pm-hywel-dwb]]",
        "-> battle-wiston-castle-stormed.html | Cipio castell Cas-wis, 1147",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, tywysog a bardd",
        "## Hywel Sais, 1193",
        "Daeth y Normaniaid a’r Ffleminiaid yn ôl i Gas-wis, ond nid oedd meibion yr Arglwydd Rhys wedi ei anghofio. Yn y blynyddoedd wedi 1189 enillodd Rhys gastell ar ôl castell yn ôl yn y de-orllewin. Cipiodd Sanclêr a’i roi i’w fab Hywel Sais, ac yn 1192 cipiodd ei fab Gruffudd Lanhuadain, castell esgob Tyddewi, a agorodd y ffordd i Ddeugleddyf.[[cite:cb05-lloyd-1192]]",
        "Yn 1193 trawodd Hywel Sais. Ysgrifennodd Lloyd ‘syrthiodd castell arall eto i ddwylo’r Cymry. Daeth Hywel Sais yn ddirybudd ar Gas-wis a chipio gydag ef ei arglwydd, Philip fab Wizo, a’i deulu, gan ychwanegu Deugleddyf at y tiroedd a enillwyd oddi ar yr estron.’[[cite:cb15-lloyd-1193]] Dywed Fenton i Philip, ei wraig a’u dau fab i gyd gael eu cymryd yn garcharorion.[[cite:cb15-fenton-wiston]] Mae Cadw yn adrodd yr un hanes: Hywel Sais, mab yr Arglwydd Rhys, rheolwr y rhan hon o Gymru, a arweiniodd ail ymosodiad y Cymry ar Gas-wis.[[cite:f17b-cadw-wiston]]",
        "Roedd y tywysogion bellach wedi ennill mwy o gestyll nag y gallent eu dal. Yn 1195, ar Sul y Pentecost, cipiodd byddin o Ffleminiaid Gas-wis yn ôl, a dychwelodd Deugleddyf at ei hen arglwyddi.[[cite:cb15-lloyd-1193]] Ond roedd gwers 1146 a 1193 yn glir. Safai castell y Ffleminiaid ar dir yr oedd tywysogion Deheubarth yn dal i’w alw’n eiddo iddynt hwy.",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "## Llywelyn Fawr, 1220",
        "O’r gogledd y daeth yr ergyd olaf. Erbyn 1220 Llywelyn ab Iorwerth, Llywelyn Fawr, oedd arweinydd Cymru gyfan. Cwynodd fwy nag unwaith fod deiliaid yr iarll yn Sir Benfro, er gwaethaf y cadoediad, yn ymosod ar Gymry Dyfed, yn dwyn eu gwartheg, yn llosgi eu heglwysi ac yn cipio caethion.[[cite:b3g-lloyd-1220]] Ym mis Awst 1220 gorymdeithiodd tua’r de a’r rhan fwyaf o dywysogion Cymru y tu ôl iddo.[[cite:b3g-brut-1220,b3g-lloyd-1220]]",
        "Mae’r Brut yn rhoi’r dyddiau fesul un. Ar y dydd cyntaf cipiodd Llywelyn Arberth a’i fwrw i lawr. ‘A thrannoeth dinistriodd gastell Gwys, a llosgi’r dref.’ Ar y trydydd dydd llosgodd Hwlffordd hyd at borth y castell, ac mewn pum diwrnod aeth o amgylch Rhos a Daugleddau, a gwneud cadoediad â’r Ffleminiaid hyd y cyntaf o Fai.[[cite:ch1-brut-wiston,b3g-brut-1220]] O briordy Pill ar Aberdaugleddau bygythiodd Benfro ei hun, a phrynodd ei gwŷr ef i ffwrdd ag addewid o £100.[[cite:b3g-lloyd-1220]]",
        "Marchogodd Rhys Gryg gyda Llywelyn ar y daith honno. Canodd y bardd llys Prydydd y Moch amdani mewn awdl iddo, a daeth un llinell i lawr atom: ‘Kastell gwis kystyngeist yn gleu’, ‘Darostyngaist gastell Gwys yn ddewr.’[[cite:b3g-lloyd-1220]] Ysgrifennodd y Brenin Harri III at farchogion a deiliaid Penfro a dweud wrthynt am helpu eu hiarll i ailgodi ‘cestyll Arberth a Chas-wis a ddinistriwyd’.[[cite:cb15-laws-wiston]] Noda Cadw fod darn o’r gorthwr cragen ar yr ochr ogleddol wedi’i dorri i lawr, ac y gall hyn fod yn waith ymosodiad Llywelyn.[[cite:f17b-cadw-wiston]]",
        "Wedi 1220, ysgrifennodd Fenton, ni ymosodwyd ar y castell na gwarchae arno byth eto, ac ni adferwyd ei hen gryfder iddo.[[cite:cb15-fenton-wiston]]",
        "-> battle-narberth-and-wiston.html | Arberth a Chas-wis, 1220",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "## Y Gorthwr Cragen",
        "Gwaith arglwyddi diweddarach y castell yw’r hyn sy’n sefyll heddiw. Ar ben y mwnt rhoddodd yr hen dŵr pren le i orthwr cragen: mur crwn o gerrig, wedi’i godi o amgylch pen y twmpath, ag ystafelloedd yn erbyn ei wyneb mewnol. Mae Cadw yn ei alw’n ychwanegiad diweddarach at y mwnt. Mae ei furiau’n dal i sefyll hyd at 13 troedfedd o uchder, yn gyfan yr holl ffordd o amgylch ond am y darn i’r gogledd.[[cite:f17b-cadw-wiston]]",
        "Cyfrifodd Edward Laws, hanesydd de Sir Benfro, Gas-wis yn y gadwyn o gestyll a amgylchynai ran isaf y sir: Dale, Benton, Hwlffordd, Picton, Cas-wis, Llanhuadain, Arberth, Sanclêr, Llansteffan a Thalacharn. Credai mai gwrthglawdd oedd Cas-wis, neu Gastell Gwys, am ran helaeth o’i oes.[[cite:cb15-laws-wiston]] Pan ddaeth Fenton tua 1810 cafodd ‘fawr mwy nag adfail cwta o’r gorthwr’, a dywedodd hen bobl wrtho fod yr adfeilion yr un fath ers bron i ganrif. Credai y gallai rhan o’r plasty yng Nghas-wis, â’i furiau trwchus a hen borth, fod yn weddill o’r castell, ac o’r gorthwr adfeiliedig edrychodd tua’r gogledd at y mynyddoedd.[[cite:cb15-fenton-wiston]]",
        "## Gwgan a Theulu Wogan",
        "Stori Gymreig yw hanes Cas-wis wedi Llywelyn. Dywed Fenton a Lewis ill dau i ferch ac aeres Syr Philip Gwys briodi Gwgan ap Bleddyn, Cymro, ac ohono ef y daeth teulu Wogan.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]] Ysgrifennodd Lewis i’r Cymry, wedi’r briodas hon, adael y teulu mewn heddwch yn y lle.[[cite:cb15-lewis-wiston]] Daliodd teulu Wogan Gas-wis am ryw bum can mlynedd, nes i’r olaf o’r llinach farw a gwerthu Cas-wis i’r Arglwydd Cawdor.[[cite:cb15-fenton-wiston,cb15-lewis-wiston]]",
        "Aethant, yng ngeiriau Fenton, yn wŷr o’r bri mwyaf yn Sir Benfro ac yn Iwerddon. Roedd Syr John Wogan yn Brif Ustus Iwerddon yn amser Edward I.[[cite:cb15-fenton-wiston]] Yn 1507 marchogodd Syr William Wogan o Gas-wis i Gaeriw ymhlith hen gyfeillion Syr Rhys ap Thomas, i’r twrnamaint mawr a gynhaliwyd yno er anrhydedd nawddsant Urdd y Gardas.[[cite:f29a-laws-tournament]]",
        "-> place-carew-castle.html | Castell Caeriw, lle cynhaliwyd y twrnamaint",
        "-> place-picton-castle.html | Castell Picton, plasty arall teulu Wogan",
        "## Argraffydd Cas-wis",
        "Roedd gan Gas-wis un preswylydd enwog arall. Cadwodd Richard Tottyll, a alwyd gan Laws yn ‘brif argraffydd Llundain’, ei siop am ddeugain mlynedd dan arwydd The Hand and Star yn Fleet Street, a chyhoeddi saith deg wyth o weithiau, y rhan fwyaf yn llyfrau cyfraith.[[cite:cb15-laws-tottyll]] Yn 1562 cyhoeddodd An Abridgement of the Chronicles of England, gwaith ei dad-yng-nghyfraith Richard Grafton. Yn 1583 gadawodd Tottyll Lundain ac ymddeol i Gas-wis.[[cite:cb15-laws-tottyll]]",
        "## Rhos Colby, 1645",
        "Daeth y Rhyfel Cartref yn agos at Gas-wis. Ar ei ffordd i’r pentref aeth Fenton heibio i rostir llydan lle cloddiwyd darnau o arfwisg, a briodolai traddodiad lleol i ysgarmes rhwng gwŷr y brenin a gwŷr y Senedd. Amheuai’r stori, am na allai gael hyd i unrhyw hanes amdani yn newyddion printiedig y dydd.[[cite:cb15-fenton-wiston]] Unionodd John Roland Phillips y cofnod. Ddydd Gwener 1 Awst 1645 tynnodd arweinwyr y Brenhinwyr, Stradling ac Egerton, eu lluoedd allan i Ros Colby, ac aeth Rowland Laugharne, â thua 550 o wŷr traed, 200 o farchogion a 150 o forwyr a laniwyd yn Aberdaugleddau, i’w cyfarfod yno.[[cite:cb15-phil-colby]]",
        "Dechreuodd yr ymladd tua chwech yr hwyr a pharhau am ryw awr, a thorrodd y Brenhinwyr a ffoi am Hwlffordd. Lladdwyd tua 150 a chymryd rhyw 700 yn garcharorion. Nododd Phillips mai o’r union frwydr honno y daeth y creiriau a drowyd i fyny gan yr aradr ar y rhos, y clywsai Fenton amdanynt.[[cite:cb15-phil-colby,f22c-laws-colby]]",
        "-> battle-colby-moor.html | Brwydr Rhos Colby, 1645",
        "## Bwrdeistref â Maer",
        "Cadwodd Cas-wis statws bwrdeistref ymhell wedi i’w gastell syrthio. Cafodd Lewis mai bwrdeistref drwy arfer ydoedd, heb siarter ar ôl i’w dangos. Dewisid ei maer bob blwyddyn gan reithgor y llys lit, ac yn aml dyn tlawd ydoedd, a gâi’r swydd er mwyn iddo gymryd tollau ffair mis Hydref, gwerth wyth i ddeuddeg punt y flwyddyn. Am flwyddyn wedi ei dymor fe’i gelwid yn henadur.[[cite:cb15-lewis-wiston]]",
        "Er mor fach ydoedd, helpai Cas-wis i ddewis aelod seneddol, gyda Phenfro a Dinbych-y-pysgod, ac yn 1712 cadarnhaodd Tŷ’r Cyffredin hawl ei maer a’i bwrdeisiaid i bleidleisio.[[cite:cb15-lewis-wiston,cb15-fenton-wiston]] Saif eglwys y Santes Fair, adeilad Normanaidd plaen â thŵr bychan, ger hen faenordy teulu Wogan, a oedd yn ffermdy yn amser Lewis.[[cite:cb15-lewis-wiston]]",
        "## Y Castell Heddiw",
        "Mae Castell Cas-wis yng ngofal Cadw ac ar agor bob dydd o’r flwyddyn o 10am hyd 4pm, ac eithrio dros y Nadolig ac ar Ddydd Calan. Mae grisiau â chanllaw yn dringo’r mwnt at y gorthwr cragen, ac mae Cadw yn rhybuddio bod gwartheg y fferm gyfagos yn aml yn crwydro o amgylch y safle a bod y llwybr yn gallu bod yn fwdlyd mewn tywydd gwlyb.[[cite:f17b-cadw-wiston]]",
        "O ben y twmpath mae’r hen farwniaeth i gyd o’ch cwmpas. I’r gorllewin mae Hwlffordd, a losgodd Llywelyn hyd at borth ei chastell; i’r dwyrain mae Arberth a Llanhuadain, a gipiwyd gan dywysogion y de; ac ymhell i’r gogledd cyfyd y bryniau y daeth y tywysogion ohonynt.[[cite:b3g-brut-1220,cb05-lloyd-1192,cb15-fenton-wiston]] Ar y gogledd mae’r gorthwr cragen wedi’i dorri o hyd, y darn y mae Cadw yn ei gysylltu ag ymosodiad Llywelyn Fawr yn 1220.[[cite:f17b-cadw-wiston]]",
        "## Rhagor i’w Ddarllen",
        "-> town-haverfordwest.html | Hwlffordd",
        "-> place-llawhaden-castle.html | Castell Llanhuadain",
        "-> person-gwenllian.html | Gwenllian, mam tywysogion 1146",
    ],
)

LONG["aberdyfi-castle"] = dict(
    en=[
        "In 1156 the Lord Rhys, prince of Deheubarth, built a castle at the mouth of the Dyfi, the river that divides the north of Wales from the south. Brut y Tywysogion records that he came with an army as far as Aberdyfi to face Owain Gwynedd, ‘and it was not long afterwards before he made a castle there’.[[cite:f13c-brut-1154,ch2-brut-1155]] J. E. Lloyd placed it, probably, at Tomen Las, the Green Mound, near Glandyfi on the south side of the river, where an ancient ford crossed the Dyfi.[[cite:cb15-lloyd-tomenlas]] Sixty years later, on this same shore, Llywelyn Fawr called the princes of Wales together at Aberdyfi for the council of 1216.[[cite:g04-bj-1216,f2c-lloyd2-aberdyfi]]",
        "|| Stands | Probably Tomen Las, the Green Mound, near Glandyfi, beside an old ford of the Dyfi[[cite:cb15-lloyd-tomenlas]]",
        "|| Built | 1156 (1155 in the Brut), by the Lord Rhys[[cite:cb15-lloyd-tomenlas,ch2-brut-1155]]",
        "|| Built against | Owain Gwynedd, Rhys’s uncle, who threatened Ceredigion[[cite:f13c-brut-1154,cb15-lloyd-tomenlas]]",
        "|| Held for the Clares | 1158, by Earl Roger of Hertford[[cite:g1b-ein-lloyd506,ch2-brut-1157]]",
        "|| Nearby | Aberdyfi, where the princes met in council in 1216[[cite:g04-bj-1216,f2c-lloyd2-aberdyfi]]",
        "## The River Between North and South",
        "The Dyfi was a border long before any castle stood beside it. To its north lay Meirionnydd, whose land ran from the Dyfi estuary to the Mawddach, and which by the 1130s was held by the princes of Gwynedd.[[cite:f23c-lloyd1-meirion,cb15-lloyd-ship]] To its south lay Ceredigion, which had once belonged to Deheubarth, and Penweddig, its northernmost cantref, came right down to the river.[[cite:cb15-lloyd-tomenlas]] A ruler who held a crossing of the Dyfi held the road between the two halves of Wales.",
        "The princes of Gwynedd crossed it more than once. In 1136, when the Norman lord of Ceredigion had been killed, Owain Gwynedd and his brother Cadwaladr were already established in Meirionnydd on the northern side of the estuary, and from there they made ready to march into Ceredigion.[[cite:cb15-lloyd-ship]]",
        "That is why the river comes again and again into the story of the princes. In 1188, when Archbishop Baldwin and Gerald of Wales travelled through Wales, the Lord Rhys met them at Cardigan and rode with them all the way north, until at the passage of the Dyfi they left his lands behind.[[cite:f13a-lloyd-1188]] The ford at Tomen Las and the harbour at Aberdyfi were the doors between the two kingdoms.",
        "The country on the south bank was rich. Samuel Lewis, writing in 1849, described the township there as well wooded, with fine views of the estuary. Its chief house, Glandyfi, looked out over the Vale of Dyfi to the sea, and the river could carry ships of three hundred tons up as far as the Garreg.[[cite:cb15-lewis-glandyfi]] Silver from the royal mines of Cardiganshire was once smelted and refined here, at the mills the people called the ‘Silver-mills’, and lead ore and bark went out by ship while timber, coal and limestone came in.[[cite:cb15-lewis-glandyfi]]",
        "## Old Stories of the Estuary",
        "The mouth of the Dyfi has old stories of its own. Welsh tradition held that Gwyddno Garanhir had a weir on the strand between the Dyfi and Aberystwyth, which once a year gave a wonderful harvest of fish.[[cite:lg3-wcd-taliesin]] Out in the bay, the old story says, lies Cantre’r Gwaelod, the Lowland Hundred, drowned when the sluice gates of its sea wall were left open; its church bells are said to be heard at Aberdyfi, and the first written account of it is the poem ‘Boddi Maes Gwyddno’ in the Black Book of Carmarthen.[[cite:g44-rcahmw-cantre]]",
        "## A Hiding Place in the Estuary",
        "The princes knew the estuary as a refuge as well as a border. In the troubled years of Henry I, when the king’s allies harried Ceredigion, Cadwgan ap Bleddyn and his son Owain fled to the Dyfi. Lloyd writes that they ‘found a hiding-place from the storm in an Irish merchant-vessel which was anchored in the estuary of the Dovey’.[[cite:cb15-lloyd-ship]] The chronicle says that Cadwgan and Owain escaped in a ship at Aberdyfi.[[cite:b3e-brut-1106]] At the first chance Owain crossed the sea to the court of King Muirchertach in Ireland, where the princes of Wales were always welcome.[[cite:cb15-lloyd-ship]]",
        "## A Meeting Place of Princes",
        "Aberdyfi was a place for councils long before 1216. In 1140, when a new bishop of Bangor had sworn fealty to King Stephen and submitted to Canterbury, Owain Gwynedd and his brother Cadwaladr wrote to Bishop Bernard of St Davids and asked him to meet them at Aberdyfi on 1 November, and to bring the young Anarawd of South Wales. No one knows whether the meeting took place, but Lloyd thought it mattered that the princes had raised the question at all.[[cite:f13a-lloyd-1140]] It was natural to choose Aberdyfi. It stood on the very edge of Gwynedd, halfway between the princes of the north and the princes of the south.",
        "## The Rise of the Lord Rhys",
        "Rhys ap Gruffudd was the younger son of Gruffudd ap Rhys and Gwenllian, daughter of Gruffudd ap Cynan of Gwynedd. He was about four when his father died, and at thirteen he was already fighting beside his brothers.[[cite:g2a-dwb-rhys]] In the next ten years the old kingdom of Deheubarth was rebuilt. The Clares were driven from Ceredigion, and by about 1153 Maredudd and Rhys held the whole of Penweddig, so that Ceredigion was once again joined to the crown of Deheubarth.[[cite:pm-rhys-dwb,cb15-lloyd-tomenlas]]",
        "Then in 1155 Maredudd died, at only twenty-five. The Brut calls him ‘the king of Ceredigion and the Vale of Tywi and Dyved’, ‘a man who was extremely compassionate to the poor, and of noble prowess against his enemies, and rich in righteousness’.[[cite:f13c-brut-1154]] Lloyd wrote that he had lived long enough to win a name for valour, wisdom, justice and mercy. Rhys, still a young man, was left sole ruler of Deheubarth.[[cite:cb15-lloyd-tomenlas,g07-dwb-rhys]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "## Rhys Builds at Aberdyfi",
        "The threat came from the north, from Rhys’s own uncle. When Rhys heard that Owain Gwynedd was leading an army towards Ceredigion, he gathered his own army without delay and came as far as Aberdyfi, ready to give battle.[[cite:f13c-brut-1154,g04-bj-1155]] The chronicle says that ‘it was not long afterwards before he made a castle there’.[[cite:f13c-brut-1154,g50-brut-rhys]]",
        "Lloyd read the story as a clever stroke. ‘There was, indeed, some talk of an invasion by Owain Gwynedd in 1156,’ he wrote, ‘but Rhys forestalled matters by building a castle at the mouth of the Dovey, probably at Tomen Las (Green Mound), near Glandovey, where there is an ancient ford across the river, and thus warded off the threatened blow.’[[cite:cb15-lloyd-tomenlas]] No battle was fought. The castle on the ford did its work by standing there.",
        "It was the first castle the young prince is known to have raised, and it shows the kind of ruler he would become. Rhys did not wait for an enemy to cross into his lands. He went to the border, chose the place where the road crossed the river, and built.[[cite:cb15-lloyd-tomenlas,ch2-brut-1155]] Owain Gwynedd was the greatest prince of his day, and in 1157 he faced King Henry II himself at Basingwerk.[[cite:g04-bj-1155]] Yet he did not come south across the Dyfi.",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "## Henry II and Earl Roger",
        "The danger, when it came, came from England. In 1157, after the other princes had made peace with Henry II, the Brut says, ‘Rhys, son of Gruffudd, alone prepared to wage war with him’, and gathered all his people and their goods into the woods of the Vale of Tywi.[[cite:ch2-brut-1157]] In the end he was persuaded to make peace. He was promised the Cantref Mawr and another cantref ‘whole and not scattered’, but the king gave him pieces of land scattered among the barons. ‘And though Rhys understood that deceit, he accepted those portions, and held them peaceably.’[[cite:ch2-brut-1157]]",
        "At the beginning of June 1158 Earl Roger of Hertford, of the house of Clare, came to Ceredigion to claim his father’s inheritance after twenty-two years. He garrisoned the castles so lately held by Rhys, at Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth and Llanrhystud.[[cite:g1b-ein-lloyd506,ch2-brut-1157]] So the castle the Lord Rhys had built on the Dyfi passed for a time into the hands of the Clares.",
        "The Welsh did not accept it quietly. Rhys’s nephew Einion ab Anarawd destroyed Castell Hywel and slew its garrison, and Rhys himself took up arms against Walter Clifford and Earl Roger.[[cite:g1b-ein-lloyd506]] In 1164 he entered Ceredigion and laid it waste until little but the town and castle of Cardigan was left in English hands.[[cite:ay-lloyd-1164]] In the great rising of 1164 and 1165 he took Ceredigion and Emlyn, with the castles of Cardigan and Cilgerran, and he held them for the rest of his life.[[cite:g07-dwb-rhys]] From then on the whole south bank of the Dyfi, with the ford at Tomen Las, was his once more.",
        "-> place-cardigan.html | Cardigan, the Lord Rhys’s chief castle",
        "## The Council of Aberdyfi, 1216",
        "Aberdyfi’s greatest day came sixty years after the castle was built. In the winter of 1215 Llywelyn ab Iorwerth, Llywelyn Fawr, led an army drawn from every Welsh state that still kept its freedom into the south. Lloyd called it ‘the first occasion on which he had led the whole chieftaincy of Wales to battle’. Carmarthen fell in five days, and Kidwelly, Llansteffan, St Clears, Laugharne, Narberth, Newport, Cardigan and Cilgerran followed.[[cite:b3g-lloyd-1215]] The chronicler remembered that march for its gentle peace, and for winter weather so fair that no one had ever seen or heard of the like: ‘a araf hedwch, a thegwch hinon y gayaf’.[[cite:hw5-bj-1215]]",
        "Early in 1216 Llywelyn called the princes to Aberdyfi. The sharing of the south was made, the Brut says, ‘in the presence of Llywelyn, son of Iorwerth, when all the Welsh princes, for the most part, and all the wise men of Gwynedd were summoned thither’.[[cite:g07-brut-1216,g04-bj-1216]] Before them the heirs of the Lord Rhys had the lands of Deheubarth measured out among them. Maelgwn ap Rhys had three cantrefi of Dyfed with Cilgerran, Llandovery with two commotes, and two commotes of Ceredigion. Rhys Gryg had Cantref Mawr and Cantref Bychan, with Kidwelly and Carnwyllion. The young sons of Gruffudd ap Rhys, Rhys Ieuanc and Owain, had Cardigan castle, the castle of Nant yr Arian and three cantrefi of Ceredigion.[[cite:f2c-lloyd2-aberdyfi,g04-bj-1216]]",
        "The chronicle’s own word for it was cyfran, a share of land, the old Welsh way of dividing an inheritance among the heirs.[[cite:hw5-bj-1215]] Most striking of all, Llywelyn took nothing for himself. Lloyd wrote that he ‘wisely took no share for himself, but which gave him the more valuable status of overlord over the sons and grandsons of the Lord Rhys’, and he called the gathering ‘virtually a Welsh parliament, the first of its kind’.[[cite:td2611d-lloyd-aberdyfi]] The justice of the sharing was shown by how long it lasted: its results were not changed in Llywelyn’s lifetime.[[cite:g81-lloyd-aberdyfi]]",
        "The princes did homage to Llywelyn at Aberdyfi, and the Dictionary of Welsh Biography says that after 1216 his position was never seriously threatened.[[cite:me-llew-dwb]] It was fitting that the meeting was held here. On the shore where the Lord Rhys had once built a castle to keep Gwynedd out of the south, his sons and grandsons now stood before the prince of Gwynedd as friends, and Wales began to act as one.[[cite:ch2-brut-1155,me-llew-dwb]]",
        "The men who shared the land at Aberdyfi stayed loyal to the prince who had shared it. Maelgwn ap Rhys, who had taken the cross when Gerald of Wales toured the country in 1188, held his lands until his death in 1230, and was buried at Strata Florida, the abbey of his father.[[cite:pm-maelgwn-dwb]] Rhys Gryg, a man of great physical bravery, stood by Llywelyn from 1215 to the end of his life. He died at Llandeilo Fawr in 1234 and was buried at St Davids, near the grave of his father the Lord Rhys.[[cite:g05-dwb-rhysgryg,g04-bj-1234]]",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Aberdyfi in Later Years",
        "The Dyfi stayed at the heart of Welsh history. In the spring of 1406 Owain Glyndŵr kept his headquarters at Machynlleth, at the head of the estuary, and from Pennal, about four miles away, he sent his famous letter to the King of France.[[cite:wi-brad-pennal]] In it he asked for St Davids to be the seat of an archbishop of Wales, for Welsh-speaking clergy, and for two universities, one in the north and one in the south.[[cite:g1a-ogs-pennal]]",
        "Aberdyfi itself grew into a little port and bathing place. In Lewis’s day it brought in coal, culm, groceries, limestone, bricks and timber, and the ride along the sands to Tywyn at low water was ‘extremely delightful’.[[cite:f13a-lewis-aberdyfi]] In 1785 Charles Dibdin wrote the song The Bells of Aberdovey, about the drowned bells of Cantre’r Gwaelod, and today a Time and Tide Bell hangs beneath the jetty.[[cite:g05-countryfile-aberdovey]]",
        "-> event-the-pennal-letter.html | The Pennal Letter, 1406",
        "-> place-pennal.html | Pennal",
        "## Finding the Castle",
        "The castle of the Lord Rhys is not a ruin of towers and walls. The chronicle calls it simply a castle, built quickly in the face of an army, and Lloyd’s name for its site, Tomen Las, means the Green Mound.[[cite:f13c-brut-1154,cb15-lloyd-tomenlas]] It stands on the south bank of the Dyfi near Glandyfi, in the township that Lewis described on the road from Aberystwyth to Machynlleth.[[cite:cb15-lloyd-tomenlas,cb15-lewis-glandyfi]]",
        "From there the view runs down the estuary to Aberdyfi and the open sea. It is the same view the young Lord Rhys had in 1156, when he stood at the ford with his army and his new castle, and waited for the prince of Gwynedd to come.[[cite:cb15-lloyd-tomenlas,f13c-brut-1154]]",
        "## More to Read",
        "-> town-machynlleth.html | Machynlleth",
        "-> place-cardigan.html | Cardigan",
        "-> battle-llywelyns-march-on-the-south.html | Llywelyn’s march on the south, 1215",
    ],
    cy=[
        "Yn 1156 cododd yr Arglwydd Rhys, tywysog Deheubarth, gastell yn aber Dyfi, yr afon sy’n rhannu gogledd Cymru oddi wrth y de. Mae Brut y Tywysogion yn cofnodi iddo ddod â byddin hyd Aberdyfi i wynebu Owain Gwynedd, ‘ac nid hir wedyn y gwnaeth gastell yno’.[[cite:f13c-brut-1154,ch2-brut-1155]] Gosododd J. E. Lloyd ef, mae’n debyg, yn Nhomen Las, y Domen Las, ger Glandyfi ar ochr ddeheuol yr afon, lle croesai rhyd hynafol afon Dyfi.[[cite:cb15-lloyd-tomenlas]] Drigain mlynedd yn ddiweddarach, ar yr un lan, galwodd Llywelyn Fawr dywysogion Cymru ynghyd yn Aberdyfi i gyngor 1216.[[cite:g04-bj-1216,f2c-lloyd2-aberdyfi]]",
        "|| Saif | Yn Nhomen Las, y Domen Las, ger Glandyfi mae’n debyg, wrth hen ryd ar afon Dyfi[[cite:cb15-lloyd-tomenlas]]",
        "|| Codwyd | 1156 (1155 yn y Brut), gan yr Arglwydd Rhys[[cite:cb15-lloyd-tomenlas,ch2-brut-1155]]",
        "|| Codwyd yn erbyn | Owain Gwynedd, ewythr Rhys, a fygythiai Geredigion[[cite:f13c-brut-1154,cb15-lloyd-tomenlas]]",
        "|| Daliwyd dros deulu Clare | 1158, gan yr Iarll Roger o Hertford[[cite:g1b-ein-lloyd506,ch2-brut-1157]]",
        "|| Gerllaw | Aberdyfi, lle cyfarfu’r tywysogion mewn cyngor yn 1216[[cite:g04-bj-1216,f2c-lloyd2-aberdyfi]]",
        "## Yr Afon Rhwng y Gogledd a’r De",
        "Roedd afon Dyfi yn ffin ymhell cyn i unrhyw gastell sefyll wrth ei hymyl. I’r gogledd ohoni roedd Meirionnydd, a’i thir yn ymestyn o aber Dyfi hyd y Fawddach, ac a oedd erbyn yr 1130au yn nwylo tywysogion Gwynedd.[[cite:f23c-lloyd1-meirion,cb15-lloyd-ship]] I’r de ohoni roedd Ceredigion, a fu unwaith yn eiddo i Ddeheubarth, a deuai Penweddig, ei chantref mwyaf gogleddol, hyd at yr afon.[[cite:cb15-lloyd-tomenlas]] Pwy bynnag a ddaliai groesfan ar afon Dyfi, a ddaliai’r ffordd rhwng dau hanner Cymru.",
        "Croesodd tywysogion Gwynedd hi fwy nag unwaith. Yn 1136, wedi lladd arglwydd Normanaidd Ceredigion, roedd Owain Gwynedd a’i frawd Cadwaladr eisoes wedi ymsefydlu ym Meirionnydd ar ochr ogleddol yr aber, ac oddi yno ymbaratoesant i orymdeithio i Geredigion.[[cite:cb15-lloyd-ship]]",
        "Dyna pam y daw’r afon dro ar ôl tro i hanes y tywysogion. Yn 1188, pan deithiodd yr Archesgob Baldwin a Gerallt Gymro drwy Gymru, cyfarfu’r Arglwydd Rhys â hwy yn Aberteifi a marchogaeth gyda hwy yr holl ffordd tua’r gogledd, nes iddynt adael ei diroedd wrth groesi’r Dyfi.[[cite:f13a-lloyd-1188]] Y rhyd yn Nhomen Las a’r harbwr yn Aberdyfi oedd y drysau rhwng y ddwy deyrnas.",
        "Roedd y wlad ar y lan ddeheuol yn gyfoethog. Disgrifiodd Samuel Lewis, yn ysgrifennu yn 1849, y drefgordd yno yn goediog, â golygfeydd braf o’r aber. Edrychai ei phrif dŷ, Glandyfi, dros Ddyffryn Dyfi tua’r môr, a gallai’r afon gludo llongau tri chan tunnell i fyny hyd y Garreg.[[cite:cb15-lewis-glandyfi]] Bu arian o fwyngloddiau brenhinol Sir Aberteifi yn cael ei doddi a’i buro yma unwaith, yn y melinau a alwai’r bobl yn ‘Silver-mills’, ac âi mwyn plwm a rhisgl allan ar longau tra deuai coed, glo a chalch i mewn.[[cite:cb15-lewis-glandyfi]]",
        "## Hen Straeon yr Aber",
        "Mae gan aber Dyfi ei hen straeon ei hun. Yn ôl traddodiad Cymreig roedd gan Wyddno Garanhir gored ar y traeth rhwng Dyfi ac Aberystwyth, a roddai helfa ryfeddol o bysgod unwaith y flwyddyn.[[cite:lg3-wcd-taliesin]] Allan yn y bae, medd yr hen stori, mae Cantre’r Gwaelod, a foddwyd pan adawyd llifddorau ei morglawdd ar agor; dywedir bod clychau ei heglwys i’w clywed yn Aberdyfi, a’r hanes ysgrifenedig cyntaf amdano yw’r gerdd ‘Boddi Maes Gwyddno’ yn Llyfr Du Caerfyrddin.[[cite:g44-rcahmw-cantre]]",
        "## Lloches yn yr Aber",
        "Adwaenai’r tywysogion yr aber fel lloches yn ogystal â ffin. Ym mlynyddoedd cythryblus Harri I, pan anrheithiodd cynghreiriaid y brenin Geredigion, ffodd Cadwgan ap Bleddyn a’i fab Owain i afon Dyfi. Dywed Lloyd iddynt ‘gael lloches rhag y storm mewn llong fasnach o Iwerddon a oedd wedi angori yn aber Dyfi’.[[cite:cb15-lloyd-ship]] Dywed y cronicl i Gadwgan ac Owain ddianc mewn llong yn Aberdyfi.[[cite:b3e-brut-1106]] Cyn gynted ag y gallai croesodd Owain y môr i lys y Brenin Muirchertach yn Iwerddon, lle câi tywysogion Cymru groeso bob amser.[[cite:cb15-lloyd-ship]]",
        "## Man Cyfarfod Tywysogion",
        "Roedd Aberdyfi yn lle i gynghorau ymhell cyn 1216. Yn 1140, pan oedd esgob newydd Bangor wedi tyngu llw i’r Brenin Steffan ac ymostwng i Gaergaint, ysgrifennodd Owain Gwynedd a’i frawd Cadwaladr at yr Esgob Bernard o Dyddewi a gofyn iddo eu cyfarfod yn Aberdyfi ar 1 Tachwedd, a dod â’r Anarawd ifanc o Dde Cymru gydag ef. Ni ŵyr neb a gynhaliwyd y cyfarfod, ond credai Lloyd fod o bwys i’r tywysogion godi’r mater o gwbl.[[cite:f13a-lloyd-1140]] Peth naturiol oedd dewis Aberdyfi. Safai ar union ymyl Gwynedd, hanner ffordd rhwng tywysogion y gogledd a thywysogion y de.",
        "## Twf yr Arglwydd Rhys",
        "Rhys ap Gruffudd oedd mab ieuengaf Gruffudd ap Rhys a Gwenllian, merch Gruffudd ap Cynan o Wynedd. Roedd tua phedair oed pan fu farw ei dad, ac yn dair ar ddeg roedd eisoes yn ymladd wrth ochr ei frodyr.[[cite:g2a-dwb-rhys]] Yn y deng mlynedd nesaf ailgodwyd hen deyrnas Deheubarth. Gyrrwyd teulu Clare o Geredigion, ac erbyn tua 1153 daliai Maredudd a Rhys Benweddig i gyd, fel bod Ceredigion unwaith eto ynghlwm wrth goron Deheubarth.[[cite:pm-rhys-dwb,cb15-lloyd-tomenlas]]",
        "Yna yn 1155 bu farw Maredudd, yn ddim ond pump ar hugain oed. Mae’r Brut yn ei alw’n ‘frenin Ceredigion ac Ystrad Tywi a Dyfed’, ‘gŵr tra thrugarog wrth y tlodion, o wrhydri bonheddig yn erbyn ei elynion, ac yn gyfoethog mewn cyfiawnder’.[[cite:f13c-brut-1154]] Ysgrifennodd Lloyd iddo fyw yn ddigon hir i ennill enw am ddewrder, doethineb, cyfiawnder a thrugaredd. Gadawyd Rhys, yn ddyn ifanc o hyd, yn unig reolwr Deheubarth.[[cite:cb15-lloyd-tomenlas,g07-dwb-rhys]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "## Rhys yn Codi Castell yn Aberdyfi",
        "O’r gogledd y daeth y bygythiad, gan ewythr Rhys ei hun. Pan glywodd Rhys fod Owain Gwynedd yn arwain byddin tua Cheredigion, casglodd ei fyddin ei hun yn ddi-oed a dod hyd Aberdyfi, yn barod i ymladd.[[cite:f13c-brut-1154,g04-bj-1155]] Dywed y cronicl ‘nad hir wedyn y gwnaeth gastell yno’.[[cite:f13c-brut-1154,g50-brut-rhys]]",
        "Darllenodd Lloyd y stori fel ergyd gyfrwys. ‘Bu yn wir beth sôn am ymosodiad gan Owain Gwynedd yn 1156,’ ysgrifennodd, ‘ond achubodd Rhys y blaen drwy godi castell yn aber Dyfi, yn Nhomen Las (y Domen Las) ger Glandyfi mae’n debyg, lle mae rhyd hynafol dros yr afon, a thrwy hynny osgoi’r ergyd a fygythiwyd.’[[cite:cb15-lloyd-tomenlas]] Ni ymladdwyd brwydr. Gwnaeth y castell ar y rhyd ei waith drwy sefyll yno.",
        "Dyma’r castell cyntaf y gwyddys i’r tywysog ifanc ei godi, ac mae’n dangos pa fath o reolwr y byddai. Nid arhosodd Rhys i elyn groesi i’w diroedd. Aeth i’r ffin, dewis y man lle croesai’r ffordd yr afon, a chodi castell.[[cite:cb15-lloyd-tomenlas,ch2-brut-1155]] Owain Gwynedd oedd tywysog mwyaf ei ddydd, ac yn 1157 wynebodd y Brenin Harri II ei hun yn Ninas Basing.[[cite:g04-bj-1155]] Eto ni ddaeth tua’r de dros afon Dyfi.",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "## Harri II a’r Iarll Roger",
        "O Loegr y daeth y perygl, pan ddaeth. Yn 1157, wedi i’r tywysogion eraill wneud heddwch â Harri II, medd y Brut, ‘Rhys fab Gruffudd yn unig a ymbaratôdd i ryfela ag ef’, a chasglu ei holl bobl a’u heiddo i goedydd Ystrad Tywi.[[cite:ch2-brut-1157]] Yn y diwedd fe’i perswadiwyd i wneud heddwch. Addawyd iddo’r Cantref Mawr a chantref arall ‘yn gyfan ac nid yn wasgaredig’, ond rhoddodd y brenin iddo ddarnau o dir ar wasgar ymhlith y barwniaid. ‘Ac er i Rys ddeall y twyll hwnnw, derbyniodd y rhannau hynny, a’u dal yn heddychlon.’[[cite:ch2-brut-1157]]",
        "Ar ddechrau Mehefin 1158 daeth yr Iarll Roger o Hertford, o dŷ Clare, i Geredigion i hawlio etifeddiaeth ei dad wedi dwy flynedd ar hugain. Gosododd garsiynau yn y cestyll a ddaliai Rhys mor ddiweddar, yn Ystrad Meurig, Castell Hywel, Aberdyfi, Dineirth a Llanrhystud.[[cite:g1b-ein-lloyd506,ch2-brut-1157]] Felly aeth y castell a gododd yr Arglwydd Rhys ar afon Dyfi am gyfnod i ddwylo teulu Clare.",
        "Ni dderbyniodd y Cymry hynny’n dawel. Dinistriodd Einion ab Anarawd, nai Rhys, Gastell Hywel a lladd ei garsiwn, a chododd Rhys ei hun arfau yn erbyn Walter Clifford a’r Iarll Roger.[[cite:g1b-ein-lloyd506]] Yn 1164 aeth i mewn i Geredigion a’i hanrheithio nes nad oedd fawr ddim ond tref a chastell Aberteifi ar ôl yn nwylo’r Saeson.[[cite:ay-lloyd-1164]] Yng ngwrthryfel mawr 1164 a 1165 cipiodd Geredigion ac Emlyn, gyda chestyll Aberteifi a Chilgerran, a’u dal am weddill ei oes.[[cite:g07-dwb-rhys]] O hynny ymlaen roedd holl lan ddeheuol afon Dyfi, gyda’r rhyd yn Nhomen Las, yn eiddo iddo unwaith eto.",
        "-> place-cardigan.html | Aberteifi, prif gastell yr Arglwydd Rhys",
        "## Cyngor Aberdyfi, 1216",
        "Daeth diwrnod mwyaf Aberdyfi drigain mlynedd wedi codi’r castell. Yng ngaeaf 1215 arweiniodd Llywelyn ab Iorwerth, Llywelyn Fawr, fyddin o bob talaith Gymreig a gadwai ei rhyddid i’r de. Galwodd Lloyd hi ‘y tro cyntaf iddo arwain holl benaethiaid Cymru i frwydr’. Syrthiodd Caerfyrddin mewn pum diwrnod, a dilynodd Cydweli, Llansteffan, Sanclêr, Talacharn, Arberth, Trefdraeth, Aberteifi a Chilgerran.[[cite:b3g-lloyd-1215]] Cofiai’r croniclydd y daith honno am ei hedd tawel, ac am dywydd gaeaf mor deg na welodd neb na chlywed am ei debyg: ‘a araf hedwch, a thegwch hinon y gayaf’.[[cite:hw5-bj-1215]]",
        "Yn gynnar yn 1216 galwodd Llywelyn y tywysogion i Aberdyfi. Gwnaed rhaniad y de, medd y Brut, ‘gerbron Llywelyn ab Iorwerth, pan wysiwyd yno y rhan fwyaf o dywysogion Cymru a holl ddoethion Gwynedd’.[[cite:g07-brut-1216,g04-bj-1216]] O’u blaen rhannwyd tiroedd Deheubarth rhwng etifeddion yr Arglwydd Rhys. Cafodd Maelgwn ap Rhys dri chantref yn Nyfed gyda Chilgerran, Llanymddyfri gyda dau gwmwd, a dau gwmwd yng Ngheredigion. Cafodd Rhys Gryg y Cantref Mawr a’r Cantref Bychan, gyda Chydweli a Charnwyllion. Cafodd meibion ifanc Gruffudd ap Rhys, Rhys Ieuanc ac Owain, gastell Aberteifi, castell Nant yr Arian a thri chantref yng Ngheredigion.[[cite:f2c-lloyd2-aberdyfi,g04-bj-1216]]",
        "Gair y cronicl ei hun amdano oedd cyfran, rhan o dir, yr hen ffordd Gymreig o rannu etifeddiaeth rhwng yr etifeddion.[[cite:hw5-bj-1215]] Y peth mwyaf trawiadol oll oedd na chymerodd Llywelyn ddim iddo’i hun. Ysgrifennodd Lloyd na chymerodd ‘yn ddoeth ddim cyfran iddo’i hun, ond a roddodd iddo’r statws gwerthfawrocach o arglwydd ar feibion ac wyrion yr Arglwydd Rhys’, a galwodd y cynulliad ‘i bob pwrpas yn senedd Gymreig, y gyntaf o’i bath’.[[cite:td2611d-lloyd-aberdyfi]] Dangoswyd cyfiawnder y rhannu gan ba mor hir y parhaodd: ni newidiwyd ei ganlyniadau yn ystod oes Llywelyn.[[cite:g81-lloyd-aberdyfi]]",
        "Gwnaeth y tywysogion wrogaeth i Lywelyn yn Aberdyfi, a dywed y Bywgraffiadur Cymreig na fu ei safle erioed dan fygythiad difrifol wedi 1216.[[cite:me-llew-dwb]] Gweddus oedd cynnal y cyfarfod yma. Ar y lan lle cododd yr Arglwydd Rhys gastell unwaith i gadw Gwynedd allan o’r de, safai ei feibion a’i wyrion yn awr gerbron tywysog Gwynedd fel cyfeillion, a dechreuodd Cymru weithredu fel un.[[cite:ch2-brut-1155,me-llew-dwb]]",
        "Arhosodd y gwŷr a rannodd y tir yn Aberdyfi yn ffyddlon i’r tywysog a’i rhannodd. Daliodd Maelgwn ap Rhys, a gymerodd y groes pan deithiodd Gerallt Gymro drwy’r wlad yn 1188, ei diroedd hyd ei farw yn 1230, a’i gladdu yn Ystrad Fflur, abaty ei dad.[[cite:pm-maelgwn-dwb]] Safodd Rhys Gryg, gŵr o ddewrder corfforol mawr, gyda Llywelyn o 1215 hyd ddiwedd ei oes. Bu farw yn Llandeilo Fawr yn 1234 a’i gladdu yn Nhyddewi, ger bedd ei dad yr Arglwydd Rhys.[[cite:g05-dwb-rhysgryg,g04-bj-1234]]",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Aberdyfi yn y Blynyddoedd Wedyn",
        "Arhosodd afon Dyfi wrth galon hanes Cymru. Yng ngwanwyn 1406 cadwodd Owain Glyndŵr ei bencadlys ym Machynlleth, ym mhen yr aber, ac o Bennal, tua phedair milltir i ffwrdd, anfonodd ei lythyr enwog at Frenin Ffrainc.[[cite:wi-brad-pennal]] Ynddo gofynnodd am i Dyddewi fod yn sedd archesgob Cymru, am glerigwyr Cymraeg eu hiaith, ac am ddwy brifysgol, un yn y gogledd ac un yn y de.[[cite:g1a-ogs-pennal]]",
        "Tyfodd Aberdyfi ei hun yn borthladd bach ac yn lle ymdrochi. Yn amser Lewis deuai glo, cwlm, nwyddau, calch, brics a choed i mewn iddi, ac roedd y daith ar hyd y traeth i Dywyn pan fyddai’r môr allan ‘yn hyfryd dros ben’.[[cite:f13a-lewis-aberdyfi]] Yn 1785 ysgrifennodd Charles Dibdin y gân The Bells of Aberdovey, am glychau boddedig Cantre’r Gwaelod, a heddiw mae Cloch Amser a Llanw yn hongian dan y lanfa.[[cite:g05-countryfile-aberdovey]]",
        "-> event-the-pennal-letter.html | Llythyr Pennal, 1406",
        "-> place-pennal.html | Pennal",
        "## Dod o Hyd i’r Castell",
        "Nid adfail o dyrau a muriau yw castell yr Arglwydd Rhys. Castell yn unig yw enw’r cronicl arno, wedi’i godi’n gyflym yn wyneb byddin, ac ystyr enw Lloyd ar ei safle, Tomen Las, yw’r twmpath gwyrdd.[[cite:f13c-brut-1154,cb15-lloyd-tomenlas]] Saif ar lan ddeheuol afon Dyfi ger Glandyfi, yn y drefgordd a ddisgrifiodd Lewis ar y ffordd o Aberystwyth i Fachynlleth.[[cite:cb15-lloyd-tomenlas,cb15-lewis-glandyfi]]",
        "Oddi yno mae’r olygfa’n rhedeg i lawr yr aber at Aberdyfi a’r môr agored. Yr un olygfa ydyw ag a gafodd yr Arglwydd Rhys ifanc yn 1156, pan safai wrth y rhyd gyda’i fyddin a’i gastell newydd, yn aros i dywysog Gwynedd ddod.[[cite:cb15-lloyd-tomenlas,f13c-brut-1154]]",
        "## Rhagor i’w Ddarllen",
        "-> town-machynlleth.html | Machynlleth",
        "-> place-cardigan.html | Aberteifi",
        "-> battle-llywelyns-march-on-the-south.html | Ymgyrch Llywelyn yn y de, 1215",
    ],
)

LONG["brecon-castle"] = dict(
    en=[
        "Brecon Castle stands on a steep rise above the meeting of the Honddu and the Usk, the place the Welsh call Aberhonddu and the English Brecon. It was the first stone castle in Brycheiniog, raised by Bernard de Neufmarché in the 1090s, and for six hundred years it was the head of the lordship of Brecknock.[[cite:f14b-lloyd2-brecon,cb15-tj-castle]] Two Welsh princes made their mark on it: Llywelyn Fawr, who besieged it in 1233, and Llywelyn ap Gruffudd, Prince of Wales, who held it as lord of Brycheiniog after the treaty of 1267.[[cite:mm-brut-1233,cb15-lewis-brecon]] Its ruined towers still look down on the Honddu, and its keep on its mound is still called the Ely Tower.[[cite:cb15-tj-castle,cb15-lewis-brecon]]",
        "|| Stands | Where the Honddu falls into the Usk, at Brecon[[cite:f14b-lloyd2-brecon,cb15-lewis-brecon]]",
        "|| Built | About 1093–1094, by Bernard de Neufmarché[[cite:cb15-tj-town,cb15-tj-castle]]",
        "|| Plan | An oblong of 100 yards by 80, with the keep on a mound to the north-east[[cite:cb15-tj-castle]]",
        "|| Besieged | By Llywelyn Fawr for a month in 1233[[cite:mm-brut-1233,cb15-lewis-brecon]]",
        "|| Held by | Llywelyn ap Gruffudd, Prince of Wales, by the peace of 1267[[cite:cb15-lewis-brecon,g07-lloyd-montgomery]]",
        "## The Fall of Rhys ap Tewdwr",
        "Brycheiniog was an old Welsh kingdom, and its royal centre in the days before the Normans was at Talgarth.[[cite:bt5-lloyd-brecon,cb12-lloyd-bronllys]] In the 1080s the Norman lord Bernard de Neufmarché gained a footing on its border. He married Nest, daughter of Osbern fitz Richard and granddaughter of King Gruffudd ap Llywelyn, and pushed in between the Black Mountains and the Wye.[[cite:bt5-lloyd-brecon,g11-lloyd-rhys]]",
        "Against him stood Rhys ap Tewdwr, king of Deheubarth, a descendant of Hywel Dda, who had won the great victory of Mynydd Carn in 1081 with Gruffudd ap Cynan.[[cite:g11-dwb-rhys,g11-lloyd-rhys]] In Easter week 1093, Lloyd wrote, ‘Rhys at last met his fate. He was killed by the Norman invaders of Brycheiniog, not far, it would seem, from the new castle they were attempting to build at Aberhonddu.’[[cite:bt5-lloyd-brecon,g11-dwb-rhys]] His death opened the south to the invaders, and the years from 1093 to 1099 were, in Lloyd’s words, the crisis of the Norman attempt to subdue Wales. The Welsh, ‘fully alive to the danger which threatened their existence as a nation’, resisted as the hour demanded.[[cite:g11-lloyd-struggle]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
        "## Bernard’s Castle",
        "Bernard chose his place well. Samuel Lewis writes that he pulled down Caer Bannau, the old Roman fort of Y Gaer, and carried its stones three miles down the Usk to build a castle where the Honddu falls into the river.[[cite:cb15-lewis-brecon]] An old chronicle quoted by the antiquary Leland says simply ‘Franci aedificant Castellum in Brekniauc’, ‘the French are building a castle in Brycheiniog’, and Theophilus Jones, the historian of the county, thought it was not finished until 1094.[[cite:cb15-tj-town]]",
        "Jones believed it was the first castle of stone in the whole county, and that the walls still standing in his day were part of the very walls Bernard raised, thicker even than those of the Roman fort at the Gaer.[[cite:cb15-tj-castle]] Bernard made the castle his chief residence and the head of his lordship, and kept Talgarth, the old Welsh capital, in his own hands. Before 1106 he had founded a borough beside the castle.[[cite:cb15-lewis-brecon,f14b-lloyd2-brecon]]",
        "Round the new castle Bernard shared out the land among his followers. Picard held Ystrad Yw Uchaf from Tretower in the valley of the Rhiangoll, Roger of Baskerville held land between Brecon and Talgarth, and later the Cliffords ruled Cantref Selyf from Bronllys, above the Llynfi.[[cite:f14b-lloyd2-brecon]] Bernard ruled Brycheiniog until about 1125. Later in the century the lordship passed by marriage to Bertha, wife of William de Braose, lord of Radnor and Builth, and so to the de Breos family.[[cite:f14b-lloyd2-brecon,cb12-lloyd-bronllys]]",
        "The town grew inside a wall of its own. Theophilus Jones traced it in his day: it ran from the castle drawbridge round to the Usk, with ten towers at nearly equal distances, some round and some square, and a deep ditch outside it. It stood perfect, he wrote, until the castle was pulled down in the time of Charles I.[[cite:cb15-tj-town]]",
        "-> place-ygaer.html | Y Gaer, the Roman fort whose stones built the castle",
        "## The Priory Beside the Castle",
        "Bernard’s confessor was Roger, a monk of Battle Abbey in Sussex. On his advice Bernard founded a Benedictine priory just outside the castle walls, and gave it, among much else, the chapel within the castle.[[cite:cb15-lewis-brecon]] The monk Roger was given the church of St John the Evangelist by the castle, and with another monk, Walter, he rebuilt it. Walter became the first prior.[[cite:f14b-lloyd2-brecon]] That church is now Brecon Cathedral.",
        "The two buildings grew up together. Inside the castle stood a chapel of St Nicholas, served by the monks of St John’s.[[cite:cb15-tj-castle]] Gerald of Wales, who became archdeacon of Brecon in 1175, at only twenty-eight, told a story about it.[[cite:g04-gerald-intro]] When William de Breos kept back lands that had been given to the chapel, its priest Hugh saw in a vision a reverend figure, who told him to warn his lord. The archdeacon of Llanddew told Hugh that the words he had heard were the words of St Augustine.[[cite:cb15-tj-castle]]",
        "Gerald knew the Lord Rhys well. In 1183 the king sent him to settle terms with Rhys, and in 1188, when Gerald travelled through Wales with Archbishop Baldwin, Rhys met them at Radnor and later entertained them handsomely at Cardigan.[[cite:g04-gerald-intro,dn-gerald-1188]]",
        "-> place-brecon-cathedral.html | Brecon Cathedral, the old priory church",
        "-> person-gerallt-gymro.html | Gerald of Wales, archdeacon of Brecon",
        "## Llywelyn Fawr at Brecon",
        "In the time of Llywelyn ab Iorwerth, Llywelyn Fawr, Brecon three times felt the strength of the prince of Gwynedd. In 1217 Reginald de Breos made his peace with the new king of England, and Llywelyn marched into his lands. The burgesses of Brecon gave hostages for a payment of a hundred marks.[[cite:g05-lloyd-1215]] Lewis writes that Llywelyn had meant to destroy the town, but spared it at the earnest plea of his nephew Rhys, taking hostages and a hundred marks for his men.[[cite:cb15-lewis-brecon]]",
        "In June 1231, in the great campaign that took him from Montgomery to Cardigan, Llywelyn burnt Radnor, Hay and Brecon.[[cite:g05-lloyd-1220]] Two years later he came again. The Brut records that in 1233 he went into Brycheiniog, destroyed the castles and towns of the country, and fought the castle of Brecon for a month ‘with missiles and engines’, then burned the town to ashes.[[cite:mm-brut-1233,b3g-brut-1233]] The castle held, but the prince showed that no Marcher wall was beyond his reach. On his way home he burned Clun and Oswestry and threw down the Red Castle.[[cite:mm-brut-1233]]",
        "-> battle-llywelyns-campaign-of-1231.html | Llywelyn’s campaign of 1231",
        "-> battle-llywelyns-siege-of-brecon.html | Llywelyn’s siege of Brecon, 1233",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Llywelyn ap Gruffudd, Lord of Brycheiniog",
        "A generation later the castle had a Welsh lord. Llywelyn ap Gruffudd, grandson of Llywelyn Fawr, began to style himself Prince of Wales in 1258, when the lesser princes of Wales did him homage.[[cite:g05-lloyd-1256,g05-dwb-llew2]] Lewis writes that he came to Brecon ‘on the invitation of the inhabitants, who voluntarily tendered their submission’.[[cite:cb15-lewis-brecon]]",
        "By the treaty of Montgomery in 1267 Henry III recognised Llywelyn as Prince of Wales, and Lloyd called it ‘a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims’. His lands now ran along the southern March ‘from Kerry to Crickhowel’.[[cite:g07-lloyd-montgomery]] By that peace, Lewis says, Llywelyn was allowed to keep the lordship and castle of Brecon.[[cite:cb15-lewis-brecon]] For ten years the castle Bernard built to hold Brycheiniog for the Normans was held by the Prince of Wales.",
        "In the war of 1277 the Earl of Hereford took Brycheiniog for the king.[[cite:t3pa-brut-1276]] Humphrey de Bohun, son of the earl, recovered the castle and in 1276 confirmed and added to the rights of the burgesses.[[cite:cb15-lewis-brecon]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> event-treaty-of-montgomery.html | The treaty of Montgomery, 1267",
        "## The Splendour of the de Bohuns",
        "Under the de Bohuns, earls of Hereford, Brecon Castle had its greatest days as a house. Lewis wrote that they lived in it in great splendour, and that in the reign of Edward III it was much enlarged and beautified in the best style of the age.[[cite:cb15-lewis-brecon]] A fair was granted that ran for eight days before and eight days after the feast of St Leonard. So many people came to the castle, and it needed so much food, that the town grew more prosperous than ever before and became ‘the grand mart of South Wales’.[[cite:cb15-lewis-brecon]]",
        "When the heir of the de Bohuns, Henry of Bolingbroke, became King Henry IV in 1399, the lordship of Brecon passed to the crown.[[cite:cb15-lewis-brecon]]",
        "## Glyndŵr and Brecon",
        "Within a few years the Cymry had risen with Owain Glyndŵr. On 24 June 1403 the Welsh of Brycheiniog attacked Brecon Castle.[[cite:k5-ogs-1403]] That summer Jankyn Hanard, the constable of Dinefwr, wrote to his brother at Brecon that Glyndŵr held the whole country with 8,240 spears, and that Rhys Gethin, the victor of Pilleth, was with him.[[cite:f21c-brad-gethin]]",
        "The king took the danger seriously. In 1404 Lord Audley and Richard Beauchamp, Earl of Warwick, were commissioned to defend the castle, town and lordship of Brecon for a whole year, with a hundred men-at-arms and three hundred mounted longbowmen.[[cite:cb15-lewis-brecon]] It took an army to hold one castle against the prince of Wales.",
        "When the danger had passed, Henry IV gave the burgesses of Brecon the first royal charter they ever had, in the fourteenth year of his reign, and his son Henry V confirmed it and added to it.[[cite:cb15-lewis-brecon]] So the rising of the Cymry left its mark on the town’s freedoms as well as on its walls.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Buckingham and the Bishop",
        "The most famous days of the castle came in 1483. Henry Stafford, Duke of Buckingham, had helped Richard III to the throne, then quarrelled with him. He left court and, in Theophilus Jones’s words, ‘shut himself up in his castle of Brecknock’.[[cite:cb15-tj-morton]] Richard had put into his keeping John Morton, Bishop of Ely, a man he did not trust to an ordinary gaoler.[[cite:cb15-tj-morton,cb15-lewis-brecon]]",
        "In the castle the duke and the bishop talked, and the chroniclers Stow and Speed set down their conversation at length. Out of it came a plan to bring Henry Tudor, Earl of Richmond, to the throne. Morton escaped to Flanders to work for Henry, and the duke made ready to rise.[[cite:cb15-tj-morton]] The king ordered Sir Thomas Vaughan of Tretower to raise the country and attack the castle the moment the duke left Brecon.[[cite:cb15-tj-morton,cb15-lewis-brecon]] Buckingham’s rising failed, but two years later Henry Tudor, grandson of Owain Tudur of Penmynydd, landed at Milford Haven and won the crown at Bosworth.",
        "The keep where the bishop was held is still called the Ely Tower. Jones wrote that it stood on a raised mound at the north-east of the castle, ‘since the confinement of Morton bishop of Ely, called Ely tower, where the conversation with the duke of Buckingham … is supposed to have passed’.[[cite:cb15-tj-castle]]",
        "-> place-tretower.html | Tretower Court and Castle, home of the Vaughans",
        "## The Shape of the Castle",
        "Hugh Thomas, the herald, lived in Brecon in the 1690s. West of the Honddu, he wrote, was ‘the ruin of a large and spacious castle built four square upon a very high mount, having two watch towers at each corner’. A stone bridge of two arches crossed the Honddu into the town, and one arch could be drawn up at will.[[cite:cb15-tj-town]]",
        "Theophilus Jones measured the castle as an oblong of a hundred yards by eighty. The Honddu washed its walls on the east and south-east, and a deep ravine guarded the north. Because the ground to the north was higher, two more ditches were dug on that side, filled from the Maendu well, which also gave the castle its water.[[cite:cb15-tj-castle]] The main gate was on the west. The postern on the east gave its name to the Postrwm, the lane beside it.[[cite:cb15-tj-castle]]",
        "Beyond the west ditch stood the green mound of Baili Glas, where the courts of the lords of Brecon were held. Its court still sat in 1694, when Bishop Watson was served there with a summons while he sat beside the steward.[[cite:cb15-tj-castle]] The castle was the seat of justice under the lords marcher, and after it came to the crown it held the king’s audit and the county gaol. The gaol stayed in the castle until 1690, when a new prison was built in the Watton.[[cite:cb15-tj-castle,cb15-lewis-brecon]]",
        "## Pulled Down in the Civil War",
        "Brecon’s castle ended not with a siege but by its own townspeople. In the war between king and Parliament, Lewis tells, the people of Brecon destroyed the castle, which had been left to decay since the lordships marcher were abolished, and razed the walls of the town too, so that they would not be burdened with a garrison or have to bear a siege.[[cite:cb15-lewis-brecon]] Jones wrote that the town wall, with its ten towers, had stood perfect until the castle was pulled down in the time of Charles I.[[cite:cb15-tj-town]]",
        "## The Castle Today",
        "Parts of Bernard’s walls still stand. Jones wrote that the old hall of the castle fell into ruin towards the middle of the 18th century and a modern house took its place within the walls, and in Lewis’s day balls were held at the Castle Inn in the assize and race weeks.[[cite:cb15-tj-castle,cb15-lewis-brecon]] The bridge to the castle still has two arches, with a massive pier between them that once carried the drawbridge.[[cite:cb15-lewis-brecon,cb15-tj-castle]] From the bridges over the Honddu, Lewis wrote, there were fine views of the priory groves and ‘the dismantled towers of the castle’.[[cite:cb15-lewis-brecon]]",
        "On its mound to the north-east, the Ely Tower still recalls the night talks of a duke and a bishop.[[cite:cb15-tj-castle]] And below, where the Honddu still falls into the Usk, the town that grew around the castle keeps the Welsh name it has always had: Aberhonddu.[[cite:f14b-lloyd2-brecon,cb15-lewis-brecon]]",
        "## More to Read",
        "-> town-brecon.html | The town of Brecon",
        "-> place-bronllys-castle.html | Bronllys Castle",
        "-> battle-mynydd-carn.html | Mynydd Carn, Rhys ap Tewdwr’s victory",
    ],
    cy=[
        "Saif Castell Aberhonddu ar godiad serth uwchben cymer Honddu a Wysg, y lle a elwir gan y Cymry yn Aberhonddu a chan y Saeson yn Brecon. Dyma’r castell carreg cyntaf ym Mrycheiniog, a godwyd gan Bernard de Neufmarché yn yr 1090au, ac am chwe chan mlynedd bu’n ben ar arglwyddiaeth Brycheiniog.[[cite:f14b-lloyd2-brecon,cb15-tj-castle]] Gadawodd dau dywysog Cymreig eu hôl arno: Llywelyn Fawr, a fu’n gwarchae arno yn 1233, a Llywelyn ap Gruffudd, Tywysog Cymru, a’i daliodd fel arglwydd Brycheiniog wedi cytundeb 1267.[[cite:mm-brut-1233,cb15-lewis-brecon]] Mae ei dyrau adfeiliedig yn dal i edrych i lawr ar Honddu, a gelwir ei orthwr ar ei fwnt yn Dŵr Ely o hyd.[[cite:cb15-tj-castle,cb15-lewis-brecon]]",
        "|| Saif | Lle llifa Honddu i Wysg, yn Aberhonddu[[cite:f14b-lloyd2-brecon,cb15-lewis-brecon]]",
        "|| Codwyd | Tua 1093–1094, gan Bernard de Neufmarché[[cite:cb15-tj-town,cb15-tj-castle]]",
        "|| Cynllun | Petryal gan llath wrth wyth deg, â’r gorthwr ar fwnt i’r gogledd-ddwyrain[[cite:cb15-tj-castle]]",
        "|| Gwarchae | Gan Lywelyn Fawr am fis yn 1233[[cite:mm-brut-1233,cb15-lewis-brecon]]",
        "|| Daliwyd gan | Llywelyn ap Gruffudd, Tywysog Cymru, drwy heddwch 1267[[cite:cb15-lewis-brecon,g07-lloyd-montgomery]]",
        "## Cwymp Rhys ap Tewdwr",
        "Hen deyrnas Gymreig oedd Brycheiniog, a’i chanolfan frenhinol yn y dyddiau cyn y Normaniaid oedd Talgarth.[[cite:bt5-lloyd-brecon,cb12-lloyd-bronllys]] Yn yr 1080au cafodd yr arglwydd Normanaidd Bernard de Neufmarché droedle ar ei ffin. Priododd Nest, merch Osbern fab Richard ac wyres y Brenin Gruffudd ap Llywelyn, a gwthio i mewn rhwng y Mynydd Du ac afon Gwy.[[cite:bt5-lloyd-brecon,g11-lloyd-rhys]]",
        "Yn ei erbyn safai Rhys ap Tewdwr, brenin Deheubarth, un o ddisgynyddion Hywel Dda, a enillodd fuddugoliaeth fawr Mynydd Carn yn 1081 gyda Gruffudd ap Cynan.[[cite:g11-dwb-rhys,g11-lloyd-rhys]] Yn wythnos y Pasg 1093, ysgrifennodd Lloyd, ‘cyfarfu Rhys â’i dynged o’r diwedd. Fe’i lladdwyd gan oresgynwyr Normanaidd Brycheiniog, heb fod ymhell, mae’n ymddangos, o’r castell newydd yr oeddent yn ceisio’i godi yn Aberhonddu.’[[cite:bt5-lloyd-brecon,g11-dwb-rhys]] Agorodd ei farwolaeth y de i’r goresgynwyr, ac roedd y blynyddoedd o 1093 hyd 1099, yng ngeiriau Lloyd, yn argyfwng ymgais y Normaniaid i ddarostwng Cymru. Gwrthsafodd y Cymry, ‘yn gwbl effro i’r perygl a fygythiai eu bodolaeth fel cenedl’, fel y mynnai’r awr.[[cite:g11-lloyd-struggle]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin Deheubarth",
        "## Castell Bernard",
        "Dewisodd Bernard ei le yn dda. Dywed Samuel Lewis iddo dynnu Caer Bannau i lawr, hen gaer Rufeinig Y Gaer, a chludo’i cherrig dair milltir i lawr afon Wysg i godi castell lle llifa Honddu i’r afon.[[cite:cb15-lewis-brecon]] Dywed hen gronicl a ddyfynnir gan yr hynafiaethydd Leland yn syml ‘Franci aedificant Castellum in Brekniauc’, ‘mae’r Ffrancod yn codi castell ym Mrycheiniog’, a chredai Theophilus Jones, hanesydd y sir, nad oedd wedi’i orffen tan 1094.[[cite:cb15-tj-town]]",
        "Credai Jones mai hwn oedd y castell carreg cyntaf yn y sir gyfan, a bod y muriau a safai yn ei ddydd ef yn rhan o’r union furiau a gododd Bernard, yn fwy trwchus hyd yn oed na rhai’r gaer Rufeinig yn y Gaer.[[cite:cb15-tj-castle]] Gwnaeth Bernard y castell yn brif gartref iddo ac yn ben ar ei arglwyddiaeth, a chadwodd Dalgarth, yr hen brifddinas Gymreig, yn ei ddwylo ei hun. Cyn 1106 roedd wedi sefydlu bwrdeistref wrth ymyl y castell.[[cite:cb15-lewis-brecon,f14b-lloyd2-brecon]]",
        "O amgylch y castell newydd rhannodd Bernard y tir rhwng ei ddilynwyr. Daliai Picard Ystrad Yw Uchaf o Dretŵr yn nyffryn Rhiangoll, daliai Roger o Baskerville dir rhwng Aberhonddu a Thalgarth, ac yn ddiweddarach rheolai teulu Clifford Gantref Selyf o Fronllys, uwchben Llynfi.[[cite:f14b-lloyd2-brecon]] Rheolodd Bernard Frycheiniog hyd tua 1125. Yn ddiweddarach yn y ganrif aeth yr arglwyddiaeth drwy briodas i Bertha, gwraig William de Braose, arglwydd Maesyfed a Llanfair-ym-Muallt, ac felly i deulu de Breos.[[cite:f14b-lloyd2-brecon,cb12-lloyd-bronllys]]",
        "Tyfodd y dref o fewn ei mur ei hun. Olrheiniodd Theophilus Jones ef yn ei ddydd: rhedai o bont godi’r castell o amgylch hyd at Wysg, â deg tŵr bron yn gyfartal oddi wrth ei gilydd, rhai’n grwn a rhai’n sgwâr, a ffos ddofn y tu allan iddo. Safai’n gyfan, ysgrifennodd, nes tynnu’r castell i lawr yn amser Siarl I.[[cite:cb15-tj-town]]",
        "-> place-ygaer.html | Y Gaer, y gaer Rufeinig y codwyd y castell o’i cherrig",
        "## Y Priordy Wrth y Castell",
        "Cyffeswr Bernard oedd Roger, mynach o Abaty Battle yn Sussex. Ar ei gyngor ef sefydlodd Bernard briordy Benedictaidd y tu allan i furiau’r castell, a rhoi iddo, ymhlith llawer peth arall, y capel o fewn y castell.[[cite:cb15-lewis-brecon]] Rhoddwyd eglwys Sant Ioan yr Efengylydd wrth y castell i’r mynach Roger, a chyda mynach arall, Walter, ailgododd hi. Walter oedd y prior cyntaf.[[cite:f14b-lloyd2-brecon]] Yr eglwys honno yw Eglwys Gadeiriol Aberhonddu heddiw.",
        "Tyfodd y ddau adeilad gyda’i gilydd. Yn y castell safai capel Sant Nicolas, a wasanaethid gan fynachod Sant Ioan.[[cite:cb15-tj-castle]] Adroddodd Gerallt Gymro, a ddaeth yn archddiacon Aberhonddu yn 1175, yn ddim ond wyth ar hugain oed, stori amdano.[[cite:g04-gerald-intro]] Pan ddaliodd William de Breos diroedd a roddwyd i’r capel yn ôl, gwelodd ei offeiriad Hugh mewn gweledigaeth ffigur parchus, a ddywedodd wrtho am rybuddio’i arglwydd. Dywedodd archddiacon Llanddew wrth Hugh mai geiriau Awstin Sant oedd y geiriau a glywsai.[[cite:cb15-tj-castle]]",
        "Adwaenai Gerallt yr Arglwydd Rhys yn dda. Yn 1183 anfonodd y brenin ef i drefnu telerau â Rhys, ac yn 1188, pan deithiodd Gerallt drwy Gymru gyda’r Archesgob Baldwin, cyfarfu Rhys â hwy ym Maesyfed ac yn ddiweddarach eu croesawu’n hael yn Aberteifi.[[cite:g04-gerald-intro,dn-gerald-1188]]",
        "-> place-brecon-cathedral.html | Eglwys Gadeiriol Aberhonddu, hen eglwys y priordy",
        "-> person-gerallt-gymro.html | Gerallt Gymro, archddiacon Aberhonddu",
        "## Llywelyn Fawr yn Aberhonddu",
        "Yn amser Llywelyn ab Iorwerth, Llywelyn Fawr, teimlodd Aberhonddu nerth tywysog Gwynedd deirgwaith. Yn 1217 gwnaeth Reginald de Breos ei heddwch â brenin newydd Lloegr, a gorymdeithiodd Llywelyn i’w diroedd. Rhoddodd bwrdeisiaid Aberhonddu wystlon am daliad o gan marc.[[cite:g05-lloyd-1215]] Dywed Lewis fod Llywelyn wedi bwriadu dinistrio’r dref, ond iddo ei harbed ar daer erfyniad ei nai Rhys, gan gymryd gwystlon a chan marc i’w wŷr.[[cite:cb15-lewis-brecon]]",
        "Ym mis Mehefin 1231, yn yr ymgyrch fawr a’i cludodd o Drefaldwyn i Aberteifi, llosgodd Llywelyn Faesyfed, y Gelli ac Aberhonddu.[[cite:g05-lloyd-1220]] Ddwy flynedd yn ddiweddarach daeth eto. Dywed y Brut iddo fynd i Frycheiniog yn 1233, dinistrio cestyll a threfi’r wlad, ac ymladd â chastell Aberhonddu am fis ‘â thaflegrau a pheiriannau’, ac yna llosgi’r dref yn lludw.[[cite:mm-brut-1233,b3g-brut-1233]] Daliodd y castell, ond dangosodd y tywysog nad oedd yr un mur yn y Mers y tu hwnt i’w gyrraedd. Ar ei ffordd adref llosgodd Glun a Chroesoswallt a bwrw’r Castell Coch i lawr.[[cite:mm-brut-1233]]",
        "-> battle-llywelyns-campaign-of-1231.html | Ymgyrch Llywelyn yn 1231",
        "-> battle-llywelyns-siege-of-brecon.html | Gwarchae Llywelyn ar Aberhonddu, 1233",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Llywelyn ap Gruffudd, Arglwydd Brycheiniog",
        "Genhedlaeth yn ddiweddarach roedd gan y castell arglwydd Cymreig. Dechreuodd Llywelyn ap Gruffudd, ŵyr Llywelyn Fawr, alw’i hun yn Dywysog Cymru yn 1258, pan wnaeth mân dywysogion Cymru wrogaeth iddo.[[cite:g05-lloyd-1256,g05-dwb-llew2]] Dywed Lewis iddo ddod i Aberhonddu ‘ar wahoddiad y trigolion, a ymostyngodd o’u gwirfodd’.[[cite:cb15-lewis-brecon]]",
        "Drwy gytundeb Trefaldwyn yn 1267 cydnabu Harri III Lywelyn yn Dywysog Cymru, a galwodd Lloyd ef yn ‘fuddugoliaeth ryfeddol i Lywelyn, yng nghyflawnder ei gydnabyddiaeth o’i hawliau’. Ymestynnai ei diroedd yn awr ar hyd y Mers deheuol ‘o Geri i Grucywel’.[[cite:g07-lloyd-montgomery]] Drwy’r heddwch hwnnw, medd Lewis, caniatawyd i Lywelyn gadw arglwyddiaeth a chastell Aberhonddu.[[cite:cb15-lewis-brecon]] Am ddeng mlynedd daliwyd y castell a gododd Bernard i ddal Brycheiniog dros y Normaniaid gan Dywysog Cymru.",
        "Yn rhyfel 1277 cipiodd Iarll Henffordd Frycheiniog dros y brenin.[[cite:t3pa-brut-1276]] Adfeddiannodd Humphrey de Bohun, mab yr iarll, y castell ac yn 1276 cadarnhaodd ac ychwanegodd at hawliau’r bwrdeisiaid.[[cite:cb15-lewis-brecon]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "## Rhwysg Teulu de Bohun",
        "Dan deulu de Bohun, ieirll Henffordd, cafodd Castell Aberhonddu ei ddyddiau gorau fel cartref. Ysgrifennodd Lewis iddynt fyw ynddo mewn rhwysg mawr, ac yn nheyrnasiad Edward III iddo gael ei helaethu a’i harddu’n fawr yn null gorau’r oes.[[cite:cb15-lewis-brecon]] Rhoddwyd ffair a barhâi am wyth diwrnod cyn ac wyth diwrnod wedi gŵyl Sant Lleonard. Deuai cymaint o bobl i’r castell, a chymaint o fwyd oedd ei angen arno, nes i’r dref ffynnu fel erioed o’r blaen a mynd yn ‘brif farchnad De Cymru’.[[cite:cb15-lewis-brecon]]",
        "Pan ddaeth etifedd teulu de Bohun, Harri o Bolingbroke, yn Frenin Harri IV yn 1399, aeth arglwyddiaeth Aberhonddu i’r goron.[[cite:cb15-lewis-brecon]]",
        "## Glyndŵr ac Aberhonddu",
        "O fewn ychydig flynyddoedd roedd y Cymry wedi codi gydag Owain Glyndŵr. Ar 24 Mehefin 1403 ymosododd Cymry Brycheiniog ar Gastell Aberhonddu.[[cite:k5-ogs-1403]] Yr haf hwnnw ysgrifennodd Jankyn Hanard, cwnstabl Dinefwr, at ei frawd yn Aberhonddu fod Glyndŵr yn dal y wlad gyfan â 8,240 o waywffyn, a bod Rhys Gethin, buddugwr Bryn Glas, gydag ef.[[cite:f21c-brad-gethin]]",
        "Cymerodd y brenin y perygl o ddifrif. Yn 1404 comisiynwyd yr Arglwydd Audley a Richard Beauchamp, Iarll Warwick, i amddiffyn castell, tref ac arglwyddiaeth Aberhonddu am flwyddyn gyfan, â chant o wŷr arfog a thri chant o saethwyr bwa hir ar geffylau.[[cite:cb15-lewis-brecon]] Roedd angen byddin i ddal un castell yn erbyn tywysog Cymru.",
        "Pan aeth y perygl heibio, rhoddodd Harri IV i fwrdeisiaid Aberhonddu y siarter frenhinol gyntaf a gawsant erioed, yn y bedwaredd flwyddyn ar ddeg o’i deyrnasiad, a chadarnhaodd ei fab Harri V hi ac ychwanegu ati.[[cite:cb15-lewis-brecon]] Felly gadawodd gwrthryfel y Cymry ei ôl ar ryddid y dref yn ogystal ag ar ei muriau.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Buckingham a’r Esgob",
        "Daeth dyddiau enwocaf y castell yn 1483. Roedd Henry Stafford, Dug Buckingham, wedi helpu Rhisiart III i’r orsedd, ac yna cwerylodd ag ef. Gadawodd y llys ac, yng ngeiriau Theophilus Jones, ‘a’i gau ei hun yn ei gastell yn Aberhonddu’.[[cite:cb15-tj-morton]] Roedd Rhisiart wedi rhoi John Morton, Esgob Ely, yn ei ofal, dyn nad ymddiriedai ynddo i garcharor cyffredin.[[cite:cb15-tj-morton,cb15-lewis-brecon]]",
        "Yn y castell bu’r dug a’r esgob yn siarad, a chofnododd y croniclwyr Stow a Speed eu sgwrs yn llawn. Ohoni daeth cynllun i ddod â Harri Tudur, Iarll Richmond, i’r orsedd. Dihangodd Morton i Fflandrys i weithio dros Harri, ac ymbaratôdd y dug i godi.[[cite:cb15-tj-morton]] Gorchmynnodd y brenin i Syr Thomas Vaughan o Dretŵr godi’r wlad ac ymosod ar y castell cyn gynted ag y gadawai’r dug Aberhonddu.[[cite:cb15-tj-morton,cb15-lewis-brecon]] Methodd gwrthryfel Buckingham, ond ddwy flynedd wedyn glaniodd Harri Tudur, ŵyr Owain Tudur o Benmynydd, yn Aberdaugleddau ac ennill y goron ym Maes Bosworth.",
        "Gelwir y gorthwr lle cedwid yr esgob yn Dŵr Ely o hyd. Ysgrifennodd Jones iddo sefyll ar dwmpath yng ngogledd-ddwyrain y castell, ‘a elwir yn dŵr Ely er pan garcharwyd Morton esgob Ely, lle tybir i’r sgwrs â dug Buckingham … ddigwydd’.[[cite:cb15-tj-castle]]",
        "-> place-tretower.html | Llys a Chastell Tretŵr, cartref teulu Vaughan",
        "## Siâp y Castell",
        "Roedd Hugh Thomas, yr herodr, yn byw yn Aberhonddu yn yr 1690au. I’r gorllewin o Honddu, ysgrifennodd, roedd ‘adfail castell mawr ac eang wedi’i godi’n sgwâr ar fwnt uchel iawn, â dau dŵr gwylio ar bob cornel’. Croesai pont garreg o ddau fwa dros Honddu i’r dref, a gellid codi un bwa pan fynnid.[[cite:cb15-tj-town]]",
        "Mesurodd Theophilus Jones y castell yn betryal gan llath wrth wyth deg. Golchai Honddu ei furiau ar y dwyrain a’r de-ddwyrain, a gwarchodai ceunant dwfn y gogledd. Am fod y tir i’r gogledd yn uwch, torrwyd dwy ffos arall ar yr ochr honno, wedi’u llenwi o ffynnon Maendu, a roddai ddŵr i’r castell hefyd.[[cite:cb15-tj-castle]] Roedd y prif borth ar y gorllewin. Rhoddodd y porth cefn ar y dwyrain ei enw i’r Postrwm, y lôn wrth ei ymyl.[[cite:cb15-tj-castle]]",
        "Y tu hwnt i’r ffos orllewinol safai twmpath gwyrdd Baili Glas, lle cynhelid llysoedd arglwyddi Brycheiniog. Roedd ei lys yn eistedd o hyd yn 1694, pan gyflwynwyd gwŷs yno i’r Esgob Watson tra eisteddai wrth ochr y stiward.[[cite:cb15-tj-castle]] Y castell oedd sedd y gyfraith dan arglwyddi’r Mers, ac wedi iddo ddod i’r goron daliai archwiliad y brenin a charchar y sir. Arhosodd y carchar yn y castell hyd 1690, pan godwyd carchar newydd yn y Watton.[[cite:cb15-tj-castle,cb15-lewis-brecon]]",
        "## Ei Dynnu i Lawr yn y Rhyfel Cartref",
        "Nid gwarchae a ddaeth â chastell Aberhonddu i ben, ond ei bobl ei hun. Yn y rhyfel rhwng y brenin a’r Senedd, medd Lewis, dinistriodd pobl Aberhonddu y castell, a adawyd i ddadfeilio er pan ddilëwyd arglwyddiaethau’r Mers, a dymchwel muriau’r dref hefyd, rhag iddynt orfod cynnal garsiwn na dioddef gwarchae.[[cite:cb15-lewis-brecon]] Ysgrifennodd Jones fod mur y dref, â’i ddeg tŵr, wedi sefyll yn gyfan nes tynnu’r castell i lawr yn amser Siarl I.[[cite:cb15-tj-town]]",
        "## Y Castell Heddiw",
        "Mae rhannau o furiau Bernard yn sefyll o hyd. Ysgrifennodd Jones i hen neuadd y castell ddadfeilio tua chanol y 18fed ganrif ac i dŷ modern gymryd ei lle o fewn y muriau, ac yn amser Lewis cynhelid dawnsfeydd yn y Castle Inn yn wythnosau’r brawdlys a’r rasys.[[cite:cb15-tj-castle,cb15-lewis-brecon]] Mae gan y bont at y castell ddau fwa o hyd, â philer enfawr rhyngddynt a gynhaliai’r bont godi gynt.[[cite:cb15-lewis-brecon,cb15-tj-castle]] O’r pontydd dros Honddu, ysgrifennodd Lewis, ceid golygfeydd braf o goedlannau’r priordy a ‘thyrau datgymaledig y castell’.[[cite:cb15-lewis-brecon]]",
        "Ar ei fwnt i’r gogledd-ddwyrain, mae Tŵr Ely yn dal i gofio sgyrsiau nos dug ac esgob.[[cite:cb15-tj-castle]] Ac islaw, lle mae Honddu’n dal i lifo i Wysg, mae’r dref a dyfodd o amgylch y castell yn cadw’r enw Cymraeg a fu ganddi erioed: Aberhonddu.[[cite:f14b-lloyd2-brecon,cb15-lewis-brecon]]",
        "## Rhagor i’w Ddarllen",
        "-> town-brecon.html | Tref Aberhonddu",
        "-> place-bronllys-castle.html | Castell Bronllys",
        "-> battle-mynydd-carn.html | Mynydd Carn, buddugoliaeth Rhys ap Tewdwr",
    ],
)

LONG["dolforwyn"] = dict(
    en=[
        "Dolforwyn Castle stands on a narrow ridge just west of Abermule, high above the valley of the Severn. Llywelyn ap Gruffudd, Prince of Wales, began it in 1273, with a new Welsh town beside it, in plain sight of the king’s castle at Montgomery.[[cite:g06-cadw-dolforwyn,g06-coflein-dolforwyn,t3e-lloyd-dolforwyn]] When Edward I wrote forbidding him to build it, Llywelyn answered that he did not need the king’s permission to build on his own land, and carried on.[[cite:g06-cadw-dolforwyn,g02-cadw-dolforwyn]] Of all the castles of the Welsh princes, none tells more clearly what the Prince of Wales meant to be.",
        "|| Built | 1273, by Llywelyn ap Gruffudd, Prince of Wales[[cite:g06-cadw-dolforwyn,t3e-lloyd-dolforwyn]]",
        "|| Plan | A rectangular keep to the west and a round tower to the east, in a walled court about 70 by 30 metres[[cite:g05-cadw-dolforwyn,g06-coflein-dolforwyn]]",
        "|| Taken | 1277, after a siege of two weeks, ‘through want of water’[[cite:cw-brut-1277,g06-cadw-dolforwyn]]",
        "|| Name | Dolforwyn, ‘the Maiden’s Meadow’[[cite:t3e-lloyd-dolforwyn]]",
        "|| Listed | Grade I, as an important castle of the Welsh princes[[cite:g06-cadw-lb-dolforwyn]]",
        "## The Prince of Wales",
        "Llywelyn ap Gruffudd was the grandson of Llywelyn Fawr. By his victory at Bryn Derwin in 1255 he began to bring Gwynedd together again, and between 1256 and 1267 he reunited the north of Wales from the Dyfi to the Dee and won wide lands in the middle March.[[cite:g05-dwb-llew2]] In 1258, at an assembly of the magnates of all Wales, the lesser princes did him homage, and he began to call himself Prince of Wales.[[cite:g05-lloyd-1256,g05-dwb-llew2]]",
        "The year before, on 2 June 1257, the men of Deheubarth had routed an English-led army at Coed Llathen and Cymerau in the Tywi valley, a victory that marked a great step in the growth of Llywelyn’s reach and power. That same year Henry III came no further than Degannwy, and withdrew to Chester with Llywelyn hanging on the skirts of his army.[[cite:g05-coflein-cymerau,g05-lloyd-1256]]",
        "In September 1267 Henry III made peace with him. On the 29th, Lloyd wrote, ‘the prince of Wales did homage and swore fealty at Rhyd Chwima, the ford of Montgomery’. ‘The Treaty of Montgomery was a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims.’ ‘Since the coming of the Normans no Welsh prince had attained to such a height of authority and landed influence.’[[cite:g07-lloyd-montgomery]] His lands now ran along the southern March from Kerry to Crickhowel.[[cite:g07-lloyd-montgomery]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> event-treaty-of-montgomery.html | The treaty of Montgomery, 1267",
        "## A Challenge to Montgomery",
        "Dolforwyn was built in the best years of Llywelyn’s rule. ‘The principality never wore so flourishing an aspect,’ Lloyd wrote, ‘as in the year or two which preceded its reduction by Edward I.’[[cite:t3e-lloyd-dolforwyn]] Llywelyn held the southern border of Powys through his lordships of Kerry and Cedewain, and in 1273 he made that hold stronger by building in Cedewain, ‘on a rock which frowns above the Severn, the castle of Dolforwyn, a challenge flung out to the royal walls of Montgomery’.[[cite:b3g-lloyd-1273,t3e-lloyd-dolforwyn]]",
        "Montgomery lay only a few miles away across the valley. The first castle there, the timber tower of Hen Domen, was raised by Roger of Montgomery after the Norman conquest of England to watch over the Rhydwyman ford of the Severn.[[cite:g02-powys-hendomen]] The stone castle above the town was begun about 1223 on the orders of Henry III, to answer the growing power of Llywelyn Fawr.[[cite:g02-cadw-montgomery]] Now the grandson of Llywelyn Fawr was raising a castle of his own within sight of it.",
        "Montgomery has its own place in Welsh history. The treaty of 1267 that made Llywelyn Prince of Wales takes its name from the town, the poet George Herbert came of the Herberts of Montgomery, and Owain Glyndŵr most likely attacked the town in August 1401.[[cite:g07-lloyd-montgomery,pt-herbert-dwb,k5-ogs-1401]]",
        "-> place-montgomery-castle.html | Montgomery Castle, across the valley",
        "## The King’s Letter",
        "The king’s council heard of the work quickly. On 23 June 1273 Llywelyn was ordered to stop building a castle at ‘Abrunol’, which is Abermule. Lloyd had no doubt that this was Dolforwyn, though the castle is first named in the Brut under the year 1274.[[cite:f23b-lloyd2-powys,t3e-lloyd-dolforwyn]]",
        "Llywelyn’s answer is one of the proudest in Welsh history. He did not need the king’s permission, he said, to build on his own land, and the work went on.[[cite:g06-cadw-dolforwyn,g02-cadw-dolforwyn]] Beside the castle he founded a small town, a Welsh borough to trade in the Severn valley, the borough of Abermule.[[cite:g06-cadw-dolforwyn,g05-dwb-llew2]]",
        "## Building on the Ridge",
        "Dolforwyn stands on a sharp ridge with steep slopes to the north and south, an excellent place to defend.[[cite:g05-cadw-dolforwyn]] Its builders quarried their stone from the ridge itself. The rectangular keep, on the highest point at the west end, came first, probably built by Llywelyn in 1273 to 1277, and it was followed quite quickly by a substantial round tower at the east end and the curtain walls.[[cite:g05-cadw-dolforwyn,g06-cadw-lb-dolforwyn]]",
        "Between the two towers lay a long courtyard about 70 metres by 30, with massive ditches cut across the ridge. A third tower, D-shaped, stood out from the north wall, and a two-storey range stood beside the round tower. The main entrance was reached by a great ramp about 50 metres long and 15 wide.[[cite:t3e-coflein-dolforwyn-plan,g06-coflein-dolforwyn]]",
        "A deep ditch cut in the rock divided the courtyard in two, crossed by a bridge of stone. The Royal Commission thinks it may have made two courts, each with its own great tower, as at Ewloe and Criccieth, both castles of the princes of Gwynedd.[[cite:t3e-coflein-dolforwyn-plan,g05-cadw-dolforwyn]] Round the courtyard stood ranges of rooms and an aisled hall, and in a room at the south-west corner there were two round ovens.[[cite:g05-cadw-dolforwyn]] Cadw counts Dolforwyn an important example of a castle of the Welsh princes, keeping exceptionally clear evidence of its 13th-century form.[[cite:g05-cadw-dolforwyn]]",
        "-> place-ewloe.html | Ewloe Castle, another castle of the princes",
        "-> place-cricieth.html | Criccieth Castle",
        "## The Borough of Dolforwyn",
        "Beyond the castle walls, on the flat ground of the ridge, lie the earthworks of Llywelyn’s town.[[cite:g06-cadw-lb-dolforwyn,g05-cadw-dolforwyn]] It was a bold idea. The Marcher lords and the king had planted towns beside their castles all over Wales, and now the Prince of Wales was doing the same, with a market and burgesses of his own in the rich valley of the Severn.[[cite:g06-coflein-dolforwyn,t3e-lloyd-dolforwyn]]",
        "The borough did not last long after the prince’s fall. The Royal Commission records that the new borough was removed and replaced by Newtown, a few miles up the valley.[[cite:t3e-coflein-dolforwyn-plan]]",
        "-> town-abermule.html | Abermule, below the castle",
        "## Low Easter, 1274",
        "Within a year of its building Dolforwyn was a place where the Prince of Wales held court on the edge of Powys. The Brut records that about Low Easter in 1274 Llywelyn came to the castle of Dolforwyn and summoned to him Gruffudd ap Gwenwynwyn, the lord of southern Powys.[[cite:t3pa-brut-1274]] Gruffudd had ruled almost the whole of the later Montgomeryshire from his castle at Pool, and until 1274 he had been Llywelyn’s firm ally, riding with him against Caerphilly in 1271.[[cite:f23b-lloyd2-powys]]",
        "At Dolforwyn, the chronicle says, Llywelyn took from Gruffudd the cantref of Arwystli and thirteen townships of Cyfeiliog beyond the Dyfi, in Rhiw Helyg, and he took Owain, Gruffudd’s eldest son, back with him to Gwynedd.[[cite:t3pa-brut-1274]] Lloyd placed the meeting in April, and wrote that Owain was given up as a hostage for his father’s good faith.[[cite:t3pa-lloyd-powys]]",
        "Later that year Gruffudd left Pool by night with his household and went to Shrewsbury. His men held the castle at Pool against the prince and flew the banner of Powys from its highest tower. Llywelyn answered at once. He took the castle, destroyed it, and occupied all of Gruffudd’s lands.[[cite:t3pa-lloyd-powys]] Now the new castle above the Severn stood in the middle of a country ruled by the Prince of Wales.",
        "## Three Armies Against Wales",
        "That strength did not go unanswered for long. The Brut records that in 1276 Llywelyn sent messenger after messenger to the king’s court to make peace, without success, and that about Candlemas the king held a council at Worcester and planned three armies against Wales.[[cite:t3pa-brut-1276]] One was to go by Montgomery, led by the Earl of Lincoln and Roger Mortimer. The Earl of Hereford took Brycheiniog, and the third army went to Carmarthen and Ceredigion under Payn de Chaworth.[[cite:t3pa-brut-1276]]",
        "J. E. Morris, who studied the pay rolls of these wars, found that a strong paid squadron under Henry de Lacy, Earl of Lincoln, reached the border by the end of January 1277. Without the earl himself it was exactly a hundred lances strong, under bannerets such as John de Vescy and Otto de Grandison. With the king’s household horsemen it made a force of 148 lances, and it pushed along the Severn towards Dolforwyn.[[cite:t3pa-morris-1277,b3g-morris-1277]]",
        "## Through Want of Water",
        "The castle was still unfinished when the English came.[[cite:g06-coflein-dolforwyn]] Its garrison held out for two weeks. The Brut records that the Earl of Lincoln and Roger Mortimer took Dolforwyn after a fortnight, ‘through want of water’.[[cite:cw-brut-1277,g06-cadw-dolforwyn]] It was not the strength of the walls that failed, but the water on the high, dry ridge.",
        "Morris wrote that the taking of Dolforwyn, and then of Builth, cleared the whole central March and ‘completely overthrew Llewelyn’s power on the Severn’.[[cite:b3g-morris-1277]] The war was soon over. On the calends of winter Llywelyn came to the king at Rhuddlan and made his peace, and at Christmas he went to London and did homage. The next year, at the door of the great church at Worcester, the king and his brother Edmund gave Llywelyn his bride, their cousin Eleanor de Montfort, and the next day, the Brut says, ‘Llywelyn and Eleanor joyfully returned to Wales’.[[cite:cw-brut-1277]]",
        "-> battle-dolforwyn.html | The siege of Dolforwyn, 1277",
        "## Mortimer’s Castle",
        "Dolforwyn did not come back to Llywelyn. For a time it was held in the king’s own name, with Builth, and Mortimer kept his command at Montgomery with 800 marks for garrisons.[[cite:t3pa-morris-1277]] Then the king gave Dolforwyn to Roger Mortimer, who held four castles on the middle March: Radnor, Cefnllys, Dinbod and Dolforwyn.[[cite:f21a-morris-dolforwyn]] When war came again in 1282, Mortimer garrisoned Dolforwyn at his own cost with eight horsemen and twenty foot soldiers.[[cite:t3pa-morris-1282]]",
        "In the early 14th century the Mortimers adapted the castle, adding a hall, stores, a bakehouse and a brewhouse.[[cite:g06-coflein-dolforwyn]] In 1321 and 1322, when it was in the king’s hands, its contents were written down in an inventory. By 1398 it was ruinous.[[cite:g06-cadw-lb-dolforwyn]] Even so, when Owain Glyndŵr rose, the old castle still counted. On 28 November 1401 Hugh, Lord Burnell, was given charge of the castles of Montgomery, Dolforwyn and Kenlles.[[cite:b3h-wylie-1401]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## The Maiden’s Meadow",
        "The name Dolforwyn means ‘the Maiden’s Meadow’, and Lloyd found it as a township in the parish of Betws Cedewain.[[cite:t3e-lloyd-dolforwyn]] Thomas Pennant believed the name went back to the oldest story of the river below. Geoffrey of Monmouth and Brut y Brenhinedd tell that Habren, daughter of King Locrinus, was drowned in the river, which was named Hafren after her, and Pennant thought Dolforwyn might be the place where it happened.[[cite:g77-wcd-locrinus]] Gerald of Wales knew the story too: the Severn, he wrote, was called in British Hafren, from the daughter of Locrinus.[[cite:g77-gerald-desc-rivers]]",
        "## Found Again",
        "For six hundred years the walls of Dolforwyn lay under turf and trees. Between 1981 and 2002 the castle was cleared, excavated under Dr Lawrence Butler and made safe for visitors.[[cite:g06-coflein-dolforwyn,g06-cadw-lb-dolforwyn]] The digging gave the castle back its plan, and with it the evidence that the keep was Llywelyn’s own work.[[cite:g05-cadw-dolforwyn,g06-cadw-lb-dolforwyn]]",
        "Cadw cares for the castle today. It is open all year and reached by a steep path from the road west of Abermule, and Cadw now uses its Welsh name, Castell Dolforwyn, in English too.[[cite:g06-cadw-dolforwyn,g77-gov-cadwnames]]",
        "## The Valley Below",
        "From the ridge the whole valley lies open. Samuel Lewis, writing in 1849, thought the road from Brynderwen bridge to Garthmael one of the loveliest in that part of Wales: the high ground to the north planted with trees from foot to summit, the Severn winding below, and every tint of autumn on the wooded heights.[[cite:t3pa-lewis-bettws]] Up the valley lies Newtown, which grew great on flannel, and on the right of the road to Welshpool ran the Roman road from Caersws to the Gaer near Montgomery, so that the valley had been a highway long before any prince built there.[[cite:t3pa-lewis-newtown]]",
        "The castle stands in the parish of Betws Cedewain, on the little river Bechan. Its church is dedicated to St Beuno and once belonged to the Cistercian nuns of Llanllugan. Its handsome tower was built in 1531 by John ab Meredith, whose brass, with a Latin inscription, is set on a tablet of porphyry in the chancel.[[cite:t3pa-lewis-bettws]]",
        "Lewis also noted the remains of the castle of Dolforwyn near Newtown, and Dolforwyn Hall among the houses of the neighbourhood. In his day the town had some seven thousand people and made flannel from fine Welsh wool and the soft water of the Severn. The Long Bridge of three arches had crossed the river since 1827, and Charles I, in the Civil War, had stayed two days and nights at Newtown Hall with Sir John Pryce.[[cite:t3pa-lewis-newtown]]",
        "It was this ridge that the Prince of Wales chose in 1273: a rock above the Severn, in sight of the king’s walls, on land he called his own.[[cite:b3g-lloyd-1273,g06-cadw-dolforwyn]]",
        "## More to Read",
        "-> person-gwenwynwyn.html | Gwenwynwyn, prince of Powys, father of Gruffudd",
        "-> place-powis.html | Powis Castle, the castle of Pool",
        "-> town-newtown.html | Newtown",
    ],
    cy=[
        "Saif Castell Dolforwyn ar grib gul ychydig i’r gorllewin o Aber-miwl, yn uchel uwchben dyffryn Hafren. Dechreuodd Llywelyn ap Gruffudd, Tywysog Cymru, ei godi yn 1273, gyda thref Gymreig newydd wrth ei ymyl, yng ngolwg castell y brenin yn Nhrefaldwyn.[[cite:g06-cadw-dolforwyn,g06-coflein-dolforwyn,t3e-lloyd-dolforwyn]] Pan ysgrifennodd Edward I i’w wahardd rhag ei godi, atebodd Llywelyn nad oedd angen caniatâd y brenin arno i adeiladu ar ei dir ei hun, a daliodd ati.[[cite:g06-cadw-dolforwyn,g02-cadw-dolforwyn]] O holl gestyll y tywysogion Cymreig, does yr un yn dangos yn gliriach beth a fwriadai Tywysog Cymru fod.",
        "|| Codwyd | 1273, gan Lywelyn ap Gruffudd, Tywysog Cymru[[cite:g06-cadw-dolforwyn,t3e-lloyd-dolforwyn]]",
        "|| Cynllun | Gorthwr petryal i’r gorllewin a thŵr crwn i’r dwyrain, mewn cwrt caerog tua 70 wrth 30 metr[[cite:g05-cadw-dolforwyn,g06-coflein-dolforwyn]]",
        "|| Cipiwyd | 1277, ar ôl gwarchae o bythefnos, ‘o eisiau dŵr’[[cite:cw-brut-1277,g06-cadw-dolforwyn]]",
        "|| Enw | Dolforwyn, ‘dôl y forwyn’[[cite:t3e-lloyd-dolforwyn]]",
        "|| Rhestrwyd | Gradd I, fel castell pwysig gan y tywysogion Cymreig[[cite:g06-cadw-lb-dolforwyn]]",
        "## Tywysog Cymru",
        "Ŵyr Llywelyn Fawr oedd Llywelyn ap Gruffudd. Drwy ei fuddugoliaeth ym Mryn Derwin yn 1255 dechreuodd uno Gwynedd eto, a rhwng 1256 a 1267 ailunodd ogledd Cymru o Ddyfi i Ddyfrdwy ac ennill tiroedd eang yng nghanol y Mers.[[cite:g05-dwb-llew2]] Yn 1258, mewn cynulliad o fawrion Cymru gyfan, gwnaeth y mân dywysogion wrogaeth iddo, a dechreuodd alw’i hun yn Dywysog Cymru.[[cite:g05-lloyd-1256,g05-dwb-llew2]]",
        "Y flwyddyn cynt, ar 2 Mehefin 1257, roedd gwŷr Deheubarth wedi chwalu byddin dan arweiniad Seisnig yng Nghoed Llathen a Chymerau yn nyffryn Tywi, buddugoliaeth a nododd gam mawr yn nhwf cyrhaeddiad a grym Llywelyn. Yr un flwyddyn ni ddaeth Harri III ymhellach na Degannwy, a chiliodd i Gaer gyda Llywelyn yn dynn ar sodlau ei fyddin.[[cite:g05-coflein-cymerau,g05-lloyd-1256]]",
        "Ym mis Medi 1267 gwnaeth Harri III heddwch ag ef. Ar y 29ain, ysgrifennodd Lloyd, ‘gwnaeth tywysog Cymru wrogaeth a thyngu llw o ffyddlondeb yn Rhyd Chwima, rhyd Trefaldwyn’. ‘Roedd Cytundeb Trefaldwyn yn fuddugoliaeth ryfeddol i Lywelyn, yng nghyflawnder ei gydnabyddiaeth o’i hawliau.’ ‘Er dyfodiad y Normaniaid nid oedd yr un tywysog Cymreig wedi cyrraedd y fath uchder o awdurdod a dylanwad tiriogaethol.’[[cite:g07-lloyd-montgomery]] Ymestynnai ei diroedd yn awr ar hyd y Mers deheuol o Geri i Grucywel.[[cite:g07-lloyd-montgomery]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "## Her i Drefaldwyn",
        "Codwyd Dolforwyn ym mlynyddoedd gorau teyrnasiad Llywelyn. ‘Ni wisgodd y dywysogaeth erioed wedd mor llewyrchus,’ ysgrifennodd Lloyd, ‘ag yn y flwyddyn neu ddwy cyn ei darostwng gan Edward I.’[[cite:t3e-lloyd-dolforwyn]] Daliai Llywelyn ffin ddeheuol Powys drwy ei arglwyddiaethau Ceri a Chedewain, ac yn 1273 cryfhaodd ei afael drwy godi yng Nghedewain, ‘ar graig sy’n gwgu uwchben Hafren, gastell Dolforwyn, her a daflwyd at furiau brenhinol Trefaldwyn’.[[cite:b3g-lloyd-1273,t3e-lloyd-dolforwyn]]",
        "Dim ond ychydig filltiroedd i ffwrdd ar draws y dyffryn roedd Trefaldwyn. Codwyd y castell cyntaf yno, tŵr pren Hen Domen, gan Roger o Drefaldwyn wedi’r goresgyniad Normanaidd ar Loegr i wylio rhyd Rhydwyman ar afon Hafren.[[cite:g02-powys-hendomen]] Dechreuwyd y castell carreg uwchben y dref tua 1223 ar orchymyn Harri III, i ateb grym cynyddol Llywelyn Fawr.[[cite:g02-cadw-montgomery]] Yn awr roedd ŵyr Llywelyn Fawr yn codi castell ei hun yng ngolwg hwnnw.",
        "Mae gan Drefaldwyn ei lle ei hun yn hanes Cymru. Ar ôl y dref yr enwir cytundeb 1267 a wnaeth Lywelyn yn Dywysog Cymru, o Herbertiaid Trefaldwyn y daeth y bardd George Herbert, ac mae’n debyg i Owain Glyndŵr ymosod ar y dref ym mis Awst 1401.[[cite:g07-lloyd-montgomery,pt-herbert-dwb,k5-ogs-1401]]",
        "-> place-montgomery-castle.html | Castell Trefaldwyn, ar draws y dyffryn",
        "## Llythyr y Brenin",
        "Clywodd cyngor y brenin am y gwaith yn fuan. Ar 23 Mehefin 1273 gorchmynnwyd Llywelyn i roi’r gorau i godi castell yn ‘Abrunol’, sef Aber-miwl. Nid oedd gan Lloyd amheuaeth mai Dolforwyn oedd hwn, er mai dan y flwyddyn 1274 y caiff y castell ei enwi gyntaf yn y Brut.[[cite:f23b-lloyd2-powys,t3e-lloyd-dolforwyn]]",
        "Mae ateb Llywelyn ymhlith y balchaf yn hanes Cymru. Nid oedd angen caniatâd y brenin arno, meddai, i adeiladu ar ei dir ei hun, ac aeth y gwaith yn ei flaen.[[cite:g06-cadw-dolforwyn,g02-cadw-dolforwyn]] Wrth ymyl y castell sefydlodd dref fechan, bwrdeistref Gymreig i fasnachu yn nyffryn Hafren, bwrdeistref Aber-miwl.[[cite:g06-cadw-dolforwyn,g05-dwb-llew2]]",
        "## Adeiladu ar y Grib",
        "Saif Dolforwyn ar grib finiog â llethrau serth i’r gogledd a’r de, lle rhagorol i’w amddiffyn.[[cite:g05-cadw-dolforwyn]] Cloddiodd ei adeiladwyr eu cerrig o’r grib ei hun. Daeth y gorthwr petryal, ar y man uchaf ym mhen gorllewinol y grib, yn gyntaf, a godwyd gan Lywelyn yn 1273 i 1277 mae’n debyg, a’i ddilyn yn weddol fuan gan dŵr crwn sylweddol yn y pen dwyreiniol a’r llenfuriau.[[cite:g05-cadw-dolforwyn,g06-cadw-lb-dolforwyn]]",
        "Rhwng y ddau dŵr roedd cwrt hir tua 70 metr wrth 30, â ffosydd enfawr wedi’u torri ar draws y grib. Ymwthiai trydydd tŵr, siâp D, o’r mur gogleddol, a safai rhes ddeulawr wrth ymyl y tŵr crwn. Cyrhaeddid y brif fynedfa ar hyd ramp mawr tua 50 metr o hyd a 15 o led.[[cite:t3e-coflein-dolforwyn-plan,g06-coflein-dolforwyn]]",
        "Rhannai ffos ddofn wedi’i thorri yn y graig y cwrt yn ddau, a phont o gerrig drosti. Mae’r Comisiwn Brenhinol yn tybio y gallai fod wedi gwneud dau gwrt, pob un â’i dŵr mawr ei hun, fel yn Ewlo a Chricieth, dau o gestyll tywysogion Gwynedd.[[cite:t3e-coflein-dolforwyn-plan,g05-cadw-dolforwyn]] O amgylch y cwrt safai rhesi o ystafelloedd a neuadd ag eiliau, ac mewn ystafell yn y gornel dde-orllewinol roedd dau bopty crwn.[[cite:g05-cadw-dolforwyn]] Mae Cadw yn cyfrif Dolforwyn yn enghraifft bwysig o gastell gan y tywysogion Cymreig, sy’n cadw tystiolaeth arbennig o glir o’i ffurf yn y 13eg ganrif.[[cite:g05-cadw-dolforwyn]]",
        "-> place-ewloe.html | Castell Ewlo, castell arall gan y tywysogion",
        "-> place-cricieth.html | Castell Cricieth",
        "## Bwrdeistref Dolforwyn",
        "Y tu hwnt i furiau’r castell, ar dir gwastad y grib, mae gwrthgloddiau tref Llywelyn.[[cite:g06-cadw-lb-dolforwyn,g05-cadw-dolforwyn]] Syniad beiddgar oedd hwn. Roedd arglwyddi’r Mers a’r brenin wedi plannu trefi wrth eu cestyll ar hyd a lled Cymru, ac yn awr roedd Tywysog Cymru yn gwneud yr un peth, gyda marchnad a bwrdeisiaid ei hun yn nyffryn cyfoethog Hafren.[[cite:g06-coflein-dolforwyn,t3e-lloyd-dolforwyn]]",
        "Ni pharhaodd y fwrdeistref yn hir wedi cwymp y tywysog. Mae’r Comisiwn Brenhinol yn cofnodi i’r fwrdeistref newydd gael ei symud a’i disodli gan y Drenewydd, ychydig filltiroedd i fyny’r dyffryn.[[cite:t3e-coflein-dolforwyn-plan]]",
        "-> town-abermule.html | Aber-miwl, islaw’r castell",
        "## Pasg Bach, 1274",
        "O fewn blwyddyn i’w godi roedd Dolforwyn yn lle i Dywysog Cymru gynnal llys ar ymyl Powys. Mae’r Brut yn cofnodi i Lywelyn ddod i gastell Dolforwyn tua’r Pasg Bach yn 1274 a gwysio ato Gruffudd ap Gwenwynwyn, arglwydd de Powys.[[cite:t3pa-brut-1274]] Roedd Gruffudd wedi rheoli bron y cyfan o Sir Drefaldwyn ddiweddarach o’i gastell yn y Trallwng, a hyd 1274 bu’n gynghreiriad cadarn i Lywelyn, gan farchogaeth gydag ef yn erbyn Caerffili yn 1271.[[cite:f23b-lloyd2-powys]]",
        "Yn Nolforwyn, medd y cronicl, cymerodd Llywelyn oddi ar Ruffudd gantref Arwystli a thair trefgordd ar ddeg o Gyfeiliog y tu hwnt i Ddyfi, yn Rhiw Helyg, a chludodd Owain, mab hynaf Gruffudd, gydag ef yn ôl i Wynedd.[[cite:t3pa-brut-1274]] Gosododd Lloyd y cyfarfod ym mis Ebrill, ac ysgrifennodd i Owain gael ei roi’n wystl dros ffyddlondeb ei dad.[[cite:t3pa-lloyd-powys]]",
        "Yn ddiweddarach y flwyddyn honno gadawodd Gruffudd y Trallwng liw nos gyda’i deulu a mynd i Amwythig. Daliodd ei wŷr y castell yn y Trallwng yn erbyn y tywysog a chodi baner Powys ar ei dŵr uchaf. Atebodd Llywelyn ar unwaith. Cipiodd y castell, ei ddinistrio, a meddiannu holl diroedd Gruffudd.[[cite:t3pa-lloyd-powys]] Yn awr safai’r castell newydd uwchben Hafren yng nghanol gwlad a reolid gan Dywysog Cymru.",
        "## Tair Byddin yn Erbyn Cymru",
        "Nid hir y bu’r nerth hwnnw heb ei ateb. Dywed y Brut i Lywelyn anfon negesydd ar ôl negesydd i lys y brenin yn 1276 i wneud heddwch, heb lwyddo, ac i’r brenin tua Gŵyl Fair y Canhwyllau gynnal cyngor yng Nghaerwrangon a threfnu tair byddin yn erbyn Cymru.[[cite:t3pa-brut-1276]] Roedd un i fynd heibio i Drefaldwyn, dan arweiniad Iarll Lincoln a Roger Mortimer. Cipiodd Iarll Henffordd Frycheiniog, ac aeth y drydedd fyddin i Gaerfyrddin a Cheredigion dan Payn de Chaworth.[[cite:t3pa-brut-1276]]",
        "Cafodd J. E. Morris, a astudiodd roliau tâl y rhyfeloedd hyn, fod sgwadron cyflogedig cryf dan Henry de Lacy, Iarll Lincoln, wedi cyrraedd y ffin erbyn diwedd Ionawr 1277. Heb yr iarll ei hun roedd yn union gant o waywffyn o gryfder, dan fanerwyr megis John de Vescy ac Otto de Grandison. Gyda marchogion teulu’r brenin gwnâi lu o 148 o waywffyn, a gwthiodd ar hyd Hafren tua Dolforwyn.[[cite:t3pa-morris-1277,b3g-morris-1277]]",
        "## O Eisiau Dŵr",
        "Roedd y castell heb ei orffen o hyd pan ddaeth y Saeson.[[cite:g06-coflein-dolforwyn]] Daliodd ei garsiwn allan am bythefnos. Dywed y Brut i Iarll Lincoln a Roger Mortimer gipio Dolforwyn ar ôl pythefnos, ‘o eisiau dŵr’.[[cite:cw-brut-1277,g06-cadw-dolforwyn]] Nid nerth y muriau a fethodd, ond y dŵr ar y grib uchel, sych.",
        "Ysgrifennodd Morris i gipio Dolforwyn, ac yna Lanfair-ym-Muallt, glirio holl ganol y Mers a ‘dymchwel grym Llywelyn ar Hafren yn llwyr’.[[cite:b3g-morris-1277]] Buan y daeth y rhyfel i ben. Ar galan gaeaf daeth Llywelyn at y brenin yn Rhuddlan a gwneud ei heddwch, ac adeg y Nadolig aeth i Lundain a gwneud gwrogaeth. Y flwyddyn ganlynol, wrth ddrws yr eglwys fawr yng Nghaerwrangon, rhoddodd y brenin a’i frawd Edmund i Lywelyn ei briodferch, eu cyfnither Elinor de Montfort, a thrannoeth, medd y Brut, ‘dychwelodd Llywelyn ac Elinor yn llawen i Gymru’.[[cite:cw-brut-1277]]",
        "-> battle-dolforwyn.html | Gwarchae Dolforwyn, 1277",
        "## Castell Mortimer",
        "Ni ddaeth Dolforwyn yn ôl i Lywelyn. Am gyfnod fe’i daliwyd yn enw’r brenin ei hun, gyda Llanfair-ym-Muallt, a chadwodd Mortimer ei awdurdod yn Nhrefaldwyn gydag 800 marc at garsiynau.[[cite:t3pa-morris-1277]] Yna rhoddodd y brenin Ddolforwyn i Roger Mortimer, a ddaliai bedwar castell yng nghanol y Mers: Maesyfed, Cefnllys, Dinbod a Dolforwyn.[[cite:f21a-morris-dolforwyn]] Pan ddaeth rhyfel eto yn 1282, gosododd Mortimer garsiwn yn Nolforwyn ar ei draul ei hun o wyth marchog ac ugain o wŷr traed.[[cite:t3pa-morris-1282]]",
        "Yn gynnar yn y 14eg ganrif addasodd teulu Mortimer y castell, gan ychwanegu neuadd, stordai, popty a bragdy.[[cite:g06-coflein-dolforwyn]] Yn 1321 a 1322, pan oedd yn nwylo’r brenin, cofnodwyd ei gynnwys mewn rhestr. Erbyn 1398 roedd yn adfail.[[cite:g06-cadw-lb-dolforwyn]] Er hynny, pan gododd Owain Glyndŵr, roedd yr hen gastell yn dal i gyfrif. Ar 28 Tachwedd 1401 rhoddwyd gofal cestyll Trefaldwyn, Dolforwyn a Chenlles i Hugh, yr Arglwydd Burnell.[[cite:b3h-wylie-1401]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Dôl y Forwyn",
        "Ystyr yr enw Dolforwyn yw ‘dôl y forwyn’, a chafodd Lloyd hyd iddo fel trefgordd ym mhlwyf Betws Cedewain.[[cite:t3e-lloyd-dolforwyn]] Credai Thomas Pennant fod yr enw’n mynd yn ôl at stori hynaf yr afon islaw. Mae Sieffre o Fynwy a Brut y Brenhinedd yn adrodd i Habren, merch y Brenin Locrinus, gael ei boddi yn yr afon, a enwyd yn Hafren ar ei hôl, a thybiai Pennant mai Dolforwyn efallai oedd y lle y digwyddodd hynny.[[cite:g77-wcd-locrinus]] Gwyddai Gerallt Gymro’r stori hefyd: gelwid Hafren yn y Frythoneg, ysgrifennodd, ar ôl merch Locrinus.[[cite:g77-gerald-desc-rivers]]",
        "## Ei Ddarganfod Eto",
        "Am chwe chan mlynedd gorweddai muriau Dolforwyn dan dywarchen a choed. Rhwng 1981 a 2002 cliriwyd y castell, ei gloddio dan Dr Lawrence Butler a’i wneud yn ddiogel i ymwelwyr.[[cite:g06-coflein-dolforwyn,g06-cadw-lb-dolforwyn]] Rhoddodd y cloddio ei gynllun yn ôl i’r castell, a chydag ef y dystiolaeth mai gwaith Llywelyn ei hun oedd y gorthwr.[[cite:g05-cadw-dolforwyn,g06-cadw-lb-dolforwyn]]",
        "Mae Cadw yn gofalu am y castell heddiw. Mae ar agor drwy’r flwyddyn a cheir ato ar hyd llwybr serth o’r ffordd i’r gorllewin o Aber-miwl, ac mae Cadw bellach yn defnyddio’i enw Cymraeg, Castell Dolforwyn, yn Saesneg hefyd.[[cite:g06-cadw-dolforwyn,g77-gov-cadwnames]]",
        "## Y Dyffryn Islaw",
        "O’r grib mae’r dyffryn cyfan yn agored. Credai Samuel Lewis, yn ysgrifennu yn 1849, fod y ffordd o bont Brynderwen i Garthmael ymhlith y harddaf yn y rhan honno o Gymru: y tir uchel i’r gogledd wedi’i blannu â choed o’r gwaelod i’r copa, Hafren yn ymdroelli islaw, a phob lliw’r hydref ar y llethrau coediog.[[cite:t3pa-lewis-bettws]] I fyny’r dyffryn mae’r Drenewydd, a dyfodd yn fawr ar wlanen, ac ar y dde i’r ffordd i’r Trallwng rhedai’r ffordd Rufeinig o Gaersŵs i’r Gaer ger Trefaldwyn, fel bod y dyffryn yn briffordd ymhell cyn i unrhyw dywysog adeiladu yno.[[cite:t3pa-lewis-newtown]]",
        "Saif y castell ym mhlwyf Betws Cedewain, ar yr afon fach Bechan. Mae ei heglwys wedi’i chysegru i Feuno Sant ac roedd unwaith yn eiddo i leianod Sistersaidd Llanllugan. Codwyd ei thŵr hardd yn 1531 gan John ab Meredith, y gosodwyd ei bres, ag arysgrif Ladin, ar lechen o borffyri yn y gangell.[[cite:t3pa-lewis-bettws]]",
        "Nododd Lewis hefyd olion castell Dolforwyn ger y Drenewydd, a Neuadd Dolforwyn ymhlith tai’r gymdogaeth. Yn ei ddydd roedd gan y dref ryw saith mil o bobl, a gwnâi wlanen o wlân Cymreig cain a dŵr meddal Hafren. Croesai’r Bont Hir o dri bwa yr afon er 1827, a buasai Siarl I, yn y Rhyfel Cartref, yn aros ddeuddydd a dwy noson yn Neuadd y Drenewydd gyda Syr John Pryce.[[cite:t3pa-lewis-newtown]]",
        "Y grib hon a ddewisodd Tywysog Cymru yn 1273: craig uwchben Hafren, yng ngolwg muriau’r brenin, ar dir a alwai’n eiddo iddo’i hun.[[cite:b3g-lloyd-1273,g06-cadw-dolforwyn]]",
        "## Rhagor i’w Ddarllen",
        "-> person-gwenwynwyn.html | Gwenwynwyn, tywysog Powys, tad Gruffudd",
        "-> place-powis.html | Castell Powys, castell y Trallwng",
        "-> town-newtown.html | Y Drenewydd",
    ],
)

PLACES = [
    ("wiston-castle", "Wiston Castle", "Castell Cas-wis", "medieval", 51.8268, -4.8698, "c. 1110", "castle", "",
     "Wizo the Fleming’s motte and bailey in the heart of Pembrokeshire, with its stone shell keep: taken by the princes of Wales in 1146, by Hywel Sais in 1193 and by Llywelyn Fawr in 1220.",
     "Mwnt a beili Wizo’r Ffleming yng nghanol Sir Benfro, â’i orthwr cragen o gerrig: a gipiwyd gan dywysogion Cymru yn 1146, gan Hywel Sais yn 1193 a chan Lywelyn Fawr yn 1220."),
    ("aberdyfi-castle", "Aberdyfi Castle", "Castell Aberdyfi", "medieval", 52.5545, -3.9300, "1156", "castle", "",
     "The castle the Lord Rhys raised in 1156 at the ford of the Dyfi, probably at Tomen Las near Glandyfi, to keep Owain Gwynedd out of Ceredigion, on the estuary where Llywelyn Fawr held the council of 1216.",
     "Y castell a gododd yr Arglwydd Rhys yn 1156 wrth ryd afon Dyfi, yn Nhomen Las ger Glandyfi mae’n debyg, i gadw Owain Gwynedd allan o Geredigion, ar yr aber lle cynhaliodd Llywelyn Fawr gyngor 1216."),
    ("brecon-castle", "Brecon Castle", "Castell Aberhonddu", "medieval", 51.9488, -3.3925, "c. 1093", "castle", "",
     "Bernard de Neufmarché’s castle where the Honddu meets the Usk: besieged by Llywelyn Fawr in 1233, held by Llywelyn ap Gruffudd after 1267, and the prison of Bishop Morton in the Ely Tower in 1483.",
     "Castell Bernard de Neufmarché lle cyferfydd Honddu a Wysg: bu Llywelyn Fawr yn gwarchae arno yn 1233, daliodd Llywelyn ap Gruffudd ef wedi 1267, ac yn Nhŵr Ely y carcharwyd yr Esgob Morton yn 1483."),
]

PHOTOS = {
    "wiston-castle": ("Interior_of_Wiston_Castle,_Pembrokeshire.jpg", "Inside the shell keep of Wiston Castle", "Y tu mewn i orthwr cragen Castell Cas-wis",
                      "Xyphoid, CC BY-SA 4.0"),
    "aberdyfi-castle": ("Aberdyfi 1.jpg", "The Dyfi estuary at Aberdyfi, the river the Lord Rhys guarded", "Aber Dyfi yn Aberdyfi, yr afon a warchododd yr Arglwydd Rhys",
                        "Jrfw51, CC BY-SA 3.0"),
    "brecon-castle": ("Brecon Castle (geograph 4250259).jpg", "Brecon Castle above the Honddu", "Castell Aberhonddu uwchben Honddu",
                      "Philip Pankhurst, CC BY-SA 2.0"),
}
