# -*- coding: utf-8 -*-
"""In Brief boxes for the pages grown to ten minutes in batch n25b (25 December 2026): Cadair Idris, Yr Ysgwrn and
Y Gaer near Brecon (src/woven_n25b.py). The Ystrad Clud page, also grown in that batch, keeps its box in
src/inbrief_vis24d.py."""

BRIEF = {
    "legend-cadair.html": dict(
        en="Cadair Idris, the Chair of Idris, takes its name from Idris Gawr, the giant, and from Idris son of Gwyddno of the royal line of Meirionnydd, whose death in 632 is recorded in the Annales Cambriae. Its summit, Penygadair, is 893 metres high, and the old story says that whoever sleeps a night on the mountain wakes mad or a poet. Below it Llywelyn ab Iorwerth began Castell y Bere about 1221, Richard Wilson painted Llyn Cau, and in 1800 Mari Jones walked from Llanfihangel-y-Pennant to Bala for a Bible.",
        cy="Mae Cadair Idris yn cael ei henw oddi wrth Idris Gawr, y cawr, ac oddi wrth Idris fab Gwyddno o linach frenhinol Meirionnydd, y cofnodir ei farw yn 632 yn Annales Cambriae. Mae ei chopa, Penygadair, yn 893 metr o uchder, ac yn ôl yr hen stori bydd pwy bynnag a gysga noson ar y mynydd yn deffro’n wallgof neu’n fardd. Islaw iddo dechreuodd Llywelyn ab Iorwerth Gastell y Bere tua 1221, peintiodd Richard Wilson Lyn Cau, ac yn 1800 cerddodd Mari Jones o Lanfihangel-y-Pennant i’r Bala am Feibl.",
        about=dict(jobTitle=None, events=[("Death of Idris recorded in the Annales Cambriae", "0632", "Cadair Idris"),
                                          ("Castell y Bere begun by Llywelyn ab Iorwerth", "1221", "Llanfihangel-y-Pennant"),
                                          ("Mari Jones walks to Bala for a Bible", "1800", "Llanfihangel-y-Pennant")],
                   alternateName=["Cader Idris", "Penygadair"], homeLocation=None)),
    "place-yrysgwrn.html": dict(
        en="Yr Ysgwrn is the hill farm of 1830 near Trawsfynydd where the poet Hedd Wyn, Ellis Humphrey Evans, grew up and worked as a shepherd. In 1917 his awdl Yr Arwr won the chair of the National Eisteddfod at Birkenhead six weeks after he was killed at Pilckem Ridge on 31 July; the chair was draped in black and carried home. His nephew Gerald Williams kept the door open to visitors, and the house, bought for the nation in 2012, reopened on 6 September 2017.",
        cy="Yr Ysgwrn yw fferm fynydd 1830 ger Trawsfynydd lle magwyd y bardd Hedd Wyn, Ellis Humphrey Evans, a lle bu’n fugail. Yn 1917 enillodd ei awdl Yr Arwr gadair yr Eisteddfod Genedlaethol ym Mhenbedw chwe wythnos wedi iddo gael ei ladd ar Gefn Pilckem ar 31 Gorffennaf; gorchuddiwyd y gadair â du a’i chludo adref. Cadwodd ei nai Gerald Williams y drws yn agored i ymwelwyr, ac ailagorodd y tŷ, a brynwyd i’r genedl yn 2012, ar 6 Medi 2017.",
        about=dict(jobTitle=None, events=[("Hedd Wyn born", "1887-01-13", "Trawsfynydd"),
                                          ("Eisteddfod of the Black Chair", "1917-09-06", "Birkenhead"),
                                          ("Yr Ysgwrn reopened", "2017-09-06", "Trawsfynydd")],
                   alternateName=["Ysgwrn"], homeLocation=None)),
    "place-ygaer.html": dict(
        en="Y Gaer, Caer Bannau, is the Roman fort where the Ysgir meets the Usk, west of Brecon. Founded around AD 75 where two major roads met, in the land of the Silures, it was held by some 500 cavalry, among them, it seems, the Vettonian Spaniards of the trooper Candidus, whose tombstone was found in 1877. Bernard de Neufmarché took its stones for Brecon Castle after 1093, and Mortimer and Tessa Wheeler dug it in 1924 and 1925.",
        cy="Y Gaer, Caer Bannau, yw’r gaer Rufeinig lle mae Ysgir yn cwrdd ag Wysg, i’r gorllewin o Aberhonddu. Fe’i sefydlwyd tua 75 OC lle cyfarfyddai dwy brif ffordd, yng ngwlad y Silwriaid, a’i dal gan ryw 500 o farchogion, yn eu plith, mae’n debyg, Sbaenwyr Fetonaidd y marchog Candidus, y cafwyd ei garreg fedd yn 1877. Cymerodd Bernard de Neufmarché ei cherrig i Gastell Aberhonddu wedi 1093, a bu Mortimer a Tessa Wheeler yn ei chloddio yn 1924 ac 1925.",
        about=dict(jobTitle=None, events=[("Y Gaer Roman fort founded", "0075", "Brecon"),
                                          ("Tombstone of Candidus found", "1877", "Battle, near Brecon"),
                                          ("Wheeler excavations at Y Gaer", "1924", "Brecon")],
                   alternateName=["Brecon Gaer", "Caer Bannau", "Cicucium"], homeLocation=None)),
}
