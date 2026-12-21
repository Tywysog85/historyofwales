"""Shorter castle pages (Ifan, 7 December 2026: one five-minute page for each "group C" castle). File b33:
Plas Baglan (new place "plas-baglan", the stone court of the lords of Afan above Cwm Baglan, near Port Talbot; it also
has a short section on the shared page "southern-royal-seats", which is kept), Prestatyn Castle (new place
"prestatyn-castle", the motte of Robert Banastre taken by Owain Gwynedd in 1167) and Rudbaxton Rath (new place
"rudbaxton-rath", the great ringed earthwork of St Leonard's chapel near Haverfordwest). Same format as
src/place_long_castle_b01.py, written as (English, Cymraeg) pairs. None of the three had a place, LONG, GROW or ADD
entry before, so nothing old was taken out.

New sources, prefix cb33-, each opened and read on 21 December 2026: G. T. Clark, Cartae et alia munimenta quae ad
dominium de Glamorgancia pertinent (1910), vol. II pp. 651 and 656, vol. VI pp. 2275-2276 and 2287; G. T. Clark, The
Land of Morgan (1883), pp. 33 and 38-39; Thomas Pennant, Tours in Wales, ed. John Rhys (1883), vol. I p. 37 and vol. II
pp. 111-112; J. E. Lloyd, A History of Wales (1911), vol. I pp. 199, 201 and 242, vol. II pp. 366, 516 and 720;
Richard Fenton, A Historical Tour through Pembrokeshire (1811), pp. 327-328 and 357; RCAHMW, Inventory VII: County of
Pembroke (1925), pp. xxxvii, xlvi-xlvii and 315-317; William Llewellin, 'The Raths of Pembrokeshire', Archaeologia
Cambrensis, 3rd series, vol. X (1864), pp. 1-2 and 12-13; Samuel Lewis, A Topographical Dictionary of Wales (1849,
British History Online: Prestatyn, Rudbaxton). The Cadw keys give only what Cadw's own list of scheduled monuments
holds for each site (name, number, kind, period, community). Older keys reused for what their notes say: srs-gh-baglan,
srs-calon-afan, la-clark, la-charters, la-lloyd, la-brut, la-gerald, la-dwb-caradog, la-dwb-morgan, la-dwb-gam,
la-dwb-fychan, f29a-lewis-baglan, v17c7-cadw-baglan-old, sp-baglan-lbs, g24-lewis-prestatyn,
g24-coflein-prestatyncastle, b3f-brut-1167, b3f-lloyd-1157, b3f-lloyd-1165, cb15-lloyd-wizo, cb15-lloyd-1147,
cb15-lloyd-1193, ch1-brut-wiston, b3g-brut-1220, e8c-dwb-picton.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_CARTAE = ("G. T. Clark (Cardiff: William Lewis, 1910); Internet Archive", "G. T. Clark (Caerdydd: William Lewis, 1910); Internet Archive")
_MORGAN = ("G. T. Clark (London: Wyman, 1883); Internet Archive", "G. T. Clark (Llundain: Wyman, 1883); Internet Archive")
_PENNANT = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883); Internet Archive",
            "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive")
_FENTON = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
           "Richard Fenton (Llundain: Longman, Hurst, Rees ac Orme, 1811); Internet Archive")
_RCP = ("Royal Commission on Ancient and Historical Monuments in Wales and Monmouthshire (London: HMSO, 1925); Internet Archive",
        "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1925); Internet Archive")
_AC = ("William Llewellin, Archaeologia Cambrensis, 3rd series, vol. X (London, 1864); Internet Archive",
       "William Llewellin, Archaeologia Cambrensis, 3edd gyfres, cyf. X (Llundain, 1864); Internet Archive")

_LLOYD1_URL = _AO + "historyofwalesfr01lloyuoft"
_LLOYD2_URL = _AO + "historyofwalesfr02lloyuoft"
_RCP_URL = _AO + "bwb_KV-186-425"

# ---------- Plas Baglan ----------
_s("cb33-cadw-baglan", "Cadw", "Cadw", "Plas Baglan: scheduled monument GM358", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Plas Baglan’, number GM358, as a medieval castle in the community of "
   "Baglan, Neath Port Talbot. The same list holds ‘Ruins of St Baglan’s Church’, number GM428, a medieval church in "
   "the same community.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Plas Baglan’, rhif GM358, yn gastell canoloesol yng nghymuned "
   "Baglan, Castell-nedd Port Talbot. Yn yr un rhestr mae ‘Ruins of St Baglan’s Church’, rhif GM428, eglwys ganoloesol "
   "yn yr un gymuned.",
   _SAM + "318")
_s("cb33-extent-1262", "Clark, Cartae, vol. II", "Clark, Cartae, cyf. II",
   "Cartae et alia munimenta quae ad dominium de Glamorgancia pertinent, vol. II, pp. 651 and 656: the Extent of the "
   "county of Glamorgan", *_CARTAE,
   "p. 651, the Extent of the county of Glamorgan, among the holders: ‘Morganus Vochan tenet dimidiam cummod in Bagelan "
   "per Walescariam et non facit aliquod servicium nisi heriettum videlicet equum et arma cum moriatur’ (Morgan Fychan "
   "holds half a commote in Bagelan by Welshry and does no service but a heriot, that is a horse and arms, when he "
   "dies); the two sons of Morgan ab Cadwallon hold half a commote in Glynrhondda, Griffid ab Rees two commotes in "
   "Senghenydd and Morediht ab Griffid one commote in Machein, ‘ut supra’; p. 656, Clark’s note: the Survey supports "
   "the disposition of the hill country among the greater Welsh lords, ‘of whom Morgan Vachan, head of the Jestyn "
   "branch of Avan, had Baglan, that is to say, the lands from Aberavan to the Nedd, most of which came afterwards to "
   "the Houses of Margam and Neath’; the sons of Morgan ap Cadwallan, also from Jestyn, had half a commote, or Welsh "
   "hundred, in Glyn Rhondda.",
   "t. 651, Arolwg sir Forgannwg, ymhlith y deiliaid: ‘Morganus Vochan tenet dimidiam cummod in Bagelan per "
   "Walescariam et non facit aliquod servicium nisi heriettum videlicet equum et arma cum moriatur’ (deil Morgan "
   "Fychan hanner cwmwd ym Magelan drwy gyfraith Gymreig ac nid yw’n gwneud unrhyw wasanaeth ond ebediw, sef march ac "
   "arfau, pan fo farw); deil dau fab Morgan ap Cadwallon hanner cwmwd yng Nglynrhondda, Gruffudd ap Rhys ddau gwmwd "
   "yn Senghennydd a Maredudd ap Gruffudd un cwmwd ym Machen; t. 656, nodyn Clark: cafodd Morgan Fychan, pen cangen "
   "Iestyn yn Afan, Faglan, sef y tiroedd o Aberafan i Nedd, a aeth wedyn gan mwyaf i abatai Margam a Nedd.",
   _AO + "cartaeetaliamuni02claruoft")
_s("cb33-clark-morgan", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 33 and 38–39", *_MORGAN,
   "pp. 32–33: the earliest extant inquisition of the lordship of Glamorgan ‘was probably taken in 1262, on the "
   "accession of Earl Gilbert de Clare’, listing the lay fees held in chief and their service; ‘Of the Welsh lords, "
   "Morgan Vachan (of Avan) held in Baglan half a commote by Welshery; no service, but a horse and arms at the death "
   "of the tenant, the old form of heriot’; pp. 38–39: from Caradoc ap Jestyn 26 families are reckoned, and ‘among "
   "the best known were, from Caradoc, Avan of Avan, Evans of Gnoll and Eagle’s Bush, Pryce of Briton Ferry, Williams "
   "of Blaen-Baglan, Thomas of Bettws, and Loughor of Tythegston’.",
   "tt. 32–33: cymerwyd yr ymchwiliad cynharaf sy’n aros i arglwyddiaeth Morgannwg ‘yn 1262 yn ôl pob tebyg’, pan "
   "ddaeth yr Iarll Gilbert de Clare i’w etifeddiaeth; ‘Of the Welsh lords, Morgan Vachan (of Avan) held in Baglan half "
   "a commote by Welshery; no service, but a horse and arms at the death of the tenant, the old form of heriot’; "
   "tt. 38–39: o Garadog ab Iestyn y daeth 26 o deuluoedd, ac yn eu plith Afan o Afan, Evans o’r Gnoll, Pryce o "
   "Lansawel, Williams o Flaen Baglan, Thomas o’r Betws a Loughor o Dythegston.",
   _AO + "landofmorganbein00clarrich")
_s("cb33-charter-1199", "Clark, Cartae, vol. VI", "Clark, Cartae, cyf. VI",
   "Cartae, vol. VI, pp. 2275–2276, no. MDLIV: ‘First charter’ of Morgan son of Caradoc to Margam Abbey, 1199", *_CARTAE,
   "Margam charter of 1199: ‘Marganus filius Karadoci’, with the counsel and consent of his sons, gives to the church "
   "of St Mary of Margan and its monks all the land that begins at Pultschathan, runs by the ditch to Yuores Pulle "
   "‘and thence to the bounds which are between me and the men of Bagelan’ and returns by the alder wood under the "
   "hill to Pultschathan, paying him and his heirs five shillings yearly at Michaelmas for all service; Morgan "
   "received in advance ‘x. libras’ (ten pounds) and sixteen pence of the rent, in the year 1199 after Michaelmas; he "
   "swore on the relics of the church to warrant the gift; witnesses include Helias the dean and Worgan chaplain of "
   "Avene; oval seal of green wax, of equestrian type; endorsed ‘Carta prima Morgani … in Marisco de Auene inter "
   "Pultschathan et Tvores Pulle et devisas de Baglande’.",
   "Siarter Margam 1199: rhoddodd ‘Marganus filius Karadoci’, gyda chyngor a chydsyniad ei feibion, i eglwys y "
   "Santes Fair ym Margam a’i mynaich yr holl dir o Pultschathan ar hyd y ffos at Yuores Pulle ‘ac oddi yno at y "
   "terfynau sydd rhyngof fi a gwŷr Bagelan’ ac yn ôl drwy’r wernen dan y mynydd, am bum swllt y flwyddyn ar Ŵyl "
   "Fihangel; derbyniodd Morgan ddeg punt ac un geiniog ar bymtheg o’r rhent ymlaen llaw; tyngodd ar greiriau’r eglwys; ymhlith y tystion mae Helias y "
   "deon a Gwrgan caplan Afan; sêl o gwyr gwyrdd, ar lun marchog.",
   _AO + "cartaeetaliamuni06claruoft")
_s("cb33-charter-pasture", "Clark, Cartae, vol. VI", "Clark, Cartae, cyf. VI",
   "Cartae, vol. VI, p. 2287, no. MDLXVI: grant by Morgan son of Caradoc to Margam Abbey of pasture between the Afan "
   "and the Neath", *_CARTAE,
   "‘Carta Morgani Filii Caradoci de Pastura in Melis’: Morgan son of Caradoc granted to the abbot and monks of "
   "Margam the pasture between the Avene and the Neth, ‘from the Avena as far as the road which goes from the chapel of "
   "Caradoc to Bagalan’, the whole of it, in the hills and in the marshes, for twenty shillings to be paid yearly; "
   "Clark’s heading: ‘for twenty shillings yearly rent’.",
   "‘Carta Morgani Filii Caradoci de Pastura in Melis’: rhoddodd Morgan fab Caradog i abad a mynaich Margam y borfa "
   "rhwng Afan a Nedd, ‘o Afan hyd y ffordd sy’n mynd o gapel Caradog i Fagalan’, y cyfan, yn y bryniau ac yn y "
   "morfeydd, am ugain swllt y flwyddyn.",
   _AO + "cartaeetaliamuni06claruoft")

# ---------- Prestatyn Castle ----------
_s("cb33-cadw-prestatyn", "Cadw", "Cadw", "Prestatyn Castle: scheduled monument FL024", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Prestatyn Castle’, number FL024, as a medieval motte and bailey in "
   "the community of Prestatyn, Denbighshire.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Prestatyn Castle’, rhif FL024, yn fwnt a beili canoloesol "
   "yng nghymuned Prestatyn, Sir Ddinbych.",
   _SAM + "2186")
_s("cb33-pennant-prestatyn", "Pennant, Tours in Wales, vol. II", "Pennant, Tours in Wales, cyf. II",
   "Tours in Wales, vol. II, pp. 111–112: Prestatyn", *_PENNANT,
   "‘On approaching Prestatyn, about two miles from Trelacre, the flat becomes extremely fertile in corn, especially "
   "wheat, which is of distinguished excellence’; ‘A little below Prestatyn-mill, in a meadow, is the site of its "
   "Castle: nothing more than an elevated space, with foundations consisting of stone and mortar, and a foss at some "
   "distance from it, now remain. This little fortress was probably built by the Welsh, but wrested from them by the "
   "English, who were possessed of it in 1167, the only time I find any mention of it, when it was destroyed by Owen "
   "Gwynedd, Cadwaladr his brother, and Rhys Prince of South Wales; and all Tegengle reduced to the power of its "
   "lawful sovereign’; the lordship and village lie in the parish of Meliden; granted to Robert Banaster, ‘who enjoyed "
   "it for three years and a half, and built the town, which was destroyed by Owen Gwynedd’; Robert de Crevecoeur, in "
   "the seventh year of Edward I, claimed it in right of his ancestor Banaster; an inquisition before a jury of "
   "twenty-four men found for Robert, who died possessed of lands in Maelor Saesneg and Prestatyn, held by the service "
   "of one knight’s fee; the lordship fell to the Conways of Bodrhyddan by the marriage of Angharad, daughter and "
   "heiress of Sir Hugh de Crevecoeur, and on the division after the death of Sir John Conway it fell to the Reverend "
   "Richard Williams of Fron, in right of his mother.",
   "‘Wrth nesáu at Prestatyn … mae’r gwastadedd yn ffrwythlon iawn mewn ŷd, yn enwedig gwenith, o ragoriaeth "
   "nodedig’; ychydig islaw melin Prestatyn, mewn dôl, mae safle’r castell: dim mwy na llecyn uchel, gyda sylfeini o "
   "gerrig a morter, a ffos beth pellter oddi wrtho; ‘codwyd y gaer fach hon gan y Cymry yn ôl pob tebyg’, ond fe’i "
   "dygwyd gan y Saeson, a’i daliai yn 1167, ‘yr unig dro y caf sôn amdani’, pan ddinistriwyd hi gan Owain Gwynedd, "
   "Cadwaladr ei frawd, a Rhys tywysog y De, ‘a dwyn Tegeingl gyfan dan rym ei theyrn cyfreithlon’; ym mhlwyf Gallt "
   "Melyd; Robert Banaster yn ei dal am dair blynedd a hanner ac yn codi’r dref, a ddinistriwyd gan Owain Gwynedd; "
   "hawl Robert de Crevecoeur yn seithfed flwyddyn Edward I, rheithgor o bedwar ar hugain; un ffi marchog; drwy "
   "Angharad, aeres Syr Hugh de Crevecoeur, i deulu Conwy Bodrhyddan, wedyn i’r Parchedig Richard Williams o’r Fron.",
   _AO + "toursinwales02penn")
_s("cb33-pennant-basingwerk", "Pennant, Tours in Wales, vol. I", "Pennant, Tours in Wales, cyf. I",
   "Tours in Wales, vol. I, p. 37: the endowments of Basingwerk Abbey", *_PENNANT,
   "From Dugdale: Henry III by charter confirms to Basingwerk the donations of Ranulph earl of Chester and other "
   "barons, among them Holywell, Fulbrook, the chapel of Basingwerk, ‘and finally, Kethlenedei, the gift of Robert "
   "Banastre’; Llywelyn ap Iorwerth, prince of Wales, confirms all the donations of his ancestors.",
   "O Dugdale: mae Harri III drwy siarter yn cadarnhau i Ddinas Basing roddion Ranulph iarll Caer a barwniaid "
   "eraill, yn eu plith Treffynnon, Fulbrook, capel Basing, ‘a Kethlenedei, rhodd Robert Banastre’; mae Llywelyn ab "
   "Iorwerth, tywysog Cymru, yn cadarnhau holl roddion ei hynafiaid.",
   _AO + "toursinwales01penn")
_s("cb33-lloyd-tegeingl", "Lloyd, History of Wales, vol. I", "Lloyd, History of Wales, cyf. I",
   "A History of Wales, vol. I, pp. 199, 201 and 242: Offa’s Dyke and Tegeingl", *_LLOYD,
   "p. 199: the western dyke [Offa’s] ‘probably touched the sea not far from Prestatyn’, though its course through most "
   "of Flintshire is uncertain; p. 201: ‘the help of Domesday is hardly needed to enable one to see Preston in "
   "Prestatyn, Westbury in Gwespyr, Merton in Mertyn, Bishopstree in Bistre’, and so to bring to life the English "
   "settlement which once occupied Englefield or Tegeingl almost as far as the Clwyd; p. 242: Tegeingl was divided into "
   "the three commotes of Rhuddlan, Coleshill and Prestatyn; it was seized by the English of Mercia not later than the "
   "end of the eighth century, and the bulk of it remained in English hands ‘until it was reconquered by Owain Gwynedd "
   "in the twelfth’.",
   "t. 199: mae’n debyg i’r clawdd gorllewinol [Clawdd Offa] gyrraedd y môr heb fod ymhell o Prestatyn; t. 201: gellir "
   "gweld Preston yn Prestatyn, Westbury yng Ngwesbyr, Merton ym Mertyn a Bishopstree ym Mistre, olion yr ymsefydlu "
   "Seisnig yn Nhegeingl bron hyd afon Clwyd; t. 242: rhannwyd Tegeingl yn dri chwmwd, Rhuddlan, Cwnsyllt a Phrestatyn; "
   "fe’i cipiwyd gan Saeson Mersia erbyn diwedd yr wythfed ganrif fan bellaf, ac arhosodd y rhan fwyaf ohono yn eu "
   "dwylo ‘nes i Owain Gwynedd ei adennill yn y ddeuddegfed’.",
   _LLOYD1_URL)
_s("cb33-lloyd-prestatyn", "Lloyd, History of Wales, vol. II", "Lloyd, History of Wales, cyf. II",
   "A History of Wales, vol. II, pp. 366, 516 and 720", *_LLOYD,
   "p. 366: Rhuddlan was in 1063 a royal seat of Gruffydd ap Llywelyn; the whole country from there to Maelor, as far "
   "as Wat’s Dyke, had been cleared by Gruffydd of its English settlers, ‘who no longer tilled the fields of Preston "
   "(Prestatyn), Merton (Mertyn), Whitford, Bruncot (Broncoed) and Hope’; his ships could lie safely in the mouth of the Clwyd, ready to bear the king to "
   "whatever port of his dominions he might choose; at Bishopstree (Bistre) he had another residence, to which his "
   "vassals of the Alun brought their dues of beer, butter and the like; p. 516 note: ‘For the efforts made to retain "
   "the castles of Rhuddlan, Basingwerk, and Prestatyn see Pipe Roll, 12 Hen. II … 13 do. … 14 do.’; p. 720 note: in "
   "1257 ‘The offer to give up the commotes of Creuddyn and Prestatyn meant nothing, for they were dominated by the "
   "castles of Degannwy and Diserth, which Llywelyn did not win until 1263’.",
   "t. 366: roedd Rhuddlan yn 1063 yn llys brenhinol i Ruffudd ap Llywelyn; cliriodd Gruffudd y wlad o’r fan honno hyd "
   "Faelor o’i hymsefydlwyr Seisnig, ‘nad oeddent mwyach yn trin caeau Preston (Prestatyn), Merton (Mertyn), "
   "Chwitffordd, Bruncot (Broncoed) a’r Hôb’; gallai ei longau orwedd yn ddiogel yn aber Clwyd; ym Mistre "
   "roedd ganddo lys arall, lle dygai ei ddeiliaid eu dyledion o gwrw, menyn ac ati; t. 516 nodyn: Rholiau’r Pib 12–14 Harri II yn dangos yr ymdrech i gadw "
   "cestyll Rhuddlan, Dinas Basing a Phrestatyn; t. 720 nodyn: yn 1257 nid oedd y cynnig i ildio cymydau Creuddyn a "
   "Phrestatyn yn golygu dim, gan fod cestyll Degannwy a Dyserth yn eu rheoli, ac ni enillodd Llywelyn hwy tan 1263.",
   _LLOYD2_URL)
_s("cb33-lewis-prestatyn", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Prestatyn", *_LEWIS,
   "Prestatyn, with Nant, a township in the parish of Meliden, hundred of Prestatyn, county of Flint, six miles "
   "north-north-east of St Asaph, with 404 inhabitants; the hundred takes its name from it; ‘was once a lordship, and "
   "had a castle, supposed to have been erected at a very early period by the native British inhabitants of the "
   "district’; the English held it in 1167, when it was destroyed by Owain Gwynedd, Cadwaladr and Rhys, prince of South "
   "Wales, ‘who then reduced the whole of Tegengle to the power of Owain’; Robert Banaster kept the lordship nearly "
   "four years and built a town, afterwards burnt by Owain Gwynedd; Robert de Crevecoeur’s claim in the seventh year of "
   "Edward I decided in his favour; from the Crevecoeurs by marriage to the Conways of Bodrhyddan, then to the Rev. "
   "Richard Williams of Vron, who sold it to his brother-in-law Richard Wilding; small vestiges of the castle "
   "foundations on an elevated spot called Plâs Prestatyn, in a meadow below the mill, and traces of the fosse at some "
   "distance; a flat, highly cultivated district, especially good for wheat; a sand-bank called Chester Bar runs four "
   "miles west from the beach and is dry at low water; the Chester and Holyhead railway, opened in 1848, has a "
   "station at Prestatyn, about twenty-six miles from Chester.",
   "Prestatyn, gyda Nant, trefgordd ym mhlwyf Gallt Melyd, cwmwd Prestatyn, sir y Fflint, chwe milltir i’r "
   "gogledd-gogledd-ddwyrain o Lanelwy, gyda 404 o drigolion; rhoddodd ei henw i’r cwmwd; bu’n arglwyddiaeth â "
   "chastell, y tybid iddo gael ei godi’n gynnar iawn gan frodorion yr ardal; daliai’r Saeson ef yn 1167, pan "
   "ddinistriwyd ef gan Owain Gwynedd, Cadwaladr a Rhys, tywysog y De, ‘a ddygodd Tegeingl gyfan dan rym Owain’; "
   "Robert Banaster yn cadw’r arglwyddiaeth bron bedair blynedd ac yn codi tref, a losgwyd gan Owain Gwynedd; hawl "
   "Robert de Crevecoeur; teulu Conwy Bodrhyddan; Richard Williams o’r Fron, a’i gwerthodd i Richard Wilding; olion "
   "bychain o’r sylfeini ar lecyn uchel o’r enw Plas Prestatyn mewn dôl islaw’r felin, ac olion y ffos; gwastadedd "
   "ffrwythlon, yn enwedig i wenith; banc tywod Chester Bar yn ymestyn bedair milltir i’r gorllewin; gorsaf ar reilffordd Caer a "
   "Chaergybi, a agorwyd yn 1848, tua chwe milltir ar hugain o Gaer.",
   _BHO + "pp324-330")

# ---------- Rudbaxton Rath ----------
_s("cb33-cadw-rudbaxton", "Cadw", "Cadw", "Rudbaxton Rath: scheduled monument PE101", *_CADW,
   "Cadw’s record of scheduled monuments lists ‘Rudbaxton Rath’, number PE101, as a prehistoric rath (class: "
   "defence) in the community of Rudbaxton, Pembrokeshire. The same list holds ‘Rudbaxton Motte’, number PE432, a "
   "medieval motte in the same community.",
   "Mae cofnod Cadw o henebion cofrestredig yn rhestru ‘Rudbaxton Rath’, rhif PE101, yn rhath gynhanesyddol "
   "(dosbarth: amddiffyn) yng nghymuned Rudbaxton, Sir Benfro. Yn yr un rhestr mae ‘Rudbaxton Motte’, rhif PE432, "
   "mwnt canoloesol yn yr un gymuned.",
   _SAM + "2671")
_s("cb33-lewis-rudbaxton", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Rudbaxton", *_LEWIS,
   "Rudbaxton, a parish in the hundred of Dungleddy, three miles north of Haverfordwest, with 649 inhabitants, on the "
   "road from Haverfordwest to Fishguard, watered by the Western Cleddy and by the Rhâth brook, which flows into that "
   "river; about 4,000 acres; the church of St Michael has two aisles and a square west tower; ‘Opposite to the "
   "entrance of the churchyard is one of those large mounds so frequently found in this part of the principality’; "
   "two former chapels of ease, of St Margaret and St Catherine, both in ruins; ‘About three miles north-east of "
   "Haverfordwest, within the limits of this parish, is a hill on which is an encampment, called by the country "
   "people “the Rhâth”’; Sir Thomas Picton is generally supposed a native of the parish, the family mansion being "
   "Poyston.",
   "Rudbaxton, plwyf yng nghantref Daugleddau, tair milltir i’r gogledd o Hwlffordd, gyda 649 o drigolion, ar y ffordd "
   "o Hwlffordd i Abergwaun, a Chleddau Wen a nant y Rhath yn ei ddyfrhau; tua 4,000 erw; eglwys Sant Mihangel; "
   "gyferbyn â mynedfa’r fynwent mae un o’r twmpathau mawr sydd mor gyffredin yn y rhan hon o Gymru; dau hen gapel "
   "anwes, y Santes Marged a’r Santes Catrin; ‘tua thair milltir i’r gogledd-ddwyrain o Hwlffordd … mae bryn ac arno "
   "wersyll, a elwir gan bobl y wlad “y Rhath”’; Plas Poyston, cartref teulu Picton.",
   _BHO + "pp356-368")
_s("cb33-fenton-rath", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 327–328 and 357: Rudbaxton and the Rath", *_FENTON,
   "pp. 327–328: Rudbaxton, one of the largest farms in the county, near the market of Haverfordwest, a situation that "
   "may have decided the choice of the first Norman settler, probably founder of the church, the parish being called "
   "after his name; its advowson was part of the endowment of the commandery of Slebech, the gift of Alexander Rudepac, "
   "lord of the vill, whose grant needed the formal confirmation of the lord paramount residing at Wiston; Laud, bishop "
   "of St Davids, held Rudbaxton in commendam in 1622 because of the poverty of his see; p. 357: ‘an old earth-work "
   "encampment, called the Râth, a very conspicuous object from a great distance, about four miles from "
   "Haverfordwest. It occupies the summit of a conical hill rising boldly and insulated from the vale; it is single "
   "ditched, and nearly circular. The agger is so high, that from the area within, which is of considerable extent, "
   "you cannot see any thing without but the sky’; near or in it was a chapel of ease to Rudbaxton, named in Alexander "
   "Rudepac’s grant to the commandery of Slebech ‘Cappella Sti. Leonardi de Castro Symonis’; ‘It is said to have been "
   "occupied as a post in the civil wars, and that armour of various ages has been dug up there’.",
   "tt. 327–328: Rudbaxton, un o ffermydd mwyaf y sir, yn agos at farchnad Hwlffordd, a allai fod wedi denu’r "
   "ymsefydlwr Normanaidd cyntaf, sylfaenydd yr eglwys yn ôl pob tebyg, a rhoi ei enw i’r plwyf; rhoddwyd nawdd yr "
   "eglwys i gomandri Slebets gan Alexander Rudepac, arglwydd y faenor, a’r rhodd yn gofyn cadarnhad yr arglwydd yng "
   "Nghas-wis; daliodd Laud, esgob Tyddewi, Rudbaxton yn 1622 oherwydd tlodi ei esgobaeth; t. 357: hen wersyll "
   "pridd o’r enw’r Rath, i’w weld o bell, tua phedair milltir o Hwlffordd, ar ben bryn conigol yn codi’n "
   "annibynnol o’r dyffryn; un ffos, bron yn grwn; mae’r clawdd mor uchel fel na welir dim o’r tu mewn ond yr awyr; "
   "gerllaw neu ynddo roedd capel anwes i Rudbaxton, ‘Cappella Sti. Leonardi de Castro Symonis’ yn rhodd Rudepac i "
   "Slebets; dywedir iddo fod yn safle yn y rhyfeloedd cartref, ac i arfwisg o wahanol oesoedd gael ei chodi yno.",
   _AO + "b22013179")
_s("cb33-rcahmw-rath", "RCAHMW, Pembroke", "RCAHMW, Penfro",
   "Inventory VII: County of Pembroke, pp. 315–317, nos. 916, 917 and 922", *_RCP,
   "No. 916, Rudbaxton Mount: east of and close to the parish church, a circular mound with a flat summit 40 feet "
   "across, a fall of 15 feet to a largely filled ditch, and no bailey; No. 917, The Rath, classed among castle mounts "
   "with enclosures, described by Lieut.-Colonel W. Ll. Morgan: ‘a ringed enclosure with a ringed keep’; the outer "
   "ring 320 feet north to south inside; its rampart 10 feet high with a 23-foot fall to a ditch 6 feet deep on the "
   "south, 8 feet high with a 16-foot fall to a ditch 3 feet deep on the north; entrance to the north; the inner ring "
   "150 feet north to south and 100 feet east to west, its rampart 5 feet high with an 18-foot fall to a ditch 5 feet "
   "deep, entrance to the north-east; an outer bank of considerable width on the west; remains of a ruined chapel "
   "outside the entrance; visited 27 August 1915; No. 918, the parish church of St Michael (formerly St "
   "Madoc), ‘Ecclesia de Rudepagstona’, is included in the grant of Wizo, lord of Wiston, to the Knights Hospitallers "
   "of St John of Jerusalem; chancel, nave, west tower and south porch of the 13th century; No. 921, St Catherine’s "
   "Chapel: in 1398 the rector of ‘Rodeparkston’ was granted forty days’ indulgence in aid of the repair and building "
   "of a bridge called ‘Rebbruge’ and its chapel; it stood at the end of what is still called St Catherine’s Bridge, "
   "on the Rudbaxton side of the Western Cleddau, and no trace remains; No. 922, St Leonard’s Chapel: in Alexander Rudepac’s grant of the "
   "chapel to the Commandery of Slebech it is styled ‘Capella Sci. Leonardi de Castro Symonis’, and in 1398 permission "
   "to celebrate mass in St Leonard’s Chapel was granted to the rector of ‘Rodepakston’; it stood on the north-east "
   "slope of the rampart of the Rath; slight ruins remained to the middle of the 19th century, when many bones were "
   "dug up; a well beside the chapel site was restored a few years before; p. 316, note to the church: Sir Thomas "
   "Picton was born at Poyston in this parish and was baptised in the church.",
   "Rhif 916, Twmpath Rudbaxton: i’r dwyrain o eglwys y plwyf, twmpath crwn â chopa gwastad 40 troedfedd ar draws, "
   "cwymp o 15 troedfedd i ffos, a dim beili; rhif 917, y Rath, ymhlith y mwntiau castell â chlostiroedd: ‘clostir "
   "cylchog gyda gorthwr cylchog’; y cylch allanol 320 troedfedd o’r gogledd i’r de y tu mewn; ei glawdd 10 troedfedd "
   "o uchder â chwymp o 23 troedfedd i ffos 6 troedfedd o ddyfnder ar y de; mynedfa i’r gogledd; y cylch mewnol 150 "
   "troedfedd wrth 100, ei glawdd 5 troedfedd o uchder, mynedfa i’r gogledd-ddwyrain; adfail capel y tu allan i’r "
   "fynedfa; ymwelwyd 27 Awst 1915; rhif 918, eglwys Sant Mihangel (Sant Madog gynt), ‘Ecclesia de "
   "Rudepagstona’, yn rhodd Wizo, arglwydd Cas-wis, i Farchogion yr Ysbyty; canghell, corff, tŵr a chyntedd o’r 13eg "
   "ganrif; rhif 921, Capel y Santes Catrin: yn 1398 cafodd rheithor ‘Rodeparkston’ ddeugain diwrnod o faddeueb at "
   "drwsio a chodi pont o’r enw ‘Rebbruge’ a’i chapel, ar ben Pont y Santes Catrin ar Gleddau Wen; rhif 922, Capel Sant Lenard: ‘Capella Sci. Leonardi de Castro Symonis’ yn rhodd "
   "Alexander Rudepac i Slebets; yn 1398 cafodd rheithor ‘Rodepakston’ ganiatâd i ddweud offeren yno; safai ar lethr "
   "gogledd-ddwyreiniol clawdd y Rath; olion bychain hyd ganol y 19eg ganrif, pan godwyd llawer o esgyrn; adferwyd "
   "ffynnon gerllaw; t. 316: ganed Syr Thomas Picton ym Mhoyston yn y plwyf a’i fedyddio yn yr eglwys.",
   _RCP_URL)
_s("cb33-rcahmw-raths", "RCAHMW, Pembroke", "RCAHMW, Penfro",
   "Inventory VII: County of Pembroke, Introduction, pp. xxxvii and xlvi–xlvii: the name ‘rath’", *_RCP,
   "p. xxxvii note: ‘the military mottes or mound-and-bailey fortifications which in this county usually go by the "
   "name of “raths,” and of which the best preserved example is The Rath in the parish of Rudbaxton (No. 917)’; "
   "pp. xlvi–xlvii: the name ‘Rath’ or ‘Rathe’ is first found in George Owen’s Description of Pembrokeshire: "
   "‘St. Leonard’s Rathe, an old fort on high ground’; in Lewis’s Dictionary ‘The Rath’ at Rudbaxton follows the Welsh "
   "form ‘Rhath’; about thirty-six raths, all in the narrow slip running across the centre of the county; the name is "
   "applied to works of very varied character and age; Professor Anwyl says that Rath is an obsolete Welsh word "
   "signifying a ‘circular fortified spot, mound or hill’; the name is thought to be preserved in Roath near Cardiff, "
   "in Welsh Y Rhath.",
   "t. xxxvii nodyn: gelwir mwntiau milwrol y sir fel rheol yn ‘raths’, a’r enghraifft orau sydd wedi’i chadw yw’r "
   "Rath ym mhlwyf Rudbaxton (rhif 917); tt. xlvi–xlvii: ceir yr enw gyntaf yn Description of Pembrokeshire George "
   "Owen: ‘St. Leonard’s Rathe, an old fort on high ground’; yng Ngeiriadur Lewis dilyn y ffurf Gymraeg ‘Rhath’; tua "
   "thri deg chwech o raths, oll mewn llain gul ar draws canol y sir; yn ôl yr Athro Anwyl hen air Cymraeg yw rhath "
   "am ‘fan caerog crwn, twmpath neu fryn’; fe’i cedwir yn enw’r Rhath ger Caerdydd.",
   _RCP_URL)
_s("cb33-ac-raths", "Archaeologia Cambrensis, 1864", "Archaeologia Cambrensis, 1864",
   "‘The Raths of Pembrokeshire’, Archaeologia Cambrensis, 3rd series, vol. X (1864), pp. 1–2 and 12–13", *_AC,
   "pp. 1–2: earthworks occur more numerously in Pembrokeshire than in any other part of Wales; Leland called them "
   "‘hills and dikes, with bulwarks of yerth, as campes of men of warre or closures for cattle’; in that part of the "
   "county they are generally known as ‘rathes’ or ‘wraithes’; pp. 12–13: ‘The largest of these works with which I am "
   "acquainted is, however, one that is situated on a farm called “The Rath,” in the parish of Rudbaxton, near "
   "Haverfordwest, and upon an elevated spot overlooking Cartlet Brook and Wiston Mill’; it contains within its outer "
   "vallum an inner camp of smaller dimensions, raised very much above the outer camp, resembling a kind of keep; "
   "irregularities inside very probably mark the site of a tump or mount; ‘It is commonly said that, when standing in "
   "the centre of the rath, no portion of the country is visible from the interior, and that the heavens alone can "
   "be seen therefrom’; a well of considerable size on the north-eastern side and another spring a few yards "
   "north-west of the entrance; the ruins of the adjoining Chapel of St Leonards so slight they may escape notice, and "
   "on their discovery a few years before a considerable number of bones were dug up ‘and, it is feared, very "
   "irreverently dealt with’; the chapel was once a chapel of ease to Rudbaxton, named in Alexander Rudepac’s grant to "
   "the Commandery of Slebech ‘Cappella S’ti Leonardi de Castro Symonis’.",
   "tt. 1–2: mae gwrthgloddiau’n amlach yn Sir Benfro nag mewn unrhyw ran arall o Gymru; galwodd Leland hwy’n "
   "‘hills and dikes, with bulwarks of yerth, as campes of men of warre or closures for cattle’; fe’u gelwir yno’n "
   "‘rathes’ neu ‘wraithes’; tt. 12–13: y mwyaf a adwaenai’r awdur yw’r un ar fferm o’r enw ‘The Rath’ ym mhlwyf "
   "Rudbaxton, ger Hwlffordd, ar lecyn uchel uwchben nant Cartlet a melin Cas-wis; ynddo mae gwersyll llai, wedi’i "
   "godi’n uchel uwchben y gwersyll allanol, fel math o orthwr, ac efallai olion twmpath; dywedir na welir dim o’r wlad "
   "o’i ganol, dim ond y nefoedd; ffynnon fawr ar yr ochr ogledd-ddwyreiniol a tharddell arall; adfeilion Capel Sant "
   "Lenard, a chodi llawer o esgyrn; ‘Cappella S’ti Leonardi de Castro Symonis’ yn rhodd Rudepac i Slebets.",
   _AO + "archaeologiacamb1864unse")


LONG["plas-baglan"] = _page([
    ("Plas Baglan stands on the edge of the steep ravine of Cwm Baglan, in the hills above Port Talbot, close to the old church of Saint Baglan.[[cite:srs-gh-baglan]] It was a castle of stone built by the Cymry (the Welsh), the court of the lords of Afan, heirs of Iestyn ap Gwrgant, the last king of Morgannwg.[[cite:srs-gh-baglan,la-dwb-caradog]] It was standing by the 13th century, and the Royal Commission dated its founding to the 12th.[[cite:srs-gh-baglan]]",
     "Saif Plas Baglan ar ymyl ceunant serth Cwm Baglan, yn y bryniau uwchben Port Talbot, yn agos at hen eglwys Sant Baglan.[[cite:srs-gh-baglan]] Castell carreg a godwyd gan y Cymry ydoedd, llys arglwyddi Afan, etifeddion Iestyn ap Gwrgant, brenin olaf Morgannwg.[[cite:srs-gh-baglan,la-dwb-caradog]] Roedd yn sefyll erbyn y 13eg ganrif, a dyddiodd y Comisiwn Brenhinol ei sefydlu i’r 12fed.[[cite:srs-gh-baglan]]"),
    ("|| Stands | On the edge of Cwm Baglan, about a mile and a half north-north-west of the old castle of Aberavon[[cite:srs-gh-baglan]]",
     "|| Saif | Ar ymyl Cwm Baglan, tua milltir a hanner i’r gogledd-ogledd-orllewin o hen gastell Aberafan[[cite:srs-gh-baglan]]"),
    ("|| Kind | A ditched platform with a stone tower or first-floor hall[[cite:srs-gh-baglan]]",
     "|| Math | Llwyfan â ffos o’i amgylch, gyda thŵr neu neuadd llawr cyntaf o gerrig[[cite:srs-gh-baglan]]"),
    ("|| Built | By the lords of Afan; standing by the 13th century[[cite:srs-gh-baglan]]",
     "|| Codwyd | Gan arglwyddi Afan; yn sefyll erbyn y 13eg ganrif[[cite:srs-gh-baglan]]"),
    ("|| Recorded | As Bagelan, in the survey of Glamorgan made about 1262[[cite:cb33-extent-1262,cb33-clark-morgan]]",
     "|| Cofnodwyd | Fel Bagelan, yn arolwg Morgannwg a wnaed tua 1262[[cite:cb33-extent-1262,cb33-clark-morgan]]"),
    ("|| Protected | A scheduled monument (Cadw GM358)[[cite:cb33-cadw-baglan]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw GM358)[[cite:cb33-cadw-baglan]]"),
    ("## A Court Above Cwm Baglan",
     "## Llys uwchben Cwm Baglan"),
    ("The parish of Baglan runs from the sands of Swansea Bay up into steep wooded hills. Samuel Lewis, writing in 1849, counted 2,500 acres and 548 people (from the census of 1841), and praised its ‘magnificent view of Swansea bay’.[[cite:f29a-lewis-baglan]] Most of the parish is mountain ground, and the castle sits where the hills begin, on the lip of a deep cleft cut by a stream.[[cite:f29a-lewis-baglan,srs-gh-baglan]]",
     "Mae plwyf Baglan yn rhedeg o draethau Bae Abertawe i fyny i fryniau serth coediog. Cyfrifodd Samuel Lewis, yn ysgrifennu yn 1849, 2,500 erw a 548 o bobl (yn ôl cyfrifiad 1841), a chanmol ei ‘olygfa odidog o fae Abertawe’.[[cite:f29a-lewis-baglan]] Tir mynydd yw’r rhan fwyaf o’r plwyf, ac mae’r castell lle mae’r bryniau’n dechrau, ar fin hollt ddofn a dorrwyd gan nant.[[cite:f29a-lewis-baglan,srs-gh-baglan]]"),
    ("Its nearest neighbour was the church. Cadw notes that the old church of Saint Baglan was a foundation older than the Normans. It served the parish until St Catharine’s took its place in 1882, and it was gutted by fire in 1954. Its roofless walls still stand.[[cite:v17c7-cadw-baglan-old]]",
     "Ei chymydog agosaf oedd yr eglwys. Noda Cadw fod hen eglwys Sant Baglan yn sefydliad hŷn na’r Normaniaid. Gwasanaethodd y plwyf nes i eglwys y Santes Catrin gymryd ei lle yn 1882, ac fe’i difrodwyd gan dân yn 1954. Mae ei muriau heb do yn sefyll o hyd.[[cite:v17c7-cadw-baglan-old]]"),
    ("Edward Lhuyd wrote down the story of the parish: Baglan was a pupil of Saint Illtud. Illtud gave him a staff with a head of brass and told him to build a church where he found a tree bearing three kinds of fruit. He found a tree with a litter of pigs at its root, a hive of bees in its trunk and a crow’s nest at the top. He wished to build on the level ground below, but what was built by day fell in the night, so the church went up on the slope.[[cite:sp-baglan-lbs]]",
     "Cofnododd Edward Lhuyd hanes y plwyf: roedd Baglan yn ddisgybl i Sant Illtud. Rhoddodd Illtud iddo ffon â phen pres a dweud wrtho am godi eglwys lle câi goeden yn dwyn tri math o ffrwyth. Cafodd goeden â thorllwyth o foch wrth ei bôn, cwch gwenyn yn ei boncyff a nyth brân yn ei brig. Roedd am godi ar y tir gwastad islaw, ond syrthiai yn y nos yr hyn a godid yn y dydd, felly codwyd yr eglwys ar y llethr.[[cite:sp-baglan-lbs]]"),
    ("## The Heirs of Iestyn",
     "## Etifeddion Iestyn"),
    ("When the kingdom of Morgannwg fell to the Normans, the family of its last king kept a share of the land. Caradog ab Iestyn received the country between the Neath and the Afan, and his descendants held it for many generations.[[cite:la-dwb-caradog]] J. E. Lloyd called him ‘the first of a line who long held the district and its castle and borough of Aberafan’.[[cite:la-lloyd]] Caradog married Gwladus, daughter of Gruffudd ap Rhys of Deheubarth, so his sons were nephews of the Lord Rhys.[[cite:la-dwb-caradog]]",
     "Pan syrthiodd teyrnas Morgannwg i’r Normaniaid, cadwodd teulu ei brenin olaf gyfran o’r tir. Cafodd Caradog ab Iestyn y wlad rhwng Nedd ac Afan, a daliodd ei ddisgynyddion hi am genedlaethau lawer.[[cite:la-dwb-caradog]] Galwodd J. E. Lloyd ef ‘y cyntaf o linach a ddaliodd yr ardal a’i chastell a bwrdeistref Aberafan am amser hir’.[[cite:la-lloyd]] Priododd Caradog â Gwladus, merch Gruffudd ap Rhys o Ddeheubarth, felly roedd ei feibion yn neiaint i’r Arglwydd Rhys.[[cite:la-dwb-caradog]]"),
    ("His son Morgan ap Caradog stood with his uncle. In 1175 the Lord Rhys took all the princes of the South with him to the king at Gloucester, and among them was ‘Morgan, son of Caradog, son of Iestin’, of Glamorgan.[[cite:la-brut]] In 1188 Morgan guided Archbishop Baldwin and Gerald of Wales along the shore from the Afan to the Neath, across its dangerous quicksands. Gerald called him ‘Morgan, the prince of that country’.[[cite:la-gerald]]",
     "Safodd ei fab Morgan ap Caradog gyda’i ewythr. Yn 1175 aeth yr Arglwydd Rhys â holl dywysogion y De gydag ef at y brenin yng Nghaerloyw, ac yn eu plith roedd ‘Morgan ab Cradawc ab Iestyn o wlad Forgan’.[[cite:la-brut]] Yn 1188 tywysodd Morgan yr Archesgob Baldwin a Gerallt Gymro ar hyd y traeth o Afan i Nedd, dros ei draethau byw peryglus. Galwodd Gerallt ef yn ‘Morgan, tywysog y wlad honno’.[[cite:la-gerald]]"),
    ("The Dictionary of Welsh Biography says Morgan was ‘always an unwilling vassal’ of the Norman lords of Glamorgan, and closely tied to the policy of the Lord Rhys.[[cite:la-dwb-morgan]] His son Morgan Gam kept the same course. He went back to his father’s alliance with the Welsh princes and served Llywelyn ab Iorwerth well by harassing the de Clare lords of Glamorgan.[[cite:la-dwb-gam]]",
     "Dywed y Bywgraffiadur fod Morgan ‘bob amser yn ddeiliad anfodlon’ i arglwyddi Normanaidd Morgannwg, ac yn glòs at bolisi’r Arglwydd Rhys.[[cite:la-dwb-morgan]] Daliodd ei fab Morgan Gam at yr un llwybr. Dychwelodd at gynghrair ei dad â thywysogion Cymru a gwasanaethu Llywelyn ab Iorwerth yn dda drwy aflonyddu ar arglwyddi Clare ym Morgannwg.[[cite:la-dwb-gam]]"),
    ("## The Bounds of Bagelan",
     "## Terfynau Bagelan"),
    ("The name Baglan appears in the charters of these lords. In 1199 Morgan ap Caradog, with the counsel and consent of his sons, gave the monks of Margam a stretch of marsh by the Afan. Its line ran from Pultschathan along a ditch to Ivores Pill, ‘and thence to the bounds which are between me and the men of Bagelan’, and back by the alder wood under the hill.[[cite:cb33-charter-1199]]",
     "Mae’r enw Baglan yn ymddangos yn siarteri’r arglwyddi hyn. Yn 1199 rhoddodd Morgan ap Caradog, gyda chyngor a chydsyniad ei feibion, ddarn o forfa wrth afon Afan i fynaich Margam. Rhedai ei linell o Pultschathan ar hyd ffos at Ivores Pill, ‘ac oddi yno at y terfynau sydd rhyngof fi a gwŷr Bagelan’, ac yn ôl drwy’r wernen dan y mynydd.[[cite:cb33-charter-1199]]"),
    ("The monks paid him five shillings a year at Michaelmas, and Morgan took £10 and sixteen pence of the rent in advance. He swore on the relics of the church that he and his heirs would defend the gift. Among the witnesses was Gwrgan, chaplain of Afan, and the charter was sealed in green wax with the figure of a mounted knight.[[cite:cb33-charter-1199]]",
     "Talai’r mynaich bum swllt y flwyddyn iddo ar Ŵyl Fihangel, a chymerodd Morgan £10 ac un geiniog ar bymtheg o’r rhent ymlaen llaw. Tyngodd ar greiriau’r eglwys y byddai ef a’i etifeddion yn amddiffyn y rhodd. Ymhlith y tystion roedd Gwrgan, caplan Afan, a seliwyd y siarter mewn cwyr gwyrdd â llun marchog.[[cite:cb33-charter-1199]]"),
    ("In another grant Morgan let the monks graze the land between the Afan and the Neath, in the hills and in the marshes, ‘from the Avena as far as the road which goes from the chapel of Caradoc to Bagalan’. The rent was twenty shillings, £1, a year.[[cite:cb33-charter-pasture]] So the road from Caradog’s chapel to Baglan was a known landmark in Morgan’s own day.",
     "Mewn rhodd arall caniataodd Morgan i’r mynaich bori’r tir rhwng Afan a Nedd, yn y bryniau ac yn y morfeydd, ‘o Afan hyd y ffordd sy’n mynd o gapel Caradog i Fagalan’. Y rhent oedd ugain swllt, £1, y flwyddyn.[[cite:cb33-charter-pasture]] Felly roedd y ffordd o gapel Caradog i Faglan yn nod tir hysbys yn nydd Morgan ei hun."),
    ("## Half a Commote by Welsh Law",
     "## Hanner Cwmwd drwy Gyfraith Gymreig"),
    ("The clearest record comes from a survey of the lordship of Glamorgan. G. T. Clark, the Glamorgan historian, judged that it was taken in 1262, when Earl Gilbert de Clare came into his inheritance.[[cite:cb33-clark-morgan]] Among the holders it names Morgan Fychan, grandson of Morgan ap Caradog: ‘Morganus Vochan tenet dimidiam cummod in Bagelan per Walescariam’, Morgan Fychan holds half a commote in Bagelan by Welsh law.[[cite:cb33-extent-1262,la-dwb-fychan]]",
     "Daw’r cofnod cliriaf o arolwg o arglwyddiaeth Morgannwg. Barnai G. T. Clark, hanesydd Morgannwg, iddo gael ei wneud yn 1262, pan ddaeth yr Iarll Gilbert de Clare i’w etifeddiaeth.[[cite:cb33-clark-morgan]] Ymhlith y deiliaid mae’n enwi Morgan Fychan, ŵyr Morgan ap Caradog: ‘Morganus Vochan tenet dimidiam cummod in Bagelan per Walescariam’, deil Morgan Fychan hanner cwmwd ym Magelan drwy gyfraith Gymreig.[[cite:cb33-extent-1262,la-dwb-fychan]]"),
    ("He owed no service at all, ‘nisi heriettum videlicet equum et arma cum moriatur’, except a heriot, that is a horse and arms, when he died.[[cite:cb33-extent-1262]] Clark called this ‘the old form of heriot’. The other great Welsh lords of the hills held in the same free way: the sons of Morgan ap Cadwallon had half a commote in Glynrhondda, and Gruffudd ap Rhys two commotes in Senghenydd.[[cite:cb33-clark-morgan,cb33-extent-1262]]",
     "Nid oedd arno unrhyw wasanaeth, ‘nisi heriettum videlicet equum et arma cum moriatur’, ond ebediw, sef march ac arfau, pan fyddai farw.[[cite:cb33-extent-1262]] Galwodd Clark hyn yn ‘hen ffurf yr ebediw’. Daliai arglwyddi Cymreig mawr eraill y bryniau yn yr un ffordd rydd: roedd gan feibion Morgan ap Cadwallon hanner cwmwd yng Nglynrhondda, a chan Ruffudd ap Rhys ddau gwmwd yn Senghennydd.[[cite:cb33-clark-morgan,cb33-extent-1262]]"),
    ("In his notes Clark explained what Baglan meant here: ‘the lands from Aberavan to the Nedd’.[[cite:cb33-extent-1262]] In 1282 Morgan Fychan was still described as lord of a half commote in Baglan, and like his father he supported the princes of Gwynedd.[[cite:la-dwb-fychan]] He died on 6 August 1288.[[cite:la-clark]]",
     "Yn ei nodiadau esboniodd Clark beth oedd Baglan yma: ‘y tiroedd o Aberafan i Nedd’.[[cite:cb33-extent-1262]] Yn 1282 disgrifid Morgan Fychan o hyd yn arglwydd hanner cwmwd ym Maglan, ac fel ei dad cefnogai dywysogion Gwynedd.[[cite:la-dwb-fychan]] Bu farw ar 6 Awst 1288.[[cite:la-clark]]"),
    ("## The Castle in the Woods",
     "## Y Castell yn y Coed"),
    ("For a long time the ruin was taken for a gentleman’s house. The Royal Commission showed that it was a Welsh castle of mortared stone.[[cite:srs-gh-baglan]] A ditch cut off a platform about 21 metres square, closed by a mortared wall. In it stood a tower or first-floor hall 17.37 metres long and 10.06 metres wide, with walls 1.52 metres thick.[[cite:srs-gh-baglan]] Some of its dressed stones carry a rough fan-tooling of a kind the Commission linked with the 12th century.[[cite:srs-gh-baglan]]",
     "Am amser hir cymerwyd yr adfail yn dŷ bonheddwr. Dangosodd y Comisiwn Brenhinol mai castell Cymreig o gerrig a morter ydoedd.[[cite:srs-gh-baglan]] Torrai ffos lwyfan tua 21 metr wrth 21 metr i ffwrdd, wedi’i gau gan fur morter. Ynddo safai tŵr neu neuadd llawr cyntaf 17.37 metr o hyd a 10.06 metr o led, a’i muriau 1.52 metr o drwch.[[cite:srs-gh-baglan]] Mae ôl naddu garw ar ffurf gwyntyll ar rai o’i gerrig nadd, o fath a gysylltodd y Comisiwn â’r 12fed ganrif.[[cite:srs-gh-baglan]]"),
    ("The Commission judged that the lords of Afan ruled their land from here before they founded their borough at Aberavon, about 1304.[[cite:srs-gh-baglan]] Across the ravine two fields kept the names Gadlish Fach and Gadlish Isaf.[[cite:srs-calon-afan]]",
     "Barnodd y Comisiwn mai o’r fan hon y llywodraethai arglwyddi Afan eu tir cyn iddynt sefydlu eu bwrdeistref yn Aberafan, tua 1304.[[cite:srs-gh-baglan]] Dros y ceunant cadwodd dau gae yr enwau Gadlys Fach a Gadlys Isaf.[[cite:srs-calon-afan]]"),
    ("Their other castle stood on the coast, beside St Mary’s church at Aberavon. In May 1153 Maredudd and Rhys, sons of Gruffudd ap Rhys, attacked it, burned it and carried off great spoil.[[cite:la-brut]] Lloyd placed it at that time in the hands of Caradog ab Iestyn, holding under the earl.[[cite:la-lloyd]] Plas Baglan, hidden in the hills, was the quieter seat of the same family.[[cite:srs-gh-baglan]]",
     "Safai eu castell arall ar yr arfordir, wrth eglwys y Santes Fair yn Aberafan. Ym mis Mai 1153 ymosododd Maredudd a Rhys, meibion Gruffudd ap Rhys, arno, ei losgi a chludo ysbail fawr oddi yno.[[cite:la-brut]] Yn ôl Lloyd, Caradog ab Iestyn a’i daliai bryd hynny dan yr iarll.[[cite:la-lloyd]] Plas Baglan, ynghudd yn y bryniau, oedd sedd dawelach yr un teulu.[[cite:srs-gh-baglan]]"),
    ("## A House of Poets",
     "## Tŷ’r Beirdd"),
    ("The main line of the lords of Afan ended in the 14th century. Some time after 1350, in the time of Jane, daughter and heiress of Thomas de Avene, the lordship passed to the Despenser lords of Glamorgan.[[cite:la-dwb-fychan]] Baglan stayed with the old blood. Morgan Fychan’s younger son Rhys had the family lands there.[[cite:la-dwb-fychan]] Two branches of the family, descended from him, lived on at Plas Baglan.[[cite:srs-gh-baglan]]",
     "Daeth prif linach arglwyddi Afan i ben yn y 14eg ganrif. Rywbryd wedi 1350, yn nyddiau Jane, merch ac aeres Thomas de Avene, aeth yr arglwyddiaeth i arglwyddi Despenser Morgannwg.[[cite:la-dwb-fychan]] Arhosodd Baglan gyda’r hen waed. Cafodd Rhys, mab iau Morgan Fychan, diroedd y teulu yno.[[cite:la-dwb-fychan]] Bu dwy gangen o’r teulu, yn disgyn ohono, yn byw ym Mhlas Baglan wedyn.[[cite:srs-gh-baglan]]"),
    ("In the 15th century Plas Baglan was the home of the poet Ieuan Gethin.[[cite:srs-gh-baglan]] The Calon Afan heritage project reports that John Leland, visiting the Afan district in the 1530s, called it ‘an ancient house … where Ieuan Gethin ap Ieuan ap Leision dwelt’.[[cite:srs-calon-afan]] It was still the ‘Courte Baglan’ in 1570.[[cite:srs-gh-baglan]] Early in the 17th century the family moved to Baglan Hall, a little to the west, and the old court was left empty.[[cite:srs-calon-afan,srs-gh-baglan]]",
     "Yn y 15fed ganrif Plas Baglan oedd cartref y bardd Ieuan Gethin.[[cite:srs-gh-baglan]] Yn ôl prosiect treftadaeth Calon Afan, galwodd John Leland, a ymwelodd ag ardal Afan yn y 1530au, ef yn ‘hen dŷ … lle trigai Ieuan Gethin ap Ieuan ap Lleision’.[[cite:srs-calon-afan]] Roedd yn dal yn ‘Courte Baglan’ yn 1570.[[cite:srs-gh-baglan]] Yn gynnar yn yr 17eg ganrif symudodd y teulu i Neuadd Baglan, ychydig i’r gorllewin, a gadawyd yr hen lys yn wag.[[cite:srs-calon-afan,srs-gh-baglan]]"),
    ("The blood of Iestyn ran on through many families of the district. The Dictionary of Welsh Biography names Rhys’s descendants as ancestors of the Williams family of Aberpergwm and of the Mackworths.[[cite:la-dwb-fychan]] Clark listed, among the best known families sprung from Caradog, Pryce of Briton Ferry and Williams of Blaen Baglan.[[cite:cb33-clark-morgan]]",
     "Llifodd gwaed Iestyn ymlaen drwy lawer o deuluoedd yr ardal. Mae’r Bywgraffiadur yn enwi disgynyddion Rhys yn hynafiaid teulu Williams Aberpergwm a theulu Mackworth.[[cite:la-dwb-fychan]] Rhestrodd Clark, ymhlith y teuluoedd mwyaf adnabyddus a ddaeth o Garadog, Pryce o Lansawel a Williams o Flaen Baglan.[[cite:cb33-clark-morgan]]"),
    ("## Plas Baglan Today",
     "## Plas Baglan Heddiw"),
    ("Cadw protects Plas Baglan as a scheduled monument, listed as a medieval castle, and the ruined church of Saint Baglan nearby is scheduled too.[[cite:cb33-cadw-baglan]]",
     "Mae Cadw yn gwarchod Plas Baglan yn heneb gofrestredig, a restrir yn gastell canoloesol, ac mae adfail eglwys Sant Baglan gerllaw yn gofrestredig hefyd.[[cite:cb33-cadw-baglan]]"),
    ("No chronicle tells of a siege at Plas Baglan. Its story is written in charters and surveys instead. The heirs of the last king of Morgannwg held these hills by Welsh law, owing nothing but a horse and arms at their death, and kept a stone court above Cwm Baglan where, three centuries later, a Welsh poet still lived among his own people.[[cite:cb33-extent-1262,srs-gh-baglan,la-dwb-fychan]]",
     "Nid yw’r un cronicl yn sôn am warchae ym Mhlas Baglan. Mewn siarteri ac arolygon yr ysgrifennwyd ei hanes. Daliodd etifeddion brenin olaf Morgannwg y bryniau hyn drwy gyfraith Gymreig, heb fod yn ddyledus dim ond march ac arfau wrth farw, a chadw llys carreg uwchben Cwm Baglan lle’r oedd bardd Cymraeg, dair canrif yn ddiweddarach, yn dal i fyw ymhlith ei bobl ei hun.[[cite:cb33-extent-1262,srs-gh-baglan,la-dwb-fychan]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> story-lords-of-afan.html | The Lords of Afan",
     "-> story-lords-of-afan.html | Arglwyddi Afan"),
    ("-> place-southern-royal-seats.html | Royal Seats of Powys and the South",
     "-> place-southern-royal-seats.html | Llysoedd Brenhinol Powys a’r De"),
    ("-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant",
     "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant"),
    ("-> battle-aberafan-castle-stormed.html | Aberavon Castle Stormed, 1153",
     "-> battle-aberafan-castle-stormed.html | Cipio Castell Aberafan, 1153"),
    ("-> place-margam.html | Margam Abbey",
     "-> place-margam.html | Abaty Margam"),
    ("-> person-baglan.html | Saint Baglan",
     "-> person-baglan.html | Sant Baglan"),
    ("-> town-port-talbot.html | Port Talbot, the town",
     "-> town-port-talbot.html | Tref Port Talbot"),
])


LONG["prestatyn-castle"] = _page([
    ("Prestatyn Castle stood in a meadow on the flat coastal land of Tegeingl, below the old mill of Prestatyn.[[cite:cb33-lewis-prestatyn,cb33-pennant-prestatyn]] It was a low motte inside a walled and ditched enclosure, held for the English king in the 1160s.[[cite:g24-coflein-prestatyncastle,cb33-lloyd-prestatyn]] At the end of 1167 Owain Gwynedd, his brother Cadwaladr and the Lord Rhys destroyed it, and all Tegeingl came under Owain.[[cite:b3f-brut-1167,b3f-lloyd-1165]]",
     "Safai Castell Prestatyn mewn dôl ar dir gwastad arfordir Tegeingl, islaw hen felin Prestatyn.[[cite:cb33-lewis-prestatyn,cb33-pennant-prestatyn]] Mwnt isel oedd ef o fewn clostir â mur a ffos, a ddelid dros frenin Lloegr yn y 1160au.[[cite:g24-coflein-prestatyncastle,cb33-lloyd-prestatyn]] Ar ddiwedd 1167 dinistriwyd ef gan Owain Gwynedd, ei frawd Cadwaladr a’r Arglwydd Rhys, a daeth Tegeingl gyfan dan Owain.[[cite:b3f-brut-1167,b3f-lloyd-1165]]"),
    ("|| Stands | In a meadow below the mill at Prestatyn, on the coast of Tegeingl[[cite:cb33-lewis-prestatyn]]",
     "|| Saif | Mewn dôl islaw’r felin ym Mhrestatyn, ar arfordir Tegeingl[[cite:cb33-lewis-prestatyn]]"),
    ("|| Kind | A low ditched motte inside a walled and ditched enclosure[[cite:g24-coflein-prestatyncastle,cb33-cadw-prestatyn]]",
     "|| Math | Mwnt isel â ffos o fewn clostir â mur a ffos[[cite:g24-coflein-prestatyncastle,cb33-cadw-prestatyn]]"),
    ("|| Held by | Robert Banastre, who built a town beside it[[cite:cb33-pennant-prestatyn,cb33-lewis-prestatyn]]",
     "|| Daliwyd gan | Robert Banastre, a gododd dref wrth ei ymyl[[cite:cb33-pennant-prestatyn,cb33-lewis-prestatyn]]"),
    ("|| Destroyed | 1167, by Owain Gwynedd, Cadwaladr and the Lord Rhys[[cite:b3f-brut-1167]]",
     "|| Dinistriwyd | 1167, gan Owain Gwynedd, Cadwaladr a’r Arglwydd Rhys[[cite:b3f-brut-1167]]"),
    ("|| Protected | A scheduled monument (Cadw FL024)[[cite:cb33-cadw-prestatyn]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw FL024)[[cite:cb33-cadw-prestatyn]]"),
    ("## Preston in Tegeingl",
     "## Preston yn Nhegeingl"),
    ("Tegeingl was the land between the Clwyd and the Dee. It was divided into three commotes, Rhuddlan, Coleshill and Prestatyn, and the commote of Prestatyn took its name from the township.[[cite:cb33-lloyd-tegeingl,cb33-lewis-prestatyn]] J. E. Lloyd placed the northern end of Offa’s Dyke at the sea not far from Prestatyn.[[cite:cb33-lloyd-tegeingl]]",
     "Tegeingl oedd y tir rhwng afon Clwyd ac afon Dyfrdwy. Fe’i rhannwyd yn dri chwmwd, Rhuddlan, Cwnsyllt a Phrestatyn, a chymerodd cwmwd Prestatyn ei enw o’r drefgordd.[[cite:cb33-lloyd-tegeingl,cb33-lewis-prestatyn]] Gosododd J. E. Lloyd ben gogleddol Clawdd Offa wrth y môr heb fod ymhell o Brestatyn.[[cite:cb33-lloyd-tegeingl]]"),
    ("The name itself tells of a struggle. The English of Mercia seized Tegeingl not later than the end of the 8th century, and most of it stayed in their hands until Owain Gwynedd won it back in the 12th.[[cite:cb33-lloyd-tegeingl]] Lloyd saw the English settlement in the names it left: ‘Preston in Prestatyn, Westbury in Gwespyr, Merton in Mertyn’.[[cite:cb33-lloyd-tegeingl]]",
     "Mae’r enw ei hun yn sôn am frwydr. Cipiodd Saeson Mersia Degeingl erbyn diwedd yr 8fed ganrif fan bellaf, ac arhosodd y rhan fwyaf ohono yn eu dwylo nes i Owain Gwynedd ei ennill yn ôl yn y 12fed.[[cite:cb33-lloyd-tegeingl]] Gwelai Lloyd yr ymsefydlu Seisnig yn yr enwau a adawodd: ‘Preston yn Prestatyn, Westbury yng Ngwesbyr, Merton ym Mertyn’.[[cite:cb33-lloyd-tegeingl]]"),
    ("The Welsh kings did not leave it alone. By 1063 Gruffudd ap Llywelyn, king of all Wales, kept a royal seat at Rhuddlan. He had cleared the whole country from there to Maelor of its English settlers, who, in Lloyd’s words, ‘no longer tilled the fields of Preston (Prestatyn), Merton (Mertyn), Whitford, Bruncot (Broncoed) and Hope’.[[cite:cb33-lloyd-prestatyn]]",
     "Ni adawodd brenhinoedd Cymru lonydd iddo. Erbyn 1063 cadwai Gruffudd ap Llywelyn, brenin Cymru gyfan, lys brenhinol yn Rhuddlan. Roedd wedi clirio’r holl wlad o’r fan honno hyd Faelor o’i hymsefydlwyr Seisnig, nad oeddent, yng ngeiriau Lloyd, ‘mwyach yn trin caeau Preston (Prestatyn), Merton (Mertyn), Chwitffordd, Bruncot (Broncoed) a’r Hôb’.[[cite:cb33-lloyd-prestatyn]]"),
    ("Gruffudd’s ships could lie safely in the mouth of the Clwyd, ready to carry the king to any port of his lands. At Bistre, near the Alun, he had another residence, where the people of that country brought him their dues of beer, butter and the like.[[cite:cb33-lloyd-prestatyn]] For a time the whole of Tegeingl, Prestatyn with it, answered to a Welsh king.[[cite:cb33-lloyd-prestatyn]]",
     "Gallai llongau Gruffudd orwedd yn ddiogel yn aber Clwyd, yn barod i gludo’r brenin i unrhyw borthladd yn ei diroedd. Ym Mistre, ger afon Alun, roedd ganddo lys arall, lle dygai pobl y wlad honno eu dyledion o gwrw, menyn ac ati iddo.[[cite:cb33-lloyd-prestatyn]] Am gyfnod roedd Tegeingl gyfan, a Phrestatyn gyda hi, yn atebol i frenin o Gymro.[[cite:cb33-lloyd-prestatyn]]"),
    ("## Good Land by the Sea",
     "## Tir Da wrth y Môr"),
    ("It was rich land, worth fighting for. Thomas Pennant, the Flintshire writer, found that on the way into Prestatyn ‘the flat becomes extremely fertile in corn, especially wheat, which is of distinguished excellence’.[[cite:cb33-pennant-prestatyn]] Samuel Lewis said the same in 1849: the township lay on the shore in a flat, highly cultivated district, very good for wheat.[[cite:cb33-lewis-prestatyn]]",
     "Tir cyfoethog ydoedd, yn werth ymladd drosto. Gwelodd Thomas Pennant, awdur o sir y Fflint, fod y gwastadedd, ar y ffordd i mewn i Brestatyn, ‘yn ffrwythlon iawn mewn ŷd, yn enwedig gwenith, o ragoriaeth nodedig’.[[cite:cb33-pennant-prestatyn]] Dywedodd Samuel Lewis yr un peth yn 1849: gorweddai’r drefgordd ar y lan mewn ardal wastad, wedi’i thrin yn dda, ac yn dda iawn i wenith.[[cite:cb33-lewis-prestatyn]]"),
    ("Out from the beach a sand-bank called Chester Bar ran four miles to the west, dry at low water.[[cite:cb33-lewis-prestatyn]] The castle stood back from this shore, on the flat land of the township in the parish of Meliden.[[cite:cb33-pennant-prestatyn,cb33-lewis-prestatyn]]",
     "Allan o’r traeth rhedai banc tywod o’r enw Chester Bar bedair milltir i’r gorllewin, yn sych ar drai.[[cite:cb33-lewis-prestatyn]] Safai’r castell yn ôl o’r lan hon, ar dir gwastad y drefgordd ym mhlwyf Gallt Melyd.[[cite:cb33-pennant-prestatyn,cb33-lewis-prestatyn]]"),
    ("## Robert Banastre’s Castle",
     "## Castell Robert Banastre"),
    ("Pennant gave the first building of the little fortress to the Welsh, and wrote that the English then took it from them.[[cite:cb33-pennant-prestatyn]] Lewis dated it to a very early period and named its builders as the native people of the district.[[cite:cb33-lewis-prestatyn]]",
     "Rhoddodd Pennant y gwaith o godi’r gaer fach gyntaf i’r Cymry, ac ysgrifennodd i’r Saeson ei dwyn oddi arnynt wedyn.[[cite:cb33-pennant-prestatyn]] Dyddiodd Lewis hi i gyfnod cynnar iawn, ac enwodd frodorion yr ardal yn godwyr iddi.[[cite:cb33-lewis-prestatyn]]"),
    ("Its Norman lord was Robert Banastre. Pennant wrote that he held the lordship for three years and a half and built the town, which Owain Gwynedd destroyed.[[cite:cb33-pennant-prestatyn]] Robert also gave land called Kethlenedei to the abbey of Basingwerk, one of the gifts later confirmed to the monks by royal charter.[[cite:cb33-pennant-basingwerk]] In time the princes of Gwynedd stood behind the abbey too: Llywelyn ab Iorwerth, prince of Wales, confirmed to Basingwerk all the gifts of his ancestors.[[cite:cb33-pennant-basingwerk]]",
     "Ei arglwydd Normanaidd oedd Robert Banastre. Ysgrifennodd Pennant iddo ddal yr arglwyddiaeth am dair blynedd a hanner a chodi’r dref, a ddinistriwyd gan Owain Gwynedd.[[cite:cb33-pennant-prestatyn]] Rhoddodd Robert hefyd dir o’r enw Kethlenedei i abaty Dinas Basing, un o’r rhoddion a gadarnhawyd i’r mynaich wedyn drwy siarter frenhinol.[[cite:cb33-pennant-basingwerk]] Ymhen amser safodd tywysogion Gwynedd y tu ôl i’r abaty hefyd: cadarnhaodd Llywelyn ab Iorwerth, tywysog Cymru, holl roddion ei hynafiaid i Ddinas Basing.[[cite:cb33-pennant-basingwerk]]"),
    ("The castle belonged to the chain that held Tegeingl for the crown after the war of 1157. That summer Henry II brought a great army against Gwynedd, and Owain posted himself at Basingwerk to bar the road to Rhuddlan. Lloyd called him ‘ever prudent and sagacious’: he made peace, gave homage and hostages, and gave up Tegeingl, and Rhuddlan and Basingwerk were fortified again.[[cite:b3f-lloyd-1157]] The king’s accounts, the Pipe Rolls of 1165 to 1168, record the efforts made to keep the castles of Rhuddlan, Basingwerk and Prestatyn.[[cite:cb33-lloyd-prestatyn]]",
     "Roedd y castell yn rhan o’r gadwyn a ddaliai Degeingl dros y goron wedi rhyfel 1157. Yr haf hwnnw daeth Harri II â byddin fawr yn erbyn Gwynedd, a gosododd Owain ei hun yn Ninas Basing i gau’r ffordd i Ruddlan. Galwodd Lloyd ef yn ‘ddoeth a chraff bob amser’: gwnaeth heddwch, rhoi gwrogaeth a gwystlon, ac ildio Tegeingl, a chaerwyd Rhuddlan a Dinas Basing eto.[[cite:b3f-lloyd-1157]] Mae cyfrifon y brenin, Rholiau’r Pib 1165 i 1168, yn cofnodi’r ymdrech i gadw cestyll Rhuddlan, Dinas Basing a Phrestatyn.[[cite:cb33-lloyd-prestatyn]]"),
    ("## Owain Gwynedd Wins Tegeingl",
     "## Owain Gwynedd yn Ennill Tegeingl"),
    ("The tide turned in 1165, when the Welsh princes stood together at Corwen and turned back the greatest army yet raised against Wales. Lloyd called it ‘the crowning moment of Owain’s career’.[[cite:b3f-lloyd-1165]] In 1166 Owain took Basingwerk and scattered the troops sent to rebuild it.[[cite:b3f-lloyd-1165]]",
     "Trodd y llanw yn 1165, pan safodd tywysogion Cymru gyda’i gilydd yng Nghorwen a throi’n ôl y fyddin fwyaf a godwyd erioed yn erbyn Cymru. Galwodd Lloyd hi’n ‘benllanw gyrfa Owain’.[[cite:b3f-lloyd-1165]] Yn 1166 cipiodd Owain Ddinas Basing a gwasgaru’r milwyr a anfonwyd i’w ailgodi.[[cite:b3f-lloyd-1165]]"),
    ("Earlier in 1167 Owain, Cadwaladr and the Lord Rhys had fought side by side in Powys, taking Caereinion from Owain Cyfeiliog and winning Tafolwern for Rhys.[[cite:b3f-brut-1167]] At the end of the year Rhys came north to join Owain and Cadwaladr, and they besieged Rhuddlan for three months while King Henry was abroad.[[cite:b3f-lloyd-1165]] In the Brut’s words they came with their armies ‘against the castle of Rhuddlan in Tegeingl and they sat before it three months’.[[cite:b3f-brut-1167]] The Brut tells the end: ‘And then they got the castle, broke it, and burned it, with another castle, Prestatyn also to the glory of the Welsh and then every one, happy and victorious, to his own country’.[[cite:b3f-brut-1167]]",
     "Yn gynharach yn 1167 roedd Owain, Cadwaladr a’r Arglwydd Rhys wedi ymladd ochr yn ochr ym Mhowys, gan ddwyn Caereinion oddi ar Owain Cyfeiliog ac ennill Tafolwern i Rys.[[cite:b3f-brut-1167]] Ar ddiwedd y flwyddyn daeth Rhys i’r gogledd i ymuno ag Owain a Chadwaladr, a buont yn gwarchae ar Ruddlan am dri mis tra oedd y Brenin Harri dramor.[[cite:b3f-lloyd-1165]] Yng ngeiriau’r Brut cyrchasant â’u lluoedd ‘gastell Rhuddlan yn Nhegeingl, ac eistedd wrtho dri mis’.[[cite:b3f-brut-1167]] Mae’r Brut yn adrodd y diwedd: ‘Ac wedi hynny cael y castell a’i dorri a’i losgi, a chastell arall, Prestatyn, gydag ef, er moliant i Gymru, ac yn hyfryd fuddugol aeth pawb i’w wlad’.[[cite:b3f-brut-1167]]"),
    ("Pennant noted that 1167 was the only time he found Prestatyn Castle named, and he ended its story plainly: the castle was destroyed by Owain, Cadwaladr and Rhys, ‘and all Tegengle reduced to the power of its lawful sovereign’.[[cite:cb33-pennant-prestatyn]] Lloyd wrote that Owain now held Tegeingl without dispute, and that the victory ‘worthily closed his military career, for it was the culminating triumph of a long series of successes’.[[cite:b3f-lloyd-1165]]",
     "Nododd Pennant mai 1167 oedd yr unig dro y câi Gastell Prestatyn wedi’i enwi, a gorffennodd ei hanes yn blaen: dinistriwyd y castell gan Owain, Cadwaladr a Rhys, ‘a dwyn Tegeingl gyfan dan rym ei theyrn cyfreithlon’.[[cite:cb33-pennant-prestatyn]] Ysgrifennodd Lloyd fod Owain bellach yn dal Tegeingl heb neb i’w herio, a bod y fuddugoliaeth yn ‘cloi ei yrfa filwrol yn deilwng, oherwydd hi oedd penllanw cyfres hir o lwyddiannau’.[[cite:b3f-lloyd-1165]]"),
    ("## The Lordship After the Castle",
     "## Yr Arglwyddiaeth wedi’r Castell"),
    ("The castle was never raised again, but the commote of Prestatyn stayed in the struggle for the north-east. In 1257, Lloyd notes, an offer to give up the commotes of Creuddyn and Prestatyn ‘meant nothing’, for they were dominated by the castles of Deganwy and Dyserth, which Llywelyn ap Gruffudd did not win until 1263.[[cite:cb33-lloyd-prestatyn]]",
     "Ni chodwyd y castell byth eto, ond arhosodd cwmwd Prestatyn yn rhan o’r frwydr dros y gogledd-ddwyrain. Yn 1257, noda Lloyd, nid oedd cynnig i ildio cymydau Creuddyn a Phrestatyn ‘yn golygu dim’, gan fod cestyll Degannwy a Dyserth yn eu rheoli, ac ni enillodd Llywelyn ap Gruffudd hwy tan 1263.[[cite:cb33-lloyd-prestatyn]]"),
    ("After the conquest the old lordship was claimed through Banastre’s line. In the seventh year of Edward I, Robert de Crevecoeur claimed it in right of his ancestor Banastre, and a jury of twenty-four men found for him. He held lands in Maelor Saesneg and Prestatyn by the service of one knight’s fee.[[cite:cb33-pennant-prestatyn]]",
     "Wedi’r goncwest hawliwyd yr hen arglwyddiaeth drwy linach Banastre. Yn seithfed flwyddyn Edward I hawliodd Robert de Crevecoeur hi yn enw ei hynafiad Banastre, a chafodd rheithgor o bedwar ar hugain o ddynion o’i blaid. Daliai diroedd ym Maelor Saesneg a Phrestatyn drwy wasanaeth un ffi marchog.[[cite:cb33-pennant-prestatyn]]"),
    ("The lordship then passed by marriage to the Conways of Bodrhyddan, when Angharad, heiress of Sir Hugh de Crevecoeur, married into that family.[[cite:cb33-pennant-prestatyn]] Later it went to the Reverend Richard Williams of Fron, who sold it to his brother-in-law Richard Wilding.[[cite:cb33-lewis-prestatyn]] By 1849 the township, with Nant, had 404 people (from the census of 1841), and the Chester and Holyhead railway, opened in 1848, had a station there, about twenty-six miles from Chester.[[cite:cb33-lewis-prestatyn]]",
     "Yna aeth yr arglwyddiaeth drwy briodas i deulu Conwy Bodrhyddan, pan briododd Angharad, aeres Syr Hugh de Crevecoeur, i’r teulu hwnnw.[[cite:cb33-pennant-prestatyn]] Yn ddiweddarach aeth i’r Parchedig Richard Williams o’r Fron, a’i gwerthodd i’w frawd-yng-nghyfraith Richard Wilding.[[cite:cb33-lewis-prestatyn]] Erbyn 1849 roedd gan y drefgordd, gyda Nant, 404 o bobl (yn ôl cyfrifiad 1841), ac roedd gorsaf yno ar reilffordd Caer a Chaergybi, a agorwyd yn 1848, tua chwe milltir ar hugain o Gaer.[[cite:cb33-lewis-prestatyn]]"),
    ("## What Is Left",
     "## Yr Hyn sy’n Aros"),
    ("Pennant saw ‘nothing more than an elevated space, with foundations consisting of stone and mortar, and a foss at some distance from it’.[[cite:cb33-pennant-prestatyn]] Lewis described the same small traces of the foundations on a raised spot called Plas Prestatyn, in a meadow below the mill, with signs of the ditch around it.[[cite:cb33-lewis-prestatyn]]",
     "Gwelodd Pennant ‘ddim mwy na llecyn uchel, gyda sylfeini o gerrig a morter, a ffos beth pellter oddi wrtho’.[[cite:cb33-pennant-prestatyn]] Disgrifiodd Lewis yr un olion bychain o’r sylfeini ar lecyn uchel o’r enw Plas Prestatyn, mewn dôl islaw’r felin, gydag arwyddion o’r ffos o’i gwmpas.[[cite:cb33-lewis-prestatyn]]"),
    ("The site was dug in 1913. It proved to be a roughly rectangular enclosure with traces of walling and an outer ditch, and inside it, set off-centre, a low circular motte about 20 metres across with its own ditch.[[cite:g24-coflein-prestatyncastle]] In the drought of 2018, on 19 July, the buried lines of the castle showed clearly as parchmarks seen from the air.[[cite:g24-coflein-prestatyncastle]] Cadw protects it today as a scheduled motte and bailey.[[cite:cb33-cadw-prestatyn]]",
     "Cloddiwyd y safle yn 1913. Cafwyd mai clostir go betryal ydoedd, gydag olion muriau a ffos allanol, ac o’i fewn, heb fod yn y canol, fwnt crwn isel tua 20 metr ar draws gyda’i ffos ei hun.[[cite:g24-coflein-prestatyncastle]] Yn sychder 2018, ar 19 Gorffennaf, dangosodd llinellau claddedig y castell yn glir fel olion crasu a welwyd o’r awyr.[[cite:g24-coflein-prestatyncastle]] Mae Cadw yn ei warchod heddiw yn fwnt a beili cofrestredig.[[cite:cb33-cadw-prestatyn]]"),
    ("The grassy field at Prestatyn marks the place where the Welsh princes ended the crown’s hold on Tegeingl. Owain Gwynedd, Cadwaladr and the Lord Rhys broke Rhuddlan and Prestatyn together in 1167, and the fertile coast between the Clwyd and the Dee, held by English settlers since the days of Mercia, came back under a prince of Gwynedd.[[cite:b3f-brut-1167,cb33-lloyd-tegeingl,b3f-lloyd-1165]]",
     "Mae’r cae glas ym Mhrestatyn yn nodi’r fan lle daeth tywysogion Cymru â gafael y goron ar Degeingl i ben. Torrodd Owain Gwynedd, Cadwaladr a’r Arglwydd Rhys Ruddlan a Phrestatyn gyda’i gilydd yn 1167, a daeth yr arfordir ffrwythlon rhwng Clwyd a Dyfrdwy, a ddelid gan ymsefydlwyr Seisnig ers dyddiau Mersia, yn ôl dan dywysog Gwynedd.[[cite:b3f-brut-1167,cb33-lloyd-tegeingl,b3f-lloyd-1165]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> town-prestatyn.html | Prestatyn, the town",
     "-> town-prestatyn.html | Tref Prestatyn"),
    ("-> battle-the-siege-of-rhuddlan.html | The Siege of Rhuddlan, 1167",
     "-> battle-the-siege-of-rhuddlan.html | Gwarchae Rhuddlan, 1167"),
    ("-> person-owain-gwynedd.html | Owain Gwynedd",
     "-> person-owain-gwynedd.html | Owain Gwynedd"),
    ("-> person-cadwaladr.html | Cadwaladr ap Gruffudd",
     "-> person-cadwaladr.html | Cadwaladr ap Gruffudd"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> place-cantref-tegeingl.html | Tegeingl",
     "-> place-cantref-tegeingl.html | Tegeingl"),
    ("-> place-basingwerk.html | Basingwerk Abbey",
     "-> place-basingwerk.html | Abaty Dinas Basing"),
    ("-> place-dyserth-castle.html | Dyserth Castle",
     "-> place-dyserth-castle.html | Castell Dyserth"),
])


LONG["rudbaxton-rath"] = _page([
    ("Rudbaxton Rath is a great ringed earthwork on a hilltop in the parish of Rudbaxton, about three miles north-east of Haverfordwest.[[cite:cb33-lewis-rudbaxton]] It has an outer ring and a smaller inner ring raised like a keep, and the Royal Commission named it the best preserved of all the ‘raths’ of Pembrokeshire.[[cite:cb33-rcahmw-rath,cb33-rcahmw-raths]] In the Middle Ages its rampart carried a chapel of Saint Leonard, called in its grant the chapel ‘of Simon’s Castle’.[[cite:cb33-rcahmw-rath]]",
     "Gwrthglawdd mawr cylchog ar ben bryn ym mhlwyf Rudbaxton, tua thair milltir i’r gogledd-ddwyrain o Hwlffordd, yw Rhath Rudbaxton.[[cite:cb33-lewis-rudbaxton]] Mae iddo gylch allanol a chylch mewnol llai wedi’i godi fel gorthwr, ac enwodd y Comisiwn Brenhinol ef yr orau ei chadw o holl ‘raths’ Sir Benfro.[[cite:cb33-rcahmw-rath,cb33-rcahmw-raths]] Yn yr Oesoedd Canol safai capel Sant Lenard ar ei glawdd, a elwid yn ei rodd yn gapel ‘Castell Simon’.[[cite:cb33-rcahmw-rath]]"),
    ("|| Stands | On a hill in Rudbaxton parish, about three miles north-east of Haverfordwest[[cite:cb33-lewis-rudbaxton]]",
     "|| Saif | Ar fryn ym mhlwyf Rudbaxton, tua thair milltir i’r gogledd-ddwyrain o Hwlffordd[[cite:cb33-lewis-rudbaxton]]"),
    ("|| Kind | ‘A ringed enclosure with a ringed keep’[[cite:cb33-rcahmw-rath]]",
     "|| Math | ‘Clostir cylchog gyda gorthwr cylchog’[[cite:cb33-rcahmw-rath]]"),
    ("|| Chapel | St Leonard’s, ‘de Castro Symonis’, given to the commandery of Slebech[[cite:cb33-rcahmw-rath,cb33-fenton-rath]]",
     "|| Capel | Sant Lenard, ‘de Castro Symonis’, a roddwyd i gomandri Slebets[[cite:cb33-rcahmw-rath,cb33-fenton-rath]]"),
    ("|| Recorded | Mass in St Leonard’s Chapel allowed in 1398[[cite:cb33-rcahmw-rath]]",
     "|| Cofnodwyd | Caniatáu offeren yng Nghapel Sant Lenard yn 1398[[cite:cb33-rcahmw-rath]]"),
    ("|| Protected | A scheduled monument (Cadw PE101)[[cite:cb33-cadw-rudbaxton]]",
     "|| Gwarchodir | Heneb gofrestredig (Cadw PE101)[[cite:cb33-cadw-rudbaxton]]"),
    ("## A Hill Above the Cleddau",
     "## Bryn uwchben y Cleddau"),
    ("Rudbaxton lies on the old road from Haverfordwest to Fishguard. The Western Cleddau flows through the parish, and so does a little stream called the Rhath brook, which runs into the river.[[cite:cb33-lewis-rudbaxton]] Samuel Lewis wrote in 1849 that on a hill in the parish was ‘an encampment, called by the country people “the Rhâth”’.[[cite:cb33-lewis-rudbaxton]]",
     "Mae Rudbaxton ar yr hen ffordd o Hwlffordd i Abergwaun. Mae Cleddau Wen yn llifo drwy’r plwyf, a nant fach o’r enw nant y Rhath hefyd, sy’n rhedeg i’r afon.[[cite:cb33-lewis-rudbaxton]] Ysgrifennodd Samuel Lewis yn 1849 fod ar fryn yn y plwyf ‘wersyll, a elwir gan bobl y wlad “y Rhath”’.[[cite:cb33-lewis-rudbaxton]]"),
    ("Richard Fenton, the Pembrokeshire historian, turned off the main road to see it. He called it ‘a very conspicuous object from a great distance’. It holds the top of a cone-shaped hill that rises boldly on its own out of the vale.[[cite:cb33-fenton-rath]] William Llewellin, who described it, with a plan, in Archaeologia Cambrensis in 1864, placed it on a high spot overlooking Cartlet Brook and Wiston Mill, and called it the largest work of its kind that he knew.[[cite:cb33-ac-raths]]",
     "Trodd Richard Fenton, hanesydd Sir Benfro, oddi ar y briffordd i’w weld. Galwodd ef yn ‘wrthrych amlwg iawn o bellter mawr’. Mae ar ben bryn ar ffurf côn sy’n codi’n eofn ar ei ben ei hun o’r dyffryn.[[cite:cb33-fenton-rath]] Gosododd William Llewellin, a’i disgrifiodd, gyda chynllun, yn Archaeologia Cambrensis yn 1864, ef ar lecyn uchel uwchben nant Cartlet a melin Cas-wis, a’i alw’r gwaith mwyaf o’i fath a adwaenai.[[cite:cb33-ac-raths]]"),
    ("## The Shape of the Rath",
     "## Ffurf y Rhath"),
    ("The Royal Commission printed a description by Lieutenant-Colonel W. Ll. Morgan, who visited on 27 August 1915. He called it ‘a ringed enclosure with a ringed keep’.[[cite:cb33-rcahmw-rath]] The outer ring measures 320 feet from north to south inside. On the south its rampart stands 10 feet high, with a fall of 23 feet to a ditch 6 feet deep. On the north it is 8 feet high, and the entrance is on that side.[[cite:cb33-rcahmw-rath]]",
     "Argraffodd y Comisiwn Brenhinol ddisgrifiad gan yr Is-gyrnol W. Ll. Morgan, a ymwelodd ar 27 Awst 1915. Galwodd ef yn ‘glostir cylchog gyda gorthwr cylchog’.[[cite:cb33-rcahmw-rath]] Mae’r cylch allanol yn mesur 320 troedfedd o’r gogledd i’r de y tu mewn. Ar y de mae ei glawdd 10 troedfedd o uchder, gyda chwymp o 23 troedfedd i ffos 6 troedfedd o ddyfnder. Ar y gogledd mae’n 8 troedfedd o uchder, ac ar yr ochr honno mae’r fynedfa.[[cite:cb33-rcahmw-rath]]"),
    ("Inside lies the second ring, 150 feet by 100, with a rampart 5 feet high above its own ditch and an entrance to the north-east.[[cite:cb33-rcahmw-rath]] Llewellin saw that this inner camp was raised well above the floor of the outer one, ‘a kind of keep’, and he took uneven ground within it to mark the site of a mound.[[cite:cb33-ac-raths]]",
     "Y tu mewn mae’r ail gylch, 150 troedfedd wrth 100, gyda chlawdd 5 troedfedd o uchder uwchben ei ffos ei hun a mynedfa i’r gogledd-ddwyrain.[[cite:cb33-rcahmw-rath]] Gwelodd Llewellin fod y gwersyll mewnol hwn wedi’i godi’n uchel uwchben llawr yr un allanol, ‘math o orthwr’, a chymerodd dir anwastad ynddo’n arwydd o safle twmpath.[[cite:cb33-ac-raths]]"),
    ("The banks are so high that both writers recorded the same thing. Fenton wrote that from the open space inside ‘you cannot see any thing without but the sky’.[[cite:cb33-fenton-rath]] Llewellin recorded the common saying that from the centre ‘the heavens alone can be seen’. He also found a large well on the north-east side and another spring a few yards from the entrance.[[cite:cb33-ac-raths]]",
     "Mae’r cloddiau mor uchel fel y cofnododd y ddau awdur yr un peth. Ysgrifennodd Fenton na ellir, o’r llecyn agored y tu mewn, ‘weld dim y tu allan ond yr awyr’.[[cite:cb33-fenton-rath]] Cofnododd Llewellin y dywediad cyffredin mai ‘y nefoedd yn unig’ a welir o’r canol. Cafodd hefyd ffynnon fawr ar yr ochr ogledd-ddwyreiniol a tharddell arall ychydig lathenni o’r fynedfa.[[cite:cb33-ac-raths]]"),
    ("## The Name Rath",
     "## Yr Enw Rhath"),
    ("Earthworks are more common in Pembrokeshire than in any other part of Wales. John Leland, in the 1530s, described them as ‘hills and dikes, with bulwarks of yerth, as campes of men of warre or closures for cattle’.[[cite:cb33-ac-raths]] In the middle of the county they are known as raths.[[cite:cb33-ac-raths,cb33-rcahmw-raths]]",
     "Mae gwrthgloddiau’n amlach yn Sir Benfro nag mewn unrhyw ran arall o Gymru. Disgrifiodd John Leland hwy yn y 1530au fel ‘hills and dikes, with bulwarks of yerth, as campes of men of warre or closures for cattle’.[[cite:cb33-ac-raths]] Yng nghanol y sir fe’u gelwir yn rathau.[[cite:cb33-ac-raths,cb33-rcahmw-raths]]"),
    ("The oldest record of the name is this very site. George Owen, the Elizabethan historian of Pembrokeshire, wrote of ‘St. Leonard’s Rathe, an old fort on high ground’.[[cite:cb33-rcahmw-raths]] The Royal Commission counted about thirty-six raths, all in a narrow belt across the centre of the county, of many different kinds and ages.[[cite:cb33-rcahmw-raths]]",
     "Y cofnod hynaf o’r enw yw’r safle hwn ei hun. Ysgrifennodd George Owen, hanesydd Sir Benfro yn oes Elisabeth, am ‘St. Leonard’s Rathe, an old fort on high ground’.[[cite:cb33-rcahmw-raths]] Cyfrifodd y Comisiwn Brenhinol tua thri deg chwech o rathau, oll mewn llain gul ar draws canol y sir, o lawer math ac oed gwahanol.[[cite:cb33-rcahmw-raths]]"),
    ("The word is Welsh. Professor Edward Anwyl explained rhath as an old Welsh word for a ‘circular fortified spot, mound or hill’, and Colonel Morgan linked the same name with Roath near Cardiff, in Welsh Y Rhath.[[cite:cb33-rcahmw-raths]] Lewis gave the Rudbaxton site its Welsh form, ‘the Rhâth’.[[cite:cb33-lewis-rudbaxton,cb33-rcahmw-raths]]",
     "Gair Cymraeg ydyw. Esboniodd yr Athro Edward Anwyl mai hen air Cymraeg yw rhath am ‘fan caerog crwn, twmpath neu fryn’, a chysylltodd y Cyrnol Morgan yr un enw â’r Rhath ger Caerdydd.[[cite:cb33-rcahmw-raths]] Rhoddodd Lewis ei ffurf Gymraeg i safle Rudbaxton, ‘y Rhâth’.[[cite:cb33-lewis-rudbaxton,cb33-rcahmw-raths]]"),
    ("Two public bodies have classed the site. Cadw lists it today as a prehistoric rath.[[cite:cb33-cadw-rudbaxton]] The Royal Commission of 1925 placed it among the castle mounts with enclosures, and wrote that the mottes of this county usually go by the name of raths, ‘of which the best preserved example is The Rath in the parish of Rudbaxton’.[[cite:cb33-rcahmw-rath,cb33-rcahmw-raths]]",
     "Mae dau gorff cyhoeddus wedi dosbarthu’r safle. Mae Cadw yn ei restru heddiw’n rhath gynhanesyddol.[[cite:cb33-cadw-rudbaxton]] Gosododd Comisiwn Brenhinol 1925 ef ymhlith y mwntiau castell â chlostiroedd, gan ysgrifennu mai raths y gelwir mwntiau’r sir hon fel rheol, ‘a’r enghraifft orau ei chadw yw’r Rath ym mhlwyf Rudbaxton’.[[cite:cb33-rcahmw-rath,cb33-rcahmw-raths]]"),
    ("## Simon’s Castle and St Leonard’s Chapel",
     "## Castell Simon a Chapel Sant Lenard"),
    ("The medieval name of the place survives in a grant. Alexander Rudepac, lord of Rudbaxton, gave the chapel to the commandery of the Knights Hospitallers at Slebech, and the grant calls it ‘Capella Sancti Leonardi de Castro Symonis’, the chapel of Saint Leonard of Simon’s Castle.[[cite:cb33-rcahmw-rath,cb33-fenton-rath]] Fenton wrote that Rudepac also gave Slebech the church of Rudbaxton, and that his gift had to be confirmed by the overlord at Wiston.[[cite:cb33-fenton-rath]] In 1622 William Laud, then bishop of St Davids, was allowed to hold Rudbaxton because the income of his see was so small.[[cite:cb33-fenton-rath]]",
     "Mae enw canoloesol y lle wedi goroesi mewn rhodd. Rhoddodd Alexander Rudepac, arglwydd Rudbaxton, y capel i gomandri Marchogion yr Ysbyty yn Slebets, ac mae’r rhodd yn ei alw’n ‘Capella Sancti Leonardi de Castro Symonis’, capel Sant Lenard yng Nghastell Simon.[[cite:cb33-rcahmw-rath,cb33-fenton-rath]] Ysgrifennodd Fenton i Rudepac roi eglwys Rudbaxton hefyd i Slebets, a bod rhaid i’r arglwydd yng Nghas-wis gadarnhau ei rodd.[[cite:cb33-fenton-rath]] Yn 1622 cafodd William Laud, esgob Tyddewi bryd hynny, ganiatâd i ddal bywoliaeth Rudbaxton am fod incwm ei esgobaeth mor fach.[[cite:cb33-fenton-rath]]"),
    ("In 1398 the rector of ‘Rodepakston’ was given leave to celebrate mass in St Leonard’s Chapel.[[cite:cb33-rcahmw-rath]] The chapel stood on the north-east slope of the rampart. A few low ruins were still there in the middle of the 19th century, when a great number of bones were dug up. Llewellin feared they had been ‘very irreverently dealt with’.[[cite:cb33-rcahmw-rath,cb33-ac-raths]] The well beside the chapel was restored a few years before 1915.[[cite:cb33-rcahmw-rath]] St Leonard’s was not the parish’s only chapel. Lewis named two more, of St Margaret and St Catherine, both in ruins by his day.[[cite:cb33-lewis-rudbaxton]] In the same year, 1398, the rector was granted forty days’ indulgence in aid of repairing a bridge called ‘Rebbruge’ and its chapel. That chapel stood at the end of St Catherine’s Bridge, on the Rudbaxton side of the Western Cleddau, and no trace of it remains.[[cite:cb33-rcahmw-rath]]",
     "Yn 1398 cafodd rheithor ‘Rodepakston’ ganiatâd i ddweud offeren yng Nghapel Sant Lenard.[[cite:cb33-rcahmw-rath]] Safai’r capel ar lethr gogledd-ddwyreiniol y clawdd. Roedd ychydig o adfeilion isel yno o hyd yng nghanol y 19eg ganrif, pan godwyd nifer fawr o esgyrn. Ofnai Llewellin iddynt gael eu trin ‘yn amharchus iawn’.[[cite:cb33-rcahmw-rath,cb33-ac-raths]] Adferwyd y ffynnon wrth ymyl y capel ychydig flynyddoedd cyn 1915.[[cite:cb33-rcahmw-rath]] Nid Sant Lenard oedd unig gapel y plwyf. Enwodd Lewis ddau arall, y Santes Marged a’r Santes Catrin, ill dau’n adfeilion erbyn ei ddydd ef.[[cite:cb33-lewis-rudbaxton]] Yn yr un flwyddyn, 1398, cafodd y rheithor ddeugain diwrnod o faddeueb at drwsio pont o’r enw ‘Rebbruge’ a’i chapel. Safai’r capel hwnnw ar ben Pont y Santes Catrin, ar ochr Rudbaxton i Gleddau Wen, ac nid oes olion ohono ar ôl.[[cite:cb33-rcahmw-rath]]"),
    ("## Daugleddau and the Welsh Princes",
     "## Daugleddau a Thywysogion Cymru"),
    ("Rudbaxton lay in Daugleddau, the land between the two Cleddau rivers. Lloyd wrote that it fell mainly to a Fleming named Wizo, who built the castle of Wiston, known to the Cymry as Castell Gwis, and was followed there by his son Walter.[[cite:cb15-lloyd-wizo]] It was Walter fitz Wizo who founded the commandery at Slebech, on the banks of the Eastern Cleddau.[[cite:cb15-lloyd-1193]] The church of Rudbaxton itself, ‘Ecclesia de Rudepagstona’, is named in Wizo’s grant to the Knights Hospitallers.[[cite:cb33-rcahmw-rath]]",
     "Roedd Rudbaxton yn Naugleddau, y tir rhwng y ddwy afon Cleddau. Ysgrifennodd Lloyd iddo syrthio’n bennaf i Ffleming o’r enw Wizo, a gododd gastell Cas-wis, Castell Gwis i’r Cymry, a’i fab Walter a’i dilynodd yno.[[cite:cb15-lloyd-wizo]] Walter fab Wizo a sefydlodd y comandri yn Slebets, ar lannau Cleddau Ddu.[[cite:cb15-lloyd-1193]] Enwir eglwys Rudbaxton ei hun, ‘Ecclesia de Rudepagstona’, yn rhodd Wizo i Farchogion yr Ysbyty.[[cite:cb33-rcahmw-rath]]"),
    ("The Welsh princes came back to this country again and again. In 1147 the sons of Gruffudd ap Rhys, with Hywel ab Owain Gwynedd, ‘the readiest in conflicts, and the wisest in council’, took the castle of Gwys.[[cite:ch1-brut-wiston,cb15-lloyd-1147]] In 1193 Hywel Sais, son of the Lord Rhys, surprised Wiston and captured its lord, Philip fitz Wizo, with his family.[[cite:cb15-lloyd-1193]] In 1220 Llywelyn ab Iorwerth destroyed the castle of Gwys, burned the town, and went round Rhos and Daugleddau in five days.[[cite:b3g-brut-1220]]",
     "Daeth tywysogion Cymru yn ôl i’r wlad hon dro ar ôl tro. Yn 1147 cipiodd meibion Gruffudd ap Rhys, gyda Hywel ab Owain Gwynedd, ‘y parotaf mewn brwydr a’r doethaf mewn cyngor’, gastell Gwys.[[cite:ch1-brut-wiston,cb15-lloyd-1147]] Yn 1193 daeth Hywel Sais, mab yr Arglwydd Rhys, yn ddirybudd ar Gas-wis a chipio’i arglwydd, Philip fab Wizo, gyda’i deulu.[[cite:cb15-lloyd-1193]] Yn 1220 dinistriodd Llywelyn ab Iorwerth gastell Gwys, llosgi’r dref, a mynd o amgylch Rhos a Daugleddau mewn pum niwrnod.[[cite:b3g-brut-1220]]"),
    ("## Later Years at Rudbaxton",
     "## Blynyddoedd Diweddarach yn Rudbaxton"),
    ("The rath had a later life as a stronghold. Fenton recorded the local account that it was held as a post in the Civil War, and that armour of various ages had been dug up there.[[cite:cb33-fenton-rath]]",
     "Cafodd y rhath fywyd diweddarach yn amddiffynfa. Cofnododd Fenton yr hanes lleol iddo gael ei ddal yn safle yn y Rhyfel Cartref, ac i arfwisg o wahanol oesoedd gael ei chodi yno.[[cite:cb33-fenton-rath]]"),
    ("The parish has a second castle mound. Beside the church of St Michael stands Rudbaxton Mount, a round mound with a flat top 40 feet across and a fall of 15 feet to its ditch, with no bailey.[[cite:cb33-rcahmw-rath,cb33-lewis-rudbaxton]] Cadw protects it too, as Rudbaxton Motte.[[cite:cb33-cadw-rudbaxton]] Sir Thomas Picton, who fell at Waterloo, grew up at Poyston in this parish and was baptised in its church.[[cite:e8c-dwb-picton,cb33-rcahmw-rath]]",
     "Mae ail dwmpath castell yn y plwyf. Wrth eglwys Sant Mihangel saif Twmpath Rudbaxton, twmpath crwn â chopa gwastad 40 troedfedd ar draws a chwymp o 15 troedfedd i’w ffos, heb feili.[[cite:cb33-rcahmw-rath,cb33-lewis-rudbaxton]] Mae Cadw yn ei warchod hefyd, fel Rudbaxton Motte.[[cite:cb33-cadw-rudbaxton]] Magwyd Syr Thomas Picton, a syrthiodd yn Waterloo, ym Mhoyston yn y plwyf hwn, a’i fedyddio yn ei eglwys.[[cite:e8c-dwb-picton,cb33-rcahmw-rath]]"),
    ("The rath on its hill is the oldest landmark of the parish. Its Welsh name was already old when George Owen wrote it down, its rampart once held the chapel of Simon’s Castle, and from its rings the castle country of Daugleddau, fought over by the Lord Rhys’s sons and by Llywelyn ab Iorwerth, lies all around.[[cite:cb33-rcahmw-raths,cb33-rcahmw-rath,b3g-brut-1220]]",
     "Y rhath ar ei fryn yw nod tir hynaf y plwyf. Roedd ei enw Cymraeg eisoes yn hen pan ysgrifennodd George Owen ef, bu capel Castell Simon unwaith ar ei glawdd, ac o’i gylchoedd mae gwlad gestyll Daugleddau, yr ymladdodd meibion yr Arglwydd Rhys a Llywelyn ab Iorwerth drosti, o gwmpas ym mhob man.[[cite:cb33-rcahmw-raths,cb33-rcahmw-rath,b3g-brut-1220]]"),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-wiston-castle.html | Wiston Castle",
     "-> place-wiston-castle.html | Castell Cas-wis"),
    ("-> battle-wiston-castle-stormed.html | Wiston Castle Stormed",
     "-> battle-wiston-castle-stormed.html | Cipio Castell Cas-wis"),
    ("-> place-haverfordwest-castle.html | Haverfordwest Castle",
     "-> place-haverfordwest-castle.html | Castell Hwlffordd"),
    ("-> town-haverfordwest.html | Haverfordwest, the town",
     "-> town-haverfordwest.html | Tref Hwlffordd"),
    ("-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd",
     "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("-> person-thomas-picton.html | Sir Thomas Picton",
     "-> person-thomas-picton.html | Syr Thomas Picton"),
])


PLACES = [
    ("plas-baglan", "Plas Baglan", "Plas Baglan", "medieval", 51.61571, -3.79786, "1200s", "castle", "",
     "The stone court of the lords of Afan, heirs of Iestyn ap Gwrgant, on the edge of Cwm Baglan above Port Talbot.",
     "Llys carreg arglwyddi Afan, etifeddion Iestyn ap Gwrgant, ar ymyl Cwm Baglan uwchben Port Talbot."),
    ("prestatyn-castle", "Prestatyn Castle", "Castell Prestatyn", "medieval", 53.33835, -3.39423, "1167", "castle", "",
     "The motte of Robert Banastre in Tegeingl, destroyed by Owain Gwynedd, Cadwaladr and the Lord Rhys in 1167.",
     "Mwnt Robert Banastre yn Nhegeingl, a ddinistriwyd gan Owain Gwynedd, Cadwaladr a’r Arglwydd Rhys yn 1167."),
    ("rudbaxton-rath", "Rudbaxton Rath", "Rhath Rudbaxton", "medieval", 51.83193, -4.92553, "1398", "castle", "",
     "The great ringed earthwork near Haverfordwest, with the site of St Leonard’s chapel ‘of Simon’s Castle’ on its rampart.",
     "Y gwrthglawdd cylchog mawr ger Hwlffordd, gyda safle capel Sant Lenard ‘Castell Simon’ ar ei glawdd."),
]

PHOTOS = {
    "plas-baglan": ("St Baglan medieval Church, Port Talbot.JPG", "The old church of Saint Baglan, close to Plas Baglan",
                    "Hen eglwys Sant Baglan, yn agos at Blas Baglan", "RobinLeicester, CC BY-SA 3.0"),
    "prestatyn-castle": ("Prestatyn Overview.jpg", "Prestatyn and the coastal plain of Tegeingl",
                         "Prestatyn a gwastadedd arfordirol Tegeingl", "WelshOfWallStreet, CC BY-SA 4.0"),
    "rudbaxton-rath": ("St. Michael Church, Rudbaxton - geograph.org.uk - 5718107.jpg", "St Michael’s church, Rudbaxton, the parish of the Rath",
                       "Eglwys Sant Mihangel, Rudbaxton, plwyf y Rhath", "welshbabe, CC BY-SA 2.0"),
}
