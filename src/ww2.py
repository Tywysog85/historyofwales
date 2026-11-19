# Wales at War, 1939–1945: a guide long read to the whole war (story-wales-at-war, /en/long-reads/wales-at-war,
# /cy/erthyglau/cymru-yn-y-rhyfel) and the long read The Blitz on Wales (story-blitz-on-wales, /en/long-reads/blitz-on-wales,
# /cy/erthyglau/blits-cymru): their pictures, sources and reading lists. Words in src/ww2_en.py and src/ww2_cy.py.
# Ifan's draft of 19 November 2026 (a blueprint and copy written with another AI tool). The draft's hub was a "topic guide"
# with "Read more →" links, an A–Z and a "What historians disagree about" box; on this site it is a long read like the others
# (topic guides are gathered automatically from the rest of the site), linked from the War and defence topic and the modern age.
#
# Checked against the sources, 19 November 2026, and corrected where the record differs (Ifan was told each one):
#  - Kohima: it was the 1st Battalion, Royal Welch Fusiliers (6th Brigade, 2nd Division), not the 2nd (Kohima Museum).
#  - D-Day: the draft left out the 2nd South Wales Borderers, who landed on Gold Beach at Asnelles on 6 June 1944 (war diary;
#    memorial plaque at Asnelles). The 6th South Wales Borderers were Alun Lewis's battalion in Burma (DWB).
#  - Swansea: 230 killed and 397 injured (Swansea Council archives), not "more than 400"; the draft's "1,273 high explosive
#    bombs and 56,000 incendiaries", "122 men, 68 women and 37 children" (which adds up to 227, not 230), "282 houses",
#    "574 premises" and the story of the gun operations room failing on the third night could not be checked and are left
#    out. The site's Swansea Blitz page gives about 800 high explosive and 30,000 incendiaries (WalesOnline); no count is
#    given here. 41 acres of the town centre: Swansea Council (Blitz80).
#  - Cardiff: 165 killed and 427 seriously injured on 2 January 1941 (Llandaff Cathedral). The draft's "more than a hundred
#    aircraft over ten hours", "32 killed in the Hollyman bakery", "about fifty in De Burgh Street", "2,100 bombs" and "355
#    killed in the whole war" came only from Wikipedia-type pages and are left out. Cathays, 29 April 1941: the Palmer family
#    of 19 Wyeverne Road (CWGC), not "ten of one family in their Anderson shelter" (not confirmed).
#  - Pembroke Dock: Coflein confirms 19 August 1940, three Ju 88s, a tank of 12,000 tons, 11 of the 17 tanks destroyed,
#    about 650 firemen, five Cardiff firemen killed, eighteen days. "Seen across the Bristol Channel" is not said.
#  - "More than 15,000 Welsh service personnel died" could not be traced to a source and is left out; "2,920 conscientious
#    objectors in Wales" likewise. "About 48,000 Bevin Boys" is not in the National Archives' account and is left out.
#  - Bevin Boys: announced 2 December 1943, first ballot 14 December 1943 (National Archives); badge announced 2007 (gov.uk).
#    The draft's "official recognition in 1995" is not confirmed.
#  - The Americans: the 28th Infantry Division, HQ the Imperial Hotel, Tenby, regiments at Margam Castle, Llanion Barracks and
#    Highmead, October 1943 to April 1944 (Island Farm; the Tin Shed Experience). The draft's "about 14,000 men" is left out.
#  - Henllan: Coflein spells the painter both Ferlito and Felito; Ferlito is used, as on Coflein's Welsh record.
#  - Dylan Thomas: "Bert, our Swansea has died", in Bert Trick's memory (as on the site's Swansea Blitz page). The draft's
#    lines on Vernon Watkins's "The Spoils of War" and "The Broken Sea" and Lynette Roberts's "orange bees" are not used:
#    they could not be checked. Vernon Watkins served at Bletchley Park (WalesOnline).
#  - The "Blitz spirit" debate, the crime figures and Calder's "Myth of the Blitz" are not used (the long reads tell what
#    happened, as the others on the site do); the "What historians disagree about" box likewise.
#  - Welsh addresses: /cy/erthyglau/ as for every Welsh long read (the draft's /cy/pynciau/second-world-war is not Welsh).
# Pictures: Wikimedia Commons copies the site already has (src/photo_files.json).

from ww2_en import HUB as _HEN, BLITZ as _BEN
from ww2_cy import HUB as _HCY, BLITZ as _BCY
from refs import P as _O, B as _B, W as _W, JOHN_DAVIES, JOHNES

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "brussels": _f("The British Army in North-west Europe 1944-45 BU531.jpg", "Sgt Hewitt, No 5 Army Film and Photographic Unit", _PD,
                   "A Cromwell tank of the 2nd Welsh Guards on the drive into Brussels, 3 September 1944",
                   "Tanc Cromwell o 2il Fataliwn y Gwarchodlu Cymreig ar y daith i Frwsel, 3 Medi 1944", 759, 800),
    "evacuees": _f("Evacuees From London in Pembrokeshire, Wales, 1940 D976.jpg", "Ministry of Information Photo Division", _PD,
                   "Evacuees from London at a fishing contest in Pembrokeshire, 1940",
                   "Faciwîs o Lundain mewn cystadleuaeth bysgota yn Sir Benfro, 1940", 800, 584),
    "swansea": _f("Swansea town centre in 1941 after 3 nights of bombing.jpg", "Ministry of Information (Imperial War Museums)", _PD,
                  "The centre of Swansea in 1941, after the three nights of bombing",
                  "Canol Abertawe yn 1941, wedi’r tair noson o fomio", 774, 1000),
    "tasker": _f("Tasker_Watkins_statue,_Principality_Stadium,_2023_02.jpg", "DaHuzyBru", _SA4,
                 "The statue of Sir Tasker Watkins VC at the Principality Stadium, Cardiff",
                 "Cerflun Syr Tasker Watkins VC wrth Stadiwm Principality, Caerdydd", 750, 1000),
    "gun": _f("Anti-aircraft Gun War Memorial, Swansea.jpg", "Stu's Images", _SA4,
              "The anti-aircraft gun memorial to the dead of the Swansea Blitz",
              "Y gofeb gwn gwrthawyrennol i feirw Blitz Abertawe", 1280, 995),
    "mayhill": _f("Mayhill memorial to victims of Swansea Blitz 1941.jpg", "Almanacer", _SA4,
                  "The memorial at Mayhill to the people killed there in the Blitz",
                  "Y gofeb ar Fryn-mawr i’r bobl a laddwyd yno yn y Blitz", 1280, 757),
    "pembroke": _f("Entrance to Pembroke Dockyard - geograph.org.uk - 7716220.jpg", "Alan Hughes", _SA2,
                   "The gate of the old naval dockyard at Pembroke Dock; the Admiralty oil tanks stood close by on the hill at Llanreath",
                   "Porth yr hen iard longau yn Noc Penfro; safai tanciau olew’r Morlys gerllaw ar y bryn yn Llanreath", 1280, 960),
    "llandaff": _f("Llandaff Cathedral, Llandaff, Cardiff - geograph.org.uk - 4139423.jpg", "Ruth Sharville", _SA2,
                   "Llandaff Cathedral, rebuilt after a parachute mine tore off the roof of its nave on 2 January 1941",
                   "Eglwys Gadeiriol Llandaf, a ailgodwyd wedi i fom parasiwt rwygo to ei chorff ar 2 Ionawr 1941", 1280, 960),
}

HUB_TOP = FIGS["brussels"][0]
BLITZ_TOP = FIGS["swansea"][0]

_LINKS_WAR = [
    ("event-the-evacuees-arrive.html", "The evacuees arrive, 1939", "Y faciwîs yn cyrraedd, 1939"),
    ("story-epynt.html", "Epynt: the clearing of 1940", "Epynt: chwalfa 1940"),
    ("event-the-swansea-blitz.html", "The Swansea Blitz, 1941", "Blitz Abertawe, 1941"),
    ("event-welsh-in-the-courts.html", "Welsh in the courts, 1942", "Y Gymraeg yn y llysoedd, 1942"),
    ("battle-the-liberation-of-brussels.html", "The liberation of Brussels, 1944", "Rhyddhau Brwsel, 1944"),
    ("battle-monte-cassino.html", "Monte Cassino, 1944", "Monte Cassino, 1944"),
    ("battle-the-reichswald.html", "The Reichswald, 1945", "Y Reichswald, 1945"),
    ("topic-war.html", "War and defence: the topic guide", "Rhyfel ac amddiffyn: y canllaw pwnc"),
    ("era-modern.html", "The twentieth century", "Yr ugeinfed ganrif"),
]

STORIES = [
    dict(id="wales-at-war", era="modern", art="sword", mins=10, figs=FIGS,
         people=["tasker-watkins", "alun-lewis", "dylan-thomas", "vernon-watkins", "gwynfor-evans", "aneurin-bevan", "ifan-ab-owen-edwards"],
         places=["epynt"],
         events=["The evacuees arrive", "The Swansea Blitz", "Welsh in the courts", "The clearing of Epynt"],
         links=[("story-blitz-on-wales.html", "The Blitz on Wales: Pembroke Dock, Cardiff and Swansea", "Blits Cymru: Doc Penfro, Caerdydd ac Abertawe")] + _LINKS_WAR,
         en="Wales at War, 1939–1945", cy="Cymru yn y Rhyfel, 1939–1945",
         sumEn="How the Second World War reached every corner of Wales: the evacuees, the bombing of the ports, the Land Army and the Bevin Boys, the Welsh regiments from Normandy to Burma, the poets, and the new Wales that came out of it.",
         sumCy="Sut y cyrhaeddodd yr Ail Ryfel Byd bob cornel o Gymru: y faciwîs, bomio’r porthladdoedd, Byddin y Tir a Bechgyn Bevin, catrodau Cymru o Normandi i Burma, y beirdd, a’r Gymru newydd a ddaeth ohono.",
         pEn=_HEN, pCy=_HCY),
    dict(id="blitz-on-wales", era="modern", art="torch", mins=8, figs=FIGS,
         people=["dylan-thomas"],
         places=[],
         events=["The Swansea Blitz"],
         links=[("story-wales-at-war.html", "Wales at War, 1939–1945", "Cymru yn y Rhyfel, 1939–1945"),
                ("event-the-swansea-blitz.html", "The Swansea Blitz, 1941", "Blitz Abertawe, 1941"),
                ("town-swansea.html", "Swansea", "Abertawe"), ("town-cardiff.html", "Cardiff", "Caerdydd"),
                ("town-pembroke-dock.html", "Pembroke Dock", "Doc Penfro"),
                ("person-dylan-thomas.html", "Dylan Thomas", "Dylan Thomas"),
                ("topic-war.html", "War and defence: the topic guide", "Rhyfel ac amddiffyn: y canllaw pwnc")],
         en="The Blitz on Wales: Pembroke Dock, Cardiff and Swansea", cy="Blits Cymru: Doc Penfro, Caerdydd ac Abertawe",
         sumEn="The nights the ports of Wales burned: the Llanreath oil fire at Pembroke Dock, Cardiff’s worst night and the Three Nights’ Blitz on Swansea, and the people who stood their ground.",
         sumCy="Y nosweithiau y llosgodd porthladdoedd Cymru: tân olew Llanreath yn Noc Penfro, noson waethaf Caerdydd a Blitz y Tair Noson ar Abertawe, a’r bobl a safodd eu tir.",
         pEn=_BEN, pCy=_BCY),
]

# ---------------------------------------------------------------- reading lists (refs.py REFS)
ALBAN = (_B, "J. R. Alban", "The Three Nights’ Blitz: Select Contemporary Reports Relating to Swansea’s Air Raids of February 1941",
         "City of Swansea, 1994",
         "Swansea’s three nights in the words of those who lived through them.",
         "Tair noson Abertawe yng ngeiriau’r rhai a fu byw drwyddynt.")
GARDINER = (_B, "Juliet Gardiner", "The Blitz: The British Under Attack", "HarperPress, London, 2010",
            "The bombing of Britain night by night, with the Welsh ports in their place.",
            "Bomio Prydain noson wrth noson, a phorthladdoedd Cymru yn eu lle.")
_MWH = (_W, "Amgueddfa Cymru – Museum Wales", "Homefront: Wales in World War 2", "museum.wales",
        "The evacuees, the Land Army, the munitions factories and the women of Wales at war.",
        "Y faciwîs, Byddin y Tir, y ffatrïoedd arfau a menywod Cymru yn y rhyfel.",
        "https://museum.wales/learn/activity/661/Homefront-Wales-in-World-War-2/")
_CWGC = (_W, "Commonwealth War Graves Commission", "Find War Dead", "cwgc.org",
         "Every serviceman and woman, and every civilian killed by the bombing, with where they lie.",
         "Pob milwr a phob sifiliad a laddwyd gan y bomio, a lle y gorweddant.",
         "https://www.cwgc.org/find-records/find-war-dead/")
REFS = {
    "wales-at-war": dict(dwb=["alun-lewis", "tasker-watkins", "gwynfor-evans", "dylan-thomas", "vernon-watkins"], items=[
        (_O, "The London Gazette", "Supplement 36774: the Victoria Cross for Lieutenant Tasker Watkins", "2 November 1944",
         "The citation for Tasker Watkins’s Victoria Cross, won at Barfour in Normandy on 16 August 1944.",
         "Y dyfyniad am Groes Fictoria Tasker Watkins, a enillwyd yn Barfour yn Normandi ar 16 Awst 1944.",
         "https://www.thegazette.co.uk/London/issue/36774/supplement/5015"),
        (_O, "Alun Lewis", "Raiders’ Dawn and other poems", "George Allen and Unwin, London, 1942",
         "The first book of the poet from Cwmaman, written in the army before he sailed for India.",
         "Llyfr cyntaf y bardd o Gwmaman, a ysgrifennwyd yn y fyddin cyn iddo hwylio i India."),
        JOHN_DAVIES, JOHNES, ALBAN,
        _MWH,
        (_W, "Hwb, Welsh Government", "Evacuees in Wales: the Second World War", "hwb.gov.wales",
         "The two hundred thousand evacuees who came to Wales, and the children who learned Welsh.",
         "Y ddau gan mil o faciwîs a ddaeth i Gymru, a’r plant a ddysgodd Gymraeg.",
         "https://hwb.gov.wales/api/storage/906b08ee-4007-441a-9c6c-eb9f4812b9d4/3Evacuees%20in%20Wales.pdf"),
        (_W, "Coflein", "Henllan Bridge prisoner of war camp chapel", "Royal Commission on the Ancient and Historical Monuments of Wales",
         "The Italian prisoners’ chapel at Henllan and its painted Last Supper.",
         "Capel y carcharorion Eidalaidd yn Henllan a’i Swper Olaf wedi’i baentio.",
         "https://coflein.gov.uk/en/site/419278/"),
        _CWGC,
        (_W, "Imperial War Museums", "War Memorials Register", "iwm.org.uk",
         "The war memorials of every town and village in Wales, and the names on them.",
         "Cofebion rhyfel pob tref a phentref yng Nghymru, a’r enwau arnynt.",
         "https://www.iwm.org.uk/memorials"),
    ]),
    "blitz-on-wales": dict(dwb=["dylan-thomas"], items=[
        ALBAN, GARDINER, JOHNES, JOHN_DAVIES,
        (_W, "Coflein", "Llanreath Oil Fuel Depot, Pembroke Dock (NPRN 33600)", "Royal Commission on the Ancient and Historical Monuments of Wales",
         "The bombing of the oil tanks on 19 August 1940 and the fire of eighteen days.",
         "Bomio’r tanciau olew ar 19 Awst 1940 a’r tân a barodd ddeunaw diwrnod.",
         "https://coflein.gov.uk/en/site/33600/details/llanreath-oil-fuel-depot-pembroke-dock"),
        (_W, "Llandaff Cathedral", "Cardiff Blitz 1941", "llandaffcathedral.org.uk",
         "The night of 2 January 1941, the parachute mine and the rebuilding of the cathedral.",
         "Noson 2 Ionawr 1941, y bom parasiwt ac ailgodi’r eglwys gadeiriol.",
         "https://www.llandaffcathedral.org.uk/discover-the-cathedral/history-of-the-cathedral/cardiff-blitz-1941/"),
        (_W, "West Glamorgan Archive Service", "The Three Nights’ Blitz", "Swansea Council",
         "The raids of 19, 20 and 21 February 1941 and the archive’s films, maps and reports.",
         "Cyrchoedd 19, 20 a 21 Chwefror 1941 a ffilmiau, mapiau ac adroddiadau’r archif.",
         "https://archive.swansea.gov.uk/article/57405/The-Three-Nights-Blitz"),
        (_W, "People’s Collection Wales", "Swansea’s Three Day Blitz", "peoplescollection.wales",
         "Photographs and memories of the bombing of Swansea.",
         "Ffotograffau ac atgofion am fomio Abertawe.",
         "https://www.peoplescollection.wales/content/swanseas-three-day-blitz"),
        _CWGC,
    ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("ww-mw-homefront", "Amgueddfa Cymru", "Amgueddfa Cymru", "Homefront: Wales in World War 2",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The Government set up the Women’s Land Army in June 1939; its members ploughed the fields, dug potatoes, harvested crops and looked after animals. The largest munitions factories in Wales, at Hirwaun, Glascoed and Bridgend, employed over 60,000 people between them, most of them women. From 1941 unmarried women and childless widows between 20 and 30 could be called up for war work. Evacuees came to rural communities such as the Ceiriog valley and Nantyglo, and Oakdale saw evacuees, American troops and ‘Bevin boys’, brought in to replace miners who had joined the forces.",
         "Sefydlodd y Llywodraeth Fyddin Tir y Menywod ym Mehefin 1939; byddai ei haelodau’n aredig y caeau, codi tatws, cynaeafu a gofalu am anifeiliaid. Roedd ffatrïoedd arfau mwyaf Cymru, yn Hirwaun, Glasgoed a Phen-y-bont ar Ogwr, yn cyflogi dros 60,000 o bobl rhyngddynt, y rhan fwyaf yn fenywod. O 1941 gellid galw menywod dibriod a gweddwon heb blant rhwng 20 a 30 oed i waith rhyfel. Daeth faciwîs i gymunedau gwledig fel Dyffryn Ceiriog a Nant-y-glo, a gwelodd Oakdale faciwîs, milwyr Americanaidd a ‘Bechgyn Bevin’, a ddaeth yn lle’r glowyr a ymunodd â’r lluoedd.",
         url="https://museum.wales/media/60025/Homefront-Wales-in-World-War-Two-1-compressed_compressed_compressed.pdf"),
    _src("ww-pcw-criccieth", "Casgliad y Werin", "Casgliad y Werin", "Criccieth – Evacuees",
         "People’s Collection Wales", "Casgliad y Werin Cymru",
         "A memory of the evacuees at Criccieth: a hundred or more children coming off the train on the first day of the war.",
         "Atgof am y faciwîs yng Nghricieth: cant a mwy o blant yn dod oddi ar y trên ar ddiwrnod cyntaf y rhyfel.",
         url="https://www.peoplescollection.wales/items/1780901"),
    _src("ww-iwm-rationing", "Imperial War Museums", "Amgueddfeydd Rhyfel Ymerodrol", "Rationing in World War 2: what you need to know",
         "Imperial War Museums", "Amgueddfeydd Rhyfel Ymerodrol",
         "Food was rationed in Britain from 8 January 1940; ration books had been issued in November 1939. Bacon, butter and sugar were the first foods on the ration.",
         "Dogni bwyd ym Mhrydain o 8 Ionawr 1940; rhoddwyd y llyfrau dogni ym mis Tachwedd 1939. Cig moch, menyn a siwgr oedd y bwydydd cyntaf ar y dogn.",
         url="https://www.iwm.org.uk/history/second-world-war/home-front/rationing"),
    _src("ww-tna-rationing", "National Archives", "Yr Archifau Cenedlaethol", "The Cabinet Papers: employment and rationing",
         "The National Archives", "Yr Archifau Cenedlaethol",
         "Rationing began in January 1940 with bacon, butter and sugar; meat was added in March, and tea, margarine and cooking fats in July.",
         "Dechreuodd dogni ym mis Ionawr 1940 â chig moch, menyn a siwgr; ychwanegwyd cig ym mis Mawrth, a the, margarîn a braster coginio ym mis Gorffennaf.",
         url="https://www.nationalarchives.gov.uk/cabinetpapers/themes/employment-rationing.htm"),
    _src("ww-coflein-llanreath", "Coflein", "Coflein", "Llanreath Oil Fuel Depot, Pembroke Dock (NPRN 33600)",
         "Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru",
         "On the afternoon of Monday 19 August 1940 three German Junkers Ju 88 bombers made a surprise attack and scored a direct hit on an oil tank holding 12,000 tons of oil; the fire destroyed 11 of the 17 tanks and burned for eighteen days, its smoke seen from far away; about 650 firefighters were drafted in from across the country, many were injured, and five Cardiff firemen lost their lives when a burning tank burst.",
         "Ar brynhawn dydd Llun 19 Awst 1940 ymosododd tair awyren fomio Junkers Ju 88 yn ddirybudd a tharo tanc olew a ddaliai 12,000 tunnell o olew; dinistriodd y tân 11 o’r 17 tanc a llosgi am ddeunaw diwrnod, a gwelwyd ei fwg o bell; galwyd tua 650 o ddiffoddwyr tân o bob rhan o’r wlad, anafwyd llawer, a lladdwyd pump o ddynion tân Caerdydd pan ffrwydrodd tanc ar dân.",
         url="https://coflein.gov.uk/en/site/33600/details/llanreath-oil-fuel-depot-pembroke-dock"),
    _src("ww-llanreath-memorial", "WW1 Wales", "WW1 Wales", "Pembroke Dock Llanreath Oil Tank Fire Memorial",
         "West Wales War Memorial Project", "Prosiect Cofebion Rhyfel Gorllewin Cymru",
         "The memorial to the Llanreath oil tank fire of August 1940 names the five Cardiff firemen who died: Frederick George Davies, Clifford Miles, Ivor John Kilby, Trevor Charles Morgan and John Frederick Thomas.",
         "Mae’r gofeb i dân tanciau olew Llanreath ym mis Awst 1940 yn enwi’r pum dyn tân o Gaerdydd a fu farw: Frederick George Davies, Clifford Miles, Ivor John Kilby, Trevor Charles Morgan a John Frederick Thomas.",
         url="https://ww1.wales/Pembrokeshire/Pembroke-Dock-Llanreath-Oil-Tank-Fire-Memorial/"),
    _src("ww-llandaff", "Llandaff Cathedral", "Eglwys Gadeiriol Llandaf", "Cardiff Blitz 1941",
         "Llandaff Cathedral", "Eglwys Gadeiriol Llandaf",
         "The raid of 2 January 1941 was Cardiff’s heaviest of the war: 165 people were lost and a further 427 seriously injured. A German parachute landmine snagged on the Prichard Tower and came down on the south side of the cathedral; it made a vast crater, destroyed many graves and severely damaged the chapter house and the roof of the nave, south aisle and chancel, which fell in on the font, pulpit, stalls and organ. After Coventry it was the most damaged cathedral in Britain. George Pace led the rebuilding after the war.",
         "Cyrch 2 Ionawr 1941 oedd trymaf Caerdydd yn y rhyfel: collwyd 165 o bobl ac anafwyd 427 arall yn ddifrifol. Bachodd bom tir parasiwt Almaenig ar Dŵr Prichard a disgyn ar ochr ddeheuol yr eglwys gadeiriol; gwnaeth grater anferth, dinistrio llawer o feddau a difrodi’n ddrwg y cabidyldy a tho’r corff, yr eil ddeheuol a’r gangell, a gwympodd ar y bedyddfaen, y pulpud, y seddau a’r organ. Ar ôl Coventry, hon oedd yr eglwys gadeiriol a ddifrodwyd waethaf ym Mhrydain. George Pace a arweiniodd yr ailadeiladu wedi’r rhyfel.",
         url="https://www.llandaffcathedral.org.uk/discover-the-cathedral/history-of-the-cathedral/cardiff-blitz-1941/"),
    _src("ww-llandaff-majestas", "Llandaff Cathedral", "Eglwys Gadeiriol Llandaf", "The Majestas",
         "Llandaff Cathedral", "Eglwys Gadeiriol Llandaf",
         "George Pace’s concrete arch, with a hollow drum for the organ, divides the nave from the choir and carries Sir Jacob Epstein’s figure of Christ in Majesty, sixteen feet high; the restoration was crowned by a service of thanksgiving attended by the Queen and the Duke of Edinburgh in August 1960.",
         "Mae bwa concrit George Pace, â drwm gwag i’r organ, yn rhannu’r corff a’r côr ac yn cario ffigur Crist mewn Mawrhydi gan Syr Jacob Epstein, un droedfedd ar bymtheg o uchder; coronwyd yr adfer gan wasanaeth diolchgarwch a fynychwyd gan y Frenhines a Dug Caeredin ym mis Awst 1960.",
         url="https://www.llandaffcathedral.org.uk/discover-the-cathedral/the-majestas/"),
    _src("ww-visitcardiff", "Visit Cardiff", "Croeso Caerdydd", "Cardiff during World War 2",
         "Visit Cardiff", "Croeso Caerdydd",
         "In the raid of 2 January 1941 the worst-hit areas were Canton, Riverside and Grangetown, as the German bombers aimed at the Canton railway yards.",
         "Yng nghyrch 2 Ionawr 1941 Treganna, Glan-yr-afon a Grangetown a gafodd y gwaethaf, gan i’r awyrennau Almaenig anelu at iardiau rheilffordd Treganna.",
         url="https://www.visitcardiff.com/?p=7922"),
    _src("ww-cwgc-palmer", "CWGC", "CWGC", "Civilian war dead: Emily Palmer",
         "Commonwealth War Graves Commission", "Comisiwn Beddau Rhyfel y Gymanwlad",
         "Emily Palmer, aged 46, of 19 Wyeverne Road, Cathays, died on 29 April 1941; her daughter Joan May Palmer, aged five, died the same day at the same address, and other members of the family are recorded with them.",
         "Bu farw Emily Palmer, 46 oed, o 19 Wyeverne Road, Cathays, ar 29 Ebrill 1941; bu farw ei merch Joan May Palmer, pump oed, yr un diwrnod yn yr un cyfeiriad, a chofnodir aelodau eraill o’r teulu gyda hwy.",
         url="https://www.cwgc.org/find-records/find-war-dead/casualty-details/3161951/emily-palmer/"),
    _src("ww-swansea-archive", "Swansea archives", "Archifau Abertawe", "The Three Nights’ Blitz",
         "West Glamorgan Archive Service, Swansea Council", "Gwasanaeth Archifau Gorllewin Morgannwg, Cyngor Abertawe",
         "The bombing took place on 19, 20 and 21 February 1941; a total of 230 people were killed and 397 were injured.",
         "Digwyddodd y bomio ar 19, 20 a 21 Chwefror 1941; lladdwyd 230 o bobl i gyd ac anafwyd 397.",
         url="https://archive.swansea.gov.uk/article/57405/The-Three-Nights-Blitz"),
    _src("ww-swansea-blitz80", "Swansea Council", "Cyngor Abertawe", "Three Nights’ Blitz stories to live on with new project",
         "Swansea Council, 2021", "Cyngor Abertawe, 2021",
         "The Three Nights’ Blitz of 19–21 February 1941 destroyed 41 acres of the town centre, with more than 630 casualties including 230 deaths; Swansea was chosen as a target for its port and docks and the oil refinery just beyond, though most bombs fell on the town centre.",
         "Dinistriodd Blitz y Tair Noson, 19–21 Chwefror 1941, 41 erw o ganol y dref, gyda dros 630 wedi’u lladd neu’u hanafu, gan gynnwys 230 o feirw; dewiswyd Abertawe yn darged am ei phorthladd a’i dociau a’r burfa olew y tu hwnt, er i’r rhan fwyaf o’r bomiau ddisgyn ar ganol y dref.",
         url="https://www.swansea.gov.uk/Blitz80"),
    _src("ww-tna-bevin", "National Archives", "Yr Archifau Cenedlaethol", "Bevin Boys",
         "The National Archives blog", "Blog yr Archifau Cenedlaethol",
         "Ernest Bevin explained the scheme to Parliament on 2 December 1943; from 14 December 1943 a digit was drawn each week, and men due for call-up whose National Service number ended in it were sent to work in the coal mines.",
         "Esboniodd Ernest Bevin y cynllun i’r Senedd ar 2 Rhagfyr 1943; o 14 Rhagfyr 1943 tynnid un rhif bob wythnos, ac anfonid i weithio yn y pyllau glo y dynion a oedd i’w galw i’r lluoedd y gorffennai eu rhif Gwasanaeth Cenedlaethol ag ef.",
         url="https://blog.nationalarchives.gov.uk/bevin-boys/"),
    _src("ww-gov-bevinbadge", "GOV.UK", "GOV.UK", "Bevin Boys Veterans Badge: guidance",
         "Ministry of Defence", "Y Weinyddiaeth Amddiffyn",
         "The Bevin Boys Veterans Badge was announced on 20 June 2007, for the young men conscripted to work in the coal mines in the Second World War.",
         "Cyhoeddwyd Bathodyn Cyn-filwyr Bechgyn Bevin ar 20 Mehefin 2007, i’r dynion ifainc a gonsgriptiwyd i weithio yn y pyllau glo yn yr Ail Ryfel Byd.",
         url="https://www.gov.uk/government/publications/bevin-boys-veterans-badge/bevin-boys-veterans-badge-guidance"),
    _src("ww-islandfarm-28th", "Island Farm", "Island Farm", "The 28th Infantry Division in Wales",
         "Island Farm, Bridgend", "Island Farm, Pen-y-bont ar Ogwr",
         "The ‘Keystone’ Division, with its headquarters at the Imperial Hotel, Tenby, was quartered throughout south Wales: the 109th Infantry at Margam Castle, the 110th at Llanion Barracks and the 112th at Highmead House near Lampeter.",
         "Rhoddwyd yr Adran ‘Keystone’, â’i phencadlys yng Ngwesty’r Imperial, Dinbych-y-pysgod, i letya ledled de Cymru: y 109fed Gwŷr Traed yng Nghastell Margam, y 110fed ym Marics Llanion a’r 112fed yn Highmead ger Llanbedr Pont Steffan.",
         url="https://islandfarm.wales/28th_Infantry_Division.htm"),
    _src("ww-tinshed-28th", "Tin Shed Experience", "Tin Shed Experience", "The 28th Division in Wales",
         "The Tin Shed Experience museum, Laugharne", "Amgueddfa’r Tin Shed Experience, Talacharn",
         "The American 28th Division arrived in Wales in October 1943 and was here until April 1944.",
         "Cyrhaeddodd 28ain Adran America Gymru ym mis Hydref 1943 ac arhosodd yma hyd fis Ebrill 1944.",
         url="https://sirgarblog.blogspot.com/2013/01/tin-shed-experience-launches.html"),
    _src("ww-coflein-henllan", "Coflein", "Coflein", "Henllan Bridge prisoner of war camp chapel",
         "Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru",
         "Capel yr Eidalwyr, a Catholic chapel at the Henllan Bridge prisoner of war camp, was adapted from a Nissen hut by Mario Ferlito when 1,200 Italians captured in Libya and Tunisia arrived in 1943; the prisoners used wood from cases, cement bags, tins and roofing felt; the apse ceiling is painted with the Last Supper.",
         "Addaswyd Capel yr Eidalwyr, capel Catholig yng ngwersyll carcharorion rhyfel Pont Henllan, o gwt Nissen gan Mario Ferlito pan gyrhaeddodd 1,200 o Eidalwyr a ddaliwyd yn Libya a Thiwnisia yn 1943; defnyddiodd y carcharorion bren o gistiau, bagiau sment, tuniau a ffelt to; mae nenfwd yr apse wedi’i baentio â’r Swper Olaf.",
         url="https://coflein.gov.uk/en/site/419278/"),
    _src("ww-cadw-military", "Cadw", "Cadw", "Caring for Military Sites of the Twentieth Century",
         "Cadw", "Cadw",
         "The chapel at Henllan is the only surviving example on the British mainland of a church decorated by prisoners of war.",
         "Y capel yn Henllan yw’r unig enghraifft sydd wedi goroesi ar dir mawr Prydain o eglwys a addurnwyd gan garcharorion rhyfel.",
         url="https://cadw.gov.wales/sites/default/files/2019-04/Caring_for_Military_Sites_EN.pdf"),
    _src("ww-swb-diary", "2nd SWB war diary", "Dyddiadur rhyfel 2il SWB", "2nd Battalion South Wales Borderers war diary: June 1944",
         "Normandy War Guide", "Normandy War Guide",
         "The 2nd South Wales Borderers, of the 56th Infantry Brigade with the 2nd Essex and 2nd Gloucesters, landed on Gold Beach on D-Day as follow-up troops and fought inland; a plaque in Welsh, English and French at Asnelles records that the battalion landed there on 6 June 1944.",
         "Glaniodd 2il Fataliwn Cyffinwyr De Cymru, o’r 56fed Frigâd Gwŷr Traed gyda’r 2il Essex a’r 2il Gaerloyw, ar Draeth Gold ar Ddiwrnod D yn filwyr dilynol ac ymladd tua’r tir; mae plac yn Gymraeg, Saesneg a Ffrangeg yn Asnelles yn cofnodi i’r bataliwn lanio yno ar 6 Mehefin 1944.",
         url="https://www.normandywarguide.com/war-diaries/2nd-bn-south-wales-borderers-june-1944"),
    _src("ww-53div", "Back to Normandy", "Back to Normandy", "53 (Welsh) Infantry Division",
         "Back to Normandy", "Back to Normandy",
         "The 53rd (Welsh) Division landed in Normandy on 28 June 1944, fought in the Odon salient, and ended the war at Hamburg.",
         "Glaniodd yr Adran Gymreig (53ain) yn Normandi ar 28 Mehefin 1944, ymladdodd ym mhenrhyn yr Odon, a gorffen y rhyfel yn Hamburg.",
         url="https://backtonormandy.org/divisions/746-53-welsh-infantry-division-uk.html"),
    _src("ww-gazette-watkins", "London Gazette, 1944", "London Gazette, 1944", "Supplement 36774",
         "The London Gazette, 2 November 1944", "The London Gazette, 2 Tachwedd 1944",
         "The Victoria Cross to Lieutenant Tasker Watkins, 1/5th Battalion, the Welch Regiment, for Barfour, Normandy, 16 August 1944: his company crossed open cornfields under heavy machine-gun fire; he charged the German posts and brought his men back; ‘his superb gallantry and total disregard for his own safety’ saved the lives of his men and had a decisive influence on the battle.",
         "Croes Fictoria i’r Is-gapten Tasker Watkins, 1/5ed Bataliwn y Gatrawd Gymreig, am Barfour, Normandi, 16 Awst 1944: croesodd ei gwmni gaeau ŷd agored dan dân gynnau peiriant trwm; rhuthrodd ar safleoedd yr Almaenwyr a dod â’i ddynion yn ôl; achubodd ei ‘ddewrder rhagorol a’i ddiystyrwch llwyr o’i ddiogelwch ei hun’ fywydau ei ddynion a chael dylanwad pendant ar y frwydr.",
         url="https://www.thegazette.co.uk/London/issue/36774/supplement/5015"),
    _src("ww-forces-brussels", "Forces News", "Forces News", "Welsh Guards mark the liberation of Brussels",
         "Forces News", "Forces News",
         "Soldiers of the Welsh Guards, the 1st Battalion (infantry) and 2nd Battalion (armoured) together, were the first Allied troops to enter Brussels on 3 September 1944; the Manneken Pis has worn a Welsh Guards uniform since 29 July 1945.",
         "Milwyr y Gwarchodlu Cymreig, y Bataliwn 1af (gwŷr traed) a’r 2il Fataliwn (arfog) ynghyd, oedd y milwyr Cynghreiriol cyntaf i fynd i mewn i Frwsel ar 3 Medi 1944; mae’r Manneken Pis wedi gwisgo lifrai’r Gwarchodlu Cymreig ers 29 Gorffennaf 1945.",
         url="https://www.forcesnews.com/services/army/welsh-guards-band-mark-80th-anniversary-liberation-brussels-nazi-rule"),
    _src("ww-cwgc-cassino", "CWGC", "CWGC", "Guardsman Walter Jones, 3rd Bn. Welsh Guards",
         "Commonwealth War Graves Commission", "Comisiwn Beddau Rhyfel y Gymanwlad",
         "Guardsman Walter Jones, 3rd Battalion, Welsh Guards, died 19 February 1944 and lies in the Cassino War Cemetery, with others of his battalion who fell around Cassino in 1944.",
         "Bu farw’r Gwarchodwr Walter Jones, 3ydd Bataliwn y Gwarchodlu Cymreig, ar 19 Chwefror 1944 ac mae’n gorwedd ym Mynwent Ryfel Cassino, gydag eraill o’i fataliwn a syrthiodd o amgylch Cassino yn 1944.",
         url="https://www.cwgc.org/find-records/find-war-dead/casualty-details/2410338/walter-jones/"),
    _src("ww-kohima-2div", "Kohima Museum", "Amgueddfa Kohima", "The British 2nd Division",
         "The Kohima Museum, York", "Amgueddfa Kohima, Efrog",
         "The 2nd Division was rushed 2,000 miles across India in 1944 to meet the Japanese invasion; its 6th Brigade was the 1st Royal Welch Fusiliers, 1st Royal Berkshires and 2nd Durham Light Infantry.",
         "Rhuthrwyd yr 2il Adran 2,000 o filltiroedd ar draws India yn 1944 i gwrdd â goresgyniad Japan; ei 6ed Brigâd oedd y Ffiwsilwyr Cymreig Brenhinol 1af, y Royal Berkshires 1af a’r 2il Durham Light Infantry.",
         url="https://www.kohimamuseum.co.uk/2nd-division"),
])
