"""Five-minute top-ups, batch b30c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LBS = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints (London, 1907–13), Internet Archive",
        "S. Baring-Gould a J. Fisher, The Lives of the British Saints (Llundain, 1907–13), Internet Archive")
_LBS_S = ("Baring-Gould and Fisher", "Baring-Gould a Fisher")
_WCD = ("Peter C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993), Internet Archive",
        "Peter C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993), Internet Archive")
_WCD_S = ("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary")
_WCD_U = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.d.-1000"
_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (London, 1911), Internet Archive",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Llundain, 1911), Internet Archive")
_LL1 = ("Lloyd, History of Wales I", "Lloyd, Hanes Cymru I")
_LL2 = ("Lloyd, History of Wales II", "Lloyd, Hanes Cymru II")
_L1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_PEN = ("Pennant, Tours in Wales", "Pennant, Tours in Wales")
_PEN_BY = ("Thomas Pennant, Tours in Wales, edited by John Rhŷs (Caernarvon: H. Humphreys, 1883), Internet Archive",
           "Thomas Pennant, Tours in Wales, golygwyd gan John Rhŷs (Caernarfon: H. Humphreys, 1883), Internet Archive")
_EV = ("Evans, Wales and the Wars of the Roses", "Evans, Wales and the Wars of the Roses")
_EV_BY = ("H. T. Evans, Wales and the Wars of the Roses (Cambridge University Press, 1915), Internet Archive",
          "H. T. Evans, Wales and the Wars of the Roses (Gwasg Prifysgol Caergrawnt, 1915), Internet Archive")
_EV_U = "https://archive.org/details/waleswarsofroses00evanuoft"
_OW = ("The Life of Robert Owen", "The Life of Robert Owen")
_OW_BY = ("Robert Owen, The Life of Robert Owen, Written by Himself (1857; London: G. Bell, Bohn’s Popular Library, 1920), Internet Archive",
          "Robert Owen, The Life of Robert Owen, Written by Himself (1857; Llundain: G. Bell, Bohn’s Popular Library, 1920), Internet Archive")
_OW_U = "https://archive.org/details/lifeofrobertowen00owenuoft"

# ---------------------------------------------------------------- sources
_c("f30c-lbs-curig", _LBS_S, "The Lives of the British Saints, vol. II, pp. 192–197: S. Curig", _LBS,
   ("Lewis Morris says Curig first rested on the hill in Llangurig parish after landing at Aberystwyth; the rock is still called "
    "Eisteddfa Gurig, on a hill 1,358 feet above the sea; Buchedd Ciric is in Llanstephan MSS 34 (end of the sixteenth century) and "
    "104 (early eighteenth); in MS 164 is a poem by Rhisiart ab Rhys of Llanharan in which Curig and other Welsh saints are invoked; "
    "Sion Ceri calls him ‘a youth, gentle, eloquent and learned’; Emyn Curig Sant has a lectio and five collects in prose, and praises "
    "one who ‘rejected a lordly life, from a pure heart and the wisdom of a perfect man’, with copies in Llanstephan MSS 3 (fifteenth "
    "century) and 117 (sixteenth); the windows put in at Llangurig’s restoration in 1878 show in the east window Maelgwn Gwynedd handing "
    "the nun a box with the deeds of the land, Curig as a bishop with pastoral staff in the centre, his landing at Aberystwyth and his "
    "building of the church; a side window shows Elidan holding a spear and the model of a church; another shows Maelgwn, overcome by "
    "devotion, offering a deed of lands to an image of the child Curig, his white horse running away behind; the church was described by "
    "Col. Lloyd-Verney (1892) and Archdeacon Thomas (Arch. Camb., 1903); his course from Wales may perhaps be traced at Coryton on the Lyd "
    "in Devon (doubtful) and at Egloskerry, where he is patron, beyond the Tamar.",
    "Dywed Lewis Morris i Gurig orffwys gyntaf ar y bryn ym mhlwyf Llangurig wedi glanio yn Aberystwyth; gelwir y graig o hyd yn "
    "Eisteddfa Gurig, ar fryn 1,358 troedfedd uwch y môr; mae Buchedd Ciric yn llawysgrifau Llansteffan 34 (diwedd yr unfed ganrif ar "
    "bymtheg) a 104 (dechrau’r ddeunawfed); yn llawysgrif 164 mae cerdd gan Risiart ap Rhys o Lanharan sy’n galw ar Gurig a saint eraill "
    "Cymru; geilw Siôn Ceri ef yn llanc tirion, huawdl a dysgedig; mae gan Emyn Curig Sant lectio a phum colect mewn rhyddiaith, ac mae’n "
    "canmol un a wrthododd fywyd arglwyddaidd o galon bur a doethineb gŵr perffaith, gyda chopïau yn llawysgrifau Llansteffan 3 (y "
    "bymthegfed ganrif) a 117 (yr unfed ganrif ar bymtheg); mae’r ffenestri a osodwyd pan adferwyd Llangurig yn 1878 yn dangos yn y "
    "ffenestr ddwyreiniol Faelgwn Gwynedd yn estyn i’r lleian flwch â gweithredoedd y tir, Curig yn esgob â’i fagl yn y canol, ei lanio yn "
    "Aberystwyth a’i godi’r eglwys; mae ffenestr ochr yn dangos Elidan yn dal gwaywffon a model o eglwys; un arall yn dangos Maelgwn, wedi’i "
    "orchfygu gan ddefosiwn, yn cynnig gweithred tir i ddelw o’r plentyn Curig, a’i geffyl gwyn yn rhedeg ymaith o’r tu ôl; disgrifiwyd yr "
    "eglwys gan y Cyrnol Lloyd-Verney (1892) a’r Archddiacon Thomas (Arch. Camb., 1903); efallai y gellir olrhain ei daith o Gymru yn "
    "Coryton ar afon Lyd yn Nyfnaint (amheus) ac yn Egloskerry, lle mae’n nawddsant, y tu hwnt i afon Tamar."),
   "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f30c-wcd-curig", _WCD_S, "A Welsh Classical Dictionary: Curig Lwyd, St.", _WCD,
   ("Curig is the saint of Llangurig in Arwystli, Eglwys Fair a Churig in Amgoed, Capel Curig in Arllechwedd, Porthceri in Glamorgan, "
    "Capel Cirig (gone) in Newport, Dyfed, and a chapel (gone) under Langstone, Gwent; through confusion with the child martyr Cyriacus, "
    "Capel Curig has been called Capel Curig a’i fam Iulitta, and Llanilid in Glamorgan, the church of the Welsh saint Ilid, Llanilid a "
    "Churig; Egloskerry, four and a half miles west-north-west of Launceston in Cornwall, is said to be dedicated to Curig.",
    "Curig yw sant Llangurig yn Arwystli, Eglwys Fair a Churig yn Amgoed, Capel Curig yn Arllechwedd, Porthceri ym Morgannwg, Capel Cirig "
    "(diflanedig) yn Nhrefdraeth, Dyfed, a chapel (diflanedig) dan Langstone, Gwent; oherwydd ei gymysgu â’r merthyr bach Cyriacus, galwyd "
    "Capel Curig yn Gapel Curig a’i fam Iulitta, a Llanilid ym Morgannwg, eglwys y santes Gymreig Ilid, yn Llanilid a Churig; dywedir bod "
    "Egloskerry, bedair milltir a hanner i’r gorllewin-ogledd-orllewin o Launceston yng Nghernyw, wedi’i chysegru i Gurig."),
   _WCD_U)

_c("f30c-ll1-tribes", _LL1, "A History of Wales, vol. I, ch. I: the peoples of early Gwynedd", _LLOYD,
   ("Ptolemy’s ‘Cape of the Gangani’, the point of Llŷn, gives the name of one people; the chronicler who calls Degannwy ‘arx Decantorum’ "
    "gives another; the ‘Decangi’ of Tacitus, dwelling not far from ‘the sea which looks towards Ireland’, may be counted a third people "
    "of Gwynedd, and Sir John Rhŷs held that the true form of the name is ‘Deceangli’.",
    "Mae ‘Penrhyn y Gangani’ Ptolemi, pen draw Llŷn, yn rhoi enw un bobl; mae’r cronicl sy’n galw Degannwy yn ‘arx Decantorum’ yn rhoi un "
    "arall; gellir cyfrif ‘Decangi’ Tacitus, a drigai heb fod ymhell o’r môr sy’n wynebu Iwerddon, yn drydedd bobl yng Ngwynedd, a daliai "
    "Syr John Rhŷs mai ‘Deceangli’ yw gwir ffurf yr enw."),
   _L1)
_c("f30c-ll1-ostorius", _LL1, "A History of Wales, vol. I, ch. III: Ostorius and the Decangi", _LLOYD,
   ("When Ostorius came, the peoples of what is now Wales, from the mouth of the Dee to that of the Wye, were in active hostility, raiding "
    "the newly conquered districts; he attacked the Decangi, who had probably been among the chief raiders of the border, and almost "
    "reached the shores of the Irish Sea; true to their highland ways they would not be drawn into the open field, so their strength was "
    "not laid low; troubles among the Brigantes called him away, and he turned to the Silures, led by Caratacus, who had thrown in his lot "
    "with the hill folk of the west, ‘strangers to him in speech and in manners, but his comrades in love of liberty’.",
    "Pan ddaeth Ostorius roedd pobloedd yr hyn sydd heddiw’n Gymru, o aber Dyfrdwy hyd aber Gwy, yn elyniaethus agored, yn ymosod ar y "
    "tiroedd newydd eu goresgyn; ymosododd ar y Decangi, a fu’n debyg ymhlith prif ymosodwyr y goror, a chyrraedd bron at lannau Môr "
    "Iwerddon; yn ffyddlon i ddulliau’r mynydd ni fynnent eu tynnu i’r maes agored, ac felly ni thorrwyd eu nerth; galwodd helyntion y "
    "Brigantes ef ymaith, a throdd at y Silwriaid, dan arweiniad Caradog, a fwriodd ei goelbren gyda gwŷr bryniau’r gorllewin, dieithriaid "
    "iddo o ran iaith ac arfer ond ei gymrodyr yng nghariad rhyddid."),
   _L1)
_c("f30c-ll1-mona", _LL1, "A History of Wales, vol. I, ch. III, pp. 54–56: Suetonius Paulinus and Mona", _LLOYD,
   ("Paulinus turned to the north-west side of the province, open to the Ordovices, the Decangi and the Brigantes; strong camps were set "
    "up at Lindum, Deva and Viroconium, bases of the Ninth, Twentieth and Fourteenth Legions, joined to Kent by Watling Street; Mona, "
    "fertile and sheltered by the barrier of Snowdonia, held a large population and the rites of Druidism; he judged a blow there would "
    "have a moral effect out of proportion to the injury; in AD 60 or 61 flat-bottomed ships carried the legionaries over the shallows of "
    "the Menai, while the auxiliary cavalry crossed on their horses; Tacitus gives hardly any clue to the spot: the sands between Aber "
    "and Beaumaris may be suggested as confidently as the narrower reaches near Port Dinorwic; John Davies, rector of Newborough (d. 1695), "
    "first suggested Llanidan, followed by Rowlands, who cites ‘Pant yr Yscraphie’; the sacred groves were cut down and a camp and "
    "garrison set to hold the island.",
    "Trodd Paulinus at ochr ogledd-orllewinol y dalaith, yn agored i’r Ordofigiaid, y Decangi a’r Brigantes; codwyd gwersylloedd cryf yn "
    "Lindum, Deva a Viroconium, canolfannau’r Nawfed, yr Ugeinfed a’r Bedwaredd Leng ar Ddeg, a gysylltid â Chaint gan Watling Street; "
    "roedd Môn, yn ffrwythlon ac yng nghysgod mur Eryri, yn dal poblogaeth fawr a defodau’r derwyddon; barnodd y byddai ergyd yno’n "
    "effeithio ar ysbryd y gelyn ymhell y tu hwnt i’r niwed ei hun; yn 60 neu 61 OC cludodd llongau gwaelod-gwastad y llengfilwyr dros "
    "fasau’r Fenai, a’r marchogion cynorthwyol yn croesi ar gefn eu meirch; prin y rhydd Tacitus unrhyw awgrym o’r fan: gellir awgrymu’r "
    "tywod rhwng Aber a Biwmares mor hyderus â’r culfor ger y Felinheli; John Davies, rheithor Niwbwrch (bu farw 1695), a awgrymodd "
    "Lanidan gyntaf, a’i ddilyn gan Rowlands, sy’n enwi ‘Pant yr Yscraphie’; torrwyd y llwyni cysegredig a gosod gwersyll a gwarchodlu i "
    "ddal yr ynys."),
   _L1)
_c("f30c-ll1-lead", _LL1, "A History of Wales, vol. I, ch. III, pp. 64–65: the country of the Decangi", _LLOYD,
   ("On the western side of the Dee estuary lay the country of the Decangi; even the course of the road to Caerhun has not been made "
    "out; Camden first argued that Bodfari must be the Varae of the Itinerary, said to be 32 miles from Deva and 18 from Conovium, but "
    "the old forms of the name, such as Bottyfarru, imply Bod Tyfarru, the dwelling of Tyfarru, and the identification has no "
    "philological basis; in a region so close to Deva the Romans were in full possession of the country.",
    "Ar ochr orllewinol aber Dyfrdwy roedd gwlad y Decangi; ni ddarganfuwyd hyd yn oed llwybr y ffordd i Gaerhun; Camden a ddadleuodd "
    "gyntaf mai Bodfari oedd Varae yr Itinerari, a roddir 32 milltir o Deva a 18 o Conovium, ond mae hen ffurfiau’r enw, fel Bottyfarru, "
    "yn awgrymu Bod Tyfarru, sef cartref Tyfarru, ac nid oes sail ieithyddol i’r cysylltiad; mewn ardal mor agos at Deva roedd y "
    "Rhufeiniaid yn llwyr feddiannu’r wlad."),
   _L1)

_c("f30c-wcd-pryderi", _WCD_S, "A Welsh Classical Dictionary: Pryderi ap Pwyll", _WCD,
   ("A triad says Pryderi kept the swine of Pendaran Dyfed in Glyn Cuch in Emlyn so well that he was called one of the Three Powerful "
    "Swineherds of the Island of Britain; they were the seven animals Pwyll brought from Annwn, though in the Fourth Branch they were "
    "‘sent’ to Pryderi by Arawn; his burial place Maen Tyuyawc was amended to Maen Tyryawc, Maentwrog, by Lady Charlotte Guest, approved "
    "by John Rhŷs and PKM; the Stanzas of the Graves in the Black Book of Carmarthen say ‘At Aber Gwenoli is the grave of Pryderi’; Aber "
    "Gwenoli is where the stream Gwenoli, rising near Llyn Tecwyn, flows into the river of the Felenrhyd near Ivy Bridge, about a mile "
    "south-west of Maentwrog; Dafydd ap Gwilym calls Dyfed ‘Pryderi dir’; the Book of Taliesin has ‘Perfect was the prison of Gwair in "
    "Caer Siddi, according to the story of Pwyll and Pryderi’, and ‘Perfect is my seat in Caer Siddi, neither plague nor age strikes him "
    "who is therein: Manawyd and Pryderi know’; his first name, Gwri Wallt Eurin, appears as Gware Gwallt Eurin and Gwrfan Wallt Afwyn "
    "among the men of Arthur’s court in Culhwch and Olwen.",
    "Dywed triawd fod Pryderi’n cadw moch Pendaran Dyfed yng Nglyn Cuch yn Emlyn mor dda nes ei alw’n un o Dri Meichiad Grymus Ynys "
    "Prydain; y saith anifail a ddaeth Pwyll o Annwn oeddent, er mai Arawn a’u ‘hanfonodd’ at Bryderi yn y Bedwaredd Gainc; diwygiwyd "
    "ei fan claddu, Maen Tyuyawc, yn Maen Tyryawc, sef Maentwrog, gan Arglwyddes Charlotte Guest, a chytunodd John Rhŷs a PKM; dywed "
    "Englynion y Beddau yn Llyfr Du Caerfyrddin mai yn Aber Gwenoli y mae bedd Pryderi; Aber Gwenoli yw’r fan lle mae nant Gwenoli, sy’n "
    "codi ger Llyn Tecwyn, yn llifo i afon y Felenrhyd ger Pont Ivy, tua milltir i’r de-orllewin o Faentwrog; geilw Dafydd ap Gwilym "
    "Ddyfed yn ‘Pryderi dir’; yn Llyfr Taliesin sonnir am garchar Gwair yng Nghaer Siddi yn ôl ystori Pwyll a Phryderi, ac am sedd "
    "berffaith yng Nghaer Siddi lle nad oes na haint na henaint, fel y gŵyr Manawyd a Phryderi; mae ei enw cyntaf, Gwri Wallt Eurin, yn "
    "ymddangos fel Gware Gwallt Eurin a Gwrfan Wallt Afwyn ymhlith gwŷr llys Arthur yn Culhwch ac Olwen."),
   _WCD_U)

_c("f30c-wcd-branwen", _WCD_S, "A Welsh Classical Dictionary: Branwen ferch Llŷr Llediaith", _WCD,
   ("The Welsh poets nearly always call her Bronwen, Dafydd ap Gwilym among them, and it is spelt so once in the White Book text of "
    "Branwen; the name Branwen is probably an adaptation of Bronwen, ‘white breast’, the vowel influenced by her brother Bran’s name; her "
    "name is kept near the Alaw in Ynys Bronwen, the site known as Bedd Bronwen, and there is a Tŵr Bronwen at Harlech; the name seems to "
    "have passed into the Tristan romances as Brangien, the maid who went with Iseult from Ireland to Cornwall; the entry cites the "
    "White Book (WM) and Red Book (RM) texts throughout.",
    "Bron bob amser geilw’r beirdd hi’n Bronwen, Dafydd ap Gwilym yn eu plith, ac fe’i sillefir felly unwaith yn nhestun Branwen yn y "
    "Llyfr Gwyn; mae’n debyg mai addasiad o Bronwen, ‘bron wen’, yw Branwen, a’r llafariad wedi’i dylanwadu gan enw ei brawd Brân; "
    "cedwir ei henw ger afon Alaw yn Ynys Bronwen, safle a elwir Bedd Bronwen, ac mae Tŵr Bronwen yn Harlech; ymddengys i’r enw fynd i "
    "ramantau Trystan fel Brangien, y forwyn a aeth gydag Esyllt o Iwerddon i Gernyw; mae’r cofnod yn cyfeirio drwyddo at destunau’r "
    "Llyfr Gwyn (WM) a’r Llyfr Coch (RM)."),
   _WCD_U)
_c("f30c-guest-branwen", ("Guest, The Mabinogion", "Guest, The Mabinogion"), "Branwen the Daughter of Llyr, pp. 43–47",
   ("Lady Charlotte Guest, The Mabinogion, translated from the Red Book of Hergest (London: J. M. Dent, Temple Classics), Internet Archive",
    "Arglwyddes Charlotte Guest, The Mabinogion, cyfieithiad o Lyfr Coch Hergest (Llundain: J. M. Dent, Temple Classics), Internet Archive"),
   ("Bendigeid Vran commands the seven to cut off his head and bury it in the White Mount in London, with the face towards France; they "
    "will feast seven years in Harlech, the birds of Rhiannon singing to them, and stay at Gwales in Penvro fourscore years until they open "
    "the door towards Aber Henvelen and Cornwall; after Branwen’s burial on the banks of the Alaw they meet a multitude who tell them that "
    "Caswallawn son of Beli has conquered the Island of the Mighty and is crowned in London, and that Caradawc son of Bran’s heart broke "
    "for grief; Pendaran Dyved, a young page, escaped into the wood; they go on to Harlech; the Branch ends with the seven years’ banquet "
    "in Harlech, the singing of the birds of Rhiannon and the sojourn of the head for fourscore years.",
    "Gorchmynna Bendigeidfran i’r saith dorri ei ben a’i gladdu yn y Gwynfryn yn Llundain â’i wyneb tua Ffrainc; byddant yn gwledda saith "
    "mlynedd yn Harlech ac adar Rhiannon yn canu iddynt, ac yn aros yng Ngwales ym Mhenfro bedwar ugain mlynedd nes agor y drws tuag at Aber "
    "Henfelen a Chernyw; wedi claddu Branwen ar lan Alaw cyfarfyddant â thyrfa sy’n dweud bod Caswallon fab Beli wedi goresgyn Ynys y Cedyrn "
    "a’i goroni yn Llundain, a bod calon Caradog fab Brân wedi torri o hiraeth; dihangodd Pendaran Dyfed, yn was ieuanc, i’r coed; ânt "
    "ymlaen i Harlech; terfyna’r Gainc â gwledd saith mlynedd Harlech, canu adar Rhiannon ac arhosiad y pen am bedwar ugain mlynedd."),
   "https://archive.org/details/TheMabinogionGuest1902")

_c("f30c-lbs-tangwn", _LBS_S, "The Lives of the British Saints, vol. IV, pp. 207–209: S. Talhaiarn; S. Tangwn ab Caradog Freichfras", _LBS,
   ("The church meant as Talhaiarn’s is Llanfair Talhaiarn in Denbighshire; in the list of Welsh parishes in Peniarth MS 147, of about "
    "1566, it is ‘Llanfair ddol hayarn’, and Dolhaiarn or Talhaiarn is one of the townships of the parish; in Breton the name occurs as "
    "Talouarn; to Taliesin ‘Talhaiarn was the greatest sywedydd’, prophet or astrologer; Tangwn ab Caradog Freichfras was son of Caradog "
    "by Tegau Eurfron and brother of SS. Cadfarch, Cawrdaf and Maethlu; the older genealogies make him patron of the little church of "
    "Llangoed in Anglesey, sometimes given to Tangwn and Cawrdaf together; his day is in no calendar, but the festival of Llangoed is "
    "given as 15 December (N. Owen, History of Anglesey, 1775).",
    "Llanfair Talhaearn yn sir Ddinbych yw’r eglwys a olygir yn eglwys Talhaearn; yn rhestr plwyfi Cymru yn llawysgrif Peniarth 147, tua "
    "1566, ‘Llanfair ddol hayarn’ yw, a Dolhaearn neu Dalhaearn yw un o drefgorddau’r plwyf; yn Llydaweg ceir yr enw fel Talouarn; i "
    "Daliesin, Talhaearn oedd y sywedydd mwyaf; roedd Tangwn ap Caradog Freichfras yn fab i Garadog o Degau Eurfron ac yn frawd i’r saint "
    "Cadfarch, Cawrdaf a Maethlu; gwna’r achau hŷn ef yn nawddsant eglwys fach Llangoed ym Môn, a roddir weithiau i Dangwn a Chawrdaf "
    "ynghyd; nid yw ei ŵyl mewn unrhyw galendr, ond rhoddir gŵyl Llangoed ar 15 Rhagfyr (N. Owen, History of Anglesey, 1775)."),
   "https://archive.org/details/livesofbritishsa04bariuoft")
_c("f30c-lbs-tathan", _LBS_S, "The Lives of the British Saints, vol. IV, pp. 211–213: S. Tathan", _LBS,
   ("Tathan crossed to Britain with his disciples and landed on the coast of Gwent, probably at Portskewett, not far from Caerwent; "
    "Caradog, king of the two Gwents, went to him with his twenty-four knights and asked him to found a monastic school at Caerwent; the "
    "king gave him land near the city, from the high road to the river, where he founded a church in honour of the Holy Trinity with "
    "twelve canons; Caradog later built a palace by the Severn and gave Caerwent and its land to Tathan ‘for a perpetual inheritance’; "
    "Tathan’s college became a famous clas: five ‘presbiteri Tathiu’ witnessed King Gruffudd’s privilege in the time of Bishop Herwald "
    "(consecrated 1056), and the Book of Llandaf names the ‘abbas Guentoniae urbis’ and the ‘lector urbis Guenti’.",
    "Croesodd Tathan i Brydain gyda’i ddisgyblion a glanio ar arfordir Gwent, ym Mhorth Sgiwed yn ôl pob tebyg, heb fod ymhell o Gaer-went; "
    "aeth Caradog, brenin y ddau Went, ato gyda’i bedwar marchog ar hugain a gofyn iddo sefydlu ysgol fynachaidd yng Nghaer-went; rhoddodd "
    "y brenin iddo dir ger y ddinas, o’r briffordd hyd yr afon, lle sefydlodd eglwys er anrhydedd i’r Drindod Sanctaidd â deuddeg canon; "
    "yn ddiweddarach cododd Caradog lys ar lan Hafren a rhoi Caer-went a’i thir i Dathan yn etifeddiaeth dragwyddol; daeth coleg Tathan yn "
    "glas enwog: tystiodd pump ‘presbiteri Tathiu’ i fraint y Brenin Gruffudd yn nyddiau’r Esgob Herwald (cysegrwyd 1056), ac enwa Llyfr "
    "Llandaf yr ‘abbas Guentoniae urbis’ a’r ‘lector urbis Guenti’."),
   "https://archive.org/details/livesofbritishsa04bariuoft")
_c("f30c-wcd-tangwn", _WCD_S, "A Welsh Classical Dictionary: Tangwn ap Caradog Freichfras", _WCD,
   ("Co-patron of Llangoed in Anglesey with his brother Cawrdaf; his parentage is in Bonedd y Saint, but A. W. Wade-Evans took him for "
    "an error for Cawrdaf; his festival is given as 15 December, perhaps an error for 5 December, the day of Cawrdaf.",
    "Cyd-nawddsant Llangoed ym Môn gyda’i frawd Cawrdaf; rhoddir ei dras ym Monedd y Saint, ond credai A. W. Wade-Evans mai camgymeriad am "
    "Gawrdaf ydoedd; rhoddir ei ŵyl ar 15 Rhagfyr, efallai’n gamgymeriad am 5 Rhagfyr, dydd Cawrdaf."),
   _WCD_U)

_c("f30c-ll2-1282", _LL2, "A History of Wales, vol. II, ch. XX, pp. 762–764: the death of Llywelyn", _LLOYD,
   ("In November 1282 Llywelyn appeared in the highlands of Builth to make a diversion in the south; the castle stood on the south side "
    "of the Irfon where it falls into the Wye, lately rebuilt at great cost and held by John Giffard; he died not at the head of his army "
    "but almost alone, in an unregarded corner of the field, hastening to rejoin the troops holding the north bank of the Irfon; Stephen "
    "Frankton, who struck him down, knew not what he had done; the true story of 11 December will probably never be known; his head was "
    "sent to Edward and on to London; the body was buried in the abbey of Cwm Hir, where nothing marks the grave; Eleanor had died in "
    "childbirth in June and was buried at Llanfaes; little Gwenllian spent her days as a nun of Sempringham; Lloyd translates the poet: "
    "‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’",
    "Yn Nhachwedd 1282 ymddangosodd Llywelyn ym mynydd-dir Buellt i dynnu sylw at y de; safai’r castell ar ochr ddeheuol Irfon lle mae’n "
    "llifo i Wy, newydd ei ailadeiladu ar gost fawr a’i ddal gan John Giffard; bu farw nid ar ben ei fyddin ond bron ar ei ben ei hun, "
    "mewn cornel ddi-sylw o’r maes, ar frys i ail-ymuno â’r milwyr a ddaliai lan ogleddol Irfon; ni wyddai Stephen Frankton, a’i trawodd, "
    "beth a wnaethai; mae’n debyg na wyddys byth wir hanes 11 Rhagfyr; anfonwyd ei ben at Edward ac ymlaen i Lundain; claddwyd y corff yn "
    "abaty Cwm Hir, lle nad oes dim yn nodi’r bedd; buasai Eleanor farw wrth eni plentyn ym Mehefin a’i chladdu yn Llan-faes; treuliodd "
    "Gwenllian fach ei hoes yn lleian yn Sempringham; cyfieithia Lloyd y bardd: ‘O God! that the sea might engulf the land! Why are we "
    "left to long-drawn weariness?’"),
   _L2)

_c("f30c-ll1-after", _LL1, "A History of Wales, vol. I, ch. III, pp. 56–57: after the great rebellion", _LLOYD,
   ("Paulinus fought with the Fourteenth Legion, a detachment of the Twentieth and some auxiliaries; the main body of the Twentieth was left "
    "to hold Deva, and the Second stayed at Isca; there could now be no aggressive move against the western tribes; Paulinus was recalled, "
    "and Petronius Turpilianus was sent with orders to show clemency and begin no new enterprise; he was followed by Trebellius Maximus and "
    "Vettius Bolanus, under whom the legions were idle; Agricola had served as a military tribune under Paulinus and had gone through the "
    "great rebellion, and the moderation of his rule may owe much to that year.",
    "Ymladdodd Paulinus gyda’r Bedwaredd Leng ar Ddeg, mintai o’r Ugeinfed a rhai milwyr cynorthwyol; gadawyd prif gorff yr Ugeinfed i ddal "
    "Deva, ac arhosodd yr Ail yn Isca; ni allai fod sôn mwyach am ymosod ar lwythau’r gorllewin; galwyd Paulinus yn ôl, ac anfonwyd "
    "Petronius Turpilianus â gorchymyn i ddangos trugaredd a dechrau dim menter newydd; fe’i dilynwyd gan Trebellius Maximus a Vettius "
    "Bolanus, a than y rhain bu’r llengoedd yn segur; buasai Agricola’n dribiwn milwrol dan Paulinus a mynd drwy’r gwrthryfel mawr, ac efallai "
    "fod cymedroldeb ei reolaeth yn ddyledus i’r flwyddyn honno."),
   _L1)

_c("f30c-pen3-penmynydd", _PEN, "Tours in Wales, vol. III, pp. 44–49: Penmynnydd, House of Tudor", _PEN_BY,
   ("Penmynydd lies about two miles south of Plas Gwyn; Henry VII early in his reign issued a commission to Sir John Leiaf, a priest, "
    "Guttun Owen and others to inquire into his descent, and from the Welsh chronicles they proved his line from Brutus; Owen Tudor was "
    "seventh in descent from Ednyfed Fychan, whose wife was Gwenllian, daughter of Rhys, prince of South Wales; Tudur ap Goronwy was "
    "knighted and was buried on 19 September 1367 at the friary at Bangor; in the farm-house remain the gateway door, the great "
    "chimney-piece of the hall, coats of arms, dates and the initials of the owners; the Tudors took the name of Owen; Richard, the last "
    "male, was sheriff in 1657; the heiress Margaret married Coningsby Williams of Glan-y-gors; it was later sold to Lord Bulkeley; the "
    "alabaster monument in the church was removed at the dissolution from the abbey of Llanfaes: a man in armour with a conic helm and "
    "mail, his lady in an angular hood, their feet on lions and their heads on angels; a mile on is Tre-garnedd, seat of Ednyfed Fychan.",
    "Saif Penmynydd tua dwy filltir i’r de o Blas Gwyn; yn gynnar yn ei deyrnasiad rhoddodd Harri VII gomisiwn i Syr John Leiaf, offeiriad, "
    "Guttun Owen ac eraill i holi ei dras, ac o’r croniclau Cymraeg profasant ei linach o Frutus; roedd Owain Tudur yn seithfed o ran "
    "disgyniad o Ednyfed Fychan, a’i wraig oedd Gwenllian ferch Rhys, tywysog y Deheubarth; urddwyd Tudur ap Goronwy’n farchog a’i gladdu "
    "ar 19 Medi 1367 yn y brodordy ym Mangor; yn y ffermdy erys drws y porth, simnai fawr y neuadd, arfbeisiau, dyddiadau a llythrennau "
    "blaen y perchnogion; cymerodd y Tuduriaid yr enw Owen; Richard, y gwryw olaf, oedd siryf yn 1657; priododd yr aeres Margaret â "
    "Coningsby Williams o Lan-y-gors; gwerthwyd y lle wedyn i’r Arglwydd Bulkeley; symudwyd y gofeb alabastr yn yr eglwys adeg y diddymu o "
    "abaty Llan-faes: gŵr mewn arfwisg â helm gonig a llurig, ei wraig mewn cwfl onglog, eu traed ar lewod a’u pennau ar angylion; filltir "
    "ymhellach mae Tre-garnedd, cartref Ednyfed Fychan."),
   "https://archive.org/details/toursinwales03penn")

_c("f30c-evans-dragon", _EV, "Wales and the Wars of the Roses, pp. 7–8 and 222–223: the red dragon", _EV_BY,
   ("In an ode to Owen Tudor after Mortimer’s Cross, Robin Ddu, the Anglesey poet, prophesies ‘the victory of the red dragon over the "
    "dishonoured white’: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’; Henry knew that his descent from Cadwaladr and the "
    "kings of old would win him support, and that the display of a fiery red dragon would fire enthusiasm; this standard was offered at "
    "St Paul’s after the victory; he used the poets to prepare the people, among them Robin Ddu: ‘Y mae hiraeth am Harri, / Y mae gobaith "
    "i’n hiaith ni’; see also the poems of Bedo Brwynllys.",
    "Mewn awdl i Owain Tudur wedi Mortimer’s Cross, proffwyda Robin Ddu, bardd o Fôn, fuddugoliaeth y ddraig goch ar y wen ddibarch: "
    "‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’; gwyddai Harri y byddai ei dras o Gadwaladr a’r hen frenhinoedd yn ennill "
    "cefnogaeth iddo, ac y byddai arddangos draig goch danllyd yn tanio brwdfrydedd; offrymwyd y faner hon yn Eglwys Sant Paul wedi’r "
    "fuddugoliaeth; defnyddiodd y beirdd i baratoi’r bobl, yn eu plith Robin Ddu: ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’; "
    "gweler hefyd gerddi Bedo Brwynllys."),
   _EV_U)
_c("f30c-pen1-dragon", _PEN, "Tours in Wales, vol. I, pp. 41–42: St Wenefrede’s Well", _PEN_BY,
   ("Over the lesser arches of the well are the dragon and the greyhound, supporters of the arms of England under Henry VII and part of "
    "Henry VIII’s reign; the dragon was borne by Henry VII as a badge of the house of Tudor, which derived itself from Cadwalader, who bore "
    "a red dragon on his ensign; at Bosworth Henry carried on his standard a red dragon painted on white and green silk, which afterwards "
    "gave rise to the office of Rouge Dragon among the heralds.",
    "Dros fwâu lleiaf y ffynnon mae’r ddraig a’r milgi, cynheiliaid arfau Lloegr dan Harri VII a rhan o deyrnasiad Harri VIII; dygai Harri "
    "VII y ddraig yn fathodyn tŷ’r Tuduriaid, a olrheiniai ei dras i Gadwaladr, a ddygai ddraig goch ar ei luman; ym Mosworth cariodd Harri "
    "ar ei faner ddraig goch wedi’i phaentio ar sidan gwyn a gwyrdd, a roes fod wedyn i swydd Rouge Dragon ymhlith yr herodron."),
   "https://archive.org/details/toursinwales01penn")
_c("f30c-evans-bosworth", _EV, "Wales and the Wars of the Roses, pp. 224–228: Henry Tudor at Bosworth", _EV_BY,
   ("Rhys ap Thomas was knighted on Bosworth field and made constable, steward and lieutenant of Brecknock, steward of Builth and "
    "chamberlain of Cardigan and Carmarthen; on 22 August the earl of Oxford was chief captain of Henry’s army, Gilbert Talbot led the "
    "right, Sir John Savage the left and Henry the centre, while Lord Stanley stood midway between the hosts; Richard made for Henry’s "
    "standard, but Henry and his men withstood him until William Stanley came to their aid; Henry was crowned on the battlefield; Jasper "
    "became duke of Bedford and lord of Glamorgan; among Welshmen favoured in the first year were John ap Thomas, steward of the Welsh "
    "courts of Carmarthenshire and Cardiganshire, Owen ap Griffith, steward and constable of Laugharne, William Lloyd, constable of "
    "Denbigh, David Lloyd, one of the keepers of the Tower of London, and David Owen, chief carver of the king; Lewis Glyn Cothi could "
    "say, ‘The boar is cold in his grave; the world is still, and envenomed feuds asleep’.",
    "Urddwyd Rhys ap Thomas yn farchog ar faes Bosworth a’i wneud yn gwnstabl, stiward a rhaglaw Brycheiniog, stiward Buellt a siambrlen "
    "Aberteifi a Chaerfyrddin; ar 22 Awst iarll Rhydychen oedd prif gapten byddin Harri, Gilbert Talbot yn arwain y dde, Syr John Savage y "
    "chwith a Harri’r canol, a’r Arglwydd Stanley’n sefyll hanner ffordd rhwng y ddwy fyddin; anelodd Richard am faner Harri, ond safodd "
    "Harri a’i wŷr yn ei erbyn nes i William Stanley ddod i’w cymorth; coronwyd Harri ar faes y gad; daeth Siasbar yn ddug Bedford ac yn "
    "arglwydd Morgannwg; ymhlith y Cymry a gafodd ffafr yn y flwyddyn gyntaf roedd John ap Thomas, stiward llysoedd Cymreig sir Gaerfyrddin "
    "a Cheredigion, Owain ap Gruffudd, stiward a chwnstabl Talacharn, William Lloyd, cwnstabl Dinbych, Dafydd Llwyd, un o geidwaid Tŵr "
    "Llundain, a Dafydd Owain, prif gerfiwr y brenin; gallai Lewys Glyn Cothi ddweud: ‘A’r baedd oer i’r bedd a aeth … A’r byd es enyd y "
    "sydd / A’i boll wenwyn yn llonydd’."),
   _EV_U)
_c("f30c-evans-gruffudd", _EV, "Wales and the Wars of the Roses, pp. 23 and 90–92: Griffith ap Nicholas", _EV_BY,
   ("Griffith ap Nicholas dominated West Wales in the middle of the fifteenth century; he was intensely national and in his generous "
    "patronage of the bards mirrors the Welsh nobility of his day; contemporary poems extol him as ruler of the west from Carmarthen to "
    "Anglesey (Lewis Glyn Cothi; Iorwerth Fynglwyd; Gwilym ab Ieuan Hen); his home was Newton, now Dynevor, near Llandeilo; the historic "
    "eisteddfod at Carmarthen, 1451, was held under his protection; in 1449 he was entrusted with the castle of Narberth, and in October "
    "1450 he was on a commission to array men in West Wales with Sir James Audley, Sir Henry Wogan, Sir John Skydmore and his son Thomas; "
    "he was at the zenith of his power when he presided over the famous eisteddfod of Carmarthen, which is said to have been held about "
    "1453, an important landmark in the history of Welsh literature; Edmund Tudor came to Pembroke early in 1456; after a quarrel that "
    "summer there were no dregs of bitterness, and in October Griffith and his sons Thomas and Owen received a full pardon; henceforth "
    "the family was loyal to the Tudors, and the bards he patronised travelled the country preaching nationality; Edmund died at Pembroke "
    "in November 1456, and there on 28 January 1457 Margaret Beaufort bore Henry Tudor.",
    "Gruffudd ap Nicolas oedd meistr Gorllewin Cymru yng nghanol y bymthegfed ganrif; roedd yn genedlaetholgar iawn, ac yn ei nawdd hael "
    "i’r beirdd adlewyrchai uchelwyr Cymru ei ddydd; mae cerddi’r cyfnod yn ei ganmol fel rheolwr y gorllewin o Gaerfyrddin hyd Fôn (Lewys "
    "Glyn Cothi; Iorwerth Fynglwyd; Gwilym ab Ieuan Hen); ei gartref oedd y Drenewydd, Dinefwr heddiw, ger Llandeilo; cynhaliwyd eisteddfod "
    "hanesyddol Caerfyrddin, 1451, dan ei nawdd; yn 1449 ymddiriedwyd iddo gastell Arberth, ac yn Hydref 1450 roedd ar gomisiwn i godi "
    "gwŷr yng Ngorllewin Cymru gyda Syr James Audley, Syr Henry Wogan, Syr John Skydmore a’i fab Thomas; roedd ar anterth ei rym pan "
    "lywyddodd eisteddfod enwog Caerfyrddin, y dywedir ei chynnal tua 1453, carreg filltir bwysig yn hanes llenyddiaeth Gymraeg; daeth "
    "Edmwnd Tudur i Benfro yn gynnar yn 1456; wedi ffrae yr haf hwnnw ni bu gwaddod o chwerwder, ac yn Hydref cafodd Gruffudd a’i feibion "
    "Thomas ac Owain bardwn llawn; o hynny ymlaen bu’r teulu’n deyrngar i’r Tuduriaid, ac aeth y beirdd a noddai ar hyd y wlad yn pregethu "
    "cenedlgarwch; bu Edmwnd farw ym Mhenfro yn Nhachwedd 1456, ac yno ar 28 Ionawr 1457 ganed Harri Tudur i Margaret Beaufort."),
   _EV_U)

# ---------------------------------------------------------------- pages
ADD["person:curig"] = dict(
    en=[
        "## The Welsh Life and the Hymn",
        "Wales kept its memory of Curig in writing as well as on the hillside. Buchedd Ciric, the Welsh Life of the saint, which carries the account of Maelgwn’s gift, is found in two manuscripts of the Llanstephan collection: number 34, written at the end of the sixteenth century, and number 104, of the early eighteenth.[[cite:f30c-lbs-curig]]",
        "The Hymn of Saint Curig is older still in its copies, for it survives in Llanstephan manuscripts 3, of the fifteenth century, and 117, of the sixteenth. It is made of a reading and five prayers in prose, and it praises a saint who ‘rejected a lordly life, from a pure heart and the wisdom of a perfect man’. The poets went on calling on him into the Tudor age. Rhisiart ap Rhys of Llanharan wrote a poem in which Curig and other saints of Wales are invoked, and Siôn Ceri, in the sixteenth century, sang of him as ‘a youth, gentle, eloquent and learned’.[[cite:f30c-lbs-curig]]",
        "## The Windows of Llangurig",
        "The same story was set in glass when Llangurig church was restored in 1878. In the head of the east window King Maelgwn Gwynedd hands to a holy woman a box holding the deeds of the land he gave to the church. In the centre stands Curig himself, robed as a bishop with his pastoral staff, and to the right are his landing at Aberystwyth and his building of the church.[[cite:f30c-lbs-curig]]",
        "In a side window stands Saint Elidan, holding a spear in one hand and the model of a church in the other. In another, King Maelgwn, moved by devotion, offers a deed of lands to an image of the child Curig, while his white horse runs off behind him. The church and its windows were described by Colonel Lloyd-Verney in 1892, and again by Archdeacon Thomas in Archaeologia Cambrensis in 1903.[[cite:f30c-lbs-curig]]",
        "## From the Wye to the Tamar",
        "The windows look back to the hill where it all began. Eisteddfa Gurig, the rock where Curig is said to have rested, lies on a hill 1,358 feet above the sea.[[cite:f30c-lbs-curig]] Beyond Llangurig, Capel Curig and Eglwys Fair a Churig, his name was kept at Porthceri in Glamorgan and in a chapel, now gone, under Langstone in Gwent. When his churches were given to the child martyr, Capel Curig came to be called Capel Curig a’i fam Iulitta, and Llanilid in Glamorgan, the church of the Welsh saint Ilid, was called Llanilid a Churig.[[cite:f30c-wcd-curig]]",
        "His road from Wales to Brittany may still be traced in the west country. Baring-Gould and Fisher thought it might be seen at Coryton, ‘Curig-town’, on the Lyd, which runs into the Tamar in Devon, and at Egloskerry on the Cornish side of the river, where he is patron, four and a half miles west-north-west of Launceston.[[cite:f30c-lbs-curig,f30c-wcd-curig]] So the saint who looked down on the upper Wye is remembered on both shores of the sea he crossed.",
    ],
    cy=[
        "## Y Fuchedd Gymraeg a’r Emyn",
        "Cadwodd Cymru’r cof am Gurig ar femrwn yn ogystal ag ar y llethr. Ceir Buchedd Ciric, buchedd Gymraeg y sant, sy’n cynnwys hanes rhodd Maelgwn, mewn dwy lawysgrif yng nghasgliad Llansteffan: rhif 34, a ysgrifennwyd ar ddiwedd yr unfed ganrif ar bymtheg, a rhif 104, o ddechrau’r ddeunawfed.[[cite:f30c-lbs-curig]]",
        "Mae copïau Emyn Curig Sant yn hŷn eto, oherwydd fe’i ceir yn llawysgrifau Llansteffan 3, o’r bymthegfed ganrif, a 117, o’r unfed ganrif ar bymtheg. Mae’n cynnwys darlleniad a phum gweddi mewn rhyddiaith, ac mae’n canmol sant a wrthododd fywyd arglwyddaidd o galon bur a doethineb gŵr perffaith. Daliodd y beirdd i alw arno hyd oes y Tuduriaid. Canodd Rhisiart ap Rhys o Lanharan gerdd sy’n galw ar Gurig a saint eraill Cymru, a chanodd Siôn Ceri, yn yr unfed ganrif ar bymtheg, amdano fel llanc tirion, huawdl a dysgedig.[[cite:f30c-lbs-curig]]",
        "## Ffenestri Llangurig",
        "Rhoddwyd yr un hanes mewn gwydr pan adferwyd eglwys Llangurig yn 1878. Ym mhen y ffenestr ddwyreiniol mae’r Brenin Maelgwn Gwynedd yn estyn i wraig sanctaidd flwch yn dal gweithredoedd y tir a roddodd i’r eglwys. Yn y canol saif Curig ei hun, yng ngwisg esgob â’i fagl, ac ar y dde mae ei lanio yn Aberystwyth a’i godi’r eglwys.[[cite:f30c-lbs-curig]]",
        "Mewn ffenestr ochr saif y santes Elidan, yn dal gwaywffon mewn un llaw a model o eglwys yn y llall. Mewn un arall mae’r Brenin Maelgwn, wedi’i gyffwrdd gan ddefosiwn, yn cynnig gweithred tir i ddelw o’r plentyn Curig, a’i geffyl gwyn yn rhedeg ymaith o’r tu ôl iddo. Disgrifiwyd yr eglwys a’i ffenestri gan y Cyrnol Lloyd-Verney yn 1892, ac eto gan yr Archddiacon Thomas yn Archaeologia Cambrensis yn 1903.[[cite:f30c-lbs-curig]]",
        "## O Wy hyd Tamar",
        "Edrych y ffenestri yn ôl at y bryn lle dechreuodd y cyfan. Saif Eisteddfa Gurig, y graig lle dywedir i Gurig orffwys, ar fryn 1,358 troedfedd uwch y môr.[[cite:f30c-lbs-curig]] Y tu hwnt i Langurig, Capel Curig ac Eglwys Fair a Churig, cadwyd ei enw ym Mhorthceri ym Morgannwg ac mewn capel, sydd wedi diflannu, dan Langstone yng Ngwent. Pan roddwyd ei eglwysi i’r merthyr bach, daeth Capel Curig i’w alw’n Gapel Curig a’i fam Iulitta, a galwyd Llanilid ym Morgannwg, eglwys y santes Gymreig Ilid, yn Llanilid a Churig.[[cite:f30c-wcd-curig]]",
        "Gellir olrhain ei ffordd o Gymru i Lydaw o hyd yng ngorllewin Lloegr. Credai Baring-Gould a Fisher y gellid ei gweld yn Coryton, ‘tref Curig’, ar afon Lyd, sy’n llifo i Tamar yn Nyfnaint, ac yn Egloskerry ar ochr Gernywaidd yr afon, lle mae’n nawddsant, bedair milltir a hanner i’r gorllewin-ogledd-orllewin o Launceston.[[cite:f30c-lbs-curig,f30c-wcd-curig]] Felly cofir y sant a edrychodd i lawr ar flaenau Gwy ar ddwy lan y môr a groesodd.",
    ],
)

ADD["event:Rome meets the Deceangli"] = dict(
    en=[
        "## The Name of the People",
        "The people whose lead went to Rome had a name that scholars have read in more than one way. Tacitus calls them the Decangi, dwelling not far from ‘the sea which looks towards Ireland’, and Sir John Rhŷs held that the true form was Deceangli, the name stamped on the lead itself.[[cite:f30c-ll1-tribes]]",
        "J. E. Lloyd counted them one of the peoples of the old Gwynedd. Ptolemy names a second when he calls the tip of Llŷn the Cape of the Gangani, and an old chronicler gives a third when he calls Degannwy ‘arx Decantorum’, the fortress of the Decanti.[[cite:f30c-ll1-tribes]]",
        "## Why Ostorius Struck Here",
        "Lloyd explains why the first blow fell on them. When Ostorius came, the east of Britain was held by Rome and the Brigantes of the north were its allies, but the peoples of what is now Wales, from the mouth of the Dee to that of the Wye, were at war with it and raided the lands it had newly won. The Deceangli had probably been among the chief raiders of the border.[[cite:f30c-ll1-ostorius]]",
        "Ostorius pushed almost to the shores of the Irish Sea, but the men of the hills, true to their ways, would not be drawn into open battle, and their strength was not broken. Then trouble among the Brigantes called him away, and he turned south against the Silures, who now had Caradog to lead them, a king who had thrown in his lot with the hill peoples of the west, ‘strangers to him in speech and in manners, but his comrades in love of liberty’.[[cite:f30c-ll1-ostorius]]",
        "## A Legion at the Door",
        "The north-east was not left alone for long. Under Suetonius Paulinus the Romans turned again to the north-west of their province, which lay open to the Ordovices, the Deceangli and the Brigantes. In those years, if not before, strong camps were raised at Lindum, Lincoln, at Deva, Chester, and at Viroconium, Wroxeter, the bases of the Ninth, the Twentieth and the Fourteenth Legions, and the great road later called Watling Street joined Deva and Viroconium to the coast of Kent.[[cite:f30c-ll1-mona]]",
        "So the Deceangli came to live at the door of a legion, and on the western side of the Dee estuary, so close to Deva, the Romans held their land in full. Even so, the road west to Canovium has never been traced. Since Camden, Bodfari has been taken for the Varae of the Roman road book, 32 miles from Deva and 18 from Canovium, but Lloyd found that the old forms of its name, such as Bottyfarru, point to Bod Tyfarru, the dwelling of a man called Tyfarru.[[cite:f30c-ll1-lead]] From the first march of Ostorius to the stamped lead of Chester, the Deceangli were the first people of Wales to learn what Rome would ask of them.",
    ],
    cy=[
        "## Enw’r Bobl",
        "Mae ysgolheigion wedi darllen enw’r bobl yr aeth eu plwm i Rufain mewn mwy nag un ffordd. Geilw Tacitus hwy’n Decangi, yn trigo heb fod ymhell o’r môr sy’n wynebu Iwerddon, a daliai Syr John Rhŷs mai Deceangli oedd y gwir ffurf, yr enw a stampiwyd ar y plwm ei hun.[[cite:f30c-ll1-tribes]]",
        "Cyfrifai J. E. Lloyd hwy’n un o bobloedd yr hen Wynedd. Enwa Ptolemi ail un pan eilw ben draw Llŷn yn Benrhyn y Gangani, a rhydd hen groniclydd drydedd pan eilw Ddegannwy’n ‘arx Decantorum’, caer y Decanti.[[cite:f30c-ll1-tribes]]",
        "## Pam y Trawodd Ostorius Yma",
        "Esbonia Lloyd pam y disgynnodd yr ergyd gyntaf arnynt hwy. Pan ddaeth Ostorius, roedd dwyrain Prydain yn nwylo Rhufain a Brigantes y gogledd yn gynghreiriaid iddi, ond roedd pobloedd yr hyn sydd heddiw’n Gymru, o aber Dyfrdwy hyd aber Gwy, yn rhyfela yn ei herbyn ac yn ymosod ar y tiroedd a enillasai o’r newydd. Bu’r Deceangli’n debyg ymhlith prif ymosodwyr y goror.[[cite:f30c-ll1-ostorius]]",
        "Gwthiodd Ostorius bron at lannau Môr Iwerddon, ond ni fynnai gwŷr y bryniau, yn ffyddlon i’w ffordd, eu tynnu i frwydr agored, ac ni thorrwyd eu nerth. Yna galwodd helynt ymhlith y Brigantes ef ymaith, a throdd tua’r de yn erbyn y Silwriaid, a oedd bellach â Charadog yn eu harwain, brenin a fwriodd ei goelbren gyda phobloedd bryniog y gorllewin, dieithriaid iddo o ran iaith ac arfer ond ei gymrodyr yng nghariad rhyddid.[[cite:f30c-ll1-ostorius]]",
        "## Lleng wrth y Drws",
        "Ni adawyd y gogledd-ddwyrain yn llonydd yn hir. Dan Suetonius Paulinus trodd y Rhufeiniaid eto at ogledd-orllewin eu talaith, a oedd yn agored i’r Ordofigiaid, y Deceangli a’r Brigantes. Yn y blynyddoedd hynny, os nad cynt, codwyd gwersylloedd cryf yn Lindum, Lincoln, yn Deva, Caer, ac yn Viroconium, Wroxeter, canolfannau’r Nawfed, yr Ugeinfed a’r Bedwaredd Leng ar Ddeg, a chysylltai’r ffordd fawr a elwid wedyn yn Watling Street Deva a Viroconium ag arfordir Caint.[[cite:f30c-ll1-mona]]",
        "Felly daeth y Deceangli i fyw wrth ddrws lleng, ac ar ochr orllewinol aber Dyfrdwy, mor agos at Deva, daliai’r Rhufeiniaid eu tir yn llwyr. Er hynny, ni olrheiniwyd erioed y ffordd tua’r gorllewin i Canovium. Er dyddiau Camden cymerwyd Bodfari am Varae llyfr ffyrdd y Rhufeiniaid, 32 milltir o Deva a 18 o Canovium, ond gwelodd Lloyd fod hen ffurfiau’r enw, fel Bottyfarru, yn pwyntio at Bod Tyfarru, cartref gŵr o’r enw Tyfarru.[[cite:f30c-ll1-lead]] O ymdaith gyntaf Ostorius hyd blwm stampiedig Caer, y Deceangli oedd pobl gyntaf Cymru i ddysgu beth a ofynnai Rhufain ganddynt.",
    ],
)

ADD["person:pryderi"] = dict(
    en=[
        "## The Swineherd of Glyn Cuch",
        "The swine that drew Pryderi north to his death had been with him since his youth. A triad remembers that he kept the swine of Pendaran Dyfed, his foster father, in Glyn Cuch in Emlyn, and kept them so well that he was named one of the Three Powerful Swineherds of the Island of Britain.[[cite:f30c-wcd-pryderi]]",
        "They were the seven animals that Pwyll had brought from Annwn and given to Pendaran Dyfed, though the Fourth Branch says they were sent to Pryderi by Arawn himself.[[cite:f30c-wcd-pryderi]] So the gift of the lord of Annwn runs like a thread from the friendship of Pwyll in the First Branch to the fighting in Gwynedd in the Fourth.",
        "## His Grave in Ardudwy",
        "The Fourth Branch says he was buried at Maen Tyfiawg above Y Felenrhyd. Lady Charlotte Guest read the name as Maen Tyriawg, which is Maentwrog in Ardudwy, and John Rhŷs and the great edition of the Four Branches by Ifor Williams agreed with her.[[cite:f30c-wcd-pryderi]]",
        "The Stanzas of the Graves in the Black Book of Carmarthen place his grave in the same country, in other words: ‘At Aber Gwenoli is the grave of Pryderi.’ Aber Gwenoli is the spot where the little stream Gwenoli, which rises near Llyn Tecwyn, flows into the river of the Felenrhyd, near Ivy Bridge, about a mile south-west of Maentwrog.[[cite:f30c-wcd-pryderi]] The prose and the verse, written down far apart, point to the same quiet valley.",
        "## The Land of Pryderi",
        "The poets never let him go. Dafydd ap Gwilym calls Dyfed ‘Pryderi dir’, the land of Pryderi, as though the whole country of the south-west still belonged to him.[[cite:f30c-wcd-pryderi]]",
        "In the Book of Taliesin his name is joined with Caer Siddi, the fortress of the Otherworld. One poem says, ‘Perfect was the prison of Gwair in Caer Siddi, according to the story of Pwyll and Pryderi’, and in another Taliesin says, ‘Perfect is my seat in Caer Siddi, neither plague nor age strikes him who is therein: Manawyd and Pryderi know.’[[cite:f30c-wcd-pryderi]]",
        "The first name he was given lived on too. In Culhwch and Olwen, among the men of Arthur’s court, stand Gware Gwallt Euryn and Gwrfan Wallt Afwyn, names that grow from Gwri Wallt Euryn, the golden-haired boy found at Teyrnon’s door.[[cite:f30c-wcd-pryderi]] From the swine of Glyn Cuch to the court of Arthur, the one hero of all four Branches stayed alive in the memory of Wales.",
    ],
    cy=[
        "## Meichiad Glyn Cuch",
        "Bu’r moch a dynnodd Bryderi tua’r gogledd i’w farwolaeth gydag ef er yn ifanc. Cofia triawd iddo gadw moch Pendaran Dyfed, ei dad maeth, yng Nglyn Cuch yn Emlyn, a’u cadw mor dda nes ei alw’n un o Dri Meichiad Grymus Ynys Prydain.[[cite:f30c-wcd-pryderi]]",
        "Y saith anifail a ddaeth Pwyll o Annwn a’u rhoi i Bendaran Dyfed oeddent, er bod y Bedwaredd Gainc yn dweud mai Arawn ei hun a’u hanfonodd at Bryderi.[[cite:f30c-wcd-pryderi]] Felly rhed rhodd arglwydd Annwn fel edau o gyfeillgarwch Pwyll yn y Gainc Gyntaf hyd yr ymladd yng Ngwynedd yn y Bedwaredd.",
        "## Ei Fedd yn Ardudwy",
        "Dywed y Bedwaredd Gainc iddo’i gladdu ym Maen Tyfiawg uwchben y Felenrhyd. Darllenodd Arglwyddes Charlotte Guest yr enw fel Maen Tyriawg, sef Maentwrog yn Ardudwy, a chytunodd John Rhŷs a golygiad mawr Ifor Williams o’r Pedair Cainc â hi.[[cite:f30c-wcd-pryderi]]",
        "Gesyd Englynion y Beddau yn Llyfr Du Caerfyrddin ei fedd yn yr un fro, mewn geiriau eraill: yn Aber Gwenoli y mae bedd Pryderi. Aber Gwenoli yw’r fan lle mae nant fach Gwenoli, sy’n codi ger Llyn Tecwyn, yn llifo i afon y Felenrhyd, ger Pont Ivy, tua milltir i’r de-orllewin o Faentwrog.[[cite:f30c-wcd-pryderi]] Mae’r rhyddiaith a’r farddoniaeth, a ysgrifennwyd ymhell oddi wrth ei gilydd, yn pwyntio at yr un cwm tawel.",
        "## Pryderi Dir",
        "Ni ollyngodd y beirdd ef byth. Geilw Dafydd ap Gwilym Ddyfed yn ‘Pryderi dir’, gwlad Pryderi, fel petai holl wlad y de-orllewin yn eiddo iddo o hyd.[[cite:f30c-wcd-pryderi]]",
        "Yn Llyfr Taliesin cysylltir ei enw â Chaer Siddi, caer yr Arallfyd. Sonia un gerdd am garchar perffaith Gwair yng Nghaer Siddi, yn ôl ystori Pwyll a Phryderi, ac mewn cerdd arall dywed Taliesin fod ei sedd yng Nghaer Siddi yn berffaith, lle na ddaw na haint na henaint at y sawl sydd ynddi, fel y gŵyr Manawyd a Phryderi.[[cite:f30c-wcd-pryderi]]",
        "Bu fyw ei enw cyntaf hefyd. Yn Culhwch ac Olwen, ymhlith gwŷr llys Arthur, saif Gware Gwallt Euryn a Gwrfan Wallt Afwyn, enwau sy’n tyfu o Gwri Wallt Euryn, y bachgen penfelyn a gafwyd wrth ddrws Teyrnon.[[cite:f30c-wcd-pryderi]] O foch Glyn Cuch hyd lys Arthur, arhosodd unig arwr y pedair Cainc yn fyw yng nghof Cymru.",
    ],
)

ADD["person:branwen"] = dict(
    en=[
        "## The Road from Aber Alaw",
        "Branwen’s grave by the Alaw was the end of her journey, but not of the journey of the seven who had brought her home. Before he died, Bendigeidfran had told them to cut off his head and carry it to the White Mount in London, and bury it there with its face towards France. They would feast for seven years in Harlech, with the birds of Rhiannon singing to them, and then stay at Gwales in Penfro for fourscore years, until they opened the door that looks towards Aber Henfelen and Cornwall.[[cite:f30c-guest-branwen]]",
        "On the road from Aber Alaw they met a great crowd of men and women who told them that Caswallon son of Beli had conquered the Island of the Mighty and was crowned king in London, and that Caradog son of Brân had died of grief; only the young page Pendaran Dyfed had escaped into the wood. So the seven went on to Harlech, and the Branch ends with the feast of seven years, the singing of the birds of Rhiannon and the long stay of the head.[[cite:f30c-guest-branwen]]",
        "## Bronwen, White Breast",
        "The poets of Wales nearly always called her Bronwen, and Dafydd ap Gwilym was one of them; the White Book of Rhydderch itself spells her name that way once. Peter Bartrum explains Branwen as an adaptation of Bronwen, ‘white breast’, its vowel drawn by the name of her brother Brân.[[cite:f30c-wcd-branwen]]",
        "The older form is kept in the land. Her grave by the Alaw stands in Ynys Bronwen, the place long known as Bedd Bronwen, and at Harlech, where her story began, there is a Tŵr Bronwen. Her name seems even to have travelled into the romances of Tristan, as Brangien, the maid who went with Iseult from Ireland to Cornwall.[[cite:f30c-wcd-branwen]]",
        "## From Two Books to the World",
        "Her story has come down in two great books of medieval Wales, the White Book of Rhydderch and the Red Book of Hergest, and scholars still read the two side by side.[[cite:f30c-wcd-branwen]] It was from the Red Book that Lady Charlotte Guest made her English Mabinogion, and through her pages the starling, the letter and the broken heart at Aber Alaw reached readers far beyond Wales.[[cite:f30c-guest-branwen]] The queen who would not give up in Ireland is now known wherever the Four Branches are read.",
    ],
    cy=[
        "## Y Ffordd o Aber Alaw",
        "Bedd Branwen ar lan Alaw oedd diwedd ei thaith hi, ond nid diwedd taith y saith a ddaethai â hi adref. Cyn marw, dywedasai Bendigeidfran wrthynt am dorri ei ben a’i gario i’r Gwynfryn yn Llundain, a’i gladdu yno â’i wyneb tua Ffrainc. Byddent yn gwledda saith mlynedd yn Harlech, ac adar Rhiannon yn canu iddynt, ac yna’n aros yng Ngwales ym Mhenfro bedwar ugain mlynedd, nes agor y drws sy’n edrych tuag at Aber Henfelen a Chernyw.[[cite:f30c-guest-branwen]]",
        "Ar y ffordd o Aber Alaw cyfarfuont â thyrfa fawr o wŷr a gwragedd a ddywedodd fod Caswallon fab Beli wedi goresgyn Ynys y Cedyrn a’i goroni’n frenin yn Llundain, a bod Caradog fab Brân wedi marw o hiraeth; dim ond y llanc Pendaran Dyfed a ddihangodd i’r coed. Felly aeth y saith ymlaen i Harlech, a therfyna’r Gainc â gwledd y saith mlynedd, canu adar Rhiannon ac arhosiad hir y pen.[[cite:f30c-guest-branwen]]",
        "## Bronwen, Bron Wen",
        "Bron bob amser galwai beirdd Cymru hi’n Bronwen, a Dafydd ap Gwilym yn un ohonynt; mae Llyfr Gwyn Rhydderch ei hun yn sillafu ei henw felly unwaith. Esbonia Peter Bartrum Branwen fel addasiad o Bronwen, ‘bron wen’, a’i llafariad wedi’i thynnu gan enw ei brawd Brân.[[cite:f30c-wcd-branwen]]",
        "Cedwir y ffurf hŷn yn y tir. Saif ei bedd ar lan Alaw yn Ynys Bronwen, y fan a adwaenid ers tro yn Fedd Bronwen, ac yn Harlech, lle dechreuodd ei hanes, mae Tŵr Bronwen. Ymddengys i’w henw deithio hyd yn oed i ramantau Trystan, fel Brangien, y forwyn a aeth gydag Esyllt o Iwerddon i Gernyw.[[cite:f30c-wcd-branwen]]",
        "## O Ddau Lyfr i’r Byd",
        "Daeth ei hanes i lawr mewn dau o lyfrau mawr Cymru’r Oesoedd Canol, Llyfr Gwyn Rhydderch a Llyfr Coch Hergest, ac mae ysgolheigion yn dal i ddarllen y ddau ochr yn ochr.[[cite:f30c-wcd-branwen]] O’r Llyfr Coch y lluniodd Arglwyddes Charlotte Guest ei Mabinogion Saesneg, a thrwy ei thudalennau hi cyrhaeddodd y drudwy, y llythyr a’r galon doredig yn Aber Alaw ddarllenwyr ymhell y tu hwnt i Gymru.[[cite:f30c-guest-branwen]] Mae’r frenhines na roddai’r gorau iddi yn Iwerddon yn adnabyddus bellach lle bynnag y darllenir y Pedair Cainc.",
    ],
)

ADD["person:tangwn"] = dict(
    en=[
        "## The Greatest Seer",
        "The father whose three words saved Tangwn was remembered as more than a bard. Taliesin is made to say that ‘Talhaiarn was the greatest sywedydd’, the greatest seer and reader of the stars.[[cite:f30c-lbs-tangwn]]",
        "His church in Rhufoniog keeps his name to this day. In a list of the parishes of Wales in Peniarth manuscript 147, written about 1566, it appears as ‘Llanfair ddol hayarn’, and Dolhaearn or Talhaearn is still the name of one of the townships of the parish. The name was known in Brittany too, where it takes the form Talouarn.[[cite:f30c-lbs-tangwn]]",
        "## The School of Tathan",
        "The house that Tangwn led as abbot had a famous beginning. Its founder, Saint Tathan, crossed the sea with his disciples and came ashore on the coast of Gwent, probably at Portskewett, not far from the old Roman town of Caerwent. Caradog, king of the two Gwents, rode out to him with his twenty-four knights and asked him to found a monastic school at Caerwent.[[cite:f30c-lbs-tathan]]",
        "The king gave him land near the city, running from the high road to the river, and there Tathan built a church in honour of the Holy Trinity and set twelve canons in it. Later Caradog built himself a court by the Severn and gave the city of Caerwent and its land to Tathan ‘for a perpetual inheritance’.[[cite:f30c-lbs-tathan]]",
        "Tathan’s college became a famous clas, and it lasted for centuries. Five priests of Tathan witnessed a grant of King Gruffudd in the time of Bishop Herwald, who was consecrated in 1056, and the Book of Llandaf names the abbot and the reader of the city of Gwent.[[cite:f30c-lbs-tathan]] This was the school where Tangwn followed his master and taught the young Beuno.",
        "## Tangwn of Llangoed",
        "Far to the north, on Ynys Môn, Wales honoured another saint of the same name. The older pedigrees make Tangwn, son of Caradog Freichfras and the beautiful Tegau Eurfron, the patron of the little church of Llangoed, and his brothers were the saints Cadfarch, Cawrdaf and Maethlu. Llangoed is sometimes given to Tangwn and Cawrdaf together, and its festival was kept on 15 December.[[cite:f30c-lbs-tangwn]]",
        "A. W. Wade-Evans thought this Tangwn might be Cawrdaf under another name, and Peter Bartrum wondered whether the feast of 15 December was a slip for 5 December, the day of Cawrdaf.[[cite:f30c-wcd-tangwn]] Whatever the answer, the name of Tangwn is kept with honour from Caerwent in the south to Llangoed in the north, a teacher of saints remembered across the whole of Wales.",
    ],
    cy=[
        "## Y Sywedydd Mwyaf",
        "Cofid y tad yr achubodd ei dri gair Dangwn yn fwy na bardd. Gwneir i Daliesin ddweud mai Talhaearn oedd y sywedydd mwyaf, y mwyaf o’r gweledyddion a darllenwyr y sêr.[[cite:f30c-lbs-tangwn]]",
        "Ceidw ei eglwys yn Rhufoniog ei enw hyd heddiw. Mewn rhestr o blwyfi Cymru yn llawysgrif Peniarth 147, a ysgrifennwyd tua 1566, ymddengys fel ‘Llanfair ddol hayarn’, a Dolhaearn neu Dalhaearn yw enw un o drefgorddau’r plwyf o hyd. Roedd yr enw’n hysbys yn Llydaw hefyd, lle mae ar ffurf Talouarn.[[cite:f30c-lbs-tangwn]]",
        "## Ysgol Tathan",
        "Cafodd y tŷ a arweiniodd Tangwn yn abad ddechrau enwog. Croesodd ei sylfaenydd, Sant Tathan, y môr gyda’i ddisgyblion a glanio ar arfordir Gwent, ym Mhorth Sgiwed yn ôl pob tebyg, heb fod ymhell o hen dref Rufeinig Caer-went. Marchogodd Caradog, brenin y ddau Went, allan ato gyda’i bedwar marchog ar hugain a gofyn iddo sefydlu ysgol fynachaidd yng Nghaer-went.[[cite:f30c-lbs-tathan]]",
        "Rhoddodd y brenin iddo dir ger y ddinas, yn ymestyn o’r briffordd hyd yr afon, ac yno cododd Tathan eglwys er anrhydedd i’r Drindod Sanctaidd a gosod deuddeg canon ynddi. Yn ddiweddarach cododd Caradog lys iddo’i hun ar lan Hafren a rhoi dinas Caer-went a’i thir i Dathan yn etifeddiaeth dragwyddol.[[cite:f30c-lbs-tathan]]",
        "Daeth coleg Tathan yn glas enwog, a pharhaodd am ganrifoedd. Tystiodd pump o offeiriaid Tathan i rodd gan y Brenin Gruffudd yn nyddiau’r Esgob Herwald, a gysegrwyd yn 1056, ac enwa Llyfr Llandaf abad a darllenydd dinas Gwent.[[cite:f30c-lbs-tathan]] Dyma’r ysgol lle dilynodd Tangwn ei athro a dysgu’r Beuno ifanc.",
        "## Tangwn Llangoed",
        "Ymhell i’r gogledd, ar Ynys Môn, anrhydeddai Cymru sant arall o’r un enw. Gwna’r achau hŷn Dangwn, mab Caradog Freichfras a’r hardd Degau Eurfron, yn nawddsant eglwys fach Llangoed, a’i frodyr oedd y saint Cadfarch, Cawrdaf a Maethlu. Rhoddir Llangoed weithiau i Dangwn a Chawrdaf ynghyd, a chedwid ei gŵyl ar 15 Rhagfyr.[[cite:f30c-lbs-tangwn]]",
        "Credai A. W. Wade-Evans y gallai’r Tangwn hwn fod yn Gawrdaf dan enw arall, a phetrusai Peter Bartrum ai llithriad am 5 Rhagfyr, dydd Cawrdaf, oedd gŵyl 15 Rhagfyr.[[cite:f30c-wcd-tangwn]] Beth bynnag yr ateb, cedwir enw Tangwn mewn parch o Gaer-went yn y de hyd Langoed yn y gogledd, athro saint a gofir ar draws Cymru gyfan.",
    ],
)

ADD["event:The elegy for Llywelyn"] = dict(
    en=[
        "## The Fall at the Irfon",
        "The grief of the poem was born of one day by a river in Buellt. In November 1282 Llywelyn came south into the hills of Builth, to stir the south and draw the English away from Gwynedd, which they were closing in on from every side. The castle of Builth stood on the south bank of the Irfon where it falls into the Wye, lately rebuilt at great cost and held by John Giffard.[[cite:f30c-ll2-1282]]",
        "J. E. Lloyd tells how the prince died, not at the head of his army in a hard-fought battle, but almost alone, in a quiet corner of the field, as he hurried back to the men who were holding the north bank of the Irfon. The man who struck him down with his lance, Stephen Frankton, did not know what he had done, and only later was the body recognised. ‘It is probable,’ Lloyd wrote, ‘that the true story of that fateful 11th of December will never be rightly known.’[[cite:f30c-ll2-1282]]",
        "## Cwm Hir",
        "His head was cut off and sent to Edward, and from him to London. His body was laid to rest in the Cistercian abbey of Cwm Hir, among the hills of Maelienydd, where nothing now marks the grave.[[cite:f30c-ll2-1282]] Lloyd records that the body was buried only ‘when some ecclesiastical scruples had been satisfied’.",
        "## No Heir to Follow",
        "The poet’s darkness had a cause beyond the death of one man. Llywelyn’s wife Eleanor had died in childbirth that June, in the middle of the war, and had been buried in the friary at Llanfaes. Their only child, little Gwenllian, soon fell into the king’s hands and spent her days as a nun at Sempringham. No heir was left to carry on the cause, and Lloyd says that his followers felt there was nothing more to live for.[[cite:f30c-ll2-1282]]",
        "That is the cry Lloyd heard in the poem, and he put it into English: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’ To him Gruffudd was the poet who read the tragedy of the hour in the wind and the rain, the waves on the grey shore and the roar of the oaks in that ‘miserable and more than wintry December’.[[cite:f30c-ll2-1282]] The elegy keeps that December alive, seven hundred years after the field at the Irfon.",
    ],
    cy=[
        "## Y Cwymp ger Irfon",
        "Ganed galar y gerdd o un diwrnod wrth afon ym Muellt. Yn Nhachwedd 1282 daeth Llywelyn tua’r de i fryniau Buellt, i gyffroi’r de a thynnu’r Saeson oddi wrth Wynedd, a oedd yn cau amdani o bob tu. Safai castell Buellt ar lan ddeheuol Irfon lle mae’n llifo i Wy, newydd ei ailadeiladu ar gost fawr a’i ddal gan John Giffard.[[cite:f30c-ll2-1282]]",
        "Adrodda J. E. Lloyd sut y bu farw’r tywysog, nid ar ben ei fyddin mewn brwydr galed, ond bron ar ei ben ei hun, mewn cornel dawel o’r maes, wrth frysio’n ôl at y gwŷr a ddaliai lan ogleddol Irfon. Ni wyddai’r gŵr a’i trawodd i lawr â’i waywffon, Stephen Frankton, beth a wnaethai, a dim ond wedyn yr adnabuwyd y corff. Tebyg, ysgrifennodd Lloyd, na wyddys byth yn iawn wir hanes yr 11 Rhagfyr tyngedfennol hwnnw.[[cite:f30c-ll2-1282]]",
        "## Cwm Hir",
        "Torrwyd ei ben a’i anfon at Edward, ac oddi wrtho ef i Lundain. Rhoddwyd ei gorff i orffwys yn abaty Sistersaidd Cwm Hir, ymhlith bryniau Maelienydd, lle nad oes dim bellach yn nodi’r bedd.[[cite:f30c-ll2-1282]] Noda Lloyd mai dim ond wedi bodloni rhai amheuon eglwysig y claddwyd y corff.",
        "## Neb i’w Ddilyn",
        "Roedd achos i dywyllwch y bardd y tu hwnt i farw un gŵr. Buasai Eleanor, gwraig Llywelyn, farw wrth eni plentyn y Mehefin hwnnw, yng nghanol y rhyfel, a’i chladdu ym mrodordy Llan-faes. Syrthiodd eu hunig blentyn, Gwenllian fach, yn fuan i ddwylo’r brenin a threuliodd ei hoes yn lleian yn Sempringham. Nid oedd etifedd ar ôl i ddwyn yr achos ymlaen, a dywed Lloyd fod ei ddilynwyr yn teimlo nad oedd dim mwy i fyw er ei fwyn.[[cite:f30c-ll2-1282]]",
        "Dyna’r gri a glywodd Lloyd yn y gerdd, a rhoes hi yn Saesneg: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’ Iddo ef Gruffudd oedd y bardd a ddarllenodd drasiedi’r awr yn y gwynt a’r glaw, y tonnau ar y traeth llwyd a rhu’r derw yn y Rhagfyr truenus a mwy na gaeafol hwnnw.[[cite:f30c-ll2-1282]] Ceidw’r farwnad y Rhagfyr hwnnw’n fyw, saith can mlynedd wedi’r maes ger Irfon.",
    ],
)

ADD["event:Môn is saved by Boudica"] = dict(
    en=[
        "## Why Rome Wanted Môn",
        "To see what Buddug’s rising saved, it helps to see why Rome had come to the Menai at all. J. E. Lloyd explains that the fertile soil of Môn, and the shelter of the great mountain wall of Eryri, let a large people live there in defiance of Rome, and that the rites of the druids were still kept there undisturbed. Suetonius Paulinus judged that a blow struck here would weigh on the spirit of the Britons far beyond the harm it did.[[cite:f30c-ll1-mona]]",
        "In AD 60 or 61 he struck. Flat-bottomed boats were built to carry the legionaries over the shallows of the Menai, while the auxiliary horsemen, used to tidal waters in their own lands, crossed on the backs of their horses. The druids and the host with them were overwhelmed, the sacred groves were cut down, and a camp and a garrison were set to hold the island.[[cite:f30c-ll1-mona]]",
        "## Where Did They Cross?",
        "Tacitus, as is his way, gives hardly a clue to the place. Lloyd thought the sands between Aber and Beaumaris, where much of the old traffic for Ireland came into Môn, as likely as the narrower water near Y Felinheli that many antiquaries favoured.[[cite:f30c-ll1-mona]]",
        "The question is an old one in Môn itself. John Davies, rector of Newborough, who died in 1695, was the first to suggest the shore near Llanidan, and Henry Rowlands followed him in Mona Antiqua Restaurata, pointing to a place on the island called Pant yr Yscraphie.[[cite:f30c-ll1-mona]]",
        "## The Years of Quiet",
        "When Paulinus marched east, Môn gained far more than a few months. Lloyd shows that he fought Buddug with the Fourteenth Legion, part of the Twentieth and some auxiliaries, while the main body of the Twentieth was left to hold Deva. The borders of the west were held, but there could now be no new attack on the peoples of Wales, for the whole province needed careful handling.[[cite:f30c-ll1-after]]",
        "Paulinus was recalled. Petronius Turpilianus was sent in his place with orders to show mercy to the subject peoples and begin no new war, and under him and the governors who followed, Trebellius Maximus and Vettius Bolanus, the legions of Britain were idle.[[cite:f30c-ll1-after]] Among the young officers who had lived through the great rising was Agricola, then a tribune with Paulinus, and Lloyd thought the moderation of his later rule owed much to what he saw that year.[[cite:f30c-ll1-after]] It was that same Agricola who came back to the Menai in AD 77, and until then Môn was left in peace because a queen in the east had risen.",
    ],
    cy=[
        "## Pam y Chwenychai Rhufain Fôn",
        "I weld beth a achubodd gwrthryfel Buddug, mae’n werth gweld pam y daethai Rhufain i’r Fenai o gwbl. Esbonia J. E. Lloyd fod pridd ffrwythlon Môn, a chysgod mur mawr mynyddoedd Eryri, yn gadael i bobl niferus fyw yno’n herio Rhufain, a bod defodau’r derwyddon yn dal i’w cadw yno heb eu tarfu. Barnodd Suetonius Paulinus y byddai ergyd yma’n pwyso ar ysbryd y Brythoniaid ymhell y tu hwnt i’r niwed a wnâi.[[cite:f30c-ll1-mona]]",
        "Yn 60 neu 61 OC fe drawodd. Adeiladwyd cychod gwaelod-gwastad i gludo’r llengfilwyr dros fasau’r Fenai, a chroesodd y marchogion cynorthwyol, a oedd yn gyfarwydd â dyfroedd llanw yn eu gwledydd eu hunain, ar gefn eu meirch. Gorchfygwyd y derwyddon a’r llu gyda hwy, torrwyd y llwyni cysegredig, a gosodwyd gwersyll a gwarchodlu i ddal yr ynys.[[cite:f30c-ll1-mona]]",
        "## Ble y Croesasant?",
        "Prin, yn ôl ei arfer, y rhydd Tacitus unrhyw awgrym o’r fan. Credai Lloyd fod y tywod rhwng Aber a Biwmares, lle deuai llawer o’r hen fasnach i Iwerddon i Fôn, yr un mor debygol â’r dŵr culach ger y Felinheli a ffafriai llawer o hynafiaethwyr.[[cite:f30c-ll1-mona]]",
        "Mae’r cwestiwn yn hen ym Môn ei hun. John Davies, rheithor Niwbwrch, a fu farw yn 1695, oedd y cyntaf i awgrymu’r lan ger Llanidan, a’i ddilynodd Henry Rowlands yn Mona Antiqua Restaurata, gan bwyntio at fan ar yr ynys o’r enw Pant yr Yscraphie.[[cite:f30c-ll1-mona]]",
        "## Y Blynyddoedd Tawel",
        "Pan ymdeithiodd Paulinus tua’r dwyrain, enillodd Môn lawer mwy nag ychydig fisoedd. Dengys Lloyd iddo ymladd yn erbyn Buddug gyda’r Bedwaredd Leng ar Ddeg, rhan o’r Ugeinfed a rhai milwyr cynorthwyol, a gadawyd prif gorff yr Ugeinfed i ddal Deva. Daliwyd gororau’r gorllewin, ond ni allai fod ymosod newydd bellach ar bobloedd Cymru, gan fod angen trin y dalaith gyfan yn ofalus.[[cite:f30c-ll1-after]]",
        "Galwyd Paulinus yn ôl. Anfonwyd Petronius Turpilianus yn ei le â gorchymyn i ddangos trugaredd i’r bobloedd ddarostyngedig a dechrau dim rhyfel newydd, a than ef a’r llywodraethwyr a’i dilynodd, Trebellius Maximus a Vettius Bolanus, bu llengoedd Prydain yn segur.[[cite:f30c-ll1-after]] Ymhlith y swyddogion ifanc a fu byw drwy’r gwrthryfel mawr roedd Agricola, yn dribiwn gyda Paulinus ar y pryd, a chredai Lloyd fod cymedroldeb ei reolaeth ddiweddarach yn ddyledus iawn i’r hyn a welodd y flwyddyn honno.[[cite:f30c-ll1-after]] Yr un Agricola a ddaeth yn ôl i’r Fenai yn 77 OC, a hyd hynny gadawyd Môn mewn heddwch am i frenhines yn y dwyrain godi.",
    ],
)

ADD["place:penmynydd"] = dict(
    en=[
        "## Pennant at Penmynydd",
        "Long after Owain Tudur had left Môn, travellers still came to see the house his family had come from. Thomas Pennant rode out to Penmynydd, about two miles south of Plas Gwyn, to see ‘the residence of the ancestors of Owen Tudor’. In the farmhouse he found the door of the old gateway and the great chimney-piece of the hall still standing, with coats of arms, the dates of building or repair, and the initials of the owners.[[cite:f30c-pen3-penmynydd]]",
        "He also traced the family that had stayed at home. In time the Tudors of Penmynydd took the name of Owen. Richard, the last man of the line, was sheriff of the county in 1657. His heiress Margaret married Coningsby Williams of Glan-y-gors, who held the house in his lifetime, and it was later sold to Lord Bulkeley.[[cite:f30c-pen3-penmynydd]]",
        "## The Tomb from Llanfaes",
        "In the church Pennant admired ‘a most magnificent monument of white alabaster’. It had not always stood there. At the dissolution of the monasteries it was carried from the friary of Llanfaes to Penmynydd, probably because a member of the house of Tudor lay beneath it.[[cite:f30c-pen3-penmynydd]]",
        "On it lies a man in full armour, with a pointed helm and mail down to his breast, and his lady in a thick angled hood. Their feet rest on lions and their heads on angels. About a mile further on Pennant visited Tre-garnedd, in the parish of Llangefni, once the home of the great Ednyfed Fychan, from whom the whole family sprang.[[cite:f30c-pen3-penmynydd]]",
        "## A Descent Proved",
        "Owain Tudur was the seventh in descent from Ednyfed Fychan, counsellor and leader of the armies of Llywelyn Fawr, and Ednyfed’s wife was Gwenllian, daughter of the Lord Rhys of Deheubarth, so the family could claim two royal lines. Tudur ap Goronwy, Owain’s grandfather, was knighted, and was buried in the friary at Bangor on 19 September 1367.[[cite:f30c-pen3-penmynydd]]",
        "Early in his reign Harri Tudur, now King Henry VII, set up a commission of Welsh learned men, among them Sir John Leiaf, a priest, and Gutun Owain, to search out his descent. From the Welsh chronicles they proved that he came in the male line from Brutus, the first king of the Britons.[[cite:f30c-pen3-penmynydd]] So the king on the throne of England looked back, through the house on the hill at Penmynydd, to the oldest kings of the Island of Britain.",
    ],
    cy=[
        "## Pennant ym Mhenmynydd",
        "Ymhell wedi i Owain Tudur adael Môn, deuai teithwyr o hyd i weld y tŷ y daethai ei deulu ohono. Marchogodd Thomas Pennant allan i Benmynydd, tua dwy filltir i’r de o Blas Gwyn, i weld cartref hynafiaid Owain Tudur. Yn y ffermdy cafodd ddrws yr hen borth a simnai fawr y neuadd yn dal i sefyll, gydag arfbeisiau, dyddiadau adeiladu neu atgyweirio, a llythrennau blaen y perchnogion.[[cite:f30c-pen3-penmynydd]]",
        "Olrheiniodd hefyd y teulu a arhosodd gartref. Ymhen amser cymerodd Tuduriaid Penmynydd yr enw Owen. Richard, gwryw olaf y llinach, oedd siryf y sir yn 1657. Priododd ei aeres Margaret â Coningsby Williams o Lan-y-gors, a ddaliodd y tŷ yn ystod ei oes, a gwerthwyd ef wedyn i’r Arglwydd Bulkeley.[[cite:f30c-pen3-penmynydd]]",
        "## Y Beddrod o Lan-faes",
        "Yn yr eglwys edmygodd Pennant gofeb odidog o alabastr gwyn. Nid yno y safasai erioed. Adeg diddymu’r mynachlogydd fe’i cariwyd o frodordy Llan-faes i Benmynydd, yn debyg am fod un o dŷ’r Tuduriaid yn gorwedd dani.[[cite:f30c-pen3-penmynydd]]",
        "Arni gorwedd gŵr mewn arfwisg lawn, â helm bigfain a llurig hyd ei frest, a’i wraig mewn cwfl trwchus onglog. Gorffwys eu traed ar lewod a’u pennau ar angylion. Tua milltir ymhellach ymwelodd Pennant â Thre-garnedd, ym mhlwyf Llangefni, cartref yr Ednyfed Fychan mawr gynt, y tarddodd y teulu cyfan ohono.[[cite:f30c-pen3-penmynydd]]",
        "## Profi’r Llinach",
        "Roedd Owain Tudur yn seithfed o ran disgyniad o Ednyfed Fychan, cynghorwr ac arweinydd byddinoedd Llywelyn Fawr, a gwraig Ednyfed oedd Gwenllian, merch yr Arglwydd Rhys o’r Deheubarth, fel y gallai’r teulu hawlio dwy linach frenhinol. Urddwyd Tudur ap Goronwy, taid Owain, yn farchog, a’i gladdu ym mrodordy Bangor ar 19 Medi 1367.[[cite:f30c-pen3-penmynydd]]",
        "Yn gynnar yn ei deyrnasiad sefydlodd Harri Tudur, y Brenin Harri VII bellach, gomisiwn o wŷr dysgedig Cymreig, yn eu plith Syr John Leiaf, offeiriad, a Gutun Owain, i chwilio ei dras. O’r croniclau Cymraeg profasant ei fod yn disgyn yn llinach y tad o Frutus, brenin cyntaf y Brythoniaid.[[cite:f30c-pen3-penmynydd]] Felly edrychai’r brenin ar orsedd Lloegr yn ôl, drwy’r tŷ ar y bryn ym Mhenmynydd, at frenhinoedd hynaf Ynys Prydain.",
    ],
)

ADD["event:A Welsh king"] = dict(
    en=[
        "## The Red Dragon Banner",
        "Harri knew the hearts of the people he had landed among. H. T. Evans writes that he understood how his descent from Cadwaladr and the kings of old would win him support, and how the sight of a fiery red dragon would kindle the spirit of the Cymry.[[cite:f30c-evans-dragon]] Thomas Pennant adds that at Bosworth he carried on his standard a red dragon painted on white and green silk, in memory of Cadwaladr, last king of the Britons, who bore a red dragon on his ensign, and that it gave rise to the herald’s office of Rouge Dragon.[[cite:f30c-pen1-dragon]] After the victory the standard was offered at St Paul’s in London.[[cite:f30c-evans-dragon]]",
        "The poets had prepared the way. Years before, after the battle of Mortimer’s Cross, Robin Ddu of Môn had sung of the white dragon besieging and the red dragon breaking through: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae.’ As Harri’s hour drew near the same poet sang ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’.[[cite:f30c-evans-dragon]]",
        "## Bosworth Field",
        "On the morning of 22 August 1485 the two armies faced each other. The earl of Oxford was chief captain of Harri’s army, Gilbert Talbot led the right, Sir John Savage the left, and Harri himself the centre, while Lord Stanley waited midway between the two hosts. Richard rode out from the flank and made for Harri’s standard, but Harri and his men stood firm against him until Sir William Stanley came to their aid, and Richard fell in the thick of the fight.[[cite:f30c-evans-bosworth]]",
        "Harri was crowned on the field. There too Rhys ap Thomas was knighted, and he was soon made constable, steward and lieutenant of Brecknock, steward of Builth and chamberlain of Cardigan and Carmarthen. Jasper Tudor, the uncle who had shared every year of exile, became duke of Bedford and lord of Glamorgan.[[cite:f30c-evans-bosworth]]",
        "## The Men of Wales Rewarded",
        "The new king remembered those who had come to him on the march. Among the Welshmen he favoured in his first year were John ap Thomas, made steward of the Welsh courts of Carmarthenshire and Cardiganshire, Owain ap Gruffudd, steward and constable of Laugharne, William Lloyd, constable of Denbigh, David Lloyd, one of the keepers of the Tower of London, and David Owen, chief carver to the king.[[cite:f30c-evans-bosworth]]",
        "Peace came after the long wars, and Lewis Glyn Cothi could sing that the boar was cold in his grave and the world at rest: ‘A’r baedd oer i’r bedd a aeth … A’r byd es enyd y sydd / A’i boll wenwyn yn llonydd.’[[cite:f30c-evans-bosworth]] The boy who had left Pembroke at fourteen had come home under the red dragon, and a Welsh king sat on the throne.",
    ],
    cy=[
        "## Baner y Ddraig Goch",
        "Adwaenai Harri galonnau’r bobl y glaniodd yn eu plith. Ysgrifenna H. T. Evans iddo ddeall sut y byddai ei dras o Gadwaladr a’r hen frenhinoedd yn ennill cefnogaeth iddo, a sut y byddai gweld draig goch danllyd yn cynnau ysbryd y Cymry.[[cite:f30c-evans-dragon]] Ychwanega Thomas Pennant iddo gario ym Mosworth ar ei faner ddraig goch wedi’i phaentio ar sidan gwyn a gwyrdd, er cof am Gadwaladr, brenin olaf y Brythoniaid, a ddygai ddraig goch ar ei luman, ac i hynny roi bod i swydd yr herodr Rouge Dragon.[[cite:f30c-pen1-dragon]] Wedi’r fuddugoliaeth offrymwyd y faner yn Eglwys Sant Paul yn Llundain.[[cite:f30c-evans-dragon]]",
        "Roedd y beirdd wedi paratoi’r ffordd. Flynyddoedd ynghynt, wedi brwydr Mortimer’s Cross, canasai Robin Ddu o Fôn am y ddraig wen yn gwarchae a’r ddraig goch yn torri drwodd: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae.’ Wrth i awr Harri nesáu canodd yr un bardd ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’.[[cite:f30c-evans-dragon]]",
        "## Maes Bosworth",
        "Fore 22 Awst 1485 safai’r ddwy fyddin wyneb yn wyneb. Iarll Rhydychen oedd prif gapten byddin Harri, Gilbert Talbot yn arwain y dde, Syr John Savage y chwith, a Harri ei hun y canol, a’r Arglwydd Stanley’n aros hanner ffordd rhwng y ddwy fyddin. Marchogodd Richard allan o’r ystlys ac anelu am faner Harri, ond safodd Harri a’i wŷr yn gadarn yn ei erbyn nes i Syr William Stanley ddod i’w cymorth, a syrthiodd Richard yng nghanol yr ymladd.[[cite:f30c-evans-bosworth]]",
        "Coronwyd Harri ar y maes. Yno hefyd urddwyd Rhys ap Thomas yn farchog, ac yn fuan fe’i gwnaed yn gwnstabl, stiward a rhaglaw Brycheiniog, stiward Buellt a siambrlen Aberteifi a Chaerfyrddin. Daeth Siasbar Tudur, yr ewythr a rannodd bob blwyddyn o’r alltudiaeth, yn ddug Bedford ac yn arglwydd Morgannwg.[[cite:f30c-evans-bosworth]]",
        "## Gwobrwyo Gwŷr Cymru",
        "Cofiodd y brenin newydd y rhai a ddaeth ato ar yr ymdaith. Ymhlith y Cymry a ffafriodd yn ei flwyddyn gyntaf roedd John ap Thomas, a wnaed yn stiward llysoedd Cymreig sir Gaerfyrddin a sir Aberteifi, Owain ap Gruffudd, stiward a chwnstabl Talacharn, William Lloyd, cwnstabl Dinbych, Dafydd Llwyd, un o geidwaid Tŵr Llundain, a Dafydd Owain, prif gerfiwr y brenin.[[cite:f30c-evans-bosworth]]",
        "Daeth heddwch wedi’r rhyfeloedd hir, a gallai Lewys Glyn Cothi ganu bod y baedd yn oer yn ei fedd a’r byd yn llonydd: ‘A’r baedd oer i’r bedd a aeth … A’r byd es enyd y sydd / A’i boll wenwyn yn llonydd.’[[cite:f30c-evans-bosworth]] Roedd y bachgen a adawodd Benfro’n bedair ar ddeg wedi dod adref dan y ddraig goch, ac eisteddai brenin o Gymro ar yr orsedd.",
    ],
)

ADD["event:The Carmarthen eisteddfod"] = dict(
    en=[
        "## A Patron of the Bards",
        "The poets who sat at Carmarthen sat under the protection of a man who loved their craft. H. T. Evans calls Gruffudd ap Nicolas intensely national, and says that in his generous patronage of the bards he mirrored the Welsh nobility of his day. Lewis Glyn Cothi, Iorwerth Fynglwyd and Gwilym ab Ieuan Hen all sang his praise, and the poets hailed him as the ruler of the west, from Carmarthen to Môn. His home was the Newton, now Dinefwr, near Llandeilo, and Evans says plainly that the historic eisteddfod of Carmarthen was held under his protection.[[cite:f30c-evans-gruffudd]]",
        "## At the Height of His Power",
        "Evans also notes that the eisteddfod is said to have been held about 1453, and he calls its work an important landmark in the history of Welsh literature. Whatever the year, it came when Gruffudd stood at the summit of his power. In 1449 he was trusted with the castle of Narberth, and in October 1450 he sat on a royal commission to call out the fighting men of West Wales, alongside Sir James Audley, Sir Henry Wogan, Sir John Skydmore and his own son Thomas.[[cite:f30c-evans-gruffudd]]",
        "## The Bards and the Tudors",
        "The bards of Carmarthen soon had a new cause. Early in 1456 Edmund Tudor came to Pembroke, and that summer he and Gruffudd were at odds; but Evans finds that no bitterness was left, and in October Gruffudd and his sons Thomas and Owain were given a full pardon. From then on the family held loyally to the Tudors.[[cite:f30c-evans-gruffudd]]",
        "The poets Gruffudd had fostered travelled the country and, Evans writes, preached the fiery doctrine of nationality, and in doing so they raised the cause of the Tudors. Edmund died at Pembroke in November 1456, and there, on 28 January 1457, his widow Margaret Beaufort gave birth to Harri Tudur.[[cite:f30c-evans-gruffudd]] Gruffudd’s grandson, Sir Rhys ap Thomas, would bring the men of the Tywi to Harri’s side on the road to Bosworth, so the patron of Carmarthen stands at the start of a story that ended with a Welsh king.",
    ],
    cy=[
        "## Noddwr y Beirdd",
        "Eisteddai’r beirdd yng Nghaerfyrddin dan nawdd gŵr a garai eu crefft. Geilw H. T. Evans Ruffudd ap Nicolas yn genedlaetholgar iawn, a dywed ei fod yn ei nawdd hael i’r beirdd yn adlewyrchu uchelwyr Cymru ei ddydd. Canodd Lewys Glyn Cothi, Iorwerth Fynglwyd a Gwilym ab Ieuan Hen oll ei glod, a chyfarchai’r beirdd ef fel rheolwr y gorllewin, o Gaerfyrddin hyd Fôn. Ei gartref oedd y Drenewydd, Dinefwr heddiw, ger Llandeilo, a dywed Evans yn blaen i eisteddfod hanesyddol Caerfyrddin gael ei chynnal dan ei nawdd.[[cite:f30c-evans-gruffudd]]",
        "## Ar Anterth ei Rym",
        "Noda Evans hefyd y dywedir i’r eisteddfod gael ei chynnal tua 1453, a geilw ei gwaith yn garreg filltir bwysig yn hanes llenyddiaeth Gymraeg. Beth bynnag y flwyddyn, daeth pan safai Gruffudd ar anterth ei rym. Yn 1449 ymddiriedwyd iddo gastell Arberth, ac yn Hydref 1450 eisteddai ar gomisiwn brenhinol i alw gwŷr ymladd Gorllewin Cymru allan, ochr yn ochr â Syr James Audley, Syr Henry Wogan, Syr John Skydmore a’i fab ei hun, Thomas.[[cite:f30c-evans-gruffudd]]",
        "## Y Beirdd a’r Tuduriaid",
        "Cafodd beirdd Caerfyrddin achos newydd yn fuan. Yn gynnar yn 1456 daeth Edmwnd Tudur i Benfro, a’r haf hwnnw bu ef a Gruffudd yn groes i’w gilydd; ond gwêl Evans na adawyd chwerwder, ac yn Hydref cafodd Gruffudd a’i feibion Thomas ac Owain bardwn llawn. O hynny ymlaen glynodd y teulu’n deyrngar wrth y Tuduriaid.[[cite:f30c-evans-gruffudd]]",
        "Teithiodd y beirdd a feithrinodd Gruffudd ar hyd y wlad ac, ysgrifenna Evans, pregethu athrawiaeth danbaid cenedlgarwch, a thrwy hynny codi achos y Tuduriaid. Bu Edmwnd farw ym Mhenfro yn Nhachwedd 1456, ac yno, ar 28 Ionawr 1457, ganed Harri Tudur i’w weddw Margaret Beaufort.[[cite:f30c-evans-gruffudd]] Byddai ŵyr Gruffudd, Syr Rhys ap Thomas, yn dwyn gwŷr Tywi i ochr Harri ar y ffordd i Fosworth, felly saif noddwr Caerfyrddin ar ddechrau hanes a ddiweddodd â brenin o Gymro.",
    ],
)

# ---------------------------------------------------------------- sources, part two
_c("f30c-darwin-1842", ("Darwin, 1842", "Darwin, 1842"),
   "Notes on the effects produced by the ancient glaciers of Caernarvonshire, and on the boulders transported by floating ice",
   ("Charles Darwin, The London, Edinburgh and Dublin Philosophical Magazine 21 (September 1842), pp. 180–188; The Complete Work of Charles Darwin Online, ed. John van Wyhe",
    "Charles Darwin, The London, Edinburgh and Dublin Philosophical Magazine 21 (Medi 1842), tt. 180–188; The Complete Work of Charles Darwin Online, gol. John van Wyhe"),
   ("Guided by William Buckland’s memoir on glacial phenomena in Snowdonia (read to the Geological Society on 15 December 1841), Darwin "
    "visited the places Buckland described; Buckland had noted mounds a mile east of Llyn Ogwen like the lateral moraine of a glacier "
    "coming down from the Glyder; at the southern end of Llyn Idwal Darwin found three, with traces of a fourth, narrow straight ridges, "
    "the outer forming a trough 10 to 15 feet deep with the mountain side, which ‘evidently mark the principal stages in the retreat of "
    "the glacier’; he thought it impossible for anyone who had read of the moraines of the Alps to doubt they were ancient moraines; the "
    "rocks round the lake are smoothed and scored; the barrier over which the ice flowed into Nant Ffrancon, 400 to 500 feet high, shows "
    "striking dome-formed rocks; near Capel Curig almost every dome of rock south of the inn bears one or more large angular blocks of "
    "foreign rock, the largest about 26 feet by 12; at Bethesda unstratified earth 10 to 40 feet thick holds deeply scored boulders, a "
    "till he believed was laid down beneath the sea; Joshua Trimmer had found broken sea shells beneath twenty feet of sand and gravel on "
    "Moel Tryfan, 1,192 feet high, which Darwin climbed, finding near the summit rounded chalk flints and pieces of white granite.",
    "Dan arweiniad cofiant William Buckland ar ffenomenau rhewlifol yn Eryri (a ddarllenwyd i’r Gymdeithas Ddaearegol ar 15 Rhagfyr "
    "1841), ymwelodd Darwin â’r mannau a ddisgrifiodd Buckland; nodasai Buckland dwmpathau filltir i’r dwyrain o Lyn Ogwen fel marian "
    "ochr rhewlif yn dod i lawr o’r Glyder; ym mhen deheuol Llyn Idwal cafodd Darwin dair crib gul syth, ag olion pedwaredd, a’r allanol "
    "yn ffurfio cafn 10 i 15 troedfedd o ddyfnder gydag ochr y mynydd, sy’n amlwg yn nodi prif gamau enciliad y rhewlif; credai na allai "
    "neb a ddarllenasai am farianau’r Alpau amau mai hen farianau oeddent; mae’r creigiau o amgylch y llyn wedi’u llyfnhau a’u crafu; mae’r "
    "rhwystr y llifodd yr iâ drosto i Nant Ffrancon, 400 i 500 troedfedd o uchder, yn dangos creigiau cromennog trawiadol; ger Capel Curig "
    "mae bron bob cromen o graig i’r de o’r dafarn yn dwyn un neu ragor o flociau onglog mawr o graig ddieithr, y mwyaf tua 26 troedfedd "
    "wrth 12; ym Methesda mae pridd di-haen 10 i 40 troedfedd o drwch yn dal clogfeini wedi’u crafu’n ddwfn, til a gredai a osodwyd dan y "
    "môr; cawsai Joshua Trimmer gregyn môr toredig dan ugain troedfedd o dywod a graean ar Foel Tryfan, 1,192 troedfedd o uchder, a "
    "dringodd Darwin hi, gan gael ger y copa gerrig fflint sialc crwn a darnau o wenithfaen gwyn."),
   "https://darwin-online.org.uk/content/frameset?pageseq=1&itemID=F1660&viewtype=text")

_c("f30c-pen1-well", _PEN, "Tours in Wales, vol. I, pp. 40–44: St Wenefrede’s Well and Chapel", _PEN_BY,
   ("The spring boils out of a rock into a polygonal well under a rich arch, its roof carved in stone, with the story of St Wenefrede on "
    "a pendant over the fountain; the building and the chapel above rose from the piety of the Stanley family, whose badges fill it; the "
    "profiles of Margaret, mother of Henry VII, and of her husband the earl of Derby are cut on one stone; the wolf’s head of the earls of "
    "Chester in a garter recalls Sir William Stanley, chamberlain of Chester and justiciary of North Wales, and the tun with a plant is the "
    "rebus of his wife Elizabeth Hopton, proving the building older than 1495; the pomegranates of Catherine of Aragon appear; Isabel, "
    "countess of Warwick, widow of Richard Beauchamp, left St Wenefrede her gown of russet velvet in 1439; Lord Chancellor Ellesmere decreed "
    "in a suit over the lordship of Holywell that no one should own the well, ‘a fountain or well of antient and worthy memory’, and that it "
    "should continue as it had been; in 1687 the queen of James II wrote to Sir Roger Mostyn asking him to give the chapel to Mr Thomas Roberts "
    "and have it decently repaired.",
    "Berwa’r ffynnon o graig i ffynnon amlochrog dan fwa cyfoethog, a’i nenfwd wedi’i gerfio mewn carreg, gyda hanes Gwenffrewi ar dlws crog "
    "uwch y ffynnon; cododd yr adeilad a’r capel uwchben o dduwioldeb teulu Stanley, y mae eu bathodynnau’n ei lenwi; mae proffil Margaret, "
    "mam Harri VII, a’i gŵr iarll Derby wedi’u cerfio ar un garreg; mae pen blaidd ieirll Caer mewn gardas yn cofio Syr William Stanley, "
    "siambrlen Caer ac ustus Gogledd Cymru, a’r gasgen â phlanhigyn yn rebws ei wraig Elizabeth Hopton, gan brofi bod yr adeilad yn hŷn na "
    "1495; mae pomgranadau Catrin o Aragon yno; gadawodd Isabel, iarlles Warwick, gweddw Richard Beauchamp, ei gŵn o felfed rhuddgoch i "
    "Wenffrewi yn 1439; dyfarnodd yr Arglwydd Ganghellor Ellesmere mewn achos am arglwyddiaeth Treffynnon na ddylai neb fod yn berchen ar y "
    "ffynnon, ffynnon o goffadwriaeth hen a theilwng, ac y dylai barhau fel y bu; yn 1687 ysgrifennodd brenhines Iago II at Syr Roger Mostyn "
    "yn gofyn iddo roi’r capel i Mr Thomas Roberts a’i atgyweirio’n weddus."),
   "https://archive.org/details/toursinwales01penn")
_c("f30c-pen2-gwytherin", _PEN, "Tours in Wales, vol. II, pp. 174–175: Gwytherin", _PEN_BY,
   ("On the death of Beuno Wenefrede was warned to go to St Deifer at Bodfari, by him to St Sadwrn at Henllan, and by him to St Eleri at "
    "Gwytherin, where she found a convent of nuns, received the veil and on the death of the abbess Theonia succeeded her; she died on 3 "
    "November and rested there five hundred years; the church shows the box in which her relics were kept before their removal to "
    "Shrewsbury; her chapel, Capel Gwenfrewi, stood on the south side of the church, now only slight ditches and foundations; on the north "
    "side of the churchyard stand four rude upright stones.",
    "Ar farw Beuno rhybuddiwyd Gwenffrewi i fynd at Sant Deifer ym Modfari, ganddo ef at Sant Sadwrn yn Henllan, a chanddo ef at Sant Eleri "
    "yng Ngwytherin, lle cafodd leiandy, cymryd y wisg, ac ar farw’r abades Theonia ei holynu; bu farw ar 3 Tachwedd a gorffwys yno bum can "
    "mlynedd; dangosir yn yr eglwys y blwch y cedwid ei chreiriau ynddo cyn eu symud i’r Amwythig; safai ei chapel, Capel Gwenfrewi, ar ochr "
    "ddeheuol yr eglwys, heb ddim ond ffosydd a sylfeini ysgafn bellach; ar ochr ogleddol y fynwent saif pedair carreg arw unionsyth."),
   "https://archive.org/details/toursinwales02penn")

_c("f30c-owen-newtown", _OW, "The Life of Robert Owen, pp. 1–8: Newtown", _OW_BY,
   ("Newtown was then a very small market town of not more than a thousand people, a neat, clean, beautifully situated place with no "
    "manufactures except a very few flannel looms; there was a wooden bridge over the Severn; his first school was in rooms of the mansion "
    "of Newtown Hall; by seven he could read, write and do the first four rules of arithmetic, and the master made him his assistant, or "
    "usher; the libraries of the clergyman, physician and lawyer were open to him, and he read Robinson Crusoe, Pilgrim’s Progress, Paradise "
    "Lost, Cook’s voyages and lives of philosophers and great men, generally a volume a day; he was the best runner and leaper in the "
    "school, played marbles, hand and foot ball, went to dancing school and learned the clarinet, and his ‘God Save the King’ was heard all "
    "over the town; he liked to ask friends to spell or say Llanllwchaiarn; Mr James Donne, a student, walked the country round Newtown "
    "with him and awakened a lifelong pleasure in nature; later, as Dr Donne of Oswestry, he traced Owen’s pedigree and found him a "
    "descendant of the Princes of North Wales; in the holidays he visited his farming relations, among them the Turners of Penarth and "
    "the Goodwins of the Court.",
    "Tref farchnad fach iawn oedd y Drenewydd bryd hynny, heb fwy na mil o bobl, lle twt, glân, hardd ei leoliad heb ddim diwydiant ond "
    "ychydig iawn o wyddiau gwlanen; roedd pont bren dros Hafren; roedd ei ysgol gyntaf mewn ystafelloedd ym mhlasty Neuadd y Drenewydd; erbyn "
    "saith oed gallai ddarllen, ysgrifennu a gwneud pedair rheol gyntaf rhifyddeg, a gwnaeth yr athro ef yn gynorthwywr iddo; roedd "
    "llyfrgelloedd y clerigwr, y meddyg a’r cyfreithiwr yn agored iddo, a darllenodd Robinson Crusoe, Pilgrim’s Progress, Paradise Lost, "
    "mordeithiau Cook a bucheddau athronwyr a gwŷr mawr, gan amlaf gyfrol y dydd; ef oedd rhedwr a neidiwr gorau’r ysgol, chwaraeai farblis, "
    "pêl law a phêl droed, âi i ysgol ddawns a dysgodd y clarinét, a chlywid ei ‘God Save the King’ dros y dref; hoffai ofyn i gyfeillion "
    "sillafu neu ddweud Llanllwchaearn; crwydrodd Mr James Donne, myfyriwr, y wlad o amgylch y Drenewydd gydag ef a deffro pleser oes mewn "
    "natur; yn ddiweddarach, fel Dr Donne o Groesoswallt, olrheiniodd ach Owen a’i gael yn ddisgynnydd i Dywysogion Gogledd Cymru; yn y "
    "gwyliau ymwelai â’i berthnasau o ffermwyr, yn eu plith Turneriaid Penarth a Goodwiniaid y Cwrt."),
   _OW_U)
_c("f30c-owen-lanark", _OW, "The Life of Robert Owen, pp. 124 and 192–197: new partners and the first infant school", _OW_BY,
   ("He printed a pamphlet for private circulation and found partners who would not ask too much labour for too little wages: John Walker "
    "of Arno’s Grove, Jeremy Bentham, Joseph Foster of Bromley, William Allen of Plough Court, Joseph Fox and Michael Gibbs, later Lord Mayor "
    "of London, all willing to join him if the mills could be bought at a fair price at the sale; for the first rational infant school he "
    "chose James Buchanan, a weaver who loved children and whose patience with them was inexhaustible, and Molly Young, a young woman of "
    "about seventeen from the mills; they were never to beat a child, threaten or use abusive words, but always speak kindly; the children, "
    "from one to six, were to make their playfellows happy, the older caring for the younger; they were not to be troubled with books but "
    "taught about common things by conversation; the playroom and schoolroom were each sixteen feet by twenty and sixteen feet high, hung "
    "with paintings of animals, maps and natural objects; later Lord Brougham, the Marquis of Lansdowne, John Smith MP, Benjamin Smith MP, "
    "Henry Hase of the Bank of England and, he believed, James Mill formed a school in London and asked for Buchanan as master, and Owen "
    "gave him willingly, a former pupil of the New Lanark schools taking his place.",
    "Argraffodd bamffled i’w ddosbarthu’n breifat a chael partneriaid na fynnai ormod o lafur am rhy ychydig o gyflog: John Walker o Arno’s "
    "Grove, Jeremy Bentham, Joseph Foster o Bromley, William Allen o Plough Court, Joseph Fox a Michael Gibbs, Arglwydd Faer Llundain wedyn, "
    "oll yn barod i ymuno ag ef pe gellid prynu’r melinau am bris teg yn yr arwerthiant; ar gyfer yr ysgol fabanod resymol gyntaf dewisodd "
    "James Buchanan, gwehydd a garai blant ac yr oedd ei amynedd â hwy’n ddihysbydd, a Molly Young, merch ifanc tua dwy ar bymtheg o’r "
    "melinau; nid oeddent byth i guro plentyn, bygwth na defnyddio geiriau cas, ond siarad yn garedig bob amser; roedd y plant, o un i chwech, "
    "i wneud eu cyd-chwaraewyr yn hapus, a’r hynaf yn gofalu am yr ieuengaf; nid oeddent i’w poeni â llyfrau ond eu dysgu am bethau cyffredin "
    "drwy sgwrs; roedd yr ystafell chwarae a’r ysgoldy bob un yn un droedfedd ar bymtheg wrth ugain ac un ar bymtheg o uchder, a lluniau "
    "anifeiliaid, mapiau a phethau naturiol arnynt; wedyn sefydlodd yr Arglwydd Brougham, Ardalydd Lansdowne, John Smith AS, Benjamin Smith "
    "AS, Henry Hase o Fanc Lloegr ac, fe gredai, James Mill ysgol yn Llundain a gofyn am Buchanan yn athro, a rhoddodd Owen ef yn llawen, a "
    "chyn-ddisgybl o ysgolion New Lanark yn cymryd ei le."),
   _OW_U)

_c("f30c-lbs-brefi", _LBS_S, "The Lives of the British Saints, vol. II, pp. 300–301 and 311–312: S. David and the Synod of Brefi", _LBS,
   ("David did not at first attend the synod convened by Dyfrig; Paulinus advised that he be sent for, and Dyfrig and Deiniol went to "
    "fetch him; he found the synod gathered at the old Roman station of Loventium, and on his advice it was moved a little way to "
    "Llanddewi Brefi, where there was a mound on which the speakers could stand and be heard; in the authors’ view the council was called "
    "to enact canons of discipline for clergy and laity, and the canons are preserved in a manuscript in the Bibliothèque Nationale in "
    "Paris (MS Lat. 3182), printed by Haddan and Stubbs; a second council, the Synod of Victory, is dated 569 in the Annales Cambriae; "
    "they place the synod of Brefi before the Yellow Plague, about 544 or 545; Gwynfardd Brycheiniog in the early thirteenth century says "
    "there were present at the Synod of Brefi ‘Saints of Anjou and Armorica, of England and the North, of Manaw, and Powys, and Ireland, "
    "of Anglesey and Gwynedd, of Domnonia and Kent, of Brycheiniog and Maelienydd’; Iolo Goch and Ieuan ap Rhydderch ab Ieuan Llwyd tell "
    "of 147,000 present; a late medieval poem begins ‘Pan oedd Saint Senedd Brefi / Yn ol gwiw bregeth Dewi’; the Demetian Code of the Laws "
    "has invocations ‘Dewi Brefi!’, ‘Dewi Brefi yn ganhorthwy!’ and ‘Dewi Brefi o’r Bryn Gwyn!’, and later legal triads ‘Dewi Brefi, ora, "
    "ora’, found only in that code; Ieuan ap Rhydderch, from what he had learnt from ‘gold-lettered books’ and the Lives of the Saints, "
    "said there was no better or greater saint than Dewi, and that two pilgrimages to St Davids equalled one to Rome.",
    "Nid aeth Dewi ar y dechrau i’r synod a alwyd gan Ddyfrig; cynghorodd Peulin anfon amdano, ac aeth Dyfrig a Deiniol i’w gyrchu; cafodd y "
    "synod wedi ymgynnull yn hen orsaf Rufeinig Loventium, ac ar ei gyngor symudwyd hi ychydig i Landdewi Brefi, lle roedd twmpath y gallai’r "
    "siaradwyr sefyll arno a’u clywed; ym marn yr awduron galwyd y cyngor i lunio canonau disgyblaeth i’r clerigwyr a’r lleygwyr, a chedwir y "
    "canonau mewn llawysgrif yn y Bibliothèque Nationale ym Mharis (MS Lat. 3182), a argraffwyd gan Haddan a Stubbs; dyddir ail gyngor, Synod "
    "y Fuddugoliaeth, i 569 yn Annales Cambriae; gosodant synod Brefi cyn y Fad Felen, tua 544 neu 545; dywed Gwynfardd Brycheiniog yn "
    "nechrau’r drydedd ganrif ar ddeg fod yn bresennol yn Senedd Brefi saint Anjou ac Armorica, Lloegr a’r Gogledd, Manaw, Powys ac Iwerddon, "
    "Môn a Gwynedd, Dumnonia a Chaint, Brycheiniog a Maelienydd; sonia Iolo Goch ac Ieuan ap Rhydderch ab Ieuan Llwyd am 147,000 yn bresennol; "
    "dechreua cerdd o ddiwedd yr Oesoedd Canol ‘Pan oedd Saint Senedd Brefi / Yn ol gwiw bregeth Dewi’; mae gan Gyfraith Dyfed yr "
    "ymbiliadau ‘Dewi Brefi!’, ‘Dewi Brefi yn ganhorthwy!’ a ‘Dewi Brefi o’r Bryn Gwyn!’, a thrioedd cyfreithiol diweddarach ‘Dewi Brefi, ora, "
    "ora’, a geir yn y llyfr cyfraith hwnnw’n unig; dywedodd Ieuan ap Rhydderch, o’r hyn a ddysgodd o lyfrau eurlythrennog a Bucheddau’r "
    "Saint, nad oedd sant gwell na mwy na Dewi, a bod dwy bererindod i Dyddewi’n gyfwerth ag un i Rufain."),
   "https://archive.org/details/livesofbritishsa02bariuoft")

_c("f30c-ll1-powys", _LL1, "A History of Wales, vol. I, ch. VII, pp. 243–244: Powys and Iâl", _LLOYD,
   ("Elise, son of Gwylog and Sanan, flourished in the middle of the eighth century and, so far as old readings of the now obliterated "
    "inscription show, waged successful war against the English; his grandson Cadell died king of Powys in 808 and was followed by Cyngen; "
    "under Cyngen Powys was overrun by the English in 822, but this was only a temporary check, for Cyngen held Iâl and speaks of the whole "
    "realm of Powys as his; after a long reign he went on pilgrimage to Rome, where he died about 854, the last king of Powys of the line of "
    "Cadell; the line of Offa’s Dyke left little to the Welsh in these parts save moor and mountain; the ancient home of the kings of Powys "
    "here was the commote of Iâl, a long strip of upland taking in the west of the Alun valley and running down to the Dee in the gorges of "
    "Llangollen, guarded by the hillfort named after Brân; the inscription is known only from Edward Llwyd’s transcript and hardly a word "
    "can now be read; Romilly Allen points out that in form the monument belongs to a well-known Mercian type.",
    "Blodeuai Elise, mab Gwylog a Sanan, yng nghanol yr wythfed ganrif ac, hyd y dengys hen ddarlleniadau o’r arysgrif sydd wedi’i dileu "
    "bellach, rhyfelodd yn llwyddiannus yn erbyn y Saeson; bu ei ŵyr Cadell farw’n frenin Powys yn 808 a’i ddilyn gan Gyngen; dan Gyngen "
    "goresgynnwyd Powys gan y Saeson yn 822, ond rhwystr dros dro yn unig oedd hynny, oherwydd daliai Cyngen Iâl a sonia am holl deyrnas Powys "
    "fel ei eiddo; wedi teyrnasiad hir aeth ar bererindod i Rufain, lle bu farw tua 854, brenin olaf Powys o linach Cadell; gadawodd llinell "
    "Clawdd Offa fawr ddim i’r Cymry yn y parthau hyn ond rhos a mynydd; hen gartref brenhinoedd Powys yma oedd cwmwd Iâl, llain hir o ucheldir "
    "yn cynnwys gorllewin dyffryn Alun ac yn rhedeg i lawr at Ddyfrdwy yng ngheunentydd Llangollen, a warchodid gan y gaer a enwyd ar ôl "
    "Brân; dim ond o gopi Edward Llwyd yr adwaenir yr arysgrif, a phrin y gellir darllen gair bellach; dengys Romilly Allen fod y gofeb o ran "
    "ei ffurf yn perthyn i fath Mersiaidd adnabyddus."),
   _L1)
_c("f30c-pen2-eliseg", _PEN, "Tours in Wales, vol. II, pp. 7–10: Pillar of Eliseg; Valley of Glisseg", _PEN_BY,
   ("The field the pillar lies in is called Llwyn-y-groes, the Grove of the Cross; it stood on a great tumulus; it is said that complete "
    "it was twelve feet high, now reduced to six feet eight inches, the remains of the capital eighteen inches long; it stood in a square "
    "pedestal still lying in the mount, five feet three inches broad and eighteen inches thick; within these few years the tumulus was "
    "opened and the remains of bones found, placed between flat stones; one of the seats of Concenn and Eliseg was in this country; the "
    "township near the column bears from the latter the name of Eglwyseg, and the tiers of rocks are called Glisseg for the same reason; "
    "the habitation of this prince of Powys here was probably Dinas Brân, at the head of the vale.",
    "Gelwir y cae y gorwedd y golofn ynddo yn Llwyn-y-groes; safai ar dwmpath mawr; dywedir ei bod yn ddeuddeg troedfedd o uchder yn gyfan, "
    "chwe throedfedd ac wyth modfedd bellach, a gweddill y pen yn ddeunaw modfedd o hyd; safai mewn bôn sgwâr sy’n dal i orwedd yn y twmpath, "
    "pum troedfedd a thair modfedd o led a deunaw modfedd o drwch; ychydig flynyddoedd ynghynt agorwyd y twmpath a chael gweddillion esgyrn "
    "wedi’u gosod rhwng cerrig gwastad; roedd un o gartrefi Concenn ac Eliseg yn y wlad hon; dwg y drefgordd ger y golofn yr enw Eglwyseg ar "
    "ôl yr olaf, a gelwir y rhesi o greigiau’n Glisseg am yr un rheswm; tebyg mai Dinas Brân, ym mhen y dyffryn, oedd cartref y tywysog hwn "
    "o Bowys yma."),
   "https://archive.org/details/toursinwales02penn")
_c("f30c-pen2-valle", _PEN, "Tours in Wales, vol. II, pp. 2–7: Valle Crucis", _PEN_BY,
   ("The abbey of Llan Egwest, Glyn Egwest or Valle Crucis lies about a mile from Llangollen; the valley was called Pant y Groes long "
    "before the abbey, from the column of Eliseg; Reyner, bishop of St Asaph (d. 1224), gave it half the tithes of Wrexham, and his "
    "successor Abraham the other half in 1227; Bishop Hywel ab Ednyfed gave the church of Llangollen; the monks also claimed Wrexham, "
    "Rhiwabon, Chirk, Llansantffraid and Llandegla, which Bishop Anian contested, the delegates giving the abbey a third of the tithes of "
    "Bryneglwys in place of Llandegla; in 1291 the abbot had a grange of three ploughlands and a mill near the monastery, granges let out, "
    "the dairy farm of Nant and thirty cows, the whole valued at £14 14s 8d; at the dissolution the revenue was £188 a year (Dugdale), or "
    "£214 3s 5d (Speed); the last abbot, John Herne, received an annuity of £23; the freemen of Llangollen granted the monks a fishery, "
    "sealing it with the seal of Madog the founder, who confirmed it in 1234; James I granted the abbey to Edward Wotton; the west window "
    "is large with stone tracery and a round window above, with the inscription ‘AD. ADAM. DMS. Fecit hoc opus. Pace beata quiescat. "
    "Amen.’; the capitals inside are finished with elegant foliage; the lower part of the abbey is vaulted on rows of low pillars.",
    "Saif abaty Llanegwestl, Glyn Egwestl neu Valle Crucis tua milltir o Langollen; gelwid y cwm yn Bant y Groes ymhell cyn yr abaty, o "
    "golofn Eliseg; rhoddodd Reyner, esgob Llanelwy (bu farw 1224), hanner degwm Wrecsam iddo, a’i olynydd Abraham yr hanner arall yn 1227; "
    "rhoddodd yr Esgob Hywel ab Ednyfed eglwys Llangollen; hawliai’r mynaich hefyd Wrecsam, Rhiwabon, y Waun, Llansanffraid a Llandegla, "
    "a wrthwynebodd yr Esgob Anian, a’r cynrychiolwyr yn rhoi i’r abaty draean degwm Bryneglwys yn lle Llandegla; yn 1291 roedd gan yr abad "
    "faenor o dri aradr o dir a melin ger y fynachlog, maenorau ar osod, fferm laeth Nant a deg ar hugain o wartheg, y cyfan gwerth £14 14s "
    "8c; adeg y diddymu roedd yr incwm yn £188 y flwyddyn (Dugdale), neu £214 3s 5c (Speed); cafodd yr abad olaf, John Herne, flwydd-dal o "
    "£23; rhoddodd rhyddfreinwyr Llangollen bysgodfa i’r mynaich, gan ei selio â sêl Madog y sylfaenydd, a’i cadarnhaodd yn 1234; rhoddodd "
    "Iago I yr abaty i Edward Wotton; mae’r ffenestr orllewinol yn fawr â rhwyllwaith carreg a ffenestr gron uwchben, gyda’r arysgrif "
    "‘AD. ADAM. DMS. Fecit hoc opus. Pace beata quiescat. Amen.’; mae’r pennau colofn y tu mewn wedi’u gorffen â deiliant cain; mae rhan isaf "
    "yr abaty wedi’i chromennu ar resi o bileri isel."),
   "https://archive.org/details/toursinwales02penn")

_c("f30c-wcd-carannog", _WCD_S, "A Welsh Classical Dictionary: Carannog ap Corun ap Ceredig", _WCD,
   ("There are two short Lives of Carannog, edited by A. W. Wade-Evans; the second refuses to make him succeed his father Ceredig as king; "
    "he retired to a place called Gweryd Carannog, then moved to another place nearby where there is a church ‘today’, and the Life ends "
    "there, the rest seemingly lost; he is son of Ceredig in the tract Progenies Keredic, but son of Corun ap Ceredig in Bonedd y Saint; "
    "the first Life makes him the Irish Cairnech; he is presumably the Carantot of the tract on the Mothers of Irish Saints, one of the sons "
    "of Darerca, sister of Patrick, and so a Briton, said in turn to be Cairnech of Tuilen, now Dulane near Kells in Meath; John Colgan says "
    "‘Cairnech, the Briton, lies in Inisbaithen in Leinster’; the Félire of Oengus has under 16 May ‘Cairnech the mighty’, and a gloss adds "
    "‘Cairnech of Tulen near Kells and of the Britons of Cornwall was he’; he is said to have worked with Patrick and Benignus on the Senchus "
    "Mór; Wade-Evans did not question that he followed Patrick to Ireland; Doble thought he may well have visited Ireland; Nora Chadwick "
    "says Cairnech was identified with Carantoc at an early date; there was once a chapel at St Dogmaels called Capel Crannog; in the Welsh "
    "calendars his day is entered under 15, 16 and 17 May, but 16 May is the accepted date in Wales, Ireland, Cornwall and Brittany.",
    "Mae dwy Fuchedd fer i Garannog, a olygwyd gan A. W. Wade-Evans; yn yr ail gwrthyd olynu ei dad Ceredig yn frenin; ciliodd i le a elwid "
    "Gweryd Carannog, yna symud i le arall gerllaw lle mae eglwys ‘heddiw’, a dyna ddiwedd y Fuchedd, a’r gweddill fel petai ar goll; mab "
    "Ceredig yw yn y traethawd Progenies Keredic, ond mab Corun ap Ceredig ym Monedd y Saint; gwna’r Fuchedd gyntaf ef yn Cairnech o "
    "Iwerddon; tebyg mai ef yw Carantot y traethawd ar Famau Saint Iwerddon, un o feibion Darerca, chwaer Padrig, ac felly’n Frython, y "
    "dywedir yn ei dro mai ef yw Cairnech o Tuilen, Dulane heddiw ger Kells ym Meath; dywed John Colgan fod Cairnech y Brython yn gorwedd yn "
    "Inisbaithen yn Leinster; mae gan Félire Oengus dan 16 Mai ‘Cairnech y nerthol’, ac ychwanega glos mai Cairnech o Tulen ger Kells ac o "
    "Frythoniaid Cernyw ydoedd; dywedir iddo weithio gyda Phadrig a Benignus ar y Senchus Mór; ni amheuai Wade-Evans iddo ddilyn Padrig i "
    "Iwerddon; credai Doble y gallai’n hawdd fod wedi ymweld ag Iwerddon; dywed Nora Chadwick i Cairnech gael ei uniaethu â Charannog yn "
    "gynnar; bu unwaith gapel yn Llandudoch o’r enw Capel Crannog; yng nghalendrau Cymru rhoddir ei ddydd dan 15, 16 a 17 Mai, ond 16 Mai yw’r "
    "dyddiad a dderbynnir yng Nghymru, Iwerddon, Cernyw a Llydaw."),
   _WCD_U)

# ---------------------------------------------------------------- pages, part two
ADD["event:The ice retreats"] = dict(
    en=[
        "## Darwin at Llyn Idwal",
        "The ice that drove the first people out of Wales left its marks in the mountains of Eryri, and in 1842 one of the greatest naturalists of all set out to read them. Guided by William Buckland’s paper on the work of glaciers in Snowdonia, which was read to the Geological Society in December 1841, Charles Darwin went to the places Buckland had described. Buckland had pointed to a line of mounds a mile east of Llyn Ogwen, covered with great blocks, like the side moraine of a glacier coming down from the Glyder.[[cite:f30c-darwin-1842]]",
        "Darwin found the clearest signs at the southern end of Llyn Idwal. There, below the great black wall of rock, three narrow straight ridges, with traces of a fourth, run up the mountain side, the outer one forming a trough 10 to 15 feet deep. He wrote that they ‘evidently mark the principal stages in the retreat of the glacier’, and that no one who had read of the moraines of the Alps could stand on them and doubt what they were.[[cite:f30c-darwin-1842]]",
        "## Rocks the Ice Had Polished",
        "All round the lake, and even beneath its water, Darwin found the rocks smoothed and scored. The steep barrier over which the ice had poured down into Nant Ffrancon, 400 to 500 feet from top to foot, was covered with rounded domes of rock. Near Capel Curig almost every dome south of the inn carried one or more great angular blocks of rock brought from elsewhere, the largest about 26 feet long and 12 broad.[[cite:f30c-darwin-1842]]",
        "Lower down, at Bethesda, he found beds of earth 10 to 40 feet thick, full of boulders that had been deeply scored by the ice. He believed this till had been laid down in a sloping sheet beneath the sea, pushed out by the great glacier that came down Nant Ffrancon.[[cite:f30c-darwin-1842]]",
        "## Shells on Moel Tryfan",
        "The sea had a part in the story too. The geologist Joshua Trimmer had found broken sea shells under twenty feet of sand and gravel on Moel Tryfan, south-east of Caernarfon, and Darwin climbed the hill to see. It stands 1,192 feet above the sea, strewn with boulders, and near the top he found rounded chalk flints and small pieces of white granite.[[cite:f30c-darwin-1842]]",
        "So the cwms and valleys of Eryri still keep the last days of the ice, the same melting that, far below on the coasts, opened the land again to the hunters who came back into Wales.",
    ],
    cy=[
        "## Darwin yn Llyn Idwal",
        "Gadawodd yr iâ a yrrodd y bobl gyntaf o Gymru ei ôl ym mynyddoedd Eryri, ac yn 1842 aeth un o naturiaethwyr mwyaf y byd ati i’w ddarllen. Dan arweiniad papur William Buckland ar waith rhewlifoedd yn Eryri, a ddarllenwyd i’r Gymdeithas Ddaearegol yn Rhagfyr 1841, aeth Charles Darwin i’r mannau a ddisgrifiasai Buckland. Pwyntiasai Buckland at res o dwmpathau filltir i’r dwyrain o Lyn Ogwen, wedi’u gorchuddio â blociau mawr, fel marian ochr rhewlif yn dod i lawr o’r Glyder.[[cite:f30c-darwin-1842]]",
        "Cafodd Darwin yr arwyddion cliriaf ym mhen deheuol Llyn Idwal. Yno, dan y mur mawr du o graig, rhed tair crib gul syth, ag olion pedwaredd, i fyny ochr y mynydd, a’r allanol yn ffurfio cafn 10 i 15 troedfedd o ddyfnder. Ysgrifennodd eu bod yn amlwg yn nodi prif gamau enciliad y rhewlif, ac na allai neb a ddarllenasai am farianau’r Alpau sefyll arnynt ac amau beth oeddent.[[cite:f30c-darwin-1842]]",
        "## Creigiau a Lyfnhaodd yr Iâ",
        "O amgylch y llyn i gyd, a hyd yn oed dan ei ddŵr, cafodd Darwin y creigiau wedi’u llyfnhau a’u crafu. Roedd y rhwystr serth y tywalltasai’r iâ drosto i lawr i Nant Ffrancon, 400 i 500 troedfedd o’r brig i’r gwaelod, yn llawn cromennau crwn o graig. Ger Capel Curig roedd bron bob cromen i’r de o’r dafarn yn cario un neu ragor o flociau onglog mawr o graig a ddygwyd o fannau eraill, y mwyaf tua 26 troedfedd o hyd a 12 o led.[[cite:f30c-darwin-1842]]",
        "Yn is i lawr, ym Methesda, cafodd welyau o bridd 10 i 40 troedfedd o drwch, yn llawn clogfeini a grafwyd yn ddwfn gan yr iâ. Credai i’r til hwn gael ei osod yn haen oleddol dan y môr, wedi’i wthio allan gan y rhewlif mawr a ddaeth i lawr Nant Ffrancon.[[cite:f30c-darwin-1842]]",
        "## Cregyn ar Foel Tryfan",
        "Roedd gan y môr ran yn yr hanes hefyd. Cawsai’r daearegwr Joshua Trimmer gregyn môr toredig dan ugain troedfedd o dywod a graean ar Foel Tryfan, i’r de-ddwyrain o Gaernarfon, a dringodd Darwin y bryn i weld. Saif 1,192 troedfedd uwch y môr, yn frith o glogfeini, a ger y copa cafodd gerrig fflint sialc crwn a darnau bach o wenithfaen gwyn.[[cite:f30c-darwin-1842]]",
        "Felly ceidw cymoedd a dyffrynnoedd Eryri ddyddiau olaf yr iâ o hyd, yr un dadmer a agorodd y tir eto, ymhell islaw ar yr arfordir, i’r helwyr a ddaeth yn ôl i Gymru.",
    ],
)

ADD["place:treffynnon"] = dict(
    en=[
        "## The Badges in the Vault",
        "The chapel that Lady Margaret gave is a book of the families who loved the well. Thomas Pennant describes the spring boiling out of the rock into a many-sided basin under a rich arch, with the story of Gwenffrewi carved on a hanging boss over the fountain. On one stone are cut the profiles of Margaret, mother of Henry VII, and of her husband the earl of Derby. The wolf’s head of the earls of Chester, set in a garter, honours Sir William Stanley, chamberlain of Chester and justiciary of North Wales, and a barrel with a plant growing from it is the punning badge of his wife, Elizabeth Hopton.[[cite:f30c-pen1-well]]",
        "Catherine of Aragon, widow of Prince Arthur, left her pomegranates on the vault, and over the lesser arches are the dragon and the greyhound of the Tudor kings, the dragon of Cadwaladr.[[cite:f30c-pen1-well,f30c-pen1-dragon]] In 1439 Isabel, countess of Warwick, left Saint Gwenffrewi her gown of russet velvet.[[cite:f30c-pen1-well]]",
        "## A Well for Everyone",
        "The well was never allowed to become one man’s property. In a lawsuit over the lordship of Holywell, Lord Chancellor Ellesmere decreed that because there was in the manor ‘a fountain or well of antient and worthy memory’, no one should own it, whatever the words of the grant of the manor, and that it should continue as it always had been.[[cite:f30c-pen1-well]]",
        "The chapel too was cared for. On 8 May 1687 Mary of Modena, queen of James II, wrote from Whitehall to Sir Roger Mostyn, asking him to give possession of ‘y® antient chappell adjoining to St. Winifride’s well’ to Mr Thomas Roberts, so that it might be decently repaired and put to good use.[[cite:f30c-pen1-well]]",
        "## Gwenffrewi’s Road to Gwytherin",
        "The well marks the start of Gwenffrewi’s life of service, and Pennant followed her road inland. When Beuno died, he wrote, she was told to go to Saint Deifer at Bodfari, who sent her to Saint Sadwrn at Henllan, who sent her on to Saint Eleri at Gwytherin. There she found a house of holy women, took the veil, and on the death of the abbess Theonia became its head. She died on 3 November and lay at Gwytherin for five hundred years.[[cite:f30c-pen2-gwytherin]]",
        "In Pennant’s day the church at Gwytherin still showed the box in which her relics had been kept before they went to Shrewsbury. Her own chapel, Capel Gwenfrewi, had stood on the south side of the church, and four rough standing stones still stood on the north side of the churchyard.[[cite:f30c-pen2-gwytherin]] So her road ran from the spring at Treffynnon to the quiet valley of the Elwy, and from there to her shrine at Shrewsbury.",
    ],
    cy=[
        "## Y Bathodynnau yn y Gromen",
        "Mae’r capel a roddodd yr Arglwyddes Margaret yn llyfr o’r teuluoedd a garai’r ffynnon. Disgrifia Thomas Pennant y ffynnon yn berwi o’r graig i fasn amlochrog dan fwa cyfoethog, a hanes Gwenffrewi wedi’i gerfio ar foglyn crog uwchben y llif. Ar un garreg cerfiwyd proffil Margaret, mam Harri VII, a’i gŵr iarll Derby. Mae pen blaidd ieirll Caer, mewn gardas, yn anrhydeddu Syr William Stanley, siambrlen Caer ac ustus Gogledd Cymru, a chasgen â phlanhigyn yn tyfu ohoni yw bathodyn mwyseiriol ei wraig, Elizabeth Hopton.[[cite:f30c-pen1-well]]",
        "Gadawodd Catrin o Aragon, gweddw’r Tywysog Arthur, ei phomgranadau ar y gromen, a dros y bwâu lleiaf mae draig a milgi brenhinoedd y Tuduriaid, draig Cadwaladr.[[cite:f30c-pen1-well,f30c-pen1-dragon]] Yn 1439 gadawodd Isabel, iarlles Warwick, ei gŵn o felfed rhuddgoch i Santes Gwenffrewi.[[cite:f30c-pen1-well]]",
        "## Ffynnon i Bawb",
        "Ni chaniatawyd erioed i’r ffynnon fynd yn eiddo i un dyn. Mewn achos cyfraith am arglwyddiaeth Treffynnon, dyfarnodd yr Arglwydd Ganghellor Ellesmere, am fod yn y faenor ffynnon o goffadwriaeth hen a theilwng, na ddylai neb fod yn berchen arni, beth bynnag geiriau rhodd y faenor, ac y dylai barhau fel y bu erioed.[[cite:f30c-pen1-well]]",
        "Gofalwyd am y capel hefyd. Ar 8 Mai 1687 ysgrifennodd Mari o Fodena, brenhines Iago II, o Whitehall at Syr Roger Mostyn, yn gofyn iddo roi meddiant ‘y® antient chappell adjoining to St. Winifride’s well’ i Mr Thomas Roberts, er mwyn ei atgyweirio’n weddus a’i roi at ddefnydd da.[[cite:f30c-pen1-well]]",
        "## Ffordd Gwenffrewi i Wytherin",
        "Mae’r ffynnon yn nodi dechrau oes wasanaeth Gwenffrewi, a dilynodd Pennant ei ffordd tua’r tir. Pan fu farw Beuno, ysgrifennodd, dywedwyd wrthi am fynd at Sant Deifer ym Modfari, a’i hanfonodd at Sant Sadwrn yn Henllan, a’i hanfonodd yntau ymlaen at Sant Eleri yng Ngwytherin. Yno cafodd dŷ o wragedd sanctaidd, cymerodd y wisg, ac ar farw’r abades Theonia daeth yn ben arno. Bu farw ar 3 Tachwedd a gorwedd yng Ngwytherin bum can mlynedd.[[cite:f30c-pen2-gwytherin]]",
        "Yn nyddiau Pennant dangosai eglwys Gwytherin o hyd y blwch y cedwid ei chreiriau ynddo cyn iddynt fynd i’r Amwythig. Safasai ei chapel ei hun, Capel Gwenfrewi, ar ochr ddeheuol yr eglwys, ac roedd pedair carreg arw unionsyth yn dal i sefyll ar ochr ogleddol y fynwent.[[cite:f30c-pen2-gwytherin]] Felly rhedai ei ffordd o’r ffynnon yn Nhreffynnon hyd ddyffryn tawel Elwy, ac oddi yno i’w chysegrfa yn yr Amwythig.",
    ],
)

ADD["person:robert-owen"] = dict(
    en=[
        "## A Boyhood in Newtown",
        "The reformer of New Lanark never forgot the little town where he began. In his own Life, written near the end of his days, Owen remembered Newtown as a very small market town of no more than a thousand people, ‘a neat, clean, beautifully situated country village’, with no manufactures but a very few flannel looms and a wooden bridge over the Severn.[[cite:f30c-owen-newtown]]",
        "His first school was held in rooms of the mansion of Newtown Hall. By the age of seven he could read fluently, write a clear hand and do the first four rules of arithmetic, and the master made him his assistant, so that he was teaching others while still a boy. The libraries of the clergyman, the physician and the lawyer were opened to him, and he read Robinson Crusoe, Pilgrim’s Progress, Paradise Lost, Cook’s voyages and the lives of philosophers and great men, generally finishing a volume a day.[[cite:f30c-owen-newtown]]",
        "## The Best Runner in the School",
        "He was no bookworm only. Owen remembered that he was the best runner and leaper in the school, at both height and distance, that he played marbles, handball and football, went to the dancing school, and learned the clarinet, so that his ‘God Save the King’ was heard all over the town.[[cite:f30c-owen-newtown]]",
        "He loved to tease his friends in England and Scotland by asking them to spell, or to say, the name of the next parish, Llanllwchaiarn. In the school holidays he went out to his farming relations not far from Newtown, among them the Turners of Penarth and the Goodwins of the Court.[[cite:f30c-owen-newtown]]",
        "## A Friend for Life",
        "One friendship of those years shaped the rest of his life. A young student, James Donne, came to Newtown in his vacation, and the two walked the woods, lanes and hills together. Those rambles, Owen wrote, awakened in him a pleasure in nature that grew with every year.[[cite:f30c-owen-newtown]]",
        "The friendship lasted until Donne’s death. As Dr Donne of Oswestry, he wrote to Owen after the great London meetings of 1817 to say that he had traced his pedigree, and found that he came of the Princes of North Wales.[[cite:f30c-owen-newtown]] The saddler’s son who changed the factories of the world was, by his friend’s reckoning, of the blood of the princes, and he came home to Newtown to rest.",
    ],
    cy=[
        "## Bachgendod yn y Drenewydd",
        "Nid anghofiodd diwygiwr New Lanark byth y dref fach lle dechreuodd. Yn ei Fuchedd ei hun, a ysgrifennodd tua diwedd ei oes, cofiai Owen y Drenewydd fel tref farchnad fach iawn heb fwy na mil o bobl, pentref gwledig twt, glân a hardd ei leoliad, heb ddiwydiant ond ychydig iawn o wyddiau gwlanen a phont bren dros Hafren.[[cite:f30c-owen-newtown]]",
        "Cynhelid ei ysgol gyntaf mewn ystafelloedd ym mhlasty Neuadd y Drenewydd. Erbyn saith oed gallai ddarllen yn rhugl, ysgrifennu llaw eglur a gwneud pedair rheol gyntaf rhifyddeg, a gwnaeth yr athro ef yn gynorthwywr iddo, fel ei fod yn dysgu eraill ac yntau’n fachgen. Agorwyd llyfrgelloedd y clerigwr, y meddyg a’r cyfreithiwr iddo, a darllenodd Robinson Crusoe, Pilgrim’s Progress, Paradise Lost, mordeithiau Cook a bucheddau athronwyr a gwŷr mawr, gan orffen cyfrol y dydd gan amlaf.[[cite:f30c-owen-newtown]]",
        "## Rhedwr Gorau’r Ysgol",
        "Nid llyfrbryf yn unig mohono. Cofiai Owen mai ef oedd rhedwr a neidiwr gorau’r ysgol, o ran uchder a phellter, ei fod yn chwarae marblis, pêl law a phêl droed, yn mynd i’r ysgol ddawns, ac yn dysgu’r clarinét, fel y clywid ei ‘God Save the King’ dros y dref i gyd.[[cite:f30c-owen-newtown]]",
        "Hoffai bryfocio’i gyfeillion yn Lloegr a’r Alban drwy ofyn iddynt sillafu, neu ddweud, enw’r plwyf nesaf, Llanllwchaearn. Yng ngwyliau’r ysgol âi allan at ei berthnasau o ffermwyr heb fod ymhell o’r Drenewydd, yn eu plith Turneriaid Penarth a Goodwiniaid y Cwrt.[[cite:f30c-owen-newtown]]",
        "## Cyfaill am Oes",
        "Lluniodd un cyfeillgarwch o’r blynyddoedd hynny weddill ei fywyd. Daeth myfyriwr ifanc, James Donne, i’r Drenewydd yn ei wyliau, a cherddodd y ddau’r coedydd, y lonydd a’r bryniau gyda’i gilydd. Deffrôdd y crwydro hwnnw, ysgrifennodd Owen, bleser mewn natur a dyfodd gyda phob blwyddyn.[[cite:f30c-owen-newtown]]",
        "Parhaodd y cyfeillgarwch hyd farw Donne. Fel Dr Donne o Groesoswallt, ysgrifennodd at Owen wedi cyfarfodydd mawr Llundain yn 1817 i ddweud iddo olrhain ei ach, a chael ei fod yn disgyn o Dywysogion Gogledd Cymru.[[cite:f30c-owen-newtown]] Roedd mab y cyfrwywr a newidiodd ffatrïoedd y byd, yn ôl cyfrif ei gyfaill, o waed y tywysogion, a daeth adref i’r Drenewydd i orffwys.",
    ],
)

ADD["event:The synod at Llanddewi Brefi"] = dict(
    en=[
        "## Fetching Dewi",
        "The Lives tell that Dewi did not come to Brefi at first. Baring-Gould and Fisher retell how the synod was called by Dyfrig, and how, when no agreement could be reached, Paulinus, who had taught Dewi, advised that he be sent for. Dyfrig and Deiniol went themselves to bring him. He found the gathering at the old Roman station near by, a poor place for so many, and on his advice it moved a little way to Llanddewi Brefi, where there was a mound from which the speakers could be heard.[[cite:f30c-lbs-brefi]]",
        "In their view the synod was called to set down canons of discipline for clergy and people, and canons said to be of these synods are kept in a manuscript in the Bibliothèque Nationale in Paris, printed by Haddan and Stubbs. A second council, the Synod of Victory, is dated 569 in the Annales Cambriae, and they placed the meeting at Brefi before the Yellow Plague, about 544 or 545.[[cite:f30c-lbs-brefi]]",
        "## The Poets Remember Brefi",
        "The poets of Wales made the synod a gathering of all the saints. Gwynfardd Brycheiniog, early in the thirteenth century, sang that there were present ‘Saints of Anjou and Armorica, of England and the North, of Manaw, and Powys, and Ireland, of Anglesey and Gwynedd, of Domnonia and Kent, of Brycheiniog and Maelienydd’.[[cite:f30c-lbs-brefi]]",
        "Iolo Goch, the poet of Owain Glyndŵr, and Ieuan ap Rhydderch ab Ieuan Llwyd both tell of 147,000 people at the synod, and a late medieval poem opens with the line ‘Pan oedd Saint Senedd Brefi / Yn ol gwiw bregeth Dewi’.[[cite:f30c-lbs-brefi]]",
        "## Dewi Brefi in the Laws",
        "Brefi even entered the law books of Wales. In the Law of Hywel as it was kept in Dyfed, chapters and sections end with prayers to the patron of the south-west: ‘Dewi Brefi!’, ‘Dewi Brefi yn ganhorthwy!’, Dewi of Brefi be aiding, and ‘Dewi Brefi o’r Bryn Gwyn!’, Dewi of Brefi of the White Hill. Later legal triads end ‘Dewi Brefi, ora, ora’, and these calls are found only in the law of Dyfed.[[cite:f30c-lbs-brefi]]",
        "The White Hill of the laws is the mound where Dewi stood to speak, and so the meeting at Brefi lived on in the chronicles, in the poems and in the law, as the day Wales remembered its patron above all.",
    ],
    cy=[
        "## Cyrchu Dewi",
        "Dywed y Bucheddau na ddaeth Dewi i Frefi ar y dechrau. Adrodda Baring-Gould a Fisher sut y galwyd y synod gan Ddyfrig, a sut, pan na ellid cytuno, y cynghorodd Peulin, athro Dewi, anfon amdano. Aeth Dyfrig a Deiniol eu hunain i’w gyrchu. Cafodd y cynulliad yn yr hen orsaf Rufeinig gerllaw, lle gwael i gynifer, ac ar ei gyngor symudodd ychydig i Landdewi Brefi, lle roedd twmpath y gellid clywed y siaradwyr oddi arno.[[cite:f30c-lbs-brefi]]",
        "Yn eu barn hwy galwyd y synod i osod canonau disgyblaeth i’r clerigwyr a’r bobl, a chedwir canonau y dywedir eu bod o’r synodau hyn mewn llawysgrif yn y Bibliothèque Nationale ym Mharis, a argraffwyd gan Haddan a Stubbs. Dyddir ail gyngor, Synod y Fuddugoliaeth, i 569 yn Annales Cambriae, a gosodasant y cyfarfod ym Mrefi cyn y Fad Felen, tua 544 neu 545.[[cite:f30c-lbs-brefi]]",
        "## Y Beirdd yn Cofio Brefi",
        "Gwnaeth beirdd Cymru’r synod yn gynulliad o’r holl saint. Canodd Gwynfardd Brycheiniog, yn gynnar yn y drydedd ganrif ar ddeg, fod yn bresennol saint Anjou ac Armorica, Lloegr a’r Gogledd, Manaw, Powys ac Iwerddon, Môn a Gwynedd, Dumnonia a Chaint, Brycheiniog a Maelienydd.[[cite:f30c-lbs-brefi]]",
        "Sonia Iolo Goch, bardd Owain Glyndŵr, ac Ieuan ap Rhydderch ab Ieuan Llwyd ill dau am 147,000 o bobl yn y synod, a dechreua cerdd o ddiwedd yr Oesoedd Canol â’r llinell ‘Pan oedd Saint Senedd Brefi / Yn ol gwiw bregeth Dewi’.[[cite:f30c-lbs-brefi]]",
        "## Dewi Brefi yn y Cyfreithiau",
        "Aeth Brefi hyd yn oed i lyfrau cyfraith Cymru. Yng Nghyfraith Hywel fel y cedwid hi yn Nyfed, terfyna penodau ac adrannau â gweddïau ar nawddsant y de-orllewin: ‘Dewi Brefi!’, ‘Dewi Brefi yn ganhorthwy!’ a ‘Dewi Brefi o’r Bryn Gwyn!’. Terfyna trioedd cyfreithiol diweddarach ‘Dewi Brefi, ora, ora’, ac yng nghyfraith Dyfed yn unig y ceir y galwadau hyn.[[cite:f30c-lbs-brefi]]",
        "Y Bryn Gwyn yn y cyfreithiau yw’r twmpath lle safodd Dewi i siarad, ac felly bu’r cyfarfod ym Mrefi fyw yn y croniclau, yn y cerddi ac yn y gyfraith, fel y dydd y cofiai Cymru ei nawddsant uwchlaw pob dydd arall.",
    ],
)

ADD["event:Robert Owen at New Lanark"] = dict(
    en=[
        "## Partners Who Shared His Aim",
        "To carry out his plans, Owen needed partners who would put people before profit. He printed a pamphlet for private circulation, setting out how he meant to run New Lanark so as to improve the condition of the people as well as pay a fair return, and he found men who agreed with him: John Walker of Arno’s Grove, the philosopher Jeremy Bentham, Joseph Foster of Bromley, William Allen of Plough Court, Joseph Fox, and Michael Gibbs, later Lord Mayor of London. All were ready to join him if the mills could be bought at a fair price, men who would not ask ‘too much labour for too little wages’.[[cite:f30c-owen-lanark]]",
        "## The First Infant School",
        "With them behind him he opened what he called the first rational infant school. For its master he chose James Buchanan, a hand-loom weaver of the village who loved children and whose patience with them was inexhaustible, and to help him Molly Young, a young woman of about seventeen from the mills.[[cite:f30c-owen-lanark]]",
        "His first rule to them was that they must never beat a child, nor threaten one, nor use a harsh word, but always speak with a pleasant face and a kind voice. The children, from one to six years old, were to do all they could to make their playfellows happy, and the older ones were to look after the younger.[[cite:f30c-owen-lanark]]",
        "## Learning Without Books",
        "The little ones were not troubled with books. They learned about the common things around them by talking, whenever their curiosity was stirred. Their playroom and their schoolroom were each sixteen feet by twenty and sixteen feet high, hung with paintings, mostly of animals, and with maps, and filled with things brought in from the gardens, fields and woods. Even the four-year-olds wanted to understand the great maps of the world on the walls.[[cite:f30c-owen-lanark]]",
        "The school became famous. Lord Brougham, the Marquis of Lansdowne, the bankers John Smith and Benjamin Smith, and Henry Hase of the Bank of England, who had visited New Lanark, set up an infant school in London and asked Owen for James Buchanan as its master, and he gave him gladly. A boy who had come up through the New Lanark schools took his place.[[cite:f30c-owen-lanark]] So the idea that the Newtown saddler’s son had tried out by the Clyde spread, within his own lifetime, to the capital and beyond.",
    ],
    cy=[
        "## Partneriaid a Rannai ei Nod",
        "I gyflawni ei gynlluniau, roedd angen partneriaid ar Owen a roddai bobl o flaen elw. Argraffodd bamffled i’w ddosbarthu’n breifat, yn egluro sut y bwriadai redeg New Lanark er mwyn gwella cyflwr y bobl yn ogystal â thalu elw teg, a chafodd wŷr a gytunai ag ef: John Walker o Arno’s Grove, yr athronydd Jeremy Bentham, Joseph Foster o Bromley, William Allen o Plough Court, Joseph Fox, a Michael Gibbs, Arglwydd Faer Llundain wedyn. Roedd pob un yn barod i ymuno ag ef pe gellid prynu’r melinau am bris teg, gwŷr na fynnent ormod o lafur am rhy ychydig o gyflog.[[cite:f30c-owen-lanark]]",
        "## Yr Ysgol Fabanod Gyntaf",
        "Gyda hwy’n gefn iddo agorodd yr hyn a alwai’n ysgol fabanod resymol gyntaf. Yn athro dewisodd James Buchanan, gwehydd gwŷdd llaw o’r pentref a garai blant ac yr oedd ei amynedd â hwy’n ddihysbydd, ac i’w helpu Molly Young, merch ifanc tua dwy ar bymtheg oed o’r melinau.[[cite:f30c-owen-lanark]]",
        "Ei reol gyntaf iddynt oedd na chaent fyth guro plentyn, na bygwth un, na defnyddio gair cas, ond siarad bob amser ag wyneb siriol a llais caredig. Roedd y plant, o flwydd i chwech oed, i wneud popeth a allent i wneud eu cyd-chwaraewyr yn hapus, a’r hynaf i ofalu am yr ieuengaf.[[cite:f30c-owen-lanark]]",
        "## Dysgu Heb Lyfrau",
        "Ni flinid y rhai bach â llyfrau. Dysgent am y pethau cyffredin o’u cwmpas drwy sgwrsio, pryd bynnag y cyffroid eu chwilfrydedd. Roedd eu hystafell chwarae a’u hysgoldy bob un yn un droedfedd ar bymtheg wrth ugain ac un ar bymtheg o uchder, a lluniau arnynt, o anifeiliaid gan mwyaf, a mapiau, a’u llenwi â phethau a ddygwyd o’r gerddi, y caeau a’r coedydd. Roedd hyd yn oed y plant pedair oed am ddeall mapiau mawr y byd ar y muriau.[[cite:f30c-owen-lanark]]",
        "Daeth yr ysgol yn enwog. Sefydlodd yr Arglwydd Brougham, Ardalydd Lansdowne, y bancwyr John Smith a Benjamin Smith, a Henry Hase o Fanc Lloegr, a fuasai’n ymweld â New Lanark, ysgol fabanod yn Llundain a gofyn i Owen am James Buchanan yn athro iddi, a rhoddodd ef yn llawen. Cymerodd bachgen a ddaethai drwy ysgolion New Lanark ei le.[[cite:f30c-owen-lanark]] Felly lledodd y syniad a brofodd mab cyfrwywr y Drenewydd ar lan Clyde, o fewn ei oes ei hun, i’r brifddinas a thu hwnt.",
    ],
)

ADD["person:elisedd"] = dict(
    en=[
        "## The Land of Iâl",
        "The kingdom Elisedd fought for was hemmed in on its eastern side. J. E. Lloyd shows that in these years much of what was later counted Powys was in English hands: the line of Offa’s Dyke ran through Tegeingl and Maelor and left the Welsh little in those parts but moor and mountain.[[cite:f30c-ll1-powys]]",
        "The old home of the kings of Powys here was the commote of Iâl, a long strip of upland that took in the western part of the valley of the Alun and ran down to the Dee where it winds through the gorges of Llangollen, guarded by the hillfort named after Brân.[[cite:f30c-ll1-powys]] Thomas Pennant was told that one of the homes of Concenn and Eliseg was in this country. The township beside the pillar, Eglwyseg, takes its name from Eliseg, and so do the great tiers of limestone called Glisseg, and he thought the prince’s dwelling there was probably Dinas Brân, at the head of the vale.[[cite:f30c-pen2-eliseg]]",
        "## Cyngen’s Long Reign",
        "Elisedd’s great-grandson, who raised the pillar, had hard years of his own. In 822 the English overran Powys, but Lloyd calls it only a passing setback, for Cyngen still held Iâl and speaks on his stone of the whole realm of Powys as his.[[cite:f30c-ll1-powys]]",
        "After a long reign he went on pilgrimage to Rome, and the Chronicle of the Princes records that in 854 ‘Cyngen, king of Powys, died in Rome’.[[cite:f30c-ll1-powys,b3b-brut-cyngen]] He was the last king of Powys of the line of Cadell, and after him the kingdom passed to Rhodri Mawr.[[cite:f30c-ll1-powys]]",
        "## The Stone and Its Mound",
        "Pennant measured what was left of the pillar. Whole, it was said to have stood twelve feet high; in his day it was six feet eight inches, with eighteen inches of its capital left, and it had stood in a square base, still lying on the mound, five feet three inches broad. Not long before his visit the mound had been opened, and bones had been found laid between flat stones.[[cite:f30c-pen2-eliseg]]",
        "By Lloyd’s day hardly a word of the inscription could be read, and it was known only from Edward Lhuyd’s copy. The scholar Romilly Allen pointed out that in its shape the cross belongs to a well-known Mercian type.[[cite:f30c-ll1-powys]] So the memorial of the king who won Powys back from the English was carved in the fashion of its neighbours, and it still stands in Elisedd’s own valley.",
    ],
    cy=[
        "## Gwlad Iâl",
        "Roedd y deyrnas yr ymladdodd Elisedd drosti wedi’i chau i mewn ar ei hochr ddwyreiniol. Dengys J. E. Lloyd fod llawer o’r hyn a gyfrifid wedyn yn Bowys yn nwylo’r Saeson yn y blynyddoedd hyn: rhedai llinell Clawdd Offa drwy Degeingl a Maelor a gadael i’r Cymry ond ychydig yn y parthau hynny heblaw rhos a mynydd.[[cite:f30c-ll1-powys]]",
        "Hen gartref brenhinoedd Powys yma oedd cwmwd Iâl, llain hir o ucheldir a gynhwysai ran orllewinol dyffryn Alun ac a redai i lawr at Ddyfrdwy lle mae’n ymdroelli drwy geunentydd Llangollen, a warchodid gan y gaer a enwyd ar ôl Brân.[[cite:f30c-ll1-powys]] Clywodd Thomas Pennant fod un o gartrefi Concenn ac Eliseg yn y wlad hon. Mae’r drefgordd wrth y golofn, Eglwyseg, yn cymryd ei henw o Eliseg, a’r un modd y rhesi mawr o galchfaen a elwir Glisseg, a chredai mai Dinas Brân, ym mhen y dyffryn, oedd cartref y tywysog yno yn ôl pob tebyg.[[cite:f30c-pen2-eliseg]]",
        "## Teyrnasiad Hir Cyngen",
        "Cafodd gor-ŵyr Elisedd, a gododd y golofn, flynyddoedd caled ei hun. Yn 822 goresgynnodd y Saeson Bowys, ond geilw Lloyd hynny’n rhwystr dros dro yn unig, oherwydd daliai Cyngen Iâl o hyd a sonia ar ei garreg am holl deyrnas Powys fel ei eiddo.[[cite:f30c-ll1-powys]]",
        "Wedi teyrnasiad hir aeth ar bererindod i Rufain, a chofnoda Brut y Tywysogion yn 854 OC fod Cyngen, brenin Powys, wedi marw yn Rhufain.[[cite:f30c-ll1-powys,b3b-brut-cyngen]] Ef oedd brenin olaf Powys o linach Cadell, ac wedi ei ddydd ef aeth y deyrnas i Rodri Mawr.[[cite:f30c-ll1-powys]]",
        "## Y Garreg a’i Thwmpath",
        "Mesurodd Pennant yr hyn oedd ar ôl o’r golofn. Yn gyfan, dywedid ei bod yn ddeuddeg troedfedd o uchder; yn ei ddydd ef roedd yn chwe throedfedd ac wyth modfedd, a deunaw modfedd o’i phen ar ôl, a safasai mewn bôn sgwâr, yn dal i orwedd ar y twmpath, pum troedfedd a thair modfedd o led. Ychydig cyn ei ymweliad agorwyd y twmpath, a chafwyd esgyrn wedi’u gosod rhwng cerrig gwastad.[[cite:f30c-pen2-eliseg]]",
        "Erbyn dydd Lloyd prin y gellid darllen gair o’r arysgrif, a dim ond o gopi Edward Lhuyd yr adwaenid hi. Dangosodd yr ysgolhaig Romilly Allen fod y groes o ran ei ffurf yn perthyn i fath Mersiaidd adnabyddus.[[cite:f30c-ll1-powys]] Felly cerfiwyd cofeb y brenin a enillodd Bowys yn ôl oddi ar y Saeson yn null ei chymdogion, ac mae’n dal i sefyll yng nghwm Elisedd ei hun.",
    ],
)

ADD["place:vallecrucis"] = dict(
    en=[
        "## Gifts of the Bishops",
        "An abbey that fed the poets so well needed a firm living, and Thomas Pennant traced where it came from. Reyner, bishop of St Asaph, who died in 1224, gave the monks half the tithes of Wrexham, and his successor, Bishop Abraham, gave the other half in 1227. The next bishop, Hywel ab Ednyfed, gave them the church of Llangollen.[[cite:f30c-pen2-valle]]",
        "The monks also held the patronage of Wrexham, Rhiwabon, Chirk, Llansantffraid and Llandegla. When Bishop Anian of St Asaph questioned their right, the case went before the pope’s delegates, and in place of Llandegla the abbey was given a third of the tithes of Bryneglwys.[[cite:f30c-pen2-valle]]",
        "## Granges, Cows and a Fishery",
        "In 1291 the abbot had near the monastery a grange of three ploughlands and a mill, with other granges let out, the dairy farm of Nant and thirty cows, the whole valued at £14 14s 8d. By the time the abbey was closed its income had grown to £188 a year by Dugdale’s count, or £214 3s 5d by Speed’s, and the last abbot, John Herne, was given a pension of £23.[[cite:f30c-pen2-valle]]",
        "The freemen of Llangollen granted the monks a fishery in the Dee near their town, and having no seal of their own they used the seal of Madog, the founder of the abbey, who confirmed the gift in 1234.[[cite:f30c-pen2-valle]]",
        "## The Church Pennant Saw",
        "Pennant found the church built in the form of a cross, its oldest part the east end with its long narrow pointed windows. The great west window was divided by stone tracery, with an elegant round window above, and over it the words ‘AD. ADAM. DMS. Fecit hoc opus. Pace beata quiescat. Amen.’[[cite:f30c-pen2-valle]]",
        "Inside, the capitals of the pillars were finished with fine carved leaves, and the lower part of the abbey was vaulted over rows of low pillars. After the monks left, the abbey stayed with the Crown until James I granted it to Edward Wotton.[[cite:f30c-pen2-valle]] The stones Pennant drew are the same that stand in the valley of the cross today, a mile above the river at Llangollen.",
    ],
    cy=[
        "## Rhoddion yr Esgobion",
        "Roedd angen bywoliaeth gadarn ar abaty a borthai’r beirdd mor dda, ac olrheiniodd Thomas Pennant o ble y daeth. Rhoddodd Reyner, esgob Llanelwy, a fu farw yn 1224, hanner degwm Wrecsam i’r mynaich, a rhoddodd ei olynydd, yr Esgob Abraham, yr hanner arall yn 1227. Rhoddodd yr esgob nesaf, Hywel ab Ednyfed, eglwys Llangollen iddynt.[[cite:f30c-pen2-valle]]",
        "Daliai’r mynaich hefyd nawddogaeth Wrecsam, Rhiwabon, y Waun, Llansanffraid a Llandegla. Pan holodd yr Esgob Anian o Lanelwy eu hawl, aeth yr achos gerbron cynrychiolwyr y pab, ac yn lle Llandegla rhoddwyd i’r abaty draean degwm Bryneglwys.[[cite:f30c-pen2-valle]]",
        "## Maenorau, Gwartheg a Physgodfa",
        "Yn 1291 roedd gan yr abad ger y fynachlog faenor o dri aradr o dir a melin, gyda maenorau eraill ar osod, fferm laeth Nant a deg ar hugain o wartheg, y cyfan gwerth £14 14s 8c. Erbyn cau’r abaty roedd ei incwm wedi tyfu i £188 y flwyddyn yn ôl cyfrif Dugdale, neu £214 3s 5c yn ôl Speed, a chafodd yr abad olaf, John Herne, bensiwn o £23.[[cite:f30c-pen2-valle]]",
        "Rhoddodd rhyddfreinwyr Llangollen bysgodfa yn Nyfrdwy ger eu tref i’r mynaich, a chan nad oedd ganddynt sêl eu hunain defnyddiasant sêl Madog, sylfaenydd yr abaty, a gadarnhaodd y rhodd yn 1234.[[cite:f30c-pen2-valle]]",
        "## Yr Eglwys a Welodd Pennant",
        "Cafodd Pennant yr eglwys wedi’i chodi ar ffurf croes, a’i rhan hynaf oedd y pen dwyreiniol â’i ffenestri hir cul pigfain. Rhennid y ffenestr orllewinol fawr gan rwyllwaith carreg, a ffenestr gron gain uwchben, a throsti’r geiriau ‘AD. ADAM. DMS. Fecit hoc opus. Pace beata quiescat. Amen.’[[cite:f30c-pen2-valle]]",
        "Y tu mewn, gorffennwyd pennau’r pileri â dail cerfiedig cain, a chromennwyd rhan isaf yr abaty dros resi o bileri isel. Wedi i’r mynaich adael, arhosodd yr abaty gyda’r Goron nes i Iago I ei roi i Edward Wotton.[[cite:f30c-pen2-valle]] Y meini a luniodd Pennant yw’r un rhai sy’n sefyll yng nghwm y groes heddiw, filltir uwchlaw’r afon yn Llangollen.",
    ],
)

ADD["event:The Bretons at the Gorsedd"] = dict(
    en=[
        "## Carnhuanawc and the Breton Scriptures",
        "The welcome of 1899 grew from a friendship that a Welsh priest had begun seventy years before. Thomas Price, Carnhuanawc, vicar of Cwm-du in Brecknock, did more than anyone, the Dictionary of Welsh Biography says, to make the Cymry and the Bretons aware of their old kinship. He learned Breton, and from 1819 he urged the Bible Society to publish the Scriptures in that language. He went through Le Gonidec’s Breton translation, and in 1829 he crossed to France with Dr John Davies’s dictionary to help finish it.[[cite:pi-carn-dwb]]",
        "## The Cymreigyddion of Abergavenny",
        "The bond was kept at Abergavenny. When the Welsh society of the town, Cymreigyddion y Fenni, was founded in 1833, Carnhuanawc’s name stood first among its members. Lady Llanover and her husband Sir Benjamin Hall held a series of ten eisteddfodau there, so popular that a special hall was built for them, and they made the triple harp, the national instrument, a prize in itself: instead of money its players won new harps.[[cite:td2611n-mw-aberg,pi-carn-dwb]]",
        "Carnhuanawc’s eloquent speeches were a highlight of the eisteddfodau of his day, and he won prizes for essays at Welshpool in 1824, at Liverpool in 1840, and at Abergavenny itself in 1845 and 1848. It was among friends like these that the Bretons who came to Abergavenny in 1838 found Wales waiting for them.[[cite:pi-carn-dwb]]",
        "## Guests at Llanover",
        "Lady Llanover’s new house, Llys Llanover, became a meeting place for scholars from many lands. Among its guests were La Villemarqué and Carnhuanawc himself, with Lady Charlotte Guest, the translator of the Mabinogion, Maria Jane Williams, the collector of the old airs of Gwent and Morgannwg, and the scholars Tegid and ab Ithel.[[cite:t10t4b-dwb-llanover]]",
        "The welcome passed to the next generation. Her daughter Augusta, who married Arthur Jones of Llanarth and whose family took the name Herbert, was known as Gwenynen Gwent the Second, and she welcomed the Breton poets in the 1890s.[[cite:t10t4b-dwb-llanover]] So when the Bretons of 1899 were received at Llanover, they came to a house that had been opening its doors to Brittany since the days of Carnhuanawc.",
    ],
    cy=[
        "## Carnhuanawc a’r Ysgrythurau Llydaweg",
        "Tyfodd croeso 1899 o gyfeillgarwch a ddechreuodd offeiriad o Gymro saith deg mlynedd ynghynt. Gwnaeth Thomas Price, Carnhuanawc, ficer Cwm-du ym Mrycheiniog, fwy na neb, medd y Bywgraffiadur, i wneud y Cymry a’r Llydawyr yn ymwybodol o’u hen berthynas. Dysgodd Lydaweg, ac o 1819 anogodd y Feibl Gymdeithas i gyhoeddi’r Ysgrythurau yn yr iaith honno. Aeth drwy gyfieithiad Llydaweg Le Gonidec, ac yn 1829 croesodd i Ffrainc gyda geiriadur Dr John Davies i helpu ei orffen.[[cite:pi-carn-dwb]]",
        "## Cymreigyddion y Fenni",
        "Cadwyd y cwlwm yn y Fenni. Pan sefydlwyd cymdeithas Gymreig y dref, Cymreigyddion y Fenni, yn 1833, enw Carnhuanawc oedd y cyntaf ymhlith ei haelodau. Cynhaliodd Arglwyddes Llanofer a’i gŵr Syr Benjamin Hall gyfres o ddeg eisteddfod yno, mor boblogaidd nes codi neuadd arbennig ar eu cyfer, a gwnaethant y delyn deires, yr offeryn cenedlaethol, yn wobr ynddi’i hun: yn lle arian enillai ei chwaraewyr delynau newydd.[[cite:td2611n-mw-aberg,pi-carn-dwb]]",
        "Areithiau huawdl Carnhuanawc oedd uchafbwynt eisteddfodau ei ddydd, ac enillodd wobrau am draethodau yn y Trallwng yn 1824, yn Lerpwl yn 1840, ac yn y Fenni ei hun yn 1845 a 1848. Ymhlith cyfeillion fel y rhain y cafodd y Llydawyr a ddaeth i’r Fenni yn 1838 Gymru’n eu disgwyl.[[cite:pi-carn-dwb]]",
        "## Gwesteion yn Llanofer",
        "Daeth tŷ newydd Arglwyddes Llanofer, Llys Llanofer, yn fan cyfarfod i ysgolheigion o lawer gwlad. Ymhlith ei westeion roedd La Villemarqué a Charnhuanawc ei hun, gydag Arglwyddes Charlotte Guest, cyfieithydd y Mabinogion, Maria Jane Williams, casglydd hen alawon Gwent a Morgannwg, a’r ysgolheigion Tegid ac ab Ithel.[[cite:t10t4b-dwb-llanover]]",
        "Trosglwyddwyd y croeso i’r genhedlaeth nesaf. Adwaenid ei merch Augusta, a briododd Arthur Jones o Lanarth ac y cymerodd ei theulu’r enw Herbert, fel Gwenynen Gwent yr Ail, a chroesawodd hi feirdd Llydaw yn y 1890au.[[cite:t10t4b-dwb-llanover]] Felly pan dderbyniwyd Llydawyr 1899 yn Llanofer, daethant i dŷ a fu’n agor ei ddrysau i Lydaw er dyddiau Carnhuanawc.",
    ],
)

ADD["person:carannog"] = dict(
    en=[
        "## The Second Life",
        "The Latin Life that tells of Arthur and the dragon is not the only one. A. W. Wade-Evans edited two short Lives of Carannog. The second knows nothing of Ireland, but tells how he refused to follow his father Ceredig as king, and withdrew to a place called Gweryd Carannog. Later he moved to another place near by, where, the writer says, there is a church ‘today’, and there the Life breaks off; the rest seems to have been lost.[[cite:f30c-wcd-carannog]]",
        "The pedigrees do not quite agree about him. The tract called Progenies Keredic makes him a son of Ceredig, but Bonedd y Saint, the Descent of the Saints, makes him the son of Corun son of Ceredig.[[cite:f30c-wcd-carannog]]",
        "## Cairnech of the Irish",
        "In Ireland he was remembered under his Irish name. Peter Bartrum thought he must be the Carantot named in the old list of the mothers of the Irish saints as a son of Darerca, sister of Patrick, and so a Briton, and this Carantot is in turn said to be Cairnech of Tuilen, now Dulane near Kells in Meath. John Colgan wrote that ‘Cairnech, the Briton, lies in Inisbaithen in Leinster’.[[cite:f30c-wcd-carannog]]",
        "The Félire of Oengus, the Irish calendar of the saints, names under 16 May ‘Cairnech the mighty’, and a note beside it adds, ‘Cairnech of Tulen near Kells and of the Britons of Cornwall was he.’ He is even said to have worked with Patrick and Benignus in setting down the Senchus Mór, the great book of Irish law. Wade-Evans did not doubt that Carannog followed Patrick to Ireland, G. H. Doble thought he may well have gone there, and Nora Chadwick held that Cairnech was joined with Carannog at an early date.[[cite:f30c-wcd-carannog]]",
        "## His Name at Home",
        "In Ceredigion his church is Llangrannog, and his name is kept in other places near by. There was once a chapel at St Dogmaels called Capel Crannog.[[cite:f30c-wcd-carannog]]",
        "The Welsh calendars set down his day as 15, 16 or 17 May, but 16 May is the day kept in Wales, Ireland, Cornwall and Brittany alike.[[cite:f30c-wcd-carannog]] So the prince who would not be king is honoured on the same spring day in four lands, from his cave above the sea in Ceredigion to the fields of Meath.",
    ],
    cy=[
        "## Yr Ail Fuchedd",
        "Nid y Fuchedd Ladin sy’n sôn am Arthur a’r ddraig yw’r unig un. Golygodd A. W. Wade-Evans ddwy Fuchedd fer i Garannog. Ni ŵyr yr ail ddim am Iwerddon, ond dywed sut y gwrthododd ddilyn ei dad Ceredig yn frenin, a chilio i le a elwid Gweryd Carannog. Yn ddiweddarach symudodd i le arall gerllaw, lle, medd yr awdur, y mae eglwys ‘heddiw’, ac yno y torrir y Fuchedd; ymddengys i’r gweddill fynd ar goll.[[cite:f30c-wcd-carannog]]",
        "Nid yw’r achau’n hollol gytûn amdano. Gwna’r traethawd a elwir Progenies Keredic ef yn fab i Geredig, ond gwna Bonedd y Saint ef yn fab i Gorun fab Ceredig.[[cite:f30c-wcd-carannog]]",
        "## Cairnech y Gwyddelod",
        "Yn Iwerddon cofid ef dan ei enw Gwyddeleg. Credai Peter Bartrum mai ef yw’r Carantot a enwir yn yr hen restr o famau saint Iwerddon yn fab i Darerca, chwaer Padrig, ac felly’n Frython, a dywedir yn ei dro mai’r Carantot hwn yw Cairnech o Tuilen, Dulane heddiw ger Kells ym Meath. Ysgrifennodd John Colgan fod Cairnech y Brython yn gorwedd yn Inisbaithen yn Leinster.[[cite:f30c-wcd-carannog]]",
        "Enwa Félire Oengus, calendr saint Iwerddon, dan 16 Mai ‘Cairnech y nerthol’, ac ychwanega nodyn wrth ei ochr mai Cairnech o Tulen ger Kells ac o Frythoniaid Cernyw ydoedd. Dywedir hyd yn oed iddo weithio gyda Phadrig a Benignus i osod ar glawr y Senchus Mór, llyfr mawr cyfraith Iwerddon. Nid amheuai Wade-Evans i Garannog ddilyn Padrig i Iwerddon, credai G. H. Doble y gallai’n hawdd fod wedi mynd yno, a daliai Nora Chadwick i Cairnech gael ei uno â Charannog yn gynnar.[[cite:f30c-wcd-carannog]]",
        "## Ei Enw Gartref",
        "Yng Ngheredigion ei eglwys yw Llangrannog, a chedwir ei enw mewn mannau eraill gerllaw. Bu unwaith gapel yn Llandudoch o’r enw Capel Crannog.[[cite:f30c-wcd-carannog]]",
        "Rhydd calendrau Cymru ei ddydd ar 15, 16 neu 17 Mai, ond 16 Mai yw’r dydd a gedwir yng Nghymru, Iwerddon, Cernyw a Llydaw fel ei gilydd.[[cite:f30c-wcd-carannog]] Felly anrhydeddir y tywysog na fynnai fod yn frenin ar yr un dydd o wanwyn mewn pedair gwlad, o’i ogof uwch y môr yng Ngheredigion hyd feysydd Meath.",
    ],
)

ADD["person:rhydderch-ab-ieuan-llwyd"] = dict(
    en=[
        "## A Family of Books",
        "The White Book did not come from nowhere: Rhydderch’s family had been gathering Welsh books for generations. His great-great-grandfather was Maredudd ab Owain, who died in 1265, and Maredudd’s children Gruffudd and Efa had at least three Latin and Old French prose works put into Cymraeg, texts that were later copied into the White Book. Among the later additions to the family’s great book of the Poets of the Princes was Dafydd ap Gwilym’s elegy for Rhydderch’s mother, Angharad.[[cite:g19-dwb-rhydderch]]",
        "The family lived at Glyn Aeron, near Llangeitho, about ten miles from Strata Florida, where more than a dozen of their forebears were buried. Their name was later linked with Parcrhydderch, on the farm of Parc Rhydderch, a mile and a half south-west of Llangeitho.[[cite:g19-dwb-rhydderch]]",
        "## Ieuan ap Rhydderch, Poet and Scholar",
        "The love of learning passed to his son. Ieuan ap Rhydderch was probably born in the vale of Aeron but spent most of his life in Genau’r Glyn, and he was probably educated at Oxford. Among his poems are a cywydd of prophecy on the Wars of the Roses and ‘Y Fost’, the Boast, written in the manner of the Gorhoffedd of the prince-poet Hywel ab Owain Gwynedd.[[cite:g19-dwb-ieuanrhydderch]]",
        "## A Song for Dewi",
        "Ieuan also sang to the patron saint of Wales. In his poem to Dewi he retold the saint’s Life, and said that from all he had heard and learned from ‘gold-lettered books’ and the Lives of the Saints, there was no better or greater saint than Dewi. He sang of the 147,000 people who came to the synod of Brefi, and of the old saying that two pilgrimages to St Davids were worth one to Rome.[[cite:f30c-lbs-brefi]]",
        "Those gold-lettered books were the world his father had made possible. A family that copied the old prose of Wales, kept the poems of the princes and fed the poets of Ceredigion raised a son who sang of the saints from the same treasure house, and the White Book of Rhydderch still stands at the heart of it.",
    ],
    cy=[
        "## Teulu o Lyfrau",
        "Ni ddaeth y Llyfr Gwyn o unman: bu teulu Rhydderch yn casglu llyfrau Cymraeg ers cenedlaethau. Ei orhendaid oedd Maredudd ab Owain, a fu farw yn 1265, a pharodd plant Maredudd, Gruffudd ac Efa, droi o leiaf dri gwaith rhyddiaith Lladin a Hen Ffrangeg i’r Gymraeg, testunau a gopïwyd wedyn i’r Llyfr Gwyn. Ymhlith yr ychwanegiadau diweddarach at lyfr mawr y teulu o gerddi Beirdd y Tywysogion roedd marwnad Dafydd ap Gwilym i Angharad, mam Rhydderch.[[cite:g19-dwb-rhydderch]]",
        "Trigai’r teulu yng Nglyn Aeron, ger Llangeitho, tua deng milltir o Ystrad Fflur, lle claddwyd mwy na dwsin o’u hynafiaid. Cysylltwyd eu henw wedyn â Pharcrhydderch, ar fferm Parc Rhydderch, filltir a hanner i’r de-orllewin o Langeitho.[[cite:g19-dwb-rhydderch]]",
        "## Ieuan ap Rhydderch, Bardd ac Ysgolhaig",
        "Aeth cariad at ddysg i’w fab. Ganed Ieuan ap Rhydderch yn nyffryn Aeron yn ôl pob tebyg ond treuliodd y rhan fwyaf o’i oes yng Ngenau’r Glyn, ac fe’i haddysgwyd yn Rhydychen mae’n debyg. Ymhlith ei gerddi mae cywydd brud am Ryfeloedd y Rhosynnau ac ‘Y Fost’, a ganwyd yn null Gorhoffedd y tywysog-fardd Hywel ab Owain Gwynedd.[[cite:g19-dwb-ieuanrhydderch]]",
        "## Cân i Dewi",
        "Canodd Ieuan hefyd i nawddsant Cymru. Yn ei gerdd i Dewi ailadroddodd Fuchedd y sant, a dweud, o’r cyfan a glywsai ac a ddysgasai o lyfrau eurlythrennog a Bucheddau’r Saint, nad oedd sant gwell na mwy na Dewi. Canodd am y 147,000 o bobl a ddaeth i synod Brefi, ac am yr hen ddywediad fod dwy bererindod i Dyddewi’n werth un i Rufain.[[cite:f30c-lbs-brefi]]",
        "Y llyfrau eurlythrennog hynny oedd y byd a wnaeth ei dad yn bosibl. Magodd teulu a gopïodd hen ryddiaith Cymru, a gadwodd gerddi’r tywysogion ac a borthodd feirdd Ceredigion fab a ganai am y saint o’r un trysordy, ac mae Llyfr Gwyn Rhydderch yn dal i sefyll wrth ei galon.",
    ],
)
