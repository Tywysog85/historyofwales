"""The fuller place pages of the Industrial Age, second part (src/place_long.py explains the format). House rules
(EDITORIAL.md): kings are kings; nothing negative about the figures of Welsh history; Britons and Cymry. Every source
in CITES was read before it went in; chips from other files (in-*, ic-*, rv-*, pi-*, pm-*) are shared across the site.
"""
from person_long_common import wp, src

CITES = {}

LONG = {}

CITES["lp-library-wiki"] = wp("National Library of Wales", "National_Library_of_Wales",
                          "The National Library of Wales (Llyfrgell Genedlaethol Cymru), Aberystwyth, the national legal deposit library of Wales and the biggest library in Wales, with over 6.5 million books and periodicals and the largest collections of archives, portraits, maps and photographs in Wales; Welsh is its main medium of communication; in 1873 a committee was set up to collect Welsh material at University College, Aberystwyth; David Lloyd George supported the effort to bring the library to Aberystwyth; the funds for the Library and the Museum came from the subscriptions of the working classes, unusual for such institutions, and the first librarian, John Ballinger, counted almost 110,000 contributors; legal deposit under the Copyright Act of 1911; the first library in Britain to use the Library of Congress Classification, in 1913; Sidney Greenslade won the design competition in 1909, and the building at Grogythan off Penglais Hill was ready in August 1915; the North Reading Room has ‘the proportions of a Gothic Cathedral’, 175 feet long; in the Second World War a tunnel in the rock near the building sheltered treasures from London, among them a Magna Carta, drawings by Leonardo da Vinci, paintings by Rembrandt, Rubens and Velázquez and Shakespeare autographs; its holdings include the first book printed in Welsh, Yny lhyvyr hwnn (1546), and about 25,000 manuscripts, among them the Black Book of Carmarthen, the earliest surviving manuscript entirely in Welsh, and the Book of Taliesin.",
                          "Llyfrgell Genedlaethol Cymru, Aberystwyth, llyfrgell adnau cyfreithiol genedlaethol Cymru a’r llyfrgell fwyaf yng Nghymru, gyda thros 6.5 miliwn o lyfrau a chyfnodolion a’r casgliadau mwyaf o archifau, portreadau, mapiau a ffotograffau yng Nghymru; y Gymraeg yw ei phrif gyfrwng; yn 1873 sefydlwyd pwyllgor i gasglu deunydd Cymreig yng Ngholeg y Brifysgol, Aberystwyth; cefnogodd David Lloyd George yr ymdrech i ddod â’r llyfrgell i Aberystwyth; daeth arian y Llyfrgell a’r Amgueddfa o danysgrifiadau’r dosbarth gweithiol, peth anarferol i sefydliadau o’r fath, a chyfrifodd y llyfrgellydd cyntaf, John Ballinger, bron i 110,000 o gyfranwyr; adnau cyfreithiol dan Ddeddf Hawlfraint 1911; y llyfrgell gyntaf ym Mhrydain i ddefnyddio Dosbarthiad Llyfrgell y Gyngres, yn 1913; enillodd Sidney Greenslade y gystadleuaeth gynllunio yn 1909, ac roedd yr adeilad yn y Grogythan ger Rhiw Penglais yn barod yn Awst 1915; mae gan yr Ystafell Ddarllen Ogleddol ‘gyfrannau eglwys gadeiriol Gothig’, 175 troedfedd o hyd; yn yr Ail Ryfel Byd cysgododd twnnel yn y graig ger yr adeilad drysorau o Lundain, yn eu plith Magna Carta, darluniau gan Leonardo da Vinci, paentiadau gan Rembrandt, Rubens a Velázquez a llofnodion Shakespeare; ymhlith ei daliadau mae’r llyfr cyntaf a argraffwyd yn Gymraeg, Yny lhyvyr hwnn (1546), a thua 25,000 o lawysgrifau, yn eu plith Llyfr Du Caerfyrddin, y llawysgrif hynaf sydd wedi goroesi yn gyfan gwbl yn Gymraeg, a Llyfr Taliesin.")
CITES["lp-library-cy"] = src("Wicipedia", "Wicipedia", "Llyfrgell Genedlaethol Cymru", "Welsh Wikipedia", "Wicipedia Cymraeg",
                          "Welsh Wikipedia: the Library was founded in 1907 after a long and popular campaign begun at the National Eisteddfod at Mold in 1873; among its most important Welsh manuscripts are the Black Book of Carmarthen, the Book of Taliesin, the White Book of Rhydderch, the Black Book of Chirk and the Hendregadredd Manuscript; the Library is open six days a week and entry to all its exhibitions is free.",
                          "Wicipedia Cymraeg: sefydlwyd y Llyfrgell yn 1907 wedi ymgyrch hir a phoblogaidd a gychwynnwyd yn Eisteddfod Genedlaethol yr Wyddgrug 1873; ymhlith ei llawysgrifau Cymreig pwysicaf mae Llyfr Du Caerfyrddin, Llyfr Taliesin, Llyfr Gwyn Rhydderch, Llyfr Du’r Waun a Llawysgrif Hendregadredd; mae’r Llyfrgell ar agor chwe diwrnod yr wythnos ac mae mynediad i’r holl arddangosfeydd am ddim.",
                          url="https://cy.wikipedia.org/wiki/Llyfrgell_Genedlaethol_Cymru", lang="cy")
LONG["library"] = dict(
    en=[
        "Llyfrgell Genedlaethol Cymru, the National Library of Wales, stands above Aberystwyth. It is the biggest library in Wales, with over 6.5 million books, and it keeps the Black Book of Carmarthen, the earliest surviving manuscript written entirely in Welsh.[[cite:lp-library-wiki]]",
        "|| Founded | Royal charter, 19 March 1907[[cite:ic-nlw-wiki]]",
        "|| Foundation stone | 15 July 1911[[cite:ic-nlw-wiki,lp-library-wiki]]",
        "|| Manuscripts | About 25,000[[cite:lp-library-wiki]]",
        "## A library the people paid for",
        "The campaign for a national library began at the National Eisteddfod at Mold in 1873. The money came from the subscriptions of working people, which was unusual for such a body, and the first librarian, John Ballinger, counted almost 110,000 contributors.[[cite:lp-library-cy,lp-library-wiki]]",
        "## Why Aberystwyth",
        "Aberystwyth won a hard contest with Cardiff, with the support of David Lloyd George. Sir John Williams offered his collection, the Peniarth manuscripts above all, if the library came to Aberystwyth, and in all he gave some 1,200 manuscripts and over 25,000 printed books.[[cite:ic-nlw-wiki,lp-library-wiki,pi-sjw-wiki,pi-sjw-dwb]]",
        "## The building on Penglais",
        "King George V and Queen Mary laid the foundation stone of Sidney Greenslade’s building on 15 July 1911, and the move into it was finished on St David’s Day 1916. The great North Reading Room, 175 feet long, has ‘the proportions of a Gothic Cathedral’.[[cite:ic-nlw-wiki,lp-library-wiki]]",
        "## The treasures of Wales",
        "Here are the first book printed in Welsh, Yny lhyvyr hwnn of 1546, and the great manuscripts of Wales: the Black Book of Carmarthen, the Book of Taliesin, the White Book of Rhydderch, the Black Book of Chirk and the Hendregadredd Manuscript.[[cite:lp-library-wiki,lp-library-cy]]",
        "## A shelter in wartime",
        "In the Second World War a tunnel cut in the rock beside the Library sheltered treasures sent from London, among them a Magna Carta, drawings by Leonardo da Vinci and paintings by Rembrandt and Rubens.[[cite:lp-library-wiki]]",
        "## Visiting",
        "Welsh is the Library’s main language. It is open six days a week, and entry to all its exhibitions is free.[[cite:lp-library-wiki,lp-library-cy]]",
    ],
    cy=[
        "Saif Llyfrgell Genedlaethol Cymru uwchben Aberystwyth. Hi yw’r llyfrgell fwyaf yng Nghymru, gyda thros 6.5 miliwn o lyfrau, ac mae’n cadw Llyfr Du Caerfyrddin, y llawysgrif hynaf sydd wedi goroesi a ysgrifennwyd yn gyfan gwbl yn Gymraeg.[[cite:lp-library-wiki]]",
        "|| Sefydlwyd | Siarter frenhinol, 19 Mawrth 1907[[cite:ic-nlw-wiki]]",
        "|| Carreg sylfaen | 15 Gorffennaf 1911[[cite:ic-nlw-wiki,lp-library-wiki]]",
        "|| Llawysgrifau | Tua 25,000[[cite:lp-library-wiki]]",
        "## Llyfrgell a dalwyd gan y bobl",
        "Dechreuodd yr ymgyrch am lyfrgell genedlaethol yn Eisteddfod Genedlaethol yr Wyddgrug yn 1873. Daeth yr arian o danysgrifiadau pobl gyffredin, peth anarferol i sefydliad o’r fath, a chyfrifodd y llyfrgellydd cyntaf, John Ballinger, bron i 110,000 o gyfranwyr.[[cite:lp-library-cy,lp-library-wiki]]",
        "## Pam Aberystwyth",
        "Enillodd Aberystwyth frwydr galed â Chaerdydd, gyda chefnogaeth David Lloyd George. Cynigiodd Syr John Williams ei gasgliad, llawysgrifau Peniarth yn bennaf oll, pe deuai’r llyfrgell i Aberystwyth, ac at ei gilydd rhoddodd tua 1,200 o lawysgrifau a thros 25,000 o lyfrau printiedig.[[cite:ic-nlw-wiki,lp-library-wiki,pi-sjw-wiki,pi-sjw-dwb]]",
        "## Yr adeilad ar Benglais",
        "Gosododd y Brenin Siôr V a’r Frenhines Mary garreg sylfaen adeilad Sidney Greenslade ar 15 Gorffennaf 1911, a gorffennwyd symud iddo ar Ddydd Gŵyl Dewi 1916. Mae gan yr Ystafell Ddarllen Ogleddol fawr, 175 troedfedd o hyd, ‘gyfrannau eglwys gadeiriol Gothig’.[[cite:ic-nlw-wiki,lp-library-wiki]]",
        "## Trysorau Cymru",
        "Yma mae’r llyfr cyntaf a argraffwyd yn Gymraeg, Yny lhyvyr hwnn o 1546, a llawysgrifau mawr Cymru: Llyfr Du Caerfyrddin, Llyfr Taliesin, Llyfr Gwyn Rhydderch, Llyfr Du’r Waun a Llawysgrif Hendregadredd.[[cite:lp-library-wiki,lp-library-cy]]",
        "## Lloches adeg rhyfel",
        "Yn yr Ail Ryfel Byd cysgododd twnnel a dorrwyd yn y graig ger y Llyfrgell drysorau a anfonwyd o Lundain, yn eu plith Magna Carta, darluniau gan Leonardo da Vinci a phaentiadau gan Rembrandt a Rubens.[[cite:lp-library-wiki]]",
        "## Ymweld",
        "Y Gymraeg yw prif iaith y Llyfrgell. Mae ar agor chwe diwrnod yr wythnos, ac mae mynediad i’r holl arddangosfeydd am ddim.[[cite:lp-library-wiki,lp-library-cy]]",
    ],
)

CITES["lp-hafod-wiki"] = wp("Hafod Copperworks", "Hafod_Copperworks",
                          "The remains of the Hafod-Morfa Copperworks, developed by Vivian & Sons, a core Grade II listed building and other Grade II listed structures on a 12-acre site on the banks of the River Tawe at Hafod, Swansea; the Hafod works was founded in 1810 by the Cornishman John Vivian, and in the 19th century was the largest copper works in the world, employing over 1,000 people; the rival Morfa works was set up in 1835 by Williams, Foster & Co., and the two sites were joined in 1924; by 1823, 10,000 of Swansea’s 15,000 people were supported by the copper industry; by 1883 there were 124 works, 12 of them copper works, in the Lower Swansea Valley; the former rolling mills became the Landore Collection Centre of Swansea Museum; the Musgrave and Vivian engine houses have been made safe; in 2019 plans for a Penderyn distillery and visitor centre on the Morfa side were approved, part-funded by a £3.75m National Lottery Heritage Fund grant.",
                          "Olion Gwaith Copr Hafod-Morfa, a ddatblygwyd gan Vivian a’i Feibion, adeilad craidd rhestredig Gradd II a strwythurau rhestredig Gradd II eraill ar safle 12 erw ar lan afon Tawe yn yr Hafod, Abertawe; sefydlwyd gwaith yr Hafod yn 1810 gan John Vivian o Gernyw, ac yn y 19eg ganrif hwn oedd gwaith copr mwyaf y byd, yn cyflogi dros 1,000 o bobl; sefydlwyd gwaith cystadleuol y Morfa yn 1835 gan Williams, Foster & Co., ac unwyd y ddau safle yn 1924; erbyn 1823 roedd 10,000 o 15,000 o bobl Abertawe yn cael eu cynnal gan y diwydiant copr; erbyn 1883 roedd 124 o weithfeydd, 12 ohonynt yn weithfeydd copr, yng Nghwm Tawe Isaf; daeth yr hen felinau rholio yn Ganolfan Gasgliadau Glandŵr Amgueddfa Abertawe; gwnaed tai injan Musgrave a Vivian yn ddiogel; yn 2019 cymeradwywyd cynlluniau i ddistyllfa a chanolfan ymwelwyr Penderyn ar ochr y Morfa, gyda grant o £3.75m gan Gronfa Dreftadaeth y Loteri Genedlaethol.")
LONG["hafod"] = dict(
    en=[
        "On the banks of the Tawe at Hafod, in Swansea, stand the remains of the Hafod and Morfa copperworks. In the 19th century the Hafod works was the largest copper works in the world, employing over 1,000 people.[[cite:lp-hafod-wiki,in-hafod-wiki,vsb-hafod]]",
        "|| Founded | 1810, by John Vivian[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "|| Copper in Swansea | 10,000 of 15,000 people, 1823[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "|| Site | 12 acres, listed Grade II[[cite:lp-hafod-wiki]]",
        "## The Vivians of Hafod",
        "John Vivian, of Vivian and Sons, built the Hafod works in 1810, and the Vivians ran it until 1924. Ore came first from Cornwall and then from Chile and Australia, and Captain David Morgan brought ore home from Chile.[[cite:in-hafod-wiki,vsb-hafod]]",
        "## A town of copper",
        "By 1823, 10,000 of Swansea’s 15,000 people depended on copper. By 1883 the Lower Swansea Valley held 124 works, twelve of them copper works, and next door to the Hafod rose the rival Morfa works of 1835.[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "## The works today",
        "The Hafod and Morfa sites were joined in 1924, and the last rolling mills closed in 1980. The old rolling mills became the Landore Collection Centre of Swansea Museum, and the Musgrave and Vivian engine houses have been made safe.[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "## Visiting",
        "Today the Penderyn distillery stands on the Morfa side of the works, helped by a grant of £3.75 million from the National Lottery Heritage Fund.[[cite:in-hafod-wiki,lp-hafod-wiki]]",
    ],
    cy=[
        "Ar lan afon Tawe yn yr Hafod, Abertawe, saif olion gweithfeydd copr yr Hafod a’r Morfa. Yn y 19eg ganrif gwaith yr Hafod oedd gwaith copr mwyaf y byd, yn cyflogi dros 1,000 o bobl.[[cite:lp-hafod-wiki,in-hafod-wiki,vsb-hafod]]",
        "|| Sefydlwyd | 1810, gan John Vivian[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "|| Copr yn Abertawe | 10,000 o 15,000 o bobl, 1823[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "|| Safle | 12 erw, rhestredig Gradd II[[cite:lp-hafod-wiki]]",
        "## Vivianiaid yr Hafod",
        "Cododd John Vivian, o Vivian a’i Feibion, waith yr Hafod yn 1810, a’r Vivianiaid fu’n ei redeg hyd 1924. Deuai’r mwyn yn gyntaf o Gernyw ac yna o Chile ac Awstralia, a daeth y Capten David Morgan â mwyn adref o Chile.[[cite:in-hafod-wiki,vsb-hafod]]",
        "## Tref y copr",
        "Erbyn 1823 roedd 10,000 o 15,000 o bobl Abertawe’n dibynnu ar gopr. Erbyn 1883 roedd 124 o weithfeydd yng Nghwm Tawe Isaf, deuddeg ohonynt yn weithfeydd copr, a drws nesaf i’r Hafod cododd gwaith cystadleuol y Morfa yn 1835.[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "## Y gwaith heddiw",
        "Unwyd safleoedd yr Hafod a’r Morfa yn 1924, a chaeodd y melinau rholio olaf yn 1980. Daeth yr hen felinau rholio yn Ganolfan Gasgliadau Glandŵr Amgueddfa Abertawe, a gwnaed tai injan Musgrave a Vivian yn ddiogel.[[cite:lp-hafod-wiki,in-hafod-wiki]]",
        "## Ymweld",
        "Heddiw saif distyllfa Penderyn ar ochr y Morfa i’r gwaith, gyda chymorth grant o £3.75 miliwn gan Gronfa Dreftadaeth y Loteri Genedlaethol.[[cite:in-hafod-wiki,lp-hafod-wiki]]",
    ],
)

CITES["lp-westgate-wiki"] = wp("Newport Rising", "Newport_Rising",
                          "The Newport Rising, the last large-scale armed rising in Wales, by Chartists whose demands included democracy and the right to vote with a secret ballot; Chartism in Wales began with the founding of the Carmarthen Working Men’s Association in the autumn of 1836; the People’s Charter of 1838 called for the vote for all men, the secret ballot, a salary for MPs and the vote for those without property, and the House of Commons rejected the first Chartist petition on 12 July 1839; on 4 November 1839 John Frost led a column into Newport from the west, Zephaniah Williams a column from Blackwood and William Jones a column from Pontypool; the columns were to meet at the Welsh Oak at Rogerstone; one whole chapel congregation joined the march; the Chartists came down Stow Hill to the square in front of the Westgate Hotel at about 9.30 am; after a nationwide petitioning campaign the sentences on the three leaders were commuted to transportation for life; Frost was pardoned in 1856 and given a triumphant welcome in Newport; a plaque in St Woolos (now Newport Cathedral) remembers the Chartists buried there; in 1939 the council put up a plaque near Frost’s birthplace, and in the 1960s John Frost Square was named; a 35-metre mosaic mural by Kenneth Budd was made in 1978, and a copy by his son Oliver Budd was unveiled at Rogerstone on 4 November 2019; the Shire Hall at Monmouth keeps the courtroom of the trial; a 26-foot statue of a Chartist stands at Blackwood, near the Chartist Bridge.",
                          "Gwrthryfel Casnewydd, y gwrthryfel arfog mawr olaf yng Nghymru, gan Siartwyr a ofynnai am ddemocratiaeth a’r hawl i bleidleisio drwy bleidlais gudd; dechreuodd Siartiaeth yng Nghymru gyda sefydlu Cymdeithas Gweithwyr Caerfyrddin yn hydref 1836; galwai Siarter y Bobl 1838 am bleidlais i bob dyn, pleidlais gudd, cyflog i aelodau seneddol a phleidlais i rai heb eiddo, a gwrthododd Tŷ’r Cyffredin y ddeiseb Siartaidd gyntaf ar 12 Gorffennaf 1839; ar 4 Tachwedd 1839 arweiniodd John Frost golofn i Gasnewydd o’r gorllewin, Zephaniah Williams golofn o’r Coed-duon a William Jones golofn o Bont-y-pŵl; roedd y colofnau i gyfarfod wrth y Welsh Oak yn Nhŷ-du; ymunodd cynulleidfa capel gyfan â’r orymdaith; daeth y Siartwyr i lawr Stow Hill i’r sgwâr o flaen Gwesty’r Westgate tua 9.30 y bore; wedi ymgyrch ddeisebu drwy’r wlad newidiwyd dedfrydau’r tri arweinydd i alltudiaeth am oes; cafodd Frost bardwn yn 1856 a chroeso buddugoliaethus yng Nghasnewydd; mae plac yn Eglwys Gwynllyw (Eglwys Gadeiriol Casnewydd heddiw) yn cofio’r Siartwyr a gladdwyd yno; yn 1939 gosododd y cyngor blac ger man geni Frost, ac yn y 1960au enwyd Sgwâr John Frost; gwnaed murlun mosaig 35 metr gan Kenneth Budd yn 1978, a dadorchuddiwyd copi gan ei fab Oliver Budd yn Nhŷ-du ar 4 Tachwedd 2019; mae Neuadd y Sir yn Nhrefynwy yn cadw llys yr achos; mae cerflun 26 troedfedd o Siartydd yn y Coed-duon, ger Pont y Siartwyr.")
LONG["westgate"] = dict(
    en=[
        "On 4 November 1839 thousands of Chartists marched down Stow Hill to the Westgate Hotel in Newport, asking for the vote for every man. It was the last large-scale armed rising in Wales.[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "|| The march | 4 November 1839[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "|| Leaders | John Frost, Zephaniah Williams, William Jones[[cite:in-newport-wiki]]",
        "|| Statues | Outside the Westgate, 1991[[cite:in-newport-wiki]]",
        "## The People’s Charter",
        "Chartism in Wales began with the Carmarthen Working Men’s Association in 1836. The People’s Charter of 1838 asked for the vote for every man, a secret ballot and a salary for members of parliament, and in July 1839 the House of Commons turned down the Chartists’ first petition.[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "## Three columns",
        "John Frost led one column into Newport from the west, Zephaniah Williams one from Blackwood and William Jones one from Pontypool, and on the way one whole chapel congregation joined the march. At about half past nine in the morning the Chartists came down Stow Hill to the square in front of the Westgate.[[cite:lp-westgate-wiki]]",
        "## John Frost",
        "John Frost was born in Newport, became a councillor, a magistrate and in 1836 Mayor of the town, and was a champion of the vote for all men. After the rising a huge public outcry saved the three leaders from death, and Frost came home with a pardon in 1856 to a triumphant welcome in Newport.[[cite:pi-frost-wiki,lp-westgate-wiki]]",
        "## Remembering the Chartists",
        "A plaque in St Woolos, now Newport Cathedral, remembers the Chartists buried there. John Frost Square was named in the 1960s, statues of the Chartists stand outside the Westgate, and a copy of Kenneth Budd’s great mosaic mural, made by his son Oliver, was unveiled at Rogerstone on 4 November 2019.[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "## Visiting",
        "The Chartist statues stand outside the Westgate in the centre of Newport. At Monmouth the Shire Hall keeps the courtroom where the leaders were tried, and at Blackwood a 26-foot statue of a Chartist stands near the Chartist Bridge.[[cite:in-newport-wiki,lp-westgate-wiki]]",
    ],
    cy=[
        "Ar 4 Tachwedd 1839 gorymdeithiodd miloedd o Siartwyr i lawr Stow Hill at Westy’r Westgate yng Nghasnewydd, gan ofyn am bleidlais i bob dyn. Hwn oedd y gwrthryfel arfog mawr olaf yng Nghymru.[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "|| Yr orymdaith | 4 Tachwedd 1839[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "|| Arweinwyr | John Frost, Zephaniah Williams, William Jones[[cite:in-newport-wiki]]",
        "|| Cerfluniau | Y tu allan i’r Westgate, 1991[[cite:in-newport-wiki]]",
        "## Siarter y Bobl",
        "Dechreuodd Siartiaeth yng Nghymru gyda Chymdeithas Gweithwyr Caerfyrddin yn 1836. Gofynnai Siarter y Bobl 1838 am bleidlais i bob dyn, pleidlais gudd a chyflog i aelodau seneddol, ac ym mis Gorffennaf 1839 gwrthododd Tŷ’r Cyffredin ddeiseb gyntaf y Siartwyr.[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "## Tair colofn",
        "Arweiniodd John Frost un golofn i Gasnewydd o’r gorllewin, Zephaniah Williams un o’r Coed-duon a William Jones un o Bont-y-pŵl, ac ar y ffordd ymunodd cynulleidfa capel gyfan â’r orymdaith. Tua hanner awr wedi naw y bore daeth y Siartwyr i lawr Stow Hill i’r sgwâr o flaen y Westgate.[[cite:lp-westgate-wiki]]",
        "## John Frost",
        "Ganed John Frost yng Nghasnewydd, daeth yn gynghorydd, yn ynad ac yn 1836 yn Faer y dref, ac roedd yn hyrwyddwr pleidlais i bob dyn. Wedi’r gwrthryfel achubodd protest gyhoeddus enfawr y tri arweinydd rhag marwolaeth, a daeth Frost adref â phardwn yn 1856 i groeso buddugoliaethus yng Nghasnewydd.[[cite:pi-frost-wiki,lp-westgate-wiki]]",
        "## Cofio’r Siartwyr",
        "Mae plac yn Eglwys Gwynllyw, Eglwys Gadeiriol Casnewydd heddiw, yn cofio’r Siartwyr a gladdwyd yno. Enwyd Sgwâr John Frost yn y 1960au, mae cerfluniau o’r Siartwyr y tu allan i’r Westgate, a dadorchuddiwyd copi o furlun mosaig mawr Kenneth Budd, a wnaed gan ei fab Oliver, yn Nhŷ-du ar 4 Tachwedd 2019.[[cite:lp-westgate-wiki,in-newport-wiki]]",
        "## Ymweld",
        "Saif cerfluniau’r Siartwyr y tu allan i’r Westgate yng nghanol Casnewydd. Yn Nhrefynwy mae Neuadd y Sir yn cadw’r llys lle profwyd yr arweinwyr, ac yn y Coed-duon saif cerflun 26 troedfedd o Siartydd ger Pont y Siartwyr.[[cite:in-newport-wiki,lp-westgate-wiki]]",
    ],
)

CITES["lp-tonypandy-wiki"] = wp("Tonypandy riots", "Tonypandy_riots",
                          "The Tonypandy riots of November 1910 in the Rhondda, during the Cambrian Combine strike; the Combine, under D. A. Thomas, employed about 12,000 miners in the Rhondda; the miners said the new Bute seam at the Ely Pit, Penygraig, was harder and more dangerous to work and asked 2s 6d a ton, against the company’s 1s 9d; a lock-out closed the Ely Pit to all 950 workers on 1 September 1910; on 1 November all 12,000 men of the Combine came out in solidarity with the Ely Pit men; by 6 November the strikers had shut every local pit except Llwynypia; Home Secretary Winston Churchill’s decision to deploy the military caused lasting resentment in Wales; women and children took part in great numbers; when thirteen miners from Gilfach Goch were tried in December, up to 10,000 men marched in their support; the events found expression in Cwmardy (1937), the novel of Lewis Jones, studied as a significant work of working-class literature; the strike ended in August 1911.",
                          "Terfysgoedd Tonypandy, Tachwedd 1910, yn y Rhondda, yn ystod streic y Cambrian Combine; cyflogai’r Combine, dan D. A. Thomas, tua 12,000 o lowyr yn y Rhondda; dywedai’r glowyr fod gwythïen newydd y Bute ym Mhwll Ely, Pen-y-graig, yn galetach ac yn fwy peryglus i’w gweithio a gofynnent 2s 6c y dunnell, yn erbyn 1s 9c y cwmni; caeodd cloi allan Bwll Ely i bob un o’r 950 o weithwyr ar 1 Medi 1910; ar 1 Tachwedd daeth pob un o 12,000 o ddynion y Combine allan mewn undod â dynion Pwll Ely; erbyn 6 Tachwedd roedd y streicwyr wedi cau pob pwll lleol ond Llwynypia; achosodd penderfyniad yr Ysgrifennydd Cartref Winston Churchill i anfon y fyddin ddicter hirhoedlog yng Nghymru; cymerodd gwragedd a phlant ran mewn niferoedd mawr; pan brofwyd tri ar ddeg o lowyr o Gilfach Goch ym mis Rhagfyr, gorymdeithiodd hyd at 10,000 o ddynion i’w cefnogi; cafodd y digwyddiadau fynegiant yn Cwmardy (1937), nofel Lewis Jones, a astudir fel gwaith pwysig o lenyddiaeth y dosbarth gweithiol; daeth y streic i ben ym mis Awst 1911.")
LONG["tonypandy"] = dict(
    en=[
        "In 1910 the miners of Tonypandy and the Rhondda stood together in the Cambrian Combine strike. When the men of one pit were locked out, twelve thousand came out beside them.[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "|| Lock-out at the Ely Pit | 1 September 1910[[cite:lp-tonypandy-wiki]]",
        "|| Out in support | About 12,000 miners, 1 November 1910[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "|| Strike ended | August 1911[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "## A hard seam",
        "At the Ely Pit in Penygraig the miners said the new Bute seam was harder and more dangerous to work, and asked for two shillings and sixpence a ton. When talks failed, a lock-out shut all 950 men out of the pit on 1 September 1910.[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "## Twelve thousand together",
        "On 1 November all twelve thousand men of the Cambrian Combine came out in solidarity with the men of the Ely Pit, and by 6 November every local pit but Llwynypia was shut. Women and children stood with the strikers in great numbers.[[cite:lp-tonypandy-wiki]]",
        "## Troops in the Rhondda",
        "Police came from Glamorgan, Bristol, Cardiff and London, and the Home Secretary, Winston Churchill, allowed troops to be sent, the 18th Hussars and the Lancashire Fusiliers. His decision left lasting resentment in Wales.[[cite:ic-tonypandy-wiki,lp-tonypandy-wiki]]",
        "## Standing by their own",
        "When thirteen miners from Gilfach Goch were put on trial in December, up to ten thousand men marched in their support. The strike went on until August 1911.[[cite:lp-tonypandy-wiki]]",
        "## Cwmardy",
        "The writer Lewis Jones told the story of those days in his novel Cwmardy of 1937, still studied as a significant work of working-class literature.[[cite:lp-tonypandy-wiki]]",
    ],
    cy=[
        "Yn 1910 safodd glowyr Tonypandy a’r Rhondda gyda’i gilydd yn streic y Cambrian Combine. Pan gloëd dynion un pwll allan, daeth deuddeng mil allan wrth eu hochr.[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "|| Cloi allan ym Mhwll Ely | 1 Medi 1910[[cite:lp-tonypandy-wiki]]",
        "|| Allan i’w cefnogi | Tua 12,000 o lowyr, 1 Tachwedd 1910[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "|| Diwedd y streic | Awst 1911[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "## Gwythïen galed",
        "Ym Mhwll Ely ym Mhen-y-graig dywedai’r glowyr fod gwythïen newydd y Bute yn galetach ac yn fwy peryglus i’w gweithio, a gofynnent am ddau swllt a chwe cheiniog y dunnell. Pan fethodd y trafod, cloëd pob un o’r 950 o ddynion allan o’r pwll ar 1 Medi 1910.[[cite:lp-tonypandy-wiki,ic-tonypandy-wiki]]",
        "## Deuddeng mil gyda’i gilydd",
        "Ar 1 Tachwedd daeth pob un o ddeuddeng mil o ddynion y Cambrian Combine allan mewn undod â dynion Pwll Ely, ac erbyn 6 Tachwedd roedd pob pwll lleol ond Llwynypia ar gau. Safodd gwragedd a phlant gyda’r streicwyr mewn niferoedd mawr.[[cite:lp-tonypandy-wiki]]",
        "## Milwyr yn y Rhondda",
        "Daeth heddlu o Forgannwg, Bryste, Caerdydd a Llundain, a chaniataodd yr Ysgrifennydd Cartref, Winston Churchill, anfon milwyr, yr 18th Hussars a’r Lancashire Fusiliers. Gadawodd ei benderfyniad ddicter hirhoedlog yng Nghymru.[[cite:ic-tonypandy-wiki,lp-tonypandy-wiki]]",
        "## Sefyll gyda’u pobl",
        "Pan roddwyd tri ar ddeg o lowyr o Gilfach Goch ar brawf ym mis Rhagfyr, gorymdeithiodd hyd at ddeng mil o ddynion i’w cefnogi. Parhaodd y streic hyd fis Awst 1911.[[cite:lp-tonypandy-wiki]]",
        "## Cwmardy",
        "Adroddodd y llenor Lewis Jones hanes y dyddiau hynny yn ei nofel Cwmardy yn 1937, a astudir o hyd fel gwaith pwysig o lenyddiaeth y dosbarth gweithiol.[[cite:lp-tonypandy-wiki]]",
    ],
)

CITES["lp-senghennydd-wiki"] = wp("Senghenydd colliery disaster", "Senghenydd_colliery_disaster",
                          "The Senghenydd explosion (Tanchwa Senghennydd) at the Universal Colliery, Senghenydd, near Caerphilly, on 14 October 1913, which killed 439 miners and a rescuer, the worst mining accident in the United Kingdom; Senghenydd lies at the northern end of the Aber Valley, about four miles north-west of Caerphilly; when the surveys for coal began in 1890 it was a farming hamlet of about 100 people; sinking of the first shaft of the Universal Colliery, owned by William Lewis, began in 1891; by 1913 the pit produced 1,800 tons of steam coal a day and Senghenydd had grown to just under 6,000 people; specialist mines rescue teams came from the Rhymney and Rhondda valleys, and ‘in their desperation … were reckless with their lives’; their efforts saved lives through the day and into the night, and a group of 18 men found at about 1 am were the last survivors; in 1981 the National Coal Board unveiled a memorial; in October 2013, on the centenary, a Welsh national memorial to those killed in all Wales’s mining disasters was unveiled at the former pithead, showing a rescue worker coming to the aid of a survivor.",
                          "Tanchwa Senghennydd yng Nglofa’r Universal, Senghennydd, ger Caerffili, ar 14 Hydref 1913, a laddodd 439 o lowyr ac un achubwr, y ddamwain lofaol waethaf yn y Deyrnas Unedig; saif Senghennydd ym mhen gogleddol Cwm Aber, tua phedair milltir i’r gogledd-orllewin o Gaerffili; pan ddechreuodd yr arolygon am lo yn 1890 roedd yn bentref ffermio o tua 100 o bobl; dechreuwyd suddo siafft gyntaf Glofa’r Universal, eiddo William Lewis, yn 1891; erbyn 1913 cynhyrchai’r pwll 1,800 tunnell o lo stêm y dydd ac roedd Senghennydd wedi tyfu i ychydig dan 6,000 o bobl; daeth timau achub arbenigol o gymoedd Rhymni a Rhondda, ac yn eu hymdrech daer roeddent yn ddi-hid o’u bywydau eu hunain; achubodd eu hymdrechion fywydau drwy’r dydd ac i mewn i’r nos, a grŵp o 18 o ddynion a gafwyd tua 1 y bore oedd y goroeswyr olaf; yn 1981 dadorchuddiodd y Bwrdd Glo Cenedlaethol gofeb; ym mis Hydref 2013, ar y canmlwyddiant, dadorchuddiwyd cofeb genedlaethol Cymru i’r rhai a laddwyd ym mhob trychineb lofaol yng Nghymru ar safle’r hen bwll, yn dangos achubwr yn dod i gymorth un a oroesodd.")
CITES["lp-senghennydd-cy"] = src("Wicipedia", "Wicipedia", "Tanchwa Senghennydd", "Welsh Wikipedia", "Wicipedia Cymraeg",
                          "Welsh Wikipedia: the explosion at the Lancaster Pit of the Universal Colliery, Senghennydd, on 14 October 1913, the worst disaster in the history of the coal industry in Britain; 439 men and boys lost their lives at daybreak; the NCB memorial of 1981, a 20-foot replica of the pit’s winding gear, stands outside Ysgol Gynradd Nant-y-parc on the site of the old pit; a second memorial was unveiled in 2006 to those who died in 1901 and 1913; the novel Amser i Wylo by Rhydwen Williams (1986) and the novel for young people Cwmwl dros y Cwm by Gareth F. Williams (Y Lolfa, 2013) are based on the disaster.",
                          "Wicipedia Cymraeg: y danchwa ym Mhwll Lancaster, Glofa’r Universal, Senghennydd, ar 14 Hydref 1913, y drychineb waethaf yn hanes y diwydiant glo yng ngwledydd Prydain; collodd 439 o ddynion a bechgyn eu bywydau ar doriad gwawr; saif cofeb y Bwrdd Glo yn 1981, replica 20 troedfedd o gêr weindio’r pwll, y tu allan i Ysgol Gynradd Nant-y-parc ar safle’r hen bwll; dadorchuddiwyd ail gofeb yn 2006 i’r rhai a fu farw yn 1901 ac 1913; mae’r nofel Amser i Wylo gan Rhydwen Williams (1986) a’r nofel i bobl ifanc Cwmwl dros y Cwm gan Gareth F. Williams (Y Lolfa, 2013) yn seiliedig ar y drychineb.",
                          url="https://cy.wikipedia.org/wiki/Tanchwa_Senghennydd", lang="cy")
LONG["senghennydd"] = dict(
    en=[
        "Senghennydd lies at the head of Cwm Aber, about four miles north-west of Caerffili. Here, on 14 October 1913, 439 miners and a rescuer were lost in the explosion at the Universal Colliery, and here today stands the Welsh national memorial to all who died in the mining disasters of Wales.[[cite:lp-senghennydd-wiki,ic-senghenydd-wiki]]",
        "|| 14 October 1913 | 439 miners and a rescuer[[cite:lp-senghennydd-wiki,ic-senghenydd-wiki]]",
        "|| National memorial | Unveiled 14 October 2013[[cite:ic-senghenydd-wiki,lp-senghennydd-wiki]]",
        "|| Sculptor | Les Johnson[[cite:ic-senghenydd-wiki]]",
        "## A village made by coal",
        "When the search for coal began in 1890, Senghennydd was a farming hamlet of about a hundred people. The first shaft of the Universal Colliery was sunk from 1891, and by 1913 the pit raised 1,800 tons of steam coal a day and the village had grown to almost 6,000 people.[[cite:lp-senghennydd-wiki]]",
        "## The rescuers",
        "Rescue teams came from the Rhymney and Rhondda valleys and, ‘in their desperation … were reckless with their lives’. Their efforts saved lives through the day and into the night, and a group of eighteen men found at about one in the morning were the last survivors.[[cite:lp-senghennydd-wiki,ic-senghenydd-wiki]]",
        "## Remembered in Welsh",
        "The novelist Rhydwen Williams told the story of Senghennydd in Amser i Wylo in 1986, and Gareth F. Williams wrote of it for young readers in Cwmwl dros y Cwm in 2013.[[cite:lp-senghennydd-cy]]",
        "## The memorials",
        "Outside Ysgol Gynradd Nant-y-parc, on the site of the old pit, stands the memorial of 1981, a twenty-foot copy of the pit’s winding gear, and a second memorial of 2006 remembers the men of 1901 and of 1913.[[cite:lp-senghennydd-cy]]",
        "## Visiting",
        "At the old pithead stands the Welsh national mining memorial, unveiled on the centenary in 2013. Les Johnson’s bronze shows a rescue worker coming to the aid of a survivor.[[cite:ic-senghenydd-wiki,lp-senghennydd-wiki]]",
    ],
    cy=[
        "Saif Senghennydd ym mhen uchaf Cwm Aber, tua phedair milltir i’r gogledd-orllewin o Gaerffili. Yma, ar 14 Hydref 1913, collwyd 439 o lowyr ac un achubwr yn y danchwa yng Nglofa’r Universal, ac yma heddiw saif cofeb genedlaethol Cymru i bawb a fu farw yn nhrychinebau glofaol Cymru.[[cite:lp-senghennydd-wiki,ic-senghenydd-wiki]]",
        "|| 14 Hydref 1913 | 439 o lowyr ac un achubwr[[cite:lp-senghennydd-wiki,ic-senghenydd-wiki]]",
        "|| Cofeb genedlaethol | Dadorchuddiwyd 14 Hydref 2013[[cite:ic-senghenydd-wiki,lp-senghennydd-wiki]]",
        "|| Cerflunydd | Les Johnson[[cite:ic-senghenydd-wiki]]",
        "## Pentref a wnaed gan lo",
        "Pan ddechreuodd y chwilio am lo yn 1890, pentref ffermio o tua chant o bobl oedd Senghennydd. Suddwyd siafft gyntaf Glofa’r Universal o 1891 ymlaen, ac erbyn 1913 codai’r pwll 1,800 tunnell o lo stêm y dydd ac roedd y pentref wedi tyfu i bron i 6,000 o bobl.[[cite:lp-senghennydd-wiki]]",
        "## Yr achubwyr",
        "Daeth timau achub o gymoedd Rhymni a Rhondda, ac yn eu hymdrech daer roeddent yn ddi-hid o’u bywydau eu hunain. Achubodd eu hymdrechion fywydau drwy’r dydd ac i mewn i’r nos, a grŵp o ddeunaw o ddynion a gafwyd tua un o’r gloch y bore oedd y goroeswyr olaf.[[cite:lp-senghennydd-wiki,ic-senghenydd-wiki]]",
        "## Ei gofio yn Gymraeg",
        "Adroddodd y nofelydd Rhydwen Williams hanes Senghennydd yn Amser i Wylo yn 1986, ac ysgrifennodd Gareth F. Williams amdano i ddarllenwyr ifanc yn Cwmwl dros y Cwm yn 2013.[[cite:lp-senghennydd-cy]]",
        "## Y cofebion",
        "Y tu allan i Ysgol Gynradd Nant-y-parc, ar safle’r hen bwll, saif cofeb 1981, copi ugain troedfedd o gêr weindio’r pwll, ac mae ail gofeb o 2006 yn cofio dynion 1901 ac 1913.[[cite:lp-senghennydd-cy]]",
        "## Ymweld",
        "Ar safle’r hen bwll saif cofeb lofaol genedlaethol Cymru, a ddadorchuddiwyd ar y canmlwyddiant yn 2013. Mae efydd Les Johnson yn dangos achubwr yn dod i gymorth un a oroesodd.[[cite:ic-senghenydd-wiki,lp-senghennydd-wiki]]",
    ],
)
