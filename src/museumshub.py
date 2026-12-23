"""The Museums of Wales, Amgueddfeydd Cymru: the section page (Ifan, 29 November 2026: "Yes do the main ones Monday then
the rest depends on usage"). Hub rule: the cards at the top, a flowing story below. The page is museums.html
(/en/museums, /cy/museums), in the Menu under Places and Maps and in the footer. New museum pages go in src/museums.py
and then into GROUPS here. Every claim in the story carries a [[cite:...]] key that already exists on the site.
"""
g = {}


def setup(glob):
    g.update(glob)


# (heading EN, heading CY, [page, ...]); a "place-<id>" page takes its name, age and line from the place data
GROUPS = [
    ("The National Museums", "Yr Amgueddfeydd Cenedlaethol",
     ["place-national-museum-cardiff.html", "place-stfagans.html", "place-bigpit.html", "place-slate-museum.html",
      "place-waterfront-museum.html", "place-wool-museum.html", "place-roman-legion-museum.html"]),
    # (review list 9, no. 206) the seven Amgueddfa Cymru museums only above; Caerleon's Roman sites and the National
    # Library are kept in their own group so no card is lost
    ("Related Collections and Sites", "Casgliadau a Safleoedd Cysylltiedig",
     ["place-caerleon.html", "place-library.html"]),
    ("More Museums of Wales", "Rhagor o Amgueddfeydd Cymru",
     ["place-swansea-museum.html", "place-tenby-museum.html", "place-oriel-ynys-mon.html", "place-margam.html",
      "place-newtown-textile-museum.html", "place-llanystumdwy.html"]),
]

STORY_EN = [
    "## The Nation Keeps Its Treasures",
    "Wales has kept its past with great care. In the museums of Wales you can stand inside a medieval church painted as it was "
    "five hundred years ago, go ninety metres underground with a miner, watch a craftsman split slate as thin as a page, and see "
    "the carved crosses that the kings of Morgannwg raised over their dead. On this page I gather every museum on the site, the "
    "national museums first, and below I tell how they came to be.",
    "## A Museum for Wales",
    "On 19 March 1907 King Edward VII granted royal charters to the National Library of Wales at Aberystwyth and to the National "
    "Museum at Cardiff.[[cite:nmc-open,nmc-art]] King George V and Queen Mary laid the foundation stone of the museum in Cathays "
    "Park on 26 June 1912, and after the long delay of the war its Main Hall opened to the public on 28 October 1922.[[cite:nmc-models,nmc-open]] "
    "Its greatest gift came from Gwendoline and Margaret Davies of Llandinam, who gave or left almost all their French paintings to "
    "the nation.[[cite:nmc-dwb-gdavies]]",
    "## The Life of the People",
    "In the 1920s the museum opened its Welsh Bygones galleries, with a Welsh kitchen and bedroom, and from that seed grew a far bigger "
    "idea.[[cite:nmc-open]] In 1946 the Earl of Plymouth offered St Fagans Castle and its grounds to the nation, and on 1 July 1948 it "
    "opened as the first open-air national museum in Britain.[[cite:lp-stfagans-coflein]] Today more than forty buildings from every "
    "part of Wales have been raised again there.[[cite:g08-coflein-stfagans]]",
    "## The Museums of Work",
    "As the great industries of Wales closed, the men who had worked in them saved what they could. When the Dinorwig quarry closed in "
    "1969 its chief engineer, Hugh Richard Jones, stopped the scrap merchants from burning the great water-wheel, and in 1972 the "
    "workshops opened as a museum, today the National Slate Museum.[[cite:g34-mw-halfcentury]] Big Pit at Blaenafon, a coal mine whose "
    "shaft was sunk about 1860 and which closed in 1980, opened to visitors in 1983, and miners still lead the way underground.[[cite:pl-amg-bigpit]] The "
    "Cambrian Mills at Dre-fach Felindre became the National Wool Museum, and on the old docks of Swansea the National Waterfront "
    "Museum tells the story of industry and the sea.[[cite:cu-waterfront]]",
    "## Seven National Museums",
    "Today Amgueddfa Cymru is a family of seven national museums across Wales: National Museum Cardiff, St Fagans, Big Pit, the "
    "National Slate Museum, the National Waterfront Museum, the National Wool Museum and the National Roman Legion Museum at "
    "Caerleon, and all of them are free to enter.[[cite:mw-seven]] Beside them stand the museums of Cadw, the counties and the towns, "
    "among them the carved stones of Margam, the Lloyd George Museum at Llanystumdwy and the Textile Museum at Newtown.[[cite:pl-cadw-margam]]",
    "I am adding every museum of Wales to the site, one by one, each with its own full page in English and Cymraeg. As each one is "
    "written, it joins the cards at the top of this page.",
]

STORY_CY = [
    "## Y Genedl yn Cadw Ei Thrysorau",
    "Mae Cymru wedi cadw ei gorffennol yn ofalus iawn. Yn amgueddfeydd Cymru gallwch sefyll mewn eglwys ganoloesol wedi’i phaentio fel "
    "yr oedd bum can mlynedd yn ôl, mynd naw deg metr dan y ddaear gyda glöwr, gwylio crefftwr yn hollti llechen mor denau â thudalen, "
    "a gweld y croesau cerfiedig a gododd brenhinoedd Morgannwg dros eu meirw. Ar y dudalen hon rwy’n casglu pob amgueddfa ar y wefan, "
    "yr amgueddfeydd cenedlaethol yn gyntaf, ac isod rwy’n adrodd sut y daethant i fod.",
    "## Amgueddfa i Gymru",
    "Ar 19 Mawrth 1907 rhoddodd y Brenin Edward VII siarteri brenhinol i Lyfrgell Genedlaethol Cymru yn Aberystwyth ac i’r Amgueddfa "
    "Genedlaethol yng Nghaerdydd.[[cite:nmc-open,nmc-art]] Gosododd y Brenin Siôr V a’r Frenhines Mary garreg sylfaen yr amgueddfa ym "
    "Mharc Cathays ar 26 Mehefin 1912, ac wedi oedi hir y rhyfel agorodd ei Phrif Neuadd i’r cyhoedd ar 28 Hydref 1922.[[cite:nmc-models,nmc-open]] "
    "Daeth ei rhodd fwyaf gan Gwendoline a Margaret Davies o Landinam, a roddodd neu a adawodd bron eu holl luniau Ffrengig i’r "
    "genedl.[[cite:nmc-dwb-gdavies]]",
    "## Bywyd y Bobl",
    "Yn y 1920au agorodd yr amgueddfa ei horielau Hen Bethau Cymreig, gyda chegin ac ystafell wely Gymreig, ac o’r hedyn hwnnw tyfodd "
    "syniad llawer mwy.[[cite:nmc-open]] Yn 1946 cynigiodd Iarll Plymouth Gastell Sain Ffagan a’i dir i’r genedl, ac ar 1 Gorffennaf "
    "1948 agorodd yn amgueddfa genedlaethol awyr agored gyntaf Prydain.[[cite:lp-stfagans-coflein]] Heddiw mae mwy na deugain o "
    "adeiladau o bob rhan o Gymru wedi’u hailgodi yno.[[cite:g08-coflein-stfagans]]",
    "## Amgueddfeydd Gwaith",
    "Wrth i ddiwydiannau mawr Cymru gau, achubodd y dynion a fu’n gweithio ynddynt yr hyn a allent. Pan gaeodd chwarel Dinorwig yn 1969 "
    "rhwystrodd ei phrif beiriannydd, Hugh Richard Jones, y masnachwyr sgrap rhag llosgi’r olwyn ddŵr fawr, ac yn 1972 agorodd y "
    "gweithdai yn amgueddfa, Amgueddfa Lechi Cymru heddiw.[[cite:g34-mw-halfcentury]] Agorodd y Pwll Mawr ym Mlaenafon, pwll glo "
    "y suddwyd ei siafft tua 1860 ac a gaeodd yn 1980, i ymwelwyr yn 1983, ac mae glowyr yn dal i dywys y ffordd dan ddaear.[[cite:pl-amg-bigpit]] Daeth "
    "Melin Cambrian yn Dre-fach Felindre yn Amgueddfa Wlân Cymru, ac ar hen ddociau Abertawe mae Amgueddfa Genedlaethol y Glannau "
    "yn adrodd hanes diwydiant a’r môr.[[cite:cu-waterfront]]",
    "## Saith Amgueddfa Genedlaethol",
    "Heddiw mae Amgueddfa Cymru yn deulu o saith amgueddfa genedlaethol ledled Cymru: Amgueddfa Genedlaethol Caerdydd, Sain Ffagan, y "
    "Pwll Mawr, Amgueddfa Lechi Cymru, Amgueddfa Genedlaethol y Glannau, Amgueddfa Wlân Cymru ac Amgueddfa Lleng Rufeinig Cymru yng "
    "Nghaerllion, ac mae pob un am ddim.[[cite:mw-seven]] Wrth eu hochr saif amgueddfeydd Cadw, y siroedd a’r trefi, yn eu plith "
    "meini cerfiedig Margam, Amgueddfa Lloyd George yn Llanystumdwy a’r Amgueddfa Decstilau yn y Drenewydd.[[cite:pl-cadw-margam]]",
    "Rwy’n ychwanegu pob amgueddfa yng Nghymru at y wefan, fesul un, pob un â’i thudalen lawn ei hun yn Saesneg a Chymraeg. Wrth i bob "
    "un gael ei hysgrifennu, mae’n ymuno â’r cardiau ar frig y dudalen hon.",
]


def _card(href):
    bi, PX = g["bi"], g["PX"]
    p = g["PLACE"][href[6:-5]]
    s = g["VS"].STATUS.get(href[6:-5])   # closed for now: the one stored line (src/visit.py STATUS)
    st = f'<p class="visit-status"><b>{bi(*s["status"])}</b></p>' if s else ""
    return (f'<a class="s-card rv" href="{href}" data-era="{p["era"]}"><span class="art">{PX.card_img(href, p["era"]) or ""}</span>'
            f'<div class="txt"><h3>{bi(p["en"], p["cy"])}</h3>{st}<p>{bi(p.get("dEn", ""), p.get("dCy", ""))}</p></div></a>')


def page():
    bi, section = g["bi"], g["section"]
    main = g["hero"]("modern", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places", "Lleoedd")}</a>', "book",
                     "Places and Maps", "Lleoedd a Mapiau", "The Museums of Wales", "Amgueddfeydd Cymru",
                     "Every museum of Wales on the site, from National Museum Cardiff and St Fagans to Big Pit and the National Slate Museum, each with its full story, pictures and sources.",
                     "Pob amgueddfa yng Nghymru ar y wefan, o Amgueddfa Genedlaethol Caerdydd a Sain Ffagan i’r Pwll Mawr ac Amgueddfa Lechi Cymru, pob un â’i stori lawn, ei lluniau a’i ffynonellau.", art="senedd")
    for i, (hen, hcy, hrefs) in enumerate(GROUPS):
        main += section(f'<div class="s-grid">{"".join(_card(h) for h in hrefs)}</div>', hen, hcy, top=(i == 0))
    main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "The Story", "Yr Hanes")
    return g["page"]("museums.html", "The Museums of Wales · History of Wales",
                     "Every Welsh museum on the site: National Museum Cardiff, St Fagans, Big Pit, the National Slate Museum, the Waterfront and Wool museums and more, with their history.",
                     main, era="modern", og_type="website",
                     ld=g["RP"].ld_article("The Museums of Wales", "The national and local museums of Wales and their history"),
                     track="page:museums")
