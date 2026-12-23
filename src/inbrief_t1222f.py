# -*- coding: utf-8 -*-
"""In Brief boxes for three town pages grown to ten minutes on 22 December 2026 (batch t1222f): Greenfield,
Briton Ferry and Ferndale. Every fact agrees with the woven text in src/woven_t1222f.py. (Ferndale also has an older box
in src/inbrief_top1.py; this file sorts first, so this fuller box is the one shown.)"""

BRIEF = {
    "town-greenfield.html": dict(
        en="Greenfield, Maes-glas, ‘the green field’, lies where the stream from St Winefride’s Well runs down to the Dee, beside Basingwerk Abbey, founded in 1131. Owain Gwynedd fought here in 1150 and 1157, and in 1165 his men destroyed the castle beside the abbey. The poet Gutun Owain stayed at Basingwerk Abbey and wrote part of the Black Book of Basingwerk. From the 1700s the stream drove copper mills, where Thomas Williams, the Copper King, made goods from Parys Mountain copper, and cotton mills from 1777.",
        cy="Saif Maes-glas, ‘y maes glas’, lle mae’r nant o Ffynnon Wenffrewi’n rhedeg i lawr i’r Ddyfrdwy, wrth Abaty Dinas Basing, a sefydlwyd yn 1131. Ymladdodd Owain Gwynedd yma yn 1150 a 1157, ac yn 1165 dinistriodd ei wŷr y castell wrth yr abaty. Arhosodd y bardd Gutun Owain yn Abaty Dinas Basing ac ysgrifennodd ran o Lyfr Du Basing. O’r 1700au gyrrai’r nant felinau copr, lle gwnâi Thomas Williams, Brenin y Copr, nwyddau o gopr Mynydd Parys, a melinau cotwm o 1777.",
        about=dict(jobTitle=None, events=[("Basingwerk Abbey founded", "1131", "Greenfield"), ("Owain Gwynedd’s men destroy Basingwerk castle", "1165", "Greenfield"), ("Cotton spinning begins in the valley", "1777", "Greenfield")],
                   alternateName=["Maes-glas"], homeLocation=None)),
    "town-briton-ferry.html": dict(
        en="Briton Ferry, Llansawel, ‘the church of Sawyl’, grew at the old ferry over the River Neath, where Gerald of Wales was carried across in 1188 and where Morgan ap Caradog is said to have raised a tower against the Normans. Its estate belonged to the Mansels and later to the Earls of Jersey. Brunel’s dock, the only one he designed in Wales, opened in 1861, and its ironworks, begun in 1847, was the heart of tinplate and steel works until its last furnace was blown out in 1958.",
        cy="Tyfodd Llansawel, ‘eglwys Sawyl’, wrth yr hen fferi dros afon Nedd, lle cludwyd Gerallt Gymro drosodd yn 1188 ac y dywedir i Forgan ap Caradog godi tŵr yn erbyn y Normaniaid. Roedd ei stad yn eiddo i’r Manseliaid ac yn ddiweddarach i ieirll Jersey. Agorodd doc Brunel, yr unig un a gynlluniodd yng Nghymru, yn 1861, a bu ei gwaith haearn, a ddechreuwyd yn 1847, yn galon i weithfeydd tunplat a dur nes diffodd ei ffwrnais olaf yn 1958.",
        about=dict(jobTitle=None, events=[("Gerald of Wales crosses the Neath", "1188", "Briton Ferry"), ("Brunel’s dock opens", "1861", "Briton Ferry"), ("Last blast furnace blown out", "1958", "Briton Ferry")],
                   alternateName=["Llansawel"], homeLocation=None)),
    "town-ferndale.html": dict(
        en="Ferndale, Glynrhedynog, ‘the glen of ferns’, in the Rhondda Fach, grew round the pits of David Davis of Hirwaun, who began sinking in 1857; in 1862 the Four Feet seam was struck 278 yards down and the first steam coal went to Cardiff. Explosions in 1867 and 1869 killed 231 men and boys, remembered by a memorial of 1988. Trerhondda of 1867 is the oldest surviving chapel building in the Rhondda Fach, the colliery closed in 1959, and the actor Sir Stanley Baker was born here in 1928.",
        cy="Tyfodd Glynrhedynog, ‘glyn y rhedyn’, yn y Rhondda Fach, o gwmpas pyllau David Davis o Hirwaun, a ddechreuodd suddo yn 1857; yn 1862 trawyd gwythïen y Pedair Troedfedd 278 llath i lawr ac aeth y glo ager cyntaf i Gaerdydd. Lladdodd ffrwydradau yn 1867 a 1869 231 o ddynion a bechgyn, a gofir gan gofeb o 1988. Trerhondda (1867) yw’r adeilad capel hynaf sydd wedi goroesi yn y Rhondda Fach, caeodd y lofa yn 1959, a ganed yr actor Syr Stanley Baker yma yn 1928.",
        about=dict(jobTitle=None, events=[("Sinking of the first Ferndale pit begins", "1857", "Ferndale"), ("Four Feet seam struck; first steam coal to Cardiff", "1862", "Ferndale"), ("Ferndale No. 1 pit explosion", "1867-11-08", "Ferndale"), ("Ferndale colliery closed", "1959", "Ferndale")],
                   alternateName=["Glynrhedynog"], homeLocation=None)),
}
