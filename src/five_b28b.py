"""Five-minute top-ups, batch b28b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (London, 1911)",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Llundain, 1911)")
_LL = ("Lloyd, 1911", "Lloyd, 1911")
_L1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LBS = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints (London, 1907–13)",
        "S. Baring-Gould a J. Fisher, The Lives of the British Saints (Llundain, 1907–13)")
_LBSS = ("Lives of the British Saints", "Lives of the British Saints")
_WCD = ("P. C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993)",
        "P. C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993)")
_WS = ("Bartrum, WCD", "Bartrum, WCD")
_WCDU = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"
_GER = ("Gerald of Wales, The Itinerary through Wales, translated by Sir Richard Colt Hoare (Everyman edition)",
        "Gerallt Gymro, The Itinerary through Wales, cyfieithiad Syr Richard Colt Hoare (argraffiad Everyman)")
_GS = ("Gerald of Wales", "Gerallt Gymro")
_GU = "https://archive.org/details/itinerarythroug00girauoft"
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
_LS = ("Lewis, 1849", "Lewis, 1849")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales",
        "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DS = ("DWB", "Y Bywgraffiadur")

# ---------------------------------------------------------------- Lloyd
_c("f28b-lloyd1-frontinus", _LL, "The Roman Conquest, in A History of Wales, vol. 1", _LLOYD,
   ("On the return of Cerialis in AD 74 Vespasian sent Sextus Julius Frontinus, author of works on the art of war "
    "and on aqueducts, a man who joined literary and practical ability, of a noble simplicity of character, who gave "
    "Domitian no reasonable cause of offence yet would not flatter, and who declined a monument, saying the expense "
    "was needless since his memory would endure if his life deserved it; two or three lines of the Agricola are the "
    "sole record of a very important series of campaigns ending about AD 78 in the complete occupation of south "
    "Wales; of his work all that can be said is that it was never necessary to repeat it.",
    "Pan ddychwelodd Cerialis yn 74 OC anfonodd Vespasian Sextus Julius Frontinus, awdur gweithiau ar gelfyddyd "
    "rhyfel ac ar draphontydd dŵr, gŵr a gyfunai ddysg a gallu ymarferol, o gymeriad syml ac urddasol, na roddodd "
    "achos teg i Domitian ddigio ac eto na fyddai’n gwenieithu, ac a wrthododd gofeb gan ddweud bod y gost yn "
    "ddiangen, gan y parhâi ei goffa os oedd ei fywyd yn ei haeddu; dwy neu dair llinell yn yr Agricola yw’r unig "
    "gofnod o gyfres bwysig iawn o ymgyrchoedd a ddaeth i ben tua 78 OC â meddiannu de Cymru’n llwyr; am ei waith, "
    "y cyfan y gellir ei ddweud yw na fu angen byth ei wneud eto."), _L1)
_c("f28b-lloyd1-isca", _LL, "Roman Wales: Isca and Venta Silurum, in A History of Wales, vol. 1", _LLOYD,
   ("Isca was named from the river Usk (Wysg), which winds past it to the sea, and a British settlement there before "
    "the Romans is unlikely; a building found in 1877 held four coins of Vespasian; the main evidence is of the second "
    "and third centuries, when it was the standing camp of the Second Augustan Legion, a sister fortress to Deva, and "
    "so took the Welsh name Caerllion; a few miles east lay a different atmosphere: Caerwent, Venta Silurum, a tribal "
    "centre before Rome, with no sign of a garrison, a place of peaceful resort and habitation where luxury was not "
    "unknown, its walls probably raised late in the Roman period when each city became a camp of refuge; the Roman "
    "villa is all but absent from Wales save near Caerleon, though one was found at Llantwit Major in 1888.",
    "Enwyd Isca ar ôl afon Wysg, sy’n troelli heibio iddi i’r môr, ac nid yw’n debyg bod tref Frythonig yno cyn y "
    "Rhufeiniaid; cafwyd pedwar darn arian o oes Vespasian mewn adeilad a ddarganfuwyd yn 1877; perthyn y prif dystiolaeth "
    "i’r ail a’r drydedd ganrif, pan oedd yn wersyll sefydlog yr Ail Leng Awgwstaidd, chwaer-gaer i Deva, ac felly y "
    "cafodd yr enw Cymraeg Caerllion; ychydig filltiroedd i’r dwyrain roedd awyrgylch gwahanol: Caer-went, Venta "
    "Silurum, canolfan y llwyth cyn Rhufain, heb arwydd o garsiwn, lle o fyw heddychlon lle nad oedd moethusrwydd yn "
    "ddieithr, a’i muriau’n debyg o fod wedi’u codi’n hwyr yn y cyfnod Rhufeinig pan aeth pob dinas yn lloches; prin "
    "iawn yw’r fila Rufeinig yng Nghymru ac eithrio ger Caerllion, er i un gael ei chanfod yn Llanilltud Fawr yn 1888."),
   _L1)
_c("f28b-lloyd1-brych", _LL, "The Tribal Divisions of Wales: Brycheiniog, in A History of Wales, vol. 1", _LLOYD,
   ("Brycheiniog reached from Buellt and Elfael in the north to Gwent and Morgannwg in the south, all Brecknockshire save "
    "Buellt; from the earliest time of Welsh tradition it was an independent realm, its later kings tracing their "
    "descent from Brychan through his son Rhain Dremrudd, so that Brychan may be regarded as the real founder of the "
    "dynasty; the pedigree is corrupt, but in the seventh century Awst seems to have ruled, later Tewdwr ap Rhain and "
    "Elwystl ab Awst shared the kingdom, and in the age of Alfred it was held by Elise ap Tewdwr; it kept its "
    "independence until the tenth century was well advanced; three cantrefs, two named Cantref Selyf and Cantref "
    "Tewdos, suggesting a division between co-heirs; the chief royal seat was Talgarth, where Brychan is said to have "
    "held state, guarding the vale of Llynfi; Trecastell near Llywel and Ystrad Yw in the valley of the Rhiangoll were "
    "other strongholds; Cynog son of Brychan, the chief saint, was buried at Merthyr Cynog; Cynidr, a grandson of "
    "Brychan, held Y Clas ar Wy, Glasbury; Llangors was an old clas on the banks of Llyn Syfaddan.",
    "Ymestynnai Brycheiniog o Fuellt ac Elfael yn y gogledd i Went a Morgannwg yn y de, holl Sir Frycheiniog ac eithrio "
    "Buellt; o gyfnod cynharaf traddodiad Cymru roedd yn deyrnas annibynnol, a’i brenhinoedd diweddarach yn olrhain eu "
    "llinach i Frychan drwy ei fab Rhain Dremrudd, fel y gellir ystyried Brychan yn wir sylfaenydd y llinach; mae’r ach "
    "yn llwgr, ond yn y seithfed ganrif mae’n ymddangos mai Awst a deyrnasai, yn ddiweddarach rhannodd Tewdwr ap Rhain "
    "ac Elwystl ab Awst y deyrnas, ac yn oes Alfred Elise ap Tewdwr oedd yn ei dal; cadwodd ei hannibyniaeth hyd yn "
    "ddwfn i’r ddegfed ganrif; tri chantref, dau ohonynt dan yr enwau Cantref Selyf a Chantref Tewdos, sy’n awgrymu "
    "rhaniad rhwng cyd-etifeddion; y brif lys oedd Talgarth, lle dywedir i Frychan gadw llys, gan warchod dyffryn "
    "Llynfi; roedd Trecastell ger Llywel ac Ystrad Yw yng nghwm Rhiangoll yn gadarnleoedd eraill; claddwyd Cynog fab "
    "Brychan, y prif sant, ym Merthyr Cynog; daliai Cynidr, ŵyr Brychan, y Clas ar Wy; roedd Llan-gors yn hen glas ar "
    "lannau Llyn Syfaddan."), _L1)
_c("f28b-lloyd1-916", _LL, "The Age of the Sea-Rovers, in A History of Wales, vol. 1", _LLOYD,
   ("Elise ap Tewdwr of Brycheiniog, of the line of old Brychan, feared for his crown and, with Hyfaidd of Dyfed, Hywel "
    "of Glywysing and Brochwel and Ffernfael of Gwent, placed himself under the protection of Alfred, as Asser "
    "describes; in the early summer of AD 916 Æthelflæd invaded Brycheiniog, stormed a royal stronghold near Llyn "
    "Safaddon and captured the queen and a number of the court, the reigning king being probably Tewdwr ab Elise; "
    "Tewdwr has dealings with Bishop Llibio of Llandaf (927–929) and once witnesses with Hywel Dda at Athelstan’s court; "
    "a crannog was found in Llangorse Lake, but the remains were too scanty to fix its age.",
    "Ofnai Elise ap Tewdwr o Frycheiniog, o linach yr hen Frychan, am ei goron, a chyda Hyfaidd o Ddyfed, Hywel o "
    "Glywysing a Brochwel a Ffernfael o Went rhoddodd ei hun dan nawdd Alfred, fel y disgrifia Asser; ddechrau haf 916 "
    "OC goresgynnodd Æthelflæd Frycheiniog, cipio caer frenhinol ger Llyn Syfaddan a dal y frenhines a nifer o’r llys, a "
    "Thewdwr ab Elise, yn ôl pob tebyg, oedd y brenin; mae Tewdwr yn ymwneud â’r Esgob Llibio o Landaf (927–929) ac yn "
    "dyst unwaith gyda Hywel Dda yn llys Athelstan; cafwyd crannog yn Llyn Syfaddan, ond roedd yr olion yn rhy brin i "
    "bennu ei hoed."), _L1)
_c("f28b-lloyd1-augustine", _LL, "The Struggle of the Cymry and the English, in A History of Wales, vol. 1", _LLOYD,
   ("Probably in AD 602 or 603 Augustine met the leading clergy of the Britons at Augustine’s Oak, probably Aust near "
    "the Severn estuary; a second conference was attended by seven British bishops and many learned men, chiefly from "
    "the monastery of Bangor under abbot Dunod; Augustine asked that they adopt the Roman Easter, complete baptism as "
    "at Rome and join him in preaching to the English, and they would consent to none of these nor accept him as "
    "archbishop; Bede kept, from a British source, the story of the hermit who told the Britons to hear Augustine if he "
    "rose to meet them and to have nothing to do with him if he kept his seat, and Augustine did not rise; the real "
    "stumbling-block was Augustine’s claim to supremacy over churches whose origin lay far back in the past; Bede told "
    "the battle of Chester to show that Augustine’s warning was fulfilled; Bede says Augustine (died 604 or 605) had "
    "died long before, which points to 610–616; the Harleian annals give 613.",
    "Yn 602 neu 603 OC, yn ôl pob tebyg, cyfarfu Awstin â phrif glerigwyr y Brythoniaid yn Nerwen Awstin, Aust ger aber "
    "Hafren yn ôl pob tebyg; daeth saith esgob Brythonig a llawer o wŷr dysgedig i ail gynhadledd, yn bennaf o fynachlog "
    "Bangor dan yr abad Dunod; gofynnodd Awstin iddynt gadw’r Pasg Rhufeinig, cwblhau bedydd fel yn Rhufain ac ymuno ag "
    "ef i bregethu i’r Saeson, ac ni chytunent i ddim o’r rhain na’i dderbyn yn archesgob; cadwodd Beda, o ffynhonnell "
    "Frythonig, hanes y meudwy a ddywedodd wrth y Brythoniaid am wrando ar Awstin os codai i’w cyfarfod a pheidio â "
    "chael dim i’w wneud ag ef os arhosai ar ei eistedd, ac ni chododd Awstin; y gwir faen tramgwydd oedd honiad Awstin "
    "i awdurdod dros eglwysi yr oedd eu dechreuad ymhell yn ôl; adroddodd Beda frwydr Caer i ddangos i rybudd Awstin ddod "
    "yn wir; dywed Beda fod Awstin (bu farw 604 neu 605) wedi marw ers tro, sy’n pwyntio at 610–616; rhydd annalau "
    "Harley 613."), _L1)
_c("f28b-lloyd1-rhodri", _LL, "The Age of the Sea-Rovers: Rhodri Mawr and his sons, in A History of Wales, vol. 1",
   _LLOYD,
   ("Rhodri added Seisyllwg (Ceredigion and Ystrad Tywi) soon after 872, when Gwgon, last king of Ceredigion, was "
    "drowned; his wife Angharad was Gwgon’s sister; at his death he held all north Wales and the south save Dyfed, "
    "Brycheiniog, Gwent and Glywysing; in 856 he killed the Danish leader Horm; the ‘gueith diu sul’ in Môn in 877 was "
    "followed by his taking refuge in Ireland; next year he fell with his son or brother Gwriad to the English, and a "
    "later rout of the English was hailed as God’s vengeance for him; he left six sons, of whom only Anarawd, Cadell "
    "and Merfyn are named in contemporary records (Jesus College MS 20 gives the others as Aidan, Meurig, Morgant); "
    "Anarawd took Anglesey and the adjacent parts of Gwynedd, Cadell most probably a domain in the south where his "
    "descendants ruled for many generations, and of Merfyn nothing is recorded but his death; Asser shows the sons a "
    "vigorous brood working strenuously together, so that Hyfaidd, Elise, Hywel, Brochwel and Ffernfael sought Alfred’s "
    "protection; Hywel son of Cadell and his brother Clydog ruled Seisyllwg, divided between them; Hywel married Elen, "
    "daughter of Llywarch ap Hyfaidd of Dyfed, and after Clydog’s death Seisyllwg and Dyfed together formed "
    "Deheubarth, from the Dyfi to the Tawe.",
    "Ychwanegodd Rhodri Seisyllwg (Ceredigion ac Ystrad Tywi) yn fuan wedi 872, pan foddwyd Gwgon, brenin olaf "
    "Ceredigion; roedd ei wraig Angharad yn chwaer i Gwgon; ar ei farw daliai holl ogledd Cymru a’r de ac eithrio Dyfed, "
    "Brycheiniog, Gwent a Glywysing; yn 856 lladdodd Horm, arweinydd y Daniaid; wedi ‘gueith diu sul’ ym Môn yn 877 aeth "
    "i loches yn Iwerddon; y flwyddyn wedyn syrthiodd ef a’i fab neu ei frawd Gwriad i’r Saeson, a chyfarchwyd trechu’r "
    "Saeson yn ddiweddarach fel dial Duw drosto; gadawodd chwe mab, a dim ond Anarawd, Cadell a Merfyn a enwir mewn "
    "cofnodion cyfoes (rhydd Llawysgrif Coleg Iesu 20 y lleill fel Aidan, Meurig, Morgant); cymerodd Anarawd Fôn a’r "
    "rhannau cyfagos o Wynedd, Cadell yn ôl pob tebyg diriogaeth yn y de lle bu ei ddisgynyddion yn llywodraethu am "
    "genedlaethau lawer, ac am Ferfyn ni chofnodir dim ond ei farw; dengys Asser y meibion yn deulu egnïol a gydweithiai’n "
    "daer, fel y ceisiodd Hyfaidd, Elise, Hywel, Brochwel a Ffernfael nawdd Alfred; llywodraethai Hywel fab Cadell a’i "
    "frawd Clydog Seisyllwg, wedi’i rhannu rhyngddynt; priododd Hywel Elen, merch Llywarch ap Hyfaidd o Ddyfed, ac wedi "
    "marw Clydog ffurfiodd Seisyllwg a Dyfed gyda’i gilydd Ddeheubarth, o Ddyfi i Dawe."), _L1)
_c("f28b-lloyd2-1157", _LL, "Owain Gwynedd: the campaign of 1157, in A History of Wales, vol. 2", _LLOYD,
   ("The war on Owain was probably resolved at the Council of Northampton on 17 July 1157; Henry had the support of "
    "Cadwaladr, given an estate at Ness in Shropshire, of Madog ap Maredudd, his brother Iorwerth the Red and Hywel of "
    "Arwystli; he reduced the levy to lengthen its service; William fitz Alan, sheriff of Shropshire, brought bowmen "
    "from the border; Owain with his sons Dafydd and Cynan took post at Basingwerk, Dinas Basing, at the north end of "
    "Wat’s Dyke barring the road to Rhuddlan, the sons holding the wood to the west as far as Hawarden; Henry fitz "
    "Henry held lands in Narberth and Pebidiog; Robert fitz Stephen, son of Stephen, constable of Cardigan in 1136, "
    "and Nest, succeeded at Cardigan, held lands in Cemais and gave Llanfyrnach on the Taf to Slebech; the terms were "
    "homage and hostages, the sheriffs of London paying 72s. for apparel for Owain’s hostages; Cadwaladr was restored, "
    "Tegeingl given up, Rhuddlan entrusted to Hugh of Beauchamp and Basingwerk fortified; Henry gave the monks of "
    "Basingwerk the vill of Glossop, perhaps a thank-offering for his escape in the woods; Owain’s sun was clouded, "
    "‘yet it was but a temporary obscuration; in a few years the clouds which had gathered are seen slowly to "
    "disperse and his career ends as brilliantly as it had begun’.",
    "Penderfynwyd ar y rhyfel yn erbyn Owain yng Nghyngor Northampton ar 17 Gorffennaf 1157, yn ôl pob tebyg; cafodd "
    "Harri gefnogaeth Cadwaladr, a gafodd ystad yn Ness yn Swydd Amwythig, Madog ap Maredudd, ei frawd Iorwerth Goch a "
    "Hywel o Arwystli; lleihaodd y llu er mwyn ymestyn ei wasanaeth; daeth William fitz Alan, siryf Swydd Amwythig, â "
    "saethwyr o’r ffin; safodd Owain gyda’i feibion Dafydd a Chynan yn Ninas Basing, ym mhen gogleddol Clawdd Wat ar y "
    "ffordd i Ruddlan, a’r meibion yn dal y coed i’r gorllewin hyd Benarlâg; daliai Henry fitz Henry diroedd yn Arberth "
    "a Phebidiog; olynodd Robert fitz Stephen, mab Stephen, cwnstabl Aberteifi yn 1136, a Nest, yn Aberteifi, daliai "
    "diroedd yng Nghemais a rhoddodd Lanfyrnach ar Daf i Slebets; yr amodau oedd gwrogaeth a gwystlon, a thalodd "
    "siryfion Llundain 72s. am ddillad i wystlon Owain; adferwyd Cadwaladr, ildiwyd Tegeingl, rhoddwyd Rhuddlan yng "
    "ngofal Hugh o Beauchamp a chadarnhawyd Dinas Basing; rhoddodd Harri faenor Glossop i fynaich Dinas Basing, efallai "
    "o ddiolch am ddianc yn y coed; cymylwyd haul Owain, ond dros dro yn unig, ac ymhen ychydig flynyddoedd chwalodd y "
    "cymylau a daeth ei yrfa i ben mor ddisglair ag y dechreuodd."), _L2)
_c("f28b-lloyd2-brecon", _LL, "The Norman conquest of Brycheiniog, in A History of Wales, vol. 2", _LLOYD,
   ("From 1088 Bernard of Neufmarché, by his marriage with Nest, daughter of Osbern fitz Richard, undertook the "
    "conquest of the ancient realm of Brychan; he ruled Brycheiniog until about 1125; his chief castle stood where the "
    "Honddu falls into the Usk, called by the Welsh Aberhonddu and by the English Brecon; before 1106 he had founded a "
    "borough there and given Battle Abbey the means to establish a cell; a monk of Battle named Roger obtained the "
    "church of St John the Evangelist near the castle and, for his maintenance, the site of the old Roman fort at the "
    "meeting of the Ysgir and the Usk.",
    "O 1088 ymgymerodd Bernard de Neufmarché, drwy ei briodas â Nest, merch Osbern fitz Richard, â goresgyn hen deyrnas "
    "Brychan; llywodraethodd Frycheiniog hyd tua 1125; safai ei brif gastell lle mae’r Honddu’n cwympo i’r Wysg, a "
    "alwai’r Cymry’n Aberhonddu a’r Saeson yn Brecon; cyn 1106 roedd wedi sefydlu bwrdeistref yno a rhoi’r modd i Abaty "
    "Battle sefydlu cell; cafodd mynach o Battle o’r enw Roger eglwys Sant Ioan yr Efengylwr ger y castell ac, i’w "
    "gynnal, safle’r hen gaer Rufeinig lle mae’r Ysgir yn cwrdd â’r Wysg."), _L2)

# ---------------------------------------------------------------- Gerald
_c("f28b-gerald-caerleon", _GS, "Of the progress by the castle of Usk and Caerleon (Itinerary, I.5)", _GER,
   ("Caerleon, the city of legions, was of undoubted antiquity and handsomely built of masonry with courses of brick by "
    "the Romans; Gerald saw immense palaces once with gilded roofs, a tower of prodigious size, remarkable hot baths, "
    "relics of temples and theatres, all within fine walls, parts still standing; within and without the walls, "
    "underground buildings, aqueducts and passages, and stoves sending heat through narrow tubes up the side walls; "
    "Julius and Aaron, after martyrdom, were buried there, each with a church; of old there were three fine churches, "
    "one to Julius with nuns, one to Aaron with canons, and the third the metropolitan church of Wales.",
    "Roedd Caerllion, dinas y llengoedd, yn hen yn ddi-os ac wedi’i hadeiladu’n hardd o waith maen gyda rhesi o frics gan "
    "y Rhufeiniaid; gwelodd Gerallt balasau enfawr a fu ag aur ar eu toeau, tŵr anferth, baddonau poeth rhyfeddol, olion "
    "temlau a theatrau, i gyd o fewn muriau gwych, rhannau ohonynt yn dal i sefyll; o fewn ac oddi allan i’r muriau, "
    "adeiladau tanddaearol, dyfrffosydd a thramwyfeydd, a ffwrneisi’n anfon gwres drwy bibellau cul i fyny’r muriau; "
    "claddwyd Iŵl ac Aaron yno wedi eu merthyrdod, a phob un ag eglwys; gynt roedd tair eglwys wych, un i Iŵl gyda lleianod, "
    "un i Aaron gyda chanoniaid, a’r drydedd yn brif eglwys Cymru."), _GU)
_c("f28b-gerald-barry", _GS, "Barri Island (Itinerary, I.6), with the editor’s note", _GER,
   ("Near Cardiff is a small island called Barri, from St Baroc, who once lived there and whose remains are in a chapel "
    "overgrown with ivy, transferred to a coffin; in a rock near the entrance of the island is a small cavity where, "
    "with the ear applied, a noise is heard like smiths at work, bellows, hammers, grinding of tools and roaring of "
    "furnaces, continued at the ebb and flow of the tides and perhaps caused by the sea under the rocks; the editor’s "
    "note adds that Leland’s ‘fair little chapel’ has disappeared and that Barry Island, since the construction of the "
    "great dock, is connected with the mainland and covered with houses.",
    "Ger Caerdydd mae ynys fechan o’r enw Barri, ar ôl Sant Baroc, a fu’n byw yno ac y mae ei weddillion mewn capel dan "
    "eiddew, wedi’u symud i arch; mewn craig ger mynediad yr ynys mae ceudod bach lle, o roi’r glust wrtho, clywir sŵn fel "
    "gofaint wrth eu gwaith, meginau, morthwylion, llifanu offer a rhuo ffwrneisi, sy’n parhau gyda thrai a llanw ac "
    "efallai’n codi o’r môr dan y creigiau; ychwanega nodyn y golygydd fod ‘capel bach teg’ Leland wedi diflannu a bod "
    "Ynys y Barri, er codi’r doc mawr, wedi’i chysylltu â’r tir mawr ac wedi’i gorchuddio â thai."), _GU)
_c("f28b-gerald-llangors", _GS, "The lake of Brecheinoc (Itinerary, I.2), with the editor’s note", _GER,
   ("In the reign of Henry I, Gruffudd son of Rhys ap Tewdwr, holding one commote, a quarter of the cantref of Caeo, "
    "passed the lake of Brecheinoc in winter, covered with waterfowl, with Milo, earl of Hereford and lord of "
    "Brecheinoc, and Payn fitz John, lord of Ewyas; Milo, in jest, cited the old Welsh saying that if the natural "
    "prince came to the lake and ordered the birds to sing they would obey; the Normans commanded in vain; Gruffudd "
    "knelt toward the east, prayed, and said ‘If thou hast caused me to descend lineally from the natural princes of "
    "Wales, I command these birds in thy name to declare it’, and the birds beat the water with their wings and "
    "proclaimed him; the king is said to have answered that ‘they are known to be the rightful inheritors of this "
    "land’; the editor’s note, quoting the Welsh chronicle, says Gruffudd had been brought up in Ireland from a child "
    "for fear of the king, that about 1113 there was talk through south Wales of him, that Gruffudd ap Cynan received "
    "him joyfully for his father’s sake, that he escaped all the king’s snares and died in 1137 a natural and "
    "honourable death, styled ‘the light, honor, and staie of South Wales’, the bravest, wisest, most merciful, liberal "
    "and just of the princes of Wales, and that by Gwenllian, daughter of Gruffudd ap Cynan, he left the Lord Rhys.",
    "Yn nheyrnasiad Harri I, aeth Gruffudd fab Rhys ap Tewdwr, a ddaliai un cwmwd, chwarter cantref Caeo, heibio i lyn "
    "Brycheiniog yn y gaeaf, a hwnnw’n llawn adar dŵr, gyda Milo, iarll Henffordd ac arglwydd Brycheiniog, a Payn fitz "
    "John, arglwydd Ewias; dyfynnodd Milo, yn gellweirus, yr hen ddywediad Cymreig y byddai’r adar yn ufuddhau pe deuai "
    "tywysog naturiol y wlad at y llyn a gorchymyn iddynt ganu; gorchmynnodd y Normaniaid yn ofer; penliniodd Gruffudd tua’r "
    "dwyrain, gweddïo a dweud, os oedd Duw wedi peri iddo ddisgyn o dywysogion naturiol Cymru, ei fod yn gorchymyn i’r "
    "adar ddatgan hynny, a churodd yr adar y dŵr â’u hadenydd a’i gyhoeddi; dywedir i’r brenin ateb eu bod yn wir "
    "etifeddion y tir; dywed nodyn y golygydd, gan ddyfynnu’r brut, i Ruffudd gael ei fagu yn Iwerddon o’i blentyndod "
    "rhag ofn y brenin, bod sôn amdano drwy dde Cymru tua 1113, i Ruffudd ap Cynan ei dderbyn yn llawen er mwyn ei dad, "
    "iddo ddianc rhag holl faglau’r brenin a marw yn 1137 farwolaeth naturiol ac anrhydeddus, a’i alw’n oleuni, anrhydedd "
    "a chynhaliaeth y Deheubarth, y dewraf, y doethaf, y mwyaf trugarog, hael a chyfiawn o dywysogion Cymru, ac iddo "
    "adael yr Arglwydd Rhys o Wenllian ferch Gruffudd ap Cynan."), _GU)

# ---------------------------------------------------------------- Lives of the British Saints
_c("f28b-lbs2-deiniol", _LBSS, "S. Deiniol or Daniel, Abbot, Bishop, Confessor (vol. 2)", _LBS,
   ("Deiniol was son of Abbot Dunawd (Dinothus) son of Pabo Post Prydyn, by Dwywai daughter of Lleenog; often called "
    "Deiniol Wyn; brother of SS. Cynwyl and Gwarthan and father of S. Deiniolen; Pabo’s family, losing their lands in "
    "the North, were received by Cyngen ab Cadell, king of Powys, whose son Brochwel Ysgythrog married Pabo’s daughter "
    "Arddun; Dunawd founded Bangor Is-coed with Cyngen’s help; Deiniol left for Gwynedd; a poem of 1527 by Sir David "
    "Trevor, parson of Llanallgo, calls him one of the seven blessed cousins and tells how he yoked stags when thieves "
    "stole a ploughman’s oxen; Dafydd ap Gwilym swore ‘Myn delw Deinioel!’; he was probably in Brittany, venerated as "
    "S. Denoual near Matignon, at Plangenoual near Pléneuf and at La Harmoye, where Gildas had a settlement, his statue "
    "at Saint-Denoual being destroyed in 1793, and probably crossed in 547, flying from the Yellow Plague; his feast as "
    "Daniel, bishop of Bennchoir, on 11 September in O’Gorman, Maguire and the martyrologies of Donegal and Tallaght; "
    "the next known bishop after Deiniol the Younger was Elfod, styled archbishop of Gwynedd, who moved his seat to "
    "Bangor Deiniol and died in 809; about 1498 the see held ‘Seynt Danyell’s Isle’, the Skerries.",
    "Roedd Deiniol yn fab i’r Abad Dunawd (Dinothus) fab Pabo Post Prydyn, o Ddwywai ferch Lleenog; fe’i gelwir yn aml "
    "yn Deiniol Wyn; brawd i’r saint Cynwyl a Gwarthan a thad Sant Deiniolen; derbyniwyd teulu Pabo, wedi colli eu "
    "tiroedd yn y Gogledd, gan Gyngen ap Cadell, brenin Powys, a phriododd ei fab Brochwel Ysgithrog Arddun ferch Pabo; "
    "sefydlodd Dunawd Fangor Is-coed gyda chymorth Cyngen; aeth Deiniol i Wynedd; mae cerdd o 1527 gan Syr Dafydd Trefor, "
    "person Llanallgo, yn ei alw’n un o’r saith cefnder gwyn ac yn adrodd sut yr ieuodd geirw pan ddygodd lladron ychen "
    "aradwr; tyngodd Dafydd ap Gwilym ‘Myn delw Deinioel!’; bu yn Llydaw yn ôl pob tebyg, lle’i hanrhydeddir fel Sant "
    "Denoual ger Matignon, yn Plangenoual ger Pléneuf ac yn La Harmoye, lle roedd gan Gildas sefydliad, a dinistriwyd ei "
    "ddelw yn Saint-Denoual yn 1793, a chroesodd yn 547, yn ôl pob tebyg, rhag y Fad Felen; ei ŵyl fel Daniel, esgob "
    "Bennchoir, ar 11 Medi gan O’Gorman, Maguire a merthyrolegau Donegal a Tallaght; yr esgob nesaf a wyddys wedi Deiniol "
    "Ieuaf oedd Elfod, a elwid yn archesgob Gwynedd, a symudodd ei sedd i Fangor Deiniol ac a fu farw yn 809; tua 1498 "
    "daliai’r esgobaeth ‘Seynt Danyell’s Isle’, Ynysoedd y Moelrhoniaid."), "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f28b-lbs2-deiniolen", _LBSS, "S. Deiniol the Younger, Abbot, Confessor (vol. 2)", _LBS,
   ("Deiniol the Younger, also Deiniolfab and Deiniolen, son of Deiniol the Elder, was brought up under his grandfather "
    "at Bangor Is-coed and is said to have succeeded his father as abbot; he founded Llanddeiniolfab in Anglesey and "
    "Llanddeiniolen in Caernarfonshire, each with a holy well (Ffynnon Ddaniel and Ffynnon Ddeiniolen); his festival is "
    "22 November in Welsh calendars of the sixteenth century and later.",
    "Magwyd Deiniol Ieuaf, a elwir hefyd Deiniolfab a Deiniolen, mab Deiniol yr Hynaf, dan ei daid ym Mangor Is-coed, a "
    "dywedir iddo olynu ei dad yn abad; sefydlodd Landdeiniolfab ym Môn a Llanddeiniolen yn Sir Gaernarfon, pob un â "
    "ffynnon sanctaidd (Ffynnon Ddaniel a Ffynnon Ddeiniolen); mae ei ŵyl ar 22 Tachwedd yng nghalendrau Cymreig yr "
    "unfed ganrif ar bymtheg ac wedyn."), "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f28b-lbs2-dunawd", _LBSS, "S. Dunawd (vol. 2)", _LBS,
   ("The monastery of Bangor Is-coed lasted but a short time: Dunawd founded it near the close of his life, his early "
    "life having been spent winning distinction as ‘Pillar of Battle’; A. N. Palmer judged that the brethren lived "
    "apart in wattled huts or dwellings of rough stone scattered over the flat river valley and that the church was "
    "probably of wattle and daub; William of Malmesbury spoke of ‘the half-destroyed walls of churches’ and ‘masses of "
    "ruins’, but from hearsay only; after the battle of Chester the monastery was laid waste; the only church dedicated "
    "to Dunawd is Bangor Is-coed, where a seventeenth-century fresco was believed to represent him.",
    "Byr fu oes mynachlog Bangor Is-coed: fe’i sefydlwyd gan Ddunawd tua diwedd ei oes, wedi iddo dreulio’i ieuenctid yn "
    "ennill bri fel ‘Post Cad’; barnai A. N. Palmer fod y brodyr yn byw ar wahân mewn cytiau plethwaith neu anheddau o "
    "gerrig garw ar wasgar dros wastad y dyffryn, a bod yr eglwys yn debyg o fod o blethwaith a chlai; soniodd William o "
    "Malmesbury am furiau eglwysi hanner-dinistriedig a phentyrrau o adfeilion, ond o glywed yn unig; wedi brwydr Caer "
    "difrodwyd y fynachlog; yr unig eglwys a gysegrwyd i Ddunawd yw Bangor Is-coed, lle credid bod ffresgo o’r ail "
    "ganrif ar bymtheg yn ei ddangos."), "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f28b-lbs3-gwyddyn", _LBSS, "S. Gwyddyn, Hermit (vol. 3)", _LBS,
   ("Gwyddyn or Gwddyn was a hermit at Llanwddyn; Gwely Wddyn, his bed or grave, is a smooth mound on a hill a little "
    "south of the now submerged village, across the Vyrnwy, his cell a recess in the rock near it; Llwybr Wddyn, the "
    "path over the mountain to visit S. Melangell at Pennant, five miles off, is still traced; Sarn Wddyn, his causeway "
    "over the Vyrnwy near the Gwely, is now beneath the lake; the church was first dedicated to Gwyddyn, then to "
    "S. John Baptist, patron of the Knights Hospitallers, who held the manor and church from an early date; the site "
    "of the old village, church and churchyard is covered by Lake Vyrnwy; the new church built by Liverpool about two "
    "miles from the old site was consecrated in 1888, when the original dedication was restored.",
    "Meudwy yn Llanwddyn oedd Gwyddyn neu Wddyn; twmpath llyfn ar fryn ychydig i’r de o’r pentref sydd bellach dan y dŵr, "
    "dros afon Efyrnwy, yw Gwely Wddyn, ei wely neu ei fedd, a’i gell yn gilfach yn y graig gerllaw; mae Llwybr Wddyn, "
    "y llwybr dros y mynydd i ymweld â Santes Melangell ym Mhennant, bum milltir i ffwrdd, i’w ddilyn o hyd; mae Sarn "
    "Wddyn, ei sarn dros Efyrnwy ger y Gwely, bellach dan y llyn; cysegrwyd yr eglwys gyntaf i Wyddyn, yna i Ioan "
    "Fedyddiwr, nawddsant Marchogion yr Ysbyty, a ddaliai’r faenor a’r eglwys o gyfnod cynnar; mae Llyn Efyrnwy’n "
    "gorchuddio safle’r hen bentref, yr eglwys a’r fynwent; cysegrwyd yr eglwys newydd a gododd Lerpwl tua dwy filltir "
    "o’r hen safle yn 1888, pan adferwyd y cysegriad gwreiddiol."), "https://archive.org/details/livesofbritishsa03bariuoft")
_c("f28b-lbs1-beuno", _LBSS, "S. Beuno, Abbot, Confessor (vol. 1)", _LBS,
   ("After the death of Cadfan, Beuno gave Cadwallon a gold sceptre that Cynan son of Brochwel had given him, and "
    "received land at Gwredog in Arfon; as he began a church there a woman with a babe told him the land belonged to "
    "the child’s father and was properly the child’s; Beuno went to Caernarfon to ask for other land or the sceptre and "
    "was refused; beyond the river Seiont, Cadwallon’s cousin Gwyddaint, for his own soul and Cadwallon’s, gave him his "
    "township of Clynnog without tribute or service; the gift is in a confirmatory charter of Edward I (‘quamdiu "
    "fuerit lapis in terra’), and the stone with an incised cross over which it was ratified stood at Bryn Seiont, "
    "Caernarfon, and is now at Bodwyn; Clynnog lies on the north coast of Llŷn under Bwlch Mawr and Gyrn Ddu, with two "
    "cromlechs remaining, the chief between the village and the sea; Beuno had small foundations at Trefdraeth and "
    "Aberffraw; on the seventh day after Easter he saw heaven open and said ‘I see the Trinity, and Peter, and Paul, "
    "and David the innocent, and Daniel, and the saints, and the prophets, and the Apostles and the Martyrs’; he was "
    "buried at Clynnog, his shrine and fountain in repute for many centuries; Leland called the church ‘the fayrest "
    "Chirch yn al Cairarvonshire, as better then Bangor … almost as bigge as S. Davides’, and Pennant ‘the most "
    "magnificent structure of its kind in North Wales’.",
    "Wedi marw Cadfan, rhoddodd Beuno i Gadwallon deyrnwialen aur a gawsai gan Gynan fab Brochwel, a chael tir yng "
    "Ngwredog yn Arfon; wrth iddo ddechrau eglwys yno dywedodd gwraig â baban fod y tir yn eiddo i dad y plentyn ac felly "
    "i’r plentyn; aeth Beuno i Gaernarfon i ofyn am dir arall neu’r deyrnwialen, a chael ei wrthod; dros afon Seiont, "
    "rhoddodd Gwyddaint, cefnder Cadwallon, er mwyn ei enaid ei hun ac enaid Cadwallon, ei drefgordd yng Nghlynnog iddo "
    "heb dreth na gwasanaeth; mae’r rhodd mewn siarter gadarnhau gan Edward I (‘quamdiu fuerit lapis in terra’), ac "
    "roedd y maen â chroes arno, y cadarnhawyd y rhodd drosto, ym Mryn Seiont, Caernarfon, a bellach ym Modwyn; saif "
    "Clynnog ar arfordir gogleddol Llŷn dan Fwlch Mawr a Gyrn Ddu, gyda dwy gromlech ar ôl, y bennaf rhwng y pentref a’r "
    "môr; roedd gan Feuno sefydliadau bychain yn Nhrefdraeth ac Aberffraw; ar y seithfed dydd wedi’r Pasg gwelodd y nef "
    "yn agor a dweud ei fod yn gweld y Drindod, Pedr, Paul, Dewi wirion, Daniel, y saint, y proffwydi, yr Apostolion a’r "
    "Merthyron; claddwyd ef yng Nghlynnog, a bu bri ar ei greirfa a’i ffynnon am ganrifoedd; galwodd Leland yr eglwys yn "
    "‘the fayrest Chirch yn al Cairarvonshire … almost as bigge as S. Davides’, a Pennant yn ‘the most magnificent "
    "structure of its kind in North Wales’."), "https://archive.org/details/livesofbritishsa01bariuoft")

# ---------------------------------------------------------------- Bartrum
_c("f28b-wcd-arianrhod", _WS, "Arianrhod ferch Dôn", _WCD,
   ("Her story is in the branch of Math; in the Hanes Taliesin, Taliesin claims to have been three times in the "
    "‘prison of Arianrhod’; a marginal note in Gwyneddon 3 calls her the beloved of Math son of Mathonwy, old king of "
    "Gwynedd, and fifteenth- and sixteenth-century genealogies make Math the father of her sons, while Sir John Rhŷs "
    "and W. J. Gruffydd took Gwydion to be the father.",
    "Mae ei hanes yng nghainc Math; yn Hanes Taliesin, mae Taliesin yn honni iddo fod dair gwaith yng ngharchar "
    "Arianrhod; mae nodyn ymyl yn Gwyneddon 3 yn ei galw’n gariadferch i Fath fab Mathonwy, hen frenin Gwynedd, ac mae "
    "achau’r bymthegfed a’r unfed ganrif ar bymtheg yn gwneud Math yn dad i’w meibion, tra cymerai Syr John Rhŷs a W. J. "
    "Gruffydd mai Gwydion oedd y tad."), _WCDU)
_c("f28b-wcd-caer", _WS, "Caer Arianrhod", _WCD,
   ("The branch of Math places the court near Dinas Dinlle, Llandwrog; Humphrey Llwyd apparently identified the shoal "
    "off the coast and named it on Cambriae Typus, finished in manuscript in 1568 and printed in 1573 in Ortelius’s "
    "atlas, misspelt Caer Ierjenrhod and so copied onto later maps until the Ordnance Survey map of Caernarfonshire of "
    "1841 restored Caer Arianrhod; F. G. Wynne examined it at an exceptionally low tide and described it in 1913; the "
    "story implies a court on the shore like Dinas Dinlle; Edward Lhuyd’s Parochialia (Llanwnda) calls it Caer Anrhad "
    "after Anrhad son of Dôn; local folklore tells of three sisters, Gwennan, Elan and Maelan, who had come ashore, "
    "remembered at Bedd Gwennan, Tyddyn Elan and Rhos Maelan.",
    "Mae cainc Math yn gosod y llys ger Dinas Dinlle, Llandwrog; Humphrey Llwyd, mae’n debyg, a enwodd y fanc oddi ar y "
    "lan ar Cambriae Typus, a orffennwyd mewn llawysgrif yn 1568 a’i hargraffu yn 1573 yn atlas Ortelius, wedi’i "
    "chamsillafu’n Caer Ierjenrhod ac felly’i chopïo ar fapiau diweddarach nes i fap yr Arolwg Ordnans o Sir Gaernarfon "
    "yn 1841 adfer Caer Arianrhod; archwiliodd F. G. Wynne hi ar drai anarferol o isel a’i disgrifio yn 1913; mae’r "
    "hanes yn awgrymu llys ar y lan fel Dinas Dinlle; geilw Parochialia Edward Lhuyd (Llanwnda) hi’n Caer Anrhad ar ôl "
    "Anrhad fab Dôn; cofia llên gwerin leol am dair chwaer, Gwennan, Elan a Maelan, a ddaethai i’r lan, a gofir ym Medd "
    "Gwennan, Tyddyn Elan a Rhos Maelan."), _WCDU)
_c("f28b-wcd-dylan", _WS, "Dylan Ail Ton", _WCD,
   ("When baptised Dylan made for the sea, took its nature and swam as well as the best fish, and was called Dylan Ail "
    "Ton, ‘Sea son of Wave’; no wave broke beneath him; the blow that killed him, struck by his uncle Gofannon, was one "
    "of the Three Unhappy Blows; the story of his death is lost, but the Book of Taliesin has ‘Marwnad Dylan ail Ton’, "
    "which W. J. Gruffydd translated (‘Who held the heated iron? Who shaped it by magic to be a three-pointed spear for "
    "the hand? … Expectant to receive him were the wave of Ireland, and the wave of Arfon, and the wave of the North, "
    "and, as a fourth, the wave of Prydein’); the Stanzas of the Graves in the Black Book of Carmarthen say ‘Where the "
    "wave makes a noise, the grave of Dylan is at Llanfeuno’, that is Clynnog, where a small point was called Pwynt "
    "Maen Dylan; Gruffydd read eil ton as ‘like a wave’ and took the moan of the waves to be their mourning for Dylan.",
    "Pan fedyddiwyd ef aeth Dylan am y môr, cymryd natur y môr a nofio cystal â’r pysgodyn gorau, a’i alw’n Dylan Ail "
    "Ton; ni thorrodd ton erioed dano; yr ergyd a’i lladdodd, gan ei ewythr Gofannon, oedd un o Dair Anfad Ergyd; collwyd "
    "hanes ei farw, ond mae ‘Marwnad Dylan ail Ton’ yn Llyfr Taliesin, a gyfieithwyd gan W. J. Gruffydd; dywed Englynion "
    "y Beddau yn Llyfr Du Caerfyrddin fod bedd Dylan yn Llanfeuno lle mae’r don yn gwneud sŵn, sef Clynnog, lle gelwid "
    "penrhyn bach yn Bwynt Maen Dylan; darllenai Gruffydd eil ton fel ‘tebyg i don’ a chymryd mai cwynfan y tonnau yw eu "
    "galar am Ddylan."), _WCDU)

# ---------------------------------------------------------------- Lewis
_c("f28b-lewis-llanwddyn", _LS, "Llanwddyn, or Llanouddyn, in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 593 people, formerly a chapelry of Llanrhaeadr-ym-Mochnant; Wddin is described as an anchorite with "
    "a cell among the rocks, and his path to visit St Monacella at Pennant Melangell, five miles off, is pointed out; "
    "19,400 acres, 13,600 common or waste; the vale about five miles long and half a mile to a mile broad, often under "
    "water in winter, which if drained would be among the most picturesque and fertile in that part of Wales; the "
    "village near the river Owddyn, a tributary of the Vyrnwy, sheltered by mountains on both sides; two slate "
    "quarries, at Gallt Vorgan near Rhiw Argor and at Lluestwen, opened in 1830, little worked for want of roads; "
    "repeated attempts for lead at Cynon Isâv; fairs on 8 May and 2 October for cattle and horses; the church of St John "
    "the Baptist, an ancient structure that belonged to the Knights Hospitallers, with remarkably fine yew trees; three "
    "Calvinistic Methodist chapels and one Wesleyan, each with a Sunday school; bequests to the poor from David "
    "Humphreys (1721) and Ellis Davies the elder and younger, and £5 from an unknown donor for the psalm-singers.",
    "Plwyf o 593 o bobl, gynt yn gapelaeth i Lanrhaeadr-ym-Mochnant; disgrifir Wddin fel ancr â chell yn y creigiau, a "
    "dangosir ei lwybr i ymweld â Santes Melangell ym Mhennant Melangell, bum milltir i ffwrdd; 19,400 erw, 13,600 yn "
    "gomin neu dir diffaith; y dyffryn tua phum milltir o hyd a hanner milltir i filltir o led, yn aml dan ddŵr yn y "
    "gaeaf, a fyddai, o’i ddraenio, ymhlith y harddaf a’r mwyaf ffrwythlon yn y rhan honno o Gymru; y pentref ger afon "
    "Wddyn, un o lednentydd Efyrnwy, yng nghysgod mynyddoedd o’r ddeutu; dwy chwarel lechi, yng Ngallt Forgan ger Rhiw "
    "Argor ac yn Lluestwen, a agorwyd yn 1830, heb fawr o waith am nad oedd ffyrdd; ymdrechion dro ar ôl tro i gael "
    "plwm yng Nghynon Isaf; ffeiriau ar 8 Mai a 2 Hydref i wartheg a cheffylau; eglwys Sant Ioan Fedyddiwr, adeilad "
    "hynafol a fu’n eiddo i Farchogion yr Ysbyty, gydag ywennod hynod o hardd; tri chapel y Methodistiaid Calfinaidd ac "
    "un Wesle, pob un ag ysgol Sul; cymynroddion i’r tlodion gan David Humphreys (1721) ac Ellis Davies yr hynaf a’r "
    "ieuengaf, a £5 gan rywun anhysbys i’r cantorion salmau."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp147-157")
_c("f28b-lewis-barry", _LS, "Barry, and Barry Island, in A Topographical Dictionary of Wales", _LEWIS,
   ("Barry parish had 104 inhabitants; the church of St Nicholas, sixty feet long and twenty-two broad, with about "
    "eighty sittings; only the gateway of the ancient castle remains; Barry Island, in a sandy bay, is joined to the "
    "mainland by a narrow isthmus dry at low water, about a mile and a half round, some 300 acres let as one farm, "
    "chiefly wild heath and warren abounding with rabbits, with scanty herbage for a few sheep and cattle; lead ore and "
    "calamine were formerly obtained from its limestone; a house for the farmer is fitted up in summer for persons "
    "seeking sea-bathing in retirement; on the western side are faint vestiges of two ancient chapels, in one of which "
    "the hermit St Baruch was interred; at Nell’s Point is a well resorted to on Holy Thursday.",
    "Roedd 104 o drigolion ym mhlwyf y Barri; eglwys Sant Nicolas, chwe deg troedfedd o hyd a dwy ar hugain o led, gyda "
    "thua phedwar ugain o seddau; dim ond porth yr hen gastell sydd ar ôl; mae Ynys y Barri, mewn bae tywodlyd, wedi’i "
    "chysylltu â’r tir mawr gan wddf cul sy’n sych ar drai, tua milltir a hanner o amgylch, rhyw 300 erw ar osod fel un "
    "fferm, gan mwyaf yn rhos wyllt a chwningar yn llawn cwningod, gyda phorfa brin i ychydig o ddefaid a gwartheg; "
    "cafwyd mwyn plwm a chalamin gynt o’i chalchfaen; mae tŷ’r ffermwr yn cael ei baratoi yn yr haf i’r rhai a geisiai "
    "ymdrochi yn y môr mewn tawelwch; ar yr ochr orllewinol mae olion gwan dau hen gapel, ac yn un ohonynt y claddwyd y "
    "meudwy Sant Barrwg; yn Nell’s Point mae ffynnon y cyrchid ati ar Ddydd Iau Dyrchafael."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp68-81")
_c("f28b-lewis-laugharne", _LS, "Laugharne, otherwise Tàlycharn, in A Topographical Dictionary of Wales", _LEWIS,
   ("A town and parish of 2,010 people, 1,389 in the township; the name Tàlycharn from its place above the mouth of the "
    "river Coran where it falls into the Taf, so that Welsh histories often call it Abercoran; the princes of Dinefwr "
    "are supposed to have had a palace or fortress here, replaced by the Normans with a stronger castle; it is said to "
    "have been destroyed again by Llywelyn ap Gruffudd in 1256; Henry VII gave the castle to Sir Rhys ap Thomas for his "
    "services at Bosworth; in the Civil War it was first garrisoned for the king and taken in 1644 by the forces of "
    "Parliament, and soon after dismantled; the town on level ground enclosed except towards the sea by lofty wooded "
    "eminences, mainly one long and spacious street crossed by a shorter one leading to the Cors; one of the cleanest "
    "and best built in south Wales, with a reading-room; the port a creek of Llanelli exporting butter and corn; market "
    "on Friday, fairs on 6 May and 28 September; Sir Guido de Brian granted his burgesses of ‘Tallacharn’ the laws and "
    "customs of Carmarthen, two burgesses chosen ‘for one portreeveship’ twice a year at Michaelmas and Easter, free "
    "common in his forest of Coed Bâch, the common pasture in the marsh, and the free common of ‘Makerells’; two "
    "principal courts after Michaelmas and after Easter Monday, at which the bailiff appoints eighteen to twenty-one "
    "burgesses as a jury, who elect a portreeve, who with twelve of the jury forms a court; burgesses by right are sons "
    "and sons-in-law of burgesses and apprentices who served seven years with a burgess.",
    "Tref a phlwyf o 2,010 o bobl, 1,389 yn y drefgordd; daw’r enw Tàlycharn o’i lle uwchben aber afon Coran lle mae’n "
    "cwympo i Daf, fel y geilw’r hanesion Cymreig hi’n aml yn Abercoran; tybir bod gan dywysogion Dinefwr balas neu gaer "
    "yma, a ddisodlwyd gan y Normaniaid â chastell cryfach; dywedir iddo gael ei ddinistrio eto gan Lywelyn ap Gruffudd yn "
    "1256; rhoddodd Harri VII y castell i Syr Rhys ap Thomas am ei wasanaeth ym Mosworth; yn y Rhyfel Cartref fe’i "
    "daliwyd gyntaf dros y brenin a’i gipio yn 1644 gan luoedd y Senedd, a’i ddatgymalu’n fuan wedyn; y dref ar dir "
    "gwastad wedi’i hamgylchynu, ond tua’r môr, gan fryniau coediog uchel, yn bennaf un stryd hir a llydan a stryd fyrrach "
    "ar ei thraws yn arwain i’r Cors; un o’r glanaf a’r gorau ei hadeiladu yn ne Cymru, gydag ystafell ddarllen; y "
    "porthladd yn gilfach i Lanelli yn allforio menyn ac ŷd; marchnad ar ddydd Gwener, ffeiriau ar 6 Mai a 28 Medi; "
    "rhoddodd Syr Guido de Brian i’w fwrdeisiaid yn ‘Tallacharn’ gyfreithiau ac arferion Caerfyrddin, dewis dau fwrdais "
    "‘ar gyfer un swydd portreeve’ ddwywaith y flwyddyn ar Ŵyl Fihangel a’r Pasg, comin rhydd yn ei fforest yng Nghoed "
    "Bach, y borfa gyffredin yn y gors, a chomin rhydd ‘Makerells’; dau brif lys wedi Gŵyl Fihangel ac wedi Llun y Pasg, "
    "lle mae’r beili’n penodi deunaw i un ar hugain o fwrdeisiaid yn rheithgor, sy’n ethol portreeve, sydd gyda deuddeg "
    "o’r rheithgor yn llys; bwrdeisiaid drwy hawl yw meibion a meibion-yng-nghyfraith bwrdeisiaid a phrentisiaid a "
    "wasanaethodd saith mlynedd gyda bwrdais."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp459-473")

# ---------------------------------------------------------------- Others
_c("f28b-sky-semi", ("Sky Sports", "Sky Sports"), "Portugal 2-0 Wales: Cristiano Ronaldo stars as Portugal reach Euro 2016 final",
   ("Sky Sports, 7 July 2016", "Sky Sports, 7 Gorffennaf 2016"),
   ("The semi-final in Lyon: Ben Davies and Aaron Ramsey suspended, replaced by James Collins and Andy King; Bale fired "
    "over from Wales’s first chance, a set piece, and forced the only save of the first half from Rui Patrício; "
    "Ronaldo headed in after 50 minutes, out-jumping James Chester, and Nani turned in Ronaldo’s sliced shot after 53; "
    "Bale twice tested Patrício from long range; Hennessey saved from José Fonte’s header; Wales reached the last four, "
    "their best finish at a major tournament, but failed to score for the first time at the competition.",
    "Y gêm gynderfynol yn Lyon: Ben Davies ac Aaron Ramsey wedi’u gwahardd, a James Collins ac Andy King yn eu lle; "
    "taniodd Bale dros y trawst o gyfle cyntaf Cymru, cic osod, a gorfodi’r unig arbediad yn yr hanner cyntaf gan Rui "
    "Patrício; peniodd Ronaldo i’r rhwyd wedi 50 munud, gan neidio’n uwch na James Chester, a throdd Nani ergyd Ronaldo i "
    "mewn wedi 53; profodd Bale Patrício ddwywaith o bell; arbedodd Hennessey gan beniad José Fonte; cyrhaeddodd Cymru’r "
    "pedwar olaf, eu canlyniad gorau mewn twrnamaint mawr, ond methu â sgorio am y tro cyntaf yn y gystadleuaeth."),
   "https://www.skysports.com/football/news/12018/10474065/portugal-2-0-wales-cristiano-ronaldo-stars-as-portugal-reach-euro-2016-final")
_c("f28b-sky-film", ("Sky Sports", "Sky Sports"), "Don’t Take Me Home: the story of Wales’s epic Euro 2016 journey",
   ("Sky Sports, 2017", "Sky Sports, 2017"),
   ("Jonny Owen’s film of the Euro 2016 run had its West End premiere in 2017; Paul Bodin’s penalty miss against "
    "Romania, which cost Wales a place at USA ’94, was played in the foyer; Gary Speed’s family attended, Speed having "
    "raised Wales 72 places in the rankings in nine months before his death in 2011; the anthem before the Slovakia "
    "game was a highlight; Ashley Williams said he had never seen such a connection between a team and the fans as at "
    "that first game, Joe Allen still got goose bumps, and Chris Coleman would love to relive those five minutes; Mark "
    "Evans said people now wanted to come to Wales camps even if injured; it was Wales’s first tournament in 58 years, "
    "and they equalled the best finish by a home nation since England won the 1966 World Cup.",
    "Cafodd ffilm Jonny Owen am ymgyrch Ewro 2016 ei dangosiad cyntaf yn y West End yn 2017; dangoswyd yn y cyntedd gic "
    "o’r smotyn Paul Bodin yn erbyn Rwmania, a gostiodd le i Gymru yn UDA ’94; roedd teulu Gary Speed yno, a Speed wedi "
    "codi Cymru 72 lle yn y rhestr mewn naw mis cyn ei farw yn 2011; uchafbwynt oedd canu’r anthem cyn y gêm yn erbyn "
    "Slofacia; dywedodd Ashley Williams na welsai erioed y fath gysylltiad rhwng tîm a’r cefnogwyr ag yn y gêm gyntaf "
    "honno, roedd Joe Allen yn dal i gael croen gŵydd, a hoffai Chris Coleman ail-fyw’r pum munud hynny; dywedodd Mark "
    "Evans fod pobl bellach am ddod i wersylloedd Cymru hyd yn oed os oeddent wedi’u hanafu; hwn oedd twrnamaint cyntaf "
    "Cymru ers 58 mlynedd, a chyraeddasant y canlyniad gorau gan un o’r gwledydd cartref ers i Loegr ennill Cwpan y Byd "
    "1966."),
   "https://www.skysports.com/football/news/12018/10785115/don-t-take-me-home-the-story-of-wales-s-epic-euro-2016-journey")
_c("f28b-dwb-iolo", _DS, "Iolo Goch (c. 1320 – c. 1398), poet", ("Dafydd Johnston, Dictionary of Welsh Biography, 2024",
   "Dafydd Johnston, Y Bywgraffiadur Cymreig, 2024"),
   ("His mother was Ithel Goch’s second wife; brothers Gruffudd and Tudur Goch; a daughter Nest, and Dafydd and Iolyn "
    "ab Iolo Goch, witnesses in Maelor documents about 1400, were probably his sons; a poem tells of his journey home to "
    "Llechryd on a new horse; his education as a chorister would have included reading and writing Latin and Welsh, "
    "and a contemporary grammar fragment says he could ‘write poetry correctly’; lines of his ode to the Virgin in the "
    "margin of the Book of the Anchorite of Llanddewibrefi may be in his hand; earliest poems of the 1340s, career "
    "until 1397 at least; patrons among churchmen of St Asaph including Bishops Dafydd ap Bleddyn (1340s) and Ieuan "
    "Trefor (1390s); the canon holds 39 poems; a description of a girl is the only cywydd in the Red Book of Hergest; "
    "religious poems to Mary, St David and other saints, a long poem seeking the blessing of Mary and the apostles at "
    "the Judgement, and a prayer against death perhaps reflecting the Black Death; he made the cywydd a medium of "
    "praise, carrying over the modes of the Poets of the Princes; he excelled at celebrating his patrons’ military "
    "exploits and may have served as a soldier; the stability of the social order is an ideal, seen at Sycharth and in "
    "Cywydd y Llafurwr, which praises the ploughman for humbly accepting his role, perhaps a response to the Peasants’ "
    "Revolt of 1381.",
    "Ail wraig Ithel Goch oedd ei fam; brodyr Gruffudd a Thudur Goch; merch, Nest, ac mae’n debyg mai ei feibion oedd "
    "Dafydd ac Iolyn ab Iolo Goch, tystion mewn dogfennau o Faelor tua 1400; mae cerdd yn sôn am ei daith adref i "
    "Lechryd ar geffyl newydd; byddai ei addysg yn gorydd wedi cynnwys darllen ac ysgrifennu Lladin a Chymraeg, a dywed "
    "darn o ramadeg cyfoes y gallai ‘ganu’n gywir’; gall llinellau o’i awdl i’r Forwyn yn ymyl Llyfr Ancr Llanddewibrefi "
    "fod yn ei law ei hun; cerddi cynharaf y 1340au, gyrfa hyd 1397 o leiaf; noddwyr ymhlith gwŷr eglwysig Llanelwy gan "
    "gynnwys yr Esgobion Dafydd ap Bleddyn (1340au) ac Ieuan Trefor (1390au); 39 o gerddi yn y canon; disgrifiad o ferch "
    "yw’r unig gywydd yn Llyfr Coch Hergest; cerddi crefyddol i Fair, Dewi a saint eraill, cerdd hir yn ceisio bendith "
    "Mair a’r apostolion yn y Farn, a gweddi rhag angau sy’n adlewyrchu’r Pla Du efallai; gwnaeth y cywydd yn gyfrwng "
    "mawl, gan ddwyn drosodd ddulliau Beirdd y Tywysogion; rhagorai wrth ddathlu campau milwrol ei noddwyr a gall iddo "
    "wasanaethu fel milwr; delfryd yw sefydlogrwydd y drefn gymdeithasol, a welir yn Sycharth ac yng Nghywydd y Llafurwr, "
    "sy’n canmol yr aradwr am dderbyn ei le’n ostyngedig, ymateb efallai i Wrthryfel y Werin yn 1381."),
   "https://biography.wales/article/s14-IOLO-GOC-1320")
_c("f28b-dwb-tasker", _DS, "Watkins, Sir Tasker (1918–2007), barrister and judge",
   ("John Griffith Williams, Dictionary of Welsh Biography", "John Griffith Williams, Y Bywgraffiadur Cymreig"),
   ("Promoted captain and on 22 September 1944 acting major, he commanded a rifle company of the 1st/5th Welch in the "
    "liberation of ’s-Hertogenbosch, 22–27 October, the greatest battle of the 53rd (Welsh) Division in the campaign, "
    "every street and house cleared; badly wounded by mortar shrapnel, he persuaded the doctors not to amputate his "
    "leg; released 28 May 1945 with the honorary rank of major; the Division received the freedom of the city on 27 "
    "October 1945 and he kept up the link until the fiftieth anniversary in 1994; in February 1945 he applied to the "
    "Middle Temple with dispensation of qualifications; he moved to Llandaff, studied for the Bar in the bomb-damaged "
    "cathedral near rooms shared with another family, and served on the committee that built the Welch Regiment’s St "
    "David’s Chapel, where he is commemorated; a Liberal, he spoke for Roderic Bowen in Cardigan in 1951 but refused a "
    "safe seat; leader of the Wales and Chester Circuit in 1970, he pressed for its retention against the Royal "
    "Commission’s plan, which in the end recommended keeping it with Monmouthshire added; at the Aberfan tribunal he "
    "was deputy to the Attorney General, Sir Elwyn Jones, collating and presenting the evidence, some of his nephews "
    "having joined the rescue, and he considered claims on the Disaster Fund without remuneration; deputy lieutenant "
    "of Glamorgan 1956; president of the Royal British Legion, Wales, 1947–68; Privy Council 1980; GBE 1990; president "
    "of the University of Wales College of Medicine 1987–98; Freeman of Cardiff 2006, ‘one of Wales’ most notable "
    "citizens’; captain of the Glamorgan Wanderers second XV and their president from 1968; on leaving the WRU "
    "presidency in 2004 made honorary life vice patron, a post created for him.",
    "Wedi’i ddyrchafu’n gapten ac ar 22 Medi 1944 yn uwch-gapten dros dro, arweiniodd gwmni reiffl o’r 1af/5ed Gatrawd "
    "Gymreig yn rhyddhau ’s-Hertogenbosch, 22–27 Hydref, brwydr fwyaf y 53ain Adran (Gymreig) yn yr ymgyrch, gan glirio "
    "pob stryd a thŷ; wedi’i glwyfo’n ddrwg gan shrapnel, perswadiodd y meddygon i beidio â thorri ei goes; rhyddhawyd ef "
    "ar 28 Mai 1945 â gradd anrhydeddus uwch-gapten; cafodd yr Adran ryddid y ddinas ar 27 Hydref 1945 a chadwodd ef y "
    "cysylltiad hyd yr hanner canmlwyddiant yn 1994; ym mis Chwefror 1945 gwnaeth gais i’r Middle Temple heb y cymwysterau "
    "arferol; symudodd i Landaf, astudio ar gyfer y Bar yn yr eglwys gadeiriol a fomiwyd, ger ystafelloedd a rannai â "
    "theulu arall, a gwasanaethu ar y pwyllgor a gododd Gapel Dewi Sant y Gatrawd Gymreig, lle y’i coffeir; yn "
    "Rhyddfrydwr, siaradodd dros Roderic Bowen yn Aberteifi yn 1951 ond gwrthododd sedd ddiogel; yn arweinydd Cylchdaith "
    "Cymru a Chaer yn 1970, pwysodd am ei chadw yn erbyn cynllun y Comisiwn Brenhinol, a argymhellodd yn y diwedd ei "
    "chadw gan ychwanegu Sir Fynwy; yn nhribiwnlys Aberfan roedd yn ddirprwy i’r Twrnai Cyffredinol, Syr Elwyn Jones, yn "
    "casglu a chyflwyno’r dystiolaeth, a rhai o’i neiaint wedi ymuno yn yr achub, ac ystyriodd hawliadau ar Gronfa’r "
    "Trychineb yn ddi-dâl; dirprwy raglaw Morgannwg 1956; llywydd y Lleng Brydeinig Frenhinol, Cymru, 1947–68; y Cyfrin "
    "Gyngor 1980; GBE 1990; llywydd Coleg Meddygaeth Prifysgol Cymru 1987–98; Rhyddfreiniwr Caerdydd 2006; capten ail "
    "dîm Glamorgan Wanderers a’u llywydd o 1968; wrth adael llywyddiaeth Undeb Rygbi Cymru yn 2004 fe’i gwnaed yn "
    "is-noddwr oes anrhydeddus, swydd a grëwyd iddo ef."),
   "https://biography.wales/article/s11-WATK-TAS-1918")
_c("f28b-dwb-mllwyd", _DS, "Llwyd (Lloyd), Morgan (1619–1659), littérateur, poet, mystic",
   ("Evan Lewis Evans, Dictionary of Welsh Biography, 1959", "Evan Lewis Evans, Y Bywgraffiadur Cymreig, 1959"),
   ("At school in Wrexham in 1634–5 and later for some time at Brampton Bryan, Llanfair Waterdine, a noted home of "
    "learning; converted under Walter Cradock; deeply influenced by the tenets of the Fifth Monarchy men; his extant "
    "works issued by the University of Wales in two volumes, 1899 and 1908, with later discoveries, another volume, "
    "awaiting publication; Llyfr y Tri Aderyn a famous classic; works listed include his Welsh of Jacob Boehme "
    "(Shrewsbury, 1737), Gwyddor Uchod on the planets and the body (Carmarthen, c. 1727), Gair o’r Gair (Carmarthen, "
    "1745) and NLW MS 11431B, Ymddiddan rhwng henwr a phlentyn.",
    "Yn yr ysgol yn Wrecsam yn 1634–5 ac wedyn am beth amser yn Brampton Bryan, Llanfair Waterdine, cartref dysg enwog; "
    "tröedigaeth dan Walter Cradoc; dylanwad dwfn credoau dynion y Bumed Frenhiniaeth arno; cyhoeddodd Prifysgol Cymru ei "
    "weithiau mewn dwy gyfrol, 1899 a 1908, a darganfyddiadau diweddarach, cyfrol arall, yn aros eu cyhoeddi; Llyfr y Tri "
    "Aderyn yn glasur enwog; ymhlith ei weithiau ei Gymraeg o Jacob Boehme (Amwythig, 1737), Gwyddor Uchod am y planedau "
    "a’r corff (Caerfyrddin, tua 1727), Gair o’r Gair (Caerfyrddin, 1745) a Llsgr. LlGC 11431B, Ymddiddan rhwng henwr a "
    "phlentyn."), "https://biography.wales/article/s-LLWY-MOR-1619")
_c("f28b-tri-1653", ("Llwyd, 1653", "Llwyd, 1653"), "Llyfr y Tri Aderyn, neu Arwydd i Annerch y Cymru (literal reprint of the first edition)",
   ("Morgan Llwyd o Wynedd, reprinted letter for letter from the 1653 edition (London: J. M. Dent; Bangor: Jarvis & "
    "Foster, 1900)", "Morgan Llwyd o Wynedd, adargraffiad llythrennol o argraffiad 1653 (Llundain: J. M. Dent; Bangor: "
    "Jarvis & Foster, 1900)"),
   ("The 1653 title page: ‘Dirgelwch i rai iw ddeall Ac i eraill iw watwar, sef Tri aderyn yn ymddiddan yr Eryr, a’r "
    "Golomen, a’r Gigfran. Neu Arwydd i annerch y Cymru’, in the year 1653, with the number 666; the dialogue opens with "
    "the Eagle asking the black Raven where it flies, reminding it that it was the bird Noah sent from the ark which "
    "never returned, while the dove came back with a green leaf; the Eagle calls for the Dove’s counsel, ‘Gwrandawn ar "
    "bawb, a dewiswn y gorau’; the Dove wishes to show the mystery of the waters of the flood, the old world and the new, "
    "and to bring the green leaf and good news to those who will be saved.",
    "Wyneb-ddalen 1653: ‘Dirgelwch i rai iw ddeall Ac i eraill iw watwar, sef Tri aderyn yn ymddiddan yr Eryr, a’r "
    "Golomen, a’r Gigfran. Neu Arwydd i annerch y Cymru’, yn y flwyddyn 1653, gyda’r rhif 666; mae’r ymddiddan yn agor â’r "
    "Eryr yn gofyn i’r Gigfran ddu i ble mae’n hedfan, gan ei hatgoffa mai hi oedd yr aderyn a anfonodd Noa o’r arch na "
    "ddaeth byth yn ôl, tra dychwelodd y golomen â deilen werdd; geilw’r Eryr am gyngor y Golomen, ‘Gwrandawn ar bawb, a "
    "dewiswn y gorau’; mae’r Golomen am ddangos dirgelwch dyfroedd y dilyw, yr hen fyd a’r newydd, a dwyn y ddeilen las "
    "a newydd da i’r rhai a achubir."), "https://archive.org/details/llyfrytriaderyn00llwygoog")
_c("f28b-confessio", ("Patrick, Confessio", "Padrig, Confessio"), "The Confession of St Patrick, translated by Pádraig McCarthy",
   ("Royal Irish Academy, St Patrick’s Confessio HyperStack (confessio.ie)",
    "Academi Frenhinol Iwerddon, St Patrick’s Confessio HyperStack (confessio.ie)"),
   ("Sections 17–19: the ship two hundred miles away; the captain ‘replied unpleasantly and angrily: “Don’t you dare try "
    "to come with us”’; Patrick turned back praying and was called back; after three days they reached land and for "
    "twenty-eight days travelled through a wilderness; when food ran out the captain asked him to pray, he told them to "
    "turn to the Lord ‘because nothing is impossible for him’, and from then on they had plenty of food; 23: ‘A few years "
    "later I was again with my parents in Britain. They welcomed me as a son, and they pleaded with me that, after all "
    "the many tribulations I had undergone, I should never leave them again’; 43: he would go to Britain ‘as if to "
    "visit my home country and my parents’ and to Gaul, but is bound in the Spirit to stay; 9–10: he did not learn as "
    "others did, his speech ‘translated into a foreign language’, and he blushes to show his lack of learning; 62: "
    "‘this writing which Patrick, a sinner without learning, wrote in Ireland’; the translator’s notes: eight "
    "manuscripts survive, the oldest (807) in the Book of Armagh in Trinity College, Dublin; his arrival in Ireland is "
    "often dated 432 and his death 461.",
    "Adrannau 17–19: y llong ddau gan milltir i ffwrdd; atebodd y capten yn sarrug ac yn ddig, gan ei wahardd rhag dod; "
    "trodd Padrig yn ôl dan weddïo a chael ei alw’n ôl; wedi tridiau cyraeddasant dir a theithio am wyth niwrnod ar "
    "hugain drwy anialwch; pan ddarfu’r bwyd gofynnodd y capten iddo weddïo, dywedodd yntau wrthynt am droi at yr "
    "Arglwydd am nad oes dim yn amhosibl iddo, ac o hynny ymlaen roedd digon o fwyd; 23: rai blynyddoedd wedyn roedd "
    "gyda’i rieni ym Mhrydain eto, a’i croesawodd fel mab a’i erfyn i beidio byth â’u gadael; 43: âi i Brydain fel i "
    "ymweld â’i wlad a’i rieni ac i Âl, ond mae’r Ysbryd yn ei rwymo i aros; 9–10: ni ddysgodd fel eraill, cyfieithwyd "
    "ei iaith i iaith estron, ac mae’n gwrido o ddangos ei ddiffyg dysg; 62: ‘yr ysgrifen hon a ysgrifennodd Padrig, "
    "pechadur di-ddysg, yn Iwerddon’; nodiadau’r cyfieithydd: erys wyth llawysgrif, yr hynaf (807) yn Llyfr Armagh yng "
    "Ngholeg y Drindod, Dulyn; dyddir ei ddyfodiad i Iwerddon yn aml i 432 a’i farw i 461."),
   "https://www.confessio.ie/etexts/confessio_english")
_c("f28b-iwa-critical", ("Osmond, IWA", "Osmond, IWA"),
   "Critical Mass: The Impact and Future of Female Representation in the National Assembly for Wales",
   ("John Osmond, Institute of Welsh Affairs", "John Osmond, Sefydliad Materion Cymreig"),
   ("The balance came about because before 1999 Welsh Labour and Plaid Cymru made strenuous efforts at positive action; "
    "Labour’s ‘radical and unprecedented’ twinning policy paired constituencies to choose a man and a woman, electing 15 "
    "women of 28 AMs, later 16; Plaid put a woman first on each regional list with genders alternating; for 2003 "
    "Labour required all-women shortlists in six of the sixteen seats choosing new candidates, Montgomery volunteering, "
    "so that women stood in Delyn, Llanelli, Monmouth, Ceredigion, Brecon and Radnor and Montgomery with 14 women AMs "
    "seeking re-election; in 2003 Plaid again put a woman first and, where she was also in a winnable seat, a woman "
    "second; gender balance in the Cabinet in 2000 led Rhodri Morgan to say ‘This is a small step for the Welsh Cabinet "
    "but it’s a giant leap for Welsh womankind’, and after 2003 he said ‘It is a message that should ring around the "
    "world’ and spoke of the people of Wales being proud of setting a new world record; after Trish Law’s victory in "
    "2006 there was a majority of 31 women until 2007; a study of the 327 plenary debates of 1999–2003 found about half "
    "included women’s issues and equality; the Economic Development Committee became majority female at the start of "
    "the second Assembly; family-friendly hours in Standing Orders were kept when women AMs of several parties resisted "
    "a move to sit until seven.",
    "Daeth y cydbwysedd am fod Llafur Cymru a Phlaid Cymru, cyn 1999, wedi ymdrechu’n daer i weithredu’n gadarnhaol; "
    "parodd polisi gefeillio ‘radical a digynsail’ Llafur etholaethau i ddewis dyn a menyw, gan ethol 15 menyw o 28 AC, "
    "16 yn ddiweddarach; rhoddodd Plaid fenyw’n gyntaf ar bob rhestr ranbarthol a’r rhywiau bob yn ail; ar gyfer 2003 "
    "mynnodd Llafur restrau byr menywod yn unig mewn chwech o’r un sedd ar bymtheg a ddewisai ymgeiswyr newydd, gyda "
    "Threfaldwyn yn gwirfoddoli, fel y safodd menywod yn Nelyn, Llanelli, Mynwy, Ceredigion, Brycheiniog a Maesyfed a "
    "Threfaldwyn gyda 14 o ACau benywaidd yn ceisio’u hail-ethol; yn 2003 rhoddodd Plaid fenyw’n gyntaf eto ac, os oedd "
    "hi hefyd mewn sedd enilladwy, menyw’n ail; arweiniodd cydbwysedd yn y Cabinet yn 2000 at eiriau Rhodri Morgan am gam "
    "bach i’r Cabinet a naid fawr i fenywod Cymru, ac wedi 2003 dywedodd y dylai’r neges atseinio o amgylch y byd a bod "
    "gan bobl Cymru hawl i ymfalchïo mewn record byd newydd; wedi buddugoliaeth Trish Law yn 2006 roedd mwyafrif o 31 o "
    "fenywod hyd 2007; cafodd astudiaeth o 327 dadl lawn 1999–2003 fod tua hanner yn trafod materion menywod a "
    "chydraddoldeb; aeth y Pwyllgor Datblygu Economaidd yn fwyafrif benywaidd ar ddechrau’r ail Gynulliad; cadwyd oriau "
    "cyfeillgar i deuluoedd yn y Rheolau Sefydlog pan wrthwynebodd ACau benywaidd o sawl plaid gynnig i eistedd tan "
    "saith."), "https://www.iwa.wales/wp-content/media/2016/03/criticalmasseng.pdf")
_c("f28b-pont-holocene", ("Antiquity, 1996", "Antiquity, 1996"), "Holocene humans at Pontnewydd and Cae Gronw caves",
   ("Stephen Aldhouse-Green, Paul Pettitt and Christopher Stringer, Antiquity 70 (1996), 444–447",
    "Stephen Aldhouse-Green, Paul Pettitt a Christopher Stringer, Antiquity 70 (1996), 444–447"),
   ("Radiocarbon AMS dates identify human specimens from the later use of Pontnewydd and its neighbour Cae Gronw, which "
    "have no part in the caves’ Middle Pleistocene story.",
    "Mae dyddiadau radiocarbon AMS yn dangos bod rhai olion dynol o Bontnewydd a’i chymydog Cae Gronw yn perthyn i "
    "ddefnydd diweddarach o’r ogofâu, heb ran yn eu hanes Pleistosen Canol."),
   "https://www.cambridge.org/core/journals/antiquity/article/holocene-humans-at-pontnewydd-and-cae-gronw-caves/249CD3C3BF444B1167572187911267D3")
_c("f28b-brn-nantygro", ("Brecon & Radnor Express", "Brecon & Radnor Express"),
   "Dambusters raids 80th anniversary highlights role of mid Wales beauty spot",
   ("Brecon & Radnor Express, May 2023", "Brecon & Radnor Express, Mai 2023"),
   ("Nant-y-Gro, an abandoned dam in a quiet spot in the Elan Valley, was a one-fifth scale of the Ruhr dams, chosen "
    "for the tests; in July 1942 the prototype charge of 280 lb of high explosive was proof-tested there and destroyed "
    "the central section of the masonry dam; on 16–17 May 1943 nineteen Lancasters of 617 Squadron, led by Guy Gibson, "
    "flew against the Ruhr dams; the remains are a Cadw scheduled ancient monument, reached by a footpath from Caban "
    "Coch.",
    "Roedd Nant-y-Gro, argae segur mewn man tawel yng Nghwm Elan, yn un rhan o bump o faint argaeau’r Ruhr, a’i dewis "
    "ar gyfer y profion; ym mis Gorffennaf 1942 profwyd y ffrwydryn cyntaf o 280 pwys yno a dinistrio rhan ganol yr argae "
    "gerrig; ar 16–17 Mai 1943 hedfanodd pedair awyren Lancaster ar bymtheg o Sgwadron 617, dan Guy Gibson, yn erbyn "
    "argaeau’r Ruhr; mae’r olion yn heneb gofrestredig gan Cadw, a cheir llwybr atynt o Gaban Coch."),
   "https://www.brecon-radnor.co.uk/news/dambusters-raids-80th-anniversary-highlights-role-of-mid-wales-beauty-spot-614571")


# ================================================================ pages
ADD["battle:frontinus"] = dict(
    en=[
        "## A Man of Noble Simplicity",
        "The man who beat the Silures deserves a closer look, for J. E. Lloyd thought him worthy of them. Sextus Julius Frontinus was sent to Britain by the emperor Vespasian in AD 74, when Petilius Cerialis went home, and Lloyd writes that he happily joined learning to practical skill. He was, Lloyd says, a man of noble simplicity of character. In the dark years of the emperor Domitian he gave no reasonable cause for offence, yet he would not flatter. When he was offered the honour of a monument after his death, he turned it down: the cost, he said, was needless, for his memory would last if his life had earned it.[[cite:f28b-lloyd1-frontinus]]",
        "Lloyd regretted that two or three lines of the Agricola are all that survive of what must have been a very important series of campaigns, ending about AD 78 with the whole of south Wales in Roman hands. Of the work of Frontinus, he wrote, all that can be said is that it never had to be done again.[[cite:f28b-lloyd1-frontinus]]",
        "## Two Neighbours on the Usk",
        "So the land of the Silures came to hold two very different Roman places, only a few miles apart. Lloyd explains that Isca, Caerleon, took its name from the river, the Wysg or Usk, which winds past it to the sea, and he thought it unlikely that a British town had stood there before. A building found in 1877 held four coins of Vespasian, perhaps from the years of the long war, but most of the evidence for Isca belongs to the second and third centuries, when it was beyond doubt the standing camp of the Second Augustan Legion and a sister fortress to Chester. From that it took its Welsh name, Caerllion.[[cite:f28b-lloyd1-isca]]",
        "Travel a few miles east, Lloyd writes, and you came into a different world. Caerwent, Venta Silurum, had been a centre of the tribe before the Romans came. Its ruins had shown no sign of a garrison. They pointed instead to a place of peaceful living where comfort was not unknown, and its great walls, Lloyd thought, were raised late in Roman times, when each town had to make itself a place of refuge. Away from the country around Caerleon, the Roman country house was almost unknown in Wales, though one was found at Llantwit Major in 1888.[[cite:f28b-lloyd1-isca]]",
        "## The City of the Legions in Gerald’s Day",
        "Long after the legions had gone, the fortress still spoke of Rome. Gerald of Wales passed through Caerleon and wrote that the city was of undoubted antiquity, handsomely built of masonry with courses of brick. He saw immense palaces that had once had gilded roofs, a tower of great size, remarkable hot baths, and the remains of temples and theatres, all within fine walls, parts of which still stood. Everywhere, inside and outside the walls, he found underground buildings, water channels and passages, and he marvelled at stoves that sent heat through narrow tubes up the side walls.[[cite:f28b-gerald-caerleon]]",
        "Gerald knew Caerleon as a place of faith too. Julius and Aaron, martyrs of Britain, were buried there, and each had his own church; in old times, he wrote, there were three fine churches in the city, and the third was the chief church of Wales. The fortress that the legions of Frontinus held over the Silures had become a city of churches, and its stones still stand at Caerleon as a witness to the long stand of the people of Gwent.[[cite:f28b-gerald-caerleon]]",
    ],
    cy=[
        "## Gŵr Syml ac Urddasol",
        "Mae’r gŵr a drechodd y Silwriaid yn haeddu golwg fanylach, oherwydd barnai J. E. Lloyd ei fod yn deilwng ohonynt. Anfonwyd Sextus Julius Frontinus i Brydain gan yr ymerawdwr Vespasian yn 74 OC, pan aeth Petilius Cerialis adref, a dywed Lloyd ei fod yn cyfuno dysg a gallu ymarferol yn hapus. Roedd, meddai Lloyd, yn ŵr o gymeriad syml ac urddasol. Ym mlynyddoedd tywyll yr ymerawdwr Domitian ni roddodd achos teg i neb ddigio, ac eto ni fyddai’n gwenieithu. Pan gynigiwyd iddo’r anrhydedd o gofeb wedi ei farw, fe’i gwrthododd: roedd y gost yn ddiangen, meddai, oherwydd parhâi ei goffa os oedd ei fywyd wedi’i haeddu.[[cite:f28b-lloyd1-frontinus]]",
        "Gofidiai Lloyd mai dwy neu dair llinell yn yr Agricola yw’r cyfan sydd ar ôl o’r hyn a fu’n gyfres bwysig iawn o ymgyrchoedd, a ddaeth i ben tua 78 OC â holl dde Cymru yn nwylo Rhufain. Am waith Frontinus, ysgrifennodd, y cyfan y gellir ei ddweud yw na fu rhaid byth ei wneud eto.[[cite:f28b-lloyd1-frontinus]]",
        "## Dau Gymydog ar Wysg",
        "Felly daeth dau le Rhufeinig gwahanol iawn i dir y Silwriaid, ychydig filltiroedd yn unig oddi wrth ei gilydd. Eglura Lloyd i Isca, Caerllion, gael ei henw o’r afon, Wysg, sy’n troelli heibio iddi i’r môr, ac ni chredai fod tref Frythonig wedi sefyll yno o’r blaen. Cafwyd pedwar darn arian o oes Vespasian mewn adeilad a ddarganfuwyd yn 1877, o flynyddoedd y rhyfel hir efallai, ond perthyn y rhan fwyaf o’r dystiolaeth am Isca i’r ail a’r drydedd ganrif, pan oedd yn ddi-os yn wersyll sefydlog yr Ail Leng Awgwstaidd ac yn chwaer-gaer i Gaer. O hynny y cafodd ei henw Cymraeg, Caerllion.[[cite:f28b-lloyd1-isca]]",
        "Teithiwch ychydig filltiroedd i’r dwyrain, medd Lloyd, a deuech i fyd gwahanol. Bu Caer-went, Venta Silurum, yn ganolfan i’r llwyth cyn i’r Rhufeiniaid ddod. Ni ddangosodd ei hadfeilion unrhyw arwydd o garsiwn. Yn hytrach pwyntient at le o fyw heddychlon lle nad oedd cysur yn ddieithr, a chodwyd ei muriau mawr, yn nhyb Lloyd, yn hwyr yn y cyfnod Rhufeinig, pan fu rhaid i bob tref ei gwneud ei hun yn lloches. Y tu hwnt i’r wlad o amgylch Caerllion, prin iawn oedd y plasty gwledig Rhufeinig yng Nghymru, er i un gael ei ganfod yn Llanilltud Fawr yn 1888.[[cite:f28b-lloyd1-isca]]",
        "## Dinas y Llengoedd yn Oes Gerallt",
        "Ymhell wedi i’r llengoedd fynd, roedd y gaer yn dal i sôn am Rufain. Aeth Gerallt Gymro drwy Gaerllion ac ysgrifennu bod y ddinas yn hen yn ddi-os, wedi’i hadeiladu’n hardd o waith maen gyda rhesi o frics. Gwelodd balasau enfawr a fu unwaith ag aur ar eu toeau, tŵr anferth, baddonau poeth rhyfeddol, ac olion temlau a theatrau, i gyd o fewn muriau gwych, a rhannau ohonynt yn dal i sefyll. Ym mhobman, o fewn ac oddi allan i’r muriau, cafodd adeiladau tanddaearol, dyfrffosydd a thramwyfeydd, a rhyfeddodd at ffwrneisi a anfonai wres drwy bibellau cul i fyny’r muriau.[[cite:f28b-gerald-caerleon]]",
        "Adwaenai Gerallt Gaerllion fel lle ffydd hefyd. Claddwyd Iŵl ac Aaron, merthyron Prydain, yno, ac roedd gan bob un ei eglwys ei hun; gynt, ysgrifennodd, roedd tair eglwys wych yn y ddinas, a’r drydedd oedd prif eglwys Cymru. Roedd y gaer lle daliai llengoedd Frontinus eu gafael ar y Silwriaid wedi dod yn ddinas eglwysi, ac mae ei meini’n dal i sefyll yng Nghaerllion yn dyst i safiad hir pobl Gwent.[[cite:f28b-gerald-caerleon]]",
    ],
)

ADD["event:Deiniol at Bangor"] = dict(
    en=[
        "## Deiniol the Blessed",
        "Behind all those churches stands a family. The Lives of the British Saints, by Sabine Baring-Gould and John Fisher, writes that Deiniol was the son of Abbot Dunawd, Dinothus in Latin, son of Pabo Post Prydyn, and of Dwywai, daughter of Lleenog. He is often called Deiniol Wyn, Deiniol the Blessed. His brothers were the saints Cynwyl and Gwarthan, and his son was Saint Deiniolen. When Pabo and his family lost their lands in the North, they came to Wales and were made welcome by Cyngen son of Cadell, king of Powys, who gave them lands, and Cyngen’s son Brochwel Ysgithrog married Pabo’s daughter Arddun. With Cyngen’s help Dunawd founded the monastery of Bangor Is-coed on the Dee, and from there Deiniol went on to Gwynedd.[[cite:f28b-lbs2-deiniol]]",
        "The same writers draw on a poem of 1527 by Sir David Trevor, parson of Llanallgo, which calls Deiniol one of the seven blessed cousins and tells of his wonders: when thieves stole a ploughman’s oxen, Deiniol yoked stags in their place. The poets of Wales often named him, and Dafydd ap Gwilym swore by him: ‘Myn delw Deinioel!’, ‘By Deiniol’s image!’[[cite:f28b-lbs2-deiniol]]",
        "## Deiniol Across the Sea",
        "His name travelled beyond Wales. Baring-Gould and Fisher think it likely that he spent a while in Brittany, where he is honoured as Saint Denoual, at a church of that name near Matignon, at Plangenoual near Pléneuf, and at La Harmoye, where Gildas had a settlement. A statue of him dressed as a monk stood at Saint-Denoual until it was destroyed in 1793. They think he probably crossed in AD 547, fleeing the Yellow Plague. In Ireland, too, the calendars of O’Gorman and Maguire and the martyrologies of Donegal and Tallaght keep the feast of Daniel, bishop of Bennchoir, on 11 September, his own day in Wales.[[cite:f28b-lbs2-deiniol]]",
        "## The Son Who Followed Him",
        "At home his work went on. His son, Deiniol the Younger, also called Deiniolfab and Deiniolen, was brought up under his grandfather at Bangor Is-coed and is said to have followed his father as abbot. He founded two churches of his own, Llanddeiniolfab in Anglesey and Llanddeiniolen in Arfon, each with its holy well, Ffynnon Ddaniel and Ffynnon Ddeiniolen, and his feast falls on 22 November in the Welsh calendars of the sixteenth century and later.[[cite:f28b-lbs2-deiniolen]]",
        "After him the line of bishops is dark for a time. The next whose name is known is Elfod, styled archbishop of Gwynedd, who moved his seat to Bangor Deiniol and died in AD 809. By about 1498 the see even held an island off the north coast of Anglesey, called Saint Daniel’s Isle, which is now known as the Skerries. So the monastery inside its wattle fence grew into a bishopric that still carries the name of Deiniol, its founder and first bishop.[[cite:f28b-lbs2-deiniol]]",
    ],
    cy=[
        "## Deiniol Wyn",
        "Y tu ôl i’r holl eglwysi hynny saif teulu. Dywed The Lives of the British Saints, gan Sabine Baring-Gould a John Fisher, fod Deiniol yn fab i’r Abad Dunawd, Dinothus yn Lladin, fab Pabo Post Prydyn, ac i Ddwywai, merch Lleenog. Fe’i gelwir yn aml yn Deiniol Wyn. Ei frodyr oedd y saint Cynwyl a Gwarthan, a’i fab oedd Sant Deiniolen. Pan gollodd Pabo a’i deulu eu tiroedd yn y Gogledd, daethant i Gymru a chael croeso gan Gyngen fab Cadell, brenin Powys, a roddodd diroedd iddynt, a phriododd Brochwel Ysgithrog, mab Cyngen, ag Arddun ferch Pabo. Gyda chymorth Cyngen sefydlodd Dunawd fynachlog Bangor Is-coed ar afon Dyfrdwy, ac oddi yno yr aeth Deiniol ymlaen i Wynedd.[[cite:f28b-lbs2-deiniol]]",
        "Mae’r un awduron yn tynnu ar gerdd o 1527 gan Syr Dafydd Trefor, person Llanallgo, sy’n galw Deiniol yn un o’r saith cefnder gwyn ac yn adrodd ei ryfeddodau: pan ddygodd lladron ychen aradwr, ieuodd Deiniol geirw yn eu lle. Byddai beirdd Cymru’n ei enwi’n aml, a thyngodd Dafydd ap Gwilym iddo: ‘Myn delw Deinioel!’[[cite:f28b-lbs2-deiniol]]",
        "## Deiniol Dros y Môr",
        "Teithiodd ei enw y tu hwnt i Gymru. Cred Baring-Gould a Fisher iddo dreulio cyfnod yn Llydaw, yn ôl pob tebyg, lle’i hanrhydeddir fel Sant Denoual, mewn eglwys o’r enw hwnnw ger Matignon, yn Plangenoual ger Pléneuf, ac yn La Harmoye, lle roedd gan Gildas sefydliad. Safai delw ohono yng ngwisg mynach yn Saint-Denoual nes ei dinistrio yn 1793. Credant iddo groesi yn 547 OC, yn ôl pob tebyg, gan ffoi rhag y Fad Felen. Yn Iwerddon hefyd mae calendrau O’Gorman a Maguire a merthyrolegau Donegal a Tallaght yn cadw gŵyl Daniel, esgob Bennchoir, ar 11 Medi, ei ddydd ei hun yng Nghymru.[[cite:f28b-lbs2-deiniol]]",
        "## Y Mab a’i Dilynodd",
        "Gartref aeth ei waith yn ei flaen. Magwyd ei fab, Deiniol Ieuaf, a elwir hefyd Deiniolfab a Deiniolen, dan ei daid ym Mangor Is-coed, a dywedir iddo olynu ei dad yn abad. Sefydlodd ddwy eglwys ei hun, Llanddeiniolfab ym Môn a Llanddeiniolen yn Arfon, pob un â’i ffynnon sanctaidd, Ffynnon Ddaniel a Ffynnon Ddeiniolen, ac mae ei ŵyl ar 22 Tachwedd yng nghalendrau Cymreig yr unfed ganrif ar bymtheg ac wedyn.[[cite:f28b-lbs2-deiniolen]]",
        "Wedi ei ddyddiau ef mae llinach yr esgobion yn dywyll am dro. Yr esgob nesaf y gwyddys ei enw yw Elfod, a elwid yn archesgob Gwynedd, a symudodd ei sedd i Fangor Deiniol ac a fu farw yn 809 OC. Erbyn tua 1498 roedd yr esgobaeth hyd yn oed yn dal ynys oddi ar arfordir gogleddol Môn, a elwid yn Ynys Sant Daniel, sef Ynysoedd y Moelrhoniaid heddiw. Felly tyfodd y fynachlog o fewn ei chlawdd plethwaith yn esgobaeth sy’n dal i gario enw Deiniol, ei sylfaenydd a’i hesgob cyntaf.[[cite:f28b-lbs2-deiniol]]",
    ],
)

ADD["person:arianrhod"] = dict(
    en=[
        "## Caer Arianrhod on the Map",
        "The reef that bears her name has a history of its own on paper. Peter Bartrum, in his Welsh Classical Dictionary, explains that the Fourth Branch places her court near Dinas Dinlle, in the parish of Llandwrog. It was apparently Humphrey Llwyd who first named the shoal off the shore as Caer Arianrhod, on the first printed map of Wales, Cambriae Typus, finished in manuscript in 1568 and printed in 1573 in the atlas of Abraham Ortelius. There the name was misspelt Caer Ierjenrhod, and so it was copied onto many later maps, until the Ordnance Survey map of Caernarfonshire of 1841 gave it back as Caer Arianrhod.[[cite:f28b-wcd-caer]]",
        "F. G. Wynne went out to the reef at an unusually low tide and described it in 1913. Bartrum adds that the Fourth Branch seems to set the court on the shore, like Dinas Dinlle, and that Edward Lhuyd, in his notes on the parish of Llanwnda, called the place Caer Anrhad, after Anrhad son of Dôn. The folk memory of the district tells of three sisters of the house of Dôn, Gwennan, Elan and Maelan, who had come ashore from the court, and their names are still on places near by: Bedd Gwennan, Tyddyn Elan and Rhos Maelan.[[cite:f28b-wcd-caer]]",
        "## Dylan Eil Ton",
        "Her first son belongs to the sea. As soon as Dylan was baptised, the Fourth Branch says, he made for the sea, took on its nature and swam as well as the best fish in it, and so he was called Dylan Eil Ton, ‘Sea son of Wave’; no wave ever broke beneath him. The blow that killed him was struck by his uncle Gofannon, and it was counted one of the Three Unhappy Blows.[[cite:f28b-wcd-dylan]]",
        "The story of his death is lost, but the Book of Taliesin keeps an elegy for him. In W. J. Gruffydd’s translation it asks: ‘Who held the heated iron? Who shaped it by magic to be a three-pointed spear for the hand?’, and it tells how the wave of Ireland, the wave of Arfon, the wave of the North and the wave of Prydein waited to receive him. The Stanzas of the Graves in the Black Book of Carmarthen say: ‘Where the wave makes a noise, the grave of Dylan is at Llanfeuno’, that is, Clynnog in Arfon, where a little headland was once called Pwynt Maen Dylan. Gruffydd read eil ton as ‘like a wave’, and thought that the moan of the waves on that shore is their mourning for Dylan.[[cite:f28b-wcd-dylan]]",
        "## The Prison of Arianrhod",
        "Arianrhod lived on in the poets and the scribes. In Hanes Taliesin, Bartrum notes, there is a poem in which Taliesin claims to have been three times in the prison of Arianrhod. A note in the margin of a later manuscript calls her the beloved of Math son of Mathonwy, the old king of Gwynedd, and genealogies of the fifteenth and sixteenth centuries name Math as the father of her sons, while Sir John Rhŷs and W. J. Gruffydd took the father to be Gwydion.[[cite:f28b-wcd-arianrhod]]",
        "However the scholars read her story, Arianrhod remains what the Fourth Branch made her: a great lady with her own court by the sea of Arfon, the mother of Lleu and of Dylan, whose name the reef and the waves of the bay still carry.[[cite:f28b-wcd-arianrhod,f28b-wcd-caer]]",
    ],
    cy=[
        "## Caer Arianrhod ar y Map",
        "Mae gan y graig sy’n dwyn ei henw hanes ei hun ar bapur. Eglura Peter Bartrum, yn ei Welsh Classical Dictionary, fod y Bedwaredd Gainc yn gosod ei llys ger Dinas Dinlle, ym mhlwyf Llandwrog. Humphrey Llwyd, mae’n debyg, a enwodd y fanc oddi ar y lan yn Gaer Arianrhod gyntaf, ar y map printiedig cyntaf o Gymru, Cambriae Typus, a orffennwyd mewn llawysgrif yn 1568 a’i argraffu yn 1573 yn atlas Abraham Ortelius. Yno camsillafwyd yr enw’n Caer Ierjenrhod, ac felly y’i copïwyd ar lawer o fapiau diweddarach, nes i fap yr Arolwg Ordnans o Sir Gaernarfon yn 1841 ei roi’n ôl fel Caer Arianrhod.[[cite:f28b-wcd-caer]]",
        "Aeth F. G. Wynne allan at y graig ar drai anarferol o isel a’i disgrifio yn 1913. Ychwanega Bartrum fod y Bedwaredd Gainc fel petai’n gosod y llys ar y lan, fel Dinas Dinlle, ac i Edward Lhuyd, yn ei nodiadau ar blwyf Llanwnda, alw’r lle yn Gaer Anrhad, ar ôl Anrhad fab Dôn. Mae cof gwerin yr ardal yn sôn am dair chwaer o dŷ Dôn, Gwennan, Elan a Maelan, a ddaethai i’r lan o’r llys, ac mae eu henwau’n dal ar leoedd gerllaw: Bedd Gwennan, Tyddyn Elan a Rhos Maelan.[[cite:f28b-wcd-caer]]",
        "## Dylan Eil Ton",
        "I’r môr y perthyn ei mab cyntaf. Cyn gynted ag y bedyddiwyd Dylan, medd y Bedwaredd Gainc, aeth am y môr, cymryd ei natur a nofio cystal â’r pysgodyn gorau ynddo, ac felly y’i galwyd yn Dylan Eil Ton; ni thorrodd ton erioed dano. Ei ewythr Gofannon a drawodd yr ergyd a’i lladdodd, a chyfrifid hi’n un o Dair Anfad Ergyd.[[cite:f28b-wcd-dylan]]",
        "Collwyd hanes ei farw, ond mae Llyfr Taliesin yn cadw marwnad iddo. Yng nghyfieithiad Saesneg W. J. Gruffydd mae’n gofyn pwy a ddaliodd yr haearn poeth a’i lunio drwy hud yn waywffon dri phwynt i’r llaw, ac mae’n sôn am don Iwerddon, ton Arfon, ton y Gogledd a thon Prydain yn disgwyl ei dderbyn. Dywed Englynion y Beddau yn Llyfr Du Caerfyrddin fod bedd Dylan yn Llanfeuno, lle mae’r don yn gwneud sŵn, sef Clynnog yn Arfon, lle gelwid penrhyn bach unwaith yn Bwynt Maen Dylan. Darllenai Gruffydd eil ton fel ‘tebyg i don’, a chredai mai cwynfan y tonnau ar y lan honno yw eu galar am Ddylan.[[cite:f28b-wcd-dylan]]",
        "## Carchar Arianrhod",
        "Bu Arianrhod fyw ymlaen yng ngwaith y beirdd a’r copïwyr. Yn Hanes Taliesin, noda Bartrum, mae cerdd lle mae Taliesin yn honni iddo fod dair gwaith yng ngharchar Arianrhod. Mae nodyn yn ymyl llawysgrif ddiweddarach yn ei galw’n gariadferch i Fath fab Mathonwy, hen frenin Gwynedd, ac mae achau’r bymthegfed a’r unfed ganrif ar bymtheg yn enwi Math yn dad i’w meibion, tra cymerai Syr John Rhŷs a W. J. Gruffydd mai Gwydion oedd y tad.[[cite:f28b-wcd-arianrhod]]",
        "Sut bynnag y darllena’r ysgolheigion ei hanes, mae Arianrhod yn aros yr hyn a wnaeth y Bedwaredd Gainc ohoni: arglwyddes fawr â’i llys ei hun ger môr Arfon, mam Lleu a Dylan, y mae’r graig a thonnau’r bae yn dal i gario’i henw.[[cite:f28b-wcd-arianrhod,f28b-wcd-caer]]",
    ],
)

ADD["event:Euro 2016"] = dict(
    en=[
        "## The Night in Lyon",
        "Before the celebration in Cardiff there had been one last night in France. On 6 July 2016 Wales met Portugal in Lyon for a place in the final. They were without two of their men: Aaron Ramsey and Ben Davies were suspended, and James Collins and Andy King came into the side. Gareth Bale fired over from Wales’s first chance, a well-worked set piece, and forced the only save of the first half from Rui Patrício.[[cite:f28b-sky-semi]]",
        "Five minutes after half-time Cristiano Ronaldo rose above James Chester to head in, and three minutes later Nani turned in Ronaldo’s shot for a second. Bale twice tested Patrício with stinging shots from long range, and Wayne Hennessey saved well from José Fonte’s header, but the score stayed 2–0. It was the first match of the tournament in which Wales had not scored. Their run ended in the last four, the best finish they had ever reached at a major tournament.[[cite:f28b-sky-semi]]",
        "## The Anthem in Bordeaux",
        "What the players remembered most was not a goal. Jonny Owen’s film of that summer, Don’t Take Me Home, shows the singing of the anthem before the first match, against Slovakia, as one of its great moments. The captain, Ashley Williams, said that he had never seen a connection between a team and its fans like the one at that first game. Joe Allen said that he still got goose bumps when he thought of it, and Chris Coleman said that he would love to live those five minutes again.[[cite:f28b-sky-film]]",
        "## Fifty-eight Years in the Making",
        "When the film had its premiere in London’s West End in 2017, the makers looked back along the long road. In the foyer they played Paul Bodin’s penalty against Romania, the miss that kept Wales from the World Cup in the USA in 1994. Gary Speed’s family were there too. In nine months as manager, before his death in 2011, Speed had lifted Wales seventy-two places in the world rankings, and the team of 2016 was built on that work.[[cite:f28b-sky-film]]",
        "Sky Sports wrote that the summer of 2016 was Wales’s first tournament in fifty-eight years, and that by reaching the semi-finals they had equalled the best finish of any of the home nations since England won the World Cup in 1966. The players spoke of the trip as a time among friends, and Mark Evans said that afterwards people wanted to come to the Wales camps even when they were injured. That was the change the team brought home to Cardiff: to play for Wales had become the place every player wanted to be.[[cite:f28b-sky-film]]",
    ],
    cy=[
        "## Y Noson yn Lyon",
        "Cyn y dathlu yng Nghaerdydd bu un noson olaf yn Ffrainc. Ar 6 Gorffennaf 2016 wynebodd Cymru Bortiwgal yn Lyon am le yn y rownd derfynol. Roedd dau o’u dynion ar goll: roedd Aaron Ramsey a Ben Davies wedi’u gwahardd, a daeth James Collins ac Andy King i’r tîm. Taniodd Gareth Bale dros y trawst o gyfle cyntaf Cymru, cic osod a weithiwyd yn dda, a gorfodi’r unig arbediad yn yr hanner cyntaf gan Rui Patrício.[[cite:f28b-sky-semi]]",
        "Bum munud wedi’r egwyl cododd Cristiano Ronaldo uwchlaw James Chester i benio i’r rhwyd, a thri munud yn ddiweddarach trodd Nani ergyd Ronaldo i mewn am yr ail. Profodd Bale Patrício ddwywaith ag ergydion cryf o bell, ac arbedodd Wayne Hennessey yn dda rhag peniad José Fonte, ond arhosodd y sgôr yn 2–0. Hon oedd y gêm gyntaf yn y twrnamaint pan na sgoriodd Cymru. Daeth eu hymgyrch i ben yn y pedwar olaf, y canlyniad gorau a gawsant erioed mewn twrnamaint mawr.[[cite:f28b-sky-semi]]",
        "## Yr Anthem yn Bordeaux",
        "Nid gôl oedd y peth a gofiai’r chwaraewyr fwyaf. Mae ffilm Jonny Owen am yr haf hwnnw, Don’t Take Me Home, yn dangos canu’r anthem cyn y gêm gyntaf, yn erbyn Slofacia, fel un o’i munudau mawr. Dywedodd y capten, Ashley Williams, na welsai erioed y fath gysylltiad rhwng tîm a’i gefnogwyr ag yn y gêm gyntaf honno. Dywedodd Joe Allen ei fod yn dal i gael croen gŵydd wrth feddwl amdani, a dywedodd Chris Coleman yr hoffai ail-fyw’r pum munud hynny.[[cite:f28b-sky-film]]",
        "## Aros Hanner Can Mlynedd ac Wyth",
        "Pan gafodd y ffilm ei dangosiad cyntaf yn y West End yn Llundain yn 2017, edrychodd y gwneuthurwyr yn ôl ar hyd y ffordd hir. Yn y cyntedd dangoswyd cic o’r smotyn Paul Bodin yn erbyn Rwmania, y methiant a gadwodd Gymru o Gwpan y Byd yn UDA yn 1994. Roedd teulu Gary Speed yno hefyd. Mewn naw mis yn rheolwr, cyn ei farw yn 2011, roedd Speed wedi codi Cymru ddeuddeg lle a thrigain yn rhestr y byd, ac ar y gwaith hwnnw yr adeiladwyd tîm 2016.[[cite:f28b-sky-film]]",
        "Ysgrifennodd Sky Sports mai haf 2016 oedd twrnamaint cyntaf Cymru ers hanner can mlynedd ac wyth, a’u bod, drwy gyrraedd y rownd gynderfynol, wedi cyfartalu’r canlyniad gorau gan unrhyw un o’r gwledydd cartref ers i Loegr ennill Cwpan y Byd yn 1966. Soniai’r chwaraewyr am y daith fel amser ymhlith ffrindiau, a dywedodd Mark Evans fod pobl wedyn am ddod i wersylloedd Cymru hyd yn oed pan oeddent wedi’u hanafu. Dyna’r newid a ddaeth y tîm adref i Gaerdydd: chwarae dros Gymru oedd y lle y mynnai pob chwaraewr fod.[[cite:f28b-sky-film]]",
    ],
)

ADD["battle:mon1157"] = dict(
    en=[
        "## The King’s Great Plan",
        "The fleet was only one arm of a great plan, and Lloyd shows how carefully it had been laid. It was probably at the Council of Northampton, on 17 July 1157, that the war on Owain was settled. Henry had the support of other princes of north Wales against him: of Owain’s brother Cadwaladr, to whom the king had given an estate at Ness in Shropshire, of Madog ap Maredudd of Powys, of Madog’s brother Iorwerth Goch, and of Hywel of Arwystli. To keep his host in the field for longer, the king called up fewer knights for a longer term of service, and the sheriff of Shropshire, William fitz Alan, brought longbowmen from the border.[[cite:f28b-lloyd2-1157]]",
        "Owain and his sons Dafydd and Cynan were ready. Owain took his stand at Basingwerk, Dinas Basing, the old stronghold at the north end of Wat’s Dyke that barred the road to Rhuddlan, and his sons held the great wood to the west, as far south as Hawarden. While the fleet sailed round to Môn, the king’s army was fighting its way along the coast against them.[[cite:f28b-lloyd2-1157]]",
        "## The Sons of Nest",
        "The two leaders of the landing were men of Dyfed. Lloyd notes that Henry fitz Henry, the king’s son by Nest, held lands in Narberth and in Pebidiog, the country around St Davids. Robert fitz Stephen was the son of Stephen, constable of Cardigan in 1136, and of the same Nest. He followed his father at Cardigan, held lands in Cemais too, and gave Llanfyrnach on the Taf to the house of Slebech.[[cite:f28b-lloyd2-1157]]",
        "## The Price of Peace",
        "The peace that followed Tal Moelfre cost Owain dear, but it kept him a king. Lloyd sets out the terms. Owain did homage to Henry and gave hostages, and that year the sheriffs of London paid seventy-two shillings for clothes for Owain’s hostages. He gave Cadwaladr back his lands and gave up his claim to Tegeingl, the land between the Clwyd and the Dee. Rhuddlan became a royal border castle under Hugh of Beauchamp, and Basingwerk was fortified. On his way home through Chester the king gave the monks of Basingwerk the vill of Glossop in Derbyshire, perhaps, Lloyd thought, as a thank-offering for his escape in the woods.[[cite:f28b-lloyd2-1157]]",
        "Lloyd wrote that Owain’s sun, which had shone so brightly, was clouded for a while. ‘Yet it was but a temporary obscuration,’ he went on; ‘in a few years the clouds which had gathered are seen slowly to disperse and his career ends as brilliantly as it had begun.’ The men of Môn who rose in the night to defend the churches of their saints had helped Gwynedd come through that summer whole.[[cite:f28b-lloyd2-1157]]",
    ],
    cy=[
        "## Cynllun Mawr y Brenin",
        "Un fraich yn unig o gynllun mawr oedd y llynges, a dengys Lloyd mor ofalus y’i lluniwyd. Yng Nghyngor Northampton, ar 17 Gorffennaf 1157, yn ôl pob tebyg, y penderfynwyd ar y rhyfel yn erbyn Owain. Roedd gan Harri gefnogaeth tywysogion eraill gogledd Cymru yn ei erbyn: Cadwaladr, brawd Owain, a gawsai ystad gan y brenin yn Ness yn Swydd Amwythig, Madog ap Maredudd o Bowys, Iorwerth Goch, brawd Madog, a Hywel o Arwystli. Er mwyn cadw ei lu yn y maes yn hwy, galwodd y brenin lai o farchogion am dymor hwy o wasanaeth, a daeth siryf Swydd Amwythig, William fitz Alan, â saethwyr bwa hir o’r ffin.[[cite:f28b-lloyd2-1157]]",
        "Roedd Owain a’i feibion Dafydd a Chynan yn barod. Safodd Owain yn Ninas Basing, yr hen gadarnle ym mhen gogleddol Clawdd Wat a gaeai’r ffordd i Ruddlan, a daliai ei feibion y goedwig fawr i’r gorllewin, cyn belled i’r de â Phenarlâg. Tra hwyliai’r llynges o amgylch i Fôn, roedd byddin y brenin yn ymladd ei ffordd ar hyd yr arfordir yn eu herbyn.[[cite:f28b-lloyd2-1157]]",
        "## Meibion Nest",
        "Gwŷr o Ddyfed oedd dau arweinydd y glanio. Noda Lloyd fod Henry fitz Henry, mab y brenin o Nest, yn dal tiroedd yn Arberth ac ym Mhebidiog, y wlad o amgylch Tyddewi. Roedd Robert fitz Stephen yn fab i Stephen, cwnstabl Aberteifi yn 1136, ac i’r un Nest. Olynodd ei dad yn Aberteifi, daliai diroedd yng Nghemais hefyd, a rhoddodd Lanfyrnach ar Daf i dŷ Slebets.[[cite:f28b-lloyd2-1157]]",
        "## Pris yr Heddwch",
        "Costiodd yr heddwch a ddilynodd Tal Moelfre yn ddrud i Owain, ond cadwodd ef yn frenin. Gesyd Lloyd yr amodau. Gwnaeth Owain wrogaeth i Harri a rhoi gwystlon, a’r flwyddyn honno talodd siryfion Llundain ddeuddeg swllt a thrigain am ddillad i wystlon Owain. Rhoddodd ei diroedd yn ôl i Gadwaladr ac ildio’i hawl ar Degeingl, y tir rhwng Clwyd a Dyfrdwy. Aeth Rhuddlan yn gastell brenhinol ar y ffin dan Hugh o Beauchamp, a chadarnhawyd Dinas Basing. Ar ei ffordd adref drwy Gaer rhoddodd y brenin faenor Glossop yn Swydd Derby i fynaich Dinas Basing, efallai, yn nhyb Lloyd, o ddiolch am ddianc yn y coed.[[cite:f28b-lloyd2-1157]]",
        "Ysgrifennodd Lloyd i haul Owain, a fu’n disgleirio mor llachar, gael ei gymylu am dro. Ond dros dro yn unig y bu hynny, meddai; ymhen ychydig flynyddoedd chwalodd y cymylau’n araf, a daeth ei yrfa i ben mor ddisglair ag y dechreuodd. Roedd gwŷr Môn a gododd yn y nos i amddiffyn eglwysi eu saint wedi helpu Gwynedd i ddod drwy’r haf hwnnw’n gyfan.[[cite:f28b-lloyd2-1157]]",
    ],
)

ADD["person:iolo-goch"] = dict(
    en=[
        "## The Family at Llechryd",
        "Iolo’s own household can be traced in the genealogies and the records of his day. Dafydd Johnston, writing in the Dictionary of Welsh Biography, notes that his mother was Ithel Goch’s second wife, and that two of his brothers are named, Gruffudd and Tudur Goch. One daughter, Nest, appears in the genealogy, and Dafydd ab Iolo Goch and Iolyn ab Iolo Goch, who witness documents in Maelor around the end of the fourteenth century, were very likely his sons. In one poem Iolo tells of riding home to Llechryd on a new horse.[[cite:f28b-dwb-iolo]]",
        "His learning came from the Church. A chorister’s schooling, Johnston writes, would have taught him to read and write both Latin and Welsh, and a grammar book of his own time describes Iolo as a poet who could ‘write poetry correctly’. Lines from his ode to the Virgin Mary, written in the margin of the Book of the Anchorite of Llanddewi Brefi, may even be in his own hand.[[cite:f28b-dwb-iolo]]",
        "## Thirty-nine Poems",
        "His earliest poems date from the 1340s, and his career ran on for fifty years and more, until 1397 at least. The most recent edition of his work holds thirty-nine poems, though many more are given to him in the manuscripts. Churchmen of St Asaph were his patrons all his life, from Bishop Dafydd ap Bleddyn in the 1340s to Bishop Ieuan Trefor in the 1390s. Among his love poems is a richly worked description of a girl, the only cywydd in the Red Book of Hergest.[[cite:f28b-dwb-iolo]]",
        "His religious poems show his devotion to the Virgin Mary, to Saint David and to other saints. One long poem seeks the blessing of Mary and the apostles on the Day of Judgement, and his prayer to Christ and the saints for protection from death may reflect the fear of the Black Death, which came in his lifetime.[[cite:f28b-dwb-iolo]]",
        "## The Ploughman and the Order of Things",
        "Johnston sees one ideal running through Iolo’s praise: a settled and stable order in society. It shines in his picture of Owain Glyndŵr’s court at Sycharth, and in Cywydd y Llafurwr, which praises the ploughman for humbly keeping his place in the world, perhaps an answer to the unrest of the Peasants’ Revolt in England in 1381. Iolo was at his best when he celebrated the feats of arms of his patrons, and one of his poems hints that he may have served as a soldier himself.[[cite:f28b-dwb-iolo]]",
        "In carrying the cywydd into praise, Johnston writes, Iolo brought with him some of the ways of praise of the Poets of the Princes. So the red-haired poet of the Vale of Clwyd joined the old court poetry of the princes to the new measure, and the poets who sang to the gentry of Wales after him sang in the measure that Iolo had made fit for a lord’s hall.[[cite:f28b-dwb-iolo]]",
    ],
    cy=[
        "## Y Teulu yn Llechryd",
        "Gellir olrhain teulu Iolo ei hun yn yr achau ac yng nghofnodion ei oes. Noda Dafydd Johnston, yn y Bywgraffiadur Cymreig, mai ail wraig Ithel Goch oedd ei fam, a bod dau o’i frodyr wedi’u henwi, Gruffudd a Thudur Goch. Mae un ferch, Nest, yn yr ach, ac mae’n debyg iawn mai ei feibion oedd Dafydd ab Iolo Goch ac Iolyn ab Iolo Goch, sy’n dystion mewn dogfennau ym Maelor tua diwedd y bedwaredd ganrif ar ddeg. Mewn un gerdd mae Iolo’n sôn am farchogaeth adref i Lechryd ar geffyl newydd.[[cite:f28b-dwb-iolo]]",
        "O’r Eglwys y daeth ei ddysg. Byddai addysg côr-fachgen, medd Johnston, wedi’i ddysgu i ddarllen ac ysgrifennu Lladin a Chymraeg, ac mae llyfr gramadeg o’i oes ei hun yn disgrifio Iolo fel bardd a allai ‘ganu’n gywir’. Gall fod llinellau o’i awdl i’r Forwyn Fair, a ysgrifennwyd yn ymyl Llyfr Ancr Llanddewibrefi, yn ei law ef ei hun.[[cite:f28b-dwb-iolo]]",
        "## Tri Deg Naw o Gerddi",
        "Perthyn ei gerddi cynharaf i’r 1340au, a pharhaodd ei yrfa am hanner can mlynedd a mwy, hyd 1397 o leiaf. Mae’r golygiad diweddaraf o’i waith yn cynnwys tri deg naw o gerddi, er bod llawer mwy yn cael eu priodoli iddo yn y llawysgrifau. Gwŷr eglwysig Llanelwy oedd ei noddwyr ar hyd ei oes, o’r Esgob Dafydd ap Bleddyn yn y 1340au i’r Esgob Ieuan Trefor yn y 1390au. Ymhlith ei gerddi serch mae disgrifiad cyfoethog o ferch, yr unig gywydd yn Llyfr Coch Hergest.[[cite:f28b-dwb-iolo]]",
        "Dengys ei gerddi crefyddol ei ddefosiwn i’r Forwyn Fair, i Ddewi Sant ac i saint eraill. Mae un gerdd hir yn ceisio bendith Mair a’r apostolion ar Ddydd y Farn, a gall fod ei weddi ar Grist a’r saint am nawdd rhag angau yn adlewyrchu ofn y Pla Du, a ddaeth yn ystod ei oes.[[cite:f28b-dwb-iolo]]",
        "## Yr Aradwr a Threfn y Byd",
        "Gwêl Johnston un ddelfryd yn rhedeg drwy foliant Iolo: trefn sefydlog a diogel mewn cymdeithas. Mae’n disgleirio yn ei ddarlun o lys Owain Glyndŵr yn Sycharth, ac yng Nghywydd y Llafurwr, sy’n canmol yr aradwr am gadw’i le yn y byd yn ostyngedig, ateb efallai i gynnwrf Gwrthryfel y Werin yn Lloegr yn 1381. Roedd Iolo ar ei orau wrth ddathlu campau milwrol ei noddwyr, ac mae un o’i gerddi’n awgrymu y gallai yntau fod wedi gwasanaethu fel milwr.[[cite:f28b-dwb-iolo]]",
        "Wrth ddwyn y cywydd i’r mawl, medd Johnston, daeth Iolo â rhai o ddulliau moliant Beirdd y Tywysogion gydag ef. Felly unodd bardd pengoch Dyffryn Clwyd hen ganu llys y tywysogion â’r mesur newydd, a chanodd y beirdd a ganai i uchelwyr Cymru ar ei ôl yn y mesur a wnaeth Iolo’n deilwng o neuadd arglwydd.[[cite:f28b-dwb-iolo]]",
    ],
)

ADD["event:Brychan’s kingdom"] = dict(
    en=[
        "## The Three Cantrefs",
        "Brychan’s family spread across the sea, but his kingdom stayed at home in the valleys of the Usk and the Llynfi. J. E. Lloyd describes Brycheiniog as reaching from Buellt and Elfael in the north to Gwent and Morgannwg in the south, taking in all of Brecknockshire except Buellt. From the earliest times of which Welsh tradition speaks, he writes, it was an independent realm, and its later kings traced their line to Brychan through his son Rhain Dremrudd, the Red-eyed, so that Brychan may be seen as the real founder of the dynasty.[[cite:f28b-lloyd1-brych]]",
        "The land was divided into three cantrefs. Two of their names, Cantref Selyf and Cantref Tewdos, the cantrefs of Solomon and of Theodosius, suggest to Lloyd that the kingdom was once shared between heirs. Before the Normans came, the chief royal seat was Talgarth, where Brychan himself is said to have kept his court, guarding the vale of the Llynfi. Trecastell, near Llywel church, and Ystrad Yw, in the little valley of the Rhiangoll, were probably strongholds of the kingdom too.[[cite:f28b-lloyd1-brych]]",
        "## The Kings After Brychan",
        "The pedigree of the later kings has come down in a broken form, Lloyd warns, but a few of them can still be seen. In the seventh century one Awst seems to have been the ruling prince. Somewhat later Tewdwr ap Rhain and Elwystl ab Awst shared the kingdom between them, and in the age of Alfred the realm was held by Elise ap Tewdwr, of the line of old Brychan. Asser, the Welsh scholar at Alfred’s court, says that Elise was one of the Welsh kings who placed themselves under Alfred’s protection.[[cite:f28b-lloyd1-brych,f28b-lloyd1-916]]",
        "## The Royal Court by the Lake",
        "The kingdom paid for its place between greater neighbours. In the early summer of AD 916 Æthelflæd, the Lady of the Mercians, invaded Brycheiniog, stormed a royal stronghold near Llyn Syfaddan, the lake of Llan-gors, and carried off the queen with a number of the court. The king then was probably Tewdwr ab Elise, the son of the Elise of Asser’s day. Tewdwr dealt with Bishop Llibio of Llandaf, who held the see from 927 to 929, and once he witnessed beside Hywel Dda at the court of the English king Athelstan. Lloyd notes too that a crannog, a dwelling built out in the water, was found in the lake, though in his day its age could not be fixed.[[cite:f28b-lloyd1-916]]",
        "Brycheiniog, Lloyd writes, kept its independence until the tenth century was well advanced. Its churches remembered the founding family. Cynog, son of Brychan, the chief saint of the land, lay at Merthyr Cynog, and Cynidr, a grandson of Brychan, held Y Clas ar Wy, which the English called Glasbury. When Bernard de Neufmarché came in over the Wye from 1088, it was still, in Lloyd’s words, the ancient realm of Brychan that he set out to win.[[cite:f28b-lloyd1-brych,f28b-lloyd2-brecon]]",
    ],
    cy=[
        "## Y Tri Chantref",
        "Lledodd teulu Brychan dros y môr, ond arhosodd ei deyrnas gartref yn nyffrynnoedd Wysg a Llynfi. Disgrifia J. E. Lloyd Frycheiniog yn ymestyn o Fuellt ac Elfael yn y gogledd i Went a Morgannwg yn y de, gan gynnwys holl Sir Frycheiniog ac eithrio Buellt. O’r cyfnod cynharaf y sonia traddodiad Cymru amdano, ysgrifennodd, roedd yn deyrnas annibynnol, a’i brenhinoedd diweddarach yn olrhain eu llinach i Frychan drwy ei fab Rhain Dremrudd, fel y gellir ystyried Brychan yn wir sylfaenydd y llinach.[[cite:f28b-lloyd1-brych]]",
        "Rhannwyd y wlad yn dri chantref. Mae dau o’u henwau, Cantref Selyf a Chantref Tewdos, cantrefi Solomon a Theodosius, yn awgrymu i Lloyd fod y deyrnas wedi’i rhannu unwaith rhwng etifeddion. Cyn i’r Normaniaid ddod, y prif lys brenhinol oedd Talgarth, lle dywedir i Frychan ei hun gadw ei lys, gan warchod dyffryn Llynfi. Roedd Trecastell, ger eglwys Llywel, ac Ystrad Yw, yng nghwm bach Rhiangoll, yn gadarnleoedd i’r deyrnas hefyd, yn ôl pob tebyg.[[cite:f28b-lloyd1-brych]]",
        "## Y Brenhinoedd Wedi Brychan",
        "Daeth ach y brenhinoedd diweddarach i lawr ar ffurf doredig, rhybuddia Lloyd, ond gellir gweld rhai ohonynt o hyd. Yn y seithfed ganrif mae’n ymddangos mai un Awst oedd y tywysog a deyrnasai. Ychydig yn ddiweddarach rhannodd Tewdwr ap Rhain ac Elwystl ab Awst y deyrnas rhyngddynt, ac yn oes Alfred daliwyd y deyrnas gan Elise ap Tewdwr, o linach yr hen Frychan. Dywed Asser, yr ysgolhaig o Gymro yn llys Alfred, fod Elise yn un o’r brenhinoedd Cymreig a osododd eu hunain dan nawdd Alfred.[[cite:f28b-lloyd1-brych,f28b-lloyd1-916]]",
        "## Y Llys Brenhinol ger y Llyn",
        "Talodd y deyrnas am ei lle rhwng cymdogion mwy. Ddechrau haf 916 OC goresgynnodd Æthelflæd, Arglwyddes y Mersiaid, Frycheiniog, cipio caer frenhinol ger Llyn Syfaddan, llyn Llan-gors, a dwyn y frenhines ymaith gyda nifer o’r llys. Y brenin bryd hynny, yn ôl pob tebyg, oedd Tewdwr ab Elise, mab Elise oes Asser. Bu Tewdwr yn ymwneud â’r Esgob Llibio o Landaf, a ddaliai’r esgobaeth o 927 hyd 929, ac unwaith bu’n dyst wrth ochr Hywel Dda yn llys Athelstan, brenin Lloegr. Noda Lloyd hefyd i grannog, annedd a godwyd allan yn y dŵr, gael ei ganfod yn y llyn, er na ellid pennu ei oed yn ei ddydd ef.[[cite:f28b-lloyd1-916]]",
        "Cadwodd Brycheiniog ei hannibyniaeth, medd Lloyd, hyd yn ddwfn i’r ddegfed ganrif. Cofiai ei heglwysi am y teulu a’i sefydlodd. Gorweddai Cynog fab Brychan, prif sant y wlad, ym Merthyr Cynog, a daliai Cynidr, ŵyr Brychan, y Clas ar Wy, a alwai’r Saeson yn Glasbury. Pan ddaeth Bernard de Neufmarché i mewn dros Wy o 1088 ymlaen, hen deyrnas Brychan, yng ngeiriau Lloyd, oedd yr hyn y ceisiai ei hennill.[[cite:f28b-lloyd1-brych,f28b-lloyd2-brecon]]",
    ],
)

ADD["place:pontnewydd"] = dict(
    en=[
        "## The First Diggers",
        "Long before the National Museum came in 1978, Pontnewydd had drawn the curious. In the nineteenth century, an article in Antiquity recalls, the cave was dug by William Boyd Dawkins, Thomas McKenny Hughes and the Rev. D. R. Thomas, and they found a human molar that George Busk called ‘of very large size’. That tooth has since been lost.[[cite:pont-antiquity]] The museum’s own history of the Elwy caves says that Hughes found his large human tooth in 1874, and that the story of these caves takes in a visit by Charles Darwin and Adam Sedgwick in 1831.[[cite:pont-walker]]",
        "## How the Cave Was Dated",
        "The first scientific report of the new finds, in the journal Nature, described hand-axes and a human molar close to the early Neanderthal teeth of Krapina in Croatia, and like them taurodont, with large pulp hollows and short roots. It gave the site a date of around 200,000 years, from uranium–thorium and thermoluminescence.[[cite:pont-nature]] Later work tested the age with several methods at once: thermoluminescence on burnt flints and on stalagmite, uranium-series dating on thirty-one stalagmites, and electron spin resonance on the enamel of eleven teeth. Flints that had been heated in a fire gave one of the key dates.[[cite:pont-dating]]",
        "## Carried In by the Mud",
        "The people and the animals did not lie where they had died. The excavators explained that the layers had been carried into the cave by mudflows, so that tools and bones were swept along together. Among the tools were Levallois points, flakes and cores, scrapers and a fine Mousterian point, and flint made up little more than a tenth of them. Beside the lions and bears lay the bones of fox, reindeer, bison or wild ox, beaver and lemmings.[[cite:pont-green83]] Most of the stone came from Eryri, but a study at Bangor found that some of it had come from as far off as the Lake District. The denser lavas went into the hand-axes and cores, and flint, chert and fine tuff into the finer scrapers.[[cite:pont-jackson]]",
        "## Later Visitors",
        "People came back to the cave long after the Neanderthals had gone. In 1996 Stephen Aldhouse-Green, Paul Pettitt and Chris Stringer showed by radiocarbon dating that some human bones from Pontnewydd and from its neighbour Cae Gronw belonged to a much later use of the caves, and had no part in their oldest story.[[cite:f28b-pont-holocene]]",
        "That care to tell the old from the new is what makes the teeth from the Elwy so precious. Tested by one method after another, and set apart from the later bones, they stand as the oldest human remains known from Wales: the children and grown-ups who were, as far as anyone yet knows, the first people of Wales.[[cite:pont-museum]]",
    ],
    cy=[
        "## Y Cloddwyr Cyntaf",
        "Ymhell cyn i’r Amgueddfa Genedlaethol ddod yn 1978, roedd Bontnewydd wedi denu’r chwilfrydig. Yn y bedwaredd ganrif ar bymtheg, medd erthygl yn Antiquity, cloddiwyd yr ogof gan William Boyd Dawkins, Thomas McKenny Hughes a’r Parch. D. R. Thomas, a chawsant gilddant dynol a alwodd George Busk yn un ‘of very large size’. Collwyd y dant hwnnw ers hynny.[[cite:pont-antiquity]] Mae hanes yr amgueddfa ei hun o ogofâu’r Elwy yn dweud i Hughes gael ei ddant dynol mawr yn 1874, a bod hanes yr ogofâu hyn yn cynnwys ymweliad gan Charles Darwin ac Adam Sedgwick yn 1831.[[cite:pont-walker]]",
        "## Sut y Dyddiwyd yr Ogof",
        "Disgrifiodd yr adroddiad gwyddonol cyntaf ar y darganfyddiadau newydd, yn y cylchgrawn Nature, fwyeill llaw a childdant dynol tebyg i ddannedd Neanderthal cynnar Krapina yng Nghroatia, ac fel hwythau’n tawrodont, â cheudodau mwydion mawr a gwreiddiau byr. Rhoddodd ddyddiad o tua 200,000 o flynyddoedd i’r safle, drwy wraniwm–thoriwm a thermoymoleuedd.[[cite:pont-nature]] Profodd gwaith diweddarach yr oed â sawl dull ar unwaith: thermoymoleuedd ar fflintiau llosg ac ar stalagmid, dyddio cyfres-wraniwm ar un stalagmid ar ddeg ar hugain, a chyseiniant troelli electron ar enamel un dant ar ddeg. Rhoddodd fflintiau a fu mewn tân un o’r dyddiadau allweddol.[[cite:pont-dating]]",
        "## Wedi’u Cario i Mewn gan y Llaid",
        "Nid lle y buont farw y gorweddai’r bobl a’r anifeiliaid. Eglurodd y cloddwyr fod yr haenau wedi’u cario i’r ogof gan lifoedd llaid, fel bod offer ac esgyrn wedi’u sgubo ymlaen gyda’i gilydd. Ymhlith yr offer roedd pwyntiau Levallois, fflawiau a chreiddiau, crafwyr a phwynt Mousteraidd cain, a phrin fod fflint yn fwy na degfed ran ohonynt. Wrth ochr y llewod a’r eirth gorweddai esgyrn llwynog, carw Llychlyn, bison neu ych gwyllt, afanc a lemingiaid.[[cite:pont-green83]] O Eryri y daeth y rhan fwyaf o’r garreg, ond cafodd astudiaeth ym Mangor fod peth wedi dod o mor bell ag Ardal y Llynnoedd. Aeth y lafâu dwysaf i’r bwyeill llaw a’r creiddiau, a fflint, chert a thwff mân i’r crafwyr meinach.[[cite:pont-jackson]]",
        "## Ymwelwyr Diweddarach",
        "Nid anghofiwyd yr ogof pan adawodd y Neanderthaliaid. Yn 1996 dangosodd Stephen Aldhouse-Green, Paul Pettitt a Chris Stringer drwy ddyddio radiocarbon fod rhai esgyrn dynol o Bontnewydd ac o’i chymydog Cae Gronw yn perthyn i ddefnydd llawer diweddarach o’r ogofâu, heb ran yn eu hanes hynaf.[[cite:f28b-pont-holocene]]",
        "Y gofal hwnnw i wahaniaethu rhwng yr hen a’r newydd sy’n gwneud dannedd yr Elwy mor werthfawr. Wedi’u profi drwy un dull ar ôl y llall, a’u gosod ar wahân i’r esgyrn diweddarach, safant fel yr olion dynol hynaf a wyddys amdanynt yng Nghymru: y plant a’r oedolion a oedd, hyd y gŵyr neb eto, yn bobl gyntaf Cymru.[[cite:pont-museum]]",
    ],
)

ADD["event:The Elan Valley water opens"] = dict(
    en=[
        "## Fifty Thousand Men",
        "Behind the royal day lay a vast labour, and the Elan Valley Trust gives its measure. The scheme cost £6 million and gave work to some 50,000 men over the years. Only the inside of the dams was built of the local rock; the hand-chiselled stone that faces them was brought from Glamorgan. The aqueduct to Birmingham was built by outside contractors in sections from 1896, following the contours of the land. Along its whole length it falls only 52 metres, and the water takes about three days to make the journey.[[cite:f24a-elan-trust]]",
        "## Life in the Village",
        "The Trust’s account of Elan Village shows a camp run with great care. Single men lived eight to a house with a married couple, and a guard kept watch for drink and for visitors who had no business there. The workers’ children went to school until they were eleven. There were hospitals, a bath house, a library, a hall and a shop, and the streets were lit by electricity made from the water itself.[[cite:f24a-elan-trust]]",
        "## The Hidden Dam and the Filter Beds",
        "The engineers had one problem to solve with special care. Caban Coch lies too low for its water to run to Birmingham by gravity, so the dam of Garreg Ddu was built under the water to hold the level up at the Foel Tower, where the aqueduct begins. From there the water passes through a brick-lined tunnel to thirty filter beds, set high on the hillside east of Caban Coch at great extra cost so that the gentle fall of 1 in 2,300 could be kept. Today about 360 million litres a day can be taken for Birmingham, and compensation water is let down the Elan and the Wye, so that south Wales gains from it too.[[cite:f24a-elan-trust]]",
        "## Claerwen and Nant-y-Gro",
        "The second phase brought new hands to the valley. The Claerwen dam, of concrete faced with stone, was built by 470 men, and its masonry was laid by a hundred Italian stonemasons, while Britain’s own masons were rebuilding the House of Commons.[[cite:f24a-elan-trust]]",
        "One small dam from the first works found a strange second life. Nant-y-Gro, an abandoned dam in a quiet corner of the valley, was in size a fifth of the great dams of the Ruhr, and in July 1942 the first charge made for Barnes Wallis’s bouncing bomb, 280 lb of high explosive, was tested against it and destroyed its central section. The trial helped prepare the raid of 16–17 May 1943, when nineteen Lancasters of 617 Squadron set out against the Ruhr dams. The broken dam is now a scheduled ancient monument, reached by a path from Caban Coch, and so the valley given up for Birmingham’s water also holds a page in the history of the Second World War.[[cite:f28b-brn-nantygro]]",
    ],
    cy=[
        "## Hanner Can Mil o Ddynion",
        "Y tu ôl i’r diwrnod brenhinol roedd llafur enfawr, ac mae Ymddiriedolaeth Cwm Elan yn rhoi ei fesur. Costiodd y cynllun £6 miliwn a rhoi gwaith i ryw hanner can mil o ddynion dros y blynyddoedd. Dim ond tu mewn yr argaeau a adeiladwyd o’r graig leol; daethpwyd â’r garreg a naddwyd â llaw sydd ar eu hwyneb o Forgannwg. Adeiladwyd y draphont ddŵr i Birmingham gan gontractwyr o’r tu allan fesul darn o 1896 ymlaen, gan ddilyn llinellau’r tir. Ar hyd ei holl hyd nid yw’n disgyn ond 52 metr, ac mae’r dŵr yn cymryd tua thridiau i wneud y daith.[[cite:f24a-elan-trust]]",
        "## Bywyd yn y Pentref",
        "Mae hanes yr Ymddiriedolaeth am Bentref Elan yn dangos gwersyll a redid yn ofalus iawn. Roedd dynion dibriod yn byw wyth i dŷ gyda phâr priod, a gwyliai gard rhag diod a rhag ymwelwyr heb fusnes yno. Âi plant y gweithwyr i’r ysgol nes eu bod yn un ar ddeg. Roedd yno ysbytai, baddondy, llyfrgell, neuadd a siop, a goleuid y strydoedd gan drydan a wnaed o’r dŵr ei hun.[[cite:f24a-elan-trust]]",
        "## Yr Argae Cudd a’r Gwelyau Hidlo",
        "Roedd gan y peirianwyr un broblem i’w datrys yn arbennig o ofalus. Mae Caban Coch yn rhy isel i’w ddŵr redeg i Birmingham drwy ddisgyrchiant, felly adeiladwyd argae Garreg Ddu dan y dŵr i gadw’r lefel i fyny wrth Dŵr y Foel, lle mae’r draphont yn dechrau. Oddi yno mae’r dŵr yn mynd drwy dwnnel wedi’i leinio â brics i ddeg ar hugain o welyau hidlo, a osodwyd yn uchel ar y llethr i’r dwyrain o Gaban Coch ar gost ychwanegol fawr er mwyn cadw’r cwymp graddol o 1 mewn 2,300. Heddiw gellir cymryd tua 360 miliwn litr y dydd i Birmingham, a gollyngir dŵr iawndal i lawr Elan a Gwy, fel bod de Cymru’n elwa hefyd.[[cite:f24a-elan-trust]]",
        "## Claerwen a Nant-y-Gro",
        "Daeth yr ail gam â dwylo newydd i’r cwm. Adeiladwyd argae Claerwen, o goncrit ag wyneb o garreg, gan 470 o ddynion, a gosodwyd ei waith maen gan gant o seiri maen o’r Eidal, tra oedd seiri maen Prydain ei hun yn ailadeiladu Tŷ’r Cyffredin.[[cite:f24a-elan-trust]]",
        "Cafodd un argae fach o’r gwaith cyntaf ail fywyd rhyfedd. Roedd Nant-y-Gro, argae segur mewn cornel dawel o’r cwm, yn bumed ran o faint argaeau mawr y Ruhr, ac ym mis Gorffennaf 1942 profwyd yn ei herbyn y ffrwydryn cyntaf a wnaed ar gyfer bom bownsio Barnes Wallis, 280 pwys o ffrwydron cryf, a dinistrio’i chanol. Helpodd y prawf i baratoi cyrch 16–17 Mai 1943, pan aeth pedair Lancaster ar bymtheg o Sgwadron 617 yn erbyn argaeau’r Ruhr. Mae’r argae doredig bellach yn heneb gofrestredig, a cheir llwybr ati o Gaban Coch, ac felly mae’r cwm a ildiwyd er mwyn dŵr Birmingham hefyd yn dal tudalen yn hanes yr Ail Ryfel Byd.[[cite:f28b-brn-nantygro]]",
    ],
)

ADD["person:tasker-watkins"] = dict(
    en=[
        "## The Battle for ’s-Hertogenbosch",
        "The Victoria Cross was not the end of Tasker Watkins’s war. The Dictionary of Welsh Biography writes that as the 53rd (Welsh) Division pushed on across Normandy and Belgium into the Netherlands, he was made captain and, on 22 September 1944, acting major. He commanded a rifle company of the 1st/5th Welch in the liberation of ’s-Hertogenbosch, a Dutch city strongly held by the Germans, where from 22 to 27 October every street and house had to be cleared. It was counted the greatest battle of the Division in the campaign.[[cite:f28b-dwb-tasker]]",
        "There he was badly wounded by mortar shrapnel, so badly that the doctors thought of taking off his leg, but he persuaded them not to. No longer fit for the front, he commanded a company at an officer cadet training unit until he left the army on 28 May 1945 with the honorary rank of major. The city gave the Division its freedom on 27 October 1945, and Watkins kept up the bond between ’s-Hertogenbosch and Wales for the rest of his life, going back for its commemorations until the fiftieth anniversary in 1994.[[cite:f28b-dwb-tasker]]",
        "## Study in a Bombed Cathedral",
        "While he was still recovering from his wounds, in February 1945, he asked the Middle Temple to admit him without the usual qualifications, and he was accepted. After the war he moved with his wife and daughter to Llandaff, which was his home for the rest of his life. He studied for the Bar in the quiet of the bomb-damaged cathedral, close to the rented rooms his family shared with another family. The cathedral became his parish church, and he served on the committee that built the Welch Regiment’s chapel there, St David’s Chapel, where he is remembered.[[cite:f28b-dwb-tasker]]",
        "He was a Liberal in those years and spoke for Roderic Bowen in Cardiganshire in 1951, but he turned down the offer of a safe seat in Parliament.[[cite:f28b-dwb-tasker]]",
        "## The Wales and Chester Circuit",
        "His heart stayed with the courts of Wales. He became leader of the Wales and Chester Circuit in 1970, and when a Royal Commission proposed to share it out between circuits based in England, he pressed the case for keeping it. In the end the Commission recommended that it should stay, with Monmouthshire added. At the Aberfan tribunal he served as deputy to the Attorney General, Sir Elwyn Jones, gathering and presenting the evidence on what had made the tip slide; several of his own nephews had rushed to help in the rescue. Afterwards he weighed the claims on the Aberfan Disaster Fund without payment.[[cite:f28b-dwb-tasker]]",
        "## A Life of Service",
        "Wales honoured him in many ways. He was a deputy lieutenant of Glamorgan from 1956, president of the Royal British Legion in Wales from 1947 to 1968, and president of the University of Wales College of Medicine from 1987 to 1998. He was made a privy counsellor in 1980 and GBE in 1990, and in 2006 he became a Freeman of the City of Cardiff, when the Lord Mayor called him ‘one of Wales’ most notable citizens’. At Glamorgan Wanderers, where he had captained the second fifteen, he was president from 1968 until his death, and when he stepped down from the Welsh Rugby Union in 2004 he was made its honorary life vice patron, a post created for him alone.[[cite:f28b-dwb-tasker]]",
    ],
    cy=[
        "## Y Frwydr am ’s-Hertogenbosch",
        "Nid Croes Victoria oedd diwedd rhyfel Tasker Watkins. Dywed y Bywgraffiadur Cymreig iddo, wrth i’r 53ain Adran (Gymreig) wthio ymlaen ar draws Normandi a Gwlad Belg i’r Iseldiroedd, gael ei wneud yn gapten ac, ar 22 Medi 1944, yn uwch-gapten dros dro. Arweiniodd gwmni reiffl o’r 1af/5ed Gatrawd Gymreig yn rhyddhau ’s-Hertogenbosch, dinas yn yr Iseldiroedd a ddaliai’r Almaenwyr yn gryf, lle bu rhaid clirio pob stryd a thŷ rhwng 22 a 27 Hydref. Cyfrifid hi’n frwydr fwyaf yr Adran yn yr ymgyrch.[[cite:f28b-dwb-tasker]]",
        "Yno fe’i clwyfwyd yn ddrwg gan shrapnel bom mortar, mor ddrwg nes i’r meddygon ystyried torri ei goes, ond perswadiodd hwy i beidio. Gan nad oedd bellach yn ffit i’r rheng flaen, arweiniodd gwmni mewn uned hyfforddi swyddogion nes iddo adael y fyddin ar 28 Mai 1945 â gradd anrhydeddus uwch-gapten. Rhoddodd y ddinas ei rhyddid i’r Adran ar 27 Hydref 1945, a chadwodd Watkins y cwlwm rhwng ’s-Hertogenbosch a Chymru weddill ei oes, gan fynd yn ôl i’w choffáu hyd yr hanner canmlwyddiant yn 1994.[[cite:f28b-dwb-tasker]]",
        "## Astudio mewn Eglwys Gadeiriol a Fomiwyd",
        "Tra oedd yn dal i wella o’i glwyfau, ym mis Chwefror 1945, gofynnodd i’r Middle Temple ei dderbyn heb y cymwysterau arferol, a chafodd ei dderbyn. Wedi’r rhyfel symudodd gyda’i wraig a’i ferch i Landaf, a fu’n gartref iddo weddill ei oes. Astudiodd ar gyfer y Bar yn nhawelwch yr eglwys gadeiriol a ddifrodwyd gan fomiau, yn agos i’r ystafelloedd ar rent a rannai ei deulu â theulu arall. Daeth yr eglwys gadeiriol yn eglwys blwyf iddo, a gwasanaethodd ar y pwyllgor a gododd gapel y Gatrawd Gymreig yno, Capel Dewi Sant, lle y’i coffeir.[[cite:f28b-dwb-tasker]]",
        "Rhyddfrydwr ydoedd yn y blynyddoedd hynny, a siaradodd dros Roderic Bowen yng Ngheredigion yn 1951, ond gwrthododd y cynnig o sedd ddiogel yn y Senedd.[[cite:f28b-dwb-tasker]]",
        "## Cylchdaith Cymru a Chaer",
        "Arhosodd ei galon gyda llysoedd Cymru. Daeth yn arweinydd Cylchdaith Cymru a Chaer yn 1970, a phan gynigiodd Comisiwn Brenhinol ei rhannu rhwng cylchdeithiau a seiliwyd yn Lloegr, pwysodd yn daer am ei chadw. Yn y diwedd argymhellodd y Comisiwn y dylai aros, gan ychwanegu Sir Fynwy. Yn nhribiwnlys Aberfan bu’n ddirprwy i’r Twrnai Cyffredinol, Syr Elwyn Jones, yn casglu a chyflwyno’r dystiolaeth am yr hyn a barodd i’r domen lithro; roedd nifer o’i neiaint ei hun wedi rhuthro i helpu gyda’r achub. Wedyn pwysodd a mesur yr hawliadau ar Gronfa Trychineb Aberfan yn ddi-dâl.[[cite:f28b-dwb-tasker]]",
        "## Oes o Wasanaeth",
        "Anrhydeddodd Cymru ef mewn llawer ffordd. Bu’n ddirprwy raglaw Morgannwg o 1956, yn llywydd y Lleng Brydeinig Frenhinol yng Nghymru o 1947 hyd 1968, ac yn llywydd Coleg Meddygaeth Prifysgol Cymru o 1987 hyd 1998. Fe’i gwnaed yn aelod o’r Cyfrin Gyngor yn 1980 ac yn GBE yn 1990, ac yn 2006 daeth yn Rhyddfreiniwr Dinas Caerdydd, pan alwodd yr Arglwydd Faer ef yn un o ddinasyddion mwyaf nodedig Cymru. Yn Glamorgan Wanderers, lle bu’n gapten yr ail dîm, bu’n llywydd o 1968 hyd ei farw, a phan gamodd i lawr o Undeb Rygbi Cymru yn 2004 fe’i gwnaed yn is-noddwr oes anrhydeddus, swydd a grëwyd iddo ef yn unig.[[cite:f28b-dwb-tasker]]",
    ],
)

ADD["event:Patrick taken by Irish raiders"] = dict(
    en=[
        "## The Ship That Would Not Take Him",
        "Wherever his home lay, the road back to it began on the Irish shore, and Patrick writes that part too. When he reached the ship, a good two hundred miles from his master, it was about to sail. In Pádraig McCarthy’s translation of the Confessio: ‘I said I needed to set sail with them, but the captain was not at all pleased. He replied unpleasantly and angrily: “Don’t you dare try to come with us.”’ Patrick turned back towards the hut where he was lodging, praying as he went, and before he had finished his prayer one of the crew called him back.[[cite:f28b-confessio]]",
        "After three days at sea they came to land, and for twenty-eight days they travelled through a wilderness. Their food ran out. The captain turned to Patrick and asked why, if his God was so great, he could not pray for them. Patrick told them to turn to the Lord with all their hearts, ‘because nothing is impossible for him’, and from that day on, he says, they had plenty of food.[[cite:f28b-confessio]]",
        "## Home Among His Own",
        "‘A few years later I was again with my parents in Britain,’ he writes. ‘They welcomed me as a son, and they pleaded with me that, after all the many tribulations I had undergone, I should never leave them again.’ It was there, among his own people, that the call from Ireland came to him in the night.[[cite:f28b-confessio]]",
        "He never stopped thinking of that home. Late in life he wrote that he would gladly go to Britain ‘as if to visit my home country and my parents’, and on to Gaul to see the brothers there, but that he was bound in the Spirit to stay with the people he served for the rest of his life.[[cite:f28b-confessio]]",
        "## A Book Written in Ireland",
        "Patrick knew that his Latin was plain. He had not learned as others did, he says, and his speech had been ‘translated into a foreign language’; taken captive so young, he blushed to show how little schooling he had. Yet he wrote, and he ended his Confessio by calling it the writing ‘which Patrick, a sinner without learning, wrote in Ireland’.[[cite:f28b-confessio]]",
        "Eight manuscripts of his writings survive, and the oldest, of AD 807, is in the Book of Armagh at Trinity College, Dublin. His coming to Ireland is often dated to AD 432 and his death to AD 461. So the boy taken from his father’s home in Britain, perhaps from the hills above Banwen, still speaks across the centuries in his own words.[[cite:f28b-confessio]]",
    ],
    cy=[
        "## Y Llong Na Fynnai Mohono",
        "Lle bynnag yr oedd ei gartref, dechreuodd y ffordd yn ôl ato ar lan Iwerddon, ac mae Padrig yn adrodd y rhan honno hefyd. Pan gyrhaeddodd y llong, ddau gan milltir da o gartref ei feistr, roedd ar fin hwylio. Gofynnodd am gael hwylio gyda hwy, medd y Confessio, ond nid oedd y capten yn fodlon o gwbl, ac atebodd yn sarrug ac yn ddig na feiddiai ddod gyda hwy. Trodd Padrig yn ôl tua’r cwt lle lletyai, gan weddïo wrth fynd, a chyn iddo orffen ei weddi galwodd un o’r criw ef yn ôl.[[cite:f28b-confessio]]",
        "Wedi tridiau ar y môr daethant i dir, ac am wyth niwrnod ar hugain buont yn teithio drwy anialwch. Darfu eu bwyd. Trodd y capten at Badrig a gofyn pam, os oedd ei Dduw mor fawr, na allai weddïo drostynt. Dywedodd Padrig wrthynt am droi at yr Arglwydd â’u holl galon, gan nad oes dim yn amhosibl iddo, ac o’r dydd hwnnw ymlaen, meddai, roedd ganddynt ddigon o fwyd.[[cite:f28b-confessio]]",
        "## Gartref Ymhlith ei Bobl",
        "Rai blynyddoedd yn ddiweddarach, ysgrifennodd, roedd gyda’i rieni ym Mhrydain eto. Croesawasant ef fel mab, ac erfyn arno, wedi’r holl orthrymderau a ddioddefodd, i beidio byth â’u gadael eto. Yno, ymhlith ei bobl ei hun, y daeth yr alwad o Iwerddon ato yn y nos.[[cite:f28b-confessio]]",
        "Ni pheidiodd byth â meddwl am y cartref hwnnw. Yn hwyr yn ei oes ysgrifennodd yr âi’n llawen i Brydain, fel petai’n ymweld â’i wlad a’i rieni, ac ymlaen i Âl i weld y brodyr yno, ond bod yr Ysbryd yn ei rwymo i aros gyda’r bobl a wasanaethai am weddill ei oes.[[cite:f28b-confessio]]",
        "## Llyfr a Ysgrifennwyd yn Iwerddon",
        "Gwyddai Padrig fod ei Ladin yn blaen. Ni ddysgodd fel y gwnaeth eraill, meddai, a chyfieithwyd ei iaith i iaith estron; wedi’i gaethiwo mor ifanc, gwridai o ddangos cyn lleied o ysgol a gawsai. Eto i gyd fe ysgrifennodd, a gorffennodd ei Confessio drwy ei alw’n ysgrifen a ysgrifennodd Padrig, pechadur di-ddysg, yn Iwerddon.[[cite:f28b-confessio]]",
        "Erys wyth llawysgrif o’i ysgrifeniadau, ac mae’r hynaf, o 807 OC, yn Llyfr Armagh yng Ngholeg y Drindod, Dulyn. Dyddir ei ddyfodiad i Iwerddon yn aml i 432 OC a’i farw i 461 OC. Felly mae’r bachgen a gipiwyd o gartref ei dad ym Mhrydain, o’r bryniau uwchlaw’r Banwen efallai, yn dal i lefaru ar draws y canrifoedd yn ei eiriau ei hun.[[cite:f28b-confessio]]",
    ],
)

ADD["event:Half and half"] = dict(
    en=[
        "## Twinning",
        "None of this happened by chance. John Osmond, of the Institute of Welsh Affairs, explains that the balance came about because, before the first election in 1999, Welsh Labour and Plaid Cymru made strenuous efforts to choose women for seats they could win. Labour followed what he calls a radical and unprecedented twinning policy: constituencies were paired, each pair choosing one man and one woman, and fifteen women were elected among Labour’s twenty-eight members, later sixteen. Plaid Cymru put a woman at the head of each of its regional lists, with men and women in turn after her.[[cite:f28b-iwa-critical]]",
        "## The Road to 2003",
        "For 2003 Labour asked for women-only shortlists in six of the sixteen seats choosing new candidates. Montgomery volunteered, and the party named five more, so that Labour put forward women in Delyn, Llanelli, Monmouth, Ceredigion, Brecon and Radnor and Montgomery, alongside the fourteen women members standing again. Plaid Cymru once more put a woman first on every list, and where she was also standing in a seat she was likely to win, the second name was a woman too.[[cite:f28b-iwa-critical]]",
        "## A Giant Leap",
        "The leaders of the day were proud of what Wales had done. When the Cabinet first held as many women as men, in 2000, Rhodri Morgan said: ‘This is a small step for the Welsh Cabinet but it’s a giant leap for Welsh womankind.’ After the election of 2003 he told the Assembly: ‘It is a message that should ring around the world.’ The people of Wales, he said, had every right to be proud of having set a new world record.[[cite:f28b-iwa-critical]]",
        "In 2006 Trish Law won the Blaenau Gwent seat at a by-election, and from then until the end of the second Assembly in 2007 there were thirty-one women in the chamber, a majority.[[cite:f28b-iwa-critical]]",
        "## Women in the Chamber",
        "Osmond shows the difference it made. A study of the 327 plenary debates of the first Assembly, from 1999 to 2003, found that about half of them touched on equality or on issues that mattered most to women. In the second Assembly the Economic Development Committee, once mostly men, began with a majority of women. From the start the Assembly had kept family-friendly working hours, and when there was a move to sit until seven in the evening, women members from more than one party stood together and kept the hours as they were. The even split of May 2003 was the fruit of choices made years before, and it changed how the work of the Assembly was done.[[cite:f28b-iwa-critical]]",
    ],
    cy=[
        "## Gefeillio",
        "Ni ddigwyddodd dim o hyn ar hap. Eglura John Osmond, o’r Sefydliad Materion Cymreig, mai’r rheswm am y cydbwysedd oedd i Lafur Cymru a Phlaid Cymru, cyn yr etholiad cyntaf yn 1999, ymdrechu’n daer i ddewis menywod ar gyfer seddi y gallent eu hennill. Dilynodd Llafur yr hyn a eilw’n bolisi gefeillio radical a digynsail: parwyd etholaethau, a phob pâr yn dewis un dyn ac un fenyw, ac etholwyd pymtheg menyw ymhlith wyth aelod ar hugain Llafur, un ar bymtheg yn ddiweddarach. Rhoddodd Plaid Cymru fenyw ar ben pob un o’i rhestrau rhanbarthol, a dynion a menywod bob yn ail ar ei hôl.[[cite:f28b-iwa-critical]]",
        "## Y Ffordd at 2003",
        "Ar gyfer 2003 gofynnodd Llafur am restrau byr menywod yn unig mewn chwech o’r un sedd ar bymtheg a oedd yn dewis ymgeiswyr newydd. Gwirfoddolodd Trefaldwyn, ac enwodd y blaid bump arall, fel y cynigiodd Llafur fenywod yn Nelyn, Llanelli, Mynwy, Ceredigion, Brycheiniog a Maesyfed a Threfaldwyn, ochr yn ochr â’r pedwar aelod benywaidd ar ddeg a safai eto. Rhoddodd Plaid Cymru fenyw’n gyntaf ar bob rhestr unwaith eto, a lle roedd hi hefyd yn sefyll mewn sedd yr oedd yn debygol o’i hennill, menyw oedd yr ail enw hefyd.[[cite:f28b-iwa-critical]]",
        "## Naid Fawr",
        "Roedd arweinwyr y dydd yn falch o’r hyn a wnaeth Cymru. Pan oedd cynifer o fenywod â dynion yn y Cabinet am y tro cyntaf, yn 2000, dywedodd Rhodri Morgan mai cam bach i Gabinet Cymru oedd hwn ond naid fawr i fenywod Cymru. Wedi etholiad 2003 dywedodd wrth y Cynulliad y dylai’r neges atseinio o amgylch y byd. Roedd gan bobl Cymru, meddai, bob hawl i ymfalchïo iddynt osod record byd newydd.[[cite:f28b-iwa-critical]]",
        "Yn 2006 enillodd Trish Law sedd Blaenau Gwent mewn isetholiad, ac o hynny hyd ddiwedd yr ail Gynulliad yn 2007 roedd un fenyw ar ddeg ar hugain yn y siambr, yn fwyafrif.[[cite:f28b-iwa-critical]]",
        "## Menywod yn y Siambr",
        "Dengys Osmond y gwahaniaeth a wnaeth hyn. Cafodd astudiaeth o 327 dadl lawn y Cynulliad cyntaf, o 1999 hyd 2003, fod tua hanner ohonynt yn cyffwrdd â chydraddoldeb neu â materion a oedd yn bwysicaf i fenywod. Yn yr ail Gynulliad dechreuodd y Pwyllgor Datblygu Economaidd, a fu gynt yn ddynion gan mwyaf, â mwyafrif o fenywod. O’r dechrau cadwodd y Cynulliad oriau gwaith cyfeillgar i deuluoedd, a phan fu cynnig i eistedd tan saith y nos, safodd aelodau benywaidd o fwy nag un blaid gyda’i gilydd a chadw’r oriau fel yr oeddent. Ffrwyth dewisiadau a wnaed flynyddoedd ynghynt oedd rhaniad cyfartal Mai 2003, a newidiodd y ffordd y gwnaed gwaith y Cynulliad.[[cite:f28b-iwa-critical]]",
    ],
)

ADD["person:morgan-llwyd"] = dict(
    en=[
        "## Brampton Bryan",
        "From the house of Huw Llwyd, Morgan’s schooling took him over the border. The Dictionary of Welsh Biography writes that after his time at school in Wrexham, in 1634 and 1635, he spent a while at Brampton Bryan, by Llanfair Waterdine on the Shropshire border, a house well known as a home of learning. It was Walter Cradock’s preaching that woke his faith, and in the years of the wars, Evan Lewis Evans adds, he was deeply influenced by the teachings of the Fifth Monarchy men.[[cite:f28b-dwb-mllwyd]]",
        "## The Eagle, the Dove and the Raven",
        "His most famous book came out in 1653, and its title page tells what it is: Dirgelwch i rai i’w ddeall ac i eraill i’w watwar, sef Tri aderyn yn ymddiddan, yr Eryr, a’r Golomen, a’r Gigfran, ‘a mystery for some to understand and for others to mock, that is, three birds talking, the Eagle, the Dove and the Raven’. It calls itself ‘arwydd i annerch y Cymry’, a sign to greet the Cymry, in the year 1653, and it carries the number 666.[[cite:f28b-tri-1653]]",
        "The book opens with the Eagle asking the black Raven where it is flying. The Eagle reminds the Raven that it was the bird Noah sent out from the ark, which never came back, while the dove returned with a green leaf in its beak. Then the Eagle calls on the Dove, for her counsel is needed: let all be heard, and the best be chosen. The Dove answers that she wishes to show the mystery of the waters of the flood, of the old world and the new, and to bring the green leaf and good news to those who will be saved.[[cite:f28b-tri-1653]]",
        "In 1900 the book was printed again letter for letter from the first edition, in London and Bangor, and Morgan Llwyd’s surviving works were gathered by the University of Wales in two volumes, in 1899 and 1908.[[cite:f28b-tri-1653,f28b-dwb-mllwyd]]",
        "## The Other Books",
        "The list of his works in the Dictionary of Welsh Biography shows how long his words were read. His Welsh version of writings of Jacob Boehme was printed at Shrewsbury in 1737. Gair o’r Gair, ‘A Word of the Word’, was printed at Carmarthen in 1745, and Gwyddor Uchod, on how the planets rule the body, at Carmarthen about 1727. A dialogue between an old man and a child, Ymddiddan rhwng henwr a phlentyn, is kept in manuscript at the National Library of Wales, and later finds, enough to fill another volume, still wait to be published.[[cite:f28b-dwb-mllwyd]]",
        "So the boy from Cynfal, who learned his faith in Wrexham and gave his life to the gathered church there, left behind a body of writing in Cymraeg that the printers of Carmarthen were still setting in type long after he had gone, and a book of three birds that the Dictionary calls a famous classic.[[cite:f28b-dwb-mllwyd]]",
    ],
    cy=[
        "## Brampton Bryan",
        "O dŷ Huw Llwyd aeth addysg Morgan ag ef dros y ffin. Dywed y Bywgraffiadur Cymreig iddo, wedi’i gyfnod yn yr ysgol yn Wrecsam, yn 1634 a 1635, dreulio amser yn Brampton Bryan, ger Llanfair Waterdine ar ffin Swydd Amwythig, tŷ a oedd yn enwog fel cartref dysg. Pregethu Walter Cradoc a ddeffrodd ei ffydd, ac ym mlynyddoedd y rhyfeloedd, ychwanega Evan Lewis Evans, cafodd dysgeidiaeth dynion y Bumed Frenhiniaeth ddylanwad dwfn arno.[[cite:f28b-dwb-mllwyd]]",
        "## Yr Eryr, y Golomen a’r Gigfran",
        "Daeth ei lyfr enwocaf allan yn 1653, ac mae ei wyneb-ddalen yn dweud beth ydyw: Dirgelwch i rai i’w ddeall ac i eraill i’w watwar, sef Tri aderyn yn ymddiddan, yr Eryr, a’r Golomen, a’r Gigfran. Geilw’i hun yn ‘arwydd i annerch y Cymry’, yn y flwyddyn 1653, ac mae’n dwyn y rhif 666.[[cite:f28b-tri-1653]]",
        "Mae’r llyfr yn agor â’r Eryr yn gofyn i’r Gigfran ddu i ble mae’n hedfan. Mae’r Eryr yn atgoffa’r Gigfran mai hi oedd yr aderyn a anfonodd Noa allan o’r arch, na ddaeth byth yn ôl, tra dychwelodd y golomen â deilen werdd yn ei phig. Yna mae’r Eryr yn galw ar y Golomen, gan fod angen ei chyngor: ‘Gwrandawn ar bawb, a dewiswn y gorau.’ Etyb y Golomen ei bod am ddangos dirgelwch dyfroedd y dilyw, yr hen fyd a’r newydd, a dwyn y ddeilen las a newydd da i’r rhai a achubir.[[cite:f28b-tri-1653]]",
        "Yn 1900 argraffwyd y llyfr eto, lythyren am lythyren o’r argraffiad cyntaf, yn Llundain a Bangor, a chasglwyd gweithiau Morgan Llwyd a oroesodd gan Brifysgol Cymru mewn dwy gyfrol, yn 1899 a 1908.[[cite:f28b-tri-1653,f28b-dwb-mllwyd]]",
        "## Y Llyfrau Eraill",
        "Dengys y rhestr o’i weithiau yn y Bywgraffiadur Cymreig mor hir y darllenwyd ei eiriau. Argraffwyd ei fersiwn Cymraeg o ysgrifeniadau Jacob Boehme yn Amwythig yn 1737. Argraffwyd Gair o’r Gair yng Nghaerfyrddin yn 1745, a Gwyddor Uchod, am y modd y mae’r planedau’n rheoli’r corff, yng Nghaerfyrddin tua 1727. Cedwir ymddiddan rhwng hen ŵr a phlentyn, Ymddiddan rhwng henwr a phlentyn, mewn llawysgrif yn Llyfrgell Genedlaethol Cymru, ac mae darganfyddiadau diweddarach, digon i lenwi cyfrol arall, yn dal i aros eu cyhoeddi.[[cite:f28b-dwb-mllwyd]]",
        "Felly gadawodd y bachgen o Gynfal, a ddysgodd ei ffydd yn Wrecsam ac a roddodd ei oes i’r eglwys gynnull yno, gorff o ysgrifennu yn Gymraeg yr oedd argraffwyr Caerfyrddin yn dal i’w osod mewn teip ymhell wedi iddo fynd, a llyfr am dri aderyn a eilw’r Bywgraffiadur yn glasur enwog.[[cite:f28b-dwb-mllwyd]]",
    ],
)

ADD["battle:chester"] = dict(
    en=[
        "## The Meeting at Augustine’s Oak",
        "Bede told the story of the monks of Bangor for a reason of his own, and it begins at a meeting by the Severn. Probably in AD 602 or 603, Lloyd writes, Augustine, the missionary sent from Rome to the English, met the leading clergy of the Britons at a place that long bore the name of Augustine’s Oak, probably Aust, near the Severn estuary. The British bishops asked for a fuller meeting. To the second came seven bishops and many learned men, above all, says Bede, from the great monastery of Bangor under its abbot Dunod.[[cite:f28b-lloyd1-augustine]]",
        "Augustine asked three things of them: that they keep Easter by the Roman reckoning, complete baptism as it was done at Rome, and join him in preaching to the English. To none of these would the Britons agree, nor would they take Augustine as their archbishop. Bede also kept a story, Lloyd thought from a British source, of a hermit whom the Britons asked for advice. If Augustine rose to greet them, the hermit said, they should hear him as a true servant of Christ; if he kept his seat, they should have nothing to do with him. Augustine did not rise. Lloyd judged that the real stumbling-block was Augustine’s claim to rule the churches of the whole island, churches whose beginnings lay far back in the past.[[cite:f28b-lloyd1-augustine]]",
        "## Bede’s Purpose",
        "That meeting explains why Bede tells the battle as he does. Lloyd writes that Bede cared about only one part of it: he wanted to show that a warning spoken by Augustine had come true, that if the British clergy would not preach to the English, they would suffer at English hands. Bede gives no date, but says that Augustine, who died in AD 604 or 605, had died long before, and so Lloyd placed the battle between AD 610 and 616.[[cite:f28b-lloyd1-augustine]]",
        "## Dunod’s Monastery",
        "The monastery whose monks died that day had not stood long. The Lives of the British Saints says that Dunawd founded it near the end of his life, after a youth spent winning fame as a ‘Pillar of Battle’, and that it was laid waste after the battle. The historian A. N. Palmer, quoted there, thought that its brothers lived not in one great building but in wattled huts or rough stone cells scattered over the flat valley of the Dee, and that even the church was probably of wattle and daub. William of Malmesbury spoke of half-ruined walls of churches and heaps of ruins at Bangor, though only from hearsay.[[cite:f28b-lbs2-dunawd]]",
        "Bangor Is-coed is still the only church dedicated to Dunawd, and a painting of the seventeenth century on its wall was once believed to show him. The village on the Dee keeps the name of the monastery whose monks stood to pray for the men of Powys on the field of Chester.[[cite:f28b-lbs2-dunawd]]",
    ],
    cy=[
        "## Y Cyfarfod yn Nerwen Awstin",
        "Adroddodd Beda hanes mynaich Bangor am reswm o’i eiddo ei hun, ac mae’n dechrau mewn cyfarfod ger Hafren. Yn 602 neu 603 OC, yn ôl pob tebyg, medd Lloyd, cyfarfu Awstin, y cenhadwr a anfonwyd o Rufain at y Saeson, â phrif glerigwyr y Brythoniaid mewn lle a ddygai am hir yr enw Derwen Awstin, Aust ger aber Hafren yn ôl pob tebyg. Gofynnodd esgobion y Brythoniaid am gyfarfod llawnach. I’r ail daeth saith esgob a llawer o wŷr dysgedig, yn anad dim, medd Beda, o fynachlog fawr Bangor dan ei habad Dunod.[[cite:f28b-lloyd1-augustine]]",
        "Gofynnodd Awstin dri pheth ganddynt: cadw’r Pasg yn ôl y cyfrif Rhufeinig, cwblhau bedydd fel y’i gwneid yn Rhufain, ac ymuno ag ef i bregethu i’r Saeson. Ni chytunai’r Brythoniaid i ddim o’r rhain, ac ni dderbynient Awstin yn archesgob. Cadwodd Beda hefyd hanes, o ffynhonnell Frythonig yn nhyb Lloyd, am feudwy y gofynnodd y Brythoniaid am ei gyngor. Pe codai Awstin i’w cyfarch, meddai’r meudwy, dylent wrando arno fel gwir was i Grist; pe arhosai ar ei eistedd, ni ddylent gael dim i’w wneud ag ef. Ni chododd Awstin. Barnai Lloyd mai’r gwir faen tramgwydd oedd honiad Awstin i reoli eglwysi’r ynys gyfan, eglwysi yr oedd eu dechreuad ymhell yn ôl yn y gorffennol.[[cite:f28b-lloyd1-augustine]]",
        "## Bwriad Beda",
        "Mae’r cyfarfod hwnnw’n egluro pam yr adrodda Beda’r frwydr fel y gwna. Dywed Lloyd mai un rhan yn unig ohoni a’i diddorai: mynnai ddangos i rybudd a lefarodd Awstin ddod yn wir, sef y dioddefai clerigwyr y Brythoniaid dan law’r Saeson oni bregethent i’r Saeson. Ni rydd Beda ddyddiad, ond dywed fod Awstin, a fu farw yn 604 neu 605 OC, wedi marw ers tro, ac felly gosododd Lloyd y frwydr rhwng 610 a 616 OC.[[cite:f28b-lloyd1-augustine]]",
        "## Mynachlog Dunod",
        "Nid hir y safodd y fynachlog y bu farw ei mynaich y diwrnod hwnnw. Dywed The Lives of the British Saints i Ddunawd ei sefydlu tua diwedd ei oes, wedi ieuenctid yn ennill bri fel ‘Post Cad’, ac iddi gael ei difrodi wedi’r frwydr. Credai’r hanesydd A. N. Palmer, a ddyfynnir yno, nad mewn un adeilad mawr y trigai’r brodyr ond mewn cytiau plethwaith neu gelloedd o gerrig garw ar wasgar dros wastadedd dyffryn Dyfrdwy, a bod hyd yn oed yr eglwys yn debyg o fod o blethwaith a chlai. Soniodd William o Malmesbury am furiau eglwysi hanner adfeiliedig a phentyrrau o adfeilion ym Mangor, er mai o glywed yn unig y gwnaeth hynny.[[cite:f28b-lbs2-dunawd]]",
        "Bangor Is-coed yw’r unig eglwys a gysegrwyd i Ddunawd o hyd, a chredid unwaith fod darlun o’r ail ganrif ar bymtheg ar ei mur yn ei ddangos. Mae’r pentref ar lan Dyfrdwy yn cadw enw’r fynachlog y safodd ei mynaich i weddïo dros wŷr Powys ar faes Caer.[[cite:f28b-lbs2-dunawd]]",
    ],
)

ADD["battle:conwy881"] = dict(
    en=[
        "## The Realm Rhodri Built",
        "The victory at the Conwy was fought to avenge a king, and Lloyd shows how great a king he had been. Rhodri Mawr added Seisyllwg, the union of Ceredigion and Ystrad Tywi, to his realm soon after AD 872, when Gwgon, the last king of Ceredigion, was drowned; Rhodri’s wife Angharad was Gwgon’s sister. At his death Rhodri held the whole of north Wales and all of the south outside Dyfed, Brycheiniog, Gwent and Glywysing.[[cite:f28b-lloyd1-rhodri]]",
        "He was never free of the Danes. In AD 856 he killed their leader Horm. In AD 877 came ‘gueith diu sul in mon’, the Sunday’s fight in Môn, and that year, the Irish chronicles say, Rhodri sought safety in Ireland. He came back the next year, only to fall to the English with his son or brother Gwriad. How he died is not known, but the words of the annal for the battle on the Conwy show, Lloyd wrote, how fiercely the loss was felt.[[cite:f28b-lloyd1-rhodri]]",
        "## Six Sons",
        "Rhodri left six sons, and his broad realm was shared between them. Only three, Anarawd, Cadell and Merfyn, are named in the records of their own time; a later manuscript gives the others as Aidan, Meurig and Morgant. Anarawd, the eldest, took Môn and the lands of Gwynedd near it. Cadell most probably received a great domain in the south, where his descendants ruled for many generations. Of Merfyn nothing is recorded but the bare fact of his death.[[cite:f28b-lloyd1-rhodri]]",
        "Asser shows the sons of Rhodri as a vigorous family who worked hard together, and the kings of the south feared them. Hyfaidd of Dyfed, Elise of Brycheiniog, Hywel of Glywysing, and Brochwel and Ffernfael of Gwent all turned to Alfred for protection, against them and against Mercia. The Conwy had shown what the house of Rhodri could do.[[cite:f28b-lloyd1-rhodri]]",
        "## From Cadell to Hywel",
        "From Cadell’s line came the greatest of all the descendants of Rhodri. Cadell’s son was Hywel, whom Wales remembers as Hywel Dda. Lloyd shows that Hywel and his brother Clydog ruled Seisyllwg, dividing it between them, and that Hywel married Elen, daughter of Llywarch ap Hyfaidd of Dyfed. After Clydog’s death Seisyllwg and Dyfed together became the kingdom of Deheubarth, which covered the whole south-west of Wales from the Dyfi to the Tawe.[[cite:f28b-lloyd1-rhodri]]",
        "So the two brothers who shared their father’s inheritance after AD 878, Anarawd who won the day at the Conwy and Cadell in the south, founded the lines that ruled Gwynedd and Deheubarth for generations to come.[[cite:f28b-lloyd1-rhodri]]",
    ],
    cy=[
        "## Y Deyrnas a Gododd Rhodri",
        "Ymladdwyd y fuddugoliaeth ar Gonwy i ddial brenin, a dengys Lloyd mor fawr fu’r brenin hwnnw. Ychwanegodd Rhodri Mawr Seisyllwg, uniad Ceredigion ac Ystrad Tywi, at ei deyrnas yn fuan wedi 872 OC, pan foddwyd Gwgon, brenin olaf Ceredigion; roedd Angharad, gwraig Rhodri, yn chwaer i Gwgon. Ar ei farw daliai Rhodri holl ogledd Cymru a’r de i gyd y tu allan i Ddyfed, Brycheiniog, Gwent a Glywysing.[[cite:f28b-lloyd1-rhodri]]",
        "Ni fu byth yn rhydd o’r Daniaid. Yn 856 OC lladdodd eu harweinydd Horm. Yn 877 OC daeth ‘gueith diu sul in mon’, Gwaith Dydd Sul ym Môn, a’r flwyddyn honno, medd croniclau Iwerddon, ceisiodd Rhodri loches yn Iwerddon. Daeth yn ôl y flwyddyn ganlynol, dim ond i syrthio i’r Saeson gyda’i fab neu ei frawd Gwriad. Ni wyddys sut y bu farw, ond dengys geiriau’r cofnod am y frwydr ar Gonwy, ysgrifennodd Lloyd, mor ffyrnig y teimlwyd y golled.[[cite:f28b-lloyd1-rhodri]]",
        "## Chwe Mab",
        "Gadawodd Rhodri chwe mab, a rhannwyd ei deyrnas eang rhyngddynt. Dim ond tri, Anarawd, Cadell a Merfyn, a enwir yng nghofnodion eu hoes eu hunain; rhydd llawysgrif ddiweddarach y lleill fel Aidan, Meurig a Morgant. Cymerodd Anarawd, yr hynaf, Fôn a thiroedd Gwynedd gerllaw. Cafodd Cadell, yn ôl pob tebyg, diriogaeth fawr yn y de, lle bu ei ddisgynyddion yn llywodraethu am genedlaethau lawer. Am Ferfyn ni chofnodir dim ond y ffaith foel iddo farw.[[cite:f28b-lloyd1-rhodri]]",
        "Dengys Asser feibion Rhodri yn deulu egnïol a weithiai’n galed gyda’i gilydd, ac roedd brenhinoedd y de yn eu hofni. Trodd Hyfaidd o Ddyfed, Elise o Frycheiniog, Hywel o Glywysing, a Brochwel a Ffernfael o Went i gyd at Alfred am nawdd, yn eu herbyn hwy ac yn erbyn Mersia. Roedd Conwy wedi dangos beth a allai tŷ Rhodri ei wneud.[[cite:f28b-lloyd1-rhodri]]",
        "## O Gadell i Hywel",
        "O linach Cadell y daeth y mwyaf o holl ddisgynyddion Rhodri. Mab Cadell oedd Hywel, a gofir gan Gymru fel Hywel Dda. Dengys Lloyd i Hywel a’i frawd Clydog lywodraethu Seisyllwg, gan ei rhannu rhyngddynt, ac i Hywel briodi Elen, merch Llywarch ap Hyfaidd o Ddyfed. Wedi marw Clydog daeth Seisyllwg a Dyfed gyda’i gilydd yn deyrnas y Deheubarth, a gwmpasai holl dde-orllewin Cymru o Ddyfi i Dawe.[[cite:f28b-lloyd1-rhodri]]",
        "Felly sefydlodd y ddau frawd a rannodd etifeddiaeth eu tad wedi 878 OC, Anarawd a enillodd y dydd ar Gonwy a Chadell yn y de, y llinachau a lywodraethodd Wynedd a’r Deheubarth am genedlaethau i ddod.[[cite:f28b-lloyd1-rhodri]]",
    ],
)

ADD["event:Llanwddyn drowned for Liverpool"] = dict(
    en=[
        "## The Parish Before the Lake",
        "Long before the valves were closed, Samuel Lewis described the parish as it was. In 1849 Llanwddyn had 593 people and stretched over 19,400 acres, of which 13,600 were common or waste. The vale where the village stood was about five miles long and from half a mile to a mile wide. In winter it was often under water, and Lewis thought that, if it were drained, it would be one of the most beautiful and fertile vales in that part of Wales. The village lay by the river Wddyn, a stream of the Efyrnwy, sheltered by mountains on both sides.[[cite:f28b-lewis-llanwddyn]]",
        "There were two slate quarries, one at Gallt Forgan near Rhiw Argor and one at Lluestwen, opened in 1830, though little slate could be sent out until better roads were made, and men had tried again and again to find lead at Cynon Isaf. Fairs for cattle and horses were held in the village on 8 May and 2 October.[[cite:f28b-lewis-llanwddyn]]",
        "## The Church of the Knights",
        "The old church that went under the lake had a long history. Lewis describes it as an ancient building dedicated to St John the Baptist, which had belonged to the Knights Hospitallers, with remarkably fine yew trees in its churchyard. The Lives of the British Saints explains the dedication: the church was first given to Gwyddyn, the saint of the place, and when the manor and the church passed to the Knights at an early date, it was given to their own patron saint, John the Baptist. When Liverpool’s new church was consecrated in 1888, the old dedication to the saint was brought back.[[cite:f28b-lewis-llanwddyn,f28b-lbs3-gwyddyn]]",
        "The parish was a place of chapels too: Lewis counted three for the Calvinistic Methodists and one for the Wesleyans, each with its Sunday school. Its people had left small gifts to the poor, from David Humphreys in 1721 to the two Ellis Davieses, elder and younger, and an unknown giver had left five pounds to be shared among the psalm-singers of the parish.[[cite:f28b-lewis-llanwddyn]]",
        "## Wddyn the Hermit",
        "Wddyn, or Gwyddyn, is remembered as a hermit of the valley. Lewis wrote that he had a cell among the rocks, where he lived apart from the world. The Lives of the British Saints describes Gwely Wddyn, his bed or grave, as a smooth mound on a hill a little south of the drowned village, across the Efyrnwy, with his cell a recess in the rock near by. Llwybr Wddyn, his path, could still be traced over the mountain to Pennant, five miles away, where he went to visit Saint Melangell, and Sarn Wddyn, his causeway over the river near the Gwely, now lies under the lake.[[cite:f28b-lewis-llanwddyn,f28b-lbs3-gwyddyn]]",
        "So the lake that Liverpool made covers more than houses and fields. Under its water lie the causeway of a saint, the churchyard of the Knights’ old church, and the quiet vale that Samuel Lewis saw in 1849.[[cite:f28b-lbs3-gwyddyn,f28b-lewis-llanwddyn]]",
    ],
    cy=[
        "## Y Plwyf Cyn y Llyn",
        "Ymhell cyn cau’r falfiau, disgrifiodd Samuel Lewis y plwyf fel yr oedd. Yn 1849 roedd 593 o bobl yn Llanwddyn, a’r plwyf yn ymestyn dros 19,400 erw, a 13,600 ohonynt yn gomin neu’n dir diffaith. Roedd y dyffryn lle safai’r pentref tua phum milltir o hyd ac o hanner milltir i filltir o led. Yn y gaeaf byddai’n aml dan ddŵr, a thybiai Lewis, o’i ddraenio, y byddai’n un o ddyffrynnoedd harddaf a mwyaf ffrwythlon y rhan honno o Gymru. Safai’r pentref ger afon Wddyn, un o nentydd Efyrnwy, yng nghysgod mynyddoedd o’r ddeutu.[[cite:f28b-lewis-llanwddyn]]",
        "Roedd dwy chwarel lechi, un yng Ngallt Forgan ger Rhiw Argor ac un yn Lluestwen, a agorwyd yn 1830, er mai ychydig o lechi y gellid eu hanfon allan nes gwneud ffyrdd gwell, a cheisiodd dynion dro ar ôl tro gael plwm yng Nghynon Isaf. Cynhelid ffeiriau gwartheg a cheffylau yn y pentref ar 8 Mai a 2 Hydref.[[cite:f28b-lewis-llanwddyn]]",
        "## Eglwys y Marchogion",
        "Roedd gan yr hen eglwys a aeth dan y llyn hanes hir. Disgrifia Lewis hi fel adeilad hynafol wedi’i gysegru i Sant Ioan Fedyddiwr, a fu’n eiddo i Farchogion yr Ysbyty, gydag ywennod hynod o hardd yn ei mynwent. Eglura The Lives of the British Saints y cysegriad: rhoddwyd yr eglwys gyntaf i Wyddyn, sant y fro, a phan aeth y faenor a’r eglwys i ddwylo’r Marchogion yn gynnar, fe’i rhoddwyd i’w nawddsant hwy, Ioan Fedyddiwr. Pan gysegrwyd eglwys newydd Lerpwl yn 1888, adferwyd yr hen gysegriad i’r sant.[[cite:f28b-lewis-llanwddyn,f28b-lbs3-gwyddyn]]",
        "Roedd y plwyf yn fro capeli hefyd: cyfrifodd Lewis dri i’r Methodistiaid Calfinaidd ac un i’r Wesleaid, pob un â’i ysgol Sul. Gadawsai ei bobl roddion bychain i’r tlodion, o David Humphreys yn 1721 i’r ddau Ellis Davies, yr hynaf a’r ieuengaf, a gadawsai rhoddwr anhysbys bum punt i’w rhannu rhwng cantorion salmau’r plwyf.[[cite:f28b-lewis-llanwddyn]]",
        "## Wddyn y Meudwy",
        "Cofir Wddyn, neu Wyddyn, fel meudwy’r cwm. Ysgrifennodd Lewis fod ganddo gell yn y creigiau, lle y trigai ar wahân i’r byd. Disgrifia The Lives of the British Saints Wely Wddyn, ei wely neu ei fedd, fel twmpath llyfn ar fryn ychydig i’r de o’r pentref a foddwyd, dros afon Efyrnwy, a’i gell yn gilfach yn y graig gerllaw. Gellid dilyn Llwybr Wddyn o hyd dros y mynydd i Bennant, bum milltir i ffwrdd, lle’r âi i ymweld â Santes Melangell, ac mae Sarn Wddyn, ei sarn dros yr afon ger y Gwely, bellach dan y llyn.[[cite:f28b-lewis-llanwddyn,f28b-lbs3-gwyddyn]]",
        "Felly mae’r llyn a wnaeth Lerpwl yn gorchuddio mwy na thai a chaeau. Dan ei ddŵr gorwedd sarn sant, mynwent hen eglwys y Marchogion, a’r dyffryn tawel a welodd Samuel Lewis yn 1849.[[cite:f28b-lbs3-gwyddyn,f28b-lewis-llanwddyn]]",
    ],
)

ADD["person:baruc"] = dict(
    en=[
        "## The Rock That Rang Like a Forge",
        "Gerald of Wales, who named Barri after Saint Baroc, noticed something more on the island. In his day the saint’s remains lay in a chapel overgrown with ivy, and had been moved into a coffin. In a rock near the entrance to the island, he wrote, there was a small hollow, and if you put your ear to it you heard a noise like smiths at work: the blowing of bellows, the strokes of hammers, the grinding of tools and the roaring of furnaces. The noises went on with the ebb and flow of the tide, and Gerald thought they might well come from the sea rushing into hollows under the rocks.[[cite:f28b-gerald-barry]]",
        "## Barry Island in 1849",
        "Samuel Lewis described the island in 1849 as a small islet in a sandy bay, joined to the land by a narrow neck that was dry at low water. It was about a mile and a half round, some three hundred acres let as a single farm, mostly wild heath and warren full of rabbits, with grazing for a few sheep and cattle. Lead ore and calamine had once been dug from its limestone. The farmer’s house was made ready each summer for visitors who came for the sea-bathing and the quiet.[[cite:f28b-lewis-barry]]",
        "On the mainland, the parish of Barry had just 104 people. Its church, dedicated to St Nicholas, was sixty feet long, with about eighty seats, and of the old castle only the gateway was left. On the western side of the island Lewis saw faint traces of two old chapels, in one of which, he wrote, the hermit Baruc was buried. At Nell’s Point, on the same island, there was a well to which people still came on Holy Thursday, which is Ascension Day, to visit it.[[cite:f28b-lewis-barry]]",
        "## From Island to Town",
        "The quiet island did not stay quiet. A note in a later edition of Gerald’s Itinerary records that the ‘fair little chapel’ which Leland saw had disappeared, and that since the building of the great dock Barry Island had been joined to the mainland and covered with houses.[[cite:f28b-gerald-barry]]",
        "Where the tide once carried the body of Cadog’s disciple ashore, a busy town grew up within a lifetime of Lewis’s farm and rabbits. Yet the town, the island and the dock all still bear the name of the young monk of Llancarfan who drowned in the Severn Sea on his master’s errand.[[cite:f28b-gerald-barry,f28b-lewis-barry]]",
    ],
    cy=[
        "## Y Graig a Ganai Fel Gefail",
        "Sylwodd Gerallt Gymro, a enwodd y Barri ar ôl Sant Baroc, ar rywbeth arall ar yr ynys. Yn ei ddydd ef gorweddai gweddillion y sant mewn capel dan eiddew, wedi’u symud i arch. Mewn craig ger mynediad yr ynys, ysgrifennodd, roedd ceudod bach, ac o roi’r glust wrtho clywid sŵn fel gofaint wrth eu gwaith: chwythu meginau, ergydion morthwylion, llifanu offer a rhuo ffwrneisi. Parhâi’r synau gyda thrai a llanw, a thybiai Gerallt y gallent ddod o’r môr yn rhuthro i geudodau dan y creigiau.[[cite:f28b-gerald-barry]]",
        "## Ynys y Barri yn 1849",
        "Disgrifiodd Samuel Lewis yr ynys yn 1849 fel ynysig mewn bae tywodlyd, wedi’i chysylltu â’r tir gan wddf cul a oedd yn sych ar drai. Roedd tua milltir a hanner o amgylch, rhyw dri chan erw ar osod fel un fferm, gan mwyaf yn rhos wyllt a chwningar yn llawn cwningod, gyda phorfa i ychydig o ddefaid a gwartheg. Cloddiwyd mwyn plwm a chalamin o’i chalchfaen gynt. Paratoid tŷ’r ffermwr bob haf i ymwelwyr a ddeuai i ymdrochi yn y môr ac am y tawelwch.[[cite:f28b-lewis-barry]]",
        "Ar y tir mawr, dim ond 104 o bobl oedd ym mhlwyf y Barri. Roedd ei eglwys, a gysegrwyd i Sant Nicolas, yn drigain troedfedd o hyd, gyda thua phedwar ugain o seddau, ac o’r hen gastell dim ond y porth oedd ar ôl. Ar ochr orllewinol yr ynys gwelodd Lewis olion gwan dau hen gapel, ac yn un ohonynt, ysgrifennodd, y claddwyd y meudwy Barrwg. Yn Nell’s Point, ar yr un ynys, roedd ffynnon y deuai pobl ati o hyd ar Ddydd Iau Dyrchafael i ymweld â hi.[[cite:f28b-lewis-barry]]",
        "## O Ynys i Dref",
        "Nid arhosodd yr ynys dawel yn dawel. Mae nodyn mewn argraffiad diweddarach o Itinerary Gerallt yn cofnodi bod y ‘capel bach teg’ a welodd Leland wedi diflannu, ac i Ynys y Barri, er codi’r doc mawr, gael ei chysylltu â’r tir mawr a’i gorchuddio â thai.[[cite:f28b-gerald-barry]]",
        "Lle bu’r llanw unwaith yn cario corff disgybl Cadog i’r lan, tyfodd tref brysur o fewn oes i fferm a chwningod Lewis. Eto mae’r dref, yr ynys a’r doc i gyd yn dal i ddwyn enw’r mynach ifanc o Lancarfan a foddodd ym Môr Hafren ar neges ei feistr.[[cite:f28b-gerald-barry,f28b-lewis-barry]]",
    ],
)

ADD["battle:brecon1093"] = dict(
    en=[
        "## Brecon Grows Where Rhys Fell",
        "Where Rhys fell, the new lords built. Lloyd writes that Bernard de Neufmarché ruled Brycheiniog until about 1125. His chief castle stood where the Honddu falls into the Usk, at the place the Welsh called Aberhonddu and the English Brecon. Before 1106 he had founded a borough there and given Battle Abbey the means to set up a cell. A monk of Battle named Roger came to stay with Bernard and was given the church of St John the Evangelist near the castle, and for his keep the site of the old Roman fort where the Ysgir meets the Usk. So the priory of Brecon began.[[cite:f28b-lloyd2-brecon]]",
        "## The Son in Exile",
        "Rhys’s son Gruffudd grew up far from his father’s kingdom. An editor’s note to Gerald’s Itinerary, quoting the old Welsh chronicle, records that he had been brought up in Ireland from a child for fear of the king, and that about 1113 there was talk all through south Wales of his return. When he was accused of wanting his father’s kingdom, he went to Gruffudd ap Cynan of Gwynedd, who received him gladly for his father’s sake.[[cite:f28b-gerald-llangors]]",
        "Gruffudd escaped every snare laid for him and died in 1137 a natural and honourable death. The chronicle calls him ‘the light, honor, and staie of South Wales’, and counts him the bravest, wisest, most merciful, generous and just of the princes of Wales. By his wife Gwenllian, daughter of Gruffudd ap Cynan, he was the father of the Lord Rhys.[[cite:f28b-gerald-llangors]]",
        "## The Birds of Llyn Syfaddan",
        "Gerald tells a story that shows what the people of Wales thought of Rhys’s son. In the reign of Henry I, Gruffudd, who then held only a quarter of the cantref of Caeo, was passing the lake of Brycheiniog in winter, when it was covered with waterfowl. With him rode Miles of Gloucester, lord of Brycheiniog, and Payn fitz John, lord of Ewyas. Miles, half in jest, reminded him of an old saying in Wales, that if the natural prince of the country came to the lake and ordered the birds to sing, they would obey him at once.[[cite:f28b-gerald-llangors]]",
        "Gruffudd told the Norman lords to try first, and they called in vain. Then he got down from his horse, knelt towards the east, and prayed: ‘If thou hast caused me to descend lineally from the natural princes of Wales, I command these birds in thy name to declare it.’ At once, Gerald writes, the birds beat the water with their wings and began to cry aloud and proclaim him. When the news reached the king, he is said to have answered that it was no great wonder, for ‘they are known to be the rightful inheritors of this land’. The kingdom that the Brut said had fallen in 1093 still had its natural prince.[[cite:f28b-gerald-llangors]]",
    ],
    cy=[
        "## Aberhonddu’n Tyfu Lle Syrthiodd Rhys",
        "Lle syrthiodd Rhys, adeiladodd yr arglwyddi newydd. Dywed Lloyd i Bernard de Neufmarché lywodraethu Brycheiniog hyd tua 1125. Safai ei brif gastell lle mae’r Honddu’n cwympo i’r Wysg, yn y lle a alwai’r Cymry’n Aberhonddu a’r Saeson yn Brecon. Cyn 1106 roedd wedi sefydlu bwrdeistref yno a rhoi’r modd i Abaty Battle sefydlu cell. Daeth mynach o Battle o’r enw Roger i aros gyda Bernard a chael eglwys Sant Ioan yr Efengylwr ger y castell, ac i’w gynnal safle’r hen gaer Rufeinig lle mae’r Ysgir yn cwrdd â’r Wysg. Felly y dechreuodd priordy Aberhonddu.[[cite:f28b-lloyd2-brecon]]",
        "## Y Mab yn Alltud",
        "Tyfodd Gruffudd, mab Rhys, ymhell o deyrnas ei dad. Dywed nodyn golygydd i Itinerary Gerallt, gan ddyfynnu’r hen frut, iddo gael ei fagu yn Iwerddon o’i blentyndod rhag ofn y brenin, a bod sôn drwy holl dde Cymru tua 1113 am ei ddychwelyd. Pan gyhuddwyd ef o chwennych teyrnas ei dad, aeth at Ruffudd ap Cynan o Wynedd, a’i derbyniodd yn llawen er mwyn ei dad.[[cite:f28b-gerald-llangors]]",
        "Dihangodd Gruffudd rhag pob magl a osodwyd iddo a bu farw yn 1137 farwolaeth naturiol ac anrhydeddus. Geilw’r brut ef yn oleuni, anrhydedd a chynhaliaeth y Deheubarth, a’i gyfrif y dewraf, y doethaf, y mwyaf trugarog, hael a chyfiawn o dywysogion Cymru. O’i wraig Gwenllian, merch Gruffudd ap Cynan, ef oedd tad yr Arglwydd Rhys.[[cite:f28b-gerald-llangors]]",
        "## Adar Llyn Syfaddan",
        "Adrodda Gerallt hanes sy’n dangos beth a feddyliai pobl Cymru am fab Rhys. Yn nheyrnasiad Harri I, roedd Gruffudd, nad oedd yn dal bryd hynny ond chwarter cantref Caeo, yn mynd heibio i lyn Brycheiniog yn y gaeaf, a hwnnw’n llawn adar dŵr. Gydag ef marchogai Milo o Gaerloyw, arglwydd Brycheiniog, a Payn fitz John, arglwydd Ewias. Atgoffodd Milo ef, hanner yn gellweirus, am hen ddywediad yng Nghymru, sef pe deuai tywysog naturiol y wlad at y llyn a gorchymyn i’r adar ganu, y byddent yn ufuddhau iddo ar unwaith.[[cite:f28b-gerald-llangors]]",
        "Dywedodd Gruffudd wrth yr arglwyddi Normanaidd am roi cynnig arni gyntaf, a galwasant yn ofer. Yna disgynnodd oddi ar ei geffyl, penlinio tua’r dwyrain a gweddïo: os oedd Duw wedi peri iddo ddisgyn o linach tywysogion naturiol Cymru, gorchmynnai i’r adar hyn, yn enw Duw, ddatgan hynny. Ar unwaith, medd Gerallt, curodd yr adar y dŵr â’u hadenydd a dechrau gweiddi’n uchel a’i gyhoeddi. Pan ddaeth y newydd at y brenin, dywedir iddo ateb nad oedd fawr o ryfeddod yn hynny, gan y gwyddys mai hwy oedd gwir etifeddion y tir. Roedd gan y deyrnas a syrthiodd yn 1093, yn ôl y Brut, ei thywysog naturiol o hyd.[[cite:f28b-gerald-llangors]]",
    ],
)

ADD["place:talacharn"] = dict(
    en=[
        "## The Town Above the Coran",
        "The town that drew Griffith Jones’s hearers and gave Josiah Tucker his birth was already very old. Samuel Lewis explained in 1849 that its Welsh name, Tàlycharn, comes from its place above the mouth of the little river Coran, where it falls into the Taf, and that the Welsh histories often call it Abercoran for the same reason.[[cite:f28b-lewis-laugharne]]",
        "The princes of Dinefwr, Lewis wrote, are supposed to have had a palace or fortress here, which the Normans replaced with a stronger castle. It is said to have been destroyed again by Llywelyn ap Gruffudd in 1256. After Bosworth, Henry VII gave the castle to Sir Rhys ap Thomas for his services in that battle. In the Civil War it was first held for the king, then taken in 1644 by the forces of Parliament, and soon afterwards made useless as a fortress.[[cite:f28b-lewis-laugharne]]",
        "## Sir Guy’s Charter",
        "The freedom of the men of Laugharne rests on the charter of Sir Guy de Brian, and Lewis set out what it gave them. His burgesses of ‘Tallacharn’ were to have the laws and customs of Carmarthen. Twice a year, at Michaelmas and at Easter, they were to choose two of their number for the portreeveship. They had free common in his forest of Coed Bach, the common pasture in the marsh, and the free common of ‘Makerells’.[[cite:f28b-lewis-laugharne]]",
        "In Lewis’s day two chief courts were still held each year, one after Michaelmas and one after Easter Monday. At them the bailiff named between eighteen and twenty-one burgesses as a jury, the jury chose the portreeve, and the portreeve sat with twelve of the jury as a court. A man became a burgess by right as the son or son-in-law of a burgess, or by serving seven years as apprentice to one.[[cite:f28b-lewis-laugharne]]",
        "## Laugharne in 1849",
        "Lewis also described the town as it stood in the years after Griffith Jones. It had 2,010 people in the parish, 1,389 of them in the township. It lay on level ground, closed in on every side but the sea by high wooded hills, and was made up chiefly of one long, wide street, crossed by a shorter one that led down to the Cors.[[cite:f28b-lewis-laugharne]]",
        "He counted it one of the cleanest and best built towns in south Wales, with a reading-room for its people. Its little port was a creek of Llanelli, sending out butter and corn. The market was held on Friday, and fairs on 6 May and 28 September.[[cite:f28b-lewis-laugharne]]",
        "So the Laugharne that Dylan Thomas found in 1938 was a town that had kept its old ways. The burgesses still met under the charter, and the Corporation that Sir Guy’s grant began has carried on without a break to the present day.[[cite:f28b-lewis-laugharne,g03-laugharne-corp]]",
    ],
    cy=[
        "## Y dref uwchben y Coran",
        "Roedd y dref a ddenai wrandawyr Griffith Jones ac a welodd eni Josiah Tucker eisoes yn hen iawn. Esboniodd Samuel Lewis yn 1849 fod ei henw Cymraeg, Tàlycharn, yn dod o’i lle uwchben aber afon fach Coran, lle mae’n llifo i’r Taf, a bod yr hanesion Cymraeg yn aml yn ei galw’n Abercoran am yr un rheswm.[[cite:f28b-lewis-laugharne]]",
        "Tybir, meddai Lewis, fod gan dywysogion Dinefwr lys neu amddiffynfa yma, a gyfnewidiodd y Normaniaid am gastell cryfach. Dywedir i Lywelyn ap Gruffudd ei ddinistrio eto yn 1256. Wedi Bosworth, rhoddodd Harri VII y castell i Syr Rhys ap Thomas am ei wasanaeth yn y frwydr honno. Yn y Rhyfel Cartref fe’i daliwyd yn gyntaf dros y brenin, yna fe’i cipiwyd yn 1644 gan luoedd y Senedd, ac yn fuan wedyn fe’i gwnaed yn ddiwerth fel amddiffynfa.[[cite:f28b-lewis-laugharne]]",
        "## Siarter Syr Guy",
        "Mae rhyddid dynion Talacharn yn gorffwys ar siarter Syr Guy de Brian, a gosododd Lewis allan yr hyn a roddai iddynt. Roedd ei fwrdeisiaid yn ‘Tallacharn’ i gael cyfreithiau ac arferion Caerfyrddin. Ddwywaith y flwyddyn, ar Ŵyl Fihangel ac ar y Pasg, roeddent i ddewis dau ohonynt ar gyfer swydd y porthfaer. Roedd ganddynt gomin rhydd yn ei fforest yng Nghoed Bach, y borfa gyffredin yn y gors, a chomin rhydd ‘Makerells’.[[cite:f28b-lewis-laugharne]]",
        "Yn nydd Lewis cynhelid dau brif lys bob blwyddyn o hyd, un wedi Gŵyl Fihangel ac un wedi Llun y Pasg. Ynddynt enwai’r beili rhwng deunaw ac un ar hugain o fwrdeisiaid yn rheithgor, dewisai’r rheithgor y porthfaer, ac eisteddai’r porthfaer gyda deuddeg o’r rheithgor yn llys. Deuai dyn yn fwrdais drwy hawl fel mab neu fab-yng-nghyfraith i fwrdais, neu drwy wasanaethu saith mlynedd yn brentis i un.[[cite:f28b-lewis-laugharne]]",
        "## Talacharn yn 1849",
        "Disgrifiodd Lewis y dref hefyd fel yr oedd yn y blynyddoedd wedi Griffith Jones. Roedd 2,010 o bobl yn y plwyf, 1,389 ohonynt yn y drefgordd. Gorweddai ar dir gwastad, wedi’i chau i mewn ar bob ochr ond y môr gan fryniau uchel coediog, a’i gwneud gan mwyaf o un stryd hir, lydan, a stryd fyrrach ar ei thraws a arweiniai i lawr at y Cors.[[cite:f28b-lewis-laugharne]]",
        "Fe’i cyfrifai’n un o drefi glanaf a gorau eu hadeiladwaith yn ne Cymru, gydag ystafell ddarllen i’w phobl. Cilfach o borthladd Llanelli oedd ei phorthladd bach, yn anfon menyn ac ŷd allan. Cynhelid y farchnad ar ddydd Gwener, a ffeiriau ar 6 Mai a 28 Medi.[[cite:f28b-lewis-laugharne]]",
        "Felly roedd y Talacharn a gafodd Dylan Thomas yn 1938 yn dref a gadwodd ei hen ffyrdd. Cyfarfyddai’r bwrdeisiaid dan y siarter o hyd, ac mae’r Gorfforaeth a ddechreuodd gyda rhodd Syr Guy wedi parhau’n ddi-dor hyd heddiw.[[cite:f28b-lewis-laugharne,g03-laugharne-corp]]",
    ],
)

ADD["event:Beuno at Clynnog Fawr"] = dict(
    en=[
        "## How Clynnog Was Given",
        "The well and the shrine were the end of a long road for Beuno, and his Life tells how he came to Clynnog at all. After the death of King Cadfan, Beuno went to Cadwallon and gave him a gold sceptre that Cynan son of Brochwel had once given to him. In return he received land at Gwredog in Arfon, and there he began to build a church.[[cite:f28b-lbs1-beuno]]",
        "Before the work was done, a woman came to him carrying a baby, and told him that the land belonged to the child’s father and so was rightly the child’s. Beuno would not build on land that was not freely given. He went to Caernarfon to ask the king for other land in its place, or for the sceptre back, and none was given. Then, beyond the river Seiont, Cadwallon’s cousin Gwyddaint came after him and, for his own soul and for Cadwallon’s, gave Beuno his township of Clynnog, free of all tribute and service.[[cite:f28b-lbs1-beuno]]",
        "## For as Long as a Stone Is in the Earth",
        "The gift was remembered long after Beuno’s day. It appears in a charter of Edward I confirming the lands of Clynnog, where the grant is said to stand ‘quamdiu fuerit lapis in terra’, for as long as a stone is in the earth. The stone with a cross cut into it, over which the gift was said to have been sealed, stood at Bryn Seiont near Caernarfon, and was later moved to Bodwyn.[[cite:f28b-lbs1-beuno]]",
        "## Under Bwlch Mawr",
        "The land Gwyddaint gave lies on the northern shore of Llŷn, under the hills of Bwlch Mawr and Gyrn Ddu, looking out over the sea to Anglesey. It was already an old, holy place: two cromlechs still stand near the village, the chief of them between the village and the sea. From Clynnog Beuno also kept smaller houses at Trefdraeth and at Aberffraw, across the water in Anglesey.[[cite:f28b-lbs1-beuno]]",
        "The shore itself had its own old memory. The Stanzas of the Graves in the Black Book of Carmarthen say that Dylan Eil Ton lies at Llanfeuno, Beuno’s church, ‘where the wave makes a noise’. Llanfeuno here is Clynnog, and a small headland there was once called Pwynt Maen Dylan.[[cite:f28b-wcd-dylan]]",
        "## Beuno’s Last Day",
        "Beuno spent the rest of his days at Clynnog. His Life says that on the seventh day after Easter he saw heaven open, and he told those around him: ‘I see the Trinity, and Peter, and Paul, and David the innocent, and Daniel, and the saints, and the prophets, and the Apostles and the Martyrs.’ He was buried at Clynnog, and for many centuries his shrine and his well were honoured by the people of Gwynedd.[[cite:f28b-lbs1-beuno]]",
        "The church that grew over his grave became one of the glories of Wales. John Leland called it ‘the fayrest Chirch yn al Cairarvonshire, as better then Bangor … almost as bigge as S. Davides’, and Thomas Pennant thought it ‘the most magnificent structure of its kind in North Wales’. So the township that Gwyddaint gave freely to God and Beuno still holds his great church at Clynnog Fawr.[[cite:f28b-lbs1-beuno]]",
    ],
    cy=[
        "## Sut y rhoddwyd Clynnog",
        "Diwedd ffordd hir i Feuno oedd y ffynnon a’r greirfa, ac mae ei Fuchedd yn adrodd sut y daeth i Glynnog o gwbl. Wedi marw’r Brenin Cadfan, aeth Beuno at Gadwallon a rhoi iddo deyrnwialen aur a roddasai Cynan fab Brochwel iddo gynt. Yn gyfnewid cafodd dir yng Ngwredog yn Arfon, a dechreuodd godi eglwys yno.[[cite:f28b-lbs1-beuno]]",
        "Cyn gorffen y gwaith, daeth gwraig ato yn cario baban, a dweud wrtho fod y tir yn eiddo i dad y plentyn ac felly’n eiddo i’r plentyn drwy hawl. Ni fynnai Beuno adeiladu ar dir na roddwyd yn rhydd. Aeth i Gaernarfon i ofyn i’r brenin am dir arall yn ei le, neu am y deyrnwialen yn ôl, ac ni roddwyd dim. Yna, dros afon Seiont, daeth Gwyddaint, cefnder Cadwallon, ar ei ôl ac, er mwyn ei enaid ei hun ac enaid Cadwallon, rhoi i Feuno ei drefgordd yng Nghlynnog, yn rhydd o bob teyrnged a gwasanaeth.[[cite:f28b-lbs1-beuno]]",
        "## Tra bo carreg yn y ddaear",
        "Cofiwyd y rhodd ymhell wedi dydd Beuno. Mae’n ymddangos mewn siarter gan Edward I yn cadarnhau tiroedd Clynnog, lle dywedir bod y rhodd i sefyll ‘quamdiu fuerit lapis in terra’, tra bo carreg yn y ddaear. Safai’r garreg â chroes wedi’i thorri arni, y dywedid i’r rhodd gael ei selio drosti, ym Mryn Seiont ger Caernarfon, a symudwyd hi wedyn i Fodwyn.[[cite:f28b-lbs1-beuno]]",
        "## Dan Fwlch Mawr",
        "Gorwedd y tir a roddodd Gwyddaint ar lan ogleddol Llŷn, dan fryniau Bwlch Mawr a Gyrn Ddu, yn edrych dros y môr at Fôn. Roedd eisoes yn hen le sanctaidd: mae dwy gromlech yn sefyll ger y pentref o hyd, y bennaf ohonynt rhwng y pentref a’r môr. O Glynnog cadwai Beuno hefyd dai llai yn Nhrefdraeth ac yn Aberffraw, dros y dŵr ym Môn.[[cite:f28b-lbs1-beuno]]",
        "Roedd gan y lan ei hun ei hen gof. Dywed Englynion y Beddau yn Llyfr Du Caerfyrddin fod Dylan Eil Ton yn gorwedd yn Llanfeuno, eglwys Beuno, lle mae’r don yn gwneud sŵn. Clynnog yw Llanfeuno yma, a gelwid penrhyn bach yno unwaith yn Bwynt Maen Dylan.[[cite:f28b-wcd-dylan]]",
        "## Diwrnod olaf Beuno",
        "Treuliodd Beuno weddill ei ddyddiau yng Nghlynnog. Dywed ei Fuchedd iddo, ar y seithfed dydd wedi’r Pasg, weld y nefoedd yn agor, a dweud wrth y rhai o’i gwmpas iddo weld y Drindod, a Phedr, a Paul, a Dewi ddiniwed, a Daniel, a’r saint, a’r proffwydi, a’r Apostolion a’r Merthyron. Claddwyd ef yng Nghlynnog, ac am ganrifoedd lawer anrhydeddwyd ei greirfa a’i ffynnon gan bobl Gwynedd.[[cite:f28b-lbs1-beuno]]",
        "Daeth yr eglwys a dyfodd dros ei fedd yn un o ogoniannau Cymru. Galwodd John Leland hi’n ‘the fayrest Chirch yn al Cairarvonshire, as better then Bangor … almost as bigge as S. Davides’, a thybiai Thomas Pennant mai hi oedd ‘the most magnificent structure of its kind in North Wales’. Felly mae’r drefgordd a roddodd Gwyddaint yn rhydd i Dduw a Beuno yn dal ei eglwys fawr yng Nghlynnog Fawr.[[cite:f28b-lbs1-beuno]]",
    ],
)
