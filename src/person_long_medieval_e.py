"""The fuller person pages of four men of the last age of the princes and the years after, from the Dictionary of Welsh
Biography research of day 16 (28 December 2026, _research/day16/): Goronwy ab Ednyfed (died 1268), steward (distain) of
Llywelyn ap Gruffudd; Morgan ap Maredudd (fl. 1294–1295), leader of the men of Glamorgan in the rising of 1294; John of
Wales, Johannes Wallensis (fl. 1260–1283), Franciscan master of Oxford and Paris and the go-between of October 1282; and
Einion Offeiriad (fl. about 1320), whose name is joined with the earliest Welsh bardic grammar. Same format as
src/person_long.py; their P(...) entries are in src/people2zn.py, their In Brief boxes in src/inbrief_dd16a.py and their
questions in src/faq_dd16a.py. Era "medieval".

Sources (new keys d16a-*): Glyn Roberts's family article "EDNYFED FYCHAN and his descendants" (the Dictionary has no
article of Goronwy's own), Thomas Jones Pierce's "MORGAN, rebel of 1294", William Hopkin Davies's "JOHANNES WALLENSIS" and
Griffith John Williams's "EINION OFFEIRIAD", each with its Cymraeg article. Beside them, chips already checked by earlier
threads and kept in other files: J. E. Lloyd's History of Wales (pt1223y-lloyd-*, pt1223o-lloyd-684, f20c-lloyd2-ednyfed,
cb25-lloyd-goronwy, dw-lloyd-1282), Brut y Tywysogion on 1268 (cb25-brut-1268), the Myvyrian and Anwyl for Bleddyn Fardd's
englynion (gg-myv, gg-anwyl; quoted word for word from src/welshtexts_v_text.py), Samuel Lewis and Cadw on Llys Euryn,
Coflein on Castell Gronw, Morris's Welsh Wars of Edward I (cp-morris-1294, g46-morris-1294, t1c-morris-south), Clark's Land
of Morgan and Cadw on Morlais and Caerphilly, the Dictionary on Morgan ap Hywel, the Morgans of Tredegar, Ifor Hael, Dafydd
ap Gwilym, Madog ap Llywelyn, Llywelyn Bren, Llywelyn ap Gruffudd, Eleanor de Montfort, Rhys ap Gruffudd (died 1356), Iolo
Goch, Sir Ifor Williams and Dafydd ab Edmwnd, Prestwich on the Welsh in Flanders, Monastic Wales and the Brut on Llan-faes,
Bradley on the Franciscans, Hurlock and Peckham's register on the terms of 1282, Coflein on Irfon Bridge, Theophilus Jones
on Aberedw and Builth, Gruffydd and Ifans's edition of Einion and Dafydd Ddu (pt1221a-cawcs-einion), the Report on Welsh
Manuscripts on the Red Book's grammar, Dosparth Edeyrn Davod Aur (1856) and the catalogue of Gramadegau'r Penceirddiaid.
Left out (the source only guesses, or house rules): the Dictionary's "may have been" and the "Rhys ap Morgan" of one
chronicle for Morgan (the page names him Morgan ap Maredudd, as the list does); the 1299 grant in Llŷn to a Morgan ap
Maredudd; a death year for Maredudd of Caerleon; John of Wales's death year ("perhaps c. 1285") and "regent, it seems, at
Paris in 1282"; the Dictionary's judgement on the depth of John's books; a death year for Einion (none in the sources);
Iolo Morganwg's claim about Einion and Hopcyn ap Tomas; the Hywel ap Goronwy of Bleddyn's other elegy (not shown to be
Goronwy's son); which single metre Einion devised (the later grammars disagree).
"""
from refs2 import LLOYD, DWB, GUIDE, NLW
from person_long_common import src

CITES, LONG = {}, {}

CITES["d16a-goro"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "EDNYFED FYCHAN, (EDNYFED ap CYNWRIG) and his descendants, noble family of Gwynedd",
    "Glyn Roberts, Dictionary of Welsh Biography, National Library of Wales, 1959 (editorial note 2020)",
    "Glyn Roberts, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959 (nodyn golygyddol 2020)",
    "The Dictionary has no article of Goronwy’s own; this family article covers him. Ednyfed ap Cynwrig (died 1246), claiming "
    "descent from Marchudd, of kindreds long settled in Rhos and Rhufoniog, was seneschal (distain) of Gwynedd about "
    "1215–1246; Llywelyn the Great rewarded him with bond vills in Anglesey, Nantconwy, Arllechwedd Uchaf and Creuddyn, and "
    "all the descendants of his grandfather Iorwerth ap Gwrgan were to hold their lands throughout Wales free of all dues and "
    "services except military service in time of war, the tenure of ‘Wyrion Eden’; even before 1282 Ednyfed’s descendants "
    "formed a ‘ministerial aristocracy’ of considerable wealth, forerunners of the Welsh squires; several of his sons were "
    "counsellors of Dafydd ap Llywelyn and Llywelyn ap Gruffydd (1240–82); ‘For some years before his death in 1268, GORONWY "
    "AB EDNYFED was seneschal to Llywelyn ap Gruffydd’; his brother Tudur, captured in September 1245 and released in May 1247 "
    "on swearing fealty, was one of Llywelyn’s leading advisers after 1256, succeeded Goronwy as seneschal and stayed "
    "faithful to the prince until his death in 1278; other sons in the following of the later princes were Hywel (bishop of "
    "St Asaph, 1240–7), Cynwrig and Rhys; from Goronwy were descended the Tudors of Penmynydd: his son Tudur Hen (died 1311) "
    "and grandson Goronwy ap Tudur (died 1331) were of the Welsh official class of which their kinsmen Sir Gruffydd Llwyd and "
    "Rhys ap Gruffydd (died 1356) were outstanding members; Tudur and Hywel ap Goronwy (both died about 1367) held "
    "Trecastell, Erddreiniog and half of Penmynydd and ‘Gavell Gron. ap Eden.’, which included the nucleus of the later "
    "Penrhyn estate; Tudur’s sons were Goronwy of Penmynydd (died 1382), Ednyfed of Trecastell, Rhys of Erddreiniog, Gwilym "
    "of Clorach and Maredudd, escheator of Anglesey before 1392, father of Owain Tudur and great-grandfather of Henry VII; "
    "the three surviving brothers and their kinsmen were prominent supporters of Owain Glyndŵr, and Rhys was executed at "
    "Chester in 1412. Editorial note 2020, after Bartrum: Ednyfed’s second wife was Gwenllian, daughter of the Lord Rhys of "
    "Deheubarth (died 1236), mother of Goronwy, Gruffydd, Gwladus and Gwenllian.",
    "Nid oes gan y Bywgraffiadur erthygl i Oronwy ei hun; mae erthygl y teulu’n sôn amdano. Roedd Ednyfed ap Cynwrig (bu farw "
    "1246), a hawliai dras o Farchudd, o lwythau a fu’n hir yn Rhos a Rhufoniog, yn ddistain Gwynedd tua 1215–1246; "
    "gwobrwyodd Llywelyn Fawr ef â threfi caeth ym Môn, Nantconwy, Arllechwedd Uchaf a Chreuddyn, a châi holl ddisgynyddion "
    "ei daid Iorwerth ap Gwrgan ddal eu tiroedd drwy Gymru’n rhydd o bob dyled a gwasanaeth ond gwasanaeth milwrol adeg "
    "rhyfel, sef daliadaeth ‘Wyrion Eden’; ‘Am rai blynyddoedd cyn ei farw (yn 1268) yr oedd Goronwy ab Ednyfed yn ddistain i "
    "Lywelyn ap Gruffydd’; dilynodd ei frawd Tudur ef yn ddistain a bu’n ffyddlon i’r tywysog hyd ei farw yn 1278; o Oronwy "
    "y disgynnai Tuduriaid Penmynydd: Tudur Hen (bu farw 1311), Goronwy ap Tudur (bu farw 1331), Tudur a Hywel ap Goronwy "
    "(bu farw’r ddau tua 1367), meibion Tudur, a Maredudd, tad Owain Tudur a hendaid Harri VII; bu’r brodyr yn bleidwyr "
    "blaenllaw i Owain Glyndŵr. Nodyn golygyddol 2020: Gwenllian ferch yr Arglwydd Rhys oedd mam Goronwy, Gruffudd, Gwladus "
    "a Gwenllian.",
    url="https://biography.wales/article/s-EDNY-FYC-1246", lang=None)
CITES["d16a-goro"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-EDNY-FYC-1246"

CITES["d16a-morg"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "MORGAN, rebel of 1294",
    "Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1953",
    "Leader of the Glamorgan insurgents in the rising of Madog ap Llywelyn in 1294–5; owing to personal grievances against "
    "the de Clares he claimed to be at war only against the lords of Glamorgan; Morgan ap Maredudd, a direct descendant of "
    "Rhydderch ap Iestyn; his father Maredudd, the last native lord of Caerleon, had been deprived twenty years earlier by "
    "Gilbert de Clare; Morgan submitted to the king in July 1295 and obtained the royal clemency; his daughter Angharad was "
    "an ancestress of the Morgan family of Tredegar; for Maredudd see Morgan ap Hywel. Sources: J. E. Morris, The Welsh Wars "
    "of Edward I (1901); Bridgeman, History of the Princes of South Wales (1876).",
    "Arweinydd gwrthryfelwyr Morgannwg yng ngwrthryfel Madog ap Llywelyn yn 1294–5; mynnai mai yn erbyn arglwyddi Morgannwg "
    "yn unig y rhyfelai, oherwydd achwyniadau personol yn erbyn teulu Clare; Morgan ap Maredudd, disgynnydd uniongyrchol o "
    "Rydderch ab Iestyn; cymerasid tiroedd ei dad, Maredudd, arglwydd Cymreig olaf Caerlleon-ar-Wysg, gan Gilbert de Clare "
    "20 mlynedd yn gynharach; ymostyngodd Morgan i’r brenin ym mis Gorffennaf 1295 a derbyniodd y pardwn brenhinol; roedd ei "
    "ferch, Angharad, yn gynfam i Forganiaid Tredegar.",
    url="https://biography.wales/article/s-MORG-GAN-1294", lang=None)
CITES["d16a-morg"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-MORG-GAN-1294"

CITES["d16a-john"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "JOHANNES WALLENSIS (GALLENSIS, WALEYS, etc.), or ‘John of Wales’, fl. c. 1260–1283, a celebrated Franciscan friar and writer",
    "William Hopkin Davies, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "William Hopkin Davies, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1953",
    "He belonged to the custody of Worcester; his early career is unknown; sometime before 1260 he became sixth regent-master "
    "of the Friars Minor at Oxford, where he had already taken his B.D.; later lecturer and Doctor of Theology at Paris; in "
    "October 1282 Archbishop Peckham of Canterbury used him as an intermediary between Edward I and Prince Llywelyn; in 1283 "
    "chosen one of five doctors at Paris to examine the doctrine of Peter John Olivi; after his death and burial in Paris he "
    "was honoured with the title ‘Arbor Vitae’, ‘Tree of Life’; his chief works: Breviloquium de sapientia sanctorum and "
    "Breviloquium de virtutibus antiquorum principum et philosophorum (the four cardinal virtues from the lives of the great "
    "men of the ancient world); Summa collationum ad omne genus hominum or Communiloquium (seven parts, instructing the "
    "preacher how to address all kinds of men); Compendiloquium de vitis illustrium philosophorum (ten parts, examples from "
    "the lives and sayings of ancient philosophers); also Summa de Paenitentia, Summa Iustitiae, Moniloquium, Legiloquium "
    "(on the Ten Commandments) and sermons; said to have begun the Manipulus Florum or Flores Doctorum, finished by Thomas of "
    "Ireland; wide reading in Latin writers, classical, patristic and medieval, including Averroes and Avicenna, Greek "
    "authors through translations; his favourite ‘modern’ John of Salisbury; emphasis on practical teaching; his works were "
    "‘deservedly popular for several centuries’ for their apt exempla, sound practical morality and spirit of tolerance. "
    "Sources: A. G. Little, The Grey Friars in Oxford (1892), 143–51, and Studies in English Franciscan History (1917), "
    "174–92; V. Scholderer, National Library of Wales Journal, iii, 76–9.",
    "Yn perthyn i dalaith (‘custody’) Worcester; cyn 1260 yr oedd yn chweched ‘regent-master’ y Brodyr Llwydion yn "
    "Rhydychen, lle cymerasai ei B.D.; wedyn yn ddarlithydd ac yn ddoethur mewn diwinyddiaeth ym Mharis; ym mis Hydref 1282 "
    "defnyddiwyd ef gan yr archesgob Peckham, Caergaint, yn gyfryngwr rhwng y brenin Edward I a Llywelyn ap Gruffydd; yn "
    "1283 yn un o bum doethur a ddewiswyd i archwilio athrawiaethau Peter John Olivi; wedi ei farw ym Mharis, lle claddwyd "
    "ef, anrhydeddwyd ef â’r teitl ‘Arbor Vitae’ (‘Pren y Bywyd’); ei brif weithiau: y ddau Breviloquium, y Communiloquium, "
    "y Compendiloquium, Summa de Paenitentia, Summa Iustitiae, Moniloquium, Legiloquium a phregethau; dywedir iddo gychwyn "
    "y Manipulus Florum a gwplawyd gan Thomas of Ireland; bu ei weithiau’n boblogaidd, a hynny trwy haeddiant, am lawer "
    "canrif, am eu hesiamplau, eu moesoldeb ymarferol a’u hysbryd goddefgar.",
    url="https://biography.wales/article/s-WALL-JOH-1260", lang=None)
CITES["d16a-john"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-WALL-JOH-1260"

CITES["d16a-einion"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "EINION OFFEIRIAD (c. 1320), the person whose name is associated with the earliest Welsh grammar or metrical grammar which we possess",
    "Griffith John Williams, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Griffith John Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1953",
    "The grammar is a work dealing with the art of metrics and giving an abbreviated version in Welsh of the Latin grammar "
    "used in the Middle Ages; he sang an awdl to Rhys ap Gruffydd ap Hywel ap Gruffydd ab Ednyfed Fychan (died 1356), which "
    "belongs to the period 1314–22; Thomas Wiliems maintains in NLW MS 3029B that he was a native of Gwynedd and that he "
    "compiled the grammar in honour and in praise (‘yr ynrrydedd a moliant’) of the same Rhys ap Gruffydd; he is not referred "
    "to in the earliest manuscripts of the grammar except as one who fashioned three metres. Sources: Y Cymmrodor, xxvi; "
    "Bulletin of the Board of Celtic Studies, ii; Saunders Lewis, Braslun o Hanes Llenyddiaeth Gymraeg (1932); G. J. Williams "
    "and E. J. Jones, Gramadegau’r Penceirddiaid (1934); G. J. Williams, Traddodiad Llenyddol Morgannwg (1948).",
    "Y gŵr y cysylltir ei enw â’r gramadeg neu’r ‘llyfr cerddwriaeth’ cynharaf sydd gennym, llyfr yn trafod celfyddyd cerdd "
    "dafod ac yn rhoi talfyriad Cymraeg o’r gramadeg Lladin a ddefnyddid yn yr Oesoedd Canol; canodd awdl i Rys ap Gruffudd ap "
    "Hywel ap Gruffudd ab Ednyfed Fychan, sy’n perthyn i’r cyfnod 1314–22; myn Syr Thomas Williams yn NLW MS 3029B mai gŵr ‘o "
    "Wynedd’ ydoedd, ac iddo lunio’r gramadeg ‘yr ynrrydedd a Moliant’ i’r un Rhys; ni chyfeirir ato yn y copïau cynharaf o’r "
    "gramadeg ond fel gŵr a luniodd dri mesur.",
    url="https://biography.wales/article/s-EINI-OFF-1353", lang=None)
CITES["d16a-einion"]["url_cy"] = "https://bywgraffiadur.cymru/article/c-EINI-OFF-1353"


# ---------------------------------------------------------------- Goronwy ab Ednyfed
_GOR = [
    ("Goronwy ab Ednyfed was steward, distain, of Gwynedd under Llywelyn ap Gruffudd, Prince of Wales, and stood at the prince’s side through the years of his rise. He was a son of Ednyfed Fychan, the great steward of Llywelyn the Great, and he died on 17 October 1268. From him came the Tudors of Penmynydd.[[cite:d16a-goro,pt1223y-lloyd-743]]",
     "Goronwy ab Ednyfed oedd distain Gwynedd dan Lywelyn ap Gruffudd, Tywysog Cymru, a safodd wrth ochr y tywysog drwy flynyddoedd ei dwf. Roedd yn fab i Ednyfed Fychan, distain mawr Llywelyn Fawr, a bu farw ar 17 Hydref 1268. Ohono ef y daeth Tuduriaid Penmynydd.[[cite:d16a-goro,pt1223y-lloyd-743]]"),
    ("|| Name | Goronwy ab Ednyfed Fychan[[cite:d16a-goro]]", "|| Enw | Goronwy ab Ednyfed Fychan[[cite:d16a-goro]]"),
    ("|| Father | Ednyfed Fychan, steward of Gwynedd[[cite:d16a-goro]]", "|| Tad | Ednyfed Fychan, distain Gwynedd[[cite:d16a-goro]]"),
    ("|| Mother | Gwenllian, daughter of the Lord Rhys[[cite:d16a-goro]]", "|| Mam | Gwenllian ferch yr Arglwydd Rhys[[cite:d16a-goro]]"),
    ("|| Office | Steward (distain) to Llywelyn ap Gruffudd[[cite:d16a-goro,pt1223y-lloyd-743]]", "|| Swydd | Distain Llywelyn ap Gruffudd[[cite:d16a-goro,pt1223y-lloyd-743]]"),
    ("|| Died | 17 October 1268[[cite:pt1223y-lloyd-743,cb25-brut-1268]]", "|| Bu farw | 17 Hydref 1268[[cite:pt1223y-lloyd-743,cb25-brut-1268]]"),
    ("|| His line | The Tudors of Penmynydd[[cite:d16a-goro]]", "|| Ei linach | Tuduriaid Penmynydd[[cite:d16a-goro]]"),
    ("## The Son of Ednyfed Fychan", "## Mab Ednyfed Fychan"),
    ("Goronwy’s father, Ednyfed ap Cynwrig, called Ednyfed Fychan, came of kindreds long settled in Rhos and Rhufoniog and claimed descent from Marchudd. He was seneschal, distain, of Gwynedd from about 1215 until his death in 1246, and Llywelyn the Great rewarded his political and military services with bond townships in Anglesey, Nantconwy, Arllechwedd Uchaf and Creuddyn.[[cite:d16a-goro]]",
     "Deuai tad Goronwy, Ednyfed ap Cynwrig, a elwid Ednyfed Fychan, o lwythau a fu’n hir yn byw yn Rhos a Rhufoniog, a hawliai dras o Farchudd. Bu’n ddistain Gwynedd o tua 1215 hyd ei farw yn 1246, a gwobrwyodd Llywelyn Fawr ei wasanaeth gwleidyddol a milwrol â threfi caeth ym Môn, Nantconwy, Arllechwedd Uchaf a Chreuddyn.[[cite:d16a-goro]]"),
    ("A greater gift went with the land. All the descendants of Ednyfed’s grandfather, Iorwerth ap Gwrgan, were to hold their lands anywhere in Wales free of every due and service except military service in time of war, the tenure later known as that of Wyrion Eden.[[cite:d16a-goro]]",
     "Aeth rhodd fwy gyda’r tir. Câi holl ddisgynyddion taid Ednyfed, Iorwerth ap Gwrgan, ddal eu tiroedd ym mhob rhan o Gymru’n rhydd o bob dyled a gwasanaeth ond gwasanaeth milwrol adeg rhyfel, y ddaliadaeth a elwid wedyn yn ddaliadaeth Wyrion Eden.[[cite:d16a-goro]]"),
    ("Ednyfed married twice. The Dictionary of Welsh Biography, in its editorial note of 2020, follows P. C. Bartrum’s Welsh Genealogies in giving Goronwy’s mother as the second wife, Gwenllian, daughter of the Lord Rhys of Deheubarth, who died in 1236. Her other children were Gruffudd, Gwladus and Gwenllian.[[cite:d16a-goro]] So Goronwy was a grandson of the Lord Rhys, and in him the steward’s house of Gwynedd met the royal house of the south.",
     "Priododd Ednyfed ddwywaith. Mae’r Bywgraffiadur, yn ei nodyn golygyddol yn 2020, yn dilyn Welsh Genealogies P. C. Bartrum wrth roi’r ail wraig, Gwenllian, merch yr Arglwydd Rhys o Ddeheubarth, a fu farw yn 1236, yn fam i Oronwy. Ei phlant eraill oedd Gruffudd, Gwladus a Gwenllian.[[cite:d16a-goro]] Felly roedd Goronwy’n ŵyr i’r Arglwydd Rhys, ac ynddo ef cyfarfu tŷ distain Gwynedd â thŷ brenhinol y de."),
    ("-> person-ednyfed-fychan.html | Ednyfed Fychan, his father", "-> person-ednyfed-fychan.html | Ednyfed Fychan, ei dad"),
    ("-> person-gwenllian-ferch-rhys.html | Gwenllian ferch Rhys, his mother", "-> person-gwenllian-ferch-rhys.html | Gwenllian ferch Rhys, ei fam"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys, his grandfather", "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, ei daid"),
    ("## A Young Witness in 1222", "## Tyst Ifanc yn 1222"),
    ("Goronwy served the house of Aberffraw for close on half a century. In 1222 Llywelyn ab Iorwerth’s daughter Helen married John the Scot, nephew and heir of the earl of Chester, and among the witnesses of the marriage settlement J. E. Lloyd names ‘Ednyfed Fychan, his son Goronwy’.[[cite:pt1223y-lloyd-657]]",
     "Gwasanaethodd Goronwy dŷ Aberffraw am bron hanner canrif. Yn 1222 priododd Helen ferch Llywelyn ab Iorwerth â John the Scot, nai ac etifedd iarll Caer, ac ymhlith tystion y cytundeb priodas mae J. E. Lloyd yn enwi Ednyfed Fychan a’i fab Goronwy.[[cite:pt1223y-lloyd-657]]"),
    ("Lloyd tells that Ednyfed held estates at Rhos Fyneich near Colwyn Bay, at Llansadwrn and at Llanrhystud, and also in Anglesey, ‘where his descendants were mighty folk for many generations’.[[cite:pt1223o-lloyd-684]] At the foot of Bryn Euryn, above Rhos-on-Sea, Samuel Lewis saw the ruins of the house Ednyfed built as a home for himself and his descendants, and the east window of Llandrillo church below showed the head of Marchudd with the arms of Ednyfed above it.[[cite:bre-lewis-llandrillo]] Cadw records that the later manor house of Llys Euryn took the place of Ednyfed’s thirteenth-century palace.[[cite:bre-cadw-llys]]",
     "Adrodda Lloyd fod gan Ednyfed diroedd yn Rhos Fyneich ger Bae Colwyn, yn Llansadwrn ac yn Llanrhystud, a hefyd ym Môn, lle bu ei ddisgynyddion yn wŷr nerthol am genedlaethau lawer.[[cite:pt1223o-lloyd-684]] Wrth droed Bryn Euryn, uwchben Llandrillo-yn-Rhos, gwelodd Samuel Lewis adfeilion y tŷ a gododd Ednyfed yn gartref iddo’i hun a’i ddisgynyddion, ac yn ffenestr ddwyreiniol eglwys Llandrillo islaw roedd pen Marchudd ac arfau Ednyfed uwch ei ben.[[cite:bre-lewis-llandrillo]] Mae Cadw yn cofnodi i faenordy diweddarach Llys Euryn gymryd lle palas Ednyfed o’r drydedd ganrif ar ddeg.[[cite:bre-cadw-llys]]"),
    ("-> place-bryn-euryn.html | Bryn Euryn and Llys Euryn", "-> place-bryn-euryn.html | Bryn Euryn a Llys Euryn"),
    ("## Steward of Gwynedd", "## Distain Gwynedd"),
    ("Several of Ednyfed’s sons stood among the counsellors of Dafydd ap Llywelyn and of Llywelyn ap Gruffudd, and for some years before his death in 1268 Goronwy was seneschal to Llywelyn ap Gruffudd.[[cite:d16a-goro]]",
     "Roedd nifer o feibion Ednyfed ymhlith cynghorwyr Dafydd ap Llywelyn a Llywelyn ap Gruffudd, ac am rai blynyddoedd cyn ei farw yn 1268 Goronwy oedd distain Llywelyn ap Gruffudd.[[cite:d16a-goro]]"),
    ("Lloyd names two sons of Ednyfed who were much engaged in the prince’s affairs, and Goronwy was the elder. He followed his father as seneschal or distain of Gwynedd, and in Lloyd’s words he ‘was constantly with the prince’.[[cite:pt1223y-lloyd-743,cb25-lloyd-goronwy]] He was a soldier too: Lloyd tells that he led a Welsh host to Abergavenny with the princes of the south.[[cite:f20c-lloyd2-ednyfed]]",
     "Enwa Lloyd ddau fab i Ednyfed a fu’n brysur iawn yn achosion y tywysog, a Goronwy oedd yr hynaf. Dilynodd ei dad yn ddistain Gwynedd, ac yng ngeiriau Lloyd roedd yn gyson gyda’r tywysog.[[cite:pt1223y-lloyd-743,cb25-lloyd-goronwy]] Roedd yn filwr hefyd: adrodda Lloyd iddo arwain llu Cymreig at y Fenni gyda thywysogion y de.[[cite:f20c-lloyd2-ednyfed]]"),
    ("The office was more than a title. Lloyd writes that it made its holders ‘guardians of the dignity of the court in the absence of their lord’, so that when the prince was away at war or at a treaty, the steward stood in his place at the head of his household.[[cite:pt1223y-lloyd-743]]",
     "Roedd y swydd yn fwy na theitl. Ysgrifenna Lloyd ei bod yn gwneud ei deiliaid yn warcheidwaid urddas y llys yn absenoldeb eu harglwydd, fel y safai’r distain yn lle’r tywysog ar ben ei lys pan fyddai ef i ffwrdd mewn rhyfel neu wrth gytundeb.[[cite:pt1223y-lloyd-743]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales", "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## The Great Agreements", "## Y Cytundebau Mawr"),
    ("Goronwy’s name stands as witness to the great agreements of Llywelyn’s rise: the agreement with the Scots, the compact with Gruffudd ap Gwenwynwyn, the Treaty of Pipton and the Peace of Montgomery.[[cite:pt1223y-lloyd-743]]",
     "Saif enw Goronwy’n dyst i gytundebau mawr twf Llywelyn: y cytundeb â’r Albanwyr, y cyfamod â Gruffudd ap Gwenwynwyn, Cytundeb Pipton a Heddwch Trefaldwyn.[[cite:pt1223y-lloyd-743]]"),
    ("At Pipton, near Glasbury on the Wye, on 19 June 1265, the prince lay encamped with a great company of his vassals, and Simon de Montfort promised him, in the king’s name, recognition of the title of prince of Wales and the return of every land ever taken from Llywelyn ab Iorwerth or his son Dafydd.[[cite:pt1223y-lloyd-736]]",
     "Yn Pipton, ger y Clas-ar-Wy, ar 19 Mehefin 1265, roedd y tywysog yn gwersylla gyda llu mawr o’i ddeiliaid, ac addawodd Simon de Montfort iddo, yn enw’r brenin, gydnabod teitl tywysog Cymru ac adfer pob tir a gymerwyd erioed oddi ar Lywelyn ab Iorwerth neu ei fab Dafydd.[[cite:pt1223y-lloyd-736]]"),
    ("Two years later the long war was closed by a formal peace. Henry III and the papal legate agreed the terms at Shrewsbury on 25 September 1267, and on the 29th Llywelyn did homage at Rhyd Chwima, the ford of Montgomery. Lloyd calls the treaty ‘a remarkable triumph for Llywelyn’: the crown acknowledged his right to bear the title of prince of Wales, for him and his heirs, and gave up to him the four cantrefs of the Perfeddwlad.[[cite:pt1223y-lloyd-739]]",
     "Ddwy flynedd yn ddiweddarach daeth heddwch ffurfiol â’r rhyfel hir i ben. Cytunodd Harri III a’r llysgennad pabaidd ar y telerau yn Amwythig ar 25 Medi 1267, ac ar y 29ain gwnaeth Llywelyn wrogaeth yn Rhyd Chwima, rhyd Trefaldwyn. Geilw Lloyd y cytundeb yn fuddugoliaeth hynod i Lywelyn: cydnabu’r goron ei hawl i ddwyn teitl tywysog Cymru, iddo ef a’i etifeddion, ac ildiodd iddo bedwar cantref y Berfeddwlad.[[cite:pt1223y-lloyd-739]]"),
    ("In Lloyd’s judgement the peace fell little short of the Treaty of Pipton in what it granted. The steward of Gwynedd had set his name to both.[[cite:pt1223y-lloyd-739,pt1223y-lloyd-743]]",
     "Ym marn Lloyd nid oedd yr heddwch ymhell ar ôl Cytundeb Pipton o ran yr hyn a roddai. Roedd distain Gwynedd wedi rhoi ei enw wrth y ddau.[[cite:pt1223y-lloyd-739,pt1223y-lloyd-743]]"),
    ("-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267", "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267"),
    ("## Mourned as the Buttress of Gwynedd", "## Galaru am Ateg Gwynedd"),
    ("Goronwy lived only a year after the Peace of Montgomery. He died on 17 October 1268, and Brut y Tywysogion, the Chronicle of the Princes, records the day as the eve of the feast of St Luke the Evangelist.[[cite:pt1223y-lloyd-743,cb25-brut-1268]]",
     "Blwyddyn yn unig y bu Goronwy fyw ar ôl Heddwch Trefaldwyn. Bu farw ar 17 Hydref 1268, ac mae Brut y Tywysogion yn cofnodi’r dydd fel noswyl Sant Luc yr Efengylydd.[[cite:pt1223y-lloyd-743,cb25-brut-1268]]"),
    ("The chronicle gives him a full epitaph. Goronwy, son of Ednyfed, steward of the prince’s household, was in its words ‘a man illustrious in arms, and generous in gifts, wise in council, and upright in deed’.[[cite:cb25-brut-1268]]",
     "Mae’r cronicl yn rhoi beddargraff llawn iddo. Roedd Goronwy ab Ednyfed, distain llys y tywysog, yn ei eiriau ef yn ŵr enwog mewn arfau, hael ei roddion, doeth ei gyngor a chyfiawn ei weithred.[[cite:cb25-brut-1268]]"),
    ("The poets mourned him too. Bleddyn Fardd and Y Prydydd Bychan, the Little Poet, lamented him as ‘the buttress of Gwynedd’, the loss of whom made all men sad, and Lloyd gives their grief in one line: ‘Hard it is to learn to be without him’.[[cite:pt1223y-lloyd-743]]",
     "Galarodd y beirdd amdano hefyd. Canodd Bleddyn Fardd a’r Prydydd Bychan amdano fel ateg Gwynedd, a’i golli’n tristáu pawb, ac mae Lloyd yn rhoi eu galar mewn un llinell Saesneg: ‘Hard it is to learn to be without him’.[[cite:pt1223y-lloyd-743]]"),
    ("Bleddyn’s englynion begin ‘Kolli goronwy gwr diemyth vu’, the loss of Goronwy, a man without fault. He was a generous lion of a noble line, ‘Llew hael or llin wehelyth’, and terrible in the onset of battle, ‘Traws haeluab ednyued’, the strong, generous son of Ednyfed. The last englyn ends: ‘Keissyaw bot hebdaw nyt hawd’, it is not easy to try to be without him.[[cite:gg-myv,gg-anwyl]]",
     "Mae englynion Bleddyn yn dechrau ‘Kolli goronwy gwr diemyth vu’. Roedd yn ‘Llew hael or llin wehelyth’, yn aruthr ym mrwydr, ‘Traws haeluab ednyued’. Mae’r englyn olaf yn gorffen: ‘Keissyaw bot hebdaw nyt hawd’.[[cite:gg-myv,gg-anwyl]]"),
    ("The Dictionary of Welsh Biography counts this elegy the earliest of Bleddyn’s poems that can be dated.[[cite:d15a-bled]]",
     "Mae’r Bywgraffiadur yn cyfrif y farwnad hon y gynharaf o gerddi Bleddyn y gellir ei dyddio.[[cite:d15a-bled]]"),
    ("-> text-bleddyn-goronwy-ab-ednyfed.html | Bleddyn Fardd’s elegy for Goronwy ab Ednyfed, in full", "-> text-bleddyn-goronwy-ab-ednyfed.html | Marwnad Goronwy ab Ednyfed gan Bleddyn Fardd, yn llawn"),
    ("-> person-bleddyn-fardd.html | Bleddyn Fardd", "-> person-bleddyn-fardd.html | Bleddyn Fardd"),
    ("## Tudur and the Brothers", "## Tudur a’r Brodyr"),
    ("Goronwy’s brother Tudur followed him as steward. Tudur had been taken prisoner in Henry III’s campaign against Dafydd ap Llywelyn in September 1245 and was released in May 1247 on swearing fealty to the king, but after 1256 he was one of Llywelyn ap Gruffudd’s leading advisers, and he stayed faithful to the prince until his death in 1278.[[cite:d16a-goro]] Lloyd calls him the prince’s chief adviser in the stormy year 1277.[[cite:pt1223y-lloyd-743]]",
     "Dilynodd Tudur, brawd Goronwy, ef yn ddistain. Daliwyd Tudur yn ymgyrch Harri III yn erbyn Dafydd ap Llywelyn ym mis Medi 1245 a’i ryddhau ym mis Mai 1247 wedi iddo dyngu llw i’r brenin, ond wedi 1256 bu’n un o brif gynghorwyr Llywelyn ap Gruffudd, a bu’n ffyddlon i’r tywysog hyd ei farw yn 1278.[[cite:d16a-goro]] Geilw Lloyd ef yn brif gynghorwr y tywysog ym mlwyddyn dymhestlog 1277.[[cite:pt1223y-lloyd-743]]"),
    ("Other sons of Ednyfed followed the later princes of Gwynedd too: Hywel, bishop of St Asaph from 1240 to 1247, Cynwrig and Rhys.[[cite:d16a-goro]] Few families gave the princes such long and faithful service.",
     "Dilynodd meibion eraill i Ednyfed dywysogion diweddarach Gwynedd hefyd: Hywel, esgob Llanelwy o 1240 hyd 1247, Cynwrig a Rhys.[[cite:d16a-goro]] Prin oedd y teuluoedd a roddodd wasanaeth mor hir a ffyddlon i’r tywysogion."),
    ("## Castell Gronw", "## Castell Gronw"),
    ("A castle mound on the south bank of the Dee, where the river leaves Llyn Tegid, across the water from Bala, is called Castell Gronw, and Coflein’s record links its name with Goronwy ab Ednyfed Fychan, steward to Llywelyn ap Gruffudd.[[cite:cb25-gh-gronw,cb25-cadw-gronw]]",
     "Gelwir twmpath castell ar lan ddeheuol afon Dyfrdwy, lle mae’r afon yn gadael Llyn Tegid, yr ochr draw i’r dŵr o’r Bala, yn Gastell Gronw, ac mae cofnod Coflein yn cysylltu ei enw â Goronwy ab Ednyfed Fychan, distain Llywelyn ap Gruffudd.[[cite:cb25-gh-gronw,cb25-cadw-gronw]]"),
    ("-> place-castell-gronw.html | Castell Gronw, by Bala", "-> place-castell-gronw.html | Castell Gronw, ger y Bala"),
    ("## The Line of the Tudors", "## Llinach y Tuduriaid"),
    ("From Goronwy ab Ednyfed came the Tudors of Penmynydd in Anglesey. His son Tudur Hen died in 1311 and his grandson Goronwy ap Tudur in 1331, men of the Welsh official class of their day, the class in which their kinsmen Sir Gruffudd Llwyd and Rhys ap Gruffudd stood out.[[cite:d16a-goro]]",
     "O Oronwy ab Ednyfed y daeth Tuduriaid Penmynydd ym Môn. Bu farw ei fab Tudur Hen yn 1311 a’i ŵyr Goronwy ap Tudur yn 1331, gwŷr o ddosbarth swyddogion Cymreig eu dydd, y dosbarth yr oedd eu ceraint Syr Gruffudd Llwyd a Rhys ap Gruffudd yn amlwg ynddo.[[cite:d16a-goro]]"),
    ("In the next generation the brothers Tudur and Hywel ap Goronwy, who both died about 1367, held Trecastell, Erddreiniog and half of Penmynydd in Anglesey, and the holding called in the records ‘Gavell Gron. ap Eden.’, the gafael of Goronwy ab Ednyfed, which held the nucleus of the later Penrhyn estate.[[cite:d16a-goro]]",
     "Yn y genhedlaeth nesaf daliai’r brodyr Tudur a Hywel ap Goronwy, a fu farw ill dau tua 1367, Drecastell, Erddreiniog a hanner Penmynydd ym Môn, a’r daliad a elwir yn y cofnodion yn ‘Gavell Gron. ap Eden.’, gafael Goronwy ab Ednyfed, a gynhwysai gnewyllyn ystad y Penrhyn wedi hynny.[[cite:d16a-goro]]"),
    ("Tudur’s sons were Goronwy of Penmynydd, Ednyfed of Trecastell, Rhys of Erddreiniog, Gwilym of Clorach and Maredudd. Maredudd was escheator of Anglesey before 1392, and he was the father of Owain Tudur and the great-grandfather of Henry VII. The brothers and their near kinsmen were prominent supporters of Owain Glyndŵr, and Rhys was put to death at Chester in 1412.[[cite:d16a-goro]]",
     "Meibion Tudur oedd Goronwy o Benmynydd, Ednyfed o Drecastell, Rhys o Erddreiniog, Gwilym o Glorach a Maredudd. Bu Maredudd yn ysiedwr Môn cyn 1392, ac ef oedd tad Owain Tudur a hendaid Harri VII. Bu’r brodyr a’u perthnasau agos yn bleidwyr blaenllaw i Owain Glyndŵr, a dienyddiwyd Rhys yng Nghaer yn 1412.[[cite:d16a-goro]]"),
    ("Lloyd wrote of Ednyfed Fychan that ‘from him sprang, by direct male descent, the puissant House of Tudor’, and that line ran through Goronwy.[[cite:pt1223o-lloyd-684,d16a-goro]]",
     "Ysgrifennodd Lloyd am Ednyfed Fychan mai ohono ef, mewn llinach wrywaidd uniongyrchol, y tarddodd Tŷ nerthol y Tuduriaid, ac fe redai’r llinach honno drwy Oronwy.[[cite:pt1223o-lloyd-684,d16a-goro]]"),
    ("-> place-penmynydd.html | Penmynydd, home of the Tudors", "-> place-penmynydd.html | Penmynydd, cartref y Tuduriaid"),
    ("-> person-owain-tudur.html | Owain Tudur", "-> person-owain-tudur.html | Owain Tudur"),
    ("-> person-harri-tudur.html | Henry VII, Harri Tudur", "-> person-harri-tudur.html | Harri Tudur, Harri VII"),
    ("## Steward of the Last Prince", "## Distain y Tywysog Olaf"),
    ("Goronwy ab Ednyfed stood beside Llywelyn ap Gruffudd from the pact with the Scots to the Peace of Montgomery, when the prince was confirmed in the title of prince of Wales for himself and his heirs. The chronicle called him illustrious in arms, generous, wise and upright; the poets called him the buttress of Gwynedd. Through his son Tudur Hen his line ran on to Penmynydd, to Owain Tudur and in the end to the crown of England.[[cite:pt1223y-lloyd-743,cb25-brut-1268,d16a-goro]]",
     "Safodd Goronwy ab Ednyfed wrth ochr Llywelyn ap Gruffudd o’r cytundeb â’r Albanwyr hyd Heddwch Trefaldwyn, pan gadarnhawyd y tywysog yn nheitl tywysog Cymru iddo ef a’i etifeddion. Galwodd y cronicl ef yn enwog mewn arfau, yn hael, yn ddoeth ac yn gyfiawn; galwodd y beirdd ef yn ateg Gwynedd. Drwy ei fab Tudur Hen rhedodd ei linach ymlaen i Benmynydd, at Owain Tudur ac yn y diwedd at goron Lloegr.[[cite:pt1223y-lloyd-743,cb25-brut-1268,d16a-goro]]"),
]

LONG["goronwy-ab-ednyfed"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _GOR], cy=[b for a, b in _GOR],
)


# ---------------------------------------------------------------- Morgan ap Maredudd
_MOR = [
    ("Morgan ap Maredudd led the men of Glamorgan in the great Welsh rising of 1294 and 1295. The Dictionary of Welsh Biography gives him as the leader of the Glamorgan rising, a descendant of the old Welsh lords of Caerleon whose father had lost his lands to the de Clares. He made his war on the earl of Gloucester, drove the earl out of his lands and took Morlais Castle, and in 1295 he won the king’s pardon. His daughter Angharad was the mother of Ifor Hael.[[cite:d16a-morg,cp-morris-1294,cf-gwyn-dwb-ifor]]",
     "Morgan ap Maredudd a arweiniodd wŷr Morgannwg yng ngwrthryfel mawr y Cymry yn 1294 a 1295. Mae’r Bywgraffiadur yn ei roi’n arweinydd gwrthryfel Morgannwg, disgynnydd i hen arglwyddi Cymreig Caerllion y collodd ei dad ei diroedd i’r Clariaid. Rhyfelodd yn erbyn iarll Caerloyw, gyrrodd yr iarll o’i diroedd a chipio Castell Morlais, ac yn 1295 enillodd bardwn y brenin. Ei ferch Angharad oedd mam Ifor Hael.[[cite:d16a-morg,cp-morris-1294,cf-gwyn-dwb-ifor]]"),
    ("|| Name | Morgan ap Maredudd[[cite:d16a-morg]]", "|| Enw | Morgan ap Maredudd[[cite:d16a-morg]]"),
    ("|| Father | Maredudd, the last Welsh lord of Caerleon[[cite:d16a-morg]]", "|| Tad | Maredudd, arglwydd Cymreig olaf Caerllion[[cite:d16a-morg]]"),
    ("|| Line | Rhydderch ap Iestyn and the Welsh lords of Caerleon[[cite:d16a-morg,cf-gwyn-dwb-morgan]]", "|| Llinach | Rhydderch ab Iestyn ac arglwyddi Cymreig Caerllion[[cite:d16a-morg,cf-gwyn-dwb-morgan]]"),
    ("|| Rising | 1294 to 1295, at the head of the men of Glamorgan[[cite:d16a-morg,cp-morris-1294]]", "|| Gwrthryfel | 1294 hyd 1295, ar ben gwŷr Morgannwg[[cite:d16a-morg,cp-morris-1294]]"),
    ("|| Took | Morlais Castle[[cite:cp-morris-1294,cb14-cadw-morlais]]", "|| Cipiodd | Gastell Morlais[[cite:cp-morris-1294,cb14-cadw-morlais]]"),
    ("|| Peace | July 1295, with the king’s pardon[[cite:d16a-morg]]", "|| Heddwch | Gorffennaf 1295, gyda phardwn y brenin[[cite:d16a-morg]]"),
    ("|| Daughter | Angharad, mother of Ifor Hael[[cite:d16a-morg,cf-gwyn-dwb-ifor]]", "|| Merch | Angharad, mam Ifor Hael[[cite:d16a-morg,cf-gwyn-dwb-ifor]]"),
    ("## The Welsh Lords of Caerleon", "## Arglwyddi Cymreig Caerllion"),
    ("Morgan was a direct descendant of Rhydderch ap Iestyn.[[cite:d16a-morg]] Rhydderch’s grandson Caradog ap Gruffudd held Gwynllŵg and Upper Gwent, and from Caradog the line went on as the Welsh lords of Gwynllŵg and Caerleon.[[cite:cf-gwyn-lloyd-v2,cf-gwyn-dwb-morgan]]",
     "Roedd Morgan yn ddisgynnydd uniongyrchol i Rydderch ab Iestyn.[[cite:d16a-morg]] Daliai Caradog ap Gruffudd, ŵyr Rhydderch, Wynllŵg a Gwent Uwch Coed, ac o Garadog aeth y llinach ymlaen yn arglwyddi Cymreig Gwynllŵg a Chaerllion.[[cite:cf-gwyn-lloyd-v2,cf-gwyn-dwb-morgan]]"),
    ("In 1154 Henry II recognised Caradog’s grandson Morgan ab Owain as lord of Caerleon. His brother Iorwerth ab Owain lost Caerleon in 1171, seized it again with his son Hywel in the rising of 1173, and through their friendship with the Lord Rhys had it given back to them.[[cite:cf-gwyn-dwb-morgan]]",
     "Yn 1154 cydnabu Harri II Forgan ab Owain, ŵyr Caradog, yn arglwydd Caerllion. Collodd ei frawd Iorwerth ab Owain Gaerllion yn 1171, ei gipio eto gyda’i fab Hywel yng ngwrthryfel 1173, a thrwy eu cyfeillgarwch â’r Arglwydd Rhys cawsant ef yn ôl.[[cite:cf-gwyn-dwb-morgan]]"),
    ("Hywel’s son Morgan ap Hywel lost Caerleon castle to William Marshal in 1217, but he kept his hold on Machen castle in the hills, and he died a little before 15 March 1248. He was followed by his grandson Maredudd, the son of his daughter Gwerful.[[cite:cf-gwyn-dwb-morgan]] The Dictionary of Welsh Biography calls Morgan’s father Maredudd the last native lord of Caerleon, and tells that Gilbert de Clare had put him out of his lands twenty years before the rising.[[cite:d16a-morg]]",
     "Collodd Morgan ap Hywel, mab Hywel, gastell Caerllion i William Marshal yn 1217, ond cadwodd ei afael ar gastell Machen yn y bryniau, a bu farw ychydig cyn 15 Mawrth 1248. Fe’i dilynwyd gan ei ŵyr Maredudd, mab ei ferch Gwerful.[[cite:cf-gwyn-dwb-morgan]] Geilw’r Bywgraffiadur Maredudd, tad Morgan, yn arglwydd Cymreig olaf Caerllion, a dywed i Gilbert de Clare gymryd ei diroedd oddi arno ugain mlynedd cyn y gwrthryfel.[[cite:d16a-morg]]"),
    ("-> place-cantref-gwynllwg.html | Gwynllŵg, the cantref of the lords of Caerleon", "-> place-cantref-gwynllwg.html | Gwynllŵg, cantref arglwyddi Caerllion"),
    ("-> place-castell-machen.html | Castell Machen (Castell Meredydd)", "-> place-castell-machen.html | Castell Machen (Castell Meredydd)"),
    ("-> place-caerleon.html | Caerleon", "-> place-caerleon.html | Caerllion"),
    ("## The Red Earl", "## Yr Iarll Coch"),
    ("Gilbert de Clare, earl of Gloucester and lord of Glamorgan, built Caerphilly Castle between 1268 and 1271 in answer to the advance of Llywelyn ap Gruffudd, who was then only a few miles away.[[cite:cp-cadw-lb]] He had taken Senghennydd from its Welsh lords, and to hold it he raised a chain of strongholds: the great fortress of Caerphilly, Castell Coch at the gorge of the Taff, a round tower at Whitchurch and, a few years later, Morlais.[[cite:cb14-clark-lom]]",
     "Cododd Gilbert de Clare, iarll Caerloyw ac arglwydd Morgannwg, Gastell Caerffili rhwng 1268 a 1271 mewn ateb i dwf Llywelyn ap Gruffudd, a oedd ychydig filltiroedd yn unig i ffwrdd ar y pryd.[[cite:cp-cadw-lb]] Roedd wedi cymryd Senghennydd oddi ar ei harglwyddi Cymreig, ac i’w dal cododd gadwyn o gadarnleoedd: caer fawr Caerffili, Castell Coch wrth geunant Taf, tŵr crwn yn yr Eglwys Newydd ac, ychydig flynyddoedd wedyn, Forlais.[[cite:cb14-clark-lom]]"),
    ("Morlais was begun in 1288 on a high limestone ridge north of Merthyr Tydfil, on land the earl had newly taken into his own hands, and Humphrey de Bohun, earl of Hereford and lord of Brecon, saw it as a provocation.[[cite:cb14-cadw-morlais]] The two earls went to war over it, and on 17 January 1292 both were sent to prison and their Welsh lordships declared forfeit for life, which they bought back with heavy fines.[[cite:cb14-clark-morlais,cb14-cadw-morlais]]",
     "Dechreuwyd Morlais yn 1288 ar grib galchfaen uchel i’r gogledd o Ferthyr Tudful, ar dir yr oedd yr iarll newydd ei gymryd i’w law ei hun, a gwelai Humphrey de Bohun, iarll Henffordd ac arglwydd Brycheiniog, hynny’n bryfocio.[[cite:cb14-cadw-morlais]] Aeth y ddau iarll i ryfel o’i herwydd, ac ar 17 Ionawr 1292 anfonwyd y ddau i garchar a chyhoeddi eu harglwyddiaethau Cymreig yn fforffed am oes, a phrynasant hwy’n ôl â dirwyon trwm.[[cite:cb14-clark-morlais,cb14-cadw-morlais]]"),
    ("Morgan had his own quarrel with the de Clares. His father had lost his lands to Earl Gilbert, and when the time came, it was against the lords of Glamorgan alone, Morgan declared, that he made war.[[cite:d16a-morg]]",
     "Roedd gan Forgan ei gweryl ei hun â’r Clariaid. Collasai ei dad ei diroedd i’r Iarll Gilbert, a phan ddaeth yr awr, yn erbyn arglwyddi Morgannwg yn unig, meddai Morgan, y rhyfelai.[[cite:d16a-morg]]"),
    ("-> place-caerffili.html | Caerphilly Castle, the Red Earl’s fortress", "-> place-caerffili.html | Castell Caerffili, caer yr Iarll Coch"),
    ("## Wales Rises, 1294", "## Cymru’n Codi, 1294"),
    ("In 1294 Edward I went to war with France over Gascony, and Welsh foot soldiers were being levied to sail with his army. J. E. Morris, who read the king’s own records, saw in that levy the main cause of the rising, and found that the officials on the spot had been harsher than the king himself.[[cite:g46-morris-1294]]",
     "Yn 1294 aeth Edward I i ryfel â Ffrainc dros Gasgwyn, ac roedd milwyr traed o Gymru’n cael eu codi i hwylio gyda’i fyddin. Gwelodd J. E. Morris, a ddarllenodd gofnodion y brenin ei hun, yn y codi milwyr hwnnw brif achos y gwrthryfel, a chafodd fod y swyddogion lleol wedi bod yn llymach na’r brenin ei hun.[[cite:g46-morris-1294]]"),
    ("The rising had been planned. It broke out at the same time across Wales, at Caernarfon, Denbigh, Castell y Bere, Builth and Cardigan, and the war was dated from 30 September 1294. In the north the Cymry rose under Madog ap Llywelyn, in the west under a young man named Maelgwn, and in Glamorgan under Morgan.[[cite:g46-morris-1294]]",
     "Roedd y gwrthryfel wedi’i gynllunio. Torrodd allan ar yr un pryd ar draws Cymru, yng Nghaernarfon, Dinbych, Castell y Bere, Llanfair-ym-Muallt ac Aberteifi, a dyddiwyd y rhyfel o 30 Medi 1294. Yn y gogledd cododd y Cymry dan Fadog ap Llywelyn, yn y gorllewin dan ŵr ifanc o’r enw Maelgwn, ac ym Morgannwg dan Forgan.[[cite:g46-morris-1294]]"),
    ("-> person-madog-ap-llywelyn.html | Madog ap Llywelyn, Prince of Wales in 1294", "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn, Tywysog Cymru yn 1294"),
    ("-> event-madog-ap-llywelyns-revolt.html | The rising of Madog ap Llywelyn", "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn"),
    ("## Morgan’s War in Glamorgan", "## Rhyfel Morgan ym Morgannwg"),
    ("Glamorgan had been quiet in every earlier war, but now it rose under Morgan, whose forefathers had been dispossessed by the Clares. He declared that he was in arms only against the earl of Gloucester, not against the king.[[cite:cp-morris-1294,t1c-morris-south,d16a-morg]]",
     "Bu Morgannwg yn dawel ym mhob rhyfel cynt, ond yn awr cododd dan Forgan, yr oedd ei hynafiaid wedi’u difeddiannu gan y Clariaid. Datganodd mai yn erbyn iarll Caerloyw yn unig yr oedd dan arfau, nid yn erbyn y brenin.[[cite:cp-morris-1294,t1c-morris-south,d16a-morg]]"),
    ("Morgan drove the earl clean out of his lands and took Morlais, the new castle on the ridge above the Taf Fechan that had been built to hold the uplands.[[cite:cp-morris-1294,t1c-morris-south,cb14-cadw-morlais]] In that rising half of the town of Caerphilly was burnt, though the great castle itself came through unharmed.[[cite:cp-cadw-lb]]",
     "Gyrrodd Morgan yr iarll yn llwyr o’i diroedd a chipio Morlais, y castell newydd ar y grib uwchben Taf Fechan a godwyd i ddal yr ucheldir.[[cite:cp-morris-1294,t1c-morris-south,cb14-cadw-morlais]] Yn y gwrthryfel hwnnw llosgwyd hanner tref Caerffili, er i’r castell mawr ei hun ddod drwyddi’n ddianaf.[[cite:cp-cadw-lb]]"),
    ("The verse chronicler Peter Langtoft caught Morgan’s cause in a single line of French. The earl, he wrote, had lost his lands in South Wales and Morgan had laid them waste, ‘Mes al rays Eduuard volt Morgan si ben noun’, but to King Edward Morgan wished nothing but good.[[cite:t1c-morris-south]]",
     "Daliodd y croniclwr mydryddol Peter Langtoft achos Morgan mewn un llinell Ffrangeg. Collasai’r iarll ei diroedd yn Ne Cymru, meddai, a difethodd Morgan hwy, ‘Mes al rays Eduuard volt Morgan si ben noun’, ond i’r Brenin Edward ni fynnai Morgan ddim ond da.[[cite:t1c-morris-south]]"),
    ("-> place-morlais-castle.html | Morlais Castle, taken in 1294", "-> place-morlais-castle.html | Castell Morlais, a gipiwyd yn 1294"),
    ("The rising held the king in Wales all that winter. Edward reached Conwy about Christmas 1294, lost his whole baggage train to the Welsh near Bangor in January 1295, and was blockaded in Conwy, where water mixed with honey took the place of wine for the king and his men.[[cite:g46-morris-1294]]",
     "Cadwodd y gwrthryfel y brenin yng Nghymru drwy’r gaeaf hwnnw. Cyrhaeddodd Edward Gonwy tua’r Nadolig 1294, collodd ei holl gertiau cyflenwi i’r Cymry ger Bangor ym mis Ionawr 1295, a bu dan warchae yng Nghonwy, lle cymerodd dŵr wedi’i gymysgu â mêl le gwin i’r brenin a’i wŷr.[[cite:g46-morris-1294]]"),
    ("## The King’s Peace", "## Heddwch y Brenin"),
    ("In June 1295 Edward came south through Wales, to Cardigan and Dryslwyn and on to Merthyr in Glamorgan, where he stayed from the 12th to the 15th.[[cite:cb14-clark-lom1295]] A chronicler wrote that the king went right through Wales to the castle of Morlais, took all the Welshmen of the earl’s lordship into his own peace, against the earl’s will, and gave them a keeper of his own, Walter Hakelut.[[cite:cb14-clark-lom1295]]",
     "Ym Mehefin 1295 daeth Edward tua’r de drwy Gymru, i Aberteifi a’r Dryslwyn ac ymlaen i Ferthyr ym Morgannwg, lle arhosodd o’r 12fed hyd y 15fed.[[cite:cb14-clark-lom1295]] Ysgrifennodd croniclwr i’r brenin fynd drwy Gymru gyfan hyd at gastell Morlais, derbyn holl Gymry arglwyddiaeth yr iarll i’w heddwch ei hun, yn groes i ewyllys yr iarll, a rhoi iddynt geidwad o’i eiddo’i hun, Walter Hakelut.[[cite:cb14-clark-lom1295]]"),
    ("Morris adds that Edward took Glamorgan into his own hands and accepted the submission of the men who had risen, against the earl’s wishes.[[cite:cp-morris-1294]] Morgan himself made his peace with the king in July 1295 and received the royal pardon.[[cite:d16a-morg]] He had made his war on the earl and not on the crown, and he had won for the men of Glamorgan the king’s own protection against their lord. Gilbert de Clare died at Monmouth that December.[[cite:cb14-clark-lom1295]]",
     "Ychwanega Morris i Edward gymryd Morgannwg i’w law ei hun a derbyn ymostyngiad y gwŷr a gododd, yn groes i ddymuniad yr iarll.[[cite:cp-morris-1294]] Gwnaeth Morgan ei hun ei heddwch â’r brenin ym mis Gorffennaf 1295 a derbyn y pardwn brenhinol.[[cite:d16a-morg]] Yn erbyn yr iarll ac nid yn erbyn y goron y rhyfelasai, ac enillodd i wŷr Morgannwg nawdd y brenin ei hun yn erbyn eu harglwydd. Bu farw Gilbert de Clare yn Nhrefynwy y mis Rhagfyr hwnnw.[[cite:cb14-clark-lom1295]]"),
    ("Two years later, when Edward called men from Wales for his war in Flanders, the raising of Glamorgan was led by the same Walter Hakelut with a Cymro, Morgan ap Maredudd, who was paid a knight’s wage of two shillings a day. Glamorgan sent the 900 men asked of it.[[cite:bk-welsh-in-flanders-1297-recruit]]",
     "Ddwy flynedd yn ddiweddarach, pan alwodd Edward wŷr o Gymru i’w ryfel yn Fflandrys, arweiniwyd y codi ym Morgannwg gan yr un Walter Hakelut gyda Chymro, Morgan ap Maredudd, a gâi gyflog marchog o ddau swllt y dydd. Anfonodd Morgannwg y 900 o wŷr a ofynnwyd ganddi.[[cite:bk-welsh-in-flanders-1297-recruit]]"),
    ("## Angharad and the House of Tredegar", "## Angharad a Thŷ Tredegar"),
    ("Morgan’s daughter Angharad was a foremother of the Morgan family of Tredegar.[[cite:d16a-morg]] The Dictionary’s article on that family tells that Llywelyn ab Ifor married Angharad, the sole heir of Sir Morgan ap Maredudd, who was said to descend from the Welsh lords of Caerleon, and through her he came to Tredegar.[[cite:cf-gwyn-dwb-tredegar]]",
     "Roedd Angharad, merch Morgan, yn gynfam i deulu Morgan, Tredegar.[[cite:d16a-morg]] Mae erthygl y Bywgraffiadur ar y teulu hwnnw’n adrodd i Lywelyn ab Ifor briodi Angharad, unig etifedd Syr Morgan ap Maredudd, y dywedid ei fod yn disgyn o arglwyddi Cymreig Caerllion, a thrwyddi hi y daeth i Dredegar.[[cite:cf-gwyn-dwb-tredegar]]"),
    ("Their sons were Morgan of Tredegar, Philip and Ifor, and the old pedigrees place the family at ‘tredegyr ymassalec’, Tredegar in Bassaleg.[[cite:cf-gwyn-dwb-tredegar,cf-gwyn-dwb-ifor]] From Morgan of Tredegar came the Morgans of Tredegar, and Sir John Morgan of that house was made steward of Machen, sheriff of Gwynllŵg and Newport and constable of Newport by Henry VII.[[cite:cf-gwyn-dwb-tredegar]]",
     "Eu meibion oedd Morgan o Dredegar, Philip ac Ifor, ac mae’r hen achau’n gosod y teulu yn ‘tredegyr ymassalec’, Tredegar ym Masaleg.[[cite:cf-gwyn-dwb-tredegar,cf-gwyn-dwb-ifor]] O Forgan o Dredegar y daeth Morganiaid Tredegar, a gwnaed Syr John Morgan o’r tŷ hwnnw’n stiward Machen, siryf Gwynllŵg a Chasnewydd a chwnstabl Casnewydd gan Harri VII.[[cite:cf-gwyn-dwb-tredegar]]"),
    ("Ifor ap Llywelyn of Bassaleg, Angharad’s son, became the patron of Dafydd ap Gwilym, the greatest poet of medieval Wales, who gave him the name by which he is known for ever, Ifor Hael, Ifor the Generous. In seven poems to Ifor, Dafydd shows a very special friendship between the two, and Ifor Hael became the pattern of the ideal patron for the poets who came after.[[cite:cf-gwyn-dwb-ifor,cf-gwyn-dwb-dafydd]]",
     "Daeth Ifor ap Llywelyn o Fasaleg, mab Angharad, yn noddwr i Ddafydd ap Gwilym, bardd mwyaf Cymru’r Oesoedd Canol, a roddodd iddo’r enw sy’n aros amdano byth, Ifor Hael. Mewn saith cerdd i Ifor mae Dafydd yn dangos cyfeillgarwch arbennig iawn rhwng y ddau, a daeth Ifor Hael yn batrwm y noddwr delfrydol i’r beirdd a ddaeth ar eu holau.[[cite:cf-gwyn-dwb-ifor,cf-gwyn-dwb-dafydd]]"),
    ("-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym, poet of Ifor Hael", "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym, bardd Ifor Hael"),
    ("-> place-tredegar-house.html | Tredegar House", "-> place-tredegar-house.html | Tŷ Tredegar"),
    ("## Glamorgan Rises Again", "## Morgannwg yn Codi Eto"),
    ("Morgan’s was not the last rising in the hills of Glamorgan. In 1316 Llywelyn Bren, lord of Senghennydd, raised the hillsmen of Glamorgan against the king’s keeper, Payn de Turberville, and attacked Caerphilly, and when the marcher lords came against him he made a heroic surrender that won the admiration even of a chronicler who was not Welsh.[[cite:pg-bren-dwb]]",
     "Nid gwrthryfel Morgan oedd yr olaf ym mryniau Morgannwg. Yn 1316 cododd Llywelyn Bren, arglwydd Senghennydd, wŷr bryniau Morgannwg yn erbyn ceidwad y brenin, Payn de Turberville, ac ymosod ar Gaerffili, a phan ddaeth arglwyddi’r Mers yn ei erbyn ildiodd yn arwrol, gan ennill edmygedd hyd yn oed croniclwr nad oedd yn Gymro.[[cite:pg-bren-dwb]]"),
    ("-> person-llywelyn-bren.html | Llywelyn Bren, who rose in 1316", "-> person-llywelyn-bren.html | Llywelyn Bren, a gododd yn 1316"),
    ("## The Last Lord of the Line of Caerleon", "## Arglwydd Olaf Llinach Caerllion"),
    ("Morgan ap Maredudd carried the name of the old Welsh lords of Caerleon into the last great rising of the thirteenth century. He raised Glamorgan, which had sat out every earlier war, drove the earl from his lands and took the castle built to hold the hills, and he made his peace on terms that left the men of Glamorgan under the king’s protection rather than the earl’s. His line went on through his daughter Angharad, in the house of Tredegar and in Ifor Hael, the generous patron whom Dafydd ap Gwilym made famous.[[cite:d16a-morg,cp-morris-1294,cb14-clark-lom1295,cf-gwyn-dwb-ifor]]",
     "Cariodd Morgan ap Maredudd enw hen arglwyddi Cymreig Caerllion i wrthryfel mawr olaf y drydedd ganrif ar ddeg. Cododd Forgannwg, a fu’n llonydd ym mhob rhyfel cynt, gyrrodd yr iarll o’i diroedd a chipio’r castell a godwyd i ddal y bryniau, a gwnaeth ei heddwch ar delerau a adawodd wŷr Morgannwg dan nawdd y brenin yn hytrach na’r iarll. Aeth ei linach ymlaen drwy ei ferch Angharad, yn nhŷ Tredegar ac yn Ifor Hael, y noddwr hael a wnaeth Dafydd ap Gwilym yn enwog.[[cite:d16a-morg,cp-morris-1294,cb14-clark-lom1295,cf-gwyn-dwb-ifor]]"),
]

LONG["morgan-ap-maredudd"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _MOR], cy=[b for a, b in _MOR],
)


# ---------------------------------------------------------------- John of Wales
_JOH = [
    ("John of Wales, Johannes Wallensis, was a Franciscan friar, a master of the friars at Oxford and a Doctor of Theology at Paris, and one of the most widely read writers of the thirteenth century. In October 1282 the archbishop of Canterbury used him as a go-between with Llywelyn ap Gruffudd, Prince of Wales, and after his death in Paris he was honoured with the title Arbor Vitae, the Tree of Life.[[cite:d16a-john]]",
     "Brawd o Urdd Sant Ffransis oedd Johannes Wallensis, John of Wales, meistr y brodyr yn Rhydychen a doethur mewn diwinyddiaeth ym Mharis, ac un o awduron mwyaf darllenedig y drydedd ganrif ar ddeg. Ym mis Hydref 1282 defnyddiodd archesgob Caergaint ef yn gyfryngwr â Llywelyn ap Gruffudd, Tywysog Cymru, ac wedi ei farw ym Mharis anrhydeddwyd ef â’r teitl Arbor Vitae, Pren y Bywyd.[[cite:d16a-john]]"),
    ("|| Name | Johannes Wallensis, Gallensis or Waleys; John of Wales[[cite:d16a-john]]", "|| Enw | Johannes Wallensis, Gallensis neu Waleys; John of Wales[[cite:d16a-john]]"),
    ("|| Order | The Franciscans, the Friars Minor[[cite:d16a-john]]", "|| Urdd | Y Ffransisiaid, y Brodyr Llwydion[[cite:d16a-john]]"),
    ("|| Flourished | About 1260 to 1283[[cite:d16a-john]]", "|| Yn ei flodau | Tua 1260 hyd 1283[[cite:d16a-john]]"),
    ("|| Oxford | Sixth regent master of the Friars Minor, before 1260[[cite:d16a-john]]", "|| Rhydychen | Chweched meistr rhaglaw y Brodyr Llwydion, cyn 1260[[cite:d16a-john]]"),
    ("|| Paris | Lecturer and Doctor of Theology[[cite:d16a-john]]", "|| Paris | Darlithydd a doethur mewn diwinyddiaeth[[cite:d16a-john]]"),
    ("|| Honoured as | Arbor Vitae, the Tree of Life[[cite:d16a-john]]", "|| Anrhydeddwyd fel | Arbor Vitae, Pren y Bywyd[[cite:d16a-john]]"),
    ("## A Friar of the Custody of Worcester", "## Brawd o Dalaith Worcester"),
    ("The scholars of his day knew him as Johannes Wallensis, Gallensis or Waleys, and in English he is John of Wales. He belonged to the Franciscan custody of Worcester, and the records begin with him already a scholar.[[cite:d16a-john]]",
     "Adwaenai ysgolheigion ei ddydd ef fel Johannes Wallensis, Gallensis neu Waleys, ac yn Saesneg John of Wales yw ef. Perthynai i dalaith Ffransisgaidd Worcester, ac mae’r cofnodion yn dechrau ag ef eisoes yn ysgolhaig.[[cite:d16a-john]]"),
    ("Sometime before 1260 he became the sixth regent master of the Friars Minor at Oxford, where he had already taken his degree of Bachelor of Divinity. Later he was a lecturer and Doctor of Theology at Paris.[[cite:d16a-john]]",
     "Rywbryd cyn 1260 daeth yn chweched meistr rhaglaw y Brodyr Llwydion yn Rhydychen, lle cymerasai eisoes ei radd yn Faglor mewn Diwinyddiaeth. Yn ddiweddarach bu’n ddarlithydd ac yn ddoethur mewn diwinyddiaeth ym Mharis.[[cite:d16a-john]]"),
    ("In 1283 he was chosen at Paris as one of five doctors to examine the teaching of the Franciscan Peter John Olivi, Pietro di Giovanni Olivi. It is the last time the records name him in his lifetime.[[cite:d16a-john]]",
     "Yn 1283 fe’i dewiswyd ym Mharis yn un o bum doethur i archwilio dysgeidiaeth y Ffransisgiad Peter John Olivi, Pietro di Giovanni Olivi. Dyma’r tro olaf i’r cofnodion ei enwi yn ystod ei oes.[[cite:d16a-john]]"),
    ("## The Franciscans and Wales", "## Y Ffransisiaid a Chymru"),
    ("The friars of St Francis had their own place in Wales. In February 1237 Siwan, wife of Llywelyn ab Iorwerth, died at the court of Aber and was buried on the shore of Anglesey across the strait, and in her honour Llywelyn built there a house for the barefooted friars, Llan-faes in Môn.[[cite:g05-brut,g05-monwales-llanfaes]]",
     "Roedd gan frodyr Sant Ffransis eu lle eu hunain yng Nghymru. Ym mis Chwefror 1237 bu farw Siwan, gwraig Llywelyn ab Iorwerth, yn llys Aber a’i chladdu ar lan Môn yr ochr draw i’r Fenai, ac er anrhydedd iddi cododd Llywelyn yno dŷ i’r brodyr troednoeth, Llan-faes ym Môn.[[cite:g05-brut,g05-monwales-llanfaes]]"),
    ("The friary stood for three hundred years. Iolo Goch tells of the burial there in 1382 of Goronwy ap Tudur of Penmynydd, of the line of Ednyfed Fychan; the house was restored in 1414 after the wars of Glyndŵr, and when it was closed in 1538 four friars still lived there. Nothing of it stands today, but tiles of the fourteenth century found on the site, some with an oak leaf or an acorn, come from its buildings.[[cite:g05-monwales-llanfaes]]",
     "Safodd y brodordy am dri chan mlynedd. Mae Iolo Goch yn sôn am gladdu Goronwy ap Tudur o Benmynydd, o linach Ednyfed Fychan, yno yn 1382; adferwyd y tŷ yn 1414 wedi rhyfeloedd Glyndŵr, a phan gaewyd ef yn 1538 roedd pedwar brawd yn byw yno o hyd. Nid oes dim ohono’n sefyll heddiw, ond daw teils o’r bedwaredd ganrif ar ddeg a gafwyd ar y safle, rhai â deilen dderw neu fesen arnynt, o’i adeiladau.[[cite:g05-monwales-llanfaes]]"),
    ("In June 1282, in the very year of John’s mission, Eleanor de Montfort, the wife of Llywelyn ap Gruffudd, was laid to rest in the same Franciscan friary.[[cite:g05-dwb-eleanor]] A. G. Bradley wrote that the Franciscans were the one order of the clergy that favoured the independence of Wales, and in 1400 the king drove the friars out of Llan-faes as friends of Owain Glyndŵr.[[cite:b3h-brad-friars]]",
     "Ym mis Mehefin 1282, union flwyddyn cenhadaeth John, rhoddwyd Elinor de Montfort, gwraig Llywelyn ap Gruffudd, i orwedd yn yr un brodordy Ffransisgaidd.[[cite:g05-dwb-eleanor]] Ysgrifennodd A. G. Bradley mai’r Ffransisiaid oedd yr unig urdd o’r clerigwyr a ffafriai annibyniaeth Cymru, ac yn 1400 gyrrodd y brenin y brodyr o Lan-faes fel cyfeillion i Owain Glyndŵr.[[cite:b3h-brad-friars]]"),
    ("-> place-llan-faes.html | Llan-faes, the Franciscan friary of the princes", "-> place-llan-faes.html | Llan-faes, brodordy Ffransisgaidd y tywysogion"),
    ("-> person-siwan.html | Siwan, Lady of Wales", "-> person-siwan.html | Siwan, Arglwyddes Cymru"),
    ("-> person-eleanor-de-montfort.html | Eleanor de Montfort", "-> person-eleanor-de-montfort.html | Elinor de Montfort"),
    ("## The War of 1282", "## Rhyfel 1282"),
    ("J. E. Lloyd found the cause of the war of 1282 in the oppressive rule of the royal officials in the lands taken from Llywelyn. Dafydd ap Gruffudd struck first, taking Hawarden on the eve of Palm Sunday, and soon the whole country was aflame. On 16 June the earl of Gloucester’s army was beaten near Llandeilo Fawr, and on 6 November the knights crossing the bridge of boats near Bangor were overwhelmed.[[cite:dw-lloyd-1282]]",
     "Gwelodd J. E. Lloyd achos rhyfel 1282 yn rheolaeth ormesol swyddogion y brenin yn y tiroedd a gymerwyd oddi ar Lywelyn. Dafydd ap Gruffudd a drawodd gyntaf, gan gipio Penarlâg ar nos Sadwrn cyn Sul y Blodau, a chyn hir roedd y wlad gyfan ar dân. Ar 16 Mehefin trechwyd byddin iarll Caerloyw ger Llandeilo Fawr, ac ar 6 Tachwedd gorchfygwyd y marchogion a groesai’r bont gychod ger Bangor.[[cite:dw-lloyd-1282]]"),
    ("## Peckham’s Go-Between", "## Cyfryngwr Peckham"),
    ("In October 1282 John Peckham, archbishop of Canterbury, used John of Wales as an intermediary between Edward I and Prince Llywelyn.[[cite:d16a-john]] So the friar of Oxford and Paris went between the king’s camp and the prince of Wales on the archbishop’s errand of peace.",
     "Ym mis Hydref 1282 defnyddiodd John Peckham, archesgob Caergaint, John of Wales yn gyfryngwr rhwng Edward I a’r Tywysog Llywelyn.[[cite:d16a-john]] Felly aeth brawd Rhydychen a Pharis rhwng gwersyll y brenin a thywysog Cymru ar neges heddwch yr archesgob."),
    ("That autumn the archbishop came into Gwynedd himself. He offered Llywelyn an estate in England worth £1,000 a year if he would give up Wales, and he offered Dafydd the crusade. Both brothers refused.[[cite:dw-lloyd-1282,ct-hurlock]]",
     "Yr hydref hwnnw daeth yr archesgob i Wynedd ei hun. Cynigiodd i Lywelyn ystad yn Lloegr gwerth £1,000 y flwyddyn pe rhoddai Gymru i fyny, a chynigiodd y groesgad i Ddafydd. Gwrthododd y ddau frawd.[[cite:dw-lloyd-1282,ct-hurlock]]"),
    ("The prince would not abandon the people whom his forefathers had protected since ‘the days of Kamber son of Brutus’. The men of Snowdon sent their own answer: even if their prince should give them up to the king, they would not do homage to any stranger, whose language, customs and laws they did not know.[[cite:ct-hurlock,ct-peckham]]",
     "Ni fynnai’r tywysog gefnu ar y bobl a amddiffynnodd ei gyndadau ers ‘dyddiau Camber fab Brutus’. Anfonodd gwŷr Eryri eu hateb eu hunain: hyd yn oed pe rhoddai eu tywysog hwy i fyny i’r brenin, ni wnaent wrogaeth i unrhyw ddieithryn nad adwaenent ei iaith, ei arferion na’i gyfreithiau.[[cite:ct-hurlock,ct-peckham]]"),
    ("Llywelyn dated his answers to the archbishop at ‘Garth Kelyn’, his court above the Menai, and the archbishop kept them in his own letter book. Kathryn Hurlock has set the prince’s reply beside the Declaration of Arbroath, the great Scottish statement of freedom.[[cite:ct-peckham,ct-hurlock]]",
     "Dyddiodd Llywelyn ei atebion i’r archesgob yn ‘Garth Kelyn’, ei lys uwchben y Fenai, a chadwodd yr archesgob hwy yn ei lyfr llythyrau ei hun. Mae Kathryn Hurlock wedi gosod ateb y tywysog wrth ochr Datganiad Arbroath, datganiad mawr yr Albanwyr dros ryddid.[[cite:ct-peckham,ct-hurlock]]"),
    ("In November Llywelyn marched out of Eryri to Builth. Men of power in Builth had promised him help, but at Aberedw his friends were turned or frightened away, and he was betrayed.[[cite:g07-coflein-irfon,cbb-tjones-builth]] On 11 December 1282 he was killed near the Irfon, by Cilmeri, not in open battle, by a man who did not know who he was.[[cite:g05-dwb-llew2,g07-coflein-irfon]]",
     "Ym mis Tachwedd gorymdeithiodd Llywelyn allan o Eryri i Fuallt. Roedd gwŷr grymus ym Muallt wedi addo cymorth iddo, ond yn Aberedw troes ei gyfeillion neu fe’u dychrynwyd ymaith, a bradychwyd ef.[[cite:g07-coflein-irfon,cbb-tjones-builth]] Ar 11 Rhagfyr 1282 lladdwyd ef ger Irfon, wrth Gilmeri, nid mewn brwydr agored, gan ŵr nad oedd yn gwybod pwy ydoedd.[[cite:g05-dwb-llew2,g07-coflein-irfon]]"),
    ("The archbishop who had sent John between the two courts heard the end of the story too. Edmund Mortimer told him that the wounded prince had asked for a priest as he lay dying, and that two things had been taken from the body, the prince’s privy seal and a letter written under false names. The archbishop warned the king’s chancellor that no one was to be harmed by that letter.[[cite:g05-stephenson]]",
     "Clywodd yr archesgob a anfonodd John rhwng y ddau lys ddiwedd yr hanes hefyd. Dywedodd Edmund Mortimer wrtho fod y tywysog clwyfedig wedi gofyn am offeiriad wrth iddo farw, a bod dau beth wedi’u cymryd oddi ar y corff, sêl gyfrin y tywysog a llythyr wedi’i ysgrifennu dan enwau ffug. Rhybuddiodd yr archesgob ganghellor y brenin nad oedd neb i’w niweidio drwy’r llythyr hwnnw.[[cite:g05-stephenson]]"),
    ("Llywelyn’s brother Dafydd kept up the fight into 1283, until he was taken in June and put to death at Shrewsbury in October.[[cite:g05-stephenson]] That same year, far away in Paris, John of Wales sat among the five doctors who judged the teaching of Peter John Olivi.[[cite:d16a-john]]",
     "Daliodd Dafydd, brawd Llywelyn, ati i ymladd i mewn i 1283, nes ei ddal ym mis Mehefin a’i ddienyddio yn Amwythig ym mis Hydref.[[cite:g05-stephenson]] Yr un flwyddyn, ymhell i ffwrdd ym Mharis, eisteddai John of Wales ymhlith y pum doethur a farnodd ddysgeidiaeth Peter John Olivi.[[cite:d16a-john]]"),
    ("-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, who fought on into 1283", "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, a ymladdodd ymlaen i 1283"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales", "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("-> event-death-at-cilmeri.html | Death at Cilmeri, 1282", "-> event-death-at-cilmeri.html | Marw yng Nghilmeri, 1282"),
    ("## The Books of John of Wales", "## Llyfrau John of Wales"),
    ("John was a great writer, and his books were made to be used. The Breviloquium de sapientia sanctorum is a short discussion of Christian wisdom, and beside it stands the Breviloquium de virtutibus antiquorum principum et philosophorum, which draws on the lives of the great men of the ancient world to show the four cardinal virtues. In a number of the printed editions the two stand one after the other.[[cite:d16a-john]]",
     "Roedd John yn awdur mawr, a lluniwyd ei lyfrau i’w defnyddio. Ymdrafodaeth fer ar ddoethineb Gristnogol yw’r Breviloquium de sapientia sanctorum, ac wrth ei ochr saif y Breviloquium de virtutibus antiquorum principum et philosophorum, sy’n defnyddio bywydau gwŷr mawr yr hen fyd i ddangos y pedair prif rinwedd. Mewn nifer o’r argraffiadau printiedig daw’r naill yn syth ar ôl y llall.[[cite:d16a-john]]"),
    ("His Summa collationum ad omne genus hominum, also called the Communiloquium, is a long work in seven parts, full of examples, that teaches the preacher how to address every kind of person. His Compendiloquium, in ten parts, gathers the lives and sayings of the ancient philosophers as examples for Christians.[[cite:d16a-john]]",
     "Mae ei Summa collationum ad omne genus hominum, a elwir hefyd y Communiloquium, yn waith hir mewn saith rhan, yn llawn esiamplau, sy’n dysgu’r pregethwr sut i annerch pob math ar ddyn. Mae ei Compendiloquium, mewn deg rhan, yn casglu bywydau a dywediadau’r hen athronwyr yn esiamplau i Gristnogion.[[cite:d16a-john]]"),
    ("Besides these he wrote a Summa de Paenitentia, a Summa Iustitiae, the Moniloquium on vices and virtues and their rewards, the Legiloquium on the Ten Commandments, and sermons, and he is said to have begun the popular Manipulus Florum, the Flores Doctorum, which Thomas of Ireland finished.[[cite:d16a-john]]",
     "Yn ogystal â’r rhain ysgrifennodd Summa de Paenitentia, Summa Iustitiae, y Moniloquium ar bechodau a rhinweddau a’u gwobrwyon, y Legiloquium ar y Deg Gorchymyn, a phregethau, a dywedir iddo gychwyn y Manipulus Florum poblogaidd, y Flores Doctorum, a gwblhawyd gan Thomas of Ireland.[[cite:d16a-john]]"),
    ("His books show a wide reading. He quotes Latin writers of every age, classical, the fathers of the church and the Middle Ages, among them Averroes and Avicenna; the Greeks he knew through translations, and his favourite modern writer was John of Salisbury. Above all he cared for practical teaching.[[cite:d16a-john]]",
     "Mae ei lyfrau’n dangos darllen eang. Mae’n dyfynnu awduron Lladin o bob oes, clasurol, tadau’r eglwys a’r Oesoedd Canol, yn eu plith Averroes ac Avicenna; drwy gyfieithiadau yr adwaenai’r Groegiaid, a’r awdur modern a hoffai fwyaf oedd John o Salisbury. Yn anad dim, rhoddai bwys ar ddysgu ymarferol.[[cite:d16a-john]]"),
    ("## The Tree of Life", "## Pren y Bywyd"),
    ("John of Wales died in Paris and was buried there, and after his death he was honoured with the title Arbor Vitae, the Tree of Life.[[cite:d16a-john]]",
     "Bu farw John of Wales ym Mharis a’i gladdu yno, ac wedi ei farw anrhydeddwyd ef â’r teitl Arbor Vitae, Pren y Bywyd.[[cite:d16a-john]]"),
    ("The Dictionary of Welsh Biography writes that his books were deservedly popular for several centuries, for their store of apt examples, their sound practical morality and their spirit of tolerance.[[cite:d16a-john]] His life at Oxford was written up by A. G. Little in The Grey Friars in Oxford in 1892, and again in Little’s Studies in English Franciscan History in 1917, and V. Scholderer wrote on him in the Journal of the National Library of Wales.[[cite:d16a-john]]",
     "Ysgrifenna’r Bywgraffiadur i’w lyfrau fod yn boblogaidd, a hynny trwy haeddiant, am lawer canrif, am eu cyflawnder o esiamplau, eu moesoldeb ymarferol a’u hysbryd goddefgar.[[cite:d16a-john]] Adroddwyd ei fywyd yn Rhydychen gan A. G. Little yn The Grey Friars in Oxford yn 1892, ac eto yn Studies in English Franciscan History Little yn 1917, ac ysgrifennodd V. Scholderer amdano yng Nghylchgrawn Llyfrgell Genedlaethol Cymru.[[cite:d16a-john]]"),
    ("## The Friar Between Two Courts", "## Y Brawd Rhwng Dau Lys"),
    ("John of Wales rose from the Franciscan custody of Worcester to teach at Oxford and Paris, the two great schools of his age, and wrote handbooks that preachers read for centuries after him. In the autumn of 1282, as Wales fought its last war under its own prince, it was this friar who was sent between the king of England and Llywelyn ap Gruffudd. He died far from Wales, in Paris, and the schools remembered him as the Tree of Life.[[cite:d16a-john]]",
     "Cododd John of Wales o dalaith Ffransisgaidd Worcester i ddysgu yn Rhydychen a Pharis, dwy ysgol fawr ei oes, ac ysgrifennodd lawlyfrau a ddarllenwyd gan bregethwyr am ganrifoedd ar ei ôl. Yn hydref 1282, a Chymru’n ymladd ei rhyfel olaf dan ei thywysog ei hun, y brawd hwn a anfonwyd rhwng brenin Lloegr a Llywelyn ap Gruffudd. Bu farw ymhell o Gymru, ym Mharis, a chofiodd yr ysgolion ef fel Pren y Bywyd.[[cite:d16a-john]]"),
]

LONG["john-of-wales"] = dict(
    refs=[DWB, LLOYD, GUIDE, NLW],
    en=[a for a, b in _JOH], cy=[b for a, b in _JOH],
)


# ---------------------------------------------------------------- Einion Offeiriad
_EIN = [
    ("Einion Offeiriad, Einion the Priest, is the man whose name is joined with the earliest Welsh grammar of poetry that survives, the book of the strict metres from which the poets learned their craft. He flourished about 1320, he sang an awdl to Rhys ap Gruffudd, the wealthiest and most influential of the Welsh gentry of his day, and the earliest copies of the grammar name him as the man who fashioned three of its metres.[[cite:d16a-einion,f26a-dwb-rhys]]",
     "Einion Offeiriad yw’r gŵr y cysylltir ei enw â’r gramadeg barddol Cymraeg cynharaf sydd gennym, llyfr y mesurau caeth y dysgodd y beirdd eu crefft ohono. Roedd yn ei flodau tua 1320, canodd awdl i Rys ap Gruffudd, y cyfoethocaf a’r mwyaf dylanwadol o fonedd Cymru yn ei ddydd, ac mae’r copïau cynharaf o’r gramadeg yn ei enwi fel y gŵr a luniodd dri o’i fesurau.[[cite:d16a-einion,f26a-dwb-rhys]]"),
    ("|| Name | Einion Offeiriad, Einion the Priest[[cite:d16a-einion]]", "|| Enw | Einion Offeiriad[[cite:d16a-einion]]"),
    ("|| Flourished | About 1320[[cite:d16a-einion]]", "|| Yn ei flodau | Tua 1320[[cite:d16a-einion]]"),
    ("|| Home | Gwynedd, in the words of Thomas Wiliems[[cite:d16a-einion]]", "|| Cartref | Gwynedd, yn ôl Thomas Wiliems[[cite:d16a-einion]]"),
    ("|| Work | The earliest Welsh bardic grammar, about 1320 to 1325[[cite:d16a-einion,pt1221a-cawcs-einion]]", "|| Gwaith | Y gramadeg barddol Cymraeg cynharaf, tua 1320 hyd 1325[[cite:d16a-einion,pt1221a-cawcs-einion]]"),
    ("|| Patron | Rhys ap Gruffudd, died 1356[[cite:d16a-einion,f26a-dwb-rhys]]", "|| Noddwr | Rhys ap Gruffudd, bu farw 1356[[cite:d16a-einion,f26a-dwb-rhys]]"),
    ("|| Poem | An awdl to Rhys ap Gruffudd, 1314 to 1322[[cite:d16a-einion]]", "|| Cerdd | Awdl i Rys ap Gruffudd, 1314 hyd 1322[[cite:d16a-einion]]"),
    ("## Einion the Priest", "## Einion Offeiriad"),
    ("His name tells his calling: offeiriad is the Cymraeg (Welsh) word for a priest. The scholar Thomas Wiliems maintains, in a manuscript now NLW MS 3029B in the National Library of Wales, that Einion was a native of Gwynedd.[[cite:d16a-einion]]",
     "Mae ei enw’n dweud ei alwedigaeth: offeiriad. Myn Thomas Wiliems, yr ysgolhaig, mewn llawysgrif sydd heddiw’n LlGC 3029B yn y Llyfrgell Genedlaethol, mai gŵr o Wynedd oedd Einion.[[cite:d16a-einion]]"),
    ("The earliest manuscripts of the grammar name him in one way only, as the man who fashioned three metres. The scholars of the sixteenth century went further and gave the grammar itself to Einion and to Dafydd Ddu of Hiraddug.[[cite:d16a-einion,pt1221a-dwb-dafyddddu]]",
     "Mae llawysgrifau cynharaf y gramadeg yn ei enwi mewn un ffordd yn unig, fel y gŵr a luniodd dri mesur. Aeth ysgolheigion yr unfed ganrif ar bymtheg ymhellach a rhoi’r gramadeg ei hun i Einion ac i Ddafydd Ddu o Hiraddug.[[cite:d16a-einion,pt1221a-dwb-dafyddddu]]"),
    ("## The Grammar of the Poets", "## Gramadeg y Beirdd"),
    ("The grammar is a book on the art of metrics, and it gives in Cymraeg a shortened version of the Latin grammar used in the schools of the Middle Ages.[[cite:d16a-einion]] Its modern editors, R. Geraint Gruffydd and Rhiannon Ifans, date its first version to about 1320 to 1325 and give it to Einion Offeiriad, with Dafydd Ddu of Hiraddug making an edited version soon afterwards.[[cite:pt1221a-cawcs-einion]]",
     "Llyfr ar gelfyddyd cerdd dafod yw’r gramadeg, ac mae’n rhoi talfyriad Cymraeg o’r gramadeg Lladin a ddefnyddid yn ysgolion yr Oesoedd Canol.[[cite:d16a-einion]] Mae ei olygyddion diweddar, R. Geraint Gruffydd a Rhiannon Ifans, yn dyddio ei fersiwn cyntaf i tua 1320 hyd 1325 ac yn ei roi i Einion Offeiriad, gyda Dafydd Ddu o Hiraddug yn llunio fersiwn golygedig yn fuan wedyn.[[cite:pt1221a-cawcs-einion]]"),
    ("The copy in the Red Book of Hergest opens with the letters: ‘Pedeir llythyren ar hugeint Kymraec yssyd…’, there are twenty-four letters in Cymraeg. From the letters it goes on to the parts of speech, then to the metres of Welsh poetry and to how a poet should praise each rank of people, and it ends with a triad on the poet’s own conduct: ‘Tripheth a beir kassau kerdawr…’, three things make a poet hated.[[cite:wt-rep-red]]",
     "Mae’r copi yn Llyfr Coch Hergest yn agor â’r llythrennau: ‘Pedeir llythyren ar hugeint Kymraec yssyd…’. O’r llythrennau mae’n mynd ymlaen at rannau ymadrodd, yna at fesurau cerdd Gymraeg ac at sut y dylai bardd foli pob gradd o bobl, ac mae’n gorffen â thriawd ar ymddygiad y bardd ei hun: ‘Tripheth a beir kassau kerdawr…’.[[cite:wt-rep-red]]"),
    ("In the Red Book the grammar stands near the end of the great volume, from column 1117, among the poems it was written to serve.[[cite:wt-rep-red]]",
     "Yn y Llyfr Coch saif y gramadeg ger diwedd y gyfrol fawr, o golofn 1117, ymhlith y cerddi y’i lluniwyd i’w gwasanaethu.[[cite:wt-rep-red]]"),
    ("The later rules of the poets kept his name at the root of their craft. They say that the measures were ‘a dynnwyd or Lladin drwy athrawiaeth Einion offeiriad, a Davydd Ddu Athraw’, drawn from the Latin through the teaching of Einion Offeiriad and Dafydd Ddu Athro, and that from seven columns of lines, from four syllables to ten, came the twenty-four metres of cerdd dafod.[[cite:pt1224q-dosparth-mesur]]",
     "Cadwodd rheolau diweddarach y beirdd ei enw wrth wraidd eu crefft. Dywedant i’r mesurau gael eu tynnu ‘or Lladin drwy athrawiaeth Einion offeiriad, a Davydd Ddu Athraw’, ac mai o saith colofn o linellau, o bedair sillaf hyd ddeg, y daeth pedwar mesur ar hugain cerdd dafod.[[cite:pt1224q-dosparth-mesur]]"),
    ("The same rules name the oldest measures the ‘Pump Kadair Kerdd davod’, the five chairs of cerdd dafod, and say that Taliesin made them: Toddaid, Gwawdodyn byr, Cyhydedd hir, Cyhydedd fer and Rhupunt byr. Four more followed, among them Clogyrnach, which they call ‘Dull Kynddelw’, the manner of Cynddelw.[[cite:pt1224q-dosparth-mesur]]",
     "Mae’r un rheolau’n galw’r mesurau hynaf yn ‘Pump Kadair Kerdd davod’, ac yn dweud mai Taliesin a’u gwnaeth: Toddaid, Gwawdodyn byr, Cyhydedd hir, Cyhydedd fer a Rhupunt byr. Dilynodd pedwar arall, yn eu plith Clogyrnach, a elwir ganddynt yn ‘Dull Kynddelw’.[[cite:pt1224q-dosparth-mesur]]"),
    ("-> text-red-gramadeg.html | The grammar of the master poets, in the Red Book of Hergest", "-> text-red-gramadeg.html | Gramadeg y penceirddiaid, yn Llyfr Coch Hergest"),
    ("-> story-tremeirchion-and-dafydd-ddu.html | Tremeirchion and Dafydd Ddu of Hiraddug", "-> story-tremeirchion-and-dafydd-ddu.html | Tremeirchion a Dafydd Ddu o Hiraddug"),
    ("## Dafydd Ddu of Hiraddug", "## Dafydd Ddu o Hiraddug"),
    ("The grammar has always gone with two names. Dafydd Ddu took his from Hiraddug, the hill of Moel Hiraddug near Rhuddlan, and Peniarth MS 20 names him as the man of the grammar, as three early manuscripts name Einion as the framer of three metres.[[cite:pt1221a-dwb-dafyddddu]]",
     "Mae’r gramadeg wedi mynd gyda dau enw erioed. O Hiraddug, bryn Moel Hiraddug ger Rhuddlan, y cafodd Dafydd Ddu ei enw, ac mae Llawysgrif Peniarth 20 yn ei enwi’n ŵr y gramadeg, fel y mae tair llawysgrif gynnar yn enwi Einion yn lluniwr tri mesur.[[cite:pt1221a-dwb-dafyddddu]]"),
    ("The two churchmen made one book between them, a priest of Gwynedd and a churchman named from a hill near Rhuddlan, and the grammar that came from their hands joins the art of the Welsh poets to the Latin learning of the schools of Europe.[[cite:pt1221a-cawcs-einion,pt1221a-dwb-dafyddddu]]",
     "Gwnaeth y ddau ŵr eglwysig un llyfr rhyngddynt, offeiriad o Wynedd a gŵr eglwysig a enwyd ar ôl bryn ger Rhuddlan, ac mae’r gramadeg a ddaeth o’u dwylo’n uno celfyddyd beirdd Cymru â dysg Ladin ysgolion Ewrop.[[cite:pt1221a-cawcs-einion,pt1221a-dwb-dafyddddu]]"),
    ("## The Triads of Music", "## Y Trioedd Cerdd"),
    ("In medieval Welsh the word cerdd meant both poetry and music, the whole craft of the bard, and the bardic grammars set out that craft in triads. Peniarth MS 20, written about 1330 at Valle Crucis Abbey near Llangollen, keeps the grammar of the poets beside the oldest copy of Brut y Tywysogion, the Chronicle of the Princes.[[cite:wt-mj-bardic,brut-pen20]]",
     "Yng Nghymraeg yr Oesoedd Canol golygai’r gair cerdd farddoniaeth a cherddoriaeth, holl grefft y bardd, ac mae’r gramadegau barddol yn gosod y grefft honno allan mewn trioedd. Mae Llawysgrif Peniarth 20, a ysgrifennwyd tua 1330 yn Abaty Glyn y Groes ger Llangollen, yn cadw gramadeg y beirdd wrth ochr y copi hynaf o Frut y Tywysogion.[[cite:wt-mj-bardic,brut-pen20]]"),
    ("In that grammar four triads sort out every kind of music. The first divides all music by the way the sound is made: by the string, by the bellows and by the tongue. Cerdd dant, string music, is the crwth, the harp and the tympan; cerdd fegin, bellows music, is the organ, the pipes and the bagpipe; and cerdd dafod, the music of the tongue, is making poems, reciting them and singing with the harp.[[cite:wt-mj-bardic]]",
     "Yn y gramadeg hwnnw mae pedwar triawd yn trefnu pob math ar gerdd. Mae’r cyntaf yn rhannu pob cerdd yn ôl y ffordd y gwneir y sain: â’r tant, â’r fegin ac â’r tafod. Cerdd dant yw’r crwth, y delyn a’r tympan; cerdd fegin yw’r organ, y pibau a’r pibgod; a cherdd dafod yw prydu, datgan a chanu gyda’r delyn.[[cite:wt-mj-bardic]]"),
    ("The names have lasted. Cerdd dant is still the name of the art of singing verse to the harp, heard at every eisteddfod, and cerdd dafod is still the name of the strict art of Welsh poetry in the old metres.[[cite:wt-mj-bardic]]",
     "Mae’r enwau wedi para. Cerdd dant yw enw’r grefft o ganu penillion gyda’r delyn o hyd, a glywir ym mhob eisteddfod, a cherdd dafod yw enw celfyddyd gaeth barddoniaeth Gymraeg yn yr hen fesurau o hyd.[[cite:wt-mj-bardic]]"),
    ("-> text-bardic.html | The Triads of Music", "-> text-bardic.html | Trioedd Cerdd"),
    ("## The Awdl to Rhys ap Gruffudd", "## Yr Awdl i Rys ap Gruffudd"),
    ("Einion sang an awdl to Rhys ap Gruffudd ap Hywel ap Gruffudd ab Ednyfed Fychan, who died in 1356, and it belongs to the years 1314 to 1322. Thomas Wiliems says that Einion compiled the grammar itself in honour and in praise, ‘yr ynrrydedd a moliant’, of the same Rhys.[[cite:d16a-einion]]",
     "Canodd Einion awdl i Rys ap Gruffudd ap Hywel ap Gruffudd ab Ednyfed Fychan, a fu farw yn 1356, ac mae’n perthyn i’r blynyddoedd 1314 hyd 1322. Dywed Thomas Wiliems i Einion lunio’r gramadeg ei hun ‘yr ynrrydedd a moliant’ i’r un Rhys.[[cite:d16a-einion]]"),
    ("The awdl is Einion’s one certain poem. It is long, and it works through all twelve of the awdl metres that his grammar describes, a master showing how each metre should sound.[[cite:pt1221a-cawcs-einion]]",
     "Yr awdl yw unig gerdd sicr Einion. Mae’n hir, ac mae’n gweithio drwy bob un o’r deuddeg mesur awdl a ddisgrifia ei ramadeg, meistr yn dangos sut y dylai pob mesur swnio.[[cite:pt1221a-cawcs-einion]]"),
    ("## Sir Rhys ap Gruffudd", "## Syr Rhys ap Gruffudd"),
    ("Einion’s patron was of the line of Ednyfed Fychan, the steward of Llywelyn the Great, and the Dictionary of Welsh Biography counts him, with Sir Gruffudd Llwyd, among the outstanding men of the Welsh official class of his day.[[cite:d16a-einion,d16a-goro]]",
     "Roedd noddwr Einion o linach Ednyfed Fychan, distain Llywelyn Fawr, ac mae’r Bywgraffiadur yn ei gyfrif, gyda Syr Gruffudd Llwyd, ymhlith gwŷr amlycaf dosbarth swyddogion Cymreig ei ddydd.[[cite:d16a-einion,d16a-goro]]"),
    ("He was the wealthiest and most influential of the native gentry of the fourteenth century, with lands centred on Llansadwrn in Cantref Mawr. In the Scottish wars and then in the French campaigns he raised and led the fighting men of south-west Wales, the most prominent of all the Welsh captains, and he was present at Crécy in 1346.[[cite:f26a-dwb-rhys]]",
     "Ef oedd y cyfoethocaf a’r mwyaf dylanwadol o’r bonedd brodorol yn y bedwaredd ganrif ar ddeg, a’i diroedd yn Llansadwrn yn y Cantref Mawr. Yn rhyfeloedd yr Alban ac wedyn yn ymgyrchoedd Ffrainc ef a godai ac a arweiniai wŷr ymladd de-orllewin Cymru, yr amlycaf o holl gapteiniaid Cymru, a bu’n bresennol yn Crécy yn 1346.[[cite:f26a-dwb-rhys]]"),
    ("He died at Carmarthen on 10 May 1356 and was buried there. Dafydd ap Gwilym, the son of his mother’s cousin, refers to him in a poem, and Iolo Goch sang his elegy, describing the funeral at Carmarthen.[[cite:f26a-dwb-rhys,g46-dwb-iolo]] So the patron of the first grammar of the poets was mourned by one of the great cywydd poets who learned their craft from it.",
     "Bu farw yng Nghaerfyrddin ar 10 Mai 1356 a’i gladdu yno. Mae Dafydd ap Gwilym, mab cefnder i’w fam, yn cyfeirio ato mewn cerdd, a chanodd Iolo Goch ei farwnad, gan ddisgrifio’r angladd yng Nghaerfyrddin.[[cite:f26a-dwb-rhys,g46-dwb-iolo]] Felly galarwyd am noddwr gramadeg cyntaf y beirdd gan un o’r cywyddwyr mawr a ddysgodd eu crefft ohono."),
    ("-> person-ednyfed-fychan.html | Ednyfed Fychan, forefather of Rhys ap Gruffudd", "-> person-ednyfed-fychan.html | Ednyfed Fychan, hynafiad Rhys ap Gruffudd"),
    ("-> person-gruffudd-llwyd.html | Sir Gruffudd Llwyd", "-> person-gruffudd-llwyd.html | Syr Gruffudd Llwyd"),
    ("-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym", "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym"),
    ("-> person-iolo-goch.html | Iolo Goch, who mourned Sir Rhys", "-> person-iolo-goch.html | Iolo Goch, a alarodd am Syr Rhys"),
    ("## The Twenty-Four Metres at Carmarthen", "## Y Pedwar Mesur ar Hugain yng Nghaerfyrddin"),
    ("The craft that Einion set down lasted. At the Carmarthen eisteddfod of 1451 Dafydd ab Edmwnd won the silver chair, in the presence of Gruffudd ap Nicolas, for his ordering of Welsh prosody, and he devised two intricate new metres of his own, Cadwynfyr and Gorchest y Beirdd.[[cite:gl-edmwnd-dwb]] The twenty-four metres he set in order were the old measures of Einion’s grammar.[[cite:pt1224q-dosparth-mesur]]",
     "Parhaodd y grefft a osododd Einion ar glawr. Yn eisteddfod Caerfyrddin yn 1451 enillodd Dafydd ab Edmwnd y gadair arian, yng ngŵydd Gruffudd ap Nicolas, am ei drefn ar gerdd dafod, a dyfeisiodd ddau fesur newydd cywrain ei hun, y Gadwynfyr a Gorchest y Beirdd.[[cite:gl-edmwnd-dwb]] Hen fesurau gramadeg Einion oedd y pedwar mesur ar hugain a drefnodd.[[cite:pt1224q-dosparth-mesur]]"),
    ("-> person-dafydd-ab-edmwnd.html | Dafydd ab Edmwnd and the Carmarthen eisteddfod", "-> person-dafydd-ab-edmwnd.html | Dafydd ab Edmwnd ac eisteddfod Caerfyrddin"),
    ("## The Grammar in Print", "## Y Gramadeg mewn Print"),
    ("The twentieth century brought the grammar into print in full. G. J. Williams and E. J. Jones collected and edited its early versions as Gramadegau’r Penceirddiaid in 1934, and in 1997 R. Geraint Gruffydd and Rhiannon Ifans brought out the work of Einion Offeiriad and Dafydd Ddu of Hiraddug together.[[cite:pt1224q-ol-gramadegau,pt1221a-cawcs-einion]]",
     "Daeth yr ugeinfed ganrif â’r gramadeg i brint yn llawn. Casglodd a golygodd G. J. Williams ac E. J. Jones ei fersiynau cynnar fel Gramadegau’r Penceirddiaid yn 1934, ac yn 1997 cyhoeddodd R. Geraint Gruffydd a Rhiannon Ifans waith Einion Offeiriad a Dafydd Ddu o Hiraddug ynghyd.[[cite:pt1224q-ol-gramadegau,pt1221a-cawcs-einion]]"),
    ("Sir Ifor Williams came to Einion by way of Dafydd ap Gwilym. His search for Dafydd’s kinsman and friend, Sir Rhys ap Gruffudd, led him to Einion Offeiriad, the poet who sang Sir Rhys’s praise and wrote the first treatise on Welsh grammar and the art of verse.[[cite:f9c-dwb-ifor]]",
     "Daeth Syr Ifor Williams at Einion drwy Ddafydd ap Gwilym. Arweiniodd ei chwilio am Syr Rhys ap Gruffudd, câr a chyfaill Dafydd, ef at Einion Offeiriad, y bardd a ganodd fawl Syr Rhys ac a ysgrifennodd y traethawd cyntaf ar ramadeg a cherdd dafod y Gymraeg.[[cite:f9c-dwb-ifor]]"),
    ("-> person-ifor-williams.html | Sir Ifor Williams", "-> person-ifor-williams.html | Syr Ifor Williams"),
    ("## The First Teacher of the Strict Metres", "## Athro Cyntaf y Mesurau Caeth"),
    ("Einion Offeiriad stands at the head of the written tradition of Welsh strict-metre poetry. A priest of Gwynedd, he praised Rhys ap Gruffudd, the wealthiest and most influential of the Welsh gentry of his day, in an awdl that sounds every metre his grammar teaches, and the grammar he made, copied into the Red Book of Hergest and set in order again at Carmarthen, became the book from which the poets of Wales learned their craft. The twenty-four metres it sets out are the measures in which the poets of the gentry sang for centuries, and the poets of the eisteddfod still sing in them.[[cite:d16a-einion,pt1221a-cawcs-einion,wt-rep-red,pt1224q-dosparth-mesur]]",
     "Saif Einion Offeiriad ar ben traddodiad ysgrifenedig cerdd dafod y Gymraeg. Offeiriad o Wynedd ydoedd, a folodd Rys ap Gruffudd, y cyfoethocaf a’r mwyaf dylanwadol o fonedd Cymru yn ei ddydd, mewn awdl sy’n seinio pob mesur a ddysga ei ramadeg, a daeth y gramadeg a luniodd, a gopïwyd i Lyfr Coch Hergest ac a drefnwyd eto yng Nghaerfyrddin, yn llyfr y dysgodd beirdd Cymru eu crefft ohono. Y pedwar mesur ar hugain a osodir ynddo yw’r mesurau y canodd beirdd yr uchelwyr ynddynt am ganrifoedd, ac mae beirdd yr eisteddfod yn dal i ganu ynddynt.[[cite:d16a-einion,pt1221a-cawcs-einion,wt-rep-red,pt1224q-dosparth-mesur]]"),
]

LONG["einion-offeiriad"] = dict(
    refs=[DWB, GUIDE, NLW],
    en=[a for a, b in _EIN], cy=[b for a, b in _EIN],
)
