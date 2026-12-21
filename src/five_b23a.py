"""Five-minute top-ups, batch b23a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LLOYD1 = ("J. E. Lloyd, A History of Wales, vol. I (1911)", "J. E. Lloyd, A History of Wales, cyf. I (1911)")
_LLOYD2 = ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)")
_L2URL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_L1URL = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"

# ================================================================ people/lewsyn-yr-heliwr
_c("f23a-dwb-lewsyn", ("DWB", "Y Bywgraffiadur"),
   "LEWIS, LEWIS (‘Lewsyn yr Heliwr’; 1793 – ?), haulier and revolutionary (David Williams)", _DWB,
   ("Condemned to death at the Cardiff assizes by Mr Justice Bosanquet for riotous assembly and the destruction of the house "
    "and property of Joseph Coffin; sentence commuted to transportation for life; the date of his death has not been "
    "ascertained. His name was taken to mean ‘the huntsman’ as early as the Cambrian (Swansea), 11 June 1831; his reprieve "
    "was put down to persons of consequence, for services in the hunting field, or to his being the son of one of the gentry, "
    "but the charge against him was much less serious than that against Dic Penderyn, which sufficiently explains the "
    "difference. Sources include the Penderyn parish register, the Cambrian, June to August 1831, and David Davies, Hanes "
    "Plwyf Penderyn (Aberdare 1905).",
    "Fe’i condemniwyd i farwolaeth ym mrawdlys Caerdydd gan yr Ustus Bosanquet am ymgynnull terfysglyd a dinistrio tŷ ac "
    "eiddo Joseph Coffin; newidiwyd y ddedfryd i alltudiaeth am oes; ni wyddys pryd y bu farw. Deallwyd ei enw i olygu "
    "‘the huntsman’ mor gynnar â’r Cambrian (Abertawe), 11 Mehefin 1831; priodolwyd ei arbed i ddylanwad gwŷr o bwys, am "
    "wasanaeth yn y maes hela, neu i’w fod yn fab i un o’r boneddigion, ond yr oedd y cyhuddiad yn ei erbyn yn llawer llai "
    "difrifol na’r un yn erbyn Dic Penderyn, ac mae hynny’n egluro’r gwahaniaeth. Ymhlith y ffynonellau mae cofrestr plwyf "
    "Penderyn, y Cambrian, Mehefin i Awst 1831, a David Davies, Hanes Plwyf Penderyn (Aberdâr 1905)."),
   "https://biography.wales/article/s-LEWI-LEW-1793")
_c("f23a-dwb-dic", ("DWB", "Y Bywgraffiadur"),
   "LEWIS, RICHARD (‘Dic Penderyn’; 1807/8 – 1831), miner and revolutionary martyr (David Williams)", _DWB,
   ("Charged with feloniously attacking and wounding Donald Black of the 93rd Regiment; tried at Cardiff before Mr Justice "
    "Bosanquet and found guilty on the evidence of James Abbott, hairdresser, and William Williams, tailor; execution fixed "
    "for 31 July. Black admitted he did not know who had wounded him; a petition said to bear 11,000 names; Joseph Tregelles "
    "Price of Neath sought to see Lord Melbourne and, through Lord Brougham, won a respite of two weeks. Hanged at Cardiff "
    "gaol at 8 o’clock on Saturday 13 August 1831, said to be 23, with four Wesleyan ministers, among them William Rowlands "
    "(Gwilym Lleyn); the funeral procession through the Vale of Glamorgan on 14 August; buried at St Mary’s, Aberavon, where "
    "the Rev. Morgan Howells addressed the crowd outside the churchyard wall; in 1874 the Rev. Evan Evans reported a deathbed "
    "confession in America by a man who said he had wounded Black.",
    "Fe’i cyhuddwyd o ymosod ar Donald Black o’r 93ain Gatrawd a’i glwyfo; fe’i profwyd yng Nghaerdydd gerbron yr Ustus "
    "Bosanquet a’i gael yn euog ar dystiolaeth James Abbott, barbwr, a William Williams, teiliwr; pennwyd y dienyddio ar 31 "
    "Gorffennaf. Cyfaddefodd Black na wyddai pwy a’i clwyfodd; deiseb y dywedid bod 11,000 o enwau arni; ceisiodd Joseph "
    "Tregelles Price o Gastell-nedd weld yr Arglwydd Melbourne a chael, drwy’r Arglwydd Brougham, oedi o bythefnos. Fe’i "
    "crogwyd yng ngharchar Caerdydd am 8 o’r gloch fore Sadwrn 13 Awst 1831, yn 23 oed meddid, gyda phedwar gweinidog "
    "Wesleaidd, yn eu plith William Rowlands (Gwilym Lleyn); aeth yr angladd drwy Fro Morgannwg ar 14 Awst; claddwyd ef "
    "ym mynwent y Santes Fair, Aberafan, lle bu’r Parch. Morgan Howells yn annerch y dorf y tu allan i wal y fynwent; yn 1874 "
    "adroddodd y Parch. Evan Evans gyffes gŵr ar ei wely angau yn America mai ef a glwyfodd Black."),
   "https://biography.wales/article/s-LEWI-RIC-1807")

ADD["person:lewsyn-yr-heliwr"] = dict(
    en=[
        "## Before the Judge at Cardiff",
        "Behind the novel and the festival lies the record of the court. After the Rising, Lewsyn was tried at the Cardiff "
        "assizes before Mr Justice Bosanquet. He was found guilty of riotous assembly and of destroying the house and "
        "property of Joseph Coffin, the clerk of the Court of Requests, and he was condemned to death.[[cite:f23a-dwb-lewsyn]]",
        "Beside him in the story of that summer stands Richard Lewis, Dic Penderyn, a miner living in Merthyr. Dic faced a "
        "heavier charge: that he had attacked and wounded Donald Black, a soldier of the 93rd Regiment, outside the Castle "
        "Inn. On the evidence of two Merthyr men, James Abbott, a hairdresser, and William Williams, a tailor, he was found "
        "guilty, and his execution was fixed for 31 July.[[cite:f23a-dwb-dic]]",
        "## The Comrade Who Was Hanged",
        "So the two men went different ways. Many doubted that it was Dic who had wounded Donald Black at all, and the "
        "soldier himself freely admitted that he did not know who had struck him. A petition for Dic’s reprieve was said to "
        "carry 11,000 names. The Quaker Joseph Tregelles Price of Neath, sure of his innocence, tried to see the Home "
        "Secretary, Lord Melbourne, and through the Lord Chancellor, Lord Brougham, won a respite of two weeks. Melbourne "
        "would go no further.[[cite:f23a-dwb-dic]]",
        "Dic Penderyn was hanged at Cardiff gaol at eight o’clock on the morning of Saturday 13 August 1831, said to be 23 "
        "years old, with four Wesleyan ministers beside him, among them William Rowlands, Gwilym Lleyn. The next day his "
        "funeral crossed the Vale of Glamorgan, growing as it went, and he was buried at St Mary’s, Aberavon, where his "
        "brother-in-law, the Rev. Morgan Howells, spoke to the crowd outside the churchyard wall. In 1874 the Rev. Evan "
        "Evans reported that a dying man in America had told him that it was he who had wounded Donald Black.[[cite:f23a-dwb-dic]]",
        "## Lewis the Huntsman",
        "While Dic went to the gallows, Lewsyn was sent to the far side of the world, and many stories soon grew up to "
        "explain why. The first began with his name. The haulier’s name, yr Heliwr, was taken to mean ‘the huntsman’ as "
        "early as the issue of the Cambrian, the Swansea newspaper, of 11 June 1831.[[cite:f23a-dwb-lewsyn]]",
        "From that grew others. Some said that great men had saved him for his services in the hunting field; some said that "
        "he was the son of one of the gentry. The historian David Williams, writing in the Dictionary of Welsh Biography, "
        "gave a plainer answer: although Lewsyn was found guilty of a felony, the charge against him was much less serious "
        "than the charge against Dic Penderyn, and that alone explains the difference made between them.[[cite:f23a-dwb-lewsyn]]",
        "Williams built his account on the Penderyn parish register, on the Cambrian’s reports from June to August 1831, and "
        "on David Davies’s Hanes Plwyf Penderyn, the history of the parish, published at Aberdare in 1905.[[cite:f23a-dwb-lewsyn]]",
        "## Two Names of 1831",
        "The date of Lewsyn’s death has never been found. But the two names of 1831 have never been parted. The Dictionary "
        "of Welsh Biography calls Lewsyn ‘haulier and revolutionary’ and Dic ‘miner and revolutionary martyr’, the leader who "
        "was spared and the comrade who was not, and the people of Merthyr remember them both with all who rose for bread "
        "and fair wages in that June.[[cite:f23a-dwb-lewsyn,f23a-dwb-dic]]",
    ],
    cy=[
        "## Gerbron y barnwr yng Nghaerdydd",
        "Y tu ôl i’r nofel a’r ŵyl mae cofnod y llys. Wedi’r Gwrthryfel, profwyd Lewsyn ym mrawdlys Caerdydd gerbron yr Ustus "
        "Bosanquet. Fe’i cafwyd yn euog o ymgynnull terfysglyd ac o ddinistrio tŷ ac eiddo Joseph Coffin, clerc Llys y "
        "Ceisiadau, a’i gondemnio i farwolaeth.[[cite:f23a-dwb-lewsyn]]",
        "Wrth ei ochr yn hanes yr haf hwnnw saif Richard Lewis, Dic Penderyn, glöwr a oedd yn byw ym Merthyr. Wynebai Dic "
        "gyhuddiad trymach: iddo ymosod ar Donald Black, milwr o’r 93ain Gatrawd, y tu allan i Westy’r Castell, a’i glwyfo. "
        "Ar dystiolaeth dau o wŷr Merthyr, James Abbott, barbwr, a William Williams, teiliwr, fe’i cafwyd yn euog, a "
        "phennwyd ei ddienyddio ar 31 Gorffennaf.[[cite:f23a-dwb-dic]]",
        "## Y cyfaill a grogwyd",
        "Felly aeth y ddau ŵr ar wahanol lwybrau. Amheuai llawer ai Dic a glwyfodd Donald Black o gwbl, a chyfaddefodd y "
        "milwr ei hun yn rhwydd na wyddai pwy a’i trawodd. Dywedid bod 11,000 o enwau ar ddeiseb i arbed Dic. Ceisiodd y "
        "Crynwr Joseph Tregelles Price o Gastell-nedd, a oedd yn sicr o’i ddiniweidrwydd, weld yr Ysgrifennydd Cartref, yr "
        "Arglwydd Melbourne, a thrwy’r Arglwydd Ganghellor, yr Arglwydd Brougham, cafodd oedi o bythefnos. Ni symudai "
        "Melbourne ymhellach.[[cite:f23a-dwb-dic]]",
        "Crogwyd Dic Penderyn yng ngharchar Caerdydd am wyth o’r gloch fore Sadwrn 13 Awst 1831, yn 23 oed meddid, gyda "
        "phedwar gweinidog Wesleaidd yn gwmni iddo, yn eu plith William Rowlands, Gwilym Lleyn. Drannoeth aeth ei angladd ar "
        "draws Bro Morgannwg, gan dyfu ar y ffordd, a chladdwyd ef ym mynwent y Santes Fair, Aberafan, lle bu ei frawd-yng-"
        "nghyfraith, y Parch. Morgan Howells, yn annerch y dorf y tu allan i wal y fynwent. Yn 1874 adroddodd y Parch. Evan "
        "Evans i ŵr ar ei wely angau yn America ddweud wrtho mai ef a glwyfodd Donald Black.[[cite:f23a-dwb-dic]]",
        "## Lewis the Huntsman",
        "Tra aeth Dic i’r crocbren, anfonwyd Lewsyn i ochr draw’r byd, a chyn hir tyfodd llawer o straeon i egluro pam. "
        "Dechreuodd y gyntaf gyda’i enw. Deallwyd enw’r heliwr glo, yr Heliwr, i olygu ‘the huntsman’ mor gynnar â rhifyn "
        "11 Mehefin 1831 o’r Cambrian, papur newydd Abertawe.[[cite:f23a-dwb-lewsyn]]",
        "O honno tyfodd eraill. Dywedai rhai i wŷr mawr ei achub am ei wasanaeth yn y maes hela; dywedai eraill ei fod yn fab "
        "i un o’r boneddigion. Rhoes yr hanesydd David Williams, yn y Bywgraffiadur Cymreig, ateb plaenach: er i Lewsyn gael "
        "ei farnu’n euog o ffeloniaeth, yr oedd y cyhuddiad yn ei erbyn yn llawer llai difrifol na’r cyhuddiad yn erbyn Dic "
        "Penderyn, ac mae hynny ynddo’i hun yn egluro’r gwahaniaeth rhyngddynt.[[cite:f23a-dwb-lewsyn]]",
        "Seiliodd Williams ei hanes ar gofrestr plwyf Penderyn, ar adroddiadau’r Cambrian o Fehefin i Awst 1831, ac ar Hanes "
        "Plwyf Penderyn gan David Davies, a gyhoeddwyd yn Aberdâr yn 1905.[[cite:f23a-dwb-lewsyn]]",
        "## Dau enw 1831",
        "Ni ddaethpwyd o hyd i ddyddiad marw Lewsyn. Ond ni wahanwyd dau enw 1831 byth wedyn. Mae’r Bywgraffiadur yn galw "
        "Lewsyn yn ‘haulier and revolutionary’ a Dic yn ‘miner and revolutionary martyr’, yr arweinydd a arbedwyd a’r cyfaill "
        "na chafodd ei arbed, ac mae pobl Merthyr yn cofio’r ddau gyda phawb a gododd am fara a chyflog teg y Mehefin "
        "hwnnw.[[cite:f23a-dwb-lewsyn,f23a-dwb-dic]]",
    ],
)

# ================================================================ events/the-new-testament-in-welsh
_c("f23a-nc-1567nt", ("Nation.Cymru", "Nation.Cymru"),
   "Yr Hen Iaith part forty three: Politics, Language and Religion – The 1567 New Testament (Jerry Hunter, 23 June 2024)",
   ("Nation.Cymru", "Nation.Cymru"),
   ("Salesbury’s plea in his introduction to Oll Synnwyr Pen Cymro (1547): ‘Pererindotwch yn droednoeth at ras y Brenin a’i "
    "Gyngor …’; twenty Protestant bishops at the Convocation of 1563, Richard Davies among them; the 1563 Act ordered the "
    "bishops of Wales and Hereford to see the Bible and Prayer Book made available in Welsh in their churches, a command, "
    "Hereford included because of its Welsh speakers; Davies made the palace at Abergwili a house of patronage where "
    "scholars gathered; they translated from the original Greek; Thomas Huet, Cambridge-educated, who held several offices in the bishopric of St Davids, translated significant parts; Salesbury’s own introduction was short, said it was not fit "
    "(‘nid gwiw’) to repeat the bishop, and called the faith ‘ffydd eu hen deidiau y Britaniaid gynt’.",
    "Ple Salesbury yn ei ragymadrodd i Oll Synnwyr Pen Cymro (1547): ‘Pererindotwch yn droednoeth at ras y Brenin a’i "
    "Gyngor …’; ugain o esgobion Protestannaidd yng Nghonfocasiwn 1563, Richard Davies yn eu plith; gorchmynnodd Deddf 1563 "
    "i esgobion Cymru a Henffordd sicrhau’r Beibl a’r Llyfr Gweddi yn Gymraeg yn eu heglwysi, gorchymyn, gyda Henffordd "
    "wedi’i chynnwys oherwydd ei siaradwyr Cymraeg; gwnaeth Davies y plas yn Abergwili yn dŷ nawdd lle casglodd ysgolheigion; "
    "cyfieithwyd o’r Roeg wreiddiol; Thomas Huet, a addysgwyd yng Nghaergrawnt ac a ddaliai sawl swydd yn esgobaeth Tyddewi, yn cyfieithu rhannau; byr oedd rhagymadrodd Salesbury, a ddywedodd ‘nid gwiw’ ailadrodd yr esgob, a galw’r "
    "ffydd yn ‘ffydd eu hen deidiau y Britaniaid gynt’."),
   "https://nation.cymru/culture/yr-hen-iaith-part-forty-three-politics-language-and-religion-the-1567-new-testament/")
_c("f23a-dwb-salesbury", ("DWB", "Y Bywgraffiadur"),
   "SALESBURY, WILLIAM (1520? – 1584?), scholar and chief translator of the first Welsh New Testament (W. Alun Mathias)", _DWB,
   ("His first rendering of Scripture was the Communion lessons, Kynniver llith a ban (1551); his plans were upset under "
    "Mary; his dictionary of 1547 was for teaching his countrymen English; Oll Synnwyr pen Kembero ygyd, a collection of "
    "proverbs, about 1547; his translation of the Scriptures laid the foundations of modern Welsh prose.",
    "Ei gyfieithiad cyntaf o’r Ysgrythur oedd llithoedd y Cymun, Kynniver llith a ban (1551); drysodd ei gynlluniau dan "
    "Mari; geiriadur 1547 i ddysgu Saesneg i’w gydwladwyr; Oll Synnwyr pen Kembero ygyd, casgliad o ddiarhebion, tua 1547; "
    "gosododd ei gyfieithiad o’r Ysgrythurau sylfeini rhyddiaith Gymraeg fodern."),
   "https://biography.wales/article/s-SALE-WIL-1520")

ADD["event:The New Testament in Welsh"] = dict(
    en=[
        "## A Plea Twenty Years Before",
        "Every one of those Bibles goes back to a plea made twenty years before 1567. In 1547, in the introduction to Oll "
        "Synnwyr Pen Kembero Ygyd, his book of Welsh proverbs, William Salesbury urged his readers to go barefoot on "
        "pilgrimage to the King and his Council to ask leave to have the Holy Scripture in their own language: "
        "‘Pererindotwch yn droednoeth at ras y Brenin a’i Gyngor i ddeisyf cael cennad i gael yr Yscrythur Lân yn eich "
        "iaith.’[[cite:f23a-nc-1567nt]]",
        "Salesbury did not only plead. His dictionary of 1547 taught his fellow Cymry English, and in 1551 he printed "
        "Kynniver Llith a Ban, a translation of the lessons read at the Communion service, his first rendering of the "
        "scriptures into Cymraeg. Then the return of the old faith under Queen Mary set his plans aside for a time.[[cite:f23a-dwb-salesbury]]",
        "## The Act of 1563",
        "Under Elizabeth the exiles came home, and in 1563 twenty Protestant bishops met in Convocation to shape the church "
        "of the new reign. Richard Davies, bishop of St Davids, was one of them. That same year an Act ordered the bishops of "
        "Wales and of Hereford to see that the Bible and the Book of Common Prayer were put into Cymraeg and made available "
        "in the churches of their dioceses.[[cite:f23a-nc-1567nt]]",
        "The Act did not merely allow a Welsh Bible; it commanded one. And Hereford was named beside the four Welsh sees "
        "because enough people there still spoke only Cymraeg, well beyond the border of Wales.[[cite:f23a-nc-1567nt]]",
        "## The Scholars of Abergwili",
        "For centuries the houses of the gentry had been homes of patronage for the poets. Davies made his palace at "
        "Abergwili a house of patronage for learning, where a number of scholars gathered to translate the scriptures, "
        "Salesbury among them. Following the scholars’ rule of going back to the sources, they translated the New "
        "Testament from the original Greek into Cymraeg. Beside Salesbury and the bishop worked Thomas Huet, a clergyman "
        "educated at Cambridge who held several offices in the diocese of St Davids, and each of the three took his own "
        "share of the books.[[cite:f23a-nc-1567nt]]",
        "Both men wrote an introduction for the book. Salesbury’s was short and simple. It was not fitting, he wrote, ‘nid "
        "gwiw’, for him to repeat what the bishop set out at length in his own letter, but in a few words he told the Cymry "
        "that the faith of the book was ‘ffydd eu hen deidiau y Britaniaid gynt’, the faith of their forefathers, the old "
        "Britons.[[cite:f23a-nc-1567nt]]",
        "## The Plea Answered",
        "So the book of 7 October 1567 answered the plea of 1547. Salesbury had asked his people to walk barefoot to the "
        "King for the scriptures; twenty years later he and the bishop put the New Testament into their hands in their own "
        "language, and with it, in the words of his biographer, laid the foundations of modern Welsh prose.[[cite:f23a-dwb-salesbury]]",
    ],
    cy=[
        "## Ple ugain mlynedd ynghynt",
        "Mae pob un o’r Beiblau hynny’n mynd yn ôl at ble a wnaed ugain mlynedd cyn 1567. Yn 1547, yn y rhagymadrodd i Oll "
        "Synnwyr Pen Kembero Ygyd, ei lyfr o ddiarhebion Cymraeg, anogodd William Salesbury ei ddarllenwyr i fynd ar "
        "bererindod yn droednoeth at y Brenin a’i Gyngor i ofyn caniatâd i gael yr Ysgrythur Lân yn eu hiaith eu hunain: "
        "‘Pererindotwch yn droednoeth at ras y Brenin a’i Gyngor i ddeisyf cael cennad i gael yr Yscrythur Lân yn eich "
        "iaith.’[[cite:f23a-nc-1567nt]]",
        "Nid pledio’n unig a wnaeth Salesbury. Dysgodd ei eiriadur yn 1547 Saesneg i’w gyd-Gymry, ac yn 1551 argraffodd "
        "Kynniver Llith a Ban, cyfieithiad o’r llithoedd a ddarllenid yng ngwasanaeth y Cymun, ei gyfieithiad cyntaf o’r "
        "Ysgrythurau i’r Gymraeg. Yna rhoes dychwelyd yr hen ffydd dan y Frenhines Mari ei gynlluniau o’r neilltu am "
        "gyfnod.[[cite:f23a-dwb-salesbury]]",
        "## Deddf 1563",
        "Dan Elisabeth daeth yr alltudion adref, ac yn 1563 cyfarfu ugain o esgobion Protestannaidd mewn Confocasiwn i "
        "lunio eglwys y teyrnasiad newydd. Roedd Richard Davies, esgob Tyddewi, yn un ohonynt. Yr un flwyddyn gorchmynnodd "
        "Deddf i esgobion Cymru a Henffordd sicrhau bod y Beibl a’r Llyfr Gweddi Gyffredin yn cael eu troi i’r Gymraeg a’u "
        "rhoi ar gael yn eglwysi eu hesgobaethau.[[cite:f23a-nc-1567nt]]",
        "Nid caniatáu Beibl Cymraeg yn unig a wnâi’r Ddeddf; roedd yn ei orchymyn. Ac enwyd Henffordd ochr yn ochr â’r "
        "pedair esgobaeth Gymreig am fod digon o bobl yno o hyd yn siarad Cymraeg yn unig, ymhell y tu hwnt i ffin "
        "Cymru.[[cite:f23a-nc-1567nt]]",
        "## Ysgolheigion Abergwili",
        "Am ganrifoedd bu plastai’r uchelwyr yn gartrefi nawdd i’r beirdd. Gwnaeth Davies ei blas yn Abergwili yn dŷ nawdd "
        "i ddysg, lle casglodd nifer o ysgolheigion i gyfieithu’r Ysgrythurau, Salesbury yn eu plith. Gan ddilyn rheol yr "
        "ysgolheigion o fynd yn ôl at y ffynonellau, cyfieithwyd y Testament Newydd o’r Roeg wreiddiol i’r Gymraeg. Gyda Salesbury a’r esgob gweithiai Thomas Huet, "
        "clerigwr a addysgwyd yng Nghaergrawnt ac a ddaliai sawl swydd yn esgobaeth Tyddewi, a chymerodd pob un o’r tri "
        "ei gyfran ei hun o’r llyfrau.[[cite:f23a-nc-1567nt]]",
        "Ysgrifennodd y ddau ragymadrodd i’r llyfr. Un byr a syml oedd un Salesbury. Nid oedd yn weddus, meddai, ‘nid "
        "gwiw’, iddo ailadrodd yr hyn a osododd yr esgob yn helaeth yn ei lythyr ei hun, ond mewn ychydig eiriau dywedodd "
        "wrth y Cymry mai ffydd y llyfr oedd ‘ffydd eu hen deidiau y Britaniaid gynt’.[[cite:f23a-nc-1567nt]]",
        "## Ateb i’r ple",
        "Felly atebodd llyfr 7 Hydref 1567 ble 1547. Roedd Salesbury wedi gofyn i’w bobl gerdded yn droednoeth at y Brenin "
        "am yr Ysgrythurau; ugain mlynedd yn ddiweddarach rhoes ef a’r esgob y Testament Newydd yn eu dwylo yn eu hiaith eu "
        "hunain, a chyda hynny, yng ngeiriau ei gofiannydd, osod sylfeini rhyddiaith Gymraeg fodern.[[cite:f23a-dwb-salesbury]]",
    ],
)

# ================================================================ people/richard-davies
_c("f23a-nc-epistol", ("Nation.Cymru", "Nation.Cymru"),
   "Yr Hen Iaith part forty four: Richard Davies’ introduction to the 1567 New Testament (Jerry Hunter, 14 July 2024)",
   ("Nation.Cymru", "Nation.Cymru"),
   ("Quotes the Epistol: ‘galw ith cof y gollet a gavas y Cymru am eu llyfray’; the art, histories, genealogies and Holy "
    "Scripture the Welsh once had; ‘Can ys pan oystynget Cymru tan goron Loygr trwy nerth arfeu, diammay ddistrowio llawer oy "
    "llyfray hwynt yn hynny o trin’, translated ‘For when Wales was subjugated under the crown of England by strength of "
    "arms, it is certain that many of their books were destroyed in that battle’; the Britons received their Christianity "
    "pure from Joseph of Arimathea; Scripture in their language to regain it; ‘deffro ditha bellach Gymro glan …’, "
    "translated ‘awake now, good Welshman, my dear and my kind brother in Jesus Christ … don’t look down, look up to the "
    "place from whence you came’; cites Taliesin and Myrddin Wyllt, ‘un o’r hen feirdd Cymru’, ‘os hen bot ynghylch mil o "
    "vlynyddeu’; a passionate appeal to Welsh pride, perhaps one of the most memorable pieces of 16th-century Welsh prose.",
    "Dyfynnu’r Epistol: ‘galw ith cof y gollet a gavas y Cymru am eu llyfray’; y gelfyddyd, yr hanesion, yr achau a’r "
    "Ysgrythur Lân a fu gan y Cymry; ‘Can ys pan oystynget Cymru tan goron Loygr trwy nerth arfeu, diammay ddistrowio llawer "
    "oy llyfray hwynt yn hynny o trin’; derbyniodd y Brytaniaid eu Cristnogaeth yn bur gan Joseff o Arimathea; yr Ysgrythur "
    "yn eu hiaith i’w hadennill; ‘deffro ditha bellach Gymro glan …’; dyfynnu Taliesin a Myrddin Wyllt, ‘un o’r hen feirdd "
    "Cymru’, ‘os hen bot ynghylch mil o vlynyddeu’; apêl angerddol at falchder Cymreig, efallai un o ddarnau mwyaf cofiadwy "
    "rhyddiaith Gymraeg yr unfed ganrif ar bymtheg."),
   "https://nation.cymru/culture/yr-hen-iaith-part-forty-four-richard-davies-introduction-to-the-1567-new-testament/")
_c("f23a-dwb-rdavies", ("DWB", "Y Bywgraffiadur"),
   "DAVIES, RICHARD (1501? – 1581), bishop and biblical translator (Glanmor Williams)", _DWB,
   ("He maintained learning and hospitality at his palace and was a generous patron of poets; he invited Salesbury to "
    "Abergwili after the Act of 1563 and wrote the prefatory Epistol at y Cembru for the New Testament of 1567.",
    "Cynhaliodd ddysg a lletygarwch yn ei blas ac roedd yn noddwr hael i’r beirdd; gwahoddodd Salesbury i Abergwili wedi "
    "Deddf 1563 ac ysgrifennodd yr Epistol at y Cembru yn rhagymadrodd i Destament Newydd 1567."),
   "https://biography.wales/article/s-DAVI-RIC-1501")

ADD["person:richard-davies"] = dict(
    en=[
        "## The Books That Were Lost",
        "The New Testament on which Morgan built opened with the bishop’s own voice. In his Epistol at y Cembru, the Letter "
        "to the Cymry, Davies asked his readers ‘galw ith cof y gollet a gavas y Cymru am eu llyfray’, to call to mind the "
        "loss of their books which the Cymry had suffered.[[cite:f23a-nc-epistol]]",
        "Once, he wrote, the Cymry had their art, their histories, their genealogies and their Holy Scripture, and all of "
        "Wales had been robbed of them. In Professor Jerry Hunter’s translation of his words: ‘For when Wales was "
        "subjugated under the crown of England by strength of arms, it is certain that many of their books were destroyed "
        "in that battle.’ Davies chose his words with care, to stir the pride of the Cymry in what they had been.[[cite:f23a-nc-epistol]]",
        "## The Faith of the Old Britons",
        "The last of those lost treasures was the one his book gave back. The Britons, Davies wrote, had kept their "
        "Christianity pure and uncorrupted, as they had received it from Joseph of Arimathea, disciple of Christ: ‘Y "
        "Brytaniait a gadwasai eu Christynogaeth yn bur ac yn ddilwgr … mal i derbyniesynt gan Ioseph o Aramathya dyscipl "
        "Christ.’ In the scriptures in their own language, he told the Cymry, they could win back the faith of their "
        "forefathers.[[cite:f23a-nc-epistol]]",
        "Here Davies wrote as a Protestant bishop of his age, and wove his history together with a passionate appeal to "
        "Welsh pride. Professor Hunter counts the letter perhaps one of the most memorable pieces of Welsh prose of the "
        "sixteenth century.[[cite:f23a-nc-epistol]]",
        "## ‘Awake Now, Good Welshman’",
        "The letter called to every reader in turn: ‘deffro ditha bellach Gymro glan, fy annwyl, a’m caredig frawd yng "
        "Nghrist Iesu … paid ag edrych i’r llawr, tremia i fyny tua’r lle i’th hanyw’. In Professor Hunter’s English: "
        "‘awake now, good Welshman, my dear and my kind brother in Jesus Christ … don’t look down, look up to the place from "
        "whence you came’.[[cite:f23a-nc-epistol]]",
        "Davies called on the oldest masters of Welsh poetry too, Taliesin and Myrddin Wyllt. Myrddin, he wrote, was ‘un o’r "
        "hen feirdd Cymru’, one of the old bards of Wales, and he added with a smile, ‘os hen bot ynghylch mil o "
        "vlynyddeu’, if being about a thousand years old is old. So even while he mourned the books that were lost, he "
        "showed his readers with pride how much of the old learning had come down to them.[[cite:f23a-nc-epistol]]",
        "## Scholar, Bishop and Patron",
        "In the letter the scholar, the bishop and the patron of poets meet. The man who kept learning and an open table "
        "for the bards at Abergwili, and who brought Salesbury there to translate the scriptures, wrote at the front of the "
        "first Welsh New Testament not for the learned alone but for the whole nation of the Cymry.[[cite:f23a-dwb-rdavies]]",
    ],
    cy=[
        "## Y llyfrau a gollwyd",
        "Agorai’r Testament Newydd yr adeiladodd Morgan arno â llais yr esgob ei hun. Yn ei Epistol at y Cembru, gofynnodd "
        "Davies i’w ddarllenwyr ‘galw ith cof y gollet a gavas y Cymru am eu llyfray’, i gofio’r golled o’u llyfrau a "
        "ddioddefodd y Cymry.[[cite:f23a-nc-epistol]]",
        "Unwaith, meddai, roedd gan y Cymry eu celfyddyd, eu hanesion, eu hachau a’u Hysgrythur Lân, ac anrheithiwyd Cymru "
        "gyfan ohonynt. Yn ei eiriau ef ei hun: ‘Can ys pan oystynget Cymru tan goron Loygr trwy nerth arfeu, diammay "
        "ddistrowio llawer oy llyfray hwynt yn hynny o trin.’ Dewisodd Davies ei eiriau’n ofalus, i ddeffro balchder y "
        "Cymry yn yr hyn a fuont.[[cite:f23a-nc-epistol]]",
        "## Ffydd yr hen Frytaniaid",
        "Y trysor olaf o’r rhai a gollwyd oedd yr un a roddai ei lyfr yn ôl. Roedd y Brytaniaid, meddai Davies, wedi cadw eu "
        "Cristnogaeth yn bur ac yn ddilwgr, fel y derbyniasant hi gan Joseff o Arimathea, disgybl Crist: ‘Y Brytaniait a "
        "gadwasai eu Christynogaeth yn bur ac yn ddilwgr … mal i derbyniesynt gan Ioseph o Aramathya dyscipl Christ.’ Yn yr "
        "Ysgrythurau yn eu hiaith eu hunain, meddai wrth y Cymry, gallent ennill yn ôl ffydd eu cyndadau.[[cite:f23a-nc-epistol]]",
        "Yma ysgrifennai Davies fel esgob Protestannaidd ei oes, a phlethodd ei hanes ag apêl angerddol at falchder y "
        "Cymry. Mae’r Athro Jerry Hunter yn cyfrif y llythyr efallai yn un o ddarnau mwyaf cofiadwy rhyddiaith Gymraeg yr "
        "unfed ganrif ar bymtheg.[[cite:f23a-nc-epistol]]",
        "## ‘Deffro ditha bellach Gymro glan’",
        "Galwai’r llythyr ar bob darllenydd yn ei dro: ‘deffro ditha bellach Gymro glan, fy annwyl, a’m caredig frawd yng "
        "Nghrist Iesu … paid ag edrych i’r llawr, tremia i fyny tua’r lle i’th hanyw’. Dyna alwad ar y Cymro i godi ei "
        "olygon at y lle y daeth ohono.[[cite:f23a-nc-epistol]]",
        "Galwodd Davies hefyd ar feistri hynaf barddoniaeth Gymraeg, Taliesin a Myrddin Wyllt. Roedd Myrddin, meddai, yn "
        "‘un o’r hen feirdd Cymru’, ac ychwanegodd â gwên, ‘os hen bot ynghylch mil o vlynyddeu’. Felly, hyd yn oed wrth "
        "alaru am y llyfrau a gollwyd, dangosodd i’w ddarllenwyr yn falch faint o’r hen ddysg a ddaethai i lawr "
        "atynt.[[cite:f23a-nc-epistol]]",
        "## Ysgolhaig, esgob a noddwr",
        "Yn y llythyr mae’r ysgolhaig, yr esgob a noddwr y beirdd yn cyfarfod. Ysgrifennodd y gŵr a gynhaliai ddysg a bwrdd "
        "agored i’r beirdd yn Abergwili, ac a ddaeth â Salesbury yno i gyfieithu’r Ysgrythurau, ar flaen y Testament Newydd "
        "Cymraeg cyntaf nid i’r dysgedig yn unig ond i holl genedl y Cymry.[[cite:f23a-dwb-rdavies]]",
    ],
)

# ================================================================ battles/llansteffan
_c("f23a-lloyd2-1189", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, p. 574: the Lord Rhys’s rising of 1189", _LLOYD2,
   ("On Henry II’s death the Lord Rhys raided the foreign settlements of the south, Rhos, Penfro, Gower and Carnwyllion; "
    "the castles of Laugharne and Llanstephan were taken in the first wild onslaught, their garrisons offering no "
    "resistance, though both were lost later; the royal stronghold of Carmarthen was closely besieged.",
    "Wedi marw Harri II ymosododd yr Arglwydd Rhys ar wladfeydd estron y de, Rhos, Penfro, Gŵyr a Charnwyllion; cymerwyd "
    "cestyll Talacharn a Llansteffan yn y rhuthr cyntaf heb i’w gwarchodlu wrthsefyll, er i’r ddau gael eu colli wedyn; "
    "gwarchaewyd yn dynn ar gaer frenhinol Caerfyrddin."), _L2URL)
_c("f23a-lloyd2-1215", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 647–648: Llywelyn’s campaign in the south, December 1215", _LLOYD2,
   ("Early in December 1215 Llywelyn came into south Wales with an army from every Welsh state that kept its independence, "
    "the first time he had led all the rulers of Wales to battle; on the 8th he attacked Carmarthen, for seventy years the "
    "centre of royal power in the Tywi valley, which surrendered in five days; he then made himself master with little ado "
    "of Kidwelly, Llanstephan, St Clears, Laugharne, Narberth and Newport; on the 26th Cardigan and Cilgerran were taken; "
    "the chronicler says the Welsh returned joyfully, while the French ‘wandered hither and thither like birds in "
    "melancholy wise’.",
    "Yn gynnar ym mis Rhagfyr 1215 daeth Llywelyn i’r De gyda byddin o bob gwladwriaeth Gymreig a gadwai ei hannibyniaeth, "
    "y tro cyntaf iddo arwain holl dywysogion Cymru i ryfel; ar yr 8fed ymosododd ar Gaerfyrddin, canolfan grym y brenin yn "
    "nyffryn Tywi ers saith deg mlynedd, a ildiodd ymhen pum diwrnod; yna meistrolodd yn ddidrafferth Gydweli, Llansteffan, "
    "Sanclêr, Talacharn, Arberth a Threfdraeth; ar y 26ain cymerwyd Aberteifi a Chilgerran; dywed y croniclydd i’r Cymry "
    "ddychwelyd yn llawen, a’r Ffrancod yn crwydro yma ac acw fel adar trist."), _L2URL)
_c("f23a-lloyd2-1257", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, p. 721: after Cymerau, 1257", _LLOYD2,
   ("At Cymerau the king’s expedition and its leader were overwhelmed; the Welsh made haste to reap the fruits of their "
    "victory: the castles of Laugharne, Llanstephan and Narberth were carried by storm, and at midsummer Llywelyn again "
    "came south to direct operations; he ravaged Cemais and seized Newport, raided Rhos and threatened Haverford, and in mid-July destroyed Earl Richard’s castle of Llangynwyd in Glamorgan, before returning north to meet the king’s expedition.",
    "Yng Nghymerau gorchfygwyd llu’r brenin a’i arweinydd; brysiodd y Cymry i fedi ffrwyth eu buddugoliaeth: cymerwyd "
    "cestyll Talacharn, Llansteffan ac Arberth drwy ymosod, ac ar ganol haf daeth Llywelyn i’r de eto i gyfarwyddo’r rhyfel; anrheithiodd Gemais a chipio Trefdraeth, ymosod ar Ros a bygwth Hwlffordd, a chanol Gorffennaf dinistrio castell yr Iarll Richard yn Llangynwyd, cyn dychwelyd i’r gogledd."), _L2URL)
_c("f23a-lloyd2-ferry", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, p. 428, note: the ferry at Llanstephan", _LLOYD2,
   ("There is no evidence of a bridge at Carmarthen in the early Middle Ages; Giraldus crossed the ferry at Llanstephan.",
    "Nid oes tystiolaeth o bont yng Nghaerfyrddin yn yr Oesoedd Canol cynnar; croesodd Gerallt ar y fferi yn Llansteffan."), _L2URL)
_c("f23a-cadw-llansteffan", ("Cadw", "Cadw"), "Castell Llansteffan", ("Cadw", "Cadw"),
   ("Llansteffan controlled an important river crossing and occupies a site defended since prehistoric times; its rough "
    "stone walls, from the late 12th century, enclose an Iron Age promontory fort occupied in 600 BC; its massive "
    "twin-towered gatehouse was built around 1280.",
    "Rheolai Llansteffan groesfan bwysig ar yr afon ac mae ar safle a amddiffynnwyd ers y cyfnod cynhanesyddol; mae ei "
    "muriau cerrig garw, o ddiwedd y 12fed ganrif, yn amgáu caer bentir o Oes yr Haearn y bu pobl yn byw ynddi yn 600 CC; "
    "codwyd ei borthdy mawr â dau dŵr tua 1280."),
   "https://cadw.gov.wales/visit/places-to-visit/llansteffan-castle")

ADD["battle:llansteffan"] = dict(
    en=[
        "## Taken in the First Onslaught",
        "J. E. Lloyd tells more of that rising of 1189. As soon as the Lord Rhys heard that Henry II was dead, he raided the "
        "foreign settlements of the south, Rhos, Penfro, Gower and Carnwyllion. The castles of Laugharne and Llansteffan were "
        "taken in the first wild onslaught, their garrisons offering no resistance, and the royal stronghold of Carmarthen "
        "was closely besieged. Both castles were lost again before long, but the house of Deheubarth had shown once more "
        "that the rock above the Tywi could be won.[[cite:f23a-lloyd2-1189]]",
        "## Llywelyn Comes South, 1215",
        "A generation later Llansteffan fell to the greatest prince of the age. Early in December 1215 Llywelyn ab Iorwerth "
        "came into south Wales at the head of an army gathered from every Welsh land that kept its freedom, with the princes "
        "of the south beside him. It was the first time he had led all the rulers of Wales to battle, and his first "
        "campaign as a war-leader in the south.[[cite:f23a-lloyd2-1215]]",
        "On the 8th he attacked Carmarthen, for seventy years the centre of royal power in the Tywi valley, and in five days "
        "it surrendered to him. After that, Lloyd writes, he made himself master with little trouble of the castles of "
        "Kidwelly, Llansteffan, St Clears, Laugharne, Narberth and Newport, and on 26 December Cardigan and Cilgerran fell "
        "too. The chronicler tells with pride how the Cymry returned joyfully to their homes, while the French, driven out "
        "of all their holds, ‘wandered hither and thither like birds in melancholy wise’.[[cite:f23a-lloyd2-1215]]",
        "## After Cymerau, 1257",
        "The castle was won again in the next great Welsh war. In 1257 the king’s expedition into Ystrad Tywi was "
        "overwhelmed at Cymerau, with its leader, and the Cymry made haste to reap the fruits of their victory. The castles "
        "of Laugharne, Llansteffan and Narberth were carried by storm, and at midsummer Llywelyn ap Gruffudd came south "
        "himself to lead the war.[[cite:f23a-lloyd2-1257]]",
        "That summer, Lloyd writes, the prince ravaged Cemais and seized its castle of Newport, raided Rhos and threatened Haverford, and in the middle of July attacked Glamorgan and destroyed Earl Richard’s castle of Llangynwyd, before going home to meet the king’s army in the north.[[cite:f23a-lloyd2-1257]]",
        "## The Castle on the Headland",
        "All those sieges were fought over the same headland. Cadw says that Llansteffan controlled an important river "
        "crossing and stands on a site defended since prehistoric times. Its rough stone walls, from the late twelfth "
        "century, enclose an Iron Age promontory fort occupied in 600 BC, and its massive twin-towered gatehouse was built "
        "about 1280.[[cite:f23a-cadw-llansteffan]]",
        "The crossing mattered. Lloyd found no sign of a bridge at Carmarthen in the early Middle Ages, and noted that Gerald "
        "of Wales crossed the Tywi by the ferry at Llansteffan. So the castle that the young Maredudd held against the "
        "ladders in 1146 kept watch over the way across the river, and the princes of Wales won it back in 1189, in 1215 "
        "and in 1257.[[cite:f23a-lloyd2-ferry]]",
    ],
    cy=[
        "## Ei gymryd yn y rhuthr cyntaf",
        "Mae J. E. Lloyd yn dweud mwy am wrthryfel 1189. Cyn gynted ag y clywodd yr Arglwydd Rhys fod Harri II wedi marw, "
        "ymosododd ar wladfeydd estron y de, Rhos, Penfro, Gŵyr a Charnwyllion. Cymerwyd cestyll Talacharn a Llansteffan yn "
        "y rhuthr gwyllt cyntaf, heb i’w gwarchodlu wrthsefyll, a gwarchaewyd yn dynn ar gaer frenhinol Caerfyrddin. Collwyd "
        "y ddau gastell eto cyn hir, ond roedd tŷ Deheubarth wedi dangos unwaith eto y gellid ennill y graig uwchben "
        "Tywi.[[cite:f23a-lloyd2-1189]]",
        "## Llywelyn yn dod i’r de, 1215",
        "Genhedlaeth yn ddiweddarach syrthiodd Llansteffan i dywysog mwyaf yr oes. Yn gynnar ym mis Rhagfyr 1215 daeth "
        "Llywelyn ab Iorwerth i’r De ar ben byddin a gasglwyd o bob gwlad Gymreig a gadwai ei rhyddid, gyda thywysogion y de "
        "wrth ei ochr. Dyma’r tro cyntaf iddo arwain holl dywysogion Cymru i ryfel, a’i ymgyrch gyntaf fel arweinydd rhyfel "
        "yn y de.[[cite:f23a-lloyd2-1215]]",
        "Ar yr 8fed ymosododd ar Gaerfyrddin, canolfan grym y brenin yn nyffryn Tywi ers saith deg mlynedd, ac ymhen pum "
        "diwrnod ildiodd iddo. Wedi hynny, medd Lloyd, meistrolodd yn ddidrafferth gestyll Cydweli, Llansteffan, Sanclêr, "
        "Talacharn, Arberth a Threfdraeth, ac ar 26 Rhagfyr syrthiodd Aberteifi a Chilgerran hefyd. Mae’r croniclydd yn "
        "adrodd yn falch i’r Cymry ddychwelyd yn llawen i’w cartrefi, tra crwydrai’r Ffrancod, wedi’u gyrru o’u holl "
        "amddiffynfeydd, yma ac acw fel adar trist.[[cite:f23a-lloyd2-1215]]",
        "## Wedi Cymerau, 1257",
        "Enillwyd y castell eto yn y rhyfel Cymreig mawr nesaf. Yn 1257 gorchfygwyd llu’r brenin yn Ystrad Tywi yng "
        "Nghymerau, a’i arweinydd gydag ef, a brysiodd y Cymry i fedi ffrwyth eu buddugoliaeth. Cymerwyd cestyll Talacharn, "
        "Llansteffan ac Arberth drwy ymosod, ac ar ganol haf daeth Llywelyn ap Gruffudd ei hun i’r de i arwain y "
        "rhyfel.[[cite:f23a-lloyd2-1257]]",
        "Yr haf hwnnw, medd Lloyd, anrheithiodd y tywysog Gemais a chipio’i gastell yn Nhrefdraeth, ymosod ar Ros a bygwth Hwlffordd, ac yng nghanol Gorffennaf ymosod ar Forgannwg a dinistrio castell yr Iarll Richard yn Llangynwyd, cyn mynd adref i wynebu byddin y brenin yn y gogledd.[[cite:f23a-lloyd2-1257]]",
        "## Y castell ar y pentir",
        "Ymladdwyd yr holl warchaeau hynny dros yr un pentir. Dywed Cadw fod Llansteffan yn rheoli croesfan bwysig ar yr "
        "afon a’i fod ar safle a amddiffynnwyd ers y cyfnod cynhanesyddol. Mae ei furiau cerrig garw, o ddiwedd y ddeuddegfed "
        "ganrif, yn amgáu caer bentir o Oes yr Haearn y bu pobl yn byw ynddi yn 600 CC, a chodwyd ei borthdy mawr â dau dŵr tua "
        "1280.[[cite:f23a-cadw-llansteffan]]",
        "Roedd y groesfan yn bwysig. Ni chafodd Lloyd unrhyw arwydd o bont yng Nghaerfyrddin yn yr Oesoedd Canol cynnar, a "
        "nododd i Gerallt Gymro groesi Tywi ar y fferi yn Llansteffan. Felly cadwodd y castell a ddaliodd Maredudd ifanc yn "
        "erbyn yr ysgolion yn 1146 wyliadwriaeth dros y ffordd ar draws yr afon, ac enillodd tywysogion Cymru ef yn ôl yn "
        "1189, yn 1215 ac yn 1257.[[cite:f23a-lloyd2-ferry]]",
    ],
)

# ================================================================ events/the-red-dragon-made-official
_c("f23a-hansard-1959", ("Hansard", "Hansard"), "Welsh Flag, HC Deb 23 February 1959 vol 600 cc121–2W",
   ("Hansard, House of Commons written answers", "Hansard, atebion ysgrifenedig Tŷ’r Cyffredin"),
   ("Mr Gower asked the Minister of Housing and Local Government and Minister for Welsh Affairs for a statement on the "
    "Welsh flag; Mr H. Brooke replied that in March 1953 the Queen approved that the Red Dragon Badge, appointed a Royal "
    "Badge for Wales over 150 years before, be honourably augmented; the Queen now directed that only the Red Dragon on a "
    "green and white flag, not the flag carrying the augmented badge, be flown on Government buildings in Wales and, where "
    "appropriate, in London; the Minister of Works would make arrangements; the augmented badge would continue in use for "
    "other purposes.",
    "Gofynnodd Mr Gower i’r Gweinidog Tai a Llywodraeth Leol a Gweinidog Materion Cymreig am ddatganiad ar faner Cymru; "
    "atebodd Mr H. Brooke i’r Frenhines gymeradwyo ym Mawrth 1953 ychwanegiad anrhydeddus at Fathodyn y Ddraig Goch, "
    "bathodyn brenhinol Cymru ers dros 150 mlynedd; yn awr gorchmynnodd mai’r Ddraig Goch ar faner werdd a gwyn yn unig, "
    "nid y faner â’r bathodyn estynedig, a chwifid ar adeiladau’r Llywodraeth yng Nghymru a, lle bo’n briodol, yn Llundain; "
    "byddai’r Gweinidog Gwaith yn trefnu; byddai’r bathodyn estynedig yn dal mewn defnydd at ddibenion eraill."),
   "https://api.parliament.uk/historic-hansard/written-answers/1959/feb/23/welsh-flag")
_c("f23a-dwb-deio", ("DWB", "Y Bywgraffiadur"), "DEIO ap IEUAN DU (fl. 1460–1480), poet (Thomas Parry)", _DWB,
   ("His home was in Creuddyn, Ceredigion; he sang to noble families of Glamorgan, Ceredigion, Meirionnydd and "
    "Denbighshire; his most interesting patron was Gruffydd Fychan of Cors-y-gedol, one of Jasper Tudor’s most ardent "
    "supporters in 1460–8; he wrote the line ‘y ddraig goch ddyry cychwyn’ in a cywydd asking Siôn ap Rhys of Glyn Nedd "
    "for the gift of a bull.",
    "Roedd ei gartref yn y Creuddyn, Ceredigion; canodd i deuluoedd bonheddig Morgannwg, Ceredigion, Meirionnydd a "
    "Sir Ddinbych; ei noddwr mwyaf diddorol oedd Gruffudd Fychan o Gors-y-gedol, un o gefnogwyr selocaf Siasbar Tudur yn "
    "1460–8; ef biau’r llinell ‘y ddraig goch ddyry cychwyn’, mewn cywydd i ofyn tarw gan Siôn ap Rhys o Lyn-nedd."),
   "https://biography.wales/article/s-DEIO-ABI-1460")
_c("f23a-kingsford-1501", ("Chronicles of London", "Chronicles of London"),
   "Chronicles of London, Vitellius A XVI, 1501, with the editor’s notes",
   ("ed. C. L. Kingsford, Oxford, 1905", "gol. C. L. Kingsford, Rhydychen, 1905"),
   ("The pageants for Catherine of Aragon’s reception in 1501: the fourth built on four pillars bearing the Red Dragon, the "
    "White Hart, the Red Lion rampant and the White Greyhound, with a great wheel and a chair for Arthur, named the Sphere "
    "of the Sun as ‘appropriate to the Prynce of Englond’; the fifth with a great red rose as high as a man, with the "
    "greyhound and dragon as supporters; at the tournament the Earl of Essex came in covered in a mountain, ‘and a Reed "
    "Dragon drawyng the said Mounteyn’.",
    "Pasiantau croesawu Catrin o Aragon yn 1501: y pedwerydd ar bedair colofn yn dwyn y Ddraig Goch, yr Hydd Gwyn, y Llew "
    "Coch a’r Milgi Gwyn, gydag olwyn fawr a chadair i Arthur, a elwid Cylch yr Haul fel un ‘appropriate to the Prynce of "
    "Englond’; y pumed â rhosyn coch mawr cyn daled â dyn, a’r milgi a’r ddraig yn ei gynnal; yn y twrnamaint daeth Iarll "
    "Essex i mewn wedi’i guddio mewn mynydd, ‘and a Reed Dragon drawyng the said Mounteyn’."),
   "https://archive.org/details/chroniclesoflond00kinguoft")

ADD["event:The red dragon made official"] = dict(
    en=[
        "## The Question in the Commons",
        "Long before the films, the dragon’s place was settled by a question in Parliament. On 23 February 1959 Mr Gower "
        "asked the Minister of Housing and Local Government and Minister for Welsh Affairs to make a statement on the Welsh "
        "flag. Henry Brooke answered with the Queen’s command: from then on only the Red Dragon on a green and white flag, "
        "and not the flag carrying the augmented Royal Badge, would fly on government buildings in Wales and, where "
        "fitting, in London.[[cite:f23a-hansard-1959]]",
        "Brooke reminded the House of what had gone before. The Red Dragon Badge had been appointed as a Royal Badge for Wales more than 150 years earlier, and in March 1953 the Queen had approved that it should be honourably augmented, and that on a flag it might be shown with or without the augmentation.[[cite:f23a-hansard-1959]]",
        "The Minister of Works was to make the arrangements. The augmented badge was not done away with: it would, Brooke "
        "said, continue in use for other purposes. But on the buildings of the nation it was the dragon on green and white "
        "that would fly.[[cite:f23a-hansard-1959]]",
        "## The Poet’s Line",
        "The dragon on that flag had long been a beast of Welsh poetry. The poet Deio ab Ieuan Du, who flourished between "
        "about 1460 and 1480 and made his home in Creuddyn in Ceredigion, wrote the famous line ‘y ddraig goch ddyry "
        "cychwyn’, that the red dragon will lead the way. It comes in a cywydd asking Siôn ap Rhys of Glyn-nedd for the "
        "gift of a bull.[[cite:f23a-dwb-deio]]",
        "Deio sang for noble families in Glamorgan, Ceredigion, Meirionnydd and Denbighshire. His most interesting patron, "
        "says the Dictionary of Welsh Biography, was Gruffudd Fychan of Corsygedol, one of Jasper Tudor’s most ardent "
        "supporters in the years 1460 to 1468. So the poet’s line was born among the men who stood by the house of Tudor in "
        "the years before Bosworth.[[cite:f23a-dwb-deio]]",
        "## A Prince’s Welcome in 1501",
        "After Bosworth the dragon stood in the streets of London itself. When Catherine of Aragon came in 1501 to marry the "
        "king’s son Arthur, the city built pageants to greet her. One, the Sphere of the Sun, was called ‘appropriate to "
        "the Prynce of Englond’, and it was built on four pillars bearing the Red Dragon, the White Hart, the Red Lion and "
        "the White Greyhound, with a chair for Arthur in the midst of a great wheel.[[cite:f23a-kingsford-1501]]",
        "Another pageant had in front a great red rose as high as a man, with the greyhound and the dragon as its "
        "supporters. And at the tournament the Earl of Essex rode in hidden inside a mountain, ‘and a Reed Dragon drawyng "
        "the said Mounteyn’.[[cite:f23a-kingsford-1501]]",
        "## From Badge to Flag",
        "So the red dragon went from a poet’s line to a prince’s pageant, and from Henry Tudor’s standard to the royal badge "
        "for Wales, appointed more than 150 years before 1959. At last, by the Queen’s command in that year, it became the "
        "green and white flag that flies over Wales today.[[cite:f23a-hansard-1959]]",
    ],
    cy=[
        "## Y cwestiwn yn Nhŷ’r Cyffredin",
        "Ymhell cyn y ffilmiau, setlwyd lle’r ddraig gan gwestiwn yn y Senedd. Ar 23 Chwefror 1959 gofynnodd Mr Gower i’r "
        "Gweinidog Tai a Llywodraeth Leol a Gweinidog Materion Cymreig wneud datganiad ar faner Cymru. Atebodd Henry Brooke "
        "â gorchymyn y Frenhines: o hynny ymlaen, y Ddraig Goch ar faner werdd a gwyn yn unig, ac nid y faner â’r Bathodyn "
        "Brenhinol estynedig, a chwifiai ar adeiladau’r llywodraeth yng Nghymru a, lle bo’n briodol, yn Llundain.[[cite:f23a-hansard-1959]]",
        "Atgoffodd Brooke y Tŷ o’r hyn a fu. Penodwyd Bathodyn y Ddraig Goch yn Fathodyn Brenhinol i Gymru fwy na 150 mlynedd ynghynt, ac ym Mawrth 1953 cymeradwyodd y Frenhines ychwanegiad anrhydeddus ato, ac y gellid ei ddangos ar faner gyda’r ychwanegiad neu hebddo.[[cite:f23a-hansard-1959]]",
        "Y Gweinidog Gwaith oedd i wneud y trefniadau. Ni ddilëwyd y bathodyn estynedig: byddai, meddai Brooke, yn dal mewn "
        "defnydd at ddibenion eraill. Ond ar adeiladau’r genedl, y ddraig ar wyrdd a gwyn a chwifiai.[[cite:f23a-hansard-1959]]",
        "## Llinell y bardd",
        "Bu’r ddraig ar y faner honno yn hir yn greadur barddoniaeth Gymraeg. Ysgrifennodd y bardd Deio ab Ieuan Du, a "
        "flodeuai rhwng tua 1460 a 1480 ac a oedd â’i gartref yn y Creuddyn yng Ngheredigion, y llinell enwog ‘y ddraig goch "
        "ddyry cychwyn’. Daw mewn cywydd i ofyn rhodd o darw gan Siôn ap Rhys o Lyn-nedd.[[cite:f23a-dwb-deio]]",
        "Canodd Deio i deuluoedd bonheddig ym Morgannwg, Ceredigion, Meirionnydd a Sir Ddinbych. Ei noddwr mwyaf diddorol, "
        "medd y Bywgraffiadur, oedd Gruffudd Fychan o Gors-y-gedol, un o gefnogwyr selocaf Siasbar Tudur yn y blynyddoedd "
        "1460 i 1468. Felly ganwyd llinell y bardd ymhlith y gwŷr a safodd gyda thŷ Tudur yn y blynyddoedd cyn "
        "Bosworth.[[cite:f23a-dwb-deio]]",
        "## Croeso tywysog yn 1501",
        "Wedi Bosworth safai’r ddraig yn strydoedd Llundain ei hun. Pan ddaeth Catrin o Aragon yn 1501 i briodi Arthur, mab "
        "y brenin, cododd y ddinas basiantau i’w chroesawu. Gelwid un, Cylch yr Haul, yn ‘appropriate to the Prynce of "
        "Englond’, ac fe’i codwyd ar bedair colofn yn dwyn y Ddraig Goch, yr Hydd Gwyn, y Llew Coch a’r Milgi Gwyn, gyda "
        "chadair i Arthur yng nghanol olwyn fawr.[[cite:f23a-kingsford-1501]]",
        "Roedd gan basiant arall rosyn coch mawr cyn daled â dyn yn ei flaen, a’r milgi a’r ddraig yn ei gynnal. Ac yn y "
        "twrnamaint marchogodd Iarll Essex i mewn wedi’i guddio mewn mynydd, ‘and a Reed Dragon drawyng the said "
        "Mounteyn’.[[cite:f23a-kingsford-1501]]",
        "## O fathodyn i faner",
        "Felly aeth y ddraig goch o linell bardd i basiant tywysog, ac o luman Harri Tudur i fathodyn brenhinol Cymru, a "
        "benodwyd fwy na 150 mlynedd cyn 1959. O’r diwedd, drwy orchymyn y Frenhines y flwyddyn honno, daeth yn faner werdd a "
        "gwyn sy’n chwifio dros Gymru heddiw.[[cite:f23a-hansard-1959]]",
    ],
)

# ================================================================ battles/corunna
_c("f23a-cary1-1809", ("Cary and McCance", "Cary a McCance"),
   "Regimental Records of the Royal Welch Fusiliers, vol. I, pp. 227–233: Corunna, home and Walcheren, 1809",
   ("A. D. L. Cary and Stouppe McCance, Royal United Service Institution, 1921", "A. D. L. Cary a Stouppe McCance, Royal United Service Institution, 1921"),
   ("Lt-Col Wyatt received a medal; Lieutenant Samuel Thorp served afterwards at Walcheren, was twice severely wounded at "
    "Albuera and, as captain in the 39th, again at Toulouse in 1814. The battalion landed at Portsmouth in February and "
    "marched to Horsham, 109 sick left at Plymouth and Portsmouth; recruiting parties to Stockport, Manchester, Beccles, "
    "Belfast and Dundee; reviewed 26 March by Lord Charles Somerset and 11 May by the Earl of Dalhousie, who wrote ‘The men "
    "are young and stout, rather tall than otherwise’, no man punished since the return from Spain, ‘a very good steady "
    "battalion, well commanded and well officered’; June return 150 prisoners of war in Spain. Walcheren: the aim to make the Scheldt not navigable for ships-of-war, Holland and the Scheldt giving Napoleon naval resources and Antwerp a commercial rival to London; on 31 July the battalion joined the centre under Lord Paget; force of 40,679 "
    "under the Earl of Chatham; five companies, 22 officers, 31 NCOs and 403 rank and file, in Mackenzie Fraser’s 4th "
    "Division; Veere held out until 1 August; bombardment of Flushing from 1.30 p.m. on 13 August, garrison of 4,379 "
    "capitulated next day; by 3 September 244 of 398 rank and file sick, three days later none fit for duty; Coote ordered "
    "the 23rd home; on 6 October conveyed in waggons from Middelburg to Flushing; to 10 January 1810, 9 NCOs and 100 rank "
    "and file died on service.",
    "Cafodd yr Is-gyrnol Wyatt fedal; gwasanaethodd yr Is-gapten Samuel Thorp wedyn yn Walcheren, fe’i clwyfwyd yn ddrwg "
    "ddwywaith yn Albuera ac, yn gapten yn y 39ain, eto yn Toulouse yn 1814. Glaniodd y fataliwn yn Portsmouth ym mis "
    "Chwefror a gorymdeithio i Horsham, gan adael 109 yn sâl; partïon recriwtio i Stockport, Manceinion, Beccles, Belfast a "
    "Dundee; adolygiad 26 Mawrth gan yr Arglwydd Charles Somerset ac 11 Mai gan Iarll Dalhousie, a ysgrifennodd fod y dynion "
    "yn ifanc a chryf, neb wedi’i gosbi ers dychwelyd o Sbaen, ‘a very good steady battalion, well commanded and well "
    "officered’; 150 yn garcharorion rhyfel yn Sbaen ym mis Mehefin. Walcheren: llu o 40,679 dan Iarll Chatham; pum cwmni, "
    "22 swyddog, 31 is-swyddog a 403 o filwyr, yn 4edd Adran Mackenzie Fraser; daliodd Veere tan 1 Awst; peledu Flushing o "
    "1.30 p.m. ar 13 Awst, ildiodd y garsiwn o 4,379 drannoeth; erbyn 3 Medi 244 o 398 yn sâl, a thridiau wedyn neb yn holliach; "
    "anfonodd Coote y 23ain adref; ar 6 Hydref eu cludo mewn wagenni o Middelburg i Flushing; hyd 10 Ionawr 1810 bu farw 9 "
    "is-swyddog a 100 o filwyr."),
   "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt")

ADD["battle:corunna1809"] = dict(
    en=[
        "## Home to Horsham",
        "The battalion that came home with the keys was worn but not broken. It landed at Portsmouth in February 1809 and "
        "marched to Horsham, leaving 109 sick at Plymouth and Portsmouth, and its recruiting parties went out as far as "
        "Stockport, Manchester, Beccles, Belfast and Dundee. Its commander, Lieutenant Colonel Wyatt, was given the honour "
        "of a medal for the campaign.[[cite:f23a-cary1-1809]]",
        "Lord Charles Somerset reviewed the battalion on 26 March, and the Earl of Dalhousie on 11 May. Dalhousie wrote that "
        "‘The men are young and stout, rather tall than otherwise’, that not a man had been punished since the battalion "
        "came home from Spain, and that it was ‘a very good steady battalion, well commanded and well officered’. The June "
        "return still counted 150 of its men as prisoners of war in Spain.[[cite:f23a-cary1-1809]]",
        "## Walcheren",
        "There was little rest. That summer Britain gathered a force of 40,679 men under the Earl of Chatham to strike at "
        "the ships and docks of Flushing, Antwerp and the island of Walcheren, where Napoleon hoped to build a navy to rival "
        "Britain’s. Five companies of the 2nd battalion, 22 officers, 31 non-commissioned officers and 403 rank and file, "
        "sailed in the 4th Division under Lieutenant General Mackenzie Fraser, their divisional commander at Corunna.[[cite:f23a-cary1-1809]]",
        "The aim, the regimental history explains, was to make the Scheldt impassable for ships of war, for with Holland and the Scheldt in his hands Napoleon could build a fleet and make Antwerp a rival to London in trade. On 31 July the army was rearranged, and the battalion joined the centre under Lieutenant General Lord Paget.[[cite:f23a-cary1-1809]]",
        "They landed on Walcheren at the end of July. The Dutch garrison of Veere held out until the early hours of 1 August, "
        "and then the army closed on Flushing. The bombardment began by land and sea at half past one on the afternoon of "
        "13 August, and the next day the French garrison of 4,379 men gave in.[[cite:f23a-cary1-1809]]",
        "## The Fever",
        "Then the fever of the island struck. By 3 September, 244 of the battalion’s 398 rank and file were sick, and three "
        "days later not a single man was fit for duty. Sir Eyre Coote sent the regiment home, and on 6 October the "
        "companies, too weak to march, were carried in waggons from Middelburg to the ships at Flushing. By 10 January 1810 "
        "nine non-commissioned officers and a hundred men had died on service.[[cite:f23a-cary1-1809]]",
        "## The Men of Corunna",
        "Many who had marched through the snow to Corunna served on. Lieutenant Samuel Thorp, whose letter from Astorga "
        "told of the tailor’s family and his pony, went with the battalion to Walcheren, was twice badly wounded at "
        "Albuera in 1811, and as a captain of the 39th was wounded again at Toulouse in 1814. Such were the men of the "
        "rear-guard whose captain locked the gate of Corunna behind them.[[cite:f23a-cary1-1809]]",
    ],
    cy=[
        "## Adref i Horsham",
        "Roedd y fataliwn a ddaeth adref gyda’r allweddi wedi blino ond heb ei thorri. Glaniodd yn Portsmouth ym mis Chwefror "
        "1809 a gorymdeithio i Horsham, gan adael 109 yn sâl yn Plymouth a Portsmouth, ac aeth ei phartïon recriwtio cyn "
        "belled â Stockport, Manceinion, Beccles, Belfast a Dundee. Cafodd ei chadlywydd, yr Is-gyrnol Wyatt, yr anrhydedd "
        "o fedal am yr ymgyrch.[[cite:f23a-cary1-1809]]",
        "Adolygwyd y fataliwn gan yr Arglwydd Charles Somerset ar 26 Mawrth, a chan Iarll Dalhousie ar 11 Mai. Ysgrifennodd "
        "Dalhousie fod y dynion yn ifanc a chryf, yn hytrach yn dal nag fel arall, na chosbwyd yr un dyn ers i’r fataliwn "
        "ddod adref o Sbaen, a’i bod yn ‘a very good steady battalion, well commanded and well officered’. Roedd adroddiad "
        "Mehefin yn dal i gyfrif 150 o’i dynion yn garcharorion rhyfel yn Sbaen.[[cite:f23a-cary1-1809]]",
        "## Walcheren",
        "Prin fu’r gorffwys. Yr haf hwnnw casglodd Prydain lu o 40,679 o ddynion dan Iarll Chatham i daro llongau a dociau "
        "Flushing, Antwerp ac ynys Walcheren, lle gobeithiai Napoleon godi llynges i gystadlu â Phrydain. Hwyliodd pum cwmni "
        "o’r 2il fataliwn, 22 swyddog, 31 is-swyddog a 403 o filwyr, yn y 4edd Adran dan yr Is-gadfridog Mackenzie Fraser, "
        "cadlywydd eu hadran yn Corunna.[[cite:f23a-cary1-1809]]",
        "Y nod, eglura hanes y gatrawd, oedd gwneud afon Schelde yn amhosibl i longau rhyfel, oherwydd gyda’r Iseldiroedd a’r Schelde yn ei ddwylo gallai Napoleon godi llynges a gwneud Antwerp yn gystadleuydd i Lundain mewn masnach. Ar 31 Gorffennaf ad-drefnwyd y fyddin, ac ymunodd y fataliwn â’r canol dan yr Is-gadfridog yr Arglwydd Paget.[[cite:f23a-cary1-1809]]",
        "Glaniasant ar Walcheren ddiwedd Gorffennaf. Daliodd garsiwn Iseldiraidd Veere tan oriau mân 1 Awst, ac yna caeodd "
        "y fyddin am Flushing. Dechreuodd y peledu o’r tir a’r môr am hanner awr wedi un brynhawn 13 Awst, a thrannoeth "
        "ildiodd y garsiwn Ffrengig o 4,379 o ddynion.[[cite:f23a-cary1-1809]]",
        "## Y dwymyn",
        "Yna trawodd twymyn yr ynys. Erbyn 3 Medi roedd 244 o 398 o filwyr y fataliwn yn sâl, a thridiau’n ddiweddarach nid "
        "oedd yr un dyn yn holliach i wasanaethu. Anfonodd Syr Eyre Coote y gatrawd adref, ac ar 6 Hydref cludwyd y cwmnïau, "
        "yn rhy wan i orymdeithio, mewn wagenni o Middelburg i’r llongau yn Flushing. Erbyn 10 Ionawr 1810 roedd naw is-"
        "swyddog a chant o ddynion wedi marw ar wasanaeth.[[cite:f23a-cary1-1809]]",
        "## Gwŷr Corunna",
        "Gwasanaethodd llawer a orymdeithiodd drwy’r eira i Corunna ymlaen. Aeth yr Is-gapten Samuel Thorp, y soniai ei "
        "lythyr o Astorga am deulu’r teiliwr a’i ferlyn, gyda’r fataliwn i Walcheren, fe’i clwyfwyd yn ddrwg ddwywaith yn "
        "Albuera yn 1811, ac yn gapten yn y 39ain fe’i clwyfwyd eto yn Toulouse yn 1814. Dyna’r math o wŷr oedd yn y gwarchodlu "
        "ôl y cloes eu capten borth Corunna ar eu holau.[[cite:f23a-cary1-1809]]",
    ],
)

# ================================================================ events/sion-dafydd-rhyss-grammar
_c("f23a-dwb-stradling", ("DWB", "Y Bywgraffiadur"), "STRADLING family, of St Donats, Glamorgan", _DWB,
   ("Sir Edward Stradling (1529–1609), the scholar and owner of the celebrated library at St Donats; MP for Steyning 1554 "
    "and Arundel 1557–8; knighted 1573; sheriff of Glamorgan 1573–4, 1582–3 and 1595–6; great improvements in the buildings "
    "and gardens of St Donats and his estate, including sea-walls and a harbour at Aberthaw; patron of Dr John David Rhys, "
    "he bore the expense of printing 1,250 copies of his Grammar in 1592; selection of his correspondence published 1840; "
    "between 1561 and 1571 he wrote a treatise on the Norman conquest of Glamorgan, included by David Powel in the Historie "
    "of Cambria, 1584; Lewys Dwnn acknowledges indebtedness to him; his wife Agnes, daughter of Sir Edward Gage, had no children; they adopted a kinsman, Sir John Stradling (Oxford B.A. 1584, travelled on the Continent, baronet 1611), who inherited on Sir Edward’s death in 1609.",
    "Syr Edward Stradling (1529–1609), yr ysgolhaig a pherchennog y llyfrgell enwog yn Sain Dunwyd; AS dros Steyning 1554 ac "
    "Arundel 1557–8; urddwyd yn farchog 1573; siryf Morgannwg 1573–4, 1582–3 a 1595–6; gwelliannau mawr i adeiladau a "
    "gerddi Sain Dunwyd a’i ystad, gan gynnwys morgloddiau a harbwr yn Aberddawan; noddwr Dr John David Rhys, talodd am "
    "argraffu 1,250 o gopïau o’i Ramadeg yn 1592; cyhoeddwyd detholiad o’i lythyrau yn 1840; rhwng 1561 a 1571 ysgrifennodd "
    "draethawd ar oresgyniad Normanaidd Morgannwg, a gynhwysodd David Powel yn yr Historie of Cambria, 1584; mae Lewys Dwnn "
    "yn cydnabod ei ddyled iddo; nid oedd gan ei wraig Agnes, merch Syr Edward Gage, blant; mabwysiadasant berthynas, Syr John Stradling (Rhydychen, teithio ar y Cyfandir, barwnig 1611), a etifeddodd wedi marw Syr Edward yn 1609."),
   "https://biography.wales/article/s-STRA-MOR-1275")
_c("f23a-dwb-sdrhys", ("DWB", "Y Bywgraffiadur"),
   "RHYS, JOHN DAVID (or ‘Siôn Dafydd Rhys’, and in his own day ‘John Davies’ only; 1534 – 1609?), physician and grammarian (Thomas Parry)", _DWB,
   ("The book was dedicated to Sir Edward Stradling of St Donats; after returning to Wales and devoting some years to the collection of material he published his grammar in 1592; he "
    "adopted the grammatical framework of Latin; in the section on prosody whole passages are taken word for word from the "
    "bardic treatises; the book contains items of knowledge not found elsewhere; his aim was to make known outside Wales the "
    "peculiarities of the Welsh language and the main features of the bardic tradition, hence Latin; Peniarth MS 118 holds "
    "his Welsh translation of a Latin poem by Thomas Leyshon on St Donats castle and its gardens.",
    "Cyflwynwyd y llyfr i Syr Edward Stradling o Sain Dunwyd; wedi dychwelyd i Gymru a threulio rhai blynyddoedd yn casglu defnyddiau cyhoeddodd ei ramadeg yn 1592; mabwysiadodd "
    "fframwaith gramadeg Lladin; yn yr adran ar gerdd dafod codwyd darnau cyfain air am air o ramadegau’r beirdd; mae yn y "
    "llyfr wybodaeth nas ceir yn unman arall; ei nod oedd gwneud yn hysbys y tu allan i Gymru nodweddion yr iaith a "
    "phrif nodweddion traddodiad y beirdd, ac felly Lladin; yn Llawysgrif Peniarth 118 mae ei gyfieithiad Cymraeg o gerdd "
    "Ladin gan Thomas Leyshon ar gastell Sain Dunwyd a’i erddi."),
   "https://biography.wales/article/s-RHYS-DAV-1534")

ADD["event:Siôn Dafydd Rhys’s grammar"] = dict(
    en=[
        "## Sir Edward Stradling’s Gift",
        "The man who made the grammar possible was himself a scholar of the Renaissance. Sir Edward Stradling of St Donats, "
        "born in 1529, was the owner of a celebrated library in his castle by the sea. He sat in Parliament for Steyning in "
        "1554 and for Arundel in 1557–8, was knighted in 1573, and was three times sheriff of Glamorgan, in 1573–4, 1582–3 "
        "and 1595–6.[[cite:f23a-dwb-stradling]]",
        "He was the patron of Dr John David Rhys, and he bore the whole cost of printing 1,250 copies of the grammar in "
        "1592. For a book in Latin about Cymraeg, written for the scholars of Europe, it was a generous gift.[[cite:f23a-dwb-stradling]]",
        "Rhys repaid him with honour, for he dedicated the book to Sir Edward Stradling of St Donats. Sir Edward and his wife Agnes, daughter of Sir Edward Gage, had no children, and they adopted a kinsman, John Stradling, who inherited St Donats when Sir Edward died in 1609. Sir John had studied at Oxford and travelled on the Continent, and in 1611 he was made a baronet.[[cite:f23a-dwb-stradling,f23a-dwb-sdrhys]]",
        "## The Gardens of St Donats",
        "Stradling made great improvements to the buildings and gardens of St Donats and to his estate, building sea walls "
        "and a harbour at Aberthaw. Those were the gardens that Thomas Leyshon praised in a Latin poem, which Rhys turned "
        "into Cymraeg; his version survives in Peniarth MS 118.[[cite:f23a-dwb-stradling,f23a-dwb-sdrhys]]",
        "Stradling was a writer too. Between 1561 and 1571 he wrote a treatise on the Norman conquest of Glamorgan, which "
        "David Powel printed in his Historie of Cambria of 1584, and the herald Lewys Dwnn acknowledged his debt to him. A "
        "selection of his letters was published in 1840. Around his house gathered the learning of Glamorgan, and Rhys, "
        "the physician from Anglesey, found a home in that company.[[cite:f23a-dwb-stradling]]",
        "## Years of Gathering",
        "Rhys did not write the book in haste. After coming home to Wales he spent some years collecting his material "
        "before he published it. In his own day he was known simply as John Davies; Siôn Dafydd Rhys is the name by which "
        "the Cymry remember him.[[cite:f23a-dwb-sdrhys]]",
        "He built his grammar on the framework of Latin grammar, the pattern every scholar of Europe knew. Into his long "
        "study of the strict metres he copied whole passages, word for word, from the treatises of the bards, and so the "
        "book holds items of knowledge found nowhere else, set out for readers who had never heard Cymraeg spoken.[[cite:f23a-dwb-sdrhys]]",
        "## A Book for Europe",
        "In the grammar of 1592, Stradling’s library, Rhys’s learning and the poets’ old treatises came together in one "
        "volume. Written in Latin so that scholars beyond Wales could learn the nature of Cymraeg and the main features of "
        "the bardic tradition, it carried the language of the Cymry from the house at St Donats out into the learned world "
        "of Europe.[[cite:f23a-dwb-sdrhys]]",
    ],
    cy=[
        "## Rhodd Syr Edward Stradling",
        "Roedd y gŵr a wnaeth y gramadeg yn bosibl yn ysgolhaig y Dadeni ei hun. Roedd Syr Edward Stradling o Sain Dunwyd, a "
        "aned yn 1529, yn berchen ar lyfrgell enwog yn ei gastell ger y môr. Bu’n aelod seneddol dros Steyning yn 1554 a thros "
        "Arundel yn 1557–8, fe’i hurddwyd yn farchog yn 1573, a bu’n siryf Morgannwg dair gwaith, yn 1573–4, 1582–3 a "
        "1595–6.[[cite:f23a-dwb-stradling]]",
        "Ef oedd noddwr Dr John David Rhys, a thalodd holl gost argraffu 1,250 o gopïau o’r gramadeg yn 1592. I lyfr yn "
        "Lladin am y Gymraeg, a ysgrifennwyd i ysgolheigion Ewrop, roedd yn rhodd hael.[[cite:f23a-dwb-stradling]]",
        "Talodd Rhys y gymwynas yn ôl ag anrhydedd, gan iddo gyflwyno’r llyfr i Syr Edward Stradling o Sain Dunwyd. Nid oedd gan Syr Edward a’i wraig Agnes, merch Syr Edward Gage, blant, a mabwysiadasant berthynas, John Stradling, a etifeddodd Sain Dunwyd pan fu farw Syr Edward yn 1609. Roedd Syr John wedi astudio yn Rhydychen a theithio ar y Cyfandir, ac yn 1611 fe’i gwnaed yn farwnig.[[cite:f23a-dwb-stradling,f23a-dwb-sdrhys]]",
        "## Gerddi Sain Dunwyd",
        "Gwnaeth Stradling welliannau mawr i adeiladau a gerddi Sain Dunwyd ac i’w ystad, gan godi morgloddiau a harbwr yn "
        "Aberddawan. Dyna’r gerddi a ganmolodd Thomas Leyshon mewn cerdd Ladin, a drodd Rhys i’r Gymraeg; mae ei fersiwn ar "
        "glawr yn Llawysgrif Peniarth 118.[[cite:f23a-dwb-stradling,f23a-dwb-sdrhys]]",
        "Roedd Stradling yn llenor hefyd. Rhwng 1561 a 1571 ysgrifennodd draethawd ar oresgyniad Normanaidd Morgannwg, a "
        "argraffodd David Powel yn ei Historie of Cambria yn 1584, a chydnabu’r herodr Lewys Dwnn ei ddyled iddo. Cyhoeddwyd "
        "detholiad o’i lythyrau yn 1840. O gylch ei dŷ casglai dysg Morgannwg, a chafodd Rhys, y meddyg o Fôn, gartref yn y "
        "cwmni hwnnw.[[cite:f23a-dwb-stradling]]",
        "## Blynyddoedd o gasglu",
        "Nid ar frys yr ysgrifennodd Rhys y llyfr. Wedi dod adref i Gymru treuliodd rai blynyddoedd yn casglu ei ddefnyddiau "
        "cyn ei gyhoeddi. Yn ei oes ei hun fe’i hadwaenid yn syml fel John Davies; Siôn Dafydd Rhys yw’r enw y mae’r Cymry’n "
        "ei gofio wrtho.[[cite:f23a-dwb-sdrhys]]",
        "Seiliodd ei ramadeg ar fframwaith gramadeg Lladin, y patrwm a adwaenai pob ysgolhaig yn Ewrop. I’w astudiaeth hir "
        "o’r mesurau caeth copïodd ddarnau cyfain, air am air, o ramadegau’r beirdd, ac felly mae yn y llyfr wybodaeth nas "
        "ceir yn unman arall, wedi’i gosod gerbron darllenwyr na chlywsant erioed y Gymraeg yn cael ei siarad.[[cite:f23a-dwb-sdrhys]]",
        "## Llyfr i Ewrop",
        "Yng ngramadeg 1592 daeth llyfrgell Stradling, dysg Rhys a hen ramadegau’r beirdd ynghyd mewn un gyfrol. Fe’i "
        "hysgrifennwyd yn Lladin er mwyn i ysgolheigion y tu hwnt i Gymru ddysgu natur y Gymraeg a phrif nodweddion "
        "traddodiad y beirdd, a chariodd iaith y Cymry o’r tŷ yn Sain Dunwyd allan i fyd dysgedig Ewrop.[[cite:f23a-dwb-sdrhys]]",
    ],
)

# ================================================================ towns/porth
_c("f23a-rct-porth", ("RCT heritage trail", "Llwybr treftadaeth RhCT"), "Porth & Cymmer",
   ("Rhondda Cynon Taf County Borough Council heritage trail", "Llwybr treftadaeth Cyngor Bwrdeistref Sirol Rhondda Cynon Taf"),
   ("Early sources show the district was more commonly known as Cymmer; only with mining on the Porth Estate and the coming "
    "of the Taff Vale Railway did the name Porth come to prominence; Porth was one of the first Rhondda districts "
    "industrialised; before Porth, mining on any scale had been only at Dinas, whose coal was known as ‘Coffin’s Coal’; "
    "Insole’s Old Cymmer Pit coal gained a reputation as a coking coal and in 1848 36 coke ovens were built at Cymmer.",
    "Dengys ffynonellau cynnar mai Cymer oedd enw arferol yr ardal; dim ond gyda’r cloddio ar Ystad y Porth a dyfodiad "
    "Rheilffordd Cwm Taf y daeth yr enw Porth i amlygrwydd; roedd y Porth yn un o ardaloedd cyntaf y Rhondda i’w "
    "diwydiannu; cyn hynny dim ond yn Ninas y cloddiwyd ar raddfa, a’i glo a elwid ‘Coffin’s Coal’; enillodd glo hen bwll "
    "Insole yn y Cymer enw fel glo golosg ac yn 1848 codwyd 36 o ffyrnau golosg yn y Cymer."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/porth.html")
_c("f23a-ggat-porth", ("GGAT", "YAMM"), "Rhondda Historic Landscape Characterisation, HLCA 001: Porth, Gateway to the Rhondda Valleys",
   ("Glamorgan-Gwent Archaeological Trust, for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw"),
   ("No urban settlement on the Tithe map of 1841, only the farm of Porth, owned by a Thomas Jones; Porth first appears on "
    "the 1st edition 6-inch OS map of 1875; the Taff Vale Railway had a station there and bisected the farm; in 1875 "
    "America-fach, built in part by George Insole, with Wesleyan chapel and school, Porth Terrace with Bethlehem chapel near "
    "Cymmer Bridge, and terraces near Salem (Baptist); by 1898 the farm was subsumed, terraces climbing the hillside, Porth "
    "graduating from village to town; Birchgrove Street, Charles Street, The Parade, Primrose Terrace; commercial heart near "
    "the station; Lewis Merthyr Consolidated Collieries built 214 houses at Llwyncelyn 1890–1902; by 1914–15 Nyth-bran "
    "Terrace below Nyth-bran farm; Dinas the earliest industrial settlement in the Rhondda, Walter Coffin’s Dinas Lower "
    "Colliery (1812) the first pit, 41 houses by 1841, Ebenezer (1830) the first Methodist chapel; the cluster of early collieries: Cymmer (1847–1940), Dinas Lower (1812–1893), Dinas Middle (1832–1893), New Cymmer (1855–1940), Upper Cymmer (1851–1940), Ty-newydd (1852–1901), Hafod (1850–1983), Llwyncelyn (1851–1895); Dinas Middle the site of the first major colliery explosion in the Rhondda, 12 men and boys, 1 January 1844; at the start of the 20th "
    "century Porth transformed into a commercial and distribution centre serving both valleys from the junction of the Taff "
    "Vale branches.",
    "Dim tref ar fap y Degwm yn 1841, dim ond fferm y Porth, eiddo Thomas Jones; daw’r Porth i’r golwg gyntaf ar fap OS 6 "
    "modfedd 1875; roedd gan Reilffordd Cwm Taf orsaf yno a rhannai’r fferm; yn 1875 America-fach, a godwyd yn rhannol gan "
    "George Insole, gyda chapel Wesle ac ysgol, Porth Terrace gyda chapel Bethlehem ger Pont y Cymer, a thai ger Salem "
    "(Bedyddwyr); erbyn 1898 llyncwyd y fferm, rhesi’n dringo’r llethr, y Porth yn troi o bentref yn dref; Birchgrove Street, "
    "Charles Street, The Parade, Primrose Terrace; canol masnachol ger yr orsaf; cododd Lewis Merthyr 214 o dai yn "
    "Llwyncelyn 1890–1902; erbyn 1914–15 Nyth-bran Terrace islaw fferm Nyth-brân; Dinas oedd anheddiad diwydiannol cyntaf "
    "y Rhondda, pwll Dinas Isaf Walter Coffin (1812) y pwll cyntaf, 41 o dai erbyn 1841, Ebeneser (1830) y capel Methodist "
    "cyntaf; y clwstwr o lofeydd cynnar, Cymer, Dinas Isaf a Chanol, Cymer Newydd ac Uchaf, Tynewydd, Hafod a Llwyncelyn, gyda’u dyddiadau; ffrwydrad mawr cyntaf y Rhondda yn Ninas Ganol, 12 o ddynion a bechgyn, 1 Ionawr 1844; ar ddechrau’r 20fed ganrif trodd y Porth yn ganolfan fasnach a dosbarthu i’r ddau gwm o gyffordd canghennau "
    "Cwm Taf."),
   "https://www.ggat.org.uk/cadw/historic_landscape/Rhondda/English/Rhondda_001.htm")

ADD["town:town-porth"] = dict(
    en=[
        "## Cymmer Before Porth",
        "The park and library that William Evans gave belong to a town that had not long had its name. Early records show "
        "that the district was first known as Cymmer, and it was only with mining on the Porth Estate and the coming of the "
        "Taff Vale Railway that the name Porth came to the fore.[[cite:f23a-rct-porth]]",
        "The tithe map of 1841 shows no town at all, only the old farm of Porth, then owned by a Thomas Jones. The Taff "
        "Vale Railway cut across that farm and had a station there, and Porth first appears as a place on the Ordnance "
        "Survey map of 1875.[[cite:f23a-ggat-porth]]",
        "## Dinas, Where the Coal Began",
        "Before Porth there was Dinas, just up the Rhondda Fawr, the earliest industrial settlement in the Rhondda. Walter "
        "Coffin’s Dinas Lower Colliery, sunk in 1812, was the first pit in the valley, and by 1841 he had 41 houses in and "
        "around Dinas. Ebenezer chapel, built there in 1830, was the first Methodist chapel in the Rhondda.[[cite:f23a-ggat-porth]]",
        "Porth and its neighbours all grew from a tight cluster of early collieries: Dinas Lower (1812–1893) and Dinas Middle (1832–1893), Cymmer (1847–1940), Upper Cymmer (1851–1940), Ty-newydd (1852–1901) and New Cymmer (1855–1940), with Hafod (1850–1983) and Llwyncelyn (1851–1895) a little further east. It was at Dinas Middle, on 1 January 1844, that the first major colliery explosion in the Rhondda took the lives of 12 men and boys.[[cite:f23a-ggat-porth]]",
        "Dinas coal became known as ‘Coffin’s Coal’, and when George Insole looked for coal as good for his trade he came "
        "down the valley to Cymmer. The coal of his Old Pit soon won a name as a coking coal, and in 1848 thirty-six coke "
        "ovens were built at Cymmer.[[cite:f23a-rct-porth]]",
        "## From Village to Town",
        "The map of 1875 shows three small clusters of houses: America-fach, built partly by Insole, with its Wesleyan "
        "chapel and school; Porth Terrace, with Bethlehem chapel near Cymmer Bridge; and a group of terraces near Salem "
        "Baptist chapel. By 1898 the whole farm of Porth had vanished under streets, with terraces climbing the hillside, "
        "and the village had become a town.[[cite:f23a-ggat-porth]]",
        "Birchgrove Street, Charles Street, The Parade and Primrose Terrace went up, and the commercial heart of the town "
        "grew near the station. Between 1890 and 1902 the Lewis Merthyr company built 214 houses at Llwyncelyn, and by the "
        "First World War Nyth-bran Terrace stood below Nyth-brân farm, where Guto had been raised.[[cite:f23a-ggat-porth]]",
        "## The Gateway Town",
        "At the start of the twentieth century Porth was transformed into a centre of trade and distribution. Standing at "
        "the junction of the Taff Vale Railway’s branches into the two valleys, it could serve both the Rhondda Fawr and the "
        "Rhondda Fach. So the gateway of the Rhondda, named for the place where the valleys meet, became the town where "
        "their people met too.[[cite:f23a-ggat-porth]]",
    ],
    cy=[
        "## Cymer cyn y Porth",
        "Perthyn y parc a’r llyfrgell a roddodd William Evans i dref nad oedd ei henw ganddi ers amser hir. Dengys cofnodion "
        "cynnar mai Cymer oedd enw’r ardal gyntaf, a dim ond gyda’r cloddio ar Ystad y Porth a dyfodiad Rheilffordd Cwm Taf y "
        "daeth yr enw Porth i’r amlwg.[[cite:f23a-rct-porth]]",
        "Nid yw map y degwm yn 1841 yn dangos tref o gwbl, dim ond hen fferm y Porth, eiddo Thomas Jones bryd hynny. Torrai "
        "Rheilffordd Cwm Taf ar draws y fferm honno ac roedd ganddi orsaf yno, ac mae’r Porth yn ymddangos gyntaf fel lle ar "
        "fap yr Arolwg Ordnans yn 1875.[[cite:f23a-ggat-porth]]",
        "## Dinas, lle dechreuodd y glo",
        "Cyn y Porth roedd Dinas, ychydig i fyny’r Rhondda Fawr, anheddiad diwydiannol cyntaf y Rhondda. Pwll Dinas Isaf "
        "Walter Coffin, a suddwyd yn 1812, oedd y pwll cyntaf yn y cwm, ac erbyn 1841 roedd ganddo 41 o dai yn Ninas ac o’i "
        "chwmpas. Capel Ebeneser, a godwyd yno yn 1830, oedd capel Methodist cyntaf y Rhondda.[[cite:f23a-ggat-porth]]",
        "Tyfodd y Porth a’i chymdogion i gyd o glwstwr tynn o lofeydd cynnar: Dinas Isaf (1812–1893) a Dinas Ganol (1832–1893), y Cymer (1847–1940), y Cymer Uchaf (1851–1940), Tynewydd (1852–1901) a’r Cymer Newydd (1855–1940), gyda’r Hafod (1850–1983) a Llwyncelyn (1851–1895) ychydig ymhellach i’r dwyrain. Yn Ninas Ganol, ar 1 Ionawr 1844, y bu’r ffrwydrad mawr cyntaf mewn glofa yn y Rhondda, a laddodd 12 o ddynion a bechgyn.[[cite:f23a-ggat-porth]]",
        "Daeth glo Dinas yn adnabyddus fel ‘Coffin’s Coal’, a phan chwiliodd George Insole am lo cystal at ei fasnach daeth i "
        "lawr y cwm i’r Cymer. Cyn hir enillodd glo ei Hen Bwll enw fel glo golosg, ac yn 1848 codwyd tri deg a chwech o "
        "ffyrnau golosg yn y Cymer.[[cite:f23a-rct-porth]]",
        "## O bentref i dref",
        "Mae map 1875 yn dangos tri chlwstwr bach o dai: America-fach, a godwyd yn rhannol gan Insole, gyda’i chapel Wesle "
        "a’i hysgol; Porth Terrace, gyda chapel Bethlehem ger Pont y Cymer; a grŵp o resi ger capel y Bedyddwyr yn Salem. "
        "Erbyn 1898 roedd fferm y Porth i gyd wedi diflannu dan strydoedd, gyda rhesi’n dringo’r llethr, ac roedd y pentref "
        "wedi troi’n dref.[[cite:f23a-ggat-porth]]",
        "Codwyd Birchgrove Street, Charles Street, The Parade a Primrose Terrace, a thyfodd canol masnachol y dref ger yr "
        "orsaf. Rhwng 1890 a 1902 cododd cwmni Lewis Merthyr 214 o dai yn Llwyncelyn, ac erbyn y Rhyfel Byd Cyntaf safai "
        "Nyth-bran Terrace islaw fferm Nyth-brân, lle magwyd Guto.[[cite:f23a-ggat-porth]]",
        "## Tref y porth",
        "Ar ddechrau’r ugeinfed ganrif trodd y Porth yn ganolfan masnach a dosbarthu. Gan ei bod ar gyffordd canghennau "
        "Rheilffordd Cwm Taf i’r ddau gwm, gallai wasanaethu’r Rhondda Fawr a’r Rhondda Fach. Felly daeth porth y Rhondda, a "
        "enwyd am y lle y mae’r cymoedd yn cyfarfod, yn dref lle cyfarfyddai eu pobl hefyd.[[cite:f23a-ggat-porth]]",
    ],
)

# ================================================================ events/victory-at-rhyd-y-groes
_c("f23a-lloyd2-gruffudd", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 359–361: Gruffudd ap Llywelyn, 1039–1046", _LLOYD2,
   ("At Rhyd y Groes he suddenly fell on a Mercian army which had no warning of his approach; a stroke whose boldness and "
    "vigour ‘drew attention at once to the rise of a new power in Wales’. In the year of Rhyd y Groes he invaded Ceredigion "
    "and ravaged the lands of the church of Llanbadarn Fawr against Hywel ab Edwin, representative of the ancestral line; "
    "Hywel recovered, and in 1041 Gruffudd beat him at Pencader, near where Dyfed, Ceredigion and Ystrad Tywi meet; in 1042 "
    "Hywel, still lord of Dyfed and Ystrad Tywi, overthrew Danish marauders at Pwll Dyfach, some 5 miles north-west of "
    "Carmarthen; in 1044 he returned as an exile with a Danish fleet into the mouth of the Tywi; Gruffudd offered a stout "
    "resistance and Hywel’s death in the fray gave him the crown for which he had so long striven; a new rival, Gruffudd ap "
    "Rhydderch, followed.",
    "Yn Rhyd y Groes disgynnodd yn sydyn ar fyddin o Mersia na chafodd rybudd o’i ddyfodiad; ergyd a dynnodd sylw ar unwaith "
    "at godiad grym newydd yng Nghymru. Ym mlwyddyn Rhyd y Groes goresgynnodd Geredigion ac anrheithio tiroedd eglwys "
    "Llanbadarn Fawr yn erbyn Hywel ab Edwin; adferodd Hywel, ac yn 1041 trechodd Gruffudd ef ym Mhencader, ger y man lle "
    "cyferfydd Dyfed, Ceredigion ac Ystrad Tywi; yn 1042 trechodd Hywel ysbeilwyr Danaidd ym Mhwll Dyfach, rhyw 5 milltir i’r "
    "gogledd-orllewin o Gaerfyrddin; yn 1044 dychwelodd yn alltud gyda llynges Ddanaidd i aber Tywi; gwrthsafodd Gruffudd yn "
    "gadarn a rhoes marw Hywel yn yr ymladd iddo’r goron y bu’n ymgyrchu amdani mor hir; daeth gwrthwynebydd newydd, Gruffudd "
    "ap Rhydderch."), _L2URL)
_c("f23a-lloyd2-ford", ("Lloyd", "Lloyd"), "A History of Wales, vol. II, pp. 359–360 and note: the site of Rhyd y Groes", _LLOYD2,
   ("Rhyd y Groes on the Severn, a ford in the neighbourhood of Welshpool, ‘the situation of which cannot be more precisely "
    "indicated’; Lloyd’s note: it cannot be Upton on Severn; Rhyd y Groes was near Gungrog and Cefn Digoll (Mabinogion); "
    "being on the Severn excludes the place of that name east of Forden; compare A.S. Chr. MS. C s.a. 1039, Florence of Worcester s.a. 1052 (where ‘per insidias’ is important) and Heming’s Cartulary; for the chronology Ann. C.; Brenhinedd y Saesson is two years in arrear.",
    "Rhyd y Groes ar Hafren, rhyd yng nghymdogaeth y Trallwng, na ellir nodi ei lleoliad yn fanylach; nodyn Lloyd: ni all "
    "fod yn Upton on Severn; roedd Rhyd y Groes ger Gungrog a Chefn Digoll (y Mabinogion); mae bod ar Hafren yn cau allan y "
    "lle o’r un enw i’r dwyrain o Ffordun; cymharer Cronicl yr Eingl-Sacsoniaid llsg. C dan 1039, Florence o Gaerwrangon dan 1052 (lle mae ‘per insidias’ yn bwysig) a chartwlari Heming; i’r amseryddiaeth y blwyddnodion; mae Brenhinedd y Saesson ddwy flynedd ar ei hôl."), _L2URL)

ADD["event:Victory at Rhyd-y-groes"] = dict(
    en=[
        "## Into Ceredigion",
        "Free of any need to guard the border, Gruffudd turned south at once. In the very year of Rhyd-y-groes he invaded "
        "Ceredigion and laid waste the lands of the church of Llanbadarn Fawr, striking at Hywel ab Edwin, who held "
        "Deheubarth as heir of its ancient royal line and was no easy rival to dislodge. The sudden onslaught succeeded for "
        "a time.[[cite:f23a-lloyd2-gruffudd]]",
        "## Pencader and the Mouth of the Tywi",
        "Hywel soon won back his place, and in 1041 the two kings met in battle at Pencader, near the spot where Dyfed, "
        "Ceredigion and Ystrad Tywi meet. Gruffudd was the victor.[[cite:f23a-lloyd2-gruffudd]]",
        "Hywel was still lord of Dyfed and Ystrad Tywi, and in 1042 he overthrew a host of Danish raiders at Pwll Dyfach, "
        "some 5 miles north-west of Carmarthen. But by 1044 he was an exile, and he came back into the mouth of the Tywi "
        "with a Danish fleet. Gruffudd stood firm against the invaders, and Hywel fell in the fighting, which at last gave "
        "Gruffudd the crown of the south for which he had striven so long.[[cite:f23a-lloyd2-gruffudd]]",
        "Even then the south was not settled. A new rival rose against him in Gruffudd ap Rhydderch, who could also look "
        "back to a father who had ruled with glory, and it was years before the king of Gwynedd ruled all Wales.[[cite:f23a-lloyd2-gruffudd]]",
        "## Where Was the Ford?",
        "The place where it all began has never been fixed exactly. J. E. Lloyd wrote that Rhyd-y-groes was a ford on the "
        "Severn in the neighbourhood of Welshpool, ‘the situation of which cannot be more precisely indicated’.[[cite:f23a-lloyd2-ford]]",
        "The Dream of Rhonabwy puts the ford near Gungrog and Cefn Digoll, and because the battle was on the Severn, Lloyd "
        "ruled out a place of the same name east of Forden. He showed too why the battle cannot have been fought at Upton "
        "on Severn, far away in England, as had once been suggested.[[cite:f23a-lloyd2-ford]]",
        "Lloyd set the Welsh record beside the English ones: manuscript C of the Anglo-Saxon Chronicle under 1039, Heming’s cartulary of Worcester, and the chronicle of Florence of Worcester, who entered the battle under 1052 and whose words ‘per insidias’, by stratagem, Lloyd thought important. For the order of the reign he followed the Welsh annals, and he warned his readers that the chronicle Brenhinedd y Saesson runs two years behind.[[cite:f23a-lloyd2-ford]]",
        "## A New Power in Wales",
        "Whatever the exact spot, Lloyd had no doubt what the victory meant. The Mercian army had no warning of Gruffudd’s "
        "approach, and the blow was struck with such boldness and vigour that it ‘drew attention at once to the rise of a "
        "new power in Wales’. From the ford of the Cross to the mouth of the Tywi, the young king of Gwynedd had begun the "
        "work that would make him king of all the Cymry.[[cite:f23a-lloyd2-gruffudd]]",
    ],
    cy=[
        "## I Geredigion",
        "Heb angen gwarchod y ffin, trodd Gruffudd tua’r de ar unwaith. Ym mlwyddyn Rhyd-y-groes ei hun goresgynnodd "
        "Geredigion ac anrheithio tiroedd eglwys Llanbadarn Fawr, gan daro at Hywel ab Edwin, a ddaliai Ddeheubarth yn etifedd "
        "ei hen linach frenhinol ac nad oedd yn wrthwynebydd hawdd ei symud. Llwyddodd y rhuthr sydyn am gyfnod.[[cite:f23a-lloyd2-gruffudd]]",
        "## Pencader ac aber Tywi",
        "Cyn hir adenillodd Hywel ei le, ac yn 1041 cyfarfu’r ddau frenin mewn brwydr ym Mhencader, ger y man lle mae Dyfed, "
        "Ceredigion ac Ystrad Tywi yn cyfarfod. Gruffudd a orfu.[[cite:f23a-lloyd2-gruffudd]]",
        "Roedd Hywel yn dal yn arglwydd Dyfed ac Ystrad Tywi, ac yn 1042 trechodd lu o ysbeilwyr Danaidd ym Mhwll Dyfach, "
        "rhyw 5 milltir i’r gogledd-orllewin o Gaerfyrddin. Ond erbyn 1044 roedd yn alltud, a daeth yn ôl i aber Tywi gyda "
        "llynges Ddanaidd. Safodd Gruffudd yn gadarn yn erbyn y goresgynwyr, a syrthiodd Hywel yn yr ymladd, a roes i "
        "Ruffudd o’r diwedd goron y de y bu’n ymdrechu amdani mor hir.[[cite:f23a-lloyd2-gruffudd]]",
        "Hyd yn oed wedyn nid oedd y de yn dawel. Cododd gwrthwynebydd newydd yn ei erbyn yng Ngruffudd ap Rhydderch, a allai "
        "yntau edrych yn ôl at dad a fu’n teyrnasu’n ogoneddus, a bu blynyddoedd cyn i frenin Gwynedd reoli Cymru gyfan.[[cite:f23a-lloyd2-gruffudd]]",
        "## Ble roedd y rhyd?",
        "Ni phennwyd erioed yn union y man lle dechreuodd y cyfan. Ysgrifennodd J. E. Lloyd mai rhyd ar Hafren yng "
        "nghymdogaeth y Trallwng oedd Rhyd-y-groes, ‘the situation of which cannot be more precisely indicated’.[[cite:f23a-lloyd2-ford]]",
        "Mae Breuddwyd Rhonabwy yn gosod y rhyd ger Gungrog a Chefn Digoll, a chan fod y frwydr ar Hafren, gwrthododd Lloyd "
        "le o’r un enw i’r dwyrain o Ffordun. Dangosodd hefyd pam na allai’r frwydr fod wedi’i hymladd yn Upton on Severn, "
        "ymhell yn Lloegr, fel yr awgrymwyd unwaith.[[cite:f23a-lloyd2-ford]]",
        "Gosododd Lloyd y cofnod Cymraeg ochr yn ochr â’r rhai Saesneg: llawysgrif C Cronicl yr Eingl-Sacsoniaid dan 1039, cartwlari Heming o Gaerwrangon, a chronicl Florence o Gaerwrangon, a roes y frwydr dan 1052 ac y credai Lloyd fod ei eiriau ‘per insidias’, drwy ystryw, yn bwysig. I drefn y teyrnasiad dilynodd y blwyddnodion Cymreig, a rhybuddiodd ei ddarllenwyr fod y cronicl Brenhinedd y Saesson ddwy flynedd ar ei hôl hi.[[cite:f23a-lloyd2-ford]]",
        "## Grym newydd yng Nghymru",
        "Beth bynnag am yr union fan, nid oedd gan Lloyd amheuaeth beth oedd ystyr y fuddugoliaeth. Ni chafodd byddin Mersia "
        "rybudd o ddyfodiad Gruffudd, a thrawyd yr ergyd gyda’r fath hyfdra ac egni nes iddi ‘draw attention at once to the "
        "rise of a new power in Wales’. O ryd y Groes i aber Tywi, roedd brenin ifanc Gwynedd wedi dechrau’r gwaith a fyddai’n "
        "ei wneud yn frenin ar yr holl Gymry.[[cite:f23a-lloyd2-gruffudd]]",
    ],
)

# ================================================================ people/bryn-terfel
_c("f23a-dg-terfel", ("Deutsche Grammophon", "Deutsche Grammophon"), "Bryn Terfel: Biography",
   ("Deutsche Grammophon", "Deutsche Grammophon"),
   ("Coronation service 6 May 2023 and Coronation Concert at Windsor 7 May, the only artist at both; with Andrea Bocelli "
    "‘You’ll Never Walk Alone’; 30th anniversary as exclusive DG artist in 2024; 1991 Figaro at ENO and US debut at Santa Fe; "
    "Salzburg 1992 as Jochanaan in Salome; roles include Boris Godunov, Holländer, Falstaff, Gianni Schicchi, Wotan, "
    "Méphistophélès, the four villains in Hoffmann, Balstrode, Wolfram, Nick Shadow, Scarpia, Sweeney Todd, Fiddler on the "
    "Roof; concerts at the Wales Millennium Centre’s opening, the Last Night of the Proms, with Bocelli in Central Park, and a "
    "Christmas concert from Brecon Cathedral; DG contract 1993, first recording Figaro under John Eliot Gardiner (Archiv); "
    "debut solo release Schubert songs with Malcolm Martineau, 1994; The Vagabond; Opera Arias; Something Wonderful; If Ever "
    "I Would Leave You; We’ll Keep a Welcome, Bryn Terfel Sings Favourites, Simple Gifts, Silent Noon, Tutto Mozart!, Bad "
    "Boys, Homeward Bound; Met Ring cycle, Holländer from Zürich, Don Giovanni from La Scala; repertoire from opera and sacred music to Lieder and musical theatre; Verbier Festival Gold: a 2011 recital of Schubert, Schumann, Ibert and Quilter and a 2016 semi-staged Falstaff; Sea Songs, February 2024, with Sting, Eve Goodman, Sir Simon Keenlyside, Hannah "
    "Stone, Calan and Fisherman’s Friends, including ‘Ar lan y môr’.",
    "Gwasanaeth y Coroni 6 Mai 2023 a Chyngerdd y Coroni yn Windsor 7 Mai, yr unig artist yn y ddau; gydag Andrea Bocelli "
    "‘You’ll Never Walk Alone’; 30 mlynedd gyda DG yn 2024; 1991 Figaro gydag ENO a’i ymddangosiad cyntaf yn America yn "
    "Santa Fe; Salzburg 1992 fel Jochanaan yn Salome; rhannau gan gynnwys Falstaff, Holländer, Gianni Schicchi, "
    "Méphistophélès, pedwar dihiryn Hoffmann, Scarpia, Sweeney Todd, Fiddler on the Roof; cyngherddau yn agoriad Canolfan "
    "Mileniwm Cymru, Noson Olaf y Proms, gyda Bocelli yn Central Park, a chyngerdd Nadolig o Eglwys Gadeiriol Aberhonddu; "
    "cytundeb DG 1993, y recordiad cyntaf Figaro dan John Eliot Gardiner; caneuon Schubert gyda Malcolm Martineau, 1994; The "
    "Vagabond; Opera Arias; Something Wonderful; If Ever I Would Leave You; We’ll Keep a Welcome, Simple Gifts, Silent Noon, "
    "Tutto Mozart!, Bad Boys, Homeward Bound; cylch y Ring o’r Met, Holländer o Zürich, Don Giovanni o La Scala; o opera i Lieder a theatr gerdd; o Verbier, datganiad 2011 o Schubert, Schumann, Ibert a Quilter a Falstaff 2016; Sea Songs, Chwefror 2024, gyda Sting, Calan a’r "
    "Fisherman’s Friends, gan gynnwys ‘Ar lan y môr’."),
   "https://www.deutschegrammophon.com/en/artists/brynterfel/biography")

ADD["person:bryn-terfel"] = dict(
    en=[
        "## The Voice on Record",
        "From the green hollow of Pant Glas and the fields of the Faenol, Bryn’s voice went out to the world on record as "
        "well as on the stage. He signed with Deutsche Grammophon in 1993, and his first recording for it was the title "
        "role in Mozart’s Le nozze di Figaro under John Eliot Gardiner. His first solo album for the label, of Schubert "
        "songs with the pianist Malcolm Martineau, followed in 1994, and his second, The Vagabond, was of English song.[[cite:f23a-dg-terfel]]",
        "Then came Opera Arias; Something Wonderful, a collection of hit songs by Rodgers and Hammerstein; and If Ever I "
        "Would Leave You, an album of Broadway songs. After them came We’ll Keep a Welcome, Simple Gifts, Silent Noon, Tutto "
        "Mozart!, Bad Boys and Homeward Bound, and among his opera recordings is the Metropolitan Opera’s Ring cycle.[[cite:f23a-dg-terfel]]",
        "His recordings range from opera and sacred music to Lieder and musical theatre. Among his opera sets are Der fliegende Holländer from the opera house in Zürich and Don Giovanni from La Scala, and two live albums from the Verbier Festival keep a recital of songs by Schubert, Schumann, Ibert and Quilter from 2011 and a semi-staged Falstaff from 2016.[[cite:f23a-dg-terfel]]",
        "## Salzburg and the Great Roles",
        "His career gathered speed in 1991, when he sang Mozart’s Figaro for English National Opera and made his American "
        "debut at Santa Fe Opera. It took off at the Salzburg Festival in 1992, with an outstanding performance as Jochanaan "
        "in Richard Strauss’s Salome.[[cite:f23a-dg-terfel]]",
        "Over the years the great parts followed one another: the title roles in Falstaff, Gianni Schicchi and Der "
        "fliegende Holländer, Méphistophélès in Faust, the four villains in Les contes d’Hoffmann and Scarpia in Tosca. He "
        "has also starred to huge acclaim in the musicals Sweeney Todd and Fiddler on the Roof.[[cite:f23a-dg-terfel]]",
        "## Concert Halls and a Cathedral",
        "He is as much at home on the concert platform. He sang at the opening ceremony of the Wales Millennium Centre in "
        "Cardiff, at the Last Night of the Proms in the Royal Albert Hall, at a gala with Andrea Bocelli in Central Park in "
        "New York, and in a Christmas concert broadcast live from Brecon Cathedral.[[cite:f23a-dg-terfel]]",
        "At the Coronation in 2023 he was the only artist to appear both at the service in Westminster Abbey and at the "
        "Coronation Concert in the grounds of Windsor Castle the next day, where he and Bocelli sang ‘You’ll Never Walk "
        "Alone’ from Carousel.[[cite:f23a-dg-terfel]]",
        "## Songs of the Sea",
        "In 2024, the year of his thirtieth anniversary with the label, came Sea Songs, a collection of sea shanties, "
        "sailors’ songs and folk tunes of the sea from around the world. Among its songs is ‘Ar lan y môr’, and his guests "
        "on the album include Sting, Sir Simon Keenlyside, Calan and the Fisherman’s Friends. The boy who learned the old "
        "songs of Wales at Pant Glas still sings them to the world.[[cite:f23a-dg-terfel]]",
    ],
    cy=[
        "## Y llais ar record",
        "O bant gwyrdd Pant Glas a chaeau’r Faenol aeth llais Bryn allan i’r byd ar record yn ogystal ag ar lwyfan. Arwyddodd "
        "gyda Deutsche Grammophon yn 1993, a’i recordiad cyntaf iddynt oedd prif ran Le nozze di Figaro gan Mozart dan John "
        "Eliot Gardiner. Dilynodd ei albwm unigol cyntaf i’r cwmni, o ganeuon Schubert gyda’r pianydd Malcolm Martineau, yn "
        "1994, ac roedd ei ail, The Vagabond, yn ganeuon Saesneg.[[cite:f23a-dg-terfel]]",
        "Yna daeth Opera Arias; Something Wonderful, casgliad o ganeuon poblogaidd Rodgers a Hammerstein; ac If Ever I Would "
        "Leave You, albwm o ganeuon Broadway. Ar eu hôl daeth We’ll Keep a Welcome, Simple Gifts, Silent Noon, Tutto Mozart!, "
        "Bad Boys a Homeward Bound, ac ymhlith ei recordiadau opera mae cylch y Ring o’r Metropolitan Opera.[[cite:f23a-dg-terfel]]",
        "Mae ei recordiadau’n amrywio o opera a cherddoriaeth gysegredig i Lieder a theatr gerdd. Ymhlith ei setiau opera mae Der fliegende Holländer o’r tŷ opera yn Zürich a Don Giovanni o La Scala, ac mae dau albwm byw o Ŵyl Verbier yn cadw datganiad o ganeuon Schubert, Schumann, Ibert a Quilter o 2011 a Falstaff lled-lwyfannol o 2016.[[cite:f23a-dg-terfel]]",
        "## Salzburg a’r rhannau mawr",
        "Cyflymodd ei yrfa yn 1991, pan ganodd Figaro Mozart i English National Opera a gwneud ei ymddangosiad cyntaf yn "
        "America yn Santa Fe Opera. Cododd i’r entrychion yng Ngŵyl Salzburg yn 1992, gyda pherfformiad eithriadol fel "
        "Jochanaan yn Salome Richard Strauss.[[cite:f23a-dg-terfel]]",
        "Dros y blynyddoedd dilynodd y rhannau mawr ei gilydd: prif rannau Falstaff, Gianni Schicchi a Der fliegende "
        "Holländer, Méphistophélès yn Faust, y pedwar dihiryn yn Les contes d’Hoffmann a Scarpia yn Tosca. Bu hefyd yn serennu "
        "gyda chlod mawr yn y sioeau cerdd Sweeney Todd a Fiddler on the Roof.[[cite:f23a-dg-terfel]]",
        "## Neuaddau cyngerdd ac eglwys gadeiriol",
        "Mae’r un mor gartrefol ar lwyfan cyngerdd. Canodd yn seremoni agoriadol Canolfan Mileniwm Cymru yng Nghaerdydd, yn "
        "Noson Olaf y Proms yn Neuadd Albert, mewn gala gydag Andrea Bocelli yn Central Park yn Efrog Newydd, ac mewn cyngerdd "
        "Nadolig a ddarlledwyd yn fyw o Eglwys Gadeiriol Aberhonddu.[[cite:f23a-dg-terfel]]",
        "Yn y Coroni yn 2023 ef oedd yr unig artist i ymddangos yn y gwasanaeth yn Abaty Westminster ac yng Nghyngerdd y "
        "Coroni ar dir Castell Windsor drannoeth, lle canodd ef a Bocelli ‘You’ll Never Walk Alone’ o Carousel.[[cite:f23a-dg-terfel]]",
        "## Caneuon y môr",
        "Yn 2024, blwyddyn ei ddeng mlynedd ar hugain gyda’r cwmni, daeth Sea Songs, casgliad o siantis, caneuon morwyr ac "
        "alawon gwerin y môr o bedwar ban byd. Ymhlith y caneuon mae ‘Ar lan y môr’, ac mae ei westeion ar yr albwm yn "
        "cynnwys Sting, Syr Simon Keenlyside, Calan a’r Fisherman’s Friends. Mae’r bachgen a ddysgodd hen ganeuon Cymru ym "
        "Mhant Glas yn dal i’w canu i’r byd.[[cite:f23a-dg-terfel]]",
    ],
)

# ================================================================ battles/st-davids-burned
_c("f23a-lloyd1-harl", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 159–160: note on Harleian MS. 3859", _LLOYD1,
   ("The MS. once belonged to the abbey of Montauban in the South of France; it includes the Historia Brittonum, a set of "
    "Latin annals, genealogies of Welsh and Cumbrian princes, a list of British cities and De Mirabilibus Britanniae; it "
    "derives from an older MS. which may be assigned to the end of the tenth century, since the principal pedigree is that "
    "of Owain ap Hywel Dda, who died in 988, and the annals end in his reign; the Welsh names are in Old Welsh forms; printed "
    "with scrupulous care by Phillimore in Y Cymmrodor ix; the Rolls edition of 1860 by John Williams Ab Ithel; the annals begin with a year which appears to be A.D. 444 and run to 977, the last event under 954; the year of our Lord nowhere given, only ‘an(nus)’ with a figure every tenth year; the basis of the early chronicle an Irish source, and the Historia Brittonum; the annals "
    "obviously belong to St David’s: after 809 no bishops are mentioned save those of that see; from the age of Offa they "
    "are a contemporary record kept in South Wales, a historical authority of the first class.",
    "Bu’r llawysgrif unwaith yn eiddo i abaty Montauban yn ne Ffrainc; mae’n cynnwys yr Historia Brittonum, cyfres o "
    "flwyddnodion Lladin, achau tywysogion Cymru a’r Gogledd, rhestr o ddinasoedd Prydain a De Mirabilibus Britanniae; mae’n "
    "deillio o lawysgrif hŷn o ddiwedd y ddegfed ganrif, gan mai ach Owain ap Hywel Dda, a fu farw yn 988, yw’r brif ach a "
    "bod y blwyddnodion yn gorffen yn ei deyrnasiad; mae’r enwau yn eu ffurf Hen Gymraeg; argraffwyd yn ofalus iawn gan "
    "Phillimore yn Y Cymmrodor ix; argraffiad Rolls 1860 gan John Williams ab Ithel; dechreuant gyda blwyddyn sy’n ymddangos yn 444 OC a rhedeg i 977, y digwyddiad olaf dan 954; ni roddir blwyddyn Crist, dim ond ‘an(nus)’ a rhif bob degfed; ffynhonnell Wyddelig a’r Historia Brittonum i’r cofnodion cynnar; perthyn y blwyddnodion i Dyddewi: wedi "
    "809 ni enwir esgobion ond rhai’r esgobaeth honno; o oes Offa maent yn gofnod cyfoes a gadwyd yn Ne Cymru, awdurdod "
    "hanesyddol o’r radd flaenaf."), _L1URL)
_c("f23a-lloyd1-dyfed", ("Lloyd", "Lloyd"), "A History of Wales, vol. I, pp. 263–264: Pebidiog and Mynyw", _LLOYD1,
   ("Pebidiog resembled Anglesey, Giraldus says, in its bare and wind-swept aspect, but had not its kindly soil; in the "
    "little valley of Hodnant, within a few miles of the westernmost cape of Dyfed, was the church of Mynyw, the "
    "mother-monastery of all the churches of Dewi; towards the end of the eighth century the chronicle in Harl. MS. 3859 "
    "began to be regularly kept at St David’s, with a tolerably complete record of bishops beginning with Sadyrnfyw the "
    "Liberal, who died in 831; no stone remains of the pre-Norman church save a few fragments of tombstones; possibly the "
    "cantref had no other lord in early times save the successor of St David.",
    "Roedd Pebidiog yn debyg i Fôn, medd Gerallt, yn ei olwg foel a gwyntog, ond heb ei phridd caredig; yng nghwm bach "
    "Hodnant, o fewn ychydig filltiroedd i benrhyn mwyaf gorllewinol Dyfed, roedd eglwys Mynyw, mam-fynachlog holl eglwysi "
    "Dewi; tua diwedd yr wythfed ganrif dechreuwyd cadw’r cronicl yn rheolaidd yn Nhyddewi, gyda chofnod gweddol gyflawn o’r "
    "esgobion o Sadyrnfyw Hael, a fu farw yn 831; nid oes carreg o’r eglwys cyn y Normaniaid ar ôl ond ychydig ddarnau o "
    "gerrig beddau; efallai nad oedd gan y cantref arglwydd arall yn y cyfnod cynnar ond olynydd Dewi."), _L1URL)

ADD["battle:mynyw810"] = dict(
    en=[
        "## The Book That Kept Two Words",
        "The two words of 810 survive because one small book kept them. The oldest copy of the annals is in Harleian MS "
        "3859, a manuscript that once belonged to the abbey of Montauban in the south of France. Beside the annals it holds "
        "a copy of the Historia Brittonum, the genealogies of the princes of Wales and of the North, a list of the cities of "
        "Britain and the Wonders of Britain.[[cite:f23a-lloyd1-harl]]",
        "The Harleian manuscript is itself a copy of an older book, which can be dated to the end of the tenth century: its "
        "chief pedigree is that of Owain ap Hywel Dda, who died in 988, and the annals end in his reign. The Welsh names in "
        "it are all spelled in their Old Welsh forms.[[cite:f23a-lloyd1-harl]]",
        "The annals begin with a year which seems to be AD 444, and the years run on to 977, though the last event is set down under 954. The year of the Lord is never given: each year is marked only ‘an’, for annus, with a number against every tenth. For the earliest centuries the annalist drew on an Irish source and on the Historia Brittonum.[[cite:f23a-lloyd1-harl]]",
        "## Written at Mynyw",
        "The annals were written at St Davids itself. After 809, Lloyd notes, no bishops are named in them except those of "
        "that see, and of them there is a fairly full account. From the age of Offa onwards the entries are the record of a "
        "chronicle kept year by year in South Wales, a historical authority of the first class.[[cite:f23a-lloyd1-harl]]",
        "Towards the end of the eighth century, Lloyd writes, the chronicle began to be kept regularly at St Davids, and "
        "from then on there is a fairly complete record of its bishops, beginning with Sadyrnfyw the Liberal, who died in "
        "831. So when the annalist wrote ‘Mynyw burnt’, he was setting down the news of his own house in his own time.[[cite:f23a-lloyd1-dyfed]]",
        "## The Valley of Hodnant",
        "That house stood in the little valley of Hodnant, within a few miles of the westernmost cape of Dyfed: the church "
        "of Mynyw, the mother-monastery of all the churches of Dewi. Gerald of Wales thought its cantref of Pebidiog as bare "
        "and windswept as Anglesey, though without Anglesey’s kindly soil.[[cite:f23a-lloyd1-dyfed]]",
        "No stone of the church that burned in 810 still stands; only a few fragments of tombstones remain from before the "
        "Normans. Lloyd thought it possible that in early times the whole cantref had no lord but the successor of St "
        "David.[[cite:f23a-lloyd1-dyfed]]",
        "## Printed for All to Read",
        "The annals waited long for print. John Williams ab Ithel edited them for the Rolls Series in 1860, and Phillimore "
        "printed the Harleian text with scrupulous care in the ninth volume of Y Cymmrodor. Through their pages the annalist "
        "of Mynyw, writing in the house that burned and rose again, still tells the history of his people.[[cite:f23a-lloyd1-harl]]",
    ],
    cy=[
        "## Y llyfr a gadwodd ddau air",
        "Mae dau air 810 wedi goroesi am i un llyfr bach eu cadw. Mae’r copi hynaf o’r blwyddnodion yn Llawysgrif Harley "
        "3859, llawysgrif a fu unwaith yn eiddo i abaty Montauban yn ne Ffrainc. Ochr yn ochr â’r blwyddnodion mae ynddi gopi "
        "o’r Historia Brittonum, achau tywysogion Cymru a’r Gogledd, rhestr o ddinasoedd Prydain a Rhyfeddodau Prydain.[[cite:f23a-lloyd1-harl]]",
        "Copi o lyfr hŷn yw llawysgrif Harley ei hun, a gellir dyddio hwnnw i ddiwedd y ddegfed ganrif: ei brif ach yw un "
        "Owain ap Hywel Dda, a fu farw yn 988, ac mae’r blwyddnodion yn gorffen yn ei deyrnasiad. Mae’r enwau Cymraeg ynddi "
        "i gyd wedi’u sillafu yn eu ffurfiau Hen Gymraeg.[[cite:f23a-lloyd1-harl]]",
        "Mae’r blwyddnodion yn dechrau gyda blwyddyn sy’n ymddangos yn 444 OC, ac mae’r blynyddoedd yn rhedeg ymlaen i 977, er mai dan 954 y cofnodir y digwyddiad olaf. Ni roddir blwyddyn Crist o gwbl: nodir pob blwyddyn yn unig ag ‘an’, am annus, gyda rhif wrth bob degfed. I’r canrifoedd cynharaf tynnodd y croniclydd ar ffynhonnell Wyddelig ac ar yr Historia Brittonum.[[cite:f23a-lloyd1-harl]]",
        "## Ysgrifennwyd ym Mynyw",
        "Ysgrifennwyd y blwyddnodion yn Nhyddewi ei hun. Wedi 809, medd Lloyd, nid enwir ynddynt esgobion ond rhai’r "
        "esgobaeth honno, ac mae hanes gweddol lawn ohonynt hwy. O oes Offa ymlaen mae’r cofnodion yn gronicl a gadwyd o "
        "flwyddyn i flwyddyn yn Ne Cymru, awdurdod hanesyddol o’r radd flaenaf.[[cite:f23a-lloyd1-harl]]",
        "Tua diwedd yr wythfed ganrif, medd Lloyd, dechreuwyd cadw’r cronicl yn rheolaidd yn Nhyddewi, ac o hynny ymlaen mae "
        "cofnod gweddol gyflawn o’i hesgobion, gan ddechrau gyda Sadyrnfyw Hael, a fu farw yn 831. Felly pan ysgrifennodd y "
        "croniclydd ‘llosgwyd Mynyw’, roedd yn cofnodi newyddion ei dŷ ei hun yn ei oes ei hun.[[cite:f23a-lloyd1-dyfed]]",
        "## Cwm Hodnant",
        "Safai’r tŷ hwnnw yng nghwm bach Hodnant, o fewn ychydig filltiroedd i benrhyn mwyaf gorllewinol Dyfed: eglwys "
        "Mynyw, mam-fynachlog holl eglwysi Dewi. Barnai Gerallt Gymro fod ei gantref, Pebidiog, mor foel a gwyntog â Môn, er "
        "heb bridd caredig Môn.[[cite:f23a-lloyd1-dyfed]]",
        "Nid oes carreg o’r eglwys a losgodd yn 810 yn sefyll heddiw; dim ond ychydig ddarnau o gerrig beddau sydd ar ôl o’r "
        "cyfnod cyn y Normaniaid. Credai Lloyd ei bod yn bosibl nad oedd gan y cantref cyfan yn y cyfnod cynnar arglwydd ond "
        "olynydd Dewi Sant.[[cite:f23a-lloyd1-dyfed]]",
        "## Wedi’u hargraffu i bawb",
        "Bu’r blwyddnodion yn hir yn aros am brint. Golygodd John Williams ab Ithel hwy i Gyfres Rolls yn 1860, ac argraffodd "
        "Phillimore destun Harley gyda gofal manwl yn nawfed gyfrol Y Cymmrodor. Drwy eu tudalennau mae croniclydd Mynyw, yn "
        "ysgrifennu yn y tŷ a losgodd ac a gododd eto, yn dal i adrodd hanes ei bobl.[[cite:f23a-lloyd1-harl]]",
    ],
)

# ================================================================ people/edward-hughes-kinmel
_c("f23a-dwb-twilliams", ("DWB", "Y Bywgraffiadur"), "WILLIAMS, THOMAS (1737 – 1802), attorney, outstanding figure in the copper industry (Thomas Richards)", _DWB,
   ("About 1785 he became chief agent of the copper mines of Mynydd Parys, owned partly by the earl of Uxbridge and partly "
    "by the family of Llysdulas; for a time both parties entrusted the management to him alone; the success was "
    "marvellous: immense quantities of copper exported, works at Ravenhead and Stanley, smelting furnaces at Amlwch, mills in "
    "the Holywell district, a fleet of coasters out of Port Amlwch; he got the ear of the Admiralty in the Napoleonic wars "
    "and made bargains with the East India Company; by 1800 he admitted half the resources of the industry were in his "
    "hands; ‘Twm Chwarae Teg’ (Tom Fairplay) to the Anglesey countryside.",
    "Tua 1785 daeth yn brif asiant mwynfeydd copr Mynydd Parys, a oedd yn eiddo’n rhannol i iarll Uxbridge ac yn rhannol i "
    "deulu Llys Dulas; am gyfnod rhoes y ddwy ochr y rheolaeth iddo ef yn unig; bu’r llwyddiant yn rhyfeddol: allforio "
    "symiau enfawr o gopr, gweithfeydd yn Ravenhead a Stanley, ffwrneisi yn Amlwch, melinau yn ardal Treffynnon, llynges o "
    "longau glannau o Borth Amlwch; cafodd glust y Morlys yn rhyfeloedd Napoleon a bargeinio â Chwmni India’r Dwyrain; erbyn "
    "1800 cyfaddefodd fod hanner adnoddau’r diwydiant yn ei ddwylo; ‘Twm Chwarae Teg’ i gefn gwlad Môn."),
   "https://biography.wales/article/s-WILL-THO-1737")
_c("f23a-dwb-mhughes", ("DWB", "Y Bywgraffiadur"), "HUGHES, MICHAEL (1752 – 1825), industrialist (William Llewelyn Davies)", _DWB,
   ("Born 13 May 1752, youngest of the three sons of Hugh Hughes of Lleiniog; interests in sloops carrying coal and ore to "
    "and from Amlwch, the Amlwch Shipping Company, the Amlwch Brewery Company, Lancashire canals and collieries, quarries and "
    "brick making; built Sherdley House 1803–6; one of the most active magistrates in the St Helens area and a "
    "deputy-lieutenant of Lancashire; friend of John Wilkinson; died 2 May 1825.",
    "Ganwyd 13 Mai 1752, yr ieuengaf o dri mab Hugh Hughes o Leiniog; buddsoddiadau mewn llongau’n cario glo a mwyn i Amlwch "
    "ac oddi yno, Cwmni Llongau Amlwch, Cwmni Bragdy Amlwch, camlesi a glofeydd Swydd Gaerhirfryn, chwareli a gwneud "
    "brics; cododd Sherdley House 1803–6; ynad gweithgar yn ardal St Helens a dirprwy-raglaw Swydd Gaerhirfryn; cyfaill John "
    "Wilkinson; bu farw 2 Mai 1825."),
   "https://biography.wales/article/s-HUGH-MIC-1752")
_c("f23a-dwb-hrhughes", ("DWB", "Y Bywgraffiadur"), "HUGHES, HUGH ROBERT (1827 – 1911), of Kinmel and Dinorben, genealogist (Emyr Gwynne Jones)", _DWB,
   ("Edward Hughes, married to Mary, co-heiress of Robert Lewis of Llysdulas, came into the moiety of the western part of "
    "Parys mountain; as principal proprietor of the Parys Mine he drew considerable profits; his son William Lewis Hughes "
    "(1767–1852), MP for Wallingford 1802–26 and 1830–31, was created baron Dinorben in 1831; the 2nd baron died unmarried "
    "eight months after his father, on 6 October 1852, and Kinmel and Dinorben came to his cousin Hugh Robert Hughes under "
    "the entail created by their grandfather; high sheriff of Anglesey 1855 and Flintshire 1871, lord lieutenant of "
    "Flintshire 1871; an authority on Welsh heraldry and genealogy, contributing to Bye-Gones; married 1853 Florentia Emily Liddell, daughter of the 2nd Lord Ravensworth; heir Hugh Seymour Bulkeley Lewis Hughes; died 29 April 1911.",
    "Daeth Edward Hughes, gŵr Mary, cyd-aeres Robert Lewis o Lys Dulas, i feddiant hanner rhan orllewinol Mynydd Parys; fel "
    "prif berchennog mwynglawdd Parys cafodd elw mawr; daeth ei fab William Lewis Hughes (1767–1852), AS Wallingford 1802–26 "
    "a 1830–31, yn farwn Dinorben yn 1831; bu farw’r ail farwn yn ddibriod wyth mis ar ôl ei dad, ar 6 Hydref 1852, a daeth "
    "Cinmel a Dinorben i’w gefnder Hugh Robert Hughes dan y cyfyngiad etifeddiaeth a greodd eu taid; siryf Môn 1855 a Sir y "
    "Fflint 1871, arglwydd raglaw Sir y Fflint 1871; awdurdod ar herodraeth ac achau Cymru, yn cyfrannu i Bye-Gones; priododd 1853 Florentia Emily Liddell, merch yr ail Arglwydd Ravensworth; etifedd Hugh Seymour Bulkeley Lewis Hughes; bu farw 29 Ebrill 1911."),
   "https://biography.wales/article/s-HUGH-ROB-1827")

ADD["person:edward-hughes-kinmel"] = dict(
    en=[
        "## Twm Chwarae Teg at the Helm",
        "The great pit that made Edward Hughes rich was worked under one remarkable manager. About 1785 his partner Thomas "
        "Williams became chief agent of the copper mines of Mynydd Parys, which were owned partly by the earl of Uxbridge "
        "and partly by the Llys Dulas family, and for a time both owners left the management to Williams alone.[[cite:f23a-dwb-twilliams]]",
        "The success that followed was marvellous. Immense quantities of copper were sent out, and works grew up around the "
        "mine, at Ravenhead and Stanley in Lancashire, at Amlwch itself, and in the Holywell district, with a fleet of "
        "coasting ships sailing out of Port Amlwch. Williams won the ear of the Admiralty in the wars with Napoleon and made "
        "good bargains with the East India Company, and by 1800 he said that half the resources of the copper trade were in "
        "his hands. To the people of Anglesey he was Twm Chwarae Teg, Tom Fair Play.[[cite:f23a-dwb-twilliams]]",
        "## The Brother in Lancashire",
        "Edward’s youngest brother Michael, born on 13 May 1752, grew rich in Lancashire on the same copper. He had shares in "
        "ships carrying coal and ore to and from Amlwch, in the Amlwch Shipping Company and the Amlwch Brewery Company, and in "
        "canals, collieries, quarries and brickworks in Lancashire. From 1803 to 1806 he built Sherdley House near St "
        "Helens; he was one of the most active magistrates of the district, a deputy lieutenant of Lancashire and a friend "
        "of the ironmaster John Wilkinson. He died on 2 May 1825.[[cite:f23a-dwb-mhughes]]",
        "## The Entail of Kinmel",
        "Edward Hughes planned for the generations after him. His son William Lewis Hughes sat in Parliament for Wallingford "
        "from 1802 to 1826 and again from 1830 to 1831, and in 1831 was created Baron Dinorben. He died in 1852, and his "
        "son, the second baron, followed him only eight months later, on 6 October 1852, unmarried. Kinmel then passed to "
        "his cousin Hugh Robert Hughes, under the entail that their grandfather Edward had created.[[cite:f23a-dwb-hrhughes]]",
        "Hugh Robert Hughes was high sheriff of Anglesey in 1855 and of Flintshire in 1871, and in 1871 became lord "
        "lieutenant of Flintshire. His great love was the history of the old families of north Wales: he became an "
        "authority on Welsh heraldry and genealogy, and wrote often for Bye-Gones.[[cite:f23a-dwb-hrhughes]]",
        "In 1853 he married Florentia Emily Liddell, daughter of the second Lord Ravensworth, and their son Hugh Seymour Bulkeley Lewis Hughes was heir to the estate. Hugh Robert Hughes died on 29 April 1911.[[cite:f23a-dwb-hrhughes]]",
        "## From Copper to Kinmel",
        "So the young curate’s marriage to Mary Lewis of Llys Dulas, and the half of a barren hill that came with it, carried "
        "the family from Lleiniog to Kinmel. As principal owner of the Parys Mine, Edward Hughes drew great profits, and the "
        "estate he bought and bound to his heirs stayed with his line.[[cite:f23a-dwb-hrhughes]]",
    ],
    cy=[
        "## Twm Chwarae Teg wrth y llyw",
        "Gweithiwyd y pwll mawr a wnaeth Edward Hughes yn gyfoethog dan un rheolwr rhyfeddol. Tua 1785 daeth ei bartner "
        "Thomas Williams yn brif asiant mwynfeydd copr Mynydd Parys, a oedd yn eiddo’n rhannol i iarll Uxbridge ac yn rhannol "
        "i deulu Llys Dulas, ac am gyfnod gadawodd y ddau berchennog y rheolaeth i Williams yn unig.[[cite:f23a-dwb-twilliams]]",
        "Bu’r llwyddiant a ddilynodd yn rhyfeddol. Anfonwyd symiau enfawr o gopr allan, a thyfodd gweithfeydd o gwmpas y "
        "mwynglawdd, yn Ravenhead a Stanley yn Swydd Gaerhirfryn, yn Amlwch ei hun, ac yn ardal Treffynnon, gyda llynges o "
        "longau glannau yn hwylio o Borth Amlwch. Cafodd Williams glust y Morlys yn rhyfeloedd Napoleon a tharo bargeinion da "
        "â Chwmni India’r Dwyrain, ac erbyn 1800 dywedai fod hanner adnoddau’r fasnach gopr yn ei ddwylo. I bobl Môn ef oedd "
        "Twm Chwarae Teg.[[cite:f23a-dwb-twilliams]]",
        "## Y brawd yn Swydd Gaerhirfryn",
        "Daeth brawd ieuengaf Edward, Michael, a aned ar 13 Mai 1752, yn gyfoethog yn Swydd Gaerhirfryn ar yr un copr. Roedd "
        "ganddo gyfranddaliadau mewn llongau’n cario glo a mwyn i Amlwch ac oddi yno, yng Nghwmni Llongau Amlwch a Chwmni "
        "Bragdy Amlwch, ac mewn camlesi, glofeydd, chwareli a gweithfeydd brics yn Swydd Gaerhirfryn. Rhwng 1803 a 1806 "
        "cododd Sherdley House ger St Helens; roedd yn un o ynadon mwyaf gweithgar yr ardal, yn ddirprwy-raglaw Swydd "
        "Gaerhirfryn ac yn gyfaill i’r meistr haearn John Wilkinson. Bu farw ar 2 Mai 1825.[[cite:f23a-dwb-mhughes]]",
        "## Cyfyngiad Cinmel",
        "Cynlluniodd Edward Hughes ar gyfer y cenedlaethau ar ei ôl. Bu ei fab William Lewis Hughes yn aelod seneddol dros "
        "Wallingford o 1802 i 1826 ac eto o 1830 i 1831, ac yn 1831 fe’i gwnaed yn Farwn Dinorben. Bu farw yn 1852, a "
        "dilynodd ei fab, yr ail farwn, ef ymhen wyth mis yn unig, ar 6 Hydref 1852, yn ddibriod. Aeth Cinmel wedyn i’w "
        "gefnder Hugh Robert Hughes, dan y cyfyngiad etifeddiaeth a greodd eu taid Edward.[[cite:f23a-dwb-hrhughes]]",
        "Bu Hugh Robert Hughes yn siryf Môn yn 1855 ac yn siryf Sir y Fflint yn 1871, ac yn 1871 daeth yn arglwydd raglaw Sir "
        "y Fflint. Ei gariad mawr oedd hanes hen deuluoedd y gogledd: daeth yn awdurdod ar herodraeth ac achau Cymru, ac "
        "ysgrifennai’n aml i Bye-Gones.[[cite:f23a-dwb-hrhughes]]",
        "Yn 1853 priododd Florentia Emily Liddell, merch yr ail Arglwydd Ravensworth, a’u mab Hugh Seymour Bulkeley Lewis Hughes oedd etifedd yr ystad. Bu farw Hugh Robert Hughes ar 29 Ebrill 1911.[[cite:f23a-dwb-hrhughes]]",
        "## O gopr i Ginmel",
        "Felly cariodd priodas y curad ifanc â Mary Lewis o Lys Dulas, a hanner y bryn diffaith a ddaeth gyda hi, y teulu o "
        "Leiniog i Ginmel. Fel prif berchennog mwynglawdd Parys cafodd Edward Hughes elw mawr, ac arhosodd yr ystad a brynodd "
        "ac a rwymodd wrth ei etifeddion gyda’i linach.[[cite:f23a-dwb-hrhughes]]",
    ],
)

# ================================================================ battles/minden
_c("f23a-cary1-minden", ("Cary and McCance", "Cary a McCance"),
   "Regimental Records of the Royal Welch Fusiliers, vol. I, pp. 128–138: Ferdinand’s British troops, after Minden, Warburg and Campen, 1759–1760",
   ("A. D. L. Cary and Stouppe McCance, Royal United Service Institution, 1921", "A. D. L. Cary a Stouppe McCance, Royal United Service Institution, 1921"),
   ("On 22 August 1758 Ferdinand inspected the British: ‘It is impossible for me to express the satisfaction I felt at the good order in which I found these fine troops’; Mauvillon, a historian of the war who took part in it, gives the British first place in fighting qualities among the elements of Ferdinand’s army; MINDEN authorised on the colour only in 1801; on 2 August M. Dagieu, Lieutenant-Colonel of the Régiment d’Aquitaine and "
    "Commandant of Minden, offered to surrender; at noon Ferdinand took it over with baggage, supplies and stores; the "
    "Hereditary Prince pursued for several days, the French retreating without serious loss save by desertion among their "
    "German and Saxon allies; 19 September at Krofdorf until December, dysentery; British to winter quarters in the "
    "Bishopric of Osnaburg; 1760 the 23rd with the 11th, 33rd and 51st under Major-General Griffin; at Warburg (31 July) "
    "the Hereditary Prince and Spörcken turned the French flank, Granby covered five miles at a full trot; infantry delayed "
    "by heat and morasses; Maxwell’s grenadier battalion, with the 23rd’s grenadier company, ‘greatly distinguished itself, "
    "performing wonders’; the company lost 1 sergeant and 11 privates killed, Captain Patrick Rainey, Lieutenant Philip "
    "Mercier and 19 privates wounded; ten British battalions including the 23rd at the siege of Wesel; the Prince marched "
    "on the night of 15 October to surprise de Castries behind the convent of Campen; from 5 a.m. until noon, then retreat "
    "when ammunition was spent; the 23rd lost 2 sergeants and 19 rank and file killed, 8 officers, 4 sergeants and 97 rank "
    "and file wounded, Lieutenant-Colonel Pole taken prisoner; November mourning for George II with black crape on the "
    "colours and drums.",
    "Arolygodd Ferdinand y Prydeinwyr ar 22 Awst 1758 a mynegi ei fodlonrwydd mawr; rhoes Mauvillon, hanesydd a fu yn y rhyfel, y lle blaenaf i’r Prydeinwyr am ymladd; MINDEN ar y lliw dim ond yn 1801; ar 2 Awst cynigiodd M. Dagieu, cadlywydd Minden, ildio; am hanner dydd cymerodd "
    "Ferdinand hi gyda bagiau a chyflenwadau; ymlidiodd y Tywysog Etifeddol am ddyddiau, y Ffrancod yn ymgilio heb golled "
    "fawr ond drwy ddiffeithio; yn Krofdorf o 19 Medi tan Ragfyr, dysentri; y Prydeinwyr i lety gaeaf yn esgobaeth "
    "Osnabrück; 1760 y 23ain gyda’r 11eg, 33ain a 51ain dan yr Uwchfrigadydd Griffin; yn Warburg (31 Gorffennaf) trodd y "
    "Tywysog Etifeddol a Spörcken ystlys y Ffrancod, marchogodd Granby bum milltir ar drot; y milwyr traed wedi’u dal gan wres "
    "a chorsydd; bataliwn grenadwyr Maxwell, gyda chwmni grenadwyr y 23ain, yn rhagori; collodd y cwmni ringyll ac 11 milwr "
    "yn farw, a’r Capten Patrick Rainey, yr Is-gapten Philip Mercier a 19 milwr yn glwyfedig; deg bataliwn Prydeinig gan "
    "gynnwys y 23ain yng ngwarchae Wesel; gorymdeithiodd y Tywysog nos 15 Hydref i synnu de Castries y tu ôl i leiandy "
    "Campen; o 5 y bore tan hanner dydd, yna ymgilio wedi gwario’r ffrwydron; collodd y 23ain 2 ringyll a 19 milwr yn farw, 8 "
    "swyddog, 4 rhingyll a 97 milwr wedi’u clwyfo, a chymerwyd yr Is-gyrnol Pole yn garcharor; galar am Siôr II ym mis "
    "Tachwedd gyda chrêp du ar y lliwiau a’r drymiau."),
   "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt")

ADD["battle:minden1759"] = dict(
    en=[
        "## The Fortress Surrenders",
        "The roses were for the day after as well. On the morning of 2 August the commandant of Minden, M. Dagieu of the "
        "Régiment d’Aquitaine, offered to surrender the fortress, and at noon Ferdinand took it over, with a great store of "
        "baggage, supplies and stores of every kind.[[cite:f23a-cary1-minden]]",
        "For several days the Hereditary Prince of Brunswick kept up the pursuit, but the French got away without serious "
        "loss, except by desertion among their German and Saxon allies. The army rested at Krofdorf from 19 September until "
        "December, for dysentery had broken out among the troops, and in January 1760 the British went into winter quarters "
        "in the bishopric of Osnabrück.[[cite:f23a-cary1-minden]]",
        "## Warburg",
        "Ferdinand had thought well of his British troops from the first. Inspecting them in August 1758 he wrote: ‘It is impossible for me to express the satisfaction I felt at the good order in which I found these fine troops.’ Mauvillon, a historian who served in the war, gave the British first place in fighting qualities among all the elements of Ferdinand’s army.[[cite:f23a-cary1-minden]]",
        "In 1760 the 23rd marched again, now in a brigade with the 11th, 33rd and 51st under Major General Griffin. On 31 "
        "July, at Warburg on the Diemel, the Hereditary Prince and Spörcken turned the French flank, and the Marquis of "
        "Granby’s cavalry covered five miles at a full trot to share in the glory of the day. The infantry, floundering "
        "through marshes in fierce heat, could not reach the field in time, but the regiment’s grenadier company was there, "
        "in Maxwell’s grenadier battalion, which ‘greatly distinguished itself, performing wonders’.[[cite:f23a-cary1-minden]]",
        "The grenadiers of the 23rd lost a sergeant and eleven privates killed, and Captain Patrick Rainey, Lieutenant "
        "Philip Mercier and nineteen privates wounded.[[cite:f23a-cary1-minden]]",
        "## Before Wesel",
        "That autumn the 23rd went with nine other British battalions to the siege of Wesel, the base of the French army of "
        "the Rhine. On the night of 15 October the Hereditary Prince marched to surprise the French force coming to relieve "
        "the town, encamped behind the convent of Campen near Rheinberg. The firing gave the alarm, and from five in the "
        "morning until noon his men tried in vain to drive the French from a wood, until the infantry had spent all its "
        "ammunition and fell back.[[cite:f23a-cary1-minden]]",
        "The 23rd lost two sergeants and nineteen men killed and more than a hundred wounded, and Lieutenant Colonel Pole, "
        "who had led the regiment at Minden, was taken prisoner.[[cite:f23a-cary1-minden]]",
        "## The Name on the Colour",
        "In November the army put on mourning for King George II, with black crape on the colours and the drums. Many "
        "marches lay ahead, but it was the morning on the plain of Minden that the regiment carried with it always. In 1801 "
        "the 23rd was given leave to bear the word MINDEN on its colour and appointments, in memory of its gallant conduct "
        "that day.[[cite:f23a-cary1-minden]]",
    ],
    cy=[
        "## Y gaer yn ildio",
        "Roedd y rhosynnau i’r diwrnod wedyn hefyd. Fore 2 Awst cynigiodd cadlywydd Minden, M. Dagieu o’r Régiment "
        "d’Aquitaine, ildio’r gaer, ac am hanner dydd cymerodd Ferdinand hi drosodd, gyda storfa fawr o fagiau, cyflenwadau a "
        "nwyddau o bob math.[[cite:f23a-cary1-minden]]",
        "Am rai dyddiau parhaodd Tywysog Etifeddol Brunswick i ymlid, ond dihangodd y Ffrancod heb golled fawr, ac eithrio "
        "drwy ddiffeithio ymhlith eu cynghreiriaid o’r Almaen a Sacsoni. Gorffwysodd y fyddin yn Krofdorf o 19 Medi tan "
        "Ragfyr, gan fod dysentri wedi torri allan ymhlith y milwyr, ac ym mis Ionawr 1760 aeth y Prydeinwyr i lety gaeaf yn "
        "esgobaeth Osnabrück.[[cite:f23a-cary1-minden]]",
        "## Warburg",
        "Bu gan Ferdinand feddwl uchel o’i filwyr Prydeinig o’r dechrau. Wrth eu harolygu ym mis Awst 1758 ysgrifennodd: ‘It is impossible for me to express the satisfaction I felt at the good order in which I found these fine troops.’ Rhoes Mauvillon, hanesydd a fu’n gwasanaethu yn y rhyfel, y lle blaenaf i’r Prydeinwyr am rinweddau ymladd ymhlith holl rannau byddin Ferdinand.[[cite:f23a-cary1-minden]]",
        "Yn 1760 gorymdeithiodd y 23ain eto, yn awr mewn brigâd gyda’r 11eg, y 33ain a’r 51ain dan yr Uwchfrigadydd "
        "Griffin. Ar 31 Gorffennaf, yn Warburg ar afon Diemel, trodd y Tywysog Etifeddol a Spörcken ystlys y Ffrancod, a "
        "marchogodd gwŷr meirch Ardalydd Granby bum milltir ar drot llawn i rannu gogoniant y dydd. Ni allai’r milwyr traed, "
        "a oedd yn ymlafnio drwy gorsydd mewn gwres mawr, gyrraedd y maes mewn pryd, ond roedd cwmni grenadwyr y gatrawd "
        "yno, ym mataliwn grenadwyr Maxwell, a ‘greatly distinguished itself, performing wonders’.[[cite:f23a-cary1-minden]]",
        "Collodd grenadwyr y 23ain ringyll ac un ar ddeg o filwyr yn farw, a chlwyfwyd y Capten Patrick Rainey, yr "
        "Is-gapten Philip Mercier a phedwar ar bymtheg o filwyr.[[cite:f23a-cary1-minden]]",
        "## O flaen Wesel",
        "Yr hydref hwnnw aeth y 23ain gyda naw bataliwn Prydeinig arall i warchae Wesel, canolfan byddin Ffrainc ar y Rhein. "
        "Ar nos 15 Hydref gorymdeithiodd y Tywysog Etifeddol i synnu’r llu Ffrengig a ddeuai i achub y dref, a oedd yn "
        "gwersylla y tu ôl i leiandy Campen ger Rheinberg. Rhoes y saethu rybudd, ac o bump y bore tan hanner dydd ceisiodd "
        "ei wŷr yn ofer yrru’r Ffrancod o goedwig, nes i’r milwyr traed wario’u holl ffrwydron a chilio.[[cite:f23a-cary1-minden]]",
        "Collodd y 23ain ddau ringyll a phedwar ar bymtheg o ddynion yn farw a mwy na chant wedi’u clwyfo, a chymerwyd yr "
        "Is-gyrnol Pole, a arweiniodd y gatrawd ym Minden, yn garcharor.[[cite:f23a-cary1-minden]]",
        "## Yr enw ar y lliw",
        "Ym mis Tachwedd aeth y fyddin i alar am y Brenin Siôr II, gyda chrêp du ar y lliwiau a’r drymiau. Roedd llawer o "
        "orymdeithio o’u blaen, ond y bore ar wastadedd Minden a gariodd y gatrawd gyda hi bob amser. Yn 1801 cafodd y 23ain "
        "ganiatâd i ddwyn y gair MINDEN ar ei lliw a’i chyfarpar, er cof am ei gwrhydri y diwrnod hwnnw.[[cite:f23a-cary1-minden]]",
    ],
)

# ================================================================ legends/lludd
_GEOFF = ("Geoffrey of Monmouth, Histories of the Kings of Britain, trans. Sebastian Evans (Temple Classics, 1904)",
          "Sieffre o Fynwy, Histories of the Kings of Britain, cyf. Sebastian Evans (Temple Classics, 1904)")
_GURL = "https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt"
_c("f23a-geoff-lud", ("Geoffrey of Monmouth", "Sieffre o Fynwy"), "Histories of the Kings of Britain, book III, chapter 20", _GEOFF,
   ("Hely ruled the kingdom for forty years; to him were born three sons, Lud, Cassibelaunus and Nennius; Lud the eldest took "
    "the kingdom; ‘a right glorious city-builder’, he renewed the walls of Trinovantum and girdled it with innumerable "
    "towers, and bade the citizens build houses and stately fabrics so that no city in far-off kingdoms should have fairer "
    "palaces; ‘a man of war, and bountiful in giving of feasts’; he loved this city above all others and sojourned there "
    "the greater part of the year, whence it was named Kaerlud, and after, by corruption, Kaerlondon, and after the "
    "foreign conquerors Londres; buried near the gate called Porthlud in British and Ludgate in Saxon; his sons Androgeus "
    "and Tenuantius were too young to rule, so their uncle Cassibelaunus was raised to the throne; once crowned his bounty and prowess were bruited abroad even in far-off kingdoms; for his bounty and "
    "prowess the kingship of the whole realm fell to him; he gave Trinovantum and the duchy of Kent to Androgeus and the "
    "duchy of Cornwall to Tenuantius, holding them and all the princes of the island in vassalage to himself.",
    "Teyrnasodd Hely am ddeugain mlynedd; ganwyd iddo dri mab, Lud, Cassibelaunus a Nennius; cymerodd Lud, yr hynaf, y "
    "deyrnas; adeiladydd dinasoedd gogoneddus, adnewyddodd furiau Trinovantum a’i hamgylchynu â thyrau dirifedi, a "
    "gorchymyn i’r dinasyddion godi tai ac adeiladau gwych; gŵr rhyfel, hael yn rhoi gwleddoedd; carai’r ddinas hon yn fwy "
    "na’r un ac arhosai yno ran helaethaf y flwyddyn, ac felly fe’i galwyd Kaerlud, wedyn Kaerlondon, ac wedi’r goresgynwyr "
    "estron Londres; claddwyd ef ger y porth a elwir Porthlud yn y Frythoneg a Ludgate yn Saesneg; roedd ei feibion Androgeus "
    "a Tenuantius yn rhy ifanc i deyrnasu, felly codwyd eu hewythr Cassibelaunus i’r orsedd; wedi’i goroni aeth sôn am ei haelioni a’i wrhydri i deyrnasoedd pell; am ei haelioni a’i wrhydri "
    "daeth brenhiniaeth yr holl deyrnas iddo; rhoes Trinovantum a dugiaeth Caint i Androgeus a dugiaeth Cernyw i "
    "Tenuantius, gan eu dal hwy a holl dywysogion yr ynys dano’i hun."), _GURL)
_c("f23a-geoff-troy", ("Geoffrey of Monmouth", "Sieffre o Fynwy"), "Histories of the Kings of Britain, book I, chapter 17", _GEOFF,
   ("Brute founded his city and called it New Troy, which by corruption came to be called Trinovantum; afterward Lud, the "
    "brother of Cassibelaunus, who fought with Julius Caesar, took the helm of the kingdom, surrounded the city with right "
    "noble walls and towers builded with marvellous art, and commanded that it be called Kaerlud, the City of Lud; whence a "
    "contention arose between him and his brother Nennius, who took it ill that he should do away the name of Troy; Gildas "
    "has treated of this contention.",
    "Sefydlodd Brutus ei ddinas a’i galw’n Droea Newydd, a drodd yn Trinovantum; wedyn cymerodd Lud, brawd Cassibelaunus a "
    "ymladdodd â Iŵl Cesar, lyw’r deyrnas, amgylchynu’r ddinas â muriau gwych a thyrau celfydd, a gorchymyn ei galw’n "
    "Kaerlud, Dinas Lud; cododd anghydfod rhyngddo a’i frawd Nennius, a oedd yn anfodlon iddo ddileu enw Troea; mae Gildas "
    "wedi trafod yr anghydfod hwn."), _GURL)

ADD["legend:lludd"] = dict(
    en=[
        "## The Sons of Beli",
        "The dragons of Dinas Emrys belong to the Welsh text. Geoffrey of Monmouth’s History of the Kings of Britain, "
        "written in Latin in the twelfth century, tells of Lludd’s reign in another way, and calls him Lud. Geoffrey calls "
        "his father Hely, who ruled the kingdom for forty years, and gives him three sons, Lud, Cassibelaunus and Nennius. "
        "Lud, the eldest, took the kingdom on his father’s death.[[cite:f23a-geoff-lud]]",
        "Geoffrey praises him as ‘a right glorious city-builder’ and ‘a man of war, and bountiful in giving of feasts’. He "
        "renewed the walls of Trinovantum, girdled the city with innumerable towers, and bade its citizens build houses and "
        "stately buildings, so that no city in far-off kingdoms should have fairer palaces.[[cite:f23a-geoff-lud]]",
        "## From New Troy to London",
        "The city already had a long history. Geoffrey says that Brutus founded it and called it New Troy, a name which in "
        "time became Trinovantum. Lud surrounded it with noble walls and towers built with marvellous art, and commanded that "
        "it be called Kaerlud, the City of Lud.[[cite:f23a-geoff-troy]]",
        "He loved it above all his cities and lived there for the greater part of the year. So it was named Kaerlud after "
        "him, then, as the name changed, Kaerlondon, and after the foreign conquerors came, Londres.[[cite:f23a-geoff-lud]]",
        "Not everyone was pleased. Lud’s brother Nennius, Geoffrey says, took it ill that the name of Troy should be done "
        "away with in his own country, and a dispute arose between the brothers, which Geoffrey leaves to Gildas to tell.[[cite:f23a-geoff-troy]]",
        "## Cassibelaunus and the Sons of Lud",
        "When Lud died, his sons Androgeus and Tenvantius were too young to rule, so their uncle Cassibelaunus was raised to "
        "the throne in their place. As soon as he was crowned, Geoffrey says, his bounty and prowess were spoken of even in far-off kingdoms. His bounty and prowess were so great that the kingship of the whole realm fell to him. "
        "But he did not leave his nephews without lands: he gave Androgeus the city of Trinovantum with the duchy of Kent, "
        "and Tenvantius the duchy of Cornwall, and held them and all the princes of the island under his own crown.[[cite:f23a-geoff-lud]]",
        "It was this Cassibelaunus, Geoffrey reminds his readers, who fought with Julius Caesar. So the line of Beli ran on "
        "from the king who built the walls of London to the king who stood against the might of Rome.[[cite:f23a-geoff-troy]]",
        "## Two Books, One King",
        "The Welsh text and Geoffrey’s Latin tell of the same king from two sides: the Cymraeg text of the plagues he lifted from "
        "the island with his brother’s counsel, Geoffrey of the city he built and the kingdom he left to his brother. Both "
        "remember Lludd son of Beli as a great king of Britain, and his gate, Geoffrey wrote, was still called Porthlud in "
        "British and Ludgate in English.[[cite:f23a-geoff-lud]]",
    ],
    cy=[
        "## Meibion Beli",
        "I’r testun Cymraeg y perthyn dreigiau Dinas Emrys. Mae Historia Sieffre o Fynwy am Frenhinoedd Prydain, a "
        "ysgrifennwyd yn Lladin yn y ddeuddegfed ganrif, yn adrodd teyrnasiad Lludd mewn ffordd arall, ac yn ei alw’n Lud. "
        "Hely yw enw Sieffre ar ei dad, a deyrnasodd am ddeugain mlynedd, ac mae’n rhoi iddo dri mab, Lud, Cassibelaunus a "
        "Nennius. Cymerodd Lud, yr hynaf, y deyrnas wedi marw ei dad.[[cite:f23a-geoff-lud]]",
        "Mae Sieffre yn ei ganmol fel ‘a right glorious city-builder’ ac ‘a man of war, and bountiful in giving of feasts’. "
        "Adnewyddodd furiau Trinovantum, amgylchynodd y ddinas â thyrau dirifedi, a gorchmynnodd i’w dinasyddion godi tai ac "
        "adeiladau gwych, fel na fyddai gan unrhyw ddinas mewn teyrnasoedd pell balasau tecach.[[cite:f23a-geoff-lud]]",
        "## O Droea Newydd i Lundain",
        "Roedd gan y ddinas hanes hir eisoes. Dywed Sieffre mai Brutus a’i sefydlodd a’i galw’n Droea Newydd, enw a drodd "
        "ymhen amser yn Trinovantum. Amgylchynodd Lud hi â muriau gwych a thyrau a godwyd â chelfyddyd ryfeddol, a gorchmynnodd "
        "ei galw’n Kaerlud, Dinas Lud.[[cite:f23a-geoff-troy]]",
        "Carai hi yn fwy na’i holl ddinasoedd ac yno y trigai ran helaethaf y flwyddyn. Felly fe’i henwyd yn Kaerlud ar ei ôl, "
        "yna, wrth i’r enw newid, Kaerlondon, ac wedi i’r goresgynwyr estron ddod, Londres.[[cite:f23a-geoff-lud]]",
        "Nid oedd pawb yn fodlon. Roedd Nennius, brawd Lud, medd Sieffre, yn anfodlon i enw Troea gael ei ddileu yn ei wlad "
        "ei hun, a chododd anghydfod rhwng y brodyr, y mae Sieffre yn ei adael i Gildas ei adrodd.[[cite:f23a-geoff-troy]]",
        "## Cassibelaunus a meibion Lud",
        "Pan fu farw Lud, roedd ei feibion Androgeus a Tenvantius yn rhy ifanc i deyrnasu, felly codwyd eu hewythr "
        "Cassibelaunus i’r orsedd yn eu lle. Cyn gynted ag y coronwyd ef, medd Sieffre, soniwyd am ei haelioni a’i wrhydri hyd yn oed mewn teyrnasoedd pell. Cymaint oedd ei haelioni a’i wrhydri nes i frenhiniaeth yr holl deyrnas ddod "
        "iddo. Ond ni adawodd ei neiaint heb diroedd: rhoes i Androgeus ddinas Trinovantum gyda dugiaeth Caint, ac i Tenvantius "
        "ddugiaeth Cernyw, a’u dal hwy a holl dywysogion yr ynys dan ei goron ei hun.[[cite:f23a-geoff-lud]]",
        "Y Cassibelaunus hwn, medd Sieffre wrth ei ddarllenwyr, a ymladdodd â Iŵl Cesar. Felly rhedodd llinach Beli o’r brenin "
        "a gododd furiau Llundain i’r brenin a safodd yn erbyn nerth Rhufain.[[cite:f23a-geoff-troy]]",
        "## Dau lyfr, un brenin",
        "Mae’r testun Cymraeg a Lladin Sieffre yn sôn am yr un brenin o ddwy ochr: y Cymraeg am y gormesoedd a godwyd oddi ar "
        "yr ynys drwy gyngor ei frawd, Sieffre am y ddinas a gododd a’r deyrnas a adawodd i’w frawd. Mae’r ddau’n cofio Lludd "
        "fab Beli yn frenin mawr ar Brydain, a’i borth, ysgrifennodd Sieffre, yn dal i gael ei alw’n Borthlud yn y Frythoneg a "
        "Ludgate yn Saesneg.[[cite:f23a-geoff-lud]]",
    ],
)

# ================================================================ battles/the-alma
_c("f23a-bm-alma", ("Broughton-Mainwaring", "Broughton-Mainwaring"),
   "Historical Record of the Royal Welch Fusiliers, pp. 177–181 and 216–217: the Alma and after",
   ("Rowland Broughton-Mainwaring, 1889", "Rowland Broughton-Mainwaring, 1889"),
   ("Chester and Bell mentioned in despatches by Sir George Browne, Lysons by Sir De Lacy Evans; the surgeon Mr Watt highly "
    "spoken of; the stone over the officers killed at the Alma, 20 September 1854, the first-named seven buried beneath, "
    "with ‘If we be dead with Christ we shall also live with him’ and ‘Love one another’; the Times telegram of 9 October "
    "1854: ‘lost all its officers but three, of whom Captain Bell is the senior’; a Times correspondent, heights above Alma, "
    "21 September: Browne on a grey horse, the 23rd with eight officers dead and four wounded still rushing to the front, "
    "Browne down in a cloud of dust and up again: ‘Twenty-third, I’m all right: be sure I’ll remember this day!’; Times 10 "
    "October: the brunt borne by the brigade of the 7th, 23rd and 33rd, which advanced against the strongest point over the "
    "most difficult ground; men in the vineyards under tremendous fire plucking half-ripe grapes; a corporal alone in the battery bayoneted three men and was at once promoted serjeant; Raglan’s "
    "despatch, Balaclava, 28 September; in 1857 the regiment left for China, the 3rd division under Lieut.-Col. Bell, V.C., "
    "Lieutenant Luke O’Connor detained in England to be decorated with the Victoria Cross by the Queen in person; a steamer "
    "from India brought news that turned the regiment aside; O’Connor wounded in the shoulder at the Alma and dangerously in "
    "both legs at the second attack on the Redan.",
    "Crybwyllwyd Chester a Bell mewn adroddiadau gan Syr George Browne, a Lysons gan Syr De Lacy Evans; canmolwyd y "
    "llawfeddyg Mr Watt; y garreg dros y swyddogion a laddwyd yn yr Alma, 20 Medi 1854, y saith cyntaf wedi’u claddu dani, "
    "gydag adnodau; telegram y Times, 9 Hydref 1854: collwyd pob swyddog ond tri, a’r Capten Bell yn hynaf; gohebydd y Times, "
    "21 Medi: Browne ar geffyl llwyd, y 23ain ag wyth swyddog yn farw a phedwar wedi’u clwyfo yn dal i ruthro ymlaen, Browne’n "
    "syrthio mewn cwmwl o lwch ac yn codi: ‘Twenty-third, I’m all right: be sure I’ll remember this day!’; Times 10 Hydref: "
    "pwysau’r frwydr ar frigâd y 7fed, 23ain a 33ain; dynion yn y gwinllannoedd dan dân yn tynnu grawnwin hanner aeddfed; corporal ar ei ben ei hun yn y fagnelfa a drywanodd dri dyn ac a "
    "wnaed yn rhingyll ar unwaith; adroddiad Raglan, Balaclafa, 28 Medi; yn 1857 gadawodd y gatrawd am China, y 3edd adran dan "
    "yr Is-gyrnol Bell, VC, a’r Is-gapten Luke O’Connor yn aros yn Lloegr i dderbyn Croes Victoria gan y Frenhines ei hun; "
    "daeth agerlong o India â newyddion a drodd y gatrawd o’i llwybr; clwyfwyd O’Connor yn ei ysgwydd yn yr Alma ac yn "
    "beryglus yn ei ddwy goes yn yr ail ymosodiad ar y Redan."),
   "https://archive.org/download/royalwelchfusiliers1889/RoyalWelchFusiliers1889_djvu.txt")

ADD["battle:alma1854"] = dict(
    en=[
        "## The News at Home",
        "The Alma Fund was raised by people who had waited in dread for news. On the morning of 9 October 1854 a telegram "
        "in The Times told them that the Twenty-third Fusiliers had ‘lost all its officers but three, of whom Captain Bell is "
        "the senior’.[[cite:f23a-bm-alma]]",
        "The Times explained the next day that the brunt of the action had been borne by the brigade of the 7th, the 23rd "
        "and the 33rd, which had advanced against the strongest point of the enemy’s works over the most difficult ground. "
        "Another report told of a corporal of the 23rd who found himself alone in the Russian battery and bayoneted three "
        "men before help came; he was at once promoted sergeant.[[cite:f23a-bm-alma]]",
        "Yet another told how the men of the Light Division, passing through the vineyards in the midst of a tremendous fire, with comrades falling all around them, calmly plucked the half-ripe grapes that hung on the vines.[[cite:f23a-bm-alma]]",
        "## ‘I’ll Remember This Day’",
        "A correspondent of The Times wrote from the heights above the Alma on 21 September of Sir George Browne, the Light "
        "Division’s commander, riding a grey horse in front of his men. The 23rd, with eight officers dead and four "
        "wounded, were still rushing to the front when Sir George went down in a cloud of dust before the battery. He was "
        "soon up again, and shouted, ‘Twenty-third, I’m all right: be sure I’ll remember this day!’[[cite:f23a-bm-alma]]",
        "Lord Raglan’s despatch from Balaclava on 28 September said that Sir George spoke in the highest terms of Lieutenant "
        "Colonel Chester, who had fallen, and of Captain Bell, who succeeded to the command and brought the regiment out of "
        "action. Sir De Lacy Evans praised Major Lysons, and the regiment’s surgeon, Mr Watt, was highly spoken of for his "
        "zeal and skill.[[cite:f23a-bm-alma]]",
        "## The Stone on the Hill",
        "Over the grave of the officers in the Crimea a stone was raised. It names them as officers of the Twenty-third Royal "
        "Welch Fusiliers killed at the battle of the Alma on 20 September 1854, the first seven of them lying beneath it, and "
        "it carries two lines of scripture: ‘If we be dead with Christ we shall also live with him’, and ‘Love one "
        "another’.[[cite:f23a-bm-alma]]",
        "## Bell and O’Connor",
        "The two heroes of that afternoon served on. Luke O’Connor, wounded in the shoulder at the Alma, was wounded again, "
        "dangerously, in both legs at the second attack on the Redan. When the regiment sailed for China in 1857, its third "
        "division went under Lieutenant Colonel Bell, VC, while Lieutenant Luke O’Connor was kept in England to receive the "
        "Victoria Cross from the Queen in person.[[cite:f23a-bm-alma]]",
        "The regiment never reached China. On the voyage a steamer was already hurrying from India with news that needed it "
        "there instead, and the Royal Welch Fusiliers turned to a new war. But the men of 1854 carried with them the "
        "memory of the river, the redoubt and the colours of the Alma.[[cite:f23a-bm-alma]]",
    ],
    cy=[
        "## Y newyddion gartref",
        "Codwyd Cronfa’r Alma gan bobl a fu’n disgwyl newyddion mewn ofn. Fore 9 Hydref 1854 dywedodd telegram yn The Times "
        "wrthynt fod y Twenty-third Fusiliers wedi ‘lost all its officers but three, of whom Captain Bell is the "
        "senior’.[[cite:f23a-bm-alma]]",
        "Eglurodd The Times drannoeth mai brigâd y 7fed, y 23ain a’r 33ain a ddygodd bwysau’r frwydr, wedi iddi symud ymlaen "
        "yn erbyn man cryfaf gwaith y gelyn dros y tir anoddaf. Soniai adroddiad arall am gorporal o’r 23ain a gafodd ei hun "
        "ar ei ben ei hun ym magnelfa’r Rwsiaid a thrywanu tri dyn cyn i help ddod; fe’i gwnaed yn rhingyll ar unwaith.[[cite:f23a-bm-alma]]",
        "Adroddai un arall sut y bu gwŷr yr Adran Ysgafn, wrth fynd drwy’r gwinllannoedd yng nghanol tân ofnadwy, a’u cymrodyr yn syrthio o’u cwmpas, yn hamddenol yn tynnu’r grawnwin hanner aeddfed a hongiai ar y gwinwydd.[[cite:f23a-bm-alma]]",
        "## ‘I’ll remember this day’",
        "Ysgrifennodd gohebydd The Times o’r bryniau uwchben yr Alma ar 21 Medi am Syr George Browne, cadlywydd yr Adran "
        "Ysgafn, yn marchogaeth ceffyl llwyd o flaen ei wŷr. Roedd y 23ain, ag wyth swyddog yn farw a phedwar wedi’u clwyfo, "
        "yn dal i ruthro ymlaen pan syrthiodd Syr George mewn cwmwl o lwch o flaen y fagnelfa. Cododd yn fuan, a gweiddi, "
        "‘Twenty-third, I’m all right: be sure I’ll remember this day!’[[cite:f23a-bm-alma]]",
        "Dywedodd adroddiad yr Arglwydd Raglan o Falaclafa ar 28 Medi fod Syr George yn canmol yn uchel yr Is-gyrnol Chester, "
        "a syrthiodd, a’r Capten Bell, a gymerodd yr awenau ac a ddaeth â’r gatrawd allan o’r frwydr. Canmolodd Syr De Lacy "
        "Evans yr Uwchgapten Lysons, a chafodd llawfeddyg y gatrawd, Mr Watt, glod mawr am ei sêl a’i fedr.[[cite:f23a-bm-alma]]",
        "## Y garreg ar y bryn",
        "Codwyd carreg dros fedd y swyddogion yn y Crimea. Mae’n eu henwi fel swyddogion y Twenty-third Royal Welch "
        "Fusiliers a laddwyd ym mrwydr yr Alma ar 20 Medi 1854, a’r saith cyntaf ohonynt yn gorwedd dani, ac mae arni ddwy "
        "adnod o’r Ysgrythur: ‘If we be dead with Christ we shall also live with him’, a ‘Love one another’.[[cite:f23a-bm-alma]]",
        "## Bell ac O’Connor",
        "Gwasanaethodd dau arwr y prynhawn hwnnw ymlaen. Clwyfwyd Luke O’Connor, a glwyfwyd yn ei ysgwydd yn yr Alma, eto, yn "
        "beryglus, yn ei ddwy goes yn yr ail ymosodiad ar y Redan. Pan hwyliodd y gatrawd am China yn 1857, aeth ei thrydedd "
        "adran dan yr Is-gyrnol Bell, VC, tra cadwyd yr Is-gapten Luke O’Connor yn Lloegr i dderbyn Croes Victoria gan y "
        "Frenhines ei hun.[[cite:f23a-bm-alma]]",
        "Ni chyrhaeddodd y gatrawd China erioed. Ar y fordaith roedd agerlong eisoes yn brysio o India gyda newyddion a "
        "olygai fod ei hangen yno yn lle hynny, a throes y Royal Welch Fusiliers at ryfel newydd. Ond cariodd gwŷr 1854 gyda "
        "hwy gof yr afon, y gaer a lliwiau’r Alma.[[cite:f23a-bm-alma]]",
    ],
)
