"""Five-minute top-ups, batch b19c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, Longmans, Green and Co., 1911",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, Longmans, Green and Co., 1911")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_RWF = ("A. D. L. Cary and S. McCance, Regimental Records of the Royal Welch Fusiliers, 1921–1923",
        "A. D. L. Cary ac S. McCance, Regimental Records of the Royal Welch Fusiliers, 1921–1923")

# ---------------------------------------------------------------- Prydydd y Moch
_c("f19c-lloyd2-poets", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales, vol. II, pp. 588–590, 612–613, 647–648 and 691–692: Llywelyn’s rise and the poets of his age",
   _LLOYD,
   ("At Aberconwy in 1194 Cynddelw sang that of Llywelyn’s foes there fell ‘seven times the number of the stars’, and "
    "Prydydd y Moch that ‘at ten he was the bold darling of fortune — the terrible Llywelyn’; his poet tells of riding the "
    "swimming horses over the Menai at Porthaethwy, and of a fight at Coedaneu in Anglesey, a story told only in the barest "
    "outline; Gruffudd ap Cynan, who ruled Anglesey, Arfon, Arllechwedd and Llŷn, died in 1200 in the habit of a monk of "
    "Aberconwy, and Prydydd y Moch, who calls him ‘vt mwynbell mon’, ‘rwyf kemeis’ and ‘rwy dygannwy’, sang his lament; "
    "Hywel ap Gruffudd died in 1216 and was buried at Aberconwy, and Prydydd y Moch mourned his early death; Maredudd ap "
    "Cynan died in 1212 and Prydydd y Moch sang his elegy; the age of Llywelyn was one of brilliant literary achievement: "
    "ten bards of the time are named by Stephens, among them Cynddelw and Prydydd y Moch; Dafydd Benfras wrote that with a "
    "wizard’s skill he still could not paint Llywelyn’s prowess in battle, ‘Nor could Taliesin’; Einion ap Gwgon wrote "
    "‘He to me as the crystal mind, I to him as the hand and the eye’.",
    "Yn Aberconwy yn 1194 canodd Cynddelw i saith gwaith nifer y sêr o elynion Llywelyn syrthio yno, a Phrydydd y Moch ei fod "
    "yn ddeg oed yn ffefryn beiddgar ffawd; mae ei fardd yn sôn am farchogaeth y meirch yn nofio dros y Fenai ym "
    "Mhorthaethwy, ac am ymladd yng Nghoedaneu ym Môn, hanes na ellir ei adrodd ond yn fras; bu farw Gruffudd ap Cynan, a "
    "lywodraethai Fôn, Arfon, Arllechwedd a Llŷn, yn 1200 yn abid mynach Aberconwy, a chanodd Prydydd y Moch, sy’n ei alw’n "
    "‘vt mwynbell mon’, ‘rwyf kemeis’ a ‘rwy dygannwy’, ei farwnad; bu farw Hywel ap Gruffudd yn 1216 a’i gladdu yn "
    "Aberconwy, a galarodd Prydydd y Moch am ei farw ifanc; bu farw Maredudd ap Cynan yn 1212 a chanodd Prydydd y Moch ei "
    "farwnad; roedd oes Llywelyn yn oes o gamp lenyddol ddisglair: enwir deg bardd gan Stephens, yn eu plith Cynddelw a "
    "Phrydydd y Moch; ysgrifennodd Dafydd Benfras na allai, hyd yn oed â dawn dewin, ddarlunio gwrhydri Llywelyn mewn "
    "brwydr, na Thaliesin chwaith; a chanodd Einion ap Gwgon am y tywysog fel y meddwl a’r bardd fel y llaw a’r llygad."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_c("f19c-dwb-moch", ("DWB", "Y Bywgraffiadur"),
   "Llywarch ap Llywelyn (‘Prydydd y Moch’; fl. 1173–1220), the most prominent court-poet of Gwynedd", _DWB,
   ("By David Myrddin Lloyd: fratricidal strife between the princes was the curse of Wales at that time, and the reference "
    "to Cain and Abel in the ode to Rhodri is very much to the point; the poet’s answer was the authority of Aberffraw, and "
    "he held that Dafydd, as lord of that court, would have to assert his leadership by force and not through affection; "
    "Aberffraw was afterwards held by Rhodri and by his nephew Gruffudd, and Llywarch kept to its ‘inherent right’; there is "
    "some reason to think he was displeased by the favours given to his fellow poet Gwilym Ryfel at Dafydd’s court; in the "
    "Hendregadredd manuscript ‘poetry to God’ is ascribed to Llywarch, but the Red Book and the Myvyrian Archaiology give it "
    "to Cynddelw.",
    "Gan David Myrddin Lloyd: ymryson brodyr ymysg y tywysogion oedd melltith Cymru y pryd hwnnw, ac mae’r cyfeiriad at Gain "
    "ac Abel yn yr awdl i Rodri yn taro’r nod; ateb y bardd oedd awdurdod Aberffraw, a daliai y byddai’n rhaid i Ddafydd, "
    "fel arglwydd y llys hwnnw, fynnu ei arweiniad trwy rym ac nid trwy serch; daliwyd Aberffraw wedyn gan Rodri a chan ei "
    "nai Gruffudd, a glynodd Llywarch wrth ei ‘hawl gynhenid’; mae peth rheswm dros feddwl iddo ddigio at y ffafr a "
    "ddangoswyd i’w gyd-fardd Gwilym Ryfel yn llys Dafydd; yn Llawysgrif Hendregadredd priodolir ‘canu i Dduw’ i Lywarch, "
    "ond rhydd y Llyfr Coch a’r Myvyrian Archaiology ef i Gynddelw."),
   "https://biography.wales/article/s-LLYW-APL-1173")

ADD["person:prydydd-y-moch"] = dict(
    en=[
        "## Cain and Abel at Aberffraw",
        "The poet whose name now lives beside the village of Llanddulas spent his life among the quarrels of princes. In his "
        "youth, after Owain Gwynedd died, brother fought brother for the kingdom, and David Myrddin Lloyd calls that strife "
        "between the princes the curse of Wales at that time. Llywarch said so to their faces. In his ode to Rhodri ab Owain "
        "he reminded the prince of Cain and Abel, a reference that Lloyd judges very much to the point.[[cite:f19c-dwb-moch]]",
        "His answer was always the same: the court of Aberffraw must lead. Dafydd ab Owain, as its lord, would have to win "
        "his leadership by force and not through affection, the poet held. Aberffraw passed afterwards to Rhodri and then to "
        "Rhodri’s nephew Gruffudd, and through every change Llywarch kept to its ‘inherent right’. There is some reason to "
        "think, too, that he did not like the favours given at Dafydd’s court to his fellow poet Gwilym Ryfel.[[cite:f19c-dwb-moch]]",
        "## The Young Llywelyn at Aberconwy",
        "Then, in 1194, the young Llywelyn ap Iorwerth rose against his uncles and won a great victory at Aberconwy. The "
        "poets sang the day. Cynddelw said that there fell of Llywelyn’s foes ‘seven times the number of the stars’. Prydydd "
        "y Moch, with what Lloyd calls poetical exaggeration, said that ‘at ten he was the bold darling of fortune — the "
        "terrible Llywelyn’.[[cite:f19c-lloyd2-poets]]",
        "More fights followed. Llywelyn’s poet tells of the crossing of the Menai at Porthaethwy, where the riders took their "
        "horses over the sounding surge as they swam, and there was a fight at Coedaneu, in the heart of Anglesey. Lloyd "
        "adds that the story of these deeds, though certainly a stirring one, can only be told in the barest outline.[[cite:f19c-lloyd2-poets]]",
        "## Elegies for the House of Gwynedd",
        "As Llywelyn rose, the older princes of his house passed away, and Llywarch sang them to their graves. Gruffudd ap "
        "Cynan, who had ruled Anglesey, Arfon, Arllechwedd and Llŷn, died in 1200, having put on in his last hours the habit "
        "of a monk of the new Cistercian abbey of Aberconwy. Prydydd y Moch made his lament, and in it named him with the "
        "words ‘vt mwynbell mon’, ‘rwyf kemeis’ and ‘rwy dygannwy’, joining him to Môn, to Cemais and to Degannwy, the "
        "cradle of the royal house.[[cite:f19c-lloyd2-poets]]",
        "Gruffudd’s son Hywel served Llywelyn faithfully and died young in 1216; he was buried at Aberconwy, and Prydydd y "
        "Moch mourned his early death. When Maredudd ap Cynan died in 1212, it was again Llywarch who sang his elegy. One "
        "by one the poet laid the princes of Gwynedd to rest, and one by one their lands came together under "
        "Llywelyn.[[cite:f19c-lloyd2-poets]]",
        "## A Court Full of Poets",
        "Llywarch was not alone. Lloyd calls the age of Llywelyn one of brilliant literary achievement, and ten bards whose "
        "work survives are named for it, Cynddelw and Prydydd y Moch the most honoured among them. Their successor Dafydd "
        "Benfras said that even with a wizard’s skill he could not paint Llywelyn’s prowess in battle, ‘Nor could "
        "Taliesin’, and Einion ap Gwgon, the prince’s loyal kinsman, wrote of their bond: ‘He to me as the crystal mind, I "
        "to him as the hand and the eye.’[[cite:f19c-lloyd2-poets]]",
        "Their work was kept in the great manuscripts of the poets of the princes. In the Hendregadredd manuscript a poem of "
        "praise to God is set down under Llywarch’s name, though the Red Book and the Myvyrian Archaiology give it to "
        "Cynddelw. Either way, the two masters stand side by side on the page, as they stood side by side at the court of "
        "the prince whose rise the Poet of the Pigs had waited for all his life.[[cite:f19c-dwb-moch]]",
    ],
    cy=[
        "## Cain ac Abel yn Aberffraw",
        "Treuliodd y bardd y mae ei enw’n byw heddiw wrth bentref Llanddulas ei oes ymysg ffraeo tywysogion. Yn ei ieuenctid, "
        "wedi marw Owain Gwynedd, ymladdai brawd yn erbyn brawd am y deyrnas, ac mae David Myrddin Lloyd yn galw’r ymryson "
        "hwnnw rhwng y tywysogion yn felltith Cymru y pryd hwnnw. Dywedodd Llywarch hynny wrthynt yn eu hwynebau. Yn ei awdl "
        "i Rodri ab Owain atgoffodd y tywysog am Gain ac Abel, cyfeiriad sydd, ym marn Lloyd, yn taro’r nod.[[cite:f19c-dwb-moch]]",
        "Yr un oedd ei ateb bob tro: rhaid i lys Aberffraw arwain. Byddai’n rhaid i Ddafydd ab Owain, fel ei arglwydd, ennill "
        "ei arweiniad trwy rym ac nid trwy serch, meddai’r bardd. Aeth Aberffraw wedyn i Rodri ac yna i Ruffudd, nai Rhodri, "
        "a thrwy bob newid glynodd Llywarch wrth ei ‘hawl gynhenid’. Mae peth rheswm dros feddwl hefyd nad oedd yn hoffi’r "
        "ffafr a ddangoswyd yn llys Dafydd i’w gyd-fardd Gwilym Ryfel.[[cite:f19c-dwb-moch]]",
        "## Y Llywelyn ifanc yn Aberconwy",
        "Yna, yn 1194, cododd y Llywelyn ap Iorwerth ifanc yn erbyn ei ewythrod ac ennill buddugoliaeth fawr yn Aberconwy. "
        "Canodd y beirdd y dydd. Dywedodd Cynddelw i saith gwaith nifer y sêr o elynion Llywelyn syrthio yno. Dywedodd "
        "Prydydd y Moch, gyda’r hyn a eilw Lloyd yn ormodiaith barddol, fod Llywelyn yn ddeg oed eisoes yn ffefryn beiddgar "
        "ffawd, yn Llywelyn ofnadwy.[[cite:f19c-lloyd2-poets]]",
        "Dilynodd rhagor o ymladd. Mae bardd Llywelyn yn sôn am groesi’r Fenai ym Mhorthaethwy, lle’r aeth y marchogion â’u "
        "meirch dros y tonnau swnllyd wrth iddynt nofio, a bu ymladd yng Nghoedaneu, yng nghanol Môn. Ychwanega Lloyd mai "
        "dim ond yn fras iawn y gellir adrodd hanes y campau hyn, er mor gyffrous ydoedd yn sicr.[[cite:f19c-lloyd2-poets]]",
        "## Marwnadau i dŷ Gwynedd",
        "Wrth i Lywelyn godi, bu farw tywysogion hŷn ei dŷ, a chanodd Llywarch hwy i’w beddau. Bu farw Gruffudd ap Cynan, a "
        "fu’n llywodraethu Môn, Arfon, Arllechwedd a Llŷn, yn 1200, wedi gwisgo yn ei oriau olaf abid mynach o abaty "
        "Sistersaidd newydd Aberconwy. Canodd Prydydd y Moch ei farwnad, ac ynddi fe’i henwodd â’r geiriau ‘vt mwynbell "
        "mon’, ‘rwyf kemeis’ a ‘rwy dygannwy’, gan ei glymu wrth Fôn, wrth Gemais ac wrth Ddegannwy, crud y tŷ "
        "brenhinol.[[cite:f19c-lloyd2-poets]]",
        "Gwasanaethodd Hywel, mab Gruffudd, Lywelyn yn ffyddlon a bu farw’n ifanc yn 1216; fe’i claddwyd yn Aberconwy, a "
        "galarodd Prydydd y Moch am ei farw cynnar. Pan fu farw Maredudd ap Cynan yn 1212, Llywarch eto a ganodd ei farwnad. "
        "Fesul un rhoddodd y bardd dywysogion Gwynedd i orffwys, a fesul un daeth eu tiroedd ynghyd dan "
        "Lywelyn.[[cite:f19c-lloyd2-poets]]",
        "## Llys yn llawn beirdd",
        "Nid oedd Llywarch ar ei ben ei hun. Geilw Lloyd oes Llywelyn yn oes o gamp lenyddol ddisglair, ac enwir deg bardd y "
        "mae eu gwaith wedi goroesi o’r cyfnod, a Chynddelw a Phrydydd y Moch yn fwyaf anrhydeddus yn eu plith. Dywedodd eu "
        "holynydd Dafydd Benfras na allai, hyd yn oed â dawn dewin, ddarlunio gwrhydri Llywelyn mewn brwydr, ac na allai "
        "Taliesin chwaith, a chanodd Einion ap Gwgon, câr ffyddlon y tywysog, am eu cwlwm: y tywysog iddo fel y meddwl "
        "grisial, ac yntau i’r tywysog fel y llaw a’r llygad.[[cite:f19c-lloyd2-poets]]",
        "Cadwyd eu gwaith yn llawysgrifau mawr beirdd y tywysogion. Yn Llawysgrif Hendregadredd cofnodir cerdd o fawl i Dduw "
        "dan enw Llywarch, er bod y Llyfr Coch a’r Myvyrian Archaiology yn ei rhoi i Gynddelw. Y naill ffordd neu’r llall, "
        "saif y ddau feistr ochr yn ochr ar y ddalen, fel y safent ochr yn ochr yn llys y tywysog y bu Prydydd y Moch yn "
        "disgwyl ei godiad ar hyd ei oes.[[cite:f19c-dwb-moch]]",
    ],
)

# ---------------------------------------------------------------- Sunday Closing Act
_c("f19c-hansard-1961c", ("Hansard", "Hansard"),
   "Licensing Bill: Clause 6, Sunday closing in Wales and Monmouthshire, House of Commons, 6 June 1961",
   ("Hansard, HC Deb 6 June 1961, vol. 641, cc. 888–894", "Hansard, HC Deb 6 Mehefin 1961, cyf. 641, cc. 888–894"),
   ("James Griffiths (Llanelly) said that Clause 6 and the Second Schedule were the only parts of the general Licensing Bill "
    "that related only to Wales and Monmouthshire; Clause 6 repealed the Wales (Sunday Closing) Act 1881, later consolidated "
    "in the Licensing Act 1953; Welsh members had been denied the chance to consider it in a committee of their own; the Government could have brought forward a separate Bill dealing with the separate Welsh issue; the "
    "polls were to be held on the same day in all areas, in effect a national referendum, confined to Wales and Monmouthshire, "
    "with an initial poll and others at intervals of ten years; Goronwy Roberts (Caernarvon) said only seven of the 46 Welsh "
    "members had served on the Standing Committee; Clement Davies (Montgomery) said ‘This is a Clause dealing with a nation, "
    "with its habits and customs, which has a separate philosophy, a separate language, a separate heritage’; the Speaker did "
    "not select the amendment to leave out the clause.",
    "Dywedodd James Griffiths (Llanelli) mai Cymal 6 a’r Ail Atodlen oedd yr unig rannau o’r Mesur Trwyddedu cyffredinol a "
    "ymwnâi â Chymru a Sir Fynwy yn unig; diddymai Cymal 6 Ddeddf Cau ar y Sul (Cymru) 1881, a gyfunwyd wedyn yn Neddf "
    "Trwyddedu 1953; gwrthodwyd i aelodau Cymru gyfle i’w ystyried mewn pwyllgor eu hunain; gallai’r Llywodraeth fod wedi dwyn Mesur ar wahân i ymdrin â’r mater Cymreig ar wahân; roedd y polau i’w cynnal ar yr un "
    "diwrnod ym mhob ardal, i bob pwrpas yn refferendwm cenedlaethol, wedi’u cyfyngu i Gymru a Sir Fynwy, gyda phôl cyntaf ac "
    "eraill bob deng mlynedd; dywedodd Goronwy Roberts (Caernarfon) mai dim ond saith o’r 46 aelod Cymreig a fu ar y Pwyllgor "
    "Sefydlog; dywedodd Clement Davies (Maldwyn) mai cymal yn ymdrin â chenedl oedd hwn, â’i harferion a’i defodau, ag "
    "athroniaeth, iaith a threftadaeth ar wahân; ni ddewisodd y Llefarydd y gwelliant i hepgor y cymal."),
   "https://api.parliament.uk/historic-hansard/commons/1961/jun/06/clause-6-sunday-closing-in-wales-and")

_c("f19c-hansard-1961w", ("Hansard", "Hansard"),
   "Licensing Bill (Clause 6), written answer, 13 March 1961",
   ("Hansard, HC Deb 13 March 1961, vol. 636, c. 93W", "Hansard, HC Deb 13 Mawrth 1961, cyf. 636, c. 93W"),
   ("Asked by Goronwy Roberts how many protests he had received against Clause 6, Henry Brooke, Minister for Welsh Affairs, "
    "said that since the Bill was published he had had 282 letters from individuals and 519 resolutions from organisations "
    "objecting to any amendment of the law on the Sunday closing of public houses in Wales and Monmouthshire.",
    "Wedi i Goronwy Roberts ofyn faint o brotestiadau a gafodd yn erbyn Cymal 6, dywedodd Henry Brooke, y Gweinidog dros "
    "Faterion Cymreig, iddo dderbyn, ers cyhoeddi’r Mesur, 282 o lythyrau gan unigolion a 519 o benderfyniadau gan fudiadau "
    "yn gwrthwynebu unrhyw newid yn y gyfraith ar gau tafarnau ar y Sul yng Nghymru a Sir Fynwy."),
   "https://api.parliament.uk/historic-hansard/written-answers/1961/mar/13/licensing-bill-clause-6")

_c("f19c-hansard-1978w", ("Hansard", "Hansard"),
   "Licensed Premises Polls (Wales), written answers, 1 March 1978",
   ("Hansard, HC Deb 1 March 1978, vol. 945, cc. 232–233W", "Hansard, HC Deb 1 Mawrth 1978, cyf. 945, cc. 232–233W"),
   ("In answer to Mr Wigley, the Home Office minister Mr John said that in 1975 polls on the Sunday opening of licensed premises in Wales were "
    "held in 18 districts whose councils had received valid requisitions for polls, and gave the share voting for and "
    "against in each; and that in the 1961 poll the percentage of the total electorate voting in favour of Sunday opening "
    "did not exceed 40 per cent in any of the then counties or county boroughs of Wales.",
    "Wrth ateb Mr Wigley, dywedodd gweinidog y Swyddfa Gartref, Mr John, i bolau ar agor tafarnau ar y Sul yng Nghymru gael eu cynnal yn 1975 "
    "mewn 18 dosbarth lle cafodd y cynghorau geisiadau dilys am bôl, a rhoddodd gyfran y rhai a bleidleisiodd o blaid ac "
    "yn erbyn ym mhob un; ac yn y pôl yn 1961 nad oedd canran yr holl etholwyr a bleidleisiodd o blaid agor ar y Sul yn "
    "uwch na 40 y cant yn unrhyw un o siroedd na bwrdeistrefi sirol Cymru ar y pryd."),
   "https://api.parliament.uk/historic-hansard/written-answers/1978/mar/01/licensed-premises-polls-wales")

ADD["event:Sunday Closing Act"] = dict(
    en=[
        "## What the Act Said",
        "Behind the long story of wet and dry Sundays stood a short law. Its title was plain: ‘An Act to prohibit the Sale "
        "of Intoxicating Liquors on Sunday in Wales’. It was dated 27 August 1881, and it opened by recording that ‘the "
        "people of Wales are desirous’ of it.[[cite:g33-act-sunday1881]]",
        "Every place in Wales that sold drink by retail was to be closed during the whole of Sunday; Monmouthshire was not "
        "covered until the ban was extended to it in 1915. There was one exception only: drink could still be sold at "
        "railway stations to travellers arriving or departing by train. So the chapels’ Sabbath became the law of the "
        "land from Anglesey to the Severn, and it stayed so until 1961.[[cite:g33-act-sunday1881]]",
        "## The Debate of 1961",
        "When the end came, it came in a general Licensing Bill for England and Wales. Its Clause 6 repealed the Welsh act "
        "of 1881, which had by then been folded into the Licensing Act of 1953, and put local polls in its place. James "
        "Griffiths, the Member for Llanelly, told the House of Commons on 6 June 1961 that this clause and one schedule were "
        "the only parts of the whole Bill that touched Wales and Monmouthshire alone, and that Welsh members had been denied "
        "the chance to weigh them in a committee of their own. The Government, he said, could have brought in a separate Bill "
        "for what was a separate Welsh issue.[[cite:f19c-hansard-1961c]]",
        "Goronwy Roberts of Caernarvon pointed out that only seven of the forty-six Welsh members had sat on the committee "
        "that went through the Bill. Clement Davies of Montgomery put the Welsh case in a single sentence: ‘This is a Clause "
        "dealing with a nation, with its habits and customs, which has a separate philosophy, a separate language, a "
        "separate heritage’. The Speaker heard them out, but he did not call the amendment to leave the clause "
        "out.[[cite:f19c-hansard-1961c]]",
        "The feeling ran well beyond the House. The Minister for Welsh Affairs, Henry Brooke, said that since the Bill was "
        "published he had received 282 letters from individuals and 519 resolutions from organisations objecting to any "
        "change in the Sunday closing law of Wales and Monmouthshire.[[cite:f19c-hansard-1961w]]",
        "## A Referendum for Wales",
        "The polls themselves were something new. James Griffiths noted that they were to be held on the same day in every "
        "area, so that in effect, if not in name, they made a national referendum. They were confined to Wales and "
        "Monmouthshire, and the Bill provided not for one poll but for a first poll and more at intervals of ten years. Here, "
        "he warned, was an important constitutional precedent, the referendum, that would surely be used again for other "
        "purposes.[[cite:f19c-hansard-1961c]]",
        "The first poll was held that same year. Even where the vote went for opening, the ‘yes’ side never reached more "
        "than 40 per cent of the whole electorate in any of the counties or county boroughs of Wales.[[cite:f19c-hansard-1978w]]",
        "In 1975 polls were held again, this time in eighteen of the new districts, wherever the council had received a "
        "valid request for one. In the end Dwyfor gave up the ban in 1996. The law of "
        "1881 had gone, but the idea it began, that Wales could decide some things for itself as a nation, had come to "
        "stay.[[cite:f19c-hansard-1978w]]",
    ],
    cy=[
        "## Beth a ddywedai’r Ddeddf",
        "Y tu ôl i hanes hir y Suliau gwlyb a sych safai cyfraith fer. Roedd ei theitl yn blaen: ‘An Act to prohibit the "
        "Sale of Intoxicating Liquors on Sunday in Wales’. Fe’i dyddiwyd 27 Awst 1881, ac agorai trwy gofnodi bod pobl "
        "Cymru yn dymuno hynny.[[cite:g33-act-sunday1881]]",
        "Roedd pob man yng Nghymru a werthai ddiod i’r cyhoedd i gau drwy’r Sul cyfan; ni chynhwyswyd Sir Fynwy nes "
        "estyn y gwaharddiad iddi yn 1915. Un eithriad yn unig oedd: gellid dal i werthu diod mewn gorsafoedd rheilffordd i "
        "deithwyr a gyrhaeddai neu a adawai ar y trên. Felly daeth Saboth y capeli yn gyfraith gwlad o Fôn i’r "
        "Hafren, ac felly y bu hyd 1961.[[cite:g33-act-sunday1881]]",
        "## Dadl 1961",
        "Pan ddaeth y diwedd, daeth mewn Mesur Trwyddedu cyffredinol i Gymru a Lloegr. Diddymai ei Gymal 6 ddeddf Gymreig "
        "1881, a oedd erbyn hynny wedi’i chynnwys yn Neddf Trwyddedu 1953, a rhoi polau lleol yn ei lle. Dywedodd James "
        "Griffiths, yr aelod dros Lanelli, wrth Dŷ’r Cyffredin ar 6 Mehefin 1961 mai’r cymal hwn ac un atodlen oedd yr unig "
        "rannau o’r Mesur cyfan a gyffyrddai â Chymru a Sir Fynwy yn unig, ac na chafodd aelodau Cymru gyfle i’w pwyso mewn "
        "pwyllgor eu hunain. Gallai’r Llywodraeth, meddai, fod wedi dwyn Mesur ar wahân ar gyfer "
        "yr hyn a oedd yn fater Cymreig ar wahân.[[cite:f19c-hansard-1961c]]",
        "Nododd Goronwy Roberts, Caernarfon, mai dim ond saith o’r chwe aelod a deugain o Gymru a eisteddodd ar y pwyllgor a "
        "aeth drwy’r Mesur. Rhoddodd Clement Davies, Maldwyn, achos Cymru mewn un frawddeg: cymal oedd hwn yn ymdrin â "
        "chenedl, â’i harferion a’i defodau, a chanddi athroniaeth ar wahân, iaith ar wahân a threftadaeth ar wahân. "
        "Gwrandawodd y Llefarydd arnynt, ond ni alwodd y gwelliant i hepgor y cymal.[[cite:f19c-hansard-1961c]]",
        "Roedd y teimlad yn mynd ymhell y tu hwnt i’r Tŷ. Dywedodd y Gweinidog dros Faterion Cymreig, Henry Brooke, iddo "
        "dderbyn, ers cyhoeddi’r Mesur, 282 o lythyrau gan unigolion a 519 o benderfyniadau gan fudiadau yn gwrthwynebu "
        "unrhyw newid yng nghyfraith cau ar y Sul yng Nghymru a Sir Fynwy.[[cite:f19c-hansard-1961w]]",
        "## Refferendwm i Gymru",
        "Roedd y polau eu hunain yn rhywbeth newydd. Nododd James Griffiths eu bod i’w cynnal ar yr un diwrnod ym mhob ardal, "
        "fel eu bod i bob pwrpas, os nad o ran enw, yn refferendwm cenedlaethol. Fe’u cyfyngwyd i Gymru a Sir Fynwy, ac nid "
        "un pôl a drefnai’r Mesur ond pôl cyntaf a rhagor bob deng mlynedd. Dyma, rhybuddiodd, gynsail gyfansoddiadol "
        "bwysig, y refferendwm, a fyddai’n sicr o gael ei defnyddio eto at ddibenion eraill.[[cite:f19c-hansard-1961c]]",
        "Cynhaliwyd y pôl cyntaf yr un flwyddyn. Hyd yn oed lle’r aeth y bleidlais o blaid agor, ni chododd yr ochr ‘ie’ "
        "erioed yn uwch na 40 y cant o’r holl etholwyr yn unrhyw un o siroedd na bwrdeistrefi sirol Cymru.[[cite:f19c-hansard-1978w]]",
        "Yn 1975 cynhaliwyd polau eto, y tro hwn mewn deunaw o’r dosbarthau newydd, lle bynnag y cafodd y cyngor gais dilys "
        "am un. Yn y diwedd rhoddodd Dwyfor y gorau i’r gwaharddiad yn 1996. Roedd "
        "cyfraith 1881 wedi mynd, ond roedd y syniad a gychwynnodd, y gallai Cymru benderfynu rhai pethau drosti’i hun fel "
        "cenedl, wedi dod i aros.[[cite:f19c-hansard-1978w]]",
    ],
)

# ---------------------------------------------------------------- Christmas Evans
_c("f19c-cross-cevans", ("Cross, 1851", "Cross, 1851"),
   "Sermons of Christmas Evans, with a Memoir and Portraiture of the Author",
   ("Joseph Cross (ed.), translated from the Welsh, Philadelphia, 1851", "Joseph Cross (gol.), wedi’u cyfieithu o’r Gymraeg, Philadelphia, 1851"),
   ("The memoir: on his arrival in Anglesey he found ten small Baptist societies, himself the only minister, and one of his "
    "first acts was to appoint a day of fasting and prayer in all the preaching places, after which came a revival that "
    "lasted many years; in 1794 he went on foot, a journey of about two hundred miles, preaching on the way, to the South "
    "West Baptist Association at Felinfoel, Carmarthenshire, where he preached the third of three sermons out of doors in "
    "oppressive heat, and before he had spoken fifteen minutes scores of people were on their feet, and the voice of "
    "rejoicing and prayer was heard all night; the people flocked by thousands to hear ‘the one-eyed man of Anglesea’; at "
    "one association, after three days of little effect, he preached on the demoniac of Gadara, so dramatically that for "
    "more than half an hour his hearers laughed and wept, then grew serious and prayed, and he went on for nearly three "
    "hours; one hearer said that at first the people seemed like an audience in a theatre, then like a community in "
    "mourning; his written covenant with God, signed ‘Christmas Evans, Llangevni’; and his sermon on the fall and recovery "
    "of man, with the figure of a vast graveyard behind a bolted iron gate, where Mercy weeps, Justice bars the gate, and "
    "the Son of God accepts Justice’s terms.",
    "Y cofiant: wedi cyrraedd Môn cafodd ddeg cymdeithas fach o Fedyddwyr, ac yntau’r unig weinidog, ac un o’i weithredoedd "
    "cyntaf oedd trefnu diwrnod o ympryd a gweddi ym mhob man pregethu, ac wedyn daeth diwygiad a barhaodd flynyddoedd; yn "
    "1794 cerddodd tua dau gan milltir, gan bregethu ar y ffordd, i Gymanfa Bedyddwyr y De-orllewin yn Felin-foel, sir "
    "Gaerfyrddin, lle pregethodd y drydedd o dair pregeth yn yr awyr agored mewn gwres llethol, a chyn iddo siarad pymtheg "
    "munud roedd ugeiniau ar eu traed, a chlywyd llais gorfoledd a gweddi drwy’r nos; heidiai’r bobl wrth y miloedd i "
    "glywed ‘dyn unllygeidiog Môn’; mewn un gymanfa, wedi tridiau heb fawr o effaith, pregethodd ar y dyn o Gadara, mor "
    "ddramatig nes i’w wrandawyr chwerthin ac wylo am dros hanner awr, yna difrifoli a gweddïo, ac aeth ymlaen am bron i "
    "dair awr; dywedodd un gwrandäwr fod y bobl ar y dechrau fel cynulleidfa mewn theatr, yna fel cymuned mewn galar; ei "
    "gyfamod ysgrifenedig â Duw, wedi’i lofnodi ‘Christmas Evans, Llangevni’; a’i bregeth ar gwymp ac adferiad dyn, gyda "
    "darlun mynwent fawr y tu ôl i borth haearn wedi’i folltio, lle mae Trugaredd yn wylo, Cyfiawnder yn cau’r porth, a "
    "Mab Duw yn derbyn telerau Cyfiawnder."),
   "https://archive.org/stream/MN40187ucmf_5/MN40187ucmf_5_djvu.txt")

_c("f19c-dwb-cevans", ("DWB", "Y Bywgraffiadur"), "EVANS, CHRISTMAS (1766–1838), Baptist minister", _DWB,
   ("By John Thomas Jones: he left his mark on the Anglesey Baptists, increasing their self-confidence and, by his "
    "incessant journeys between north and south Wales, linking them with the Baptists in every other part of the country; "
    "from the Felin-foel Association (1794) on he was possibly the most popular Baptist preacher of all; he left Anglesey in "
    "1826 and held ministries at Caerphilly (1826–8), Cardiff (1828–32) and Caernarfon (1832–8); he represented his "
    "denomination in the theological discussions of the time and published, in his own words, ‘about twenty sixpenny books "
    "and one shilling book’, besides a book on teetotalism; his written covenants are proof of his piety.",
    "Gan John Thomas Jones: gadawodd ei ôl ar Fedyddwyr Môn, gan gynyddu eu hunanhyder a, thrwy ei deithiau di-baid rhwng y "
    "gogledd a’r de, eu cysylltu â’r Bedyddwyr ym mhob rhan arall o’r wlad; o Gymanfa Felin-foel (1794) ymlaen, efallai mai "
    "ef oedd y pregethwr mwyaf poblogaidd o holl Fedyddwyr; gadawodd Fôn yn 1826 a bu’n weinidog yng Nghaerffili (1826–8), "
    "Caerdydd (1828–32) a Chaernarfon (1832–8); cynrychiolodd ei enwad yn nadleuon diwinyddol yr oes a chyhoeddodd, yn ei "
    "eiriau ei hun, ‘tua ugain o lyfrau chwecheiniog ac un llyfr swllt’, heblaw llyfr ar ddirwest; mae ei gyfamodau "
    "ysgrifenedig yn brawf o’i dduwioldeb."),
   "https://biography.wales/article/s-EVAN-CHR-1766")

ADD["person:christmas-evans"] = dict(
    en=[
        "## Ten Small Societies",
        "The fame that brought all Swansea to his funeral had been won on the roads of Wales, and "
        "it began on an island. When Christmas Evans reached Anglesey he found there ten small Baptist societies, and "
        "himself the only minister among them. One of his first acts was to call a day of fasting and prayer in every place "
        "where they met to preach. A revival followed, and it lasted under his ministry for many years.[[cite:f19c-cross-cevans]]",
        "He gave the Baptists of Anglesey a new confidence in themselves. By his endless journeys between north and south "
        "he also tied them to the Baptists in every other part of Wales, so that a small island flock became part of a "
        "nation-wide family of chapels.[[cite:f19c-dwb-cevans]]",
        "## The Walk to Felinfoel",
        "The turning point came in 1794. He was asked to preach at the South West Baptist Association at Felinfoel in "
        "Carmarthenshire, a journey of about two hundred miles, and he went on foot, preaching at different places along "
        "the way. The meeting was to open with three sermons in a row out of doors, and his was to be the last. The heat "
        "was oppressive, the first two sermons were heavy going, and the crowd seemed half asleep.[[cite:f19c-cross-cevans]]",
        "Then Christmas Evans stood up. Before he had spoken fifteen minutes, scores of people were on their feet, some "
        "weeping, some praising, some clapping their hands for joy. All that evening and through the night the sound of "
        "rejoicing and prayer was heard on every side. From that association on, the Dictionary of Welsh Biography judges, "
        "he was possibly the most popular Baptist preacher of all.[[cite:f19c-cross-cevans,f19c-dwb-cevans]]",
        "## The Man Among the Tombs",
        "Wherever he came in the south after that, the people flocked by thousands to hear ‘the one-eyed man of Anglesea’. "
        "At one association, after three days of sermons that had moved nobody, he took as his text the man of Gadara who "
        "lived among the tombs. He painted the poor man’s wildness, his chains, his frightened family, the coming of "
        "Jesus and the joy of the healing, and then the rush of the swine and the herdsman’s report to his "
        "master.[[cite:f19c-cross-cevans]]",
        "For more than half an hour his hearers laughed and wept by turns. Then he drew out the teaching of the story, and "
        "the people grew serious, wept like mourners and at last fell to loud prayer; he went on for nearly three hours. "
        "One who was there said that at first they were like an audience in a theatre, delighted with a play, and after "
        "that like a community in mourning for a great and good man.[[cite:f19c-cross-cevans]]",
        "## The Gate of the Graveyard",
        "His most famous picture was of a vast graveyard behind a high wall, with one iron gate, fast bolted. Inside lay the "
        "whole human race. Mercy stood weeping at the gate, but Justice barred it, for the law had been broken. Then the "
        "Son of God came forward, accepted Justice’s terms and pledged his word, and Mercy entered. It was preaching as "
        "drama, and it held the plain people of Wales spellbound.[[cite:f19c-cross-cevans]]",
        "Behind the drama lay a deep and private faith. At Llangefni he wrote out a solemn covenant with God, signed "
        "‘Christmas Evans, Llangevni’, and his written covenants are counted proof of his piety. He spoke too for his "
        "denomination in the great debates of the day, and published, as he put it, ‘about twenty sixpenny books and one "
        "shilling book’, besides one on teetotalism.[[cite:f19c-cross-cevans,f19c-dwb-cevans]]",
        "He carried the same gift south again in old age, to Caerphilly from 1826, Cardiff from 1828 and then north to "
        "Caernarfon from 1832, and it was still on the road, on one more preaching tour, that his journey ended at "
        "Swansea.[[cite:f19c-dwb-cevans]]",
    ],
    cy=[
        "## Deg cymdeithas fach",
        "Enillwyd yr enwogrwydd a ddaeth ag Abertawe gyfan i’w angladd ar ffyrdd Cymru, a "
        "dechreuodd ar ynys. Pan gyrhaeddodd Christmas Evans Fôn cafodd yno ddeg cymdeithas fach o Fedyddwyr, ac yntau’r unig "
        "weinidog yn eu plith. Un o’i weithredoedd cyntaf oedd galw diwrnod o ympryd a gweddi ym mhob man lle deuent ynghyd "
        "i bregethu. Dilynodd diwygiad, a pharhaodd dan ei weinidogaeth am flynyddoedd lawer.[[cite:f19c-cross-cevans]]",
        "Rhoddodd hyder newydd i Fedyddwyr Môn ynddynt eu hunain. Trwy ei deithiau di-ben-draw rhwng y gogledd a’r de "
        "clymodd hwy hefyd wrth y Bedyddwyr ym mhob rhan arall o Gymru, fel y daeth praidd bach ar ynys yn rhan o deulu o "
        "gapeli drwy’r wlad.[[cite:f19c-dwb-cevans]]",
        "## Y daith gerdded i Felin-foel",
        "Daeth y trobwynt yn 1794. Gofynnwyd iddo bregethu yng Nghymanfa Bedyddwyr y De-orllewin yn Felin-foel, sir "
        "Gaerfyrddin, taith o tua dau gan milltir, ac aeth ar droed, gan bregethu mewn gwahanol fannau ar y ffordd. Roedd y "
        "cyfarfod i agor â thair pregeth yn olynol yn yr awyr agored, a’i bregeth ef oedd i fod yr olaf. Roedd y gwres yn "
        "llethol, y ddwy bregeth gyntaf yn drwm, a’r dyrfa fel petai hanner ynghwsg.[[cite:f19c-cross-cevans]]",
        "Yna cododd Christmas Evans. Cyn iddo siarad pymtheg munud roedd ugeiniau o bobl ar eu traed, rhai’n wylo, rhai’n "
        "moli, rhai’n curo dwylo mewn llawenydd. Drwy’r noson honno a thrwy’r nos clywyd sŵn gorfoledd a gweddi ar bob llaw. "
        "O’r gymanfa honno ymlaen, barn y Bywgraffiadur yw mai ef efallai oedd y pregethwr mwyaf poblogaidd o’r holl "
        "Fedyddwyr.[[cite:f19c-cross-cevans,f19c-dwb-cevans]]",
        "## Y dyn ymysg y beddau",
        "Lle bynnag y deuai yn y de wedi hynny, heidiai’r bobl wrth y miloedd i glywed ‘dyn unllygeidiog Môn’. Mewn un "
        "gymanfa, wedi tridiau o bregethau na symudodd neb, cymerodd yn destun y dyn o Gadara a drigai ymysg y beddau. "
        "Darluniodd wylltineb y truan, ei gadwynau, ei deulu ofnus, dyfodiad Iesu a llawenydd yr iacháu, ac yna rhuthr y moch "
        "ac adroddiad y meichiad wrth ei feistr.[[cite:f19c-cross-cevans]]",
        "Am dros hanner awr bu ei wrandawyr yn chwerthin ac yn wylo bob yn ail. Yna tynnodd allan wers yr hanes, a "
        "difrifolodd y bobl, wylo fel galarwyr ac o’r diwedd syrthio i weddi uchel; aeth yntau ymlaen am bron i dair awr. "
        "Dywedodd un a oedd yno eu bod ar y dechrau fel cynulleidfa mewn theatr, wrth eu bodd â drama, ac wedyn fel cymuned "
        "yn galaru am ddyn mawr a da.[[cite:f19c-cross-cevans]]",
        "## Porth y fynwent",
        "Ei ddarlun enwocaf oedd mynwent fawr y tu ôl i fur uchel, ag un porth haearn wedi’i folltio’n dynn. Y tu mewn "
        "gorweddai’r hil ddynol gyfan. Safai Trugaredd yn wylo wrth y porth, ond cadwai Cyfiawnder ef ynghau, am fod y "
        "gyfraith wedi’i thorri. Yna daeth Mab Duw ymlaen, derbyn telerau Cyfiawnder a rhoi ei air, ac aeth Trugaredd i "
        "mewn. Pregethu fel drama oedd hyn, a daliodd bobl gyffredin Cymru dan gyfaredd.[[cite:f19c-cross-cevans]]",
        "Y tu ôl i’r ddrama roedd ffydd ddofn a phersonol. Yn Llangefni ysgrifennodd gyfamod difrifol â Duw, wedi’i lofnodi "
        "‘Christmas Evans, Llangevni’, a chyfrifir ei gyfamodau ysgrifenedig yn brawf o’i dduwioldeb. Siaradodd hefyd dros ei "
        "enwad yn nadleuon mawr yr oes, a chyhoeddodd, fel y dywedodd ef ei hun, ‘tua ugain o lyfrau chwecheiniog ac un "
        "llyfr swllt’, heblaw un ar ddirwest.[[cite:f19c-cross-cevans,f19c-dwb-cevans]]",
        "Aeth â’r un ddawn i’r de eto yn ei henaint, i Gaerffili o 1826, i Gaerdydd o 1828 ac yna i’r gogledd i Gaernarfon o "
        "1832, ac ar y ffordd o hyd, ar un daith bregethu arall, y daeth ei daith i ben yn Abertawe.[[cite:f19c-dwb-cevans]]",
    ],
)

# ---------------------------------------------------------------- Laura Ashley
_c("f19c-dwb-lashley", ("DWB", "Y Bywgraffiadur"), "ASHLEY, LAURA (née Mountney; 1925–1985), designer and businesswoman", _DWB,
   ("By Ffion Mair Jones (2025): Bernard Ashley’s engineering skills produced a large machine that could print material "
    "continuously; a Victorian element became core to the product after the huge success of tea towels on a theme from "
    "that period; at Limpsfield on the Kent–Surrey border the natural world shaped the company’s art, and sales rose from "
    "£2000 to £8000 a year between 1955 and 1960; at Machynlleth she ran a shop from home, Gwalia House, which became a "
    "community hub; in a rural area suffering constant depopulation the company offered hope, with flexible and home "
    "working for young mothers, good pay and no demand for formal training, and work for men such as the sheep-shearing "
    "champion Meirion Rowlands; renamed Laura Ashley in 1961, its products sold in Britain and in major stores around the "
    "world by the mid-1960s; the London shop at 23 Pelham Street opened in 1967, its long Victorian nightdress and simple "
    "day dress drawing crowds in the heyday of the mini skirt, and she said ‘I am very Welsh, and... looking at all this "
    "from the quiet mountains’; shops followed in Shrewsbury, Bath and Geneva; in 1980 she became Design Director; the "
    "family bought Rhydoldog, near Rhayader, in 1973, and later Remaisnil château in Picardy (1978), where she decorated "
    "grand rooms in a historical style; her funeral was at Carno parish church, with the Dowlais Male Choir, of which she "
    "was Vice President, singing a hymn; within two months the company was floated, valued at nearly £270 million, with "
    "shares worth £1.25 million given free to the staff.",
    "Gan Ffion Mair Jones (2025): cynhyrchodd sgiliau peirianyddol Bernard Ashley beiriant mawr a allai argraffu defnydd yn "
    "ddi-dor; daeth elfen Fictoraidd yn ganolog wedi llwyddiant mawr llieiniau sychu llestri ar thema o’r cyfnod; yn "
    "Limpsfield ar ffin Caint a Surrey lluniodd byd natur gelfyddyd y cwmni, a chododd y gwerthiant o £2000 i £8000 y "
    "flwyddyn rhwng 1955 a 1960; ym Machynlleth cadwai siop o’i chartref, Gwalia House, a ddaeth yn ganolfan i’r gymuned; "
    "mewn ardal wledig a gollai ei phobl yn gyson rhoddodd y cwmni obaith, gyda gwaith hyblyg a gwaith o’r cartref i famau "
    "ifanc, cyflog da a dim gofyn am hyfforddiant ffurfiol, a gwaith i ddynion fel y pencampwr cneifio Meirion Rowlands; "
    "ailenwyd y cwmni’n Laura Ashley yn 1961, ac erbyn canol y 1960au gwerthid ei nwyddau ym Mhrydain ac mewn siopau mawr "
    "ledled y byd; agorodd y siop yn 23 Pelham Street, Llundain, yn 1967, a denodd y wisg nos Fictoraidd hir a’r ffrog "
    "ddydd syml dyrfaoedd yn anterth y sgert fini, a dywedodd ‘I am very Welsh, and... looking at all this from the quiet "
    "mountains’; dilynodd siopau yn Amwythig, Caerfaddon a Genefa; yn 1980 daeth yn Gyfarwyddwr Dylunio; prynodd y teulu "
    "Rydoldog, ger Rhaeadr Gwy, yn 1973, ac yn ddiweddarach château Remaisnil yn Picardi (1978), lle addurnodd ystafelloedd "
    "crand mewn arddull hanesyddol; bu ei hangladd yn eglwys plwyf Carno, gyda Chôr Meibion Dowlais, yr oedd yn Is-lywydd "
    "iddo, yn canu emyn; o fewn deufis rhoddwyd y cwmni ar y farchnad stoc, gwerth bron £270 miliwn, a rhoddwyd cyfranddaliadau "
    "gwerth £1.25 miliwn yn rhad ac am ddim i’r staff."),
   "https://biography.wales/article/s15-MOUN-LAU-1925")

ADD["person:laura-ashley"] = dict(
    en=[
        "## The Machine and the Tea Towel",
        "The station at Carno has long been closed, but the works it housed had begun in a very small way, and the steps "
        "between the kitchen table and the factory are worth following. Bernard Ashley was an engineer at heart, and he "
        "built a large machine that could print fabric continuously, so that the weekly output of the young firm grew "
        "fast.[[cite:f19c-dwb-lashley]]",
        "Laura, for her part, looked ever more widely for patterns. Tea towels printed on a Victorian theme sold so well "
        "that the Victorian look became the heart of the business. When the family moved to a cottage near Limpsfield, on "
        "the border of Kent and Surrey, the wild flowers, woods and small tidy fields fed her designs, and between 1955 and "
        "1960 the firm’s sales rose from £2,000 to £8,000 a year.[[cite:f19c-dwb-lashley]]",
        "## Work for Mid Wales",
        "The move to Wales in 1961 gave the business its true home. At Machynlleth Laura ran a shop from Gwalia House, and "
        "with her quiet, unhurried manner and her gift for a homely and attractive room it became a meeting place for the "
        "whole community. Bernard set the machines up first in the old Tybrith social club near Carno.[[cite:f19c-dwb-lashley]]",
        "Mid Wales was then losing its young people for want of work, and the company brought new hope. Laura and Bernard "
        "cared for their workforce in ways that were ahead of their time. Young mothers could work flexibly and from home, "
        "the pay was good, and nobody was turned away for lack of formal training. Bernard found men in the pub on a social "
        "evening, among them the champion sheep shearer Meirion Rowlands, who had been about to leave the district to find "
        "work.[[cite:f19c-dwb-lashley]]",
        "## ‘From the Quiet Mountains’",
        "That same year the firm took the name Laura Ashley, and by the middle of the 1960s its goods were selling in "
        "Britain and in great stores around the world. The London shop at 23 Pelham Street opened in 1967. Its long "
        "Victorian nightdress, and the simple day dress cut from the same pattern, drew the crowds even in the heyday of "
        "the mini skirt.[[cite:f19c-dwb-lashley]]",
        "She knew where her style came from. ‘I am very Welsh,’ she said later, ‘and... looking at all this from the quiet "
        "mountains.’ Shops followed in Shrewsbury and Bath, and the first in Europe opened in Geneva.[[cite:f19c-dwb-lashley]]",
        "From 1980 she was the company’s Design Director, with charge of its artistic vision, and her heart turned more and "
        "more to the decoration of the home. In 1973 the family bought Rhydoldog, a mansion near Rhayader, and in 1978 the "
        "château of Remaisnil in Picardy, where she decorated grand rooms in a historical style.[[cite:f19c-dwb-lashley]]",
        "## A Gift to Her Workers",
        "When she died in 1985, her funeral was held at Carno parish church, and the Dowlais Male Choir, of which she had "
        "been Vice President, came to sing a hymn before she was laid to rest. The girl from Station Terrace was taken home "
        "by the voices of her own town.[[cite:f19c-dwb-lashley]]",
        "Within two months the company was floated on the stock market, valued at nearly £270 million, and shares worth "
        "£1.25 million were given free to its staff. It was a last sign of her care for the workers of mid Wales, the "
        "extended family that had grown up around the printing screen on the kitchen table.[[cite:f19c-dwb-lashley]]",
    ],
    cy=[
        "## Y peiriant a’r lliain sychu llestri",
        "Mae’r orsaf yng Ngharno ar gau ers tro, ond dechreuodd y gwaith a fu ynddi mewn ffordd fach iawn, ac mae’n werth "
        "dilyn y camau rhwng bwrdd y gegin a’r ffatri. Peiriannydd oedd Bernard Ashley yn ei galon, ac adeiladodd beiriant "
        "mawr a allai argraffu defnydd yn ddi-dor, fel y tyfodd cynnyrch wythnosol y cwmni ifanc yn gyflym.[[cite:f19c-dwb-lashley]]",
        "Chwiliai Laura, o’i rhan hi, ymhellach ac ymhellach am batrymau. Gwerthodd llieiniau sychu llestri ar thema "
        "Fictoraidd mor dda nes i’r wedd Fictoraidd ddod yn galon y busnes. Pan symudodd y teulu i fwthyn ger Limpsfield, ar "
        "ffin Caint a Surrey, bwydodd y blodau gwyllt, y coedydd a’r caeau bach taclus ei chynlluniau, a rhwng 1955 a 1960 "
        "cododd gwerthiant y cwmni o £2,000 i £8,000 y flwyddyn.[[cite:f19c-dwb-lashley]]",
        "## Gwaith i ganolbarth Cymru",
        "Rhoddodd y symud i Gymru yn 1961 ei wir gartref i’r busnes. Ym Machynlleth cadwai Laura siop yn Gwalia House, a "
        "chyda’i ffordd dawel, ddigynnwrf a’i dawn i greu ystafell gartrefol a deniadol daeth yn fan cyfarfod i’r gymuned "
        "gyfan. Gosododd Bernard y peiriannau yn gyntaf yn hen glwb cymdeithasol Tybrith ger Carno.[[cite:f19c-dwb-lashley]]",
        "Roedd y canolbarth bryd hynny’n colli ei bobl ifanc am nad oedd gwaith, a daeth y cwmni â gobaith newydd. Gofalai "
        "Laura a Bernard am eu gweithwyr mewn ffyrdd a oedd o flaen eu hamser. Gallai mamau ifanc weithio’n hyblyg ac o’u "
        "cartrefi, roedd y cyflog yn dda, ac ni throwyd neb ymaith am nad oedd ganddo hyfforddiant ffurfiol. Cafodd Bernard "
        "ddynion yn y dafarn ar noson gymdeithasol, yn eu plith y pencampwr cneifio Meirion Rowlands, a oedd ar fin gadael yr "
        "ardal i chwilio am waith.[[cite:f19c-dwb-lashley]]",
        "## ‘O’r mynyddoedd tawel’",
        "Yr un flwyddyn cymerodd y cwmni’r enw Laura Ashley, ac erbyn canol y 1960au gwerthid ei nwyddau ym Mhrydain ac mewn "
        "siopau mawr ledled y byd. Agorodd y siop yn 23 Pelham Street, Llundain, yn 1967. Denodd y wisg nos Fictoraidd hir, "
        "a’r ffrog ddydd syml a dorrwyd o’r un patrwm, y tyrfaoedd hyd yn oed yn anterth y sgert fini.[[cite:f19c-dwb-lashley]]",
        "Gwyddai o ble y deuai ei harddull. ‘I am very Welsh,’ meddai’n ddiweddarach, ‘and... looking at all this from the "
        "quiet mountains’: Cymraes iawn oedd hi, yn edrych ar y cyfan o’r mynyddoedd tawel. Dilynodd siopau yn Amwythig a "
        "Chaerfaddon, ac agorodd y gyntaf yn Ewrop yng Ngenefa.[[cite:f19c-dwb-lashley]]",
        "O 1980 hi oedd Cyfarwyddwr Dylunio’r cwmni, yn gyfrifol am ei weledigaeth artistig, a throdd ei chalon fwyfwy at "
        "addurno’r cartref. Yn 1973 prynodd y teulu Rydoldog, plasty ger Rhaeadr Gwy, ac yn 1978 château Remaisnil yn "
        "Picardi, lle addurnodd ystafelloedd crand mewn arddull hanesyddol.[[cite:f19c-dwb-lashley]]",
        "## Rhodd i’w gweithwyr",
        "Pan fu farw yn 1985, cynhaliwyd ei hangladd yn eglwys plwyf Carno, a daeth Côr Meibion Dowlais, yr oedd hi’n "
        "Is-lywydd iddo, i ganu emyn cyn ei rhoi i orffwys. Aeth lleisiau ei thref ei hun â’r ferch o Station Terrace "
        "adref.[[cite:f19c-dwb-lashley]]",
        "O fewn deufis rhoddwyd y cwmni ar y farchnad stoc, gwerth bron £270 miliwn, a rhoddwyd cyfranddaliadau gwerth £1.25 "
        "miliwn yn rhad ac am ddim i’w staff. Roedd yn arwydd olaf o’i gofal am weithwyr y canolbarth, y teulu estynedig a "
        "dyfodd o gwmpas y sgrin argraffu ar fwrdd y gegin.[[cite:f19c-dwb-lashley]]",
    ],
)

# ---------------------------------------------------------------- Albuera
_c("f19c-rwf1-1811", ("Cary & McCance, 1921", "Cary a McCance, 1921"),
   "Regimental Records of the Royal Welch Fusiliers, vol. 1, pp. 238–244 (1811)", _RWF,
   ("Beresford was sent with the 4th Division to retake Badajoz; the division reached Portalegre on 22 March in sorry "
    "plight, many men without shoes and several hundred fallen out; on 25 March the battalion had 32 officers, 25 "
    "sergeants, 13 drummers and 503 rank and file present fit; the 4th Division suffered greatly from sore feet, marching "
    "barefoot for want of shoes; Beresford cantoned his troops in Elvas and the country around for a brief rest; the division was left to besiege Olivenza, garrisoned by about 400 French, which surrendered on 15 April; between 25 March and 25 "
    "April 9 officers, 5 sergeants and 198 rank and file joined from the 2nd battalion; after the battle Soult retreated "
    "towards Llerena on 18 May with a large convoy of wounded and the siege of Badajoz was resumed; Beresford left the army on 27 May; Major-General Rowland "
    "Hill, succeeding Beresford, received a most cordial welcome from the 4th Division at Almendralejo; the battalion then "
    "had 21 officers, 19 sergeants, 9 drummers and 327 rank and file fit at headquarters, while 13 wounded officers and 232 rank and file had gone to the rear; Wellington prepared to bar the Badajoz road into Portugal, and on 21 June the battalion was posted at Torre "
    "de Mouro, 463 all ranks; in the summer it went into cantonments at Estremoz; Lieutenant Watkin Wynne died on 1 August; "
    "from Elvas in June Major-General Lowry Cole asked Beresford for the Fusilier brigade the same recognition given to Hoghton’s, its conduct ‘as distinguished for gallantry and steadiness as that of their rivals’, and Sergeant David Scott of the 23rd was made an ensign in the 11th Foot on 18 July, with two sergeants of the 7th also made ensigns; reinforcements from the 2nd battalion, among them 2nd Lieutenant B. Llewelyn and 246 rank and file, brought the "
    "battalion to 597 by the end of August.",
    "Anfonwyd Beresford gyda’r 4edd Adran i adennill Badajoz; cyrhaeddodd yr adran Portalegre ar 22 Mawrth mewn cyflwr "
    "truenus, llawer heb esgidiau a channoedd wedi syrthio allan; ar 25 Mawrth roedd gan y bataliwn 32 swyddog, 25 rhingyll, "
    "13 drymiwr a 503 o filwyr cyffredin yn holliach; dioddefodd y 4edd Adran yn fawr o draed dolurus, gan orymdeithio’n "
    "droednoeth am nad oedd esgidiau; rhoddodd Beresford ei filwyr mewn gwersylloedd yn Elvas a’r wlad o gwmpas am seibiant byr; gadawyd yr adran i warchae ar Olivenza, a thua 400 o Ffrancwyr ynddi, a ildiodd ar 15 Ebrill; rhwng 25 Mawrth a 25 Ebrill "
    "ymunodd 9 swyddog, 5 rhingyll a 198 o filwyr o’r 2il fataliwn; wedi’r frwydr enciliodd Soult tua Llerena ar 18 Mai "
    "gyda chonfoi mawr o glwyfedigion ac ailddechreuwyd y gwarchae ar Badajoz; gadawodd Beresford y fyddin ar 27 Mai; cafodd yr Uwchfrigadydd Rowland Hill, "
    "olynydd Beresford, groeso cynnes iawn gan y 4edd Adran yn Almendralejo; roedd gan y bataliwn bryd hynny 21 swyddog, 19 "
    "rhingyll, 9 drymiwr a 327 o filwyr yn holliach, a 13 o swyddogion clwyfedig a 232 o filwyr wedi mynd i’r cefn; paratôdd Wellington i gau ffordd Badajoz i Bortiwgal, ac ar 21 Mehefin roedd y bataliwn yn Torre de Mouro, 463 o bob rheng; yn yr haf aeth "
    "i wersylloedd yn Estremoz; bu farw’r Is-gapten Watkin Wynne ar 1 Awst; o Elvas ym Mehefin gofynnodd yr Uwchfrigadydd Lowry Cole i Beresford am yr un gydnabyddiaeth i frigâd y Ffiwsilwyr ag a gafodd brigâd Hoghton, gan fod eu hymddygiad yr un mor nodedig am ddewrder a chadernid, a gwnaed y Rhingyll David Scott o’r 23ain yn ensign yn yr 11eg Catrawd ar 18 Gorffennaf, a dau ringyll o’r 7fed hefyd; daeth atgyfnerthion o’r 2il fataliwn, yn eu "
    "plith yr Ail Is-gapten B. Llewelyn a 246 o filwyr, â’r bataliwn i 597 erbyn diwedd Awst."),
   "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt")

_c("f19c-rwf1-honours", ("Cary & McCance, 1921", "Cary a McCance, 1921"),
   "Regimental Records of the Royal Welch Fusiliers, vol. 1: the battle honours of the regiment", _RWF,
   ("The words ALBUHERA, BADAJOZ, SALAMANCA, VITTORIA, PYRENEES, NIVELLE, ORTHES, TOULOUSE and PENINSULA were granted "
    "in commemoration of the services of the first battalion during the Peninsular War from 1810 to 1814, and WATERLOO for "
    "the regiment’s services at the battle of 18 June 1815.",
    "Rhoddwyd y geiriau ALBUHERA, BADAJOZ, SALAMANCA, VITTORIA, PYRENEES, NIVELLE, ORTHES, TOULOUSE a PENINSULA i gofio "
    "gwasanaeth y bataliwn cyntaf yn Rhyfel y Penrhyn o 1810 hyd 1814, a WATERLOO am wasanaeth y gatrawd yn y frwydr ar 18 "
    "Mehefin 1815."),
   "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt")

ADD["battle:albuera1811"] = dict(
    en=[
        "## Barefoot to Badajoz",
        "The buttons still found on the hill at Albuera belonged to men who had marched hard to get there. In March 1811 "
        "Wellington sent Marshal Beresford, with the 4th Division and the Royal Welch Fusiliers in it, to win back the "
        "fortress of Badajoz, which the French had taken. The division reached Portalegre on 22 March in a sorry state: "
        "many of the men had no shoes, and several hundred had fallen out on the road.[[cite:f19c-rwf1-1811]]",
        "On 25 March the battalion counted 32 officers, 25 sergeants, 13 drummers and 503 rank and file present and fit. "
        "Around Elvas the division rested briefly, still suffering from sore feet, for want of shoes had made them march "
        "barefoot. Then the 4th Division was left to besiege the little fortress of Olivenza, with about four hundred "
        "French inside, and on 15 April it surrendered.[[cite:f19c-rwf1-1811]]",
        "Fresh men came out from the 2nd battalion in those weeks: nine officers, five sergeants and 198 rank and file. "
        "They were with the battalion on the hill a month later, when the Fusiliers turned the battle.[[cite:f19c-rwf1-1811]]",
        "## After the Fatal Hill",
        "On 18 May Soult drew back towards Llerena with a long convoy of wounded, and that same day the allies closed in "
        "on Badajoz again. Beresford left the army on 27 May, and his successor, Major-General Rowland Hill, was given a "
        "most cordial welcome by the 4th Division when he reached it at Almendralejo.[[cite:f19c-rwf1-1811]]",
        "The cost of Albuera showed in the numbers. The battalion now had 21 officers, 19 sergeants, 9 drummers and 327 "
        "rank and file fit for duty at headquarters; thirteen wounded officers and 232 men had gone to the rear. By 21 "
        "June, posted at Torre de Mouro to guard the road into Portugal, it had 463 men of all ranks.[[cite:f19c-rwf1-1811]]",
        "The men who had held the hill had earned their reward. Writing from Elvas in June, General Lowry Cole claimed for his "
        "Fusiliers the same mark of favour that Hoghton’s brigade had been given, for their conduct that day, he wrote, "
        "‘was as distinguished for gallantry and steadiness as that of their rivals’. Sergeant David Scott of the 23rd "
        "was made an ensign in the 11th Foot on 18 July, and two sergeants of the 7th were raised in the same way.[[cite:f19c-rwf1-1811]]",
        "## Filling the Ranks",
        "In the summer the battalion went into cantonments at Estremoz. Lieutenant Watkin Wynne died there on 1 August, "
        "one more of the officers the regiment lost that year. Before the end of the month, more men came out from the 2nd "
        "battalion, among them a young officer named B. Llewelyn and 246 rank and file, and the strength of the battalion "
        "rose again to 597.[[cite:f19c-rwf1-1811]]",
        "So the 23rd was made whole for the battles still to come. Albuera was only the first of a long line of honours "
        "won by the 1st battalion in the Peninsula: after it came Badajoz, Salamanca, Vittoria, the Pyrenees, Nivelle, "
        "Orthes and Toulouse, and then, in 1815, Waterloo.[[cite:f19c-rwf1-honours]]",
        "Yet the first of them all was the one won on the hill above the river Albuera, where the "
        "Welsh Fusiliers closed on their enemies through the iron tempest, and where a corporal ended the day in command of "
        "a company.[[cite:f19c-rwf1-honours,b3k-alb-cary]]",
    ],
    cy=[
        "## Yn droednoeth i Badajoz",
        "Perthynai’r botymau a geir o hyd ar y bryn yn Albuera i ddynion a fu’n gorymdeithio’n galed i gyrraedd yno. Ym "
        "Mawrth 1811 anfonodd Wellington y Marsial Beresford, gyda’r 4edd Adran a’r Ffiwsilwyr Cymreig ynddi, i adennill "
        "caer Badajoz, a gipiwyd gan y Ffrancwyr. Cyrhaeddodd yr adran Portalegre ar 22 Mawrth mewn cyflwr truenus: roedd "
        "llawer o’r dynion heb esgidiau, a channoedd wedi syrthio allan ar y ffordd.[[cite:f19c-rwf1-1811]]",
        "Ar 25 Mawrth cyfrifai’r bataliwn 32 swyddog, 25 rhingyll, 13 drymiwr a 503 o filwyr cyffredin yn bresennol ac yn "
        "holliach. O gwmpas Elvas cafodd yr adran seibiant byr, yn dal i ddioddef o draed dolurus, am fod prinder esgidiau "
        "wedi’u gorfodi i orymdeithio’n droednoeth. Yna gadawyd y 4edd Adran i warchae ar gaer fach Olivenza, gyda thua "
        "phedwar cant o Ffrancwyr ynddi, ac ar 15 Ebrill fe ildiodd.[[cite:f19c-rwf1-1811]]",
        "Daeth dynion newydd o’r 2il fataliwn yn yr wythnosau hynny: naw swyddog, pum rhingyll a 198 o filwyr cyffredin. "
        "Roeddent gyda’r bataliwn ar y bryn fis yn ddiweddarach, pan drodd y Ffiwsilwyr y frwydr.[[cite:f19c-rwf1-1811]]",
        "## Wedi’r bryn angheuol",
        "Ar 18 Mai ciliodd Soult tua Llerena gyda chonfoi hir o glwyfedigion, a’r un diwrnod caeodd y cynghreiriaid am "
        "Badajoz eto. Gadawodd Beresford y fyddin ar 27 Mai, a chafodd ei olynydd, yr Uwchfrigadydd Rowland Hill, groeso "
        "cynnes iawn gan y 4edd Adran pan gyrhaeddodd hi yn Almendralejo.[[cite:f19c-rwf1-1811]]",
        "Dangosai’r niferoedd gost Albuera. Bellach roedd gan y bataliwn 21 swyddog, 19 rhingyll, 9 drymiwr a 327 o filwyr "
        "cyffredin yn holliach yn y pencadlys; roedd tri ar ddeg o swyddogion clwyfedig a 232 o ddynion wedi mynd i’r cefn. "
        "Erbyn 21 Mehefin, wedi’i osod yn Torre de Mouro i warchod y ffordd i Bortiwgal, roedd ganddo 463 o ddynion o bob "
        "rheng.[[cite:f19c-rwf1-1811]]",
        "Roedd y dynion a ddaliodd y bryn wedi ennill eu gwobr. Gan ysgrifennu o Elvas ym mis Mehefin, hawliodd y Cadfridog Lowry Cole i’w "
        "Ffiwsilwyr yr un arwydd o ffafr ag a roddwyd i frigâd Hoghton, oherwydd bod eu hymddygiad y diwrnod hwnnw, meddai, "
        "yr un mor nodedig am ddewrder a chadernid â’r eiddo eu cystadleuwyr. Gwnaed y Rhingyll David Scott o’r 23ain yn "
        "ensign yn yr 11eg Catrawd ar 18 Gorffennaf, a dyrchafwyd dau ringyll o’r 7fed yn yr un modd.[[cite:f19c-rwf1-1811]]",
        "## Llenwi’r rhengoedd",
        "Yn yr haf aeth y bataliwn i wersylloedd yn Estremoz. Bu farw’r Is-gapten Watkin Wynne yno ar 1 Awst, un arall o’r "
        "swyddogion a gollodd y gatrawd y flwyddyn honno. Cyn diwedd y mis daeth rhagor o ddynion o’r 2il fataliwn, yn eu "
        "plith swyddog ifanc o’r enw B. Llewelyn a 246 o filwyr cyffredin, a chododd nerth y bataliwn eto i 597.[[cite:f19c-rwf1-1811]]",
        "Felly gwnaed y 23ain yn gyflawn ar gyfer y brwydrau a oedd eto i ddod. Dim ond y gyntaf o res hir o anrhydeddau a "
        "enillodd y bataliwn cyntaf yn y Penrhyn oedd Albuera: ar ei hôl daeth Badajoz, Salamanca, Vittoria, y Pyreneau, "
        "Nivelle, Orthes a Toulouse, ac yna, yn 1815, Waterloo.[[cite:f19c-rwf1-honours]]",
        "Ond y cyntaf ohonynt i gyd oedd yr un a enillwyd ar y bryn uwchben afon Albuera, lle caeodd y "
        "Ffiwsilwyr Cymreig ar eu gelynion drwy’r storm haearn, a lle gorffennodd corporal y dydd yn arwain "
        "cwmni.[[cite:f19c-rwf1-honours,b3k-alb-cary]]",
    ],
)

# ---------------------------------------------------------------- John Hanbury
_c("f19c-dwb-hanbury", ("DWB", "Y Bywgraffiadur"), "HANBURY family, of Pontypool, industrialists", _DWB,
   ("John Hanbury II inherited the Pontypool estate and ironworks on his father’s death in 1704; his first wife, Albina, "
    "daughter of John Selwyn of Gloucestershire, died in 1702; soon after his marriage in 1701 he began to enlarge Park "
    "House, Pontypool, which his father had built in 1659; Edward Allgood’s name is linked with improvements in wire-drawing "
    "and in the tinning of plates; in July 1703 he married Bridget, eldest daughter of Sir Edward Ayscough of Stallingborough, "
    "Lincolnshire, with a fortune of £10,000; her friendship with Sarah Churchill, duchess of Marlborough, brought him into "
    "friendship with the Churchills and into prominence in politics; he was an executor of the duke of Marlborough’s will, "
    "for which the widow gave him a service of plate and his wife pearls; in 1720 he gained £70,000 by the legacy of his "
    "friend Charles Williams of Caerleon, and with part of it bought Coldbrook House near Abergavenny, the old mansion of the "
    "Herberts, for his fourth son Charles Hanbury, later Charles Hanbury Williams; after the crash of the South Sea Company "
    "he was elected one of its new directors; at first an ardent Whig, he later opposed Walpole on a number of important "
    "bills; his widow died on 26 September 1741 and was buried at Trevethin, and her letters show her keen personal "
    "interest in the tinplate industry at Pontypool; the works passed to Capel Hanbury (1707–1765) and then to John "
    "Hanbury III (1744–1784), who took full advantage of his grandfather’s improvements; the third John’s son Charles took "
    "the name Tracy in 1798 and was made Baron Sudeley in 1838, and his wife inherited Gregynog in Montgomeryshire.",
    "Etifeddodd John Hanbury II ystad a gwaith haearn Pont-y-pŵl ar farw ei dad yn 1704; bu farw ei wraig gyntaf, Albina, "
    "merch John Selwyn o swydd Gaerloyw, yn 1702; yn fuan wedi’i briodas yn 1701 dechreuodd helaethu Park House, "
    "Pont-y-pŵl, a godwyd gan ei dad yn 1659; cysylltir enw Edward Allgood â gwelliannau mewn tynnu gwifren a thunio "
    "platiau; ym Mehefin 1703 priododd Bridget, merch hynaf Syr Edward Ayscough o Stallingborough, swydd Lincoln, gyda "
    "ffortiwn o £10,000; daeth ei chyfeillgarwch hi â Sarah Churchill, duges Marlborough, ag ef i gyfeillgarwch â’r "
    "Churchilliaid ac i amlygrwydd mewn gwleidyddiaeth; bu’n un o ysgutorion ewyllys dug Marlborough, a rhoddodd y weddw "
    "lestri arian iddo a pherlau i’w wraig; yn 1720 cafodd £70,000 trwy gymynrodd ei gyfaill Charles Williams o Gaerllion, "
    "a chyda rhan ohono prynodd Coldbrook House ger y Fenni, hen blasty’r Herbertiaid, i’w bedwerydd mab Charles Hanbury, "
    "wedyn Charles Hanbury Williams; wedi chwalfa Cwmni Môr y De fe’i hetholwyd yn un o’i gyfarwyddwyr newydd; Chwig brwd ar "
    "y dechrau, gwrthwynebodd Walpole wedyn ar nifer o fesurau pwysig; bu farw ei weddw ar 26 Medi 1741 a’i chladdu yn "
    "Nhrefddyn, ac mae ei llythyrau’n dangos ei diddordeb personol brwd yn y diwydiant tunplat ym Mhont-y-pŵl; aeth y gwaith "
    "i Capel Hanbury (1707–1765) ac yna i John Hanbury III (1744–1784), a fanteisiodd yn llawn ar welliannau ei daid; "
    "cymerodd Charles, mab y trydydd John, yr enw Tracy yn 1798 a’i wneud yn Farwn Sudeley yn 1838, ac etifeddodd ei wraig "
    "Gregynog ym Maldwyn."),
   "https://biography.wales/article/s-HANB-URY-1664")

ADD["person:john-hanbury"] = dict(
    en=[
        "## Park House and a Fortune",
        "The tinplate that went out from Pontypool to the world was made on an estate that Hanbury built up. He "
        "inherited the Pontypool estate and its ironworks when his father died in 1704. Soon after his first marriage, in "
        "1701, he had begun to enlarge Park House, the home his father had built at Pontypool in 1659. His first wife, "
        "Albina, the daughter of John Selwyn of Gloucestershire, died in 1702.[[cite:f19c-dwb-hanbury]]",
        "In July 1703 he married again. His second wife was Bridget, the eldest daughter of Sir Edward Ayscough of "
        "Stallingborough in Lincolnshire, and she brought with her a fortune of £10,000. It was money and a marriage that "
        "would carry the ironmaster of Pontypool into the highest society of the age.[[cite:f19c-dwb-hanbury]]",
        "## Friend of the Marlboroughs",
        "Bridget was a friend of Sarah Churchill, duchess of Marlborough, and through her John Hanbury became a friend of "
        "the whole Churchill family and a figure of note in politics. He was one of the executors of the will of the great "
        "duke of Marlborough, and for that service the duchess gave him a service of plate, and his wife a gift of "
        "pearls.[[cite:f19c-dwb-hanbury]]",
        "Friendship in Wales brought him wealth as well. In 1720 his friend Charles Williams of Caerleon left him a legacy "
        "of £70,000. With part of it Hanbury bought Coldbrook House, near Abergavenny, the old mansion of the Herberts, for "
        "his fourth son Charles, who was known afterwards as Charles Hanbury "
        "Williams.[[cite:f19c-dwb-hanbury]]",
        "## A Whig in Hard Times",
        "That same year, 1720, the South Sea Company crashed. When the company was "
        "rebuilt after the crash, Hanbury was chosen as one of its new directors. In "
        "Parliament he began as an ardent Whig, but in later years he opposed Sir Robert Walpole on a number of important "
        "bills.[[cite:f19c-dwb-hanbury]]",
        "## The Hanburys After John",
        "Bridget lived on after her husband. She died on 26 September 1741 and was buried at Trevethin, and her "
        "letters show that she took a keen and personal interest in the tinplate works at Pontypool. It was a family "
        "business in every sense.[[cite:f19c-dwb-hanbury]]",
        "The works passed to their son Capel Hanbury, and after him to his eldest son, John Hanbury III, who took full "
        "advantage of his grandfather’s improvements. Of all the men who worked with the first John, Edward Allgood’s name "
        "is joined not only with the tinning of plates but also with better ways of drawing wire.[[cite:f19c-dwb-hanbury]]",
        "One branch of the family went north. The third John’s son Charles took the added name of Tracy in 1798, and in "
        "1838 he was made Baron Sudeley. His wife inherited Gregynog in Montgomeryshire, and the Hanbury Tracys became "
        "prominent in the public life of that county.[[cite:f19c-dwb-hanbury]]",
        "The works itself stayed in the family for a long time. Hanburys had held iron at Pontypool since Richard Hanbury "
        "took a small ironworks for osmund iron there in 1578, and by the middle of the eighteenth century, with its "
        "tinplating, the works was one of the most important in Europe. The Hanburys kept it until 1860.[[cite:g09-coflein-pontypool]]",
        "So the name of the man who set up the rolling mill at Pontypool spread across Wales, from the hills of Gwent to "
        "the vale of the Severn, as the trade he founded spread across the south.[[cite:f19c-dwb-hanbury]]",
    ],
    cy=[
        "## Park House a ffortiwn",
        "Gwnaed y tunplat a aeth o Bont-y-pŵl i’r byd ar ystad a ddatblygodd Hanbury. Etifeddodd ystad "
        "Pont-y-pŵl a’i gwaith haearn pan fu farw ei dad yn 1704. Yn fuan wedi’i briodas gyntaf, yn 1701, roedd wedi "
        "dechrau helaethu Park House, y cartref a gododd ei dad ym Mhont-y-pŵl yn 1659. Bu farw ei wraig gyntaf, Albina, "
        "merch John Selwyn o swydd Gaerloyw, yn 1702.[[cite:f19c-dwb-hanbury]]",
        "Ym Mehefin 1703 priododd eto. Ei ail wraig oedd Bridget, merch hynaf Syr Edward Ayscough o Stallingborough yn swydd "
        "Lincoln, a daeth â ffortiwn o £10,000 gyda hi. Roedd yn arian ac yn briodas a fyddai’n mynd â meistr haearn "
        "Pont-y-pŵl i gymdeithas uchaf yr oes.[[cite:f19c-dwb-hanbury]]",
        "## Cyfaill y Marlborough",
        "Roedd Bridget yn gyfaill i Sarah Churchill, duges Marlborough, a thrwyddi hi daeth John Hanbury yn gyfaill i’r "
        "teulu Churchill cyfan ac yn ŵr o bwys mewn gwleidyddiaeth. Bu’n un o ysgutorion ewyllys y dug Marlborough mawr, ac "
        "am y gwasanaeth hwnnw rhoddodd y dduges lestri arian iddo, a rhodd o berlau i’w wraig.[[cite:f19c-dwb-hanbury]]",
        "Daeth cyfeillgarwch yng Nghymru â chyfoeth iddo hefyd. Yn 1720 gadawodd ei gyfaill Charles Williams o Gaerllion "
        "gymynrodd o £70,000 iddo. Gyda rhan ohono prynodd Hanbury Coldbrook House, ger y Fenni, hen blasty’r Herbertiaid, "
        "i’w bedwerydd mab Charles, a adwaenid wedyn fel Charles Hanbury "
        "Williams.[[cite:f19c-dwb-hanbury]]",
        "## Chwig mewn amser caled",
        "Yr un flwyddyn, 1720, chwalodd Cwmni Môr y De. Pan ailgodwyd y cwmni wedi’r "
        "chwalfa, dewiswyd Hanbury yn un o’i gyfarwyddwyr newydd. Yn y "
        "Senedd dechreuodd fel Chwig brwd, ond yn ei flynyddoedd olaf gwrthwynebodd Syr Robert Walpole ar nifer o fesurau "
        "pwysig.[[cite:f19c-dwb-hanbury]]",
        "## Yr Hanburys wedi John",
        "Bu Bridget fyw ar ôl ei gŵr. Bu farw ar 26 Medi 1741 a’i chladdu yn Nhrefddyn, ac mae ei llythyrau’n "
        "dangos iddi gymryd diddordeb brwd a phersonol yng ngwaith tunplat Pont-y-pŵl. Busnes teuluol ydoedd ym mhob "
        "ystyr.[[cite:f19c-dwb-hanbury]]",
        "Aeth y gwaith i’w mab Capel Hanbury, ac ar ei ôl ef i’w fab hynaf, John Hanbury III, a fanteisiodd yn llawn ar "
        "welliannau ei daid. O’r holl ddynion a weithiodd gyda’r John cyntaf, cysylltir enw Edward Allgood nid yn unig â "
        "thunio platiau ond hefyd â ffyrdd gwell o dynnu gwifren.[[cite:f19c-dwb-hanbury]]",
        "Aeth un gangen o’r teulu i’r gogledd. Cymerodd Charles, mab y trydydd John, yr enw ychwanegol Tracy yn 1798, ac yn "
        "1838 fe’i gwnaed yn Farwn Sudeley. Etifeddodd ei wraig Gregynog ym Maldwyn, a daeth yr Hanbury Tracys yn amlwg ym "
        "mywyd cyhoeddus y sir honno.[[cite:f19c-dwb-hanbury]]",
        "Arhosodd y gwaith ei hun yn y teulu am amser hir. Bu gan yr Hanburys haearn ym Mhont-y-pŵl er pan gafodd Richard "
        "Hanbury waith haearn bychan i wneud haearn osmwnd yno yn 1578, ac erbyn canol y ddeunawfed ganrif, gyda’i blatio "
        "tun, roedd y gwaith yn un o’r pwysicaf yn Ewrop. Daliodd yr Hanburys ef hyd 1860.[[cite:g09-coflein-pontypool]]",
        "Felly lledodd enw’r gŵr a gododd y felin rolio ym Mhont-y-pŵl ar draws Cymru, o fryniau Gwent i ddyffryn Hafren, "
        "wrth i’r fasnach a sefydlodd ledu ar draws y de.[[cite:f19c-dwb-hanbury]]",
    ],
)

# ---------------------------------------------------------------- William Mathias
_c("f19c-ind-mathias", ("The Independent", "The Independent"), "Obituary: Professor William Mathias",
   ("The Independent, August 1992", "The Independent, Awst 1992"),
   ("At Aberystwyth he first studied French, English and Philosophy, not music, and was in all essentials self-taught as a "
    "composer; the Flute and Clarinet Sonatina (1957) already shows his idiom; at the Royal Academy his contemporaries "
    "included Cornelius Cardew and Harrison Birtwistle, and he experimented for a time with serialism before recognising "
    "it as a blind alley; the Divertimento for Strings (1958) enjoyed wide and immediate success; in the 1960s he had "
    "commissions from most leading British festivals, including Cheltenham, Aldeburgh and the Three Choirs; he drew on the "
    "Welsh side of his background in works such as Culhwch and Olwen (1971); he believed with Britten that ‘composers "
    "should be useful, and to the living’, and was renowned for meeting deadlines; his first anthems were written in the "
    "early 1960s for friends connected with Welsh cathedrals; the 1981 wedding anthem was written, at the Prince’s wish, so "
    "as not to be beyond most good church choirs; the masque Jonah, with Charles Causley (1988), was an immediate success in "
    "Britain and the United States; the Second and Third Symphonies (1983, 1991), the Organ Concerto (1984) and Violin "
    "Concerto (1991); his last major orchestral work, In Arcadia, was first performed in Aberystwyth in 1992; he was given "
    "an honorary doctorate by Westminster Choir College, Princeton, in 1988; up to two days before his death he was working "
    "on a new symphony for the Santa Fe Symphony Orchestra.",
    "Yn Aberystwyth astudiodd Ffrangeg, Saesneg ac Athroniaeth i ddechrau, nid cerddoriaeth, ac o ran hanfod dysgodd "
    "gyfansoddi ei hun; mae’r Sonatina i Ffliwt a Chlarinét (1957) eisoes yn dangos ei idiom; yn yr Academi roedd Cornelius "
    "Cardew a Harrison Birtwistle ymysg ei gyfoedion, ac arbrofodd am gyfnod â chyfresiaeth cyn ei gweld yn ffordd bengaead; "
    "cafodd y Divertimento i Linynnau (1958) lwyddiant eang ac ar unwaith; yn y 1960au cafodd gomisiynau gan y rhan fwyaf o "
    "brif wyliau Prydain, gan gynnwys Cheltenham, Aldeburgh a’r Tair Côr; tynnodd ar ochr Gymreig ei gefndir mewn gweithiau "
    "fel Culhwch and Olwen (1971); credai gyda Britten y dylai cyfansoddwyr fod yn ddefnyddiol, ac i’r byw, ac roedd yn "
    "enwog am gwrdd â therfynau amser; ysgrifennodd ei anthemau cyntaf yn gynnar yn y 1960au i gyfeillion a oedd ynghlwm "
    "wrth eglwysi cadeiriol Cymru; ysgrifennwyd anthem briodas 1981, ar ddymuniad y Tywysog, fel na fyddai y tu hwnt i’r "
    "rhan fwyaf o gorau eglwys da; bu’r masg Jonah, gyda Charles Causley (1988), yn llwyddiant ar unwaith ym Mhrydain a’r "
    "Unol Daleithiau; yr Ail a’r Drydedd Symffoni (1983, 1991), y Concerto Organ (1984) a’r Concerto Ffidil (1991); "
    "perfformiwyd ei waith cerddorfaol mawr olaf, In Arcadia, gyntaf yn Aberystwyth yn 1992; cafodd ddoethuriaeth er "
    "anrhydedd gan Goleg Côr Westminster, Princeton, yn 1988; hyd at ddeuddydd cyn ei farw roedd yn gweithio ar symffoni "
    "newydd i Gerddorfa Symffoni Santa Fe."),
   "https://www.independent.co.uk/news/people/obituary-professor-william-mathias-1536526.html")

_c("f19c-duffie-mathias", ("Bruce Duffie", "Bruce Duffie"), "William Mathias Interview with Bruce Duffie",
   ("Bruce Duffie, interview in Chicago, December 1985", "Bruce Duffie, cyfweliad yn Chicago, Rhagfyr 1985"),
   ("Interviewed in Chicago in December 1985, when he was Featured Composer and Guest Conductor of the William Ferris "
    "Chorale, Mathias said ‘I consider myself to be a Welsh composer’, and that ‘Wales is a very small part of Britain, and "
    "it’s a small part of Europe, and yet it’s actually a very lively one. And that’s why I choose to live there’; he said "
    "that as a boy in Wales there was very little in the way of professional orchestras, and that without the radio it "
    "would have been very difficult; of the royal wedding anthem he said it was a great privilege and that it was "
    "marvellous that a member of the royal family wanted something new for his wedding, which would have been thought normal in Handel’s day.",
    "Mewn cyfweliad yn Chicago yn Rhagfyr 1985, pan oedd yn Gyfansoddwr Nodwedd ac yn Arweinydd Gwadd y William Ferris "
    "Chorale, dywedodd Mathias ei fod yn ystyried ei hun yn gyfansoddwr Cymreig, a bod Cymru’n rhan fach iawn o Brydain ac "
    "o Ewrop, ac eto’n un fywiog iawn, a dyna pam y dewisai fyw yno; dywedodd nad oedd fawr ddim cerddorfeydd proffesiynol "
    "pan oedd yn fachgen yng Nghymru, ac y byddai wedi bod yn anodd iawn heb y radio; am anthem y briodas frenhinol "
    "dywedodd ei bod yn fraint fawr a’i bod yn wych fod aelod o’r teulu brenhinol am gael rhywbeth newydd i’w briodas, peth a fyddai’n arferol yn nyddiau Handel."),
   "https://www.kcstudio.com/Mathias.html")

ADD["person:william-mathias"] = dict(
    en=[
        "## A Boy Without Orchestras",
        "The town of Hywel Dda’s laws gave Mathias his first home and his music, but not an orchestra. As he remembered it "
        "years later, when he was a young boy in Wales there was very little in the way of professional orchestras, and "
        "without the radio it would have been very hard for a young composer to hear the music he needed.[[cite:f19c-duffie-mathias]]",
        "He went to Aberystwyth at first to read French, English and Philosophy, not music, and in all essentials he taught "
        "himself to compose. Much of what he wrote there he was glad to own at the end of his life, and the Flute and "
        "Clarinet Sonatina of 1957 already has the sound that would make him famous.[[cite:f19c-ind-mathias]]",
        "## Finding His Voice",
        "At the Royal Academy in London his fellow students included Cornelius Cardew and Harrison Birtwistle, and for a "
        "time Mathias tried a complex kind of serial music. He soon saw it as a blind alley, and it made him surer of his "
        "own style: crisp, dancing rhythms, clear classical shapes and harmony rooted in a key. The Divertimento for "
        "Strings, written in London in 1958, had a wide and immediate success.[[cite:f19c-ind-mathias]]",
        "Back at Bangor in the 1960s he was asked for new works by most of the great British festivals, Cheltenham, "
        "Aldeburgh and the Three Choirs among them. He drew too on the Welsh side of his inheritance, in works such as "
        "Culhwch and Olwen of 1971, which brought new life to the music of Wales.[[cite:f19c-ind-mathias]]",
        "## Music to Be Used",
        "He held, with Benjamin Britten, that ‘composers should be useful, and to the living’. He worked with great "
        "discipline, was known for always meeting his deadlines, and wrote gladly for every kind of need. His first "
        "anthems were written in the early 1960s for friends at the cathedrals of Wales, and his lively writing for voices "
        "was soon sung all over the English-speaking world.[[cite:f19c-ind-mathias]]",
        "The royal wedding anthem of 1981 was written, at the Prince’s own wish, so as not to be beyond the reach of most "
        "good church choirs, and it has stayed a favourite with them ever since. Mathias called it a great privilege, and "
        "said it was marvellous that a member of the royal family wanted something new for his wedding, as would have been "
        "thought normal in Handel’s day.[[cite:f19c-ind-mathias,f19c-duffie-mathias]]",
        "## A Welsh Composer to the World",
        "In his last decade his music was loved in the choirs of America. He went there often, and in 1988 Westminster "
        "Choir College at Princeton gave him an honorary doctorate. The same year his masque Jonah, written with the poet "
        "Charles Causley, was an immediate success in Britain and the United States.[[cite:f19c-ind-mathias]]",
        "Asked in Chicago whether he thought of himself as British or Welsh, he answered: ‘I consider myself to be a Welsh "
        "composer’. Wales, he said, ‘is a very small part of Britain, and it’s a small part of Europe, and yet it’s "
        "actually a very lively one. And that’s why I choose to live there.’[[cite:f19c-duffie-mathias]]",
        "The great works kept coming: the Second and Third Symphonies of 1983 and 1991, the Organ Concerto of 1984 and the "
        "Violin Concerto of 1991. His last large orchestral work, In Arcadia, was first heard in Aberystwyth, where he had "
        "begun, in the year he died, and up to two days before his death he was writing a new symphony for the orchestra "
        "of Santa Fe.[[cite:f19c-ind-mathias]]",
    ],
    cy=[
        "## Bachgen heb gerddorfeydd",
        "Rhoddodd tref cyfreithiau Hywel Dda ei gartref cyntaf a’i gerddoriaeth i Mathias, ond nid cerddorfa. Fel y cofiai "
        "flynyddoedd wedyn, pan oedd yn fachgen ifanc yng Nghymru nid oedd fawr ddim cerddorfeydd proffesiynol, a heb y "
        "radio byddai wedi bod yn anodd iawn i gyfansoddwr ifanc glywed y gerddoriaeth yr oedd ei hangen arno.[[cite:f19c-duffie-mathias]]",
        "Aeth i Aberystwyth i ddechrau i astudio Ffrangeg, Saesneg ac Athroniaeth, nid cerddoriaeth, ac o ran hanfod dysgodd "
        "ei hun i gyfansoddi. Roedd yn falch o arddel llawer o’r hyn a ysgrifennodd yno ar ddiwedd ei oes, ac mae gan y "
        "Sonatina i Ffliwt a Chlarinét o 1957 eisoes y sain a fyddai’n ei wneud yn enwog.[[cite:f19c-ind-mathias]]",
        "## Dod o hyd i’w lais",
        "Yn yr Academi Frenhinol yn Llundain roedd Cornelius Cardew a Harrison Birtwistle ymysg ei gyd-fyfyrwyr, ac am gyfnod "
        "rhoddodd Mathias gynnig ar fath cymhleth o gerddoriaeth gyfresol. Buan y gwelodd mai ffordd bengaead ydoedd, a "
        "gwnaeth hynny ef yn sicrach o’i arddull ei hun: rhythmau sionc, dawnsiol, ffurfiau clasurol clir a harmoni wedi’i "
        "gwreiddio mewn cywair. Cafodd y Divertimento i Linynnau, a ysgrifennwyd yn Llundain yn 1958, lwyddiant eang ac ar "
        "unwaith.[[cite:f19c-ind-mathias]]",
        "Yn ôl ym Mangor yn y 1960au gofynnwyd iddo am weithiau newydd gan y rhan fwyaf o wyliau mawr Prydain, Cheltenham, "
        "Aldeburgh a’r Tair Côr yn eu plith. Tynnodd hefyd ar ochr Gymreig ei etifeddiaeth, mewn gweithiau fel Culhwch and "
        "Olwen o 1971, a ddaeth â bywyd newydd i gerddoriaeth Cymru.[[cite:f19c-ind-mathias]]",
        "## Cerddoriaeth i’w defnyddio",
        "Credai, gyda Benjamin Britten, y dylai cyfansoddwyr fod yn ddefnyddiol, ac i’r byw. Gweithiai â disgyblaeth fawr, "
        "roedd yn adnabyddus am gwrdd â’i derfynau amser bob tro, ac ysgrifennai’n llawen at bob math o angen. Ysgrifennodd ei "
        "anthemau cyntaf yn gynnar yn y 1960au i gyfeillion yn eglwysi cadeiriol Cymru, a buan y cenid ei ysgrifennu bywiog "
        "i leisiau drwy’r byd Saesneg ei iaith.[[cite:f19c-ind-mathias]]",
        "Ysgrifennwyd anthem y briodas frenhinol yn 1981, ar ddymuniad y Tywysog ei hun, fel na fyddai y tu hwnt i gyrraedd y "
        "rhan fwyaf o gorau eglwys da, ac mae wedi aros yn ffefryn ganddynt byth oddi ar hynny. Galwodd Mathias hi’n fraint "
        "fawr, a dywedodd ei bod yn wych fod aelod o’r teulu brenhinol am gael rhywbeth newydd i’w briodas, fel y byddid wedi "
        "disgwyl yn nyddiau Handel.[[cite:f19c-ind-mathias,f19c-duffie-mathias]]",
        "## Cyfansoddwr Cymreig i’r byd",
        "Yn ei ddegawd olaf roedd corau America’n caru ei gerddoriaeth. Âi yno’n aml, ac yn 1988 rhoddodd Coleg Côr "
        "Westminster yn Princeton ddoethuriaeth er anrhydedd iddo. Yr un flwyddyn bu ei fasg Jonah, a ysgrifennwyd gyda’r "
        "bardd Charles Causley, yn llwyddiant ar unwaith ym Mhrydain a’r Unol Daleithiau.[[cite:f19c-ind-mathias]]",
        "Pan ofynnwyd iddo yn Chicago a oedd yn ystyried ei hun yn Brydeiniwr neu’n Gymro, atebodd mai cyfansoddwr Cymreig "
        "ydoedd. Rhan fach iawn o Brydain yw Cymru, meddai, a rhan fach o Ewrop, ac eto mae’n un fywiog iawn, a dyna pam y "
        "dewisai fyw yno.[[cite:f19c-duffie-mathias]]",
        "Daliodd y gweithiau mawr i ddod: yr Ail a’r Drydedd Symffoni yn 1983 a 1991, y Concerto Organ yn 1984 a’r Concerto "
        "Ffidil yn 1991. Clywyd ei waith cerddorfaol mawr olaf, In Arcadia, gyntaf yn Aberystwyth, lle y dechreuodd, yn y "
        "flwyddyn y bu farw, a hyd at ddeuddydd cyn ei farw roedd yn ysgrifennu symffoni newydd i gerddorfa Santa "
        "Fe.[[cite:f19c-ind-mathias]]",
    ],
)

# ---------------------------------------------------------------- Lord Grey taken
_BRAD = ("A. G. Bradley, G. P. Putnam’s Sons, 1901", "A. G. Bradley, G. P. Putnam’s Sons, 1901")
_c("f19c-brad-croesau", ("A. G. Bradley, 1901", "A. G. Bradley, 1901"),
   "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter IV (pp. 110–112): Glyndwr and Lord Grey of Ruthin",
   _BRAD,
   ("The Greys had been in the Vale of Clwyd for over a hundred years, the first planted at Ruthin by the King at Edward’s "
    "conquest; the great Red Castle at Ruthin, ‘Castell y Gwern Loch’, rose in Edward’s time beside the upper Clwyd; "
    "around it, as at Denbigh, Conwy and Caernarfon, English soldiers, tradesmen, clerks and gentlemen had settled under "
    "favourable charters; Welsh and English pleaded before the lordship courts, and both laws were in theory administered; "
    "the common of Croesau, on the wild upland between the Dee valley and the watershed of the Clwyd, had belonged to "
    "Owain’s estate of Glyndyfrdwy; in Richard II’s time Grey took it, Owain carried the dispute peacefully to the King’s "
    "court in London and won his suit, and Grey had to withdraw; under the new King, Grey drove Owain’s people off it "
    "again.",
    "Bu’r Greys yn Nyffryn Clwyd ers dros gan mlynedd, y cyntaf wedi’i osod yn Rhuthun gan y Brenin adeg concwest Edward; "
    "cododd y Castell Coch mawr yn Rhuthun, ‘Castell y Gwern Loch’, yn amser Edward wrth flaenddyfroedd Clwyd; o’i gwmpas, "
    "fel yn Ninbych, Conwy a Chaernarfon, ymsefydlodd milwyr, masnachwyr, clercod a boneddigion o Saeson dan siarteri "
    "ffafriol; plediai Cymry a Saeson gerbron llysoedd yr arglwyddiaeth, a gweinyddid y ddwy gyfraith mewn egwyddor; roedd "
    "comin Croesau, ar yr ucheldir gwyllt rhwng dyffryn Dyfrdwy a gwahanfa ddŵr Clwyd, yn perthyn i ystad Owain yng "
    "Nglyndyfrdwy; yn amser Rhisiart II cymerodd Grey ef, aeth Owain â’r anghydfod yn heddychlon i lys y Brenin yn "
    "Llundain ac ennill ei achos, a bu’n rhaid i Grey dynnu’n ôl; dan y Brenin newydd gyrrodd Grey bobl Owain oddi arno "
    "eto."),
   "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

_c("f19c-brad-ransom", ("A. G. Bradley, 1901", "A. G. Bradley, 1901"),
   "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter V (pp. 157–159 and 165): Grey held to ransom",
   _BRAD,
   ("The commission to treat for the ransom was made up of Sir William de Roos, Sir Richard de Grey, Sir William de "
    "Willoughby, Sir William de Zouche, Sir Hugh Hals and six others; the Bishop of London and others were ordered to sell "
    "the manor of Hertleigh in Kent, and Grey was excused for six years from the tax then laid on absentee Irish landowners, "
    "one-third of their rentals; his Ruthin property had been destroyed by Owain; Hardyng’s verse: ‘Scone after was the "
    "same Lord Grey in feelde / Fightyng taken and holden prisoner, / By Owayne...’; meanwhile Owain was sending letters to "
    "the King of Scotland and the native lords of Ireland seeking their aid, and David ap Ieuan Goch, a knight of "
    "Cardiganshire who had fought for twenty years against the Saracens, was sent on Owain’s behalf by the King of France "
    "to the King of Scotland, but was taken by English sailors and held in the Tower of London; in 1402 Owain swept down "
    "the Vale of Clwyd, making a final clearance of Grey’s property, but spared the lordship of Denbigh, though its owners were still his open enemies, a choice Bradley reads in the light of Owain’s later dealings with the Mortimers; Grey had to agree never to bear arms against Owain for the rest of his life.",
    "Roedd y comisiwn i drafod y pridwerth yn cynnwys Syr William de Roos, Syr Richard de Grey, Syr William de Willoughby, "
    "Syr William de Zouche, Syr Hugh Hals a chwech arall; gorchmynnwyd Esgob Llundain ac eraill i werthu maenor Hertleigh "
    "yng Nghaint, ac esgusodwyd Grey am chwe blynedd rhag y dreth a osodwyd ar dirfeddianwyr absennol yn Iwerddon, traean "
    "o’u rhenti; roedd ei eiddo yn Rhuthun wedi’i ddinistrio gan Owain; pennill Hardyng: ‘Scone after was the same Lord "
    "Grey in feelde / Fightyng taken and holden prisoner, / By Owayne...’; yn y cyfamser anfonai Owain lythyrau at Frenin "
    "yr Alban ac arglwyddi brodorol Iwerddon yn gofyn am eu cymorth, ac anfonwyd Dafydd ap Ieuan Goch, marchog o sir "
    "Aberteifi a fu’n ymladd am ugain mlynedd yn erbyn y Saraseniaid, ar ran Owain gan Frenin Ffrainc at Frenin yr Alban, "
    "ond fe’i daliwyd gan forwyr Seisnig a’i gadw yn Nhŵr Llundain; yn 1402 ysgubodd Owain i lawr Dyffryn Clwyd, gan "
    "glirio eiddo Grey am y tro olaf, ond arbedodd arglwyddiaeth Dinbych, er bod ei pherchnogion yn dal yn elynion agored iddo, dewis y mae Bradley yn ei ddarllen yng ngoleuni ymwneud Owain â’r Mortimeriaid wedyn; bu’n rhaid i Grey gytuno i beidio byth â dwyn arfau yn erbyn Owain am weddill ei oes."),
   "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

ADD["battle:grey1402"] = dict(
    en=[
        "## The Common of Croesau",
        "To hold both Reginald Grey and Edmund Mortimer was a great thing, but to hold Grey was something more: it settled "
        "an old account. The Greys had been in the Vale of Clwyd for over a hundred years. The first of them had been "
        "planted at Ruthin by the king at the conquest of Edward I, and the great Red Castle, Castell y Gwern Loch, had "
        "risen in Edward’s time beside the upper waters of the Clwyd.[[cite:f19c-brad-croesau]]",
        "Around the castle, as at Denbigh, Conwy and Caernarfon, English soldiers, tradesmen, clerks and gentlemen had "
        "settled under charters from the king. The Cymry and the English alike pleaded before the courts of the lordship, and in "
        "theory both Welsh and English law were kept there. Grey’s lordship bordered on Owain’s own lands.[[cite:f19c-brad-croesau]]",
        "Between them, on the wild upland between the valley of the Dee and the watershed of the Clwyd, lay the common of "
        "Croesau. It had belonged to Owain’s estate of Glyndyfrdwy. In the reign of Richard II Grey took it for himself. "
        "Owain did not answer with force. He carried the dispute in a peaceful and orderly way to the king’s court in "
        "London, won his suit, and Grey was made to withdraw his people. Under the new king, Henry IV, Grey drove Owain’s "
        "people off the land once more.[[cite:f19c-brad-croesau]]",
        "## The Commissioners and the Price",
        "That was the quarrel that ended with Grey a prisoner in Snowdonia. When the king at last moved to free him, in "
        "the October after the capture, his commission was a weighty one: Sir William de Roos, Sir Richard de Grey, Sir "
        "William de Willoughby, Sir William de Zouche, Sir Hugh Hals and six others.[[cite:f19c-brad-ransom]]",
        "The Bishop of London and others were ordered to sell Grey’s manor of Hertleigh in Kent, and Grey was let off for "
        "six years from a heavy tax then laid on landowners who lived away from their Irish estates, a third of all their "
        "rents. His property at Ruthin had already been laid waste by Owain. The rhyming chronicler John Hardyng set the "
        "story down in verse: ‘Scone after was the same Lord Grey in feelde / Fightyng taken and holden prisoner, / By "
        "Owayne’.[[cite:f19c-brad-ransom]]",
        "## Letters Over the Sea",
        "While Grey sat in Dolbadarn, Owain’s thoughts were travelling overseas. He sent letters to the king of Scotland "
        "and to the native lords of Ireland, asking for their help.[[cite:f19c-brad-ransom]]",
        "One of his envoys was a knight of Cardiganshire, Dafydd ap Ieuan Goch, who had fought for twenty years against the "
        "Saracens beside the Christians of the East. He was sent on Owain’s behalf by the king of France to the king of "
        "Scotland, but English sailors took him on the way, and he was held in the Tower of London.[[cite:f19c-brad-ransom]]",
        "## Down the Vale of Clwyd",
        "At home Owain made sure that Grey would trouble the north no more. In 1402 he swept down the Vale of Clwyd and "
        "made a final clearance of Grey’s lands. Yet he spared the lordship of Denbigh, though its lords were still his "
        "open enemies, a sign of the alliance with the Mortimers that was soon to come.[[cite:f19c-brad-ransom]]",
        "So the year 1402 closed with the man who had taken the common of Croesau a poor man, bound by agreement never to bear "
        "arms against Owain again, and with the lord of Glyndyfrdwy, who had once asked only for justice in a London court, "
        "master of the Vale where his old enemy had ruled.[[cite:f19c-brad-ransom,f19c-brad-croesau]]",
    ],
    cy=[
        "## Comin Croesau",
        "Roedd dal Reginald Grey ac Edmund Mortimer ill dau yn beth mawr, ond roedd dal Grey yn fwy na hynny: setlodd hen "
        "gyfrif. Bu’r Greys yn Nyffryn Clwyd ers dros gan mlynedd. Gosodwyd y cyntaf ohonynt yn Rhuthun gan y brenin adeg "
        "concwest Edward I, ac roedd y Castell Coch mawr, Castell y Gwern Loch, wedi codi yn amser Edward wrth flaenddyfroedd "
        "Clwyd.[[cite:f19c-brad-croesau]]",
        "O gwmpas y castell, fel yn Ninbych, Conwy a Chaernarfon, roedd milwyr, masnachwyr, clercod a boneddigion o Saeson wedi "
        "ymsefydlu dan siarteri gan y brenin. Plediai Cymry a Saeson fel ei gilydd gerbron llysoedd yr arglwyddiaeth, ac mewn "
        "egwyddor cedwid cyfraith Cymru a chyfraith Lloegr yno. Ffiniai arglwyddiaeth Grey â thiroedd Owain ei hun.[[cite:f19c-brad-croesau]]",
        "Rhyngddynt, ar yr ucheldir gwyllt rhwng dyffryn Dyfrdwy a gwahanfa ddŵr Clwyd, gorweddai comin Croesau. Roedd yn "
        "perthyn i ystad Owain yng Nglyndyfrdwy. Yn nheyrnasiad Rhisiart II cymerodd Grey ef iddo’i hun. Nid trwy rym yr "
        "atebodd Owain. Aeth â’r anghydfod mewn ffordd heddychlon a threfnus i lys y brenin yn Llundain, ennill ei achos, a "
        "gorfodwyd Grey i dynnu ei bobl yn ôl. Dan y brenin newydd, Harri IV, gyrrodd Grey bobl Owain oddi ar y tir unwaith "
        "eto.[[cite:f19c-brad-croesau]]",
        "## Y comisiynwyr a’r pris",
        "Dyna’r ffrae a ddaeth i ben â Grey yn garcharor yn Eryri. Pan symudodd y brenin o’r diwedd i’w ryddhau, yn yr Hydref "
        "wedi’i ddal, roedd ei gomisiwn yn un pwysfawr: Syr William de Roos, Syr Richard de Grey, Syr William de Willoughby, "
        "Syr William de Zouche, Syr Hugh Hals a chwech arall.[[cite:f19c-brad-ransom]]",
        "Gorchmynnwyd Esgob Llundain ac eraill i werthu maenor Grey yn Hertleigh yng Nghaint, ac esgusodwyd Grey am chwe "
        "blynedd rhag treth drom a osodwyd bryd hynny ar dirfeddianwyr a oedd yn byw i ffwrdd o’u hystadau yn Iwerddon, "
        "traean o’u holl renti. Roedd ei eiddo yn Rhuthun eisoes wedi’i anrheithio gan Owain. Rhoddodd y croniclwr John "
        "Hardyng yr hanes ar gân: ‘Scone after was the same Lord Grey in feelde / Fightyng taken and holden prisoner, / By "
        "Owayne’.[[cite:f19c-brad-ransom]]",
        "## Llythyrau dros y môr",
        "Tra eisteddai Grey yn Nolbadarn, roedd meddyliau Owain yn teithio dros y môr. Anfonodd lythyrau at frenin yr Alban "
        "ac at arglwyddi brodorol Iwerddon, yn gofyn am eu cymorth.[[cite:f19c-brad-ransom]]",
        "Un o’i genhadon oedd marchog o sir Aberteifi, Dafydd ap Ieuan Goch, a fu’n ymladd am ugain mlynedd yn erbyn y "
        "Saraseniaid ochr yn ochr â Christnogion y Dwyrain. Fe’i hanfonwyd ar ran Owain gan frenin Ffrainc at frenin yr Alban, "
        "ond daliwyd ef gan forwyr Seisnig ar y ffordd, a’i gadw yn Nhŵr Llundain.[[cite:f19c-brad-ransom]]",
        "## I lawr Dyffryn Clwyd",
        "Gartref gwnaeth Owain yn siŵr na fyddai Grey yn blino’r gogledd mwy. Yn 1402 ysgubodd i lawr Dyffryn Clwyd a chlirio "
        "tiroedd Grey am y tro olaf. Eto arbedodd arglwyddiaeth Dinbych, er bod ei harglwyddi’n dal yn elynion agored iddo, "
        "arwydd o’r gynghrair â’r Mortimeriaid a oedd i ddod cyn hir.[[cite:f19c-brad-ransom]]",
        "Felly daeth y flwyddyn 1402 i ben â’r gŵr a gymerodd gomin Croesau yn ddyn tlawd, wedi’i rwymo trwy gytundeb i beidio byth "
        "â dwyn arfau yn erbyn Owain eto, ac ag arglwydd Glyndyfrdwy, na ofynnodd unwaith ond am gyfiawnder mewn llys yn "
        "Llundain, yn feistr ar y Dyffryn lle bu ei hen elyn yn rheoli.[[cite:f19c-brad-ransom,f19c-brad-croesau]]",
    ],
)

# ---------------------------------------------------------------- Evan James
_c("f19c-rct-anthem", ("RCT Libraries", "Llyfrgelloedd RhCT"), "The History of the National Anthem: Hen Wlad fy Nhadau",
   ("Rhondda Cynon Taf Libraries, heritage trail", "Llyfrgelloedd Rhondda Cynon Taf, llwybr treftadaeth"),
   ("Evan James was born at Caerphilly in 1809 and moved at four to the Ancient Druid Inn near Argoed; a weaver, he set up "
    "his loom near the inn; it is said he kept a slate beside him while working to write down his thoughts, and father "
    "and son spent long evenings, one making verses and the other playing the harp; the family came to Pontypridd in "
    "1847; the anthem was recognised as the Eisteddfod song at the Caernarfon Eisteddfod of 1880 and sung at every Gorsedd "
    "ceremony since; at the Albert Hall eisteddfod of 1887 Wales’s leading soloist, Robert Rees (Eos Morlais), sang it and the Prince of Wales and his family "
    "stood; in 1909 Rhys Morgan, first headmaster of Pontypridd Grammar School, urged a memorial before the Pontypridd "
    "Cymmrodorion, and a committee was formed at a public meeting on 10 June 1909; Henry Davies went to the United States "
    "in 1913 to raise funds; after the Senghenydd disaster of 1913 and the war the campaign stopped; in 1928 Goscombe John "
    "brought a model, £500 was still needed, and a Western Mail appeal of 29 June 1929 raised it quickly; the memorial has "
    "two bronze figures, one for music and one for poetry, on a pedestal of blue pennant stone from Graig yr Hesg quarry; "
    "on 23 July 1930 about 10,000 people gathered and Lord Treowen unveiled it, with the Archdruid Pedrog and the Gorsedd; "
    "a marble tablet was put up in Mill Street in 1931 where the factory stood; in the centenary week of 1956 there were "
    "services, singing festivals, school concerts, sports days, a ten-mile race between Mountain Ash and Pontypridd and a "
    "concert with Geraint Evans; Carmel chapel was demolished in 1969, and on 1 July 1973 the remains of Evan James and his "
    "wife Elizabeth were reburied in Ynysangharad Park; Ysgol Evan James opened in 1983, and a mosaic in a town-centre "
    "underpass shows father and son.",
    "Ganed Evan James yng Nghaerffili yn 1809 a symudodd yn bedair oed i’r Ancient Druid Inn ger Argoed; yn wehydd, gosododd "
    "ei wŷdd ger y dafarn; dywedir y cadwai lechen wrth ei ochr wrth weithio i ysgrifennu ei feddyliau, a threuliai’r tad "
    "a’r mab nosweithiau hir, y naill yn llunio penillion a’r llall yn canu’r delyn; daeth y teulu i Bontypridd yn 1847; "
    "cydnabuwyd yr anthem yn gân yr Eisteddfod yn Eisteddfod Caernarfon 1880 a’i chanu ym mhob seremoni’r Orsedd er hynny; "
    "yn eisteddfod Neuadd Albert 1887 canodd prif unawdydd Cymru, Robert Rees (Eos Morlais), hi a safodd Tywysog Cymru a’i deulu; yn 1909 anogodd Rhys Morgan, "
    "prifathro cyntaf Ysgol Ramadeg Pontypridd, gofeb gerbron Cymmrodorion Pontypridd, a ffurfiwyd pwyllgor mewn cyfarfod "
    "cyhoeddus ar 10 Mehefin 1909; aeth Henry Davies i’r Unol Daleithiau yn 1913 i godi arian; wedi trychineb Senghennydd "
    "yn 1913 a’r rhyfel peidiodd yr ymgyrch; yn 1928 daeth Goscombe John â model, roedd angen £500 o hyd, a chododd apêl y "
    "Western Mail ar 29 Mehefin 1929 yr arian yn gyflym; mae gan y gofeb ddau ffigur efydd, un i gerddoriaeth ac un i "
    "farddoniaeth, ar bedestal o garreg las Pennant o chwarel Graig yr Hesg; ar 23 Gorffennaf 1930 daeth tua 10,000 o bobl "
    "ynghyd a dadorchuddiodd yr Arglwydd Treowen hi, gyda’r Archdderwydd Pedrog a’r Orsedd; gosodwyd llechen farmor yn "
    "Mill Street yn 1931 lle safai’r ffatri; yn wythnos y canmlwyddiant yn 1956 cafwyd oedfaon, gwyliau canu, cyngherddau "
    "ysgol, mabolgampau, ras deng milltir rhwng Aberpennar a Phontypridd a chyngerdd gyda Geraint Evans; dymchwelwyd capel "
    "Carmel yn 1969, ac ar 1 Gorffennaf 1973 ailgladdwyd gweddillion Evan James a’i wraig Elizabeth ym Mharc Ynysangharad; "
    "agorodd Ysgol Evan James yn 1983, ac mae mosaig mewn tanffordd yng nghanol y dref yn dangos y tad a’r mab."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/taf/anthem.html")

ADD["person:evan-james"] = dict(
    en=[
        "## The Weaver and His Slate",
        "The bronze figures in Ynysangharad Park stand for two quiet working men. Evan James was born at Caerphilly in "
        "1809, and when he was four the family moved to the Ancient Druid Inn near Argoed. A weaver by trade, he set up his "
        "own loom near the inn, and in the early years of his marriage he was both landlord and weaver. The family came "
        "down to Pontypridd in 1847.[[cite:f19c-rct-anthem]]",
        "He spent many hours reading and making simple verse, and it is said that even at his work he always kept a slate "
        "beside him, in case a thought came that he wished to write down. From an early age his son James loved the harp, "
        "and father and son would spend long evenings together, the one making verses, the other playing.[[cite:f19c-rct-anthem]]",
        "## The Song of the Eisteddfod",
        "From those evenings came the song that the nation took for its own. At the Caernarfon Eisteddfod of 1880 Hen Wlad "
        "Fy Nhadau was recognised as the song of the Eisteddfod, and it has been sung at every ceremony of the Gorsedd ever "
        "since.[[cite:f19c-rct-anthem]]",
        "In 1887 the National Eisteddfod was held in the Albert Hall in London, and the Prince of Wales came. At the end "
        "of the meeting Eos Morlais, the leading Welsh soloist of the day, rose to sing Hen Wlad Fy Nhadau, and the prince and his family stood "
        "up while it was sung. Nobody recorded why he rose, but royalty had stood for the anthem of Wales.[[cite:f19c-rct-anthem]]",
        "## The Long Road to the Memorial",
        "Pontypridd wanted to honour its two song-makers long before the statue rose. In April 1909 Rhys Morgan, the first "
        "headmaster of Pontypridd Grammar School, urged the Pontypridd Cymmrodorion Society to raise a worthy memorial, and "
        "on 10 June that year a public meeting chose a committee. Concerts were held, and in 1913 Henry Davies even sailed "
        "to the United States to raise money from the Cymry of America.[[cite:f19c-rct-anthem]]",
        "Then the town’s generosity went to Senghenydd after the colliery disaster of October 1913, and the "
        "outbreak of war stopped the campaign. Only in 1928 did Sir William Goscombe John bring a small model to the "
        "committee. £500 was still wanted, and an appeal in the Western Mail on 29 June 1929 raised it in a very short "
        "time.[[cite:f19c-rct-anthem]]",
        "The memorial has two bronze figures, one for music and one for poetry, on a pedestal of blue pennant stone from "
        "the nearby Graig yr Hesg quarry. On 23 July 1930 a procession marched to the park, where about 10,000 people had "
        "gathered, and Lord Treowen unveiled it before the Archdruid Pedrog and the Gorsedd.[[cite:f19c-rct-anthem]]",
        "## Home to Ynysangharad",
        "A year later a marble tablet was set up in Mill Street, where Evan James’s woollen factory had stood. In the "
        "centenary year of 1956 Pontypridd held a whole week of services, singing festivals, school concerts and sports, "
        "with a ten-mile race between Mountain Ash and Pontypridd and a great concert at which Geraint Evans of Cilfynydd "
        "sang.[[cite:f19c-rct-anthem]]",
        "When Carmel chapel was pulled down in 1969, Evan James’s resting place was left uncared for. So on a quiet "
        "Sunday morning, 1 July 1973, the remains of Evan James and his wife Elizabeth were laid to rest again in "
        "Ynysangharad Park. In 1983 a new Cymraeg-medium school opened in the town as Ysgol "
        "Evan James, and a mosaic in a town-centre underpass now shows the faces of father and son.[[cite:f19c-rct-anthem]]",
    ],
    cy=[
        "## Y gwehydd a’i lechen",
        "Mae’r ffigurau efydd ym Mharc Ynysangharad yn cynrychioli dau ddyn gweithgar, tawel. Ganed Evan James yng "
        "Nghaerffili yn 1809, a phan oedd yn bedair oed symudodd y teulu i’r Ancient Druid Inn ger Argoed. Yn wehydd wrth ei "
        "grefft, gosododd ei wŷdd ei hun ger y dafarn, ac ym mlynyddoedd cynnar ei briodas roedd yn dafarnwr ac yn wehydd. "
        "Daeth y teulu i lawr i Bontypridd yn 1847.[[cite:f19c-rct-anthem]]",
        "Treuliai oriau lawer yn darllen ac yn llunio penillion syml, a dywedir iddo gadw llechen wrth ei ochr hyd yn oed wrth "
        "ei waith, rhag ofn y deuai meddwl yr hoffai ei ysgrifennu. O oedran cynnar roedd ei fab James yn caru’r delyn, a "
        "threuliai’r tad a’r mab nosweithiau hir gyda’i gilydd, y naill yn llunio penillion, y llall yn canu.[[cite:f19c-rct-anthem]]",
        "## Cân yr Eisteddfod",
        "O’r nosweithiau hynny y daeth y gân a gymerodd y genedl yn eiddo iddi. Yn Eisteddfod Caernarfon 1880 cydnabuwyd Hen "
        "Wlad Fy Nhadau yn gân yr Eisteddfod, ac fe’i canwyd ym mhob seremoni’r Orsedd byth er hynny.[[cite:f19c-rct-anthem]]",
        "Yn 1887 cynhaliwyd yr Eisteddfod Genedlaethol yn Neuadd Albert yn Llundain, a daeth Tywysog Cymru. Ar ddiwedd y "
        "cyfarfod cododd Eos Morlais, prif unawdydd Cymru ar y pryd, i ganu Hen Wlad Fy Nhadau, a safodd y tywysog a’i deulu tra cenid hi. Ni "
        "chofnododd neb pam y cododd, ond roedd y teulu brenhinol wedi sefyll i anthem Cymru.[[cite:f19c-rct-anthem]]",
        "## Y ffordd hir at y gofeb",
        "Roedd Pontypridd am anrhydeddu ei dau wneuthurwr cân ymhell cyn i’r cerflun godi. Yn Ebrill 1909 anogodd Rhys Morgan, "
        "prifathro cyntaf Ysgol Ramadeg Pontypridd, Gymdeithas Cymmrodorion Pontypridd i godi cofeb deilwng, ac ar 10 Mehefin "
        "y flwyddyn honno dewisodd cyfarfod cyhoeddus bwyllgor. Cynhaliwyd cyngherddau, ac yn 1913 hwyliodd Henry Davies hyd "
        "yn oed i’r Unol Daleithiau i godi arian gan Gymry America.[[cite:f19c-rct-anthem]]",
        "Yna aeth haelioni’r dref i Senghennydd wedi trychineb y lofa yn Hydref 1913, a rhoddodd dechrau’r "
        "rhyfel derfyn ar yr ymgyrch. Dim ond yn 1928 y daeth Syr William Goscombe John â model bach at y pwyllgor. Roedd "
        "angen £500 o hyd, a chododd apêl yn y Western Mail ar 29 Mehefin 1929 yr arian mewn byr amser.[[cite:f19c-rct-anthem]]",
        "Mae gan y gofeb ddau ffigur efydd, un i gerddoriaeth ac un i farddoniaeth, ar bedestal o garreg las Pennant o chwarel "
        "Graig yr Hesg gerllaw. Ar 23 Gorffennaf 1930 gorymdeithiodd gorymdaith i’r parc, lle’r oedd tua 10,000 o bobl wedi "
        "ymgasglu, a dadorchuddiodd yr Arglwydd Treowen hi gerbron yr Archdderwydd Pedrog a’r Orsedd.[[cite:f19c-rct-anthem]]",
        "## Adref i Ynysangharad",
        "Flwyddyn yn ddiweddarach gosodwyd llechen farmor yn Mill Street, lle safai ffatri wlân Evan James. Ym mlwyddyn y "
        "canmlwyddiant, 1956, cynhaliodd Pontypridd wythnos gyfan o oedfaon, gwyliau canu, cyngherddau ysgol a "
        "mabolgampau, gyda ras deng milltir rhwng Aberpennar a Phontypridd a chyngerdd mawr lle canodd Geraint Evans o "
        "Gilfynydd.[[cite:f19c-rct-anthem]]",
        "Pan dynnwyd capel Carmel i lawr yn 1969, gadawyd man gorffwys Evan James heb ofal. Felly ar fore Sul tawel, 1 "
        "Gorffennaf 1973, rhoddwyd gweddillion Evan James a’i wraig Elizabeth i orffwys eto ym Mharc Ynysangharad. "
        "Yn 1983 agorodd ysgol Gymraeg newydd yn y dref dan yr enw Ysgol Evan James, ac mae "
        "mosaig mewn tanffordd yng nghanol y dref bellach yn dangos wynebau’r tad a’r mab.[[cite:f19c-rct-anthem]]",
    ],
)

# ---------------------------------------------------------------- Amy Dillwyn
_c("f19c-dwb-dillwyn", ("DWB", "Y Bywgraffiadur"),
   "DILLWYN, ELIZABETH AMY (1845–1935), novelist, industrialist and feminist campaigner", _DWB,
   ("By Kirsti Bohata: her mother reputedly contributed to the designs of the Cambrian Pottery owned by her husband; on the "
    "Dillwyn side the family were Quakers, and her great-grandfather was William Dillwyn, the anti-slavery campaigner from "
    "Pennsylvania; she was presented at a Royal Drawing Room in 1863, where Queen Victoria was represented by her daughter, the Crown Princess of Prussia; she was the third of four children, and her elder sister Mary (Minnie) Nichol of Merthyr Mawr was an "
    "entomologist, traveller and climber; after her mother’s death in 1866 she ran her father’s household and went with him "
    "to many engagements in Swansea and London, among them lavish diplomatic balls and Foreign Office events, some later satirised in one of her novels; she wrote allegories to raise money for the school and other good causes, "
    "some published by the Christian Knowledge Society; at Hendrefoilan she ran the Home Farm and published seven novels; she "
    "contributed to The Red Dragon: The National Magazine of Wales (1882–1887); her second novel Chloe Arguelle (1881), a "
    "satire of the ruling class, was also published in Russia; A Burglary (1883); Jill and Jack (1887); Nant Olchfa was "
    "serialised in The Red Dragon (1886–1887) and Maggie Steele’s Diary appeared in 1892; her father and uncle, as "
    "magistrates, had been involved in catching rioters at Pontarddulais; she employed a manager at the works but worked "
    "daily at her office; on the Algerian journey of 1905 she taught her nephew and heir, Rice Nichol, the intricacies of "
    "export licences and the art of bargaining; she stood for Swansea Council in 1906 and for the Harbour Board; in the "
    "dressmakers’ strike of 1911 she shared a platform with Margaret Bondfield and Mary MacArthur; she remained active in "
    "Liberal politics into her eighties; as a rare woman industrialist she drew much attention from 1902 in articles round "
    "the world, known for practical, durable clothing and her formidable skill in administration, and her cigar and Trilby "
    "hat were remembered in obituaries from Wales to Australia.",
    "Gan Kirsti Bohata: dywedir i’w mam gyfrannu at gynlluniau Crochendy Cambrian a oedd yn eiddo i’w gŵr; ar ochr y "
    "Dillwyniaid Crynwyr oedd y teulu, a’i hen daid oedd William Dillwyn, yr ymgyrchydd yn erbyn caethwasiaeth o "
    "Bennsylvania; fe’i cyflwynwyd mewn Royal Drawing Room yn 1863, lle cynrychiolwyd y Frenhines Victoria gan ei merch, Tywysoges Goronog Prwsia; hi oedd y drydedd o bedwar o blant, ac roedd ei chwaer hŷn Mary (Minnie) Nichol o Ferthyr Mawr yn "
    "entomolegydd, yn deithwraig ac yn ddringwraig; wedi marw ei mam yn 1866 rhedodd aelwyd ei thad ac aeth gydag ef i lawer "
    "achlysur yn Abertawe a Llundain, yn eu plith dawnsfeydd diplomyddol crand a digwyddiadau’r Swyddfa Dramor, a dychanwyd rhai ohonynt wedyn yn un o’i nofelau; ysgrifennodd alegorïau i godi arian i’r ysgol ac achosion da eraill, rhai wedi’u "
    "cyhoeddi gan y Christian Knowledge Society; yn Hendrefoilan rhedodd Fferm y Plas a chyhoeddi saith nofel; cyfrannodd at "
    "The Red Dragon: The National Magazine of Wales (1882–1887); cyhoeddwyd ei hail nofel, Chloe Arguelle (1881), dychan ar "
    "y dosbarth llywodraethol, yn Rwsia hefyd; A Burglary (1883); Jill and Jack (1887); cyhoeddwyd Nant Olchfa yn gyfres "
    "yn The Red Dragon (1886–1887) ac ymddangosodd Maggie Steele’s Diary yn 1892; bu ei thad a’i hewythr, fel ynadon, yn rhan "
    "o ddal terfysgwyr ym Mhontarddulais; cyflogai reolwr yn y gwaith ond gweithiai bob dydd yn ei swyddfa; ar daith Algeria "
    "yn 1905 dysgodd i’w nai a’i hetifedd, Rice Nichol, fanylion trwyddedau allforio a’r grefft o fargeinio; safodd "
    "etholiad i Gyngor Abertawe yn 1906 ac i Fwrdd yr Harbwr; yn streic y gwniadwragedd yn 1911 rhannodd lwyfan â Margaret "
    "Bondfield a Mary MacArthur; arhosodd yn weithgar yng ngwleidyddiaeth y Rhyddfrydwyr hyd ei hwythdegau; fel un o’r "
    "ychydig fenywod a redai ddiwydiant denodd sylw mawr o 1902 mewn erthyglau ledled y byd, yn adnabyddus am ddillad "
    "ymarferol a gwydn a’i dawn weinyddol aruthrol, a chofiwyd ei sigâr a’i het Trilby mewn ysgrifau coffa o Gymru i "
    "Awstralia."),
   "https://biography.wales/article/s12-DILL-AMY-1845")

ADD["person:amy-dillwyn"] = dict(
    en=[
        "## Quakers, Potters and Climbers",
        "The two blue plaques at West Cross remember one woman, but she came of a remarkable line. On the Dillwyn side the "
        "family had been Quakers, and her great-grandfather was William Dillwyn, the campaigner against slavery from "
        "Pennsylvania. Her mother, Bessie, is said to have helped with the designs of the Cambrian Pottery that her husband "
        "owned in Swansea.[[cite:f19c-dwb-dillwyn]]",
        "Amy was the third of four children. Her elder sister Mary, known as Minnie, Mrs Nichol of Merthyr Mawr, was an "
        "entomologist, a traveller and a climber. After their mother died in 1866, Amy ran her "
        "father’s household and went with him to his many engagements in Swansea and London, the world of great balls and "
        "receptions, some of which she later drew on in one of her novels. She had been presented at court herself in "
        "1863, at a Royal Drawing Room where Queen Victoria was represented by her daughter, the Crown Princess of "
        "Prussia.[[cite:f19c-dwb-dillwyn]]",
        "## A Writer at Hendrefoilan",
        "Her writing began as a way of doing good. To raise money for the village school and other causes she wrote "
        "allegories, and some of them were published by the Christian Knowledge Society. Later, at the family home of "
        "Hendrefoilan, she ran the Home Farm and wrote seven novels, with short stories and poems besides, and she wrote "
        "for The Red Dragon, the national magazine of Wales.[[cite:f19c-dwb-dillwyn]]",
        "The Rebecca Rioter was close to home in more ways than one: her own father and uncle, as magistrates, had helped "
        "to catch some of the rioters at Pontarddulais. Her second novel, Chloe Arguelle (1881), mocked the ruling class "
        "and, like the first, was published in Russia. A Burglary followed in 1883 and, after the success of Jill, a "
        "sequel, Jill and Jack, in 1887. Her novel Nant Olchfa came out in parts in The Red Dragon, and Maggie Steele’s "
        "Diary, for younger readers, in 1892.[[cite:f19c-dwb-dillwyn]]",
        "## Miss Dillwyn of the Spelter Works",
        "When she took over the works she did not hide behind a manager. She employed one to run things from day to day, "
        "but she was at her office every day herself. On the journey to Algeria in 1905 she took her nephew and heir, Rice "
        "Nichol, and taught him the fine points of export licences and the art of a bargain.[[cite:f19c-dwb-dillwyn]]",
        "A woman running a works was so rare that from 1902 the newspapers of the world wrote about her. They marvelled at "
        "her practical, hard-wearing clothes, her formidable gift for business and her care over every penny, and at the "
        "cigar she liked to smoke.[[cite:f19c-dwb-dillwyn]]",
        "## A Voice in Public Life",
        "She did not stop at good works; she wanted a say. In 1906 she stood for Swansea Council and for the Swansea "
        "Harbour Board. In the dressmakers’ strike of 1911 she shared a platform with the trade unionists Margaret "
        "Bondfield, later a Labour minister, and Mary MacArthur. She stayed active in Liberal politics into her "
        "eighties.[[cite:f19c-dwb-dillwyn]]",
        "When she died in 1935, her cigar and her Trilby hat appeared in obituaries from Wales to Australia, the marks of a "
        "woman who had made her own way in a world run by men, and who had never stopped being, as her friends said, the "
        "Pioneer.[[cite:f19c-dwb-dillwyn]]",
    ],
    cy=[
        "## Crynwyr, crochenwyr a dringwyr",
        "Mae’r ddau blac glas yn West Cross yn cofio un wraig, ond deuai o linach ryfeddol. Ar ochr y Dillwyniaid bu’r teulu’n "
        "Grynwyr, a’i hen daid oedd William Dillwyn, yr ymgyrchydd yn erbyn caethwasiaeth o Bennsylvania. Dywedir i’w mam, "
        "Bessie, helpu gyda chynlluniau Crochendy Cambrian a oedd yn eiddo i’w gŵr yn Abertawe.[[cite:f19c-dwb-dillwyn]]",
        "Amy oedd y drydedd o bedwar o blant. Roedd ei chwaer hŷn Mary, a elwid yn Minnie, Mrs Nichol o Ferthyr Mawr, yn "
        "entomolegydd, yn deithwraig ac yn ddringwraig. Wedi marw eu mam yn 1866, rhedodd Amy aelwyd ei thad ac aeth "
        "gydag ef i’w achlysuron niferus yn Abertawe a Llundain, byd y dawnsfeydd a’r derbyniadau mawr, a "
        "thynnodd ar rai ohonynt wedyn yn un o’i nofelau. Fe’i cyflwynwyd hithau yn y llys yn 1863, "
        "mewn Royal Drawing Room lle cynrychiolwyd y Frenhines Victoria gan ei merch, Tywysoges Goronog "
        "Prwsia.[[cite:f19c-dwb-dillwyn]]",
        "## Llenor yn Hendrefoilan",
        "Dechreuodd ei hysgrifennu fel ffordd o wneud daioni. I godi arian i ysgol y pentref ac achosion eraill ysgrifennodd "
        "alegorïau, a chyhoeddwyd rhai ohonynt gan y Christian Knowledge Society. Yn ddiweddarach, yng nghartref y teulu yn "
        "Hendrefoilan, rhedodd Fferm y Plas ac ysgrifennu saith nofel, a straeon byrion a cherddi hefyd, ac ysgrifennodd i The "
        "Red Dragon, cylchgrawn cenedlaethol Cymru.[[cite:f19c-dwb-dillwyn]]",
        "Roedd The Rebecca Rioter yn agos at adref mewn mwy nag un ffordd: bu ei thad a’i hewythr ei hun, fel ynadon, yn helpu "
        "i ddal rhai o’r terfysgwyr ym Mhontarddulais. Gwawdiai ei hail nofel, Chloe Arguelle (1881), y dosbarth "
        "llywodraethol, ac fe’i cyhoeddwyd, fel y gyntaf, yn Rwsia. Dilynodd A Burglary yn 1883 ac, wedi llwyddiant Jill, "
        "ddilyniant, Jill and Jack, yn 1887. Daeth ei nofel Nant Olchfa allan yn rhannau yn The Red Dragon, a Maggie Steele’s "
        "Diary, i ddarllenwyr iau, yn 1892.[[cite:f19c-dwb-dillwyn]]",
        "## Miss Dillwyn y gwaith sbelter",
        "Pan gymerodd y gwaith drosodd ni chuddiodd y tu ôl i reolwr. Cyflogodd un i redeg pethau o ddydd i ddydd, ond roedd hi "
        "yn ei swyddfa bob dydd ei hun. Ar y daith i Algeria yn 1905 aeth â’i nai a’i hetifedd, Rice Nichol, gyda hi, a "
        "dysgu iddo fanylion trwyddedau allforio a’r grefft o daro bargen.[[cite:f19c-dwb-dillwyn]]",
        "Roedd gwraig yn rhedeg gwaith mor brin nes i bapurau newydd y byd ysgrifennu amdani o 1902 ymlaen. Rhyfeddent at ei "
        "dillad ymarferol a gwydn, ei dawn aruthrol at fusnes a’i gofal am bob ceiniog, ac at y sigâr yr hoffai ei "
        "smygu.[[cite:f19c-dwb-dillwyn]]",
        "## Llais ym mywyd cyhoeddus",
        "Ni fodlonodd ar weithredoedd da; roedd am gael llais. Yn 1906 safodd etholiad i Gyngor Abertawe ac i Fwrdd Harbwr "
        "Abertawe. Yn streic y gwniadwragedd yn 1911 rhannodd lwyfan â’r undebwyr llafur Margaret Bondfield, gweinidog Llafur "
        "yn ddiweddarach, a Mary MacArthur. Arhosodd yn weithgar yng ngwleidyddiaeth y Rhyddfrydwyr hyd ei "
        "hwythdegau.[[cite:f19c-dwb-dillwyn]]",
        "Pan fu farw yn 1935, ymddangosodd ei sigâr a’i het Trilby mewn ysgrifau coffa o Gymru i Awstralia, nodau gwraig a "
        "wnaeth ei ffordd ei hun mewn byd a redid gan ddynion, ac na pheidiodd byth â bod, fel y dywedai ei ffrindiau, yn "
        "Arloeswraig.[[cite:f19c-dwb-dillwyn]]",
    ],
)

# ---------------------------------------------------------------- Gruffudd and Magnus, 1058
_c("f19c-lloyd2-rhuddlan", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales, vol. II, pp. 369–370: Harold’s attack on Rhuddlan", _LLOYD,
   ("Ælfgar became earl of Mercia in 1057 on the death of Leofric, husband of Godgifu, and their lands now marched from "
    "Hawarden to Ludlow; with Ælfgar dead, Harold won the king’s leave for one bold stroke: directly after the Christmas "
    "festivities of the court at Gloucester, at a season when campaigning in Wales was most unusual, he rode with a small "
    "force of housecarls to Chester and made a dash for Rhuddlan; Gruffudd had timely warning, boarded one of the vessels "
    "that floated with the tide beneath his castle, and slipped through the Foryd, the seaward ford of the Clwyd, into the "
    "open sea; the smoke of his burning ships and halls told him of Harold’s disappointed rage; the respite was brief, for his overthrow was now a prime object of the English government; in the spring Tostig, earl "
    "of Northumberland, brought cavalry into the country, probably along the northern coast with Anglesey as his goal, while his brother led the main attack.",
    "Daeth Ælfgar yn iarll Mersia yn 1057 ar farw Leofric, gŵr Godgifu, a ffiniai eu tiroedd bellach o Benarlâg i Lwydlo; "
    "wedi marw Ælfgar, cafodd Harold ganiatâd y brenin i roi un ergyd feiddgar: yn union wedi gwleddoedd Nadolig y llys yng "
    "Nghaerloyw, ar adeg o’r flwyddyn pan oedd ymgyrchu yng Nghymru yn anarferol iawn, marchogodd gyda llu bychan o "
    "huscarliaid i Gaer a rhuthro am Ruddlan; cafodd Gruffudd rybudd mewn pryd, aeth ar fwrdd un o’r llongau a nofiai gyda’r "
    "llanw dan ei gastell, a llithro trwy’r Foryd, rhyd fôr Clwyd, i’r môr agored; dywedodd mwg ei longau a’i neuaddau ar "
    "dân wrtho am ddicter siomedig Harold; byr fu’r seibiant, gan fod ei gwymp bellach yn brif amcan llywodraeth Lloegr; yn y gwanwyn daeth Tostig, iarll Northumbria, â marchoglu i’r wlad, ar hyd arfordir y gogledd mae’n debyg a Môn yn nod iddo, tra arweiniai "
    "ei frawd y prif ymosodiad."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_c("f19c-lloyd1-searovers", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales, vol. I, pp. 346–353: the age of the sea-rovers", _LLOYD,
   ("Maredudd ab Owain ruled from 986 to 999 over both north and south Wales and opposed a bold front to the English and "
    "the Norse; he raided Maes Hyfaidd, the vill of Radnor, and redeemed the captives of the sea-rovers by a large ransom; "
    "the Bruts call him ‘most famous king of the Britons’; his reign was troubled by foreign attacks and by movements for "
    "his nephew Edwin ab Einion and for the sons of Meurig ab Idwal, who sought to win back Gwynedd for the old line; "
    "between 950 and 1000 it was unusual for more than five years to pass without a Danish attack on some part of Wales; "
    "Aberffraw was sacked in 968, and the churches of Holyhead (961), Tywyn (963), Penmon (971), Clynnog (978), St Davids "
    "(982, 988 and 999) and in 988 Llanbadarn Fawr, Llandudoch, Llanilltud and Llancarfan were raided; the Danes were "
    "traders as well as pirates and the slave trade one of their chief branches of commerce; in 989 Maredudd redeemed very "
    "many of his subjects at a penny a head; the Danish house of Limerick, masters of the Hebrides and Man, was the most "
    "prominent: Magnus or Maccus son of Harold made a descent on Penmon in 971, and his brother Godfrey led raids on "
    "Anglesey in 972, with Cystennin ab Iago against Hywel ab Ieuaf in 980, on Dyfed in 982 and on Anglesey in 987, when a "
    "thousand were left dead and two thousand carried off, a victory recorded in the annals of Ireland; the chronology of Maredudd’s reign is found by adding one year to the date of Brenhinedd y Saeson, as shown by its agreement with the murrain of 986 (987) in the Annals of Ulster and the Anglo-Saxon Chronicle and the killing of Gluniarainn, son of Olaf Cuaran, in 988 (989).",
    "Teyrnasodd Maredudd ab Owain o 986 hyd 999 dros y gogledd a’r de a safodd yn gadarn yn erbyn y Saeson a’r Llychlynwyr; "
    "anrheithiodd Faes Hyfaidd, trefgordd Maesyfed, a phrynodd ryddid caethion y môr-ladron trwy bridwerth mawr; geilw’r "
    "Brutiau ef yn ‘clotuorussaf vrenhin y brytanyeit’; blinwyd ei deyrnasiad gan ymosodiadau tramor a chan symudiadau o "
    "blaid ei nai Edwin ab Einion a meibion Meurig ab Idwal, a geisiai adennill Gwynedd i’r hen linach; rhwng 950 a 1000 "
    "anarferol oedd i fwy na phum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar ryw ran o Gymru; anrheithiwyd "
    "Aberffraw yn 968, ac ysbeiliwyd eglwysi Caergybi (961), Tywyn (963), Penmon (971), Clynnog (978), Tyddewi (982, 988 a "
    "999) ac yn 988 Llanbadarn Fawr, Llandudoch, Llanilltud a Llancarfan; masnachwyr yn ogystal â môr-ladron oedd y Daniaid, "
    "a’r fasnach gaethweision yn un o’u prif ganghennau masnach; yn 989 prynodd Maredudd ryddid llawer iawn o’i ddeiliaid am "
    "geiniog y pen; tŷ Danaidd Limerick, meistri Ynysoedd Heledd a Manaw, oedd amlycaf: gwnaeth Magnus neu Maccus fab Harald "
    "gyrch ar Benmon yn 971, ac arweiniodd ei frawd Gwrthrych gyrchoedd ar Fôn yn 972, gyda Chystennin ab Iago yn erbyn "
    "Hywel ab Ieuaf yn 980, ar Ddyfed yn 982 ac ar Fôn yn 987, pan adawyd mil yn farw a dwy fil wedi’u dwyn ymaith, "
    "buddugoliaeth a gofnodwyd yn annalau Iwerddon; ceir amseriad teyrnasiad Maredudd trwy ychwanegu un flwyddyn at ddyddiad Brenhinedd y Saeson, fel y dengys ei gytundeb â haint y gwartheg yn 986 (987) yn Annalau Ulster a’r Cronicl Eingl-Sacsonaidd a lladd Gluniarainn, mab Olaf Cuaran, yn 988 (989)."),
   "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

_c("f19c-lloyd2-1098", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales, vol. II, pp. 409–410: Magnus Barefoot and the battle of Anglesey Sound, 1098", _LLOYD,
   ("A strange flotilla appeared off Priestholm: that of Magnus Barefoot, king of Norway, who in a great raid on the "
    "islands of the West had reached Man and was making for Anglesey; the Normans then held the island; he attacked the force he found there, and the "
    "battle of Anglesey Sound began, described by the king’s poet Gisl Illugisson, who tells how ‘the men of Magnus scored "
    "many a target with their bright spear points’; the Earl of Shrewsbury, ‘Hugh the Proud’, riding in full armour in the swirling shallows, fell pierced through the eye "
    "by an arrow universally believed to have been aimed by Magnus himself; the fleet then sailed away; Giraldus said that "
    "the power of the English in Anglesey ceased from the hour of Earl Hugh’s death; the attack showed the importance of sea "
    "power for any conquest west of the Conwy, and the next year Gruffudd and Cadwgan returned to Wales and Gruffudd "
    "recovered Môn.",
    "Ymddangosodd llynges ddieithr oddi ar Ynys Seiriol: llynges Magnus Droednoeth, brenin Norwy, a oedd, mewn cyrch mawr ar "
    "ynysoedd y Gorllewin, wedi cyrraedd Manaw ac yn anelu am Fôn; roedd y Normaniaid yn dal yr ynys bryd hynny; ymosododd ar y llu a gafodd yno, a dechreuodd "
    "brwydr Swnt Môn, a ddisgrifiwyd gan fardd y brenin, Gisl Illugisson; syrthiodd iarll Amwythig, ‘Hugh the Proud’, a farchogai yn ei arfwisg lawn yn y dŵr bas, wedi’i "
    "drywanu trwy’r llygad gan saeth y credid yn gyffredinol i Magnus ei hun ei saethu; yna hwyliodd y llynges ymaith; "
    "dywedodd Gerallt i rym y Saeson ym Môn ddarfod o awr marw Iarll Hugh; dangosodd yr ymosodiad bwysigrwydd grym ar y môr "
    "i unrhyw goncwest i’r gorllewin o Gonwy, a’r flwyddyn nesaf dychwelodd Gruffudd a Chadwgan i Gymru ac adenillodd "
    "Gruffudd Fôn."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

ADD["battle:magnus1058"] = dict(
    en=[
        "## Harold’s Ride to Rhuddlan",
        "The strike, when it came, was meant to end everything in a single blow. With Ælfgar gone, Earl Harold won King "
        "Edward’s leave for one bold stroke against the Welsh king in the ease of his own hall. Directly after the "
        "Christmas feast of the court at Gloucester, at a season when campaigning in Wales was most unusual, Harold rode with a small "
        "force of housecarls to Chester, and from there made a dash for Rhuddlan.[[cite:f19c-lloyd2-rhuddlan]]",
        "He hoped to catch his prey before it was startled into flight, but Gruffudd had timely warning. He went aboard one "
        "of the ships that floated with the tide below the walls of his castle and slipped out through the Foryd, the "
        "seaward ford of the Clwyd, into the open sea before his pursuers reached him. Behind him the smoke of his burning "
        "ships and halls rose into the sky, the mark of Harold’s disappointed rage.[[cite:f19c-lloyd2-rhuddlan]]",
        "The escape won him only a short respite. His overthrow was now a chief aim of the English government, and as soon "
        "as spring came, Tostig, earl of Northumberland, led horsemen into Wales, probably along the northern coast with "
        "Anglesey as his goal, while his famous brother Harold led the main attack.[[cite:f19c-lloyd2-rhuddlan]]",
        "## An Older Magnus, Son of Harold",
        "Long before the son of Harald Hardrada came, the Irish Sea had known another Magnus, son of another Harold. In the "
        "half-century from 950 to 1000, Lloyd found, it was unusual for more than five years to pass without a Danish attack "
        "on some part of Wales, and the most dangerous of the raiders were the Danish house of Limerick, masters of the "
        "Hebrides and the Isle of Man.[[cite:f19c-lloyd1-searovers]]",
        "Magnus, or Maccus, son of Harold, of that line, made a descent on Penmon in 971. His brother Godfrey followed him "
        "and led his fleet against Wales again and again: against Anglesey in 972, in 980 and in 987, and against Dyfed in "
        "982. The raid on Anglesey in 987 left a thousand dead and two thousand carried off, and its fame reached the "
        "annals of Ireland.[[cite:f19c-lloyd1-searovers]]",
        "## Another King of Norway off Anglesey",
        "Ships of Norway came again in 1098, when Normans held Anglesey and a strange fleet "
        "appeared off Priestholm, Ynys Seiriol. It was that of Magnus Barefoot, king of Norway, who in a great raid on the "
        "islands of the West had reached Man and was making for Anglesey.[[cite:f19c-lloyd2-1098]]",
        "He attacked the force he found on the shore, and the battle of Anglesey Sound began. The king’s poet, Gisl "
        "Illugisson, told how ‘the men of Magnus scored many a target with their bright spear points’. The earl of "
        "Shrewsbury, whom the Norsemen called Hugh the Proud, rode up and down in full armour in the shallows until he fell, "
        "struck through the eye by an arrow that all believed was shot by Magnus himself.[[cite:f19c-lloyd2-1098]]",
        "The fleet sailed away as suddenly as it came, but Gerald of Wales wrote that the power of the English in Anglesey "
        "ended from the hour of Earl Hugh’s death. The next year Gruffudd ap Cynan came home and won back Môn. Once again, "
        "as in the days of Gruffudd ap Llywelyn and the son of Harald Hardrada, a fleet from Norway had changed the fortunes "
        "of Gwynedd.[[cite:f19c-lloyd2-1098]]",
    ],
    cy=[
        "## Marchogaeth Harold i Ruddlan",
        "Bwriad yr ergyd, pan ddaeth, oedd rhoi terfyn ar bopeth ar unwaith. Wedi i Ælfgar fynd, cafodd Iarll Harold ganiatâd "
        "y Brenin Edward i roi un ergyd feiddgar yn erbyn brenin Cymru yn esmwythyd ei neuadd ei hun. Yn union wedi gwledd "
        "Nadolig y llys yng Nghaerloyw, ar adeg pan oedd ymgyrchu yng Nghymru yn anarferol iawn, marchogodd Harold gyda llu bychan o "
        "huscarliaid i Gaer, ac oddi yno rhuthrodd am Ruddlan.[[cite:f19c-lloyd2-rhuddlan]]",
        "Gobeithiai ddal ei ysglyfaeth cyn iddi gael ei dychryn i ffoi, ond cafodd Gruffudd rybudd mewn pryd. Aeth ar fwrdd un "
        "o’r llongau a nofiai gyda’r llanw dan furiau ei gastell a llithro allan trwy’r Foryd, rhyd fôr Clwyd, i’r môr agored "
        "cyn i’w erlidwyr ei gyrraedd. Y tu ôl iddo cododd mwg ei longau a’i neuaddau ar dân i’r awyr, nod dicter siomedig "
        "Harold.[[cite:f19c-lloyd2-rhuddlan]]",
        "Dim ond seibiant byr a enillodd y ddihangfa iddo. Roedd ei gwymp bellach yn un o brif amcanion llywodraeth Lloegr, a "
        "chyn gynted ag y daeth y gwanwyn arweiniodd Tostig, iarll Northumbria, farchogion i Gymru, ar hyd arfordir y gogledd "
        "mae’n debyg a Môn yn nod iddo, tra arweiniai ei frawd enwog Harold y prif ymosodiad.[[cite:f19c-lloyd2-rhuddlan]]",
        "## Magnus hŷn, mab Harald",
        "Ymhell cyn i fab Harald Hardrada ddod, roedd Môr Iwerddon wedi adnabod Magnus arall, mab Harald arall. Yn yr hanner "
        "canrif o 950 hyd 1000, canfu Lloyd, anarferol oedd i fwy na phum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar "
        "ryw ran o Gymru, a’r mwyaf peryglus o’r ysbeilwyr oedd tŷ Danaidd Limerick, meistri Ynysoedd Heledd ac Ynys "
        "Manaw.[[cite:f19c-lloyd1-searovers]]",
        "Gwnaeth Magnus, neu Maccus, fab Harald, o’r llinach honno, gyrch ar Benmon yn 971. Dilynodd ei frawd Gwrthrych ef ac "
        "arwain ei lynges yn erbyn Cymru dro ar ôl tro: yn erbyn Môn yn 972, yn 980 ac yn 987, ac yn erbyn Dyfed yn 982. "
        "Gadawodd y cyrch ar Fôn yn 987 fil yn farw a dwy fil wedi’u dwyn ymaith, a chyrhaeddodd ei enw annalau "
        "Iwerddon.[[cite:f19c-lloyd1-searovers]]",
        "## Brenin arall o Norwy oddi ar Fôn",
        "Daeth llongau Norwy eto yn 1098, pan oedd y Normaniaid yn dal Môn ac yr ymddangosodd "
        "llynges ddieithr oddi ar Ynys Seiriol. Llynges Magnus Droednoeth, brenin Norwy, ydoedd, a oedd, mewn cyrch mawr ar "
        "ynysoedd y Gorllewin, wedi cyrraedd Manaw ac yn anelu am Fôn.[[cite:f19c-lloyd2-1098]]",
        "Ymosododd ar y llu a gafodd ar y lan, a dechreuodd brwydr Swnt Môn. Adroddodd bardd y brenin, Gisl Illugisson, fel y "
        "trawodd gwŷr Magnus lawer nod â blaenau disglair eu gwaywffyn. Marchogai iarll Amwythig, a alwai’r Llychlynwyr yn Hugh "
        "the Proud, yn ôl a blaen yn ei arfwisg lawn yn y dŵr bas nes iddo syrthio, wedi’i daro trwy’r llygad gan saeth y "
        "credai pawb i Magnus ei hun ei saethu.[[cite:f19c-lloyd2-1098]]",
        "Hwyliodd y llynges ymaith mor sydyn ag y daeth, ond ysgrifennodd Gerallt Gymro i rym y Saeson ym Môn ddarfod o awr "
        "marw Iarll Hugh. Y flwyddyn nesaf daeth Gruffudd ap Cynan adref ac adennill Môn. Unwaith eto, fel yn nyddiau Gruffudd "
        "ap Llywelyn a mab Harald Hardrada, roedd llynges o Norwy wedi newid ffawd Gwynedd.[[cite:f19c-lloyd2-1098]]",
    ],
)

# ---------------------------------------------------------------- Neath
_c("f19c-lewis-neath", ("Lewis, 1849", "Lewis, 1849"), "Neath (Castell Nedd), in A Topographical Dictionary of Wales (1849)",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849, British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849, British History Online"),
   ("Neath had 4,970 people in 1841; the name comes from the river, Nedd; after FitzHamon’s conquest Richard de Granville "
    "obtained the lordship; the castle is said to have belonged to Iestyn ap Gwrgant, who is supposed to have first built "
    "it; the abbey was built from designs by a celebrated architect from Palestine named Lalys; soon after the accession "
    "of Stephen, after Gruffudd ap Rhys had laid waste the Norman lands in Cardiganshire, the Normans rallying near the town "
    "are said to have been attacked by the Welsh led by the sons of Caradog ab Iestyn, lords between Tawe and Afan; some "
    "3,000 are supposed to have fallen, the Normans were routed and the survivors fled to the castles of Gower; a "
    "philosophical society, museum, library and mechanics’ institute were supported, and concerts and balls were held at "
    "the Castle hotel, which lodged the many visitors drawn by the scenery and the cascades of the upper vale; coal was shipped to Somerset, Devon, Cornwall and Ireland, and vessels of considerable burden could sail up to the town; about 100,000 tons of coal a year came down the vale by the Neath canal for export; the Neath Abbey "
    "ironworks, established in 1792, had two blast furnaces, a foundry and an engine factory, built iron steamboats, "
    "blowing and rolling engines for ironworks across Wales, pumping engines for Cornwall and engines for the Anglo-Mexican "
    "and Real del Monte mining companies, and locomotives, employing about 400; the Crown and Mines Royal copperworks stood "
    "south of Neath Abbey; the Neath canal ran thirteen miles from Briton Ferry to near the head of the vale, joined at "
    "Aberdulais by a stone aqueduct of eleven arches to the Swansea and Neath Junction canal, which ran nine miles without a "
    "lock; the out-port was at Briton Ferry; the South Wales railway would pass the town, the Vale of Neath railway would "
    "run to Merthyr, and a station for both was begun in 1849; Edward II granted a charter, and a charter of James II "
    "vested government in a portreeve, twelve aldermen and burgesses.",
    "Roedd gan Gastell-nedd 4,970 o bobl yn 1841; daw’r enw o’r afon, Nedd; wedi concwest FitzHamon cafodd Richard de "
    "Granville yr arglwyddiaeth; dywedir i’r castell berthyn i Iestyn ap Gwrgant, y tybir iddo ei godi gyntaf; codwyd yr "
    "abaty o gynlluniau pensaer enwog o Balesteina o’r enw Lalys; yn fuan wedi esgyn Steffan, wedi i Ruffudd ap Rhys "
    "anrheithio tiroedd y Normaniaid yng Ngheredigion, dywedir i’r Cymry, dan arweiniad meibion Caradog ab Iestyn, "
    "arglwyddi rhwng Tawe ac Afan, ymosod ar y Normaniaid a ymgasglai ger y dref; tybir i tua 3,000 syrthio, gyrrwyd y "
    "Normaniaid ar ffo a ffodd y gweddill i gestyll Gŵyr; cynhelid cymdeithas athronyddol, amgueddfa, llyfrgell a "
    "sefydliad y gweithwyr, a chyngherddau a dawnsfeydd yng ngwesty’r Castle, a letyai’r ymwelwyr niferus a ddenid gan olygfeydd a rhaeadrau blaen y cwm; cludid glo i Wlad yr Haf, Dyfnaint, Cernyw ac Iwerddon, a gallai llongau go fawr hwylio i fyny at y dref; dôi tua 100,000 tunnell o lo y flwyddyn i lawr "
    "y cwm ar gamlas Castell-nedd i’w allforio; roedd gan waith haearn Mynachlog Nedd, a sefydlwyd yn 1792, ddwy ffwrnais "
    "chwyth, ffowndri a ffatri beiriannau, ac adeiladai longau stêm haearn, peiriannau chwythu a rholio i weithfeydd haearn "
    "ledled Cymru, peiriannau pwmpio i Gernyw a pheiriannau i gwmnïau mwyngloddio Anglo-Mexican a Real del Monte, a "
    "locomotifau, gan gyflogi tua 400; safai gweithfeydd copr y Crown a’r Mines Royal i’r de o Fynachlog Nedd; rhedai "
    "camlas Castell-nedd dair milltir ar ddeg o Lansawel hyd at ymyl blaen y cwm, wedi’i chysylltu yn Aberdulais gan "
    "draphont garreg o un bwa ar ddeg â chamlas Cyffordd Abertawe a Chastell-nedd, a redai naw milltir heb loc; roedd y "
    "porthladd allanol yn Llansawel; byddai rheilffordd De Cymru’n mynd heibio’r dref, a rheilffordd Cwm Nedd yn rhedeg i "
    "Ferthyr, a dechreuwyd gorsaf i’r ddwy yn 1849; rhoddodd Edward II siarter, a gosododd siarter Iago II y llywodraeth yn "
    "nwylo portreeve, deuddeg henadur a bwrdeisiaid."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp242-255")

ADD["town:town-neath"] = dict(
    en=[
        "## A Town of Learning and Engines",
        "The Neath that Wallace knew in the 1840s was a busy and thoughtful town. When Samuel Lewis described it in 1849 "
        "it had nearly five thousand people, and it kept up a philosophical society, a museum, a library and a mechanics’ "
        "institute, while concerts and balls were held at the Castle hotel for the many visitors who came to see the "
        "waterfalls of the upper vale.[[cite:f19c-lewis-neath]]",
        "About a mile from the town stood the Neath Abbey ironworks, set up in 1792. It had two blast furnaces, a foundry "
        "and an engine factory, and it built iron steamboats. From it came the great engines that blew the furnaces and "
        "drove the rolling mills of ironworks all over Wales, the pumping engines of many Cornish mines, engines for the "
        "Anglo-Mexican and Real del Monte mining companies across the ocean, and locomotives for the railways and "
        "tramroads. About four hundred people worked there.[[cite:f19c-lewis-neath]]",
        "South of the abbey, on the west bank of the river, stood two copper works, the Crown and the Mines Royal, belonging "
        "to the two copper companies of those names.[[cite:f19c-lewis-neath]]",
        "## Canal, Port and Railway",
        "All this industry needed a way to the sea. About 100,000 tons of coal a year came down the vale by the Neath canal "
        "alone, to be shipped to Somerset, Devon, Cornwall and Ireland. The canal ran thirteen miles, from Briton Ferry to "
        "near the head of the vale. At Aberdulais a stone aqueduct of eleven arches joined it to the Swansea and Neath "
        "Junction canal, which ran nine miles without a single lock.[[cite:f19c-lewis-neath]]",
        "The out-port was at Briton Ferry, though ships of good size could sail up to the town itself. In 1849 the railway "
        "was coming too: the great South Wales line was to pass by Neath, the Vale of Neath railway was to run up to "
        "Merthyr, and a station for both had been begun.[[cite:f19c-lewis-neath]]",
        "## The Lords of Neath and a Welsh Victory",
        "Lewis also looked back to the town’s first days as a castle town. After the Norman conquest of Glamorgan, Richard "
        "de Granville was given the lordship of Neath, but the castle, it was said, had belonged first to Iestyn ap "
        "Gwrgant, who was supposed to have built it. The abbey that Richard founded was "
        "built, by tradition, to the designs of a famous architect from Palestine named Lalys.[[cite:f19c-lewis-neath]]",
        "Neath saw a great Welsh victory too. Soon after Stephen became king of England, Gruffudd ap Rhys laid waste the "
        "Norman lands in Cardiganshire and came on into Glamorgan. The Normans rallied near Neath, and there, it is said, "
        "the Welsh army led by the sons of Caradog ab Iestyn, lords of the land between the Tawe and the Afan, fell upon "
        "them. Some three thousand men are supposed to have fallen; the Normans were utterly routed, and the few who "
        "survived fled to the castles of Gower.[[cite:f19c-lewis-neath]]",
        "The town grew on under its charters, one from Edward II and another from James II, which gave its government to a "
        "portreeve, twelve aldermen and the burgesses. So the place of the Roman fort and the Welsh lords became, in time, "
        "the busy town of engines, canals and learning that welcomed the young Wallace.[[cite:f19c-lewis-neath]]",
    ],
    cy=[
        "## Tref dysg a pheiriannau",
        "Tref brysur a meddylgar oedd y Castell-nedd a adwaenai Wallace yn y 1840au. Pan ddisgrifiodd Samuel Lewis hi yn 1849 "
        "roedd ganddi bron i bum mil o bobl, a chynhaliai gymdeithas athronyddol, amgueddfa, llyfrgell a sefydliad y "
        "gweithwyr, tra cynhelid cyngherddau a dawnsfeydd yng ngwesty’r Castle i’r ymwelwyr niferus a ddeuai i weld "
        "rhaeadrau blaen y cwm.[[cite:f19c-lewis-neath]]",
        "Tua milltir o’r dref safai gwaith haearn Mynachlog Nedd, a sefydlwyd yn 1792. Roedd ganddo ddwy ffwrnais chwyth, "
        "ffowndri a ffatri beiriannau, ac adeiladai longau stêm haearn. Ohono y daeth y peiriannau mawr a chwythai "
        "ffwrneisi ac a yrrai felinau rholio gweithfeydd haearn drwy Gymru, peiriannau pwmpio llawer o fwyngloddiau Cernyw, "
        "peiriannau i gwmnïau mwyngloddio Anglo-Mexican a Real del Monte dros y cefnfor, a locomotifau i’r rheilffyrdd a’r "
        "tramffyrdd. Gweithiai tua phedwar cant o bobl yno.[[cite:f19c-lewis-neath]]",
        "I’r de o’r abaty, ar lan orllewinol yr afon, safai dau waith copr, y Crown a’r Mines Royal, yn eiddo i’r "
        "ddau gwmni copr o’r un enwau.[[cite:f19c-lewis-neath]]",
        "## Camlas, porthladd a rheilffordd",
        "Roedd ar yr holl ddiwydiant hwn angen ffordd i’r môr. Dôi tua 100,000 tunnell o lo y flwyddyn i lawr y cwm ar "
        "gamlas Castell-nedd yn unig, i’w gludo i Wlad yr Haf, Dyfnaint, Cernyw ac Iwerddon. Rhedai’r gamlas dair milltir ar "
        "ddeg, o Lansawel hyd at ymyl blaen y cwm. Yn Aberdulais cysylltai traphont garreg o un bwa ar ddeg hi â chamlas "
        "Cyffordd Abertawe a Chastell-nedd, a redai naw milltir heb un loc.[[cite:f19c-lewis-neath]]",
        "Roedd y porthladd allanol yn Llansawel, er y gallai llongau go fawr hwylio i fyny at y dref ei hun. Yn 1849 roedd y "
        "rheilffordd yn dod hefyd: roedd rheilffordd fawr De Cymru i fynd heibio Castell-nedd, rheilffordd Cwm Nedd i redeg "
        "i fyny i Ferthyr, ac roedd gorsaf i’r ddwy wedi’i dechrau.[[cite:f19c-lewis-neath]]",
        "## Arglwyddi Nedd a buddugoliaeth Gymreig",
        "Edrychodd Lewis yn ôl hefyd at ddyddiau cyntaf y dref fel tref castell. Wedi concwest y Normaniaid ar Forgannwg, "
        "rhoddwyd arglwyddiaeth Nedd i Richard de Granville, ond dywedid i’r castell berthyn yn gyntaf i Iestyn ap Gwrgant, "
        "y tybid iddo ei godi. Codwyd yr abaty a sefydlodd Richard, yn ôl traddodiad, o "
        "gynlluniau pensaer enwog o Balesteina o’r enw Lalys.[[cite:f19c-lewis-neath]]",
        "Gwelodd Castell-nedd fuddugoliaeth fawr i’r Cymry hefyd. Yn fuan wedi i Steffan ddod yn frenin Lloegr, anrheithiodd "
        "Gruffudd ap Rhys diroedd y Normaniaid yng Ngheredigion a dod ymlaen i Forgannwg. Ymgasglodd y Normaniaid ger "
        "Castell-nedd, ac yno, meddir, y disgynnodd byddin y Cymry dan arweiniad meibion Caradog ab Iestyn, arglwyddi’r tir "
        "rhwng Tawe ac Afan, arnynt. Tybir i tua thair mil o ddynion syrthio; gyrrwyd y Normaniaid ar ffo’n llwyr, a ffodd yr "
        "ychydig a oroesodd i gestyll Gŵyr.[[cite:f19c-lewis-neath]]",
        "Tyfodd y dref dan ei siarteri, un gan Edward II ac un arall gan Iago II, a roddai ei llywodraeth i bortreeve, deuddeg "
        "henadur a’r bwrdeisiaid. Felly daeth lle’r gaer Rufeinig a’r arglwyddi Cymreig, ymhen amser, yn dref brysur y "
        "peiriannau, y camlesi a’r dysg a groesawodd y Wallace ifanc.[[cite:f19c-lewis-neath]]",
    ],
)

# ---------------------------------------------------------------- Relief of Ladysmith
_c("f19c-rwf2-1900", ("Cary & McCance, vol. 2", "Cary a McCance, cyf. 2"),
   "Regimental Records of the Royal Welch Fusiliers, vol. II, pp. 228–240: the 1st Battalion in Natal and the west, 1899–1900",
   _RWF,
   ("The battalion sailed with 1,074 warrant officers, NCOs and men, and gave a section of 30 under Lieutenant the Hon. C. R. "
    "Clegg-Hill to the 2nd Mounted Infantry; at Cape Town on 13 November it was ordered on to Durban for Sir Francis Clery’s "
    "force for the defence of Natal and the relief of Ladysmith, arrived on 17 November and went by train to the Mooi "
    "River, where officers and men had a trying time with hard work and outpost duty; water dug from the sandy bed of the "
    "Gomba proved contaminated and sowed the enteric fever at Modder Spruit after the relief; the brigade lost 18 officers "
    "and 350 rank and file killed and wounded from 22 to 26 February; Major-General Hildyard wrote from Surprise Hill Camp "
    "on 6 March 1900 of the 2nd Royal Fusiliers and 1st Royal Welch Fusiliers, attached to his brigade from 24 to 27 "
    "February: ‘Exceptional coolness and gallantry were exhibited by all ranks during a very trying period’, exposed daily "
    "to close frontal fire at 200 yards in some cases, to enfilading rifle and artillery fire, and at night to alarms; "
    "‘Their conduct throughout was most gratifying and was worthy of the high reputation of both regiments’; Captain Gough "
    "took command after Thorold was killed; after the relief Hart’s and Barton’s brigades became the 10th Division under "
    "Sir Archibald Hunter; on 12 March the brigade marched to Modder Spruit; on 15 March 100 reservists and the Volunteer "
    "Company (114 all ranks) under Captain Keene and Lieutenants Jones, Parry and Bamford joined, bringing the battalion to "
    "31 officers and 1,200 men; the regimental goat rejoined on 25 March; Lieutenant Salt died on 3 April; the battalion "
    "left Ladysmith on 14 April in four special trains, embarked at Durban on Easter Sunday, 15 April, in the Hawarden "
    "Castle, and reached Dronfield camp near Kimberley on 28 April; a draft of 100 men joined there, bringing the battalion to 27 officers and 1,099 men, besides 225 sick left in Natal and at Cape Town; on 1 May Captain Gough went sick with fever and Captain P. R. Mantell took command; for Mahon’s flying column to relieve Mafeking each "
    "battalion of the Fusilier Brigade gave 25 picked men, the Royal Welch under 2nd Lieutenant H. V. V. Kyrke; on 5 May, at "
    "Rooidam, the Royal Welch Fusiliers formed the advance guard; the regiment’s Queen’s South Africa Medal bore the bars "
    "‘Relief of Mafeking’, ‘Tugela Heights’, ‘Relief of Ladysmith’, ‘Transvaal’ and ‘Orange Free State’.",
    "Hwyliodd y bataliwn gyda 1,074 o swyddogion gwarant, is-swyddogion a dynion, a rhoddodd adran o 30 dan yr Is-gapten "
    "C. R. Clegg-Hill i’r 2il Wŷr Traed ar Feirch; yn Cape Town ar 13 Tachwedd fe’i gorchmynnwyd ymlaen i Durban i lu Syr "
    "Francis Clery i amddiffyn Natal ac i ryddhau Ladysmith, cyrhaeddodd ar 17 Tachwedd ac aeth ar y trên i afon Mooi, lle "
    "cafodd swyddogion a dynion amser caled gyda gwaith trwm a dyletswydd gwylio; profodd y dŵr a gloddiwyd o wely tywodlyd "
    "y Gomba yn llygredig a hau’r dwymyn enterig yn Modder Spruit wedi’r rhyddhau; collodd y frigâd 18 swyddog a 350 o "
    "filwyr wedi’u lladd a’u clwyfo rhwng 22 a 26 Chwefror; ysgrifennodd yr Uwchfrigadydd Hildyard o Surprise Hill Camp ar "
    "6 Mawrth 1900 am yr 2il Ffiwsilwyr Brenhinol a’r 1af Ffiwsilwyr Cymreig, a fu ynghlwm wrth ei frigâd o 24 hyd 27 "
    "Chwefror, fod pob rheng wedi dangos pwyll a dewrder eithriadol mewn cyfnod anodd iawn, dan dân agos o’r blaen, weithiau "
    "o 200 llath, dan dân reiffl a magnelau o’r ystlys, a dan rybuddion yn y nos, a bod eu hymddygiad yn deilwng o enw da "
    "uchel y ddwy gatrawd; cymerodd y Capten Gough yr awenau wedi lladd Thorold; wedi’r rhyddhau ffurfiwyd brigadau Hart a "
    "Barton yn 10fed Adran dan Syr Archibald Hunter; ar 12 Mawrth gorymdeithiodd y frigâd i Modder Spruit; ar 15 Mawrth "
    "ymunodd 100 o filwyr wrth gefn a’r Cwmni Gwirfoddol (114 o bob rheng) dan y Capten Keene a’r Is-gapteiniaid Jones, "
    "Parry a Bamford, gan ddod â’r bataliwn i 31 swyddog a 1,200 o ddynion; ailymunodd gafr y gatrawd ar 25 Mawrth; bu farw’r "
    "Is-gapten Salt ar 3 Ebrill; gadawodd y bataliwn Ladysmith ar 14 Ebrill mewn pedwar trên arbennig, mynd ar fwrdd yr "
    "Hawarden Castle yn Durban ar Sul y Pasg, 15 Ebrill, a chyrraedd gwersyll Dronfield ger Kimberley ar 28 Ebrill; ymunodd mintai o 100 o ddynion yno, gan ddod â’r bataliwn i 27 swyddog a 1,099 o ddynion, heblaw 225 o gleifion a adawyd yn Natal ac yn Cape Town; ar 1 Mai aeth y Capten Gough yn sâl gan dwymyn a chymerodd y Capten P. R. Mantell yr awenau; i "
    "golofn hedfan Mahon i ryddhau Mafeking rhoddodd pob bataliwn o Frigâd y Ffiwsilwyr 25 o ddynion dethol, rhai’r "
    "Cymreig dan yr Ail Is-gapten H. V. V. Kyrke; ar 5 Mai, yn Rooidam, y Ffiwsilwyr Cymreig oedd y blaenlu; dygai Medal De "
    "Affrica’r Frenhines i’r gatrawd y barrau ‘Relief of Mafeking’, ‘Tugela Heights’, ‘Relief of Ladysmith’, ‘Transvaal’ "
    "ac ‘Orange Free State’."),
   "https://archive.org/download/royalwelchfusiliersvol2/RoyalWelchFusiliersVol2_djvu.txt")

ADD["battle:ladysmith1900"] = dict(
    en=[
        "## A Letter from Surprise Hill",
        "The men who marched into Ladysmith on 3 March had paid dearly for the honour. From 22 to 26 February their brigade "
        "had lost eighteen officers and 350 rank and file killed and wounded. On 6 "
        "March 1900, Major-General Hildyard wrote from Surprise Hill Camp about the two Fusilier battalions that had served "
        "under him from 24 to 27 February.[[cite:f19c-rwf2-1900]]",
        "‘Exceptional coolness and gallantry were exhibited by all ranks during a very trying period,’ he wrote. They had "
        "faced close fire from the Boer trenches every day, in places at two hundred yards, with rifle and artillery fire "
        "from the flank, and alarms all night. ‘Their conduct throughout was most gratifying and was worthy of the high "
        "reputation of both regiments.’ When Colonel Thorold fell, Captain Gough took command of the battalion.[[cite:f19c-rwf2-1900]]",
        "## Rest at Modder Spruit",
        "After the relief, Hart’s brigade and Barton’s Fusiliers became the 10th Division under Sir Archibald Hunter, and on "
        "12 March the Fusilier Brigade marched out to camp at Modder Spruit. It was a fine camping ground, and there the "
        "battalion was made strong again. On 15 March a hundred reservists arrived from home, and with them the Volunteer "
        "Company, 114 men of all ranks under Captain Keene and Lieutenants Jones, Parry and Bamford. The battalion now "
        "counted 31 officers and 1,200 men.[[cite:f19c-rwf2-1900]]",
        "On 25 March the regimental goat rejoined the battalion for duty. But the Tugela had left a hidden enemy behind. "
        "During the battles the Gomba stream had been dry, and the men had dug for water a few inches down in its sandy "
        "bed. The water was tainted, and it brought on the enteric fever at Modder Spruit, which took among others "
        "Lieutenant Salt, the hero of the Maxim gun. He died on 3 April, greatly mourned by all ranks.[[cite:f19c-rwf2-1900]]",
        "## West to Kimberley",
        "In April the 10th Division was ordered to the Cape Colony. The battalion left Ladysmith on 14 April in four special "
        "trains, went aboard the Hawarden Castle at Durban on Easter Sunday, and sailed round to Cape Town. On 28 April it "
        "reached Dronfield camp, a few miles north of Kimberley.[[cite:f19c-rwf2-1900]]",
        "A new task was waiting: the relief of Mafeking. A flying column was formed under Colonel Mahon, and each battalion "
        "of the Fusilier Brigade gave twenty-five picked men to it. The honour of leading the Royal Welch Fusiliers’ men "
        "fell to Second Lieutenant Kyrke. On 5 May, at Rooidam, the Royal Welch Fusiliers formed the advance guard of "
        "Hunter’s force as it moved to protect Mahon’s march.[[cite:f19c-rwf2-1900]]",
        "At Dronfield a draft of a hundred men from England joined, and the battalion stood at 27 officers and 1,099 men, "
        "besides 225 sick left behind in Natal and at Cape Town. On 1 May Captain Gough went down with fever, and Captain "
        "P. R. Mantell took command for the march north.[[cite:f19c-rwf2-1900]]",
        "The medals that the men of the regiment later wore told the whole road in a row of bars: ‘Tugela Heights’, "
        "‘Relief of Ladysmith’, ‘Relief of Mafeking’, ‘Transvaal’ and ‘Orange Free State’. The fourteen days on the "
        "Tugela had been only the beginning of a long march across South Africa.[[cite:f19c-rwf2-1900]]",
    ],
    cy=[
        "## Llythyr o Surprise Hill",
        "Roedd y dynion a orymdeithiodd i mewn i Ladysmith ar 3 Mawrth wedi talu’n ddrud am yr anrhydedd. Rhwng 22 a 26 "
        "Chwefror collodd eu brigâd ddeunaw swyddog a 350 o filwyr wedi’u lladd a’u clwyfo. Ar 6 Mawrth "
        "1900, ysgrifennodd yr Uwchfrigadydd Hildyard o Surprise Hill Camp am y ddau fataliwn o Ffiwsilwyr a fu’n "
        "gwasanaethu dano o 24 hyd 27 Chwefror.[[cite:f19c-rwf2-1900]]",
        "Dangosodd pob rheng, meddai, bwyll a dewrder eithriadol mewn cyfnod anodd iawn. Roeddent wedi wynebu tân agos o "
        "ffosydd y Boeriaid bob dydd, mewn mannau o ddau gan llath, gyda thân reiffl a magnelau o’r ystlys, a rhybuddion drwy’r "
        "nos. Roedd eu hymddygiad drwy’r cyfan, meddai, yn foddhaol dros ben ac yn deilwng o enw da uchel y ddwy gatrawd. Pan "
        "syrthiodd y Cyrnol Thorold, cymerodd y Capten Gough awenau’r bataliwn.[[cite:f19c-rwf2-1900]]",
        "## Seibiant yn Modder Spruit",
        "Wedi’r rhyddhau, daeth brigâd Hart a Ffiwsilwyr Barton yn 10fed Adran dan Syr Archibald Hunter, ac ar 12 Mawrth "
        "gorymdeithiodd Brigâd y Ffiwsilwyr allan i wersylla yn Modder Spruit. Roedd yn faes gwersylla ardderchog, ac yno "
        "gwnaed y bataliwn yn gryf eto. Ar 15 Mawrth cyrhaeddodd cant o filwyr wrth gefn o adref, a chyda hwy’r Cwmni "
        "Gwirfoddol, 114 o ddynion o bob rheng dan y Capten Keene a’r Is-gapteiniaid Jones, Parry a Bamford. Cyfrifai’r "
        "bataliwn bellach 31 swyddog a 1,200 o ddynion.[[cite:f19c-rwf2-1900]]",
        "Ar 25 Mawrth ailymunodd gafr y gatrawd â’r bataliwn i wasanaethu. Ond roedd y Tugela wedi gadael gelyn cudd ar ei ôl. "
        "Yn ystod y brwydrau roedd nant y Gomba yn sych, a bu’r dynion yn cloddio am ddŵr ychydig fodfeddi i lawr yn ei gwely "
        "tywodlyd. Roedd y dŵr yn llygredig, a daeth â’r dwymyn enterig yn Modder Spruit, a gymerodd ymhlith eraill yr "
        "Is-gapten Salt, arwr y gwn Maxim. Bu farw ar 3 Ebrill, a galarodd pob rheng yn fawr amdano.[[cite:f19c-rwf2-1900]]",
        "## Tua’r gorllewin i Kimberley",
        "Yn Ebrill gorchmynnwyd y 10fed Adran i Drefedigaeth y Penrhyn. Gadawodd y bataliwn Ladysmith ar 14 Ebrill mewn "
        "pedwar trên arbennig, mynd ar fwrdd yr Hawarden Castle yn Durban ar Sul y Pasg, a hwylio o amgylch i Cape Town. Ar 28 "
        "Ebrill cyrhaeddodd wersyll Dronfield, ychydig filltiroedd i’r gogledd o Kimberley.[[cite:f19c-rwf2-1900]]",
        "Roedd gwaith newydd yn aros: rhyddhau Mafeking. Ffurfiwyd colofn hedfan dan y Cyrnol Mahon, a rhoddodd pob bataliwn o "
        "Frigâd y Ffiwsilwyr bump ar hugain o ddynion dethol iddi. Syrthiodd yr anrhydedd o arwain dynion y Ffiwsilwyr "
        "Cymreig i’r Ail Is-gapten Kyrke. Ar 5 Mai, yn Rooidam, y Ffiwsilwyr Cymreig oedd blaenlu llu Hunter wrth iddo symud i "
        "warchod taith Mahon.[[cite:f19c-rwf2-1900]]",
        "Yn Dronfield ymunodd mintai o gant o ddynion o Loegr, a safai’r bataliwn ar 27 swyddog a 1,099 o ddynion, heblaw "
        "225 o gleifion a adawyd ar ôl yn Natal ac yn Cape Town. Ar 1 Mai aeth y Capten Gough yn sâl gan dwymyn, a chymerodd "
        "y Capten P. R. Mantell yr awenau ar gyfer y daith tua’r gogledd.[[cite:f19c-rwf2-1900]]",
        "Adroddai’r medalau a wisgodd dynion y gatrawd wedyn yr holl ffordd mewn rhes o farrau: ‘Tugela Heights’, ‘Relief "
        "of Ladysmith’, ‘Relief of Mafeking’, ‘Transvaal’ ac ‘Orange Free State’. Dim ond dechrau gorymdaith hir ar draws De "
        "Affrica oedd y pedwar diwrnod ar ddeg ar y Tugela.[[cite:f19c-rwf2-1900]]",
    ],
)

# ---------------------------------------------------------------- Richard Crawshay
_c("f19c-dwb-crawshay", ("DWB", "Y Bywgraffiadur"), "CRAWSHAY family, of Cyfarthfa, Glamorganshire, industrialists", _DWB,
   ("Richard Crawshay, son of William Crawshay, a Yorkshire yeoman, left home at sixteen and after travelling for twenty "
    "days arrived in London without money; he sold his pony for £15 and took work in an iron warehouse selling flat-irons; "
    "he won his master’s confidence and his daughter, and in the end became sole proprietor and wealthy; at Merthyr he took "
    "over Homfray’s lease at Cyfarthfa for boring cannon; he adopted Cort’s methods, built new furnaces, forges and mills, "
    "and was one of the chief promoters of the Glamorgan Canal, opened from Merthyr to Cardiff in 1794; he took advantage "
    "of the boom in the iron trade, the need for cannon in the Napoleonic wars and the dearness of iron from Sweden and "
    "Russia; he was much helped by his two young nephews, Joseph and Crawshay Bailey, sons of his sister Susanna; under his "
    "will his son received a three-eighths share, Benjamin Hall, husband of his daughter Charlotte and father of Sir "
    "Benjamin Hall, Baron Llanover, another three-eighths, and his nephew Joseph Bailey a quarter; he died on 27 June 1810 "
    "and was buried at Llandaff; William Crawshay I, ‘the most statesmanlike of the Crawshay Iron Kings’, bought Hall’s and "
    "Bailey’s shares and became sole proprietor, and his will was proved at £700,000.",
    "Gadawodd Richard Crawshay, mab William Crawshay, iwmon o Swydd Efrog, ei gartref yn un ar bymtheg oed ac wedi teithio am "
    "ugain diwrnod cyrhaeddodd Lundain heb arian; gwerthodd ei ferlyn am £15 a chael gwaith mewn warws haearn yn gwerthu "
    "heyrn smwddio; enillodd ymddiriedaeth ei feistr a’i ferch, ac yn y diwedd daeth yn unig berchennog ac yn gyfoethog; ym "
    "Merthyr cymerodd brydles Homfray yng Nghyfarthfa i durio gynnau mawr; mabwysiadodd ddulliau Cort, cododd ffwrneisi, "
    "gefeiliau a melinau newydd, a bu’n un o brif hyrwyddwyr Camlas Morgannwg, a agorwyd o Ferthyr i Gaerdydd yn 1794; "
    "manteisiodd ar ffyniant y fasnach haearn, yr angen am ynnau mawr yn rhyfeloedd Napoleon a drudwch haearn o Sweden a "
    "Rwsia; cafodd help mawr gan ei ddau nai ifanc, Joseph a Crawshay Bailey, meibion ei chwaer Susanna; dan ei ewyllys cafodd "
    "ei fab dri wythfed, Benjamin Hall, gŵr ei ferch Charlotte a thad Syr Benjamin Hall, Barwn Llanofer, dri wythfed arall, "
    "a’i nai Joseph Bailey chwarter; bu farw ar 27 Mehefin 1810 a’i gladdu yn Llandaf; prynodd William Crawshay I, ‘y mwyaf "
    "gwladweinyddol o Frenhinoedd Haearn y Crawshays’, gyfrannau Hall a Bailey a dod yn unig berchennog, a phrofwyd ei ewyllys "
    "ar £700,000."),
   "https://biography.wales/article/s-CRAW-CYF-1739")

ADD["person:richard-crawshay"] = dict(
    en=[
        "## Twenty Days to London",
        "The castle and the furnaces of Cyfarthfa go back to a boy on a pony. Richard Crawshay was the son of William "
        "Crawshay, a Yorkshire yeoman, and after a quarrel with his father he left home at sixteen. He travelled for twenty "
        "days and reached London without money. There he sold his pony for £15 and found work in an iron warehouse, "
        "selling flat-irons.[[cite:f19c-dwb-crawshay]]",
        "He won the confidence of his master, and of his master’s daughter too, and in the end he became the sole owner of "
        "the business and a wealthy man. When he heard of the new ironworks in south Wales, he saw a place to put his "
        "money to work.[[cite:f19c-dwb-crawshay]]",
        "## Cannon and the Canal",
        "His first hold at Cyfarthfa was Homfray’s lease there for boring cannon. Once he had the whole works, he built new "
        "furnaces, forges and mills, and he rode the great boom in iron of his day. The wars with Napoleon called for "
        "cannon, and iron from Sweden and Russia had grown dear, so Welsh iron was in great demand.[[cite:f19c-dwb-crawshay]]",
        "Crawshay was one of the chief promoters of the Glamorgan "
        "Canal, which was opened from Merthyr to Cardiff in 1794, the same year that he became sole owner of "
        "Cyfarthfa.[[cite:f19c-dwb-crawshay]] Where the Glamorgan Canal, the Aberdare Canal and the "
        "Taff Vale Railway passed through, a new place grew up that was long known as Navigation, and only in 1893 took the name "
        "Abercynon.[[cite:g09-rct-abercynon]]",
        "## Homes at Rhyd-y-car",
        "The works needed men and women, and they needed homes. In 1801 Merthyr was the largest town in Wales, with about "
        "7,000 people. Around 1795 to 1800 Richard Crawshay built two terraces of cottages at Rhyd-y-car for his workers, "
        "one of sixteen houses and one of thirteen.[[cite:te-rhyd-museum]]",
        "Six of those cottages now stand at St Fagans National Museum of History. They were taken down at Merthyr in 1982 "
        "and built up again between 1984 and 1987, each set out as a home of a different year from 1805 to 1985. In the "
        "first, of 1805, lives a young family from west Wales, the husband working in the iron ore mine, with oak furniture "
        "from west Wales given as wedding presents.[[cite:te-rhyd-museum]]",
        "In the early years the families drew their water from the stream, the Taff or the canal, and only after the "
        "cholera of 1849 and 1853 was a pump put in for them.[[cite:te-rhyd-museum]]",
        "## Nephews and Heirs",
        "Crawshay did not build alone. He was greatly helped by his two young nephews, Joseph and Crawshay Bailey, the sons "
        "of his sister Susanna. He died on 27 June 1810 and was "
        "buried at Llandaff.[[cite:f19c-dwb-crawshay]]",
        "Under his will his son William received three-eighths of the works. Another three-eighths went to Benjamin Hall, "
        "the husband of his daughter Charlotte, and the remaining quarter to his nephew Joseph Bailey. Charlotte and "
        "Benjamin Hall were the parents of Sir Benjamin Hall, later Lord Llanover.[[cite:f19c-dwb-crawshay]]",
        "William Crawshay I, whom the Dictionary calls ‘the most statesmanlike of the Crawshay Iron Kings’, then bought out "
        "Hall and Bailey and became the sole owner. When he died, his will was proved at £700,000. The penniless boy who "
        "sold his pony in London had founded a dynasty.[[cite:f19c-dwb-crawshay]]",
    ],
    cy=[
        "## Ugain diwrnod i Lundain",
        "Mae castell a ffwrneisi Cyfarthfa yn mynd yn ôl at fachgen ar ferlyn. Roedd Richard Crawshay yn fab i William Crawshay, "
        "iwmon o Swydd Efrog, ac wedi ffrae â’i dad gadawodd ei gartref yn un ar bymtheg oed. Teithiodd am ugain diwrnod a "
        "chyrraedd Llundain heb arian. Yno gwerthodd ei ferlyn am £15 a chael gwaith mewn warws haearn, yn gwerthu heyrn "
        "smwddio.[[cite:f19c-dwb-crawshay]]",
        "Enillodd ymddiriedaeth ei feistr, a merch ei feistr hefyd, ac yn y diwedd daeth yn unig berchennog y busnes ac yn ddyn "
        "cyfoethog. Pan glywodd am y gweithfeydd haearn newydd yn ne Cymru, gwelodd le i roi ei arian ar waith.[[cite:f19c-dwb-crawshay]]",
        "## Gynnau mawr a’r gamlas",
        "Ei afael cyntaf yng Nghyfarthfa oedd prydles Homfray yno i durio gynnau mawr. Wedi iddo gael y gwaith cyfan, cododd "
        "ffwrneisi, gefeiliau a melinau newydd, a marchogodd ffyniant mawr haearn ei ddydd. Galwai rhyfeloedd Napoleon am ynnau "
        "mawr, ac roedd haearn o Sweden a Rwsia wedi mynd yn ddrud, felly roedd galw mawr am haearn "
        "Cymru.[[cite:f19c-dwb-crawshay]]",
        "Bu Crawshay yn un o brif hyrwyddwyr Camlas Morgannwg, a "
        "agorwyd o Ferthyr i Gaerdydd yn 1794, yr un flwyddyn ag y daeth yn unig berchennog Cyfarthfa.[[cite:f19c-dwb-crawshay]] "
        "Lle’r âi Camlas Morgannwg, Camlas Aberdâr a Rheilffordd Dyffryn Taf drwodd, "
        "tyfodd lle newydd a adwaenid am amser hir fel Navigation, ac a gymerodd yr enw Abercynon dim ond yn "
        "1893.[[cite:g09-rct-abercynon]]",
        "## Cartrefi yn Rhyd-y-car",
        "Roedd ar y gwaith angen dynion a menywod, ac roedd arnynt hwythau angen cartrefi. Yn 1801 Merthyr oedd tref fwyaf "
        "Cymru, gyda thua 7,000 o bobl. Tua 1795 i 1800 cododd Richard Crawshay ddau deras o fythynnod yn Rhyd-y-car i’w "
        "weithwyr, un o un ar bymtheg o dai ac un o dri ar ddeg.[[cite:te-rhyd-museum]]",
        "Mae chwech o’r bythynnod hynny bellach yn sefyll yn Amgueddfa Werin Cymru, Sain Ffagan. Fe’u tynnwyd i lawr ym Merthyr "
        "yn 1982 a’u hailgodi rhwng 1984 a 1987, pob un wedi’i drefnu fel cartref o flwyddyn wahanol o 1805 hyd 1985. Yn y "
        "cyntaf, o 1805, mae teulu ifanc o orllewin Cymru’n byw, y gŵr yn gweithio yn y pwll mwyn haearn, gyda dodrefn derw "
        "o orllewin Cymru a gafwyd yn anrhegion priodas.[[cite:te-rhyd-museum]]",
        "Yn y blynyddoedd cynnar câi’r teuluoedd eu dŵr o’r nant, o afon Taf neu o’r gamlas, a dim ond wedi’r colera yn 1849 "
        "a 1853 y gosodwyd pwmp iddynt.[[cite:te-rhyd-museum]]",
        "## Neiaint ac etifeddion",
        "Nid adeiladodd Crawshay ar ei ben ei hun. Cafodd help mawr gan ei ddau nai ifanc, Joseph a Crawshay Bailey, meibion ei "
        "chwaer Susanna. Bu farw ar 27 Mehefin 1810 a’i gladdu yn "
        "Llandaf.[[cite:f19c-dwb-crawshay]]",
        "Dan ei ewyllys cafodd ei fab William dri wythfed o’r gwaith. Aeth tri wythfed arall i Benjamin Hall, gŵr ei ferch "
        "Charlotte, a’r chwarter arall i’w nai Joseph Bailey. Charlotte a Benjamin Hall oedd rhieni Syr Benjamin Hall, "
        "Arglwydd Llanofer wedyn.[[cite:f19c-dwb-crawshay]]",
        "Yna prynodd William Crawshay I, y mae’r Bywgraffiadur yn ei alw’n ‘y mwyaf gwladweinyddol o Frenhinoedd Haearn y "
        "Crawshays’, gyfrannau Hall a Bailey a dod yn unig berchennog. Pan fu farw, profwyd ei ewyllys ar £700,000. Roedd y "
        "bachgen heb geiniog a werthodd ei ferlyn yn Llundain wedi sefydlu llinach.[[cite:f19c-dwb-crawshay]]",
    ],
)

ADD["battle:llangwm994"] = dict(
    en=[
        "## The Age of the Sea-Rovers",
        "Llangwm was fought in years when the danger from the sea never left Maredudd’s people. In the half-century from "
        "950 to 1000, Lloyd found, it was unusual for more than five years to pass without a Danish attack on some part of "
        "Wales important enough to be written down in a chronicle. Anglesey, Llŷn, Dyfed and the shores of the Severn "
        "suffered most, but no part of the coast was wholly safe.[[cite:f19c-lloyd1-searovers]]",
        "The raiders came above all for the wealth of the churches. Aberffraw, the royal seat of Gwynedd, was sacked in "
        "968; Holyhead was plundered in 961, Tywyn in 963, Penmon in 971 and Clynnog in 978. St Davids was attacked in 982, "
        "in 988 and again in 999, and in 988 a whole row of holy places fell to them, Llanbadarn Fawr, Llandudoch, "
        "Llanilltud and Llancarfan among them.[[cite:f19c-lloyd1-searovers]]",
        "## The Sons of Harold of Limerick",
        "Much of the plunder was in living people. The Danes were traders as well as raiders, and the trade in captives "
        "was one of their richest. The most dangerous of all were the Danish house of Limerick, masters of the Hebrides and "
        "the Isle of Man. Magnus, or Maccus, son of Harold, of that line, made a descent on Penmon in 971.[[cite:f19c-lloyd1-searovers]]",
        "His brother Godfrey led a fleet to Wales again and again: against Anglesey in 972, against the same island in 980, "
        "against Dyfed in 982 and, a third time, against Anglesey in 987, when a thousand of the Cymry were left dead and "
        "two thousand carried off. The fame of that day reached even the annals of Ireland.[[cite:f19c-lloyd1-searovers]]",
        "Maredudd did not abandon those who were taken. In 989 he bought back very many of his people from captivity, at a "
        "cost of one penny a head, and Lloyd praises the alert and resourceful spirit he showed in his dealings with the "
        "sea-rovers.[[cite:f19c-lloyd1-searovers]]",
        "## A King of Mark",
        "Lloyd sets the thirteen years of Maredudd’s rule, from 986 to 999, against the confusion that came before. He held "
        "both north and south Wales, and he stood boldly against the English and the Norse alike. He led a raid into Maes "
        "Hyfaidd, by Radnor, and for his times he was, in Lloyd’s words, a man of mark, not undeserving of the title the Bruts "
        "gave him, ‘most famous king of the Britons’.[[cite:f19c-lloyd1-searovers]]",
        "Lloyd also gives the key to the dating of the reign: the true year is found by adding one year to the date in "
        "Brenhinedd y Saeson, and he checks it against events in the Irish and English chronicles, such as a cattle plague "
        "and the death of a son of Olaf Cuaran of Dublin. That is how the battle by Llangwm comes to stand in "
        "994.[[cite:f19c-lloyd1-searovers]]",
        "Yet his reign was a troubled one, Lloyd writes, shaken by attacks from abroad and by movements at home for his "
        "nephew Edwin ab Einion and for the sons of Meurig ab Idwal, who sought to win back Gwynedd for the old line. "
        "Llangwm was one of the days on which that struggle came to battle, and Tewdwr ab Einion, Edwin’s brother, fell "
        "there.[[cite:f19c-lloyd1-searovers]]",
    ],
    cy=[
        "## Oes y môr-ladron",
        "Ymladdwyd Llangwm mewn blynyddoedd pan na adawai perygl y môr bobl Maredudd byth. Yn yr hanner canrif o 950 hyd 1000, "
        "canfu Lloyd, anarferol oedd i fwy na phum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar ryw ran o Gymru a oedd "
        "yn ddigon pwysig i’w gofnodi mewn cronicl. Môn, Llŷn, Dyfed a glannau Hafren a ddioddefodd fwyaf, ond nid oedd unrhyw "
        "ran o’r arfordir yn gwbl ddiogel.[[cite:f19c-lloyd1-searovers]]",
        "Deuai’r ysbeilwyr yn anad dim am gyfoeth yr eglwysi. Anrheithiwyd Aberffraw, llys brenhinol Gwynedd, yn 968; "
        "ysbeiliwyd Caergybi yn 961, Tywyn yn 963, Penmon yn 971 a Chlynnog yn 978. Ymosodwyd ar Dyddewi yn 982, yn 988 ac eto "
        "yn 999, ac yn 988 syrthiodd rhes gyfan o fannau sanctaidd iddynt, Llanbadarn Fawr, Llandudoch, Llanilltud a "
        "Llancarfan yn eu plith.[[cite:f19c-lloyd1-searovers]]",
        "## Meibion Harald o Limerick",
        "Pobl fyw oedd llawer o’r ysbail. Masnachwyr yn ogystal ag ysbeilwyr oedd y Daniaid, a’r fasnach mewn caethion yn un "
        "o’u cyfoethocaf. Y mwyaf peryglus oll oedd tŷ Danaidd Limerick, meistri Ynysoedd Heledd ac Ynys Manaw. Gwnaeth "
        "Magnus, neu Maccus, fab Harald, o’r llinach honno, gyrch ar Benmon yn 971.[[cite:f19c-lloyd1-searovers]]",
        "Arweiniodd ei frawd Gwrthrych lynges i Gymru dro ar ôl tro: yn erbyn Môn yn 972, yn erbyn yr un ynys yn 980, yn "
        "erbyn Dyfed yn 982 ac, am y trydydd tro, yn erbyn Môn yn 987, pan adawyd mil o’r Cymry’n farw a dwy fil wedi’u dwyn "
        "ymaith. Cyrhaeddodd enw’r dydd hwnnw hyd yn oed annalau Iwerddon.[[cite:f19c-lloyd1-searovers]]",
        "Ni adawodd Maredudd y rhai a ddaliwyd. Yn 989 prynodd yn ôl lawer iawn o’i bobl o gaethiwed, am geiniog y pen, ac "
        "mae Lloyd yn canmol yr ysbryd effro a dyfeisgar a ddangosodd yn ei ymwneud â’r môr-ladron.[[cite:f19c-lloyd1-searovers]]",
        "## Brenin o bwys",
        "Mae Lloyd yn gosod tair blynedd ar ddeg teyrnasiad Maredudd, o 986 hyd 999, yn erbyn y dryswch a fu o’u blaen. Daliai "
        "ogledd a de Cymru, a safai’n eofn yn erbyn y Saeson a’r Llychlynwyr fel ei gilydd. Arweiniodd gyrch i Faes Hyfaidd, "
        "ger Maesyfed, ac am ei oes roedd, yng ngeiriau Lloyd, yn ŵr o bwys, nid heb haeddu’r teitl a roddodd y Brutiau "
        "iddo, ‘clotuorussaf vrenhin y brytanyeit’.[[cite:f19c-lloyd1-searovers]]",
        "Mae Lloyd hefyd yn rhoi’r allwedd i ddyddio’r teyrnasiad: ceir y flwyddyn gywir trwy ychwanegu un flwyddyn at y "
        "dyddiad ym Mrenhinedd y Saeson, ac mae’n ei brofi yn erbyn digwyddiadau yng nghronicl Iwerddon a Lloegr, fel haint ar "
        "y gwartheg a marw un o feibion Olaf Cuaran o Ddulyn. Dyna sut y daw’r frwydr ger Llangwm i sefyll yn "
        "994.[[cite:f19c-lloyd1-searovers]]",
        "Eto bu ei deyrnasiad yn un cythryblus, medd Lloyd, wedi’i ysgwyd gan ymosodiadau o dramor a chan symudiadau gartref o "
        "blaid ei nai Edwin ab Einion ac o blaid meibion Meurig ab Idwal, a geisiai adennill Gwynedd i’r hen linach. Llangwm "
        "oedd un o’r dyddiau y daeth y frwydr honno i ymladd, a syrthiodd Tewdwr ab Einion, brawd Edwin, "
        "yno.[[cite:f19c-lloyd1-searovers]]",
    ],
)
