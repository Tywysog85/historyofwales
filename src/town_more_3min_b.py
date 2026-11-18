"""More for the town pages still under a three-minute read (Ifan, 18 November 2026). Loaded by src/town_long.py."""
CITES = {}
ADD = {}

_MORGAN_URL = "https://archive.org/stream/cu31924028086621/cu31924028086621_djvu.txt"
_MORGAN_BY = ("T. Morgan, Place-names of Wales (2nd ed., 1912)", "T. Morgan, Place-names of Wales (2il arg., 1912)")


def _morgan(key, en, cy):
    CITES[key] = dict(short=("Morgan, Place-names (1912)", "Morgan, Enwau lleoedd (1912)"), t="The Place-names of Wales",
                      by=_MORGAN_BY, note=(en, cy), url=_MORGAN_URL, lang="en")


_LLOYD1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_LLOYD2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LLOYD_BY = ("J. E. Lloyd, Longmans, Green, 1911", "J. E. Lloyd, Longmans, Green, 1911")
_BRUT = "https://maryjones.us/ctexts/brut_y_tywysogion.html"
_BRUT_BY = ("trans. John Williams ab Ithel, Rolls Series, 1860", "cyf. John Williams ab Ithel, Cyfres y Rolls, 1860")


def _lloyd(key, vol, en, cy):
    CITES[key] = dict(short=("Lloyd, History of Wales (1911)", "Lloyd, Hanes Cymru (1911)"),
                      t=f"A History of Wales from the Earliest Times to the Edwardian Conquest, vol. {vol}",
                      by=_LLOYD_BY, note=(en, cy), url=_LLOYD1 if vol == "I" else _LLOYD2, lang="en")


def _brut(key, en, cy):
    CITES[key] = dict(short=("Brut y Tywysogion", "Brut y Tywysogion"), t="Brut y Tywysogion, or The Chronicle of the Princes",
                      by=_BRUT_BY, note=(en, cy), url=_BRUT, lang="en")


# ---------------------------------------------------------------- Ystradgynlais
_morgan("t3b-morgan-ystrad",
        "Ystradgynlais: the ystrad, or vale, is said to have been the marriage portion that Gwynllyw (Gunleus), king of Gwent and father of St Cadog, received with his wife Gwladys, daughter of Brychan; others hold the church is St Mary’s and the true name Ystrad Gwrlais, ‘the vale of the rough-sounding brook’, from the stream that parts Brecknock from Glamorgan.",
        "Ystradgynlais: dywedir mai’r ystrad oedd y gwaddol priodas a gafodd Gwynllyw, brenin Gwent a thad Sant Cadog, gyda’i wraig Gwladys ferch Brychan; dywed eraill mai eglwys Fair yw hi ac mai Ystrad Gwrlais yw’r enw cywir, ‘ystrad y nant arw ei sŵn’, o’r nant sy’n gwahanu Brycheiniog a Morgannwg.")
CITES["t3b-pc-llangiwg"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Time Line, Llangiwg and neighbouring parishes",
    by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
    note=("In 1696 Richard Crowley had a lease to make iron at Ynysgedwyn, Ystradgynlais, though a casting found there bore the date 1612; in 1720 Crowley & Co owned the Ynysgedwyn works; in 1758–60 Thomas Pryce owned them, with a contract to supply the government with guns and shot; in 1798 the Swansea Canal was finished, sixteen miles from Swansea to Ystradgynlais.",
          "Yn 1696 cafodd Richard Crowley brydles i wneud haearn yn Ynysgedwyn, Ystradgynlais, er bod castin a gafwyd yno yn dwyn y dyddiad 1612; yn 1720 Crowley & Co oedd biau gwaith Ynysgedwyn; yn 1758–60 Thomas Pryce oedd biau’r gwaith, gyda chontract i gyflenwi gynnau ac ergydion i’r llywodraeth; yn 1798 gorffennwyd Camlas Abertawe, un filltir ar bymtheg o Abertawe i Ystradgynlais."),
    url="https://www.peoplescollection.wales/story/887041", lang="en")

ADD["town-ystradgynlais"] = dict(en=[
    "## The name",
    "Ystrad means a vale. An old account says this vale was the marriage portion that Gwynllyw, king of Gwent and father of St Cadog, received with his wife Gwladys, daughter of Brychan. Others give the name as Ystrad Gwrlais, ‘the vale of the rough-sounding brook’, from the stream that parts Brecknock from Glamorgan.[[cite:t3b-morgan-ystrad]]",
    "## Ynysgedwyn before David Thomas",
    "Iron was made at Ynysgedwyn long before 1817. Richard Crowley held a lease to make iron there in 1696, though a casting found on the site bears the date 1612, and Crowley and Company owned the works in 1720. In 1758–60 Thomas Pryce ran them under a contract to supply the government with guns and shot. In 1798 the Swansea Canal was finished, sixteen miles from Swansea to Ystradgynlais, to carry the iron and coal of the valley down to the sea.[[cite:t3b-pc-llangiwg]]",
    "## The miners on the bridge",
    "Josef Herman found his great subject here. He saw a group of miners coming home from work, outlined on a bridge against a copper-coloured sunset, and wrote that the image ‘filled me with certainty that this village was the right place for me’. In 1948 he made a derelict pop factory into a studio and home. His Miners mural for the Festival of Britain in 1951, painted on six panels each 29 feet by 14, is in the Glynn Vivian Art Gallery in Swansea. In 1962 he won the Gold Medal of the National Eisteddfod, and in June 2023 it was announced that Sardis, an empty chapel in the town, would become a gallery of his work.[[cite:g02-dwb-herman]]",
    "## Protheroe’s music",
    "Daniel Protheroe won prizes at the national eisteddfodau of Swansea and Merthyr Tydfil as a boy, and at nineteen he went to Scranton, Pennsylvania. He became a doctor of music, led choirs in Milwaukee and Chicago, wrote the books Arwain Corau and Nodau Damweiniol a D’rawyd, and composed the hymn tune ‘Bryn Calfaria’ and much choral music. He came home often to judge at the National Eisteddfod.[[cite:g02-dwb-protheroe]]",
], cy=[
    "## Yr enw",
    "Ystyr ystrad yw dyffryn. Dywed hen hanes mai’r ystrad hwn oedd y gwaddol priodas a gafodd Gwynllyw, brenin Gwent a thad Sant Cadog, gyda’i wraig Gwladys ferch Brychan. Mae eraill yn rhoi’r enw fel Ystrad Gwrlais, ‘ystrad y nant arw ei sŵn’, o’r nant sy’n gwahanu Brycheiniog a Morgannwg.[[cite:t3b-morgan-ystrad]]",
    "## Ynysgedwyn cyn David Thomas",
    "Roedd haearn yn cael ei wneud yn Ynysgedwyn ymhell cyn 1817. Roedd gan Richard Crowley brydles i wneud haearn yno yn 1696, er bod castin a gafwyd ar y safle yn dwyn y dyddiad 1612, a Crowley a’i Gwmni oedd biau’r gwaith yn 1720. Yn 1758–60 roedd Thomas Pryce yn ei redeg dan gontract i gyflenwi gynnau ac ergydion i’r llywodraeth. Yn 1798 gorffennwyd Camlas Abertawe, un filltir ar bymtheg o Abertawe i Ystradgynlais, i gludo haearn a glo’r cwm i lawr i’r môr.[[cite:t3b-pc-llangiwg]]",
    "## Y glowyr ar y bont",
    "Yma y cafodd Josef Herman ei destun mawr. Gwelodd griw o lowyr yn dod adref o’u gwaith, eu hamlinell ar bont yn erbyn machlud lliw copr, ac ysgrifennodd fod y ddelwedd wedi’i lenwi â sicrwydd mai’r pentref hwn oedd y lle iawn iddo. Yn 1948 trodd hen ffatri bop yn stiwdio ac yn gartref. Mae ei furlun Miners ar gyfer Gŵyl Prydain yn 1951, wedi’i beintio ar chwe phanel 29 troedfedd wrth 14 yr un, yn Oriel Gelf Glynn Vivian yn Abertawe. Yn 1962 enillodd Fedal Aur yr Eisteddfod Genedlaethol, ac ym Mehefin 2023 cyhoeddwyd y byddai Sardis, capel gwag yn y dref, yn troi’n oriel i’w waith.[[cite:g02-dwb-herman]]",
    "## Cerddoriaeth Protheroe",
    "Enillodd Daniel Protheroe wobrau yn eisteddfodau cenedlaethol Abertawe a Merthyr Tudful yn fachgen, ac yn bedair ar bymtheg aeth i Scranton, Pennsylvania. Daeth yn ddoethur mewn cerddoriaeth, arweiniodd gorau ym Milwaukee a Chicago, ysgrifennodd y llyfrau Arwain Corau a Nodau Damweiniol a D’rawyd, a chyfansoddodd y dôn ‘Bryn Calfaria’ a llawer o gerddoriaeth gorawl. Deuai adref yn aml i feirniadu yn yr Eisteddfod Genedlaethol.[[cite:g02-dwb-protheroe]]",
])

# ---------------------------------------------------------------- Presteigne
_morgan("t3b-morgan-presteigne",
        "Presteigne was anciently Llanandras, from the church of St Andrew; the English name means the priest’s town, almost the only Prest- name in Wales; Morgan thinks the priest was probably David Martin, bishop of St Davids at the end of the 1200s, a great benefactor who won for the people a weekly Saturday market and three fairs a year.",
        "Llanandras oedd enw Presteigne gynt, o eglwys Sant Andreas; ystyr yr enw Saesneg yw tref yr offeiriad, bron yr unig enw Prest- yng Nghymru; tybia Morgan mai’r offeiriad, yn ôl pob tebyg, oedd David Martin, esgob Tyddewi ar ddiwedd y 1200au, cymwynaswr mawr a enillodd i’r trigolion farchnad wythnosol ar y Sadwrn a thair ffair y flwyddyn.")

ADD["town-presteigne"] = dict(en=[
    "## Llanandras",
    "The Welsh name, Llanandras, comes from the church of St Andrew. The English name means the priest’s town, and it is almost the only place-name in Wales with that word in it. T. Morgan thought the priest was most likely David Martin, bishop of St Davids at the end of the 1200s, a great friend to the town who won for its people a weekly market on Saturdays and three fairs a year.[[cite:t3b-morgan-presteigne]]",
    "## The county town",
    "In 1542 Presteigne was chosen as the seat of the King’s Court of Great Sessions for Radnorshire, and for more than 400 years it was the legal seat of the county and its county town. Besides the Great Sessions, called the Assizes after 1830, it held the Quarter Sessions, where the magistrates tried lesser cases and ran the business of the county.[[cite:g26-judgeslodging]]",
    "## Haycock’s Shire Hall",
    "In 1826 the magistrates chose Edward Haycock of Shrewsbury to build a new Shire Hall, court and judge’s lodging on the site of the old gaol. It cost £5,570, and its court sat for the first time on 24 August 1829. The vaulted cells of the old gaol survive beneath it, and the building is listed Grade II*. Over the years it also held temperance lectures and brass band concerts, served as the officers’ mess of the Radnor Militia in 1865, and in 1874 held a fancy dress ball for the opening of the Presteigne railway.[[cite:g26-cadw-presteigne,g26-judgeslodging]]",
    "## The last assize",
    "After 1888 the new county council chose to meet at Llandrindod Wells, but the judges still came to Presteigne. The last of them, Mr Justice Mars-Jones, sat at the Autumn Assizes in October 1970, and the magistrates sat on for another twenty years. In the early 1990s the building was saved from decay, and it opened again as the museum it is today.[[cite:g26-judgeslodging]]",
], cy=[
    "## Llanandras",
    "Daw’r enw Cymraeg, Llanandras, o eglwys Sant Andreas. Ystyr yr enw Saesneg yw tref yr offeiriad, a dyma bron yr unig enw lle yng Nghymru â’r gair hwnnw ynddo. Tybiai T. Morgan mai’r offeiriad, yn fwyaf tebyg, oedd David Martin, esgob Tyddewi ar ddiwedd y 1200au, cyfaill mawr i’r dref a enillodd i’w phobl farchnad wythnosol ar y Sadwrn a thair ffair y flwyddyn.[[cite:t3b-morgan-presteigne]]",
    "## Y dref sirol",
    "Yn 1542 dewiswyd Llanandras yn sedd Llys Sesiwn Fawr y Brenin dros sir Faesyfed, ac am fwy na 400 mlynedd hi oedd sedd gyfreithiol y sir a’i thref sirol. Yn ogystal â’r Sesiwn Fawr, a elwid y Brawdlys wedi 1830, cynhaliai’r Sesiwn Chwarter, lle byddai’r ynadon yn profi achosion llai ac yn rhedeg busnes y sir.[[cite:g26-judgeslodging]]",
    "## Neuadd Sir Haycock",
    "Yn 1826 dewisodd yr ynadon Edward Haycock o Amwythig i godi Neuadd Sir, llys a llety barnwr newydd ar safle’r hen garchar. Costiodd £5,570, ac eisteddodd ei lys am y tro cyntaf ar 24 Awst 1829. Mae celloedd cromennog yr hen garchar yn goroesi oddi tano, ac mae’r adeilad wedi’i restru’n Radd II*. Dros y blynyddoedd bu hefyd yn lle i ddarlithoedd dirwest a chyngherddau band pres, yn ystafell fwyta swyddogion Milisia Maesyfed yn 1865, ac yn 1874 cynhaliwyd dawns wisg ffansi ynddo i ddathlu agor rheilffordd Llanandras.[[cite:g26-cadw-presteigne,g26-judgeslodging]]",
    "## Y brawdlys olaf",
    "Wedi 1888 dewisodd y cyngor sir newydd gyfarfod yn Llandrindod, ond daliai’r barnwyr i ddod i Lanandras. Yr olaf ohonynt, Mr Ustus Mars-Jones, a eisteddodd ym Mrawdlys yr Hydref yn Hydref 1970, a daliodd yr ynadon i eistedd yno am ugain mlynedd arall. Ar ddechrau’r 1990au achubwyd yr adeilad rhag dadfeilio, ac agorodd eto fel yr amgueddfa sydd yno heddiw.[[cite:g26-judgeslodging]]",
])

# ---------------------------------------------------------------- Llanfair Caereinion
_morgan("t3b-morgan-llanfair",
        "Llanfair Caereinion: Llanfair, a church dedicated to St Mary; caer, a fortress, and Einion, the name of the river by the town; the caer is an old British encampment about three miles from the town, parts of which can still be seen.",
        "Llanfair Caereinion: Llanfair, eglwys wedi’i chysegru i’r Santes Fair; caer, amddiffynfa, ac Einion, enw’r afon ger y dref; hen wersyll y Brythoniaid tua thair milltir o’r dref yw’r gaer, a gellir gweld rhannau ohono o hyd.")
_lloyd("t3b-lloyd-caereinion", "I",
       "Traces of Meifod’s place as the old church metropolis of its district are found as far afield as Llanfair Caereinion; Mathrafal, the principal seat of Powys and one of the three royal seats of Wales, stood above Meifod with the rolling hills of the great commote of Caereinion behind it, the heart of southern Powys, where its princes might find refuge in their direst need.",
       "Ceir olion lle Meifod fel hen fam-eglwys ei hardal mor bell â Llanfair Caereinion; safai Mathrafal, prif lys Powys ac un o dri llys brenhinol Cymru, uwchlaw Meifod, a bryniau tonnog cwmwd mawr Caereinion y tu ôl iddo, calon de Powys, lle gallai ei thywysogion gael lloches yn eu hangen mwyaf.")
_brut("t3b-brut-caereinion",
      "Under 1238, after all the princes of Wales swore fealty to Dafydd ap Llywelyn at Strata Florida, Dafydd took from his brother Gruffudd Arwystli, Ceri, Cyfeiliog, Mawddwy, Mochnant and Caereinion; under 1256, Llywelyn ap Gruffudd won the whole land of Gruffudd ap Gwenwynwyn except the castle of Trallwng, part of the Vale of Severn and a little of Caereinion.",
      "Dan 1238, wedi i holl dywysogion Cymru dyngu llw i Ddafydd ap Llywelyn yn Ystrad Fflur, cymerodd Dafydd oddi ar ei frawd Gruffudd Arwystli, Ceri, Cyfeiliog, Mawddwy, Mochnant a Chaereinion; dan 1256, enillodd Llywelyn ap Gruffudd holl dir Gruffudd ap Gwenwynwyn ac eithrio castell y Trallwng, rhan o Ddyffryn Hafren ac ychydig o Gaereinion.")

ADD["town-llanfair-caereinion"] = dict(en=[
    "## The name",
    "Llanfair is the church of St Mary. Caer is a fortress and Einion the river beside the town, and the caer is an old British camp about three miles away, parts of which can still be seen.[[cite:t3b-morgan-llanfair]]",
    "## The heart of Powys",
    "In the early church Meifod was the mother church of this part of Powys, and signs of its rule reach as far as Llanfair Caereinion. Just above Meifod stood Mathrafal, the chief seat of Powys and one of the three royal courts of Wales, and behind it rolled the hills of the great commote of Caereinion. J. E. Lloyd called it the heart of southern Powys, where its princes could find a refuge in their hour of greatest need.[[cite:t3b-lloyd-caereinion]]",
    "## Caereinion and the princes",
    "In 1238, when all the princes of Wales swore loyalty to Dafydd ap Llywelyn at Strata Florida, Caereinion was among the lands Dafydd took into his own hands. In 1256 Llywelyn ap Gruffudd won the whole land of Gruffudd ap Gwenwynwyn except the castle of Welshpool, part of the Vale of Severn and a little of Caereinion.[[cite:t3b-brut-caereinion]]",
    "## Saving the line",
    "On 18 July 1961 the railway’s first engine, The Earl, came back to the line, and spare carriages were found from an Admiralty line in Kent. When floods damaged the bridge over the Banwy in December 1964, gifts and the Royal Engineers put it right. Four balcony coaches came as a gift from the Zillertalbahn in the Austrian Tyrol in 1968, the line reopened to Sylfaen in 1972, a run of just over five miles from Llanfair, and in March 1974 the volunteers bought the railway outright from British Railways for £8,000.[[cite:g02-wllr-history]]",
], cy=[
    "## Yr enw",
    "Llanfair yw eglwys y Santes Fair. Ystyr caer yw amddiffynfa ac Einion yw’r afon ger y dref, a hen wersyll y Brythoniaid tua thair milltir i ffwrdd yw’r gaer, a gellir gweld rhannau ohono o hyd.[[cite:t3b-morgan-llanfair]]",
    "## Calon Powys",
    "Yn yr hen eglwys Meifod oedd mam-eglwys y rhan hon o Bowys, ac mae olion ei hawdurdod i’w cael mor bell â Llanfair Caereinion. Ychydig uwchlaw Meifod safai Mathrafal, prif lys Powys ac un o dri llys brenhinol Cymru, a thu ôl iddo codai bryniau cwmwd mawr Caereinion. Galwodd J. E. Lloyd ef yn galon de Powys, lle gallai ei thywysogion gael lloches yn awr eu hangen mwyaf.[[cite:t3b-lloyd-caereinion]]",
    "## Caereinion a’r tywysogion",
    "Yn 1238, pan dyngodd holl dywysogion Cymru lw o ffyddlondeb i Ddafydd ap Llywelyn yn Ystrad Fflur, roedd Caereinion ymhlith y tiroedd a gymerodd Dafydd i’w ddwylo ei hun. Yn 1256 enillodd Llywelyn ap Gruffudd holl dir Gruffudd ap Gwenwynwyn ac eithrio castell y Trallwng, rhan o Ddyffryn Hafren ac ychydig o Gaereinion.[[cite:t3b-brut-caereinion]]",
    "## Achub y lein",
    "Ar 18 Gorffennaf 1961 daeth injan gyntaf y rheilffordd, The Earl, yn ôl i’r lein, a chafwyd cerbydau sbâr o lein y Morlys yng Nghaint. Pan ddifrododd llifogydd y bont dros y Banw ym mis Rhagfyr 1964, rhoddion a’r Peirianwyr Brenhinol a’i hadferodd. Daeth pedwar cerbyd â balconi yn rhodd gan y Zillertalbahn yn Tyrol Awstria yn 1968, ailagorodd y lein i Sylfaen yn 1972, taith o ychydig dros bum milltir o Lanfair, ac ym Mawrth 1974 prynodd y gwirfoddolwyr y rheilffordd yn llwyr gan British Railways am £8,000.[[cite:g02-wllr-history]]",
])

# ---------------------------------------------------------------- Saundersfoot
ADD["town-saundersfoot"] = dict(en=[
    "## The harbour lights",
    "Sailing directions of 1884 describe how the harbour was worked. While there were eight feet of water in the entrance, a yellow ball was hoisted at the end of the south pier, and at night a red light was shown fifteen feet above high water.[[cite:g03-coflein-sfoot-harbour]]",
    "## The carpenter of St Bride’s Hill",
    "Bill Frost was a carpenter on the Heyn Castle estate, a deacon of his chapel and a fine musician, who founded the Saundersfoot Male Voice Choir. It is told that in the winter of 1876 a gale lifted him several yards into the air as he carried a long plank, and from then on flight was his great study. His design was registered on 25 October 1894. He built the machine in the workshop of his house on St Bride’s Hill: over thirty feet long, of bamboo, canvas and wire, with bags of hydrogen to help lift it and two reversible fans.[[cite:g03-bbc-frost]]",
    "## September 1896",
    "Frost and many in the village held that he flew on or about 24 September 1896, for some 500 yards, until the undercarriage caught in a tree and he came down in a field. The Tenby and County News of 30 September 1896 carried the headline ‘GREAT STORM’, the storm that broke the machine to pieces though it was tied to a tree. The people of Saundersfoot can still point to the field where it flew and the tree it struck.[[cite:g03-bbc-frost,g03-spectator-frost]]",
    "## ‘I walked alone’",
    "Frost offered his plans to the War Office, and the reply, as it was remembered, said that the nation did not intend to adopt aerial navigation as a means of warfare. Without money to begin again, he let his patent lapse after four years. He died in March 1935, nearly ninety and blind, and everyone who knew him held him the most truthful of men. In old age he said: ‘I could ask no one for advice, I had no books to refer to … I walked alone.’[[cite:g03-bbc-frost,g03-spectator-frost]]",
], cy=[
    "## Goleuadau’r harbwr",
    "Mae cyfarwyddiadau hwylio 1884 yn disgrifio sut y gweithid yr harbwr. Tra bod wyth troedfedd o ddŵr yn y fynedfa, codid pêl felen ar ben y pier deheuol, a’r nos dangosid golau coch bymtheg troedfedd uwchlaw’r penllanw.[[cite:g03-coflein-sfoot-harbour]]",
    "## Saer Bryn Sant Ffraid",
    "Saer ar stad Heyn Castle oedd Bill Frost, diacon yn ei gapel a cherddor medrus, a sefydlodd Gôr Meibion Saundersfoot. Dywedir i storm ei godi sawl llathen i’r awyr yng ngaeaf 1876 wrth iddo gario planc hir, ac o hynny ymlaen hedfan oedd ei brif astudiaeth. Cofrestrwyd ei gynllun ar 25 Hydref 1894. Adeiladodd y peiriant yng ngweithdy ei dŷ ar Fryn Sant Ffraid: dros ddeg troedfedd ar hugain o hyd, o fambŵ, cynfas a gwifren, gyda bagiau o hydrogen i’w helpu i godi a dwy wyntyll a droai’r ddwy ffordd.[[cite:g03-bbc-frost]]",
    "## Medi 1896",
    "Daliai Frost a llawer yn y pentref iddo hedfan ar 24 Medi 1896 neu tua hynny, am ryw 500 llath, nes i’r olwynion fachu mewn coeden a daeth i lawr mewn cae. Roedd gan y Tenby and County News ar 30 Medi 1896 y pennawd ‘GREAT STORM’, y storm a chwalodd y peiriant yn ddarnau er ei fod wedi’i glymu wrth goeden. Gall pobl Saundersfoot ddangos o hyd y cae lle hedfanodd a’r goeden a drawodd.[[cite:g03-bbc-frost,g03-spectator-frost]]",
    "## ‘Cerddais ar fy mhen fy hun’",
    "Cynigiodd Frost ei gynlluniau i’r Swyddfa Ryfel, ac yn ôl y cof dywedodd yr ateb nad oedd y genedl yn bwriadu mabwysiadu mordwyo awyrol fel modd i ryfela. Heb arian i ddechrau eto, gadawodd i’w batent ddod i ben ar ôl pedair blynedd. Bu farw ym Mawrth 1935, bron yn naw deg ac yn ddall, a daliai pawb a’i hadwaenai mai ef oedd y geirwiraf o ddynion. Yn ei henaint dywedodd: ‘Ni allwn ofyn cyngor gan neb, nid oedd gennyf lyfrau i droi atynt … cerddais ar fy mhen fy hun.’[[cite:g03-bbc-frost,g03-spectator-frost]]",
])

_LBS_BY = ("S. Baring-Gould and J. Fisher, Honourable Society of Cymmrodorion, 1907–13", "S. Baring-Gould a J. Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–13")


def _lbs(key, vol, en, cy, url=None):
    CITES[key] = dict(short=("Lives of the British Saints", "Lives of the British Saints"),
                      t=f"The Lives of the British Saints, vol. {vol}", by=_LBS_BY, note=(en, cy),
                      url=url or "https://archive.org/details/livesofbritishsa0%dbariuoft" % {"I": 1, "II": 2, "III": 3, "IV": 4}[vol], lang="en")


_WCD_URL = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"


def _wcd(key, en, cy):
    CITES[key] = dict(short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
                      t="A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000",
                      by=("P. C. Bartrum, National Library of Wales, 1993", "P. C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
                      note=(en, cy), url=_WCD_URL, lang="en")


_BRUT_ITHEL = "https://archive.org/stream/brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt"


def _brut_ithel(key, en, cy):
    CITES[key] = dict(short=("Brut y Tywysogion (1860)", "Brut y Tywysogion (1860)"), t="Brut y Tywysogion, or The Chronicle of the Princes",
                      by=_BRUT_BY, note=(en, cy), url=_BRUT_ITHEL, lang="en")


# ---------------------------------------------------------------- Llanrhaeadr-ym-Mochnant
_morgan("t3b-morgan-llanrhaeadr",
        "Llanrhaiadr-yn-Mochnant: rhaeadr, a waterfall; Mochnant is read by some as the swift brook, by others as the valley of swine, from the old belief that the place once abounded with wild hogs, which Morgan thinks the more likely; Dr William Morgan, first translator of the Bible into Welsh, was vicar of the place.",
        "Llanrhaeadr-ym-Mochnant: rhaeadr, rhaeadr ddŵr; mae rhai’n darllen Mochnant fel y nant chwim, eraill fel cwm y moch, o’r hen gred fod baeddod gwyllt yn y lle gynt, a dyna’r tebycaf ym marn Morgan; yr oedd Dr William Morgan, cyfieithydd cyntaf y Beibl i’r Gymraeg, yn ficer yno.")
_wcd("t3b-wcd-doewan",
     "Doewan is the correct form of the name, as found in the calendars; he is the saint of Llanrhaeadr-ym-Mochnant, commemorated on 13 July; the name is found often in the poetry of Tudur Aled; the cloudberry of the Berwyn is sometimes called mwyar Doewan; he first appears as a son of Brychan in Peniarth MS 127 (c. 1510).",
     "Doewan yw ffurf gywir yr enw, fel y’i ceir yn y calendrau; ef yw sant Llanrhaeadr-ym-Mochnant, a chedwir ei ŵyl ar 13 Gorffennaf; ceir yr enw’n aml yng ngwaith Tudur Aled; gelwir mwyar y Berwyn weithiau’n fwyar Doewan; mae’n ymddangos gyntaf fel mab i Frychan yn llawysgrif Peniarth 127 (tua 1510).")
_brut_ithel("t3b-brut-mochnant",
            "Under 1165: Iorwerth Goch ap Maredudd was driven from his land in Mochnant by the two Owains, who divided Mochnant between them: Mochnant above the waterfall (Rhaeadr) came to Owain Cyfeiliog, and Mochnant below it to Owain Fychan.",
            "Dan 1165: gyrrwyd Iorwerth Goch ap Maredudd o’i dir ym Mochnant gan y ddau Owain, a rannodd Fochnant rhyngddynt: daeth Mochnant Uwch Rhaeadr i Owain Cyfeiliog, a Mochnant Is Rhaeadr i Owain Fychan.")
_lloyd("t3b-lloyd-mochnant", "II",
       "In all the lists of commotes Mochnant above Rhaeadr is separated from Mochnant below Rhaeadr, the one in Powys Wenwynwyn and the other in Powys Fadog, so the division of 1166 must have been lasting.",
       "Ym mhob rhestr o gymydau gwahenir Mochnant Uwch Rhaeadr oddi wrth Fochnant Is Rhaeadr, y naill ym Mhowys Wenwynwyn a’r llall ym Mhowys Fadog, felly rhaid bod rhaniad 1166 wedi para.")

ADD["town-llanrhaeadr-ym-mochnant"] = dict(en=[
    "## The name",
    "Rhaeadr is a waterfall. Mochnant has been read as the swift brook, but T. Morgan preferred the valley of swine, from the old belief that wild hogs once filled the place.[[cite:t3b-morgan-llanrhaeadr]]",
    "## Doewan",
    "The saint of the church is Dogfan, whose name is found in the old calendars as Doewan. He is remembered on 13 July, and he first appears as a son of Brychan in a manuscript of about 1510. The poet Tudur Aled named him often in his verse, and the cloudberry that grows on the Berwyn is sometimes called mwyar Doewan, Doewan’s berries.[[cite:t3b-wcd-doewan]]",
    "## Above and below the waterfall",
    "In 1165, says Brut y Tywysogion, two princes of Powys, Owain Cyfeiliog and Owain Fychan, shared Mochnant between them. Mochnant above the waterfall went to Owain Cyfeiliog, and Mochnant below it to Owain Fychan. The line held: in every later list of commotes Mochnant Uwch Rhaeadr belongs to southern Powys, Powys Wenwynwyn, and Mochnant Is Rhaeadr to northern Powys, Powys Fadog, with the little river Rhaeadr as the border.[[cite:t3b-brut-mochnant,t3b-lloyd-mochnant]]",
    "## The church through the ages",
    "In the Norwich Taxation of 1254 the church is written as ‘Ecclesia de Llanraeader’, valued at £2 13s 4d. It may have been enlarged in the 1300s, when the chancel was lengthened and two aisles added, and the upper part of the tower is of the 1700s. When Glynne recorded it in 1850 the side aisles were being used as a school and a hearse house. W. H. Spaull restored it in 1879–82 at a cost of £1,778, and a new organ came in 1906.[[cite:g02-cpat-llanrhaeadr-church]]",
], cy=[
    "## Yr enw",
    "Ystyr rhaeadr yw rhaeadr ddŵr. Darllenwyd Mochnant fel y nant chwim, ond gwell gan T. Morgan oedd cwm y moch, o’r hen gred fod baeddod gwyllt yn llenwi’r lle gynt.[[cite:t3b-morgan-llanrhaeadr]]",
    "## Doewan",
    "Sant yr eglwys yw Dogfan, a geir yn yr hen galendrau fel Doewan. Cedwir ei ŵyl ar 13 Gorffennaf, ac mae’n ymddangos gyntaf fel mab i Frychan mewn llawysgrif o tua 1510. Enwodd y bardd Tudur Aled ef yn aml yn ei gerddi, a gelwir mwyar y Berwyn weithiau’n fwyar Doewan.[[cite:t3b-wcd-doewan]]",
    "## Uwch ac is y rhaeadr",
    "Yn 1165, medd Brut y Tywysogion, rhannodd dau dywysog o Bowys, Owain Cyfeiliog ac Owain Fychan, Fochnant rhyngddynt. Aeth Mochnant uwch y rhaeadr i Owain Cyfeiliog, a Mochnant is y rhaeadr i Owain Fychan. Parhaodd y ffin: ym mhob rhestr ddiweddarach o gymydau mae Mochnant Uwch Rhaeadr yn perthyn i dde Powys, Powys Wenwynwyn, a Mochnant Is Rhaeadr i ogledd Powys, Powys Fadog, gydag afon fach Rhaeadr yn ffin.[[cite:t3b-brut-mochnant,t3b-lloyd-mochnant]]",
    "## Yr eglwys ar hyd yr oesoedd",
    "Yn Nhrethiad Norwich 1254 ysgrifennir yr eglwys fel ‘Ecclesia de Llanraeader’, gwerth £2 13s 4c. Efallai iddi gael ei hehangu yn y 1300au, pan estynnwyd y gangell ac ychwanegu dwy ystlys, ac o’r 1700au y daw rhan uchaf y tŵr. Pan gofnododd Glynne hi yn 1850 roedd yr ystlysau’n cael eu defnyddio fel ysgol ac fel tŷ hers. Adferwyd hi gan W. H. Spaull yn 1879–82 am £1,778, a daeth organ newydd yn 1906.[[cite:g02-cpat-llanrhaeadr-church]]",
])

# ---------------------------------------------------------------- Neyland
_morgan("t3b-morgan-neyland",
        "Neyland: the old Norman name was Nayland, from the word for an island with an n put in front, as in Narberth and Nash; there is a Nayland in Suffolk and a Nyland in Somerset; the people, striving to keep up with their neighbours at Milford, dropped the old name and called the place New Milford.",
        "Neyland: yr hen enw Normanaidd oedd Nayland, o’r gair am ynys ag n o’i flaen, fel yn Narberth a Nash; ceir Nayland yn Suffolk a Nyland yng Ngwlad yr Haf; gollyngodd y trigolion yr hen enw, gan ymgiprys â’u cymdogion yn Aberdaugleddau, a galw’r lle yn New Milford.")

ADD["town-neyland"] = dict(en=[
    "## The old village",
    "Before the railway, Neyland was a village of cottages, two chapels and two inns on the northern shore of Milford Haven, in the parish of Llanstadwell, with a salt refinery and a shipyard. Most of it was levelled by the railway company in 1855–56. T. Morgan took the old name, Nayland, to come from the word for an island with an n put in front, as in Narberth.[[cite:g03-neyland-history,t3b-morgan-neyland]]",
    "## A railway boomtown",
    "In the spring of 1857 a huge pontoon designed by Brunel was launched, to carry passengers and livestock to and from Ireland, and the South Wales Hotel opened in 1858. The people of Llanstadwell parish grew to 1,045 by 1861, as the Picton Castle and Lawrenny estates let land for houses and four new chapels went up. Men worked on the railway, in the mackerel season, as shipwrights in the Royal Dockyard at Pembroke Dock, and in the Great Western Railway’s own works at Neyland, which once had about 200 men. In October 1900 Neyland became an urban district.[[cite:g03-neyland-history]]",
    "## Fish and the promenade",
    "After the Irish boats left in 1906 the town found new work. On 16 November 1908 an ice factory and fish market opened, and the same year brought street lighting. Before the First World War came the promenade, the Church Lakes Bridge in 1911 and the first town guide in 1913. Many Neyland men served in that war, and their memorial was unveiled in December 1930.[[cite:g03-neyland-history]]",
    "## The last train",
    "The Royal Air Force at Pembroke Dock and the Second World War brought new life, and the town council built many homes after 1945. In June 1964 the last train left Neyland, after a brave campaign to save the 108-year-old line. Since 1988 the Brunel Festival has filled a week each year with events for the whole town.[[cite:g03-neyland-history]]",
], cy=[
    "## Yr hen bentref",
    "Cyn y rheilffordd, pentref o fythynnod, dau gapel a dwy dafarn ar lan ogleddol Aberdaugleddau oedd Neyland, ym mhlwyf Llanstadwel, gyda phurfa halen ac iard longau. Chwalwyd y rhan fwyaf ohono gan gwmni’r rheilffordd yn 1855–56. Tybiai T. Morgan fod yr hen enw, Nayland, yn dod o’r gair am ynys ag n o’i flaen, fel yn Arberth.[[cite:g03-neyland-history,t3b-morgan-neyland]]",
    "## Tref ffyniant y rheilffordd",
    "Yng ngwanwyn 1857 lansiwyd pontŵn anferth a gynlluniwyd gan Brunel, i gludo teithwyr ac anifeiliaid i Iwerddon ac yn ôl, ac agorodd Gwesty De Cymru yn 1858. Tyfodd poblogaeth plwyf Llanstadwel i 1,045 erbyn 1861, wrth i stadau Castell Pictwn a Lawrenny osod tir i godi tai a chodwyd pedwar capel newydd. Gweithiai’r dynion ar y rheilffordd, yn nhymor y macrell, fel seiri llongau yn Iard Longau Frenhinol Doc Penfro, ac yng ngwaith Rheilffordd y Great Western ei hun yn Neyland, a gyflogai tua 200 o ddynion ar un adeg. Ym mis Hydref 1900 daeth Neyland yn ddosbarth trefol.[[cite:g03-neyland-history]]",
    "## Pysgod a’r promenâd",
    "Wedi i longau Iwerddon adael yn 1906 cafodd y dref waith newydd. Ar 16 Tachwedd 1908 agorodd ffatri iâ a marchnad bysgod, a’r un flwyddyn daeth goleuadau stryd. Cyn y Rhyfel Byd Cyntaf daeth y promenâd, Pont Church Lakes yn 1911 a’r arweinlyfr cyntaf i’r dref yn 1913. Gwasanaethodd llawer o ddynion Neyland yn y rhyfel hwnnw, a dadorchuddiwyd eu cofeb ym mis Rhagfyr 1930.[[cite:g03-neyland-history]]",
    "## Y trên olaf",
    "Daeth yr Awyrlu Brenhinol yn Noc Penfro a’r Ail Ryfel Byd â bywyd newydd, a chododd cyngor y dref lawer o gartrefi wedi 1945. Ym Mehefin 1964 gadawodd y trên olaf Neyland, wedi ymgyrch ddewr i achub y lein 108 oed. Er 1988 mae Gŵyl Brunel yn llenwi wythnos bob blwyddyn â digwyddiadau i’r dref gyfan.[[cite:g03-neyland-history]]",
])

# ---------------------------------------------------------------- Pumsaint
_lbs("t3b-lbs-pumsaint", "III",
     "The Demetian Calendar (Cwrtmawr MS 44, 1500s) sets the festival of the Five Saints on All Saints’ Day: five brothers born at one birth, sons of Cynyr Farfwyn of Cynwyl Gaio, named Gwyn, Gwyno, Gwynoro, Celynin and Ceitho, Ceitho with his own feast on 5 August; Lewis Glyn Cothi names four of them in his ode to Caio; the Book of Llandaf calls them ‘Pimp Seint Kair Kaiau’; Llanpumsaint church and a former chapel called Pumsaint in Cynwyl Gaio are theirs. Carreg Pumsaint, a sandstone block three and a half feet high below the Ogofau, is told to bear the marks of their heads, pressed there by hail in a storm raised by an enchanter who carried them into the caverns, where they sleep until King Arthur returns; its hollows were also mortars where quartz was crushed for gold. A woman named Gweno passed beyond the forbidden rock in the cavern and was seen no more; Ffynnon Gweno was a healing well with crutches hung above it, and Clochdy Gweno a lone rock amid the gold workings.",
     "Mae Calendr Dyfed (llawysgrif Cwrtmawr 44, y 1500au) yn gosod gŵyl y Pumsaint ar Ŵyl yr Holl Saint: pum brawd a anwyd ar yr un enedigaeth, meibion Cynyr Farfwyn o Gynwyl Gaeo, sef Gwyn, Gwyno, Gwynoro, Celynin a Cheitho, a chan Geitho ei ŵyl ei hun ar 5 Awst; mae Lewys Glyn Cothi yn enwi pedwar ohonynt yn ei awdl i Gaeo; geilw Llyfr Llandaf hwy’n ‘Pimp Seint Kair Kaiau’; iddynt hwy y mae eglwys Llanpumsaint a hen gapel o’r enw Pumsaint yng Nghynwyl Gaeo. Dywedir bod Carreg Pumsaint, maen tywodfaen tair troedfedd a hanner o uchder islaw’r Ogofau, yn dwyn ôl eu pennau, a wasgwyd yno gan genllysg mewn storm a gododd dewin a’u cariodd i’r ogofâu, lle maent yn cysgu nes daw’r Brenin Arthur yn ôl; roedd ei phantiau hefyd yn forteri lle mâlid cwarts am aur. Aeth gwraig o’r enw Gweno heibio i’r graig waharddedig yn yr ogof ac ni welwyd hi mwy; ffynnon iacháu oedd Ffynnon Gweno, a baglau’n hongian uwch ei phen, a chraig unig yng nghanol y gweithfeydd aur yw Clochdy Gweno.",
     url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt")

ADD["town-pumsaint"] = dict(en=[
    "## The five saints",
    "Pumsaint means five saints. An old calendar of Dyfed, copied in the 1500s, says the five were brothers born at one birth, sons of Cynyr Farfwyn of Cynwyl Gaeo, and gives their names as Gwyn, Gwyno, Gwynoro, Celynin and Ceitho. Their feast was All Saints’ Day, and Ceitho had his own on 5 August. The poet Lewys Glyn Cothi named four of them in his ode to Caeo, and the Book of Llandaf calls them ‘Pimp Seint Kair Kaiau’. A chapel called Pumsaint once stood here in the parish of Cynwyl Gaeo, and the church of Llanpumsaint is theirs too.[[cite:t3b-lbs-pumsaint]]",
    "## Carreg Pumsaint",
    "Below the Ogofau stands Carreg Pumsaint, a block of sandstone three and a half feet high with round hollows on its sides. It is told that an enchanter who lived in the caverns raised a storm of thunder and hail as the five crossed the hill, and they laid their heads against the stone for shelter, so hard that the marks of their heads can be seen to this day. He carried them into the caverns, where they sleep, and they will wake when King Arthur returns. The miners also used its hollows as mortars to crush the quartz for gold.[[cite:t3b-lbs-pumsaint]]",
    "## Gweno",
    "Another story tells of a woman named Gweno who went beyond the rock that marked the limit of the cavern and was never seen again; on stormy nights at full moon her spirit is said to hang over the crag like a wreath of mist. Ffynnon Gweno was once famous for healing, with crutches hung above it, and Clochdy Gweno is a lone rock standing in the midst of the great gold workings.[[cite:t3b-lbs-pumsaint]]",
], cy=[
    "## Y pumsaint",
    "Ystyr Pumsaint yw pum sant. Dywed hen galendr o Ddyfed, a gopïwyd yn y 1500au, mai brodyr a anwyd ar yr un enedigaeth oedd y pump, meibion Cynyr Farfwyn o Gynwyl Gaeo, a rhydd eu henwau fel Gwyn, Gwyno, Gwynoro, Celynin a Cheitho. Gŵyl yr Holl Saint oedd eu gŵyl, a chan Geitho roedd ei ŵyl ei hun ar 5 Awst. Enwodd y bardd Lewys Glyn Cothi bedwar ohonynt yn ei awdl i Gaeo, a geilw Llyfr Llandaf hwy’n ‘Pimp Seint Kair Kaiau’. Safai capel o’r enw Pumsaint yma gynt ym mhlwyf Cynwyl Gaeo, ac iddynt hwy hefyd y mae eglwys Llanpumsaint.[[cite:t3b-lbs-pumsaint]]",
    "## Carreg Pumsaint",
    "Islaw’r Ogofau saif Carreg Pumsaint, maen tywodfaen tair troedfedd a hanner o uchder â phantiau crwn ar ei hochrau. Dywedir i ddewin a drigai yn yr ogofâu godi storm o daranau a chenllysg wrth i’r pump groesi’r bryn, a gosodasant eu pennau yn erbyn y maen i gysgodi, mor galed nes bod ôl eu pennau i’w weld hyd heddiw. Cariodd hwy i’r ogofâu, lle maent yn cysgu, a deffroant pan ddaw’r Brenin Arthur yn ôl. Defnyddiai’r mwynwyr ei phantiau hefyd fel morteri i falu’r cwarts am aur.[[cite:t3b-lbs-pumsaint]]",
    "## Gweno",
    "Mae stori arall am wraig o’r enw Gweno a aeth heibio i’r graig a nodai derfyn yr ogof ac ni welwyd hi byth wedyn; ar nosweithiau stormus pan fo’r lleuad yn llawn, dywedir bod ei hysbryd yn hofran dros y graig fel torch o niwl. Bu Ffynnon Gweno’n enwog gynt am iacháu, a baglau’n hongian uwch ei phen, a chraig unig yn sefyll yng nghanol y gweithfeydd aur mawr yw Clochdy Gweno.[[cite:t3b-lbs-pumsaint]]",
])

# ---------------------------------------------------------------- Llandrindod Wells
_morgan("t3b-morgan-llandrindod",
        "Llandrindod: its ancient name was Ffynnon Llwyn y Gog, the well of the cuckoo’s bush; in 1603 the church was dedicated to the Drindod, the Trinity, hence the name.",
        "Llandrindod: ei hen enw oedd Ffynnon Llwyn y Gog; yn 1603 cysegrwyd yr eglwys i’r Drindod, ac oddi yno y daw’r enw.")

ADD["town-llandrindod-wells"] = dict(en=[
    "## The name",
    "The old name of the place was Ffynnon Llwyn y Gog, the well of the cuckoo’s bush. The name Llandrindod, the church of the Trinity, came when the church was dedicated to the Trinity in 1603.[[cite:t3b-morgan-llandrindod]]",
    "## Six kinds of water",
    "The springs of Llandrindod gave lithia, saline, radium, sulphur, magnesium and chalybeate waters. When the Woolhope Club came in 1867 they found only a bare common and three hotels, with the lines of the new town cut in the turf. Once the whole railway from Shrewsbury to Swansea was open in 1868, visitors came in great numbers from the Midlands and the industrial north of England, and five great hotels, the Gwalia, the Metropole, Ye Wells, the Pump House and the Rock Park, took them in from March to November.[[cite:g02-cadw-llandrindodparks,g02-powys-llandrindod]]",
    "## A gift to the people",
    "The marble fountain on the chalybeate spring in Rock Park was given by the lord of the manor, and its words still read: ‘This fountain and the Free Chalybeate Spring was given for the use of the public by the Lord of the Manor, J. W. Gibson Watt Esq. 1879’. The trees of the park’s arboretum, wellingtonia, Japanese red cedar and Douglas fir among them, were planted from the 1870s, mostly by Thomas Heighway, tenant of the spa.[[cite:g02-cadw-llandrindodparks]]",
    "## The town of the spa",
    "In 1867 a ring of stones from the turnpike road was set up on the common, where the water carriers tied their donkeys, and in 1890 the town council made it a neater circle for visitors. Dr William Bowen Davis, one of the first doctors to live in the town, built Brynarlais in 1872 with a conservatory of tufa rock. The Radnorshire Museum was built in 1911 and the Pavilion in 1912. The council bought the park and spa in 1926, and the spa was used by the National Health Service from the 1950s until it closed in 1972.[[cite:g02-cadw-llandrindodparks]]",
], cy=[
    "## Yr enw",
    "Hen enw’r lle oedd Ffynnon Llwyn y Gog. Daeth yr enw Llandrindod, eglwys y Drindod, pan gysegrwyd yr eglwys i’r Drindod yn 1603.[[cite:t3b-morgan-llandrindod]]",
    "## Chwe math o ddŵr",
    "Rhoddai ffynhonnau Llandrindod ddyfroedd lithia, halen, radiwm, sylffwr, magnesiwm a haearn. Pan ddaeth Clwb Woolhope yno yn 1867 ni chawsant ond comin moel a thri gwesty, a llinellau’r dref newydd wedi’u torri yn y dywarchen. Unwaith yr agorodd y rheilffordd gyfan o Amwythig i Abertawe yn 1868, deuai ymwelwyr yn eu miloedd o Ganolbarth Lloegr a gogledd diwydiannol Lloegr, a phum gwesty mawr, y Gwalia, y Metropole, Ye Wells, y Pump House a’r Rock Park, a’u croesawai o fis Mawrth hyd fis Tachwedd.[[cite:g02-cadw-llandrindodparks,g02-powys-llandrindod]]",
    "## Rhodd i’r bobl",
    "Rhodd arglwydd y faenor oedd y ffynnon farmor ar y ffynnon haearn ym Mharc y Graig, ac mae ei geiriau i’w darllen o hyd: ‘This fountain and the Free Chalybeate Spring was given for the use of the public by the Lord of the Manor, J. W. Gibson Watt Esq. 1879’. Plannwyd coed gardd goed y parc, yn eu plith wellingtonia, cedrwydd coch Japan a ffynidwydd Douglas, o’r 1870au ymlaen, gan Thomas Heighway, tenant y sba, gan mwyaf.[[cite:g02-cadw-llandrindodparks]]",
    "## Tref y sba",
    "Yn 1867 codwyd cylch o gerrig o’r ffordd dyrpeg ar y comin, lle clymai cludwyr y dŵr eu hasynnod, ac yn 1890 gwnaeth cyngor y dref ef yn gylch twtiach i’r ymwelwyr. Cododd Dr William Bowen Davis, un o’r meddygon cyntaf i fyw yn y dref, Frynarlais yn 1872 gyda thŷ gwydr o graig twffa. Codwyd Amgueddfa Sir Faesyfed yn 1911 a’r Pafiliwn yn 1912. Prynodd y cyngor y parc a’r sba yn 1926, a defnyddiwyd y sba gan y Gwasanaeth Iechyd Gwladol o’r 1950au hyd nes iddi gau yn 1972.[[cite:g02-cadw-llandrindodparks]]",
])

# ---------------------------------------------------------------- Burry Port
_morgan("t3b-morgan-burry",
        "Burry Port adjoins the ancient village of Pembre, or Pen-bre, from pen, head, and bre, hill; the seaport is at the entrance of the river Burry, and the name Burry has been read in several ways, among them from burgh, a hill.",
        "Mae Porth Tywyn wrth ymyl hen bentref Pembre, o pen a bre, bryn; mae’r porthladd wrth fynedfa afon Burry, a darllenwyd yr enw Burry mewn sawl ffordd, yn eu plith o burgh, bryn.")

ADD["town-burry-port"] = dict(en=[
    "## Pen-bre",
    "Burry Port grew up beside the old village of Pembrey, Pen-bre, from pen, head, and bre, hill. Until the harbour was built the people of the district lived around Pembrey, and the town by the sea did not yet exist.[[cite:t3b-morgan-burry,g03-pbp-harbour]]",
    "## Building the harbour",
    "The harbour company had the backing of the Pemberton family and the advice of Captain John Wedge, a well-known seaman of the district. Its stone came from the quarry at Cwm Capel, known locally as Cwar Mac after the engineer William McKiernon, first by horse and cart and then by a tramroad still called the Tramway. When the first walls gave way, the canal engineer James Green drew new plans, and the east dock, a floating dock where larger ships could stay afloat at low tide, was finished by 1840.[[cite:g03-pbp-harbour]]",
    "## Ships of the port",
    "From 1897 tinplate went out with the coal, and copper and lead ore and pit-wood came in. Local firms gave their ships Welsh names, the Pembrey, the Pemscoe, Afon Gwili and Afon Dyfi, and sailed them to France, Spain and Ireland.[[cite:g03-pbp-harbour]]",
    "## A night at the Ashburnham",
    "Bad weather kept Amelia Earhart and her crew at Burry Port for the night, at the Ashburnham Hotel. Sir Arthur Whitten Brown, the first man to fly the Atlantic, came from Swansea to greet her but could not get through the crowds. Next morning she told the Llanelli Mercury that on the whole flight she had eaten only two oranges and six malted milk tablets, and she said: ‘How lovely your country is … To think that 48 hours ago I was in America and now I am in Wales!’[[cite:g03-bbc-earhart]]",
    "## Zinc",
    "In 1922 Fricker’s Metal Company bought the old copper works to make zinc oxide, about 2,000 tons a year in the 1920s. The works made zinc oxide of the highest grade, and it outlived many larger works elsewhere.[[cite:g03-pbp-copper]]",
], cy=[
    "## Pen-bre",
    "Tyfodd Porth Tywyn wrth ymyl hen bentref Pen-bre, o pen a bre, bryn. Hyd nes codi’r harbwr, o gwmpas Pen-bre y trigai pobl yr ardal, ac nid oedd y dref ger y môr yn bod eto.[[cite:t3b-morgan-burry,g03-pbp-harbour]]",
    "## Codi’r harbwr",
    "Roedd gan gwmni’r harbwr gefnogaeth teulu Pemberton a chyngor Capten John Wedge, morwr adnabyddus yn yr ardal. Daeth ei gerrig o’r chwarel yng Nghwm Capel, a elwir yn lleol yn Gwar Mac ar ôl y peiriannydd William McKiernon, yn gyntaf mewn ceffyl a chert ac yna ar dramffordd a elwir y Tramway o hyd. Pan roddodd y waliau cyntaf, lluniodd y peiriannydd camlesi James Green gynlluniau newydd, a gorffennwyd y doc dwyreiniol, doc arnofio lle gallai llongau mwy aros ar y dŵr pan fo’r llanw allan, erbyn 1840.[[cite:g03-pbp-harbour]]",
    "## Llongau’r porthladd",
    "O 1897 âi tunplat allan gyda’r glo, a deuai mwyn copr a phlwm a choed pwll i mewn. Rhoddai cwmnïau lleol enwau Cymreig i’w llongau, y Pembrey, y Pemscoe, Afon Gwili ac Afon Dyfi, a’u hwylio i Ffrainc, Sbaen ac Iwerddon.[[cite:g03-pbp-harbour]]",
    "## Noson yn yr Ashburnham",
    "Cadwodd tywydd garw Amelia Earhart a’i chriw ym Mhorth Tywyn dros nos, yng Ngwesty’r Ashburnham. Daeth Syr Arthur Whitten Brown, y dyn cyntaf i hedfan dros yr Iwerydd, o Abertawe i’w chyfarch ond methodd fynd drwy’r tyrfaoedd. Fore trannoeth dywedodd wrth y Llanelli Mercury mai dim ond dwy oren a chwe thabled llaeth brag a fwytaodd ar yr holl hedfan, a dywedodd: ‘Mor hyfryd yw eich gwlad … Meddyliwch, 48 awr yn ôl roeddwn yn America a nawr rwyf yng Nghymru!’[[cite:g03-bbc-earhart]]",
    "## Sinc",
    "Yn 1922 prynodd Fricker’s Metal Company yr hen waith copr i wneud sinc ocsid, tua 2,000 tunnell y flwyddyn yn y 1920au. Gwnâi’r gwaith sinc ocsid o’r radd uchaf, a goroesodd lawer o weithfeydd mwy mewn mannau eraill.[[cite:g03-pbp-copper]]",
])

# ---------------------------------------------------------------- Llandysul
_morgan("t3b-morgan-llandysul",
        "Llandyssul: Tysul, a descendant of Cunedda Wledig and a saint of the sixth century, to whom the church was dedicated; at Esgair Wen, a small farm in the parish, Christmas Evans was born on Christmas Day 1766.",
        "Llandysul: Tysul, un o ddisgynyddion Cunedda Wledig a sant o’r chweched ganrif, y cysegrwyd yr eglwys iddo; yn Esgair Wen, fferm fach yn y plwyf, y ganed Christmas Evans ddydd Nadolig 1766.")

ADD["town-llandysul"] = dict(en=[
    "## St Tysul’s church",
    "The church is named after Tysul, a saint of the 500s and, by the old pedigrees, a descendant of Cunedda Wledig.[[cite:t3b-morgan-llandysul]] It stands by the Teifi in a large churchyard and is of the 1200s to the 1400s, with a fine tall tower whose barrel vault of rubble is rare in Cardiganshire. Reset in the tower wall is an inscribed stone of Roman Britain, and in the north aisle are a medieval four-lobed font and an ancient stone carved with a cross, found near Coedfoel. The church is said to have been thatched until 1783.[[cite:g62-cadw-llandysul]]",
    "## Castell Hywel",
    "Samuel Lewis wrote in 1833 of mounds in the parish that were once crowned with small forts. One near the Clettwr marks a castle called Humphrey’s Castle, which was strengthened in 1150 by Hywel ab Owain Gwynedd, the prince and poet, and took from him the name Castell Hywel. Another, at Cil-y-graig, was said to be Castell Aber Einon, built by Maelgwn about 1205. A ford below the village is called Rhyd Owain, the people said, because Owain Gwynedd crossed the river there.[[cite:g02-chs-llandysul]]",
    "## The houses of the gentry",
    "Alltyrodin, the seat of John Lloyd, stood on a steep slope above the Clettwr, and its library held a valuable collection of Welsh genealogical manuscripts. The Lloyds had first lived at Castell Hywel. In 1833 the parish had chapels of the Independents, the Calvinistic and Wesleyan Methodists and the Unitarians, and on a hill above the church were the remains of a castle with a moated mound, held to be the seat of the old lords of Gwynionydd.[[cite:g02-chs-llandysul]]",
], cy=[
    "## Eglwys Tysul",
    "Enwyd yr eglwys ar ôl Tysul, sant o’r 500au ac, yn ôl yr hen achau, un o ddisgynyddion Cunedda Wledig.[[cite:t3b-morgan-llandysul]] Saif ger y Teifi mewn mynwent fawr ac mae’n dyddio o’r 1200au hyd y 1400au, gyda thŵr tal braf y mae ei gladdgell faril o rwbel yn brin yng Ngheredigion. Yn wal y tŵr gosodwyd carreg arysgrifenedig o Brydain Rufeinig, ac yn yr ystlys ogleddol mae bedyddfaen canoloesol pedair llabed a hen garreg â chroes wedi’i cherfio arni, a gafwyd ger Coedfoel. Dywedir bod to gwellt ar yr eglwys hyd 1783.[[cite:g62-cadw-llandysul]]",
    "## Castell Hywel",
    "Ysgrifennodd Samuel Lewis yn 1833 am domenni yn y plwyf a fu unwaith yn gaerau bach. Mae un ger y Clettwr yn nodi castell a elwid Castell Humphrey, a gryfhawyd yn 1150 gan Hywel ab Owain Gwynedd, y tywysog a’r bardd, a gafodd ei enw ganddo, Castell Hywel. Dywedid mai un arall, yng Nghil-y-graig, oedd Castell Aber Einon, a godwyd gan Faelgwn tua 1205. Gelwir rhyd islaw’r pentref yn Rhyd Owain, meddai’r bobl, am i Owain Gwynedd groesi’r afon yno.[[cite:g02-chs-llandysul]]",
    "## Tai’r boneddigion",
    "Safai Alltyrodin, cartref John Lloyd, ar lethr serth uwchlaw’r Clettwr, ac yn ei lyfrgell roedd casgliad gwerthfawr o lawysgrifau achau Cymreig. Yng Nghastell Hywel y bu’r teulu Lloyd yn byw gyntaf. Yn 1833 roedd gan y plwyf gapeli’r Annibynwyr, y Methodistiaid Calfinaidd a Wesleaidd a’r Undodiaid, ac ar fryn uwchlaw’r eglwys roedd olion castell â thomen a ffos o’i chwmpas, y credid ei fod yn llys hen arglwyddi Gwynionydd.[[cite:g02-chs-llandysul]]",
])

# ---------------------------------------------------------------- Lampeter
_morgan("t3b-morgan-lampeter", *("Llanbedr-pont-Stephan: the English name Lampeter is a form of Llanbedr; most writers take the Peter of the church to be the Apostle; the bridge seems to have been built early in the 1400s, for an old document names Ieuan David Llwyd ap David Ddu ap David Decka ap Steven as ‘the man who erected Lampeter bridge at his own expense’.",
          "Llanbedr Pont Steffan: ffurf ar Llanbedr yw’r enw Saesneg Lampeter; cymer y rhan fwyaf o awduron mai’r Apostol yw Pedr yr eglwys; ymddengys i’r bont gael ei chodi’n gynnar yn y 1400au, oherwydd mae hen ddogfen yn enwi Ieuan David Llwyd ap David Ddu ap David Decka ap Steven fel ‘y gŵr a gododd bont Llanbedr ar ei draul ei hun’."))
_lloyd("t3b-lloyd-lampeter", "II",
       "In 1137 Owain and Cadwaladr, sons of Gruffudd ap Cynan, came a third time into Ceredigion and, taking the eastern road, destroyed in turn the castles of Ystrad Meurig, Lampeter (if this was indeed ‘Stephen’s Castle’) and Castell Hywel, then called Humphrey’s Castle, then crossed the Teifi and took Carmarthen.",
       "Yn 1137 daeth Owain a Chadwaladr, meibion Gruffudd ap Cynan, i Geredigion am y drydedd waith a chan gymryd y ffordd ddwyreiniol dinistriasant yn eu tro gestyll Ystrad Meurig, Llanbedr (os hwn yn wir oedd ‘Castell Steffan’) a Chastell Hywel, a elwid bryd hynny’n Gastell Humphrey, cyn croesi’r Teifi a chipio Caerfyrddin.")

ADD["town-lampeter"] = dict(en=[
    "## Llanbedr and its bridge",
    "Lampeter is the English form of Llanbedr, the church of Peter, and most writers have taken this Peter to be the Apostle. The bridge that gave the town the rest of its name seems to have been built early in the 1400s, for an old document names Ieuan David Llwyd ap David Ddu ap David Decka ap Steven as ‘the man who erected Lampeter bridge at his own expense’.[[cite:t3b-morgan-lampeter]]",
    "## Stephen’s Castle",
    "In 1137 Owain Gwynedd and his brother Cadwaladr came into Ceredigion for the third time and, taking the eastern road, destroyed one after another the castles of Ystrad Meurig, Lampeter, which J. E. Lloyd took to be the ‘Stephen’s Castle’ of the chronicles, and Castell Hywel. They then crossed the Teifi and took Carmarthen itself.[[cite:t3b-lloyd-lampeter]]",
    "## The road of 1188",
    "Gerald’s party came to Pont Stephen from Cilgerran, passing Crug Mawr near Cardigan on their left, and after the sermon at Pont Stephen they rode on to spend the night at Strata Florida.[[cite:g02-gerald-pontstephen]]",
    "## Bishop Burgess",
    "Thomas Burgess became Bishop of St Davids in 1803 and at once began his reforms. He licensed four grammar schools whose pupils he would ordain after seven years, and gathered the money for the college at Lampeter. He took a great interest in Welsh life, and gave his patronage to the Welsh literary clergy of his day and to the Carmarthen eisteddfod of 1819.[[cite:g02-dwb-burgess]]",
    "## The college grows",
    "St David’s College first received money from the University Grants Committee in 1960 and joined the University of Wales in 1971. As the University of Wales Lampeter it was known for English, archaeology, Chinese, classics, history and theology, and later for philosophy, anthropology and creative writing. On 18 November 2010 it joined Trinity University College, Carmarthen, to form the University of Wales Trinity Saint David, under Lampeter’s Royal Charter of 1828.[[cite:g02-uwtsd-history]]",
], cy=[
    "## Llanbedr a’i bont",
    "Ffurf Saesneg ar Llanbedr, eglwys Pedr, yw Lampeter, ac mae’r rhan fwyaf o awduron wedi cymryd mai’r Apostol yw’r Pedr hwn. Ymddengys i’r bont a roddodd weddill ei henw i’r dref gael ei chodi’n gynnar yn y 1400au, oherwydd mae hen ddogfen yn enwi Ieuan David Llwyd ap David Ddu ap David Decka ap Steven fel ‘y gŵr a gododd bont Llanbedr ar ei draul ei hun’.[[cite:t3b-morgan-lampeter]]",
    "## Castell Steffan",
    "Yn 1137 daeth Owain Gwynedd a’i frawd Cadwaladr i Geredigion am y drydedd waith ac, ar hyd y ffordd ddwyreiniol, dinistriasant un ar ôl y llall gestyll Ystrad Meurig, Llanbedr, a gymerodd J. E. Lloyd i fod yn ‘Gastell Steffan’ y croniclau, a Chastell Hywel. Yna croesasant y Teifi a chipio Caerfyrddin ei hun.[[cite:t3b-lloyd-lampeter]]",
    "## Ffordd 1188",
    "Daeth cwmni Gerallt i Bont Steffan o Gilgerran, gan basio Crug Mawr ger Aberteifi ar y chwith, ac wedi’r bregeth ym Mhont Steffan marchogasant ymlaen i dreulio’r nos yn Ystrad Fflur.[[cite:g02-gerald-pontstephen]]",
    "## Yr Esgob Burgess",
    "Daeth Thomas Burgess yn Esgob Tyddewi yn 1803 a dechrau ar ei ddiwygiadau ar unwaith. Trwyddedodd bedair ysgol ramadeg yr ordeiniai eu disgyblion wedi saith mlynedd, a chasglodd yr arian i’r coleg yn Llanbedr. Roedd ganddo ddiddordeb mawr ym mywyd Cymru, a rhoddodd ei nawdd i glerigwyr llengar Cymreig ei ddydd ac i eisteddfod Caerfyrddin 1819.[[cite:g02-dwb-burgess]]",
    "## Twf y coleg",
    "Cafodd Coleg Dewi Sant arian gan Bwyllgor Grantiau’r Prifysgolion am y tro cyntaf yn 1960 ac ymunodd â Phrifysgol Cymru yn 1971. Fel Prifysgol Cymru Llanbedr Pont Steffan roedd yn adnabyddus am Saesneg, archaeoleg, Tsieinëeg, y clasuron, hanes a diwinyddiaeth, ac yn ddiweddarach am athroniaeth, anthropoleg ac ysgrifennu creadigol. Ar 18 Tachwedd 2010 ymunodd â Choleg Prifysgol y Drindod, Caerfyrddin, i ffurfio Prifysgol Cymru y Drindod Dewi Sant, dan Siarter Frenhinol Llanbedr o 1828.[[cite:g02-uwtsd-history]]",
])

# ---------------------------------------------------------------- Llandybie
_lbs("t3b-lbs-tybie", "IV",
     "Tybie was one of the unmarried daughters of Brychan, said to have been slain by the pagans at Llandybie; one tradition puts her death where the church stands, another at her holy well, under half a mile away, which sprang up that instant; at Gelli Forwynion, the Virgins’ Grove, she, her sister Lluan and others are said to have lived; Lluan, wife of Gafran and mother of Aedán mac Gabráin, had the chapel of Capel Llanlluan; Tybie had a cell, Cell Tybie, on the farm of Cae’r Groes, from where she could see the church; Dr John Jones, a native of the parish, gives her feast as 26 December, when a fair was held; the last of the wakes was the mock-mayor election at Christmas; an ode to Henry VII names her in the same line as St Non.",
     "Roedd Tybie yn un o ferched dibriod Brychan, a dywedir iddi gael ei lladd gan y paganiaid yn Llandybïe; dywed un traddodiad iddi farw lle mae’r eglwys, ac un arall wrth ei ffynnon sanctaidd, lai na hanner milltir i ffwrdd, a darddodd yr un funud; yng Ngelli Forwynion y dywedir iddi hi, ei chwaer Lluan ac eraill fyw; i Luan, gwraig Gafran a mam Aedán mac Gabráin, y cysegrwyd Capel Llanlluan; roedd gan Tybie gell, Cell Tybie, ar fferm Cae’r Groes, lle gallai weld yr eglwys; rhydd Dr John Jones, brodor o’r plwyf, ei gŵyl ar 26 Rhagfyr, pan gynhelid ffair; olion olaf yr ŵyl fabsant oedd ethol maer cellwair adeg y Nadolig; mae awdl i Harri VII yn ei henwi yn yr un llinell â Santes Non.",
     url="https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

ADD["town-llandybie"] = dict(en=[
    "## St Tybie",
    "Tybie, the saint of the church, was one of the daughters of Brychan, and she is said to have been slain at Llandybie by the pagans. One tradition places her death where the church now stands; another places it at her holy well, under half a mile away, which sprang up that very moment as a crystal spring. Near the well is the farm of Gelli Forwynion, the Virgins’ Grove, where she and her sister Lluan are said to have lived, and on the farm of Cae’r Groes was Cell Tybie, where she went to pray, within sight of the church.[[cite:t3b-lbs-tybie]]",
    "## Gŵyl Fabsant",
    "Dr John Jones, a native of the parish, gave her feast day as 26 December, when a fair was held in the village, and the last of the old wakes was the election of a mock mayor at Christmas. A poet praying for King Henry VII called on about a hundred saints to keep him, and named Tybie in the same line as St Non, mother of St David.[[cite:t3b-lbs-tybie]]",
    "## J. T. Job",
    "John Thomas Job was born at Sunny Hill in 1867, went to the village National School, Watcyn Wyn’s school at Ammanford and Trevecka College, and was a minister at Aberdare, at Bethesda and for twenty years at Fishguard. He won the chair of the National Eisteddfod in 1897, 1903 and 1918 and its crown in 1900, and the chair at the San Francisco eisteddfod of 1915. His hymns are in the Welsh Calvinistic Methodist hymn-book.[[cite:g03-dwb-jtjob]]",
    "## From Llandybie to Llangollen",
    "Of the 1944 Eisteddfod’s opening concert its records say: ‘there was an international atmosphere in the Eisteddfod from start to finish … the overseas visitors were given the opportunity to learn about Wales, its autonomy and its aspirations.’ The Llandybie experience helped inspire Harold Tudor to plan an international eisteddfod after the war, and it was held at Llangollen in 1947.[[cite:g03-lime-1944]]",
], cy=[
    "## Santes Tybie",
    "Roedd Tybie, santes yr eglwys, yn un o ferched Brychan, a dywedir iddi gael ei lladd yn Llandybïe gan y paganiaid. Mae un traddodiad yn gosod ei marwolaeth lle saif yr eglwys heddiw; mae un arall yn ei gosod wrth ei ffynnon sanctaidd, lai na hanner milltir i ffwrdd, a darddodd yr union funud honno yn ffynnon grisial. Ger y ffynnon mae fferm Gelli Forwynion, lle dywedir iddi hi a’i chwaer Lluan fyw, ac ar fferm Cae’r Groes roedd Cell Tybie, lle’r âi i weddïo, o fewn golwg i’r eglwys.[[cite:t3b-lbs-tybie]]",
    "## Gŵyl Fabsant",
    "Rhoddodd Dr John Jones, brodor o’r plwyf, ddydd ei gŵyl fel 26 Rhagfyr, pan gynhelid ffair yn y pentref, ac olion olaf yr hen ŵyl fabsant oedd ethol maer cellwair adeg y Nadolig. Galwodd bardd a weddïai dros y Brenin Harri VII ar ryw gant o saint i’w gadw, ac enwodd Tybie yn yr un llinell â Santes Non, mam Dewi Sant.[[cite:t3b-lbs-tybie]]",
    "## J. T. Job",
    "Ganed John Thomas Job yn Sunny Hill yn 1867, aeth i Ysgol Genedlaethol y pentref, i ysgol Watcyn Wyn yn Rhydaman ac i Goleg Trefeca, a bu’n weinidog yn Aberdâr, ym Methesda ac am ugain mlynedd yn Abergwaun. Enillodd gadair yr Eisteddfod Genedlaethol yn 1897, 1903 a 1918 a’i choron yn 1900, a’r gadair yn eisteddfod San Francisco 1915. Mae ei emynau yn llyfr emynau’r Methodistiaid Calfinaidd.[[cite:g03-dwb-jtjob]]",
    "## O Landybïe i Langollen",
    "Am gyngerdd agoriadol Eisteddfod 1944 dywed ei chofnodion fod awyrgylch rhyngwladol i’r Eisteddfod o’r dechrau i’r diwedd, ac i’r ymwelwyr o dramor gael cyfle i ddysgu am Gymru, ei hymreolaeth a’i dyheadau. Helpodd profiad Llandybïe i ysbrydoli Harold Tudor i drefnu eisteddfod ryngwladol wedi’r rhyfel, ac fe’i cynhaliwyd yn Llangollen yn 1947.[[cite:g03-lime-1944]]",
])

# ---------------------------------------------------------------- Llanddowror
CITES["t3b-teilo-dyfrwyr"] = dict(short=("Life of St Teilo (Book of Llandaf)", "Buchedd Teilo (Llyfr Llandaf)"), t="Vita Sancti Teliaui (Liber Landavensis), ed. and trans. J. R. Guy",
    by=("The Cult of Saints in Wales project, 2023", "Prosiect Cwlt y Seintiau yng Nghymru, 2023"),
    note=("Teilo found the seven sons of Cynwayw of Deugleddyf half alive in the river Taf, baptised them, brought them up and set them on his estate of Llandeilo, which came to be called Llanddowror (Lanndyfrguyr, ‘church enclosure of the water-men’), because they lived on fish, seven sent by God each day on a rock in the Taf called Llech Meneich, the Monks’ Stone; when Teilo visited, they found eight; later they went to Mathry, where they were called the Seven Saints of Mathry, and ended their lives at Cenarth Mawr.",
          "Cafodd Teilo saith mab Cynwayw o Ddaugleddau yn hanner byw yn afon Taf, eu bedyddio, eu magu a’u gosod ar ei ystad yn Llandeilo, a ddaeth i’w galw’n Llanddowror (Lanndyfrguyr, ‘llan y dyfrwyr’), am eu bod yn byw ar bysgod, saith a anfonid gan Dduw bob dydd ar graig yn y Taf a elwid Llech Meneich; pan ymwelodd Teilo, cawsant wyth; wedyn aethant i Fathri, lle’u gelwid yn Saith Sant Mathri, a gorffen eu hoes yng Nghenarth Mawr."),
    url="https://saints.wales/wp-content/uploads/2023/01/TeliauiLL.pdf", lang="en")
_lbs("t3b-lbs-dyfrwyr", "II",
     "The full form of Llanddowror in the Book of Llandaf is Lannteliau Lanndibrguir, which would become in modern Welsh Llandeilo Llanddyfrwyr; Llanddowror is a planing down of the second name; Dyfrwr, the water-man, was also the well-known name of St David, Dewi Ddyfrwr; the memory of the seven brothers belongs to Llanddowror, Cenarth and Mathry.",
     "Ffurf lawn Llanddowror yn Llyfr Llandaf yw Lannteliau Lanndibrguir, a fyddai’n troi’n Llandeilo Llanddyfrwyr mewn Cymraeg diweddar; talfyriad o’r ail enw yw Llanddowror; Dyfrwr hefyd oedd enw adnabyddus Dewi Sant, Dewi Ddyfrwr; perthyn cof y saith brawd i Landdowror, Cenarth a Mathri.",
     url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt")

ADD["town-llanddowror"] = dict(en=[
    "## The water-men",
    "The Life of St Teilo in the Book of Llandaf explains the name. Teilo, it tells, found seven baby brothers, the sons of Cynwayw of Daugleddau, half alive in the river Taf. He baptised them, brought them up, had them taught, and set them on his land at Llandeilo by the Taf. They lived on fish alone, and God sent seven to them every day on a rock in the river called Llech Meneich, the Monks’ Stone. So the people called them dyfrwyr, the water-men, and the place Llanddyfrwyr. When Teilo came to stay, they found eight fish on the rock. Later the brothers went to Mathry, where they were called the Seven Saints of Mathry, and they ended their days at Cenarth.[[cite:t3b-teilo-dyfrwyr]]",
    "## Llandeilo Llanddyfrwyr",
    "In the Book of Llandaf the full name is Lannteliau Lanndibrguir, which in modern Welsh would be Llandeilo Llanddyfrwyr, and Llanddowror is the second half worn down by time. Dyfrwr, the water-man, was also the name given to St David himself, Dewi Ddyfrwr.[[cite:t3b-lbs-dyfrwyr]]",
    "## Griffith Jones at Llanddowror",
    "On 22 September 1731 Griffith Jones wrote to the Society for Promoting Christian Knowledge proposing a ‘Welch School’ at Llanddowror. He trained the schoolmasters of his circulating schools here, held night schools for those who could not come by day, and wrote about thirty school books and other works. In 1764 a commissioner for Catherine II of Russia made a report on the schools, a sign of how far their fame had spread. His wife Margaret, sister of Sir John Philipps, died in 1755, and both lie in Llanddowror church.[[cite:pv-gjones-dwb]]",
], cy=[
    "## Y dyfrwyr",
    "Mae Buchedd Teilo yn Llyfr Llandaf yn egluro’r enw. Cafodd Teilo, meddai, saith brawd bach, meibion Cynwayw o Ddaugleddau, yn hanner byw yn afon Taf. Bedyddiodd hwy, eu magu, rhoi addysg iddynt, a’u gosod ar ei dir yn Llandeilo ger y Taf. Ar bysgod yn unig y byddent fyw, ac anfonai Duw saith iddynt bob dydd ar graig yn yr afon a elwid Llech Meneich. Felly galwodd y bobl hwy’n ddyfrwyr, a’r lle yn Llanddyfrwyr. Pan ddaeth Teilo i aros, cawsant wyth pysgodyn ar y graig. Wedyn aeth y brodyr i Fathri, lle’u gelwid yn Saith Sant Mathri, a gorffen eu dyddiau yng Nghenarth.[[cite:t3b-teilo-dyfrwyr]]",
    "## Llandeilo Llanddyfrwyr",
    "Yn Llyfr Llandaf yr enw llawn yw Lannteliau Lanndibrguir, sef Llandeilo Llanddyfrwyr mewn Cymraeg diweddar, a Llanddowror yw’r ail hanner wedi’i dreulio gan amser. Dyfrwr hefyd oedd yr enw a roddwyd ar Ddewi Sant ei hun, Dewi Ddyfrwr.[[cite:t3b-lbs-dyfrwyr]]",
    "## Griffith Jones yn Llanddowror",
    "Ar 22 Medi 1731 ysgrifennodd Griffith Jones at y Gymdeithas er Taenu Gwybodaeth Gristnogol yn cynnig ‘Welch School’ yn Llanddowror. Yma yr hyfforddai athrawon ei ysgolion cylchynol, cynhaliai ysgolion nos i’r rhai na allent ddod yn y dydd, ac ysgrifennodd ryw ddeg ar hugain o lyfrau ysgol a gweithiau eraill. Yn 1764 gwnaeth comisiynydd ar ran Catrin II o Rwsia adroddiad ar yr ysgolion, arwydd o ba mor bell yr aeth eu clod. Bu farw ei wraig Margaret, chwaer Syr John Philipps, yn 1755, ac mae’r ddau’n gorwedd yn eglwys Llanddowror.[[cite:pv-gjones-dwb]]",
])

# ---------------------------------------------------------------- Crymych
_morgan("t3b-morgan-crymych",
        "Crymych: the root crwm is found in crymlin and cromlech; the name may be a contraction of crwm-rhych, crwm, bending or crooked, and rhych, a ditch or trench.",
        "Crymych: ceir y gwreiddyn crwm yn crymlin a chromlech; gall yr enw fod yn dalfyriad o crwm-rhych, crwm, plyg neu gam, a rhych, ffos.")
CITES["t3b-pcnp-goldenroad"] = dict(short=("Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"), t="The Golden Road",
    by=("Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro"),
    note=("The Golden Road runs along the Preseli ridge, a route said to date back to the Neolithic, 5,000 years ago, and a main route for travellers to and from Ireland; Carn Menyn is traditionally the source of the stone of the inner ring of Stonehenge; within the Iron Age hillfort on Foeldrygarn are three cairns, older than the fort, which give the hill its name, ‘three cairns hill’.",
          "Mae’r Ffordd Aur yn rhedeg ar hyd cefn y Preseli, llwybr y dywedir ei fod yn dyddio o’r Oes Neolithig, 5,000 o flynyddoedd yn ôl, a phrif lwybr teithwyr i Iwerddon ac yn ôl; yn ôl traddodiad o Garn Menyn y daeth cerrig cylch mewnol Côr y Cewri; o fewn bryngaer Oes yr Haearn ar Foel Drygarn mae tair carnedd, hŷn na’r gaer, sy’n rhoi ei enw i’r bryn."),
    url="https://www.pembrokeshirecoast.wales/things-to-do/walking-in-the-park/web-walks/the-golden-road/", lang="en")
CITES["t3b-merrony-crymych"] = dict(short=("Merrony, The Conversation / Nation.Cymru", "Merrony, The Conversation / Nation.Cymru"), t="I discovered a Roman fort in Wales – it may hold the key to the ancient Welsh story of Macsen Wledig",
    by=("Mark Merrony, University of Oxford", "Mark Merrony, Prifysgol Rhydychen"),
    note=("In 2024 Mark Merrony saw earthworks of a Roman auxiliary fort, playing-card shaped and about three hectares, beside an almost certain Roman road near Crymych; one corner lies under the village; geophysics, trial digs and five trenches found floors, a granary floor, the rampart base, a rutted road, a kiln with Roman tile, a lead spindle-whorl, an iron stylus, a woodworking axe, a gaming counter and coins of the third and fourth centuries; he takes it for a timber fort probably set up in the campaign of Frontinus, AD 74–78, and links it with Cadair Facsen, the camp of Magnus Maximus (Macsen Wledig), placed on Frenni Fawr, a little over three kilometres to the north-east.",
          "Yn 2024 gwelodd Mark Merrony olion caer gynorthwyol Rufeinig, ar ffurf cerdyn chwarae a thua thri hectar, ger ffordd Rufeinig bron yn sicr yn ymyl Crymych; mae un gornel dan y pentref; cafwyd lloriau, llawr ysgubor, sail rhagfur, ffordd â rhychau olwynion, odyn a theils Rhufeinig, troellen blwm, pin ysgrifennu haearn, bwyell saer, cownter chwarae a darnau arian o’r drydedd a’r bedwaredd ganrif; cymer ef hi’n gaer bren a godwyd, yn ôl pob tebyg, yn ymgyrch Frontinus, OC 74–78, a’i chysylltu â Chadair Facsen, gwersyll Magnus Maximus (Macsen Wledig), a osodir ar Frenni Fawr, ychydig dros dri chilometr i’r gogledd-ddwyrain."),
    url="https://nation.cymru/feature/i-discovered-a-roman-fort-in-wales-it-may-hold-the-key-to-the-ancient-welsh-legend-of-macsen-wledig/", lang="en")
CITES["t3b-classicfm-harpist"] = dict(short=("Classic FM", "Classic FM"), t="Prince of Wales appoints new Royal Harpist",
    by=("Classic FM", "Classic FM"),
    note=("The post of Official Harpist to the Prince of Wales goes back a few centuries but lapsed in the reign of Queen Victoria; the Prince restored it in 2000 to foster musical talent in Wales; Catrin Finch, Jemima Phillips and Claire Jones held it before Hannah Stone, its fourth holder.",
          "Mae swydd Telynores Swyddogol Tywysog Cymru yn mynd yn ôl rai canrifoedd ond daeth i ben yn nheyrnasiad y Frenhines Victoria; adferodd y Tywysog hi yn 2000 i feithrin talent gerddorol yng Nghymru; bu Catrin Finch, Jemima Phillips a Claire Jones yn ei dal cyn Hannah Stone, y bedwaredd."),
    url="https://www.classicfm.com/artists/claire-jones/news/prince-wales-appoints-new-royal-harpist/", lang="en")

ADD["town-crymych"] = dict(en=[
    "## The name",
    "T. Morgan heard in Crymych the word crwm, bent or curved, as in cromlech, and took the name to be crwm-rhych, the curved trench or ditch.[[cite:t3b-morgan-crymych]]",
    "## The Golden Road",
    "Above the village runs the Golden Road along the ridge of the Preseli, a way said to go back to the first farmers, 5,000 years ago, and once a main road for travellers to and from Ireland. By tradition the stones of the inner ring of Stonehenge came from Carn Menyn on this ridge. Foel Drygarn takes its name, the hill of three cairns, from the three great cairns inside its hillfort, which are older than the fort itself.[[cite:t3b-pcnp-goldenroad]]",
    "## A Roman fort",
    "In 2024 the archaeologist Mark Merrony saw the earthworks of a Roman fort beside the line of a Roman road at Crymych, shaped like a playing card and about three hectares in size, with one corner under the village itself. Digging since then has found the floors of its buildings and a granary, the base of the rampart, a road with wheel ruts, a kiln with Roman tile, an iron pen for writing on wax, a carpenter’s axe, a gaming counter and Roman coins. He takes it for a timber fort built about AD 74–78, and links it with Cadair Facsen, the camp of the emperor Macsen Wledig, placed on Frenni Fawr just over three kilometres away.[[cite:t3b-merrony-crymych]]",
    "## The royal harpist",
    "The post of Official Harpist to the Prince of Wales goes back centuries but had lapsed in Queen Victoria’s reign, and it was brought back in 2000 to foster the musical talent of Wales. Claire Jones of Crymych was the third to hold it, after Catrin Finch and Jemima Phillips.[[cite:t3b-classicfm-harpist]]",
], cy=[
    "## Yr enw",
    "Clywai T. Morgan yn Crymych y gair crwm, fel yn cromlech, a chymerodd mai crwm-rhych, y ffos gam, oedd yr enw.[[cite:t3b-morgan-crymych]]",
    "## Y Ffordd Aur",
    "Uwchben y pentref mae’r Ffordd Aur yn rhedeg ar hyd cefn y Preseli, ffordd y dywedir ei bod yn mynd yn ôl at y ffermwyr cyntaf, 5,000 o flynyddoedd yn ôl, a fu unwaith yn brif ffordd i deithwyr i Iwerddon ac yn ôl. Yn ôl traddodiad daeth cerrig cylch mewnol Côr y Cewri o Garn Menyn ar y grib hon. Mae Foel Drygarn yn cael ei henw o’r tair carnedd fawr y tu mewn i’w bryngaer, sy’n hŷn na’r gaer ei hun.[[cite:t3b-pcnp-goldenroad]]",
    "## Caer Rufeinig",
    "Yn 2024 gwelodd yr archaeolegydd Mark Merrony olion caer Rufeinig ger llinell ffordd Rufeinig yng Nghrymych, ar ffurf cerdyn chwarae a thua thri hectar o faint, gydag un gornel dan y pentref ei hun. Mae cloddio ers hynny wedi dod o hyd i loriau ei hadeiladau ac ysgubor, sail y rhagfur, ffordd â rhychau olwynion, odyn a theils Rhufeinig, pin haearn i ysgrifennu ar gŵyr, bwyell saer, cownter chwarae a darnau arian Rhufeinig. Cymer ef hi’n gaer bren a godwyd tua OC 74–78, a’i chysylltu â Chadair Facsen, gwersyll yr ymerawdwr Macsen Wledig, a osodir ar Frenni Fawr ychydig dros dri chilometr i ffwrdd.[[cite:t3b-merrony-crymych]]",
    "## Y delynores frenhinol",
    "Mae swydd Telynor Swyddogol Tywysog Cymru yn mynd yn ôl ganrifoedd ond daeth i ben yn nheyrnasiad y Frenhines Victoria, ac fe’i hadferwyd yn 2000 i feithrin talent gerddorol Cymru. Claire Jones o Grymych oedd y drydedd i’w dal, ar ôl Catrin Finch a Jemima Phillips.[[cite:t3b-classicfm-harpist]]",
])

# ---------------------------------------------------------------- Ammanford
_morgan("t3b-morgan-ammanford",
        "Ammanford: the ancient name of the place was Cross Inn, from an inn of that name at the meeting of four roads; Amman, the river-name, is read by some as ami, many, and an, water, a river of many sources.",
        "Rhydaman: hen enw’r lle oedd Cross Inn, o dafarn o’r enw hwnnw lle cyfarfyddai pedair ffordd; darllenir Aman, enw’r afon, gan rai fel ami, llawer, ac an, dŵr, afon â llawer tarddiad.")
CITES["t3b-pc-llangiwg"]["note"] = (CITES["t3b-pc-llangiwg"]["note"][0] + " For Ammanford: in 1880 a public meeting changed the name Cross Inn to Ammanford, the Welsh Rhydaman coming later; in the same year Watcyn Wyn opened a school for preachers at Gwynfryn (closed 1914); the Great Mountain pit was sunk in 1887 and Pantyfynnon in 1902; in 1903 the parish of Ammanford was made out of Llandybie and Betws; the Amman Valley Chronicle began in 1913; the Ammanford and District Choral Society won at the National Eisteddfod at Corwen in 1919 and Barry in 1920; the National Eisteddfod came to Ammanford in 1922; in the anthracite strike of 1925 191 miners were prosecuted; St Michael and All Angels Church was begun in 1884; in 1899 the chemist Evan Evans built the parade of shops and arcade; in 1917 the Rev. J. Towyn Jones, MP for East Carmarthenshire, became Welsh whip and Junior Lord of the Treasury, dying at Ammanford three years later.",
    CITES["t3b-pc-llangiwg"]["note"][1] + " Am Rydaman: yn 1880 newidiodd cyfarfod cyhoeddus yr enw Cross Inn yn Ammanford, gyda’r Gymraeg Rhydaman yn dod wedyn; yr un flwyddyn agorodd Watcyn Wyn ysgol i bregethwyr yn y Gwynfryn (caeodd 1914); suddwyd pwll y Great Mountain yn 1887 a Phantyffynnon yn 1902; yn 1903 ffurfiwyd plwyf Rhydaman o Landybïe a Betws; dechreuodd yr Amman Valley Chronicle yn 1913; enillodd Cymdeithas Gorawl Rhydaman a’r Cylch yn Eisteddfod Genedlaethol Corwen yn 1919 a’r Barri yn 1920; daeth yr Eisteddfod Genedlaethol i Rydaman yn 1922; yn streic y glo carreg yn 1925 erlynwyd 191 o lowyr; dechreuwyd Eglwys Sant Mihangel yn 1884; yn 1899 cododd y fferyllydd Evan Evans res o siopau ac arcêd; yn 1917 daeth y Parch. J. Towyn Jones, AS Dwyrain Caerfyrddin, yn chwip Cymreig ac yn Arglwydd Iau’r Trysorlys, a bu farw yn Rhydaman dair blynedd wedyn.")

ADD["town-ammanford"] = dict(en=[
    "## From Cross Inn to Rhydaman",
    "The inn that gave the village its first name stood where four roads met, and in 1822 it was the nearest tavern to Brynaman. The name Amman has been read as a river of many sources. In 1880 a public meeting chose the name Ammanford, and the Welsh name Rhydaman followed later. In 1903 a new parish of Ammanford was made out of Llandybie and Betws.[[cite:t3b-morgan-ammanford,t3b-pc-llangiwg]]",
    "## Watcyn Wyn’s school",
    "Also in 1880 the poet Watcyn Wyn opened a school for young preachers at Gwynfryn in the town, which ran until 1914. The hymn-writer J. T. Job was one of those who studied there.[[cite:t3b-pc-llangiwg,g03-dwb-jtjob]]",
    "## The pits",
    "The Great Mountain pit was sunk in 1887 and worked until 1961, Pantyfynnon was sunk in 1902, and Wernos, sunk in 1903–04, still had 614 men in 1964. The anthracite miners stood together in the great strike of 1925, when 191 of them were brought before the courts.[[cite:t3b-pc-llangiwg]]",
    "## The growing town",
    "In 1884 the foundation stone of St Michael and All Angels Church was laid, and in 1899 the chemist Evan Evans built the parade of shops and the arcade in the town centre. The Reverend J. Towyn Jones, once a minister in Cwmaman and then Member of Parliament for East Carmarthenshire, became a Welsh whip and a Junior Lord of the Treasury in 1917, and died at his home in Ammanford three years later.[[cite:t3b-pc-llangiwg]]",
    "## A town of song",
    "The Ammanford and District Choral Society won at the National Eisteddfod at Corwen in 1919 and again at Barry in 1920, and in 1922 the National Eisteddfod came to Ammanford itself. In 1913 Gwilym Vaughan began the weekly Amman Valley Chronicle, and the first rugby match in the Amman valley was played at Ammanford in 1887.[[cite:t3b-pc-llangiwg]]",
], cy=[
    "## O Cross Inn i Rydaman",
    "Safai’r dafarn a roddodd ei henw cyntaf i’r pentref lle cyfarfyddai pedair ffordd, ac yn 1822 hi oedd y dafarn agosaf at Frynaman. Darllenwyd yr enw Aman fel afon â llawer tarddiad. Yn 1880 dewisodd cyfarfod cyhoeddus yr enw Ammanford, a daeth yr enw Cymraeg Rhydaman wedyn. Yn 1903 ffurfiwyd plwyf newydd Rhydaman o Landybïe a Betws.[[cite:t3b-morgan-ammanford,t3b-pc-llangiwg]]",
    "## Ysgol Watcyn Wyn",
    "Hefyd yn 1880 agorodd y bardd Watcyn Wyn ysgol i bregethwyr ifanc yn y Gwynfryn yn y dref, a fu ar agor hyd 1914. Roedd yr emynydd J. T. Job yn un o’r rhai a fu’n astudio yno.[[cite:t3b-pc-llangiwg,g03-dwb-jtjob]]",
    "## Y pyllau",
    "Suddwyd pwll y Great Mountain yn 1887 a’i weithio hyd 1961, suddwyd Pantyffynnon yn 1902, ac roedd 614 o ddynion yn dal yn y Wernos, a suddwyd yn 1903–04, yn 1964. Safodd glowyr y glo carreg gyda’i gilydd yn streic fawr 1925, pan ddygwyd 191 ohonynt gerbron y llysoedd.[[cite:t3b-pc-llangiwg]]",
    "## Y dref yn tyfu",
    "Yn 1884 gosodwyd carreg sylfaen Eglwys Sant Mihangel a’r Holl Angylion, ac yn 1899 cododd y fferyllydd Evan Evans y rhes o siopau a’r arcêd yng nghanol y dref. Daeth y Parchedig J. Towyn Jones, a fu’n weinidog yng Nghwmaman ac wedyn yn Aelod Seneddol Dwyrain Caerfyrddin, yn chwip Cymreig ac yn Arglwydd Iau’r Trysorlys yn 1917, a bu farw yn ei gartref yn Rhydaman dair blynedd yn ddiweddarach.[[cite:t3b-pc-llangiwg]]",
    "## Tref y gân",
    "Enillodd Cymdeithas Gorawl Rhydaman a’r Cylch yn Eisteddfod Genedlaethol Corwen yn 1919 ac eto yn y Barri yn 1920, ac yn 1922 daeth yr Eisteddfod Genedlaethol i Rydaman ei hun. Yn 1913 dechreuodd Gwilym Vaughan yr Amman Valley Chronicle wythnosol, a chwaraewyd y gêm rygbi gyntaf yn nyffryn Aman yn Rhydaman yn 1887.[[cite:t3b-pc-llangiwg]]",
])

# ---------------------------------------------------------------- New Quay
CITES["t3b-chs-newquay"] = dict(short=("Lewis, Topographical Dictionary (1849)", "Lewis, Topographical Dictionary (1849)"), t="New-Quay, in A Topographical Dictionary of Wales (4th ed., 1849), quoted by the Ceredigion Historical Society",
    by=("Samuel Lewis, London, 1849", "Samuel Lewis, Llundain, 1849"),
    note=("New Quay gives good anchorage to vessels of 500 tons and is sheltered from the westerly winds; in 1835 an act was won for a road to Aberaeron, and in November 1847 the creek was moved from the port of Cardigan to that of Aberystwyth; sixty schooners and thirty smaller vessels of 20 to 200 tons belonged to the place, employing about 390 men; shipbuilding was carried on extensively; soles, turbot and oysters were taken in great numbers; visitors came in summer for sea-bathing; a fair was held on 12 November.",
          "Rhydd Cei Newydd angorfa dda i longau 500 tunnell ac mae’n gysgodol rhag gwyntoedd y gorllewin; yn 1835 cafwyd deddf i wneud ffordd i Aberaeron, ac ym mis Tachwedd 1847 symudwyd y gilfach o borthladd Aberteifi i un Aberystwyth; perthynai trigain sgwner a deg ar hugain o longau llai o 20 i 200 tunnell i’r lle, gan gyflogi tua 390 o ddynion; roedd adeiladu llongau ar raddfa eang; delid lledod, torbytiaid ac wystrys yn eu cannoedd; deuai ymwelwyr yn yr haf i ymdrochi yn y môr; cynhelid ffair ar 12 Tachwedd."),
    url="https://ceredigionhistory.wales/new-quay/", lang="en")
CITES["t3b-dnt-newquay"] = dict(short=("Dylan Thomas: A Postcard from New Quay", "Dylan Thomas: A Postcard from New Quay"), t="The Birth of Under Milk Wood",
    by=("David N. Thomas, Dylan Thomas: A Postcard from New Quay", "David N. Thomas, Dylan Thomas: A Postcard from New Quay"),
    note=("In September 1944 Dylan Thomas and his family moved into a bungalow called Majoda at New Quay; there he wrote Quite Early One Morning, commissioned by Aneirin Talfan Davies as a portrait of a seaside town and broadcast on 14 December 1944; Philip Burton’s radio picture of a Welsh village by the sea, made at New Quay, was broadcast on 1 March 1945; near Majoda stood the church of Llanina and its mansion, in whose Apple House Dylan wrote; the producer Douglas Cleverdon wrote that Dylan ‘wrote the first half within a few months’ before he left New Quay.",
          "Ym Medi 1944 symudodd Dylan Thomas a’i deulu i fyngalo o’r enw Majoda yng Nghei Newydd; yno ysgrifennodd Quite Early One Morning, a gomisiynwyd gan Aneirin Talfan Davies fel portread o dref glan môr ac a ddarlledwyd ar 14 Rhagfyr 1944; darlledwyd darlun radio Philip Burton o bentref Cymreig ger y môr, a wnaed yng Nghei Newydd, ar 1 Mawrth 1945; ger Majoda safai eglwys Llanina a’i phlasty, ac yn ei Dŷ Afalau yr ysgrifennai Dylan; ysgrifennodd y cynhyrchydd Douglas Cleverdon i Dylan ysgrifennu’r hanner cyntaf o fewn ychydig fisoedd cyn iddo adael Cei Newydd."),
    url="https://sites.google.com/site/dylanthomasandnewquay/birth-of-under-milk-wood", lang="en")

ADD["town-new-quay"] = dict(en=[
    "## The port in 1849",
    "Samuel Lewis found New Quay a busy port in 1849, with good anchorage for ships of 500 tons, sheltered from the westerly winds. Sixty schooners and thirty smaller vessels belonged to the place, from 20 to 200 tons, and they gave work to about 390 men. Soles, turbot and oysters were caught in great numbers, visitors already came in summer for the sea-bathing, and a fair was held every 12 November.[[cite:t3b-chs-newquay]]",
    "## The trades of the sea",
    "In the great days of building ships New Quay also had half a dozen smithies, three sail-makers, three rope walks and a foundry, and almost every man worked at the sea or for it. The old warehouses, chains, rings and capstans can still be seen by the harbour, and outside the harbourmaster’s office is the old list of tolls on goods coming in and going out.[[cite:g02-ntc-newquay]]",
    "## Majoda",
    "In September 1944 Dylan Thomas and his family moved into a bungalow called Majoda above the bay. There he wrote Quite Early One Morning, a portrait of a seaside town, broadcast by the BBC on 14 December 1944. Near Majoda stood the old church of Llanina and its mansion, in whose Apple House Dylan used to write, and the play’s producer, Douglas Cleverdon, wrote that he wrote the first half of Under Milk Wood within a few months before he left New Quay.[[cite:t3b-dnt-newquay]]",
    "## Today",
    "New Quay Honey Farm nearby is the largest bee farm in Wales, and fishing and fish processing still give work in the town.[[cite:g02-ntc-newquay]]",
], cy=[
    "## Y porthladd yn 1849",
    "Cafodd Samuel Lewis Gei Newydd yn borthladd prysur yn 1849, gydag angorfa dda i longau 500 tunnell, yn gysgodol rhag gwyntoedd y gorllewin. Perthynai trigain sgwner a deg ar hugain o longau llai i’r lle, o 20 i 200 tunnell, a rhoddent waith i tua 390 o ddynion. Delid lledod, torbytiaid ac wystrys yn eu cannoedd, deuai ymwelwyr eisoes yn yr haf i ymdrochi yn y môr, a chynhelid ffair bob 12 Tachwedd.[[cite:t3b-chs-newquay]]",
    "## Crefftau’r môr",
    "Yn nyddiau mawr adeiladu llongau roedd gan Gei Newydd hefyd hanner dwsin o efeiliau, tri gwneuthurwr hwyliau, tair rhaffwaith a ffowndri, a gweithiai bron pob dyn ar y môr neu ar ei gyfer. Gellir gweld yr hen warysau, y cadwyni, y modrwyau a’r capstanau ger yr harbwr o hyd, a thu allan i swyddfa feistr yr harbwr mae’r hen restr o dollau ar nwyddau’n dod i mewn ac yn mynd allan.[[cite:g02-ntc-newquay]]",
    "## Majoda",
    "Ym Medi 1944 symudodd Dylan Thomas a’i deulu i fyngalo o’r enw Majoda uwchben y bae. Yno ysgrifennodd Quite Early One Morning, portread o dref glan môr, a ddarlledwyd gan y BBC ar 14 Rhagfyr 1944. Ger Majoda safai hen eglwys Llanina a’i phlasty, ac yn ei Dŷ Afalau yr arferai Dylan ysgrifennu, ac ysgrifennodd cynhyrchydd y ddrama, Douglas Cleverdon, iddo ysgrifennu hanner cyntaf Under Milk Wood o fewn ychydig fisoedd cyn iddo adael Cei Newydd.[[cite:t3b-dnt-newquay]]",
    "## Heddiw",
    "Fferm Fêl Cei Newydd gerllaw yw’r fferm wenyn fwyaf yng Nghymru, ac mae pysgota a thrin pysgod yn dal i roi gwaith yn y dref.[[cite:g02-ntc-newquay]]",
])

# ---------------------------------------------------------------- Crickhowell
_lloyd("t3b-lloyd-crickhowell", "II",
       "Among the vassals of the lord of Brecknock, Picard held the commote of Ystrad Yw Uchaf and made his home at Tretower, building in all likelihood the four-square stone keep that gave its name to the ‘hamlet of the tower’; Ystrad Yw Isaf seems to have been given to Robert of Turbeville, whose stronghold was at Crughywel, and Turbevilles held authority there until the reign of Henry III.",
       "Ymhlith gwŷr arglwydd Brycheiniog, daliai Picard gwmwd Ystrad Yw Uchaf a gwnaeth ei gartref yn Nhretŵr, gan godi, yn ôl pob tebyg, y gorthwr carreg sgwâr a roddodd ei enw i ‘bentref y tŵr’; ymddengys i Ystrad Yw Isaf gael ei roi i Robert de Turbeville, a’i amddiffynfa yng Nghrucywel, a bu’r Turbevilliaid mewn awdurdod yno hyd deyrnasiad Harri III.")
CITES["t3b-coflein-crickbridge"] = dict(short=("Coflein: Crickhowell Bridge", "Coflein: Pont Crucywel"), t="Crickhowell Bridge (NPRN 23741)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru"),
    note=("Crickhowell bridge was first recorded in 1538, rebuilt in 1706 and widened in 1810, and altered when the town’s ‘inner bypass’ was built in 1828–30; the present structure is the longest stone bridge in Wales.",
          "Cofnodwyd pont Crucywel gyntaf yn 1538, ei hailgodi yn 1706 a’i lledu yn 1810, a’i newid pan godwyd ‘ffordd osgoi fewnol’ y dref yn 1828–30; y bont bresennol yw’r bont gerrig hiraf yng Nghymru."),
    url="https://coflein.gov.uk/en/site/23741", lang="en")
_morgan("t3b-morgan-cwmdu",
        "Llanfihangel Cwmdu: some read Cwmdu as the black or gloomy vale, but the old people objected, as the couplet shows: ‘Cam enwir ef Cwmdu, / Cwm gwyn yw’n cwyn ni’ (It is wrongly called the vale of gloom, ours is a fair and bright coomb); the ancient name of the parish was Llanfihangel Tref Cerriau or Caerau, from its many fortifications; some derive the name from Cwm De, the south vale, from its place in the southern part of the cantref of Crickhowell.",
        "Llanfihangel Cwmdu: darllen rhai Cwmdu fel y cwm du neu dywyll, ond gwrthwynebai’r hen bobl, fel y dengys y cwpled: ‘Cam enwir ef Cwmdu, / Cwm gwyn yw’n cwyn ni’; hen enw’r plwyf oedd Llanfihangel Tref Cerriau neu Gaerau, o’i lu amddiffynfeydd; tardda rhai’r enw o Cwm De, y cwm deheuol, am ei fod yn rhan ddeheuol cantref Crucywel.")
CITES["t3b-guto-tretower"] = dict(short=("Guto’r Glyn’s Wales", "Cymru Guto’r Glyn"), t="Wales and the Wars of the Roses",
    by=("Guto’r Glyn project, Swansea University", "Prosiect Guto’r Glyn, Prifysgol Abertawe"),
    note=("Among the foremost uchelwyr who supported the house of York in Wales were the Vaughans of Tretower and the Herberts of Raglan, patrons of Guto’r Glyn.",
          "Ymhlith yr uchelwyr amlycaf a gefnogai dŷ Iorc yng Nghymru roedd Fychaniaid Tretŵr a Herbertiaid Rhaglan, noddwyr Guto’r Glyn."),
    url="https://gutoswales.swansea.ac.uk/gutoswales/ygad-rhyfelrhos-cymru.php", lang="en")

ADD["town-crickhowell"] = dict(en=[
    "## Ystrad Yw",
    "Crickhowell stood in the old commote of Ystrad Yw. After the Normans took Brycheiniog, the lower half, Ystrad Yw Isaf, seems to have gone to Robert of Turbeville, whose stronghold was at Crughywel, and his family held power here until the reign of Henry III. The upper half went to Picard, who made his home at Tretower and most likely built there the square stone keep that gave the hamlet its name, the town of the tower.[[cite:t3b-lloyd-crickhowell]]",
    "## The longest stone bridge in Wales",
    "Coflein counts Crickhowell bridge the longest stone bridge in Wales. Its downstream side, of narrow, roughly coursed stone, is the bridge of 1706. The historian Theophilus Jones complained of its narrowness, and so it was widened in 1810. When New Road was made in 1828–30 the bridge was split at its north-east end: Bridge Street is the old way into town, and New Street the road of 1828–30.[[cite:t3b-coflein-crickbridge,g02-cadw-crickbridge]]",
    "## The poets’ court",
    "The Vaughans of Tretower were among the foremost gentry of Wales on the side of York in the Wars of the Roses, and their court up the valley was a home of Welsh poetry, patrons of the poets as the Herberts of Raglan were.[[cite:t3b-guto-tretower]]",
    "## Cwmdu",
    "Just up the Rhiangoll valley is Cwmdu, whose name some read as the black or gloomy vale. The old people would not have it, as their couplet shows: ‘Cam enwir ef Cwmdu, / Cwm gwyn yw’n cwyn ni’, it is wrongly called the vale of gloom, ours is a fair and bright valley. Others read it as Cwm De, the south vale, from its place in the southern part of the cantref of Crickhowell.[[cite:t3b-morgan-cwmdu]]",
], cy=[
    "## Ystrad Yw",
    "Safai Crucywel yn hen gwmwd Ystrad Yw. Wedi i’r Normaniaid gipio Brycheiniog, ymddengys i’r hanner isaf, Ystrad Yw Isaf, fynd i Robert de Turbeville, a’i amddiffynfa yng Nghrucywel, a bu ei deulu mewn grym yma hyd deyrnasiad Harri III. Aeth yr hanner uchaf i Picard, a wnaeth ei gartref yn Nhretŵr ac a gododd yno, yn ôl pob tebyg, y gorthwr carreg sgwâr a roddodd ei enw i’r pentref, tref y tŵr.[[cite:t3b-lloyd-crickhowell]]",
    "## Y bont gerrig hiraf yng Nghymru",
    "Mae Coflein yn cyfrif pont Crucywel yn bont gerrig hiraf Cymru. Ei hochr isaf, o gerrig cul mewn cyrsiau bras, yw pont 1706. Cwynodd yr hanesydd Theophilus Jones ei bod yn rhy gul, ac felly fe’i lledwyd yn 1810. Pan wnaed New Road yn 1828–30 rhannwyd y bont ar ei phen gogledd-ddwyreiniol: Bridge Street yw’r hen ffordd i’r dref, a New Street ffordd 1828–30.[[cite:t3b-coflein-crickbridge,g02-cadw-crickbridge]]",
    "## Llys y beirdd",
    "Roedd Fychaniaid Tretŵr ymhlith uchelwyr blaenaf Cymru ar ochr Iorc yn Rhyfeloedd y Rhos, a bu eu llys i fyny’r cwm yn gartref i farddoniaeth Gymraeg, yn noddwyr y beirdd fel Herbertiaid Rhaglan.[[cite:t3b-guto-tretower]]",
    "## Cwm-du",
    "Ychydig i fyny dyffryn Rhiangoll mae Cwm-du, y mae rhai’n darllen ei enw fel y cwm du neu dywyll. Ni fynnai’r hen bobl hynny, fel y dengys eu cwpled: ‘Cam enwir ef Cwmdu, / Cwm gwyn yw’n cwyn ni.’ Mae eraill yn ei ddarllen fel Cwm De, y cwm deheuol, am ei fod yn rhan ddeheuol cantref Crucywel.[[cite:t3b-morgan-cwmdu]]",
])

# ---------------------------------------------------------------- Knighton
_morgan("t3b-morgan-knighton",
        "Knighton: the Welsh name means Dykestown, from its nearness to Offa’s Dyke, traces of which can still be seen; the English name means knight-town, probably held after the Norman Conquest by knight’s service, ‘a knight’s fee’; Knucklas is cnwc, a slight rise, and glas, green.",
        "Tref-y-clawdd: tref y clawdd, am ei bod yn agos at Glawdd Offa, y gellir gweld olion ohono o hyd; ystyr yr enw Saesneg yw tref y marchog, a ddelid, mae’n debyg, wedi’r Goresgyniad Normanaidd drwy wasanaeth marchog; Cnwclas yw cnwc, codiad bach, a glas.")
CITES["t3b-mhs-knighton"] = dict(short=("Mortimer History Society", "Cymdeithas Hanes y Mortimeriaid"), t="Knighton Castles",
    by=("Mortimer History Society", "Cymdeithas Hanes y Mortimeriaid"),
    note=("Knighton had two motte and bailey castles: the earlier, west of the centre, now under back gardens, and Bryn y Castell to the east, its motte about 40 m across the top, high above the Teme; the castle is in a pipe roll of 1182 and William de Braose was building there in 1193; in 1230 Llywelyn ab Iorwerth married his daughter Gwladus Ddu to Ralph Mortimer, and her dowry included Knighton castle; in 1262 Llywelyn ap Gruffudd took Knighton and destroyed the castle; in 1402 Owain Glyndŵr took and demolished Bryn y Castell and much of the town.",
          "Roedd gan Dref-y-clawdd ddau gastell mwnt a beili: yr hynaf, i’r gorllewin o’r canol, dan erddi cefn bellach, a Bryn y Castell i’r dwyrain, ei fwnt tua 40 m ar ei draws ar y brig, yn uchel uwchlaw’r Tefeidiad; mae’r castell mewn rhòl bib o 1182 ac roedd William de Braose yn adeiladu yno yn 1193; yn 1230 priododd Llywelyn ab Iorwerth ei ferch Gwladus Ddu â Ralph Mortimer, ac roedd castell Tref-y-clawdd yn rhan o’i gwaddol; yn 1262 cipiodd Llywelyn ap Gruffudd y dref a dinistrio’r castell; yn 1402 cipiodd Owain Glyndŵr Fryn y Castell a’i chwalu, a llawer o’r dref."),
    url="https://mortimerhistorysociety.org.uk/the-mortimers/mortimer-castles/kinighton-castles/", lang="en")
CITES["t3b-powys-knightonrail"] = dict(short=("history.powys.org.uk", "history.powys.org.uk"), t="Victorian Knighton: the coming of the railway",
    by=("Powys County Archives Office", "Archifdy Sir Powys"),
    note=("The engineers built embankments, cuttings and tunnels to keep the line on gentle gradients; the Knucklas viaduct was 70 feet high; the Knighton Railway Company was later taken over by the London and North Western Railway; the railway brought great benefits to farmers and to businesses such as the Silurian Wool Mill, and cheaper factory-made goods.",
          "Cododd y peirianwyr argloddiau, torlannau a thwneli i gadw’r lein ar raddiannau esmwyth; roedd traphont Cnwclas yn 70 troedfedd o uchder; prynwyd Cwmni Rheilffordd Tref-y-clawdd yn ddiweddarach gan Reilffordd y London and North Western; daeth y rheilffordd â lles mawr i ffermwyr ac i fusnesau fel Melin Wlân Silurian, a nwyddau ffatri rhatach."),
    url="https://history.powys.org.uk/school1/knighton/train2.shtml", lang="en")

ADD["town-knighton"] = dict(en=[
    "## Tref-y-Clawdd",
    "The Welsh name means the town on the dyke, from Offa’s Dyke beside it. The English name means the knights’ town, probably because after the Norman Conquest it was held for a knight’s service. Knucklas, up the valley, is cnwc glas, the green knoll.[[cite:t3b-morgan-knighton]]",
    "## Two castles",
    "Knighton had two castles of earth and timber. The older stood on high ground west of the centre, where its mound is now hidden among back gardens; the other, Bryn y Castell, rises high above the Teme to the east, its top about forty metres across. The castle is named in a royal roll of 1182, and William de Braose was building there in 1193. In 1230 Llywelyn the Great gave his daughter Gwladus Ddu in marriage to Ralph Mortimer, and Knighton castle was part of her dowry. Llywelyn ap Gruffudd destroyed a castle here in 1262, and in 1402 Owain Glyndŵr took Bryn y Castell and pulled it down, with much of the town.[[cite:t3b-mhs-knighton]]",
    "## The Heart of Wales line",
    "To carry the railway on from Knighton the engineers built embankments, cuttings and tunnels, keeping the track on the gentle slopes that the steam engines of the day could climb. The Knighton Railway Company was later taken over by the great London and North Western Railway. The line brought new trade to the farmers and to businesses such as the Silurian Wool Mill.[[cite:t3b-powys-knightonrail]]",
], cy=[
    "## Tref-y-clawdd",
    "Ystyr yr enw Cymraeg yw’r dref ar y clawdd, o Glawdd Offa yn ei hymyl. Ystyr yr enw Saesneg yw tref y marchogion, am iddi gael ei dal, mae’n debyg, wedi’r Goresgyniad Normanaidd drwy wasanaeth marchog. Cnwclas, i fyny’r dyffryn, yw’r cnwc glas.[[cite:t3b-morgan-knighton]]",
    "## Dau gastell",
    "Roedd gan Dref-y-clawdd ddau gastell o bridd a phren. Safai’r hynaf ar dir uchel i’r gorllewin o’r canol, lle mae ei fwnt bellach ynghudd ymhlith gerddi cefn; mae’r llall, Bryn y Castell, yn codi’n uchel uwchlaw’r Tefeidiad i’r dwyrain, a’i ben tua deugain metr ar draws. Enwir y castell mewn rhòl frenhinol o 1182, ac roedd William de Braose yn adeiladu yno yn 1193. Yn 1230 rhoddodd Llywelyn Fawr ei ferch Gwladus Ddu yn wraig i Ralph Mortimer, ac roedd castell Tref-y-clawdd yn rhan o’i gwaddol. Dinistriodd Llywelyn ap Gruffudd gastell yma yn 1262, ac yn 1402 cipiodd Owain Glyndŵr Fryn y Castell a’i chwalu, gyda llawer o’r dref.[[cite:t3b-mhs-knighton]]",
    "## Rheilffordd Calon Cymru",
    "I gario’r rheilffordd ymlaen o Dref-y-clawdd cododd y peirianwyr argloddiau, torlannau a thwneli, gan gadw’r cledrau ar y llethrau esmwyth y gallai injans stêm y dydd eu dringo. Prynwyd Cwmni Rheilffordd Tref-y-clawdd yn ddiweddarach gan Reilffordd fawr y London and North Western. Daeth y lein â masnach newydd i’r ffermwyr ac i fusnesau fel Melin Wlân Silurian.[[cite:t3b-powys-knightonrail]]",
])

# ---------------------------------------------------------------- Rhayader
_morgan("t3b-morgan-rhayader",
        "Rhaiadr: the town takes its name from a rhaeadr, a waterfall, beside it; the Welsh call it Rhaeadr Gwy from its place on the eastern bank of the Wye; the word may come from the root of rhedeg, to run, or from a word meaning to roar, from the din of the falling water.",
        "Rhaeadr: cymer y dref ei henw o raeadr ddŵr yn ei hymyl; Rhaeadr Gwy y’i gelwir yn Gymraeg am ei bod ar lan ddwyreiniol Gwy; gall y gair ddod o wreiddyn rhedeg, neu o air am ruo, o dwrw’r dŵr yn disgyn.")
CITES["t3b-gerald-gwrthrynion"] = dict(short=("Gerald of Wales, Itinerary, I.1", "Gerallt Gymro, Hanes y Daith, I.1"), t="The Itinerary through Wales, book I, chapter 1, with Hoare’s notes (Everyman edition)",
    by=("Giraldus Cambrensis, trans. R. C. Hoare, Everyman’s Library", "Gerallt Gymro, cyf. R. C. Hoare, Everyman’s Library"),
    note=("In the province of Gwrthrynion, in the church of St Germanus, is a staff of St Cyric covered on all sides with gold and silver and shaped like a cross at the top, proved to cure glandular swellings for those who come to it with an offering of a penny; Hoare’s notes place the church, St Harmon’s, three or four miles from Rhayader on the road to Llanidloes, and say Gwrthrynion, where Prince Rhys built his castle at Rhayader, was held in 1174 by Einion ap Rhys, the prince’s son-in-law.",
          "Yng ngwlad Gwrthrynion, yn eglwys Sant Garmon, mae ffon Sant Curig wedi’i gorchuddio ag aur ac arian ac ar ffurf croes ar ei phen, a brofwyd yn iacháu chwyddiadau i’r rhai a ddôi ati gydag offrwm o geiniog; mae nodiadau Hoare yn gosod yr eglwys, Sain Harmon, dair neu bedair milltir o Raeadr ar y ffordd i Lanidloes, ac yn dweud mai Einion ap Rhys, mab-yng-nghyfraith y tywysog, a ddaliai Wrthrynion, lle cododd y Tywysog Rhys ei gastell yn Rhaeadr, yn 1174."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")

ADD["town-rhayader"] = dict(en=[
    "## Rhaeadr Gwy",
    "The town is named after the rhaeadr, the waterfall, beside it, and called Rhaeadr Gwy because it stands on the eastern bank of the Wye. The word may share its root with rhedeg, to run, or come from a word for roaring, after the din of the falling water.[[cite:t3b-morgan-rhayader]]",
    "## The castle of Gwrthrynion",
    "Rhayader lay in the old land of Gwrthrynion, and its castle was the chief stronghold there, perhaps the only one. It stood above crags over the river, guarded on its other sides by a great ditch cut in the rock, up to ten metres wide and at least four deep. The borough grew up around it, probably in the 1300s.[[cite:g02-coflein-rhayadercastle]] In 1174 Gwrthrynion was held by Einion ap Rhys, son-in-law of the Lord Rhys.[[cite:t3b-gerald-gwrthrynion]]",
    "## The staff of St Curig",
    "In the church of St Harmon, three or four miles from the town, Gerald of Wales saw in 1188 the staff of St Curig, covered all over with gold and silver and shaped like a cross at the top. People with swollen glands came to it with an offering of a penny and were made well. Gerald tells of one who gave only a halfpenny and was only half cured, until he gave the other halfpenny too.[[cite:t3b-gerald-gwrthrynion]]",
    "## The judge’s murder",
    "In the 1530s the Court of Great Sessions for Radnorshire was meant to sit at Rhayader, but after one of the judges was murdered in the town it was moved, and from 1542 the judges sat at Presteigne instead.[[cite:g26-judgeslodging]]",
], cy=[
    "## Rhaeadr Gwy",
    "Enwyd y dref ar ôl y rhaeadr ddŵr yn ei hymyl, a’i galw’n Rhaeadr Gwy am ei bod ar lan ddwyreiniol Gwy. Efallai fod y gair yn rhannu gwreiddyn â rhedeg, neu’n dod o air am ruo, o dwrw’r dŵr yn disgyn.[[cite:t3b-morgan-rhayader]]",
    "## Castell Gwrthrynion",
    "Roedd Rhaeadr yn hen wlad Gwrthrynion, a’i chastell oedd prif amddiffynfa’r wlad honno, efallai’r unig un. Safai uwchlaw clogwyni dros yr afon, a ffos fawr wedi’i thorri yn y graig, hyd at ddeg metr o led ac o leiaf bedwar o ddyfnder, yn ei warchod ar ei ochrau eraill. Tyfodd y fwrdeistref o’i gwmpas, yn y 1300au yn ôl pob tebyg.[[cite:g02-coflein-rhayadercastle]] Yn 1174 Einion ap Rhys, mab-yng-nghyfraith yr Arglwydd Rhys, a ddaliai Wrthrynion.[[cite:t3b-gerald-gwrthrynion]]",
    "## Ffon Sant Curig",
    "Yn eglwys Sain Harmon, dair neu bedair milltir o’r dref, gwelodd Gerallt Gymro yn 1188 ffon Sant Curig, wedi’i gorchuddio drosti ag aur ac arian ac ar ffurf croes ar ei phen. Deuai pobl â chwarennau chwyddedig ati gydag offrwm o geiniog a chael eu gwella. Mae Gerallt yn sôn am un a roddodd ddim ond dimai ac a iachawyd ddim ond i hanner, nes iddo roi’r ddimai arall hefyd.[[cite:t3b-gerald-gwrthrynion]]",
    "## Llofruddio’r barnwr",
    "Yn y 1530au roedd Llys y Sesiwn Fawr dros sir Faesyfed i fod i eistedd yn Rhaeadr, ond wedi i un o’r barnwyr gael ei lofruddio yn y dref fe’i symudwyd, ac o 1542 ymlaen yn Llanandras yr eisteddai’r barnwyr.[[cite:g26-judgeslodging]]",
])

# ---------------------------------------------------------------- Aberaeron
_morgan("t3b-morgan-aberaeron",
        "Aberaeron is at the mouth of the river Aeron, a name probably made of air and ain, bright and clear water.",
        "Mae Aberaeron wrth aber afon Aeron, enw sy’n dod, yn ôl pob tebyg, o air ac ain, dŵr gloyw a chlir.")

ADD["town-aberaeron"] = dict(en=[
    "## The name",
    "Aberaeron stands at the aber, the mouth, of the Aeron, a river whose name T. Morgan read as bright, clear water.[[cite:t3b-morgan-aberaeron]]",
    "## Castell Cadwgan",
    "When Rees described Cardiganshire in 1810 he wrote that near the new town were the remains of an ancient fortress called Castell Cadwgan, thought to have been raised by King Cadwgan, and that a new market promised to be a great help to the district. The new piers and the clearing of the shingle banks were overseen by William Green of Aberystwyth and Edward Ellis, at a cost of about £6,000.[[cite:g02-chs-aberaeron]]",
    "## The bridge and the flood",
    "The first bridge over the Aeron was built in 1814 on shallow foundations. Rock quarried from the riverside upstream went into the new houses, and stones from the riverbed below were taken as ballast for empty ships leaving the harbour, so the river changed its course and wore away the ground under the bridge, until the great flood of 1881 swept it away.[[cite:g02-chs-aberaeron]]",
    "## The carriage bach",
    "Captain Evans’s cable car soon won the name ‘carriage bach’, the little carriage. When tall ships came in, the cable was lowered to the riverbed to let them pass, and every winter the gear was taken down and stored. By 1885 the publican and coal merchant Evan Loyn had set up a rival, and in July 1896 a thousand halfpenny fares were paid; by the summer of 1901 the Aeron Express had carried about 12,500 passengers, and it ran until the early 1930s.[[cite:g02-chs-aberaeron]]",
    "## The town in 1891",
    "The census of 1891 found 1,331 people living in 375 houses in Aberaeron. The Harbourmaster Hotel on the quay was built for the harbourmaster, with a tavern on its first floor.[[cite:g02-chs-aberaeron]]",
], cy=[
    "## Yr enw",
    "Saif Aberaeron wrth aber yr Aeron, afon y darllenodd T. Morgan ei henw fel dŵr gloyw, clir.[[cite:t3b-morgan-aberaeron]]",
    "## Castell Cadwgan",
    "Pan ddisgrifiodd Rees sir Aberteifi yn 1810 ysgrifennodd fod ger y dref newydd olion hen amddiffynfa o’r enw Castell Cadwgan, y credid iddi gael ei chodi gan y Brenin Cadwgan, a bod marchnad newydd yn addo bod o help mawr i’r ardal. Goruchwyliwyd y pierau newydd a chlirio’r banciau gro gan William Green o Aberystwyth ac Edward Ellis, am gost o tua £6,000.[[cite:g02-chs-aberaeron]]",
    "## Y bont a’r llif",
    "Codwyd y bont gyntaf dros yr Aeron yn 1814 ar seiliau bas. Aeth craig a gloddiwyd o lan yr afon i fyny’r llif i’r tai newydd, a chymerwyd cerrig o wely’r afon islaw fel balast i longau gwag yn gadael yr harbwr, felly newidiodd yr afon ei chwrs a threulio’r tir dan y bont, nes i lif mawr 1881 ei sgubo ymaith.[[cite:g02-chs-aberaeron]]",
    "## Y carriage bach",
    "Cyn hir enillodd car cebl Capten Evans yr enw ‘carriage bach’. Pan ddeuai llongau tal i mewn, gostyngid y cebl i wely’r afon i adael iddynt basio, a phob gaeaf tynnid y cyfarpar i lawr a’i gadw. Erbyn 1885 roedd y tafarnwr a’r masnachwr glo Evan Loyn wedi codi un arall, ac ym mis Gorffennaf 1896 talwyd mil o docynnau dimai; erbyn haf 1901 roedd yr Aeron Express wedi cario tua 12,500 o deithwyr, a bu’n rhedeg hyd ddechrau’r 1930au.[[cite:g02-chs-aberaeron]]",
    "## Y dref yn 1891",
    "Cafodd cyfrifiad 1891 fod 1,331 o bobl yn byw mewn 375 o dai yn Aberaeron. Codwyd Gwesty’r Harbourmaster ar y cei i feistr yr harbwr, gyda thafarn ar ei lawr cyntaf.[[cite:g02-chs-aberaeron]]",
])

# ---------------------------------------------------------------- Llanwrtyd Wells
_morgan("t3b-morgan-llanwrtyd",
        "Llanwrtyd: some say the church is St Wrtyd’s, but the name is not in Bonedd y Saint; Morgan reads it as Llan-wrth-y-rhyd, the church by the ford on the Irfon; the ancient name of the village was Pontrhydyfferau, the bridge over a ford which one could wade without going over one’s ankles; Irfon means the oozings from the peat.",
        "Llanwrtyd: dywed rhai mai eglwys Sant Wrtyd yw hi, ond nid yw’r enw ym Monedd y Saint; darllen Morgan hi fel Llan-wrth-y-rhyd, ar yr Irfon; hen enw’r pentref oedd Pontrhydyfferau, pont dros ryd y gellid ei cherdded heb fynd dros y fferau; ystyr Irfon yw’r dŵr sy’n diferu o’r fawnog.")
CITES["t3b-llangammarch-theo"] = dict(short=("Llangammarch history", "Hanes Llangamarch"), t="Theophilus Evans",
    by=("Llangammarch Wells local history", "Hanes lleol Llangamarch"),
    note=("In 1732 Theophilus Evans had an attack of scurvy and took the waters at Llanwrtyd; the sulphur water cured him, and the spa became well known; in 1738 he was given the living of Llangamarch, joined with Llanwrtyd and Abergwesyn; about the same time he became domestic chaplain to Marmaduke Gwynne of Garth; he passed Llangamarch to his son-in-law Hugh Jones, father of Theophilus Jones, in 1763, died on 11 September 1767 and is buried in Llangamarch churchyard.",
          "Yn 1732 cafodd Theophilus Evans y llwg ac yfodd y dyfroedd yn Llanwrtyd; iachawyd ef gan y dŵr sylffwr, a daeth y sba’n adnabyddus; yn 1738 cafodd fywoliaeth Llangamarch, ynghyd â Llanwrtyd ac Abergwesyn; tua’r un pryd daeth yn gaplan teulu i Marmaduke Gwynne o’r Garth; trosglwyddodd Langamarch i’w fab-yng-nghyfraith Hugh Jones, tad Theophilus Jones, yn 1763, bu farw ar 11 Medi 1767 ac fe’i claddwyd ym mynwent Llangamarch."),
    url="https://llangammarchhistory.co.uk/local-people-of-interest/theophilus-evans.html", lang="en")

ADD["town-llanwrtyd-wells"] = dict(en=[
    "## The church by the ford",
    "Some say the church is named after a St Wrtyd, but T. Morgan could not find him among the saints, and read the name as Llan-wrth-y-rhyd, the church by the ford over the Irfon. The old name of the village was Pontrhydyfferau, the bridge by a ford so shallow that one could wade it without the water going over one’s ankles.[[cite:t3b-morgan-llanwrtyd]]",
    "## The cure of 1732",
    "Theophilus Evans found the spring through his own illness. In 1732 he was struck by scurvy and took the waters at Llanwrtyd, and the sulphur water cured him, so that the spa became widely known. In 1738 he was given the living of Llangamarch, joined with Llanwrtyd and Abergwesyn, and he became chaplain to Marmaduke Gwynne of Garth. In 1763 he passed Llangamarch to his son-in-law Hugh Jones, father of Theophilus Jones, the historian of Brecknockshire. He died on 11 September 1767 and lies in Llangamarch churchyard.[[cite:t3b-llangammarch-theo]]",
    "## The well-house",
    "The spring at Dol-y-coed was marked as a ‘mineral spring’ on the tithe map of 1846. The well-house of 1893 was enlarged after 1905. The drum of its well-head is said to be dressed with mosaic and bands of key pattern, and it once had ornamental spouts. Beside it are the footings of a conservatory with a mosaic floor, and on the edge of the town another spa grew up at Victoria Wells.[[cite:g02-blb-dolycoed]]",
], cy=[
    "## Yr eglwys wrth y rhyd",
    "Dywed rhai i’r eglwys gael ei henwi ar ôl Sant Wrtyd, ond ni allai T. Morgan ei gael ymhlith y saint, a darllenodd yr enw fel Llan-wrth-y-rhyd, yr eglwys wrth y rhyd dros yr Irfon. Hen enw’r pentref oedd Pontrhydyfferau, y bont wrth ryd mor fas fel y gellid ei cherdded heb i’r dŵr fynd dros y fferau.[[cite:t3b-morgan-llanwrtyd]]",
    "## Iachâd 1732",
    "Trwy ei salwch ei hun y daeth Theophilus Evans o hyd i’r ffynnon. Yn 1732 cafodd y llwg ac yfodd y dyfroedd yn Llanwrtyd, ac iachawyd ef gan y dŵr sylffwr, fel y daeth y sba’n adnabyddus ymhell. Yn 1738 cafodd fywoliaeth Llangamarch, ynghyd â Llanwrtyd ac Abergwesyn, a daeth yn gaplan i Marmaduke Gwynne o’r Garth. Yn 1763 trosglwyddodd Langamarch i’w fab-yng-nghyfraith Hugh Jones, tad Theophilus Jones, hanesydd sir Frycheiniog. Bu farw ar 11 Medi 1767 ac mae’n gorwedd ym mynwent Llangamarch.[[cite:t3b-llangammarch-theo]]",
    "## Tŷ’r ffynnon",
    "Nodwyd y ffynnon yn Nôl-y-coed fel ‘mineral spring’ ar fap y degwm yn 1846. Ehangwyd tŷ ffynnon 1893 ar ôl 1905. Dywedir bod drwm pen y ffynnon wedi’i addurno â mosaig a bandiau o batrwm allwedd, a bu ganddo bigau addurnol gynt. Wrth ei ochr mae sylfeini tŷ gwydr â llawr mosaig, ac ar gyrion y dref tyfodd sba arall yn Victoria Wells.[[cite:g02-blb-dolycoed]]",
])

# ---------------------------------------------------------------- Goodwick
_morgan("t3b-morgan-goodwick",
        "Goodwick: some say it is a corrupt form of the Welsh coedwig, a forest; Morgan takes it for a mixed name of good and the Norse wick, a creek or bay, recalling the ninth and tenth centuries, when the creeks and islands of the Welsh coast, above all in Pembrokeshire, were raided by the Vikings.",
        "Wdig: dywed rhai mai ffurf lwgr ar coedwig yw; cymer Morgan mai enw cymysg yw, o good a’r gair Llychlynnaidd wick, cilfach neu fae, sy’n cofio’r nawfed a’r ddegfed ganrif, pan ysbeiliwyd cilfachau ac ynysoedd glannau Cymru, yn enwedig yn Sir Benfro, gan y Llychlynwyr.")
CITES["t3b-coflein-fglight"] = dict(short=("Coflein: Fishguard Harbour breakwater", "Coflein: morglawdd Harbwr Abergwaun"), t="Fishguard Harbour, breakwater and lighthouse (NPRN 309558)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru"),
    note=("The breakwater was later lengthened to about 850 m, with a lighthouse at its eastern end; a Notice to Mariners in the County Echo of 12 April 1906 promised a red light flashing every five seconds, 46 feet above high water, of about 5,700 candle power and seen about 12 miles in clear weather, with a fog bell sounded every 10 seconds.",
          "Estynnwyd y morglawdd wedyn i tua 850 m, gyda goleudy ar ei ben dwyreiniol; addawodd Hysbysiad i Forwyr yn y County Echo ar 12 Ebrill 1906 olau coch yn fflachio bob pum eiliad, 46 troedfedd uwchlaw’r penllanw, o tua 5,700 o ganhwyllau ac i’w weld tua 12 milltir mewn tywydd clir, gyda chloch niwl yn canu bob 10 eiliad."),
    url="https://coflein.gov.uk/en/site/309558", lang="en")

ADD["town-goodwick"] = dict(en=[
    "## The name",
    "Some have taken Goodwick for the Welsh coedwig, a wood. T. Morgan thought it a mixed name, good and the Norse wick, a creek or bay, from the days when Viking ships raided the creeks and islands of the Pembrokeshire coast in the ninth and tenth centuries. In Welsh the town is Wdig.[[cite:t3b-morgan-goodwick]]",
    "## The light on the breakwater",
    "The breakwater was later lengthened to about 850 metres, with a lighthouse at its end. A notice to mariners in the County Echo of 12 April 1906 promised a red light flashing every five seconds, 46 feet above high water, of about 5,700 candle power and seen twelve miles away in clear weather, and a fog bell ringing every ten seconds.[[cite:t3b-coflein-fglight]]",
    "## An ocean port",
    "The Great Western Railway opened Fishguard and Goodwick station in 1899 and planned more than a ferry harbour: a terminal for the Atlantic liners on the East Breakwater, reached by a new line of two miles with a deep cutting and two tunnels. The silt of the bay ended the plan, and the East Breakwater was left unfinished.[[cite:g03-herald-fgport]]",
    "## London in five hours",
    "A guide to the port of 1913 told travellers from America that London was 262 miles away and reached in under five hours, with a single short stop at Cardiff. Their luggage was labelled ‘London, via Fishguard’ in white on purple, and at the quay by the station lay the turbine steamers to Rosslare.[[cite:g03-herald-fgport]]",
], cy=[
    "## Yr enw",
    "Mae rhai wedi cymryd mai coedwig yw Goodwick. Tybiai T. Morgan mai enw cymysg ydoedd, good a’r gair Llychlynnaidd wick, cilfach neu fae, o’r dyddiau pan ysbeiliai llongau’r Llychlynwyr gilfachau ac ynysoedd glannau Penfro yn y nawfed a’r ddegfed ganrif. Yn Gymraeg Wdig yw’r dref.[[cite:t3b-morgan-goodwick]]",
    "## Y golau ar y morglawdd",
    "Estynnwyd y morglawdd wedyn i tua 850 metr, gyda goleudy ar ei ben. Addawodd hysbysiad i forwyr yn y County Echo ar 12 Ebrill 1906 olau coch yn fflachio bob pum eiliad, 46 troedfedd uwchlaw’r penllanw, o tua 5,700 o ganhwyllau ac i’w weld ddeuddeng milltir i ffwrdd mewn tywydd clir, a chloch niwl yn canu bob deg eiliad.[[cite:t3b-coflein-fglight]]",
    "## Porthladd y cefnfor",
    "Agorodd Rheilffordd y Great Western orsaf Abergwaun ac Wdig yn 1899 a chynllunio mwy na harbwr fferi: terfynfa i longau mawr yr Iwerydd ar y Morglawdd Dwyreiniol, a lein newydd o ddwy filltir ati gyda thorlan ddofn a dau dwnnel. Rhoddodd llaid y bae ben ar y cynllun, a gadawyd y Morglawdd Dwyreiniol heb ei orffen.[[cite:g03-herald-fgport]]",
    "## Llundain mewn pum awr",
    "Dywedai arweinlyfr i’r porthladd yn 1913 wrth deithwyr o America fod Llundain 262 milltir i ffwrdd a’i chyrraedd mewn llai na phum awr, gydag un arhosiad byr yng Nghaerdydd. Labelid eu bagiau ‘London, via Fishguard’ mewn gwyn ar borffor, ac wrth y cei ger yr orsaf gorweddai’r agerlongau tyrbin i Rosslare.[[cite:g03-herald-fgport]]",
])


_GERALD_URL = "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt"


def _gerald(key, ch, en, cy):
    CITES[key] = dict(short=("Gerald of Wales, Itinerary, " + ch, "Gerallt Gymro, Hanes y Daith, " + ch),
                      t="The Itinerary through Wales, book " + ch + ", with Hoare’s notes (Everyman edition)",
                      by=("Giraldus Cambrensis, trans. R. C. Hoare, Everyman’s Library", "Gerallt Gymro, cyf. R. C. Hoare, Everyman’s Library"),
                      note=(en, cy), url=_GERALD_URL, lang="en")


# ---------------------------------------------------------------- St Clears
_morgan("t3b-morgan-stclears",
        "St Clears: the Normans, soon after the conquest, built a castle and a church here, the church dedicated to one of their own people, St Clar; hence the name; in the Myvyrian Archaiology it is called Sain Cler and St Clares; the saint died a martyr in Normandy on 4 November 894.",
        "Sanclêr: cododd y Normaniaid, yn fuan wedi’r goncwest, gastell ac eglwys yma, a’r eglwys wedi’i chysegru i un o’u pobl eu hunain, Sant Clar; dyna’r enw; yn y Myvyrian Archaiology fe’i gelwir yn Sain Cler a St Clares; bu farw’r sant yn ferthyr yn Normandi ar 4 Tachwedd 894.")
_gerald("t3b-gerald-stclears", "I.10",
        "On the journey from Carmarthen towards the Cistercian abbey of Whitland (Alba Domus, Tŷ Gwyn ar Daf) the party passed near the castle of St Clare; Hoare’s note says the castle stood on the banks of the Cathgenny not far from its meeting with the Taf, that not one stone of it is left, but that the raised mound on which the citadel stood still marks its site.",
        "Ar y daith o Gaerfyrddin tua abaty Sistersaidd Hendy-gwyn (Alba Domus, Tŷ Gwyn ar Daf) aeth y fintai heibio i gastell Sanclêr; dywed nodyn Hoare fod y castell ar lan y Cathgenny heb fod ymhell o’i chymer â’r Taf, nad oes un garreg ohono ar ôl, ond bod y twmpath y safai’r gorthwr arno yn dal i nodi’r safle.")
_lloyd("t3b-lloyd-stclears", "II",
       "William fitz Hay, a son of the famous Nest, held St Clears in the twelfth century (Lloyd, citing Gerald).",
       "William fitz Hay, un o feibion Nest enwog, oedd yn dal Sanclêr yn y ddeuddegfed ganrif (Lloyd, gan ddyfynnu Gerallt).")
_brut("t3b-brut-stclears",
      "Under 1189: in the year King Henry died and his son Richard was crowned, ‘the lord Rhys took possession of the castles of St. Clare and Aber Corran and Llanstephan’; under 1215, St Clare is in the list of castles won on Llywelyn ab Iorwerth’s winter march, after which the princes returned ‘happy and joyful with victory’, in such fine winter weather as had never been seen before.",
      "Dan 1189: yn y flwyddyn y bu farw’r Brenin Harri ac y coronwyd Rhisiart ei fab, cymerodd yr Arglwydd Rhys gestyll Sanclêr, Abercorran a Llansteffan; dan 1215, mae Sanclêr yn rhestr y cestyll a enillwyd ar ymgyrch aeaf Llywelyn ab Iorwerth, ac wedi hynny dychwelodd y tywysogion ‘yn llawen ac yn hyfryd o fuddugoliaeth’, mewn tywydd gaeaf mor deg na welwyd ei fath erioed.")
CITES["t3b-teilo-cywyn"] = dict(short=("Life of St Teilo (Book of Llandaf)", "Buchedd Teilo (Llyfr Llandaf)"), t="Vita Sancti Teliaui (Liber Landavensis), ed. and trans. J. R. Guy, notes 71 and 119",
    by=("The Cult of Saints in Wales project, 2023", "Prosiect Cwlt y Seintiau yng Nghymru, 2023"),
    note=("The Life says Teilo raised a dead man named Distynnig on the river Cywyn (Couin); among Teilo’s churches it lists Lannteliau Apercouin, in modern Welsh Llandeilo Abercywyn, a church dedicated to St Teilo at the mouth of the river Cywyn, probably the place meant in the story of Distynnig.",
          "Dywed y Fuchedd i Deilo godi gŵr marw o’r enw Distynnig ar afon Cywyn (Couin); ymhlith eglwysi Teilo mae’n rhestru Lannteliau Apercouin, yn Gymraeg heddiw Llandeilo Abercywyn, eglwys wedi’i chysegru i Sant Teilo wrth aber afon Cywyn, y lle a olygir, mae’n debyg, yn stori Distynnig."),
    url="https://saints.wales/wp-content/uploads/2023/01/TeliauiLL.pdf", lang="en")

ADD["town-st-clears"] = dict(en=[
    "## Sain Cler",
    "The town takes its name from its church. The Normans, T. Morgan wrote in 1912, built a castle and a church here soon after they came, and gave the church to St Clar, a saint of their own country, who died a martyr in Normandy on 4 November 894. In the Myvyrian Archaiology the place is called Sain Cler.[[cite:t3b-morgan-stclears]]",
    "The castle stood on the bank of the Cathgenny, not far from where it meets the Taf. Not one stone of it is left, Gerald’s translator Sir Richard Colt Hoare noted, but the great mound on which its keep stood still marks the place. Gerald himself passed by in 1188, with Archbishop Baldwin, on the road from Carmarthen to the Cistercian abbey of Whitland, Tŷ Gwyn ar Daf.[[cite:t3b-gerald-stclears]]",
    "## The Lord Rhys and Llywelyn",
    "In the twelfth century St Clears was held by William fitz Hay, one of the sons of the famous Nest. In 1189, the year King Henry II died, the Lord Rhys took the castles of St Clears, Abercorran and Llansteffan, as Brut y Tywysogion tells.[[cite:t3b-lloyd-stclears,t3b-brut-stclears]]",
    "St Clears is named again in 1215, in the Brut’s list of the nine castles won on Llywelyn ab Iorwerth’s great winter march through the south. When it was over, the chronicler wrote, the princes went home ‘happy and joyful with victory’, in such fine winter weather as had never been seen or heard of before.[[cite:t3b-brut-stclears,g03-brut-1215]]",
    "## Teilo on the Cywyn",
    "The Life of St Teilo in the Book of Llandaf tells that Teilo raised a dead man named Distynnig on the bank of the river Cywyn, and among the saint’s churches it names Lannteliau Apercouin, Llandeilo Abercywyn, the church of Teilo at the mouth of the Cywyn.[[cite:t3b-teilo-cywyn]]",
], cy=[
    "## Sain Cler",
    "O’i heglwys y caiff y dref ei henw. Cododd y Normaniaid, meddai T. Morgan yn 1912, gastell ac eglwys yma yn fuan wedi iddyn nhw gyrraedd, a rhoi’r eglwys i Sant Clar, sant o’u gwlad eu hunain, a fu farw’n ferthyr yn Normandi ar 4 Tachwedd 894. Yn y Myvyrian Archaiology gelwir y lle yn Sain Cler.[[cite:t3b-morgan-stclears]]",
    "Safai’r castell ar lan y Cathgenny, heb fod ymhell o’r man lle mae’n cwrdd â’r Taf. Nid oes un garreg ohono ar ôl, nododd Syr Richard Colt Hoare, cyfieithydd Gerallt, ond mae’r twmpath mawr y safai’r gorthwr arno yn dal i nodi’r lle. Aeth Gerallt ei hun heibio yn 1188, gyda’r Archesgob Baldwin, ar y ffordd o Gaerfyrddin i abaty Sistersaidd Hendy-gwyn, Tŷ Gwyn ar Daf.[[cite:t3b-gerald-stclears]]",
    "## Yr Arglwydd Rhys a Llywelyn",
    "Yn y ddeuddegfed ganrif William fitz Hay, un o feibion Nest enwog, oedd yn dal Sanclêr. Yn 1189, y flwyddyn y bu farw’r Brenin Harri II, cymerodd yr Arglwydd Rhys gestyll Sanclêr, Abercorran a Llansteffan, fel y dywed Brut y Tywysogion.[[cite:t3b-lloyd-stclears,t3b-brut-stclears]]",
    "Enwir Sanclêr eto yn 1215, yn rhestr y Brut o’r naw castell a enillwyd ar ymgyrch aeaf fawr Llywelyn ab Iorwerth drwy’r de. Wedi’r cyfan, ysgrifennodd y croniclydd, aeth y tywysogion adref ‘yn llawen ac yn hyfryd o fuddugoliaeth’, mewn tywydd gaeaf mor deg na welwyd ac na chlywyd ei fath erioed.[[cite:t3b-brut-stclears,g03-brut-1215]]",
    "## Teilo ar lan y Cywyn",
    "Mae Buchedd Sant Teilo yn Llyfr Llandaf yn adrodd i Deilo godi gŵr marw o’r enw Distynnig ar lan afon Cywyn, ac ymhlith eglwysi’r sant mae’n enwi Lannteliau Apercouin, Llandeilo Abercywyn, eglwys Teilo wrth aber y Cywyn.[[cite:t3b-teilo-cywyn]]",
])


# ---------------------------------------------------------------- Mynachlog-ddu
_morgan("t3b-morgan-mynachlog",
        "Mynachlog Ddu: black monastery, that is, a monastery belonging to the Black Friars.",
        "Mynachlog-ddu: mynachlog ddu, hynny yw, mynachlog yn perthyn i’r Brodyr Duon.")
CITES["t3b-dwb-waldo-stone"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), t="WILLIAMS, WALDO (1904–1971), poet",
    by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Homage has been paid to him with a series of memorials; the chief memorial stone is on Rhos-fach common in Mynachlog-ddu, inscribed with the opening lines of ‘Preseli’, ‘Mur fy mebyd, Foel Drigarn, Carn Gyfrwy, Tal Mynydd / Wrth fy nghefn ym mhob annibyniaeth barn’; ‘Preseli’, the crowning achievement of his work of 1939–46, was written in support of the campaign against the War Office’s plan for a military training area on the Preseli hills, and ends with the line ‘Cadwn y mur rhag y bwystfil, cadwn y ffynnon rhag y baw’.",
          "Talwyd teyrnged iddo drwy godi cyfres o gofebau; ar Ros-fach ger Mynachlog-ddu y ceir y prif faen coffa, ac arno eiriau agoriadol y gerdd ‘Preseli’, ‘Mur fy mebyd, Foel Drigarn, Carn Gyfrwy, Tal Mynydd / Wrth fy nghefn ym mhob annibyniaeth barn’; ‘Preseli’ yw uchafbwynt ei waith rhwng 1939 a 1946, a’r cefndir oedd ymgyrch pobl y Preseli yn erbyn bwriad y Weinyddiaeth Amddiffyn i droi’r mynydd-dir yn faes ymarfer milwrol; mae’n cloi â’r llinell ‘Cadwn y mur rhag y bwystfil, cadwn y ffynnon rhag y baw’."),
    url="https://biography.wales/article/s11-WILL-WAL-1904", lang="en")

ADD["town-mynachlog-ddu"] = dict(en=[
    "## Nigra Grangia",
    "The name means ‘the black monastery’. In 1118 William FitzMartin gave the whole of this upland, as part of the grange the monks called Nigra Grangia, to the monks of St Dogmaels Abbey, and it stayed theirs until the Dissolution, when it passed to John Bradshaw. Glynsaithmaen is one of the farmsteads that stood here in the 17th century.[[cite:t3b-morgan-mynachlog,g03-heneb-mynachlog]]",
    "Slate was worked here too. The Lower Tyrch quarry on the slopes of Foel Dyrch was opened in the late 18th century and kept going until 1939, and the cottages built for its quarrymen helped the village to grow.[[cite:g03-heneb-mynachlog]]",
    "## Twm Carnabwth",
    "Thomas Rees was born at Carnabwth in the parish, a big man who won great fame for boxing at the fairs. A month after Rebecca’s Daughters broke the gate at Efail-wen, a new gate was put up there, and they came back and broke that one too. It was the last toll-gate ever to stand at Efail-wen.[[cite:pi-twm-dwb,g03-stdavids-twm]]",
    "Twm became a member of Bethel, the Baptist chapel of Mynachlog-ddu. He lived in a house called Trial and died there on 17 November 1876, and his stone in Bethel graveyard says that he was 70 years old.[[cite:pi-twm-dwb]]",
    "## Waldo’s stone",
    "On Rhos-fach common stands the chief memorial to Waldo Williams. It carries the opening lines of his poem ‘Preseli’: ‘Mur fy mebyd, Foel Drigarn, Carn Gyfrwy, Tal Mynydd’, the wall of his boyhood. He wrote it in support of the people of the Preseli when the War Office planned to make their hills a training ground, and it ends with one of his most famous lines: ‘Cadwn y mur rhag y bwystfil, cadwn y ffynnon rhag y baw’.[[cite:t3b-dwb-waldo-stone]]",
], cy=[
    "## Nigra Grangia",
    "Ystyr yr enw yw ‘y fynachlog ddu’. Yn 1118 rhoddodd William FitzMartin yr holl ucheldir hwn, yn rhan o’r faenor a alwai’r mynaich yn Nigra Grangia, i fynaich abaty Llandudoch, ac yn eiddo iddynt y bu hyd y Diddymu, pan aeth i John Bradshaw. Mae Glynsaithmaen yn un o’r ffermydd a safai yma yn yr 17eg ganrif.[[cite:t3b-morgan-mynachlog,g03-heneb-mynachlog]]",
    "Câi llechi eu gweithio yma hefyd. Agorwyd chwarel Tyrch Isaf ar lethrau Foel Dyrch ddiwedd y 18fed ganrif a bu’n gweithio hyd 1939, a helpodd y bythynnod a godwyd i’w chwarelwyr i’r pentref dyfu.[[cite:g03-heneb-mynachlog]]",
    "## Twm Carnabwth",
    "Ganwyd Thomas Rees yng Ngharnabwth yn y plwyf, gŵr mawr a enillodd fri am focsio yn y ffeiriau. Fis wedi i Ferched Beca dorri’r glwyd yn Efail-wen, codwyd clwyd newydd yno, a daethant yn ôl a thorri honno hefyd. Hi oedd y glwyd dollau olaf erioed yn Efail-wen.[[cite:pi-twm-dwb,g03-stdavids-twm]]",
    "Daeth Twm yn aelod ym Methel, capel y Bedyddwyr ym Mynachlog-ddu. Roedd yn byw mewn tŷ o’r enw Trial a bu farw yno ar 17 Tachwedd 1876, ac mae ei garreg ym mynwent Bethel yn dweud ei fod yn 70 oed.[[cite:pi-twm-dwb]]",
    "## Carreg Waldo",
    "Ar gomin Rhos-fach saif y brif gofeb i Waldo Williams. Arni mae llinellau agoriadol ei gerdd ‘Preseli’: ‘Mur fy mebyd, Foel Drigarn, Carn Gyfrwy, Tal Mynydd’. Fe’i canodd i gefnogi pobl y Preseli pan fwriadai’r Swyddfa Ryfel droi eu mynyddoedd yn faes ymarfer, ac mae’n cloi ag un o’i linellau enwocaf: ‘Cadwn y mur rhag y bwystfil, cadwn y ffynnon rhag y baw’.[[cite:t3b-dwb-waldo-stone]]",
])


# ---------------------------------------------------------------- Llanidloes
_morgan("t3b-morgan-llanidloes",
        "Llanidloes: Idloes, a saint of the seventh century, is the patron saint of the church.",
        "Llanidloes: Idloes, sant o’r seithfed ganrif, yw nawddsant yr eglwys.")
_wcd("t3b-wcd-idloes",
     "IDLOES ap GWYDDNABI: the saint of Llanidloes in Arwystli, Powys Wenwynwyn; commemorated on 6 September; his pedigree is given in Bonedd y Saint and he is given a daughter, Meddwid, in Achau’r Saint; a proverb is ascribed to him in ‘Englynion y Clyweid’ in Llanstephan MS 27.",
     "IDLOES ap GWYDDNABI: sant Llanidloes yn Arwystli, Powys Wenwynwyn; fe’i cofir ar 6 Medi; rhoddir ei ach ym Monedd y Saint a rhoddir iddo ferch, Meddwid, yn Achau’r Saint; priodolir dihareb iddo yn ‘Englynion y Clyweid’ yn Llawysgrif Llansteffan 27.")
CITES["t3b-blb-llanidloesmh"] = dict(short=("Cadw listing (British Listed Buildings)", "Rhestriad Cadw (British Listed Buildings)"), t="Old Market Hall, Llanidloes (Cadw 8317, Grade I)",
    by=("Cadw listing text, via British Listed Buildings", "Testun rhestru Cadw, drwy British Listed Buildings"),
    note=("The date 1738 on the weathervane relates to the rebuilding of the belfry; the stone plinths of the timber piers came from the ruined house Middle Glandulas in 1813; attempts in the 1860s and 1870s to buy the building for demolition were resisted; the Working Men’s Institute and Library moved here in 1897 and to the new Town Hall in 1908; the Corporation bought the hall in 1918 and opened it as a museum of local history in 1933; one roof truss once partitioned off the gaol at the south end of the upper floor.",
          "Mae’r dyddiad 1738 ar y ceiliog gwynt yn ymwneud ag ailgodi’r clochdy; daeth y sylfeini carreg dan y pileri pren o’r tŷ adfeiliedig Middle Glandulas yn 1813; gwrthwynebwyd ymdrechion yn y 1860au a’r 1870au i brynu’r adeilad i’w chwalu; symudodd Sefydliad a Llyfrgell y Gweithwyr yma yn 1897 ac i’r Neuadd y Dref newydd yn 1908; prynodd y Gorfforaeth y neuadd yn 1918 a’i hagor yn amgueddfa hanes lleol yn 1933; bu un o gyplau’r to unwaith yn cau’r carchar ym mhen deheuol y llawr uchaf."),
    url="https://britishlistedbuildings.co.uk/300008317-old-market-hall-llanidloes", lang="en")
CITES["t3b-powys-vanrail"] = dict(short=("Powys County Archives", "Archifau Sir Powys"), t="Llanidloes: the mining industry, the Van Mines",
    by=("Powys County Archives Office, history.powys.org.uk", "Swyddfa Archifau Sir Powys, history.powys.org.uk"),
    note=("The route of a track from the early mines in the hills north-west of Llanidloes to the Roman station at Caersws was closely followed, in 1871, by a railway line from the Van Mine to Caersws station; the rise in the mine’s shares led to large investment in new machinery and the employment of many more workers.",
          "Dilynwyd llwybr hen drac o’r mwyngloddiau cynnar yn y bryniau i’r gogledd-orllewin o Lanidloes i’r orsaf Rufeinig yng Nghaersŵs yn agos, yn 1871, gan reilffordd o fwynglawdd y Fan i orsaf Caersŵs; arweiniodd y codiad yng ngwerth cyfrannau’r mwynglawdd at fuddsoddi mawr mewn peiriannau newydd a chyflogi llawer mwy o weithwyr."),
    url="https://history.powys.org.uk/history/llani/van1.html", lang="en")
CITES["t3b-dwb-tpowell"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), t="POWELL, THOMAS, chartist (by David Williams, 1959)",
    by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Thomas Powell, born at Newtown, an ironmonger at Welshpool, was an early supporter of Chartist principles in mid-Wales, and condemned recourse to physical force; rioting broke out at Llanidloes on 30 April 1839; Powell hastened there and urged the rioters to abstain from violence, and he rescued Armishaw, the badly injured Welshpool policeman, and helped him home.",
          "Roedd Thomas Powell, a aned yn y Drenewydd ac a oedd yn haearnwerthwr yn y Trallwng, yn un o gefnogwyr cynnar egwyddorion y Siartwyr yng nghanolbarth Cymru, a chondemniodd ddefnyddio grym; torrodd terfysg allan yn Llanidloes ar 30 Ebrill 1839; brysiodd Powell yno ac annog y terfysgwyr i ymatal rhag trais, ac achubodd Armishaw, plismon y Trallwng a oedd wedi’i anafu’n ddrwg, a’i helpu adref."),
    url="https://biography.wales/article/s-POWE-THO-1839", lang="en")

ADD["town-llanidloes"] = dict(en=[
    "## St Idloes",
    "The town is the llan of Idloes, a saint of the seventh century. His pedigree is kept in Bonedd y Saint, the old Welsh roll of the descent of the saints, and Achau’r Saint gives him a daughter, Meddwid. A Welsh proverb is put in his mouth in the verses called ‘Englynion y Clyweid’, and his feast falls on 6 September.[[cite:t3b-morgan-llanidloes,t3b-wcd-idloes]]",
    "## The market hall’s long life",
    "The Old Market Hall has been mended and cared for down the centuries. Its belfry was rebuilt in 1738, the date on its weathervane, and in 1813 its timber posts were set on stone bases brought from Middle Glandulas. A small gaol once stood at the south end of its upper floor. When there were moves to buy it and pull it down in the 1860s and 1870s, they were resisted. The Working Men’s Institute and Library met in it from 1897, and in 1933 it opened as the town’s museum.[[cite:t3b-blb-llanidloesmh]]",
    "## The Van railway",
    "An old track ran from the first mines in the hills north-west of the town to the Roman station at Caersws, and in 1871 a railway was laid along almost the same line, from the Van Mine to Caersws station. The wealth of the Van brought new machinery and work for many more miners.[[cite:t3b-powys-vanrail]]",
    "## Thomas Powell in 1839",
    "In the days of the Chartists, rioting broke out at Llanidloes on 30 April 1839. Thomas Powell of Newtown, one of the first in mid-Wales to take up the Charter, who had always spoken against the use of force, hurried to the town and begged the crowd to keep from violence. He rescued a badly hurt Welshpool policeman and helped him home.[[cite:t3b-dwb-tpowell]]",
], cy=[
    "## Sant Idloes",
    "Llan Idloes yw’r dref, sant o’r seithfed ganrif. Cedwir ei ach ym Monedd y Saint, yr hen restr Gymraeg o dras y saint, ac mae Achau’r Saint yn rhoi iddo ferch, Meddwid. Rhoddir dihareb Gymraeg yn ei enau yn y penillion a elwir ‘Englynion y Clyweid’, ac mae ei ŵyl ar 6 Medi.[[cite:t3b-morgan-llanidloes,t3b-wcd-idloes]]",
    "## Hir oes yr hen neuadd farchnad",
    "Mae’r Hen Neuadd Farchnad wedi’i thrwsio a’i gwarchod ar hyd y canrifoedd. Ailgodwyd ei chlochdy yn 1738, y dyddiad ar ei cheiliog gwynt, ac yn 1813 gosodwyd ei physt pren ar sylfeini carreg o Middle Glandulas. Bu carchar bach unwaith ym mhen deheuol ei llawr uchaf. Pan fu ymdrechion i’w phrynu a’i chwalu yn y 1860au a’r 1870au, fe’u gwrthwynebwyd. Bu Sefydliad a Llyfrgell y Gweithwyr yn cwrdd ynddi o 1897, ac yn 1933 fe’i hagorwyd yn amgueddfa’r dref.[[cite:t3b-blb-llanidloesmh]]",
    "## Rheilffordd y Fan",
    "Rhedai hen drac o’r mwyngloddiau cyntaf yn y bryniau i’r gogledd-orllewin o’r dref i’r orsaf Rufeinig yng Nghaersŵs, ac yn 1871 gosodwyd rheilffordd ar hyd yr un llwybr bron, o fwynglawdd y Fan i orsaf Caersŵs. Daeth cyfoeth y Fan â pheiriannau newydd a gwaith i lawer mwy o fwynwyr.[[cite:t3b-powys-vanrail]]",
    "## Thomas Powell yn 1839",
    "Yn nyddiau’r Siartwyr, torrodd terfysg allan yn Llanidloes ar 30 Ebrill 1839. Brysiodd Thomas Powell o’r Drenewydd, un o’r cyntaf yn y canolbarth i gefnogi’r Siarter, a fu erioed yn siarad yn erbyn defnyddio grym, i’r dref ac erfyn ar y dyrfa i ymatal rhag trais. Achubodd blismon o’r Trallwng a oedd wedi’i anafu’n ddrwg a’i helpu adref.[[cite:t3b-dwb-tpowell]]",
])


# ---------------------------------------------------------------- Hay-on-Wye
_LEWIS_BY = ("Samuel Lewis, London, 1849 (British History Online)", "Samuel Lewis, Llundain, 1849 (British History Online)")


def _lewis(key, title, en, cy, url):
    CITES[key] = dict(short=("Lewis, Topographical Dictionary (1849)", "Lewis, Topographical Dictionary (1849)"),
                      t="A Topographical Dictionary of Wales: " + title, by=_LEWIS_BY, note=(en, cy), url=url, lang="en")


_morgan("t3b-morgan-hay",
        "Hay: the original name was Gelli, an enclosed park or forest, a grove; the present name is supposed to come from the Norman-French haye or haie, at first the hedge or enclosure itself, and later the wood and ground enclosed.",
        "Y Gelli: yr enw gwreiddiol oedd Gelli, parc neu goedwig wedi’i chau, llwyn; credir bod yr enw presennol yn dod o’r Ffrangeg Normanaidd haye neu haie, ar y dechrau y clawdd neu’r cae ei hun, ac yn ddiweddarach y coed a’r tir a gaewyd.")
_lewis("t3b-lewis-hay", "Hay",
       "The castle was said to have been raised in one night by the strength of Maud de St Valeri, known to the Welsh country people as ‘Moll Walbee’; the old church of St John in the centre of the town was used as a school-house in 1684 and part fell in 1700; St Mary’s, at the west end overlooking the Wye, with a square west tower and arches enriched with the toothed ornament, was rebuilt in 1833–4 with 720 sittings; its silver chalice is inscribed ‘Our Lady Paris of the Haia’ and is apparently of great antiquity; a stone bridge of seven arches over the Wye was destroyed by a flood in 1795; a woollen manufactory employed seventy to eighty people making fine Welsh flannels and flannel shirting for the colliers and miners of the south; the Hay tramroad, built early in the century from the head of the Brecknockshire canal at Brecon to Eardisley and Kington, brought coal and lime, and its wagons went back laden with farm produce.",
       "Dywedid i’r castell gael ei godi mewn un noson gan nerth Maud de St Valeri, a adwaenid gan werin Cymru fel ‘Moll Walbee’; defnyddiwyd hen eglwys Sant Ioan yng nghanol y dref yn ysgoldy yn 1684 a syrthiodd rhan ohoni yn 1700; ailgodwyd eglwys y Santes Fair, ym mhen gorllewinol y dref uwchlaw’r Gwy, gyda thŵr sgwâr a bwâu wedi’u haddurno â’r addurn dannedd, yn 1833–4 gyda 720 o seddau; mae ei chwpan cymun arian yn dwyn y geiriau ‘Our Lady Paris of the Haia’ ac mae’n hen iawn yn ôl pob golwg; dinistriwyd pont garreg saith bwa dros y Gwy gan lifogydd yn 1795; cyflogai ffatri wlân rhwng saith deg ac wyth deg o bobl yn gwneud gwlanen Gymreig fain a gwlanen crysau i lowyr a mwynwyr y de; daeth tramffordd y Gelli, a godwyd yn gynnar yn y ganrif o ben camlas Brycheiniog yn Aberhonddu i Eardisley a Kington, â glo a chalch, ac âi ei wagenni yn ôl yn llawn o gynnyrch fferm.",
       "https://www.british-history.ac.uk/topographical-dict/wales/pp411-418")

ADD["town-hay-on-wye"] = dict(en=[
    "## The hedge and the grove",
    "The two names of the town say the same thing in two languages. Gelli is a grove, a wood enclosed within a fence, and the English name comes from the Norman-French haie, which first meant the hedge itself and later the wood and the ground it held. So, as T. Morgan put it, the Norman castle gave the town a new name for the old Welsh one.[[cite:t3b-morgan-hay]]",
    "## Moll Walbee",
    "The people of Hay told that their castle was raised in a single night by the strength of Maud de St Valeri, wife of William de Breos, whom the Welsh country people called Moll Walbee. In 1849 a worn stone figure in the churchyard was still said, in the town, to be her memorial.[[cite:t3b-lewis-hay]]",
    "## St Mary’s by the Wye",
    "The old church of St John stood in the middle of the town and served as a school-house in 1684. St Mary’s, at the west end above the river, was rebuilt in 1833–4. Its silver chalice bears the words ‘Our Lady Paris of the Haia’ and is very old.[[cite:t3b-lewis-hay]]",
    "## Flannel and the tramroad",
    "In Samuel Lewis’s day a woollen mill in Hay gave work to seventy or eighty people, making fine Welsh flannel and flannel shirts for the colliers and miners of the south. The Hay tramroad, laid early in the 19th century from the canal head at Brecon to Kington, brought coal and lime up to the town, and its wagons went back loaded with the produce of the farms.[[cite:t3b-lewis-hay]]",
], cy=[
    "## Y clawdd a’r llwyn",
    "Mae dau enw’r dref yn dweud yr un peth mewn dwy iaith. Llwyn yw gelli, coed wedi’u cau o fewn ffens, ac mae’r enw Saesneg yn dod o’r Ffrangeg Normanaidd haie, a olygai i ddechrau y clawdd ei hun ac yn ddiweddarach y coed a’r tir o’i fewn. Felly, fel y dywedodd T. Morgan, rhoddodd y castell Normanaidd enw newydd i’r dref yn lle’r hen enw Cymraeg.[[cite:t3b-morgan-hay]]",
    "## Moll Walbee",
    "Dywedai pobl y Gelli i’w castell gael ei godi mewn un noson gan nerth Maud de St Valeri, gwraig William de Breos, a alwai gwerin Cymru yn Moll Walbee. Yn 1849 dywedid yn y dref o hyd mai cofeb iddi hi oedd hen ddelw garreg dreuliedig yn y fynwent.[[cite:t3b-lewis-hay]]",
    "## Y Santes Fair ar lan y Gwy",
    "Safai hen eglwys Sant Ioan yng nghanol y dref a bu’n ysgoldy yn 1684. Ailgodwyd eglwys y Santes Fair, ym mhen gorllewinol y dref uwchlaw’r afon, yn 1833–4. Mae ei chwpan cymun arian yn dwyn y geiriau ‘Our Lady Paris of the Haia’ ac mae’n hen iawn.[[cite:t3b-lewis-hay]]",
    "## Gwlanen a’r dramffordd",
    "Yn nyddiau Samuel Lewis rhoddai melin wlân yn y Gelli waith i saith deg neu wyth deg o bobl, yn gwneud gwlanen Gymreig fain a chrysau gwlanen i lowyr a mwynwyr y de. Daeth tramffordd y Gelli, a osodwyd yn gynnar yn y 19eg ganrif o ben y gamlas yn Aberhonddu i Kington, â glo a chalch i fyny i’r dref, ac âi ei wagenni yn ôl yn llawn o gynnyrch y ffermydd.[[cite:t3b-lewis-hay]]",
])


# ---------------------------------------------------------------- Llanfyllin
_morgan("t3b-morgan-llanfyllin",
        "Llanfyllin: from Myllin, to whom the church was dedicated; Myllin is an old Welsh word implying a violet.",
        "Llanfyllin: o Myllin, y cysegrwyd yr eglwys iddo; hen air Cymraeg yw myllin sy’n golygu fioled.")
_lbs("t3b-lbs-moling", "III",
     "The church of Llanfyllin is dedicated to S. Moling, or Myllin; his holy well in the parish, Ffynnon Fyllin or Ffynnon Coed Llan, is beside the by-road from the Rectory to the top of Coed Llan; the Irish and Welsh calendars agree on his day, 17 June; a fair was held at Llanfyllin on 17 June, Old Style, and is still held on the 28th; Dafydd ap Gwilym in the fourteenth century uses the oath ‘Myn Myllin nef!’",
     "Mae eglwys Llanfyllin wedi’i chysegru i Sant Moling, neu Myllin; mae ei ffynnon sanctaidd yn y plwyf, Ffynnon Fyllin neu Ffynnon Coed Llan, wrth y ffordd fach o’r Rheithordy i ben Coed Llan; mae calendrau Iwerddon a Chymru yn cytuno ar ei ddydd, 17 Mehefin; cynhelid ffair yn Llanfyllin ar 17 Mehefin, yn ôl yr Hen Gyfrif, ac fe’i cynhelir o hyd ar yr 28ain; mae Dafydd ap Gwilym yn y bedwaredd ganrif ar ddeg yn tyngu ‘Myn Myllin nef!’",
     url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt")
_wcd("t3b-wcd-myllin",
     "MYLLIN, ST: the saint of Llanfyllin in Mechain, Powys Wenwynwyn, commemorated on 17 June; his day makes it reasonably certain that he is the Irish saint Mo-Ling Luachra, founder of the monastery of Tech Moling, St Mullins, on the Barrow, who died about 695; the Dublin copy of the Annals of Tigernach says he died inter Britones, among the Britons.",
     "MYLLIN, SANT: sant Llanfyllin ym Mechain, Powys Wenwynwyn, a gofir ar 17 Mehefin; mae ei ddydd yn ei gwneud yn weddol sicr mai ef yw’r sant Gwyddelig Mo-Ling Luachra, sylfaenydd mynachlog Tech Moling, St Mullins, ar afon Barrow, a fu farw tua 695; dywed copi Dulyn o Annales Tigernach iddo farw inter Britones, ymhlith y Brythoniaid.")
_lloyd("t3b-lloyd-mechain", "I",
       "The cantref of Mechain, bounded on the south by the Efyrnwy, was divided by a great forest into Mechain Uwch Coed and Mechain Is Coed; it was one of the most desirable parts of Powys, with much land fit for tillage and plenty of fish and game; Llys Fechain, the court of the cantref, stood on the banks of the Cain east of Llanfyllin, its site probably marked by the mound called Tomen Gastell.",
       "Roedd cantref Mechain, a ffiniai ag Efyrnwy i’r de, wedi’i rannu gan goedwig fawr yn Fechain Uwch Coed a Mechain Is Coed; roedd yn un o rannau mwyaf dymunol Powys, gyda llawer o dir âr a digon o bysgod a helwriaeth; safai Llys Fechain, llys y cantref, ar lannau’r Cain i’r dwyrain o Lanfyllin, a’r domen a elwir Tomen Gastell yn nodi’r safle, mae’n debyg.")
_lloyd("t3b-lloyd-bodyddon", "II",
       "In May 1257 Llywelyn ap Gruffudd won a success in Mechain Uwch Coed, where he took the castle of Bodyddon, not far from Llanfyllin; Bodyddon, locally ‘Bydyfon’, is a township in the parish of Llanfyllin, and within it is Tomen yr Allt, near Abernaint, which may well be the castle mound.",
       "Ym mis Mai 1257 cafodd Llywelyn ap Gruffudd lwyddiant ym Mechain Uwch Coed, lle cymerodd gastell Bodyddon, heb fod ymhell o Lanfyllin; trefgordd ym mhlwyf Llanfyllin yw Bodyddon, ‘Bydyfon’ ar lafar, ac ynddi mae Tomen yr Allt, ger Abernaint, a allai’n hawdd fod yn domen y castell.")
CITES["t3b-coflein-llanfyllin"] = dict(short=("Coflein", "Coflein"), t="Llanfyllin (NPRN 400455)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales (K. Steele, 2009, after Lewis 1833)", "Comisiwn Brenhinol Henebion Cymru (K. Steele, 2009, ar ôl Lewis 1833)"),
    note=("Malt was the town’s principal trade for much of its history, and there are a number of malt kilns around it; there were also tanneries, corn mills and a woollen mill, and a quarry north-west of the town; the weekly market was held beneath the Town Hall, which also served as a National School and was where all public business took place; Edward I later granted the town privileges and immunities.",
          "Brag oedd prif fasnach y dref am lawer o’i hanes, ac mae nifer o odynau brag o’i hamgylch; roedd yno hefyd danerdai, melinau ŷd a melin wlân, a chwarel i’r gogledd-orllewin o’r dref; cynhelid y farchnad wythnosol o dan Neuadd y Dref, a oedd hefyd yn Ysgol Genedlaethol ac yn fan cynnal holl fusnes cyhoeddus y dref; yn ddiweddarach rhoddodd Edward I freintiau a rhyddid i’r dref."),
    url="https://coflein.gov.uk/en/site/400455", lang="en")
CITES["t3b-ewj-llanfyllin"] = dict(short=("E. Wyn James, Ann Griffiths website", "E. Wyn James, gwefan Ann Griffiths"), t="Bala and the Bible",
    by=("E. Wyn James, Ann Griffiths Digital Website, Cardiff University", "E. Wyn James, Gwefan Ddigidol Ann Griffiths, Prifysgol Caerdydd"),
    note=("The stanza ‘Dyma Feibl annwyl Iesu’, probably by Richard Davies of Tywyn, first appeared in print, as far as is known, in a collection of hymns published by Thomas Owen in Llanfyllin, a market town in Montgomeryshire, in 1820; Llanfyllin is only a stone’s throw from Ann Griffiths’s home.",
          "Ymddangosodd y pennill ‘Dyma Feibl annwyl Iesu’, gan Richard Davies o Dywyn yn ôl pob tebyg, mewn print am y tro cyntaf, hyd y gwyddys, mewn casgliad o emynau a gyhoeddwyd gan Thomas Owen yn Llanfyllin, tref farchnad yn Sir Drefaldwyn, yn 1820; tafliad carreg yn unig yw Llanfyllin o gartref Ann Griffiths."),
    url="https://www.anngriffiths.cardiff.ac.uk/bible.html", lang="en")

ADD["town-llanfyllin"] = dict(en=[
    "## Myllin and Moling",
    "Myllin, T. Morgan noted, is an old Welsh word for a violet. The Lives of the British Saints take the town’s saint to be Moling, whose day, 17 June, is kept in both the Irish and the Welsh calendars, and the Annals of Tigernach say he died ‘among the Britons’ about 695. Dafydd ap Gwilym swore by him in the fourteenth century, ‘Myn Myllin nef!’, and his fair was held in the town on his feast day. His well, Ffynnon Fyllin, is beside the lane from the Rectory to the top of Coed Llan.[[cite:t3b-morgan-llanfyllin,t3b-lbs-moling,t3b-wcd-myllin]]",
    "## The court of Mechain",
    "Llanfyllin lay in Mechain, one of the richest parts of Powys, with good land for the plough and plenty of fish and game. Llys Fechain, the court of the cantref, stood on the banks of the Cain to the east of the town, where the mound called Tomen Gastell probably marks it.[[cite:t3b-lloyd-mechain]]",
    "In May 1257 Llywelyn ap Gruffudd took the castle of Bodyddon in the parish, and its mound may be Tomen yr Allt near Abernaint.[[cite:t3b-lloyd-bodyddon]]",
    "## Malt, market and hymns",
    "Malt was Llanfyllin’s chief trade for much of its history, and malt kilns still stand round the town, with tanneries, corn mills and a woollen mill beside them. The weekly market was held beneath the Town Hall, which was also the National School. In 1820 Thomas Owen of Llanfyllin printed a book of hymns that holds the first known printing of the verse ‘Dyma Feibl annwyl Iesu’.[[cite:t3b-coflein-llanfyllin,t3b-ewj-llanfyllin]]",
], cy=[
    "## Myllin a Moling",
    "Hen air Cymraeg am fioled yw myllin, nododd T. Morgan. Mae Lives of the British Saints yn ystyried mai Moling yw sant y dref, a’i ddydd, 17 Mehefin, wedi’i gadw yng nghalendrau Iwerddon a Chymru, a dywed Annales Tigernach iddo farw ‘ymhlith y Brythoniaid’ tua 695. Tyngodd Dafydd ap Gwilym iddo yn y bedwaredd ganrif ar ddeg, ‘Myn Myllin nef!’, a chynhelid ei ffair yn y dref ar ddydd ei ŵyl. Mae ei ffynnon, Ffynnon Fyllin, wrth y lôn o’r Rheithordy i ben Coed Llan.[[cite:t3b-morgan-llanfyllin,t3b-lbs-moling,t3b-wcd-myllin]]",
    "## Llys Mechain",
    "Roedd Llanfyllin ym Mechain, un o rannau cyfoethocaf Powys, gyda thir da i’r aradr a digon o bysgod a helwriaeth. Safai Llys Fechain, llys y cantref, ar lannau’r Cain i’r dwyrain o’r dref, lle mae’r domen a elwir Tomen Gastell yn ei nodi, mae’n debyg.[[cite:t3b-lloyd-mechain]]",
    "Ym mis Mai 1257 cymerodd Llywelyn ap Gruffudd gastell Bodyddon yn y plwyf, a gall mai Tomen yr Allt ger Abernaint yw ei domen.[[cite:t3b-lloyd-bodyddon]]",
    "## Brag, marchnad ac emynau",
    "Brag oedd prif fasnach Llanfyllin am lawer o’i hanes, ac mae odynau brag yn dal i sefyll o gwmpas y dref, gyda thanerdai, melinau ŷd a melin wlân wrth eu hymyl. Cynhelid y farchnad wythnosol o dan Neuadd y Dref, a oedd hefyd yn Ysgol Genedlaethol. Yn 1820 argraffodd Thomas Owen o Lanfyllin lyfr emynau sy’n cynnwys y print cyntaf hysbys o’r pennill ‘Dyma Feibl annwyl Iesu’.[[cite:t3b-coflein-llanfyllin,t3b-ewj-llanfyllin]]",
])


# ---------------------------------------------------------------- Llanybydder
_morgan("t3b-morgan-llanybydder",
        "Llanybydder: some think the right form is Llanybyddair, the church of the ambuscade; the name may be a corruption of Llanbedr, from the church being dedicated to St Peter.",
        "Llanybydder: mae rhai’n meddwl mai’r ffurf gywir yw Llanybyddair, eglwys y cynllwyn; gall yr enw fod yn llygriad o Lanbedr, am fod yr eglwys wedi’i chysegru i Sant Pedr.")
_lbs("t3b-lbs-santesau", "III",
     "S. Ursula and her virgins were honoured at Llangwyryfon and at the lost Capel Santesau in Llanwenog; in the neighbouring parish of Llanybydder a large fair was held on their festival, 21 October, Old Style, and is still held on All Saints’ Day and its eve, popularly known as Ffair Santesau.",
     "Anrhydeddid y Santes Wrswla a’i morynion yn Llangwyryfon ac yng Nghapel Santesau, sydd wedi diflannu, yn Llanwenog; ym mhlwyf cyfagos Llanybydder cynhelid ffair fawr ar eu gŵyl, 21 Hydref, yn ôl yr Hen Gyfrif, ac fe’i cynhelir o hyd ar Ddydd Gŵyl yr Holl Saint a’r noswyl, a elwir ar lafar yn Ffair Santesau.",
     url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt")
CITES["t3b-dwb-gwenogvryn"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), t="EVANS, JOHN GWENOGVRYN (1852–1930), palaeographer (by E. D. Jones, 1959)",
    by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Born at Ffynnon-felfed, Llanybydder, 20 March 1852; the family moved about a year later to Llanwenog, and he later coined his second name in honour of that parish; at 16 he was apprenticed to his uncle, a grocer at Lampeter, then went back to school under Gwilym Marles at Llandysul; his collection of Welsh proverbs won the prize at the Liverpool National Eisteddfod of 1884; his editions include The Text of the Mabinogion from the Red Book of Hergest (1887) and The Text of the Book of Llan Dav (1893); he planned a series of ‘Welsh Classics for the People’.",
          "Ganwyd yn Ffynnon-felfed, Llanybydder, 20 Mawrth 1852; symudodd y teulu ymhen tua blwyddyn i Lanwenog, ac yn ddiweddarach lluniodd ei ail enw i anrhydeddu’r plwyf hwnnw; yn 16 oed fe’i prentisiwyd i’w ewythr, groser yn Llanbedr Pont Steffan, yna aeth yn ôl i’r ysgol dan Gwilym Marles yn Llandysul; enillodd ei gasgliad o ddiarhebion Cymraeg y wobr yn Eisteddfod Genedlaethol Lerpwl 1884; ymhlith ei olygiadau mae testun y Mabinogion o Lyfr Coch Hergest (1887) a thestun Llyfr Llandaf (1893); cynlluniodd gyfres o ‘Welsh Classics for the People’."),
    url="https://biography.wales/article/s-EVAN-GWE-1852", lang="en")

ADD["town-llanybydder"] = dict(en=[
    "## The name",
    "Some have read the name as Llanybyddair, ‘the church of the ambush’. T. Morgan thought it might rather come from Llanbedr, for the parish church is St Peter’s. It stands in a walled churchyard on the west side of the town, right beside the cattle market.[[cite:t3b-morgan-llanybydder,g03-blb-llanybydder]]",
    "## Ffair Santesau",
    "The horse fair is not the town’s only old fair. St Ursula and her maidens were honoured in Cardiganshire, at Llangwyryfon and at Capel Santesau in Llanwenog, and Llanybydder held a great fair on their feast, 21 October in the old calendar. It moved to All Saints’ Day and its eve, and people still called it Ffair Santesau, the Fair of the Holy Women.[[cite:t3b-lbs-santesau]]",
    "## Lewys in his own hand",
    "Much of the poetry of Lewys Glyn Cothi survives written in his own hand, and his manuscripts show that he knew the art of heraldry. His earliest poem that can be dated is his elegy of 1447 for Sir Gruffudd Fychan of Guilsfield, and his best work is in his poems to the gentry of Carmarthenshire, south Cardiganshire and Radnorshire.[[cite:pg-lewys-dwb]]",
    "## Gwenogvryn",
    "John Gwenogvryn Evans was only a year old when his family moved to Llanwenog, and he made his second name from that parish. He began as a grocer’s apprentice in Lampeter and went back to school under Gwilym Marles at Llandysul. His collection of Welsh proverbs won the prize at the Liverpool National Eisteddfod of 1884, and his printed text of the Mabinogion from the Red Book of Hergest came out in 1887.[[cite:t3b-dwb-gwenogvryn]]",
], cy=[
    "## Yr enw",
    "Mae rhai wedi darllen yr enw fel Llanybyddair, ‘eglwys y cynllwyn’. Credai T. Morgan y gallai ddod yn hytrach o Lanbedr, oherwydd eglwys Sant Pedr yw eglwys y plwyf. Saif mewn mynwent gaerog ar ochr orllewinol y dref, yn union wrth y mart gwartheg.[[cite:t3b-morgan-llanybydder,g03-blb-llanybydder]]",
    "## Ffair Santesau",
    "Nid y ffair geffylau yw unig hen ffair y dref. Anrhydeddid y Santes Wrswla a’i morynion yng Ngheredigion, yn Llangwyryfon ac yng Nghapel Santesau yn Llanwenog, a chynhaliai Llanybydder ffair fawr ar eu gŵyl, 21 Hydref yn yr hen galendr. Symudodd i Ddydd Gŵyl yr Holl Saint a’r noswyl, a galwai pobl hi o hyd yn Ffair Santesau.[[cite:t3b-lbs-santesau]]",
    "## Lewys yn ei law ei hun",
    "Mae llawer o farddoniaeth Lewys Glyn Cothi wedi goroesi yn ei law ei hun, ac mae ei lawysgrifau’n dangos ei fod yn deall herodraeth. Ei gerdd gynharaf y gellir ei dyddio yw ei farwnad yn 1447 i Syr Gruffudd Fychan o Gegidfa, ac mae ei waith gorau yn ei gerddi i uchelwyr Sir Gaerfyrddin, de Ceredigion a Maesyfed.[[cite:pg-lewys-dwb]]",
    "## Gwenogvryn",
    "Dim ond blwydd oed oedd John Gwenogvryn Evans pan symudodd ei deulu i Lanwenog, a lluniodd ei ail enw o’r plwyf hwnnw. Dechreuodd yn brentis groser yn Llanbedr Pont Steffan ac aeth yn ôl i’r ysgol dan Gwilym Marles yn Llandysul. Enillodd ei gasgliad o ddiarhebion Cymraeg y wobr yn Eisteddfod Genedlaethol Lerpwl 1884, a daeth ei destun printiedig o’r Mabinogion o Lyfr Coch Hergest allan yn 1887.[[cite:t3b-dwb-gwenogvryn]]",
])


# ---------------------------------------------------------------- Pembroke Dock
_morgan("t3b-morgan-pdock",
        "Pater, or Pembroke Dock: the place once consisted only of a farm, one house and a church, then called Paterchurch; surveys were made in 1812, and two years later the nucleus of the present Government station was formed, when it was called Pembroke Dock.",
        "Pater, neu Ddoc Penfro: unwaith nid oedd yno ond fferm, un tŷ ac eglwys, a elwid bryd hynny yn Paterchurch; gwnaed arolygon yn 1812, a dwy flynedd yn ddiweddarach ffurfiwyd craidd yr orsaf Lywodraeth bresennol, a’i galw yn Ddoc Penfro.")
CITES["t3b-cadw-pdock-barracks"] = dict(short=("Cadw", "Cadw"), t="Listed building 6448: the Defensible Barracks, Pembroke Dock (Grade II*)",
    by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
    note=("Built by the contractor Thomas Jackson of Pimlico, under Captain Farris RE; the 140-foot square parade is enclosed by barrack blocks entered through a north gatehouse with the datestone ‘VE 1844’ and winches for its sliding drawbridge; the outer walls were pierced with 419 musketry loops; in 1882 it became the headquarters of the 9th Welsh Garrison Artillery Brigade, in 1899 of Pembroke Fortress, in October 1914 a Siege Training School, and in 1926 the headquarters of the Coast Defences, Welsh Ports.",
          "Fe’i codwyd gan y contractwr Thomas Jackson o Pimlico, dan y Capten Farris RE; mae’r maes parêd 140 troedfedd sgwâr wedi’i gau gan flociau barics a’r fynedfa drwy borthdy gogleddol gyda’r garreg ddyddiad ‘VE 1844’ a’r winshis ar gyfer ei bont godi lithro; tyllwyd y muriau allanol â 419 o dyllau mysgedi; yn 1882 daeth yn bencadlys 9fed Brigâd Magnelwyr Garsiwn Cymru, yn 1899 yn bencadlys Caer Penfro, ym mis Hydref 1914 yn Ysgol Hyfforddi Gwarchae, ac yn 1926 yn bencadlys Amddiffynfeydd Arfordir Porthladdoedd Cymru."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=6448", lang="en")
CITES["t3b-cadw-pdock-tower"] = dict(short=("Cadw", "Cadw"), t="Listed building 14353: the South West Tower, Pembroke Dockyard",
    by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
    note=("Built by J. and C. Rigby of London for the Board of Ordnance, one of a pair; known locally as the ‘Martello Towers’ or ‘Cambridge Towers’; plans of 1861 show a basement magazine for 50 barrels of powder, a water store of 4,520 gallons, room on two floors for 14 men in beds or 24 in hammocks, and on the roof one 32-pounder gun on an iron traversing platform and four 12-pound brass howitzers; the main purpose was to command the land; the guns seem to have been taken down in 1881; the door keystone reads ‘VR 1851’.",
          "Fe’i codwyd gan J. a C. Rigby o Lundain i Fwrdd yr Ordnans, un o bâr; fe’u gelwir yn lleol yn ‘Dyrau Martello’ neu’n ‘Dyrau Cambridge’; dengys cynlluniau 1861 storfa bowdr yn yr islawr i 50 casgen, storfa ddŵr o 4,520 galwyn, lle ar ddau lawr i 14 o ddynion mewn gwelyau neu 24 mewn hamogau, ac ar y to un gwn 32 pwys ar lwyfan troi haearn a phedwar howitser pres 12 pwys; y prif nod oedd rheoli’r tir; tynnwyd y gynnau i lawr, mae’n debyg, yn 1881; ar garreg glo’r drws mae ‘VR 1851’."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=14353", lang="en")
CITES["t3b-rmg-norris"] = dict(short=("Royal Museums Greenwich", "Royal Museums Greenwich"), t="‘Pembroke Dock Yard from West Lanion Pill… From a Sketch taken in 1817’ (PAD1191)",
    by=("National Maritime Museum, Greenwich", "Amgueddfa Forwrol Genedlaethol, Greenwich"),
    note=("An aquatint by Daniel Havell, dated 1 May 1820, after Charles Norris (1779–1858), a gentleman artist who lived at Tenby from 1805 to 1841 and drew its antiquities and the views of south Wales; about 1,200 of his drawings survive in public collections in Wales, some 200 of them in Tenby Museum; the print shows a ship of about 20 guns in frame against the covered building slip.",
          "Acwatint gan Daniel Havell, dyddiedig 1 Mai 1820, ar ôl Charles Norris (1779–1858), arlunydd bonheddig a fu’n byw yn Ninbych-y-pysgod o 1805 hyd 1841 ac a dynnodd luniau o’i hynafiaethau ac o olygfeydd de Cymru; mae tua 1,200 o’i luniau wedi goroesi mewn casgliadau cyhoeddus yng Nghymru, tua 200 ohonynt yn Amgueddfa Dinbych-y-pysgod; dengys y print long o tua 20 gwn ar ei fframyn o flaen y llithrfa dan do."),
    url="https://www.rmg.co.uk/collections/objects/rmgc-object-105342", lang="en")

ADD["town-pembroke-dock"] = dict(en=[
    "## A farm, a house and a church",
    "Before the dockyard came, T. Morgan wrote, Paterchurch was no more than a farm, one house and a church. The ground was surveyed in 1812, and two years later the first buildings of the new Government yard were up, and the place took the name Pembroke Dock.[[cite:t3b-morgan-pdock]]",
    "## A ship on the slip",
    "Charles Norris, an artist who lived at Tenby from 1805 to 1841 and drew the old buildings and views of south Wales, sketched the new yard from West Lanion Pill in 1817. Daniel Havell’s print of it, made in 1820, shows a ship of about twenty guns in frame before the covered building slip. Some 1,200 of Norris’s drawings are kept in the collections of Wales.[[cite:t3b-rmg-norris]]",
    "## A Welsh garrison",
    "The Defensible Barracks were built round a parade ground 140 feet square, entered through a gatehouse dated 1844 with a sliding drawbridge, and their outer walls were pierced with 419 loopholes for muskets. In 1882 they became the headquarters of the 9th Welsh Garrison Artillery Brigade, and in 1926 the headquarters of the coast defences of the Welsh ports.[[cite:t3b-cadw-pdock-barracks]]",
    "## Guns on the towers",
    "The south-western tower had a magazine for fifty barrels of powder and room for fourteen men in beds or twenty-four in hammocks. On the roof stood a 32-pounder gun on an iron turning platform and four brass howitzers, there above all to command the land. The guns seem to have been taken down in 1881.[[cite:t3b-cadw-pdock-tower]]",
], cy=[
    "## Fferm, tŷ ac eglwys",
    "Cyn i’r iard longau ddod, ysgrifennodd T. Morgan, nid oedd Paterchurch yn ddim mwy na fferm, un tŷ ac eglwys. Gwnaed arolwg o’r tir yn 1812, a dwy flynedd yn ddiweddarach roedd adeiladau cyntaf iard newydd y Llywodraeth wedi’u codi, a chymerodd y lle’r enw Doc Penfro.[[cite:t3b-morgan-pdock]]",
    "## Llong ar y llithrfa",
    "Tynnodd Charles Norris, arlunydd a fu’n byw yn Ninbych-y-pysgod o 1805 hyd 1841 ac a dynnodd luniau o hen adeiladau a golygfeydd de Cymru, fraslun o’r iard newydd o West Lanion Pill yn 1817. Mae print Daniel Havell ohono, a wnaed yn 1820, yn dangos llong o tua ugain gwn ar ei fframyn o flaen y llithrfa dan do. Cedwir tua 1,200 o luniau Norris yng nghasgliadau Cymru.[[cite:t3b-rmg-norris]]",
    "## Garsiwn Cymreig",
    "Codwyd y Barics Amddiffynnol o gwmpas maes parêd 140 troedfedd sgwâr, gyda phorthdy dyddiedig 1844 a phont godi lithro yn fynedfa, a thyllwyd eu muriau allanol â 419 o dyllau i fysgedi. Yn 1882 daethant yn bencadlys 9fed Brigâd Magnelwyr Garsiwn Cymru, ac yn 1926 yn bencadlys amddiffynfeydd arfordir porthladdoedd Cymru.[[cite:t3b-cadw-pdock-barracks]]",
    "## Gynnau ar y tyrau",
    "Roedd gan y tŵr de-orllewinol storfa i hanner cant o gasgenni powdr a lle i bedwar ar ddeg o ddynion mewn gwelyau neu bedwar ar hugain mewn hamogau. Ar y to safai gwn 32 pwys ar lwyfan troi haearn a phedwar howitser pres, yno yn anad dim i reoli’r tir. Tynnwyd y gynnau i lawr, mae’n debyg, yn 1881.[[cite:t3b-cadw-pdock-tower]]",
])


# ---------------------------------------------------------------- Laugharne
_morgan("t3b-morgan-laugharne",
        "Laugharne: the old Welsh names are Talycoran, Abercoran and Talacharn; Coran is the name of the river that flows into the Taf; some derive the present name from Major-General Laugharne, but Morgan thinks it an anglicised form of Llacharn or Talycoran.",
        "Talacharn: yr hen enwau Cymraeg yw Talycoran, Abercoran a Thalacharn; Coran yw enw’r afon sy’n llifo i’r Taf; mae rhai’n tarddu’r enw presennol o’r Uwchfrigadydd Laugharne, ond cred Morgan mai ffurf Seisnigedig ar Lacharn neu Dalycoran ydyw.")
CITES["t3b-laugharne-charter"] = dict(short=("Laugharne Corporation", "Corfforaeth Talacharn"), t="When, why and by whom was Laugharne granted its Charter?",
    by=("G. Bryan, Laugharne Corporation, 2010 (web archive)", "G. Bryan, Corfforaeth Talacharn, 2010 (archif y we)"),
    note=("The charter opens: ‘Let all of you know that we have granted to our beloved and faithful burgesses of Thalacharn, for us and for our heirs and our successors, whoever they may be, all the good laws and customs that the burgesses of Carmarthen have up to now used and enjoyed…’; it is undated and carries no seal; E. V. Williams, Portreeve in 1942–43, wrote the most detailed account of the Corporation’s history.",
          "Mae’r siarter yn agor: ‘Gwybydded pawb ohonoch ein bod wedi rhoi i’n bwrdeisiaid annwyl a ffyddlon yn Thalacharn, drosom ni a’n hetifeddion a’n holynwyr, pwy bynnag fyddant, yr holl gyfreithiau a’r arferion da a ddefnyddiodd ac a fwynhaodd bwrdeisiaid Caerfyrddin hyd yn hyn…’; nid oes dyddiad na sêl arni; ysgrifennodd E. V. Williams, Portreeve yn 1942–43, yr hanes manylaf am y Gorfforaeth."),
    url="https://web.archive.org/web/20170204112050/http://www.laugharnecorporation.co.uk/2010/10/when-why-and-by-whom-was-laugharne.html", lang="en")
CITES["t3b-discover-laugharne"] = dict(short=("Discover Carmarthenshire", "Darganfod Sir Gâr"), t="Laugharne",
    by=("Discover Carmarthenshire, Carmarthenshire County Council", "Darganfod Sir Gâr, Cyngor Sir Caerfyrddin"),
    note=("Dylan Thomas described the town as ‘a timeless, mild, beguiling island of a town’; Brown’s Hotel dates back to 1752 and was a favourite of Dylan in the 1940s and 1950s; in 1944 he wrote ‘Poem in October’ about his birthday walk to the shoulder of Sir John’s Hill; in the centre of the town is the Grist, marked by a cross, where John Wesley is said to have preached, its name from a former grist mill; William Turner painted a watercolour of Laugharne Castle.",
          "Disgrifiodd Dylan Thomas y dref fel ‘a timeless, mild, beguiling island of a town’; mae Gwesty Brown’s yn dyddio’n ôl i 1752 ac roedd yn ffefryn gan Dylan yn y 1940au a’r 1950au; yn 1944 ysgrifennodd ‘Poem in October’ am ei daith pen-blwydd i ysgwydd Sir John’s Hill; yng nghanol y dref mae’r Grist, wedi’i nodi â chroes, lle dywedir i John Wesley bregethu, a’i enw o hen felin falu; paentiodd William Turner ddyfrlliw o Gastell Talacharn."),
    url="https://discovercarmarthenshire.com/places/laugharne/", lang="en")

ADD["town-laugharne"] = dict(en=[
    "## Talacharn and Abercorran",
    "The old Welsh names of the town are Talacharn, Talycoran and Abercoran, from the little river Coran that flows into the Taf here. Under the name Aber Corran its castle was one of the three that the Lord Rhys took in 1189, with St Clears and Llansteffan.[[cite:t3b-morgan-laugharne,t3b-brut-stclears]]",
    "## The words of the charter",
    "The Corporation’s charter, which bears neither date nor seal, opens: ‘Let all of you know that we have granted to our beloved and faithful burgesses of Thalacharn … all the good laws and customs that the burgesses of Carmarthen have up to now used and enjoyed.’ The fullest history of the Corporation was written by E. V. Williams, who was its portreeve in 1942–43.[[cite:t3b-laugharne-charter]]",
    "## The Grist and Brown’s",
    "In the middle of the town is the Grist, named after an old grist mill and marked by a stone cross, where John Wesley is said to have preached to the people of Laugharne. Brown’s Hotel goes back to 1752, and Dylan Thomas made it his favourite in the 1940s and 1950s. J. M. W. Turner painted the castle in watercolour.[[cite:t3b-discover-laugharne]]",
    "## Poem in October",
    "In 1944 Dylan wrote ‘Poem in October’ about a birthday walk up to the shoulder of Sir John’s Hill, and he called Laugharne ‘a timeless, mild, beguiling island of a town’.[[cite:t3b-discover-laugharne]]",
], cy=[
    "## Talacharn ac Abercorran",
    "Hen enwau Cymraeg y dref yw Talacharn, Talycoran ac Abercoran, o afon fach Coran sy’n llifo i’r Taf yma. Dan yr enw Aber Corran roedd ei chastell yn un o’r tri a gymerodd yr Arglwydd Rhys yn 1189, gyda Sanclêr a Llansteffan.[[cite:t3b-morgan-laugharne,t3b-brut-stclears]]",
    "## Geiriau’r siarter",
    "Mae siarter y Gorfforaeth, heb ddyddiad na sêl arni, yn agor: ‘Gwybydded pawb ohonoch ein bod wedi rhoi i’n bwrdeisiaid annwyl a ffyddlon yn Thalacharn … yr holl gyfreithiau a’r arferion da a ddefnyddiodd ac a fwynhaodd bwrdeisiaid Caerfyrddin hyd yn hyn.’ Ysgrifennwyd yr hanes llawnaf am y Gorfforaeth gan E. V. Williams, a fu’n portreeve arni yn 1942–43.[[cite:t3b-laugharne-charter]]",
    "## Y Grist a Brown’s",
    "Yng nghanol y dref mae’r Grist, a enwyd ar ôl hen felin falu ac a nodir â chroes garreg, lle dywedir i John Wesley bregethu i bobl Talacharn. Mae Gwesty Brown’s yn mynd yn ôl i 1752, a gwnaeth Dylan Thomas ef yn ffefryn yn y 1940au a’r 1950au. Paentiodd J. M. W. Turner y castell mewn dyfrlliw.[[cite:t3b-discover-laugharne]]",
    "## Poem in October",
    "Yn 1944 ysgrifennodd Dylan ‘Poem in October’ am daith pen-blwydd i fyny i ysgwydd Sir John’s Hill, a galwodd Dalacharn yn ‘a timeless, mild, beguiling island of a town’, tref fel ynys, oesol, fwyn a hudolus.[[cite:t3b-discover-laugharne]]",
])


# ---------------------------------------------------------------- Builth Wells
_morgan("t3b-morgan-builth",
        "Builth: a mutation of Buallt; some think it the Bulceum Silurum of the Romans, others derive it from bual, the wild ox; Llanfair-ym-Muallt, St Mary’s church in the wood of the wild ox; historians believe the wild ox ranged freely in the forests of this district; Morgan offers bu, an ox, and allt, gallt, a wooded height.",
        "Llanfair-ym-Muallt: treiglad o Buallt; mae rhai’n meddwl mai Bulceum Silurum y Rhufeiniaid ydyw, eraill yn ei darddu o bual, yr ych gwyllt; Llanfair-ym-Muallt, eglwys Fair yng nghoed yr ych gwyllt; cred haneswyr fod yr ych gwyllt yn crwydro’n rhydd yng nghoedwigoedd yr ardal; cynnig Morgan yw bu, ych, ac allt, gallt, bryn coediog.")
CITES["t3b-hb-pascent"] = dict(short=("Historia Brittonum", "Historia Brittonum"), t="History of the Britons (Historia Brittonum), chapters 48–49",
    by=("translated by J. A. Giles; Internet Medieval Sourcebook, Fordham University", "cyfieithiad Saesneg J. A. Giles; Internet Medieval Sourcebook, Prifysgol Fordham"),
    note=("Vortigern’s third son was Pascent, ‘who reigned in the two provinces Builth and Guorthegirnaim, after the death of his father. These were granted him by Ambrosius, who was the great king among the kings of Britain’; chapter 49 gives the genealogy of Vortigern going back from Fernvail, ‘who now reigns’ in those two lands (J. E. Lloyd dates Ffernfael to about 800).",
          "Trydydd mab Gwrtheyrn oedd Pasgen, ‘a deyrnasodd yn y ddwy dalaith Buellt a Gwrtheyrnion, wedi marw ei dad. Rhoddwyd y rhain iddo gan Emrys, a oedd yn frenin mawr ymhlith brenhinoedd Prydain’; mae pennod 49 yn rhoi ach Gwrtheyrn gan fynd yn ôl o Ffernfael, ‘sy’n teyrnasu yn awr’ yn y ddwy wlad hynny (mae J. E. Lloyd yn dyddio Ffernfael i tua 800)."),
    url="https://sourcebooks.web.fordham.edu/basis/nennius-full.asp", lang="en")
_gerald("t3b-gerald-builth", "I.1",
        "In the reign of Henry I the lord of the castle of Radnor spent a night with his hounds in the church of St Afan, Llanafan, in the territory of Builth, and woke to find his hounds mad and himself struck blind; he later went to Jerusalem and died with honour in battle; Hoare’s notes: Builth is a large market town on the southern bank of the Wye, with a long and handsome stone bridge, and the earthworks of its strong castle remain; Llanafan is a small church at the foot of the mountains five or six miles north-west of Builth, named from Afan, one of the sons of Cedig ap Cunedda, said to have lived at the beginning of the sixth century.",
        "Yn nheyrnasiad Harri I treuliodd arglwydd castell Maesyfed noson gyda’i helgwn yn eglwys Sant Afan, Llanafan, yng ngwlad Buellt, a deffro i gael ei gŵn yn wallgof ac yntau’n ddall; aeth wedyn i Gaersalem a marw’n anrhydeddus mewn brwydr; nodiadau Hoare: tref farchnad fawr yw Llanfair-ym-Muallt ar lan ddeheuol y Gwy, gyda phont garreg hir a hardd, ac mae gwrthgloddiau ei chastell cryf yn aros; eglwys fach wrth droed y mynyddoedd bum neu chwe milltir i’r gogledd-orllewin o Lanfair-ym-Muallt yw Llanafan, a enwyd o Afan, un o feibion Cedig ap Cunedda, y dywedir iddo fyw ar ddechrau’r chweched ganrif.")

ADD["town-builth-wells"] = dict(en=[
    "## The hill of the ox",
    "Buallt, the old name of the land and the town, is read by T. Morgan as bu, an ox, and allt, a wooded hill, and Llanfair-ym-Muallt is St Mary’s church in Buallt. The wild ox, it was believed, once ranged freely in the forests here.[[cite:t3b-morgan-builth]]",
    "## Carn Cabal",
    "The Historia Brittonum counts a wonder of Buellt among the marvels of Britain. When Cabal, the hound of Arthur, was hunting the boar Troynt, he left the print of his paw in a stone, and Arthur heaped a cairn beneath it, called Carn Cabal. Men may carry the stone away for a day and a night, the Historia tells, but the next morning it is found back on top of its cairn.[[cite:g10-hb-fordham]]",
    "## The kingdom of Buellt",
    "The same book tells that Pascent, son of Vortigern, reigned over the two lands of Buellt and Gwrtheyrnion after his father’s death, given to him by Ambrosius, ‘the great king among the kings of Britain’. His line still held them when the Historia was written, in the days of King Ffernfael, about 800.[[cite:t3b-hb-pascent]]",
    "## St Afan and the bridge",
    "Five or six miles north-west of the town stands Llanafan, the church of St Afan, one of the grandsons of Cunedda. Gerald of Wales tells how the lord of Radnor castle, who spent a night there with his hounds, woke to find them mad and himself blind. In Gerald’s translator’s day Builth was a large market town with a long and handsome stone bridge over the Wye.[[cite:t3b-gerald-builth]]",
], cy=[
    "## Bryn yr ych",
    "Mae T. Morgan yn darllen Buallt, hen enw’r wlad a’r dref, fel bu, ych, ac allt, bryn coediog, a Llanfair-ym-Muallt yw eglwys Fair ym Muallt. Credid bod yr ych gwyllt unwaith yn crwydro’n rhydd yn y coedwigoedd yma.[[cite:t3b-morgan-builth]]",
    "## Carn Cabal",
    "Mae’r Historia Brittonum yn cyfrif un o ryfeddodau Buellt ymhlith rhyfeddodau Prydain. Pan oedd Cabal, ci Arthur, yn hela’r baedd Troynt, gadawodd ôl ei bawen mewn carreg, a chododd Arthur garnedd dani, a elwir Carn Cabal. Gall dynion gario’r garreg ymaith am ddiwrnod a noson, medd yr Historia, ond y bore wedyn fe’i ceir yn ôl ar ben ei charnedd.[[cite:g10-hb-fordham]]",
    "## Teyrnas Buellt",
    "Mae’r un llyfr yn adrodd i Basgen fab Gwrtheyrn deyrnasu dros ddwy wlad Buellt a Gwrtheyrnion wedi marw ei dad, wedi’u rhoi iddo gan Emrys, ‘y brenin mawr ymhlith brenhinoedd Prydain’. Roedd ei linach yn dal i’w dal pan ysgrifennwyd yr Historia, yn nyddiau’r Brenin Ffernfael, tua 800.[[cite:t3b-hb-pascent]]",
    "## Sant Afan a’r bont",
    "Bum neu chwe milltir i’r gogledd-orllewin o’r dref saif Llanafan, eglwys Sant Afan, un o wyrion Cunedda. Mae Gerallt Gymro yn adrodd sut y deffrodd arglwydd castell Maesyfed, a dreuliodd noson yno gyda’i helgwn, i gael y cŵn yn wallgof ac yntau’n ddall. Yn nyddiau cyfieithydd Gerallt roedd Llanfair-ym-Muallt yn dref farchnad fawr gyda phont garreg hir a hardd dros y Gwy.[[cite:t3b-gerald-builth]]",
])


# ---------------------------------------------------------------- Welshpool
_morgan("t3b-morgan-welshpool",
        "Welshpool: the Welsh name is Trallwm or Trallwng; tra, very, and llwng, from the great depth of the lake below Powis Castle, the name meaning a greedy swallow; it has been prophesied that the pool will one day swallow up the whole town; it was called Welshpool by the English to tell it from Poole in Dorset; or tra + llwng, the place beyond the bog.",
        "Y Trallwng: yr enw Cymraeg yw Trallwm neu Trallwng; tra, iawn, a llwng, o ddyfnder mawr y llyn islaw Castell Powys, a’r enw’n golygu llwnc barus; proffwydwyd y bydd y pwll ryw ddydd yn llyncu’r dref gyfan; galwyd hi’n Welshpool gan y Saeson i’w gwahaniaethu oddi wrth Poole yn Dorset; neu tra + llwng, y lle tu hwnt i’r gors.")
_lloyd("t3b-lloyd-stratamarcella", "II",
       "On 22 July 1170 a colony of Whitland was established in North Wales: the bounty of Owain Cyfeiliog provided a site in the commote of Ystrad Marchell, and the abbey came to be known as Strata Marcella; it received grants of land in Penllyn, Edeyrnion and Cyfeiliog, where the grange of Talerddig lay among the grazing grounds round the head waters of the Severn; its first abbot, Enoch, was no doubt a Welshman; the abbey ruins stand in the township of Gungrog Fawr in the parish of Welshpool.",
       "Ar 22 Gorffennaf 1170 sefydlwyd cangen o Hendy-gwyn yng Ngogledd Cymru: rhoddodd haelioni Owain Cyfeiliog safle yng nghwmwd Ystrad Marchell, a daeth yr abaty i’w adnabod fel Strata Marcella; cafodd diroedd ym Mhenllyn, Edeirnion a Chyfeiliog, lle safai maenor Talerddig ymhlith y porfeydd o gwmpas blaenddyfroedd Hafren; Cymro, yn ddiau, oedd ei abad cyntaf, Enoch; saif adfeilion yr abaty yn nhrefgordd Gungrog Fawr ym mhlwyf y Trallwng.")
CITES["t3b-cpat-welshpool"] = dict(short=("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"), t="Community Heritage: Welshpool (Montgomeryshire Historic Settlements Survey, 1991)",
    by=("Clwyd-Powys Archaeological Trust, for Cadw and Montgomeryshire District Council", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, i Cadw a Chyngor Dosbarth Maldwyn"),
    note=("Forty years after the market of 1252 there were 106 taxpayers in the town, and 225 by 1322; the wool trade had been the mainstay of the town since medieval times, and the growth of the flannel industry in the late 18th century gave it fresh life, seen in its many fine Georgian houses; the Montgomeryshire Canal opened in 1796 and the Cambrian Railway arrived in 1862; Welshpool was the administrative centre of Montgomeryshire until 1974; 5 and 6 Mount Street are thought to be 15th-century timber-framed cottages, and The Mermaid is of the 16th century; a second-century Roman burial was found near the Smithfield in 1959.",
          "Ddeugain mlynedd wedi marchnad 1252 roedd 106 o drethdalwyr yn y dref, a 225 erbyn 1322; masnach wlân oedd sylfaen y dref ers yr Oesoedd Canol, a rhoddodd twf y diwydiant gwlanen ddiwedd y 18fed ganrif fywyd newydd iddi, i’w weld yn ei thai Sioraidd cain; agorodd Camlas Maldwyn yn 1796 a chyrhaeddodd Rheilffordd y Cambrian yn 1862; y Trallwng oedd canolfan weinyddol Sir Drefaldwyn hyd 1974; credir mai bythynnod ffrâm bren o’r 15fed ganrif yw 5 a 6 Mount Street, ac mae’r Mermaid o’r 16eg ganrif; cafwyd claddedigaeth Rufeinig o’r ail ganrif ger y Smithfield yn 1959."),
    url="https://heneb.org.uk/archive/cpat/ycom/wpool/wplhis.htm", lang="en")

ADD["town-welshpool"] = dict(en=[
    "## The greedy pool",
    "T. Morgan read Trallwng as tra, ‘very’, and llwng, a greedy swallow, after the great depth of the lake below Powis Castle, and he recorded an old prophecy that one day the pool would swallow the whole town. He also offered a plainer meaning, ‘the place beyond the bog’. The English added ‘Welsh’ to the name to tell the town from Poole in Dorset.[[cite:t3b-morgan-welshpool]]",
    "## Strata Marcella",
    "On 22 July 1170 monks from Whitland came to found a new Cistercian abbey on land given by Owain Cyfeiliog in the commote of Ystrad Marchell. Its first abbot, Enoch, was a Welshman, and the abbey was given lands in Penllyn, Edeirnion and Cyfeiliog, with the grange of Talerddig among the high pastures where the Severn rises. Its ruins lie in the parish of Welshpool.[[cite:t3b-lloyd-stratamarcella]]",
    "## Wool, flannel and the canal",
    "The town grew fast: forty years after its market is first recorded it had 106 taxpayers, and by 1322 it had 225. Wool was its mainstay from the Middle Ages, and the flannel trade of the late 18th century built the fine Georgian houses on its main streets. The Montgomeryshire Canal came in 1796 and the Cambrian Railway in 1862, and until 1974 Welshpool was the county town of Montgomeryshire. In Mount Street stand two timber-framed cottages thought to be of the 15th century.[[cite:t3b-cpat-welshpool]]",
], cy=[
    "## Y pwll barus",
    "Darllenodd T. Morgan Trallwng fel tra, ‘iawn’, a llwng, llwnc barus, ar ôl dyfnder mawr y llyn islaw Castell Powys, a chofnododd hen broffwydoliaeth y byddai’r pwll ryw ddydd yn llyncu’r dref gyfan. Cynigiodd hefyd ystyr symlach, ‘y lle tu hwnt i’r gors’. Ychwanegodd y Saeson ‘Welsh’ at yr enw i wahaniaethu’r dref oddi wrth Poole yn Dorset.[[cite:t3b-morgan-welshpool]]",
    "## Ystrad Marchell",
    "Ar 22 Gorffennaf 1170 daeth mynaich o Hendy-gwyn i sefydlu abaty Sistersaidd newydd ar dir a roddwyd gan Owain Cyfeiliog yng nghwmwd Ystrad Marchell. Cymro oedd ei abad cyntaf, Enoch, a chafodd yr abaty diroedd ym Mhenllyn, Edeirnion a Chyfeiliog, gyda maenor Talerddig ymhlith y porfeydd uchel lle mae Hafren yn tarddu. Mae ei adfeilion ym mhlwyf y Trallwng.[[cite:t3b-lloyd-stratamarcella]]",
    "## Gwlân, gwlanen a’r gamlas",
    "Tyfodd y dref yn gyflym: ddeugain mlynedd wedi’r cofnod cyntaf o’i marchnad roedd ganddi 106 o drethdalwyr, ac erbyn 1322 roedd ganddi 225. Gwlân oedd ei sylfaen o’r Oesoedd Canol, a chododd masnach wlanen diwedd y 18fed ganrif y tai Sioraidd cain ar ei phrif strydoedd. Daeth Camlas Maldwyn yn 1796 a Rheilffordd y Cambrian yn 1862, a hyd 1974 y Trallwng oedd tref sirol Sir Drefaldwyn. Yn Mount Street saif dau fwthyn ffrâm bren y credir eu bod o’r 15fed ganrif.[[cite:t3b-cpat-welshpool]]",
])


# ---------------------------------------------------------------- Newcastle Emlyn
_morgan("t3b-morgan-emlyn",
        "Newcastle-Emlyn: a translation of the Welsh Castell-newydd-Emlyn; the present castle was built on the site of the old one by Sir Rhys ap Thomas, hence Newcastle; of the derivations of Emlyn the most plausible is am, round about, and glynu, to cleave: the river encompasses the town and by its slowness seems to prefer to cling to the town rather than make for the sea.",
        "Castellnewydd Emlyn: cyfieithiad o’r Gymraeg Castell-newydd-Emlyn; codwyd y castell presennol ar safle’r hen un gan Syr Rhys ap Thomas, a dyna’r Castell Newydd; o’r esboniadau ar Emlyn y mwyaf credadwy yw am, o amgylch, a glynu: mae’r afon yn amgylchu’r dref ac, wrth ei harafwch, fel petai’n dewis glynu wrth y dref yn hytrach na throi am y môr.")
_lewis("t3b-lewis-atpar", "Atpar",
       "Atpar, a hamlet in the parish of Llandyfriog on the northern bank of the Teifi, joined by a stone bridge to Newcastle Emlyn, the two places forming one town; it was formerly one of the contributory boroughs that returned a member to parliament, lost its franchise by a vote of the Commons in 1742, and had it restored by the Reform Act, sharing a member with Cardigan, Aberystwyth and Lampeter; it was said to be a borough by prescription, anciently governed by a portreeve, a recorder and two bailiffs; the inhabitants believed its charter had been destroyed in a fire.",
       "Atpar, pentrefan ym mhlwyf Llandyfriog ar lan ogleddol y Teifi, wedi’i gysylltu gan bont garreg â Chastellnewydd Emlyn, a’r ddau le yn ffurfio un dref; bu gynt yn un o’r bwrdeistrefi cyfrannol a ddychwelai aelod i’r senedd, collodd ei hawl drwy bleidlais Tŷ’r Cyffredin yn 1742, a’i chael yn ôl drwy’r Ddeddf Diwygio, gan rannu aelod â Aberteifi, Aberystwyth a Llanbedr Pont Steffan; dywedid ei bod yn fwrdeistref drwy hen arfer, a lywodraethid gynt gan bortreeve, cofiadur a dau feili; credai’r trigolion i’w siarter gael ei dinistrio mewn tân.",
       "https://www.british-history.ac.uk/topographical-dict/wales/pp25-52")
_lloyd("t3b-lloyd-emlyn1258", "II",
       "Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were together in Emlyn (the cantref), where a conference was proposed with Maredudd ap Rhys and Patrick of Chaworth, who were at Cardigan with a large force from all the marcher lordships of West Wales; the meeting was to have been at Cilgerran, but Patrick dealt treacherously and on the evening of 4 September attacked with all his host; despite the surprise and their smaller numbers the Welsh met the onslaught successfully, and in the rout the lord of Kidwelly was slain.",
       "Yn gynnar ym mis Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan gyda’i gilydd yn Emlyn (y cantref), lle cynigiwyd cynhadledd â Maredudd ap Rhys a Patrick de Chaworth, a oedd yn Aberteifi gyda llu mawr o holl arglwyddiaethau’r Mers yng ngorllewin Cymru; roedd y cyfarfod i fod yng Nghilgerran, ond bradychodd Patrick hwy ac ar noswaith 4 Medi ymosododd â’i holl lu; er y syndod a’u niferoedd llai safodd y Cymry’n llwyddiannus yn erbyn yr ymosodiad, ac yn y ffoi lladdwyd arglwydd Cydweli.")
CITES["t3b-dwb-allenraine"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), t="PUDDICOMBE, ANNE ADALISA (‘Allen Raine’; 1836–1908), novelist",
    by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Her father was a lawyer and a grandson of David Davis of Castellhywel; her mother was a daughter of Thomas Morgan, surgeon of Newcastle Emlyn, and a granddaughter of Daniel Rowland of Llangeitho; in 1894 she shared a prize at the Caernarfon National Eisteddfod for a serial of Welsh life; her novel ‘Mifanwy’, finished in 1896, came out as ‘A Welsh Singer, by Allen Raine’, followed by Torn Sails (1898), By Berwen Banks (1899), Garthowen (1900) and Queen of the Rushes (1906), which tells of the revival of 1904–05; she translated Ceiriog’s ‘Alun Mabon’ into English.",
          "Cyfreithiwr oedd ei thad ac ŵyr i David Davis o Gastellhywel; roedd ei mam yn ferch i Thomas Morgan, llawfeddyg yng Nghastellnewydd Emlyn, ac yn wyres i Daniel Rowland o Langeitho; yn 1894 rhannodd wobr yn Eisteddfod Genedlaethol Caernarfon am stori gyfres am fywyd Cymru; daeth ei nofel ‘Mifanwy’, a orffennwyd yn 1896, allan fel ‘A Welsh Singer, by Allen Raine’, ac yna Torn Sails (1898), By Berwen Banks (1899), Garthowen (1900) a Queen of the Rushes (1906), sy’n sôn am ddiwygiad 1904–05; cyfieithodd ‘Alun Mabon’ Ceiriog i’r Saesneg."),
    url="https://biography.wales/article/s-PUDD-ADA-1836", lang="en")

ADD["town-newcastle-emlyn"] = dict(en=[
    "## The river that clings",
    "The castle on the site of the old one was built anew by Sir Rhys ap Thomas, T. Morgan wrote, and that is why it is the ‘new castle’. For Emlyn he liked best am, ‘around’, and glynu, ‘to cling’: the Teifi bends right round the town, and runs so slowly that it seems to prefer to cling to it than to make for the sea.[[cite:t3b-morgan-emlyn]]",
    "## The borough of Adpar",
    "Adpar, on the north bank, is joined to the town by a stone bridge, and the two make one town. In Samuel Lewis’s day Adpar was said to be a borough of very old standing, once governed by a portreeve, a recorder and two bailiffs, and it shared a member of parliament with Cardigan, Aberystwyth and Lampeter. Its people believed that its charter had been lost in a fire.[[cite:t3b-lewis-atpar]]",
    "## The victory of 1258",
    "Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were together in Emlyn when a meeting was offered with the marcher lords at Cardigan. Instead, on the evening of 4 September, Patrick of Chaworth fell upon them with all his host. Taken by surprise and fewer in number, the Welsh stood their ground and routed the enemy, and Patrick himself, lord of Kidwelly, was slain.[[cite:t3b-lloyd-emlyn1258]]",
    "## Allen Raine",
    "Allen Raine came of Welsh stock: her mother was a granddaughter of Daniel Rowland of Llangeitho. Her novels of Welsh life began with A Welsh Singer, finished in 1896, and Queen of the Rushes (1906) tells of the revival of 1904–05. She also put Ceiriog’s ‘Alun Mabon’ into English.[[cite:t3b-dwb-allenraine]]",
], cy=[
    "## Yr afon sy’n glynu",
    "Codwyd y castell ar safle’r hen un o’r newydd gan Syr Rhys ap Thomas, ysgrifennodd T. Morgan, a dyna pam mai’r ‘castell newydd’ ydyw. Ar gyfer Emlyn hoffai orau am, ‘o amgylch’, a glynu: mae’r Teifi’n troi’n llwyr o gwmpas y dref, ac yn llifo mor araf fel petai’n well ganddi lynu wrthi na throi am y môr.[[cite:t3b-morgan-emlyn]]",
    "## Bwrdeistref Adpar",
    "Mae Adpar, ar y lan ogleddol, wedi’i chysylltu â’r dref gan bont garreg, a’r ddwy yn gwneud un dref. Yn nyddiau Samuel Lewis dywedid bod Adpar yn fwrdeistref hen iawn, a lywodraethid gynt gan bortreeve, cofiadur a dau feili, ac roedd yn rhannu aelod seneddol ag Aberteifi, Aberystwyth a Llanbedr Pont Steffan. Credai ei phobl i’w siarter gael ei cholli mewn tân.[[cite:t3b-lewis-atpar]]",
    "## Buddugoliaeth 1258",
    "Yn gynnar ym mis Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan gyda’i gilydd yn Emlyn pan gynigiwyd cyfarfod ag arglwyddi’r Mers yn Aberteifi. Yn hytrach, ar noswaith 4 Medi, ymosododd Patrick de Chaworth arnynt â’i holl lu. Er eu dal yn ddirybudd a hwythau’n llai o nifer, safodd y Cymry eu tir a gyrru’r gelyn ar ffo, a lladdwyd Patrick ei hun, arglwydd Cydweli.[[cite:t3b-lloyd-emlyn1258]]",
    "## Allen Raine",
    "O dras Gymreig y daeth Allen Raine: roedd ei mam yn wyres i Daniel Rowland o Langeitho. Dechreuodd ei nofelau am fywyd Cymru gydag A Welsh Singer, a orffennodd yn 1896, ac mae Queen of the Rushes (1906) yn adrodd hanes diwygiad 1904–05. Trodd hefyd ‘Alun Mabon’ Ceiriog i’r Saesneg.[[cite:t3b-dwb-allenraine]]",
])


# ---------------------------------------------------------------- Fishguard
_morgan("t3b-morgan-fishguard",
        "Fishguard: Abergwaun is the Welsh name, from its place at the mouth of the river Gwaun, a name implying a river taking a level or straight course; the town bore the name Fishgarth as far back as the time of Richard II; the Welsh garth and the Norse garðr first meant an enclosure; the name is found in Normandy as Fisigard, and means a fishing weir or enclosure.",
        "Abergwaun: dyma’r enw Cymraeg, o’i safle wrth aber afon Gwaun, enw sy’n awgrymu afon yn llifo’n wastad neu’n syth; roedd y dref yn dwyn yr enw Fishgarth mor bell yn ôl ag amser Rhisiart II; ystyr gyntaf y Gymraeg garth a’r Norseg garðr oedd lloc; ceir yr enw yn Normandi fel Fisigard, a’i ystyr yw cored neu loc pysgota.")
CITES["t3b-fgtc-history"] = dict(short=("Fishguard and Goodwick Town Council", "Cyngor Tref Abergwaun ac Wdig"), t="History",
    by=("Fishguard and Goodwick Town Council", "Cyngor Tref Abergwaun ac Wdig"),
    note=("The remains of the medieval fish-traps that gave Fishguard its Norse name can still be seen in the bay at low tide: the fish swam in on the high tide and were caught in the pools the traps made as the tide went out; the river Gwaun meanders through one of the finest examples of a valley formed by glacial meltwater at the end of the Ice Age; Barti Ddu, Bartholomew Roberts, was born at Casnewydd-Bach between Fishguard and Haverfordwest, and is named in Treasure Island.",
          "Gellir gweld olion y trapiau pysgod canoloesol a roddodd i Abergwaun ei henw Norseg yn y bae o hyd ar drai: nofiai’r pysgod i mewn ar y llanw a’u dal yn y pyllau a wnâi’r trapiau wrth i’r llanw fynd allan; mae afon Gwaun yn ymdroelli drwy un o’r enghreifftiau gorau o gwm a ffurfiwyd gan ddŵr tawdd rhewlifol ar ddiwedd Oes yr Iâ; ganwyd Barti Ddu, Bartholomew Roberts, yng Nghasnewydd-bach rhwng Abergwaun a Hwlffordd, ac fe’i henwir yn Treasure Island."),
    url="https://www.fishguardgoodwick-tc.gov.wales/history/", lang="en")
CITES["t3b-ww1-pembyeo"] = dict(short=("West Wales War Memorial Project", "Prosiect Cofebion Rhyfel Gorllewin Cymru"), t="Pembroke Yeomanry",
    by=("West Wales War Memorial Project (ww1.wales)", "Prosiect Cofebion Rhyfel Gorllewin Cymru (ww1.wales)"),
    note=("The Pembroke Yeomanry began in 1794, when two troops were raised, the Castlemartin Troop and the Dungleddy Troop; in 1797 it gained the distinction of the only Battle Honour in the British Army won on home soil, ‘Fishguard’, when the Castlemartin Troop repelled the French landing near the town.",
          "Dechreuodd Iwmyn Penfro yn 1794, pan godwyd dwy fintai, Mintai Castellmartin a Mintai Daugleddau; yn 1797 enillodd yr unig Anrhydedd Brwydr ym Myddin Prydain a enillwyd ar dir cartref, ‘Fishguard’, pan wrthyrrodd Mintai Castellmartin y glaniad Ffrengig ger y dref."),
    url="https://ww1.wales/Other-Web-Pages/Local-Military-Units/Pembroke-Yeomanry/", lang="en")

ADD["town-fishguard"] = dict(en=[
    "## The fish-traps in the bay",
    "The Norse fiskigarðr has close cousins in Normandy, the Isle of Man and Cumberland, and the town was already called Fishgarth in the time of Richard II. The traps themselves have not quite gone: their remains can still be seen in the bay at low tide, where the fish swam in on the high tide and were caught in the pools as the water went out.[[cite:t3b-morgan-fishguard,g10-vsm-names,t3b-fgtc-history]]",
    "## The Gwaun",
    "Abergwaun is the mouth of the Gwaun, a name that T. Morgan read as a river running level and straight. Above the town the Gwaun winds through one of the finest examples of a valley cut by meltwater at the end of the Ice Age.[[cite:t3b-morgan-fishguard,t3b-fgtc-history]]",
    "## A battle honour won at home",
    "The Pembroke Yeomanry had been raised only three years before, in 1794, when the Castlemartin and Dungleddy troops were formed. For their part in driving off the French in 1797, the Castlemartin Troop won the honour ‘Fishguard’, the only battle honour in the British Army ever won on home soil.[[cite:t3b-ww1-pembyeo]]",
    "## Barti Ddu",
    "Bartholomew Roberts, Barti Ddu, the great sea rover, was born at Casnewydd-bach, between Fishguard and Haverfordwest, and he is named in Robert Louis Stevenson’s Treasure Island.[[cite:t3b-fgtc-history]]",
], cy=[
    "## Y trapiau pysgod yn y bae",
    "Mae gan y Norseg fiskigarðr berthnasau agos yn Normandi, Ynys Manaw a Cumberland, ac roedd y dref eisoes yn cael ei galw’n Fishgarth yn amser Rhisiart II. Nid yw’r trapiau eu hunain wedi mynd yn llwyr: gellir gweld eu holion yn y bae o hyd ar drai, lle nofiai’r pysgod i mewn ar y llanw a’u dal yn y pyllau wrth i’r dŵr fynd allan.[[cite:t3b-morgan-fishguard,g10-vsm-names,t3b-fgtc-history]]",
    "## Y Gwaun",
    "Abergwaun yw aber y Gwaun, enw a ddarllenodd T. Morgan fel afon yn llifo’n wastad ac yn syth. Uwchlaw’r dref mae’r Gwaun yn ymdroelli drwy un o’r enghreifftiau gorau o gwm a dorrwyd gan ddŵr tawdd ar ddiwedd Oes yr Iâ.[[cite:t3b-morgan-fishguard,t3b-fgtc-history]]",
    "## Anrhydedd brwydr a enillwyd gartref",
    "Dim ond tair blynedd ynghynt, yn 1794, y codwyd Iwmyn Penfro, pan ffurfiwyd minteioedd Castellmartin a Daugleddau. Am eu rhan yn gyrru’r Ffrancwyr ymaith yn 1797, enillodd Mintai Castellmartin yr anrhydedd ‘Fishguard’, yr unig anrhydedd brwydr ym Myddin Prydain a enillwyd erioed ar dir cartref.[[cite:t3b-ww1-pembyeo]]",
    "## Barti Ddu",
    "Ganwyd Bartholomew Roberts, Barti Ddu, môr-leidr mwyaf y moroedd, yng Nghasnewydd-bach, rhwng Abergwaun a Hwlffordd, ac fe’i henwir yn Treasure Island Robert Louis Stevenson.[[cite:t3b-fgtc-history]]",
])


# ---------------------------------------------------------------- Talgarth
_morgan("t3b-morgan-talgarth",
        "Talgarth: garth means a cape, a hill; Talgarth denotes the end or head of a cape, or the brow of a hill.",
        "Talgarth: ystyr garth yw penrhyn, bryn; mae Talgarth yn dynodi pen neu dalcen penrhyn, neu ael bryn.")
_lbs("t3b-lbs-gwen", "III",
     "S. Gwen of Talgarth: a daughter of Brychan in both the early and the late lists of his children; she founded the church of Talgarth, where, according to the Iolo MSS, she was ‘killed by the pagan Saxons’; other accounts make her the wife of Llŷr Merini and mother of Caradog Freichfras; Clodfaith, a daughter of Brychan, is also said to have been a saint at Talgarth; Browne Willis and others enter Gwendoline against Talgarth, but its true dedication is to Gwen.",
     "Santes Gwen o Dalgarth: merch i Frychan yn rhestrau cynnar a diweddar ei blant; sefydlodd eglwys Talgarth, lle, yn ôl Llawysgrifau Iolo, y’i ‘lladdwyd gan y Saeson paganaidd’; mae hanesion eraill yn ei gwneud yn wraig i Lŷr Merini ac yn fam i Garadog Freichfras; dywedir bod Clodfaith, merch i Frychan, hefyd yn santes yn Nhalgarth; mae Browne Willis ac eraill yn rhoi Gwendoline wrth Dalgarth, ond i Gwen y mae’r gwir gysegriad.",
     url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt")
_lloyd("t3b-lloyd-talgarth", "I",
       "Before the Norman invasion the chief royal residence of Brycheiniog was Talgarth, where Brychan himself is said to have held kingly state; commanding the vale of Llynfi, it guarded the approach most likely to be chosen by an invading English host; Llangors, one of the few churches that kept the memory of Paulinus, was a clas held by the bishops of Llandaf, who paid visits to the reedy banks of Llyn Syfaddan; on the division of Brycheiniog between the three sons of Einon ap Gruffudd ab Elise, Einon had the cantref of Talgarth.",
       "Cyn goresgyniad y Normaniaid prif lys brenhinol Brycheiniog oedd Talgarth, lle dywedir i Frychan ei hun gadw llys brenhinol; gan reoli dyffryn Llynfi, gwarchodai’r ffordd a fyddai fwyaf tebygol o gael ei dewis gan lu Seisnig ar gyrch; roedd Llan-gors, un o’r ychydig eglwysi a gadwai gof am Bawlinus, yn glas yn eiddo i esgobion Llandaf, a ymwelai â glannau brwynog Llyn Syfaddan; pan rannwyd Brycheiniog rhwng tri mab Einon ap Gruffudd ab Elise, cafodd Einon gantref Talgarth.")

ADD["town-talgarth"] = dict(en=[
    "## The brow of the hill",
    "Garth is a hill or a headland, and Talgarth, T. Morgan wrote, is the end or brow of the hill. From here the court of Brychan’s kingdom looked down the vale of the Llynfi, and it guarded the road that an English army coming into Brycheiniog would most likely take.[[cite:t3b-morgan-talgarth,t3b-lloyd-talgarth]]",
    "## St Gwen",
    "The church belongs to Gwen, a daughter of Brychan in both the early and the later lists of his children, who founded it. Some accounts make her the wife of Llŷr Merini and the mother of Caradog Freichfras, and the Iolo manuscripts tell that she was killed at Talgarth by the pagan Saxons. Her sister Clodfaith is also remembered as a saint here.[[cite:t3b-lbs-gwen]]",
    "## Llyn Syfaddan",
    "Talgarth’s church went to Brecon priory together with Llangors, one of the few churches that kept the memory of St Paulinus, an old clas that belonged to the bishops of Llandaf, who came on visits to the reedy banks of Llyn Syfaddan. When Brycheiniog was later shared between the three sons of Einon ap Gruffudd, the cantref of Talgarth went to Einon.[[cite:t3b-lloyd-talgarth,g02-cadw-talgarthchurch]]",
], cy=[
    "## Ael y bryn",
    "Bryn neu benrhyn yw garth, a Thalgarth, ysgrifennodd T. Morgan, yw pen neu ael y bryn. O’r fan hon edrychai llys teyrnas Brychan i lawr dyffryn Llynfi, a gwarchodai’r ffordd y byddai byddin Seisnig yn dod i mewn i Frycheiniog yn fwyaf tebygol o’i chymryd.[[cite:t3b-morgan-talgarth,t3b-lloyd-talgarth]]",
    "## Santes Gwen",
    "I Gwen y perthyn yr eglwys, merch i Frychan yn rhestrau cynnar a diweddarach ei blant, a’i sefydlodd. Mae rhai hanesion yn ei gwneud yn wraig i Lŷr Merini ac yn fam i Garadog Freichfras, ac mae Llawysgrifau Iolo yn adrodd iddi gael ei lladd yn Nhalgarth gan y Saeson paganaidd. Cofir ei chwaer Clodfaith hefyd yn santes yma.[[cite:t3b-lbs-gwen]]",
    "## Llyn Syfaddan",
    "Aeth eglwys Talgarth i briordy Aberhonddu ynghyd â Llan-gors, un o’r ychydig eglwysi a gadwai gof am Sant Pawlinus, hen glas a berthynai i esgobion Llandaf, a ddôi ar ymweliad â glannau brwynog Llyn Syfaddan. Pan rannwyd Brycheiniog yn ddiweddarach rhwng tri mab Einon ap Gruffudd, aeth cantref Talgarth i Einon.[[cite:t3b-lloyd-talgarth,g02-cadw-talgarthchurch]]",
])


# ---------------------------------------------------------------- Machynlleth
_morgan("t3b-morgan-machynlleth",
        "Machynlleth: some derive the name from ma, a place, cain, fair, and llethr, a slope; others from mach, a high ridge; Edmunds thought lleth a contraction of llaith, dead, ‘the field of the dead by the wayside’; others think the name means ‘Cynllaith’s field’, and this, says Morgan, is no doubt the right derivation.",
        "Machynlleth: mae rhai’n tarddu’r enw o ma, lle, cain, a llethr; eraill o mach, cefnen uchel; credai Edmunds mai talfyriad o llaith, marw, yw lleth, ‘maes y meirw ar fin y ffordd’; cred eraill mai ystyr yr enw yw ‘maes Cynllaith’, a hwn, medd Morgan, yw’r tarddiad cywir yn ddiau.")
CITES["t3b-her-pontardyfi"] = dict(short=("Heneb Historic Environment Record", "Cofnod Amgylchedd Hanesyddol Heneb"), t="PRN 5114: Pont ar Ddyfi Bridge, Machynlleth",
    by=("Heneb HER (Gwynedd), after N. W. Jones, CPAT, 2001", "Cofnod Heneb (Gwynedd), ar ôl N. W. Jones, CPAT, 2001"),
    note=("A stone road bridge of five segmental arches over the Dyfi, listed Grade II* and a scheduled monument, ‘one of the finest bridges in Montgomeryshire’, joining Pennal to Machynlleth; the first timber bridge was made in 1533, when Geoffrey Hughes, a citizen and merchant of London, left £6 13s 4d towards it; it was replaced in stone around 1681.",
          "Pont ffordd garreg o bum bwa dros y Ddyfi, wedi’i rhestru’n Radd II* ac yn heneb gofrestredig, ‘un o’r pontydd gorau yn Sir Drefaldwyn’, yn cysylltu Pennal â Machynlleth; gwnaed y bont bren gyntaf yn 1533, pan adawodd Geoffrey Hughes, dinesydd a masnachwr yn Llundain, £6 13s 4c tuag ati; fe’i disodlwyd gan bont garreg tua 1681."),
    url="https://archwilio.org.uk/arch/query/page.php?watprn=GAT5114&dbname=gat&tbname=core", lang="en")
CITES["t3b-hp-machtownhall"] = dict(short=("History Points", "History Points"), t="Site of town hall, Machynlleth",
    by=("HistoryPoints.org", "HistoryPoints.org"),
    note=("A town hall was built here in 1872, on land given by Earl Vane and Sir Watkin Williams-Wynn, with a theatre upstairs, a market hall, shops and a home for the caretaker; refugees from occupied Belgium were given a dinner at the town hall in December 1914 before going to their new homes in the town; it was demolished in 1968 after structural defects appeared.",
          "Codwyd neuadd y dref yma yn 1872, ar dir a roddwyd gan yr Iarll Vane a Syr Watkin Williams-Wynn, gyda theatr i fyny’r grisiau, neuadd farchnad, siopau a chartref i’r gofalwr; cafodd ffoaduriaid o Wlad Belg dan feddiant ginio yn neuadd y dref ym mis Rhagfyr 1914 cyn mynd i’w cartrefi newydd yn y dref; fe’i dymchwelwyd yn 1968 wedi i ddiffygion yn ei gwneuthuriad ddod i’r golwg."),
    url="https://historypoints.org/index.php?page=site-of-town-hall-machynlleth", lang="en")

ADD["town-machynlleth"] = dict(en=[
    "## Cynllaith’s field",
    "Many meanings have been offered for the name: ‘the fair slope’, ‘the high ridge’, even ‘the field of the dead by the wayside’. T. Morgan had no doubt that the right one is the simplest, ‘the field of Cynllaith’.[[cite:t3b-morgan-machynlleth]]",
    "## The bridge over the Dyfi",
    "Pont ar Ddyfi, which joins Pennal to the town, is counted one of the finest bridges in Montgomeryshire. The first bridge here was of timber, made in 1533 when Geoffrey Hughes, a merchant of London, left £6 13s 4d towards it. It was rebuilt in stone around 1681, and the bridge of five arches that stands today is a scheduled monument.[[cite:t3b-her-pontardyfi]]",
    "## The town hall",
    "In 1872 a new town hall rose on land given by Earl Vane and Sir Watkin Williams-Wynn, with a theatre upstairs, a market hall and shops below. In December 1914 the town welcomed refugees from occupied Belgium there with a dinner before they went to their new homes in Machynlleth. The hall stood until 1968.[[cite:t3b-hp-machtownhall]]",
], cy=[
    "## Maes Cynllaith",
    "Cynigiwyd sawl ystyr i’r enw: ‘y llethr teg’, ‘y gefnen uchel’, hyd yn oed ‘maes y meirw ar fin y ffordd’. Nid oedd gan T. Morgan amheuaeth mai’r symlaf yw’r un cywir, ‘maes Cynllaith’.[[cite:t3b-morgan-machynlleth]]",
    "## Y bont dros y Ddyfi",
    "Cyfrifir Pont ar Ddyfi, sy’n cysylltu Pennal â’r dref, yn un o’r pontydd gorau yn Sir Drefaldwyn. Pren oedd y bont gyntaf yma, a wnaed yn 1533 pan adawodd Geoffrey Hughes, masnachwr yn Llundain, £6 13s 4c tuag ati. Fe’i hailgodwyd mewn carreg tua 1681, ac mae’r bont bum bwa sy’n sefyll heddiw yn heneb gofrestredig.[[cite:t3b-her-pontardyfi]]",
    "## Neuadd y dref",
    "Yn 1872 codwyd neuadd y dref newydd ar dir a roddwyd gan yr Iarll Vane a Syr Watkin Williams-Wynn, gyda theatr i fyny’r grisiau, a neuadd farchnad a siopau islaw. Ym mis Rhagfyr 1914 croesawodd y dref ffoaduriaid o Wlad Belg dan feddiant yno â chinio cyn iddynt fynd i’w cartrefi newydd ym Machynlleth. Safodd y neuadd hyd 1968.[[cite:t3b-hp-machtownhall]]",
])


# ---------------------------------------------------------------- Tregaron
_morgan("t3b-morgan-tregaron",
        "Tregaron: the church was dedicated to Bishop Caron, and the place is named in his honour; Treflyn takes its name from a beautiful lake called Llyn y Maes, the lake of the field, which, according to tradition, covers the original site of Tregaron.",
        "Tregaron: cysegrwyd yr eglwys i’r Esgob Caron, ac enwir y lle er anrhydedd iddo; mae Treflyn yn cael ei enw o lyn hardd o’r enw Llyn y Maes, sydd, yn ôl traddodiad, yn gorchuddio safle gwreiddiol Tregaron.")
_wcd("t3b-wcd-caron",
     "CARON, ST (ab ITHEL HAEL): a bishop, and patron saint of Tregaron, Ceredigion, where he is said to have been buried; some Welsh calendars enter him on 5 March, the day of the Irish St Ciarán of Saigir, and it seems the two have been identified; according to a late addition in Bonedd y Saint he was the son of Ithel Hael of Llydaw.",
     "CARON, SANT (ab ITHEL HAEL): esgob, a nawddsant Tregaron, Ceredigion, lle dywedir iddo gael ei gladdu; mae rhai calendrau Cymreig yn ei roi ar 5 Mawrth, dydd y sant Gwyddelig Ciarán o Saigir, ac mae’n ymddangos i’r ddau gael eu huniaethu; yn ôl ychwanegiad diweddar ym Monedd y Saint roedd yn fab i Ithel Hael o Lydaw.")

ADD["town-tregaron"] = dict(en=[
    "## Bishop Caron",
    "Caron, who gave the town its name, is remembered as a bishop, and he is said to be buried here. A later line in Bonedd y Saint makes him a son of Ithel Hael of Llydaw, Brittany, and some Welsh calendars keep his feast on 5 March. Welsh tradition also holds that the first Tregaron lies under Llyn y Maes, ‘the lake of the field’, at Treflyn.[[cite:t3b-morgan-tregaron,t3b-wcd-caron]]",
    "## Twm and Dr Dee",
    "The diary of the scholar John Dee records that Thomas Jones was born on 1 or 10 August 1532. Twm visited Dee in London in 1590 and in Manchester in 1596, and Dee called him ‘my cousin’. He helped George Owen, Lewys Dwnn and the officers of the Heralds’ College with their pedigrees, and in 1601 he was steward of Caron.[[cite:pt-twm-dwb]]",
    "## A voice for Wales",
    "Henry Richard wrote to the English press to explain the Rebecca Riots, and in 1866 he published letters on the social and political state of Wales. In July 1873 he carried a motion in the Commons in favour of settling disputes between nations by arbitration, and he was closely linked with the University College of Wales at Aberystwyth.[[cite:pi-hrich-dwb]]",
], cy=[
    "## Yr Esgob Caron",
    "Cofir Caron, a roddodd ei enw i’r dref, fel esgob, a dywedir ei fod wedi’i gladdu yma. Mae llinell ddiweddarach ym Monedd y Saint yn ei wneud yn fab i Ithel Hael o Lydaw, ac mae rhai calendrau Cymreig yn cadw ei ŵyl ar 5 Mawrth. Yn ôl traddodiad Cymreig hefyd mae’r Dregaron gyntaf dan Lyn y Maes yn Nhreflyn.[[cite:t3b-morgan-tregaron,t3b-wcd-caron]]",
    "## Twm a Dr Dee",
    "Mae dyddiadur yr ysgolhaig John Dee yn cofnodi i Thomas Jones gael ei eni ar 1 neu 10 Awst 1532. Ymwelodd Twm â Dee yn Llundain yn 1590 ac ym Manceinion yn 1596, a galwai Dee ef yn ‘fy nghefnder’. Helpodd George Owen, Lewys Dwnn a swyddogion Coleg yr Herodron gyda’u hachau, ac yn 1601 roedd yn stiward Caron.[[cite:pt-twm-dwb]]",
    "## Llais dros Gymru",
    "Ysgrifennodd Henry Richard i’r wasg Saesneg i egluro Terfysgoedd Beca, ac yn 1866 cyhoeddodd lythyrau ar gyflwr cymdeithasol a gwleidyddol Cymru. Ym mis Gorffennaf 1873 enillodd gynnig yn Nhŷ’r Cyffredin o blaid setlo anghydfodau rhwng gwledydd drwy gyflafareddu, a bu ganddo gysylltiad agos â Choleg Prifysgol Cymru yn Aberystwyth.[[cite:pi-hrich-dwb]]",
])


# ---------------------------------------------------------------- Montgomery
_morgan("t3b-morgan-montgomery",
        "Montgomeryshire: the Welsh name is Trefaldwyn, Baldwin’s town, so called in honour of Baldwin, a Norman commander who built a castle on the border of the county; some think the English name a Norman corruption of Mynydd y Cymry, the mount of the Cymry.",
        "Sir Drefaldwyn: yr enw Cymraeg yw Trefaldwyn, tref Baldwin, er anrhydedd i Baldwin, cadlywydd Normanaidd a gododd gastell ar ffin y sir; mae rhai’n meddwl mai llygriad Normanaidd o Fynydd y Cymry yw’r enw Saesneg.")
CITES["t3b-coflein-ffriddfaldwyn"] = dict(short=("Coflein", "Coflein"), t="Ffridd Faldwyn Hillfort, Montgomery (NPRN 92480)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales", "Comisiwn Brenhinol Henebion Cymru"),
    note=("A complex enclosure of several ramparts, about 503 m by 254 m overall; excavations in 1937–39 showed Neolithic occupation before the four phases of the Iron Age defended enclosure; the defences are still visible, and slight traces of hut platforms can be seen inside.",
          "Lloc cymhleth o sawl rhagfur, tua 503 m wrth 254 m i gyd; dangosodd cloddio yn 1937–39 anheddu Neolithig cyn pedwar cyfnod y lloc amddiffynedig o Oes yr Haearn; mae’r amddiffynfeydd i’w gweld o hyd, ac olion ysgafn llwyfannau cytiau y tu mewn."),
    url="https://coflein.gov.uk/en/site/92480", lang="en")
CITES["t3b-cpat-montgomerychurch"] = dict(short=("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"), t="Montgomeryshire Churches Survey: Church of St Nicholas, Montgomery (PRN 16914)",
    by=("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"),
    note=("The church was a product of the founding of the town in 1223 and is first mentioned in 1227; through the Middle Ages it was a chapelry of Chirbury priory; the 15th-century rood screen was brought from Chirbury Priory, with the rood loft and the stalls with their misericords, after the Dissolution; the south transept holds a canopied tomb dated 1601 with two effigies; the four-storey battlemented tower was built in 1816.",
          "Daeth yr eglwys o sefydlu’r dref yn 1223 ac fe’i crybwyllir gyntaf yn 1227; drwy’r Oesoedd Canol bu’n gapelyddiaeth i briordy Chirbury; daethpwyd â’r groglen o’r 15fed ganrif o Briordy Chirbury, gyda’r groglofft a’r seddau côr a’u misericordiau, wedi’r Diddymu; yn y transept deheuol mae beddrod dan ganopi dyddiedig 1601 gyda dwy ddelw; codwyd y tŵr pedwar llawr â bylchfuriau yn 1816."),
    url="https://heneb.org.uk/archive/cpat/Archive/churches/montgom/16914.htm", lang="en")

ADD["town-montgomery"] = dict(en=[
    "## Trefaldwyn",
    "The Welsh name, Trefaldwyn, means Baldwin’s town, after Baldwin, a Norman commander who raised a castle on this border. Some, T. Morgan noted, have heard in the English name an echo of Mynydd y Cymry, ‘the mountain of the Welsh’.[[cite:t3b-morgan-montgomery]]",
    "## Ffridd Faldwyn",
    "Long before any castle, the hill of Ffridd Faldwyn above the town was a stronghold. Its ring of ramparts, some 500 metres long, was dug in four stages in the Iron Age, and the excavations of 1937–39 found that people had lived on the hill even earlier, in the Neolithic.[[cite:t3b-coflein-ffriddfaldwyn]]",
    "## St Nicholas’ church",
    "The church was built with the new town in 1223 and is first named in 1227. After the Dissolution its fine rood screen of the 15th century was carried here from Chirbury Priory, with the rood loft and the carved stalls. In the south transept a canopied tomb of 1601 holds two lying figures.[[cite:t3b-cpat-montgomerychurch]]",
], cy=[
    "## Trefaldwyn",
    "Ystyr yr enw Cymraeg, Trefaldwyn, yw tref Baldwin, ar ôl Baldwin, cadlywydd Normanaidd a gododd gastell ar y ffin hon. Mae rhai, nododd T. Morgan, wedi clywed yn yr enw Saesneg adlais o Fynydd y Cymry.[[cite:t3b-morgan-montgomery]]",
    "## Ffridd Faldwyn",
    "Ymhell cyn unrhyw gastell, roedd bryn Ffridd Faldwyn uwchlaw’r dref yn gadarnle. Cloddiwyd ei gylch o ragfuriau, tua 500 metr o hyd, mewn pedwar cyfnod yn Oes yr Haearn, a chafodd cloddwyr 1937–39 fod pobl wedi byw ar y bryn yn gynharach fyth, yn yr Oes Neolithig.[[cite:t3b-coflein-ffriddfaldwyn]]",
    "## Eglwys Sant Nicolas",
    "Codwyd yr eglwys gyda’r dref newydd yn 1223 ac fe’i henwir gyntaf yn 1227. Wedi’r Diddymu daethpwyd â’i chroglen gain o’r 15fed ganrif yma o Briordy Chirbury, gyda’r groglofft a’r seddau côr cerfiedig. Yn y transept deheuol mae beddrod dan ganopi o 1601 yn dal dwy ddelw orweddog.[[cite:t3b-cpat-montgomerychurch]]",
])


# ---------------------------------------------------------------- Milford Haven
_morgan("t3b-morgan-milford",
        "Milford Haven: some think it a translation of Rhyd-y-milwr; others an anglicised form of ymyl môr, bordering the sea; within a mile of the town a streamlet turned a mill that belonged to the Priory, and before there were bridges people crossed the brook by the mill’s ford, in Welsh Rhydyfelin, and Morgan inclines to think Milford a translation of Rhydyfelin; the Welsh name is Aberdaugleddau, because the two rivers, Cleddau Fawr and Cleddau Fach, flow into the haven; dau gleddyf means two swords, the two rivers in their course resembling two swords.",
        "Aberdaugleddau: cred rhai mai cyfieithiad o Ryd-y-milwr yw Milford; eraill mai ffurf Seisnigedig ar ymyl môr; o fewn milltir i’r dref trôi nant fach felin a berthynai i’r Priordy, a chyn oes y pontydd croesai pobl y nant wrth ryd y felin, Rhydyfelin, a thuedda Morgan i gredu mai cyfieithiad o Rydyfelin yw Milford; yr enw Cymraeg yw Aberdaugleddau, am fod y ddwy afon, Cleddau Fawr a Chleddau Fach, yn llifo i’r hafan; ystyr dau gleddyf yw dau gleddyf, a’r ddwy afon ar eu cwrs yn debyg i ddau gleddyf.")
CITES["t3b-heneb-pill"] = dict(short=("Dyfed Archaeological Trust: Milford Haven", "Ymddiriedolaeth Archaeolegol Dyfed: Aberdaugleddau"), t="Historic Landscape Characterisation, Milford Haven Area: Milford Haven (area 307)",
    by=("Dyfed Archaeological Trust (now Heneb)", "Ymddiriedolaeth Archaeolegol Dyfed (Heneb erbyn hyn)"),
    note=("A Tironian priory was founded at the head of Hubberston Pill (a pill is a local word for a tidal inlet) by the lord of Pill and Roch in the late 12th century; Hubberston church and the former St Catherine’s chapel, beneath modern Milford Haven, were its dependencies; at the Dissolution the area passed with the priory to the Barlows of Slebech, and stayed with them until 1758, when Catherine Barlow married Sir William Hamilton; a painting of 1776 by J. R. Attwood in the National Museum of Wales shows the British fleet at anchor in Hubberston Road; a packet service ran regularly between Hubberston and Waterford in Ireland, and until the late 18th century Hubberston was a fishing village.",
          "Sefydlwyd priordy Tironaidd ym mhen Hubberston Pill (gair lleol am gilfach lanw yw pill) gan arglwydd Pill a Roch ddiwedd y 12fed ganrif; roedd eglwys Hubberston a hen gapel y Santes Catrin, dan Aberdaugleddau heddiw, yn perthyn iddo; adeg y Diddymu aeth yr ardal gyda’r priordy i deulu Barlow o Slebets, ac arhosodd gyda hwy hyd 1758, pan briododd Catherine Barlow â Syr William Hamilton; mae paentiad o 1776 gan J. R. Attwood yn Amgueddfa Genedlaethol Cymru yn dangos llynges Prydain wrth angor yn Hubberston Road; rhedai gwasanaeth llong bost yn rheolaidd rhwng Hubberston a Waterford yn Iwerddon, a hyd ddiwedd y 18fed ganrif pentref pysgota oedd Hubberston."),
    url="https://heneb.org.uk/archive/dyfed/HLC/milford/area/307.htm", lang="en")
CITES["t3b-pcnp-millbay"] = dict(short=("Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"), t="Mill Bay: Henry’s Landing",
    by=("Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro"),
    note=("After landing at Mill Bay Henry Tudor marched towards Haverfordwest, gaining support on the way; Rhys ap Thomas of Carew had vowed to King Richard III that Henry would land in Wales only ‘over my belly’, and so, the story goes, he lay down under Mullock bridge and let Henry and his men walk over him, and afterwards brought Henry an army of well-trained men; by Bosworth Henry’s men were about 5,000; Rhys was knighted on the field.",
          "Wedi glanio ym Mae’r Felin gorymdeithiodd Harri Tudur tua Hwlffordd, gan ennill cefnogaeth ar y ffordd; roedd Rhys ap Thomas o Gaeriw wedi addunedu i’r Brenin Rhisiart III mai ‘dros fy mol’ yn unig y glaniai Harri yng Nghymru, ac felly, medd y stori, gorweddodd dan bont Mullock a gadael i Harri a’i wŷr gerdded drosto, ac wedyn daeth â byddin o wŷr wedi’u hyfforddi’n dda i Harri; erbyn Bosworth roedd gwŷr Harri tua 5,000; urddwyd Rhys yn farchog ar faes y gad."),
    url="https://www.pembrokeshirecoast.wales/about-the-national-park/culture-and-heritage/land-of-legends/mill-bay/", lang="en")

ADD["town-milford-haven"] = dict(en=[
    "## Two swords",
    "Aberdaugleddau is the mouth of the two Cleddau rivers, the Cleddau Fawr and the Cleddau Fach, and dau gleddyf means ‘two swords’, for the two rivers, T. Morgan wrote, run like two swords into the haven. He thought the English name a translation of Rhydyfelin, the ford by the mill of the priory, which stood within a mile of the town.[[cite:t3b-morgan-milford]]",
    "## Pill Priory and Hubberston",
    "Long before the town, a priory was founded in the late 12th century at the head of Hubberston Pill, a tidal creek, by the lord of Pill and Roch, and the church of Hubberston and the chapel of St Catherine, where the town now stands, belonged to it. Hubberston was a fishing village, and a packet boat sailed regularly from there to Waterford in Ireland. A painting of 1776 in the National Museum of Wales shows the fleet at anchor in Hubberston Road.[[cite:t3b-heneb-pill]]",
    "## Over my belly",
    "From Mill Bay in 1485 Henry Tudor marched to Haverfordwest, gathering men as he went. Rhys ap Thomas had vowed that Henry would land in Wales only ‘over my belly’, and so, it is told, he lay down under Mullock bridge and let Henry and his men march over him, before bringing his own well-trained army to Henry’s side.[[cite:t3b-pcnp-millbay]]",
], cy=[
    "## Dau gleddyf",
    "Aberdaugleddau yw aber y ddwy afon Cleddau, Cleddau Fawr a Chleddau Fach, ac mae’r ddwy afon, ysgrifennodd T. Morgan, yn rhedeg fel dau gleddyf i’r hafan. Credai mai cyfieithiad o Rydyfelin yw’r enw Saesneg, y rhyd wrth felin y priordy, a safai o fewn milltir i’r dref.[[cite:t3b-morgan-milford]]",
    "## Priordy Pill a Hubberston",
    "Ymhell cyn y dref, sefydlwyd priordy ddiwedd y 12fed ganrif ym mhen Hubberston Pill, cilfach lanw, gan arglwydd Pill a Roch, ac roedd eglwys Hubberston a chapel y Santes Catrin, lle saif y dref heddiw, yn perthyn iddo. Pentref pysgota oedd Hubberston, ac roedd llong bost yn hwylio’n rheolaidd oddi yno i Waterford yn Iwerddon. Mae paentiad o 1776 yn Amgueddfa Genedlaethol Cymru yn dangos y llynges wrth angor yn Hubberston Road.[[cite:t3b-heneb-pill]]",
    "## Dros fy mol",
    "O Fae’r Felin yn 1485 gorymdeithiodd Harri Tudur i Hwlffordd, gan gasglu gwŷr wrth fynd. Roedd Rhys ap Thomas wedi addunedu mai ‘dros fy mol’ yn unig y glaniai Harri yng Nghymru, ac felly, medd y stori, gorweddodd dan bont Mullock a gadael i Harri a’i wŷr gerdded drosto, cyn dod â’i fyddin ei hun, wedi’i hyfforddi’n dda, i ochr Harri.[[cite:t3b-pcnp-millbay]]",
])


# ---------------------------------------------------------------- Narberth
_morgan("t3b-morgan-narberth",
        "Narberth: in the Mabinogion it is called Arberth, a place on a sloping hill abounding with perthi, bushes, a name that answers to the look of the town; the preposition yn, in, was generally used before Arberth, so the n stuck to the name, and thence came Narberth.",
        "Arberth: yn y Mabinogion fe’i gelwir yn Arberth, lle ar lethr yn llawn perthi, enw sy’n ateb i olwg y dref; defnyddid yr arddodiad yn o flaen Arberth fel arfer, felly glynodd yr n wrth yr enw, ac o hynny daeth Narberth.")
CITES["t3b-cadw-narberth-castle"] = dict(short=("Cadw", "Cadw"), t="Listed building 6473: Narberth Castle",
    by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
    note=("A rectangular site with a half-moon outwork on the south front; ruins of two drum towers: the south-east tower held the bakehouse and the chapel, and the south-west tower, the larder with two chambers above, survives to three storeys; to the north a fragment of the former kitchens with a hall over them; on the east a vaulted cellar, with traces of the window of the former great chamber above it.",
          "Safle petryal gyda gwrthglawdd hanner lleuad ar y ffrynt deheuol; adfeilion dau dŵr crwn: yn y tŵr de-ddwyreiniol roedd y popty a’r capel, ac mae’r tŵr de-orllewinol, y pantri gyda dwy siambr uwch ei ben, yn sefyll i dri llawr; i’r gogledd mae darn o’r hen geginau gyda neuadd uwch eu pennau; ar y dwyrain seler gromennog, ac olion ffenestr yr hen siambr fawr uwch ei phen."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=6473", lang="en")

ADD["town-narberth"] = dict(en=[
    "## In Arberth",
    "Arberth, T. Morgan wrote, is a place on a sloping hill full of perthi, bushes, and the name fits the look of the town. People usually said ‘yn Arberth’, ‘in Arberth’, and so the n stuck to the front of the name and gave the English Narberth.[[cite:t3b-morgan-narberth]]",
    "## Gorsedd Arberth",
    "It was from the mound of Gorsedd Arberth, in the First Branch, that Pwyll first saw Rhiannon riding by on her white horse. In the Third Branch Rhiannon and Cigfa prepare the feast at Arberth, and it is over the seven cantrefs of Dyfed around it that Llwyd son of Cil Coed casts his spell.[[cite:g01-parker-pwyll,pxb-man-guest]]",
    "## Inside the castle",
    "Enough of the castle stands to show how its lords lived. The south-east tower held the bakehouse and the chapel, and the south-west tower, still three storeys high, held the larder with two rooms above it. To the north are the walls of the kitchens, which had the hall above them, and on the east side a vaulted cellar lay beneath the great chamber.[[cite:t3b-cadw-narberth-castle]]",
], cy=[
    "## Yn Arberth",
    "Lle ar lethr yn llawn perthi yw Arberth, ysgrifennodd T. Morgan, ac mae’r enw’n gweddu i olwg y dref. Dywedai pobl fel arfer ‘yn Arberth’, ac felly glynodd yr n wrth flaen yr enw a rhoi’r Saesneg Narberth.[[cite:t3b-morgan-narberth]]",
    "## Gorsedd Arberth",
    "O dwmpath Gorsedd Arberth, yn y Gainc Gyntaf, y gwelodd Pwyll Riannon gyntaf yn marchogaeth heibio ar ei cheffyl gwyn. Yn y Drydedd Gainc mae Rhiannon a Chigfa’n paratoi’r wledd yn Arberth, a thros saith cantref Dyfed o’i chwmpas y mae Llwyd fab Cil Coed yn bwrw ei hud.[[cite:g01-parker-pwyll,pxb-man-guest]]",
    "## Y tu mewn i’r castell",
    "Mae digon o’r castell yn sefyll i ddangos sut y byw ei arglwyddi. Yn y tŵr de-ddwyreiniol roedd y popty a’r capel, ac yn y tŵr de-orllewinol, sy’n dal yn dri llawr o uchder, roedd y pantri gyda dwy ystafell uwch ei ben. I’r gogledd mae muriau’r ceginau, gyda’r neuadd uwch eu pennau, ac ar yr ochr ddwyreiniol roedd seler gromennog o dan y siambr fawr.[[cite:t3b-cadw-narberth-castle]]",
])


# ---------------------------------------------------------------- Llanelli
_morgan("t3b-morgan-llanelli",
        "Llanelli: the church was dedicated to Ellyw, a descendant of Brychan and a saint of the fifth century; Llanelliw is the proper name, and on a map published in 1788 by Mr William Owen it is spelt Llanelliw.",
        "Llanelli: cysegrwyd yr eglwys i Ellyw, un o ddisgynyddion Brychan a santes o’r bumed ganrif; Llanelliw yw’r enw priod, ac ar fap a gyhoeddwyd yn 1788 gan Mr William Owen fe’i sillefir yn Llanelliw.")
CITES["t3b-cadw-llanellichurch"] = dict(short=("Cadw", "Cadw"), t="Listed building 11888: Parish Church of St Ellyw, Llanelli (Grade II*)",
    by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
    note=("A medieval west tower, possibly of the 15th century; the rest rebuilt in 1905–06 by G. F. Bodley of London; a medieval octagonal font; exceptional 18th-century monuments to the Stepney family; two outstanding stained-glass windows to designs by Sir Edward Burne-Jones, the five-light east window of 1911 and the south windows of about 1911, both made by Morris and Co.",
          "Tŵr gorllewinol canoloesol, o’r 15fed ganrif efallai; ailgodwyd y gweddill yn 1905–06 gan G. F. Bodley o Lundain; bedyddfaen wythonglog canoloesol; cofebion eithriadol o’r 18fed ganrif i deulu Stepney; dwy ffenestr liw ragorol o gynllun Syr Edward Burne-Jones, ffenestr ddwyreiniol bum golau 1911 a ffenestri’r de o tua 1911, y ddwy wedi’u gwneud gan Morris and Co."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11888", lang="en")
CITES["t3b-pcw-llanellypottery"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Hand painted cockerel plate and dish, South Wales Pottery, Llanelli (Parc Howard Museum)",
    by=("Parc Howard Museum and Art Gallery, via People’s Collection Wales", "Amgueddfa ac Oriel Gelf Parc Howard, drwy Gasgliad y Werin Cymru"),
    note=("Hand-painted cockerel plates and bowls of the South Wales Pottery, Llanelli, said to be the work of one woman, Sarah Jane Roberts (1859–1935), a daughter of Thomas Roberts, known affectionately as Aunty Sal; the cockerels always face to the left and stand on a tear-shaped piece of ground; the sponge-decorated borders vary, with butterflies, flowers and leaves; the design seems to have been her own.",
          "Platiau a phowlenni ceiliog wedi’u paentio â llaw o Grochendy De Cymru, Llanelli, y dywedir mai gwaith un wraig ydynt, Sarah Jane Roberts (1859–1935), merch i Thomas Roberts, a adwaenid yn annwyl fel Aunty Sal; mae’r ceiliogod bob amser yn wynebu i’r chwith ac yn sefyll ar ddarn o dir siâp deigryn; mae’r ymylon sbwng yn amrywio, gyda gloÿnnod byw, blodau a dail; mae’n ymddangos mai ei chynllun hi ei hun oedd."),
    url="https://www.peoplescollection.wales/items/9272", lang="en")

ADD["town-llanelli"] = dict(en=[
    "## Elli or Ellyw",
    "T. Morgan gave the church to Ellyw, a saint of the line of Brychan, and held that the true name of the town is Llanelliw, as William Owen spelt it on a map of 1788. The parish church today bears the name of St Ellyw.[[cite:t3b-morgan-llanelli,t3b-cadw-llanellichurch]]",
    "## Burne-Jones windows",
    "The church keeps its medieval tower and font, but the rest was rebuilt in 1905–06 by G. F. Bodley. Its two great windows, designed by Sir Edward Burne-Jones and made by Morris and Co. about 1911, are counted outstanding, and its monuments to the Stepneys of Llanelly House are exceptionally fine.[[cite:t3b-cadw-llanellichurch]]",
    "## Aunty Sal’s cockerels",
    "Llanelli made pottery as well as tinplate. The hand-painted cockerel plates of the South Wales Pottery are said to be the work of one woman, Sarah Jane Roberts (1859–1935), known affectionately as Aunty Sal. Her cockerels always face to the left, standing on a little tear-shaped patch of ground, and the design seems to have been her own.[[cite:t3b-pcw-llanellypottery]]",
], cy=[
    "## Elli neu Ellyw",
    "Rhoddodd T. Morgan yr eglwys i Ellyw, santes o linach Brychan, a daliai mai Llanelliw yw gwir enw’r dref, fel y’i sillafodd William Owen ar fap yn 1788. Mae eglwys y plwyf heddiw yn dwyn enw Sant Ellyw.[[cite:t3b-morgan-llanelli,t3b-cadw-llanellichurch]]",
    "## Ffenestri Burne-Jones",
    "Mae’r eglwys yn cadw ei thŵr a’i bedyddfaen canoloesol, ond ailgodwyd y gweddill yn 1905–06 gan G. F. Bodley. Cyfrifir ei dwy ffenestr fawr, o gynllun Syr Edward Burne-Jones ac wedi’u gwneud gan Morris and Co. tua 1911, yn rhagorol, ac mae ei chofebion i deulu Stepney o Blas Llanelli yn eithriadol o gain.[[cite:t3b-cadw-llanellichurch]]",
    "## Ceiliogod Aunty Sal",
    "Gwnâi Llanelli grochenwaith yn ogystal â thunplat. Dywedir mai gwaith un wraig yw platiau ceiliog Crochendy De Cymru, wedi’u paentio â llaw, sef Sarah Jane Roberts (1859–1935), a adwaenid yn annwyl fel Aunty Sal. Mae ei cheiliogod bob amser yn wynebu i’r chwith, yn sefyll ar ddarn bach o dir siâp deigryn, ac mae’n ymddangos mai ei chynllun hi ei hun oedd.[[cite:t3b-pcw-llanellypottery]]",
])


# ---------------------------------------------------------------- Kidwelly
_morgan("t3b-morgan-kidwelly",
        "Kidwelly: Nennius gives the name as Cetgueli, a form also found in the Liber Landavensis; old documents have Kedewelli, Cedewely, Kadewely, Kydewelly; Dr Henry Owen says the Welsh name was Cedweli or Cadweli, a tribal name from the personal name Cadwal; others derive it from cyd, wy (gwy), water, and lli, a stream, the meeting of streams: the Gwendraeth Fach and Gwendraeth Fawr mingle their waters in an estuary about a mile from the town.",
        "Cydweli: mae Nennius yn rhoi’r enw fel Cetgueli, ffurf a geir hefyd yn Llyfr Llandaf; mae hen ddogfennau’n rhoi Kedewelli, Cedewely, Kadewely, Kydewelly; dywed Dr Henry Owen mai Cedweli neu Cadweli oedd yr enw Cymraeg, enw llwyth o’r enw personol Cadwal; mae eraill yn ei darddu o cyd, wy (gwy), dŵr, a lli, ffrwd, cymer ffrydiau: mae’r Wendraeth Fach a’r Wendraeth Fawr yn cymysgu eu dyfroedd mewn aber tua milltir o’r dref.")
CITES["t3b-coflein-kidwelly1258"] = dict(short=("Coflein", "Coflein"), t="Battle of Kidwelly, 1258 (NPRN 404729)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales, after Gildas Research for the Inventory of Historic Battlefields in Wales", "Comisiwn Brenhinol Henebion Cymru, ar ôl Gildas Research i Restr Meysydd Brwydrau Hanesyddol Cymru"),
    note=("An important victory for the Welsh against the forces of Patrick de Chaworth, seneschal of Carmarthen castle, one of several in Llywelyn ap Gruffudd’s campaigns in south-west Wales in 1257–8; the only source is the Breviate Chronicle: Llywelyn and all the men of the South came to Ystrad Tywi with a great army; the Welsh camped near Kidwelly; Maredudd ap Rhys and Patrick hastened from Carmarthen with many armed men and a mighty battle was fought; Maredudd was wounded near the bridge; at length the Welsh prevailed and the English fled to Carmarthen; among the dead was Dafydd ap Hywel, a nobleman of Arwystli, laid to rest at Strata Florida with great lamenting.",
          "Buddugoliaeth bwysig i’r Cymry yn erbyn lluoedd Patrick de Chaworth, distain castell Caerfyrddin, un o sawl buddugoliaeth yn ymgyrchoedd Llywelyn ap Gruffudd yn ne-orllewin Cymru yn 1257–8; yr unig ffynhonnell yw’r Cronicl Byr: daeth Llywelyn a holl wŷr y De i Ystrad Tywi gyda byddin fawr; gwersyllodd y Cymry ger Cydweli; brysiodd Maredudd ap Rhys a Patrick o Gaerfyrddin gyda llawer o wŷr arfog ac ymladdwyd brwydr nerthol; clwyfwyd Maredudd ger y bont; o’r diwedd y Cymry a orfu a ffodd y Saeson i Gaerfyrddin; ymhlith y meirw roedd Dafydd ap Hywel, uchelwr o Arwystli, a gladdwyd yn Ystrad Fflur gyda galar mawr."),
    url="https://coflein.gov.uk/en/site/404729", lang="en")

ADD["town-kidwelly"] = dict(en=[
    "## Cetgueli",
    "The name is very old: the Historia Brittonum writes it Cetgueli, and so does the Book of Llandaf. Henry Owen took it to be the land of the people of Cadwal, while others read it as the meeting of waters, for the Gwendraeth Fach and the Gwendraeth Fawr join in one estuary about a mile from the town.[[cite:t3b-morgan-kidwelly]]",
    "## The battle by the bridge, 1258",
    "In 1258 Llywelyn ap Gruffudd and the men of the South camped before Kidwelly. Patrick de Chaworth came out from Carmarthen with Maredudd ap Rhys and many armed men, and a mighty battle was fought near the bridge. At last the Welsh won the day, and their enemies fled back to Carmarthen. Among the fallen was Dafydd ap Hywel, a nobleman of Arwystli, who was laid to rest at Strata Florida with great lamenting.[[cite:t3b-coflein-kidwelly1258]]",
], cy=[
    "## Cetgueli",
    "Mae’r enw’n hen iawn: mae’r Historia Brittonum yn ei ysgrifennu’n Cetgueli, ac felly hefyd Llyfr Llandaf. Credai Henry Owen mai gwlad pobl Cadwal ydoedd, tra bo eraill yn ei ddarllen fel cymer dyfroedd, gan fod y Wendraeth Fach a’r Wendraeth Fawr yn ymuno mewn un aber tua milltir o’r dref.[[cite:t3b-morgan-kidwelly]]",
    "## Y frwydr wrth y bont, 1258",
    "Yn 1258 gwersyllodd Llywelyn ap Gruffudd a gwŷr y De o flaen Cydweli. Daeth Patrick de Chaworth allan o Gaerfyrddin gyda Maredudd ap Rhys a llawer o wŷr arfog, ac ymladdwyd brwydr nerthol ger y bont. O’r diwedd y Cymry a orfu, a ffodd eu gelynion yn ôl i Gaerfyrddin. Ymhlith y rhai a syrthiodd roedd Dafydd ap Hywel, uchelwr o Arwystli, a gladdwyd yn Ystrad Fflur gyda galar mawr.[[cite:t3b-coflein-kidwelly1258]]",
])


# ---------------------------------------------------------------- Haverfordwest
_morgan("t3b-morgan-hwest",
        "Haverfordwest: the Welsh is Hwlffordd, perhaps from hwyl, a sail, and ffordd, a way, a striking name for a place where the sea makes its way in; Haver may be a modification of the Norse hofn or the Welsh aber, ford perhaps from fjord, and west was probably added to tell it from ‘Haverford East’.",
        "Hwlffordd: efallai o hwyl a ffordd, enw trawiadol ar le y mae’r môr yn gwneud ei ffordd i mewn iddo; gall Haver fod yn addasiad o’r Norseg hofn neu’r Gymraeg aber, ford efallai o fjord, ac ychwanegwyd west, mae’n debyg, i’w gwahaniaethu oddi wrth ‘Haverford East’.")
_gerald("t3b-gerald-hwest", "I.11",
        "At Haverford a sermon was given by the archbishop and the word of God preached by the archdeacon (Gerald himself), and many soldiers and common people took the cross; it seemed wonderful that, though the archdeacon spoke in Latin and French, those who understood neither language were equally moved and flocked to the cross; Hoare’s notes: Haverfordwest is a considerable town on the Cleddau with an ancient castle, three churches and monastic remains; St Caradog, born of a good family in Brycheiniog, served Rhys, prince of South Wales, then gave his life to God; his last home was a hermitage at St Ismael in Rhos, in the parish of Haroldston near Haverfordwest, probably near Poorfield common, where there is a well called Caradoc’s Well, round which a fair with cakes and country games was held until a few years before; he died in 1124 and was buried with great honour in St Davids cathedral.",
        "Yn Hwlffordd pregethodd yr archesgob a chyhoeddodd yr archddiacon (Gerallt ei hun) air Duw, a chymerodd llawer o filwyr a gwerinwyr y groes; ymddangosai’n rhyfeddol, er i’r archddiacon siarad yn Lladin a Ffrangeg, fod y rhai na ddeallent yr un o’r ddwy iaith wedi’u cyffwrdd yr un fath ac wedi heidio at y groes; nodiadau Hoare: tref sylweddol ar y Cleddau yw Hwlffordd, gyda hen gastell, tair eglwys ac olion mynachaidd; gwasanaethodd Sant Caradog, a aned o deulu da ym Mrycheiniog, Rhys, tywysog Deheubarth, ac yna rhoddodd ei fywyd i Dduw; ei gartref olaf oedd meudwyfa yn Llanismel yn Rhos, ym mhlwyf Haroldston ger Hwlffordd, ger comin Poorfield mae’n debyg, lle mae ffynnon a elwir Ffynnon Garadog, y cynhelid ffair o’i chwmpas gyda chacennau a chwaraeon gwledig hyd ychydig flynyddoedd ynghynt; bu farw yn 1124 a’i gladdu gydag anrhydedd mawr yn eglwys gadeiriol Tyddewi.")

ADD["town-haverfordwest"] = dict(en=[
    "## Hwlffordd",
    "T. Morgan heard in Hwlffordd the words hwyl, a sail, and ffordd, a way: a fitting name for a place where the sea makes its way far inland. The English name may hold the Norse hofn, a haven, or the Welsh aber.[[cite:t3b-morgan-hwest]]",
    "## Gerald preaches the cross",
    "In 1188 Archbishop Baldwin preached at Haverford, and Gerald himself spoke after him, in Latin and in French. To everyone’s wonder, Gerald wrote, those who understood neither language were moved just the same, and flocked in great numbers to take the cross.[[cite:t3b-gerald-hwest]]",
    "## Caradog’s Well",
    "St Caradog, a man of a good family of Brycheiniog who had served Rhys, prince of South Wales, spent his last years as a hermit near the town, in the parish of Haroldston. He died in 1124 and was buried with great honour at St Davids, and near Poorfield common a spring called Caradog’s Well was long the place of a fair, with cakes and country games.[[cite:t3b-gerald-hwest]]",
], cy=[
    "## Hwlffordd",
    "Clywodd T. Morgan yn Hwlffordd y geiriau hwyl a ffordd: enw addas ar le y mae’r môr yn gwneud ei ffordd ymhell i mewn i’r tir. Gall yr enw Saesneg gynnwys y Norseg hofn, hafan, neu’r Gymraeg aber.[[cite:t3b-morgan-hwest]]",
    "## Gerallt yn pregethu’r groes",
    "Yn 1188 pregethodd yr Archesgob Baldwin yn Hwlffordd, a siaradodd Gerallt ei hun ar ei ôl, yn Lladin ac yn Ffrangeg. Er mawr ryfeddod, ysgrifennodd Gerallt, cafodd y rhai na ddeallent yr un o’r ddwy iaith eu cyffwrdd yr un fath, a heidio’n niferus i gymryd y groes.[[cite:t3b-gerald-hwest]]",
    "## Ffynnon Garadog",
    "Treuliodd Sant Caradog, gŵr o deulu da ym Mrycheiniog a fu’n gwasanaethu Rhys, tywysog Deheubarth, ei flynyddoedd olaf yn feudwy ger y dref, ym mhlwyf Haroldston. Bu farw yn 1124 a’i gladdu gydag anrhydedd mawr yn Nhyddewi, a ger comin Poorfield bu ffynnon a elwir Ffynnon Garadog yn fan ffair am amser maith, gyda chacennau a chwaraeon gwledig.[[cite:t3b-gerald-hwest]]",
])


# ---------------------------------------------------------------- Newtown
_morgan("t3b-morgan-newtown",
        "Newtown: a translation of the Welsh name Trefnewydd; its ancient name was Llanfair-yng-Nghedewain, but the large flannel manufactories built there made the place grow so fast that in 1832 the privileges of a corporation were bestowed on it, and henceforth it was called Newtown.",
        "Y Drenewydd: cyfieithiad o’r enw Cymraeg Trefnewydd; ei hen enw oedd Llanfair-yng-Nghedewain, ond gwnaeth y ffatrïoedd gwlanen mawr a godwyd yno i’r lle dyfu mor gyflym nes rhoi iddo freintiau corfforaeth yn 1832, ac o hynny ymlaen fe’i gelwid yn Drenewydd.")
CITES["t3b-rom-museum"] = dict(short=("Robert Owen Museum", "Amgueddfa Robert Owen"), t="Robert Owen Museum, Newtown",
    by=("Robert Owen Museum, Newtown", "Amgueddfa Robert Owen, y Drenewydd"),
    note=("Robert Owen (14 May 1771 – 17 November 1858) was born in Newtown and died there; he was the father of the worldwide co-operative movement and pioneered free education and better working conditions for all; the museum, in the timber-framed building opposite the Town Clock, tells how a saddler’s son from Newtown became one of the most famous social reformers and thinkers of his age.",
          "Ganwyd Robert Owen (14 Mai 1771 – 17 Tachwedd 1858) yn y Drenewydd a bu farw yno; ef oedd tad y mudiad cydweithredol byd-eang ac arloesodd addysg rad ac amodau gwaith gwell i bawb; mae’r amgueddfa, yn yr adeilad ffrâm bren gyferbyn â Chloc y Dref, yn adrodd sut y daeth mab cyfrwywr o’r Drenewydd yn un o ddiwygwyr a meddylwyr cymdeithasol enwocaf ei oes."),
    url="https://www.robertowenmuseum.co.uk/", lang="en")

ADD["town-newtown"] = dict(en=[
    "## Llanfair-yng-Nghedewain",
    "The town’s old name was Llanfair-yng-Nghedewain, St Mary’s church in Cedewain. T. Morgan wrote that its flannel mills made it grow so fast that in 1832 it was given the rights of a corporation, and after that it was called Newtown.[[cite:t3b-morgan-newtown]]",
    "## Owen comes home",
    "Robert Owen, father of the co-operative movement worldwide and a pioneer of free education, came back to the town of his birth and died here on 17 November 1858. His museum stands in the timber-framed building opposite the Town Clock.[[cite:t3b-rom-museum]]",
], cy=[
    "## Llanfair-yng-Nghedewain",
    "Hen enw’r dref oedd Llanfair-yng-Nghedewain, eglwys Fair yng Nghedewain. Ysgrifennodd T. Morgan i’w melinau gwlanen wneud iddi dyfu mor gyflym nes iddi gael hawliau corfforaeth yn 1832, ac wedi hynny fe’i gelwid yn Drenewydd.[[cite:t3b-morgan-newtown]]",
    "## Owen yn dod adref",
    "Daeth Robert Owen, tad y mudiad cydweithredol drwy’r byd ac arloeswr addysg rad, yn ôl i dref ei eni a bu farw yma ar 17 Tachwedd 1858. Saif ei amgueddfa yn yr adeilad ffrâm bren gyferbyn â Chloc y Dref.[[cite:t3b-rom-museum]]",
])


# ---------------------------------------------------------------- Pembroke
_gerald("t3b-gerald-pembroke", "I.12",
        "Chapter XII, Of Penbroch: the principal city of the province and the metropolis of Demetia stands on an oblong rocky height, reaching with two branches from Milford Haven, from which it took the name Penbroch, ‘the head of the estuary’; Gerald writes that as Demetia with its seven cantrefs is the fairest of all the lands of Wales, so Pembroke is the fairest part of Demetia; Gerald of Windsor, constable of the castle, married Nest, sister of Gruffudd, prince of South Wales, by whom he had an illustrious family.",
        "Pennod XII, Am Benfro: saif prif ddinas y dalaith a phrifddinas Dyfed ar fryncyn creigiog hirgul, yn ymestyn â dwy gangen o Aberdaugleddau, ac o hynny y cafodd yr enw Penbroch, ‘pen yr aber’; ysgrifenna Gerallt mai Dyfed, â’i saith cantref, yw’r decaf o holl wledydd Cymru, ac mai Penfro yw rhan decaf Dyfed; priododd Gerallt de Windsor, cwnstabl y castell, Nest, chwaer Gruffudd, tywysog Deheubarth, a chafodd ohoni deulu disglair.")

ADD["town-pembroke"] = dict(en=[
    "## The fairest part of Dyfed",
    "Gerald of Wales called Pembroke ‘the metropolis of Demetia’, set on a long rocky ridge reaching out from the waters of Milford Haven, and he read its name as Penbroch, ‘the head of the estuary’. Dyfed with its seven cantrefs, he wrote, is the fairest of all the lands of Wales, and Pembroke is the fairest part of Dyfed. Nest, sister of Gruffudd ap Rhys, prince of South Wales, married Gerald of Windsor, the constable of the castle, and from them, Gerald wrote, came an illustrious family of sons and daughters.[[cite:t3b-gerald-pembroke]]",
], cy=[
    "## Rhan decaf Dyfed",
    "Galwodd Gerallt Gymro Benfro yn ‘brifddinas Dyfed’, ar gefnen greigiog hir yn ymestyn o ddyfroedd Aberdaugleddau, a darllenodd ei henw fel Penbroch, ‘pen yr aber’. Dyfed â’i saith cantref, ysgrifennodd, yw’r decaf o holl wledydd Cymru, a Phenfro yw rhan decaf Dyfed. Priododd Nest, chwaer Gruffudd ap Rhys, tywysog Deheubarth, â Gerallt de Windsor, cwnstabl y castell, ac ohonynt hwy, ysgrifennodd Gerallt, y daeth teulu disglair o feibion a merched.[[cite:t3b-gerald-pembroke]]",
])


# ---------------------------------------------------------------- Cardigan
_morgan("t3b-morgan-cardigan",
        "Cardigan is a corruption of Ceredigion, the original name, so called after Ceredig son of Cunedda Wledig, who became its king about the end of the fourth century; it is also called Aberteifi, from the place of its county town at the estuary of the Teifi; Taf, the root, means spreading, and Teifi is the spreading or extending water.",
        "Llygriad o Geredigion, yr enw gwreiddiol, yw Cardigan, a enwyd ar ôl Ceredig fab Cunedda Wledig, a ddaeth yn frenin arni tua diwedd y bedwaredd ganrif; fe’i gelwir hefyd yn Aberteifi, o safle ei thref sirol wrth aber y Teifi; ystyr Taf, y gwreiddyn, yw ymledu, a Teifi yw’r dŵr sy’n ymledu neu’n ymestyn.")
_gerald("t3b-gerald-cardigan", "II.2–3",
        "The travellers slept at the monastery of St Dogmaels, where, and the next day at Aberteifi, they were handsomely entertained by Prince Rhys; on the Cemais side of the river, not far from the bridge, with the people gathered and Rhys and his two sons Maelgwn and Gruffudd present, the archbishop and the archdeacon preached, and many took the cross; one was the only son of an aged mother, who thanked Christ for giving her a son worthy of his service; the noble river Teifi abounds with the finest salmon, more than any other river of Wales.",
        "Cysgodd y teithwyr ym mynachlog Llandudoch, lle, a thrannoeth yn Aberteifi, y cawsant groeso hael gan y Tywysog Rhys; ar ochr Cemais i’r afon, heb fod ymhell o’r bont, gyda’r bobl wedi ymgynnull a Rhys a’i ddau fab Maelgwn a Gruffudd yno, pregethodd yr archesgob a’r archddiacon, a chymerodd llawer y groes; un ohonynt oedd unig fab hen fam, a ddiolchodd i Grist am roi iddi fab teilwng o’i wasanaeth; mae afon fonheddig Teifi’n llawn o’r eog gorau, mwy nag unrhyw afon arall yng Nghymru.")

ADD["town-cardigan"] = dict(en=[
    "## Ceredig’s land",
    "The English name Cardigan comes from Ceredigion, the land of Ceredig son of Cunedda Wledig, who became its king about the end of the fourth century. The Welsh name, Aberteifi, is the mouth of the Teifi, which Gerald of Wales called a noble river, richer in fine salmon than any other river of Wales.[[cite:t3b-morgan-cardigan,t3b-gerald-cardigan]]",
    "## The Lord Rhys welcomes Gerald",
    "In 1188 the Lord Rhys entertained Archbishop Baldwin and Gerald handsomely at Aberteifi. By the bridge, with Rhys and his sons Maelgwn and Gruffudd standing by, they preached the cross, and an aged mother whose only son took it thanked Christ for giving her a son worthy of His service.[[cite:t3b-gerald-cardigan]]",
], cy=[
    "## Gwlad Ceredig",
    "Daw’r enw Saesneg Cardigan o Geredigion, gwlad Ceredig fab Cunedda Wledig, a ddaeth yn frenin arni tua diwedd y bedwaredd ganrif. Yr enw Cymraeg, Aberteifi, yw aber y Teifi, a alwodd Gerallt Gymro yn afon fonheddig, yn gyfoethocach mewn eogiaid gwych nag unrhyw afon arall yng Nghymru.[[cite:t3b-morgan-cardigan,t3b-gerald-cardigan]]",
    "## Yr Arglwydd Rhys yn croesawu Gerallt",
    "Yn 1188 rhoddodd yr Arglwydd Rhys groeso hael i’r Archesgob Baldwin a Gerallt yn Aberteifi. Wrth y bont, gyda Rhys a’i feibion Maelgwn a Gruffudd yn sefyll gerllaw, pregethasant y groes, a diolchodd hen fam, wrth i’w hunig fab gymryd y groes, i Grist am roi iddi fab teilwng o’i wasanaeth.[[cite:t3b-gerald-cardigan]]",
])


# ---------------------------------------------------------------- Llandeilo
CITES["t3b-teilo-threebodies"] = dict(short=("Life of St Teilo (Book of Llandaf)", "Buchedd Teilo (Llyfr Llandaf)"), t="Vita Sancti Teliaui (Liber Landavensis), §18, ed. and trans. J. R. Guy",
    by=("The Cult of Saints in Wales project, 2023", "Prosiect Cwlt y Seintiau yng Nghymru, 2023"),
    note=("On the night of Teilo’s burial the three communities of Penally (by right of his ancestors’ burial), Llandeilo Fawr (where he had lived the solitary life on the bank of the Tywi and gloriously ended his life) and Llandaff (by right of the see) each claimed his body; they fasted and prayed, and in the morning an elder cried out that their prayers were heard: they saw three bodies, the same in size and in the beauty of the face, and each community returned home with a body and buried it with the greatest reverence.",
          "Ar noson claddu Teilo hawliodd tair cymuned ei gorff, Penalun (o hawl claddu ei hynafiaid), Llandeilo Fawr (lle bu’n byw’r bywyd unig ar lan Tywi ac yn diweddu ei oes yn ogoneddus) a Llandaf (o hawl yr esgobaeth); buont yn ymprydio a gweddïo, a’r bore wedyn gwaeddodd hynafgwr fod eu gweddïau wedi’u hateb: gwelsant dri chorff, yr un faint ac yr un mor brydferth eu hwyneb, ac aeth pob cymuned adref â chorff a’i gladdu gyda’r parch mwyaf."),
    url="https://saints.wales/wp-content/uploads/2023/01/TeliauiLL.pdf", lang="en")

ADD["town-llandeilo"] = dict(en=[
    "## Teilo’s three bodies",
    "The Life of St Teilo in the Book of Llandaf tells that on the night of his burial three churches claimed his body: Penally, where his fathers lay; Llandeilo Fawr, where he had lived beside the Tywi and ended his days; and Llandaf. They fasted and prayed, and in the morning they found three bodies, alike in every limb and in the beauty of the face, so each church carried one home and buried it with the greatest reverence.[[cite:t3b-teilo-threebodies]]",
], cy=[
    "## Tri chorff Teilo",
    "Mae Buchedd Sant Teilo yn Llyfr Llandaf yn adrodd i dair eglwys hawlio ei gorff ar noson ei gladdu: Penalun, lle gorweddai ei dadau; Llandeilo Fawr, lle bu’n byw ar lan Tywi ac yn gorffen ei ddyddiau; a Llandaf. Buont yn ymprydio a gweddïo, a’r bore wedyn cawsant dri chorff, yn debyg ym mhob aelod ac ym mhrydferthwch yr wyneb, felly cariodd pob eglwys un adref a’i gladdu gyda’r parch mwyaf.[[cite:t3b-teilo-threebodies]]",
])


# ---------------------------------------------------------------- Llandovery
_morgan("t3b-morgan-llandovery",
        "Llandovery: an anglicised form of Llanymddyfri, the church between waters, or Llanamddyfri, am in its sense of beyond, the church beyond the river; the Myvyrian calls it Llanymddywy; the town stands on the Tywi, where the Gwydderig and the Brân meet it, the Brân joining a little below the town; it is famous as the birthplace and home of Vicar Prichard, author of Canwyll y Cymry.",
        "Llanymddyfri: Llandovery yw’r ffurf Seisnigedig, ‘yr eglwys rhwng dyfroedd’, neu Llanamddyfri, am yn yr ystyr tu hwnt, yr eglwys tu hwnt i’r afon; mae’r Myvyrian yn ei galw’n Llanymddywy; saif y dref ar Dywi, lle mae’r Wydderig a’r Brân yn cwrdd â hi, y Brân yn ymuno ychydig islaw’r dref; mae’n enwog fel man geni a chartref y Ficer Prichard, awdur Canwyll y Cymry.")

ADD["town-llandovery"] = dict(en=[
    "## The church amid the waters",
    "Llanymddyfri means ‘the church amid the waters’, T. Morgan wrote, for the town stands by the Tywi where the Gwydderig and the Brân come to meet it. The Myvyrian Archaiology writes the name Llanymddywy.[[cite:t3b-morgan-llandovery]]",
], cy=[
    "## Yr eglwys rhwng y dyfroedd",
    "Ystyr Llanymddyfri yw ‘yr eglwys rhwng y dyfroedd’, ysgrifennodd T. Morgan, gan fod y dref yn sefyll ger Tywi lle daw’r Wydderig a’r Brân i’w chyfarfod. Mae’r Myvyrian Archaiology yn ysgrifennu’r enw’n Llanymddywy.[[cite:t3b-morgan-llandovery]]",
])


# ---------------------------------------------------------------- Tenby
_morgan("t3b-morgan-tenby",
        "Tenby: called in Welsh Dinbych-y-pysgod; pysgod, fish, is added to tell it from its namesake in North Wales; some hold the English name a corrupt form of the original dinbychan, the little fortification or camp.",
        "Dinbych-y-pysgod: ychwanegwyd pysgod i’w gwahaniaethu oddi wrth ei henw yng Ngogledd Cymru; mae rhai’n dal mai ffurf lygredig ar yr enw gwreiddiol, dinbychan, y gaer neu’r gwersyll bach, yw’r enw Saesneg.")

ADD["town-tenby"] = dict(en=[
    "## Dinbych of the fish",
    "Dinbych means a little fort, and the town is Dinbych-y-pysgod, ‘of the fish’, T. Morgan explained, to tell it from Denbigh, its namesake in the north. Some, he added, hold that the English Tenby is the old Welsh dinbych worn down.[[cite:t3b-morgan-tenby]]",
], cy=[
    "## Dinbych y pysgod",
    "Ystyr dinbych yw caer fach, a’r dref yw Dinbych-y-pysgod, eglurodd T. Morgan, i’w gwahaniaethu oddi wrth Ddinbych, ei henw yn y gogledd. Mae rhai, ychwanegodd, yn dal mai’r hen Gymraeg dinbych wedi treulio yw’r Saesneg Tenby.[[cite:t3b-morgan-tenby]]",
])
