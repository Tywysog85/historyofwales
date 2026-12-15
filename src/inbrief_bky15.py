# -*- coding: utf-8 -*-
"""In Brief summaries, batch bky15 (15 December 2026, helper y): five long reads from the journal Brycheiniog
(Gwenllian Morgan, Evan Jones of Tŷ'n-y-pant, Brecon's Priory Woollen Mill, Meredith Jones the mapmaker, Deiniol
Williams) and the person page Thomas Coke grown in src/five_ten_bky15.py."""

BRIEF = {
    "story-gwenllian-morgan.html": dict(
        en="Gwenllian Morgan (1852–1939), born at Defynnog and known in Brecon as ‘Miss Philip Morgan’, was the first woman elected to a borough council in Wales, in 1907, and on 8 November 1910 became Mayor of Brecon, the first woman mayor in Wales. She served the Poor Law and the schools of Brecon, and with the American poet Louise Imogen Guiney spent decades on the life and works of Henry Vaughan, the Silurist.",
        cy="Gwenllian Morgan (1852–1939), a aned yn Nefynnog ac a adwaenid yn Aberhonddu fel ‘Miss Philip Morgan’, oedd y fenyw gyntaf a etholwyd i gyngor bwrdeistref yng Nghymru, yn 1907, ac ar 8 Tachwedd 1910 daeth yn Faer Aberhonddu, y faer fenywaidd gyntaf yng Nghymru. Gwasanaethodd Ddeddf y Tlodion ac ysgolion Aberhonddu, a chyda’r bardd Americanaidd Louise Imogen Guiney treuliodd ddegawdau ar fywyd a gwaith Henry Vaughan, y Silurydd.",
        about=dict(jobTitle="Mayor of Brecon and antiquary", alternateName=["Miss Philip Morgan", "Gwenllian Elizabeth Fanny Morgan"],
                   homeLocation=["Brecon", "Defynnog"],
                   events=[("Elected to Brecon borough council", "1907", "Brecon"),
                           ("Chosen Mayor of Brecon", "1910-11-08", "Brecon"),
                           ("Died", "1939", "Brecon")])),
    "story-evan-jones-tyn-y-pant.html": dict(
        en="Evan Jones (1850–1928) of Tŷ’n-y-pant, Llanwrtyd, was a farmer with little schooling who became the great collector of the history of Buellt: its old houses, chapels, inscribed stones, place-names, folk tales and the speech of its people, in some 300,000 words of Cymraeg. Herbert Hughes tells his story in Brycheiniog (2010), from the papers now at St Fagans and the library he built, later given to the National Library.",
        cy="Ffermwr heb fawr o ysgol oedd Evan Jones (1850–1928), Tŷ’n-y-pant, Llanwrtyd, a ddaeth yn gasglwr mawr hanes Buallt: ei hen dai, ei chapeli, ei cherrig arysgrifedig, ei henwau lleoedd, ei chwedlau gwerin ac iaith ei phobl, mewn rhyw 300,000 o eiriau Cymraeg. Mae Herbert Hughes yn adrodd ei hanes yn Brycheiniog (2010), o’r papurau sydd bellach yn Sain Ffagan a’r llyfrgell a gasglodd, a roddwyd wedyn i’r Llyfrgell Genedlaethol.",
        about=dict(jobTitle="Farmer, antiquary and collector of local history", alternateName=["Evan Jones, Tŷ’n-y-pant", "Ieuan Buallt"],
                   homeLocation=["Llanwrtyd Wells", "Buellt"],
                   events=[("Born", "1850", "Llanwrtyd"), ("Died", "1928", "Llanwrtyd")])),
    "story-brecon-priory-woollen-mill.html": dict(
        en="For four hundred years a mill on the Honddu below Brecon Cathedral fulled and wove the cloth of the town: leased by the prior to Welsh tuckers in 1521, worked by the weavers’ and tuckers’ guilds, carding wool by machine from about 1800, struck by the flood of 1853, and revived from the 1880s by John Williams of Abergwesyn, whose Brecon blankets went round the world. It was sold to the cathedral in 1939, and the Bishop Williamson Garden opened on the site in 1968.",
        cy="Am bedwar can mlynedd bu melin ar yr Honddu islaw Eglwys Gadeiriol Aberhonddu yn pannu ac yn gwehyddu brethyn y dref: fe’i prydleswyd gan y prior i bandwyr Cymreig yn 1521, gweithiwyd hi gan urddau’r gwehyddion a’r pandwyr, cribodd wlân â pheiriant o tua 1800, fe’i trawyd gan lif 1853, ac fe’i hadfywiwyd o’r 1880au gan John Williams o Abergwesyn, yr aeth ei flancedi Aberhonddu dros y byd. Fe’i gwerthwyd i’r eglwys gadeiriol yn 1939, ac agorwyd Gardd yr Esgob Williamson ar y safle yn 1968.",
        about=dict(jobTitle=None, alternateName=["Burges mill", "The Priory Woollen Manufactory", "The Factory, Brecon"],
                   homeLocation=["Brecon"],
                   events=[("Mill leased by the prior of Brecon", "1521", "Brecon"),
                           ("Sold to the Dean and Chapter", "1939-07-27", "Brecon"),
                           ("Bishop Williamson Garden opened", "1968-05-18", "Brecon")])),
    "story-meredith-jones-mapmaker.html": dict(
        en="Meredith Jones of Brecon was the most prolific Breconshire mapmaker of the eighteenth century: almost three hundred signed and dated estate maps from 1743 to 1766, many of them in bound mapbooks for Hugh Edwards, Penpont, Lord Castle Durrow, Penycoed Castle, the Duke of Beaufort’s Usk valley lands and John Bullock Lloyd. His plan of Brecon was printed by Theophilus Jones in 1809. R. J. Silvester tells his story in Brycheiniog (2019).",
        cy="Meredith Jones o Aberhonddu oedd mapiwr mwyaf toreithiog sir Frycheiniog yn y ddeunawfed ganrif: bron i dri chant o fapiau ystad wedi’u llofnodi a’u dyddio rhwng 1743 a 1766, llawer ohonynt mewn llyfrau mapiau rhwymedig i Hugh Edwards, Penpont, yr Arglwydd Castle Durrow, Castell Penycoed, tiroedd Dug Beaufort yn nyffryn Wysg a John Bullock Lloyd. Argraffwyd ei gynllun o Aberhonddu gan Theophilus Jones yn 1809. Mae R. J. Silvester yn adrodd ei hanes yn Brycheiniog (2019).",
        about=dict(jobTitle="Land surveyor and mapmaker", alternateName=["Meredith Jones of Brecon"],
                   homeLocation=["Brecon"],
                   events=[("First dated survey, Moor Court", "1743", "Pembridge"),
                           ("Penpont estate mapbook", "1744", "Penpont"),
                           ("Survey for the Duke of Beaufort", "1760", "Crickhowell"),
                           ("Last known survey", "1766", "Lyonshall")])),
    "story-deiniol-williams.html": dict(
        en="Deiniol Williams (1906–1974), born at Betws Garmon below Yr Wyddfa, was Chief Education Officer of Breconshire from 1948 to 1972. He gave the county its first Welsh-medium school, Ysgol Gymraeg Ynyscedwyn, the Pageant of Breconshire (1958), Atlas Brycheiniog (1960) for every school, and Coleg Howell Harris (1965), and was joint editorial secretary of the journal Brycheiniog from its founding in 1955.",
        cy="Deiniol Williams (1906–1974), a aned ym Metws Garmon islaw’r Wyddfa, oedd Prif Swyddog Addysg Brycheiniog o 1948 hyd 1972. Rhoddodd i’r sir ei hysgol Gymraeg gyntaf, Ysgol Gymraeg Ynyscedwyn, Pasiant Brycheiniog (1958), Atlas Brycheiniog (1960) i bob ysgol, a Choleg Howell Harris (1965), a bu’n gyd-ysgrifennydd golygyddol y cylchgrawn Brycheiniog o’i sefydlu yn 1955.",
        about=dict(jobTitle="Chief Education Officer of Breconshire", alternateName=["Deiniol Gwyrfai Williams"],
                   homeLocation=["Brecon", "Betws Garmon"],
                   events=[("Born", "1906-06-20", "Betws Garmon"),
                           ("Became Chief Education Officer", "1948", "Brecon"),
                           ("Atlas Brycheiniog launched", "1960", "Brecon"),
                           ("Coleg Howell Harris opened", "1965", "Brecon"),
                           ("Died", "1974-01-10", "Talgarth")])),
    "person-thomas-coke.html": dict(
        en="Thomas Coke (1747–1814) of Brecon, bailiff of the town at 23, Doctor of Civil Law of Jesus College, Oxford, became John Wesley’s right-hand man, drew up the Deed of Declaration, was made the first Methodist superintendent (bishop) in America in 1784, and from Christmas Day 1786 in Antigua founded the Methodist missions of the West Indies. He died at sea in 1814 on his way to found a mission in India.",
        cy="Daeth Thomas Coke (1747–1814) o Aberhonddu, beili’r dref yn 23 oed a Doethur yn y Gyfraith Sifil o Goleg Iesu, Rhydychen, yn llaw dde John Wesley, lluniodd y Deed of Declaration, fe’i gwnaed yn arolygwr (esgob) Methodistaidd cyntaf America yn 1784, ac o ddydd Nadolig 1786 yn Antigua sefydlodd genadaethau Methodistaidd India’r Gorllewin. Bu farw ar y môr yn 1814 ar ei ffordd i sefydlu cenhadaeth yn India.",
        about=dict(jobTitle="Methodist leader and founder of Methodist missions", alternateName=["Dr Coke", "Thomas Coke of Brecon"],
                   homeLocation=["Brecon"],
                   events=[("Born", "1747", "Brecon"),
                           ("Bailiff of Brecon", "1770", "Brecon"),
                           ("Christmas Conference", "1784", "Baltimore"),
                           ("Landed in Antigua", "1786-12-25", "Antigua"),
                           ("Died at sea", "1814", "Indian Ocean")])),
}
