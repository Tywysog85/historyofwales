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
        "Llyfrgell Genedlaethol Cymru, the National Library of Wales, stands on Penglais Hill above Aberystwyth. As the legal deposit library of Wales it holds over six million texts, and it keeps the Black Book of Carmarthen, the earliest surviving manuscript written solely in Welsh.[[cite:g33-nlw-about,g22-walescom-nlw,g03-nlw-black,g03-indep-black]]",
        "|| Founded | Royal charter, 19 March 1907[[cite:g33-nlw-about,g33-gazette-1955]]",
        "|| Foundation stone | 1911[[cite:g33-gazette-1955,g22-walescom-nlw]]",
        "|| Legal deposit | Over six million texts[[cite:g22-walescom-nlw]]",
        "## A library the people paid for",
        "The serious campaign for a national library began in 1873, with a committee that gathered Welsh material at the University College in Aberystwyth. The money came in great part from the gifts of more than 100,000 ordinary Welsh men and women.[[cite:g33-nlw-about,g22-walescom-nlw]]",
        "## Why Aberystwyth",
        "Aberystwyth won a fierce contest with Cardiff. Sir John Williams had promised his collection, the Peniarth manuscripts above all, if the library came to Aberystwyth, and in January 1909 he handed over the Peniarth and Llanstephan manuscripts and most of his books.[[cite:g22-walescom-nlw,g33-nlw-about,pi-sjw-dwb]]",
        "## The building on Penglais",
        "King George V and Queen Mary laid the foundation stones of Sidney Greenslade’s building in 1911, and it was first occupied in 1916. King George VI opened the central block in 1937, and the last part of the original design was finished in 1955.[[cite:g33-gazette-1955,g22-coflein-nlw]]",
        "## The treasures of Wales",
        "Here are the first book printed in Welsh, Yny lhyvyr hwnn of 1546, and the great manuscripts of Wales: the Black Book of Carmarthen, the Book of Taliesin, the White Book of Rhydderch, the Black Book of Chirk and the Hendregadredd Manuscript.[[cite:g49-pcw-ylh,bk-yny-nlw,g03-nlw-black,nlw-taliesin,nlw-white,grant-chirk,g45-owen-laws,nlw-hendregadredd]]",
        "## A shelter in wartime",
        "In the Second World War a specially built tunnel beside the Library sheltered treasures from the British Museum and other great collections, among them an original Magna Carta of 1215, drawings by Leonardo da Vinci and paintings by Michelangelo.[[cite:g22-walescom-nlw]]",
        "## Visiting",
        "Entry to the Library is free, and many of its national treasures are shown in the Hengwrt exhibition room.[[cite:g33-nlw-about,g39-walescom-nlw]]",
    ],
    cy=[
        "Saif Llyfrgell Genedlaethol Cymru ar Riw Penglais uwchben Aberystwyth. Fel llyfrgell adnau cyfreithiol Cymru mae’n cadw dros chwe miliwn o destunau, ac mae ganddi Lyfr Du Caerfyrddin, y llawysgrif hynaf sydd wedi goroesi a ysgrifennwyd yn gyfan gwbl yn Gymraeg.[[cite:g33-nlw-about,g22-walescom-nlw,g03-nlw-black,g03-indep-black]]",
        "|| Sefydlwyd | Siarter frenhinol, 19 Mawrth 1907[[cite:g33-nlw-about,g33-gazette-1955]]",
        "|| Carreg sylfaen | 1911[[cite:g33-gazette-1955,g22-walescom-nlw]]",
        "|| Adnau cyfreithiol | Dros chwe miliwn o destunau[[cite:g22-walescom-nlw]]",
        "## Llyfrgell a dalwyd gan y bobl",
        "Dechreuodd yr ymgyrch o ddifrif am lyfrgell genedlaethol yn 1873, gyda phwyllgor a gasglai ddeunydd Cymraeg yng Ngholeg y Brifysgol yn Aberystwyth. Daeth yr arian i raddau helaeth o roddion dros 100,000 o ddynion a merched cyffredin Cymru.[[cite:g33-nlw-about,g22-walescom-nlw]]",
        "## Pam Aberystwyth",
        "Enillodd Aberystwyth frwydr ffyrnig â Chaerdydd. Roedd Syr John Williams wedi addo ei gasgliad, llawysgrifau Peniarth yn bennaf oll, pe deuai’r llyfrgell i Aberystwyth, ac ym mis Ionawr 1909 trosglwyddodd lawysgrifau Peniarth a Llansteffan a’r rhan fwyaf o’i lyfrau.[[cite:g22-walescom-nlw,g33-nlw-about,pi-sjw-dwb]]",
        "## Yr adeilad ar Benglais",
        "Gosododd y Brenin Siôr V a’r Frenhines Mary gerrig sylfaen adeilad Sidney Greenslade yn 1911, a symudwyd i mewn iddo gyntaf yn 1916. Agorodd y Brenin Siôr VI y bloc canol yn 1937, a gorffennwyd rhan olaf y cynllun gwreiddiol yn 1955.[[cite:g33-gazette-1955,g22-coflein-nlw]]",
        "## Trysorau Cymru",
        "Yma mae’r llyfr cyntaf a argraffwyd yn Gymraeg, Yny lhyvyr hwnn o 1546, a llawysgrifau mawr Cymru: Llyfr Du Caerfyrddin, Llyfr Taliesin, Llyfr Gwyn Rhydderch, Llyfr Du’r Waun a Llawysgrif Hendregadredd.[[cite:g49-pcw-ylh,bk-yny-nlw,g03-nlw-black,nlw-taliesin,nlw-white,grant-chirk,g45-owen-laws,nlw-hendregadredd]]",
        "## Lloches adeg rhyfel",
        "Yn yr Ail Ryfel Byd cysgododd twnnel a godwyd yn arbennig ger y Llyfrgell drysorau o’r Amgueddfa Brydeinig a chasgliadau mawr eraill, yn eu plith Magna Carta gwreiddiol o 1215, darluniau gan Leonardo da Vinci a phaentiadau gan Michelangelo.[[cite:g22-walescom-nlw]]",
        "## Ymweld",
        "Mae mynediad i’r Llyfrgell am ddim, a dangosir llawer o’i thrysorau cenedlaethol yn ystafell arddangos Hengwrt.[[cite:g33-nlw-about,g39-walescom-nlw]]",
    ],
)

CITES["lp-hafod-wiki"] = wp("Hafod Copperworks", "Hafod_Copperworks",
                          "The remains of the Hafod-Morfa Copperworks, developed by Vivian & Sons, a core Grade II listed building and other Grade II listed structures on a 12-acre site on the banks of the River Tawe at Hafod, Swansea; the Hafod works was founded in 1810 by the Cornishman John Vivian, and in the 19th century was the largest copper works in the world, employing over 1,000 people; the rival Morfa works was set up in 1835 by Williams, Foster & Co., and the two sites were joined in 1924; by 1823, 10,000 of Swansea’s 15,000 people were supported by the copper industry; by 1883 there were 124 works, 12 of them copper works, in the Lower Swansea Valley; the former rolling mills became the Landore Collection Centre of Swansea Museum; the Musgrave and Vivian engine houses have been made safe; in 2019 plans for a Penderyn distillery and visitor centre on the Morfa side were approved, part-funded by a £3.75m National Lottery Heritage Fund grant.",
                          "Olion Gwaith Copr Hafod-Morfa, a ddatblygwyd gan Vivian a’i Feibion, adeilad craidd rhestredig Gradd II a strwythurau rhestredig Gradd II eraill ar safle 12 erw ar lan afon Tawe yn yr Hafod, Abertawe; sefydlwyd gwaith yr Hafod yn 1810 gan John Vivian o Gernyw, ac yn y 19eg ganrif hwn oedd gwaith copr mwyaf y byd, yn cyflogi dros 1,000 o bobl; sefydlwyd gwaith cystadleuol y Morfa yn 1835 gan Williams, Foster & Co., ac unwyd y ddau safle yn 1924; erbyn 1823 roedd 10,000 o 15,000 o bobl Abertawe yn cael eu cynnal gan y diwydiant copr; erbyn 1883 roedd 124 o weithfeydd, 12 ohonynt yn weithfeydd copr, yng Nghwm Tawe Isaf; daeth yr hen felinau rholio yn Ganolfan Gasgliadau Glandŵr Amgueddfa Abertawe; gwnaed tai injan Musgrave a Vivian yn ddiogel; yn 2019 cymeradwywyd cynlluniau i ddistyllfa a chanolfan ymwelwyr Penderyn ar ochr y Morfa, gyda grant o £3.75m gan Gronfa Dreftadaeth y Loteri Genedlaethol.")
LONG["hafod"] = dict(
    en=[
        "On the banks of the Tawe at Hafod, in Swansea, stand the remains of the Hafod and Morfa copperworks. In the 19th century the Hafod works was the largest copper works in the world, with 1,000 people working on the site.[[cite:g76-bbc-hafod-grant,vsb-hafod,op-commodities]]",
        "|| Founded | 1810, by Vivian and Sons[[cite:g76-bbc-hafod-grant,vsb-hafod]]",
        "|| Closed | 1980[[cite:g76-bbc-hafod-grant]]",
        "|| Site | 12 acres, with 12 Grade II listed buildings and structures[[cite:g76-bbc-hafod-preserve]]",
        "## The Vivians of Hafod",
        "The Vivian family, of Vivian and Sons, opened the Hafod works in 1810 and ran it until 1924. Ore came first from Cornwall and then from Chile and Australia, and Captain David Morgan brought ore home from Chile.[[cite:vsb-hafod,g76-bbc-hafod-grant]]",
        "## A town of copper",
        "Copper was by far the biggest source of industrial work in Swansea between 1750 and about 1880, and Swansea led the world in copper smelting until the 1870s. Next door to the Hafod rose the rival Morfa works, a rolling mill from 1828 and smelting copper from 1835.[[cite:g76-bbc-hafod-2010,ref-copperopolis,op-cadw]]",
        "## The works today",
        "The works closed in 1980, and only a few of the buildings of the Hafod-Morfa copperworks survive. Preservation work has begun on the old laboratory and power house.[[cite:g76-bbc-hafod-grant,op-swanuni,g76-bbc-hafod-preserve]]",
        "## Visiting",
        "Today Penderyn has a whisky distillery at the copperworks, opened in 2023 in Swansea’s Heritage Quarter, a fitting home given the city’s centuries of copper craft.[[cite:g32-penderyn]]",
    ],
    cy=[
        "Ar lan afon Tawe yn yr Hafod, Abertawe, saif olion gweithfeydd copr yr Hafod a’r Morfa. Yn y 19eg ganrif gwaith yr Hafod oedd gwaith copr mwyaf y byd, gyda 1,000 o bobl yn gweithio ar y safle.[[cite:g76-bbc-hafod-grant,vsb-hafod,op-commodities]]",
        "|| Sefydlwyd | 1810, gan Vivian a’i Feibion[[cite:g76-bbc-hafod-grant,vsb-hafod]]",
        "|| Caeodd | 1980[[cite:g76-bbc-hafod-grant]]",
        "|| Safle | 12 erw, gyda 12 adeilad a strwythur rhestredig Gradd II[[cite:g76-bbc-hafod-preserve]]",
        "## Vivianiaid yr Hafod",
        "Agorodd teulu Vivian, o Vivian a’i Feibion, waith yr Hafod yn 1810 a’i redeg hyd 1924. Deuai’r mwyn yn gyntaf o Gernyw ac yna o Chile ac Awstralia, a daeth y Capten David Morgan â mwyn adref o Chile.[[cite:vsb-hafod,g76-bbc-hafod-grant]]",
        "## Tref y copr",
        "Copr oedd y ffynhonnell fwyaf o bell ffordd o waith diwydiannol yn Abertawe rhwng 1750 a thua 1880, ac Abertawe a arweiniai’r byd mewn toddi copr hyd y 1870au. Drws nesaf i’r Hafod cododd gwaith cystadleuol y Morfa, melin rolio o 1828 a gwaith toddi copr o 1835.[[cite:g76-bbc-hafod-2010,ref-copperopolis,op-cadw]]",
        "## Y gwaith heddiw",
        "Caeodd y gwaith yn 1980, a dim ond ychydig o adeiladau gwaith copr yr Hafod-Morfa sydd wedi goroesi. Mae gwaith diogelu wedi dechrau ar yr hen labordy a’r tŷ pŵer.[[cite:g76-bbc-hafod-grant,op-swanuni,g76-bbc-hafod-preserve]]",
        "## Ymweld",
        "Heddiw mae gan Penderyn ddistyllfa wisgi yn y gwaith copr, a agorwyd yn 2023 yn Chwarter Treftadaeth Abertawe, cartref addas o gofio canrifoedd crefft gopr y ddinas.[[cite:g32-penderyn]]",
    ],
)

CITES["lp-westgate-wiki"] = wp("Newport Rising", "Newport_Rising",
                          "The Newport Rising, the last large-scale armed rising in Wales, by Chartists whose demands included democracy and the right to vote with a secret ballot; Chartism in Wales began with the founding of the Carmarthen Working Men’s Association in the autumn of 1836; the People’s Charter of 1838 called for the vote for all men, the secret ballot, a salary for MPs and the vote for those without property, and the House of Commons rejected the first Chartist petition on 12 July 1839; on 4 November 1839 John Frost led a column into Newport from the west, Zephaniah Williams a column from Blackwood and William Jones a column from Pontypool; the columns were to meet at the Welsh Oak at Rogerstone; one whole chapel congregation joined the march; the Chartists came down Stow Hill to the square in front of the Westgate Hotel at about 9.30 am; after a nationwide petitioning campaign the sentences on the three leaders were commuted to transportation for life; Frost was pardoned in 1856 and given a triumphant welcome in Newport; a plaque in St Woolos (now Newport Cathedral) remembers the Chartists buried there; in 1939 the council put up a plaque near Frost’s birthplace, and in the 1960s John Frost Square was named; a 35-metre mosaic mural by Kenneth Budd was made in 1978, and a copy by his son Oliver Budd was unveiled at Rogerstone on 4 November 2019; the Shire Hall at Monmouth keeps the courtroom of the trial; a 26-foot statue of a Chartist stands at Blackwood, near the Chartist Bridge.",
                          "Gwrthryfel Casnewydd, y gwrthryfel arfog mawr olaf yng Nghymru, gan Siartwyr a ofynnai am ddemocratiaeth a’r hawl i bleidleisio drwy bleidlais gudd; dechreuodd Siartiaeth yng Nghymru gyda sefydlu Cymdeithas Gweithwyr Caerfyrddin yn hydref 1836; galwai Siarter y Bobl 1838 am bleidlais i bob dyn, pleidlais gudd, cyflog i aelodau seneddol a phleidlais i rai heb eiddo, a gwrthododd Tŷ’r Cyffredin y ddeiseb Siartaidd gyntaf ar 12 Gorffennaf 1839; ar 4 Tachwedd 1839 arweiniodd John Frost golofn i Gasnewydd o’r gorllewin, Zephaniah Williams golofn o’r Coed-duon a William Jones golofn o Bont-y-pŵl; roedd y colofnau i gyfarfod wrth y Welsh Oak yn Nhŷ-du; ymunodd cynulleidfa capel gyfan â’r orymdaith; daeth y Siartwyr i lawr Stow Hill i’r sgwâr o flaen Gwesty’r Westgate tua 9.30 y bore; wedi ymgyrch ddeisebu drwy’r wlad newidiwyd dedfrydau’r tri arweinydd i alltudiaeth am oes; cafodd Frost bardwn yn 1856 a chroeso buddugoliaethus yng Nghasnewydd; mae plac yn Eglwys Gwynllyw (Eglwys Gadeiriol Casnewydd heddiw) yn cofio’r Siartwyr a gladdwyd yno; yn 1939 gosododd y cyngor blac ger man geni Frost, ac yn y 1960au enwyd Sgwâr John Frost; gwnaed murlun mosaig 35 metr gan Kenneth Budd yn 1978, a dadorchuddiwyd copi gan ei fab Oliver Budd yn Nhŷ-du ar 4 Tachwedd 2019; mae Neuadd y Sir yn Nhrefynwy yn cadw llys yr achos; mae cerflun 26 troedfedd o Siartydd yn y Coed-duon, ger Pont y Siartwyr.")
LONG["westgate"] = dict(
    en=[
        "On 4 November 1839 thousands of Chartists marched into Newport to the Westgate Hotel, asking for the vote for every man. It was the last large-scale armed rising in Wales.[[cite:g76-bbc-westgate-decay,g13-bbc-mural2012,g47-tna-chartism]]",
        "|| The march | 4 November 1839[[cite:g13-pcw-woolos,pi-frost-dwb]]",
        "|| Leaders | John Frost, Zephaniah Williams, William Jones[[cite:pi-frost-dwb,g76-dwb-zephaniah]]",
        "|| Statues | In the city centre[[cite:g76-bbc-mural-flynn]]",
        "## The People’s Charter",
        "The People’s Charter asked for the vote for every man of twenty-one, a secret ballot and payment for members of parliament, and the Chartists brought their first great petition to Parliament in 1839. In Wales the first Chartist meeting was held at Newtown in 1838, and in Monmouthshire the Working Men’s Association met at the house of Zephaniah Williams at Blaina.[[cite:g47-tna-chartism,g02-coflein-newtown,g76-dwb-zephaniah]]",
        "## Three columns",
        "On the night of 3 November the marchers set out in three columns: John Frost led one from Blackwood, Zephaniah Williams one from near Nant-y-glo and William Jones one from Pontypool. The stormy night upset their plans, and in front of the Westgate Hotel they were fired on by troops placed there about half an hour before.[[cite:pi-frost-dwb,g76-dwb-zephaniah]]",
        "## John Frost",
        "John Frost was born in Newport and became a councillor, a magistrate and Mayor of the town, and in 1838 he joined the Chartists. After the rising the three leaders were condemned to death, but the sentence was changed to transportation for life, and Frost came home with a full pardon in 1856 and worked for political reform until his death at 93.[[cite:pi-frost-dwb,g13-bbc-mural2012]]",
        "## Remembering the Chartists",
        "The ten men shot before the Westgate lie in the churchyard of St Woolos, now Newport Cathedral. In 1978 Kenneth Budd made a great 35-metre mosaic of the rising in a subway off John Frost Square; when it was taken down in 2013 a new mural took its place elsewhere in the city six years later, and Chartist statues stand in the city centre.[[cite:g13-pcw-woolos,g13-morden-woolos,g63-newport-cathedral,g13-bbc-mural2013,g76-bbc-westgate-bullets,g76-bbc-mural-flynn]]",
        "## Visiting",
        "Chartist statues stand in the centre of Newport, and in the stone pillars of the Westgate are bullet holes from 1839. At Monmouth the Shire Hall keeps the courtroom where the leaders were condemned, and at Blackwood the Chartist Bridge is named for the town’s part in the rising.[[cite:g76-bbc-mural-flynn,g76-bbc-westgate-bullets,g09-bbc-shirehall,g09-coflein-chartistbridge]]",
    ],
    cy=[
        "Ar 4 Tachwedd 1839 gorymdeithiodd miloedd o Siartwyr i Gasnewydd at Westy’r Westgate, gan ofyn am bleidlais i bob dyn. Hwn oedd y gwrthryfel arfog mawr olaf yng Nghymru.[[cite:g76-bbc-westgate-decay,g13-bbc-mural2012,g47-tna-chartism]]",
        "|| Yr orymdaith | 4 Tachwedd 1839[[cite:g13-pcw-woolos,pi-frost-dwb]]",
        "|| Arweinwyr | John Frost, Zephaniah Williams, William Jones[[cite:pi-frost-dwb,g76-dwb-zephaniah]]",
        "|| Cerfluniau | Yng nghanol y ddinas[[cite:g76-bbc-mural-flynn]]",
        "## Siarter y Bobl",
        "Gofynnai Siarter y Bobl am bleidlais i bob dyn un ar hugain oed, pleidlais gudd a thâl i aelodau seneddol, a daeth y Siartwyr â’u deiseb fawr gyntaf i’r Senedd yn 1839. Yng Nghymru cynhaliwyd y cyfarfod Siartaidd cyntaf yn y Drenewydd yn 1838, ac yn sir Fynwy cyfarfu Cymdeithas y Gweithwyr yn nhŷ Zephaniah Williams yn Blaenau.[[cite:g47-tna-chartism,g02-coflein-newtown,g76-dwb-zephaniah]]",
        "## Tair colofn",
        "Nos 3 Tachwedd cychwynnodd yr orymdaith mewn tair colofn: arweiniodd John Frost un o’r Coed-duon, Zephaniah Williams un o gyffiniau Nant-y-glo a William Jones un o Bont-y-pŵl. Drysodd y noson stormus eu cynlluniau, ac o flaen Gwesty’r Westgate taniwyd arnynt gan filwyr a osodwyd yno tua hanner awr ynghynt.[[cite:pi-frost-dwb,g76-dwb-zephaniah]]",
        "## John Frost",
        "Ganed John Frost yng Nghasnewydd a daeth yn gynghorydd, yn ynad ac yn Faer y dref, ac yn 1838 ymunodd â’r Siartwyr. Wedi’r gwrthryfel condemniwyd y tri arweinydd i farwolaeth, ond newidiwyd y ddedfryd i alltudiaeth am oes, a daeth Frost adref â phardwn llawn yn 1856 a gweithio dros ddiwygio gwleidyddol hyd ei farw yn 93 oed.[[cite:pi-frost-dwb,g13-bbc-mural2012]]",
        "## Cofio’r Siartwyr",
        "Gorwedd y deg dyn a saethwyd o flaen y Westgate ym mynwent Gwynllyw, Eglwys Gadeiriol Casnewydd heddiw. Yn 1978 gwnaeth Kenneth Budd fosaig mawr 35 metr o’r gwrthryfel mewn tanffordd oddi ar Sgwâr John Frost; pan dynnwyd ef i lawr yn 2013 daeth murlun newydd yn ei le mewn man arall yn y ddinas chwe blynedd yn ddiweddarach, ac mae cerfluniau Siartaidd yng nghanol y ddinas.[[cite:g13-pcw-woolos,g13-morden-woolos,g63-newport-cathedral,g13-bbc-mural2013,g76-bbc-westgate-bullets,g76-bbc-mural-flynn]]",
        "## Ymweld",
        "Saif cerfluniau Siartaidd yng nghanol Casnewydd, ac ym mhileri carreg y Westgate mae tyllau bwledi o 1839. Yn Nhrefynwy mae Neuadd y Sir yn cadw’r llys lle condemniwyd yr arweinwyr, ac yn y Coed-duon mae Pont y Siartwyr wedi’i henwi ar ôl rhan y dref yn y gwrthryfel.[[cite:g76-bbc-mural-flynn,g76-bbc-westgate-bullets,g09-bbc-shirehall,g09-coflein-chartistbridge]]",
    ],
)

CITES["lp-tonypandy-wiki"] = wp("Tonypandy riots", "Tonypandy_riots",
                          "The Tonypandy riots of November 1910 in the Rhondda, during the Cambrian Combine strike; the Combine, under D. A. Thomas, employed about 12,000 miners in the Rhondda; the miners said the new Bute seam at the Ely Pit, Penygraig, was harder and more dangerous to work and asked 2s 6d a ton, against the company’s 1s 9d; a lock-out closed the Ely Pit to all 950 workers on 1 September 1910; on 1 November all 12,000 men of the Combine came out in solidarity with the Ely Pit men; by 6 November the strikers had shut every local pit except Llwynypia; Home Secretary Winston Churchill’s decision to deploy the military caused lasting resentment in Wales; women and children took part in great numbers; when thirteen miners from Gilfach Goch were tried in December, up to 10,000 men marched in their support; the events found expression in Cwmardy (1937), the novel of Lewis Jones, studied as a significant work of working-class literature; the strike ended in August 1911.",
                          "Terfysgoedd Tonypandy, Tachwedd 1910, yn y Rhondda, yn ystod streic y Cambrian Combine; cyflogai’r Combine, dan D. A. Thomas, tua 12,000 o lowyr yn y Rhondda; dywedai’r glowyr fod gwythïen newydd y Bute ym Mhwll Ely, Pen-y-graig, yn galetach ac yn fwy peryglus i’w gweithio a gofynnent 2s 6c y dunnell, yn erbyn 1s 9c y cwmni; caeodd cloi allan Bwll Ely i bob un o’r 950 o weithwyr ar 1 Medi 1910; ar 1 Tachwedd daeth pob un o 12,000 o ddynion y Combine allan mewn undod â dynion Pwll Ely; erbyn 6 Tachwedd roedd y streicwyr wedi cau pob pwll lleol ond Llwynypia; achosodd penderfyniad yr Ysgrifennydd Cartref Winston Churchill i anfon y fyddin ddicter hirhoedlog yng Nghymru; cymerodd gwragedd a phlant ran mewn niferoedd mawr; pan brofwyd tri ar ddeg o lowyr o Gilfach Goch ym mis Rhagfyr, gorymdeithiodd hyd at 10,000 o ddynion i’w cefnogi; cafodd y digwyddiadau fynegiant yn Cwmardy (1937), nofel Lewis Jones, a astudir fel gwaith pwysig o lenyddiaeth y dosbarth gweithiol; daeth y streic i ben ym mis Awst 1911.")
LONG["tonypandy"] = dict(
    en=[
        "In 1910 the miners of Tonypandy and the Rhondda stood together in the Cambrian Combine strike. When the men of one pit were locked out, twelve thousand came out beside them.[[cite:g08-bbc-tonypandyblog,g33-ics-tonypandy]]",
        "|| Lock-out at the Ely Pit | 1 September 1910[[cite:g33-ics-tonypandy]]",
        "|| Out in support | About 12,000 miners, 1 November 1910[[cite:g08-bbc-tonypandyblog,g22-rct-tonypandy]]",
        "|| Strike ended | August 1911[[cite:g22-rct-tonypandy,g33-bbc-tonypandy]]",
        "## A hard seam",
        "At the Ely Pit in Penygraig the miners said the new Bute seam was hard to work, with many “abnormal places”, and asked for two shillings and ninepence a ton. When talks failed, a lock-out shut all 950 men out of the pit on 1 September 1910.[[cite:g22-rct-tonypandy,g08-bbc-tonypandyblog,g33-ics-tonypandy]]",
        "## Twelve thousand together",
        "On 1 November all twelve thousand men of the Cambrian Combine came out in solidarity with the men of the Ely Pit, and soon Llwynypia was the only pit still working. Miners’ wives and children joined the pickets.[[cite:g08-bbc-tonypandyblog,g33-bbc-tonypandy,g22-rct-tonypandy]]",
        "## Troops in the Rhondda",
        "Police came from Glamorgan, Bristol, Swansea, Gloucester and London, and the Home Secretary, Winston Churchill, allowed troops to be sent, the 18th Hussars and the Lancashire Fusiliers. His decision left lasting resentment in Wales.[[cite:g33-bbc-tonypandy,g33-ics-tonypandy,g22-ics-tonypandy,g22-bbc-churchilllines]]",
        "## Standing by their own",
        "When thirteen miners from Gilfach Goch were put on trial in December, up to ten thousand men marched in their support. The strike went on until August 1911.[[cite:g22-rct-tonypandy,g22-bbc-churchilllines]]",
        "## Cwmardy",
        "The writer Lewis Jones, who worked at the coal face in the Cambrian Colliery, told the story of those days in Cwmardy, a vivid novel of the famous Cambrian Combine strike.[[cite:g22-dwb-lewisjones]]",
    ],
    cy=[
        "Yn 1910 safodd glowyr Tonypandy a’r Rhondda gyda’i gilydd yn streic y Cambrian Combine. Pan gloëd dynion un pwll allan, daeth deuddeng mil allan wrth eu hochr.[[cite:g08-bbc-tonypandyblog,g33-ics-tonypandy]]",
        "|| Cloi allan ym Mhwll Ely | 1 Medi 1910[[cite:g33-ics-tonypandy]]",
        "|| Allan i’w cefnogi | Tua 12,000 o lowyr, 1 Tachwedd 1910[[cite:g08-bbc-tonypandyblog,g22-rct-tonypandy]]",
        "|| Diwedd y streic | Awst 1911[[cite:g22-rct-tonypandy,g33-bbc-tonypandy]]",
        "## Gwythïen galed",
        "Ym Mhwll Ely ym Mhen-y-graig dywedai’r glowyr fod gwythïen newydd y Bute yn anodd ei gweithio, gyda llawer o “fannau annormal”, a gofynnent am ddau swllt a naw ceiniog y dunnell. Pan fethodd y trafod, cloëd pob un o’r 950 o ddynion allan o’r pwll ar 1 Medi 1910.[[cite:g22-rct-tonypandy,g08-bbc-tonypandyblog,g33-ics-tonypandy]]",
        "## Deuddeng mil gyda’i gilydd",
        "Ar 1 Tachwedd daeth pob un o ddeuddeng mil o ddynion y Cambrian Combine allan mewn undod â dynion Pwll Ely, a chyn hir Llwynypia oedd yr unig bwll a weithiai o hyd. Ymunodd gwragedd a phlant y glowyr â’r picedwyr.[[cite:g08-bbc-tonypandyblog,g33-bbc-tonypandy,g22-rct-tonypandy]]",
        "## Milwyr yn y Rhondda",
        "Daeth heddlu o Forgannwg, Bryste, Abertawe, Caerloyw a Llundain, a chaniataodd yr Ysgrifennydd Cartref, Winston Churchill, anfon milwyr, yr 18th Hussars a’r Lancashire Fusiliers. Gadawodd ei benderfyniad ddicter hirhoedlog yng Nghymru.[[cite:g33-bbc-tonypandy,g33-ics-tonypandy,g22-ics-tonypandy,g22-bbc-churchilllines]]",
        "## Sefyll gyda’u pobl",
        "Pan roddwyd tri ar ddeg o lowyr o Gilfach Goch ar brawf ym mis Rhagfyr, gorymdeithiodd hyd at ddeng mil o ddynion i’w cefnogi. Parhaodd y streic hyd fis Awst 1911.[[cite:g22-rct-tonypandy,g22-bbc-churchilllines]]",
        "## Cwmardy",
        "Adroddodd y llenor Lewis Jones, a weithiai ar y ffas yng Nglofa’r Cambrian, hanes y dyddiau hynny yn Cwmardy, nofel fyw am streic enwog y Cambrian Combine.[[cite:g22-dwb-lewisjones]]",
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
        "Senghennydd lies at the head of Cwm Aber, to the north of Caerffili. Here, on 14 October 1913, 439 miners and a rescuer were lost in the explosion at the Universal Colliery, and here today stands the Welsh national memorial to all who died in the mining disasters of Wales.[[cite:g22-aber-trail,g76-aber-disaster,g22-mw-enquiry,g09-cadw-senghenydd]]",
        "|| 14 October 1913 | 439 miners and a rescuer[[cite:g22-mw-enquiry,g09-cadw-senghenydd]]",
        "|| National memorial | Opened on the centenary, 2013[[cite:g09-cadw-senghenydd]]",
        "|| Bronze | A rescue worker aiding a survivor[[cite:g09-cadw-senghenydd]]",
        "## A village made by coal",
        "The Universal Steam Coal Company sank the first shaft at Senghenydd in 1891, and full production from the Lancaster and York shafts began five years later. Before the First World War Welsh coal was in unprecedented demand, most of it for the battleships of the Royal Navy, and the village grew as a ribbon of terraced houses along the valley; on the morning of the explosion nearly 950 men were at work below ground.[[cite:g09-aber-universal,g72-aber-universal,g22-aber-trail]]",
        "## The rescuers",
        "Rescue teams came from places such as Crumlin and Aberdare and worked on through roof falls and raging fires, even after one of them was killed, and they found men and boys still alive in the wreckage. The rescue went on for three weeks.[[cite:g33-aber-rescue,g76-aber-disaster]]",
        "## Remembered in Welsh",
        "The novelist Rhydwen Williams told the story of Senghennydd in Amser i Wylo in 1986, and Gareth F. Williams wrote of it for young readers in Cwmwl dros y Cwm in 2013.[[cite:lp-senghennydd-cy]]",
        "## The memorials",
        "There are several memorials to the men and boys of Senghennydd: one stands at Ysgol Gynradd Nant-y-parc, on the site of the old pit, and another at the local comprehensive school. In the churchyard of St Ilan are many graves of miners killed in 1901 and 1913.[[cite:g76-aber-disaster,g22-aber-trail]]",
        "## Visiting",
        "In Senghennydd lies the National Mining Disaster Memorial Garden of Wales, opened on the centenary in 2013, with a wall of remembrance for 1901 and 1913 and a tile for each of the 152 mining disasters of Wales. Its bronze shows a rescue worker coming to the aid of a survivor.[[cite:g09-cadw-senghenydd]]",
    ],
    cy=[
        "Saif Senghennydd ym mhen uchaf Cwm Aber, i’r gogledd o Gaerffili. Yma, ar 14 Hydref 1913, collwyd 439 o lowyr ac un achubwr yn y danchwa yng Nglofa’r Universal, ac yma heddiw saif cofeb genedlaethol Cymru i bawb a fu farw yn nhrychinebau glofaol Cymru.[[cite:g22-aber-trail,g76-aber-disaster,g22-mw-enquiry,g09-cadw-senghenydd]]",
        "|| 14 Hydref 1913 | 439 o lowyr ac un achubwr[[cite:g22-mw-enquiry,g09-cadw-senghenydd]]",
        "|| Cofeb genedlaethol | Agorwyd ar y canmlwyddiant, 2013[[cite:g09-cadw-senghenydd]]",
        "|| Efydd | Achubwr yn cynorthwyo un a oroesodd[[cite:g09-cadw-senghenydd]]",
        "## Pentref a wnaed gan lo",
        "Suddodd y Universal Steam Coal Company siafft gyntaf Senghennydd yn 1891, a dechreuodd cynhyrchu llawn o siafftiau Lancaster ac York bum mlynedd yn ddiweddarach. Cyn y Rhyfel Byd Cyntaf roedd galw digynsail am lo Cymru, y rhan fwyaf ohono ar gyfer llongau rhyfel y Llynges Frenhinol, a thyfodd y pentref yn rhuban o dai teras ar hyd y cwm; ar fore’r danchwa roedd bron i 950 o ddynion wrth eu gwaith dan ddaear.[[cite:g09-aber-universal,g72-aber-universal,g22-aber-trail]]",
        "## Yr achubwyr",
        "Daeth timau achub o leoedd fel Crymlyn ac Aberdâr a gweithio ymlaen drwy gwympiadau to a thanau ffyrnig, hyd yn oed wedi i un ohonynt gael ei ladd, a chawsant ddynion a bechgyn yn fyw o hyd yn y difrod. Parhaodd yr achub am dair wythnos.[[cite:g33-aber-rescue,g76-aber-disaster]]",
        "## Ei gofio yn Gymraeg",
        "Adroddodd y nofelydd Rhydwen Williams hanes Senghennydd yn Amser i Wylo yn 1986, ac ysgrifennodd Gareth F. Williams amdano i ddarllenwyr ifanc yn Cwmwl dros y Cwm yn 2013.[[cite:lp-senghennydd-cy]]",
        "## Y cofebion",
        "Mae sawl cofeb i ddynion a bechgyn Senghennydd: saif un yn Ysgol Gynradd Nant-y-parc, ar safle’r hen bwll, ac un arall yn yr ysgol gyfun leol. Ym mynwent Sant Ilan mae llawer o feddau glowyr a laddwyd yn 1901 ac 1913.[[cite:g76-aber-disaster,g22-aber-trail]]",
        "## Ymweld",
        "Yn Senghennydd mae Gardd Goffa Genedlaethol Trychinebau Glofaol Cymru, a agorwyd ar y canmlwyddiant yn 2013, gyda wal goffa i 1901 ac 1913 a theilsen i bob un o 152 trychineb glofaol Cymru. Mae ei hefydd yn dangos achubwr yn dod i gymorth un a oroesodd.[[cite:g09-cadw-senghenydd]]",
    ],
)
