# More famous Welsh people, part ZM (25 December 2026): three Poets of the Princes and a bishop of Bangor from the
# Dictionary of Welsh Biography research of day 15 (_research/day15/): Elidir Sais, son of Gwalchmai; Llygad Gŵr, poet of
# Powys Fadog and of Llywelyn ap Gruffudd; Bleddyn Fardd, who mourned Llywelyn and his brothers; and Anian, bishop of Bangor
# from 1267. Their fuller pages are in src/person_long_medieval_d.py. Same format and house voice as people2a.py
# (EDITORIAL.md: proud, nothing negative about Welsh figures). Era "medieval" (the Age of Princes); every date is a
# "fl." date, so ages12 keeps them in the Age of Princes without STAY_PRINCES.
# Kept apart: Bleddyn Fardd here (fl. 1268–1283) is not the earlier Bleddyn whose elegy Cynddelw sang; Anian of Bangor
# is not Anian, bishop of St Asaph.
from people2a import P

PEOPLE = [
 P("elidir-sais", "medieval", "fl. 1195–1246", "Elidir Sais", "Elidir Sais", "Poet of the princes", "Bardd y tywysogion", "", "words",
   "A son of Gwalchmai ap Meilyr, of the poets of Anglesey, who mourned Rhodri ab Owain and Ednyfed Fychan, made his peace with Llywelyn the Great and was above all a poet to God.",
   "Mab Gwalchmai ap Meilyr, o feirdd Môn, a alarodd am Rodri ab Owain ac Ednyfed Fychan, a ganodd ddadolwch i Lywelyn Fawr ac a fu’n anad dim yn fardd i Dduw.",
   ["Elidir Sais was a son of the court poet Gwalchmai ap Meilyr, and the poet Gwilym Ddu says he came ‘from the wise men of Anglesey’. He mourned Rhodri ab Owain Gwynedd in 1195, held to the cause of Rhodri’s brother Dafydd, and sang a poem of reconciliation to Llywelyn ab Iorwerth.",
    "Most of his poems are songs to God, among them one that grieves for Jerusalem taken by Saladin, and he called himself a poet to God for as long as he lived. His last dated poem is his elegy for Ednyfed Fychan in 1246, and Gwilym Ddu held his work up as a model for poets."],
   ["Roedd Elidir Sais yn fab i’r bardd llys Gwalchmai ap Meilyr, a dywed y bardd Gwilym Ddu ei fod yn ‘ŵr o ddoethion Môn’. Galarodd am Rodri ab Owain Gwynedd yn 1195, safodd gydag achos Dafydd, brawd Rhodri, a chanodd ddadolwch i Lywelyn ab Iorwerth.",
    "Caneuon i Dduw yw’r rhan fwyaf o’i gerddi, yn eu plith un sy’n galaru am Gaersalem a gipiwyd gan Saladin, a galwai ei hun yn fardd i Dduw tra byddai byw. Ei gerdd olaf a ddyddiwyd yw ei farwnad i Ednyfed Fychan yn 1246, a daliodd Gwilym Ddu ei waith yn safon i feirdd."]),
 P("llygad-gwr", "medieval", "fl. 1268", "Llygad Gŵr", "Llygad Gŵr", "Poet of Llywelyn ap Gruffudd", "Bardd Llywelyn ap Gruffudd", "", "words",
   "A poet of Edeirnion who sang to the lords of Powys Fadog and made five awdlau to Llywelyn ap Gruffudd, ‘the true king of Wales’, the most forthright Welsh poetry of nationhood before Glyndŵr.",
   "Bardd o Edeirnion a ganodd i arglwyddi Powys Fadog ac a luniodd bum awdl i Lywelyn ap Gruffudd, ‘gwir Frenin Cymru’, canu cenedlaethol mwyaf eofn y Gymraeg cyn Glyndŵr.",
   ["Llygad Gŵr, whose name means a man’s eye, is linked by the poet Gwilym Ddu with Hendwr in Llandrillo, Edeirnion. He sang to Gruffudd ap Madog of Powys Fadog, to his brother Hywel and to his son Llywelyn, lords who kept the border and stood by Llywelyn ap Gruffudd.",
    "His five awdlau to Llywelyn ap Gruffudd see Wales as one, from Pulford to Kidwelly, give the prince the three crowns of Aberffraw, Dinefwr and Mathrafal, liken him to Arthur and call him ‘the true king of Wales’. His poems are kept in the Hendregadredd Manuscript."],
   ["Mae Gwilym Ddu yn cysylltu Llygad Gŵr â Hendwr yn Llandrillo, Edeirnion. Canodd i Ruffudd ap Madog o Bowys Fadog, i’w frawd Hywel ac i’w fab Llywelyn, arglwyddi a gadwai’r ffin ac a safai gyda Llywelyn ap Gruffudd.",
    "Mae ei bum awdl i Lywelyn ap Gruffudd yn gweld Cymru’n un, o Hwlffordd i Gydweli, yn rhoi i’r tywysog dair taleith Aberffraw, Dinefwr a Mathrafal, yn ei gymharu ag Arthur ac yn ei alw’n ‘wir Frenin Cymru’. Cedwir ei gerddi yn Llawysgrif Hendregadredd."]),
 P("bleddyn-fardd", "medieval", "fl. 1268–1283", "Bleddyn Fardd", "Bleddyn Fardd", "Poet of the princes", "Bardd y tywysogion", "", "words",
   "One of the last Poets of the Princes, who mourned Goronwy ab Ednyfed, Dafydd Benfras and the three sons of Gruffudd, and sang of Llywelyn ap Gruffudd: ‘a man who was killed for us’.",
   "Un o Feirdd olaf y Tywysogion, a alarodd am Oronwy ab Ednyfed, Dafydd Benfras a thri mab Gruffudd, ac a ganodd am Lywelyn ap Gruffudd: ‘Gwr a las drosom’.",
   ["Bleddyn Fardd sang chiefly to the sons of Gruffudd ap Llywelyn and the lords of Gwynedd, with one ode to Rhys ap Maredudd of Dryslwyn. His earliest dated poem is his elegy for Goronwy ab Ednyfed in 1268, and he mourned his fellow poet Dafydd Benfras.",
    "After Llywelyn ap Gruffudd was betrayed and killed near Builth in December 1282, Bleddyn sang his elegy, and in 1283 he mourned Dafydd and the three brothers together. Thirteen of his odes, and his own deathbed poem, are kept in the Hendregadredd Manuscript."],
   ["Canai Bleddyn Fardd yn arbennig i feibion Gruffudd ap Llywelyn ac i uchelwyr Gwynedd, gydag un awdl i Rys ap Maredudd o’r Dryslwyn. Ei gerdd gynharaf a ddyddiwyd yw ei farwnad i Oronwy ab Ednyfed yn 1268, a galarodd am ei gyd-fardd Dafydd Benfras.",
    "Wedi i Lywelyn ap Gruffudd gael ei fradychu a’i ladd ger Buallt ym mis Rhagfyr 1282, canodd Bleddyn ei farwnad, ac yn 1283 galarodd am Ddafydd a’r tri brawd ynghyd. Cedwir 13 o’i awdlau, a’i farwysgafn ei hun, yn Llawysgrif Hendregadredd."]),
 P("anian-bishop-of-bangor", "medieval", "fl. 1267–1305", "Anian, Bishop of Bangor", "Anian, Esgob Bangor", "Bishop of Bangor and confessor of Llywelyn ap Gruffudd", "Esgob Bangor a chyffeswr Llywelyn ap Gruffudd", "", "faith",
   "Archdeacon of Anglesey, bishop of Bangor from 1267, confessor and arbiter of Llywelyn ap Gruffudd, who held his synod in 1291 and whose Pontifical is still a treasure of the cathedral.",
   "Archddiacon Môn, esgob Bangor o 1267, cyffeswr a chymrodeddwr Llywelyn ap Gruffudd, a gynhaliodd ei synod yn 1291 ac y mae ei Pontifical yn drysor yr eglwys gadeiriol o hyd.",
   ["Master Anian, archdeacon of Anglesey, was chosen bishop of Bangor in 1267 and consecrated at Canterbury. He was confessor to Llywelyn ap Gruffudd, Prince of Wales, his arbiter with the earl of Gloucester in 1268, and a peacemaker between the prince and his brothers.",
    "In the wars of 1277 and 1282 he went to the king’s side, and after 1283 he brought his church through the new order. He held a synod in 1291, began to rebuild the cathedral, saw the see gain the land for Bangor House in London, and is last heard of in May 1305."],
   ["Dewiswyd Meistr Anian, archddiacon Môn, yn esgob Bangor yn 1267 a’i gysegru yng Nghaergaint. Bu’n gyffeswr i Lywelyn ap Gruffudd, Tywysog Cymru, yn gymrodeddwr iddo gydag iarll Gloucester yn 1268, ac yn gymodwr rhwng y tywysog a’i frodyr.",
    "Yn rhyfeloedd 1277 a 1282 aeth at y brenin, ac wedi 1283 dygodd ei eglwys drwy’r drefn newydd. Cynhaliodd synod yn 1291, dechreuodd ailgodi’r eglwys gadeiriol, gwelodd yr esgobaeth yn cael tir Bangor House yn Llundain, ac ni chlywir sôn amdano wedi mis Mai 1305."]),
]
