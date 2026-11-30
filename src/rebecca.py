# Rebecca’s Roads: Land, Tolls and Rural Revolt: the companion long read to the Rebecca rides event page and Twm
# Carnabwth’s page, at /en/long-reads/rebecca-riots and /cy/erthyglau/helyntion-beca (CY_NAMES in src/routes.py), with its
# pictures, sources and reading list. Ifan sent a draft plan on 18 November 2026; it was used as a brief only.
# The text is in src/rebecca_en.py and src/rebecca_cy.py (paragraph for paragraph).
# features.py adds STORY; cites.py adds CITES; build.py adds REFS; pictures.py adds TOP.
#
# Checked 18 November 2026: every source was read in full (fetched on Ifan's PC, the cloud cannot reach these sites).
# What the plan had that did not stand, and was changed or left out:
#  - the sentences on John Jones (Shoni Sgubor-fawr) and David Davies (Dai’r Cantwr): the museum pack dates them
#    27 December 1843, the Dictionary of Welsh Biography 22 December; the page says "December 1843".
#  - "magistrates retained influence over appointments": Rees (2011) says the members of the new roads boards were
#    nominated by the magistrates at Quarter Sessions; that is what the page says.
#  - the plan's lines that Twm Carnabwth's part was exaggerated, and the change to his own page, are left out (Ifan's
#    rule: nothing negative about figures of Welsh history). The page says how Welsh tradition remembers him.
#  - the Illustrated London News drawing is dated only "1843" (Bangor University); its issue was not checked.
from refs import P as _O, B as _B, W as _W
from rebecca_en import P as _EN
from rebecca_cy import P as _CY

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page: Rebecca and her daughters at a gate, from the Illustrated London News, 1843
TOP = "Rebecca Riots, drawing from the Illustrated London News.png"
TOP_CREDIT = ("Illustrated London News", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
              "Rebecca and her daughters at a tollgate, a drawing from the Illustrated London News, 1843",
              "Beca a’i merched wrth dollborth, llun o’r Illustrated London News, 1843")

FIGS = {
    "notice": _f("Toll Notice - National History Museum of Wales, St Fagans - geograph.org.uk - 659495.jpg", "Rudi Winter", _SA2,
                 "The table of tolls from the South Gate at Aberystwyth, now on the tollhouse at St Fagans: a charge for every horse, cart, cow and sheep",
                 "Rhestr tollau Porth y De yn Aberystwyth, bellach ar y tollty yn Sain Ffagan: tâl am bob ceffyl, cart, buwch a dafad", 480, 640),
    "memorial": _f("Rebecca memorial, Efailwen - geograph.org.uk - 1709236.jpg", "ceridwen", _SA2,
                   "The Rebecca memorial at Efail-wen, where the tollgate stood that Rebecca’s daughters pulled down in 1839",
                   "Cofeb Beca yn Efail-wen, lle safai’r dollborth a dynnodd Merched Beca i lawr yn 1839", 800, 600),
    "plaque": _f("Rebecca plaque - geograph.org.uk - 1709246.jpg", "ceridwen", _SA2,
                 "The plaque on the Efail-wen memorial: Rebecca on horseback, an axe in one hand and a torch in the other",
                 "Y plac ar gofeb Efail-wen: Beca ar gefn ceffyl, bwyell yn un llaw a ffagl yn y llall", 600, 800),
    "carmarthen": _f("Merched Becca 1843 The Rebecca Riots- Carmarthen - geograph.org.uk - 2597215.jpg", "David Dixon", _SA2,
                     "Merched Beca, 1843, remembered in Carmarthen",
                     "Merched Beca, 1843, yn cael eu cofio yng Nghaerfyrddin", 640, 480),
    "tollhouse": _f("Penparcau tollhouse, St Fagans.jpg", "Dave Snowden", _SA2,
                    "The tollhouse from Penparcau, Aberystwyth, built in 1771 and rebuilt at St Fagans National Museum of History",
                    "Y tollty o Benparcau, Aberystwyth, a godwyd yn 1771 ac a ailgodwyd yn Amgueddfa Werin Sain Ffagan", 4747, 3144),
    "inside": _f("SFNHM - Tollhouse Innenraum.jpg", "Wolfgang Sauber", _SA3,
                 "Inside the tollhouse at St Fagans, furnished as it was in 1843, the year of Rebecca",
                 "Y tu mewn i’r tollty yn Sain Ffagan, wedi’i ddodrefnu fel yr oedd yn 1843, blwyddyn Beca", 2560, 1712),
    "figures": _f("Wooden carved figures commemorating the 'Rebecca Riots', St Clears - geograph.org.uk - 4710522.jpg", "David Gearing", _SA2,
                  "Carved figures at St Clears remember the Rebecca Riots",
                  "Ffigurau cerfiedig yn Sanclêr yn cofio Terfysgoedd Beca", 800, 600),
}

STORY = dict(id="rebecca-riots", era="industrial", art="torch", mins=14, figs=FIGS,
  people=["twm-carnabwth", "amy-dillwyn"],
  events=["Rebecca rides", "Newport and Rebecca"],
  links=[("event-rebecca-rides.html", "Rebecca rides, on the timeline", "Merched Beca, ar y llinell amser"),
         ("person-twm-carnabwth.html", "Twm Carnabwth", "Twm Carnabwth"),
         ("story-protest.html", "Rebels and risings", "Gwrthryfelwyr a gwrthryfeloedd"),
         ("story-merthyr-rising.html", "Iron, Power and Protest: Merthyr and the Rising of 1831", "Haearn, Grym a Phrotest: Merthyr a Gwrthryfel 1831"),
         ("battle-the-rebecca-riots.html", "The Rebecca Riots, night by night", "Helyntion Beca, noson wrth noson"),
         ("battle-the-newport-rising.html", "The Newport Rising, 1839", "Gwrthryfel Casnewydd, 1839"),
         ("story-blue-books.html", "The Treachery of the Blue Books", "Brad y Llyfrau Gleision"),
         ("story-tryweryn.html", "Tryweryn", "Tryweryn"),
         ("era-industrial.html", "Industrial Wales", "Cymru ddiwydiannol")],
  en="Rebecca’s Roads: Land, Tolls and Rural Revolt",
  cy="Ffyrdd Beca: Tir, Tollau a Gwrthryfel Cefn Gwlad",
  sumEn="A gate across a road could stand between a farm and its living. Why the farmers of the south-west rose against the tollgates from 1839 to 1844: Efail-wen and Twm Carnabwth, the march on Carmarthen, the great meeting on Mynydd Sylen, the night at Pontarddulais, the price of lime, the rewards and sentences, the law of 1844, and the tollhouse you can still visit.",
  sumCy="Gallai clwyd ar draws ffordd sefyll rhwng fferm a’i bywoliaeth. Pam y cododd ffermwyr y de-orllewin yn erbyn y tollbyrth o 1839 hyd 1844: Efail-wen a Thwm Carnabwth, yr ymdaith ar Gaerfyrddin, y cyfarfod mawr ar Fynydd Sylen, y noson ym Mhontarddulais, pris y calch, y gwobrau a’r dedfrydau, deddf 1844, a’r tollty y gallwch ymweld ag ef o hyd.",
  pEn=_EN, pCy=_CY)


# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("rr-bangor", "Lowri Ann Rees, Bangor University", "Lowri Ann Rees, Prifysgol Bangor", "Why men in 19th century Wales dressed as women to protest taxation",
         "Lowri Ann Rees, Senior Lecturer in Modern History, Bangor University (from The Conversation)", "Lowri Ann Rees, Uwch-ddarlithydd mewn Hanes Modern, Prifysgol Bangor (o The Conversation)",
         "Rebecca first appeared on 13 May 1839, when the tollgate at Efailwen was demolished; she emerged again in the winter of 1842, and the protests grew through the summer of 1843; the name may come from Genesis 24:60, but nobody really knows why it was chosen; complaints to magistrates about the tolls were largely ignored; the gentry were magistrates and members of the Turnpike Trusts; the protesters were mostly young tenant farmers, farm servants and labourers, with workers from the industrial districts of Carmarthenshire and Glamorgan; the riots were also a reaction to agricultural depression, failing harvests, rising rents, taxes and the new Poor Law of 1834 and its workhouses, where families were separated; on 19 June 1843 a procession in Carmarthen led to the storming of the workhouse; The Times sent Thomas Campbell Foster to report; Queen Victoria wrote in her journal that she advised the Home Secretary to punish the Rebeccaites; a government inquiry reported in spring 1844 and led to greater regulation of the trusts; new county police forces were set up; about 250 tollhouses and gates were destroyed; Twm Carnabwth is remembered as the leader of the first attack at Efailwen; Rebecca returned on the Wye in the 1870s, and in 1956 Y Seren called on ‘the spirit of Beca’ against the drowning of Cwm Tryweryn.",
         "Ymddangosodd Beca gyntaf ar 13 Mai 1839, pan ddymchwelwyd tollborth Efail-wen; daeth eto yng ngaeaf 1842, a thyfodd y protestiadau drwy haf 1843; efallai fod yr enw’n dod o Genesis 24:60, ond ni ŵyr neb yn iawn pam y’i dewiswyd; anwybyddwyd cwynion i’r ynadon am y tollau gan mwyaf; y bonedd oedd yr ynadon ac aelodau’r Ymddiriedolaethau Tyrpeg; ffermwyr tenant ifanc, gweision fferm a llafurwyr oedd y protestwyr gan mwyaf, gyda gweithwyr o ardaloedd diwydiannol Sir Gaerfyrddin a Morgannwg; roedd yr helyntion hefyd yn ymateb i’r dirwasgiad amaethyddol, cynaeafau gwael, rhenti’n codi, trethi a Deddf newydd y Tlodion 1834 a’i thlotai, lle gwahenid teuluoedd; ar 19 Mehefin 1843 arweiniodd gorymdaith yng Nghaerfyrddin at ymosod ar y tloty; anfonodd The Times Thomas Campbell Foster i adrodd; ysgrifennodd y Frenhines Victoria yn ei dyddiadur iddi gynghori’r Ysgrifennydd Cartref i gosbi’r Becaiaid; adroddodd ymchwiliad y llywodraeth yng ngwanwyn 1844 gan arwain at reoli’r ymddiriedolaethau’n dynnach; sefydlwyd heddluoedd sirol newydd; dinistriwyd tua 250 o dollbyrth a thai tollau; cofir Twm Carnabwth fel arweinydd yr ymosodiad cyntaf yn Efail-wen; daeth Beca yn ôl ar afon Gwy yn yr 1870au, ac yn 1956 galwodd Y Seren am ‘ysbryd Beca’ yn erbyn boddi Cwm Tryweryn.",
         url="https://www.bangor.ac.uk/arts-humanities-and-business/news/why-men-in-19th-century-wales-dressed-as-women-to-protest"),
    _src("rr-hansard", "Hansard, 26 March 1844", "Hansard, 26 Mawrth 1844", "Toll on Lime (Wales)",
         "House of Commons debate, 26 March 1844, vol. 73 (Historic Hansard)", "Dadl Tŷ’r Cyffredin, 26 Mawrth 1844, cyf. 73 (Historic Hansard)",
         "Colonel Thomas Wood, member for Brecknockshire, asked leave to bring in a bill to exempt lime from toll on the turnpike roads of Wales: the poor farmers of Wales had no other manure but lime; ‘the charge for lime for a small cart drawn by two small horses was 2s. 6d. and the toll was 6d. a horse; so that when the lime was brought to the farm the farmer had paid 3s. or 4s. in the shape of toll’; ‘the tolls were most irritating, and were the cause of the late outrages in Wales’; Mr Darby answered that people had lent money to the trusts on the faith of the toll on lime; the House divided, Ayes 68, Noes 42.",
         "Gofynnodd y Cyrnol Thomas Wood, aelod dros Sir Frycheiniog, am ganiatâd i gyflwyno mesur i ryddhau calch rhag toll ar ffyrdd tyrpeg Cymru: nid oedd gan ffermwyr tlawd Cymru unrhyw wrtaith ond calch; ‘the charge for lime for a small cart drawn by two small horses was 2s. 6d. and the toll was 6d. a horse; so that when the lime was brought to the farm the farmer had paid 3s. or 4s. in the shape of toll’; ‘the tolls were most irritating, and were the cause of the late outrages in Wales’; atebodd Mr Darby fod pobl wedi rhoi benthyg arian i’r ymddiriedolaethau ar sail y doll ar galch; rhannodd y Tŷ, 68 o blaid, 42 yn erbyn.",
         url="https://api.parliament.uk/historic-hansard/commons/1844/mar/26/toll-on-lime-wales"),
    _src("rr-tollhouse", "Amgueddfa Cymru", "Amgueddfa Cymru", "The Tollhouse (St Fagans National Museum of History)",
         "Amgueddfa Cymru – Museum Wales, Historic buildings at St Fagans", "Amgueddfa Cymru, Adeiladau hanesyddol Sain Ffagan",
         "Built at Penparcau, Aberystwyth, in 1771, taking traffic south of Aberystwyth and about a quarter of all the tolls in the county; David Jones of Dihewid was the first gatekeeper, from November 1771, and the first tolls were charged on 23 March 1772; it cost £40, four times a mud and thatch cottage; it stayed open until 1889; the Turnpike Trusts used money lent by rich landowners and repaid it from tolls; tenant farmers were often charged more than once a day, on top of rent, tithe and taxes; Merched Beca attacked 250 gates and tollhouses between 1839 and 1844; moved to St Fagans 1962, opened 1968, furnished as in 1843 (item 68.124.1).",
         "Codwyd ym Mhenparcau, Aberystwyth, yn 1771, yn cymryd y drafnidiaeth i’r de o Aberystwyth a thua chwarter holl dollau’r sir; David Jones o Ddihewyd oedd y ceidwad cyntaf, o Dachwedd 1771, a chodwyd y tollau cyntaf ar 23 Mawrth 1772; costiodd £40, pedair gwaith pris bwthyn mwd a gwellt; bu ar agor hyd 1889; defnyddiai’r Ymddiriedolaethau Tyrpeg arian a fenthyciwyd gan dirfeddianwyr cyfoethog a’i dalu’n ôl o’r tollau; codid tâl ar ffermwyr tenant yn aml fwy nag unwaith y dydd, ar ben rhent, degwm a threthi; ymosododd Merched Beca ar 250 o glwydi a thai tollau rhwng 1839 a 1844; symudwyd i Sain Ffagan 1962, agorwyd 1968, wedi’i ddodrefnu fel yn 1843 (eitem 68.124.1).",
         url="https://museum.wales/stfagans/buildings/tollhouse/"),
    _src("rr-pack", "Amgueddfa Cymru, sources", "Amgueddfa Cymru, ffynonellau", "St Fagans source pack: Opposing road tolls past and present",
         "Amgueddfa Cymru – Museum Wales, learning resources (Welsh Baccalaureate)", "Amgueddfa Cymru, adnoddau dysgu (Bagloriaeth Cymru)",
         "Source 1: new gates on the roads raised the cost of bringing in the lime the farmers needed; on 13 May 1839 they attacked the gate at Efailwen, and a few weeks later the gate at Maesgwyn, in women’s clothes, led by a tall man the others called Rebecca. Source 4: a letter of 19 June 1843 to the vicar of Llangrannog, who had been pressing nonconformists to give money towards a church school: ‘you must give the money back, every halfpenny of it … You know that I am the foe of oppression. Yours, Rebecca and her daughters.’ Source 6: on 19 June 1843 a crowd of 2,000 with Rebecca at its head entered Carmarthen and was joined by many poor people of the town. Source 9 (Ross Thomas): poverty, low wages, bad harvests, the new Poor Law with its workhouses, rents and tithes; most magistrates were local landowners. Source 10: the sentence at the Carmarthen Assizes: ‘you John Jones will be transported beyond the seas for the term of your natural life, and that you David Davies be transported for twenty years.’",
         "Ffynhonnell 1: cododd clwydi newydd ar y ffyrdd gost cludo’r calch yr oedd ei angen ar y ffermwyr; ar 13 Mai 1839 ymosodasant ar glwyd Efail-wen, ac ymhen ychydig wythnosau ar glwyd Maesgwyn, mewn dillad merched, dan arweiniad gŵr tal a alwai’r lleill yn Rebecca. Ffynhonnell 4: llythyr 19 Mehefin 1843 at ficer Llangrannog, a fu’n pwyso ar anghydffurfwyr i roi arian at ysgol eglwys: ‘you must give the money back, every halfpenny of it … You know that I am the foe of oppression. Yours, Rebecca and her daughters.’ Ffynhonnell 6: ar 19 Mehefin 1843 daeth tyrfa o 2,000 â Beca ar ei blaen i Gaerfyrddin, ac ymunodd llawer o dlodion y dref â hi. Ffynhonnell 9 (Ross Thomas): tlodi, cyflogau isel, cynaeafau gwael, Deddf newydd y Tlodion a’i thlotai, rhenti a degwm; tirfeddianwyr lleol oedd y rhan fwyaf o’r ynadon. Ffynhonnell 10: y ddedfryd ym Mrawdlys Caerfyrddin: ‘you John Jones will be transported beyond the seas for the term of your natural life, and that you David Davies be transported for twenty years.’",
         url="https://museum.wales/media/38756/StFagans-source.pdf"),
    _src("rr-proclamation", "Amgueddfa Cymru", "Amgueddfa Cymru", "Poster: ‘By the Queen. A proclamation … Victoria R.’ (1992.349/3 a-b)",
         "Amgueddfa Cymru – Museum Wales, collections online", "Amgueddfa Cymru, casgliadau ar-lein",
         "A proclamation by Queen Victoria condemning the Rebecca rioters and offering rewards of £500 for an instigator and £50 for a rioter, 2 October 1843, printed by William Spurrell of Carmarthen; the museum’s item is a photocopy of the poster on two A3 sheets.",
         "Cyhoeddiad gan y Frenhines Victoria yn condemnio terfysgwyr Beca ac yn cynnig gwobrau o £500 am gychwynnydd a £50 am derfysgwr, 2 Hydref 1843, wedi’i argraffu gan William Spurrell o Gaerfyrddin; llungopi o’r poster ar ddwy ddalen A3 yw eitem yr amgueddfa.",
         url="https://museum.wales/collections/online/object/552e008b-b1ea-3d75-a55d-8d15c1b2a497"),
    _src("rr-spectator-1843", "The Spectator, 24 June 1843", "The Spectator, 24 Mehefin 1843", "Rebecca and her Daughters (news of the week)",
         "The Spectator, 24 June 1843, p. 7, abridged from The Times (Spectator Archive)", "The Spectator, 24 Mehefin 1843, t. 7, wedi’i dalfyrru o The Times (Archif y Spectator)",
         "On Monday 19 June the rioters marched into Carmarthen at about noon, headed by a band, thousands on foot, followed by a man dressed as Rebecca and some carrying brooms ‘with which to sweep the foundations of the toll-houses and the Workhouse’, with about 300 farmers on horseback in the rear; outside the town they read a list of their complaints: the removal of all the turnpike gates in the county, the abolition of tithe and the rent-charge in lieu of tithes, the total alteration of the Poor Law, the abolition of church rates and a fair adjustment of rents; they entered the workhouse, and a troop of the 4th Light Dragoons, who had ridden through the night from Cardiff, arrived, read the Riot Act and cleared it; about a hundred were taken prisoner.",
         "Ddydd Llun 19 Mehefin martsiodd y terfysgwyr i Gaerfyrddin tua hanner dydd, gyda band ar y blaen, miloedd ar droed, gŵr wedi’i wisgo fel Beca, a rhai’n cario ysgubau ‘with which to sweep the foundations of the toll-houses and the Workhouse’, a thua 300 o ffermwyr ar gefn ceffyl yn y cefn; y tu allan i’r dref darllenasant restr o’u cwynion: symud pob tollborth yn y sir, diddymu’r degwm a’r rhent-dâl yn lle’r degwm, newid Deddf y Tlodion yn llwyr, diddymu trethi eglwys a gosod rhenti’n deg; aethant i’r tloty, a chyrhaeddodd mintai o’r 4ydd Dragŵns Ysgafn, a farchogodd drwy’r nos o Gaerdydd, darllen y Ddeddf Terfysg a’i glirio; daliwyd tua chant.",
         url="https://archive.spectator.co.uk/article/24th-june-1843/7/gbe-ibrobinres"),
    _src("rr-spectator-1844", "The Spectator, 6 January 1844", "The Spectator, 6 Ionawr 1844", "Carmarthen Assizes closed",
         "The Spectator, 6 January 1844, p. 13 (Spectator Archive)", "The Spectator, 6 Ionawr 1844, t. 13 (Archif y Spectator)",
         "Carmarthen Assizes closed, when the men called Shony Sybor-fawr and Dai-y-cantwr were sentenced to transportation for life and for twenty years; other prisoners were sentenced to imprisonment for six to twelve months.",
         "Daeth Brawdlys Caerfyrddin i ben, pan ddedfrydwyd y dynion a elwid Shony Sybor-fawr a Dai-y-cantwr i’w halltudio am oes ac am ugain mlynedd; carcharwyd carcharorion eraill am chwech i ddeuddeg mis.",
         url="https://archive.spectator.co.uk/article/6th-january-1844/13/carmarthen-assizes-closed-on-monday-when-the-men-c"),
    _src("rr-shoni-dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Jones, John (‘Shoni Sguborfawr’; c.1810 – 1867)",
         "David Williams, Dictionary of Welsh Biography (1959), National Library of Wales", "David Williams, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru",
         "Tried at the Carmarthen assizes and sentenced (22 December 1843) to transportation for life; taken from Carmarthen gaol on 5 February 1844 to the Millbank penitentiary with David Davies, ‘Dai’r Cantwr’ (1812? – 1874); reached Norfolk Island in July 1844 and Van Diemen’s Land (Tasmania) in 1847; died at Port Arthur on 24 December 1867.",
         "Fe’i profwyd ym mrawdlys Caerfyrddin a’i ddedfrydu (22 Rhagfyr 1843) i’w alltudio am oes; aed ag ef o garchar Caerfyrddin ar 5 Chwefror 1844 i benydfa Millbank gyda David Davies, ‘Dai’r Cantwr’ (1812? – 1874); cyrhaeddodd Ynys Norfolk yng Ngorffennaf 1844 a Van Diemen’s Land (Tasmania) yn 1847; bu farw yn Port Arthur ar 24 Rhagfyr 1867.",
         url="https://biography.wales/article/s-JONE-JOH-1811"),
    _src("rr-rees-2011", "Lowri Ann Rees, 2011", "Lowri Ann Rees, 2011", "Paternalism and rural protest: the Rebecca riots and the landed interest of south-west Wales",
         "Lowri Ann Rees, Agricultural History Review 59.1 (2011), pp. 36–60", "Lowri Ann Rees, Agricultural History Review 59.1 (2011), tt. 36–60",
         "With farm prices falling, tenants sought rent reductions of as much as 4s. in the pound; a few landlords lowered rents, many only after a threat from Rebecca; magistrates held a strong belief in a social obligation to the local community; on 23 June 1843 magistrates met the farmers at Newcastle Emlyn and pledged to listen to their grievances. Of 86 convicted Rebeccaites whose occupation was stated, two thirds were farmers, labourers and farm servants, a quarter of them farmers; others were carpenters, shoemakers, tailors, masons, weavers, millers, blacksmiths, fishermen, publicans and colliers; most were in their early twenties (p. 43). Lord Cawdor’s Act of 1844 put the turnpike roads under County and District Roads Boards and equalised the tolls; the members were nominated by the magistrates at Quarter Sessions; the roads improved over the next 30 years (pp. 59–60).",
         "Gyda phrisiau’r fferm yn cwympo, ceisiodd tenantiaid ostwng rhenti cymaint â 4s. y bunt; gostyngodd ychydig o landlordiaid y rhenti, llawer ohonynt dim ond wedi bygythiad gan Beca; credai’r ynadon yn gryf fod ganddynt ddyletswydd gymdeithasol i’r gymuned leol; ar 23 Mehefin 1843 cyfarfu ynadon â’r ffermwyr yng Nghastellnewydd Emlyn ac addo gwrando ar eu cwynion. O 86 o Fecaiaid a gafwyd yn euog lle nodwyd eu gwaith, roedd dwy ran o dair yn ffermwyr, llafurwyr a gweision fferm, chwarter ohonynt yn ffermwyr; roedd eraill yn seiri, cryddion, teilwriaid, seiri maen, gwehyddion, melinwyr, gofaint, pysgotwyr, tafarnwyr a glowyr; roedd y rhan fwyaf yn eu hugeiniau cynnar (t. 43). Rhoddodd Deddf Arglwydd Cawdor 1844 y ffyrdd tyrpeg dan Fyrddau Ffyrdd Sirol a Dosbarth a gwastatáu’r tollau; enwebid yr aelodau gan yr ynadon yn y Sesiwn Chwarter; gwellodd y ffyrdd dros y 30 mlynedd nesaf (tt. 59–60).",
         url="https://www.jstor.org/stable/41330097"),
    _src("rr-nlw", "National Library of Wales", "Llyfrgell Genedlaethol Cymru", "Rebecca Riots, 1839–1844: rewards for information, papers and correspondence (1843–4), NLW MS 22699E",
         "National Library of Wales, archives catalogue", "Llyfrgell Genedlaethol Cymru, catalog yr archifau",
         "Correspondence about, and claims for, the rewards offered for information leading to the conviction of Rebecca rioters; most of the letters are from George Rice Trevor, 4th Baron Dynevor, to William Chambers junior of Llanelli; with copies of the calendar of prisoners for the Carmarthenshire Spring Assizes of 1844 and of proclamations about the riots.",
         "Gohebiaeth am y gwobrau a gynigiwyd am wybodaeth a arweiniai at gael terfysgwyr Beca’n euog, a hawliadau amdanynt; mae’r rhan fwyaf o’r llythyrau gan George Rice Trevor, pedwerydd Barwn Dinefwr, at William Chambers yr ieuengaf o Lanelli; gyda chopïau o restr carcharorion Brawdlys y Gwanwyn Sir Gaerfyrddin 1844 a chyhoeddiadau am yr helyntion.",
         url="https://archives.library.wales/index.php/rebecca-riots-1839-1844-rewards-for-information-papers-and-correspondence-rel-to-1843-4-nlw-ms-22699e"),
    _src("rr-cooke", "South Wales Record Society", "Cymdeithas Cofnodion De Cymru", "The Middleman at Middleton Hall: The Letters of Thomas Herbert Cooke, Land Agent in Rebecca’s Carmarthenshire, 1841–1847",
         "edited by Lowri Ann Rees, South Wales Record Society", "golygwyd gan Lowri Ann Rees, Cymdeithas Cofnodion De Cymru",
         "Cooke came to Porthyrhyd in late summer 1841 as land agent of the Middleton Hall estate; his letters, mostly to his mother, Mrs Charlotte Cooke, in Northamptonshire, record threatening letters, Rebecca’s attacks on tollgates and private property, and encounters with Rebeccaites; printed in full for the first time, with the permission of the National Library of Wales.",
         "Daeth Cooke i Borth-y-rhyd ddiwedd haf 1841 yn asiant tir ystad Neuadd Middleton; mae ei lythyrau, at ei fam, Mrs Charlotte Cooke, yn Swydd Northampton gan mwyaf, yn cofnodi llythyrau bygythiol, ymosodiadau Beca ar dollbyrth ac eiddo preifat, a chyfarfyddiadau â’r Becaiaid; wedi’u hargraffu’n llawn am y tro cyntaf, drwy ganiatâd Llyfrgell Genedlaethol Cymru.",
         url="https://southwalesrecordsociety.co.uk/product/the-middleman-at-middleton-hall-the-letters-of-thomas-herbert-cooke-land-agent-in-rebeccas-carmarthenshire-1841-1847/"),
    _src("rr-stclears", "St Clears Town Council", "Cyngor Tref Sanclêr", "Mermaid Gate",
         "St Clears Town Council, local history and audio trail", "Cyngor Tref Sanclêr, hanes lleol a thaith sain",
         "When the main trust placed a new tollgate near the Mermaid Tavern in St Clears on 18 November 1842 it marked the start of a four-month battle between Rebecca and the authorities; positioned to make it impossible to pass through the area without paying, it was pulled down within hours; smashed a second time on 12 December by seventy to a hundred men in women’s clothes armed with scythes and guns, at midnight; the rebuilt gate torn down on 20 December, and a fourth gate destroyed in April 1843; Rebecca ‘a Welsh Robin Hood’; police and troops were called in, but Rebecca and her daughters were usually one step ahead of the law.",
         "Pan gododd y brif ymddiriedolaeth glwyd newydd ger tafarn y Mermaid yn Sanclêr ar 18 Tachwedd 1842 dechreuodd brwydr bedwar mis rhwng Beca a’r awdurdodau; fe’i tynnwyd i lawr o fewn oriau; ei malu eto ar 12 Rhagfyr gan saith deg i gant o ddynion mewn dillad merched, am hanner nos; ei rhwygo i lawr eto ar 20 Rhagfyr, a phedwaredd glwyd ym mis Ebrill 1843; Beca, ‘Robin Hood Cymreig’.",
         url="https://www.stclearstowncouncil.co.uk/?p=411"),
    _src("rr-sylen", "Llanelli Community Heritage", "Treftadaeth Gymunedol Llanelli", "The Great Meeting / Y Cyfarfod Mawr (blue plaque 94)",
         "Llanelli Community Heritage, blue plaques, sponsored by the Gwendraeth Valley Historical Society; after David Williams, The Rebecca Riots, p. 242, and Pat Molloy, And They Blessed Rebecca, p. 194", "Treftadaeth Gymunedol Llanelli, placiau glas, noddwyd gan Gymdeithas Hanes Cwm Gwendraeth",
         "By the end of the summer of 1843 the night attacks on the tollgates were being replaced by peaceful open-air meetings calling for political action; perhaps the greatest was on the slopes of Mynydd Sylen, near Five Roads, on 25 August 1843, with no less than three thousand people; Hugh Williams and the Llanelli landowner William Chambers junior JP addressed it; The Times reporter Thomas Campbell Foster was there; a lengthy petition to Queen Victoria was drawn up calling for an end to the injustices; the plaque is on the old milk-churn stand on the mountain road.",
         "Erbyn diwedd haf 1843 roedd cyfarfodydd heddychlon yn yr awyr agored yn cymryd lle’r ymosodiadau nos ar y tollbyrth; efallai mai’r mwyaf oedd hwnnw ar lethrau Mynydd Sylen, ger Pum Heol, ar 25 Awst 1843, gyda dim llai na thair mil o bobl; annerchwyd ef gan Hugh Williams a William Chambers yr Iau Y.H.; roedd gohebydd The Times, Thomas Campbell Foster, yno; lluniwyd deiseb hir i’r Frenhines Victoria.",
         url="https://www.llanellich.org.uk/projects/blue-plaques/94-the-great-meeting"),
    _src("rr-pont", "Ivor Griffiths, Pontarddulais", "Ivor Griffiths, Pontarddulais", "Rebecca in Pontarddulais",
         "Ivor Griffiths, written for the 150th anniversary (1993), Pontarddulais Town Council local history", "Ivor Griffiths, a ysgrifennwyd ar gyfer y 150 mlwyddiant (1993), hanes lleol Cyngor Tref Pontarddulais",
         "The Bolgoed gate destroyed in July 1843; Captain Charles Frederick Napier, chief constable of Glamorgan; at Cwm-cille Fach, Felindre, the Morgan family fought to keep Henry Morgan from arrest, and John Morgan was wounded when Napier’s pistol went off; Jack Hughes of Tŷ Isha near Tumble planned the attack on the Hendy and Pontarddulais gates for 6 September 1843; Napier waited with eight police officers and three magistrates (John Dillwyn Llewelyn, Lewis Llewelyn Dillwyn and Matthew Moggridge); the first and only pitched battle between the Rebeccaites and the civil forces; the police fired volleys into the crowd at the gate; an unknown number wounded; Jack Hughes (his arm shattered by a pistol shot), David Jones and John Hugh captured; men of the 76th Foot at the Hendy gate and a troop of the 4th Light Dragoons nearly fired on each other in the dark until the moon came out.",
         "Chwalu clwyd y Bolgoed ym mis Gorffennaf 1843; y Capten Charles Frederick Napier, prif gwnstabl Morgannwg; ymladd teulu Morgan yng Nghwm-cille Fach, Felindre; cynlluniodd Jac Hughes o Dŷ Isha ger y Tymbl yr ymosodiad ar glwydi’r Hendy a Phontarddulais ar 6 Medi 1843; yr unig frwydr agored rhwng y Becaiaid a’r awdurdodau; taniodd yr heddlu foleau i’r dyrfa; daliwyd Jac Hughes, David Jones a John Hugh; bu bron i wŷr y 76ain Gatrawd a’r 4ydd Dragŵns Ysgafn danio ar ei gilydd yn y tywyllwch.",
         url="https://www.pontarddulaistowncouncil.gov.uk/Local_History_29024.aspx"),
    _src("rr-hendy", "National Library of Wales", "Llyfrgell Genedlaethol Cymru", "Deposition of Margaret Thomas at the inquest into the death of Sarah Williams, Hendy Bridge Gate, 11 September 1843",
         "National Library of Wales, on People’s Collection Wales (Gathering the Jewels)", "Llyfrgell Genedlaethol Cymru, ar Gasgliad y Werin Cymru",
         "The inquest was taken on Monday 11 September 1843 at the Black Horse, Pontarddulais, in the parish of Llanedy, before William Bonville, coroner, on view of the body of Sarah Williams; Margaret Thomas, wife of John Thomas, carpenter, said that between 12 and 1 o’clock on the Saturday night Sarah Williams came to her house and asked them to get up at once, as someone had set fire to the tollhouse; the collection ‘The Hendy Beca Riot’ gathers research on Sarah Williams, killed on Yr Hendy square on 10/11 September 1843.",
         "Cymerwyd y cwest ddydd Llun 11 Medi 1843 yn y Black Horse, Pontarddulais, ym mhlwyf Llanedi, gerbron William Bonville, crwner, ar gorff Sarah Williams; dywedodd Margaret Thomas i Sarah Williams ddod at ei thŷ rhwng 12 ac 1 o’r gloch nos Sadwrn a gofyn iddynt godi ar unwaith, am fod rhywun wedi rhoi’r tollty ar dân.",
         url="https://www.peoplescollection.wales/items/7429"),
    _src("rr-tfl-dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "LEWIS, Sir THOMAS FRANKLAND (1780–1855), politician",
         "David Williams, Dictionary of Welsh Biography (1959), National Library of Wales", "David Williams, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru",
         "Son of John Lewis of Harpton Court, of a family of distinction in the public life of Radnorshire; chairman of the Poor Law Commission from 1834 to 1839; appointed in 1843 chairman of the commission to enquire into the Rebecca Riots, a service for which he declined any remuneration; the commission took evidence at various places in South Wales between 25 October and 13 December and presented its report on 6 March 1844.",
         "Mab John Lewis o Harpton Court, o deulu amlwg ym mywyd cyhoeddus Sir Faesyfed; cadeirydd Comisiwn Deddf y Tlodion 1834–1839; yn 1843 penodwyd ef yn gadeirydd y comisiwn i ymchwilio i Helyntion Beca, gwaith na chymerodd dâl amdano; cymerodd y comisiwn dystiolaeth mewn gwahanol fannau yn Ne Cymru rhwng 25 Hydref a 13 Rhagfyr a chyflwyno’i adroddiad ar 6 Mawrth 1844.",
         url="https://biography.wales/article/s-LEWI-FRA-1780"),
    _src("rr-hugh-dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "WILLIAMS, HUGH (1796–1874), solicitor and political agitator",
         "David Williams, Dictionary of Welsh Biography (1959), National Library of Wales", "David Williams, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru",
         "Born 18 February 1796 at Gelli-goch, near Machynlleth; his sister Catherine Anne married Richard Cobden in May 1840; practised as a solicitor at Carmarthen from 1822; friend of Henry Hetherington and James Watson, two of the twelve authors of the People’s Charter; organised at Carmarthen in 1836 the first radical meeting in South Wales; acted without fee for the Llanidloes rioters at the Welshpool assizes in July 1839; solicitor for the Talog rioters in July and the Pontarddulais rioters in September 1843; addressed several mass meetings in autumn 1843 and drafted their petitions to the queen; he deprecated the night-time activities; in October 1843 the Home Office gave instructions to open his letters; port-reeve of St Clears 1851, where he and his wife built a market hall, and recorder from 1853; died at Cobden Villa, Ferryside, 19 October 1874.",
         "Ganed 18 Chwefror 1796 yng Ngelli-goch ger Machynlleth; priododd ei chwaer Catherine Anne â Richard Cobden ym Mai 1840; cyfreithiwr yng Nghaerfyrddin o 1822; cyfaill i Henry Hetherington a James Watson, dau o ddeuddeg awdur Siarter y Bobl; trefnodd y cyfarfod radical cyntaf yn Ne Cymru yng Nghaerfyrddin yn 1836; amddiffynnodd derfysgwyr Llanidloes heb dâl yn 1839, a therfysgwyr Talog a Phontarddulais yn 1843; lluniodd ddeisebau’r cyfarfodydd mawr i’r frenhines; agorwyd ei lythyrau gan y Swyddfa Gartref o Hydref 1843; porthfaer Sanclêr 1851; bu farw yn Ferryside, 19 Hydref 1874.",
         url="https://biography.wales/article/s-WILL-HUG-1796"),
    _src("rr-genesis", "Genesis 24:60", "Genesis 24:60", "Genesis 24:60 (Authorised Version, 1611)",
         "The Bible", "Y Beibl",
         "‘And they blessed Rebekah, and said unto her, Thou art our sister, be thou the mother of thousands of millions, and let thy seed possess the gate of those which hate them.’",
         "Bendith teulu Rebeca arni wrth iddi adael cartref: boed iddi fod yn fam i filoedd, a boed i’w had feddiannu porth y rhai sy’n eu casáu."),
])

# ---------------------------------------------------------------- reading list
REFS = {
 "rebecca-riots": dict(dwb=["twm-carnabwth"], items=[
   (_O, "National Library of Wales", "Rebecca Riots: rewards for information, papers and correspondence, 1843–4", "NLW MS 22699E",
    "Letters of George Rice Trevor about the rewards, with the calendar of prisoners of 1844 and copies of the proclamations.",
    "Llythyrau George Rice Trevor am y gwobrau, gyda rhestr carcharorion 1844 a chopïau o’r cyhoeddiadau."),
   (_O, "House of Commons", "Toll on Lime (Wales), debate of 26 March 1844", "Hansard, 3rd series, vol. 73",
    "Colonel Wood’s bill to free lime from the tolls, and the price of lime against the toll.",
    "Mesur y Cyrnol Wood i ryddhau calch rhag y tollau, a phris y calch yn erbyn y doll.",
    "https://api.parliament.uk/historic-hansard/commons/1844/mar/26/toll-on-lime-wales"),
   (_O, "The Spectator", "Rebecca and her Daughters", "24 June 1843",
    "The march on Carmarthen and the workhouse, from The Times.", "Yr ymdaith ar Gaerfyrddin a’r tloty, o The Times.",
    "https://archive.spectator.co.uk/article/24th-june-1843/7/gbe-ibrobinres"),
   (_B, "David Williams", "The Rebecca Riots: A Study in Agrarian Discontent", "University of Wales Press, 1955",
    "The great history of the riots, still the place to start.", "Yr hanes mawr o’r helyntion, y man cychwyn o hyd."),
   (_B, "David J. V. Jones", "Rebecca’s Children: A Study of Rural Society, Crime, and Protest", "Clarendon Press, 1989",
    "Who Rebecca’s daughters were, and the world they lived in.", "Pwy oedd Merched Beca, a’r byd yr oeddent yn byw ynddo."),
   (_B, "H. Tobit Evans", "Rebecca and her Daughters", "Cardiff, 1910",
    "The first full account, with Twm Carnabwth and the gate at Efail-wen.", "Yr hanes llawn cyntaf, gyda Thwm Carnabwth a chlwyd Efail-wen."),
   (_B, "Lowri Ann Rees", "Paternalism and rural protest: the Rebecca riots and the landed interest of south-west Wales", "Agricultural History Review 59.1, 2011, pp. 36–60",
    "The landlords and magistrates in the year of Rebecca.", "Y landlordiaid a’r ynadon ym mlwyddyn Beca.",
    "https://www.jstor.org/stable/41330097"),
   (_B, "Lowri Ann Rees (ed.)", "The Middleman at Middleton Hall: The Letters of Thomas Herbert Cooke, Land Agent in Rebecca’s Carmarthenshire, 1841–1847", "South Wales Record Society",
    "A land agent’s letters home, written through the riots.", "Llythyrau asiant tir at ei gartref, a ysgrifennwyd drwy’r helyntion.",
    "https://southwalesrecordsociety.co.uk/product/the-middleman-at-middleton-hall-the-letters-of-thomas-herbert-cooke-land-agent-in-rebeccas-carmarthenshire-1841-1847/"),
   (_W, "Amgueddfa Cymru", "The Tollhouse", "St Fagans National Museum of History",
    "The Penparcau tollhouse, furnished as in 1843; free entry.", "Tollty Penparcau, wedi’i ddodrefnu fel yn 1843; mynediad am ddim.",
    "https://museum.wales/stfagans/buildings/tollhouse/"),
   (_W, "Amgueddfa Cymru", "Opposing road tolls past and present: source pack", "museum.wales",
    "Letters, reports and the sentence of 1843, for schools.", "Llythyrau, adroddiadau a dedfryd 1843, i ysgolion.",
    "https://museum.wales/media/38756/StFagans-source.pdf"),
   (_W, "Lowri Ann Rees", "Why men in 19th century Wales dressed as women to protest taxation", "Bangor University",
    "A short history of the riots by their historian at Bangor.", "Hanes byr yr helyntion gan eu hanesydd ym Mangor.",
    "https://www.bangor.ac.uk/arts-humanities-and-business/news/why-men-in-19th-century-wales-dressed-as-women-to-protest"),
 ]),
}
