# -*- coding: utf-8 -*-
"""In Brief boxes for four pages grown to ten minutes on 22 December 2026 (batch vp22g): Steve Jones the geneticist,
Mary Hopkin, John Hughes of Hughesovka and Amy Dillwyn."""

BRIEF = {
    "person-steve-jones.html": dict(
        en="Steve Jones, the geneticist, was born in Aberystwyth in 1944 into a family of clerics, scientists and sea captains, and Cymraeg was his first language. A world expert on the genetics of snails, he became professor of genetics at University College London. In 1991 he gave the BBC Reith Lectures, The Language of the Genes, whose book won the Rhône-Poulenc Prize in 1994. Almost Like a Whale (1999) retold Darwin’s Origin of Species, and in 2012 he was elected a Fellow of the Royal Society.",
        cy="Ganed Steve Jones, y genetegydd, yn Aberystwyth yn 1944 i deulu o glerigwyr, gwyddonwyr a chapteiniaid llongau, a’r Gymraeg oedd ei iaith gyntaf. Yn arbenigwr byd ar eneteg malwod, daeth yn athro geneteg yng Ngholeg Prifysgol Llundain. Yn 1991 traddododd Ddarlithoedd Reith y BBC, The Language of the Genes, ac enillodd y llyfr Wobr Rhône-Poulenc yn 1994. Ailadroddodd Almost Like a Whale (1999) Origin of Species Darwin, ac yn 2012 fe’i hetholwyd yn Gymrawd y Gymdeithas Frenhinol.",
        about=dict(jobTitle="Geneticist and writer", events=[("Gives the BBC Reith Lectures, The Language of the Genes", "1991", "London"), ("Almost Like a Whale published", "1999", "London"), ("Elected a Fellow of the Royal Society", "2012", "London")],
                   alternateName=None, homeLocation=["Aberystwyth"])),
    "person-mary-hopkin.html": dict(
        en="Mary Hopkin was born in Pontardawe on 3 May 1950 into a Cymraeg-speaking family, and made her first records in Cymraeg for the Pontardawe label Cambrian. After she won Opportunity Knocks in 1968, Twiggy told Paul McCartney about her, and her first Apple single, Those Were the Days, released on 30 August 1968, went to number one. She came second for the United Kingdom at Eurovision in 1970, and in 2026 she received the Welsh Music Inspiration Award.",
        cy="Ganed Mary Hopkin ym Mhontardawe ar 3 Mai 1950 i deulu Cymraeg, a gwnaeth ei recordiau cyntaf yn Gymraeg i label Cambrian ym Mhontardawe. Wedi iddi ennill Opportunity Knocks yn 1968, soniodd Twiggy amdani wrth Paul McCartney, ac aeth ei sengl gyntaf i Apple, Those Were the Days, a ryddhawyd ar 30 Awst 1968, i rif un. Daeth yn ail dros y Deyrnas Unedig yn Eurovision yn 1970, ac yn 2026 derbyniodd Wobr Ysbrydoliaeth Cerddoriaeth Gymreig.",
        about=dict(jobTitle="Singer", events=[("Those Were the Days released", "1968-08-30", "London"), ("Second at the Eurovision Song Contest", "1970", None), ("Welsh Music Inspiration Award", "2026-10-07", "Cardiff")],
                   alternateName=None, homeLocation=["Pontardawe"])),
    "person-john-hughes-yuzovka.html": dict(
        en="John Hughes was born at Merthyr Tydfil in 1814 and learnt his trade from his father at the Cyfarthfa ironworks. He made his name with armour plate at Newport and Millwall, and in 1869 formed the New Russia Company. In 1870 he sailed for the Donbas with about a hundred workers, mostly from south Wales, in eight ships. The town around his works, Hughesovka, grew into the city of Donetsk. He died at St Petersburg in 1889.",
        cy="Ganed John Hughes ym Merthyr Tudful yn 1814 a dysgodd ei grefft gan ei dad yng ngwaith haearn Cyfarthfa. Gwnaeth ei enw â phlatiau arfwisg yng Nghasnewydd a Millwall, ac yn 1869 ffurfiodd y New Russia Company. Yn 1870 hwyliodd am y Donbas gyda thua chant o weithwyr, o dde Cymru gan mwyaf, mewn wyth llong. Tyfodd y dref o gwmpas ei waith, Hughesovka, yn ddinas Donetsk. Bu farw yn St Petersburg yn 1889.",
        about=dict(jobTitle="Engineer and ironmaster", events=[("Forms the New Russia Company", "1869-07-03", "London"), ("Sails for the Donbas", "1870", "Hughesovka"), ("First blast furnace lit at Hughesovka", "1871-04-24", "Hughesovka")],
                   alternateName=["John Yuz"], homeLocation=["Merthyr Tydfil"])),
    "person-amy-dillwyn.html": dict(
        en="Amy Dillwyn was born at Swansea on 16 May 1845, daughter of the Liberal MP Lewis Llewelyn Dillwyn. Her first novel, The Rebecca Rioter (1880), told the Rebecca Riots of 1843 from the side of the rioters, and Jill (1884) was her greatest success. When her father died in 1892 she took over the Llansamlet spelter works, deep in debt, paid every creditor by 1899 and sold the works in 1905. A campaigner for women’s votes, she died at Swansea on 13 December 1935.",
        cy="Ganed Amy Dillwyn yn Abertawe ar 16 Mai 1845, merch yr AS Rhyddfrydol Lewis Llewelyn Dillwyn. Adroddodd ei nofel gyntaf, The Rebecca Rioter (1880), hanes Terfysgoedd Rebeca yn 1843 o ochr y terfysgwyr, a Jill (1884) oedd ei llwyddiant mwyaf. Pan fu farw ei thad yn 1892 cymerodd at waith sbelter Llansamlet, a oedd mewn dyled drom, talodd bob credydwr erbyn 1899 a gwerthu’r gwaith yn 1905. Yn ymgyrchydd dros bleidlais i fenywod, bu farw yn Abertawe ar 13 Rhagfyr 1935.",
        about=dict(jobTitle="Novelist and industrialist", events=[("The Rebecca Rioter published", "1880", "London"), ("Takes over the Llansamlet spelter works", "1892", "Swansea"), ("Sells the works", "1905-10", "Swansea")],
                   alternateName=["Elizabeth Amy Dillwyn"], homeLocation=["Swansea"])),
}

# Amy Dillwyn was grown the same day by batch v23n, whose In Brief stands
BRIEF.pop("person-amy-dillwyn.html", None)
