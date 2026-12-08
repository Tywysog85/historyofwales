"""Five-minute top-ups, batch b28c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("DWB", "Y Bywgraffiadur")
_DWBBY = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LBS = ("Lives of the British Saints", "Lives of the British Saints")

# ================================================================ sources
_c("f28c-cllh", ("Ifor Williams", "Ifor Williams"), "Canu Llywarch Hen (1935), introduction, pp. liii–liv, lxxxix–xc",
   ("Ifor Williams, Canu Llywarch Hen (Cardiff, 1935)", "Ifor Williams, Canu Llywarch Hen (Caerdydd, 1935)"),
   ("Sir Ifor sets out the story he believes lay behind the first poem: Llywarch lost his sons one by one in the wars with the "
    "Saxons; one son, Gwên, had left the court to become a hermit (a bare theory of his own, he says); hearing that his brothers "
    "were all slain and no one was left to guard Rhyd Forlas on the Llawen near Oswestry, he put off his habit, armed and came "
    "home, where his mother at first did not know him; the englynion of mother and son follow, with the father breaking in; "
    "Urien had given Gwên a horn, but he would not sound it, and ‘Ar Ryd Forlas y llas Gwên’; the old man sings praise and lament: "
    "twenty-four sons, all gone. The next englynion belong to another story, the death of Pyll, slain before Gwên on the Ffraw; "
    "then grave englynion and verses for Talan, Dwc and Cyny. He dates the stories to about 850: in the sixth century the lands "
    "of the Britons were far wider, but in the poems Wales has shrunk to its present size, and Gwên, the last son, is slain on its "
    "border; one son was buried at Llangollen and another at Bwlch Rhiw Felen. He went to Llanfor to ask after Pabell Llywarch Hen, "
    "a circle of large stones, and Castell Llywarch, a mound, but found no one who knew where they were; above the church was a "
    "hillock with banks called Moel y Llan.",
    "Mae Syr Ifor yn gosod allan y stori a gredai oedd y tu ôl i’r gerdd gyntaf: collodd Llywarch ei feibion fesul un yn y "
    "rhyfeloedd â’r Saeson; roedd un mab, Gwên, wedi gadael y llys i fod yn feudwy (damcaniaeth noeth, meddai); wedi clywed bod ei "
    "frodyr i gyd wedi eu lladd ac nad oedd neb i wylio Rhyd Forlas ar Lawen ger Croesoswallt, bwriodd ei wisg, ymarfogodd a dod "
    "adref; dilyn englynion y fam a’r mab, a’r tad yn torri i mewn; rhoesai Urien gorn i Gwên, ond ni fynnai ei ganu, ac ‘Ar Ryd "
    "Forlas y llas Gwên’; mawl a marwnad yr hen ŵr: pedwar mab ar hugain, i gyd wedi mynd. Daw englynion Pyll wedyn, a laddwyd o "
    "flaen Gwên ar Afon Ffraw, ac englynion beddau a phenillion i Dalan, Dwc a Chyny. Dyddia’r cyfarwyddyd tua 850; claddwyd un mab "
    "yn Llangollen ac un arall ym Mwlch Rhiw Felen. Bu yn Llanfor yn holi am Babell Llywarch Hen a Chastell Llywarch, ond ni chafodd "
    "neb a wyddai ble’r oeddynt; uwchben yr eglwys roedd bryncyn â chloddiau o’r enw Moel y Llan."),
   "https://archive.org/details/canullywarchhen00llyw")

_c("f28c-dwb-gev", _DWB, "EVANS, Sir GERAINT LLEWELLYN (1922–1992), singer, by Rhidian Griffiths (2024)", _DWBBY,
   ("He studied at the Guildhall with the (albeit reluctant) support of the local authority, and there in 1948 made his first "
    "appearance in opera, as Don Alfonso in Così fan tutte, shortly before a small part at Covent Garden; he sang Rigoletto only "
    "once and decided it did not suit him; a perfectionist; his last Covent Garden appearance was on 4 June 1984 in Donizetti’s "
    "L’elisir d’amore; in his autobiography, A Knight at the Opera (1984), he praises his wife Brenda for her support and her "
    "constructive criticism; he claims a special place among Welsh singers, especially as a pioneer in the world of opera; sources "
    "include Patrick Hannan’s chapter in Hymns and Arias: Great Welsh Voices (2001).",
    "Astudiodd yn y Guildhall gyda chefnogaeth (anfodlon braidd) yr awdurdod lleol, a’i ymddangosiad cyntaf mewn opera yno yn 1948 "
    "oedd Don Alfonso yn Così fan tutte; canodd Rigoletto unwaith yn unig; perffeithydd; ei ymddangosiad olaf yn Covent Garden oedd "
    "4 Mehefin 1984 yn L’elisir d’amore; yn ei hunangofiant, A Knight at the Opera (1984), mae’n canmol ei wraig Brenda; arloeswr ym "
    "myd opera; ymhlith y ffynonellau mae pennod Patrick Hannan yn Hymns and Arias: Great Welsh Voices (2001)."),
   "https://biography.wales/article/s14-EVAN-LLE-1922")

_c("f28c-st-gev", ("Seattle Times", "Seattle Times"), "Sir Geraint Evans, Opera Star (21 September 1992)",
   ("The Seattle Times, from the Associated Press", "The Seattle Times, o’r Associated Press"),
   ("Jeremy Isaacs, general director of the Royal Opera House, said he was one of the greatest artists to sing at Covent Garden: "
    "‘He was perhaps the first great British singer of the postwar years to achieve success on the international stage’; as a "
    "young boy he joined the local Welsh Methodist chapel choir and won his first gold medal in a singing competition at four; he "
    "played the piano and taught himself the violin.",
    "Dywedodd Jeremy Isaacs ei fod yn un o’r artistiaid mwyaf i ganu yn Covent Garden; ymunodd â chôr y capel yn fachgen bach ac "
    "enillodd ei fedal aur gyntaf yn bedair oed; chwaraeai’r piano a dysgodd ei hun i ganu’r ffidil."),
   "https://archive.seattletimes.com/archive/19920921/1514253/sir-geraint-evans-opera-star")

_c("f28c-dwb-novello", _DWB, "NOVELLO, IVOR (DAVID IVOR DAVIES till 1927; 1893–1951), by Mary Auronwy James (2001)", _DWBBY,
   ("He attended Mrs Soulez’ school nearby; never sang in public after his voice broke at sixteen; came home as a piano teacher and "
    "accompanist at his mother’s concerts, and a year later left for London, where he continued as her accompanist and composed "
    "ballads; his first song, ‘Spring of the year’, was published when he was fifteen; besides 11 Aldwych he had a country home "
    "at Downley, Buckinghamshire, and later bought Redroofs, near Maidenhead; Sandy Wilson, Ivor (1975), gives a remarkable list of "
    "his songs, plays, films and musical plays and his work as producer and manager; sources include W. Macqueen-Pope (1951), "
    "James Harding (Caernarfon 1996), Graham Jones (Cardiff 1997) and Paul Webb (1999); the National Library of Wales holds Ivor "
    "Novello papers and letters, his letters with Sir Edward Marsh, the song Willow Pattern Plate, and Ivor Novello and Madame "
    "Clara Novello Davies memorabilia.",
    "Aeth i ysgol Mrs Soulez gerllaw; ni chanodd yn gyhoeddus wedi i’w lais dorri yn un ar bymtheg; daeth adref yn athro piano a "
    "chyfeilydd i’w fam, ac aeth i Lundain flwyddyn wedyn; cyhoeddwyd ei gân gyntaf, ‘Spring of the year’, yn bymtheg oed; roedd "
    "ganddo gartref yn Downley ac yn ddiweddarach Redroofs ger Maidenhead; mae llyfr Sandy Wilson, Ivor (1975), yn rhestru ei waith; "
    "bywgraffiadau gan Macqueen-Pope, Harding, Jones a Webb; mae ei bapurau a’i lythyrau yn Llyfrgell Genedlaethol Cymru."),
   "https://biography.wales/article/s2-NOVE-IVO-1893")

_c("f28c-lbs-tewdrig", _LBS, "vol. IV (1913), pp. 252–254: S. Tewdrig, King, Martyr",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints", "S. Baring-Gould a J. Fisher, The Lives of the British Saints"),
   ("What the incursions of the Saxons were, at an interval of thirty years, ‘we do not know’; the Saxons did not invade the Severn "
    "valley and destroy Gloucester till 577, but the reference is to earlier piratical expeditions by sea into the Bristol Channel, "
    "unrecorded in history.",
    "Nid oedd y Saeson wedi cyrraedd dyffryn Hafren a dinistrio Caerloyw tan 577; awgrymir mai cyrchoedd cynharach ar y môr i Fôr "
    "Hafren a olygir."),
   "https://archive.org/details/livesofbritishsa04bariuoft")

_c("f28c-evans-1461", ("Evans", "Evans"), "Wales and the Wars of the Roses (1915), chapter VII, pp. 142–145",
   ("H. T. Evans, Wales and the Wars of the Roses (Cambridge, 1915)", "H. T. Evans, Wales and the Wars of the Roses (Caergrawnt, 1915)"),
   ("Denbigh seems to have yielded without further pressure; early in 1462 Edward IV advanced money for the burgesses to rebuild "
    "houses burnt; after the stand at Tuthill on 16 October 1461 Jasper escaped to Ireland and was active there through the winter; "
    "the Yorkists did not press Harlech, perhaps more eager to be at the parliament of 4 November than to cross Snowdonia in "
    "winter; in 1455 there were 20 soldiers at Caernarfon, men-at-arms and archers among them, and in May 1460 eighteen, five of them "
    "soldiers of the town with their own captain; the petition in Edward’s first parliament says David ap Ieuan ap Eynon called "
    "himself Constable of Harlech, keeping it for Henry VI, Queen Margaret and Prince Edward; he was summoned to surrender before the "
    "Feast of the Purification, with pardon if he came peaceably to Caernarfon; the garrison defied it, and Harlech stayed a safe "
    "refuge for the Lancastrians and a link with Ireland and Scotland; the Welsh poets were unanimous as to the help it gave the "
    "cause; a new scheme had Jasper and the duke of Exeter land at Beaumaris by the appointment of Robert Gold, captain of the duke "
    "of Burgundy, with attacks from the north and south-east of England, but Edward destroyed it before it matured.",
    "Ildiodd Dinbych heb ragor o bwysau; yn gynnar yn 1462 rhoddodd Edward IV arian i’r bwrdeisiaid ailgodi tai a losgwyd; wedi Twt "
    "Hill dihangodd Siasbar i Iwerddon; ni phwysodd yr Iorciaid ar Harlech; yn 1455 roedd 20 o filwyr yng Nghaernarfon a 18 yn 1460; "
    "galwai Dafydd ab Ieuan ab Einion ei hun yn Gwnstabl Harlech dros Harri VI; gwrthododd y garsiwn ildio, a bu Harlech yn noddfa i’r "
    "Lancastriaid; roedd y beirdd yn unfryd am ei gymorth; cynllun i Siasbar a dug Exeter lanio ym Miwmares, a ddrylliwyd gan Edward."),
   "https://archive.org/details/waleswarsofroses00evanuoft")

_c("f28c-caesar-edw", ("Caesar", "Cesar"), "The Gallic War, book VI, chapters 13 and 14, translated by H. J. Edwards (1917)",
   ("Julius Caesar, The Gallic War, Loeb Classical Library, on LacusCurtius", "Iŵl Cesar, The Gallic War, Loeb Classical Library, ar LacusCurtius"),
   ("Of all the Druids one is chief; at his death another preeminent in position succeeds, or if several are equal they strive for "
    "the primacy by the vote of the Druids; at a certain time of the year they meet within the borders of the Carnutes, whose "
    "territory is reckoned the centre of all Gaul, in a consecrated spot, and all who have disputes assemble there and obey their "
    "judgments; ‘It is believed that their rule of life was discovered in Britain and transferred thence to Gaul; and to-day those "
    "who would study the subject more accurately journey, as a rule, to Britain to learn it.’ Caesar believes they keep their "
    "teaching out of writing so that it should not become common property and so that learners should not rely on writing and "
    "neglect the memory, for the help of writing tends to relax the diligence of the student.",
    "Mae un derwydd yn bennaf dros y lleill, a dewisir ei olynydd trwy bleidlais; ar adeg arbennig o’r flwyddyn cyfarfyddant ar "
    "dir y Carnutes, canol Gâl, mewn man cysegredig; credir i’w dysg gael ei darganfod ym Mhrydain; nid ysgrifennant eu dysg rhag "
    "iddi fynd yn eiddo i bawb a rhag i’r disgyblion esgeuluso’r cof."),
   "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Caesar/Gallic_War/6B*.html")

_c("f28c-dwb-meic", _DWB, "STEPHENS, MEIC (1938–2018), writer, editor and literary administrator, by Desmond Clifford", _DWBBY,
   ("Born 23 July 1938 at 50 Meadow Street, Treforest; Pontypridd Boys Grammar School; studied French at Aberystwyth, where he "
    "became a nationalist; learned Welsh, taught by Islwyn Ffowc Elis at Bangor; took part in the first protest of Cymdeithas yr Iaith "
    "at Pont Trefechan, Aberystwyth, in 1963; painted the original ‘Cofiwch Tryweryn’ slogan near Llanrhystud; pictured carrying "
    "Gwynfor Evans aloft at his Carmarthen by-election victory in 1966; launched Poetry Wales in 1965; literature director of the "
    "Welsh Arts Council 1967–1990; edited The Oxford Companion to the Literature of Wales (1986); Professor of Welsh Writing in "
    "English at the University of Glamorgan 2000–2005.",
    "Ganed 23 Gorffennaf 1938 yn 50 Meadow Street, Trefforest; astudiodd Ffrangeg yn Aberystwyth; dysgodd Gymraeg gan Islwyn Ffowc "
    "Elis; bu ym mhrotest gyntaf Cymdeithas yr Iaith ar Bont Trefechan yn 1963; peintiodd y slogan gwreiddiol ger Llanrhystud; "
    "sefydlodd Poetry Wales yn 1965; cyfarwyddwr llenyddiaeth Cyngor Celfyddydau Cymru 1967–1990; golygodd The Oxford Companion to "
    "the Literature of Wales (1986); Athro Ysgrifennu Cymreig yn Saesneg ym Mhrifysgol Morgannwg 2000–2005."),
   "https://biography.wales/article/s14-STEP-MEI-1938")

_c("f28c-lbs-cyndeyrn", _LBS, "vol. II (1908), pp. 231–232 and 240: S. Cyndeyrn (Kentigern)",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints", "S. Baring-Gould a J. Fisher, The Lives of the British Saints"),
   ("The materials for his Life: a fragment by an anonymous monk addressed to Hubert, bishop of Glasgow (1147–1164), breaking off "
    "when Kentigern becomes a disciple of St Servan; a complete Life by Joscelyn of Furness, probably of 1180, addressed to Joscelyn, "
    "bishop of Glasgow, based on an earlier Glasgow Life and a document in Irish; a Life by John of Tynemouth based on Joscelyn; and "
    "a fragment of the early fourteenth century in the Red Book of St Asaph. Bishop Forbes makes him the contemporary of Columba, "
    "Servanus and Terreanus, closely connected with the saints of Wales in the age of David, Illtud, Samson and Teilo, and the time "
    "of Arthur, ‘a Christian prince who combated in twelve battles Octa, the son, and Ebessa, the nephew of Hengest’. He died on a "
    "Sunday, in 603 according to some, 612 according to the Annales Cambriae; his day is 13 January, on which Sunday fell in 603 and "
    "614, and the first is preferred; he was buried where Glasgow cathedral now stands; in art he is shown with fish and ring.",
    "Ffynonellau ei Fuchedd: darn gan fynach dienw i Hubert, esgob Glasgow (1147–1164); Buchedd gyflawn gan Joscelyn o Furness tua "
    "1180; Buchedd gan John o Tynemouth; a darn yn Llyfr Coch Llanelwy. Mae’r Esgob Forbes yn ei osod yn oes Dewi, Illtud, Samson a "
    "Theilo, ac oes Arthur, tywysog Cristnogol a ymladdodd ddeuddeg brwydr yn erbyn Octa ac Ebissa. Bu farw ar y Sul, yn 603 yn ôl "
    "rhai, 612 yn ôl Annales Cambriae; claddwyd ef lle mae eglwys gadeiriol Glasgow; fe’i darlunnir â physgodyn a modrwy."),
   "https://archive.org/details/livesofbritishsa02bariuoft")

_c("f28c-lloyd1-rhodri", ("Lloyd", "Lloyd"), "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter X, pp. 325–327",
   ("J. E. Lloyd, A History of Wales, vol. I (1911)", "J. E. Lloyd, A History of Wales, cyf. I (1911)"),
   ("Defeat had perhaps prepared the men of Powys to accept a deliverer from Snowdon, for the conflict with Mercia had gone hardly "
    "with them; the Mercians called in their West Saxon overlords, and in 830 Egbert and in 853 Æthelwulf led armies against the "
    "Welsh, whose victories were chiefly at the expense of Powys; Rhodri’s second gain was Seisyllwg, the union of Ceredigion and "
    "Ystrad Tywi, soon after 872, when Gwgon, the last king of Ceredigion, was drowned; his marriage to Angharad, Gwgon’s sister, "
    "gave him no legal claim but made it easy to intervene and gave his sons rights there; at his death he held all North Wales and "
    "the South outside Dyfed, Brycheiniog, Gwent and Glywysing; Anglesey was ravaged in 853 or 854 by the ‘black’ Danes; in 856 "
    "Rhodri killed their leader Horm; the ‘gwaith dyw Sul’, Sunday’s fight, in Anglesey in 877 was against the heathen, and the "
    "Irish chronicles say Rhodri sought safety in Ireland that year; next year he was back and fell, with his son (or brother) "
    "Gwriad, to English enmity; a later rout of the English was hailed as ‘God’s vengeance for the slaughter of Rhodri’; Asser "
    "says his sons were a vigorous brood working strenuously together against the remaining dynasties of the south.",
    "Efallai i drechu baratoi gwŷr Powys i dderbyn gwaredwr o Eryri; yn 830 ac 853 arweiniodd Egbert ac Æthelwulf fyddinoedd yn "
    "erbyn y Cymry; enillodd Rhodri Seisyllwg wedi boddi Gwgon yn 872, a phriododd Angharad ei chwaer; anrheithiwyd Môn gan y "
    "Daniaid duon yn 853 neu 854; yn 856 lladdodd Rhodri eu harweinydd Horm; ymladdwyd ‘gwaith dyw Sul’ ym Môn yn 877; y flwyddyn "
    "wedyn lladdwyd Rhodri a Gwriad gan y Saeson; galwyd buddugoliaeth ddiweddarach yn ddial Duw am ladd Rhodri; dywed Asser fod "
    "ei feibion yn llinach egnïol."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

_c("f28c-pcw-criccieth", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Criccieth – Evacuees",
   ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   ("War was declared on 3 September and the first evacuees arrived in Criccieth that day; the Town Council and voluntary "
    "organisations worked together to find homes; Henry Jones remembered ‘a hundred or more children coming off the train - kids of "
    "all sizes and ages with big labels fastened to their coats with names on them, a gas mask box and a small case each’; each "
    "house took one or two; ‘I remember the Criccieth women crying when they saw these sad little children’; the children were from "
    "Merseyside; many lifelong friendships were made and some evacuees stayed or came back to live; Dafydd Henry Williams remembered "
    "Emily Jones, a girl of seven or eight from Birkenhead, at 7 Bryntirion Terrace, who stayed until 1949; her eldest brother "
    "Rodney became a postman in Criccieth; local children went to school in the morning and evacuees in the afternoon, changing over "
    "every week; King’s School, Worcester, moved to Criccieth in September, with lessons at the Towers (24 Marine Terrace).",
    "Daeth y faciwîs cyntaf i Gricieth ar 3 Medi; cofiai Henry Jones gant a mwy o blant yn dod oddi ar y trên â labeli mawr ar eu "
    "cotiau; cymerodd pob tŷ un neu ddau; roedden nhw o Lannau Mersi; arhosodd Emily Jones o Benbedw yn 7 Bryntirion Terrace tan "
    "1949, a daeth ei brawd Rodney yn bostmon; âi plant lleol i’r ysgol yn y bore a’r faciwîs yn y prynhawn; symudodd King’s School, "
    "Worcester, i Gricieth."),
   "https://www.peoplescollection.wales/items/1780901")

_c("f28c-pcw-maes", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Evacuees at Maesydderwen 1941",
   ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   ("A large contingent of children from Liverpool arrived at Maesydderwen County School, Ystradgynlais, on 19 March 1941 after parts "
    "of South Wales were designated reception areas; later evacuees came from Surrey and Kent, and others to escape the bombing of "
    "Swansea; the Western Mail of 7 January 1943 reported between 300 and 400 evacuated schoolchildren billeted in the Ystradgynlais "
    "area being entertained to a tea party at the Welfare Hall by the Rural District Council.",
    "Cyrhaeddodd plant o Lerpwl Ysgol Sir Maesydderwen, Ystradgynlais, ar 19 Mawrth 1941; daeth eraill o Surrey a Chaint ac o "
    "Abertawe; yn Ionawr 1943 cafodd rhwng 300 a 400 o faciwîs de parti yn Neuadd y Lles gan y Cyngor Dosbarth Gwledig."),
   "https://www.peoplescollection.wales/items/1396106")

_c("f28c-dwb-cynan", _DWB, "JONES, Sir CYNAN (ALBERT) EVANS (‘Cynan’; 1895–1970)", _DWBBY,
   ("The influence of John Masefield and J. C. Squire in the crown poems is so thoroughly assimilated that they are completely and "
    "distinctively Welsh; the narrative element is more conspicuous in his work than in that of any other Welsh poet; Y Tannau Coll "
    "was the second best crown poem at Ammanford in 1922; Ffarwel Weledig (1946), a short prose romance set in Macedonia; he wrote "
    "and produced pageants in Conwy castle (1927) and Caernarfon castle (1929, 1930); his most valuable contribution to drama was "
    "through extramural lectures, drama festivals, directing (sometimes acting) and adjudicating; he translated Masefield’s Good "
    "Friday and Norman Nicholson’s The Old Man of the Mountain and tutored a course for young actors of Cwmni Theatr Cymru; reader of "
    "Welsh plays for the Lord Chamberlain from 1931 until censorship ended in 1968; regional tutor for Anglesey from 1931 and staff "
    "tutor 1936–1960; joint-secretary of the National Eisteddfod Council in 1937; married Ellen J. Jones of Pwllheli in 1921 (a son "
    "and a daughter); she died in 1962, and in 1963 he married Menna Meirion Jones of Valley, Anglesey.",
    "Cymathwyd dylanwad Masefield a Squire mor llwyr nes bod y cerddi’n gwbl Gymreig; mae’r elfen storïol yn amlycach ganddo nag "
    "unrhyw fardd arall; Y Tannau Coll yn ail orau yn Rhydaman 1922; Ffarwel Weledig (1946) wedi ei lleoli ym Macedonia; pasiantau "
    "yng nghestyll Conwy a Chaernarfon; darllenydd dramâu Cymraeg i’r Arglwydd Siambrlen 1931–1968; tiwtor yn Ynys Môn o 1931; "
    "cyd-ysgrifennydd Cyngor yr Eisteddfod 1937; priododd Ellen J. Jones yn 1921 a Menna Meirion Jones yn 1963."),
   "https://biography.wales/article/s2-JONE-EVA-1895")

_c("f28c-lbs2-ceitho", _LBS, "vol. II (1908), pp. 101–102: S. Ceitho, Abbot, Confessor",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints", "S. Baring-Gould a J. Fisher, The Lives of the British Saints"),
   ("It is not certain who Cynyr was: there was a Cynyr son of Gwron ab Cunedda Wledig, and a Cynyr, called also Cynyr Ceinfarfog, "
    "the foster father of King Arthur in Penllyn and the father of Cai Hir, who gave his name to Caer Gai, near Bala; the Additional "
    "MS 14,886 calendar has ‘Pymsaint’ against 7 January; Ceitho is patron of Llangeitho, and his holy well, Ffynnon Geitho, which "
    "issues from the rock and forms a stream, is said to be tepid in winter and cold in summer.",
    "Nid yw’n sicr pwy oedd Cynyr: roedd Cynyr fab Gwron ap Cunedda Wledig, a Chynyr Ceinfarfog, tad maeth y Brenin Arthur ym "
    "Mhenllyn a thad Cai Hir, a roes ei enw i Gaer Gai ger y Bala; Ceitho yw nawddsant Llangeitho, a dywedir bod dŵr Ffynnon Geitho "
    "yn llugoer yn y gaeaf ac yn oer yn yr haf."),
   "https://archive.org/details/livesofbritishsa02bariuoft")

_c("f28c-lbs3-pumsaint", _LBS, "vol. III (1911), pp. 225–226, note 1: SS. Gwyn, Gwyno, Gwynoro, Celynin and Ceitho",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints", "S. Baring-Gould a J. Fisher, The Lives of the British Saints"),
   ("In the copy of the calendar in Panton MS 10 (about 1780) the words ‘er ynweth’ (at one time) of the Cwrtmawr copy have been "
    "read ‘i Erinwedd’, converting them into a name for their mother.",
    "Yn y copi o’r calendr yn llawysgrif Panton 10 (tua 1780) darllenwyd ‘er ynweth’ fel ‘i Erinwedd’, gan ei droi’n enw i’w mam."),
   "https://archive.org/details/livesofbritishsa03bariuoft")

_c("f28c-lbs3-gonery", _LBS, "vol. III (1911), pp. 133–134: S. Gonery, Priest, Confessor",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints", "S. Baring-Gould a J. Fisher, The Lives of the British Saints"),
   ("Goneri, a native of Britain who migrated to Armorica; there was a Gwynoro, son of Cynyr Farfwyn, one of the five saints; there "
    "is no further record of Gwynoro in Wales, but he and his brothers are commemorated at Llanpumsaint and formerly at the chapel "
    "of Pumsaint in Cynwyl Gaio; whether Gonery be this Gwynoro is impossible to say.",
    "Brodor o Brydain a aeth i Lydaw oedd Goneri; nid oes cofnod pellach o Wynoro yng Nghymru; amhosibl dweud ai Gwynoro yw Gonery."),
   "https://archive.org/details/livesofbritishsa03bariuoft")

_c("f28c-brad-conwy", ("Bradley", "Bradley"), "Owen Glyndwr and the Last Struggle for Welsh Independence (1901), chapter IV, pp. 140–141",
   ("A. G. Bradley, Owen Glyndwr (London, 1901)", "A. G. Bradley, Owen Glyndwr (Llundain, 1901)"),
   ("Much damage was done to Conway town by both besiegers and besieged; the king wrote to his son that as the castle fell by the "
    "carelessness of Henry Percy’s people, that ‘dear and faithful cousin’ ought to see it retaken without concessions and pay all "
    "the expenses out of his own pocket, and that if he himself was to pay the besiegers and their siege train he would like more "
    "for the outlay than a full and free pardon.",
    "Gwnaed llawer o ddifrod i dref Conwy gan y ddwy ochr; ysgrifennodd y brenin at ei fab fod y castell wedi syrthio trwy ddiofalwch "
    "pobl Henry Percy, ac y dylai Percy dalu’r gost o’i boced ei hun."),
   "https://archive.org/details/owenglyndwrlasts00brad")

_c("f28c-dwb-fw", _DWB, "THOMAS, FREDERICK HALL (Freddie Welsh; 1886–1927), by Moelwyn Idwal Williams (1959)", _DWBBY,
   ("In later years Welsh lived in America and became a director of the ‘health farm’ at Bayside, Long Island; he was also "
    "director-in-chief of the physical training department, Walter Reed Army General Hospital, Washington, D.C.; he died 28 July 1927.",
    "Yn ddiweddarach bu’n gyfarwyddwr fferm iechyd yn Bayside, Long Island, ac yn bennaeth hyfforddiant corfforol Ysbyty Walter "
    "Reed, Washington; bu farw 28 Gorffennaf 1927."),
   "https://biography.wales/article/s-THOM-HAL-1886")

_c("f28c-harris-fw", ("Gareth Harris", "Gareth Harris"), "Freddie Welsh: World Champion Lightweight Boxer, Pontypridd Legend (Revisited) (2004, 2021)",
   ("Gareth Harris, Coalopolis Publishing, on People’s Collection Wales", "Gareth Harris, Coalopolis Publishing, ar Gasgliad y Werin"),
   ("Foreword by Glyn Moses: only five true greats of boxing, two of them Welshmen, Freddie Welsh and Jimmy Wilde; Freddie lost the "
    "title to Benny Leonard, whom the Americans rated one of the best ever, and had boxed him twice in no-decision bouts, beating him "
    "once; at his health farm Jack Dempsey trained for Gene Tunney, Georges Carpentier for Dempsey and Jimmy Wilde for Pancho Villa; "
    "he could recite nearly all of Ruskin’s works; at the Ritchie fight Jim Corbett said Welsh was the only boxer whose side-stepping "
    "could perform the miracle of being in two places at once; in about 170 fights he was knocked out only once, sparring in 1910 "
    "with Joe Beckett; he died in 1927 aged 41. The book quotes ‘Pendragon’ in the Western Mail of 7 July 1914 (grief and despair "
    "for the Welsh people if he did not win), a big crowd including many hundred Welshmen at the Olympia weigh-in at two o’clock, "
    "and spectators fully 14,000 massed tier upon tier; Leonard out-pointed him in a ten-round no-decision bout at Madison Square "
    "Garden before over 9,000 (Calgary Daily Herald, 1 April 1916); in the return at Washington Park, Brooklyn, ‘Welsh trims "
    "Leonard’, his best performance since winning the title; he lost the title on 28 May 1917 at the Manhattan Casino, New York.",
    "Rhagair Glyn Moses: dim ond pum bocsiwr gwirioneddol fawr, dau ohonynt yn Gymry, Freddie Welsh a Jimmy Wilde; collodd y teitl i "
    "Benny Leonard; hyfforddodd Dempsey, Carpentier a Jimmy Wilde ar ei fferm iechyd; gallai adrodd bron holl waith Ruskin; meddai "
    "Jim Corbett y gallai fod mewn dau le ar unwaith; 14,000 yn Olympia; curodd Leonard yn Brooklyn yn 1916; collodd y teitl ar 28 "
    "Mai 1917 yn y Manhattan Casino, Efrog Newydd."),
   "https://www.peoplescollection.wales/sites/default/files/Freddie%20Welsh%20-%20World%20champion%20lightweight%20boxer%20-%20%20Pontypridd%20Legend%20-%20For%20People%27s%20Collection%20WAles.pdf")

_c("f28c-24th-rorke", ("Records of the 24th", "Cofnodion y 24ain"), "Historical Records of the 24th Regiment, from its formation, in 1689 (1892), pp. 246–256 and 270–272",
   ("G. Paton, F. Glennie and W. Penn Symons (eds), Historical Records of the 24th Regiment (London, 1892)",
    "G. Paton, F. Glennie a W. Penn Symons (gol.), Historical Records of the 24th Regiment (Llundain, 1892)"),
   ("On 23 January 1879, before light, the column marched again and reached Rorke’s Drift at 9 a.m.; heavy smoke was seen rising "
    "and Zulus retiring, but in Chelmsford’s words ‘to our intense relief’ the waving of hats was seen from inside a hastily-erected "
    "entrenchment, with three hundred and seventy Zulu dead around the post; four hundred bodies were found there; Colour-Sergeant "
    "Bourne received the distinguished service medal for his services at Rorke’s Drift and was later promoted to a commission as "
    "quarter-master of his battalion; on 13 April 1882 a memorial window placed by the regiment in the ancient church of St John’s "
    "Priory, Brecon, was unveiled and dedicated by the Bishop of St David’s; the Queen’s Colour, lost at Isandhlwana, was found in "
    "the Buffalo and brought back to Rorke’s Drift, the men of the 2nd battalion turning out and giving a hearty cheer; on 28 July "
    "1880 it was carried to Osborne, where Queen Victoria attached a wreath of immortelles to its pole; the Gazette: had it not been "
    "for the firm example and excellent behaviour of Lieutenants Chard and Bromhead the defence would not have been conducted with "
    "the intelligence and tenacity which so eminently characterized it.",
    "Ar 23 Ionawr 1879 cyrhaeddodd y golofn Rorke’s Drift am naw y bore a gweld hetiau’n chwifio; derbyniodd y Rhingyll Lliw Bourne "
    "fedal am ei wasanaeth; ar 13 Ebrill 1882 dadorchuddiwyd ffenestr goffa yn eglwys Priordy Sant Ioan, Aberhonddu; daethpwyd â "
    "Lliw’r Frenhines yn ôl o afon Buffalo i Rorke’s Drift; yn 1880 rhoddodd y Frenhines Victoria dorch ar ei bolyn yn Osborne."),
   "https://archive.org/details/historicalrecor00symogoog")

# ================================================================ pages
ADD["person:llywarch-hen"] = dict(
    en=[
        "## Gwên at the Ford",
        "The englynion did not come down as one poem but as pieces of several stories, and Sir Ifor Williams, in the introduction to his edition, set out the story that he believed lay behind the first of them.[[cite:f28c-cllh]]",
        "In his telling, Llywarch had lost his sons one by one in the wars with the Saxons, and one son, Gwên, had left the court for the life of a hermit; Sir Ifor said plainly that this part was only his own suggestion. When Gwên heard in his cell that all his brothers were dead, and that no one was left to guard the ford of Rhyd Forlas on the Llawen, near Oswestry, he could not bear it. He put off his habit, took up his arms and came home, where at first his mother did not know him.[[cite:f28c-cllh]]",
        "Then come the englynion of their talk: the mother doubting, the young man proud, and the old father breaking in to praise his own boldness in youth. Urien had given Gwên a horn to call for help, but Gwên would not sound it, and he kept the ford through the night until the enemy came upon him. ‘Ar Ryd Forlas y llas Gwên’, runs the line, and the old man broke out into praise and lament: of all his sons Gwên had been the best, and of four and twenty sons, every one was gone.[[cite:f28c-cllh]]",
        "## Pyll and the Other Sons",
        "After the englynion for Gwên the Red Book of Hergest runs straight on, but Sir Ifor showed that the next verses belong to another story, the death of Pyll, another of Llywarch’s sons, who had fallen before Gwên, on the river Ffraw. Here again the old man mourns, but now Pyll is his chosen son. Then come englynion of the graves, a verse for Talan, two in praise of Dwc and one for Cyny, as if someone had gathered fragments of many stories of the sons of Llywarch into one place.[[cite:f28c-cllh]]",
        "The Black Book of Carmarthen keeps the names of the sons of Llywarch Hen as well, and Sir Ifor printed the later lists of all twenty-four, Heilin among them.[[cite:td2611o-ifor]]",
        "## From the Old North to the Border of Powys",
        "These stories, Sir Ifor held, were shaped about the middle of the ninth century, around 850. In the sixth century the lands of the Britons had reached far beyond the Wales of today, but in the poems of Llywarch Wales has shrunk to its present size: the memory of the North remains, yet Gwên, the last of the sons, is slain on the border of modern Wales. One son was buried at Llangollen and another at Bwlch Rhiw Felen nearby.[[cite:f28c-cllh]]",
        "Sir Ifor went to Llanfor himself to ask after Pabell Llywarch Hen, the circle of large stones, and Castell Llywarch, a mound, both long known there. He could find no one who knew where they had been; above the church rose a little hill with banks on its top, which the people called Moel y Llan.[[cite:f28c-cllh]]",
        "## The Scholar Who Gave Llywarch Back His Voice",
        "That the englynion can be read today is owed above all to Sir Ifor himself. A quarryman’s son from Tre-garth, he made the Hengerdd, the poetry of Aneirin, Taliesin and Llywarch Hen, the centre of his life’s work from the age of twenty-five almost to the end of his life, and to read it he studied the history of Wales and the North and the Old Cymraeg of the sixth to the tenth centuries in the greatest detail.[[cite:pm-ifw-dwb]]",
        "He gave the John Rhŷs Memorial Lecture to the British Academy in 1933, and in 1935 he published Canu Llywarch Hen, the edition that set the old prince of Rheged and his sons before every reader of Cymraeg.[[cite:pm-ifw-dwb]] So the voice of Llywarch, mourning by the Dee for the sons he had lost, still speaks across fourteen centuries, and the forefather of the kings of Gwynedd is remembered as much for these englynion as for his place in their pedigree.",
    ],
    cy=[
        "## Gwên wrth y rhyd",
        "Ni ddaeth yr englynion i lawr fel un gerdd ond fel darnau o sawl stori, ac yn y rhagymadrodd i’w argraffiad gosododd Syr Ifor Williams allan y stori a gredai ef oedd y tu ôl i’r gyntaf ohonynt.[[cite:f28c-cllh]]",
        "Yn ôl ei ddehongliad ef, roedd Llywarch wedi colli ei feibion fesul un yn y rhyfeloedd â’r Saeson, ac roedd un mab, Gwên, wedi gadael y llys i fyw fel meudwy; dywedodd Syr Ifor yn blaen mai awgrym ganddo ef ei hun yn unig oedd y rhan hon. Pan glywodd Gwên yn ei gell fod ei frodyr i gyd wedi marw, ac nad oedd neb ar ôl i wylio Rhyd Forlas ar Lawen, ger Croesoswallt, ni allai ei oddef. Bwriodd ei wisg grefyddol, cymerodd ei arfau a dod adref, lle nad oedd ei fam yn ei adnabod ar y cyntaf.[[cite:f28c-cllh]]",
        "Yna daw englynion eu sgwrs: y fam yn amau, y llanc yn falch, a’r hen dad yn torri i mewn i ganmol ei wrhydri ei hun yn ei ieuenctid. Roedd Urien wedi rhoi corn i Wên i alw am gymorth, ond ni fynnai Gwên ei ganu, a gwyliodd y rhyd drwy’r nos nes i’r gelyn ddod arno. ‘Ar Ryd Forlas y llas Gwên’, medd y llinell, a thorrodd yr hen ŵr allan i fawl a marwnad: o’i feibion oll Gwên oedd y gorau, ac o bedwar mab ar hugain, roedd pob un wedi mynd.[[cite:f28c-cllh]]",
        "## Pyll a’r meibion eraill",
        "Ar ôl englynion Gwên mae Llyfr Coch Hergest yn dal yn ei flaen, ond dangosodd Syr Ifor fod yr englynion nesaf yn perthyn i stori arall, marwolaeth Pyll, mab arall i Lywarch, a laddwyd o flaen Gwên ar Afon Ffraw. Yma eto mae’r hen ŵr yn galaru, ond Pyll yw ei ddewis fab yn awr. Wedyn daw englynion y beddau, englyn i Dalan, dau i foli Dwc ac un i Gyny, fel petai rhywun wedi casglu darnau o lawer stori am feibion Llywarch i un lle.[[cite:f28c-cllh]]",
        "Mae Llyfr Du Caerfyrddin hefyd yn cadw enwau meibion Llywarch Hen, ac argraffodd Syr Ifor y rhestrau diweddarach o’r pedwar ar hugain, a Heilin yn eu plith.[[cite:td2611o-ifor]]",
        "## O’r Hen Ogledd i ffin Powys",
        "Lluniwyd y straeon hyn, yn ôl Syr Ifor, tua chanol y nawfed ganrif, oddeutu 850. Yn y chweched ganrif roedd tiroedd y Brythoniaid yn ymestyn ymhell y tu hwnt i Gymru heddiw, ond yng nghanu Llywarch mae Cymru wedi crebachu i’w maint presennol: erys cof am y Gogledd, ond lleddir Gwên, yr olaf o’r meibion, ar oror Cymru heddiw. Claddwyd un mab yn Llangollen ac un arall ym Mwlch Rhiw Felen gerllaw.[[cite:f28c-cllh]]",
        "Aeth Syr Ifor ei hun i Lanfor i holi am Babell Llywarch Hen, y cylch o feini mawr, a Chastell Llywarch, twmpath, a fu’n hysbys yno ers tro byd. Ni allai gael neb a wyddai ble buont; uwchben yr eglwys codai bryncyn â chloddiau ar ei ben, a’r bobl yn ei alw’n Moel y Llan.[[cite:f28c-cllh]]",
        "## Yr ysgolhaig a roddodd ei lais yn ôl i Lywarch",
        "I Syr Ifor ei hun yn anad neb y mae’r diolch fod modd darllen yr englynion heddiw. Yn fab i chwarelwr o Dre-garth, gwnaeth yr Hengerdd, barddoniaeth Aneirin, Taliesin a Llywarch Hen, yn ganolbwynt gwaith ei oes o bump ar hugain oed bron hyd ddiwedd ei fywyd, ac i’w darllen astudiodd hanes Cymru a’r Gogledd a Hen Gymraeg y chweched hyd y ddegfed ganrif yn y manylder mwyaf.[[cite:pm-ifw-dwb]]",
        "Traddododd Ddarlith Goffa John Rhŷs i’r Academi Brydeinig yn 1933, ac yn 1935 cyhoeddodd Canu Llywarch Hen, yr argraffiad a osododd hen dywysog Rheged a’i feibion o flaen pob darllenydd Cymraeg.[[cite:pm-ifw-dwb]] Felly mae llais Llywarch, yn galaru ger afon Dyfrdwy am y meibion a gollodd, yn dal i lefaru dros bedair canrif ar ddeg, a chofir hynafiad brenhinoedd Gwynedd gymaint am yr englynion hyn ag am ei le yn eu hach.",
    ],
)

ADD["person:geraint-evans"] = dict(
    en=[
        "## Music from the Start",
        "Long before the opera houses of the world knew his name, music filled the boy’s days in Cilfynydd. He joined the choir of the local Welsh Methodist chapel when he was very young, won his first gold medal in a singing competition at the age of four, played the piano and taught himself the violin.[[cite:f28c-st-gev]]",
        "His teachers came from far and wide. After Theo Herrmann in Hamburg he studied with Fernando Carpi in Geneva and with Walter Hyde at the Guildhall in London.[[cite:g56-cambrian-gevans]] He had gone to the Guildhall with the support, if a reluctant one, of his local authority, and it was there in 1948 that he made his very first appearance in opera, as Don Alfonso in Mozart’s Così fan tutte, shortly before his first small part at Covent Garden.[[cite:f28c-dwb-gev]]",
        "## An Honest Artist",
        "He was a perfectionist, and honest about his own gifts. His great parts reached from Figaro and Leporello to Beckmesser, Don Pizarro, Don Pasquale and Dulcamara,[[cite:g56-cambrian-gevans]] but he sang the title role of Verdi’s Rigoletto only once, and decided that it did not suit him.[[cite:f28c-dwb-gev]]",
        "Jeremy Isaacs, general director of the Royal Opera House, called him one of the greatest artists ever to sing at Covent Garden: ‘He was perhaps the first great British singer of the postwar years to achieve success on the international stage.’[[cite:f28c-st-gev]]",
        "## The Last Night at Covent Garden",
        "When he said farewell to Covent Garden on 4 June 1984, the opera was Donizetti’s L’elisir d’amore, a comedy that suited the natural actor to the end.[[cite:f28c-dwb-gev]] It was at the close of that performance that the chorus, the soloists and the whole house sang Hen Wlad fy Nhadau together.",
        "That same year he told the story of his life in A Knight at the Opera, and in it he praised his wife Brenda for her support and for the honest, helpful criticism she gave of his performances.[[cite:f28c-dwb-gev]]",
        "## A Pioneer for Wales",
        "The Dictionary of Welsh Biography gives him a special place among the singers of Wales, above all as a pioneer in the world of opera, and his life is told too by Patrick Hannan in Hymns and Arias: Great Welsh Voices, a book of the great singers of Wales published in 2001.[[cite:f28c-dwb-gev]] From a chapel choir in Cilfynydd to La Scala and San Francisco, the collier’s son had opened the road that the singers of Wales after him would follow, and at the last he came home to Aberaeron and the people among whom he was so much at home.",
    ],
    cy=[
        "## Cerddoriaeth o’r dechrau",
        "Ymhell cyn i dai opera’r byd glywed ei enw, roedd cerddoriaeth yn llenwi dyddiau’r bachgen yng Nghilfynydd. Ymunodd â chôr y capel Methodist Calfinaidd lleol yn ifanc iawn, enillodd ei fedal aur gyntaf mewn cystadleuaeth ganu yn bedair oed, chwaraeai’r piano a dysgodd ei hun i ganu’r ffidil.[[cite:f28c-st-gev]]",
        "Daeth ei athrawon o bell ac agos. Ar ôl Theo Herrmann yn Hamburg astudiodd gyda Fernando Carpi yng Ngenefa a chyda Walter Hyde yn y Guildhall yn Llundain.[[cite:g56-cambrian-gevans]] Aeth i’r Guildhall gyda chefnogaeth ei awdurdod lleol, er mai cefnogaeth anfodlon oedd hi, ac yno yn 1948 y gwnaeth ei ymddangosiad cyntaf un mewn opera, fel Don Alfonso yn Così fan tutte Mozart, ychydig cyn ei ran fach gyntaf yn Covent Garden.[[cite:f28c-dwb-gev]]",
        "## Artist gonest",
        "Roedd yn berffeithydd, ac yn onest am ei ddoniau ei hun. Ymestynnai ei rannau mawr o Figaro a Leporello i Beckmesser, Don Pizarro, Don Pasquale a Dulcamara,[[cite:g56-cambrian-gevans]] ond canodd brif ran Rigoletto Verdi unwaith yn unig, a phenderfynu nad oedd yn gweddu iddo.[[cite:f28c-dwb-gev]]",
        "Galwodd Jeremy Isaacs, cyfarwyddwr cyffredinol y Tŷ Opera Brenhinol, ef yn un o’r artistiaid mwyaf a ganodd erioed yn Covent Garden: ‘He was perhaps the first great British singer of the postwar years to achieve success on the international stage.’[[cite:f28c-st-gev]]",
        "## Y noson olaf yn Covent Garden",
        "Pan ffarweliodd â Covent Garden ar 4 Mehefin 1984, yr opera oedd L’elisir d’amore Donizetti, comedi a weddai i’r actor naturiol hyd y diwedd.[[cite:f28c-dwb-gev]] Ar ddiwedd y perfformiad hwnnw y canodd y corws, yr unawdwyr a’r tŷ cyfan Hen Wlad fy Nhadau gyda’i gilydd.",
        "Yr un flwyddyn adroddodd hanes ei fywyd yn A Knight at the Opera, ac ynddo canmolodd ei wraig Brenda am ei chefnogaeth ac am y feirniadaeth onest a buddiol a roddai ar ei berfformiadau.[[cite:f28c-dwb-gev]]",
        "## Arloeswr dros Gymru",
        "Mae’r Bywgraffiadur Cymreig yn rhoi lle arbennig iddo ymhlith cantorion Cymru, yn enwedig fel arloeswr ym myd opera, ac adroddir ei hanes hefyd gan Patrick Hannan yn Hymns and Arias: Great Welsh Voices, llyfr am gantorion mawr Cymru a gyhoeddwyd yn 2001.[[cite:f28c-dwb-gev]] O gôr capel yng Nghilfynydd i La Scala a San Francisco, roedd mab y glöwr wedi agor y ffordd y byddai cantorion Cymru ar ei ôl yn ei dilyn, ac yn y diwedd daeth adref i Aberaeron ac at y bobl yr oedd mor gartrefol yn eu plith.",
    ],
)

ADD["person:trillo"] = dict(
    en=[
        "## The Church on the Limestone Rock",
        "From the little chapel on the shore, Trillo’s story moves inland to his parish church. Samuel Lewis found St Trillo’s church at Llandrillo-yn-Rhos standing on a rock of limestone, with a Norman font and ancient glass in its east window showing the head of Marchudd, founder of one of the fifteen noble tribes of North Wales, with the arms of Ednyfed Fychan above it. Ednyfed had a licence from the pope to build a chapel here, and part of its arches remained in the north wall.[[cite:t3a-lewis-llandrillo]]",
        "Today it is a double-naved church with a west tower; its south aisle was added in the sixteenth century, and it keeps a thirteenth-century font, a slab of the early fourteenth century in the porch, and a lychgate dated 1677.[[cite:f16c-cpat-llandrillo]]",
        "## Dineirth and Llandrillo",
        "The parish had two names. The church appears as Lantreullo in the Taxation of 1254, and as Llandrillo first in 1538, but a name of its own, Dinerth or Dineirth, written Dynardh in 1270 and Dynerth’ in 1291, was used for the parish until the time of Henry VIII.[[cite:f16c-cpat-llandrillo]] Llandrillo-yn-Rhos means the church of Trillo in Rhos, and it was the mother church of one of the most ancient and extensive parishes in North Wales.[[cite:g24-cpat-llandrillo]]",
        "Archdeacon Thomas reported a tradition, which he doubted himself, that the first church had stood in a part of Dinerth that was later drowned by the sea.[[cite:f16c-cpat-llandrillo]]",
        "## The House of Ednyfed Fychan",
        "The glass in the east window speaks of the great family of the parish. Ednyfed Fychan claimed descent from Marchudd, of a kindred long settled in Rhos and Rhufoniog, and he was seneschal of Gwynedd from about 1215 to 1246; from his son Goronwy came the Tudors of Penmynydd, and so in the end Owain Tudur and Henry VII.[[cite:pm-ednyfed-dwb]]",
        "At the north end of Bryn Euryn, a hill that may have been fortified in the fifth or sixth century as a stronghold of the cantref of Rhos, stands Llys Euryn, the ruin of a fine winged hall-house of the fifteenth century. Ednyfed is said to have had a court here, though no trace of it has been found at this spot.[[cite:g24-cpat-llandrillo]] Lewis writes that the descendants of Sir Tudur ab Ednyfed lived at Llys Euryn until the reign of Charles II, and that they paid much of the cost of the church tower and the south aisle.[[cite:t3a-lewis-llandrillo]]",
        "## From Two Houses to a Town",
        "Lewis counted two weirs on the shore, which took great quantities of fish, mackerel, salmon and herring above all, and one of them had once belonged to the monks of Conwy.[[cite:t3a-lewis-llandrillo]] In his day the village of Llandrillo had only two houses, while Colwyn, in the east of the parish, was growing fast as a place for sea-bathing.[[cite:g24-lewis-llandrillo]] Since then Llandrillo-yn-Rhos has spread until it has joined Colwyn Bay and Rhos-on-Sea.[[cite:g24-cpat-llandrillo]]",
        "The saint’s name has gone further still. The four cable-hauled tramcars of the Great Orme Tramway, built in 1902 and 1903, are named St Tudno, St Silio, St Seiriol and St Trillo.[[cite:g62-tram-seiriol]] Fourteen centuries after he came from Llydaw with Cadfan, the abbot of Dineirth is still at home on the coast of Rhos.",
    ],
    cy=[
        "## Yr eglwys ar y graig galch",
        "O’r capel bach ar y traeth, mae stori Trillo yn symud i’r tir at eglwys ei blwyf. Cafodd Samuel Lewis eglwys Sant Trillo yn Llandrillo-yn-Rhos yn sefyll ar graig galchfaen, gyda bedyddfaen Normanaidd a hen wydr yn ffenestr y dwyrain yn dangos pen Marchudd, sylfaenydd un o bymtheg llwyth bonheddig Gogledd Cymru, ac arfau Ednyfed Fychan uwch ei ben. Cafodd Ednyfed drwydded gan y pab i godi capel yma, ac roedd rhan o’i fwâu’n aros yn y mur gogleddol.[[cite:t3a-lewis-llandrillo]]",
        "Heddiw mae’n eglwys ddeugorff â thŵr yn y gorllewin; ychwanegwyd yr ystlys ddeheuol yn yr unfed ganrif ar bymtheg, ac mae’n cadw bedyddfaen o’r drydedd ganrif ar ddeg, llechfaen o ddechrau’r bedwaredd ganrif ar ddeg yn y porth, a phorth mynwent dyddiedig 1677.[[cite:f16c-cpat-llandrillo]]",
        "## Dineirth a Llandrillo",
        "Roedd dau enw ar y plwyf. Mae’r eglwys yn ymddangos fel Lantreullo yn Nhrethiad 1254, ac fel Llandrillo gyntaf yn 1538, ond defnyddid enw arall, Dinerth neu Ddineirth, a ysgrifennwyd Dynardh yn 1270 a Dynerth’ yn 1291, am y plwyf hyd amser Harri VIII.[[cite:f16c-cpat-llandrillo]] Ystyr Llandrillo-yn-Rhos yw eglwys Trillo yn Rhos, a hi oedd mam-eglwys un o blwyfi hynaf a helaethaf Gogledd Cymru.[[cite:g24-cpat-llandrillo]]",
        "Adroddodd yr Archddiacon Thomas draddodiad, a amheuai ef ei hun, fod yr eglwys gyntaf wedi sefyll mewn rhan o Ddinerth a foddwyd wedyn gan y môr.[[cite:f16c-cpat-llandrillo]]",
        "## Tylwyth Ednyfed Fychan",
        "Mae’r gwydr yn ffenestr y dwyrain yn sôn am deulu mawr y plwyf. Hawliai Ednyfed Fychan ei fod yn disgyn o Farchudd, o dylwyth a fu’n hir yn Rhos a Rhufoniog, a bu’n ddistain Gwynedd o tua 1215 hyd 1246; o’i fab Goronwy y daeth Tuduriaid Penmynydd, ac felly yn y pen draw Owain Tudur a Harri VII.[[cite:pm-ednyfed-dwb]]",
        "Ym mhen gogleddol Bryn Euryn, bryn a gaerwyd efallai yn y bumed neu’r chweched ganrif yn amddiffynfa i gantref Rhos, saif Llys Euryn, adfail neuadd-dŷ hardd ag adenydd o’r bymthegfed ganrif. Dywedir bod gan Ednyfed lys yma, er na chafwyd olion ohono yn y fan hon.[[cite:g24-cpat-llandrillo]] Yn ôl Lewis bu disgynyddion Syr Tudur ab Ednyfed yn byw yn Llys Euryn hyd deyrnasiad Siarl II, a thalasant ran fawr o gost tŵr yr eglwys a’r ystlys ddeheuol.[[cite:t3a-lewis-llandrillo]]",
        "## O ddau dŷ i dref",
        "Cyfrifodd Lewis ddwy gored ar y traeth, a ddaliai lawer iawn o bysgod, macrell, eog a phenwaig yn bennaf, ac roedd un ohonynt wedi perthyn unwaith i fynachod Conwy.[[cite:t3a-lewis-llandrillo]] Yn ei ddydd ef dim ond dau dŷ oedd ym mhentref Llandrillo, tra oedd Colwyn, yn nwyrain y plwyf, yn tyfu’n gyflym fel lle i ymdrochi yn y môr.[[cite:g24-lewis-llandrillo]] Ers hynny mae Llandrillo-yn-Rhos wedi ymledu nes ymuno â Bae Colwyn a Rhos-on-Sea.[[cite:g24-cpat-llandrillo]]",
        "Mae enw’r sant wedi teithio ymhellach eto. Enwau pedwar tram cebl Tramffordd y Gogarth, a adeiladwyd yn 1902 ac 1903, yw St Tudno, St Silio, St Seiriol a St Trillo.[[cite:g62-tram-seiriol]] Bedair canrif ar ddeg wedi iddo ddod o Lydaw gyda Chadfan, mae abad Dineirth yn dal yn gartrefol ar arfordir Rhos.",
    ],
)

ADD["person:tewdrig"] = dict(
    en=[
        "## A Name Fit for a King",
        "The name of the king of the ford is itself a piece of his history. The Book of Llandaf writes it Teudiric and the Harleian genealogies Teudubric, and it is a borrowing of the name found in Old English as Theodric and in German as Dietrich, ‘the ruler of the people’.[[cite:g4a-lbs-tewdrig]] Tradition also credits the royal hermit of Tintern with founding the churches of Bedwas, Llandow and Merthyr Tydfil.[[cite:g4a-lbs-tewdrig]]",
        "## The Wye as the Border",
        "The angel’s promise named Pwll Brochwel as the place to which the enemy would flee, and that is Brockweir, above Tintern.[[cite:g4a-lbs-tewdrig]] The Lives of the British Saints note that the Saxons did not reach the Severn valley and take Gloucester until 577, and suggest that the raids of Tewdrig’s day came by sea, into the Bristol Channel.[[cite:f28c-lbs-tewdrig]]",
        "Sir John Edward Lloyd saw in the story a sign of where the frontier lay. Tewdrig, he wrote, was said to have been mortally wounded in conflict with the English at the ford of Tintern, ‘and it is most probable that this river now formed the boundary between the two races for a considerable distance from its mouth’. Meurig ap Tewdrig held both Glywysing and Gwent, the land between the Usk and the Wye, and Merthyr Tewdrig, Mathern, became a manor of the bishop of Llandaf.[[cite:b3a-lloyd-gwent]]",
        "## The Palace of the Bishops",
        "The gift that Meurig made for his father’s soul shaped Mathern for a thousand years. The bishops of Llandaf built their palace beside the church: its oldest surviving parts date from the late fourteenth or early fifteenth century, when it is said to have been built by John de la Zouch, bishop from 1408 to 1423, and John Marshall, bishop from 1478 to 1496, added to it and left his emblem carved on the oriel over the entrance.[[cite:mth-cadw-palace]] Leland called it ‘a preaty pyle’, and Coxe gives the chapel, hall and kitchen to Miles Salley, bishop from 1504.[[cite:mth-coxe-mathern]]",
        "Salley honoured the old king’s church. In his will he asked for his heart to be laid before the high altar at Mathern, before the image of Saint Theodorick, Tewdrig himself.[[cite:g4a-lbs-tewdrig]] The bishop moved to Moynes Court in 1610, but the palace stayed in the church’s use until 1763; the diocese sold it in 1889, and H. Avray Tipping, who bought it in 1894, restored it.[[cite:mth-cadw-palace]]",
        "## Bishops at the King’s Side",
        "Mathern became a resting place for bishops as well as for a king. Hugh Jones, bishop from 1566 and the first Cymro raised to the see, and William Blethyn, another Cymro, bishop from 1575, lie in the church.[[cite:mth-coxe-mathern]] The church itself was largely rebuilt in the later Middle Ages, probably by Bishop John Marshall, and its tower arch is of 1483.[[cite:mth-cadw-church]]",
        "And from the ford of Tintern the royal line ran on. Meurig ap Tewdrig was followed by his grandson, Morgan ab Athrwys, Morgan Mwynfawr, about 730, and from Morgan the old kingdom of the south-east probably took its name of Morgannwg.[[cite:b3a-lloyd-gwent]] So the king who left his prayers to stand at the ford gave his people both a martyr’s church and a dynasty.",
    ],
    cy=[
        "## Enw teilwng o frenin",
        "Mae enw brenin y rhyd ei hun yn rhan o’i hanes. Mae Llyfr Llandaf yn ei ysgrifennu’n Teudiric a’r achau Harleiaidd yn Teudubric, ac fe’i benthyciwyd o’r enw a geir mewn Hen Saesneg fel Theodric ac mewn Almaeneg fel Dietrich, ‘rheolwr y bobl’.[[cite:g4a-lbs-tewdrig]] Yn ôl traddodiad hefyd, y meudwy brenhinol o Dyndyrn a sefydlodd eglwysi Bedwas, Llandŵ a Merthyr Tudful.[[cite:g4a-lbs-tewdrig]]",
        "## Gwy yn ffin",
        "Enwodd addewid yr angel Bwll Brochwel fel y man y ffoai’r gelyn iddo, sef Brockweir, uwchlaw Tyndyrn.[[cite:g4a-lbs-tewdrig]] Mae’r Lives of the British Saints yn nodi na chyrhaeddodd y Saeson ddyffryn Hafren a chipio Caerloyw tan 577, ac yn awgrymu mai ar y môr, i Fôr Hafren, y daeth cyrchoedd dyddiau Tewdrig.[[cite:f28c-lbs-tewdrig]]",
        "Gwelodd Syr John Edward Lloyd yn y stori arwydd o ble’r oedd y ffin. Dywedid, meddai, i Dewdrig gael ei glwyfo’n farwol wrth ymladd â’r Saeson yn rhyd Tyndyrn, ‘and it is most probable that this river now formed the boundary between the two races for a considerable distance from its mouth’. Daliai Meurig ap Tewdrig Glywysing a Gwent, y tir rhwng Wysg a Gwy, a daeth Merthyr Tewdrig, Matharn, yn faenor i esgob Llandaf.[[cite:b3a-lloyd-gwent]]",
        "## Plas yr esgobion",
        "Lluniodd y rhodd a wnaeth Meurig er enaid ei dad Fatharn am fil o flynyddoedd. Cododd esgobion Llandaf eu plas wrth ymyl yr eglwys: mae ei rannau hynaf sydd wedi goroesi yn dyddio o ddiwedd y bedwaredd ganrif ar ddeg neu ddechrau’r bymthegfed, pan ddywedir i John de la Zouch, esgob o 1408 hyd 1423, ei godi, ac ychwanegodd John Marshall, esgob o 1478 hyd 1496, ato a gadael ei arwydd wedi ei gerfio ar y ffenestr grom uwchben y fynedfa.[[cite:mth-cadw-palace]] Galwodd Leland ef yn ‘a preaty pyle’, ac mae Coxe yn priodoli’r capel, y neuadd a’r gegin i Miles Salley, esgob o 1504.[[cite:mth-coxe-mathern]]",
        "Anrhydeddodd Salley eglwys yr hen frenin. Yn ei ewyllys gofynnodd i’w galon gael ei gosod o flaen yr allor fawr ym Matharn, o flaen delw Sant Theodorick, sef Tewdrig ei hun.[[cite:g4a-lbs-tewdrig]] Symudodd yr esgob i Moynes Court yn 1610, ond arhosodd y plas yn nefnydd yr eglwys hyd 1763; gwerthodd yr esgobaeth ef yn 1889, ac fe’i hadferwyd gan H. Avray Tipping, a’i prynodd yn 1894.[[cite:mth-cadw-palace]]",
        "## Esgobion wrth ochr y brenin",
        "Daeth Matharn yn orffwysfa i esgobion yn ogystal ag i frenin. Gorwedd Hugh Jones, esgob o 1566 a’r Cymro cyntaf i’w godi i’r esgobaeth, a William Blethyn, Cymro arall, esgob o 1575, yn yr eglwys.[[cite:mth-coxe-mathern]] Ailadeiladwyd yr eglwys ei hun i raddau helaeth yn yr Oesoedd Canol diweddar, gan yr Esgob John Marshall yn ôl pob tebyg, ac mae bwa ei thŵr yn dyddio o 1483.[[cite:mth-cadw-church]]",
        "Ac o ryd Tyndyrn aeth y llinach frenhinol yn ei blaen. Dilynwyd Meurig ap Tewdrig gan ei ŵyr, Morgan ab Athrwys, Morgan Mwynfawr, tua 730, ac oddi wrth Forgan, yn ôl pob tebyg, y cafodd hen deyrnas y de-ddwyrain ei henw, Morgannwg.[[cite:b3a-lloyd-gwent]] Felly rhoddodd y brenin a adawodd ei weddïau i sefyll yn y rhyd i’w bobl eglwys merthyr a llinach hefyd.",
    ],
)

ADD["person:ivor-novello"] = dict(
    en=[
        "## His Mother’s Choir",
        "The music that made Ivor Novello began at home, with his mother. Clara Novello Davies was named by her father, the choral conductor Jacob Davies, after the famous singer Clara Novello, and she was already playing as an accompanist at twelve.[[cite:g49-wwh-cnd]] In 1883 she formed a ladies’ choir, and in 1893, the year of Ivor’s birth, it won the prize at the World’s Fair in Chicago, with Schubert’s ‘The Lord is my Shepherd’ and ‘The Spanish Gypsy’ as its test pieces.[[cite:pi-cnd-dwb]]",
        "The Welsh Ladies’ Choir sang to Queen Victoria at Osborne House in 1894 and took the title ‘Royal’, and it went to the Paris Expositions of 1900 and 1937. To the people of Wales she was simply ‘Mam’.[[cite:g49-wwh-cnd]] In 1928 she set out her own method of voice production and breathing in You Can Sing, a book she dedicated to her son.[[cite:pi-cnd-dwb]]",
        "## The Boy Who Stopped Singing",
        "Ivor went first to Mrs Soulez’s school near the family home, and his fine soprano took him on to Oxford. But he never sang in public again after his voice broke at sixteen. He came home to Cardiff as a piano teacher and accompanist at his mother’s concerts, and a year later left for London, where he went on as her accompanist and wrote ballads. His first song, ‘Spring of the Year’, was published when he was only fifteen.[[cite:f28c-dwb-novello]]",
        "## Redroofs",
        "London was his home for life, in the flat at 11 Aldwych, but he had a country house at Downley in Buckinghamshire and later bought Redroofs, near Maidenhead.[[cite:f28c-dwb-novello]] He was a producer and manager as well as actor, author and composer, and Sandy Wilson’s book Ivor, of 1975, gives a remarkable list of his songs, plays, films and musical plays, of his performances on stage and screen, and of his work behind the scenes.[[cite:f28c-dwb-novello]]",
        "## His Papers in Aberystwyth",
        "His story is kept safe in Wales. The National Library of Wales holds Ivor Novello papers and letters, his letters to Sir Edward Marsh and Marsh’s letters to him, the song Willow Pattern Plate, and memorabilia of Ivor and of Madame Clara Novello Davies together.[[cite:f28c-dwb-novello]] Book after book has told his life, from W. Macqueen-Pope’s biography of 1951 to those of James Harding, published at Caernarfon in 1996, Graham Jones, published in Cardiff in 1997, and Paul Webb in 1999.[[cite:f28c-dwb-novello]]",
        "Mother and son stayed close all their lives. She told her own story in The Life I Have Loved in 1940, and died in 1943,[[cite:pi-cnd-dwb]] eight years before her son, the boy from Cowbridge Road who had carried the name Novello to every theatre in the land.",
    ],
    cy=[
        "## Côr ei fam",
        "Dechreuodd y gerddoriaeth a wnaeth Ivor Novello gartref, gyda’i fam. Enwyd Clara Novello Davies gan ei thad, yr arweinydd corau Jacob Davies, ar ôl y gantores enwog Clara Novello, ac roedd hi eisoes yn cyfeilio yn ddeuddeg oed.[[cite:g49-wwh-cnd]] Yn 1883 ffurfiodd gôr merched, ac yn 1893, blwyddyn geni Ivor, enillodd y côr y wobr yn Ffair y Byd yn Chicago, gyda ‘The Lord is my Shepherd’ Schubert a ‘The Spanish Gypsy’ yn ddarnau prawf.[[cite:pi-cnd-dwb]]",
        "Canodd Côr Merched Cymru i’r Frenhines Victoria yn Osborne House yn 1894 a chymryd y teitl ‘Brenhinol’, ac aeth i Arddangosfeydd Paris yn 1900 ac 1937. I bobl Cymru ‘Mam’ oedd hi.[[cite:g49-wwh-cnd]] Yn 1928 gosododd ei dull ei hun o lunio’r llais ac anadlu yn You Can Sing, llyfr a gyflwynodd i’w mab.[[cite:pi-cnd-dwb]]",
        "## Y bachgen a beidiodd â chanu",
        "Aeth Ivor yn gyntaf i ysgol Mrs Soulez ger cartref y teulu, ac aeth ei lais soprano hyfryd ag ef ymlaen i Rydychen. Ond ni chanodd yn gyhoeddus byth wedyn ar ôl i’w lais dorri yn un ar bymtheg. Daeth adref i Gaerdydd yn athro piano ac yn gyfeilydd yng nghyngherddau ei fam, a blwyddyn yn ddiweddarach aeth i Lundain, lle parhaodd yn gyfeilydd iddi a chyfansoddi baledi. Cyhoeddwyd ei gân gyntaf, ‘Spring of the Year’, pan nad oedd ond pymtheg oed.[[cite:f28c-dwb-novello]]",
        "## Redroofs",
        "Llundain oedd ei gartref am ei oes, yn y fflat yn 11 Aldwych, ond roedd ganddo dŷ yn y wlad yn Downley yn Swydd Buckingham, ac yn ddiweddarach prynodd Redroofs, ger Maidenhead.[[cite:f28c-dwb-novello]] Roedd yn gynhyrchydd ac yn rheolwr yn ogystal ag yn actor, awdur a chyfansoddwr, ac mae llyfr Sandy Wilson, Ivor, o 1975, yn rhoi rhestr ryfeddol o’i ganeuon, ei ddramâu, ei ffilmiau a’i ddramâu cerdd, o’i berfformiadau ar lwyfan a sgrin, ac o’i waith y tu ôl i’r llenni.[[cite:f28c-dwb-novello]]",
        "## Ei bapurau yn Aberystwyth",
        "Mae ei stori’n cael ei chadw’n ddiogel yng Nghymru. Mae Llyfrgell Genedlaethol Cymru yn cadw papurau a llythyrau Ivor Novello, ei lythyrau at Syr Edward Marsh a llythyrau Marsh ato ef, y gân Willow Pattern Plate, a phethau cofiadwy Ivor a Madame Clara Novello Davies gyda’i gilydd.[[cite:f28c-dwb-novello]] Mae llyfr ar ôl llyfr wedi adrodd ei fywyd, o fywgraffiad W. Macqueen-Pope yn 1951 i rai James Harding, a gyhoeddwyd yng Nghaernarfon yn 1996, Graham Jones, a gyhoeddwyd yng Nghaerdydd yn 1997, a Paul Webb yn 1999.[[cite:f28c-dwb-novello]]",
        "Arhosodd mam a mab yn agos ar hyd eu hoes. Adroddodd hi ei stori ei hun yn The Life I Have Loved yn 1940, a bu farw yn 1943,[[cite:pi-cnd-dwb]] wyth mlynedd o flaen ei mab, y bachgen o Heol y Bont-faen a gariodd yr enw Novello i bob theatr yn y wlad.",
    ],
)

ADD["event:The University of Wales"] = dict(
    en=[
        "## The College by the Sea",
        "The university of 1893 was built on three colleges, and each had been won by the people of Wales. The first was at Aberystwyth. Led by the London Cymro Hugh Owen, a small group had raised money from the 1850s for a college of university standing,[[cite:g42-aber-ourhistory]] and in 1867 the university committee bought for £10,000 a great unfinished railway hotel on the seafront, the Castle Hotel, built round John Nash’s Castle House for Thomas Savin, whose venture had failed in the Stock Exchange panic of 1865.[[cite:g02-aber-oldcollege]]",
        "The University College of Wales opened there on 16 October 1872, with Thomas Charles Edwards as principal, three teaching staff and twenty-six students, and much of the money came from the gifts of ordinary people across Wales.[[cite:bb-aber]] When fire struck the building on 9 July 1885, the people of Wales rallied round once more, and small donations, a fundraising campaign and the insurance money paid for its restoration.[[cite:g02-aber-oldcollege]]",
        "## The Quarrymen’s College",
        "In the north the people marched for their college. In the early 1880s a procession three thousand strong, farmers, quarrymen and their families from all over Gwynedd, went down Bangor High Street for education and raised £1,200 to turn the old Penrhyn Arms coaching inn into the University College of North Wales.[[cite:g21-bangor140]]",
        "It opened on 18 October 1884 with fifty-eight students and ten staff, under Harry Reichel, its principal until 1927. Women were welcome from the start, and the first student to enrol was Mary Ellen Williams, a grocer’s daughter from Upper Bangor. In 1903 the city council gave a ten-acre site for a new building, and Lewis D. Jones, Llew Tegid, led the fundraising for it across Gwynedd and Môn.[[cite:g21-bangor140]]",
        "## Cardiff and Cathays Park",
        "The third college, the University College of South Wales and Monmouthshire, was founded at Cardiff in 1883.[[cite:aic-cadw-cardiffmain]] Its first principal, John Viriamu Jones, appointed in June that year, raised some £70,000 for it and won from Cardiff Corporation its site in Cathays Park; he worked for a Welsh university and for a system of secondary education, and had a large share in framing the university’s charter.[[cite:g21-dwb-viriamu]]",
        "The college’s great building in Cathays Park was designed by W. D. Caroe after a competition of 1903 and finished only in the 1960s, its library paid for by the Drapers’ Company of London, and inside it stands a statue of Viriamu Jones of 1906 by W. Goscombe John.[[cite:aic-cadw-cardiffmain]]",
        "## A University of the People",
        "So when the charter came in 1893, it joined three colleges that the people of Wales had worked and given for: the gifts of ordinary people at Aberystwyth, the march of the quarrymen and farmers at Bangor, and the fundraising of Viriamu Jones at Cardiff. The degrees awarded by the new University of Wales grew out of decades of public support for those three colleges, the fruit of a nation’s own giving.",
    ],
    cy=[
        "## Y coleg ger y lli",
        "Adeiladwyd prifysgol 1893 ar dri choleg, a phobl Cymru oedd wedi ennill pob un ohonynt. Yn Aberystwyth yr oedd y cyntaf. Dan arweiniad Cymro Llundain, Hugh Owen, roedd criw bach wedi codi arian o’r 1850au ymlaen at goleg o safon prifysgol,[[cite:g42-aber-ourhistory]] ac yn 1867 prynodd pwyllgor y brifysgol am £10,000 westy rheilffordd mawr anorffenedig ar lan y môr, y Castle Hotel, a godwyd o gwmpas Castle House John Nash i Thomas Savin, y methodd ei fenter yng nghyfyngder y Gyfnewidfa Stoc yn 1865.[[cite:g02-aber-oldcollege]]",
        "Agorodd Coleg Prifysgol Cymru yno ar 16 Hydref 1872, gyda Thomas Charles Edwards yn brifathro, tri aelod o staff dysgu a chwech ar hugain o fyfyrwyr, a daeth llawer o’r arian o roddion pobl gyffredin ledled Cymru.[[cite:bb-aber]] Pan drawodd tân yr adeilad ar 9 Gorffennaf 1885, daeth pobl Cymru i’r adwy unwaith eto, a thalodd rhoddion bach, ymgyrch codi arian ac arian yswiriant am ei adfer.[[cite:g02-aber-oldcollege]]",
        "## Coleg y chwarelwyr",
        "Yn y gogledd gorymdeithiodd y bobl dros eu coleg. Ar ddechrau’r 1880au aeth gorymdaith o dair mil, ffermwyr, chwarelwyr a’u teuluoedd o bob rhan o Wynedd, i lawr Stryd Fawr Bangor dros addysg a chodi £1,200 i droi hen dafarn goetsys y Penrhyn Arms yn Goleg Prifysgol Gogledd Cymru.[[cite:g21-bangor140]]",
        "Agorodd ar 18 Hydref 1884 gyda 58 o fyfyrwyr a deg o staff, dan Harry Reichel, ei brifathro hyd 1927. Croesawyd merched o’r dechrau, a’r fyfyrwraig gyntaf i gofrestru oedd Mary Ellen Williams, merch i groser o Fangor Uchaf. Yn 1903 rhoddodd cyngor y ddinas safle deg erw i adeilad newydd, ac arweiniodd Lewis D. Jones, Llew Tegid, yr ymgyrch i godi arian ato ledled Gwynedd a Môn.[[cite:g21-bangor140]]",
        "## Caerdydd a Pharc Cathays",
        "Sefydlwyd y trydydd coleg, Coleg Prifysgol De Cymru a Mynwy, yng Nghaerdydd yn 1883.[[cite:aic-cadw-cardiffmain]] Cododd ei brifathro cyntaf, John Viriamu Jones, a benodwyd ym Mehefin y flwyddyn honno, tua £70,000 ato ac ennill ei safle ym Mharc Cathays gan Gorfforaeth Caerdydd; gweithiodd dros brifysgol i Gymru a thros drefn o addysg uwchradd, a bu ganddo ran fawr yn llunio siarter y brifysgol.[[cite:g21-dwb-viriamu]]",
        "Cynlluniwyd adeilad mawr y coleg ym Mharc Cathays gan W. D. Caroe ar ôl cystadleuaeth yn 1903, ac ni orffennwyd ef tan y 1960au; talwyd am ei lyfrgell gan Gwmni’r Drapers yn Llundain, ac oddi mewn saif cerflun o Viriamu Jones o 1906 gan W. Goscombe John.[[cite:aic-cadw-cardiffmain]]",
        "## Prifysgol y bobl",
        "Felly pan ddaeth y siarter yn 1893, unodd dri choleg yr oedd pobl Cymru wedi gweithio a rhoi drostynt: rhoddion pobl gyffredin yn Aberystwyth, gorymdaith y chwarelwyr a’r ffermwyr ym Mangor, ac ymgyrch Viriamu Jones yng Nghaerdydd. Tyfodd y graddau a ddyfarnai Prifysgol newydd Cymru o ddegawdau o gefnogaeth gyhoeddus i’r tri choleg hynny, yn ffrwyth rhoddion cenedl gyfan.",
    ],
)

ADD["battle:twthill"] = dict(
    en=[
        "## Jasper to Ireland",
        "The stand at Twt Hill ended the fighting in the open field in North Wales, but not the war itself. Jasper, slipping away once more, escaped to Ireland, and through the winter he kept the cause of his house alive there.[[cite:f28c-evans-1461]]",
        "The Yorkists did not press on to Harlech. Evans thought that, with Parliament due to open on 4 November, they were keener to be there than to cross the bleak and pathless country of Eryri as winter came on.[[cite:f28c-evans-1461]]",
        "## Denbigh and Caernarfon",
        "Denbigh, which had held out so long for Jasper, seems to have yielded without further pressure. It had suffered much in these years: early in 1462 Edward IV advanced money so that the burgesses could rebuild houses that had been burnt in the fighting.[[cite:f28c-evans-1461]]",
        "Caernarfon itself was lightly held in those days. In 1455 there were twenty soldiers there, men-at-arms and longbowmen among them, and in May 1460 eighteen, five of them soldiers of the town, with their own captain, distinct from the castle garrison.[[cite:f28c-evans-1461]]",
        "## The Constable of Harlech",
        "Harlech alone held on, and it held for seven years more. Its captain, Dafydd ab Ieuan ab Einion, called himself Constable of Harlech for King Henry VI, saying by word of mouth and in writing that the castle had been given into his keeping by his sovereign lord, by Queen Margaret and by Prince Edward, and that he had sworn to keep it for them and would yield it to no one but the man they named.[[cite:f28c-evans-1461]]",
        "Edward’s first Parliament summoned him to give up the castle before the Feast of the Purification, with a pardon if he came in peace to Caernarfon, or else be attainted of treason. The garrison would not yield, and for years Harlech stayed a safe refuge for the Lancastrians and a link with Ireland and Scotland. The Welsh poets of the day, Evans says, were all agreed on how much the castle did for the cause.[[cite:f28c-evans-1461]]",
        "## A Landing Planned at Beaumaris",
        "With Harlech still standing, new plans soon followed. Jasper and the duke of Exeter were to land at Beaumaris, by arrangement with Robert Gold, a captain of the duke of Burgundy, while attacks were made at the same time from the north and the south-east of England. Edward acted quickly, and the plan was broken before it could ripen.[[cite:f28c-evans-1461]]",
        "But Jasper was not beaten. The man who stood his ground at Twt Hill and slipped away to Ireland would come back again and again, until the day at Bosworth when his nephew won the crown.",
    ],
    cy=[
        "## Siasbar i Iwerddon",
        "Daeth y safiad ar Dwt Hill â’r ymladd yn y maes agored yng Ngogledd Cymru i ben, ond nid y rhyfel ei hun. Llithrodd Siasbar ymaith unwaith eto a dianc i Iwerddon, a thrwy’r gaeaf cadwodd achos ei dŷ yn fyw yno.[[cite:f28c-evans-1461]]",
        "Ni wthiodd yr Iorciaid ymlaen i Harlech. Credai Evans eu bod, a’r Senedd i agor ar 4 Tachwedd, yn fwy awyddus i fod yno nag i groesi tir llwm a diffordd Eryri a’r gaeaf yn nesáu.[[cite:f28c-evans-1461]]",
        "## Dinbych a Chaernarfon",
        "Mae’n debyg i Ddinbych, a ddaliodd gyhyd dros Siasbar, ildio heb ragor o bwysau. Roedd wedi dioddef llawer yn y blynyddoedd hyn: yn gynnar yn 1462 rhoddodd Edward IV arian ymlaen i’r bwrdeisiaid ailgodi tai a losgwyd yn yr ymladd.[[cite:f28c-evans-1461]]",
        "Ychydig o filwyr oedd yng Nghaernarfon ei hun yn y dyddiau hynny. Yn 1455 roedd ugain o filwyr yno, gwŷr arfog a saethwyr bwa hir yn eu plith, ac ym Mai 1460 deunaw, pump ohonynt yn filwyr y dref, gyda’u capten eu hunain, ar wahân i garsiwn y castell.[[cite:f28c-evans-1461]]",
        "## Cwnstabl Harlech",
        "Harlech yn unig a ddaliodd ati, a daliodd am saith mlynedd arall. Galwai ei chapten, Dafydd ab Ieuan ab Einion, ei hun yn Gwnstabl Harlech dros y Brenin Harri VI, gan ddweud ar lafar ac yn ysgrifenedig fod y castell wedi ei roi yn ei ofal gan ei arglwydd sofran, gan y Frenhines Marged a chan y Tywysog Edward, a’i fod wedi tyngu i’w gadw drostynt ac na fyddai’n ei ildio i neb ond y gŵr a enwent hwy.[[cite:f28c-evans-1461]]",
        "Gwysiodd Senedd gyntaf Edward ef i ildio’r castell cyn Gŵyl Fair y Canhwyllau, gyda phardwn os deuai mewn heddwch i Gaernarfon, neu fe’i dyfernid yn fradwr. Ni fynnai’r garsiwn ildio, ac am flynyddoedd bu Harlech yn noddfa ddiogel i’r Lancastriaid ac yn ddolen ag Iwerddon a’r Alban. Roedd beirdd Cymru’r dydd, medd Evans, i gyd yn gytûn ar faint a wnâi’r castell dros yr achos.[[cite:f28c-evans-1461]]",
        "## Cynllun i lanio ym Miwmares",
        "A Harlech yn dal i sefyll, daeth cynlluniau newydd yn fuan. Roedd Siasbar a dug Exeter i lanio ym Miwmares, trwy drefniant â Robert Gold, un o gapteiniaid dug Bwrgwyn, tra ymosodid ar yr un pryd o ogledd a de-ddwyrain Lloegr. Gweithredodd Edward yn gyflym, a drylliwyd y cynllun cyn iddo aeddfedu.[[cite:f28c-evans-1461]]",
        "Ond nid oedd Siasbar wedi ei drechu. Byddai’r gŵr a safodd ei dir ar Dwt Hill ac a lithrodd ymaith i Iwerddon yn dod yn ôl dro ar ôl tro, hyd y dydd yn Bosworth pan enillodd ei nai y goron.",
    ],
)

ADD["event:Caesar writes of the Druids of Britain"] = dict(
    en=[
        "## The Gathering in the Land of the Carnutes",
        "Caesar has more to say about how the Druids were ordered. One Druid was chief over all, and when he died the next in standing followed him, or, if several were equal, the Druids chose by vote. At a certain time of the year they met in a consecrated place within the borders of the Carnutes, whose land was reckoned the centre of all Gaul, and all who had disputes came there from every side and obeyed their judgments.[[cite:f28c-caesar-edw]]",
        "It is in the very next sentence that Caesar sets down the words that matter most to this island. In H. J. Edwards’s translation: ‘It is believed that their rule of life was discovered in Britain and transferred thence to Gaul; and to-day those who would study the subject more accurately journey, as a rule, to Britain to learn it.’[[cite:f28c-caesar-edw]]",
        "## Free from War and Tribute",
        "The Druids did not go to war and did not pay tribute with the rest; they were excused military service and freed from every other burden. Caesar says it was these great rewards that led many young men to come to them of their own accord, while many more were sent by their parents and kinsfolk.[[cite:lr2-caesar-614]]",
        "Caesar also gave his own reasons why they kept their teaching out of writing: they did not want it to become common property, and they did not want their pupils to lean on writing and let their memories grow slack, for, as he says, the help of writing does usually relax the diligence of the student.[[cite:f28c-caesar-edw]]",
        "## Môn and the Druids",
        "In the Annals of Tacitus the Druids of Britain appear again, and this time in Wales. Tacitus tells how the governor Suetonius Paulinus attacked Môn, which had a large people of its own and was a haven for refugees. His foot soldiers crossed in flat-bottomed boats and his horsemen forded or swam beside their horses, and on the shore stood the warriors, the women in black with torches, and a circle of Druids lifting their hands to heaven, so that the soldiers stood as though their limbs were paralysed.[[cite:dr-tacitus]] Then news of the great rising in the east of Britain called Paulinus away.[[cite:dr-tacitus]]",
        "## The Oak and the Mistletoe",
        "Pliny the Elder adds a picture of his own. The Druids, he says, held nothing more sacred than the mistletoe and the tree that bears it; they chose the oak to make whole groves, and performed none of their rites without its branches. A priest in a white robe climbed the tree and cut the mistletoe with a golden sickle, and they called it by a name that in their language meant ‘the all-healing’.[[cite:dr-pliny]]",
        "From Caesar’s schools in Britain to Pliny’s white-robed priest and the Druids on the shore of Môn, the old writers of Rome agree on one thing: that the learning of the Druids had its deepest roots in this island, the land of the Britons.",
    ],
    cy=[
        "## Y cynulliad yn nhir y Carnutes",
        "Mae gan Gesar fwy i’w ddweud am drefn y derwyddon. Roedd un derwydd yn ben ar y cyfan, a phan fyddai farw dilynid ef gan yr uchaf ei safle nesaf, neu, os oedd sawl un yn gyfartal, dewisai’r derwyddon trwy bleidlais. Ar adeg arbennig o’r flwyddyn cyfarfyddent mewn man cysegredig o fewn ffiniau’r Carnutes, y cyfrifid eu tir yn ganol Gâl gyfan, a deuai pawb a chanddynt anghydfod yno o bob cyfeiriad ac ufuddhau i’w barnau.[[cite:f28c-caesar-edw]]",
        "Yn y frawddeg nesaf un y mae Cesar yn cofnodi’r geiriau sydd bwysicaf i’r ynys hon. Yng nghyfieithiad H. J. Edwards: ‘It is believed that their rule of life was discovered in Britain and transferred thence to Gaul; and to-day those who would study the subject more accurately journey, as a rule, to Britain to learn it.’[[cite:f28c-caesar-edw]]",
        "## Yn rhydd o ryfel a threth",
        "Nid âi’r derwyddon i ryfel ac ni thalent dreth gyda’r lleill; roeddent wedi eu rhyddhau o wasanaeth milwrol ac o bob baich arall. Dywed Cesar mai’r gwobrau mawr hyn a ddenai lawer o wŷr ifanc atynt o’u gwirfodd, tra anfonid llawer mwy gan eu rhieni a’u perthnasau.[[cite:lr2-caesar-614]]",
        "Rhoddodd Cesar hefyd ei resymau ei hun pam y cadwent eu dysg rhag ei hysgrifennu: nid oeddent am iddi fynd yn eiddo i bawb, ac nid oeddent am i’w disgyblion bwyso ar ysgrifen a gadael i’w cof lacio, oherwydd, fel y dywed, mae cymorth ysgrifen fel rheol yn llacio diwydrwydd y myfyriwr.[[cite:f28c-caesar-edw]]",
        "## Môn a’r derwyddon",
        "Yn Annales Tacitus mae derwyddon Prydain yn ymddangos eto, a’r tro hwn yng Nghymru. Mae Tacitus yn adrodd sut yr ymosododd y llywodraethwr Suetonius Paulinus ar Fôn, a oedd â phoblogaeth fawr ei hun ac yn noddfa i ffoaduriaid. Croesodd ei wŷr traed mewn cychod gwaelod gwastad a rhydiodd neu nofiodd ei farchogion wrth ochr eu ceffylau, ac ar y lan safai’r rhyfelwyr, y gwragedd mewn du â ffaglau, a chylch o dderwyddon yn codi eu dwylo tua’r nef, nes i’r milwyr sefyll fel petai eu haelodau wedi eu parlysu.[[cite:dr-tacitus]] Yna galwodd y newydd am y gwrthryfel mawr yn nwyrain Prydain Paulinus ymaith.[[cite:dr-tacitus]]",
        "## Y dderwen a’r uchelwydd",
        "Mae Plinius yr Hynaf yn ychwanegu darlun ei hun. Nid oedd dim, meddai, yn fwy cysegredig gan y derwyddon na’r uchelwydd a’r pren sy’n ei gario; dewisent y dderwen i ffurfio llwyni cyfan, ac ni chyflawnent yr un o’u defodau heb ei changhennau. Dringai offeiriad mewn gwisg wen i’r pren a thorri’r uchelwydd â chryman aur, a galwent ef wrth enw a olygai yn eu hiaith ‘yr holl-iachaol’.[[cite:dr-pliny]]",
        "O ysgolion Cesar ym Mhrydain i offeiriad gwyn ei wisg Plinius a’r derwyddon ar lan Môn, mae hen awduron Rhufain yn cytuno ar un peth: fod gwreiddiau dyfnaf dysg y derwyddon yn yr ynys hon, gwlad y Brythoniaid.",
    ],
)

ADD["event:A Welsh grammar in Milan"] = dict(
    en=[
        "## The Language Speaks",
        "Gruffydd Robert’s grammar opens not with rules but with a voice. Its introduction, ‘Iaith Gambr yn annerch yr hygar ddarlleydd’, is spoken by the language itself, the tongue of Camber, greeting the kind reader, and in it Cymraeg begs every true-born Cymro to give it the love it deserves.[[cite:p3-hunter-gambr]] Written in Milan, far from home, the Dosparth Byrr is counted one of the finest works of Welsh humanist learning of the sixteenth century.[[cite:p3-hunter-gambr]]",
        "## Making Cymraeg a Language of Learning",
        "He wanted Cymraeg to be a ‘language of scholarship’, as fit as any for the learning of the Renaissance.[[cite:pt-grobert-dwb]] In showing how its vocabulary could be enriched he dealt with the Latin element in Welsh, and his chapters on cynghanedd and the metres show great gifts as a literary critic. The grammar matters too in the history of Welsh prose.[[cite:f24b-dwb-grobert]]",
        "Saunders Lewis held him to be the first Welsh master, and the greatest, of the Ciceronian style.[[cite:pt-grobert-dwb]] Letters written by his friend Owen Lewis, now in the Biblioteca Ambrosiana in Milan, tell of his duties there, and he may have published a small book of poems as early as about 1560 to 1563.[[cite:f24b-dwb-grobert]]",
        "## A Catechism from the Same City",
        "Milan gave Wales a second book the very next year. In 1568 Morys Clynnog published his catechism, Athrawiaeth Gristnogawl, printed at Milan, and it was Gruffydd who prepared it for the press and wrote its introduction.[[cite:f24b-dwb-clynnog,pt-grobert-dwb]]",
        "Uncle and nephew had travelled into exile together. Morys, raised to the see of Bangor in 1558 just before Queen Mary died, reached Rome in 1561 with Bishop Goldwell and Gruffydd. He became warden of the English Hospital in 1577, and in 1578, when Owen Lewis founded the English College in Rome, Morys was elected its rector, to teach English and Welsh students.[[cite:f24b-dwb-clynnog]]",
        "## Teacher and Pupil",
        "So the ‘Gr’ and ‘Mo’ of the grammar’s dialogue were two real Cymry of Caernarfonshire, far from home, who kept their own language at the heart of their work among the scholars of Italy. The little book printed by Vincenzo Girardoni in 1567 was the first attempt to analyse Cymraeg, and it remains one of the most important Welsh works of the Renaissance.[[cite:pt-grobert-dwb]]",
        "Poetry ran in his family. His mother, Catrin ferch Gruffudd, a woman of gentry stock, may have been the poet Catrin ferch Gruffudd ap Hywel; he was one of seven children, and in Milan he was believed to be of noble descent.[[cite:pt-grobert-dwb]] The son of that Caernarfonshire home gave his own language its first grammar of the new learning.",
    ],
    cy=[
        "## Yr iaith yn llefaru",
        "Nid â rheolau y mae gramadeg Gruffydd Robert yn agor ond â llais. Llefarir ei ragymadrodd, ‘Iaith Gambr yn annerch yr hygar ddarlleydd’, gan yr iaith ei hun, iaith Camber, yn cyfarch y darllenydd hynaws, ac ynddo mae’r Gymraeg yn erfyn ar bob Cymro naturiol i roi iddi’r cariad y mae’n ei haeddu.[[cite:p3-hunter-gambr]] Wedi ei ysgrifennu ym Milan, ymhell o gartref, cyfrifir y Dosparth Byrr yn un o weithiau gorau dysg ddyneiddiol Gymraeg yr unfed ganrif ar bymtheg.[[cite:p3-hunter-gambr]]",
        "## Gwneud y Gymraeg yn iaith dysg",
        "Mynnai i’r Gymraeg fod yn ‘iaith ysgolheictod’, cystal ag unrhyw iaith ar gyfer dysg y Dadeni.[[cite:pt-grobert-dwb]] Wrth ddangos sut y gellid cyfoethogi ei geirfa ymdriniodd â’r elfen Ladin yn y Gymraeg, ac mae ei benodau ar y gynghanedd a’r mesurau yn dangos doniau mawr fel beirniad llenyddol. Mae’r gramadeg yn bwysig hefyd yn hanes rhyddiaith Gymraeg.[[cite:f24b-dwb-grobert]]",
        "Barnai Saunders Lewis mai ef oedd meistr Cymraeg cyntaf, a mwyaf, yr arddull Giceronaidd.[[cite:pt-grobert-dwb]] Mae llythyrau a ysgrifennodd ei gyfaill Owen Lewis, sydd bellach yn y Biblioteca Ambrosiana ym Milan, yn sôn am ei ddyletswyddau yno, ac efallai iddo gyhoeddi llyfr bach o gerddi mor gynnar â thua 1560 hyd 1563.[[cite:f24b-dwb-grobert]]",
        "## Catecism o’r un ddinas",
        "Rhoddodd Milan ail lyfr i Gymru y flwyddyn nesaf un. Yn 1568 cyhoeddodd Morys Clynnog ei gatecism, Athrawiaeth Gristnogawl, a argraffwyd ym Milan, a Gruffydd a’i paratôdd i’r wasg ac a ysgrifennodd ei ragymadrodd.[[cite:f24b-dwb-clynnog,pt-grobert-dwb]]",
        "Roedd ewythr a nai wedi teithio i alltudiaeth gyda’i gilydd. Codwyd Morys i esgobaeth Bangor yn 1558 ychydig cyn marw’r Frenhines Mari, a chyrhaeddodd Rufain yn 1561 gyda’r Esgob Goldwell a Gruffydd. Daeth yn warden yr Ysbyty Seisnig yn 1577, ac yn 1578, pan sefydlodd Owen Lewis y Coleg Seisnig yn Rhufain, etholwyd Morys yn rheithor arno, i ddysgu myfyrwyr o Loegr a Chymru.[[cite:f24b-dwb-clynnog]]",
        "## Athro a disgybl",
        "Felly dau Gymro go iawn o Sir Gaernarfon oedd ‘Gr’ a ‘Mo’ ymddiddan y gramadeg, ymhell o gartref, a gadwodd eu hiaith eu hunain wrth galon eu gwaith ymhlith ysgolheigion yr Eidal. Y llyfr bach a argraffodd Vincenzo Girardoni yn 1567 oedd yr ymgais gyntaf i ddadansoddi’r Gymraeg, ac mae’n dal yn un o weithiau Cymraeg pwysicaf y Dadeni.[[cite:pt-grobert-dwb]]",
        "Roedd barddoniaeth yn y teulu. Efallai mai’r brydyddes Catrin ferch Gruffudd ap Hywel oedd ei fam, Catrin ferch Gruffudd, gwraig o dras bonheddig; roedd yn un o saith o blant, ac ym Milan credid ei fod o dras uchelwrol.[[cite:pt-grobert-dwb]] Rhoddodd mab y cartref hwnnw yn Sir Gaernarfon ramadeg cyntaf y ddysg newydd i’w iaith ei hun.",
    ],
)

ADD["place:cofiwch-dryweryn"] = dict(
    en=[
        "## The Valley and the Vote",
        "The two words on the wall at Llanrhystud answer a story kept in the records of the time. In the 1950s Liverpool City Council was looking for more water for its people and its industries. On 21 November 1956 all but five members of the community of Cwm Tryweryn marched through the streets of Liverpool carrying banners against the plan, and on 1 December a Tryweryn Defence Committee was set up in Liverpool itself.[[cite:mx-celyn-nlw2]]",
        "On 18 December 1956 the city council voted 160 to 90 for the scheme. In 1957 Liverpool brought a special Act before Parliament, so that it needed no permission from any authority in Wales; the bill passed on 31 July 1957 by a majority of ninety-six and received the royal assent the next day. Llyn Celyn was formally opened on 21 October 1965.[[cite:mx-celyn-nlw2]]",
        "## The Man Who Painted It",
        "The hand that painted the wall belonged to a man who gave his life to the writing of Wales. Meic Stephens was born at 50 Meadow Street, Treforest, on 23 July 1938, went to Pontypridd Boys’ Grammar School and studied French at Aberystwyth, where he became a nationalist. He learned Cymraeg, taught by Islwyn Ffowc Elis, and in 1963 he took part in the first protest of Cymdeithas yr Iaith, at Pont Trefechan in Aberystwyth.[[cite:f28c-dwb-meic]]",
        "He launched the magazine Poetry Wales in 1965, was literature director of the Welsh Arts Council from 1967 to 1990, edited The Oxford Companion to the Literature of Wales in 1986, and was Professor of Welsh Writing in English at the University of Glamorgan from 2000 to 2005. In 1966 he was photographed carrying Gwynfor Evans shoulder-high at his famous by-election victory in Carmarthen.[[cite:f28c-dwb-meic]]",
        "## Liverpool Says Sorry",
        "In time Liverpool itself spoke. Its city council voted unanimously for an apology, and the First Minister, Rhodri Morgan, welcomed it, while Elfyn Llwyd said it should be accepted in the spirit in which it was offered.[[cite:bbc-tryweryn-2005]] The council’s leader, Mike Storey, said: ‘What happened to the people in the valleys was wrong and I think now is the right time to say sorry.’[[cite:bbc-tryweryn-roderick]]",
        "## The Road from Tryweryn",
        "The BBC’s Vaughan Roderick went further: ‘It would not be an exaggeration to say that the road to the National Assembly for Wales began in Tryweryn.’[[cite:bbc-tryweryn-roderick]] That is why the ruined cottage still matters. Every car that passes Troed-y-rhiw on the A487 passes the place where a young man from Treforest set down, in two words, the lesson of a drowned valley, and where a whole nation has come back again and again to keep those words bright.",
    ],
    cy=[
        "## Y cwm a’r bleidlais",
        "Mae’r ddau air ar y wal yn Llanrhystud yn ateb stori a gadwyd yng nghofnodion y cyfnod. Yn y 1950au roedd Cyngor Dinas Lerpwl yn chwilio am ragor o ddŵr i’w phobl a’i diwydiannau. Ar 21 Tachwedd 1956 gorymdeithiodd pawb ond pump o gymuned Cwm Tryweryn trwy strydoedd Lerpwl yn cario baneri yn erbyn y cynllun, ac ar 1 Rhagfyr sefydlwyd Pwyllgor Amddiffyn Tryweryn yn Lerpwl ei hun.[[cite:mx-celyn-nlw2]]",
        "Ar 18 Rhagfyr 1956 pleidleisiodd cyngor y ddinas 160 i 90 o blaid y cynllun. Yn 1957 daeth Lerpwl â Deddf arbennig gerbron y Senedd, fel na fyddai angen caniatâd unrhyw awdurdod yng Nghymru; pasiodd y mesur ar 31 Gorffennaf 1957 â mwyafrif o naw deg chwech, a chafodd gydsyniad brenhinol drannoeth. Agorwyd Llyn Celyn yn ffurfiol ar 21 Hydref 1965.[[cite:mx-celyn-nlw2]]",
        "## Y gŵr a’i peintiodd",
        "Llaw gŵr a roddodd ei oes i lên Cymru a beintiodd y wal. Ganed Meic Stephens yn 50 Meadow Street, Trefforest, ar 23 Gorffennaf 1938, aeth i Ysgol Ramadeg y Bechgyn Pontypridd ac astudiodd Ffrangeg yn Aberystwyth, lle daeth yn genedlaetholwr. Dysgodd Gymraeg, gydag Islwyn Ffowc Elis yn athro iddo, ac yn 1963 bu ym mhrotest gyntaf Cymdeithas yr Iaith, ar Bont Trefechan yn Aberystwyth.[[cite:f28c-dwb-meic]]",
        "Sefydlodd y cylchgrawn Poetry Wales yn 1965, bu’n gyfarwyddwr llenyddiaeth Cyngor Celfyddydau Cymru o 1967 hyd 1990, golygodd The Oxford Companion to the Literature of Wales yn 1986, ac roedd yn Athro Ysgrifennu Cymreig yn Saesneg ym Mhrifysgol Morgannwg o 2000 hyd 2005. Yn 1966 tynnwyd ei lun yn cario Gwynfor Evans ar ei ysgwyddau ar noson ei fuddugoliaeth enwog yn isetholiad Caerfyrddin.[[cite:f28c-dwb-meic]]",
        "## Lerpwl yn ymddiheuro",
        "Ymhen amser siaradodd Lerpwl ei hun. Pleidleisiodd cyngor y ddinas yn unfrydol dros ymddiheuriad, a chroesawodd y Prif Weinidog, Rhodri Morgan, ef, tra dywedodd Elfyn Llwyd y dylid ei dderbyn yn yr ysbryd y’i cynigiwyd.[[cite:bbc-tryweryn-2005]] Dywedodd arweinydd y cyngor, Mike Storey: ‘What happened to the people in the valleys was wrong and I think now is the right time to say sorry.’[[cite:bbc-tryweryn-roderick]]",
        "## Y ffordd o Dryweryn",
        "Aeth Vaughan Roderick o’r BBC ymhellach: ‘It would not be an exaggeration to say that the road to the National Assembly for Wales began in Tryweryn.’[[cite:bbc-tryweryn-roderick]] Dyna pam mae’r bwthyn adfeiliedig yn dal yn bwysig. Mae pob car sy’n pasio Troed-y-rhiw ar yr A487 yn pasio’r fan lle gosododd gŵr ifanc o Drefforest, mewn dau air, wers cwm a foddwyd, a lle mae cenedl gyfan wedi dod yn ôl dro ar ôl tro i gadw’r geiriau hynny’n loyw.",
    ],
)

ADD["person:cyndeyrn"] = dict(
    en=[
        "## The Lives of the Saint",
        "Almost all that is told of Cyndeyrn comes from the Lives written of him from the twelfth century on. The oldest is a fragment by an unnamed monk, addressed to Hubert, bishop of Glasgow from 1147 to 1164, which breaks off when the young saint becomes a disciple of Saint Serf. The only complete Life was written by Joscelyn of Furness, probably about 1180, for Joscelyn, bishop of Glasgow, and he says he based it on an older Glasgow Life and on a book written in Irish. Another Life, by John of Tynemouth, follows Joscelyn, and a fragment compiled early in the fourteenth century is kept in the Red Book of St Asaph.[[cite:f28c-lbs-cyndeyrn]]",
        "Bishop Forbes set him in the great age of the saints, the contemporary of Columba and of Serf, closely bound to the saints of Wales in the century of David, Illtud, Samson and Teilo. It was the time, too, of Arthur, ‘a Christian prince who combated in twelve battles Octa, the son, and Ebessa, the nephew of Hengest’, in their attempt to seize the land between Forth and Clyde.[[cite:f28c-lbs-cyndeyrn]]",
        "## The Boar by the Elwy",
        "The Lives tell how he came to Llanelwy. Cadwallon Lawhir, the father of Maelgwn Gwynedd, invited him into his lands and bade him choose any place he wished, and when Cyndeyrn saw a wild boar tearing up the turf near the river Elwy, he settled there.[[cite:aib-lbs-cyndeyrn]]",
        "Joscelyn fills the monastery with its 965 monks in three bands: three hundred to till the fields and tend the cattle, three hundred for the work of the house, and three hundred and sixty-five to keep the holy offices by day and by night.[[cite:aib-lbs-cyndeyrn]]",
        "## The North Door of Llanelwy",
        "When Rhydderch Hael called him home, Cyndeyrn would gladly have stayed at Llanelwy, but he felt that duty called him north. He made Asaph abbot and bishop after him and left the church by its north door, and that door was ever afterwards kept shut, save on the feast of Saint Asaph.[[cite:aib-lbs-cyndeyrn]]",
        "His mother is remembered in Glasgow as well as he. Her name, Denw, daughter of Lleuddun Luyddog of Dinas Eiddyn, lives on as Tenew in St Enoch’s church and station.[[cite:aib-lbs-cyndeyrn]]",
        "## A Sunday in January",
        "He died on a Sunday. Some give the year as 603 and the Welsh Annals give 612; his day is 13 January, and Sunday fell on that day in 603 and in 614, so that one of those two years is most likely, and the Lives of the British Saints prefer 603. He was buried where the cathedral of Glasgow now stands, and in art he is shown with a fish and a ring.[[cite:f28c-lbs-cyndeyrn]]",
        "So the grandson of Urien Rheged, who settled where a boar turned the turf by the Elwy, is honoured to this day in two lands: in the cathedral of Llanelwy, which his pupil Asaph kept after him, and in the great city on the Clyde that grew around his cell.",
    ],
    cy=[
        "## Bucheddau’r sant",
        "Daw bron y cyfan a adroddir am Gyndeyrn o’r Bucheddau a ysgrifennwyd amdano o’r ddeuddegfed ganrif ymlaen. Yr hynaf yw darn gan fynach dienw, wedi ei gyfeirio at Hubert, esgob Glasgow o 1147 hyd 1164, sy’n torri i ffwrdd pan ddaw’r sant ifanc yn ddisgybl i Sant Serf. Ysgrifennwyd yr unig Fuchedd gyflawn gan Joscelyn o Furness, tua 1180 yn ôl pob tebyg, i Joscelyn, esgob Glasgow, a dywed iddo ei seilio ar Fuchedd hŷn o Glasgow ac ar lyfr a ysgrifennwyd yn Wyddeleg. Mae Buchedd arall, gan John o Tynemouth, yn dilyn Joscelyn, a cheir darn a luniwyd yn gynnar yn y bedwaredd ganrif ar ddeg yn Llyfr Coch Llanelwy.[[cite:f28c-lbs-cyndeyrn]]",
        "Gosododd yr Esgob Forbes ef yn oes fawr y saint, yn gyfoeswr i Golwmba ac i Serf, ac yn agos at seintiau Cymru yng nghanrif Dewi, Illtud, Samson a Theilo. Hon hefyd oedd oes Arthur, ‘a Christian prince who combated in twelve battles Octa, the son, and Ebessa, the nephew of Hengest’, yn eu hymgais i gipio’r tir rhwng Forth a Chlud.[[cite:f28c-lbs-cyndeyrn]]",
        "## Y baedd ger afon Elwy",
        "Mae’r Bucheddau’n adrodd sut y daeth i Lanelwy. Gwahoddodd Cadwallon Lawhir, tad Maelgwn Gwynedd, ef i’w diroedd a’i gymell i ddewis unrhyw fan a fynnai, a phan welodd Cyndeyrn faedd gwyllt yn rhwygo’r dywarchen ger afon Elwy, ymsefydlodd yno.[[cite:aib-lbs-cyndeyrn]]",
        "Mae Joscelyn yn llenwi’r fynachlog â’i 965 o fynachod mewn tair mintai: tri chant i drin y caeau a gofalu am y gwartheg, tri chant at waith y tŷ, a thri chant chwe deg a phump i gadw’r gwasanaethau sanctaidd ddydd a nos.[[cite:aib-lbs-cyndeyrn]]",
        "## Drws y gogledd yn Llanelwy",
        "Pan alwodd Rhydderch Hael ef adref, byddai Cyndeyrn wedi aros yn llawen yn Llanelwy, ond teimlai fod dyletswydd yn ei alw i’r gogledd. Gwnaeth Asaff yn abad ac yn esgob ar ei ôl a gadael yr eglwys trwy ei drws gogleddol, a chadwyd y drws hwnnw ar gau byth wedyn, ac eithrio ar ŵyl Sant Asaff.[[cite:aib-lbs-cyndeyrn]]",
        "Cofir ei fam yn Glasgow yn ogystal ag ef. Mae ei henw, Denw, merch Lleuddun Luyddog o Ddinas Eiddyn, yn byw fel Tenew yn eglwys a gorsaf St Enoch.[[cite:aib-lbs-cyndeyrn]]",
        "## Sul yn Ionawr",
        "Bu farw ar y Sul. Mae rhai yn rhoi’r flwyddyn fel 603 ac Annales Cambriae yn rhoi 612; ei ddydd yw 13 Ionawr, a syrthiai’r Sul ar y dydd hwnnw yn 603 ac yn 614, fel mai un o’r ddwy flwyddyn hynny sydd debycaf, ac mae’r Lives of the British Saints yn ffafrio 603. Claddwyd ef lle saif eglwys gadeiriol Glasgow heddiw, ac mewn celf fe’i dangosir â physgodyn a modrwy.[[cite:f28c-lbs-cyndeyrn]]",
        "Felly mae ŵyr Urien Rheged, a ymsefydlodd lle trodd baedd y dywarchen ger afon Elwy, yn cael ei anrhydeddu hyd heddiw mewn dwy wlad: yn eglwys gadeiriol Llanelwy, a gadwodd ei ddisgybl Asaff ar ei ôl, ac yn y ddinas fawr ar lan Clud a dyfodd o gwmpas ei gell.",
    ],
)

ADD["event:Rhodri ap Merfyn"] = dict(
    en=[
        "## Powys and the Danger from Mercia",
        "The young king’s reign was one of steady gains, won against enemies on every side. When Rhodri took Powys after Cyngen’s death, Lloyd thought that defeat had perhaps made its people readier to accept a deliverer from the mountains of Eryri, for the long struggle with Mercia had gone hard for them. Mercia’s greatness was over, but the Mercians now called on their West Saxon overlords: in 830 Egbert and in 853 Æthelwulf led armies against the Welsh, and their victories were no doubt won mostly at the expense of the border kingdom of Powys.[[cite:f28c-lloyd1-rhodri]]",
        "## Angharad and Seisyllwg",
        "His second great gain was Seisyllwg, the land formed more than a century before by joining Ceredigion and Ystrad Tywi. It must have come to him soon after 872, when Gwgon, the last king of Ceredigion, was drowned. Rhodri’s marriage to Angharad, Gwgon’s sister, gave him no legal claim, but it made it easy for him to step in, and it gave his sons rights there that would be more widely accepted. At his death Rhodri held all North Wales, and as much of the South as lay outside Dyfed, Brycheiniog, Gwent and Glywysing.[[cite:f28c-lloyd1-rhodri]]",
        "## Horm and the Black Gentiles",
        "In all his long reign Rhodri was never free from the danger of the Danes. In 853 or 854 the ‘black’ Danes, newly come into Irish waters, ravaged Môn, and in 856 Rhodri struck back and killed their leader, Horm.[[cite:f28c-lloyd1-rhodri]]",
        "At the end of his life he was still fighting them. The ‘gwaith dyw Sul’, the Sunday’s fight, in Môn in 877 must have been against the same heathen foe, and that year, the Irish chronicles say, Rhodri, king of the Welsh, went over to Ireland for safety from their attacks.[[cite:f28c-lloyd1-rhodri]]",
        "## God’s Vengeance for Rhodri",
        "The next year he was back in Wales, and there he fell at the hands of the English, with his son, or his brother, Gwriad. How he died is not known, but the loss was fiercely felt: some years later a rout of the English was hailed in triumph as ‘God’s vengeance for the slaughter of Rhodri’.[[cite:f28c-lloyd1-rhodri]]",
        "His sons were worthy of him. Asser of St David’s, who lived in their time, described them as a vigorous brood, working hard together against the royal houses that still stood in the south.[[cite:f28c-lloyd1-rhodri]] So from the young king who followed Merfyn in 844 came the royal houses that would lead the Cymry until the end of Welsh independence.",
    ],
    cy=[
        "## Powys a’r perygl o Fersia",
        "Bu teyrnasiad y brenin ifanc yn un o ennill cyson, yn erbyn gelynion ar bob llaw. Pan gymerodd Rhodri Bowys ar ôl marw Cyngen, credai Lloyd fod trechu efallai wedi gwneud ei phobl yn barotach i dderbyn gwaredwr o fynyddoedd Eryri, oherwydd bu’r frwydr hir â Mersia yn galed iddynt. Roedd mawredd Mersia ar ben, ond galwai’r Mersiaid yn awr ar eu goruchwylwyr o Wessex: yn 830 arweiniodd Egbert ac yn 853 Æthelwulf fyddinoedd yn erbyn y Cymry, a diau mai ar draul teyrnas ffin Powys yn bennaf yr enillwyd eu buddugoliaethau.[[cite:f28c-lloyd1-rhodri]]",
        "## Angharad a Seisyllwg",
        "Ei ail enilliad mawr oedd Seisyllwg, y wlad a ffurfiwyd fwy na chanrif ynghynt trwy uno Ceredigion ac Ystrad Tywi. Rhaid iddi ddod iddo yn fuan ar ôl 872, pan foddwyd Gwgon, brenin olaf Ceredigion. Ni roddodd priodas Rhodri ag Angharad, chwaer Gwgon, hawl gyfreithiol iddo, ond gwnaeth hi’n hawdd iddo gamu i mewn, a rhoddodd hawliau yno i’w feibion a fyddai’n cael eu derbyn yn ehangach. Pan fu farw daliai Rhodri holl Ogledd Cymru, a chymaint o’r De ag a orweddai y tu allan i Ddyfed, Brycheiniog, Gwent a Glywysing.[[cite:f28c-lloyd1-rhodri]]",
        "## Horm a’r Cenhedloedd Duon",
        "Trwy gydol ei deyrnasiad hir ni fu Rhodri erioed yn rhydd o berygl y Daniaid. Yn 853 neu 854 anrheithiodd y Daniaid ‘duon’, a oedd newydd ddod i foroedd Iwerddon, Fôn, ac yn 856 trawodd Rhodri yn ôl a lladd eu harweinydd, Horm.[[cite:f28c-lloyd1-rhodri]]",
        "Ar ddiwedd ei oes roedd yn dal i ymladd yn eu herbyn. Rhaid mai yn erbyn yr un gelyn paganaidd yr ymladdwyd ‘gwaith dyw Sul’ ym Môn yn 877, a’r flwyddyn honno, medd croniclau Iwerddon, aeth Rhodri, brenin y Cymry, drosodd i Iwerddon i fod yn ddiogel rhag eu hymosodiadau.[[cite:f28c-lloyd1-rhodri]]",
        "## Dial Duw am Rodri",
        "Y flwyddyn ganlynol roedd yn ôl yng Nghymru, ac yno syrthiodd yn nwylo’r Saeson, gyda’i fab, neu ei frawd, Gwriad. Nid yw’n hysbys sut y bu farw, ond teimlwyd y golled yn chwerw: rai blynyddoedd yn ddiweddarach cyfarchwyd ffoi’r Saeson mewn buddugoliaeth fel dial Duw am ladd Rhodri.[[cite:f28c-lloyd1-rhodri]]",
        "Roedd ei feibion yn deilwng ohono. Disgrifiodd Asser o Dyddewi, a oedd yn fyw yn eu hamser, hwy fel llinach egnïol, yn cydweithio’n galed yn erbyn y tai brenhinol a oedd yn dal i sefyll yn y de.[[cite:f28c-lloyd1-rhodri]] Felly o’r brenin ifanc a ddilynodd Ferfyn yn 844 y daeth y tai brenhinol a fyddai’n arwain y Cymry hyd ddiwedd annibyniaeth Cymru.",
    ],
)

ADD["event:The evacuees arrive"] = dict(
    en=[
        "## The First Day at Criccieth",
        "The great move reached the smallest towns of Wales on the very first day of the war. War was declared on 3 September 1939, and the first evacuees came to Criccieth that same day; the town council and the voluntary societies worked together to find homes for them.[[cite:f28c-pcw-criccieth]]",
        "Henry Jones, then a small boy, remembered all the children of Criccieth going down to the station to meet them: ‘a hundred or more children coming off the train - kids of all sizes and ages with big labels fastened to their coats with names on them, a gas mask box and a small case each.’ Each house took one or two, and he remembered the women of Criccieth crying when they saw them. The children were from Merseyside.[[cite:f28c-pcw-criccieth]]",
        "## Friends for Life",
        "Many of those first meetings turned into lifelong friendships, and some of the evacuees stayed, or came back later to live in Criccieth. Dafydd Henry Williams remembered Emily Jones, a girl of seven or eight from Birkenhead, coming to his home at 7 Bryntirion Terrace; she stayed until 1949, and her eldest brother, Rodney, became a postman in the town.[[cite:f28c-pcw-criccieth]]",
        "The schools had to share. The local children went to school in the mornings and the evacuees in the afternoons, changing over each week, and King’s School, Worcester, whose buildings had been taken by the government, moved to Criccieth that September, with its lessons at the Towers on Marine Terrace.[[cite:f28c-pcw-criccieth]]",
        "## Ystradgynlais and the Years of the Blitz",
        "The evacuees kept coming as the bombing went on. On 19 March 1941, after parts of South Wales were named as reception areas, a large party of children from Liverpool arrived at Maesydderwen County School in Ystradgynlais. Later in the war more came from Surrey and Kent, and other children came to escape the bombing of Swansea. In January 1943 the Western Mail reported that between three and four hundred evacuated schoolchildren billeted in the district had been given a tea party at the Welfare Hall by the rural district council.[[cite:f28c-pcw-maes]]",
        "Evacuees went to country places such as the Ceiriog valley and to Nantyglo, and Oakdale saw evacuees, American troops and Bevin Boys in turn.[[cite:ww-mw-homefront]]",
        "## Carrie’s War",
        "Among the children who came to Wales was the writer Nina Bawden, later known for her book Carrie’s War. In later years the Museum of Welsh Life at St Fagans brought the evacuees and the families who had taken them in together again, on St David’s Day.[[cite:mx-evac-museum]]",
        "For the children of Liverpool, Birkenhead and London, Wales was a refuge in the darkest years of the war, and the welcome of its homes is remembered still, on both sides of the border.",
    ],
    cy=[
        "## Y diwrnod cyntaf yng Nghricieth",
        "Cyrhaeddodd y symud mawr drefi lleiaf Cymru ar ddiwrnod cyntaf un y rhyfel. Cyhoeddwyd rhyfel ar 3 Medi 1939, a daeth y faciwîs cyntaf i Gricieth yr un diwrnod; cydweithiodd cyngor y dref a’r cymdeithasau gwirfoddol i gael cartrefi iddynt.[[cite:f28c-pcw-criccieth]]",
        "Cofiai Henry Jones, yn fachgen bach ar y pryd, holl blant Cricieth yn mynd i lawr i’r orsaf i’w cyfarfod: ‘a hundred or more children coming off the train - kids of all sizes and ages with big labels fastened to their coats with names on them, a gas mask box and a small case each.’ Cymerodd pob tŷ un neu ddau, a chofiai wragedd Cricieth yn crio wrth eu gweld. O Lannau Mersi y daeth y plant.[[cite:f28c-pcw-criccieth]]",
        "## Ffrindiau am oes",
        "Trodd llawer o’r cyfarfyddiadau cyntaf hynny’n gyfeillgarwch oes, ac arhosodd rhai o’r faciwîs, neu ddod yn ôl wedyn i fyw yng Nghricieth. Cofiai Dafydd Henry Williams Emily Jones, merch saith neu wyth oed o Benbedw, yn dod i’w gartref yn 7 Bryntirion Terrace; arhosodd hyd 1949, a daeth ei brawd hynaf, Rodney, yn bostmon yn y dref.[[cite:f28c-pcw-criccieth]]",
        "Bu’n rhaid i’r ysgolion rannu. Âi’r plant lleol i’r ysgol yn y bore a’r faciwîs yn y prynhawn, gan newid bob wythnos, a symudodd King’s School, Worcester, yr oedd y llywodraeth wedi cymryd ei hadeiladau, i Gricieth y mis Medi hwnnw, gyda’i gwersi yn y Towers ar Marine Terrace.[[cite:f28c-pcw-criccieth]]",
        "## Ystradgynlais a blynyddoedd y Blitz",
        "Daliai’r faciwîs i ddod wrth i’r bomio barhau. Ar 19 Mawrth 1941, wedi i rannau o Dde Cymru gael eu henwi’n ardaloedd derbyn, cyrhaeddodd mintai fawr o blant o Lerpwl Ysgol Sir Maesydderwen yn Ystradgynlais. Yn ddiweddarach yn y rhyfel daeth rhagor o Surrey a Chaint, a daeth plant eraill i ddianc rhag bomio Abertawe. Yn Ionawr 1943 adroddodd y Western Mail fod rhwng tri a phedwar cant o blant ysgol a oedd wedi eu lletya yn yr ardal wedi cael te parti yn Neuadd y Lles gan y cyngor dosbarth gwledig.[[cite:f28c-pcw-maes]]",
        "Aeth faciwîs i leoedd gwledig fel Dyffryn Ceiriog ac i Nant-y-glo, a gwelodd Oakdale faciwîs, milwyr o America a Bechgyn Bevin yn eu tro.[[cite:ww-mw-homefront]]",
        "## Carrie’s War",
        "Ymhlith y plant a ddaeth i Gymru roedd yr awdures Nina Bawden, a ddaeth yn adnabyddus wedyn am ei llyfr Carrie’s War. Mewn blynyddoedd diweddarach daeth Amgueddfa Werin Cymru yn Sain Ffagan â’r faciwîs a’r teuluoedd a’u derbyniodd at ei gilydd eto, ar Ddydd Gŵyl Dewi.[[cite:mx-evac-museum]]",
        "I blant Lerpwl, Penbedw a Llundain, bu Cymru’n noddfa ym mlynyddoedd tywyllaf y rhyfel, a chofir croeso ei chartrefi o hyd, ar ddwy ochr y ffin.",
    ],
)

ADD["person:cynan"] = dict(
    en=[
        "## Poems of the War and of Llŷn",
        "Cynan’s crown poems owed something to the English poets of his day, above all John Masefield and J. C. Squire, but the Dictionary of Welsh Biography says that the influence was so thoroughly absorbed that the poems are completely and distinctively Welsh. The story told in verse runs through his work more strongly than through that of any other Welsh poet, in his ballads and in his long poems alike.[[cite:f28c-dwb-cynan]]",
        "Between his crowns came Y Tannau Coll, judged the second best poem in the competition for the Crown at Ammanford in 1922, and in 1946 he published a short prose romance, Ffarwel Weledig, set in Macedonia, where he had served in the war.[[cite:f28c-dwb-cynan]]",
        "## Pageants in the Castles",
        "He had a gift for the grand occasion long before he reshaped the Gorsedd. He wrote and produced great pageants: the historical pageant in Conwy Castle in 1927, and those in Caernarfon Castle in 1929 and 1930.[[cite:f28c-dwb-cynan]]",
        "His most valuable gift to drama in Wales, the Dictionary says, came through his lectures to extramural classes and drama festivals, the plays he directed, sometimes acting in them himself, and his judging at the National Eisteddfod, both of new plays and of their performance. He translated John Masefield’s Good Friday and Norman Nicholson’s The Old Man of the Mountain, and he was for a time a tutor on a course for young actors run by Cwmni Theatr Cymru.[[cite:f28c-dwb-cynan]]",
        "## Reader of Welsh Plays",
        "In 1931 he was made reader of Welsh plays for the Lord Chamberlain, and he held that post until stage censorship ended in 1968.[[cite:f28c-dwb-cynan]] The same year began his long service to adult learning: he left his pastorate to become regional tutor for Anglesey in the extramural department at Bangor, and from 1936 until 1960 he was staff tutor, teaching drama and Welsh literature. In 1937 he became joint secretary of the National Eisteddfod Council.[[cite:f28c-dwb-cynan]]",
        "## Home in Llŷn and Môn",
        "He married Ellen J. Jones of Pwllheli in 1921, and they had a son and a daughter. After her death in 1962 he married Menna Meirion Jones of Valley, in Môn, in 1963.[[cite:f28c-dwb-cynan]]",
        "So the boy from Pwllheli, who once dreamed of a quiet cottage by the rocks of Aberdaron, gave his life to the stage and the Eisteddfod of his nation, and came to rest at last on Ynys Tysilio in the Menai Strait, the poet of Llŷn among the waters of Môn.",
    ],
    cy=[
        "## Cerddi’r rhyfel a Llŷn",
        "Roedd cerddi coronog Cynan yn ddyledus i raddau i feirdd Saesneg ei ddydd, John Masefield a J. C. Squire yn bennaf, ond dywed y Bywgraffiadur Cymreig i’r dylanwad gael ei gymathu mor llwyr nes bod y cerddi’n gwbl ac yn arbennig o Gymreig. Mae’r stori ar gân yn rhedeg trwy ei waith yn gryfach na thrwy waith unrhyw fardd Cymraeg arall, yn ei faledi ac yn ei gerddi hir fel ei gilydd.[[cite:f28c-dwb-cynan]]",
        "Rhwng ei goronau daeth Y Tannau Coll, a farnwyd yn ail orau yng nghystadleuaeth y Goron yn Rhydaman yn 1922, ac yn 1946 cyhoeddodd stori fer mewn rhyddiaith, Ffarwel Weledig, wedi ei lleoli ym Macedonia, lle bu’n gwasanaethu yn y rhyfel.[[cite:f28c-dwb-cynan]]",
        "## Pasiantau yn y cestyll",
        "Roedd ganddo ddawn at yr achlysur mawreddog ymhell cyn iddo ail-lunio’r Orsedd. Ysgrifennodd a chynhyrchodd basiantau mawr: y pasiant hanesyddol yng Nghastell Conwy yn 1927, a’r rhai yng Nghastell Caernarfon yn 1929 ac 1930.[[cite:f28c-dwb-cynan]]",
        "Ei rodd fwyaf gwerthfawr i’r ddrama yng Nghymru, medd y Bywgraffiadur, oedd ei ddarlithiau i ddosbarthiadau allanol a gwyliau drama, y dramâu a gyfarwyddodd, gan actio ynddynt ei hun weithiau, a’i feirniadu yn yr Eisteddfod Genedlaethol, ar ddramâu newydd ac ar eu perfformio. Cyfieithodd Good Friday John Masefield a The Old Man of the Mountain Norman Nicholson, a bu am gyfnod yn diwtor ar gwrs i actorion ifanc gan Gwmni Theatr Cymru.[[cite:f28c-dwb-cynan]]",
        "## Darllenydd dramâu Cymraeg",
        "Yn 1931 fe’i penodwyd yn ddarllenydd dramâu Cymraeg i’r Arglwydd Siambrlen, a daliodd y swydd honno nes i sensoriaeth y llwyfan ddod i ben yn 1968.[[cite:f28c-dwb-cynan]] Yr un flwyddyn dechreuodd ei wasanaeth hir i addysg oedolion: gadawodd ei ofalaeth i fod yn diwtor rhanbarthol Môn yn adran allanol Bangor, ac o 1936 hyd 1960 bu’n diwtor staff, yn dysgu drama a llenyddiaeth Gymraeg. Yn 1937 daeth yn gyd-ysgrifennydd Cyngor yr Eisteddfod Genedlaethol.[[cite:f28c-dwb-cynan]]",
        "## Cartref yn Llŷn a Môn",
        "Priododd Ellen J. Jones o Bwllheli yn 1921, a bu iddynt fab a merch. Wedi ei marw hi yn 1962 priododd Menna Meirion Jones o’r Fali, Môn, yn 1963.[[cite:f28c-dwb-cynan]]",
        "Felly rhoddodd y bachgen o Bwllheli, a freuddwydiodd unwaith am fwthyn tawel ger creigiau Aberdaron, ei oes i lwyfan ac Eisteddfod ei genedl, a daeth i orffwys o’r diwedd ar Ynys Tysilio yn Afon Menai, bardd Llŷn ymhlith dyfroedd Môn.",
    ],
)

ADD["person:gwyn-sant"] = dict(
    en=[
        "## Who Was Cynyr?",
        "Of the brothers’ father the old books say little, and the Lives of the British Saints admit that it is not certain who Cynyr was. There was a Cynyr son of Gwron ab Cunedda Wledig, and a Cynyr called Cynyr Ceinfarfog, the foster-father of King Arthur in Penllyn and the father of Cai Hir, who gave his name to Caer Gai near Bala.[[cite:f28c-lbs2-ceitho]] Which of them, if either, was the father of the five, the books do not say.",
        "The calendars keep a curious slip of the pen. In one copy of the Demetian Calendar, made about 1780 in Panton MS 10, the words ‘er ynweth’, at one time, were misread as ‘i Erinwedd’, and so turned into a name for the brothers’ mother.[[cite:f28c-lbs3-pumsaint]] Another calendar, in Additional MS 14,886, sets ‘Pymsaint’ against 7 January.[[cite:f28c-lbs2-ceitho]]",
        "## Ceitho’s Well",
        "Of the five, only Ceitho has a church of his own, at Llangeitho in Ceredigion, and his holy well there, Ffynnon Geitho, flows from the rock and runs away as a stream. It was said to have a strange gift: its water was lukewarm in winter and cold in summer.[[cite:f28c-lbs2-ceitho]]",
        "## Gwynoro and Brittany",
        "Gwynoro has left no other record in Wales, beyond Llanpumsaint and the lost chapel of Pumsaint in Cynwyl Gaeo. In Brittany there is a saint called Gonery, a native of Britain who crossed to Armorica, and the Lives of the British Saints wonder whether he could be Gwynoro, though they say it is impossible to be sure.[[cite:f28c-lbs3-gonery]]",
        "## The Gold Beneath Pumsaint",
        "The hill where the saints sheltered keeps a far older story. The Ogofau are the Dolaucothi gold mines, the only known Roman gold mine in Britain, and Roman gold necklaces, a clasp and bracelets from Dolaucothi are in the British Museum.[[cite:g03-imperial-dolau]] Between AD 70 and 80 the Romans began mining there on a great scale, with opencast workings and tunnels cut with picks and hammers and the power of water, and they set up a fort where the village of Pumsaint now stands; the marks of their picks can still be seen in the tunnels.[[cite:g37-nt-dolaucothi]]",
        "Mining came back in modern times, in two great phases, from 1888 to 1912 and in 1938 and 1939, and the mines are now cared for by the National Trust.[[cite:lp-dolaucothi-coflein]] The Roman gold, the saints’ stone and the village that bears their name lie side by side at Pumsaint, where Gwyn and his brothers are remembered still.",
    ],
    cy=[
        "## Pwy oedd Cynyr?",
        "Ychydig a ddywed yr hen lyfrau am dad y brodyr, ac mae’r Lives of the British Saints yn cyfaddef nad yw’n sicr pwy oedd Cynyr. Roedd Cynyr fab Gwron ap Cunedda Wledig, a Chynyr a elwid Cynyr Ceinfarfog, tad maeth y Brenin Arthur ym Mhenllyn a thad Cai Hir, a roddodd ei enw i Gaer Gai ger y Bala.[[cite:f28c-lbs2-ceitho]] Pa un ohonynt, os y naill neu’r llall, oedd tad y pump, nid yw’r llyfrau’n dweud.",
        "Mae’r calendrau’n cadw llithriad pen rhyfedd. Mewn un copi o Galendr Dyfed, a wnaed tua 1780 yn llawysgrif Panton 10, camddarllenwyd y geiriau ‘er ynweth’, ar yr un pryd, fel ‘i Erinwedd’, a’u troi felly’n enw i fam y brodyr.[[cite:f28c-lbs3-pumsaint]] Mae calendr arall, yn Llawysgrif Ychwanegol 14,886, yn gosod ‘Pymsaint’ ar 7 Ionawr.[[cite:f28c-lbs2-ceitho]]",
        "## Ffynnon Geitho",
        "O’r pump, dim ond Ceitho sydd ag eglwys iddo’i hun, yn Llangeitho yng Ngheredigion, ac mae ei ffynnon sanctaidd yno, Ffynnon Geitho, yn tarddu o’r graig ac yn llifo ymaith yn nant. Dywedid bod iddi ddawn ryfedd: roedd ei dŵr yn llugoer yn y gaeaf ac yn oer yn yr haf.[[cite:f28c-lbs2-ceitho]]",
        "## Gwynoro a Llydaw",
        "Nid yw Gwynoro wedi gadael cofnod arall yng Nghymru, y tu hwnt i Lanpumsaint a chapel coll Pumsaint yng Nghynwyl Gaeo. Yn Llydaw mae sant o’r enw Gonery, brodor o Brydain a groesodd i Armorica, ac mae’r Lives of the British Saints yn holi ai Gwynoro ydoedd, er eu bod yn dweud ei bod yn amhosibl bod yn sicr.[[cite:f28c-lbs3-gonery]]",
        "## Yr aur dan Bumsaint",
        "Mae’r bryn lle cysgododd y saint yn cadw stori lawer hŷn. Yr Ogofau yw mwyngloddiau aur Dolaucothi, yr unig fwynglawdd aur Rhufeinig hysbys ym Mhrydain, ac mae mwclis aur Rhufeinig, clesbyn a breichledau o Ddolaucothi yn yr Amgueddfa Brydeinig.[[cite:g03-imperial-dolau]] Rhwng 70 a 80 OC dechreuodd y Rhufeiniaid gloddio yno ar raddfa fawr, gyda gweithfeydd agored a thwneli a dorrwyd â cheibiau a morthwylion a nerth dŵr, a chodasant gaer lle saif pentref Pumsaint heddiw; gellir gweld olion eu ceibiau yn y twneli o hyd.[[cite:g37-nt-dolaucothi]]",
        "Dychwelodd y cloddio yn y cyfnod modern, mewn dau gyfnod mawr, o 1888 hyd 1912 ac yn 1938 ac 1939, ac mae’r mwyngloddiau bellach yng ngofal yr Ymddiriedolaeth Genedlaethol.[[cite:lp-dolaucothi-coflein]] Gorwedd yr aur Rhufeinig, carreg y saint a’r pentref sy’n dwyn eu henw ochr yn ochr ym Mhumsaint, lle cofir Gwyn a’i frodyr o hyd.",
    ],
)

ADD["battle:conwy1401"] = dict(
    en=[
        "## Hotspur at Caernarfon",
        "While the castle held out, Hotspur tried to win the country back by other means. He left his whole force before Conwy to starve out the garrison and went on to Caernarfon, where he held his sessions as Justice of North Wales and openly proclaimed a pardon, in the name of the Prince, to all who would come in and give up their arms.[[cite:f23c-brad-conwy]]",
        "From there he wrote that the commons of Caernarfon and Meirionnydd had come before him, thanking the king and the prince and offering to pay the same dues as they had paid King Richard, and that the north, all but the men at Conwy, was coming back to its allegiance. Bradley called that judgement ‘sanguine and premature’, and so it proved.[[cite:f23c-brad-conwy]]",
        "## Forty Men Against an Army",
        "Hotspur had brought five hundred men-at-arms and longbowmen and great engines of war, and yet Gwilym ap Tudur and his forty men, Bradley says, ‘laughed at their efforts’.[[cite:f23c-brad-conwy]] In the weeks of the siege much damage was done to the town of Conwy by both sides.[[cite:f28c-brad-conwy]]",
        "## The King Counts the Cost",
        "The loss of Conwy angered the king against his own commander. In a letter to his son, Henry IV wrote that since the castle had fallen through the carelessness of Henry Percy’s people, his ‘dear and faithful cousin’ ought to see it retaken without concessions to those who held it, and pay all the costs out of his own pocket. If the king himself was to pay the wages of the besiegers and their siege train, he wanted something more for his money than a full and free pardon for the men inside.[[cite:f28c-brad-conwy]]",
        "## The Walls They Held",
        "The prize was worth the risk. Edward I and his architect, Master James of St George, had built Conwy’s castle and town walls in ‘a barely believable four years’, from 1283 to 1287. The castle has eight lofty towers and the most complete set of medieval royal apartments in Wales, and the town is still ringed by an unbroken wall 1,400 yards long.[[cite:g4d-cadw-conwy]]",
        "For three months that great fortress was held by Gwilym and his forty men. The brothers were of the line of Ednyfed Fychan, the seneschal of Gwynedd, whose descendants held their lands free of all dues but service in war, and from whose son Goronwy came the Tudors of Penmynydd.[[cite:pm-ednyfed-dwb]] The castle that Edward built to hold Gwynedd down had been taken, for a season, by the kin of Gwynedd’s own great minister.",
    ],
    cy=[
        "## Hotspur yng Nghaernarfon",
        "Tra daliai’r castell, ceisiodd Hotspur ennill y wlad yn ôl mewn ffyrdd eraill. Gadawodd ei holl lu o flaen Conwy i newynu’r garsiwn ac aeth ymlaen i Gaernarfon, lle cynhaliodd ei sesiynau fel Ustus Gogledd Cymru a chyhoeddi’n agored bardwn, yn enw’r Tywysog, i bawb a ddeuai i mewn ac ildio’u harfau.[[cite:f23c-brad-conwy]]",
        "Oddi yno ysgrifennodd fod cyffredin Caernarfon a Meirionnydd wedi dod ger ei fron, yn diolch i’r brenin a’r tywysog ac yn cynnig talu’r un tollau ag a dalasent i’r Brenin Rhisiart, a bod y gogledd, ar wahân i’r gwŷr yng Nghonwy, yn dychwelyd at ei deyrngarwch. Galwodd Bradley y farn honno’n ‘sanguine and premature’, ac felly y bu.[[cite:f23c-brad-conwy]]",
        "## Deugain yn erbyn byddin",
        "Roedd Hotspur wedi dod â phum cant o wŷr arfog a saethwyr bwa hir a pheiriannau rhyfel mawr, ac eto, medd Bradley, chwarddodd Gwilym ap Tudur a’i ddeugain gŵr am ben eu hymdrechion.[[cite:f23c-brad-conwy]] Yn ystod wythnosau’r gwarchae gwnaed llawer o ddifrod i dref Conwy gan y ddwy ochr.[[cite:f28c-brad-conwy]]",
        "## Y brenin yn cyfrif y gost",
        "Trodd colli Conwy ddicter y brenin at ei gadlywydd ei hun. Mewn llythyr at ei fab, ysgrifennodd Harri IV, gan fod y castell wedi syrthio trwy ddiofalwch pobl Henry Percy, y dylai ei ‘dear and faithful cousin’ weld ei adennill heb ildio dim i’r rhai a’i daliai, a thalu’r holl gostau o’i boced ei hun. Os oedd y brenin ei hun i dalu cyflogau’r gwarchaewyr a’u peiriannau, roedd am gael rhywbeth mwy am ei arian na phardwn llawn a rhydd i’r gwŷr oddi mewn.[[cite:f28c-brad-conwy]]",
        "## Y muriau a ddaliasant",
        "Roedd y wobr yn werth y perygl. Roedd Edward I a’i bensaer, Meistr James o St George, wedi codi castell a muriau tref Conwy mewn pedair blynedd anhygoel, o 1283 hyd 1287. Mae gan y castell wyth tŵr uchel a’r casgliad mwyaf cyflawn o fflatiau brenhinol canoloesol yng Nghymru, ac mae’r dref yn dal o fewn cylch di-dor o fur 1,400 llath o hyd.[[cite:g4d-cadw-conwy]]",
        "Am dri mis daliwyd y gaer fawr honno gan Wilym a’i ddeugain gŵr. Roedd y brodyr o linach Ednyfed Fychan, distain Gwynedd, y daliai ei ddisgynyddion eu tiroedd yn rhydd o bob toll ond gwasanaeth mewn rhyfel, ac o’i fab Goronwy y daeth Tuduriaid Penmynydd.[[cite:pm-ednyfed-dwb]] Roedd y castell a gododd Edward i gadw Gwynedd dan ei draed wedi ei gipio, am dymor, gan dylwyth gweinidog mawr Gwynedd ei hun.",
    ],
)

ADD["event:Victory at Glasbury"] = dict(
    en=[
        "## What the Chronicle Says",
        "The English chronicle remembered the bishop’s fall with a sharp pen. Leofgar, it says, ‘forsook his chrism and his rood, his ghostly weapons, and took to his spear and to his sword, after his bishophood, and so went in the force against Griffith, the Welsh king’; he was slain with his priests and with Ælfnoth the shire-reeve, ‘eight nights before Midsummer’. He had been bishop for eleven weeks and four days.[[cite:f21c-asc-1056]]",
        "For the English the battle was only the beginning of their troubles. ‘Difficult is it to relate all the vexation and the journeying, the marching and the fatigue, the fall of men, and of horses also, which the whole army of the English suffered,’ the Chronicle goes on, until Earl Leofric, Earl Harold and Bishop Ealdred came together and made peace.[[cite:b3d-asc-1056]]",
        "## The Peace by the Severn",
        "In that peace Gruffudd swore to be a faithful under-king to King Edward, and he kept his conquests.[[cite:b3d-lloyd2-glasbury]] Walter Map told of a meeting of the two kings by the Severn, when neither would cross first, until Edward stepped into the ferry-boat and Gruffudd, won over, waded into the water, embraced the boat and carried the king ashore on his shoulders. If it happened, Lloyd thought it most likely belonged to this peace, at Beachley and Aust.[[cite:b3d-lloyd2-glasbury]]",
        "## Gruffudd and Mercia",
        "Gruffudd’s road to Glasbury had begun in 1039, when he became king of Gwynedd and Powys and at Rhyd y Groes on the Severn, ‘a ford in the neighbourhood of Welshpool’, fell suddenly on a Mercian army and crushed it; its leader Edwin, the brother of Earl Leofric, was among the slain.[[cite:g34-lloyd-gruffudd]]",
        "After Glasbury he drew close to Mercia’s own earl. When Ælfgar became earl of Mercia in 1057, Gruffudd married his daughter Ealdgyth, and their daughter Nest was a pledge of friendship between Gwynedd and Mercia. When Ælfgar was banished again in 1058 he was restored with Gruffudd’s help, aided by the fleet that Magnus, son of Harald Hardrada of Norway, brought into the Irish Sea.[[cite:b3d-lloyd2-glasbury]]",
        "## The Clas and the Battle",
        "So the little valley of the Machawy, above the old clas on the Wye, marks the high tide of Gruffudd’s power: the year when the Cymry routed an English army far beyond the border and made peace on their own terms. The village at the crossing still carries in its name, Y Clas-ar-Wy, the memory of the monks whose church stood there in the year of the battle.",
    ],
    cy=[
        "## Yr hyn a ddywed y Cronicl",
        "Cofiodd y cronicl Saesneg gwymp yr esgob â phin miniog. Dywed i Leofgar ‘forsook his chrism and his rood, his ghostly weapons, and took to his spear and to his sword, after his bishophood, and so went in the force against Griffith, the Welsh king’; lladdwyd ef gyda’i offeiriaid a chydag Ælfnoth y siryf, ‘eight nights before Midsummer’. Bu’n esgob am un wythnos ar ddeg a phedwar diwrnod.[[cite:f21c-asc-1056]]",
        "I’r Saeson dim ond dechrau eu trafferthion oedd y frwydr. ‘Difficult is it to relate all the vexation and the journeying, the marching and the fatigue, the fall of men, and of horses also, which the whole army of the English suffered,’ medd y Cronicl, nes i’r Iarll Leofric, yr Iarll Harold a’r Esgob Ealdred ddod ynghyd a gwneud heddwch.[[cite:b3d-asc-1056]]",
        "## Yr heddwch ger Hafren",
        "Yn yr heddwch hwnnw tyngodd Gruffudd i fod yn is-frenin ffyddlon i’r Brenin Edward, a chadwodd ei goncwestau.[[cite:b3d-lloyd2-glasbury]] Adroddodd Walter Map am gyfarfod rhwng y ddau frenin ger Hafren, pan na fynnai’r naill na’r llall groesi gyntaf, nes i Edward gamu i’r cwch fferi ac i Ruffudd, wedi ei ennill, rydio i’r dŵr, cofleidio’r cwch a chario’r brenin i’r lan ar ei ysgwyddau. Os digwyddodd, credai Lloyd mai i’r heddwch hwn y perthynai debycaf, yn Beachley ac Aust.[[cite:b3d-lloyd2-glasbury]]",
        "## Gruffudd a Mersia",
        "Dechreuodd ffordd Gruffudd i’r Clas yn 1039, pan ddaeth yn frenin Gwynedd a Phowys ac yn Rhyd y Groes ar Hafren, ‘a ford in the neighbourhood of Welshpool’, syrthio’n ddirybudd ar fyddin o Fersia a’i chwalu; lladdwyd ei harweinydd Edwin, brawd yr Iarll Leofric.[[cite:g34-lloyd-gruffudd]]",
        "Wedi’r Clas closiodd at iarll Mersia ei hun. Pan ddaeth Ælfgar yn iarll Mersia yn 1057, priododd Gruffudd ei ferch Ealdgyth, a bu eu merch Nest yn wystl cyfeillgarwch rhwng Gwynedd a Mersia. Pan alltudiwyd Ælfgar eto yn 1058 fe’i hadferwyd â chymorth Gruffudd, gyda help y llynges a ddaeth Magnus, mab Harald Hardrada o Norwy, i Fôr Iwerddon.[[cite:b3d-lloyd2-glasbury]]",
        "## Y clas a’r frwydr",
        "Felly mae cwm bach y Machawy, uwchlaw’r hen glas ar lan Gwy, yn nodi penllanw grym Gruffudd: y flwyddyn pan chwalodd y Cymry fyddin Seisnig ymhell y tu hwnt i’r ffin a gwneud heddwch ar eu telerau eu hunain. Mae’r pentref wrth y groesfan yn dal i gario yn ei enw, y Clas-ar-Wy, gof am y mynachod yr oedd eu heglwys yn sefyll yno ym mlwyddyn y frwydr.",
    ],
)

ADD["person:arthgal"] = dict(
    en=[
        "## Eochaid, Grandson of Two Royal Houses",
        "After Rhun, the story of Arthgal’s line runs on in the Chronicle of the Kings of Alba. ‘Eochaid, son of Run, the king of the Britons, grandson of Kenneth by his daughter, reigned for eleven years,’ it says, with Giric as his foster-father and guardian; in his ninth year there was an eclipse on the day of Saint Cyricus, and in the end the two of them were driven out. Anderson sets that reign between 878 and 889.[[cite:f20c-essh]]",
        "## Kings of the Clyde to the Eleventh Century",
        "The house of the Clyde lived on long after the fall of the Rock. Under 975 the Brut records that Dyfnwal, king of Strathclyde, went to Rome, and the Annals of Ulster that ‘Donald, Eogan’s son, king of the Britons, died in pilgrimage’, while another Welsh text says that he took the tonsure. Simeon of Durham calls Owen the Bald ‘king of the men of Strathclyde’, and sets him at Malcolm’s side at Carham in 1018, the victory that added Lothian to the Scottish king’s lands.[[cite:f20c-essh]]",
        "## Govan and the Doomster Hill",
        "Govan, where the kings of Arthgal’s line came to rule, was probably the chief political centre of the kingdom of Ystrad Clud. Its carved stones mark the time when the church there became the focus of royal patronage and burial; across the river at Partick lay a royal estate, and the Doomster Hill nearby was probably a place of assembly.[[cite:g50-gla-govan]] Forty-seven carved stones of the ninth to the eleventh centuries are kept at Govan Old, and thirty-one of them are on show inside the church, among them a carved sarcophagus.[[cite:g43-gla-govan]] Even the name of Govan, the small hill, comes from the British speech of the Clyde.[[cite:g50-glasgowstory-cumbric]]",
        "## The Speech of the Clyde",
        "The language of Arthgal’s people still lives in the names of the land. Cumbric, a British language closely related to modern Cymraeg, left the oldest important place-names around Glasgow: Glasgow is the green hollow, Partick the little grove, the Kelvin the reed river, like the Welsh celefyn, and Lanark comes from the word that is Welsh llannerch, a clearing in a wood.[[cite:g43-glasgowstory]]",
        "Cumbric was dying out by the eleventh century, as Gaelic, the tongue of the kingdom of Alba, took its place, and Scotland pushed its frontier into Strathclyde.[[cite:g43-glasgowstory]] Yet every time the name of Glasgow is spoken, the speech of the kings who held the Rock of the Clyde is heard again, a close cousin of the Cymraeg that Wales still speaks, and a reminder that Arthgal and his people were Cymry too.",
    ],
    cy=[
        "## Eochaid, ŵyr dau dŷ brenhinol",
        "Ar ôl Rhun, mae stori llinach Arthgal yn parhau yng Nghronicl Brenhinoedd Alba. ‘Eochaid, son of Run, the king of the Britons, grandson of Kenneth by his daughter, reigned for eleven years,’ medd y Cronicl, gyda Giric yn dad maeth ac yn warcheidwad iddo; yn ei nawfed flwyddyn bu diffyg ar yr haul ar ddydd Sant Cyricus, ac yn y diwedd gyrrwyd y ddau ymaith. Mae Anderson yn gosod y teyrnasiad hwnnw rhwng 878 ac 889.[[cite:f20c-essh]]",
        "## Brenhinoedd Clud hyd yr unfed ganrif ar ddeg",
        "Bu tŷ Clud fyw ymhell wedi cwymp y Graig. O dan 975 mae’r Brut yn cofnodi i Ddyfnwal, brenin Ystrad Clud, fynd i Rufain, a Chronicl Ulster i ‘Donald, Eogan’s son, king of the Britons’, farw ar bererindod, tra dywed testun Cymraeg arall iddo gymryd y corun. Mae Simeon o Durham yn galw Owain Foel yn frenin gwŷr Ystrad Clud, ac yn ei osod wrth ochr Malcolm yn Carham yn 1018, y fuddugoliaeth a ychwanegodd Lothian at diroedd brenin yr Alban.[[cite:f20c-essh]]",
        "## Govan a Bryn y Barnwr",
        "Govan, lle daeth brenhinoedd llinach Arthgal i deyrnasu, oedd prif ganolfan wleidyddol teyrnas Ystrad Clud yn ôl pob tebyg. Mae ei meini cerfiedig yn nodi’r adeg y daeth yr eglwys yno’n ganolbwynt nawdd a chladdu brenhinol; dros yr afon yn Partick roedd ystad frenhinol, ac mae’n debyg mai man cynnull oedd y Doomster Hill gerllaw.[[cite:g50-gla-govan]] Cedwir saith ar ddeugain o feini cerfiedig o’r nawfed hyd yr unfed ganrif ar ddeg yn Govan Old, ac mae un ar ddeg ar hugain ohonynt i’w gweld yn yr eglwys, gan gynnwys arch garreg gerfiedig.[[cite:g43-gla-govan]] Mae hyd yn oed yr enw Govan, y bryn bach, yn dod o iaith Frythonig Clud.[[cite:g50-glasgowstory-cumbric]]",
        "## Iaith Clud",
        "Mae iaith pobl Arthgal yn dal i fyw yn enwau’r tir. Gadawodd y Gymbreg, iaith Frythonig a berthyn yn agos i’r Gymraeg heddiw, enwau lleoedd pwysig hynaf ardal Glasgow: Glasgow yw’r pant gwyrdd, Partick y llwyn bach, y Kelvin afon yr hesg, fel y gair Cymraeg celefyn, a daw Lanark o’r gair sydd yn y Gymraeg yn llannerch.[[cite:g43-glasgowstory]]",
        "Roedd y Gymbreg yn marw erbyn yr unfed ganrif ar ddeg, wrth i’r Aeleg, iaith teyrnas Alba, gymryd ei lle, ac i’r Alban wthio’i ffin i Ystrad Clud.[[cite:g43-glasgowstory]] Eto bob tro y dywedir enw Glasgow, clywir eto iaith y brenhinoedd a ddaliodd Graig Clud, cyfnither agos i’r Gymraeg a siaredir yng Nghymru o hyd, ac atgof mai Cymry oedd Arthgal a’i bobl hefyd.",
    ],
)

ADD["event:Freddie Welsh, world champion"] = dict(
    en=[
        "## The Night at Olympia",
        "The fight with Ritchie was the event of the year in Wales. On 7 July 1914, the day of the fight, ‘Pendragon’ wrote in the Western Mail that grief and despair would be the portion of the Welsh people if Freddie Welsh did not take the title that night.[[cite:f28c-harris-fw]] A big crowd, among them many hundreds of Welshmen, was at Olympia for the weigh-in at two o’clock, and by the time the fight began the spectators, fully fourteen thousand of them, were massed tier upon tier around the great arena.[[cite:f28c-harris-fw]]",
        "‘Gentleman’ Jim Corbett, at the ringside, said that Welsh was the only boxer whose side-stepping could perform the miracle of being in two places at once.[[cite:f28c-harris-fw]]",
        "## Benny Leonard",
        "As champion he boxed on in America, often in ten-round no-decision bouts, where the newspapers gave the verdict. In the spring of 1916, at Madison Square Garden, before more than nine thousand people, the young Benny Leonard of New York had the better of him in the papers’ judgement. That summer at Washington Park in Brooklyn Freddie had his answer: he out-boxed and outfought Leonard, in his best performance since winning the title, and the papers reported ‘Welsh trims Leonard’.[[cite:f28c-harris-fw]]",
        "Leonard took the title from him at last on 28 May 1917, at the Manhattan Casino in New York, and the Americans came to rate Leonard one of the best there had ever been.[[cite:f28c-harris-fw]]",
        "## The Health Farm",
        "Freddie had always lived by Bernarr Macfadden’s physical culture, and he made it his work after the ring. He became a director of a health farm at Bayside, Long Island, and director-in-chief of the department of physical training at the Walter Reed Army General Hospital in Washington.[[cite:f28c-dwb-fw]] Champions of the next age trained at his health farm: Jack Dempsey before he fought Gene Tunney, Georges Carpentier before he fought Dempsey, and his fellow Cymro Jimmy Wilde before his fight with Pancho Villa.[[cite:f28c-harris-fw]]",
        "## A Reader of Ruskin",
        "He was a fighter who loved books, and it was said that he could recite nearly all of Ruskin’s works. In some 170 fights he was knocked out only once, and that was in sparring, in 1910, with Joe Beckett, who later became British heavyweight champion.[[cite:f28c-harris-fw]]",
        "Freddie Welsh died on 28 July 1927.[[cite:f28c-dwb-fw]] To Glyn Moses of the Welsh Ex-Professional Boxers Association there had been only five truly great boxers, and two of them were Welshmen, Freddie Welsh and Jimmy Wilde.[[cite:f28c-harris-fw]] The schoolboy athlete from the Bridge Inn at Pontypridd had boxed his way to the top of the world.",
    ],
    cy=[
        "## Y noson yn Olympia",
        "Yr ornest â Ritchie oedd digwyddiad y flwyddyn yng Nghymru. Ar 7 Gorffennaf 1914, diwrnod yr ornest, ysgrifennodd ‘Pendragon’ yn y Western Mail mai galar ac anobaith fyddai rhan y Cymry pe na bai Freddie Welsh yn cipio’r teitl y noson honno.[[cite:f28c-harris-fw]] Roedd tyrfa fawr, a channoedd lawer o Gymry yn eu plith, yn Olympia ar gyfer y pwyso am ddau o’r gloch, ac erbyn i’r ornest ddechrau roedd y gwylwyr, pedair mil ar ddeg llawn ohonynt, wedi eu pentyrru res ar res o gwmpas yr arena fawr.[[cite:f28c-harris-fw]]",
        "Dywedodd ‘Gentleman’ Jim Corbett, wrth ymyl y cylch, mai Welsh oedd yr unig focsiwr y gallai ei gamu i’r ochr gyflawni’r wyrth o fod mewn dau le ar unwaith.[[cite:f28c-harris-fw]]",
        "## Benny Leonard",
        "Fel pencampwr bocsiodd ymlaen yn America, yn aml mewn gornestau deg rownd heb ddyfarniad, lle rhoddai’r papurau newydd y farn. Yng ngwanwyn 1916, yn Madison Square Garden, o flaen mwy na naw mil o bobl, cafodd y Benny Leonard ifanc o Efrog Newydd y gorau arno ym marn y papurau. Yr haf hwnnw yn Washington Park, Brooklyn, cafodd Freddie ei ateb: trechodd Leonard o ran crefft ac ymladd, yn ei berfformiad gorau ers ennill y teitl, ac adroddodd y papurau ‘Welsh trims Leonard’.[[cite:f28c-harris-fw]]",
        "Cipiodd Leonard y teitl oddi arno o’r diwedd ar 28 Mai 1917, yn y Manhattan Casino yn Efrog Newydd, a daeth yr Americanwyr i gyfrif Leonard yn un o’r goreuon a fu erioed.[[cite:f28c-harris-fw]]",
        "## Y fferm iechyd",
        "Roedd Freddie wedi byw erioed yn ôl diwylliant corfforol Bernarr Macfadden, a gwnaeth hynny’n waith iddo ar ôl y cylch. Daeth yn gyfarwyddwr fferm iechyd yn Bayside, Long Island, ac yn brif gyfarwyddwr adran hyfforddiant corfforol Ysbyty Cyffredinol y Fyddin Walter Reed yn Washington.[[cite:f28c-dwb-fw]] Hyfforddodd pencampwyr yr oes nesaf ar ei fferm iechyd: Jack Dempsey cyn ymladd Gene Tunney, Georges Carpentier cyn ymladd Dempsey, a’i gyd-Gymro Jimmy Wilde cyn ei ornest â Pancho Villa.[[cite:f28c-harris-fw]]",
        "## Darllenydd Ruskin",
        "Roedd yn ymladdwr a garai lyfrau, a dywedid y gallai adrodd bron y cyfan o waith Ruskin. Mewn rhyw 170 o ornestau dim ond unwaith y’i bwriwyd allan, a hynny wrth ymarfer, yn 1910, gyda Joe Beckett, a ddaeth wedyn yn bencampwr pwysau trwm Prydain.[[cite:f28c-harris-fw]]",
        "Bu farw Freddie Welsh ar 28 Gorffennaf 1927.[[cite:f28c-dwb-fw]] I Glyn Moses o Gymdeithas Cyn-Focswyr Proffesiynol Cymru, dim ond pum bocsiwr gwirioneddol fawr a fu erioed, a dau ohonynt yn Gymry, Freddie Welsh a Jimmy Wilde.[[cite:f28c-harris-fw]] Roedd yr athletwr ysgol o’r Bridge Inn ym Mhontypridd wedi bocsio’i ffordd i ben y byd.",
    ],
)

ADD["battle:rorkes"] = dict(
    en=[
        "## The Column Comes Back",
        "The column had left behind it the field of Isandlwana, where the 24th Foot had lost 596 men that day.[[cite:b3l-pcw-pulleine]] A brass side drum of the 1st Battalion, recovered from that field by a British burial party, is kept as a reminder that no drummer survived the action.[[cite:b3l-pcw-drum]] Before first light on 23 January Lord Chelmsford’s column marched again, to recover the post on the river at all costs, and reached Rorke’s Drift at nine in the morning. When the men saw heavy smoke rising and Zulus moving away, they feared they had come too late once more. Then, to their intense relief, Chelmsford wrote, the waving of hats was seen from inside a hastily built entrenchment, and three hundred and seventy Zulu dead lay around the post.[[cite:f28c-24th-rorke]]",
        "## Two Young Officers",
        "Chelmsford gave the credit to the young men in command. Had it not been for the firm example and excellent behaviour of Lieutenants Chard and Bromhead, the Gazette reported him saying, the defence would not have been conducted with the intelligence and tenacity which so eminently characterized it.[[cite:f28c-24th-rorke]]",
        "Others of B Company were honoured too. Colour-Sergeant Bourne received a medal for distinguished service at Rorke’s Drift, and was later promoted to a commission as quartermaster of his battalion.[[cite:f28c-24th-rorke]]",
        "## The Colour and the Window",
        "The Queen’s Colour of the 1st Battalion, lost at Isandlwana, was found weeks later wedged among the stones of the Buffalo River and carried back to Rorke’s Drift, where the men of the 2nd Battalion turned out and gave a hearty cheer as it was brought in. On 28 July 1880 it was taken to Osborne, where Queen Victoria herself fixed a wreath of immortelles to its pole.[[cite:f28c-24th-rorke]]",
        "The regiment remembered its dead at home in Wales. On 13 April 1882 a memorial window, placed by the regiment in the ancient church of St John’s Priory, Brecon, was unveiled and dedicated by the Bishop of St David’s.[[cite:f28c-24th-rorke]]",
        "## Men of Harlech",
        "In 1964 the story reached the cinema in Zulu, which the Welsh actor Stanley Baker starred in and produced with Cy Endfield.[[cite:g56-bfi-baker]] In the film the singer Ivor Emanuel led the rendition of Men of Harlech,[[cite:g20-wo-grand]] and Cadw notes that, according to the film, the garrison at Rorke’s Drift even belted out the tune that is Wales’s other national anthem.[[cite:ha-cadw-more]]",
        "Whatever was sung that night, the men of the 24th, the regiment of Brecon, held their post until the dawn, and the story of B Company has been told with pride in Wales ever since.",
    ],
    cy=[
        "## Y golofn yn dychwelyd",
        "Roedd y golofn wedi gadael y tu ôl iddi faes Isandlwana, lle collodd y 24ain Catrawd Traed 596 o wŷr y diwrnod hwnnw.[[cite:b3l-pcw-pulleine]] Cedwir drwm ochr pres o’r Bataliwn 1af, a godwyd o’r maes hwnnw gan fintai gladdu Brydeinig, i gofio na oroesodd yr un drymiwr y frwydr.[[cite:b3l-pcw-drum]] Cyn iddi oleuo ar 23 Ionawr ymdeithiodd colofn yr Arglwydd Chelmsford eto, i adennill y post ar yr afon costied a gostiai, a chyrraedd Rorke’s Drift am naw y bore. Pan welodd y milwyr fwg trwchus yn codi a Zulus yn symud ymaith, ofnent eu bod wedi cyrraedd yn rhy hwyr unwaith eto. Yna, er mawr ryddhad iddynt, ysgrifennodd Chelmsford, gwelwyd hetiau’n chwifio o’r tu mewn i ffos amddiffyn a godwyd ar frys, a thri chant saith deg o Zulus yn gorwedd yn farw o amgylch y post.[[cite:f28c-24th-rorke]]",
        "## Dau swyddog ifanc",
        "Rhoddodd Chelmsford y clod i’r gwŷr ifanc a oedd yn arwain. Oni bai am esiampl gadarn ac ymddygiad rhagorol yr Is-gapteiniaid Chard a Bromhead, adroddodd y Gazette ef yn dweud, ni fyddai’r amddiffyn wedi ei gynnal gyda’r deallusrwydd a’r dyfalbarhad a’i nodweddai mor amlwg.[[cite:f28c-24th-rorke]]",
        "Anrhydeddwyd eraill o Gwmni B hefyd. Derbyniodd y Rhingyll Lliw Bourne fedal am wasanaeth nodedig yn Rorke’s Drift, ac fe’i dyrchafwyd wedyn yn swyddog, yn feistr cyflenwi ei fataliwn.[[cite:f28c-24th-rorke]]",
        "## Y lliw a’r ffenestr",
        "Cafwyd Lliw’r Frenhines y Bataliwn 1af, a gollwyd yn Isandlwana, wythnosau’n ddiweddarach wedi ei ddal rhwng cerrig afon Buffalo, a’i gario’n ôl i Rorke’s Drift, lle daeth gwŷr yr 2il Fataliwn allan a bloeddio’n galonnog wrth iddo gael ei ddwyn i mewn. Ar 28 Gorffennaf 1880 aethpwyd ag ef i Osborne, lle gosododd y Frenhines Victoria ei hun dorch o fythfywion ar ei bolyn.[[cite:f28c-24th-rorke]]",
        "Cofiodd y gatrawd ei meirw gartref yng Nghymru. Ar 13 Ebrill 1882 dadorchuddiwyd a chysegrwyd ffenestr goffa, a osodwyd gan y gatrawd yn eglwys hynafol Priordy Sant Ioan, Aberhonddu, gan Esgob Tyddewi.[[cite:f28c-24th-rorke]]",
        "## Gwŷr Harlech",
        "Yn 1964 cyrhaeddodd y stori’r sinema yn Zulu, ffilm y bu’r actor o Gymro Stanley Baker yn serennu ynddi ac yn ei chynhyrchu gyda Cy Endfield.[[cite:g56-bfi-baker]] Yn y ffilm arweiniodd y canwr Ivor Emanuel y canu ar Wŷr Harlech,[[cite:g20-wo-grand]] ac mae Cadw yn nodi, yn ôl y ffilm, i’r garsiwn yn Rorke’s Drift hyd yn oed ganu nerth eu pennau y dôn sy’n anthem genedlaethol arall i Gymru.[[cite:ha-cadw-more]]",
        "Beth bynnag a ganwyd y noson honno, daliodd gwŷr y 24ain, catrawd Aberhonddu, eu post hyd y wawr, ac adroddwyd stori Cwmni B gyda balchder yng Nghymru byth er hynny.",
    ],
)
