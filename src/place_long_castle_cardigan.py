"""Castell Aberteifi, Cardigan Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "cardigan"
(src/data.py), so the page is place-cardigan.html. The town has its own page, town-cardigan.html, which is left alone.

The new sources for the whole Cardigan set (the castle, the eisteddfod of 1176, Hywel and Cynan in 1145, the taking of
1165, William Marshal in 1223) are all kept here, prefix ct-: J. E. Lloyd's History of Wales (1911); Brut y Tywysogion
(Williams ab Ithel's text and translation, 1860, as held in the site's library); Gerald of Wales's Itinerary (Everyman
edition, 1908, with Colt Hoare's notes); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History
Online); the castle's own pages (cardigancastle.com). The older keys (g02-, g04-, g05-, g07-, b3f-, b3g-, ch1-, kw-,
lp-, pm-, bt-) stay where they were and are reused.
House rules (EDITORIAL.md): the Lord Rhys and his sons told proudly; the quarrels of the sons told plainly, with no hard
words (the Brut's own hard words about Maelgwn in 1199 are left out, and only its name for the castle, 'the key of all
Wales', is kept). Left out: Lewis's stories of garrisons put to the sword in 1220 and 1223. No source could be found for a
house called "Castell Gwalchmai", so the page names only Castle Green House, as the castle's own pages do."""
from person_long_common import src

LONG, CITES = {}, {}

_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_BRUT = "https://historyofwales.cymru/en/library/brut-tywysogion-1171-1200"
_BRUT1 = "https://historyofwales.cymru/en/library/brut-tywysogion-1100-1135"
_BRUT2 = "https://historyofwales.cymru/en/library/brut-tywysogion-1136-1170"
_BRUT3 = "https://historyofwales.cymru/en/library/brut-tywysogion-1201-1240"
_BRUT4 = "https://historyofwales.cymru/en/library/brut-tywysogion-1241-1282"
_GER = "https://archive.org/details/itinerarythroug00girauoft"
_LEWIS = "https://www.british-history.ac.uk/topographical-dict/wales/pp158-180"
_CC = "https://cardigancastle.com/history/"
_CCX = "https://cardigancastle.com/attractions/explore-the-castle/"

_LL_BY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")
_BRUT_BY = ("ed. and trans. John Williams ab Ithel, Rolls Series, 1860", "gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, 1860")
_GER_BY = ("Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman’s Library, 1908", "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, 1908")
_LEWIS_BY = ("Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online")
_CC_BY = ("Cadwgan Building Preservation Trust, Cardigan Castle", "Ymddiriedolaeth Cadwraeth Adeiladu Cadwgan, Castell Aberteifi")


def _ll(key, title, note):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", title, _LL_BY[0], _LL_BY[1], note[0], note[1], url=_LL2)


def _br(key, note, url):
    CITES[key] = src("Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes",
                     _BRUT_BY[0], _BRUT_BY[1], note[0], note[1], url=url)


def _ge(key, title, note):
    CITES[key] = src("Gerald of Wales, Itinerary", "Gerallt Gymro, Itinerary", title, _GER_BY[0], _GER_BY[1], note[0], note[1], url=_GER)


def _lw(key, note):
    CITES[key] = src("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
                     "A Topographical Dictionary of Wales, ‘Cardigan’", _LEWIS_BY[0], _LEWIS_BY[1], note[0], note[1], url=_LEWIS)


def _cc(key, title, note, url):
    CITES[key] = src("Cardigan Castle", "Castell Aberteifi", title, _CC_BY[0], _CC_BY[1], note[0], note[1], url=url)


# ---------- J. E. Lloyd, A History of Wales (1911), volume II ----------
_ll("ct-lloyd-dingeraint", "A History of Wales, ch. XII, p. 401 and note",
    ("At the beginning of July 1093 Earl Roger of Montgomery occupied Ceredigion and built the first Norman castle there, "
     "near the mouth of the Teifi, at a spot then known as Din Geraint (‘Geraint’s fastness’), in later times Aberteifi and "
     "Cardigan; the name Cardigan is a corruption of Ceredigion, and as the name of the town it first occurs, as ‘Caradigan’, "
     "under the year 1136.",
     "Ddechrau Gorffennaf 1093 meddiannodd yr Iarll Roger o Drefaldwyn Geredigion a chodi’r castell Normanaidd cyntaf yno, "
     "ger aber y Teifi, mewn man a elwid bryd hynny yn Din Geraint (‘caer Geraint’), yn ddiweddarach Aberteifi a Cardigan; "
     "llygriad o Ceredigion yw’r enw Cardigan, ac fel enw’r dref fe’i ceir gyntaf, fel ‘Caradigan’, dan y flwyddyn 1136."))
_ll("ct-lloyd-1110", "A History of Wales, ch. XII, pp. 425–426",
    ("In 1110 Henry I gave Ceredigion to Gilbert fitz Richard of Clare, who took the four cantrefs and built two castles, one "
     "near the mouth of the Ystwyth and the other at Din Geraint by the mouth of the Teifi, ‘where Earl Roger had formerly "
     "placed a castle’; this was the castle of Cardigan, ‘posted on a little hill which commanded the tidal reach of the "
     "Teifi just where it was crossed by the bridge giving access to Cemais and the south’.",
     "Yn 1110 rhoddodd Harri I Geredigion i Gilbert fitz Richard o Clare, a gymerodd y pedwar cantref a chodi dau gastell, un "
     "ger aber Ystwyth a’r llall yn Din Geraint ger aber y Teifi, lle bu’r Iarll Roger wedi codi castell o’r blaen; hwn oedd "
     "castell Aberteifi, ar fryncyn bach a reolai rannau llanw’r Teifi yn union lle’r oedd y bont yn ei chroesi i Gemais a’r de."))
_ll("ct-lloyd-1136", "A History of Wales, ch. XIII, pp. 472–474",
    ("In 1136 the Welsh host came with foot soldiers innumerable and many hundreds of well-armed horsemen, ‘for the Welsh had "
     "now learnt the arts of knighthood’, and made straight for Cardigan, the principal castle of the province; the Norman "
     "array at Crug Mawr was led by Stephen, the constable of the castle, Robert fitz Martin, lord of Cemais, and William and "
     "Maurice, sons of Gerald of Windsor; the fire in the town swept away the church of Holy Trinity; only the castle stood "
     "intact and gave refuge to a small company, among them the widow of Richard fitz Gilbert, a sister of the Earl of Chester.",
     "Yn 1136 daeth llu’r Cymry â gwŷr traed dirifedi a channoedd lawer o farchogion arfog, oherwydd roedd y Cymry bellach wedi "
     "dysgu crefft marchogaeth, ac aethant yn syth am Aberteifi, prif gastell y dalaith; yng Nghrug Mawr arweinid y fyddin "
     "Normanaidd gan Stephen, cwnstabl y castell, Robert fitz Martin, arglwydd Cemais, a William a Maurice, meibion Gerallt o "
     "Windsor; ysgubodd y tân yn y dref eglwys y Drindod ymaith; dim ond y castell a safodd yn gyfan a rhoi lloches i gwmni "
     "bach, yn eu plith weddw Richard fitz Gilbert, chwaer Iarll Caer."))
_ll("ct-lloyd-1138", "A History of Wales, ch. XIII, pp. 475–476",
    ("In 1138 the two northern princes, aided by Anarawd and Cadell ap Gruffydd, brought a Danish fleet of fifteen ships into "
     "the mouth of the Teifi to besiege by land and sea the little force that still held out in Cardigan Castle; the garrison "
     "beat off the attack, and the Danes sacked St Dogmaels; the castle was not captured for many years; Ceredigion was "
     "divided, Cadwaladr ruling the north from the Aeron to the Dyfi from Aberystwyth, and Owain’s son Hywel the south.",
     "Yn 1138 daeth y ddau dywysog o’r gogledd, gyda chymorth Anarawd a Chadell ap Gruffudd, â llynges o bymtheg o longau "
     "Daniaid i aber y Teifi i warchae o’r tir ac o’r môr ar y llu bach a ddaliai Gastell Aberteifi o hyd; gyrrodd y garsiwn yr "
     "ymosodiad yn ôl, ac ysbeiliodd y Daniaid Landudoch; ni chipiwyd y castell am flynyddoedd lawer; rhannwyd Ceredigion, "
     "Cadwaladr yn rheoli’r gogledd o Aeron i Ddyfi o Aberystwyth, a Hywel fab Owain y de."))
_ll("ct-lloyd-1145", "A History of Wales, ch. XIII, pp. 503–505 and notes",
    ("After the conquests of Owain and Cadwaladr, Cadwaladr held Ceredigion between the Aeron and the Dyfi and Hywel ab Owain "
     "between the Aeron and the Teifi; Robert fitz Stephen still held Cardigan castle for the Clares, for though Hywel and "
     "his brother Cynan in 1145 raided the town and carried off much booty, ‘they are not credited with the capture of the "
     "fortress which had so long resisted the onslaughts of the Welsh’; about 1145 Earl Gilbert confirmed the church of Holy "
     "Trinity at Cardigan, then held by Edward the priest, to St Peter’s, Gloucester; in 1149 Cadwaladr handed his share and "
     "his castle of Llanrhystud to his son Cadfan, and in 1150 Hywel took them and was lord of the whole province; then "
     "Cadell, Maredudd and Rhys, ‘vindicating the ancient territorial rights of their house’, took from him all south of the "
     "Aeron, in 1151 most of the north, rebuilding Ystrad Meurig, and two years later the reconquest was complete.",
     "Wedi concwestau Owain a Chadwaladr, daliai Cadwaladr Geredigion rhwng Aeron a Dyfi a Hywel ab Owain rhwng Aeron a Theifi; "
     "daliai Robert fitz Stephen gastell Aberteifi i’r Clariaid o hyd, oherwydd er i Hywel a’i frawd Cynan ysbeilio’r dref yn "
     "1145 a dwyn llawer o ysbail, ni ddywedir iddynt gipio’r gaer a wrthsafodd ymosodiadau’r Cymry cyhyd; tua 1145 "
     "cadarnhaodd yr Iarll Gilbert eglwys y Drindod yn Aberteifi, a ddelid bryd hynny gan Edward yr offeiriad, i Abaty Sant "
     "Pedr, Caerloyw; yn 1149 rhoddodd Cadwaladr ei ran a’i gastell yn Llanrhystud i’w fab Cadfan, ac yn 1150 cipiodd Hywel "
     "hwy a dod yn arglwydd y dalaith gyfan; yna cymerodd Cadell, Maredudd a Rhys, gan hawlio hen dir eu tŷ, bopeth i’r de o "
     "Aeron oddi arno, yn 1151 y rhan fwyaf o’r gogledd, gan ailgodi Ystrad Meurig, a dwy flynedd wedyn roedd yr adennill yn gyflawn."))
_ll("ct-lloyd-1171", "A History of Wales, ch. XV, p. 541",
    ("In the summer of 1171 Rhys ‘had resolved to make Aberteifi the chief stronghold of his dominions; on the ruins of the "
     "dismantled fortress of Robert fitz Stephen there arose ere long a brand new castle of stone and mortar, a visible "
     "emblem of the power of a prince who … was resolved henceforth to be recognised not only as a great Welsh chieftain but "  # chieftain-ok (quote)
     "also as a great baron of the realm’; from then on he held a position of unquestioned supremacy in South Wales.",
     "Yn haf 1171 roedd Rhys wedi penderfynu gwneud Aberteifi’n brif gadarnle ei diroedd; ar adfeilion caer ddrylliedig Robert "
     "fitz Stephen cododd cyn hir gastell newydd sbon o garreg a morter, arwydd gweladwy o rym tywysog a oedd yn benderfynol o "
     "gael ei gydnabod nid yn unig yn dywysog mawr o Gymro ond hefyd yn farwn mawr y deyrnas; o hynny ymlaen daliai "
     "oruchafiaeth ddiamheuol yn Neheudir Cymru."))
_ll("ct-lloyd-1176", "A History of Wales, ch. XV, pp. 548–549 and notes",
    ("The great festival held by the Lord Rhys at Christmastide 1176 ‘was celebrated in the new castle of Aberteifi, and is of "
     "special interest as the occasion of the first Eisteddfod of which there is trustworthy record’; the name is not used, "
     "‘but its features are unmistakable’: it was proclaimed twelve months ahead, ‘in accordance with a custom which is still "
     "followed’, with competitors from all Wales and from England, Scotland and Ireland; one contest was for the bards of North "
     "and South Wales in the Welsh metres, the other musical, open to the minstrels of any nation and any instrument, harpists, "
     "crowders and pipers; each prize was a chair, ‘suggested, no doubt, by the chair which was won by the successful "
     "pencerdd’, with gifts from ‘the bounteous giver of the feast’; the musical chair went to one of Rhys’s own subjects and "
     "the poetic honours to the men of Gwynedd; ‘North and South joined to do honour in this memorable gathering to the prince "
     "whose gifts of leadership had made him the first Welshman of his time’; the original of the Brut, a contemporary "
     "chronicle, is the authority for the event; the later Gwentian Brut is the sole authority for eisteddfodau in 1107 (for 1109) and 1135 (for 1136).",
     "Dathlwyd yr ŵyl fawr a gynhaliodd yr Arglwydd Rhys adeg Nadolig 1176 yng nghastell newydd Aberteifi, ac mae o ddiddordeb "
     "arbennig fel achlysur yr Eisteddfod gyntaf y mae cofnod dibynadwy ohoni; nid yw’r enw’n cael ei ddefnyddio, ond mae ei "
     "nodweddion yn ddigamsyniol: fe’i cyhoeddwyd ddeuddeng mis ymlaen llaw, yn ôl arfer a ddilynir o hyd, gyda chystadleuwyr o "
     "Gymru gyfan ac o Loegr, yr Alban ac Iwerddon; roedd un gystadleuaeth i feirdd y Gogledd a’r De yn y mesurau Cymraeg, a’r "
     "llall yn gerddorol, yn agored i gerddorion o unrhyw genedl ac unrhyw offeryn, telynorion, crythorion a phibyddion; cadair "
     "oedd pob gwobr, wedi’i hawgrymu, yn ddiau, gan y gadair a enillai’r pencerdd, gyda rhoddion gan noddwr hael y wledd; aeth "
     "cadair y gerdd i un o ddeiliaid Rhys ei hun a chlod y beirdd i wŷr Gwynedd; unodd y Gogledd a’r De yn y cynulliad cofiadwy "
     "hwn i anrhydeddu’r tywysog a oedd, drwy ei ddawn i arwain, yn Gymro cyntaf ei oes; cronicl cyfoes, gwreiddiol y Brut, yw’r "
     "awdurdod am y digwyddiad; y Brut Gwentaidd diweddarach yw’r unig awdurdod am eisteddfodau yn 1107 (am 1109) a 1135 (am 1136)."))
_ll("ct-lloyd-pencerdd", "A History of Wales, ch. XIV, pp. 530–531",
    ("In the Welsh laws the ‘bardd teulu’ was the chief minstrel of the court, one of its twenty-four officers, whose duties "
     "towards the household troops included singing ‘The Monarchy of Pictland’ before the ranks arrayed for battle; the "
     "‘pencerdd’ or chief poet filled no place in the service of the crown but was the head of the whole bardic community of "
     "the kingdom, taking precedence even of the bardd teulu; the symbol of his authority was the chair in which he sat, won in "
     "a poetic competition, so that he is sometimes styled the ‘chaired bard’; ‘unlike his modern successor, who wins a chair "
     "in a National Eisteddfod’, the pencerdd held his place for life; the king gave him a harp as the perquisite of his office.",
     "Yng nghyfreithiau Cymru y ‘bardd teulu’ oedd prif fardd y llys, un o’i bedwar swyddog ar hugain, ac un o’i ddyletswyddau "
     "tuag at y teulu, gosgordd y brenin, oedd canu ‘Unbeiniaeth Prydain’ o flaen y rhengoedd wedi’u trefnu i’r frwydr; nid oedd "
     "gan y ‘pencerdd’ le yng ngwasanaeth y brenin ond ef oedd pennaeth holl gymdeithas y beirdd yn y deyrnas, uwchlaw hyd yn oed "
     "y bardd teulu; arwydd ei awdurdod oedd y gadair yr eisteddai ynddi, a enillid mewn cystadleuaeth farddol, fel y gelwir ef "
     "weithiau’n ‘fardd cadeiriog’; yn wahanol i’w olynydd modern, sy’n ennill cadair yn yr Eisteddfod Genedlaethol, daliai’r "
     "pencerdd ei le am oes; rhoddai’r brenin iddo delyn yn dâl ei swydd."))
_ll("ct-lloyd-1188", "A History of Wales, ch. XVI, p. 564",
    ("In 1188 the Lord Rhys smoothed the path of Archbishop Baldwin in every possible way, met him with all respect on his entry "
     "into south Wales, ‘entertained him bountifully at his castle of Aberteifi and was all but persuaded to take the cross’; "
     "four days of the tour were given to Ceredigion.",
     "Yn 1188 hwylusodd yr Arglwydd Rhys daith yr Archesgob Baldwin ym mhob ffordd bosibl, ei gyfarfod â phob parch wrth iddo ddod "
     "i Ddeheudir Cymru, ei groesawu’n hael yn ei gastell yn Aberteifi, a bu ond y dim iddo gymryd y groes; rhoddwyd pedwar "
     "diwrnod o’r daith i Geredigion."))
_ll("ct-lloyd-sons", "A History of Wales, ch. XVI, pp. 577–582",
    ("Gruffydd, the eldest son of the Lord Rhys by his wife, usually acted with Rhys Gryg, while Maelgwn, a man of courage and "
     "enterprise who had won fame by a raid on Tenby in 1187, had his home and chief support in Ceredigion, and Gruffydd was "
     "strong in Ystrad Tywi; the rivalry of the two brothers, Lloyd writes, troubled the whole of South Wales; from 1189 to "
     "1192 Maelgwn was held captive, and the Lord Rhys won his release; in his last years Rhys led one more great campaign, "
     "burning Carmarthen town and taking Colwyn, Radnor and Painscastle; in the course of the fighting a good part of the "
     "town of Aberteifi was destroyed; Rhys died on 28 April 1197, ‘the greatest of the princes of Deheubarth’.",
     "Gruffudd, mab hynaf yr Arglwydd Rhys o’i wraig, a weithredai fel arfer gyda Rhys Gryg, tra bod Maelgwn, gŵr dewr a mentrus a "
     "enillodd glod drwy ymosod ar Ddinbych-y-pysgod yn 1187, â’i gartref a’i brif gefnogaeth yng Ngheredigion, a Gruffudd yn "
     "gryf yn Ystrad Tywi; roedd ymryson y ddau frawd, medd Lloyd, yn aflonyddu ar Ddeheudir Cymru gyfan; o 1189 hyd 1192 bu "
     "Maelgwn yn gaeth, ac enillodd yr Arglwydd Rhys ei ryddid; yn ei flynyddoedd olaf arweiniodd Rhys un ymgyrch fawr arall, "
     "gan losgi tref Caerfyrddin a chipio Colwyn, Maesyfed a Chastell Paen; yn ystod yr ymladd dinistriwyd rhan helaeth o dref "
     "Aberteifi; bu Rhys farw ar 28 Ebrill 1197, y mwyaf o dywysogion Deheubarth."))
_ll("ct-lloyd-1199", "A History of Wales, ch. XVII, pp. 617–618",
    ("After the Lord Rhys’s death Gruffydd won from Maelgwn all Ceredigion except the castles of Cardigan and Ystrad Meurig, "
     "and in 1199 took Cilgerran; on 3 December 1199 King John by charter granted Maelgwn the four cantrefs of Ceredigion and "
     "that of Emlyn, on condition that he resign to the crown the castle of Cardigan and the commote of Is Hirwen; a few months "
     "later the transfer was made; ‘The “Key of Wales”, as it is elsewhere termed, was again placed in English hands’.",
     "Wedi marw’r Arglwydd Rhys enillodd Gruffudd oddi ar Faelgwn Geredigion gyfan ond cestyll Aberteifi ac Ystrad Meurig, ac yn "
     "1199 cipiodd Gilgerran; ar 3 Rhagfyr 1199 rhoddodd y Brenin John i Faelgwn drwy siarter bedwar cantref Ceredigion a "
     "chantref Emlyn, ar yr amod ei fod yn ildio castell Aberteifi a chwmwd Is Hirwen i’r goron; ymhen ychydig fisoedd gwnaed y "
     "trosglwyddiad; aeth ‘Allwedd Cymru’, fel y’i gelwir mewn man arall, eto i ddwylo Seisnig."))
_ll("ct-lloyd-1218", "A History of Wales, ch. XVII, pp. 652–653 and ch. XVIII, p. 657",
    ("At Worcester in March 1218 Llywelyn did homage to the young Henry III and was confirmed in all his conquests; the royal "
     "castles of Cardigan and Carmarthen were formally placed in his custody, to be kept at his own charge until the king came "
     "of age; at Shrewsbury in July 1221 Rhys Ieuanc complained that, though Maelgwn had received Carmarthen under the "
     "partition of 1216, he himself had not been given Cardigan, and Llywelyn yielded the point.",
     "Yng Nghaerwrangon ym Mawrth 1218 talodd Llywelyn wrogaeth i’r Harri III ifanc a chael ei gadarnhau yn ei holl goncwestau; "
     "rhoddwyd cestyll brenhinol Aberteifi a Chaerfyrddin yn ffurfiol yn ei ofal, i’w cadw ar ei gost ei hun nes i’r brenin "
     "ddod i oed; yn Amwythig yng Ngorffennaf 1221 cwynodd Rhys Ieuanc, er i Faelgwn gael Caerfyrddin yn ôl rhaniad 1216, na "
     "chafodd ef Aberteifi, ac ildiodd Llywelyn y pwynt."))
_ll("ct-lloyd-1226", "A History of Wales, ch. XVIII, pp. 664 and 669",
    ("In August 1226 the king took from William Marshal the custody of the castles of Cardigan and Carmarthen and gave them to "
     "his own officers; in 1229 the justiciar Hubert de Burgh was invested with the lordships of Cardigan and Carmarthen, made "
     "into a new marcher holding held by the service of five knights, and Lloyd judges that his aim was to wield in South Wales "
     "the authority Llywelyn held in the North.",
     "Yn Awst 1226 cymerodd y brenin oddi ar William Marshal ofal cestyll Aberteifi a Chaerfyrddin a’u rhoi i’w swyddogion ei hun; "
     "yn 1229 cafodd yr ustus Hubert de Burgh arglwyddiaethau Aberteifi a Chaerfyrddin, a wnaed yn ddaliad newydd yn y Mers am "
     "wasanaeth pum marchog, a barn Lloyd yw mai ei nod oedd cael yn Neheudir Cymru yr awdurdod a oedd gan Lywelyn yn y Gogledd."))
_ll("ct-lloyd-1231", "A History of Wales, ch. XVIII, pp. 674–675",
    ("In 1231 Maelgwn the Younger, with Rhys Gryg and Owain ap Gruffydd, burnt the town of Cardigan up to the castle gates; "
     "the castle was then battered into surrender within a few days, and Lloyd says the campaign closed with an achievement "
     "which gave Llywelyn peculiar pleasure.",
     "Yn 1231 llosgodd Maelgwn Fychan, gyda Rhys Gryg ac Owain ap Gruffudd, dref Aberteifi hyd at byrth y castell; yna "
     "curwyd y castell i ildio o fewn ychydig ddyddiau, a dywed Lloyd i’r ymgyrch gau â champ a roddodd foddhad arbennig "
     "i Lywelyn."))
_ll("ct-lloyd-1240", "A History of Wales, ch. XIX, pp. 695–697 and notes",
    ("After Llywelyn’s death in 1240 Earl Gilbert Marshal claimed Cardigan under a royal grant and sent an army under his "
     "brother Walter to the mouth of the Teifi, ‘where the keep of Cardigan was rebuilt and English ascendancy restored, in "
     "spite of the resistance of Maelgwn Fychan, the Welsh lord of Southern Ceredigion’; when Gilbert died after a tournament "
     "in June 1241 Henry III took Cardigan and Carmarthen back into his own hands; on 17 August 1245 Nicholas de Meules was made "
     "keeper of the castles of Cardigan and Carmarthen; on 26 September 1250 Robert Waleran had their custody; in 1254 Henry "
     "gave his son Edward Wales, including the lordships of Cardigan, Carmarthen, Montgomery and Builth.",
     "Wedi marw Llywelyn yn 1240 hawliodd yr Iarll Gilbert Marshal Aberteifi dan grant brenhinol ac anfon byddin dan ei frawd "
     "Walter i aber y Teifi, lle’r ailgodwyd gorthwr Aberteifi ac adfer goruchafiaeth Seisnig, er gwaethaf gwrthwynebiad Maelgwn "
     "Fychan, arglwydd Cymreig De Ceredigion; pan fu farw Gilbert wedi twrnamaint ym Mehefin 1241 cymerodd Harri III Aberteifi a "
     "Chaerfyrddin yn ôl i’w law ei hun; ar 17 Awst 1245 gwnaed Nicholas de Meules yn geidwad cestyll Aberteifi a Chaerfyrddin; "
     "ar 26 Medi 1250 Robert Waleran oedd â’u gofal; yn 1254 rhoddodd Harri Gymru i’w fab Edward, gan gynnwys arglwyddiaethau "
     "Aberteifi, Caerfyrddin, Trefaldwyn a Buellt."))

# ---------- Brut y Tywysogion (Williams ab Ithel, 1860) ----------
_br("ct-brut-1107",
    ("Under 1107 (for 1110): the king gave Gilbert the land of Cadwgan ap Bleddyn; he went to Ceredigion, took possession of it "
     "and built two castles, one opposite Llanbadarn near the mouth of the Ystwyth, ‘and the other contiguous to Aberteivi, at "
     "the place called Dingeraint, where earl Robert had before then founded a castle’.",
     "Dan 1107 (am 1110): rhoddodd y brenin dir Cadwgan ap Bleddyn i Gilbert; aeth i Geredigion, ei meddiannu a chodi dau "
     "gastell, un gyferbyn â Llanbadarn ger aber Ystwyth, a’r llall gerllaw Aberteifi, yn y lle a elwir Dingeraint, lle "
     "sefydlasai iarll gastell cyn hynny."), _BRUT1)
_br("ct-brut-1145",
    ("Under 1145: Cadell ap Gruffudd took the castle of Dinweileir; a little afterwards he and Hywel ab Owain overcame the "
     "castle of Carmarthen ‘in a severe struggle’; when the French and Flemings came suddenly to attack it, Maredudd ap "
     "Gruffudd, its young keeper, urged on his men and drove the enemy back; then Cadell and his brothers Maredudd and Rhys "
     "took Llansteffan, where Maredudd pushed back the scaling ladders so that the attackers fell into the ditch.",
     "Dan 1145: cipiodd Cadell ap Gruffudd gastell Dinweileir; ychydig wedyn gorchfygodd ef a Hywel ab Owain gastell Caerfyrddin "
     "mewn brwydr galed; pan ddaeth y Ffrancod a’r Fflemingiaid yn sydyn i ymosod arno, anogodd Maredudd ap Gruffudd, ei geidwad "
     "ifanc, ei wŷr a gyrru’r gelyn yn ôl; yna cipiodd Cadell a’i frodyr Maredudd a Rhys Lansteffan, lle gwthiodd Maredudd yr "
     "ysgolion yn ôl nes i’r ymosodwyr gwympo i’r ffos."), _BRUT2)
_br("ct-brut-1171",
    ("Under 1171: the Lord Rhys built the castle of Aberteivi with stone and mortar, which he had demolished when he took it "
     "from the earl of Clare; Rhys went from the castle of Aberteivi to Pembroke to speak with the king, on a Saturday; and he "
     "ordered the horses he had promised the king to be gathered at Aberteivi, ready to be sent.",
     "Dan 1171: cododd yr Arglwydd Rhys gastell Aberteifi â charreg a morter, a ddinistriasai pan gymerodd ef oddi ar iarll Clare; "
     "aeth Rhys o gastell Aberteifi i Benfro i siarad â’r brenin, ar ddydd Sadwrn; a gorchmynnodd gasglu’r meirch a addawsai i’r "
     "brenin yn Aberteifi, yn barod i’w hanfon."), _BRUT)
_br("ct-brut-1176",
    ("Under 1176: ‘the lord Rhys held a grand festival at the castle of Aberteivi’ (Welsh: ‘gwled arbennic yn castell Aber "
     "Teiui’), with two kinds of contest, one between the bards and poets and the other between the harpers, fiddlers, pipers "
     "and other players; two chairs for the victors, which he enriched with vast gifts; a young man of his own court, son to "
     "Cibon the fiddler, won in instrumental song and the men of Gwynedd in vocal song; ‘all the other minstrels obtained from "
     "the lord Rhys as much as they asked for, so that there was no one excluded’; proclaimed a year before ‘throughout Wales "
     "and England and Prydyn and Ireland, and many other countries’.",
     "Dan 1176: cynhaliodd yr Arglwydd Rhys ‘wled arbennic yn castell Aber Teiui’, gyda dau fath o ymryson, un rhwng y beirdd a’r "
     "prydyddion a’r llall rhwng y telynorion, y crythorion, y pibyddion a cherddorion eraill; dwy gadair i’r buddugwyr, a "
     "gyfoethogodd â rhoddion mawr; gŵr ieuanc o’i lys ei hun, mab Cibon y crythor, a orfu ar gerdd dant, a gwŷr Gwynedd ar gerdd "
     "dafod; cafodd yr holl gerddorion eraill gan yr Arglwydd Rhys gymaint ag a ofynasant, fel na wrthodwyd neb; fe’i cyhoeddwyd "
     "flwyddyn cyn ei chynnal drwy Gymru a Lloegr a Phrydyn ac Iwerddon a llawer gwlad arall."), _BRUT)
_br("ct-brut-1198",
    ("Under 1198 (for 1198–9): Maelgwn ap Rhys took Aberteivi and the castle of Ystrad Meurug after his brother Gruffudd had "
     "gone into an English prison; that year Gruffudd ‘manfully got possession of his share of his territory from Maelgwn his "
     "brother, excepting two castles, namely, Aberteivi and Ystrad Meurug’; Maelgwn swore before monks to deliver Aberteivi to "
     "Gruffudd on a fixed day, but kept the castle.",
     "Dan 1198 (am 1198–9): cymerodd Maelgwn ap Rhys Aberteifi a chastell Ystrad Meurig wedi i’w frawd Gruffudd fynd i garchar "
     "Seisnig; y flwyddyn honno cafodd Gruffudd ei ran o’r tir yn ôl yn wrol oddi ar Faelgwn ei frawd, ac eithrio dau gastell, "
     "sef Aberteifi ac Ystrad Meurig; tyngodd Maelgwn gerbron mynaich y rhoddai Aberteifi i Ruffudd ar ddiwrnod penodol, ond "
     "cadwodd y castell."), _BRUT)
_br("ct-brut-1200",
    ("Under 1200: Maelgwn ap Rhys gave up Aberteivi to the English, the chronicler calling the castle ‘the key of all Wales’ "
     "(Welsh: ‘Aber Teiui allwed holl Gymry’).",
     "Dan 1200: ildiodd Maelgwn ap Rhys Aberteifi i’r Saeson, a’r croniclwr yn galw’r castell yn ‘allwed holl Gymry’."), _BRUT)
_br("ct-brut-1231",
    ("Under 1231: young Maelgwn, son of Maelgwn ap Rhys, burned Aberteivi to the gate of the castle and returned with great "
     "spoil, and broke down the bridge of Aberteivi; then he came with Owain ap Gruffudd, his cousin, and the men of Llywelyn "
     "ab Iorwerth, to fight against the castle, ‘and before the end of a few days, they broke the castle with engines and the "
     "garrison was compelled to quit the walls, and to deliver up the castle’.",
     "Dan 1231: llosgodd Maelgwn ieuanc, mab Maelgwn ap Rhys, Aberteifi hyd at borth y castell a dychwelyd ag ysbail fawr, a "
     "thorri pont Aberteifi; yna daeth gydag Owain ap Gruffudd, ei gefnder, a gwŷr Llywelyn ab Iorwerth, i ymladd yn erbyn y "
     "castell, a chyn pen ychydig ddyddiau torasant y castell â pheiriannau a gorfu i’r garsiwn adael y muriau ac ildio’r castell."), _BRUT3)
_br("ct-brut-1240",
    ("Under 1240: Llywelyn ab Iorwerth, prince of Wales, died, ‘the man whose good works it would be difficult to enumerate’, "
     "and was buried at Aberconwy; Dafydd his son reigned after him; ‘and then the English sent Walter Marshall, and an army "
     "with him, to fortify Aberteivi’.",
     "Dan 1240: bu farw Llywelyn ab Iorwerth, tywysog Cymru, y gŵr y byddai’n anodd rhifo ei weithredoedd da, a’i gladdu yn "
     "Aberconwy; teyrnasodd Dafydd ei fab ar ei ôl; ac yna anfonodd y Saeson Walter Marshal, a byddin gydag ef, i gadarnhau Aberteifi."), _BRUT3)

# ---------- Gerald of Wales, The Itinerary through Wales (1188) ----------
_ge("ct-gerald-1188", "The Itinerary through Wales, book II, chapters 2–3 and 5, with Colt Hoare’s notes",
    ("The archbishop hastened through Cemais to meet Prince Rhys at Aberteivi; they slept at St Dogmaels and next day at "
     "Aberteivi ‘were handsomely entertained by prince Rhys’; ‘On the Cemmeis side of the river, not far from the bridge’, with "
     "Rhys and his two sons Maelgwn and Gruffudd present, the archbishop and the archdeacon preached and many took the cross; "
     "near the head of the bridge the people marked out the site for a chapel on a green plain, the altar to stand where the "
     "archbishop had stood (Colt Hoare’s note: a field near the end of the bridge was still called Park y Cappel, the Chapel "
     "Field); the Teifi ‘abounds with the finest salmon, more than any other river of Wales’, with a fishery at Cilgerran, and "
     "was the only river in Wales or England that had beavers; Rhys accompanied them from the castle of Aberteivi throughout "
     "Cardiganshire to the Dyfi.",
     "Brysiodd yr archesgob drwy Gemais i gyfarfod y Tywysog Rhys yn Aberteifi; cysgasant yn Llandudoch a thrannoeth yn Aberteifi "
     "fe’u croesawyd yn hael gan y Tywysog Rhys; ar ochr Cemais i’r afon, heb fod ymhell o’r bont, gyda Rhys a’i ddau fab Maelgwn "
     "a Gruffudd yno, pregethodd yr archesgob a’r archddiacon a chymerodd llawer y groes; ger pen y bont nododd y bobl safle "
     "capel ar faes gwyrdd, a’r allor i sefyll lle safodd yr archesgob (nodyn Colt Hoare: gelwid cae ger pen y bont yn Barc y "
     "Capel o hyd); mae’r Teifi’n llawn o’r eogiaid gorau, mwy nag unrhyw afon yng Nghymru, gyda physgodfa yng Nghilgerran, a hi "
     "oedd yr unig afon yng Nghymru neu Loegr â llostlydan ynddi; aeth Rhys gyda hwy o gastell Aberteifi drwy Geredigion gyfan "
     "hyd at y Ddyfi."))
_ge("ct-gerald-crugmawr", "The Itinerary through Wales, book II, chapter 3",
    ("From Cilgerran towards Lampeter they left ‘Cruc Mawr, i.e. the great hill, near Aberteivi’ on their left; ‘On this spot "
     "Gruffydd, son of Rhys ap Tewdwr, soon after the death of king Henry I., by a furious onset gained a signal victory "
     "against the English army’; a tumulus stood on its summit.",
     "O Gilgerran tua Llanbedr gadawsant ‘Cruc Mawr, sef y bryn mawr, ger Aberteifi’ ar y chwith; yn y fan hon, yn fuan wedi "
     "marw’r brenin Harri I, enillodd Gruffudd fab Rhys ap Tewdwr fuddugoliaeth nodedig ar y fyddin Seisnig drwy ruthr ffyrnig; "
     "safai twmpath ar ei gopa."))
_ge("ct-gerald-spang", "Introduction by W. Llewelyn Williams, p. xi",
    ("Gerald records that John Spang, the Lord Rhys’s fool, said to his master at Cardigan after Gerald had preached the "
     "Crusade: ‘You owe a great debt, O Rhys, to your kinsman, the archdeacon, who has taken a hundred or so of your men to "
     "serve the Lord; for if he had only spoken in Welsh, you would not have had a soul left.’",
     "Mae Gerallt yn cofnodi i John Spang, ffŵl yr Arglwydd Rhys, ddweud wrth ei feistr yn Aberteifi wedi i Gerallt bregethu’r "
     "Groesgad: ‘Mae arnat ddyled fawr, Rhys, i’th gâr, yr archddiacon, a gymerodd ryw gant o’th wŷr i wasanaethu’r Arglwydd; "
     "pe bai ond wedi siarad Cymraeg, ni fyddai gennyt un enaid ar ôl.’"))

# ---------- Samuel Lewis, A Topographical Dictionary of Wales (1849) ----------
_lw("ct-lewis-1136",
    ("Of the battle of 1136 near Aberteivy between the allied Welsh and the Norman, English and Flemish forces: ‘the latter "
     "suffered a total defeat, having, according to the testimony of Giraldus Cambrensis, 3000 men killed, and a great number "
     "drowned in the Teivy by the breaking down of a bridge in the line of their retreat’; in 1144 Hywel and Cynan, sons of "
     "Owain Gwynedd, ‘raising a considerable army, obtained a signal victory over the Normans and Flemings at Aberteivy’ and, "
     "in Lewis’s reading, retook the town and castle, placed a strong garrison in the castle and returned home ‘laden with "
     "honour and with spoil’.",
     "Am frwydr 1136 ger Aberteifi rhwng y Cymry a lluoedd y Normaniaid, y Saeson a’r Fflemingiaid: fe’u trechwyd yn llwyr, gan "
     "golli, yn ôl tystiolaeth Gerallt Gymro, 3000 o wŷr wedi’u lladd a llawer wedi boddi yn y Teifi pan dorrodd pont ar eu "
     "ffordd yn ôl; yn 1144 enillodd Hywel a Chynan, meibion Owain Gwynedd, ‘gan godi byddin sylweddol’, fuddugoliaeth nodedig "
     "ar y Normaniaid a’r Fflemingiaid yn Aberteifi ac, yn ôl darlleniad Lewis, adennill y dref a’r castell, gosod garsiwn cryf "
     "yn y castell a dychwelyd adref yn llwythog o glod ac ysbail."))
_lw("ct-lewis-1171",
    ("In 1171 Rhys marched a long cavalcade of eighty-six horses from Cardigan to Pembroke and presented them to Henry II on "
     "his way to Ireland; after completing the castle he held there in 1176 a grand festival and eisteddfod, proclaimed a year "
     "before in England, Scotland, Ireland and Wales, ‘from all these countries numerous distinguished guests arrived, and all "
     "the bards of Wales were present’; after deeds of arms the bards were assembled in the great hall; in 1188 Rhys "
     "sumptuously entertained Archbishop Baldwin and Giraldus, first at St Dogmaels and the next day in his castle of Cardigan.",
     "Yn 1171 arweiniodd Rhys osgordd hir o chwe cheffyl a phedwar ugain o Aberteifi i Benfro a’u cyflwyno i Harri II ar ei "
     "ffordd i Iwerddon; wedi gorffen y castell cynhaliodd yno yn 1176 ŵyl fawr ac eisteddfod, wedi’i chyhoeddi flwyddyn ymlaen "
     "llaw yn Lloegr, yr Alban, Iwerddon a Chymru; daeth llawer o westeion nodedig o’r gwledydd hyn i gyd, ac roedd holl feirdd "
     "Cymru yno; wedi campau arfau casglwyd y beirdd yn y neuadd fawr; yn 1188 croesawodd Rhys yr Archesgob Baldwin a Gerallt yn "
     "foethus, yn gyntaf yn Llandudoch a thrannoeth yn ei gastell yn Aberteifi."))
_lw("ct-lewis-later",
    ("Edward I, after his conquest, resided a month in the castle while settling the affairs of the principality; Henry VII "
     "settled the lordship, castle and town on Catherine of Aragon as part of her dower on her betrothal to his son Arthur; in "
     "the Civil War the castle was first held for Parliament, then taken by General Gerard and garrisoned for the king, then "
     "besieged by the Parliamentarian forces under General Laugharne, and after ‘an incessant cannonade for three days, by "
     "which a breach was made in the walls, it was taken by storm’; Jeremy Taylor, the divine, who was with the royalists, was "
     "taken prisoner; the town has an ancient stone bridge of five arches over the Teifi.",
     "Wedi ei goncwest bu Edward I yn byw fis yn y castell wrth drefnu materion y dywysogaeth; rhoddodd Harri VII yr arglwyddiaeth, "
     "y castell a’r dref i Gatrin o Aragon yn rhan o’i gwaddol pan ddyweddïwyd hi â’i fab Arthur; yn y Rhyfel Cartref daliwyd y "
     "castell gyntaf dros y Senedd, yna fe’i cipiwyd gan y Cadfridog Gerard a’i gadw dros y brenin, yna gwarchaewyd ef gan "
     "luoedd y Senedd dan y Cadfridog Laugharne, ac wedi tanio di-baid am dridiau, a wnaeth fwlch yn y muriau, fe’i cymerwyd "
     "drwy ymosod; daliwyd Jeremy Taylor, y diwinydd, a oedd gyda’r brenhinwyr, yn garcharor; mae gan y dref hen bont garreg o "
     "bum bwa dros y Teifi."))
_lw("ct-lewis-remains",
    ("The castle ‘occupied the summit of an eminence rising to a considerable elevation above the river, and overlooking the town "
     "and a large tract of the open country’, commanding the entrance into the west of the principality, ‘of which it was "
     "considered the key’; in 1849 the remains were two bastions and part of the curtain wall; a modern villa stood on the site "
     "of the keep, with cellars made out of its dungeons, whose walls were in parts nine to ten feet thick, and the outer ward "
     "had become a lawn laid out in flower beds.",
     "Safai’r castell ar gopa bryn a godai’n uchel uwchben yr afon, gan edrych dros y dref a darn mawr o’r wlad agored, a "
     "rheolai’r ffordd i mewn i orllewin y dywysogaeth, ac fe’i hystyrid yn allwedd iddi; yn 1849 yr olion oedd dau dŵr amddiffyn "
     "a rhan o’r llenfur; safai fila fodern ar safle’r gorthwr, gyda selerydd wedi’u gwneud o’i dwnsiynau, a’u muriau mewn mannau "
     "yn naw i ddeg troedfedd o drwch, ac roedd y beili allanol wedi troi’n lawnt wedi’i gosod â gwelyau blodau."))

# ---------- Cardigan Castle's own pages ----------
_cc("ct-cc-timeline", "History of Cardigan Castle: the timeline",
    ("1093: a castle of Earl Roger de Montgomery at the Teifi estuary, perhaps at Old Castle a mile downstream; the present "
     "castle continuously occupied since 1110, when Gilbert fitz Richard de Clare built a wooden castle here; 1165: in early "
     "November the Lord Rhys took it with scaling ladders and demolished it, moved his chief court here in 1171 and rebuilt it "
     "in stone, believed to be the first stone castle built by a Welshman; 1254: after failed and successful captures between "
     "1215 and 1245, Prince Edward received the castle on 14 February, and as king made Cardigan the county town in 1279; "
     "1428–29: major works on the castle; 1644: besieged and taken by Parliamentarians under General Laugharne; 1645: "
     "besieged by Royalists, Cardigan Bridge partly demolished, the Royalists defeated and the castle left slighted and burned; "
     "1808: most of Castle Green House built, extended in 1827; 1984: the house declared unfit to live in, Miss Wood moving "
     "into a caravan in the grounds until 1999; 2001: the Tivy-Side Advertiser’s ‘Save the Castle’ campaign; 2003: bought by "
     "Ceredigion County Council; 2011: grants to the Cadwgan Building Preservation Trust from the Heritage Lottery Fund and the "
     "European Regional Development Fund; 2015: opened after a restoration costing about £12 million, which won several awards.",
     "1093: castell yr Iarll Roger de Montgomery ger aber y Teifi, efallai yn yr Hen Gastell filltir i lawr yr afon; y castell "
     "presennol yn cael ei ddefnyddio’n ddi-dor ers 1110, pan gododd Gilbert fitz Richard de Clare gastell pren yma; 1165: "
     "ddechrau Tachwedd cipiodd yr Arglwydd Rhys ef ag ysgolion a’i ddistrywio, symudodd ei brif lys yma yn 1171 a’i ailgodi mewn "
     "carreg, y castell carreg cyntaf i’w godi gan Gymro yn ôl y gred; 1254: wedi ymosodiadau aflwyddiannus a llwyddiannus rhwng "
     "1215 a 1245, derbyniodd y Tywysog Edward y castell ar 14 Chwefror, ac yn frenin gwnaeth Aberteifi’n brif dref y sir yn "
     "1279; 1428–29: gwaith mawr ar y castell; 1644: gwarchae a chipio gan y Seneddwyr dan y Cadfridog Laugharne; 1645: "
     "gwarchae gan y Brenhinwyr, pont Aberteifi wedi’i hanner chwalu, y Brenhinwyr wedi’u trechu a’r castell wedi’i ddifrodi a’i "
     "losgi; 1808: codi’r rhan fwyaf o Castle Green House, a’i ymestyn yn 1827; 1984: y tŷ’n anaddas i fyw ynddo, a Miss Wood yn "
     "symud i garafán yn y tiroedd hyd 1999; 2001: ymgyrch ‘Achub y Castell’ y Tivy-Side Advertiser; 2003: Cyngor Sir Ceredigion "
     "yn ei brynu; 2011: grantiau i Ymddiriedolaeth Cadwraeth Adeiladu Cadwgan gan Gronfa Dreftadaeth y Loteri a Chronfa Datblygu "
     "Rhanbarthol Ewrop; 2015: agor wedi adferiad a gostiodd tua £12 miliwn, ac a enillodd sawl gwobr."), _CC)
CITES["ct-cc-timeline"]["url_cy"] = "https://cardigancastle.com/cy/hanes/"
_cc("ct-cc-explore", "Explore the Castle",
    ("Castle Green House was begun in 1808 for John Bowen, a local barrister, on the foundations and a thirteenth-century round "
     "tower of the castle, extended in 1827 by David Evans for Arthur Jones, High Sheriff of Cardiganshire, and listed Grade II* "
     "in 1961; Bowen also made the hanging garden; the lawn was at times a bowling green and a tennis court, and the Lord Rhys’s "
     "hall is believed to lie deep beneath it; a whale-bone arch from two jawbones given by Captain James Ellis in the "
     "mid-nineteenth century; a pineapple house against the wall, pulled down in the 1920s; in May 1940 the Home Guard built a "
     "concrete pillbox on the battlements to command the bridge over the Teifi; the nine-foot Eisteddfod Chair carved by Paul "
     "Clarke, with the three ravens of the Lord Rhys’s crest; a sculpture of the Lord Rhys with sword and spear by Simon Hedger "
     "from the stump of a 220-year-old Turkey oak; the Sword of Peace sculpture, from the saying that the pen is mightier than the sword, honouring the eisteddfod of 1176; the Regency "
     "garden whose crops go to the restaurant, 1176.",
     "Dechreuwyd codi Castle Green House yn 1808 i John Bowen, bargyfreithiwr lleol, ar sylfeini’r castell ac un o’i dyrau crwn o’r "
     "drydedd ganrif ar ddeg, fe’i hymestynnwyd yn 1827 gan David Evans i Arthur Jones, Uchel Siryf Sir Aberteifi, a’i restru’n "
     "Radd II* yn 1961; Bowen hefyd a wnaeth yr ardd grog; bu’r lawnt ar adegau’n lawnt fowlio ac yn gwrt tennis, a chredir bod "
     "neuadd yr Arglwydd Rhys yn ddwfn odani; bwa o esgyrn morfil, dwy ên a roddwyd gan Gapten James Ellis ganol y bedwaredd ganrif "
     "ar bymtheg; tŷ pinafal yn erbyn y mur, a dynnwyd i lawr yn y 1920au; ym Mai 1940 cododd y Gwarchodlu Cartref flwch pils "
     "concrit ar y bylchfuriau i reoli’r bont dros y Teifi; Cadair yr Eisteddfod naw troedfedd a gerfiwyd gan Paul Clarke, gyda "
     "thair cigfran arfbais yr Arglwydd Rhys; cerflun o’r Arglwydd Rhys â chleddyf a gwaywffon gan Simon Hedger o fonyn derwen "
     "Twrci 220 oed; cerflun Cleddyf Heddwch, o’r dywediad fod y pin ysgrifennu’n gryfach na’r cleddyf, er clod i eisteddfod 1176; yr ardd Rhaglywiaeth sy’n rhoi ei chnydau i’r bwyty, 1176."), _CCX)
_cc("ct-cc-misswood", "Miss Wood’s Room",
    ("Barbara Wood was the last private owner of Cardigan Castle and lived there for nearly six decades; she bought the castle "
     "in 1940 and moved into Castle Green House with her mother; by 1984 the house was declared unfit to live in, and she moved "
     "into a two-berth caravan just outside it with her cats; in 1999 she went to a nursing home; the castle was sold to "
     "Ceredigion County Council in 2003 and leased to the Cadwgan Building Preservation Trust, which masterminded its "
     "restoration; Miss Wood died in 2009.",
     "Barbara Wood oedd perchennog preifat olaf Castell Aberteifi a bu’n byw yno am bron i drigain mlynedd; prynodd y castell yn "
     "1940 a symud i Castle Green House gyda’i mam; erbyn 1984 roedd y tŷ’n anaddas i fyw ynddo, a symudodd i garafán ddwy "
     "angorfa y tu allan iddo gyda’i chathod; yn 1999 aeth i gartref nyrsio; gwerthwyd y castell i Gyngor Sir Ceredigion yn 2003 "
     "a’i brydlesu i Ymddiriedolaeth Cadwraeth Adeiladu Cadwgan, a arweiniodd yr adferiad; bu farw Miss Wood yn 2009."),
    "https://cardigancastle.com/attractions/the-castle-green-house/miss-woods-room/")
_cc("ct-cc-chair", "The Eisteddfod Chair",
    ("In the garden stands the castle’s Eisteddfod chair, carved by the sculptor Paul Clarke from local oak, slate and bronze, "
     "one and a half times the size of a household chair; it re-imagines the chair awarded to the victorious poet in the Lord "
     "Rhys’s very first eisteddfod, held on Christmas Day at the castle in 1176.",
     "Yn yr ardd saif cadair eisteddfod y castell, a gerfiwyd gan y cerflunydd Paul Clarke o dderw, llechen ac efydd lleol, "
     "unwaith a hanner maint cadair tŷ; mae’n ail-greu’r gadair a roddwyd i’r bardd buddugol yn eisteddfod gyntaf un yr Arglwydd "
     "Rhys, a gynhaliwyd ar Ddydd Nadolig yn y castell yn 1176."),
    "https://cardigancastle.com/attractions/grounds-and-gardens/the-eisteddfod-chair/")


LONG["cardigan"] = dict(
    en=[
        "Cardigan Castle, Castell Aberteifi in Welsh, stands on a low hill above the Teifi, just where the old stone bridge crosses from Ceredigion into "
        "Pembrokeshire. Here the Lord Rhys built a castle of stone and mortar in 1171, the first stone castle believed to have "
        "been built by a Welshman, and here at Christmas 1176 he held the first eisteddfod of which there is trustworthy record. "
        "Few castles in Wales have seen so many sieges, and none has given the nation a greater gift.[[cite:ct-lloyd-1110,ct-cc-timeline,ct-lloyd-1176]]",
        "|| First castle | Earl Roger at Din Geraint, 1093; on this hill from 1110[[cite:ct-lloyd-dingeraint,ct-cc-timeline]]",
        "|| Built in stone | By the Lord Rhys, 1171[[cite:ct-brut-1171,g02-cadw-cardigancastle]]",
        "|| First eisteddfod | Christmas 1176[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "|| Held by Llywelyn Fawr | 1215 to 1223, and from 1231[[cite:b3g-lloyd-1215,g05-dwb-llew1]]",
        "|| Reopened | 15 April 2015, by the Cadwgan Building Preservation Trust[[cite:lp-cardigan-coflein,ct-cc-misswood]]",
        "## Din Geraint",
        "The story of the castle begins with a name. In the summer of 1093, the year Rhys ap Tewdwr fell, Earl Roger of "
        "Montgomery came into Ceredigion and built the first Norman castle there, near the mouth of the Teifi, at a place then "
        "called Din Geraint, Geraint’s fort.[[cite:ct-lloyd-dingeraint,bt5-brut-1093]] The castle’s own historians think that "
        "this first fort may have stood at Old Castle, a mile downstream towards the sea.[[cite:ct-cc-timeline]]",
        "In 1110 Henry I gave Ceredigion to Gilbert fitz Richard of Clare. Gilbert built two castles to hold it, one near the "
        "mouth of the Ystwyth and the other near the mouth of the Teifi, at Din Geraint, ‘where earl Robert had before then founded "
        "a castle’, as the Brut puts it.[[cite:ct-brut-1107,ct-lloyd-1110]] Lloyd places Gilbert’s castle on this very hill, which "
        "commanded the tidal reach of the Teifi where the bridge crossed to Cemais and the south, and the hill has been lived on "
        "ever since.[[cite:ct-lloyd-1110,ct-cc-timeline]]",
        "The English name of the town is the name of the whole land. Cardigan is a worn-down form of Ceredigion, the country that "
        "Ceredig ap Cunedda is said to have carved out for himself, and as the name of the town it is first written, as "
        "‘Caradigan’, under the year 1136.[[cite:ct-lloyd-dingeraint,g72-lloyd-ceredigion]] The Welsh name, Aberteifi, simply "
        "means the mouth of the Teifi.[[cite:g02-dat-cardigan]]",
        "## The great victory at Crug Mawr",
        "That year of 1136 was the year the Welsh rose. Owain and Cadwaladr, the sons of Gruffudd ap Cynan, came into Ceredigion "
        "with an army of six thousand foot and two thousand one hundred horsemen in armour, and Gruffudd ap Rhys of Deheubarth "
        "joined them.[[cite:kw-brut-1135]] Lloyd notes that the Welsh had now learnt the arts of knighthood and could put heavy "
        "cavalry in the field as well as the old national infantry. They made straight for Cardigan, the chief castle of the "
        "province.[[cite:ct-lloyd-1136]]",
        "They met the Normans at Crug Mawr, the great mound two miles from the town, the knoll now called Banc y Warren. Stephen, "
        "the constable of the castle, led the Norman array with Robert fitz Martin of Cemais and William and Maurice, the sons of "
        "Gerald of Windsor.[[cite:bt-lloyd-crug,ct-lloyd-1136]] It was a signal victory for the Welsh. They drove their enemies "
        "from the field and down to the river, the bridge broke under the crowd of men in flight, and so many drowned that the "
        "stream was clogged with the bodies of men and horses.[[cite:bt-lloyd-crug,g07-coflein-crug]]",
        "Gerald of Wales, riding past fifty years later, saw the hill on his left and wrote that on this spot Gruffudd ap Rhys "
        "‘by a furious onset gained a signal victory’.[[cite:ct-gerald-crugmawr]] Lewis, writing in 1849, set the Norman loss at "
        "three thousand men.[[cite:ct-lewis-1136]] Only the castle stood intact, and inside it sheltered the last of the "
        "Normans of Ceredigion.[[cite:ct-lloyd-1136]]",
        "-> battle-crug-mawr.html | The battle of Crug Mawr, 1136",
        "## The castle that would not fall",
        "Ceredigion was Welsh again, but its chief castle was not. In 1138 Owain and Cadwaladr brought a fleet of fifteen Danish "
        "ships into the mouth of the Teifi to besiege Cardigan by land and sea, but the garrison held out.[[cite:ct-lloyd-1138]] "
        "The land was shared out among the house of Gwynedd. Cadwaladr ruled the north from Aberystwyth, and Owain’s son Hywel, "
        "the warrior and poet, held the south, with the castle by the Teifi in the middle of his share.[[cite:ct-lloyd-1138,pm-hywel-dwb]]",
        "In 1145 Hywel and his brother Cynan led the men of Gwynedd against Cardigan. The Brut says that after ‘a most severe "
        "battle’ they won the victory and came home with an immense booty, though Lloyd finds no sign that the castle itself was "
        "taken.[[cite:ch1-brut-cardigan,ct-lloyd-1145]]",
        "-> battle-hywel-and-cynan-at-cardigan.html | Hywel and Cynan at Cardigan, 1145",
        "## The Lord Rhys takes Cardigan",
        "The man who finally won the castle was a son of the victor of Crug Mawr. Rhys ap Gruffudd, the Lord Rhys, had become sole "
        "ruler of Deheubarth in 1155. In the great rising of 1164 and 1165 he took back Ceredigion, and in the autumn of 1165, "
        "the same year Henry II’s army was turned back on the Berwyn, he broke the walls of Cardigan.[[cite:g07-dwb-rhys,b3f-brut-1165]]",
        "> The same year, the lord Rhys attacked the walls of Aberteivi and its castle, which he broke down and burned, and carried off a vast booty and he seized the castle of Cilgerran. | Brut y Tywysogion",
        "About 1 November, Lloyd writes, the castle was given up to Rhys by a Welsh cleric named Rhygyfarch, and razed to the "
        "ground. The castle’s own historians say Rhys took it with scaling ladders.[[cite:b3f-lloyd-1165,ct-cc-timeline]] Robert "
        "fitz Stephen, its keeper, went to Rhys’s prison, and the rule of the Clares in Ceredigion was over.[[cite:b3f-brut-1165,b3f-lloyd-1165]]",
        "-> battle-cardigan-and-cilgerran-taken.html | Cardigan and Cilgerran taken, 1165",
        "## A castle of stone and mortar",
        "In 1171 Henry II made his peace with Rhys, and Rhys made Cardigan the chief stronghold of his lands. ‘In that summer’, "
        "the Brut says, ‘the lord Rhys built the castle of Aberteivi, with stone and mortar, which he had previously "
        "demolished’.[[cite:ct-brut-1171,ct-lloyd-1171]] Lloyd calls the new castle ‘a visible emblem of the power of a prince’ "
        "who meant to be known not only as a great Welsh ruler but as a great baron of the realm.[[cite:ct-lloyd-1171]]",
        "Cardigan was now Rhys’s court. From here that autumn he rode to meet the king at Pembroke, and here he gathered the "
        "horses he had promised him.[[cite:ct-brut-1171]] Lewis tells of a long cavalcade of eighty-six horses led from Cardigan "
        "to Pembroke and given to the king on his way to Ireland.[[cite:ct-lewis-1171]] Henry made Rhys justice of South Wales, "
        "the leading Welsh ruler of his time.[[cite:g07-dwb-rhys]]",
        "## The first eisteddfod",
        "Then came the gathering for which Cardigan is known around the world. At Christmas 1176 Rhys held a great festival in "
        "his new castle. The Brut tells it in its own words:[[cite:ct-brut-1176]]",
        "> And the lord Rhys held a grand festival at the castle of Aberteivi, wherein he appointed two sorts of contention; one between the bards and poets, and the other between the harpers, fiddlers, pipers, and various performers of instrumental music; and he assigned two chairs for the victors. | Brut y Tywysogion, the year 1176",
        "The festival had been proclaimed a year before, ‘throughout Wales and England and Prydyn and Ireland, and many other "
        "countries’. A young man of Rhys’s own court, son of Cibon the fiddler, won the chair for music, and the men of Gwynedd "
        "won the chair for poetry. Every other minstrel received from Rhys as much as he asked, ‘so that there was no one "
        "excluded’.[[cite:ct-brut-1176]]",
        "Lloyd calls it the first eisteddfod of which there is trustworthy record. The name was not yet used, but the features "
        "are unmistakable: the year’s notice, the contest in poetry and in music, and a chair for each winner.[[cite:ct-lloyd-1176]] "
        "‘North and South joined to do honour in this memorable gathering to the prince whose gifts of leadership had made him "
        "the first Welshman of his time.’[[cite:ct-lloyd-1176]]",
        "-> event-the-first-eisteddfod.html | The first eisteddfod, Christmas 1176",
        "## The archbishop at the bridge",
        "In the spring of 1188 Archbishop Baldwin came through Wales to preach the Crusade, with Gerald of Wales beside him. Rhys "
        "met them with every honour and entertained them handsomely at St Dogmaels and then at Cardigan.[[cite:ct-gerald-1188,ct-lloyd-1188]] "
        "On the Pembrokeshire side of the river, not far from the bridge, with Rhys and his sons Maelgwn and Gruffudd standing by, "
        "the archbishop and Gerald preached, and many took the cross. The people marked out a place for a chapel on the green "
        "where the archbishop had stood.[[cite:ct-gerald-1188]]",
        "Gerald liked to tell a story against himself from that day. Rhys’s fool, John Spang, told his master that he owed the "
        "archdeacon a great debt for taking only a hundred or so of his men, ‘for if he had only spoken in Welsh, you would not "
        "have had a soul left’.[[cite:ct-gerald-spang]] Rhys then rode with his guests through the whole of Ceredigion as far as "
        "the Dyfi.[[cite:ct-gerald-1188]]",
        "## The sons of the Lord Rhys",
        "Rhys died on 28 April 1197, the greatest of the princes of Deheubarth.[[cite:ct-lloyd-sons]] His sons were brave men, and "
        "more than one of them wanted his inheritance. Gruffudd, the eldest son of his wife, was strongest in Ystrad Tywi, while "
        "Maelgwn had his home and his friends in Ceredigion, and the two were rivals all their lives.[[cite:ct-lloyd-sons]]",
        "In 1198 Maelgwn took Cardigan and Ystrad Meurig. Gruffudd won back the rest of his share of Ceredigion, but the two "
        "castles stayed with his brother.[[cite:ct-brut-1198]] Then, on 3 December 1199, King John granted Maelgwn the four cantrefs "
        "of Ceredigion and Emlyn by charter, on condition that he give up the castle of Cardigan to the crown, and a few months "
        "later it was done.[[cite:ct-lloyd-1199]] The chronicler grieved, and his name for the castle has stayed with it: Aberteifi, "
        "‘allwedd holl Gymry’, the key of all Wales.[[cite:ct-brut-1200,ct-lloyd-1199]]",
        "## Llywelyn Fawr wins the key",
        "The key did not stay long in the king’s hands. In December 1215, in the year of Magna Carta, Llywelyn ab Iorwerth led "
        "the princes of all Wales south. Carmarthen fell in five days, then Kidwelly, Llansteffan, St Clears, Laugharne and "
        "Newport, and on 26 December Cardigan and Cilgerran.[[cite:b3g-lloyd-1215,b3g-brut-1215]] The chronicler listed the "
        "castles with pride, and wrote of the gentle, fair winter weather, such as had never been seen before.[[cite:b3g-brut-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Llywelyn’s march on the south, 1215",
        "At Aberdyfi in 1216, before Llywelyn and the princes and wise men of Gwynedd, the land of the south was shared out, and "
        "the castle of Cardigan was given to Rhys Ieuanc and Owain, the sons of Gruffudd ap Rhys.[[cite:g04-bj-1216]] At Worcester "
        "in 1218 the young Henry III placed Cardigan and Carmarthen in Llywelyn’s own keeping, and at Shrewsbury in 1221 "
        "Llywelyn gave Cardigan to Rhys Ieuanc, as the partition had promised.[[cite:ct-lloyd-1218]]",
        "-> event-the-council-at-aberdyfi.html | The council at Aberdyfi, 1216",
        "## William Marshal returns",
        "In April 1223 William Marshal, Earl of Pembroke, landed from Ireland with a great army. On Easter Monday Cardigan was "
        "given up to him, and two days later Carmarthen. Llywelyn’s son Gruffudd met him on the Tywi and they fought for most "
        "of a day, but the Welsh army was far from home and short of food, and Gruffudd led it back to Gwynedd.[[cite:b3g-brut-1223,b3g-lloyd-1223]]",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal retakes Cardigan and Carmarthen, 1223",
        "## 1231: the castle broken with engines",
        "In 1231 Llywelyn rose again, and the young Maelgwn, son of Maelgwn ap Rhys, struck at Cardigan. He burned the town to the "
        "gate of the castle and broke down the bridge of Aberteifi. Then he came back with his cousin Owain ap Gruffudd and "
        "Llywelyn’s men, ‘and before the end of a few days, they broke the castle with engines and the garrison was compelled to "
        "quit the walls, and to deliver up the castle’.[[cite:ct-brut-1231,g50-lloyd2-rhysgryg]] By the Pact of Middle in 1234 "
        "Llywelyn kept Cardigan, and he held it until he died.[[cite:g05-lloyd-1220]]",
        "-> battle-llywelyns-campaign-of-1231.html | Llywelyn’s campaign of 1231",
        "## The castle of the crown",
        "Llywelyn the Great died at Aberconwy in April 1240, and that year, the Brut says, ‘the English sent Walter Marshall, and "
        "an army with him, to fortify Aberteivi’.[[cite:ct-brut-1240]] The keep was rebuilt, though Maelgwn Fychan, the Welsh lord "
        "of southern Ceredigion, fought against it, and from 1241 the king held Cardigan in his own hands.[[cite:ct-lloyd-1240]]",
        "Much of what stands today belongs to a rebuilding of about 1244 to 1254.[[cite:g02-cadw-cardigancastle]] In 1254 Henry "
        "III gave the lordship to his son Edward, and in 1279, as king, Edward made Cardigan the county town of the new shire.[[cite:ct-lloyd-1240,ct-cc-timeline]] "
        "After the conquest Edward I stayed a month in the castle while he settled the affairs of the principality.[[cite:ct-lewis-later]] "
        "Great works were done on the castle in 1428 and 1429, and Henry VII later gave the lordship, castle and town to "
        "Catherine of Aragon as part of her dower when she was promised to his son Arthur.[[cite:ct-cc-timeline,ct-lewis-later]]",
        "## The Civil War",
        "The castle had one last war. Early in the Civil War it was held for Parliament, until General Gerard took it and "
        "garrisoned it for the king.[[cite:ct-lewis-later]] Then General Laugharne came with the Parliament’s army. After three "
        "days of cannonade a breach was made in the walls and the castle was stormed, and the divine Jeremy Taylor, who was with "
        "the king’s men, was taken prisoner.[[cite:ct-lewis-later]] The castle’s own history dates Laugharne’s siege to 1644, and "
        "tells how the king’s men came back in 1645 and besieged it in turn, leaving Cardigan Bridge half broken. They were "
        "beaten, and the castle was left slighted and burned.[[cite:ct-cc-timeline]]",
        "## Castle Green House",
        "For the next two centuries the castle was a quiet ruin above the river. In 1808 John Bowen, a local barrister, began "
        "Castle Green House inside the walls, building on the castle’s foundations and on one of its thirteenth-century round "
        "towers, and he laid out a hanging garden on the slope.[[cite:ct-cc-explore,lp-cardigan-coflein]] In 1827 David Evans "
        "added the front range for Arthur Jones, High Sheriff of Cardiganshire.[[cite:ct-cc-explore]]",
        "Samuel Lewis saw the place in 1849. Two bastions and part of the curtain wall were left. A villa stood on the site of the "
        "keep, its cellars made out of the old dungeons, with walls nine or ten feet thick, and the outer ward had become a lawn "
        "with flower beds.[[cite:ct-lewis-remains]] The lawn was later a bowling green and a tennis court, and it is believed "
        "that the Lord Rhys’s own hall lies deep beneath it.[[cite:ct-cc-explore]] In May 1940 the Home Guard built a concrete "
        "pillbox on the battlements to guard the bridge.[[cite:ct-cc-explore]]",
        "That same year Barbara Wood bought the castle and came to live in the house with her mother. She stayed for nearly sixty "
        "years. By 1984 the house was declared unfit to live in, and she moved into a little caravan in the grounds with her cats, "
        "until in 1999 she went into a nursing home.[[cite:ct-cc-misswood]]",
        "## Saved by the people of Cardigan",
        "The town would not let its castle go. In 2001 the local paper, the Tivy-Side Advertiser, began a campaign to save the "
        "castle, and in 2003 Ceredigion County Council bought it.[[cite:ct-cc-timeline]] It was leased to the Cadwgan Building "
        "Preservation Trust, which led the restoration, with grants from the Heritage Lottery Fund and the European Regional "
        "Development Fund through the Welsh Government.[[cite:ct-cc-misswood,ct-cc-timeline]]",
        "The work cost about £12 million and came with excavation and research. On 15 April 2015 Cardigan Castle opened its gates "
        "to the public.[[cite:lp-cardigan-coflein,g02-bbc-cardigancastle]] A remake of the first eisteddfod chair came home to the "
        "castle, and a chair nine feet high, carved by Paul Clarke of Cardigan from local oak, slate and bronze, was set on the "
        "East Tower.[[cite:g02-bbc-cardigancastle,g04-wo-chair]] The restoration won several awards.[[cite:ct-cc-timeline]]",
        "## Visiting today",
        "The castle stands in the heart of the town, at the north end of the bridge. The walls enclose an uneven site about 90 "
        "metres by 44, on steep slopes above the Teifi, and parts of the curtain wall still stand, with three half-round towers, "
        "the largest built into Castle Green House.[[cite:lp-cardigan-coflein]]",
        "Inside, the rooms of the house tell the story of the castle and the town. In the gardens you will find the great "
        "Eisteddfod chair, with the three ravens of the Lord Rhys’s arms, a figure of Rhys with sword and spear carved by Simon "
        "Hedger from the stump of a Turkey oak 220 years old, and the Sword of Peace, which honours the eisteddfod of 1176.[[cite:ct-cc-explore,ct-cc-chair]] "
        "There is a Regency garden, an arch made from the jawbones of a whale, and a restaurant named 1176, after the year of the "
        "Lord Rhys’s eisteddfod.[[cite:ct-cc-explore,g02-cardigancastle-history]]",
        "In 2026, 850 years after that Christmas, a puppet of the Lord Rhys five metres tall walked from his grave at St Davids to "
        "Cardigan Castle, and the National Eisteddfod came to Llantood, less than four miles away.[[cite:g07-lottery-puppet,g07-gov-850]] "
        "The castle is run by the Cadwgan trust; see its own pages for opening times and tickets.[[cite:g77-cardigancastle-home]]",
        "Stand on the walls and look down at the bridge. Here the Normans fled from Crug Mawr, here the Lord Rhys built in stone, "
        "and here, for the first time on record, the poets and musicians of Wales came to win a chair.[[cite:bt-lloyd-crug,ct-lloyd-1171,ct-lloyd-1176]]",
        "## More on Cardigan Castle",
        "-> event-the-first-eisteddfod.html | The first eisteddfod, Christmas 1176",
        "-> battle-hywel-and-cynan-at-cardigan.html | Hywel and Cynan at Cardigan, 1145",
        "-> battle-cardigan-and-cilgerran-taken.html | Cardigan and Cilgerran taken, 1165",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal retakes Cardigan, 1223",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> event-the-lord-rhys.html | The age of the Lord Rhys",
        "-> town-cardigan.html | The town of Cardigan",
    ],
    cy=[
        "Saif Castell Aberteifi ar fryn isel uwchben y Teifi, yn union lle mae’r hen bont garreg yn croesi o Geredigion i Sir "
        "Benfro. Yma y cododd yr Arglwydd Rhys gastell o garreg a morter yn 1171, y castell carreg cyntaf, yn ôl y gred, i’w godi "
        "gan Gymro, ac yma adeg Nadolig 1176 y cynhaliodd yr eisteddfod gyntaf y mae cofnod dibynadwy ohoni. Ychydig o gestyll "
        "Cymru a welodd gymaint o warchaeau, ac nid oes yr un a roddodd rodd fwy i’r genedl.[[cite:ct-lloyd-1110,ct-cc-timeline,ct-lloyd-1176]]",
        "|| Y castell cyntaf | Yr Iarll Roger yn Din Geraint, 1093; ar y bryn hwn o 1110[[cite:ct-lloyd-dingeraint,ct-cc-timeline]]",
        "|| Codi mewn carreg | Gan yr Arglwydd Rhys, 1171[[cite:ct-brut-1171,g02-cadw-cardigancastle]]",
        "|| Yr eisteddfod gyntaf | Nadolig 1176[[cite:ct-brut-1176,ct-lloyd-1176]]",
        "|| Yn nwylo Llywelyn Fawr | 1215 hyd 1223, ac o 1231[[cite:b3g-lloyd-1215,g05-dwb-llew1]]",
        "|| Ailagor | 15 Ebrill 2015, gan Ymddiriedolaeth Cadwraeth Adeiladu Cadwgan[[cite:lp-cardigan-coflein,ct-cc-misswood]]",
        "## Din Geraint",
        "Mae hanes y castell yn dechrau ag enw. Yn haf 1093, y flwyddyn y syrthiodd Rhys ap Tewdwr, daeth yr Iarll Roger o "
        "Drefaldwyn i Geredigion a chodi’r castell Normanaidd cyntaf yno, ger aber y Teifi, mewn lle a elwid bryd hynny yn Din "
        "Geraint, caer Geraint.[[cite:ct-lloyd-dingeraint,bt5-brut-1093]] Mae haneswyr y castell ei hun yn tybio y gallai’r "
        "gaer gyntaf hon fod wedi sefyll yn yr Hen Gastell, filltir i lawr yr afon tua’r môr.[[cite:ct-cc-timeline]]",
        "Yn 1110 rhoddodd Harri I Geredigion i Gilbert fitz Richard o Clare. Cododd Gilbert ddau gastell i’w dal, un ger aber "
        "Ystwyth a’r llall ger aber y Teifi, yn Din Geraint, ‘lle sefydlasai iarll gastell cyn hynny’, chwedl y Brut.[[cite:ct-brut-1107,ct-lloyd-1110]] "
        "Mae Lloyd yn gosod castell Gilbert ar yr union fryn hwn, a reolai rannau llanw’r Teifi lle’r oedd y bont yn croesi i "
        "Gemais a’r de, ac mae pobl wedi byw ar y bryn byth oddi ar hynny.[[cite:ct-lloyd-1110,ct-cc-timeline]]",
        "Enw’r wlad gyfan yw enw Saesneg y dref. Ffurf dreuliedig ar Ceredigion yw Cardigan, y wlad y dywedir i Geredig ap Cunedda "
        "ei cherfio iddo’i hun, ac fel enw’r dref fe’i ceir gyntaf, fel ‘Caradigan’, dan y flwyddyn 1136.[[cite:ct-lloyd-dingeraint,g72-lloyd-ceredigion]] "
        "Ystyr yr enw Cymraeg, Aberteifi, yn syml yw aber afon Teifi.[[cite:g02-dat-cardigan]]",
        "## Y fuddugoliaeth fawr yng Nghrug Mawr",
        "Y flwyddyn honno, 1136, oedd blwyddyn codiad y Cymry. Daeth Owain a Chadwaladr, meibion Gruffudd ap Cynan, i Geredigion "
        "gyda byddin o chwe mil o wŷr traed a dwy fil a chant o farchogion mewn arfwisg, ac ymunodd Gruffudd ap Rhys o Ddeheubarth "
        "â hwy.[[cite:kw-brut-1135]] Mae Lloyd yn nodi bod y Cymry bellach wedi dysgu crefft marchogaeth ac yn gallu rhoi gwŷr "
        "meirch trwm ar y maes yn ogystal â’r hen wŷr traed. Aethant yn syth am Aberteifi, prif gastell y dalaith.[[cite:ct-lloyd-1136]]",
        "Cyfarfuant â’r Normaniaid yng Nghrug Mawr, y twmpath mawr ddwy filltir o’r dref, y bryncyn a elwir heddiw yn Banc y Warren. "
        "Stephen, cwnstabl y castell, a arweiniai’r fyddin Normanaidd, gyda Robert fitz Martin o Gemais a William a Maurice, meibion "
        "Gerallt o Windsor.[[cite:bt-lloyd-crug,ct-lloyd-1136]] Buddugoliaeth nodedig i’r Cymry oedd hi. Gyrasant eu gelynion o’r "
        "maes ac i lawr at yr afon, torrodd y bont dan y dyrfa a ffoai, a boddodd cynifer nes bod yr afon wedi’i thagu gan gyrff "
        "dynion a meirch.[[cite:bt-lloyd-crug,g07-coflein-crug]]",
        "Hanner can mlynedd yn ddiweddarach gwelodd Gerallt Gymro’r bryn ar ei chwith wrth farchogaeth heibio, ac ysgrifennodd mai "
        "yn y fan hon yr enillodd Gruffudd ap Rhys fuddugoliaeth nodedig ‘drwy ruthr ffyrnig’.[[cite:ct-gerald-crugmawr]] Yn 1849 "
        "rhoddodd Lewis golled y Normaniaid yn dair mil o wŷr.[[cite:ct-lewis-1136]] Dim ond y castell a safodd yn gyfan, a "
        "chysgododd gweddill Normaniaid Ceredigion ynddo.[[cite:ct-lloyd-1136]]",
        "-> battle-crug-mawr.html | Brwydr Crug Mawr, 1136",
        "## Y castell na syrthiai",
        "Roedd Ceredigion yn Gymreig eto, ond nid felly ei phrif gastell. Yn 1138 daeth Owain a Chadwaladr â llynges o bymtheg o "
        "longau Daniaid i aber y Teifi i warchae ar Aberteifi o’r tir ac o’r môr, ond daliodd y garsiwn eu tir.[[cite:ct-lloyd-1138]] "
        "Rhannwyd y wlad rhwng tŷ Gwynedd. Rheolai Cadwaladr y gogledd o Aberystwyth, a daliai Hywel fab Owain, y rhyfelwr a’r "
        "bardd, y de, gyda’r castell ar lan y Teifi yng nghanol ei ran.[[cite:ct-lloyd-1138,pm-hywel-dwb]]",
        "Yn 1145 arweiniodd Hywel a’i frawd Cynan wŷr Gwynedd yn erbyn Aberteifi. Dywed y Brut iddynt, wedi ‘brwydr arwdost’, ennill "
        "y fuddugoliaeth a dychwelyd ag ysbail anferth, er nad yw Lloyd yn gweld unrhyw arwydd i’r castell ei hun gael ei gipio.[[cite:ch1-brut-cardigan,ct-lloyd-1145]]",
        "-> battle-hywel-and-cynan-at-cardigan.html | Hywel a Chynan yn Aberteifi, 1145",
        "## Yr Arglwydd Rhys yn cipio Aberteifi",
        "Mab i fuddugwr Crug Mawr a enillodd y castell o’r diwedd. Daethai Rhys ap Gruffudd, yr Arglwydd Rhys, yn unig reolwr "
        "Deheubarth yn 1155. Yng nghodiad mawr 1164 a 1165 adenillodd Geredigion, ac yn hydref 1165, yr un flwyddyn ag y trowyd "
        "byddin Harri II yn ôl ar y Berwyn, torrodd furiau Aberteifi.[[cite:g07-dwb-rhys,b3f-brut-1165]]",
        "> Yr un flwyddyn yr ymosododd yr Arglwydd Rhys ar furiau Aberteifi a’i chastell, a’u torri a’u llosgi, a dwyn ysbail mawr, a chipiodd gastell Cilgerran. | Brut y Tywysogion",
        "Tua 1 Tachwedd, medd Lloyd, ildiwyd y castell i Rhys gan glerigwr o Gymro o’r enw Rhygyfarch, a’i chwalu i’r llawr. Dywed "
        "haneswyr y castell i Rhys ei gipio ag ysgolion.[[cite:b3f-lloyd-1165,ct-cc-timeline]] Aeth Robert fitz Stephen, ei geidwad, "
        "i garchar Rhys, ac roedd teyrnasiad y Clariaid yng Ngheredigion ar ben.[[cite:b3f-brut-1165,b3f-lloyd-1165]]",
        "-> battle-cardigan-and-cilgerran-taken.html | Cipio Aberteifi a Chilgerran, 1165",
        "## Castell o garreg a morter",
        "Yn 1171 gwnaeth Harri II heddwch â Rhys, a gwnaeth Rhys Aberteifi’n brif gadarnle ei diroedd. ‘Yn yr haf hwnnw’, medd y "
        "Brut, ‘y cododd yr Arglwydd Rhys gastell Aberteifi â charreg a morter, a ddinistriasai o’r blaen’.[[cite:ct-brut-1171,ct-lloyd-1171]] "
        "Mae Lloyd yn galw’r castell newydd yn arwydd gweladwy o rym tywysog a fynnai gael ei adnabod nid yn unig yn rheolwr mawr "
        "o Gymro ond hefyd yn farwn mawr y deyrnas.[[cite:ct-lloyd-1171]]",
        "Aberteifi bellach oedd llys Rhys. Oddi yma yr hydref hwnnw y marchogodd i gyfarfod y brenin ym Mhenfro, ac yma y casglodd "
        "y meirch a addawsai iddo.[[cite:ct-brut-1171]] Mae Lewis yn sôn am osgordd hir o chwe cheffyl a phedwar ugain a arweiniwyd "
        "o Aberteifi i Benfro a’u rhoi i’r brenin ar ei ffordd i Iwerddon.[[cite:ct-lewis-1171]] Gwnaeth Harri Rhys yn ustus De "
        "Cymru, prif reolwr Cymreig ei oes.[[cite:g07-dwb-rhys]]",
        "## Yr eisteddfod gyntaf",
        "Yna daeth y cynulliad y mae Aberteifi’n enwog amdano drwy’r byd. Adeg Nadolig 1176 cynhaliodd Rhys ŵyl fawr yn ei gastell "
        "newydd. Mae’r Brut yn ei hadrodd yn ei eiriau ei hun:[[cite:ct-brut-1176]]",
        "> Ac yna y cynhaliodd yr Arglwydd Rhys wledd arbennig yng nghastell Aberteifi, ac y gosododd ddau fath o ymryson, un rhwng y beirdd a’r prydyddion, a’r llall rhwng y telynorion a’r crythorion a’r pibyddion ac amryfal gerdd arwest; a gosododd ddwy gadair i’r buddugwyr. | Brut y Tywysogion, y flwyddyn 1176",
        "Roedd yr ŵyl wedi’i chyhoeddi flwyddyn ynghynt, ‘drwy Gymru a Lloegr a Phrydyn ac Iwerddon a llawer gwlad arall’. Gŵr ifanc "
        "o lys Rhys ei hun, mab Cibon y crythor, a enillodd gadair y gerdd, a gwŷr Gwynedd a enillodd gadair y farddoniaeth. Cafodd "
        "pob cerddor arall gan Rhys gymaint ag a ofynnodd, fel na wrthodwyd neb.[[cite:ct-brut-1176]]",
        "Mae Lloyd yn ei galw’r eisteddfod gyntaf y mae cofnod dibynadwy ohoni. Nid oedd yr enw’n cael ei ddefnyddio eto, ond mae’r "
        "nodweddion yn ddigamsyniol: y flwyddyn o rybudd, yr ymryson mewn barddoniaeth ac mewn cerddoriaeth, a chadair i bob "
        "enillydd.[[cite:ct-lloyd-1176]] Yn y cynulliad cofiadwy hwn, medd Lloyd, unodd y Gogledd a’r De i anrhydeddu’r tywysog a "
        "oedd, drwy ei ddawn i arwain, yn Gymro cyntaf ei oes.[[cite:ct-lloyd-1176]]",
        "-> event-the-first-eisteddfod.html | Yr eisteddfod gyntaf, Nadolig 1176",
        "## Yr archesgob wrth y bont",
        "Yng ngwanwyn 1188 daeth yr Archesgob Baldwin drwy Gymru i bregethu’r Groesgad, a Gerallt Gymro wrth ei ochr. Cyfarfu Rhys "
        "â hwy â phob anrhydedd a’u croesawu’n hael yn Llandudoch ac yna yn Aberteifi.[[cite:ct-gerald-1188,ct-lloyd-1188]] Ar ochr "
        "Sir Benfro i’r afon, heb fod ymhell o’r bont, a Rhys a’i feibion Maelgwn a Gruffudd yn sefyll gerllaw, pregethodd yr "
        "archesgob a Gerallt, a chymerodd llawer y groes. Nododd y bobl le i gapel ar y maes gwyrdd lle safasai’r archesgob.[[cite:ct-gerald-1188]]",
        "Hoffai Gerallt adrodd stori yn ei erbyn ei hun o’r diwrnod hwnnw. Dywedodd ffŵl Rhys, John Spang, wrth ei feistr fod arno "
        "ddyled fawr i’r archddiacon am gymryd dim ond rhyw gant o’i wŷr, ‘oherwydd pe bai ond wedi siarad Cymraeg, ni fyddai gennyt "
        "un enaid ar ôl’.[[cite:ct-gerald-spang]] Yna marchogodd Rhys gyda’i westeion drwy Geredigion gyfan hyd at y Ddyfi.[[cite:ct-gerald-1188]]",
        "## Meibion yr Arglwydd Rhys",
        "Bu farw Rhys ar 28 Ebrill 1197, y mwyaf o dywysogion Deheubarth.[[cite:ct-lloyd-sons]] Roedd ei feibion yn wŷr dewr, ac "
        "roedd mwy nag un ohonynt am gael ei etifeddiaeth. Roedd Gruffudd, mab hynaf ei wraig, gryfaf yn Ystrad Tywi, a Maelgwn â’i "
        "gartref a’i gyfeillion yng Ngheredigion, a bu’r ddau’n ymgiprys ar hyd eu hoes.[[cite:ct-lloyd-sons]]",
        "Yn 1198 cymerodd Maelgwn Aberteifi ac Ystrad Meurig. Adenillodd Gruffudd weddill ei ran o Geredigion, ond arhosodd y ddau "
        "gastell gyda’i frawd.[[cite:ct-brut-1198]] Yna, ar 3 Rhagfyr 1199, rhoddodd y Brenin John bedwar cantref Ceredigion ac "
        "Emlyn i Faelgwn drwy siarter, ar yr amod ei fod yn ildio castell Aberteifi i’r goron, ac ymhen ychydig fisoedd fe’i gwnaed.[[cite:ct-lloyd-1199]] "
        "Galarodd y croniclwr, ac mae ei enw ar y castell wedi aros gydag ef: Aberteifi, ‘allwedd holl Gymry’.[[cite:ct-brut-1200,ct-lloyd-1199]]",
        "## Llywelyn Fawr yn ennill yr allwedd",
        "Nid arhosodd yr allwedd yn hir yn nwylo’r brenin. Ym mis Rhagfyr 1215, blwyddyn y Magna Carta, arweiniodd Llywelyn ab Iorwerth "
        "dywysogion Cymru gyfan i’r de. Syrthiodd Caerfyrddin mewn pum niwrnod, yna Cydweli, Llansteffan, Sanclêr, Talacharn a "
        "Threfdraeth, ac ar 26 Rhagfyr Aberteifi a Chilgerran.[[cite:b3g-lloyd-1215,b3g-brut-1215]] Rhestrodd y croniclwr y cestyll "
        "yn falch, ac ysgrifennu am y tywydd gaeaf tyner, teg, na welwyd ei fath erioed o’r blaen.[[cite:b3g-brut-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Ymgyrch Llywelyn yn y de, 1215",
        "Yn Aberdyfi yn 1216, gerbron Llywelyn a thywysogion a doethion Gwynedd, rhannwyd tir y de, a rhoddwyd castell Aberteifi i "
        "Rys Ieuanc ac Owain, meibion Gruffudd ap Rhys.[[cite:g04-bj-1216]] Yng Nghaerwrangon yn 1218 rhoddodd yr Harri III ifanc "
        "Aberteifi a Chaerfyrddin yng ngofal Llywelyn ei hun, ac yn Amwythig yn 1221 rhoddodd Llywelyn Aberteifi i Rys Ieuanc, fel "
        "yr addawsai’r rhaniad.[[cite:ct-lloyd-1218]]",
        "-> event-the-council-at-aberdyfi.html | Y cyngor yn Aberdyfi, 1216",
        "## William Marshal yn dychwelyd",
        "Yn Ebrill 1223 glaniodd William Marshal, Iarll Penfro, o Iwerddon gyda byddin fawr. Ddydd Llun y Pasg ildiwyd Aberteifi "
        "iddo, a deuddydd yn ddiweddarach Caerfyrddin. Cyfarfu Gruffudd, mab Llywelyn, ag ef ar lan Tywi ac ymladdasant am y rhan "
        "fwyaf o ddiwrnod, ond roedd byddin y Cymry ymhell o gartref ac yn brin o fwyd, ac arweiniodd Gruffudd hi’n ôl i Wynedd.[[cite:b3g-brut-1223,b3g-lloyd-1223]]",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal yn adennill Aberteifi a Chaerfyrddin, 1223",
        "## 1231: torri’r castell â pheiriannau",
        "Yn 1231 cododd Llywelyn eto, a tharodd Maelgwn ieuanc, mab Maelgwn ap Rhys, at Aberteifi. Llosgodd y dref hyd at borth y "
        "castell a thorri pont Aberteifi. Yna daeth yn ôl gyda’i gefnder Owain ap Gruffudd a gwŷr Llywelyn, a chyn pen ychydig "
        "ddyddiau torasant y castell â pheiriannau a gorfu i’r garsiwn adael y muriau ac ildio’r castell.[[cite:ct-brut-1231,g50-lloyd2-rhysgryg]] "
        "Drwy Gytundeb Middle yn 1234 cadwodd Llywelyn Aberteifi, a’i dal hyd ei farw.[[cite:g05-lloyd-1220]]",
        "-> battle-llywelyns-campaign-of-1231.html | Ymgyrch Llywelyn 1231",
        "## Castell y goron",
        "Bu farw Llywelyn Fawr yn Aberconwy yn Ebrill 1240, a’r flwyddyn honno, medd y Brut, ‘anfonodd y Saeson Walter Marshal, a "
        "byddin gydag ef, i gadarnhau Aberteifi’.[[cite:ct-brut-1240]] Ailgodwyd y gorthwr, er i Faelgwn Fychan, arglwydd Cymreig de "
        "Ceredigion, ymladd yn ei erbyn, ac o 1241 daliai’r brenin Aberteifi yn ei law ei hun.[[cite:ct-lloyd-1240]]",
        "Perthyn llawer o’r hyn sy’n sefyll heddiw i ailgodi o tua 1244 hyd 1254.[[cite:g02-cadw-cardigancastle]] Yn 1254 rhoddodd "
        "Harri III yr arglwyddiaeth i’w fab Edward, ac yn 1279, yn frenin, gwnaeth Edward Aberteifi’n brif dref y sir newydd.[[cite:ct-lloyd-1240,ct-cc-timeline]] "
        "Wedi’r goncwest arhosodd Edward I fis yn y castell wrth drefnu materion y dywysogaeth.[[cite:ct-lewis-later]] Gwnaed gwaith "
        "mawr ar y castell yn 1428 a 1429, ac yn ddiweddarach rhoddodd Harri VII yr arglwyddiaeth, y castell a’r dref i Gatrin o "
        "Aragon yn rhan o’i gwaddol pan ddyweddïwyd hi â’i fab Arthur.[[cite:ct-cc-timeline,ct-lewis-later]]",
        "## Y Rhyfel Cartref",
        "Cafodd y castell un rhyfel olaf. Yn gynnar yn y Rhyfel Cartref fe’i daliwyd dros y Senedd, nes i’r Cadfridog Gerard ei "
        "gipio a gosod garsiwn ynddo dros y brenin.[[cite:ct-lewis-later]] Yna daeth y Cadfridog Laugharne gyda byddin y Senedd. "
        "Wedi tridiau o danio gwnaed bwlch yn y muriau a chymerwyd y castell drwy ymosod, a daliwyd y diwinydd Jeremy Taylor, a "
        "oedd gyda gwŷr y brenin, yn garcharor.[[cite:ct-lewis-later]] Mae hanes y castell ei hun yn dyddio gwarchae Laugharne i "
        "1644, ac yn adrodd sut y daeth gwŷr y brenin yn ôl yn 1645 a gwarchae arno yn eu tro, gan adael pont Aberteifi wedi’i "
        "hanner chwalu. Fe’u trechwyd, a gadawyd y castell wedi’i ddifrodi a’i losgi.[[cite:ct-cc-timeline]]",
        "## Castle Green House",
        "Am y ddwy ganrif nesaf roedd y castell yn adfail tawel uwchben yr afon. Yn 1808 dechreuodd John Bowen, bargyfreithiwr "
        "lleol, godi Castle Green House o fewn y muriau, gan adeiladu ar sylfeini’r castell ac ar un o’i dyrau crwn o’r drydedd "
        "ganrif ar ddeg, a gosododd ardd grog ar y llethr.[[cite:ct-cc-explore,lp-cardigan-coflein]] Yn 1827 ychwanegodd David Evans "
        "y rhes flaen i Arthur Jones, Uchel Siryf Sir Aberteifi.[[cite:ct-cc-explore]]",
        "Gwelodd Samuel Lewis y lle yn 1849. Roedd dau dŵr amddiffyn a rhan o’r llenfur ar ôl. Safai fila ar safle’r gorthwr, a’i "
        "selerydd wedi’u gwneud o’r hen dwnsiynau, â muriau naw neu ddeg troedfedd o drwch, ac roedd y beili allanol wedi troi’n "
        "lawnt â gwelyau blodau.[[cite:ct-lewis-remains]] Yn ddiweddarach bu’r lawnt yn lawnt fowlio ac yn gwrt tennis, a chredir "
        "bod neuadd yr Arglwydd Rhys ei hun yn ddwfn odani.[[cite:ct-cc-explore]] Ym Mai 1940 cododd y Gwarchodlu Cartref flwch "
        "pils concrit ar y bylchfuriau i warchod y bont.[[cite:ct-cc-explore]]",
        "Yr un flwyddyn prynodd Barbara Wood y castell a dod i fyw yn y tŷ gyda’i mam. Arhosodd am bron i drigain mlynedd. Erbyn "
        "1984 roedd y tŷ’n anaddas i fyw ynddo, a symudodd i garafán fach yn y tiroedd gyda’i chathod, nes iddi fynd i gartref "
        "nyrsio yn 1999.[[cite:ct-cc-misswood]]",
        "## Pobl Aberteifi yn achub y castell",
        "Ni fynnai’r dref golli ei chastell. Yn 2001 dechreuodd y papur lleol, y Tivy-Side Advertiser, ymgyrch i achub y castell, "
        "ac yn 2003 fe’i prynwyd gan Gyngor Sir Ceredigion.[[cite:ct-cc-timeline]] Fe’i prydleswyd i Ymddiriedolaeth Cadwraeth "
        "Adeiladu Cadwgan, a arweiniodd yr adferiad, gyda grantiau gan Gronfa Dreftadaeth y Loteri a Chronfa Datblygu Rhanbarthol "
        "Ewrop drwy Lywodraeth Cymru.[[cite:ct-cc-misswood,ct-cc-timeline]]",
        "Costiodd y gwaith tua £12 miliwn, gyda chloddio ac ymchwil. Ar 15 Ebrill 2015 agorodd Castell Aberteifi ei byrth i’r "
        "cyhoedd.[[cite:lp-cardigan-coflein,g02-bbc-cardigancastle]] Daeth copi o gadair yr eisteddfod gyntaf adref i’r castell, a "
        "gosodwyd cadair naw troedfedd o uchder, a gerfiwyd gan Paul Clarke o Aberteifi o dderw, llechen ac efydd lleol, ar y Tŵr "
        "Dwyreiniol.[[cite:g02-bbc-cardigancastle,g04-wo-chair]] Enillodd yr adferiad sawl gwobr.[[cite:ct-cc-timeline]]",
        "## Ymweld heddiw",
        "Saif y castell yng nghanol y dref, ym mhen gogleddol y bont. Mae’r muriau’n amgáu safle afreolaidd tua 90 metr wrth 44, "
        "ar lethrau serth uwchben y Teifi, ac mae rhannau o’r llenfur yn sefyll o hyd, gyda thri thŵr hanner crwn, a’r mwyaf wedi’i "
        "gynnwys yn Castle Green House.[[cite:lp-cardigan-coflein]]",
        "Y tu mewn, mae ystafelloedd y tŷ’n adrodd hanes y castell a’r dref. Yn y gerddi fe welwch gadair fawr yr Eisteddfod, gyda "
        "thair cigfran arfbais yr Arglwydd Rhys, delw o Rhys â chleddyf a gwaywffon a gerfiwyd gan Simon Hedger o fonyn derwen "
        "Twrci 220 oed, a Chleddyf Heddwch, sy’n anrhydeddu eisteddfod 1176.[[cite:ct-cc-explore,ct-cc-chair]] Mae yno ardd "
        "Rhaglywiaeth, bwa o esgyrn gên morfil, a bwyty o’r enw 1176, ar ôl blwyddyn eisteddfod yr Arglwydd Rhys.[[cite:ct-cc-explore,g02-cardigancastle-history]]",
        "Yn 2026, 850 mlynedd wedi’r Nadolig hwnnw, cerddodd pyped pum metr o’r Arglwydd Rhys o’i fedd yn Nhyddewi i Gastell "
        "Aberteifi, a daeth yr Eisteddfod Genedlaethol i Lantwd, lai na phedair milltir i ffwrdd.[[cite:g07-lottery-puppet,g07-gov-850]] "
        "Ymddiriedolaeth Cadwgan sy’n rhedeg y castell; gweler ei dudalennau ei hun am amseroedd agor a thocynnau.[[cite:g77-cardigancastle-home]]",
        "Safwch ar y muriau ac edrych i lawr ar y bont. Yma y ffodd y Normaniaid o Grug Mawr, yma y cododd yr Arglwydd Rhys mewn "
        "carreg, ac yma, am y tro cyntaf ar glawr, y daeth beirdd a cherddorion Cymru i ennill cadair.[[cite:bt-lloyd-crug,ct-lloyd-1171,ct-lloyd-1176]]",
        "## Rhagor am Gastell Aberteifi",
        "-> event-the-first-eisteddfod.html | Yr eisteddfod gyntaf, Nadolig 1176",
        "-> battle-hywel-and-cynan-at-cardigan.html | Hywel a Chynan yn Aberteifi, 1145",
        "-> battle-cardigan-and-cilgerran-taken.html | Cipio Aberteifi a Chilgerran, 1165",
        "-> battle-william-marshal-retakes-cardigan-and-carmarthen.html | William Marshal yn adennill Aberteifi, 1223",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> event-the-lord-rhys.html | Oes yr Arglwydd Rhys",
        "-> town-cardigan.html | Tref Aberteifi",
    ],
)
