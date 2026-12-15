"""The Government of Wales Act 1998, a ten-minute long read (story-government-of-wales-act-1998.html,
/en/long-reads/government-of-wales-act-1998, /cy/erthyglau/deddf-llywodraeth-cymru-1998). 15 December 2026.

Read for this page (no Wikipedia): the Government of Wales Act 1998 as enacted (legislation.gov.uk: sections 1-3, 22,
33, 47, 52, 53, 56, 111, 120-122, 159, Schedules 1 and 2, Royal Assent 31 July 1998); the National Assembly for Wales
(Transfer of Functions) Order 1999, article 1 (in force 1 July 1999); the Government of Wales Act 2006 as enacted
(contents and introduction, 25 July 2006); Senedd Cymru, "History of devolution"; Senedd blog, "Twenty quotes to mark
twenty years since Wales said yes" (2017) and "Do you remember the summer of '99?"; the Assembly's Record of Votes and
Proceedings for 12 May 1999; Hansard: the Parliament for Wales petition (24 April 1956), the Government of Wales Bill
presented (26 November 1997) and its second reading (8 December 1997), and the Hansard people pages for Goronwy
Roberts and Ron Davies; BBC 1997 referendum site (briefings on the White Paper, the campaigns and the 1979 referendums,
and the final result); BBC News, "How Welsh devolution has evolved over two decades" (18 September 2017).
Not used: Ron Davies's birthplace and the turnout of the first election (sources not opened here); the BBC 1997
turnout figures (50.1 and 51.3 per cent in two BBC pages), so the page gives no 1997 turnout.
House rules (EDITORIAL.md): proud middle way; parties and people described fairly; voice "I", no feelings, no
"I stood"; Cymraeg and the Cymry; English place names on English lines, Welsh forms on Welsh lines; the Laws in
Wales Acts are "1535 and 1542".
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_BY2 = ("CC BY 2.0", _C + "licenses/by/2.0/")

_ACT = "https://www.legislation.gov.uk/ukpga/1998/38/contents/enacted"
_TOF = "https://www.legislation.gov.uk/uksi/1999/672/article/1/made"
_ACT06 = "https://www.legislation.gov.uk/ukpga/2006/32/contents/enacted"
_SENH = "https://senedd.wales/how-we-work/history-of-devolution"
_SENQ = "https://senedd.wales/senedd-now/senedd-blog/twenty-quotes-to-mark-twenty-years-since-wales-said-yes/"
_SEN99 = ("https://senedd.wales/senedd-now/senedd-blog/do-you-remember-the-summer-of-99-a-look-back-from-those-who-have-"
          "worked-at-the-national-assembly-for-wales-from-the-start/")
_REC99 = "https://senedd.wales/media/uideafgd/bus-chamber-38db77c6000a40e50000734e00000000-english.pdf"
_PET = "https://api.parliament.uk/historic-hansard/commons/1956/apr/24/wales-self-government"
_REP79 = "https://api.parliament.uk/historic-hansard/commons/1979/jun/26/wales-act-1978-repeal"
_HPRES = "https://api.parliament.uk/historic-hansard/commons/1997/nov/26/government-of-wales"
_H2R = "https://api.parliament.uk/historic-hansard/commons/1997/dec/08/government-of-wales-bill"
_HRD = "https://api.parliament.uk/historic-hansard/people/mr-ron-davies"
_BBC97 = "https://www.bbc.co.uk/news/special/politics97/devolution/wales/"
_BBCWP = _BBC97 + "briefing/whitepap.shtml"
_BBCCAMP = _BBC97 + "briefing/campaig.shtml"
_BBCYN = _BBC97 + "briefing/yesno.shtml"
_BBC79 = _BBC97 + "briefing/79referendums.shtml"
_BBCRES = _BBC97 + "live/index.shtml"
_BBCTL = "https://www.bbc.com/news/uk-wales-politics-40947872"

_K = "lr-gowa98-"


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "gw-tyhywel": _f("Cynulliad Cenedlaethol Cymru, Tŷ Hywel, Bae Caerdydd.jpg", "Senedd Cymru / Welsh Parliament", _BY2,
        "Tŷ Hywel in Cardiff Bay, the building once called Crickhowell House, where the National Assembly for Wales first met on 12 May 1999",
        "Tŷ Hywel ym Mae Caerdydd, yr adeilad a elwid gynt yn Dŷ Crucywel, lle cyfarfu Cynulliad Cenedlaethol Cymru gyntaf ar 12 Mai 1999", 800, 533),
    "gw-siambr": _f("Siambr Hywel debating chamber, Tŷ Hywel.jpg", "National Assembly for Wales", _BY2,
        "Siambr Hywel, the chamber inside Tŷ Hywel where the first Assembly debated from 1999",
        "Siambr Hywel, y siambr y tu mewn i Dŷ Hywel lle bu’r Cynulliad cyntaf yn trafod o 1999", 5184, 3456),
}


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("act", "Government of Wales Act 1998", "Deddf Llywodraeth Cymru 1998",
         "Government of Wales Act 1998 (c. 38), as enacted", "UK Parliament, legislation.gov.uk", "Senedd y DU, legislation.gov.uk",
         "Royal Assent 31 July 1998; 159 sections and 18 schedules. Section 1: ‘There shall be an Assembly for Wales to be known as the National Assembly for Wales or Cynulliad Cenedlaethol Cymru’; it ‘shall be a body corporate’, acting on behalf of the Crown. Section 2 and Schedule 1: one member for each Assembly constituency (the parliamentary constituencies in Wales) and five electoral regions of four seats each. Section 3: after the first election, polls on the first Thursday in May every fourth year. Section 22: functions of ministers in Wales transferred by Order in Council; Schedule 2 names eighteen fields, from agriculture, forestry, fisheries and food to ‘The Welsh language’. Section 33: the Assembly may consider and make representations about ‘any matter affecting Wales’. Section 47: the principle ‘that the English and Welsh languages should be treated on a basis of equality’, and standing orders in both languages. Section 52: a presiding officer and deputy. Section 53: the ‘Assembly First Secretary or Prif Ysgrifennydd y Cynulliad’ and Assembly Secretaries. Section 56: the executive committee. Section 111: a Welsh Administration Ombudsman. Sections 120–122: equality of opportunity, a sustainable development scheme, and English and Welsh texts of Assembly instruments of equal standing.",
         "Cydsyniad Brenhinol 31 Gorffennaf 1998; 159 adran a 18 atodlen. Adran 1: bydd Cynulliad i Gymru a elwir yn Gynulliad Cenedlaethol Cymru neu National Assembly for Wales; bydd yn gorff corfforaethol, yn gweithredu ar ran y Goron. Adran 2 ac Atodlen 1: un aelod dros bob etholaeth Cynulliad (etholaethau seneddol Cymru) a phum rhanbarth etholiadol â phedair sedd yr un. Adran 3: wedi’r etholiad cyntaf, pleidleisio ar y dydd Iau cyntaf ym mis Mai bob pedwaredd flwyddyn. Adran 22: trosglwyddo swyddogaethau gweinidogion yng Nghymru drwy Orchymyn yn y Cyfrin Gyngor; mae Atodlen 2 yn enwi deunaw maes, o amaeth, coedwigaeth, pysgodfeydd a bwyd hyd at ‘The Welsh language’. Adran 33: caiff y Cynulliad ystyried a chyflwyno sylwadau am ‘unrhyw fater sy’n effeithio ar Gymru’. Adran 47: yr egwyddor y dylid trin y Gymraeg a’r Saesneg ar sail cydraddoldeb, a rheolau sefydlog yn y ddwy iaith. Adran 52: llywydd a dirprwy. Adran 53: Prif Ysgrifennydd y Cynulliad ac Ysgrifenyddion y Cynulliad. Adran 56: y pwyllgor gweithredol. Adran 111: Ombwdsmon Gweinyddiaeth Cymru. Adrannau 120–122: cyfle cyfartal, cynllun datblygu cynaliadwy, a thestunau Cymraeg a Saesneg offerynnau’r Cynulliad o statws cyfartal.",
         _ACT),
    _src("tof", "Transfer of Functions Order 1999", "Gorchymyn Trosglwyddo Swyddogaethau 1999",
         "The National Assembly for Wales (Transfer of Functions) Order 1999 (S.I. 1999/672), article 1", "UK Government, legislation.gov.uk", "Llywodraeth y DU, legislation.gov.uk",
         "The Order ‘shall come into force on 1st July 1999’; it transferred to the Assembly functions of ministers of the Crown in relation to Wales.",
         "Daeth y Gorchymyn i rym ar 1 Gorffennaf 1999; trosglwyddodd i’r Cynulliad swyddogaethau gweinidogion y Goron mewn perthynas â Chymru.",
         _TOF),
    _src("act06", "Government of Wales Act 2006", "Deddf Llywodraeth Cymru 2006",
         "Government of Wales Act 2006 (c. 32), as enacted", "UK Parliament, legislation.gov.uk", "Senedd y DU, legislation.gov.uk",
         "‘An Act to make provision about the government of Wales’, 25 July 2006: Part 2 sets up the Welsh Assembly Government and the First Minister; Part 3 gives the power to make Assembly Measures; Part 4 provides for Acts of the Assembly after a referendum.",
         "Deddf i wneud darpariaeth ynghylch llywodraeth Cymru, 25 Gorffennaf 2006: mae Rhan 2 yn sefydlu Llywodraeth Cynulliad Cymru a’r Prif Weinidog; mae Rhan 3 yn rhoi’r pŵer i wneud Mesurau’r Cynulliad; mae Rhan 4 yn darparu ar gyfer Deddfau’r Cynulliad wedi refferendwm.",
         _ACT06),
    _src("senh", "Senedd Cymru: History of devolution", "Senedd Cymru: Hanes datganoli",
         "History of devolution", "Senedd Cymru / Welsh Parliament", "Senedd Cymru",
         "Cymru Fydd (Young Wales) was founded in 1886 to promote Welsh home rule; the Welsh Board for Education came in 1907 and disestablishment in 1920; the Parliament for Wales campaign of the 1950s was led by Lady Megan Lloyd George MP; the Council for Wales and Monmouthshire was set up in 1948 as an unelected advisory body; a Minister of Welsh Affairs in 1951, raised to Minister of State in 1954; a Secretary of State for Wales after the 1964 election, and the Welsh Office in 1965, at first for housing, local government and roads, later education, health and the environment; the Welsh Language Act 1967; the Kilbrandon Commission recommended elected bodies in 1973; the referendum of St David’s Day 1979 rejected devolution by nearly four to one; in the 1980s the Welsh Office grew and many functions went to quangos, prompting demands for accountability; the Welsh Language Act 1993 gave Welsh equal legal status with English and repealed the 16th-century Laws in Wales Acts; in 1997 a referendum passed by 6,721 votes; the 1998 Act embedded equality, sustainable development, partnership and parity between Welsh and English, with powers to make secondary legislation; the single corporate body proved problematic, the Assembly resolved in 2002 to separate executive and legislature, and the Richard Commission, set up in 2002, recommended legal separation, primary law-making powers and more Members, largely enacted in the Government of Wales Act 2006; the Queen opened the Senedd building on St David’s Day 2006; in 2020 the Assembly became Senedd Cymru.",
         "Sefydlwyd Cymru Fydd yn 1886 i hyrwyddo ymreolaeth i Gymru; daeth Bwrdd Addysg Cymru yn 1907 a’r datgysylltu yn 1920; arweiniwyd ymgyrch Senedd i Gymru yn y 1950au gan yr Arglwyddes Megan Lloyd George AS; sefydlwyd Cyngor Cymru a Mynwy yn 1948 yn gorff ymgynghorol anetholedig; Gweinidog Materion Cymreig yn 1951, a’i godi’n Weinidog Gwladol yn 1954; Ysgrifennydd Gwladol Cymru wedi etholiad 1964, a’r Swyddfa Gymreig yn 1965, ar y dechrau dros dai, llywodraeth leol a ffyrdd, ac wedyn addysg, iechyd a’r amgylchedd; Deddf yr Iaith Gymraeg 1967; argymhellodd Comisiwn Kilbrandon gyrff etholedig yn 1973; gwrthododd refferendwm Dydd Gŵyl Dewi 1979 ddatganoli o bron i bedwar i un; yn y 1980au tyfodd y Swyddfa Gymreig ac aeth llawer o swyddogaethau i gwangos, gan ysgogi galwadau am atebolrwydd; rhoddodd Deddf yr Iaith Gymraeg 1993 statws cyfreithiol cyfartal i’r Gymraeg a’r Saesneg a diddymu Deddfau Uno’r unfed ganrif ar bymtheg; yn 1997 pasiodd refferendwm o 6,721 o bleidleisiau; ymgorfforodd Deddf 1998 gydraddoldeb, datblygu cynaliadwy, partneriaeth a chydraddoldeb rhwng y Gymraeg a’r Saesneg, gyda phwerau i wneud is-ddeddfwriaeth; bu’r corff corfforaethol sengl yn broblem, penderfynodd y Cynulliad yn 2002 wahanu’r weithrediaeth a’r ddeddfwrfa, ac argymhellodd Comisiwn Richard, a sefydlwyd yn 2002, wahanu cyfreithiol, pwerau deddfu sylfaenol a rhagor o Aelodau, a ddeddfwyd i raddau helaeth yn Neddf Llywodraeth Cymru 2006; agorodd y Frenhines adeilad y Senedd ar Ddydd Gŵyl Dewi 2006; yn 2020 daeth y Cynulliad yn Senedd Cymru.",
         _SENH),
    _src("senq", "Senedd blog, 2017: twenty quotes", "Blog y Senedd, 2017: ugain dyfyniad",
         "Twenty quotes to mark twenty years since Wales said yes", "Senedd blog, Welsh Parliament, 18 September 2017", "Blog y Senedd, Senedd Cymru, 18 Medi 2017",
         "Ron Davies, Secretary of State for Wales in 1997 and leader of the Yes campaign, began his speech on the result: ‘Good morning, and it is a very good morning in Wales’, and described Welsh devolution as a ‘process not an event’; Leighton Andrews wrote that winning a national campaign by less than seven thousand votes made every last leaflet, footstep and door knocked worthwhile; 50.3 per cent voted Yes, a majority of 6,721; the 1998 Act set up the Assembly as a corporate body, executive and legislature as one; the first elections were on 6 May 1999.",
         "Dechreuodd Ron Davies, Ysgrifennydd Gwladol Cymru yn 1997 ac arweinydd yr ymgyrch Ie, ei araith ar y canlyniad â ‘Good morning, and it is a very good morning in Wales’, a galwodd ddatganoli yng Nghymru yn ‘broses nid digwyddiad’; ysgrifennodd Leighton Andrews fod ennill ymgyrch genedlaethol o lai na saith mil o bleidleisiau yn gwneud pob taflen, pob cam a phob drws a gurwyd yn werth chweil; pleidleisiodd 50.3 y cant Ie, mwyafrif o 6,721; sefydlodd Deddf 1998 y Cynulliad yn gorff corfforaethol, y weithrediaeth a’r ddeddfwrfa’n un; cynhaliwyd yr etholiadau cyntaf ar 6 Mai 1999.",
         _SENQ),
    _src("sen99", "Senedd blog: the summer of ’99", "Blog y Senedd: haf ’99",
         "Do you remember the summer of ’99?", "Senedd blog, Welsh Parliament", "Blog y Senedd, Senedd Cymru",
         "In May 1999, after the 1997 referendum and the 1998 Act, the National Assembly for Wales held its first plenary meeting in what was then known as Crickhowell House in Cardiff Bay.",
         "Ym mis Mai 1999, wedi refferendwm 1997 a Deddf 1998, cynhaliodd Cynulliad Cenedlaethol Cymru ei gyfarfod llawn cyntaf yn yr adeilad a elwid bryd hynny yn Dŷ Crucywel ym Mae Caerdydd.",
         _SEN99),
    _src("rec99", "Assembly record, 12 May 1999", "Cofnod y Cynulliad, 12 Mai 1999",
         "Record of Votes and Proceedings for Wednesday 12th May 1999", "National Assembly for Wales, Business Papers, 13 May 1999", "Cynulliad Cenedlaethol Cymru, Papurau Busnes, 13 Mai 1999",
         "The Secretary of State for Wales, Alun Michael, was in the chair for the first item and gave a short address noting the historic occasion; at 11.00 Dafydd Wigley proposed Dafydd Elis Thomas as Presiding Officer, who was declared elected and took the chair; Jane Davidson was elected Deputy Presiding Officer; at 11.15 Rhodri Morgan proposed Alun Michael as First Secretary, and with no other nominations he was declared elected; the First Secretary named his Cabinet, among them Rhodri Morgan for economic development and Jane Hutt for health and social services.",
         "Roedd Ysgrifennydd Gwladol Cymru, Alun Michael, yn y gadair ar gyfer yr eitem gyntaf a rhoddodd anerchiad byr yn nodi’r achlysur hanesyddol; am 11.00 cynigiodd Dafydd Wigley Dafydd Elis Thomas yn Llywydd, a chyhoeddwyd ei ethol a chymerodd y gadair; etholwyd Jane Davidson yn Ddirprwy Lywydd; am 11.15 cynigiodd Rhodri Morgan Alun Michael yn Brif Ysgrifennydd, a heb enwebiadau eraill cyhoeddwyd ei ethol; enwodd y Prif Ysgrifennydd ei Gabinet, yn eu plith Rhodri Morgan dros ddatblygu economaidd a Jane Hutt dros iechyd a gwasanaethau cymdeithasol.",
         _REC99),
    _src("pet", "Hansard, 24 April 1956", "Hansard, 24 Ebrill 1956",
         "Wales (Self-Government): petition, HC Deb 24 April 1956 vol 551 c1589", "UK Parliament, Hansard", "Senedd y DU, Hansard",
         "Goronwy Roberts presented a petition ‘signed by 240,652 of the people of the Principality of Wales’, praying the House ‘to promote an Act of Parliament to secure for Wales a Parliament with adequate legislative authority in Welsh affairs’. (Hansard’s people page gives him as MP for Caernarvon (Caernarfon), 1950–1974.)",
         "Cyflwynodd Goronwy Roberts ddeiseb wedi’i llofnodi gan 240,652 o bobl Cymru, yn erfyn ar y Tŷ i hyrwyddo Deddf Seneddol i sicrhau i Gymru Senedd ag awdurdod deddfu digonol ym materion Cymru. (Mae tudalen bobl Hansard yn ei roi’n AS Caernarfon, 1950–1974.)",
         _PET),
    _src("rep79", "Hansard, 26 June 1979", "Hansard, 26 Mehefin 1979",
         "Wales Act 1978 (Repeal), HC Deb 26 June 1979", "UK Parliament, Hansard", "Senedd y DU, Hansard",
         "The House resolved ‘That the draft Wales Act 1978 (Repeal) Order 1979, which was laid before this House on 22nd March 1979 in the last Parliament, be approved’.",
         "Penderfynodd y Tŷ gymeradwyo drafft Gorchymyn Deddf Cymru 1978 (Diddymu) 1979, a osodwyd gerbron y Tŷ ar 22 Mawrth 1979 yn y Senedd flaenorol.",
         _REP79),
    _src("hpres", "Hansard, 26 November 1997", "Hansard, 26 Tachwedd 1997",
         "Government of Wales: Bill presented, HC Deb 26 November 1997 vol 301 c975", "UK Parliament, Hansard", "Senedd y DU, Hansard",
         "Mr Secretary Davies, supported by the Prime Minister, the Chancellor of the Exchequer and other ministers, presented ‘a Bill to establish and make provision about the National Assembly for Wales and the office of Auditor General for Wales; to reform certain Welsh public bodies and abolish certain other Welsh public bodies’; it was read the first time [Bill 88].",
         "Cyflwynodd yr Ysgrifennydd Gwladol Davies, gyda chefnogaeth y Prif Weinidog, Canghellor y Trysorlys a gweinidogion eraill, Fesur i sefydlu a gwneud darpariaeth ynghylch Cynulliad Cenedlaethol Cymru a swydd Archwilydd Cyffredinol Cymru, i ddiwygio rhai cyrff cyhoeddus Cymreig a diddymu rhai eraill; fe’i darllenwyd y tro cyntaf [Mesur 88].",
         _HPRES),
    _src("h2r", "Hansard, 8 December 1997", "Hansard, 8 Rhagfyr 1997",
         "Government of Wales Bill, second reading, HC Deb 8 December 1997", "UK Parliament, Hansard", "Senedd y DU, Hansard",
         "Ron Davies opened: ‘This is an historic moment for Wales’; the assembly would herald a new style of more inclusive politics that better fits the needs and the character of Wales, and open the machinery of government in Wales to public scrutiny and accountability; the Bill ‘faithfully translates the White Paper pledges into legislation’; forty members for the constituencies and twenty from the regions; standing orders must provide for the equal treatment of English and Welsh; a member welcomed the change in the Bill’s wording from ‘Welsh Assembly’ to ‘National Assembly’.",
         "Agorodd Ron Davies: ‘This is an historic moment for Wales’; byddai’r cynulliad yn dechrau dull newydd o wleidyddiaeth fwy cynhwysol, yn gweddu’n well i anghenion a chymeriad Cymru, ac yn agor peirianwaith llywodraeth Cymru i graffu ac atebolrwydd cyhoeddus; roedd y Mesur yn troi addewidion y Papur Gwyn yn ddeddfwriaeth yn ffyddlon; deugain aelod dros yr etholaethau ac ugain o’r rhanbarthau; rhaid i’r rheolau sefydlog drin y Saesneg a’r Gymraeg yn gyfartal; croesawodd un aelod y newid yng ngeiriad y Mesur o ‘Welsh Assembly’ i ‘National Assembly’.",
         _H2R),
    _src("hrd", "Hansard: Ron Davies", "Hansard: Ron Davies",
         "Mr Ron Davies", "UK Parliament, Hansard 1803–2005, people", "Senedd y DU, Hansard 1803–2005, pobl",
         "Ron Davies, born 6 August 1946; MP for Caerphilly from 9 June 1983 to 7 June 2001; Secretary of State for Wales from 1997.",
         "Ron Davies, ganed 6 Awst 1946; AS Caerffili o 9 Mehefin 1983 hyd 7 Mehefin 2001; Ysgrifennydd Gwladol Cymru o 1997.",
         _HRD),
    _src("wp", "BBC, 1997: the White Paper", "BBC, 1997: y Papur Gwyn",
         "Welsh Referendum: An Assembly for Wales (the main points of the White Paper)", "BBC News, Welsh referendum site, 1997", "BBC News, gwefan refferendwm Cymru, 1997",
         "The Assembly would take over the Secretary of State’s powers to make secondary legislation in economic development; agriculture, forestry, fisheries and food; industry and training; education; local government; health and personal social services; housing; environment; planning; transport and roads; arts, culture, the Welsh language; the built heritage; sport and recreation; no powers over taxation, macro-economic policy, defence and foreign policy, social security, or police and legal affairs; 60 members, 40 from constituencies and 20 from party lists by proportional representation; an Executive Committee of the leaders of the subject committees; a fixed term of four years; the budget, then £7 billion; it would meet in Cardiff.",
         "Byddai’r Cynulliad yn cymryd pwerau’r Ysgrifennydd Gwladol i wneud is-ddeddfwriaeth ym meysydd datblygu economaidd; amaeth, coedwigaeth, pysgodfeydd a bwyd; diwydiant a hyfforddiant; addysg; llywodraeth leol; iechyd a gwasanaethau cymdeithasol personol; tai; yr amgylchedd; cynllunio; trafnidiaeth a ffyrdd; y celfyddydau, diwylliant, y Gymraeg; yr dreftadaeth adeiledig; chwaraeon a hamdden; dim pwerau dros drethi, polisi macro-economaidd, amddiffyn a pholisi tramor, nawdd cymdeithasol, na’r heddlu a materion cyfreithiol; 60 aelod, 40 o etholaethau ac 20 o restrau pleidiau drwy gynrychiolaeth gyfrannol; Pwyllgor Gweithredol o arweinwyr y pwyllgorau pwnc; tymor penodol o bedair blynedd; y gyllideb, £7 biliwn bryd hynny; byddai’n cyfarfod yng Nghaerdydd.",
         _BBCWP),
    _src("camp", "BBC, 1997: the campaigns", "BBC, 1997: yr ymgyrchoedd",
         "Welsh Referendum: Campaigning Groups; and Yeah or Nay: the two campaigns", "BBC News, Welsh referendum site, 1997 (briefing by Vaughan Roderick)", "BBC News, gwefan refferendwm Cymru, 1997 (briff gan Vaughan Roderick)",
         "Yes for Wales, the cross-party group, was launched on 10 February 1997, chaired by Kevin Morgan, with Daran Hill as national organiser and local and sectoral groups such as ‘Teachers Say Yes’ and ‘Women Say Yes’; Labour, the Liberal Democrats and Plaid Cymru backed a Yes vote, with the Wales TUC and its unions, most of the Free Churches and some Conservatives; the No side was led by the Just Say No campaign.",
         "Lansiwyd Ie dros Gymru, y grŵp trawsbleidiol, ar 10 Chwefror 1997, gyda Kevin Morgan yn gadeirydd a Daran Hill yn drefnydd cenedlaethol, a grwpiau lleol a sectoraidd fel ‘Teachers Say Yes’ a ‘Women Say Yes’; cefnogodd Llafur, y Democratiaid Rhyddfrydol a Phlaid Cymru bleidlais Ie, gyda TUC Cymru a’i undebau, y rhan fwyaf o’r Eglwysi Rhydd a rhai Ceidwadwyr; arweiniwyd ochr Na gan ymgyrch Just Say No.",
         _BBCCAMP),
    _src("res97", "BBC, 1997: the final result", "BBC, 1997: y canlyniad terfynol",
         "Welsh Referendum Live: the Final Result", "BBC News, Welsh referendum site, 18–19 September 1997", "BBC News, gwefan refferendwm Cymru, 18–19 Medi 1997",
         "‘I agree that there should be a Welsh Assembly’: 559,419 (50.3%); ‘I do not agree that there should be a Welsh Assembly’: 552,698 (49.7%); all 22 unitary authorities declared.",
         "‘I agree that there should be a Welsh Assembly’: 559,419 (50.3%); ‘I do not agree that there should be a Welsh Assembly’: 552,698 (49.7%); yr holl 22 awdurdod unedol wedi cyhoeddi.",
         _BBCRES),
    _src("res79", "BBC, 1997: the 1979 referendums", "BBC, 1997: refferenda 1979",
         "Welsh Referendum: The 1979 Referendums", "BBC News, Welsh referendum site, 1997", "BBC News, gwefan refferendwm Cymru, 1997",
         "On 1 March 1979 Wales was asked ‘Do you want the provisions of the Wales Act 1978 to be put into effect?’: Yes 243,048 (20.3%), No 956,330 (79.7%), turnout 58.8%.",
         "Ar 1 Mawrth 1979 gofynnwyd i Gymru ‘Do you want the provisions of the Wales Act 1978 to be put into effect?’: Ie 243,048 (20.3%), Na 956,330 (79.7%), 58.8% wedi pleidleisio.",
         _BBC79),
    _src("tl", "BBC News, 2017: two decades of devolution", "BBC News, 2017: dau ddegawd o ddatganoli",
         "How Welsh devolution has evolved over two decades", "Adrian Browne, BBC Wales political reporter, 18 September 2017", "Adrian Browne, gohebydd gwleidyddol BBC Cymru, 18 Medi 2017",
         "1 May 1997: Labour elected with a manifesto commitment to devolution subject to referendums; July 1997: the White Paper A Voice for Wales, a 60-member assembly taking over a £7bn budget, passing secondary legislation, one corporate body aiming to work by consensus; 18 September 1997: a majority of 6,721; 31 July 1998: Royal Assent, the Bill steered through Parliament by Ron Davies; 27 October 1998: Alun Michael replaced Ron Davies as Welsh Secretary; 6 May 1999: Labour 28, Plaid Cymru 17 (including some Labour strongholds in the south Wales valleys), Conservatives 9, Liberal Democrats 6; 12 May 1999: Alun Michael elected first secretary when the assembly first met in a former office building in Cardiff Bay: ‘Let us build that confident new Wales together’; 26 May 1999: the Queen and the Prince of Wales officially opened the assembly; 9 February 2000: Alun Michael resigned; 15 February 2000: Rhodri Morgan elected first secretary; October 2000: using the title first minister; 26 November 2001: the Welsh Assembly Government; 1 May 2003: 30 men and 30 women, the first such body in the world with gender balance; 31 March 2004: the commission chaired by Lord Ivor Richard recommended primary law-making powers, 20 more members and a legally separate government; 1 March 2006: the Senedd hosts its first debates; 25 July 2006: Royal Assent for the new Act; 3 March 2011: Yes by 63.5% to 36.5%.",
         "1 Mai 1997: ethol Llafur gydag addewid maniffesto o ddatganoli yn amodol ar refferenda; Gorffennaf 1997: y Papur Gwyn A Voice for Wales, cynulliad o 60 aelod yn cymryd cyllideb o £7bn, yn pasio is-ddeddfwriaeth, un corff corfforaethol yn anelu at weithio drwy gonsensws; 18 Medi 1997: mwyafrif o 6,721; 31 Gorffennaf 1998: Cydsyniad Brenhinol, wedi i Ron Davies lywio’r Mesur drwy’r Senedd; 27 Hydref 1998: daeth Alun Michael yn Ysgrifennydd Cymru yn lle Ron Davies; 6 Mai 1999: Llafur 28, Plaid Cymru 17 (gan gynnwys rhai o gadarnleoedd Llafur yng nghymoedd y de), Ceidwadwyr 9, Democratiaid Rhyddfrydol 6; 12 Mai 1999: ethol Alun Michael yn brif ysgrifennydd pan gyfarfu’r cynulliad gyntaf mewn hen adeilad swyddfa ym Mae Caerdydd: ‘Let us build that confident new Wales together’; 26 Mai 1999: agorodd y Frenhines a Thywysog Cymru’r cynulliad yn swyddogol; 9 Chwefror 2000: ymddiswyddodd Alun Michael; 15 Chwefror 2000: ethol Rhodri Morgan yn brif ysgrifennydd; Hydref 2000: defnyddio’r teitl prif weinidog; 26 Tachwedd 2001: Llywodraeth Cynulliad Cymru; 1 Mai 2003: 30 o ddynion a 30 o fenywod, y corff cyntaf o’i fath yn y byd â chydbwysedd rhwng y rhywiau; 31 Mawrth 2004: argymhellodd y comisiwn dan gadeiryddiaeth yr Arglwydd Ivor Richard bwerau deddfu sylfaenol, 20 aelod arall a llywodraeth ar wahân yn gyfreithiol; 1 Mawrth 2006: y dadleuon cyntaf yn y Senedd; 25 Gorffennaf 2006: Cydsyniad Brenhinol i’r Ddeddf newydd; 3 Mawrth 2011: Ie o 63.5% i 36.5%.",
         _BBCTL),
])

TITLE = "Government of Wales Act 1998: How Wales Won Its Assembly"
TITLE_CY = "Deddf Llywodraeth Cymru 1998: Ennill y Cynulliad"


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "On 31 July 1998 the Government of Wales Act became law. In 159 sections and 18 schedules it created a new body with a name written in two languages: the National Assembly for Wales, or Cynulliad Cenedlaethol Cymru. Almost six hundred years after Owain Glyndŵr called his parliament to Machynlleth, the people of Wales would elect a national body of their own, to speak and to act for the whole country." + c("act", "tl"),
    "The Act did not come from nowhere. It was the fruit of more than a century of campaigning, of a petition signed by nearly a quarter of a million people, of a heavy defeat in 1979, and of a referendum in 1997 won by just 6,721 votes. This is the story of that law, told from the side of Wales: where it came from, what it said, and what it began." + c("senh", "pet", "res97"),
    "!! gw-tyhywel",
    "|| The law | The Government of Wales Act 1998, 159 sections and 18 schedules",
    "|| Royal Assent | 31 July 1998",
    "|| What it made | The National Assembly for Wales, sixty members, one corporate body",
    "|| The vote behind it | 18 September 1997: Yes 559,419, No 552,698, a majority of 6,721",
    "|| First election | 6 May 1999",
    "|| First meeting | 12 May 1999, at Crickhowell House in Cardiff Bay",
    "|| How we know | Recorded: the Act itself, Hansard, the Assembly’s own record, and the counted votes of 1979 and 1997",
    "## From Cymru Fydd to the Winter of 1979",
    "The call for Welsh self-government is old. In 1881 the Sunday Closing Act became the first law passed by Parliament for Wales alone, and in 1886 Cymru Fydd (Young Wales) was founded to work for Welsh home rule. In the new century Wales gained bodies of its own one by one: the Welsh Board for Education in 1907, and the disestablishment of the Church in Wales in 1920." + c("senh"),
    "-> event-cymru-fydd.html | Cymru Fydd",
    "After the Second World War the government set up the Council for Wales and Monmouthshire in 1948, a body that could advise but not govern. In 1951 a Minister of Welsh Affairs was named for the first time, a junior post in the Home Office, raised to Minister of State in 1954." + c("senh"),
    "In the 1950s came the Parliament for Wales campaign, led by Lady Megan Lloyd George. On 24 April 1956 Goronwy Roberts, MP for Caernarfon, carried its petition into the House of Commons, ‘signed by 240,652 of the people of the Principality of Wales’. It asked the House to pass an Act ‘to secure for Wales a Parliament with adequate legislative authority in Welsh affairs’." + c("senh", "pet"),
    "The petition did not win a parliament, but the road went on. After the general election of 1964 the post of Secretary of State for Wales was created, and in 1965 the Welsh Office opened its doors, with housing, local government and roads at first, and education, health and the environment later. In 1967 a new Welsh Language Act widened the use of Cymraeg (Welsh) in public life." + c("senh"),
    "In 1973 the Kilbrandon Commission recommended elected bodies for Wales and Scotland, and Parliament passed the Wales Act 1978 to set up an assembly. First the people of Wales were asked. On St David’s Day, 1 March 1979, the question was: ‘Do you want the provisions of the Wales Act 1978 to be put into effect?’ 243,048 people voted Yes and 956,330 voted No. On 26 June 1979 the House of Commons approved the order that repealed the Act." + c("senh", "res79", "rep79"),
    "-> event-devolution-rejected.html | Devolution Rejected, 1979",
    "The answer was clear, and it was accepted. Yet the question did not go away. Through the 1980s the powers of the Welsh Office kept growing, and many public tasks were handed to appointed bodies, the quangos, which nobody in Wales had elected. Calls grew for that government to answer to the people it served. The Welsh Language Act of 1993 gave Cymraeg equal legal status with English and repealed the Laws in Wales Acts of 1535 and 1542. By 1997, in the words of the Senedd’s own history, public opinion had shifted." + c("senh"),
    "-> story-laws-in-wales-acts.html | The Laws in Wales Acts, 1535 and 1542",
    "## A Voice for Wales",
    "On 1 May 1997 Labour won the general election with a promise in its manifesto to devolve power to Wales and Scotland, if the people agreed in referendums. The new Secretary of State for Wales was Ron Davies, MP for Caerphilly since 1983, who would lead the campaign for a Yes vote." + c("tl", "hrd", "senq"),
    "In July 1997 the government set out its plans in a White Paper called A Voice for Wales. The Assembly would have sixty members: forty elected in the constituencies, as members of Parliament are, and twenty elected from party lists by a form of proportional representation. It would take over the budget of the Secretary of State for Wales, then about £7 billion, and his power to make secondary laws, the orders and regulations made under Acts of Parliament." + c("wp", "tl"),
    "Its fields would be wide: economic development; agriculture, forestry, fisheries and food; industry and training; education; local government; health and personal social services; housing; the environment and planning; transport and roads; the arts and culture, with Cymraeg itself; the built heritage; and sport and recreation. Taxation, defence, foreign policy, social security, the police and the courts would stay at Westminster. The Assembly would meet in Cardiff and sit for a fixed term of four years." + c("wp"),
    "One more thing set the plan apart. Unlike Westminster, the Assembly would be a single corporate body, with no legal line between the ministers and the members who held them to account. The aim was an Assembly that worked by consensus." + c("tl", "senq"),
    "Before anything could be built, Wales was to be asked. A cross-party campaign, Yes for Wales, had been launched on 10 February 1997, chaired by Kevin Morgan, with Daran Hill as its national organiser and groups springing up across the country, from ‘Teachers Say Yes’ to ‘Women Say Yes’. Labour, the Liberal Democrats and Plaid Cymru all asked for a Yes vote, and so did the Wales TUC, most of the Free Churches and some Conservatives. The case against was put by a campaign called Just Say No." + c("camp"),
    "## A Very Good Morning in Wales",
    "Polling day was Thursday 18 September 1997. Voters chose between two statements: ‘I agree that there should be a Welsh Assembly’ and ‘I do not agree that there should be a Welsh Assembly’. The count went on through the night, as the twenty-two counties and county boroughs of Wales declared one by one." + c("res97", "tl"),
    "When the last result was in, 559,419 people had agreed and 552,698 had not. Wales had said Yes, by 50.3 per cent to 49.7 per cent, a majority of 6,721 votes out of more than 1.1 million cast." + c("res97", "senq", "tl"),
    "Ron Davies began his speech on the result with words that are still remembered: ‘Good morning, and it is a very good morning in Wales.’ Leighton Andrews, later an Assembly Member and minister, wrote that winning a national campaign by fewer than seven thousand votes made every last leaflet, every last footstep and every last door knocked worthwhile." + c("senq"),
    "Eighteen years earlier, four voters in five had said No. Now a new generation had answered the old question the other way. The narrowness of the vote only made the result more precious: it had been won street by street and door by door, by people of many parties and of none." + c("res79", "res97", "camp"),
    "-> event-yes-to-devolution.html | Yes to Devolution, 1997",
    "## The Bill Goes Through Parliament",
    "On 26 November 1997 Ron Davies, supported by the Prime Minister, the Chancellor of the Exchequer and other ministers, presented the Government of Wales Bill in the House of Commons: ‘a Bill to establish and make provision about the National Assembly for Wales and the office of Auditor General for Wales’, and to reform certain Welsh public bodies and abolish others. It was read the first time as Bill 88." + c("hpres"),
    "At the second reading on 8 December 1997 he opened the debate with a plain sentence: ‘This is an historic moment for Wales.’ The new body, he told the Commons, would herald a new style of more inclusive politics, better fitted to the needs and the character of Wales, and open the machinery of government in Wales to public scrutiny. The Bill, he said, faithfully translated the pledges of the White Paper into law." + c("h2r"),
    "The name had changed on the way. The early plans spoke of a ‘Welsh Assembly’; the Bill called it the National Assembly for Wales, and in the debate one member welcomed the change. The White Paper had become a Bill, and the Bill now went through the long work of both Houses, clause by clause." + c("h2r", "act"),
    "On 31 July 1998 it received Royal Assent. The Government of Wales Act 1998 was law, and the man who had steered it through Parliament was Ron Davies." + c("act", "tl"),
    "-> person-ron-davies.html | Ron Davies",
    "## What the Act Said",
    "The first section said it plainly: ‘There shall be an Assembly for Wales to be known as the National Assembly for Wales or Cynulliad Cenedlaethol Cymru.’ The Assembly was to be a body corporate, a single body in law, and what it did would be done on behalf of the Crown." + c("act"),
    "It would have one member for each parliamentary constituency in Wales, forty in all, and four more for each of five electoral regions, twenty in all: sixty members. Every voter would have two votes, one for a constituency member and one for a region. The first election would be held on a day set by order, and after that on the first Thursday in May every four years." + c("act", "h2r"),
    "The Members would elect a presiding officer and a deputy to chair their meetings. They would also elect one of their number to lead, with a title set down in both languages: Assembly First Secretary, or Prif Ysgrifennydd y Cynulliad. The First Secretary would appoint Assembly Secretaries, and together they would form the executive committee, each taking charge of a field of the Assembly’s work." + c("act"),
    "The Assembly could not make Acts of its own. Its powers came by transfer: section 22 allowed the Crown, by Order in Council, to hand over to it the functions of ministers in Wales. Schedule 2 named eighteen fields for the first transfer, among them agriculture, forestry, fisheries and food; ancient monuments and historic buildings; culture; economic development; education and training; health; housing; local government; transport; water and flood defence; and, last on the list, ‘the Welsh language’. In those fields the Assembly would make the secondary laws that ministers had made before." + c("act", "senh"),
    "Section 33 gave it a wider voice: the Assembly ‘may consider, and make appropriate representations about, any matter affecting Wales’. Whatever the subject, the elected Members of Wales could now speak for Wales." + c("act"),
    "The Act also wrote values into the heart of the new body. Section 47 told the Assembly, in the conduct of its business, to give effect, as far as was appropriate and reasonably practicable, ‘to the principle that the English and Welsh languages should be treated on a basis of equality’, and its standing orders had to be made in both languages. Under section 122 the English and Welsh texts of its laws stood on an equal footing. Other sections bound it to equality of opportunity for all people and to a scheme for sustainable development, and the Act created a Welsh Administration Ombudsman." + c("act", "senh"),
    "-> event-the-government-of-wales-act.html | The Government of Wales Act",
    "## The First Election and the Opening",
    "In October 1998 Alun Michael succeeded Ron Davies as Secretary of State for Wales. On Thursday 6 May 1999 Wales held its first Assembly election. Labour won 28 of the sixty seats, Plaid Cymru 17, the Conservatives 9 and the Liberal Democrats 6. Plaid Cymru took seats in some of Labour’s strongholds in the valleys of the south." + c("tl"),
    "The Assembly met for the first time on Wednesday 12 May 1999, in Crickhowell House, an office building on the waterfront in Cardiff Bay where a debating chamber had been made ready. Alun Michael, as Secretary of State, took the chair for the first item and spoke of the historic occasion. At eleven o’clock the Members chose their Presiding Officer: Dafydd Wigley proposed Dafydd Elis-Thomas, there was no other nomination, and he took the chair. Jane Davidson was elected his deputy." + c("rec99", "sen99", "tl"),
    "!! gw-siambr",
    "At a quarter past eleven Rhodri Morgan proposed Alun Michael as First Secretary. There was no other nomination, and Alun Michael became the first First Secretary of Wales. ‘Let us build that confident new Wales together,’ he told the Members. That same day he named his cabinet, with Rhodri Morgan for economic development and Jane Hutt for health and social services." + c("rec99", "tl"),
    "On 26 May 1999 the Queen and the Prince of Wales opened the Assembly. On 1 July 1999 the National Assembly for Wales (Transfer of Functions) Order came into force, and the powers it named passed from ministers in London to the Members whom the people of Wales had elected." + c("tl", "tof"),
    "-> event-the-first-assembly-election.html | The First Assembly Election",
    "## A Process, Not an Event",
    "Ron Davies had called devolution ‘a process not an event’, and the years after 1999 showed what he meant. In February 2000 Alun Michael resigned as First Secretary, and on 15 February the Members elected Rhodri Morgan in his place. By October 2000 he was using the title First Minister, and in November 2001 he decided that his administration would be known as the Welsh Assembly Government, so that people could tell it apart from the Assembly as a whole." + c("senq", "tl"),
    "The single corporate body of 1998 had brought a more open and inclusive style of politics, but joining government and scrutiny in one body proved hard to work. In 2002 the Assembly resolved to separate the two, and that year a commission was set up under Lord Ivor Richard to look at its powers and the way it was elected." + c("senh", "tl"),
    "In the second election, on 1 May 2003, thirty women and thirty men were elected, and the Assembly became the first such body in the world with equal numbers of each." + c("tl"),
    "The Richard Commission reported on 31 March 2004. It recommended powers to make primary laws, twenty more Members, and a government legally separate from the Assembly. Much of that was carried into the Government of Wales Act 2006, which received Royal Assent on 25 July 2006. It set up the Welsh Assembly Government and the First Minister in law, gave the Assembly the power to make laws of its own, called Assembly Measures, and opened the way to full Acts of the Assembly if the people agreed in a referendum." + c("tl", "senh", "act06"),
    "!! place-senedd",
    "On St David’s Day 2006 the Queen opened the new Senedd building on the waterfront in Cardiff Bay. On 3 March 2011 Wales voted by 63.5 per cent to 36.5 per cent for the Assembly to make Acts in all its devolved fields, and in 2020 the National Assembly became Senedd Cymru, the Welsh Parliament." + c("senh", "tl"),
    "-> story-long-road-to-the-senedd.html | The Long Road to the Senedd",
    "## The Act That Gave Wales a Voice",
    "The Government of Wales Act 1998 was a modest law in its powers and a great one in what it began. It gave the Cymry (the Welsh) a national body chosen by their own votes, a leader elected in Cardiff Bay, and a law that told the new Assembly to treat Cymraeg and English on a basis of equality. The road to it ran from Cymru Fydd in 1886, through the 240,652 names of 1956 and the No of 1979, to the 6,721 votes of September 1997. More than four and a half centuries after the Laws in Wales Acts of 1535 and 1542 joined Wales to England in law, an Act of the same Parliament gave Wales a national assembly of its own. Every step since, the Act of 2006, the Yes of 2011 and the Senedd of today, stands on the foundation laid in 1998." + c("act", "senh", "pet", "res79", "res97"),
    "## Further Reading",
    "The Government of Wales Act 1998 can be read as it was passed on legislation.gov.uk, with the Act of 2006 beside it. The Senedd’s own History of Devolution sets out the dates in order, and its blog marks the twentieth year since the referendum with the words of those who were there. Hansard holds the Parliament for Wales petition of 1956 and the debates on the Bill in 1997. The BBC’s referendum site of 1997 still carries the White Paper’s main points and the results of 1979 and 1997, and its timeline of 2017 follows the Assembly from its first days.",
]

P_CY = [
    "Ar 31 Gorffennaf 1998 daeth Deddf Llywodraeth Cymru yn gyfraith. Mewn 159 adran a 18 atodlen creodd gorff newydd ag enw wedi’i ysgrifennu mewn dwy iaith: Cynulliad Cenedlaethol Cymru, neu National Assembly for Wales. Bron chwe chan mlynedd wedi i Owain Glyndŵr alw ei senedd i Fachynlleth, byddai pobl Cymru’n ethol corff cenedlaethol eu hunain, i lefaru ac i weithredu dros y wlad gyfan." + c("act", "tl"),
    "Ni ddaeth y Ddeddf o unman. Roedd yn ffrwyth mwy na chanrif o ymgyrchu, deiseb a lofnodwyd gan bron chwarter miliwn o bobl, colled drom yn 1979, a refferendwm yn 1997 a enillwyd o ddim ond 6,721 o bleidleisiau. Dyma hanes y gyfraith honno, o ochr Cymru: o ble y daeth, beth a ddywedodd, a beth a ddechreuodd." + c("senh", "pet", "res97"),
    "!! gw-tyhywel",
    "|| Y gyfraith | Deddf Llywodraeth Cymru 1998, 159 adran a 18 atodlen",
    "|| Cydsyniad Brenhinol | 31 Gorffennaf 1998",
    "|| Beth a greodd | Cynulliad Cenedlaethol Cymru, trigain aelod, un corff corfforaethol",
    "|| Y bleidlais y tu ôl iddi | 18 Medi 1997: Ie 559,419, Na 552,698, mwyafrif o 6,721",
    "|| Yr etholiad cyntaf | 6 Mai 1999",
    "|| Y cyfarfod cyntaf | 12 Mai 1999, yn Nhŷ Crucywel ym Mae Caerdydd",
    "|| Sut y gwyddom | Wedi’i gofnodi: y Ddeddf ei hun, Hansard, cofnod y Cynulliad ei hun, a phleidleisiau cyfrifedig 1979 a 1997",
    "## O Cymru Fydd i Aeaf 1979",
    "Mae’r alwad am hunanlywodraeth i Gymru yn hen. Yn 1881 Deddf Cau ar y Sul oedd y gyfraith gyntaf a basiodd y Senedd yn Llundain i Gymru’n unig, ac yn 1886 sefydlwyd Cymru Fydd i weithio dros ymreolaeth i Gymru. Yn y ganrif newydd cafodd Cymru gyrff ei hun fesul un: Bwrdd Addysg Cymru yn 1907, a datgysylltu’r Eglwys yng Nghymru yn 1920." + c("senh"),
    "-> event-cymru-fydd.html | Cymru Fydd",
    "Wedi’r Ail Ryfel Byd sefydlodd y llywodraeth Gyngor Cymru a Mynwy yn 1948, corff a allai gynghori ond nid llywodraethu. Yn 1951 penodwyd Gweinidog Materion Cymreig am y tro cyntaf, swydd iau yn y Swyddfa Gartref, a’i chodi’n Weinidog Gwladol yn 1954." + c("senh"),
    "Yn y 1950au daeth ymgyrch Senedd i Gymru, dan arweiniad yr Arglwyddes Megan Lloyd George. Ar 24 Ebrill 1956 cludodd Goronwy Roberts, AS Caernarfon, ei deiseb i Dŷ’r Cyffredin, wedi’i llofnodi gan 240,652 o bobl Cymru. Gofynnai i’r Tŷ basio Deddf i sicrhau i Gymru Senedd ag awdurdod deddfu digonol ym materion Cymru." + c("senh", "pet"),
    "Nid enillodd y ddeiseb senedd, ond aeth y ffordd ymlaen. Wedi etholiad cyffredinol 1964 crëwyd swydd Ysgrifennydd Gwladol Cymru, ac yn 1965 agorodd y Swyddfa Gymreig ei drysau, gyda thai, llywodraeth leol a ffyrdd ar y dechrau, ac addysg, iechyd a’r amgylchedd wedyn. Yn 1967 ehangodd Deddf yr Iaith Gymraeg newydd y defnydd o’r Gymraeg mewn bywyd cyhoeddus." + c("senh"),
    "Yn 1973 argymhellodd Comisiwn Kilbrandon gyrff etholedig i Gymru a’r Alban, a phasiodd y Senedd yn Llundain Ddeddf Cymru 1978 i sefydlu cynulliad. Yn gyntaf gofynnwyd i bobl Cymru. Ar Ddydd Gŵyl Dewi, 1 Mawrth 1979, y cwestiwn oedd: ‘Do you want the provisions of the Wales Act 1978 to be put into effect?’ Pleidleisiodd 243,048 o bobl Ie a 956,330 Na. Ar 26 Mehefin 1979 cymeradwyodd Tŷ’r Cyffredin y gorchymyn a ddiddymodd y Ddeddf." + c("senh", "res79", "rep79"),
    "-> event-devolution-rejected.html | Gwrthod Datganoli, 1979",
    "Roedd yr ateb yn eglur, a derbyniwyd ef. Eto nid aeth y cwestiwn i ffwrdd. Drwy’r 1980au parhaodd pwerau’r Swyddfa Gymreig i dyfu, a rhoddwyd llawer o waith cyhoeddus i gyrff penodedig, y cwangos, nas etholwyd gan neb yng Nghymru. Tyfodd y galw i’r llywodraeth honno ateb i’r bobl a wasanaethai. Rhoddodd Deddf yr Iaith Gymraeg 1993 statws cyfreithiol cyfartal i’r Gymraeg â’r Saesneg a diddymu Deddfau Uno 1535 a 1542. Erbyn 1997, yng ngeiriau hanes y Senedd ei hun, roedd barn y cyhoedd wedi newid." + c("senh"),
    "-> story-laws-in-wales-acts.html | Y Deddfau Uno, 1535 a 1542",
    "## Llais dros Gymru",
    "Ar 1 Mai 1997 enillodd Llafur yr etholiad cyffredinol gydag addewid yn ei maniffesto i ddatganoli grym i Gymru a’r Alban, os cytunai’r bobl mewn refferenda. Yr Ysgrifennydd Gwladol newydd dros Gymru oedd Ron Davies, AS Caerffili ers 1983, a fyddai’n arwain yr ymgyrch dros bleidlais Ie." + c("tl", "hrd", "senq"),
    "Ym mis Gorffennaf 1997 gosododd y llywodraeth ei chynlluniau mewn Papur Gwyn o’r enw A Voice for Wales, Llais dros Gymru. Byddai gan y Cynulliad drigain aelod: deugain wedi’u hethol yn yr etholaethau, fel aelodau seneddol, ac ugain wedi’u hethol o restrau pleidiau drwy fath o gynrychiolaeth gyfrannol. Byddai’n cymryd cyllideb Ysgrifennydd Gwladol Cymru, tua £7 biliwn bryd hynny, a’i bŵer i wneud is-ddeddfau, y gorchmynion a’r rheoliadau a wneir dan Ddeddfau Seneddol." + c("wp", "tl"),
    "Byddai ei feysydd yn eang: datblygu economaidd; amaeth, coedwigaeth, pysgodfeydd a bwyd; diwydiant a hyfforddiant; addysg; llywodraeth leol; iechyd a gwasanaethau cymdeithasol personol; tai; yr amgylchedd a chynllunio; trafnidiaeth a ffyrdd; y celfyddydau a diwylliant, gyda’r Gymraeg ei hun; y dreftadaeth adeiledig; a chwaraeon a hamdden. Byddai trethi, amddiffyn, polisi tramor, nawdd cymdeithasol, yr heddlu a’r llysoedd yn aros yn San Steffan. Byddai’r Cynulliad yn cyfarfod yng Nghaerdydd ac yn eistedd am dymor penodol o bedair blynedd." + c("wp"),
    "Roedd un peth arall yn gwneud y cynllun yn wahanol. Yn wahanol i San Steffan, byddai’r Cynulliad yn un corff corfforaethol, heb linell gyfreithiol rhwng y gweinidogion a’r aelodau a’u daliai i gyfrif. Y nod oedd Cynulliad a weithiai drwy gonsensws." + c("tl", "senq"),
    "Cyn y gellid adeiladu dim, roedd Cymru i gael ei holi. Roedd ymgyrch drawsbleidiol, Ie dros Gymru, wedi’i lansio ar 10 Chwefror 1997, gyda Kevin Morgan yn gadeirydd, Daran Hill yn drefnydd cenedlaethol, a grwpiau’n codi ar draws y wlad, o ‘Teachers Say Yes’ i ‘Women Say Yes’. Gofynnodd Llafur, y Democratiaid Rhyddfrydol a Phlaid Cymru i gyd am bleidlais Ie, a hefyd TUC Cymru, y rhan fwyaf o’r Eglwysi Rhydd a rhai Ceidwadwyr. Cyflwynwyd yr achos yn erbyn gan ymgyrch o’r enw Just Say No." + c("camp"),
    "## Bore Da Iawn yng Nghymru",
    "Diwrnod pleidleisio oedd dydd Iau 18 Medi 1997. Dewisai’r pleidleiswyr rhwng dau ddatganiad: ‘I agree that there should be a Welsh Assembly’ ac ‘I do not agree that there should be a Welsh Assembly’. Aeth y cyfrif ymlaen drwy’r nos, wrth i ddwy sir a bwrdeistref sirol ar hugain Cymru gyhoeddi fesul un." + c("res97", "tl"),
    "Pan ddaeth y canlyniad olaf, roedd 559,419 o bobl wedi cytuno a 552,698 heb gytuno. Roedd Cymru wedi dweud Ie, o 50.3 y cant i 49.7 y cant, mwyafrif o 6,721 o bleidleisiau o blith mwy nag 1.1 miliwn a fwriwyd." + c("res97", "senq", "tl"),
    "Dechreuodd Ron Davies ei araith ar y canlyniad â geiriau a gofir o hyd: ‘Good morning, and it is a very good morning in Wales’, bore da, a bore da iawn yng Nghymru. Ysgrifennodd Leighton Andrews, Aelod Cynulliad a gweinidog yn ddiweddarach, fod ennill ymgyrch genedlaethol o lai na saith mil o bleidleisiau yn gwneud pob taflen olaf, pob cam olaf a phob drws olaf a gurwyd yn werth chweil." + c("senq"),
    "Ddeunaw mlynedd ynghynt, roedd pedwar pleidleisiwr o bob pump wedi dweud Na. Nawr roedd cenhedlaeth newydd wedi ateb yr hen gwestiwn y ffordd arall. Roedd agosrwydd y bleidlais yn gwneud y canlyniad yn fwy gwerthfawr fyth: fe’i henillwyd stryd wrth stryd a drws wrth ddrws, gan bobl o lawer plaid a heb blaid." + c("res79", "res97", "camp"),
    "-> event-yes-to-devolution.html | Ie i Ddatganoli, 1997",
    "## Y Mesur yn Mynd Drwy’r Senedd",
    "Ar 26 Tachwedd 1997 cyflwynodd Ron Davies, gyda chefnogaeth y Prif Weinidog, Canghellor y Trysorlys a gweinidogion eraill, Fesur Llywodraeth Cymru yn Nhŷ’r Cyffredin: Mesur i sefydlu a gwneud darpariaeth ynghylch Cynulliad Cenedlaethol Cymru a swydd Archwilydd Cyffredinol Cymru, ac i ddiwygio rhai cyrff cyhoeddus Cymreig a diddymu eraill. Fe’i darllenwyd y tro cyntaf fel Mesur 88." + c("hpres"),
    "Yn yr ail ddarlleniad ar 8 Rhagfyr 1997 agorodd y ddadl â brawddeg blaen: ‘This is an historic moment for Wales’, mae hon yn foment hanesyddol i Gymru. Byddai’r corff newydd, meddai wrth Dŷ’r Cyffredin, yn dechrau dull newydd o wleidyddiaeth fwy cynhwysol, yn gweddu’n well i anghenion a chymeriad Cymru, ac yn agor peirianwaith llywodraeth Cymru i graffu cyhoeddus. Roedd y Mesur, meddai, yn troi addewidion y Papur Gwyn yn gyfraith yn ffyddlon." + c("h2r"),
    "Roedd yr enw wedi newid ar y ffordd. Soniai’r cynlluniau cynnar am ‘Welsh Assembly’; galwodd y Mesur ef yn Gynulliad Cenedlaethol Cymru, ac yn y ddadl croesawodd un aelod y newid. Roedd y Papur Gwyn wedi dod yn Fesur, ac aeth y Mesur yn awr drwy waith hir y ddau Dŷ, cymal wrth gymal." + c("h2r", "act"),
    "Ar 31 Gorffennaf 1998 cafodd Gydsyniad Brenhinol. Roedd Deddf Llywodraeth Cymru 1998 yn gyfraith, a’r gŵr a’i llywiodd drwy’r Senedd oedd Ron Davies." + c("act", "tl"),
    "-> person-ron-davies.html | Ron Davies",
    "## Beth a Ddywedai’r Ddeddf",
    "Dywedai’r adran gyntaf yn blaen: ‘There shall be an Assembly for Wales to be known as the National Assembly for Wales or Cynulliad Cenedlaethol Cymru.’ Roedd y Cynulliad i fod yn gorff corfforaethol, un corff yn ôl y gyfraith, a’r hyn a wnâi i’w wneud ar ran y Goron." + c("act"),
    "Byddai ganddo un aelod dros bob etholaeth seneddol yng Nghymru, deugain i gyd, a phedwar arall dros bob un o bum rhanbarth etholiadol, ugain i gyd: trigain aelod. Byddai gan bob pleidleisiwr ddwy bleidlais, un i aelod etholaeth ac un i ranbarth. Cynhelid yr etholiad cyntaf ar ddiwrnod a bennid drwy orchymyn, ac wedyn ar y dydd Iau cyntaf ym mis Mai bob pedair blynedd." + c("act", "h2r"),
    "Byddai’r Aelodau’n ethol llywydd a dirprwy i gadeirio eu cyfarfodydd. Byddent hefyd yn ethol un ohonynt i arwain, gyda theitl wedi’i osod yn y ddwy iaith: Prif Ysgrifennydd y Cynulliad, neu Assembly First Secretary. Byddai’r Prif Ysgrifennydd yn penodi Ysgrifenyddion y Cynulliad, a gyda’i gilydd byddent yn ffurfio’r pwyllgor gweithredol, pob un yn gyfrifol am un o feysydd gwaith y Cynulliad." + c("act"),
    "Ni allai’r Cynulliad wneud Deddfau ei hun. Deuai ei bwerau drwy drosglwyddo: caniatâi adran 22 i’r Goron, drwy Orchymyn yn y Cyfrin Gyngor, roi iddo swyddogaethau gweinidogion yng Nghymru. Enwai Atodlen 2 ddeunaw maes ar gyfer y trosglwyddo cyntaf, yn eu plith amaeth, coedwigaeth, pysgodfeydd a bwyd; henebion ac adeiladau hanesyddol; diwylliant; datblygu economaidd; addysg a hyfforddiant; iechyd; tai; llywodraeth leol; trafnidiaeth; dŵr ac amddiffyn rhag llifogydd; ac, yn olaf ar y rhestr, ‘the Welsh language’, y Gymraeg. Yn y meysydd hynny byddai’r Cynulliad yn gwneud yr is-ddeddfau a wnâi gweinidogion o’r blaen." + c("act", "senh"),
    "Rhoddodd adran 33 lais ehangach iddo: caiff y Cynulliad ystyried, a chyflwyno sylwadau priodol am, ‘unrhyw fater sy’n effeithio ar Gymru’. Beth bynnag y pwnc, gallai Aelodau etholedig Cymru bellach lefaru dros Gymru." + c("act"),
    "Ysgrifennodd y Ddeddf werthoedd hefyd i galon y corff newydd. Dywedai adran 47 wrth y Cynulliad, wrth gynnal ei fusnes, am roi effaith, cyn belled ag y bo’n briodol ac yn rhesymol ymarferol, i’r egwyddor y dylid trin y Saesneg a’r Gymraeg ar sail cydraddoldeb, a bu’n rhaid gwneud ei reolau sefydlog yn y ddwy iaith. Dan adran 122 safai testunau Cymraeg a Saesneg ei gyfreithiau ar yr un tir. Rhwymai adrannau eraill ef i gyfle cyfartal i bawb ac i gynllun datblygu cynaliadwy, a chreodd y Ddeddf Ombwdsmon Gweinyddiaeth Cymru." + c("act", "senh"),
    "-> event-the-government-of-wales-act.html | Deddf Llywodraeth Cymru",
    "## Yr Etholiad Cyntaf a’r Agoriad",
    "Ym mis Hydref 1998 olynodd Alun Michael Ron Davies yn Ysgrifennydd Gwladol Cymru. Ddydd Iau 6 Mai 1999 cynhaliodd Cymru ei hetholiad Cynulliad cyntaf. Enillodd Llafur 28 o’r trigain sedd, Plaid Cymru 17, y Ceidwadwyr 9 a’r Democratiaid Rhyddfrydol 6. Cipiodd Plaid Cymru seddi yn rhai o gadarnleoedd Llafur yng nghymoedd y de." + c("tl"),
    "Cyfarfu’r Cynulliad am y tro cyntaf ddydd Mercher 12 Mai 1999, yn Nhŷ Crucywel, adeilad swyddfa ar lan y dŵr ym Mae Caerdydd lle paratowyd siambr ddadlau. Cymerodd Alun Michael, fel Ysgrifennydd Gwladol, y gadair ar gyfer yr eitem gyntaf a soniodd am yr achlysur hanesyddol. Am un ar ddeg o’r gloch dewisodd yr Aelodau eu Llywydd: cynigiodd Dafydd Wigley Dafydd Elis-Thomas, nid oedd enwebiad arall, a chymerodd y gadair. Etholwyd Jane Davidson yn ddirprwy iddo." + c("rec99", "sen99", "tl"),
    "!! gw-siambr",
    "Am chwarter wedi un ar ddeg cynigiodd Rhodri Morgan Alun Michael yn Brif Ysgrifennydd. Nid oedd enwebiad arall, a daeth Alun Michael yn Brif Ysgrifennydd cyntaf Cymru. ‘Let us build that confident new Wales together’, adeiladwn y Gymru newydd hyderus honno gyda’n gilydd, meddai wrth yr Aelodau. Yr un diwrnod enwodd ei gabinet, gyda Rhodri Morgan dros ddatblygu economaidd a Jane Hutt dros iechyd a gwasanaethau cymdeithasol." + c("rec99", "tl"),
    "Ar 26 Mai 1999 agorodd y Frenhines a Thywysog Cymru’r Cynulliad. Ar 1 Gorffennaf 1999 daeth Gorchymyn Cynulliad Cenedlaethol Cymru (Trosglwyddo Swyddogaethau) i rym, ac aeth y pwerau a enwai o ddwylo gweinidogion yn Llundain i’r Aelodau a etholwyd gan bobl Cymru." + c("tl", "tof"),
    "-> event-the-first-assembly-election.html | Etholiad Cyntaf y Cynulliad",
    "## Proses, Nid Digwyddiad",
    "Roedd Ron Davies wedi galw datganoli yn ‘broses nid digwyddiad’, a dangosodd y blynyddoedd wedi 1999 beth a olygai. Ym mis Chwefror 2000 ymddiswyddodd Alun Michael yn Brif Ysgrifennydd, ac ar 15 Chwefror etholodd yr Aelodau Rhodri Morgan yn ei le. Erbyn Hydref 2000 roedd yn defnyddio’r teitl Prif Weinidog, ac ym mis Tachwedd 2001 penderfynodd y byddai ei weinyddiaeth yn cael ei galw’n Llywodraeth Cynulliad Cymru, fel y gallai pobl ei gwahaniaethu oddi wrth y Cynulliad cyfan." + c("senq", "tl"),
    "Roedd corff corfforaethol sengl 1998 wedi dod â dull mwy agored a chynhwysol o wleidyddiaeth, ond bu uno llywodraeth a chraffu mewn un corff yn anodd ei weithio. Yn 2002 penderfynodd y Cynulliad wahanu’r ddau, a’r flwyddyn honno sefydlwyd comisiwn dan yr Arglwydd Ivor Richard i edrych ar ei bwerau a’r ffordd y’i hetholid." + c("senh", "tl"),
    "Yn yr ail etholiad, ar 1 Mai 2003, etholwyd deg ar hugain o fenywod a deg ar hugain o ddynion, a daeth y Cynulliad y corff cyntaf o’i fath yn y byd â niferoedd cyfartal o’r ddau." + c("tl"),
    "Adroddodd Comisiwn Richard ar 31 Mawrth 2004. Argymhellodd bwerau i wneud deddfau sylfaenol, ugain Aelod arall, a llywodraeth ar wahân i’r Cynulliad yn gyfreithiol. Cariwyd llawer o hynny i Ddeddf Llywodraeth Cymru 2006, a gafodd Gydsyniad Brenhinol ar 25 Gorffennaf 2006. Sefydlodd Lywodraeth Cynulliad Cymru a’r Prif Weinidog yn y gyfraith, rhoddodd y pŵer i’r Cynulliad wneud deddfau ei hun, a elwid yn Fesurau’r Cynulliad, ac agorodd y ffordd i Ddeddfau llawn y Cynulliad pe cytunai’r bobl mewn refferendwm." + c("tl", "senh", "act06"),
    "!! place-senedd",
    "Ar Ddydd Gŵyl Dewi 2006 agorodd y Frenhines adeilad newydd y Senedd ar lan y dŵr ym Mae Caerdydd. Ar 3 Mawrth 2011 pleidleisiodd Cymru o 63.5 y cant i 36.5 y cant i’r Cynulliad wneud Deddfau ym mhob un o’i feysydd datganoledig, ac yn 2020 daeth y Cynulliad Cenedlaethol yn Senedd Cymru." + c("senh", "tl"),
    "-> story-long-road-to-the-senedd.html | Y Ffordd Hir i’r Senedd",
    "## Y Ddeddf a Roddodd Lais i Gymru",
    "Roedd Deddf Llywodraeth Cymru 1998 yn gyfraith gymedrol yn ei phwerau ac yn un fawr yn yr hyn a ddechreuodd. Rhoddodd i’r Cymry gorff cenedlaethol a ddewiswyd drwy eu pleidleisiau eu hunain, arweinydd a etholwyd ym Mae Caerdydd, a chyfraith a ddywedai wrth y Cynulliad newydd am drin y Gymraeg a’r Saesneg ar sail cydraddoldeb. Rhedai’r ffordd ati o Cymru Fydd yn 1886, drwy 240,652 o enwau 1956 a Na 1979, i 6,721 o bleidleisiau Medi 1997. Mwy na phedair canrif a hanner wedi i Ddeddfau Uno 1535 a 1542 gysylltu Cymru â Lloegr yn y gyfraith, rhoddodd Deddf gan yr un Senedd gynulliad cenedlaethol ei hun i Gymru. Mae pob cam ers hynny, Deddf 2006, Ie 2011 a’r Senedd heddiw, yn sefyll ar y sylfaen a osodwyd yn 1998." + c("act", "senh", "pet", "res79", "res97"),
    "## Darllen Pellach",
    "Gellir darllen Deddf Llywodraeth Cymru 1998 fel y’i pasiwyd ar legislation.gov.uk, gyda Deddf 2006 wrth ei hochr. Mae Hanes Datganoli’r Senedd ei hun yn gosod y dyddiadau mewn trefn, ac mae ei blog yn nodi ugain mlynedd ers y refferendwm drwy eiriau’r rhai a oedd yno. Mae Hansard yn cadw deiseb Senedd i Gymru 1956 a’r dadleuon ar y Mesur yn 1997. Mae gwefan refferendwm y BBC o 1997 yn dal i gynnwys prif bwyntiau’r Papur Gwyn a chanlyniadau 1979 a 1997, ac mae ei llinell amser o 2017 yn dilyn y Cynulliad o’i ddyddiau cyntaf.",
]

STORY = dict(id="government-of-wales-act-1998", era="modern", art="senedd", mins=12, figs=FIGS,
  people=["ron-davies", "megan-lloyd-george", "rhodri-morgan", "dafydd-elis-thomas", "dafydd-wigley"],
  places=["senedd"],
  links=[("laws-of-wales.html", "Laws Made for Wales", "Deddfau a Wnaed i Gymru"),
         ("event-yes-to-devolution.html", "Yes to Devolution, 1997", "Ie i Ddatganoli, 1997"),
         ("event-devolution-rejected.html", "Devolution Rejected, 1979", "Gwrthod Datganoli, 1979"),
         ("event-the-government-of-wales-act.html", "The Government of Wales Act", "Deddf Llywodraeth Cymru"),
         ("event-the-first-assembly-election.html", "The First Assembly Election", "Etholiad Cyntaf y Cynulliad"),
         ("event-cymru-fydd.html", "Cymru Fydd", "Cymru Fydd"),
         ("event-the-welsh-office.html", "The Welsh Office", "Y Swyddfa Gymreig"),
         ("story-long-road-to-the-senedd.html", "The Long Road to the Senedd", "Y Ffordd Hir i’r Senedd"),
         ("story-laws-in-wales-acts.html", "The Laws in Wales Acts, 1535 and 1542", "Y Deddfau Uno, 1535 a 1542"),
         ("person-ron-davies.html", "Ron Davies", "Ron Davies"),
         ("person-megan-lloyd-george.html", "Megan Lloyd George", "Megan Lloyd George"),
         ("person-rhodri-morgan.html", "Rhodri Morgan", "Rhodri Morgan"),
         ("place-senedd.html", "The Senedd, Cardiff Bay", "Y Senedd, Bae Caerdydd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Government of Wales Act 1998, which received Royal Assent on 31 July 1998, created the sixty-member National Assembly for Wales after Wales voted Yes by 6,721 votes on 18 September 1997. The long road from Cymru Fydd and the 1956 petition, Ron Davies and A Voice for Wales, what the Act said, the first election and meeting of May 1999, and the road to the Act of 2006.",
  sumCy="Creodd Deddf Llywodraeth Cymru 1998, a gafodd Gydsyniad Brenhinol ar 31 Gorffennaf 1998, Gynulliad Cenedlaethol Cymru o drigain aelod wedi i Gymru bleidleisio Ie o 6,721 o bleidleisiau ar 18 Medi 1997. Y ffordd hir o Cymru Fydd a deiseb 1956, Ron Davies a Llais dros Gymru, beth a ddywedai’r Ddeddf, etholiad a chyfarfod cyntaf Mai 1999, a’r ffordd at Ddeddf 2006.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "government-of-wales-act-1998": dict(cy_slug="deddf-llywodraeth-cymru-1998",
        picture="c:Cynulliad Cenedlaethol Cymru, Tŷ Hywel, Bae Caerdydd.jpg",
        related=["long-road-to-the-senedd", "laws-in-wales-acts", "when-did-wales-become-a-country"],
        subjects=["modern"], dwb=[],
        refs=[(_W, "UK Parliament", "Government of Wales Act 1998 (c. 38), as enacted", "legislation.gov.uk",
               "The Act itself: the Assembly, its sixty members, the First Secretary, the transfer of functions and the equal treatment of the two languages.",
               "Y Ddeddf ei hun: y Cynulliad, ei drigain aelod, y Prif Ysgrifennydd, trosglwyddo swyddogaethau a thrin y ddwy iaith yn gyfartal.", _ACT),
              (_W, "UK Parliament", "Government of Wales Act 2006 (c. 32), as enacted", "legislation.gov.uk",
               "The Act that followed the Richard Commission: the Welsh Assembly Government, Assembly Measures and the way to full law-making powers.",
               "Y Ddeddf a ddilynodd Gomisiwn Richard: Llywodraeth Cynulliad Cymru, Mesurau’r Cynulliad a’r ffordd at bwerau deddfu llawn.", _ACT06),
              (_W, "Senedd Cymru", "History of devolution", "Welsh Parliament",
               "The Senedd’s own account, from Cymru Fydd in 1886 to the Senedd of today.",
               "Hanes y Senedd ei hun, o Cymru Fydd yn 1886 hyd at Senedd heddiw.", _SENH),
              (_W, "Senedd Cymru", "Twenty quotes to mark twenty years since Wales said yes", "Senedd blog, 2017",
               "The referendum of 1997 in the words of those who took part.",
               "Refferendwm 1997 yng ngeiriau’r rhai a gymerodd ran.", _SENQ),
              (_W, "UK Parliament, Hansard", "Government of Wales Bill, second reading, 8 December 1997", "House of Commons",
               "Ron Davies opens the debate on the Bill: ‘This is an historic moment for Wales.’",
               "Ron Davies yn agor y ddadl ar y Mesur: ‘This is an historic moment for Wales.’", _H2R),
              (_W, "UK Parliament, Hansard", "Wales (Self-Government): petition, 24 April 1956", "House of Commons",
               "The Parliament for Wales petition, signed by 240,652 people.",
               "Deiseb Senedd i Gymru, wedi’i llofnodi gan 240,652 o bobl.", _PET),
              (_W, "BBC News", "Welsh Referendum 1997: briefings and results", "BBC, 1997",
               "The White Paper A Voice for Wales in brief, the campaigns, the 1979 referendum and the result of 1997.",
               "Y Papur Gwyn Llais dros Gymru yn gryno, yr ymgyrchoedd, refferendwm 1979 a chanlyniad 1997.", _BBC97),
              (_W, "Adrian Browne", "How Welsh devolution has evolved over two decades", "BBC News, 18 September 2017",
               "A dated timeline from the election of 1997 to the Act of 2017.",
               "Llinell amser ddyddiedig o etholiad 1997 hyd at Ddeddf 2017.", _BBCTL)]),
}
