# More famous Welsh people, part R (3 December 2026): four people of the age of revival from the Dictionary of Welsh
# Biography research of _research/day5/ (a page for every important Dictionary person the site lacks): Thomas Johnes
# of Hafod, Thomas Coke of Brecon, John Elias of Anglesey and Jac Glan-y-gors. Their five-minute pages are in
# src/person_long_tudor_k.py (ages12 moves them to the right age by date).
# Same format and house voice as people2a.py (EDITORIAL.md: proud, nothing negative about Welsh figures).
from people2a import P

PEOPLE = [
 P("thomas-johnes", "tudor", "1748–1816", "Thomas Johnes of Hafod", "Thomas Johnes o’r Hafod", "Maker of Hafod", "Creawdwr yr Hafod", "", "learning",
   "Landowner and man of letters who made his estate of Hafod in the Ystwyth valley one of the finest Picturesque landscapes in Europe, planted its hills with trees, and printed his translations of the French chronicles at his own press there.",
   "Tirfeddiannwr a llenor a wnaeth ei ystad yn yr Hafod yn nyffryn Ystwyth yn un o dirweddau Pictiwrésg gorau Ewrop, a blannodd ei bryniau â choed, ac a argraffodd ei gyfieithiadau o’r croniclau Ffrangeg ar ei wasg ei hun yno.",
   ["Thomas Johnes was born at Ludlow in 1748, of the family of Abermarlais. He sat in Parliament for Cardigan, Radnorshire and Cardiganshire for over forty years and was lord lieutenant of Cardiganshire. In 1783 he settled at Hafod near Cwmystwyth.",
    "There he laid out gardens and walks, planted trees by the million and tried new crops and breeds, and won the medal of the Royal Society of Arts five times. His press at Hafod printed his translations of Froissart and other French chroniclers. He died in 1816."],
   ["Ganed Thomas Johnes yn Llwydlo yn 1748, o deulu Abermarlais. Bu’n aelod seneddol dros Aberteifi, sir Faesyfed a Cheredigion am dros ddeugain mlynedd ac yn arglwydd raglaw Ceredigion. Yn 1783 ymsefydlodd yn yr Hafod ger Cwmystwyth.",
    "Yno lluniodd erddi a llwybrau, plannodd goed wrth y miliwn a rhoi cynnig ar gnydau a bridiau newydd, ac enillodd fedal y Royal Society of Arts bum gwaith. Argraffodd ei wasg yn yr Hafod ei gyfieithiadau o Froissart a chroniclwyr Ffrengig eraill. Bu farw yn 1816."]),
 P("thomas-coke", "tudor", "1747–1814", "Thomas Coke", "Thomas Coke", "Father of Methodist missions", "Tad y cenadaethau Methodistaidd", "", "faith",
   "Brecon apothecary’s son who became John Wesley’s chief lieutenant, superintendent of the Methodist Episcopal Church of America and father of Methodist missions, and who sent the first Cymraeg-speaking Wesleyan preachers to north Wales in 1800.",
   "Mab i apothecari o Aberhonddu a ddaeth yn brif gynorthwywr John Wesley, yn arolygwr Eglwys Fethodistaidd Esgobol America ac yn dad y cenadaethau Methodistaidd, ac a anfonodd y pregethwyr Wesleaidd Cymraeg cyntaf i ogledd Cymru yn 1800.",
   ["Thomas Coke was born at Brecon in 1747, the son of Bartholomew Coke, apothecary, and went from Christ College, Brecon, to Jesus College, Oxford. A curate in Somerset, he joined the Methodists in 1777 and became John Wesley’s chief lieutenant.",
    "He was superintendent of the Methodist Episcopal Church of America and the father of Methodist missions. In 1800 his pleading sent two Cymraeg-speaking preachers to Ruthin, the start of Welsh Wesleyan Methodism. He died at sea in 1814 on his way to India."],
   ["Ganed Thomas Coke yn Aberhonddu yn 1747, yn fab i Bartholomew Coke, apothecari, ac aeth o Goleg Crist, Aberhonddu, i Goleg Iesu, Rhydychen. Yn gurad yng Ngwlad yr Haf, ymunodd â’r Methodistiaid yn 1777 a daeth yn brif gynorthwywr John Wesley.",
    "Bu’n arolygwr Eglwys Fethodistaidd Esgobol America ac yn dad y cenadaethau Methodistaidd. Yn 1800 anfonodd ei ymbil ddau bregethwr Cymraeg i Ruthun, dechrau Wesleaeth Gymreig. Bu farw ar y môr yn 1814 ar ei ffordd i’r India."]),
 P("john-elias", "tudor", "1774–1841", "John Elias", "John Elias", "Preacher of Anglesey", "Pregethwr Môn", "", "faith",
   "Calvinistic Methodist minister from Abererch in Llŷn, the most popular and powerful preacher of his age in Wales, who helped shape the Confession of Faith of 1823 and lived and preached for over forty years in Anglesey.",
   "Gweinidog gyda’r Methodistiaid Calfinaidd o Abererch yn Llŷn, y pregethwr mwyaf poblogaidd a nerthol yn ei ddydd yng Nghymru, a helpodd i lunio Cyffes Ffydd 1823 ac a fu’n byw ac yn pregethu am dros ddeugain mlynedd ym Môn.",
   ["John Elias was christened at Abererch, near Pwllheli, in 1774 and took the name of the grandfather who raised him. He began to preach at Christmas 1794, settled at Llanfechell in Anglesey on his marriage in 1799, and was ordained in 1811, at the first ordination of his connexion.",
    "He was the most popular and powerful preacher of his age in Wales, a leader in the Confession of Faith of 1823 and a keen friend of the Bible Society. He encouraged Lewis Edwards’s school at Bala, and died at Llangefni in 1841."],
   ["Bedyddiwyd John Elias yn Abererch, ger Pwllheli, yn 1774 a chymerodd enw’r taid a’i magodd. Dechreuodd bregethu Nadolig 1794, ymgartrefodd yn Llanfechell ym Môn ar ei briodas yn 1799, a’i ordeinio yn 1811, yng ngwasanaeth ordeinio cyntaf ei gyfundeb.",
    "Ef oedd y pregethwr mwyaf poblogaidd a nerthol yn ei ddydd yng Nghymru, yn arweinydd wrth lunio Cyffes Ffydd 1823 ac yn gyfaill brwd i Gymdeithas y Beiblau. Cefnogodd ysgol Lewis Edwards yn y Bala, a bu farw yn Llangefni yn 1841."]),
 P("jac-glan-y-gors", "tudor", "1766–1821", "Jac Glan-y-gors", "Jac Glan-y-gors", "Satirical poet of the London Welsh", "Dychanfardd Cymry Llundain", "", "words",
   "John Jones of Glan-y-gors, Cerrigydrudion, the satirical poet who kept taverns in London, stood for the rights of man in Seren tan Gwmmwl and Toriad y Dydd, and helped found the Cymreigyddion and revive the Cymmrodorion.",
   "John Jones o Lan-y-gors, Cerrigydrudion, y dychanfardd a gadwai dafarnau yn Llundain, a safodd dros hawliau dyn yn Seren tan Gwmmwl a Thoriad y Dydd, ac a helpodd i sefydlu’r Cymreigyddion ac ailgodi’r Cymmrodorion.",
   ["John Jones was born at Glan-y-gors in the parish of Cerrigydrudion in 1766 and went to London in 1789, where he kept the Canterbury Arms in Southwark and later the King’s Head in Ludgate Street. He was secretary, vice-president and bard of the Gwyneddigion.",
    "A follower of Tom Paine on the rights of man, he set out his views in Seren tan Gwmmwl (1795) and Toriad y Dydd (1797). He helped found the Cymreigyddion in 1795 and revive the Cymmrodorion in 1820, and died in 1821. His satires are still quoted."],
   ["Ganed John Jones yng Nglan-y-gors ym mhlwyf Cerrigydrudion yn 1766 ac aeth i Lundain yn 1789, lle cadwodd y Canterbury Arms yn Southwark ac wedyn y King’s Head yn Ludgate Street. Bu’n ysgrifennydd, yn is-lywydd ac yn fardd i’r Gwyneddigion.",
    "Yn ddilynwr i Tom Paine ar hawliau dyn, gosododd ei syniadau allan yn Seren tan Gwmmwl (1795) a Toriad y Dydd (1797). Helpodd i sefydlu’r Cymreigyddion yn 1795 ac ailgodi’r Cymmrodorion yn 1820, a bu farw yn 1821. Dyfynnir ei ddychangerddi o hyd."]),
]
