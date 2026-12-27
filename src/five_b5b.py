"""Five-minute top-ups, batch b5b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ---------------------------------------------------------------- sources
_c("f5b-bbcw-cc-bio", ("BBC Wales Music, 2008", "BBC Wales Music, 2008"),
   "Charlotte Church biography",
   ("BBC Wales Music, last updated 17 November 2008, with a later note of 2010",
    "BBC Wales Music, diweddarwyd 17 Tachwedd 2008, gyda nodyn diweddarach o 2010"),
   ("She had a top-five hit with Jurgen Vries in January 2003 and branched into acting in the same year’s film I’ll Be "
    "There; after Tissues and Issues she took an extended break from music to concentrate on motherhood, and in "
    "October 2010 she returned with Back to Scratch, an album she released herself.",
    "Cafodd gân yn y pump uchaf gyda Jurgen Vries ym mis Ionawr 2003 a throi at actio yn y ffilm I’ll Be There yr un "
    "flwyddyn; wedi Tissues and Issues cymerodd seibiant hir o gerddoriaeth i ganolbwyntio ar fod yn fam, ac ym mis "
    "Hydref 2010 daeth yn ôl gyda Back to Scratch, albwm a ryddhaodd ei hun."),
   "https://www.bbc.co.uk/wales/music/sites/charlotte-church/pages/biography.shtml")

_c("f5b-bbcw-cc-radio", ("BBC Wales Music blog, 2010", "Blog BBC Wales Music, 2010"),
   "Charlotte Church on Radio Wales",
   ("James McLaren, BBC Wales Music blog, 14 October 2010", "James McLaren, blog BBC Wales Music, 14 Hydref 2010"),
   ("On the morning of 14 October 2010 Charlotte Church joined Jamie Owen and Louise Elliott on BBC Radio Wales to talk "
    "about her music, her career and her family, promoting her new self-released album Back to Scratch; her "
    "three-year-old daughter Ruby came into the studio with her and chipped in with thoughts of her own.",
    "Fore 14 Hydref 2010 ymunodd Charlotte Church â Jamie Owen a Louise Elliott ar BBC Radio Wales i sôn am ei "
    "cherddoriaeth, ei gyrfa a’i theulu, gan hyrwyddo’i halbwm newydd, Back to Scratch, a ryddhaodd ei hun; daeth ei "
    "merch dair oed, Ruby, gyda hi i’r stiwdio a chynnig ambell sylw ei hun."),
   "https://www.bbc.co.uk/blogs/walesmusic/2010/10/charlotte-church-on-radio-wales.shtml")

_c("f5b-lbof-two", ("The Line of Best Fit, 2013", "The Line of Best Fit, 2013"),
   "Charlotte Church – TWO (review)",
   ("El Hunt, The Line of Best Fit, 8 March 2013", "El Hunt, The Line of Best Fit, 8 Mawrth 2013"),
   ("The previous September Church had surprised listeners by releasing the EP ONE and turning away from the "
    "mainstream; six months later came her second instalment, TWO, which the reviewer compared with Kate Bush and Bat "
    "for Lashes.",
    "Y mis Medi cynt roedd Church wedi synnu gwrandawyr drwy ryddhau’r EP ONE a throi cefn ar y brif ffrwd; chwe mis "
    "yn ddiweddarach daeth ei hail ran, TWO, a chymharodd yr adolygydd hi â Kate Bush a Bat for Lashes."),
   "https://www.thelineofbestfit.com/reviews/albums/charlotte-church-two-119746")

_c("f5b-lbof-four", ("The Line of Best Fit, 2014", "The Line of Best Fit, 2014"),
   "Charlotte Church – FOUR EP (review)",
   ("Laurence Day, The Line of Best Fit, 4 March 2014", "Laurence Day, The Line of Best Fit, 4 Mawrth 2014"),
   ("FOUR, released on 10 March 2014, was the fourth chapter of a five-part series of EPs; Church called its sound "
    "‘cruisewave’, and it mixed post-rock, R&B, krautrock rhythms, eighties pop-rock and nineties dance, with gospel "
    "choirs and a saxophone line; TWO had leaned towards gothic electro-pop.",
    "FOUR, a ryddhawyd ar 10 Mawrth 2014, oedd pedwaredd bennod cyfres o bum EP; galwodd Church ei sain yn "
    "‘cruisewave’, ac roedd yn cymysgu ôl-roc, R&B, rhythmau krautrock, pop-roc yr wythdegau a dawns y nawdegau, gyda "
    "chorau gospel a llinell sacsoffon; roedd TWO wedi pwyso at bop electronig gothig."),
   "https://www.thelineofbestfit.com/reviews/albums/charlotte-church-four-ep-147397")

_c("f5b-skinny-2017", ("The Skinny, 2017", "The Skinny, 2017"),
   "Charlotte Church @ Summerhall, Edinburgh, 26 Aug (review)",
   ("The Skinny, 30 August 2017", "The Skinny, 30 Awst 2017"),
   ("A five-star review of Charlotte Church’s Late Night Pop Dungeon at Summerhall, Edinburgh, its second sold-out night "
    "in a row: ‘a cathartic cabaret of sequins, smash hits, and sweaty pits’, with an eight-piece band; the set took in "
    "Pure Imagination, Earth Song, Robyn’s Heartbeats, Destiny’s Child’s Survivor mixed with Rage Against the Machine, "
    "her own Crazy Chick, and ended with Last Night a DJ Saved My Life; it opened with Nine Inch Nails’ Closer, took in songs by Prince, Beyoncé, Joy Division and En Vogue, and a small mosh pit opened during the Survivor mash-up.",
    "Adolygiad pum seren o Late Night Pop Dungeon Charlotte Church yn Summerhall, Caeredin, ei hail noson yn olynol heb "
    "docyn ar ôl: ‘cabaret catharsis o secwinau, caneuon mawr a phydewau chwyslyd’, gyda band o wyth; roedd y set yn "
    "cynnwys Pure Imagination, Earth Song, Heartbeats gan Robyn, Survivor Destiny’s Child wedi’i chymysgu â Rage "
    "Against the Machine, ei Crazy Chick ei hun, a gorffen gyda Last Night a DJ Saved My Life; agorodd gyda Closer gan Nine Inch Nails, cynnwys caneuon gan Prince, Beyoncé, Joy Division ac En Vogue, ac agorodd pwll dawnsio bach yn ystod cymysgedd Survivor."),
   "https://www.theskinny.co.uk/music/live-music/reviews/charlotte-church-summerhall-edinburgh-26-aug")

_c("f5b-artsdesk-2019", ("The Arts Desk, 2019", "The Arts Desk, 2019"),
   "Charlotte Church’s Late Night Pop Dungeon, Tramshed (review)",
   ("Owen Richards, The Arts Desk, 18 February 2019", "Owen Richards, The Arts Desk, 18 Chwefror 2019"),
   ("At the Tramshed in Cardiff on a Friday night in February 2019, the Late Night Pop Dungeon offered ‘the best covers "
    "played by the best musicians, compiled with a muso’s taste and a partier’s enthusiasm’; Church was backed by a "
    "supergroup band and a four-part choir and said ‘the Dungeon is a democracy’; the set ran from Missy Elliott into "
    "Black Sabbath, and from Robyn’s With Every Heartbeat into Delibes’s Flower Duet and the music of E.T.",
    "Yn y Tramshed yng Nghaerdydd ar nos Wener ym mis Chwefror 2019 cynigiodd y Late Night Pop Dungeon ‘y fersiynau "
    "gorau gan y cerddorion gorau, wedi’u dewis â chwaeth cerddor a brwdfrydedd un sy’n caru parti’; roedd band o sêr "
    "a chôr pedwar llais y tu ôl i Church, a dywedodd ‘democratiaeth yw’r Dungeon’; rhedai’r set o Missy Elliott i "
    "Black Sabbath, ac o With Every Heartbeat gan Robyn i Ddeuawd y Blodau gan Delibes a cherddoriaeth E.T."),
   "https://theartsdesk.com/new-music/yes-more-charlotte-churchs-late-night-pop-dungeon-tramshed-utterly-convincing")

_c("f5b-wcp-about", ("Wales Coast Path", "Llwybr Arfordir Cymru"),
   "About the path: background, history and key facts",
   ("Wales Coast Path, Natural Resources Wales", "Llwybr Arfordir Cymru, Cyfoeth Naturiol Cymru"),
   ("The path grew from the Pembrokeshire Coast Path National Trail and the Ceredigion, Anglesey and Llŷn coastal "
    "paths, which were not joined up; in the mid-2000s the Welsh Government set out to open the coast for health, "
    "recreation and tourism; it was launched on 5 May 2012 at Flint Castle, Aberystwyth promenade and Roald Dahl Plas "
    "in Cardiff Bay; 870 miles; the halfway point is at New Quay, marked by a sculpture on the green above the harbour; "
    "art marks the north, middle and south, and two standing stones carry lines of a 10th anniversary blessing; it "
    "links with Glyndŵr’s Way at Machynlleth, Offa’s Dyke Path at Prestatyn and Chepstow, the Pembrokeshire Coast Path "
    "and the Cambrian Way from Cardiff to Conwy; the Pembrokeshire stretch rises and falls about 35,000 feet; free and "
    "open all year, with an alternative route when diverted; managed by Natural Resources Wales with sixteen coastal "
    "authorities and two national parks, funded by the Welsh Government; eight sections: North Wales Coast and Dee "
    "Estuary 81 miles, Anglesey 135, Llŷn and Snowdonia 167, Ceredigion 75, Pembrokeshire 182, Carmarthenshire 68, "
    "Gower and Swansea Bay 69, South Wales Coast and Severn Estuary 97; waymarked with a yellow and blue shell with a "
    "dragon’s tail, a red version for alternative routes, and local signs such as the tern on Anglesey and the acorn in "
    "Pembrokeshire; one of a few countries with a continuous coastal path; the Royal Town Planning Institute’s Silver "
    "Jubilee Cup in 2013, and Lonely Planet’s Ultimate Travel list in 2020.",
    "Tyfodd y llwybr o Lwybr Cenedlaethol Arfordir Penfro a llwybrau arfordir Ceredigion, Môn a Llŷn, nad oeddent wedi’u "
    "cysylltu; yng nghanol y 2000au aeth Llywodraeth Cymru ati i agor yr arfordir er iechyd, hamdden a thwristiaeth; "
    "fe’i lansiwyd ar 5 Mai 2012 yng Nghastell y Fflint, ar bromenâd Aberystwyth ac ym Mhlas Roald Dahl ym Mae "
    "Caerdydd; 870 milltir; mae’r hanner ffordd yng Ngheinewydd, gyda cherflun ar y lawnt uwchben yr harbwr; mae "
    "celf yn nodi’r gogledd, y canol a’r de, a dwy garreg hir yn dwyn llinellau bendith y degfed pen-blwydd; mae’n "
    "cysylltu â Llwybr Glyndŵr ym Machynlleth, Llwybr Clawdd Offa ym Mhrestatyn a Chas-gwent, Llwybr Arfordir Penfro "
    "a Ffordd Cambria o Gaerdydd i Gonwy; mae darn Penfro’n codi a disgyn tua 35,000 troedfedd; am ddim ac ar agor "
    "drwy’r flwyddyn, gyda ffordd arall pan fo dargyfeiriad; Cyfoeth Naturiol Cymru sy’n ei reoli gydag un ar bymtheg "
    "o awdurdodau arfordirol a dau barc cenedlaethol, a Llywodraeth Cymru’n ei ariannu; wyth rhan: Arfordir y Gogledd "
    "ac Aber Dyfrdwy 81 milltir, Môn 135, Llŷn ac Eryri 167, Ceredigion 75, Penfro 182, Sir Gâr 68, Gŵyr a Bae "
    "Abertawe 69, Arfordir y De ac Aber Hafren 97; arwydd melyn a glas o gragen â chynffon draig, fersiwn coch ar gyfer "
    "llwybrau eraill, ac arwyddion lleol fel y fôr-wennol ym Môn a’r fesen ym Mhenfro; un o ychydig wledydd â llwybr "
    "di-dor ar hyd yr arfordir; Cwpan Jiwbilî Arian y Sefydliad Cynllunio Trefol Brenhinol yn 2013, a rhestr Ultimate "
    "Travel Lonely Planet yn 2020."),
   "https://www.walescoastpath.gov.uk/working-with-us/about-the-path/?lang=en")

_c("f5b-hansard-1911", ("Hansard", "Hansard"),
   "Employment of Military, HC Deb 22 August 1911, vol. 29, cc. 2282–378",
   ("Hansard, the official report of the House of Commons", "Hansard, adroddiad swyddogol Tŷ’r Cyffredin"),
   ("In the debate on the use of troops in the railway strike, Keir Hardie, member for Merthyr Tydfil, said of "
    "Llanelli: ‘They did not go and shoot the driver or pelt the train with stones. They went and sat down upon the "
    "rails. There has been no finer example of heroism in British history than these men placing their lives in peril "
    "in order to advance the cause’; and ‘Two innocent people were shot at Llanelly’.",
    "Yn y ddadl ar ddefnyddio milwyr yn streic y rheilffyrdd, dywedodd Keir Hardie, aelod Merthyr Tudful, am Lanelli: "
    "nad aethant i saethu’r gyrrwr na thaflu cerrig at y trên, ond eistedd ar y cledrau, ac nad oedd esiampl well o "
    "arwriaeth yn hanes Prydain na’r dynion hyn yn rhoi eu bywydau mewn perygl i hyrwyddo’r achos; a bod dau berson "
    "dieuog wedi’u saethu yn Llanelli."),
   "https://api.parliament.uk/historic-hansard/commons/1911/aug/22/employment-of-military")

_c("f5b-gov-review", ("Welsh Government, 2020", "Llywodraeth Cymru, 2020"),
   "The independent review report to re-define schools according to their Welsh-medium education provision, paragraphs 16–25",
   ("Welsh Government, December 2020", "Llywodraeth Cymru, Rhagfyr 2020"),
   ("At the turn of the twentieth century several counties of west Wales revived teaching through Welsh, mainly in "
    "rural primary schools where the people were almost all Welsh speakers, and by the early 1930s Welsh was the main "
    "medium of teaching in primary schools in some areas of north Wales and Ceredigion; Welsh-medium education grew "
    "thanks mainly to innovative policies by some education authorities, the leadership of some of Her Majesty’s "
    "inspectors and pressure from parents; the first designated Welsh-medium school opened in Llanelli in 1947 and the "
    "first Welsh-medium secondary school, Ysgol Glan Clwyd, in Rhyl in 1956; at first for children from Welsh-speaking "
    "homes, but with immersion ideas adopted in Canada in the 1960s many more from non-Welsh-speaking homes chose them, "
    "and about two in three children in the sector now come from homes where Welsh is not spoken; all learning up to "
    "seven was through Welsh, and more than three quarters of it for those aged seven to eleven.",
    "Ar droad yr ugeinfed ganrif adfywiodd sawl sir yng ngorllewin Cymru addysgu drwy’r Gymraeg, yn bennaf mewn "
    "ysgolion cynradd gwledig lle’r oedd bron pawb yn siarad Cymraeg, ac erbyn dechrau’r 1930au y Gymraeg oedd prif "
    "gyfrwng addysgu mewn ysgolion cynradd mewn rhannau o’r gogledd a Cheredigion; tyfodd addysg Gymraeg yn bennaf "
    "diolch i bolisïau arloesol rhai awdurdodau addysg, arweiniad rhai o arolygwyr Ei Mawrhydi a phwysau gan rieni; "
    "agorodd yr ysgol Gymraeg ddynodedig gyntaf yn Llanelli yn 1947 a’r ysgol uwchradd Gymraeg gyntaf, Ysgol Glan "
    "Clwyd, yn y Rhyl yn 1956; i blant o gartrefi Cymraeg i ddechrau, ond gyda syniadau trochi a fabwysiadwyd yng "
    "Nghanada yn y 1960au dewisodd llawer mwy o gartrefi di-Gymraeg hwy, a daw tua dau o bob tri phlentyn yn y sector "
    "bellach o gartrefi lle na siaredir Cymraeg; roedd pob dysgu hyd at saith oed drwy’r Gymraeg, a mwy na thri "
    "chwarter ohono i blant saith i un ar ddeg."),
   "https://www.gov.wales/sites/default/files/publications/2020-12/the-independent-review-report-to-re-define-schools-according-to-their-welsh-medium-education-provision.pdf")

_c("f5b-efa-wal-eng", ("The FA, 2022", "Cymdeithas Bêl-droed Lloegr, 2022"),
   "England v Wales, FIFA World Cup Qatar 2022, Tuesday 29 November 2022 (match report)",
   ("The Football Association, englandfootball.com", "Cymdeithas Bêl-droed Lloegr, englandfootball.com"),
   ("At the Ahmad bin Ali Stadium on 29 November 2022 England beat Wales 3–0, 0–0 at half-time, with goals from Marcus "
    "Rashford (50 and 68 minutes) and Phil Foden (51); England won Group B and went on to play Senegal in the last "
    "sixteen; Wales had drawn with the United States and lost 2–0 to Iran, and before the match all four teams could "
    "still qualify.",
    "Yn Stadiwm Ahmad bin Ali ar 29 Tachwedd 2022 curodd Lloegr Gymru 3–0, 0–0 ar yr hanner, gyda goliau gan Marcus "
    "Rashford (50 a 68 munud) a Phil Foden (51); enillodd Lloegr Grŵp B a mynd ymlaen i chwarae Senegal yn yr un ar "
    "bymtheg olaf; roedd Cymru wedi cael gêm gyfartal â’r Unol Daleithiau a cholli 2–0 i Iran, a chyn y gêm gallai’r "
    "pedwar tîm fynd drwodd o hyd."),
   "https://www.westeurope.englandfootball.com/england/mens-senior-team/fixtures-results/2022/england-v-wales-fifa-world-cup-qatar-2022-tuesday-29-november-2022")


# ---------------------------------------------------------------- Charlotte Church
ADD["person:charlotte-church"] = dict(
    en=[
        "## A first part on screen",
        "From the Royal Variety stage and the long walk for the children’s hospital, Charlotte’s story moved on to new "
        "kinds of work. In 2003, the same year as her top-five hit with Jurgen Vries, she took her first part as an "
        "actress, in the film I’ll Be There.[[cite:f5b-bbcw-cc-bio]]",
        "After Tissues and Issues she stepped back from music for a long while, to be a mother to her young family. She "
        "came back in October 2010 with Back to Scratch, an album she released herself.[[cite:f5b-bbcw-cc-bio]] On the "
        "morning of 14 October she went into BBC Radio Wales to talk about it with Jamie Owen and Louise Elliott, and "
        "her three-year-old daughter Ruby came into the studio with her and chipped in with thoughts of her "
        "own. It was a warm homecoming on the radio of her own country.[[cite:f5b-bbcw-cc-radio]]",
        "## Five chapters",
        "Back to Scratch was only the start of a new road. In September 2012 she surprised her listeners with an EP "
        "called simply ONE, turning away from the mainstream, and six months later came TWO, which leaned towards a "
        "dark, electronic kind of pop; one reviewer heard in it echoes of Kate Bush and Bat for "
        "Lashes.[[cite:f5b-lbof-two,f5b-lbof-four]] It was music made for its own sake, far from the charts that had "
        "once been hers.",
        "The series went on with THREE and then FOUR, which came out on 10 March 2014. She called its sound "
        "“cruisewave”: it mixed post-rock, rhythm and blues, the pop-rock of the eighties and the dance music of the "
        "nineties, with gospel choirs and a saxophone line among its colours. It was planned as the fourth chapter of "
        "five. Each was named only by its number, so that the series read like the chapters of a book.[[cite:f5b-lbof-four,f5b-lbof-two]]",
        "## The Late Night Pop Dungeon",
        "From those quieter records she turned to something loud and joyful: Charlotte Church’s Late Night Pop "
        "Dungeon, a show of other people’s songs, played by the finest musicians and chosen, as one critic put it, "
        "“with a muso’s taste and a partier’s enthusiasm”.[[cite:f5b-artsdesk-2019]]",
        "In August 2017 she took it to Summerhall in Edinburgh, where every ticket went for two nights running. With an "
        "eight-piece band she sang Pure Imagination from Willy Wonka, Michael Jackson’s Earth Song and Robyn’s "
        "Heartbeats, wove Destiny’s Child into Rage Against the Machine, gave the crowd her own Crazy Chick, and ended "
        "with Last Night a DJ Saved My Life. The reviewer gave it five stars and called it “a cathartic cabaret of "
        "sequins, smash hits, and sweaty pits”.[[cite:f5b-skinny-2017]]",
        "The night had opened with Nine Inch Nails’ Closer, and on the way it took in songs by Prince, Beyoncé, Joy Division and En Vogue; when Destiny’s Child met Rage Against the Machine, a small mosh pit opened in front of the stage.[[cite:f5b-skinny-2017]]",
        "## Back home in Cardiff",
        "In February 2019 the Pop Dungeon came home, to the Tramshed in Cardiff, the city where she was born. A band of "
        "star players stood behind her, with a four-part choir, and she told the crowd that “the Dungeon is a "
        "democracy”. The night ran from Missy Elliott into Black Sabbath, and from Robyn into Delibes’s Flower Duet and "
        "the music of E.T.[[cite:f5b-artsdesk-2019]]",
        "So the girl from Llandaff who sang Pie Jesu on television at eleven had become a singer who could carry an "
        "audience anywhere: through Panis Angelicus and Ave Maria, through pop, and through a whole night of other "
        "people’s songs, with the same voice that first made Wales listen.[[cite:g68-bbcw-cchu-prelude,g68-bbcw-cchu-main]]",
    ],
    cy=[
        "## Rhan gyntaf ar y sgrin",
        "O lwyfan y Royal Variety a’r daith gerdded hir dros ysbyty’r plant, symudodd stori Charlotte ymlaen at waith o "
        "fathau newydd. Yn 2003, yr un flwyddyn â’i chân yn y pump uchaf gyda Jurgen Vries, cafodd ei rhan gyntaf fel "
        "actores, yn y ffilm I’ll Be There.[[cite:f5b-bbcw-cc-bio]]",
        "Wedi Tissues and Issues camodd yn ôl o fyd cerddoriaeth am gyfnod hir, i fod yn fam i’w theulu ifanc. Daeth yn "
        "ôl ym mis Hydref 2010 gyda Back to Scratch, albwm a ryddhaodd ei hun.[[cite:f5b-bbcw-cc-bio]] Fore 14 Hydref "
        "aeth i stiwdio BBC Radio Wales i sôn amdano gyda Jamie Owen a Louise Elliott, a daeth ei merch dair oed, Ruby, "
        "gyda hi i’r stiwdio a chynnig ambell sylw ei hun. Roedd yn groeso cynnes adref ar radio ei gwlad ei hun.[[cite:f5b-bbcw-cc-radio]]",
        "## Pum pennod",
        "Dim ond dechrau ffordd newydd oedd Back to Scratch. Ym mis Medi 2012 synnodd ei gwrandawyr ag EP o’r enw syml "
        "ONE, gan droi cefn ar y brif ffrwd, a chwe mis yn ddiweddarach daeth TWO, a bwysai tuag at bop tywyll, "
        "electronig; clywodd un adolygydd ynddo adleisiau o Kate Bush a Bat for "
        "Lashes.[[cite:f5b-lbof-two,f5b-lbof-four]] Cerddoriaeth er ei mwyn ei hun oedd hon, ymhell o’r siartiau a fu’n "
        "eiddo iddi unwaith.",
        "Aeth y gyfres yn ei blaen gyda THREE ac yna FOUR, a ddaeth allan ar 10 Mawrth 2014. Galwodd hi ei sain yn "
        "“cruisewave”: roedd yn cymysgu ôl-roc, rhythm a blŵs, pop-roc yr wythdegau a cherddoriaeth ddawns y nawdegau, "
        "gyda chorau gospel a llinell sacsoffon ymhlith ei lliwiau. Fe’i bwriadwyd yn bedwaredd bennod o "
        "bump. Dim ond ei rhif oedd enw pob un, fel bod y gyfres yn darllen fel penodau llyfr.[[cite:f5b-lbof-four,f5b-lbof-two]]",
        "## Y Late Night Pop Dungeon",
        "O’r recordiau tawelach hynny trodd at rywbeth swnllyd a llawen: Charlotte Church’s Late Night Pop Dungeon, "
        "sioe o ganeuon pobl eraill, wedi’u chwarae gan y cerddorion gorau a’u dewis, yng ngeiriau un beirniad, “â "
        "chwaeth cerddor a brwdfrydedd un sy’n caru parti”.[[cite:f5b-artsdesk-2019]]",
        "Ym mis Awst 2017 aeth â hi i Summerhall yng Nghaeredin, lle gwerthwyd pob tocyn ddwy noson yn olynol. Gyda "
        "band o wyth canodd Pure Imagination o Willy Wonka, Earth Song Michael Jackson a Heartbeats Robyn, plethodd "
        "Destiny’s Child i mewn i Rage Against the Machine, rhoddodd ei Crazy Chick ei hun i’r dorf, a gorffen gyda "
        "Last Night a DJ Saved My Life. Rhoddodd yr adolygydd bum seren iddi a’i galw’n “gabaret catharsis o secwinau, "
        "caneuon mawr a phydewau chwyslyd”.[[cite:f5b-skinny-2017]]",
        "Roedd y noson wedi agor gyda Closer gan Nine Inch Nails, ac ar y ffordd cafwyd caneuon gan Prince, Beyoncé, Joy Division ac En Vogue; pan gyfarfu Destiny’s Child â Rage Against the Machine, agorodd pwll dawnsio gwyllt bach o flaen y llwyfan.[[cite:f5b-skinny-2017]]",
        "## Yn ôl adref yng Nghaerdydd",
        "Ym mis Chwefror 2019 daeth y Pop Dungeon adref, i’r Tramshed yng Nghaerdydd, y ddinas lle’i ganed. Safai band "
        "o sêr y tu ôl iddi, gyda chôr pedwar llais, a dywedodd wrth y dorf mai “democratiaeth yw’r Dungeon”. Rhedai’r "
        "noson o Missy Elliott i Black Sabbath, ac o Robyn i Ddeuawd y Blodau gan Delibes a cherddoriaeth "
        "E.T.[[cite:f5b-artsdesk-2019]]",
        "Felly roedd y ferch o Landaf a ganodd Pie Jesu ar y teledu yn un ar ddeg oed wedi dod yn gantores a allai gario "
        "cynulleidfa i unrhyw le: trwy Panis Angelicus ac Ave Maria, trwy bop, a thrwy noson gyfan o ganeuon pobl "
        "eraill, gyda’r un llais ag a wnaeth i Gymru wrando gyntaf.[[cite:g68-bbcw-cchu-prelude,g68-bbcw-cchu-main]]",
    ],
)


# ---------------------------------------------------------------- Wales Coast Path
ADD["event:The Wales Coast Path"] = dict(
    en=[
        "## Four paths made one",
        "Those older trails were where the whole idea began. The Wales Coast Path grew out of four coastal paths that "
        "people already loved: the Pembrokeshire Coast Path National Trail, the Ceredigion coast path, the Isle of "
        "Anglesey Coastal Path and the Llŷn coastal path. Each brought walkers and trade to its own shore, but they were "
        "not joined up on the ground. In the mid-2000s the Welsh Government set out to open more of the coast for "
        "health and recreation and to strengthen tourism, and those four paths gave it the backbone of a national "
        "route.[[cite:f5b-wcp-about]]",
        "The joins came one by one. At St Dogmaels the Environment Minister, Jane Davidson, opened a new half-mile "
        "stretch which linked the Pembrokeshire and Ceredigion paths into a single walk of 250 miles, from Amroth near "
        "Tenby to Ynyslas, north of Aberystwyth.[[cite:g06-bbc-coastlink]] Then, on 5 May 2012, the whole path was "
        "launched at three landmarks of the shore: Flint Castle, the promenade at Aberystwyth and Roald Dahl Plas in "
        "Cardiff Bay.[[cite:f5b-wcp-about]]",
        "## Eight stretches of shore",
        "Today the path is walked in eight sections, each with a character of its own. From the north-east they are the "
        "North Wales Coast and Dee Estuary, 81 miles; the Isle of Anglesey, 135 miles; the Llŷn and Snowdonia coast, "
        "167 miles; Ceredigion, 75 miles; the Pembrokeshire Coast Path, 182 miles; Carmarthenshire, 68 miles; Gower "
        "and Swansea Bay, 69 miles; and the South Wales Coast and Severn Estuary, 97 miles.[[cite:f5b-wcp-about]]",
        "The official halfway point is at New Quay in Ceredigion, where a sculpture on the green above the harbour "
        "wishes travellers good luck for the rest of their journey. Works of art mark the north, the middle and the "
        "south of the path, and two great standing stones carry lines of a blessing written for its tenth birthday. In "
        "Pembrokeshire alone the path climbs and falls about 35,000 feet, as high as Everest.[[cite:f5b-wcp-about]]",
        "## The shell and the dragon",
        "All along the way, walkers follow one sign: a yellow and blue disc showing a shell with a dragon’s tail, with "
        "the names Llwybr Arfordir Cymru and Wales Coast Path on every one. A red version marks another way, such as a "
        "route to take at high tide. Beside it there may be a local sign as well: a tern on Anglesey, the seabird that "
        "makes its home on the island, the coastline sign of Ceredigion, or the acorn of the National Trails in "
        "Pembrokeshire.[[cite:f5b-wcp-about]]",
        "The path is free and open all year round, and when a stretch has to be closed there is always another way "
        "round. Natural Resources Wales looks after it, working with sixteen coastal councils and two national parks, "
        "with path officers on every part of the shore, and the money for its upkeep comes from the Welsh "
        "Government.[[cite:f5b-wcp-about]]",
        "## A nation walked round",
        "The coast path is also a meeting place of the long trails of Wales. At Machynlleth it meets Glyndŵr’s Way, "
        "which crosses mid Wales for 135 miles in the footsteps of Owain Glyndŵr, Prince of "
        "Wales;[[cite:f5b-wcp-about,g02-nt-glyndwrsway]] at Prestatyn and Chepstow it meets Offa’s Dyke Path, opened in "
        "the summer of 1971;[[cite:g11-nt-offa]] and the bold can set out on the Cambrian Way, a hard walk from coast to "
        "coast, from Cardiff to Conwy.[[cite:f5b-wcp-about]]",
        "In 2013 the path won the Royal Town Planning Institute’s Silver Jubilee Cup, and in 2020 Lonely Planet named it "
        "among five hundred travel experiences to try. So the walk that opened on 5 May 2012 has kept its promise: Wales "
        "is one of a few countries in the world where a person can follow the whole length of its shore, and, with "
        "Offa’s Dyke Path, walk all the way around the nation.[[cite:f5b-wcp-about]]",
    ],
    cy=[
        "## Pedwar llwybr yn un",
        "Gyda’r hen lwybrau hynny y dechreuodd y syniad cyfan. Tyfodd Llwybr Arfordir Cymru o bedwar llwybr arfordir yr "
        "oedd pobl eisoes yn eu caru: Llwybr Cenedlaethol Arfordir Penfro, llwybr arfordir Ceredigion, Llwybr Arfordir "
        "Ynys Môn a llwybr arfordir Llŷn. Daeth pob un â cherddwyr a masnach i’w glannau ei hun, ond nid oeddent wedi’u "
        "cysylltu ar y tir. Yng nghanol y 2000au aeth Llywodraeth Cymru ati i agor mwy o’r arfordir er iechyd a hamdden "
        "ac i gryfhau twristiaeth, a rhoddodd y pedwar llwybr hynny asgwrn cefn llwybr cenedlaethol "
        "iddi.[[cite:f5b-wcp-about]]",
        "Daeth y cysylltiadau fesul un. Yn Llandudoch agorodd y Gweinidog Amgylchedd, Jane Davidson, ddarn newydd o "
        "hanner milltir a gysylltodd lwybrau Penfro a Cheredigion yn un daith o 250 milltir, o Amroth ger Dinbych-y-pysgod "
        "i Ynys-las, i’r gogledd o Aberystwyth.[[cite:g06-bbc-coastlink]] Yna, ar 5 Mai 2012, lansiwyd y llwybr cyfan "
        "mewn tri man nodedig ar y lan: Castell y Fflint, y promenâd yn Aberystwyth a Phlas Roald Dahl ym Mae "
        "Caerdydd.[[cite:f5b-wcp-about]]",
        "## Wyth darn o’r glannau",
        "Heddiw cerddir y llwybr mewn wyth rhan, pob un â’i chymeriad ei hun. O’r gogledd-ddwyrain, dyma nhw: Arfordir "
        "Gogledd Cymru ac Aber Dyfrdwy, 81 milltir; Ynys Môn, 135 milltir; arfordir Llŷn ac Eryri, 167 milltir; "
        "Ceredigion, 75 milltir; Llwybr Arfordir Penfro, 182 milltir; Sir Gaerfyrddin, 68 milltir; Gŵyr a Bae Abertawe, "
        "69 milltir; ac Arfordir De Cymru ac Aber Hafren, 97 milltir.[[cite:f5b-wcp-about]]",
        "Mae’r man hanner ffordd swyddogol yng Ngheinewydd yng Ngheredigion, lle mae cerflun ar y lawnt uwchben yr harbwr "
        "yn dymuno pob lwc i deithwyr ar weddill eu taith. Mae gweithiau celf yn nodi gogledd, canol a de’r llwybr, ac "
        "mae dwy garreg hir fawr yn dwyn llinellau bendith a ysgrifennwyd ar gyfer ei ddegfed pen-blwydd. Ym Mhenfro’n "
        "unig mae’r llwybr yn codi a disgyn tua 35,000 troedfedd, cyn uched ag Everest.[[cite:f5b-wcp-about]]",
        "## Y gragen a’r ddraig",
        "Ar hyd y ffordd i gyd, mae cerddwyr yn dilyn un arwydd: disg melyn a glas yn dangos cragen â chynffon draig, "
        "gyda’r enwau Llwybr Arfordir Cymru a Wales Coast Path ar bob un. Mae fersiwn coch yn nodi ffordd arall, megis "
        "llwybr i’w gymryd ar benllanw. Wrth ei ochr efallai y bydd arwydd lleol hefyd: môr-wennol ym Môn, yr aderyn môr "
        "sy’n gwneud ei gartref ar yr ynys, arwydd yr arfordir yng Ngheredigion, neu fesen y Llwybrau Cenedlaethol ym "
        "Mhenfro.[[cite:f5b-wcp-about]]",
        "Mae’r llwybr am ddim ac ar agor drwy’r flwyddyn, a phan fo’n rhaid cau darn mae ffordd arall o’i gwmpas bob "
        "amser. Cyfoeth Naturiol Cymru sy’n gofalu amdano, gan weithio gydag un ar bymtheg o gynghorau arfordirol a dau "
        "barc cenedlaethol, gyda swyddogion llwybr ar bob rhan o’r glannau, a daw’r arian i’w gynnal gan Lywodraeth "
        "Cymru.[[cite:f5b-wcp-about]]",
        "## Cerdded o amgylch cenedl",
        "Mae llwybr yr arfordir hefyd yn fan cyfarfod i lwybrau hir Cymru. Ym Machynlleth mae’n cwrdd â Llwybr Glyndŵr, "
        "sy’n croesi canolbarth Cymru am 135 milltir yn ôl traed Owain Glyndŵr, Tywysog "
        "Cymru;[[cite:f5b-wcp-about,g02-nt-glyndwrsway]] ym Mhrestatyn a Chas-gwent mae’n cwrdd â Llwybr Clawdd Offa, a "
        "agorwyd yn haf 1971;[[cite:g11-nt-offa]] a gall y dewr gychwyn ar Ffordd Cambria, taith galed o fôr i fôr, o "
        "Gaerdydd i Gonwy.[[cite:f5b-wcp-about]]",
        "Yn 2013 enillodd y llwybr Gwpan Jiwbilî Arian y Sefydliad Cynllunio Trefol Brenhinol, ac yn 2020 rhoddodd Lonely "
        "Planet ef ymhlith pum cant o brofiadau teithio i roi cynnig arnynt. Felly mae’r daith a agorwyd ar 5 Mai 2012 "
        "wedi cadw’i haddewid: mae Cymru’n un o ychydig wledydd yn y byd lle gall rhywun ddilyn ei glannau o un pen i’r "
        "llall, a chyda Llwybr Clawdd Offa, gerdded yr holl ffordd o amgylch y genedl.[[cite:f5b-wcp-about]]",
    ],
)


# ---------------------------------------------------------------- Llanfairpwll
ADD["place:llanfairpwll"] = dict(
    en=[
        "## A parish of quarries and chapels",
        "Before the tailor’s long name ever went up on the station, Llanfairpwll was a small parish on the Menai shore. "
        "When Samuel Lewis described it in 1849 it had 617 people (from the census of 1841) on 745 acres. They worked partly on the land and partly "
        "in large quarries of a hard, fine-grained schist, which was shipped from a good wharf on the "
        "strait.[[cite:t3a-lewis-llanfairpwll]]",
        "The village had chapels of the Calvinistic Methodists, the Wesleyan Methodists and the Independents, each with "
        "its own Sunday school, and old charity money had built eight homes with gardens where poor families lived free "
        "of rent. The church of Mary was small, 51 feet long inside, with a bell-turret at its west end, and its nave "
        "was thought to have been added to an older church of chancel and apse.[[cite:t3a-lewis-llanfairpwll]]",
        "## The Britannia Bridge",
        "Then came the railway, and the greatest work of engineering the village had ever seen. The Act for the bridge "
        "was passed on 30 June 1845, with Robert Stephenson as chief engineer, and work began in 1846 a little way along "
        "the shore.[[cite:tm5-btphg-bridge,g23-coflein-britannia]] His answer to the strait was a pair of great iron "
        "tubes for the trains to run through. The first tube was floated out one evening in June 1849 and was nearly "
        "swept away by wind and tide; about six hundred men worked the floating, many of them sailors from "
        "Liverpool.[[cite:tm5-btphg-bridge]] On 5 March 1850 Stephenson drove in the last rivet, which is painted white "
        "to this day.[[cite:tm5-btphg-bridge,tm5-victorianweb]]",
        "Four great lions of Penmon limestone, carved by John Thomas, guard the two ends of the bridge, each more than "
        "25 feet long.[[cite:g32-cadw-lion-n]] A rhyme by John Evans of Menai Bridge, Y Bardd Cocos, still makes "
        "children laugh: ‘Pedwar llew tew / Heb ddim blew / Dau ’ochr yma / A dau ’ochr drew’, four fat lions without "
        "any hair, two on this side and two over there. Since the rebuilding they sit too low to be seen by drivers crossing the bridge; travellers on the trains still pass them, and the two on the Anglesey side can be reached by the coastal path.[[cite:tm5-dp-lions]]",
        "## The bridge builders’ village",
        "The men who built the bridge lived close by, on both sides of the strait, in a community that took the bridge’s "
        "own name. Couples married there and children were born there, and in 1849 one worker had his baby daughter "
        "christened on the Britannia Rock itself, with the names Britannia Ann Stephenson. Outside St Mary’s Church in "
        "Llanfairpwll a memorial remembers those who died building it, among them Richard Edwards of Llandysilio, who "
        "was blown from the scaffolding at the Anglesey end in February 1848.[[cite:tm5-hp-builders]]",
        "## Fire on the strait",
        "The bridge served the island for a hundred and twenty years. Then, on the evening of 23 May 1970, the timber "
        "linings of the tubes caught fire, and the heat bent the great spans. For a while Llanfairpwll became the "
        "gateway to Môn again: its station, closed in 1966, was reopened on 29 May 1970, and passengers came by road "
        "from Bangor to catch their trains there.[[cite:tm5-btphg-fire]]",
        "The bridge was rebuilt on steel arches, and trains ran through to Holyhead again from January 1972; since 1980 "
        "a road deck above the railway has carried the A55.[[cite:tm5-btphg-fire,g23-coflein-britannia]] So the "
        "village of the white hazel kept its place beside the line, and the long name made up for its station in 1869 "
        "still brings the visitors the tailor hoped for.[[cite:fin3-dp-llanfair]]",
    ],
    cy=[
        "## Plwyf o chwareli a chapeli",
        "Cyn i enw hir y teiliwr fynd i fyny ar yr orsaf erioed, plwyf bach ar lan y Fenai oedd Llanfairpwll. Pan "
        "ddisgrifiodd Samuel Lewis ef yn 1849 roedd ynddo 617 o bobl (yn ôl cyfrifiad 1841) ar 745 erw. Gweithient yn rhannol ar y tir ac yn "
        "rhannol mewn chwareli mawr o sgist caled, mân, a gludid o lanfa dda ar y "
        "culfor.[[cite:t3a-lewis-llanfairpwll]]",
        "Roedd gan y pentref gapeli’r Methodistiaid Calfinaidd, y Wesleaid a’r Annibynwyr, pob un â’i ysgol Sul ei hun, "
        "ac roedd hen arian elusen wedi codi wyth cartref â gerddi lle’r oedd teuluoedd tlawd yn byw heb dalu rhent. "
        "Eglwys fach oedd eglwys Fair, 51 troedfedd o hyd y tu mewn, gyda chlochdy bach ar ei thalcen gorllewinol, a "
        "chredid bod ei chorff wedi’i ychwanegu at eglwys hŷn o gangell ac apse.[[cite:t3a-lewis-llanfairpwll]]",
        "## Pont Britannia",
        "Yna daeth y rheilffordd, a’r gwaith peirianneg mwyaf a welodd y pentref erioed. Pasiwyd y Ddeddf ar gyfer y bont "
        "ar 30 Mehefin 1845, gyda Robert Stephenson yn brif beiriannydd, a dechreuodd y gwaith yn 1846 ychydig ymhellach "
        "ar hyd y lan.[[cite:tm5-btphg-bridge,g23-coflein-britannia]] Ei ateb i’r culfor oedd pâr o diwbiau haearn mawr "
        "i’r trenau redeg drwyddynt. Arnofiwyd y tiwb cyntaf allan un noson ym mis Mehefin 1849, a bu bron i’r gwynt a’r "
        "llanw ei ysgubo ymaith; gweithiodd tua chwe chant o ddynion ar yr arnofio, llawer ohonynt yn forwyr o "
        "Lerpwl.[[cite:tm5-btphg-bridge]] Ar 5 Mawrth 1850 gyrrodd Stephenson y rhybed olaf i mewn, ac mae wedi’i baentio’n "
        "wyn hyd heddiw.[[cite:tm5-btphg-bridge,tm5-victorianweb]]",
        "Mae pedwar llew mawr o garreg galch Penmon, a gerfiwyd gan John Thomas, yn gwarchod dau ben y bont, pob un yn fwy "
        "na 25 troedfedd o hyd.[[cite:g32-cadw-lion-n]] Mae rhigwm gan John Evans o Borthaethwy, Y Bardd Cocos, yn dal i "
        "wneud i blant chwerthin: ‘Pedwar llew tew / Heb ddim blew / Dau ’ochr yma / A dau ’ochr drew’. Ers yr ailadeiladu maent yn rhy isel i yrwyr sy’n croesi’r bont eu gweld; mae teithwyr ar y trenau yn dal i fynd heibio iddynt, a gellir cyrraedd y ddau ar ochr Môn ar hyd llwybr yr arfordir.[[cite:tm5-dp-lions]]",
        "## Pentref adeiladwyr y bont",
        "Roedd y dynion a adeiladodd y bont yn byw gerllaw, ar ddwy ochr y culfor, mewn cymuned a gymerodd enw’r bont ei "
        "hun. Priododd parau yno a ganwyd plant yno, ac yn 1849 cafodd un gweithiwr fedyddio’i ferch fach ar Graig "
        "Britannia ei hun, gyda’r enwau Britannia Ann Stephenson. Y tu allan i Eglwys y Santes Fair yn Llanfairpwll mae "
        "cofeb i’r rhai a fu farw wrth ei hadeiladu, yn eu plith Richard Edwards o Landysilio, a chwythwyd oddi ar y "
        "sgaffaldiau ym mhen Môn ym mis Chwefror 1848.[[cite:tm5-hp-builders]]",
        "## Tân ar y Fenai",
        "Bu’r bont yn gwasanaethu’r ynys am gant ac ugain o flynyddoedd. Yna, ar noson 23 Mai 1970, aeth leinin pren y "
        "tiwbiau ar dân, a phlygodd y gwres y rhychwantau mawr. Am gyfnod daeth Llanfairpwll yn borth i Fôn unwaith eto: "
        "ailagorwyd ei gorsaf, a gaewyd yn 1966, ar 29 Mai 1970, a deuai teithwyr ar y ffordd o Fangor i ddal eu trenau "
        "yno.[[cite:tm5-btphg-fire]]",
        "Ailadeiladwyd y bont ar fwâu dur, a rhedodd trenau drwodd i Gaergybi eto o fis Ionawr 1972; ers 1980 mae dec "
        "ffordd uwchben y rheilffordd wedi cario’r A55.[[cite:tm5-btphg-fire,g23-coflein-britannia]] Felly cadwodd "
        "pentref y gwyngyll ei le wrth y lein, ac mae’r enw hir a luniwyd ar gyfer ei orsaf yn 1869 yn dal i ddenu’r "
        "ymwelwyr y gobeithiai’r teiliwr amdanynt.[[cite:fin3-dp-llanfair]]",
    ],
)




# ---------------------------------------------------------------- Macsen
ADD["legend:macsen"] = dict(
    en=[
        "## The Dream on vellum",
        "The song Dafydd Iwan sings goes back, through many hands, to an old Welsh text. Breuddwyd Macsen Wledig, the "
        "Dream of Macsen Wledig, was copied by Welsh scribes for centuries. A fragment of it survives in Peniarth MS 16 "
        "at the National Library of Wales, among leaves written between the second half of the thirteenth century and "
        "the middle of the fifteenth.[[cite:nlw-pen16]]",
        "The great book in which the Dream was read for most of its life is the Red Book of Hergest, written about 1400, "
        "which holds a very great part of the Welsh writing of its day.[[cite:bk3b-evans-red]] From the Red Book Lady "
        "Charlotte Guest, working at Dowlais with Carnhuanawc and Tegid, made English versions of eleven medieval Welsh "
        "stories, and her Dream of Maxen Wledig is among them; the collected Mabinogion came out in "
        "1849.[[cite:pi-cguest-dwb,g37-macsen-guest]]",
        "## The chair of Macsen",
        "The Dream ties Macsen to places all over Wales. After the wedding, it says, Elen chose the highest fort in Arfon "
        "for her home, and then Caerleon and Carmarthen. One day the emperor went hunting from Carmarthen and came as far "
        "as the top of Brefi Fawr, and pitched his tent there, “and that encamping place is called Cadeir Maxen, even to "
        "this day”.[[cite:cf-guest]]",
        "Peter Bartrum, in his Welsh Classical Dictionary, saw real history in this. The Dream, he wrote, is woven round "
        "the tradition that Maximus married Elen, daughter of Eudaf, a prince of Arfon, and he saw no reason to doubt "
        "it. An old list of the twenty-four mightiest kings gives the couple three sons, Peblig, Custennin and Owain "
        "Finddu. There was a Capel Elen at Caernarfon and a Ffynnon Elen nearby, and old roads and tracks across Wales "
        "are still called Sarn Elen, Ffordd Elen or Llwybr Elen.[[cite:bk3-wcd-elen]]",
        "## Gold from London",
        "The Romans’ own record bears out his power. While Maximus ruled from Britain, the mint at London, which signed "
        "its coins AVG for Augusta, the Roman name of the city, came back to life for a short while and struck gold and "
        "silver under him.[[cite:cn-bho-london]]",
        "The Britons remembered his going, too. Gildas, the pupil of Illtud, writing in the sixth century, told of the "
        "men who crossed the sea with Maximus and never came home,[[cite:gildas-giles]] the same men who, in the Dream, "
        "followed Cynan to Armorica and made their homes there, so that “the men of Armorica are called "
        "Britons”.[[cite:g37-macsen-guest]]",
        "## Found at Caernarfon",
        "Nine hundred years after Macsen sailed, his name came back to the hill of Segontium. In 1283, as Edward I began "
        "his castle at Caernarfon, the chronicle called Flores Historiarum writes that the body of “Maximus, prince, "
        "father of the noble emperor Constantine” was found there, and that at the king’s command it was laid with "
        "honour in the church.[[cite:cn-flores-1283]] In later Welsh tradition Elen of the Hosts and Elen the mother of "
        "Constantine were often taken for one woman,[[cite:cn-wcd]] and the new castle was built with banded towers "
        "that recall the walls of Constantinople, a play on the Dream of Macsen Wledig.[[cite:lp-caernarfon-coflein]]",
        "So the Dream and the record meet at the mouth of the Seiont: the fort of Aber Saint where the emperor found "
        "Elen, the Roman fort of Segontium on the hill above, founded in AD 77, the church of their son Peblig among its "
        "ruins, and the roads of Elen running out from it across the land.[[cite:sl-cadw-segontium,bk3-lbs-peblig]]",
    ],
    cy=[
        "## Y Breuddwyd ar femrwn",
        "Mae’r gân a gân Dafydd Iwan yn mynd yn ôl, drwy lawer llaw, at hen destun Cymraeg. Copïwyd Breuddwyd Macsen "
        "Wledig gan ysgrifwyr Cymreig am ganrifoedd. Mae darn ohono wedi goroesi yn Llawysgrif Peniarth 16 yn Llyfrgell "
        "Genedlaethol Cymru, ymhlith dalennau a ysgrifennwyd rhwng ail hanner y drydedd ganrif ar ddeg a chanol y "
        "bymthegfed.[[cite:nlw-pen16]]",
        "Y llyfr mawr y darllenwyd y Breuddwyd ynddo am y rhan fwyaf o’i oes yw Llyfr Coch Hergest, a ysgrifennwyd tua "
        "1400, sy’n dal rhan fawr iawn o lên Gymraeg ei ddydd.[[cite:bk3b-evans-red]] O’r Llyfr Coch lluniodd yr "
        "Arglwyddes Charlotte Guest, gan weithio yn Nowlais gyda Charnhuanawc a Thegid, fersiynau Saesneg o un ar ddeg o "
        "storïau Cymraeg yr Oesoedd Canol, ac mae ei Dream of Maxen Wledig yn eu plith; daeth y Mabinogion cyflawn allan "
        "yn 1849.[[cite:pi-cguest-dwb,g37-macsen-guest]]",
        "## Cadair Facsen",
        "Mae’r Breuddwyd yn clymu Macsen wrth leoedd ledled Cymru. Wedi’r briodas, meddai, dewisodd Elen y gaer uchaf yn "
        "Arfon yn gartref iddi, ac yna Gaerllion a Chaerfyrddin. Un diwrnod aeth yr ymerawdwr i hela o Gaerfyrddin a dod "
        "hyd at ben Brefi Fawr, a chodi ei babell yno, “a gelwir y lle hwnnw Cadair Facsen hyd heddiw”.[[cite:cf-guest]]",
        "Gwelodd Peter Bartrum, yn ei Welsh Classical Dictionary, hanes go iawn yn hyn. Mae’r Breuddwyd, meddai, wedi’i "
        "weu o amgylch y traddodiad i Facsimus briodi Elen, merch Eudaf, tywysog yn Arfon, ac ni welai reswm i’w amau. "
        "Mae hen restr o’r pedwar brenin ar hugain cryfaf yn rhoi tri mab i’r ddau, Peblig, Custennin ac Owain Finddu. "
        "Roedd Capel Elen yng Nghaernarfon a Ffynnon Elen gerllaw, ac mae hen ffyrdd a llwybrau ar draws Cymru’n dal i "
        "gael eu galw’n Sarn Elen, Ffordd Elen neu Lwybr Elen.[[cite:bk3-wcd-elen]]",
        "## Aur o Lundain",
        "Mae cofnod y Rhufeiniaid eu hunain yn tystio i’w rym. Tra oedd Macsimus yn teyrnasu o Brydain, daeth bathdy "
        "Llundain, a nodai ei ddarnau arian ag AVG am Augusta, enw Rhufeinig y ddinas, yn fyw eto am ychydig a bathu aur "
        "ac arian dano.[[cite:cn-bho-london]]",
        "Cofiai’r Brythoniaid ei ymadawiad hefyd. Soniodd Gildas, disgybl Illtud, yn ysgrifennu yn y chweched ganrif, am "
        "y gwŷr a groesodd y môr gyda Macsimus ac na ddaethant adref byth,[[cite:gildas-giles]] yr un gwŷr ag a "
        "ddilynodd Gynan i Lydaw yn y Breuddwyd a gwneud eu cartrefi yno, fel “y gelwir gwŷr Llydaw yn "
        "Frythoniaid”.[[cite:g37-macsen-guest]]",
        "## Ei gael yng Nghaernarfon",
        "Naw can mlynedd wedi i Facsen hwylio, daeth ei enw’n ôl i fryn Segontium. Yn 1283, wrth i Edward I ddechrau ei "
        "gastell yng Nghaernarfon, mae’r cronicl Flores Historiarum yn adrodd i gorff “Macsimus, tywysog, tad yr "
        "ymerawdwr urddasol Cystennin” gael ei ganfod yno, ac iddo, ar orchymyn y brenin, gael ei osod gydag anrhydedd "
        "yn yr eglwys.[[cite:cn-flores-1283]] Yn y traddodiad Cymreig diweddarach cymerid Elen Luyddog ac Elen mam "
        "Cystennin yn aml am yr un wraig,[[cite:cn-wcd]] a chodwyd y castell newydd â thyrau rhesog sy’n atgoffa rhywun "
        "o furiau Caergystennin, chwarae ar Freuddwyd Macsen Wledig.[[cite:lp-caernarfon-coflein]]",
        "Felly mae’r Breuddwyd a’r cofnod yn cwrdd wrth aber Seiont: caer Aber Saint lle cafodd yr ymerawdwr Elen, y "
        "gaer Rufeinig ar y bryn uwchben, Segontium, a sefydlwyd yn 77 OC, eglwys eu mab Peblig ymhlith ei hadfeilion, "
        "a ffyrdd Elen yn rhedeg allan ohoni ar draws y wlad.[[cite:sl-cadw-segontium,bk3-lbs-peblig]]",
    ],
)


# ---------------------------------------------------------------- Cetill
ADD["battle:cetill844"] = dict(
    en=[
        "## Rhodri and the Northmen",
        "That strength was soon tested. In 853, the Welsh Annals say, Môn was laid waste by the “black gentiles”, the "
        "Danes from Ireland.[[cite:ki-ac,b3b-wcd-rhodri]] Three years later Rhodri struck back: in 856 he killed their "
        "leader, Horm.[[cite:b3b-wcd-rhodri]]",
        "News of Rhodri’s victory over Horm seems to have travelled far. The Irish scholar Sedulius Scottus wrote a poem of praise to "
        "a king Roricus, perhaps Rhodri, who had set up a Christian altar to hold the relics of the saints, and another "
        "poem, perhaps also to him, celebrates a victory over the Northmen, perhaps that of 856.[[cite:b3b-wcd-rhodri]] "
        "The Dictionary of Welsh Biography finds in these years the evidence of bold and vigorous leadership, at a time "
        "when the Danes were a grave threat to all of Wales.[[cite:pk-rhodri-dwb]]",
        "## A son of Manaw",
        "The scholars who wrote of Rhodri were following an old road. His father’s court had welcomed travellers from "
        "Ireland, and Rhodri himself seems to have been born in the Isle of Man, the land his father came from: when the "
        "Annals of Ulster record his death, they add a verse calling him “Ruaidri of Manann, gem of "
        "delight”.[[cite:b3b-wcd-rhodri,b3b-wcd-merfyn]]",
        "An old triad remembers how his family came to the throne. It tells of the three times that the lordship of "
        "Gwynedd came “by the distaff”, through a woman, and the third was through Esyllt, daughter of Cynan "
        "Dindaethwy, wife of Merfyn Frych and mother of Rhodri Mawr.[[cite:b3b-wcd-merfyn]] Rhodri’s mother Nest came "
        "of the royal house of Powys, so that in him the inheritance of two old royal lines came "
        "together.[[cite:pk-rhodri-dwb]]",
        "## The book that keeps Cetill",
        "Everything known about the battle of Cetill comes from a few words in one old book. The Welsh Annals are the "
        "oldest Welsh annals there are, and they survive in only one manuscript, Harleian MS 3859, together with the "
        "Welsh pedigrees that follow them.[[cite:bk3b-phillimore]] The annals and the pedigrees were put together at "
        "the same time, very likely by the same person, and finished in 954 or 955, after the death of Rhodri ab Hywel "
        "Dda. Their many mentions of St Davids and its bishops show that they were made there.[[cite:bk3b-phillimore]]",
        "The copy that survives was made more than a century later, by a scribe who did not know Welsh. Copying "
        "faithfully what he could not read, he kept word forms much older than his own day, and so the Welsh words in "
        "the annals, like gueith, still wear the spelling of an earlier age.[[cite:bk3b-phillimore]]",
        "## Printed for the nation",
        "In the nineteenth century the annals came into print. John Williams, Ab Ithel, rector of Llanymawddwy, a priest "
        "of wholehearted patriotism who also organised the great Llangollen Eisteddfod of 1858, edited Annales Cambriae "
        "and Brut y Tywysogion for the government in 1860.[[cite:ei-dwb-abithel]] The editions of 1848 and 1860 set the "
        "old annals beside two much later chronicles, and in 1888 Egerton Phillimore printed the Harleian text on its "
        "own, in Y Cymmrodor.[[cite:bk3b-phillimore]]",
        "So the four words for 844, Merfyn dies, the battle of Cetill, have come down across eleven centuries: from a "
        "writer at St Davids, through a copyist who could not read them, to the printed page. They are few, but they "
        "mark the year when the house of Merfyn passed to Rhodri, who would make it great.[[cite:b3b-wcd-merfyn,pk-rhodri-dwb]]",
    ],
    cy=[
        "## Rhodri a’r Gwŷr o’r Gogledd",
        "Profwyd y nerth hwnnw’n fuan. Yn 853, medd Annales Cambriae, anrheithiwyd Môn gan y “cenhedloedd duon”, y "
        "Daniaid o Iwerddon.[[cite:ki-ac,b3b-wcd-rhodri]] Dair blynedd yn ddiweddarach tarodd Rhodri’n ôl: yn 856 lladdodd "
        "eu harweinydd, Horm.[[cite:b3b-wcd-rhodri]]",
        "Mae’n debyg i’r newydd am fuddugoliaeth Rhodri ar Horm deithio ymhell. Ysgrifennodd yr ysgolhaig Gwyddelig Sedulius "
        "Scottus gerdd o fawl i frenin o’r enw Roricus, Rhodri efallai, a oedd wedi codi allor Gristnogol i ddal "
        "creiriau’r saint, ac mae cerdd arall, iddo ef hefyd efallai, yn dathlu buddugoliaeth dros y Gwŷr o’r Gogledd, "
        "un 856 efallai.[[cite:b3b-wcd-rhodri]] Mae’r Bywgraffiadur yn gweld yn y blynyddoedd hyn dystiolaeth o "
        "arweinyddiaeth feiddgar ac egnïol, ar adeg pan oedd y Daniaid yn fygythiad difrifol i Gymru "
        "gyfan.[[cite:pk-rhodri-dwb]]",
        "## Mab o Fanaw",
        "Roedd yr ysgolheigion a ysgrifennodd am Rodri yn dilyn hen ffordd. Roedd llys ei dad wedi croesawu teithwyr o "
        "Iwerddon, ac mae’n debyg i Rodri ei hun gael ei eni ar Ynys Manaw, gwlad ei dad: pan gofnoda Annalau Ulster ei "
        "farwolaeth, maent yn ychwanegu pennill sy’n ei alw’n “Ruaidri o Fanaw, gem hyfrydwch”.[[cite:b3b-wcd-rhodri,b3b-wcd-merfyn]]",
        "Mae hen driawd yn cofio sut y daeth ei deulu i’r orsedd. Mae’n sôn am y tair gwaith y daeth arglwyddiaeth "
        "Gwynedd “drwy’r cogail”, drwy wraig, a’r drydedd oedd drwy Esyllt ferch Cynan Dindaethwy, gwraig Merfyn Frych a "
        "mam Rhodri Mawr.[[cite:b3b-wcd-merfyn]] Mae’r Bywgraffiadur yn enwi mam Rhodri fel Nest, o dŷ brenhinol Powys, fel bod etifeddiaeth dwy "
        "hen linach frenhinol wedi dod ynghyd ynddo ef.[[cite:pk-rhodri-dwb]]",
        "## Y llyfr sy’n cadw Cetill",
        "Daw popeth a wyddys am frwydr Cetill o ychydig eiriau mewn un hen lyfr. Annales Cambriae yw’r croniclau "
        "blwyddyn-wrth-flwyddyn Cymreig hynaf sydd ar gael, ac maent wedi goroesi mewn un llawysgrif yn unig, Harleian "
        "3859, ynghyd â’r achau Cymreig sy’n eu dilyn.[[cite:bk3b-phillimore]] Lluniwyd yr annalau a’r achau yr un pryd, "
        "gan yr un person yn ôl pob tebyg, a’u gorffen yn 954 neu 955, wedi marw Rhodri ab Hywel Dda. Mae’r sôn mynych am "
        "Dyddewi a’i hesgobion yn dangos mai yno y’u gwnaed.[[cite:bk3b-phillimore]]",
        "Gwnaed y copi sydd wedi goroesi fwy na chanrif yn ddiweddarach, gan ysgrifydd nad oedd yn gwybod Cymraeg. Wrth "
        "gopïo’n ffyddlon yr hyn na allai ei ddarllen, cadwodd ffurfiau geiriau llawer hŷn na’i oes ei hun, ac felly mae "
        "geiriau Cymraeg yr annalau, fel gueith, yn dal i wisgo sillafiad oes gynharach.[[cite:bk3b-phillimore]]",
        "## Eu hargraffu i’r genedl",
        "Yn y bedwaredd ganrif ar bymtheg daeth yr annalau i brint. Golygodd John Williams, Ab Ithel, rheithor "
        "Llanymawddwy, offeiriad o wladgarwch llwyr a drefnodd hefyd Eisteddfod fawr Llangollen yn 1858, Annales "
        "Cambriae a Brut y Tywysogion i’r llywodraeth yn 1860.[[cite:ei-dwb-abithel]] Gosododd argraffiadau 1848 a 1860 "
        "yr hen annalau ochr yn ochr â dau gronicl llawer diweddarach, ac yn 1888 argraffodd Egerton Phillimore destun "
        "Harleian ar ei ben ei hun, yn Y Cymmrodor.[[cite:bk3b-phillimore]]",
        "Felly mae’r pedwar gair am 844, Merfyn yn marw, gwaith Cetill, wedi dod i lawr ar draws un ganrif ar ddeg: o "
        "ysgrifennwr yn Nhyddewi, drwy gopïydd na allai eu darllen, i’r dudalen brint. Ychydig ydynt, ond maent yn nodi’r "
        "flwyddyn yr aeth tŷ Merfyn i Rodri, a fyddai’n ei wneud yn fawr.[[cite:b3b-wcd-merfyn,pk-rhodri-dwb]]",
    ],
)


# ---------------------------------------------------------------- Bible
ADD["book:bible"] = dict(
    en=[
        "## The law behind the book",
        "Those copies stood in the churches because the law had asked for them. An Act of Parliament of 1563 said that "
        "English was not understood by most of the queen’s subjects in Wales, and ordered the bishops of Hereford, St "
        "Davids, St Asaph, Bangor and Llandaff to see the whole Bible translated into “the British or Welsh "
        "tongue”.[[cite:bk3-bowen-statutes]] It was to be ready by St David’s Day 1567.[[cite:tu-1588-nlw]] The "
        "parishioners were to pay half the cost of each book and the parson the other half, and until the translation "
        "was made, the articles of the faith, the Ten Commandments and the Litany were to be read in Welsh at least once "
        "a week.[[cite:bk3-bowen-statutes]]",
        "The Prayer Book came out on 6 May 1567 and the New Testament on 7 October, mostly the work of William "
        "Salesbury, with parts by Bishop Richard Davies and Thomas Huet.[[cite:lt-nlw-nt]] The Old Testament still waited "
        "for its translator.",
        "## Ten years at Llanrhaeadr",
        "William Morgan seems to have taken the huge task upon himself in about 1578,[[cite:tu-1588-nlw]] the year he "
        "became vicar of Llanrhaeadr-ym-Mochnant and Llanarmon. He was a busy parish priest, rector of Llanfyllin from "
        "1579 and parson of Pennant Melangell from 1588, and the records show him a conscientious one.[[cite:pt-morgan-dwb]] "
        "Llanrhaeadr takes its name from its waterfall, rhaeadr, and Mochnant is read by some as the swift brook and by "
        "others as the valley of swine.[[cite:t3b-morgan-llanrhaeadr]]",
        "He worked from the Hebrew and the Greek, and he could have had beside him the Latin Old Testament of Tremellius, "
        "printed in 1575.[[cite:pt-morgan-dwb]] Printing began in London towards the end of 1587, and the Bible appeared "
        "between September and 20 November 1588.[[cite:lt-dwb-morgan]]",
        "## A Bible in black letter",
        "The Bible of 1588 was a great folio, printed in black letter by the deputies of Christopher Barker, the Queen’s Printer, for reading aloud in church.[[cite:tu-1588-nlw]] "
        "Its Welsh joined the vigour and purity of the medieval masters to a new ease and range of "
        "expression.[[cite:lt-dwb-morgan]] The National Library of Wales calls it “the foundation stone on which modern "
        "Welsh literature has been based”, and, revised in 1620 and with some changes of spelling, it stayed in general "
        "use until the last years of the twentieth century.[[cite:tu-1588-nlw,lt-nlw-1588]]",
        "## Tŷ Mawr remembered",
        "Wales has never forgotten the house where Morgan was born. Tŷ Mawr, in the valley of the Wybrnant above "
        "Penmachno, is a two-storey house of flat stone slabs on massive boulder foundations, with great stone chimneys "
        "at either end of its slate roof, and old cruck timbers may survive from an earlier house on the "
        "site.[[cite:lp-tymawrw-coflein]] It was restored in 1888, three hundred years after the Bible, and again in 1987 "
        "and 1988, for its four hundredth year.[[cite:lp-tymawrw-coflein]]",
        "At St Asaph, where Morgan was bishop and where an original copy is still shown, the Translators’ Memorial "
        "honours the men who gave Wales its Bible, William Salesbury among them.[[cite:lt-hunter-salesbury]] From a law "
        "of 1563 to a vicarage in the Berwyn, and from a press in London to every parish church in the land, the book of "
        "1588 was the work of many hands, and of William Morgan’s above all.[[cite:lt-dwb-morgan]]",
    ],
    cy=[
        "## Y gyfraith y tu ôl i’r llyfr",
        "Safai’r copïau hynny yn yr eglwysi am fod y gyfraith wedi gofyn amdanynt. Dywedodd Deddf Seneddol 1563 nad oedd "
        "y rhan fwyaf o ddeiliaid y frenhines yng Nghymru’n deall Saesneg, a gorchmynnodd i esgobion Henffordd, "
        "Tyddewi, Llanelwy, Bangor a Llandaf sicrhau cyfieithu’r Beibl cyfan i’r “iaith Frytaneg neu "
        "Gymraeg”.[[cite:bk3-bowen-statutes]] Roedd i fod yn barod erbyn Gŵyl Dewi 1567.[[cite:tu-1588-nlw]] Roedd y "
        "plwyfolion i dalu hanner cost pob llyfr a’r person yr hanner arall, a hyd nes y gwneid y cyfieithiad roedd "
        "erthyglau’r ffydd, y Deg Gorchymyn a’r Litani i’w darllen yn Gymraeg o leiaf unwaith yr "
        "wythnos.[[cite:bk3-bowen-statutes]]",
        "Daeth y Llyfr Gweddi allan ar 6 Mai 1567 a’r Testament Newydd ar 7 Hydref, gwaith William Salesbury gan mwyaf, "
        "gyda rhannau gan yr Esgob Richard Davies a Thomas Huet.[[cite:lt-nlw-nt]] Roedd yr Hen Destament yn dal i aros "
        "am ei gyfieithydd.",
        "## Deng mlynedd yn Llanrhaeadr",
        "Mae’n ymddangos i William Morgan ymgymryd â’r dasg enfawr ei hun tua 1578,[[cite:tu-1588-nlw]] y flwyddyn y daeth "
        "yn ficer Llanrhaeadr-ym-Mochnant a Llanarmon. Roedd yn offeiriad plwyf prysur, yn rheithor Llanfyllin o 1579 ac "
        "yn berson Pennant Melangell o 1588, ac mae’r cofnodion yn ei ddangos yn un cydwybodol.[[cite:pt-morgan-dwb]] "
        "Mae Llanrhaeadr yn cael ei henw o’i rhaeadr, a darllenir Mochnant gan rai fel y nant gyflym a chan eraill fel "
        "cwm y moch.[[cite:t3b-morgan-llanrhaeadr]]",
        "Gweithiai o’r Hebraeg a’r Roeg, a gallai fod wedi cael Hen Destament Lladin Tremellius, a argraffwyd yn 1575, "
        "wrth ei ochr.[[cite:pt-morgan-dwb]] Dechreuwyd argraffu yn Llundain tua diwedd 1587, ac ymddangosodd y Beibl "
        "rhwng mis Medi a 20 Tachwedd 1588.[[cite:lt-dwb-morgan]]",
        "## Beibl mewn llythyren ddu",
        "Ffolio mawr oedd Beibl 1588, wedi’i argraffu mewn llythyren ddu gan ddirprwyon Christopher Barker, Argraffydd y Frenhines, i’w ddarllen yn uchel yn yr "
        "eglwys.[[cite:tu-1588-nlw]] Roedd ei Gymraeg yn uno grym a phurdeb meistri’r Oesoedd Canol â rhwyddineb ac ystod "
        "mynegiant newydd.[[cite:lt-dwb-morgan]] Mae Llyfrgell Genedlaethol Cymru yn ei alw’n “sylfaen y seiliwyd "
        "llenyddiaeth Gymraeg fodern arni”, ac, wedi’i ddiwygio yn 1620 a chyda rhai newidiadau sillafu, bu mewn "
        "defnydd cyffredinol tan flynyddoedd olaf yr ugeinfed ganrif.[[cite:tu-1588-nlw,lt-nlw-1588]]",
        "## Cofio Tŷ Mawr",
        "Nid yw Cymru erioed wedi anghofio’r tŷ lle ganed Morgan. Tŷ dau lawr yw Tŷ Mawr, yng nghwm Wybrnant uwchben "
        "Penmachno, o slabiau cerrig gwastad ar sylfeini o glogfeini enfawr, gyda simneiau cerrig mawr ar ddau ben ei do "
        "llechi, ac efallai fod hen gyplau nenfforch wedi goroesi o dŷ cynharach ar y safle.[[cite:lp-tymawrw-coflein]] "
        "Fe’i hadferwyd yn 1888, dri chan mlynedd wedi’r Beibl, ac eto yn 1987 a 1988, ar gyfer ei bedwar "
        "canmlwyddiant.[[cite:lp-tymawrw-coflein]]",
        "Yn Llanelwy, lle bu Morgan yn esgob a lle dangosir copi gwreiddiol o hyd, mae Cofeb y Cyfieithwyr yn anrhydeddu’r "
        "gwŷr a roddodd ei Beibl i Gymru, William Salesbury yn eu plith.[[cite:lt-hunter-salesbury]] O gyfraith 1563 i "
        "ficerdy yn y Berwyn, ac o wasg yn Llundain i bob eglwys blwyf yn y wlad, gwaith llawer llaw oedd llyfr 1588, a "
        "gwaith William Morgan yn anad neb.[[cite:lt-dwb-morgan]]",
    ],
)


# ---------------------------------------------------------------- World Cup
ADD["event:Back at the World Cup"] = dict(
    en=[
        "## The summer of 1958",
        "Bale’s team had ended a wait of sixty-four years, and the story of the last Welsh World Cup is part of theirs. "
        "In 1958 Wales were managed by Jimmy Murphy, who was also assistant to Matt Busby at Manchester "
        "United.[[cite:mx-faw-israel]] It was the only World Cup that all four nations of these islands reached "
        "together,[[cite:p3c-tft-1958]] and Wales came through a door that had opened late. Israel had qualified as the "
        "only team from Africa and Asia, but FIFA would not let them go to the finals without winning a match; Belgium "
        "were asked first and declined, and Wales took their place.[[cite:mx-faw-israel]]",
        "More than 55,000 watched the first leg in Ramat Gan, where goals by Ivor Allchurch and Dave Bowen won it "
        "2–0.[[cite:mx-faw-israel,p3c-tft-1958]] In the return at a packed Ninian Park, Israel’s goalkeeper Ya’akov "
        "Hodorov stopped nearly everything until Ivor Allchurch broke through in the 76th minute, and Cliff Jones added "
        "a second.[[cite:p3c-tft-1958]]",
        "## Sweden",
        "In Sweden Wales drew all three of their group games. Against Hungary, John Charles equalised in the 27th minute "
        "for 1–1; against Mexico, Ivor Allchurch scored in another 1–1 draw; and the hosts, Sweden, were held "
        "0–0.[[cite:mx-faw58]] In a play-off with Hungary at Solna, Lajos Tichy scored first, but Allchurch and Terry "
        "Medwin won it for Wales.[[cite:mx-faw58]]",
        "The quarter-final against Brazil was played at Gothenburg, and John Charles was ruled out of it. Wales held "
        "out until the 66th minute, when Pelé scored his first goal at a World Cup, and Brazil won 1–0. Murphy said "
        "afterwards: ‘With John Charles in the side we might have won.’[[cite:mx-faw58,p3c-tft-1958]] That quarter-final stayed the best World Cup Wales had ever had, and for sixty-four years their only one.[[cite:tx-wc-uefa]]",
        "## Iran and England",
        "Sixty-four years later Rob Page’s team took up where Murphy’s had left off. After the draw with the United "
        "States came Iran, at the same Ahmad bin Ali Stadium, and Iran won 2–0. Even so, when the last round of games "
        "began, all four teams in the group could still go through.[[cite:f5b-efa-wal-eng]]",
        "On 29 November 2022 Wales met England at the Ahmad bin Ali. It was 0–0 at half-time, but early in the second "
        "half Marcus Rashford and Phil Foden scored within a minute of each other, and Rashford added a third. England "
        "went on as group winners to play Senegal, and for Wales the journey ended in the group.[[cite:f5b-efa-wal-eng]]",
        "## Still here",
        "Results alone do not tell the story of Qatar. Wales had come back to the World Cup after sixty-four years, with "
        "a captain who had led them there and fans whose singing of Hen Wlad Fy Nhadau sent shivers through the "
        "stadium.[[cite:tb-wc22-week]] The players had chosen Yma o Hyd as the song of their World Cup,[[cite:g56-guardian-wales-wc2022]] "
        "and Dafydd Iwan had written it in 1982 to raise the spirits and to say “we are still here”.[[cite:g18-guardian-ymaohyd]] "
        "In Sweden in 1958 and in Qatar in 2022 alike, that was the message of the men who wore the red shirt of Wales.",
    ],
    cy=[
        "## Haf 1958",
        "Roedd tîm Bale wedi dod ag aros o drigain a phedair blynedd i ben, ac mae hanes Cwpan y Byd diwethaf Cymru yn "
        "rhan o’u hanes hwythau. Yn 1958 rheolwr Cymru oedd Jimmy Murphy, a oedd hefyd yn gynorthwyydd i Matt Busby ym "
        "Manchester United.[[cite:mx-faw-israel]] Dyma’r unig Gwpan y Byd a gyrhaeddodd pedair cenedl yr ynysoedd hyn "
        "gyda’i gilydd,[[cite:p3c-tft-1958]] a daeth Cymru drwy ddrws a agorodd yn hwyr. Roedd Israel wedi cyrraedd fel "
        "yr unig dîm o Affrica ac Asia, ond ni fynnai FIFA iddynt fynd i’r rowndiau terfynol heb ennill gêm; gofynnwyd i "
        "Wlad Belg yn gyntaf a gwrthododd, a chymerodd Cymru eu lle.[[cite:mx-faw-israel]]",
        "Gwyliodd mwy na 55,000 y cymal cyntaf yn Ramat Gan, lle enillodd goliau Ivor Allchurch a Dave Bowen y gêm "
        "2–0.[[cite:mx-faw-israel,p3c-tft-1958]] Yn yr ail gymal ar Barc Ninian dan ei sang, ataliodd gôl-geidwad Israel, "
        "Ya’akov Hodorov, bron bopeth nes i Ivor Allchurch dorri drwodd yn y 76ain munud, ac ychwanegodd Cliff Jones "
        "ail.[[cite:p3c-tft-1958]]",
        "## Sweden",
        "Yn Sweden cafodd Cymru gêm gyfartal yn y tair gêm grŵp. Yn erbyn Hwngari, unionodd John Charles y sgôr yn y 27ain "
        "munud am 1–1; yn erbyn Mecsico, sgoriodd Ivor Allchurch mewn gêm gyfartal 1–1 arall; a daliwyd y wlad a oedd yn "
        "cynnal, Sweden, yn ddi-sgôr.[[cite:mx-faw58]] Mewn gêm ail-chwarae yn erbyn Hwngari yn Solna, sgoriodd Lajos Tichy "
        "yn gyntaf, ond enillodd Allchurch a Terry Medwin hi i Gymru.[[cite:mx-faw58]]",
        "Chwaraewyd rownd yr wyth olaf yn erbyn Brasil yn Gothenburg, ac roedd John Charles allan ohoni. Daliodd Cymru eu "
        "tir tan y 66ain munud, pan sgoriodd Pelé ei gôl gyntaf mewn Cwpan y Byd, ac enillodd Brasil 1–0. Dywedodd Murphy "
        "wedyn: ‘Gyda John Charles yn y tîm efallai y byddem wedi ennill.’[[cite:mx-faw58,p3c-tft-1958]] Rownd yr wyth olaf honno oedd Cwpan y Byd gorau Cymru erioed, ac am drigain a phedair blynedd eu hunig un.[[cite:tx-wc-uefa]]",
        "## Iran a Lloegr",
        "Drigain a phedair blynedd yn ddiweddarach cododd tîm Rob Page lle gadawodd tîm Murphy. Wedi’r gêm gyfartal â’r "
        "Unol Daleithiau daeth Iran, yn yr un Stadiwm Ahmad bin Ali, ac enillodd Iran 2–0. Er hynny, pan ddechreuodd y "
        "rownd olaf o gemau, gallai’r pedwar tîm yn y grŵp fynd drwodd o hyd.[[cite:f5b-efa-wal-eng]]",
        "Ar 29 Tachwedd 2022 cyfarfu Cymru â Lloegr yn yr Ahmad bin Ali. Roedd hi’n 0–0 ar yr hanner, ond yn gynnar yn yr "
        "ail hanner sgoriodd Marcus Rashford a Phil Foden o fewn munud i’w gilydd, ac ychwanegodd Rashford drydedd. Aeth "
        "Lloegr ymlaen yn bencampwyr y grŵp i chwarae Senegal, ac i Gymru daeth y daith i ben yn y "
        "grŵp.[[cite:f5b-efa-wal-eng]]",
        "## Yma o hyd",
        "Nid y canlyniadau’n unig sy’n adrodd hanes Qatar. Roedd Cymru wedi dod yn ôl i Gwpan y Byd wedi trigain a "
        "phedair blynedd, gyda chapten a’u harweiniodd yno a chefnogwyr y gyrrodd eu canu ar Hen Wlad Fy Nhadau ias drwy’r "
        "stadiwm.[[cite:tb-wc22-week]] Roedd y chwaraewyr wedi dewis Yma o Hyd yn gân eu Cwpan y "
        "Byd,[[cite:g56-guardian-wales-wc2022]] ac roedd Dafydd Iwan wedi’i hysgrifennu yn 1982 i godi’r ysbryd ac i "
        "ddweud “rydyn ni yma o hyd”.[[cite:g18-guardian-ymaohyd]] Yn Sweden yn 1958 ac yn Qatar yn 2022 fel ei gilydd, dyna neges y dynion "
        "a wisgai grys coch Cymru.",
    ],
)


# ---------------------------------------------------------------- Stalling Down
ADD["battle:stalling"] = dict(
    en=[
        "## Coity holds out",
        "Iolo’s down looked out over a Vale that Owain’s war had not finished with. West of it stood Coity, the great "
        "castle of the Turbervilles, and in May 1404 Owain’s men attacked it.[[cite:k5-ogs-1404]] Its garrison held on "
        "into the next year with the utmost difficulty, while the English princes pushed slowly to relieve "
        "it.[[cite:b3h-brad-1404,b3h-brad-coity]]",
        "On 10 September 1405 King Henry began his fifth invasion of Wales. He came into Glamorgan, relieved Coity, the "
        "single castle he had come for, and turned back. Then the floods came, every river bank-high, and his carts were "
        "taken by Owain’s men or swept away.[[cite:b3h-brad-coity]] His army had to cross the Rhondda, a hive of "
        "fighting farmers fired with love for Glyndŵr, who answered to the cry ‘Cadwgan, whet thy "
        "battle-axe’.[[cite:b3h-brad-coity]]",
        "## The French at Milford",
        "That same summer Owain had found allies across the sea. About 140 ships came from Brest to Milford, carrying, "
        "by one count, 800 men-at-arms, 600 crossbowmen and 1,200 foot, and Owain met them with 10,000 "
        "Welshmen.[[cite:b3h-brad-woodbury]] The leading spirit of the French was the Sire de Hugueville, who had sold his own estate to pay for the venture, and his army was noted for its fine clothes. The town of Haverfordwest was taken, though its castle held, and then Carmarthen surrendered, and the joint army marched east through Glamorgan "
        "and Herefordshire into Worcestershire.[[cite:b3h-brad-woodbury]]",
        "On Woodbury Hill, an old British fort still called Owen’s Camp, they faced the king’s army for eight days, with "
        "skirmishing every day in the valley between. ‘Never had Glyndwr penetrated so far into Saxon territory,’ wrote "
        "Bradley. When food ran short the allies drew back, and as the king followed, Owain’s men took eighteen "
        "wagon-loads of his provisions. By the start of October Owain and the French had most of Wales to themselves "
        "for the winter, and some seventeen hundred of the French stayed on with him.[[cite:b3h-brad-woodbury]]",
        "## The stranger at Coity",
        "The same Iolo manuscripts that keep the memory of Bryn Owain also keep a gentler story of those years. Coity "
        "had passed to Sir Laurence Berkrolles of St Athan, heir of the Turbervilles through his mother. In a lull of the "
        "war, about 1406, a stranger came to the castle and asked in French for a night’s lodging. He stayed four days "
        "and three nights, while Sir Laurence’s men rode out hunting for Owain. When he left he gave his host his hand, "
        "named himself as Owain Glyndŵr, thanked him for his kindness, and swore never to take revenge for what had been "
        "meant against him.[[cite:b3h-brad-coity]]",
        "So the Vale remembered Owain in two ways: as the leader whose men won the long fight on the down above "
        "Cowbridge, and as the guest who walked unknown among his enemies and left them in peace. Both memories were "
        "kept in Glamorgan, and both were gathered by Iolo, the stonemason of Llancarfan, within sight of the down where "
        "he later held the first Gorsedd in Wales.[[cite:g08-pcw-iolo]]",
    ],
    cy=[
        "## Coety’n dal ei dir",
        "Edrychai bryn Iolo dros Fro nad oedd rhyfel Owain wedi gorffen â hi. I’r gorllewin safai Coety, castell mawr y "
        "Turbervilles, ac ym mis Mai 1404 ymosododd gwŷr Owain arno.[[cite:k5-ogs-1404]] Daliodd ei amddiffynwyr eu "
        "gafael i’r flwyddyn wedyn gyda’r anhawster mwyaf, tra gwthiai tywysogion Lloegr yn araf i’w "
        "achub.[[cite:b3h-brad-1404,b3h-brad-coity]]",
        "Ar 10 Medi 1405 dechreuodd y Brenin Harri ei bumed ymosodiad ar Gymru. Daeth i Forgannwg, achub Coety, yr unig "
        "gastell y daethai amdano, a throi’n ôl. Yna daeth y llifogydd, pob afon at ymyl ei glannau, a chipiwyd ei "
        "droliau gan wŷr Owain neu eu hysgubo ymaith.[[cite:b3h-brad-coity]] Bu’n rhaid i’w fyddin groesi’r Rhondda, "
        "cwch gwenyn o ffermwyr ymladdgar ar dân dros Glyndŵr, a atebai’r waedd ‘Cadwgan, hoga dy "
        "fwyell’.[[cite:b3h-brad-coity]]",
        "## Y Ffrancwyr yn Aberdaugleddau",
        "Yr un haf roedd Owain wedi cael cynghreiriaid dros y môr. Daeth tua 140 o longau o Brest i Aberdaugleddau, yn "
        "cario, yn ôl un cyfrif, 800 o wŷr arfog, 600 o fwasaethwyr a 1,200 o wŷr traed, a daeth Owain i’w cyfarfod â "
        "10,000 o Gymry.[[cite:b3h-brad-woodbury]] Prif ysbryd y Ffrancwyr oedd y Sire de Hugueville, a oedd wedi gwerthu ei ystad ei hun i dalu am y fenter, ac roedd ei fyddin yn enwog am ei gwisgoedd gwych. Cipiwyd tref Hwlffordd, er i’r castell ddal, ac yna ildiodd Caerfyrddin, a gorymdeithiodd y fyddin unedig tua’r dwyrain "
        "drwy Forgannwg a Henffordd i swydd Gaerwrangon.[[cite:b3h-brad-woodbury]]",
        "Ar Fryn Woodbury, hen gaer Frythonig a elwir o hyd yn Wersyll Owain, wynebasant fyddin y brenin am wyth "
        "diwrnod, gydag ysgarmesoedd bob dydd yn y dyffryn rhyngddynt. ‘Ni threiddiodd Glyndŵr erioed mor bell i dir y "
        "Saeson,’ ysgrifennodd Bradley. Pan aeth bwyd yn brin ciliodd y cynghreiriaid, ac wrth i’r brenin eu dilyn "
        "cipiodd gwŷr Owain ddeunaw llwyth wagen o’i luniaeth. Erbyn dechrau Hydref roedd Owain a’r Ffrancwyr â’r rhan "
        "fwyaf o Gymru iddynt eu hunain dros y gaeaf, ac arhosodd tua mil a saith cant o’r Ffrancwyr gydag ef.[[cite:b3h-brad-woodbury]]",
        "## Y dieithryn yng Nghoety",
        "Mae’r un llawysgrifau Iolo sy’n cadw cof Bryn Owain hefyd yn cadw stori dynerach o’r blynyddoedd hynny. Roedd "
        "Coety wedi mynd i Syr Laurence Berkrolles o Sain Tathan, etifedd y Turbervilles drwy ei fam. Mewn seibiant yn "
        "y rhyfel, tua 1406, daeth dieithryn i’r castell a gofyn yn Ffrangeg am lety dros nos. Arhosodd bedwar diwrnod a "
        "thair noson, tra marchogai gwŷr Syr Laurence allan i chwilio am Owain. Wrth ymadael rhoddodd ei law i’w "
        "letywr, dweud mai Owain Glyndŵr ydoedd, diolch iddo am ei garedigrwydd, a thyngu na fyddai byth yn dial am yr "
        "hyn a fwriadwyd yn ei erbyn.[[cite:b3h-brad-coity]]",
        "Felly cofiai’r Fro am Owain mewn dwy ffordd: fel yr arweinydd yr enillodd ei wŷr yr ymladd hir ar y bryn uwchben "
        "y Bont-faen, ac fel y gwestai a gerddodd heb ei adnabod ymhlith ei elynion a’u gadael mewn heddwch. Cadwyd y "
        "ddau gof ym Morgannwg, a chasglwyd y ddau gan Iolo, saer maen Llancarfan, o fewn golwg i’r bryn lle cynhaliodd "
        "yn ddiweddarach yr Orsedd gyntaf yng Nghymru.[[cite:g08-pcw-iolo]]",
    ],
)


# ---------------------------------------------------------------- Llanelli riots
ADD["event:The Llanelli riots"] = dict(
    en=[
        "## Tinopolis",
        "Those who walk to 6 High Street each year are remembering a working town, and to understand why so many came "
        "out to stand by the railwaymen in 1911 it helps to know it. Llanelli was called “Tinopolis”, and south Wales led "
        "the British tinplate trade. The first tinplate works in south Wales had opened at Pontypool in 1720 and at "
        "Kidwelly in 1737, and at the height of the trade there were 91 works in Carmarthenshire "
        "alone.[[cite:ib-llanellich]]",
        "Works like the Yspitty, opened in 1869 with ten rolling mills, filled the town, and women worked in them as well "
        "as men, sorting, cleaning, polishing and pickling the plates.[[cite:ib-llanellich]] These were proud and skilled trades, passed from parent to child. The tinplate men knew hard "
        "times: under the American McKinley tariffs about ten thousand tinplate workers were out of work by the autumn "
        "of 1892.[[cite:ib-llanellich]] The trade has never left the town: the Trostre works still makes about 400,000 tonnes a year of tin, chrome and polymer coated steel for packaging.[[cite:g03-tata-trostre]] So when the railwaymen held up the trains in August 1911, the tinplate workers "
        "and colliers of the town came to join them, Jac John among them.[[cite:k8-hist-uk-llan,g22-bbc-llanelli]]",
        "## Llanelli in the Commons",
        "Three days after the shooting, on 22 August 1911, the House of Commons debated the use of soldiers in the "
        "strike. Keir Hardie, member for Merthyr Tydfil, spoke up for the Llanelli men. They had not shot the driver of "
        "the train, he said, nor stoned it: “They went and sat down upon the rails. There has been no finer example of "
        "heroism in British history than these men placing their lives in peril in order to advance the "
        "cause.”[[cite:f5b-hansard-1911]]",
        "He reminded the House that two innocent people had been shot at Llanelli.[[cite:f5b-hansard-1911]] Those two "
        "were Jac John, the young tinplate worker and rugby player of the Oriental Stars, and Leonard Worsell, who had "
        "only stepped out of his house to see what the noise was.[[cite:k8-hist-uk-llan]]",
        "## A town that found its voice",
        "The town that stood by its workers in 1911 later sent one of the great champions of working people to "
        "Parliament. In March 1936 Llanelli elected Jim Griffiths, the son of a colliery blacksmith from Betws, who had "
        "gone to work underground at thirteen. He sat for Llanelli until 1970, and in 1945 his majority was more than "
        "34,000, the second highest in Britain.[[cite:pm-jgri-dwb]]",
        "As Minister of National Insurance from 1945, working with Aneurin Bevan, he helped lay the foundations of the "
        "welfare state, with family allowances in 1946, the National Insurance Act of the same year and the Industrial "
        "Injuries Act of 1948, and in October 1964 he became the first Secretary of State for Wales.[[cite:pm-jgri-dwb]] "
        "Jac John and Leonard Worsell did not live to see that day, but Llanelli has kept their names, at Union Bridge "
        "and at their graves, ever since.[[cite:k8-llanch-1911,k8-nia-1911]]",
    ],
    cy=[
        "## Tinopolis",
        "Mae’r rhai sy’n cerdded at 6 Stryd Fawr bob blwyddyn yn cofio tref waith, ac i ddeall pam y daeth cynifer allan "
        "i sefyll gyda gwŷr y rheilffordd yn 1911 mae’n help ei hadnabod. Galwyd Llanelli yn “Tinopolis”, ac roedd y de "
        "ar flaen masnach alcam Prydain. Roedd y gweithfeydd alcam cyntaf yn y de wedi agor ym Mhont-y-pŵl yn 1720 ac yng "
        "Nghydweli yn 1737, ac ar anterth y fasnach roedd 91 o weithfeydd yn Sir Gaerfyrddin yn "
        "unig.[[cite:ib-llanellich]]",
        "Llenwid y dref gan weithfeydd fel yr Yspitty, a agorodd yn 1869 gyda deg melin rolio, ac roedd menywod yn gweithio "
        "ynddynt yn ogystal â dynion, yn didoli, glanhau, caboli a phiclo’r platiau.[[cite:ib-llanellich]] Crefftau balch a medrus oedd y rhain, a basiwyd o riant i blentyn. Gwyddai’r "
        "gweithwyr alcam am amseroedd caled: dan dollau McKinley America roedd tua deng mil o weithwyr alcam heb waith "
        "erbyn hydref 1892.[[cite:ib-llanellich]] Nid yw’r fasnach erioed wedi gadael y dref: mae gwaith Trostre’n dal i wneud tua 400,000 tunnell y flwyddyn o ddur wedi’i orchuddio ag alcam, crôm a pholymer ar gyfer pecynnu.[[cite:g03-tata-trostre]] Felly pan ataliodd gwŷr y rheilffordd y trenau ym mis Awst 1911, daeth "
        "gweithwyr alcam a glowyr y dref i ymuno â hwy, Jac John yn eu plith.[[cite:k8-hist-uk-llan,g22-bbc-llanelli]]",
        "## Llanelli yn Nhŷ’r Cyffredin",
        "Dridiau wedi’r saethu, ar 22 Awst 1911, bu Tŷ’r Cyffredin yn trafod defnyddio milwyr yn y streic. Siaradodd Keir "
        "Hardie, aelod Merthyr Tudful, dros ddynion Llanelli. Nid oeddent wedi saethu gyrrwr y trên, meddai, na thaflu "
        "cerrig ato: “Aethant ac eistedd ar y cledrau. Ni fu erioed esiampl well o arwriaeth yn hanes Prydain na’r dynion "
        "hyn yn rhoi eu bywydau mewn perygl i hyrwyddo’r achos.”[[cite:f5b-hansard-1911]]",
        "Atgoffodd y Tŷ fod dau berson dieuog wedi’u saethu yn Llanelli.[[cite:f5b-hansard-1911]] Y ddau hynny oedd Jac "
        "John, y gweithiwr alcam ifanc a chwaraewr rygbi’r Oriental Stars, a Leonard Worsell, nad oedd ond wedi camu allan "
        "o’i dŷ i weld beth oedd y sŵn.[[cite:k8-hist-uk-llan]]",
        "## Tref a gafodd ei llais",
        "Anfonodd y dref a safodd gyda’i gweithwyr yn 1911 un o hyrwyddwyr mawr y werin i’r Senedd yn ddiweddarach. Ym "
        "mis Mawrth 1936 etholodd Llanelli Jim Griffiths, mab i of glofa o’r Betws, a aeth i weithio dan ddaear yn dair "
        "ar ddeg oed. Bu’n aelod dros Lanelli hyd 1970, ac yn 1945 roedd ei fwyafrif dros 34,000, yr ail uchaf ym "
        "Mhrydain.[[cite:pm-jgri-dwb]]",
        "Fel Gweinidog Yswiriant Gwladol o 1945, gan gydweithio ag Aneurin Bevan, helpodd i osod sylfeini’r wladwriaeth "
        "les, gyda lwfansau teulu yn 1946, Deddf Yswiriant Gwladol yr un flwyddyn a Deddf Anafiadau Diwydiannol 1948, ac "
        "ym mis Hydref 1964 daeth yn Ysgrifennydd Gwladol cyntaf Cymru.[[cite:pm-jgri-dwb]] Ni fu Jac John a Leonard "
        "Worsell fyw i weld y dydd hwnnw, ond mae Llanelli wedi cadw’u henwau, wrth Bont yr Undeb ac wrth eu beddau, byth "
        "oddi ar hynny.[[cite:k8-llanch-1911,k8-nia-1911]]",
    ],
)


# ---------------------------------------------------------------- Glan Clwyd
ADD["event:The first Welsh-medium secondary school"] = dict(
    en=[
        "## The schools before Glan Clwyd",
        "All of those former pupils stand at the end of a road that was opened before the school itself. Teaching "
        "through Welsh was not new. At the turn of the twentieth century several counties of west Wales had taken it up "
        "again, mainly in country primary schools where almost everyone spoke the language, and by the early 1930s "
        "Welsh was the main language of teaching in the primary schools of parts of north Wales and "
        "Ceredigion.[[cite:f5b-gov-review]]",
        "In 1939 the Welsh school at Aberystwyth opened, through the efforts of Sir Ifan ab Owen Edwards, the founder of "
        "the Urdd, who counted it the most successful and valuable work he had ever been part of.[[cite:pm-iaoe-dwb]] On "
        "St David’s Day 1947 Ysgol Gymraeg Llanelli, later Ysgol Dewi Sant, opened with 34 pupils, the first Welsh-medium school "
        "supported wholly by a local education authority.[[cite:e5-carms-dewisant]] Children from schools like these "
        "would one day need a secondary school of their own, and in 1956 Glan Clwyd became the "
        "first.[[cite:e5-gov-review]]",
        "## Parents lead the way",
        "The growth that followed came, in the main, from three things: bold policies by some education authorities, "
        "the leadership of some of Her Majesty’s inspectors, and pressure from parents who wanted their children taught "
        "in Welsh.[[cite:f5b-gov-review]] At first the schools served children from Welsh-speaking homes. Then, with "
        "new interest and with ideas of immersion teaching taken up in Canada in the 1960s, more and more families who "
        "did not speak Welsh chose them too, and today about two in every three children in Welsh-medium schools come "
        "from homes where Welsh is not spoken.[[cite:f5b-gov-review]]",
        "Wales found its own way of doing it. In the usual pattern, all learning up to the age of seven was through "
        "Welsh, and more than three quarters of it for children of seven to eleven, so that by the time they reached a "
        "school like Glan Clwyd the pupils could learn every subject through the language.[[cite:f5b-gov-review]]",
        "## Counting the speakers",
        "The schools changed the census. In 2001 the number of Welsh "
        "speakers rose, from 508,000 in 1991 to 582,000, and Amgueddfa Cymru gives the credit to Welsh-medium schools and "
        "to adult learners. It was the third census running to count more young speakers.[[cite:wr-census2001]]",
        "## Towards a million",
        "On 11 July 2017 the Welsh Government launched Cymraeg 2050, which aims for a million Welsh speakers by the "
        "middle of the century. One of its plans is to raise the share of each year group taught through Welsh from 22 "
        "per cent to 30 per cent by 2031 and to 40 per cent by 2050.[[cite:tb-c2050-gov,tx-c2050b-gov]] The road to that "
        "goal runs back through every Welsh-medium school in the land, to the 94 pupils who began at Rhyl in 1956, the "
        "first in Wales to carry their Welsh into a secondary school of their own.",
    ],
    cy=[
        "## Yr ysgolion cyn Glan Clwyd",
        "Mae’r holl gyn-ddisgyblion hynny’n sefyll ar ben draw ffordd a agorwyd cyn yr ysgol ei hun. Nid oedd addysgu "
        "drwy’r Gymraeg yn newydd. Ar droad yr ugeinfed ganrif roedd sawl sir yng ngorllewin Cymru wedi ailafael ynddo, "
        "yn bennaf mewn ysgolion cynradd gwledig lle’r oedd bron pawb yn siarad yr iaith, ac erbyn dechrau’r 1930au y "
        "Gymraeg oedd prif iaith addysgu yn ysgolion cynradd rhannau o’r gogledd a "
        "Cheredigion.[[cite:f5b-gov-review]]",
        "Yn 1939 agorodd yr ysgol Gymraeg yn Aberystwyth, drwy ymdrechion Syr Ifan ab Owen Edwards, sylfaenydd yr Urdd, "
        "a chyfrifai hyn y gwaith mwyaf llwyddiannus a gwerthfawr y bu’n rhan ohono erioed.[[cite:pm-iaoe-dwb]] Ar Ddydd "
        "Gŵyl Dewi 1947 agorodd Ysgol Gymraeg Llanelli, Ysgol Dewi Sant yn ddiweddarach, gyda 34 o ddisgyblion, yr ysgol Gymraeg gyntaf a "
        "gynhelid yn llwyr gan awdurdod addysg lleol.[[cite:e5-carms-dewisant]] Byddai angen ysgol uwchradd eu hunain "
        "ryw ddydd ar blant ysgolion fel y rhain, ac yn 1956 Glan Clwyd oedd y gyntaf.[[cite:e5-gov-review]]",
        "## Y rhieni’n arwain",
        "Daeth y twf a ddilynodd, yn bennaf, o dri pheth: polisïau beiddgar rhai awdurdodau addysg, arweiniad rhai o "
        "arolygwyr Ei Mawrhydi, a phwysau gan rieni a oedd am i’w plant gael eu haddysgu yn Gymraeg.[[cite:f5b-gov-review]] "
        "Ar y dechrau roedd yr ysgolion yn gwasanaethu plant o gartrefi Cymraeg. Yna, gyda diddordeb newydd a chyda "
        "syniadau am addysg drochi a fabwysiadwyd yng Nghanada yn y 1960au, dewisodd mwy a mwy o deuluoedd di-Gymraeg "
        "hwy hefyd, a heddiw daw tua dau o bob tri phlentyn mewn ysgolion Cymraeg o gartrefi lle na siaredir "
        "Cymraeg.[[cite:f5b-gov-review]]",
        "Cafodd Cymru ei ffordd ei hun o wneud hyn. Yn y patrwm arferol roedd pob dysgu hyd at saith oed drwy’r Gymraeg, a "
        "mwy na thri chwarter ohono i blant saith i un ar ddeg, fel y gallai’r disgyblion, erbyn cyrraedd ysgol fel Glan "
        "Clwyd, ddysgu pob pwnc drwy’r iaith.[[cite:f5b-gov-review]]",
        "## Cyfrif y siaradwyr",
        "Newidiodd yr ysgolion y cyfrifiad. Yn 2001 cododd nifer y siaradwyr Cymraeg, o "
        "508,000 yn 1991 i 582,000, ac mae Amgueddfa Cymru yn rhoi’r clod i ysgolion Cymraeg ac i ddysgwyr sy’n oedolion. "
        "Dyma’r trydydd cyfrifiad yn olynol i gyfrif mwy o siaradwyr ifanc.[[cite:wr-census2001]]",
        "## Tuag at filiwn",
        "Ar 11 Gorffennaf 2017 lansiodd Llywodraeth Cymru Cymraeg 2050, sy’n anelu at filiwn o siaradwyr Cymraeg erbyn "
        "canol y ganrif. Un o’i chynlluniau yw codi cyfran pob grŵp blwyddyn a addysgir drwy’r Gymraeg o 22 y cant i 30 y "
        "cant erbyn 2031 ac i 40 y cant erbyn 2050.[[cite:tb-c2050-gov,tx-c2050b-gov]] Mae’r ffordd at y nod hwnnw’n mynd "
        "yn ôl drwy bob ysgol Gymraeg yn y wlad, at y 94 o ddisgyblion a ddechreuodd yn y Rhyl yn 1956, y cyntaf yng "
        "Nghymru i fynd â’u Cymraeg i ysgol uwchradd eu hunain.",
    ],
)
