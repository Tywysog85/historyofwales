# -*- coding: utf-8 -*-
"""In Brief boxes for three pages grown to ten minutes on 24 December 2026 (batch vis24b, src/woven_vis24b.py):
Sir Thomas Lewis, Gruffudd ap Madog and Owain Brogyntyn. Every fact is from the woven pages and their sources.
Note: src/inbrief_dd14a.py already holds boxes for person-gruffudd-ap-madog.html and person-owain-brogyntyn.html and
loads first, so those two entries here only show if the dd14a ones are taken out."""

BRIEF = {
    "person-thomas-lewis.html": dict(
        en="Sir Thomas Lewis (1881–1945) was born at Tŷ-nant, Taff’s Well, near Cardiff, and studied at University College, Cardiff, and University College Hospital, London. With Einthoven’s string galvanometer he became one of the first doctors to read the heart with the electrocardiograph, and in 1909 he showed that auricular fibrillation caused the ‘irregular irregularity’ of the pulse. He founded the journal Heart, studied the soldier’s heart in the First World War, became the first full-time clinical researcher of the Medical Research Committee in 1916, and described the triple response of the skin. He fought for clinical science, the study of disease in living patients. Knighted in 1921, he won the Royal Society’s Copley Medal in 1941 and is buried at Llangasty Tal-y-llyn, by Llangorse Lake.",
        cy="Ganed Syr Thomas Lewis (1881–1945) yn Nhŷ-nant, Ffynnon Taf, ger Caerdydd, ac astudiodd yng Ngholeg y Brifysgol, Caerdydd, ac Ysbyty Coleg y Brifysgol, Llundain. Gyda galfanomedr llinyn Einthoven daeth yn un o’r meddygon cyntaf i ddarllen y galon â’r electrocardiograff, ac yn 1909 dangosodd mai ffibriliad yr atria oedd achos ‘afreoleidd-dra afreolaidd’ y pwls. Sefydlodd y cylchgrawn Heart, astudiodd galon y milwr yn y Rhyfel Byd Cyntaf, daeth yn ymchwilydd clinigol llawn amser cyntaf y Pwyllgor Ymchwil Feddygol yn 1916, a disgrifiodd ymateb triphlyg y croen. Ymladdodd dros wyddor glinigol, astudio afiechyd mewn cleifion byw. Fe’i hurddwyd yn farchog yn 1921, enillodd Fedal Copley y Gymdeithas Frenhinol yn 1941, ac mae wedi’i gladdu yn Llangasty Tal-y-llyn, ger Llyn Syfaddan.",
        about=dict(jobTitle="Physician and cardiologist", alternateName=["Thomas Lewis", "Sir Thomas Lewis FRS"],
                   homeLocation=["Taff’s Well", "London"],
                   events=[("Born at Tŷ-nant, Taff’s Well", "1881-12-26", "Taff’s Well"),
                           ("Shows auricular fibrillation causes the irregular pulse", "1909", "London"),
                           ("Becomes the first full-time clinical researcher of the Medical Research Committee", "1916", "London"),
                           ("Knighted", "1921", "London"),
                           ("Awarded the Copley Medal of the Royal Society", "1941", "London"),
                           ("Dies at Rickmansworth; buried at Llangasty Tal-y-llyn", "1945-03-17", "Llangasty Tal-y-llyn")])),
    "person-gruffudd-ap-madog.html": dict(
        en="Gruffudd ap Madog, called Gruffudd Maelor II (died 1269), was lord of Powys Fadog, the northern half of the old kingdom of Powys, from 1236. The eldest son of Madog ap Gruffudd Maelor, founder of Valle Crucis, he ruled the two Maelors on either side of the Dee, married Emma, daughter of Henry Audley, and made Castell Dinas Brân above Llangollen his chief home. In 1257 he joined Llywelyn ap Gruffudd and stood beside him at Diserth in 1263, at Hawarden and Pipton in 1265, and in the years of the Treaty of Montgomery. The poet Llygad Gŵr called him the pillar of Britain. He died on 7 December 1269, was buried at Valle Crucis, and his line came down to Owain Glyndŵr.",
        cy="Roedd Gruffudd ap Madog, a elwir Gruffudd Maelor II (bu farw 1269), yn arglwydd Powys Fadog, hanner gogleddol hen deyrnas Powys, o 1236. Mab hynaf Madog ap Gruffudd Maelor, sylfaenydd Glyn y Groes, rheolai’r ddau Faelor bob ochr i Ddyfrdwy, priododd Emma, merch Henry Audley, a gwnaeth Gastell Dinas Brân uwchben Llangollen yn brif gartref iddo. Yn 1257 ymunodd â Llywelyn ap Gruffudd a safodd wrth ei ochr yn Niserth yn 1263, ym Mhenarlâg ac yn Pipton yn 1265, ac ym mlynyddoedd Cytundeb Trefaldwyn. Galwodd y bardd Llygad Gŵr ef yn bost Prydain. Bu farw ar 7 Rhagfyr 1269, fe’i claddwyd yng Nglyn y Groes, a daeth ei linach i lawr at Owain Glyndŵr.",
        about=dict(jobTitle="Lord of Powys Fadog", alternateName=["Gruffudd Maelor II", "Gruffydd ap Madog", "Lord of Dinas Brân"],
                   homeLocation=["Dinas Brân", "Maelor", "Llangollen"],
                   events=[("Succeeds his father in the two Maelors", "1236", "Powys Fadog"),
                           ("Joins Llywelyn ap Gruffudd", "1257", "Powys Fadog"),
                           ("Named in the Welsh pact with the Scots", "1258-03-18", "Wales"),
                           ("Helps take and destroy Diserth Castle", "1263-08-04", "Diserth"),
                           ("Meets Henry de Montfort at Hawarden with Llywelyn", "1265-01-05", "Hawarden"),
                           ("Dies and is buried at Valle Crucis", "1269-12-07", "Valle Crucis Abbey")])),
    "person-owain-brogyntyn.html": dict(
        en="Owain Brogyntyn (flourished 1160–1188) was a prince of Powys, a son of Madog ap Maredudd, the last king of all Powys. He was brought up at Porkington near Oswestry, the township the Welsh called Brogyntyn, and took his name from it. When Powys was shared after his father’s death in 1160 he became lord of Penllyn and Edeirnion, the lake country of Llyn Tegid and the upper Dee, where the princes of Wales gathered at Corwen in 1165. He kept the friendship of Henry II, gave Gwernhefin and Llyn Tegid to Basingwerk Abbey and was a benefactor of Strata Marcella. His sons and grandsons stood with Dafydd ap Llywelyn in 1245 and with Llywelyn ap Gruffudd in 1258, 1265 and 1277, and held Edeirnion long after.",
        cy="Roedd Owain Brogyntyn (yn ei flodau 1160–1188) yn dywysog ym Mhowys, yn fab i Fadog ap Maredudd, brenin olaf Powys gyfan. Fe’i magwyd ym Mhorkington ger Croesoswallt, y drefgordd a alwai’r Cymry’n Frogyntyn, a chafodd ei enw ohoni. Pan rannwyd Powys wedi marw ei dad yn 1160 daeth yn arglwydd Penllyn ac Edeirnion, gwlad Llyn Tegid a Dyfrdwy uchaf, lle daeth tywysogion Cymru ynghyd yng Nghorwen yn 1165. Cadwodd gyfeillgarwch Harri II, rhoddodd Wernhefin a Llyn Tegid i abaty Dinas Basing ac roedd yn gymwynaswr i Ystrad Marchell. Safodd ei feibion a’i wyrion gyda Dafydd ap Llywelyn yn 1245 a chyda Llywelyn ap Gruffudd yn 1258, 1265 a 1277, a daliasant Edeirnion ymhell wedyn.",
        about=dict(jobTitle="Prince of Powys, lord of Penllyn and Edeirnion", alternateName=["Owain ap Madog", "Oenus de Porchinton"],
                   homeLocation=["Brogyntyn", "Penllyn", "Edeirnion"],
                   events=[("Becomes lord of Penllyn and Edeirnion when Powys is shared", "1160", "Penllyn"),
                           ("The Welsh princes gather at Corwen against Henry II", "1165", "Corwen"),
                           ("Recorded as a royal pensioner of Henry II", "1169", "Shropshire"),
                           ("Still alive, holding lands in Edeirnion and Dinmael", "1188", "Edeirnion")])),
}
