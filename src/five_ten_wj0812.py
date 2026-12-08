"""Ten-minute top-up, batch wj0812 (8 December 2026): the Llanidloes rising of 1839, idea 6 of the Welsh Journals
pages (/mnt/project-files/book-pages/welsh-journals-ideas-4dec.md). The page already had an event write-up
(src/event_long_industrial_f.py) and a five-minute top-up (src/five_b23b.py), so it is grown here, not duplicated.
Read for it (no Wikipedia), both on the Internet Archive because Welsh Journals Online is blocked from the cloud:
  C. W. Williams-Wynn, "Rise and Progress of the Volunteers in Montgomeryshire", Montgomeryshire Collections 13 (1880),
    pp. 19-20 (montycollections13powyuoft). The writer's hard words for the Chartists are not repeated.
  E. R. Horsfall-Turner, A Municipal History of Llanidloes (1908), pp. viii, 99, 104-106 and the chronology
    (amunicipalhisto00turngoog)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_WW = "https://archive.org/details/montycollections13powyuoft"
_HT = "https://archive.org/details/amunicipalhisto00turngoog"

_c("wj8-wynn-volunteers", ("Williams-Wynn, 1880", "Williams-Wynn, 1880"),
   "Rise and Progress of the Volunteers in Montgomeryshire (pp. 19–20)",
   ("C. W. Williams-Wynn, Montgomeryshire Collections, volume 13 (Powysland Club, 1880); Internet Archive",
    "C. W. Williams-Wynn, Montgomeryshire Collections, cyfrol 13 (Clwb Powysland, 1880); Internet Archive"),
   ("December 1838: the new workhouse at Caersws threatened; two troops of yeomanry with the Colonel went to Newtown on "
    "Christmas Eve and stood in a field beside the workhouse all through a cold and snowy Christmas Day. Late April 1839: "
    "drilling and pike exercise at Llanidloes, arms collected from farmhouses; the Lord Lieutenant, Viscount Clive, asked "
    "the Home Office for soldiers and Lord John Russell sent three London policemen; over 200 special constables sworn in; "
    "the South Shropshire and Montgomeryshire Yeomanry sent; three prisoners held at the Trewythen Arms were rescued; the "
    "town in the people’s hands from Tuesday night, 30 April, till the Saturday, when the Yeomanry marched in, with a "
    "detachment of the 14th Regiment from Brecon; on the Monday the exits blockaded and four leaders taken, many having "
    "gone over the hills towards South Wales; the hills searched on the 7th and 8th, ‘not unlike a large pack of hounds "
    "drawing a hill-side for their fox’; 32 arrests; prison terms at the assizes, James Morris fifteen years’ "
    "transportation; the last time the regiment was called out in aid of the civil power.",
    "Rhagfyr 1838: bygwth y wyrcws newydd yng Nghaersŵs; aeth dwy fintai o’r iwmyn gyda’r Cyrnol i’r Drenewydd noswyl "
    "Nadolig a sefyll mewn cae ger y wyrcws drwy Ddydd Nadolig oer ac eiraog. Diwedd Ebrill 1839: drilio ac ymarfer â "
    "phicellau yn Llanidloes, casglu arfau o’r ffermydd; gofynnodd yr Arglwydd Raglaw, Is-iarll Clive, i’r Swyddfa "
    "Gartref am filwyr ac anfonodd yr Arglwydd John Russell dri phlismon o Lundain; tyngu dros 200 o gwnstabliaid "
    "arbennig; anfon Iwmyn De Swydd Amwythig a Sir Drefaldwyn; achub tri charcharor yn y Trewythen Arms; y dref yn "
    "nwylo’r bobl o nos Fawrth, 30 Ebrill, hyd y dydd Sadwrn, pan orymdeithiodd yr Iwmyn i mewn, gyda mintai o’r 14eg "
    "Gatrawd o Aberhonddu; ddydd Llun cau’r ffyrdd allan a dal pedwar arweinydd, a llawer wedi mynd dros y bryniau tua "
    "De Cymru; chwilio’r bryniau ar y 7fed a’r 8fed; 32 wedi’u dal; carchar yn y brawdlys, a James Morris yn cael pymtheng "
    "mlynedd o alltudiaeth; y tro olaf i’r gatrawd gael ei galw i helpu’r awdurdod sifil."),
   _WW)

_c("wj8-turner-llanidloes", ("Horsfall-Turner, 1908", "Horsfall-Turner, 1908"),
   "A Municipal History of Llanidloes (pp. viii, 99, 104–106, and the chronology)",
   ("E. R. Horsfall-Turner, A Municipal History of Llanidloes (Llanidloes, 1908); Internet Archive",
    "E. R. Horsfall-Turner, A Municipal History of Llanidloes (Llanidloes, 1908); Internet Archive"),
   ("October 1832: a serious strike of spinners and weavers, fifty special constables sworn in. Mayor for 1838–39: David "
    "Evans, surgeon, son of a surgeon, who lived at the top of Great Oak Street; at the Trewythen Arms he reminded the "
    "crowd how many of them he had brought into the world, the word went round to ‘leave the old doctor pass’, and he was "
    "hit in the back by a stone. At the Montgomeryshire Assizes on 15 July the leaders were charged with riotously "
    "assembling and beginning to pull down the house of David Evans: not the Mayor but the veterinary surgeon and coach "
    "driver who kept the Trewythen Arms. The cases are said to have brought the lawyers Marsh and Hayward some £900 in "
    "fees. 1840: the Council supported the Monster Petition. The preface says the chapter on the Chartists was left out "
    "because a former pupil had a study of it ready for the press.",
    "Hydref 1832: streic ddifrifol gan nyddwyr a gwehyddion, tyngu hanner cant o gwnstabliaid arbennig. Maer 1838–39: David "
    "Evans, meddyg, mab i feddyg, a drigai ar ben Great Oak Street; yn y Trewythen Arms atgoffodd y dyrfa faint ohonynt a "
    "ddaeth i’r byd drwy ei ddwylo, aeth y gair ar led i adael i’r hen feddyg fynd heibio, a thrawyd ef yn ei gefn gan "
    "garreg. Ym Mrawdlys Sir Drefaldwyn ar 15 Gorffennaf cyhuddwyd yr arweinwyr o ymgynnull yn derfysglyd a dechrau "
    "tynnu i lawr dŷ David Evans: nid y Maer ond y milfeddyg a’r gyrrwr coets a gadwai’r Trewythen Arms. Dywedir i’r "
    "achosion ddod â rhyw £900 o ffioedd i’r cyfreithwyr Marsh a Hayward. 1840: cefnogodd y Cyngor y Ddeiseb Fawr. Dywed "
    "y rhagair i’r bennod ar y Siartwyr gael ei gadael allan am fod gan gyn-ddisgybl astudiaeth ohoni yn barod i’r wasg."),
   _HT)

ADD["event:The Llanidloes rising"] = dict(
    en=[
        "## Why Had Llanidloes Grown Restless?",
        "The trouble of 1839 did not come out of a clear sky. Llanidloes was a town of spinners and weavers, and they had stood up for themselves before. In October 1832, the year of the great Reform Act, the spinners and weavers of the town came out on a serious strike, and fifty special constables were sworn in to keep the streets.[[cite:wj8-turner-llanidloes]] The Reform Act had given the vote to men of property, but not to the men who worked the looms and the carding engines, and seven years later many of them were ready to march for the People’s Charter.",
        "The winter before the rising had already brought soldiers into the valley. In December 1838 the new workhouse at Caersws, a few miles down the Severn, was threatened by a Chartist crowd, for the workhouse was hated by poor families all over Wales. The magistrates called for the yeomanry. Two troops rode to Newtown with their Colonel on Christmas Eve, and they spent the whole of Christmas Day standing under arms in a field beside the workhouse, through a cold and snowy day. Nothing more happened, and the horsemen went home.[[cite:wj8-wynn-volunteers]] It was a warning of how the county’s rulers meant to meet the people’s demands: with men on horseback, not with the vote.",
        "## Who Was the Mayor Who Faced the Crowd?",
        "The Mayor of Llanidloes in that hard year was David Evans, a surgeon, the son of a surgeon. He lived in the house at the top of Great Oak Street, where the old Great Oak itself had once stood, the place where the story-tellers of the town gathered on Sunday afternoons.[[cite:wj8-turner-llanidloes]] He had brought many of the young Chartists of Llanidloes into the world, and on the day the crowd came to the Trewythen Arms he used that knowledge bravely.",
        "When the people gathered at the inn, calling for the release of their friends and beginning to pull at the building, the doctor came out to the front door, though he was afraid for his life. He reminded the crowd how many of them owed their very lives to his care, for he had been there at their birth. The crowd took it as a joke, and the word went round to ‘leave the old doctor pass’. Even so, as he hurried away, a stone flew out of the press and struck him hard in the back.[[cite:wj8-turner-llanidloes]] The story was still being told in the town seventy years later, and it says much about Llanidloes: a small place where the Mayor knew the rioters by name, and the rioters knew their Mayor.",
        "!! ll-hall",
        "## How Did the Lord Lieutenant Answer?",
        "Through April 1839 the Chartists of Llanidloes were making ready. They held regular drills, practised with pikes, and towards the end of the month parties went round the farmhouses of the district collecting any guns they could find.[[cite:wj8-wynn-volunteers]] The Lord Lieutenant of Montgomeryshire, Viscount Clive, heir to Powis Castle, sent to the Home Office in London for soldiers. The answer of the Home Secretary, Lord John Russell, was to send three London policemen. The yeomanry officer who told the story forty years later still marked Russell’s three men with an exclamation mark.[[cite:wj8-wynn-volunteers]]",
        "Meanwhile more than two hundred special constables were sworn in, and the yeomanry of two counties, the South Shropshire and the Montgomeryshire, were called out and sent towards the town. Before they could arrive, three Chartists had been arrested and shut up in the Trewythen Arms. That was the spark. As soon as the people heard of the arrests, they broke into the inn, set the prisoners free, and gave the London policemen a rough handling.[[cite:wj8-wynn-volunteers]]",
        "!! cast-powis",
        "## What Happened When the Soldiers Marched In?",
        "From the Tuesday night, 30 April, until the following Saturday, Llanidloes belonged to its own people. On the Saturday the yeomanry rode in, and a detachment of the 14th Regiment of foot marched up from Brecon. The streets were quiet again. The soldiers rested on the Sunday, and on the Monday morning, 6 May, they closed every road out of the town while a search was made for the leaders. Four of them were taken. But many of the Chartists had used the quiet Sunday well, slipping through the lines and away over the hills towards the south, to the iron and coal country where there was work and where few questions were asked.[[cite:wj8-wynn-volunteers]]",
        "The two regiments of yeomanry were sent after them in open order along the hills. A man who saw it told Williams-Wynn that it looked ‘not unlike a large pack of hounds drawing a hill-side for their fox’. For two more days, 7 and 8 May, the horsemen beat through the woods and along the ridges of the upper Severn. In all, thirty-two men were arrested.[[cite:wj8-wynn-volunteers]] It is hard to read those words today without thinking of the weavers who were the fox: working men of a small Welsh town, hunted across their own hills for asking for the vote.",
        "## How Were the Men of Llanidloes Tried?",
        "The leaders came to trial at the Montgomeryshire Assizes on 15 July 1839. They were not charged with treason or with any plot against the Queen, but with having ‘unlawfully and riotously assembled together’, and with beginning to demolish, pull down and destroy ‘the house of David Evans at Llanidloes’.[[cite:wj8-turner-llanidloes]] There were two David Evanses in the town, and this one was not the Mayor. He was the veterinary surgeon and coach driver who had moved from the New Inn to keep the Trewythen Arms, the inn the crowd had broken open.[[cite:wj8-turner-llanidloes]]",
        "Most of those tried were sent to prison for terms of different lengths. The heaviest sentence fell on James Morris, convicted of stabbing a police constable: he was sentenced to fifteen years’ transportation, to be carried to the other side of the world.[[cite:wj8-wynn-volunteers]] The lawyers did well from it all. The town’s historian records that the cases were said to have brought the firm of Marsh and Hayward some £900 in fees, a fortune in a town of weavers.[[cite:wj8-turner-llanidloes]]",
        "## How Did the Town Remember 1839?",
        "Llanidloes did not turn its back on the Charter. In 1840, the year after the rising, the Town Council itself gave its support to the ‘Monster Petition’, the great petition for the Charter that was then being gathered across Britain.[[cite:wj8-turner-llanidloes]] The townsmen who sat on the Council had seen the soldiers in their streets and their neighbours carried off to gaol, and they still put their name to the people’s cause.",
        "For the Montgomeryshire Yeomanry, the hunt across the hills in May 1839 was the last time the regiment was ever called out to help the civil power.[[cite:wj8-wynn-volunteers]] Six months after Llanidloes rose, the Chartists of Gwent marched on Newport, and the story of Chartism in Wales became the story of Newport. But Llanidloes came first. When E. R. Horsfall-Turner wrote the history of the town in 1908, he left out his own chapter on the Chartists, because a former pupil of his had a full study of the rising ready for the press.[[cite:wj8-turner-llanidloes]] Even then, nearly seventy years on, the town still wanted its own rising told in full.",
    ],
    cy=[
        "## Pam yr Aeth Llanidloes yn Anniddig?",
        "Ni ddaeth helynt 1839 o awyr glir. Tref nyddwyr a gwehyddion oedd Llanidloes, ac roeddent wedi sefyll drostynt eu hunain o’r blaen. Ym mis Hydref 1832, blwyddyn y Ddeddf Ddiwygio fawr, aeth nyddwyr a gwehyddion y dref ar streic ddifrifol, a thyngwyd hanner cant o gwnstabliaid arbennig i gadw’r strydoedd.[[cite:wj8-turner-llanidloes]] Rhoesai’r Ddeddf Ddiwygio’r bleidlais i ddynion ag eiddo, ond nid i’r dynion a weithiai’r gwyddiau a’r peiriannau cardio, a saith mlynedd yn ddiweddarach roedd llawer ohonynt yn barod i orymdeithio dros Siarter y Bobl.",
        "Roedd y gaeaf cyn y gwrthryfel eisoes wedi dod â milwyr i’r dyffryn. Ym mis Rhagfyr 1838 bygythiwyd y wyrcws newydd yng Nghaersŵs, ychydig filltiroedd i lawr Hafren, gan dyrfa o Siartwyr, oherwydd câi’r wyrcws ei gasáu gan deuluoedd tlawd drwy Gymru gyfan. Galwodd yr ynadon am yr iwmyn. Marchogodd dwy fintai i’r Drenewydd gyda’u Cyrnol noswyl Nadolig, a threuliasant Ddydd Nadolig cyfan dan arfau mewn cae ger y wyrcws, drwy ddiwrnod oer ac eiraog. Ni ddigwyddodd dim rhagor, ac aeth y marchogion adref.[[cite:wj8-wynn-volunteers]] Roedd yn rhybudd o’r modd y bwriadai rheolwyr y sir ateb gofynion y bobl: â dynion ar gefn ceffyl, nid â’r bleidlais.",
        "## Pwy Oedd y Maer a Wynebodd y Dyrfa?",
        "Maer Llanidloes yn y flwyddyn galed honno oedd David Evans, meddyg, a mab i feddyg. Trigai yn y tŷ ar ben Great Oak Street, lle safai’r Dderwen Fawr ei hun gynt, y fan lle casglai storïwyr y dref ar brynhawniau Sul.[[cite:wj8-turner-llanidloes]] Roedd wedi dod â llawer o Siartwyr ifanc Llanidloes i’r byd, ac ar y diwrnod y daeth y dyrfa at y Trewythen Arms defnyddiodd y wybodaeth honno’n ddewr.",
        "Pan ymgasglodd y bobl wrth y dafarn, yn galw am ryddhau eu cyfeillion ac yn dechrau tynnu ar yr adeilad, daeth y meddyg allan at y drws ffrynt, er ei fod yn ofni am ei fywyd. Atgoffodd y dyrfa faint ohonynt a oedd yn ddyledus am eu bywyd i’w ofal ef, oherwydd bu yno yn eu geni. Cymerodd y dyrfa’r peth yn jôc, ac aeth y gair ar led i adael i’r hen feddyg fynd heibio. Er hynny, wrth iddo frysio ymaith, hedfanodd carreg o’r dorf a’i daro’n galed yn ei gefn.[[cite:wj8-turner-llanidloes]] Roedd y stori’n dal i gael ei hadrodd yn y dref saith deg mlynedd yn ddiweddarach, ac mae’n dweud llawer am Lanidloes: lle bach lle’r adwaenai’r Maer y terfysgwyr wrth eu henwau, ac yr adwaenai’r terfysgwyr eu Maer.",
        "!! ll-hall",
        "## Sut yr Atebodd yr Arglwydd Raglaw?",
        "Drwy fis Ebrill 1839 roedd Siartwyr Llanidloes yn paratoi. Cynhalient ddriliau rheolaidd, ymarfer â phicellau, a thua diwedd y mis aeth criwiau o gwmpas ffermydd yr ardal yn casglu pob gwn y gallent ei gael.[[cite:wj8-wynn-volunteers]] Anfonodd Arglwydd Raglaw Sir Drefaldwyn, Is-iarll Clive, etifedd Castell Powys, at y Swyddfa Gartref yn Llundain am filwyr. Ateb yr Ysgrifennydd Cartref, yr Arglwydd John Russell, oedd anfon tri phlismon o Lundain. Roedd swyddog yr iwmyn a adroddodd y stori ddeugain mlynedd wedyn yn dal i roi ebychnod ar ôl tri dyn Russell.[[cite:wj8-wynn-volunteers]]",
        "Yn y cyfamser tyngwyd mwy na dau gant o gwnstabliaid arbennig, a galwyd iwmyn dwy sir, De Swydd Amwythig a Sir Drefaldwyn, allan a’u hanfon tua’r dref. Cyn iddynt gyrraedd, roedd tri Siartydd wedi’u dal a’u cau yn y Trewythen Arms. Dyna’r wreichionen. Cyn gynted ag y clywodd y bobl am y dal, torasant i mewn i’r dafarn, rhyddhau’r carcharorion, a rhoi triniaeth arw i blismyn Llundain.[[cite:wj8-wynn-volunteers]]",
        "!! cast-powis",
        "## Beth a Ddigwyddodd Pan Ddaeth y Milwyr?",
        "O nos Fawrth, 30 Ebrill, hyd y dydd Sadwrn canlynol, roedd Llanidloes yn eiddo i’w phobl ei hun. Ddydd Sadwrn marchogodd yr iwmyn i mewn, a gorymdeithiodd mintai o’r 14eg Gatrawd o wŷr traed i fyny o Aberhonddu. Roedd y strydoedd yn dawel eto. Gorffwysodd y milwyr ddydd Sul, a bore Llun, 6 Mai, caeasant bob ffordd allan o’r dref tra chwiliwyd am yr arweinwyr. Daliwyd pedwar ohonynt. Ond roedd llawer o’r Siartwyr wedi defnyddio’r Sul tawel yn dda, gan lithro drwy’r rhengoedd a dianc dros y bryniau tua’r de, i wlad yr haearn a’r glo lle’r oedd gwaith, a lle na holid llawer o gwestiynau.[[cite:wj8-wynn-volunteers]]",
        "Anfonwyd y ddwy gatrawd o iwmyn ar eu hôl mewn rhes agored ar hyd y bryniau. Dywedodd un a’i gwelodd wrth Williams-Wynn ei fod yn edrych yn debyg i haid fawr o helgwn yn chwilio llethr am eu llwynog. Am ddau ddiwrnod arall, 7 ac 8 Mai, curodd y marchogion drwy’r coedydd ac ar hyd cefnennau Hafren uchaf. Ar y cyfan, daliwyd deuddeg ar hugain o ddynion.[[cite:wj8-wynn-volunteers]] Anodd darllen y geiriau hynny heddiw heb feddwl am y gwehyddion mai hwy oedd y llwynog: gweithwyr tref fach Gymreig, wedi’u hela ar draws eu bryniau eu hunain am ofyn am y bleidlais.",
        "## Sut y Profwyd Dynion Llanidloes?",
        "Daeth yr arweinwyr gerbron Brawdlys Sir Drefaldwyn ar 15 Gorffennaf 1839. Ni chawsant eu cyhuddo o deyrnfradwriaeth nac o unrhyw gynllwyn yn erbyn y Frenhines, ond o ymgynnull yn anghyfreithlon ac yn derfysglyd, ac o ddechrau dymchwel, tynnu i lawr a dinistrio tŷ David Evans yn Llanidloes.[[cite:wj8-turner-llanidloes]] Roedd dau David Evans yn y dref, ac nid y Maer oedd hwn. Ef oedd y milfeddyg a’r gyrrwr coets a symudasai o’r New Inn i gadw’r Trewythen Arms, y dafarn y torrodd y dyrfa i mewn iddi.[[cite:wj8-turner-llanidloes]]",
        "Anfonwyd y rhan fwyaf o’r rhai a brofwyd i’r carchar am gyfnodau o wahanol hyd. Disgynnodd y ddedfryd drymaf ar James Morris, a gafwyd yn euog o drywanu cwnstabl heddlu: fe’i dedfrydwyd i bymtheng mlynedd o alltudiaeth, i’w gludo i ochr arall y byd.[[cite:wj8-wynn-volunteers]] Gwnaeth y cyfreithwyr yn dda o’r cyfan. Mae hanesydd y dref yn cofnodi y dywedid i’r achosion ddod â rhyw £900 o ffioedd i gwmni Marsh a Hayward, ffortiwn mewn tref o wehyddion.[[cite:wj8-turner-llanidloes]]",
        "## Sut y Cofiodd y Dref 1839?",
        "Ni throdd Llanidloes ei chefn ar y Siarter. Yn 1840, y flwyddyn wedi’r gwrthryfel, rhoddodd Cyngor y Dref ei hun ei gefnogaeth i’r ‘Ddeiseb Fawr’, y ddeiseb enfawr dros y Siarter a gesglid bryd hynny ledled Prydain.[[cite:wj8-turner-llanidloes]] Roedd y trefwyr a eisteddai ar y Cyngor wedi gweld y milwyr yn eu strydoedd a’u cymdogion yn cael eu cludo i’r carchar, ac eto rhoesant eu henw wrth achos y bobl.",
        "I Iwmyn Sir Drefaldwyn, yr helfa ar draws y bryniau ym mis Mai 1839 oedd y tro olaf erioed i’r gatrawd gael ei galw allan i helpu’r awdurdod sifil.[[cite:wj8-wynn-volunteers]] Chwe mis wedi i Lanidloes godi, gorymdeithiodd Siartwyr Gwent ar Gasnewydd, a daeth hanes Siartiaeth yng Nghymru yn hanes Casnewydd. Ond Llanidloes a ddaeth gyntaf. Pan ysgrifennodd E. R. Horsfall-Turner hanes y dref yn 1908, gadawodd allan ei bennod ei hun ar y Siartwyr, am fod gan un o’i gyn-ddisgyblion astudiaeth lawn o’r gwrthryfel yn barod i’r wasg.[[cite:wj8-turner-llanidloes]] Hyd yn oed bryd hynny, bron saith deg mlynedd yn ddiweddarach, roedd y dref yn dal i fynnu cael adrodd ei gwrthryfel ei hun yn llawn.",
    ],
)
