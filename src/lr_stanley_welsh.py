"""The Cymry of Stanley Camp: Hong Kong, 1943, a long read (story-stanley-camp-welsh.html,
/en/long-reads/stanley-camp-welsh, /cy/erthyglau/cymry-gwersyll-stanley). From Ifan's outside list of 19 December 2026
(brief /mnt/project-files/discoveries/brief-2026-12-21.md, item 8).

Read for this page: the Crossref record and abstract of Helena F. S. Lopes, 'The Welsh in Twentieth-century Hong Kong:
Community, Conflict, and Resilience', The Welsh History Review 33 (1), 2026, pp. 115–142 (DOI 10.16922/whr.33.1.6); the
St David's Society of Hong Kong's own history ('Our Story', stdavidshongkong.com); Hansard, 10 November 1942 and 24
March 1943, on Stanley camp; the St Stephen's College Heritage Trail gallery and the Antiquities and Monuments Office
page on St Stephen's College. Grown 21 Dec 2026 (10-minute rule) from pages opened in full from the cloud: the
Society's Past Presidents and Choir pages (stdavidshongkong.com/presidents, /choir), the whole St Stephen's College
gallery (1940 evacuation, the battle at Stanley, the January 1942 round-up, camp quarters, the Rossini memoir and an
internee's diary, liberation dates), the full 10 November 1942 answer, and Hansard 30 November 1943. Not used from the
grow: Sir William Rees-Davies as Chief Justice of Hong Kong (no citable source found; the roll's names are given as written).
Seen through search summaries and Ifan's checked list of 19 December only (blocked from
the cloud): the Cardiff accepted manuscript of Lopes's article (the four-page list of February 1943, the choir's song on
1 March, the Reverend Richards), the National Library of Wales catalogue of the Society's records (GB 0210 SDSHKONG)
and of NLW MS 11541B. Facts in my own words.
Not used (unconfirmed; ORCA and CORE refuse the cloud, second check 21 Dec): the four-page list of February 1943 and its 170+ names, the song ‘Y Bwthyn ar y Bryn’, the choir opening the day; the names of the families on the 1943 list; the number of Welsh prisoners of war; the Imperial
War Museum photograph of the camp (no free licence checked, and no new Commons pictures, Ifan 19 Dec 2026); the years of
the choir beyond 1943. The picture is one already on the site (the Moelwyn Male Voice Party, 1907, Geoff Charles copy,
National Library of Wales), standing for the Welsh choral tradition the Stanley choir carried.
House rules (EDITORIAL.md): proud; voice "I"; the Cymry; miles; nothing negative about Welsh people.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "st-choir": _f("Old photographs of the Moelwyn Male Voice Party, 1907, and a Blaenau Ffestiniog choir (1472334).jpg",
        "Geoff Charles; National Library of Wales", _SA4,
        "The Moelwyn Male Voice Party of 1907 and a Blaenau Ffestiniog choir: the Welsh male voice tradition that the Cymry carried with them to Hong Kong",
        "Parti Meibion y Moelwyn, 1907, a chôr o Flaenau Ffestiniog: traddodiad y corau meibion a aeth gyda’r Cymry i Hong Kong", 1280, 987),
}

_LOPES = "https://orca.cardiff.ac.uk/id/eprint/187590/"
_DOI = "https://doi.org/10.16922/whr.33.1.6"
_SDS = "https://www.stdavidshongkong.com/story"
_NLW_F = "https://archives.library.wales/index.php/st-davids-society-of-hong-kong-records-2"
_NLW_MS = "https://archives.library.wales/index.php/cymdeithas-dewi-sant-hong-kong"
_H42 = "https://api.parliament.uk/historic-hansard/written-answers/1942/nov/10/stanley-internment-camp-hong-kong"
_H43 = "https://api.parliament.uk/historic-hansard/commons/1943/mar/24/hong-kong-stanley-camp"
_SSC = "https://www.ssc.edu.hk/links/ssctrail/eng/gallery.html"
_AMO = "https://www.amo.gov.hk/en/heritage-trails/greater-bay-area-education-trail/theme-d/st-stephens-college/index.html"
_PRES = "https://www.stdavidshongkong.com/presidents"
_CHOIR = "https://www.stdavidshongkong.com/choir"
_H43N = "https://api.parliament.uk/historic-hansard/written_answers/1943/nov/30/british-civilian-internees-hong-kong"

_K = "lr-st-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("lopes", "Lopes, Welsh History Review (2026)", "Lopes, Cylchgrawn Hanes Cymru (2026)",
         "The Welsh in Twentieth-century Hong Kong: Community, Conflict, and Resilience",
         "Helena F. S. Lopes, The Welsh History Review 33 (1), 15 June 2026, pp. 115–142",
         "Helena F. S. Lopes, Cylchgrawn Hanes Cymru 33 (1), 15 Mehefin 2026, tt. 115–142",
         "The abstract: the article studies the Welsh presence in twentieth-century Hong Kong, above all in the Second World War and from then to the present day, from archives in Wales and Hong Kong, newspapers and fieldwork; it follows the resilience of the Welsh associations, the St David’s Society and the Welsh Male Voice Choir, across the 1997 handover; it looks at the varied experience of Welsh prisoners of war and civilian internees in Hong Kong in the Second World War and after; and it finds a Welsh presence in Hong Kong marked by longevity and many connections across the world.",
         "Y crynodeb: mae’r erthygl yn astudio presenoldeb y Cymry yn Hong Kong yn yr ugeinfed ganrif, yn enwedig yn yr Ail Ryfel Byd ac o hynny hyd heddiw, o archifau yng Nghymru ac yn Hong Kong, papurau newydd a gwaith maes; mae’n dilyn gwytnwch y cymdeithasau Cymreig, Cymdeithas Dewi Sant a’r Côr Meibion Cymreig, dros drosglwyddo 1997; mae’n edrych ar brofiadau amrywiol carcharorion rhyfel a sifiliaid Cymreig a gaethiwyd yn Hong Kong yn yr Ail Ryfel Byd ac wedyn; ac mae’n gweld presenoldeb Cymreig yn Hong Kong sy’n nodedig am ei hirhoedledd a’i gysylltiadau byd-eang.",
         _DOI),
    _src("lopes-ms", "Lopes, accepted manuscript (Cardiff)", "Lopes, llawysgrif dderbyniedig (Caerdydd)",
         "The Welsh in Twentieth-century Hong Kong (accepted manuscript, open access, CC BY)", "Helena F. S. Lopes, ORCA, Cardiff University",
         "Helena F. S. Lopes, ORCA, Prifysgol Caerdydd",
         "The accepted manuscript of the article, free to read under a CC BY licence in Cardiff University’s open archive, ORCA.",
         "Llawysgrif dderbyniedig yr erthygl, ar gael am ddim dan drwydded CC BY yn archif agored Prifysgol Caerdydd, ORCA.",
         _LOPES),
    _src("sds", "St David’s Society of Hong Kong, Our Story", "Cymdeithas Dewi Sant Hong Kong, Ein Hanes",
         "Our Story (Ein Hanes)", "St David’s Society of Hong Kong", "Cymdeithas Dewi Sant Hong Kong",
         "Welshmen in Canton, among them William Parry and Samuel Williams of the East India Company, and officers of the East Indiamen and country ships; after the founding of Hong Kong Welshmen rose high in government, the forces and business, among them Tudor Davies, Chief Magistrate in 1859, who played an important part in the Chinese Imperial Maritime Customs; the first recorded St David’s Day gathering of note was the banquet of 1 March 1911 at the Hong Kong Hotel, Queen’s Road Central, near Pedder Street, and a record of every President has been kept since; in the Japanese occupation St David’s Day was celebrated in Stanley internment camp, with music by the Welsh Male Voice Choir under the Reverend Richards, of Radnor, who also gave Welsh lessons to those internees who wished to learn ‘the language of heaven’; after the war its officers and members included an acting Governor, a Chief Justice, an Attorney General, a Postmaster General and senior military officers; a benevolent fund helped Welshmen in distress, the last David Edmunds, allowed to come to Hong Kong from China in 1972 aged 89 with his Chinese wife and two daughters, who had worked for Whiteways in Shanghai since 1920, supported for two years until the family went to the United Kingdom on 5 June 1974; today it gives to charities in Hong Kong and Wales from its Annual St David’s Day Ball.",
         "Cymry yn Canton, yn eu plith William Parry a Samuel Williams o Gwmni India’r Dwyrain, a swyddogion llongau India’r Dwyrain a llongau masnach; wedi sefydlu Hong Kong cododd Cymry’n uchel yn y llywodraeth, y lluoedd a busnes, yn eu plith Tudor Davies, Prif Ynad yn 1859, a fu’n bwysig yn Nhollau Morwrol Ymerodrol China; y cynulliad Gŵyl Ddewi nodedig cyntaf a gofnodwyd oedd gwledd 1 Mawrth 1911 yng Ngwesty Hong Kong, Queen’s Road Central, ger Pedder Street, a chadwyd cofnod o bob Llywydd ers hynny; yn y meddiannu gan Japan dathlwyd Gŵyl Ddewi yng ngwersyll caethiwo Stanley, gyda cherddoriaeth gan y Côr Meibion Cymreig dan y Parchedig Richards, o Faesyfed, a roddai hefyd wersi Cymraeg i’r rhai a fynnai ddysgu ‘iaith y nefoedd’; wedi’r rhyfel roedd ei swyddogion a’i haelodau’n cynnwys Llywodraethwr dros dro, Prif Ustus, Twrnai Cyffredinol, Postfeistr Cyffredinol ac uwch swyddogion milwrol; helpai cronfa les Gymry mewn cyfyngder, yr olaf David Edmunds, a gafodd ddod i Hong Kong o China yn 1972 yn 89 oed gyda’i wraig Tsieineaidd a’u dwy ferch, ac a fu’n gweithio i Whiteways yn Shanghai er 1920, a gynorthwywyd am ddwy flynedd nes i’r teulu fynd i’r Deyrnas Unedig ar 5 Mehefin 1974; heddiw mae’n rhoi i elusennau yn Hong Kong a Chymru o’i Dawns Gŵyl Ddewi flynyddol.",
         _SDS),
    _src("nlw-f", "National Library of Wales, St David’s Society of Hong Kong Records", "Llyfrgell Genedlaethol Cymru, Cofnodion Cymdeithas Dewi Sant Hong Kong",
         "St David’s Society of Hong Kong Records, 1943–1992 (GB 0210 SDSHKONG)", "National Library of Wales Archives and Manuscripts, catalogue",
         "Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru, catalog",
         "Seven small boxes: the Society’s history and constitution, a photocopied 1943 list of Welsh people in Stanley internment camp, its officials 1946–1985, minute books 1957–1992 and papers on its St David’s Day Ball 1969–1989; given by the Society’s secretary in January 1998. The catalogue’s history says the Society’s first recorded function was the St David’s Day celebration of 1 March 1911 at the Hong Kong Hotel, and that it was re-established in 1946, its membership rising to nearly 200. (Seen through a search summary; the catalogue cannot be opened from the cloud.)",
         "Saith bocs bach: hanes a chyfansoddiad y Gymdeithas, rhestr wedi’i llungopïo o 1943 o Gymry yng ngwersyll caethiwo Stanley, ei swyddogion 1946–1985, llyfrau cofnodion 1957–1992 a phapurau am ei Dawns Gŵyl Ddewi 1969–1989; rhodd gan ysgrifennydd y Gymdeithas ym mis Ionawr 1998. Dywed hanes y catalog mai dathliad Gŵyl Ddewi 1 Mawrth 1911 yng Ngwesty Hong Kong oedd achlysur cyntaf y Gymdeithas a gofnodwyd, ac iddi gael ei hailsefydlu yn 1946, a’i haelodaeth yn codi i bron 200.",
         _NLW_F),
    _src("nlw-ms", "National Library of Wales, NLW MS 11541B", "Llyfrgell Genedlaethol Cymru, NLW MS 11541B",
         "Cymdeithas Dewi Sant, Hong Kong, 1943 (NLW MS 11541B)", "National Library of Wales Archives and Manuscripts, catalogue",
         "Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru, catalog",
         "A group of papers (minutes, list of members, and autographed programme) relating to a St David’s Day dinner held by Cymdeithas Dewi Sant, Hong Kong, in Stanley Internment Camp, 1943. (Seen through a search summary.)",
         "Grŵp o bapurau (cofnodion, rhestr aelodau, a rhaglen lofnodedig) yn ymwneud â chinio Gŵyl Ddewi a gynhaliwyd gan Gymdeithas Dewi Sant, Hong Kong, yng Ngwersyll Caethiwo Stanley, 1943.",
         _NLW_MS),
    _src("h42", "Hansard, 10 November 1942", "Hansard, 10 Tachwedd 1942",
         "Stanley Internment Camp, Hong Kong (HC Deb 10 November 1942 vol 383 cc2318–9W)", "House of Commons, written answers",
         "Tŷ’r Cyffredin, atebion ysgrifenedig",
         "The camp is on the Stanley Peninsula close to the sea, in the warders’ quarters of Stanley prison and the premises of St Stephen’s College; great overcrowding and a shortage of beds and bedding, with as many as nine people in the larger rooms and five or six in the small; surrounded by barbed wire; a camp welfare committee procured food, including milk, for the children; a small library, enlarged by the American camp library; religious services regularly held by all the denominations in the camp; entertainments including the ‘Stanley Strollers’ Concert Party; sea bathing allowed from the middle of July; modern buildings with electricity and running water; food quite inadequate at first, improving from May when flour replaced part of the rice ration; a canteen selling cereals, tinned meat and fish, dried fruits, tea, coffee, cocoa, jam and powdered milk in limited quantities; clothing, especially shoes, acute, some internees having nothing but what they stood up in; a medical examination of everyone by a British doctor in July showing a great improvement since May, and a second survey of the children in July showing the same; 1,000 tons of supplies, including clothing, recently arrived.",
         "Mae’r gwersyll ar Benrhyn Stanley yn ymyl y môr, yn nhai’r wardeiniaid yng ngharchar Stanley ac yn adeiladau Coleg St Stephen; gorlenwi mawr a phrinder gwelyau a dillad gwely, hyd at naw o bobl yn yr ystafelloedd mwyaf a phump neu chwech yn y rhai bach; weiren bigog o’i amgylch; cafodd pwyllgor lles y gwersyll fwyd, gan gynnwys llaeth, i’r plant; llyfrgell fach, a helaethwyd gan lyfrgell y gwersyll Americanaidd; gwasanaethau crefyddol rheolaidd gan bob enwad yn y gwersyll; adloniant gan gynnwys Parti Cyngerdd y ‘Stanley Strollers’; caniatâd i ymdrochi yn y môr o ganol mis Gorffennaf; adeiladau modern gyda thrydan a dŵr tap; bwyd cwbl annigonol ar y dechrau, yn gwella o fis Mai pan roddwyd blawd yn lle rhan o’r dogn reis; ffreutur yn gwerthu grawnfwydydd, cig a physgod tun, ffrwythau sych, te, coffi, coco, jam a llaeth powdr mewn symiau cyfyngedig; prinder dillad, yn enwedig esgidiau, a rhai heb ddim ond y dillad oedd amdanynt; archwiliad meddygol o bawb gan feddyg o Brydain ym mis Gorffennaf yn dangos gwelliant mawr ers mis Mai, ac ail arolwg o’r plant ym mis Gorffennaf yn dangos yr un peth; 1,000 o dunelli o gyflenwadau, gan gynnwys dillad, newydd gyrraedd.",
         _H42),
    _src("h43", "Hansard, 24 March 1943", "Hansard, 24 Mawrth 1943",
         "Hong Kong (Stanley Camp) (HC Deb 24 March 1943 vol 387 c1600)", "House of Commons, oral answers", "Tŷ’r Cyffredin, atebion llafar",
         "The most recent report of the International Red Cross delegate at Hong Kong, dated 25 January 1943, found that conditions in the camp showed steady improvement; the Red Cross made periodical visits to the camp.",
         "Canfu adroddiad diweddaraf cynrychiolydd y Groes Goch Ryngwladol yn Hong Kong, dyddiedig 25 Ionawr 1943, fod amodau’r gwersyll yn gwella’n gyson; ymwelai’r Groes Goch â’r gwersyll o bryd i’w gilydd.",
         _H43),
    _src("ssc", "St Stephen’s College Heritage Trail", "Llwybr Treftadaeth Coleg St Stephen",
         "Heritage Gallery", "St Stephen’s College, Stanley, Hong Kong", "Coleg St Stephen, Stanley, Hong Kong",
         "About 2,800 men, women and children were held in Stanley camp from mid-January 1942 to August 1945; the first gathered at Murray Parade Ground in early January and were taken by boat to Stanley on 21 January 1942; the camp took in St Stephen’s College, the grounds of Stanley Prison (but not the prison) and Stanley Military Cemetery; bungalows built for one family held more than twenty people; the college assembly hall served for recreation, church services and a school; Rear Admiral C. H. J. Harcourt arrived with the British Pacific Fleet on 30 August 1945 and that afternoon visited the camp, where a Union Jack was raised in his presence; the formal surrender was signed at Government House on 16 September 1945. Also on the gallery: on 30 June 1940 the Governor ordered the evacuation of women and children to Australia, and in July 1940 orders came from the UK to evacuate all service families and non-service British women and children, made non-compulsory after criticism; the Governor rejected Japanese demands to surrender on 13 and 16 December 1941; on 22 December Stanley was divided into three defence lines; on Christmas morning Japanese soldiers entered St Stephen’s College, then a hospital, and killed wounded soldiers there; Sir Mark Young surrendered in person at the Japanese headquarters in the Peninsula Hotel, Kowloon, and the East Brigade at Stanley surrendered on 26 December; a notice of 4 January 1942 in an English-language newspaper called ‘enemy nationals’ to Murray Parade Ground, where about 1,000 gathered and were held in waterfront hotels near the present Macau Ferry Pier; the Stanley site was chosen after consultation with Dr P. S. Selwyn-Clarke and F. C. Gimson; science laboratories partitioned with sacking and old blankets; about thirty internees to each Warders’ Quarters flat; the Prison Officers’ Club used as canteen, kindergarten, Catholic church and recreation centre; Tweed Bay Hospital; Japan surrendered on 15 August 1945 and on 18 August a Union Jack was hoisted on the Peak; Harcourt entered Hong Kong at 11 a.m. on 30 August and the government issued its first communiqué since 25 December 1941. The gallery also gives the memoir of Wendy Rossini (returned from Melbourne, called up as a volunteer nurse on 8 December 1941, held in Stanley; concerts lifted morale; ships and planes, then servicemen and press pouring into the camp at liberation) and an internee’s diary (16 January 1945: air raid by US planes, C Bungalow hit, 14 killed; evening services and lectures in August 1945).",
         "Cadwyd tua 2,800 o ddynion, menywod a phlant yng ngwersyll Stanley o ganol Ionawr 1942 hyd Awst 1945; ymgasglodd y cyntaf ar Murray Parade Ground ddechrau Ionawr ac aed â hwy mewn cwch i Stanley ar 21 Ionawr 1942; roedd y gwersyll yn cynnwys Coleg St Stephen, tir Carchar Stanley (ond nid y carchar) a Mynwent Filwrol Stanley; roedd byngalos a godwyd i un teulu yn dal dros ugain o bobl; defnyddid neuadd y coleg ar gyfer hamdden, gwasanaethau eglwys ac ysgol; cyrhaeddodd y Llyngesydd C. H. J. Harcourt gyda Llynges Brydeinig y Môr Tawel ar 30 Awst 1945 ac ymwelodd â’r gwersyll y prynhawn hwnnw, lle codwyd Jac yr Undeb yn ei ŵydd; llofnodwyd yr ildio ffurfiol yn Nhŷ’r Llywodraeth ar 16 Medi 1945. Hefyd yn yr oriel: ar 30 Mehefin 1940 gorchmynnodd y Llywodraethwr symud menywod a phlant i Awstralia, ac ym mis Gorffennaf 1940 daeth gorchymyn o’r Deyrnas Unedig i symud holl deuluoedd y lluoedd a menywod a phlant Prydeinig eraill, heb orfodaeth wedi beirniadaeth; gwrthododd y Llywodraethwr ofynion Japan iddo ildio ar 13 ac 16 Rhagfyr 1941; ar 22 Rhagfyr rhannwyd Stanley yn dair llinell amddiffyn; fore Nadolig aeth milwyr Japan i mewn i Goleg St Stephen, ysbyty ar y pryd, a lladd milwyr clwyfedig yno; ildiodd Syr Mark Young yn bersonol ym mhencadlys Japan yng Ngwesty’r Peninsula, Kowloon, ac ildiodd Brigâd y Dwyrain yn Stanley ar 26 Rhagfyr; galwodd hysbysiad 4 Ionawr 1942 mewn papur newydd Saesneg ‘elyn-ddinasyddion’ i Murray Parade Ground, lle ymgasglodd tua 1,000 a’u cadw mewn gwestai ar lan y dŵr ger Pier Fferi Macau heddiw; dewiswyd safle Stanley wedi ymgynghori â Dr P. S. Selwyn-Clarke ac F. C. Gimson; labordai wedi’u rhannu â sachliain a hen flancedi; tua deg ar hugain ym mhob fflat yn Nhai’r Wardeiniaid; Clwb Swyddogion y Carchar yn ffreutur, ysgol feithrin, eglwys Gatholig a chanolfan hamdden; Ysbyty Tweed Bay; ildiodd Japan ar 15 Awst 1945 ac ar 18 Awst codwyd Jac yr Undeb ar y Peak; daeth Harcourt i mewn i Hong Kong am 11 y bore ar 30 Awst a chyhoeddodd y llywodraeth ei hysbysiad cyntaf ers 25 Rhagfyr 1941. Mae’r oriel hefyd yn rhoi atgofion Wendy Rossini (dychwelodd o Melbourne, galwyd hi’n nyrs wirfoddol ar 8 Rhagfyr 1941, caethiwyd yn Stanley; codai cyngherddau galonnau; llongau ac awyrennau, yna milwyr a’r wasg yn llifo i’r gwersyll adeg y rhyddhau) a dyddiadur un o’r caethion (16 Ionawr 1945: cyrch awyr gan awyrennau’r Unol Daleithiau, Byngalo C wedi’i daro, 14 wedi’u lladd; gwasanaethau hwyrol a darlithoedd ym mis Awst 1945).",
         _SSC),
    _src("amo", "Antiquities and Monuments Office, St Stephen’s College", "Swyddfa Hynafiaethau a Henebion, Coleg St Stephen",
         "St Stephen’s College (Greater Bay Area Education Trail)", "Antiquities and Monuments Office, Hong Kong",
         "Swyddfa Hynafiaethau a Henebion, Hong Kong",
         "Japanese forces invaded Hong Kong on 8 December 1941, the start of the eighteen-day Battle of Hong Kong; on Christmas Day 1941 the Governor, Sir Mark Young, surrendered; the occupation lasted three years and eight months; St Stephen’s College and the nearby Stanley Prison warders’ quarters became Stanley Internment Camp, holding about 3,000 Allied civilians and a few prisoners of war; St Stephen’s Chapel was dedicated in 1950 in memory of those who died in the camp.",
         "Ymosododd lluoedd Japan ar Hong Kong ar 8 Rhagfyr 1941, dechrau Brwydr Hong Kong a barodd ddeunaw diwrnod; ar Ddydd Nadolig 1941 ildiodd y Llywodraethwr, Syr Mark Young; parhaodd y meddiannu dair blynedd ac wyth mis; daeth Coleg St Stephen a thai wardeiniaid Carchar Stanley gerllaw yn Wersyll Caethiwo Stanley, gyda thua 3,000 o sifiliaid y Cynghreiriaid ac ychydig o garcharorion rhyfel; cysegrwyd Capel St Stephen yn 1950 er cof am y rhai a fu farw yn y gwersyll.",
         _AMO),
    _src("pres", "St David’s Society of Hong Kong, Past Presidents", "Cymdeithas Dewi Sant Hong Kong, Cyn-Lywyddion",
         "Past Presidents (Cyn-Lywyddion)", "St David’s Society of Hong Kong", "Cymdeithas Dewi Sant Hong Kong",
         "The Society’s roll of Presidents by year: John Owen Hughes 1911; Hon. Mr Rees Davies, K.C., 1912; Major Fitz Williams 1913; J. C. Morgan 1915; Sir Wm. Reese Davies 1924; John Owen Hughes 1925; Daniel John Lewis 1926; Dr Leslie Thomas 1927; Capt. R. D. Thomas 1929; David Morgan Richards 1930; Edward C. Thomas 1934; E. R. Price 1936; E. W. Davies 1938 and 1939; D. Morgan Richards 1941 and 1942; E. I. Wynne Jones 1943 and 1946; J. R. Jones 1947; I. R. Jones 1948; Dr Alun Thomas 1949 and 1950; and on to the present day.",
         "Rhestr Llywyddion y Gymdeithas fesul blwyddyn: John Owen Hughes 1911; yr Anrh. Mr Rees Davies, K.C., 1912; yr Uwchgapten Fitz Williams 1913; J. C. Morgan 1915; Syr Wm. Reese Davies 1924; John Owen Hughes 1925; Daniel John Lewis 1926; Dr Leslie Thomas 1927; y Capten R. D. Thomas 1929; David Morgan Richards 1930; Edward C. Thomas 1934; E. R. Price 1936; E. W. Davies 1938 a 1939; D. Morgan Richards 1941 a 1942; E. I. Wynne Jones 1943 a 1946; J. R. Jones 1947; I. R. Jones 1948; Dr Alun Thomas 1949 a 1950; ac ymlaen hyd heddiw.",
         _PRES),
    _src("choir", "St David’s Society of Hong Kong, Welsh Male Voice Choir", "Cymdeithas Dewi Sant Hong Kong, Côr Meibion",
         "Welsh Male Voice Choir (Côr Meibion Hong Kong)", "St David’s Society of Hong Kong", "Cymdeithas Dewi Sant Hong Kong",
         "Overseas, one Welshman will start a chapel, two a committee, three an exiles’ group and four a choir, and Hong Kong is no exception; in 1978 a small group of Society members formed a choir to perform at the next Welsh Ball; the Hong Kong Welsh Male Voice Choir has since sung at the Sydney Opera House and the Royal Albert Hall and backed visiting stars including Sir Harry Secombe and Max Boyce; a repertoire from Welsh to Swahili and Chinese, members from more than a dozen countries; a regular fixture at the Hong Kong St David’s Ball and at its Bangkok counterpart since 1983; practices every Tuesday evening and Saturday morning at the Li Hall next to St John’s Cathedral, Central.",
         "Dros y môr, bydd un Cymro’n codi capel, dau’n ffurfio pwyllgor, tri’n sefydlu cymdeithas alltudion a phedwar yn ffurfio côr, ac nid yw Hong Kong yn eithriad; yn 1978 ffurfiodd grŵp bach o aelodau’r Gymdeithas gôr i ganu yn y Ddawns Gymreig nesaf; ers hynny mae Côr Meibion Cymreig Hong Kong wedi canu yn Nhŷ Opera Sydney ac yn Neuadd Albert Frenhinol a chanu gyda sêr ar ymweliad gan gynnwys Syr Harry Secombe a Max Boyce; caneuon o’r Gymraeg i Swahili a Tsieinëeg, aelodau o fwy na dwsin o wledydd; yn canu’n gyson yn Nawns Gŵyl Ddewi Hong Kong ac yn nawns Bangkok er 1983; ymarferion bob nos Fawrth a bore Sadwrn yn Neuadd Li ger Eglwys Gadeiriol Sant Ioan, Central.",
         _CHOIR),
    _src("h43n", "Hansard, 30 November 1943", "Hansard, 30 Tachwedd 1943",
         "British Civilian Internees, Hong Kong (HC Deb 30 November 1943 vol 395 cc238–9W)", "House of Commons, written answers",
         "Tŷ’r Cyffredin, atebion ysgrifenedig",
         "Mr George Hall: the rations issued by the Japanese were inadequate to maintain the prisoners over a long period in reasonable health, and this held good also for British civilian internees in camps such as Stanley Camp, Hong Kong; the Government reminded the Japanese Government that they would be held responsible for all results of their failure to accord proper treatment to the internees.",
         "Mr George Hall: roedd y dognau a roddai Japan yn annigonol i gadw’r carcharorion mewn iechyd rhesymol dros gyfnod hir, ac roedd hyn yr un mor wir am sifiliaid Prydeinig a gaethiwyd mewn gwersylloedd fel Gwersyll Stanley, Hong Kong; atgoffodd y Llywodraeth Lywodraeth Japan y câi ei dal yn gyfrifol am holl ganlyniadau ei methiant i drin y caethion yn iawn.",
         _H43N),
])

TITLE = "The Cymry of Stanley Camp: Hong Kong, 1943"
TITLE_CY = "Cymry Gwersyll Stanley: Hong Kong, 1943"

P_EN = [
    "|| What | The Welsh community held in Stanley internment camp, with its choir, its St David’s Day and its Cymraeg lessons",
    "|| When | Internment from January 1942 to August 1945; the list of the Cymry, 1943; St David’s Day, 1 March 1943",
    "|| Where | Stanley, on the south side of Hong Kong Island",
    "|| Who | The Cymry among the civilians held in the camp, with their St David’s Society and their choir",
    "|| Records | The St David’s Society of Hong Kong Records and NLW MS 11541B, National Library of Wales, Aberystwyth",
    "|| How we know | Recorded: the Society’s own papers, the camp’s minutes and programme, and the House of Commons",
    "On St David’s Day 1943, in a crowded prison camp on the south coast of Hong Kong Island, the St David’s Society of Hong Kong held its dinner behind the barbed wire. The Cymry held in Stanley camp by the Japanese occupiers kept their nation’s day, their music and their language alive: the Welsh Male Voice Choir sang, and the Reverend Richards of Radnor taught Cymraeg. A copy of their list of the Welsh in the camp, and the minutes and signed programme of that St David’s Day, are kept today in the National Library at Aberystwyth." + _c("nlw-ms", "sds", "nlw-f", "h42"),
    "## The Cymry in Hong Kong",
    "The Cymry were in the China trade from its early days. William Parry and Samuel Williams served the East India Company at Canton, and Welsh officers sailed in the East Indiamen and the country ships that traded there from India." + _c("sds"),
    "After Hong Kong was founded, Welshmen rose high in its government, its forces and its business. Tudor Davies, Chief Magistrate in 1859, played an important part in the Chinese Imperial Maritime Customs." + _c("sds"),
    "The Welsh of Hong Kong also kept their national day together. The first St David’s Day gathering on record is the banquet of 1 March 1911 at the Hong Kong Hotel, on Queen’s Road Central near Pedder Street. From that night the St David’s Society of Hong Kong has kept a record of every one of its Presidents." + _c("sds", "nlw-f"),
    "Who led the Society in those early years? Its own roll of Presidents begins with John Owen Hughes in 1911, followed by the Honourable Mr Rees Davies, K.C., in 1912, Major Fitz Williams in 1913 and J. C. Morgan in 1915. Through the 1920s and 1930s the names on the roll are the names of Wales: Sir William Reese Davies, Daniel John Lewis, Dr Leslie Thomas, Captain R. D. Thomas, David Morgan Richards, Edward C. Thomas, E. R. Price and E. W. Davies, who held the chair in 1938 and 1939." + _c('pres'),
    "Song and chapel went with them. The Society itself repeats an old saying of the Welsh abroad: one Welsh exile will start a chapel, two a committee, three an exiles’ group and four a choir. Hong Kong, it adds, was no exception." + _c('choir'),
    "-> welsh-overseas.html | Wales overseas",
    "## Why Were So Many Families Apart?",
    "In June 1940, as Japan threatened Hong Kong, the Governor ordered women and children to be evacuated to Australia. In July the Hong Kong government received orders from London to send away all service families and the British women and children who were not in the services." + _c('ssc'),
    "The orders met protests from many of the evacuees and their husbands, and the government announced that leaving was not compulsory. Some came back before war came. One was Wendy Rossini, who returned from Melbourne with her mother and her sister; on the morning of 8 December 1941 she was called up as a volunteer nurse." + _c('ssc'),
    "## Christmas Day, 1941",
    "On 8 December 1941 the Japanese army invaded Hong Kong. The Battle of Hong Kong lasted eighteen days, and on Christmas Day 1941 the Governor, Sir Mark Young, surrendered. The occupation that followed lasted three years and eight months." + _c("amo"),
    "Stanley itself was part of the battlefield. The Governor had refused Japanese demands to surrender on 13 and 16 December, and by 22 December the defenders at Stanley held three lines across the peninsula. On Christmas morning Japanese soldiers entered St Stephen’s College, then in use as an emergency hospital, and killed many of the wounded men in its hall. That afternoon Sir Mark Young surrendered in person at the Japanese headquarters in the Peninsula Hotel in Kowloon. The East Brigade at Stanley, cut off from the rest of the island, fought on until 26 December." + _c('ssc'),
    "Civilians of the Allied nations were rounded up. In early January 1942 about a thousand of them were gathered on Murray Parade Ground, and on 21 January they were taken by boat to Stanley." + _c("ssc"),
    "The order came in a notice in an English-language newspaper on 4 January 1942: all ‘enemy nationals’ were to assemble on the parade ground. Those who came were first held in crowded waterfront hotels near today’s Macau Ferry Pier, where the food was poor. By the end of January most of those to be interned were at Stanley, a site chosen after the Japanese consulted two Hong Kong government officials, Dr P. S. Selwyn-Clarke, the Director of Medical Services, and F. C. Gimson, the Colonial Secretary." + _c('ssc'),
    "-> story-wales-at-war.html | Wales at War, 1939–1945",
    "## Stanley Camp",
    "The camp stood on the Stanley peninsula, close to the sea, on the south side of Hong Kong Island. It took in the buildings of St Stephen’s College and the warders’ quarters of Stanley Prison, and it was ringed with barbed wire." + _c("h42", "amo"),
    "About 2,800 men, women and children lived there from January 1942 to August 1945." + _c("ssc") + " Every building was full. Bungalows built for one family held more than twenty people, and in 1942 the House of Commons was told that as many as nine people shared the larger rooms." + _c("ssc", "h42"),
    "How did so many people fit? Teachers’ bungalows, classrooms and even the science laboratories of the college were filled, the laboratories divided into living spaces by partitions of sacking and old blankets. In the prison grounds an average of thirty people lived in each flat of the Warders’ Quarters, built for one family each. The Prison Officers’ Club became a canteen, a kindergarten, a Catholic church and a recreation centre, and a building that had housed single Indian warders became the camp’s hospital, Tweed Bay Hospital." + _c('ssc'),
    "The internees made a life for themselves. A camp welfare committee won extra food for the children, milk among it. A small library was gathered, the religious services of every denomination were held regularly, and the ‘Stanley Strollers’ gave concerts." + _c("h42") + " The college assembly hall served as a place of recreation, a church and a school." + _c("ssc"),
    "The first months were the hardest. In November 1942 a Foreign Office minister told the House of Commons that food had been quite inadequate at first, and that it had improved from May 1942, when flour was given in place of part of the rice ration. A canteen sold cereals, tinned meat and fish, dried fruit, tea, coffee, cocoa, jam and powdered milk in small amounts. Clothing was scarce, shoes above all, for some internees had come into the camp with nothing but what they stood up in. The buildings at least were modern, with electricity and running water, and 1,000 tons of supplies, clothing among them, had just arrived." + _c('h42'),
    "In July 1942 a British doctor examined everyone in the camp and found a great improvement in health since May, when conditions had been at their worst, and a second survey of the children that month showed a great improvement too." + _c('h42'),
    "In January 1943 the delegate of the International Red Cross reported that conditions in the camp were steadily improving." + _c("h43"),
    "## A List of the Cymry, 1943",
    "Among the internees, the Cymry found each other. In 1943 a list of the Welsh people in Stanley camp was drawn up: a roll of the Cymry together in captivity." + _c("nlw-f"),
    "The list was kept. A copy of it is now among the records of the St David’s Society of Hong Kong in the National Library of Wales, described in the catalogue as a 1943 list of Welsh people in Stanley internment camp." + _c("nlw-f"),
    "## St David’s Day, 1 March 1943",
    "Then came the first of March 1943. The St David’s Society, Cymdeithas Dewi Sant, held its St David’s Day dinner inside the camp." + _c("nlw-ms", "sds"),
    "Music was part of the day. The Society’s own history records that St David’s Day in the camp was kept with music by the Welsh Male Voice Choir, thousands of miles from Wales." + _c("sds"),
    "!! st-choir",
    "The choir carried the singing of Wales to the other side of the world. The Welsh Male Voice Choir sang in the camp, and a Welsh Male Voice Choir sings in Hong Kong still: Helena Lopes follows it across the handover of 1997." + _c("sds", "lopes"),
    "-> story-male-voice-choirs.html | The Welsh Male Voice Choirs",
    "The papers of that day came home. The minutes of the meeting, a list of the members and a programme signed by those who were there are kept together as NLW MS 11541B in the National Library of Wales." + _c("nlw-ms"),
    "## The Language of Heaven",
    "The choir was led by the Reverend Richards, of Radnor. He did more than conduct. He gave lessons in Cymraeg to any internee who wished to learn what the Society’s own history calls ‘the language of heaven’." + _c("sds"),
    "In a camp of hunger and crowding, men and women sat down to learn Cymraeg. The language of Wales was taught and spoken in Stanley, and the Cymry who were held there gave it to others as a gift." + _c("sds", "h42", "amo"),
    "## How Did the Camp Endure, 1943–1945?",
    "The Society’s roll of Presidents runs on through the war: D. Morgan Richards for 1941 and 1942, and E. I. Wynne Jones for 1943, the year of the St David’s Day dinner in Stanley camp." + _c('pres', 'nlw-ms'),
    "Food grew shorter as the war went on. On 30 November 1943 a minister told the House of Commons that the rations issued by the Japanese could not keep the internees in reasonable health over a long period, and the British government reminded Japan that it would be held responsible for the results." + _c('h43n'),
    "The internees kept their spirits up. Wendy Rossini, a nurse held in the camp, remembered how an occasional concert lifted morale, and one internee’s diary from the last summer records evening services and lectures. The danger never quite passed: on 16 January 1945, during an American air raid, a bomb hit Bungalow C and killed fourteen people." + _c('ssc'),
    "## Liberation, August 1945",
    "The end came in August 1945. Japan surrendered on 15 August, and on 18 August a large Union Jack was raised on the Peak in Hong Kong as the Japanese authorities promised to hand the colony back to British administration." + _c('ssc'),
    "The camp was freed at the end of the war in the Far East. On 30 August 1945 Rear Admiral C. H. J. Harcourt arrived with the British Pacific Fleet. That afternoon he visited Stanley camp, and the Union Jack was raised there in his presence." + _c("ssc"),
    "Harcourt had entered Hong Kong at eleven that morning, and the Hong Kong Government issued its first communiqué since the afternoon of 25 December 1941. The internees, Wendy Rossini remembered, saw ships on the horizon and planes overhead, and soon healthy men of the Army, Navy, Air Force, medical services and press poured into the camp." + _c('ssc'),
    "The formal surrender of the Japanese forces in Hong Kong was signed at Government House on 16 September 1945." + _c("ssc") + " In 1950 St Stephen’s Chapel was dedicated at the college in memory of those who died in the camp." + _c("amo"),
    "## The Society Lives On",
    "The St David’s Society came through the war. It was re-established in 1946, and its membership rose to nearly two hundred." + _c("nlw-f"),
    "The first President of the revived Society in 1946 was E. I. Wynne Jones, the same name that stands on the roll for 1943, the year of the dinner in Stanley camp. After him came J. R. Jones in 1947, I. R. Jones in 1948 and Dr Alun Thomas in 1949 and 1950." + _c('pres'),
    "In the years after the war its officers and members included an acting Governor of Hong Kong, a Chief Justice, an Attorney General, a Postmaster General and senior officers of the forces." + _c("sds"),
    "The Society looked after its own. Its benevolent fund helped Welsh people in distress. The last to be helped was David Edmunds, who had worked for the Whiteways store in Shanghai since 1920. In 1972, aged 89, he was allowed to come from China to Hong Kong with his Chinese wife and their two daughters. The Society supported the family for two years, until they returned to the United Kingdom on 5 June 1974." + _c("sds"),
    "## Across 1997 and Beyond",
    "How did the singing go on? In 1978 a small group of the Society’s members came together to form a choir to sing at the next Welsh Ball. That choir, Côr Meibion Hong Kong, the Hong Kong Welsh Male Voice Choir, grew into a well-known choir in its own right, singing at the Sydney Opera House and the Royal Albert Hall and backing visiting stars such as Sir Harry Secombe and Max Boyce." + _c('choir'),
    "It sings regularly at the Society’s St David’s Ball, and at the Bangkok ball since 1983, with members from more than a dozen countries and songs ranging from Cymraeg to Swahili and Chinese. It practises every Tuesday evening and Saturday morning in the Li Hall beside St John’s Cathedral in Central." + _c('choir'),
    "Hong Kong passed to China in 1997, and the Welsh community went on. Helena Lopes of Cardiff University, in the Welsh History Review in 2026, follows the St David’s Society and the Welsh Male Voice Choir across the handover, and finds a Welsh presence in Hong Kong marked by its long life and its links across the world." + _c("lopes"),
    "Today the Society gives money to good causes in Hong Kong and in Wales, raising it above all at its Annual St David’s Day Ball, and it is still a meeting place for Welsh men and women in Hong Kong and for anyone with a love of Wales." + _c("sds"),
    "## The Records in Aberystwyth",
    "In January 1998 the Society’s secretary gave its records to the National Library of Wales: seven small boxes holding its history and constitution, the 1943 list from Stanley, its officers from 1946, its minute books from 1957 and the papers of its St David’s Day Ball." + _c("nlw-f"),
    "So a copy of the roll of the Cymry of Stanley, drawn up in captivity in 1943, now rests in Aberystwyth, beside the papers of the St David’s Day they kept there." + _c("nlw-f", "nlw-ms"),
    "## A Welsh Day Behind the Wire",
    "The Cymry of Stanley camp were far from home, hungry and held behind barbed wire. They drew up their own roll, they kept St David’s Day, their choir sang the songs of Wales, and their minister taught Cymraeg to anyone who asked. Their St David’s Society outlived the war, the empire and the handover, and it still keeps St David’s Day every year, and its song goes on in the Hong Kong Welsh Male Voice Choir. The papers they kept in the camp are safe in the National Library of Wales: a record of a Welsh community that kept its nation’s day, its music and its language alive on the far side of the world." + _c("nlw-f", "nlw-ms", "sds", "lopes", "choir"),
    "## Further Reading",
    "The full history is Helena F. S. Lopes, ‘The Welsh in Twentieth-century Hong Kong: Community, Conflict, and Resilience’, in The Welsh History Review 33 (2026), free to read in Cardiff University’s open archive, ORCA. The St David’s Society of Hong Kong tells its own story on its website, and the National Library of Wales catalogue describes the Society’s records and the Stanley papers." + _c("lopes", "lopes-ms", "sds", "nlw-f", "nlw-ms"),
]

P_CY = [
    "|| Beth | Y gymuned Gymreig a gaethiwyd yng ngwersyll Stanley, gyda’i chôr, ei Gŵyl Ddewi a’i gwersi Cymraeg",
    "|| Pryd | Caethiwed o Ionawr 1942 hyd Awst 1945; rhestr y Cymry, 1943; Gŵyl Ddewi, 1 Mawrth 1943",
    "|| Ble | Stanley, ar ochr ddeheuol Ynys Hong Kong",
    "|| Pwy | Y Cymry ymhlith y sifiliaid a gaethiwyd yn y gwersyll, gyda’u Cymdeithas Dewi Sant a’u côr",
    "|| Cofnodion | Cofnodion Cymdeithas Dewi Sant Hong Kong ac NLW MS 11541B, Llyfrgell Genedlaethol Cymru, Aberystwyth",
    "|| Sut y gwyddom | Wedi’i gofnodi: papurau’r Gymdeithas ei hun, cofnodion a rhaglen y gwersyll, a Thŷ’r Cyffredin",
    "Ar Ŵyl Ddewi 1943, mewn gwersyll carchar gorlawn ar arfordir deheuol Ynys Hong Kong, cynhaliodd Cymdeithas Dewi Sant Hong Kong ei chinio y tu ôl i’r weiren bigog. Cadwodd y Cymry a gaethiwyd yng ngwersyll Stanley gan y meddianwyr o Japan ddydd eu cenedl, eu cerddoriaeth a’u hiaith yn fyw: canodd y Côr Meibion Cymreig, a dysgodd y Parchedig Richards o Faesyfed Gymraeg. Cedwir copi o’u rhestr o’r Cymry yn y gwersyll, a chofnodion a rhaglen lofnodedig yr Ŵyl Ddewi honno, heddiw yn y Llyfrgell Genedlaethol yn Aberystwyth." + _c("nlw-ms", "sds", "nlw-f", "h42"),
    "## Y Cymry yn Hong Kong",
    "Roedd y Cymry ym masnach China o’i dyddiau cynnar. Gwasanaethai William Parry a Samuel Williams Gwmni India’r Dwyrain yn Canton, a hwyliai swyddogion o Gymru yn llongau India’r Dwyrain a’r llongau masnach a fasnachai yno o India." + _c("sds"),
    "Wedi sefydlu Hong Kong, cododd Cymry’n uchel yn ei llywodraeth, ei lluoedd a’i busnes. Bu Tudor Davies, Prif Ynad yn 1859, yn bwysig yn Nhollau Morwrol Ymerodrol China." + _c("sds"),
    "Cadwai Cymry Hong Kong eu dydd cenedlaethol gyda’i gilydd hefyd. Y cynulliad Gŵyl Ddewi cyntaf ar gof a chadw yw gwledd 1 Mawrth 1911 yng Ngwesty Hong Kong, ar Queen’s Road Central ger Pedder Street. O’r noson honno mae Cymdeithas Dewi Sant Hong Kong wedi cadw cofnod o bob un o’i Llywyddion." + _c("sds", "nlw-f"),
    "Pwy a arweiniai’r Gymdeithas yn y blynyddoedd cynnar hynny? Mae ei rhestr ei hun o Lywyddion yn dechrau gyda John Owen Hughes yn 1911, ac yna’r Anrhydeddus Mr Rees Davies, K.C., yn 1912, yr Uwchgapten Fitz Williams yn 1913 a J. C. Morgan yn 1915. Yn y 1920au a’r 1930au enwau Cymru yw’r enwau ar y rhestr: Syr William Reese Davies, Daniel John Lewis, Dr Leslie Thomas, y Capten R. D. Thomas, David Morgan Richards, Edward C. Thomas, E. R. Price ac E. W. Davies, a fu yn y gadair yn 1938 a 1939." + _c('pres'),
    "Aeth cân a chapel gyda hwy. Mae’r Gymdeithas ei hun yn ailadrodd hen ddywediad am y Cymry alltud: bydd un Cymro alltud yn codi capel, dau yn ffurfio pwyllgor, tri yn sefydlu cymdeithas alltudion a phedwar yn ffurfio côr. Nid oedd Hong Kong yn eithriad, meddai." + _c('choir'),
    "-> welsh-overseas.html | Cymru dros y môr",
    "## Pam Roedd Cynifer o Deuluoedd ar Wahân?",
    "Ym mis Mehefin 1940, a Japan yn bygwth Hong Kong, gorchmynnodd y Llywodraethwr symud menywod a phlant i Awstralia. Ym mis Gorffennaf cafodd llywodraeth Hong Kong orchymyn o Lundain i anfon ymaith holl deuluoedd y lluoedd a’r menywod a’r plant Prydeinig nad oeddent yn y lluoedd." + _c('ssc'),
    "Bu protestio yn erbyn y gorchmynion gan lawer o’r rhai a symudwyd a’u gwŷr, a chyhoeddodd y llywodraeth nad oedd gorfodaeth i adael. Daeth rhai yn ôl cyn i’r rhyfel ddod. Un ohonynt oedd Wendy Rossini, a ddychwelodd o Melbourne gyda’i mam a’i chwaer; ar fore 8 Rhagfyr 1941 cafodd ei galw i wasanaethu fel nyrs wirfoddol." + _c('ssc'),
    "## Dydd Nadolig, 1941",
    "Ar 8 Rhagfyr 1941 ymosododd byddin Japan ar Hong Kong. Parhaodd Brwydr Hong Kong ddeunaw diwrnod, ac ar Ddydd Nadolig 1941 ildiodd y Llywodraethwr, Syr Mark Young. Parhaodd y meddiannu a ddilynodd dair blynedd ac wyth mis." + _c("amo"),
    "Roedd Stanley ei hun yn rhan o faes y frwydr. Gwrthododd y Llywodraethwr ofynion Japan iddo ildio ar 13 ac 16 Rhagfyr, ac erbyn 22 Rhagfyr daliai’r amddiffynwyr yn Stanley dair llinell ar draws y penrhyn. Fore Nadolig aeth milwyr Japan i mewn i Goleg St Stephen, a oedd yn ysbyty brys ar y pryd, a lladd llawer o’r clwyfedigion yn ei neuadd. Y prynhawn hwnnw ildiodd Syr Mark Young yn bersonol ym mhencadlys Japan yng Ngwesty’r Peninsula yn Kowloon. Ymladdodd Brigâd y Dwyrain yn Stanley, a dorrwyd i ffwrdd oddi wrth weddill yr ynys, ymlaen hyd 26 Rhagfyr." + _c('ssc'),
    "Casglwyd sifiliaid y Cynghreiriaid ynghyd. Ddechrau Ionawr 1942 ymgasglodd tua mil ohonynt ar Murray Parade Ground, ac ar 21 Ionawr aed â hwy mewn cwch i Stanley." + _c("ssc"),
    "Daeth y gorchymyn mewn hysbysiad mewn papur newydd Saesneg ar 4 Ionawr 1942: roedd pob ‘gelyn-ddinesydd’ i ymgynnull ar y maes parêd. Cadwyd y rhai a ddaeth yn gyntaf mewn gwestai gorlawn ar lan y dŵr ger Pier Fferi Macau heddiw, lle roedd y bwyd yn wael. Erbyn diwedd Ionawr roedd y rhan fwyaf o’r rhai i’w caethiwo yn Stanley, safle a ddewiswyd wedi i Japan ymgynghori â dau o swyddogion llywodraeth Hong Kong, Dr P. S. Selwyn-Clarke, Cyfarwyddwr y Gwasanaethau Meddygol, ac F. C. Gimson, yr Ysgrifennydd Trefedigaethol." + _c('ssc'),
    "-> story-wales-at-war.html | Cymru yn y Rhyfel, 1939–1945",
    "## Gwersyll Stanley",
    "Safai’r gwersyll ar benrhyn Stanley, yn ymyl y môr, ar ochr ddeheuol Ynys Hong Kong. Roedd yn cynnwys adeiladau Coleg St Stephen a thai wardeiniaid Carchar Stanley, a weiren bigog o’i amgylch." + _c("h42", "amo"),
    "Bu tua 2,800 o ddynion, menywod a phlant yn byw yno o Ionawr 1942 hyd Awst 1945." + _c("ssc") + " Roedd pob adeilad yn llawn. Roedd byngalos a godwyd i un teulu yn dal dros ugain o bobl, ac yn 1942 clywodd Tŷ’r Cyffredin fod hyd at naw o bobl yn rhannu’r ystafelloedd mwyaf." + _c("ssc", "h42"),
    "Sut y gwasgwyd cynifer o bobl i mewn? Llanwyd byngalos yr athrawon, yr ystafelloedd dosbarth a hyd yn oed labordai gwyddoniaeth y coleg, a’r labordai wedi’u rhannu’n lleoedd byw gan barwydydd o sachliain a hen flancedi. Ar dir y carchar roedd tua deg ar hugain o bobl ar gyfartaledd yn byw ym mhob fflat yn Nhai’r Wardeiniaid, a godwyd i un teulu yr un. Daeth Clwb Swyddogion y Carchar yn ffreutur, yn ysgol feithrin, yn eglwys Gatholig ac yn ganolfan hamdden, a throdd adeilad a fu’n gartref i wardeiniaid Indiaidd dibriod yn ysbyty’r gwersyll, Ysbyty Tweed Bay." + _c('ssc'),
    "Gwnaeth y caethion fywyd iddynt eu hunain. Cafodd pwyllgor lles y gwersyll fwyd ychwanegol i’r plant, gan gynnwys llaeth. Casglwyd llyfrgell fach, cynhelid gwasanaethau pob enwad yn rheolaidd, a rhoddai’r ‘Stanley Strollers’ gyngherddau." + _c("h42") + " Bu neuadd y coleg yn lle hamdden, yn eglwys ac yn ysgol." + _c("ssc"),
    "Y misoedd cyntaf oedd y caletaf. Ym mis Tachwedd 1942 dywedodd gweinidog yn y Swyddfa Dramor wrth Dŷ’r Cyffredin fod y bwyd yn gwbl annigonol ar y dechrau, a’i fod wedi gwella o fis Mai 1942, pan roddwyd blawd yn lle rhan o’r dogn reis. Gwerthai ffreutur rawnfwydydd, cig a physgod tun, ffrwythau sych, te, coffi, coco, jam a llaeth powdr mewn symiau bach. Roedd dillad yn brin, ac esgidiau’n bennaf oll, oherwydd daethai rhai i’r gwersyll heb ddim ond y dillad oedd amdanynt. Roedd yr adeiladau o leiaf yn rhai modern, gyda thrydan a dŵr tap, ac roedd 1,000 o dunelli o gyflenwadau, gan gynnwys dillad, newydd gyrraedd." + _c('h42'),
    "Ym mis Gorffennaf 1942 archwiliodd meddyg o Brydain bawb yn y gwersyll a chanfod gwelliant mawr yn eu hiechyd ers mis Mai, pan oedd yr amodau ar eu gwaethaf, a dangosodd ail arolwg o’r plant y mis hwnnw welliant mawr hefyd." + _c('h42'),
    "Ym mis Ionawr 1943 adroddodd cynrychiolydd y Groes Goch Ryngwladol fod amodau’r gwersyll yn gwella’n gyson." + _c("h43"),
    "## Rhestr y Cymry, 1943",
    "Ymhlith y caethion, daeth y Cymry o hyd i’w gilydd. Yn 1943 lluniwyd rhestr o’r Cymry yng ngwersyll Stanley: rhestr o’r Cymry gyda’i gilydd mewn caethiwed." + _c("nlw-f"),
    "Cadwyd y rhestr. Mae copi ohoni heddiw ymhlith cofnodion Cymdeithas Dewi Sant Hong Kong yn Llyfrgell Genedlaethol Cymru, a’r catalog yn ei disgrifio fel rhestr o 1943 o Gymry yng ngwersyll caethiwo Stanley." + _c("nlw-f"),
    "## Gŵyl Ddewi, 1 Mawrth 1943",
    "Yna daeth y cyntaf o Fawrth 1943. Cynhaliodd Cymdeithas Dewi Sant ei chinio Gŵyl Ddewi y tu mewn i’r gwersyll." + _c("nlw-ms", "sds"),
    "Roedd cerddoriaeth yn rhan o’r diwrnod. Mae hanes y Gymdeithas ei hun yn cofnodi i Ŵyl Ddewi gael ei chadw yn y gwersyll gyda cherddoriaeth gan y Côr Meibion Cymreig, filoedd o filltiroedd o Gymru." + _c("sds"),
    "!! st-choir",
    "Aeth y côr â chanu Cymru i ochr arall y byd. Canodd y Côr Meibion Cymreig yn y gwersyll, ac mae Côr Meibion Cymreig yn dal i ganu yn Hong Kong: mae Helena Lopes yn ei ddilyn dros drosglwyddo 1997." + _c("sds", "lopes"),
    "-> story-male-voice-choirs.html | Corau Meibion Cymru",
    "Daeth papurau’r diwrnod hwnnw adref. Cedwir cofnodion y cyfarfod, rhestr o’r aelodau a rhaglen a lofnodwyd gan y rhai a oedd yno gyda’i gilydd fel NLW MS 11541B yn Llyfrgell Genedlaethol Cymru." + _c("nlw-ms"),
    "## Iaith y Nefoedd",
    "Arweinydd y côr oedd y Parchedig Richards, o Faesyfed. Gwnaeth fwy nag arwain. Rhoddodd wersi Cymraeg i unrhyw un yn y gwersyll a fynnai ddysgu’r hyn y mae hanes y Gymdeithas ei hun yn ei alw’n ‘iaith y nefoedd’." + _c("sds"),
    "Mewn gwersyll o newyn a gorlenwi, eisteddodd dynion a menywod i ddysgu Cymraeg. Dysgwyd a siaradwyd iaith Cymru yn Stanley, a rhoddodd y Cymry a gaethiwyd yno hi’n rhodd i eraill." + _c("sds", "h42", "amo"),
    "## Sut y Daliodd y Gwersyll Ati, 1943–1945?",
    "Mae rhestr Llywyddion y Gymdeithas yn rhedeg ymlaen drwy’r rhyfel: D. Morgan Richards ar gyfer 1941 a 1942, ac E. I. Wynne Jones ar gyfer 1943, blwyddyn y cinio Gŵyl Ddewi yng ngwersyll Stanley." + _c('pres', 'nlw-ms'),
    "Prinhaodd y bwyd wrth i’r rhyfel fynd yn ei flaen. Ar 30 Tachwedd 1943 dywedodd gweinidog wrth Dŷ’r Cyffredin na allai’r dognau a roddai Japan gadw’r caethion mewn iechyd rhesymol dros gyfnod hir, ac atgoffodd llywodraeth Prydain Japan y câi ei dal yn gyfrifol am y canlyniadau." + _c('h43n'),
    "Cadwodd y caethion eu hysbryd. Cofiai Wendy Rossini, nyrs a gaethiwyd yn y gwersyll, fel y codai ambell gyngerdd galonnau pawb, ac mae dyddiadur un o’r caethion o’r haf olaf yn cofnodi gwasanaethau hwyrol a darlithoedd. Ni chiliodd y perygl yn llwyr: ar 16 Ionawr 1945, yn ystod cyrch awyr gan America, trawodd bom Fyngalo C a lladd pedwar ar ddeg o bobl." + _c('ssc'),
    "## Rhyddid, Awst 1945",
    "Daeth y diwedd ym mis Awst 1945. Ildiodd Japan ar 15 Awst, ac ar 18 Awst codwyd Jac yr Undeb mawr ar y Peak yn Hong Kong wrth i awdurdodau Japan addo trosglwyddo’r drefedigaeth yn ôl i weinyddiaeth Brydeinig." + _c('ssc'),
    "Rhyddhawyd y gwersyll ar ddiwedd y rhyfel yn y Dwyrain Pell. Ar 30 Awst 1945 cyrhaeddodd y Llyngesydd C. H. J. Harcourt gyda Llynges Brydeinig y Môr Tawel. Y prynhawn hwnnw ymwelodd â gwersyll Stanley, a chodwyd Jac yr Undeb yno yn ei ŵydd." + _c("ssc"),
    "Roedd Harcourt wedi dod i mewn i Hong Kong am un ar ddeg y bore hwnnw, a chyhoeddodd Llywodraeth Hong Kong ei hysbysiad cyntaf ers prynhawn 25 Rhagfyr 1941. Gwelodd y caethion, cofiai Wendy Rossini, longau ar y gorwel ac awyrennau uwchben, a chyn hir llifodd dynion iach o’r Fyddin, y Llynges, yr Awyrlu, y gwasanaethau meddygol a’r wasg i mewn i’r gwersyll." + _c('ssc'),
    "Llofnodwyd ildio ffurfiol lluoedd Japan yn Hong Kong yn Nhŷ’r Llywodraeth ar 16 Medi 1945." + _c("ssc") + " Yn 1950 cysegrwyd Capel St Stephen yn y coleg er cof am y rhai a fu farw yn y gwersyll." + _c("amo"),
    "## Y Gymdeithas yn Byw",
    "Daeth Cymdeithas Dewi Sant drwy’r rhyfel. Fe’i hailsefydlwyd yn 1946, a chododd ei haelodaeth i bron dau gant." + _c("nlw-f"),
    "Llywydd cyntaf y Gymdeithas ar ei newydd wedd yn 1946 oedd E. I. Wynne Jones, yr un enw ag sydd ar y rhestr ar gyfer 1943, blwyddyn y cinio yng ngwersyll Stanley. Ar ei ôl daeth J. R. Jones yn 1947, I. R. Jones yn 1948 a Dr Alun Thomas yn 1949 a 1950." + _c('pres'),
    "Yn y blynyddoedd wedi’r rhyfel roedd ei swyddogion a’i haelodau’n cynnwys Llywodraethwr dros dro Hong Kong, Prif Ustus, Twrnai Cyffredinol, Postfeistr Cyffredinol ac uwch swyddogion y lluoedd." + _c("sds"),
    "Gofalai’r Gymdeithas am ei phobl ei hun. Helpai ei chronfa les Gymry mewn cyfyngder. Yr olaf i gael help oedd David Edmunds, a fu’n gweithio i siop Whiteways yn Shanghai er 1920. Yn 1972, yn 89 oed, cafodd ddod o China i Hong Kong gyda’i wraig Tsieineaidd a’u dwy ferch. Cynhaliodd y Gymdeithas y teulu am ddwy flynedd, nes iddynt ddychwelyd i’r Deyrnas Unedig ar 5 Mehefin 1974." + _c("sds"),
    "## Dros 1997 a Thu Hwnt",
    "Sut yr aeth y canu yn ei flaen? Yn 1978 daeth grŵp bach o aelodau’r Gymdeithas ynghyd i ffurfio côr i ganu yn y Ddawns Gymreig nesaf. Tyfodd y côr hwnnw, Côr Meibion Hong Kong, yn gôr adnabyddus yn ei hawl ei hun, gan ganu yn Nhŷ Opera Sydney ac yn Neuadd Albert Frenhinol a chanu gyda sêr ar ymweliad fel Syr Harry Secombe a Max Boyce." + _c('choir'),
    "Mae’n canu’n gyson yn Nawns Gŵyl Ddewi’r Gymdeithas, ac yn nawns Bangkok er 1983, gydag aelodau o fwy na dwsin o wledydd a chaneuon o’r Gymraeg i Swahili a Tsieinëeg. Cynhelir ei ymarferion bob nos Fawrth a bore Sadwrn yn Neuadd Li ger Eglwys Gadeiriol Sant Ioan yn Central." + _c('choir'),
    "Aeth Hong Kong i China yn 1997, ac aeth y gymuned Gymreig yn ei blaen. Mae Helena Lopes o Brifysgol Caerdydd, yng Nghylchgrawn Hanes Cymru yn 2026, yn dilyn Cymdeithas Dewi Sant a’r Côr Meibion Cymreig dros y trosglwyddo, ac yn gweld presenoldeb Cymreig yn Hong Kong sy’n nodedig am ei hirhoedledd a’i gysylltiadau ar draws y byd." + _c("lopes"),
    "Heddiw mae’r Gymdeithas yn rhoi i achosion da yn Hong Kong ac yng Nghymru, arian a godir yn bennaf yn ei Dawns Gŵyl Ddewi flynyddol, ac mae’n dal yn fan cyfarfod i Gymry Hong Kong ac i unrhyw un sy’n caru Cymru." + _c("sds"),
    "## Y Cofnodion yn Aberystwyth",
    "Ym mis Ionawr 1998 rhoddodd ysgrifennydd y Gymdeithas ei chofnodion i Lyfrgell Genedlaethol Cymru: saith bocs bach yn dal ei hanes a’i chyfansoddiad, rhestr 1943 o Stanley, ei swyddogion o 1946, ei llyfrau cofnodion o 1957 a phapurau ei Dawns Gŵyl Ddewi." + _c("nlw-f"),
    "Felly mae copi o restr Cymry Stanley, a luniwyd mewn caethiwed yn 1943, bellach yn gorffwys yn Aberystwyth, wrth ymyl papurau’r Ŵyl Ddewi a gadwasant yno." + _c("nlw-f", "nlw-ms"),
    "## Gŵyl Gymreig y Tu Ôl i’r Weiren",
    "Roedd Cymry gwersyll Stanley ymhell o gartref, yn newynog ac wedi’u cadw y tu ôl i weiren bigog. Lluniasant eu rhestr eu hunain, cadwasant Ŵyl Ddewi, canodd eu côr ganeuon Cymru, a dysgodd eu gweinidog Gymraeg i unrhyw un a ofynnai. Goroesodd eu Cymdeithas Dewi Sant y rhyfel, yr ymerodraeth a’r trosglwyddo, ac mae’n dal i gadw Gŵyl Ddewi bob blwyddyn, ac mae ei chân yn parhau yng Nghôr Meibion Hong Kong. Mae’r papurau a gadwasant yn y gwersyll yn ddiogel yn Llyfrgell Genedlaethol Cymru: cofnod o gymuned Gymreig a gadwodd ddydd ei chenedl, ei cherddoriaeth a’i hiaith yn fyw ar ochr arall y byd." + _c("nlw-f", "nlw-ms", "sds", "lopes", "choir"),
    "## Darllen Rhagor",
    "Yr hanes llawn yw Helena F. S. Lopes, ‘The Welsh in Twentieth-century Hong Kong: Community, Conflict, and Resilience’, yng Nghylchgrawn Hanes Cymru 33 (2026), sydd ar gael am ddim yn archif agored Prifysgol Caerdydd, ORCA. Mae Cymdeithas Dewi Sant Hong Kong yn adrodd ei hanes ei hun ar ei gwefan, ac mae catalog Llyfrgell Genedlaethol Cymru yn disgrifio cofnodion y Gymdeithas a phapurau Stanley." + _c("lopes", "lopes-ms", "sds", "nlw-f", "nlw-ms"),
]

STORY = dict(id="stanley-camp-welsh", era="modern", art="book", mins=11, figs=FIGS,
  people=[],
  places=[],
  links=[("welsh-overseas.html", "Wales overseas", "Cymru dros y môr"),
         ("story-wales-at-war.html", "Wales at War, 1939–1945", "Cymru yn y Rhyfel, 1939–1945"),
         ("story-male-voice-choirs.html", "The Welsh Male Voice Choirs", "Corau Meibion Cymru"),
         ("story-home-front-wales.html", "The Home Front in Wales", "Y Ffrynt Cartref yng Nghymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The Cymry held by the Japanese in Stanley internment camp, Hong Kong, drew up a list of their own people in 1943 and kept St David’s Day behind the wire, with a dinner, the Welsh Male Voice Choir, and the Reverend Richards of Radnor teaching Cymraeg to all who wished to learn. Their St David’s Society lives on, and their papers are in the National Library of Wales.",
  sumCy="Lluniodd y Cymry a gaethiwyd gan Japan yng ngwersyll caethiwo Stanley, Hong Kong, restr o’u pobl eu hunain yn 1943 a chadw Gŵyl Ddewi y tu ôl i’r weiren, gyda chinio, y Côr Meibion Cymreig, a’r Parchedig Richards o Faesyfed yn dysgu Cymraeg i bawb a fynnai ddysgu. Mae eu Cymdeithas Dewi Sant yn dal yn fyw, a’u papurau yn Llyfrgell Genedlaethol Cymru.",
  pEn=P_EN, pCy=P_CY)

# This file is read by src/kings_before_rome.py with the other lr_*.py long reads: STORY, CITES and WIRE (Welsh address,
# picture, related long reads and subjects for the filters on stories.html, src/related.py).
WIRE = {
    "stanley-camp-welsh": dict(cy_slug="cymry-gwersyll-stanley",
        picture="c:Old photographs of the Moelwyn Male Voice Party, 1907, and a Blaenau Ffestiniog choir (1472334).jpg",
        related=["wales-at-war", "male-voice-choirs", "home-front-wales"],
        subjects=["overseas", "modern", "language"], dwb=[],
        refs=[(_B, "Helena F. S. Lopes", "The Welsh in Twentieth-century Hong Kong: Community, Conflict, and Resilience",
               "The Welsh History Review 33 (1), 2026, pp. 115–142",
               "The full history of the Welsh in Hong Kong, the war, the camps and the St David’s Society.",
               "Hanes llawn y Cymry yn Hong Kong, y rhyfel, y gwersylloedd a Chymdeithas Dewi Sant.", _LOPES),
              (_W, "St David’s Society of Hong Kong", "Our Story (Ein Hanes)", "stdavidshongkong.com",
               "The Society’s own history, from 1911 to today.", "Hanes y Gymdeithas ei hun, o 1911 hyd heddiw.", _SDS),
              (_W, "National Library of Wales", "St David’s Society of Hong Kong Records (GB 0210 SDSHKONG)", "Archives and Manuscripts",
               "The Society’s records, with the 1943 list from Stanley.", "Cofnodion y Gymdeithas, gyda rhestr 1943 o Stanley.", _NLW_F),
              (_W, "National Library of Wales", "Cymdeithas Dewi Sant, Hong Kong, 1943 (NLW MS 11541B)", "Archives and Manuscripts",
               "The minutes, members and signed programme of St David’s Day 1943 in Stanley camp.",
               "Cofnodion, aelodau a rhaglen lofnodedig Gŵyl Ddewi 1943 yng ngwersyll Stanley.", _NLW_MS),
              (_O, "House of Commons", "Stanley Internment Camp, Hong Kong", "Hansard, 10 November 1942",
               "What Parliament was told of the camp in 1942.", "Yr hyn a ddywedwyd wrth y Senedd am y gwersyll yn 1942.", _H42)]),
}
