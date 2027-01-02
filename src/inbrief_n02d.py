# -*- coding: utf-8 -*-
"""In Brief boxes for the pages grown to ten minutes in batch n02d (2 January 2027): Aberyscir Castle, Aberffraw
(moved here from src/inbrief_sf21a.py and brought up to date), Ystrad Peithyll, 1116, and Y Dalar Hir, 1648
(src/woven_n02d.py). Every fact is from the woven page and its sources."""

BRIEF = {
    "place-aberyscir-castle.html": dict(
        en="Aberyscir Castle is an earthen motte and ditch with a stretch of medieval wall, on a spur where the Yscir runs into the Usk, about 3½ miles west-north-west of Brecon and across the river from the Roman fort of Y Gaer. Bernard of Neufmarché gave the manor to his knight Sir Hugh Surdwal, whose family became so Welsh that it gave Wales the heraldic bard Hywel Swrdwal and his son Ieuan. Beside it stands the church of Cynidr, a grandson of Brychan, rebuilt in 1860 by Charles Buckeridge.",
        cy="Tomen bridd a ffos â darn o fur canoloesol yw Castell Aberysgir, ar drwyn o dir lle mae Ysgir yn llifo i Wysg, tua 3½ milltir i’r gorllewin-gogledd-orllewin o Aberhonddu a thros yr afon o gaer Rufeinig Y Gaer. Rhoddodd Bernard de Neufmarché y faenor i’w farchog Syr Hugh Surdwal, a daeth ei deulu mor Gymreig nes rhoi i Gymru y bardd herodrol Hywel Swrdwal a’i fab Ieuan. Wrth ei hymyl saif eglwys Cynidr, ŵyr i Frychan, a ailgodwyd yn 1860 gan Charles Buckeridge.",
        about=dict(jobTitle=None,
                   events=[("Llywelyn ab Iorwerth threatens Brecon", "1217", "Brecon"),
                           ("Aberyscir church named in the St Davids register", "1400", "Aberyscir"),
                           ("Aberyscir church rebuilt by Charles Buckeridge", "1860", "Aberyscir")],
                   alternateName=["Castell Aberysgir", "Aberyscir motte"], homeLocation=None)),
    "place-aberffraw.html": dict(
        en="Aberffraw, at the mouth of the Ffraw on the west coast of Anglesey, was the chief royal court of Gwynedd and gave its name to the House of Aberffraw, the line of Rhodri Mawr. It was already the royal seat when Merfyn Frych took the throne in 825. Meilyr Brydydd and his son Gwalchmai sang there for Gruffudd ap Cynan and Owain Gwynedd, and from 1230 Llywelyn ab Iorwerth styled himself prince of Aberffraw and lord of Snowdon. The court was partly taken apart in 1317; St Beuno’s Church keeps a twelfth-century arch from the first church there.",
        cy="Aberffraw, wrth aber afon Ffraw ar arfordir gorllewinol Môn, oedd prif lys brenhinol Gwynedd, a rhoes ei enw i Linach Aberffraw, llinach Rhodri Mawr. Roedd eisoes yn sedd frenhinol pan ddaeth Merfyn Frych i’r orsedd yn 825. Canodd Meilyr Brydydd a’i fab Gwalchmai yno i Ruffudd ap Cynan ac Owain Gwynedd, ac o 1230 galwodd Llywelyn ab Iorwerth ei hun yn dywysog Aberffraw ac arglwydd Eryri. Datgymalwyd y llys yn rhannol yn 1317; mae eglwys Beuno yn cadw bwa o’r ddeuddegfed ganrif o’r eglwys gyntaf yno.",
        about=dict(jobTitle=None,
                   events=[("Merfyn Frych takes the throne of Gwynedd", "0825", "Aberffraw"),
                           ("Llywelyn styles himself prince of Aberffraw", "1230", "Aberffraw"),
                           ("The court partly taken apart", "1317", "Aberffraw")],
                   alternateName=None, homeLocation=None)),
    "battle-ystrad-peithyll.html": dict(
        en="In 1116 Gruffudd ap Rhys, heir of Rhys ap Tewdwr, came home from exile in Ireland and led the great rising of the south against the Norman castles, from Narberth and Llandovery to Swansea and Carmarthen. The men of Ceredigion rose with him, and in Penweddig they stormed and burned the castle that Razo, steward of Gilbert fitz Richard, held in Ystrad Peithyll, before the attack on Aberystwyth. The king could not take him; he won land in Caeo, rose again in 1136 and died in 1137, father of the Lord Rhys.",
        cy="Yn 1116 daeth Gruffudd ap Rhys, etifedd Rhys ap Tewdwr, adref o alltudiaeth yn Iwerddon ac arwain gwrthryfel mawr y de yn erbyn y cestyll Normanaidd, o Arberth a Llanymddyfri i Abertawe a Chaerfyrddin. Cododd gwŷr Ceredigion gydag ef, ac ym Mhenweddig ymosodasant ar y castell a ddaliai Razo, stiward Gilbert fitz Richard, yn Ystrad Peithyll a’i losgi, cyn yr ymosodiad ar Aberystwyth. Ni allai’r brenin ei ddal; enillodd dir yng Nghaeo, cododd eto yn 1136 a bu farw yn 1137, yn dad i’r Arglwydd Rhys.",
        about=dict(jobTitle=None,
                   events=[("Gruffudd ap Rhys storms the castle in Ystrad Peithyll", "1116", "Ystrad Peithyll, Ceredigion"),
                           ("Battle of Crug Mawr", "1136", "Crug Mawr, near Cardigan"),
                           ("Death of Gruffudd ap Rhys", "1137", "Deheubarth")],
                   alternateName=["Ystrad Peithyll, 1116", "Gruffudd ap Rhys’s rising"], homeLocation=None)),
    "battle-y-dalar-hir.html": dict(
        en="On 5 June 1648, on a plain by the Menai Strait between Bangor and Aber, near Llandegai, Sir John Owen of Clenennau made the last stand of the king’s cause on the mainland of Gwynedd. Raising Caernarfonshire in the second Civil War, he shut Mytton in Caernarfon, then met Twistleton and Carter at Y Dalar Hir, where the words ‘Resolution’ and ‘Religion’ were confused in the fight. Owen was wounded and taken, tried in London and condemned in March 1649, but reprieved, and he lived to be vice-admiral of North Wales.",
        cy="Ar 5 Mehefin 1648, ar wastadedd wrth y Fenai rhwng Bangor ac Aber, ger Llandygái, gwnaeth Syr John Owen o Glenennau safiad olaf achos y brenin ar dir mawr Gwynedd. Wrth godi Sir Gaernarfon yn yr ail Ryfel Cartref caeodd Mytton yng Nghaernarfon, yna cyfarfu â Twistleton a Carter yn Y Dalar Hir, lle cymysgwyd y geiriau ‘Resolution’ a ‘Religion’ yn yr ymladd. Clwyfwyd Owen a’i ddal, ei brofi yn Llundain a’i gondemnio ym Mawrth 1649, ond cafodd ohiriad, a bu fyw i fod yn is-lyngesydd Gogledd Cymru.",
        about=dict(jobTitle=None,
                   events=[("Battle of Y Dalar Hir", "1648-06-05", "Llandegai, between Bangor and Aber"),
                           ("Sir John Owen sentenced to death and reprieved", "1649", "London"),
                           ("Sir John Owen made vice-admiral of North Wales", "1660", "North Wales")],
                   alternateName=["Y Dalar Hir, 1648", "Battle of Llandegai"], homeLocation=None)),
}
