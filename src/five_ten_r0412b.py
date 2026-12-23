"""Ten-minute top-ups, batch r0412b (4 December 2026): the event page The Senedd Building Opens and the town pages
Trawsfynydd and Kenfig (Cynffig). Lines go after the earlier top-ups (five_b2c.py for the Senedd, five_b2a.py for
Trawsfynydd, five_b2b.py for Kenfig). Read from the Senedd's own building-history pages, RSHP, the Royal household,
Amgueddfa Cymru, Cadw listed-building reports, Eryri National Park, the Gwynedd Archaeological Trust (Heneb) report on
First World War military landscapes, Heneb's historic landscape character areas and Leland's Itinerary in Wales."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_SEN = ("Senedd Cymru, Senedd at 15", "Senedd Cymru, Y Senedd yn 15")
_HENEB = ("Heneb, the Trust for Welsh Archaeology, Historic Landscape Characterisation",
          "Heneb, Ymddiriedolaeth Archaeoleg Cymru, Nodweddu Tirwedd Hanesyddol")

# ---------------------------------------------------------------- The Senedd building opens, 2006
_c("r0412b-senedd-2001", ("Senedd Cymru", "Senedd Cymru"), "Senedd Building History: 2001, Breaking Ground", _SEN,
   ("January 2001 the scheme design was approved and detailed design began; February pre-construction work; March a St "
    "David’s Day groundbreaking ceremony; May piling began; July piling completed, the Assembly ended the appointment of "
    "the Richard Rogers Partnership as architects and work on site stopped at the end of the month, after the Assembly "
    "decided to invite developers to propose ways to complete the design and construction; August the site was closed "
    "and secured and the public areas and the Pierhead Building made safe; September an advertisement in the Official "
    "Journal of the European Community drew a substantial number of expressions of interest; December a notice sought "
    "a project management company.",
    "Ionawr 2001 cymeradwywyd cynllun y prosiect a dechreuodd y cynllunio manwl; Chwefror gwaith rhagarweiniol; Mawrth "
    "seremoni torri’r dywarchen gyntaf ar Ddydd Gŵyl Dewi; Mai dechreuwyd gosod pyst sylfaen; Gorffennaf gorffennwyd y "
    "pyst, daeth y Cynulliad â phenodiad Partneriaeth Richard Rogers yn benseiri i ben a pheidiodd y gwaith ar y safle "
    "ddiwedd y mis, wedi i’r Cynulliad benderfynu gwahodd datblygwyr i gynnig ffyrdd o gwblhau’r cynllun a’r adeiladu; "
    "Awst caewyd a diogelwyd y safle a gwnaed y mannau cyhoeddus ac Adeilad y Pierhead yn ddiogel; Medi denodd hysbyseb "
    "yng Nghyfnodolyn Swyddogol y Gymuned Ewropeaidd nifer sylweddol o ddatganiadau o ddiddordeb; Rhagfyr ceisiwyd "
    "cwmni rheoli prosiect."),
   "https://senedd.wales/visit/our-estate/senedd-at-15/senedd-building-history-2001-breaking-ground")
_c("r0412b-senedd-2003", ("Senedd Cymru", "Senedd Cymru"), "Senedd Building History: 2003", _SEN,
   ("Tenders were received on 16 December 2002; in January 2003 Taylor Woodrow was appointed preferred bidder; on 1 July "
    "2003 the Assembly debated and agreed a lump-sum contract with Taylor Woodrow Construction Ltd for a ‘landmark "
    "Assembly Building Debating Chamber’ at £40.997m excluding VAT, and the First Minister signed the contract that day; "
    "Taylor Woodrow mobilised on site on 4 August; in mid August machinery arrived to drill boreholes for the earth heat "
    "exchanger system; the tower crane was erected on 24 October; on 21 November Lord Rogers visited the Assembly and "
    "the site.",
    "Daeth y tendrau i law ar 16 Rhagfyr 2002; ym mis Ionawr 2003 penodwyd Taylor Woodrow yn gynigydd a ffefrir; ar 1 "
    "Gorffennaf 2003 trafododd y Cynulliad a chytuno ar gontract cyfandaliad â Taylor Woodrow Construction Ltd am "
    "‘Siambr Drafod Adeilad y Cynulliad a fydd yn dirnod’ am £40.997m heb TAW, a llofnododd y Prif Weinidog y contract "
    "yr un diwrnod; daeth Taylor Woodrow i’r safle ar 4 Awst; ganol Awst cyrhaeddodd peiriannau i ddrilio tyllau ar "
    "gyfer y system cyfnewid gwres o’r ddaear; codwyd y craen tŵr ar 24 Hydref; ar 21 Tachwedd ymwelodd yr Arglwydd "
    "Rogers â’r Cynulliad a’r safle."),
   "https://senedd.wales/visit/our-estate/senedd-at-15/senedd-building-history-2003")
_c("r0412b-senedd-2004", ("Senedd Cymru", "Senedd Cymru"), "Senedd Building History: 2004", _SEN,
   ("April 2004 slate cladding of the external walls began, carried out by CB Watson, stone masons from Barry, and the "
    "roof steel went up: 421 tonnes of steel, with 21,090 bolts in 2,088 connections; July 2004 the Boardwalk was "
    "opened by the Finance Minister Sue Essex and the Presiding Officer Lord Elis-Thomas, with four schools present, "
    "handed over one year to the day after the contract was signed; August 2004 the lantern was lifted to the top of "
    "the roof cowl; September 2004 slate walling substantially complete on all external elevations; Pierhead Street and Harbour "
    "Drive were closed to vehicles and pedestrians from 19 July 2004, with walkers sent along the new Boardwalk from "
    "Mermaid Quay and the Pierhead to Britannia Quay; in August preparation began for the link bridge breakthrough to "
    "Crickhowell House, and in September work on the link bridges began.",
    "Ebrill 2004 dechreuwyd gorchuddio’r waliau allanol â llechi, gwaith CB Watson, seiri maen o’r Barri, a chodwyd dur "
    "y to: 421 tunnell o ddur, gyda 21,090 o folltau mewn 2,088 o gysylltiadau; Gorffennaf 2004 agorwyd y Llwybr Pren "
    "gan y Gweinidog Cyllid Sue Essex a’r Llywydd yr Arglwydd Elis-Thomas, a phedair ysgol yn bresennol, flwyddyn i’r "
    "diwrnod wedi llofnodi’r contract; Awst 2004 codwyd y llusern i ben cwfl y to; Medi 2004 roedd y waliau llechi "
    "bron yn gyflawn ar bob wyneb allanol; caewyd Stryd y Pierhead a Harbour Drive i gerbydau a cherddwyr o 19 "
    "Gorffennaf 2004, a chyfeiriwyd cerddwyr ar hyd y Llwybr Pren newydd o Gei’r Fôr-forwyn a’r Pierhead i Gei "
    "Britannia; ym mis Awst dechreuwyd paratoi i dorri drwodd i Crickhowell House ar gyfer y pontydd cyswllt, ac ym mis "
    "Medi dechreuodd y gwaith ar y pontydd."),
   "https://senedd.wales/visit/our-estate/senedd-at-15/senedd-building-history-2004")
_c("r0412b-senedd-2005", ("Senedd Cymru", "Senedd Cymru"), "Senedd Building History: 2005", _SEN,
   ("May 2005 the biomass boiler was installed; July lantern glazing complete and the debating chamber lights working; "
    "August public access opened across the front of the site, from Mermaid Quay past the Pierhead Building to "
    "Britannia Quay, and all the aluminium tubes lining the funnel were installed; September desks and wall panelling in "
    "the Debating Chamber nearly complete and oak flooring begun; October the Members’ tea room complete after the art "
    "panels were installed; November furniture installation began throughout the building.",
    "Mai 2005 gosodwyd y boeler biomas; Gorffennaf gorffennwyd gwydro’r llusern ac roedd goleuadau’r siambr drafod yn "
    "gweithio; Awst agorwyd mynediad i’r cyhoedd ar draws blaen y safle, o Gei’r Fôr-forwyn heibio i Adeilad y Pierhead "
    "i Gei Britannia, a gosodwyd pob un o’r tiwbiau alwminiwm sy’n leinio’r twndis; Medi roedd y desgiau a phaneli’r "
    "waliau yn y Siambr bron yn gyflawn a dechreuwyd y llawr derw; Hydref gorffennwyd ystafell de’r Aelodau wedi gosod y "
    "paneli celf; Tachwedd dechreuwyd gosod y dodrefn drwy’r adeilad."),
   "https://senedd.wales/visit/our-estate/senedd-at-15/senedd-building-history-2005")
_c("r0412b-senedd-building", ("Senedd Cymru", "Senedd Cymru"), "The Senedd Building", ("Senedd Cymru", "Senedd Cymru"),
   ("Site chosen April 1998 by Ron Davies and leased for 150 years for £1; Sir Richard Rogers won the international "
    "competition; the revised design approved early 2001; the Taylor Woodrow consortium won the design-and-build "
    "contract in 2003, with a design team of BDSP, Arup and the Richard Rogers Partnership led by Taylor Woodrow; "
    "an over-sailing roof meant to create a public gathering space; designed to be as transparent as possible, to "
    "symbolise open democracy and contribute to sustainable development; earth heat exchange, natural ventilation and "
    "light, a biomass boiler and rainwater harvesting; opened 1 March 2006.",
    "Dewiswyd y safle ym mis Ebrill 1998 gan Ron Davies a’i brydlesu am 150 mlynedd am £1; enillodd Syr Richard Rogers "
    "y gystadleuaeth ryngwladol; cymeradwywyd y cynllun diwygiedig ddechrau 2001; enillodd consortiwm Taylor Woodrow y "
    "contract dylunio ac adeiladu yn 2003, gyda thîm dylunio o BDSP, Arup a Phartneriaeth Richard Rogers dan arweiniad "
    "Taylor Woodrow; to sy’n ymestyn drosodd i greu man ymgynnull cyhoeddus; wedi’i gynllunio i fod mor dryloyw ag sy’n "
    "bosibl, yn symbol o ddemocratiaeth agored ac yn cyfrannu at ddatblygu cynaliadwy; cyfnewid gwres o’r ddaear, "
    "awyru a golau naturiol, boeler biomas a chasglu dŵr glaw; agorwyd 1 Mawrth 2006."),
   "https://senedd.wales/visit/our-estate/the-senedd-building/")
_c("r0412b-rshp", ("RSHP", "RSHP"), "Senedd Cymru, Welsh Parliament",
   ("Rogers Stirk Harbour + Partners, project page", "Rogers Stirk Harbour + Partners, tudalen y prosiect"),
   ("The project began under a project management contract, but lacked certainty of cost and time, and RSHP was "
    "re-commissioned under a design-and-build fixed-price contract with Taylor Woodrow; the public spaces sit on a "
    "slate-clad plinth stepping up from the water; the funnel’s interior is lined with concentric aluminium rings, and a "
    "glazed lantern with a conical mirror reflects daylight into the chamber; the public gallery holds 128 people, "
    "including up to twelve wheelchair users; the main hall has two levels, the upper with a café and a glass floor "
    "over the chamber; terraces step down to the harbour wall and through the Old Dock opening to the boardwalk; "
    "elements were specified for a 100-year design life in the marine setting; energy use well below the best-practice "
    "average of 130 kWh per square metre.",
    "Dechreuodd y prosiect dan gontract rheoli prosiect, ond heb sicrwydd o gost ac amser, ac ailgomisiynwyd RSHP dan "
    "gontract dylunio ac adeiladu pris sefydlog gyda Taylor Woodrow; saif y mannau cyhoeddus ar blinth o lechi sy’n "
    "camu i fyny o’r dŵr; leinir y twndis â chylchoedd alwminiwm consentrig, ac mae llusern wydr gyda drych conigol yn "
    "adlewyrchu golau dydd i’r siambr; mae’r oriel gyhoeddus yn dal 128 o bobl, gan gynnwys hyd at ddeuddeg defnyddiwr "
    "cadair olwyn; mae dwy lefel i’r brif neuadd, a chaffi a llawr gwydr uwchben y siambr ar yr uchaf; mae terasau’n "
    "camu i lawr at wal yr harbwr a thrwy fwlch yr Hen Ddoc at y llwybr pren; cynlluniwyd y rhannau i bara can mlynedd "
    "yn awyr y môr; mae’r defnydd o ynni ymhell islaw cyfartaledd arfer gorau o 130 kWh y metr sgwâr."),
   "https://rshp.com/projects/civic/senedd-cymru-welsh-parliament/")
_c("r0412b-senedd-opening", ("Senedd Cymru", "Senedd Cymru"), "Senedd Building History: Official Opening", _SEN,
   ("1 March 2006: the Queen, the Duke of Edinburgh, the Prince of Wales and the Duchess of Cornwall; the Royal Salute "
    "by the Welsh Guards and the Royal Welsh on the plinth; a 21-gun salute by HMS Westminster from Britannia Quay; four "
    "Hawk jets of 208 Squadron flew over from Valley, Anglesey; the Queen unveiled a slate plaque engraved by Ieuan "
    "Rees, now behind the Neuadd reception desk; a fanfare and hymn by Richard Elfyn Jones played by the National Youth "
    "Symphonic Brass Wales; Gwyneth Lewis, the National Poet of Wales, recited ‘Horizon with People’, commissioned for "
    "the day; the New South Wales Parliament gave the Assembly a mace; the Presiding Officer gave the Queen the first "
    "gold strike of the £5 coin made by the Royal Mint at Llantrisant; the national anthem marked its 150th anniversary "
    "in 2006; in the evening Welsh National Opera’s The Flying Dutchman at the Wales Millennium Centre, with Bryn Terfel "
    "in the lead role.",
    "1 Mawrth 2006: y Frenhines, Dug Caeredin, Tywysog Cymru a Duges Cernyw; y Saliwt Brenhinol gan y Gwarchodlu "
    "Cymreig a’r Cymry Brenhinol ar y plinth; saliwt 21 gwn gan HMS Westminster o Gei Britannia; hedfanodd pedair awyren "
    "Hawk o Sgwadron 208 drosodd o’r Fali, Ynys Môn; dadorchuddiodd y Frenhines lechen wedi’i cherfio gan Ieuan Rees, "
    "sydd bellach y tu ôl i ddesg dderbyn y Neuadd; ffanfer ac emyn gan Richard Elfyn Jones, a chwaraewyd gan Bres "
    "Symffonig Ieuenctid Cenedlaethol Cymru; adroddodd Gwyneth Lewis, Bardd Cenedlaethol Cymru, ‘Horizon with People’, "
    "a gomisiynwyd ar gyfer y dydd; rhoddodd Senedd De Cymru Newydd fyrllysg i’r Cynulliad; rhoddodd y Llywydd i’r "
    "Frenhines y darn aur cyntaf o’r darn £5 a wnaed gan y Bathdy Brenhinol yn Llantrisant; roedd yr anthem genedlaethol "
    "yn 150 oed yn 2006; gyda’r nos, The Flying Dutchman gan Opera Cenedlaethol Cymru yng Nghanolfan Mileniwm Cymru, a "
    "Bryn Terfel yn y brif ran."),
   "https://senedd.wales/visit/our-estate/senedd-at-15/senedd-building-history-official-opening/")
_c("r0412b-queen-2006", ("Royal Household", "Y Teulu Brenhinol"), "An address by The Queen to the National Assembly for Wales, 2006",
   ("The Royal Family, royal.uk", "Y Teulu Brenhinol, royal.uk"),
   ("The Queen’s speech at the opening, 1 March 2006: the building ‘is grounded in the earth, but reminds us of the high "
    "ideals to which public service aspires’; ‘It is accessible and welcoming to all’; ‘It emphasises the openness of "
    "democracy’; ‘It shows pride and confidence - in the future of Wales’; she asked the Members to make the National "
    "Assembly ‘a true symbol of Wales’, expressing ‘the spirit of your rich and ancient culture’.",
    "Araith y Frenhines yn yr agoriad, 1 Mawrth 2006: mae’r adeilad ‘wedi’i wreiddio yn y ddaear, ond yn ein hatgoffa "
    "o’r delfrydau uchel y mae gwasanaeth cyhoeddus yn anelu atynt’; mae’n ‘hygyrch ac yn groesawgar i bawb’; mae’n "
    "‘pwysleisio natur agored democratiaeth’; mae’n ‘dangos balchder a hyder yn nyfodol Cymru’; gofynnodd i’r Aelodau "
    "wneud y Cynulliad Cenedlaethol ‘yn wir symbol o Gymru’, gan fynegi ‘ysbryd eich diwylliant cyfoethog a hynafol’."),
   "https://www.royal.uk/opening-welsh-assembly-cardiff-1-march-2006")
_c("r0412b-senedd-million", ("Senedd Cymru", "Senedd Cymru"), "Senedd welcomes millionth visitor",
   ("Senedd Cymru, news, 18 January 2012", "Senedd Cymru, newyddion, 18 Ionawr 2012"),
   ("On 18 January 2012 the Senedd welcomed its millionth visitor, Samantha Hailes of Cardiff, greeted by the Presiding "
    "Officer Rosemary Butler AM, who gave her a certificate and a tour; she called it ‘a stunning building in a perfect "
    "location’; Ivan Harbour of Rogers Stirk Harbour + Partners said ‘The Senedd remains very close to us’ and that the "
    "people of Wales had adopted it as their own; it was the first building in Wales awarded BREEAM ‘excellent’, was "
    "named the greenest government building in the UK in 2009, and its design and energy measures saved £100,000 in two "
    "years; it won a Civic Trust Award, a Chicago Athenaeum International Award and a RIBA national award.",
    "Ar 18 Ionawr 2012 croesawodd y Senedd ei miliynfed ymwelydd, Samantha Hailes o Gaerdydd, a gyfarchwyd gan y "
    "Llywydd Rosemary Butler AC, a roddodd dystysgrif a thaith iddi; galwodd hi’r lle yn ‘adeilad syfrdanol mewn "
    "lleoliad perffaith’; dywedodd Ivan Harbour o Rogers Stirk Harbour + Partners fod y Senedd ‘yn agos iawn atom o "
    "hyd’ a bod pobl Cymru wedi ei mabwysiadu’n eiddo iddynt eu hunain; dyma’r adeilad cyntaf yng Nghymru i gael BREEAM "
    "‘rhagorol’, fe’i henwyd yn adeilad llywodraeth gwyrddaf y Deyrnas Unedig yn 2009, ac arbedodd ei gynllun a’i "
    "fesurau ynni £100,000 mewn dwy flynedd; enillodd Wobr yr Ymddiriedolaeth Ddinesig, Gwobr Ryngwladol Chicago "
    "Athenaeum a gwobr genedlaethol RIBA."),
   "https://senedd.wales/senedd-now/news/senedd-welcomes-millionth-visitor/")

ADD["event:The Senedd building opens"] = dict(
    en=[
        "## A Stop on the Way",
        "The road from that first choice of site to the opening day was not a straight one. In January 2001 the scheme "
        "design was approved, and on St David’s Day that year, five years to the day before the Queen came, the first "
        "ground was broken in Cardiff Bay. Piling began in May and was finished by July.[[cite:r0412b-senedd-2001]]",
        "Then the work stopped. In July 2001 the Assembly ended the appointment of the Richard Rogers Partnership as "
        "architects, and at the end of the month work on the site came to a halt while the Assembly invited builders "
        "to propose how the design could be finished and built. Hoardings went up round the empty ground, and the "
        "Pierhead Building beside it was kept open and safe for the public.[[cite:r0412b-senedd-2001,g17-senedd-2001]] As the "
        "architects themselves later put it, the first contract had lacked certainty of cost and time, and so the "
        "answer was a new kind of contract, in which one builder would design and build for a fixed price, with the "
        "Rogers team brought back to finish their own design.[[cite:r0412b-rshp]] So the date moved: in April 2003 "
        "the Assembly’s Audit Committee reported that the building, first planned for April 2001, was now expected "
        "to be finished in the summer of 2005.[[cite:g17-senedd-audit-2003]]",
        "Tenders came in on 16 December 2002, and in January 2003 Taylor Woodrow was chosen as the preferred bidder. "
        "On 1 July 2003 the Assembly debated the contract, a lump sum of £40.997 million before VAT for what the motion "
        "called a ‘landmark Assembly Building Debating Chamber’, and agreed it. The First Minister signed the contract "
        "the same day.[[cite:r0412b-senedd-2003]]",
        "The builders did not work alone. The design team that Taylor Woodrow led brought together the Richard Rogers "
        "Partnership with the engineers of Arup and BDSP, and their brief was the one the building had carried from "
        "the start: to be as open to view as possible, a sign of open democracy, and to tread lightly on the earth. "
        "The great roof was to reach out beyond the walls and make a sheltered place where people could gather."
        "[[cite:r0412b-senedd-building]]",
        "## Raising the Roof",
        "On 4 August 2003 the builders came back onto the site. Within a fortnight great machines were drilling the "
        "boreholes for the earth heat exchangers, the pipes that would draw warmth and coolness from the ground beneath "
        "the bay. The tower crane rose on 24 October, and on 21 November Lord Rogers came to see his building begin "
        "again.[[cite:r0412b-senedd-2003]]",
        "The spring of 2004 brought the two materials that give the building its face. In April the slate cladding of "
        "the outer walls began, the work of CB Watson, stonemasons from Barry, and the steel of the roof started to go "
        "up: 421 tonnes of it, held by 21,090 bolts in 2,088 joints. By September the slate walls were all but "
        "finished on every side.[[cite:r0412b-senedd-2004]]",
        "The people of Cardiff saw the first fruit of the work that summer. In July 2004 the new Boardwalk along the "
        "water was opened by the Finance Minister, Sue Essex, and the Presiding Officer, Lord Elis-Thomas, with "
        "children from four schools there to watch, one year to the day after the contract had been signed. In August "
        "the lantern was lifted to the very top of the cowl, the glass crown that would bring daylight down into the "
        "Siambr.[[cite:r0412b-senedd-2004]]",
        "From 19 July that year Pierhead Street and Harbour Drive were shut to traffic and walkers alike, and people "
        "on their way round the bay were sent along the new Boardwalk instead. Behind the hoardings the builders "
        "began to cut through into Crickhowell House next door, and in September work started on the bridges that "
        "would join the new chamber to the offices where the members already worked, so that the old house and the "
        "new would stand together as one home for the Assembly.[[cite:r0412b-senedd-2004]]",
        "## Light, Oak and Aluminium",
        "Through 2005 the inside of the building took shape. In May the boiler that burns wood chips was put in, and by "
        "July the glazing of the lantern was finished and the lights of the debating chamber shone for the first time. "
        "In August every one of the aluminium tubes that line the funnel was in place, and in the same month the public "
        "could walk again along the front of the site, from Mermaid Quay past the Pierhead to Britannia Quay. By "
        "September the desks and the wall panels of the chamber were nearly done and the oak floor was being laid, and "
        "in November the furniture began to arrive.[[cite:r0412b-senedd-2005]]",
        "Those aluminium rings are what a visitor sees on looking up from the chamber: they climb the inside of the "
        "funnel to the lantern, where a cone of mirror throws the daylight back down onto the members below. The public "
        "gallery round the lower part of the funnel holds 128 people, with room for twelve wheelchair users, and from "
        "the café on the upper level of the main hall a floor of glass looks straight down into the chamber. Outside, "
        "terraces step down to the old harbour wall and run through the mouth of the Old Dock to the Boardwalk, and "
        "every part was chosen to last a hundred years in the salt air of the bay.[[cite:r0412b-rshp]]",
        "!! place-senedd",
        "## The Day of the Opening",
        "On the morning of 1 March 2006 the royal party was met on the slate plinth, where soldiers of the Welsh Guards "
        "and the Royal Welsh gave the Royal Salute. Out in the bay HMS Westminster fired twenty-one guns from Britannia "
        "Quay, and four Hawk jets of 208 Squadron flew over from Valley in Anglesey.[[cite:r0412b-senedd-opening]]",
        "Inside, the day was full of the arts of Wales. The Queen unveiled a plaque of slate cut by the letterer Ieuan "
        "Rees, which still hangs behind the reception desk of the Neuadd. Richard Elfyn Jones wrote a fanfare and a hymn "
        "for the day, played by the National Youth Symphonic Brass of Wales, and Gwyneth Lewis, the National Poet of "
        "Wales, read ‘Horizon with People’, a poem written for the opening.[[cite:r0412b-senedd-opening]]",
        "In the Siambr the Queen spoke to the members. The building, she said, ‘is grounded in the earth, but reminds us "
        "of the high ideals to which public service aspires’; it was ‘accessible and welcoming to all’, it emphasised "
        "‘the openness of democracy’, and it showed ‘pride and confidence’ in the future of Wales. She asked the members "
        "to make the National Assembly ‘a true symbol of Wales’.[[cite:r0412b-queen-2006]]",
        "The mace from New South Wales was carried in by that parliament’s own "
        "Serjeant-at-Arms, and the Presiding Officer gave the Queen the first gold striking of a new £5 coin, made by "
        "the Royal Mint at Llantrisant for her eightieth birthday. That year the national anthem, Hen Wlad fy Nhadau, "
        "was itself 150 years old, and it was played that day. In the evening the members went to the Wales "
        "Millennium Centre nearby to hear Welsh National Opera’s The Flying Dutchman, with Bryn Terfel in the lead "
        "role.[[cite:r0412b-senedd-opening]]",
        "!! person-rhodri-morgan",
        "## A Building Taken to Heart",
        "The people came. On 18 January 2012, "
        "less than six years after the opening, the Senedd welcomed its millionth visitor, Samantha Hailes of Cardiff, "
        "who was met by the Presiding Officer, Rosemary Butler, and shown round. She called it ‘a stunning building in "
        "a perfect location’. Ivan Harbour, one of its architects, said that ‘The Senedd remains very close to us’, "
        "and that the people of Wales had made it their own.[[cite:r0412b-senedd-million]]",
        "Its care for the earth was not just a hope written into the brief. It was the first building in Wales to be "
        "rated ‘excellent’ under the BREEAM scheme, in 2009 it was named the greenest government building in the "
        "United Kingdom, and its design saved some £100,000 in energy over two years. Alongside its RIBA award it won "
        "a Civic Trust Award and an international award from the Chicago Athenaeum.[[cite:r0412b-senedd-million]] "
        "Slate from the hills, oak from the woods and the light of the sky over the bay: the home of the nation’s "
        "debates was built from Wales itself, and it was built to last.",
    ],
    cy=[
        "## Saib ar y Ffordd",
        "Nid oedd y ffordd o’r dewis cyntaf o safle hyd at ddiwrnod yr agoriad yn un syth. Ym mis Ionawr 2001 "
        "cymeradwywyd cynllun y prosiect, ac ar Ddydd Gŵyl Dewi y flwyddyn honno, bum mlynedd i’r diwrnod cyn i’r "
        "Frenhines ddod, torrwyd y dywarchen gyntaf ym Mae Caerdydd. Dechreuwyd gosod y pyst sylfaen ym mis Mai ac "
        "roeddent wedi’u gorffen erbyn mis Gorffennaf.[[cite:r0412b-senedd-2001]]",
        "Yna daeth y gwaith i ben. Ym mis Gorffennaf 2001 daeth y Cynulliad â phenodiad Partneriaeth Richard Rogers yn "
        "benseiri i ben, ac ar ddiwedd y mis peidiodd y gwaith ar y safle tra gwahoddai’r Cynulliad adeiladwyr i gynnig "
        "sut y gellid gorffen y cynllun a’i godi. Codwyd hysbysfyrddau o amgylch y tir gwag, a chadwyd Adeilad y "
        "Pierhead gerllaw ar agor ac yn ddiogel i’r cyhoedd.[[cite:r0412b-senedd-2001,g17-senedd-2001]] Fel y dywedodd y penseiri eu "
        "hunain yn ddiweddarach, nid oedd sicrwydd o gost nac amser yn y contract cyntaf, ac felly’r ateb oedd contract "
        "o fath newydd, lle byddai un adeiladwr yn cynllunio ac yn codi’r adeilad am bris sefydlog, a thîm Rogers yn "
        "dod yn ôl i orffen eu cynllun eu hunain.[[cite:r0412b-rshp]] Felly symudodd y dyddiad: ym mis Ebrill 2003 "
        "adroddodd Pwyllgor Archwilio’r Cynulliad fod disgwyl gorffen yr adeilad, a gynlluniwyd gyntaf ar gyfer Ebrill "
        "2001, yn haf 2005.[[cite:g17-senedd-audit-2003]]",
        "Daeth y tendrau i law ar 16 Rhagfyr 2002, ac ym mis Ionawr 2003 dewiswyd Taylor Woodrow yn gynigydd a ffefrir. "
        "Ar 1 Gorffennaf 2003 trafododd y Cynulliad y contract, cyfandaliad o £40.997 miliwn cyn TAW am yr hyn a alwai’r "
        "cynnig yn ‘Siambr Drafod Adeilad y Cynulliad a fydd yn dirnod’, a chytuno arno. Llofnododd y Prif Weinidog y "
        "contract yr un diwrnod.[[cite:r0412b-senedd-2003]]",
        "Nid gweithio ar eu pennau eu hunain a wnâi’r adeiladwyr. Daeth y tîm dylunio dan arweiniad Taylor Woodrow â "
        "Phartneriaeth Richard Rogers ynghyd â pheirianwyr Arup a BDSP, a’u briff oedd yr un a fu gan yr adeilad o’r "
        "dechrau: bod mor agored i’r golwg ag oedd modd, yn arwydd o ddemocratiaeth agored, a throedio’n ysgafn ar y "
        "ddaear. Roedd y to mawr i ymestyn y tu hwnt i’r muriau a chreu lle cysgodol lle gallai pobl ymgynnull."
        "[[cite:r0412b-senedd-building]]",
        "## Codi’r To",
        "Ar 4 Awst 2003 daeth yr adeiladwyr yn ôl i’r safle. Cyn pen pythefnos roedd peiriannau mawr yn drilio’r tyllau "
        "ar gyfer y cyfnewidwyr gwres o’r ddaear, y pibellau a fyddai’n tynnu cynhesrwydd ac oerni o’r ddaear o dan y bae. "
        "Codwyd y craen tŵr ar 24 Hydref, ac ar 21 Tachwedd daeth yr Arglwydd Rogers i weld ei adeilad yn dechrau o’r "
        "newydd.[[cite:r0412b-senedd-2003]]",
        "Daeth gwanwyn 2004 â’r ddau ddefnydd sy’n rhoi ei wyneb i’r adeilad. Ym mis Ebrill dechreuwyd gorchuddio’r "
        "waliau allanol â llechi, gwaith CB Watson, seiri maen o’r Barri, a dechreuodd dur y to godi: 421 tunnell ohono, "
        "wedi’i ddal gan 21,090 o folltau mewn 2,088 o uniadau. Erbyn mis Medi roedd y waliau llechi bron yn orffenedig "
        "ar bob ochr.[[cite:r0412b-senedd-2004]]",
        "Gwelodd pobl Caerdydd ffrwyth cyntaf y gwaith yr haf hwnnw. Ym mis Gorffennaf 2004 agorwyd y Llwybr Pren newydd "
        "ar hyd y dŵr gan y Gweinidog Cyllid, Sue Essex, a’r Llywydd, yr Arglwydd Elis-Thomas, a phlant o bedair ysgol "
        "yno i wylio, flwyddyn i’r diwrnod wedi llofnodi’r contract. Ym mis Awst codwyd y llusern i ben uchaf y cwfl, y "
        "goron wydr a fyddai’n dod â golau dydd i lawr i’r Siambr.[[cite:r0412b-senedd-2004]]",
        "O 19 Gorffennaf y flwyddyn honno caewyd Stryd y Pierhead a Harbour Drive i draffig a cherddwyr fel ei gilydd, "
        "ac anfonwyd pobl ar eu ffordd o amgylch y bae ar hyd y Llwybr Pren newydd yn lle hynny. Y tu ôl i’r "
        "hysbysfyrddau dechreuodd yr adeiladwyr dorri drwodd i Crickhowell House drws nesaf, ac ym mis Medi dechreuodd "
        "y gwaith ar y pontydd a fyddai’n cysylltu’r siambr newydd â’r swyddfeydd lle roedd yr aelodau eisoes yn "
        "gweithio, fel y safai’r hen dŷ a’r newydd gyda’i gilydd yn un cartref i’r Cynulliad.[[cite:r0412b-senedd-2004]]",
        "## Golau, Derw ac Alwminiwm",
        "Drwy gydol 2005 cymerodd tu mewn yr adeilad ei ffurf. Ym mis Mai gosodwyd y boeler sy’n llosgi sglodion pren, "
        "ac erbyn mis Gorffennaf roedd gwydro’r llusern wedi’i orffen a goleuadau’r siambr drafod yn disgleirio am y tro "
        "cyntaf. Ym mis Awst roedd pob un o’r tiwbiau alwminiwm sy’n leinio’r twndis yn ei le, ac yn yr un mis gallai’r "
        "cyhoedd gerdded eto ar hyd blaen y safle, o Gei’r Fôr-forwyn heibio i’r Pierhead i Gei Britannia. Erbyn mis Medi "
        "roedd desgiau a phaneli waliau’r siambr bron wedi’u gorffen a’r llawr derw’n cael ei osod, ac ym mis Tachwedd "
        "dechreuodd y dodrefn gyrraedd.[[cite:r0412b-senedd-2005]]",
        "Y cylchoedd alwminiwm hynny a wêl ymwelydd wrth edrych i fyny o’r siambr: maent yn dringo tu mewn y twndis at y "
        "llusern, lle mae côn o ddrych yn taflu golau dydd yn ôl i lawr ar yr aelodau islaw. Mae’r oriel gyhoeddus o "
        "amgylch rhan isaf y twndis yn dal 128 o bobl, gyda lle i ddeuddeg defnyddiwr cadair olwyn, ac o’r caffi ar "
        "lefel uchaf y brif neuadd mae llawr gwydr yn edrych yn syth i lawr i’r siambr. Y tu allan, mae terasau’n camu i "
        "lawr at hen wal yr harbwr ac yn rhedeg drwy geg yr Hen Ddoc at y Llwybr Pren, a dewiswyd pob rhan i bara can "
        "mlynedd yn awyr hallt y bae.[[cite:r0412b-rshp]]",
        "!! place-senedd",
        "## Diwrnod yr Agoriad",
        "Ar fore 1 Mawrth 2006 cyfarchwyd y parti brenhinol ar y plinth llechi, lle rhoddodd milwyr y Gwarchodlu "
        "Cymreig a’r Cymry Brenhinol y Saliwt Brenhinol. Allan yn y bae taniodd HMS Westminster un gwn ar hugain o Gei "
        "Britannia, a hedfanodd pedair awyren Hawk o Sgwadron 208 drosodd o’r Fali ym Môn.[[cite:r0412b-senedd-opening]]",
        "Y tu mewn, roedd y dydd yn llawn o gelfyddydau Cymru. Dadorchuddiodd y Frenhines lechen wedi’i llythrennu gan "
        "Ieuan Rees, sy’n dal i hongian y tu ôl i ddesg dderbyn y Neuadd. Ysgrifennodd Richard Elfyn Jones ffanfer ac "
        "emyn ar gyfer y dydd, a chwaraewyd gan Bres Symffonig Ieuenctid Cenedlaethol Cymru, a darllenodd Gwyneth Lewis, "
        "Bardd Cenedlaethol Cymru, ‘Horizon with People’, cerdd a ysgrifennwyd ar gyfer yr agoriad."
        "[[cite:r0412b-senedd-opening]]",
        "Yn y Siambr anerchodd y Frenhines yr aelodau. Roedd yr adeilad, meddai, ‘wedi’i wreiddio yn y ddaear, ond yn "
        "ein hatgoffa o’r delfrydau uchel y mae gwasanaeth cyhoeddus yn anelu atynt’; roedd yn ‘hygyrch ac yn "
        "groesawgar i bawb’, yn pwysleisio ‘natur agored democratiaeth’, ac yn dangos ‘balchder a hyder’ yn nyfodol "
        "Cymru. Gofynnodd i’r aelodau wneud y Cynulliad Cenedlaethol ‘yn wir symbol o Gymru’.[[cite:r0412b-queen-2006]]",
        "Cariwyd y byrllysg o Dde Cymru Newydd i mewn gan Ringyll wrth Arfau’r senedd honno ei "
        "hun, a rhoddodd y Llywydd i’r Frenhines y darn aur cyntaf o ddarn £5 newydd, a wnaed gan "
        "y Bathdy Brenhinol yn Llantrisant ar gyfer ei phen-blwydd yn bedwar ugain. Y flwyddyn honno roedd yr anthem "
        "genedlaethol, Hen Wlad fy Nhadau, ei hun yn 150 oed, a chwaraewyd hi y diwrnod hwnnw. Gyda’r nos aeth yr "
        "aelodau i Ganolfan Mileniwm Cymru gerllaw i glywed The Flying Dutchman gan Opera Cenedlaethol Cymru, a Bryn "
        "Terfel yn y brif ran.[[cite:r0412b-senedd-opening]]",
        "!! person-rhodri-morgan",
        "## Adeilad a Gymerwyd at y Galon",
        "Daeth y bobl. Ar 18 Ionawr 2012, lai "
        "na chwe blynedd wedi’r agoriad, croesawodd y Senedd ei miliynfed ymwelydd, Samantha Hailes o Gaerdydd, a "
        "gyfarchwyd gan y Llywydd, Rosemary Butler, a’i thywys o amgylch. Galwodd hi’r lle yn ‘adeilad syfrdanol mewn "
        "lleoliad perffaith’. Dywedodd Ivan Harbour, un o’i benseiri, fod y Senedd ‘yn agos iawn atom o hyd’, a bod "
        "pobl Cymru wedi ei gwneud yn eiddo iddynt eu hunain.[[cite:r0412b-senedd-million]]",
        "Nid gobaith wedi’i ysgrifennu yn y briff yn unig oedd ei ofal am y ddaear. Hwn oedd yr adeilad cyntaf yng "
        "Nghymru i gael y radd ‘rhagorol’ dan gynllun BREEAM, yn 2009 fe’i henwyd yn adeilad llywodraeth gwyrddaf y "
        "Deyrnas Unedig, ac arbedodd ei gynllun tua £100,000 o ynni mewn dwy flynedd. Yn ogystal â’i wobr RIBA, "
        "enillodd Wobr yr Ymddiriedolaeth Ddinesig a gwobr ryngwladol gan y Chicago Athenaeum."
        "[[cite:r0412b-senedd-million]] Llechi o’r bryniau, derw o’r coedydd a golau’r awyr dros y bae: o Gymru ei hun "
        "y codwyd cartref dadleuon y genedl, a’i godi i bara.",
    ],
)

# ---------------------------------------------------------------- Trawsfynydd
_c("r0412b-museum-porius", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "ECM: Trawsfynydd; Bedd Porius Stone",
   ("Amgueddfa Cymru – Museum Wales, Collections Online, item 32.523", "Amgueddfa Cymru, Casgliadau Ar-lein, eitem 32.523"),
   ("Dated 425–500; a memorial for Porius, buried at Trawsfynydd; a large, roughly hewn slab; translation of the "
    "inscription: ‘Porius lies here in the tomb. He was a Christian man’; site: Maes y bedd field, Pen-y-stryd, "
    "Trawsfynydd; donated 30 November 1932; height 790 mm, width 1080 mm, depth 220 mm, weight 240 kg.",
    "Dyddiad 425–500; cofeb i Porius, a gladdwyd yn Nhrawsfynydd; slab mawr wedi’i naddu’n fras; cyfieithiad o’r "
    "arysgrif: ‘Yma yn y bedd y gorwedd Porius. Gŵr Cristnogol ydoedd’; safle: cae Maes y bedd, Pen-y-stryd, "
    "Trawsfynydd; rhodd ar 30 Tachwedd 1932; uchder 790 mm, lled 1080 mm, dyfnder 220 mm, pwysau 240 kg."),
   "https://museum.wales/collections/online/object/6608f5c9-0e5d-3fe8-b04b-c8ac9477b994")
_c("r0412b-cadw-madryn", ("Cadw", "Cadw"), "Church of St Madryn, Trawsfynydd (listed building 4846, Grade II)", _CADW,
   ("Within a walled churchyard with a lychgate, on Church Street; a double-aisled parish church which may keep some "
    "medieval fabric; the north aisle is the original church of nave and chancel, the south aisle and porch added in "
    "the 16th century; restored 1853–4, the roof rebuilt using some 14th-century arch-braced trusses; a fire destroyed "
    "the west end in 1978 and it was restored and re-roofed; the arcade has an entablature made of discarded pews, two "
    "dated 1772 and 1779; a window in a recess of the north wall shows the patron saint, St Madryn; an intricately traceried 19th-century "
    "octagonal font with a tall carved wooden cover; an early 20th-century east window of the south aisle depicting "
    "Jesu Mercy and St David, to Elizabeth Hatton Wood of Pantglas, 1904.",
    "Mewn mynwent â mur a phorth mynwent, ar Stryd yr Eglwys; eglwys blwyf ddwy-ale a all gadw peth o’i gwead "
    "canoloesol; yr ale ogleddol yw’r eglwys wreiddiol o gorff a changell, ychwanegwyd yr ale ddeheuol a’r porth yn yr "
    "unfed ganrif ar bymtheg; adferwyd 1853–4, ac ailgodwyd y to gan ddefnyddio rhai o gyplau bwa-frys y bedwaredd "
    "ganrif ar ddeg; dinistriodd tân y pen gorllewinol yn 1978 ac fe’i hadferwyd a’i haildoi; mae cornis yr arcêd wedi’i "
    "wneud o hen seddau, dwy ohonynt â’r dyddiadau 1772 a 1779; mae ffenestr mewn cilfach yn y mur gogleddol yn dangos "
    "nawddsant yr eglwys, Madryn; bedyddfaen wythonglog o’r bedwaredd ganrif ar bymtheg ag addurn cywrain a chlawr "
    "pren cerfiedig tal; ffenestr ddwyreiniol yr ale ddeheuol o ddechrau’r ugeinfed ganrif yn dangos Iesu Trugarog a "
    "Dewi Sant, er cof am Elizabeth Hatton Wood o Bantglas, 1904."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4846")
_c("r0412b-cadw-moriah", ("Cadw", "Cadw"), "Capel Moriah, Trawsfynydd (listed building 82534, Grade II)", _CADW,
   ("Prominent in a railed enclosure above Pen y Garreg Street in the centre of the village; a late 19th-century chapel "
    "built to replace an earlier chapel on the site, itself rebuilt in 1839 as a reset slate tablet records; Romanesque "
    "style, grey rock-faced stone with pale dressings, paired round-headed doorways and a triple-arched window; listed "
    "as an ambitiously scaled chapel on an important site in the village centre.",
    "Mewn lle amlwg o fewn rheiliau uwchben Stryd Pen y Garreg yng nghanol y pentref; capel o ddiwedd y bedwaredd "
    "ganrif ar bymtheg a godwyd yn lle capel cynharach ar y safle, a ailgodwyd ei hun yn 1839 fel y cofnoda llechen "
    "wedi’i hailosod; arddull Romanésg, carreg lwyd wynebarw gydag addurniadau golau, drysau dwbl bwa-crwn a ffenestr "
    "fwa driphlyg; rhestrwyd fel capel uchelgeisiol ei faint ar safle pwysig yng nghanol y pentref."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=82534")
_c("r0412b-cadw-viaduct", ("Cadw", "Cadw"), "Viaduct over Nant y Lladron, Cwm Prysor (listed building 82545)", _CADW,
   ("A late 19th-century viaduct of local stone of ten round arches on the Trawsfynydd to Bala section of the line; the "
    "Bala to Ffestiniog section opened on 1 November 1882, passenger services were withdrawn on 2 January 1960 and "
    "freight on 27 January 1961; the Great Western Railway built the line from Bala to win a share of the Blaenau slate "
    "traffic but did not; it did carry a great share of troop trains to Trawsfynydd for the Army ranges in the "
    "mountains south-east of the village.",
    "Traphont o garreg leol o ddiwedd y bedwaredd ganrif ar bymtheg, â deg bwa crwn, ar ran Trawsfynydd i’r Bala o’r "
    "lein; agorwyd y rhan o’r Bala i Ffestiniog ar 1 Tachwedd 1882, daeth y gwasanaeth teithwyr i ben ar 2 Ionawr 1960 "
    "a’r nwyddau ar 27 Ionawr 1961; adeiladodd Rheilffordd y Great Western y lein o’r Bala i gael cyfran o fasnach "
    "lechi Blaenau ond methodd; ond cariodd gyfran fawr o drenau milwyr i Drawsfynydd ar gyfer meysydd tanio’r Fyddin "
    "yn y mynyddoedd i’r de-ddwyrain o’r pentref."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=82545")
_c("r0412b-gat-ranges", ("Gwynedd Archaeological Trust", "Ymddiriedolaeth Archaeolegol Gwynedd"),
   "First World War Military Sites: Military Landscapes, Part 1: Report and Gazetteer (report 1248)",
   ("Gwynedd Archaeological Trust, now part of Heneb; with a summary by Robert Johnston, University of Sheffield",
    "Ymddiriedolaeth Archaeolegol Gwynedd, sydd bellach yn rhan o Heneb; gyda chrynodeb gan Robert Johnston, Prifysgol Sheffield"),
   ("The range at Trawsfynydd was established under the Military Manoeuvres Bill 1900; by 1913 it was one of the Royal "
    "Artillery’s main practice ranges with Lark Hill, West Down and Okehampton; the low rolling hills and the hidden "
    "valley of Cwm Cain suited the new long-range artillery barrage beyond line of sight; the range first covered just "
    "over 8,000 acres and over 13,000 acres in the early 1950s; the camp was first near the station at Bryn Goleu, and "
    "in 1905 moved to Bronaber, below Rhiw Goch, whose seventeenth-century house was the officers’ mess; a proposal to "
    "extend the range by 5,000 acres in 1948 led to a public inquiry at Dolgellau in November 1949 and protests in "
    "1951; the ranges closed in 1957/8 and the land returned to its owners, some bought by the Forestry Commission; "
    "First World War practice trenches survive on Mynydd Bach; University of Sheffield surveys 2008–2013 with the "
    "Snowdonia National Park Authority, and fieldwork by Keith O’Brien of Trawsfynydd.",
    "Sefydlwyd maes tanio Trawsfynydd dan Fesur Symudiadau Milwrol 1900; erbyn 1913 roedd yn un o brif feysydd ymarfer "
    "y Magnelwyr Brenhinol gyda Lark Hill, West Down ac Okehampton; roedd y bryniau isel tonnog a chwm cudd Cwm Cain yn "
    "gweddu i’r dull newydd o danio magnelau pell y tu hwnt i olwg; roedd y maes yn gyntaf ychydig dros 8,000 erw a "
    "thros 13,000 erw yn nechrau’r 1950au; roedd y gwersyll yn gyntaf ger yr orsaf ym Mryn Goleu, ac yn 1905 symudodd i "
    "Fronaber, islaw Rhiw Goch, a’i dŷ o’r ail ganrif ar bymtheg yn ffreutur y swyddogion; arweiniodd cynnig i estyn y "
    "maes 5,000 erw yn 1948 at ymchwiliad cyhoeddus yn Nolgellau ym mis Tachwedd 1949 a phrotestiadau yn 1951; caewyd y "
    "meysydd yn 1957/8 a dychwelwyd y tir i’w berchnogion, a phrynwyd peth gan y Comisiwn Coedwigaeth; mae ffosydd "
    "ymarfer o’r Rhyfel Byd Cyntaf ar Fynydd Bach; arolygon Prifysgol Sheffield 2008–2013 gydag Awdurdod Parc "
    "Cenedlaethol Eryri, a gwaith maes gan Keith O’Brien o Drawsfynydd."),
   "https://heneb.org.uk/archive/gwynedd/ww1/reports/militarylandscapes.pdf")
_c("r0412b-eryri-traws", ("Eryri National Park", "Parc Cenedlaethol Eryri"), "Discover Trawsfynydd: A journey through history and heritage",
   ("Eryri National Park Authority", "Awdurdod Parc Cenedlaethol Eryri"),
   ("A small military camp at Bryn Golau about 1900; in 1906 the War Office set up a larger, more permanent site at "
    "Rhiw Goch, and local landowners were forced to sell land; an artillery practice area for the Regular and "
    "Territorial Army; in the First World War it housed soldiers and was a prisoner-of-war camp, and in the Second "
    "World War again a prisoner-of-war camp, mainly for Italian prisoners; in 1948 the range covered 8,403 acres; after "
    "the military role ended in 1957–58 the site housed more than 800 workers building the power station; the North "
    "Wales Power Company’s Maentwrog hydro-electric station was working by October 1928, and four dams made Llyn "
    "Trawsfynydd, about 1,200 acres and roughly 5 miles long; Gerald Williams, Hedd Wyn’s nephew, born at Yr Ysgwrn in "
    "1929, gave his life to keeping the door open to visitors.",
    "Gwersyll milwrol bach ym Mryn Golau tua 1900; yn 1906 sefydlodd y Swyddfa Ryfel safle mwy a mwy parhaol yn Rhiw "
    "Goch, a gorfodwyd tirfeddianwyr lleol i werthu tir; maes ymarfer magnelau i’r Fyddin Reolaidd a’r Fyddin "
    "Diriogaethol; yn y Rhyfel Byd Cyntaf rhoddai gartref i filwyr ac roedd yn wersyll carcharorion rhyfel, ac yn yr Ail "
    "Ryfel Byd eto’n wersyll carcharorion, Eidalwyr yn bennaf; yn 1948 roedd y maes yn 8,403 erw; wedi i’r gwaith "
    "milwrol ddod i ben yn 1957–58 rhoddai’r safle gartref i dros 800 o weithwyr a oedd yn codi’r atomfa; roedd gorsaf "
    "drydan dŵr Maentwrog Cwmni Pŵer Gogledd Cymru yn gweithio erbyn Hydref 1928, a gwnaeth pedwar argae Lyn "
    "Trawsfynydd, tua 1,200 erw a thua 5 milltir o hyd; rhoddodd Gerald Williams, nai Hedd Wyn, a anwyd yn yr Ysgwrn yn "
    "1929, ei fywyd i gadw’r drws yn agored i ymwelwyr."),
   "https://eryri.gov.wales/discover-trawsfynydd-a-journey-through-history-and-heritage/")

_c("r0412b-cadw-rhiwgoch", ("Cadw", "Cadw"), "Rhiw-goch including gatehouse, Bronaber (listed building 4848, Grade II)", _CADW,
   ("A large house of early 17th-century origin; the initials and date in the spandrels of the main doorway, M / R LL, "
    "are for Robert and Mary Lloyd, 1610; over the gatehouse arch a shield of arms, a chevron between three crows, "
    "attributed to Llywarch ap Bran, from whom these Lloyds claimed descent, with the Latin ‘Sequere iustitiam et "
    "invenies vitam’ (miscarved), also seen at Corsygedol, and on the inner wall a shield held by a crowned lion and a "
    "dragon; in the mid 19th century the centre of a farmstead of over 446 acres, owned by Watkin Williams Wynne and "
    "farmed by William Pugh; most of the original interior was lost when the War Department took it as officers’ "
    "quarters before and during the First World War; after the army sold it, it was extended and became a hotel and inn.",
    "Tŷ mawr o ddechrau’r ail ganrif ar bymtheg; y llythrennau a’r dyddiad ym mhleth y prif ddrws, M / R LL, yw Robert a "
    "Mary Lloyd, 1610; uwchben bwa’r porthdy mae tarian arfau, ceibr rhwng tair brân, a briodolir i Lywarch ap Brân, y "
    "dywedai’r Llwydiaid hyn eu bod yn disgyn ohono, gyda’r Lladin ‘Sequere iustitiam et invenies vitam’ (wedi’i "
    "gam-gerfio), a welir hefyd yng Nghors y Gedol, ac ar y mur mewnol darian a ddelir gan lew coronog a draig; yng "
    "nghanol y bedwaredd ganrif ar bymtheg roedd yn ganolbwynt fferm o dros 446 erw, eiddo Watkin Williams Wynne, a "
    "ffermid gan William Pugh; collwyd y rhan fwyaf o’r tu mewn gwreiddiol pan gymerodd yr Adran Ryfel ef yn llety "
    "swyddogion cyn ac yn ystod y Rhyfel Byd Cyntaf; wedi i’r fyddin ei werthu, fe’i hestynnwyd a daeth yn westy a "
    "thafarn."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4848")

_c("r0412b-dwb-john-roberts", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), "ROBERTS, JOHN (1576 - 1610), Benedictine monk and martyr",
   ("Emyr Gwynne Jones, Dictionary of Welsh Biography, 1959", "Emyr Gwynne Jones, Y Bywgraffiadur Cymreig, 1959"),
   ("Born at Trawsfynydd in 1576; his father Robert, a son of Ellis ap William ap Gruffydd of Rhiwgoch, so a cousin of Robert Lloyd of Rhiwgoch; S. John's College, Oxford, 1595/6; became a Roman Catholic in Paris; S. Alban's College, Valladolid, 18 October 1598; joined the Benedictines as Fra. Juan de Mervinia; ordained priest 1602 and came to England in April 1603; arrested four times and exiled; arrested a fifth time in London in 1610 and executed 10 December; one of the founders and first prior of S. Gregory's College, Douai, 1606-7.",
    "Ganed yn Nhrawsfynydd yn 1576; ei dad Robert, mab i Ellis ap William ap Gruffydd o Riwgoch, felly’n gefnder i Robert Lloyd o Riwgoch; Coleg Sant Ioan, Rhydychen, 1595/6; troes yn Gatholig ym Mharis; Coleg Sant Alban, Valladolid, 18 Hydref 1598; ymunodd â’r Benedictiaid fel Fra. Juan de Mervinia; ordeiniwyd yn offeiriad yn 1602 a daeth i Loegr yn Ebrill 1603; ei ddal bedair gwaith a’i alltudio; ei ddal y bumed waith yn Llundain yn 1610 a’i ddienyddio ar 10 Rhagfyr; un o sylfaenwyr a phrior cyntaf Coleg Sant Gregori, Douai, 1606-7."),
   "https://biography.wales/article/s-ROBE-JOH-1576")


ADD["town:town-trawsfynydd"] = dict(
    en=[
        "## The Stone of Porius",
        "Between the Romans who left Tomen y Mur and the castle builders of the Middle Ages, the parish keeps one "
        "witness of its own. In a field called Maes y Bedd, near Pen-y-stryd, there once lay a rough slab of stone, "
        "about three and a half feet across and weighing about 530 pounds, cut with a Latin epitaph. Amgueddfa "
        "Cymru, which has kept it since it was given to the museum in 1932, dates it between AD 425 and AD 500, and "
        "reads it as ‘Porius lies here in the tomb. He was a Christian man’.[[cite:r0412b-museum-porius]]",
        "!! anci-tomen-y-mur",
        "So within a lifetime or two of the end of Roman rule, a Christian of this upland was buried beside the old "
        "road and remembered in the language of the Church. The people of the parish never forgot him. When Samuel "
        "Lewis wrote of Trawsfynydd in 1849, he set the grave of Porius beside Llech Idris, the great standing stone "
        "that gave a farm its name and that tradition linked with Idris the giant.[[cite:f16a-lewis-trawsfynydd]] Old "
        "stones, old roads and old names lie close together on this moor.",
        "## The Church of Saint Madryn",
        "The faith that Porius held went on in the church on the square. Saint Madryn’s stands in a walled churchyard "
        "with a lychgate on Church Street, and Cadw finds that it may still keep some of its medieval walls. Its north "
        "aisle was the first church, nave and chancel in one, and a south aisle and porch were added in the sixteenth "
        "century, making the double-aisled plan that is still rare in a country church.[[cite:r0412b-cadw-madryn]]",
        "The church has had its trials. It was restored in 1853 and 1854, when the roof was rebuilt with some of its "
        "fourteenth-century arched timbers put back in place, and in 1978 a fire destroyed the west end, after which "
        "it was restored and roofed again. Inside, the timber arcade between the aisles has a beam made from old pews, "
        "two of them dated 1772 and 1779, and in a small recess of the north wall a window shows the saint himself, "
        "Madryn, keeping watch over his people. "
        "Near the door stands an octagonal font of the nineteenth century, finely carved and crowned with a tall "
        "wooden cover, and in the east window of the south aisle, put in to remember Elizabeth Hatton Wood of "
        "Pantglas in 1904, Saint David stands beside Christ, so that the patron of Wales keeps company with the "
        "patron of the parish.[[cite:r0412b-cadw-madryn]]",
        "## Saint John Roberts",
        "One son of the parish gave his life for the old faith. John Roberts was born at Trawsfynydd in 1576, a "
        "grandson of Ellis ap William ap Gruffydd of Rhiw Goch and so a cousin of Robert Lloyd of Rhiw Goch, Member of "
        "Parliament for Merioneth. He went up to St John’s College, Oxford, in 1596, studied law in London, and on a "
        "tour of the Continent became a Catholic in Paris. In October 1598 he entered the college of St Alban at "
        "Valladolid, and from there he joined the Benedictines, taking the name Juan de Mervinia, John of "
        "Merioneth.[[cite:r0412b-dwb-john-roberts]]",
        "He was ordained priest in 1602 and came to England as a missionary in April 1603. Four times he was arrested, "
        "once in November 1605 on suspicion of a part in the Gunpowder Plot, and four times he was sent into exile; and "
        "in between he helped to found St Gregory’s College at Douai in 1606 and 1607, and was its first prior. In 1610 "
        "he was taken in London for the fifth time, found guilty of high treason, and put to death on 10 December "
        "1610. He was one of the pioneers who brought the Order of Saint Benedict back to Britain.[[cite:r0412b-dwb-john-roberts]]",
        "## The Chapels of the Village",
        "In the nineteenth century the chapels rose beside the church, and the greatest of them still stands above Pen "
        "y Garreg Street in the middle of the village. Capel Moriah was rebuilt in 1839, as a slate tablet in the wall "
        "of its yard records, and then built again on a grander scale late in the century, in the round-arched "
        "Romanesque style, of grey rock-faced stone with pale dressings, paired doorways and a triple window over them. "
        "Cadw lists it as an ambitiously scaled chapel on an important site, and from its railed terrace it looks down "
        "on the street that Hedd Wyn knew.[[cite:r0412b-cadw-moriah]]",
        "## The Railway Over Cwm Prysor",
        "In 1882 the railway came up the long valley from Bala. The line from Bala to Ffestiniog opened on 1 November "
        "that year, crossing the high ground east of the village on viaducts of local stone, one of them of ten round "
        "arches over Nant y Lladron in Cwm Prysor. The Great Western Railway had built it in the hope of a share of the "
        "rich slate trade of Blaenau Ffestiniog, and in that it was disappointed.[[cite:r0412b-cadw-viaduct]]",
        "It found a different trade instead, for it carried a great share of the troop trains that came to "
        "Trawsfynydd for the Army ranges in the hills south-east of the village. Passenger trains ran for the last "
        "time on 2 January 1960, and the last goods trains a year later, on 27 January 1961.[[cite:r0412b-cadw-viaduct]] "
        "The stone arches still stride across the valley beside the road to Bala.",
        "## The Camp and the Guns",
        "Those troop trains served one of the largest military landscapes in north Wales. The range at Trawsfynydd "
        "was set up under the Military Manoeuvres Bill of 1900, and by 1913 it was one of the main practice ranges of "
        "the Royal Artillery. Its low rolling hills and the hidden valley of Cwm Cain suited the new way of firing "
        "great guns at targets far beyond the gunners’ sight, and the remoteness of the place, its few people and "
        "its railway all helped to bring the army here.[[cite:r0412b-gat-ranges]]",
        "On the moor south of the village stood a house far older than any gun. Rhiw Goch was built by Robert and Mary Lloyd, "
        "whose initials and the date 1610 are cut above its main doorway. Over the arch of its gatehouse a shield "
        "carries three crows, the arms of Llywarch ap Brân, from whom the Lloyds traced their line, with a Latin "
        "motto, ‘follow justice and you will find life’, and on the inner wall a crowned lion and a dragon hold "
        "another shield. In the middle of the nineteenth century it was the centre of a farm of more than 446 acres, "
        "worked by William Pugh.[[cite:r0412b-cadw-rhiwgoch]]",
        "The first camp stood near the station at Bryn Goleu, but within a few years it moved south to Bronaber, on "
        "the land below Rhiw Goch, and the seventeenth-century house of Rhiw Goch became the officers’ mess. The War "
        "Office made local landowners sell their land for it.[[cite:r0412b-gat-ranges,r0412b-eryri-traws]] Most of the old fittings inside Rhiw "
        "Goch were lost while it housed the officers, and after the army sold it the house became a hotel and an "
        "inn.[[cite:r0412b-cadw-rhiwgoch]] In the First "
        "World War the camp housed soldiers and prisoners of war alike, and in the Second World War, when more lasting "
        "buildings replaced the tents, it was a camp again for prisoners, most of them Italians.[[cite:r0412b-eryri-traws]]",
        "The range grew with the years. It covered just over 8,000 acres at first, and a plan of 1948 to add another "
        "5,000 acres led to a public inquiry at Dolgellau in November 1949 and to protests in 1951. Even so, the "
        "range was closed in 1957 and 1958, and the land went back to its owners, some of it to the Forestry "
        "Commission.[[cite:r0412b-gat-ranges]] Practice trenches of the First World War can still be traced on Mynydd "
        "Bach, with small trenches for riflemen, places for mortars and machine guns, and trenches that linked the "
        "lines, just as the soldiers who went to France had learnt to dig them, and the archaeologists of the University of Sheffield, working with the National Park and with Keith "
        "O’Brien of Trawsfynydd, have mapped the sentry posts, flag posts and gun parks that the soldiers left on the "
        "moor.[[cite:r0412b-gat-ranges]]",
        "## Water, Power and the Open Door",
        "When the soldiers left, the camp found one more use. More than 800 men who came to build the power station "
        "by the lake were housed there.[[cite:r0412b-eryri-traws]] The lake itself was younger than the camp. The "
        "North Wales Power Company’s station at Maentwrog was working by October 1928, fed by the water held back by "
        "four dams, and Llyn Trawsfynydd now spreads over about 1,200 acres and some five miles of the valley floor."
        "[[cite:r0412b-eryri-traws]]",
        "Through all these changes one door in the parish stayed open. Gerald Williams, Hedd Wyn’s nephew, was born "
        "at Yr Ysgwrn in 1929, and he gave his life to welcoming the visitors who came to see the Black Chair and the "
        "poet’s home, keeping the door open just as his family had done since 1917.[[cite:r0412b-eryri-traws]] From the "
        "stone of Porius to the chair in the farmhouse kitchen, Trawsfynydd has always known how to keep its "
        "memories, and how to share them with all who come across the mountain.",
    ],
    cy=[
        "## Carreg Porius",
        "Rhwng y Rhufeiniaid a adawodd Domen y Mur ac adeiladwyr cestyll yr Oesoedd Canol, mae gan y plwyf un tyst o’i "
        "eiddo ei hun. Mewn cae o’r enw Maes y Bedd, ger Pen-y-stryd, gorweddai unwaith slab garw o garreg, tua thair "
        "troedfedd a hanner o led ac yn pwyso tua 530 pwys, ac arysgrif Ladin wedi’i thorri arni. Mae Amgueddfa "
        "Cymru, a fu’n ei chadw ers ei rhoi i’r amgueddfa yn 1932, yn ei dyddio rhwng 425 OC a 500 OC, ac yn ei darllen "
        "fel ‘Yma yn y bedd y gorwedd Porius. Gŵr Cristnogol ydoedd’.[[cite:r0412b-museum-porius]]",
        "!! anci-tomen-y-mur",
        "Felly o fewn oes neu ddwy i ddiwedd rheolaeth Rhufain, claddwyd Cristion o’r ucheldir hwn ger yr hen ffordd a’i "
        "gofio yn iaith yr Eglwys. Nid anghofiodd pobl y plwyf mohono. Pan ysgrifennodd Samuel Lewis am Drawsfynydd yn "
        "1849, gosododd fedd Porius ochr yn ochr â Llech Idris, y maen hir mawr a roddodd ei enw i fferm ac a gysylltai "
        "traddodiad ag Idris y cawr.[[cite:f16a-lewis-trawsfynydd]] Mae hen gerrig, hen ffyrdd a hen enwau’n gorwedd yn "
        "agos at ei gilydd ar y rhos hon.",
        "## Eglwys Sant Madryn",
        "Parhaodd y ffydd a goleddai Porius yn yr eglwys ar y sgwâr. Saif eglwys Sant Madryn mewn mynwent â mur a phorth "
        "mynwent ar Stryd yr Eglwys, ac mae Cadw o’r farn y gall gadw rhai o’i muriau canoloesol o hyd. Yr ale ogleddol "
        "oedd yr eglwys gyntaf, corff a changell yn un, ac ychwanegwyd ale ddeheuol a phorth yn yr unfed ganrif ar "
        "bymtheg, gan greu’r cynllun dwy-ale sy’n dal yn brin mewn eglwys wledig.[[cite:r0412b-cadw-madryn]]",
        "Cafodd yr eglwys ei phrofi. Fe’i hadferwyd yn 1853 a 1854, pan ailgodwyd y to a rhai o’i chyplau bwaog o’r "
        "bedwaredd ganrif ar ddeg yn cael eu rhoi’n ôl yn eu lle, ac yn 1978 dinistriodd tân y pen gorllewinol, ac wedi "
        "hynny fe’i hadferwyd a’i thoi o’r newydd. Y tu mewn, mae gan yr arcêd bren rhwng yr aleau drawst wedi’i wneud o "
        "hen seddau, a’r dyddiadau 1772 a 1779 ar ddwy ohonynt, ac mewn cilfach fach yn y mur gogleddol mae ffenestr yn "
        "dangos y sant ei hun, Madryn, yn gwylio dros ei bobl. Ger y drws "
        "saif bedyddfaen wythonglog o’r bedwaredd ganrif ar bymtheg, wedi’i gerfio’n gain a chlawr pren tal yn goron "
        "arno, ac yn ffenestr ddwyreiniol yr ale ddeheuol, a osodwyd er cof am Elizabeth Hatton Wood o Bantglas yn "
        "1904, saif Dewi Sant wrth ochr Crist, fel bod nawddsant Cymru’n cadw cwmni i nawddsant y plwyf."
        "[[cite:r0412b-cadw-madryn]]",
        "## Sant John Roberts",
        "Rhoddodd un o feibion y plwyf ei fywyd dros yr hen ffydd. Ganed John Roberts yn Nhrawsfynydd yn 1576, yn ŵyr i "
        "Ellis ap William ap Gruffydd o Riw Goch ac felly’n gefnder i Robert Lloyd o Riw Goch, Aelod Seneddol Meirionnydd. "
        "Aeth i Goleg Sant Ioan, Rhydychen, yn 1596, astudiodd y gyfraith yn Llundain, ac ar daith ar y Cyfandir troes yn "
        "Gatholig ym Mharis. Ym mis Hydref 1598 aeth i goleg Sant Alban yn Valladolid, ac oddi yno ymunodd â’r "
        "Benedictiaid, gan gymryd yr enw Juan de Mervinia, John o Feirionnydd.[[cite:r0412b-dwb-john-roberts]]",
        "Fe’i hordeiniwyd yn offeiriad yn 1602 a daeth i Loegr yn genhadwr ym mis Ebrill 1603. Fe’i daliwyd bedair "
        "gwaith, unwaith ym mis Tachwedd 1605 ar amheuaeth o fod â rhan yng Nghynllwyn y Powdr Gwn, a phedair gwaith "
        "fe’i hanfonwyd yn alltud; a rhwng hynny helpodd i sefydlu Coleg Sant Gregori yn Douai yn 1606 a 1607, a bu’n "
        "brior cyntaf arno. Yn 1610 fe’i daliwyd yn Llundain am y bumed waith, fe’i cafwyd yn euog o deyrnfradwriaeth, "
        "a’i ddienyddio ar 10 Rhagfyr 1610. Roedd yn un o’r arloeswyr a ddaeth ag Urdd Sant Bened yn ôl i Brydain.[[cite:r0412b-dwb-john-roberts]]",
        "## Capeli’r Pentref",
        "Yn y bedwaredd ganrif ar bymtheg cododd y capeli ochr yn ochr â’r eglwys, ac mae’r mwyaf ohonynt yn dal i sefyll "
        "uwchben Stryd Pen y Garreg yng nghanol y pentref. Ailgodwyd Capel Moriah yn 1839, fel y cofnoda llechen ym mur "
        "ei iard, ac yna fe’i codwyd eto ar raddfa fwy mawreddog yn niwedd y ganrif, yn null bwa-crwn y Romanésg, o "
        "garreg lwyd wynebarw gydag addurniadau golau, drysau dwbl a ffenestr driphlyg uwch eu pennau. Mae Cadw yn ei "
        "restru fel capel uchelgeisiol ei faint ar safle pwysig, ac o’i deras o fewn rheiliau mae’n edrych i lawr ar y "
        "stryd a adwaenai Hedd Wyn.[[cite:r0412b-cadw-moriah]]",
        "## Y Rheilffordd dros Gwm Prysor",
        "Yn 1882 daeth y rheilffordd i fyny’r cwm hir o’r Bala. Agorodd y lein o’r Bala i Ffestiniog ar 1 Tachwedd y "
        "flwyddyn honno, gan groesi’r tir uchel i’r dwyrain o’r pentref ar draphontydd o garreg leol, ac un ohonynt â deg "
        "bwa crwn dros Nant y Lladron yng Nghwm Prysor. Roedd Rheilffordd y Great Western wedi’i hadeiladu yn y gobaith o "
        "gael cyfran o fasnach lechi gyfoethog Blaenau Ffestiniog, ac yn hynny cafodd ei siomi.[[cite:r0412b-cadw-viaduct]]",
        "Cafodd fasnach wahanol yn lle hynny, oherwydd cariodd gyfran fawr o’r trenau milwyr a ddeuai i Drawsfynydd ar "
        "gyfer meysydd tanio’r Fyddin yn y bryniau i’r de-ddwyrain o’r pentref. Rhedodd y trenau teithwyr am y tro olaf "
        "ar 2 Ionawr 1960, a’r trenau nwyddau olaf flwyddyn yn ddiweddarach, ar 27 Ionawr 1961."
        "[[cite:r0412b-cadw-viaduct]] Mae’r bwâu cerrig yn dal i gamu ar draws y cwm wrth ymyl y ffordd i’r Bala.",
        "## Y Gwersyll a’r Gynnau",
        "Roedd y trenau milwyr hynny’n gwasanaethu un o dirweddau milwrol mwyaf gogledd Cymru. Sefydlwyd maes tanio "
        "Trawsfynydd dan Fesur Symudiadau Milwrol 1900, ac erbyn 1913 roedd yn un o brif feysydd ymarfer y Magnelwyr "
        "Brenhinol. Roedd ei fryniau isel tonnog a chwm cudd Cwm Cain yn gweddu i’r dull newydd o danio gynnau mawr at "
        "dargedau ymhell y tu hwnt i olwg y gynwyr, a helpodd pellter y lle, ei boblogaeth fechan a’i reilffordd i "
        "ddenu’r fyddin yma.[[cite:r0412b-gat-ranges]]",
        "Ar y rhos i’r de o’r pentref safai tŷ llawer hŷn nag unrhyw wn. Codwyd Rhiw Goch gan Robert a Mary Lloyd, y mae "
        "llythrennau eu henwau a’r dyddiad 1610 wedi’u torri uwchben y prif ddrws. Dros fwa’r porthdy mae tarian yn "
        "dwyn tair brân, arfau Llywarch ap Brân, yr olrheiniai’r Llwydiaid eu llinach ato, gydag arwyddair Lladin, "
        "‘dilyn gyfiawnder a chei fywyd’, ac ar y mur mewnol mae llew coronog a draig yn dal tarian arall. Yng nghanol "
        "y bedwaredd ganrif ar bymtheg roedd yn ganolbwynt fferm o dros 446 erw, a ffermid gan William Pugh."
        "[[cite:r0412b-cadw-rhiwgoch]]",
        "Safai’r gwersyll cyntaf ger yr orsaf ym Mryn Goleu, ond o fewn ychydig flynyddoedd symudodd i’r de i Fronaber, "
        "ar y tir islaw Rhiw Goch, a daeth tŷ Rhiw Goch o’r ail ganrif ar bymtheg yn ffreutur y swyddogion. Gorfododd y "
        "Swyddfa Ryfel dirfeddianwyr lleol i werthu eu tir ar ei gyfer.[[cite:r0412b-gat-ranges,r0412b-eryri-traws]] Collwyd y rhan fwyaf o’r hen bethau y tu mewn i "
        "Rhiw Goch tra oedd yn llety i’r swyddogion, ac wedi i’r fyddin ei werthu daeth yn westy a thafarn."
        "[[cite:r0412b-cadw-rhiwgoch]] Yn y "
        "Rhyfel Byd Cyntaf rhoddai’r gwersyll gartref i filwyr a charcharorion rhyfel fel ei gilydd, ac yn yr Ail Ryfel "
        "Byd, pan ddaeth adeiladau mwy parhaol yn lle’r pebyll, roedd yn wersyll carcharorion unwaith eto, Eidalwyr gan "
        "mwyaf.[[cite:r0412b-eryri-traws]]",
        "Tyfodd y maes gyda’r blynyddoedd. Roedd ychydig dros 8,000 erw ar y dechrau, ac arweiniodd cynllun yn 1948 i "
        "ychwanegu 5,000 erw arall at ymchwiliad cyhoeddus yn Nolgellau ym mis Tachwedd 1949 ac at brotestiadau yn 1951. "
        "Er hynny, caewyd y maes yn 1957 a 1958, ac aeth y tir yn ôl i’w berchnogion, a pheth ohono i’r Comisiwn "
        "Coedwigaeth.[[cite:r0412b-gat-ranges]] Gellir olrhain ffosydd ymarfer o’r Rhyfel Byd Cyntaf ar Fynydd Bach o "
        "hyd, gyda ffosydd bach i reifflwyr, mannau i forterau a gynnau peiriant, a ffosydd a gysylltai’r llinellau, "
        "yn union fel y dysgodd y milwyr a aeth i Ffrainc eu cloddio, ac mae archaeolegwyr Prifysgol Sheffield, gan weithio gyda’r Parc Cenedlaethol a chyda Keith O’Brien o "
        "Drawsfynydd, wedi mapio’r safleoedd gwylio, y pyst baner a’r parciau gynnau a adawodd y milwyr ar y rhos."
        "[[cite:r0412b-gat-ranges]]",
        "## Dŵr, Pŵer a’r Drws Agored",
        "Pan adawodd y milwyr, cafodd y gwersyll un defnydd arall. Rhoddwyd llety yno i dros 800 o ddynion a ddaeth i "
        "godi’r atomfa ger y llyn.[[cite:r0412b-eryri-traws]] Roedd y llyn ei hun yn iau na’r gwersyll. Roedd gorsaf "
        "Cwmni Pŵer Gogledd Cymru ym Maentwrog yn gweithio erbyn Hydref 1928, wedi’i bwydo gan y dŵr a ddelid yn ôl gan "
        "bedwar argae, ac mae Llyn Trawsfynydd heddiw’n ymestyn dros tua 1,200 erw a thua phum milltir o lawr y cwm."
        "[[cite:r0412b-eryri-traws]]",
        "Drwy’r holl newidiadau hyn arhosodd un drws yn y plwyf ar agor. Ganed Gerald Williams, nai Hedd Wyn, yn yr "
        "Ysgwrn yn 1929, a rhoddodd ei fywyd i groesawu’r ymwelwyr a ddeuai i weld y Gadair Ddu a chartref y bardd, gan "
        "gadw’r drws yn agored fel y gwnaethai ei deulu er 1917.[[cite:r0412b-eryri-traws]] O garreg Porius hyd at y "
        "gadair yng nghegin y ffermdy, mae Trawsfynydd wedi gwybod erioed sut i gadw ei hatgofion, a sut i’w "
        "rhannu â phawb a ddaw dros y mynydd.",
    ],
)

# ---------------------------------------------------------------- Kenfig
_c("r0412b-heneb-burrows", ("Heneb", "Heneb"), "Merthyr Mawr, Kenfig and Margam Burrows: Kenfig Burrows", _HENEB,
   ("The burrows are mostly the Kenfig National Nature Reserve and part of the Kenfig SSSI; a Neolithic polished axe of "
    "Graiglwyd (Penmaenmawr) type shows early settlement; the be-sanded town lay west of the castle and St James’s "
    "church on either side of the Roman road, Heol Las, probably the High Street of the 13th-century Ordinances, with a "
    "rectilinear street pattern and settlement within and without its wall; incorporated by 1147, attacked in 1167 and "
    "1183, further damage in the 13th century and at the hands of Llywelyn Bren in 1315; in the first half of the 14th "
    "century between 142 and 144 burgages; abandoned to the sand by 1470; between 1471 and 1485 a new church of St "
    "James built at Pyle, partly with material from Kenfig; the castle, excavated in 1924, built before 1135 as a tower "
    "in a polygonal enclosure with a timber palisade and ditch, later rebuilt in stone, probably after 1183, altered in "
    "1232 and 1295, and finally dismantled in 1405; Kenfig Pool is the largest stretch of natural fresh water in "
    "Glamorgan, a fishery of Margam Abbey, shown on a 16th-century map joined to the sea by a ‘gutter’; sale "
    "particulars of 1782, when the Talbots of Margam bought it, describe a rabbit warren of 100 acres within stone walls.",
    "Gwarchodfa Natur Genedlaethol Cynffig yw’r twyni gan mwyaf, a rhan o SoDdGA Cynffig; mae bwyell Neolithig wedi’i "
    "chaboli o fath Graiglwyd (Penmaenmawr) yn dangos anheddu cynnar; gorweddai’r dref dan y tywod i’r gorllewin o’r "
    "castell ac eglwys Sant Iago o boptu’r ffordd Rufeinig, Heol Las, Stryd Fawr Ordinhadau’r drydedd ganrif ar ddeg fwy "
    "na thebyg, â strydoedd unionsyth ac anheddau o fewn ac o’r tu allan i’w mur; corfforwyd erbyn 1147, ymosodwyd arni "
    "yn 1167 a 1183, rhagor o ddifrod yn y drydedd ganrif ar ddeg a gan Lywelyn Bren yn 1315; yn hanner cyntaf y "
    "bedwaredd ganrif ar ddeg rhwng 142 a 144 o leiniau bwrdais; wedi’i gadael i’r tywod erbyn 1470; rhwng 1471 a 1485 "
    "codwyd eglwys newydd Sant Iago yn y Pîl, yn rhannol â defnydd o Gynffig; y castell, a gloddiwyd yn 1924, a godwyd "
    "cyn 1135 yn dŵr mewn clos amlochrog â phalis pren a ffos, a’i ailgodi mewn carreg yn ddiweddarach, wedi 1183 fwy na "
    "thebyg, a’i newid yn 1232 a 1295, a’i ddatgymalu’n derfynol yn 1405; Pwll Cynffig yw’r darn mwyaf o ddŵr croyw "
    "naturiol ym Morgannwg, pysgodfa i Abaty Margam, a ddangosir ar fap o’r unfed ganrif ar bymtheg yn gysylltiedig â’r "
    "môr gan ‘gwter’; mae manylion gwerthu 1782, pan brynodd Talbotiaid Margam ef, yn disgrifio cwningar o 100 erw o "
    "fewn muriau cerrig."),
   "https://heneb.org.uk/hcla/merthyr-mawr-kenfig-and-margam-burrows/kenfig-burrows/")
_c("r0412b-heneb-mawdlam", ("Heneb", "Heneb"), "Merthyr Mawr, Kenfig and Margam Burrows: Kenfig and Mawdlam", _HENEB,
   ("The new settlement along the highway between Mawdlam church and Ewenny from the later 15th century replaced the "
    "be-sanded town; St Mary Magdalene, Mawdlam, reputedly founded in the 13th century as a chapelry to St James’ church, "
    "Kenfig; the Prince of Wales Inn (Ty-newydd), site of the medieval or early post-medieval Guildhall, began as a "
    "meeting chamber raised on pillars and may contain early 17th-century fabric paid for by the 1605 bequest of Evan "
    "Griffith for ‘building of a courthouse in Kenfig’; rebuilt 1808; there the burgesses met under an elected "
    "portreeve and 12 aldermen, and it held Courts Leet, Courts of Pleas, Inquests, Hall Days and Gwyliau Mabsant, and "
    "from the 1670s a schoolroom; Pool Farm, a substantial 17th-century farmhouse; Heol-las, Heol-y-sheet and Water "
    "Street are Roman roads subsidiary to the coastal highway of Julius Frontinus; medieval strip fields, or quillets, "
    "survive.",
    "Daeth yr anheddiad newydd ar hyd y briffordd rhwng eglwys Mawdlam ac Ewenni o ddiwedd y bymthegfed ganrif yn lle’r "
    "dref dan y tywod; dywedir i eglwys y Santes Fair Fadlen, Mawdlam, gael ei sefydlu yn y drydedd ganrif ar ddeg yn "
    "gapelwriaeth i eglwys Sant Iago, Cynffig; dechreuodd tafarn y Prince of Wales (Tŷ-newydd), safle’r Neuadd y Dref "
    "ganoloesol neu ôl-ganoloesol gynnar, yn siambr gyfarfod ar bileri ac efallai fod ynddi wead o ddechrau’r ail ganrif "
    "ar bymtheg a dalwyd amdano gan gymynrodd Evan Griffith yn 1605 ar gyfer ‘codi llys yng Nghynffig’; ailgodwyd 1808; "
    "yno y cyfarfu’r bwrdeisiaid dan bortrif etholedig a 12 henadur, a chynhelid yno Lysoedd Lît, Llysoedd Pledion, "
    "Cwestau, Dyddiau Neuadd a Gwyliau Mabsant, ac ysgoldy o’r 1670au; Pool Farm, ffermdy sylweddol o’r ail ganrif ar "
    "bymtheg; mae Heol-las, Heol-y-sheet a Water Street yn ffyrdd Rhufeinig sy’n gangen o briffordd arfordirol Julius "
    "Frontinus; mae lleiniau canoloesol, neu ‘quillets’, wedi goroesi."),
   "https://heneb.org.uk/hcla/merthyr-mawr-kenfig-and-margam-burrows/kenfig-and-mawdlam/")
_c("r0412b-heneb-llanmihangel", ("Heneb", "Heneb"), "Merthyr Mawr, Kenfig and Margam Burrows: River Kenfig and Llanmihangel", _HENEB,
   ("The lower Kenfig valley was in the Middle Ages the nucleus of Llanmihangel, St Michael’s Grange of the Cistercian "
    "abbey of Margam, with arable and meadow, a watermill and a fulling mill in 13th and 14th-century documents; "
    "fragments of a 10th or 11th-century cross mark the possible grange chapel; Llanmihangel Corn Mill, early 19th "
    "century, probably stands on the site of an abbey mill mentioned in 1291.",
    "Yn yr Oesoedd Canol roedd rhan isaf cwm Cynffig yn graidd i Lanfihangel, Maenor Sant Mihangel abaty Sistersaidd "
    "Margam, gyda thir âr a dôl, melin ddŵr a phandy yn nogfennau’r drydedd a’r bedwaredd ganrif ar ddeg; mae darnau o "
    "groes o’r ddegfed neu’r unfed ganrif ar ddeg yn nodi safle posibl capel y faenor; saif Melin Ŷd Llanfihangel, o "
    "ddechrau’r bedwaredd ganrif ar bymtheg, fwy na thebyg ar safle melin yr abaty a enwir yn 1291."),
   "https://heneb.org.uk/hcla/merthyr-mawr-kenfig-and-margam-burrows/river-kenfig-and-llanmihangel/")
_c("r0412b-cadw-mawdlam", ("Cadw", "Cadw"), "Church of St Mary Magdalen, Pyle with Kenfig, Maudlam (listed building 11248, Grade II*)", _CADW,
   ("On a high prominence above the former site of Kenfig; of 13th-century origin, reputedly built between 1245 and "
    "1265; a chapelry to the first St James’ church, Kenfig, now under the sand, recorded in a charter of 1149–1183 as "
    "built about 1150; restored 1878 by John Prichard; Norman font, a limestone tub with five rows of scallops and a "
    "rope moulding, said to have been brought from the early church of St James when it was overwhelmed; bell of 1644; "
    "thirteen memorial slabs of 1694 to 1820, among them Evan Lyddon, portreeve, d. 1727, and Elisabeth Williams of "
    "Sker, d. 1722.",
    "Ar godiad uchel uwchben hen safle Cynffig; o’r drydedd ganrif ar ddeg, a dywedir iddi gael ei chodi rhwng 1245 a "
    "1265; capelwriaeth i’r eglwys gyntaf Sant Iago, Cynffig, sydd dan y tywod bellach, a gofnodir mewn siarter o "
    "1149–1183 fel un a godwyd tua 1150; adferwyd 1878 gan John Prichard; bedyddfaen Normanaidd, twb calchfaen â phum "
    "rhes o gregyn a mowldin rhaff, y dywedir iddo gael ei gludo o eglwys gynnar Sant Iago pan orchuddiwyd hi; cloch o "
    "1644; tair llechen goffa ar ddeg o 1694 hyd 1820, yn eu plith Evan Lyddon, portrif, m. 1727, ac Elisabeth Williams "
    "o’r Sger, m. 1722."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11248")
_c("r0412b-cadw-pyle", ("Cadw", "Cadw"), "Church of St James, Pyle with Kenfig (listed building 11227, Grade I)", _CADW,
   ("Said to have been built to replace the original Norman church of Kenfig when it was threatened with being "
    "overwhelmed with sand in the later 14th century, the materials said to have been carried from the old church, or "
    "perhaps the castle; the date 1471 on the roof appears to mark a rebuilding, and a document calls it ‘noviter "
    "situate’ (newly sited) in 1483; built of local limestone rubble; a barrel roof rising from wall plates carved with "
    "masks and shields, one dated 1471; a 15th or 16th-century font with chip-carved roundels and carved triple trees.",
    "Dywedir iddi gael ei chodi yn lle eglwys Normanaidd wreiddiol Cynffig pan oedd perygl i’r tywod ei gorchuddio yn "
    "niwedd y bedwaredd ganrif ar ddeg, a’r defnyddiau, meddir, wedi’u cario o’r hen eglwys, neu efallai o’r castell; "
    "ymddengys mai ailadeiladu a nodir gan y dyddiad 1471 ar y to, a geilw dogfen hi’n ‘noviter situate’ (newydd ei "
    "lleoli) yn 1483; wedi’i chodi o rwbel calchfaen lleol; to casgen yn codi o blatiau mur wedi’u cerfio â mygydau a "
    "tharianau, ac un yn dwyn y dyddiad 1471; bedyddfaen o’r bymthegfed neu’r unfed ganrif ar bymtheg â chylchoedd "
    "cerfiedig a choed triphlyg."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11227")
_c("r0412b-leland", ("Leland", "Leland"), "The Itinerary in Wales of John Leland, part VI, p. 29",
   ("ed. Lucy Toulmin Smith (London: George Bell and Sons, 1906), Internet Archive",
    "gol. Lucy Toulmin Smith (Llundain: George Bell and Sons, 1906), Internet Archive"),
   ("Leland, about 1539: from Newton to the Kenfig river six miles, three of high cliffs and the rest low shore and "
    "sandy ground, ‘For the rages of Severn Se castith ther up much sand’; ‘I hard one say that this Kenfik water is "
    "caullid Colebroke’; a manor place called Sker where dwells Richard Loughor, a gentleman; ‘There is a litle village "
    "on the est side of Kenfik, and a castel, booth in ruine and almost shokid and devourid with the sandes that the "
    "Severn Se ther castith up. Kenfik was in the Clares tyme a borow toun’; Margam Abbey and village stand about two "
    "miles to the north-east.",
    "Leland, tua 1539: o Drenewydd yn Notais i afon Cynffig chwe milltir, tair o glogwyni uchel a’r gweddill yn draeth "
    "isel a thir tywodlyd, am fod tymhestloedd Môr Hafren yn taflu llawer o dywod i fyny yno; clywodd rywun yn dweud mai "
    "Colebroke oedd enw dŵr Cynffig; plasty o’r enw y Sger lle trigai Richard Loughor, bonheddwr; ‘mae pentref bach ar "
    "ochr ddwyreiniol Cynffig, a chastell, y ddau’n adfeilion ac wedi’u tagu a’u llyncu bron gan y tywod a deifl Môr "
    "Hafren i fyny yno. Bwrdeistref oedd Cynffig yn amser y Clariaid’; saif Abaty a phentref Margam tua dwy filltir i’r "
    "gogledd-ddwyrain."),
   "https://archive.org/download/itineraryinwales00lelauoft/itineraryinwales00lelauoft_djvu.txt")

_c("r0412b-cadw-princeofwales", ("Cadw", "Cadw"), "Prince of Wales Inn, also known as Ty Newydd, Kenfig (listed building 11219, Grade II)", _CADW,
   ("Began as a meeting chamber raised on pillars and may incorporate fabric built with money bequeathed by Evan "
    "Griffith in 1605, six shillings ‘promised towards building a courthouse in Kenfig’; a first-floor court room, "
    "reached by an outside flight of steps, where Courts Leet met twice a year; a schoolroom from the 1670s and a Sunday "
    "school from 1864; also known as the Guildhall, still used for many purposes and holding a pictorial record of the "
    "borough; probably rebuilt in 1808; the court room has open timber trusses, some 17th-century panelling, wooden "
    "benches and a raised dais at the west end; listed largely as the focus of the former borough of Cynffig/Kenfig.",
    "Dechreuodd yn siambr gyfarfod ar bileri ac efallai ei bod yn cynnwys gwead a godwyd ag arian a adawyd gan Evan "
    "Griffith yn 1605, chwe swllt ‘a addawyd tuag at godi llys yng Nghynffig’; ystafell lys ar y llawr cyntaf, a "
    "gyrhaeddir gan risiau allanol, lle cyfarfu’r Llys Lît ddwywaith y flwyddyn; ysgoldy o’r 1670au ac ysgol Sul o 1864; "
    "fe’i gelwir hefyd yn Neuadd y Dref, ac fe’i defnyddir o hyd at lawer diben gan gadw cofnod mewn lluniau o’r "
    "fwrdeistref; ailgodwyd fwy na thebyg yn 1808; mae gan yr ystafell lys gyplau pren agored, peth panelu o’r ail ganrif "
    "ar bymtheg, meinciau pren a llwyfan uchel yn y pen gorllewinol; rhestrwyd yn bennaf fel canolbwynt hen fwrdeistref "
    "Cynffig."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11219")
_c("r0412b-gray-kenfig", ("Gray, 1909", "Gray, 1909"), "The Buried City of Kenfig",
   ("Thomas Gray (London and New York: D. Appleton and Company, 1909), Internet Archive",
    "Thomas Gray (Llundain ac Efrog Newydd: D. Appleton and Company, 1909), Internet Archive"),
   ("Gray prints the Kenfig Ordinances of the fourth year of Edward III, 1330, ‘newly drawn by the consent of the "
    "portreeve and aldermen … agreeable to the old decayed roule’; butchers were not to cast heads, feet or other "
    "garbage in the High Street, and there was to be no tennis-playing in the High Street; stranger butchers might sell "
    "flesh only on Fridays and Saturdays; pigsties were not to annoy a neighbour; the tapster, a woman keeping a small "
    "ale-house, was not to refuse to sell ale to burgesses; goods were to be bought only in the market; the taverner "
    "was to close at 10 p.m. and the tapster at 9 p.m.; the ostler was not to refuse lodging to strangers; a clause "
    "added in 1572 let the burgesses enclose part of the common of Cefn Cribwr because of losses ‘by reason of the "
    "overthrow blowing and choaking up of sand in drowning of our Town and Church’.",
    "Mae Gray yn argraffu Ordinhadau Cynffig o bedwaredd flwyddyn Edward III, 1330, ‘a luniwyd o’r newydd drwy "
    "gydsyniad y portrif a’r henaduriaid … yn unol â’r hen rôl ddadfeiliedig’; nid oedd cigyddion i daflu pennau, traed "
    "na sbwriel arall i’r Stryd Fawr, ac nid oedd neb i chwarae tennis yn y Stryd Fawr; dim ond ar ddydd Gwener a dydd "
    "Sadwrn y câi cigyddion dieithr werthu cig; nid oedd cytiau moch i flino cymydog; nid oedd y dafarnwraig, gwraig a "
    "gadwai dŷ cwrw bach, i wrthod gwerthu cwrw i fwrdeisiaid; prynid nwyddau yn y farchnad yn unig; roedd y tafarnwr i "
    "gau am 10 yr hwyr a’r dafarnwraig am 9; nid oedd y gwesteiwr i wrthod llety i ddieithriaid; caniataodd cymal a "
    "ychwanegwyd yn 1572 i’r bwrdeisiaid gau rhan o gomin Cefn Cribwr oherwydd colledion drwy i’r tywod chwythu a "
    "thagu a boddi eu Tref a’u Heglwys."),
   "https://archive.org/details/buriedcityofkenf00grayrich")

ADD["town:town-kenfig"] = dict(
    en=[
        "## The Castle Through the Centuries",
        "The pool and the dunes are the end of Kenfig’s story, and its middle belongs to the castle. Heneb, the trust "
        "for Welsh archaeology, finds that it was raised before 1135, at first a tower inside a many-sided enclosure, "
        "guarded by a ditch and a fence of timber. After the attack of 1183 it was most likely rebuilt in stone, and "
        "it was strengthened again in 1232 and in 1295, each time after a rising of the Cymry of the hills, until it "
        "was finally pulled down in 1405, in the years of Owain Glyndŵr.[[cite:r0412b-heneb-burrows]] Archaeologists "
        "dug into its ruins in 1924.[[cite:r0412b-heneb-burrows]]",
        "The borough that grew in its shadow was a borough in law by 1147. Its houses stood west of the castle and the "
        "church of St James, on either side of the old Roman road, Heol Las, which was probably the High Street named in "
        "the town’s ordinances of the thirteenth century, and its streets ran straight, with houses both inside and "
        "outside the town wall. In the first half of the fourteenth century it held between 142 and 144 burgage "
        "plots, the long narrow holdings of the burgesses.[[cite:r0412b-heneb-burrows]] Its people lived through the "
        "rising of Llywelyn Bren, lord of Senghennydd, in the 1310s, when the town was struck once more, but the "
        "enemy that ended it came not from the hills but from the sea.[[cite:r0412b-heneb-burrows]]",
        "## The Ordinances of 1330",
        "The rules of daily life in the busy borough have come down to us too. In 1909 Thomas Gray printed the "
        "Ordinances of Kenfig, dated the twentieth of May in the fourth year of Edward III, 1330, and ‘newly drawn by "
        "the consent of the portreeve and aldermen’ from an older roll that had already worn away. They show a town "
        "that cared for its High Street: no butcher was to throw heads, feet or other waste into it, and no one was "
        "to play tennis there.[[cite:r0412b-gray-kenfig]]",
        "Butchers from outside might sell meat only on Fridays and Saturdays, and food was to be bought in the market. "
        "No one was to build a pigsty to annoy a neighbour. The woman who kept an ale-house could not refuse to sell "
        "ale to a burgess, the tavern closed at ten at night and the ale-house at nine, and the innkeeper could not "
        "turn a stranger away. Long afterwards, in 1572, the burgesses added a sad clause to the old rules: they were "
        "losing money year by year ‘by reason of the overthrow blowing and choaking up of sand in drowning of our "
        "Town and Church’.[[cite:r0412b-gray-kenfig]]",
        "## The Church That Moved",
        "By 1470 the town had been given up to the sand, and its church went with its people. The first church of St "
        "James at Kenfig had been built about 1150, and a charter of between 1149 and 1183 records it.[[cite:r0412b-cadw-mawdlam]] "
        "Between 1471 and 1485 a new church of St James rose at Pyle, further inland, built partly with stone carried "
        "from the old one.[[cite:r0412b-heneb-burrows]]",
        "Cadw tells the same story from the church itself. A date, 1471, is carved on one of the wall plates of its "
        "roof, among a row of masks and shields, and a document of 1483 calls the church ‘noviter situate’, newly "
        "placed. Tradition says its stones were brought from the old church of Kenfig, or perhaps from the castle, "
        "and today it is a Grade I building, its tall barrel roof still sheltering the parish that left the "
        "dunes.[[cite:r0412b-cadw-pyle]]",
        "Something of the old church was saved nearer home. On the high ground above the site of Kenfig stands the "
        "church of St Mary Magdalene at Mawdlam, built between about 1245 and 1265 as a chapel of St James. Its font is "
        "a Norman tub of limestone carved with five rows of scallops and a band like a rope, and it is said to have been "
        "brought up from St James’s church when the sand overwhelmed it. Its bell was cast in 1644, and on its walls are "
        "the names of the later townsfolk, among them Evan Lyddon, portreeve of Kenfig, who died in 1727, and Elisabeth "
        "Williams of Sker, who died in 1722.[[cite:r0412b-cadw-mawdlam]]",
        "## What Leland Saw",
        "About 1539 the king’s antiquary, John Leland, rode along this shore. From Newton to the Kenfig river, he wrote, "
        "was six miles, three of them high cliffs and the rest low shore and sandy ground, ‘For the rages of Severn Se "
        "castith ther up much sand.’ He heard that the Kenfig water was also called the Colebroke, and he passed Sker, "
        "where the gentleman Richard Loughor lived.[[cite:r0412b-leland]]",
        "Then he came to the town itself: ‘There is a litle village on the est side of Kenfik, and a castel, booth in "
        "ruine and almost shokid and devourid with the sandes that the Severn Se ther castith up. Kenfik was in the "
        "Clares tyme a borow toun.’ The Clares had been lords of Glamorgan two centuries before, and already the "
        "borough of their day was a memory, with Margam Abbey two miles off to the north-east.[[cite:r0412b-leland]]",
        "## The Guildhall and the Fields",
        "Yet Leland’s ‘litle village’ kept its borough alive. The new settlement grew along the highway between "
        "Mawdlam church and Ewenny, and its meeting place became the house now called the Prince of Wales Inn, or "
        "Tŷ-newydd. It began as a meeting chamber raised on pillars, and it may still hold work paid for by Evan "
        "Griffith, who in 1605 left money for the ‘building of a courthouse in Kenfig’. It was rebuilt in "
        "1808.[[cite:r0412b-heneb-mawdlam]]",
        "Cadw adds the small sum that Evan Griffith gave, six shillings ‘promised towards building a courthouse in "
        "Kenfig’. The court room is upstairs still, reached by a flight of stone steps outside, under open roof timbers, "
        "with some panelling of the seventeenth century, wooden benches and a raised dais at its west end. There the "
        "Courts Leet met twice a year, and from 1864 a Sunday school was held there too. It is still known as the "
        "Guildhall, and pictures of the borough’s long history hang on its walls.[[cite:r0412b-cadw-princeofwales]]",
        "There the burgesses gathered under their elected portreeve and twelve aldermen. The hall held the courts of the "
        "borough, its inquests and its Hall Days, and the Gwyliau Mabsant, the parish feasts of the saint, and from the "
        "1670s it was a schoolroom too.[[cite:r0412b-heneb-mawdlam]] Around it the farms of the seventeenth century "
        "still stand, Pool Farm among them, and on air photographs the long medieval strips of the old fields, the "
        "quillets, can still be seen. The lanes of Heol-las, Heol-y-sheet and Water Street, which began as branches of "
        "the Roman road along the coast, still shape the way the houses lie.[[cite:r0412b-heneb-mawdlam]]",
        "## Pool, Grange and Warren",
        "Kenfig Pool, which the sand never turned salt, is the largest natural stretch of fresh water in Glamorgan. In "
        "the Middle Ages it was a fishery of the monks of Margam, and a map of the sixteenth century shows it joined to "
        "the sea by a channel, a ‘gutter’.[[cite:r0412b-heneb-burrows]] Up the valley the monks farmed the grange of "
        "Llanmihangel, Saint Michael’s, with ploughland and meadow, a watermill and a fulling mill for cloth, and a mill "
        "of theirs is named there in 1291. Pieces of a cross of the tenth or eleventh century mark where the grange "
        "chapel may have stood.[[cite:r0412b-heneb-llanmihangel]]",
        "In later centuries the dunes were put to use as a rabbit warren. When the Talbots of Margam bought the land in "
        "1782, the sale papers described a warren of 100 acres inside walls of stone. Far older people had known these "
        "sands too, for a polished stone axe of the New Stone Age, made from the rock of Graig Lwyd above Penmaenmawr "
        "in the far north, has been found here.[[cite:r0412b-heneb-burrows]]",
        "Today most of the burrows are the Kenfig National Nature Reserve. Under the turf and the marram grass the "
        "streets, the church and the castle of a medieval borough still lie, and I find no other place in Wales where "
        "the land itself has kept a town so whole, waiting beneath the dunes.[[cite:r0412b-heneb-burrows]]",
    ],
    cy=[
        "## Y Castell ar Hyd y Canrifoedd",
        "Y pwll a’r twyni yw diwedd stori Cynffig, ac i’r castell y perthyn ei chanol. Mae Heneb, yr ymddiriedolaeth "
        "archaeoleg Gymreig, o’r farn iddo gael ei godi cyn 1135, yn gyntaf yn dŵr o fewn clos amlochrog, wedi’i warchod "
        "gan ffos a ffens o bren. Wedi ymosodiad 1183 fe’i hailgodwyd mewn carreg fwy na thebyg, a’i gryfhau eto yn 1232 "
        "ac yn 1295, bob tro wedi gwrthryfel gan Gymry’r bryniau, nes ei dynnu i lawr o’r diwedd yn 1405, ym mlynyddoedd "
        "Owain Glyndŵr.[[cite:r0412b-heneb-burrows]] Cloddiodd archaeolegwyr i’w adfeilion yn 1924."
        "[[cite:r0412b-heneb-burrows]]",
        "Roedd y fwrdeistref a dyfodd yn ei gysgod yn fwrdeistref yn ôl y gyfraith erbyn 1147. Safai ei thai i’r gorllewin "
        "o’r castell ac eglwys Sant Iago, o boptu’r hen ffordd Rufeinig, Heol Las, a oedd fwy na thebyg yn Stryd Fawr a "
        "enwir yn ordinhadau’r dref yn y drydedd ganrif ar ddeg, a rhedai ei strydoedd yn syth, gyda thai o fewn ac o’r "
        "tu allan i fur y dref. Yn hanner cyntaf y bedwaredd ganrif ar ddeg roedd ynddi rhwng 142 a 144 o leiniau "
        "bwrdais, daliadau hir a chul y bwrdeisiaid.[[cite:r0412b-heneb-burrows]] Bu ei phobl fyw drwy wrthryfel Llywelyn "
        "Bren, arglwydd Senghennydd, yn y 1310au, pan drawyd y dref unwaith eto, ond o’r môr, nid o’r bryniau, y daeth "
        "y gelyn a’i dibennodd.[[cite:r0412b-heneb-burrows]]",
        "## Ordinhadau 1330",
        "Mae rheolau bywyd beunyddiol y fwrdeistref brysur wedi dod i lawr atom hefyd. Yn 1909 argraffodd Thomas Gray "
        "Ordinhadau Cynffig, a ddyddiwyd yr ugeinfed o Fai ym mhedwaredd flwyddyn Edward III, 1330, ac a luniwyd o’r "
        "newydd ‘drwy gydsyniad y portrif a’r henaduriaid’ o rôl hŷn a oedd eisoes wedi treulio. Maent yn dangos tref "
        "a ofalai am ei Stryd Fawr: nid oedd yr un cigydd i daflu pennau, traed na sbwriel arall iddi, ac nid oedd neb "
        "i chwarae tennis yno.[[cite:r0412b-gray-kenfig]]",
        "Dim ond ar ddydd Gwener a dydd Sadwrn y câi cigyddion o’r tu allan werthu cig, a phrynid bwyd yn y farchnad. "
        "Nid oedd neb i godi cwt mochyn i flino cymydog. Ni allai’r wraig a gadwai dŷ cwrw wrthod gwerthu cwrw i "
        "fwrdais, caeai’r dafarn am ddeg y nos a’r tŷ cwrw am naw, ac ni allai’r gwesteiwr droi dieithryn i ffwrdd. Yn "
        "hir wedyn, yn 1572, ychwanegodd y bwrdeisiaid gymal trist at yr hen reolau: roeddent yn colli arian o "
        "flwyddyn i flwyddyn oherwydd i’r tywod chwythu a thagu, gan foddi eu Tref a’u Heglwys."
        "[[cite:r0412b-gray-kenfig]]",
        "## Yr Eglwys a Symudodd",
        "Erbyn 1470 roedd y dref wedi’i gadael i’r tywod, ac aeth ei heglwys gyda’i phobl. Codwyd eglwys gyntaf Sant "
        "Iago yng Nghynffig tua 1150, ac mae siarter o rhwng 1149 a 1183 yn ei chofnodi.[[cite:r0412b-cadw-mawdlam]] "
        "Rhwng 1471 a 1485 cododd eglwys newydd Sant Iago yn y Pîl, ymhellach i mewn i’r tir, wedi’i hadeiladu’n "
        "rhannol â cherrig a gariwyd o’r hen un.[[cite:r0412b-heneb-burrows]]",
        "Mae Cadw yn adrodd yr un stori o’r eglwys ei hun. Mae dyddiad, 1471, wedi’i gerfio ar un o blatiau mur ei tho, "
        "ymhlith rhes o fygydau a tharianau, ac mae dogfen o 1483 yn galw’r eglwys yn ‘noviter situate’, newydd ei "
        "lleoli. Dywed traddodiad i’w cherrig gael eu cludo o hen eglwys Cynffig, neu efallai o’r castell, a heddiw mae’n "
        "adeilad Gradd I, a’i tho casgen uchel yn dal i gysgodi’r plwyf a adawodd y twyni.[[cite:r0412b-cadw-pyle]]",
        "Achubwyd rhywbeth o’r hen eglwys yn nes adref. Ar y tir uchel uwchben safle Cynffig saif eglwys y Santes Fair "
        "Fadlen ym Mawdlam, a godwyd rhwng tua 1245 a 1265 yn gapel i Sant Iago. Twb Normanaidd o galchfaen yw ei "
        "bedyddfaen, wedi’i gerfio â phum rhes o gregyn a band fel rhaff, a dywedir iddo gael ei gludo i fyny o eglwys "
        "Sant Iago pan orchuddiodd y tywod hi. Bwriwyd ei chloch yn 1644, ac ar ei muriau mae enwau trigolion "
        "diweddarach y dref, yn eu plith Evan Lyddon, portrif Cynffig, a fu farw yn 1727, ac Elisabeth Williams o’r "
        "Sger, a fu farw yn 1722.[[cite:r0412b-cadw-mawdlam]]",
        "## Yr Hyn a Welodd Leland",
        "Tua 1539 marchogodd hynafiaethydd y brenin, John Leland, ar hyd y glannau hyn. O Drenewydd yn Notais i afon "
        "Cynffig, ysgrifennodd, roedd chwe milltir, tair ohonynt yn glogwyni uchel a’r gweddill yn draeth isel a thir "
        "tywodlyd, am fod tymhestloedd Môr Hafren yn taflu llawer o dywod i fyny yno. Clywodd fod dŵr Cynffig hefyd yn "
        "cael ei alw’n Colebroke, ac aeth heibio i’r Sger, lle trigai’r bonheddwr Richard Loughor.[[cite:r0412b-leland]]",
        "Yna daeth at y dref ei hun: ‘mae pentref bach ar ochr ddwyreiniol Cynffig, a chastell, y ddau’n adfeilion ac "
        "wedi’u tagu a’u llyncu bron gan y tywod a deifl Môr Hafren i fyny yno. Bwrdeistref oedd Cynffig yn amser y "
        "Clariaid.’ Bu’r Clariaid yn arglwyddi Morgannwg ddwy ganrif ynghynt, ac eisoes roedd bwrdeistref eu dydd yn "
        "atgof, ac Abaty Margam ddwy filltir i ffwrdd i’r gogledd-ddwyrain.[[cite:r0412b-leland]]",
        "## Neuadd y Dref a’r Caeau",
        "Ac eto cadwodd ‘pentref bach’ Leland ei fwrdeistref yn fyw. Tyfodd yr anheddiad newydd ar hyd y briffordd rhwng "
        "eglwys Mawdlam ac Ewenni, a daeth ei fan cyfarfod yn dŷ a elwir heddiw’n dafarn y Prince of Wales, neu "
        "Dŷ-newydd. Dechreuodd yn siambr gyfarfod ar bileri, ac efallai ei bod yn dal gwaith a dalwyd amdano gan Evan "
        "Griffith, a adawodd arian yn 1605 ar gyfer ‘codi llys yng Nghynffig’. Fe’i hailgodwyd yn 1808."
        "[[cite:r0412b-heneb-mawdlam]]",
        "Mae Cadw yn ychwanegu’r swm bach a roddodd Evan Griffith, chwe swllt ‘a addawyd tuag at godi llys yng "
        "Nghynffig’. Mae’r ystafell lys i fyny’r grisiau o hyd, a gyrhaeddir gan risiau cerrig y tu allan, dan goed to "
        "agored, gyda pheth panelu o’r ail ganrif ar bymtheg, meinciau pren a llwyfan uchel yn ei phen gorllewinol. Yno "
        "y cyfarfu’r Llys Lît ddwywaith y flwyddyn, ac o 1864 cynhelid ysgol Sul yno hefyd. Fe’i gelwir o hyd yn Neuadd "
        "y Dref, ac mae lluniau o hanes hir y fwrdeistref yn hongian ar ei muriau.[[cite:r0412b-cadw-princeofwales]]",
        "Yno yr ymgasglai’r bwrdeisiaid dan eu portrif etholedig a deuddeg henadur. Cynhaliai’r neuadd lysoedd y "
        "fwrdeistref, ei chwestau a’i Dyddiau Neuadd, a’r Gwyliau Mabsant, gwleddoedd plwyf y sant, ac o’r 1670au roedd "
        "yn ysgoldy hefyd.[[cite:r0412b-heneb-mawdlam]] O’i chwmpas mae ffermydd yr ail ganrif ar bymtheg yn dal i sefyll, "
        "Pool Farm yn eu plith, ac ar luniau o’r awyr gellir gweld o hyd leiniau hir canoloesol yr hen gaeau, y "
        "‘quillets’. Mae lonydd Heol-las, Heol-y-sheet a Water Street, a ddechreuodd yn ganghennau o’r ffordd Rufeinig ar "
        "hyd yr arfordir, yn dal i lunio’r ffordd y gorwedd y tai.[[cite:r0412b-heneb-mawdlam]]",
        "## Pwll, Maenor a Chwningar",
        "Pwll Cynffig, na throdd y tywod mohono’n hallt erioed, yw’r darn naturiol mwyaf o ddŵr croyw ym Morgannwg. Yn "
        "yr Oesoedd Canol roedd yn bysgodfa i fynachod Margam, ac mae map o’r unfed ganrif ar bymtheg yn ei ddangos yn "
        "gysylltiedig â’r môr gan sianel, ‘gwter’.[[cite:r0412b-heneb-burrows]] I fyny’r cwm ffermiai’r mynachod faenor "
        "Llanfihangel, Sant Mihangel, gyda thir âr a dôl, melin ddŵr a phandy i drin brethyn, ac enwir melin o’u heiddo "
        "yno yn 1291. Mae darnau o groes o’r ddegfed neu’r unfed ganrif ar ddeg yn nodi lle y gallai capel y faenor fod "
        "wedi sefyll.[[cite:r0412b-heneb-llanmihangel]]",
        "Yn y canrifoedd diweddarach defnyddiwyd y twyni’n gwningar. Pan brynodd Talbotiaid Margam y tir yn 1782, "
        "disgrifiai’r papurau gwerthu gwningar o 100 erw o fewn muriau cerrig. Roedd pobl llawer hŷn wedi adnabod y "
        "tywod hwn hefyd, oherwydd cafwyd yma fwyell garreg wedi’i chaboli o Oes Newydd y Cerrig, wedi’i gwneud o graig "
        "y Graig Lwyd uwchben Penmaenmawr yn y gogledd pell.[[cite:r0412b-heneb-burrows]]",
        "Heddiw mae’r rhan fwyaf o’r twyni’n Warchodfa Natur Genedlaethol Cynffig. Dan y dywarchen a’r moresg mae "
        "strydoedd, eglwys a chastell bwrdeistref ganoloesol yn dal i orwedd, ac ni wn am unman arall yng Nghymru lle "
        "mae’r tir ei hun wedi cadw tref mor gyfan, yn aros dan y twyni.[[cite:r0412b-heneb-burrows]]",
    ],
)
