"""Five-minute top-ups, batch b13a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SL = ("Lewis (1849)", "Lewis (1849)")
_DWB = ("DWB", "Y Bywgraffiadur")
_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (1911)",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (1911)")
_LL2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LBS = ("S. Baring-Gould and John Fisher, The Lives of the British Saints, vol. II (Cymmrodorion, 1908), Internet Archive",
        "S. Baring-Gould a John Fisher, The Lives of the British Saints, cyf. II (Cymmrodorion, 1908), Internet Archive")
_LBS2 = "https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt"
_GUEST = ("Lady Charlotte Guest (trans.), The Mabinogion (Everyman edition, 1902), Internet Archive",
          "Yr Arglwyddes Charlotte Guest (cyf.), The Mabinogion (argraffiad Everyman, 1902), Internet Archive")
_GURL = "https://archive.org/details/TheMabinogionGuest1902"


def _dwb(key, t, author, note_en, note_cy, slug):
    _c(key, _DWB, t, ("Dictionary of Welsh Biography, " + author, "Y Bywgraffiadur Cymreig, " + author),
       (note_en, note_cy), "https://biography.wales/article/" + slug)


# ---------- Trehafod ----------
_c("f13a-lewis-llanwonno", _SL, "Llanwonno (Llan-Wynno)", _LEWIS,
   ("A parish in the union of Merthyr Tydfil, nearly equally divided between mountain and valley, taking in part of "
    "Cwm Clydach, Cwm Rhondda and Cwm Cynon, with 1,614 people; up Cwm Rhondda ran a tramroad to the collieries worked "
    "there, now a branch of the Taff Vale Railway, opened through the parish in 1841; the people grew from 1,094 in "
    "1831 to 1,614 in 1841, put down to the opening of two new collieries; the church of St Gwynno stood on the rocky "
    "side of Cefn Gwyngil, far from any house.",
    "Plwyf yn undeb Merthyr Tudful, wedi’i rannu bron yn gyfartal rhwng mynydd a chwm, yn cynnwys rhan o Gwm Clydach, "
    "Cwm Rhondda a Chwm Cynon, gyda 1,614 o bobl; i fyny Cwm Rhondda rhedai ffordd dram i’r glofeydd a weithid yno, yn "
    "gangen bellach o Reilffordd Dyffryn Taf, a agorwyd drwy’r plwyf yn 1841; tyfodd y bobl o 1,094 yn 1831 i 1,614 yn "
    "1841, oherwydd agor dwy lofa newydd; safai eglwys Sant Gwynno ar ochr greigiog Cefn Gwyngil, ymhell o bob tŷ."),
   _BHO + "pp157-165")
_c("f13a-lewis-ystradyfodwg", _SL, "Ystrad-Dyvodog (Ystrad-Dyfodwg)", _LEWIS,
   ("The scenery is singularly wild and romantic; the mountains rise so steeply that they are called the ‘Alps of "
    "Glamorgan’; through the valley flows the rapid Rhondda, with only a small volume of water, which gives some sport "
    "to the angler; the roads are bad and often keep tourists from these secluded scenes; 1,363 people.",
    "Mae’r golygfeydd yn hynod wyllt a rhamantus; mae’r mynyddoedd yn codi mor serth nes eu galw’n ‘Alpau Morgannwg’; "
    "drwy’r cwm llifa’r Rhondda chwim, heb fawr o ddŵr ynddi, sy’n rhoi peth difyrrwch i’r pysgotwr; mae’r ffyrdd yn "
    "ddrwg ac yn aml yn cadw ymwelwyr rhag y mannau diarffordd hyn; 1,363 o bobl."),
   _BHO + "pp438-446")
_dwb("f13a-dwb-wtlewis", "LEWIS, Sir WILLIAM THOMAS (1837–1914), first Baron Merthyr of Senghenydd, coal magnate",
     "R. T. Jenkins",
     "Born 5 August 1837, son of Thomas William Lewis, engineer to the Plymouth ironworks, Merthyr; at school under "
     "Taliesin Williams, articled to his father at 13; assistant engineer to the Bute estate in 1855 and its mineral "
     "agent in 1864, when he married Anne, daughter of William Rees of the Llety-Shenkin colliery, Aberdare; between 1870 "
     "and 1880 he gained control of the pits later known as Lewis Merthyr in the lower Rhondda, and sank a pit at "
     "Senghenydd in 1895; acting trustee of the Bute estate from 1880, he greatly expanded its Cardiff docks; on many "
     "royal commissions, often a mediator in disputes, active in local government; knighted 1885, baronet 1896, peer "
     "1911; died 27 August 1914.",
     "Ganed 5 Awst 1837, mab Thomas William Lewis, peiriannydd gwaith haearn Plymouth, Merthyr; yn yr ysgol dan Taliesin "
     "Williams, yn brentis i’w dad yn 13 oed; is-beiriannydd ystad Bute yn 1855 a’i hasiant mwynau yn 1864, pan briododd "
     "Anne, merch William Rees o lofa Llety-Shenkin, Aberdâr; rhwng 1870 a 1880 cafodd reolaeth ar y pyllau a elwid yn "
     "ddiweddarach yn Lewis Merthyr yn y Rhondda isaf, a suddodd bwll yn Senghennydd yn 1895; yn ymddiriedolwr ystad Bute "
     "o 1880, ehangodd ei dociau yng Nghaerdydd yn fawr; ar lawer comisiwn brenhinol, yn aml yn gymodwr mewn anghydfod, "
     "yn weithgar mewn llywodraeth leol; urddwyd yn farchog 1885, barwnig 1896, arglwydd 1911; bu farw 27 Awst 1914.",
     "s-LEWI-THO-1837")
_dwb("f13a-dwb-ddavies", "DAVIES, DAVID, Llandinam (1818–1890), industrialist and Member of Parliament",
     "Ivor Bulmer-Thomas",
     "Born at Llandinam 18 December 1818, eldest of nine children; left the village school at 11 to help his father "
     "farm and saw timber; a bridge over the Severn at Llandinam in 1846 set him on a contractor’s career, and he built "
     "railways in the Vale of Clwyd, from Oswestry to Newtown and Machynlleth, Pembroke and Tenby, and Pencader to "
     "Aberystwyth; in 1864 he leased coal in the upper Rhondda and sank the Parc and Maendy pits, the Ocean collieries; "
     "because the Taff Vale railway and the Bute docks could not cope with the Ocean traffic he promoted a new dock at "
     "Barry with a railway from the Rhondda, finished in 1889 after a severe parliamentary fight; one of the first "
     "governors of the University College at Aberystwyth and its treasurer 1875–87; generous to religious and "
     "educational causes; died 20 July 1890.",
     "Ganed yn Llandinam 18 Rhagfyr 1818, yr hynaf o naw plentyn; gadawodd ysgol y pentref yn 11 oed i helpu ei dad i "
     "ffermio a llifio coed; rhoddodd pont dros Hafren yn Llandinam yn 1846 gychwyn i’w yrfa fel contractwr, ac adeiladodd "
     "reilffyrdd yn Nyffryn Clwyd, o Groesoswallt i’r Drenewydd a Machynlleth, Penfro a Dinbych-y-pysgod, a Phencader i "
     "Aberystwyth; yn 1864 cymerodd brydles ar lo yn y Rhondda uchaf a suddo pyllau’r Parc a’r Maendy, glofeydd yr Ocean; "
     "am na allai rheilffordd Dyffryn Taf a dociau Bute ymdopi â thraffig yr Ocean hyrwyddodd ddoc newydd yn y Barri gyda "
     "rheilffordd o’r Rhondda, a orffennwyd yn 1889 wedi brwydr seneddol galed; un o lywodraethwyr cyntaf Coleg y "
     "Brifysgol yn Aberystwyth a’i drysorydd 1875–87; hael at achosion crefyddol ac addysgol; bu farw 20 Gorffennaf 1890.",
     "s-DAVI-DAV-1818")

ADD["town:town-trehafod"] = dict(
    en=[
        "## Before the Pits",
        "The pits that the Heritage Park remembers were sunk in a valley that had been farmland only a lifetime before. "
        "In 1849 Samuel Lewis described the parish of Llanwynno, which took in part of Cwm Rhondda as well as Cwm "
        "Clydach and Cwm Cynon. It was nearly equally divided between mountain and valley, and its church of St Gwynno "
        "stood high on the rocky side of Cefn Gwyngil, far from any house. Up Cwm Rhondda ran a tramroad to the "
        "collieries already worked there, and it had become a branch of the Taff Vale Railway, opened through the parish "
        "in 1841. Between 1831 and 1841 the people of the parish grew from 1,094 to 1,614, and Lewis put the growth down "
        "to the opening of two new collieries.[[cite:f13a-lewis-llanwonno]]",
        "Higher up the valley, in the parish of Ystradyfodwg, Lewis found scenery that was singularly wild and romantic, "
        "with mountains so steep that they were called the ‘Alps of Glamorgan’. Through it ran the Rhondda, a rapid "
        "stream with only a small volume of water, which gave some sport to the angler, and the roads were so bad that "
        "they often kept visitors away.[[cite:f13a-lewis-ystradyfodwg]] Within a generation the deep pits would change "
        "all of this, and two men above all led the change.",
        "## The Man Behind the Name",
        "The first was the man who gave the colliery its name. William Thomas Lewis was born on 5 August 1837, the son "
        "of Thomas William Lewis, engineer to the Plymouth ironworks at Merthyr Tydfil. He went to school under Taliesin "
        "Williams, and at thirteen he was articled to his father. In 1855 he became assistant engineer to the Bute "
        "estate, and in 1864 its mineral agent; that same year he married Anne, daughter of William Rees, owner of the "
        "Llety-Shenkin colliery at Aberdare.[[cite:f13a-dwb-wtlewis]]",
        "Between 1870 and 1880 he gained control of the pits in the lower Rhondda that came to be called Lewis Merthyr, "
        "and in 1895 he sank a pit at Senghenydd. From 1880 he was acting trustee of the Bute estate and greatly "
        "enlarged its docks at Cardiff. He sat on many royal commissions on coal mining, was often called on to settle "
        "disputes, and took part in the local government of his county and of Merthyr Tydfil and Aberdare. He was "
        "knighted in 1885, made a baronet in 1896 and raised to the peerage as Baron Merthyr of Senghenydd in 1911, and "
        "he died on 27 August 1914.[[cite:f13a-dwb-wtlewis]]",
        "## David Davies and the Barry Line",
        "The second was the man whose railway began at Trehafod. David Davies was born at Llandinam in Montgomeryshire "
        "on 18 December 1818, the eldest of nine children, and he left the village school at eleven to help his father "
        "farm and saw timber. A bridge over the Severn at Llandinam set him on the road as a contractor, and he went on "
        "to build railways across Wales, in the Vale of Clwyd, from Oswestry to Newtown and Machynlleth, from Pembroke "
        "to Tenby and from Pencader to Aberystwyth.[[cite:f13a-dwb-ddavies]]",
        "In 1864 he took a lease of coal in the upper Rhondda and sank the Parc and Maendy pits, the first of his Ocean "
        "collieries. When the Taff Vale Railway and the Bute docks at Cardiff could not cope with all the Ocean coal, he "
        "promoted the new dock at Barry with a railway from the Rhondda, and after a hard fight in Parliament the work "
        "was finished in 1889. He was one of the first governors of the University College of Wales at Aberystwyth and "
        "its treasurer from 1875 to 1887, and he gave with a generous hand to religious and educational causes.[[cite:"
        "f13a-dwb-ddavies]] So the coal raised by the miners of the Hafod went down to the sea along a Welsh railway to "
        "a Welsh dock, and the Heritage Park keeps the memory of their work.",
    ],
    cy=[
        "## Cyn y pyllau",
        "Suddwyd y pyllau y mae’r Parc Treftadaeth yn eu cofio mewn cwm a fu’n dir ffermio oes yn unig ynghynt. Yn 1849 "
        "disgrifiodd Samuel Lewis blwyf Llanwynno, a gynhwysai ran o Gwm Rhondda yn ogystal â Chwm Clydach a Chwm Cynon. "
        "Roedd wedi’i rannu bron yn gyfartal rhwng mynydd a chwm, a safai ei eglwys, eglwys Sant Gwynno, yn uchel ar ochr "
        "greigiog Cefn Gwyngil, ymhell o bob tŷ. I fyny Cwm Rhondda rhedai ffordd dram i’r glofeydd a weithid yno eisoes, "
        "ac roedd wedi dod yn gangen o Reilffordd Dyffryn Taf, a agorwyd drwy’r plwyf yn 1841. Rhwng 1831 a 1841 tyfodd "
        "pobl y plwyf o 1,094 i 1,614, a rhoddodd Lewis y twf i lawr i agor dwy lofa newydd.[[cite:f13a-lewis-llanwonno]]",
        "Yn uwch i fyny’r cwm, ym mhlwyf Ystradyfodwg, cafodd Lewis olygfeydd hynod wyllt a rhamantus, gyda mynyddoedd mor "
        "serth nes eu galw’n ‘Alpau Morgannwg’. Drwyddynt rhedai’r Rhondda, nant chwim heb fawr o ddŵr ynddi, a roddai "
        "beth difyrrwch i’r pysgotwr, ac roedd y ffyrdd mor ddrwg nes cadw ymwelwyr draw yn aml.[[cite:"
        "f13a-lewis-ystradyfodwg]] O fewn cenhedlaeth byddai’r pyllau dwfn yn newid hyn i gyd, a dau ddyn yn anad neb a "
        "arweiniodd y newid.",
        "## Y dyn y tu ôl i’r enw",
        "Y cyntaf oedd y dyn a roddodd ei enw i’r lofa. Ganed William Thomas Lewis ar 5 Awst 1837, yn fab i Thomas William "
        "Lewis, peiriannydd gwaith haearn Plymouth ym Merthyr Tudful. Bu yn yr ysgol dan Taliesin Williams, ac yn dair ar "
        "ddeg oed aeth yn brentis i’w dad. Yn 1855 daeth yn is-beiriannydd ystad Bute, ac yn 1864 yn asiant mwynau iddi; "
        "yr un flwyddyn priododd Anne, merch William Rees, perchennog glofa Llety-Shenkin yn Aberdâr.[[cite:"
        "f13a-dwb-wtlewis]]",
        "Rhwng 1870 a 1880 cafodd reolaeth ar y pyllau yn y Rhondda isaf a ddaeth i’w galw’n Lewis Merthyr, ac yn 1895 "
        "suddodd bwll yn Senghennydd. O 1880 ymlaen roedd yn ymddiriedolwr dros dro ystad Bute ac ehangodd ei dociau yng "
        "Nghaerdydd yn fawr. Eisteddodd ar lawer comisiwn brenhinol ar gloddio glo, gelwid arno’n aml i gymodi mewn "
        "anghydfod, a bu’n rhan o lywodraeth leol ei sir a Merthyr Tudful ac Aberdâr. Fe’i hurddwyd yn farchog yn 1885, "
        "yn farwnig yn 1896 ac yn arglwydd, y Barwn Merthyr o Senghennydd, yn 1911, a bu farw ar 27 Awst 1914.[[cite:"
        "f13a-dwb-wtlewis]]",
        "## David Davies a lein y Barri",
        "Yr ail oedd y dyn y dechreuai ei reilffordd yn Nhrehafod. Ganed David Davies yn Llandinam yn sir Drefaldwyn ar 18 "
        "Rhagfyr 1818, yr hynaf o naw plentyn, a gadawodd ysgol y pentref yn un ar ddeg oed i helpu ei dad i ffermio a "
        "llifio coed. Rhoddodd pont dros Hafren yn Llandinam ei gychwyn fel contractwr, ac aeth ymlaen i godi rheilffyrdd "
        "ar draws Cymru, yn Nyffryn Clwyd, o Groesoswallt i’r Drenewydd a Machynlleth, o Benfro i Ddinbych-y-pysgod ac o "
        "Bencader i Aberystwyth.[[cite:f13a-dwb-ddavies]]",
        "Yn 1864 cymerodd brydles ar lo yn y Rhondda uchaf a suddo pyllau’r Parc a’r Maendy, y cyntaf o’i lofeydd Ocean. "
        "Pan na allai Rheilffordd Dyffryn Taf a dociau Bute yng Nghaerdydd ymdopi â holl lo’r Ocean, hyrwyddodd y doc "
        "newydd yn y Barri gyda rheilffordd o’r Rhondda, ac wedi brwydr galed yn y Senedd gorffennwyd y gwaith yn 1889. Bu’n "
        "un o lywodraethwyr cyntaf Coleg Prifysgol Cymru yn Aberystwyth ac yn drysorydd iddo o 1875 hyd 1887, a rhoddodd "
        "â llaw hael at achosion crefyddol ac addysgol.[[cite:f13a-dwb-ddavies]] Felly âi’r glo a godai glowyr yr Hafod i "
        "lawr i’r môr ar hyd rheilffordd Gymreig i ddoc Cymreig, ac mae’r Parc Treftadaeth yn cadw’r cof am eu gwaith.",
    ],
)

# ---------- Edmund Tudor ----------
_dwb("f13a-dwb-owaintudur", "OWAIN TUDOR (c. 1400–1461), courtier", "Thomas Jones Pierce",
     "Son of Maredudd ap Tudur ap Goronwy Fychan by Margaret, daughter of Dafydd Fychan ap Dafydd Llwyd; as a young man "
     "a servant in the household of Henry V, possibly through his kinsman Maredudd ab Owain Glyndŵr; the dowager-queen "
     "Catherine of Valois fell in love with her tall attendant, and the evidence points to a secret marriage in 1429; "
     "their children were Edmund, earl of Richmond, Jasper, earl of Pembroke, Owen, a monk of Westminster, Margaret and "
     "Jacina; when Henry VI came of age Owain was restored to favour, made a royal pensioner and given offices, in 1460 "
     "rights in the lordship of Denbigh; a loyal Lancastrian, taken after Mortimer’s Cross in 1461 to Hereford, put to "
     "death and buried at the Grey Friars there.",
     "Mab Maredudd ap Tudur ap Goronwy Fychan a Margaret, merch Dafydd Fychan ap Dafydd Llwyd; yn ŵr ifanc yn was yn "
     "llys Harri V, efallai drwy ei berthynas Maredudd ab Owain Glyndŵr; syrthiodd y frenhines weddw Catrin o Valois mewn "
     "cariad â’i gweinydd tal, a dengys y dystiolaeth briodas ddirgel yn 1429; eu plant oedd Edmwnd, iarll Richmond, "
     "Siasbar, iarll Penfro, Owain, mynach yn Westminster, Margaret a Jacina; pan ddaeth Harri VI i’w oed adferwyd Owain "
     "i ffafr, cafodd bensiwn brenhinol a swyddi, yn 1460 hawliau yn arglwyddiaeth Dinbych; Lancastriad ffyddlon, a "
     "ddygwyd wedi Mortimer’s Cross yn 1461 i Henffordd, ei ddienyddio a’i gladdu yn y Brodyr Llwydion yno.",
     "s-OWAI-TUD-1400")
_c("f13a-lewis-llangefni", _SL, "Llangevni (Llan-Gefni)", _LEWIS,
   ("About a mile from the town is Tregarnedd, once the home of Ednyfed Fychan, named from a great carnedd in a nearby "
    "field; Ednyfed was the valiant commander of the forces and chief counsellor of Llywelyn the Great, and ancestor of "
    "Owain Tudur and of the sovereigns of the Tudor house; the market, now on Thursday, was founded in 1785; fairs on "
    "14 March, 17 April, 10 June, 17 August, 15 September and 23 October, and six great cattle markets before "
    "Christmas; a post office under Bangor; a polling place under the Act of 1832; the county debt court of Llangefni, "
    "set up in 1847, covered the whole county; three small houses built in 1796 housed poor families rent-free, and in "
    "1812 six acres of Rhos-y-meirch common were given to the people, on which six cottages were built of stone from "
    "three quarries in the parish.",
    "Tua milltir o’r dref mae Tregarnedd, cartref Ednyfed Fychan gynt, a enwyd ar ôl carnedd fawr mewn cae gerllaw; "
    "Ednyfed oedd pencadlywydd dewr lluoedd a phrif gynghorwr Llywelyn Fawr, a hynafiad Owain Tudur a brenhinoedd tŷ’r "
    "Tuduriaid; sefydlwyd y farchnad, ar ddydd Iau bellach, yn 1785; ffeiriau ar 14 Mawrth, 17 Ebrill, 10 Mehefin, 17 "
    "Awst, 15 Medi a 23 Hydref, a chwe marchnad wartheg fawr cyn y Nadolig; swyddfa bost dan Fangor; man pleidleisio dan "
    "Ddeddf 1832; roedd llys mân-ddyledion sirol Llangefni, a sefydlwyd yn 1847, yn cwmpasu’r holl sir; cartrefai tri "
    "thŷ bychan a godwyd yn 1796 deuluoedd tlawd yn ddi-rent, ac yn 1812 rhoddwyd chwe erw o gomin Rhos-y-meirch i’r "
    "bobl, a chodwyd chwe bwthyn arnynt o gerrig tair chwarel yn y plwyf."),
   _BHO + "pp36-47")
_c("f13a-evans-reddragon", ("Evans, Wales and the Wars of the Roses", "Evans, Wales and the Wars of the Roses"),
   "Wales and the Wars of the Roses, chapter I, pp. 7–9: the red rose and the red dragon",
   ("H. T. Evans, Cambridge University Press, 1915 (Internet Archive)",
    "H. T. Evans, Gwasg Prifysgol Caergrawnt, 1915 (Internet Archive)"),
   ("The red rose of the Tudors had appeared in Wales long before it blossomed on Bosworth field; from the very "
    "beginning of the war the Tudors made Wales their special sphere of action, Edmund coming early in 1456 and making "
    "Pembroke and Tenby his headquarters, and from then till 1485 the war in Wales was largely a record of Jasper’s "
    "movements; Robin Ddu, the Anglesey poet, in an ode to Owen Tudor soon after Mortimer’s Cross, transferred his "
    "hopes to Jasper and prophesied ‘the victory of the red dragon over the dishonoured white’: ‘Draig wen ddibarch yn "
    "gwarchae / A draig goch a dyr y cae’; in a poem written during the Tudors’ exile he looked forward to the time "
    "when ‘red roses will rule in splendour’; it was a curious coincidence that the medieval Welsh belief that a "
    "Welshman would one day ascend the throne of Britain found its fulfilment in Henry Tudor.",
    "Roedd rhosyn coch y Tuduriaid wedi ymddangos yng Nghymru ymhell cyn iddo flodeuo ar faes Bosworth; o ddechrau’r "
    "rhyfel gwnaeth y Tuduriaid Gymru’n faes arbennig iddynt, gydag Edmwnd yn dod yn gynnar yn 1456 ac yn gwneud Penfro "
    "a Dinbych-y-pysgod yn bencadlys, ac o hynny hyd 1485 hanes symudiadau Siasbar yw hanes y rhyfel yng Nghymru i "
    "raddau helaeth; canodd Robin Ddu, bardd Môn, mewn awdl i Owain Tudur yn fuan wedi Mortimer’s Cross, gan droi ei "
    "obeithion at Siasbar a phroffwydo buddugoliaeth y ddraig goch ar y wen: ‘Draig wen ddibarch yn gwarchae / A draig "
    "goch a dyr y cae’; mewn cerdd o gyfnod alltudiaeth y Tuduriaid edrychai ymlaen at ‘Rhos cochion mewn rhwysg "
    "uchel’; cyd-ddigwyddiad rhyfedd oedd i hen gred y Cymry y byddai Cymro ryw ddydd yn esgyn i orsedd Prydain gael ei "
    "chyflawni yn Harri Tudur."),
   "https://archive.org/stream/cu31924028052441/cu31924028052441_djvu.txt")
_dwb("f13a-dwb-lewysglyncothi", "LEWIS GLYN COTHI or LLYWELYN Y GLYN (fl. 1447–1486), poet", "Evan David Jones",
     "One of the greatest of the 15th-century Welsh poets; he took his name from the forest of Glyn Cothi, where he was "
     "probably born, perhaps at Pwllcynbyd in Llanybydder; like the children of Gruffudd ap Nicolas he sided with "
     "Lancaster, and Jasper Tudor was his hero; few poets spread their praise so widely over Wales; his best work is "
     "to the gentry of Carmarthenshire, south Cardiganshire and Radnorshire; versed in heraldry, much of his poetry "
     "survives in his own hand, and he wrote a few columns in the Red Book of Hergest; his zeal for Jasper revived near "
     "the end of his life and the prophetic element in his poetry grew; a tradition says he was buried at Abergwili; "
     "about 230 poems survive, 154 printed in 1837 by the Cymmrodorion, edited by Gwallter Mechain and Tegid.",
     "Un o feirdd mwyaf y bymthegfed ganrif; cymerodd ei enw o fforest Glyn Cothi, lle ganed ef yn ôl pob tebyg, efallai "
     "ym Mhwllcynbyd yn Llanybydder; fel plant Gruffudd ap Nicolas ochrodd gyda Lancaster, a Siasbar Tudur oedd ei arwr; "
     "ychydig o feirdd a daenodd eu mawl mor eang dros Gymru; ei waith gorau yw’r cerddi i fonedd sir Gaerfyrddin, de "
     "Ceredigion a sir Faesyfed; yn hyddysg mewn herodraeth, mae llawer o’i farddoniaeth wedi goroesi yn ei law ei hun, "
     "ac ysgrifennodd ychydig golofnau yn Llyfr Coch Hergest; adfywiodd ei sêl dros Siasbar tua diwedd ei oes a "
     "chryfhaodd yr elfen broffwydol yn ei gerddi; dywed traddodiad iddo gael ei gladdu yn Abergwili; cedwir tua 230 o’i "
     "gerddi, ac argraffwyd 154 yn 1837 gan y Cymmrodorion, dan olygyddiaeth Gwallter Mechain a Thegid.",
     "s-LEWI-GLY-1447")

ADD["person:edmund-tudor"] = dict(
    en=[
        "## His Father, Owain Tudur",
        "Jasper carried on his brother’s work, but the Welsh blood that made both brothers welcome in Wales came from "
        "their father. Owain Tudur was the son of Maredudd ap Tudur ap Goronwy Fychan and of Margaret, daughter of "
        "Dafydd Fychan ap Dafydd Llwyd, and as a young man he entered the household of Henry V, perhaps through his "
        "kinsman Maredudd ab Owain Glyndŵr. After the king’s death his widow, Queen Catherine of Valois, came to love her "
        "tall attendant, and they married in secret, about 1430. Edmund was the first of "
        "their children; after him came Jasper, earl of Pembroke, Owen, who became a monk of Westminster, and two "
        "daughters, Margaret and Jacina.[[cite:f13a-dwb-owaintudur]]",
        "When Henry VI came of age he restored Owain to favour, made him a royal pensioner and gave him offices of "
        "profit, among them, in 1460, important rights in the lordship of Denbigh. Owain stood loyally by the house of "
        "Lancaster to the end. After the battle of Mortimer’s Cross in 1461 he was taken to Hereford and put to death, "
        "and he was buried at the Grey Friars there.[[cite:f13a-dwb-owaintudur]]",
        "## The Line of Ednyfed Fychan",
        "The family’s roots went deeper still, into Ynys Môn. About a mile from Llangefni stands Tregarnedd, once the "
        "home of Ednyfed Fychan, the valiant commander and chief counsellor of Llywelyn the Great. Samuel Lewis, writing "
        "in 1849, called Ednyfed the ancestor of Owain Tudur and of the sovereigns of the Tudor house who came after him "
        "to the throne of England.[[cite:f13a-lewis-llangefni]] When Edmund came to west Wales in 1456, then, the Cymry "
        "could see in him the heir of a great house of the old princes’ court.",
        "## The Red Dragon and the Red Rose",
        "H. T. Evans showed that the red rose of the Tudors appeared in Wales long before it blossomed at Bosworth. From "
        "the very beginning of the war the Tudors made Wales their special field of action: Edmund came early in 1456 "
        "and made Pembroke and Tenby his headquarters, and from his death until 1485 the story of the war in Wales was "
        "largely the story of his brother Jasper.[[cite:f13a-evans-reddragon]]",
        "The poets carried the family’s hopes in their verse. Robin Ddu, the poet of Ynys Môn, mourning Owain Tudur "
        "soon after Mortimer’s Cross, turned his hopes to Jasper and foretold the victory of the red dragon over the "
        "white: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae.’ In a poem written while the Tudors were in "
        "exile, he looked forward to the day when red roses would rule in splendour. Evans thought it a curious "
        "coincidence that the old belief of the Cymry, that one of their own would one day take the throne of Britain, "
        "came true in Edmund’s son.[[cite:f13a-evans-reddragon]]",
        "## Lewys Glyn Cothi",
        "One of the two poets who mourned Edmund was among the greatest of his age. Lewys Glyn Cothi took his name from "
        "the forest of Glyn Cothi, where he was probably born, perhaps at Pwllcynbyd in the parish of Llanybydder. Like "
        "the sons of Gruffudd ap Nicolas, Edmund’s friend in the south-west, he stood with Lancaster in the Wars of the "
        "Roses, and Jasper Tudor was his hero.[[cite:f13a-dwb-lewysglyncothi]]",
        "He sang to the gentry of Carmarthenshire, south Cardiganshire and Radnorshire, and few poets spread their "
        "praise so widely over Wales. He knew heraldry well, a good deal of his poetry survives in his own hand, and he "
        "wrote a few columns of the Red Book of Hergest. About 230 of his poems are kept, and 154 of them were printed "
        "by the Cymmrodorion in 1837, edited by Gwallter Mechain and Tegid. His zeal for Jasper came alive again near "
        "the end of his life, when the note of prophecy grew stronger in his verse, and there is a tradition that he was "
        "buried at Abergwili.[[cite:f13a-dwb-lewysglyncothi]] He and Dafydd Nanmor both sang elegies for the earl "
        "of Richmond, whose son, born after his death, would one day win the crown.[[cite:g20-dwb-edmund]]",
    ],
    cy=[
        "## Ei dad, Owain Tudur",
        "Parhaodd Siasbar â gwaith ei frawd, ond o’u tad y daeth y gwaed Cymreig a wnaeth y ddau frawd yn groeso yng "
        "Nghymru. Mab Maredudd ap Tudur ap Goronwy Fychan a Margaret, merch Dafydd Fychan ap Dafydd Llwyd, oedd Owain Tudur, "
        "ac yn ŵr ifanc aeth i lys Harri V, efallai drwy ei berthynas Maredudd ab Owain Glyndŵr. Wedi marw’r brenin daeth ei "
        "weddw, y Frenhines Catrin o Valois, i garu ei gweinydd tal, a phriodasant yn ddirgel, "
        "tua 1430. Edmwnd oedd y cyntaf o’u plant; ar ei ôl daeth Siasbar, iarll Penfro, Owain, a aeth yn fynach "
        "yn Westminster, a dwy ferch, Margaret a Jacina.[[cite:f13a-dwb-owaintudur]]",
        "Pan ddaeth Harri VI i’w oed adferodd Owain i ffafr, rhoddodd bensiwn brenhinol iddo a swyddi o elw, yn eu plith, "
        "yn 1460, hawliau pwysig yn arglwyddiaeth Dinbych. Safodd Owain yn ffyddlon gyda thŷ Lancaster hyd y diwedd. Wedi "
        "brwydr Mortimer’s Cross yn 1461 fe’i dygwyd i Henffordd a’i ddienyddio, a’i gladdu yn y Brodyr Llwydion yno.[[cite:"
        "f13a-dwb-owaintudur]]",
        "## Llinach Ednyfed Fychan",
        "Âi gwreiddiau’r teulu’n ddyfnach eto, i Ynys Môn. Tua milltir o Langefni saif Tregarnedd, cartref Ednyfed Fychan "
        "gynt, pencadlywydd dewr a phrif gynghorwr Llywelyn Fawr. Galwodd Samuel Lewis, yn ysgrifennu yn 1849, Ednyfed yn "
        "hynafiad Owain Tudur a brenhinoedd tŷ’r Tuduriaid a ddaeth ar ei ôl i orsedd Lloegr.[[cite:f13a-lewis-llangefni]] "
        "Pan ddaeth Edmwnd i orllewin Cymru yn 1456, felly, gallai’r Cymry weld ynddo etifedd un o dai mawr hen lys y "
        "tywysogion.",
        "## Y ddraig goch a’r rhosyn coch",
        "Dangosodd H. T. Evans fod rhosyn coch y Tuduriaid wedi ymddangos yng Nghymru ymhell cyn iddo flodeuo yn Bosworth. "
        "O ddechrau’r rhyfel gwnaeth y Tuduriaid Gymru’n faes arbennig iddynt: daeth Edmwnd yn gynnar yn 1456 a gwneud "
        "Penfro a Dinbych-y-pysgod yn bencadlys, ac o’i farw hyd 1485 hanes ei frawd Siasbar oedd hanes y rhyfel yng "
        "Nghymru i raddau helaeth.[[cite:f13a-evans-reddragon]]",
        "Cariai’r beirdd obeithion y teulu yn eu cerddi. Canodd Robin Ddu, bardd Môn, gan alaru am Owain Tudur yn fuan wedi "
        "Mortimer’s Cross, a throi ei obeithion at Siasbar a phroffwydo buddugoliaeth y ddraig goch ar y wen: ‘Draig wen "
        "ddibarch yn gwarchae / A draig goch a dyr y cae.’ Mewn cerdd o gyfnod alltudiaeth y Tuduriaid edrychai ymlaen at y "
        "dydd pan fyddai rhosynnau cochion yn teyrnasu mewn rhwysg. Credai Evans mai cyd-ddigwyddiad rhyfedd oedd i hen gred "
        "y Cymry, y byddai un ohonynt hwy ryw ddydd yn cymryd gorsedd Prydain, ddod yn wir ym mab Edmwnd.[[cite:"
        "f13a-evans-reddragon]]",
        "## Lewys Glyn Cothi",
        "Roedd un o’r ddau fardd a alarodd am Edmwnd ymhlith mwyaf ei oes. Cymerodd Lewys Glyn Cothi ei enw o fforest Glyn "
        "Cothi, lle ganed ef yn ôl pob tebyg, efallai ym Mhwllcynbyd ym mhlwyf Llanybydder. Fel meibion Gruffudd ap Nicolas, "
        "cyfaill Edmwnd yn y de-orllewin, safodd gyda Lancaster yn Rhyfeloedd y Rhosynnau, a Siasbar Tudur oedd ei arwr."
        "[[cite:f13a-dwb-lewysglyncothi]]",
        "Canodd i fonedd sir Gaerfyrddin, de Ceredigion a sir Faesyfed, ac ychydig o feirdd a daenodd eu mawl mor eang dros "
        "Gymru. Roedd yn gyfarwydd iawn â herodraeth, mae llawer o’i farddoniaeth wedi goroesi yn ei law ei hun, ac "
        "ysgrifennodd ychydig golofnau o Lyfr Coch Hergest. Cedwir tua 230 o’i gerddi, ac argraffwyd 154 ohonynt gan y "
        "Cymmrodorion yn 1837, dan olygyddiaeth Gwallter Mechain a Thegid. Adfywiodd ei sêl dros Siasbar tua diwedd ei oes, "
        "pan gryfhaodd nodyn y broffwydoliaeth yn ei gerddi, a dywed traddodiad iddo gael ei gladdu yn Abergwili.[[cite:"
        "f13a-dwb-lewysglyncothi]] Canodd ef a Dafydd Nanmor farwnadau i iarll Richmond, y "
        "byddai ei fab, a aned wedi ei farw, ryw ddydd yn ennill y goron.[[cite:g20-dwb-edmund]]",
    ],
)

# ---------- Aberdyfi ----------
_c("f13a-lloyd-1140", ("Lloyd, 1911", "Lloyd, 1911"),
   "A History of Wales, vol. II, chapter XIII, pp. 483–484: the conference called at Aberdyfi", _LLOYD,
   ("Meurig, elected to Bangor in 1139, swore fealty to King Stephen and made full submission to Canterbury, and in "
    "1140 was consecrated by Theobald; this displeased Owain and Cadwaladr, who wrote to Bishop Bernard asking for a "
    "conference on the matter at Aberdovey on 1 November, to which the young Anarawd of South Wales should be invited; "
    "whether the conference met, and with what result, is unknown, but it was of some moment that the issue had been "
    "raised and that at least a Welshman had been elected.",
    "Tyngodd Meurig, a etholwyd i Fangor yn 1139, lw o ffyddlondeb i’r Brenin Steffan ac ymostwng yn llwyr i Gaergaint, "
    "ac yn 1140 fe’i cysegrwyd gan Theobald; nid oedd hyn wrth fodd Owain a Chadwaladr, a ysgrifennodd at yr Esgob "
    "Bernard yn gofyn am gynhadledd ar y mater yn Aberdyfi ar 1 Tachwedd, y dylid gwahodd Anarawd ifanc o’r De iddi; ni "
    "wyddys a gyfarfu’r gynhadledd, na’i chanlyniad, ond roedd yn bwysig bod y mater wedi’i godi ac i Gymro o leiaf gael "
    "ei ethol."),
   _LL2)
_c("f13a-lloyd-1188", ("Lloyd, 1911", "Lloyd, 1911"),
   "A History of Wales, vol. II, chapter XVI, pp. 566–567: the Lord Rhys and the archbishop’s journey", _LLOYD,
   ("When Baldwin and Gerald entered the lands under the Lord Rhys’s direct rule in 1188, he was waiting to receive "
    "them at Aberteifi, and he went with them until at the passage of the Dovey they quitted his dominions; Ceredigion, "
    "Cantref Mawr, Cantref Bychan and Emlyn, with other regions of Dyfed, formed his principality.",
    "Pan ddaeth Baldwin a Gerallt i’r tiroedd dan reolaeth uniongyrchol yr Arglwydd Rhys yn 1188, roedd yn aros i’w "
    "croesawu yn Aberteifi, ac aeth gyda hwy nes iddynt adael ei diriogaeth wrth groesi’r Dyfi; Ceredigion, y Cantref "
    "Mawr, y Cantref Bychan ac Emlyn, gyda rhannau eraill o Ddyfed, oedd ei dywysogaeth."),
   _LL2)
_c("f13a-gerald-dyfi", ("Gerald of Wales", "Gerallt Gymro"),
   "The Itinerary through Wales, book II, chapter V: of the river Dyfi and the land of the sons of Cynan",
   ("Giraldus Cambrensis, trans. Sir Richard Colt Hoare (Everyman’s Library, 1908), Internet Archive",
    "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Everyman’s Library, 1908), Internet Archive"),
   ("Approaching the Dyfi, which divides North and South Wales, the bishop of St Davids and Rhys ap Gruffudd, who with "
    "a liberality praiseworthy in so illustrious a prince had come with them from the castle of Aberteifi through all "
    "Ceredigion, returned home; they crossed the river in a boat, left the diocese of St Davids and entered Meirionnydd, "
    "the land of the sons of Cynan, in the bishopric of Bangor; they slept that night at Tywyn, and early next morning "
    "Gruffudd ap Cynan came to meet them, humbly asking pardon for having delayed so long his attention to the "
    "archbishop (the editor’s note explains that this Gruffudd was the son of Cynan ab Owain Gwynedd); the same day they crossed the Mawddach.",
    "Wrth nesu at y Dyfi, sy’n rhannu’r Gogledd a’r De, troes esgob Tyddewi a Rhys ap Gruffudd adref; roedd Rhys, gyda "
    "haelioni i’w ganmol mewn tywysog mor enwog, wedi dod gyda hwy o gastell Aberteifi drwy Geredigion gyfan; croesasant "
    "yr afon mewn cwch, gadael esgobaeth Tyddewi a mynd i Feirionnydd, gwlad meibion Cynan, yn esgobaeth Bangor; cysgasant "
    "y noson honno yn Nhywyn, ac yn gynnar fore trannoeth daeth Gruffudd ap Cynan i’w cyfarfod, gan ofyn yn ostyngedig "
    "faddeuant am oedi cyhyd cyn talu sylw i’r archesgob (eglura nodyn y golygydd mai mab Cynan ab Owain Gwynedd oedd y Gruffudd hwn); yr un diwrnod croesasant y Fawddach."),
   "https://archive.org/details/itinerarythrough005174mbp")
_dwb("f13a-dwb-ieuandyfi", "IEUAN DYFI (1461?–1500), poet", "Leslie Harries",
     "Nothing is known of his life and little of his work; according to Dr John Davies of Mallwyd he came from "
     "Aberdovey and flourished about 1490; above all a poet of love, he sang to a maiden called ‘Anni Goch’; one of his "
     "cywyddau, judging by the many manuscript copies, was highly popular among the poets and copyists of the time, "
     "and Gwerful Mechain wrote a caustic reply.",
     "Ni wyddys dim am ei fywyd ac ychydig am ei waith; yn ôl Dr John Davies o Fallwyd hanai o Aberdyfi a blodeuai tua "
     "1490; bardd serch yn anad dim, canodd i forwyn o’r enw ‘Anni Goch’; roedd un o’i gywyddau, a barnu wrth y copïau "
     "niferus mewn llawysgrifau, yn boblogaidd iawn ymhlith beirdd a chopïwyr y cyfnod, ac ysgrifennodd Gwerful Mechain "
     "ateb miniog iddo.",
     "s-IEUA-DYF-1461")
_c("f13a-lewis-aberdyfi", _SL, "Aberdovey (Aber-Dyvi)", _LEWIS,
   ("A sea-port and bathing-place in the parish of Tywyn; a chapel had been built, in the gift of the vicar of Tywyn, "
    "and there were places of worship for Calvinistic and Wesleyan Methodists with Sunday schools; petty sessions for "
    "the hundred were held here, alternately with Pennal, once every two months; the port, a member of Aberystwyth, "
    "brought in coal, culm, groceries, limestone, bricks and timber; there were extensive slate quarries nearby, and "
    "mines of lead and copper worked as demand called for; the ride from Aberdovey to Tywyn along the sands at low "
    "water was extremely delightful.",
    "Porthladd a lle ymdrochi ym mhlwyf Tywyn; roedd capel wedi’i godi, yn rhodd ficer Tywyn, ac roedd addoldai i’r "
    "Methodistiaid Calfinaidd a Wesleaidd gydag ysgolion Sul; cynhelid sesiynau bach y cantref yma, bob yn ail â Phennal, "
    "unwaith bob deufis; dygai’r porthladd, aelod o Aberystwyth, lo, cwlwm, nwyddau, calch, brics a choed i mewn; roedd "
    "chwareli llechi helaeth gerllaw, a gweithfeydd plwm a chopr a weithid fel y galwai’r galw; roedd y daith o Aberdyfi "
    "i Dywyn ar hyd y traeth adeg trai yn hyfryd dros ben."),
   _BHO + "pp1-12")
_c("f13a-lewis-towyn", _SL, "Towyn (Tywyn-Meirionydd)", _LEWIS,
   ("The town stands about a mile from the sea near the mouth of the Dysynni, on the edge of a great morass now held "
    "back from the tide by an embankment; its houses are built of the coarse grey stone of the district; the sands are "
    "firm and smooth, and the drive over them to Aberdovey at low water is very pleasant; a road was made to Aberdovey "
    "under Athelstan Corbet and continued to Pennal, with views of Snowdon, Aran Fawddwy, Cadair Idris and Pumlumon; races were formerly held on the marsh below the town on 6 and 7 "
    "September, and are now held near Aberdovey; copper and lead mines let to a London company; webs and flannels made "
    "in the parish; market on Friday, fairs on 16 March, 14 May, 17 September and 18 November; a polling place; Lady Moyer in 1717 gave £400 to found and endow a school, further endowed the same year by Athelstan Owen with £4 a year, where twenty-two children were taught free; a British and Foreign school was also held, and the parish had eleven Sunday schools; almshouses for five widows were founded by Mrs Anne Owen; in 1691 Lewis Lloyd of Dôl-y-clettwr left the land called Abergroes for the poor of the township of Is-yr-afon; near "
    "Tywyn the Lancastrians under Thomas ap Gruffudd ap Nicolas of Dinefwr won a decisive victory over the Yorkists "
    "under Henry ap Gwilym of Court Henry, and Thomas met David Gough, kinsman of Matthew Gough, in single combat and "
    "slew him; a mound in the grounds of Talgarth is said to have been raised over Thomas and some of his followers; "
    "Ynysymaengwyn, the seat of A. Corbet, with fine gardens and an evergreen oak thought the finest of its kind in the "
    "kingdom, was burnt to the ground in the Civil War so that it should not shelter the parliament’s forces, and half "
    "a cannon ball of seven pounds was found near a mound on a nearby farm; Craig yr Aderyn, ‘the rock of birds’, about "
    "four miles up the Vale of Dysynni, takes its name from the birds that shelter there at night, and its summit was "
    "once crowned by a fortress.",
    "Saif y dref tua milltir o’r môr ger aber y Dysynni, ar ymyl cors fawr a gedwir yn awr rhag y llanw gan arglawdd; "
    "codwyd ei thai o garreg lwyd fras yr ardal; mae’r traeth yn gadarn a llyfn, ac mae’r daith drosto i Aberdyfi adeg "
    "trai yn ddymunol iawn; gwnaed ffordd i Aberdyfi dan Athelstan Corbet a’i hestyn i Bennal, gyda golygfeydd o’r Wyddfa, Aran Fawddwy, Cadair Idris a Phumlumon; cynhelid rasys gynt ar y "
    "gors islaw’r dref ar 6 a 7 Medi, ac fe’u cynhelir yn awr ger Aberdyfi; gweithfeydd copr a phlwm ar osod i gwmni o "
    "Lundain; gwnaed gweoedd a gwlanen yn y plwyf; marchnad ar ddydd Gwener, ffeiriau ar 16 Mawrth, 14 Mai, 17 Medi a 18 "
    "Tachwedd; man pleidleisio; yn 1717 rhoddodd y Fonesig Moyer £400 i sefydlu a gwaddoli ysgol, a waddolwyd ymhellach yr un flwyddyn gan Athelstan Owen â £4 y flwyddyn, lle dysgid dau blentyn ar hugain yn rhad; cynhelid ysgol Frutanaidd hefyd, ac roedd un ar ddeg o ysgolion Sul yn y plwyf; sefydlwyd elusendai i bum gweddw gan Mrs Anne Owen; yn 1691 gadawodd Lewis Lloyd o Ddôl-y-clettwr y tir a elwid Abergroes i dlodion trefgordd Is-yr-afon; ger Tywyn enillodd y Lancastriaid dan Domas ap Gruffudd ap Nicolas o Ddinefwr fuddugoliaeth "
    "bendant ar yr Iorciaid dan Harri ap Gwilym o Lys Harri, ac ymladdodd Tomas â David Gough, perthynas Matthew Gough, "
    "mewn ymryson un-i-un a’i ladd; dywedir i dwmpath yn nhiroedd Talgarth gael ei godi dros Domas a rhai o’i ddilynwyr; "
    "llosgwyd Ynysymaengwyn, plasty A. Corbet, gyda’i erddi gwych a derwen fythwyrdd a gyfrifid y gorau o’i bath yn y "
    "deyrnas, i’r llawr yn y Rhyfel Cartref rhag iddo gysgodi lluoedd y senedd, a chafwyd hanner pelen fagnel saith "
    "pwys ger twmpath ar fferm gyfagos; mae Craig yr Aderyn, tua phedair milltir i fyny Dyffryn Dysynni, yn cael ei henw "
    "o’r adar sy’n cysgodi yno liw nos, ac unwaith roedd caer ar ei chopa."),
   _BHO + "pp396-405")

ADD["town:town-aberdyfi"] = dict(
    en=[
        "## A Meeting Called at Aberdyfi",
        "Long before the young seamen of Outward Bound came here to learn the sea, the mouth of the Dyfi was a place "
        "where the leaders of Wales chose to meet, for it stood on the border between Gwynedd and Deheubarth. The "
        "council of 1216 was not the first gathering called here. In 1139 the clergy of Bangor chose a new bishop, "
        "Meurig, who swore fealty to King Stephen and made his submission to Canterbury, and was consecrated in 1140. "
        "Owain Gwynedd and his brother Cadwaladr were not pleased, and they wrote to Bishop Bernard of St Davids asking "
        "for a conference on the matter at Aberdyfi on 1 November, to which the young Anarawd of the South should also "
        "be invited.[[cite:f13a-lloyd-1140]]",
        "No record tells whether the conference met or what it decided. But J. E. Lloyd thought it of real moment that "
        "the princes had raised the question at all, and that at least a Cymro had been chosen as bishop.[[cite:"
        "f13a-lloyd-1140]]",
        "## Gerald at the Ferry",
        "Half a century later the crossing of the Dyfi saw a famous journey. In 1188 Archbishop Baldwin travelled round "
        "Wales with Gerald of Wales, and when they entered the lands of the Lord Rhys he was waiting to receive them at "
        "Aberteifi. He rode with them right through Ceredigion until, at the passage of the Dyfi, they left his "
        "lands.[[cite:f13a-lloyd-1188]]",
        "Gerald wrote that the Dyfi divided North and South Wales. On its bank the bishop of St Davids and Rhys turned "
        "for home, and Gerald praised the prince’s generosity in coming so far. The travellers crossed the river in a "
        "boat, left the diocese of St Davids for the bishopric of Bangor, and entered Meirionnydd, the land of the sons "
        "of Cynan. That night they slept at Tywyn, and early the next morning Gruffudd ap Cynan came to meet them. The "
        "same day they crossed the Mawddach on their way north.[[cite:f13a-gerald-dyfi]]",
        "## Ieuan Dyfi",
        "The village also gave Wales a poet. Ieuan Dyfi came from Aberdyfi, as Dr John Davies of Mallwyd recorded, and "
        "he flourished about 1490. Little is known of his life, but he was above all a poet of love, and he sang to a "
        "maiden called Anni Goch. One of his cywyddau was copied again and again, to judge by the many copies that "
        "still survive in the manuscripts, and the poet Gwerful Mechain wrote a sharp reply to it.[[cite:"
        "f13a-dwb-ieuandyfi]]",
        "## Races, Slates and the Sands",
        "By the 1840s Aberdyfi was a busy little place. A chapel had been built, in the gift of the vicar of Tywyn, and "
        "the Calvinistic and Wesleyan Methodists had their own chapels with Sunday schools. Petty sessions for the "
        "hundred were held here once every two months, turn and turn about with Pennal. The port was a member of the "
        "port of Aberystwyth and brought in culm and groceries as well as coal and timber. There were large slate "
        "quarries nearby, and mines of lead and copper that were worked as demand called for.[[cite:"
        "f13a-lewis-aberdyfi]]",
        "The races that were once run on the marsh below Tywyn every September had moved to Aberdyfi, and a new road, "
        "made with the help of Athelstan Corbet, linked the two places and ran on to Pennal. At low water the ride along "
        "the firm, smooth sands between Aberdyfi and Tywyn was called extremely delightful.[[cite:f13a-lewis-towyn,"
        "f13a-lewis-aberdyfi]] It is still the same shore where the princes met and Gerald came over the water, the "
        "shore that the bells of Cantre’r Gwaelod are said to ring beneath.",
    ],
    cy=[
        "## Cyfarfod a alwyd yn Aberdyfi",
        "Ymhell cyn i forwyr ifanc Outward Bound ddod yma i ddysgu’r môr, roedd aber y Dyfi’n lle y dewisai arweinwyr Cymru "
        "gyfarfod ynddo, gan ei fod ar y ffin rhwng Gwynedd a Deheubarth. Nid cyngor 1216 oedd y cynulliad cyntaf a alwyd "
        "yma. Yn 1139 dewisodd clerigwyr Bangor esgob newydd, Meurig, a dyngodd lw o ffyddlondeb i’r Brenin Steffan ac "
        "ymostwng i Gaergaint, ac a gysegrwyd yn 1140. Nid oedd hyn wrth fodd Owain Gwynedd a’i frawd Cadwaladr, ac "
        "ysgrifenasant at yr Esgob Bernard o Dyddewi yn gofyn am gynhadledd ar y mater yn Aberdyfi ar 1 Tachwedd, y dylid "
        "gwahodd Anarawd ifanc o’r De iddi hefyd.[[cite:f13a-lloyd-1140]]",
        "Nid oes cofnod a gyfarfu’r gynhadledd na beth a benderfynodd. Ond credai J. E. Lloyd ei bod yn wir bwysig bod y "
        "tywysogion wedi codi’r mater o gwbl, ac i Gymro o leiaf gael ei ddewis yn esgob.[[cite:f13a-lloyd-1140]]",
        "## Gerallt wrth y fferi",
        "Hanner canrif yn ddiweddarach gwelodd croesfan y Dyfi daith enwog. Yn 1188 teithiodd yr Archesgob Baldwin o gwmpas "
        "Cymru gyda Gerallt Gymro, a phan ddaethant i diroedd yr Arglwydd Rhys roedd yntau’n aros i’w croesawu yn Aberteifi. "
        "Marchogodd gyda hwy drwy Geredigion gyfan nes iddynt, wrth groesi’r Dyfi, adael ei diroedd.[[cite:"
        "f13a-lloyd-1188]]",
        "Ysgrifennodd Gerallt fod y Dyfi’n rhannu’r Gogledd a’r De. Ar ei glan troes esgob Tyddewi a Rhys am adref, a "
        "chanmolodd Gerallt haelioni’r tywysog yn dod mor bell. Croesodd y teithwyr yr afon mewn cwch, gadael esgobaeth "
        "Tyddewi am esgobaeth Bangor, a mynd i Feirionnydd, gwlad meibion Cynan. Y noson honno cysgasant yn Nhywyn, ac yn "
        "gynnar fore trannoeth daeth Gruffudd ap Cynan i’w cyfarfod. Yr un diwrnod croesasant y Fawddach ar eu ffordd tua’r "
        "gogledd.[[cite:f13a-gerald-dyfi]]",
        "## Ieuan Dyfi",
        "Rhoddodd y pentref fardd i Gymru hefyd. Hanai Ieuan Dyfi o Aberdyfi, fel y cofnododd Dr John Davies o Fallwyd, a "
        "blodeuai tua 1490. Ychydig a wyddys am ei fywyd, ond bardd serch ydoedd yn anad dim, a chanodd i forwyn o’r enw "
        "Anni Goch. Copïwyd un o’i gywyddau drosodd a throsodd, a barnu wrth y copïau niferus sydd ar glawr yn y "
        "llawysgrifau o hyd, ac ysgrifennodd y bardd Gwerful Mechain ateb miniog iddo.[[cite:f13a-dwb-ieuandyfi]]",
        "## Rasys, llechi a’r traeth",
        "Erbyn y 1840au roedd Aberdyfi’n lle bach prysur. Roedd capel wedi’i godi, yn rhodd ficer Tywyn, ac roedd gan y "
        "Methodistiaid Calfinaidd a Wesleaidd eu capeli eu hunain gydag ysgolion Sul. Cynhelid sesiynau bach y cantref yma "
        "unwaith bob deufis, bob yn ail â Phennal. Roedd y porthladd yn aelod o borthladd Aberystwyth a dygai gwlwm a nwyddau "
        "i mewn yn ogystal â glo a choed. Roedd chwareli llechi mawr gerllaw, a gweithfeydd plwm a chopr a weithid fel y "
        "galwai’r galw.[[cite:f13a-lewis-aberdyfi]]",
        "Roedd y rasys a redid gynt ar y gors islaw Tywyn bob mis Medi wedi symud i Aberdyfi, a chysylltai ffordd newydd, a "
        "wnaed gyda chymorth Athelstan Corbet, y ddau le gan redeg ymlaen i Bennal. Adeg trai galwyd y daith ar hyd y traeth "
        "cadarn, llyfn rhwng Aberdyfi a Thywyn yn hyfryd dros ben.[[cite:f13a-lewis-towyn,f13a-lewis-aberdyfi]] Yr un "
        "glan yw hi o hyd lle cyfarfu’r tywysogion ac y daeth Gerallt dros y dŵr, y lan y dywedir bod clychau Cantre’r "
        "Gwaelod yn canu oddi tani.",
    ],
)

# ---------- Llandrindod Wells ----------
_c("f13a-lewis-llandrindod", _SL, "Llandrindod", _LEWIS,
   ("A parish of 270 people in the hundred of Cefnllys, celebrated for its mineral springs, whose virtue was probably "
    "discovered by the Romans; the waters were used by the people round about from time immemorial but not widely "
    "known until about the close of the 17th century; about 1749 it became a fashionable resort, when Mr Grosvenor of "
    "Shrewsbury leased several houses and much land, made one building into a spacious hotel with rooms for balls, "
    "concerts and billiards and shops for visitors, laid out pleasure grounds with walks, fishponds and a race-course; "
    "it flourished for nearly fifty years, until the proprietor, from religious motives, had most of the house taken "
    "down, and only the sites of the fishponds and a farmhouse on the site of one of the dining rooms of ‘Llandrindod "
    "Hall’ remained; the place recovered through the Pump-House Inn and Boarding-House, of forty to fifty beds, with "
    "lodgings at Rock House; three springs, the rock or chalybeate, the saline pump water and the sulphureous, and an "
    "eye water; the season ran from early May to October, enlivened by balls at the Pump-House; a coach from Bristol, "
    "Swansea, Merthyr and Brecon ran three days a week; the church of the Holy Trinity, built in 1603 without mortar "
    "and roofed with tiles, measured sixty feet by twenty-four and held 150; a church school began in 1846; on the "
    "common were a square entrenchment with rounded corners, a round camp above Howey, and other camps placed along an "
    "ancient paved road thought to run from a station on the Ithon at Cwm in Llanfihangel Helygen; seven barrows held "
    "rough urns with ashes of human bones; near the church an old lead mine, thought Roman, with a shaft said to be "
    "300 feet deep; the Ithon is noted for its trout and graylings; the air is remarkably salubrious, and the neighbourhood affords riding, shooting and fishing.",
    "Plwyf o 270 o bobl yng nghantref Cefnllys, yn enwog am ei ffynhonnau mwynol, y darganfuwyd eu rhinwedd gan y "
    "Rhufeiniaid yn ôl pob tebyg; defnyddid y dyfroedd gan bobl y fro er cyn cof ond nid oeddent yn hysbys ymhell tan "
    "tua diwedd yr 17eg ganrif; tua 1749 daeth yn gyrchfan ffasiynol, pan gymerodd Mr Grosvenor o Amwythig brydles ar "
    "sawl tŷ a llawer o dir, gwneud un adeilad yn westy eang gydag ystafelloedd i ddawnsfeydd, cyngherddau a biliards a "
    "siopau i ymwelwyr, a gosod gerddi pleser gyda llwybrau, pyllau pysgod a chae rasys; ffynnodd am bron hanner can "
    "mlynedd, nes i’r perchennog, o gymhellion crefyddol, dynnu’r rhan fwyaf o’r tŷ i lawr, ac ni adawyd ond safleoedd y "
    "pyllau pysgod a ffermdy ar safle un o ystafelloedd bwyta ‘Llandrindod Hall’; daeth y lle ato’i hun drwy dafarn a "
    "thŷ lletya’r Pump-House, o ddeugain i hanner cant o welyau, gyda llety yn Rock House; tair ffynnon, y graig neu’r "
    "ddur, dŵr hallt y pwmp a’r sylffwr, a dŵr llygaid; rhedai’r tymor o ddechrau Mai i Hydref, gyda dawnsfeydd yn y "
    "Pump-House; rhedai coets o Fryste, Abertawe, Merthyr ac Aberhonddu dridiau’r wythnos; roedd eglwys y Drindod, a "
    "godwyd yn 1603 heb forter ac a doiwyd â theils, yn chwe deg troedfedd wrth bedair ar hugain ac yn dal 150; dechreuodd "
    "ysgol eglwys yn 1846; ar y comin roedd ffos sgwâr gyda chorneli crwn, gwersyll crwn uwchben Howey, a gwersylloedd "
    "eraill ar hyd hen ffordd balmantog y credid ei bod yn rhedeg o orsaf ar Ieithon yng Nghwm yn Llanfihangel Helygen; "
    "roedd saith crug yn dal wrnau garw gyda lludw esgyrn dynol; ger yr eglwys hen waith plwm, Rhufeinig yn ôl y gred, "
    "gyda siafft y dywedir ei bod yn 300 troedfedd o ddyfnder; mae Ieithon yn enwog am ei brithyll a’i glasgangen; mae’r awyr yn iach dros ben, ac mae’r fro yn cynnig marchogaeth, saethu a physgota."),
   _BHO + "pp536-559")

ADD["town:town-llandrindod-wells"] = dict(
    en=[
        "## Mr Grosvenor’s Hotel",
        "The spa of the 1870s was not the first time Llandrindod had drawn fashionable visitors. The people round about "
        "had used its waters from time out of mind, but their fame spread only towards the end of the seventeenth "
        "century, when strangers first began to come. About 1749 Mr Grosvenor of Shrewsbury took leases of several "
        "houses and a large tract of land in the parish. He made one building into a spacious hotel, with rooms for "
        "balls, concerts and billiards and shops for everything the visitors might need, and he laid out pleasure "
        "grounds with plantations, walks, fishponds and a race-course.[[cite:f13a-lewis-llandrindod]]",
        "For nearly fifty years it was one of the most fashionable places of resort in Wales. Then the owner of the "
        "estate, from religious motives, had most of the house taken down, and by 1849 only the sites of the fishponds "
        "were left, with a small farmhouse standing where one of the dining rooms of Llandrindod Hall had been.[[cite:"
        "f13a-lewis-llandrindod]]",
        "## Three Waters and a Pump House",
        "In a few years the place began to recover. What held it back was the want of beds, until the owner of the Pump "
        "House Inn and Boarding House made up forty to fifty of them, and visitors could also lodge at Rock House, in the "
        "dingle below the Llanerch inn, and at farmhouses round about. In 1849 there were three springs: the rock or "
        "chalybeate water, which came out of a slaty rock near Rock House; the saline water, in the grounds of the Pump "
        "House; and the sulphur spring a hundred yards to the south, which was best for baths. A fourth spring, the eye "
        "water, was thought good for the eyes.[[cite:f13a-lewis-llandrindod]]",
        "The season ran from the beginning of May to the middle or end of October, and the people staying at the Pump "
        "House arranged balls to enliven it. A coach from Bristol, Swansea, Merthyr Tydfil and Brecon came to the Pump "
        "House three days a week along the turnpike road from Builth to Newtown. The air was thought remarkably healthy, the Ithon "
        "was noted for its trout and grayling, and the country round offered riding, shooting and fishing.[[cite:"
        "f13a-lewis-llandrindod]]",
        "## The Church Without Mortar",
        "The church of the Holy Trinity that gave the town its name stood on the edge of the common near the Ithon. In "
        "1849 Lewis found it a very plain building, put up in 1603 without mortar and roofed with tiles, sixty feet long "
        "and twenty-four wide, with room for 150 people. A church school was begun there in 1846.[[cite:"
        "f13a-lewis-llandrindod]]",
        "## Camps on the Common",
        "Long before the church, the common had seen older visitors. Just below the church was a four-sided earthwork, "
        "nearly a hundred yards round, with all its corners rounded off, and above the village of Howey was a round camp "
        "about fifty yards across, with entrances only on the east and west. Other small camps lay along the line of an "
        "ancient paved road, thought to run from a station on the Ithon at Cwm, in the parish of Llanfihangel Helygen. "
        "On the same common were seven barrows, which when opened held rough urns with the ashes of human bones, and near "
        "the church was an old lead mine, thought to be Roman, with a shaft said to be 300 feet deep.[[cite:"
        "f13a-lewis-llandrindod]] Lewis believed the Romans may have been the first to find the virtue of the springs, so "
        "the story of the spa may be the oldest story in the town.[[cite:f13a-lewis-llandrindod]]",
    ],
    cy=[
        "## Gwesty Mr Grosvenor",
        "Nid sba’r 1870au oedd y tro cyntaf i Landrindod ddenu ymwelwyr ffasiynol. Roedd pobl y fro wedi defnyddio ei "
        "dyfroedd er cyn cof, ond dim ond tua diwedd yr ail ganrif ar bymtheg y lledodd eu clod, pan ddechreuodd dieithriaid "
        "ddod gyntaf. Tua 1749 cymerodd Mr Grosvenor o Amwythig brydles ar sawl tŷ a darn mawr o dir yn y plwyf. Gwnaeth un "
        "adeilad yn westy eang, gydag ystafelloedd i ddawnsfeydd, cyngherddau a biliards a siopau at bopeth y gallai’r "
        "ymwelwyr fod ei angen, a gosododd erddi pleser gyda phlanhigfeydd, llwybrau, pyllau pysgod a chae rasys.[[cite:"
        "f13a-lewis-llandrindod]]",
        "Am bron hanner can mlynedd roedd yn un o gyrchfannau mwyaf ffasiynol Cymru. Yna tynnodd perchennog yr ystad, o "
        "gymhellion crefyddol, y rhan fwyaf o’r tŷ i lawr, ac erbyn 1849 dim ond safleoedd y pyllau pysgod oedd ar ôl, gyda "
        "ffermdy bychan yn sefyll lle bu un o ystafelloedd bwyta Llandrindod Hall.[[cite:f13a-lewis-llandrindod]]",
        "## Tri dŵr a thŷ pwmp",
        "Ymhen ychydig flynyddoedd dechreuodd y lle ddod ato’i hun. Yr hyn a’i daliai’n ôl oedd prinder gwelyau, nes i "
        "berchennog tafarn a thŷ lletya’r Pump House ddarparu deugain i hanner cant ohonynt, a gallai ymwelwyr letya hefyd "
        "yn Rock House, yn y pant islaw tafarn y Llannerch, ac mewn ffermdai o gwmpas. Yn 1849 roedd tair ffynnon: dŵr y "
        "graig neu’r dŵr dur, a ddeuai allan o graig lechog ger Rock House; y dŵr hallt, yn nhiroedd y Pump House; a’r "
        "ffynnon sylffwr ganllath i’r de, a oedd orau i ymdrochi ynddi. Credid bod pedwaredd ffynnon, dŵr y llygaid, yn dda "
        "i’r llygaid.[[cite:f13a-lewis-llandrindod]]",
        "Rhedai’r tymor o ddechrau Mai hyd ganol neu ddiwedd Hydref, a threfnai’r bobl a arhosai yn y Pump House ddawnsfeydd "
        "i’w fywiogi. Deuai coets o Fryste, Abertawe, Merthyr Tudful ac Aberhonddu i’r Pump House dridiau’r wythnos ar hyd "
        "y ffordd dyrpeg o Lanfair-ym-Muallt i’r Drenewydd. Credid bod yr awyr yn iach dros ben, roedd Ieithon yn enwog am ei "
        "brithyll a’i glasgangen, a chynigiai’r wlad o gwmpas farchogaeth, saethu a physgota.[[cite:f13a-lewis-llandrindod]]",
        "## Yr eglwys heb forter",
        "Safai eglwys y Drindod Sanctaidd a roddodd ei henw i’r dref ar ymyl y comin ger Ieithon. Yn 1849 cafodd Lewis hi’n "
        "adeilad plaen iawn, a godwyd yn 1603 heb forter ac a doiwyd â theils, chwe deg troedfedd o hyd a phedair troedfedd "
        "ar hugain o led, gyda lle i 150 o bobl. Dechreuwyd ysgol eglwys yno yn 1846.[[cite:f13a-lewis-llandrindod]]",
        "## Gwersylloedd ar y comin",
        "Ymhell cyn yr eglwys, roedd y comin wedi gweld ymwelwyr hŷn. Ychydig islaw’r eglwys roedd gwrthglawdd pedair ochr, "
        "bron ganllath o’i amgylch, a’i holl gorneli wedi’u talgrynnu, ac uwchben pentref Howey roedd gwersyll crwn tua "
        "hanner can llath ar ei draws, gyda mynedfeydd ar y dwyrain a’r gorllewin yn unig. Gorweddai gwersylloedd bychain "
        "eraill ar hyd llinell hen ffordd balmantog, y credid ei bod yn rhedeg o orsaf ar Ieithon yng Nghwm, ym mhlwyf "
        "Llanfihangel Helygen. Ar yr un comin roedd saith crug, a ddaliai, pan agorwyd hwy, wrnau garw gyda lludw esgyrn "
        "dynol, a ger yr eglwys roedd hen waith plwm, Rhufeinig yn ôl y gred, gyda siafft y dywedid ei bod yn 300 troedfedd "
        "o ddyfnder.[[cite:f13a-lewis-llandrindod]] Credai Lewis mai’r Rhufeiniaid efallai a ddarganfu rinwedd y ffynhonnau "
        "gyntaf, felly gall mai hanes y sba yw’r hanes hynaf yn y dref.[[cite:f13a-lewis-llandrindod]]",
    ],
)

# ---------- Mabinogi trail ----------
_c("f13a-guest-pwyll", ("Guest, The Mabinogion", "Guest, The Mabinogion"),
   "Pwyll Prince of Dyfed: the mound called Gorsedd Arberth", _GUEST,
   ("Pwyll was at Narberth, his chief palace, where a feast had been prepared, and after the first meal he went to "
    "the top of a mound above the palace called Gorsedd Arberth; one of the court said that whoever sat upon it could "
    "not go thence without receiving wounds or blows or else seeing a wonder; Pwyll sat upon it, and they saw a lady "
    "on a pure white horse of large size, with a garment of shining gold, coming along the highway that led from the "
    "mound, at a slow and even pace.",
    "Roedd Pwyll yn Arberth, ei brif lys, lle paratowyd gwledd, ac wedi’r pryd cyntaf aeth i ben twmpath uwchben y llys "
    "a elwid Gorsedd Arberth; dywedodd un o’r llys na allai pwy bynnag a eisteddai arno fynd oddi yno heb gael clwyfau "
    "neu ergydion neu weld rhyfeddod; eisteddodd Pwyll arno, a gwelsant arglwyddes ar farch claerwyn mawr, gyda gwisg o "
    "aur disglair, yn dod ar hyd y briffordd a arweiniai o’r orsedd, yn araf a gwastad ei cherddediad."),
   _GURL)
_c("f13a-guest-branwen", ("Guest, The Mabinogion", "Guest, The Mabinogion"),
   "Branwen the Daughter of Llŷr: Harlech, Gwales and Aber Alaw", _GUEST,
   ("Bendigeidfran bade them cut off his head and bear it to the White Mount in London, saying that in Harlech they "
    "would be feasting seven years, with the birds of Rhiannon singing to them, and at Gwales in Penfro fourscore "
    "years, with the head uncorrupted, until they opened the door towards Aber Henfelen and Cornwall; the seven came "
    "to land at Aber Alaw in Talebolion, where Branwen looked towards Ireland and the Island of the Mighty, said that two "
    "islands had been destroyed because of her, and her heart broke; they made her a four-sided grave on the banks of the Alaw; at Gwales they found a fair and regal spot "
    "overlooking the ocean with a spacious hall, two of its doors open and the third, towards Cornwall, closed; there "
    "they stayed fourscore years, remembering no sorrow, and it was called the Entertaining of the Noble Head; going on towards Harlech the seven met a multitude of men and women who told them that Caswallawn son of Beli had conquered the Island of the Mighty and was crowned king in London, and that Caradawg son of Brân and six of the seven men left with him had been overcome, Caswallawn wearing the Veil of Illusion so that only the sword could be seen.",
    "Gorchmynnodd Bendigeidfran iddynt dorri ei ben a’i ddwyn i’r Gwynfryn yn Llundain, gan ddweud y byddent yn gwledda "
    "saith mlynedd yn Harlech, gydag adar Rhiannon yn canu iddynt, a phedwar ugain mlynedd yng Ngwales ym Mhenfro, a’r "
    "pen heb lygru, nes agor y drws tuag Aber Henfelen a Chernyw; glaniodd y seithwyr yn Aber Alaw yn Nhalebolion, lle "
    "edrychodd Branwen tuag Iwerddon ac Ynys y Cedyrn, dweud bod dwy ynys wedi’u difetha o’i hachos, a thorrodd ei chalon; gwnaethant iddi fedd petryal ar lan Alaw; "
    "yng Ngwales cawsant le teg brenhinol uwchben y môr gyda neuadd eang, dau o’i drysau’n agored a’r trydydd, tua "
    "Chernyw, ynghau; yno buont bedwar ugain mlynedd heb gofio dim tristwch, a’i alw’n Ysbyddaid yr Urddol Ben; wrth fynd ymlaen tua Harlech cyfarfu’r seithwyr â thyrfa o wŷr a gwragedd a ddywedodd fod Caswallon fab Beli wedi goresgyn Ynys y Cedyrn a’i goroni’n frenin yn Llundain, a bod Caradog fab Brân a chwech o’r seithwyr a adawyd gydag ef wedi’u trechu, a Chaswallon yn gwisgo’r Llen Hud fel na welid ond y cleddyf."),
   _GURL)
_c("f13a-guest-math", ("Guest, The Mabinogion", "Guest, The Mabinogion"),
   "Math the Son of Mathonwy: Llech Gronw on the Cynfael", _GUEST,
   ("When none of Gronw’s men would stand the blow in his stead they were called, from then on, the third disloyal tribe; Gronw and Llew went to the banks of the river Cynfael, and Gronw asked leave to place between himself and the "
    "blow the slab he saw on the river’s bank; Llew granted it, and his spear pierced the slab and Gronw too; ‘there is "
    "still the slab on the bank of the river Cynvael, in Ardudwy, having the hole through it. And therefore is it even "
    "now called Llech Gronw’; Llew took the land again, governed it prosperously, and was afterwards lord over Gwynedd.",
    "Pan wrthododd gwŷr Gronw dderbyn yr ergyd yn ei le fe’u galwyd o hynny ymlaen y drydedd osgordd anffyddlon; aeth Gronw a Llew i lannau afon Cynfael, a gofynnodd Gronw am gael gosod rhyngddo a’r ergyd y llech a welai ar lan "
    "yr afon; caniataodd Llew hynny, ac aeth ei waywffon drwy’r llech a thrwy Ronw hefyd; mae’r llech ar lan afon "
    "Cynfael yn Ardudwy o hyd, a’r twll drwyddi, ac felly fe’i gelwir hyd heddiw yn Llech Gronw; cymerodd Llew’r wlad "
    "eilwaith, ei llywodraethu’n llwyddiannus, a bu wedyn yn arglwydd ar Wynedd."),
   _GURL)

ADD["trail:mabinogi"] = dict(
    en=[
        "## Gorsedd Arberth",
        "The books kept the words, but the land keeps the places, and a walker can still follow the Four Branches from "
        "one end of Wales to the other. The First Branch begins at Arberth, Narberth, the chief court of Pwyll, prince of "
        "Dyfed. After a feast there Pwyll climbed a mound above his court called Gorsedd Arberth. One of his men told him "
        "that whoever sat on it would not leave without wounds or blows, or else without seeing a wonder. Pwyll sat "
        "down, and along the highway from the mound came a lady on a great white horse, in a garment of shining gold, "
        "riding at a slow and even pace.[[cite:f13a-guest-pwyll]] So the story of Rhiannon begins on a hill above "
        "the chief court of Dyfed.",
        "## Harlech and Gwales",
        "The Second Branch moves to the north and to the sea. Bendigeidfran, at the end of the war in Ireland, told his men to cut off "
        "his head and carry it to the White Mount in London. On the way, he said, they would feast for seven years in "
        "Harlech while the birds of Rhiannon sang to them, and then for fourscore years at Gwales in Penfro, with the head "
        "as good company as ever, until they opened the door that looked towards Aber Henfelen and Cornwall.[[cite:"
        "f13a-guest-branwen]]",
        "At Gwales they found a fair and royal place above the ocean, with a great hall. Two of its doors stood open, "
        "but the third, towards Cornwall, was shut. There they stayed fourscore years and remembered no sorrow at all, "
        "and the time was called the Entertaining of the Noble Head.[[cite:f13a-guest-branwen]] Harlech in Ardudwy and "
        "Gwales in Penfro, the two halls of that long feast, lie on opposite shores of Cardigan Bay.",
        "## Branwen’s Grave on the Alaw",
        "Before they reached Harlech, the seven who carried the head came ashore at Aber Alaw in Talebolion, in Ynys "
        "Môn, with Branwen among them. She looked towards Ireland and towards the Island of the Mighty, grieved that two "
        "islands had been laid waste because of her, and her heart broke. They made her a four-sided grave and buried "
        "her on the banks of the Alaw. When the seven went on, a crowd of men and women met them with grave news: Caswallawn son of Beli had conquered the Island of the Mighty and was crowned king in London, and Caradawg son of Brân, left to guard the island, had been overcome by a foe wearing the Veil of Illusion, so that only the sword could be seen.[[cite:f13a-guest-branwen]] It is the one stop on this trail where the book "
        "leaves a grave, not a hall or a court.",
        "## Llech Gronw in Ardudwy",
        "The Fourth Branch ends in Ardudwy, among the hills inland from Harlech. When none of Gronw’s men would take the blow in their lord’s place, the book says, they were called the third disloyal tribe from that day on. Llew Llaw Gyffes and Gronw Pebyr met on "
        "the banks of the river Cynfael, and Gronw asked leave to set a stone slab from the riverbank between himself "
        "and the blow. Llew allowed it, and his spear went through the slab and through Gronw too. The book says that "
        "the slab was still there on the bank of the Cynfael, with the hole through it, and that for this reason it was "
        "called Llech Gronw. Llew took back his land, ruled it well, and became lord over Gwynedd.[[cite:"
        "f13a-guest-math]]",
        "So the Four Branches run from a mound in Dyfed to a stone in Ardudwy, and every stop on this trail is a real "
        "place in Wales that the first hearers of these stories knew.",
    ],
    cy=[
        "## Gorsedd Arberth",
        "Cadwodd y llyfrau’r geiriau, ond y tir sy’n cadw’r lleoedd, a gall cerddwr ddilyn y Pedair Cainc o hyd o un pen i "
        "Gymru i’r llall. Dechreua’r Gainc Gyntaf yn Arberth, prif lys Pwyll, pendefig Dyfed. Wedi gwledd yno dringodd Pwyll "
        "dwmpath uwchben ei lys a elwid Gorsedd Arberth. Dywedodd un o’i wŷr wrtho na fyddai pwy bynnag a eisteddai arno yn "
        "ymadael heb glwyfau neu ergydion, neu heb weld rhyfeddod. Eisteddodd Pwyll, ac ar hyd y briffordd o’r orsedd daeth "
        "arglwyddes ar farch mawr claerwyn, mewn gwisg o aur disglair, yn marchogaeth yn araf a gwastad.[[cite:"
        "f13a-guest-pwyll]] Felly mae hanes Rhiannon yn dechrau ar fryn uwchben "
        "prif lys Dyfed.",
        "## Harlech a Gwales",
        "Symuda’r Ail Gainc i’r gogledd ac at y môr. Ar ddiwedd y rhyfel yn Iwerddon gorchmynnodd Bendigeidfran i’w wŷr dorri ei "
        "ben a’i gludo i’r Gwynfryn yn Llundain. Ar y ffordd, meddai, byddent yn gwledda saith mlynedd yn Harlech tra canai "
        "adar Rhiannon iddynt, ac yna bedwar ugain mlynedd yng Ngwales ym Mhenfro, a’r pen yn gwmni cystal ag erioed, nes "
        "iddynt agor y drws a edrychai tuag Aber Henfelen a Chernyw.[[cite:f13a-guest-branwen]]",
        "Yng Ngwales cawsant le teg a brenhinol uwchben y môr, gyda neuadd fawr. Roedd dau o’i drysau’n agored, ond roedd y "
        "trydydd, tua Chernyw, ynghau. Yno buont bedwar ugain mlynedd heb gofio dim tristwch o gwbl, a galwyd yr amser yn "
        "Ysbyddaid yr Urddol Ben.[[cite:f13a-guest-branwen]] Mae Harlech yn Ardudwy a Gwales ym "
        "Mhenfro, dwy neuadd y wledd hir honno, ar lannau gyferbyn Bae Ceredigion.",
        "## Bedd Branwen ar lan Alaw",
        "Cyn cyrraedd Harlech, glaniodd y seithwyr a gludai’r pen yn Aber Alaw yn Nhalebolion, ym Môn, a Branwen yn eu plith. "
        "Edrychodd tuag Iwerddon a thuag Ynys y Cedyrn, galarodd fod dwy ynys wedi’u difetha o’i hachos hi, a thorrodd ei "
        "chalon. Gwnaethant iddi fedd petryal a’i chladdu ar lan Alaw. Pan aeth y seithwyr ymlaen, cyfarfu tyrfa o wŷr a gwragedd â hwy â newyddion trist: roedd Caswallon fab Beli wedi goresgyn Ynys y Cedyrn a’i goroni’n frenin yn Llundain, a Charadog fab Brân, a adawyd i warchod yr ynys, wedi’i drechu gan elyn yn gwisgo’r Llen Hud, fel na welid ond y cleddyf.[[cite:f13a-guest-branwen]] Dyma’r unig arhosfan ar y daith hon lle mae’r llyfr "
        "yn gadael bedd, nid neuadd na llys.",
        "## Llech Gronw yn Ardudwy",
        "Daw’r Bedwaredd Gainc i ben yn Ardudwy, ymhlith y bryniau y tu mewn i Harlech. Pan wrthododd gwŷr Gronw dderbyn yr ergyd yn lle eu harglwydd, medd y llyfr, fe’u galwyd yn drydedd osgordd anffyddlon o’r dydd hwnnw ymlaen. Cyfarfu Lleu Llaw Gyffes a Gronw "
        "Pebyr ar lan afon Cynfael, a gofynnodd Gronw am gael gosod llech o lan yr afon rhyngddo a’r ergyd. Caniataodd Lleu "
        "hynny, ac aeth ei waywffon drwy’r llech a thrwy Ronw hefyd. Dywed y llyfr fod y llech yno o hyd ar lan Cynfael, a’r "
        "twll drwyddi, ac mai am hynny y’i gelwid yn Llech Gronw. Cymerodd Lleu ei wlad yn ôl, ei llywodraethu’n dda, a dod "
        "yn arglwydd ar Wynedd.[[cite:f13a-guest-math]]",
        "Felly mae’r Pedair Cainc yn rhedeg o dwmpath yn Nyfed i garreg yn Ardudwy, ac mae pob arhosfan ar y daith hon yn "
        "lle go iawn yng Nghymru a adwaenai gwrandawyr cyntaf yr hanesion hyn.",
    ],
)

# ---------- Holywell ----------
_c("f13a-lewis-holywell", _SL, "Holywell (Treffynnon)", _LEWIS,
   ("In 1150 Ranulf, earl of Chester, and Madog ap Maredudd, prince of Powys, invaded the lands of Owain Gwynedd, who "
    "met them at Counsyllt (Coleshill), gave battle and won a brilliant victory over larger numbers; in 1157 Owain "
    "took post at Basingwerk against Henry II, and the English passing through a narrow defile at Coleshill were "
    "attacked from the woods and thrown into disorder; Henry fled, Eustace Fitz-John and Robert de Courcy were slain, "
    "and the earl of Essex threw down the standard, until the king lifted his visor and rallied his men; Henry "
    "restored the castle of Basingwerk, which the Welsh twice assaulted, the second time in 1158, and in 1165 Owain "
    "Gwynedd defeated the garrison and destroyed the castle so completely that no trace remains, which helped win back "
    "the coastal parts of Flintshire; Giraldus, who lodged a night at Basingwerk in 1188, calls the house ‘Cellula de "
    "Basingwerk’; under Edward I the abbey became mitred and its abbot was summoned to five parliaments; Pope Martin V "
    "gave it indulgences for pilgrims; its revenue at the Dissolution was £157 15s 2d; James II, the last pilgrim of "
    "royal lineage, came on 29 August 1686; the stream drove eleven mills; in 1777 Mr Smalley brought in cotton "
    "spinning with a mill like Arkwright’s at Cromford; a Lancashire company built the Upper Mill in 1783 (12,218 "
    "spindles), the Lower Mill in 1787 (7,492) and the Crescent Mill in 1791 (8,286), spinning on average 26,096 pounds "
    "of cotton thread a week and employing nearly 1,000 people; the Parys Mining Company built a mill for rolling "
    "sheet copper in 1781 and the Hammer Mill in 1783, making copper vessels for the sugar works of the West Indies; "
    "copper bolts for ship-building were first invented here, and the royal dockyards were supplied with copper "
    "sheathing; the Meadow Mill of 1788 made copper cylinders for printing muslins, and a mill for drawing copper wire "
    "for nails and spikes followed in 1806.",
    "Yn 1150 goresgynnodd Ranulf, iarll Caer, a Madog ap Maredudd, tywysog Powys, diroedd Owain Gwynedd, a’u cyfarfu yng "
    "Nghounsyllt (Coleshill), rhoi brwydr ac ennill buddugoliaeth ddisglair ar luoedd mwy; yn 1157 gwersyllodd Owain yn "
    "Ninas Basing yn erbyn Harri II, ac ymosodwyd o’r coed ar y Saeson wrth iddynt fynd drwy gwm cul yng Nghounsyllt a’u "
    "taflu i anhrefn; ffodd Harri, lladdwyd Eustace Fitz-John a Robert de Courcy, a thaflodd iarll Essex y faner i lawr, "
    "nes i’r brenin godi ei helm ac adfywio ei wŷr; adferodd Harri gastell Dinas Basing, a ymosodwyd arno ddwywaith gan y "
    "Cymry, yr ail dro yn 1158, ac yn 1165 trechodd Owain Gwynedd y garsiwn a dinistrio’r castell mor llwyr fel nad oes "
    "olion ar ôl, a helpodd hynny adennill rhannau arfordirol sir y Fflint; galwodd Gerallt, a letyodd noson yn Ninas "
    "Basing yn 1188, y tŷ yn ‘Cellula de Basingwerk’; dan Edward I daeth yr abaty’n feitrog a gwysiwyd ei abad i bum "
    "senedd; rhoddodd y Pab Martin V faddeuebau i bererinion; ei incwm adeg y Diddymu oedd £157 15s 2c; daeth Iago II, y "
    "pererin olaf o waed brenhinol, ar 29 Awst 1686; gyrrai’r nant un ar ddeg o felinau; yn 1777 dygodd Mr Smalley "
    "nyddu cotwm i’r lle gyda melin fel un Arkwright yn Cromford; cododd cwmni o Swydd Gaerhirfryn y Felin Uchaf yn 1783 "
    "(12,218 o werthydau), y Felin Isaf yn 1787 (7,492) a Melin y Cilgant yn 1791 (8,286), gan nyddu ar gyfartaledd "
    "26,096 pwys o edau gotwm yr wythnos a chyflogi bron 1,000 o bobl; cododd Cwmni Mwyngloddio Parys felin i rolio "
    "llenni copr yn 1781 a’r Felin Forthwyl yn 1783, yn gwneud llestri copr i weithiau siwgr India’r Gorllewin; dyfeisiwyd "
    "bolltau copr i adeiladu llongau yma gyntaf, a chafodd iardiau llongau’r brenin orchudd copr oddi yma; gwnâi Melin y "
    "Ddôl, 1788, silindrau copr i argraffu mwslin, a dilynodd melin i dynnu gwifren gopr at hoelion a phigau yn 1806."),
   _BHO + "pp430-440")

ADD["town:town-holywell"] = dict(
    en=[
        "## Owain Gwynedd at Coleshill",
        "The monks of Basingwerk lived on a border that was fought over again and again, and the parish of Holywell saw "
        "two of the great victories of Owain Gwynedd. In 1150 Ranulf, earl of Chester, and Madog ap Maredudd, prince of "
        "Powys, invaded Owain’s lands. He came into Flintshire to stop them, met them at Counsyllt, Coleshill, near the "
        "eastern part of the parish, and gave battle. Though they outnumbered him, he won a brilliant victory, and few of "
        "his enemies escaped except those whose horses were swift enough.[[cite:f13a-lewis-holywell]]",
        "In 1157 Henry II came against Gwynedd in person, and Owain again took his stand at Basingwerk. He would not be "
        "drawn into open battle. As the English passed through a long narrow defile at Coleshill, the Cymry rushed on "
        "them from the woods and threw them into the greatest disorder. Eustace Fitz-John and Robert de Courcy were "
        "slain, and when a rumour spread that the king himself was dead, the earl of Essex threw down the royal standard. "
        "Only when Henry lifted the visor of his helmet to show his face did his army rally.[[cite:"
        "f13a-lewis-holywell]]",
        "## The Castle Owain Threw Down",
        "After that day Henry rebuilt the castle at Basingwerk and left it strongly held, to cover his marches into "
        "Wales. The Cymry attacked it twice, the second time in 1158, and the garrison was made stronger still. But in "
        "1165 Owain Gwynedd defeated the garrison and destroyed the castle so completely that, by 1849, not a trace of "
        "it could be seen, and his victory helped to win back the coastlands of Flintshire.[[cite:f13a-lewis-holywell]]",
        "## Abbots and Pilgrims",
        "Gerald of Wales lodged a night at Basingwerk in 1188 and called it ‘Cellula de Basingwerk’, the little cell. "
        "Under Edward I it became a mitred abbey, and its abbot was summoned to five parliaments. In the reign of Henry "
        "V, Pope Martin V gave the abbey pardons and indulgences for the pilgrims who came to the well, and the house "
        "flourished until the Dissolution, when its yearly income was reckoned at £157 15s 2d. King James II "
        "visited St Winefride’s shrine on 29 August 1687.[[cite:f13a-lewis-holywell,f25a-ku-winefride]]",
        "## Cotton, Copper and the Navy",
        "The same strong stream that had turned the monks’ corn mill drove the town into the age of machines. In its "
        "short run to the Dee it once worked eleven mills. In 1777 Mr Smalley brought cotton spinning to Holywell, with "
        "a mill like the one Sir Richard Arkwright had built at Cromford. A company from Lancashire then built the Upper "
        "Mill in 1783, with 12,218 spindles, the Lower Mill in 1787 and the Crescent Mill in 1791. Together they spun "
        "about 26,096 pounds of cotton thread a week and gave work to nearly a thousand people.[[cite:"
        "f13a-lewis-holywell]]",
        "Copper came too. In 1781 the Parys Mining Company built a mill "
        "here for rolling sheet copper, and in 1783 the Hammer Mill, which made copper pans of every kind, above all the "
        "great vessels used to boil sugar in the West Indies. The copper bolts used in ship-building were first invented "
        "here, and the royal dockyards were supplied with copper sheathing from Holywell. The Meadow Mill of 1788 made "
        "engraved copper cylinders for printing muslins, and in 1806 a mill began drawing copper wire for nails and "
        "spikes.[[cite:f13a-lewis-holywell]] So the water of Gwenfrewi’s well, which pilgrims had come so far to bathe "
        "in, helped to sheathe the ships of a navy.",
    ],
    cy=[
        "## Owain Gwynedd yng Nghounsyllt",
        "Roedd mynaich Dinas Basing yn byw ar ffin yr ymladdwyd drosti dro ar ôl tro, a gwelodd plwyf Treffynnon ddwy o "
        "fuddugoliaethau mawr Owain Gwynedd. Yn 1150 goresgynnodd Ranulf, iarll Caer, a Madog ap Maredudd, tywysog Powys, "
        "diroedd Owain. Daeth yntau i sir y Fflint i’w hatal, eu cyfarfod yng Nghounsyllt, ger rhan ddwyreiniol y plwyf, a "
        "rhoi brwydr. Er eu bod yn fwy niferus nag ef, enillodd fuddugoliaeth ddisglair, ac ychydig o’i elynion a ddihangodd "
        "ond y rhai yr oedd eu meirch yn ddigon cyflym.[[cite:f13a-lewis-holywell]]",
        "Yn 1157 daeth Harri II ei hun yn erbyn Gwynedd, a safodd Owain eto yn Ninas Basing. Ni fynnai gael ei dynnu i frwydr "
        "agored. Wrth i’r Saeson fynd drwy gwm hir a chul yng Nghounsyllt, rhuthrodd y Cymry arnynt o’r coed a’u taflu i’r "
        "anhrefn mwyaf. Lladdwyd Eustace Fitz-John a Robert de Courcy, a phan aeth si ar led fod y brenin ei hun wedi marw, "
        "taflodd iarll Essex faner y brenin i lawr. Dim ond pan gododd Harri wyneb ei helm i ddangos ei wyneb yr adfywiodd "
        "ei fyddin.[[cite:f13a-lewis-holywell]]",
        "## Y castell a fwriodd Owain i lawr",
        "Wedi’r dydd hwnnw ailgododd Harri’r castell yn Ninas Basing a’i adael dan warchodlu cryf, i ddiogelu ei deithiau i "
        "Gymru. Ymosododd y Cymry arno ddwywaith, yr ail dro yn 1158, a chryfhawyd y garsiwn eto. Ond yn 1165 trechodd Owain "
        "Gwynedd y garsiwn a dinistrio’r castell mor llwyr fel nad oedd, erbyn 1849, ddim olion ohono i’w gweld, a helpodd ei "
        "fuddugoliaeth i adennill tiroedd arfordirol sir y Fflint.[[cite:f13a-lewis-holywell]]",
        "## Abadau a phererinion",
        "Letyodd Gerallt Gymro noson yn Ninas Basing yn 1188 a’i alw’n ‘Cellula de Basingwerk’, y gell fechan. Dan Edward I "
        "daeth yn abaty meitrog, a gwysiwyd ei abad i bum senedd. Yn oes Harri V rhoddodd y Pab Martin V bardynau a "
        "maddeuebau i’r abaty ar gyfer y pererinion a ddeuai i’r ffynnon, a ffynnodd y tŷ hyd y Diddymu, pan gyfrifwyd ei "
        "incwm blynyddol yn £157 15s 2c. Ymwelodd y Brenin Iago II â chysegrfa Gwenfrewi ar 29 Awst 1687.[[cite:"
        "f13a-lewis-holywell,f25a-ku-winefride]]",
        "## Cotwm, copr a’r llynges",
        "Gyrrodd yr un nant gref a droesai felin ŷd y mynaich y dref i oes y peiriannau. Yn ei thaith fer i’r Ddyfrdwy bu "
        "unwaith yn gweithio un ar ddeg o felinau. Yn 1777 dygodd Mr Smalley nyddu cotwm i Dreffynnon, gyda melin fel yr un "
        "a gododd Syr Richard Arkwright yn Cromford. Yna cododd cwmni o Swydd Gaerhirfryn y Felin Uchaf yn 1783, gyda 12,218 "
        "o werthydau, y Felin Isaf yn 1787 a Melin y Cilgant yn 1791. Rhyngddynt nyddent tua 26,096 pwys o edau gotwm yr "
        "wythnos a rhoi gwaith i bron fil o bobl.[[cite:f13a-lewis-holywell]]",
        "Daeth copr hefyd. Yn 1781 cododd Cwmni Mwyngloddio Parys felin yma i "
        "rolio llenni copr, ac yn 1783 y Felin Forthwyl, a wnâi lestri copr o bob math, yn anad dim y llestri mawr a "
        "ddefnyddid i ferwi siwgr yn India’r Gorllewin. Dyfeisiwyd y bolltau copr a ddefnyddid i adeiladu llongau yma gyntaf, "
        "a chafodd iardiau llongau’r brenin orchudd copr o Dreffynnon. Gwnâi Melin y Ddôl, 1788, silindrau copr wedi’u "
        "hysgythru i argraffu mwslin, ac yn 1806 dechreuodd melin dynnu gwifren gopr at hoelion a phigau.[[cite:"
        "f13a-lewis-holywell]] Felly helpodd dŵr ffynnon Gwenfrewi, y daethai pererinion mor bell i ymdrochi ynddo, i "
        "orchuddio llongau llynges.",
    ],
)

# ---------- Morriston ----------
_dwb("f13a-dwb-wedwards", "EDWARDS, WILLIAM (1719–1789), Independent minister, and architect", "Edward Ivor Williams",
     "Born at Tŷ Canol, Groes-wen, in Eglwysilan parish, christened 8 February 1719; he lived at Bryn-tail until his "
     "death on 7 August 1789 and was buried at Eglwysilan; he began preaching at about 22, and a meeting-house was "
     "built at Groes-wen in 1743; the church became Independent in 1745 and he was its pastor until his death; best "
     "remembered as architect of Pontypridd bridge, whose unique design and rare beauty brought him lasting fame; in "
     "1746 he contracted to build a bridge there and after four attempts (1746–54) succeeded, lightening the haunches "
     "with three round holes in each; he also built bridges at Usk, Pontardawe, Betws, Dolauhirion, Wychtree, Aberavon "
     "and Glasbury; three of his sons, Thomas, David and Edward, became bridge-builders, and Thomas and David built "
     "Newport bridge, finished in 1801.",
     "Ganed yn Nhŷ Canol, Groes-wen, ym mhlwyf Eglwysilan, a’i fedyddio 8 Chwefror 1719; bu’n byw ym Mryn-tail hyd ei "
     "farw ar 7 Awst 1789 a’i gladdu yn Eglwysilan; dechreuodd bregethu tua 22 oed, a chodwyd tŷ cwrdd yng Ngroes-wen yn "
     "1743; aeth yr eglwys yn Annibynnol yn 1745 a bu’n weinidog arni hyd ei farw; cofir ef yn bennaf fel pensaer pont "
     "Pontypridd, a enillodd iddo enwogrwydd parhaol am ei chynllun unigryw a’i harddwch prin; yn 1746 ymgymerodd â chodi "
     "pont yno ac wedi pedwar cynnig (1746–54) llwyddodd, gan ysgafnhau’r ysgwyddau â thri thwll crwn ym mhob un; cododd "
     "bontydd hefyd ym Mrynbuga, Pontardawe, Betws, Dolauhirion, Wychtree, Aberafan a’r Clas-ar-Wy; aeth tri o’i feibion, "
     "Thomas, David ac Edward, yn adeiladwyr pontydd, a chododd Thomas a David bont Casnewydd, a orffennwyd yn 1801.",
     "s-EDWA-WIL-1719")
_dwb("f13a-dwb-rmorris", "MORRIS, ROBERT (died 1768), industrialist", "R. T. Jenkins",
     "Son of Robert Morris of Bishop’s Castle and Cleobury Mortimer; in business in North Wales, he married Margaret "
     "Jenkins of Machynlleth and moved to Tredegar; in 1727 he joined Richard Lockwood and Edward Gibbon, grandfather of "
     "the historian, in buying a copper works at Landore (Glandŵr); of his three daughters Margaret married Noel Francis "
     "Desenfans, art collector, and Bridget married into the Lockwood family; his elder son Robert went up to Oriel "
     "College, Oxford, in 1760 and was called to the Bar in 1767, pleading in the Great Sessions in South Wales; Sir John "
     "Morris, the second son, born 15 July 1745, was made a baronet in 1806.",
     "Mab Robert Morris o Bishop’s Castle a Cleobury Mortimer; mewn busnes yng Ngogledd Cymru, priododd Margaret Jenkins "
     "o Fachynlleth a symud i Dredegar; yn 1727 ymunodd â Richard Lockwood ac Edward Gibbon, taid yr hanesydd, i brynu "
     "gwaith copr yng Nglandŵr; o’i dair merch priododd Margaret Noel Francis Desenfans, casglwr celf, a phriododd Bridget "
     "i deulu Lockwood; aeth ei fab hynaf Robert i Goleg Oriel, Rhydychen, yn 1760 a’i alw i’r Bar yn 1767, gan ddadlau "
     "yn y Sesiwn Fawr yn Ne Cymru; gwnaed Syr John Morris, yr ail fab, a aned 15 Gorffennaf 1745, yn farwnig yn 1806.",
     "s-MORR-ROB-1768")
_c("f13a-lewis-morriston", _SL, "Morriston", _LEWIS,
   ("A chapelry in the parish and hundred of Llangyfelach, two miles from Swansea, of recent origin, named from its "
    "founder Sir John Morris, who built it for the people of the copper works and collieries; on the western bank of "
    "the Tawe, navigable for sloops of small burden, with the Swansea canal close by for carrying the minerals to the "
    "port; its ranges of buildings laid out with great regularity after a plan by Mr W. Edwards, designed about 1768, "
    "for regular streets should it become a town; a perpetual curacy worth £85 a year in the gift of Sir John Morris, "
    "a neat chapel, places of worship for dissenters, a National day and Sunday school; within the borough of Swansea.",
    "Capeliaeth ym mhlwyf a chantref Llangyfelach, ddwy filltir o Abertawe, yn newydd, wedi’i henwi ar ôl ei sylfaenydd "
    "Syr John Morris, a’i cododd i bobl y gwaith copr a’r glofeydd; ar lan orllewinol Tawe, y gallai sloopau bychain "
    "hwylio arni, gyda chamlas Abertawe gerllaw i gludo’r mwynau i’r porthladd; ei rhesi o adeiladau wedi’u gosod yn "
    "rheolaidd iawn yn ôl cynllun gan Mr W. Edwards, tua 1768, ar gyfer strydoedd rheolaidd pe deuai’n dref; curadiaeth "
    "barhaol werth £85 y flwyddyn yn rhodd Syr John Morris, capel twt, addoldai i’r anghydffurfwyr, ysgol ddyddiol "
    "Genedlaethol ac ysgol Sul; o fewn bwrdeistref Abertawe."),
   _BHO + "pp238-242")
_c("f13a-cof-morriston", ("Coflein", "Coflein"), "Morriston Planned Town (NPRN 300019)", ("RCAHMW, Coflein", "CBHC, Coflein"),
   ("Morriston was laid out on a grid plan in the 1780s by William Edwards; building of the houses began in the early "
    "1790s, and by 1796 there were said to be 141 dwellings. The town has been almost wholly rebuilt; two houses of the "
    "first period survive, at 91A Woodfield Street and 35 Morfydd Street.",
    "Gosodwyd Treforys allan ar gynllun grid yn yr 1780au gan William Edwards; dechreuwyd codi’r tai ar ddechrau’r "
    "1790au, ac erbyn 1796 dywedid bod 141 o anheddau yno. Mae’r dref wedi’i hailgodi bron yn llwyr; erys dau dŷ o’r "
    "cyfnod cyntaf, yn 91A Woodfield Street a 35 Morfydd Street."),
   "https://coflein.gov.uk/en/site/300019")
_dwb("f13a-dwb-gwyrosydd", "JAMES, DANIEL (Gwyrosydd; 1847–1920), poet", "David Myrddin Lloyd",
     "Born 13 January 1847 at Tre-boeth, Swansea, son of a stonemason; his parents belonged to Mynydd-bach Independent "
     "church, subject of many of his poems; he became a puddler at the Morriston ironworks and later worked at the "
     "Landore tinplate works; he learnt the rules of verse from the textbook of Dafydd Morgannwg and took the name "
     "Gwyrosydd at his suggestion; when the Landore works closed he worked at Tredegar, Dowlais, Blaengarw and for "
     "twenty years Mountain Ash; he returned to Morriston in 1918 to live with his daughter and son-in-law, died there "
     "11 March 1920 and was buried at Mynydd-bach; his collections include Caniadau Gwyrosydd (1892), which holds the "
     "very popular hymn ‘Calon Lân’; a memorial tablet was placed on Tre-boeth Public Hall in 1936.",
     "Ganed 13 Ionawr 1847 yn Nhre-boeth, Abertawe, mab saer maen; perthynai ei rieni i eglwys Annibynnol Mynydd-bach, "
     "testun llawer o’i gerddi; aeth yn bwdler yng ngwaith haearn Treforys ac wedyn yng ngwaith tun Glandŵr; dysgodd "
     "reolau cerdd o werslyfr Dafydd Morgannwg a chymryd yr enw Gwyrosydd ar ei awgrym; pan gaeodd gwaith Glandŵr "
     "gweithiodd yn Nhredegar, Dowlais, Blaengarw ac am ugain mlynedd yn Aberpennar; dychwelodd i Dreforys yn 1918 i fyw "
     "gyda’i ferch a’i fab-yng-nghyfraith, bu farw yno 11 Mawrth 1920 a’i gladdu ym Mynydd-bach; ymhlith ei gasgliadau "
     "mae Caniadau Gwyrosydd (1892), sy’n cynnwys yr emyn poblogaidd iawn ‘Calon Lân’; gosodwyd tabled goffa ar Neuadd "
     "Gyhoeddus Tre-boeth yn 1936.",
     "s-JAME-DAN-1847")

ADD["town:town-morriston"] = dict(
    en=[
        "## The Builder from Groes-wen",
        "The choir sang in streets that had been planned on paper by one of the most famous builders in Wales. William "
        "Edwards was born at Tŷ Canol, Groes-wen, in the parish of Eglwysilan, and christened on 8 February 1719. He "
        "began to preach when he was about twenty-two, and when the congregation at Groes-wen became an Independent "
        "church in 1745 he became its minister, and stayed its minister until he died on 7 August 1789.[[cite:"
        "f13a-dwb-wedwards]]",
        "He is best remembered for the bridge at Pontypridd. He took on the work in 1746, and it took him four attempts, "
        "until 1754, before he succeeded: in the end he lightened the arch by piercing each end of it with three round "
        "holes. Its unique design and rare beauty brought him lasting fame. He built bridges too at Usk, Pontardawe, "
        "Aberavon, Glasbury and elsewhere, and three of his sons became bridge-builders after him; two of them built "
        "the bridge at Newport, finished in 1801.[[cite:f13a-dwb-wedwards]]",
        "## A Town Planned for Work",
        "Samuel Lewis, in 1849, saw what Edwards had planned. The village stood on the western bank of the Tawe, which "
        "small sloops could sail up from Swansea, and the Swansea canal ran close by, so that the copper and coal could go "
        "easily down to the port. Its rows of houses had been laid out with great regularity, to a plan by Mr W. Edwards "
        "made about 1768, so that the streets would be ready if the place one day grew into a town.[[cite:"
        "f13a-lewis-morriston]] The plan came first: the streets of the grid were laid out in the 1780s, the first houses "
        "went up in the early 1790s, and by 1796 there were said to be 141 homes. Two houses of that first town still stand, "
        "at 91A Woodfield Street and 35 Morfydd Street.[[cite:f13a-cof-morriston]]",
        "By then it had a neat chapel of ease, whose living was in the gift of Sir John Morris, places of worship for the "
        "dissenters, and a National day and Sunday school, and it lay within the borough of Swansea.[[cite:"
        "f13a-lewis-morriston]]",
        "## Where the Morrises Came From",
        "The family who gave the town its name had come a long way. Robert Morris was the son of Robert Morris of "
        "Bishop’s Castle and Cleobury Mortimer. He went into business in North Wales, married Margaret Jenkins of "
        "Machynlleth, and moved to Tredegar before he came to the Tawe in 1727, as partner of Richard Lockwood and of "
        "Edward Gibbon, grandfather of the historian.[[cite:f13a-dwb-rmorris]]",
        "His elder son Robert went up to Oriel College, Oxford, in 1760, was called to the Bar in 1767 and pleaded in "
        "the Great Sessions of South Wales. His daughter Margaret married Noel Francis Desenfans, the art collector, and "
        "Bridget married into the Lockwood family. The second son, John, born on 15 July 1745, was the builder of "
        "Morriston.[[cite:f13a-dwb-rmorris]]",
        "## The Poet of Calon Lân",
        "The works that the Morrises began went on giving the town its life for more than a century, and one of the men "
        "who worked in them gave Wales one of its best-loved hymns. Daniel James was born at Tre-boeth on 13 January "
        "1847, the son of a stonemason, and his parents belonged to the Independent church of Mynydd-bach, which he "
        "praised in many poems. He became a puddler at the Morriston ironworks and later worked at the Landore tinplate "
        "works. He learnt the rules of Welsh verse from the book of Dafydd Morgannwg, and at his suggestion took the "
        "bardic name Gwyrosydd.[[cite:f13a-dwb-gwyrosydd]]",
        "His work later took him to Tredegar, Dowlais, Blaengarw and Mountain Ash, but in 1918 he came home to Morriston "
        "to live with his daughter and her husband, and he died there on 11 March 1920. His collection Caniadau "
        "Gwyrosydd, of 1892, holds the hymn ‘Calon Lân’, and the choirs of Morriston and of all Wales sing it still."
        "[[cite:f13a-dwb-gwyrosydd]]",
    ],
    cy=[
        "## Yr adeiladwr o Groes-wen",
        "Canai’r côr mewn strydoedd a gynlluniwyd ar bapur gan un o adeiladwyr enwocaf Cymru. Ganed William Edwards yn Nhŷ "
        "Canol, Groes-wen, ym mhlwyf Eglwysilan, a’i fedyddio ar 8 Chwefror 1719. Dechreuodd bregethu tua dwy ar hugain oed, "
        "a phan aeth y gynulleidfa yng Ngroes-wen yn eglwys Annibynnol yn 1745 daeth yn weinidog arni, a bu’n weinidog arni "
        "hyd ei farw ar 7 Awst 1789.[[cite:f13a-dwb-wedwards]]",
        "Cofir ef yn bennaf am y bont ym Mhontypridd. Ymgymerodd â’r gwaith yn 1746, a chymerodd bedwar cynnig iddo, hyd "
        "1754, cyn llwyddo: yn y diwedd ysgafnhaodd y bwa drwy dyllu pob pen iddo â thri thwll crwn. Enillodd ei chynllun "
        "unigryw a’i harddwch prin enwogrwydd parhaol iddo. Cododd bontydd hefyd ym Mrynbuga, Pontardawe, Aberafan, y "
        "Clas-ar-Wy a mannau eraill, a daeth tri o’i feibion yn adeiladwyr pontydd ar ei ôl; cododd dau ohonynt y bont yng "
        "Nghasnewydd, a orffennwyd yn 1801.[[cite:f13a-dwb-wedwards]]",
        "## Tref wedi’i chynllunio ar gyfer gwaith",
        "Gwelodd Samuel Lewis, yn 1849, yr hyn a gynlluniodd Edwards. Safai’r pentref ar lan orllewinol Tawe, y gallai "
        "sloopau bychain hwylio i fyny iddi o Abertawe, a rhedai camlas Abertawe gerllaw, fel y gallai’r copr a’r glo fynd "
        "yn hwylus i lawr i’r porthladd. Roedd ei rhesi o dai wedi’u gosod yn rheolaidd iawn, yn ôl cynllun gan Mr W. "
        "Edwards tua 1768, fel y byddai’r strydoedd yn barod pe tyfai’r lle ryw ddydd yn dref.[[cite:"
        "f13a-lewis-morriston]] Y cynllun a ddaeth gyntaf: gosodwyd strydoedd y grid allan yn yr 1780au, codwyd y tai "
        "cyntaf ar ddechrau’r 1790au, ac erbyn 1796 dywedid bod 141 o gartrefi yno. Mae dau dŷ o’r dref gyntaf honno yn "
        "sefyll o hyd, yn 91A Woodfield Street a 35 Morfydd Street.[[cite:f13a-cof-morriston]]",
        "Erbyn hynny roedd ganddo gapel anwes twt, a’i fywoliaeth yn rhodd Syr John Morris, addoldai i’r anghydffurfwyr, ac "
        "ysgol ddyddiol Genedlaethol ac ysgol Sul, ac roedd o fewn bwrdeistref Abertawe.[[cite:f13a-lewis-morriston]]",
        "## O Ble y Daeth y Morrisiaid",
        "Roedd y teulu a roddodd ei enw i’r dref wedi dod o bell. Mab Robert Morris o Bishop’s Castle a Cleobury Mortimer "
        "oedd Robert Morris. Aeth i fusnes yng Ngogledd Cymru, priodi Margaret Jenkins o Fachynlleth, a symud i Dredegar cyn "
        "dod at Dawe yn 1727, yn bartner i Richard Lockwood ac i Edward Gibbon, taid yr hanesydd.[[cite:f13a-dwb-rmorris]]",
        "Aeth ei fab hynaf Robert i Goleg Oriel, Rhydychen, yn 1760, ei alw i’r Bar yn 1767 a dadlau yn y Sesiwn Fawr yn Ne "
        "Cymru. Priododd ei ferch Margaret Noel Francis Desenfans, y casglwr celf, a phriododd Bridget i deulu Lockwood. Yr "
        "ail fab, John, a aned ar 15 Gorffennaf 1745, oedd adeiladydd Treforys.[[cite:f13a-dwb-rmorris]]",
        "## Bardd Calon Lân",
        "Parhaodd y gweithfeydd a ddechreuodd teulu Morris i roi bywyd i’r dref am fwy na chanrif, a rhoddodd un o’r dynion "
        "a weithiai ynddynt un o’i hemynau anwylaf i Gymru. Ganed Daniel James yn Nhre-boeth ar 13 Ionawr 1847, yn fab i "
        "saer maen, a pherthynai ei rieni i eglwys Annibynnol Mynydd-bach, a folodd mewn llawer cerdd. Aeth yn bwdler yng "
        "ngwaith haearn Treforys ac yn ddiweddarach gweithiodd yng ngwaith tun Glandŵr. Dysgodd reolau cerdd dafod o lyfr "
        "Dafydd Morgannwg, ac ar ei awgrym ef cymerodd yr enw barddol Gwyrosydd.[[cite:f13a-dwb-gwyrosydd]]",
        "Aeth ei waith ag ef wedyn i Dredegar, Dowlais, Blaengarw ac Aberpennar, ond yn 1918 daeth adref i Dreforys i fyw "
        "gyda’i ferch a’i gŵr, a bu farw yno ar 11 Mawrth 1920. Yn ei gasgliad Caniadau Gwyrosydd, 1892, mae’r emyn ‘Calon "
        "Lân’, ac mae corau Treforys a Chymru gyfan yn ei ganu o hyd.[[cite:f13a-dwb-gwyrosydd]]",
    ],
)

# ---------- First Peoples trail ----------
ADD["trail:first-peoples"] = dict(
    en=[
        "## The Red Lady’s Grave",
        "From the passage tombs of the first farmers, the trail goes back again to the oldest stop on the coast of "
        "Gower. Goat’s Hole at Paviland is a limestone cleft 22 metres deep, reached only at low tide, and it may be the "
        "richest cave in Britain for finds of the early Upper Palaeolithic, some 5,000 of them. William Buckland dug "
        "there first in 1823 and took the skeleton he found for a woman of Roman times. In 1912 William Sollas, also "
        "professor of geology at Oxford, dug again and showed that the body was a man’s, buried with worked ivory and "
        "pierced shells under red ochre.[[cite:g46-coflein-paviland,g46-ba61-paviland]]",
        "The bones tell much about him. He was a healthy young man of twenty-five to thirty, about 1.74 metres tall, "
        "and he liked seafood, gathered on a coast then some 62 miles away or fished as salmon from the old Severn. "
        "His was a ceremonial burial of a kind found across Europe in his time, and it is one of the oldest known in "
        "western Europe, about 33,000 to 34,000 years old.[[cite:g46-ba61-paviland,g46-coflein-paviland]]",
        "## The Miners of the Orme",
        "Thousands of years later, on the Great Orme above Llandudno, the people of Wales became some of the first "
        "miners in Europe. The copper ores lie in veins in limestone about 330 million years old, and the miners worked "
        "them with stone hammers, animal bones and picks of antler.[[cite:orme-geol]] The tunnels were found again in "
        "1987. Nineteen radiocarbon dates show mining from about 1700 to 900 BC, with a golden age about 1600 to 1400 "
        "BC, and more than 2,400 hammerstones and over 30,000 pieces of bone have been found. Orme copper has been "
        "traced, by its chemistry, in metalwork from Brittany to the Baltic, and for a time Britain needed no other "
        "copper, the first and only time in the Bronze Age.[[cite:orme-liv-full]]",
        "## The Mound in the Dark Grove",
        "On Ynys Môn, Bryn Celli Ddu shows how one holy place could change over the ages. About 5,000 years ago it was "
        "first a henge, with a bank, a ditch about 21 metres across and a circle of stones. Later a passage tomb was "
        "built there, of the kind found along the coast of Ireland and in Brittany, and it is the only tomb on the "
        "island set so carefully to meet the sunrise on the longest day of the year. It was dug in 1928 and 1929, and "
        "the carved Pattern Stone was found by a pit at the back of the chamber.[[cite:bcd-cadw]]",
        "## Life Behind the Ramparts",
        "By the Iron Age the people lived in strong places of their own making, and Castell Henllys, near Eglwyswrw in "
        "Pembrokeshire, lets a visitor stand inside one. It is an oval fort of about half a hectare, open only to its one "
        "approach from the north-west. Eighteen radiocarbon dates put its beginning between about 410 and 375 BC, when "
        "its west gate was a long stone-walled passage with a timber gate, a bridge and guard chambers.[[cite:"
        "henllys-atlas]]",
        "Rows of upright stones outside the defences, the chevaux de frise, were probably meant to stop chariots, and "
        "they were later buried under a new rampart. Harold Mytum, who dug here from 1980, rebuilt the roundhouses on the "
        "very places where they first stood, and in Roman times a farmstead lay beside the old fort.[[cite:henllys-ca,"
        "henllys-atlas]] From the young man of Paviland to the families of Castell Henllys, these are the first peoples "
        "of Wales, and the trail follows them across the whole land.",
    ],
    cy=[
        "## Bedd y Fonesig Goch",
        "O feddrodau cyntedd y ffermwyr cyntaf, mae’r daith yn mynd yn ôl eto at yr arhosfan hynaf ar arfordir Gŵyr. Hollt "
        "galchfaen 22 metr o ddyfnder yw Twll yr Afr ym Mhafiland, y gellir ei chyrraedd adeg trai yn unig, ac efallai mai "
        "hi yw’r ogof gyfoethocaf ym Mhrydain am ddarganfyddiadau o’r Hen Oes Gerrig Uchaf gynnar, tua 5,000 ohonynt. Cloddiodd "
        "William Buckland yno gyntaf yn 1823 a thybio mai gwraig o oes y Rhufeiniaid oedd y sgerbwd a gafodd. Yn 1912 "
        "cloddiodd William Sollas, yntau’n athro daeareg yn Rhydychen, eto a dangos mai corff dyn ydoedd, wedi’i gladdu gydag "
        "ifori wedi’i weithio a chregyn tyllog dan ocr coch.[[cite:g46-coflein-paviland,g46-ba61-paviland]]",
        "Mae’r esgyrn yn dweud llawer amdano. Gŵr ifanc iach rhwng pump ar hugain a deg ar hugain oed ydoedd, tua 1.74 metr "
        "o daldra, a hoffai fwyd môr, a gasglwyd ar arfordir a oedd tua 62 milltir i ffwrdd bryd hynny neu a ddaliwyd yn "
        "eogiaid o’r hen Hafren. Claddedigaeth seremonïol oedd ei un ef, o fath a geid ar draws Ewrop yn ei oes, ac mae’n un "
        "o’r hynaf y gwyddys amdani yng ngorllewin Ewrop, tua 33,000 i 34,000 o flynyddoedd oed.[[cite:g46-ba61-paviland,"
        "g46-coflein-paviland]]",
        "## Mwyngloddwyr y Gogarth",
        "Filoedd o flynyddoedd yn ddiweddarach, ar y Gogarth uwchben Llandudno, daeth pobl Cymru yn rhai o fwyngloddwyr "
        "cyntaf Ewrop. Gorwedd y mwynau copr mewn gwythiennau mewn calchfaen tua 330 miliwn o flynyddoedd oed, a’u gweithiodd "
        "y mwyngloddwyr â morthwylion carreg, esgyrn anifeiliaid a cheibiau corn carw.[[cite:orme-geol]] Cafwyd hyd i’r "
        "twneli eto yn 1987. Dengys pedwar dyddiad radiocarbon ar bymtheg fwyngloddio o tua 1700 hyd 900 CC, gydag oes aur "
        "tua 1600 hyd 1400 CC, a chafwyd dros 2,400 o forthwylion carreg a thros 30,000 o ddarnau o asgwrn. Olrheiniwyd copr y "
        "Gogarth, drwy ei gemeg, mewn gwaith metel o Lydaw i’r Baltig, ac am gyfnod nid oedd angen copr arall ar Brydain, y "
        "tro cyntaf a’r unig dro yn Oes yr Efydd.[[cite:orme-liv-full]]",
        "## Y twmpath yn y llwyn tywyll",
        "Ar Ynys Môn, mae Bryn Celli Ddu yn dangos sut y gallai un lle sanctaidd newid dros yr oesoedd. Tua 5,000 o "
        "flynyddoedd yn ôl roedd yn gylch henge yn gyntaf, gyda chlawdd, ffos tua 21 metr ar ei thraws a chylch o feini. Yn "
        "ddiweddarach codwyd bedd cyntedd yno, o’r math a geir ar hyd arfordir Iwerddon ac yn Llydaw, a dyma’r unig fedd ar yr "
        "ynys a osodwyd mor ofalus i gwrdd â chodiad yr haul ar ddydd hiraf y flwyddyn. Fe’i cloddiwyd yn 1928 a 1929, a "
        "chafwyd y Garreg Batrwm gerfiedig ger pydew yng nghefn y siambr.[[cite:bcd-cadw]]",
        "## Bywyd y tu ôl i’r rhagfuriau",
        "Erbyn Oes yr Haearn roedd y bobl yn byw mewn mannau cadarn o’u gwaith eu hunain, ac mae Castell Henllys, ger "
        "Eglwyswrw yn sir Benfro, yn gadael i ymwelydd sefyll y tu mewn i un. Caer hirgron o tua hanner hectar ydyw, yn agored i’w "
        "hunig ffordd ati o’r gogledd-orllewin yn unig. Mae deunaw dyddiad radiocarbon yn gosod ei dechrau rhwng tua 410 a 375 "
        "CC, pan oedd ei phorth gorllewinol yn dramwyfa hir â muriau cerrig, gyda phorth pren, pont ac ystafelloedd "
        "gwarchod.[[cite:henllys-atlas]]",
        "Roedd rhesi o feini unionsyth y tu allan i’r amddiffynfeydd, y chevaux de frise, i fod i atal cerbydau rhyfel yn ôl "
        "pob tebyg, ac fe’u claddwyd yn ddiweddarach dan ragfur newydd. Ailgododd Harold Mytum, a gloddiodd yma o 1980, y "
        "tai crwn ar yr union fannau lle safent gyntaf, ac yn oes y Rhufeiniaid roedd fferm yn ymyl yr hen gaer.[[cite:"
        "henllys-ca,henllys-atlas]] O ŵr ifanc Pafiland i deuluoedd Castell Henllys, dyma bobloedd cyntaf Cymru, "
        "ac mae’r daith yn eu dilyn ar draws y wlad gyfan.",
    ],
)

# ---------- Tywyn ----------
ADD["town:town-tywyn"] = dict(
    en=[
        "## Gerald Sleeps at Tywyn",
        "Long before the summer visitors, Tywyn welcomed travellers of another kind. In 1188 Archbishop Baldwin and "
        "Gerald of Wales, preaching the Crusade, crossed the Dyfi in a boat and entered Meirionnydd, the land of the "
        "sons of Cynan, in the bishopric of Bangor. They slept that night at Tywyn. Early the next morning Gruffudd ap Cynan, grandson of Owain Gwynedd, came to meet them, humbly asking "
        "pardon for having waited so long to greet the archbishop, and that same day they crossed the Mawddach.[[cite:"
        "f13a-gerald-dyfi]]",
        "## The Marsh and the Sands",
        "In 1849 Samuel Lewis described a neat little town about a mile from the sea, its houses built of the coarse "
        "grey stone of the district. It stood on the edge of what had once been a great marsh, now held back from the "
        "tide by an embankment. The market was held on Fridays, with fairs in March, May, September and November, and "
        "webs and flannels were made around the parish, while copper and lead mines had been let to a company from "
        "London. Races were once run on the marsh below the town on 6 and 7 September, though by then they had moved to "
        "Aberdyfi. The firm, smooth sands made the drive to Aberdyfi at low water a pleasure, and a road built under "
        "Athelstan Corbet ran on to Pennal, with views of Snowdon, Aran Fawddwy, Cadair Idris and Pumlumon.[[cite:"
        "f13a-lewis-towyn]]",
        "The town cared for its children and its poor as well. In 1717 Lady Moyer gave £400 to found a school, and that same year Athelstan Owen added £4 a year, so that twenty-two children were taught free. By 1849 there was a British school too, and eleven Sunday schools in the parish. Mrs Anne Owen founded almshouses for five widows, and in 1691 Lewis Lloyd of Dôl-y-clettwr left the land called Abergroes for the poor of the township of Is-yr-afon.[[cite:f13a-lewis-towyn]]",
        "## A Victory for the Red Rose",
        "The Wars of the Roses came to this quiet coast too. Near Tywyn the Lancastrian Cymry under Thomas ap Gruffudd "
        "ap Nicolas of Dinefwr fought the Yorkists under Henry ap Gwilym of "
        "Court Henry, one of the earl of Pembroke’s captains, and won a decisive victory. Here too, it was told, Thomas "
        "met David Gough, a near kinsman of the famous soldier Matthew Gough, in single combat and overcame him. A mound "
        "in the grounds of Talgarth was said to have been raised over Thomas and some of his followers.[[cite:"
        "f13a-lewis-towyn]]",
        "## Ynysymaengwyn and the Rock of Birds",
        "Close to the town stood Ynysymaengwyn, the home of the Corbets, a noble house in grounds of great beauty, with "
        "gardens among the finest in Wales and an evergreen oak counted the best of its kind in the kingdom. In the "
        "Civil War the house had been burnt to the ground so that it could not shelter the forces of Parliament, and "
        "half of a seven-pound cannon ball was later found by a round mound on a farm nearby.[[cite:f13a-lewis-towyn]]",
        "Four miles up the Vale of Dysynni rises Craig yr Aderyn, the rock of birds, named for the birds that shelter in "
        "its crevices at night, whose clamour as they come home adds to the wildness of the scene. A fortress once "
        "crowned its summit, and other strongholds stood on heights like it near this coast.[[cite:f13a-lewis-towyn]] "
        "From Cadfan’s clas to Gerald’s visit, from the red rose to the Corbets’ gardens, the story of Tywyn is the story "
        "of the whole of Meirionnydd south of the Dysynni.",
    ],
    cy=[
        "## Gerallt yn cysgu yn Nhywyn",
        "Ymhell cyn ymwelwyr yr haf, croesawai Tywyn deithwyr o fath arall. Yn 1188 croesodd yr Archesgob Baldwin a Gerallt "
        "Gymro, wrth bregethu’r Groesgad, y Dyfi mewn cwch a mynd i Feirionnydd, gwlad meibion Cynan, yn esgobaeth Bangor. "
        "Cysgasant y noson honno yn Nhywyn. Yn gynnar fore trannoeth daeth Gruffudd ap "
        "Cynan, ŵyr Owain Gwynedd, i’w cyfarfod, gan ofyn yn ostyngedig faddeuant am oedi cyhyd cyn cyfarch yr archesgob, a’r "
        "un diwrnod croesasant y Fawddach.[[cite:f13a-gerald-dyfi]]",
        "## Y gors a’r traeth",
        "Yn 1849 disgrifiodd Samuel Lewis dref fach dwt tua milltir o’r môr, a’i thai wedi’u codi o garreg lwyd fras yr ardal. "
        "Safai ar ymyl yr hyn a fu unwaith yn gors fawr, a gedwid yn awr rhag y llanw gan arglawdd. Cynhelid y farchnad ar "
        "ddydd Gwener, gyda ffeiriau ym Mawrth, Mai, Medi a Thachwedd, a gwneid gweoedd a gwlanen o gwmpas y plwyf, tra oedd "
        "gweithfeydd copr a phlwm ar osod i gwmni o Lundain. Rhedid rasys gynt ar y gors islaw’r dref ar 6 a 7 Medi, er eu bod "
        "wedi symud i Aberdyfi erbyn hynny. Gwnâi’r traeth cadarn a llyfn y daith i Aberdyfi adeg trai yn bleser, a rhedai "
        "ffordd a wnaed dan Athelstan Corbet ymlaen i Bennal, gyda golygfeydd o’r Wyddfa, Aran Fawddwy, Cadair Idris a "
        "Phumlumon.[[cite:f13a-lewis-towyn]]",
        "Gofalai’r dref am ei phlant a’i thlodion hefyd. Yn 1717 rhoddodd y Fonesig Moyer £400 i sefydlu ysgol, a’r un flwyddyn ychwanegodd Athelstan Owen £4 y flwyddyn, fel y dysgid dau blentyn ar hugain yn rhad. Erbyn 1849 roedd ysgol Frutanaidd hefyd, ac un ar ddeg o ysgolion Sul yn y plwyf. Sefydlodd Mrs Anne Owen elusendai i bum gweddw, ac yn 1691 gadawodd Lewis Lloyd o Ddôl-y-clettwr y tir a elwid Abergroes i dlodion trefgordd Is-yr-afon.[[cite:f13a-lewis-towyn]]",
        "## Buddugoliaeth i’r rhosyn coch",
        "Daeth Rhyfeloedd y Rhosynnau i’r arfordir tawel hwn hefyd. Ger Tywyn ymladdodd Cymry Lancaster dan Domas ap Gruffudd "
        "ap Nicolas o Ddinefwr yn erbyn yr Iorciaid dan Harri ap Gwilym o Lys Harri, un o "
        "gapteiniaid iarll Penfro, ac ennill buddugoliaeth bendant. Yma hefyd, meddid, y cyfarfu Tomas â David Gough, perthynas "
        "agos i’r milwr enwog Matthew Gough, mewn ymryson un-i-un a’i drechu. Dywedid i dwmpath yn nhiroedd Talgarth gael ei "
        "godi dros Domas a rhai o’i ddilynwyr.[[cite:f13a-lewis-towyn]]",
        "## Ynysymaengwyn a Chraig yr Aderyn",
        "Yn ymyl y dref safai Ynysymaengwyn, cartref teulu Corbet, plasty urddasol mewn tiroedd hardd iawn, gyda gerddi ymhlith "
        "y gorau yng Nghymru a derwen fythwyrdd a gyfrifid y gorau o’i bath yn y deyrnas. Yn y Rhyfel Cartref llosgwyd y tŷ i’r "
        "llawr rhag iddo gysgodi lluoedd y Senedd, a chafwyd hanner pelen fagnel saith pwys wedyn ger twmpath crwn ar fferm "
        "gyfagos.[[cite:f13a-lewis-towyn]]",
        "Bedair milltir i fyny Dyffryn Dysynni cwyd Craig yr Aderyn, a enwyd ar ôl yr adar sy’n cysgodi yn ei hagennau liw nos, "
        "a’u twrw wrth ddod adref yn ychwanegu at wylltineb y lle. Unwaith roedd caer ar ei chopa, a safai cadarnleoedd eraill "
        "ar uchelfannau tebyg ger yr arfordir hwn.[[cite:f13a-lewis-towyn]] O glas Cadfan i ymweliad Gerallt, o’r rhosyn coch "
        "i erddi teulu Corbet, hanes Tywyn yw hanes Meirionnydd gyfan i’r de o’r Dysynni.",
    ],
)

# ---------- Llanymynech ----------
_c("f13a-lewis-llanymynech", _SL, "Llanymynech", _LEWIS,
   ("A parish partly in the hundred of Chirk, Denbighshire, but chiefly in the hundred of Oswestry, Shropshire, with "
    "954 people, 388 of them in the Welsh county; of its three townships, Llwynllanan and Treprenal are in Shropshire; "
    "the church stands in Llwynllanan near the edge of the county, and the remains of Offa’s Dyke, scarcely to be "
    "seen here, support part of the churchyard wall and divide the village, whose western half skirts Carreghwfa, a "
    "detached part of Denbighshire; the lower lands by the Efyrnwy are rich meadow, the upper grounds in some places a strong red clay well suited to wheat and in others a light hazel mould yielding good barley; the Tanat comes down from the hills to join the Efyrnwy, which joins the Severn a few miles below, and the Morda, rising above Oswestry, waters the eastern border; the living is a rectory in the gift of the bishop of St Asaph; here begins the main limestone range of North Wales, rising abruptly to 900 feet; the stone is "
    "a pearl-coloured marble veined with red and white that takes a high polish, and its lime is so pure that it is "
    "sent far for fine plastering; the rocks hold lead, copper and zinc, and a green dusty copper ore the miners call "
    "‘copper malm’; the ancient mining level called the Ogof is a chain of caverns linked by veins of ore; a branch of "
    "the Ellesmere canal from Frankton joins the Montgomeryshire canal here; a tramway runs nearly two and a half "
    "miles from the rocks to the canals, and the Montgomeryshire canal crosses the Efyrnwy on an aqueduct of five "
    "arches, with smaller arches to carry off flood water.",
    "Plwyf yn rhannol yng nghantref y Waun, sir Ddinbych, ond yn bennaf yng nghantref Croesoswallt, Swydd Amwythig, gyda "
    "954 o bobl, 388 ohonynt yn y sir Gymreig; o’i dair trefgordd, mae Llwynllanan a Threprenal yn Swydd Amwythig; saif "
    "yr eglwys yn Llwynllanan ger ffin y sir, ac mae olion Clawdd Offa, prin i’w gweld yma, yn cynnal rhan o wal y fynwent "
    "ac yn rhannu’r pentref, y mae ei hanner gorllewinol ar ymyl Carreghwfa, darn ar wahân o sir Ddinbych; mae’r tiroedd "
    "isaf ger Efyrnwy yn ddolydd cyfoethog, a’r tiroedd uchaf mewn mannau yn glai coch cryf da i wenith ac mewn eraill yn bridd ysgafn yn rhoi cnydau da o haidd; daw Tanad i lawr o’r bryniau i ymuno ag Efyrnwy, sy’n ymuno â Hafren ychydig filltiroedd islaw, ac mae’r Morda, sy’n tarddu uwchlaw Croesoswallt, yn dyfrhau’r ffin ddwyreiniol; rheithoriaeth yw’r fywoliaeth yn rhodd esgob Llanelwy; yma y dechreua prif gadwyn "
    "galchfaen Gogledd Cymru, gan godi’n sydyn i 900 troedfedd; marmor lliw perl yw’r garreg, â gwythiennau coch a gwyn, "
    "sy’n cymryd sglein uchel, ac mae ei chalch mor bur nes ei anfon ymhell at blastro cain; mae plwm, copr a sinc yn y "
    "creigiau, a mwyn copr gwyrdd llychlyd a eilw’r mwynwyr yn ‘copper malm’; cadwyn o ogofâu wedi’u cysylltu gan "
    "wythiennau mwyn yw’r hen lefel fwyngloddio a elwir yr Ogof; mae cangen o gamlas Ellesmere o Frankton yn ymuno â "
    "chamlas Trefaldwyn yma; rhed tramffordd bron ddwy filltir a hanner o’r creigiau i’r camlesi, ac mae camlas Trefaldwyn "
    "yn croesi Efyrnwy ar draphont ddŵr o bum bwa, gyda bwâu llai i gario dŵr llifogydd."),
   _BHO + "pp165-172")
_dwb("f13a-dwb-rroberts", "ROBERTS, RICHARD (1789–1864), inventor", "R. T. Jenkins",
     "Born 22 April 1789 at the Carreg-hwfa toll-gate house, Llanymynech, second of seven children of the gate-keeper "
     "and shoemaker Richard Roberts and Mary Jones of Meifod; after the canal and the quarries, he was a pattern-maker "
     "at Bilston at about 20, worked at Liverpool and Manchester, walked to London in 1814 to work at Lambeth, and in "
     "1816 took a small workshop in Deansgate, Manchester; in partnership with Thomas Sharpe from 1828; he moved to "
     "London in 1861 and died there 11 March 1864; tall and burly, pronouncedly Welsh in accent, with a phenomenal "
     "memory; he took out a patent almost every year for twenty-eight years and improved textile machinery, steam "
     "engines, railways, ships, lighthouses and clocks, and even devised a steam motor-car; called ‘one of the greatest "
     "mechanical inventors of the century’; a founder of the Manchester Mechanics’ Institute, a member of its Literary "
     "and Philosophical Society, and of the borough council from 1838.",
     "Ganed 22 Ebrill 1789 yn nhŷ tollborth Carreg-hwfa, Llanymynech, yr ail o saith plentyn y ceidwad tollborth a’r crydd "
     "Richard Roberts a Mary Jones o Feifod; wedi’r gamlas a’r chwareli, bu’n gwneud patrymau yn Bilston tua 20 oed, "
     "gweithio yn Lerpwl a Manceinion, cerdded i Lundain yn 1814 i weithio yn Lambeth, ac yn 1816 cymryd gweithdy bach yn "
     "Deansgate, Manceinion; mewn partneriaeth â Thomas Sharpe o 1828; symudodd i Lundain yn 1861 a bu farw yno 11 Mawrth "
     "1864; tal a chydnerth, ag acen Gymreig amlwg, a chof rhyfeddol; cymerodd batent bron bob blwyddyn am wyth mlynedd ar "
     "hugain a gwella peiriannau tecstilau, peiriannau ager, rheilffyrdd, llongau, goleudai a chlociau, a dyfeisio car ager "
     "hyd yn oed; galwyd ef yn ‘un o ddyfeiswyr peirianyddol mwyaf y ganrif’; un o sylfaenwyr Sefydliad y Mecanyddion "
     "Manceinion, aelod o’i Chymdeithas Lenyddol ac Athronyddol, ac o gyngor y fwrdeistref o 1838.",
     "s-ROBE-RIC-1789")

ADD["town:town-llanymynech"] = dict(
    en=[
        "## A Parish in Two Lands",
        "The border that runs through the village today ran through the old parish too. In 1849 Samuel Lewis described "
        "Llanymynech as lying partly in Denbighshire but chiefly in Shropshire, with 954 people, 388 of them on the Welsh "
        "side. Of its three townships, two, Llwynllanan and Treprenal, were in Shropshire; the third was Carreghwfa, a "
        "detached part of Denbighshire. The church stood in Llwynllanan near the edge of the county, and the remains of "
        "Offa’s Dyke, scarcely to be seen here, held up part of the churchyard wall and divided the village in two, its "
        "western half running along Carreghwfa.[[cite:f13a-lewis-llanymynech]]",
        "The land was good. By the Efyrnwy lay rich meadows and pasture, while the higher ground was in places a strong red clay well suited to wheat and in others a light soil that gave fine crops of barley. The Tanat came down its rich vale from the hills to meet the Efyrnwy, which joined the Severn a few miles below, and the Morda brook watered the eastern edge of the parish. The living was a rectory in the gift of the bishop of St Asaph.[[cite:f13a-lewis-llanymynech]]",
        "## Marble, Lime and Ore",
        "It was the rock that made the parish famous. Here, Lewis wrote, began the main limestone range of North Wales, "
        "rising suddenly to 900 feet and running on northwards through the country. The stone was a pearl-coloured "
        "marble, veined with red and white, that took a high polish, and its lime was so pure that it was sent far "
        "beyond nearer quarries for the finest plastering. In the limestone lay ores of lead, copper and zinc of high "
        "quality, and a green, dusty copper ore that the miners called ‘copper malm’. The old mining level called the "
        "Ogof was a chain of caverns of every shape and size, joined by veins of ore that guided the miners on.[[cite:"
        "f13a-lewis-llanymynech]]",
        "## Canal, Tramway and Aqueduct",
        "To carry all this away, the age of canals came to the foot of the hill. A branch of the Ellesmere Canal ran from "
        "Frankton to Llanymynech and joined the Montgomeryshire Canal here. A tramway ran for nearly two and a half miles "
        "from the limestone rocks down to the canals, and nearby the Montgomeryshire Canal crossed the Efyrnwy on an "
        "aqueduct of five arches, with smaller arches beside them to carry off the water of the valley after floods.[[cite:"
        "f13a-lewis-llanymynech]]",
        "## Richard Roberts in Manchester",
        "It was on that canal, and in those quarries, that the boy from the toll-gate first worked. Richard Roberts was "
        "the second of seven children of the gate-keeper and shoemaker Richard Roberts and his wife Mary, of Meifod. At "
        "about twenty he was making patterns at an ironworks in Bilston, and after working at Liverpool and Manchester he "
        "walked to London in 1814 to work at Lambeth. In 1816 he came back to Manchester and took a small workshop in "
        "Deansgate.[[cite:f13a-dwb-rroberts]]",
        "From there he became one of the great inventors of his age. For twenty-eight years he took out a patent almost "
        "every year, and he improved textile machinery, steam engines, railways, ships, lighthouses and clocks; he even "
        "built a steam carriage for the road. One writer called him one of the greatest mechanical inventors of the "
        "century. He was tall and burly, with a strong Welsh accent and a wonderful memory, and he helped to found the "
        "Manchester Mechanics’ Institute and sat on the city council from 1838. He died in London on 11 March 1864.[[cite:"
        "f13a-dwb-rroberts]] The hill of marble and copper that gave the village its living also gave the world one of "
        "its master inventors.",
    ],
    cy=[
        "## Plwyf mewn dwy wlad",
        "Roedd y ffin sy’n rhedeg drwy’r pentref heddiw yn rhedeg drwy’r hen blwyf hefyd. Yn 1849 disgrifiodd Samuel Lewis "
        "Lanymynech fel lle yn rhannol yn sir Ddinbych ond yn bennaf yn Swydd Amwythig, gyda 954 o bobl, 388 ohonynt ar yr "
        "ochr Gymreig. O’i dair trefgordd, roedd dwy, Llwynllanan a Threprenal, yn Swydd Amwythig; y drydedd oedd Carreghwfa, "
        "darn ar wahân o sir Ddinbych. Safai’r eglwys yn Llwynllanan ger ffin y sir, ac roedd olion Clawdd Offa, prin i’w "
        "gweld yma, yn dal rhan o wal y fynwent i fyny ac yn rhannu’r pentref yn ddau, a’i hanner gorllewinol yn rhedeg ar "
        "hyd Carreghwfa.[[cite:f13a-lewis-llanymynech]]",
        "Roedd y tir yn dda. Ger Efyrnwy gorweddai dolydd a phorfeydd cyfoethog, tra oedd y tir uwch mewn mannau yn glai coch cryf da i wenith ac mewn eraill yn bridd ysgafn a roddai gnydau gwych o haidd. Deuai Tanad i lawr ei dyffryn ffrwythlon o’r bryniau i gwrdd ag Efyrnwy, a ymunai â Hafren ychydig filltiroedd islaw, a dyfrhâi nant Morda ymyl ddwyreiniol y plwyf. Rheithoriaeth yn rhodd esgob Llanelwy oedd y fywoliaeth.[[cite:f13a-lewis-llanymynech]]",
        "## Marmor, calch a mwyn",
        "Y graig a wnaeth y plwyf yn enwog. Yma, ysgrifennodd Lewis, y dechreuai prif gadwyn galchfaen Gogledd Cymru, gan "
        "godi’n sydyn i 900 troedfedd a rhedeg ymlaen tua’r gogledd drwy’r wlad. Marmor lliw perl oedd y garreg, â gwythiennau "
        "coch a gwyn, a gymerai sglein uchel, ac roedd ei chalch mor bur nes ei anfon ymhell heibio i chwareli agosach at y "
        "plastro gorau. Yn y calchfaen gorweddai mwynau plwm, copr a sinc o ansawdd uchel, a mwyn copr gwyrdd, llychlyd a "
        "alwai’r mwynwyr yn ‘copper malm’. Cadwyn o ogofâu o bob siâp a maint oedd yr hen lefel fwyngloddio a elwid yr Ogof, "
        "wedi’u cysylltu gan wythiennau mwyn a arweiniai’r mwynwyr ymlaen.[[cite:f13a-lewis-llanymynech]]",
        "## Camlas, tramffordd a thraphont",
        "I gario hyn i gyd i ffwrdd, daeth oes y camlesi at droed y bryn. Rhedai cangen o Gamlas Ellesmere o Frankton i "
        "Lanymynech ac ymuno â Chamlas Trefaldwyn yma. Rhedai tramffordd bron ddwy filltir a hanner o’r creigiau calch i lawr "
        "at y camlesi, a gerllaw croesai Camlas Trefaldwyn afon Efyrnwy ar draphont ddŵr o bum bwa, gyda bwâu llai yn eu "
        "hymyl i gario dŵr y dyffryn ymaith wedi llifogydd.[[cite:f13a-lewis-llanymynech]]",
        "## Richard Roberts ym Manceinion",
        "Ar y gamlas honno, ac yn y chwareli hynny, y gweithiodd y bachgen o’r tollborth gyntaf. Richard Roberts oedd yr ail "
        "o saith plentyn y ceidwad tollborth a’r crydd Richard Roberts a’i wraig Mary, o Feifod. Tua ugain oed roedd yn "
        "gwneud patrymau mewn gwaith haearn yn Bilston, ac wedi gweithio yn Lerpwl a Manceinion cerddodd i Lundain yn 1814 i "
        "weithio yn Lambeth. Yn 1816 daeth yn ôl i Fanceinion a chymryd gweithdy bach yn Deansgate.[[cite:f13a-dwb-rroberts]]",
        "Oddi yno daeth yn un o ddyfeiswyr mawr ei oes. Am wyth mlynedd ar hugain cymerodd batent bron bob blwyddyn, a "
        "gwellodd beiriannau tecstilau, peiriannau ager, rheilffyrdd, llongau, goleudai a chlociau; adeiladodd gerbyd ager "
        "i’r ffordd hyd yn oed. Galwodd un awdur ef yn un o ddyfeiswyr peirianyddol mwyaf y ganrif. Roedd yn dal a chydnerth, "
        "ag acen Gymreig gref a chof rhyfeddol, a helpodd i sefydlu Sefydliad y Mecanyddion Manceinion ac eisteddodd ar "
        "gyngor y ddinas o 1838. Bu farw yn Llundain ar 11 Mawrth 1864.[[cite:f13a-dwb-rroberts]] Rhoddodd y bryn marmor a "
        "chopr a roddai ei fywoliaeth i’r pentref un o ddyfeiswyr mawr y byd hefyd.",
    ],
)

# ---------- Dwynwen ----------
_c("f13a-lbs-dwynwen", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, pp. 389–392: S. Dwyn or Dwynwen, Virgin", _LBS,
   ("She chose for her foundation a spur of rock to the south of the island, above a great tract of blown sand; Ffynnon Fair at Llanddwyn was in great repute for centuries; it was inhabited by a sacred fish or eel whose "
    "movements showed the fortunes of the lovers who came, who then made offerings in Dwynwen’s cyff or chest; William "
    "Williams of Llandegai, about 1800, wrote that an old woman from Newborough always attended the spring and foretold "
    "lovers’ success from the movements of small eels when a lover’s handkerchief was spread on the water, and told of "
    "a girl to whom she foretold a husband from the south of Caernarfonshire, who married one of three brothers from "
    "there: ‘This couple was my father and mother’; Dwynwen was invoked also for aches in the bones, and on a rock "
    "called Gwely Esyth people in pain lay down and slept and cut their names in the turf; she was patroness of "
    "farmers’ beasts: about 1650 the ploughing oxen of Bodeon took fright on St Mark’s day, 25 April, and perished in "
    "the sea, and the owner ordered the feast to be kept and two wax candles burnt each year in the church porch of "
    "Llanddwyn, the only part of the building with a roof, until about 1720, the porch being kept in repair by the "
    "owner of Bodeon; in the time of Edward III there were no more than eight small houses on the island, and Leland wrote that the isle was very fertile of rabbits; Crochan Llanddwyn, a small wishing-well, "
    "was still visited by lovers, who believed that if its waters bubbled their love was returned; in the Tresillian "
    "dingle between Llantwit Major and St Donat’s is the Cave of Dwynwen, where people threw a pebble over a natural "
    "arch, her Bow of Destiny, and the number of failed throws told the years before they would marry, and marriages "
    "were said to have been held in the cave; Advent church near Camelford in Cornwall probably had her as patroness, "
    "and in Brittany she is perhaps Ste Douine or Twine, with a chapel at Plouha in Goelo, credited with curing all "
    "fevers, her pardon held on 16 May; her day in Wales is 25 January, in calendars of the fifteenth century and later.",
    "Dewisodd ar gyfer ei sefydliad ysgwydd o graig i’r de o’r ynys, uwchben darn mawr o dywod chwyth; bu Ffynnon Fair yn Llanddwyn mewn bri mawr am ganrifoedd; trigai pysgodyn neu lysywen sanctaidd ynddi y dangosai ei "
    "symudiadau ffawd y cariadon a ddeuai, a roddai wedyn offrymau yng nghyff Dwynwen; ysgrifennodd William Williams o "
    "Landegái tua 1800 fod hen wraig o Niwbwrch yn gwylio’r ffynnon bob amser ac yn darogan llwyddiant cariadon o "
    "symudiadau llyswennod bach pan daenid hances y cariad ar y dŵr, a soniodd am ferch y daroganodd ŵr iddi o dde sir "
    "Gaernarfon, a briododd un o dri brawd a ddaeth oddi yno: ‘This couple was my father and mother’; gelwid ar Ddwynwen "
    "hefyd at boenau yn yr esgyrn, ac ar graig o’r enw Gwely Esyth gorweddai pobl mewn poen a chysgu a thorri eu henwau "
    "yn y dywarchen; roedd yn nawdd i anifeiliaid ffermwyr: tua 1650 dychrynodd ychen aredig Bodeon ar ddydd Sant Marc, "
    "25 Ebrill, a boddi yn y môr, a gorchmynnodd y perchennog gadw’r ŵyl a llosgi dwy gannwyll gŵyr bob blwyddyn ym "
    "mhorth eglwys Llanddwyn, yr unig ran o’r adeilad â tho arni, hyd tua 1720, a chadwai perchennog Bodeon y porth mewn "
    "trefn; yn oes Edward III nid oedd mwy nag wyth tŷ bychan ar yr ynys, ac ysgrifennodd Leland fod yr ynys yn ffrwythlon iawn o gwningod; ymwelai cariadon o hyd â Chrochan Llanddwyn, "
    "ffynnon ddymuniadau fechan, gan gredu bod eu cariad yn cael ei ateb pe byrlymai ei dŵr; yng nghwm Tresilian rhwng "
    "Llanilltud Fawr a Sain Dunwyd mae Ogof Dwynwen, lle taflai pobl garreg dros fwa naturiol, ei Bwa Tynged, a dangosai "
    "nifer y methiannau sawl blwyddyn cyn y priodent, a dywedid i briodasau gael eu cynnal yn yr ogof; mae’n debyg mai hi "
    "oedd nawddsant eglwys Advent ger Camelford yng Nghernyw, ac yn Llydaw efallai mai hi yw Ste Douine neu Twine, gyda "
    "chapel yn Plouha yn Goelo, y credid ei bod yn gwella pob twymyn, a’i phardwn ar 16 Mai; ei dydd yng Nghymru yw 25 "
    "Ionawr, mewn calendrau o’r bymthegfed ganrif ymlaen."),
   _LBS2)

ADD["person:dwynwen"] = dict(
    en=[
        "## The Well of the Eels",
        "Long before the cards of today, lovers came to Llanddwyn to learn their fortune at Dwynwen’s well. Ffynnon Fair "
        "there was famous for many centuries. In it lived a sacred fish or eel, whose movements were thought to show "
        "what lay ahead for the lovers who came, and afterwards they made their offerings in Dwynwen’s cyff, her "
        "chest.[[cite:f13a-lbs-dwynwen]]",
        "About 1800 William Williams of Llandegai wrote down how it was done. An old woman from Newborough always kept the "
        "well. The lover’s handkerchief was spread on the water, and she foretold the lover’s fortune from the small "
        "eels that came out from the sides of the well. Williams remembered an old woman who said that, as a girl, she "
        "had asked about her future husband. One eel came out from the north side and another from the south, and they "
        "met at the bottom of the well, and she was told that her husband would be a stranger from the south of "
        "Caernarfonshire. Soon three brothers came from there, and one of them married her. ‘This couple,’ Williams "
        "wrote, ‘was my father and mother.’[[cite:f13a-lbs-dwynwen]]",
        "## A Bed of Ease and the Oxen of Bodeon",
        "Dwynwen was called on for more than love. People with aches in their bones came to a rock called Gwely Esyth, "
        "where they lay down and slept, and when they woke they cut their names in the turf. She was the patroness of "
        "the farmers’ beasts too. About 1650 the ploughing oxen of Bodeon took fright while at work on St Mark’s day, 25 "
        "April, and ran over a rock into the sea. The owner of the farm ordered that the feast should always be kept "
        "as a holy day, and that two wax candles should be burnt every year on that day in the porch of Llanddwyn "
        "church, the only part of the building still roofed, to ask for Dwynwen’s care. The candles were burnt until "
        "about 1720, and the owner of Bodeon kept the porch in repair for them.[[cite:f13a-lbs-dwynwen]]",
        "## Dwynwen in Glamorgan",
        "In the time of Edward III there were no more than eight small houses on Llanddwyn, and John Leland wrote that the isle was very fertile of rabbits, as it still is. On the island the young still came to Crochan Llanddwyn, a small wishing-well, believing that if its water "
        "bubbled while they kept their ceremony, their love was returned. But her honour reached far beyond Môn. In the "
        "Tresillian dingle, between Llanilltud Fawr and St Donat’s, a great cave facing the sea was called the Cave of "
        "Dwynwen. People of every walk of life came there to throw a pebble over a natural arch in the cave, her Bow of "
        "Destiny, and the number of throws that failed was said to tell how many years they must wait to marry. "
        "Marriages, it was said, were once held in the cave.[[cite:f13a-lbs-dwynwen]]",
        "## Across the Sea",
        "Dwynwen probably gave her name to Advent church near Camelford in Cornwall, and in Brittany she may be Ste "
        "Douine or Twine, who has a chapel at Plouha in Goelo and was believed to cure all fevers; her pardon there is "
        "held on 16 May. In Wales her day has always been 25 January, as the calendars of the fifteenth century and "
        "after record.[[cite:f13a-lbs-dwynwen]] So the daughter of Brychan, who chose a lonely spur of rock above the "
        "sands of Môn, came to be honoured on three coasts, and every January the lovers of Wales still keep her day.",
    ],
    cy=[
        "## Ffynnon y llyswennod",
        "Ymhell cyn cardiau heddiw, deuai cariadon i Landdwyn i ddysgu eu ffawd wrth ffynnon Dwynwen. Bu Ffynnon Fair yno’n "
        "enwog am ganrifoedd lawer. Ynddi trigai pysgodyn neu lysywen sanctaidd, y credid bod ei symudiadau’n dangos beth "
        "oedd o flaen y cariadon a ddeuai, ac wedyn rhoddent eu hoffrymau yng nghyff Dwynwen, ei chist.[[cite:"
        "f13a-lbs-dwynwen]]",
        "Tua 1800 ysgrifennodd William Williams o Landegái sut y gwneid hynny. Gwyliai hen wraig o Niwbwrch y ffynnon bob "
        "amser. Taenid hances y cariad ar y dŵr, a darogan hithau ffawd y cariad o’r llyswennod bach a ddeuai allan o ochrau’r "
        "ffynnon. Cofiai Williams hen wraig a ddywedodd iddi, yn ferch, holi am ei darpar ŵr. Daeth un llysywen allan o’r "
        "ochr ogleddol ac un arall o’r ochr ddeheuol, a chyfarfu’r ddwy ar waelod y ffynnon, a dywedwyd wrthi y byddai ei gŵr "
        "yn ddieithryn o dde sir Gaernarfon. Cyn hir daeth tri brawd oddi yno, a phriododd un ohonynt hi. Y pâr hwnnw, "
        "ysgrifennodd Williams, oedd ei dad a’i fam ef.[[cite:f13a-lbs-dwynwen]]",
        "## Gwely esmwyth ac ychen Bodeon",
        "Gelwid ar Ddwynwen am fwy na chariad. Deuai pobl â phoenau yn eu hesgyrn at graig o’r enw Gwely Esyth, lle "
        "gorweddent a chysgu, a phan ddeffroent torrent eu henwau yn y dywarchen. Roedd hi’n nawdd i anifeiliaid y ffermwyr "
        "hefyd. Tua 1650 dychrynodd ychen aredig Bodeon wrth eu gwaith ar ddydd Sant Marc, 25 Ebrill, a rhedeg dros graig i’r "
        "môr. Gorchmynnodd perchennog y fferm gadw’r ŵyl bob amser yn ddydd sanctaidd, a llosgi dwy gannwyll gŵyr bob blwyddyn "
        "ar y dydd hwnnw ym mhorth eglwys Llanddwyn, yr unig ran o’r adeilad â tho arni o hyd, i ofyn am nawdd Dwynwen. "
        "Llosgwyd y canhwyllau hyd tua 1720, a chadwai perchennog Bodeon y porth mewn trefn ar eu cyfer.[[cite:"
        "f13a-lbs-dwynwen]]",
        "## Dwynwen ym Morgannwg",
        "Yn oes Edward III nid oedd mwy nag wyth tŷ bychan ar Landdwyn, ac ysgrifennodd John Leland fod yr ynys yn ffrwythlon iawn o gwningod, fel y mae hyd heddiw. Ar yr ynys deuai’r ifainc o hyd at Grochan Llanddwyn, ffynnon ddymuniadau fechan, gan gredu, pe byrlymai ei dŵr tra "
        "cadwent eu defod, fod eu cariad yn cael ei ateb. Ond âi ei bri ymhell y tu hwnt i Fôn. Yng nghwm Tresilian, rhwng "
        "Llanilltud Fawr a Sain Dunwyd, gelwid ogof fawr yn wynebu’r môr yn Ogof Dwynwen. Deuai pobl o bob gradd yno i daflu "
        "carreg dros fwa naturiol yn yr ogof, ei Bwa Tynged, a dywedid bod nifer y taflau a fethai yn dangos sawl blwyddyn y "
        "byddai’n rhaid iddynt aros cyn priodi. Dywedid i briodasau gael eu cynnal yn yr ogof unwaith.[[cite:"
        "f13a-lbs-dwynwen]]",
        "## Dros y môr",
        "Mae’n debyg mai Dwynwen a roddodd ei henw i eglwys Advent ger Camelford yng Nghernyw, ac yn Llydaw efallai mai hi "
        "yw Ste Douine neu Twine, sydd â chapel yn Plouha yn Goelo ac y credid ei bod yn gwella pob twymyn; cynhelir ei "
        "phardwn yno ar 16 Mai. Yng Nghymru 25 Ionawr fu ei dydd erioed, fel y cofnoda calendrau’r bymthegfed ganrif ac "
        "wedyn.[[cite:f13a-lbs-dwynwen]] Felly daeth merch Brychan, a ddewisodd ysgwydd unig o graig uwchben tywod Môn, i "
        "gael ei hanrhydeddu ar dri arfordir, a phob mis Ionawr mae cariadon Cymru’n dal i gadw ei dydd.",
    ],
)

# ---------- Llangefni ----------
_dwb("f13a-dwb-gruffuddllwyd", "GRUFFYDD LLWYD, Sir (died 1335)", "J. Goronwy Edwards",
     "Great-grandson of Ednyfed Fychan, seneschal of Llywelyn ap Iorwerth; described in Welsh pedigrees as lord of "
     "Tregarnedd in Anglesey and of Dinorwig; in 1283 admitted a yeoman of the king’s household; a knight by 1301, "
     "when he did homage to Edward of Caernarfon as prince of Wales; from 1297 to 1314 he repeatedly raised Welsh "
     "soldiers for service in Flanders and Scotland and served in both; the first Welshman to be widely employed as "
     "sheriff in North Wales, in Caernarfonshire, Anglesey and Merionethshire, and forester of North Wales 1307–17; in "
     "January 1322, on the king’s orders, he captured Holt, Welshpool and Mortimer’s stronghold of Chirk, after which "
     "the Mortimers submitted; this campaign came to be remembered, wrongly, as a revolt; he died shortly before 12 "
     "July 1335, leaving a son Ieuan and, by the pedigrees, seven daughters by Gwenllian, daughter of Cynan ap Maredudd.",
     "Gor-ŵyr Ednyfed Fychan, distain Llywelyn ab Iorwerth; disgrifir ef yn yr achau yn arglwydd Tregarnedd ym Môn a "
     "Dinorwig; yn 1283 derbyniwyd ef yn iwmon yn llys y brenin; yn farchog erbyn 1301, pan dalodd wrogaeth i Edward o "
     "Gaernarfon fel tywysog Cymru; o 1297 hyd 1314 codai filwyr Cymreig dro ar ôl tro i wasanaethu yn Fflandrys a’r Alban, "
     "a gwasanaethodd yn y ddwy; y Cymro cyntaf i’w gyflogi’n helaeth yn siryf yng Ngogledd Cymru, yn sir Gaernarfon, Môn a "
     "Meirionnydd, a fforestwr Gogledd Cymru 1307–17; ym mis Ionawr 1322, ar orchymyn y brenin, cipiodd Holt, y Trallwng a "
     "chadarnle Mortimer yn y Waun, ac wedyn ymostyngodd teulu Mortimer; daethpwyd i gofio’r ymgyrch hon, ar gam, fel "
     "gwrthryfel; bu farw ychydig cyn 12 Gorffennaf 1335, gan adael mab, Ieuan, ac, yn ôl yr achau, saith merch o’i "
     "briodas â Gwenllian, merch Cynan ap Maredudd.",
     "s-GRUF-LLW-1335")
_dwb("f13a-dwb-johnelias", "ELIAS, JOHN (1774–1841), Calvinistic Methodist minister, and famous preacher",
     "John Edward Hughes",
     "Christened 6 May 1774, son of Elias and Jane Jones of Brynllwyn Bach, Abererch, near Pwllheli; brought up by his "
     "grandfather John Elias, whose name he took when he began to preach; admitted exhorter at Christmas 1794, his fame "
     "soon spread through Wales; he settled in Anglesey on his first marriage in 1799, at Llanfechell; ordained in "
     "1811, at the first ordination of the connexion; after his second marriage in 1830 he moved to Fron, Llangefni, "
     "where he died 8 June 1841, and he was buried 15 June at Llanfaes, near Beaumaris; the most popular and powerful "
     "preacher of his age in Wales, with exceptional gifts of oratory, a strong face and a powerful voice; he took a "
     "leading part in the Confession of Faith of 1823 and the constitutional deed of 1826; a keen supporter of the "
     "Bible Society and the London Missionary Society; in later years he urged better education for the ministry and "
     "encouraged Lewis Edwards to open a school at Bala in 1837.",
     "Bedyddiwyd 6 Mai 1774, mab Elias a Jane Jones o Frynllwyn Bach, Abererch, ger Pwllheli; magwyd ef gan ei daid John "
     "Elias, a chymerodd ei enw pan ddechreuodd bregethu; derbyniwyd ef yn gynghorwr Nadolig 1794, a lledodd ei glod yn "
     "fuan drwy Gymru; ymgartrefodd ym Môn ar ei briodas gyntaf yn 1799, yn Llanfechell; ordeiniwyd ef yn 1811, yn "
     "ordeiniad cyntaf y Cyfundeb; wedi ei ail briodas yn 1830 symudodd i’r Fron, Llangefni, lle bu farw 8 Mehefin 1841, "
     "a’i gladdu 15 Mehefin yn Llan-faes, ger Biwmares; pregethwr mwyaf poblogaidd a grymus ei oes yng Nghymru, gyda dawn "
     "areithio eithriadol, wyneb cryf a llais nerthol; bu ganddo ran flaenllaw yng Nghyffes Ffydd 1823 a gweithred "
     "gyfansoddiadol 1826; cefnogwr brwd i’r Feibl Gymdeithas a Chymdeithas Genhadol Llundain; yn ei flynyddoedd olaf "
     "pwysodd am well addysg i’r weinidogaeth a chalonogi Lewis Edwards i agor ysgol yn y Bala yn 1837.",
     "s-ELIA-JOH-1774")
_c("f13a-lbs-cyngar", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, pp. 248–255: S. Cyngar (Cungar) ab Geraint, Abbot, Confessor", _LBS,
   ("Cyngar, also called Docwin, was son of Geraint, who fell at Llongborth, and uncle of St Cybi; the Life printed by "
    "Capgrave says he settled in Somerset, at the place later called Congresbury after him, reclaimed the marsh by "
    "drainage into pasture, and planted his yew staff in his cemetery, where it grew into a memorable tree; he appears "
    "again as an old man in the Life of Cybi, his nephew, who took him to Ireland and bought a cow so that he might "
    "have milk, and then brought him back to Caernarfonshire; in Anglesey Cyngar is esteemed a founder at Llangefni, "
    "though at his great age he can have done little more than settle into a cell; he is said to have gone on "
    "pilgrimage to Jerusalem; he is patron of Hope in Flintshire, formerly called Llangyngar; his festival, 7 November, "
    "is found in over a dozen Welsh calendars from the late fifteenth century.",
    "Mab Geraint, a gwympodd yn Llongborth, ac ewythr Sant Cybi oedd Cyngar, a elwid hefyd Docwin; dywed y Fuchedd a "
    "argraffodd Capgrave iddo ymgartrefu yng Ngwlad yr Haf, yn y lle a elwid wedyn Congresbury ar ei ôl, troi’r gors yn "
    "borfa drwy ei draenio, a phlannu ei ffon ywen yn ei fynwent, lle tyfodd yn goeden nodedig; ymddengys eto yn hen ŵr ym "
    "Muchedd Cybi, ei nai, a aeth ag ef i Iwerddon a phrynu buwch iddo gael llaeth, ac yna dod ag ef yn ôl i sir "
    "Gaernarfon; ym Môn cyfrifir Cyngar yn sylfaenydd yn Llangefni, er na allai yn ei henaint wneud fawr mwy nag ymsefydlu "
    "mewn cell; dywedir iddo fynd ar bererindod i Jerwsalem; ef yw nawddsant yr Hôb yn sir y Fflint, a elwid gynt yn "
    "Llangyngar; ceir ei ŵyl, 7 Tachwedd, mewn dros ddwsin o galendrau Cymreig o ddiwedd y bymthegfed ganrif."),
   _LBS2)

ADD["town:town-llangefni"] = dict(
    en=[
        "## Saint Cyngar",
        "Long before the market, the place was Cyngar’s llan. The Lives of the British Saints make him the son of "
        "Geraint, who fell at Llongborth, and the uncle of St Cybi. A Latin Life says he first settled in "
        "Somerset, at the place later called Congresbury after him, where he drained the marsh into pasture and planted "
        "his staff of yew in his graveyard, and it grew into a famous tree.[[cite:f13a-lbs-cyngar]]",
        "He appears again, as an old man, in the Life of his nephew Cybi, who took him to Ireland and bought a cow so "
        "that his uncle could have milk, and then brought him back across the sea to Caernarfonshire. On Môn, Cyngar is "
        "honoured as the founder of Llangefni, though at his great age he can have done little more than settle in a "
        "cell. He is the patron too of Hope in Flintshire, once called Llangyngar, and his feast, 7 November, is kept in "
        "more than a dozen Welsh calendars from the late fifteenth century.[[cite:f13a-lbs-cyngar]]",
        "## Sir Gruffudd Llwyd of Tregarnedd",
        "Of all the men born near the town, Ednyfed Fychan’s great-grandson Sir Gruffudd Llwyd rose highest in his own "
        "day. Welsh pedigrees call him lord of Tregarnedd in Môn and of Dinorwig. In 1283 he was taken into the king’s "
        "household, and he was already a knight in 1301, when he did homage to Edward of Caernarfon as the new prince of "
        "Wales. From 1297 to 1314 he raised Welsh soldiers again and again for service in Flanders and Scotland, and "
        "fought in both.[[cite:f13a-dwb-gruffuddllwyd]]",
        "He was the first Cymro to serve widely as sheriff in North Wales, in Caernarfonshire, Môn and Meirionnydd, and "
        "he was forester of North Wales from 1307 to 1317. In January 1322, on the king’s orders, he took the castles of "
        "Holt, Welshpool and Mortimer’s stronghold of Chirk, and the Mortimers gave in. Later ages remembered that "
        "campaign as a rising of the Cymry, but in truth he did the king a crowning service. He died shortly before 12 "
        "July 1335, leaving a son, Ieuan, and seven daughters.[[cite:f13a-dwb-gruffuddllwyd]]",
        "## John Elias at Fron",
        "The great preacher who spent his last years in the town had come a long way to reach it. John Elias was "
        "christened on 6 May 1774, the son of Elias and Jane Jones of Brynllwyn Bach, Abererch, near Pwllheli, and he took "
        "the name of the grandfather who brought him up. He began to preach at Christmas 1794, and his fame soon spread "
        "through Wales. He settled on Môn at Llanfechell after his first marriage in 1799, and in 1811 he was one of the "
        "first ministers ordained by the Calvinistic Methodists.[[cite:f13a-dwb-johnelias]]",
        "He had wonderful gifts as a speaker, a strong face and a powerful voice, and he took a leading part in the "
        "Confession of Faith of 1823. He worked hard for the Bible Society and the London Missionary Society, and late in "
        "life he urged better education for ministers and encouraged Lewis Edwards to open his school at Bala in 1837. "
        "He died at Fron, Llangefni, on 8 June 1841, and was buried at Llanfaes, near Beaumaris.[[cite:"
        "f13a-dwb-johnelias]]",
        "## Fairs and the County Court",
        "By then Llangefni was the busy heart of the island. Its fairs were held six times a year, from March to October, "
        "and it had its own post office under Bangor. It was a polling place for the county election, and the county "
        "debt court of Llangefni, set up in 1847, served the whole of Môn. Three small houses built in 1796 gave poor "
        "families a home free of rent, and in 1812 six acres of Rhos-y-meirch common were given to the people, where six "
        "cottages were built with stone from three quarries in the parish.[[cite:f13a-lewis-llangefni]] From Cyngar’s "
        "cell to the county court, the town on the Cefni had become the centre of Môn.",
    ],
    cy=[
        "## Sant Cyngar",
        "Ymhell cyn y farchnad, llan Cyngar oedd y lle. Gwna’r Lives of the British Saints ef yn fab i Geraint, a gwympodd yn "
        "Llongborth, ac yn ewythr i Sant Cybi. Dywed Buchedd Ladin iddo ymgartrefu gyntaf yng Ngwlad yr Haf, yn y "
        "lle a elwid wedyn Congresbury ar ei ôl, lle draeniodd y gors yn borfa a phlannu ei ffon ywen yn ei fynwent, a "
        "thyfodd yn goeden enwog.[[cite:f13a-lbs-cyngar]]",
        "Ymddengys eto, yn hen ŵr, ym Muchedd ei nai Cybi, a aeth ag ef i Iwerddon a phrynu buwch fel y câi ei ewythr laeth, "
        "ac yna dod ag ef yn ôl dros y môr i sir Gaernarfon. Ym Môn anrhydeddir Cyngar fel sylfaenydd Llangefni, er na allai "
        "yn ei henaint wneud fawr mwy nag ymsefydlu mewn cell. Ef yw nawddsant yr Hôb yn sir y Fflint hefyd, a elwid gynt yn "
        "Llangyngar, a cheir ei ŵyl, 7 Tachwedd, mewn dros ddwsin o galendrau Cymreig o ddiwedd y bymthegfed ganrif.[[cite:"
        "f13a-lbs-cyngar]]",
        "## Syr Gruffudd Llwyd o Dregarnedd",
        "O’r holl wŷr a aned ger y dref, gor-ŵyr Ednyfed Fychan, Syr Gruffudd Llwyd, a gododd uchaf yn ei ddydd ei hun. "
        "Geilw’r achau ef yn arglwydd Tregarnedd ym Môn a Dinorwig. Yn 1283 fe’i derbyniwyd i lys y brenin, ac roedd eisoes "
        "yn farchog yn 1301, pan dalodd wrogaeth i Edward o Gaernarfon fel tywysog newydd Cymru. O 1297 hyd 1314 codai "
        "filwyr Cymreig dro ar ôl tro i wasanaethu yn Fflandrys a’r Alban, ac ymladdodd yn y ddwy.[[cite:"
        "f13a-dwb-gruffuddllwyd]]",
        "Ef oedd y Cymro cyntaf i wasanaethu’n helaeth fel siryf yng Ngogledd Cymru, yn sir Gaernarfon, Môn a Meirionnydd, "
        "a bu’n fforestwr Gogledd Cymru o 1307 hyd 1317. Ym mis Ionawr 1322, ar orchymyn y brenin, cipiodd gestyll Holt, y "
        "Trallwng a chadarnle Mortimer yn y Waun, ac ildiodd teulu Mortimer. Cofiodd oesoedd diweddarach yr ymgyrch honno fel "
        "codiad gan y Cymry, ond mewn gwirionedd gwnaeth gymwynas goronog i’r brenin. Bu farw ychydig cyn 12 Gorffennaf 1335, "
        "gan adael mab, Ieuan, a saith merch.[[cite:f13a-dwb-gruffuddllwyd]]",
        "## John Elias yn y Fron",
        "Roedd y pregethwr mawr a dreuliodd ei flynyddoedd olaf yn y dref wedi dod o bell i’w chyrraedd. Bedyddiwyd John Elias "
        "ar 6 Mai 1774, yn fab i Elias a Jane Jones o Frynllwyn Bach, Abererch, ger Pwllheli, a chymerodd enw’r taid a’i "
        "magodd. Dechreuodd bregethu Nadolig 1794, a lledodd ei glod yn fuan drwy Gymru. Ymgartrefodd ym Môn yn Llanfechell "
        "wedi ei briodas gyntaf yn 1799, ac yn 1811 roedd yn un o’r gweinidogion cyntaf a ordeiniwyd gan y Methodistiaid "
        "Calfinaidd.[[cite:f13a-dwb-johnelias]]",
        "Roedd ganddo ddoniau rhyfeddol fel siaradwr, wyneb cryf a llais nerthol, a bu ganddo ran flaenllaw yng Nghyffes Ffydd "
        "1823. Gweithiodd yn galed dros y Feibl Gymdeithas a Chymdeithas Genhadol Llundain, ac yn hwyr yn ei oes pwysodd am "
        "well addysg i weinidogion a chalonogi Lewis Edwards i agor ei ysgol yn y Bala yn 1837. Bu farw yn y Fron, Llangefni, "
        "ar 8 Mehefin 1841, a’i gladdu yn Llan-faes, ger Biwmares.[[cite:f13a-dwb-johnelias]]",
        "## Ffeiriau a’r llys sirol",
        "Erbyn hynny Llangefni oedd calon brysur yr ynys. Cynhelid ei ffeiriau chwe gwaith y flwyddyn, o Fawrth i Hydref, ac "
        "roedd ganddi ei swyddfa bost ei hun dan Fangor. Roedd yn fan pleidleisio yn etholiad y sir, a gwasanaethai llys "
        "mân-ddyledion sirol Llangefni, a sefydlwyd yn 1847, Fôn gyfan. Rhoddai tri thŷ bychan a godwyd yn 1796 gartref di-rent "
        "i deuluoedd tlawd, ac yn 1812 rhoddwyd chwe erw o gomin Rhos-y-meirch i’r bobl, lle codwyd chwe bwthyn â cherrig o "
        "dair chwarel yn y plwyf.[[cite:f13a-lewis-llangefni]] O gell Cyngar i’r llys sirol, roedd y dref ar lan Cefni wedi "
        "dod yn ganolfan Môn.",
    ],
)

# ---------- Rhossili ----------
_c("f13a-ggat-rhossili", ("Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent"),
   "Gower historic landscape characterisation: HLCA 031 Rhossili and Middleton",
   ("Glamorgan-Gwent Archaeological Trust, for Cadw (Heneb archive)",
    "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw (archif Heneb)"),
   ("Rhossili lay in the Welsh commote of Gŵyr, in the cantref of Eginog; it is possibly named in the Book of Llandaf "
    "about 650, which may show a main monastic estate here with cells elsewhere in Gower, and a charter of about 925 "
    "also refers to the monastery at Rhossili; William de Turberville granted the church, with those of Landimore and "
    "Llanrhidian, to the Knights Hospitaller of St John at Slebech between 1135 and 1230, and the Knights named the "
    "rectors until 1540, after which the Crown did so until 1920; in the thirteenth century there were two settlements "
    "with their own churches, and a dowry of 1217–20 names ‘Rhossili the greater and the less’; the lower settlement "
    "and its church have been proved by archaeology, and the two lived side by side until the late Middle Ages; the "
    "Norman doorway may have come from the lower church; on the old maps Rhossili was a small group of cottages and "
    "farms round the curving churchyard, with a sawpit on the Green, a quarry and a limekiln, and later a coastguard "
    "station; the Coastguard Cottages on the way to Worm’s Head, now the National Trust shop, were built in the 1930s; "
    "from the eighteenth to the twentieth century the area was almost all held by the Talbot family of Penrice; the churchyard is partly curving, on the tithe map of 1847 as now; about 1900 the hamlet of Middleton had a dozen whitewashed cottages roofed with slate or thatch, a shop, post "
    "office, blacksmith’s shop and the Ship inn, linked with Petty Officer Edgar Evans; a Wesleyan Methodist chapel was built in "
    "1887, and a smithy and a school followed.",
    "Roedd Rhosili yng nghwmwd Cymreig Gŵyr, yng nghantref Eginog; efallai ei henwi yn Llyfr Llandaf tua 650, a all "
    "ddangos prif ystad fynachaidd yma gyda chelloedd mewn mannau eraill yng Ngŵyr, a chyfeiria siarter tua 925 hefyd at y "
    "fynachlog yn Rhosili; rhoddodd William de Turberville yr eglwys, gyda rhai Landimôr a Llanrhidian, i Farchogion "
    "Ysbytywyr Sant Ioan yn Slebets rhwng 1135 a 1230, a phenodai’r Marchogion y rheithoriaid hyd 1540, ac wedyn y Goron "
    "hyd 1920; yn y drydedd ganrif ar ddeg roedd dau anheddiad â’u heglwysi eu hunain, ac enwa gwaddol o 1217–20 ‘Rhosili "
    "fwyaf a lleiaf’; profwyd yr anheddiad isaf a’i eglwys gan archaeoleg, a bu’r ddau ochr yn ochr hyd ddiwedd yr Oesoedd "
    "Canol; efallai i’r drws Normanaidd ddod o’r eglwys isaf; ar yr hen fapiau grŵp bach o fythynnod a ffermydd o gwmpas "
    "y fynwent grom oedd Rhosili, gyda phwll llifio ar y Lawnt, chwarel ac odyn galch, ac yn ddiweddarach orsaf gwylwyr y "
    "glannau; codwyd Bythynnod Gwylwyr y Glannau ar y ffordd i Ben Pyrod, siop yr Ymddiriedolaeth Genedlaethol bellach, "
    "yn y 1930au; o’r ddeunawfed i’r ugeinfed ganrif roedd bron y cyfan o’r ardal yn eiddo i deulu Talbot o Ben-rhys; mae’r fynwent yn rhannol grom, ar fap degwm 1847 fel heddiw; tua 1900 roedd gan bentrefan Middleton ddwsin o fythynnod gwyngalch â thoeau llechi neu wellt, siop, "
    "swyddfa bost, gefail a thafarn y Ship, a gysylltir â’r Prif Swyddog Edgar Evans; codwyd capel Wesleaidd yn 1887, a "
    "daeth gefail ac ysgol wedyn."),
   "https://heneb.org.uk/archive/ggat/cadw/historic_landscape/gower/english/Gower_031.htm")
_c("f13a-cadw-rhossilichurch", ("Cadw listing", "Rhestru Cadw"), "Church of St Mary, Rhossili (listed building 11547, Grade II*)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("A much restored church of the fourteenth century with a fine Norman south doorway of the twelfth century, unique "
    "in Gower and unlikely to be in its first place, as the hilltop site suggests a later foundation; local tradition "
    "says the arch came from the older church below the Down, and excavation shows dressed stone missing from that "
    "church’s chancel wall; the arch has two orders, the outer with two bands of chevrons and nook-shafts with carved "
    "capitals, a dogtooth label with a small carved head and carved heads at the ends; a finger sundial scratched on "
    "the left capital shows it was once an outside door; the tower, an addition, has a saddleback roof; a drawing of "
    "1855 by Caroline Lucas shows much decay, with a bare clay floor; in 1856, under the Rev. J. Ponsonby Lucas, £500 "
    "was spent reopening the chancel lancets, and in 1890 £905 more, with Ewan Christian as architect, most of it paid "
    "by Miss Talbot of Penrice: the church was re-roofed and repaved, the porch rebuilt and the low-side window "
    "reopened.",
    "Eglwys o’r bedwaredd ganrif ar ddeg a adnewyddwyd yn helaeth, gyda drws deheuol Normanaidd gwych o’r ddeuddegfed "
    "ganrif, unigryw yng Ngŵyr ac yn annhebyg o fod yn ei le cyntaf, gan fod y safle ar ben y bryn yn awgrymu sefydlu "
    "diweddarach; dywed traddodiad lleol i’r bwa ddod o’r eglwys hŷn islaw’r Bryn, a dengys cloddio fod cerrig nadd ar "
    "goll o fur cangell yr eglwys honno; mae dwy res i’r bwa, a’r allanol â dau fand o igam-ogam a cholofnau cornel â "
    "phriflythrennau cerfiedig, label dant ci gyda phen bach cerfiedig a phennau cerfiedig ar y ddau ben; dengys deial "
    "haul bys ar y briflythyren chwith mai drws allanol ydoedd unwaith; mae to talcen-cyfrwy i’r tŵr, a ychwanegwyd yn "
    "ddiweddarach; dengys llun o 1855 gan Caroline Lucas ddirywiad mawr, gyda llawr clai noeth; yn 1856, dan y Parch. J. "
    "Ponsonby Lucas, gwariwyd £500 yn ailagor ffenestri’r gangell, ac yn 1890 £905 yn rhagor, gydag Ewan Christian yn "
    "bensaer, y rhan fwyaf ohono wedi’i dalu gan Miss Talbot o Ben-rhys: rhoddwyd to a llawr newydd, ailgodwyd y porth ac "
    "ailagorwyd y ffenestr isel."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11547")

ADD["town:town-rhossili"] = dict(
    en=[
        "## Two Rhossilis",
        "The radar on the Down was one of the newest things ever built here, but the village itself is one of the oldest "
        "named places in Gower. In the Middle Ages Rhossili lay in the Welsh commote of Gŵyr, in the cantref of Eginog. "
        "It may be named in the Book of Llandaf about AD 650, in a charter that seems to show a great monastic estate "
        "here with cells elsewhere in Gower, and a charter of about AD 925 speaks of the monastery at Rhossili too.[[cite:"
        "f13a-ggat-rhossili]]",
        "After the Normans came, William de Turberville gave the church, with those of Landimore and Llanrhidian, to "
        "the Knights of St John at Slebech in Pembrokeshire, some time between 1135 and 1230. The Knights chose the "
        "rectors until 1540, and after them the Crown, until 1920. In the thirteenth century there were two villages, "
        "each with its own church: a marriage settlement of 1217 to 1220 names ‘Rhossili the greater and the less’. "
        "Digging has proved the lower village below the Down, with its church, and the two lived side by side until the "
        "late Middle Ages.[[cite:f13a-ggat-rhossili]]",
        "## The Norman Doorway",
        "The church of St Mary on the hilltop holds a treasure from those days. It is mostly a church of the fourteenth "
        "century, much restored, but its south doorway is a fine Norman arch of the twelfth century, unique in Gower. "
        "Local tradition says it was brought up from the older church below the Down, and digging there has shown that "
        "dressed stone is missing from that church’s chancel wall. The outer ring of the arch is carved with two bands "
        "of chevrons and stands on slender shafts with carved capitals, and a band of dogtooth runs round it with small "
        "carved heads. A finger sundial scratched on the left capital shows that it was once an outside door.[[cite:"
        "f13a-cadw-rhossilichurch,f13a-ggat-rhossili]]",
        "## Mending St Mary’s",
        "By the middle of the nineteenth century the church was in a poor way. A drawing of 1855 by Caroline Lucas "
        "shows how decayed it was, and its floor was of bare clay. In 1856, under the Rev. J. Ponsonby Lucas, £500 was "
        "spent, and the blocked lancet windows of the chancel were opened again. In 1890, still under Mr Lucas, another "
        "£905 was spent, with Ewan Christian as architect, and most of it was paid by Miss Talbot of Penrice: the church "
        "was given a new roof and floor, the porch was rebuilt and the old low-side window was opened and glazed.[[cite:"
        "f13a-cadw-rhossilichurch]]",
        "## Middleton and the Village",
        "From the eighteenth century to the twentieth almost all the land here belonged to the Talbots of Penrice, the family of the Miss Talbot who paid for the church to be mended. On the old maps Rhossili was only a small group of cottages and farms round its curving churchyard, with a "
        "sawpit on the Green, a quarry and an old limekiln, and later a coastguard station. The Coastguard Cottages on "
        "the way to Worm’s Head, now the National Trust shop, were built in the 1930s. About 1900 the hamlet of "
        "Middleton had a dozen whitewashed cottages roofed with slate or thatch, a shop, a post office, a blacksmith’s shop and the "
        "Ship inn, which is linked with Edgar Evans. A Wesleyan Methodist chapel was built in 1887, and a smithy and a "
        "school followed.[[cite:f13a-ggat-rhossili]] From the charters of the Book of Llandaf to the sailor who went to the "
        "Pole, the people of this small corner of Gower have left their mark on the land above the bay.",
    ],
    cy=[
        "## Dau Rosili",
        "Roedd y radar ar y Bryn yn un o’r pethau mwyaf newydd a godwyd yma erioed, ond mae’r pentref ei hun yn un o’r lleoedd "
        "hynaf a enwyd yng Ngŵyr. Yn yr Oesoedd Canol roedd Rhosili yng nghwmwd Cymreig Gŵyr, yng nghantref Eginog. Efallai "
        "ei fod wedi’i enwi yn Llyfr Llandaf tua 650 OC, mewn siarter sydd fel petai’n dangos ystad fynachaidd fawr yma gyda "
        "chelloedd mewn mannau eraill yng Ngŵyr, ac mae siarter o tua 925 OC yn sôn am y fynachlog yn Rhosili hefyd.[[cite:"
        "f13a-ggat-rhossili]]",
        "Wedi i’r Normaniaid ddod, rhoddodd William de Turberville yr eglwys, gyda rhai Landimôr a Llanrhidian, i Farchogion "
        "Sant Ioan yn Slebets yn sir Benfro, rywbryd rhwng 1135 a 1230. Dewisai’r Marchogion y rheithoriaid hyd 1540, ac ar "
        "eu hôl y Goron, hyd 1920. Yn y drydedd ganrif ar ddeg roedd dau bentref, pob un â’i eglwys ei hun: mae cytundeb "
        "priodas o 1217 i 1220 yn enwi ‘Rhosili fwyaf a lleiaf’. Profodd cloddio’r pentref isaf islaw’r Bryn, gyda’i eglwys, "
        "a bu’r ddau ochr yn ochr hyd ddiwedd yr Oesoedd Canol.[[cite:f13a-ggat-rhossili]]",
        "## Y drws Normanaidd",
        "Mae eglwys y Santes Fair ar ben y bryn yn cadw trysor o’r dyddiau hynny. Eglwys o’r bedwaredd ganrif ar ddeg ydyw "
        "gan mwyaf, wedi’i hadnewyddu’n helaeth, ond bwa Normanaidd gwych o’r ddeuddegfed ganrif yw ei drws deheuol, unigryw "
        "yng Ngŵyr. Dywed traddodiad lleol iddo gael ei ddwyn i fyny o’r eglwys hŷn islaw’r Bryn, a dangosodd cloddio yno "
        "fod cerrig nadd ar goll o fur cangell yr eglwys honno. Mae cylch allanol y bwa wedi’i gerfio â dau fand o igam-ogam "
        "ac yn sefyll ar golofnau main â phriflythrennau cerfiedig, a rhed band o ddant ci o’i amgylch gyda phennau bychain "
        "cerfiedig. Dengys deial haul bys a grafwyd ar y briflythyren chwith mai drws allanol ydoedd unwaith.[[cite:"
        "f13a-cadw-rhossilichurch,f13a-ggat-rhossili]]",
        "## Trwsio’r Santes Fair",
        "Erbyn canol y bedwaredd ganrif ar bymtheg roedd yr eglwys mewn cyflwr gwael. Dengys llun o 1855 gan Caroline Lucas "
        "mor ddadfeiliedig ydoedd, a llawr o glai noeth oedd iddi. Yn 1856, dan y Parch. J. Ponsonby Lucas, gwariwyd £500, ac "
        "ailagorwyd ffenestri main y gangell a fu ynghau. Yn 1890, dan Mr Lucas o hyd, gwariwyd £905 arall, gydag Ewan "
        "Christian yn bensaer, a thalodd Miss Talbot o Ben-rhys y rhan fwyaf ohono: cafodd yr eglwys do a llawr newydd, "
        "ailgodwyd y porth ac agorwyd a gwydrwyd yr hen ffenestr isel.[[cite:f13a-cadw-rhossilichurch]]",
        "## Middleton a’r pentref",
        "O’r ddeunawfed ganrif hyd yr ugeinfed roedd bron yr holl dir yma’n eiddo i deulu Talbot o Ben-rhys, teulu’r Miss Talbot a dalodd am drwsio’r eglwys. Ar yr hen fapiau nid oedd Rhosili ond grŵp bach o fythynnod a ffermydd o gwmpas ei mynwent grom, gyda phwll llifio "
        "ar y Lawnt, chwarel a hen odyn galch, ac yn ddiweddarach orsaf gwylwyr y glannau. Codwyd Bythynnod Gwylwyr y Glannau "
        "ar y ffordd i Ben Pyrod, siop yr Ymddiriedolaeth Genedlaethol bellach, yn y 1930au. Tua 1900 roedd gan bentrefan "
        "Middleton ddwsin o fythynnod gwyngalch â thoeau llechi neu wellt, siop, swyddfa bost, gefail a thafarn y Ship, a "
        "gysylltir ag Edgar Evans. Codwyd capel Methodistiaid Wesleaidd yn 1887, a daeth gefail ac ysgol wedyn.[[cite:"
        "f13a-ggat-rhossili]] O siarteri Llyfr Llandaf i’r morwr a aeth i’r Pegwn, mae pobl y gornel fach hon o Ŵyr wedi "
        "gadael eu hôl ar y tir uwchben y bae.",
    ],
)

# ---------- Beddgelert ----------
_c("f13a-lewis-beddgelert", _SL, "Bethgelart (Bedd-Gelert)", _LEWIS,
   ("The parish was anciently called Llan-Ybor; Mr Rowlands traced the religious house to a time before Owain Gwynedd, "
    "who endowed it with lands, increased by Llywelyn; nearly destroyed by fire about 1283, it was repaired by Edward I "
    "with Anian, bishop of Bangor, who granted indulgences to all who helped rebuild it and described it as the oldest "
    "religious house in Wales except Bardsey and Bangor Is-coed; Henry VIII annexed it to Chertsey abbey and then gave "
    "it with Chertsey to Bisham; its revenue at the Dissolution was £69 3s 8d; the parish church is thought to be the "
    "priory church, its work matching the rebuilding under Edward I; Edward VI granted its Caernarfonshire lands to "
    "Robert and Henry Bodvel; the parish covers 26,716 acres, reaching to the summit of Snowdon, with Moel Hebog, Aran, "
    "Craig Goch, Mynydd Mawr and part of Moel Siabod; the village, where an excellent inn had been built for the "
    "growing number of visitors, stands where the Glaslyn and Colwyn meet; Llyn Cwellyn, more than a mile and a half "
    "long, holds char, and above it on a rocky height is Castell Cidwm, a natural fortress guarding a pass into Snowdon, where the Welsh from the earliest ages found a secure retreat in danger and a rallying point; in Nant Gwynant, a vale unsurpassed for picturesque beauty and the road to Capel Curig, "
    "a battle was fought in the reign of Edward IV between the forces of the earl of Pembroke and those of Ieuan ap "
    "Robert; Dinas Emrys has walls of loose stones, an entrance guarded by two towers and foundations of round "
    "buildings with walls about five feet thick; on Llyn Gwynant are the ruins of Capel Nant Gwynant, which belonged to "
    "Beddgelert; the road through the pass of Llanberis to Caernarfon opened in 1831; at Pont Aberglaslyn a bridge of "
    "one arch, thirty feet in span, crosses a deep chasm between steep precipices, at the end of a narrow pass between towering cliffs, and marks the boundary of Caernarfonshire and Merioneth; near Pont Aberglaslyn copper ore was found in great abundance, worked long ago, renewed about 1800 when prices were high, and reopened in 1819, after which many hundred tons were raised every year for some years; slate was quarried; fairs were held on 18 August and 23 September; the church of St Mary, once part of the priory, is 77 feet long and 26½ wide, in the Early English style, with two tall sharply pointed arches in the north wall that once opened into a north aisle and an east window of three lancet lights; the Calvinistic Methodists had a chapel in the village and three more in the parish; here "
    "the princes of Meirion are said to have received the cross from Archbishop Baldwin when he was preaching the crusades throughout Wales.",
    "Llan-Ybor oedd hen enw’r plwyf; olrheiniodd Mr Rowlands y tŷ crefydd i gyfnod cyn Owain Gwynedd, a’i gwaddolodd â "
    "thiroedd, a ychwanegwyd atynt gan Lywelyn; bu bron i dân ei ddinistrio tua 1283, a’i atgyweirio gan Edward I gydag "
    "Anian, esgob Bangor, a roddodd faddeuebau i bawb a helpai ei ailgodi a’i ddisgrifio fel y tŷ crefydd hynaf yng "
    "Nghymru ac eithrio Enlli a Bangor Is-coed; cysylltodd Harri VIII ef ag abaty Chertsey ac yna ei roi gyda Chertsey i "
    "Bisham; ei incwm adeg y Diddymu oedd £69 3s 8c; credir mai eglwys y priordy yw eglwys y plwyf, a’i gwaith yn cyfateb "
    "i’r ailgodi dan Edward I; rhoddodd Edward VI ei diroedd yn sir Gaernarfon i Robert a Henry Bodfel; mae’r plwyf yn "
    "26,716 erw, yn cyrraedd copa’r Wyddfa, gyda Moel Hebog, yr Aran, Craig Goch, Mynydd Mawr a rhan o Foel Siabod; saif "
    "y pentref, lle codwyd tafarn ragorol i’r nifer cynyddol o ymwelwyr, lle cyferfydd Glaslyn a Cholwyn; mae Llyn "
    "Cwellyn, dros filltir a hanner o hyd, yn dal torgoch, ac uwch ei ben ar graig mae Castell Cidwm, caer naturiol yn gwarchod bwlch i "
    "Eryri, lle cafodd y Cymry o’r oesoedd cynharaf loches ddiogel mewn perygl a man i ymgynnull; yn Nant Gwynant, dyffryn diguro ei harddwch a ffordd Capel Curig, ymladdwyd brwydr yn oes Edward IV rhwng lluoedd iarll Penfro a rhai Ieuan ap Robert; mae gan "
    "Ddinas Emrys furiau o gerrig rhydd, mynedfa a warchodid gan ddau dŵr a sylfeini adeiladau crwn â muriau tua phum "
    "troedfedd o drwch; ar Lyn Gwynant mae adfeilion Capel Nant Gwynant, a berthynai i Feddgelert; agorwyd y ffordd drwy "
    "fwlch Llanberis i Gaernarfon yn 1831; ym Mhont Aberglaslyn croesa pont un bwa, deg troedfedd ar hugain o rychwant, "
    "hollt ddofn rhwng clogwyni serth, ar ben bwlch cul rhwng creigiau uchel, a nodi’r ffin rhwng sir Gaernarfon a Meirionnydd; ger Pont Aberglaslyn cafwyd mwyn copr yn helaeth iawn, a weithiwyd ers talwm, a adnewyddwyd tua 1800 pan oedd prisiau’n uchel, ac a ailagorwyd yn 1819, ac wedyn codwyd cannoedd lawer o dunelli bob blwyddyn am rai blynyddoedd; cloddid llechi; cynhelid ffeiriau ar 18 Awst a 23 Medi; mae eglwys y Santes Fair, a fu’n rhan o’r priordy, yn 77 troedfedd o hyd a 26½ o led, yn yr arddull Seisnig Gynnar, gyda dau fwa uchel pigfain yn y mur gogleddol a agorai gynt i ystlys ogleddol a ffenestr ddwyreiniol o dair lansed; roedd gan y Methodistiaid Calfinaidd gapel yn y pentref a thri arall yn y plwyf; yma, meddir, y derbyniodd tywysogion Meirion y groes "
    "gan yr Archesgob Baldwin pan bregethai’r croesgadau drwy Gymru."),
   _BHO + "pp68-81")

ADD["town:town-beddgelert"] = dict(
    en=[
        "## Fire and Rebuilding",
        "The visitors who came to see the grave also came to see the old priory church, whose story is longer than any "
        "ballad. In 1849 Samuel Lewis recorded that the parish was once called Llan-Ybor, and that the antiquary Mr "
        "Rowlands traced the religious house back to before the time of Owain Gwynedd, who gave it lands, and Llywelyn "
        "added more. About 1283 it was nearly destroyed by fire. Edward I helped to repair it, and Anian, bishop of "
        "Bangor, granted indulgences to all who gave towards the rebuilding, calling it the oldest religious house in "
        "Wales except Ynys Enlli and Bangor Is-coed.[[cite:f13a-lewis-beddgelert]]",
        "It lasted until the time of Henry VIII, who joined it to Chertsey abbey in Surrey and then gave it, with "
        "Chertsey, to Bisham abbey in Berkshire. At the Dissolution its income was £69 3s 8d. The parish church is "
        "thought to be the priory church itself, and its work matches the rebuilding of Edward I’s time. In the second "
        "year of Edward VI the priory’s lands in Caernarfonshire went to Robert and Henry Bodvel.[[cite:"
        "f13a-lewis-beddgelert]]",
        "The church of St Mary that came down from the priory was 77 feet long and 26½ feet wide, built in the Early English style. In its north wall stood two tall, sharply pointed arches that had once opened into a north aisle, and at the east end was a fine window of three lancet lights.[[cite:f13a-lewis-beddgelert]]",
        "## Between Two Rivers, Under Snowdon",
        "The village stands where the Glaslyn and the Colwyn meet, and by 1849 an excellent inn had been built there for "
        "the growing number of visitors. The parish was huge, 26,716 acres of pasture and mountain sheep-walks, reaching "
        "to the summit of Snowdon itself and taking in Moel Hebog, Aran, Craig Goch, Mynydd Mawr and part of Moel "
        "Siabod. To the north-west lies Llyn Cwellyn, more than a mile and a half long, its clear water full of char, "
        "and above it on a rocky height stands Castell Cidwm, a natural fortress guarding a pass into Eryri, where the "
        "Cymry had always found a refuge in danger and a place to rally.[[cite:f13a-lewis-beddgelert]]",
        "## Nant Gwynant",
        "North-east of the village the road to Capel Curig runs up Nant Gwynant, which Lewis called unsurpassed for "
        "beauty. It was here, in the reign of Edward IV, that the forces of the earl of Pembroke fought those of Ieuan "
        "ap Robert. A mile up the valley rises Dinas Emrys, whose summit was walled with loose stones, its entrance "
        "guarded by two towers, with the foundations of round buildings inside whose walls were about five feet thick. "
        "On the shore of Llyn Gwynant stood the ruins of a small chapel, Capel Nant Gwynant, which belonged to "
        "Beddgelert.[[cite:f13a-lewis-beddgelert]]",
        "## The Pass of Aberglaslyn",
        "To the south the Glaslyn rushes through the narrow pass of Aberglaslyn, between great cliffs that rise above "
        "one another. At its end a bridge of a single arch, thirty feet across, leaps a deep chasm, and it marks the "
        "boundary between Caernarfonshire and Meirionnydd. Near the bridge copper ore was found in great abundance. It had been worked long before, was taken up again about 1800 when prices were high, and from 1819 many hundred tons were raised every year for some years; slate was quarried in the parish too.[[cite:f13a-lewis-beddgelert]] Here, it was told, the princes of Meirion took the cross from "
        "Archbishop Baldwin when he preached the Crusade through Wales.[[cite:f13a-lewis-beddgelert]] From the priory "
        "to the pass, Beddgelert has always been a meeting place of rivers, roads and travellers at the heart of Eryri.",
    ],
    cy=[
        "## Tân ac ailgodi",
        "Deuai’r ymwelwyr a ddaeth i weld y bedd hefyd i weld hen eglwys y priordy, y mae ei hanes yn hwy nag unrhyw faled. "
        "Yn 1849 cofnododd Samuel Lewis mai Llan-Ybor oedd enw’r plwyf unwaith, ac i’r hynafiaethydd Mr Rowlands olrhain y tŷ "
        "crefydd yn ôl i gyfnod cyn Owain Gwynedd, a roddodd diroedd iddo, ac ychwanegodd Llywelyn ragor. Tua 1283 bu bron "
        "i dân ei ddinistrio. Helpodd Edward I i’w atgyweirio, a rhoddodd Anian, esgob Bangor, faddeuebau i bawb a roddai at "
        "yr ailgodi, gan ei alw’n dŷ crefydd hynaf Cymru ac eithrio Ynys Enlli a Bangor Is-coed.[[cite:f13a-lewis-beddgelert]]",
        "Parhaodd hyd oes Harri VIII, a’i cysylltodd ag abaty Chertsey yn Surrey ac yna ei roi, gyda Chertsey, i abaty Bisham "
        "yn Berkshire. Adeg y Diddymu ei incwm oedd £69 3s 8c. Credir mai eglwys y priordy ei hun yw eglwys y plwyf, ac mae ei "
        "gwaith yn cyfateb i’r ailgodi yn oes Edward I. Yn ail flwyddyn Edward VI aeth tiroedd y priordy yn sir Gaernarfon i "
        "Robert a Henry Bodfel.[[cite:f13a-lewis-beddgelert]]",
        "Roedd eglwys y Santes Fair a ddaeth i lawr o’r priordy yn 77 troedfedd o hyd a 26½ troedfedd o led, wedi’i chodi yn yr arddull Seisnig Gynnar. Yn ei mur gogleddol safai dau fwa uchel, pigfain a agorai gynt i ystlys ogleddol, ac yn y pen dwyreiniol roedd ffenestr hardd o dair lansed.[[cite:f13a-lewis-beddgelert]]",
        "## Rhwng dwy afon, dan yr Wyddfa",
        "Saif y pentref lle cyferfydd Glaslyn a Cholwyn, ac erbyn 1849 roedd tafarn ragorol wedi’i chodi yno i’r nifer "
        "cynyddol o ymwelwyr. Roedd y plwyf yn enfawr, 26,716 erw o borfa a rhosydd defaid mynydd, yn cyrraedd copa’r Wyddfa "
        "ei hun ac yn cynnwys Moel Hebog, yr Aran, Craig Goch, Mynydd Mawr a rhan o Foel Siabod. I’r gogledd-orllewin gorwedd "
        "Llyn Cwellyn, dros filltir a hanner o hyd, a’i ddŵr clir yn llawn torgoch, ac uwch ei ben ar graig saif Castell "
        "Cidwm, caer naturiol yn gwarchod bwlch i Eryri, lle cafodd y Cymry loches mewn perygl a man i ymgynnull erioed."
        "[[cite:f13a-lewis-beddgelert]]",
        "## Nant Gwynant",
        "I’r gogledd-ddwyrain o’r pentref rhed y ffordd i Gapel Curig i fyny Nant Gwynant, a alwodd Lewis yn ddiguro ei "
        "harddwch. Yma, yn oes Edward IV, yr ymladdodd lluoedd iarll Penfro yn erbyn rhai Ieuan ap Robert. Filltir i fyny’r "
        "cwm cwyd Dinas Emrys, a’i gopa wedi’i amgylchynu â muriau o gerrig rhydd, ei fynedfa’n cael ei gwarchod gan ddau dŵr, "
        "gyda sylfeini adeiladau crwn y tu mewn a’u muriau tua phum troedfedd o drwch. Ar lan Llyn Gwynant safai adfeilion "
        "capel bychan, Capel Nant Gwynant, a berthynai i Feddgelert.[[cite:f13a-lewis-beddgelert]]",
        "## Bwlch Aberglaslyn",
        "I’r de rhuthra Glaslyn drwy fwlch cul Aberglaslyn, rhwng clogwyni mawr sy’n codi’r naill uwchben y llall. Ar ei ben "
        "neidia pont un bwa, deg troedfedd ar hugain ar draws, dros hollt ddofn, ac mae’n nodi’r ffin rhwng sir Gaernarfon a "
        "Meirionnydd. Ger y bont cafwyd mwyn copr yn helaeth iawn. Fe’i gweithiwyd ymhell cyn hynny, ei ailgychwyn tua 1800 pan oedd prisiau’n uchel, ac o 1819 codwyd cannoedd lawer o dunelli bob blwyddyn am rai blynyddoedd; cloddid llechi yn y plwyf hefyd.[[cite:f13a-lewis-beddgelert]] Yma, meddid, y cymerodd tywysogion Meirion y groes gan yr Archesgob Baldwin pan bregethai’r Groesgad "
        "drwy Gymru.[[cite:f13a-lewis-beddgelert]] O’r priordy i’r bwlch, bu Beddgelert erioed yn fan cyfarfod afonydd, "
        "ffyrdd a theithwyr yng nghanol Eryri.",
    ],
)

# ---------- Tintern ----------
ADD["town:town-tintern"] = dict(
    en=[
        "## The Daughters of Tintern",
        "St Michael’s served the village, but the abbey had served a far wider family. The monks who came to Tintern in "
        "1131 were sent from L’Aumône in France, itself a daughter of Cîteaux, and Tintern was the first Cistercian house "
        "in Wales and the second in the British Isles, after Waverley. In time it became a mother house too. By 1139 it "
        "had sent a colony of its own monks to found Kingswood in Gloucestershire, and in 1201 to 1203 it sent its second "
        "and last colony across the sea to found Tintern Parva in Ireland. In 1535 it was the wealthiest abbey in "
        "Wales.[[cite:g04-cist-tintern]] Walter de Clare died without children, and the patronage passed to Gilbert Strongbow, lord of Chepstow and earl of Pembroke, whose heirs added to the abbey’s lands; William of Worcester kept a list of its benefactors.[[cite:g1c-coxe-tintern]]",
        "At first the monks lived in buildings of timber, and by the middle of the twelfth century they had a modest "
        "church and cloister of stone. Their lands were divided into granges, farms worked by the lay brothers of the "
        "order.[[cite:lp-tintern-coflein]]",
        "## The Great Church",
        "The church that still stands was begun about 1269, and the first Mass at its high altar was heard in 1288. It is "
        "built of the local red sandstone and is about 72 metres long, and its "
        "style passes from Early English to the full Decorated. Roger Bigod’s gift of lands in Norfolk in 1302 let the "
        "monks finish it.[[cite:g04-cadw-tintern]] Its great west front has a window of seven lancets, and Cadw counts "
        "the church one of the masterpieces of British Gothic architecture. So grateful were the monks to their patron "
        "that they were still giving alms on Bigod’s behalf in 1535.[[cite:g04-cadwvisit-tintern]]",
        "## The Last Monks and the Earls",
        "A year later it was all over. Tintern surrendered in the first round of the Dissolution, and the abbey closed on "
        "8 September 1536.[[cite:g04-cadwvisit-tintern,g04-cadw-tintern]] William Coxe found that only thirteen monks "
        "were left at the end, and that the site was granted to Henry, second earl of Worcester, and passed in time to the "
        "dukes of Beaufort.[[cite:g1c-coxe-tintern]] The fourth duke repaired the ruins about 1750, and from then on the "
        "abbey became a major attraction for visitors.[[cite:g04-ggat-tintern]]",
        "## Gilpin and the Picturesque",
        "The man who did most to bring the visitors was William Gilpin. He visited in 1770, and his "
        "Observations on the River Wye, published in 1782, made Tintern a great attraction.[[cite:g04-cadw-tintern]] "
        "Gilpin judged the abbey by how well it would look in a picture: he thought it too regular when seen from far "
        "away, but better close at hand. Painters and poets followed him, J. M. W. Turner and William Wordsworth among "
        "them.[[cite:g04-ggat-tintern]]",
        "Coxe, coming down the river some years later, felt no such doubts. Inside the church, he wrote, the view "
        "‘called forth an instantaneous burst of admiration, and filled me with delight’, and he praised ‘the regularity "
        "of the plan, the lightness of the architecture, and the delicacy of the ornaments’. The roof had fallen, but the "
        "shell stood whole; the great east window filled the whole breadth of the choir, divided by a slender shaft at least fifty feet high, and the floor was smooth turf scattered with carved stones.[[cite:g1c-coxe-tintern]] When the "
        "Wye Valley Railway opened in 1876 it made Tintern a destination for visitors from all over the world, and the "
        "abbey of 1131 still draws them down to the Welsh bank of the Wye.[[cite:g04-ggat-tintern]]",
    ],
    cy=[
        "## Merched Tyndyrn",
        "Gwasanaethai eglwys Sant Mihangel y pentref, ond roedd yr abaty wedi gwasanaethu teulu llawer ehangach. Anfonwyd y "
        "mynaich a ddaeth i Dyndyrn yn 1131 o L’Aumône yn Ffrainc, a oedd ei hun yn ferch i Cîteaux, a Thyndyrn oedd y tŷ "
        "Sistersaidd cyntaf yng Nghymru a’r ail yn Ynysoedd Prydain, wedi Waverley. Ymhen amser daeth yn fam-dŷ hefyd. Erbyn "
        "1139 roedd wedi anfon nythfa o’i mynaich ei hun i sefydlu Kingswood yn Swydd Gaerloyw, ac yn 1201 i 1203 anfonodd ei "
        "hail nythfa a’r olaf dros y môr i sefydlu Tintern Parva yn Iwerddon. Yn 1535 hwn oedd abaty cyfoethocaf Cymru.[[cite:"
        "g04-cist-tintern]] Bu farw Walter de Clare yn ddi-blant, ac aeth y nawdd i Gilbert Strongbow, arglwydd Cas-gwent ac iarll Penfro, a ychwanegodd ei etifeddion at diroedd yr abaty; cadwodd William Worcester restr o’i gymwynaswyr.[[cite:g1c-coxe-tintern]]",
        "Ar y dechrau trigai’r mynaich mewn adeiladau pren, ac erbyn canol y ddeuddegfed ganrif roedd ganddynt eglwys a "
        "chlwystr cymedrol o gerrig. Rhannwyd eu tiroedd yn faenorydd, ffermydd a weithid gan frodyr lleyg yr urdd.[[cite:"
        "lp-tintern-coflein]]",
        "## Yr eglwys fawr",
        "Dechreuwyd yr eglwys sy’n sefyll o hyd tua 1269, a chlywyd yr Offeren gyntaf wrth ei hallor uchel yn 1288. Fe’i "
        "codwyd o dywodfaen coch lleol ac mae tua 72 metr o hyd, ac mae ei harddull yn "
        "newid o’r Seisnig Cynnar i’r Addurnedig llawn. Galluogodd rhodd Roger Bigod o diroedd yn Norfolk yn "
        "1302 y mynaich i’w gorffen.[[cite:g04-cadw-tintern]] Mae ffenestr o saith lansed yn ei ffryntiad gorllewinol mawr, ac "
        "mae Cadw yn cyfrif yr eglwys yn un o gampweithiau pensaernïaeth Gothig Prydain. Mor ddiolchgar oedd y mynaich i’w "
        "noddwr nes eu bod yn dal i roi elusen ar ran Bigod yn 1535.[[cite:g04-cadwvisit-tintern]]",
        "## Y mynaich olaf a’r ieirll",
        "Flwyddyn yn ddiweddarach roedd y cyfan ar ben. Ildiodd Tyndyrn yng nghylch cyntaf y Diddymu, a chaeodd yr abaty ar 8 "
        "Medi 1536.[[cite:g04-cadwvisit-tintern,g04-cadw-tintern]] Cafodd William Coxe mai tri ar ddeg o fynaich yn unig oedd "
        "ar ôl ar y diwedd, ac i’r safle gael ei roi i Harri, ail iarll Caerwrangon, a mynd ymhen amser i ddugiaid Beaufort."
        "[[cite:g1c-coxe-tintern]] Atgyweiriodd y pedwerydd dug yr adfeilion tua 1750, ac o hynny ymlaen daeth yr abaty yn "
        "atyniad mawr i ymwelwyr.[[cite:g04-ggat-tintern]]",
        "## Gilpin a’r darluniadwy",
        "Y gŵr a wnaeth fwyaf i ddenu’r ymwelwyr oedd William Gilpin. Ymwelodd yn 1770, a gwnaeth ei Observations "
        "on the River Wye, a gyhoeddwyd yn 1782, Dyndyrn yn atyniad mawr.[[cite:g04-cadw-tintern]] Barnai Gilpin yr abaty yn "
        "ôl pa mor dda yr edrychai mewn llun: credai ei fod yn rhy reolaidd o bell, ond yn well yn agos. Dilynodd arlunwyr a "
        "beirdd ef, J. M. W. Turner a William Wordsworth yn eu plith.[[cite:g04-ggat-tintern]]",
        "Ni theimlai Coxe, wrth ddod i lawr yr afon rai blynyddoedd wedyn, unrhyw amheuaeth o’r fath. Y tu mewn i’r "
        "eglwys, ysgrifennodd, cododd yr olygfa ynddo edmygedd sydyn a’i lenwi â hyfrydwch, a chanmolodd reoleidd-dra’r "
        "cynllun, ysgafnder y bensaernïaeth a cheinder yr addurniadau. Roedd y to wedi syrthio, ond safai’r gragen yn gyfan; llenwai’r ffenestr ddwyreiniol fawr holl led y côr, wedi’i rhannu gan golofn fain o leiaf hanner can troedfedd o uchder, a "
        "thywarchen lefn oedd y llawr gyda cherrig cerfiedig ar wasgar.[[cite:g1c-coxe-tintern]] Pan agorodd Rheilffordd "
        "Dyffryn Gwy yn 1876 gwnaeth Dyndyrn yn gyrchfan i ymwelwyr o bob rhan o’r byd, ac mae abaty 1131 yn dal i’w denu i "
        "lawr i lan Gymreig afon Gwy.[[cite:g04-ggat-tintern]]",
    ],
)
