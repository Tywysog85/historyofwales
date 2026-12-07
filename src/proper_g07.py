"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g07: src/event_long_medieval.py."""
CITES = {}

_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")


def _dwb(code, t, author, year, note_en, note_cy):
    return dict(short=_DWB, t=t,
                by=(f"{author}, Dictionary of Welsh Biography, National Library of Wales, {year}",
                    f"{author}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, {year}"),
                note=(note_en, note_cy),
                url="https://biography.wales/article/" + code, url_cy="https://bywgraffiadur.cymru/article/" + code)


_COF = ("Coflein", "Coflein")
_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW)",
       "Comisiwn Brenhinol Henebion Cymru (CBHC)")


def _coflein(nprn, t, note_en, note_cy, url=None):
    return dict(short=_COF, t=f"{t} (NPRN {nprn})", by=_RC, note=(note_en, note_cy),
                url=url or f"https://coflein.gov.uk/en/site/{nprn}/", lang="en")


# ---------- people ----------
CITES["g07-dwb-gcynan"] = _dwb(
    "s-GRUF-APC-1055", "GRUFFUDD ap CYNAN (c. 1055 - 1137), king of Gwynedd", "Thomas Parry", 1959,
    "Driven to Ireland again in 1098, he came back the next year and was allowed to rule Anglesey, and later made himself "
    "lord of Gwynedd above the Conwy; “for the rest of his life he was left undisturbed to consolidate his kingdom”. Henry I "
    "led a great army into Gwynedd in 1114, but Gruffudd lost no land and never fought another battle. His sons Owain and "
    "Cadwaladr widened the rule of Gwynedd, so that before he died Ceredigion, Meirionnydd, Rhos, Rhufoniog and Dyffryn "
    "Clwyd were under it. He died, blind, in 1137 and was buried at Bangor. His Life, the only biography of a medieval "
    "Welsh prince to survive, is a Welsh translation of a lost Latin original.",
    "Wedi’i yrru i Iwerddon eto yn 1098, daeth yn ôl y flwyddyn ganlynol a chael rheoli Môn, ac yn ddiweddarach gwnaeth ei "
    "hun yn arglwydd Gwynedd Uwch Conwy; am weddill ei oes cafodd lonydd i gryfhau ei deyrnas. Arweiniodd Harri I fyddin "
    "fawr i Wynedd yn 1114, ond ni chollodd Gruffudd ddim tir ac ni ymladdodd frwydr arall. Ehangodd ei feibion Owain a "
    "Chadwaladr awdurdod Gwynedd, fel bod Ceredigion, Meirionnydd, Rhos, Rhufoniog a Dyffryn Clwyd dani cyn ei farw. Bu "
    "farw’n ddall yn 1137 a’i gladdu ym Mangor. Ei Fuchedd, yr unig fywgraffiad o dywysog Cymreig canoloesol i oroesi, "
    "yw cyfieithiad Cymraeg o wreiddiol Lladin coll.")

CITES["g07-dwb-grhys"] = _dwb(
    "s-GRUF-APR-1090", "GRUFFYDD ap RHYS (c. 1090 - 1137), prince of Deheubarth", "Thomas Jones Pierce", 1959,
    "Son of Rhys ap Tewdwr; when “the old South Wales monarchy disintegrated on the fall of Rhys ap Tewdwr in 1093”, "
    "Gruffydd, the infant heir, was taken to Ireland, where he grew up; he returned in 1113, and the open rebellion of 1116 "
    "failed; he came to terms with Henry I and was given land in the commote of Caeo, where he lived quietly; his sons by "
    "Gwenllian, daughter of Gruffudd ap Cynan, were Maredudd and Rhys, the youngest; he took a prominent part in the revolt "
    "after Henry’s death and was at the battle of Crug Mawr in 1136; he died in 1137.",
    "Mab Rhys ap Tewdwr; pan chwalodd hen frenhiniaeth y De ar gwymp Rhys ap Tewdwr yn 1093, aethpwyd â Gruffydd, yr etifedd "
    "bach, i Iwerddon, lle cafodd ei fagu; dychwelodd yn 1113, a methodd gwrthryfel agored 1116; daeth i gytundeb â Harri I "
    "a chael tir yng nghwmwd Caeo, lle bu’n byw’n dawel; ei feibion o Wenllian, merch Gruffudd ap Cynan, oedd Maredudd a "
    "Rhys, yr ieuengaf; bu’n amlwg yn y gwrthryfel wedi marw Harri ac roedd ym mrwydr Crug Mawr yn 1136; bu farw yn 1137.")

CITES["g07-dwb-owain"] = _dwb(
    "s-OWAI-GWY-1100", "OWAIN GWYNEDD (c. 1100 - 1170), king of Gwynedd", "Thomas Jones Pierce", 1959,
    "Second son of Gruffudd ap Cynan; in the 1120s he helped add Meirionnydd, Rhos, Rhufoniog and Dyffryn Clwyd to Gwynedd; "
    "he joined Gruffydd ap Rhys in the victory at Crug Mawr (1136) and came to full kingship on his father’s death in 1137; "
    "Mold submitted to him in 1146, and Tegeingl and Iâl were annexed in 1149; Henry II’s expedition of 1157 cost him "
    "Tegeingl and Iâl, and he did homage and apparently changed his style from ‘king’ to ‘prince’; after the general Welsh "
    "rising of 1165 he destroyed the royal strongholds of Tegeingl and carried the power of Aberffraw to the Dee; he died on "
    "28 November 1170 and was buried in Bangor cathedral; his sons included Iorwerth Drwyndwn, Maelgwn, Dafydd, Rhodri, "
    "Hywel and Cynan; it was largely through his example that the Welsh rulers took their place beside the great magnates "
    "of the age, and the poets praised him again and again.",
    "Ail fab Gruffudd ap Cynan; yn y 1120au helpodd i ychwanegu Meirionnydd, Rhos, Rhufoniog a Dyffryn Clwyd at Wynedd; "
    "ymunodd â Gruffydd ap Rhys yn y fuddugoliaeth yng Nghrug Mawr (1136) a daeth yn frenin llawn ar farw ei dad yn 1137; "
    "ymostyngodd yr Wyddgrug iddo yn 1146, a chyfeddiannwyd Tegeingl ac Iâl yn 1149; collodd Degeingl ac Iâl yn ymgyrch "
    "Harri II yn 1157, gwnaeth wrogaeth ac mae’n debyg iddo newid ei deitl o ‘frenin’ i ‘dywysog’; wedi gwrthryfel "
    "cyffredinol 1165 dinistriodd gestyll y brenin yn Nhegeingl a dwyn grym Aberffraw hyd at afon Dyfrdwy; bu farw ar 28 "
    "Tachwedd 1170 a’i gladdu yn eglwys gadeiriol Bangor; ymhlith ei feibion roedd Iorwerth Drwyndwn, Maelgwn, Dafydd, "
    "Rhodri, Hywel a Chynan; i raddau helaeth drwy ei esiampl ef y cymerodd rheolwyr Cymru eu lle ochr yn ochr â mawrion "
    "yr oes, a chanodd y beirdd ei glod dro ar ôl tro.")

# ---------- places and battles ----------
CITES["g07-coflein-gwenllian"] = _coflein(
    402324, "Maes Gwenllian, site of Battle, Mynyddygarreg",
    "The battle of 1136 near Kidwelly, the only major battle in medieval Wales in which a woman is documented as commanding "
    "one of the armies. Gerald of Wales writes that while her husband Gruffydd ap Rhys “had gone to North Wales for "
    "reinforcements”, Gwenllian led an army; she was beaten by Maurice de Londres, her son Morgan was killed and Maelgwn "
    "captured, and she was beheaded. The name Maes Gwenllian is recorded in a deed of 1432, and a monument to the battle "
    "stands outside the entrance to Kidwelly Castle.",
    "Brwydr 1136 ger Cydweli, yr unig frwydr fawr yng Nghymru’r Oesoedd Canol lle cofnodir menyw yn arwain un o’r byddinoedd. "
    "Dywed Gerallt Gymro, tra oedd ei gŵr Gruffydd ap Rhys wedi mynd i’r Gogledd am atgyfnerthion, i Wenllian arwain "
    "byddin; fe’i trechwyd gan Maurice de Londres, lladdwyd ei mab Morgan a daliwyd Maelgwn, a thorrwyd ei phen. Cofnodir yr "
    "enw Maes Gwenllian mewn gweithred o 1432, ac mae cofeb i’r frwydr y tu allan i fynedfa Castell Cydweli.",
    url="https://coflein.gov.uk/en/site/402324/")

CITES["g07-coflein-crug"] = _coflein(
    402323, "Crug Mawr, site of Battle, near Cardigan",
    "The battle of 1136, the culmination of the Welsh revolts after Henry I’s death: the Welsh won and Welsh lordship was "
    "restored over much of south and west Wales. The Breviate Chronicle tells how Owain and Cadwaladr, with Gruffydd ap Rhys "
    "and others, came to Cardigan; against them came Stephen the constable, the sons of Gerald and “all the French host”, "
    "with the Flemings of Rhos; the French and Flemings were put to flight, captured, killed and burned, trampled by the "
    "horse and drowned in the river. Crug Mawr is taken to be the hill called Banc y Warren; skulls “cleft by battle axes” "
    "are said to have been dug up near Cardigan Bridge.",
    "Brwydr 1136, uchafbwynt gwrthryfeloedd y Cymry wedi marw Harri I: enillodd y Cymry ac adferwyd arglwyddiaeth Gymreig dros "
    "lawer o’r de a’r gorllewin. Mae’r Breviate Chronicle yn adrodd sut y daeth Owain a Chadwaladr, gyda Gruffydd ap Rhys ac "
    "eraill, i Aberteifi; yn eu herbyn daeth Steffan y cwnstabl, meibion Gerallt a holl lu’r Ffrancod, gyda Fflemisiaid "
    "Rhos; ffodd y Ffrancod a’r Fflemisiaid, a’u dal, eu lladd a’u llosgi, eu sathru gan y meirch a’u boddi yn yr afon. "
    "Credir mai’r bryn a elwir Banc y Warren yw Crug Mawr; dywedir i benglogau wedi’u hollti gan fwyeill gael eu codi ger "
    "Pont Aberteifi.")

CITES["g07-coflein-tintern"] = _coflein(
    359, "Tintern Abbey",
    "Founded in 1131 by Walter fitz Richard of Clare, lord of Chepstow, with monks from L’Aumône in France, “only the second "
    "Cistercian plantation in Britain”; the Gothic church was begun in 1269 and consecrated in 1301; the abbey was "
    "surrendered in September 1536; the ruins were rediscovered in the late eighteenth century by the artists and poets of "
    "the Romantic age, and bought by the Crown in 1901.",
    "Sefydlwyd yn 1131 gan Walter fitz Richard o Clare, arglwydd Cas-gwent, gyda mynaich o L’Aumône yn Ffrainc, dim ond yr ail "
    "sefydliad Sistersaidd ym Mhrydain; dechreuwyd yr eglwys Gothig yn 1269 a’i chysegru yn 1301; ildiwyd yr abaty ym Medi "
    "1536; ailddarganfuwyd yr adfeilion ar ddiwedd y ddeunawfed ganrif gan arlunwyr a beirdd yr oes Ramantaidd, a’u prynu "
    "gan y Goron yn 1901.")

CITES["g07-cadw-tintern"] = dict(
    short=("Cadw", "Cadw"), t="Tintern Abbey, listed building record 24037",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Founded on 9 May 1131 by Walter fitz Richard of Clare, lord of Chepstow, “the first Cistercian house in Wales”; the "
          "new church begun about 1269; the abbey closed on 8 September 1536; it drew visitors after Gilpin’s Observations on "
          "the River Wye (1782), and the work of Wordsworth and Turner added to the interest, making it a major international "
          "attraction “that it then became and has since remained”; bought by the Crown in 1901; in the care of Cadw since 1984.",
          "Sefydlwyd ar 9 Mai 1131 gan Walter fitz Richard o Clare, arglwydd Cas-gwent, y tŷ Sistersaidd cyntaf yng Nghymru; "
          "dechreuwyd yr eglwys newydd tua 1269; caeodd yr abaty ar 8 Medi 1536; denodd ymwelwyr wedi Observations on the River "
          "Wye Gilpin (1782), ac ychwanegodd gwaith Wordsworth a Turner at y diddordeb, gan ei wneud yn atyniad rhyngwladol mawr "
          "a fu felly byth wedyn; prynwyd gan y Goron yn 1901; yng ngofal Cadw ers 1984."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=24037", lang="en")

CITES["g07-cadw-tintern"]["t"] = "Abbey Church of St Mary (Tintern Abbey) including monastic buildings, listed building 24037"

CITES["g07-dwb-rhys"] = _dwb(
    "s-RHYS-APG-1132", "RHYS ap GRUFFYDD (1132 - 1197), lord of Deheubarth, known in history as ‘Yr Arglwydd Rhys’ (‘The lord Rhys’)",
    "Thomas Jones Pierce", 1959,
    "Younger son of Gruffydd ap Rhys and Gwenllian; sole ruler of Deheubarth from 1155; in 1158 he submitted to Henry II, lost "
    "Ceredigion and much of Ystrad Tywi, and from then on the chronicles call him ‘the lord Rhys’; in the great rising of 1164–5 "
    "he seized Ceredigion and Emlyn, with the castles of Cardigan and Cilgerran, and held them for life; after 1170 Henry sought "
    "his friendship, confirmed him in Deheubarth and made him justice of South Wales, the leading native magnate of the time; "
    "castles in the new style were begun at Dinefwr and Cardigan, where the ‘eisteddfod’ of 1176 was held under his auspices; "
    "Whitland had his protection, Strata Florida was virtually his creation and Talley his own foundation; he died on 28 April "
    "1197 and was buried in St Davids cathedral.",
    "Mab ieuengaf Gruffydd ap Rhys a Gwenllian; unig reolwr y Deheubarth o 1155; yn 1158 ymostyngodd i Harri II, colli "
    "Ceredigion a llawer o Ystrad Tywi, ac o hynny ymlaen geilw’r croniclau ef yn ‘yr Arglwydd Rhys’; yng ngwrthryfel mawr "
    "1164–5 cipiodd Geredigion ac Emlyn, gyda chestyll Aberteifi a Chilgerran, a’u dal am ei oes; wedi 1170 ceisiodd Harri ei "
    "gyfeillgarwch, ei gadarnhau yn y Deheubarth a’i wneud yn ustus De Cymru, prif uchelwr brodorol yr oes; dechreuwyd cestyll "
    "o’r math newydd yn Ninefwr ac Aberteifi, lle cynhaliwyd ‘eisteddfod’ 1176 dan ei nawdd; cafodd Hendy-gwyn ei nawdd, Ystrad "
    "Fflur oedd ei greadigaeth ef i bob pwrpas a Thalyllychau ei sefydliad ei hun; bu farw ar 28 Ebrill 1197 a’i gladdu yn "
    "eglwys gadeiriol Tyddewi.")

CITES["g07-dwb-geoffrey"] = _dwb(
    "s-SIEF-OFY-1090", "GEOFFREY of MONMOUTH (1090? - 1155), bishop of St Asaph and chronicler", "Idris Llewelyn Foster", 1959,
    "Born between 1090 and 1100 and brought up at Monmouth; his Historia Regum Britanniae appeared at the beginning of 1136, "
    "with editions dedicated to Robert, earl of Gloucester, and others; it gives the history of the Britons from the coming of "
    "Brutus to the arrival of the Saxons, with the Prophecies of Merlin in its body; Geoffrey names as his chief source “a very "
    "ancient book” in the British tongue given him by Walter, archdeacon of Oxford; it was at once widely popular, with about "
    "200 manuscripts surviving; it brought king Arthur “into a new and greater fame”; it was soon turned into Welsh as Brut y "
    "Brenhinedd, by three different translators, and nine Welsh copies older than the end of the 14th century survive.",
    "Ganed rhwng 1090 a 1100 a’i fagu yn Nhrefynwy; ymddangosodd ei Historia Regum Britanniae ddechrau 1136, gyda fersiynau "
    "wedi’u cyflwyno i Robert, iarll Caerloyw, ac eraill; rhydd hanes y Brythoniaid o ddyfodiad Brutus hyd ddyfodiad y "
    "Saeson, gyda Phroffwydoliaethau Myrddin yn ei chanol; enwa Sieffre ei brif ffynhonnell yn ‘hen lyfr’ yn iaith y "
    "Brythoniaid a gafodd gan Walter, archddiacon Rhydychen; bu’n boblogaidd ar unwaith, ac mae tua 200 o lawysgrifau ar "
    "glawr; dug y brenin Arthur i fri newydd a mwy; fe’i trowyd yn fuan i’r Gymraeg fel Brut y Brenhinedd, gan dri "
    "chyfieithydd gwahanol, ac mae naw copi Cymraeg o cyn diwedd y 14eg ganrif ar glawr.")

CITES["g07-webb-nesta"] = dict(
    short=("Compendium of Irish Biography", "Compendium of Irish Biography"), t="Nesta",
    by=("Alfred Webb, A Compendium of Irish Biography, Dublin, 1878; on Library Ireland",
        "Alfred Webb, A Compendium of Irish Biography, Dulyn, 1878; ar Library Ireland"),
    note=("Nesta, daughter of Rhys ap Tudor Mawr, prince of South Wales, “was the ancestor of some of the leading Anglo-Norman "
          "invaders of Ireland”; her children by Gerald FitzWalter included William, Maurice FitzGerald (died 1176), father of "
          "the ancestors of the earls of Kildare and of the Desmond FitzGeralds, David FitzGerald, bishop of St David’s 1147 to "
          "1176, and Angharad, mother of Gerald de Barry (Giraldus Cambrensis); by Stephen, constable of Cardigan, she bore Robert "
          "FitzStephen, “the conqueror of Waterford”.",
          "Roedd Nest, merch Rhys ap Tewdwr Mawr, tywysog De Cymru, yn hynafiad i rai o brif oresgynwyr Eingl-Normanaidd "
          "Iwerddon; ymhlith ei phlant o Gerallt fab Gwallter roedd William, Maurice FitzGerald (bu farw 1176), tad hynafiaid "
          "ieirll Kildare a FitzGeraldiaid Desmond, David FitzGerald, esgob Tyddewi 1147 i 1176, ac Angharad, mam Gerallt de Barri "
          "(Gerallt Gymro); o Steffan, cwnstabl Aberteifi, ganwyd iddi Robert FitzStephen, ‘concwerwr Waterford’."),
    url="https://www.libraryireland.com/biography/Nesta.php", lang="en")

CITES["g07-cadw-strata"] = dict(
    short=("Cadw", "Cadw"), t="Strata Florida Abbey ruins, listed building 9913",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Said to have been founded with monks from Whitland in 1164 by Robert Fitz Stephen; the next year the land passed to "
          "Rhys ap Gruffydd and the abbey “was seen as a foundation of the Lord Rhys”, who confirmed his grants in a charter of "
          "1184; it became the burial place of his heirs, and the record lists his sons Gruffudd, Hywel Sais, Maelgwn and Morgan "
          "and their sons and grandsons, buried between 1201 and 1275; in 1238 Llywelyn the Great summoned the Welsh magnates "
          "here “to swear loyalty to his son Dafydd”; it was “probably the scriptorium for the royal annals”.",
          "Dywedir iddo gael ei sefydlu gyda mynaich o Hendy-gwyn yn 1164 gan Robert fab Steffan; y flwyddyn ganlynol aeth y tir i "
          "Rys ap Gruffudd ac ystyrid yr abaty yn sefydliad yr Arglwydd Rhys, a gadarnhaodd ei roddion mewn siarter yn 1184; daeth "
          "yn gladdfa ei etifeddion, ac mae’r cofnod yn rhestru ei feibion Gruffudd, Hywel Sais, Maelgwn a Morgan a’u meibion a’u "
          "hwyrion, a gladdwyd rhwng 1201 a 1275; yn 1238 galwodd Llywelyn Fawr uchelwyr Cymru yma i dyngu llw i’w fab Dafydd; "
          "yma, yn ôl pob tebyg, yr oedd ysgrifdy’r cronicl brenhinol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=9913", lang="en")

CITES["g07-cadw-strata-visit"] = dict(
    short=("Cadw", "Cadw"), t="Strata Florida Abbey",
    by=("Cadw, places to visit", "Cadw, lleoedd i ymweld â nhw"),
    note=("“Grand medieval abbey where generations of Welsh princes are buried”, “the final resting place for generations of "
          "medieval Welsh princes”; the poet Dafydd ap Gwilym “is said to be buried under a yew in the churchyard”, and there is "
          "a memorial to him in the north transept.",
          "Abaty canoloesol mawreddog lle claddwyd cenedlaethau o dywysogion Cymru; dywedir bod y bardd Dafydd ap Gwilym wedi’i "
          "gladdu dan ywen yn y fynwent, ac mae cofeb iddo yn y transept gogleddol."),
    url="https://cadw.gov.wales/daysout/strata-florida-abbey/?lang=en", lang="en")

CITES["g07-monastic-strata"] = dict(
    short=("Monastic Wales", "Cymru Fynachaidd"), t="Site details: Strata Florida",
    by=("Monastic Wales project (Aberystwyth, Bangor and Cardiff universities)",
        "Prosiect Monastic Wales (prifysgolion Aberystwyth, Bangor a Chaerdydd)"),
    note=("Cistercian, mother house Whitland; founded by Robert fitz Stephen, official foundation 1 June 1164, colonised from "
          "Whitland; in 1165 the Lord Rhys seized Cardigan and took over the patronage; his brother Cadell was buried there in "
          "1175 and his son Gruffydd in 1201; from the late twelfth century the monks kept annals, and the house became a key "
          "keeper of Welsh culture; the charter of 1184; in 1238 Llywelyn ab Iorwerth summoned all the princes of Wales there to "
          "swear fealty to his son Dafydd.",
          "Sistersaidd, a’i fam-dŷ yn Hendy-gwyn; sefydlwyd gan Robert fab Steffan, a’r dyddiad swyddogol yw 1 Mehefin 1164, gyda "
          "mynaich o Hendy-gwyn; yn 1165 cipiodd yr Arglwydd Rhys Aberteifi a chymryd y nawdd; claddwyd ei frawd Cadell yno yn 1175 "
          "a’i fab Gruffudd yn 1201; o ddiwedd y ddeuddegfed ganrif cadwodd y mynaich groniclau, a daeth y tŷ yn un o brif "
          "geidwaid diwylliant Cymru; siarter 1184; yn 1238 galwodd Llywelyn ab Iorwerth holl dywysogion Cymru yno i dyngu llw i’w "
          "fab Dafydd."),
    url="https://www.monasticwales.org/site/32", lang="en")

CITES["g07-dhi-strata"] = dict(
    short=("Cistercians in Wales", "Sistersiaid yng Nghymru"), t="Cistercian Abbeys: Strata Florida",
    by=("The Cistercians in Yorkshire and Wales, Digital Humanities Institute, University of Sheffield",
        "Y Sistersiaid yn Swydd Efrog a Chymru, Sefydliad y Dyniaethau Digidol, Prifysgol Sheffield"),
    note=("Founded in 1164 by Robert fitz Stephen with monks from Whitland on the banks of the Fflur; the Lord Rhys took over "
          "its patronage; in 1238 Llywelyn the Great called the native princes there to swear fealty; Gerald of Wales left his "
          "library at the abbey, and it was at Strata Florida that “the national annals of Wales, the Brut y Tywysogion or "
          "Chronicle of the Princes, were written”.",
          "Sefydlwyd yn 1164 gan Robert fab Steffan gyda mynaich o Hendy-gwyn ar lan afon Fflur; cymerodd yr Arglwydd Rhys y "
          "nawdd; yn 1238 galwodd Llywelyn Fawr y tywysogion brodorol yno i dyngu llw; gadawodd Gerallt Gymro ei lyfrgell yn yr "
          "abaty, ac yn Ystrad Fflur yr ysgrifennwyd cronicl cenedlaethol Cymru, Brut y Tywysogion."),
    url="https://www.dhi.ac.uk/cistercians/abbeys/strata_florida.php", lang="en")

CITES["g07-coflein-crogen"] = dict(
    short=_COF, t="Battle of Crogen, Glyn Ceiriog (NPRN 410131)", by=_RC,
    note=("The battle of 1165, in Welsh, with the chronicle text: Henry II came with a huge army to Oswestry, while the Welsh "
          "rulers, Owain Gwynedd and Cadwaladr, the Lord Rhys, Owain Cyfeiliog and Iorwerth Goch of Powys, gathered at Corwen in a "
          "rare show of unity; the king had the woods of Dyffryn Ceiriog cut down, and a few chosen Welshmen “who knew not what it "
          "was to be beaten” met him there; on the Berwyn he was oppressed by a huge tempest of wind and rain, and when his food "
          "ran short he went back to the plains of England. Thomas Pennant (1778) first called it the battle of Crogen and named "
          "the place Adwy’r Beddau, the pass of the graves; a plaque stands on Castle Mill Bridge near Chirk.",
          "Brwydr 1165, yn Gymraeg, gyda thestun y Brut: daeth Harri II â byddin enfawr i Groesoswallt, tra ymgasglodd rheolwyr y "
          "Cymry, Owain Gwynedd a Chadwaladr, yr Arglwydd Rhys, Owain Cyfeiliog ac Iorwerth Goch o Bowys, yng Nghorwen mewn "
          "enghraifft brin o undod; peri’r brenin dorri coed Dyffryn Ceiriog, a daeth ychydig o Gymry dethol na wyddent beth oedd "
          "cael eu trechu ar ei draws; ar y Berwyn fe’i gorthrymwyd gan dymestl enfawr o wynt a glaw, a phan aeth ei fwyd yn brin "
          "aeth yn ôl i wastadeddau Lloegr. Thomas Pennant (1778) a’i galwodd gyntaf yn frwydr Crogen ac a enwodd y lle yn Adwy’r "
          "Beddau; mae plac ar Bont Melin y Castell ger y Waun."),
    url="https://coflein.gov.uk/en/site/410131/")

CITES["g07-bbc-ewloe"] = dict(
    short=("BBC News", "BBC News"), t="13th Century castle is to be sold",
    by=("BBC News, 18 November 2009", "BBC News, 18 Tachwedd 2009"),
    note=("Ewloe Castle, built by Llywelyn ap Gruffydd, “stands close to the site where 200 Welshmen, led by the king of north "
          "Wales Owain Gwynedd, ambushed - and nearly killed - King Henry II in 1157”.",
          "Saif Castell Ewlo, a godwyd gan Lywelyn ap Gruffudd, yn agos i’r fan lle bu i 200 o Gymry, dan arweiniad brenin "
          "Gogledd Cymru Owain Gwynedd, ymosod o guddfan ar y brenin Harri II yn 1157, a bu bron iddynt ei ladd."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/north_east/8364611.stm", lang="en")


# ---------- Brut y Tywysogion, ab Ithel's translation (the Brut's years here often run a year behind) ----------
def _brut(years, note_en, note_cy):
    return dict(short=("Brut y Tywysogion", "Brut y Tywysogion"),
                t=f"Brut y Tywysogion, or The Chronicle of the Princes, {years}",
                by=("John Williams ab Ithel (trans.), Rolls Series, 1860; on maryjones.us",
                    "John Williams ab Ithel (cyf.), Rolls Series, 1860; ar maryjones.us"),
                note=(note_en, note_cy), url="https://maryjones.us/ctexts/brut_y_tywysogion.html", lang="en")


CITES["g07-brut-1109"] = _brut(
    "year 1108 (= 1109)",
    "Owain son of Cadwgan broke into the castle by night where Gerald the steward and Nest were sleeping; Nest said “Go not out "
    "to the door, for there thy enemies wait for thee; but come and follow me”, and “she conducted him to a privy, adjoining the "
    "castle, whence, it is said, he escaped”; they took Nest “with her two sons and daughter”; the king’s steward at Shrewsbury "
    "set the sons of Rhirid and Uchtryd against Owain and Cadwgan, who fled, and Owain went to Ireland.",
    "Torrodd Owain fab Cadwgan i’r castell liw nos lle cysgai Gerallt y distain a Nest; meddai Nest, ‘Na ddos allan i’r drws, "
    "canys yno y mae dy elynion yn dy ddisgwyl; ond tyrd a chanlyn fi’, a’i arwain i geudy wrth y castell, ac oddi yno, meddir, "
    "y dihangodd; cymerasant Nest gyda’i dau fab a’i merch; gosododd distain y brenin yn Amwythig feibion Rhirid ac Uchtryd yn "
    "erbyn Owain a Chadwgan, a ffoesant, ac aeth Owain i Iwerddon.")

CITES["g07-brut-1113"] = _brut(
    "year 1113 (= 1116)",
    "Gruffudd son of Rhys attacked “the castle that was near Arberth, and burned it”; at Llanymddyfri the garrison withstood him, "
    "though he burned the outworks; at the castle near Abertawy he burned the outworks while the garrison held the tower; then he "
    "“made a night attack” on the castle of Carmarthen and, after burning the outer ward without entering the tower, returned "
    "with his spoils to the woods.",
    "Ymosododd Gruffudd fab Rhys ar y castell ger Arberth a’i losgi; yn Llanymddyfri gwrthsafodd y gwarchodlu ef, er iddo losgi’r "
    "amddiffynfeydd allanol; yn y castell ger Abertawe llosgodd yr amddiffynfeydd allanol tra daliai’r gwarchodlu’r tŵr; yna "
    "ymosododd liw nos ar gastell Caerfyrddin, ac wedi llosgi’r beili allanol heb fynd i’r tŵr, dychwelodd â’i ysbail i’r coed.")

CITES["g07-brut-1137"] = _brut(
    "year 1136 (= 1137)",
    "Gruffudd son of Cynan died, “the king and sovereign and prince and defender and pacifier of all the Welsh”, after many "
    "dangers by sea and land and innumerable victories, after gathering back into Gwynedd those the Normans had scattered, "
    "“after building in his time many churches”, and after taking the habit of a monk.",
    "Bu farw Gruffudd fab Cynan, brenin a phennaeth a thywysog ac amddiffynnwr a heddychwr holl Gymru, wedi llawer o beryglon ar "
    "fôr a thir a buddugoliaethau dirifedi, wedi casglu’n ôl i Wynedd y rhai a wasgarwyd gan y Normaniaid, wedi adeiladu llawer "
    "o eglwysi yn ei ddydd, ac wedi cymryd abid mynach.")

CITES["g07-brut-1170"] = _brut(
    "year 1169 (= 1170)",
    "“In the end of that year, the month of November, died Owain Gwynedd … prince of Gwynedd, a man of great celebrity, and of the "
    "most extraordinary sagacity, nobleness, fortitude, and bravery in Wales, invincible from his youth, after numberless "
    "victories”.",
    "Ar ddiwedd y flwyddyn honno, ym mis Tachwedd, bu farw Owain Gwynedd, tywysog Gwynedd, gŵr o fri mawr, o ddoethineb, "
    "bonedd, cadernid a dewrder rhyfeddol yng Nghymru, anorchfygol o’i ieuenctid, wedi buddugoliaethau dirifedi.")

CITES["g07-brut-1197"] = _brut(
    "year 1197, with the Latin verses on the Lord Rhys",
    "The lord Rhys died on the fourth day of the calends of May, “the man who was the head and shield and strength of the South "
    "and of all Wales, and the hope and defence of all the tribes of the Britons”; the Latin verses made on his death (“Resus "
    "obit, Cambria tota gemit”) and those on his tomb, which end “Wallia jam viduata dolet”, Wales, now widowed, grieves.",
    "Bu farw’r Arglwydd Rhys ar y pedwerydd dydd o galan Mai, ‘y gŵr a oedd yn ben a tharian a nerth y De a holl Gymru, a gobaith "
    "ac amddiffyn holl lwythau’r Brythoniaid’; y penillion Lladin a wnaed ar ei farw (‘Resus obit, Cambria tota gemit’) a’r rhai "
    "ar ei feddrod, sy’n gorffen ‘Wallia jam viduata dolet’, Cymru, yn awr yn weddw, sy’n galaru.")

CITES["g07-brut-1211"] = _brut(
    "years 1210 to 1212 (= 1211 to 1212)",
    "King John “formed a design of entirely divesting Llywelyn of his dominion” and led a vast army into Gwynedd “with the view of "
    "utterly destroying it”; the first campaign failed for want of food, but in August he came again, crossed the Conwy and burned "
    "Bangor; Llywelyn “sent his wife, who was daughter of the king, to the king, to make peace”, giving hostages and the midland "
    "district; the next year Llywelyn and the Welsh princes rose against the king’s castles, and in 1212, absolved by the pope, they "
    "“with one consent, rose against the king, and bravely wrested from him the midland district”.",
    "Bwriadodd y brenin John ddifeddiannu Llywelyn yn llwyr o’i deyrnas ac arweiniodd fyddin enfawr i Wynedd i’w dinistrio’n "
    "llwyr; methodd yr ymgyrch gyntaf am ddiffyg bwyd, ond ym mis Awst daeth eto, croesi Conwy a llosgi Bangor; anfonodd Llywelyn "
    "ei wraig, merch y brenin, at y brenin i wneud heddwch, gan roi gwystlon a’r Berfeddwlad; y flwyddyn ganlynol cododd Llywelyn "
    "a thywysogion Cymru yn erbyn cestyll y brenin, ac yn 1212, wedi i’r pab eu rhyddhau o’u llw, codasant yn unfryd yn erbyn y "
    "brenin ac ennill y Berfeddwlad yn ôl yn ddewr.")

CITES["g07-brut-1216"] = _brut(
    "year 1216",
    "The partition of the lands of Deheubarth at Aberdyfi “in the presence of Llywelyn, son of Iorwerth, when all the Welsh "
    "princes, for the most part and all the wise men of Gwynedd were summoned thither”: Maelgwn had three cantrefs of Dyfed and "
    "lands in the Vale of Tywi and Ceredigion; the sons of Gruffudd had Cardigan and three cantrefs of Ceredigion; Rhys the Hoarse "
    "had Cantref Mawr, Cantref Bychan, Cydweli and Carnwyllion; that year Gwenwynwyn of Powys broke “the homage which he had done "
    "to Llywelyn”.",
    "Rhannu tiroedd y Deheubarth yn Aberdyfi gerbron Llywelyn ab Iorwerth, pan wysiwyd yno y rhan fwyaf o dywysogion Cymru a holl "
    "ddoethion Gwynedd: cafodd Maelgwn dri chantref yn Nyfed a thiroedd yn Ystrad Tywi a Cheredigion; cafodd meibion Gruffudd "
    "Aberteifi a thri chantref yng Ngheredigion; cafodd Rhys Gryg y Cantref Mawr, y Cantref Bychan, Cydweli a Charnwyllion; y "
    "flwyddyn honno torrodd Gwenwynwyn o Bowys y wrogaeth a wnaethai i Lywelyn.")

CITES["g07-brut-1240"] = _brut(
    "year 1240",
    "Llywelyn son of Iorwerth, prince of Wales, died, “the man whose good works it would be difficult to enumerate”, and was "
    "buried at Aberconwy “after taking the habit of religion”; David, his son by Joan, daughter of king John, reigned after him.",
    "Bu farw Llywelyn ab Iorwerth, tywysog Cymru, ‘y gŵr y byddai’n anodd rhifo ei weithredoedd da’, a’i gladdu yn Aberconwy wedi "
    "cymryd abid crefydd; teyrnasodd Dafydd, ei fab o Siwan, merch y brenin John, ar ei ôl.")

CITES["g07-monastic-llanfaes"] = dict(
    short=("Monastic Wales", "Cymru Fynachaidd"), t="Site details: Llanfaes (Friary)",
    by=("Monastic Wales project (Aberystwyth, Bangor and Cardiff universities)",
        "Prosiect Monastic Wales (prifysgolion Aberystwyth, Bangor a Chaerdydd)"),
    note=("The Franciscan friary at Llanfaes was founded by Llywelyn ap Iorwerth in memory of his wife Joan (Siwan), who died in "
          "1237; “What is thought to be her tomb stone now lies in the church of St Mary and St Nicholas, Beaumaris”.",
          "Sefydlwyd brodordy’r Ffransisiaid yn Llan-faes gan Lywelyn ab Iorwerth er cof am ei wraig Siwan, a fu farw yn 1237; mae’r "
          "hyn y credir yw ei charreg fedd yn awr yn eglwys y Santes Fair a Sant Nicolas, Biwmares."),
    url="https://www.monasticwales.org/browsedb.php?func=showsite&siteID=55", lang="en")

CITES["g07-bbc-saunders"] = dict(
    short=("BBC Wales Arts", "BBC Cymru"), t="Saunders Lewis",
    by=("BBC Wales Arts (archived page)", "BBC Cymru, y celfyddydau (tudalen archif)"),
    note=("Saunders Lewis was “above all a dramatist”; among his plays are Blodeuwedd, Siwan (1956), Brad (1958) and Cymru Fydd "
          "(1967).",
          "Dramodydd yn anad dim oedd Saunders Lewis; ymhlith ei ddramâu mae Blodeuwedd, Siwan (1956), Brad (1958) a Cymru Fydd "
          "(1967)."),
    url="https://www.bbc.co.uk/wales/arts/sites/saunders-lewis/", lang="en")

CITES["g07-brut-1157"] = _brut(
    "year 1156 (= 1157)",
    "Henry II brought “an immense army” towards Gwynedd; Owain encamped at Basingwerk; the earls went along the strand, while the "
    "king himself with his best troops went through the Wood of Cennadlog, where “David and Cynan, sons of Owain, intercepted them "
    "in the trackless wood, and fought a severe battle with the king; who after having many of his men killed, scarcely escaped”; "
    "the king’s fleet landed on Môn and pillaged the churches, and the next day the men of Môn beat them, and “scarcely a few of "
    "them escaped to the ships”; then the king made peace with Owain.",
    "Daeth Harri II â byddin enfawr tua Gwynedd; gwersyllodd Owain yn Ninas Basing; aeth yr ieirll ar hyd y traeth, tra aeth y "
    "brenin ei hun gyda’i filwyr gorau drwy Goed Cennadlog, lle daliodd Dafydd a Chynan, meibion Owain, hwy yn y coed diarffordd "
    "ac ymladd brwydr galed â’r brenin, a phrin y dihangodd yntau wedi colli llawer o’i wŷr; glaniodd llynges y brenin ym Môn ac "
    "ysbeilio’r eglwysi, a thrannoeth trechodd gwŷr Môn hwy, a phrin y dihangodd ychydig i’r llongau; yna gwnaeth y brenin "
    "heddwch ag Owain.")

CITES["g07-coflein-coleshill"] = _coflein(
    402325, "Coleshill; Cwnsyllt, Supposed site of Battle in 1157, near Flint",
    "The single major engagement of Henry II’s campaign of 1157 against Owain Gwynedd: the Breviate Chronicle tells how Owain and his "
    "sons camped at Dinas Basing, and Cynan and Dafydd gave the king a sharp battle in which many of his men were killed; Gerald of "
    "Wales places it “in a narrow wooded pass near Coleshill”, and the Peniarth 20 Brut names Hawarden Wood; the battle most likely "
    "took place between Dinas Basing and Hawarden, near Ewloe.",
    "Unig frwydr fawr ymgyrch Harri II yn erbyn Owain Gwynedd yn 1157: yn ôl y Breviate Chronicle gwersyllodd Owain a’i feibion yn "
    "Ninas Basing, a rhoddodd Cynan a Dafydd frwydr chwyrn i’r brenin pan laddwyd llawer o’i wŷr; dywed Gerallt Gymro iddi fod "
    "mewn bwlch coediog cul ger Cwnsyllt, ac enwir coed Penarlâg yn Brut Peniarth 20; yr oedd y frwydr, yn fwyaf tebyg, rhwng "
    "Dinas Basing a Phenarlâg, ger Ewlo.",
    url="https://coflein.gov.uk/en/site/402325")

CITES["g07-bbc-ewloe-plaque"] = dict(
    short=("BBC News", "BBC News"), t="Plaque marks Welsh king’s triumph",
    by=("BBC News, 26 January 2008", "BBC News, 26 Ionawr 2008"),
    note=("A plaque set in sandstone was unveiled to the battle of Ewloe of 1157, when “200 Welshmen led by Owain Gwynedd, who was "
          "then king of north Wales, nearly kill[ed] English monarch Henry II”; the fight was in Ewloe wood, near where the ruins of "
          "Ewloe Castle stand.",
          "Dadorchuddiwyd plac mewn tywodfaen i frwydr Ewlo yn 1157, pan fu bron i 200 o Gymry dan Owain Gwynedd, brenin Gogledd "
          "Cymru ar y pryd, ladd y brenin Harri II; bu’r ymladd yng nghoed Ewlo, ger adfeilion Castell Ewlo."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/north_east/7210284.stm", lang="en")

CITES["g07-dwb-llywg"] = _dwb(
    "s-LLYW-APG-1200", "LLYWELYN ap GRUFFYDD (‘Llywelyn the Last’, or Llywelyn II), Prince of Wales (died 1282)",
    "Thomas Jones Pierce", 1959,
    "After the peace of Woodstock (1247) he had for eight years to share with Owain a much diminished realm west of the Conwy; "
    "his victory over Owain and Dafydd at Bryn Derwin in 1255 was the first step towards the undivided power once held by "
    "Llywelyn I; between 1256 and 1267 he had almost unbroken military success and reunited North Wales from the Dyfi to the Dee; "
    "in 1258 the other native princes transferred their homage from the king to him and he declared himself Prince of Wales, "
    "“a tour de force of great constitutional significance”, recognised by Henry III at Montgomery (1267), which “raises Llywelyn "
    "to a unique place among the great figures of Welsh history as the sponsor of the first experiment in Welsh statehood”; the "
    "peace of Aberconwy (1277) left him only Gwynedd west of the Conwy, with the title of Prince of Wales; he married Eleanor de "
    "Montfort at Worcester on 13 October 1278, the wedding delayed since 1275 by her detention at Windsor; Dafydd’s attack on "
    "Hawarden on Palm Sunday 1282 began the war; he was killed on 11 December 1282 on the banks of the Irfon, not in open battle, "
    "by one who did not know who he was; his head was sent for public display in London, and his body buried by the Cistercians "
    "of Cwm Hir, an order to which he was much attached; his daughter Gwenllian ended her days as a nun of Sempringham.",
    "Wedi heddwch Woodstock (1247) bu’n rhaid iddo am wyth mlynedd rannu ag Owain deyrnas lawer llai i’r gorllewin o Gonwy; ei "
    "fuddugoliaeth ar Owain a Dafydd ym Mryn Derwin yn 1255 oedd y cam cyntaf tuag at adfer grym cyfan Llywelyn I; rhwng 1256 a "
    "1267 cafodd lwyddiant milwrol bron yn ddi-dor ac ailunodd Ogledd Cymru o’r Ddyfi i’r Ddyfrdwy; yn 1258 trosglwyddodd y "
    "tywysogion brodorol eraill eu gwrogaeth o’r brenin iddo ef, a chyhoeddodd ei hun yn Dywysog Cymru, camp o arwyddocâd "
    "cyfansoddiadol mawr, a gydnabuwyd gan Harri III yn Nhrefaldwyn (1267), sy’n rhoi i Lywelyn le unigryw ymhlith mawrion hanes "
    "Cymru fel noddwr yr arbrawf cyntaf mewn gwladwriaeth Gymreig; gadawodd heddwch Aberconwy (1277) iddo Wynedd i’r gorllewin o "
    "Gonwy yn unig, gyda’r teitl Tywysog Cymru; priododd Eleanor de Montfort yng Nghaerwrangon ar 13 Hydref 1278, wedi oedi er "
    "1275 am iddi gael ei chadw yn Windsor; ymosodiad Dafydd ar Benarlâg ar Sul y Blodau 1282 a ddechreuodd y rhyfel; lladdwyd ef "
    "ar 11 Rhagfyr 1282 ar lan Irfon, nid mewn brwydr agored, gan un nad oedd yn gwybod pwy ydoedd; anfonwyd ei ben i’w arddangos "
    "yn Llundain, a chladdwyd ei gorff gan Sistersiaid Cwm Hir, urdd yr oedd yn hoff iawn ohoni; daeth ei ferch Gwenllian yn lleian "
    "yn Sempringham.")

CITES["g07-dwb-owaingoch"] = _dwb(
    "s-OWAI-APG-1260", "OWAIN ap GRUFFYDD, or OWAIN GOCH (fl. 1260), a prince of Gwynedd", "Thomas Jones Pierce", 1959,
    "Eldest son of Gruffudd ap Llywelyn and brother of Llywelyn ap Gruffudd; Henry III secured to him a portion of Snowdonia by "
    "the treaty of Woodstock (1247); deprived by Llywelyn after Bryn Derwin, he spent a long period in confinement until he was "
    "released after 1277 and made lord over part of Llŷn.",
    "Mab hynaf Gruffudd ap Llywelyn a brawd Llywelyn ap Gruffudd; sicrhaodd Harri III iddo ran o Eryri trwy gytundeb Woodstock "
    "(1247); wedi Bryn Derwin collodd ei diroedd i Lywelyn a bu’n garcharor am gyfnod hir, nes ei ryddhau wedi 1277 a’i wneud yn "
    "arglwydd ar ran o Lŷn.")

CITES["g07-dwb-dafyddg"] = _dwb(
    "s-DAFY-APG-1283", "DAFYDD (DAVID) ap GRUFFYDD (died 1283), prince of Gwynedd", "Thomas Jones Pierce", 1959,
    "In 1255 Dafydd joined Owain against Llywelyn, who defeated them both at Bryn Derwin; he was released from prison the following "
    "year; it was Dafydd who forced Llywelyn’s hand by his attack on Hawarden on Palm Sunday 1282; he “played a prominent and not "
    "unheroic part in the war that followed”, and after Llywelyn’s death held out until the following June, writing letters as "
    "Prince of Wales from his mountain stronghold of Dolbadarn a month before his betrayal; he was tried at Shrewsbury and put to "
    "death on 3 October 1283; his life “reveals a man of exceptional courage and personal attractiveness”.",
    "Yn 1255 ymunodd Dafydd ag Owain yn erbyn Llywelyn, a’u trechodd ill dau ym Mryn Derwin; rhyddhawyd ef o’r carchar y flwyddyn "
    "ddilynol; Dafydd a orfododd law Llywelyn trwy ymosod ar Benarlâg ar Sul y Blodau 1282; chwaraeodd ran amlwg a dewr yn y rhyfel "
    "a ddilynodd, ac wedi marw Llywelyn daliodd ati hyd y Mehefin canlynol, gan ysgrifennu llythyrau fel Tywysog Cymru o’i gadarnle "
    "mynyddig yn Nolbadarn fis cyn ei fradychu; profwyd ef yn Amwythig a’i ddienyddio ar 3 Hydref 1283; dengys ei fywyd ŵr o "
    "ddewrder eithriadol a swyn personol.")

CITES["g07-coflein-bryn"] = _coflein(
    402322, "Bryn Derwin, site of Battle",
    "Bryn Derwin was “a battle for the unity and independence of Gwynedd”; the Red Book of Hergest Brut for 1255 tells how Llywelyn "
    "and his men, trusting in God, awaited unafraid the coming of his brothers Owain Goch and Dafydd with a mighty host, and “before "
    "the end of one hour Owain Goch was captured and Dafydd fled”, and Llywelyn took their territory without opposition; the "
    "Breviate Chronicle and the Peniarth 20 Brut say that Dafydd was captured; a praise poem by Llygad Gŵr places the fight on the "
    "borders of Arfon and Eifionydd, by Drws Daufynydd, near the modern Bwlch Derwyn.",
    "Brwydr dros undod ac annibyniaeth Gwynedd oedd Bryn Derwin; yn ôl Brut Llyfr Coch Hergest dan 1255 arhosodd Llywelyn a’i wŷr, "
    "gan ymddiried yn Nuw, yn ddi-ofn am ddyfodiad ei frodyr Owain Goch a Dafydd â llu mawr, a chyn pen un awr daliwyd Owain Goch "
    "a ffodd Dafydd, a chymerodd Llywelyn eu tiroedd heb wrthwynebiad; dywed y Breviate Chronicle a Brut Peniarth 20 i Ddafydd gael "
    "ei ddal; mae awdl gan Lygad Gŵr yn gosod yr ymladd yng nghymysg Arfon ac Eifionydd, ger Drws Daufynydd, yn agos i Fwlch "
    "Derwyn heddiw.",
    url="https://coflein.gov.uk/en/site/402322")

CITES["g07-coflein-llathen"] = _coflein(
    403587, "Coed Llathen, Alleged site of Battle, Llangathen",
    "Coed Llathen and the related battle of Cymerau took place on 2 June 1257 and “marked a significant phase in the extension of "
    "the reach and power of Llywelyn ap Gruffudd (d. 1282) as Prince of Wales”; an English-led force of knights and Welsh infantry "
    "from the Marcher lordships was defeated by forces led by members of the royal line of Deheubarth; the Breviate Chronicle says "
    "that at Coed Llathen the English lost all their victuals, packhorses and palfreys, “and the Welsh on account of this were "
    "gladdened”; the site lies some 3 miles west of Llandeilo.",
    "Bu brwydr Coed Llathen a brwydr gysylltiedig Cymerau ar 2 Mehefin 1257, a nododd gam pwysig yn ymestyn cyrhaeddiad a grym "
    "Llywelyn ap Gruffudd fel Tywysog Cymru; trechwyd llu o farchogion dan arweiniad Saeson, a gwŷr traed o Gymry o arglwyddiaethau’r "
    "Mers, gan luoedd dan arweiniad aelodau o linach frenhinol Deheubarth; yn ôl y Breviate Chronicle collodd y Saeson eu holl "
    "fwyd, eu pynfeirch a’u palffreiod yng Nghoed Llathen, a llawenhaodd y Cymry o’r herwydd; mae’r safle tua 3 milltir i’r gorllewin o "
    "Landeilo.",
    url="https://coflein.gov.uk/en/site/403587")

CITES["g07-coflein-irfon"] = _coflein(
    403411, "Irfon Bridge; Pont Irfon; Battle of Orewin Bridge, Builth Wells",
    "A decisive engagement: at its end Llywelyn was dead, “and with it the possibility, at that date, of an independent Wales”; in "
    "November 1282 Llywelyn led his army out of Snowdonia to Builth; the Peniarth 20 Brut says he gained possession as far as "
    "Llanganten and sent his men and his steward to receive the homage of the men of Brycheiniog, so that he was left with but a "
    "few men; Roger Mortimer and Gruffudd ap Gwenwynwyn with the king’s host came upon them without warning, and Llywelyn and his "
    "foremost men were slain on Friday 11 December; a monument at Cilmeri traditionally marks the place of his death.",
    "Brwydr dyngedfennol: ar ei diwedd roedd Llywelyn yn farw, a chyda hynny’r posibilrwydd, bryd hynny, o Gymru annibynnol; ym "
    "mis Tachwedd 1282 arweiniodd Llywelyn ei fyddin o Eryri i Fuellt; yn ôl Brut Peniarth 20 goresgynnodd hyd Langanten ac anfon "
    "ei wŷr a’i ddistain i gymryd gwrogaeth gwŷr Brycheiniog, gan adael ychydig wŷr gydag ef; daeth Roger Mortimer a Gruffudd ap "
    "Gwenwynwyn a llu’r brenin arnynt yn ddirybudd, a lladdwyd Llywelyn a’i brif wŷr ddydd Gwener 11 Rhagfyr; mae cofeb yng "
    "Nghilmeri yn draddodiadol yn nodi man ei farw.",
    url="https://coflein.gov.uk/en/site/403411")

CITES["g07-coflein-moel"] = _coflein(
    404319, "Moel-y-Don: possible site of Battle, Menai Straits, near Llanedwen",
    "(Record in Welsh.) The Bridge of Boats of 6 November 1282 was a pontoon bridge from Anglesey, where Edward I had set up a base, "
    "meant to win a foothold on the mainland for the final conquest of Gwynedd; Edward’s soldiers under Luke de Tany found "
    "themselves stranded on the mainland shore by the turning tide, and were drowned trying to escape or killed by the Welsh; the "
    "Peniarth 20 Brut says the bridge broke under excessive weight and countless English were drowned and others slain; it was "
    "the most substantial defeat the English suffered in Edward’s final war of conquest against Llywelyn ap Gruffudd in 1282; the "
    "traditional name, the battle of Moel y Don, is misleading, and the bridge was probably built further north, nearer Edward’s "
    "base at Llanfaes.",
    "Pont gychod o Ynys Môn, lle roedd Edward I wedi sefydlu canolfan, oedd Pont Gychod 6 Tachwedd 1282, i ennill troedle ar y tir "
    "mawr ar gyfer concwest olaf Gwynedd; canfu milwyr Edward, dan Luke de Tany, eu hunain yn sownd ar draeth y tir mawr wrth i’r "
    "llanw droi, a boddwyd hwy wrth geisio dianc neu eu lladd gan y Cymry; yn ôl Brut Peniarth 20 torrodd y bont dan bwysau "
    "gormodol a boddwyd Saeson dirifedi a lladdwyd eraill; hon oedd y grasfa fwyaf a ddioddefodd y Saeson yn rhyfel olaf Edward "
    "yn erbyn Llywelyn ap Gruffudd yn 1282; mae’r enw traddodiadol, Brwydr Moel y Don, yn gamarweiniol, ac mae’n debyg i’r bont "
    "gael ei chodi ymhellach i’r gogledd, yn nes at ganolfan Edward yn Llanfaes.",
    url="https://coflein.gov.uk/en/site/404319")

CITES["g07-brut-1255"] = _brut(
    "year 1254 (= 1255)",
    "“By the instigation of the devil a great dissension was engendered between the sons of Gruffudd, son of Llywelyn, namely, Owain "
    "the Red and David, on the one side, and Llywelyn on the other side”; Llywelyn and his men “awaited, without fear, confiding in "
    "God, at Bryn Derwin, the cruel coming of his brothers”, and “before the end of one hour, Owain the Red was taken, and David "
    "fled”; Owain was imprisoned, and Llywelyn took possession of the territory of Owain and David “without any opposition”.",
    "Trwy annog y diafol magwyd terfysg mawr rhwng meibion Gruffudd ap Llywelyn, sef Owain Goch a Dafydd o’r naill du, a Llywelyn "
    "o’r tu arall; arhosodd Llywelyn a’i wŷr yn ddi-ofn, gan ymddiried yn Nuw, ym Mryn Derwin am ddyfodiad creulon ei frodyr, a chyn "
    "pen un awr daliwyd Owain Goch a ffodd Dafydd; carcharwyd Owain, a goresgynnodd Llywelyn diroedd Owain a Dafydd heb wrthwynebiad.")

CITES["g07-brut-1257"] = _brut(
    "year 1256 (= 1257)",
    "Rhys the Little, son of Rhys Mechyll, gathered aid from the barons and knights of England and came to Carmarthen, and in Whitsun "
    "week went to Dinefwr; when he had entered the castle the garrison seized him, and they “took the barons and the noble knights, and slew upwards of two thousand of the army”; "
    "then the princes marched to Dyfed and destroyed the castles of Aber Torran, Llansteffan, Arberth and Maenclochog.",
    "Casglodd Rhys Fychan fab Rhys Mechyll gymorth gan farwniaid a marchogion Lloegr a dod i Gaerfyrddin, ac yn wythnos y Sulgwyn "
    "aeth tua Dinefwr; wedi iddo fynd i mewn i’r castell daliodd y gwarchodlu ef, a daliwyd y barwniaid a’r marchogion bonheddig, a lladdwyd dros ddwy fil o’r fyddin; yna aeth y tywysogion "
    "i Ddyfed a dinistrio cestyll Aber Torran, Llansteffan, Arberth a Maenclochog.")

CITES["g07-bbc-gwenllian"] = dict(
    short=("BBC News", "BBC News"), t="Bid to rename peak after princess",
    by=("BBC News, 10 November 2005", "BBC News, 10 Tachwedd 2005"),
    note=("Princess Gwenllian, daughter of Llywelyn ap Gruffudd, was born in 1282 in Abergwyngregyn, near Bangor; her mother died in "
          "childbirth, and six months later her father was killed at Cilmeri near Builth Wells; Edward I had her taken to a convent in "
          "Lincolnshire, where she was kept as a nun for the rest of her life, and she was buried at Sempringham after her death in "
          "1337; the Princess Gwenllian Society asked for Carnedd Uchaf to be renamed Carnedd Gwenllian.",
          "Ganwyd y Dywysoges Gwenllian, merch Llywelyn ap Gruffudd, yn 1282 yn Abergwyngregyn ger Bangor; bu farw ei mam wrth ei geni, "
          "a chwe mis wedyn lladdwyd ei thad yng Nghilmeri ger Llanfair-ym-Muallt; mynnodd Edward I ei chipio i leiandy yn swydd "
          "Lincoln, lle cadwyd hi’n lleian weddill ei hoes, a’i chladdu yn Sempringham wedi iddi farw yn 1337; gofynnodd Cymdeithas y "
          "Dywysoges Gwenllian am ailenwi Carnedd Uchaf yn Garnedd Gwenllian."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/north_west/4422428.stm", lang="en")

CITES["g07-nlw-black"] = dict(
    short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), t="Black Book of Carmarthen",
    by=("National Library of Wales, Digital Mirror (archived copy, 2015)", "Llyfrgell Genedlaethol Cymru, Drych Digidol (copi wedi’i archifo, 2015)"),
    note=("The Black Book of Carmarthen is “so called because of the colour of its binding and its connection with the Priory of St "
          "John the Evangelist and Teulyddog, Carmarthen”, and is thought to be the work of a single scribe writing at different "
          "periods of his life before and about 1250, “one of the earliest surviving manuscripts written solely in the Welsh "
          "language”; it came into the hands of Sir John Price of Brecon (1502?–1555), who found it with the treasurer of St Davids "
          "Cathedral; it was later owned by Robert Vaughan (1592?–1666) at Hengwrt, then passed with the Hengwrt manuscripts to "
          "Peniarth, where Gwenogvryn Evans named it Peniarth MS 1; it is now in the National Library of Wales.",
          "Gelwir Llyfr Du Caerfyrddin felly oherwydd lliw ei rwymiad a’i gysylltiad â Phriordy Ioan Efengylydd a Theulyddog, "
          "Caerfyrddin, a chredir mai gwaith un copïydd ydyw, yn ysgrifennu ar wahanol adegau yn ei fywyd cyn tua 1250 ac oddeutu "
          "hynny, un o’r llawysgrifau cynharaf sydd ar glawr wedi’u hysgrifennu’n gyfan gwbl yn Gymraeg; daeth i ddwylo Syr John Prys "
          "o Aberhonddu (1502?–1555), a’i cafodd gyda thrysorydd Eglwys Gadeiriol Tyddewi; yn ddiweddarach bu’n eiddo i Robert Vaughan "
          "(1592?–1666) yn Hengwrt, ac aeth gyda llawysgrifau Hengwrt i Beniarth, lle’i galwodd Gwenogvryn Evans yn Peniarth MS 1; mae "
          "yn awr yn Llyfrgell Genedlaethol Cymru."),
    url="https://web.archive.org/web/20150723223040/https://www.llgc.org.uk/en/collections/digital-gallery/digitalmirror-manuscripts/the-middle-ages/blackbookofcarmarthen/",
    lang="en")

CITES["g07-bbc-black"] = dict(
    short=("BBC News", "BBC News"), t="Ancient ‘black book’ goes online",
    by=("BBC News, 22 November 2002", "BBC News, 22 Tachwedd 2002"),
    note=("The 750-year-old Black Book of Carmarthen, named after the colour of its binding, has some of the earliest Welsh "
          "literature, with references to King Arthur and Myrddin (Merlin); its verses are thought to be the work of a single scribe "
          "before and about 1250; though written in the 13th century, it has poems on events centuries earlier, battles in the Hen "
          "Ogledd, the Old North, and the drowning of Cantre’r Gwaelod; it was bought for £5,500 by the National Library’s founder "
          "Sir John Williams in 1904.",
          "Mae Llyfr Du Caerfyrddin, 750 oed, a enwyd ar ôl lliw ei rwymiad, yn cynnwys peth o’r llenyddiaeth Gymraeg gynharaf, gyda "
          "sôn am y Brenin Arthur a Myrddin; credir mai gwaith un copïydd cyn tua 1250 yw’r penillion; er ei ysgrifennu yn y 13eg "
          "ganrif, mae ynddo gerddi am ddigwyddiadau ganrifoedd ynghynt, brwydrau’r Hen Ogledd a boddi Cantre’r Gwaelod; fe’i "
          "prynwyd am £5,500 gan sylfaenydd y Llyfrgell Genedlaethol, Syr John Williams, yn 1904."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/2502845.stm", lang="en")

CITES["g07-bbc-aneirin"] = dict(
    short=("BBC News", "BBC News"), t="Historic Book of Aneirin put online by National Library",
    by=("BBC News", "BBC News"),
    note=("The 38-page manuscript is believed to have been written in about 1265, on animal skin, by monks in the last decades of "
          "Welsh independent rule; owned by Cardiff Council and kept at the National Library of Wales, it is “regarded as one of the "
          "most important books in the Welsh language”, and it contains the Gododdin, “one of the oldest Welsh poems ever written”, "
          "elegies for warriors who died in battle at Catraeth (Catterick) around 600; the verses tell how 300 troops from Manaw "
          "Gododdin, near Edinburgh, fought the Saxons at Catterick and “paid for their mead” with their lives.",
          "Credir i’r llawysgrif 38 tudalen gael ei hysgrifennu tua 1265, ar groen anifail, gan fynaich yn negawdau olaf annibyniaeth "
          "Cymru; yn eiddo i Gyngor Caerdydd ac yn cael ei chadw yn y Llyfrgell Genedlaethol, fe’i hystyrir yn un o lyfrau pwysicaf yr "
          "iaith Gymraeg, ac mae’n cynnwys y Gododdin, un o’r cerddi Cymraeg hynaf, marwnadau i ryfelwyr a fu farw ym mrwydr Catraeth "
          "tua 600; mae’r penillion yn adrodd sut yr ymladdodd 300 o filwyr o Fanaw Gododdin, ger Caeredin, yn erbyn y Saeson yng "
          "Nghatraeth, gan dalu am eu medd â’u bywydau."),
    url="https://www.bbc.co.uk/news/uk-wales-mid-wales-25259178", lang="en")

CITES["g07-echard-arthur"] = dict(
    short=("Siân Echard", "Siân Echard"), t="King Arthur in History",
    by=("Siân Echard", "Siân Echard"),
    note=("“The earliest documentary reference to Arthur by name occurs in the Welsh poem Y Gododdin”, which commemorates British "
          "warriors who died at Catraeth; Arthur appears as a comparison for the warrior Gwawrddur, who “fed black ravens on the wall "
          "/ Of the fortress, although he was no Arthur”; the page shows folio 37r of the Book of Aneirin (Cardiff Central Library "
          "MS 2.81), a 13th-century manuscript of a much older poem.",
          "Yn y gerdd Gymraeg Y Gododdin, sy’n coffáu rhyfelwyr y Brythoniaid a fu farw yng Nghatraeth, y ceir y sôn dogfennol "
          "cynharaf am Arthur wrth ei enw; daw Arthur fel cymhariaeth i’r rhyfelwr Gwawrddur, a borthai frain duon ar fur y gaer, er "
          "nad oedd ef yn Arthur; dengys y dudalen ffolio 37r o Lyfr Aneirin (Llyfrgell Ganolog Caerdydd MS 2.81), llawysgrif o’r 13eg "
          "ganrif o gerdd lawer hŷn."),
    url="https://sianechard.ca/web-pages/king-arthur-in-history/", lang="en")

CITES["g07-brut-1171"] = _brut(
    "years 1171–1172",
    "The lord Rhys “entered into friendship with the king, by promising him three hundred horses, and four thousand oxen, with "
    "twenty-four hostages”; in Pembroke the king “gave to the lord Rhys Ceredigion and the Vale of Tywi, and Ystlwyv and Euelvre”; "
    "that summer Rhys “built the castle of Aberteivi, with stone and mortar”; in 1172 the king met Rhys at Talacharn, and before "
    "going to France appointed “the lord Rhys to be justice over the whole of South Wales”.",
    "Gwnaeth yr Arglwydd Rhys gyfeillgarwch â’r brenin, gan addo iddo dri chant o feirch, pedair mil o ychen a phedwar ar hugain o "
    "wystlon; ym Mhenfro rhoddodd y brenin i’r Arglwydd Rhys Geredigion ac Ystrad Tywi, Ystlwyf ac Efelffre; yr haf hwnnw "
    "adeiladodd Rhys gastell Aberteifi â charreg a morter; yn 1172 cyfarfu’r brenin â Rhys yn Nhalacharn, a chyn mynd i Ffrainc "
    "gosododd yr Arglwydd Rhys yn ustus ar holl Ddeheudir Cymru.")

CITES["g07-brut-1176"] = _brut(
    "year 1176",
    "“The lord Rhys held a grand festival at the castle of Aberteivi, wherein he appointed two sorts of contention; one between the "
    "bards and poets, and the other between the harpers, fiddlers, pipers, and various performers of instrumental music; and he "
    "assigned two chairs for the victors”; a young man of his own court, son to Cibon the fiddler, won in instrumental song, and the "
    "men of Gwynedd in vocal song; the festival “was proclaimed a year before it was held, throughout Wales and England and Prydyn "
    "and Ireland, and many other countries”.",
    "Cynhaliodd yr Arglwydd Rhys ŵyl fawr yng nghastell Aberteifi, a gosod dau fath o ymryson, un rhwng y beirdd a’r prydyddion, a’r "
    "llall rhwng telynorion, crythorion, pibyddion a cherddorion eraill, a gosod dwy gadair i’r buddugwyr; gŵr ifanc o’i lys ei hun, "
    "mab i Gibon y crythor, a enillodd mewn cerdd dant, a gwŷr Gwynedd mewn cerdd dafod; cyhoeddwyd yr ŵyl flwyddyn cyn ei "
    "chynnal drwy Gymru a Lloegr a Phrydyn ac Iwerddon a llawer gwlad arall.")

CITES["g07-bbc-1176"] = dict(
    short=("BBC Wales", "BBC Cymru"), t="The first eisteddfod – Christmas 1176",
    by=("Phil Carradice, BBC Wales history blog, 22 December 2010 (archived copy)",
        "Phil Carradice, blog hanes BBC Cymru, 22 Rhagfyr 2010 (copi wedi’i archifo)"),
    note=("“The very first eisteddfod took place over the Christmas period of 1176”, a bardic tournament held by the Lord Rhys in "
          "Cardigan Castle; the word eisteddfod was not used for it and did not come into common use until the 15th century; it was "
          "announced a year in advance, and two bardic chairs were awarded: “A bard from Gwynedd in North Wales won the poetry chair "
          "while the son of Eilon the Crythwr, from Rhys’ own court, claimed the prize for music”.",
          "Cynhaliwyd yr eisteddfod gyntaf un dros gyfnod y Nadolig 1176, twrnamaint beirdd gan yr Arglwydd Rhys yng Nghastell "
          "Aberteifi; ni ddefnyddiwyd y gair eisteddfod amdani, ac ni ddaeth i arfer cyffredin tan y 15fed ganrif; fe’i cyhoeddwyd "
          "flwyddyn ymlaen llaw, a dyfarnwyd dwy gadair: enillodd bardd o Wynedd gadair y farddoniaeth, a mab Eilon y Crythwr, o lys "
          "Rhys ei hun, wobr y gerdd."),
    url="https://web.archive.org/web/20190207034355/http://www.bbc.co.uk/blogs/wales/entries/a1b7c602-5c9b-3bc1-ba13-fd64dc068ffc",
    lang="en")

CITES["g07-bbc-chair"] = dict(
    short=("BBC News", "BBC News"), t="Long history of Eisteddfod chair",
    by=("BBC News, 16 October 2009", "BBC News, 16 Hydref 2009"),
    note=("The Chronicle of the Princes recorded that chairs were awarded to the winners of bardic and musical competitions at "
          "Cardigan Castle by Rhys ap Gruffydd of Dinefwr in 1176; “The word eisteddfod is derived from the Welsh word eistedd, "
          "meaning to sit, while bod means to be”; the furniture historian Richard Bebb found that the awarding of a chair was "
          "unique to Wales.",
          "Cofnododd Brut y Tywysogion i Rys ap Gruffudd o Ddinefwr ddyfarnu cadeiriau i fuddugwyr ymrysonau barddol a cherddorol yng "
          "Nghastell Aberteifi yn 1176; daw’r gair eisteddfod o eistedd a bod; yn ôl yr hanesydd dodrefn Richard Bebb, roedd dyfarnu "
          "cadair yn unigryw i Gymru."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/south_west/8309660.stm", lang="en")

CITES["g07-lloyd-urban"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, Hanes Cymru"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 449–451",
    by=("J. E. Lloyd, Longmans, 1911 (2nd edition 1912)", "J. E. Lloyd, Longmans, 1911 (ail argraffiad 1912)"),
    note=("Urban, Archdeacon of Llandaff, was consecrated bishop at Canterbury on 11 August 1107; he began rebuilding his little "
          "cathedral in 1120; he was “a doughty combatant on behalf of the rights of his see”, and “the struggle with the bishops of "
          "St. David’s and Hereford, which involved the question of the limits of their dioceses, he carried on till the day of his "
          "death”, taking the case in person to Rome in 1128 and 1129, and dying at Pisa in the autumn of 1133 on his third journey.",
          "Cysegrwyd Urban, archddiacon Llandaf, yn esgob yng Nghaergaint ar 11 Awst 1107; dechreuodd ailadeiladu ei eglwys gadeiriol "
          "fechan yn 1120; roedd yn ymladdwr glew dros hawliau ei esgobaeth, a pharhaodd y frwydr ag esgobion Tyddewi a Henffordd ynghylch "
          "terfynau eu hesgobaethau hyd ddydd ei farw, gan fynd â’r achos ei hun i Rufain yn 1128 ac 1129, a marw yn Pisa yn hydref 1133 "
          "ar ei drydedd daith."),
    url="https://archive.org/details/historyofwalesfr02lloyuoft", lang="en")

CITES["g07-evans-llandav"] = dict(
    short=("Evans and Rhys, Book of Llan Dâv", "Evans a Rhys, Llyfr Llandaf"),
    t="The Text of the Book of Llan Dâv, Preface, pp. xv, xix–xxii",
    by=("J. Gwenogvryn Evans with John Rhys (eds.), Oxford, 1893", "J. Gwenogvryn Evans gyda John Rhys (gol.), Rhydychen, 1893"),
    note=("Robert Vaughan wrote in 1656 that the book “contayneth many ancient charters and donations of lands bestowed upon the see "
          "and the bishops thereof, whose meares and bounds are therein written in the ancient British tongue”; Evans held that "
          "Urban, “who spent his episcopal days in contending with his brother bishops of Hereford and St. David’s, and in travelling "
          "repeatedly to Rome”, would naturally “hunt up and collect old charters on which to rest his case”; the book holds the "
          "lives of Dubricius, Teilo and Oudoceus, and “no one who has any knowledge of Old Welsh will for a moment believe that "
          "Geoffrey or any of his contemporaries could have written the Welsh of Teilo’s Privilegium, or of the boundaries”.",
          "Ysgrifennodd Robert Vaughan yn 1656 fod y llyfr yn cynnwys llawer o hen siarteri a rhoddion tir i’r esgobaeth a’i hesgobion, "
          "a’u terfynau wedi’u hysgrifennu yn yr hen iaith Frythoneg; barnai Evans mai naturiol oedd i Urban, a dreuliodd ei "
          "esgobaeth yn ymryson ag esgobion Henffordd a Thyddewi ac yn teithio dro ar ôl tro i Rufain, gasglu hen siarteri i seilio’i "
          "achos arnynt; mae’r llyfr yn cynnwys bucheddau Dyfrig, Teilo ac Euddogwy, ac ni allai neb a ŵyr am yr Hen Gymraeg gredu i "
          "Sieffre nac un o’i gyfoeswyr ysgrifennu Cymraeg Braint Teilo na’r terfynau."),
    url="https://archive.org/details/cu31924028051559", lang="en")

CITES["g07-iwa-constitution"] = dict(
    short=("Institute of Welsh Affairs", "Sefydliad Materion Cymreig"), t="Our evolving constitution",
    by=("John Osmond, Institute of Welsh Affairs, Agenda, February 2010",
        "John Osmond, Sefydliad Materion Cymreig, Agenda, Chwefror 2010"),
    note=("The Presiding Officer, Lord Dafydd Elis-Thomas, said the first Welsh constitution came into force on 3 March 1284: the "
          "Statutum Walliae, a charter proclaimed by Edward I after the death of Llywelyn ap Gruffydd at Cilmeri on 11 December 1282, "
          "which “imposed a unified system of governance”; the Laws in Wales Act 1535 “abolished what remained of the distinctive "
          "Welsh legal system”, and the Laws in Wales Act 1542 tidied up the system it set up.",
          "Dywedodd y Llywydd, yr Arglwydd Dafydd Elis-Thomas, i gyfansoddiad cyntaf Cymru ddod i rym ar 3 Mawrth 1284: y Statutum "
          "Walliae, siarter a gyhoeddwyd gan Edward I wedi marw Llywelyn ap Gruffudd yng Nghilmeri ar 11 Rhagfyr 1282, a osododd "
          "drefn lywodraethu unedig; diddymodd Deddf Cyfreithiau yng Nghymru 1536 yr hyn a oedd yn weddill o gyfundrefn gyfreithiol "
          "arbennig Cymru, a thacluswyd y drefn honno gan Ddeddf 1543."),
    url="https://www.iwa.wales/agenda/2010/02/our-evolving-constitution/", lang="en")

CITES["g07-dwb-gerald"] = _dwb(
    "s-GIRA-CAM-1146", "GIRALDUS CAMBRENSIS (‘Gerald of Wales’, Gerald de Barri) (1146? – 1223), archdeacon of Brecon and mediaeval Latin writer",
    "Thomas Jones", 1959,
    "Born between 1145 and 1147 at Manorbier, Pembrokeshire, youngest son of William de Barri and Angharad, daughter of Gerald de "
    "Windsor and Nest, daughter of Rhys ap Tewdwr; in 1185, because of his relationship to the conquerors of Ireland, his mother’s brothers and half-brothers and his own brothers, he went with Prince John to Ireland and gathered material for his Expugnatio Hibernica; in 1188 he went with Archbishop Baldwin on his tour through Wales to recruit "
    "soldiers for the third crusade, told in his Itinerarium Kambriae, and he finished his Descriptio Kambriae in 1194; he went "
    "three times to Rome to plead for St Davids as a metropolitan see independent of Canterbury.",
    "Ganwyd rhwng 1145 a 1147 ym Maenorbŷr, sir Benfro, yn fab ieuengaf William de Barri ac Angharad, merch Gerallt de Windsor a Nest "
    "ferch Rhys ap Tewdwr; yn 1185, oherwydd ei berthynas â choncwerwyr Iwerddon, brodyr a hanner brodyr ei fam a’i frodyr ei hun, aeth gyda’r Tywysog John i Iwerddon a chasglu deunydd i’w Expugnatio Hibernica; yn 1188 aeth gyda’r Archesgob Baldwin ar ei daith drwy Gymru i godi milwyr i’r drydedd groesgad, a "
    "adroddir yn ei Itinerarium Kambriae, a gorffennodd ei Descriptio Kambriae yn 1194; aeth deirgwaith i Rufain i ddadlau dros "
    "Dyddewi fel archesgobaeth yn annibynnol ar Gaergaint.")

CITES["g07-brut-1168"] = _brut(
    "years 1164–1168",
    "The lord Rhys attacked the walls of Aberteivi and its castle, broke them down and burned them, “and he seized the castle of "
    "Cilgerran, and took Robert, son of Stephen, and imprisoned him”; in 1168 “Robert, son of Stephen, was released from the prison "
    "of the lord Rhys, his friend; and Diermid, son of Murchath, took him with him to Ireland, and they landed at Lough Garmon, where "
    "they gained the castle”.",
    "Ymosododd yr Arglwydd Rhys ar furiau Aberteifi a’i chastell, a’u torri a’u llosgi, a chipiodd gastell Cilgerran a dal Robert fab "
    "Steffan a’i garcharu; yn 1168 rhyddhawyd Robert fab Steffan o garchar yr Arglwydd Rhys, ei gyfaill, ac aeth Diarmait fab "
    "Murchath ag ef i Iwerddon, a glanio yn Loch Garman, lle’r enillasant y castell.")

CITES["g07-brut-1215"] = _brut(
    "year 1215",
    "King John would not keep the old law and good customs, and “all the good men of England, and all the princes of Wales combined "
    "together against the king, so that none of them without the others would enter into peace or agreement or truce with the king”, "
    "until he restored to the churches their laws and privileges, and to the good men of England and Wales their lands and castles; "
    "the North men took London, and Llywelyn son of Iorwerth, with the Welsh, invested Shrewsbury, and the town and castle were "
    "delivered up to him without opposition.",
    "Ni fynnai’r brenin John gadw’r hen gyfraith a’r arferion da, ac unodd holl wŷr da Lloegr a holl dywysogion Cymru yn erbyn y "
    "brenin, fel na wnâi neb ohonynt heddwch na chytundeb na chadoediad ag ef heb y lleill, nes iddo adfer i’r eglwysi eu cyfreithiau "
    "a’u breintiau, ac i wŷr da Lloegr a Chymru eu tiroedd a’u cestyll; cipiodd gwŷr y Gogledd Lundain, a gwarchaeodd Llywelyn ab "
    "Iorwerth a’r Cymry ar Amwythig, a rhoddwyd y dref a’r castell iddo heb wrthwynebiad.")

_LLOYD2 = dict(short=("Lloyd, History of Wales", "Lloyd, Hanes Cymru"),
               by=("J. E. Lloyd, Longmans, 1911 (2nd edition 1912); passages found with the Internet Archive’s search inside the book",
                   "J. E. Lloyd, Longmans, 1911 (ail argraffiad 1912); darnau a gafwyd drwy chwilio’r llyfr ar yr Internet Archive"),
               url="https://archive.org/details/historyofwalesfr02lloyuoft", lang="en")

CITES["g07-lloyd-montgomery"] = dict(_LLOYD2,
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 739–741 (the Treaty of Montgomery)",
    note=("In the autumn of 1267 Henry III and the legate Ottobon agreed on 25 September to terms which met Llywelyn’s wishes, and "
          "on the 29th “the prince of Wales did homage and swore fealty at Rhyd Chwima, the ford of Montgomery”; “The Treaty of "
          "Montgomery was a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims”; “Since the "
          "coming of the Normans no Welsh prince had attained to such a height of authority and landed influence”: he held a "
          "position along the southern march “from Kerry to Crickhowel”, and the Middle Country between the Conwy and the Dee.",
          "Yn hydref 1267 cytunodd Harri III a’r legad Ottobon ar 25 Medi i delerau a fodlonai Lywelyn, ac ar y 29ain gwnaeth "
          "tywysog Cymru wrogaeth a thyngu llw ffyddlondeb yn Rhyd Chwima, rhyd Trefaldwyn; roedd Cytundeb Trefaldwyn yn fuddugoliaeth "
          "nodedig i Lywelyn, mor llwyr y cydnabu ei hawliau; er dyfodiad y Normaniaid ni chododd yr un tywysog Cymreig i’r fath "
          "uchder o awdurdod a thiroedd: daliai safle ar hyd y gororau deheuol o Geri i Grucywel, a’r Berfeddwlad rhwng Conwy a "
          "Dyfrdwy."))

CITES["g07-lloyd-titles"] = dict(_LLOYD2,
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (the titles of the two Llywelyns)",
    note=("Llywelyn ab Iorwerth’s authority stretched “from Cardigan to Mold and from Builth to Anglesey”, yet he “never claimed "
          "the title of prince of Wales”: he was “princeps Norwalliae” until the spring of 1230, "
          "when he began to style himself “prince of Aberffraw and lord of Snowdon”, to stress his primacy in Wales; for Llywelyn "
          "ap Gruffudd that style “was not sufficiently clear cut for his ends; he desired a title which would justify the furthest "
          "stretch of his ambition”; by 1258–9 he had proved “his claim to have established that entirely new thing — a veritable "
          "principality of all Wales”.",
          "Ymestynnai awdurdod Llywelyn ab Iorwerth o Aberteifi i’r Wyddgrug ac o Fuellt i Fôn, ac eto ni hawliodd erioed y "
          "teitl tywysog Cymru: ‘princeps Norwalliae’ ydoedd hyd wanwyn 1230, pan "
          "ddechreuodd alw’i hun yn ‘dywysog Aberffraw ac arglwydd Eryri’, i bwysleisio’i flaenoriaeth yng Nghymru; i Lywelyn ap "
          "Gruffudd nid oedd y teitl hwnnw’n ddigon clir: mynnai deitl a gyfiawnhâi bellafoedd ei uchelgais; erbyn 1258–9 roedd wedi "
          "profi iddo sefydlu peth cwbl newydd, tywysogaeth wirioneddol ar Gymru gyfan."))

CITES["g07-lloyd-1215"] = dict(_LLOYD2,
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (King John and the Welsh, 1214–15)",
    note=("“The defeat of the coalition he had formed against Philip Augustus of France at the battle of Bouvines on 27th July, "
          "1214, was a blow from which he never recovered”; on his return a large section of the baronage was in open opposition, "
          "and John “began to angle for the support of the Welsh”, sending men in March 1215 to treat with Llywelyn, Maelgwn, "
          "Gwenwynwyn and Madog ap Gruffudd on the border.",
          "Roedd trechu’r gynghrair a ffurfiodd John yn erbyn Philip Augustus o Ffrainc ym mrwydr Bouvines ar 27 Gorffennaf 1214 yn "
          "ergyd na ddaeth byth drosti; pan ddychwelodd roedd rhan fawr o’r barwniaid yn ei erbyn yn agored, a dechreuodd John geisio "
          "cefnogaeth y Cymry, gan anfon gwŷr ym Mawrth 1215 i drafod â Llywelyn, Maelgwn, Gwenwynwyn a Madog ap Gruffudd ar y ffin."))

CITES["g07-lloyd-1277"] = dict(_LLOYD2,
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (the war of 1277 and the marriage of 1278)",
    note=("In the summer of 1277 Edward moved on Snowdonia by the coast road from Chester, building strongholds at Flint and "
          "Rhuddlan, while “a fleet from the Cinque Ports beset Anglesey and … by burning the harvest of that fruitful isle, "
          "threatened him with famine”; on 7 November 1277 Llywelyn agreed to the king’s terms; by the Treaty of Conway he was "
          "confined to Gwynedd above Conwy and was forced to release Owain; on 13 October 1278 the marriage of the prince of Wales "
          "and Eleanor took place in Worcester Cathedral, “in the presence of the king and the queen and a brilliant assemblage of "
          "English magnates”, and the Annals of Osney say that Llywelyn won, “with a heart that leapt for joy, his beloved spouse”.",
          "Yn haf 1277 symudodd Edward ar Eryri ar hyd ffordd yr arfordir o Gaer, gan godi amddiffynfeydd yn y Fflint a Rhuddlan, "
          "tra amgylchynodd llynges o’r Cinque Ports Fôn a llosgi cynhaeaf yr ynys ffrwythlon honno, gan fygwth Llywelyn â newyn; ar "
          "7 Tachwedd 1277 cytunodd Llywelyn i delerau’r brenin; trwy Gytundeb Conwy cyfyngwyd ef i Wynedd uwch Conwy a gorfodwyd ef i "
          "ryddhau Owain; ar 13 Hydref 1278 priodwyd tywysog Cymru ac Elinor yn Eglwys Gadeiriol Caerwrangon, yng ngŵydd y brenin a’r "
          "frenhines a chwmni disglair o fawrion Lloegr, ac yn ôl Annales Osney enillodd Llywelyn, â chalon a lamai o lawenydd, ei "
          "annwyl briod."))

CITES["g07-barbier"] = dict(
    short=("Barbier, The Age of Owain Gwynedd", "Barbier, The Age of Owain Gwynedd"),
    t="The Age of Owain Gwynedd: an attempt at a connected account of the history of Wales from December 1135 to November 1170, pp. 100–103",
    by=("Paul Barbier fils, Professor of Romance Philology, University of Leeds; on the Internet Archive",
        "Paul Barbier fils, Athro Ieitheg Romawns, Prifysgol Leeds; ar yr Internet Archive"),
    note=("Fearing a renewal of war with Henry II after 1165, Owain “turned to Louis VII of France for help”: “A Welsh monk was "
          "twice sent over with letters to France, in which Owain acknowledged himself Louis’ vassal, informed him of his own success "
          "in war, begged the favour of his alliance, and promised to harass Henry in England if the French king would do so in "
          "Normandy”; Becket in his letters calls him “Rex Walliae, princeps Wallensium”, and Owain in a letter to Becket calls "
          "himself “Walliarum rex”; Gerald calls him “princeps Norwalliae”; the next generation called him the Great (Gerald: "
          "“Oenus magnus”).",
          "Gan ofni rhyfel newydd â Harri II wedi 1165, trodd Owain at Louis VII o Ffrainc am help: anfonwyd mynach o Gymro ddwywaith "
          "â llythyrau i Ffrainc, lle cydnabu Owain ei hun yn ŵr i Louis, adrodd ei lwyddiant mewn rhyfel, erfyn ei gynghrair, ac "
          "addo poeni Harri yn Lloegr pe gwnâi brenin Ffrainc hynny yn Normandi; yn ei lythyrau geilw Becket ef yn ‘Rex Walliae, "
          "princeps Wallensium’, a geilw Owain ei hun yn ‘Walliarum rex’ mewn llythyr at Becket; geilw Gerallt ef yn ‘princeps "
          "Norwalliae’; galwodd y genhedlaeth nesaf ef yn Fawr (Gerallt: ‘Oenus magnus’)."),
    url="https://archive.org/details/ageofowaingwyned00barbuoft", lang="en")

CITES["g07-dwb-hywel"] = _dwb(
    "s-HYWE-DDA-0950", "HYWEL DDA (Hywel the Good) (died 950), king and legislator", "Stephen Joseph Williams", 1959,
    "We do not rightly know what the book of law made at the White House contained; in the 19th century Aneurin Owen found that the "
    "earliest manuscripts fall into three distinct ‘codes’, which grew apart between the 10th and 12th centuries; the ‘Code of "
    "Dyfed’, the Book of Blegywryd, is held to keep the original most accurately; Hywel’s law was, more than anything else, "
    "responsible for the sense of national unity among the medieval Welsh.",
    "Ni wyddom yn iawn beth oedd yn llyfr y gyfraith a luniwyd yn y Tŷ Gwyn; yn y 19eg ganrif canfu Aneurin Owen fod y llawysgrifau "
    "cynharaf yn rhannu’n dri ‘dull’ gwahanol, a dyfodd ar wahân rhwng y 10fed a’r 12fed ganrif; credir mai ‘Dull Dyfed’, Llyfr "
    "Blegywryd, a gadwodd y gwreiddiol gywiraf; cyfraith Hywel, yn fwy na dim, a fagodd ymdeimlad o undod cenedlaethol ymhlith "
    "Cymry’r Oesoedd Canol.")

CITES["g07-gov-850"] = dict(
    short=("Welsh Government", "Llywodraeth Cymru"), t="Celebrating 850 years of the Eisteddfod and inspiring new audiences",
    by=("Welsh Government, GOV.WALES, 2026", "Llywodraeth Cymru, LLYW.CYMRU, 2026"),
    note=("The first recorded Eisteddfod was hosted by Lord Rhys ap Gruffudd at Cardigan Castle in 1176; the 2026 Eisteddfod y "
          "Garreg Las at Llantood was less than four miles from the site of the 1176 gathering, and a pilgrimage led by a giant "
          "puppet of Lord Rhys went from St Davids to Cardigan Castle; Eisteddfod week was 1 to 8 August.",
          "Yr Arglwydd Rhys ap Gruffudd a gynhaliodd yr Eisteddfod gyntaf a gofnodwyd, yng Nghastell Aberteifi yn 1176; roedd "
          "Eisteddfod y Garreg Las 2026 yn Llantwd lai na phedair milltir o safle cynulliad 1176, ac aeth pererindod dan arweiniad "
          "pyped anferth o’r Arglwydd Rhys o Dyddewi i Gastell Aberteifi; wythnos yr Eisteddfod oedd 1 i 8 Awst."),
    url="https://www.gov.wales/celebrating-850-years-eisteddfod-and-inspiring-new-audiences", lang="en")

CITES["g07-lottery-puppet"] = dict(
    short=("National Lottery Good Causes", "Achosion Da y Loteri Genedlaethol"),
    t="Giant Lord Rhys Puppet parades to The National Lottery stand at the Eisteddfod",
    by=("National Lottery Good Causes, August 2026", "Achosion Da y Loteri Genedlaethol, Awst 2026"),
    note=("“On Christmas Day 1176, Lord Rhys ap Gruffudd summoned the poets and musicians of Wales and beyond to his castle in "
          "Cardigan. A year’s notice was given”; it is the first recorded event of its kind; for the 850th anniversary Small World "
          "Theatre built a five-metre puppet of Rhys in Cardigan, which walked from his grave at St Davids through Pembrokeshire, "
          "Carmarthenshire and Ceredigion to Cardigan Castle, and took its final walk across the Eisteddfod Maes in Llantwd.",
          "Ar ddydd Nadolig 1176 galwodd yr Arglwydd Rhys ap Gruffudd feirdd a cherddorion Cymru a thu hwnt i’w gastell yn "
          "Aberteifi, wedi rhoi blwyddyn o rybudd; dyma’r digwyddiad cyntaf o’i fath a gofnodwyd; i nodi 850 mlynedd adeiladodd Theatr "
          "Byd Bach byped pum metr o Rys yn Aberteifi, a gerddodd o’i fedd yn Nhyddewi drwy sir Benfro, sir Gaerfyrddin a Cheredigion "
          "i Gastell Aberteifi, a cherdded am y tro olaf ar draws Maes yr Eisteddfod yn Llantwd."),
    url="https://www.lotterygoodcauses.org.uk/news/giant-lord-rhys-puppet-parades-to-the-national-lottery-stand-at-the-eisteddfod",
    lang="en")

CITES["g07-lloyd-owain"] = dict(_LLOYD2,
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (Owain Gwynedd and the princes after him)",
    note=("“A prince arose who was able to give them wise and enlightened guidance”: “Owain Gwynedd was the first of a succession "
          "of such leaders; his work was carried on, almost without a break, by Rhys ap Gruffydd, Llywelyn ab Iorwerth, and Llywelyn "
          "ap Gruffydd, to the latest years of Welsh independence — it was, in fact, under him that the Welsh nation attained the "
          "full measure of national consciousness which enabled it for a century and a half successfully to resist absorption in "
          "the English realm.”",
          "Cododd tywysog a allai roi arweiniad doeth a goleuedig i’r Cymry: Owain Gwynedd oedd y cyntaf mewn olyniaeth o "
          "arweinwyr o’r fath, a pharhawyd ei waith, bron yn ddi-dor, gan Rys ap Gruffudd, Llywelyn ab Iorwerth a Llywelyn ap "
          "Gruffudd hyd flynyddoedd olaf annibyniaeth Cymru; yn wir, dano ef y cyrhaeddodd cenedl y Cymry’r ymwybyddiaeth "
          "genedlaethol lawn a’i galluogodd am ganrif a hanner i wrthsefyll cael ei llyncu i deyrnas Lloegr."))
