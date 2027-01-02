"""Sport in Wales (Ifan, 14 December 2026: "pages on top Welsh athletes from all sports", "Men and women").
The hub page sport.html: the sportsmen and sportswomen with pages, as cards grouped by sport at the top (newest first
within each group), the story of Welsh sport below (hub rule: cards at top, story below). Each new person page joins by
adding its person id to the right group in GROUPS. The pages still to write are listed in
/mnt/project-files/sports/list.md (nightly run from 15 December 2026).
"""
g = {}


def setup(build_globals):
    g.update(build_globals)


GROUPS = [  # (heading EN, heading CY, person ids, newest first)
    ("Rugby Union", "Rygbi’r Undeb",
     ["mike-phillips-rugby", "sioned-harries", "martyn-williams-rugby", "clive-rowlands", "david-watkins-rugby", "ken-jones-rugby", "graham-price", "john-dawes", "non-evans", "haydn-tanner", "gethin-jenkins", "jamie-roberts", "adam-jones-rugby", "rob-howley", "jonathan-thomas-rugby", "colin-charvis", "dan-biggar", "jj-williams", "bleddyn-williams", "carwyn-james", "jasmine-joyce", "george-north", "scott-gibbs", "leigh-halfpenny", "arthur-gould", "neil-jenkins", "ieuan-evans", "gareth-thomas-rugby", "mervyn-davies", "gerald-davies", "liza-burgess", "gareth-edwards", "barry-john", "jpr-williams", "phil-bennett", "gwyn-nicholls",
      "cliff-morgan", "ray-gravell", "shane-williams", "alun-wyn-jones", "sam-warburton",
      "jonathan-davies"]),  # (review list 9, no. 207) he won Wales caps in union before league: card in both groups
    ("Rugby League", "Rygbi’r Gynghrair", ["trevor-foster", "david-watkins-rugby", "lewis-jones-rugby", "gus-risman", "jim-sullivan", "jonathan-davies", "billy-boston", "clive-sullivan"]),
    ("Football", "Pêl-droed",
     ["phil-woosnam", "sophie-ingle", "ryan-giggs", "jess-fishlock", "billy-meredith", "john-charles", "ivor-allchurch", "neville-southall", "ian-rush", "mark-hughes",
      "gareth-bale", "lauren-price"]),  # (review list 9, no. 207) she played football for Wales before boxing
    ("Boxing", "Bocsio",
     ["percy-jones", "lauren-price", "jim-driscoll", "freddie-welsh", "jimmy-wilde", "tommy-farr", "howard-winstone", "johnny-owen",
      "colin-jones", "steve-robinson", "robbie-regan", "joe-calzaghe", "enzo-maccarinelli", "nathan-cleverly", "gavin-rees",
      "lee-selby", "joe-cordina", "jay-harris", "liam-williams"]),
    ("Cricket", "Criced", ["maurice-turnbull"]),
    ("Athletics", "Athletau", ["steve-jones-runner", "lynn-davies", "colin-jackson"]),
    ("Cycling", "Beicio", ["arthur-linton", "nicole-cooke", "geraint-thomas"]),
    ("Paralympics and Swimming", "Y Gemau Paralympaidd a Nofio", ["tanni-grey-thompson", "david-roberts-swimmer"]),
    ("Golf, Snooker and Taekwondo", "Golff, Snwcer a Taekwondo",
     ["dai-rees", "ian-woosnam", "ray-reardon", "mark-williams-snooker", "dominic-dale", "jade-jones"]),
]

STORY_EN = [
    "## A Small Nation, a Great Sporting Story",
    "Wales has given the world of sport far more champions than its size would suggest. From the boxing booths of the valleys to the rugby grounds of every town, sport has been one of the great shared stories of the Cymry (the Welsh) for well over a century, and the men and women on this page carried the name of Wales across the world.",
    "In 1905 Hen Wlad Fy Nhadau became the first national anthem sung before a sporting match, at Cardiff Arms Park, and that same December the Welsh rugby team beat the touring New Zealanders there. Ever since, a Welsh crowd singing the anthem has been one of the great sounds of world sport.",
    "## Men and Women in Welsh Sport",
    "The sports here include rugby union and rugby league, football, boxing, athletics, cycling, swimming, golf, snooker, taekwondo and the Paralympics. Liza Burgess led the first Wales women’s rugby team at Pontypool in 1987; Jess Fishlock became the most capped footballer Wales has ever had; Tanni Grey-Thompson and Nicole Cooke won gold for their country on the greatest stages of all.",
    "## A Page for Every Great Name",
    "I am adding the great Welsh sportspeople to the site a few at a time, each with a full page in English and Cymraeg telling their story from the first club to the last great match, with the records and the sources beside them. New pages join the cards above as they go live.",
]

STORY_CY = [
    "## Cenedl Fach, Stori Chwaraeon Fawr",
    "Mae Cymru wedi rhoi llawer mwy o bencampwyr i fyd y campau nag y byddai ei maint yn ei awgrymu. O fythau bocsio’r cymoedd i feysydd rygbi pob tref, bu chwaraeon yn un o straeon mawr cyffredin y Cymry ers ymhell dros ganrif, a chariodd y dynion a’r menywod ar y dudalen hon enw Cymru ar draws y byd.",
    "Yn 1905 daeth Hen Wlad Fy Nhadau yn yr anthem genedlaethol gyntaf i’w chanu cyn gêm chwaraeon, ym Mharc yr Arfau, Caerdydd, ac ym mis Rhagfyr yr un flwyddyn curodd tîm rygbi Cymru dîm Seland Newydd yno. Byth ers hynny, torf Gymreig yn canu’r anthem yw un o seiniau mawr chwaraeon y byd.",
    "## Dynion a Menywod ym Myd Chwaraeon Cymru",
    "Ymhlith y campau yma mae rygbi’r undeb a rygbi’r gynghrair, pêl-droed, bocsio, athletau, beicio, nofio, golff, snwcer, taekwondo a’r Gemau Paralympaidd. Arweiniodd Liza Burgess dîm rygbi cyntaf menywod Cymru ym Mhont-y-pŵl yn 1987; daeth Jess Fishlock y chwaraewr pêl-droed â’r mwyaf o gapiau a gafodd Cymru erioed; enillodd Tanni Grey-Thompson a Nicole Cooke aur i’w gwlad ar y llwyfannau mwyaf oll.",
    "## Tudalen i Bob Enw Mawr",
    "Rwy’n ychwanegu mawrion chwaraeon Cymru at y wefan ychydig ar y tro, pob un â thudalen lawn yn Saesneg a Chymraeg yn adrodd eu stori o’r clwb cyntaf i’r gêm fawr olaf, gyda’r recordiau a’r ffynonellau wrth eu hochr. Mae tudalennau newydd yn ymuno â’r cardiau uchod wrth iddynt fynd yn fyw.",
]


def _cards(ids):
    D, bi, e = g["D"], g["bi"], g["e"]
    person = {p[0]: p for p in D.PEOPLE}
    out = []
    for k in ids:
        p = person.get(k)
        if p:
            out.append(f'<a href="person-{k}.html" data-era="{p[1]}">{g["see_pic"]([f"person-{k}.html"])}<b>{bi(p[3], p[4])}</b>'
                       f'<span class="dt">{e(p[2])}</span><span class="d">{bi(p[5], p[6])}</span></a>')
    return f'<div class="tp-people">{"".join(out)}</div>'


def ids():
    # (review list 9, no. 207) a person in two groups is counted once
    return list(dict.fromkeys(k for _, _, ks in GROUPS for k in ks))


def page():
    bi, section = g["bi"], g["section"]
    groups = "".join(section(_cards(ks), he, hc, top=(i == 0)) for i, (he, hc, ks) in enumerate(GROUPS))
    main = (g["hero"]("today", f'<a href="index.html">{g["SITE"]}</a> / <a href="people.html">{bi("People", "Pobl")}</a>', "people",
                      "People", "Pobl", "Sport in Wales", "Chwaraeon yng Nghymru",
                      "The great Welsh sportsmen and sportswomen, from rugby, football and boxing to athletics, cycling and the Paralympics, each with their own story.",
                      "Mawrion chwaraeon Cymru, yn ddynion ac yn fenywod, o rygbi, pêl-droed a bocsio i athletau, beicio a’r Gemau Paralympaidd, pob un â’i stori ei hun.", art="arches")
            + groups
            + section(g["prose_bi"](STORY_EN, STORY_CY, "story prose"), "The Story of Welsh Sport", "Hanes Chwaraeon Cymru"))
    return g["page"]("sport.html", "Sport in Wales: the great Welsh sportsmen and sportswomen · History of Wales",
                     "The great Welsh sportsmen and sportswomen: rugby, football, boxing, athletics, cycling, swimming, golf, snooker and the Paralympics, each with a full page.",
                     main, era="today", og_type="website", ld=g["RP"].ld_article("Sport in Wales", "The great Welsh sportsmen and sportswomen"),
                     track="page:sport")
