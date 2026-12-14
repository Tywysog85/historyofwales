"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b17:
Tomen y Mur (place id "tomenymur", place-tomenymur.html), Tretower Court and Castle (place id "tretower",
place-tretower.html), Twthill, the first castle of Rhuddlan (new place "twthill-castle") and Usk Castle (new place
"usk-castle"). Same format as src/place_long.py. Note for helpers: the castle list's "Twtil, Castle Motte" (Q7859519) is the
motte at Rhuddlan, Denbighshire, built for Robert of Rhuddlan in 1073, not Twt Hill at Caernarfon (the 1461 battle,
battle-twt-hill.html), so this page is about the Rhuddlan mound.

The old LONG/GROW/ADD text for Tomen y Mur and Tretower was rewritten whole here and taken out of place_long_roman.py,
place_grow_roman.py, five_gsd4c.py, five_ten_ai30b.py, place_long_glyndwr_b.py, place_grow_glyndwr_b.py, five_b32c.py and
five_tenp3c.py (their CITES stay and are reused here).

New sources, prefix cb17-, each opened and read on 4 December 2026: J. E. Lloyd, A History of Wales (1911), vols I and II;
Thomas Pennant, Tours in Wales, vol. II (1883 edition); Brut y Tywysogion, ed. John Williams ab Ithel (1860); Gerald of
Wales, Itinerary through Wales (Everyman edition); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History
Online: Rhuddlan); William Coxe, An Historical Tour in Monmouthshire (1801); G. T. Clark, Mediaeval Military Architecture in
England (1884), vols I and II. Left out for want of a source that could be opened: Usk Castle's modern owners and opening;
the height of the Twthill mound.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_GER = ("Gerald of Wales, trans. Sir Richard Colt Hoare (London: J. M. Dent, Everyman’s Library, 1908); Internet Archive",
        "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Llundain: J. M. Dent, Everyman’s Library, 1908); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive", "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_CLARK = ("George T. Clark (London: Wyman and Sons, 1884); Internet Archive", "George T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")

# ---------- Twthill, Rhuddlan ----------
_s("cb17-pennant-twt", "Pennant, Tours in Wales", "Pennant, Tours in Wales",
   "Tours in Wales, vol. II, pp. 116–118: Morfa Rhuddlan; Rhuddlan Castle", *_PEN,
   "Rhuddlan stands high on the red, clayey banks of the Clwyd above Morfa Rhuddlan, where a battle was fought in 795 between "
   "the Saxons and the Welsh and King Caradog fell; the plaintive Welsh tune Morfa Rhuddlan is believed to have been made for "
   "it, ‘for victories are not the only subjects for the harp’; the steep slope to the river was defended by walls and square "
   "towers, ‘evidently of Norman architecture’; about a furlong south of the castle is ‘a large artificial mount, the site of "
   "another fortress, of very early date’, with a very deep ditch, taking in also the abbey, running from the river bank by "
   "the road to St Asaph and falling nearly into the castle’s ditch, ‘the whole forming a square area of very great extent’; "
   "‘these different works were made at three several times’; the mount, ‘now called Tut-Hill’, is ‘thoroughly British’ and "
   "said to have been built by Llywelyn ap Seisyll, who reigned from 1015, and was a residence of the princes from that time; "
   "in 1063 Harold burned the palace; Robert of Rhuddlan won it and fortified it at William the Conqueror’s command; Gruffudd ap "
   "Cynan, having first had his help, took and burnt the bailey, ‘or yard’, and killed so many that very few escaped into the "
   "towers; Henry II in 1157 added new strength and left a garrison; Owain Gwynedd took and dismantled it in 1167; Henry gave it "
   "with two other castles to Dafydd ab Owain with Emma, his natural sister, and here in 1187 Dafydd nobly entertained "
   "Archbishop Baldwin.",
   "Saif Rhuddlan yn uchel ar lannau coch, cleiog afon Clwyd uwchben Morfa Rhuddlan, lle bu brwydr yn 795 rhwng y Sacsoniaid a’r "
   "Cymry a syrthiodd y Brenin Caradog; credir mai i’r frwydr honno y gwnaed yr alaw leddf Morfa Rhuddlan, ‘oherwydd nid "
   "buddugoliaethau yw unig destunau’r delyn’; amddiffynnid y llethr serth at yr afon gan furiau a thyrau sgwâr ‘o "
   "bensaernïaeth Normanaidd yn amlwg’; tua ffyrlong i’r de o’r castell mae ‘twmpath gwneud mawr, safle amddiffynfa arall, o "
   "ddyddiad cynnar iawn’, a ffos ddofn iawn, a’r abaty o’i mewn, yn rhedeg o lan yr afon wrth y ffordd i Lanelwy ac yn disgyn "
   "bron i ffos y castell, ‘y cyfan yn ffurfio darn sgwâr eang iawn’; ‘gwnaed y gwahanol weithfeydd hyn ar dair adeg "
   "wahanol’; mae’r twmpath, ‘a elwir yn awr Tut-Hill’, ‘yn gwbl Frythonig’, a dywedir i Lywelyn ap Seisyll, a deyrnasai o "
   "1015, ei godi, a bu’n gartref i’r tywysogion o hynny ymlaen; yn 1063 llosgodd Harold y llys; enillodd Robert o Ruddlan ef "
   "a’i gadarnhau ar orchymyn Gwilym Goncwerwr; wedi cael ei gymorth yn gyntaf, cipiodd Gruffudd ap Cynan y beili a’i losgi, a "
   "lladd cynifer nes mai ychydig iawn a ddihangodd i’r tyrau; ychwanegodd Harri II nerth newydd yn 1157 a gadael garsiwn; "
   "cipiodd Owain Gwynedd ef a’i ddatgymalu yn 1167; rhoddodd Harri ef gyda dau gastell arall i Ddafydd ab Owain gydag Emma, "
   "ei chwaer anghyfreithlon, ac yma yn 1187 croesawodd Dafydd yr Archesgob Baldwin yn urddasol.",
   _AO + "toursinwales02penn")
_s("cb17-lloyd-1063", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 366–370: Gruffudd ap Llywelyn and the campaign of 1063", *_LLOYD,
   "Rhuddlan on the Clwyd, once held by the Earls of Mercia, was in 1063 a royal seat of Gruffudd ap Llywelyn, ‘where his ships "
   "could lie safely in the mouth of the river’; the whole country from here to the vale of Maelor, as far as Wat’s Dyke, had "
   "been cleared by him of its English settlers, who no longer tilled the fields of Prestatyn, Mertyn, Whitford, Broncoed and "
   "Hope; he had another residence at Bistre; Harold made a dash for Rhuddlan, but Gruffudd, warned in time, boarded one of the "
   "vessels ‘that floated with the tide beneath the ramparts of his castle’ and slipped through the Foryd, ‘the seaward ford’ "
   "of the Clwyd, into the open sea; ‘the smoke of his burning ships and houses and halls’ told him of Harold’s disappointed "
   "rage.",
   "Roedd Rhuddlan ar afon Clwyd, a fu unwaith yn nwylo ieirll Mersia, yn 1063 yn llys brenhinol i Ruffudd ap Llywelyn, ‘lle "
   "gallai ei longau orwedd yn ddiogel yng ngheg yr afon’; roedd wedi clirio’r holl wlad oddi yma hyd ddyffryn Maelor, hyd "
   "Glawdd Wat, o’i gwladychwyr Seisnig, nad oeddent mwyach yn trin caeau Prestatyn, Mertyn, Chwitffordd, Broncoed a’r Hob; "
   "roedd ganddo lys arall ym Mistre; rhuthrodd Harold am Ruddlan, ond cafodd Gruffudd rybudd mewn pryd, aeth ar fwrdd un o’r "
   "llongau ‘a nofiai gyda’r llanw dan ragfuriau ei gastell’ a llithro drwy’r Foryd, ‘rhyd y môr’ afon Clwyd, i’r môr agored; "
   "dywedodd ‘mwg ei longau a’i dai a’i neuaddau’n llosgi’ wrtho am siom a dicter Harold.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-1073", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 380–382: Gruffudd ap Cynan and Robert of Rhuddlan", *_LLOYD,
   "Gruffudd ap Cynan took ship to Rhuddlan, where Robert was already established, and begged his aid, ‘which was most "
   "cheerfully accorded’; sixty men from Robert’s lordship of Tegeingl and eighty from Anglesey were sent to Llŷn; after his "
   "victory, ‘seated on his ancestral throne’, Gruffudd attacked the Norman settlement at Rhuddlan, ‘holding himself in nowise "
   "bound to friendship with Robert’, for the Norman advance on the north coast was ‘a most dangerous menace to Welsh "
   "independence’; Earl Hugh of Chester dominated the northern March for thirty years; his chief lieutenant was his cousin "
   "Robert of Rhuddlan, trained in arms at the court of the Confessor; in 1073, at King William’s command, ‘a castle was built "
   "on the site of the stronghold of Gruffydd ap Llywelyn at Rhuddlan’, and Robert was placed in charge, to use it and Tegeingl "
   "as a base against Rhos and Rhufoniog and later against Anglesey and Snowdonia; Robert tried to take King Bleddyn by surprise, "
   "but the king escaped; in 1075 Gruffudd raided the new castle, destroyed its outworks, slew many of its defenders and went home "
   "with spoil, ‘but without having captured the solid keep which was the nucleus of the fortress’; the Life of Gruffudd ap "
   "Cynan clearly distinguishes ‘y baili’ from ‘e twr’.",
   "Aeth Gruffudd ap Cynan ar long i Ruddlan, lle roedd Robert eisoes wedi ymsefydlu, ac erfyn am ei gymorth, ‘a roddwyd yn "
   "llawen iawn’; anfonwyd trigain o wŷr o arglwyddiaeth Robert yn Nhegeingl a phedwar ugain o Fôn i Lŷn; wedi ei fuddugoliaeth, "
   "‘ar orsedd ei dadau’, ymosododd Gruffudd ar y drefedigaeth Normanaidd yn Rhuddlan, ‘heb ei ystyried ei hun mewn unrhyw ffordd "
   "yn rhwym i gyfeillgarwch â Robert’, oherwydd roedd cynnydd y Normaniaid ar arfordir y gogledd ‘yn fygythiad peryglus iawn i "
   "annibyniaeth Cymru’; bu Iarll Hugh o Gaer yn tra-arglwyddiaethu ar y Mers gogleddol am ddeng mlynedd ar hugain; ei brif "
   "raglaw oedd ei gefnder Robert o Ruddlan, a hyfforddwyd mewn arfau yn llys y Cyffeswr; yn 1073, ar orchymyn y Brenin "
   "Gwilym, ‘codwyd castell ar safle cadarnle Gruffudd ap Llywelyn yn Rhuddlan’, a rhoddwyd Robert yn ben arno, i’w ddefnyddio "
   "ef a Thegeingl yn sylfaen yn erbyn Rhos a Rhufoniog ac yn ddiweddarach yn erbyn Môn ac Eryri; ceisiodd Robert ddal y Brenin "
   "Bleddyn yn ddirybudd, ond dihangodd y brenin; yn 1075 ymosododd Gruffudd ar y castell newydd, dinistrio’i allfuriau, lladd "
   "llawer o’i amddiffynwyr a mynd adref ag ysbail, ‘ond heb gipio’r gorthwr cadarn a oedd yn galon i’r amddiffynfa’; mae Buchedd "
   "Gruffudd ap Cynan yn gwahaniaethu’n glir rhwng ‘y baili’ ac ‘e twr’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-domesday", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 386–391: Domesday and the death of Robert of Rhuddlan", *_LLOYD,
   "Rhuddlan, ‘where Gruffydd had held court’, was now the centre of the attack on Gwynedd; round Robert’s castle was a little "
   "borough of eighteen burgesses with the laws and customs of Hereford and Breteuil; ‘they had their church, their mint, their "
   "mills and fisheries in the Clwyd’; Robert held Rhos and Rhufoniog, his castle of Degannwy was no doubt complete, and he had "
   "from the king a grant of all ‘Nortwales’ for £40 a year; he returned to the Vale of Clwyd in the early summer of 1088 to find "
   "that the Welsh had ravaged the conquered lands and ‘Rhuddlan had suffered severely’; on 3 July, while taking his midday "
   "sleep at Degannwy, he heard that three Welsh ships had been beached below the Great Orme; he went down the mountain path "
   "with a single knight, wearing no armour, and fell under ‘the darts and arrows of the whole troop of Welshmen’, who sailed "
   "home; Orderic is the only authority; the Life of Gruffudd ap Cynan was written by his ‘official panegyrist, writing in the "
   "reign of his son Owain’.",
   "Rhuddlan, ‘lle cynhaliodd Gruffudd ei lys’, oedd bellach canolfan yr ymosod ar Wynedd; o amgylch castell Robert roedd "
   "bwrdeistref fechan o ddeunaw bwrdais â chyfreithiau ac arferion Henffordd a Breteuil; ‘roedd ganddynt eu heglwys, eu "
   "bathdy, eu melinau a’u pysgodfeydd yn afon Clwyd’; daliai Robert Ros a Rhufoniog, roedd ei gastell yn Negannwy yn orffenedig "
   "yn ddiau, a chawsai gan y brenin rodd o holl ‘Nortwales’ am £40 y flwyddyn; daeth yn ôl i Ddyffryn Clwyd ddechrau haf 1088 a "
   "chael bod y Cymry wedi anrheithio’r tiroedd a goncwerwyd a bod ‘Rhuddlan wedi dioddef yn enbyd’; ar 3 Gorffennaf, wrth "
   "gysgu ganol dydd yn Negannwy, clywodd fod tair llong Gymreig wedi’u tynnu i’r lan dan y Gogarth; aeth i lawr llwybr y mynydd "
   "gydag un marchog, heb arfwisg, a syrthiodd dan ‘bicellau a saethau holl fintai’r Cymry’, a hwyliodd y rheini adref; Orderic "
   "yw’r unig awdurdod; ysgrifennwyd Buchedd Gruffudd ap Cynan gan ei ‘foliannwr swyddogol, yn ysgrifennu yn nheyrnasiad ei fab "
   "Owain’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-owain", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 494, 497–500, 514–515 and 519–520: Owain Gwynedd and Rhuddlan", *_LLOYD,
   "About 1150, ‘though there is no record of the achievement, Owain seems about this time to have taken Rhuddlan Castle and "
   "made himself master of Tegeingl’; in 1157 ‘the king’s road was now clear to Rhuddlan’, and Owain retreated further west; by "
   "the peace Owain gave up Tegeingl, and ‘Rhuddlan Castle again became a border fortress and was entrusted to Hugh of "
   "Beauchamp’; ‘henceforth Rhuddlan is a royal fortress and not dependent upon the earldom of Chester’; in 1165 Dafydd ab Owain "
   "crossed the Clwydian range into Tegeingl, and the castles of Rhuddlan and Basingwerk ‘were in serious danger’, so that the "
   "king led a hurried expedition to their relief; Owain took Basingwerk in 1166; in 1167 ‘the more difficult problem of "
   "capturing Rhuddlan was taken up’, and Rhys ap Gruffudd was called from the south to aid Owain and Cadwaladr; ‘for three "
   "months the siege was carried on’, the garrison looking in vain for relief, for Henry was abroad; at the end of the year "
   "Owain won the castle and destroyed it, with Prestatyn, and gained Tegeingl; it was ‘the culminating triumph of a long series "
   "of successes won by him and by his father, which had extended the bounds of Gwynedd to the Dovey and the Dee’.",
   "Tua 1150, ‘er nad oes cofnod o’r gamp, mae’n ymddangos i Owain tua’r adeg hon gipio Castell Rhuddlan a’i wneud ei hun yn "
   "feistr ar Degeingl’; yn 1157 ‘roedd ffordd y brenin bellach yn glir i Ruddlan’, a chiliodd Owain ymhellach i’r gorllewin; "
   "yn y cytundeb ildiodd Owain Degeingl, ac ‘aeth Castell Rhuddlan unwaith eto’n amddiffynfa ar y ffin, a’i roi yng ngofal Hugh "
   "de Beauchamp’; ‘o hyn allan amddiffynfa frenhinol yw Rhuddlan, nid yn dibynnu ar iarllaeth Caer’; yn 1165 croesodd Dafydd ab "
   "Owain fryniau Clwyd i Degeingl, ac roedd cestyll Rhuddlan a Dinas Basing ‘mewn perygl difrifol’, fel yr arweiniodd y brenin "
   "ymgyrch frysiog i’w hachub; cipiodd Owain Ddinas Basing yn 1166; yn 1167 ‘ymgymerwyd â’r dasg anos o gipio Rhuddlan’, a "
   "galwyd Rhys ap Gruffudd o’r de i helpu Owain a Chadwaladr; ‘am dri mis parhaodd y gwarchae’, a’r garsiwn yn disgwyl yn ofer "
   "am gymorth, gan fod Harri dros y môr; ar ddiwedd y flwyddyn enillodd Owain y castell a’i ddinistrio, gyda Phrestatyn, ac "
   "ennill Tegeingl; hon oedd ‘coron cyfres hir o lwyddiannau a enillwyd ganddo ef a’i dad, a estynnodd ffiniau Gwynedd hyd "
   "Ddyfi a Dyfrdwy’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-dafydd", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 565: the sons of Owain Gwynedd in 1188", *_LLOYD,
   "Dafydd ab Owain ‘relied on the English alliance, and, ruling from his castle of Rhuddlan districts but newly wrested from a "
   "long English domination, strove with all his might to keep the peace between the two races’.",
   "Dibynnai Dafydd ab Owain ‘ar y cynghrair â’r Saeson, a chan reoli o’i gastell yn Rhuddlan ardaloedd newydd eu hennill o "
   "dra-arglwyddiaeth hir y Saeson, ymdrechodd â’i holl nerth i gadw’r heddwch rhwng y ddwy genedl’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-1213", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 638–640: Llywelyn ab Iorwerth in 1212 and 1213", *_LLOYD,
   "With the pope releasing the Welsh from their allegiance to King John, the rising of 1212 ‘proved highly successful; "
   "Llywelyn recovered the whole of the Perfeddwlad, except the castles of Rhuddlan and Degannwy’; ‘early in 1213 the capture of "
   "the two castles which still held out for the king in Gwynedd, namely, Rhuddlan and Degannwy, filled to the full Llywelyn’s "
   "cup of triumph’.",
   "A’r pab yn rhyddhau’r Cymry o’u teyrngarwch i’r Brenin John, ‘bu gwrthryfel 1212 yn llwyddiannus iawn; adenillodd Llywelyn y "
   "Berfeddwlad gyfan, ac eithrio cestyll Rhuddlan a Degannwy’; ‘yn gynnar yn 1213 llanwodd cipio’r ddau gastell a ddaliai allan "
   "o hyd dros y brenin yng Ngwynedd, sef Rhuddlan a Degannwy, gwpan buddugoliaeth Llywelyn i’r ymylon’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-1241", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 697–699: Henry III in Tegeingl, 1241", *_LLOYD,
   "In August 1241 Henry III’s army moved on from Chester, invaded Tegeingl and by the end of the month was at Rhuddlan, having "
   "met no resistance; afterwards, ‘in Tegeingl a new castle, to take the place of Rhuddlan, was built by the king’s orders on "
   "the rock of Maelan above the church of Diserth’.",
   "Ym mis Awst 1241 symudodd byddin Harri III ymlaen o Gaer, goresgyn Tegeingl, ac erbyn diwedd y mis roedd yn Rhuddlan, heb "
   "gwrdd ag unrhyw wrthwynebiad; wedyn, ‘yn Nhegeingl codwyd castell newydd, i gymryd lle Rhuddlan, ar orchymyn y brenin ar "
   "graig Maelan uwchben eglwys Diserth’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-lloyd-1277", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 759: the war of 1277", *_LLOYD,
   "In the summer of 1277 Edward I took the field from Chester and moved on Snowdonia by the coast road; ‘as he passed on, he "
   "secured his communications by building strongholds at Flint and Rhuddlan, which at a later time grew into formidable "
   "castles’.",
   "Yn haf 1277 aeth Edward I i’r maes o Gaer a symud ar Eryri ar hyd ffordd yr arfordir; ‘wrth fynd heibio, diogelodd ei "
   "gysylltiadau trwy godi cadarnleoedd yn y Fflint ac yn Rhuddlan, a dyfodd yn ddiweddarach yn gestyll aruthrol’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-brut-rhuddlan", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or the Chronicle of the Princes, pp. 186–187, 206–207, 278–279 and 368–369", *_BRUT,
   "Under 1156 (that is, 1157): the king ‘proceeded to Rhuddlan in a rage’, and Owain encamped at Llwyn Pina and ‘harassed the "
   "king day and night’; under 1167: ‘Owain and Cadwalader, princes of Gwynedd, and the lord Rhys, prince of South Wales, "
   "accompanied by their armies, came against the castle of Rhuddlan in Tegeingl; and they sat before it three months. And then "
   "they got the castle, broke it, and burned it, with another castle, Prestatyn also, to the glory of the Welsh; and then every "
   "one, happy and victorious,’ went home; under 1213: ‘Llywelyn, son of Iorwerth, reduced the castle of Dyganwy and the castle "
   "of Rhuddlan’; under 1277: the king ‘fortified a court at Flint, surrounded with vast dykes. From thence he proceeded to "
   "Rhuddlan, and this he also fortified, by surrounding it with dykes; and there he tarried some time.’",
   "Dan 1156 (sef 1157): aeth y brenin ‘i Ruddlan yn ei ddicter’, a gwersyllodd Owain yn Llwyn Pina a ‘phoeni’r brenin ddydd a "
   "nos’; dan 1167: daeth ‘Owain a Chadwaladr, tywysogion Gwynedd, a’r Arglwydd Rhys, tywysog Deheubarth, gyda’u byddinoedd, yn "
   "erbyn castell Rhuddlan yn Nhegeingl; a buont o’i flaen dri mis. Ac yna cawsant y castell, ei dorri a’i losgi, a chastell "
   "arall, Prestatyn hefyd, er gogoniant i’r Cymry; ac yna aeth pawb, yn llawen ac yn fuddugol,’ adref; dan 1213: ‘darostyngodd "
   "Llywelyn fab Iorwerth gastell Degannwy a chastell Rhuddlan’; dan 1277: ‘cadarnhaodd [y brenin] lys yn y Fflint, wedi’i amgylchu "
   "â chloddiau mawrion. Oddi yno aeth i Ruddlan, a chadarnhaodd hwnnw hefyd, trwy ei amgylchu â chloddiau; ac yno yr arhosodd "
   "beth amser.’",
   _AO + "brutytywysogiono00cara")
_s("cb17-gerald-rhuddlan", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerary",
   "The Itinerary through Wales, book II, chapter X (pp. 128–129): of the passage by Deganwy and Ruthlan", *_GER,
   "‘Having crossed the river Conwy, or rather an arm of the sea, under Deganwy … we arrived at Ruthlan, a noble castle on the "
   "river Cloyd, belonging to David, the eldest son of Owen, where, at the earnest invitation of David himself, we were "
   "handsomely entertained that night.’",
   "‘Wedi croesi afon Conwy, neu’n hytrach fraich o’r môr, dan Ddegannwy … daethom i Ruddlan, castell urddasol ar afon Clwyd, "
   "eiddo Dafydd, mab hynaf Owain, lle, ar wahoddiad taer Dafydd ei hun, y cawsom groeso hael y noson honno.’",
   _AO + "itinerarythroug00girauoft")
_s("cb17-lewis-rhuddlan", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Rhuddlan", *_LEWIS,
   "The name is supposed to come from the red colour of the soil on the banks of the Clwyd; Morfa Rhuddlan was the scene of the "
   "battle of 795, where Caradog, king of North Wales, was slain, and the Welsh air ‘Morva Rhuddlan’ commemorates it; in 1015 "
   "Llywelyn ap Seisyll, king of North Wales, built a fortress and a palace at Rhuddlan and made it his chief residence, and after "
   "his death in 1021 it was the home of his son Gruffudd ap Llywelyn; Harold, sent by Edward the Confessor, took the place, "
   "burnt the palace and destroyed the ships in the harbour; Robert, surnamed ‘de Rotelan’ from the place, was ordered by William "
   "the Conqueror to repair the castle and make it his chief residence; the burgesses were eight under Hugh, Earl of Chester, and "
   "Robert raised them to eighteen, with privileges equal to the men of Hereford; Henry II repaired the castle in 1157; Owain "
   "Gwynedd took it in 1167; Henry II gave it to Dafydd ab Owain on his marriage with Emma; King John advanced through Rhuddlan "
   "in 1211; Edward I, residing at Rhuddlan, instituted the Statute of Rhuddlan.",
   "Credir bod yr enw’n dod o liw coch y pridd ar lannau afon Clwyd; Morfa Rhuddlan oedd lleoliad brwydr 795, lle lladdwyd "
   "Caradog, brenin Gwynedd, ac mae’r alaw Gymreig ‘Morva Rhuddlan’ yn ei choffáu; yn 1015 cododd Llywelyn ap Seisyll, brenin "
   "Gwynedd, amddiffynfa a llys yn Rhuddlan a’i wneud yn brif gartref iddo, ac wedi ei farw yn 1021 bu’n gartref i’w fab Gruffudd "
   "ap Llywelyn; cipiodd Harold, a anfonwyd gan Edward y Cyffeswr, y lle, llosgi’r llys a dinistrio’r llongau yn yr harbwr; "
   "gorchmynnodd Gwilym Goncwerwr i Robert, a gafodd y cyfenw ‘de Rotelan’ o’r lle, atgyweirio’r castell a’i wneud yn brif "
   "gartref iddo; wyth bwrdais oedd dan Hugh, Iarll Caer, a chododd Robert hwy i ddeunaw, â breintiau cyfartal â gwŷr Henffordd; "
   "atgyweiriodd Harri II y castell yn 1157; cipiodd Owain Gwynedd ef yn 1167; rhoddodd Harri II ef i Ddafydd ab Owain pan "
   "briododd ag Emma; aeth y Brenin John drwy Ruddlan yn 1211; tra oedd yn byw yn Rhuddlan, sefydlodd Edward I Statud Rhuddlan.",
   _BHO + "pp345-356")

# ---------- Usk ----------
_s("cb17-coxe-usk", "Coxe, Tour in Monmouthshire", "Coxe, Tour in Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter XIV, pp. 124–132: the town, castle and church of Usk", *_COXE,
   "Usk stands on the left bank of the river where the hills end in the vale of Usk, with a stone bridge of five arches; it is "
   "‘generally and justly allowed to have been the ancient Burrium’, and some liken that name to the Welsh Bryn Buga; the "
   "lordship’s charter was granted by Elizabeth de Burgh and confirmed in 1398 by Roger Mortimer, earl of March, at ‘his castle "
   "of Usk’; it was destroyed when Owain Glyndŵr burned the town and confirmed again by his son Edmund in the third year of "
   "Henry V; the ruins stand on an abrupt eminence east of the river and follow the curve of the hill: a shell enclosing a court, "
   "outworks to the west of two straight walls meeting at a round tower, a grand gateway with a portcullis groove, its upper part "
   "made a farmhouse, round and square towers with long loops, apartments with chimneys, a baronial hall of 48 by 24 feet, and a "
   "square keep; ‘no castle in Monmouthshire has been subject to more frequent assaults’; a fine bird’s-eye view of the town "
   "from the terrace under the ivy-mantled tower; the founder is uncertain: the first invaders were Walter and Gilbert de Clare "
   "in Henry I’s reign and the building is of the Norman era; Richard de Clare, earl of Gloucester, held it, and at his death in "
   "1262 his widow Maud had the castle as dower; on the death of Gilbert de Clare, slain at Bannockburn in 1314, his sister Elizabeth took it to John de "
   "Burgh, then it passed through Lionel, duke of Clarence, to Philippa and Edmund Mortimer, earl of March; Roger Mortimer was "
   "born at Usk in 1374, with the prioress of Usk as his godmother, and was declared heir to the crown in the parliament of 1386; "
   "Richard, duke of York, made the castle ‘a favourite residence’, and Churchyard wrote that Edward IV and Richard III were born "
   "there; it passed to Henry VII, then to William Herbert, first earl of Pembroke of the second creation, and from the Herberts "
   "to Viscount Windsor, Valentine Morris, Lord Clive and the Duke of Beaufort; the brass in Usk church is wholly Welsh, in the "
   "dialect of Gwent; the tour was begun in the company of Sir Richard Colt Hoare and illustrated with his views.",
   "Saif Brynbuga ar lan chwith yr afon lle daw’r bryniau i ben yn nyffryn Wysg, â phont gerrig o bum bwa; ‘cydnabyddir yn "
   "gyffredinol ac yn gyfiawn mai hi oedd Burrium gynt’, ac mae rhai’n cymharu’r enw hwnnw â’r enw Cymraeg Bryn Buga; rhoddwyd "
   "siarter yr arglwyddiaeth gan Elizabeth de Burgh a’i chadarnhau yn 1398 gan Roger Mortimer, iarll y Mers, yn ‘ei gastell ym "
   "Mrynbuga’; fe’i dinistriwyd pan losgodd Owain Glyndŵr y dref a’i chadarnhau eto gan ei fab Edmund yn nhrydedd flwyddyn Harri "
   "V; saif yr adfeilion ar fryncyn serth i’r dwyrain o’r afon gan ddilyn tro’r bryn: cragen yn amgáu cwrt, allfuriau i’r "
   "gorllewin o ddau fur syth yn cwrdd wrth dŵr crwn, porth mawreddog â rhych porthcwlis, ei ran uchaf wedi’i gwneud yn "
   "ffermdy, tyrau crwn a sgwâr â saethdyllau hir, ystafelloedd â simneiau, neuadd farwnol 48 wrth 24 troedfedd, a gorthwr sgwâr; "
   "‘ni fu unrhyw gastell yn Sir Fynwy dan ymosodiad yn amlach’; golygfa o’r dref fel o lygad aderyn o’r teras dan y tŵr "
   "eiddew; ansicr yw’r sylfaenydd: y goresgynwyr cyntaf oedd Walter a Gilbert de Clare yn nheyrnasiad Harri I ac mae’r adeilad "
   "o’r oes Normanaidd; daliodd Richard de Clare, iarll Caerloyw, ef, ac wedi ei farw yn 1262 cafodd ei weddw Maud y castell yn "
   "waddol; wedi marw Gilbert de Clare, a laddwyd ym Mannockburn yn 1314, aeth ei chwaer Elizabeth ag ef at John de Burgh, yna aeth drwy Lionel, dug "
   "Clarence, i Philippa ac Edmund Mortimer, iarll y Mers; ganed Roger Mortimer ym Mrynbuga yn 1374, a phriores Brynbuga’n fam "
   "fedydd iddo, a chyhoeddwyd ef yn etifedd y goron yn senedd 1386; gwnaeth Rhisiart, dug Iorc, y castell yn ‘hoff gartref’, ac "
   "ysgrifennodd Churchyard i Edward IV a Rhisiart III gael eu geni yno; aeth i Harri VII, yna i William Herbert, iarll cyntaf "
   "Penfro o’r ail greadigaeth, ac o’r Herbertiaid i’r Is-iarll Windsor, Valentine Morris, yr Arglwydd Clive a Dug Beaufort; "
   "mae’r pres yn eglwys Brynbuga yn Gymraeg i gyd, yn nhafodiaith Gwent; dechreuwyd y daith yng nghwmni Syr Richard Colt Hoare a’i darlunio â’i luniau ef.",
   _AO + "historicaltourin00coxe")
_s("cb17-lloyd-burrium", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, p. 80: the forts round Isca", *_LLOYD,
   "‘At Usk, the Burrium of the Itinerary, there was certainly a fort, in the neighbourhood of the present county gaol, where "
   "Roman tiles and pottery have been found, together with fragmentary inscriptions which tell of the activity at this spot of "
   "the ever-busy Second Legion’; roads ran from Isca (Caerleon) east to Venta, north to Burrium and west to the forts of "
   "Glamorgan.",
   "‘Ym Mrynbuga, Burrium yr Itinerari, roedd caer yn sicr, yng nghyffiniau carchar presennol y sir, lle cafwyd teils a chrochenwaith "
   "Rhufeinig, ynghyd â darnau o arysgrifau sy’n sôn am waith yr Ail Leng, a oedd byth yn segur, yn y fan hon’; rhedai ffyrdd o "
   "Isca (Caerllion) tua’r dwyrain i Venta, tua’r gogledd i Burrium a thua’r gorllewin i gaerau Morgannwg.",
   _AO + "historyofwalesfr01lloyuoft")
_s("cb17-lloyd-usk", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 442, 478, 546, 678, 699, 712 and 737: Usk Castle", *_LLOYD,
   "Henry I, before 1119, gave Netherwent to Walter fitz Richard, brother of Gilbert fitz Richard, and so established the Clare "
   "family between the Usk and the Wye; in the troubled years after 1136, in the valley of the lower Usk, ‘Morgan ab Owain was "
   "bold and aggressive; he seized the castle of Usk and contrived in the confusion of the time to make himself lord of "
   "Caerleon’ (Orderic: ‘Morgan Gualus Ucham tenuit’), and ‘Morganus filius Oweni et Jorwerd frater ejus’ gave to Goldcliff Priory about 1140; in 1173 Iorwerth ab Owain won back the keep of Caerleon and his son Hywel "
   "raided Nether Went to the walls of Chepstow; in 1174 ‘the castle of Usk which he held was betrayed into the hands of Earl "
   "Richard’s men’, as the Pipe Roll and Gerald record, Gerald adding that the seer Meilyr was mortally wounded there; in 1233 "
   "Earl Richard Marshal and the foreign clique in power were openly at odds, Henry came west in August, and laid siege on 6 September to the castle of Usk, held by Earl Richard Marshal, and ‘his failure to take it put him for "
   "a time into a wiser frame of mind’; he offered terms if the earl would surrender it for form’s sake; when Earl Richard, "
   "impatient at the delay in its return, forcibly retook it from the royal garrison, Llywelyn ab Iorwerth sided with him; the earl "
   "won Abergavenny, Newport and Monmouth besides his own castles of Usk, Caerleon and Chepstow, and forced the king to retire "
   "from Grosmont after raiding his camp at dawn on 11 November; the "
   "war raged in the valleys of the Usk and the Wye; Earl Gilbert Marshal held Usk among his castles at his death in 1241; when the "
   "Marshal lands were divided in 1245–7, Earl Richard of Gloucester obtained Caerleon and Usk; in 1265 Simon de Montfort, allied "
   "with Llywelyn ap Gruffudd, ‘took Monmouth, Usk, and Newport itself, all Gloucester castles at the time, without much "
   "difficulty, and let Llywelyn loose upon the plains of Gwent’.",
   "Rhoddodd Harri I, cyn 1119, Went Is Coed i Walter fitz Richard, brawd Gilbert fitz Richard, a sefydlu felly deulu Clare "
   "rhwng Wysg a Gwy; yn y blynyddoedd cythryblus wedi 1136, yn nyffryn Wysg isaf, ‘roedd Morgan ab Owain yn eofn ac ymosodol; "
   "cipiodd gastell Brynbuga a llwyddo yn nryswch yr oes i’w wneud ei hun yn arglwydd Caerllion’ (Orderic: ‘Morgan Gualus Ucham "
   "tenuit’), a rhoddodd ‘Morganus filius Oweni et Jorwerd frater ejus’ i Briordy Goldcliff tua 1140; yn 1173 adenillodd Iorwerth ab Owain orthwr Caerllion ac ymosododd ei fab Hywel ar Went Is Coed hyd furiau "
   "Cas-gwent; yn 1174 ‘bradychwyd castell Brynbuga, a ddaliai ef, i ddwylo gwŷr Iarll Richard’, fel y cofnoda Rhôl y Pib a "
   "Gerallt, gyda Gerallt yn ychwanegu i’r gweledydd Meilyr gael ei glwyfo’n angheuol yno; yn 1233, a’r Iarll Richard Marshal a’r garfan "
   "estron mewn grym yn ffraeo’n agored, daeth Harri tua’r gorllewin ym mis Awst a gosod gwarchae ar "
   "6 Medi ar gastell Brynbuga, a ddelid gan yr Iarll Richard Marshal, a ‘rhoddodd ei fethiant i’w gipio ef am gyfnod mewn "
   "meddwl doethach’; cynigiodd delerau pe bai’r iarll yn ei ildio er mwyn ffurf; pan adfeddiannodd yr Iarll Richard ef trwy "
   "rym o law’r garsiwn brenhinol, yn ddiamynedd ag oedi ei ddychwelyd, ochrodd Llywelyn ab Iorwerth ag ef; enillodd yr iarll y Fenni, Casnewydd a Threfynwy yn ogystal â’i gestyll ei hun ym "
   "Mrynbuga, Caerllion a Chas-gwent, a gorfodi’r brenin i gilio o’r Grysmwnt wedi ymosod ar ei wersyll ar doriad gwawr ar 11 "
   "Tachwedd; lledodd y rhyfel "
   "drwy ddyffrynnoedd Wysg a Gwy; daliai’r Iarll Gilbert Marshal Frynbuga ymhlith ei gestyll pan fu farw yn 1241; pan rannwyd "
   "tiroedd y Marshaliaid yn 1245–7, cafodd yr Iarll Richard o Gaerloyw Gaerllion a Brynbuga; yn 1265 ‘cipiodd’ Simon de "
   "Montfort, mewn cynghrair â Llywelyn ap Gruffudd, ‘Drefynwy, Brynbuga a Chasnewydd ei hun, i gyd yn gestyll Caerloyw ar y "
   "pryd, heb fawr o drafferth, a gollwng Llywelyn yn rhydd ar wastadeddau Gwent’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb17-gerald-usk", "Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerary",
   "The Itinerary through Wales, book I, chapter V (pp. 50–55): the castle of Usk, Caerleon and Meilyr", *_GER,
   "‘At the castle of Usk, a multitude of persons influenced by the archbishop’s sermon, and by the exhortations of the good and "
   "worthy William bishop of Landaf … were signed with the cross; Alexander archdeacon of Bangor acting as interpreter to the "
   "Welsh’; the travellers crossed the Usk three times, once at Usk, then at Caerleon and at Newport; Meilyr (Melerius), a "
   "Welshman living near Caerleon who knew hidden and future things, told Hywel son of Iorwerth of Caerleon not to fear the "
   "king’s wrath, for the king would have to go abroad to Rouen, as happened; he foretold the betraying of Hywel’s castle at Usk "
   "long before it happened; he himself was wounded there and died of the wound.",
   "‘Yng nghastell Brynbuga, cymerodd tyrfa o bobl, wedi’u cymell gan bregeth yr archesgob a chan anogaeth y da a’r teilwng "
   "William esgob Llandaf … y groes; Alexander archddiacon Bangor yn cyfieithu i’r Cymry’; croesodd y teithwyr afon Wysg dair "
   "gwaith, unwaith ym Mrynbuga, yna yng Nghaerllion ac yng Nghasnewydd; dywedodd Meilyr (Melerius), Cymro a drigai ger "
   "Caerllion ac a wyddai bethau cudd ac i ddod, wrth Hywel fab Iorwerth o Gaerllion am beidio ag ofni dicter y brenin, gan y "
   "byddai’n rhaid i’r brenin fynd dros y môr i Rouen, fel y digwyddodd; rhagfynegodd y byddai castell Hywel ym Mrynbuga’n cael "
   "ei fradychu ymhell cyn iddo ddigwydd; clwyfwyd ef ei hun yno a bu farw o’r clwyf.",
   _AO + "itinerarythroug00girauoft")
_s("cb17-clark-usk", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 110–111: the castles of Gwent", *_CLARK,
   "Between the Usk and the Wye, castles were posted on each river, Newport, Usk and Abergavenny on the Usk; ‘parts of Usk "
   "Castle, some miles higher up, are old’; Caerleon, ‘between Newport and Usk’, was ‘the heritage of a Welsh family, and "
   "continued long in their occupation’.",
   "Rhwng Wysg a Gwy, gosodwyd cestyll ar bob afon, Casnewydd, Brynbuga a’r Fenni ar Wysg; ‘mae rhannau o Gastell Brynbuga, rai "
   "milltiroedd yn uwch i fyny, yn hen’; roedd Caerllion, ‘rhwng Casnewydd a Brynbuga’, yn ‘etifeddiaeth teulu Cymreig, ac yn eu "
   "meddiant am hir’.",
   _AO + "medivalmilitarya01clar")

# ---------- Tretower ----------
_s("cb17-clark-tretower", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 499–503: Tretower, Blaen-Llyfni and Crickhowel Castles", *_CLARK,
   "Two dangerous passes led from the upper Usk to the lower: the Bwlch, guarded by Blaenllyfni, and the valley of the Rhiangoll, "
   "guarded near its head by Castell Dinas and lower down by Tretower, so that the Welsh could be checked in their advance and "
   "cut off in their retreat; Tretower stands in the meadows of the Rhiangoll about a mile above the Usk, on a tump of gravel in "
   "what was once an impassable morass; its owners, when Edward I’s conquests settled the country, left the small fortress for a "
   "larger house a little to its south; the castle was a three-cornered enclosure with round towers at two angles and the keep at "
   "the apex, the sides about 60 yards and the base about 80; the inner ward, a square of about 23 by 18 yards, its wall 8 feet "
   "thick and 25 feet high, with half-octagonal towers, a blocked well-stair, and a window and doorway with jambs fluted in "
   "zig-zag and chevron mouldings, ‘originally a rectangular Norman keep, having a basement and a first and a second floor’, "
   "with a kitchen projection and a round-backed fireplace; inside it a cylindrical tower about 43 feet across at the base, "
   "girt by a bold cordon, now 70 feet high and perhaps 80 in all, of a basement and three floors; the first-floor entrance with a "
   "hood like a pediment; a first-floor state room 18 feet high with a fireplace on columns with bell capitals of ‘a stiff early "
   "English character’; ‘Tretower is a rare, probably a solitary, example of a rectangular Norman keep, which has been gutted, "
   "and its central part occupied by an early English round tower’; the keep of hard old red sandstone; ‘it is said that Tretower "
   "was a residence of the Welsh Lords of Brecknock before the Norman era’; late in Henry III’s reign the keep was gutted, the "
   "round tower built and the triangular base-court walled with a curtain and towers; in vol. I (pp. 149–150) Clark sets Tretower beside "
   "Launceston, where the space between the tower and its girdling wall was roofed over, and Penrice in Gower.",
   "Arweiniai dau fwlch peryglus o Wysg uchaf i Wysg isaf: y Bwlch, dan warchod Blaenllyfni, a dyffryn y Rhiangoll, dan warchod "
   "Castell Dinas ger ei ben a Thretŵr yn is i lawr, fel y gellid atal y Cymry wrth iddynt ddod a’u torri i ffwrdd wrth iddynt "
   "gilio; saif Tretŵr ar ddolydd y Rhiangoll tua milltir uwchlaw Wysg, ar dwmpath o raean mewn tir a fu unwaith yn gors "
   "anhygyrch; gadawodd ei berchnogion, pan setlwyd y wlad gan goncwest Edward I, yr amddiffynfa fach am dŷ mwy ychydig i’r de; "
   "roedd y castell yn lloc trichornel â thyrau crwn ar ddwy gongl a’r gorthwr ar y brig, yr ochrau tua 60 llath a’r sylfaen tua "
   "80; y ward fewnol, sgwâr o tua 23 wrth 18 llath, ei mur 8 troedfedd o drwch a 25 troedfedd o uchder, â thyrau hanner "
   "wythonglog, grisiau tro wedi’u cau, a ffenestr a drws â chilbyst rhychiog igam-ogam a mowldinau sieffrwn, ‘gorthwr Normanaidd "
   "petryal yn wreiddiol, â llawr isaf, llawr cyntaf ac ail lawr’, ag ystafell gegin a lle tân cefn crwn; y tu mewn iddo dŵr "
   "silindrog tua 43 troedfedd ar draws wrth ei droed, â chordyn amlwg o’i gwmpas, 70 troedfedd o uchder heddiw a 80 efallai i "
   "gyd, o lawr isaf a thri llawr; mynedfa’r llawr cyntaf â chwfl fel pediment; ystafell fawr ar y llawr cyntaf 18 troedfedd o "
   "uchder â lle tân ar golofnau â chapanau cloch ‘o gymeriad Seisnig cynnar anystwyth’; ‘mae Tretŵr yn enghraifft brin, yr unig "
   "un efallai, o orthwr Normanaidd petryal a ddiberfeddwyd, a’i ganol yn cael ei lenwi gan dŵr crwn Seisnig cynnar’; o "
   "dywodfaen coch caled; ‘dywedir bod Tretŵr yn gartref i arglwyddi Cymreig Brycheiniog cyn oes y Normaniaid’; yn hwyr yn "
   "nheyrnasiad Harri III diberfeddwyd y gorthwr, codwyd y tŵr crwn ac amgylchynwyd y beili trionglog â llenfur a thyrau; yng nghyfrol I (tt. 149–150) mae Clark yn gosod Tretŵr wrth ochr Launceston, "
   "lle rhoddwyd to dros y gofod rhwng y tŵr a’r mur o’i amgylch, a Phen-rhys yng Ngŵyr.",
   _AO + "medivalmilitarya02clar")
_s("cb17-pennant-tomen", "Pennant, Tours in Wales", "Pennant, Tours in Wales",
   "Tours in Wales, vol. II, pp. 251–252: the Roman camp at Tomen y Mur", *_PEN,
   "‘A very fine Roman camp, most judiciously placed, in a situation over an extensive view of the country … commanding a "
   "number of passes to the lesser posts of this mountainous tract’; surrounded with a ditch and bank with the vestiges of a "
   "wall; ‘near one end is a great mount of earth, broken and hollow in the middle, from the removal of the stones which "
   "composed the fort; round its base is a deep ditch. This camp is called Tommen y Mur, or the mount within the wall’; coins and "
   "urns frequent; Sarn Helen runs into it and on by Rhyd yr Halen in Ffestiniog parish; the editor notes a stone found among the "
   "ruins recording that thirty-nine feet of the wall was built by the century of Ardesus.",
   "‘Gwersyll Rhufeinig gwych iawn, wedi’i osod yn ddoeth dros ben, mewn man â golwg eang dros y wlad … yn rheoli nifer o fylchau "
   "at fân orsafoedd y fro fynyddig hon’; ffos a chlawdd o’i gwmpas ag olion mur; ‘ger un pen mae twmpath mawr o bridd, wedi’i "
   "dorri ac yn wag yn ei ganol, o symud y cerrig a ffurfiai’r gaer; o amgylch ei droed mae ffos ddofn. Gelwir y gwersyll hwn "
   "Tommen y Mur, sef y twmpath o fewn y mur’; ceir darnau arian ac yrnau’n aml; rhed Sarn Helen i mewn iddo ac ymlaen heibio "
   "Rhyd yr Halen ym mhlwyf Ffestiniog; noda’r golygydd garreg a gafwyd yn yr adfeilion yn cofnodi i ganwriaeth Ardesus godi "
   "naw troedfedd ar hugain o’r mur.",
   _AO + "toursinwales02penn")


LONG["twthill-castle"] = dict(
    en=[
        "A short walk south of the great round towers of Rhuddlan Castle, a steep green mound rises above the river Clwyd. Its name is Twthill, and it is older than the castle that most visitors come to see. Thomas Pennant called it ‘a large artificial mount, the site of another fortress, of very early date’, and he believed that the mount, and whatever once stood on it, was ‘thoroughly British’, the work of the kings of Gwynedd.[[cite:cb17-pennant-twt]] For two centuries before Edward I began his new castle in 1277, this was the castle of Rhuddlan: the court of a Welsh king, a Norman stronghold, and a prize that the princes of Gwynedd won back again and again.[[cite:lp-rhuddlan-coflein,cb17-lloyd-1063,cb17-brut-rhuddlan]]",
        "|| Stands | About a furlong south of Rhuddlan Castle, above the river Clwyd[[cite:cb17-pennant-twt]]",
        "|| Royal seat | Of King Gruffudd ap Llywelyn in 1063[[cite:cb17-lloyd-1063]]",
        "|| Norman castle | Built in 1073 for Robert of Rhuddlan[[cite:cb17-lloyd-1073]]",
        "|| Taken by Gwynedd | About 1150, in 1167 and in 1213[[cite:cb17-lloyd-owain,cb17-lloyd-1213]]",
        "|| Replaced | By Edward I’s new castle, begun in 1277[[cite:lp-rhuddlan-coflein]]",
        "## The Red Bank",
        "Rhuddlan means the red bank. Samuel Lewis thought the name came from the red colour of the soil along the Clwyd, and Pennant described the town as seated high on the river’s red, clayey banks.[[cite:cb17-lewis-rhuddlan,cb17-pennant-twt]] Here the hills of Gwynedd come down to the coast and the open lowland of the north-east begins, and the place has known war since the earliest times.",
        "On the marsh below the town, Morfa Rhuddlan, a battle was fought in AD 796 between the Cymry and the Mercians, and Caradog, king of Gwynedd, fell there. Pennant wrote that the fine, plaintive Welsh air called Morfa Rhuddlan was believed to have been made for that day, ‘for victories are not the only subjects for the harp’.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "-> battle-morfa-rhuddlan.html | The battle of Morfa Rhuddlan, AD 795",
        "Both Lewis and Pennant record that the first fortress here was raised by Llywelyn ap Seisyll, king of Gwynedd, who reigned from 1015 and made Rhuddlan his chief home. Pennant believed that the mount itself was his work, and that it was ‘a residence of our princes from that time’.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "## The Court of Gruffudd ap Llywelyn",
        "After Llywelyn’s death in 1021, his son Gruffudd ap Llywelyn kept Rhuddlan as his home.[[cite:cb17-lewis-rhuddlan]] J. E. Lloyd describes it as a royal seat of Gruffudd’s, where his ships could lie safely in the mouth of the river, ready to carry the king to any port of his lands. Rhuddlan had once been held by the earls of Mercia, but Gruffudd had cleared the whole country from here to the vale of Maelor, as far as Wat’s Dyke, of its English settlers. They no longer tilled the fields of Prestatyn, Mertyn, Whitford, Broncoed and Hope, and Gruffudd kept another hall at Bistre, by the river Alun, where his people brought him their dues.[[cite:cb17-lloyd-1063]]",
        "In 1063 Earl Harold of Wessex made a sudden dash for Rhuddlan, hoping to catch the king before he could take flight. But Gruffudd was warned in time. He boarded one of the ships that floated with the tide beneath the ramparts of his castle and slipped out through the Foryd, the seaward ford of the Clwyd, into the open sea before his pursuers could reach him. Lloyd writes that the smoke of his burning ships and houses and halls told him from afar of Harold’s disappointed rage.[[cite:cb17-lloyd-1063]] Pennant and Lewis tell the same story: Harold burned the palace at Rhuddlan and every vessel left in the harbour.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, king of Wales",
        "## Robert of Rhuddlan",
        "Ten years later the Normans came. Hugh of Avranches had been made Earl of Chester, and for thirty years he dominated the northern March. His chief lieutenant was his cousin Robert, who had been trained in arms at the court of Edward the Confessor.[[cite:cb17-lloyd-1073]] In 1073, at King William’s command, a castle was built on the site of Gruffudd ap Llywelyn’s stronghold at Rhuddlan, and Robert was put in charge of it. He was to use it, and the cantref of Tegeingl around it, as a base, first against Rhos and Rhufoniog and later against Anglesey and Eryri.[[cite:cb17-lloyd-1073]] From the place he took his name: Robert of Rhuddlan, or Robert ‘de Rotelan’.[[cite:cb17-lewis-rhuddlan]]",
        "This is the castle whose mound is Twthill. The Life of Gruffudd ap Cynan, written in the reign of his son Owain Gwynedd, speaks of ‘y baili’, the bailey, and ‘y twr’, the tower, as two parts of the castle at Rhuddlan: a keep on its mound, with a yard at its foot.[[cite:cb17-lloyd-1073,cb17-lloyd-domesday,cb17-pennant-twt]]",
        "Robert soon began a long war with the kings of Gwynedd. He tried to take King Bleddyn by surprise and very nearly did so. The king escaped, but Robert’s little band carried off much booty.[[cite:cb17-lloyd-1073]]",
        "## Gruffudd ap Cynan at the Gate",
        "Among those who came to Rhuddlan in those years was a young man of the royal line of Gwynedd, Gruffudd ap Cynan, son of Cynan ap Iago, who had grown up in exile in Ireland.[[cite:k3-gcynan-dwb]] In 1075 he took ship to Rhuddlan and asked Robert for help against the men who held the crown of Gwynedd, and Robert gave it gladly. Sixty men from Tegeingl and eighty from Anglesey were sent into Llŷn, and with their help Gruffudd won his first victories.[[cite:cb17-lloyd-1073,k3-gcynan-dwb]]",
        "Then, seated on the throne of his fathers, Gruffudd turned on the Normans. Lloyd writes that he held himself in no way bound to friendship with Robert because of the help he had received, for the Norman advance along the northern coast was a most dangerous threat to the freedom of Wales. Gruffudd raided the new castle at Rhuddlan, destroyed its outworks, slew many of its defenders and went home with rich spoil, though the solid keep at its heart did not fall.[[cite:cb17-lloyd-1073]] Pennant adds that Gruffudd took and burned the bailey, and that so many of Robert’s men were killed that very few escaped into the towers.[[cite:cb17-pennant-twt]]",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, king of Gwynedd",
        "## A Norman Borough",
        "When King William’s clerks made the great survey of 1086, Rhuddlan, where Gruffudd ap Llywelyn had held court, was the centre of the Norman push into Gwynedd. Around Robert’s castle lay a small borough of eighteen burgesses, brought there to serve the garrison, with the laws and customs of Hereford and Breteuil. They had their church, their mint, their mills and their fisheries in the Clwyd.[[cite:cb17-lloyd-domesday]] Lewis records that under Earl Hugh there had been only eight burgesses, and that Robert raised the number to eighteen, with the same privileges as the men of Hereford.[[cite:cb17-lewis-rhuddlan]]",
        "Robert’s hopes reached far beyond the Clwyd. He held Rhos and Rhufoniog, his new castle of Degannwy stood at the mouth of the Conwy, and he had obtained from the king a grant of all ‘Nortwales’, the whole of Gwynedd, for a rent of £40 a year.[[cite:cb17-lloyd-domesday]]",
        "## The Raid at the Great Orme",
        "Yet his rule did not last. In the early summer of 1088 Robert came home from the quarrels of England to find that the Cymry had used the time well: they had ravaged the lands he had taken, and Rhuddlan had suffered badly.[[cite:cb17-lloyd-domesday]] On 3 July, as he took his midday sleep in his castle at Degannwy, word came that three Welsh ships had been beached at the foot of the Great Orme and that their crews were driving off cattle. He ran down the steep path with a single knight and no armour, and fell under the darts and arrows of the whole Welsh company, who floated their ships on the rising tide and sailed home in triumph.[[cite:cb17-lloyd-domesday]]",
        "-> place-deganwy.html | Degannwy, Robert’s castle at the mouth of the Conwy",
        "## Owain Gwynedd Takes the Castle",
        "The power of Gwynedd rose again under Gruffudd ap Cynan’s son, Owain Gwynedd. Lloyd writes that about 1150, though no record tells of the deed, Owain seems to have taken Rhuddlan Castle and made himself master of Tegeingl.[[cite:cb17-lloyd-owain]]",
        "In 1157 Henry II came with a great army. After the fighting in the woods of Coleshill, the king’s road lay open to Rhuddlan, and Owain drew back further west.[[cite:cb17-lloyd-owain]] The Chronicle of the Princes says that the king ‘proceeded to Rhuddlan in a rage’, while Owain camped at Llwyn Pina and harassed him day and night.[[cite:cb17-brut-rhuddlan]] In the peace that followed, Owain gave up Tegeingl. Rhuddlan Castle became a border fortress once more, in the keeping of Hugh of Beauchamp, and from then on it was a royal castle of the king himself.[[cite:cb17-lloyd-owain]] Pennant writes that Henry added new strength to the castle and left a strong garrison in it before he went home.[[cite:cb17-pennant-twt]]",
        "Owain waited for his moment. When war came again in 1165, his son Dafydd crossed the Clwydian hills into Tegeingl and carried much plunder back into Dyffryn Clwyd, and the castles of Rhuddlan and Basingwerk were in such danger that the king had to lead a hurried march to their relief.[[cite:cb17-lloyd-owain]]",
        "## The Siege of 1167",
        "Owain then set himself to clear the royal castles out of Tegeingl. He took Basingwerk in 1166, and in 1167 he turned to the harder task of Rhuddlan.[[cite:cb17-lloyd-owain]] The forces of Gwynedd were thought hardly equal to it alone, so the Lord Rhys came up from the south to join Owain and his brother Cadwaladr.[[cite:cb17-lloyd-owain]] The Chronicle of the Princes tells it plainly: Owain and Cadwaladr, princes of Gwynedd, and the Lord Rhys, prince of South Wales, came with their armies against the castle of Rhuddlan in Tegeingl, ‘and they sat before it three months’.[[cite:cb17-brut-rhuddlan]]",
        "No help came to the garrison, for Henry was across the sea, deep in his troubles in France. At last, at the end of the year, the defence broke. ‘Then they got the castle,’ the chronicle says, ‘broke it, and burned it, with another castle, Prestatyn also, to the glory of the Welsh; and then every one, happy and victorious,’ went home.[[cite:cb17-brut-rhuddlan,cb17-lloyd-owain]] Lloyd called it the victory that worthily closed Owain’s life as a soldier: the crowning triumph of a long run of successes, won by him and by his father, which had carried the bounds of Gwynedd to the Dyfi and the Dee.[[cite:cb17-lloyd-owain]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, king of Gwynedd",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "## Dafydd ab Owain and the Archbishop",
        "After Owain’s death his son Dafydd ab Owain made Rhuddlan his seat. Lloyd writes that he relied on friendship with the English, and that, ruling from his castle of Rhuddlan country newly won back from long English rule, he strove with all his might to keep the peace between the two peoples.[[cite:cb17-lloyd-dafydd]] Pennant and Lewis add that Henry II gave him Rhuddlan with two other castles when he married Emma, the king’s sister.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "In 1188 Archbishop Baldwin travelled through Wales to preach the Crusade, with Gerald of Wales beside him. Having crossed the Conwy below Degannwy, Gerald wrote, ‘we arrived at Ruthlan, a noble castle on the river Cloyd, belonging to David, the eldest son of Owen, where, at the earnest invitation of David himself, we were handsomely entertained that night.’[[cite:cb17-gerald-rhuddlan,me-gerald-itin]] So the archbishop of Canterbury slept at Twthill as the guest of a prince of Gwynedd.",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## Llywelyn Fawr Wins It Back",
        "In the next generation Llywelyn ab Iorwerth, Llywelyn Fawr, made Gwynedd the leading power in Wales. When King John marched into North Wales in 1211, he came by way of Rhuddlan.[[cite:cb17-lewis-rhuddlan]] Yet the tide soon turned. In 1212, with the pope’s blessing, the Cymry rose, and Llywelyn won back the whole of the Perfeddwlad except the castles of Rhuddlan and Degannwy. Early in 1213 he took those two as well, which, in Lloyd’s words, filled to the full his cup of triumph.[[cite:cb17-lloyd-1213]] The Chronicle of the Princes records it in one line: ‘Llywelyn, son of Iorwerth, reduced the castle of Dyganwy and the castle of Rhuddlan.’[[cite:cb17-brut-rhuddlan]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, prince of Gwynedd",
        "Once more Twthill was a castle of Gwynedd. Its worth shows in what the English crown did when it came back in force. In August 1241 Henry III’s army marched unopposed to Rhuddlan, and afterwards, Lloyd writes, a new royal castle was built in Tegeingl, ‘to take the place of Rhuddlan’, on the rock above the church of Dyserth.[[cite:cb17-lloyd-1241]]",
        "## Edward’s New Castle",
        "The end of the old castle came with the war of 1277. As Edward I moved along the coast road towards Eryri, Lloyd writes, he secured his communications by building strongholds at Flint and Rhuddlan, which later grew into formidable castles.[[cite:cb17-lloyd-1277]] The Chronicle of the Princes says the king fortified a court at Flint, surrounded with vast dykes, then went on to Rhuddlan, ‘and this he also fortified, by surrounding it with dykes; and there he tarried some time’.[[cite:cb17-brut-rhuddlan]]",
        "The new castle was not raised on Twthill. The record of the Royal Commission says that the stone castle founded with a new borough in 1277 replaced an earlier castle at Twt Hill.[[cite:lp-rhuddlan-coflein]] Its builders chose fresh ground about a furlong to the north, resting on the river bank, and the old mound was left to the grass.[[cite:cb17-pennant-twt,lp-rhuddlan-coflein]] At Rhuddlan Edward issued the Statute of Rhuddlan in 1284,[[cite:cb17-lewis-rhuddlan]] but the mound to the south had already seen two hundred years of the history of Gwynedd.",
        "-> place-rhuddlan.html | Rhuddlan Castle, Edward I’s castle of 1277",
        "-> event-statute-of-rhuddlan.html | The Statute of Rhuddlan, 1284",
        "## Three Works at Three Times",
        "When Thomas Pennant came here on his tours, he could still read the whole story in the ground. To the south of the castle, about a furlong away, stood the large artificial mount. Around it ran a very deep ditch, which also took in the abbey, as he called it. The ditch crossed from the edge of the river bank near the road to St Asaph, ran beside another road, and then turned to fall almost into the southern part of the castle’s walled ditch, ‘the whole forming a square area of very great extent’. ‘These different works,’ he wrote, ‘were made at three several times.’[[cite:cb17-pennant-twt]]",
        "Pennant also looked at the steep slope from the castle down to the river, which was defended by high walls and square towers. One of them still stood whole, and he thought them ‘evidently of Norman architecture’, the work that Robert of Rhuddlan had raised at the Conqueror’s command.[[cite:cb17-pennant-twt]] The mound itself he counted as British work, older than any Norman wall.[[cite:cb17-pennant-twt]]",
        "## Twthill Today",
        "Today the mound stands quiet above the river, the oldest of the three works that Pennant saw. It is the best place in Rhuddlan to remember the long story of the red bank: the court where Gruffudd ap Llywelyn kept his ships, the keep that Gruffudd ap Cynan’s men stormed, the castle where Dafydd ab Owain made Gerald welcome, and the walls that Owain Gwynedd and the Lord Rhys besieged for three months and won, as the chronicle says, to the glory of the Welsh.[[cite:cb17-lloyd-1063,cb17-lloyd-1073,cb17-gerald-rhuddlan,cb17-brut-rhuddlan]]",
        "## More to Read",
        "-> town-rhuddlan.html | Rhuddlan, the town",
        "-> battle-twt-hill.html | Twt Hill at Caernarfon, a different hill of the same name",
    ],
    cy=[
        "Daith gerdded fer i’r de o dyrau crwn mawr Castell Rhuddlan, mae twmpath gwyrdd serth yn codi uwchben afon Clwyd. Twthill yw ei enw, ac mae’n hŷn na’r castell y daw’r rhan fwyaf o ymwelwyr i’w weld. Galwodd Thomas Pennant ef yn ‘dwmpath gwneud mawr, safle amddiffynfa arall, o ddyddiad cynnar iawn’, a chredai fod y twmpath, a beth bynnag a safai arno gynt, ‘yn gwbl Frythonig’, yn waith brenhinoedd Gwynedd.[[cite:cb17-pennant-twt]] Am ddwy ganrif cyn i Edward I ddechrau ei gastell newydd yn 1277, hwn oedd castell Rhuddlan: llys brenin o Gymro, cadarnle Normanaidd, a gwobr a enillodd tywysogion Gwynedd yn ôl dro ar ôl tro.[[cite:lp-rhuddlan-coflein,cb17-lloyd-1063,cb17-brut-rhuddlan]]",
        "|| Saif | Tua ffyrlong i’r de o Gastell Rhuddlan, uwchben afon Clwyd[[cite:cb17-pennant-twt]]",
        "|| Llys brenhinol | Y Brenin Gruffudd ap Llywelyn yn 1063[[cite:cb17-lloyd-1063]]",
        "|| Castell Normanaidd | Codwyd yn 1073 i Robert o Ruddlan[[cite:cb17-lloyd-1073]]",
        "|| Cipiwyd gan Wynedd | Tua 1150, yn 1167 ac yn 1213[[cite:cb17-lloyd-owain,cb17-lloyd-1213]]",
        "|| Disodlwyd | Gan gastell newydd Edward I, a ddechreuwyd yn 1277[[cite:lp-rhuddlan-coflein]]",
        "## Y Lan Rudd",
        "Ystyr Rhuddlan yw’r lan rudd. Credai Samuel Lewis fod yr enw’n dod o liw coch y pridd ar hyd afon Clwyd, a disgrifiodd Pennant y dref yn eistedd yn uchel ar lannau coch, cleiog yr afon.[[cite:cb17-lewis-rhuddlan,cb17-pennant-twt]] Yma daw bryniau Gwynedd i lawr at yr arfordir ac mae iseldir agored y gogledd-ddwyrain yn dechrau, ac mae’r lle wedi gweld rhyfel ers yr amseroedd cynharaf.",
        "Ar y morfa islaw’r dref, Morfa Rhuddlan, ymladdwyd brwydr yn 796 OC rhwng y Cymry a gwŷr Mersia, a syrthiodd Caradog, brenin Gwynedd, yno. Ysgrifennodd Pennant y credid mai i’r dydd hwnnw y gwnaed yr alaw Gymreig leddf a hardd Morfa Rhuddlan, ‘oherwydd nid buddugoliaethau yw unig destunau’r delyn’.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "-> battle-morfa-rhuddlan.html | Brwydr Morfa Rhuddlan, 795 OC",
        "Mae Lewis a Pennant ill dau’n cofnodi mai Llywelyn ap Seisyll, brenin Gwynedd, a gododd yr amddiffynfa gyntaf yma; teyrnasai o 1015 a gwnaeth Ruddlan yn brif gartref iddo. Credai Pennant mai ei waith ef oedd y twmpath ei hun, a’i fod ‘yn gartref i’n tywysogion o’r adeg honno’.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "## Llys Gruffudd ap Llywelyn",
        "Wedi marw Llywelyn yn 1021, cadwodd ei fab Gruffudd ap Llywelyn Ruddlan yn gartref iddo.[[cite:cb17-lewis-rhuddlan]] Disgrifia J. E. Lloyd ef fel llys brenhinol i Ruffudd, lle gallai ei longau orwedd yn ddiogel yng ngheg yr afon, yn barod i gludo’r brenin i unrhyw borthladd yn ei diroedd. Bu Rhuddlan unwaith yn nwylo ieirll Mersia, ond roedd Gruffudd wedi clirio’r holl wlad oddi yma hyd ddyffryn Maelor, hyd Glawdd Wat, o’i gwladychwyr Seisnig. Nid oeddent mwyach yn trin caeau Prestatyn, Mertyn, Chwitffordd, Broncoed a’r Hob, a chadwai Gruffudd neuadd arall ym Mistre, ger afon Alun, lle dygai ei bobl eu dyledion iddo.[[cite:cb17-lloyd-1063]]",
        "Yn 1063 rhuthrodd yr Iarll Harold o Wessex yn ddisymwth am Ruddlan, gan obeithio dal y brenin cyn iddo allu ffoi. Ond cafodd Gruffudd rybudd mewn pryd. Aeth ar fwrdd un o’r llongau a nofiai gyda’r llanw dan ragfuriau ei gastell, a llithro allan drwy’r Foryd, rhyd y môr afon Clwyd, i’r môr agored cyn y gallai’r rhai a’i hymlidiai ei gyrraedd. Ysgrifenna Lloyd fod mwg ei longau a’i dai a’i neuaddau’n llosgi yn dweud wrtho o bell am siom a dicter Harold.[[cite:cb17-lloyd-1063]] Mae Pennant a Lewis yn adrodd yr un hanes: llosgodd Harold y llys yn Rhuddlan a phob llong a adawyd yn yr harbwr.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, brenin Cymru",
        "## Robert o Ruddlan",
        "Ddeng mlynedd yn ddiweddarach daeth y Normaniaid. Roedd Hugh o Avranches wedi’i wneud yn Iarll Caer, ac am ddeng mlynedd ar hugain bu’n tra-arglwyddiaethu ar y Mers gogleddol. Ei brif raglaw oedd ei gefnder Robert, a hyfforddwyd mewn arfau yn llys Edward y Cyffeswr.[[cite:cb17-lloyd-1073]] Yn 1073, ar orchymyn y Brenin Gwilym, codwyd castell ar safle cadarnle Gruffudd ap Llywelyn yn Rhuddlan, a rhoddwyd Robert yn ben arno. Roedd i’w ddefnyddio, a chantref Tegeingl o’i gwmpas, yn sylfaen, yn gyntaf yn erbyn Rhos a Rhufoniog ac yn ddiweddarach yn erbyn Môn ac Eryri.[[cite:cb17-lloyd-1073]] O’r lle y cafodd ei enw: Robert o Ruddlan, neu Robert ‘de Rotelan’.[[cite:cb17-lewis-rhuddlan]]",
        "Dyma’r castell y mae Twthill yn fwnt iddo. Mae Buchedd Gruffudd ap Cynan, a ysgrifennwyd yn nheyrnasiad ei fab Owain Gwynedd, yn sôn am ‘y baili’ ac ‘y twr’ fel dwy ran o’r castell yn Rhuddlan: gorthwr ar ei fwnt, a buarth wrth ei droed.[[cite:cb17-lloyd-1073,cb17-lloyd-domesday,cb17-pennant-twt]]",
        "Cyn hir dechreuodd Robert ryfel hir â brenhinoedd Gwynedd. Ceisiodd ddal y Brenin Bleddyn yn ddirybudd a bu bron iddo lwyddo. Dihangodd y brenin, ond aeth mintai fach Robert â llawer o ysbail.[[cite:cb17-lloyd-1073]]",
        "## Gruffudd ap Cynan wrth y Porth",
        "Ymhlith y rhai a ddaeth i Ruddlan yn y blynyddoedd hynny roedd gŵr ifanc o linach frenhinol Gwynedd, Gruffudd ap Cynan, mab Cynan ab Iago, a fagwyd yn alltud yn Iwerddon.[[cite:k3-gcynan-dwb]] Yn 1075 aeth ar long i Ruddlan a gofyn i Robert am gymorth yn erbyn y gwŷr a ddaliai goron Gwynedd, a rhoddodd Robert ef yn llawen. Anfonwyd trigain o wŷr o Degeingl a phedwar ugain o Fôn i Lŷn, a chyda’u help enillodd Gruffudd ei fuddugoliaethau cyntaf.[[cite:cb17-lloyd-1073,k3-gcynan-dwb]]",
        "Yna, ar orsedd ei dadau, trodd Gruffudd ar y Normaniaid. Ysgrifenna Lloyd nad oedd yn ei ystyried ei hun mewn unrhyw ffordd yn rhwym i gyfeillgarwch â Robert oherwydd y cymorth a gawsai, gan fod cynnydd y Normaniaid ar hyd arfordir y gogledd yn fygythiad peryglus iawn i ryddid Cymru. Ymosododd Gruffudd ar y castell newydd yn Rhuddlan, dinistrio’i allfuriau, lladd llawer o’i amddiffynwyr a mynd adref ag ysbail fawr, er na syrthiodd y gorthwr cadarn yn ei galon.[[cite:cb17-lloyd-1073]] Ychwanega Pennant i Ruffudd gipio’r beili a’i losgi, ac i gynifer o wŷr Robert gael eu lladd nes mai ychydig iawn a ddihangodd i’r tyrau.[[cite:cb17-pennant-twt]]",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, brenin Gwynedd",
        "## Bwrdeistref Normanaidd",
        "Pan wnaeth clercod y Brenin Gwilym yr arolwg mawr yn 1086, Rhuddlan, lle cynhaliodd Gruffudd ap Llywelyn ei lys, oedd canolfan gwthiad y Normaniaid i Wynedd. O amgylch castell Robert roedd bwrdeistref fechan o ddeunaw bwrdais, a ddygwyd yno i wasanaethu’r garsiwn, â chyfreithiau ac arferion Henffordd a Breteuil. Roedd ganddynt eu heglwys, eu bathdy, eu melinau a’u pysgodfeydd yn afon Clwyd.[[cite:cb17-lloyd-domesday]] Cofnoda Lewis mai dim ond wyth bwrdais a fu dan yr Iarll Hugh, ac i Robert godi’r nifer i ddeunaw, â’r un breintiau â gwŷr Henffordd.[[cite:cb17-lewis-rhuddlan]]",
        "Cyrhaeddai gobeithion Robert ymhell y tu hwnt i afon Clwyd. Daliai Ros a Rhufoniog, safai ei gastell newydd yn Negannwy wrth aber Conwy, a chawsai gan y brenin rodd o holl ‘Nortwales’, Gwynedd gyfan, am rent o £40 y flwyddyn.[[cite:cb17-lloyd-domesday]]",
        "## Y Cyrch wrth y Gogarth",
        "Eto ni pharhaodd ei rym. Ddechrau haf 1088 daeth Robert adref o gwerylon Lloegr a chael bod y Cymry wedi defnyddio’r amser yn dda: roeddent wedi anrheithio’r tiroedd a gymerodd, a dioddefodd Rhuddlan yn enbyd.[[cite:cb17-lloyd-domesday]] Ar 3 Gorffennaf, wrth iddo gysgu ganol dydd yn ei gastell yn Negannwy, daeth gair fod tair llong Gymreig wedi’u tynnu i’r lan wrth droed y Gogarth a bod eu criwiau’n gyrru gwartheg ymaith. Rhedodd i lawr y llwybr serth gydag un marchog a heb arfwisg, a syrthiodd dan bicellau a saethau holl fintai’r Cymry, a nofiodd eu llongau ar y llanw a hwylio adref yn fuddugoliaethus.[[cite:cb17-lloyd-domesday]]",
        "-> place-deganwy.html | Degannwy, castell Robert wrth aber Conwy",
        "## Owain Gwynedd yn Cipio’r Castell",
        "Cododd grym Gwynedd eto dan fab Gruffudd ap Cynan, Owain Gwynedd. Ysgrifenna Lloyd fod Owain, tua 1150, er nad oes cofnod o’r gamp, fel petai wedi cipio Castell Rhuddlan a’i wneud ei hun yn feistr ar Degeingl.[[cite:cb17-lloyd-owain]]",
        "Yn 1157 daeth Harri II â byddin fawr. Wedi’r ymladd yng nghoedydd Cwnsyllt, roedd ffordd y brenin yn agored i Ruddlan, a chiliodd Owain ymhellach i’r gorllewin.[[cite:cb17-lloyd-owain]] Dywed Brut y Tywysogion i’r brenin fynd ‘i Ruddlan yn ei ddicter’, tra gwersyllai Owain yn Llwyn Pina a’i boeni ddydd a nos.[[cite:cb17-brut-rhuddlan]] Yn yr heddwch a ddilynodd, ildiodd Owain Degeingl. Aeth Castell Rhuddlan yn amddiffynfa ar y ffin unwaith eto, yng ngofal Hugh de Beauchamp, ac o hynny allan roedd yn gastell brenhinol i’r brenin ei hun.[[cite:cb17-lloyd-owain]] Ysgrifenna Pennant i Harri ychwanegu nerth newydd i’r castell a gadael garsiwn cryf ynddo cyn mynd adref.[[cite:cb17-pennant-twt]]",
        "Arhosodd Owain am ei gyfle. Pan ddaeth rhyfel eto yn 1165, croesodd ei fab Dafydd fryniau Clwyd i Degeingl a chario llawer o ysbail yn ôl i Ddyffryn Clwyd, ac roedd cestyll Rhuddlan a Dinas Basing mewn cymaint o berygl nes y bu’n rhaid i’r brenin arwain ymgyrch frysiog i’w hachub.[[cite:cb17-lloyd-owain]]",
        "## Gwarchae 1167",
        "Yna aeth Owain ati i glirio cestyll y brenin o Degeingl. Cipiodd Ddinas Basing yn 1166, ac yn 1167 trodd at y dasg anos, Rhuddlan.[[cite:cb17-lloyd-owain]] Ni thybid bod lluoedd Gwynedd ar eu pennau eu hunain yn ddigon, felly daeth yr Arglwydd Rhys i fyny o’r de i ymuno ag Owain a’i frawd Cadwaladr.[[cite:cb17-lloyd-owain]] Mae Brut y Tywysogion yn ei adrodd yn blaen: daeth Owain a Chadwaladr, tywysogion Gwynedd, a’r Arglwydd Rhys, tywysog Deheubarth, gyda’u byddinoedd yn erbyn castell Rhuddlan yn Nhegeingl, ‘a buont o’i flaen dri mis’.[[cite:cb17-brut-rhuddlan]]",
        "Ni ddaeth cymorth i’r garsiwn, gan fod Harri dros y môr, ynghanol ei helbulon yn Ffrainc. O’r diwedd, ar ddiwedd y flwyddyn, torrodd yr amddiffyn. ‘Ac yna cawsant y castell,’ medd y Brut, ‘ei dorri a’i losgi, a chastell arall, Prestatyn hefyd, er gogoniant i’r Cymry; ac yna aeth pawb, yn llawen ac yn fuddugol,’ adref.[[cite:cb17-brut-rhuddlan,cb17-lloyd-owain]] Galwodd Lloyd hi’r fuddugoliaeth a gaeodd yn deilwng fywyd Owain fel milwr: coron cyfres hir o lwyddiannau, a enillwyd ganddo ef a’i dad, a gariodd ffiniau Gwynedd hyd Ddyfi a Dyfrdwy.[[cite:cb17-lloyd-owain]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, brenin Gwynedd",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "## Dafydd ab Owain a’r Archesgob",
        "Wedi marw Owain gwnaeth ei fab Dafydd ab Owain Ruddlan yn gartref iddo. Ysgrifenna Lloyd ei fod yn dibynnu ar gyfeillgarwch â’r Saeson, ac iddo, wrth reoli o’i gastell yn Rhuddlan wlad newydd ei hennill yn ôl o dra-arglwyddiaeth hir y Saeson, ymdrechu â’i holl nerth i gadw’r heddwch rhwng y ddwy genedl.[[cite:cb17-lloyd-dafydd]] Ychwanega Pennant a Lewis i Harri II roi Rhuddlan iddo gyda dau gastell arall pan briododd ag Emma, chwaer y brenin.[[cite:cb17-pennant-twt,cb17-lewis-rhuddlan]]",
        "Yn 1188 teithiodd yr Archesgob Baldwin drwy Gymru i bregethu’r Groesgad, a Gerallt Gymro wrth ei ochr. Wedi croesi afon Conwy islaw Degannwy, ysgrifennodd Gerallt, ‘daethom i Ruddlan, castell urddasol ar afon Clwyd, eiddo Dafydd, mab hynaf Owain, lle, ar wahoddiad taer Dafydd ei hun, y cawsom groeso hael y noson honno.’[[cite:cb17-gerald-rhuddlan,me-gerald-itin]] Felly cysgodd archesgob Caergaint yn Nhwthill yn westai i dywysog o Wynedd.",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Llywelyn Fawr yn ei Ennill yn Ôl",
        "Yn y genhedlaeth nesaf gwnaeth Llywelyn ab Iorwerth, Llywelyn Fawr, Wynedd yn brif rym Cymru. Pan orymdeithiodd y Brenin John i Ogledd Cymru yn 1211, daeth ar hyd ffordd Rhuddlan.[[cite:cb17-lewis-rhuddlan]] Eto trodd y llanw’n fuan. Yn 1212, â bendith y pab, cododd y Cymry, ac adenillodd Llywelyn y Berfeddwlad gyfan ac eithrio cestyll Rhuddlan a Degannwy. Yn gynnar yn 1213 cipiodd y ddau hynny hefyd, a lanwodd, yng ngeiriau Lloyd, ei gwpan buddugoliaeth i’r ymylon.[[cite:cb17-lloyd-1213]] Mae Brut y Tywysogion yn ei gofnodi mewn un llinell: ‘darostyngodd Llywelyn fab Iorwerth gastell Degannwy a chastell Rhuddlan.’[[cite:cb17-brut-rhuddlan]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, tywysog Gwynedd",
        "Unwaith eto roedd Twthill yn gastell i Wynedd. Gwelir ei werth yn yr hyn a wnaeth coron Lloegr pan ddaeth yn ôl mewn grym. Ym mis Awst 1241 gorymdeithiodd byddin Harri III yn ddiwrthwynebiad i Ruddlan, ac wedyn, medd Lloyd, codwyd castell brenhinol newydd yn Nhegeingl, ‘i gymryd lle Rhuddlan’, ar y graig uwchben eglwys Diserth.[[cite:cb17-lloyd-1241]]",
        "## Castell Newydd Edward",
        "Daeth diwedd yr hen gastell gyda rhyfel 1277. Wrth i Edward I symud ar hyd ffordd yr arfordir tuag at Eryri, medd Lloyd, diogelodd ei gysylltiadau trwy godi cadarnleoedd yn y Fflint ac yn Rhuddlan, a dyfodd yn ddiweddarach yn gestyll aruthrol.[[cite:cb17-lloyd-1277]] Dywed Brut y Tywysogion i’r brenin gadarnhau llys yn y Fflint, wedi’i amgylchu â chloddiau mawrion, ac yna fynd ymlaen i Ruddlan, ‘a chadarnhaodd hwnnw hefyd, trwy ei amgylchu â chloddiau; ac yno yr arhosodd beth amser’.[[cite:cb17-brut-rhuddlan]]",
        "Nid ar Dwthill y codwyd y castell newydd. Dywed cofnod y Comisiwn Brenhinol fod y castell carreg a sefydlwyd gyda bwrdeistref newydd yn 1277 wedi disodli castell cynharach yn Twt Hill.[[cite:lp-rhuddlan-coflein]] Dewisodd ei adeiladwyr dir newydd tua ffyrlong i’r gogledd, yn gorffwys ar lan yr afon, a gadawyd yr hen dwmpath i’r glaswellt.[[cite:cb17-pennant-twt,lp-rhuddlan-coflein]] Yn Rhuddlan cyhoeddodd Edward Statud Rhuddlan yn 1284,[[cite:cb17-lewis-rhuddlan]] ond roedd y twmpath i’r de eisoes wedi gweld dau gan mlynedd o hanes Gwynedd.",
        "-> place-rhuddlan.html | Castell Rhuddlan, castell Edward I o 1277",
        "-> event-statute-of-rhuddlan.html | Statud Rhuddlan, 1284",
        "## Tri Gwaith ar Dair Adeg",
        "Pan ddaeth Thomas Pennant yma ar ei deithiau, gallai ddarllen yr hanes cyfan yn y tir o hyd. I’r de o’r castell, tua ffyrlong i ffwrdd, safai’r twmpath gwneud mawr. O’i amgylch rhedai ffos ddofn iawn, a gymerai i mewn hefyd yr abaty, fel y’i galwai. Croesai’r ffos o ymyl glan yr afon ger y ffordd i Lanelwy, rhedai wrth ochr ffordd arall, ac yna troai i ddisgyn bron i ran ddeheuol ffos furiog y castell, ‘y cyfan yn ffurfio darn sgwâr eang iawn’. ‘Gwnaed y gwahanol weithfeydd hyn,’ ysgrifennodd, ‘ar dair adeg wahanol.’[[cite:cb17-pennant-twt]]",
        "Edrychodd Pennant hefyd ar y llethr serth o’r castell i lawr at yr afon, a amddiffynnid gan furiau uchel a thyrau sgwâr. Safai un ohonynt yn gyfan o hyd, a thybiai eu bod ‘o bensaernïaeth Normanaidd yn amlwg’, y gwaith a gododd Robert o Ruddlan ar orchymyn y Concwerwr.[[cite:cb17-pennant-twt]] Cyfrifai’r twmpath ei hun yn waith Brythonig, yn hŷn nag unrhyw fur Normanaidd.[[cite:cb17-pennant-twt]]",
        "## Twthill Heddiw",
        "Heddiw saif y twmpath yn dawel uwchben yr afon, yr hynaf o’r tri gwaith a welodd Pennant. Dyma’r lle gorau yn Rhuddlan i gofio hanes hir y lan rudd: y llys lle cadwai Gruffudd ap Llywelyn ei longau, y gorthwr y rhuthrodd gwŷr Gruffudd ap Cynan arno, y castell lle croesawodd Dafydd ab Owain Erallt, a’r muriau y bu Owain Gwynedd a’r Arglwydd Rhys yn gwarchae arnynt am dri mis a’u hennill, fel y dywed y Brut, er gogoniant i’r Cymry.[[cite:cb17-lloyd-1063,cb17-lloyd-1073,cb17-gerald-rhuddlan,cb17-brut-rhuddlan]]",
        "## Rhagor i’w Ddarllen",
        "-> town-rhuddlan.html | Tref Rhuddlan",
        "-> battle-twt-hill.html | Twt Hill yng Nghaernarfon, bryn arall o’r un enw",
    ])


LONG["usk-castle"] = dict(
    en=[
        "Usk Castle stands on a steep, wooded hill above the little town of Usk, Brynbuga in Cymraeg, where the river Usk comes out of the hills into its broad vale. William Coxe wrote in 1801 that no castle in Monmouthshire had been subject to more frequent assaults.[[cite:cb17-coxe-usk]] Over five centuries it was taken by a Welsh lord of Caerleon, betrayed and won back, besieged by a king, stormed by Owain Glyndŵr’s men, and made the favourite home of the house of York. Beneath its walls the son of Owain Glyndŵr fought one of the hardest battles of the great rising.[[cite:cb17-lloyd-usk,bt-pwll-usk,cb17-coxe-usk]]",
        "|| Stands | On an abrupt hill east of the river Usk, above the town[[cite:cb17-coxe-usk]]",
        "|| Built by | The Clare family, Norman lords of Netherwent, in the 12th century[[cite:cb17-coxe-usk,cb17-lloyd-usk]]",
        "|| Held by Welsh lords | Morgan ab Owain after 1136; Hywel ab Iorwerth until 1174[[cite:cb17-lloyd-usk]]",
        "|| Battle | Pwll Melyn, beside the castle, 5 May 1405[[cite:bt-pwll-usk,bt-wylie2-usk]]",
        "|| Great hall | 48 feet by 24, as Coxe measured it[[cite:cb17-coxe-usk]]",
        "## Burrium and Bryn Buga",
        "The hill was a strong place long before the castle. In Roman times there was a fort at Usk, the Burrium of the old Roman road book. J. E. Lloyd writes that Roman tiles and pottery had been found near the county gaol, with broken inscriptions telling of the work of the Second Legion, whose great fortress stood a few miles down the river at Caerleon. Roads ran out from Caerleon east to Caerwent, west to the forts of Glamorgan, and north to Burrium.[[cite:cb17-lloyd-burrium]]",
        "Coxe thought the place had been a stronghold of the Britons before the Romans came, and he noticed that some writers linked the Roman name Burrium with the Welsh name of the town, Bryn Buga.[[cite:cb17-coxe-usk]] Whatever the truth of that, the name Brynbuga has lasted, and the hill on which the castle stands still looks down on the meeting of roads and river that drew the legions here.",
        "-> place-caerleon.html | Caerleon, the fortress of the Second Legion",
        "## The Clares Come to Netherwent",
        "The Normans reached the lower Usk in the reign of Henry I. Some time before 1119 the king gave Gwent Is Coed, Netherwent, to Walter fitz Richard, brother of Gilbert fitz Richard, the winner of Ceredigion, and so set the Clare family between the Usk and the Wye.[[cite:cb17-lloyd-usk]] Coxe could find no record of who founded Usk Castle, but he believed it came down to the earls of Gloucester from the Clares who first won this country, and that the building itself was plainly of the Norman age.[[cite:cb17-coxe-usk]] G. T. Clark, who studied the castles of the whole March, counted Usk with Newport and Abergavenny among the castles posted along the river, and wrote that parts of it were old.[[cite:cb17-clark-usk]]",
        "## Morgan ab Owain Takes the Castle",
        "The Welsh did not leave the new castle in peace. In the years of revolt after 1136, as the tide of the Welsh rising grew, the leading figure in the valley of the lower Usk was Morgan ab Owain. Lloyd writes that he was bold and daring: he seized the castle of Usk, and in the confusion of the time made himself lord of Caerleon. The Norman chronicler Orderic Vitalis wrote simply that ‘Morgan the Welshman held Usk’.[[cite:cb17-lloyd-usk]]",
        "Clark noted that Caerleon, between Newport and Usk, was the heritage of a Welsh family and stayed long in their hands.[[cite:cb17-clark-usk]] Morgan, and after him his brother Iorwerth ab Owain, were lords of Caerleon, and for a time Usk was a Welsh castle again.[[cite:cb17-lloyd-usk,cs-lloyd-1173]]",
        "## Hywel ab Iorwerth and the Seer",
        "A generation later the castle was in the hands of Morgan’s nephew, Hywel ab Iorwerth. In 1173, when a great revolt broke out against Henry II, Hywel’s father Iorwerth won back the keep of Caerleon, and Hywel led a great raid through Netherwent to the very walls of Chepstow.[[cite:cb17-lloyd-usk,cs-lloyd-1173]]",
        "Gerald of Wales tells a strange story of these days. Near Caerleon lived a Welshman named Meilyr, who was said to know hidden things and things to come. When Henry II made peace in his kingdom, Hywel feared the king’s anger for the war he had waged. Meilyr told him not to be afraid, for the king would have to hurry overseas, since the king of France was besieging one of his cities. Three days later the news came that Rouen was under siege.[[cite:cb17-gerald-usk]]",
        "Meilyr also warned Hywel, long before it happened, that his castle at Usk would be betrayed. In 1174, Lloyd writes, the castle of Usk, which Hywel held, was betrayed into the hands of Earl Richard’s men, as the king’s Pipe Roll also records.[[cite:cb17-lloyd-usk]] Gerald adds that Meilyr had foretold that he himself would be wounded but not killed, and would escape alive from the town. In this alone he was wrong: he was wounded at Usk and died of the wound soon after.[[cite:cb17-gerald-usk]]",
        "## The Archbishop at Usk",
        "Fourteen years later the castle saw a gentler gathering. In the spring of 1188 Archbishop Baldwin came through Gwent to preach the Crusade, with Gerald of Wales beside him. ‘At the castle of Usk,’ Gerald wrote, ‘a multitude of persons, influenced by the archbishop’s sermon, and by the exhortations of the good and worthy William bishop of Landaf … were signed with the cross; Alexander archdeacon of Bangor acting as interpreter to the Welsh.’[[cite:cb17-gerald-usk,me-gerald-itin]] So the preaching at Usk was carried to the people in Cymraeg.",
        "From Usk the travellers went on to Caerleon and Newport, crossing the river Usk three times on the way.[[cite:cb17-gerald-usk]] Gerald also wrote of the men of Gwent that they were more skilled with the bow than those of any other part of Wales, and that their longbows were made not of horn, ivory or yew but of wild elm.[[cite:me-gerald-itin]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## A King at the Gate",
        "In the thirteenth century Usk passed to the Marshal earls, and in 1233 it stood at the centre of a war. Earl Richard Marshal had quarrelled with the foreign favourites who ruled Henry III, and in August the king came west to bring him to heel. On 6 September Henry laid siege to the castle of Usk.[[cite:cb17-lloyd-usk]]",
        "The castle held. Lloyd writes that the king’s failure to take it put him for a time in a wiser frame of mind, and he offered to drop all his quarrel with the earl if Richard would only hand over the castle for form’s sake. Richard agreed, and the king put his own men in.[[cite:cb17-lloyd-usk]] But the castle was not given back as promised, and that autumn Earl Richard, tired of waiting, took it back from the royal garrison by force.[[cite:cb17-lloyd-usk]]",
        "That stroke brought Llywelyn ab Iorwerth into the war on the earl’s side. Through the winter the Welsh and the Marshal’s men fought together along the March, chiefly in the valleys of the Usk and the Wye. The earl won Abergavenny, Newport and Monmouth to add to his own castles of Usk, Caerleon and Chepstow, and he drove the king himself out of his camp at Grosmont in a dawn attack in November.[[cite:cb17-lloyd-usk]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, prince of Gwynedd",
        "-> place-grosmont-castle.html | Grosmont Castle, where the king was surprised",
        "## The Clares Return",
        "Earl Gilbert Marshal held Usk among his castles at his death in 1241, and when the great Marshal inheritance was shared out a few years later, Earl Richard de Clare of Gloucester took Caerleon and Usk.[[cite:cb17-lloyd-usk]] Coxe found that when Richard died in 1262, his widow Maud held the castle and manor of Usk as part of her dower.[[cite:cb17-coxe-usk]]",
        "The castle was caught up again in the Barons’ War. In 1265 Simon de Montfort, now in alliance with Llywelyn ap Gruffudd, Prince of Wales, marched south hoping to cross the Severn. Lloyd writes that he took Monmouth, Usk and Newport, all Gloucester castles at the time, without much difficulty, and let Llywelyn loose upon the plains of Gwent.[[cite:cb17-lloyd-usk]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "The last Clare earl, Gilbert, fell at Bannockburn in 1314. His sister Elizabeth brought Usk to her husband John de Burgh, and it was Elizabeth de Burgh, lady of Usk, who first gave the town its charter.[[cite:cb17-coxe-usk]]",
        "## The Mortimers and Adam of Usk",
        "Through Elizabeth’s granddaughter, who married Lionel, duke of Clarence, son of Edward III, the castle passed to their daughter Philippa and her husband Edmund Mortimer, earl of March.[[cite:cb17-coxe-usk]] The Mortimers made Usk one of their homes. Their son Roger was born at Usk in 1374. The prioress of Usk was his godmother, and in the parliament of 1386 he was declared heir to the crown.[[cite:cb17-coxe-usk]] In 1398 Roger confirmed the town’s charter by a deed dated at ‘his castle of Usk’.[[cite:cb17-coxe-usk]]",
        "The Mortimers were also patrons of one of the great writers of medieval Wales. Adam of Usk came from the town, and Edmund Mortimer, lord of Usk, paid for him to study law at Oxford, where he became a doctor of laws and taught in the university.[[cite:pg-adam-dwb,t3c-adam-usk]] Adam’s Latin chronicle is one of the richest sources for the rising of Owain Glyndŵr, and he never forgot his home: in his will he left to ‘my native church, that is, of Usk’ his books for the services, with vestments and copes embroidered with his arms.[[cite:pg-adam-dwb,t3c-adam-usk]]",
        "-> person-adam-of-usk.html | Adam of Usk, chronicler",
        "## Glyndŵr Comes to Usk",
        "In the great rising the castles of the south fell one after another. After Cardiff fell, late in 1403, the historian J. H. Wylie wrote, Caerphilly, Usk, Caerleon and Newport followed the same fate, and thirty thousand men were reckoned to be at Owain’s call.[[cite:cf-wylie-1404]] Far away in Rome, Adam of Usk heard that Owain’s host had overthrown castles in Wales and the March, Usk, Caerleon and Newport among them.[[cite:t3c-adam-usk]]",
        "The town suffered too. Coxe found that the old charter of Usk had been destroyed when Owain’s men burned the town, and that it was confirmed again by Edmund Mortimer, earl of March, in the third year of Henry V.[[cite:cb17-coxe-usk]] In his day the people of Usk still pointed to old houses of hewn stone in ruins and said that Glyndŵr had laid them waste.[[cite:cb17-coxe-usk]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## The Battle of Pwll Melyn",
        "By the spring of 1405 the king’s men held Usk again, and the castle had been put in some state of defence. Inside it were Lord Grey of Codnor, Sir John Greyndour and many of the king’s soldiers.[[cite:bt-pwll-usk]] That spring the Welsh struck along the border of Gwent. In March a great force from Glamorgan came against Grosmont.[[cite:bt-wylie2-usk]] Then Owain’s eldest son, Gruffudd ab Owain, led a strong army against the castle of Usk itself.[[cite:bt-pwll-usk]]",
        "The garrison came out to meet them. Wylie wrote that the Welsh fought with courage and with skilful use of pikes and bows, but the English pursued them across the river Usk and into the hill country of Upper Gwent, driving them through the monks’ wood, Monkswood, a mile and a half from Usk, where Gruffudd was taken.[[cite:bt-wylie2-usk,bt-pwll-usk]] Owain’s brother Tudur fell in the battle, and so like Owain was he that the English at first believed they had killed the prince himself.[[cite:bt-wylie2-usk]]",
        "The cost was very heavy. Adam of Usk wrote that three hundred prisoners were beheaded in front of the castle, and Gruffudd ab Owain was taken to London, where he died a prisoner in the Tower.[[cite:bt-pwll-usk]] Yet the rising was far from over. Within months a French army sailed for Wales, and early in August it landed at Milford Haven, where, in Wylie’s words, it was met by Owain with a large force amid great rejoicing.[[cite:bt-wylie2-usk]]",
        "-> battle-pwll-melyn.html | The battle of Pwll Melyn, 1405",
        "## The House of York",
        "The last Mortimer earl died in 1425, and his lands went to his nephew Richard, duke of York.[[cite:cb17-coxe-usk]] Coxe wrote that the castle of Usk was a favourite home of this ‘descendant and father of kings’. The poet Thomas Churchyard, describing the castles of Wales, wrote of Usk as ‘a seate where kings and princes have been borne’, and added that King Edward IV and King Richard III were said to have been born there.[[cite:cb17-coxe-usk]]",
        "When Richard III fell, the castle came to Henry VII through his marriage with the daughter of Edward IV. Later it belonged to William Herbert, first earl of Pembroke of the second creation, and his family held great estates across Gwent and Glamorgan. Coxe was told that the last Herbert owner, Philip, earl of Pembroke, could ride almost all the way from near Monmouth to beyond Cowbridge, nearly sixty miles, on his own land.[[cite:cb17-coxe-usk]] Philip’s daughter brought it to Thomas, Viscount Windsor, and their grandson sold it to Valentine Morris of Piercefield; from him it went to Lord Clive and then, in Coxe’s day, to the Duke of Beaufort.[[cite:cb17-coxe-usk]]",
        "## The Ruin Coxe Saw",
        "When Coxe made his tour, begun in the company of the artist Sir Richard Colt Hoare, at the end of the eighteenth century, the ruins stood on their steep hill east of the river, following the curve of the hill. They were made up of a great outer shell around a court, with outworks to the west formed by two straight walls meeting at a round tower.[[cite:cb17-coxe-usk]] At the end of the southern wall stood a grand gateway with a groove for a portcullis, the main entrance, whose upper part had been made into a farmhouse.[[cite:cb17-coxe-usk]]",
        "The walls were strengthened with round and square towers, with long, narrow loops for the defenders. Within were rooms with chimneys and a baronial hall measuring 48 feet by 24, and there was a square keep.[[cite:cb17-coxe-usk]] From the terrace outside the castle, under the ivy-covered tower that hangs over the edge of the slope, Coxe looked down on the town spread out on the level ground below, the white church of Llanbadoc across the river, and the Usk glittering as it passed the bridge.[[cite:cb17-coxe-usk]]",
        "## Adam’s Epitaph",
        "Down in the town, the priory church of Usk keeps a treasure of its own. Adam of Usk died early in 1430 and was buried in the church, and his epitaph, written in Cymraeg in the strict cywydd metre, can still be seen there.[[cite:pg-adam-dwb]] For years scholars had puzzled over a long, narrow brass in the church, and some had taken it for a mixture of Latin and Welsh. Coxe reported that the best judges of the language were sure it was wholly Welsh, written in the dialect of Gwent used in the Middle Ages.[[cite:cb17-coxe-usk]]",
        "So the story of Usk Castle ends, fittingly, with a Welshman from the town. The lords of Usk came and went, Clares, Marshals, Mortimers and the house of York, but the lawyer and chronicler they had sent to Oxford came home to lie in his own church, under a verse in his own language.",
        "## More to Read",
        "-> town-usk.html | Usk, the town",
        "-> place-rhaglan.html | Raglan Castle, a few miles to the north",
    ],
    cy=[
        "Saif Castell Brynbuga ar fryn serth, coediog uwchben tref fach Brynbuga, lle daw afon Wysg allan o’r bryniau i’w dyffryn llydan. Ysgrifennodd William Coxe yn 1801 na fu unrhyw gastell yn Sir Fynwy dan ymosodiad yn amlach.[[cite:cb17-coxe-usk]] Dros bum canrif fe’i cipiwyd gan arglwydd Cymreig o Gaerllion, ei fradychu a’i ennill yn ôl, gosododd brenin warchae arno, rhuthrodd gwŷr Owain Glyndŵr arno, a daeth yn hoff gartref tŷ Iorc. Dan ei furiau ymladdodd mab Owain Glyndŵr un o frwydrau caletaf y gwrthryfel mawr.[[cite:cb17-lloyd-usk,bt-pwll-usk,cb17-coxe-usk]]",
        "|| Saif | Ar fryn serth i’r dwyrain o afon Wysg, uwchben y dref[[cite:cb17-coxe-usk]]",
        "|| Codwyd gan | Teulu Clare, arglwyddi Normanaidd Gwent Is Coed, yn y 12fed ganrif[[cite:cb17-coxe-usk,cb17-lloyd-usk]]",
        "|| Daliwyd gan arglwyddi Cymreig | Morgan ab Owain wedi 1136; Hywel ab Iorwerth hyd 1174[[cite:cb17-lloyd-usk]]",
        "|| Brwydr | Pwll Melyn, wrth y castell, 5 Mai 1405[[cite:bt-pwll-usk,bt-wylie2-usk]]",
        "|| Neuadd fawr | 48 troedfedd wrth 24, fel y’i mesurwyd gan Coxe[[cite:cb17-coxe-usk]]",
        "## Burrium a Bryn Buga",
        "Roedd y bryn yn lle cadarn ymhell cyn y castell. Yn oes y Rhufeiniaid roedd caer ym Mrynbuga, Burrium yr hen lyfr ffyrdd Rhufeinig. Dywed J. E. Lloyd i deils a chrochenwaith Rhufeinig gael eu canfod ger carchar y sir, gyda darnau o arysgrifau’n sôn am waith yr Ail Leng, y safai ei chaer fawr ychydig filltiroedd i lawr yr afon yng Nghaerllion. Rhedai ffyrdd allan o Gaerllion tua’r dwyrain i Gaer-went, tua’r gorllewin i gaerau Morgannwg, a thua’r gogledd i Burrium.[[cite:cb17-lloyd-burrium]]",
        "Credai Coxe fod y lle’n gadarnle i’r Brythoniaid cyn i’r Rhufeiniaid ddod, a sylwodd fod rhai awduron yn cysylltu’r enw Rhufeinig Burrium ag enw Cymraeg y dref, Bryn Buga.[[cite:cb17-coxe-usk]] Beth bynnag yw’r gwir am hynny, mae’r enw Brynbuga wedi para, ac mae’r bryn y saif y castell arno’n dal i edrych i lawr ar gyfarfod y ffyrdd a’r afon a ddenodd y llengoedd yma.",
        "-> place-caerleon.html | Caerllion, caer yr Ail Leng",
        "## Teulu Clare yn Dod i Went Is Coed",
        "Cyrhaeddodd y Normaniaid Wysg isaf yn nheyrnasiad Harri I. Rywbryd cyn 1119 rhoddodd y brenin Went Is Coed i Walter fitz Richard, brawd Gilbert fitz Richard, enillydd Ceredigion, a gosod felly deulu Clare rhwng Wysg a Gwy.[[cite:cb17-lloyd-usk]] Ni allai Coxe ganfod cofnod o bwy a sefydlodd Gastell Brynbuga, ond credai iddo ddod i lawr i ieirll Caerloyw oddi wrth y teulu Clare a enillodd y wlad hon gyntaf, a bod yr adeilad ei hun yn amlwg o’r oes Normanaidd.[[cite:cb17-coxe-usk]] Cyfrifodd G. T. Clark, a astudiodd gestyll y Mers i gyd, Frynbuga gyda Chasnewydd a’r Fenni ymhlith y cestyll a osodwyd ar hyd yr afon, ac ysgrifennodd fod rhannau ohono’n hen.[[cite:cb17-clark-usk]]",
        "## Morgan ab Owain yn Cipio’r Castell",
        "Ni adawodd y Cymry lonydd i’r castell newydd. Ym mlynyddoedd y gwrthryfel wedi 1136, wrth i lanw’r codiad Cymreig gryfhau, y gŵr blaenaf yn nyffryn Wysg isaf oedd Morgan ab Owain. Ysgrifenna Lloyd ei fod yn eofn a beiddgar: cipiodd gastell Brynbuga, ac yn nryswch yr oes gwnaeth ei hun yn arglwydd Caerllion. Ysgrifennodd y croniclydd Normanaidd Orderic Vitalis yn syml mai ‘Morgan y Cymro a ddaliai Frynbuga’.[[cite:cb17-lloyd-usk]]",
        "Nododd Clark fod Caerllion, rhwng Casnewydd a Brynbuga, yn etifeddiaeth teulu Cymreig ac iddi aros yn eu dwylo am amser hir.[[cite:cb17-clark-usk]] Bu Morgan, ac ar ei ôl ei frawd Iorwerth ab Owain, yn arglwyddi Caerllion, ac am gyfnod roedd Brynbuga’n gastell Cymreig eto.[[cite:cb17-lloyd-usk,cs-lloyd-1173]]",
        "## Hywel ab Iorwerth a’r Gweledydd",
        "Genhedlaeth yn ddiweddarach roedd y castell yn nwylo nai Morgan, Hywel ab Iorwerth. Yn 1173, pan dorrodd gwrthryfel mawr allan yn erbyn Harri II, adenillodd Iorwerth, tad Hywel, orthwr Caerllion, ac arweiniodd Hywel gyrch mawr drwy Went Is Coed hyd at furiau Cas-gwent ei hun.[[cite:cb17-lloyd-usk,cs-lloyd-1173]]",
        "Mae Gerallt Gymro’n adrodd hanes rhyfedd o’r dyddiau hyn. Ger Caerllion trigai Cymro o’r enw Meilyr, y dywedid ei fod yn gwybod pethau cudd a phethau i ddod. Pan wnaeth Harri II heddwch yn ei deyrnas, ofnai Hywel ddicter y brenin am y rhyfel a wnaethai. Dywedodd Meilyr wrtho am beidio ag ofni, gan y byddai’n rhaid i’r brenin frysio dros y môr, am fod brenin Ffrainc yn gwarchae ar un o’i ddinasoedd. Dridiau’n ddiweddarach daeth y newydd fod Rouen dan warchae.[[cite:cb17-gerald-usk]]",
        "Rhybuddiodd Meilyr Hywel hefyd, ymhell cyn iddo ddigwydd, y byddai ei gastell ym Mrynbuga’n cael ei fradychu. Yn 1174, medd Lloyd, bradychwyd castell Brynbuga, a ddaliai Hywel, i ddwylo gwŷr Iarll Richard, fel y cofnoda Rhôl y Pib y brenin hefyd.[[cite:cb17-lloyd-usk]] Ychwanega Gerallt fod Meilyr wedi rhagweld y câi ef ei hun ei glwyfo ond nid ei ladd, ac y dihangai’n fyw o’r dref. Yn hyn yn unig y bu’n anghywir: clwyfwyd ef ym Mrynbuga a bu farw o’r clwyf yn fuan wedyn.[[cite:cb17-gerald-usk]]",
        "## Yr Archesgob ym Mrynbuga",
        "Bedair blynedd ar ddeg yn ddiweddarach gwelodd y castell gynulliad tynerach. Yng ngwanwyn 1188 daeth yr Archesgob Baldwin drwy Went i bregethu’r Groesgad, a Gerallt Gymro wrth ei ochr. ‘Yng nghastell Brynbuga,’ ysgrifennodd Gerallt, ‘cymerodd tyrfa o bobl, wedi’u cymell gan bregeth yr archesgob a chan anogaeth y da a’r teilwng William esgob Llandaf … y groes; Alexander archddiacon Bangor yn cyfieithu i’r Cymry.’[[cite:cb17-gerald-usk,me-gerald-itin]] Felly cariwyd y pregethu ym Mrynbuga at y bobl yn Gymraeg.",
        "O Frynbuga aeth y teithwyr ymlaen i Gaerllion a Chasnewydd, gan groesi afon Wysg dair gwaith ar y ffordd.[[cite:cb17-gerald-usk]] Ysgrifennodd Gerallt hefyd am wŷr Gwent eu bod yn fwy medrus â’r bwa na rhai unrhyw ran arall o Gymru, ac nad o gorn, ifori nac ywen y gwnaed eu bwâu hir ond o lwyfen wyllt.[[cite:me-gerald-itin]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Brenin wrth y Porth",
        "Yn y drydedd ganrif ar ddeg aeth Brynbuga i’r ieirll Marshal, ac yn 1233 safai ynghanol rhyfel. Roedd yr Iarll Richard Marshal wedi ffraeo â’r ffefrynnau estron a reolai Harri III, ac ym mis Awst daeth y brenin tua’r gorllewin i’w ddarostwng. Ar 6 Medi gosododd Harri warchae ar gastell Brynbuga.[[cite:cb17-lloyd-usk]]",
        "Daliodd y castell. Ysgrifenna Lloyd i fethiant y brenin i’w gipio ei roi am gyfnod mewn meddwl doethach, a chynigiodd ollwng ei holl gweryl â’r iarll pe bai Richard ond yn trosglwyddo’r castell er mwyn ffurf. Cytunodd Richard, a rhoddodd y brenin ei wŷr ei hun i mewn.[[cite:cb17-lloyd-usk]] Ond ni roddwyd y castell yn ôl fel yr addawyd, a’r hydref hwnnw, wedi blino disgwyl, adfeddiannodd yr Iarll Richard ef o law’r garsiwn brenhinol trwy rym.[[cite:cb17-lloyd-usk]]",
        "Daeth y trawiad hwnnw â Llywelyn ab Iorwerth i’r rhyfel o blaid yr iarll. Drwy’r gaeaf ymladdodd y Cymry a gwŷr y Marshal gyda’i gilydd ar hyd y Mers, yn bennaf yn nyffrynnoedd Wysg a Gwy. Enillodd yr iarll y Fenni, Casnewydd a Threfynwy i’w hychwanegu at ei gestyll ei hun ym Mrynbuga, Caerllion a Chas-gwent, a gyrrodd y brenin ei hun allan o’i wersyll yn y Grysmwnt mewn ymosodiad ar doriad gwawr ym mis Tachwedd.[[cite:cb17-lloyd-usk]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, tywysog Gwynedd",
        "-> place-grosmont-castle.html | Castell y Grysmwnt, lle cafodd y brenin ei synnu",
        "## Teulu Clare yn Dychwelyd",
        "Daliai’r Iarll Gilbert Marshal Frynbuga ymhlith ei gestyll pan fu farw yn 1241, a phan rannwyd etifeddiaeth fawr y Marshaliaid ychydig flynyddoedd yn ddiweddarach, cymerodd yr Iarll Richard de Clare o Gaerloyw Gaerllion a Brynbuga.[[cite:cb17-lloyd-usk]] Cafodd Coxe, pan fu farw Richard yn 1262, i’w weddw Maud ddal castell a maenor Brynbuga yn rhan o’i gwaddol.[[cite:cb17-coxe-usk]]",
        "Daliwyd y castell eto yn Rhyfel y Barwniaid. Yn 1265 gorymdeithiodd Simon de Montfort, bellach mewn cynghrair â Llywelyn ap Gruffudd, Tywysog Cymru, tua’r de gan obeithio croesi Hafren. Ysgrifenna Lloyd iddo gipio Trefynwy, Brynbuga a Chasnewydd, i gyd yn gestyll Caerloyw ar y pryd, heb fawr o drafferth, a gollwng Llywelyn yn rhydd ar wastadeddau Gwent.[[cite:cb17-lloyd-usk]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "Syrthiodd yr iarll olaf o deulu Clare, Gilbert, ym Mannockburn yn 1314. Daeth ei chwaer Elizabeth â Brynbuga at ei gŵr John de Burgh, ac Elizabeth de Burgh, arglwyddes Brynbuga, a roddodd ei siarter gyntaf i’r dref.[[cite:cb17-coxe-usk]]",
        "## Y Mortimeriaid ac Adda o Frynbuga",
        "Trwy wyres Elizabeth, a briododd â Lionel, dug Clarence, mab Edward III, aeth y castell i’w merch Philippa a’i gŵr Edmund Mortimer, iarll y Mers.[[cite:cb17-coxe-usk]] Gwnaeth y Mortimeriaid Frynbuga’n un o’u cartrefi. Ganed eu mab Roger ym Mrynbuga yn 1374. Priores Brynbuga oedd ei fam fedydd, ac yn senedd 1386 cyhoeddwyd ef yn etifedd y goron.[[cite:cb17-coxe-usk]] Yn 1398 cadarnhaodd Roger siarter y dref trwy weithred a ddyddiwyd yn ‘ei gastell ym Mrynbuga’.[[cite:cb17-coxe-usk]]",
        "Roedd y Mortimeriaid hefyd yn noddwyr i un o awduron mawr Cymru’r Oesoedd Canol. O’r dref y daeth Adda o Frynbuga, a thalodd Edmund Mortimer, arglwydd Brynbuga, iddo astudio’r gyfraith yn Rhydychen, lle daeth yn ddoethur yn y gyfraith a dysgu yn y brifysgol.[[cite:pg-adam-dwb,t3c-adam-usk]] Mae cronicl Lladin Adda yn un o’r ffynonellau cyfoethocaf ar gyfer gwrthryfel Owain Glyndŵr, ac nid anghofiodd ei gartref byth: yn ei ewyllys gadawodd i ‘fy eglwys enedigol, sef Brynbuga’ ei lyfrau gwasanaeth, gyda gwisgoedd a chlogynnau wedi’u brodio â’i arfau.[[cite:pg-adam-dwb,t3c-adam-usk]]",
        "-> person-adam-of-usk.html | Adda o Frynbuga, croniclydd",
        "## Glyndŵr yn Dod i Frynbuga",
        "Yn y gwrthryfel mawr syrthiodd cestyll y de y naill ar ôl y llall. Wedi cwymp Caerdydd, yn hwyr yn 1403, ysgrifennodd yr hanesydd J. H. Wylie, dilynodd Caerffili, Brynbuga, Caerllion a Chasnewydd yr un dynged, a chyfrifid bod deng mil ar hugain o wŷr at alwad Owain.[[cite:cf-wylie-1404]] Ymhell i ffwrdd yn Rhufain, clywodd Adda o Frynbuga fod llu Owain wedi dymchwel cestyll yng Nghymru a’r Mers, Brynbuga, Caerllion a Chasnewydd yn eu plith.[[cite:t3c-adam-usk]]",
        "Dioddefodd y dref hefyd. Cafodd Coxe fod hen siarter Brynbuga wedi’i dinistrio pan losgodd gwŷr Owain y dref, ac iddi gael ei chadarnhau eto gan Edmund Mortimer, iarll y Mers, yn nhrydedd flwyddyn Harri V.[[cite:cb17-coxe-usk]] Yn ei ddydd ef roedd pobl Brynbuga’n dal i ddangos hen dai o gerrig nadd yn adfeilion a dweud mai Glyndŵr a’u difrododd.[[cite:cb17-coxe-usk]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Brwydr Pwll Melyn",
        "Erbyn gwanwyn 1405 roedd gwŷr y brenin yn dal Brynbuga eto, a rhoddwyd y castell mewn rhyw gyflwr i’w amddiffyn. Y tu mewn roedd yr Arglwydd Grey o Codnor, Syr John Greyndour a llawer o filwyr y brenin.[[cite:bt-pwll-usk]] Y gwanwyn hwnnw trawodd y Cymry ar hyd ffin Gwent. Ym mis Mawrth daeth llu mawr o Forgannwg yn erbyn y Grysmwnt.[[cite:bt-wylie2-usk]] Yna arweiniodd mab hynaf Owain, Gruffudd ab Owain, fyddin gref yn erbyn castell Brynbuga ei hun.[[cite:bt-pwll-usk]]",
        "Daeth y garsiwn allan i’w cyfarfod. Ysgrifennodd Wylie i’r Cymry ymladd yn ddewr a defnyddio’u picellau a’u bwâu yn fedrus, ond ymlidiodd y Saeson hwy dros afon Wysg ac i fryniau Gwent Uwch Coed, gan eu gyrru drwy goed y mynaich, Monkswood, filltir a hanner o Frynbuga, lle daliwyd Gruffudd.[[cite:bt-wylie2-usk,bt-pwll-usk]] Syrthiodd Tudur, brawd Owain, yn y frwydr, ac roedd mor debyg i Owain nes i’r Saeson gredu ar y dechrau eu bod wedi lladd y tywysog ei hun.[[cite:bt-wylie2-usk]]",
        "Roedd y gost yn drom iawn. Ysgrifennodd Adda o Frynbuga i dri chant o garcharorion gael eu dienyddio o flaen y castell, ac aed â Gruffudd ab Owain i Lundain, lle bu farw’n garcharor yn y Tŵr.[[cite:bt-pwll-usk]] Eto roedd y gwrthryfel ymhell o fod ar ben. O fewn misoedd hwyliodd byddin Ffrengig am Gymru, a dechrau Awst glaniodd yn Aberdaugleddau, lle, yng ngeiriau Wylie, y cyfarfu Owain â hi gyda llu mawr ynghanol llawenydd mawr.[[cite:bt-wylie2-usk]]",
        "-> battle-pwll-melyn.html | Brwydr Pwll Melyn, 1405",
        "## Tŷ Iorc",
        "Bu farw’r iarll Mortimer olaf yn 1425, ac aeth ei diroedd i’w nai Rhisiart, dug Iorc.[[cite:cb17-coxe-usk]] Ysgrifennodd Coxe fod castell Brynbuga yn hoff gartref i’r ‘disgynnydd hwn a thad brenhinoedd’. Ysgrifennodd y bardd Thomas Churchyard, wrth ddisgrifio cestyll Cymru, am Frynbuga fel ‘a seate where kings and princes have been borne’, ac ychwanegodd y dywedid i’r Brenin Edward IV a’r Brenin Rhisiart III gael eu geni yno.[[cite:cb17-coxe-usk]]",
        "Pan syrthiodd Rhisiart III, daeth y castell i Harri VII trwy ei briodas â merch Edward IV. Yn ddiweddarach roedd yn eiddo i William Herbert, iarll cyntaf Penfro o’r ail greadigaeth, a daliai ei deulu ystadau mawr ar draws Gwent a Morgannwg. Dywedwyd wrth Coxe y gallai’r perchennog olaf o deulu Herbert, Philip, iarll Penfro, farchogaeth bron yr holl ffordd o gyffiniau Trefynwy i’r tu hwnt i’r Bont-faen, bron i drigain milltir, ar ei dir ei hun.[[cite:cb17-coxe-usk]] Daeth merch Philip ag ef i Thomas, yr Is-iarll Windsor, a gwerthodd eu hŵyr ef i Valentine Morris o Piercefield; oddi wrtho ef aeth i’r Arglwydd Clive ac yna, yn nydd Coxe, i Ddug Beaufort.[[cite:cb17-coxe-usk]]",
        "## Yr Adfail a Welodd Coxe",
        "Pan wnaeth Coxe ei daith, a ddechreuwyd yng nghwmni’r arlunydd Syr Richard Colt Hoare, ddiwedd y ddeunawfed ganrif, safai’r adfeilion ar eu bryn serth i’r dwyrain o’r afon, gan ddilyn tro’r bryn. Roeddent yn cynnwys cragen allanol fawr o amgylch cwrt, ac allfuriau i’r gorllewin o ddau fur syth yn cwrdd wrth dŵr crwn.[[cite:cb17-coxe-usk]] Ar ben y mur deheuol safai porth mawreddog â rhych ar gyfer porthcwlis, y brif fynedfa, a’i ran uchaf wedi’i gwneud yn ffermdy.[[cite:cb17-coxe-usk]]",
        "Cryfhawyd y muriau â thyrau crwn a sgwâr, â saethdyllau hir, cul i’r amddiffynwyr. Y tu mewn roedd ystafelloedd â simneiau a neuadd farwnol 48 troedfedd wrth 24, ac roedd yno orthwr sgwâr.[[cite:cb17-coxe-usk]] O’r teras y tu allan i’r castell, dan y tŵr eiddew sy’n crogi dros ymyl y llethr, edrychodd Coxe i lawr ar y dref wedi’i thaenu ar y tir gwastad islaw, eglwys wen Llanbadog dros yr afon, ac afon Wysg yn disgleirio wrth fynd heibio’r bont.[[cite:cb17-coxe-usk]]",
        "## Beddargraff Adda",
        "I lawr yn y dref, mae gan eglwys priordy Brynbuga drysor ei hun. Bu farw Adda o Frynbuga yn gynnar yn 1430 a’i gladdu yn yr eglwys, ac mae ei feddargraff, a ysgrifennwyd yn Gymraeg ar fesur caeth y cywydd, i’w weld yno o hyd.[[cite:pg-adam-dwb]] Am flynyddoedd bu ysgolheigion yn crafu pen dros bres hir, cul yn yr eglwys, a chymerodd rhai ef yn gymysgedd o Ladin a Chymraeg. Adroddodd Coxe fod y beirniaid gorau ar yr iaith yn sicr ei fod yn Gymraeg i gyd, wedi’i ysgrifennu yn nhafodiaith Gwent yr Oesoedd Canol.[[cite:cb17-coxe-usk]]",
        "Felly daw hanes Castell Brynbuga i ben, yn addas, gyda Chymro o’r dref. Daeth arglwyddi Brynbuga a mynd, teulu Clare, y Marshaliaid, y Mortimeriaid a thŷ Iorc, ond daeth y cyfreithiwr a’r croniclydd a anfonwyd ganddynt i Rydychen adref i orwedd yn ei eglwys ei hun, dan bennill yn ei iaith ei hun.",
        "## Rhagor i’w Ddarllen",
        "-> town-usk.html | Tref Brynbuga",
        "-> place-rhaglan.html | Castell Rhaglan, ychydig filltiroedd i’r gogledd",
    ])


LONG["tomenymur"] = dict(
    en=[
        "High on the moorland above Trawsfynydd lie the banks of Tomen y Mur, one of the most impressive Roman sites in Britain. A Roman fort stood here, with its roads, its bath-house and its own small arena, and inside its ramparts rises the steep castle mound that gives the place its name. To the Cymry of the Middle Ages it was Mur y Castell, and in the Fourth Branch of the Mabinogi it is the court where Lleu Llaw Gyffes and Blodeuwedd made their home.[[cite:g79-heneb-tomen,g44-guest-math]] Twice in twenty years the armies of English kings gathered at these banks, and twice Gwynedd came through with its lands whole.[[cite:aib-ll2-1095,aib-ll2-1114]]",
        "|| Fort built | AD 77 or 78, under Agricola[[cite:g79-heneb-tomen]]",
        "|| Rebuilt in stone | About AD 120, under Hadrian[[cite:g73-rb-tomenymur]]",
        "|| Left | About AD 140[[cite:g73-rb-tomenymur]]",
        "|| Castle mound | Raised inside the fort in the Middle Ages; William Rufus was here in 1095[[cite:g79-heneb-tomen,aib-ll1-tomen]]",
        "|| Roads | Four Roman roads meet here[[cite:g79-heneb-tomen]]",
        "## The Mound Within the Wall",
        "The name means the mound of the wall. It comes from the castle mound that stands inside the Roman banks, raised so that the old walls of the smaller stone fort made a ready bailey around it.[[cite:g79-heneb-tomen,g73-rb-tomenymur]] When Thomas Pennant came here on his tours, he found ‘a very fine Roman camp, most judiciously placed’, looking out over a wide stretch of country and commanding the passes to the smaller posts of the mountains. ‘Near one end is a great mount of earth, broken and hollow in the middle, from the removal of the stones which composed the fort; round its base is a deep ditch. This camp is called Tommen y Mur, or the mount within the wall.’[[cite:cb17-pennant-tomen]]",
        "So the place holds two stories in one. The banks are the work of Roman soldiers in the first and second centuries AD; the mound is the work of a later age, when the old fort became a stronghold of the lords of Ardudwy and a mustering place for kings.[[cite:aib-ll1-tomen,aib-ll1-mur]]",
        "## In the Land of the Ordovices",
        "The fort was built in the land of the Ordovices, whose name comes from a root meaning ‘hammer’: they were the ‘hammer-men’. Caratacus spent some three years among the Silures and the Ordovices, leading the fight against Rome.[[cite:g31-lloyd-tribes,g43-lloyd-caratacus]] When Agricola came as governor, the Ordovices had just destroyed nearly a whole squadron of Roman cavalry, and Tomen y Mur was probably built in AD 77 or 78, in the campaign that followed.[[cite:ro-agricola,g01-heneb-tomen]] The name of that proud people lives on in a strange place: in 1879 the geologist Charles Lapworth named the Ordovician period of the earth’s history after them.[[cite:g31-ucmp-ordovician]]",
        "## Agricola’s Fort",
        "The first fort, of about AD 78, had walls of earth and timber, and it looks out over the waters of Llyn Trawsfynydd below.[[cite:g73-rb-tomenymur]] Its earth banks enclosed about 1.7 hectares, a little over four acres.[[cite:g79-heneb-tomen]]",
        "Lloyd describes the later stone fort as a post of observation, set on the south-western slope of a hill with a wide view over all the country around. It was very carefully built, of hard stone brought from elsewhere because the local rock would not serve, laid in close-fitting courses without any mortar.[[cite:aib-ll1-tomen]] About AD 120, under the emperor Hadrian, the fort was made smaller and rebuilt with a stone wall, and about AD 140 it was given up for good and never held again.[[cite:g73-rb-tomenymur,g79-heneb-tomen]]",
        "## Built by the Centuries",
        "The soldiers who built the stone wall left their names on it. Each centurial stone recorded the work of one century, a company of soldiers, on its length of wall. Ten of these stones were found at Tomen y Mur in the nineteenth century, and some are now in the National Museum.[[cite:g79-heneb-tomen]] Two of them name centurions, Julius Mansuetus and Perpetuus, whose men had charge of sections of the building work.[[cite:aib-ll1-tomen]] Pennant’s editor noted another stone from the ruins, which recorded that thirty-nine feet of the wall had been built by the century of Ardesus.[[cite:cb17-pennant-tomen]]",
        "The stones of the fort travelled. Six stones with Latin inscriptions, among them centurial stones, are built into the walls of Harlech Castle, and they are said to have come from Tomen y Mur.[[cite:g73-rb-tomenymur]] Near the old north-east gate of the fort, the rampart is now faced by a modern wall built of well-cut Roman stone.[[cite:g79-heneb-tomen]] Part of the eastern gateway still stood whole when Lloyd wrote, a witness to the care with which the work had been done.[[cite:aib-ll1-tomen]]",
        "-> place-harlech.html | Harlech Castle, where stones from the fort were built in",
        "## Roads Over the Mountains",
        "Four Roman roads met at the fort.[[cite:g79-heneb-tomen]] One ran over the hills to Caer Gai by Llyn Tegid, and beyond the bath-house the abutment of the Roman bridge can still be seen.[[cite:g79-heneb-tomen,g25-lloyd1-tomen]] Both the northern and the southern roads are known by the old name of Sarn Helen, Helen’s Causeway.[[cite:aib-ll1-tomen]]",
        "The northern road, coming no doubt from Conovium in the Conwy valley, is a well-marked track over the hills between Dolwyddelan and Ffestiniog. It passes through Bwlch Carreg y Frân and gives its name to the ford of Rhyd yr Halen. The southern road runs due south and can be seen at Pen y Stryd, Street End, and for many miles along the ridge between the valleys of the Eden and the Cain.[[cite:aib-ll1-tomen]] Pennant traced the same road running into the camp at one end and on past Rhyd yr Halen in the parish of Ffestiniog.[[cite:cb17-pennant-tomen]]",
        "Sarn Helen as a whole is a route of some 146 miles through west Wales, from the Roman fort at Caerhun by Dolwyddelan and Ffestiniog to Trawsfynydd, and on by Dolgellau, Machynlleth and Lampeter to Carmarthen. The road takes its name from Elen, the bride of Macsen Wledig, who in the Dream of Macsen had high roads made between her strongholds.[[cite:g43-ldwa-sarnhelen,g62-wcd-elen]]",
        "-> place-caer-gai.html | Caer Gai, the fort by Llyn Tegid at the end of the road",
        "## An Arena on the Moor",
        "Around the fort the earthworks still show a whole small world. There is a parade ground about 120 metres square, a bath-house, a mansio or guest house for travellers on the road, water channels, roads, burial mounds and the abutment of a bridge.[[cite:g79-heneb-tomen]] To the north-east lies a small amphitheatre, some 25 metres across, perhaps an arena for weapons training, which is unique in Britain. Practice camps for the soldiers lie to the north-west.[[cite:g79-heneb-tomen,g73-rb-tomenymur]]",
        "## A Name Lost",
        "Nothing shows which body of troops was stationed here, and the fort’s Roman name is lost.[[cite:aib-ll1-tomen,g73-rb-tomenymur]] Some once looked for it in the name Heriri Mons. Lloyd showed that this form came from a forged work, the so-called Richard of Cirencester, whose author took it straight out of the Historia Brittonum, where it is a name for the mountains of Eryri. What the Romans called the place, he thought, it is useless to guess.[[cite:aib-ll1-tomen]] Whatever the soldiers called it, the people of Ardudwy gave it a name of their own.",
        "## Mur y Castell, the Court of Ardudwy",
        "The name Mur y Castell is the Cymry’s own. Lloyd counts it among the names of Roman sites, with Caerhun, Caerleon and Holyhead, that are recent, or at any rate did not come from Roman lips.[[cite:aib-ll1-mur]] In the Middle Ages the fort was known by this name, the wall of the castle.[[cite:g79-heneb-tomen]]",
        "Ardudwy was one half of the old cantref of Dunoding, the land that tradition gave to Dunod, son of Cunedda. The narrator of the Fourth Branch called Dunoding the best of all cantrefs for a young man to rule, which Lloyd took to mean that its rough and craggy country tried and trained the powers of a young lord. The great sands of the Traeth Mawr cut it in two, into Eifionydd in the north and Ardudwy in the south.[[cite:aib-ll1-mur]] Ardudwy ran from the Ffestiniog valley to the Mawddach estuary. It was mostly moor and mountain, with a fertile strip along the coast called Dyffryn Ardudwy. Among its famous places, Lloyd notes, were Harlech, where Brân watched from the castle rock as the ships of the king of Ireland came in, and Mur y Castell, where Lleu held his court: two of the great scenes of the Mabinogi within a day’s walk of each other.[[cite:aib-ll1-mur]]",
        "## Lleu and Blodeuwedd",
        "In Math fab Mathonwy, the Fourth Branch of the Mabinogi, Lleu Llaw Gyffes is given the land of Ardudwy, and he and Blodeuwedd live at his court at Mur y Castell.[[cite:g44-guest-math,g79-heneb-tomen]] It does not stay a quiet court. One day, while Lleu was away, a hunter came over the hills. ‘Gronw Pebyr pursued the stag,’ the text says, ‘and by the river Cynvael he overtook the stag and killed it’, and at nightfall he ‘came to the gate of the Court’ where Blodeuwedd was.[[cite:g4c-tm-math]]",
        "The river Cynfal runs down from the moors a few miles from the fort, and so the Fourth Branch sets its most famous scenes in the country around Tomen y Mur. Blodeuwedd and Gronw made their plan, and she bade him lie in wait ‘on the hill which is now called Bryn Kyvergyr, on the bank of the river Cynvael’.[[cite:g4c-tm-math]]",
        "When Lleu had been brought back to health by Gwydion, the end came swiftly. Blodeuwedd fled to the mountain with her maidens, and on the way they fell unawares into a lake, all but Blodeuwedd herself. Gwydion turned her into a bird of the night: ‘Now Blodeuwedd is an owl in the language of this present time.’[[cite:g4c-tm-math]] Gronw asked to hold a great stone between himself and Lleu’s spear, and the spear went through the stone and through him. The stone stayed on the bank of the Cynfal with the hole in it, the Fourth Branch says, ‘and therefore is it even now called Llech Gronw’.[[cite:g4c-tm-math]] So the land below Tomen y Mur carries the names of the Fourth Branch still.",
        "-> legend-blodeuwedd.html | Blodeuwedd",
        "-> person-gwydion.html | Gwydion",
        "## The Castle Mound",
        "The tomen itself, the mound in one corner of the walls, was no part of the Roman work. Lloyd thought it was added in the Middle Ages, when the place was a home of the lords of Ardudwy.[[cite:aib-ll1-tomen]] It was raised on the line of the old fort so that the walls of the smaller stone fort made a ready bailey, and it is the mound, not the fort, that gives Tomen y Mur its name.[[cite:g79-heneb-tomen,g01-heneb-tomen]]",
        "## William Rufus at Mur y Castell",
        "The banks on the moor saw an English king and his army in 1095. That year the Cymry had risen and taken the border castle of Montgomery, and William Rufus resolved to throw the whole power of the crown into the struggle. His army entered North Wales in October in great strength, in several columns moving by different roads towards Eryri, with woodcutters going ahead to clear the thickets that gave cover to the Welsh.[[cite:aib-ll2-1095]]",
        "About 1 November the whole force came together at Mur y Castell in northern Ardudwy. There it was realised that the campaign, far from being over before winter, was only beginning. The Cymry had left their homesteads before the advance, taking their cattle and goods to safer places in Anglesey and Eryri, and now they harried the invaders with one ambush after another.[[cite:aib-ll2-1095]] Rufus was content with the show of strength he had made and went back to Chester, without having checked the storm that was raging in the country. All through 1096 the rising ran high.[[cite:aib-ll2-1095]]",
        "## Henry I and the Three Armies",
        "Nineteen years later another king came the same way. Gruffudd ap Cynan had made himself master of all the land west of the Conwy, and by 1114 his power had grown so great that Henry I thought it wise to lead an army against him. The king’s army came in three columns. From the south came the Normans of Deheubarth with a force from Devon and Cornwall, and at Mur y Castell, near Trawsfynydd, they joined the king himself, who had come west by the old Roman road across the Berwyn. The third column, led by King Alexander I of Scotland and Earl Richard of Chester, took the coast road from Chester towards the mouth of the Conwy.[[cite:aib-ll2-1114]]",
        "There was no fighting. The campaign turned into talks, and Gruffudd did homage and paid a heavy fine, but, in Lloyd’s words, he lost no territory or prestige.[[cite:aib-ll2-1114]] Twice in twenty years the armies of English kings had mustered at the old Roman banks, and twice Gwynedd came through with its lands whole.",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, king of Gwynedd",
        "## The Shepherd Poet of Trawsfynydd",
        "The moorland parish below the fort has a later hero too. Ellis Humphrey Evans, Hedd Wyn, was born on 13 January 1887, the eldest of the eleven children of Evan and Mary Evans, and that spring the family moved to the farm of Yr Ysgwrn. He was a shepherd and a poet. In the First World War he volunteered so that his younger brother Robert could stay at home, and from France he sent his awdl to the National Eisteddfod under the name Fleur de Lys. He was fatally wounded in the first hours of battle, and he lies at Artillery Wood cemetery in Belgium.[[cite:g4c-tm-ysgwrn]]",
        "On 6 September 1917, at the Eisteddfod in Birkenhead, the winner of the chair was called, and nobody stood. The Archdruid announced that the poet had given his life: ‘Yr ŵyl yn ei dagrau a’r Bardd yn ei fedd’, the festival in tears and the poet in his grave. The chair was draped in black and carried home to Yr Ysgwrn.[[cite:g4c-tm-bbc]] So Tomen y Mur looks out over a parish that keeps two of the great stories of Wales: Lleu and Blodeuwedd at Mur y Castell, and the shepherd poet and his Black Chair.",
        "-> person-hedd-wyn.html | Hedd Wyn, the shepherd poet",
        "## Visiting",
        "A one-mile waymarked walk round the fort starts from a small car park on a lane off the A487.[[cite:pl-cf-tomenymur]] The fort looks out over the waters of Llyn Trawsfynydd below, and, as Pennant saw, it commands ‘a number of passes’ through the mountains.[[cite:g73-rb-tomenymur,cb17-pennant-tomen]]",
        "## More to Read",
        "-> place-dolwyddelan.html | Dolwyddelan Castle, on the line of Sarn Helen",
    ],
    cy=[
        "Yn uchel ar y rhostir uwchben Trawsfynydd mae cloddiau Tomen y Mur, un o’r safleoedd Rhufeinig mwyaf trawiadol ym Mhrydain. Safai caer Rufeinig yma, gyda’i ffyrdd, ei baddondy a’i harena fach ei hun, ac o fewn ei rhagfuriau mae’r domen gastell serth sy’n rhoi ei enw i’r lle. I Gymry’r Oesoedd Canol Mur y Castell ydoedd, ac ym Mhedwaredd Gainc y Mabinogi dyma’r llys lle gwnaeth Lleu Llaw Gyffes a Blodeuwedd eu cartref.[[cite:g79-heneb-tomen,g44-guest-math]] Ddwywaith mewn ugain mlynedd ymgasglodd byddinoedd brenhinoedd Lloegr wrth y cloddiau hyn, a dwywaith daeth Gwynedd drwyddi a’i thiroedd yn gyfan.[[cite:aib-ll2-1095,aib-ll2-1114]]",
        "|| Codi’r gaer | 77 neu 78 OC, dan Agricola[[cite:g79-heneb-tomen]]",
        "|| Ailgodi mewn carreg | Tua 120 OC, dan Hadrian[[cite:g73-rb-tomenymur]]",
        "|| Gadawyd | Tua 140 OC[[cite:g73-rb-tomenymur]]",
        "|| Tomen y castell | Codwyd o fewn y gaer yn yr Oesoedd Canol; bu Gwilym Goch yma yn 1095[[cite:g79-heneb-tomen,aib-ll1-tomen]]",
        "|| Ffyrdd | Pedair ffordd Rufeinig yn cyfarfod yma[[cite:g79-heneb-tomen]]",
        "## Y Domen o fewn y Mur",
        "Ystyr yr enw yw tomen y mur. Daw o’r domen castell sy’n sefyll o fewn y cloddiau Rhufeinig, a godwyd fel bod hen furiau’r gaer gerrig lai yn ffurfio beili parod o’i chwmpas.[[cite:g79-heneb-tomen,g73-rb-tomenymur]] Pan ddaeth Thomas Pennant yma ar ei deithiau, cafodd ‘wersyll Rhufeinig gwych iawn, wedi’i osod yn ddoeth dros ben’, yn edrych dros ddarn eang o wlad ac yn rheoli’r bylchau at fân orsafoedd y mynyddoedd. ‘Ger un pen mae twmpath mawr o bridd, wedi’i dorri ac yn wag yn ei ganol, o symud y cerrig a ffurfiai’r gaer; o amgylch ei droed mae ffos ddofn. Gelwir y gwersyll hwn Tommen y Mur, sef y twmpath o fewn y mur.’[[cite:cb17-pennant-tomen]]",
        "Felly mae’r lle’n dal dau hanes mewn un. Gwaith milwyr Rhufeinig yn y ganrif gyntaf a’r ail ganrif OC yw’r cloddiau; gwaith oes ddiweddarach yw’r domen, pan aeth yr hen gaer yn gadarnle i arglwyddi Ardudwy ac yn fan ymgynnull i frenhinoedd.[[cite:aib-ll1-tomen,aib-ll1-mur]]",
        "## Yng Ngwlad yr Ordoficiaid",
        "Codwyd y gaer yng ngwlad yr Ordoficiaid, y daw eu henw o wreiddyn sy’n golygu ‘morthwyl’: hwy oedd ‘gwŷr y morthwyl’. Treuliodd Caradog ryw dair blynedd ymhlith y Silwriaid a’r Ordoficiaid, yn arwain yr ymladd yn erbyn Rhufain.[[cite:g31-lloyd-tribes,g43-lloyd-caratacus]] Pan ddaeth Agricola yn llywodraethwr, roedd yr Ordoficiaid newydd ddinistrio bron sgwadron cyfan o wŷr meirch Rhufeinig, ac yn yr ymgyrch a ddilynodd y codwyd Tomen y Mur, yn 77 neu 78 OC yn ôl pob tebyg.[[cite:ro-agricola,g01-heneb-tomen]] Mae enw’r bobl falch honno’n byw mewn lle rhyfedd: yn 1879 enwodd y daearegwr Charles Lapworth y cyfnod Ordofigaidd yn hanes y ddaear ar eu hôl.[[cite:g31-ucmp-ordovician]]",
        "## Caer Agricola",
        "Roedd gan y gaer gyntaf, o tua 78 OC, furiau o bridd a phren, ac mae’n edrych dros ddyfroedd Llyn Trawsfynydd islaw.[[cite:g73-rb-tomenymur]] Roedd ei chloddiau pridd yn amgáu tua 1.7 hectar, ychydig dros bedair erw.[[cite:g79-heneb-tomen]]",
        "Disgrifia Lloyd y gaer garreg ddiweddarach fel gwylfa, ar lethr de-orllewinol bryn â golwg eang dros yr holl wlad o gwmpas. Fe’i codwyd yn ofalus iawn, o garreg galed a ddygwyd o fannau eraill gan na wnâi’r graig leol y tro, a’i gosod mewn cyrsiau tyn heb ddim morter.[[cite:aib-ll1-tomen]] Tua 120 OC, dan yr ymerawdwr Hadrian, gwnaed y gaer yn llai a’i hailgodi â mur carreg, a thua 140 OC fe’i gadawyd am byth heb ei dal fyth wedyn.[[cite:g73-rb-tomenymur,g79-heneb-tomen]]",
        "## Codi fesul Canwriaeth",
        "Gadawodd y milwyr a gododd y mur carreg eu henwau arno. Cofnodai pob maen canwriaeth waith un ganwriaeth, cwmni o filwyr, ar ei darn hi o’r mur. Cafwyd deg o’r meini hyn yn Nhomen y Mur yn y bedwaredd ganrif ar bymtheg, ac mae rhai ohonynt bellach yn yr Amgueddfa Genedlaethol.[[cite:g79-heneb-tomen]] Mae dwy ohonynt yn enwi canwriaid, Julius Mansuetus a Perpetuus, y gofalai eu gwŷr am rannau o’r gwaith adeiladu.[[cite:aib-ll1-tomen]] Nododd golygydd Pennant garreg arall o’r adfeilion, a gofnodai i ganwriaeth Ardesus godi naw troedfedd ar hugain o’r mur.[[cite:cb17-pennant-tomen]]",
        "Teithiodd cerrig y gaer. Mae chwe charreg ag arysgrifau Lladin, rhai ohonynt yn feini canwriaeth, wedi’u hadeiladu i furiau Castell Harlech, a dywedir iddynt ddod o Domen y Mur.[[cite:g73-rb-tomenymur]] Ger hen borth gogledd-ddwyreiniol y gaer, mae mur modern o gerrig Rhufeinig wedi’u naddu’n dda bellach o flaen y rhagfur.[[cite:g79-heneb-tomen]] Roedd rhan o’r porth dwyreiniol yn sefyll yn gyfan o hyd pan ysgrifennodd Lloyd, yn dyst i’r gofal a roddwyd i’r gwaith.[[cite:aib-ll1-tomen]]",
        "-> place-harlech.html | Castell Harlech, lle adeiladwyd cerrig o’r gaer i mewn",
        "## Ffyrdd dros y Mynyddoedd",
        "Cyfarfyddai pedair ffordd Rufeinig wrth y gaer.[[cite:g79-heneb-tomen]] Rhedai un dros y bryniau i Gaer Gai ger Llyn Tegid, a thu hwnt i’r baddondy gellir gweld ateg y bont Rufeinig o hyd.[[cite:g79-heneb-tomen,g25-lloyd1-tomen]] Adwaenir y ffordd ogleddol a’r ffordd ddeheuol ill dwy wrth yr hen enw Sarn Helen.[[cite:aib-ll1-tomen]]",
        "Mae’r ffordd ogleddol, a ddeuai’n ddiau o Gonovium yn nyffryn Conwy, yn llwybr amlwg dros y bryniau rhwng Dolwyddelan a Ffestiniog. Mae’n mynd drwy Fwlch Carreg y Frân ac yn rhoi ei henw i ryd Rhyd yr Halen. Mae’r ffordd ddeheuol yn rhedeg yn syth tua’r de a gellir ei gweld ym Mhen y Stryd ac am filltiroedd lawer ar hyd y grib rhwng dyffrynnoedd Eden a Chain.[[cite:aib-ll1-tomen]] Olrheiniodd Pennant yr un ffordd yn rhedeg i mewn i’r gwersyll wrth un pen ac ymlaen heibio Rhyd yr Halen ym mhlwyf Ffestiniog.[[cite:cb17-pennant-tomen]]",
        "Mae Sarn Helen gyfan yn llwybr o ryw 146 milltir drwy orllewin Cymru, o’r gaer Rufeinig yng Nghaerhun heibio Dolwyddelan a Ffestiniog i Drawsfynydd, ac ymlaen heibio Dolgellau, Machynlleth a Llanbedr Pont Steffan i Gaerfyrddin. Mae’r ffordd yn cymryd ei henw oddi wrth Elen, priodferch Macsen Wledig, a barodd yn Breuddwyd Macsen wneud priffyrdd rhwng ei chaerau.[[cite:g43-ldwa-sarnhelen,g62-wcd-elen]]",
        "-> place-caer-gai.html | Caer Gai, y gaer ger Llyn Tegid ar ben y ffordd",
        "## Arena ar y Rhos",
        "O amgylch y gaer mae’r cloddiau’n dal i ddangos byd bach cyfan. Mae maes parêd tua 120 metr sgwâr, baddondy, mansio neu dŷ llety i deithwyr ar y ffordd, ffrydiau dŵr, ffyrdd, tomenni claddu ac ateg pont.[[cite:g79-heneb-tomen]] I’r gogledd-ddwyrain mae amffitheatr fach, rhyw 25 metr ar draws, arena i ymarfer arfau efallai, a’r unig un o’i bath ym Mhrydain. Mae gwersylloedd ymarfer i’r milwyr i’r gogledd-orllewin.[[cite:g79-heneb-tomen,g73-rb-tomenymur]]",
        "## Enw a Gollwyd",
        "Ni ddengys dim pa filwyr a oedd yma, a chollwyd enw Rhufeinig y gaer.[[cite:aib-ll1-tomen,g73-rb-tomenymur]] Bu rhai yn chwilio amdano yn yr enw Heriri Mons. Dangosodd Lloyd mai o waith ffug y daeth y ffurf honno, yr hyn a elwir yn Richard of Cirencester, a’i awdur wedi’i chymryd yn syth o’r Historia Brittonum, lle mae’n enw ar fynyddoedd Eryri. Ofer yw dyfalu, barnai, beth oedd enw’r Rhufeiniaid ar y lle.[[cite:aib-ll1-tomen]] Beth bynnag a’i galwai’r milwyr, rhoddodd pobl Ardudwy enw eu hunain iddi.",
        "## Mur y Castell, Llys Ardudwy",
        "Enw’r Cymry eu hunain yw Mur y Castell. Mae Lloyd yn ei gyfrif ymhlith enwau safleoedd Rhufeinig, gyda Chaerhun, Caerllion a Chaergybi, sy’n ddiweddar, neu o leiaf heb ddod o enau Rhufeinig.[[cite:aib-ll1-mur]] Yn yr Oesoedd Canol adwaenid y gaer wrth yr enw hwn.[[cite:g79-heneb-tomen]]",
        "Roedd Ardudwy yn un hanner o hen gantref Dunoding, y wlad a roddodd traddodiad i Ddunod fab Cunedda. Galwodd adroddwr y Bedwaredd Gainc Ddunoding y gorau o’r holl gantrefi i ŵr ifanc ei lywodraethu, a deallai Lloyd hynny fel bod ei gwlad arw a chreigiog yn profi ac yn hyfforddi doniau arglwydd ifanc. Holltai tywod mawr y Traeth Mawr hi’n ddwy, yn Eifionydd yn y gogledd ac Ardudwy yn y de.[[cite:aib-ll1-mur]] Ymestynnai Ardudwy o ddyffryn Ffestiniog hyd aber Mawddach. Rhostir a mynydd oedd hi gan mwyaf, gyda llain ffrwythlon ar hyd y glannau a elwid Dyffryn Ardudwy. Ymhlith ei lleoedd enwog, medd Lloyd, roedd Harlech, lle gwyliodd Brân o graig y castell longau brenin Iwerddon yn dod i mewn, a Mur y Castell, lle cynhaliai Lleu ei lys: dwy o olygfeydd mawr y Mabinogi o fewn diwrnod o gerdded i’w gilydd.[[cite:aib-ll1-mur]]",
        "## Lleu a Blodeuwedd",
        "Ym Math fab Mathonwy, Pedwaredd Gainc y Mabinogi, rhoddir gwlad Ardudwy i Leu Llaw Gyffes, ac mae ef a Blodeuwedd yn byw yn ei lys ym Mur y Castell.[[cite:g44-guest-math,g79-heneb-tomen]] Nid yw’n aros yn llys tawel. Un diwrnod, tra oedd Lleu i ffwrdd, daeth heliwr dros y bryniau. Erlidiodd Gronw Pebyr y carw, medd y testun, a’i oddiweddyd a’i ladd ar lan afon Cynfal, ac wrth iddi nosi daeth at borth y llys lle’r oedd Blodeuwedd.[[cite:g4c-tm-math]]",
        "Mae afon Cynfal yn rhedeg i lawr o’r rhosydd ychydig filltiroedd o’r gaer, ac felly mae’r Bedwaredd Gainc yn gosod ei golygfeydd enwocaf yn y wlad o gwmpas Tomen y Mur. Gwnaeth Blodeuwedd a Gronw eu cynllun, a chymhellodd hi ef i ymguddio ‘ar y bryn a elwir yn awr Bryn Cyfergyr, ar lan afon Cynfal’.[[cite:g4c-tm-math]]",
        "Wedi i Wydion adfer Lleu i iechyd, daeth y diwedd yn sydyn. Ffodd Blodeuwedd i’r mynydd gyda’i morynion, ac ar y ffordd syrthiasant yn ddiarwybod i lyn, pawb ond Blodeuwedd ei hun. Troes Gwydion hi’n aderyn y nos: ‘Blodeuwedd yw tylluan yn iaith yr amser hwn.’[[cite:g4c-tm-math]] Gofynnodd Gronw am gael dal carreg fawr rhyngddo a gwaywffon Lleu, ac aeth y waywffon drwy’r garreg a thrwyddo yntau. Arhosodd y garreg ar lan Cynfal a’r twll ynddi, medd y Bedwaredd Gainc, ‘ac am hynny y gelwir hi hyd heddiw Llech Gronw’.[[cite:g4c-tm-math]] Felly mae’r tir islaw Tomen y Mur yn dal i ddwyn enwau’r Bedwaredd Gainc.",
        "-> legend-blodeuwedd.html | Blodeuwedd",
        "-> person-gwydion.html | Gwydion",
        "## Tomen y Castell",
        "Nid oedd y domen ei hun, y twmpath yng nghornel y muriau, yn rhan o’r gwaith Rhufeinig. Credai Lloyd iddi gael ei hychwanegu yn yr Oesoedd Canol, pan oedd y lle’n gartref i arglwyddi Ardudwy.[[cite:aib-ll1-tomen]] Fe’i codwyd ar linell yr hen gaer fel bod muriau’r gaer gerrig lai yn ffurfio beili parod, a’r domen, nid y gaer, sy’n rhoi ei henw i Domen y Mur.[[cite:g79-heneb-tomen,g01-heneb-tomen]]",
        "## Gwilym Goch ym Mur y Castell",
        "Gwelodd y cloddiau ar y rhos frenin Lloegr a’i fyddin yn 1095. Y flwyddyn honno roedd y Cymry wedi codi a chipio castell Trefaldwyn ar y ffin, a phenderfynodd Gwilym Goch daflu holl rym y goron i’r frwydr. Aeth ei fyddin i Ogledd Cymru ym mis Hydref yn gryf iawn, mewn sawl mintai a symudai ar hyd ffyrdd gwahanol tuag at Eryri, a choedwyr yn mynd o’u blaen i glirio’r prysgwydd a roddai gysgod i’r Cymry.[[cite:aib-ll2-1095]]",
        "Tua 1 Tachwedd daeth yr holl lu ynghyd ym Mur y Castell yng ngogledd Ardudwy. Yno sylweddolwyd nad oedd yr ymgyrch drosodd cyn y gaeaf; dim ond dechrau yr oedd hi. Roedd y Cymry wedi gadael eu cartrefi o flaen y fyddin, gan fynd â’u gwartheg a’u heiddo i leoedd diogelach ym Môn ac Eryri, ac yn awr roeddent yn poeni’r goresgynwyr ag un cudd-ymosodiad ar ôl y llall.[[cite:aib-ll2-1095]] Bodlonodd Gwilym Goch ar yr arddangosiad o rym a wnaeth a mynd yn ôl i Gaer, heb atal y storm a oedd yn rhuo drwy’r wlad. Drwy gydol 1096 roedd y gwrthryfel yn uchel.[[cite:aib-ll2-1095]]",
        "## Harri I a’r Tair Byddin",
        "Bedair blynedd ar bymtheg yn ddiweddarach daeth brenin arall yr un ffordd. Roedd Gruffudd ap Cynan wedi gwneud ei hun yn feistr ar yr holl wlad i’r gorllewin o Gonwy, ac erbyn 1114 roedd ei rym wedi tyfu mor fawr nes i Harri I farnu mai doeth oedd arwain byddin yn ei erbyn. Daeth byddin y brenin mewn tair mintai. O’r de daeth Normaniaid Deheubarth gyda llu o Ddyfnaint a Chernyw, ac ym Mur y Castell, ger Trawsfynydd, ymunasant â’r brenin ei hun, a ddaeth i’r gorllewin ar hyd yr hen ffordd Rufeinig dros y Berwyn. Aeth y drydedd fintai, dan arweiniad y Brenin Alexander I o’r Alban a’r Iarll Richard o Gaer, ar hyd ffordd yr arfordir o Gaer tuag at aber Conwy.[[cite:aib-ll2-1114]]",
        "Ni fu ymladd. Trodd yr ymgyrch yn drafodaethau, a thalodd Gruffudd wrogaeth a dirwy drom, ond, yng ngeiriau Lloyd, ni chollodd na thir na bri.[[cite:aib-ll2-1114]] Ddwywaith mewn ugain mlynedd roedd byddinoedd brenhinoedd Lloegr wedi ymgynnull wrth yr hen gloddiau Rhufeinig, a dwywaith daeth Gwynedd drwyddi a’i thiroedd yn gyfan.",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, brenin Gwynedd",
        "## Bardd Bugail Trawsfynydd",
        "Mae gan y plwyf mynyddig islaw’r gaer arwr diweddarach hefyd. Ganed Ellis Humphrey Evans, Hedd Wyn, ar 13 Ionawr 1887, yr hynaf o un ar ddeg o blant Evan a Mary Evans, a’r gwanwyn hwnnw symudodd y teulu i fferm yr Ysgwrn. Bugail a bardd ydoedd. Yn y Rhyfel Byd Cyntaf gwirfoddolodd er mwyn i’w frawd iau Robert gael aros gartref, ac o Ffrainc anfonodd ei awdl i’r Eisteddfod Genedlaethol dan yr enw Fleur de Lys. Clwyfwyd ef yn angheuol yn oriau cyntaf y frwydr, ac mae’n gorwedd ym mynwent Artillery Wood yng Ngwlad Belg.[[cite:g4c-tm-ysgwrn]]",
        "Ar 6 Medi 1917, yn yr Eisteddfod yn Birkenhead, galwyd enillydd y gadair, ac ni safodd neb. Cyhoeddodd yr Archdderwydd fod y bardd wedi rhoi ei fywyd: ‘Yr ŵyl yn ei dagrau a’r Bardd yn ei fedd’. Taenwyd brethyn du dros y gadair a’i chludo adref i’r Ysgwrn.[[cite:g4c-tm-bbc]] Felly mae Tomen y Mur yn edrych dros blwyf sy’n cadw dau o hanesion mawr Cymru: Lleu a Blodeuwedd ym Mur y Castell, a’r bardd bugail a’i Gadair Ddu.",
        "-> person-hedd-wyn.html | Hedd Wyn, y bardd bugail",
        "## Ymweld",
        "Mae taith gerdded filltir ag arwyddion o amgylch y gaer yn dechrau o faes parcio bach ar lôn oddi ar yr A487.[[cite:pl-cf-tomenymur]] Mae’r gaer yn edrych dros ddyfroedd Llyn Trawsfynydd islaw, ac, fel y gwelodd Pennant, mae’n rheoli ‘nifer o fylchau’ drwy’r mynyddoedd.[[cite:g73-rb-tomenymur,cb17-pennant-tomen]]",
        "## Rhagor i’w Ddarllen",
        "-> place-dolwyddelan.html | Castell Dolwyddelan, ar linell Sarn Helen",
    ])


LONG["tretower"] = dict(
    en=[
        "In the meadows of the Rhiangoll, a mile above its meeting with the Usk, a tall round tower rises inside the broken walls of an older square keep. Across the green from it stands Tretower Court, the house of the Vaughans. Together they tell how a great family moved from a castle to a court beside it, and the place takes its name from the tower: Tretŵr, the township of the tower.[[cite:cb17-clark-tretower,g75-cadw-tretower-lb,lp-tretower-coflein]] G. T. Clark, the great historian of castles, thought Tretower ‘a rare, probably a solitary, example of a rectangular Norman keep, which has been gutted, and its central part occupied by an early English round tower’.[[cite:cb17-clark-tretower]]",
        "|| Castle founded | About 1100, by the Picard family[[cite:g75-cadw-tretower-lb,pl-cadw-tretower]]",
        "|| Round tower | Late in the reign of Henry III, inside the older keep[[cite:cb17-clark-tretower]]",
        "|| Court hall roof timbers felled | Winter 1454/5 and winter 1455/6[[cite:lp-tretower-coflein]]",
        "|| Gatehouse | About 1480, by Sir Thomas Vaughan[[cite:g75-cadw-tretower-lb]]",
        "|| Listed | Grade I, since 1998[[cite:g75-cadw-tretower-lb]]",
        "## The Fort in the Vale of the Rhiangoll",
        "The valley was a highway long before any castle rose in it. J. E. Lloyd writes that the Roman road east from the fort near Brecon followed the Usk, in a line still easy to trace, to another fort also called Y Gaer, in the vale of the Rhiangoll not far from Tretower. Theophilus Jones, the historian of Brecknock, was the first to show that it was Roman, and how it broke the long stretch of road between the Ysgir and the Gafenni.[[cite:t3pc-lloyd1-yaer]] Its ramparts, of the usual four-sided Roman shape, are well marked. Two stones found at Tretower bear the names of the centurions Valens and Peregrinus, and Lloyd had little doubt that they were carried there from the ruins of Y Gaer.[[cite:t3pc-lloyd1-yaer]] So the stones of Tretower were old long before the castle was built.",
        "## Guarding the Pass",
        "Clark explained why a castle was needed here. Between the open country of the upper Usk, around Talgarth and Hay, and the valley of the lower Usk there were two dangerous passes: the Bwlch, between Buckland and Cefn Moel, guarded by the castle of Blaenllyfni, and the valley of the Rhiangoll. The Rhiangoll rises in Cwm Catwg, a deep, dark hollow in the Black Mountains, and flows down to join the Usk about three miles above Crickhowell. Near its head it was guarded by the hill-castle of Castell Dinas, and lower down by Tretower.[[cite:cb17-clark-tretower]]",
        "Between Blaenllyfni, Castell Dinas and Abergavenny, and the smaller posts of Tretower and Crickhowell, the Normans hoped to check the Welsh of Brycheiniog and Radnor as they came down the valleys, and to cut them off as they went home.[[cite:cb17-clark-tretower]]",
        "## A Tump in the Marsh",
        "Tretower stands on the left bank of the Rhiangoll, on a tump of gravel that rises a little above a meadow which was once, Clark wrote, evidently an impassable morass. Branches of the stream, with springs and brooks, cross the meadow, and the natural strength of the ground made the place very hard to approach except from the slightly higher land to the north-east.[[cite:cb17-clark-tretower]]",
        "Clark recorded a tradition that Tretower was a home of the Welsh lords of Brycheiniog before the Normans came. If so, he thought, they were drawn by the dry gravel tump, covered on three sides by marsh.[[cite:cb17-clark-tretower]]",
        "## Picard’s Tower",
        "When Bernard de Neufmarché won Brycheiniog, he shared the land among his chief men. Lloyd writes that the name of Picard is found in the very earliest of the Brecon charters, and that his share was the commote of Ystrad Yw Uchaf. He made his home at Tretower, building in all likelihood the four-square stone keep whose lowest courses still remain, and which gave its name to ‘the hamlet of the tower’.[[cite:t3pc-lloyd2-picard]] Picards lived here for many generations, and they were generous friends of the priory that their lord had founded at Brecon.[[cite:t3pc-lloyd2-picard]] Over two centuries from about 1100, Cadw tells, the Picards rose from Norman newcomers to powerful lords in Wales.[[cite:pl-cadw-tretower]]",
        "-> place-brecon-castle.html | Brecon Castle, the seat of Bernard de Neufmarché",
        "## The Square Keep",
        "The first stone castle was a square keep on the tump, with a walled court on one side.[[cite:cb17-clark-tretower]] Clark measured it at about 23 yards by 18 outside. Its wall was 8 feet thick and 25 feet high to the battlements, and from the south wall jutted two half-octagonal towers, one small and one much larger.[[cite:cb17-clark-tretower]]",
        "The south wall still showed its first style. Near its west end a small round-headed doorway opened onto a winding stair to the battlements. Higher up was a window recess with heavy piers fluted in zig-zag, carrying an arch carved in the chevron pattern of Norman builders, and beside it a doorway in the same style. At the east end was a projecting chamber, perhaps a kitchen, with a round-backed fireplace and a drain.[[cite:cb17-clark-tretower]] From these traces Clark read the building as a rectangular Norman keep with a basement, a first floor and a second floor. Its stone was a hard old red sandstone, laid in good coursed rubble and plastered within.[[cite:cb17-clark-tretower]]",
        "## The Round Tower",
        "Late in the reign of Henry III, Clark wrote, the Norman keep was gutted, a round stone tower was built in its centre, and the triangular outer court was walled with a curtain and towers.[[cite:cb17-clark-tretower]] Cadw names the builder as Roger Picard II, who raised a great round tower, four storeys high with stone walls nine feet thick, after the towers of Pembroke and Skenfrith.[[cite:pl-cadw-tretower,g75-cadw-tretower-lb]]",
        "The tower stands so close inside the old walls that there are only seven to nine feet between them. It is about 43 feet across at its base, sloping inwards to a bold rounded band at the first-floor level, and it now stands 70 feet high; Clark thought it was once about 80. Inside were a basement and three floors, all of timber, with a flat roof that could have carried an engine of almost any weight.[[cite:cb17-clark-tretower]] The space between the tower and the old keep walls was then roofed over.[[cite:cb17-clark-tretower]]",
        "The way in was at first-floor level, through a doorway with a hood like a small pediment above it. The first floor was the state room, 18 feet high, with deep window seats and a great fireplace whose hood rests on short columns with bell-shaped capitals. A stair climbs in the thickness of the wall to the second floor, which has its own fireplace, and on to the battlements.[[cite:cb17-clark-tretower]] Clark compared it with Launceston in Cornwall, where the space between a round tower and the wall girdling it was also roofed over, and with the tower of Penrice in Gower.[[cite:cb17-clark-tretower]]",
        "The triangular outer court had round towers at its northern and southern corners and the keep at its western point. Its two sides were each about 60 yards long and its base about 80, and fragments of the two round towers and about half the northern curtain still stood in Clark’s day.[[cite:cb17-clark-tretower]]",
        "## Llywelyn’s Banner in Ystrad Yw",
        "In the winter of 1262 the war came to the vale. Lloyd writes that after the men of Maelienydd took Roger Mortimer’s castle at Cefnllys, Llywelyn ap Gruffudd swept through the March, then pushed on into Brycheiniog and soon had the whole lordship at his feet. Even in its furthest corner, Ystrad Yw, his banner was triumphant, until the border of his land was only a few miles from Abergavenny.[[cite:t3pc-lloyd2-1263]] At that time Roger Pichard was lord of Ystrad Yw, with his castle at Tretower.[[cite:t3pc-lloyd2-1263]] For a while the country round the round tower looked to the Prince of Wales. Early in 1263 a Welsh host led by Gronw ab Ednyfed and the princes of the south came down towards Abergavenny, and only the stout defence of Peter of Montfort there kept it from sweeping over the fields of Gwent.[[cite:t3pc-lloyd2-1263]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## From Castle to Court",
        "Clark thought that when the conquests of Edward I had settled the country, the owners left the small and awkward fortress for a larger house a little to its south.[[cite:cb17-clark-tretower]] From about 1300 that house beside the castle became the family home, and its north range goes back to that time, though it was much altered in the fifteenth century.[[cite:lp-tretower-coflein,hh-tret-coflein]] The castle and lordship passed from the Picards through the Bluets and the Berkeleys to the Herberts.[[cite:g75-cadw-tretower-lb]]",
        "## Glyndŵr in the Usk Valley",
        "Owain Glyndŵr’s war brought new danger. After the king’s march into Wales in 1403 achieved little, A. G. Bradley tells, Henry IV spent some days at Hereford ordering stores to be sent from Bristol to the hard-pressed castles of South Wales, Tretower among them. James Berkeley held Tretower for the king, behind walls that only hunger could break.[[cite:t3pc-brad-castles,g72-bradley-1404]]",
        "In 1404 Owain himself was fighting above this very valley. He threw himself across the path of the Earl of Warwick’s army at Mynydd Cwm-du, and though he was hard pressed there and nearly taken, he rallied his men, followed the earl back to the Herefordshire border and beat him badly at Craig-y-Dorth.[[cite:g75-bradley-cwmdu]] There, the Welsh chronicle tells, the Welsh won another great slaughter of the English, between Penclawdd and Monmouth, where most of the English were slain and the rest were chased up to the town gate.[[cite:g02-annals-owain]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> battle-craig-y-dorth.html | The battle of Craig-y-Dorth, 1404",
        "## The Line of Dafydd Gam",
        "The court beside the castle was built by a family that carried the name of Agincourt with it. Sir Roger Vaughan’s father, Roger Vaughan of Bredwardine, was killed at Agincourt, and his mother was Gwladys, daughter of Dafydd Gam.[[cite:f12c-dwb-vaughan-hergest,g27-dwb-vaughantretower]] After her first husband fell, Gwladys married Sir William ap Thomas of Raglan, bringing three Vaughan sons with her, Watkin, Roger and Thomas. Sir William’s heir was William Herbert, and so the Vaughan boys and the Herberts were half-brothers. Sir William ap Thomas had first married Elizabeth Berkeley, daughter of Sir John Bluet, and Tretower was among the houses he held.[[cite:rg-gg-wat]] About 1450 Sir William Herbert gave Tretower to his elder half-brother, Sir Roger Vaughan.[[cite:g75-cadw-tretower-lb]]",
        "-> person-dafydd-gam.html | Dafydd Gam, the Welsh hero of Agincourt",
        "-> person-william-herbert.html | William Herbert, Earl of Pembroke",
        "## The Court of the Vaughans",
        "Sir Roger Vaughan was the first of the Vaughans to live at Tretower. He built the west range with its great hall, and tree rings show that the hall roof timbers were felled in the winters of 1454 to 1456, so that the hall and its ranges belong to one building programme of the middle of the fifteenth century.[[cite:g27-dwb-vaughantretower,lp-tretower-coflein,hh-tret-coflein]] The court’s name became a byword for magnificence.[[cite:pl-cadw-tretower]]",
        "In the Wars of the Roses Sir Roger stood beside Edward of March at Mortimer’s Cross in 1461, with Sir William Herbert, and Herbert and Vaughan especially could appeal to Welsh feeling.[[cite:g72-evans-vaughan]] Under Edward IV the Vaughans rose high: Sir Roger was given wide lands in Somerset, Devon and Dorset, and his son Thomas became receiver of the lordships of Brecknock, Hay and Huntington.[[cite:t3pc-evans-tretower]] Sir Roger was killed at Chepstow in 1471 by Jasper Tudor.[[cite:g72-evans-vaughan]]",
        "## A Home for the Poets",
        "Sir Roger was among the most powerful men in Wales, and Welsh poets came to Tretower to drink his wine and praise their generous host.[[cite:pl-cadw-tretower]] The Vaughans of Tretower and the Herberts of Raglan were among the foremost of the uchelwyr who stood for the house of York in Wales, and they were patrons of Guto’r Glyn.[[cite:t3b-guto-tretower]] H. T. Evans writes that the poet Lewys Glyn Cothi, whose patrons included every man of note in Wales in his day, was a close friend of the Vaughans of Tretower. Lewys sang an ode telling how Vaughan, having given valiant support to King Edward, would help Richard to keep the Rose.[[cite:t3pc-evans-tretower]]",
        "Their kinsman Thomas ap Roger Vaughan of Hergest, Sir Roger’s brother, was mourned by Lewys Glyn Cothi, and Hergest became a home of the greatest Welsh poets of the fifteenth century, where the Red Book of Hergest was kept.[[cite:f12c-dwb-vaughan-hergest]]",
        "-> person-guto-r-glyn.html | Guto’r Glyn",
        "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi",
        "## Sir Thomas Vaughan and the Gatehouse",
        "About 1480 Sir Roger’s son, Sir Thomas, closed the courtyard with an embattled gatehouse and a wall walk.[[cite:g75-cadw-tretower-lb,hh-tret-gatehouse]] His loyalty was tested in 1483. Evans explains that the great powers Richard III had given the Duke of Buckingham in Wales were a threat to the smaller gentry, and above all to the Vaughans.[[cite:t3pc-evans-tretower]] When the duke turned against the king, Samuel Lewis tells, Richard sent orders to Sir Thomas Vaughan of Tretower to raise the country and attack Brecon Castle.[[cite:t3pc-lewis-brecknock]] After Buckingham’s fall Thomas Vaughan became steward of Brecknock.[[cite:t3pc-evans-tretower]]",
        "## The Painted Cloth",
        "The family’s story is told inside the court today. A painted cloth behind the high table shows four scenes from the Vaughans’ lives, from Agincourt in 1415 to the siege of Harlech in 1468, and a cupboard is painted with the Vaughan device, a boy with a snake around his neck.[[cite:hh-tret-cadw]] Some of the house’s own past survives in its walls: beech leaves were pressed into the plaster between the roof trusses of the first-floor hall in the north range, and traces of red paint still show on the roof timbers.[[cite:hh-tret-gatehouse]] Traces of wall paintings were also noted in 1991.[[cite:lp-tretower-coflein]]",
        "## Saved From Ruin",
        "About 1630 Charles Vaughan remodelled part of the west range as a two-storey house.[[cite:g75-cadw-tretower-lb]] The Vaughans left the court soon after 1700, and after it was sold in 1783 it became a farm; under tenant farmers its rooms became a home for pigs.[[cite:hh-tret-cadw,g75-cadw-tretower-lb]] The Brecknock Society bought it in 1928 and gave it to the nation in 1930, and after long years of conservation and a major restoration in 2010, Cadw cares for court and castle together.[[cite:g75-cadw-tretower-lb,hh-tret-cadw]] The west range is furnished as it might have been in the 1460s, the great hall is laid out for a feast, and the garden has been replanted with Sir Roger’s white roses of York.[[cite:hh-tret-cadw,pl-cadw-tretower]]",
        "## The Fair and Bright Coomb",
        "The parish around the court has its own proud name. Some read Cwm-du as the black or gloomy vale, but the old people of the parish would not have it, and answered with a couplet: ‘Cam enwir ef Cwmdu, / Cwm gwyn yw’n cwyn ni’, it is wrongly called the vale of gloom, ours is a fair and bright coomb. The ancient name of the parish was Llanfihangel Tref Cerriau or Caerau, from its many fortifications.[[cite:t3b-morgan-cwmdu]] It is a fitting name for the valley of the tower, where a castle and a court still stand side by side.",
        "## More to Read",
        "-> place-rhaglan.html | Raglan Castle, home of the Herberts",
        "-> place-bronllys-castle.html | Bronllys Castle, another round tower of Brycheiniog",
    ],
    cy=[
        "Yn nolydd y Rhiangoll, filltir uwchlaw ei chyfarfod ag afon Wysg, mae tŵr crwn tal yn codi o fewn muriau drylliedig hen orthwr sgwâr. Ar draws y lawnt ohono saif Llys Tretŵr, tŷ’r Fychaniaid. Gyda’i gilydd maent yn dangos sut y symudodd teulu mawr o gastell i lys wrth ei ochr, ac o’r tŵr y caiff y lle ei enw: Tretŵr, tref y tŵr.[[cite:cb17-clark-tretower,g75-cadw-tretower-lb,lp-tretower-coflein]] Credai G. T. Clark, hanesydd mawr y cestyll, fod Tretŵr yn ‘enghraifft brin, yr unig un efallai, o orthwr Normanaidd petryal a ddiberfeddwyd, a’i ganol yn cael ei lenwi gan dŵr crwn Seisnig cynnar’.[[cite:cb17-clark-tretower]]",
        "|| Sefydlu’r castell | Tua 1100, gan deulu Picard[[cite:g75-cadw-tretower-lb,pl-cadw-tretower]]",
        "|| Tŵr crwn | Yn hwyr yn nheyrnasiad Harri III, o fewn yr hen orthwr[[cite:cb17-clark-tretower]]",
        "|| Cwympo coed to neuadd y llys | Gaeaf 1454/5 a gaeaf 1455/6[[cite:lp-tretower-coflein]]",
        "|| Porthdy | Tua 1480, gan Syr Thomas Vaughan[[cite:g75-cadw-tretower-lb]]",
        "|| Rhestredig | Gradd I, ers 1998[[cite:g75-cadw-tretower-lb]]",
        "## Y Gaer yn Nyffryn y Rhiangoll",
        "Roedd y dyffryn yn briffordd ymhell cyn codi unrhyw gastell ynddo. Dywed J. E. Lloyd fod y ffordd Rufeinig tua’r dwyrain o’r gaer ger Aberhonddu yn dilyn afon Wysg, ar linell sy’n dal yn hawdd ei holrhain, at gaer arall a elwir hefyd Y Gaer, yn nyffryn y Rhiangoll heb fod ymhell o Dretŵr. Theophilus Jones, hanesydd Brycheiniog, a ddangosodd gyntaf ei bod yn Rufeinig, a sut y torrai’r darn hir o ffordd rhwng Ysgir a Gafenni.[[cite:t3pc-lloyd1-yaer]] Mae ei rhagfuriau, o’r siâp pedair ochr Rufeinig arferol, i’w gweld yn glir. Mae enwau’r canwriaid Valens a Peregrinus ar ddwy garreg a gafwyd yn Nhretŵr, ac nid oedd gan Lloyd fawr o amheuaeth iddynt gael eu cario yno o adfeilion Y Gaer.[[cite:t3pc-lloyd1-yaer]] Felly roedd cerrig Tretŵr yn hen ymhell cyn codi’r castell.",
        "## Gwarchod y Bwlch",
        "Esboniodd Clark pam yr oedd angen castell yma. Rhwng gwlad agored Wysg uchaf, o gwmpas Talgarth a’r Gelli, a dyffryn Wysg isaf roedd dau fwlch peryglus: y Bwlch, rhwng Bwcland a Chefn Moel, dan warchod castell Blaenllyfni, a dyffryn y Rhiangoll. Mae’r Rhiangoll yn codi yng Nghwm Catwg, pant dwfn, tywyll yn y Mynydd Du, ac yn llifo i lawr i ymuno ag Wysg tua thair milltir uwchlaw Crucywel. Ger ei ben fe’i gwarchodid gan gastell bryn Castell Dinas, ac yn is i lawr gan Dretŵr.[[cite:cb17-clark-tretower]]",
        "Rhwng Blaenllyfni, Castell Dinas a’r Fenni, a mân gestyll Tretŵr a Chrucywel, gobeithiai’r Normaniaid atal Cymry Brycheiniog a Maesyfed wrth iddynt ddod i lawr y dyffrynnoedd, a’u torri i ffwrdd wrth iddynt fynd adref.[[cite:cb17-clark-tretower]]",
        "## Twmpath yn y Gors",
        "Saif Tretŵr ar lan chwith y Rhiangoll, ar dwmpath o raean sy’n codi ychydig uwchlaw dôl a fu unwaith, ysgrifennodd Clark, yn amlwg yn gors anhygyrch. Mae canghennau o’r nant, gyda ffynhonnau a ffrydiau, yn croesi’r ddôl, ac roedd cryfder naturiol y tir yn gwneud y lle’n anodd iawn mynd ato ac eithrio o’r tir ychydig yn uwch i’r gogledd-ddwyrain.[[cite:cb17-clark-tretower]]",
        "Cofnododd Clark draddodiad fod Tretŵr yn gartref i arglwyddi Cymreig Brycheiniog cyn i’r Normaniaid ddod. Os felly, tybiai, fe’u denwyd gan y twmpath graean sych, a chors ar dair ochr iddo.[[cite:cb17-clark-tretower]]",
        "## Tŵr Picard",
        "Pan enillodd Bernard de Neufmarché Frycheiniog, rhannodd y tir rhwng ei brif wŷr. Dywed Lloyd fod enw Picard i’w gael yn y gynharaf un o siarteri Aberhonddu, ac mai ei ran ef oedd cwmwd Ystrad Yw Uchaf. Gwnaeth ei gartref yn Nhretŵr, gan godi, yn ôl pob tebyg, y gorthwr sgwâr o gerrig y mae ei gyrsiau isaf yn dal i aros, ac a roes ei enw i ‘dref y tŵr’.[[cite:t3pc-lloyd2-picard]] Bu Picardiaid yn byw yma am genedlaethau lawer, ac roeddent yn gyfeillion hael i’r priordy a sefydlodd eu harglwydd yn Aberhonddu.[[cite:t3pc-lloyd2-picard]] Dros ddwy ganrif o tua 1100, medd Cadw, cododd y Picardiaid o fod yn Normaniaid newydd i fod yn arglwyddi grymus yng Nghymru.[[cite:pl-cadw-tretower]]",
        "-> place-brecon-castle.html | Castell Aberhonddu, cartref Bernard de Neufmarché",
        "## Y Gorthwr Sgwâr",
        "Gorthwr sgwâr ar y twmpath oedd y castell carreg cyntaf, a chwrt caerog ar un ochr iddo.[[cite:cb17-clark-tretower]] Mesurodd Clark ef yn tua 23 llath wrth 18 o’r tu allan. Roedd ei fur yn 8 troedfedd o drwch a 25 troedfedd o uchder hyd y bylchfuriau, ac o’r mur deheuol ymwthiai dau dŵr hanner wythonglog, un bach ac un llawer mwy.[[cite:cb17-clark-tretower]]",
        "Roedd y mur deheuol yn dal i ddangos ei arddull gyntaf. Ger ei ben gorllewinol agorai drws bach â phen crwn at risiau tro i’r bylchfuriau. Yn uwch i fyny roedd cilfach ffenestr â philerau trwm rhychiog igam-ogam, yn cynnal bwa wedi’i gerfio ym mhatrwm sieffrwn yr adeiladwyr Normanaidd, ac wrth ei ymyl ddrws yn yr un arddull. Yn y pen dwyreiniol roedd siambr ymwthiol, cegin efallai, â lle tân cefn crwn a draen.[[cite:cb17-clark-tretower]] O’r olion hyn darllenodd Clark yr adeilad fel gorthwr Normanaidd petryal â llawr isaf, llawr cyntaf ac ail lawr. Tywodfaen coch caled oedd ei garreg, wedi’i gosod mewn rwbel cyrsiog da a’i phlastro o’r tu mewn.[[cite:cb17-clark-tretower]]",
        "## Y Tŵr Crwn",
        "Yn hwyr yn nheyrnasiad Harri III, ysgrifennodd Clark, diberfeddwyd y gorthwr Normanaidd, codwyd tŵr carreg crwn yn ei ganol, ac amgylchynwyd y cwrt allanol trionglog â llenfur a thyrau.[[cite:cb17-clark-tretower]] Mae Cadw yn enwi’r adeiladydd yn Roger Picard II, a gododd dŵr crwn mawr, pedwar llawr o uchder â muriau carreg naw troedfedd o drwch, ar batrwm tyrau Penfro ac Ynysgynwraidd.[[cite:pl-cadw-tretower,g75-cadw-tretower-lb]]",
        "Saif y tŵr mor agos y tu mewn i’r hen furiau fel nad oes ond saith i naw troedfedd rhyngddynt. Mae tua 43 troedfedd ar draws wrth ei droed, yn goleddu i mewn at fand crwn amlwg ar lefel y llawr cyntaf, ac mae’n 70 troedfedd o uchder heddiw; credai Clark iddo fod tua 80 ar un adeg. Y tu mewn roedd llawr isaf a thri llawr, i gyd o bren, a tho gwastad a allai fod wedi cario peiriant rhyfel o bron unrhyw bwysau.[[cite:cb17-clark-tretower]] Yna rhoddwyd to dros y gofod rhwng y tŵr a muriau’r hen orthwr.[[cite:cb17-clark-tretower]]",
        "Ar lefel y llawr cyntaf yr oedd y fynedfa, drwy ddrws â chwfl fel pediment bach uwch ei ben. Y llawr cyntaf oedd yr ystafell fawr, 18 troedfedd o uchder, â seddau dwfn yn y ffenestri a lle tân mawr y mae ei gwfl yn gorffwys ar golofnau byr â chapanau siâp cloch. Mae grisiau’n dringo yn nhrwch y mur i’r ail lawr, sydd â’i le tân ei hun, ac ymlaen i’r bylchfuriau.[[cite:cb17-clark-tretower]] Cymharodd Clark ef â Launceston yng Nghernyw, lle rhoddwyd to hefyd dros y gofod rhwng tŵr crwn a’r mur o’i amgylch, ac â thŵr Pen-rhys yng Ngŵyr.[[cite:cb17-clark-tretower]]",
        "Roedd gan y cwrt allanol trionglog dyrau crwn ar ei gonglau gogleddol a deheuol a’r gorthwr ar ei bwynt gorllewinol. Roedd pob un o’i ddwy ochr tua 60 llath o hyd a’i sylfaen tua 80, ac yn nydd Clark safai darnau o’r ddau dŵr crwn a thua hanner y llenfur gogleddol o hyd.[[cite:cb17-clark-tretower]]",
        "## Baner Llywelyn yn Ystrad Yw",
        "Yng ngaeaf 1262 daeth y rhyfel i’r dyffryn. Dywed Lloyd i Lywelyn ap Gruffudd, wedi i wŷr Maelienydd gipio castell Roger Mortimer yng Nghefnllys, ysgubo drwy’r Mers, yna gwthio ymlaen i Frycheiniog a chael yr arglwyddiaeth gyfan wrth ei draed yn fuan. Hyd yn oed yn ei chornel bellaf, Ystrad Yw, roedd ei faner yn fuddugol, nes bod ffin ei dir o fewn ychydig filltiroedd i’r Fenni.[[cite:t3pc-lloyd2-1263]] Bryd hynny Roger Pichard oedd arglwydd Ystrad Yw, a’i gastell yn Nhretŵr.[[cite:t3pc-lloyd2-1263]] Am gyfnod edrychai’r wlad o amgylch y tŵr crwn at Dywysog Cymru. Yn gynnar yn 1263 daeth llu Cymreig dan Gronw ab Ednyfed a thywysogion y de i lawr tua’r Fenni, a dim ond amddiffyn cadarn Peter de Montfort yno a’i rhwystrodd rhag ysgubo dros feysydd Gwent.[[cite:t3pc-lloyd2-1263]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## O Gastell i Lys",
        "Credai Clark, pan setlwyd y wlad gan goncwest Edward I, i’r perchnogion adael yr amddiffynfa fach anghyfleus am dŷ mwy ychydig i’r de.[[cite:cb17-clark-tretower]] O tua 1300 daeth y tŷ hwnnw wrth ochr y castell yn gartref i’r teulu, ac mae ei res ogleddol yn dyddio o’r adeg honno, er iddi gael ei newid yn fawr yn y bymthegfed ganrif.[[cite:lp-tretower-coflein,hh-tret-coflein]] Aeth y castell a’r arglwyddiaeth o’r Picardiaid drwy’r Bluetiaid a’r Berkeleys i’r Herbertiaid.[[cite:g75-cadw-tretower-lb]]",
        "## Glyndŵr yn Nyffryn Wysg",
        "Daeth rhyfel Owain Glyndŵr â pherygl newydd. Wedi i ymgyrch y brenin i Gymru yn 1403 gyflawni fawr ddim, medd A. G. Bradley, treuliodd Harri IV rai dyddiau yn Henffordd yn gorchymyn anfon cyflenwadau o Fryste i gestyll caeth de Cymru, Tretŵr yn eu plith. Daliai James Berkeley Dretŵr dros y brenin, y tu ôl i furiau na allai dim ond newyn eu torri.[[cite:t3pc-brad-castles,g72-bradley-1404]]",
        "Yn 1404 roedd Owain ei hun yn ymladd uwchben yr union ddyffryn hwn. Taflodd ei hun ar draws llwybr byddin Iarll Warwick ar Fynydd Cwm-du, ac er iddo gael ei wasgu’n galed yno a bron â’i ddal, casglodd ei wŷr ynghyd, dilynodd yr iarll yn ôl i ffin swydd Henffordd a’i guro’n drwm yng Nghraig-y-Dorth.[[cite:g75-bradley-cwmdu]] Yno, medd y cronicl Cymraeg, cafodd y Cymry laddfa fawr arall ar y Saeson, rhwng Penclawdd a Threfynwy, lle lladdwyd y rhan fwyaf o’r Saeson ac ymlid y gweddill hyd at borth y dref.[[cite:g02-annals-owain]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> battle-craig-y-dorth.html | Brwydr Craig-y-Dorth, 1404",
        "## Llinach Dafydd Gam",
        "Codwyd y llys wrth y castell gan deulu a gariai enw Agincourt gydag ef. Lladdwyd tad Syr Roger Vaughan, Roger Vaughan o Fredwardine, yn Agincourt, a’i fam oedd Gwladys, merch Dafydd Gam.[[cite:f12c-dwb-vaughan-hergest,g27-dwb-vaughantretower]] Wedi i’w gŵr cyntaf gwympo, priododd Gwladys â Syr William ap Thomas o Raglan, gan ddod â thri mab Vaughan gyda hi, Watcyn, Roger a Thomas. Etifedd Syr William oedd William Herbert, ac felly roedd bechgyn y Fychaniaid a’r Herbertiaid yn hanner brodyr. Roedd Syr William ap Thomas wedi priodi gyntaf ag Elizabeth Berkeley, merch Syr John Bluet, ac roedd Tretŵr ymhlith y tai a ddaliai.[[cite:rg-gg-wat]] Tua 1450 rhoddodd Syr William Herbert Dretŵr i’w hanner brawd hŷn, Syr Roger Vaughan.[[cite:g75-cadw-tretower-lb]]",
        "-> person-dafydd-gam.html | Dafydd Gam, arwr Cymreig Agincourt",
        "-> person-william-herbert.html | William Herbert, Iarll Penfro",
        "## Llys y Fychaniaid",
        "Syr Roger Vaughan oedd y cyntaf o’r Fychaniaid i fyw yn Nhretŵr. Cododd y rhes orllewinol â’i neuadd fawr, a dengys cylchoedd coed i goed to’r neuadd gael eu cwympo yng ngaeafau 1454 hyd 1456, fel bod y neuadd a’i rhesi’n perthyn i un cynllun adeiladu o ganol y bymthegfed ganrif.[[cite:g27-dwb-vaughantretower,lp-tretower-coflein,hh-tret-coflein]] Daeth enw’r llys yn gyfystyr â gwychder.[[cite:pl-cadw-tretower]]",
        "Yn Rhyfeloedd y Rhosynnau safodd Syr Roger wrth ochr Edward o’r Mers ym Mortimer’s Cross yn 1461, gyda Syr William Herbert, a gallai Herbert a Vaughan yn arbennig apelio at deimlad Cymreig.[[cite:g72-evans-vaughan]] Dan Edward IV codai’r Fychaniaid yn uchel: rhoddwyd tiroedd eang yng Ngwlad yr Haf, Dyfnaint a Dorset i Syr Roger, a daeth ei fab Thomas yn dderbynnydd arglwyddiaethau Brycheiniog, y Gelli a Huntington.[[cite:t3pc-evans-tretower]] Lladdwyd Syr Roger yng Nghas-gwent yn 1471 gan Siasbar Tudur.[[cite:g72-evans-vaughan]]",
        "## Cartref i’r Beirdd",
        "Roedd Syr Roger ymysg gwŷr mwyaf grymus Cymru, a deuai beirdd Cymru i Dretŵr i yfed ei win a chanu clod eu noddwr hael.[[cite:pl-cadw-tretower]] Roedd Fychaniaid Tretŵr a Herbertiaid Rhaglan ymhlith blaenaf yr uchelwyr a gefnogai dŷ Iorc yng Nghymru, ac roeddent yn noddwyr i Guto’r Glyn.[[cite:t3b-guto-tretower]] Dywed H. T. Evans fod y bardd Lewys Glyn Cothi, yr oedd pob Cymro o bwys yn ei ddydd ymhlith ei noddwyr, yn gyfaill agos i Fychaniaid Tretŵr. Canodd Lewys awdl yn dweud sut y byddai Vaughan, wedi rhoi cymorth dewr i’r Brenin Edward, yn helpu Rhisiart i gadw’r Rhosyn.[[cite:t3pc-evans-tretower]]",
        "Galarwyd eu perthynas Thomas ap Roger Vaughan o Hergest, brawd Syr Roger, gan Lewys Glyn Cothi, a daeth Hergest yn gartref i feirdd mwyaf Cymru’r bymthegfed ganrif, lle y cedwid Llyfr Coch Hergest.[[cite:f12c-dwb-vaughan-hergest]]",
        "-> person-guto-r-glyn.html | Guto’r Glyn",
        "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi",
        "## Syr Thomas Vaughan a’r Porthdy",
        "Tua 1480 caeodd mab Syr Roger, Syr Thomas, y cwrt â phorthdy bylchog a rhodfa ar y mur.[[cite:g75-cadw-tretower-lb,hh-tret-gatehouse]] Profwyd ei ffyddlondeb yn 1483. Eglura Evans fod y grym mawr a roddodd Rhisiart III i Ddug Buckingham yng Nghymru yn fygythiad i’r mân fonheddwyr, ac yn anad neb i’r Fychaniaid.[[cite:t3pc-evans-tretower]] Pan drodd y dug yn erbyn y brenin, medd Samuel Lewis, anfonodd Rhisiart orchymyn at Syr Thomas Vaughan o Dretŵr i godi’r wlad ac ymosod ar gastell Aberhonddu.[[cite:t3pc-lewis-brecknock]] Wedi cwymp Buckingham daeth Thomas Vaughan yn stiward Brycheiniog.[[cite:t3pc-evans-tretower]]",
        "## Y Brethyn Paentiedig",
        "Adroddir hanes y teulu y tu mewn i’r llys heddiw. Dengys brethyn paentiedig y tu ôl i’r bwrdd uchel bedair golygfa o fywydau’r Fychaniaid, o Agincourt yn 1415 hyd at warchae Harlech yn 1468, ac mae cwpwrdd wedi’i baentio ag arwydd y Fychaniaid, bachgen â sarff am ei wddf.[[cite:hh-tret-cadw]] Goroesa peth o orffennol y tŷ ei hun yn ei furiau: gwasgwyd dail ffawydd i’r plastr rhwng cyplau to’r neuadd ar y llawr cyntaf yn y rhes ogleddol, a dangosir olion paent coch o hyd ar goed y to.[[cite:hh-tret-gatehouse]] Nodwyd olion paentiadau mur hefyd yn 1991.[[cite:lp-tretower-coflein]]",
        "## Achub rhag Adfail",
        "Tua 1630 ailwampiodd Charles Vaughan ran o’r rhes orllewinol yn dŷ deulawr.[[cite:g75-cadw-tretower-lb]] Gadawodd y Fychaniaid y llys yn fuan wedi 1700, ac wedi’i werthu yn 1783 aeth yn fferm; dan ffermwyr tenant aeth ei ystafelloedd yn gartref i foch.[[cite:hh-tret-cadw,g75-cadw-tretower-lb]] Prynodd Cymdeithas Brycheiniog ef yn 1928 a’i roi i’r genedl yn 1930, ac wedi blynyddoedd hir o gadwraeth ac adferiad mawr yn 2010, mae Cadw yn gofalu am y llys a’r castell gyda’i gilydd.[[cite:g75-cadw-tretower-lb,hh-tret-cadw]] Mae’r rhes orllewinol wedi’i dodrefnu fel y gallai fod yn y 1460au, mae’r neuadd fawr wedi’i gosod ar gyfer gwledd, ac mae’r ardd wedi’i hailblannu â rhosynnau gwyn Iorc Syr Roger.[[cite:hh-tret-cadw,pl-cadw-tretower]]",
        "## Y Cwm Gwyn",
        "Mae gan y plwyf o amgylch y llys ei enw balch ei hun. Darllena rhai Cwm-du fel y cwm du neu dywyll, ond ni fynnai hen bobl y plwyf hynny, ac atebent â chwpled: ‘Cam enwir ef Cwmdu, / Cwm gwyn yw’n cwyn ni’. Hen enw’r plwyf oedd Llanfihangel Tref Cerriau neu Gaerau, oherwydd ei amddiffynfeydd lawer.[[cite:t3b-morgan-cwmdu]] Mae’n enw addas i gwm y tŵr, lle saif castell a llys ochr yn ochr o hyd.",
        "## Rhagor i’w Ddarllen",
        "-> place-rhaglan.html | Castell Rhaglan, cartref yr Herbertiaid",
        "-> place-bronllys-castle.html | Castell Brynllys, tŵr crwn arall ym Mrycheiniog",
    ])

PLACES = [
    ("twthill-castle", "Twthill, Rhuddlan", "Twthill, Rhuddlan", "medieval", 53.28711, -3.46193, "1073", "castle", "",
     "The steep mound above the Clwyd south of Rhuddlan Castle: the old castle of Rhuddlan, seat of King Gruffudd ap Llywelyn, raised as a Norman motte for Robert of Rhuddlan in 1073 and fought over by the princes of Gwynedd.",
     "Y twmpath serth uwchben afon Clwyd i’r de o Gastell Rhuddlan: hen gastell Rhuddlan, llys y Brenin Gruffudd ap Llywelyn, a godwyd yn domen Normanaidd i Robert o Ruddlan yn 1073 ac yr ymladdodd tywysogion Gwynedd drosto."),
    ("usk-castle", "Usk Castle", "Castell Brynbuga", "medieval", 51.69944, -2.8988, "12th century", "castle", "",
     "The Clare castle on its wooded hill above the town of Usk: held by Welsh lords of Caerleon in the 12th century, stormed in the Glyndŵr rising, and fought beneath at Pwll Melyn in 1405.",
     "Castell teulu Clare ar ei fryn coediog uwchben tref Brynbuga: yn nwylo arglwyddi Cymreig Caerllion yn y 12fed ganrif, dan ymosodiad yng ngwrthryfel Glyndŵr, ac â brwydr Pwll Melyn wrth ei draed yn 1405."),
]

PHOTOS = {
    "twthill-castle": ("Rhuddlan Castle, May 2012.jpg", "Rhuddlan Castle, built beside the older castle mound of Twthill",
                       "Castell Rhuddlan, a godwyd wrth ymyl hen domen castell Twthill", "Julie Anne Workman, CC BY-SA 3.0"),
    "usk-castle": ("Ruins of Usk Castle - geograph.org.uk - 1426120.jpg", "The ruined towers of Usk Castle above the town",
                   "Tyrau adfeiliedig Castell Brynbuga uwchben y dref", "Pauline Eccles, CC BY-SA 2.0"),
}
