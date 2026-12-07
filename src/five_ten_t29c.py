"""Ten-minute top-ups, batch t29c (29 November 2026): the siege of Ynys Metcaut, Urien besieges Lindisfarne,
John Jones Seryddwr."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LL1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLBY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)",
         "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)")
_SK1 = "https://archive.org/details/fourancientbooks01skenuoft"
_SK2 = "https://archive.org/details/fourancientbooks02skenuoft"
_SKBY = ("W. F. Skene, The Four Ancient Books of Wales (Edinburgh, 1868)",
         "W. F. Skene, The Four Ancient Books of Wales (Caeredin, 1868)")
_ASCBY = ("The Anglo-Saxon Chronicle, translated by James Ingram (1823), Avalon Project, Yale Law School",
          "Y Cronicl Eingl-Sacsonaidd, cyfieithiad James Ingram (1823), Avalon Project, Ysgol y Gyfraith Yale")

# ---------------------------------------------------------------- sources: the siege
_c("t29c-hb", ("Historia Brittonum", "Historia Brittonum"),
   "Historia Brittonum, chapters 61–65, translated by J. A. Giles",
   ("Nennius, History of the Britons, Internet Medieval Sourcebook, Fordham University",
    "Nennius, Hanes y Brythoniaid, Internet Medieval Sourcebook, Prifysgol Fordham"),
   ("Ida son of Eoppa reigned twelve years and ‘united Dynguayth Guarth-Berneich’; Adda son of Ida reigned eight years, "
    "Ethelric four, Theodoric seven, Freothwulf six and Hussa seven; against Hussa fought four kings, Urien, Ryderthen, "
    "Guallauc and Morcant; Theodoric fought bravely with his sons against Urien; ‘sometimes the enemy and sometimes our "
    "countrymen were defeated’; Urien shut them up three days and three nights in the island of Metcaut, and was murdered "
    "on an expedition at the instance of Morcant; Eadfered Flesaurs reigned twelve years in Bernicia and twelve in Deira "
    "and gave his wife Bebba the town of Dynguoaroy, called from her Bebbanburg; Edwin seized Elmet and expelled Cerdic "
    "its king; in Egfrid’s time ‘the holy bishop Cuthbert died in the island of Medcaut’.",
    "Teyrnasodd Ida fab Eoppa ddeuddeng mlynedd ac uno Dynguayth Guarth-Berneich; teyrnasodd Adda fab Ida wyth mlynedd, "
    "Ethelric bedair, Theodoric saith, Freothwulf chwech a Hussa saith; yn erbyn Hussa ymladdodd pedwar brenin, Urien, "
    "Rhydderch, Gwallawg a Morgant; ymladdodd Theodoric yn ddewr gyda’i feibion yn erbyn Urien; weithiau’r gelyn ac "
    "weithiau ein cydwladwyr a orchfygid; caeodd Urien hwy dridiau a theirnos yn ynys Metcaut, a lladdwyd ef ar "
    "ymgyrch ar anogaeth Morgant; teyrnasodd Eadfered Flesaurs ddeuddeng mlynedd ym Mrynaich a deuddeng yn Deifr a rhoi "
    "i’w wraig Bebba dref Dynguoaroy, a elwir ar ei hôl yn Bebbanburg; cipiodd Edwin Elfed a gyrru allan Ceredig ei "
    "brenin; yn amser Egfrid bu farw’r esgob sanctaidd Cuthbert yn ynys Medcaut."),
   "https://sourcebooks.fordham.edu/basis/nennius-full.asp")

_c("t29c-lloyd-bern", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 162–166: the struggle of the Cymry and the English", _LLBY,
   ("Tradition ascribes to Ida the foundation of Bamborough, a coast castle between Berwick and Alnwick, long an important "
    "royal stronghold; his people called themselves Baernice, a name possibly derived from the Brigantes, transferred into "
    "Welsh as Byrneich and Bryneich; Theoderic son of Ida reigned 572 to 579, ‘against him Urien and his sons valiantly did "
    "battle’, and Hussa 585 to 592; in 592 Æthelfrith, whom Bede terms a very Saul, obtained the crown, and by the end of the "
    "century Bernicia had become ‘a most formidable power’; the Britons fought under local chieftains, among them Urien ap "
    "Cynfarch, Gwallog ap Llyenog, Morgan (ap Coleddog?) and Rhydderch ap Tudwal, with Llywarch Hen, Clydno Eiddin, Gwrgi, "
    "Peredur and Gwenddoleu; Adamnan’s Life of Columba calls Rhydderch a friend of the saint who ruled at the Rock of Clyde, "
    "Allt Glud, now Dumbarton; he sent a private message to Iona to ask whether he would fall by his enemies’ hands, and "
    "Columba answered that he would die in his own house on his couch of feathers; Rhydderch is one of the Three Generous "
    "Men of the Island of Britain with Nudd and Mordaf.",
    "Mae traddodiad yn priodoli i Ida sefydlu Bamborough, castell ar yr arfordir rhwng Berwick ac Alnwick, a fu’n hir yn "
    "gadarnle brenhinol pwysig; galwai ei bobl eu hunain yn Baernice, enw a ddaeth efallai o’r Brigantes, ac a drodd yn "
    "Gymraeg yn Byrneich a Bryneich; teyrnasodd Theoderic fab Ida o 572 i 579, a brwydrodd Urien a’i feibion yn ddewr yn ei "
    "erbyn, a Hussa o 585 i 592; yn 592 cafodd Æthelfrith, a eilw Beda yn Saul o ddyn, y goron, ac erbyn diwedd y ganrif "
    "roedd Brynaich yn rym aruthrol; ymladdai’r Brythoniaid dan arweinwyr lleol, yn eu plith Urien ap Cynfarch, Gwallog ap "
    "Llyenog, Morgan (ap Coleddog?) a Rhydderch ap Tudwal, gyda Llywarch Hen, Clydno Eiddin, Gwrgi, Peredur a Gwenddoleu; "
    "geilw Buchedd Columba gan Adamnán Rydderch yn gyfaill i’r sant a deyrnasai yng Nghraig Clud, Allt Glud, Dumbarton "
    "heddiw; anfonodd neges gudd i Iona i ofyn a fyddai’n syrthio i ddwylo ei elynion, ac atebodd Columba y byddai’n marw "
    "yn ei dŷ ei hun ar ei wely plu; mae Rhydderch yn un o Dri Hael Ynys Prydain gyda Nudd a Mordaf."),
   _LL1)

_c("t29c-asc-ida", ("Anglo-Saxon Chronicle", "Cronicl Eingl-Sacsonaidd"), "The Anglo-Saxon Chronicle, years 547 and 651", _ASCBY,
   ("547: ‘This year Ida began his reign; from whom first arose the royal kindred of the Northumbrians … Ida reigned twelve "
    "years. He built Bamburgh-Castle, which was first surrounded with a hedge, and afterwards with a wall.’ 651: King Oswin "
    "was slain on 20 August, and within twelve nights afterwards died Bishop Aidan, on 31 August.",
    "547: y flwyddyn hon dechreuodd Ida deyrnasu, ac ohono ef y cododd tylwyth brenhinol y Northumbriaid; teyrnasodd Ida "
    "ddeuddeng mlynedd, a chododd gastell Bamburgh, a amgylchynwyd yn gyntaf â gwrych ac wedyn â mur. 651: lladdwyd y "
    "brenin Oswin ar 20 Awst, ac o fewn deuddeng noson wedyn bu farw’r Esgob Aidan, ar 31 Awst."),
   "https://avalon.law.yale.edu/medieval/ang06.asp")

_c("t29c-asc793", ("Anglo-Saxon Chronicle", "Cronicl Eingl-Sacsonaidd"), "The Anglo-Saxon Chronicle, year 793", _ASCBY,
   ("793: dreadful fore-warnings came over the land of the Northumbrians, immense sheets of light, whirlwinds and fiery "
    "dragons; a great famine followed, and not long after ‘the harrowing inroads of heathen men made lamentable havoc in "
    "the church of God in Holy-island, by rapine and slaughter’.",
    "793: daeth rhybuddion arswydus dros wlad y Northumbriaid, llenni mawr o oleuni, corwyntoedd a dreigiau tanllyd; "
    "dilynodd newyn mawr, ac yn fuan wedyn gwnaeth cyrchoedd dynion paganaidd ddifrod dychrynllyd yn eglwys Dduw ar "
    "Ynys Sanctaidd, drwy ysbail a lladdfa."),
   "https://avalon.law.yale.edu/medieval/ang08.asp")

_c("t29c-bede3", ("Bede", "Beda"), "Ecclesiastical History of the English Nation, book III, chapters 3, 16 and 25",
   ("Bede, translated by L. C. Jane (1903), Internet Medieval Sourcebook, Fordham University",
    "Beda, cyfieithiad L. C. Jane (1903), Internet Medieval Sourcebook, Prifysgol Fordham"),
   ("King Oswald gave Bishop Aidan his see in the isle of Lindisfarne, which as the tide flows and ebbs twice a day is "
    "enclosed by the sea like an island and twice a day joined to the land; the bishop was not skilful in English, and the "
    "king, who had learned the language of the Scots in his long banishment, interpreted for him; Aidan was a monk of Hii "
    "(Iona); Penda’s Mercians tried to burn the royal city named after Queen Bebba, while Aidan was on the isle of Farne, "
    "nearly two miles from the city; Bishop Finan built a church on Lindisfarne, not of stone but of hewn oak, covered with "
    "reeds, later dedicated to St Peter by Archbishop Theodore, and Bishop Eadbert covered roof and walls with lead.",
    "Rhoddodd y brenin Oswald i’r Esgob Aidan ei esgobaeth ar ynys Lindisfarne, a gaeir gan y môr fel ynys wrth i’r llanw "
    "lifo a thrai ddwywaith y dydd ac a unir â’r tir ddwywaith y dydd; nid oedd yr esgob yn hyddysg yn Saesneg, a "
    "chyfieithai’r brenin, a ddysgodd iaith y Scotiaid yn ei alltudiaeth hir, drosto; mynach o Hii (Iona) oedd Aidan; "
    "ceisiodd Mersiaid Penda losgi’r ddinas frenhinol a enwyd ar ôl y frenhines Bebba, tra oedd Aidan ar ynys Farne, bron "
    "ddwy filltir o’r ddinas; cododd yr Esgob Finan eglwys ar Lindisfarne, nid o garreg ond o dderw nadd, wedi’i thoi â "
    "chorsennau, a gysegrwyd wedyn i Sant Pedr gan yr Archesgob Theodore, a gorchuddiodd yr Esgob Eadbert y to a’r muriau "
    "â phlwm."),
   "https://sourcebooks.fordham.edu/basis/bede-book3.asp")

_c("t29c-ncc-tides", ("Northumberland County Council", "Cyngor Sir Northumberland"), "Holy Island crossing times: important safety notes",
   ("Northumberland County Council", "Cyngor Sir Northumberland"),
   ("The times are for those using the Lindisfarne Causeway road to reach or return from Holy Island; they should be "
    "treated with caution, as local weather such as high wind can change them; always allow 30 minutes extra; there is "
    "also a marked walking route over the sands and mud, to which the times do not apply, to be used in daylight with "
    "someone who has local knowledge; ‘NEVER CROSS DURING A RISING TIDE’.",
    "Mae’r amserau ar gyfer y rhai sy’n defnyddio ffordd Sarn Lindisfarne i gyrraedd Ynys Sanctaidd neu i ddod yn ôl; "
    "dylid eu trin yn ofalus, gan y gall tywydd lleol fel gwynt cryf eu newid; dylid caniatáu 30 munud yn ychwanegol bob "
    "amser; mae hefyd lwybr cerdded wedi’i nodi dros y tywod a’r llaid, nad yw’r amserau’n berthnasol iddo, i’w ddefnyddio "
    "yng ngolau dydd gyda rhywun â gwybodaeth leol; peidiwch byth â chroesi pan fo’r llanw’n codi."),
   "https://holyislandcrossingtimes.northumberland.gov.uk")

_c("t29c-bl-gospels", ("British Library", "Y Llyfrgell Brydeinig"), "Gospel-book (‘Lindisfarne Gospels’), Cotton MS Nero D IV",
   ("British Library, Search Archives and Manuscripts", "Y Llyfrgell Brydeinig, Search Archives and Manuscripts"),
   ("Dated about 700; the tenth-century colophon names Eadfrith, bishop of Lindisfarne (died about 721/722), as the scribe; "
    "an interlinear gloss translating the gospels into Old English was added by Aldred, priest of Chester-le-Street, in "
    "the third quarter of the tenth century; made in England, probably at the monastery of Lindisfarne; held by Durham "
    "Cathedral Priory by the twelfth century; later owned by Robert Bowyer and the Cottons, and one of the foundation "
    "collections of the British Museum in 1753.",
    "Dyddiedig tua 700; mae’r colophon o’r ddegfed ganrif yn enwi Eadfrith, esgob Lindisfarne (bu farw tua 721/722), fel y "
    "copïydd; ychwanegwyd glos rhwng y llinellau yn cyfieithu’r efengylau i’r Hen Saesneg gan Aldred, offeiriad "
    "Chester-le-Street, yn nhrydydd chwarter y ddegfed ganrif; fe’i gwnaed yn Lloegr, ym mynachlog Lindisfarne mae’n "
    "debyg; roedd ym meddiant Priordy Eglwys Gadeiriol Durham erbyn y ddeuddegfed ganrif; wedyn yn eiddo i Robert Bowyer "
    "a’r teulu Cotton, ac yn un o gasgliadau sylfaen yr Amgueddfa Brydeinig yn 1753."),
   "https://searcharchives.bl.uk/catalog/040-001102725")

_c("t29c-nt-castle", ("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), "History of Lindisfarne Castle",
   ("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
   ("The castle was strategically vital in the Scottish wars of the mid-1500s and saw action in the Civil Wars and the "
    "1715 Jacobite Rebellion; it was garrisoned by the government from the 1550s until 1893; Edward Hudson of Country Life "
    "took the lease in 1901, and Edwin Lutyens renovated it, keeping the mostly Tudor masonry of the eastern façade; "
    "Gertrude Jekyll’s summer flower garden was planted in 1911.",
    "Roedd y castell yn hanfodol yn rhyfeloedd yr Alban yng nghanol yr 1500au a gwelodd ymladd yn y Rhyfeloedd Cartref a "
    "gwrthryfel y Jacobitiaid yn 1715; cadwai’r llywodraeth filwyr ynddo o’r 1550au hyd 1893; cymerodd Edward Hudson o "
    "Country Life y les yn 1901, ac adnewyddodd Edwin Lutyens ef, gan gadw gwaith maen Tuduraidd y wyneb dwyreiniol gan "
    "mwyaf; plannwyd gardd flodau haf Gertrude Jekyll yn 1911."),
   "https://www.nationaltrust.org.uk/visit/north-east/lindisfarne-castle/history-of-lindisfarne-castle")

# ---------------------------------------------------------------- sources: Urien and his poets
_c("t29c-skene-tal", ("Skene, Book of Taliesin", "Skene, Llyfr Taliesin"),
   "Poems of the Book of Taliesin to Urien and Owain, vol. I, pp. 343–344, 354 and 365–367, translated by Robert Williams", _SKBY,
   ("Skene had the poems of the Book of Taliesin translated by the Rev. Robert Williams of Rhydycroesau. ‘Urien of Reged, "
    "generous he is, and will be, And has been since Adam’, with ‘the most wide-spreading sword Among the thirteen kings of "
    "the North’; ‘A protector in Aeron’, ‘Like a wave that governs Llwyvenydd’; Gwenystrad: ‘The men of Catraeth arose with "
    "the dawn About the Guledig’, ‘like the wave loud roaring over the beach’, ‘In the pass of the ford I saw men "
    "gory-tinted’, ‘I saw a brow covered with rage on Urien, When he furiously attacked his foes at the white stone Of "
    "Galystem’; Argoed Llwyfain: ‘On the morning of Saturday there was a great battle’, Flamdwyn in four hosts against "
    "Godeu and Reged, from Argoed to Arvynyd; Flamdwyn asked for hostages; ‘Owain answered, Let the gashing appear, They "
    "will not give, they are not, they are not ready’; Urien: ‘Let us raise a banner above the mountain … And rush upon "
    "Flamdwyn in his army’; ‘The ravens were red from the warring of men’; the refrain ‘And until I fail in old age, In the "
    "sore necessity of death, May I not be smiling, If I praise not Urien’; the Death-song of Owain: ‘The soul of Owain son "
    "of Urien. May its Lord consider its need. The chief of Reged, the heavy sward conceals him’, ‘When Flamdwyn killed "
    "Owain, there was not one greater than he sleeping’, ‘like a pack (of wolves) pursuing sheep’, ‘he would give horses "
    "to those that asked’.",
    "Cafodd Skene gerddi Llyfr Taliesin wedi’u cyfieithu gan y Parch. Robert Williams, Rhydycroesau. Urien Rheged, hael "
    "yw, a fydd, a bu er Adda, a’r cleddyf lletaf ymhlith tri brenin ar ddeg y Gogledd; amddiffynnydd yn Aeron, fel ton "
    "sy’n llywodraethu Llwyfenydd; Gwen Ystrad: gwŷr Catraeth yn codi gyda’r wawr o amgylch y Gwledig, fel ton yn rhuo dros "
    "y traeth, gwŷr gwaedlyd ym mwlch y rhyd, ac Urien â’i ael yn llawn llid wrth ymosod ar ei elynion wrth Faen Gwyn "
    "Galystem; Argoed Llwyfain: brwydr fawr fore Sadwrn, Fflamddwyn mewn pedwar llu yn erbyn Goddau a Rheged, o Argoed hyd "
    "Arfynydd; gofynnodd Fflamddwyn am wystlon; atebodd Owain na roddent, nad oeddent yn barod; galwodd Urien am godi baner "
    "uwch y mynydd a rhuthro ar Fflamddwyn a’i lu; roedd y brain yn rhudd rhag rhyfel gwŷr; y cytgan na fyddai’r bardd yn "
    "gwenu hyd ei henaint ac angau oni folai Urien; Marwnad Owain: enaid Owain fab Urien, pennaeth Rheged dan y dywarchen "
    "drom; pan laddodd Fflamddwyn Owain nid oedd neb mwy nag ef yn cysgu; ymlidiai’r gelyn fel haid o fleiddiaid ar ôl "
    "defaid; rhoddai feirch i’r rhai a ofynnai."),
   _SK1)

_c("t29c-skene-pen", ("Skene, Red Book of Hergest", "Skene, Llyfr Coch Hergest"),
   "Red Book of Hergest XII, the englynion on Urien, vol. I, pp. 355–359, translated by D. Silvan Evans", _SKBY,
   ("Skene had the poems of the Red Book of Hergest translated by the Rev. D. Silvan Evans of Llanymawddwy. ‘A head I bear "
    "by my side, The head of Urien, the mild leader of his army — And on his white bosom the sable raven is perched’; ‘A "
    "head I bear from the bordering land of Penawg … Urien the eloquent, whose fame went far’; ‘A head I bear on my arm, "
    "He that overcame the land of Bryneich’; ‘The head, the most powerful pillar of Prydain’; ‘Woe to Reged from this "
    "day!’; ‘The delicate white corpse will be covered to-day, Under earth and stones: Woe my hand, that the father of "
    "Owain is slain!’; ‘Eurdyl will be joyless this night … In Aber Lleu has Urien been slain’; ‘That her brother should "
    "be slain at Aber lleu’.",
    "Cafodd Skene gerddi Llyfr Coch Hergest wedi’u cyfieithu gan y Parch. D. Silvan Evans, Llanymawddwy. Pen a borthaf "
    "wrth fy ystlys, pen Urien, llyw mwyn ei lu, a’r frân ddu ar ei fron wen; pen o fro Pennawg, Urien huawdl a’i glod yn "
    "mynd ymhell; pen un a orchfygodd dir Bryneich; pen prif bost Prydain; gwae Reged o heddiw; caiff y gelain feinwen ei "
    "chuddio heddiw dan bridd a meini, gwae fy llaw ladd tad Owain; bydd Eurdyl yn ddi-lawen heno, yn Aber Lleu y lladdwyd "
    "Urien; lladd ei brawd yn Aber Lleu."),
   _SK1)

_c("t29c-skene-cy", ("Skene, Welsh texts", "Skene, y testunau Cymraeg"),
   "The Book of Taliesin XXXV (vol. II, pp. 189–190) and Red Book of Hergest XII (vol. II, pp. 267–269), Welsh texts", _SKBY,
   ("The manuscript text of Gweith Argoet Llwyfein, ending ‘Ac yny vallwyf y hen, Ym dygyn agheu aghen, Ny bydif ym "
    "dyrwen, Na molwyf vryen’, with the line ‘Rudei vrein rac ryfel gwyr’; and of the englynion beginning ‘Penn a borthaf "
    "ar vyntu: Penn vryen llary llyw ei lu: Ac ar y vronn wenn vran du’, with ‘Gwae reget o hediw’ and ‘Y gelein veinwen a "
    "oloir hediw: A dan brid a mein: Gwae vy llaw llad tat owein’.",
    "Testun llawysgrif Gweith Argoet Llwyfein, sy’n diweddu ‘Ac yny vallwyf y hen, Ym dygyn agheu aghen, Ny bydif ym "
    "dyrwen, Na molwyf vryen’, gyda’r llinell ‘Rudei vrein rac ryfel gwyr’; a’r englynion sy’n dechrau ‘Penn a borthaf ar "
    "vyntu: Penn vryen llary llyw ei lu: Ac ar y vronn wenn vran du’, gyda ‘Gwae reget o hediw’ ac ‘Y gelein veinwen a "
    "oloir hediw: A dan brid a mein: Gwae vy llaw llad tat owein’."),
   _SK2)

_c("t29c-dwb-tal", ("DWB", "Y Bywgraffiadur"), "Taliesin (fl. 6th century), poet",
   ("Ifor Williams, Dictionary of Welsh Biography (1959)", "Ifor Williams, Y Bywgraffiadur Cymreig (1959)"),
   ("Taliesin sang in the second half of the sixth century; the Historia Brittonum places him at the time of the fighting "
    "against Ida and his sons; Urien Rheged ap Cynfarch led the Britons in this war, with Rhydderch Hen, Gwallawg and "
    "Morgant fighting with him against Hussa; the Book of Taliesin holds poetry addressed to Urien and his son Owain and a "
    "eulogy to Gwallawg ap Lleenawg; about a dozen poems may be early.",
    "Canai Taliesin yn ail hanner y chweched ganrif; mae Historia Brittonum yn ei osod yn amser yr ymladd yn erbyn Ida a’i "
    "feibion; Urien Rheged ap Cynfarch a arweiniai’r Brythoniaid yn y rhyfel hwn, gyda Rhydderch Hen, Gwallawg a Morgant "
    "yn ymladd gydag ef yn erbyn Hussa; mae Llyfr Taliesin yn cynnwys canu i Urien a’i fab Owain a moliant i Wallawg ap "
    "Lleenawg; efallai fod tua dwsin o’r cerddi yn gynnar."),
   "https://biography.wales/article/s-TALI-ESI-0575")

_c("t29c-dwb-llyw", ("DWB", "Y Bywgraffiadur"), "Llywarch Hen (fl. 6th century)",
   ("David Myrddin Lloyd, Dictionary of Welsh Biography (1959)", "David Myrddin Lloyd, Y Bywgraffiadur Cymreig (1959)"),
   ("Llywarch Hen, a sixth-century British prince and hero of a cycle of Welsh stories of the mid-ninth century, was on both "
    "sides a cousin of Urien of Rheged, who fought the sons of Ida; princes of Gwynedd and other provinces descended from "
    "him through Merfyn Frych and Rhodri Mawr; about the middle of the ninth century, in a time of adversity for Powys, a "
    "Powys story-teller composed the cycle about Llywarch and his sons; its englynion survive mainly in the Red Book of "
    "Hergest; later tradition made him a Powys poet buried at Llanfor; the entry rests on Ifor Williams, Canu Llywarch Hen (1935).",
    "Roedd Llywarch Hen, tywysog Brythonig o’r chweched ganrif ac arwr cylch o chwedlau Cymraeg o ganol y nawfed ganrif, "
    "yn gefnder o’r ddwy ochr i Urien Rheged, a ymladdodd yn erbyn meibion Ida; disgynnai tywysogion Gwynedd a "
    "thaleithiau eraill ohono drwy Ferfyn Frych a Rhodri Mawr; tua chanol y nawfed ganrif, mewn cyfnod o adfyd i Bowys, "
    "lluniodd cyfarwydd o Bowys y cylch am Lywarch a’i feibion; mae ei englynion ar gael yn bennaf yn Llyfr Coch Hergest; "
    "gwnaeth chwedl ef yn fardd o Bowys a gladdwyd yn Llanfor; seiliwyd y cofnod ar Ifor Williams, Canu Llywarch Hen (1935)."),
   "https://biography.wales/article/s-LLYW-HEN-0550")

# ---------------------------------------------------------------- sources: John Jones
_c("t29c-smiles", ("Smiles, Men of Invention", "Smiles, Men of Invention"),
   "Men of Invention and Industry, chapter ‘Astronomers and Students in Humble Life’, pp. 358–363",
   ("Samuel Smiles, Men of Invention and Industry (1884), Internet Archive", "Samuel Smiles, Men of Invention and Industry (1884), Internet Archive"),
   ("John Jones, born at Bryngwyn Bach in 1818, was sixty-five when Smiles met him; Owen Owen, a cousin of his mother said "
    "never to have had more than a quarter of a year’s schooling, kept a school at a chapel in Dwyran, where John went at "
    "seven for about a year; later a short time at an old preacher’s school at Brynsiencyn chapel, where he learned little, "
    "though the teacher once said he ran through his lesson ‘like a coach’; at about twelve his father died; he copied "
    "airs from music books on Sundays and evenings; he learned English by comparing a line of the English New Testament "
    "with the same line in the Welsh, ‘the Hamiltonian method, and the way in which I learned most languages’; Dr Dick’s "
    "The Solar System in the Welsh of Eleazar Roberts of Liverpool gave him ‘many a sublime thought’; he lodged at Fwn "
    "Deg; Mr Wyatt the steward raised his pay; he read Denison Olmstead’s The Mechanism of the Heavens, ‘a very "
    "understandable book’; reading of telescope-makers in the Mechanics’ Magazine he asked ‘Why should not I do the "
    "same?’, having ‘a willing mind and willing hands’; his first telescope, about twenty years before, was thirty-six "
    "inches long with a pasteboard tube, and showed Jupiter’s four satellites, the craters of the moon and some double "
    "stars, ‘a wonderful pleasure’; he sold it and got new glasses from Solomon of London, ‘always ready to trust me’; "
    "he sent his eight-and-three-sixteenths-inch disc to George Calver of Chelmsford to turn the spherical curve to a "
    "parabolic one and silver it, paying £5; mounted in a timber tube of ten feet focus it had ‘good defining power’; he "
    "compared his six-inch reflector with a four-and-a-quarter-inch refractor through his window at powers of 100 and "
    "140 and could not say which was best, but thought the reflector would take more power on a clear night; ‘I believe "
    "it will reward my labor in the end’; poems ‘The Comet’ and the epigram ‘To a Quondam Tailor, now a Slate-teller’, "
    "translated by W. Cadwalladr Davies.",
    "Roedd John Jones, a aned ym Mryngwyn Bach yn 1818, yn bump a thrigain oed pan gyfarfu Smiles ag ef; cadwai Owen Owen, "
    "cefnder i’w fam y dywedid na chafodd fwy na chwarter blwyddyn o ysgol ei hun, ysgol mewn capel yn Nwyran, lle’r aeth "
    "John yn saith oed am ryw flwyddyn; wedyn am ychydig i ysgol hen bregethwr yng nghapel Brynsiencyn, lle dysgodd "
    "ychydig, er i’r athro ddweud unwaith ei fod yn mynd drwy ei wers fel coets; tua deuddeg oed bu farw ei dad; copïai "
    "alawon o lyfrau cerddoriaeth ar y Sul a gyda’r nos; dysgodd Saesneg drwy gymharu llinell o’r Testament Newydd Saesneg "
    "â’r un llinell yn y Gymraeg, y dull Hamiltonaidd, a’r ffordd y dysgodd y rhan fwyaf o ieithoedd; rhoddodd Cysawd yr "
    "Haul Dr Dick yng Nghymraeg Eleazar Roberts o Lerpwl lawer meddwl aruchel iddo; lletyai yn Fwn Deg; codai Mr Wyatt y "
    "stiward ei gyflog; darllenodd The Mechanism of the Heavens gan Denison Olmstead, llyfr dealladwy iawn; wrth ddarllen "
    "am wneuthurwyr telesgopau yn y Mechanics’ Magazine gofynnodd pam na allai yntau wneud yr un fath, ag ewyllys barod a "
    "dwylo parod; roedd ei delesgop cyntaf, ryw ugain mlynedd ynghynt, yn un fodfedd ar bymtheg ar hugain o hyd â thiwb "
    "cardbord, a dangosai bedair lloeren Iau, crateri’r lleuad a rhai sêr dwbl, pleser rhyfeddol; gwerthodd ef a chael "
    "gwydrau newydd gan Solomon o Lundain, a oedd bob amser yn barod i’w drystio; anfonodd ei ddisg wyth modfedd a "
    "thair rhan o un ar bymtheg i George Calver o Chelmsford i droi’r gromlin sfferig yn un barabolig a’i arianu, am £5; "
    "wedi’i osod mewn tiwb pren â ffocws deg troedfedd roedd ganddo allu diffinio da; cymharodd ei adlewyrchydd chwe "
    "modfedd â phlygydd pedair modfedd a chwarter drwy ei ffenestr ar chwyddiadau 100 a 140 ac ni allai ddweud pa un "
    "oedd orau, ond tybiai y cymerai’r adlewyrchydd fwy o chwyddiad ar noson glir; credai y byddai’n talu ei lafur yn y "
    "diwedd; y cerddi ‘The Comet’ a’r epigram ‘To a Quondam Tailor, now a Slate-teller’, a gyfieithwyd gan W. Cadwaladr "
    "Davies."),
   "https://archive.org/details/menofinventionin00smil")

_c("t29c-dwb-eleazar", ("DWB", "Y Bywgraffiadur"), "Roberts, Eleazar (1825–1912), musician",
   ("Robert David Griffith, Dictionary of Welsh Biography (1959)", "Robert David Griffith, Y Bywgraffiadur Cymreig (1959)"),
   ("Born at Pwllheli on 15 January 1825, his family moving to Liverpool when he was two months old; he worked in the "
    "Liverpool magistrates’ clerk’s office from 1853; he translated into Welsh the two volumes of Dr Dick’s The Solar "
    "System and lectured on astronomy in various parts of Wales; a pioneer of the Tonic Sol-fa system in Wales; died 6 "
    "April 1912, buried at Anfield.",
    "Ganed ym Mhwllheli ar 15 Ionawr 1825, a symudodd ei deulu i Lerpwl pan oedd yn ddeufis oed; gweithiai yn swyddfa "
    "clerc ynadon Lerpwl o 1853; cyfieithodd i’r Gymraeg ddwy gyfrol The Solar System Dr Dick a darlithiodd ar seryddiaeth "
    "mewn sawl rhan o Gymru; arloeswr y Tonic Sol-ffa yng Nghymru; bu farw 6 Ebrill 1912, a’i gladdu yn Anfield."),
   "https://biography.wales/article/s-ROBE-ELE-1825")

_c("t29c-dwb-cadw", ("DWB", "Y Bywgraffiadur"), "Davies, William Cadwaladr (1849–1905), educationist",
   ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   ("Born at Bangor on 2 May 1849; editor of Cronicl Cymru at about twenty; manager of a Bangor bank branch from 1876; he "
    "played a major part in the 1883 appeal that raised over £30,000 for the University College of North Wales, and "
    "became its secretary and registrar when it opened in 1884, serving about eight years; a bronze bust of him by "
    "Goscombe John (1902) stands in the college; died at Worthing on 25 November 1905.",
    "Ganed ym Mangor ar 2 Mai 1849; golygydd Cronicl Cymru tua ugain oed; rheolwr cangen banc ym Mangor o 1876; bu ganddo "
    "ran fawr yn apêl 1883 a gododd dros £30,000 i Goleg Prifysgol Gogledd Cymru, a daeth yn ysgrifennydd a chofrestrydd "
    "iddo pan agorodd yn 1884, am ryw wyth mlynedd; mae penddelw efydd ohono gan Goscombe John (1902) yn y coleg; bu farw "
    "yn Worthing ar 25 Tachwedd 1905."),
   "https://biography.wales/article/s-DAVI-CAD-1849")

_c("t29c-oasi-calver", ("Orwell Astronomical Society", "Orwell Astronomical Society"), "George Calver (1834–1927)",
   ("Orwell Astronomical Society (Ipswich), history pages", "Orwell Astronomical Society (Ipswich), tudalennau hanes"),
   ("Calver, ‘Master Mirror Maker of the late Victorian and Edwardian era’, was born at Walpole near Halesworth in July "
    "1834, the son of farm labourers, and was apprenticed to a shoemaker; his interest was fired by the Rev. Matthews, "
    "whose reflector had a mirror by G. H. With of Hereford, a pioneer of silver-on-glass mirrors, which were rapidly "
    "gaining popularity over speculum mirrors of copper and tin; by 1871 his mirrors were being noticed and he moved to "
    "Widford, just outside Chelmsford; he used machinery for grinding and polishing but always finished the figuring by "
    "hand, and insisted on final tests on night-time stars; most of his mirrors were from 5 to 8 inches.",
    "Ganed Calver, prif wneuthurwr drychau oes Fictoria ddiweddar ac oes Edward, yn Walpole ger Halesworth ym mis "
    "Gorffennaf 1834, yn fab i weision fferm, a’i brentisio i grydd; taniwyd ei ddiddordeb gan y Parch. Matthews, a "
    "chanddo adlewyrchydd â drych gan G. H. With o Henffordd, arloeswr drychau arian-ar-wydr, a oedd yn prysur ennill tir "
    "ar ddrychau speculum o gopr a thun; erbyn 1871 roedd sylw ar ei ddrychau a symudodd i Widford, ychydig y tu allan i "
    "Chelmsford; defnyddiai beiriannau i lifanu a chaboli ond gorffennai’r ffigur â’i law ei hun bob amser, a mynnai brofi "
    "ar sêr y nos yn olaf; roedd y rhan fwyaf o’i ddrychau rhwng 5 ac 8 modfedd."),
   "https://oasi.org.uk/History/Calver/Calver.php")


# ================================================================ 1. the battle page: place, campaign, kings, island
ADD["battle:metcaut"] = dict(
    en=[
        "## Ida’s Fortress on the Rock",
        "To see why the kings of the North drove so hard toward that stretch of coast, I begin with the enemy they were "
        "fighting. The Anglo-Saxon Chronicle puts the start of Bernicia in AD 547: ‘This year Ida began his reign; from whom "
        "first arose the royal kindred of the Northumbrians.’ It says that he reigned twelve years and built Bamburgh, "
        "‘which was first surrounded with a hedge, and afterwards with a wall.’[[cite:t29c-asc-ida]] J. E. Lloyd calls "
        "Bamburgh a coast castle between Berwick and Alnwick which long remained an important royal stronghold, and the "
        "centre of Ida’s power.[[cite:t29c-lloyd-bern]]",
        "The Britons had their own name for the rock. The Historia Brittonum says that a later king of Bernicia gave his "
        "wife Bebba ‘the town of Dynguoaroy, which from her is called Bebbanburg’, and that Ida had ‘united Dynguayth "
        "Guarth-Berneich’, joining the old British fortress to his new kingdom.[[cite:t29c-hb]] Bede too knew the royal "
        "city as the place named after Queen Bebba, and he tells how the island of Farne lay nearly two miles out from it "
        "across the water.[[cite:t29c-bede3]]",
        "Even the kingdom’s name may have been British before it was English. Lloyd writes that Ida’s people called "
        "themselves Baernice, a name possibly taken from the Brigantes who once held that country, and that it passed into "
        "Welsh as Byrneich and Bryneich.[[cite:t29c-lloyd-bern]] So when the poets of the Cymry sang of Bryneich, they were "
        "naming a land their own forefathers had known, held now by newcomers on a sea-girt rock only a few miles down the "
        "coast from Lindisfarne. A British army on that shore was striking at the very heart of the Bernician kingdom.",
        "## The Sons of Ida",
        "The war on that coast was not won or lost in one summer. The Historia gives the kings of Bernicia one after another "
        "after Ida: Adda his son for eight years, Ethelric for four, Theodoric for seven, Freothwulf for six, and then Hussa "
        "for seven.[[cite:t29c-hb]] Working from that list, Lloyd places Theodoric between AD 572 and 579 and Hussa between "
        "AD 585 and 592, and he notes that the old tract names British leaders against two of them: Theodoric, of whom it "
        "says ‘against him Urien and his sons valiantly did battle’, and Hussa, against whom the four kings "
        "fought.[[cite:t29c-lloyd-bern]]",
        "That means Urien was in the field against the house of Ida for something like twenty years. The Historia is honest "
        "about how it went: ‘sometimes the enemy and sometimes our countrymen were defeated’.[[cite:t29c-hb]] Lloyd thought "
        "the Britons of those years were much divided and fought under the leadership of local chieftains, with no single "
        "great ruler over them all, and that the struggle with Bernicia was what first made them call themselves Cymry, "
        "fellow-countrymen.[[cite:t29c-lloyd-bern]] The siege of Metcaut was the moment when those chieftains stood "
        "together, and it shows what the Men of the North could do when they did.",
        "After Hussa the tide turned. In AD 592, Lloyd writes, a grandson of Ida, Æthelfrith, took the crown, a man whom "
        "Bede called a very Saul for plundering his enemies, and by the end of the century Bernicia had grown, out of small "
        "beginnings, into ‘a most formidable power’.[[cite:t29c-lloyd-bern]] The three days and nights on Lindisfarne were "
        "the last time the kings of the Britons had the sons of Ida penned against the sea.",
        "## Kings from the Clyde to Elmet",
        "The four kings who came to that shore had travelled far to stand together. Lloyd gives their names in full: Urien "
        "ap Cynfarch, Gwallog ap Llyenog, Morgan, perhaps son of Coleddog, and Rhydderch ap Tudwal. He names others of the "
        "Men of the North of the same age, Llywarch Hen, Clydno Eiddin, Gwrgi and his brother Peredur, and Gwenddoleu ap "
        "Ceidio, and holds that they seem to be real historical people.[[cite:t29c-lloyd-bern]]",
        "Rhydderch is the one whose life is best recorded outside Welsh tradition. Adomnán, writing his Life of Columba at "
        "the end of the seventh century, calls him a friend of that saint, ruling at the Rock of Clyde, Allt Glud, now "
        "Dumbarton. Rhydderch had many enemies, Lloyd writes from Adomnán, and once sent a private message to Iona to ask "
        "whether he would fall by their hands; Columba answered that he would die in his own house, on his couch of "
        "feathers, and Adomnán says it came true. The Triads count him one of the Three Generous Men of the Island of "
        "Britain, with Nudd and Mordaf, which is why later ages called him Rhydderch Hael.[[cite:t29c-lloyd-bern]]",
        "Gwallog came from the south of the line, from Elmet around Leeds. His kingdom outlived the siege by a generation: "
        "the Historia records that Edwin of Northumbria ‘seized on Elmete, and expelled Cerdic, its king’.[[cite:t29c-hb]] "
        "Taliesin sang for Gwallog as well as for Urien; the Book of Taliesin holds a praise poem to Gwallawg ap Lleenawg "
        "beside its poems to Urien and Owain.[[cite:t29c-dwb-tal]] Put on a map, the four kingdoms ran from the Clyde to "
        "the Pennines: the whole of the British North marching to one island on the Bernician coast.",
        "## Twice a Day an Island",
        "The place they chose to pen the enemy is still ruled by the sea, as it was then. Bede wrote that Lindisfarne, ‘as "
        "the tide flows and ebbs twice a day, is enclosed by the waves of the sea like an island; and again, twice in the "
        "day, when the shore is left dry, becomes contiguous to the land.’[[cite:t29c-bede3]] Those who go there today "
        "cross by a causeway road, and Northumberland County Council publishes safe crossing times for it. It warns that "
        "they should be treated with caution, since local weather such as a high wind can change them, and that 30 minutes "
        "should always be added to them.[[cite:t29c-ncc-tides]]",
        "There is also an older way across, a marked walking route over the sands and mud, which the council says should "
        "be walked only in daylight and with someone who has local knowledge, because its times are not the causeway’s. Its "
        "warning is printed in capitals: ‘NEVER CROSS DURING A RISING TIDE’.[[cite:t29c-ncc-tides]] That is the strength of "
        "the place as a trap. An army on the shore near Aber Lleu had only to watch the sands. While the tide was in, the "
        "Bernicians on the island could not come off; when it went out, they could come off only over open sand toward the "
        "spears waiting for them, and with the sea coming back behind them.",
        "This is how I read the Historia’s three days and three nights: six tides, each one closing the island again, "
        "with the kings of the Cymry holding the mainland. The Irish chronicler of Tigernach knew the island as Inis "
        "Metgoit, and the Historia itself uses the British name again when it records, a century later, that Cuthbert "
        "‘died in the island of Medcaut’.[[cite:t29c-hb]] For the Britons it stayed Urien’s island, the place where the "
        "sea had fought on their side.",
        "## Aidan’s Island",
        "Within two generations of the siege, the island where the Angles had been penned became the cradle of their "
        "Christian faith. Bede writes that when Aidan came from Iona, King Oswald gave him his see in the isle of "
        "Lindisfarne, as he desired, and he places this in AD 635. Aidan was not skilled in English, so "
        "the king himself, who had learned the language of the Scots in his long exile, interpreted for him to his "
        "nobles.[[cite:t29c-bede3]] The Chronicle records that Aidan died on 31 August AD 651, within twelve nights of the "
        "killing of King Oswin.[[cite:t29c-asc-ida]]",
        "The first church on the island was not of stone. Bede says that Aidan’s successor Finan built a church on "
        "Lindisfarne, ‘not of stone, but of hewn oak’, roofed with reeds, after the manner of the Scots; Archbishop Theodore "
        "later dedicated it to St Peter, and Bishop Eadbert took off the thatch and covered both roof and walls with plates "
        "of lead.[[cite:t29c-bede3]] Bede also tells how Penda’s Mercians tried to burn the royal city of Bamburgh while "
        "Aidan was praying on Farne, nearly two miles away, so that the same few miles of coast that saw Urien’s war saw "
        "the wars of the next age too.[[cite:t29c-bede3]]",
        "It was there that the most famous book of that northern church was made. The British Library dates the Lindisfarne "
        "Gospels to about AD 700, made probably in the monastery of Lindisfarne; a note added in the tenth century names "
        "Eadfrith, bishop of Lindisfarne, as its scribe, and Aldred, priest of Chester-le-Street, wrote an Old English "
        "translation between its lines.[[cite:t29c-bl-gospels]] By the twelfth century the book was at Durham; after "
        "passing through the hands of the Cotton family, it became one of the founding collections of the British Museum "
        "in 1753.[[cite:t29c-bl-gospels]]",
        "## Raiders and a Castle",
        "The sea that had served the Britons brought a new enemy to the island two centuries later. The Anglo-Saxon "
        "Chronicle says that in AD 793 dreadful forewarnings came over Northumbria, sheets of light rushing through the air, "
        "whirlwinds and fiery dragons, followed by a great famine, and then ‘the harrowing inroads of heathen men made "
        "lamentable havoc in the church of God in Holy-island, by rapine and slaughter.’[[cite:t29c-asc793]] Already the "
        "Chronicle calls the place Holy-island, the name it still carries beside Lindisfarne today.",
        "The island’s soldiers came back with the Tudors. The National Trust, which now cares for Lindisfarne Castle on its "
        "crag, writes that it was strategically vital in the Scottish wars of the mid-1500s, and that it saw action again in "
        "the Civil Wars and in the Jacobite rising of 1715; the government kept a garrison in it from the 1550s until "
        "1893.[[cite:t29c-nt-castle]] In 1901 Edward Hudson, of the magazine Country Life, took the lease, and the architect "
        "Edwin Lutyens remade the fort as a house, keeping the mostly Tudor masonry of its eastern face; Gertrude Jekyll’s "
        "summer flower garden, planted in 1911, is still tended to her plan.[[cite:t29c-nt-castle]]",
        "So the little tidal island has carried many names and many histories: a stronghold of the English, a home of "
        "saints, a target of raiders and a castle of the Tudors. But its oldest written history is the one the Cymry kept, "
        "in the Historia Brittonum and in the poems of the Red Book of Hergest: that once, for three days and three nights, "
        "it was the prison of the sons of Ida, and that the Men of the North stood on its shore under Urien of "
        "Rheged.[[cite:t29c-hb]]",
    ],
    cy=[
        "## Caer Ida ar y Graig",
        "I weld pam y gyrrodd brenhinoedd y Gogledd mor galed tua’r rhan honno o’r arfordir, dechreuaf gyda’r gelyn yr "
        "oeddent yn ei ymladd. Mae’r Cronicl Eingl-Sacsonaidd yn gosod dechrau Brynaich yn 547 OC: y flwyddyn honno "
        "dechreuodd Ida deyrnasu, ac ohono ef y cododd tylwyth brenhinol y Northumbriaid. Dywed iddo deyrnasu ddeuddeng "
        "mlynedd a chodi Bamburgh, a amgylchynwyd yn gyntaf â gwrych ac wedyn â mur.[[cite:t29c-asc-ida]] Geilw J. E. Lloyd "
        "Bamburgh yn gastell ar yr arfordir rhwng Berwick ac Alnwick a fu’n hir yn gadarnle brenhinol pwysig, a chanolfan "
        "grym Ida.[[cite:t29c-lloyd-bern]]",
        "Roedd gan y Brythoniaid eu henw eu hunain ar y graig. Dywed Historia Brittonum i un o frenhinoedd diweddarach "
        "Brynaich roi i’w wraig Bebba ‘dref Dynguoaroy, a elwir ar ei hôl yn Bebbanburg’, ac i Ida uno Dynguayth "
        "Guarth-Berneich, gan gydio’r hen gaer Frythonig wrth ei deyrnas newydd.[[cite:t29c-hb]] Roedd Beda hefyd yn "
        "adnabod y ddinas frenhinol fel y lle a enwyd ar ôl y frenhines Bebba, a dywed fod ynys Farne bron ddwy filltir "
        "allan ohoni dros y dŵr.[[cite:t29c-bede3]]",
        "Efallai fod hyd yn oed enw’r deyrnas yn Frythonig cyn bod yn Saesneg. Ysgrifenna Lloyd fod pobl Ida yn galw eu "
        "hunain yn Baernice, enw a gymerwyd efallai o’r Brigantes a fu gynt yn dal y wlad honno, ac a ddaeth i’r Gymraeg yn "
        "Byrneich a Bryneich.[[cite:t29c-lloyd-bern]] Felly pan ganai beirdd y Cymry am Fryneich, roeddent yn enwi gwlad a "
        "adwaenai eu cyndeidiau eu hunain, a ddelid bellach gan ddyfodiaid ar graig ger y môr ychydig filltiroedd i lawr yr "
        "arfordir o Lindisfarne. Roedd byddin Frythonig ar y traeth hwnnw yn taro at galon teyrnas Brynaich.",
        "## Meibion Ida",
        "Nid mewn un haf yr enillwyd nac y collwyd y rhyfel ar yr arfordir hwnnw. Rhydd yr Historia frenhinoedd Brynaich y "
        "naill ar ôl y llall wedi Ida: Adda ei fab am wyth mlynedd, Ethelric am bedair, Theodoric am saith, Freothwulf am "
        "chwech, ac yna Hussa am saith.[[cite:t29c-hb]] O’r rhestr honno mae Lloyd yn gosod Theodoric rhwng 572 a 579 OC a "
        "Hussa rhwng 585 a 592 OC, a nododd fod yr hen draethawd yn enwi arweinwyr Brythonig yn erbyn dau ohonynt: "
        "Theodoric, y dywed amdano i Urien a’i feibion frwydro’n ddewr yn ei erbyn, a Hussa, yr ymladdodd y pedwar brenin "
        "yn ei erbyn.[[cite:t29c-lloyd-bern]]",
        "Golyga hynny fod Urien yn y maes yn erbyn tŷ Ida am ryw ugain mlynedd. Mae’r Historia yn onest am y modd yr aeth "
        "pethau: weithiau’r gelyn ac weithiau ein cydwladwyr a orchfygid.[[cite:t29c-hb]] Credai Lloyd fod Brythoniaid y "
        "blynyddoedd hynny yn rhanedig iawn ac yn ymladd dan arweinwyr lleol, heb un rheolwr mawr drostynt i gyd, ac mai’r "
        "frwydr â Brynaich a barodd iddynt alw eu hunain yn Gymry, cyd-wladwyr, am y tro cyntaf.[[cite:t29c-lloyd-bern]] "
        "Gwarchae Metcaut oedd yr awr pan safodd yr arweinwyr hynny gyda’i gilydd, ac mae’n dangos beth allai Gwŷr y "
        "Gogledd ei wneud pan wnaent hynny.",
        "Wedi Hussa trodd y llanw. Yn 592 OC, ysgrifenna Lloyd, cymerodd ŵyr i Ida, Æthelfrith, y goron, gŵr a alwodd Beda yn "
        "Saul o ddyn am ysbeilio ei elynion, ac erbyn diwedd y ganrif roedd Brynaich wedi tyfu, o ddechreuadau bychain, yn "
        "rym aruthrol.[[cite:t29c-lloyd-bern]] Y tridiau a’r teirnos ar Lindisfarne oedd y tro olaf i frenhinoedd y "
        "Brythoniaid gau meibion Ida yn erbyn y môr.",
        "## Brenhinoedd o Glud i Elfed",
        "Roedd y pedwar brenin a ddaeth i’r traeth hwnnw wedi teithio ymhell i sefyll gyda’i gilydd. Rhydd Lloyd eu henwau "
        "yn llawn: Urien ap Cynfarch, Gwallog ap Llyenog, Morgan, mab Coleddog efallai, a Rhydderch ap Tudwal. Enwa eraill o "
        "Wŷr y Gogledd o’r un oes, Llywarch Hen, Clydno Eiddin, Gwrgi a’i frawd Peredur, a Gwenddoleu ap Ceidio, a deil eu "
        "bod yn bobl hanesyddol go iawn yn ôl pob golwg.[[cite:t29c-lloyd-bern]]",
        "Rhydderch yw’r un y cofnodwyd ei fywyd orau y tu allan i draddodiad Cymru. Wrth ysgrifennu Buchedd Columba ar "
        "ddiwedd y seithfed ganrif, geilw Adomnán ef yn gyfaill i’r sant hwnnw, yn teyrnasu yng Nghraig Clud, Allt Glud, "
        "Dumbarton heddiw. Roedd gan Rydderch lawer o elynion, ysgrifenna Lloyd o Adomnán, ac unwaith anfonodd neges gudd i "
        "Iona i ofyn a fyddai’n syrthio i’w dwylo; atebodd Columba y byddai’n marw yn ei dŷ ei hun, ar ei wely plu, a dywed "
        "Adomnán i hynny ddigwydd. Mae’r Trioedd yn ei gyfrif yn un o Dri Hael Ynys Prydain, gyda Nudd a Mordaf, a dyna pam "
        "y galwodd oesoedd diweddarach ef yn Rhydderch Hael.[[cite:t29c-lloyd-bern]]",
        "O dde’r rhes y daeth Gwallog, o Elfed o amgylch Leeds. Goroesodd ei deyrnas y gwarchae am genhedlaeth: cofnoda’r "
        "Historia i Edwin o Northumbria gipio Elfed a gyrru allan Ceredig ei brenin.[[cite:t29c-hb]] Canodd Taliesin i "
        "Wallog yn ogystal ag i Urien; mae Llyfr Taliesin yn cynnwys cerdd fawl i Wallawg ap Lleenawg ochr yn ochr â’i "
        "gerddi i Urien ac Owain.[[cite:t29c-dwb-tal]] Ar fap, ymestynnai’r pedair teyrnas o Glud i’r Pennines: holl "
        "Ogledd y Brythoniaid yn gorymdeithio at un ynys ar arfordir Brynaich.",
        "## Ynys Ddwywaith y Dydd",
        "Mae’r môr yn dal i reoli’r lle a ddewiswyd i gau’r gelyn ynddo, fel y gwnâi bryd hynny. Ysgrifennodd Beda fod "
        "Lindisfarne, wrth i’r llanw lifo a thrai ddwywaith y dydd, yn cael ei chau gan donnau’r môr fel ynys, ac eto, "
        "ddwywaith y dydd, pan adewir y traeth yn sych, yn cyffwrdd â’r tir.[[cite:t29c-bede3]] Mae’r rhai sy’n mynd yno "
        "heddiw yn croesi ar hyd ffordd sarn, ac mae Cyngor Sir Northumberland yn cyhoeddi amserau croesi diogel ar ei "
        "chyfer. Rhybuddia y dylid eu trin yn ofalus, gan y gall tywydd lleol fel gwynt cryf eu newid, ac y dylid ychwanegu "
        "30 munud atynt bob amser.[[cite:t29c-ncc-tides]]",
        "Mae hefyd ffordd hŷn drosodd, llwybr cerdded wedi’i nodi dros y tywod a’r llaid, y dywed y cyngor na ddylid ei "
        "gerdded ond yng ngolau dydd a chyda rhywun â gwybodaeth leol, am nad amserau’r sarn yw ei amserau ef. Argreffir ei "
        "rybudd mewn priflythrennau: peidiwch byth â chroesi pan fo’r llanw’n codi.[[cite:t29c-ncc-tides]] Dyna gryfder y "
        "lle fel magl. Nid oedd raid i fyddin ar y lan ger Aber Lleu ond gwylio’r tywod. Tra oedd y llanw i mewn, ni allai "
        "gwŷr Brynaich ar yr ynys ddod oddi arni; pan âi allan, ni allent ddod ond dros dywod agored tua’r gwaywffyn a oedd "
        "yn aros amdanynt, a’r môr yn dod yn ôl y tu ôl iddynt.",
        "Felly y darllenaf dridiau a theirnos yr Historia: chwe llanw, pob un yn cau’r ynys eto, a brenhinoedd y Cymry yn "
        "dal y tir mawr. Adwaenai croniclwr Gwyddelig Tigernach yr ynys fel Inis Metgoit, ac mae’r Historia ei hun yn "
        "defnyddio’r enw Brythonig eto pan gofnoda, ganrif yn ddiweddarach, i Cuthbert farw yn ynys "
        "Medcaut.[[cite:t29c-hb]] I’r Brythoniaid arhosodd yn ynys Urien, y lle yr ymladdodd y môr o’u plaid.",
        "## Ynys Aidan",
        "O fewn dwy genhedlaeth i’r gwarchae, daeth yr ynys lle caewyd yr Eingl yn grud eu ffydd Gristnogol. Dywed Beda, "
        "pan ddaeth Aidan o Iona, i’r brenin Oswald roi iddo ei esgobaeth ar ynys Lindisfarne, fel y dymunai, ac mae’n "
        "gosod hyn yn 635 OC. Nid oedd Aidan yn hyddysg yn Saesneg, felly cyfieithai’r brenin ei hun, a "
        "ddysgodd iaith y Scotiaid yn ei alltudiaeth hir, drosto i’w uchelwyr.[[cite:t29c-bede3]] Cofnoda’r Cronicl i "
        "Aidan farw ar 31 Awst 651 OC, o fewn deuddeng noson i ladd y brenin Oswin.[[cite:t29c-asc-ida]]",
        "Nid o garreg yr oedd yr eglwys gyntaf ar yr ynys. Dywed Beda i Finan, olynydd Aidan, godi eglwys ar Lindisfarne, "
        "nid o garreg ond o dderw nadd, wedi’i thoi â chorsennau yn null y Scotiaid; cysegrodd yr Archesgob Theodore hi "
        "wedyn i Sant Pedr, a thynnodd yr Esgob Eadbert y to gwellt a gorchuddio’r to a’r muriau â phlatiau "
        "plwm.[[cite:t29c-bede3]] Adrodda Beda hefyd fel y ceisiodd Mersiaid Penda losgi dinas frenhinol Bamburgh tra oedd "
        "Aidan yn gweddïo ar Farne, bron ddwy filltir i ffwrdd, fel bod yr un ychydig filltiroedd o arfordir a welodd "
        "ryfel Urien yn gweld rhyfeloedd yr oes nesaf hefyd.[[cite:t29c-bede3]]",
        "Yno y gwnaed llyfr enwocaf yr eglwys ogleddol honno. Dyddia’r Llyfrgell Brydeinig Efengylau Lindisfarne i tua 700 "
        "OC, wedi’u gwneud ym mynachlog Lindisfarne mae’n debyg; mae nodyn a ychwanegwyd yn y ddegfed ganrif yn enwi "
        "Eadfrith, esgob Lindisfarne, fel y copïydd, ac ysgrifennodd Aldred, offeiriad Chester-le-Street, gyfieithiad Hen "
        "Saesneg rhwng ei linellau.[[cite:t29c-bl-gospels]] Erbyn y ddeuddegfed ganrif roedd y llyfr yn Durham; wedi mynd "
        "drwy ddwylo teulu Cotton, daeth yn un o gasgliadau sylfaen yr Amgueddfa Brydeinig yn 1753.[[cite:t29c-bl-gospels]]",
        "## Ysbeilwyr a Chastell",
        "Daeth y môr a fu’n gwasanaethu’r Brythoniaid â gelyn newydd i’r ynys ddwy ganrif yn ddiweddarach. Dywed y Cronicl "
        "Eingl-Sacsonaidd i rybuddion arswydus ddod dros Northumbria yn 793 OC, llenni o oleuni’n rhuthro drwy’r awyr, "
        "corwyntoedd a dreigiau tanllyd, ac yna newyn mawr, ac wedyn i gyrchoedd dynion paganaidd wneud difrod dychrynllyd "
        "yn eglwys Dduw ar Ynys Sanctaidd, drwy ysbail a lladdfa.[[cite:t29c-asc793]] Eisoes mae’r Cronicl yn "
        "galw’r lle yn Ynys Sanctaidd, Holy Island, yr enw a ddwg ochr yn ochr â Lindisfarne heddiw.",
        "Daeth milwyr yn ôl i’r ynys gyda’r Tuduriaid. Ysgrifenna’r Ymddiriedolaeth Genedlaethol, sydd bellach yn gofalu am "
        "Gastell Lindisfarne ar ei graig, ei fod yn hanfodol yn rhyfeloedd yr Alban yng nghanol yr 1500au, ac iddo weld "
        "ymladd eto yn y Rhyfeloedd Cartref ac yng ngwrthryfel y Jacobitiaid yn 1715; cadwai’r llywodraeth filwyr ynddo o’r "
        "1550au hyd 1893.[[cite:t29c-nt-castle]] Yn 1901 cymerodd Edward Hudson, o’r cylchgrawn Country Life, y les, ac "
        "ail-luniodd y pensaer Edwin Lutyens y gaer yn dŷ, gan gadw gwaith maen Tuduraidd ei wyneb dwyreiniol gan mwyaf; "
        "mae gardd flodau haf Gertrude Jekyll, a blannwyd yn 1911, yn dal i gael ei thrin yn ôl ei chynllun "
        "hi.[[cite:t29c-nt-castle]]",
        "Felly mae’r ynys lanw fach wedi dwyn llawer enw a llawer hanes: cadarnle i’r Saeson, cartref seintiau, targed i "
        "ysbeilwyr a chastell i’r Tuduriaid. Ond ei hanes ysgrifenedig hynaf yw’r un a gadwodd y Cymry, yn Historia "
        "Brittonum ac yng ngherddi Llyfr Coch Hergest: iddi unwaith, am dridiau a theirnos, fod yn garchar i feibion Ida, "
        "ac i Wŷr y Gogledd sefyll ar ei glan dan Urien Rheged.[[cite:t29c-hb]]",
    ],
)


# ================================================================ 2. the event page: Urien, his poets, his son, his head
ADD["event:Urien besieges Lindisfarne"] = dict(
    en=[
        "## If I Praise Not Urien",
        "The king who led the siege is known to us above all through the poet who stood beside him. Ifor Williams wrote "
        "that Taliesin sang in the second half of the sixth century, and that the Historia Brittonum places him at the "
        "time of the fighting against Ida and his sons, the very war in which Urien, Rhydderch Hen, Gwallawg and Morgant "
        "fought against Hussa.[[cite:t29c-dwb-tal]] The poems to Urien are therefore not songs about a far-off hero: they "
        "speak as if from inside his hall.",
        "In the English of the Reverend Robert Williams of Rhydycroesau, who translated the Book of Taliesin for W. F. Skene "
        "in 1868, one of them says: ‘Urien of Reged, generous he is, and will be, And has been since Adam.’ It gives him "
        "‘the most wide-spreading sword Among the thirteen kings of the North.’ Another calls him ‘A protector in Aeron’ "
        "and says he is ‘Like a wave that governs Llwyvenydd’, the lands of his own country.[[cite:t29c-skene-tal]]",
        "Again and again the poems close with the same promise, the poet’s own oath of loyalty. In Robert Williams’s words "
        "it runs: ‘And until I fail in old age, In the sore necessity of death, May I not be smiling, If I praise not "
        "Urien.’[[cite:t29c-skene-tal]] The manuscript keeps it in the old spelling: ‘Ac yny vallwyf y hen, Ym dygyn agheu "
        "aghen, Ny bydif ym dyrwen, Na molwyf vryen.’[[cite:t29c-skene-cy]] Fourteen centuries later it is still one of the "
        "best known lines of early Welsh poetry: a bard swearing that he will praise his lord as long as he lives.",
        "## The Battle of Argoed Llwyfain",
        "Of all the poems to Urien, the one that shows him most clearly at war is the song of Argoed Llwyfain. Robert "
        "Williams’s translation begins: ‘On the morning of Saturday there was a great battle, From when the sun rose until "
        "it gained its height.’ The enemy leader Flamddwyn came in four hosts against Goddau and Rheged, "
        "and they stretched ‘from Argoed to Arvynyd’.[[cite:t29c-skene-tal]]",
        "Then comes the parley. Flamddwyn called out, asking whether they would give hostages and whether they were ready. "
        "In Robert Williams’s English: ‘Owain answered, Let the gashing appear, They will not give, they are not, they are "
        "not ready.’ And Urien, ‘the lord of the cultivated region’, called his kin to battle: ‘Let us raise a banner above "
        "the mountain … And let us raise our spears over the heads of men, And rush upon Flamdwyn in his "
        "army.’[[cite:t29c-skene-tal]]",
        "The poem ends with the field after the fight: ‘And because of the affair of Argoed Llwyfain, There was many a "
        "corpse. The ravens were red from the warring of men.’[[cite:t29c-skene-tal]] In the manuscript that line reads "
        "‘Rudei vrein rac ryfel gwyr’.[[cite:t29c-skene-cy]] Here are father and son together, Urien and Owain, refusing "
        "to give a single hostage to the invader. It is the same spirit that brought Urien to the shore at Lindisfarne, "
        "where the kings of the North did not wait to be attacked but carried the war to Bernicia itself.",
        "## The Fight at Gwen Ystrad",
        "A second battle poem, Gwaith Gwen Ystrad, the Battle of Gwen Ystrad, shows Urien’s army holding a river crossing. "
        "In Robert Williams’s translation it opens: ‘The men of Catraeth arose with the dawn About the Guledig’, the "
        "over-king, and it calls Urien the man who ‘sustains the sovereignty and its demands’.[[cite:t29c-skene-tal]]",
        "The poet tells what he saw like an eyewitness. ‘Like the wave loud roaring over the beach, I saw valiant men in "
        "battle array.’ ‘In defending Gwenystrad was seen A mound and slanting ground obstructing. In the pass of the ford I "
        "saw men gory-tinted.’ And at the height of it he saw the king himself: ‘I saw a brow covered with rage on Urien, "
        "When he furiously attacked his foes at the white stone Of Galystem. His rage was a blade; The bucklered men were "
        "sustained in need.’[[cite:t29c-skene-tal]]",
        "The places are lost to us now; no one can point with certainty to Gwen Ystrad or the white stone of Galystem. "
        "But the picture is clear, and it fits the Historia Brittonum. There, too, Urien is the war-leader of the Britons, "
        "the king ‘who possessed so much superiority over all the kings in military science’.[[cite:t29c-hb]] Taliesin "
        "saw that skill at first hand, and he set down the king’s fury in battle as the highest praise he could give.",
        "!! trea-book-taliesin",
        "## Owain Son of Urien",
        "Urien’s son stood beside him in the poems of war, and he had a lament of his own. Taliesin’s elegy for him, in "
        "Robert Williams’s English, begins as a prayer: ‘The soul of Owain son of Urien. May its Lord consider its need. "
        "The chief of Reged, the heavy sward conceals him.’ It calls him ‘the renowned protector of bards’, and says that "
        "‘there will not be found a match for the chief of the glittering west.’[[cite:t29c-skene-tal]]",
        "The poem remembers his war against the same Flamddwyn of Argoed Llwyfain: ‘When Flamdwyn killed Owain, there was "
        "not one greater than he sleeping.’ It remembers his victories too, how a host of Lloegr ‘went to sleep with light "
        "in their eyes’ and how ‘Owain valiantly chastised them, like a pack (of wolves) pursuing sheep.’ And it remembers "
        "his open hand: ‘A worthy man, upon his many-coloured trappings, he would give horses to those that "
        "asked.’[[cite:t29c-skene-tal]]",
        "Through Owain the house of Urien passed out of the Old North and into the literature of all Europe, in the "
        "romances already told on this page. But the oldest Owain is this one, the young lord of Rheged mourned by his "
        "father’s poet. The same Book of Taliesin that praises Urien also holds the poems to his son, and Ifor Williams "
        "counted those poems among the dozen or so in the book that may truly be early.[[cite:t29c-dwb-tal]] Father and son "
        "lie side by side in its pages, as they stood side by side against Flamddwyn.",
        "## A Head I Bear",
        "When Urien fell on the campaign by the sea, it was his cousin Llywarch Hen whom the poets made the bearer of his "
        "head. The Dictionary of Welsh Biography calls Llywarch a sixth-century British prince, on both sides a cousin of "
        "Urien of Rheged, and the hero of a cycle of poems made in Powys about the middle of the ninth century, in a time of "
        "adversity for that kingdom; their englynion survive mainly in the Red Book of Hergest, and Ifor Williams edited "
        "them as Canu Llywarch Hen in 1935.[[cite:t29c-dwb-llyw]]",
        "In the translation of the Reverend D. Silvan Evans, made for Skene, the verses on Urien’s head go on like a "
        "tolling bell: ‘A head I bear by my side, The head of Urien, the mild leader of his army — And on his white bosom "
        "the sable raven is perched.’ ‘A head I bear from the bordering land of Penawg … Urien the eloquent, whose fame went "
        "far.’ ‘A head I bear on my arm, He that overcame the land of Bryneich.’ ‘The head, the most powerful pillar of "
        "Prydain.’[[cite:t29c-skene-pen]] The manuscript begins those lines ‘Penn a borthaf ar vyntu: Penn vryen llary llyw "
        "ei lu: Ac ar y vronn wenn vran du.’[[cite:t29c-skene-cy]]",
        "Then the mourning turns to the body and to Rheged itself: ‘Woe to Reged from this day!’ ‘The delicate white "
        "corpse will be covered to-day, Under earth and stones: Woe my hand, that the father of Owain is slain!’ And the "
        "poem names the place, through the grief of Urien’s sister: ‘Eurdyl will be joyless this night … In Aber Lleu has "
        "Urien been slain.’[[cite:t29c-skene-pen]] Bryneich, Pennawg and Aber Lleu: the englynion keep the geography of the "
        "siege of Lindisfarne, three centuries after it was fought.",
        "## Rheged Remembered in Wales",
        "The poems lasted because Wales took the Men of the North as its own. The Dictionary of Welsh Biography notes that "
        "the princes of Gwynedd and other Welsh provinces traced their descent from Llywarch Hen, through Merfyn Frych and "
        "Rhodri Mawr, so that the cousin who carried Urien’s head stood in the family tree of the princes of "
        "Wales.[[cite:t29c-dwb-llyw]] A Powys poet of the ninth century, writing in hard times, turned to the fall of Urien "
        "and of Rheged to speak of his own country’s troubles.[[cite:t29c-dwb-llyw]]",
        "J. E. Lloyd, writing of the long war with Bernicia, thought that it was in that struggle that the Britons of the "
        "North and the West first called themselves Cymry, fellow-countrymen, fighting for freedom side by side, and that "
        "the name still survives in Cumberland, the land of the Cymry.[[cite:t29c-lloyd-bern]] If he was right, then the "
        "very name the nation bears was forged in Urien’s wars.",
        "So Urien was never forgotten. Taliesin promised that he would not smile in his old age if he failed to praise "
        "him, and the poets of Wales kept that promise for him long after Rheged had gone. Every time the Book of Taliesin "
        "or the Red Book of Hergest was copied, read or recited, the king who penned the sons of Ida on Lindisfarne rode "
        "again at the head of the Men of the North.[[cite:t29c-skene-tal]]",
    ],
    cy=[
        "## Oni Folaf Urien",
        "Drwy’r bardd a safai wrth ei ochr yr adwaenwn y brenin a arweiniodd y gwarchae yn anad dim. Ysgrifennodd Ifor "
        "Williams fod Taliesin yn canu yn ail hanner y chweched ganrif, a bod Historia Brittonum yn ei osod yn amser yr "
        "ymladd yn erbyn Ida a’i feibion, yr union ryfel yr ymladdodd Urien, Rhydderch Hen, Gwallawg a Morgant ynddo yn "
        "erbyn Hussa.[[cite:t29c-dwb-tal]] Nid caneuon am arwr pell felly yw’r cerddi i Urien: siaradant fel pe o’r tu mewn "
        "i’w neuadd.",
        "Yng nghyfieithiad Saesneg y Parchedig Robert Williams, Rhydycroesau, a gyfieithodd Lyfr Taliesin i W. F. Skene yn "
        "1868, dywed un ohonynt fod Urien Rheged yn hael, y bydd yn hael, ac y bu’n hael er Adda. Rhydd iddo’r cleddyf "
        "lletaf ymhlith tri brenin ar ddeg y Gogledd. Geilw un arall ef yn amddiffynnydd yn Aeron, a dywed ei fod fel ton "
        "sy’n llywodraethu Llwyfenydd, tiroedd ei wlad ei hun.[[cite:t29c-skene-tal]]",
        "Dro ar ôl tro mae’r cerddi’n cloi gyda’r un addewid, llw teyrngarwch y bardd ei hun. Yn Saesneg Robert Williams "
        "addawa na fydd yn gwenu hyd ei henaint ac yng nghyfyngder angau oni fola Urien.[[cite:t29c-skene-tal]] Ceidw’r "
        "llawysgrif ef yn yr hen orgraff: ‘Ac yny vallwyf y hen, Ym dygyn agheu aghen, Ny bydif ym dyrwen, Na molwyf "
        "vryen.’[[cite:t29c-skene-cy]] Bedair canrif ar ddeg yn ddiweddarach mae’n dal yn un o linellau enwocaf yr hen "
        "ganu Cymraeg: bardd yn tyngu y bydd yn moli ei arglwydd tra bydd byw.",
        "## Gwaith Argoed Llwyfain",
        "O’r holl gerddi i Urien, yr un sy’n ei ddangos gliriaf mewn rhyfel yw cân Argoed Llwyfain. Dechreua cyfieithiad "
        "Robert Williams gyda brwydr fawr fore Sadwrn, o godiad haul hyd hanner dydd. Daeth arweinydd y gelyn, Fflamddwyn, "
        "mewn pedwar llu yn erbyn Goddau a Rheged, ac ymestynnent o Argoed hyd Arfynydd.[[cite:t29c-skene-tal]]",
        "Yna daw’r siarad. Galwodd Fflamddwyn, gan ofyn a roddent wystlon ac a oeddent yn barod. Yn Saesneg Robert "
        "Williams atebodd Owain am i’r archolli ymddangos: ni roddent, nid oeddent, nid oeddent yn barod. A galwodd Urien, "
        "arglwydd y fro, ar ei dylwyth i’r frwydr: codi baner uwch y mynydd, codi gwaywffyn uwch pennau gwŷr, a rhuthro ar "
        "Fflamddwyn a’i lu.[[cite:t29c-skene-tal]]",
        "Diwedda’r gerdd gyda’r maes wedi’r ymladd: oherwydd gwaith Argoed Llwyfain bu llawer celain, ac roedd y brain yn "
        "rhudd rhag rhyfel gwŷr.[[cite:t29c-skene-tal]] Yn y llawysgrif darllena’r llinell honno ‘Rudei vrein rac ryfel "
        "gwyr’.[[cite:t29c-skene-cy]] Dyma dad a mab gyda’i gilydd, Urien ac Owain, yn gwrthod rhoi’r un gwystl i’r "
        "goresgynnwr. Yr un ysbryd a ddaeth ag Urien i’r traeth ger Lindisfarne, lle na arhosodd brenhinoedd y Gogledd i "
        "gael eu taro ond cario’r rhyfel i Frynaich ei hun.",
        "## Brwydr Gwen Ystrad",
        "Mae ail gerdd ryfel, Gwaith Gwen Ystrad, yn dangos byddin Urien yn dal rhyd afon. Yng nghyfieithiad Robert "
        "Williams agora gyda gwŷr Catraeth yn codi gyda’r wawr o amgylch y Gwledig, y prif frenin, a geilw Urien yn ŵr sy’n "
        "cynnal yr arglwyddiaeth a’i gofynion.[[cite:t29c-skene-tal]]",
        "Adrodda’r bardd yr hyn a welodd fel llygad-dyst. Gwelodd wŷr dewr yn rhes y frwydr, fel ton yn rhuo’n uchel dros y "
        "traeth. Wrth amddiffyn Gwen Ystrad gwelid twmpath a thir ar osgo yn rhwystro, ac ym mwlch y rhyd gwelodd wŷr "
        "gwaedlyd. Ac ar anterth y frwydr gwelodd y brenin ei hun: ael Urien yn llawn llid wrth iddo ymosod yn ffyrnig ar ei "
        "elynion wrth Faen Gwyn Galystem; ei lid oedd llafn, a’r gwŷr tarianog a gynhelid yn eu hangen.[[cite:t29c-skene-tal]]",
        "Mae’r lleoedd ar goll i ni bellach; ni all neb ddangos Gwen Ystrad na Maen Gwyn Galystem yn sicr. Ond mae’r darlun "
        "yn glir, ac mae’n cyd-fynd â Historia Brittonum. Yno hefyd Urien yw arweinydd rhyfel y Brythoniaid, y brenin a "
        "ragorai gymaint ar yr holl frenhinoedd mewn gwyddor rhyfel.[[cite:t29c-hb]] Gwelodd Taliesin y medr hwnnw â’i "
        "lygaid ei hun, a rhoddodd lid y brenin mewn brwydr ar gof fel y moliant uchaf y gallai ei roi.",
        "!! trea-book-taliesin",
        "## Owain ab Urien",
        "Safai mab Urien wrth ei ochr yng ngherddi rhyfel, a chafodd farwnad ei hun. Dechreua marwnad Taliesin iddo, yn "
        "Saesneg Robert Williams, fel gweddi: enaid Owain fab Urien, boed i’w Arglwydd ystyried ei angen; pennaeth Rheged, "
        "mae’r dywarchen drom yn ei guddio. Geilw ef yn amddiffynnydd enwog y beirdd, a dywed na cheir neb i’w gymharu â "
        "phennaeth y gorllewin disglair.[[cite:t29c-skene-tal]]",
        "Cofia’r gerdd ei ryfel yn erbyn yr un Fflamddwyn ag yn Argoed Llwyfain: pan laddodd Fflamddwyn Owain, nid oedd neb "
        "mwy nag ef yn cysgu. Cofia ei fuddugoliaethau hefyd, fel yr aeth llu o Loegr i gysgu â’r golau yn eu llygaid, ac "
        "fel y ceryddodd Owain hwy’n ddewr, fel haid o fleiddiaid yn ymlid defaid. A chofia ei law agored: gŵr teilwng, ar "
        "ei harnais amryliw, a roddai feirch i’r rhai a ofynnai.[[cite:t29c-skene-tal]]",
        "Drwy Owain yr aeth tŷ Urien allan o’r Hen Ogledd ac i lenyddiaeth Ewrop gyfan, yn y rhamantau a adroddwyd eisoes "
        "ar y dudalen hon. Ond yr Owain hynaf yw hwn, arglwydd ifanc Rheged a alarwyd gan fardd ei dad. Mae’r un Llyfr "
        "Taliesin sy’n moli Urien yn cynnwys y cerddi i’w fab, a chyfrifai Ifor Williams y cerddi hynny ymhlith y dwsin "
        "neu fwy yn y llyfr a all fod yn wirioneddol gynnar.[[cite:t29c-dwb-tal]] Gorwedd tad a mab ochr yn ochr ar ei "
        "dudalennau, fel y safent ochr yn ochr yn erbyn Fflamddwyn.",
        "## Pen a Borthaf",
        "Pan syrthiodd Urien ar yr ymgyrch ger y môr, ei gefnder Llywarch Hen a wnaeth y beirdd yn gludydd ei ben. Geilw’r "
        "Bywgraffiadur Gymreig Lywarch yn dywysog Brythonig o’r chweched ganrif, yn gefnder o’r ddwy ochr i Urien Rheged, "
        "ac yn arwr cylch o gerddi a luniwyd ym Mhowys tua chanol y nawfed ganrif, mewn cyfnod o adfyd i’r deyrnas honno; "
        "mae eu henglynion ar gael yn bennaf yn Llyfr Coch Hergest, a golygodd Ifor Williams hwy fel Canu Llywarch Hen yn "
        "1935.[[cite:t29c-dwb-llyw]]",
        "Yng nghyfieithiad Saesneg y Parchedig D. Silvan Evans, a wnaed i Skene, â’r penillion ar ben Urien yn eu blaen fel "
        "cloch yn canu: pen a gludir wrth yr ystlys, pen Urien, llyw mwyn ei lu, a’r frân ddu ar ei fron wen; pen o fro "
        "Pennawg, Urien huawdl a’i glod yn mynd ymhell; pen ar y fraich, yr un a orchfygodd dir Bryneich; y pen, prif bost "
        "Prydain.[[cite:t29c-skene-pen]] Yn y llawysgrif dechreua’r llinellau hynny ‘Penn a borthaf ar vyntu: Penn vryen "
        "llary llyw ei lu: Ac ar y vronn wenn vran du.’[[cite:t29c-skene-cy]]",
        "Yna try’r galar at y corff ac at Reged ei hun: ‘Gwae reget o hediw’, gwae Reged o heddiw; ‘Y gelein veinwen a "
        "oloir hediw: A dan brid a mein: Gwae vy llaw llad tat owein.’[[cite:t29c-skene-cy]] Ac enwa’r gerdd y lle, drwy "
        "alar chwaer Urien: bydd Eurdyl yn ddi-lawen heno, yn Aber Lleu y lladdwyd Urien.[[cite:t29c-skene-pen]] Bryneich, "
        "Pennawg ac Aber Lleu: ceidw’r englynion ddaearyddiaeth gwarchae Lindisfarne, dair canrif wedi ei ymladd.",
        "## Cofio Rheged yng Nghymru",
        "Parhaodd y cerddi am i Gymru gymryd Gwŷr y Gogledd yn eiddo iddi ei hun. Noda’r Bywgraffiadur fod tywysogion "
        "Gwynedd a thaleithiau eraill Cymru yn olrhain eu tras o Lywarch Hen, drwy Ferfyn Frych a Rhodri Mawr, fel bod y "
        "cefnder a gludodd ben Urien yn sefyll yn achau tywysogion Cymru.[[cite:t29c-dwb-llyw]] Trodd bardd o Bowys yn y "
        "nawfed ganrif, yn ysgrifennu mewn dyddiau caled, at gwymp Urien a Rheged i sôn am helbulon ei wlad ei "
        "hun.[[cite:t29c-dwb-llyw]]",
        "Credai J. E. Lloyd, wrth ysgrifennu am y rhyfel hir â Brynaich, mai yn y frwydr honno y galwodd Brythoniaid y "
        "Gogledd a’r Gorllewin eu hunain yn Gymry am y tro cyntaf, cyd-wladwyr yn ymladd dros ryddid ochr yn ochr, a bod yr "
        "enw yn goroesi yn Cumberland, gwlad y Cymry.[[cite:t29c-lloyd-bern]] Os oedd yn iawn, yna yn rhyfeloedd Urien y "
        "lluniwyd yr union enw a ddwg y genedl.",
        "Felly ni anghofiwyd Urien erioed. Addawodd Taliesin na fyddai’n gwenu yn ei henaint pe methai â’i foli, a "
        "chadwodd beirdd Cymru’r addewid honno drosto ymhell wedi i Reged fynd. Bob tro y copïwyd, y darllenwyd neu yr "
        "adroddwyd Llyfr Taliesin neu Lyfr Coch Hergest, marchogai’r brenin a gaeodd feibion Ida ar Lindisfarne eto ar ben "
        "Gwŷr y Gogledd.[[cite:t29c-skene-tal]]",
    ],
)


# ================================================================ 3. John Jones, Seryddwr
ADD["person:john-jones-seryddwr"] = dict(
    en=[
        "## The Chapel School at Dwyran",
        "Smiles took down John Jones’s own account of his boyhood, and it is fuller than any other I know. ‘I was born at "
        "Bryngwyn Bach, Anglesey, in 1818,’ he began, ‘and I am sixty-five years old.’ His first teacher was Owen Owen, a "
        "cousin of his mother, who kept a school at a chapel in the village of Dwyran, and of whom it was said that he had "
        "never had more than a quarter of a year’s schooling himself. John went to him at seven and stayed about a "
        "year.[[cite:t29c-smiles]]",
        "Later he went for a short time to an old preacher’s school at Brynsiencyn chapel, where he learned little, though "
        "he remembered the teacher once telling the other children that John ran through his little lesson ‘like a "
        "coach’. When he was about twelve his father died, and with him, he said, went almost all the little he had "
        "learned; he went to work for the farmers.[[cite:t29c-smiles]]",
        "Yet the boy kept hold of what he could. He loved choral singing, and on Sundays and in the evenings he copied out "
        "airs from music books, and so taught his hand to write. And he found his own way into English, which he did not "
        "yet speak: he compared one line of the English New Testament with the same line in the Welsh. ‘This was the "
        "Hamiltonian method,’ he told Smiles, ‘and the way in which I learned most languages.’[[cite:t29c-smiles]] The "
        "Greek Testament and the Hebrew Bible on his breakfast table, and the twenty-six dictionaries, all began with a "
        "farm boy laying two Testaments side by side.",
        "He was honest with Smiles about how hard it had been. The love of music, he said, was ‘choked within me by too "
        "much work with the cattle, and by other farm labor. In a word, I had but little fair weather in my search for "
        "knowledge.’ And he owned, with a smile I can still hear, that one thing often enticed him from another, ‘some "
        "fair Eve often standing with an apple in hand, tempting me to taste of that.’ So the years on the farms went by "
        "until illness sent him to Bangor at about thirty, where he lodged at Fwn Deg and found his place on the quay. The "
        "studies of his boyhood had only been waiting.[[cite:t29c-smiles]]",
        "## Dr Dick in Cymraeg",
        "The book that turned him to the stars had come to him in his own language, and it had a remarkable translator. "
        "John told Smiles that he first got an idea of astronomy from Dr Dick’s The Solar System, ‘translated into Welsh by "
        "Eleazar Roberts of Liverpool’, which he found on Sundays in the preacher’s library: ‘many a sublime thought it "
        "gave me. It was comparatively easy to understand.’[[cite:t29c-smiles]]",
        "Eleazar Roberts was born at Pwllheli in 1825 and taken to Liverpool as a baby, where he worked for the magistrates’ "
        "clerk. The Dictionary of Welsh Biography records that he translated both volumes of Dick’s The Solar System into "
        "Cymraeg and lectured on astronomy in many parts of Wales; he was also a pioneer of the Tonic Sol-fa way of "
        "teaching music in Wales.[[cite:t29c-dwb-eleazar]] His work reached exactly the reader it was meant for, a "
        "Cymraeg-speaking working man with no school to go to.",
        "With English came more books. John bought them out of his spare earnings, especially as Mr Wyatt, the steward at "
        "the port, raised his pay from time to time; ‘I suppose I was willing, correct, and faithful,’ he said. He read "
        "Denison Olmstead’s The Mechanism of the Heavens, ‘a very understandable book’, and in the Mechanics’ Magazine he "
        "read of men who had made their own telescopes. ‘Why should not I do the same?’ he asked himself. ‘I had a willing "
        "mind and willing hands. So I set to work.’[[cite:t29c-smiles]]",
        "## The Mirror Maker of Chelmsford",
        "His first telescope, made about twenty years before Smiles came, was thirty-six inches long with a tube of "
        "pasteboard, and with it he saw Jupiter’s four moons, the craters of the Moon and some of the double stars: ‘It was "
        "a wonderful pleasure to me.’ He sold it to buy better glasses from Solomon of London, ‘who was always ready to "
        "trust me’.[[cite:t29c-smiles]] For the great mirror he had ground by hand, he turned to the best mirror maker of "
        "the age.",
        "He sent the disc, eight and three-sixteenths inches across, to George Calver of Chelmsford, to turn its spherical "
        "curve into a parabolic one and to silver it, and paid him £5. Mounted in a timber tube with a ten-foot focus, it "
        "proved to have ‘good defining power’.[[cite:t29c-smiles]] Calver’s own story was not so different from John’s. "
        "Born in Suffolk in 1834, the son of farm labourers, he had been apprenticed to a shoemaker before a minister’s "
        "telescope fired him to make mirrors himself. The mirror in that telescope was by G. H. With of Hereford, a "
        "pioneer of silver-on-glass mirrors, which were fast taking the place of the old speculum mirrors of copper and "
        "tin.[[cite:t29c-oasi-calver]]",
        "By 1871 Calver had moved to Widford, just outside Chelmsford, and his mirrors were becoming known; he used "
        "machines to grind and polish, but always finished the figure by his own hand, and insisted on testing every "
        "mirror on the stars at night.[[cite:t29c-oasi-calver]] So the silvered mirror in the little upstairs room in Upper "
        "Bangor joined the work of two self-taught men: a slate-counter from Anglesey and a shoemaker’s apprentice from "
        "Suffolk.",
        "## The Comet and the Slate-Teller",
        "John was a careful judge of his own instruments. He told Smiles that he had compared his six-inch reflector with "
        "a refractor of four and a quarter inches through his window, at powers of 100 and 140, and could not say which "
        "was better, though he thought the reflector would take more power out on a clear night. Of the larger mirror he "
        "was ‘not quite satisfied with it yet; but I am making improvements, and I believe it will reward my labor in the "
        "end.’[[cite:t29c-smiles]]",
        "His poems show the same mind turned to verse. Beside ‘The Telescope’, Smiles printed ‘The Comet’, in which a "
        "maiden ‘with light of stars bedecked, Starts out of space at Jove’s command’, with ‘long, dishevelled hair’, "
        "scorning all the hosts of heaven ‘except her father, Sol’. He had wit too. When a workmate who had once been a "
        "tailor teased him to write some lines, John wrote ‘To a Quondam Tailor, now a Slate-teller’, which appeared in "
        "the local paper the next week: ‘To thread and needle now good-bye, With slates I aim at riches.’[[cite:t29c-smiles]]",
        "The man who put these verses into English for Smiles was W. Cadwalladr Davies of Bangor.[[cite:t29c-smiles]] "
        "Born in the city in 1849, he was a banker there, and he played a large part in the appeal of 1883 that raised more "
        "than £30,000 for a university in North Wales; when the University College of North Wales opened at Bangor in "
        "1884, he became its first secretary and registrar.[[cite:t29c-dwb-cadw]] So in the very years when the old "
        "slate-counter was showing visitors the snowcap of Mars from his upstairs window, the city around him was gaining "
        "the university it had never had, and one of its founders was carrying John Jones’s poems to the readers of "
        "England.",
    ],
    cy=[
        "## Ysgol y Capel yn Nwyran",
        "Cofnododd Smiles hanes John Jones am ei blentyndod yn ei eiriau ei hun, ac mae’n llawnach nag unrhyw hanes arall "
        "sydd gennym. Fe’i ganed ym Mryngwyn Bach, Môn, yn 1818, meddai, ac roedd yn bump a thrigain oed. Ei athro cyntaf "
        "oedd Owen Owen, cefnder i’w fam, a gadwai ysgol mewn capel ym mhentref Dwyran, ac y dywedid amdano na chafodd "
        "erioed fwy na chwarter blwyddyn o ysgol ei hun. Aeth John ato yn saith oed ac aros am ryw "
        "flwyddyn.[[cite:t29c-smiles]]",
        "Wedyn aeth am ychydig i ysgol hen bregethwr yng nghapel Brynsiencyn, lle dysgodd ychydig, er iddo gofio’r athro "
        "yn dweud unwaith wrth y plant eraill fod John yn mynd drwy ei wers fach fel coets. Pan oedd tua deuddeg oed bu farw "
        "ei dad, a chydag ef, meddai, aeth bron y cyfan o’r ychydig a ddysgasai; aeth i weithio i’r "
        "ffermwyr.[[cite:t29c-smiles]]",
        "Eto daliodd y bachgen ei afael ar yr hyn a allai. Carai ganu corawl, ac ar y Sul a gyda’r nos copïai alawon o "
        "lyfrau cerddoriaeth, ac felly dysgu ei law i ysgrifennu. A chafodd ei ffordd ei hun i’r Saesneg, nad oedd eto’n ei "
        "siarad: cymharai un llinell o’r Testament Newydd Saesneg â’r un llinell yn y Gymraeg. Dyna’r dull Hamiltonaidd, "
        "meddai wrth Smiles, a’r ffordd y dysgodd y rhan fwyaf o ieithoedd.[[cite:t29c-smiles]] Dechreuodd y Testament "
        "Groeg a’r Beibl Hebraeg ar fwrdd ei frecwast, a’r chwe geiriadur ar hugain, gyda bachgen fferm yn gosod dau "
        "Destament ochr yn ochr.",
        "Roedd yn onest â Smiles am mor anodd y bu. Tagwyd ei gariad at gerddoriaeth, meddai, gan ormod o waith gyda’r "
        "gwartheg a llafur fferm arall; ychydig o dywydd teg a gafodd wrth chwilio am wybodaeth. A chyfaddefodd, gyda "
        "gwên y gallaf ei chlywed o hyd, fod un peth yn aml yn ei ddenu oddi wrth y llall, rhyw Efa deg yn sefyll ag afal "
        "yn ei llaw yn ei demtio i’w brofi. Felly aeth y blynyddoedd ar y ffermydd heibio nes i salwch ei yrru i Fangor tua "
        "deg ar hugain oed, lle lletyai yn Fwn Deg a chael ei le ar y cei. Dim ond aros yr oedd astudiaethau ei "
        "blentyndod.[[cite:t29c-smiles]]",
        "## Dr Dick yn Gymraeg",
        "Roedd y llyfr a’i trodd at y sêr wedi dod ato yn ei iaith ei hun, a chanddo gyfieithydd nodedig. Dywedodd John "
        "wrth Smiles iddo gael ei syniad cyntaf am seryddiaeth o The Solar System Dr Dick, wedi’i gyfieithu i’r Gymraeg gan "
        "Eleazar Roberts o Lerpwl, a gafodd ar y Sul yn llyfrgell y pregethwr: rhoddodd lawer meddwl aruchel iddo, ac roedd "
        "yn gymharol hawdd ei ddeall.[[cite:t29c-smiles]]",
        "Ganed Eleazar Roberts ym Mhwllheli yn 1825 a’i gludo i Lerpwl yn faban, lle gweithiai i glerc yr ynadon. Cofnoda’r "
        "Bywgraffiadur iddo gyfieithu dwy gyfrol The Solar System Dick i’r Gymraeg a darlithio ar seryddiaeth mewn sawl "
        "rhan o Gymru; roedd hefyd yn arloeswr y Tonic Sol-ffa yng Nghymru.[[cite:t29c-dwb-eleazar]] Cyrhaeddodd ei waith "
        "yr union ddarllenydd y’i bwriadwyd ar ei gyfer, gweithiwr Cymraeg ei iaith heb ysgol i fynd iddi.",
        "Gyda’r Saesneg daeth rhagor o lyfrau. Prynai John hwy o’i enillion sbâr, yn enwedig wrth i Mr Wyatt, y stiward "
        "yn y porthladd, godi ei gyflog o dro i dro; tybiai, meddai, ei fod yn barod, yn gywir ac yn ffyddlon. Darllenodd "
        "The Mechanism of the Heavens gan Denison Olmstead, llyfr dealladwy iawn, ac yn y Mechanics’ Magazine darllenodd am "
        "ddynion a wnaethai eu telesgopau eu hunain. Pam na allai yntau wneud yr un fath, gofynnodd iddo’i hun. Roedd "
        "ganddo feddwl parod a dwylo parod, ac aeth ati.[[cite:t29c-smiles]]",
        "## Gwneuthurwr Drychau Chelmsford",
        "Roedd ei delesgop cyntaf, a wnaed ryw ugain mlynedd cyn i Smiles ddod, yn un fodfedd ar bymtheg ar hugain o hyd â "
        "thiwb cardbord, a thrwyddo gwelodd bedair lloeren Iau, crateri’r Lleuad a rhai o’r sêr dwbl: pleser rhyfeddol "
        "iddo. Gwerthodd ef i brynu gwydrau gwell gan Solomon o Lundain, a oedd bob amser yn barod i’w "
        "drystio.[[cite:t29c-smiles]] Am y drych mawr a lifanodd â llaw, trodd at wneuthurwr drychau gorau’r oes.",
        "Anfonodd y ddisg, wyth modfedd a thair rhan o un ar bymtheg ar draws, at George Calver o Chelmsford, i droi ei "
        "chromlin sfferig yn un barabolig a’i harianu, a thalodd £5 iddo. Wedi’i gosod mewn tiwb pren â ffocws deg "
        "troedfedd, profodd fod ganddi allu diffinio da.[[cite:t29c-smiles]] Nid oedd hanes Calver ei hun mor wahanol i "
        "hanes John. Fe’i ganed yn Suffolk yn 1834, yn fab i weision fferm, a’i brentisio i grydd cyn i delesgop gweinidog "
        "ei danio i wneud drychau ei hun. Roedd y drych yn y telesgop hwnnw gan G. H. With o Henffordd, arloeswr drychau "
        "arian-ar-wydr, a oedd yn prysur gymryd lle’r hen ddrychau speculum o gopr a thun.[[cite:t29c-oasi-calver]]",
        "Erbyn 1871 roedd Calver wedi symud i Widford, ychydig y tu allan i Chelmsford, ac roedd ei ddrychau’n dod yn "
        "adnabyddus; defnyddiai beiriannau i lifanu a chaboli, ond gorffennai’r ffigur â’i law ei hun bob amser, a mynnai "
        "brofi pob drych ar y sêr liw nos.[[cite:t29c-oasi-calver]] Felly unodd y drych arian yn yr ystafell fach i fyny’r "
        "grisiau ym Mangor Uchaf waith dau ddyn hunanddysgedig: cyfrifwr llechi o Fôn a phrentis crydd o Suffolk.",
        "## Y Gomed a’r Cyfrifwr Llechi",
        "Roedd John yn barnu ei offerynnau ei hun yn ofalus. Dywedodd wrth Smiles iddo gymharu ei adlewyrchydd chwe modfedd "
        "â phlygydd pedair modfedd a chwarter drwy ei ffenestr, ar chwyddiadau 100 a 140, ac na allai ddweud pa un oedd "
        "orau, er y tybiai y cymerai’r adlewyrchydd fwy o chwyddiad allan ar noson glir. Am y drych mwyaf, nid oedd yn gwbl "
        "fodlon arno eto; ond roedd yn ei wella, a chredai y byddai’n talu ei lafur yn y diwedd.[[cite:t29c-smiles]]",
        "Mae ei gerddi’n dangos yr un meddwl wedi’i droi at brydyddiaeth. Ochr yn ochr â ‘The Telescope’, argraffodd "
        "Smiles ‘The Comet’, lle mae morwyn wedi’i haddurno â golau’r sêr yn cychwyn o’r gwagle ar orchymyn Iau, â gwallt "
        "hir anniben, gan ddiystyru holl luoedd y nef ond ei thad, yr Haul. Roedd ganddo ffraethineb hefyd. Pan bryfociodd "
        "cydweithiwr a fu unwaith yn deiliwr ef i ysgrifennu rhai llinellau, ysgrifennodd John ‘To a Quondam Tailor, now a "
        "Slate-teller’, a ymddangosodd yn y papur lleol yr wythnos wedyn: ffarwél i edau a nodwydd, gyda llechi y "
        "mae’n anelu at gyfoeth.[[cite:t29c-smiles]]",
        "Y gŵr a roddodd y penillion hyn yn Saesneg i Smiles oedd W. Cadwaladr Davies o Fangor.[[cite:t29c-smiles]] Fe’i "
        "ganed yn y ddinas yn 1849, roedd yn fancwr yno, a bu ganddo ran fawr yn apêl 1883 a gododd dros £30,000 at "
        "brifysgol yng Ngogledd Cymru; pan agorodd Coleg Prifysgol Gogledd Cymru ym Mangor yn 1884, daeth yn ysgrifennydd a "
        "chofrestrydd cyntaf iddo.[[cite:t29c-dwb-cadw]] Felly yn yr union flynyddoedd pan oedd yr hen gyfrifwr llechi yn "
        "dangos cap eira Mawrth i ymwelwyr o ffenestr ei lofft, roedd y ddinas o’i gwmpas yn cael y brifysgol na fu ganddi "
        "erioed, ac roedd un o’i sylfaenwyr yn cario cerddi John Jones at ddarllenwyr Lloegr.",
    ],
)
