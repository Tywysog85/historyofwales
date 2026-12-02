"""Castell Trefaldwyn, Montgomery Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a
ten-minute page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is
"montgomery-castle" (new in src/places2.py), so the page is place-montgomery-castle.html. The town has its own page,
town-montgomery.html, which is left as it was and linked from here.

The new sources for the whole Montgomery set (the castle, the Welsh taking of 1095, the Treaty of Montgomery and the
battle of 1644) are all kept here, prefix mg-: J. E. Lloyd's History of Wales, vol. II (1911); Brut y Tywysogion in the
site's library; the Anglo-Saxon Chronicle in Benjamin Thorpe's translation (1861); Samuel Lewis, A Topographical
Dictionary of Wales (1849, British History Online); A. G. Bradley, Owen Glyndwr (1901); J. R. Phillips, Memoirs of the
Civil War in Wales and the Marches (1874); The Autobiography of Edward, Lord Herbert of Cherbury, with Sidney Lee's
continuation (1886); Powys Heritage Online's Hendomen pages; and Cadw. The older keys (g02-, g05-, g07-, g11-, g72-,
g81-, b3e-, b3g-, b3h-, bt4-, k5-, cp-, t3e-, pt-, g69-) stay where they were and are reused.
House rules (EDITORIAL.md): the Welsh princes told proudly; Lord Herbert told for what he did. Left out: Lewis's hard
words for Llywelyn ab Iorwerth and for Madog, Lewis's "mischievous" for De Veritate, Lee's and Ernle's charges against
Lord Herbert in 1644, Phillips's remarks on his character, and Bradley's words against Owain and the Church."""
from person_long_common import src
from battle_long_chron1 import brut

LONG, CITES = {}, {}

_LL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LEWIS = "https://www.british-history.ac.uk/topographical-dict/wales/pp223-238"
_ASC = "https://archive.org/details/anglosaxonchron02thor"
_BRAD = "https://archive.org/details/owenglyndwrlasts00brad"
_PHIL1 = "https://archive.org/details/memoirsofcivilwa01philiala"
_PHIL2 = "https://archive.org/details/memoirsofcivilwa02philiala"
_LEE = "https://archive.org/details/autobiographyof00herb"
_POWYS = "https://history.powys.org.uk/history/montgom/domen1.html"
_CADW = "https://cadw.gov.wales/visit/places-to-visit/montgomery-castle"

_LL_BY = ("John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
          "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS_BY = ("Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online")
_PHIL_BY = ("John Roland Phillips, Longmans, Green, London, 1874; Internet Archive",
            "John Roland Phillips, Longmans, Green, Llundain, 1874; Internet Archive")
_LEE_BY = ("Edward, Lord Herbert of Cherbury, ed. Sidney L. Lee, John C. Nimmo, London, 1886; Internet Archive",
           "Edward, Arglwydd Herbert o Cherbury, gol. Sidney L. Lee, John C. Nimmo, Llundain, 1886; Internet Archive")


def _ll(key, pages, en, cy):
    CITES[key] = src("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
                     f"A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, {pages}",
                     _LL_BY[0], _LL_BY[1], en, cy, url=_LL)


def _lewis(key, en, cy):
    CITES[key] = src("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
                     "A Topographical Dictionary of Wales, ‘Montgomery’", _LEWIS_BY[0], _LEWIS_BY[1], en, cy, url=_LEWIS)


def _lee(key, pages, en, cy):
    CITES[key] = src("Herbert, Autobiography (ed. Lee)", "Herbert, Autobiography (gol. Lee)",
                     f"The Autobiography of Edward, Lord Herbert of Cherbury, with a continuation of the life, {pages}",
                     _LEE_BY[0], _LEE_BY[1], en, cy, url=_LEE)


def _phil(key, vol, pages, en, cy):
    CITES[key] = src("Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
                     f"Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. {vol}, {pages}",
                     _PHIL_BY[0], _PHIL_BY[1], en, cy, url=_PHIL1 if vol == "I" else _PHIL2)


# ---------- J. E. Lloyd ----------
_ll("mg-lloyd-roger", "pp. 388–390",
    "Roger Montgomery, the friend and counsellor of the Conqueror, was made Earl of Shrewsbury about 1071 and ruled the shire "
    "almost as freely as a palatine earl, with nearly all its leading men his vassals; he restored Chirbury, the church centre "
    "of a wide region, and not far off, ‘in the border forest which three English thegns had used as a great chase, built a "
    "castle to which he gave the name of the family seat in Normandy’; the new Montgomery became at once the starting-point "
    "of attacks on Welsh land, and Ceri and Cydewain lay at the earl’s mercy.",
    "Gwnaed Roger de Montgomery, cyfaill a chynghorwr y Concwerwr, yn Iarll Amwythig tua 1071, a rheolodd y sir bron mor "
    "rhydd ag iarll palatin, gyda bron pob un o’i phrif wŷr yn ddeiliaid iddo; adferodd Chirbury, canolfan eglwysig ardal "
    "eang, a heb fod ymhell, yn fforest y ffin a fu’n helfa fawr i dri thegn Seisnig, cododd gastell a roddodd iddo enw sedd y "
    "teulu yn Normandi; daeth y Drefaldwyn newydd ar unwaith yn fan cychwyn ymosodiadau ar dir Cymru, ac roedd Ceri a "
    "Chedewain ar drugaredd yr iarll.")
_ll("mg-lloyd-1102", "pp. 411–414",
    "In 1098 Robert of Bellême succeeded his brother as Earl of Shrewsbury; the fall of the house of Montgomery ‘in the height "
    "of its power and glory’ gave Powys an advantage for a few years; by 1102 the house of Montgomery had been overthrown and "
    "Arnulf resigned Pembroke to the king.",
    "Yn 1098 olynodd Robert de Bellême ei frawd yn Iarll Amwythig; rhoddodd cwymp tŷ Montgomery ‘ar anterth ei rym a’i "
    "ogoniant’ fantais i Bowys am rai blynyddoedd; erbyn 1102 roedd tŷ Montgomery wedi’i fwrw i lawr ac ildiodd Arnulf "
    "Benfro i’r brenin.")
_ll("mg-lloyd-baldwin", "p. 494, note 32",
    "In 1152 Llywelyn, son of Madog ap Maredudd, slew Stephen, son of Baldwin, the lord of Montgomery, ‘a castle which Henry "
    "I. had given to Baldwin de Bollers before 1121 … and which thus obtained its Welsh name of Castell Baldwyn’; ‘Tre "
    "Faldwyn, which is properly the vill and not the castle, came into use later’.",
    "Yn 1152 lladdodd Llywelyn, mab Madog ap Maredudd, Stephen fab Baldwin, arglwydd Trefaldwyn, castell a roddodd Harri I i "
    "Baldwin de Bollers cyn 1121, ac felly y cafodd ei enw Cymraeg, Castell Baldwyn; daeth Tre Faldwyn, sef y dref ac nid y "
    "castell, i arfer yn ddiweddarach.")
_ll("mg-lloyd-newmont", "pp. 661–662, notes 41 and 43",
    "Henry III was at Montgomery from 30 September to 11 October 1223; ‘the rolls are full for the next few months of "
    "references to building operations, etc., at Montgomery’, and the emphasis on its being New Montgomery ‘leaves no doubt "
    "that the former castle and town stood elsewhere, probably at Hen Domen’; Robert ap Madog, a Welsh tenant of the honour "
    "of Montgomery, fought for Llywelyn in 1223.",
    "Roedd Harri III yn Nhrefaldwyn o 30 Medi hyd 11 Hydref 1223; mae’r rholiau’n llawn am y misoedd nesaf o sôn am waith "
    "adeiladu yn Nhrefaldwyn, ac mae’r pwyslais ar mai Trefaldwyn Newydd oedd hi yn dangos yn ddi-os fod yr hen gastell a’r "
    "dref mewn lle arall, yn Hen Domen yn ôl pob tebyg; ymladdodd Robert ap Madog, tenant Cymreig ar anrhydedd Trefaldwyn, "
    "dros Lywelyn yn 1223.")
_ll("mg-lloyd-hubert", "pp. 667 and 672",
    "On 27 April 1228 Hubert de Burgh was granted the castle and lordship of Montgomery, which had been in the king’s hands "
    "since 1223, ‘a very strong border fortress’; Hubert was already a Welsh marcher lord through Grosmont, Skenfrith and "
    "White Castle, ‘and in 1223 he had added to these the castle and honour of Montgomery’.",
    "Ar 27 Ebrill 1228 rhoddwyd castell ac arglwyddiaeth Trefaldwyn i Hubert de Burgh, a fu yn nwylo’r brenin er 1223, caer "
    "gref iawn ar y ffin; roedd Hubert eisoes yn arglwydd yn y Mers drwy’r Grysmwnt, Ynysgynwraidd a’r Castell Gwyn, ac yn "
    "1223 ychwanegodd gastell ac anrhydedd Trefaldwyn atynt.")
_ll("mg-lloyd-1259", "pp. 726, 728 and 735",
    "The truce of 1259 was arranged with Llywelyn by royal commissioners on 25 June ‘at Rhyd Chwima, the “ford of "
    "Montgomery,” which witnessed so many compacts of the kind’; on 22 August 1260 his commissioners, the bishop of Bangor "
    "and the abbot of Aberconwy, met the king’s at the ford and the truce was renewed for two years; in the summer of 1264 "
    "Llywelyn joined Earl Simon in a campaign that ended in a submission of the marchers at Montgomery.",
    "Trefnwyd cadoediad 1259 â Llywelyn gan gomisiynwyr y brenin ar 25 Mehefin yn Rhyd Chwima, ‘rhyd Trefaldwyn’, a welodd "
    "gynifer o gytundebau o’r fath; ar 22 Awst 1260 cyfarfu ei gomisiynwyr ef, esgob Bangor ac abad Aberconwy, â rhai’r "
    "brenin wrth y rhyd ac adnewyddwyd y cadoediad am ddwy flynedd; yn haf 1264 ymunodd Llywelyn â’r Iarll Simon mewn "
    "ymgyrch a ddaeth i ben pan ymostyngodd y Mers yn Nhrefaldwyn.")
_ll("mg-lloyd-1267b", "pp. 738–739, with notes 108–114",
    "Cardinal Ottobon, the papal legate, arrived in England on 29 October 1265 and hoped to arbitrate between ‘the two "
    "peoples’; on 15 May 1266 Roger Mortimer was signally defeated in an attempt to occupy Brycheiniog; Llywelyn ‘had built "
    "up for himself a power which could stand alone’; in the autumn of 1267 ‘the eleven years’ war was at last closed’: Henry "
    "and the cardinal at Shrewsbury, after a month’s negotiation, agreed on 25 September to terms which met Llywelyn’s wishes; "
    "on the 29th ‘the prince of Wales did homage and swore fealty at Rhyd Chwima, the ford of Montgomery’, and Ottobon, "
    "‘greatly rejoicing’ at the reconciliation of the king and this ‘great and puissant member of the English realm’, issued "
    "a document embodying the compact; the cardinal had authority to arrange a peace on 21 September; Archbishop Peckham "
    "later spoke of the peace as made at ‘Rhydchwima’.",
    "Cyrhaeddodd y Cardinal Ottobon, llegad y Pab, Loegr ar 29 Hydref 1265 gan obeithio cymodi rhwng ‘y ddwy bobl’; ar 15 "
    "Mai 1266 trechwyd Roger Mortimer yn llwyr wrth geisio meddiannu Brycheiniog; roedd Llywelyn wedi codi iddo’i hun rym a "
    "allai sefyll ar ei ben ei hun; yn hydref 1267 daeth rhyfel yr un mlynedd ar ddeg i ben o’r diwedd: cytunodd Harri a’r "
    "cardinal yn Amwythig, wedi mis o drafod, ar 25 Medi ar delerau a oedd wrth fodd Llywelyn; ar y 29ain gwnaeth tywysog "
    "Cymru wrogaeth a thyngu llw yn Rhyd Chwima, rhyd Trefaldwyn, a chyhoeddodd Ottobon, yn llawenhau’n fawr, ddogfen yn "
    "gosod y cytundeb allan; cafodd y cardinal awdurdod i drefnu heddwch ar 21 Medi; soniodd yr Archesgob Peckham yn "
    "ddiweddarach am yr heddwch fel un a wnaed yn ‘Rhydchwima’.")
_ll("mg-lloyd-1267c", "pp. 740–741",
    "The foremost concession was the crown’s acknowledgment of Llywelyn’s right to bear the title of prince of Wales, "
    "confirmed to him and his heirs, carrying feudal overlordship over the other chieftains of the Welsh race save Maredudd "
    "ap Rhys; the four cantrefs of the Perfeddwlad were resigned to him; Gruffudd ap Gwenwynwyn kept the land he had held as "
    "the king’s ally; Llywelyn the Great had held places such as Cardigan and Montgomery, but had no such position along "
    "the southern march, from Kerry to Crickhowel, and ‘was but prince of North Wales and his claim to lordship in the South "
    "… was never formally recognised by the crown’; the son of Gruffudd ‘might well be pardoned for thinking that he had "
    "raised his country to a state of security and well-being unknown before’.",
    "Y consesiwn pennaf oedd cydnabod gan y goron hawl Llywelyn i ddwyn y teitl tywysog Cymru, wedi’i gadarnhau iddo ef a’i "
    "etifeddion, gydag arglwyddiaeth ffiwdal dros benaethiaid eraill y genedl Gymreig ac eithrio Maredudd ap Rhys; "
    "ildiwyd pedwar cantref y Berfeddwlad iddo; cadwodd Gruffudd ap Gwenwynwyn y tir a ddaliodd fel cynghreiriad y brenin; "
    "bu Llywelyn Fawr yn dal lleoedd fel Aberteifi a Threfaldwyn, ond nid oedd ganddo’r fath safle ar hyd y gororau deheuol, "
    "o Geri i Grucywel, ac nid oedd ond tywysog Gogledd Cymru, heb i’r goron erioed gydnabod ei hawl yn y De; gellid maddau "
    "i fab Gruffudd am feddwl iddo godi ei wlad i gyflwr o ddiogelwch a llwyddiant na welwyd ei debyg o’r blaen.")
_ll("mg-lloyd-peace", "pp. 741–743",
    "‘From the coming of the Normans to the Peace of Montgomery, Wales had never been under the rule of a single prince, and "
    "the nine years of Llywelyn’s tenure of unchallenged power are, therefore, full of interest as a picture of what might "
    "have been the history of the country for generations had the fates looked with a kindlier eye upon Welsh "
    "independence’; Goronwy ab Ednyfed, seneschal of Gwynedd, attested the Scottish agreement, the Treaty of Pipton and the "
    "Peace of Montgomery, and died on 17 October 1268, mourned by Bleddyn Fardd and the Little Poet as ‘the buttress of "
    "Gwynedd’; his brother Tudur followed him as ‘steward of Wales’; Einion ap Caradog, often in the prince’s business, "
    "seems to have been lord of Penychen in Eifionydd.",
    "‘O ddyfodiad y Normaniaid hyd Heddwch Trefaldwyn, ni fu Cymru erioed dan un tywysog’, a naw mlynedd grym diwrthwynebiad "
    "Llywelyn sy’n ddarlun o’r hyn a allasai fod yn hanes y wlad am genedlaethau pe bai’r dynged wedi edrych yn garedicach ar "
    "annibyniaeth Cymru; tystiodd Goronwy ab Ednyfed, distain Gwynedd, i’r cytundeb â’r Albanwyr, Cytundeb Pipton a Heddwch "
    "Trefaldwyn, a bu farw ar 17 Hydref 1268, wedi’i alaru gan Fleddyn Fardd a’r Prydydd Bychan fel ‘post Gwynedd’; dilynodd "
    "ei frawd Tudur ef fel ‘distain Cymru’; ymddengys mai Einion ap Caradog, a fu’n aml ar neges y tywysog, oedd arglwydd "
    "Penychen yn Eifionydd.")

# ---------- Brut y Tywysogion, in the site's library ----------
CITES["mg-brut-1263"] = brut("1241-1282", "the year 1263",
    "A little before Easter John Lestrange the younger, then bailiff of Castell Baldwin, made a night attack with a great "
    "force on Ceri and Cydewain and gathered great spoil; the Welsh pursued and slew of the English that day ‘upwards of "
    "twelve hundred’, in the fields and in the barn of Aber Miwl, which Lestrange then burned.",
    "Ychydig cyn y Pasg gwnaeth Ion Ystrang ieuanc, beili Castell Baldwin ar y pryd, gyrch nos â llu mawr ar Geri a "
    "Chedewain a chasglu anrhaith fawr; ymlidiodd y Cymry hwy a lladd o’r Saeson y diwrnod hwnnw dros ddeuddeg cant, ar y "
    "meysydd ac yn ysgubor Aber Miwl, a llosgodd Ystrang yr ysgubor wedyn.")
CITES["mg-brut-1267"] = brut("1241-1282", "the year 1267",
    "On the feast of Pope Calixtus peace was confirmed between King Henry and Llywelyn ap Gruffudd by Octobonus, the pope’s "
    "legate, as arbitrator between them ‘at Castle Baldwin’; Llywelyn promised the king thirty thousand marks; the king "
    "granted that he should have the homage of all the barons of Wales, who should hold under him for ever, ‘and they were "
    "thenceforth to be called princes of Wales’; the king confirmed his charter to Llywelyn and his heirs under his seal and "
    "the legate’s, ‘and that was established by the authority of the pope’.",
    "Ar ŵyl y Pab Calixtus cadarnhawyd heddwch rhwng y Brenin Harri a Llywelyn ap Gruffudd gan Octobonus, legad y Pab, yn "
    "gymodwr rhyngddynt ‘yg kastell Baldwin’; addawodd Llywelyn ddeng mil ar hugain o farciau i’r brenin; caniataodd y brenin "
    "iddo gael gwrogaeth holl farwniaid Cymru, i ddal eu tir oddi tano am byth, ‘ac eu galw yn dywyssogyon Kymry o hynny "
    "allan’; cadarnhaodd y brenin ei siarter i Lywelyn a’i etifeddion dan ei sêl ef a sêl y legad, a sefydlwyd hynny drwy "
    "awdurdod y Pab.")
CITES["mg-brut-1276"] = brut("1241-1282", "the year 1276",
    "About Candlemas the king held a council at Worcester and set three armies against Wales: one at Chester, led by the king "
    "himself; another ‘for Castle Baldwin, led by the earl of Lincoln and Roger Mortimer’, with Gruffudd ap Gwenwynwyn; and "
    "the third at Carmarthen and Ceredigion under Pain of Chaworth.",
    "Tua gŵyl Fair y Canhwyllau cynhaliodd y brenin gyngor yng Nghaerwrangon a gosod tri llu yn erbyn Cymru: un yng Nghaer, "
    "a’r brenin ei hun yn ei flaen; un arall ‘y gastell Baldwin’, dan iarll Lincoln a Roger Mortimer, gyda Gruffudd ap "
    "Gwenwynwyn; a’r trydydd yng Nghaerfyrddin a Cheredigion dan Pain de Chaworth.")

# ---------- the Anglo-Saxon Chronicle ----------
CITES["mg-asc-1095"] = src("Anglo-Saxon Chronicle (Thorpe)", "Cronicl yr Eingl-Sacsoniaid (Thorpe)",
    "The Anglo-Saxon Chronicle, according to the several original authorities, vol. II: translation, the year 1095, pp. 362–363",
    "ed. and trans. Benjamin Thorpe (Rolls Series, London, 1861); Internet Archive",
    "gol. a chyf. Benjamin Thorpe (Cyfres y Rolls, Llundain, 1861); Internet Archive",
    "While the king was besieging Earl Robert at Bamburgh ‘it became known to the king that the Welshmen in Wales had "
    "demolished a castle called Montgomery, and slain earl Hugh’s men who had to hold it’; he levied a second army, went "
    "into Wales after Michaelmas and divided his force, which came together at Snowdon on All Hallows; ‘But the Welsh went "
    "constantly before into mountains and moors, so that it was impossible to come at them’, and the king turned home.",
    "Tra oedd y brenin yn gwarchae ar yr Iarll Robert yn Bamburgh daeth yn hysbys iddo fod y Cymry yng Nghymru wedi chwalu "
    "castell o’r enw Montgomery a lladd gwŷr yr iarll Hugh a oedd yn ei ddal; cododd ail fyddin, aeth i Gymru wedi gŵyl "
    "Fihangel a rhannu ei lu, a ddaeth ynghyd yn Eryri ar Ŵyl yr Holl Saint; ond âi’r Cymry o hyd o’u blaen i’r mynyddoedd "
    "a’r rhosydd, fel nad oedd modd dod atynt, a throdd y brenin adref.", url=_ASC)

# ---------- Samuel Lewis ----------
_lewis("mg-lewis-1095",
       "Lewis gives the ancient name as Trê Valdwyn, ‘Baldwyn’s town’, from a castle and town built by a Norman named "
       "Baldwyn; Roger de Montgomery seized the castle and town, strengthened the castle and walled the town, and was "
       "counted their second founder, so that they were called the castle and town of Montgomery; in the following year "
       "the Welsh took the castle by surprise; after the king’s campaign the Welsh laid siege to it, ‘at that time … "
       "considered the strongest and best fortified of any in the Marches’, made breaches in the walls by undermining them, "
       "and carried it by storm; in 1114 Owain, brother of Gruffudd ap Rhys, was held prisoner there, escaped, and fled to "
       "the court of Gruffudd ap Cynan.",
       "Rhydd Lewis yr hen enw fel Trê Valdwyn, ‘tref Baldwyn’, o gastell a thref a godwyd gan Norman o’r enw Baldwyn; "
       "cipiodd Roger de Montgomery y castell a’r dref, cryfhau’r castell a chodi mur am y dref, a’i gyfrif yn ail sylfaenydd "
       "iddynt, fel y galwyd hwy’n gastell a thref Montgomery; y flwyddyn ganlynol cipiodd y Cymry’r castell yn ddirybudd; "
       "wedi ymgyrch y brenin gwarchaeodd y Cymry arno, y cryfaf a’r gorau ei amddiffynfeydd yn y Mers ar y pryd, gwneud "
       "bylchau yn y muriau drwy gloddio odanynt, a’i gymryd drwy ruthr; yn 1114 carcharwyd Owain, brawd Gruffudd ap Rhys, "
       "yno, a dihangodd at lys Gruffudd ap Cynan.")
_lewis("mg-lewis-1228",
       "In 1223 Henry III rebuilt the castle of Montgomery ‘in a situation better adapted to check the incursions of the "
       "Welsh’, on a site whose natural strength made it ‘at that time impregnable’, and gave its custody to Hubert de Burgh "
       "with 200 marks a year, more in time of war; in 1228 the garrison tried to open a road through the forest, a tract "
       "fifteen miles long that sheltered the Welsh; the Welsh fell on them, drove them back into the castle and laid siege to "
       "it, and raised the siege when Henry came; the king burned a way through the woods to a house of white monks in the "
       "Vale of Kerry, and on its site Hubert began a castle, which the army laboured at for three months while the Welsh "
       "cut off its convoys and foragers; at last Henry made peace with Llywelyn ab Iorwerth, and the fortress was to be "
       "levelled.",
       "Yn 1223 ailgododd Harri III gastell Trefaldwyn mewn lle a weddai’n well i atal cyrchoedd y Cymry, ar safle a’i gwnâi’n "
       "anorchfygol bryd hynny, a rhoi ei ofal i Hubert de Burgh am 200 marc y flwyddyn, a mwy adeg rhyfel; yn 1228 ceisiodd y "
       "gwarchodlu agor ffordd drwy’r fforest, darn pymtheng milltir o hyd a gysgodai’r Cymry; ymosododd y Cymry arnynt, eu "
       "gyrru’n ôl i’r castell a gwarchae arno, a chodi’r gwarchae pan ddaeth Harri; llosgodd y brenin ffordd drwy’r coed at "
       "dŷ’r mynaich gwynion yn Nyffryn Ceri, ac ar ei safle dechreuodd Hubert gastell, y bu’r fyddin wrthi’n ei godi am dri "
       "mis tra torrai’r Cymry ei chyflenwadau a’i chwilotwyr; yn y diwedd gwnaeth Harri heddwch â Llywelyn ab Iorwerth, a’r "
       "gaer i’w bwrw i’r llawr.")
_lewis("mg-lewis-1231",
       "In 1231 Welsh prisoners taken by the garrison of Montgomery were, by Hubert de Burgh’s command, beheaded and their "
       "heads sent to the king; Llywelyn ab Iorwerth laid waste the March, took the castle of Montgomery and burned it; when "
       "the English recovered it, he camped near by on a meadow with a deep morass in it and sent a monk of Abbey Cwm Hir to "
       "tell the garrison that he had only a small force; a party of horse rode out, the Welsh fell back into a wood, and the "
       "horsemen plunged into the morass, where the Welsh overcame them with their spears; when Henry came he burned the "
       "abbey’s grange, and the abbot saved the abbey by paying 300 marks.",
       "Yn 1231 torrwyd pennau carcharorion Cymreig a ddaliwyd gan warchodlu Trefaldwyn, ar orchymyn Hubert de Burgh, ac "
       "anfonwyd y pennau i’r brenin; anrheithiodd Llywelyn ab Iorwerth y Mers, cipio castell Trefaldwyn a’i losgi; pan "
       "adenillodd y Saeson ef, gwersyllodd gerllaw ar ddôl a chors ddofn ynddi ac anfon mynach o Abaty Cwm Hir i ddweud wrth "
       "y gwarchodlu mai llu bychan oedd ganddo; marchogodd mintai allan, ciliodd y Cymry i goedwig, a suddodd y marchogion "
       "i’r gors, lle trechodd y Cymry hwy â’u gwaywffyn; pan ddaeth Harri llosgodd ysgubor yr abaty, ac achubodd yr abad yr "
       "abaty drwy dalu 300 marc.")
_lewis("mg-lewis-later",
       "Truces with Llywelyn ap Gruffudd were ratified at the ford of Montgomery in 1259 and after; Montgomery Castle, with "
       "other fortresses, was ceded to Llywelyn by Simon de Montfort, under the king’s sanction, in 1265; Edward I granted "
       "Bogo de Knovill, constable of the castle, timber from his forest of Corndon to repair the walls and ditches of the "
       "town and castle, and Edward III granted a toll for seven years for the same purpose on goods sold at market, "
       "squirrels’ skins among them; in 1354 the castle was held by the Mortimers, Earls of March, and passed by marriage to "
       "the house of York and so to the crown; it seems to have been held as stewards of the crown by the ancestors of Lord "
       "Herbert of Chirbury and to have been the family’s principal residence; after 1644 the castle was dismantled by order "
       "of Parliament, and Lord Herbert received compensation.",
       "Cadarnhawyd cadoediadau â Llywelyn ap Gruffudd wrth ryd Trefaldwyn yn 1259 ac wedyn; ildiwyd Castell Trefaldwyn, gyda "
       "chaerau eraill, i Lywelyn gan Simon de Montfort, gyda sêl bendith y brenin, yn 1265; rhoddodd Edward I bren o’i fforest "
       "yn Corndon i Bogo de Knovill, cwnstabl y castell, i drwsio muriau a ffosydd y dref a’r castell, a rhoddodd Edward III "
       "doll am saith mlynedd i’r un diben ar nwyddau a werthid yn y farchnad, crwyn gwiwerod yn eu plith; yn 1354 daliai’r "
       "Mortimeriaid, ieirll y Mers, y castell, ac aeth drwy briodas i dŷ Iorc ac felly i’r goron; ymddengys i hynafiaid yr "
       "Arglwydd Herbert o Chirbury ei ddal fel stiwardiaid y goron ac mai dyma brif gartref y teulu; wedi 1644 datgymalwyd y "
       "castell ar orchymyn y Senedd, a chafodd yr Arglwydd Herbert iawndal.")
_lewis("mg-lewis-town",
       "Henry III’s charter, in the eleventh year of his reign, made Montgomery a free borough with freedom from toll "
       "throughout his lands, a Thursday market and two fairs; in the fifty-first year, at the instance of his son Edward, he "
       "freed the burgesses from murage throughout England; the town walls were flanked by round and square towers and had "
       "four gates, ‘Arthur’s, Cedewen, Ceri (or Kerry), and Chirbury’; Black Hall, ‘once the hospitable mansion of the "
       "Herberts’, was burned, and the lodge in Lymore Park was enlarged for the family; in the church is the monument of "
       "Richard Herbert, father of Lord Herbert, with his effigy in armour and his wife beside him, and their children "
       "kneeling; the county gaol was built of stone from the rock on which the castle stood.",
       "Gwnaeth siarter Harri III, yn unfed flwyddyn ar ddeg ei deyrnasiad, Drefaldwyn yn fwrdeistref rydd heb doll drwy ei "
       "holl diroedd, gyda marchnad ar ddydd Iau a dwy ffair; yn y flwyddyn hanner cant ac un, ar gais ei fab Edward, "
       "rhyddhaodd y bwrdeisiaid rhag tâl murio drwy Loegr gyfan; roedd tyrau crwn a sgwâr ar fur y dref a phedwar porth, "
       "porth Arthur, Cedewen, Ceri a Chirbury; llosgwyd y Neuadd Ddu, hen blasty croesawgar teulu Herbert, ac ehangwyd y "
       "porthordy ym Mharc Lymore i’r teulu; yn yr eglwys mae cofeb Richard Herbert, tad yr Arglwydd Herbert, a’i ddelw mewn "
       "arfwisg a’i wraig wrth ei ochr, a’u plant ar eu gliniau; codwyd carchar y sir o gerrig o’r graig y safai’r castell "
       "arni.")
_lewis("mg-lewis-ruins",
       "Of the castle there were only ‘some inconsiderable remains’, chiefly the fragment of a tower at the south-western angle "
       "and low walls; it stood at the end of a long, very steep ridge on the north side of the town, ‘defended by four deep "
       "fosses cut in the solid rock, anciently crossed by drawbridges’; a labourer once found silver spoons among fallen "
       "walls, and old weapons, broken swords, arrow-heads and cannon-balls had been found; below the hill, on the road to "
       "Garthmill, a moated site with a mound was thought to be the first castle; Offa’s Dyke runs about half a mile below "
       "the town; from the hills the view reaches the Vale of Severn, Powis Castle, Pumlumon, Cadair Idris and the Arans.",
       "Nid oedd o’r castell ond ychydig weddillion, yn bennaf darn o dŵr ar y gornel dde-orllewinol a muriau isel; safai ym "
       "mhen draw crib hir, serth iawn ar ochr ogleddol y dref, wedi’i amddiffyn gan bedair ffos ddofn wedi’u naddu o’r graig "
       "solet, gyda phontydd codi drostynt gynt; cafodd gweithiwr lwyau arian ymhlith muriau a syrthiodd, a chafwyd hen arfau, "
       "cleddyfau toredig, pennau saethau a pheli canon; islaw’r bryn, ar y ffordd i Arthmyl, credid mai safle â ffos a "
       "thwmpath oedd y castell cyntaf; mae Clawdd Offa tua hanner milltir islaw’r dref; o’r bryniau gwelir Dyffryn Hafren, "
       "Castell Powys, Pumlumon, Cadair Idris a’r Aran.")
_lewis("mg-lewis-herberts",
       "Edward Herbert, Baron of Chirbury, owner and governor of Montgomery Castle, was the author of memoirs of his life, "
       "De Veritate and the History of the Life and Reign of Henry VIII; his younger brother George Herbert, ‘also born in "
       "Montgomery Castle, the family abode’, was so popular a poet that by Izaak Walton’s time twenty thousand copies of The "
       "Temple had been sold, and his holiness of life was such, in his brother’s words, ‘that about Salisbury, where he "
       "lived beneficed for many years, he was little less than sainted’.",
       "Roedd Edward Herbert, Barwn Chirbury, perchennog a llywodraethwr Castell Trefaldwyn, yn awdur atgofion ei fywyd, De "
       "Veritate a hanes bywyd a theyrnasiad Harri VIII; ganwyd ei frawd iau George Herbert hefyd yng Nghastell Trefaldwyn, "
       "cartref y teulu, a bu mor boblogaidd fel bardd nes gwerthu ugain mil o gopïau o The Temple erbyn dyddiau Izaak Walton, "
       "ac roedd ei fuchedd mor sanctaidd, yng ngeiriau ei frawd, nes ei fod bron yn sant o gwmpas Salisbury, lle bu’n "
       "offeiriad am flynyddoedd lawer.")

# ---------- Powys Heritage Online, Hendomen ----------
CITES["mg-powys-hendomen"] = src("Powys Heritage Online", "Powys Heritage Online",
    "Hendomen: the Motte and Bailey Castle at Montgomery, pages 1, 3 and 4",
    "H. N. Oliver, Powys Heritage Online (Powys County Archives)", "H. N. Oliver, Powys Heritage Online (Archifau Sir Powys)",
    "Before the castle the land was ‘a hunting ground in the wilderness’, held in Domesday by three thegns, Sennar, Oslac "
    "and Azor; Roger de Montgomery built the timber castle some time after 1070 as a forward outpost from Shrewsbury, with "
    "some dozen smaller mottes in the vale between Caus and Hendomen; excavation began in 1960 under Philip Barker and Robert "
    "Higham and went on for some thirty years; Roger died in July 1094; in 1095 the Welsh attacked and the garrison was "
    "killed; after the fall of Robert of Bellême in 1102 the de Boulers held the motte until 1207; the first, Baldwin, gave "
    "his name, in Welsh Maldwyn, to the new town and to the county, which came into being in 1535, the only county in the "
    "United Kingdom with a Norman name; in 1215 the area was again in Welsh hands; St Nicholas church was built 1223–1227.",
    "Cyn y castell, ‘tir hela yn yr anialwch’ oedd y fro, yn nwylo tri thegn yn Llyfr Domesday, Sennar, Oslac ac Azor; cododd "
    "Roger de Montgomery y castell pren rywbryd wedi 1070 fel gwylfa flaen o Amwythig, gyda rhyw ddwsin o fwntiau llai yn y "
    "dyffryn rhwng Caus a Hen Domen; dechreuodd y cloddio yn 1960 dan Philip Barker a Robert Higham a pharhau am ryw ddeng "
    "mlynedd ar hugain; bu farw Roger ym mis Gorffennaf 1094; yn 1095 ymosododd y Cymry a lladdwyd y gwarchodlu; wedi cwymp "
    "Robert de Bellême yn 1102 daliodd teulu de Boulers y mwnt hyd 1207; rhoddodd y cyntaf, Baldwin, ei enw, Maldwyn yn "
    "Gymraeg, i’r dref newydd ac i’r sir, a ddaeth i fod yn 1535, yr unig sir yn y Deyrnas Unedig ag enw Normanaidd; yn "
    "1215 roedd y fro yn nwylo’r Cymry eto; codwyd eglwys Sant Nicolas 1223–1227.", url=_POWYS)

# ---------- Cadw: the castle today ----------
CITES["mg-cadw-visit"] = src("Cadw", "Cadw", "Montgomery Castle: visiting", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "On a steep crag above a Georgian town, with views across the border; the new fortress had a stone inner ward, a well, "
    "deep defensive ditches crossed by drawbridges, and a walled town; demolished in 1649, ‘leaving just the crumbling towers "
    "and low walls that stand today’; free entry; open 10am to 6pm from April to September and 10am to 4pm from October to "
    "March; access within the castle is by several wooden bridges over deep ditches; a small car park on site; postcode "
    "SY15 6HN.",
    "Ar glogwyn serth uwchben tref Sioraidd, gyda golygfeydd dros y ffin; roedd gan y gaer newydd ward fewnol o gerrig, ffynnon, "
    "ffosydd amddiffyn dwfn a phontydd codi drostynt, a thref gaerog; fe’i dymchwelwyd yn 1649, gan adael dim ond y tyrau "
    "adfeiliedig a’r muriau isel sy’n sefyll heddiw; mynediad am ddim; ar agor 10 y bore hyd 6 yr hwyr o Ebrill hyd Fedi a 10 "
    "y bore hyd 4 y prynhawn o Hydref hyd Fawrth; mae pontydd pren dros ffosydd dwfn y tu mewn i’r castell; maes parcio bach "
    "ar y safle; cod post SY15 6HN.", url=_CADW)

# ---------- A. G. Bradley on Owain Glyndŵr ----------
CITES["mg-bradley-1401"] = src("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 145–147 and 177",
    "A. G. Bradley, G. P. Putnam’s Sons, New York and London, 1901; Internet Archive",
    "A. G. Bradley, G. P. Putnam’s Sons, Efrog Newydd a Llundain, 1901; Internet Archive",
    "In 1401, after New Radnor, Glyndŵr ‘swept down the Severn valley, burning on his way the small town of Montgomery, "
    "and coming only to a halt where the border borough of Welshpool lay’, where Edward Charlton and his garrison drove "
    "him back; that winter ‘the massive and high-perched towers of Montgomery and Powys looked down over the still smoking "
    "villages by the Severn’s bank’; in July 1402 provisions, arms and men were pouring into Welshpool, Ludlow and "
    "Montgomery for the king’s armies.",
    "Yn 1401, wedi Maesyfed Newydd, ysgubodd Glyndŵr i lawr dyffryn Hafren gan losgi tref fechan Trefaldwyn ar ei ffordd, "
    "a dod i stop dim ond lle gorweddai bwrdeistref y ffin, y Trallwng, lle gyrrwyd ef yn ôl gan Edward Charlton a’i "
    "warchodlu; y gaeaf hwnnw edrychai tyrau mawr uchel Trefaldwyn a Phowys i lawr dros y pentrefi a oedd yn dal i fygu ar "
    "lan Hafren; ym mis Gorffennaf 1402 roedd bwyd, arfau a dynion yn llifo i’r Trallwng, Llwydlo a Threfaldwyn ar gyfer "
    "byddinoedd y brenin.", url=_BRAD)

# ---------- the Herberts: the Autobiography and Lee's continuation ----------
_lee("mg-herbert-welsh", "pp. 7–10 and 30–31, with notes",
     "Lord Herbert writes that his grandfather built Blackhall, ‘a low building, but of great capacity’, ‘his father and "
     "himself, in former times, having lived in Montgomery Castle’, and that it was an ordinary saying in the country, when "
     "any fowl rose, ‘Fly where thou wilt, thou wilt light at Blackhall’; Lee notes that in 1553 the Earl of Pembroke "
     "granted that grandfather the hundred of Cherbury and probably the castle of Montgomery, and that he was deputy "
     "constable of Aberystwyth and sheriff of Montgomeryshire; at the age of nine Edward was sent to learn ‘the Welsh tongue’, "
     "to be able to treat with his friends and tenants ‘who understood no other language’, and went to Edward Thelwall of "
     "Plas-y-ward in Denbighshire.",
     "Ysgrifenna’r Arglwydd Herbert mai ei daid a gododd y Neuadd Ddu, adeilad isel ond eang iawn, wedi i’w dad ac yntau "
     "fyw yng Nghastell Trefaldwyn gynt, a’i bod yn ddywediad cyffredin yn y wlad, pan godai aderyn, ‘Hed lle mynni, ti a "
     "ddisgynni yn y Neuadd Ddu’; noda Lee i Iarll Penfro roi cantref Chirbury, a chastell Trefaldwyn yn ôl pob tebyg, i’r "
     "taid hwnnw yn 1553, a’i fod yn ddirprwy gwnstabl Aberystwyth ac yn siryf Sir Drefaldwyn; yn naw oed anfonwyd Edward i "
     "ddysgu’r Gymraeg, er mwyn medru trafod â’i gyfeillion a’i denantiaid nad oedd ganddynt iaith arall, ac aeth at Edward "
     "Thelwall o Blas-y-ward yn Sir Ddinbych.")
_lee("mg-lee-1644", "pp. 282–291 and 298–299",
     "In September 1644 Lord Herbert and his daughter Beatrice were the only members of the family at the castle; the "
     "articles, dated half past twelve at midnight on Thursday 5 September 1644 and signed for Sir Thomas Myddelton by James "
     "Till, promised that no violence would be offered to Lord Herbert’s person or goods, that the castle, his goods, books "
     "and arms would be restored to him at the peace, and that no one would enter his library or study or the two rooms next "
     "to it; one suite of hangings was to be left ‘in the dyneing roome of the new castle’; his servant James Heath told "
     "Parliament that the castle was ‘of very great consequence and the key of Wales’; after the battle Lord Herbert went to "
     "London, where he was granted twenty pounds a week; he died in 1648 and was buried in St Giles-in-the-Fields; his will "
     "left a pension for two maimed soldiers to stand with halberds ‘at the gate of my castle of Montgomery’, and his Latin "
     "and Greek books to Jesus College, Oxford, ‘for the inception of a library there’.",
     "Ym Medi 1644 yr Arglwydd Herbert a’i ferch Beatrice oedd yr unig rai o’r teulu yn y castell; addawai’r erthyglau, a "
     "ddyddiwyd hanner awr wedi deuddeg ganol nos ddydd Iau 5 Medi 1644 ac a lofnodwyd dros Syr Thomas Myddelton gan James "
     "Till, na wneid trais i gorff na nwyddau’r Arglwydd Herbert, yr adferid y castell, ei nwyddau, ei lyfrau a’i arfau iddo "
     "adeg heddwch, ac nad âi neb i’w lyfrgell na’i stydi na’r ddwy ystafell nesaf ati; roedd un set o lenni i’w gadael yn "
     "ystafell fwyta’r castell newydd; dywedodd ei was James Heath wrth y Senedd fod y castell o bwys mawr iawn ac yn allwedd "
     "Cymru; wedi’r frwydr aeth yr Arglwydd Herbert i Lundain, lle cafodd ugain punt yr wythnos; bu farw yn 1648 a’i gladdu "
     "yn St Giles-in-the-Fields; gadawodd ei ewyllys bensiwn i ddau filwr clwyfedig sefyll â halbardau wrth borth ei gastell "
     "yn Nhrefaldwyn, a’i lyfrau Lladin a Groeg i Goleg yr Iesu, Rhydychen, i gychwyn llyfrgell yno.")
_lee("mg-lee-1649", "pp. 301–302",
     "Richard Herbert, who succeeded his father, was allowed to compound for his estates, ‘but under a Parliamentary order "
     "dated 16th June 1649 was forced to consent to the demolition of Montgomery Castle’; in the following months it was "
     "levelled, the owner being allowed to employ his own wreckers and sell the stones for his own profit; he died on 13 May "
     "1655 and was buried with his ancestors in Montgomery church.",
     "Caniatawyd i Richard Herbert, a olynodd ei dad, gyfaddawdu am ei stadau, ond dan orchymyn Seneddol dyddiedig 16 "
     "Mehefin 1649 bu’n rhaid iddo gydsynio i ddymchwel Castell Trefaldwyn; yn y misoedd wedyn fe’i lefelwyd, a chaniatawyd "
     "i’r perchennog gyflogi ei weithwyr ei hun i’w chwalu a gwerthu’r cerrig er ei elw ei hun; bu farw ar 13 Mai 1655 a’i "
     "gladdu gyda’i hynafiaid yn eglwys Trefaldwyn.")

# ---------- J. R. Phillips: the letters of 1644 and what followed ----------
_phil("mg-phil-letters", "II", "Documents LX A–F, pp. 201–209",
      "Myddelton, writing from ‘Mountgomery Castle’ on 19 September 1644: he had retreated with his horse to Oswestry, "
      "‘leaving all my foot in the castle’; what they had taken from the enemy was ‘37 barrels of powder and 12 of brimstone’; "
      "after an hour’s fight ‘a glorious victory’; Fairfax ‘engaged himself so far that he was taken prisoner, but presently "
      "fetched off’; ‘Our men issued also out of the castle, and fell upon the enemies in their trenches’; the Cheshire foot "
      "‘did beat the best foot in England’; a postscript: Fairfax ‘is even now dead’. Meldrum, 19 September: a bridge "
      "gained the night before; the pursuit went on for three miles; the Cheshire foot ‘carried themselves more like lions "
      "than men’; Montgomery Castle ‘one of the goodliest and strongest places that ever I looked upon’. The list of "
      "prisoners. Arthur Trevor to Ormond: the Royalists had 1,500 horse and 2,000 foot, and ‘not 100 foot come off’.",
      "Myddelton, o ‘Mountgomery Castle’ ar 19 Medi 1644: enciliodd gyda’i wŷr meirch i Groesoswallt gan adael ei holl wŷr "
      "traed yn y castell; yr hyn a gymerwyd oddi ar y gelyn oedd 37 casgen o bowdr a 12 o frwmstan; wedi awr o ymladd, "
      "buddugoliaeth ogoneddus; aeth Fairfax mor bell nes ei ddal yn garcharor, ond fe’i hachubwyd yn syth; daeth eu dynion "
      "allan o’r castell hefyd ac ymosod ar y gelyn yn eu ffosydd; curodd gwŷr traed Swydd Gaer wŷr traed gorau Lloegr; "
      "ôl-nodyn: bu farw Fairfax yn awr. Meldrum, 19 Medi: pont a enillwyd y noson cynt; aeth yr ymlid am dair milltir; "
      "ymddygodd gwŷr traed Swydd Gaer yn debycach i lewod nag i ddynion; Castell Trefaldwyn yn un o’r lleoedd harddaf a "
      "chryfaf a welodd erioed. Rhestr y carcharorion. Arthur Trevor at Ormond: roedd gan y Brenhinwyr 1,500 o wŷr meirch a "
      "2,000 o wŷr traed, a ‘not 100 foot come off’.")
_phil("mg-phil-after", "I", "pp. 252, 264–265 and 275–276",
      "After the battle Meldrum and Brereton left, Mytton returned to Oswestry as its governor, and Myddelton kept "
      "Montgomery with a garrison; Myddelton took Powis Castle and then appointed Sir John Price of Newtown governor of "
      "Montgomery; Ernle wrote to Rupert on 21 September that since ‘the disaster at Montgomery’ the gentry were turning; "
      "until the fall of Montgomery and the taking of Red Castle, Montgomeryshire and its neighbours had been wholly in the "
      "king’s hands.",
      "Wedi’r frwydr gadawodd Meldrum a Brereton, dychwelodd Mytton i Groesoswallt yn llywodraethwr, a chadwodd Myddelton "
      "Drefaldwyn gyda gwarchodlu; cipiodd Myddelton Gastell Powys ac yna penodi Syr John Price o’r Drenewydd yn llywodraethwr "
      "Trefaldwyn; ysgrifennodd Ernle at Rupert ar 21 Medi fod y bonedd yn troi ers ‘trychineb Trefaldwyn’; hyd gwymp "
      "Trefaldwyn a chipio’r Castell Coch, bu Sir Drefaldwyn a’i chymdogion yn llwyr yn nwylo’r brenin.")


LONG["montgomery-castle"] = dict(
    en=[
        "Castell Trefaldwyn stands on a long, steep ridge of rock above the little Georgian town of Montgomery, with views far across the border into England.[[cite:mg-cadw-visit]] For more than four hundred years it was one of the great castles of the March, and it saw the Welsh princes at the very height of their power. Here, at the ford below, a king of England recognised Llywelyn ap Gruffudd as Prince of Wales.[[cite:g07-lloyd-montgomery,g02-dwb-llywelyn2]]",
        "|| First castle | Hen Domen, Roger of Montgomery’s timber castle, about 1070[[cite:g05-coflein-hendomen,mg-powys-hendomen]]",
        "|| Taken by the Welsh | 1095[[cite:mg-asc-1095,b3e-lloyd-403]]",
        "|| Stone castle | Begun 1223 for Henry III[[cite:g02-cadw-montgomery,mg-lloyd-newmont]]",
        "|| Treaty of Montgomery | 29 September 1267, at Rhyd Chwima[[cite:g05-lloyd-1267]]",
        "|| Pulled down | 1649, after the Civil War[[cite:mg-lee-1649,g02-cadw-montgomery]]",
        "## Two names: Trefaldwyn and Montgomery",
        "The castle has two names, and each one tells part of its story. The English name comes from a place in Normandy. Roger of Montgomery gave his first castle here the name of his family’s home in Calvados, and about 150 years later the name passed to the stone castle a mile or so to the south, and in time to the whole county.[[cite:g02-powys-hendomen]]",
        "The Welsh name is older than the town. In Welsh the castle was Castell Baldwin, after Baldwin de Bollers, to whom Henry I gave it before 1121. Trefaldwyn, ‘Baldwin’s town’, properly means the town rather than the castle, and it came into use later.[[cite:mg-lloyd-baldwin,b3e-morgan-montgomery]] Baldwin, Maldwyn in Welsh, gave his name to the county as well: Sir Drefaldwyn.[[cite:mg-powys-hendomen]]",
        "Long before any castle, the hill above the town held a great fort of the Iron Age, Ffridd Faldwyn, with several lines of ramparts and people living there as far back as the Neolithic.[[cite:g11-coflein-ffridd]]",
        "## Hen Domen: Roger of Montgomery’s castle",
        "Before the Normans came the land here was ‘a hunting ground in the wilderness’, held by three English thegns.[[cite:mg-powys-hendomen]] Roger of Montgomery, the friend and counsellor of William the Conqueror, was made Earl of Shrewsbury about 1071. In the border forest he built a castle and named it after his family seat, and from the first it was a base for attacks on Welsh land. The commotes of Ceri and Cydewain lay open before it.[[cite:mg-lloyd-roger]]",
        "That first castle is the great mound now called Hen Domen, ‘the old mound’, about a mile north of the town. Its motte stands about 8 metres high and 40 metres across, with its bailey beside it.[[cite:g05-coflein-hendomen]] A timber tower on top watched over Rhydwyman, the shallow crossing of the Severn that mattered so much in the history of this border.[[cite:g02-powys-hendomen]]",
        "Hen Domen was dug by archaeologists for some thirty years from 1960, under Philip Barker and Robert Higham.[[cite:mg-powys-hendomen]] It is the most fully excavated timber castle in Britain.[[cite:g05-coflein-hendomen]]",
        "## The Welsh take Montgomery, 1095",
        "The Normans did not hold Montgomery for long without a fight. In 1094, while the king was in Normandy, the Welsh rose. They threw down the castles of Gwynedd, won back Môn, and swept the Normans from nearly all of Ceredigion and Dyfed.[[cite:b3e-lloyd-403,b3e-brut-1092]]",
        "In 1095 they came to Montgomery itself. The Anglo-Saxon Chronicle says that ‘the Welshmen in Wales had demolished a castle called Montgomery, and slain earl Hugh’s men who had to hold it’.[[cite:mg-asc-1095]] J. E. Lloyd called it ‘the deed of daring’ that forced William Rufus to bring the whole power of the crown into Wales.[[cite:b3e-lloyd-403]]",
        "The king came in the autumn with a great army, but, as the same chronicle says, ‘the Welsh went constantly before into mountains and moors, so that it was impossible to come at them’, and he went home with nothing.[[cite:mg-asc-1095]]",
        "-> battle-montgomery-castle-taken.html | The Welsh take Montgomery, 1095",
        "## Castell Baldwin",
        "The house of Montgomery fell in 1102, when Earl Robert of Bellême lost all his lands to Henry I.[[cite:mg-lloyd-1102,mg-powys-hendomen]] The old castle then went to Baldwin de Bollers, and his family held it until 1207.[[cite:mg-lloyd-baldwin,mg-powys-hendomen]] In 1152 Llywelyn, son of Madog ap Maredudd, king of Powys, killed Baldwin’s son Stephen, the lord of Montgomery.[[cite:mg-lloyd-baldwin]]",
        "## The new castle on the rock, 1223",
        "By 1215 this border country was in Welsh hands again.[[cite:mg-powys-hendomen]] Llywelyn ab Iorwerth, Llywelyn Fawr, was the greatest power in Wales, and in J. E. Lloyd’s words he held important places such as Cardigan and Montgomery.[[cite:mg-lloyd-1267c]]",
        "In September 1223 Llywelyn besieged Builth. The king’s army relieved it and began a new castle at Montgomery, and on 8 October Llywelyn made peace there with his allies beside him, Rhys Gryg, Maelgwn and the others, who were to have their lands again.[[cite:b3g-lloyd-1223]] Henry III stayed at Montgomery from 30 September to 11 October. For months afterwards the royal rolls are full of the building work at what they call New Montgomery.[[cite:mg-lloyd-newmont]]",
        "Cadw says plainly why it was built: on the orders of Henry III, ‘in response to the growing power’ of Llywelyn the Great.[[cite:g02-cadw-montgomery]] The new site was the end of a high ridge of rock, so steep that Samuel Lewis called it ‘at that time impregnable’.[[cite:mg-lewis-1228]] The castle had a stone inner ward and a well, and deep ditches crossed by drawbridges, with a walled town below.[[cite:mg-cadw-visit]]",
        "The town grew with the castle. Its church of St Nicholas was a product of the founding of the town in 1223 and is first mentioned in 1227.[[cite:g11-cpat-montgomery]] Henry III made Montgomery a free borough by charter, with a market every Thursday and two fairs a year.[[cite:mg-lewis-town]]",
        "## Llywelyn Fawr and the forest of Ceri, 1228",
        "In April 1228 the king granted Montgomery to his justiciar, Hubert de Burgh, with orders to clear the forest to the south-west that sheltered the Welsh commote of Ceri.[[cite:mg-lloyd-hubert,b3g-lloyd-1228]] Samuel Lewis says that forest was fifteen miles long.[[cite:mg-lewis-1228]] In August the Welsh beset the castle.[[cite:b3g-lloyd-1228]]",
        "The king came with his host and Hubert began a strong new castle in Ceri. Everything went wrong for him. The Welsh had the help of the country people and of the rough wooded land, and William de Breos was taken prisoner while out foraging.[[cite:g81-lloyd-kerry,b3g-lloyd-1228]]",
        "In October the king’s army made ‘a humiliating retreat’. Ceri went back to Welsh rule, and the half-built castle was pulled down. Hubert had named it ‘Hubert’s Folly’ as its walls rose, and his enemies said that here indeed was ‘a prophet, and more than a prophet’.[[cite:g81-lloyd-kerry,b3g-lloyd-1228]]",
        "-> battle-ceri.html | Ceri, 1228",
        "## The fires of 1231",
        "In 1231 the garrison of Montgomery beheaded Welsh prisoners on Hubert’s orders, and Samuel Lewis says their heads were sent to the king.[[cite:mg-lewis-1231]] Llywelyn answered in June. He burned the new town at Montgomery, then Radnor, Hay and Brecon, and swept on to Caerleon, Neath and Kidwelly.[[cite:b3g-lloyd-1231]] The Brut puts it in one line: Llywelyn ‘burned the town and castle of Baldwin’ and razed the castles to the ground.[[cite:kw-brut-1231]]",
        "Lewis tells a story of that year. Llywelyn camped near Montgomery on a meadow with a deep bog in it, and sent a monk of Abbey Cwm Hir to tell the garrison that he had only a few men. The horsemen rode out after him. The Welsh fell back into a wood, the horsemen plunged into the bog, and there the Welsh overcame them with their spears.[[cite:mg-lewis-1231]]",
        "-> battle-llywelyns-campaign-of-1231.html | Llywelyn’s campaign of 1231",
        "## Dafydd ap Llywelyn, 1245",
        "The castle held out against Llywelyn Fawr in 1228 and 1231, and against his son Dafydd ap Llywelyn in 1245, in the year Dafydd rose against Henry III.[[cite:g02-cadw-montgomery]]",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, Prince of Wales",
        "## The ford of Montgomery",
        "Below the castle the Severn could be crossed at Rhyd Chwima, the ford of Montgomery. It lay on the line between the lands of the Prince of Wales and the lands of the king, and so it became the place where the two sides met.[[cite:mg-lloyd-1259,g02-powys-hendomen]]",
        "On 25 June 1259 royal commissioners agreed a truce with Llywelyn ap Gruffudd ‘at Rhyd Chwima, the “ford of Montgomery,” which witnessed so many compacts of the kind’. On 22 August 1260 Llywelyn’s envoys, the bishop of Bangor and the abbot of Aberconwy, met the king’s men at the ford again, and the truce was made for two years.[[cite:mg-lloyd-1259]]",
        "The prince was strong on this border. Early in 1263, the Brut records, John Lestrange, the bailiff of Castell Baldwin, raided Ceri and Cydewain by night. The Welsh went after him and killed more than twelve hundred of his men, in the fields and in the barn at Aber Miwl.[[cite:mg-brut-1263]] In 1265, Lewis says, Simon de Montfort, ruling in the king’s name, gave Montgomery Castle to Llywelyn with other fortresses.[[cite:mg-lewis-later]]",
        "## The Treaty of Montgomery, 1267",
        "Then came the greatest day in the castle’s history. On 25 September 1267, at Shrewsbury, Henry III and the papal legate Ottobon agreed to terms that met all that Llywelyn wished. On the 29th, at Rhyd Chwima, the ford of Montgomery, the Prince of Wales did homage and swore fealty to the king.[[cite:g07-lloyd-montgomery]]",
        "The crown recognised Llywelyn’s right to the title Prince of Wales, for himself and his heirs, with the homage of the other Welsh lords. The Brut calls the place Castell Baldwin, and says that from then on they were ‘to be called princes of Wales’.[[cite:g05-lloyd-1267,mg-brut-1267]]",
        "> Since the coming of the Normans no Welsh prince had attained to such a height of authority and landed influence. | J. E. Lloyd, A History of Wales (1911)",
        "The Dictionary of Welsh Biography says the peace of Montgomery raised Llywelyn ‘to a unique place among the great figures of Welsh history as the sponsor of the first experiment in Welsh statehood’.[[cite:g02-dwb-llywelyn2]]",
        "-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## Dolforwyn, across the valley",
        "The prince answered the king’s castle with one of his own. In 1273 he built Dolforwyn, four miles away in Cydewain, ‘on a rock which frowns above the Severn’, in Lloyd’s words ‘a challenge flung out to the royal walls of Montgomery’.[[cite:b3g-lloyd-1273]] When Edward I told him to stop building, Llywelyn answered that he did not need the king’s leave to build on his own land.[[cite:g02-cadw-dolforwyn]]",
        "In the war of 1277 one of the king’s three armies gathered at Castell Baldwin, under the Earl of Lincoln and Roger Mortimer.[[cite:mg-brut-1276]] Mortimer took Dolforwyn that year after a siege of two weeks.[[cite:g02-cadw-dolforwyn]]",
        "-> place-dolforwyn.html | Castell Dolforwyn, Llywelyn’s castle",
        "## Owain Glyndŵr, 1401",
        "After the conquest Montgomery stayed a castle of the crown. Edward I gave its constable, Bogo de Knovill, timber from the forest of Corndon to mend the walls and ditches of the town and castle, and later the Mortimers, Earls of March, held it.[[cite:mg-lewis-later]]",
        "Then came Owain Glyndŵr. In the summer of 1401, the year of his victory at Hyddgen, Owain struck at the border. He went by New Radnor and down the Severn valley, ‘burning on his way the small town of Montgomery’, and came as far as Welshpool.[[cite:mg-bradley-1401,k5-ogs-1401]] That winter, Bradley wrote, the high towers of Montgomery and Powys ‘looked down over the still smoking villages by the Severn’s bank’.[[cite:mg-bradley-1401]] The king put the castles of Montgomery and Dolforwyn into the charge of Lord Burnell.[[cite:b3h-wylie-1401]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## The Herberts of Montgomery",
        "In Tudor times the castle became the home of a family. The Herberts held it for the crown and lived in it.[[cite:mg-lewis-later]] In 1553 the Earl of Pembroke granted Edward Herbert the hundred of Chirbury, and probably the castle with it. Edward was sheriff of Montgomeryshire and deputy constable of Aberystwyth.[[cite:mg-herbert-welsh]]",
        "His grandson wrote that Edward and his father had lived in Montgomery Castle, and that Edward built Blackhall in the town, a low house of great size. So many guests ate there that people said, when any bird rose, ‘Fly where thou wilt, thou wilt light at Blackhall’.[[cite:mg-herbert-welsh]]",
        "Edward’s son Richard Herbert died in 1596 and was buried in Montgomery church.[[cite:mg-herbert-welsh]] His great tomb is still there, with Richard in armour, his wife Magdalen beside him and their children kneeling below.[[cite:mg-lewis-town,g11-cpat-montgomery]]",
        "## George Herbert and Lord Herbert of Chirbury",
        "Richard and Magdalen had ten children, and two of their sons became famous. Edward, the eldest, was born in 1583. He came home to Montgomery in 1605 as a magistrate and sheriff, was ambassador at Paris from 1619 to 1624, and was made Lord Herbert of Chirbury in 1629. His Life is one of the earliest autobiographies in English, and his De Veritate bridges the thought of the Renaissance and modern times.[[cite:g02-dwb-eherbert,g69-pf-herbert]]",
        "He spoke Welsh. At nine years old he was sent to Edward Thelwall of Plas-y-ward in Denbighshire to learn ‘the Welsh tongue’, so that he could talk with the friends and tenants ‘who understood no other language’.[[cite:mg-herbert-welsh,g02-dwb-eherbert]]",
        "His brother George was born at Montgomery on 3 April 1593.[[cite:g02-dwb-gherbert,g69-pf-herbert]] He sat in Parliament for Montgomery borough in 1624, and became one of the great religious poets of the English language. His book The Temple was so loved that by Izaak Walton’s time twenty thousand copies had been sold.[[cite:g02-dwb-gherbert,mg-lewis-herberts]] Edward wrote of his brother that ‘about Salisbury, where he lived beneficed for many years, he was little less than sainted’.[[cite:mg-lewis-herberts]]",
        "-> person-george-herbert.html | George Herbert, the poet of Montgomery",
        "## The battle of Montgomery, 1644",
        "In the Civil War Lord Herbert took no active part, and stayed at home in his castle with his daughter Beatrice and his books.[[cite:bt4-phillips1,mg-lee-1644]] On 5 September 1644 Sir Thomas Myddelton of Chirk came with Parliament’s men, and Lord Herbert agreed terms at half past twelve at night. His person and goods were to be safe, and no soldier was to enter his library.[[cite:mg-lee-1644]] His servant told Parliament that the castle was ‘of very great consequence and the key of Wales’.[[cite:mg-lee-1644]]",
        "The king’s men at once came to take it back, and laid siege to the castle. On 18 September 1644 a Parliament army of about 3,000 men came to its relief and fought the four or five thousand Royalists below the walls. When it was over, the king’s power in north Wales was broken.[[cite:bt4-phillips1,bt4-phillips2]]",
        "-> battle-montgomery.html | The battle of Montgomery, 1644",
        "## Pulled down, 1649",
        "Lord Herbert died in London in 1648. In his will he left money for two old soldiers to stand guard with halberds ‘at the gate of my castle of Montgomery’, and his Latin and Greek books to Jesus College, Oxford.[[cite:mg-lee-1644]]",
        "His son Richard was not allowed to keep the castle. Under an order of Parliament of 16 June 1649 he had to agree to its demolition. In the months that followed it was levelled, and he was left to employ his own men to pull it down and sell the stones.[[cite:mg-lee-1649]] Even the county gaol was later built of stone from the castle rock.[[cite:mg-lewis-town]]",
        "## What is left",
        "What remains is the outline of a great castle. The ridge is cut across by deep ditches, once crossed by drawbridges, and there are crumbling towers and low walls.[[cite:mg-cadw-visit,mg-lewis-ruins]] People have found silver spoons among the fallen stones, and old weapons, arrow-heads and cannon-balls.[[cite:mg-lewis-ruins]] From the hills above you can see down the Vale of Severn to Powis Castle, and far to the west to Pumlumon and Cadair Idris.[[cite:mg-lewis-ruins]]",
        "## Visiting today",
        "Montgomery Castle is cared for by Cadw, and entry is free. It is open from 10am to 6pm from April to September, and from 10am to 4pm from October to March. You cross from ward to ward on wooden bridges over the deep ditches, and there is a small car park on the hill.[[cite:mg-cadw-visit]]",
        "Below lies the Georgian town, with its four streets running out from the market place and its church of St Nicholas, where the Herbert tomb stands.[[cite:mg-cadw-visit,mg-lewis-town,g11-cpat-montgomery]] A mile to the north the mound of Hen Domen still stands, and Offa’s Dyke runs close by.[[cite:g05-coflein-hendomen,mg-lewis-ruins]]",
        "## More on Montgomery Castle",
        "-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267",
        "-> battle-montgomery-castle-taken.html | The Welsh take Montgomery, 1095",
        "-> battle-montgomery.html | The battle of Montgomery, 1644",
        "-> person-george-herbert.html | George Herbert, the poet of Montgomery",
        "-> town-montgomery.html | The town of Montgomery",
    ],
    cy=[
        "Saif Castell Trefaldwyn ar grib hir, serth o graig uwchben tref Sioraidd fechan Trefaldwyn, gyda golygfeydd ymhell dros y ffin i Loegr.[[cite:mg-cadw-visit]] Am fwy na phedwar can mlynedd roedd yn un o gestyll mawr y Mers, a gwelodd dywysogion Cymru ar anterth eu grym. Yma, wrth y rhyd islaw, y cydnabu brenin Lloegr Lywelyn ap Gruffudd yn Dywysog Cymru.[[cite:g07-lloyd-montgomery,g02-dwb-llywelyn2]]",
        "|| Y castell cyntaf | Hen Domen, castell pren Roger de Montgomery, tua 1070[[cite:g05-coflein-hendomen,mg-powys-hendomen]]",
        "|| Cipiwyd gan y Cymry | 1095[[cite:mg-asc-1095,b3e-lloyd-403]]",
        "|| Castell carreg | Dechreuwyd 1223 i Harri III[[cite:g02-cadw-montgomery,mg-lloyd-newmont]]",
        "|| Cytundeb Trefaldwyn | 29 Medi 1267, yn Rhyd Chwima[[cite:g05-lloyd-1267]]",
        "|| Dymchwelwyd | 1649, wedi’r Rhyfel Cartref[[cite:mg-lee-1649,g02-cadw-montgomery]]",
        "## Dau enw: Trefaldwyn a Montgomery",
        "Mae gan y castell ddau enw, ac mae pob un yn adrodd rhan o’i hanes. Daw’r enw Saesneg o le yn Normandi. Rhoddodd Roger de Montgomery i’w gastell cyntaf yma enw cartref ei deulu yn Calvados, a thua 150 mlynedd yn ddiweddarach aeth yr enw i’r castell carreg filltir neu fwy i’r de, ac ymhen amser i’r sir gyfan.[[cite:g02-powys-hendomen]]",
        "Mae’r enw Cymraeg yn hŷn na’r dref. Yn Gymraeg Castell Baldwin oedd y castell, ar ôl Baldwin de Bollers, a gafodd y lle gan Harri I cyn 1121. Ystyr Trefaldwyn, ‘tref Baldwin’, yw’r dref yn hytrach na’r castell, a daeth i arfer yn ddiweddarach.[[cite:mg-lloyd-baldwin,b3e-morgan-montgomery]] Rhoddodd Baldwin, Maldwyn yn Gymraeg, ei enw i’r sir hefyd: Sir Drefaldwyn.[[cite:mg-powys-hendomen]]",
        "Ymhell cyn unrhyw gastell, roedd ar y bryn uwchben y dref gaer fawr o Oes yr Haearn, Ffridd Faldwyn, gyda sawl llinell o ragfuriau, a phobl yn byw yno mor bell yn ôl â’r Oes Neolithig.[[cite:g11-coflein-ffridd]]",
        "## Hen Domen: castell Roger de Montgomery",
        "Cyn dyfodiad y Normaniaid ‘tir hela yn yr anialwch’ oedd y fro, yn nwylo tri thegn Seisnig.[[cite:mg-powys-hendomen]] Gwnaed Roger de Montgomery, cyfaill a chynghorwr Gwilym Goncwerwr, yn Iarll Amwythig tua 1071. Yn fforest y ffin cododd gastell a’i enwi ar ôl sedd ei deulu, ac o’r dechrau bu’n ganolfan ymosod ar dir Cymru. Roedd cymydau Ceri a Chedewain yn agored o’i flaen.[[cite:mg-lloyd-roger]]",
        "Y castell cyntaf hwnnw yw’r twmpath mawr a elwir heddiw Hen Domen, tua milltir i’r gogledd o’r dref. Mae’r mwnt tua 8 metr o uchder a 40 metr ar draws, a’i feili wrth ei ochr.[[cite:g05-coflein-hendomen]] Gwyliai tŵr pren ar ei ben dros Rydwyman, croesfan fas ar afon Hafren a fu mor bwysig yn hanes y ffin hon.[[cite:g02-powys-hendomen]]",
        "Bu archaeolegwyr yn cloddio Hen Domen am ryw ddeng mlynedd ar hugain o 1960, dan Philip Barker a Robert Higham.[[cite:mg-powys-hendomen]] Dyma’r castell pren a gloddiwyd fwyaf trylwyr ym Mhrydain.[[cite:g05-coflein-hendomen]]",
        "## Y Cymry’n cipio Trefaldwyn, 1095",
        "Ni ddaliodd y Normaniaid Drefaldwyn yn hir heb ymladd. Yn 1094, tra oedd y brenin yn Normandi, cododd y Cymry. Bwriasant gestyll Gwynedd i lawr, adennill Môn, ac ysgubo’r Normaniaid o bron y cyfan o Geredigion a Dyfed.[[cite:b3e-lloyd-403,b3e-brut-1092]]",
        "Yn 1095 daethant i Drefaldwyn ei hun. Dywed Cronicl yr Eingl-Sacsoniaid fod y Cymry wedi chwalu castell o’r enw Montgomery a lladd gwŷr yr iarll Hugh a oedd yn ei ddal.[[cite:mg-asc-1095]] Galwodd J. E. Lloyd hyn yn weithred feiddgar a orfododd Wilym Goch i ddwyn holl rym y goron i Gymru.[[cite:b3e-lloyd-403]]",
        "Daeth y brenin yn yr hydref gyda byddin fawr, ond, fel y dywed yr un cronicl, âi’r Cymry o hyd o’u blaen i’r mynyddoedd a’r rhosydd, fel nad oedd modd dod atynt, ac aeth adref heb ddim.[[cite:mg-asc-1095]]",
        "-> battle-montgomery-castle-taken.html | Y Cymry’n cipio Trefaldwyn, 1095",
        "## Castell Baldwin",
        "Syrthiodd tŷ Montgomery yn 1102, pan gollodd yr Iarll Robert de Bellême ei holl diroedd i Harri I.[[cite:mg-lloyd-1102,mg-powys-hendomen]] Aeth yr hen gastell wedyn i Baldwin de Bollers, a daliodd ei deulu ef hyd 1207.[[cite:mg-lloyd-baldwin,mg-powys-hendomen]] Yn 1152 lladdodd Llywelyn, mab Madog ap Maredudd, brenin Powys, Stephen fab Baldwin, arglwydd Trefaldwyn.[[cite:mg-lloyd-baldwin]]",
        "## Y castell newydd ar y graig, 1223",
        "Erbyn 1215 roedd y wlad hon ar y ffin yn nwylo’r Cymry eto.[[cite:mg-powys-hendomen]] Llywelyn ab Iorwerth, Llywelyn Fawr, oedd y grym mwyaf yng Nghymru, ac yng ngeiriau J. E. Lloyd daliai leoedd pwysig fel Aberteifi a Threfaldwyn.[[cite:mg-lloyd-1267c]]",
        "Ym mis Medi 1223 gwarchaeodd Llywelyn ar gastell Buellt. Daeth byddin y brenin i’w hachub a dechrau castell newydd yn Nhrefaldwyn, ac ar 8 Hydref gwnaeth Llywelyn heddwch yno gyda’i gynghreiriaid wrth ei ochr, Rhys Gryg, Maelgwn a’r lleill, a oedd i gael eu tiroedd yn ôl.[[cite:b3g-lloyd-1223]] Arhosodd Harri III yn Nhrefaldwyn o 30 Medi hyd 11 Hydref. Am fisoedd wedyn mae rholiau’r brenin yn llawn o’r gwaith adeiladu yn yr hyn a alwant yn Drefaldwyn Newydd.[[cite:mg-lloyd-newmont]]",
        "Dywed Cadw yn blaen pam y codwyd ef: ar orchymyn Harri III, mewn ymateb i rym cynyddol Llywelyn Fawr.[[cite:g02-cadw-montgomery]] Pen draw crib uchel o graig oedd y safle newydd, mor serth nes i Samuel Lewis ei alw’n anorchfygol bryd hynny.[[cite:mg-lewis-1228]] Roedd gan y castell ward fewnol o gerrig a ffynnon, a ffosydd dwfn a phontydd codi drostynt, a thref gaerog islaw.[[cite:mg-cadw-visit]]",
        "Tyfodd y dref gyda’r castell. Ffrwyth sefydlu’r dref yn 1223 oedd ei heglwys, Sant Nicolas, a chaiff ei henwi gyntaf yn 1227.[[cite:g11-cpat-montgomery]] Gwnaeth Harri III Drefaldwyn yn fwrdeistref rydd drwy siarter, gyda marchnad bob dydd Iau a dwy ffair y flwyddyn.[[cite:mg-lewis-town]]",
        "## Llywelyn Fawr a fforest Ceri, 1228",
        "Ym mis Ebrill 1228 rhoddodd y brenin Drefaldwyn i’w ustus, Hubert de Burgh, gyda gorchymyn i glirio’r fforest i’r de-orllewin a gysgodai gwmwd Cymreig Ceri.[[cite:mg-lloyd-hubert,b3g-lloyd-1228]] Dywed Samuel Lewis fod y fforest honno’n bymtheng milltir o hyd.[[cite:mg-lewis-1228]] Ym mis Awst amgylchynodd y Cymry’r castell.[[cite:b3g-lloyd-1228]]",
        "Daeth y brenin gyda’i lu a dechreuodd Hubert gastell newydd cryf yng Ngheri. Aeth popeth o chwith iddo. Cafodd y Cymry help pobl y wlad a’r tir garw, coediog, a daliwyd William de Breos yn garcharor wrth chwilio am fwyd.[[cite:g81-lloyd-kerry,b3g-lloyd-1228]]",
        "Ym mis Hydref enciliodd byddin y brenin yn waradwyddus. Aeth Ceri yn ôl dan reolaeth Gymreig, a thynnwyd y castell hanner-gorffenedig i lawr. Roedd Hubert wedi’i alw’n ‘Ffolineb Hubert’ wrth i’w furiau godi, a dywedodd ei elynion fod yma yn wir ‘broffwyd, a mwy na phroffwyd’.[[cite:g81-lloyd-kerry,b3g-lloyd-1228]]",
        "-> battle-ceri.html | Ceri, 1228",
        "## Tanau 1231",
        "Yn 1231 torrodd gwarchodlu Trefaldwyn bennau carcharorion Cymreig ar orchymyn Hubert, a dywed Samuel Lewis i’r pennau gael eu hanfon at y brenin.[[cite:mg-lewis-1231]] Atebodd Llywelyn ym mis Mehefin. Llosgodd y dref newydd yn Nhrefaldwyn, yna Faesyfed, y Gelli ac Aberhonddu, ac ysgubo ymlaen i Gaerllion, Castell-nedd a Chydweli.[[cite:b3g-lloyd-1231]] Mae’r Brut yn ei ddweud mewn un llinell: llosgodd Llywelyn dref a chastell Baldwin a bwrw’r cestyll i’r llawr.[[cite:kw-brut-1231]]",
        "Mae Lewis yn adrodd hanes o’r flwyddyn honno. Gwersyllodd Llywelyn ger Trefaldwyn ar ddôl a chors ddofn ynddi, ac anfon mynach o Abaty Cwm Hir i ddweud wrth y gwarchodlu mai ychydig o wŷr oedd ganddo. Marchogodd y gwŷr meirch allan ar ei ôl. Ciliodd y Cymry i goedwig, suddodd y marchogion i’r gors, ac yno trechodd y Cymry hwy â’u gwaywffyn.[[cite:mg-lewis-1231]]",
        "-> battle-llywelyns-campaign-of-1231.html | Ymgyrch Llywelyn 1231",
        "## Dafydd ap Llywelyn, 1245",
        "Daliodd y castell yn erbyn Llywelyn Fawr yn 1228 a 1231, ac yn erbyn ei fab Dafydd ap Llywelyn yn 1245, y flwyddyn y cododd Dafydd yn erbyn Harri III.[[cite:g02-cadw-montgomery]]",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, Tywysog Cymru",
        "## Rhyd Trefaldwyn",
        "Islaw’r castell gellid croesi afon Hafren yn Rhyd Chwima, rhyd Trefaldwyn. Gorweddai ar y ffin rhwng tiroedd Tywysog Cymru a thiroedd y brenin, ac felly daeth yn fan cyfarfod y ddwy ochr.[[cite:mg-lloyd-1259,g02-powys-hendomen]]",
        "Ar 25 Mehefin 1259 cytunodd comisiynwyr y brenin ar gadoediad â Llywelyn ap Gruffudd yn Rhyd Chwima, ‘rhyd Trefaldwyn’, a welodd gynifer o gytundebau o’r fath. Ar 22 Awst 1260 cyfarfu cenhadon Llywelyn, esgob Bangor ac abad Aberconwy, â gwŷr y brenin wrth y rhyd eto, a gwnaed y cadoediad am ddwy flynedd.[[cite:mg-lloyd-1259]]",
        "Roedd y tywysog yn gryf ar y ffin hon. Yn gynnar yn 1263, cofnoda’r Brut, gwnaeth John Lestrange, beili Castell Baldwin, gyrch nos ar Geri a Chedewain. Aeth y Cymry ar ei ôl a lladd mwy na deuddeg cant o’i wŷr, ar y meysydd ac yn yr ysgubor yn Aber Miwl.[[cite:mg-brut-1263]] Yn 1265, medd Lewis, rhoddodd Simon de Montfort, a oedd yn rheoli yn enw’r brenin, Gastell Trefaldwyn i Lywelyn gyda chaerau eraill.[[cite:mg-lewis-later]]",
        "## Cytundeb Trefaldwyn, 1267",
        "Yna daeth y diwrnod mwyaf yn hanes y castell. Ar 25 Medi 1267, yn Amwythig, cytunodd Harri III a llegad y Pab, Ottobon, ar delerau a roddai i Lywelyn bopeth a ddymunai. Ar y 29ain, yn Rhyd Chwima, rhyd Trefaldwyn, gwnaeth Tywysog Cymru wrogaeth a thyngu llw i’r brenin.[[cite:g07-lloyd-montgomery]]",
        "Cydnabu’r goron hawl Llywelyn i’r teitl Tywysog Cymru, iddo ef a’i etifeddion, gyda gwrogaeth arglwyddi eraill Cymru. Castell Baldwin yw enw’r Brut ar y lle, a dywed mai o hynny allan y byddid yn eu galw’n dywysogion Cymru.[[cite:g05-lloyd-1267,mg-brut-1267]]",
        "> Er dyfodiad y Normaniaid nid oedd yr un tywysog o Gymro wedi cyrraedd y fath uchder o awdurdod a dylanwad tiriogaethol. | J. E. Lloyd, A History of Wales (1911)",
        "Dywed y Bywgraffiadur fod heddwch Trefaldwyn wedi codi Llywelyn i le unigryw ymhlith mawrion hanes Cymru fel noddwr yr arbrawf cyntaf mewn gwladwriaeth Gymreig.[[cite:g02-dwb-llywelyn2]]",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Dolforwyn, ar draws y dyffryn",
        "Atebodd y tywysog gastell y brenin ag un o’i eiddo’i hun. Yn 1273 cododd Ddolforwyn, bedair milltir i ffwrdd yng Nghedewain, ar graig sy’n gwgu uwchben afon Hafren, yng ngeiriau Lloyd ‘her a daflwyd at furiau brenhinol Trefaldwyn’.[[cite:b3g-lloyd-1273]] Pan orchmynnodd Edward I iddo roi’r gorau i adeiladu, atebodd Llywelyn nad oedd angen caniatâd y brenin arno i adeiladu ar ei dir ei hun.[[cite:g02-cadw-dolforwyn]]",
        "Yn rhyfel 1277 ymgasglodd un o dri llu’r brenin yng Nghastell Baldwin, dan Iarll Lincoln a Roger Mortimer.[[cite:mg-brut-1276]] Cipiodd Mortimer Ddolforwyn y flwyddyn honno wedi gwarchae o bythefnos.[[cite:g02-cadw-dolforwyn]]",
        "-> place-dolforwyn.html | Castell Dolforwyn, castell Llywelyn",
        "## Owain Glyndŵr, 1401",
        "Wedi’r goncwest arhosodd Trefaldwyn yn gastell i’r goron. Rhoddodd Edward I bren o fforest Corndon i’w gwnstabl, Bogo de Knovill, i drwsio muriau a ffosydd y dref a’r castell, ac yn ddiweddarach y Mortimeriaid, ieirll y Mers, a’i daliai.[[cite:mg-lewis-later]]",
        "Yna daeth Owain Glyndŵr. Yn haf 1401, blwyddyn ei fuddugoliaeth yn Hyddgen, trawodd Owain y ffin. Aeth heibio i Faesyfed Newydd ac i lawr dyffryn Hafren, gan losgi tref fechan Trefaldwyn ar ei ffordd, a dod cyn belled â’r Trallwng.[[cite:mg-bradley-1401,k5-ogs-1401]] Y gaeaf hwnnw, ysgrifennodd Bradley, edrychai tyrau uchel Trefaldwyn a Phowys i lawr dros y pentrefi a oedd yn dal i fygu ar lan Hafren.[[cite:mg-bradley-1401]] Rhoddodd y brenin gestyll Trefaldwyn a Dolforwyn yng ngofal yr Arglwydd Burnell.[[cite:b3h-wylie-1401]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Teulu Herbert Trefaldwyn",
        "Yng nghyfnod y Tuduriaid daeth y castell yn gartref i deulu. Daliai teulu Herbert ef dros y goron a byw ynddo.[[cite:mg-lewis-later]] Yn 1553 rhoddodd Iarll Penfro gantref Chirbury i Edward Herbert, a’r castell gydag ef yn ôl pob tebyg. Roedd Edward yn siryf Sir Drefaldwyn ac yn ddirprwy gwnstabl Aberystwyth.[[cite:mg-herbert-welsh]]",
        "Ysgrifennodd ei ŵyr fod Edward a’i dad wedi byw yng Nghastell Trefaldwyn, ac mai Edward a gododd y Neuadd Ddu yn y dref, tŷ isel o faint mawr. Bwytâi cynifer o westeion yno nes i bobl ddweud, pan godai unrhyw aderyn, ‘Hed lle mynni, ti a ddisgynni yn y Neuadd Ddu’.[[cite:mg-herbert-welsh]]",
        "Bu farw Richard Herbert, mab Edward, yn 1596 a’i gladdu yn eglwys Trefaldwyn.[[cite:mg-herbert-welsh]] Mae ei feddrod mawr yno o hyd, gyda Richard mewn arfwisg, ei wraig Magdalen wrth ei ochr a’u plant ar eu gliniau islaw.[[cite:mg-lewis-town,g11-cpat-montgomery]]",
        "## George Herbert a’r Arglwydd Herbert o Chirbury",
        "Cafodd Richard a Magdalen ddeg o blant, a daeth dau o’u meibion yn enwog. Ganwyd Edward, yr hynaf, yn 1583. Daeth adref i Drefaldwyn yn 1605 yn ynad ac yn siryf, bu’n llysgennad ym Mharis o 1619 hyd 1624, a’i wneud yn Arglwydd Herbert o Chirbury yn 1629. Mae ei Fywyd yn un o’r hunangofiannau cynharaf yn Saesneg, ac mae ei De Veritate yn bont rhwng meddwl y Dadeni a’r oes fodern.[[cite:g02-dwb-eherbert,g69-pf-herbert]]",
        "Siaradai Gymraeg. Yn naw oed anfonwyd ef at Edward Thelwall o Blas-y-ward yn Sir Ddinbych i ddysgu’r Gymraeg, er mwyn medru siarad â’r cyfeillion a’r tenantiaid nad oedd ganddynt iaith arall.[[cite:mg-herbert-welsh,g02-dwb-eherbert]]",
        "Ganwyd ei frawd George yn Nhrefaldwyn ar 3 Ebrill 1593.[[cite:g02-dwb-gherbert,g69-pf-herbert]] Bu’n aelod seneddol dros fwrdeistref Trefaldwyn yn 1624, a daeth yn un o feirdd crefyddol mawr yr iaith Saesneg. Roedd cymaint o gariad at ei lyfr The Temple nes gwerthu ugain mil o gopïau erbyn dyddiau Izaak Walton.[[cite:g02-dwb-gherbert,mg-lewis-herberts]] Ysgrifennodd Edward am ei frawd ei fod, o gwmpas Salisbury lle bu’n offeiriad am flynyddoedd lawer, bron yn sant.[[cite:mg-lewis-herberts]]",
        "-> person-george-herbert.html | George Herbert, bardd Trefaldwyn",
        "## Brwydr Trefaldwyn, 1644",
        "Yn y Rhyfel Cartref ni chymerodd yr Arglwydd Herbert ran yn yr ymladd, ac arhosodd gartref yn ei gastell gyda’i ferch Beatrice a’i lyfrau.[[cite:bt4-phillips1,mg-lee-1644]] Ar 5 Medi 1644 daeth Syr Thomas Myddelton o’r Waun gyda gwŷr y Senedd, a chytunodd yr Arglwydd Herbert ar delerau am hanner awr wedi deuddeg y nos. Roedd ef a’i eiddo i fod yn ddiogel, a dim un milwr i fynd i’w lyfrgell.[[cite:mg-lee-1644]] Dywedodd ei was wrth y Senedd fod y castell o bwys mawr iawn ac yn allwedd Cymru.[[cite:mg-lee-1644]]",
        "Daeth gwŷr y brenin ar unwaith i’w adennill, a gwarchae ar y castell. Ar 18 Medi 1644 daeth byddin y Senedd o ryw 3,000 o wŷr i’w achub ac ymladd â’r pedair neu bum mil o Frenhinwyr islaw’r muriau. Pan ddaeth i ben, roedd grym y brenin yng ngogledd Cymru wedi’i dorri.[[cite:bt4-phillips1,bt4-phillips2]]",
        "-> battle-montgomery.html | Brwydr Trefaldwyn, 1644",
        "## Ei dynnu i lawr, 1649",
        "Bu farw’r Arglwydd Herbert yn Llundain yn 1648. Yn ei ewyllys gadawodd arian i ddau hen filwr sefyll ar wyliadwriaeth â halbardau wrth borth ei gastell yn Nhrefaldwyn, a’i lyfrau Lladin a Groeg i Goleg yr Iesu, Rhydychen.[[cite:mg-lee-1644]]",
        "Ni chafodd ei fab Richard gadw’r castell. Dan orchymyn gan y Senedd ar 16 Mehefin 1649 bu’n rhaid iddo gytuno i’w ddymchwel. Yn y misoedd wedyn fe’i lefelwyd, a gadawyd iddo gyflogi ei ddynion ei hun i’w dynnu i lawr a gwerthu’r cerrig.[[cite:mg-lee-1649]] Codwyd hyd yn oed carchar y sir yn ddiweddarach o gerrig o graig y castell.[[cite:mg-lewis-town]]",
        "## Yr hyn sy’n aros",
        "Yr hyn sy’n aros yw amlinell castell mawr. Mae ffosydd dwfn yn torri ar draws y grib, gyda phontydd codi drostynt gynt, ac mae tyrau adfeiliedig a muriau isel.[[cite:mg-cadw-visit,mg-lewis-ruins]] Cafodd pobl lwyau arian ymhlith y cerrig a syrthiodd, a hen arfau, pennau saethau a pheli canon.[[cite:mg-lewis-ruins]] O’r bryniau uwchben gwelir i lawr Dyffryn Hafren at Gastell Powys, ac ymhell i’r gorllewin at Bumlumon a Chadair Idris.[[cite:mg-lewis-ruins]]",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am Gastell Trefaldwyn, ac mae mynediad am ddim. Mae ar agor o 10 y bore hyd 6 yr hwyr o Ebrill hyd Fedi, ac o 10 y bore hyd 4 y prynhawn o Hydref hyd Fawrth. Rydych yn croesi o ward i ward ar bontydd pren dros y ffosydd dwfn, ac mae maes parcio bach ar y bryn.[[cite:mg-cadw-visit]]",
        "Islaw mae’r dref Sioraidd, gyda’i phedair stryd yn rhedeg allan o’r farchnad a’i heglwys, Sant Nicolas, lle saif beddrod teulu Herbert.[[cite:mg-cadw-visit,mg-lewis-town,g11-cpat-montgomery]] Filltir i’r gogledd mae twmpath Hen Domen yn sefyll o hyd, ac mae Clawdd Offa yn rhedeg gerllaw.[[cite:g05-coflein-hendomen,mg-lewis-ruins]]",
        "## Rhagor am Gastell Trefaldwyn",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "-> battle-montgomery-castle-taken.html | Y Cymry’n cipio Trefaldwyn, 1095",
        "-> battle-montgomery.html | Brwydr Trefaldwyn, 1644",
        "-> person-george-herbert.html | George Herbert, bardd Trefaldwyn",
        "-> town-montgomery.html | Tref Trefaldwyn",
    ],
)
