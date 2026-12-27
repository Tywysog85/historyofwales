"""Seven group C castles, one shorter (five-minute) page each (Ifan, 7 December 2026: yes to the ~100 group C castles).
File b22: Aber Castle Mound, Pen y Mwd (new place "aber-castle-mound"; the court beside it is the older place
"garthcelyn", which keeps its own page), Aberedw Castle (new place "aberedw-castle", with the motte Hen Gastell),
Aberyscir Castle (new place "aberyscir-castle"), Albro Castle, the old Cardigan Union workhouse at St Dogmaels (new place
"albro-castle"), Amroth Castle (new place "amroth-castle"), Banc y Betws castle mound, Llangyndeyrn (new place
"banc-y-betws") and Barland Motte, Old Radnor (new place "barland-motte"). Same format as src/place_long_castle_b01.py.
None of the seven had a place, a LONG, a GROW or a five-minute ADD before, so nothing was taken out of other files.

Aberedw keeps the Llywelyn death rule (memory: llywelyn-death-rule): the promises of help from the Mortimers and the men of
Builth, the trap at Aberedw, the smith, the cave, Builth's gates shut, "Bradwyr Aberedw, Bradwyr Buallt"; the killer is never
named.

New sources, prefix cb22-, each opened and read on 7 December 2026: Cadw's scheduled-monument reports (records 3316 CN007,
1916 RD029, 1956 RD117, 807 BR021, 2130 CM124, 2613 RD143) and full listed-building reports 6041 (Amroth Castle) and 10556
(Albro Castle); the Gatehouse gazetteer records for Aber, Aberedw, Aberyscir, Amroth, Banc y Bettws, Castell y Domen and
Barland (which quote Coflein and the Welsh archaeological trusts); J. E. Lloyd, A History of Wales (1911), vols. I and II;
Brut y Tywysogion, ed. John Williams ab Ithel (1860); Thomas Pennant, Tours in Wales, vol. III; Theophilus Jones, History of
Brecknockshire (Glanusk edition, 1909), vol. II; Jonathan Williams, History of Radnorshire (1859); Richard Fenton, A
Historical Tour through Pembrokeshire (1811); the Royal Commission's Inventory of Pembrokeshire (1925); Peter Higginbotham's
workhouses.org.uk (Cardigan); Samuel Lewis, A Topographical Dictionary of Wales (1849) on British History Online. Older keys
(ct-, g05-, g2a-, g77-, f21a-, f3b-, cbb-, bk-, g84-, pp-, mwr-, g02-, cb12-, rg-, g41-, rr-, u0712c-, sp-, stenc-) are reused
for what their notes say.

Left out for want of a source that could be opened: the Royal Commission's inventories of Radnorshire (1913), Carmarthenshire
(1917) and Caernarvonshire (1956) are not readable from here, nor Coflein or the Dictionary of Welsh Biography directly.
Barland and Banc y Betws are known from very few records, so their pages set the mounds in the story of their parishes and
lordships.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHOW = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_GH = "https://gatehouse-gazetteer.info/Welshsites/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_GHB = ("Philip Davis, The Gatehouse gazetteer of medieval fortifications, quoting Coflein, Cadw and the county Historic Environment Records",
        "Philip Davis, gasetïr Gatehouse o amddiffynfeydd canoloesol, yn dyfynnu Coflein, Cadw a Chofnodion yr Amgylchedd Hanesyddol")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWISW = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("ed. John Williams ab Ithel (London: Longman, 1860); Internet Archive", "gol. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_TJ = ("Theophilus Jones, enlarged by Sir Joseph Bailey, Lord Glanusk (Brecknock: Blissett, Davies, 1909; first published 1805–09); Internet Archive",
       "Theophilus Jones, wedi’i helaethu gan Syr Joseph Bailey, Arglwydd Glanusk (Aberhonddu: Blissett, Davies, 1909; cyhoeddwyd gyntaf 1805–09); Internet Archive")
_WIL = ("Jonathan Williams (Tenby: R. Mason, 1859; written about 1818); Internet Archive",
        "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859; ysgrifennwyd tua 1818); Internet Archive")
_FEN = ("Richard Fenton (London: Longman, Hurst, Rees, Orme, 1811); Internet Archive",
        "Richard Fenton (Llundain: Longman, Hurst, Rees, Orme, 1811); Internet Archive")
_RCP = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")
_WH = ("Peter Higginbotham, workhouses.org.uk", "Peter Higginbotham, workhouses.org.uk")

_L1 = _AO + "historyofwalesfr01lloyuoft"
_L2 = _AO + "historyofwalesfr02lloyuoft"

# ---------- Lloyd and the Brut, shared ----------
_s("cb22-lloyd-arllechwedd", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i", "Vol. I, p. 236: Arllechwedd", *_LLOYD,
   "Arllechwedd lay east of Arfon, in two commotes, Arllechwedd Uchaf and Arllechwedd Isaf, with Nant Conwy beside them; ‘the royal "
   "court of Arllechwedd was at Aber of the White Shells (Gwyn Gregin), a favourite residence of the later rulers of Gwynedd’.",
   "Gorweddai Arllechwedd i’r dwyrain o Arfon, mewn dau gwmwd, Arllechwedd Uchaf ac Arllechwedd Isaf, gyda Nant Conwy wrth eu hymyl; "
   "‘roedd llys brenhinol Arllechwedd yn Aber y Cregyn Gwynion (Gwyn Gregin), hoff gartref rheolwyr diweddarach Gwynedd’.", _L1)
_s("cb22-lloyd-llys", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i", "Vol. I, p. 314: the buildings of the llys", *_LLOYD,
   "Lloyd judged from the language of the law codes and ‘the poverty in remains of such sites as Aber and Aberffraw’ that the "
   "buildings of the llys were timber structures, more substantial than those of an ordinary household but of little lasting value.",
   "Barnai Lloyd o iaith y cyfreithiau ac o ‘dlodi olion safleoedd fel Aber ac Aberffraw’ mai adeiladau pren oedd adeiladau’r llys, "
   "cadarnach nag eiddo aelwyd gyffredin ond heb fawr o barhad.", _L1)
_s("cb22-lloyd-road", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i", "Vol. I, pp. 55 and 66–67: the sands and the Roman road", *_LLOYD,
   "The sands between Aber and Beaumaris, ‘where a good deal of the traffic for Ireland formerly entered Anglesey’, may have been "
   "where the Romans crossed in AD 60 or 61; the road from Deva to Segontium crossed the pass of Bwlch y Ddeufaen and came down to the "
   "coast between Aber and Llanfair Fechan, where a milestone of Hadrian’s time was found in 1883 on the farm of Rhiwiau Uchaf.",
   "Efallai mai dros y traeth rhwng Aber a Biwmares, ‘lle deuai llawer o’r drafnidiaeth i Iwerddon i mewn i Fôn gynt’, y croesodd y "
   "Rhufeiniaid yn 60 neu 61 OC; croesai’r ffordd o Deva i Segontium fwlch y Ddeufaen a disgyn i’r arfordir rhwng Aber a Llanfair "
   "Fechan, lle cafwyd carreg filltir o oes Hadrian yn 1883 ar fferm Rhiwiau Uchaf.", _L1)
_s("cb22-lloyd-john1211", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, p. 635: King John at Aber, 1211", *_LLOYD,
   "In July 1211 King John marched from Oswestry to the mouth of the Conwy, ‘driving Llywelyn before him into the wilds of "
   "Arllechwedd. Arrived at Aber’, he sent troops who burned Bangor and seized its bishop.",
   "Ym mis Gorffennaf 1211 aeth y Brenin John o Groesoswallt i aber Conwy, ‘gan yrru Llywelyn o’i flaen i wylltir Arllechwedd. Wedi "
   "cyrraedd Aber’, anfonodd filwyr a losgodd Fangor a dal ei hesgob.", _L2)
_s("cb22-lloyd-siwan", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 686–687: the death of Siwan", *_LLOYD,
   "Siwan died at Aber, ‘the royal seat of the commote of Arllechwedd Uchaf, now becoming a favourite residence of the princes of "
   "Gwynedd’, on 2 February 1237; her body was borne across the sands of Lafan and ferried to the Anglesey shore near the prince’s "
   "manor of Llan-faes, where Llywelyn built a house for Franciscan friars on the spot to pray for her soul.",
   "Bu farw Siwan yn Aber, ‘sedd frenhinol cwmwd Arllechwedd Uchaf, a oedd yn dod yn hoff gartref tywysogion Gwynedd’, ar 2 Chwefror "
   "1237; cludwyd ei chorff dros draeth Lafan a’i rwyfo i lan Môn ger maenor y tywysog yn Llan-faes, lle cododd Llywelyn dŷ i "
   "frodyr Ffransisgaidd ar y fan i weddïo dros ei henaid.", _L2)
_s("cb22-lloyd-dafydd", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 704–705: the death of Dafydd", *_LLOYD,
   "‘On Sunday, 25th February, 1246, David died at his court of Aber in Arllechwedd’, leaving no son or daughter by his wife Isabella; "
   "he was buried with his father at Aberconwy.",
   "‘Ddydd Sul, 25 Chwefror 1246, bu farw Dafydd yn ei lys yn Aber yn Arllechwedd’, heb adael mab na merch o’i wraig Isabella; fe’i "
   "claddwyd gyda’i dad yn Aberconwy.", _L2)
_s("cb22-brut-1237", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 325: 1237", *_BRUT,
   "‘Dame Joan, daughter of king John, and the wife of Llywelyn, son of Iorwerth, died in the month of February, at the court of "
   "Aber, and was buried in a new cemetery on the side of the strand’, consecrated by Bishop Hywel.",
   "‘Bu farw’r Arglwyddes Siwan, merch y brenin John a gwraig Llywelyn ab Iorwerth, ym mis Chwefror, yn llys Aber, a’i chladdu "
   "mewn mynwent newydd ar lan y traeth’, a gysegrwyd gan yr Esgob Hywel.", _AO + "brutytywysogiono00cara")
_s("cb22-brut-1246", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 332–333: 1246", *_BRUT,
   "‘y bu uarw Dauyd ab Llywelyn yn Aber vis Mawrth, ac y cladwyd gyt ae dat yn Aber Conwy’: Dafydd ap Llywelyn died at Aber and was "
   "buried with his father at Aberconwy; as he left no heir of his body, Owain Goch and Llywelyn, sons of his brother Gruffudd, ruled "
   "after him and divided the land between them.",
   "‘y bu uarw Dauyd ab Llywelyn yn Aber vis Mawrth, ac y cladwyd gyt ae dat yn Aber Conwy’; gan na adawodd etifedd o’i gorff, "
   "Owain Goch a Llywelyn, meibion ei frawd Gruffudd, a lywodraethodd ar ei ôl a rhannu’r wlad rhyngddynt.", _AO + "brutytywysogiono00cara")
_s("cb22-lloyd-1196", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, p. 581: the Lord Rhys’s campaign of 1196", *_LLOYD,
   "In 1196 the Lord Rhys burned Carmarthen town, then crossed the highlands of Builth with a great host and took and burned Colwyn, "
   "‘the principal fortress of Upper Elfael’; pouring across Radnor Forest he fell on Radnor, held by the house of Breos since the "
   "days of William Rufus, and utterly defeated Roger Mortimer and Hugh de Say, forty of their knights falling; then his engines "
   "forced the garrison of Painscastle in Lower Elfael to surrender.",
   "Yn 1196 llosgodd yr Arglwydd Rhys dref Caerfyrddin, yna croesi ucheldir Buallt gyda llu mawr a chipio a llosgi Colwyn, ‘prif "
   "gaer Elfael Uwch Mynydd’; gan ruthro dros Fforest Maesyfed syrthiodd ar Faesyfed, a ddelid gan dŷ Breos er dyddiau William Rufus, "
   "a threchu’n llwyr Roger Mortimer a Hugh de Say, a deugain o’u marchogion yn syrthio; yna gorfododd ei beiriannau i garsiwn "
   "Castell Paen yn Elfael Is Mynydd ildio.", _L2)
_s("cb22-lloyd-cadell", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 502–503: Cadell and the sons of Gruffudd", *_LLOYD,
   "Cadell made Carmarthen the capital of his growing realm and in 1150 carried his war into the region of Cydweli; while hunting, "
   "probably in Coed Rhath, ‘the great forest which then skirted Saundersfoot Bay’, he was set upon in 1151 by knights and longbowmen "
   "from Tenby and left for dead, but was cured; his brothers Maredudd and Rhys, using their hold on Cydweli, crossed the Loughor into "
   "Gower, and in 1153 avenged the attack on Cadell by taking Tenby.",
   "Gwnaeth Cadell Gaerfyrddin yn brifddinas ei deyrnas a oedd yn tyfu, ac yn 1150 aeth â’i ryfel i ardal Cydweli; tra oedd yn hela, "
   "yng Nghoed Rhath yn ôl pob tebyg, ‘y fforest fawr a ymylai ar Fae Saundersfoot bryd hynny’, ymosodwyd arno yn 1151 gan farchogion "
   "a saethwyr bwa hir o Ddinbych-y-pysgod a’i adael yn hanner marw, ond fe wellodd; aeth ei frodyr Maredudd a Rhys, gan ddefnyddio’u gafael ar "
   "Gydweli, dros Lwchwr i Ŵyr, ac yn 1153 dialasant am yr ymosodiad ar Gadell drwy gipio Dinbych-y-pysgod.", _L2)
_s("cb22-brut-tenby", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, pp. 181–183: Cadell hurt, Tenby taken", *_BRUT,
   "‘Cadell, son of Gruffudd, was left half dead, having been cruelly bruised by some of the men of Tenby, whilst he was hunting’; "
   "a little later ‘the sons of Rhys attacked the castle of Tenby, and by a night plot, after breaking the gate, they got possession "
   "of the castle’.",
   "Gadawyd ‘Cadell ap Gruffudd yn hanner marw, wedi ei glwyfo’n greulon gan rai o wŷr Dinbych tra oedd yn hela’; ychydig wedyn "
   "‘ymosododd meibion Rhys ar gastell Dinbych, a thrwy gynllwyn nos, wedi torri’r porth, cawsant feddiant ar y castell’.",
   _AO + "brutytywysogiono00cara")

# ---------- Aber ----------
_s("cb22-cadw-aber", "Cadw scheduled monument CN007", "Heneb gofrestredig Cadw CN007",
   "Aber Castle Mound (Pen-y-Mwd): scheduled monument full report", *_CADW,
   "A medieval motte on the south-west bank of the Afon Aber, where the narrow valley joins the coastal plain; roughly circular, about "
   "6.7 m high, 36.5 m across at the base and 16 m at the top; traces of a ditch possibly on the south; after excavation there is "
   "evidence of a possible llys in the adjoining field; the llys was the centre of princely power, and in Gwynedd alone there were 22, "
   "enclosures with halls, a kitchen, stables, a barn, a privy and kennels; scheduled 29 March 1994 as well preserved and of national "
   "importance.",
   "Mwnt canoloesol ar lan dde-orllewinol afon Aber, lle mae’r dyffryn cul yn cwrdd â gwastadedd yr arfordir; tua chrwn, tua 6.7 m o "
   "uchder, 36.5 m ar draws wrth ei droed ac 16 m ar ei ben; olion ffos efallai ar y de; wedi cloddio, mae tystiolaeth o lys posibl yn "
   "y cae drws nesaf; y llys oedd canolfan grym y tywysog, ac roedd 22 yng Ngwynedd yn unig, clostiroedd â neuaddau, cegin, stablau, "
   "ysgubor, tŷ bach a chytiau cŵn; fe’i cofrestrwyd 29 Mawrth 1994 fel heneb mewn cyflwr da o bwys cenedlaethol.", _SAM + "3316")
_s("cb22-gh-aber", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Aber Castle: Pen-y-Mwd and Ty’n-y-Mwd llys", *_GHB,
   "The mound has never been excavated and no document records its building; some give it to Hugh of Avranches and Robert of Rhuddlan "
   "in the late 11th century, others to the princes; in the 13th century Aber was one of the princes’ main residences; Leland in the "
   "16th century said part of the building still stood, and gave the name Llan Boduan for the mount; elsewhere in north Wales "
   "unfortified houses stand beside castle mounts, as at Castell Prysor, the mount giving standing and a refuge; there is debate "
   "between this site and Pen y Bryn as the place of the court.",
   "Ni chloddiwyd y domen erioed ac nid oes cofnod o’i chodi; mae rhai’n ei rhoi i Hugh o Avranches a Robert o Ruddlan ddiwedd yr "
   "11eg ganrif, eraill i’r tywysogion; yn y 13eg ganrif roedd Aber yn un o brif gartrefi’r tywysogion; dywedodd Leland yn yr 16eg "
   "ganrif fod rhan o’r adeilad yn sefyll o hyd, a rhoi’r enw Llan Boduan i’r domen; mewn mannau eraill yn y gogledd mae tai heb eu "
   "hamddiffyn yn sefyll wrth domenni, fel yng Nghastell Prysor, a’r domen yn rhoi statws a lloches; mae dadl rhwng y safle hwn a "
   "Phen y Bryn fel safle’r llys.", _GH + "86.html")
_s("cb22-pennant-aber", "Pennant, Tours in Wales, iii", "Pennant, Tours in Wales, iii", "Tours in Wales, vol. III, p. 105: Aber", *_PEN,
   "Aber, a small village at the mouth of a deep glen that runs straight a mile and a half between the mountains to a vast double "
   "cataract; at the entrance of the glen, close to the village, ‘a very large artificial mount, flat at top, and near sixty feet in "
   "diameter, widening towards the base. It was once the site of a castle belonging to Llewelyn the Great. Some foundations are yet "
   "to be seen round the summit, and in digging, traces of buildings have been discovered.’",
   "Aber, pentref bach yng ngenau glyn dwfn sy’n rhedeg yn syth filltir a hanner rhwng y mynyddoedd at raeadr ddwbl fawr; wrth "
   "fynedfa’r glyn, yn agos at y pentref, ‘twmpath gwneud mawr iawn, gwastad ar ei ben, bron trigain troedfedd ar ei draws, yn lledu "
   "tua’i droed. Bu unwaith yn safle castell a berthynai i Lywelyn Fawr. Gwelir rhai sylfeini o hyd o amgylch y copa, ac wrth gloddio "
   "cafwyd olion adeiladau.’", _AO + "toursinwales03penn")
_s("cb22-lewis-aber", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Aber", *_LEWISW,
   "Aber or Aber-gwyngregyn, 6 miles east-north-east of Bangor, ‘anciently a residence of the native princes of North Wales’; "
   "Llywelyn the Great ‘erected a strong castle here’, and when King John invaded, sent his princess, John’s daughter, to her father "
   "and won a treaty; Dafydd ab Llywelyn died at Aber about 1246 and was buried at Conwy; Llywelyn ap Gruffudd made it his principal "
   "residence, able to retire to the mountains or take ship in the bay; here he received Edward I’s summons to surrender his "
   "principality, and from here led his forces in a final effort, being slain near Builth; Dafydd, his wife and children ‘are said to "
   "have been taken in a morass near the mountain of Bere, in this parish’; the ferry to Beaumaris is four and a half miles, four of "
   "them sands that may be walked at low water; the glen runs a mile and a half to a cataract whose lower fall drops more than sixty "
   "feet in one broad sheet; the church is dedicated to St Bodfan.",
   "Aber neu Abergwyngregyn, 6 milltir i’r dwyrain-gogledd-ddwyrain o Fangor, ‘gynt yn gartref i dywysogion brodorol Gogledd Cymru’; "
   "‘cododd Llywelyn Fawr gastell cryf yma’, a phan ymosododd y Brenin John anfonodd ei dywysoges, merch John, at ei thad a chael "
   "cytundeb; bu farw Dafydd ap Llywelyn yn Aber tua 1246 a’i gladdu yng Nghonwy; gwnaeth Llywelyn ap Gruffudd hi’n brif gartref iddo, "
   "lle gallai encilio i’r mynyddoedd neu fynd ar long yn y bae; yma y cafodd wŷs Edward I i ildio’i dywysogaeth, ac oddi yma yr "
   "arweiniodd ei luoedd mewn ymdrech olaf, a’i ladd ger Llanfair-ym-Muallt; ‘dywedir i’ Ddafydd, ei wraig a’i blant ‘gael eu dal mewn "
   "cors ger mynydd y Bera, yn y plwyf hwn’; mae’r fferi i Fiwmares yn bedair milltir a hanner, pedair ohonynt yn draeth y gellir ei "
   "gerdded ar drai; rhed y glyn filltir a hanner at raeadr y mae ei chwymp isaf yn disgyn dros drigain troedfedd yn un llen lydan; "
   "cysegrwyd yr eglwys i Sant Bodfan.", _BHOW + "pp1-12")

# ---------- Aberedw ----------
_s("cb22-cadw-aberedw", "Cadw scheduled monument RD029", "Heneb gofrestredig Cadw RD029", "Aberedw Castle: scheduled monument full report", *_CADW,
   "A small rectangular masonry castle over the floodplain of the Wye, about 39 to 41 m square, which once had round towers about 6 m "
   "across at each corner; a ditch on the north, south and east, with a well-preserved east entrance and causeway; most of the west "
   "side destroyed by the railway, though the inner face of the curtain survives in parts; the east curtain stands to about 1.9 m in "
   "places, the masonry crumbling; slight traces of internal buildings; probably the successor to the nearby motte and almost "
   "certainly of c. 1284–5, as Walter Hakelutel received a licence to crenellate by 1285 after the defeat of the Welsh under "
   "Llywelyn ap Gruffudd; not recorded beyond the 14th century.",
   "Castell maen petryal bach uwchben gorlifdir Gwy, tua 39 i 41 m bob ochr, a fu unwaith â thyrau crwn tua 6 m ar draws ym mhob cornel; "
   "ffos ar y gogledd, y de a’r dwyrain, gyda mynedfa ddwyreiniol a sarn mewn cyflwr da; dinistriwyd y rhan fwyaf o’r ochr orllewinol "
   "gan y rheilffordd, er bod wyneb mewnol y llenfur ar ôl mewn mannau; saif y llenfur dwyreiniol hyd tua 1.9 m mewn mannau, a’r "
   "gwaith maen yn malurio; olion bach o adeiladau mewnol; olynydd y mwnt cyfagos yn ôl pob tebyg, ac yn sicr bron o tua 1284–5, gan "
   "i Walter Hakelutel gael trwydded i godi bylchfuriau erbyn 1285 wedi trechu’r Cymry dan Lywelyn ap Gruffudd; dim cofnod ohono wedi’r "
   "14eg ganrif.", _SAM + "1916")
_s("cb22-cadw-aberedw-motte", "Cadw scheduled monument RD117", "Heneb gofrestredig Cadw RD117", "Aberedw Castle Mound: scheduled monument full report", *_CADW,
   "Aberedw Castle Mound, also known as Hen Castell, on the summit of a rocky ridge on the north side of the gorge of the Edw: a "
   "steep-sided oval mound about 30 m across and 5.1 m high, its summit about 10 m across, with a hollow about 0.3 m deep that may "
   "hint at a stone tower; ditch and counterscarp all round except on the south-east, where the cliff of the gorge was protection "
   "enough; succeeded, probably in 1284–85, by the nearby stone castle; perhaps used later as a viewing platform for the gardens of a "
   "much later mansion.",
   "Tomen Castell Aberedw, a elwir hefyd yr Hen Gastell, ar gopa crib greigiog ar ochr ogleddol ceunant Edw: tomen hirgron serth tua "
   "30 m ar draws a 5.1 m o uchder, a’i chopa tua 10 m ar draws, gyda phant tua 0.3 m o ddyfnder a all awgrymu tŵr carreg; ffos a "
   "gwrthglawdd o’i hamgylch ond ar y de-ddwyrain, lle roedd clogwyn y ceunant yn ddigon o amddiffyn; daeth y castell carreg cyfagos "
   "yn ei lle, yn 1284–85 yn ôl pob tebyg; efallai iddi gael ei defnyddio wedyn yn llwyfan gwylio i erddi plasty llawer diweddarach.",
   _SAM + "1956")
_s("cb22-gh-aberedw", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Aberedw Castle", *_GHB,
   "Recorded in historical documents as ‘castle in Elvayl Huchmenyt’; built by Walter Hackelutel in 1284–5; a walled enclosure 39–41 m "
   "square with 6 m round towers at the angles, above the Wye floodplain scarps on the west, with a 10–15 m wide ditch on the other "
   "three sides and an east entrance by a causeway; the eastern towers at least had latrine chutes; a dismantled railway runs along "
   "the foot of the river scarp; the 1285 Close Roll entry pardons Walter Hackelutel, a knight of Edmund Mortimer, a debt of £57 ‘in "
   "consideration of his grateful service to the king and of his costs and expenses in newly erecting a house in the Welsh marches and "
   "afterwards crenellating it by the king’s licence for the security of those parts’.",
   "Fe’i cofnodir mewn dogfennau fel ‘castle in Elvayl Huchmenyt’, sef Elfael Uwch Mynydd; fe’i codwyd gan Walter Hackelutel yn "
   "1284–5; clostir â mur 39–41 m bob ochr gyda thyrau crwn 6 m ar y corneli, uwchben llethrau gorlifdir Gwy ar y gorllewin, gyda ffos "
   "10–15 m o led ar y tair ochr arall a mynedfa ddwyreiniol dros sarn; roedd gan y tyrau dwyreiniol o leiaf lithrennau tŷ bach; mae "
   "hen reilffordd yn rhedeg ar hyd troed llethr yr afon; mae cofnod Rhôl Clos 1285 yn maddau i Walter Hackelutel, un o farchogion "
   "Edmund Mortimer, ddyled o £57 ‘am ei wasanaeth diolchgar i’r brenin ac am ei gostau wrth godi tŷ o’r newydd yn y Mers Cymreig a’i "
   "fylchfurio wedyn drwy drwydded y brenin er diogelwch y parthau hynny’.", _GH + "827.html")
_s("cb22-williams-aberedw", "Williams, History of Radnorshire", "Williams, History of Radnorshire", "History of Radnorshire, p. 64: the castle of Aberedw", *_WIL,
   "‘On a narrow ridge contiguous to the junction of the rivers Edw and Wye, and about four hundred yards from the church, once stood "
   "the Castle of Aberedw’; when and by whom it was built was unknown; it was in ruins, with an earthen mount nearby on which the keep "
   "had stood; ‘This castle did certainly belong to Llewelyn, the last Prince of Wales’; a cave about six feet square with a very "
   "small entrance is called Llewelyn’s Cave, and the prince is said to have hidden in it from his enemies.",
   "‘Ar grib gul wrth gymer afonydd Edw a Gwy, tua phedwar can llath o’r eglwys, y safai Castell Aberedw gynt’; nid oedd yn hysbys "
   "pryd na chan bwy y codwyd ef; roedd yn adfail, gyda thwmpath pridd gerllaw y safai’r gorthwr arno; ‘yn sicr perthynai’r castell "
   "hwn i Lywelyn, Tywysog olaf Cymru’; gelwir ogof tua chwe throedfedd sgwâr â mynedfa fach iawn yn Ogof Llywelyn, a dywedir i’r "
   "tywysog guddio ynddi rhag ei elynion.", _AO + "historyradnorsh00willgoog")
_s("cb22-williams-colwyn", "Williams, History of Radnorshire", "Williams, History of Radnorshire", "History of Radnorshire, pp. 285–287: Aberedw", *_WIL,
   "On the bank of the Edw near the church stand the ruins of a small castle, supposed to have been built by Ralph de Baskerville; "
   "Llywelyn ap Gruffudd ‘occasionally made this castle his residence’; a circular mound nearby was, in Williams’s opinion, the "
   "residence of the native lords of the district long before the Norman invasion; a quarter of a mile from the castle is a cave cut "
   "in the rock, a square chamber six feet every way with a very narrow entrance; ‘Tradition reports that, in this cave, Llewelyn … "
   "secreted himself from the pursuit of his enemies, and waited with anxious impatience for the arrival of the expected succours from "
   "South Wales’; the parish holds two lordships, Aberedw and Porth Cadwgan.",
   "Ar lan Edw ger yr eglwys saif adfeilion castell bach, y tybir iddo gael ei godi gan Ralph de Baskerville; ‘gwnâi Llywelyn ap "
   "Gruffudd y castell hwn yn gartref iddo ar adegau’; roedd twmpath crwn gerllaw, ym marn Williams, yn gartref i arglwyddi brodorol "
   "yr ardal ymhell cyn y goresgyniad Normanaidd; chwarter milltir o’r castell mae ogof wedi’i naddu yn y graig, siambr sgwâr chwe "
   "throedfedd bob ffordd â mynedfa gul iawn; ‘Dywed traddodiad i Lywelyn guddio yn yr ogof hon rhag ei elynion, a disgwyl yn bryderus "
   "am y cymorth a ddisgwylid o’r De’; mae dwy arglwyddiaeth yn y plwyf, Aberedw a Phorth Cadwgan.", _AO + "historyradnorsh00willgoog")
_s("cb22-williams-elfael", "Williams, History of Radnorshire", "Williams, History of Radnorshire", "History of Radnorshire, p. 208: the lords of Elfael", *_WIL,
   "The lands of the Welsh lords of Elfael and Maelienydd passed away after the death of ‘the brave Madoc ab Idnerth’ and the killing "
   "of his younger son Einion Clud by Flemings and Normans in the mountains of Cardiganshire, as he returned from the festivities held "
   "at Cardigan by his father-in-law, Prince Rhys; Philip de Braose of Builth, Robert de Todeni of Clifford and Ralph de Baskerville of "
   "Eardisley then divided his estates, particularly Clyro, Boughrood, Colwyn and Aberedw; later, through Walter, Bishop of Hereford, "
   "Einion’s eldest son Walter Fychan was restored to a portion of Elfael, which stayed in his family, the Vaughans, for generations.",
   "Collwyd tiroedd arglwyddi Cymreig Elfael a Maelienydd wedi marw ‘y dewr Fadog ab Idnerth’ a lladd ei fab iau Einion Clud gan "
   "Fflemingiaid a Normaniaid ym mynyddoedd Ceredigion, wrth iddo ddychwelyd o’r gwleddoedd a gynhaliwyd yn Aberteifi gan ei dad-yng-"
   "nghyfraith, y Tywysog Rhys; yna rhannodd Philip de Braose o Fuallt, Robert de Todeni o Clifford a Ralph de Baskerville o Eardisley "
   "ei ystadau, yn enwedig Cleirwy, Bochrwyd, Colwyn ac Aberedw; yn ddiweddarach, drwy Walter, Esgob Henffordd, adferwyd Walter Fychan, "
   "mab hynaf Einion, i ran o Elfael, a arhosodd yn ei deulu, y Fychaniaid, am genedlaethau.", _AO + "historyradnorsh00willgoog")

# ---------- Aberyscir ----------
_s("cb22-cadw-aberyscir", "Cadw scheduled monument BR021", "Heneb gofrestredig Cadw BR021", "Aberyscir Castle Mound: scheduled monument full report", *_CADW,
   "A motte and ditch on a spur projecting towards the Usk, teardrop-shaped with steep sides and a flat summit about 20 m by 30 m; the "
   "south and west sides are natural, falling to the river, the north and east guarded by a ditch about 10 m wide and 5 m deep with a "
   "slight outer bank; on the south a substantial masonry wall 10 m long and 2 m wide, up to 2 m high outside, its rubble core showing, "
   "probably of the 12th or 13th century and possibly part of a shell keep or small inner ward; on it a free-standing semicircular wall "
   "about 3 m high, probably a folly mimicking a ruined tower, made when the mound was landscaped with a yew shelter belt and a path from "
   "the gardens of the Georgian house.",
   "Mwnt a ffos ar sbardun yn ymestyn tua Wysg, ar ffurf deigryn, â llethrau serth a chopa gwastad tua 20 m wrth 30 m; mae’r ochrau "
   "deheuol a gorllewinol yn naturiol, yn disgyn at yr afon, a’r gogledd a’r dwyrain dan ffos tua 10 m o led a 5 m o ddyfnder â chlawdd "
   "isel y tu allan; ar y de mur maen sylweddol 10 m o hyd a 2 m o led, hyd at 2 m o uchder y tu allan, a’i graidd rwbel yn y golwg, o’r "
   "12fed neu’r 13eg ganrif yn ôl pob tebyg, ac efallai’n rhan o orthwr cragen neu ward fewnol fach; arno mur hanner cylch annibynnol tua "
   "3 m o uchder, ffoli i ddynwared tŵr adfeiliedig yn ôl pob tebyg, a wnaed pan dirluniwyd y domen â llain gysgod o goed yw a llwybr o "
   "erddi’r tŷ Sioraidd.", _SAM + "807")
_s("cb22-gh-aberyscir", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Aberyscir Motte and Aberyscir Ringwork", *_GHB,
   "Coflein: a ditched mound about 50 m by 38 m and generally 3 m high above the Usk, with strong walling on the south-east, on which a "
   "summer house is thought to have been set; the motte stands by the parish church and must have been built as a manorial centre; "
   "close by to the north a denuded earthwork, a possible ringwork, has been suggested as a siege work of about 1217–34, though "
   "Coflein and the county record list it as a Roman practice camp.",
   "Coflein: tomen â ffos tua 50 m wrth 38 m ac fel arfer 3 m o uchder uwchben Wysg, â muriau cryf ar y de-ddwyrain, y credir i dŷ haf "
   "gael ei osod arnynt; saif y mwnt wrth eglwys y plwyf a rhaid mai fel canolfan maenor y’i codwyd; gerllaw i’r gogledd mae "
   "gwrthglawdd treuliedig, cylchfur posibl, a awgrymwyd fel gwaith gwarchae o tua 1217–34, er bod Coflein a chofnod y sir yn ei restru "
   "fel gwersyll ymarfer Rhufeinig.", _GH + "14.html")
_s("cb22-tj-aberyscir", "Jones, History of Brecknockshire, ii", "Jones, History of Brecknockshire, ii",
   "The History of the County of Brecknock, vol. II, pp. 202–204: Aberescir or Aberyscir", *_TJ,
   "Named from the fall of the Escir into the Usk; both Escir rivers rise on the Epynt hills and meet at Pontfaen, and were said to hold "
   "a red-fleshed trout like that of the Usk; the church on the western bank is St Mary’s according to Ecton, but the register of "
   "Bishop Morgan in 1497 makes the patron Cynidr; the Sarn Helen, on its way from the Gaer to Neath, joined the Via Julia and crossed "
   "the Escir a little above the church; the mesne manor, held by knight’s service under the lord of Cantref Selyf, was given by "
   "Bernard Newmarch to Sir Hugh Surdwal, ‘Sir Hugh of the gloomy or solitary vale’, ‘with the embers of Caerbannau before his eyes’; "
   "the Surdwals soon took Welsh names after the Welsh manner, and of that Welsh house was Hywel Surdwal, one of the heraldic bards, "
   "fl. 1460–1490, employed to certify the pedigree of William Herbert, first Earl of Pembroke, who left several poems; tradition puts "
   "the lord’s manor house on the site of the mansion near the Aber, by then a farmhouse, bought early in the 17th century by the "
   "Boulcots, then held by the Williamses of the Bulwark and the Wynters; the church was restored in 1860 and a vestry added in 1884; "
   "an old stone cross found at the restoration reads ‘hic jacet Richardus ap Jenkin et Cecilia uxor ejus’.",
   "Fe’i henwyd o gwymp Escir i Wysg; cyfyd y ddwy afon Escir ar fryniau Epynt a chwrdd ym Mhontfaen, a dywedid bod ynddynt frithyll "
   "coch ei gnawd fel brithyll Wysg; eglwys y Santes Fair yw’r eglwys ar y lan orllewinol yn ôl Ecton, ond mae cofrestr yr Esgob "
   "Morgan yn 1497 yn rhoi Cynidr yn nawddsant; ymunai Sarn Helen, ar ei ffordd o’r Gaer i Gastell-nedd, â’r Via Julia a chroesi Escir "
   "ychydig uwchlaw’r eglwys; rhoddwyd y faenor, a ddelid drwy wasanaeth marchog dan arglwydd Cantref Selyf, gan Bernard Newmarch i "
   "Syr Hugh Surdwal, ‘Syr Hugh y glyn tywyll neu unig’, ‘â marwor Caerbannau o flaen ei lygaid’; buan y cymerodd y Surdwaliaid "
   "enwau Cymreig yn null y Cymry, ac o’r tŷ Cymreig hwnnw roedd Hywel Swrdwal, un o’r beirdd herodrol, yn ei flodau 1460–1490, a "
   "gyflogwyd i dystio i ach William Herbert, Iarll cyntaf Penfro, ac a adawodd sawl cerdd; rhydd traddodiad dŷ maenor yr arglwydd ar "
   "safle’r plas ger yr Aber, ffermdy erbyn hynny, a brynwyd ddechrau’r 17eg ganrif gan y Boulcotiaid, ac a ddaliwyd wedyn gan "
   "Williamsiaid y Bulwark a’r Wynteriaid; adferwyd yr eglwys yn 1860 ac ychwanegu festri yn 1884; mae hen groes garreg a gafwyd adeg "
   "yr adfer yn darllen ‘hic jacet Richardus ap Jenkin et Cecilia uxor ejus’.", _AO + "historyofcountyo02jone")
_s("cb22-lewis-aberyscir", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Aberyscir", *_LEWISW,
   "Aberyscir or Aberescir, 3½ miles west-north-west of Brecknock, 117 inhabitants, on the Yscir near its meeting with the Usk; bridges "
   "Pont ar Yscir, Pont ar Frân and Aberbrân, with others in the grounds of Penpont and Abercamlais; the Brân runs along the west; the "
   "mesne lordship, held under the lords of Cantref Selyf and separated only by the Yscir from Caer Bannau, ‘once the capital of the "
   "district’, was given by Bernard Newmarch to Sir Hugh Surdwal, ‘Sir Hugh of the Solitary Vale’, whose house stood by tradition on the "
   "site of a later house near the junction of the rivers, now a farmhouse; 1,918 acres, chiefly arable; the church, which belonged to "
   "the priory of Malvern, is dedicated to St Mary or to St Cynidr, ‘beautifully situated on the western bank of the river Yscir, in "
   "the angle between that river and the Usk’; nearly opposite the church, on the eastern bank of the Yscir, is the Roman station called "
   "the Gaer, or Caer Bannau.",
   "Aberysgir neu Aberescir, 3½ milltir i’r gorllewin-gogledd-orllewin o Aberhonddu, 117 o drigolion, ar afon Ysgir ger ei chymer ag "
   "Wysg; pontydd Pont ar Ysgir, Pont ar Frân ac Aberbrân, gydag eraill yn nhiroedd Penpont ac Abercamlais; rhed y Frân ar hyd y "
   "gorllewin; rhoddwyd y faenor, a ddelid dan arglwyddi Cantref Selyf ac a wahenid gan Ysgir yn unig oddi wrth Gaer Bannau, ‘prifddinas "
   "yr ardal gynt’, gan Bernard Newmarch i Syr Hugh Surdwal, ‘Syr Hugh y Glyn Unig’, y safai ei dŷ yn ôl traddodiad ar safle tŷ "
   "diweddarach ger cymer yr afonydd, ffermdy bellach; 1,918 erw, tir âr gan mwyaf; cysegrwyd yr eglwys, a berthynai i briordy Malvern, "
   "i’r Santes Fair neu i Sant Cynidr, ‘mewn lle hardd ar lan orllewinol afon Ysgir, yn y gornel rhwng yr afon honno ac Wysg’; bron "
   "gyferbyn â’r eglwys, ar lan ddwyreiniol Ysgir, mae’r orsaf Rufeinig a elwir y Gaer, neu Gaer Bannau.", _BHOW + "pp12-25")
_s("cb22-lloyd-brycheiniog", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 397–399: Brycheiniog and the death of Rhys ap Tewdwr", *_LLOYD,
   "By 1088 Bernard of Neufmarché had begun the conquest of Brycheiniog, giving Glasbury to St Peter’s, Gloucester; Rhys ap Tewdwr, "
   "king in Deheubarth, beat the sons of Cydifor and Gruffudd ap Maredudd in 1091 at the battle of Llandudoch, ‘fought near the mouth "
   "of the Teifi’; in Easter week 1093 Rhys was killed by the Norman invaders of Brycheiniog, not far from the new castle they were "
   "building at Aberhonddu; Brut y Tywysogion says that with him ‘the kingdom of Wales was overthrown’.",
   "Erbyn 1088 roedd Bernard de Neufmarché wedi dechrau goresgyn Brycheiniog, gan roi’r Clas ar Wy i abaty Sant Pedr, Caerloyw; "
   "trechodd Rhys ap Tewdwr, brenin Deheubarth, feibion Cydifor a Gruffudd ap Maredudd yn 1091 ym mrwydr Llandudoch, ‘a ymladdwyd ger "
   "aber Teifi’; yn wythnos y Pasg 1093 lladdwyd Rhys gan oresgynwyr Normanaidd Brycheiniog, heb fod ymhell o’r castell newydd yr "
   "oeddent yn ei godi yn Aberhonddu; dywed Brut y Tywysogion i deyrnas y Brythoniaid syrthio gydag ef.", _L2)

# ---------- Albro ----------
_s("cb22-cadw-albro", "Cadw listed building 10556", "Adeilad rhestredig Cadw 10556", "Albro Castle: full report for listed buildings", *_CADW,
   "Grade II*, listed 14 April 1992; the former Cardigan Union Workhouse of 1839–40, by William Owen of Haverfordwest, probably to "
   "plans by G. Wilkinson of Oxford, architect to the Poor Law Commissioners; built for £3,250 for the poor of 25 parishes in "
   "Cardiganshire and Pembrokeshire, with some 130 inmates in the 1870s; three parallel ranges joined by a central spine, making four "
   "open-ended courtyards all overlooked by a single observation room at the centre with windows in its canted angles; two storeys of "
   "brown rubble stone with small slates and red-brick Tudor-style chimneys; the front range in blue lias ashlar with two Tudor-arched "
   "doorways and incised cross loops in its gables; at the east end of the east wing unaltered vagrant cells of 1884 with grading "
   "grilles and chutes for breaking stone; a bakehouse range roofless in 1991; ‘one of the least altered workhouses in Wales’.",
   "Gradd II*, rhestrwyd 14 Ebrill 1992; hen Wyrcws Undeb Aberteifi o 1839–40, gan William Owen o Hwlffordd, i gynlluniau G. "
   "Wilkinson o Rydychen, pensaer Comisiynwyr y Ddeddf Tlodion, yn ôl pob tebyg; fe’i codwyd am £3,250 i dlodion 25 o blwyfi yng "
   "Ngheredigion a Sir Benfro, gyda rhyw 130 o drigolion yn y 1870au; tair rhes gyfochrog wedi’u cysylltu gan asgwrn cefn canolog, gan "
   "wneud pedwar cwrt agored, pob un dan olwg un ystafell wylio yn y canol â ffenestri yn ei chorneli onglog; dau lawr o gerrig rwbel "
   "brown â llechi bach a simneiau brics coch ar ddull Tuduraidd; y rhes flaen o nadd lias glas â dau ddrws bwa Tuduraidd a "
   "chroesau wedi’u naddu yn ei thalcenni; ym mhen dwyreiniol yr adain ddwyreiniol mae celloedd crwydriaid 1884 heb eu newid, â "
   "gridiau graddio a llithrennau i dorri cerrig; rhes bopty heb do yn 1991; ‘un o’r wyrcysau lleiaf newidiedig yng Nghymru’.", _LB + "10556")
_s("cb22-wh-cardigan", "workhouses.org.uk: Cardigan", "workhouses.org.uk: Aberteifi", "The Workhouse in Cardigan, Cardiganshire", *_WH,
   "In 1785 the vestry of St Mary’s, Cardigan, drew up a plan for a workhouse, and in 1803 the parish relieved seven paupers in one; "
   "Cardigan Poor Law Union was formed on 9 May 1837, run by 33 elected Guardians for 26 parishes, population 18,990 in 1831; in 1839 "
   "the Poor Law Commissioners authorised £3,286 for a new workhouse, built in 1839–40 on a high site west of Cardigan, north of St "
   "Dogmaels, for 120 inmates, designed by William Owen of Haverfordwest on the cruciform or ‘square’ plan, with separate entrance "
   "doors for men and women and four wings from a central hub; a vagrants’ block was added in 1884; after 1904 the workhouse address "
   "was recorded for births as ‘Albro Castle’; in 1930 it became a Public Assistance Institution for the elderly, the chronic sick and "
   "vagrants; the buildings are now private homes and holiday accommodation.",
   "Yn 1785 lluniodd festri’r Santes Fair, Aberteifi, gynllun am wyrcws, ac yn 1803 rhoddodd y plwyf gymorth i saith o dlodion mewn "
   "un; ffurfiwyd Undeb Deddf y Tlodion Aberteifi ar 9 Mai 1837, dan 33 o Warcheidwaid etholedig dros 26 o blwyfi, poblogaeth 18,990 yn "
   "1831; yn 1839 caniataodd Comisiynwyr y Ddeddf Tlodion £3,286 i wyrcws newydd, a godwyd yn 1839–40 ar safle uchel i’r gorllewin o "
   "Aberteifi, i’r gogledd o Landudoch, i 120 o drigolion, wedi’i gynllunio gan William Owen o Hwlffordd ar ffurf croes neu ‘sgwâr’, "
   "gyda drysau ar wahân i ddynion a merched a phedair adain o ganolbwynt; ychwanegwyd bloc crwydriaid yn 1884; wedi 1904 cofnodwyd "
   "cyfeiriad y wyrcws ar gyfer genedigaethau fel ‘Albro Castle’; yn 1930 trodd yn Sefydliad Cymorth Cyhoeddus i’r henoed, y cleifion "
   "hirdymor a chrwydriaid; cartrefi preifat a llety gwyliau yw’r adeiladau bellach.", "https://www.workhouses.org.uk/Cardigan/")
_s("cb22-lewis-dogmaels", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: St Dogmael’s", *_LEWISW,
   "St Dogmael’s (St Dogfael), a parish in the union of Cardigan, a mile west of Cardigan, 2,478 inhabitants; in 987 the Danes plundered "
   "and burned the church; in the reign of William Rufus Rhys ap Tewdwr, then living at St Dogmael’s, met the forces of the sons of "
   "Cadifor and Gruffudd ap Maredudd near the village and totally defeated them; an abbey of the order of Tiron was founded here, the "
   "remains including part of the choir, transept and refectory; the village lies pleasantly on the banks of the Teifi, with a salmon "
   "fishery in summer and a herring fishery in autumn and winter; ‘The union workhouse is situated here.’",
   "Llandudoch (St Dogfael), plwyf yn undeb Aberteifi, milltir i’r gorllewin o Aberteifi, 2,478 o drigolion; yn 987 anrheithiodd y "
   "Daniaid a llosgi’r eglwys; yn nheyrnasiad William Rufus cyfarfu Rhys ap Tewdwr, a oedd yn byw yn Llandudoch bryd hynny, â lluoedd "
   "meibion Cadifor a Gruffudd ap Maredudd ger y pentref a’u trechu’n llwyr; sefydlwyd abaty o urdd Tiron yma, ac mae ei olion yn "
   "cynnwys rhan o’r gangell, y croes a’r ffreutur; saif y pentref yn hyfryd ar lan Teifi, gyda physgodfa eogiaid yn yr haf a "
   "physgodfa benwaig yn yr hydref a’r gaeaf; ‘Mae wyrcws yr undeb yma.’", _BHOW + "pp304-317")

# ---------- Amroth ----------
_s("cb22-cadw-amroth", "Cadw listed building 6041", "Adeilad rhestredig Cadw 6041", "Amroth Castle: full report for listed buildings", *_CADW,
   "Grade I, listed 4 December 1951; on the north side of the coast road about a third of a mile east of Amroth village; the estate also known by "
   "the traditional name Eareweare, with a feudal residence here from the early Middle Ages, mentioned by Fenton; in 1670 John Elliott "
   "of Eareweare paid tax on five hearths; extensively rebuilt in the early 18th century; a front porch with entrance stonework of "
   "probably 15th-century date and a vaulted room survive from the early house; a sketch of 1770 in J. Pridden’s tour shows the house "
   "of Miss Owen with its crenellated parapet and a large pointed first-floor opening; Colonel Ackland acquired Amroth in 1790, preserved "
   "the old porch and turned a vaulted ale cellar into a dining room, and entertained Nelson and Lady Hamilton, adding a plaque to the "
   "dining-room ceiling, a Trafalgar commemorative plaque; later owners Biddulph and Bevan; from about 1851 briefly an asylum under Dr "
   "Norton, perhaps when the chapel was added; Fussell family 1861; Lord Kylsant 1898; a farmhouse in 1930; requisitioned and "
   "maltreated in the Second World War; holiday accommodation from 1969, the grounds a caravan park; listed as a house of medieval "
   "origins with a storeyed porch and for its 18th-century development as a castellated country house.",
   "Gradd I, rhestrwyd 4 Rhagfyr 1951; ar ochr ogleddol ffordd yr arfordir tua thraean milltir i’r dwyrain o bentref Amroth; gelwid yr ystad "
   "hefyd wrth yr hen enw Eareweare, gyda chartref ffiwdal yma o’r Oesoedd Canol cynnar, a enwir gan Fenton; yn 1670 talodd John Elliott "
   "o Eareweare dreth ar bum aelwyd; ailgodwyd yn helaeth ddechrau’r 18fed ganrif; mae cyntedd blaen â gwaith carreg mynedfa o’r 15fed "
   "ganrif yn ôl pob tebyg ac ystafell gromennog ar ôl o’r tŷ cynnar; mae braslun o 1770 yn nhaith J. Pridden yn dangos tŷ Miss Owen "
   "â’i ganllaw bylchog ac agoriad pigfain mawr ar y llawr cyntaf; prynodd y Cyrnol Ackland Amroth yn 1790, cadw’r hen gyntedd a throi "
   "seler gwrw gromennog yn ystafell fwyta, a chroesawu Nelson a’r Fonesig Hamilton, gan osod plac ar nenfwd yr ystafell fwyta, plac i "
   "goffáu Trafalgar; perchnogion diweddarach Biddulph a Bevan; o tua 1851 bu’n wallgofdy am gyfnod byr dan Dr Norton, efallai pan "
   "ychwanegwyd y capel; teulu Fussell 1861; yr Arglwydd Kylsant 1898; ffermdy yn 1930; fe’i meddiannwyd a’i gam-drin yn yr Ail Ryfel "
   "Byd; llety gwyliau o 1969, a’r tiroedd yn barc carafanau; rhestrwyd fel tŷ o darddiad canoloesol â chyntedd deulawr ac am ei "
   "ddatblygiad yn y 18fed ganrif yn blasty ar ddull castell.", _LB + "6041")
_s("cb22-rcahmw-amroth", "Royal Commission, Pembrokeshire, 1925", "Comisiwn Brenhinol, Sir Benfro, 1925",
   "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII: County of Pembroke, pp. 4–7: Amroth", *_RCP,
   "The lists of Teilo’s churches in the Book of Llandaff name, in the deanery of Penfro, ‘Lann rath’ and ‘Lann cronnguern cum tribus "
   "territoriis Amrath’, which may be safely taken as Amroth; ‘the rath at Amroth is doubtless the mound … near the church’ on ground "
   "called Castle Park; Aircol Lawhir, son of Tryffin, king of Dyfed, granted Teilo the three vills; Amroth was a district of "
   "considerable importance in the period of the early Welsh church, yet it does not appear in the Taxatio of 1291; No. 13, Amroth "
   "Castle: in the field called Castle Park adjoining the churchyard a small mound traditionally believed to be the site of Earwere "
   "(later Amroth) Castle; later a small stone castle about 500 yards to the south-east, of which practically nothing remains but a "
   "much-restored gateway that may date from the early 14th century, which developed into a residence ‘of the castellated style’; the "
   "parish church is dedicated to St Elidyr, rebuilt or enlarged in 1855 and restored in 1899.",
   "Mae rhestrau eglwysi Teilo yn Llyfr Llandaf yn enwi, yn neoniaeth Penfro, ‘Lann rath’ a ‘Lann cronnguern cum tribus territoriis "
   "Amrath’, y gellir yn ddiogel eu cymryd am Amroth; ‘y rath yn Amroth yn ddiau yw’r domen … ger yr eglwys’ ar dir a elwir Castle "
   "Park; rhoddodd Aircol Lawhir fab Tryffin, brenin Dyfed, y tair tref i Teilo; roedd Amroth yn ardal o gryn bwys yng nghyfnod yr "
   "eglwys Gymreig gynnar, ond nid yw yn Nhaxatio 1291; Rhif 13, Castell Amroth: yn y cae a elwir Castle Park ger y fynwent mae tomen "
   "fach y credir yn draddodiadol mai safle castell Earwere (Amroth wedyn) ydyw; wedyn castell carreg bach tua 500 llath i’r de-"
   "ddwyrain, nad oes dim ar ôl ohono bron ond porth wedi’i adfer yn helaeth a all fod o ddechrau’r 14eg ganrif, a ddatblygodd yn gartref "
   "‘ar ddull castell’; cysegrwyd eglwys y plwyf i Sant Elidyr, a ailgodwyd neu a helaethwyd yn 1855 ac a adferwyd yn 1899.",
   _AO + "bwb_KV-186-425")
_s("cb22-fenton-amroth", "Fenton, Historical Tour", "Fenton, Historical Tour", "A Historical Tour through Pembrokeshire, pp. 471–474: Eare Wear", *_FEN,
   "After every storm great roots of trees are laid bare on the shore, some with the marks of the axe, and Coedtraeth keeps the name of "
   "the old forest now under the sea; ‘the house of Eare Wear, lately modernized into Amroth Castle’, was of the castellated style and "
   "the principal mansion of the parish; the Elliots settled there about three hundred years before; it is supposed to have been the "
   "feudal residence of one of Arnulf de Montgomery’s followers, in a chain of posts from Pembroke to Carmarthenshire: Carew, Bonville’s "
   "Court, Amroth, Pendine, Llanmilo (Castell Llwyd) and Laugharne; a manuscript note by Fenton’s great-grandfather on Leland’s ‘Marreys "
   "a faire place longing to the Eliottes’ says that Cadwgan ap Bleddyn had this castle and made it his residence in Dyfed, and held a "
   "great feast here at Christmas; that Cadell, son of Gruffudd ap Rhys, later took it as a hunting seat, and that near here, probably "
   "in the forest of Coedtraeth, the men of Tenby lay in ambush for him and wounded him; and that his brothers Maredudd and Rhys took "
   "Tenby castle the next year after a night march ‘over the sands by Eare Weare’; Captain Ackland, who bought it from a female "
   "representative of the Elliots, ‘nicely preserved the antique porch’, turned a vault-roofed ale cellar into a dining parlour, which "
   "he thought had been the castle prison, and kept gardens and fruit walls between the house and the beach; ‘It is impossible to leave "
   "Amroth without regret’.",
   "Wedi pob storm daw gwreiddiau mawr coed i’r golwg ar y traeth, rhai ag ôl bwyell arnynt, ac mae Coedtraeth yn cadw enw’r hen "
   "fforest sydd dan y môr bellach; ‘tŷ Eare Wear, a foderneiddiwyd yn ddiweddar yn Gastell Amroth’, oedd ar ddull castell a phrif "
   "blasty’r plwyf; ymsefydlodd yr Elliotiaid yno tua thri chan mlynedd cynt; tybir iddo fod yn gartref ffiwdal i un o ddilynwyr "
   "Arnulf de Montgomery, mewn cadwyn o amddiffynfeydd o Benfro i Sir Gaerfyrddin: Caeriw, Bonville’s Court, Amroth, Pentywyn, Llanmilo "
   "(Castell Llwyd) a Thalacharn; dywed nodyn llaw gan hen-hen-daid Fenton ar eiriau Leland ‘Marreys a faire place longing to the "
   "Eliottes’ fod Cadwgan ap Bleddyn wedi cael y castell hwn a’i wneud yn gartref iddo yn Nyfed, a chynnal gwledd fawr yma adeg y "
   "Nadolig; i Gadell fab Gruffudd ap Rhys ei gymryd wedyn yn llety hela, ac mai gerllaw, yn fforest Coedtraeth yn ôl pob tebyg, y bu "
   "gwŷr Dinbych-y-pysgod mewn cynllwyn amdano a’i glwyfo; ac i’w frodyr Maredudd a Rhys gipio castell Dinbych y flwyddyn wedyn wedi "
   "taith nos ‘dros y traeth heibio Eare Weare’; cadwodd y Capten Ackland, a’i prynodd gan un o ddisgynyddion benywaidd yr Elliotiaid, "
   "‘yr hen gyntedd yn ofalus’, troi seler gwrw gromennog yn barlwr bwyta, y tybiai mai carchar y castell ydoedd, a chadw gerddi a "
   "muriau ffrwythau rhwng y tŷ a’r traeth; ‘Mae’n amhosibl gadael Amroth heb hiraeth’.", _AO + "b22013179")
_s("cb22-lewis-amroth", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Amroath", *_LEWISW,
   "Amroath (Ambroth, or Amroth), a parish in the union and hundred of Narberth, 7 miles south-east of Narberth, 779 inhabitants, on "
   "the western shore of Carmarthen Bay; coal of a fine quality burning without smoke, much in request for drying malt and hops, "
   "shipped from Wiseman’s Bridge; salmon, cod and flat-fish for the market at Tenby, five miles off; the church of St Elidyr, ‘an "
   "ancient structure … with a lofty square embattled tower’; Amroath Castle, ‘originally either the residence of Cadwgan ab Bleddyn, "
   "Prince of Powys, or the site of his palace, and subsequently the seat of the family of Elliot, at which period it was called Eare "
   "Weare, has been modernised into a marine castellated mansion’; ‘according to some writers’ Cadwgan gave a sumptuous banquet here "
   "to the neighbouring chiefs.",
   "Amroth (Ambroth), plwyf yn undeb a chantref Arberth, 7 milltir i’r de-ddwyrain o Arberth, 779 o drigolion, ar lan orllewinol Bae "
   "Caerfyrddin; glo o ansawdd da sy’n llosgi heb fwg, y mae galw mawr amdano i sychu brag a hopys, a gludid o Wiseman’s Bridge; eogiaid, "
   "penfras a lledod i farchnad Dinbych-y-pysgod, bum milltir i ffwrdd; eglwys Sant Elidyr, ‘adeilad hynafol … â thŵr sgwâr uchel "
   "bylchog’; Castell Amroth, ‘yn wreiddiol naill ai’n gartref i Gadwgan ap Bleddyn, Tywysog Powys, neu’n safle ei lys, ac wedyn yn "
   "gartref i deulu Elliot, pan elwid ef yn Eare Weare, a foderneiddiwyd yn blasty glan môr ar ddull castell’; ‘yn ôl rhai awduron’ "
   "rhoddodd Cadwgan wledd foethus yma i’r arglwyddi cyfagos.", _BHOW + "pp25-52")
_s("cb22-gh-amroth", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Amroth Castle and Amroth Castle Park", *_GHB,
   "Amroth Castle Park, also called Little Castle Park: a low circular earthwork about 30 m across and 1 m high, with an outer ditch "
   "best kept on the west, at the top of a steep wooded slope, on land owned by the National Trust; the Royal Commission thought old "
   "coal workings made its identification as a castle mound suspect, while the Ordnance Survey held that its ditch and lack of a ramp "
   "made a coal-working origin doubtful; a sounding in 1965 found no distinctive colliery waste; of Amroth Castle itself, D. J. C. King "
   "called it ‘an unfortified house with a mildly imposing porch’, and the evidence for a medieval castle on the site remains slight.",
   "Amroth Castle Park, a elwir hefyd Little Castle Park: gwrthglawdd crwn isel tua 30 m ar draws ac 1 m o uchder, â ffos allanol sydd "
   "orau ar y gorllewin, ar ben llethr goediog serth, ar dir sy’n eiddo i’r Ymddiriedolaeth Genedlaethol; tybiai’r Comisiwn Brenhinol "
   "fod hen weithfeydd glo yn gwneud ei adnabod fel tomen castell yn amheus, ond barnai’r Arolwg Ordnans fod ei ffos a’r diffyg ramp "
   "yn gwneud tarddiad o waith glo yn annhebygol; ni chafwyd gwastraff glofa amlwg wrth dyllu yn 1965; am Gastell Amroth ei hun, "
   "galwodd D. J. C. King ef yn ‘dŷ heb amddiffynfeydd â chyntedd go urddasol’, ac mae’r dystiolaeth am gastell canoloesol ar y safle "
   "yn dal yn denau.", _GH + "769.html")
_s("cb22-brut-1106", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 83: Cadwgan’s feast", *_BRUT,
   "‘Cadwgan, son of Bleddyn, prepared a feast for the chieftains of his country; and he invited to the feast, which he made, his son "
   "Owain from Powys. And that feast he made at Christmas in honour of God.’",
   "‘Paratôdd Cadwgan ap Bleddyn wledd i benaethiaid ei wlad; a gwahoddodd i’r wledd a wnaeth ei fab Owain o Bowys. A’r wledd honno a "
   "wnaeth adeg y Nadolig er anrhydedd i Dduw.’", _AO + "brutytywysogiono00cara")

# ---------- Banc y Betws ----------
_s("cb22-cadw-bettws", "Cadw scheduled monument CM124", "Heneb gofrestredig Cadw CM124", "Banc y Bettws Castle Mound: scheduled monument full report", *_CADW,
   "The remains of a medieval motte and ditch in the community of Llangyndeyrn, scheduled on 5 July 1951; ‘Banc y Bettws Castle Mound "
   "measures 20ft high and is saucer shaped, 60ft from lip to lip’; well preserved and of national importance for its potential to "
   "add to knowledge of medieval defence.",
   "Olion mwnt a ffos canoloesol yng nghymuned Llangyndeyrn, a gofrestrwyd ar 5 Gorffennaf 1951; ‘mae Tomen Castell Banc y Betws yn 20 "
   "troedfedd o uchder ac ar ffurf soser, 60 troedfedd o ymyl i ymyl’; mewn cyflwr da ac o bwys cenedlaethol am y gall ychwanegu at "
   "ein gwybodaeth am amddiffyn yn yr Oesoedd Canol.", _SAM + "2130")
_s("cb22-gh-bettws", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Banc y Bettws, Llangyndeyrn", *_GHB,
   "Also recorded as Banc y Betws, near Tygwyn; Coflein: a ring motte damaged by quarrying, an oval flat-topped mound about 40 m east to "
   "west by 35 m and about 9 m high, ditched, without signs of further works; Dyfed Archaeological Trust (1983): in good condition "
   "apart from the eastern face, quarried about thirty years before; a ditch about 15 feet wide and at most 6 feet deep still surrounds "
   "it, though on the north it has been filled and taken into the field; in 1985 it was covered by large trees and showed no sign of "
   "recent disturbance.",
   "Fe’i cofnodir hefyd fel Banc y Betws, ger Tŷ-gwyn; Coflein: mwnt cylch a ddifrodwyd gan chwarel, tomen hirgron â phen gwastad tua "
   "40 m o’r dwyrain i’r gorllewin wrth 35 m a thua 9 m o uchder, â ffos, heb arwydd o waith pellach; Ymddiriedolaeth Archaeolegol "
   "Dyfed (1983): mewn cyflwr da ar wahân i’r wyneb dwyreiniol, a chwarelwyd tua deng mlynedd ar hugain cynt; mae ffos tua 15 troedfedd "
   "o led a hyd at 6 troedfedd o ddyfnder o’i hamgylch o hyd, er iddi gael ei llenwi ar y gogledd a’i chymryd i’r cae; yn 1985 roedd "
   "coed mawr drosti, heb arwydd o aflonyddu diweddar.", _GH + "185.html")
_s("cb22-gh-domen", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Castell y Domen, Llangyndeyrn", *_GHB,
   "Also known as Pont Antwn; Coflein: a steep-sided flat-topped mound about 30 m across, rising about 5.5 m to an oval summit 17–20 m "
   "across, set above steep slopes down to the floor of the Gwendraeth Fach valley on the north and ditched and counterscarped elsewhere, "
   "the work some 50 m across overall; a scheduled monument.",
   "Fe’i gelwir hefyd yn Bont Antwn; Coflein: tomen serth â phen gwastad tua 30 m ar draws, yn codi tua 5.5 m at gopa hirgron 17–20 m "
   "ar draws, uwchben llethrau serth i lawr at waelod dyffryn Gwendraeth Fach ar y gogledd ac â ffos a gwrthglawdd mewn mannau eraill, "
   "y gwaith tua 50 m ar draws i gyd; heneb gofrestredig.", _GH + "209.html")
_s("cb22-lewis-llangyndeyrn", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Llangendeirn", *_LEWISW,
   "Llangendeirn (Llan-gyndeyrn), a parish in the hundred of Kidwelly, 5 miles south-east of Carmarthen, 2,624 inhabitants; named from "
   "Cyndeyrn, a Welsh saint, whose festival is 25 July; ‘thought to have been anciently the residence either of some of the native "
   "princes of South Wales, or of some chieftain of distinction’, and the remains of an old mansion called Hên Blâs, ‘the old hall’, "  # chieftain-ok (quote)
   "turned into a stable, seem to confirm it; coal, iron and limestone, with a ridge of excellent limestone and fine black and speckled "
   "marble sent to Bristol; a fair on 5 August; the church of St Cyndeyrn, ‘spacious and plain’, with one of the finest churchyards in "
   "the country; Glyn Abbey, a private house, thought to stand on the site of an ancient religious house.",
   "Llangyndeyrn, plwyf yng nghantref Cydweli, 5 milltir i’r de-ddwyrain o Gaerfyrddin, 2,624 o drigolion; fe’i henwyd ar ôl Cyndeyrn, "
   "sant Cymreig, y mae ei ŵyl ar 25 Gorffennaf; ‘tybir iddo fod gynt yn gartref naill ai i rai o dywysogion brodorol y De neu i "
   "bennaeth o fri’, ac mae olion hen blasty a elwir yr Hen Blas, a droes yn stabl, fel petaent yn cadarnhau hynny; glo, haearn a "
   "chalchfaen, gyda chrib o galchfaen rhagorol a marmor du a brith cain a anfonid i Fryste; ffair ar 5 Awst; eglwys Sant Cyndeyrn, "
   "‘helaeth a phlaen’, ag un o fynwentydd harddaf y wlad; Glyn Abbey, tŷ preifat, y tybir ei fod ar safle hen dŷ crefydd.", _BHOW + "pp24-36")
_s("cb22-lloyd-cydweli", "Lloyd, History of Wales, i", "Lloyd, History of Wales, i", "Vol. I, p. 269: the commotes of Cydweli, Carnwyllion and Gŵyr", *_LLOYD,
   "The third cantref of Ystrad Tywi was called Cantref Eginog in the lists, but men knew it only by its three commotes, Cydweli, "
   "Carnwyllion and Gŵyr; Carnwyllion was probably carved out of Cydweli, which kept the name of the western half of the land between "
   "the Tywi and the Llwchwr; ‘the land of Cadwal’ bordered the Tywi, ‘dipping in gentle curves to its broad and sandy estuary’.",
   "Gelwid trydydd cantref Ystrad Tywi yn Gantref Eginog yn y rhestrau, ond dim ond wrth ei dri chwmwd yr adwaenid ef, Cydweli, "
   "Carnwyllion a Gŵyr; mae’n debyg i Garnwyllion gael ei dorri o Gydweli, a gadwodd enw hanner gorllewinol y wlad rhwng Tywi a "
   "Llwchwr; ffiniai ‘gwlad Cadwal’ â Thywi, ‘gan ddisgyn mewn troeon esmwyth at ei aber eang a thywodlyd’.", _L1)
_s("cb22-lloyd-kidwelly", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 428–430: Kidwelly castle and borough", *_LLOYD,
   "After 1106 the king gave the commote of Cydweli to Bishop Roger of Salisbury, justiciar of the realm, who built a castle ‘at the "
   "spot where the Lesser Gwendraeth falls into the sea’ to guard the road to Carmarthen; a borough grew round it, settled with "
   "Norman, English and Flemish townsmen, who before 1115 had their own church of St Mary.",
   "Wedi 1106 rhoddodd y brenin gwmwd Cydweli i’r Esgob Roger o Salisbury, ustus y deyrnas, a gododd gastell ‘yn y fan lle mae "
   "Gwendraeth Fach yn llifo i’r môr’ i warchod y ffordd i Gaerfyrddin; tyfodd bwrdeistref o’i amgylch, a Normaniaid, Saeson a "
   "Fflemingiaid ynddi, a chanddynt cyn 1115 eu heglwys eu hunain, y Santes Fair.", _L2)
_s("cb22-lloyd-gwenllian", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, p. 470: Gwenllian, 1136", *_LLOYD,
   "While Gruffudd ap Rhys went to Gwynedd to seek help, ‘his wife Gwenllian, who was a daughter of the king of Gwynedd, took the field "
   "against the foreigner and marched against the castle and town of Kidwelly’; a little north of the town she was met by Maurice of "
   "London and was slain with her young son Morgan, and Maelgwn was taken; ‘patriotism has lovingly preserved her memory in the name, "
   "still borne by the battlefield, of Maes Gwenllian’.",
   "Tra aeth Gruffudd ap Rhys i Wynedd i geisio cymorth, ‘aeth ei wraig Gwenllian, merch brenin Gwynedd, i’r maes yn erbyn yr estron "
   "a gorymdeithio yn erbyn castell a thref Cydweli’; ychydig i’r gogledd o’r dref daeth Maurice de Londres i’w chwrdd, a lladdwyd hi "
   "gyda’i mab ifanc Morgan, a daliwyd Maelgwn; ‘mae gwladgarwch wedi cadw’i chof yn annwyl yn yr enw sydd gan faes y frwydr o hyd, "
   "Maes Gwenllian’.", _L2)
_s("cb22-lloyd-1190", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, p. 576: the Lord Rhys at Kidwelly, 1190", *_LLOYD,
   "In 1190 the Lord Rhys ‘strengthened his hold upon the region of Cydweli, which he had already taken from its Norman lord, William "
   "of London, by rebuilding the ruined fortress which was its centre’.",
   "Yn 1190 ‘cryfhaodd’ yr Arglwydd Rhys ‘ei afael ar ardal Cydweli, yr oedd eisoes wedi’i chipio oddi ar ei harglwydd Normanaidd, "
   "William de Londres, drwy ailgodi’r gaer adfeiliedig a oedd yn ganolbwynt iddi’.", _L2)
_s("cb22-lloyd-1216", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, p. 649: the division of Deheubarth at Aberdyfi, 1216", *_LLOYD,
   "In the division of Deheubarth made under Llywelyn the Great, Rhys Gryg was given Cantref Mawr and Cantref Bychan, ‘and therewith "
   "Cydweli and Carnwyllion’.",
   "Yn y rhaniad o Ddeheubarth a wnaed dan Lywelyn Fawr, cafodd Rhys Gryg y Cantref Mawr a’r Cantref Bychan, ‘a chyda hwy Gydweli a "
   "Charnwyllion’.", _L2)

# ---------- Barland ----------
_s("cb22-cadw-barland", "Cadw scheduled monument RD143", "Heneb gofrestredig Cadw RD143", "Barland Motte and Bailey: scheduled monument full report", *_CADW,
   "Scheduled 22 March 1989, in the community of Old Radnor; a well-preserved oval mound in the south-east corner of a roughly "
   "rectangular bailey, above a steep valley to the south-east; the mound about 3 m high and 25 m by 23 m, with a flattish summit about "
   "12 m by 6 m; the bailey about 50 m east to west by 60 m, defined by a low earthwork on the north-west, a gully on the north and "
   "natural scarps elsewhere; likely to hold evidence of its date, building and use.",
   "Cofrestrwyd 22 Mawrth 1989, yng nghymuned Pencraig; tomen hirgron mewn cyflwr da yng nghornel dde-ddwyreiniol beili tua phetryal, "
   "uwchben dyffryn serth i’r de-ddwyrain; y domen tua 3 m o uchder a 25 m wrth 23 m, â chopa go wastad tua 12 m wrth 6 m; y beili tua "
   "50 m o’r dwyrain i’r gorllewin wrth 60 m, wedi’i ddiffinio gan wrthglawdd isel ar y gogledd-orllewin, ceunant ar y gogledd a "
   "llethrau naturiol mewn mannau eraill; mae’n debyg o gadw tystiolaeth o’i ddyddiad, ei adeiladu a’i ddefnydd.", _SAM + "2613")
_s("cb22-gh-barland", "Gatehouse gazetteer", "Gasetïr Gatehouse", "Barland Motte", *_GHB,
   "Coflein: a mound 23–26 m across and 3.2 m high on the south edge of an enclosure about 50 m square, defined by scarps on the east and "
   "south, a ditch about 13 m wide on the north and a stepped bank on the north-west, which with the mound may represent tumbled "
   "buildings; the county record: motte 5 m high, bailey to the north with a bank 1.5 m high; Paul Remfry wrote that the ‘motte’ is "
   "the remains of a collapsed rectangular tower of a hunting-lodge type of castle, possibly of masonry from the start.",
   "Coflein: tomen 23–26 m ar draws a 3.2 m o uchder ar ymyl ddeheuol clostir tua 50 m wrth 50 m, wedi’i ddiffinio gan lethrau ar y "
   "dwyrain a’r de, ffos tua 13 m o led ar y gogledd a chlawdd grisiog ar y gogledd-orllewin, a all, gyda’r domen, fod yn olion "
   "adeiladau wedi cwympo; cofnod y sir: mwnt 5 m o uchder, beili i’r gogledd â chlawdd 1.5 m o uchder; ysgrifennodd Paul Remfry mai "
   "olion tŵr petryal wedi cwympo yw’r ‘mwnt’, o gastell tebyg i borthdy hela, o garreg o’r dechrau efallai.", _GH + "832.html")
_s("cb22-williams-oldradnor", "Williams, History of Radnorshire", "Williams, History of Radnorshire", "History of Radnorshire, pp. 138–141: Old Radnor", *_WIL,
   "Old Radnor is called in Welsh Maesyfed Hen or Pen-y-graig, from its church and palace on the summit of a high rock; a very extensive "
   "parish of townships including Bareland and Burfa, Ednol, Evenjobb and Newcastle, Harpton and Wolfpits, Kinnerton and Salford, Old "
   "Radnor and Burlingjobb, Walton and Womaston; seven manors, one of them Bareland and Burfa; Burfa ‘remained a British post for some "
   "time after’ the coming of the English; south of the churchyard a round area in a deep moat was the base of the keep of a castle "
   "or palace, and foundations of buildings have often been dug up there; in Domesday Book Radnor is described as ‘Wasta’.",
   "Gelwir Pencraig yn Gymraeg yn Faesyfed Hen neu Ben-y-graig, o’i heglwys a’i llys ar ben craig uchel; plwyf eang iawn o drefgorddau "
   "gan gynnwys Bareland a Burfa, Ednol, Evenjobb a Newcastle, Harpton a Wolfpits, Kinnerton a Salford, Pencraig a Burlingjobb, Walton "
   "a Womaston; saith maenor, ac un ohonynt yn Bareland a Burfa; ‘arhosodd Burfa yn amddiffynfa Frythonig am beth amser wedyn’ wedi i’r "
   "Saeson ddod; i’r de o’r fynwent roedd llecyn crwn mewn ffos ddofn yn sail i orthwr castell neu lys, a chloddiwyd sylfeini adeiladau "
   "yno’n aml; yn Llyfr Domesday disgrifir Maesyfed fel ‘Wasta’.", _AO + "historyradnorsh00willgoog")
_s("cb22-lewis-oldradnor", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales: Radnor (Old)", *_LEWISW,
   "Radnor (Old), a parish of the townships of Ednol, Evenjob with Bareland, Kinnerton with Badland, Old Radnor, Walton and part of "
   "Harpton, 3 miles east-south-east of New Radnor, 1,744 inhabitants; called by the Welsh Pencraig, from its church on the summit of a "
   "rock; it had a castle, which Sir Richard Colt Hoare identified, ‘but not satisfactorily’, with Gerald of Wales’s ‘Cruker’; 10,069 "
   "acres, crossed by the Somergill and by the Hindwell brook from a small lake full of trout and eels; transition limestone; Harpton "
   "Court, Evenjob, Womaston and Newcastle Court; the church of St Stephen, ‘a spacious and venerable structure’ with a lofty tower of "
   "six bells, a screen of richly carved oak across nave and aisles, a font rudely carved out of a single stone and a great carved "
   "organ case; among the charities a rent-charge of £1 on a farm named Barland, bequeathed by unknown benefactors to the poor.",
   "Pencraig (Maesyfed Hen), plwyf o drefgorddau Ednol, Evenjob gyda Bareland, Kinnerton gyda Badland, Pencraig, Walton a rhan o "
   "Harpton, 3 milltir i’r dwyrain-de-ddwyrain o Faesyfed, 1,744 o drigolion; fe’i gelwir gan y Cymry yn Bencraig, o’i heglwys ar ben "
   "craig; roedd ganddi gastell, a gysylltodd Syr Richard Colt Hoare, ‘ond nid yn foddhaol’, â ‘Cruker’ Gerallt Gymro; 10,069 erw, a "
   "nant Somergill a nant Hindwell o lyn bach llawn brithyll a llyswennod yn ei chroesi; calchfaen; Harpton Court, Evenjob, Womaston a "
   "Newcastle Court; eglwys Sant Steffan, ‘adeilad helaeth a hybarch’ â thŵr uchel o chwe chloch, sgrin o dderw cerfiedig cain ar draws "
   "corff ac eiliau’r eglwys, bedyddfaen wedi’i naddu’n arw o un garreg ac achos organ cerfiedig mawr; ymhlith yr elusennau rhent-dâl o "
   "£1 ar fferm o’r enw Barland, a adawyd gan gymwynaswyr anhysbys i’r tlodion.", _BHOW + "pp331-345")
_s("cb22-lloyd-radnor", "Lloyd, History of Wales, ii", "Lloyd, History of Wales, ii", "Vol. II, pp. 402–403 and 566: Radnor", *_LLOYD,
   "About 1095 Philip of Briouze is found established at Radnor, ‘no longer debatable border land, but the centre of a Norman lordship’, "
   "and the lords of Radnor held Builth from the first years of Norman rule in the south; in 1188 the Lord Rhys met Archbishop Baldwin’s "
   "company as they entered South Wales at Radnor, ‘thus asserting his authority over the lords of Elfael’ and the neighbouring lands.",
   "Tua 1095 mae Philip de Breos wedi ymsefydlu ym Maesyfed, ‘nid tir y ffin a ymleddid amdano mwyach, ond canolfan arglwyddiaeth "
   "Normanaidd’, a daliai arglwyddi Maesyfed Fuallt o flynyddoedd cyntaf rheolaeth y Normaniaid yn y De; yn 1188 cyfarfu’r Arglwydd Rhys "
   "â chwmni’r Archesgob Baldwin wrth iddynt ddod i’r De ym Maesyfed, ‘gan ddangos felly ei awdurdod dros arglwyddi Elfael’ a’r tiroedd "
   "cyfagos.", _L2)


# ======================================================================
LONG["aber-castle-mound"] = dict(
    en=[
        "Pen y Mwd, the Mound, rises beside the little Afon Aber where its narrow valley opens onto the coast of Arllechwedd, between the mountains of Eryri and the Menai Strait.[[cite:cb22-cadw-aber]] It is an earthen castle mound, steep-sided and flat on top, and beside it stood one of the chief courts of the princes of Gwynedd. Here Siwan, the wife of Llywelyn the Great, died in 1237; here their son, Prince Dafydd, died in 1246; and here Llywelyn ap Gruffudd made his home in the last years of an independent Wales.[[cite:cb22-brut-1237,cb22-brut-1246,cb22-lewis-aber]]",
        "|| Stands | At Abergwyngregyn, on the south-west bank of the Afon Aber[[cite:cb22-cadw-aber]]",
        "|| Kind | An earthen castle mound (motte), never excavated[[cite:cb22-cadw-aber,cb22-gh-aber]]",
        "|| Size | About 6.7 metres high and 36.5 metres across at the foot[[cite:cb22-cadw-aber]]",
        "|| Beside it | The court (llys) of the princes of Gwynedd, found by excavation[[cite:ct-coflein-aber-llys]]",
        "|| Protected | Scheduled monument CN007[[cite:cb22-cadw-aber]]",
        "## Aber of the White Shells",
        "The full name of the village is Abergwyngregyn, the mouth of the river of white shells. J. E. Lloyd, the great historian of medieval Wales, called it ‘Aber of the White Shells’, and wrote that the royal court of the cantref of Arllechwedd stood here, ‘a favourite residence of the later rulers of Gwynedd’.[[cite:cb22-lloyd-arllechwedd]] Arllechwedd was the land east of Arfon, and Aber was the royal seat of its upper commote, Arllechwedd Uchaf.[[cite:cb22-lloyd-arllechwedd,cb22-lloyd-siwan]]",
        "The place was well chosen. The Roman road from Chester to Segontium crossed the mountains by the pass of Bwlch y Ddeufaen and came down to the coast between Aber and Llanfairfechan, where a milestone of the Emperor Hadrian’s time was found on a farm in 1883.[[cite:cb22-lloyd-road]] From the shore below the village the way to Anglesey ran over the Lafan Sands, four miles of sand that could be walked at low water, to the ferry for Beaumaris; Lloyd thought this was where much of the old traffic for Ireland crossed into Anglesey.[[cite:cb22-lewis-aber,cb22-lloyd-road]] Whoever held Aber watched both the coast road and the crossing to the island.[[cite:ct-coflein-aber]]",
        "## The Mound",
        "The mound is roughly round, about 6.7 metres high, 36.5 metres across at its foot and 16 metres across its flat top.[[cite:cb22-cadw-aber]] There may be traces of a ditch on the south side, but no sign of a bailey or of stone walls can be seen on the surface.[[cite:cb22-cadw-aber,cb22-gh-aber]] When Thomas Pennant came this way in the 1770s, he found ‘a very large artificial mount, flat at top’ at the entrance of the glen, close to the village. ‘It was once the site of a castle belonging to Llewelyn the Great,’ he wrote; some foundations could still be seen round the summit, and digging had turned up traces of buildings.[[cite:cb22-pennant-aber]] Samuel Lewis, in 1849, also wrote that Llywelyn the Great ‘erected a strong castle here’.[[cite:cb22-lewis-aber]]",
        "Who first raised the mound is not recorded. No document tells of its building, and it has never been excavated.[[cite:cb22-gh-aber]] Some writers have given it to Hugh of Avranches, Earl of Chester, and Robert of Rhuddlan, who pushed into Gwynedd late in the eleventh century; others to the princes of Gwynedd themselves.[[cite:cb22-gh-aber]] Either way, by the thirteenth century it stood at the heart of one of the princes’ main homes, and they made it their own.[[cite:cb22-gh-aber,cb22-cadw-aber]]",
        "## The Court Beside the Mound",
        "A llys was the seat of a prince’s rule in each commote. Cadw notes that in Gwynedd alone there were twenty-two of them, each an enclosure holding a hall, a kitchen, stables, a barn, a privy and kennels.[[cite:cb22-cadw-aber]] Lloyd thought that the buildings of such a court were mostly of timber, sturdier than an ordinary home but not made to last, and that this was why so little was left above ground at Aber and at Aberffraw.[[cite:cb22-lloyd-llys]]",
        "Digging has shown that the old writers were right to look here. In 1993 a small excavation in the field at the foot of the mound found the plan of a hall with a cross-wing at each end, 11.2 metres by 8 metres inside, with finds of the thirteenth and fourteenth centuries, among them medieval pottery, a bronze brooch and a coin.[[cite:ct-coflein-aber-llys,g05-bbc-aber2010]] Further digging in 2010 uncovered substantial walls and the floor plan of a high-status hall with large wings on either side.[[cite:g05-bbc-aber2010]] Elsewhere in north Wales a hall also stands beside a castle mound, as at Castell Prysor, and there the mound seems to have given the house standing and a place of refuge.[[cite:cb22-gh-aber]]",
        "## Llywelyn the Great and Siwan",
        "Aber was a favourite home of Llywelyn ab Iorwerth, Llywelyn the Great. In 1211 King John marched deep into Gwynedd, driving Llywelyn before him into the wilds of Arllechwedd, and reached Aber itself.[[cite:cb22-lloyd-john1211]] Lewis tells how the prince then sent his wife Siwan, the king’s own daughter, to her father to make peace, and she won a treaty for him.[[cite:cb22-lewis-aber]] Siwan’s skill in such work is well recorded: she treated with the English crown again and again on her husband’s behalf, and she came to be called Lady of Wales.[[cite:g2a-dwb-joan]]",
        "She died at Aber. Brut y Tywysogion says that in February 1237 ‘Dame Joan, daughter of king John, and the wife of Llywelyn, son of Iorwerth, died … at the court of Aber’.[[cite:cb22-brut-1237]] Lloyd gives the day as 2 February. Her body was borne across the Lafan Sands and ferried to the shore of Anglesey, to be buried near Llan-faes, and there Llywelyn built a house for Franciscan friars in her memory.[[cite:cb22-lloyd-siwan,g2a-dwb-joan]]",
        "## Prince Dafydd",
        "Their son, Dafydd ap Llywelyn, followed his father as prince in 1240. In 1245 King Henry III brought a great army to Degannwy, but Dafydd’s resistance forced the royal host to withdraw within a couple of months.[[cite:g2a-dwb-dafydd]] Then, on Sunday 25 February 1246, Dafydd died at his court of Aber in Arllechwedd, and he was buried beside his father at Aberconwy.[[cite:cb22-lloyd-dafydd,cb22-brut-1246,g2a-dwb-dafydd]] He left no child, and Gwynedd passed to his nephews, Owain Goch and Llywelyn, the sons of his brother Gruffudd.[[cite:cb22-brut-1246]]",
        "## Llywelyn ap Gruffudd’s Home",
        "The younger nephew, Llywelyn ap Gruffudd, became Prince of Wales, and Aber was his chief home.[[cite:cb22-lewis-aber,ct-coflein-aber]] Lewis explained why: from Aber he could fall back into the mountains of Eryri when danger came, or take ship in the bay below.[[cite:cb22-lewis-aber]] His daughter, Princess Gwenllian, was born here in June 1282, and her mother, Eleanor de Montfort, Princess of Wales, died here after the birth.[[cite:ct-coflein-aber]] It was at Aber, Lewis says, that the prince received Edward I’s demand that he give up his principality, and from here that he led his forces south in the last campaign of 1282.[[cite:cb22-lewis-aber]]",
        "When the prince had been betrayed and killed near Builth that December, his brother Dafydd ap Gruffudd fought on into 1283. Lewis records that Dafydd, with his wife and children, is said to have been taken in a marsh near the mountain of Bera, in this same parish.[[cite:cb22-lewis-aber,ct-coflein-aber]]",
        "## After the Princes",
        "The new rulers kept the court in use for a while. Repairs to it are recorded in 1289 and 1303, and its remains could still be seen early in the sixteenth century.[[cite:ct-coflein-aber-llys]] The antiquary John Leland was told that part of the building still stood in his day, and he gave the mound another name, Llan Boduan, after the parish church of St Bodfan.[[cite:cb22-gh-aber,cb22-lewis-aber]]",
        "There is another tradition too. Some have long held that the court of Llywelyn ap Gruffudd, Garth Celyn, stood a short way off, at the house called Pen y Bryn, and the question between the two sites is still debated.[[cite:cb22-gh-aber]] Garth Celyn has its own page.",
        "-> place-garthcelyn.html | Garth Celyn, the court at Abergwyngregyn",
        "## Pen y Mwd Today",
        "The mound still stands where Pennant saw it, at the mouth of the glen close to the village.[[cite:cb22-pennant-aber]] Behind it the valley runs a mile and a half between the mountains to the great double waterfall of Rhaeadr Fawr, whose lower fall drops more than sixty feet in one broad sheet.[[cite:cb22-lewis-aber,cb22-pennant-aber,g77-aber-village]] The mound is a scheduled monument, protected by law as a well-preserved part of the medieval landscape that may still hold evidence of how and when it was built.[[cite:cb22-cadw-aber]] It marks the place where the last princes of Gwynedd kept their household, between the mountains and the sea.[[cite:ct-coflein-aber-llys,cb22-lloyd-siwan]]",
        "## More to Read",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> person-siwan.html | Siwan, Lady of Wales",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-llan-faes.html | Llan-faes, where Siwan was buried",
        "-> place-aberlleiniog-castle.html | Castell Aberlleiniog, Hugh of Avranches’s castle in Anglesey",
    ],
    cy=[
        "Cyfyd Pen y Mwd wrth afon fach Aber lle mae ei dyffryn cul yn agor ar arfordir Arllechwedd, rhwng mynyddoedd Eryri a’r Fenai.[[cite:cb22-cadw-aber]] Tomen castell o bridd ydyw, â llethrau serth a phen gwastad, ac wrth ei hymyl safai un o brif lysoedd tywysogion Gwynedd. Yma y bu farw Siwan, gwraig Llywelyn Fawr, yn 1237; yma y bu farw eu mab, y Tywysog Dafydd, yn 1246; ac yma y gwnaeth Llywelyn ap Gruffudd ei gartref ym mlynyddoedd olaf Cymru annibynnol.[[cite:cb22-brut-1237,cb22-brut-1246,cb22-lewis-aber]]",
        "|| Lleoliad | Yn Abergwyngregyn, ar lan dde-orllewinol afon Aber[[cite:cb22-cadw-aber]]",
        "|| Math | Tomen castell o bridd (mwnt), na chloddiwyd erioed[[cite:cb22-cadw-aber,cb22-gh-aber]]",
        "|| Maint | Tua 6.7 metr o uchder a 36.5 metr ar draws wrth ei throed[[cite:cb22-cadw-aber]]",
        "|| Wrth ei hymyl | Llys tywysogion Gwynedd, a ganfuwyd wrth gloddio[[cite:ct-coflein-aber-llys]]",
        "|| Gwarchodaeth | Heneb gofrestredig CN007[[cite:cb22-cadw-aber]]",
        "## Aber y Cregyn Gwynion",
        "Enw llawn y pentref yw Abergwyngregyn, aber yr afon o gregyn gwynion. Galwodd J. E. Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, hi’n ‘Aber y Cregyn Gwynion’, ac ysgrifennodd mai yma y safai llys brenhinol cantref Arllechwedd, ‘hoff gartref rheolwyr diweddarach Gwynedd’.[[cite:cb22-lloyd-arllechwedd]] Arllechwedd oedd y wlad i’r dwyrain o Arfon, ac Aber oedd sedd frenhinol ei chwmwd uchaf, Arllechwedd Uchaf.[[cite:cb22-lloyd-arllechwedd,cb22-lloyd-siwan]]",
        "Dewiswyd y lle yn dda. Croesai’r ffordd Rufeinig o Gaer i Segontium y mynyddoedd drwy fwlch y Ddeufaen a disgyn i’r arfordir rhwng Aber a Llanfairfechan, lle cafwyd carreg filltir o oes yr Ymerawdwr Hadrian ar fferm yn 1883.[[cite:cb22-lloyd-road]] O’r traeth islaw’r pentref rhedai’r ffordd i Fôn dros Draeth Lafan, pedair milltir o dywod y gellid ei gerdded ar drai, at y fferi i Fiwmares; credai Lloyd mai yma y croesai llawer o’r hen drafnidiaeth i Iwerddon i mewn i Fôn.[[cite:cb22-lewis-aber,cb22-lloyd-road]] Pwy bynnag a ddaliai Aber, gwyliai ffordd yr arfordir a’r groesfan i’r ynys.[[cite:ct-coflein-aber]]",
        "## Y Domen",
        "Mae’r domen tua chrwn, tua 6.7 metr o uchder, 36.5 metr ar draws wrth ei throed ac 16 metr ar draws ei phen gwastad.[[cite:cb22-cadw-aber]] Efallai fod olion ffos ar yr ochr ddeheuol, ond ni welir arwydd o feili na muriau carreg ar yr wyneb.[[cite:cb22-cadw-aber,cb22-gh-aber]] Pan ddaeth Thomas Pennant heibio yn y 1770au, cafodd ‘dwmpath gwneud mawr iawn, gwastad ar ei ben’ wrth fynedfa’r glyn, yn agos at y pentref. ‘Bu unwaith yn safle castell a berthynai i Lywelyn Fawr,’ ysgrifennodd; gellid gweld rhai sylfeini o hyd o amgylch y copa, ac wrth gloddio cafwyd olion adeiladau.[[cite:cb22-pennant-aber]] Ysgrifennodd Samuel Lewis hefyd, yn 1849, i Lywelyn Fawr ‘godi castell cryf yma’.[[cite:cb22-lewis-aber]]",
        "Nid oes cofnod o bwy a gododd y domen gyntaf. Nid oes dogfen yn sôn am ei chodi, ac ni chloddiwyd hi erioed.[[cite:cb22-gh-aber]] Mae rhai awduron wedi’i rhoi i Hugh o Avranches, Iarll Caer, a Robert o Ruddlan, a wthiodd i mewn i Wynedd ddiwedd yr unfed ganrif ar ddeg; eraill i dywysogion Gwynedd eu hunain.[[cite:cb22-gh-aber]] Y naill ffordd neu’r llall, erbyn y drydedd ganrif ar ddeg safai yng nghanol un o brif gartrefi’r tywysogion, a gwnaethant hi’n eiddo iddynt eu hunain.[[cite:cb22-gh-aber,cb22-cadw-aber]]",
        "## Y Llys wrth y Domen",
        "Llys oedd sedd llywodraeth tywysog ym mhob cwmwd. Noda Cadw fod dau ar hugain ohonynt yng Ngwynedd yn unig, pob un yn glostir yn dal neuadd, cegin, stablau, ysgubor, tŷ bach a chytiau cŵn.[[cite:cb22-cadw-aber]] Credai Lloyd mai o bren yn bennaf yr oedd adeiladau llys o’r fath, cadarnach na chartref cyffredin ond heb eu gwneud i bara, a mai dyna pam mai cyn lleied oedd ar ôl uwchben y ddaear yn Aber ac yn Aberffraw.[[cite:cb22-lloyd-llys]]",
        "Mae cloddio wedi dangos mai iawn oedd i’r hen awduron edrych yma. Yn 1993 cafodd cloddiad bach yn y cae wrth droed y domen gynllun neuadd ag adain groes ym mhob pen, 11.2 metr wrth 8 metr y tu mewn, gyda chanfyddiadau o’r drydedd a’r bedwaredd ganrif ar ddeg, yn eu plith grochenwaith canoloesol, tlws efydd a darn arian.[[cite:ct-coflein-aber-llys,g05-bbc-aber2010]] Yn 2010 datgelodd rhagor o gloddio furiau sylweddol a chynllun llawr neuadd o statws uchel ag adenydd mawr bob ochr.[[cite:g05-bbc-aber2010]] Mewn mannau eraill yn y gogledd mae neuadd hefyd yn sefyll wrth domen castell, fel yng Nghastell Prysor, ac yno mae’n debyg i’r domen roi statws i’r tŷ a lle i lochesu.[[cite:cb22-gh-aber]]",
        "## Llywelyn Fawr a Siwan",
        "Roedd Aber yn hoff gartref i Lywelyn ab Iorwerth, Llywelyn Fawr. Yn 1211 gorymdeithiodd y Brenin John yn ddwfn i Wynedd, gan yrru Llywelyn o’i flaen i wylltir Arllechwedd, a chyrraedd Aber ei hun.[[cite:cb22-lloyd-john1211]] Dywed Lewis i’r tywysog wedyn anfon ei wraig Siwan, merch y brenin ei hun, at ei thad i wneud heddwch, ac iddi ennill cytundeb iddo.[[cite:cb22-lewis-aber]] Mae dawn Siwan yn y gwaith hwnnw wedi’i chofnodi’n dda: trafododd â choron Lloegr dro ar ôl tro ar ran ei gŵr, a daeth i’w galw’n Arglwyddes Cymru.[[cite:g2a-dwb-joan]]",
        "Yn Aber y bu hi farw. Dywed Brut y Tywysogion i ‘Siwan, merch y brenin John a gwraig Llywelyn ab Iorwerth’, farw ym mis Chwefror 1237 ‘yn llys Aber’.[[cite:cb22-brut-1237]] Rhydd Lloyd y dydd fel 2 Chwefror. Cludwyd ei chorff dros Draeth Lafan a’i rwyfo i lan Môn, i’w gladdu ger Llan-faes, ac yno cododd Llywelyn dŷ i frodyr Ffransisgaidd er cof amdani.[[cite:cb22-lloyd-siwan,g2a-dwb-joan]]",
        "## Y Tywysog Dafydd",
        "Dilynodd eu mab, Dafydd ap Llywelyn, ei dad yn dywysog yn 1240. Yn 1245 daeth y Brenin Harri III â byddin fawr i Ddegannwy, ond gorfododd gwrthsafiad Dafydd i’r llu brenhinol encilio ymhen deufis.[[cite:g2a-dwb-dafydd]] Yna, ddydd Sul 25 Chwefror 1246, bu farw Dafydd yn ei lys yn Aber yn Arllechwedd, a’i gladdu wrth ochr ei dad yn Aberconwy.[[cite:cb22-lloyd-dafydd,cb22-brut-1246,g2a-dwb-dafydd]] Ni adawodd blentyn, ac aeth Gwynedd i’w neiaint, Owain Goch a Llywelyn, meibion ei frawd Gruffudd.[[cite:cb22-brut-1246]]",
        "## Cartref Llywelyn ap Gruffudd",
        "Daeth y nai ieuengaf, Llywelyn ap Gruffudd, yn Dywysog Cymru, ac Aber oedd ei brif gartref.[[cite:cb22-lewis-aber,ct-coflein-aber]] Esboniodd Lewis pam: o Aber gallai encilio i fynyddoedd Eryri pan ddeuai perygl, neu fynd ar long yn y bae islaw.[[cite:cb22-lewis-aber]] Ganed ei ferch, y Dywysoges Gwenllian, yma ym mis Mehefin 1282, a bu farw ei mam, Elinor de Montfort, Tywysoges Cymru, yma wedi’r enedigaeth.[[cite:ct-coflein-aber]] Yn Aber, medd Lewis, y cafodd y tywysog alwad Edward I arno i ildio’i dywysogaeth, ac oddi yma yr arweiniodd ei luoedd tua’r de yn ymgyrch olaf 1282.[[cite:cb22-lewis-aber]]",
        "Wedi i’r tywysog gael ei fradychu a’i ladd ger Llanfair-ym-Muallt y mis Rhagfyr hwnnw, ymladdodd ei frawd Dafydd ap Gruffudd ymlaen i 1283. Cofnoda Lewis y dywedir i Ddafydd, gyda’i wraig a’i blant, gael ei ddal mewn cors ger mynydd y Bera, yn yr un plwyf.[[cite:cb22-lewis-aber,ct-coflein-aber]]",
        "## Wedi’r Tywysogion",
        "Cadwodd y rheolwyr newydd y llys mewn defnydd am gyfnod. Cofnodir atgyweirio arno yn 1289 a 1303, ac roedd ei olion i’w gweld o hyd ddechrau’r unfed ganrif ar bymtheg.[[cite:ct-coflein-aber-llys]] Clywodd yr hynafiaethydd John Leland fod rhan o’r adeilad yn sefyll o hyd yn ei ddydd, a rhoddodd enw arall i’r domen, Llan Boduan, ar ôl eglwys y plwyf, eglwys Sant Bodfan.[[cite:cb22-gh-aber,cb22-lewis-aber]]",
        "Mae traddodiad arall hefyd. Mae rhai wedi credu ers tro mai ychydig o’r neilltu, yn y tŷ a elwir Pen y Bryn, y safai llys Llywelyn ap Gruffudd, Garth Celyn, ac mae’r cwestiwn rhwng y ddau safle’n dal dan drafodaeth.[[cite:cb22-gh-aber]] Mae gan Garth Celyn ei dudalen ei hun.",
        "-> place-garthcelyn.html | Garth Celyn, y llys yn Abergwyngregyn",
        "## Pen y Mwd Heddiw",
        "Mae’r domen yn sefyll o hyd lle gwelodd Pennant hi, yng ngenau’r glyn yn agos at y pentref.[[cite:cb22-pennant-aber]] Y tu ôl iddi rhed y dyffryn filltir a hanner rhwng y mynyddoedd at raeadr ddwbl fawr Rhaeadr Fawr, y mae ei chwymp isaf yn disgyn dros drigain troedfedd yn un llen lydan.[[cite:cb22-lewis-aber,cb22-pennant-aber,g77-aber-village]] Mae’r domen yn heneb gofrestredig, wedi’i diogelu gan y gyfraith fel rhan dda o dirwedd yr Oesoedd Canol a all ddal tystiolaeth o hyd am sut a phryd y codwyd hi.[[cite:cb22-cadw-aber]] Mae’n nodi’r fan lle cadwai tywysogion olaf Gwynedd eu llys, rhwng y mynyddoedd a’r môr.[[cite:ct-coflein-aber-llys,cb22-lloyd-siwan]]",
        "## Rhagor i’w Ddarllen",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-siwan.html | Siwan, Arglwyddes Cymru",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-llan-faes.html | Llan-faes, lle claddwyd Siwan",
        "-> place-aberlleiniog-castle.html | Castell Aberlleiniog, castell Hugh o Avranches ym Môn",
    ])


# ======================================================================
LONG["aberedw-castle"] = dict(
    en=[
        "Aberedw stands where the little river Edw comes down through a gorge of rock to meet the Wye, a few miles below Builth.[[cite:f21a-lewis-aberedw]] Two castles stood here, one after the other: an earthen mound on the ridge above the gorge, and a small square castle of stone beside the Wye. The place is remembered above all for Llywelyn ap Gruffudd, the last prince of an independent Wales, who came to Aberedw in December 1282 looking for friends and found a trap.[[cite:cbb-tjones-builth,cb22-williams-aberedw]]",
        "|| Stands | At Aberedw, where the Edw meets the Wye, south-east of Builth[[cite:f21a-lewis-aberedw]]",
        "|| Kind | An earthen mound (Hen Gastell) and a small square stone castle[[cite:cb22-cadw-aberedw-motte,cb22-cadw-aberedw]]",
        "|| Stone castle built | About 1284–85, by Walter Hakelutel[[cite:cb22-cadw-aberedw,cb22-gh-aberedw]]",
        "|| Commote | Elfael Uwch Mynydd[[cite:cb22-gh-aberedw,f3b-lloyd1-gwy]]",
        "|| Protected | Scheduled monuments RD029 and RD117[[cite:cb22-cadw-aberedw,cb22-cadw-aberedw-motte]]",
        "## Elfael Above the Mountain",
        "Aberedw lay in Elfael, a land of grassy highlands in the south of what became Radnorshire. J. E. Lloyd wrote that the hills to the south of Aberedw divided Elfael into two commotes, Uwch Mynydd, above the mountain, and Is Mynydd, below it.[[cite:f3b-lloyd1-gwy]] Aberedw stood in the upper commote, and the old records name the stone castle simply as the ‘castle in Elvayl Huchmenyt’, the castle in Elfael Uwch Mynydd.[[cite:cb22-gh-aberedw]] The chief stronghold of that commote was Colwyn, which Lloyd called ‘the principal fortress of Upper Elfael’.[[cite:cb22-lloyd-1196]]",
        "The parish is old in faith. Its church is dedicated to Cewydd, a son of Caw, who is also the patron of Disserth nearby. Cewydd is the rain saint of Wales: in many parts of the south his day, 15 July, was called Dygwyl Gewydd, and people believed that if it rained that day, it would rain for forty days together.[[cite:g84-lbs-cewydd]] Samuel Lewis described the churchyard on the edge of a steep precipice washed by the Edw, which winds below through a narrow pass of rocks rising nearly 300 feet, bare rock and green turf among hanging woods.[[cite:f21a-lewis-aberedw]]",
        "## The Lords of Elfael",
        "Before the Normans came, Elfael was ruled by its own Welsh lords. Jonathan Williams, the historian of Radnorshire, told how their lands were lost after the death of ‘the brave Madoc ab Idnerth’ and the killing of his younger son, Einion Clud.[[cite:cb22-williams-elfael]] Einion had married a daughter of the Lord Rhys, and he was killed by Flemings and Normans in the mountains of Cardiganshire as he rode home from the great feast that Rhys had held at Cardigan.[[cite:cb22-williams-elfael]] After that, Williams wrote, three Marcher lords divided his estates between them: Philip de Braose of Builth, Robert de Todeni of Clifford and Ralph de Baskerville of Eardisley, and among those estates were Clyro, Boughrood, Colwyn and Aberedw.[[cite:cb22-williams-elfael]] Yet Einion’s line was not finished. His eldest son, Walter Fychan, was given back a part of Elfael, and it stayed with his family, the Vaughans, for many generations.[[cite:cb22-williams-elfael]]",
        "The Lord Rhys did not forget Elfael. In 1196 he crossed the high ground of Builth with a great host, took and burned Colwyn, swept over Radnor Forest to defeat Roger Mortimer and Hugh de Say at Radnor, and then made the garrison of Painscastle in Is Mynydd surrender to his siege engines.[[cite:cb22-lloyd-1196]]",
        "## Hen Gastell, the Mound",
        "The older castle is a mound called Hen Gastell, the old castle, on the top of a rocky ridge on the north side of the gorge of the Edw. It is oval and steep-sided, about 30 metres across and 5.1 metres high, with a flat top about 10 metres across.[[cite:cb22-cadw-aberedw-motte]] A ditch and an outer bank run round it, except on the south-east, where the cliff of the gorge was protection enough. A shallow hollow on the top, about 0.3 metres deep, may mark where a stone tower once stood.[[cite:cb22-cadw-aberedw-motte]]",
        "Nobody recorded who raised it. Jonathan Williams believed that a round mound near the castle had been the home of the native lords of the district long before the Normans came.[[cite:cb22-williams-colwyn]] Cadw thinks it more likely an early castle mound, which the stone castle by the Wye replaced, probably in 1284–85. Much later it may have served as a viewing platform for the gardens of a mansion.[[cite:cb22-cadw-aberedw-motte]]",
        "## The Prince at Aberedw",
        "Aberedw belongs above all to Llywelyn ap Gruffudd. Lewis wrote that the prince had a castle here, of which a piece of a tower and part of a wall stood on the bank of the Wye in his day, and Williams wrote that Llywelyn ‘occasionally made this castle his residence’.[[cite:f21a-lewis-aberedw,cb22-williams-colwyn]] Theophilus Jones, the historian of Brecknock, explained why the prince turned this way in the last weeks of 1282. In Radnorshire and Brecknockshire Llywelyn ‘had a considerable number of friends, for he was the idol of his countrymen’.[[cite:cbb-tjones-builth]]",
        "But he was betrayed. The first promises came from the Marcher lords Roger and Edmund Mortimer, the prince’s own kin. An English chronicle kept at Hagnaby in Lincolnshire says that Roger Mortimer had asked Llywelyn to come and receive the homage of himself and his men, and that Mortimer and other English lords had planned to take him and kill him by a trick.[[cite:g05-stephenson]] Jones wrote that the prince was ‘led by the promises and flattered with the hopes of assistance held out to him by some men of power in the hundred of Builth’, and so came to Aberedw, three miles below Builth, expecting to meet his friends.[[cite:cbb-tjones-builth]]",
        "He met enemies instead. A force from Herefordshire under Edmund Mortimer and John Giffard had been told his road by some of the people of the country, and it nearly closed round him.[[cite:cbb-tjones-builth]] There was snow on the ground. Welsh tradition holds that the prince had the smith of Aberedw shoe his horse with the shoes turned backwards, so that its tracks would seem to lead the other way, and that the smith, Madog Goch Min Mawr, red-haired, wide-mouthed Madog, gave the secret away.[[cite:bk-llywelyn-conquest-tjones,f21a-lewis-aberedw]]",
        "Among the rocks a quarter of a mile from the castle is a small cave cut in the rock, a chamber about six feet square with a very narrow way in, still called Llywelyn’s Cave.[[cite:cb22-williams-colwyn,cb22-williams-aberedw]] Williams wrote down what the people of the parish said of it: that in this cave Llywelyn hid from those who hunted him, and waited anxiously for the help he expected from the south.[[cite:cb22-williams-colwyn]]",
        "The help never came. The prince rode for Builth, crossed the bridge over the Wye and broke it down behind him, but the garrison of Builth castle, ‘awed by the approach of Mortimer’, refused to treat with him or support him.[[cite:cbb-tjones-builth]] Jones believed it was then that the saying began which ‘has stuck by them ever since’: Bradwyr Aberedw, Bradwyr Buallt, the traitors of Aberedw, the traitors of Builth.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] On 11 December 1282 Llywelyn was killed in the land of Builth, with only a few men about him. Who struck the blow is not known, for the accounts do not agree.[[cite:g05-stephenson,g05-coflein-irfon]]",
        "## Walter Hakelutel’s Castle",
        "When the war was over, the land of Aberedw was in the hands of Walter Hakelutel, a knight in the service of Edmund Mortimer. In 1285 the king pardoned him a debt of £57 ‘in consideration of his grateful service to the king and of his costs and expenses in newly erecting a house in the Welsh marches and afterwards crenellating it by the king’s licence’.[[cite:cb22-gh-aberedw]] That house is the stone castle by the Wye, and Cadw dates it almost certainly to 1284–85.[[cite:cb22-cadw-aberedw]] Williams believed instead that Ralph de Baskerville had built it.[[cite:cb22-williams-colwyn]]",
        "It was a small castle, about 39 to 41 metres square, with a round tower about 6 metres across at each corner. A ditch 10 to 15 metres wide guarded the north, south and east sides, and the way in was on the east, over a causeway that is still well preserved. On the west the castle stood above the steep banks of the Wye.[[cite:cb22-cadw-aberedw,cb22-gh-aberedw]] The eastern towers at least had latrine chutes, and there are slight traces of buildings inside.[[cite:cb22-gh-aberedw,cb22-cadw-aberedw]] The castle is not recorded after the fourteenth century.[[cite:cb22-cadw-aberedw]] When Williams wrote, about 1818, it was in ruins, on a narrow ridge by the meeting of the Edw and the Wye about four hundred yards from the church.[[cite:cb22-williams-aberedw]]",
        "## Aberedw Today",
        "In the nineteenth century the railway came down the valley of the Wye and ran along the foot of the river bank, and most of the west side of the castle was destroyed to make way for it, though the inner face of the curtain wall survives in places.[[cite:cb22-cadw-aberedw,cb22-gh-aberedw]] The east wall still stands to about 1.9 metres in parts, its stones crumbling.[[cite:cb22-cadw-aberedw]] Aberedw had its own station on the line, until the line was closed to passengers on 31 December 1962.[[cite:mwr-closed]]",
        "Lewis counted 345 people (from the census of 1841) in the parish in 1849, and noted that it held two lordships, Aberedw and Porth Cadwgan.[[cite:f21a-lewis-aberedw,cb22-williams-colwyn]] Its name lived on in Welsh poetry too: Lewys Glyn Cothi, who sang to the men of Elfael in the fifteenth century, names Aberedw in his poems.[[cite:pp-lgc-ce-ed2]] Both castle sites are protected as scheduled monuments.[[cite:cb22-cadw-aberedw,cb22-cadw-aberedw-motte]]",
        "## More to Read",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-builth-castle.html | Builth Castle, whose gates were shut against the prince",
        "-> place-cilmeri.html | Cilmeri, where Llywelyn fell",
        "-> place-colwyn-castle.html | Colwyn Castle, the chief fortress of Elfael Uwch Mynydd",
        "-> battle-painscastle.html | The siege of Painscastle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi",
    ],
    cy=[
        "Saif Aberedw lle daw afon fach Edw i lawr drwy geunant o graig i gwrdd â Gwy, ychydig filltiroedd islaw Llanfair-ym-Muallt.[[cite:f21a-lewis-aberedw]] Safodd dau gastell yma, y naill ar ôl y llall: tomen bridd ar y grib uwchben y ceunant, a chastell bach sgwâr o garreg wrth ymyl Gwy. Cofir y lle yn anad dim am Lywelyn ap Gruffudd, tywysog olaf Cymru annibynnol, a ddaeth i Aberedw ym mis Rhagfyr 1282 i chwilio am gyfeillion ac a gafodd fagl.[[cite:cbb-tjones-builth,cb22-williams-aberedw]]",
        "|| Saif | Yn Aberedw, lle mae Edw’n cwrdd â Gwy, i’r de-ddwyrain o Lanfair-ym-Muallt[[cite:f21a-lewis-aberedw]]",
        "|| Math | Tomen bridd (yr Hen Gastell) a chastell carreg bach sgwâr[[cite:cb22-cadw-aberedw-motte,cb22-cadw-aberedw]]",
        "|| Codi’r castell carreg | Tua 1284–85, gan Walter Hakelutel[[cite:cb22-cadw-aberedw,cb22-gh-aberedw]]",
        "|| Cwmwd | Elfael Uwch Mynydd[[cite:cb22-gh-aberedw,f3b-lloyd1-gwy]]",
        "|| Gwarchodaeth | Henebion cofrestredig RD029 ac RD117[[cite:cb22-cadw-aberedw,cb22-cadw-aberedw-motte]]",
        "## Elfael Uwch Mynydd",
        "Roedd Aberedw yn Elfael, gwlad o ucheldir glaswelltog yn ne’r hyn a ddaeth yn Sir Faesyfed. Ysgrifennodd J. E. Lloyd fod y bryniau i’r de o Aberedw yn rhannu Elfael yn ddau gwmwd, Uwch Mynydd ac Is Mynydd.[[cite:f3b-lloyd1-gwy]] Safai Aberedw yn y cwmwd uchaf, ac mae’r hen gofnodion yn enwi’r castell carreg yn syml yn ‘castle in Elvayl Huchmenyt’, y castell yn Elfael Uwch Mynydd.[[cite:cb22-gh-aberedw]] Prif gadarnle’r cwmwd hwnnw oedd Colwyn, a alwyd gan Lloyd yn ‘brif gaer Elfael Uwch Mynydd’.[[cite:cb22-lloyd-1196]]",
        "Mae ffydd y plwyf yn hen. Cysegrwyd ei eglwys i Gewydd, mab Caw, sydd hefyd yn nawddsant Diserth gerllaw. Cewydd yw sant y glaw yng Nghymru: mewn llawer rhan o’r De gelwid ei ddydd, 15 Gorffennaf, yn Ddygwyl Gewydd, a chredai pobl pe bai’n bwrw y diwrnod hwnnw y byddai’n bwrw am ddeugain diwrnod yn olynol.[[cite:g84-lbs-cewydd]] Disgrifiodd Samuel Lewis y fynwent ar ymyl dibyn serth a olchir gan Edw, sy’n ymdroelli islaw drwy fwlch cul o greigiau’n codi bron 300 troedfedd, craig noeth a thywarch werdd ymysg coedydd crog.[[cite:f21a-lewis-aberedw]]",
        "## Arglwyddi Elfael",
        "Cyn i’r Normaniaid ddod, rheolid Elfael gan ei harglwyddi Cymreig ei hun. Adroddodd Jonathan Williams, hanesydd Sir Faesyfed, sut y collwyd eu tiroedd wedi marw ‘y dewr Fadog ab Idnerth’ a lladd ei fab iau, Einion Clud.[[cite:cb22-williams-elfael]] Roedd Einion wedi priodi merch i’r Arglwydd Rhys, a lladdwyd ef gan Fflemingiaid a Normaniaid ym mynyddoedd Ceredigion wrth iddo farchogaeth adref o’r wledd fawr a gynhaliodd Rhys yn Aberteifi.[[cite:cb22-williams-elfael]] Wedi hynny, meddai Williams, rhannodd tri o arglwyddi’r Mers ei ystadau rhyngddynt: Philip de Braose o Fuallt, Robert de Todeni o Clifford a Ralph de Baskerville o Eardisley, ac ymysg yr ystadau hynny roedd Cleirwy, Bochrwyd, Colwyn ac Aberedw.[[cite:cb22-williams-elfael]] Eto nid oedd llinach Einion ar ben. Rhoddwyd rhan o Elfael yn ôl i’w fab hynaf, Walter Fychan, ac arhosodd gyda’i deulu, y Fychaniaid, am genedlaethau lawer.[[cite:cb22-williams-elfael]]",
        "Nid anghofiodd yr Arglwydd Rhys Elfael. Yn 1196 croesodd ucheldir Buallt gyda llu mawr, cipio a llosgi Colwyn, ysgubo dros Fforest Clud i drechu Roger Mortimer a Hugh de Say ym Maesyfed, ac yna gorfodi garsiwn Castell Paen yn Is Mynydd i ildio i’w beiriannau gwarchae.[[cite:cb22-lloyd-1196]]",
        "## Yr Hen Gastell, y Domen",
        "Tomen a elwir yr Hen Gastell yw’r castell hynaf, ar gopa crib greigiog ar ochr ogleddol ceunant Edw. Mae’n hirgron a serth, tua 30 metr ar draws a 5.1 metr o uchder, gyda chopa gwastad tua 10 metr ar draws.[[cite:cb22-cadw-aberedw-motte]] Rhed ffos a chlawdd allanol o’i hamgylch, ond ar y de-ddwyrain, lle roedd clogwyn y ceunant yn ddigon o amddiffyn. Gall pant bas ar y copa, tua 0.3 metr o ddyfnder, nodi lle safai tŵr carreg unwaith.[[cite:cb22-cadw-aberedw-motte]]",
        "Ni chofnododd neb pwy a’i cododd. Credai Jonathan Williams fod tomen gron ger y castell wedi bod yn gartref i arglwyddi brodorol yr ardal ymhell cyn i’r Normaniaid ddod.[[cite:cb22-williams-colwyn]] Barn Cadw yw ei bod yn fwy tebygol yn domen castell cynnar, a’r castell carreg wrth Wy wedi dod yn ei lle, yn 1284–85 yn ôl pob tebyg. Ymhell wedyn efallai iddi fod yn llwyfan gwylio i erddi plasty.[[cite:cb22-cadw-aberedw-motte]]",
        "## Y Tywysog yn Aberedw",
        "I Lywelyn ap Gruffudd y perthyn Aberedw yn anad neb. Ysgrifennodd Lewis fod gan y tywysog gastell yma, a safai darn o dŵr a rhan o fur ohono ar lan Gwy yn ei ddydd ef, ac ysgrifennodd Williams y byddai Llywelyn ‘ar adegau’n gwneud y castell hwn yn gartref iddo’.[[cite:f21a-lewis-aberedw,cb22-williams-colwyn]] Esboniodd Theophilus Jones, hanesydd Brycheiniog, pam y troes y tywysog y ffordd hon yn wythnosau olaf 1282. Yn Sir Faesyfed a Sir Frycheiniog roedd gan Lywelyn nifer sylweddol o gyfeillion, ‘oherwydd ef oedd eilun ei gydwladwyr’.[[cite:cbb-tjones-builth]]",
        "Ond fe’i bradychwyd. Daeth yr addewidion cyntaf gan arglwyddi’r Mers, Roger ac Edmund Mortimer, perthnasau’r tywysog ei hun. Dywed cronicl o Loegr a gadwyd yn Hagnaby yn Swydd Lincoln fod Roger Mortimer wedi gofyn i Lywelyn ddod i dderbyn ei wrogaeth ef a’i wŷr, a bod Mortimer ac arglwyddi eraill o Loegr wedi cynllunio i’w ddal a’i ladd drwy gast.[[cite:g05-stephenson]] Ysgrifennodd Jones fod y tywysog wedi’i ‘arwain gan addewidion a’i fwytho â gobeithion o gymorth’ gan rai o wŷr grymus cantref Buallt, ac felly y daeth i Aberedw, dair milltir islaw Llanfair-ym-Muallt, gan ddisgwyl cwrdd â’i gyfeillion.[[cite:cbb-tjones-builth]]",
        "Gelynion a gyfarfu yn hytrach. Roedd llu o Swydd Henffordd dan Edmund Mortimer a John Giffard wedi cael gwybod am ei ffordd gan rai o bobl y wlad, a bu bron iddo gau amdano.[[cite:cbb-tjones-builth]] Roedd eira ar y ddaear. Yn ôl traddodiad Cymru, cafodd y tywysog of Aberedw i bedoli ei geffyl â’r pedolau o chwith, fel yr ymddangosai fod ei olion yn arwain y ffordd arall, a bradychodd yr of, Madog Goch Min Mawr, y gyfrinach.[[cite:bk-llywelyn-conquest-tjones,f21a-lewis-aberedw]]",
        "Ymysg y creigiau chwarter milltir o’r castell mae ogof fechan wedi’i naddu yn y graig, siambr tua chwe throedfedd sgwâr â mynedfa gul iawn, a elwir hyd heddiw yn Ogof Llywelyn.[[cite:cb22-williams-colwyn,cb22-williams-aberedw]] Cofnododd Williams yr hyn a ddywedai pobl y plwyf amdani: mai yn yr ogof hon y cuddiodd Llywelyn rhag y rhai a’i hela, gan ddisgwyl yn bryderus am y cymorth a ddisgwyliai o’r De.[[cite:cb22-williams-colwyn]]",
        "Ni ddaeth y cymorth. Marchogodd y tywysog am Lanfair-ym-Muallt, croesi’r bont dros Wy a’i thorri ar ei ôl, ond gwrthododd garsiwn castell Buallt, ‘wedi eu dychryn gan ddynesiad Mortimer’, drafod ag ef na’i gefnogi.[[cite:cbb-tjones-builth]] Credai Jones mai bryd hynny y dechreuodd y dywediad sydd ‘wedi glynu wrthynt byth er hynny’: Bradwyr Aberedw, Bradwyr Buallt.[[cite:cbb-tjones-builth,bk-llywelyn-conquest-tjones]] Ar 11 Rhagfyr 1282 lladdwyd Llywelyn yng ngwlad Buallt, gydag ond ychydig o wŷr o’i amgylch. Nid yw’n hysbys pwy a drawodd yr ergyd, oherwydd nid yw’r hanesion yn cytuno.[[cite:g05-stephenson,g05-coflein-irfon]]",
        "## Castell Walter Hakelutel",
        "Wedi’r rhyfel, roedd tir Aberedw yn nwylo Walter Hakelutel, marchog yng ngwasanaeth Edmund Mortimer. Yn 1285 maddeuodd y brenin iddo ddyled o £57 ‘am ei wasanaeth diolchgar i’r brenin ac am ei gostau wrth godi tŷ o’r newydd yn y Mers Cymreig a’i fylchfurio wedyn drwy drwydded y brenin’.[[cite:cb22-gh-aberedw]] Y tŷ hwnnw yw’r castell carreg wrth Wy, ac mae Cadw yn ei ddyddio bron yn sicr i 1284–85.[[cite:cb22-cadw-aberedw]] Credai Williams, yn hytrach, mai Ralph de Baskerville a’i cododd.[[cite:cb22-williams-colwyn]]",
        "Castell bach ydoedd, tua 39 i 41 metr bob ochr, gyda thŵr crwn tua 6 metr ar draws ym mhob cornel. Gwarchodai ffos 10 i 15 metr o led yr ochrau gogleddol, deheuol a dwyreiniol, ac roedd y fynedfa ar y dwyrain, dros sarn sydd mewn cyflwr da o hyd. Ar y gorllewin safai’r castell uwchben glannau serth Gwy.[[cite:cb22-cadw-aberedw,cb22-gh-aberedw]] Roedd gan y tyrau dwyreiniol o leiaf lithrennau tŷ bach, ac mae olion bach o adeiladau y tu mewn.[[cite:cb22-gh-aberedw,cb22-cadw-aberedw]] Nid oes cofnod o’r castell wedi’r bedwaredd ganrif ar ddeg.[[cite:cb22-cadw-aberedw]] Pan ysgrifennai Williams, tua 1818, roedd yn adfail, ar grib gul wrth gymer Edw a Gwy tua phedwar can llath o’r eglwys.[[cite:cb22-williams-aberedw]]",
        "## Aberedw Heddiw",
        "Yn y bedwaredd ganrif ar bymtheg daeth y rheilffordd i lawr dyffryn Gwy a rhedeg ar hyd troed glan yr afon, a dinistriwyd y rhan fwyaf o ochr orllewinol y castell i wneud lle iddi, er bod wyneb mewnol y llenfur ar ôl mewn mannau.[[cite:cb22-cadw-aberedw,cb22-gh-aberedw]] Saif y mur dwyreiniol hyd tua 1.9 metr o hyd mewn rhannau, a’i gerrig yn malurio.[[cite:cb22-cadw-aberedw]] Roedd gan Aberedw ei gorsaf ei hun ar y lein, nes cau’r lein i deithwyr ar 31 Rhagfyr 1962.[[cite:mwr-closed]]",
        "Cyfrifodd Lewis 345 o bobl (yn ôl cyfrifiad 1841) yn y plwyf yn 1849, a nododd fod dwy arglwyddiaeth ynddo, Aberedw a Phorth Cadwgan.[[cite:f21a-lewis-aberedw,cb22-williams-colwyn]] Bu fyw ei enw ym marddoniaeth Cymru hefyd: mae Lewys Glyn Cothi, a ganai i wŷr Elfael yn y bymthegfed ganrif, yn enwi Aberedw yn ei gerddi.[[cite:pp-lgc-ce-ed2]] Gwarchodir safleoedd y ddau gastell yn henebion cofrestredig.[[cite:cb22-cadw-aberedw,cb22-cadw-aberedw-motte]]",
        "## Rhagor i’w Ddarllen",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-builth-castle.html | Castell Buallt, a gaeodd ei byrth yn erbyn y tywysog",
        "-> place-cilmeri.html | Cilmeri, lle syrthiodd Llywelyn",
        "-> place-colwyn-castle.html | Castell Colwyn, prif gaer Elfael Uwch Mynydd",
        "-> battle-painscastle.html | Gwarchae Castell Paen",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi",
    ],
)


# ======================================================================
LONG["aberyscir-castle"] = dict(
    en=[
        "Aberyscir Castle is a steep earthen mound on a spur above the Usk, beside the little church of Aberyscir, a few miles west of Brecon.[[cite:cb22-cadw-aberyscir,cb22-lewis-aberyscir]] It stands where the river Yscir runs into the Usk, and just across the Yscir lies the Roman fort of Y Gaer. It was the seat of a small manor in the heart of Brycheiniog, and the family who held it from the twelfth century became so Welsh that one of them was a bard and herald of the fifteenth century.[[cite:cb22-tj-aberyscir]]",
        "|| Stands | Beside the church of Aberyscir, about 3½ miles west-north-west of Brecon[[cite:cb22-lewis-aberyscir,cb22-gh-aberyscir]]",
        "|| Kind | An earthen castle mound (motte) and ditch, with a stretch of medieval wall[[cite:cb22-cadw-aberyscir]]",
        "|| Lordship | A manor held under the lords of Cantref Selyf[[cite:cb22-tj-aberyscir,cb22-lewis-aberyscir]]",
        "|| First lord | Sir Hugh Surdwal, given the manor by Bernard of Neufmarché[[cite:cb22-tj-aberyscir]]",
        "|| Protected | Scheduled monument BR021[[cite:cb22-cadw-aberyscir]]",
        "## Where the Yscir Meets the Usk",
        "The name tells the place: Aber Ysgir, the mouth of the Yscir. Theophilus Jones, the historian of Brecknockshire, wrote that two rivers of that name rise on the hills of Epynt and meet at Pontfaen, then run down together to fall into the Usk here. They were said to hold a trout with red flesh, like the trout of the Usk.[[cite:cb22-tj-aberyscir]] Samuel Lewis counted 117 people (from the census of 1841) in the parish in 1849, on 1,918 acres of mostly ploughed land, and named its bridges: Pont ar Yscir, Pont ar Frân and Aberbrân, with others in the grounds of Penpont and Abercamlais.[[cite:cb22-lewis-aberyscir]]",
        "The Yscir runs through the oldest story of Brycheiniog. The account of Brychan, the king from whom the land took its name, tells how a boar, a stag and a fish under the stag were seen together by the river Yscir, and how this sign foretold that Brychan would be blessed with plenty.[[cite:sp-elined-brychan,sp-cynheiddon-brychan]] J. E. Lloyd wrote that Brycheiniog was an independent kingdom from the earliest times of Welsh tradition, its kings tracing their line to Brychan, and that it kept its independence until well on in the tenth century.[[cite:f28b-lloyd1-brych]] Aberyscir lay in Cantref Selyf, one of its three cantrefs.[[cite:f28b-lloyd1-brych,cb22-tj-aberyscir]]",
        "## Y Gaer Across the River",
        "Nearly opposite the church, on the east bank of the Yscir, stands the Roman fort that Lewis called the Gaer, or Caer Bannau, ‘once the capital of the district’.[[cite:cb22-lewis-aberyscir]] It was a fort of about 2.8 hectares, held in the late first and early second centuries by a unit of some 500 horsemen. It was built first of turf and timber, and later its wall, gates and central buildings were rebuilt in stone.[[cite:g02-coflein-ygaer]] Jones wrote that the Roman road called Sarn Helen, on its way from the Gaer to Neath, crossed the Yscir a little above the church.[[cite:cb22-tj-aberyscir]] So the castle mound and the church were set at an old crossing place, where roads had met long before the Normans came.",
        "## Bernard’s Knight",
        "The Normans came into Brycheiniog in the time of William Rufus. By 1088 Bernard of Neufmarché had begun the conquest of the kingdom, and in Easter week 1093 Rhys ap Tewdwr, king in Deheubarth, was killed fighting the invaders not far from the castle they were building at Brecon. Brut y Tywysogion says that with him ‘the kingdom of Wales was overthrown’.[[cite:cb22-lloyd-brycheiniog]]",
        "Bernard shared out the land among his followers, and the manor of Aberyscir went to a knight called Sir Hugh Surdwal. It was held by knight’s service under the lord of Cantref Selyf.[[cite:cb22-tj-aberyscir,cb22-lewis-aberyscir]] Jones explained the name as ‘Sir Hugh of the gloomy or solitary vale’, and pictured him settling here ‘with the embers of Caerbannau before his eyes’, the ruined Roman fort just over the river.[[cite:cb22-tj-aberyscir]] Bernard himself named his new town after Brychan’s kingdom and not after himself, and the Welsh names of places and estates were kept.[[cite:bk-brycheiniog-holds-on-price]]",
        "## The Mound by the Church",
        "The castle stands on a spur that juts out towards the Usk. It is shaped like a teardrop, with steep sides and a flat top about 20 by 30 metres.[[cite:cb22-cadw-aberyscir]] On the south and west the ground falls away naturally to the river; on the north and east a ditch about 10 metres wide and 5 metres deep was dug, with a slight bank outside it.[[cite:cb22-cadw-aberyscir]] The Royal Commission measured the whole mound at about 50 by 38 metres, generally 3 metres high above the Usk, and since it stands right beside the parish church it must have been raised as the centre of the manor.[[cite:cb22-gh-aberyscir]]",
        "On the south side is a strong stretch of stone wall, 10 metres long and 2 metres thick, standing up to 2 metres high on the outside, with its rubble core showing. Cadw thinks it is probably of the twelfth or thirteenth century, and perhaps part of a shell keep or a small inner ward.[[cite:cb22-cadw-aberyscir]] Close by to the north is a worn-down earthwork that may be a ringwork. Some have suggested it was a siege work of about 1217 to 1234, though the Royal Commission and the county record list it as a Roman practice camp.[[cite:cb22-gh-aberyscir]]",
        "## The Surdwals Become Welsh",
        "The most striking thing in the story of Aberyscir is what happened to Sir Hugh’s family. Jones wrote that the Surdwals soon took Welsh names after the Welsh manner.[[cite:cb22-tj-aberyscir]] Out of that Welsh house came Hywel Swrdwal, one of the heraldic bards, who flourished between about 1460 and 1490. He was employed to certify the pedigree of William Herbert, first Earl of Pembroke, and he left several poems.[[cite:cb22-tj-aberyscir]] In one of them he speaks of Herbert’s early trade as a merchant, with ‘two ships trading in wines’.[[cite:rg-ev-herbert]] The family of a Norman knight had become keepers of the pedigrees and praise of the Cymry.",
        "## The Church of Cynidr",
        "The church stands on the west bank of the Yscir, in the angle between that river and the Usk; Lewis called it ‘beautifully situated’. It once belonged to the priory of Malvern.[[cite:cb22-lewis-aberyscir]] Its saint was Cynidr. Ecton named the church St Mary’s, but the register of Bishop Morgan in 1497 gives its patron as Cynidr, and the writers on the saints of Wales count Aberyscir with Llangynidr and Llanywern as churches that were first his.[[cite:cb22-tj-aberyscir,sp-eigion-cynidr]] Cynidr was a grandson of Brychan, and his chief church was Glasbury on the Wye, where he lies buried.[[cite:f28b-lloyd1-brych,sp-eigion-cynidr]] The cults of Brychan’s family, Cynog, Cynidr and Eluned among them, lived on under the Norman lords.[[cite:bk-brycheiniog-holds-on-price]]",
        "The church was restored in 1860, and a vestry was added in 1884. During the restoration an old stone cross was found, carved with the words ‘hic jacet Richardus ap Jenkin et Cecilia uxor ejus’, here lies Richard ap Jenkin and Cecilia his wife.[[cite:cb22-tj-aberyscir]]",
        "## The Manor House",
        "The lords of the manor did not stay on the mound. Tradition placed their house near the meeting of the rivers, on the site of the later mansion, which had become a farmhouse by Jones’s day.[[cite:cb22-tj-aberyscir,cb22-lewis-aberyscir]] Early in the seventeenth century it was bought by the Boulcots, and later it was held by the Williamses of the Bulwark and then by the Wynters.[[cite:cb22-tj-aberyscir]]",
        "When the Georgian house was built, the old mound was taken into its gardens. A belt of yew trees was planted as shelter, a path led up from the gardens, and a free-standing half-round wall about 3 metres high was built on the medieval wall, probably as a folly made to look like a ruined tower.[[cite:cb22-cadw-aberyscir]] The Royal Commission thought a summer house had stood on the strong walling on the south-east.[[cite:cb22-gh-aberyscir]]",
        "## Aberyscir Today",
        "The mound, its ditch and its wall are protected as a scheduled monument.[[cite:cb22-cadw-aberyscir]] Standing by the church, a visitor can see in one view the whole story of the place: the Yscir coming down from Epynt, the mound of the Norman manor, the church of a grandson of Brychan, and across the water the fort of the Romans.[[cite:cb22-lewis-aberyscir,cb22-tj-aberyscir]]",
        "## More to Read",
        "-> place-ygaer.html | Y Gaer, the Roman fort across the Yscir",
        "-> place-brecon-castle.html | Brecon Castle, Bernard of Neufmarché’s stronghold",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
        "-> person-brychan.html | Brychan, king of Brycheiniog",
        "-> person-william-herbert.html | William Herbert, Earl of Pembroke",
        "-> place-bronllys-castle.html | Bronllys Castle, seat of the lords of Cantref Selyf",
    ],
    cy=[
        "Tomen bridd serth ar drwyn o dir uwchben Wysg yw Castell Aberysgir, wrth ymyl eglwys fach Aberysgir, ychydig filltiroedd i’r gorllewin o Aberhonddu.[[cite:cb22-cadw-aberyscir,cb22-lewis-aberyscir]] Saif lle mae afon Ysgir yn llifo i Wysg, ac yr ochr draw i Ysgir mae caer Rufeinig Y Gaer. Hi oedd canolfan maenor fach yng nghanol Brycheiniog, a daeth y teulu a’i daliai o’r ddeuddegfed ganrif mor Gymreig nes bod un ohonynt yn fardd ac yn herodr yn y bymthegfed ganrif.[[cite:cb22-tj-aberyscir]]",
        "|| Saif | Wrth eglwys Aberysgir, tua 3½ milltir i’r gorllewin-gogledd-orllewin o Aberhonddu[[cite:cb22-lewis-aberyscir,cb22-gh-aberyscir]]",
        "|| Math | Tomen castell bridd (mwnt) a ffos, gyda darn o fur canoloesol[[cite:cb22-cadw-aberyscir]]",
        "|| Arglwyddiaeth | Maenor a ddelid dan arglwyddi Cantref Selyf[[cite:cb22-tj-aberyscir,cb22-lewis-aberyscir]]",
        "|| Arglwydd cyntaf | Syr Hugh Surdwal, a gafodd y faenor gan Bernard de Neufmarché[[cite:cb22-tj-aberyscir]]",
        "|| Gwarchodaeth | Heneb gofrestredig BR021[[cite:cb22-cadw-aberyscir]]",
        "## Lle mae Ysgir yn Cwrdd ag Wysg",
        "Mae’r enw’n dweud y lle: Aber Ysgir, aber afon Ysgir. Ysgrifennodd Theophilus Jones, hanesydd Sir Frycheiniog, fod dwy afon o’r enw hwnnw’n codi ar fryniau Epynt ac yn cwrdd ym Mhontfaen, ac yna’n rhedeg i lawr gyda’i gilydd i ddisgyn i Wysg yma. Dywedid bod ynddynt frithyll â chig coch, fel brithyll Wysg.[[cite:cb22-tj-aberyscir]] Cyfrifodd Samuel Lewis 117 o bobl (yn ôl cyfrifiad 1841) yn y plwyf yn 1849, ar 1,918 erw o dir âr gan mwyaf, ac enwodd ei bontydd: Pont ar Ysgir, Pont ar Frân ac Aberbrân, gydag eraill yn nhiroedd Penpont ac Abercamlais.[[cite:cb22-lewis-aberyscir]]",
        "Rhed afon Ysgir drwy hanes hynaf Brycheiniog. Mae hanes Brychan, y brenin y cafodd y wlad ei henw ganddo, yn adrodd sut y gwelwyd baedd, carw a physgodyn dan y carw gyda’i gilydd wrth afon Ysgir, a sut y rhagfynegodd yr arwydd hwn y câi Brychan ei fendithio â digonedd.[[cite:sp-elined-brychan,sp-cynheiddon-brychan]] Ysgrifennodd J. E. Lloyd fod Brycheiniog yn deyrnas annibynnol o gyfnod cynharaf traddodiad Cymru, a’i brenhinoedd yn olrhain eu llinach i Frychan, ac iddi gadw ei hannibyniaeth hyd yn hwyr yn y ddegfed ganrif.[[cite:f28b-lloyd1-brych]] Gorweddai Aberysgir yng Nghantref Selyf, un o’i thri chantref.[[cite:f28b-lloyd1-brych,cb22-tj-aberyscir]]",
        "## Y Gaer Dros yr Afon",
        "Bron gyferbyn â’r eglwys, ar lan ddwyreiniol Ysgir, saif y gaer Rufeinig a alwodd Lewis yn Gaer, neu Gaer Bannau, ‘prifddinas yr ardal unwaith’.[[cite:cb22-lewis-aberyscir]] Caer o tua 2.8 hectar ydoedd, a ddelid ddiwedd y ganrif gyntaf a dechrau’r ail gan uned o ryw 500 o wŷr meirch. Fe’i codwyd gyntaf o dywarch a phren, ac yn ddiweddarach ailgodwyd ei mur, ei phyrth a’i hadeiladau canol o garreg.[[cite:g02-coflein-ygaer]] Ysgrifennodd Jones fod y ffordd Rufeinig a elwir Sarn Helen, ar ei ffordd o’r Gaer i Gastell-nedd, yn croesi Ysgir ychydig uwchlaw’r eglwys.[[cite:cb22-tj-aberyscir]] Felly gosodwyd y domen a’r eglwys mewn hen fan croesi, lle bu ffyrdd yn cwrdd ymhell cyn i’r Normaniaid ddod.",
        "## Marchog Bernard",
        "Daeth y Normaniaid i Frycheiniog yn amser William Rufus. Erbyn 1088 roedd Bernard de Neufmarché wedi dechrau goresgyn y deyrnas, ac yn wythnos y Pasg 1093 lladdwyd Rhys ap Tewdwr, brenin Deheubarth, wrth ymladd yn erbyn y goresgynwyr heb fod ymhell o’r castell yr oeddent yn ei godi yn Aberhonddu. Dywed Brut y Tywysogion i deyrnas y Brythoniaid syrthio gydag ef.[[cite:cb22-lloyd-brycheiniog]]",
        "Rhannodd Bernard y tir ymysg ei ddilynwyr, ac aeth maenor Aberysgir i farchog o’r enw Syr Hugh Surdwal. Fe’i delid drwy wasanaeth marchog dan arglwydd Cantref Selyf.[[cite:cb22-tj-aberyscir,cb22-lewis-aberyscir]] Esboniodd Jones yr enw fel ‘Syr Hugh y cwm tywyll neu unig’, a’i ddychmygu’n ymsefydlu yma ‘â marwor Caerbannau o flaen ei lygaid’, y gaer Rufeinig adfeiliedig dros yr afon.[[cite:cb22-tj-aberyscir]] Enwodd Bernard ei hun ei dref newydd ar ôl teyrnas Brychan ac nid ar ei ôl ei hun, a chadwyd enwau Cymraeg y lleoedd a’r ystadau.[[cite:bk-brycheiniog-holds-on-price]]",
        "## Y Domen wrth yr Eglwys",
        "Saif y castell ar drwyn o dir sy’n ymwthio tuag at Wysg. Mae ar ffurf deigryn, gydag ochrau serth a chopa gwastad tua 20 wrth 30 metr.[[cite:cb22-cadw-aberyscir]] Ar y de a’r gorllewin mae’r tir yn disgyn yn naturiol i’r afon; ar y gogledd a’r dwyrain cloddiwyd ffos tua 10 metr o led a 5 metr o ddyfnder, gyda chlawdd isel y tu allan iddi.[[cite:cb22-cadw-aberyscir]] Mesurodd y Comisiwn Brenhinol y domen gyfan yn tua 50 wrth 38 metr, tua 3 metr o uchder uwchben Wysg gan mwyaf, a chan ei bod yn sefyll reit wrth eglwys y plwyf rhaid mai fel canolfan y faenor y’i codwyd.[[cite:cb22-gh-aberyscir]]",
        "Ar yr ochr ddeheuol mae darn cryf o fur carreg, 10 metr o hyd a 2 fetr o drwch, hyd at 2 fetr o uchder ar y tu allan, a’i graidd rwbel yn y golwg. Barn Cadw yw ei fod o’r ddeuddegfed neu’r drydedd ganrif ar ddeg yn ôl pob tebyg, ac efallai’n rhan o orthwr cragen neu ward fewnol fach.[[cite:cb22-cadw-aberyscir]] Gerllaw i’r gogledd mae gwrthglawdd treuliedig a all fod yn gylchfur. Awgrymodd rhai mai gwaith gwarchae ydoedd o tua 1217 i 1234, er bod y Comisiwn Brenhinol a chofnod y sir yn ei restru’n wersyll ymarfer Rhufeinig.[[cite:cb22-gh-aberyscir]]",
        "## Y Swrdwaliaid yn Troi’n Gymry",
        "Y peth mwyaf trawiadol yn hanes Aberysgir yw’r hyn a ddigwyddodd i deulu Syr Hugh. Ysgrifennodd Jones i’r Swrdwaliaid gymryd enwau Cymraeg yn fuan yn ôl dull y Cymry.[[cite:cb22-tj-aberyscir]] O’r tŷ Cymreig hwnnw y daeth Hywel Swrdwal, un o’r beirdd herodrol, a flodeuai rhwng tua 1460 a 1490. Fe’i cyflogwyd i dystio i ach William Herbert, Iarll cyntaf Penfro, a gadawodd sawl cerdd.[[cite:cb22-tj-aberyscir]] Yn un ohonynt mae’n sôn am grefft gynnar Herbert fel masnachwr, â ‘dwy long yn masnachu gwinoedd’.[[cite:rg-ev-herbert]] Roedd teulu marchog Normanaidd wedi dod yn geidwaid achau a moliant y Cymry.",
        "## Eglwys Cynidr",
        "Saif yr eglwys ar lan orllewinol Ysgir, yn y gornel rhwng yr afon honno ac Wysg; ‘mewn lle hardd’, meddai Lewis. Perthynai unwaith i briordy Malvern.[[cite:cb22-lewis-aberyscir]] Cynidr oedd ei sant. Galwodd Ecton yr eglwys yn eglwys y Santes Fair, ond mae cofrestr yr Esgob Morgan yn 1497 yn rhoi Cynidr yn nawddsant, ac mae’r ysgrifenwyr ar saint Cymru’n cyfrif Aberysgir gyda Llangynidr a Llanywern yn eglwysi a fu’n eiddo iddo gyntaf.[[cite:cb22-tj-aberyscir,sp-eigion-cynidr]] Roedd Cynidr yn ŵyr i Frychan, a’i brif eglwys oedd y Clas ar Wy, lle mae wedi’i gladdu.[[cite:f28b-lloyd1-brych,sp-eigion-cynidr]] Parhaodd cyltiau teulu Brychan, Cynog, Cynidr ac Eluned yn eu plith, dan yr arglwyddi Normanaidd.[[cite:bk-brycheiniog-holds-on-price]]",
        "Adferwyd yr eglwys yn 1860, ac ychwanegwyd festri yn 1884. Yn ystod yr adfer cafwyd hen groes garreg, a’r geiriau ‘hic jacet Richardus ap Jenkin et Cecilia uxor ejus’ arni, yma y gorwedd Richard ap Jenkin a Cecilia ei wraig.[[cite:cb22-tj-aberyscir]]",
        "## Y Plasty",
        "Nid arhosodd arglwyddi’r faenor ar y domen. Rhoddai traddodiad eu tŷ ger cymer yr afonydd, ar safle’r plasty diweddarach, a oedd wedi mynd yn ffermdy erbyn dydd Jones.[[cite:cb22-tj-aberyscir,cb22-lewis-aberyscir]] Ddechrau’r ail ganrif ar bymtheg fe’i prynwyd gan y Boulcotiaid, ac yn ddiweddarach fe’i daliwyd gan Williamsiaid y Bulwark ac yna gan y Wynteriaid.[[cite:cb22-tj-aberyscir]]",
        "Pan godwyd y tŷ Sioraidd, cymerwyd yr hen domen i mewn i’w erddi. Plannwyd rhes o goed yw yn gysgod, arweiniai llwybr i fyny o’r gerddi, a chodwyd mur hanner crwn annibynnol tua 3 metr o uchder ar y mur canoloesol, yn ffoledd i edrych fel tŵr adfeiliedig yn ôl pob tebyg.[[cite:cb22-cadw-aberyscir]] Credai’r Comisiwn Brenhinol fod tŷ haf wedi sefyll ar y muriau cryf ar y de-ddwyrain.[[cite:cb22-gh-aberyscir]]",
        "## Aberysgir Heddiw",
        "Gwarchodir y domen, ei ffos a’i mur yn heneb gofrestredig.[[cite:cb22-cadw-aberyscir]] O sefyll wrth yr eglwys, gall ymwelydd weld holl hanes y lle mewn un olwg: Ysgir yn dod i lawr o Epynt, tomen y faenor Normanaidd, eglwys ŵyr i Frychan, a thros y dŵr gaer y Rhufeiniaid.[[cite:cb22-lewis-aberyscir,cb22-tj-aberyscir]]",
        "## Rhagor i’w Ddarllen",
        "-> place-ygaer.html | Y Gaer, y gaer Rufeinig dros afon Ysgir",
        "-> place-brecon-castle.html | Castell Aberhonddu, cadarnle Bernard de Neufmarché",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin Deheubarth",
        "-> person-brychan.html | Brychan, brenin Brycheiniog",
        "-> person-william-herbert.html | William Herbert, Iarll Penfro",
        "-> place-bronllys-castle.html | Castell Bronllys, cartref arglwyddi Cantref Selyf",
    ],
)


# ======================================================================
LONG["albro-castle"] = dict(
    en=[
        "Albro Castle, on the high ground above St Dogmaels near Cardigan, is not a medieval castle at all. It is the old Cardigan Union Workhouse, built in 1839–40 for the poor of the Cardigan district, and it took the name ‘Albro Castle’ only in the early twentieth century.[[cite:cb22-cadw-albro,cb22-wh-cardigan]] Cadw counts it ‘one of the least altered workhouses in Wales’, and it tells a hard chapter in the story of the Cymry, the years of the New Poor Law and of Rebecca.[[cite:cb22-cadw-albro,g41-bangor-rebecca]]",
        "|| Stands | On a high site west of Cardigan, north of St Dogmaels[[cite:cb22-wh-cardigan]]",
        "|| Kind | A workhouse of 1839–40, later named Albro Castle[[cite:cb22-cadw-albro,cb22-wh-cardigan]]",
        "|| Designed by | William Owen of Haverfordwest[[cite:cb22-cadw-albro,cb22-wh-cardigan]]",
        "|| Built for | 120 inmates, at a cost of about £3,250[[cite:cb22-wh-cardigan,cb22-cadw-albro]]",
        "|| Protected | Listed Grade II* since 14 April 1992[[cite:cb22-cadw-albro]]",
        "## St Dogmaels",
        "The workhouse was built in the parish of St Dogmaels, Llandudoch in Cymraeg, which lies on the bank of the Teifi a mile west of Cardigan.[[cite:cb22-lewis-dogmaels]] Its saint, Dogfael, was a son of Ithel ab Ceredig ab Cunedda Wledig, and St Dogmaels was one of his churches in Pembrokeshire.[[cite:g62-lbs-dogfael]] Samuel Lewis wrote that the Danes plundered and burned the church in 987.[[cite:cb22-lewis-dogmaels]]",
        "In 1091 the parish saw a great Welsh victory. Rhys ap Tewdwr, king in Deheubarth, who was then living at St Dogmaels, met the forces of the sons of Cadifor and of Gruffudd ap Maredudd near the village and defeated them completely.[[cite:cb22-lewis-dogmaels]] J. E. Lloyd called it the battle of Llandudoch, ‘fought near the mouth of the Teifi’.[[cite:cb22-lloyd-brycheiniog]]",
        "After the Normans came, about 1113, Robert fitz Martin, lord of Cemais, gave the old church of St Dogmael to the abbey of Tiron in France, for a prior and twelve monks. It became an abbey in 1120, and Gerald of Wales and Archbishop Baldwin stayed there in 1188.[[cite:t3e-monasticwales-stdogmaels]] Lloyd wrote that the abbey’s real protector was the castle of Cardigan across the river.[[cite:f25c-lloyd2-tiron]] It was in that castle that the Lord Rhys held his great festival of 1176, proclaimed a year before in England, Scotland, Ireland and Wales, when all the bards of Wales were present.[[cite:ct-lewis-1171]] The monks of St Dogmaels built on a large scale in 1150–57, and their house had daughter priories of its own on Caldey Island, at Pill by Milford Haven and at Glascarreg in Wexford. By 1534 the community was down to the abbot, William Here, and eight monks, and it was dissolved on 24 February 1537.[[cite:t3e-monasticwales-stdogmaels]] In Lewis’s day the village was a pleasant place on the bank of the Teifi, with 2,478 people, a salmon fishery in summer and a herring fishery in autumn and winter.[[cite:cb22-lewis-dogmaels]]",
        "## The Poor of Cardigan",
        "Long before the workhouse was built, the town looked after its own poor. In 1785 the vestry of St Mary’s, Cardigan, drew up a plan for a workhouse, and in 1803 the parish was keeping seven poor people in one.[[cite:cb22-wh-cardigan]] Then came the New Poor Law of 1834. Under it, help for the poor was to be given inside workhouses, where families were separated.[[cite:g41-bangor-rebecca]]",
        "The Cardigan Poor Law Union was formed on 9 May 1837. It was run by 33 elected Guardians for 26 parishes, with 18,990 people at the census of 1831.[[cite:cb22-wh-cardigan]] Cadw counts 25 parishes, in both Cardiganshire and Pembrokeshire, for the union crossed the Teifi.[[cite:cb22-cadw-albro]] In 1839 the Poor Law Commissioners agreed to spend £3,286 on a new workhouse.[[cite:cb22-wh-cardigan]] When Samuel Lewis described St Dogmaels a few years later, he noted simply: ‘The union workhouse is situated here.’[[cite:cb22-lewis-dogmaels]]",
        "## The Building",
        "The workhouse was built in 1839–40 on a high site west of Cardigan, north of St Dogmaels, to hold 120 people.[[cite:cb22-wh-cardigan]] The architect was William Owen of Haverfordwest, probably working to plans by G. Wilkinson of Oxford, the architect of the Poor Law Commissioners.[[cite:cb22-cadw-albro]] Owen had already used a design of the same kind for the workhouses of Haverfordwest and Narberth.[[cite:u0712c-wh-narberth]]",
        "It was laid out on what was called the square plan. Three long ranges ran side by side, joined by a central spine, so that the building made four courtyards open at the ends.[[cite:cb22-cadw-albro]] Men and women came in by separate doors, and four wings ran out from a central hub.[[cite:cb22-wh-cardigan]] In the centre was a single observation room with windows in its angles, from which every one of the courtyards could be watched.[[cite:cb22-cadw-albro]]",
        "The building is of two storeys, of brown rubble stone, with small slates and Tudor-style chimneys of red brick. The front range is of finer dressed blue lias stone, with two doorways under Tudor arches and narrow cross-shaped slits cut in its gables.[[cite:cb22-cadw-albro]] By the 1870s about 130 people lived there.[[cite:cb22-cadw-albro]]",
        "## Rebecca and the Workhouses",
        "The new workhouses were bitterly resented in west Wales. When the people of the south-west rose against the tollgates in the Rebecca Riots, their anger was also against hard times, high rents, heavy taxes and the New Poor Law, which separated families in the workhouse.[[cite:g41-bangor-rebecca]] ‘Rebecca’, the name given to the leader, called on her children to tear down every gate that blocked their way.[[cite:g41-bangor-rebecca]]",
        "On 19 June 1843 thousands marched into Carmarthen behind a band, with a man dressed as Rebecca and some carrying brooms ‘with which to sweep the foundations of the toll-houses and the Workhouse’, and about 300 farmers on horseback behind.[[cite:rr-spectator-1843]] They read out what they wanted: the gates taken away, the tithe ended, ‘the total alteration of the Poor Law’, and fair rents. Then they went into the Carmarthen workhouse, until a troop of dragoons rode in and cleared it.[[cite:rr-spectator-1843]] The same year several hundred of Rebecca’s followers attacked William Owen’s workhouse at Narberth.[[cite:u0712c-wh-narberth]] The Times sent Thomas Campbell Foster to report on the state of South Wales, and his reports carried the news of Rebecca across Britain.[[cite:g41-bangor-rebecca]] Rebecca’s name lived on. In the 1870s she appeared again in protests over salmon fishing on the Wye, and in 1956 the Welsh paper Y Seren said that ‘the spirit of Beca’ was needed once more against the drowning of Cwm Tryweryn.[[cite:g41-bangor-rebecca]]",
        "## Cells for Travellers",
        "The workhouse took in not only the poor of the parishes but also travelling people looking for a night’s shelter. In 1884 a block for them was added at the east end of the east wing.[[cite:cb22-wh-cardigan,cb22-cadw-albro]] These vagrant cells survive unaltered, and they still keep their grading grilles and the chutes used for breaking stone, the work that travellers were set to do.[[cite:cb22-cadw-albro]]",
        "## From Workhouse to Albro Castle",
        "After 1904, births in the workhouse were recorded at the address ‘Albro Castle’, and the name stayed with the building.[[cite:cb22-wh-cardigan]] In 1930 the old workhouse became a Public Assistance Institution, for the elderly, the long-term sick and travellers.[[cite:cb22-wh-cardigan]] The bakehouse range had lost its roof by 1991.[[cite:cb22-cadw-albro]] On 14 April 1992 Cadw listed the building at Grade II*, as one of the least altered workhouses in Wales.[[cite:cb22-cadw-albro]] Today the buildings are private homes and holiday lets.[[cite:cb22-wh-cardigan]]",
        "## Albro Today",
        "Albro Castle has no keep and no siege to its name. But it stands on its hill above the Teifi as a plain record of how the poor of Cardigan and St Dogmaels were treated in the nineteenth century, and of the years when the farmers of west Wales put on Rebecca’s bonnet and marched against the gates and the workhouses.[[cite:cb22-cadw-albro,g41-bangor-rebecca]] Below it lie the ruins of the abbey of St Dogmaels, and across the river the castle of Cardigan, the stronghold of the Lord Rhys.[[cite:t3e-monasticwales-stdogmaels,ct-lewis-1171]]",
        "## More to Read",
        "-> story-rebecca-riots.html | The Rebecca Riots",
        "-> place-st-dogmaels-abbey.html | St Dogmaels Abbey",
        "-> place-cardigan.html | Cardigan Castle",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
        "-> person-gerallt-gymro.html | Gerald of Wales",
    ],
    cy=[
        "Nid castell canoloesol mo Gastell Albro, ar y tir uchel uwchben Llandudoch ger Aberteifi. Hen Wyrcws Undeb Aberteifi ydyw, a godwyd yn 1839–40 i dlodion ardal Aberteifi, ac ni chafodd yr enw ‘Albro Castle’ tan ddechrau’r ugeinfed ganrif.[[cite:cb22-cadw-albro,cb22-wh-cardigan]] Mae Cadw yn ei gyfrif ‘yn un o’r wyrcysau lleiaf newidiedig yng Nghymru’, ac mae’n adrodd pennod galed yn hanes y Cymry, blynyddoedd Deddf Newydd y Tlodion a Beca.[[cite:cb22-cadw-albro,g41-bangor-rebecca]]",
        "|| Saif | Ar safle uchel i’r gorllewin o Aberteifi, i’r gogledd o Landudoch[[cite:cb22-wh-cardigan]]",
        "|| Math | Wyrcws o 1839–40, a enwyd wedyn yn Gastell Albro[[cite:cb22-cadw-albro,cb22-wh-cardigan]]",
        "|| Cynlluniwyd gan | William Owen o Hwlffordd[[cite:cb22-cadw-albro,cb22-wh-cardigan]]",
        "|| Codwyd i | 120 o drigolion, am gost o tua £3,250[[cite:cb22-wh-cardigan,cb22-cadw-albro]]",
        "|| Gwarchodaeth | Rhestredig Gradd II* er 14 Ebrill 1992[[cite:cb22-cadw-albro]]",
        "## Llandudoch",
        "Codwyd y wyrcws ym mhlwyf Llandudoch, sy’n gorwedd ar lan Teifi filltir i’r gorllewin o Aberteifi.[[cite:cb22-lewis-dogmaels]] Roedd ei sant, Dogfael, yn fab i Ithel ab Ceredig ab Cunedda Wledig, a Llandudoch oedd un o’i eglwysi yn Sir Benfro.[[cite:g62-lbs-dogfael]] Ysgrifennodd Samuel Lewis i’r Daniaid anrheithio a llosgi’r eglwys yn 987.[[cite:cb22-lewis-dogmaels]]",
        "Yn 1091 gwelodd y plwyf fuddugoliaeth fawr i’r Cymry. Cyfarfu Rhys ap Tewdwr, brenin Deheubarth, a oedd yn byw yn Llandudoch bryd hynny, â lluoedd meibion Cadifor a Gruffudd ap Maredudd ger y pentref a’u trechu’n llwyr.[[cite:cb22-lewis-dogmaels]] Galwodd J. E. Lloyd hi’n frwydr Llandudoch, ‘a ymladdwyd ger aber Teifi’.[[cite:cb22-lloyd-brycheiniog]]",
        "Wedi i’r Normaniaid ddod, tua 1113, rhoddodd Robert fitz Martin, arglwydd Cemais, hen eglwys Dogfael i abaty Tiron yn Ffrainc, i brior a deuddeg mynach. Daeth yn abaty yn 1120, ac arhosodd Gerallt Gymro a’r Archesgob Baldwin yno yn 1188.[[cite:t3e-monasticwales-stdogmaels]] Ysgrifennodd Lloyd mai gwir amddiffynnydd yr abaty oedd castell Aberteifi dros yr afon.[[cite:f25c-lloyd2-tiron]] Yn y castell hwnnw y cynhaliodd yr Arglwydd Rhys ei ŵyl fawr yn 1176, a gyhoeddwyd flwyddyn ynghynt yn Lloegr, yr Alban, Iwerddon a Chymru, pan oedd holl feirdd Cymru yn bresennol.[[cite:ct-lewis-1171]] Bu mynaich Llandudoch yn adeiladu ar raddfa fawr yn 1150–57, ac roedd gan eu tŷ briordai merch eu hunain ar Ynys Bŷr, ym Mhill ger Aberdaugleddau ac yn Glascarreg yn Wexford. Erbyn 1534 nid oedd yn y gymuned ond yr abad, William Here, ac wyth mynach, a diddymwyd y tŷ ar 24 Chwefror 1537.[[cite:t3e-monasticwales-stdogmaels]] Yn nydd Lewis roedd y pentref yn lle hyfryd ar lan Teifi, gyda 2,478 o bobl, pysgodfa eogiaid yn yr haf a physgodfa benwaig yn yr hydref a’r gaeaf.[[cite:cb22-lewis-dogmaels]]",
        "## Tlodion Aberteifi",
        "Ymhell cyn codi’r wyrcws, roedd y dref yn gofalu am ei thlodion ei hun. Yn 1785 lluniodd festri’r Santes Fair, Aberteifi, gynllun am wyrcws, ac yn 1803 roedd y plwyf yn cadw saith o bobl dlawd mewn un.[[cite:cb22-wh-cardigan]] Yna daeth Deddf Newydd y Tlodion yn 1834. Dan honno, roedd cymorth i’r tlodion i’w roi y tu mewn i wyrcysau, lle gwahenid teuluoedd.[[cite:g41-bangor-rebecca]]",
        "Ffurfiwyd Undeb Deddf y Tlodion Aberteifi ar 9 Mai 1837. Fe’i rhedid gan 33 o Warcheidwaid etholedig dros 26 o blwyfi, gyda 18,990 o bobl yng nghyfrifiad 1831.[[cite:cb22-wh-cardigan]] Mae Cadw yn cyfrif 25 o blwyfi, yng Ngheredigion a Sir Benfro, oherwydd croesai’r undeb afon Teifi.[[cite:cb22-cadw-albro]] Yn 1839 cytunodd Comisiynwyr Deddf y Tlodion i wario £3,286 ar wyrcws newydd.[[cite:cb22-wh-cardigan]] Pan ddisgrifiodd Samuel Lewis Landudoch ychydig flynyddoedd wedyn, nododd yn syml: ‘Mae wyrcws yr undeb yma.’[[cite:cb22-lewis-dogmaels]]",
        "## Yr Adeilad",
        "Codwyd y wyrcws yn 1839–40 ar safle uchel i’r gorllewin o Aberteifi, i’r gogledd o Landudoch, i ddal 120 o bobl.[[cite:cb22-wh-cardigan]] Y pensaer oedd William Owen o Hwlffordd, yn gweithio i gynlluniau G. Wilkinson o Rydychen, pensaer Comisiynwyr Deddf y Tlodion, yn ôl pob tebyg.[[cite:cb22-cadw-albro]] Roedd Owen eisoes wedi defnyddio cynllun o’r un math ar gyfer wyrcysau Hwlffordd ac Arberth.[[cite:u0712c-wh-narberth]]",
        "Fe’i gosodwyd ar yr hyn a elwid y cynllun sgwâr. Rhedai tair rhes hir ochr yn ochr, wedi’u cysylltu gan asgwrn cefn canolog, fel bod yr adeilad yn ffurfio pedwar cwrt agored yn eu pennau.[[cite:cb22-cadw-albro]] Deuai dynion a merched i mewn drwy ddrysau ar wahân, ac ymestynnai pedair adain allan o ganolbwynt.[[cite:cb22-wh-cardigan]] Yn y canol roedd un ystafell wylio â ffenestri yn ei chorneli, lle gellid gwylio pob un o’r cyrtiau.[[cite:cb22-cadw-albro]]",
        "Mae’r adeilad yn ddau lawr, o rwbel carreg frown, gyda llechi bach a simneiau o frics coch yn null y Tuduriaid. Mae’r rhes flaen o garreg las lias wedi’i naddu’n well, gyda dau ddrws dan fwâu Tuduraidd a holltau cul ar ffurf croes wedi’u torri yn ei thalcenni.[[cite:cb22-cadw-albro]] Erbyn y 1870au roedd tua 130 o bobl yn byw yno.[[cite:cb22-cadw-albro]]",
        "## Beca a’r Wyrcysau",
        "Roedd chwerwder mawr yng ngorllewin Cymru yn erbyn y wyrcysau newydd. Pan gododd pobl y de-orllewin yn erbyn y tollbyrth yn Helyntion Beca, roedd eu dicter hefyd yn erbyn amserau caled, rhenti uchel, trethi trymion a Deddf Newydd y Tlodion, a wahanai deuluoedd yn y wyrcws.[[cite:g41-bangor-rebecca]] Galwai ‘Rebecca’, yr enw a roddwyd ar yr arweinydd, ar ei phlant i dynnu i lawr bob gât a safai yn eu ffordd.[[cite:g41-bangor-rebecca]]",
        "Ar 19 Mehefin 1843 gorymdeithiodd miloedd i mewn i Gaerfyrddin y tu ôl i fand, gyda dyn wedi’i wisgo fel Rebecca a rhai’n cario ysgubau ‘i ysgubo sylfeini’r tollbyrth a’r Wyrcws’, a thua 300 o ffermwyr ar gefn ceffylau y tu ôl.[[cite:rr-spectator-1843]] Darllenasant yr hyn a fynnent: cael gwared ar y gatiau, dileu’r degwm, ‘newid Deddf y Tlodion yn llwyr’, a rhenti teg. Yna aethant i mewn i wyrcws Caerfyrddin, nes i fintai o ddragwniaid farchogaeth i mewn a’i glirio.[[cite:rr-spectator-1843]] Yr un flwyddyn ymosododd rhai cannoedd o ddilynwyr Beca ar wyrcws William Owen yn Arberth.[[cite:u0712c-wh-narberth]] Anfonodd The Times Thomas Campbell Foster i adrodd ar gyflwr De Cymru, a chariodd ei adroddiadau hanes Beca ar draws Prydain.[[cite:g41-bangor-rebecca]] Bu enw Beca fyw. Yn y 1870au ymddangosodd eto mewn protestiadau ynghylch pysgota eogiaid ar afon Gwy, ac yn 1956 dywedodd y papur Cymraeg Y Seren fod angen ‘ysbryd Beca’ unwaith eto yn erbyn boddi Cwm Tryweryn.[[cite:g41-bangor-rebecca]]",
        "## Celloedd i Deithwyr",
        "Derbyniai’r wyrcws nid yn unig dlodion y plwyfi ond hefyd bobl grwydrol yn chwilio am loches am noson. Yn 1884 ychwanegwyd bloc iddynt ym mhen dwyreiniol yr adain ddwyreiniol.[[cite:cb22-wh-cardigan,cb22-cadw-albro]] Mae’r celloedd crwydriaid hyn wedi goroesi heb eu newid, ac maent yn cadw o hyd eu gridiau graddio a’r llithrennau a ddefnyddid i dorri cerrig, y gwaith a roddid i deithwyr.[[cite:cb22-cadw-albro]]",
        "## O Wyrcws i Gastell Albro",
        "Wedi 1904, cofnodwyd genedigaethau yn y wyrcws dan y cyfeiriad ‘Albro Castle’, ac arhosodd yr enw gyda’r adeilad.[[cite:cb22-wh-cardigan]] Yn 1930 trodd yr hen wyrcws yn Sefydliad Cymorth Cyhoeddus, i’r henoed, y cleifion hirdymor a theithwyr.[[cite:cb22-wh-cardigan]] Roedd rhes y popty wedi colli ei tho erbyn 1991.[[cite:cb22-cadw-albro]] Ar 14 Ebrill 1992 rhestrodd Cadw yr adeilad yn Radd II*, yn un o’r wyrcysau lleiaf newidiedig yng Nghymru.[[cite:cb22-cadw-albro]] Heddiw cartrefi preifat a llety gwyliau yw’r adeiladau.[[cite:cb22-wh-cardigan]]",
        "## Albro Heddiw",
        "Nid oes gorthwr na gwarchae yn perthyn i Gastell Albro. Ond saif ar ei fryn uwchben Teifi yn gofnod plaen o’r modd y trinnid tlodion Aberteifi a Llandudoch yn y bedwaredd ganrif ar bymtheg, ac o’r blynyddoedd pan wisgodd ffermwyr gorllewin Cymru foned Beca a gorymdeithio yn erbyn y gatiau a’r wyrcysau.[[cite:cb22-cadw-albro,g41-bangor-rebecca]] Islaw mae adfeilion abaty Llandudoch, a thros yr afon gastell Aberteifi, cadarnle’r Arglwydd Rhys.[[cite:t3e-monasticwales-stdogmaels,ct-lewis-1171]]",
        "## Rhagor i’w Ddarllen",
        "-> story-rebecca-riots.html | Helyntion Beca",
        "-> place-st-dogmaels-abbey.html | Abaty Llandudoch",
        "-> place-cardigan.html | Castell Aberteifi",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin Deheubarth",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
    ],
)


# ======================================================================
LONG["amroth-castle"] = dict(
    en=[
        "Amroth Castle stands by the sea at the eastern end of the Pembrokeshire coast, on the shore of Carmarthen Bay, a few miles from Tenby.[[cite:cb22-lewis-amroth,cb22-cadw-amroth]] The house that stands today is a castellated mansion of the eighteenth century, built around the porch and vaulted rooms of a much older house. Its old name was Earwere or Eare Weare, and the place has been tied by tradition to Cadwgan ap Bleddyn, prince of Powys, and to the sons of Gruffudd ap Rhys, who took Tenby by night.[[cite:cb22-fenton-amroth,cb22-lewis-amroth]]",
        "|| Stands | On the north side of the coast road, about a third of a mile east of Amroth village[[cite:cb22-cadw-amroth]]",
        "|| Old name | Earwere, or Eare Weare[[cite:cb22-cadw-amroth,cb22-rcahmw-amroth]]",
        "|| Kind | A house of medieval origin, rebuilt in the 18th century as a castellated country house[[cite:cb22-cadw-amroth]]",
        "|| Also | A small earthwork in Castle Park, by the church[[cite:cb22-rcahmw-amroth,cb22-gh-amroth]]",
        "|| Protected | Listed Grade I since 4 December 1951[[cite:cb22-cadw-amroth]]",
        "## Lann Rath",
        "Amroth was a holy place before it was a lordship. In the lists of the churches of Teilo in the Book of Llandaff, in the deanery of Penfro, are ‘Lann rath’ and a church ‘with three territories of Amrath’, which the Royal Commission took to be Amroth.[[cite:cb22-rcahmw-amroth]] The three vills were given to Teilo by Aircol Lawhir, son of Tryffin, king of Dyfed. The Commission judged that Amroth had been a district of real importance in the time of the early Welsh church.[[cite:cb22-rcahmw-amroth]]",
        "The parish church is dedicated to St Elidyr. Samuel Lewis called it ‘an ancient structure … with a lofty square embattled tower’; it was rebuilt or enlarged in 1855 and restored in 1899.[[cite:cb22-lewis-amroth,cb22-rcahmw-amroth]]",
        "## A Forest Under the Sea",
        "The shore here holds an older landscape. Richard Fenton, the historian of Pembrokeshire, wrote that after every storm great roots of trees were laid bare on the beach, some still with the marks of the axe, and that the name Coedtraeth, the wood of the shore, kept the memory of the old forest now under the sea.[[cite:cb22-fenton-amroth]] In 1849 Lewis counted 779 people (from the census of 1841) in the parish. Its coal, of a fine quality that burned without smoke, was much in demand for drying malt and hops and was shipped from Wiseman’s Bridge, while the fishermen took salmon, cod and flat-fish to the market at Tenby.[[cite:cb22-lewis-amroth]]",
        "## The Mound in Castle Park",
        "Next to the churchyard is a field called Castle Park, and in it a small mound which was long believed to mark the first castle of Earwere.[[cite:cb22-rcahmw-amroth]] The Royal Commission wrote that ‘the rath at Amroth is doubtless the mound … near the church’, so the old name Lann rath may have come from it.[[cite:cb22-rcahmw-amroth]] It is a low round earthwork about 30 metres across and 1 metre high, with a ditch that is best kept on the west, at the top of a steep wooded slope, on land that belongs to the National Trust.[[cite:cb22-gh-amroth]]",
        "Not everyone has agreed that it is a castle. The Royal Commission thought that old coal workings nearby made it doubtful, while the Ordnance Survey held that its ditch made a coal-working origin unlikely; a trial hole dug in 1965 found no sign of colliery waste.[[cite:cb22-gh-amroth]]",
        "## Cadwgan’s Christmas Feast",
        "Amroth’s best-known story belongs to Cadwgan ap Bleddyn, prince of Powys. Brut y Tywysogion tells how ‘Cadwgan, son of Bleddyn, prepared a feast for the chieftains of his country; and he invited to the feast, which he made, his son Owain from Powys. And that feast he made at Christmas in honour of God.’[[cite:cb22-brut-1106]]",
        "The chronicle does not say where the feast was held, but the old families of the district placed it here. Fenton’s great-grandfather wrote in a note on his copy of Leland that Cadwgan had this castle, made it his home in Dyfed and held a great feast here at Christmas.[[cite:cb22-fenton-amroth]] Lewis, too, wrote that Amroth was ‘originally either the residence of Cadwgan ab Bleddyn, Prince of Powys, or the site of his palace’, and that ‘according to some writers’ Cadwgan gave a splendid banquet here to the chiefs of the district.[[cite:cb22-lewis-amroth]]",
        "## The Sons of Gruffudd ap Rhys",
        "Half a century later Amroth was in the war for Deheubarth. Cadell, son of Gruffudd ap Rhys, had made Carmarthen the capital of his growing realm.[[cite:cb22-lloyd-cadell]] In 1151, while he was out hunting, probably in Coed Rhath, ‘the great forest which then skirted Saundersfoot Bay’, he was attacked by knights and longbowmen from Tenby and left for dead. Brut y Tywysogion says he ‘was left half dead, having been cruelly bruised by some of the men of Tenby, whilst he was hunting’.[[cite:cb22-lloyd-cadell,cb22-brut-tenby]] The same note by Fenton’s great-grandfather says that Cadell had taken Earwere as a hunting seat, and that the men of Tenby lay in wait for him near here, probably in the forest of Coedtraeth.[[cite:cb22-fenton-amroth]]",
        "Cadell lived, and his brothers Maredudd and Rhys, the young man who would become the Lord Rhys, avenged him. In 1153 ‘the sons of Rhys attacked the castle of Tenby, and by a night plot, after breaking the gate, they got possession of the castle’.[[cite:cb22-brut-tenby,cb22-lloyd-cadell]] The family note says they made their night march ‘over the sands by Eare Weare’.[[cite:cb22-fenton-amroth]]",
        "## A Chain of Posts",
        "Fenton thought that Earwere had been the home of one of the followers of Arnulf de Montgomery, the Norman lord of Pembroke, in a chain of posts that ran from Pembroke to Carmarthenshire: Carew, Bonville’s Court, Amroth, Pendine, Llanmilo and Laugharne.[[cite:cb22-fenton-amroth]] The Royal Commission wrote that a small stone castle was later built about 500 yards south-east of the mound. Almost nothing of it remains but a much-restored gateway, which may date from the early fourteenth century, and it grew into a house ‘of the castellated style’.[[cite:cb22-rcahmw-amroth]]",
        "## The Elliots of Earwere",
        "For centuries the house belonged to the Elliots, who had settled there, Fenton reckoned, about three hundred years before his time.[[cite:cb22-fenton-amroth]] In the sixteenth century John Leland called it ‘a faire place longing to the Eliottes’, and in 1670 John Elliott of Eareweare paid tax on five hearths.[[cite:cb22-fenton-amroth,cb22-cadw-amroth]] A front porch with stonework probably of the fifteenth century, and a vaulted room, survive from the early house. It was largely rebuilt early in the eighteenth century, and a sketch of 1770 shows the house of a Miss Owen with a battlemented parapet and a large pointed opening on the first floor.[[cite:cb22-cadw-amroth]]",
        "## Nelson at Amroth",
        "In 1790 Amroth was bought by Colonel Ackland, from a woman descended from the Elliots.[[cite:cb22-cadw-amroth,cb22-fenton-amroth]] Fenton wrote that he ‘nicely preserved the antique porch’ and turned a vaulted ale cellar, which he believed had been the castle prison, into a dining room, and kept gardens and fruit walls between the house and the beach.[[cite:cb22-fenton-amroth]] Ackland entertained Nelson and Lady Hamilton here, and put up a plaque on the dining-room ceiling to remember Trafalgar.[[cite:cb22-cadw-amroth]] Fenton, who knew the house in Ackland’s time, ended his account: ‘It is impossible to leave Amroth without regret’.[[cite:cb22-fenton-amroth]]",
        "## Later Years",
        "After Ackland the house passed to the Biddulphs and then the Bevans. From about 1851 it was for a short time an asylum under a Dr Norton, and the chapel may have been added then. The Fussell family had it from 1861, and Lord Kylsant from 1898.[[cite:cb22-cadw-amroth]] By 1930 it was a farmhouse. In the Second World War it was requisitioned and badly treated, and from 1969 it has been holiday accommodation, with a caravan park in the grounds.[[cite:cb22-cadw-amroth]]",
        "Historians have asked how much of a castle Amroth ever was. D. J. C. King called it ‘an unfortified house with a mildly imposing porch’, and the evidence for a medieval castle on the site is still slight.[[cite:cb22-gh-amroth]] Cadw listed it at Grade I as a house of medieval origin with a storeyed porch, and for the way it grew in the eighteenth century into a castellated country house.[[cite:cb22-cadw-amroth]]",
        "## Amroth Today",
        "Amroth is now where the Pembrokeshire Coast Path begins, the 186-mile path that runs from the Carmarthenshire border to Poppit Sands near Cardigan.[[cite:g17-wo-pembs-path]] Walkers who set out from here pass the old house of Earwere, the mound by the church of St Elidyr, and, at low tide, the stumps of the drowned forest on the sands that the sons of Gruffudd crossed by night on their way to Tenby.[[cite:cb22-fenton-amroth,cb22-rcahmw-amroth]]",
        "## More to Read",
        "-> battle-tenby-taken-by-night.html | Tenby taken by night, 1153",
        "-> place-tenby-castle.html | Tenby Castle",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-teilo.html | Teilo",
        "-> place-carew-castle.html | Carew Castle",
        "-> place-laugharne-castle.html | Laugharne Castle",
    ],
    cy=[
        "Saif Castell Amroth ger y môr ym mhen dwyreiniol arfordir Sir Benfro, ar lan Bae Caerfyrddin, ychydig filltiroedd o Ddinbych-y-pysgod.[[cite:cb22-lewis-amroth,cb22-cadw-amroth]] Plasty ar ddull castell o’r ddeunawfed ganrif yw’r tŷ sy’n sefyll heddiw, wedi’i godi o amgylch cyntedd ac ystafelloedd cromennog tŷ llawer hŷn. Ei hen enw oedd Earwere neu Eare Weare, ac mae traddodiad wedi clymu’r lle wrth Gadwgan ap Bleddyn, tywysog Powys, ac wrth feibion Gruffudd ap Rhys, a gipiodd Ddinbych-y-pysgod liw nos.[[cite:cb22-fenton-amroth,cb22-lewis-amroth]]",
        "|| Saif | Ar ochr ogleddol ffordd yr arfordir, tua thraean milltir i’r dwyrain o bentref Amroth[[cite:cb22-cadw-amroth]]",
        "|| Hen enw | Earwere, neu Eare Weare[[cite:cb22-cadw-amroth,cb22-rcahmw-amroth]]",
        "|| Math | Tŷ o darddiad canoloesol, a ailgodwyd yn y 18fed ganrif yn blasty ar ddull castell[[cite:cb22-cadw-amroth]]",
        "|| Hefyd | Gwrthglawdd bach yn Castle Park, ger yr eglwys[[cite:cb22-rcahmw-amroth,cb22-gh-amroth]]",
        "|| Gwarchodaeth | Rhestredig Gradd I er 4 Rhagfyr 1951[[cite:cb22-cadw-amroth]]",
        "## Lann Rath",
        "Roedd Amroth yn lle sanctaidd cyn iddo fod yn arglwyddiaeth. Yn rhestrau eglwysi Teilo yn Llyfr Llandaf, yn neoniaeth Penfro, mae ‘Lann rath’ ac eglwys ‘gyda thair tiriogaeth Amrath’, a gymerodd y Comisiwn Brenhinol am Amroth.[[cite:cb22-rcahmw-amroth]] Rhoddwyd y tair tref i Teilo gan Aircol Lawhir, mab Tryffin, brenin Dyfed. Barnai’r Comisiwn fod Amroth yn ardal o wir bwys yng nghyfnod yr eglwys Gymreig gynnar.[[cite:cb22-rcahmw-amroth]]",
        "Cysegrwyd eglwys y plwyf i Sant Elidyr. Galwodd Samuel Lewis hi’n ‘adeilad hynafol … â thŵr sgwâr uchel bylchog’; fe’i hailgodwyd neu’i helaethwyd yn 1855 a’i hadfer yn 1899.[[cite:cb22-lewis-amroth,cb22-rcahmw-amroth]]",
        "## Fforest dan y Môr",
        "Mae’r traeth yma’n dal tirwedd hŷn. Ysgrifennodd Richard Fenton, hanesydd Sir Benfro, fod gwreiddiau mawr coed yn dod i’r golwg ar y traeth wedi pob storm, rhai ag ôl y fwyell arnynt o hyd, a bod yr enw Coedtraeth yn cadw cof am yr hen fforest sydd bellach dan y môr.[[cite:cb22-fenton-amroth]] Yn 1849 cyfrifodd Lewis 779 o bobl (yn ôl cyfrifiad 1841) yn y plwyf. Roedd galw mawr am ei lo, o ansawdd da a losgai heb fwg, i sychu brag a hopys, a’i gludo o Wiseman’s Bridge, tra cludai’r pysgotwyr eogiaid, penfras a lledod i’r farchnad yn Ninbych-y-pysgod.[[cite:cb22-lewis-amroth]]",
        "## Y Domen yn Castle Park",
        "Wrth ymyl y fynwent mae cae o’r enw Castle Park, ac ynddo domen fach y credid yn hir ei bod yn nodi castell cyntaf Earwere.[[cite:cb22-rcahmw-amroth]] Ysgrifennodd y Comisiwn Brenhinol mai ‘y rath yn Amroth yn ddiau yw’r domen … ger yr eglwys’, felly efallai mai ohoni y daeth yr hen enw Lann rath.[[cite:cb22-rcahmw-amroth]] Gwrthglawdd crwn isel ydyw, tua 30 metr ar draws ac 1 metr o uchder, gyda ffos sydd orau ar y gorllewin, ar ben llethr goediog serth, ar dir sy’n eiddo i’r Ymddiriedolaeth Genedlaethol.[[cite:cb22-gh-amroth]]",
        "Nid yw pawb wedi cytuno mai castell ydyw. Tybiai’r Comisiwn Brenhinol fod hen weithfeydd glo gerllaw yn ei wneud yn amheus, ond barnai’r Arolwg Ordnans fod ei ffos yn gwneud tarddiad o waith glo yn annhebygol; ni chafwyd ôl gwastraff glofa mewn twll prawf a gloddiwyd yn 1965.[[cite:cb22-gh-amroth]]",
        "## Gwledd Nadolig Cadwgan",
        "Mae hanes enwocaf Amroth yn perthyn i Gadwgan ap Bleddyn, tywysog Powys. Mae Brut y Tywysogion yn adrodd sut y ‘paratôdd Cadwgan fab Bleddyn wledd i benaethiaid ei wlad; a gwahoddodd i’r wledd a wnaeth ei fab Owain o Bowys. A’r wledd honno a wnaeth adeg y Nadolig er anrhydedd i Dduw.’[[cite:cb22-brut-1106]]",
        "Nid yw’r cronicl yn dweud ble y cynhaliwyd y wledd, ond rhoddai hen deuluoedd yr ardal hi yma. Ysgrifennodd hen-hen-daid Fenton mewn nodyn ar ei gopi o Leland fod Cadwgan wedi cael y castell hwn, ei wneud yn gartref iddo yn Nyfed a chynnal gwledd fawr yma adeg y Nadolig.[[cite:cb22-fenton-amroth]] Ysgrifennodd Lewis hefyd fod Amroth ‘yn wreiddiol naill ai’n gartref i Gadwgan ap Bleddyn, Tywysog Powys, neu’n safle ei lys’, ac i Gadwgan, ‘yn ôl rhai ysgrifenwyr’, roi gwledd ysblennydd yma i arglwyddi’r ardal.[[cite:cb22-lewis-amroth]]",
        "## Meibion Gruffudd ap Rhys",
        "Hanner canrif yn ddiweddarach roedd Amroth yn rhyfel Deheubarth. Roedd Cadell, mab Gruffudd ap Rhys, wedi gwneud Caerfyrddin yn brifddinas ei deyrnas a oedd ar dyfiant.[[cite:cb22-lloyd-cadell]] Yn 1151, ac yntau’n hela, yng Nghoed Rhath yn ôl pob tebyg, ‘y fforest fawr a ymylai ar Fae Saundersfoot bryd hynny’, ymosododd marchogion a saethwyr bwa hir o Ddinbych-y-pysgod arno a’i adael yn hanner marw. Dywed Brut y Tywysogion iddo gael ei ‘adael yn hanner marw, wedi ei gleisio’n greulon gan rai o wŷr Dinbych, tra oedd yn hela’.[[cite:cb22-lloyd-cadell,cb22-brut-tenby]] Dywed yr un nodyn gan hen-hen-daid Fenton fod Cadell wedi cymryd Earwere yn gartref hela, a bod gwŷr Dinbych wedi gorwedd yn y fan i’w ddisgwyl gerllaw, yn fforest Coedtraeth yn ôl pob tebyg.[[cite:cb22-fenton-amroth]]",
        "Bu Cadell fyw, a dialodd ei frodyr Maredudd a Rhys, y llanc a fyddai’n Arglwydd Rhys, amdano. Yn 1153 ‘ymosododd meibion Rhys ar gastell Dinbych, a thrwy gynllwyn nos, wedi torri’r porth, cawsant feddiant ar y castell’.[[cite:cb22-brut-tenby,cb22-lloyd-cadell]] Dywed nodyn y teulu iddynt wneud eu taith nos ‘dros y traeth heibio Eare Weare’.[[cite:cb22-fenton-amroth]]",
        "## Cadwyn o Amddiffynfeydd",
        "Tybiai Fenton fod Earwere wedi bod yn gartref i un o ddilynwyr Arnulf de Montgomery, arglwydd Normanaidd Penfro, mewn cadwyn o amddiffynfeydd a redai o Benfro i Sir Gaerfyrddin: Caeriw, Bonville’s Court, Amroth, Pentywyn, Llanmilo a Thalacharn.[[cite:cb22-fenton-amroth]] Ysgrifennodd y Comisiwn Brenhinol i gastell carreg bach gael ei godi wedyn tua 500 llath i’r de-ddwyrain o’r domen. Nid oes dim ohono ar ôl bron ond porth wedi’i adfer yn helaeth, a all ddyddio o ddechrau’r bedwaredd ganrif ar ddeg, a thyfodd yn dŷ ‘ar ddull castell’.[[cite:cb22-rcahmw-amroth]]",
        "## Elliotiaid Earwere",
        "Am ganrifoedd perthynai’r tŷ i’r Elliotiaid, a oedd wedi ymsefydlu yno, ym marn Fenton, tua thri chan mlynedd cyn ei amser ef.[[cite:cb22-fenton-amroth]] Yn yr unfed ganrif ar bymtheg galwodd John Leland ef yn ‘a faire place longing to the Eliottes’, ac yn 1670 talodd John Elliott o Eareweare dreth ar bum aelwyd.[[cite:cb22-fenton-amroth,cb22-cadw-amroth]] Mae cyntedd blaen â gwaith carreg o’r bymthegfed ganrif yn ôl pob tebyg, ac ystafell gromennog, wedi goroesi o’r tŷ cynnar. Fe’i hailgodwyd i raddau helaeth ddechrau’r ddeunawfed ganrif, ac mae braslun o 1770 yn dangos tŷ rhyw Miss Owen â chanllaw bylchog ac agoriad pigfain mawr ar y llawr cyntaf.[[cite:cb22-cadw-amroth]]",
        "## Nelson yn Amroth",
        "Yn 1790 prynwyd Amroth gan y Cyrnol Ackland, gan wraig o dras yr Elliotiaid.[[cite:cb22-cadw-amroth,cb22-fenton-amroth]] Ysgrifennodd Fenton iddo ‘gadw’r hen gyntedd yn ofalus’ a throi seler gwrw gromennog, y credai mai carchar y castell ydoedd, yn ystafell fwyta, a chadw gerddi a muriau ffrwythau rhwng y tŷ a’r traeth.[[cite:cb22-fenton-amroth]] Croesawodd Ackland Nelson a’r Fonesig Hamilton yma, a gosod plac ar nenfwd yr ystafell fwyta i gofio Trafalgar.[[cite:cb22-cadw-amroth]] Gorffennodd Fenton, a adwaenai’r tŷ yn amser Ackland, ei hanes: ‘Mae’n amhosibl gadael Amroth heb hiraeth’.[[cite:cb22-fenton-amroth]]",
        "## Blynyddoedd Diweddarach",
        "Wedi Ackland aeth y tŷ i’r Biddulphiaid ac yna i’r Bevaniaid. O tua 1851 bu am gyfnod byr yn wallgofdy dan ryw Dr Norton, ac efallai i’r capel gael ei ychwanegu bryd hynny. Roedd gan deulu Fussell ef o 1861, a’r Arglwydd Kylsant o 1898.[[cite:cb22-cadw-amroth]] Erbyn 1930 roedd yn ffermdy. Yn yr Ail Ryfel Byd fe’i meddiannwyd a’i gam-drin, ac er 1969 bu’n llety gwyliau, gyda maes carafanau yn y tiroedd.[[cite:cb22-cadw-amroth]]",
        "Mae haneswyr wedi gofyn faint o gastell a fu Amroth erioed. Galwodd D. J. C. King ef yn ‘dŷ heb amddiffynfeydd â chyntedd go urddasol’, ac mae’r dystiolaeth am gastell canoloesol ar y safle yn dal yn denau.[[cite:cb22-gh-amroth]] Rhestrodd Cadw ef yn Radd I fel tŷ o darddiad canoloesol â chyntedd deulawr, ac am y modd y tyfodd yn y ddeunawfed ganrif yn blasty ar ddull castell.[[cite:cb22-cadw-amroth]]",
        "## Amroth Heddiw",
        "Yn Amroth bellach y mae Llwybr Arfordir Sir Benfro yn dechrau, y llwybr 186 milltir sy’n rhedeg o ffin Sir Gaerfyrddin i Draeth Poppit ger Aberteifi.[[cite:g17-wo-pembs-path]] Mae cerddwyr sy’n cychwyn o’r fan hon yn mynd heibio i hen dŷ Earwere, y domen wrth eglwys Sant Elidyr, ac, ar drai, bonion y fforest a foddwyd ar y traeth a groesodd meibion Gruffudd liw nos ar eu ffordd i Ddinbych-y-pysgod.[[cite:cb22-fenton-amroth,cb22-rcahmw-amroth]]",
        "## Rhagor i’w Ddarllen",
        "-> battle-tenby-taken-by-night.html | Cipio Dinbych-y-pysgod liw nos, 1153",
        "-> place-tenby-castle.html | Castell Dinbych-y-pysgod",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-teilo.html | Teilo",
        "-> place-carew-castle.html | Castell Caeriw",
        "-> place-laugharne-castle.html | Castell Talacharn",
    ],
)


# ======================================================================
LONG["banc-y-betws"] = dict(
    en=[
        "Banc y Betws is a castle mound in the parish of Llangyndeyrn, in the valley of the Gwendraeth Fach in Carmarthenshire, near the farm of Tygwyn.[[cite:cb22-cadw-bettws,cb22-gh-bettws]] It is a tall earthen mound, ditched all round, and no document names its builder. But it stands in the old commote of Cydweli, a land fought over for two hundred years between the princes of Deheubarth and the Norman lords of Kidwelly, and in a parish that its people long believed had been the home of Welsh princes.[[cite:cb22-lloyd-cydweli,cb22-lewis-llangyndeyrn]]",
        "|| Stands | Near Tygwyn, in the parish of Llangyndeyrn[[cite:cb22-gh-bettws,cb22-cadw-bettws]]",
        "|| Kind | A medieval castle mound (motte) and ditch[[cite:cb22-cadw-bettws]]",
        "|| Size | About 9 metres high; Cadw’s record gives 20 feet high and 60 feet from lip to lip[[cite:cb22-gh-bettws,cb22-cadw-bettws]]",
        "|| Commote | Cydweli, in Ystrad Tywi[[cite:cb22-lloyd-cydweli]]",
        "|| Protected | Scheduled monument CM124, since 5 July 1951[[cite:cb22-cadw-bettws]]",
        "## The Mound",
        "The mound is oval and flat-topped, about 40 metres from east to west and 35 metres from north to south, and about 9 metres high.[[cite:cb22-gh-bettws]] Cadw’s record describes it as ‘20ft high and … saucer shaped, 60ft from lip to lip’, for the top is dished.[[cite:cb22-cadw-bettws]] The Royal Commission called it a ring motte, and saw no sign of any further works round it.[[cite:cb22-gh-bettws]]",
        "In 1983 the Dyfed Archaeological Trust found it in good condition, apart from its east face, which had been quarried about thirty years before. A ditch about 15 feet wide and at most 6 feet deep still runs round it, except on the north, where it has been filled in and taken into the field.[[cite:cb22-gh-bettws]] In 1985 it was covered by large trees and showed no sign of recent damage.[[cite:cb22-gh-bettws]] It was scheduled in 1951 as a monument of national importance, well preserved, which may still add to what is known about how the land was defended in the Middle Ages.[[cite:cb22-cadw-bettws]]",
        "## Castell y Domen",
        "Banc y Betws is not the only castle mound in the parish. At Pont Antwn stands Castell y Domen, a steep-sided, flat-topped mound about 30 metres across and about 5.5 metres high, with an oval top 17 to 20 metres across.[[cite:cb22-gh-domen]] On the north it stands above steep slopes down to the floor of the valley of the Gwendraeth Fach; elsewhere it has a ditch and an outer bank, and the whole work is some 50 metres across. It too is a scheduled monument.[[cite:cb22-gh-domen]]",
        "## The Commote of Cydweli",
        "Llangyndeyrn lay in Cydweli, one of the three commotes of the third cantref of Ystrad Tywi. J. E. Lloyd wrote that this cantref was called Cantref Eginog in the old lists, though men knew it only by its commotes: Cydweli, Carnwyllion and Gŵyr, the land between the Tywi and the Llwchwr.[[cite:cb22-lloyd-cydweli]] The name Cydweli is very old; Nennius gives it as Cetgueli. Some have taken it from the personal name Cadwal, others from the meeting of the waters of the Gwendraeth Fach and the Gwendraeth Fawr.[[cite:t3b-morgan-kidwelly]]",
        "After 1106 the king gave the commote of Cydweli to Roger, Bishop of Salisbury, the justiciar of England, who built a castle ‘at the spot where the Lesser Gwendraeth falls into the sea’, to guard the road to Carmarthen. A borough of Norman, English and Flemish townsmen grew up round it.[[cite:cb22-lloyd-kidwelly]] The mounds up the valley at Banc y Betws and Pont Antwn stand on the same river, in the land that the castle of Kidwelly was raised to rule.[[cite:cb22-gh-bettws,cb22-gh-domen,lp-kidwelly-coflein]]",
        "## Gwenllian and the Lord Rhys",
        "The Welsh did not let Cydweli go. In 1136, while her husband Gruffudd ap Rhys was away in Gwynedd seeking help, ‘his wife Gwenllian, who was a daughter of the king of Gwynedd, took the field against the foreigner and marched against the castle and town of Kidwelly’.[[cite:cb22-lloyd-gwenllian]] A little north of the town she was met by Maurice of London, and she was killed with her young son Morgan. Lloyd wrote that ‘patriotism has lovingly preserved her memory in the name, still borne by the battlefield, of Maes Gwenllian’.[[cite:cb22-lloyd-gwenllian]]",
        "Her sons carried on the fight. In 1150 Cadell ap Gruffudd carried his war into the region of Cydweli, and his brothers Maredudd and Rhys used their hold on it to cross the Llwchwr into Gower.[[cite:cb22-lloyd-cadell]] The youngest of them, the Lord Rhys, took Cydweli from its Norman lord, William of London, and in 1190 ‘strengthened his hold upon the region … by rebuilding the ruined fortress which was its centre’.[[cite:cb22-lloyd-1190]] Then in 1216, when Llywelyn the Great shared out Deheubarth among the princes of the south at Aberdyfi, Rhys Gryg, a son of the Lord Rhys, was given Cantref Mawr and Cantref Bychan, ‘and therewith Cydweli and Carnwyllion’.[[cite:cb22-lloyd-1216]]",
        "Kidwelly changed hands again and again. Gruffudd ap Rhys surprised and took the town and castle in 1114, and in 1148 Cadell came out of Carmarthen with a strong force and laid waste the country round it.[[cite:f17c-lewis-kidwelly]] The castle was in Norman hands again by 1201, was retaken by Rhys Gryg in 1215 and by Llywelyn the Great in 1231, and the Normans won it back only by 1244.[[cite:kw-cadw-lb]] In 1233 Gruffudd, son of Llywelyn the Great, set fire to the town on his way to Carmarthen.[[cite:f17c-lewis-kidwelly]] No record says who raised the mound at Banc y Betws, or when, but it stood through all of these wars in the land they were fought for.[[cite:cb22-cadw-bettws,cb22-lloyd-cydweli]]",
        "## The Parish of Cyndeyrn",
        "Llangyndeyrn takes its name from its saint, Cyndeyrn. The writers on the saints of Wales held that its church was dedicated to Cyndeyrn son of Cyngar, of the line of Ceredig ab Cunedda Wledig, and not to St Kentigern; his festival was kept on 25 July, when a fair was held in the parish.[[cite:sp-cyndeyrn-ab-cyngar-lbs]] Another old record, in the Iolo Manuscripts, says that ‘Cyndeyrn, the son of Gwrtheyrn Gwrthenau, was a saint in Llangyndeyrn in Cidweli, where his church is, and where he lies buried’.[[cite:sp-cyndeyrn-ab-cyngar-gwrtheyrn]] The parish also had a chapel of Saint Dyddgen, whose ruins with a square tower stood on high ground.[[cite:sp-cyndeyrn-ab-cyngar-dyddgen]]",
        "Samuel Lewis wrote in 1849 that the parish had 2,624 people (from the census of 1841) and was ‘thought to have been anciently the residence either of some of the native princes of South Wales, or of some chieftain of distinction’. The remains of an old mansion called Hen Blas, the old hall, by then turned into a stable, seemed to bear this out.[[cite:cb22-lewis-llangyndeyrn]] The church of St Cyndeyrn was ‘spacious and plain’, with one of the finest churchyards in the country. The parish had coal, iron and limestone, with a ridge of excellent limestone and fine black and speckled marble that was sent to Bristol.[[cite:cb22-lewis-llangyndeyrn]]",
        "## Henry Dwnn and Owain Glyndŵr",
        "Llangyndeyrn had its part in the great rising of Owain Glyndŵr. Henry Dwnn of Croesasgwrn in the parish, who was descended from Llywelyn ap Gwrgan, lord of Kidwelly, had served in France and in Ireland, and by 1403 he was with Owain.[[cite:stenc-glyndwr-a]] Owain wrote to him in Latin as ‘our very dear and entirely well beloved Henri Don’. Henry was with Owain at the taking of Carmarthen in July 1403, and he attacked Kidwelly three times, on 3 October with French and Breton help; Cadw records the castle besieged by him in 1403.[[cite:stenc-glyndwr-a,kw-cadw-lb]] He was pardoned in 1413 and died in November 1416.[[cite:stenc-glyndwr-a]]",
        "## Banc y Betws Today",
        "The mound is protected as a scheduled monument.[[cite:cb22-cadw-bettws,cb22-gh-bettws]] With Castell y Domen at Pont Antwn, the castle of Kidwelly at the river mouth, and the field of Maes Gwenllian nearby, it belongs to a valley where the princes of Deheubarth fought for two centuries to hold their own land.[[cite:cb22-gh-domen,cb22-lloyd-gwenllian,cb22-lloyd-1190]]",
        "## More to Read",
        "-> place-kidwelly.html | Kidwelly Castle",
        "-> person-gwenllian.html | Gwenllian",
        "-> battle-maes-gwenllian.html | The battle of Maes Gwenllian, 1136",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> story-glyndwr.html | The rising of Owain Glyndŵr",
    ],
    cy=[
        "Tomen castell ym mhlwyf Llangyndeyrn yw Banc y Betws, yn nyffryn Gwendraeth Fach yn Sir Gaerfyrddin, ger fferm Tygwyn.[[cite:cb22-cadw-bettws,cb22-gh-bettws]] Tomen bridd uchel ydyw, â ffos o’i hamgylch, ac nid oes dogfen yn enwi’r sawl a’i cododd. Ond saif yng nghwmwd Cydweli gynt, gwlad yr ymladdwyd amdani am ddau gan mlynedd rhwng tywysogion Deheubarth ac arglwyddi Normanaidd Cydweli, ac mewn plwyf y credai ei bobl yn hir iddo fod yn gartref i dywysogion Cymru.[[cite:cb22-lloyd-cydweli,cb22-lewis-llangyndeyrn]]",
        "|| Saif | Ger Tygwyn, ym mhlwyf Llangyndeyrn[[cite:cb22-gh-bettws,cb22-cadw-bettws]]",
        "|| Math | Tomen castell (mwnt) a ffos ganoloesol[[cite:cb22-cadw-bettws]]",
        "|| Maint | Tua 9 metr o uchder; mae cofnod Cadw yn rhoi 20 troedfedd o uchder a 60 troedfedd o ymyl i ymyl[[cite:cb22-gh-bettws,cb22-cadw-bettws]]",
        "|| Cwmwd | Cydweli, yn Ystrad Tywi[[cite:cb22-lloyd-cydweli]]",
        "|| Gwarchodaeth | Heneb gofrestredig CM124, er 5 Gorffennaf 1951[[cite:cb22-cadw-bettws]]",
        "## Y Domen",
        "Mae’r domen yn hirgron a gwastad ei phen, tua 40 metr o’r dwyrain i’r gorllewin a 35 metr o’r gogledd i’r de, a thua 9 metr o uchder.[[cite:cb22-gh-bettws]] Mae cofnod Cadw yn ei disgrifio’n ‘20 troedfedd o uchder ac ar ffurf soser, 60 troedfedd o ymyl i ymyl’, oherwydd mae pant yn ei phen.[[cite:cb22-cadw-bettws]] Galwodd y Comisiwn Brenhinol hi’n fwnt cylch, ac ni welodd arwydd o waith pellach o’i chwmpas.[[cite:cb22-gh-bettws]]",
        "Yn 1983 cafodd Ymddiriedolaeth Archaeolegol Dyfed hi mewn cyflwr da, heblaw ei hwyneb dwyreiniol, a gloddiwyd am gerrig tua deng mlynedd ar hugain ynghynt. Rhed ffos tua 15 troedfedd o led ac 6 troedfedd o ddyfnder ar y mwyaf o’i hamgylch o hyd, ond ar y gogledd, lle cafodd ei llenwi a’i chymryd i’r cae.[[cite:cb22-gh-bettws]] Yn 1985 roedd coed mawr drosti, heb arwydd o ddifrod diweddar.[[cite:cb22-gh-bettws]] Fe’i cofrestrwyd yn 1951 yn heneb o bwys cenedlaethol, mewn cyflwr da, a all ychwanegu eto at yr hyn a wyddys am amddiffyn y wlad yn yr Oesoedd Canol.[[cite:cb22-cadw-bettws]]",
        "## Castell y Domen",
        "Nid Banc y Betws yw’r unig domen castell yn y plwyf. Ym Mhont Antwn saif Castell y Domen, tomen serth a gwastad ei phen tua 30 metr ar draws a thua 5.5 metr o uchder, a’i chopa hirgron 17 i 20 metr ar draws.[[cite:cb22-gh-domen]] Ar y gogledd saif uwchben llethrau serth i lawr i lawr dyffryn Gwendraeth Fach; mewn mannau eraill mae ganddi ffos a chlawdd allanol, a’r gwaith cyfan tua 50 metr ar draws. Heneb gofrestredig yw hithau hefyd.[[cite:cb22-gh-domen]]",
        "## Cwmwd Cydweli",
        "Gorweddai Llangyndeyrn yng Nghydweli, un o dri chwmwd trydydd cantref Ystrad Tywi. Ysgrifennodd J. E. Lloyd mai Cantref Eginog oedd enw’r cantref hwn yn yr hen restrau, er mai wrth ei gymydau yn unig yr adwaenid ef: Cydweli, Carnwyllion a Gŵyr, y wlad rhwng Tywi a Llwchwr.[[cite:cb22-lloyd-cydweli]] Mae’r enw Cydweli yn hen iawn; mae Nennius yn ei roi fel Cetgueli. Mae rhai wedi’i darddu o’r enw personol Cadwal, eraill o gymer dyfroedd Gwendraeth Fach a Gwendraeth Fawr.[[cite:t3b-morgan-kidwelly]]",
        "Wedi 1106 rhoddodd y brenin gwmwd Cydweli i Roger, Esgob Salisbury, ustus Lloegr, a gododd gastell ‘yn y fan lle mae’r Wendraeth Fach yn disgyn i’r môr’, i warchod y ffordd i Gaerfyrddin. Tyfodd bwrdeistref o drefwyr Normanaidd, Seisnig a Fflemaidd o’i amgylch.[[cite:cb22-lloyd-kidwelly]] Saif y tomenni i fyny’r dyffryn ym Manc y Betws a Phont Antwn ar yr un afon, yn y wlad y codwyd castell Cydweli i’w rheoli.[[cite:cb22-gh-bettws,cb22-gh-domen,lp-kidwelly-coflein]]",
        "## Gwenllian a’r Arglwydd Rhys",
        "Ni adawodd y Cymry i Gydweli fynd. Yn 1136, tra oedd ei gŵr Gruffudd ap Rhys i ffwrdd yng Ngwynedd yn ceisio cymorth, ‘aeth ei wraig Gwenllian, merch brenin Gwynedd, i’r maes yn erbyn yr estron a gorymdeithio yn erbyn castell a thref Cydweli’.[[cite:cb22-lloyd-gwenllian]] Ychydig i’r gogledd o’r dref daeth Maurice de Londres i’w chwrdd, a lladdwyd hi gyda’i mab ifanc Morgan. Ysgrifennodd Lloyd fod ‘gwladgarwch wedi cadw’i chof yn annwyl yn yr enw sydd gan faes y frwydr o hyd, Maes Gwenllian’.[[cite:cb22-lloyd-gwenllian]]",
        "Daliodd ei meibion ati i ymladd. Yn 1150 dygodd Cadell ap Gruffudd ei ryfel i ardal Cydweli, a defnyddiodd ei frodyr Maredudd a Rhys eu gafael arni i groesi Llwchwr i Ŵyr.[[cite:cb22-lloyd-cadell]] Cipiodd yr ieuengaf ohonynt, yr Arglwydd Rhys, Gydweli oddi ar ei harglwydd Normanaidd, William de Londres, ac yn 1190 ‘cryfhaodd ei afael ar yr ardal … drwy ailgodi’r gaer adfeiliedig a oedd yn ganolbwynt iddi’.[[cite:cb22-lloyd-1190]] Yna yn 1216, pan rannodd Llywelyn Fawr Ddeheubarth rhwng tywysogion y De yn Aberdyfi, cafodd Rhys Gryg, mab i’r Arglwydd Rhys, y Cantref Mawr a’r Cantref Bychan, ‘a chyda hwy Gydweli a Charnwyllion’.[[cite:cb22-lloyd-1216]]",
        "Newidiodd Cydweli ddwylo dro ar ôl tro. Cipiodd Gruffudd ap Rhys y dref a’r castell yn ddirybudd yn 1114, ac yn 1148 daeth Cadell allan o Gaerfyrddin gyda llu cryf ac anrheithio’r wlad o’i chwmpas.[[cite:f17c-lewis-kidwelly]] Roedd y castell yn nwylo’r Normaniaid eto erbyn 1201, fe’i hadenillwyd gan Rys Gryg yn 1215 a chan Lywelyn Fawr yn 1231, ac ni chafodd y Normaniaid ef yn ôl tan 1244.[[cite:kw-cadw-lb]] Yn 1233 rhoddodd Gruffudd, mab Llywelyn Fawr, y dref ar dân ar ei ffordd i Gaerfyrddin.[[cite:f17c-lewis-kidwelly]] Nid oes cofnod yn dweud pwy a gododd y domen ym Manc y Betws, na phryd, ond safodd drwy’r holl ryfeloedd hyn yn y wlad yr ymladdwyd amdani.[[cite:cb22-cadw-bettws,cb22-lloyd-cydweli]]",
        "## Plwyf Cyndeyrn",
        "Mae Llangyndeyrn yn cymryd ei enw o’i sant, Cyndeyrn. Barnai’r ysgrifenwyr ar saint Cymru i’w eglwys gael ei chysegru i Gyndeyrn fab Cyngar, o linach Ceredig ab Cunedda Wledig, ac nid i Sant Kentigern; cedwid ei ŵyl ar 25 Gorffennaf, pan gynhelid ffair yn y plwyf.[[cite:sp-cyndeyrn-ab-cyngar-lbs]] Dywed hen gofnod arall, yn Llawysgrifau Iolo, fod ‘Cyndeyrn fab Gwrtheyrn Gwrthenau yn sant yn Llangyndeyrn yng Nghydweli, lle mae ei eglwys, a lle y’i claddwyd’.[[cite:sp-cyndeyrn-ab-cyngar-gwrtheyrn]] Roedd gan y plwyf hefyd gapel i Santes Dyddgen, a’i adfeilion â thŵr sgwâr yn sefyll ar dir uchel.[[cite:sp-cyndeyrn-ab-cyngar-dyddgen]]",
        "Ysgrifennodd Samuel Lewis yn 1849 fod gan y plwyf 2,624 o bobl (yn ôl cyfrifiad 1841) a’i fod ‘yn cael ei dybio’n gartref gynt naill ai i rai o dywysogion brodorol De Cymru, neu i ryw bennaeth o fri’. Roedd olion hen blasty a elwid yr Hen Blas, wedi’i droi’n stabl erbyn hynny, fel petaent yn cadarnhau hynny.[[cite:cb22-lewis-llangyndeyrn]] Roedd eglwys Sant Cyndeyrn yn ‘eang a phlaen’, gydag un o’r mynwentydd harddaf yn y wlad. Roedd gan y plwyf lo, haearn a chalchfaen, gyda chrib o galchfaen rhagorol a marmor du a brith cain a anfonid i Fryste.[[cite:cb22-lewis-llangyndeyrn]]",
        "## Harri Dwnn ac Owain Glyndŵr",
        "Bu gan Langyndeyrn ei ran yng ngwrthryfel mawr Owain Glyndŵr. Roedd Harri Dwnn o Groesasgwrn yn y plwyf, a oedd o linach Llywelyn ap Gwrgan, arglwydd Cydweli, wedi gwasanaethu yn Ffrainc ac yn Iwerddon, ac erbyn 1403 roedd gydag Owain.[[cite:stenc-glyndwr-a]] Ysgrifennodd Owain ato yn Lladin fel ‘ein hannwyl iawn a’n llwyr garedig Henri Don’. Roedd Harri gydag Owain pan gipiwyd Caerfyrddin ym mis Gorffennaf 1403, ac ymosododd ar Gydweli dair gwaith, ar 3 Hydref gyda chymorth Ffrancod a Llydawyr; mae Cadw yn cofnodi iddo warchae ar y castell yn 1403.[[cite:stenc-glyndwr-a,kw-cadw-lb]] Cafodd bardwn yn 1413 a bu farw ym mis Tachwedd 1416.[[cite:stenc-glyndwr-a]]",
        "## Banc y Betws Heddiw",
        "Gwarchodir y domen yn heneb gofrestredig.[[cite:cb22-cadw-bettws,cb22-gh-bettws]] Gyda Chastell y Domen ym Mhont Antwn, castell Cydweli yn aber yr afon, a maes Maes Gwenllian gerllaw, perthyn i ddyffryn lle bu tywysogion Deheubarth yn ymladd am ddwy ganrif i ddal eu tir eu hunain.[[cite:cb22-gh-domen,cb22-lloyd-gwenllian,cb22-lloyd-1190]]",
        "## Rhagor i’w Ddarllen",
        "-> place-kidwelly.html | Castell Cydweli",
        "-> person-gwenllian.html | Gwenllian",
        "-> battle-maes-gwenllian.html | Brwydr Maes Gwenllian, 1136",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> story-glyndwr.html | Gwrthryfel Owain Glyndŵr",
    ],
)


# ======================================================================
LONG["barland-motte"] = dict(
    en=[
        "Barland Motte is a small earthen castle in the hills of eastern Radnorshire, in the old parish of Old Radnor, which the Cymry call Pencraig.[[cite:cb22-cadw-barland,cb22-lewis-oldradnor]] It is a low oval mound in the corner of a larger enclosure, set above a steep valley. No chronicle names it, and no lord is recorded as building it. But it lies in a borderland where the princes of Wales and the Marcher lords of Radnor faced each other for two hundred years, and where, it was long believed, the Welsh held out at Burfa after the English came.[[cite:cb22-williams-oldradnor,cb22-lloyd-radnor]]",
        "|| Stands | In the parish of Old Radnor, in the old township of Barland and Burfa[[cite:cb22-cadw-barland,cb22-williams-oldradnor]]",
        "|| Kind | A castle mound (motte) and bailey, or perhaps a fallen tower[[cite:cb22-cadw-barland,cb22-gh-barland]]",
        "|| Size | Mound about 3 metres high and 25 by 23 metres; bailey about 50 by 60 metres[[cite:cb22-cadw-barland]]",
        "|| Lordship | Radnor[[cite:cb22-lloyd-radnor,cb22-williams-oldradnor]]",
        "|| Protected | Scheduled monument RD143, since 22 March 1989[[cite:cb22-cadw-barland]]",
        "## The Mound and Its Bailey",
        "The mound is oval and well preserved, about 3 metres high and 25 metres by 23 metres, with a flattish top about 12 metres by 6 metres. It stands in the south-east corner of a roughly rectangular bailey, about 50 metres from east to west and 60 metres from north to south, above a steep valley to the south-east.[[cite:cb22-cadw-barland]] The bailey is marked by a low bank on the north-west, a gully on the north, and natural slopes on the other sides.[[cite:cb22-cadw-barland]]",
        "The Royal Commission measured the mound at 23 to 26 metres across and 3.2 metres high, on the south edge of an enclosure about 50 metres square, with a ditch about 13 metres wide on the north and a stepped bank on the north-west.[[cite:cb22-gh-barland]] It thought that the bank and the mound might both be the remains of tumbled buildings. The historian of the border castles, Paul Remfry, went further: he wrote that the ‘motte’ is really the ruin of a fallen rectangular tower, from a castle of the hunting-lodge kind, perhaps built of stone from the start.[[cite:cb22-gh-barland]] Cadw scheduled it in 1989, as a site likely to hold evidence of when it was built and how it was used.[[cite:cb22-cadw-barland]]",
        "## Barland and Burfa",
        "In the old days the great parish of Old Radnor was made up of townships, and Jonathan Williams, the historian of Radnorshire, named them: Bareland and Burfa, Ednol, Evenjobb and Newcastle, Harpton and Wolfpits, Kinnerton and Salford, Old Radnor and Burlingjobb, Walton and Womaston. The parish also held seven manors, and one of them was the manor of Bareland and Burfa.[[cite:cb22-williams-oldradnor]] Samuel Lewis, in 1849, counted the township of Evenjobb with Barland, and 1,744 people (from the census of 1841) in the whole parish, on 10,069 acres crossed by the Somergill and by the Hindwell brook, which flows from a small lake full of trout and eels.[[cite:cb22-lewis-oldradnor]] Among the charities of the parish was a rent of £1 a year from a farm named Barland, left to the poor by givers whose names were not known.[[cite:cb22-lewis-oldradnor]]",
        "Williams also wrote that Burfa ‘remained a British post for some time after’ the coming of the English: a place where the Britons, the forefathers of the Cymry, held on in the eastern hills.[[cite:cb22-williams-oldradnor]] Later Burfa had one of the fine timber houses for which Radnorshire is known. Peter Smith, the historian of the houses of the Welsh countryside, named Burfa among the houses built with close-set timbers after about 1570, and wrote that ‘some of the most elaborate Welsh timber building is to be found in Radnor’.[[cite:bk-timber-houses-powys-figs]]",
        "## Old Radnor",
        "The mother church and the old castle of the parish stood at Old Radnor. Its Welsh names were Maesyfed Hen, Old Radnor, and Pen-y-graig or Pencraig, from its church and its hall on the top of a high rock.[[cite:cb22-williams-oldradnor,cb22-lewis-oldradnor]] Williams wrote that south of the churchyard was a round space in a deep moat, which had been the base of the keep of a castle or a palace, and that foundations of buildings had often been dug up there.[[cite:cb22-williams-oldradnor]] A modern study of the moated sites of the March has suggested that this round moat, beside an oval churchyard, may be a llys and a llan side by side, the court of a Welsh lord next to his church.[[cite:bk-moated-manor-sites-tr-rad]]",
        "The church is dedicated to St Stephen. Lewis called it ‘a spacious and venerable structure’, with a lofty tower of six bells, a screen of richly carved oak across the nave and the aisles, a great carved organ case, and a font roughly carved out of a single stone.[[cite:cb22-lewis-oldradnor]] One of the parish’s sons was John Lewis, born in the parish of Old Radnor, who died about 1615 and whose History was written to defend the traditional history of Wales against critics such as Polydore Vergil.[[cite:jl-dwb]]",
        "## Cruker Castle",
        "Gerald of Wales passed this way in 1188, and he wrote of a castle called Cruker, two miles from Radnor. Sir Richard Colt Hoare, who translated Gerald, placed it at Old Radnor, anciently called Pen-y-craig or Pen-crug from its rocky height, and took the name Cruker to come from Crug-caerau, the mound of the fortifications.[[cite:tf2711-gerald-cruker]] Lewis was not so sure, and wrote that Hoare had made the identification ‘but not satisfactorily’.[[cite:cb22-lewis-oldradnor]]",
        "## The Lordship of Radnor",
        "The castles of this district were raised in the struggle for Radnor. In Domesday Book Radnor is described as ‘Wasta’, waste land.[[cite:cb22-williams-oldradnor]] A castle was first recorded there in Domesday as a possession of the crown, though the early records do not always make clear whether Old or New Radnor is meant.[[cite:f8b-cpat-radnor]] About 1095 Philip of Briouze was established at Radnor, which J. E. Lloyd called ‘no longer debatable border land, but the centre of a Norman lordship’.[[cite:cb22-lloyd-radnor]] The Welsh name Maesyfed itself is old: some old manuscripts write it Maeshyfaidd, and some have held that it was named after Hyfaidd Hir, one of the three exiled princes of the Triads who were made kings for their prowess in war. Others read it as ‘the drinking land’, because the little river Somergill sinks into the earth near New Radnor.[[cite:b3f-morgan-radnor]]",
        "The princes of Wales came back again and again. In 1188 the Lord Rhys met Archbishop Baldwin at Radnor as he came into Wales to preach the Crusade, ‘thus asserting his authority over the lords of Elfael’ and the lands round about.[[cite:cb22-lloyd-radnor]] There, Gerald wrote, Einion son of Einion Clud, prince of Elfael, who had married a daughter of Rhys, took the cross.[[cite:f8b-gerald-radnor]] In 1196 Rhys came again with a great host, swept over Radnor Forest, fell on Radnor and utterly defeated Roger Mortimer and Hugh de Say, with forty of their knights falling.[[cite:cb22-lloyd-1196,f8b-cpat-radnor]]",
        "The castle of Radnor was later held by Llywelyn the Great. In 1216 King John took it and partly destroyed it; Llywelyn sacked it in 1231, and the Earl of Cornwall rebuilt it in 1233. In 1264 it was damaged by Llywelyn ap Gruffudd and Simon de Montfort, and in 1401 Owain Glyndŵr sacked the castle and the town.[[cite:f8b-cpat-radnor]] That August, the Glyndŵr Society’s timeline says, Owain went on from New Radnor to Montgomery and Welshpool.[[cite:k5-ogs-1401]]",
        "## Barland Today",
        "Barland Motte is protected as a scheduled monument.[[cite:cb22-cadw-barland]] It is a quiet place now, but it keeps the shape of the border world: a mound in a bailey above a steep valley, in a township whose name joined it to Burfa, which stayed a British post for some time after the English came, and in the parish of Old Radnor, with its old church on the rock.[[cite:cb22-cadw-barland,cb22-williams-oldradnor,cb22-lewis-oldradnor]]",
        "## More to Read",
        "-> battle-radnor.html | The battle of Radnor, 1196",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> place-colwyn-castle.html | Colwyn Castle, in Elfael",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> place-aberedw-castle.html | Aberedw Castle",
    ],
    cy=[
        "Castell pridd bach ym mryniau dwyrain Sir Faesyfed yw Tomen Barland, ym mhlwyf Pencraig gynt, a elwir yn Saesneg Old Radnor.[[cite:cb22-cadw-barland,cb22-lewis-oldradnor]] Tomen hirgron isel ydyw yng nghornel clostir mwy, uwchben dyffryn serth. Nid oes cronicl yn ei henwi, ac nid oes cofnod o arglwydd yn ei chodi. Ond gorwedd mewn gororau lle bu tywysogion Cymru ac arglwyddi’r Mers ym Maesyfed yn wynebu ei gilydd am ddau gan mlynedd, a lle, yn ôl hen gred, y daliodd y Cymry eu tir ym Murfa wedi i’r Saeson ddod.[[cite:cb22-williams-oldradnor,cb22-lloyd-radnor]]",
        "|| Saif | Ym mhlwyf Pencraig, yn hen drefgordd Barland a Burfa[[cite:cb22-cadw-barland,cb22-williams-oldradnor]]",
        "|| Math | Mwnt a beili, neu efallai dŵr a syrthiodd[[cite:cb22-cadw-barland,cb22-gh-barland]]",
        "|| Maint | Tomen tua 3 metr o uchder a 25 wrth 23 metr; beili tua 50 wrth 60 metr[[cite:cb22-cadw-barland]]",
        "|| Arglwyddiaeth | Maesyfed[[cite:cb22-lloyd-radnor,cb22-williams-oldradnor]]",
        "|| Gwarchodaeth | Heneb gofrestredig RD143, er 22 Mawrth 1989[[cite:cb22-cadw-barland]]",
        "## Y Domen a’i Beili",
        "Mae’r domen yn hirgron ac mewn cyflwr da, tua 3 metr o uchder a 25 wrth 23 metr, gyda chopa gweddol wastad tua 12 wrth 6 metr. Saif yng nghornel dde-ddwyreiniol beili tua phetryal, tua 50 metr o’r dwyrain i’r gorllewin a 60 metr o’r gogledd i’r de, uwchben dyffryn serth i’r de-ddwyrain.[[cite:cb22-cadw-barland]] Nodir y beili gan glawdd isel ar y gogledd-orllewin, ceunant ar y gogledd, a llethrau naturiol ar yr ochrau eraill.[[cite:cb22-cadw-barland]]",
        "Mesurodd y Comisiwn Brenhinol y domen yn 23 i 26 metr ar draws a 3.2 metr o uchder, ar ymyl ddeheuol clostir tua 50 metr wrth 50 metr, gyda ffos tua 13 metr o led ar y gogledd a chlawdd grisiog ar y gogledd-orllewin.[[cite:cb22-gh-barland]] Tybiai y gallai’r clawdd a’r domen fod yn olion adeiladau a syrthiodd. Aeth hanesydd cestyll y gororau, Paul Remfry, ymhellach: ysgrifennodd mai adfail tŵr petryal a syrthiodd yw’r ‘mwnt’ mewn gwirionedd, o gastell o fath porthdy hela, wedi’i godi o garreg o’r dechrau efallai.[[cite:cb22-gh-barland]] Cofrestrodd Cadw ef yn 1989, fel safle sy’n debyg o gadw tystiolaeth o bryd y’i codwyd a sut y’i defnyddiwyd.[[cite:cb22-cadw-barland]]",
        "## Barland a Burfa",
        "Gynt roedd plwyf mawr Pencraig wedi’i rannu’n drefgorddau, ac enwodd Jonathan Williams, hanesydd Sir Faesyfed, hwy: Bareland a Burfa, Ednol, Evenjobb a Newcastle, Harpton a Wolfpits, Kinnerton a Salford, Pencraig a Burlingjobb, Walton a Womaston. Roedd saith maenor hefyd yn y plwyf, ac un ohonynt oedd maenor Bareland a Burfa.[[cite:cb22-williams-oldradnor]] Cyfrifodd Samuel Lewis, yn 1849, drefgordd Evenjobb gyda Barland, a 1,744 o bobl (yn ôl cyfrifiad 1841) yn y plwyf i gyd, ar 10,069 erw a groesir gan afon Somergill a nant Hindwell, sy’n llifo o lyn bach llawn brithyll a llyswennod.[[cite:cb22-lewis-oldradnor]] Ymysg elusennau’r plwyf roedd rhent o £1 y flwyddyn o fferm o’r enw Barland, a adawyd i’r tlodion gan roddwyr nad oedd eu henwau’n hysbys.[[cite:cb22-lewis-oldradnor]]",
        "Ysgrifennodd Williams hefyd ‘i Burfa aros yn amddiffynfa Frythonig am beth amser wedyn’, wedi i’r Saeson ddod: lle y daliodd y Brythoniaid, hynafiaid y Cymry, eu gafael yn y bryniau dwyreiniol.[[cite:cb22-williams-oldradnor]] Yn ddiweddarach roedd gan Burfa un o’r tai pren cain y mae Sir Faesyfed yn enwog amdanynt. Enwodd Peter Smith, hanesydd tai cefn gwlad Cymru, Burfa ymysg y tai a godwyd â choed agos at ei gilydd wedi tua 1570, ac ysgrifennodd fod ‘peth o’r gwaith adeiladu pren mwyaf addurnedig yng Nghymru i’w gael ym Maesyfed’.[[cite:bk-timber-houses-powys-figs]]",
        "## Pencraig",
        "Ym Mhencraig y safai mam-eglwys a hen gastell y plwyf. Ei enwau Cymraeg oedd Maesyfed Hen, a Phen-y-graig neu Bencraig, o’i eglwys a’i lys ar ben craig uchel.[[cite:cb22-williams-oldradnor,cb22-lewis-oldradnor]] Ysgrifennodd Williams fod llecyn crwn mewn ffos ddofn i’r de o’r fynwent, a fu’n sail i orthwr castell neu lys, a bod sylfeini adeiladau wedi’u cloddio yno’n aml.[[cite:cb22-williams-oldradnor]] Mae astudiaeth fodern o safleoedd ffosedig y Mers wedi awgrymu y gall y ffos gron hon, wrth ymyl mynwent hirgron, fod yn llys a llan ochr yn ochr, llys arglwydd Cymreig wrth ymyl ei eglwys.[[cite:bk-moated-manor-sites-tr-rad]]",
        "Cysegrwyd yr eglwys i Sant Steffan. Galwodd Lewis hi’n ‘adeilad eang a hybarch’, gyda thŵr uchel o chwe chloch, sgrin o dderw cerfiedig cyfoethog ar draws corff yr eglwys a’r eiliau, cas organ mawr cerfiedig, a bedyddfaen wedi’i naddu’n arw o un garreg.[[cite:cb22-lewis-oldradnor]] Un o feibion y plwyf oedd John Lewis, a aned ym mhlwyf Pencraig ac a fu farw tua 1615, ac yr ysgrifennwyd ei Hanes i amddiffyn hanes traddodiadol Cymru rhag beirniaid fel Polydore Vergil.[[cite:jl-dwb]]",
        "## Castell Cruker",
        "Teithiodd Gerallt Gymro y ffordd hon yn 1188, ac ysgrifennodd am gastell o’r enw Cruker, ddwy filltir o Faesyfed. Rhoddodd Syr Richard Colt Hoare, a gyfieithodd Gerallt, ef ym Mhencraig, a elwid gynt yn Ben-y-graig neu Ben-crug o’i huchder creigiog, a thybiodd fod yr enw Cruker yn dod o Grug-caerau, tomen yr amddiffynfeydd.[[cite:tf2711-gerald-cruker]] Nid oedd Lewis mor sicr, ac ysgrifennodd i Hoare wneud yr uniaethu ‘ond nid yn foddhaol’.[[cite:cb22-lewis-oldradnor]]",
        "## Arglwyddiaeth Maesyfed",
        "Codwyd cestyll yr ardal hon yn y frwydr am Faesyfed. Yn Llyfr Domesday disgrifir Maesyfed fel ‘Wasta’, tir diffaith.[[cite:cb22-williams-oldradnor]] Cofnodwyd castell yno gyntaf yn Domesday fel eiddo’r goron, er nad yw’r hen gofnodion bob amser yn dangos ai Pencraig ynteu Maesyfed Newydd a olygir.[[cite:f8b-cpat-radnor]] Tua 1095 roedd Philip de Breos wedi ymsefydlu ym Maesyfed, a alwodd J. E. Lloyd ‘nid tir y ffin a ymleddid amdano mwyach, ond canolfan arglwyddiaeth Normanaidd’.[[cite:cb22-lloyd-radnor]] Mae’r enw Cymraeg Maesyfed ei hun yn hen: mae rhai hen lawysgrifau’n ei ysgrifennu’n Maeshyfaidd, a barnai rhai iddo gael ei enwi ar ôl Hyfaidd Hir, un o dri thywysog alltud y Trioedd a wnaed yn frenhinoedd am eu gwrhydri mewn rhyfel. Mae eraill yn ei ddarllen fel ‘y tir yfed’, am fod afon fach Somergill yn suddo i’r ddaear ger Maesyfed Newydd.[[cite:b3f-morgan-radnor]]",
        "Daeth tywysogion Cymru yn ôl dro ar ôl tro. Yn 1188 cyfarfu’r Arglwydd Rhys â’r Archesgob Baldwin ym Maesyfed wrth iddo ddod i Gymru i bregethu’r Groesgad, ‘gan ddangos felly ei awdurdod dros arglwyddi Elfael’ a’r tiroedd o amgylch.[[cite:cb22-lloyd-radnor]] Yno, meddai Gerallt, y cymerodd Einion fab Einion Clud, tywysog Elfael, a oedd wedi priodi merch i Rys, y groes.[[cite:f8b-gerald-radnor]] Yn 1196 daeth Rhys eto gyda llu mawr, ysgubo dros Fforest Clud, syrthio ar Faesyfed a threchu’n llwyr Roger Mortimer a Hugh de Say, a deugain o’u marchogion yn syrthio.[[cite:cb22-lloyd-1196,f8b-cpat-radnor]]",
        "Yn ddiweddarach daliwyd castell Maesyfed gan Lywelyn Fawr. Yn 1216 cipiodd y Brenin John ef a’i ddinistrio’n rhannol; anrheithiodd Llywelyn ef yn 1231, ac ailgododd Iarll Cernyw ef yn 1233. Yn 1264 fe’i difrodwyd gan Lywelyn ap Gruffudd a Simon de Montfort, ac yn 1401 anrheithiodd Owain Glyndŵr y castell a’r dref.[[cite:f8b-cpat-radnor]] Y mis Awst hwnnw, medd llinell amser Cymdeithas Owain Glyndŵr, aeth Owain ymlaen o Faesyfed Newydd i Drefaldwyn a’r Trallwng.[[cite:k5-ogs-1401]]",
        "## Barland Heddiw",
        "Gwarchodir Tomen Barland yn heneb gofrestredig.[[cite:cb22-cadw-barland]] Lle tawel ydyw bellach, ond mae’n cadw siâp byd y gororau: tomen mewn beili uwchben dyffryn serth, mewn trefgordd yr oedd ei henw’n ei chysylltu â Burfa, a arhosodd yn amddiffynfa Frythonig am gyfnod wedi dyfod y Saeson, ac ym mhlwyf Pencraig, a’i hen eglwys ar y graig.[[cite:cb22-cadw-barland,cb22-williams-oldradnor,cb22-lewis-oldradnor]]",
        "## Rhagor i’w Ddarllen",
        "-> battle-radnor.html | Brwydr Maesyfed, 1196",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> place-colwyn-castle.html | Castell Colwyn, yn Elfael",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> place-aberedw-castle.html | Castell Aberedw",
    ],
)


# ======================================================================
# New places (none of the seven had a place before).
PLACES = [
    ("aber-castle-mound", "Aber Castle Mound (Pen y Mwd)", "Pen y Mwd, Abergwyngregyn", "medieval", 53.23392, -4.01449, "by 1211", "castle", "",
     "The castle mound at Abergwyngregyn beside the court of the princes of Gwynedd, where Siwan died in 1237 and Prince Dafydd in 1246.",
     "Y domen gastell yn Abergwyngregyn wrth lys tywysogion Gwynedd, lle bu farw Siwan yn 1237 a’r Tywysog Dafydd yn 1246."),
    ("aberedw-castle", "Aberedw Castle", "Castell Aberedw", "medieval", 52.11713, -3.35025, "1284–85", "castle", "",
     "The mound and the small square castle where the Edw meets the Wye, near the cave where Llywelyn ap Gruffudd sheltered before he was betrayed in December 1282.",
     "Y domen a’r castell bach sgwâr lle mae Edw’n cwrdd â Gwy, ger yr ogof lle cysgododd Llywelyn ap Gruffudd cyn ei fradychu ym mis Rhagfyr 1282."),
    ("aberyscir-castle", "Aberyscir Castle", "Castell Aberysgir", "medieval", 51.95551, -3.45618, "12th century", "castle", "",
     "A castle mound by Aberyscir church, across the Yscir from the Roman fort of Y Gaer, seat of the manor whose lords became the Welsh family of the bard Hywel Swrdwal.",
     "Tomen gastell wrth eglwys Aberysgir, dros afon Ysgir o gaer Rufeinig Y Gaer, canolfan y faenor y daeth ei harglwyddi’n deulu Cymreig y bardd Hywel Swrdwal."),
    ("albro-castle", "Albro Castle", "Castell Albro", "industrial", 52.0883, -4.68652, "1839–40", "castle", "",
     "Not a medieval castle but the Cardigan Union workhouse of 1839–40 above St Dogmaels, one of the least altered workhouses in Wales.",
     "Nid castell canoloesol ond wyrcws Undeb Aberteifi o 1839–40 uwchben Llandudoch, un o’r wyrcysau lleiaf newidiedig yng Nghymru."),
    ("amroth-castle", "Amroth Castle", "Castell Amroth", "medieval", 51.7339, -4.65197, "medieval", "castle", "",
     "The old house of Earwere by the sea at Amroth, tied by tradition to Cadwgan ap Bleddyn’s Christmas feast, and visited by Nelson and Lady Hamilton.",
     "Hen dŷ Earwere ger y môr yn Amroth, a gysylltir gan draddodiad â gwledd Nadolig Cadwgan ap Bleddyn, ac a groesawodd Nelson a’r Fonesig Hamilton."),
    ("banc-y-betws", "Banc y Betws Castle Mound", "Tomen Banc y Betws", "medieval", 51.81645, -4.23791, "medieval", "castle", "",
     "A tall castle mound at Llangyndeyrn in the valley of the Gwendraeth Fach, in the commote of Cydweli fought over by the princes of Deheubarth.",
     "Tomen gastell uchel yn Llangyndeyrn yn nyffryn Gwendraeth Fach, yng nghwmwd Cydweli yr ymladdodd tywysogion Deheubarth amdano."),
    ("barland-motte", "Barland Motte", "Tomen Barland", "medieval", 52.25002, -3.05456, "medieval", "castle", "",
     "A small mound and bailey in the parish of Old Radnor (Pencraig), in the borderland fought over by the Lord Rhys and the lords of Radnor.",
     "Tomen a beili bach ym mhlwyf Pencraig, yn y gororau yr ymladdodd yr Arglwydd Rhys ac arglwyddi Maesyfed amdanynt."),
]

# Pictures. Amroth, Aberedw (church) and Banc y Betws (Llangyndeyrn church) are already in src/photo_files.json; the other four
# are Commons files still to be fetched into photo_files.json by the lead (names given with spaces, as on Commons).
PHOTOS = {
    "aber-castle-mound": ("Pen y Mwd, Abergwyngregyn - geograph.org.uk - 226648.jpg", "Pen y Mwd, the castle mound at Abergwyngregyn",
                          "Pen y Mwd, y domen gastell yn Abergwyngregyn", "Oliver Dixon, CC BY-SA 2.0"),
    "aberedw-castle": ("Aberedw Castle (1284-85) - geograph.org.uk - 8136528.jpg", "The remains of Aberedw Castle above the Wye",
                       "Olion Castell Aberedw uwchben afon Gwy", "Fabian Musto, CC BY-SA 2.0"),
    "aberyscir-castle": ("St Mary and St Cynidr, Aberyscir (geograph 4488932).jpg", "The church of St Mary and St Cynidr, Aberyscir, beside the castle mound",
                         "Eglwys y Santes Fair a Sant Cynidr, Aberysgir, wrth y domen gastell", "Philip Pankhurst, CC BY-SA 2.0"),
    "albro-castle": ("Cardigan Workhouse - geograph.org.uk - 299555.jpg", "Albro Castle, the old Cardigan Union workhouse",
                     "Castell Albro, hen wyrcws Undeb Aberteifi", "ceridwen, CC BY-SA 2.0"),
    "amroth-castle": ("Amroth_Castle_(geograph_2668806).jpg", "Amroth Castle by the sea", "Castell Amroth ger y môr", "Stuart Logan, CC BY-SA 2.0"),
    "banc-y-betws": ("Llangyndeyrn Parish Church - geograph.org.uk - 978330.jpg", "The church of St Cyndeyrn, Llangyndeyrn",
                     "Eglwys Sant Cyndeyrn, Llangyndeyrn", "Dylan Moore, CC BY-SA 2.0"),
    "barland-motte": ("Clearing and motte at Barland - geograph.org.uk - 900544.jpg", "The clearing and the motte at Barland",
                      "Y llannerch a’r domen yn Barland", "Trevor Rickard, CC BY-SA 2.0"),
}
