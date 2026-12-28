"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b14:
Hay Castle (new place "hay-castle"), Margam Castle (new place "margam-castle": the Talbots' house of 1830–35; the old place
"margam" is the Margam Stones Museum page, which keeps its short five-minute note on the house and now links here), Castell
Morgraig (new place "morgraig-castle") and Morlais Castle (new place "morlais-castle"). None had a LONG, GROW or ADD of its own.

New sources, prefix cb14-, each opened and read on 3 December 2026: Samuel Lewis, A Topographical Dictionary of Wales (1849,
British History Online: Hay, Margam, Aberavon, Eglwysilan, Merthyr Tydfil); J. E. Lloyd, A History of Wales (1911), vol. II;
G. T. Clark, Mediaeval Military Architecture in England (1884), vol. II, "Morlais Castle"; G. T. Clark, The Land of Morgan
(1883); Cadw scheduled-monument reports BR076 (Hay), GM028 (Morlais) and GM031 (Castell Morgraig); Cadw listed building
14170 (Margam Castle) and registered park and garden report 239 (Margam Park); Hay Castle Trust's history pages; Reports
and Transactions of the Cardiff Naturalists' Society, vols. LII–LVI (1919–23). Older keys (g02-, f12a-, f11c-, bt3-, cf-,
cp-, t1c-, g4c-, g31-, g19-, g76-) are reused for what their notes say.
Castell Morgraig has few sources that open from the cloud (John Ward's report of the 1903 dig, Trans. Cardiff Nat. Soc.
XXXVIII, is not online), so its page is shorter than ten minutes.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_HCT = "https://www.haycastletrust.org/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


def _two(pairs):
    """English and Cymraeg lines written side by side, so the two lists always pair up line by line."""
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_HCTB = ("Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_CLOM = ("G. T. Clark (London: Wyman and Sons, 1883); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1883); Internet Archive")
_CNS = ("Cardiff Naturalists’ Society, Reports and Transactions, vols. LII–LVI (Cardiff, 1919–23); Internet Archive",
        "Cymdeithas Naturiaethwyr Caerdydd, Reports and Transactions, cyf. LII–LVI (Caerdydd, 1919–23); Internet Archive")

# ---------- Hay ----------
_s("cb14-lewis-hay", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Hay", *_LEWIS,
   "Leland and Camden thought the Romans were here, and Leland heard of Roman coins (‘Jews’ money’) and old foundations, none "
   "remembered by 1849; Bernard Newmarch granted the manor to Sir Philip Walwyn, thought by some to have built a castle; "
   "William Revel gave the church of St Mary ‘at the Hay’ to Brecon priory with Bernard’s consent, Bernard being at its "
   "dedication; all accounts agree the castle was at last re-erected by Bernard’s great-grandson on the female side, William "
   "de Breos, and local tradition says his wife Maud de St Valeri, ‘Moll Walbee’, built it in one night, ‘authentic history’ "
   "showing her a woman of great courage and understanding; on William’s attainder Hay was forfeited and restored to his son "
   "Giles, Bishop of Hereford, then to Reginald, who married a daughter of Llywelyn ab Iorwerth and with him joined the "
   "barons against John; the castle was later demolished by the Welsh and rebuilt by Henry III in 1231; Llywelyn took it in "
   "1233 with every English castle in Brycheiniog but Brecon; the decay Leland saw is ascribed to Owain Glyndŵr’s raids; after "
   "the last Duke of Buckingham’s death it was restored to his son Lord Stafford; it passed by irregular means to James Boyle "
   "and in James I’s reign to Howel Gwyn of Trecastle, by marriage with Mary, Boyle’s granddaughter, who is supposed to have "
   "built the mansion; after Mrs Gwyn’s death in 1702 it was let in apartments; now a gentleman’s residence; one street leads "
   "south-eastward round the castle.",
   "Credai Leland a Camden fod y Rhufeiniaid yma, a chlywodd Leland am ddarnau arian Rhufeinig (‘arian yr Iddewon’) a hen "
   "sylfeini, heb gof amdanynt erbyn 1849; rhoddodd Bernard Newmarch y faenor i Syr Philip Walwyn, a gododd gastell yn ôl rhai; "
   "rhoddodd William Revel eglwys y Santes Fair ‘yn y Gelli’ i briordy Aberhonddu â chaniatâd Bernard, a Bernard yn bresennol "
   "pan gysegrwyd hi; cytuna pob hanes mai William de Breos, gor-ŵyr Bernard ar ochr ei fam, a ailgododd y castell o’r diwedd, "
   "a dywed traddodiad lleol i’w wraig Maud de St Valeri, ‘Moll Walbee’, ei godi mewn un noson, a ‘gwir hanes’ yn dangos ei "
   "bod yn wraig o ddewrder a dealltwriaeth mawr; pan gondemniwyd William fforffedwyd y Gelli a’i hadfer i’w fab Giles, Esgob "
   "Henffordd, yna i Reginald, a briododd ferch Llywelyn ab Iorwerth ac a ymunodd ag ef a’r barwniaid yn erbyn John; yn "
   "ddiweddarach dymchwelwyd y castell gan y Cymry a’i ailgodi gan Harri III yn 1231; cipiodd Llywelyn ef yn 1233 gyda phob "
   "castell Seisnig ym Mrycheiniog ond Aberhonddu; priodolir y dadfeiliad a welodd Leland i gyrchoedd Owain Glyndŵr; wedi "
   "marw Dug olaf Buckingham fe’i hadferwyd i’w fab yr Arglwydd Stafford; aeth trwy ddulliau afreolaidd i James Boyle ac yn "
   "nheyrnasiad Iago I i Hywel Gwyn o Drecastell trwy briodas â Mary, wyres Boyle, a gododd y plasty yn ôl pob tebyg; wedi "
   "marw Mrs Gwyn yn 1702 fe’i gosodwyd yn fflatiau; bellach yn gartref bonheddwr; mae un stryd yn arwain tua’r de-ddwyrain o "
   "amgylch y castell.",
   _BHO + "pp411-418")
_s("cb14-lloyd-hay", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 436–7, 586, 645, 650", *_LLOYD,
   "La Haie Taillée, ‘the clipped hedge’, which the Welsh rendered ‘Y Gelli Gandryll’, was the seat of a castle held for "
   "Bernard de Neufmarché by William Revel, the fief soon reverting to the chief lord; Bernard’s daughter Sybil married Miles "
   "of Gloucester in spring 1121, and Miles held Brycheiniog firmly until his death; Breconshire tradition kept a lively "
   "image of ‘Moll Walbee’, believed to have built Hay Castle in a single night; in May 1215 Giles de Breos sent his brother "
   "Reginald to join the Welsh against the king’s constables, winning Pencelli, Abergavenny, White Castle and Skenfrith and "
   "then Brecon, Hay, Radnor, Builth and Blaenllyfni; in July and August 1216 King John, failing to win Reginald’s "
   "submission, burnt his castles of Hay and Radnor (John was at Hay on 27–28 July).",
   "Roedd La Haie Taillée, ‘y clawdd wedi’i dorri’, a droes y Cymry’n ‘Y Gelli Gandryll’, yn safle castell a ddaliwyd dros "
   "Bernard de Neufmarché gan William Revel, a’r ffi’n dychwelyd yn fuan i’r prif arglwydd; priododd Sybil, merch Bernard, â "
   "Miles o Gaerloyw yng ngwanwyn 1121, a daliodd Miles Frycheiniog yn gadarn hyd ei farw; cadwodd traddodiad Brycheiniog "
   "ddarlun byw o ‘Moll Walbee’, y credid iddi godi Castell y Gelli mewn un noson; ym Mai 1215 anfonodd Giles de Breos ei "
   "frawd Reginald i ymuno â’r Cymry yn erbyn cwnstabliaid y brenin, gan ennill Pencelli, y Fenni, y Castell Gwyn ac "
   "Ynysgynwraidd ac yna Aberhonddu, y Gelli, Maesyfed, Llanfair-ym-Muallt a Blaenllyfni; yng Ngorffennaf ac Awst 1216 "
   "llosgodd y Brenin John gestyll Reginald yn y Gelli a Maesyfed, wedi methu cael ei ymostyngiad (bu John yn y Gelli ar "
   "27–28 Gorffennaf).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb14-lloyd-1231", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 673–6: the war of 1231", *_LLOYD,
   "At the beginning of June 1231 Llywelyn suddenly resolved on war and kindled revolt throughout South Wales; Radnor with "
   "its castle, and the towns of Hay and Brecon, were involved in fiery ruin; a fight, probably on the Wye near Hay (‘non "
   "longe ab Haya’ in the Tewkesbury annals), brought him a signal success with the help of a trick played on the English by "
   "a monk of Cwm Hir; on 30 November 1231 a truce for a year was concluded.",
   "Ddechrau Mehefin 1231 penderfynodd Llywelyn yn ddisymwth ar ryfel a chynnau gwrthryfel trwy’r De; aeth Maesyfed a’i "
   "chastell, a threfi’r Gelli ac Aberhonddu, yn wenfflam; daeth ymladd, ar Wy ger y Gelli yn ôl pob tebyg (‘non longe ab "
   "Haya’ yn Annales Theokesberiae), â llwyddiant nodedig iddo trwy gymorth tric a chwaraeodd mynach o Gwm-hir ar y Saeson; "
   "ar 30 Tachwedd 1231 cytunwyd ar gadoediad am flwyddyn.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb14-lloyd-1264", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 734–5, 738", *_LLOYD,
   "In February 1264 Edward and the marchers captured the Bohun castles of Huntington and Hay and went on into Brecknock; "
   "in the summer Llywelyn ap Gruffudd co-operated with Earl Simon de Montfort in an expedition that won for the government "
   "the castles of Hereford, Hay, Ludlow and Richard’s Castle; at his death Humphrey de Bohun held the lordships of Hay and "
   "Huntington, but the bulk of Brecknock was in Llywelyn’s hands.",
   "Yn Chwefror 1264 cipiodd Edward ac arglwyddi’r Mers gestyll Bohun yn Huntington a’r Gelli a mynd ymlaen i Frycheiniog; yn "
   "yr haf cydweithiodd Llywelyn ap Gruffudd â’r Iarll Simon de Montfort mewn ymgyrch a enillodd i’r llywodraeth gestyll "
   "Henffordd, y Gelli, Llwydlo a Richard’s Castle; pan fu farw daliai Humphrey de Bohun arglwyddiaethau’r Gelli a Huntington, "
   "ond roedd y rhan fwyaf o Frycheiniog yn nwylo Llywelyn.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb14-cadw-hay", "Cadw, scheduled monument BR076", "Cadw, heneb gofrestredig BR076",
   "Hay Castle: Scheduled Monument Full Report (BR076)", *_CADW,
   "Built in the late 12th or early 13th century by the de Braose family: a sub-circular mound 110 m by 100 m topped by a "
   "circular enclosure and a stone keep; in 1216 King John burnt the town and castle; destroyed several times in the 13th "
   "century and rebuilt by Henry III; held by the House of Lancaster 1380–1421, which repaired it in 1416; recorded as "
   "defensible against the Welsh in 1403; then held by the Earls of Stafford and Dukes of Buckingham, the last of whom "
   "remodelled the keep in the late 15th or early 16th century; in the 1660s much of the medieval lodgings was demolished for "
   "a new mansion by James Boyle of Hereford; the curtain wall was gradually taken down, partly in the Civil War and partly to "
   "open views from the mansion; the house was restored in 1910, partly gutted by fire in 1939, and its western part gutted "
   "by a second fire in 1979 and restored; remains include part of the square keep, a late 12th or early 13th century gate "
   "with portcullis grooves and medieval doors in place, curtain wall and a tower west of the gate.",
   "Fe’i codwyd ddiwedd y 12fed ganrif neu ddechrau’r 13eg gan deulu de Braose: twmpath bron yn grwn 110 m wrth 100 m, â "
   "chlostir crwn a gorthwr carreg ar ei ben; yn 1216 llosgodd y Brenin John y dref a’r castell; fe’i dinistriwyd sawl gwaith "
   "yn y 13eg ganrif a’i ailgodi gan Harri III; yn eiddo i Dŷ Lancaster 1380–1421, a’i trwsiodd yn 1416; cofnodwyd yn 1403 y "
   "gellid ei amddiffyn rhag y Cymry; yna yn eiddo i Ieirll Stafford a Dugiaid Buckingham, a’r olaf ohonynt yn ailwampio’r "
   "gorthwr ddiwedd y 15fed ganrif neu ddechrau’r 16eg; yn y 1660au dymchwelwyd llawer o’r llety canoloesol er mwyn plasty "
   "newydd gan James Boyle o Henffordd; tynnwyd y llenfur i lawr yn raddol, yn rhannol yn y Rhyfel Cartref ac yn rhannol i "
   "agor golygfeydd o’r plasty; adferwyd y tŷ yn 1910, a llosgwyd rhan ohono yn 1939, a’i ran orllewinol mewn ail dân yn 1979 "
   "cyn ei adfer; mae’r olion yn cynnwys rhan o’r gorthwr sgwâr, porth o ddiwedd y 12fed neu ddechrau’r 13eg ganrif â rhigolau "
   "porthcwlis a drysau canoloesol yn eu lle, llenfur a thŵr i’r gorllewin o’r porth.",
   _SAM + "1734")
_s("cb14-hct-medieval", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "Medieval Roots", *_HCTB,
   "Local tradition says Hay Castle was built in a day by Matilda, who hurled a stone across the Wye when she had finished; "
   "the Norman keep is thought to date from her family’s time in the late 12th century, when she was married to William de "
   "Braose; from the top of the tower half a dozen castle sites can be seen; in the cellar of the keep an early arched gateway "
   "earlier than the 13th-century gateway beside the keep has been revealed; in 2017 archaeologists found a stone trebuchet "
   "ball, probably fired at the castle in the 13th century, now on the first floor of the tower; one leaf of the old gates "
   "dates from about 1340 and the other is about 350 years old.",
   "Dywed traddodiad lleol i Gastell y Gelli gael ei godi mewn diwrnod gan Matilda, a daflodd garreg dros Wy pan orffennodd; "
   "credir bod y gorthwr Normanaidd yn perthyn i gyfnod ei theulu ddiwedd y 12fed ganrif, pan oedd yn wraig i William de "
   "Braose; o ben y tŵr gellir gweld hanner dwsin o safleoedd cestyll; yn seler y gorthwr datgelwyd porth bwaog cynnar sy’n "
   "hŷn na phorth y 13eg ganrif wrth ochr y gorthwr; yn 2017 cafodd archaeolegwyr belen garreg trebuchet, a daflwyd at y "
   "castell yn y 13eg ganrif yn ôl pob tebyg, ac mae bellach ar lawr cyntaf y tŵr; mae un ddôr o’r hen gatiau’n dyddio o tua "
   "1340 a’r llall tua 350 oed.",
   _HCT + "medieval-roots.aspx")
_s("cb14-hct-jacobean", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "Jacobean House", *_HCTB,
   "Relative peace after the Act of Union in the 16th century turned the site into a more domestic setting; there was "
   "probably first a small Tudor house against the keep, later taken into the larger Jacobean mansion; analysis of the roof "
   "timbers shows the mansion was built in about 1640, and it is associated with the family of Howel Gwynne; it has Dutch "
   "gables and tall brick chimneys, and takes in older walls and fireplaces of the Norman buildings.",
   "Trodd heddwch cymharol wedi’r Ddeddf Uno yn yr 16eg ganrif y safle’n lle mwy cartrefol; mae’n debyg mai tŷ Tuduraidd "
   "bach yn erbyn y gorthwr a fu gyntaf, a gymerwyd wedyn i mewn i’r plasty Iagobeaidd mwy; dengys dadansoddiad o goed y to i’r "
   "plasty gael ei godi tua 1640, ac mae’n gysylltiedig â theulu Howel Gwynne; mae ganddo dalcenni Iseldiraidd a simneiau "
   "brics uchel, ac mae’n cynnwys muriau a lleoedd tân hŷn o’r adeiladau Normanaidd.",
   _HCT + "jacobean-house.aspx")
_s("cb14-hct-vicars", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "Victorian Vicars", *_HCTB,
   "In the 19th century Joseph Bailey, Lord Glanusk, added a carriage drive and the coach house; in 1845 his cousin William "
   "Latham Bevan, vicar of Hay, came to live at the castle with his family, there being no vicarage; the Bevans were friends "
   "of Francis Kilvert, who wrote in his diary in the 1870s of visits and tea on the lawns; in 1895 a party in the grounds, "
   "recorded in photographs, marked William’s golden jubilee as vicar; a Country Life article of 1914 shows the renovations "
   "made for the Dowager Lady Glanusk.",
   "Yn y 19eg ganrif ychwanegodd Joseph Bailey, yr Arglwydd Glanusk, rodfa gerbydau a’r cerbyty; yn 1845 daeth ei gefnder "
   "William Latham Bevan, ficer y Gelli, i fyw yn y castell gyda’i deulu, gan nad oedd ficerdy; roedd y Bevaniaid yn gyfeillion "
   "i Francis Kilvert, a ysgrifennodd yn ei ddyddiadur yn y 1870au am ymweld a chael te ar y lawntiau; yn 1895 cadwyd jiwbilî "
   "aur William yn ficer â pharti yn y tiroedd, a dynnwyd mewn ffotograffau; dengys erthygl yn Country Life yn 1914 y gwaith "
   "adnewyddu a wnaed i’r Arglwyddes Glanusk weddw.",
   _HCT + "victorian-vicars.aspx")
_s("cb14-hct-glanusk", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "Lady Glanusk", *_HCTB,
   "When William Latham Bevan became Archdeacon of Brecon the family moved out and the house was redesigned by the architect "
   "W. D. Caröe, the entrance hall opened up and panelled walls replaced by a line of mock-Jacobean pillars; the Dowager Lady "
   "Glanusk moved back in; in about 1928 she took on Bramwell Bradley, about 13, as a house servant, whose memoir written in "
   "his eighties describes life in the castle; he worked for her until her death in 1938, when the castle was emptied of "
   "furniture and left to let.",
   "Pan wnaed William Latham Bevan yn Archddiacon Aberhonddu symudodd y teulu allan ac ailgynlluniwyd y tŷ gan y pensaer W. D. "
   "Caröe, gan agor y neuadd fynediad a rhoi rhes o bileri ffug-Iagobeaidd yn lle’r muriau panelog; symudodd yr Arglwyddes "
   "Glanusk weddw yn ôl yno; tua 1928 cyflogodd Bramwell Bradley, tua 13 oed, yn was tŷ, a’i atgofion a ysgrifennodd yn ei "
   "wythdegau’n disgrifio bywyd yn y castell; bu’n gweithio iddi hyd ei marw yn 1938, pan wacawyd y castell o’i ddodrefn a’i "
   "adael i’w osod.",
   _HCT + "lady-glanusk.aspx")
_s("cb14-hct-king", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "The King of Hay", *_HCTB,
   "In 1939, when let to the Guinness family, a major fire destroyed the eastern section, leaving half the building roofless; "
   "empty through the Second World War, it was bought by Edward Vernon Tuson, who collected castles and had married into the "
   "Studt fairground family; in the 1960s Richard Booth bought it and made Hay the world’s first Book Town, shipping books in "
   "bulk from the United States to the castle, the hub of the bookshops he encouraged; in 1977 he declared Hay an independent "
   "kingdom with himself as king and his horse Goldie prime minister, which made the national press; at the end of 1977 a "
   "fire destroyed many original features and brought the roof down, and the building was a building site through much of "
   "the 1980s; by 2000 the roof was replaced and Booth had a bookshop on the ground floor.",
   "Yn 1939, pan oedd ar osod i deulu Guinness, dinistriodd tân mawr y rhan ddwyreiniol, gan adael hanner yr adeilad heb do; "
   "yn wag trwy’r Ail Ryfel Byd, fe’i prynwyd gan Edward Vernon Tuson, a gasglai gestyll ac a briododd i deulu ffair Studt; yn "
   "y 1960au prynodd Richard Booth ef a gwneud y Gelli’n Dref Lyfrau gyntaf y byd, gan gludo llyfrau wrth y llwyth o’r Unol "
   "Daleithiau i’r castell, canolfan y siopau llyfrau a anogodd; yn 1977 cyhoeddodd y Gelli’n deyrnas annibynnol ac ef ei hun "
   "yn frenin a’i geffyl Goldie’n brif weinidog, a aeth i’r papurau cenedlaethol; ddiwedd 1977 dinistriodd tân lawer o’r "
   "nodweddion gwreiddiol a dod â’r to i lawr, a bu’r adeilad yn safle adeiladu trwy lawer o’r 1980au; erbyn 2000 roedd to "
   "newydd a siop lyfrau gan Booth ar y llawr isaf.",
   _HCT + "the-king-of-hay.aspx")
_s("cb14-hct-restoration", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "Restoration", *_HCTB,
   "By 2000 the keep was unstable and unsafe, the archway impassable and the east wing of the mansion roofless with its walls "
   "collapsing; Richard Booth put the castle up for sale in 2011 and Hay Castle Trust was formed to keep it as a public "
   "building; in 2016 it received a National Lottery Heritage Fund grant; designs by MICA; in July 2018 the builders John "
   "Weavers began four years of work, delayed by Covid; the castle opened to the public on 26 May 2022, the first day of the "
   "Hay Festival, with Shakespeare’s Globe performing Julius Caesar on the lawns.",
   "Erbyn 2000 roedd y gorthwr yn ansefydlog ac yn beryglus, y bwa’n amhosibl mynd trwyddo ac adain ddwyreiniol y plasty heb "
   "do a’i muriau’n syrthio; rhoddodd Richard Booth y castell ar werth yn 2011 a ffurfiwyd Ymddiriedolaeth Castell y Gelli i’w "
   "gadw’n adeilad cyhoeddus; yn 2016 cafodd grant gan Gronfa Dreftadaeth y Loteri Genedlaethol; cynlluniau gan MICA; yng "
   "Ngorffennaf 2018 dechreuodd yr adeiladwyr John Weavers bedair blynedd o waith, a Covid yn ei arafu; agorodd y castell i’r "
   "cyhoedd ar 26 Mai 2022, diwrnod cyntaf Gŵyl y Gelli, gyda Globe Shakespeare yn perfformio Julius Caesar ar y lawntiau.",
   _HCT + "restoration.aspx")
_s("cb14-hct-home", "Hay Castle Trust", "Ymddiriedolaeth Castell y Gelli", "Hay Castle Trust: home page", *_HCTB,
   "Hay Castle is open from 10am to 4pm, seven days a week, and is home of the world’s first Honesty Bookshop.",
   "Mae Castell y Gelli ar agor o 10am hyd 4pm, saith diwrnod yr wythnos, ac yno mae Siop Lyfrau Gonestrwydd gyntaf y byd.",
   _HCT)

# ---------- Margam ----------
_s("cb14-lewis-margam", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Margam", *_LEWIS,
   "Margam was at a very early date a bishopric of five successions, later merged in Llandaff, ascribed by some writers to "
   "Morgan, son of King Arthur, said to have lived here; its old name was Pen-dâr, ‘the oak summit’, from the oak wood on the "
   "mountain; the present name is thought to come from Morgan, son of Caradog ab Iestyn, a great benefactor of the abbey if not "
   "its founder (so Humphrey Llwyd, who saw ‘Morgan ap Caradoc’s original charter, with nine witnesses, all very antique "
   "British names’); the Annals of Margam and Dugdale date the foundation to 1147 under Robert, Earl of Gloucester; Caradog ab "
   "Iestyn, lord of Afan, endowed it, confirmed by Morgan and his brothers Cadwallon and Maredudd, and their descendants down "
   "to Thomas de Avene’s charter of 1349 were benefactors; King John exempted the abbey from a levy for the hospitality he had "
   "there on his way to Ireland; by Leland it had the privilege of sanctuary; many original charters are among the Harleian "
   "MSS., the earliest a bull of Pope Urban III of 1186; revenue at the Dissolution £188 14s.; Sir Rice Mansel bought the site and about 1552 built a "
   "mansion partly on the abbey site, of local stone with Sutton-stone quoins from the abbey ruins, the family seat until the "
   "male line ended in 1750, a long plain front, taken down about 1782; the chapter house, twelve-sided outside and a circle "
   "49 feet across inside, had a vault on one clustered column with twenty-four ribs, which fell in 1799; a noble mansion in "
   "the style of Henry VIII’s reign has lately been built for C. R. M. Talbot, MP, FRS, lord-lieutenant, with two façades "
   "broken by bays, and a tower; tradition says the orange trees were a Dutch merchant’s gift to Queen Mary wrecked on this "
   "coast, and a house 150 feet long was built for them; in 1787 Mr Talbot built a greenhouse 327 feet long with a Palladian "
   "front, and in 1800 a conservatory; about 110 trees, many 18 feet high, with lemon, citron, pomegranate and shaddock, and a "
   "bay tree over sixty feet high thought the largest in Britain; ironworks, the Taibach copper works of the English Copper "
   "Company, where in 1800 the first steam engine for copper-making in Wales was set up, and tin works; the church was rebuilt "
   "chiefly in 1809 by the late Mr Talbot on the site of the abbey nave, keeping the west front; Mansel monuments with "
   "recumbent effigies, the men in armour and the ladies in the dress of their times, with their children kneeling round; "
   "widening the north aisle uncovered a Latin inscription to an abbot and the mutilated effigy of a crusader in chain armour, "
   "placed at the chapter-house entrance; a Latin verse on a pillar remembers a favourite huntsman; the new mansion is built ‘on "
   "a scale suited to the rank and fortune’ of the family, its interior ‘superbly furnished’; a building like a semilunar "
   "battery on the mountain top commands the wooded hollow, Swansea Bay and the hills of Somerset and Devon.",
   "Roedd Margam yn gynnar iawn yn esgobaeth o bum olyniaeth, a unwyd wedyn â Llandaf, a briodolir gan rai i Forgan, mab y "
   "Brenin Arthur, y dywedir iddo fyw yma; ei hen enw oedd Pen-dâr, o’r goedwig dderw ar y mynydd; credir bod yr enw presennol "
   "yn dod o Forgan, mab Caradog ab Iestyn, cymwynaswr mawr i’r abaty os nad ei sylfaenydd (felly Humphrey Llwyd, a welodd "
   "‘siarter wreiddiol Morgan ap Caradog, gyda naw tyst, i gyd ag enwau Brythonig hynafol iawn’); dyddia Annalau Margam a "
   "Dugdale y sefydlu i 1147 dan Robert, Iarll Caerloyw; gwaddolodd Caradog ab Iestyn, arglwydd Afan, ef, a chadarnhaodd "
   "Morgan a’i frodyr Cadwallon a Maredudd hynny, a bu eu disgynyddion hyd at siarter Thomas de Avene yn 1349 yn gymwynaswyr; "
   "rhyddhaodd y Brenin John yr abaty o dreth am y croeso a gafodd yno ar ei ffordd i Iwerddon; yn ôl Leland roedd ganddo hawl noddfa; mae llawer o’i siarteri gwreiddiol ymhlith llawysgrifau Harley, a’r cynharaf yn fwl gan y Pab Urban III o 1186; incwm adeg y Diddymu £188 14s.; "
   "prynodd Syr Rhys Mansel y safle a thua 1552 cododd blasty’n rhannol ar safle’r abaty, o garreg leol â chonglfeini carreg "
   "Sutton o adfeilion yr abaty, sedd y teulu hyd ddiwedd y llinach wrywaidd yn 1750, ffrynt hir plaen, a dynnwyd i lawr tua "
   "1782; roedd gan y cabidyldy, deuddeg ochr y tu allan a chylch 49 troedfedd ar draws y tu mewn, gromen ar un golofn "
   "glystyrog â phedair asen ar hugain, a syrthiodd yn 1799; codwyd yn ddiweddar blasty urddasol yn null teyrnasiad Harri VIII "
   "i C. R. M. Talbot, AS, FRS, arglwydd raglaw, â dau wyneb a baeau ynddynt, a thŵr; yn ôl traddodiad rhodd masnachwr o’r "
   "Iseldiroedd i’r Frenhines Mari oedd y coed oren, a ddrylliwyd ar y glannau hyn, a chodwyd tŷ 150 troedfedd o hyd iddynt; "
   "yn 1787 cododd Mr Talbot dŷ gwydr 327 troedfedd o hyd â ffrynt Palladaidd, ac yn 1800 heulfan; tua 110 o goed, llawer yn 18 "
   "troedfedd o uchder, gyda lemon, sitron, pomgranad a shaddock, a choeden lawryf dros drigain troedfedd o uchder, y fwyaf ym "
   "Mhrydain yn ôl y gred; gweithfeydd haearn, gwaith copr Tai-bach y English Copper Company, lle gosodwyd yn 1800 yr injan "
   "stêm gyntaf yng Nghymru at wneud copr, a gweithfeydd tun; ailgodwyd yr eglwys yn bennaf yn 1809 gan y diweddar Mr Talbot ar "
   "safle corff eglwys yr abaty, gan gadw’r ffrynt gorllewinol; cofebau’r Manseliaid â delwau gorwedd, y dynion mewn arfwisg "
   "a’r gwragedd yng ngwisg eu hoes, a’u plant yn penlinio o’u hamgylch; "
   "wrth ledu’r ystlys ogleddol cafwyd arysgrif Ladin i abad a delw friwedig croesgadwr mewn arfwisg gadwynog, a osodwyd wrth "
   "fynedfa’r cabidyldy; mae pennill Lladin ar biler yn cofio hoff heliwr; codwyd y plasty newydd ‘ar raddfa a weddai i safle a "
   "chyfoeth’ y teulu, a’i du mewn ‘wedi’i ddodrefnu’n odidog’; mae adeilad fel magnelfa hanner lleuad ar ben y mynydd yn "
   "gwylio’r pant coediog, Bae Abertawe a bryniau Gwlad yr Haf a Dyfnaint.",
   _BHO + "pp186-196")
_s("cb14-lewis-aberavon", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Aberavon", *_LEWIS,
   "After a great flood laid waste Aberavon, the poorer people were relieved from want by the ‘bountiful humanity’ of Thomas "
   "Mansel Talbot; from 1836 the Avon was turned into a new channel about a mile long to make a harbour with docks; ‘the port "
   "is often called Port-Talbot, after the Talbot family, of Margam’.",
   "Wedi i lifogydd mawr ddifrodi Aberafan, achubwyd y tlodion rhag eisiau gan ‘ddyngarwch hael’ Thomas Mansel Talbot; o 1836 "
   "trowyd afon Afan i sianel newydd tua milltir o hyd i wneud harbwr a dociau; ‘gelwir y porthladd yn aml yn Port-Talbot, ar "
   "ôl teulu Talbot, Margam’.",
   _BHO + "pp1-12")
_s("cb14-cadw-margam", "Cadw, listed building 14170", "Cadw, adeilad rhestredig 14170",
   "Margam Castle: Listed Building Full Report (14170, Grade I)", *_CADW,
   "Designed by Thomas Hopper (1776–1856), County Surveyor of Essex, patronised by the Prince Regent at Carlton House, whose "
   "Welsh work includes Penrhyn Castle and Llanover Court, for Christopher Rice Mansel Talbot (1803–90); the state staircase at "
   "Windsor may have inspired the stairhall; plans 1827–9, built 1830–35 for £50,000 in sandstone from Pyle quarry; Edward "
   "Haycock of Shrewsbury (1790–1870) supervised and worked on interiors and service buildings; Talbot borrowed from Lacock "
   "Abbey and took the octagonal tower from his mother’s ancestral home at Melbury, Dorset; Emily Charlotte (1840–1918) "
   "inherited in 1890 and in 1892 made the main courtyard a billiard room panelled in Jacobean style; next was her nephew "
   "Andrew Mansel Talbot Fletcher of Saltoun Hall, Scotland; against his wishes the trustees sold the estate in 1941–2, the "
   "contents auctioned at Christie’s; the buyer David Evans-Bevan, brewery and colliery owner of Neath, found the castle too "
   "large and lived at Twyn yr Hydd; becoming ruinous, it was sold to Glamorgan County Council in 1973 for £400,000; after a "
   "disastrous fire in 1977 it was left a shell and its panelling and plasterwork lost; restoration gave new roofs, upper "
   "floors and sash windows, the hall and stairhall ceilings were repaired and the octagonal tower restored; a Tudor Gothic "
   "mansion of 2 storeys and attics in ashlar, gabled bays round a courtyard and an octagonal tower, turrets, crenellated "
   "parapets, bay and oriel windows and chimney shafts in groups of up to 6; north entrance doorway with Mansel and Talbot "
   "emblems under a lion shield; west garden front over the broadwalk to the orangery and abbey, south front over the deer "
   "park; entrance hall with Quarella stone fireplace, black and white marble floor from the Mansel arms, vaulted ceiling "
   "lettered CRMT; imperial stair of pale grey stone under full-height Tudor arches to an octagonal gallery and lierne-vaulted "
   "ceiling with pendants; library, drawing room, dining room, morning room, study and a strong room for plate; kitchen with a "
   "great east bay window; listed Grade I, the prospect of the house above the orangery and monastic remains ‘unique in "
   "Wales’.",
   "Cynlluniwyd gan Thomas Hopper (1776–1856), Syrfëwr Sir Essex, a noddwyd gan y Tywysog Rhaglaw yn Carlton House, ac sydd â "
   "Chastell Penrhyn a Llys Llanofer ymhlith ei waith yng Nghymru, i Christopher Rice Mansel Talbot (1803–90); gall mai grisiau "
   "gwladol Windsor a ysbrydolodd neuadd y grisiau; cynlluniau 1827–9, codi 1830–35 am £50,000 mewn tywodfaen o chwarel y Pîl; "
   "Edward Haycock o’r Amwythig (1790–1870) a oruchwyliodd ac a weithiodd ar y tu mewn a’r adeiladau gwasanaeth; benthycodd "
   "Talbot o Lacock Abbey a chael y tŵr wythonglog o gartref teulu ei fam ym Melbury, Dorset; etifeddodd Emily Charlotte "
   "(1840–1918) yn 1890 ac yn 1892 gwnaeth y prif gwrt yn ystafell biliards â phanelau Iagobeaidd; nesaf oedd ei nai Andrew "
   "Mansel Talbot Fletcher o Saltoun Hall, yr Alban; yn groes i’w ddymuniad gwerthodd yr ymddiriedolwyr yr ystad yn 1941–2, a’r "
   "cynnwys mewn arwerthiant yn Christie’s; cafodd y prynwr David Evans-Bevan, perchennog bragdy a glofeydd o Gastell-nedd, y "
   "castell yn rhy fawr a byw yn Nhwyn yr Hydd; wrth iddo ddadfeilio fe’i gwerthwyd i Gyngor Sir Morgannwg yn 1973 am £400,000; "
   "wedi tân trychinebus yn 1977 gadawyd ef yn gragen a chollwyd ei banelau a’i blastr; rhoddodd yr adfer doeau, lloriau uchaf "
   "a ffenestri codi newydd, trwsiwyd nenfydau’r neuadd a neuadd y grisiau ac adferwyd y tŵr wythonglog; plasty Gothig "
   "Tuduraidd deulawr ag atigau o garreg nadd, baeau talcennog o amgylch cwrt a thŵr wythonglog, tyredau, canllawiau "
   "bylchog, ffenestri bae a ffenestri oriel a simneiau mewn grwpiau o hyd at 6; drws mynediad y gogledd ag arwyddion Mansel a "
   "Talbot dan darian llew; ffrynt gardd y gorllewin uwchben y rhodfa lydan at yr orendy a’r abaty, a ffrynt y de uwchben y parc "
   "ceirw; neuadd fynediad â lle tân carreg Cwarela, llawr marmor du a gwyn o arfau’r Manseliaid, nenfwd cromennog â’r llythrennau "
   "CRMT; grisiau ymerodrol o garreg lwyd olau dan fwâu Tuduraidd uchel at oriel wythonglog a nenfwd lierne â chrogaddurniadau; "
   "llyfrgell, ystafell groeso, ystafell fwyta, ystafell fore, stydi ac ystafell gref i’r llestri arian; cegin â ffenestr fae "
   "fawr i’r dwyrain; rhestredig Gradd I, a’r olwg ar y tŷ uwchben yr orendy a’r olion mynachaidd ‘yn unigryw yng Nghymru’.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=14170&lang=en")
_s("cb14-cadw-margampark", "Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi",
   "Margam Park: Registered Park and Garden Full Report (Grade I)", *_CADW,
   "Margam Castle’s spot was deliberately chosen for its historic associations and picturesque position at the foot of a "
   "wooded hill, with the abbey ruins and the orangery to the west, on the east side of Swansea Bay south-east of Port "
   "Talbot; the park has origins in the Tudor period if not earlier, and Talbot transformed it from 1828; the main drive, "
   "made by C. R. M. Talbot in 1840 from a grand entrance with two lodges, was routed to give glimpses of the castle; Mynydd y "
   "Castell behind the house carries an Iron Age hillfort, and ‘Hen Gastell’, footings of an old stone building on its "
   "craggy south end, has views across the park and the Bristol Channel; West Lodge by Edward Haycock was built in the early "
   "1840s; the Upper Park has always been labelled ‘Deer Park’ by the Ordnance Survey and a herd of deer is still kept; the "
   "first mention of gardens is in 1661; the walled kitchen garden of 5 acres was built in the 1830s on the site of the old "
   "village of Margam, the church road rerouted; along it is the Citrus House of about 1800; the late-1940s garden by Ralph "
   "Hancock at Twyn-yr-hydd is a delightful and well-preserved period piece; "
   "a massive terrace round the south and west fronts has square flowerbeds in the 19th-century pattern, and a broadwalk with "
   "steps leads down to the orangery, chapter house and abbey church; Park House was built in the late 19th century for the head "
   "gardener; north of the house a wooded valley holds a triangular lake, the ruins of the monastic Cryke mill, a stone bath "
   "house of the monks, the Lady’s Seat above the stream, a stepped cascade below a single-arched bridge, and the ruins of Hen "
   "Eglwys, a 15th-century church on a knoll.",
   "Dewiswyd safle Castell Margam yn fwriadol am ei gysylltiadau hanesyddol a’i leoliad hardd wrth droed bryn coediog, gydag "
   "adfeilion yr abaty a’r orendy i’r gorllewin, ar ochr ddwyreiniol Bae Abertawe i’r de-ddwyrain o Port Talbot; mae gwreiddiau’r "
   "parc yn oes y Tuduriaid os nad cynt, a thrawsnewidiodd Talbot ef o 1828; gwnaed y brif rodfa gan C. R. M. Talbot yn 1840 o "
   "fynedfa fawreddog â dau borthdy, a’i llwybr yn rhoi cipolwg ar y castell; mae bryngaer o Oes yr Haearn ar Fynydd y Castell y "
   "tu ôl i’r tŷ, ac mae golygfeydd dros y parc a Môr Hafren o ‘Hen Gastell’, sylfeini hen adeilad carreg ar ei ben deheuol "
   "creigiog; codwyd y Porthdy Gorllewinol gan Edward Haycock yn gynnar yn y 1840au; labelwyd y Parc Uchaf erioed yn ‘Deer "
   "Park’ gan yr Arolwg Ordnans ac mae gyr o geirw yno o hyd; sonnir am erddi gyntaf yn 1661; codwyd yr ardd gegin furiog 5 "
   "erw yn y 1830au ar safle hen bentref Margam, a symud ffordd yr eglwys; ar ei hyd mae’r Tŷ Sitrws o tua 1800; mae gardd "
   "Ralph Hancock o ddiwedd y 1940au yn Nhwyn-yr-hydd yn enghraifft hyfryd a chyflawn o’i chyfnod; "
   "mae teras anferth o amgylch ffryntiau’r de a’r gorllewin â gwelyau blodau sgwâr yn null y 19eg ganrif, ac mae rhodfa lydan "
   "â grisiau’n arwain i lawr at yr orendy, y cabidyldy ac eglwys yr abaty; codwyd Park House ddiwedd y 19eg ganrif i’r prif "
   "arddwr; i’r gogledd o’r tŷ mae cwm coediog â llyn trionglog, adfeilion melin fynachaidd Cryke, baddondy carreg y mynaich, "
   "Sedd yr Arglwyddes uwchben y nant, rhaeadr risiog dan bont un bwa, ac adfeilion Hen Eglwys, eglwys o’r 15fed ganrif ar fryncyn.",
   "https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=239")

# ---------- Morgraig ----------
_s("cb14-cadw-morgraig", "Cadw, scheduled monument GM031", "Cadw, heneb gofrestredig GM031",
   "Castell Morgraig: Scheduled Monument Full Report (GM031)", *_CADW,
   "In the community of Lisvane; a medieval castle on the southern boundary of the Welsh lands of Senghennydd Is Caeach, on a "
   "ridge top overlooking the Cardiff plain; a walled pentagonal enclosure about 40 m across, its angles marked by the "
   "remains of four towers and, on the east, a keep; thought to have been built in the mid 13th century, and may not have "
   "been completed; well preserved, with a strong probability of buried structures and deposits.",
   "Yng nghymuned Llys-faen; castell canoloesol ar ffin ddeheuol tiroedd Cymreig Senghennydd Is Caeach, ar ben crib uwchben "
   "gwastadedd Caerdydd; clostir pumochrog muriog tua 40 m ar draws, a’i gonglau wedi’u nodi gan olion pedwar tŵr ac, ar y "
   "dwyrain, orthwr; credir iddo gael ei godi ganol y 13eg ganrif, ac efallai na orffennwyd ef; mewn cyflwr da, a phob tebyg "
   "bod adeiladwaith ac olion claddedig ynddo.",
   _SAM + "3381")
_s("cb14-lloyd-senghenydd", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 507–8, 713, 752–3", *_LLOYD,
   "The hills of Senghenydd, between the Rhymney and the Taff, were held as a dependent barony of Glamorgan by Ifor ap Meurig, "
   "whose wife Nest was a sister of Rhys ap Gruffydd; short of stature and so ‘Ifor Bach’, but no man excelled him in daring "
   "and resource; in 1158, quarrelling with Earl William over his holding, he took the earl, countess and heir from Cardiff "
   "Castle with ladders and probably allies within, carried them to Senghenydd and made his own terms; by the mid 13th "
   "century Rhys ap Gruffydd was followed in Senghenydd by his son Gruffydd; perhaps for undue favour to Llywelyn, Gruffydd ap "
   "Rhys, last of the ruling house of Senghenydd, was taken prisoner at Cardiff early in 1267 and sent to Kilkenny; early in "
   "1268 Gilbert de Clare began Caerphilly; in September 1268 Llywelyn was allowed to keep Senghenydd north of the Caeach "
   "pending arbitration; in October 1270 war broke out again and Llywelyn destroyed the rising castle at Caerphilly; next "
   "year Gilbert set himself once more to building it.",
   "Daliwyd bryniau Senghennydd, rhwng Rhymni a Thaf, yn farwniaeth ddibynnol ar Forgannwg gan Ifor ap Meurig, a’i wraig Nest "
   "yn chwaer i Rys ap Gruffudd; byr o gorff ac felly ‘Ifor Bach’, ond nid oedd neb yn rhagori arno mewn beiddgarwch a "
   "dyfeisgarwch; yn 1158, wedi ffraeo â’r Iarll William am ei dir, cipiodd yr iarll, yr iarlles a’r etifedd o Gastell Caerdydd "
   "ag ysgolion a chymorth o’r tu mewn yn ôl pob tebyg, a’u dwyn i Senghennydd a gosod ei delerau ei hun; erbyn canol y 13eg "
   "ganrif dilynwyd Rhys ap Gruffudd yn Senghennydd gan ei fab Gruffudd; am ffafrio Llywelyn yn ormodol efallai, daliwyd "
   "Gruffudd ap Rhys, olaf llinach reoli Senghennydd, yng Nghaerdydd ddechrau 1267 a’i anfon i Kilkenny; yn gynnar yn 1268 "
   "dechreuodd Gilbert de Clare Gaerffili; ym Medi 1268 cafodd Llywelyn gadw Senghennydd i’r gogledd o Gaeach hyd nes y "
   "cymodid; yn Hydref 1270 torrodd rhyfel allan eto a dinistriodd Llywelyn y castell oedd yn codi yng Nghaerffili; y "
   "flwyddyn wedyn aeth Gilbert ati unwaith eto i’w godi.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb14-cns-kibur", "Paterson, Early Cardiff", "Paterson, Early Cardiff",
   "D. R. Paterson, ‘Early Cardiff, with some account of its Place-Names’, Transactions, vol. LIV", *_CNS,
   "The ‘fee of Kibbor’ north of Cardiff ran up to the ridge of Craig Llanishen and Craig Kibbor; an early charter’s lands "
   "‘subtus Kybur’ imply that the place that gave the name was on high ground; documents mention a Castell Kibur, and it has "
   "been suggested that this may be Castell Morgraig at the top of Thornhill, ‘but the present stone ruin there is not older "
   "than the thirteenth century’; an earthwork on the point of the Wenallt, the western end of Cefn Onn, may be the place.",
   "Cyrhaeddai ‘ffi Kibbor’ i’r gogledd o Gaerdydd hyd at grib Craig Llanisien a Chraig Cibwr; mae tiroedd ‘subtus Kybur’ "
   "mewn siarter gynnar yn awgrymu bod y lle a roddodd yr enw ar dir uchel; sonia dogfennau am Gastell Kibur, ac awgrymwyd mai "
   "Castell Morgraig ar ben y Ddraenen yw hwnnw, ‘ond nid yw’r adfail carreg presennol yno’n hŷn na’r drydedd ganrif ar ddeg’; "
   "gall mai gwrthglawdd ar drwyn y Wenallt, pen gorllewinol Cefn Onn, yw’r lle.",
   _AO + "reportstransacti52card")
_s("cb14-cns-ward", "Cardiff Naturalists’ Society", "Cymdeithas Naturiaethwyr Caerdydd",
   "Memoir of John Ward, M.A., F.S.A. (1856–1922), and list of the writings of John Stuart Corbett, Transactions, vols. LII–LVI",
   *_CNS,
   "John Ward, curator of the Welsh Museum at Cardiff, wrote up the society’s excavations at the Roman fort of Gellygaer "
   "(1902–3); in 1903 the Cardiff Naturalists’ Society discovered and explored Castell Morgraig on Thornhill, and Ward’s "
   "account, ‘Castell Morgraig: the situation, exploration, and remains’, was published in Transactions vol. XXXVIII (1905); "
   "Corbett wrote ‘The Exploration at Castell Morgraig: Historical data’ in the same volume, pp. 44–58, reprinted at Cardiff in "
   "1906 in Castell Morgraig in the County of Glamorgan, by John Ward, J. W. Rodger and John Stuart Corbett.",
   "Ysgrifennodd John Ward, curadur yr Amgueddfa Gymreig yng Nghaerdydd, hanes cloddio’r gymdeithas yng nghaer Rufeinig "
   "Gelli-gaer (1902–3); yn 1903 darganfu ac archwiliodd Cymdeithas Naturiaethwyr Caerdydd Gastell Morgraig ar y Ddraenen, a "
   "chyhoeddwyd adroddiad Ward, ‘Castell Morgraig: the situation, exploration, and remains’, yn Transactions cyf. XXXVIII "
   "(1905); ysgrifennodd Corbett ‘The Exploration at Castell Morgraig: Historical data’ yn yr un gyfrol, tt. 44–58, a "
   "ailargraffwyd yng Nghaerdydd yn 1906 yn Castell Morgraig in the County of Glamorgan, gan John Ward, J. W. Rodger a John "
   "Stuart Corbett.",
   _AO + "reportstransacti52card")
_s("cb14-lewis-eglwysilan", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Eglwysilan", *_LEWIS,
   "The parish of Eglwysilan, on the road from Cardiff to Merthyr Tydfil, contains three interesting ruins: Caerphilly Castle, "
   "Castell Morgrais and Castell Coch.",
   "Mae plwyf Eglwysilan, ar y ffordd o Gaerdydd i Ferthyr Tudful, yn cynnwys tri adfail diddorol: Castell Caerffili, Castell "
   "Morgrais a Chastell Coch.",
   _BHO + "pp320-328")

# ---------- Morlais ----------
_s("cb14-clark-morlais", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 312–22: Morlais Castle, Glamorgan", *_CLARK,
   "Named from the Morlais brook, which takes in the Dowlais and joins the Taff at Merthyr; on the edge of a limestone "
   "platform, quarried this century for the ironworks, about 470 feet above the Taf Fechan, whose gorge was the boundary of "
   "Brycheiniog and Morgannwg and of Brecknock and Glamorgan; commands the upper Taff and the Merthyr basin; the old trackway "
   "of Heol Adda, the shortest way from Gelligaer and Merthyr to Brecon, passes half a mile north-east; an oval court 140 by "
   "60 yards, an embattled wall with five or six round towers, a moat on the north, east and south; a narrow east gate for "
   "infantry between two small drum towers, and probably a larger gate by a southern causeway; the south keep has a "
   "twelve-sided lower chamber 28 feet across with a central column branching into twelve ribs, limestone ribs and a vault "
   "of light tufa from a spring on the Heol Adda road towards Pontsticill, no windows, a doorway 5 feet wide and 13 high; the "
   "upper floor had fireplaces and a garderobe; the north tower a shell 37 feet across; a rough well 27 feet square and 44 "
   "deep (said once 70); a tank 44 by 24 feet probably for rain-water; an oval limestone oven, kitchen foundations, ranges "
   "probably of barracks, a forge heap; the rock-cut moat about 40 feet broad, 14 deep and 370 yards long, its stone used to "
   "build the castle; about four acres in all; partly excavated by Lady Charlotte Guest in 1833, when a seal reading "
   "‘S. EINON FILI HOWEL GOR’ was found nearby; silver pennies of Edward I and one of a King Alexander of Scotland; walls pulled "
   "down from the top, so probably deserted early, and Stephens thought it never completed; the brothers Buck engraved it; its "
   "plain details point to the close of the 13th century; Gilbert de Clare, who married Joan, the king’s daughter, on 29 April "
   "1290, and Humphrey de Bohun quarrelled over a castle built on the frontier, certainly Morlais; on 25 January 1290 the king "
   "in Parliament ordered both to keep the peace; Gloucester’s men under William de Valers, Richard le Fleming and Stephen de "
   "Cappenore, with his banner displayed, made three forays into Brecknock on 3 February, 5 June and 27 November 1290, taking "
   "1,070 cattle and 50 horses, sheep, goats and pigs unnumbered, wasting the land and killing several people; others burned "
   "the house of ‘Tyraph’ and the church of Penderyn, taking a chalice; the king’s commission met at Brecon in March 1291; the "
   "marcher magnates refused to swear as jurors, their ancestors never having known such an oath except in March affairs; "
   "Hereford’s men in July 1291 seized Gloucester’s plough oxen on the disputed ground, killed some men and lodged the cattle "
   "in Brecon Castle, and in August drove a night raid three leagues back and took more cattle; Hereford’s leaders included "
   "Howell Vaughan and Howell ap Trahern, and his captains were men of the country; the case was heard at Abergavenny about "
   "Michaelmas 1291; on 17 January 1292 at Westminster both earls were imprisoned and their Welsh franchises forfeited for "
   "life; Gloucester paid 10,000 marks and Hereford 1,000; Gloucester died at Monmouth in 1295; ‘one of the most important "
   "transactions in the history of the Welsh marches’, pressed by Edward to break the great, ill-defined power of the Lords "
   "Marchers; Leland: ‘This castelle is in ruin and longith to the king’; a winding stair to the keep’s upper room and battlements "
   "seems to have ended below on a sort of drawbridge across the stairs to the crypt; the north tower was a shell 37 feet across "
   "with a timber floor; De Clare was the elder and had had the wardship of De Bohun, whose wife was of kin to the queen; "
   "Gloucester pleaded lack of time to warn his retainers, the king’s seizin of his lands at the second foray, and a new "
   "enfeoffment before the third, all overruled; the retainers were let off lightly with fines, not having been warned by "
   "their lords; nothing more is heard of the contested boundary, and near Morlais the county boundary leaves the Taf Fechan "
   "across the mountain and was disputed between the manorial lords until twenty years before; the lowlands were guarded by "
   "Cardiff, Llantrissant and Kenfig and lesser castles, and Morlais, at the head of the valleys, was built to cut off "
   "raiders from the hills on their retreat.",
   "Fe’i henwir o nant Morlais, sy’n derbyn y Dowlais ac yn ymuno â Thaf ym Merthyr; ar ymyl llwyfan calchfaen, a chwarelwyd "
   "y ganrif hon i’r gweithfeydd haearn, tua 470 troedfedd uwchben Taf Fechan, a’i cheunant yn ffin rhwng Brycheiniog a "
   "Morgannwg ac rhwng siroedd Brycheiniog a Morgannwg; mae’n gwylio Taf uchaf a basn Merthyr; mae hen lwybr Heol Adda, y "
   "ffordd fyrraf o Gelli-gaer a Merthyr i Aberhonddu, yn mynd heibio hanner milltir i’r gogledd-ddwyrain; cwrt hirgrwn 140 wrth "
   "60 llath, mur bylchog â phump neu chwech o dyrau crwn, ffos ar y gogledd, y dwyrain a’r de; porth dwyreiniol cul i wŷr "
   "traed rhwng dau dŵr drwm bach, a phorth mwy wrth sarn ddeheuol yn ôl pob tebyg; mae gan y gorthwr deheuol siambr isaf "
   "ddeuddeg ochr 28 troedfedd ar draws a cholofn ganol yn canghennu’n ddeuddeg asen, asennau calchfaen a chromen o dwffa "
   "ysgafn o ffynnon ar ffordd Heol Adda tua Phontsticill, heb ffenestri, a drws 5 troedfedd o led a 13 o uchder; roedd lleoedd "
   "tân a geudy ar y llawr uchaf; y tŵr gogleddol yn gragen 37 troedfedd ar draws; ffynnon arw 27 troedfedd sgwâr a 44 o "
   "ddyfnder (70 unwaith, meddid); tanc 44 wrth 24 troedfedd at ddŵr glaw yn ôl pob tebyg; popty hirgrwn o galchfaen, sylfeini "
   "cegin, rhesi o farics yn ôl pob tebyg, tomen gefail; y ffos wedi’i naddu o’r graig tua 40 troedfedd o led, 14 o ddyfnder a "
   "370 llath o hyd, a’i cherrig yn adeiladu’r castell; tua phedair erw i gyd; cloddiwyd yn rhannol gan yr Arglwyddes Charlotte "
   "Guest yn 1833, pan gafwyd sêl gerllaw yn darllen ‘S. EINON FILI HOWEL GOR’; ceiniogau arian Edward I ac un o eiddo un o "
   "frenhinoedd yr Alban o’r enw Alexander; tynnwyd y muriau i lawr o’r brig, felly fe’i gadawyd yn gynnar, a chredai Stephens "
   "na orffennwyd ef erioed; ysgythrodd y brodyr Buck ef; mae ei fanylion plaen yn awgrymu diwedd y 13eg ganrif; ffraeodd "
   "Gilbert de Clare, a briododd Joan, merch y brenin, ar 29 Ebrill 1290, a Humphrey de Bohun am gastell a godwyd ar y ffin, "
   "Morlais yn sicr; ar 25 Ionawr 1290 gorchmynnodd y brenin yn y Senedd i’r ddau gadw’r heddwch; gwnaeth gwŷr Caerloyw dan "
   "William de Valers, Richard le Fleming a Stephen de Cappenore, a’i faner ar led, dri chyrch i Frycheiniog ar 3 Chwefror, 5 "
   "Mehefin a 27 Tachwedd 1290, gan gymryd 1,070 o wartheg a 50 o geffylau, defaid, geifr a moch dirifedi, difrodi’r tir a lladd "
   "sawl un; llosgodd eraill dŷ ‘Tyraph’ ac eglwys Penderyn, gan gymryd caregl; cyfarfu comisiwn y brenin yn Aberhonddu ym "
   "Mawrth 1291; gwrthododd mawrion y Mers dyngu’n rheithwyr, gan na wyddai eu hynafiaid am y fath lw ond ym materion y Mers; "
   "yng Ngorffennaf 1291 cipiodd gwŷr Henffordd ychen aradr Caerloyw ar y tir dadleuol, lladd rhai dynion a chadw’r gwartheg "
   "yng Nghastell Aberhonddu, ac yn Awst gyrasant gyrch nos dair lîg yn ôl a chymryd rhagor o wartheg; ymhlith arweinwyr "
   "Henffordd roedd Hywel Fychan a Hywel ap Trahaearn, a gwŷr y wlad oedd ei gapteiniaid; clywyd yr achos yn y Fenni tua Gŵyl "
   "Fihangel 1291; ar 17 Ionawr 1292 yn San Steffan carcharwyd y ddau iarll a fforffedu eu breiniau Cymreig am oes; talodd "
   "Caerloyw 10,000 o farciau a Henffordd 1,000; bu farw Caerloyw ym Mynwy yn 1295; ‘un o’r digwyddiadau pwysicaf yn hanes y "
   "Mers’, a wthiwyd gan Edward i dorri grym mawr, amhendant arglwyddi’r Mers; Leland: ‘This castelle is in ruin and longith to "
   "the king’; mae’n ymddangos bod grisiau tro at ystafell uchaf y gorthwr a’r murfylchau’n gorffen islaw ar fath o "
   "bont godi dros y grisiau i’r crypt; cragen 37 troedfedd ar draws â llawr pren oedd y tŵr gogleddol; De Clare oedd yr hynaf "
   "a bu’n warcheidwad i De Bohun, a gwraig hwnnw’n perthyn i’r frenhines; pleidiodd Caerloyw ddiffyg amser i rybuddio’i wŷr, "
   "meddiant y brenin o’i diroedd adeg yr ail gyrch, a rhodd newydd o’r tiroedd cyn y trydydd, a gwrthodwyd y cyfan; "
   "gollyngwyd y deiliaid yn ysgafn â dirwyon, am na rybuddiwyd hwy gan eu harglwyddi; ni chlywir dim mwy am y ffin ddadleuol, "
   "a ger Morlais mae ffin y sir yn gadael Taf Fechan ar draws y mynydd a bu’n destun dadl rhwng arglwyddi’r maenorau hyd ugain "
   "mlynedd ynghynt; gwarchodid yr iseldir gan Gaerdydd, Llantrisant a Chynffig a chestyll llai, a chodwyd Morlais, ym mhen y "
   "cymoedd, i dorri ymaith ysbeilwyr o’r bryniau wrth iddynt gilio.",
   _AO + "mediaevalmilitar02clar")
_s("cb14-clark-lom", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 134–5, 144: the castles of Earl Gilbert, and the quarrel over Morlais", *_CLOM,
   "Besides Caerphilly, Earl Gilbert built Castell Coch to guard the lowest pass of the Taff, and a few years later, on high "
   "ground near one head of the river and the old road from Newport to Brecon, Morlais, ‘a castle small in area but strong, "
   "and guarded by a ditch quarried with immense labour out of the limestone rock’; the chain was completed by a round tower "
   "at Whitchurch; the site of Morlais had been wrested from Llywelyn ap Gruffudd, representative of Ifor Bach and ancestor "
   "of the Lewises of the Van; on 26 June 1289 Hereford complained that Gloucester had built a castle on his territory and "
   "collected an armed force; Gloucester said it was within his border, Hereford beyond it; the king ordered both to wait "
   "for his decision; they disobeyed, and in January 1290 the matter came before Parliament.",
   "Yn ogystal â Chaerffili, cododd yr Iarll Gilbert Gastell Coch i warchod bwlch isaf Taf, ac ychydig flynyddoedd wedyn, ar dir "
   "uchel ger un o flaenau’r afon a’r hen ffordd o Gasnewydd i Aberhonddu, Forlais, ‘castell bach ei arwynebedd ond cryf, a "
   "warchodid gan ffos a gloddiwyd â llafur aruthrol o’r graig galchfaen’; cwblhawyd y gadwyn gan dŵr crwn yn yr Eglwys Newydd; "
   "roedd safle Morlais wedi’i gipio oddi ar Lywelyn ap Gruffudd, cynrychiolydd Ifor Bach a chyndad teulu Lewis y Fan; ar 26 "
   "Mehefin 1289 cwynodd Henffordd fod Caerloyw wedi codi castell ar ei dir a chasglu llu arfog; dywedai Caerloyw ei fod o fewn "
   "ei ffin, Henffordd y tu hwnt iddi; gorchmynnodd y brenin i’r ddau aros am ei ddyfarniad; anufuddhasant, ac yn Ionawr 1290 "
   "daeth y mater gerbron y Senedd.",
   _AO + "landofmorganbein00clarrich")
_s("cb14-clark-lom1295", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 145–6: Edward I in Glamorgan, 1295", *_CLOM,
   "In June 1295 Edward I was at Cardigan on the 2nd and 3rd and at Dryslwyn on the 6th, and marched to Merthyr in Morgannwg between the 12th and 15th, ‘whence, no doubt, he "
   "visited Morlais’, then returned north by Brecon (16 June) and Builth; the continuator of Florence wrote: ‘Rex penetravit "
   "totam Walliam juxta castrum de Morlais. Omnes Wallenses de dominio comitis Gloucestriae rex suscepit ad pacem suam, contra "
   "voluntatem dicti Comitis. Et rex dedit eis custodem, videlicet, Dominum Walterum Hacklut’; the earl died at Monmouth on "
   "7 December 1295, aged fifty-two.",
   "Ym Mehefin 1295 roedd Edward I yn Aberteifi ar yr 2il a’r 3ydd ac yn Nryslwyn ar y 6ed, a theithiodd i Ferthyr ym Morgannwg rhwng y 12fed a’r 15fed, ‘ac oddi yno, heb os, "
   "ymwelodd â Morlais’, yna dychwelodd tua’r gogledd trwy Aberhonddu (16 Mehefin) a Llanfair-ym-Muallt; ysgrifennodd parhäwr "
   "Florence: ‘Rex penetravit totam Walliam juxta castrum de Morlais. Omnes Wallenses de dominio comitis Gloucestriae rex "
   "suscepit ad pacem suam, contra voluntatem dicti Comitis. Et rex dedit eis custodem, videlicet, Dominum Walterum Hacklut’; "
   "bu farw’r iarll ym Mynwy ar 7 Rhagfyr 1295, yn ddeuddeg a deugain oed.",
   _AO + "landofmorganbein00clarrich")
_s("cb14-cadw-morlais", "Cadw, scheduled monument GM028", "Cadw, heneb gofrestredig GM028",
   "Morlais Castle: Scheduled Monument Full Report (GM028)", *_CADW,
   "At the northern border of Senghennydd Uwch Caeach on a high limestone ridge; begun in 1288 on land newly annexed by "
   "Gilbert de Clare, lord of Glamorgan, to control the territory, a position seen as provocative by Humphrey de Bohun, lord "
   "of Brecon; the result in 1290 was warfare, ended by Edward I imprisoning both in the Tower of London; in 1294 the castle "
   "was captured in the Welsh rising of Madog ap Llywelyn, and may have been abandoned soon after; now almost completely "
   "collapsed: a curtain-walled enclosure about 130 m by 60 m within a rock-cut ditch and counterscarp bank; towers at the "
   "angles, one on the west, three on the east and one each at north and south, the latter two about 20 m across; the "
   "basement of the south tower is intact, with a central pillar and twelve vaulting ribs, now capped in concrete; an inner "
   "ward at the north with traces of buildings that might include a hall and chapel, an outer ward with a great rock-cut "
   "water cistern; a further court beyond the ditch on the south protected by earthworks.",
   "Ar ffin ogleddol Senghennydd Uwch Caeach ar grib galchfaen uchel; dechreuwyd yn 1288 ar dir a feddiannwyd o’r newydd gan "
   "Gilbert de Clare, arglwydd Morgannwg, i reoli’r diriogaeth, safle a welai Humphrey de Bohun, arglwydd Brycheiniog, yn "
   "bryfoclyd; y canlyniad yn 1290 oedd rhyfel, a ddaeth i ben pan garcharodd Edward I y ddau yn Nhŵr Llundain; yn 1294 "
   "cipiwyd y castell yng ngwrthryfel Cymreig Madog ap Llywelyn, ac efallai iddo gael ei adael yn fuan wedyn; mae bron wedi "
   "dymchwel yn llwyr bellach: clostir llenfur tua 130 m wrth 60 m o fewn ffos wedi’i naddu o’r graig a chlawdd allanol; tyrau "
   "ar y conglau, un ar y gorllewin, tri ar y dwyrain ac un yr un yn y gogledd a’r de, y ddau olaf tua 20 m ar draws; mae llawr "
   "isaf y tŵr deheuol yn gyfan, â philer canol a deuddeg asen gromen, a choncrit drosto bellach; ward fewnol yn y gogledd ag "
   "olion adeiladau a allai gynnwys neuadd a chapel, a ward allanol â chronfa ddŵr fawr wedi’i naddu o’r graig; cwrt arall y "
   "tu hwnt i’r ffos ar y de wedi’i warchod gan gloddiau.",
   _SAM + "636")
_s("cb14-lewis-merthyr", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Merthyr Tydfil", *_LEWIS,
   "Morlais Castle was built by Gilbert, lord of Glamorgan, to protect his estates against the tenants of the lord of "
   "Brecknock; the ill-defined bounds bred perpetual feuds, which the castle made more bitter; in Henry I’s reign the "
   "fortress is said to have been held by Ifor Bach, lord of Upper Senghennydd, who from here is supposed to have taken Robert, "
   "Earl of Gloucester, from Cardiff Castle and made him keep the ancient customs and the laws of Hywel Dda; the fortress was "
   "demolished by Parliamentary forces in the mid 17th century; it stands on the highest point of a lofty hill in a desolate "
   "tract abounding with rabbits; its walls enclosed a pentagonal area; the chief room, a circular chamber about thirty feet "
   "across with a vault on a single central pillar and the inner wall divided into twelve arched compartments, is entered by "
   "a narrow passage.",
   "Codwyd Castell Morlais gan Gilbert, arglwydd Morgannwg, i amddiffyn ei ystadau rhag deiliaid arglwydd Brycheiniog; magodd y "
   "ffiniau amhendant gynhennau di-baid, a’r castell yn eu chwerwi; yn nheyrnasiad Harri I dywedir i’r gaer gael ei dal gan Ifor "
   "Bach, arglwydd Senghennydd Uchaf, a chredir iddo oddi yma gipio Robert, Iarll Caerloyw, o Gastell Caerdydd a’i orfodi i "
   "gadw’r hen arferion a chyfreithiau Hywel Dda; dymchwelwyd y gaer gan luoedd y Senedd ganol yr 17eg ganrif; saif ar bwynt "
   "uchaf bryn uchel mewn tir anial yn llawn cwningod; amgaeai ei muriau dir pumochrog; i’r brif ystafell, siambr gron tua "
   "deg troedfedd ar hugain ar draws â chromen ar un piler canol a’r mur mewnol wedi’i rannu’n ddeuddeg cilfach fwaog, yr "
   "eir trwy dramwyfa gul.",
   _BHO + "pp196-213")


PLACES = [
    ("hay-castle", "Hay Castle", "Castell y Gelli", "medieval", 52.0737, -3.1257, "c. 1200", "castle", "",
     "The de Braose castle at the heart of Hay, burned by King John and fought over by both Llywelyns, with its Norman keep, "
     "its gate still hung with medieval doors and a Jacobean mansion beside it: Richard Booth’s ‘kingdom of books’, opened to "
     "all in 2022.",
     "Castell teulu de Braose yng nghanol y Gelli Gandryll, a losgwyd gan y Brenin John ac a ymladdwyd amdano gan y ddau "
     "Lywelyn, â’i orthwr Normanaidd, ei borth a’i ddrysau canoloesol yn dal ynddo, a phlasty Iagobeaidd wrth ei ochr: ‘teyrnas "
     "lyfrau’ Richard Booth, a agorwyd i bawb yn 2022."),
    ("margam-castle", "Margam Castle", "Castell Margam", "industrial", 51.5627, -3.7254, "1830", "castle", "",
     "Christopher Rice Mansel Talbot’s great Tudor-Gothic house of 1830–35 by Thomas Hopper, raised above the Cistercian "
     "abbey and the longest orangery in Britain, gutted by fire in 1977 and now the heart of Margam Country Park.",
     "Plasty mawr Gothig Tuduraidd Christopher Rice Mansel Talbot, a godwyd yn 1830–35 gan Thomas Hopper uwchben yr abaty "
     "Sistersaidd ac orendy hiraf Prydain, a losgwyd yn 1977 ac sydd bellach yn galon Parc Gwledig Margam."),
    ("morgraig-castle", "Castell Morgraig", "Castell Morgraig", "medieval", 51.5519, -3.2126, "1200s", "castle", "",
     "A five-sided stone castle on the ridge above Cardiff, on the edge of the Welsh lands of Senghennydd, perhaps never "
     "finished, where the lords of the March faced Llywelyn Bren’s men in 1316.",
     "Castell carreg pumochrog ar y grib uwchben Caerdydd, ar ffin tiroedd Cymreig Senghennydd, na orffennwyd efallai, lle "
     "wynebodd arglwyddi’r Mers wŷr Llywelyn Bren yn 1316."),
    ("morlais-castle", "Morlais Castle", "Castell Morlais", "medieval", 51.7768, -3.379, "1288", "castle", "",
     "Gilbert de Clare’s castle of 1288 on the limestone ridge above Merthyr Tydfil, whose building set two great earls at war "
     "and in prison, taken by the Cymry in the rising of 1294; its vaulted twelve-ribbed crypt still stands.",
     "Castell Gilbert de Clare o 1288 ar y grib galchfaen uwchben Merthyr Tudful, y bu ei godi’n achos rhyfel a charchar i ddau "
     "iarll mawr, ac a gipiwyd gan y Cymry yng ngwrthryfel 1294; mae ei grypt cromennog â deuddeg asen yn sefyll o hyd."),
]

PHOTOS = {
    "hay-castle": ("Hay Castle, Hay-on-Wye - geograph.org.uk - 583851.jpg",
                   "Hay Castle: the Norman keep and the Jacobean mansion above the town",
                   "Castell y Gelli: y gorthwr Normanaidd a’r plasty Iagobeaidd uwchben y dref",
                   "Pauline Eccles, CC BY-SA 2.0"),
    "margam-castle": ("Margam Castle and a carving of a dragon - geograph.org.uk - 692230.jpg",
                      "Margam Castle, Christopher Talbot’s Tudor-Gothic house, with a carved dragon",
                      "Castell Margam, plasty Gothig Tuduraidd Christopher Talbot, a draig gerfiedig",
                      "Hywel Williams, CC BY-SA 2.0"),
    "morgraig-castle": ("Ruins of Castell Morgraig.jpg",
                        "The ruins of Castell Morgraig on the ridge above Cardiff",
                        "Adfeilion Castell Morgraig ar y grib uwchben Caerdydd",
                        "John Lord, CC BY-SA 2.0"),
    "morlais-castle": ("Castell Morlais Castle (geograph 4091229).jpg",
                       "The ruins of Morlais Castle on its limestone ridge above Merthyr Tydfil",
                       "Adfeilion Castell Morlais ar ei grib galchfaen uwchben Merthyr Tudful",
                       "Alan Richards, CC BY-SA 2.0"),
}


# ================================================================ Hay Castle
LONG["hay-castle"] = _two([
    ("Hay Castle stands on a rise above the market town of Hay, close to where the River Wye leaves Wales for England. Its square Norman keep and its old gateway still stand beside a tall Jacobean mansion with Dutch gables, and for more than eight hundred years the place has watched the comings and goings of kings, princes, lords, vicars and booksellers. Few castles in Wales have lived so many different lives.[[cite:cb14-cadw-hay,cb14-hct-jacobean]]",
     "Saif Castell y Gelli ar godiad tir uwchben tref farchnad y Gelli Gandryll, yn agos at y fan lle mae afon Gwy yn gadael Cymru am Loegr. Mae ei orthwr Normanaidd sgwâr a’i hen borth yn sefyll o hyd wrth ochr plasty Iagobeaidd tal â thalcenni Iseldiraidd, ac ers dros wyth gan mlynedd mae’r lle wedi gwylio brenhinoedd, tywysogion, arglwyddi, ficeriaid a llyfrwerthwyr yn mynd a dod. Ychydig o gestyll Cymru a fu fyw cynifer o fywydau gwahanol.[[cite:cb14-cadw-hay,cb14-hct-jacobean]]"),
    ("|| Stands | On a rise at the heart of Hay, south of the River Wye[[cite:cb14-cadw-hay,cb14-lewis-hay]]",
     "|| Saif | Ar godiad tir yng nghanol y Gelli, i’r de o afon Gwy[[cite:cb14-cadw-hay,cb14-lewis-hay]]"),
    ("|| Built | Late 1100s or early 1200s, by the de Braose family[[cite:cb14-cadw-hay]]",
     "|| Codwyd | Diwedd y 1100au neu ddechrau’r 1200au, gan deulu de Braose[[cite:cb14-cadw-hay]]"),
    ("|| Cymraeg name | Y Gelli Gandryll, from the Norman ‘la Haie Taillée’[[cite:cb14-lloyd-hay]]",
     "|| Enw Cymraeg | Y Gelli Gandryll, o’r Normaneg ‘la Haie Taillée’[[cite:cb14-lloyd-hay]]"),
    ("|| Mansion | Built in about 1640, linked with the family of Howel Gwyn[[cite:cb14-hct-jacobean]]",
     "|| Plasty | Codwyd tua 1640, ac mae’n gysylltiedig â theulu Hywel Gwyn[[cite:cb14-hct-jacobean]]"),
    ("|| Open | Since 26 May 2022, cared for by Hay Castle Trust[[cite:cb14-hct-restoration]]",
     "|| Ar agor | Ers 26 Mai 2022, yng ngofal Ymddiriedolaeth Castell y Gelli[[cite:cb14-hct-restoration]]"),
    ("## A Clipped Hedge on the Wye",
     "## Clawdd wedi’i Dorri ar Lan Gwy"),
    ("The town’s two names tell the start of its story. The Normans called the place La Haie Taillée, ‘the clipped hedge’, and the Cymry turned that into the name Y Gelli Gandryll. J. E. Lloyd, the great historian of medieval Wales, showed that both names go back to the same Norman words.[[cite:cb14-lloyd-hay]] Samuel Lewis, writing in 1849, gave the Cymraeg name as Tregelli, ‘the town in the hazel grove’ or ‘the town in the forest’.[[cite:g02-lewis-hay]]",
     "Mae dau enw’r dref yn adrodd dechrau ei hanes. Galwodd y Normaniaid y lle yn La Haie Taillée, ‘y clawdd wedi’i dorri’, a throdd y Cymry hynny’n Y Gelli Gandryll. Dangosodd J. E. Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, fod y ddau enw’n mynd yn ôl at yr un geiriau Normanaidd.[[cite:cb14-lloyd-hay]] Rhoddodd Samuel Lewis, yn ysgrifennu yn 1849, yr enw Cymraeg fel Tregelli, ‘y dref yn y llwyn cyll’ neu ‘y dref yn y goedwig’.[[cite:g02-lewis-hay]]"),
    ("The place may be older still. The Tudor travellers Leland and Camden both thought the Romans had been here. Leland heard that country people dug up Roman coins, which they called ‘Jews’ money’, together with the footings of old buildings, though by Lewis’s day nobody in the town could remember them.[[cite:cb14-lewis-hay]]",
     "Gall fod y lle’n hŷn eto. Credai’r teithwyr Tuduraidd Leland a Camden fod y Rhufeiniaid wedi bod yma. Clywodd Leland fod gwerin y wlad yn codi darnau arian Rhufeinig, a alwent yn ‘arian yr Iddewon’, ynghyd â sylfeini hen adeiladau, er nad oedd neb yn y dref yn eu cofio erbyn dyddiau Lewis.[[cite:cb14-lewis-hay]]"),
    ("## Bernard de Neufmarché and William Revel",
     "## Bernard de Neufmarché a William Revel"),
    ("When the Norman lord Bernard de Neufmarché took Brycheiniog, the old kingdom around Brecon, he shared its lands among his knights. Hay, Lloyd found, was held for him by one William Revel, but before long it came back into the hands of the chief lord and became part of his own estate.[[cite:cb14-lloyd-hay]]",
     "Pan gipiodd yr arglwydd Normanaidd Bernard de Neufmarché Frycheiniog, yr hen deyrnas o amgylch Aberhonddu, rhannodd ei thiroedd rhwng ei farchogion. Daliwyd y Gelli drosto, meddai Lloyd, gan un William Revel, ond cyn hir daeth yn ôl i ddwylo’r prif arglwydd a dod yn rhan o’i ystad ei hun.[[cite:cb14-lloyd-hay]]"),
    ("Lewis told the same story from the church records. William Revel gave the church of St Mary ‘at the Hay’ to the priory at Brecon with Bernard’s consent, and Bernard himself was there on the day the church was dedicated.[[cite:cb14-lewis-hay]] Some writers thought that another of Bernard’s men, Sir Philip Walwyn, built the first castle here for himself.[[cite:cb14-lewis-hay]]",
     "Adroddodd Lewis yr un stori o gofnodion yr eglwys. Rhoddodd William Revel eglwys y Santes Fair ‘yn y Gelli’ i’r priordy yn Aberhonddu â chaniatâd Bernard, ac roedd Bernard ei hun yno ar y diwrnod y cysegrwyd yr eglwys.[[cite:cb14-lewis-hay]] Credai rhai awduron mai un arall o wŷr Bernard, Syr Philip Walwyn, a gododd y castell cyntaf yma iddo’i hun.[[cite:cb14-lewis-hay]]"),
    ("Bernard’s lands passed to his daughter Sybil, who married Miles of Gloucester in the spring of 1121, and Miles held Brycheiniog with a firm grip until his death.[[cite:cb14-lloyd-hay]] Through that line the lordship came in time to William de Braose, Bernard’s great-grandson on his mother’s side, and all the accounts Lewis read agreed that William built the castle again, if he did not found it.[[cite:cb14-lewis-hay]]",
     "Aeth tiroedd Bernard i’w ferch Sybil, a briododd Miles o Gaerloyw yng ngwanwyn 1121, a daliodd Miles Frycheiniog yn dynn hyd ei farw.[[cite:cb14-lloyd-hay]] Trwy’r llinach honno daeth yr arglwyddiaeth ymhen amser i William de Braose, gor-ŵyr Bernard ar ochr ei fam, a chytunai pob hanes a ddarllenodd Lewis mai William a ailgododd y castell, os nad ef a’i sefydlodd.[[cite:cb14-lewis-hay]]"),
    ("Cadw dates the castle to the late twelfth or early thirteenth century and gives it to the de Braose family. It was a great ringwork, a near-round mound about 110 metres across, with a circular wall on top and a stone keep.[[cite:cb14-cadw-hay]] In the cellar of the keep an early arched gateway has been uncovered, older than the thirteenth-century gate beside it.[[cite:cb14-hct-medieval]]",
     "Mae Cadw’n dyddio’r castell i ddiwedd y ddeuddegfed ganrif neu ddechrau’r drydedd ar ddeg ac yn ei roi i deulu de Braose. Cylchfur mawr ydoedd, twmpath bron yn grwn tua 110 metr ar draws, â mur crwn ar ei ben a gorthwr carreg.[[cite:cb14-cadw-hay]] Yn seler y gorthwr datgelwyd porth bwaog cynnar, sy’n hŷn na phorth y drydedd ganrif ar ddeg wrth ei ochr.[[cite:cb14-hct-medieval]]"),
    ("## Matilda and the Castle Built in a Night",
     "## Matilda a’r Castell a Godwyd mewn Noson"),
    ("Hay’s best-loved story belongs to William’s wife, Maud de St Valery. Local tradition says she built the castle in a single night, and that when she had finished she hurled a stone across the Wye.[[cite:cb14-lewis-hay,cb14-hct-medieval]] The people of Breconshire kept a lively picture of her as ‘Moll Walbee’, and Lewis wrote that true history showed her to be a woman of great courage and understanding.[[cite:cb14-lloyd-hay,cb14-lewis-hay]]",
     "Mae hoff stori’r Gelli’n perthyn i wraig William, Maud de St Valery. Dywed traddodiad lleol iddi godi’r castell mewn un noson, ac iddi daflu carreg dros afon Gwy pan orffennodd.[[cite:cb14-lewis-hay,cb14-hct-medieval]] Cadwodd pobl Brycheiniog ddarlun byw ohoni fel ‘Moll Walbee’, ac ysgrifennodd Lewis fod gwir hanes yn dangos ei bod yn wraig o ddewrder a dealltwriaeth mawr.[[cite:cb14-lloyd-hay,cb14-lewis-hay]]"),
    ("Hay Castle Trust is proud to go on telling her story, and thinks the Norman keep itself was built in her family’s time, late in the twelfth century.[[cite:cb14-hct-medieval]] Maud was no stranger to war. In 1195 she held Painscastle, her husband’s new castle in Elfael, so stoutly against a Welsh attack that the English called it Castrum Matildis, Matilda’s castle.[[cite:bt3-lloyd-pains]]",
     "Mae Ymddiriedolaeth Castell y Gelli’n falch o barhau i adrodd ei stori, ac yn credu i’r gorthwr Normanaidd ei hun gael ei godi yng nghyfnod ei theulu, ddiwedd y ddeuddegfed ganrif.[[cite:cb14-hct-medieval]] Nid oedd Maud yn ddieithr i ryfel. Yn 1195 daliodd Gastell Paen, castell newydd ei gŵr yn Elfael, mor gadarn yn erbyn ymosodiad Cymreig nes i’r Saeson ei alw’n Castrum Matildis, castell Matilda.[[cite:bt3-lloyd-pains]]"),
    ("-> battle-painscastle.html | Painscastle, where the princes fought for Elfael",
     "-> battle-painscastle.html | Castell Paen, lle bu’r tywysogion yn ymladd am Elfael"),
    ("## The Fall and Return of the de Braose Family",
     "## Cwymp a Dychwelyd Teulu de Braose"),
    ("William de Braose later lost King John’s favour and was condemned, and his lands, Hay among them, were taken by the Crown. In time they were given back to his son Giles, Bishop of Hereford.[[cite:cb14-lewis-hay]] In May 1215 Giles sent his brother Reginald to the March to join the Welsh against the king’s constables. With their help the family won back Pencelli, Abergavenny, White Castle and Skenfrith, and then the greater strongholds of Brecon, Hay, Radnor, Builth and Blaenllyfni.[[cite:cb14-lloyd-hay]]",
     "Collodd William de Braose ffafr y Brenin John yn ddiweddarach a’i gondemnio, a chymerodd y Goron ei diroedd, y Gelli yn eu plith. Ymhen amser fe’u rhoddwyd yn ôl i’w fab Giles, Esgob Henffordd.[[cite:cb14-lewis-hay]] Ym Mai 1215 anfonodd Giles ei frawd Reginald i’r Mers i ymuno â’r Cymry yn erbyn cwnstabliaid y brenin. Gyda’u cymorth enillodd y teulu Bencelli, y Fenni, y Castell Gwyn ac Ynysgynwraidd yn ôl, ac yna gadarnleoedd mwy Aberhonddu, y Gelli, Maesyfed, Llanfair-ym-Muallt a Blaenllyfni.[[cite:cb14-lloyd-hay]]"),
    ("Reginald had married a daughter of Llywelyn ab Iorwerth, Llywelyn the Great, Prince of Gwynedd, and he stood beside his father-in-law and the barons against King John.[[cite:cb14-lewis-hay]] John took his revenge. In July 1216 the king came to Hay, and when he could not make Reginald submit, he burned his castles of Hay and Radnor.[[cite:cb14-lloyd-hay,cb14-cadw-hay]] Lewis put the plundering of the castle a year earlier, in 1215.[[cite:g02-lewis-hay]]",
     "Roedd Reginald wedi priodi merch i Lywelyn ab Iorwerth, Llywelyn Fawr, Tywysog Gwynedd, a safodd wrth ochr ei dad-yng-nghyfraith a’r barwniaid yn erbyn y Brenin John.[[cite:cb14-lewis-hay]] Dialodd John. Yng Ngorffennaf 1216 daeth y brenin i’r Gelli, a phan fethodd wneud i Reginald ymostwng, llosgodd ei gestyll yn y Gelli a Maesyfed.[[cite:cb14-lloyd-hay,cb14-cadw-hay]] Rhoddodd Lewis anrheithio’r castell flwyddyn ynghynt, yn 1215.[[cite:g02-lewis-hay]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn the Great, Prince of Gwynedd",
     "-> person-llywelyn-fawr.html | Llywelyn Fawr, Tywysog Gwynedd"),
    ("## Llywelyn the Great and Henry III",
     "## Llywelyn Fawr a Harri III"),
    ("The castle was afterwards pulled down by the Welsh. In 1231 Henry III, who had an army in the March and nothing else for it to do, set his men to build it again.[[cite:cb14-lewis-hay,g02-lewis-hay]] That same summer Llywelyn the Great suddenly resolved on war and swept south. Lloyd tells how Radnor with its castle, and the towns of Hay and Brecon, were all set alight.[[cite:cb14-lloyd-1231]]",
     "Wedi hynny tynnwyd y castell i lawr gan y Cymry. Yn 1231 gosododd Harri III, a oedd â byddin yn y Mers heb ddim arall iddi ei wneud, ei wŷr i’w godi eto.[[cite:cb14-lewis-hay,g02-lewis-hay]] Yr un haf penderfynodd Llywelyn Fawr yn ddisymwth ar ryfel a rhuthro tua’r de. Mae Lloyd yn adrodd sut yr aeth Maesyfed a’i chastell, a threfi’r Gelli ac Aberhonddu, oll ar dân.[[cite:cb14-lloyd-1231]]"),
    ("Then came a fight, most likely on the Wye near Hay, in which the prince won a famous success with the help of a trick that a monk of Cwm Hir played on the English. By the end of November 1231 a truce for a year had been agreed, and Llywelyn kept all he had won.[[cite:cb14-lloyd-1231]]",
     "Yna bu ymladd, ar lan Gwy ger y Gelli yn ôl pob tebyg, lle enillodd y tywysog lwyddiant enwog trwy gymorth tric a chwaraeodd mynach o Gwm-hir ar y Saeson. Erbyn diwedd Tachwedd 1231 cytunwyd ar gadoediad am flwyddyn, a chadwodd Llywelyn y cyfan a enillodd.[[cite:cb14-lloyd-1231]]"),
    ("In 1233 Llywelyn took Hay once more, along with every other castle the English held in old Brycheiniog, except only the castle of Brecon itself.[[cite:g02-lewis-hay,cb14-lewis-hay]]",
     "Yn 1233 cipiodd Llywelyn y Gelli unwaith eto, ynghyd â phob castell arall a ddaliai’r Saeson yn hen Frycheiniog, ac eithrio castell Aberhonddu ei hun yn unig.[[cite:g02-lewis-hay,cb14-lewis-hay]]"),
    ("## Llywelyn ap Gruffudd and Simon de Montfort",
     "## Llywelyn ap Gruffudd a Simon de Montfort"),
    ("A generation later Hay was caught up in the war between Henry III and his barons. In February 1264 the king’s son Edward and the Marcher lords took the Bohun castles of Huntington and Hay and went on into Brecknock.[[cite:cb14-lloyd-1264]] That summer Llywelyn ap Gruffudd, Prince of Wales, marched with Simon de Montfort in a campaign that won the castles of Hereford, Hay, Ludlow and Richard’s Castle, and Lewis says the castle of Hay was set on fire.[[cite:cb14-lloyd-1264,g02-lewis-hay]]",
     "Genhedlaeth yn ddiweddarach daliwyd y Gelli yn y rhyfel rhwng Harri III a’i farwniaid. Yn Chwefror 1264 cipiodd Edward, mab y brenin, ac arglwyddi’r Mers gestyll Bohun yn Huntington a’r Gelli a mynd ymlaen i Frycheiniog.[[cite:cb14-lloyd-1264]] Yr haf hwnnw ymdeithiodd Llywelyn ap Gruffudd, Tywysog Cymru, gyda Simon de Montfort mewn ymgyrch a enillodd gestyll Henffordd, y Gelli, Llwydlo a Richard’s Castle, a dywed Lewis i gastell y Gelli gael ei roi ar dân.[[cite:cb14-lloyd-1264,g02-lewis-hay]]"),
    ("Hay stayed with the Bohun family, but most of the lordship around it was now in Welsh hands. When Humphrey de Bohun died, Lloyd found, he still held Hay and Huntington, while the bulk of Brecknock belonged to Llywelyn.[[cite:cb14-lloyd-1264]]",
     "Arhosodd y Gelli gyda theulu Bohun, ond roedd y rhan fwyaf o’r arglwyddiaeth o’i hamgylch bellach yn nwylo’r Cymry. Pan fu farw Humphrey de Bohun, meddai Lloyd, daliai’r Gelli a Huntington o hyd, tra oedd y rhan fwyaf o Frycheiniog yn eiddo i Lywelyn.[[cite:cb14-lloyd-1264]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("## The Gate and Its Old Doors",
     "## Y Porth a’i Hen Ddrysau"),
    ("The gateway beside the keep, of the late twelfth or early thirteenth century, still has the grooves of its portcullis, and its medieval doors still hang in it.[[cite:cb14-cadw-hay]] One leaf of those doors dates from about 1340; the other is a mere 350 years old.[[cite:cb14-hct-medieval]]",
     "Mae rhigolau’r porthcwlis i’w gweld o hyd yn y porth wrth ochr y gorthwr, o ddiwedd y ddeuddegfed ganrif neu ddechrau’r drydedd ar ddeg, ac mae ei ddrysau canoloesol yn hongian ynddo o hyd.[[cite:cb14-cadw-hay]] Mae un ddôr yn dyddio o tua 1340; dim ond 350 oed yw’r llall.[[cite:cb14-hct-medieval]]"),
    ("In 2017 archaeologists dug up a round stone ball for a trebuchet, a great throwing engine, which was probably hurled at the castle in the thirteenth century; it now sits on the first floor of the tower. From the top of the tower half a dozen other castle sites can be picked out across the border country.[[cite:cb14-hct-medieval]]",
     "Yn 2017 cododd archaeolegwyr belen garreg gron i drebuchet, peiriant taflu mawr, a hyrddiwyd at y castell yn y drydedd ganrif ar ddeg yn ôl pob tebyg; mae bellach ar lawr cyntaf y tŵr. O ben y tŵr gellir gweld hanner dwsin o safleoedd cestyll eraill ar draws gwlad y ffin.[[cite:cb14-hct-medieval]]"),
    ("## Lancaster, Glyndŵr and Buckingham",
     "## Lancaster, Glyndŵr a Buckingham"),
    ("From 1380 to 1421 the castle belonged to the House of Lancaster, which is recorded repairing it in 1416. After that it passed to the Earls of Stafford and the Dukes of Buckingham.[[cite:cb14-cadw-hay]]",
     "O 1380 hyd 1421 roedd y castell yn eiddo i Dŷ Lancaster, y cofnodir iddo’i drwsio yn 1416. Wedi hynny aeth i Ieirll Stafford a Dugiaid Buckingham.[[cite:cb14-cadw-hay]]"),
    ("In the years of Owain Glyndŵr’s rising the castle was recorded in 1403 as able to hold out against the Welsh, and an order dated at Defynnog in September of that year shows that many of the people of the lordship were suspected of favouring Owain’s cause.[[cite:cb14-cadw-hay,g02-lewis-hay]] Lewis believed that the decay Leland found at Hay in Henry VIII’s reign went back to Owain’s many raids into the March.[[cite:cb14-lewis-hay]]",
     "Ym mlynyddoedd gwrthryfel Owain Glyndŵr cofnodwyd yn 1403 y gallai’r castell ddal ei dir yn erbyn y Cymry, ac mae gorchymyn a ddyddiwyd yn Nefynnog ym Medi’r flwyddyn honno’n dangos bod llawer o bobl yr arglwyddiaeth dan amheuaeth o gefnogi achos Owain.[[cite:cb14-cadw-hay,g02-lewis-hay]] Credai Lewis fod y dadfeiliad a welodd Leland yn y Gelli yn nheyrnasiad Harri VIII yn mynd yn ôl at gyrchoedd mynych Owain i’r Mers.[[cite:cb14-lewis-hay]]"),
    ("-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
     "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru"),
    ("-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
     "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr"),
    ("The last Duke of Buckingham remodelled the keep in the late fifteenth or early sixteenth century, before Henry VIII had him put to death.[[cite:cb14-cadw-hay]] After the duke’s death the castle was given back to his son, Lord Stafford.[[cite:cb14-lewis-hay]]",
     "Ailwampiodd Dug olaf Buckingham y gorthwr ddiwedd y bymthegfed ganrif neu ddechrau’r unfed ar bymtheg, cyn i Harri VIII ei ddienyddio.[[cite:cb14-cadw-hay]] Wedi marw’r dug rhoddwyd y castell yn ôl i’w fab, yr Arglwydd Stafford.[[cite:cb14-lewis-hay]]"),
    ("## The Jacobean Mansion",
     "## Y Plasty Iagobeaidd"),
    ("After the Laws in Wales Acts of 1535 and 1542 the March grew quieter, and the castle began to change from a fortress into a home. There was probably a small Tudor house against the keep at first, and it was later taken into a much larger mansion.[[cite:cb14-hct-jacobean]]",
     "Wedi Deddfau Cyfreithiau yng Nghymru 1535 a 1542 tawelodd y Mers, a dechreuodd y castell newid o gaer yn gartref. Tŷ Tuduraidd bach yn erbyn y gorthwr a fu yno gyntaf yn ôl pob tebyg, a chymerwyd ef wedyn i mewn i blasty llawer mwy.[[cite:cb14-hct-jacobean]]"),
    ("By Lewis’s account the castle passed, by some irregular means, to James Boyle of Hereford, and in James I’s reign it came to Howel Gwyn of Trecastle through his marriage to Mary, Boyle’s granddaughter.[[cite:cb14-lewis-hay]] Study of the roof timbers shows that the mansion was built in about 1640, and it is linked with Howel Gwyn’s family.[[cite:cb14-hct-jacobean]] Cadw’s record also tells of a new mansion built by James Boyle in the 1660s, when much of the medieval lodgings was pulled down.[[cite:cb14-cadw-hay]]",
     "Yn ôl Lewis aeth y castell, trwy ryw ddulliau afreolaidd, i James Boyle o Henffordd, ac yn nheyrnasiad Iago I daeth i Hywel Gwyn o Drecastell trwy ei briodas â Mary, wyres Boyle.[[cite:cb14-lewis-hay]] Dengys astudiaeth o goed y to i’r plasty gael ei godi tua 1640, ac mae’n gysylltiedig â theulu Hywel Gwyn.[[cite:cb14-hct-jacobean]] Mae cofnod Cadw hefyd yn sôn am blasty newydd a godwyd gan James Boyle yn y 1660au, pan dynnwyd llawer o’r llety canoloesol i lawr.[[cite:cb14-cadw-hay]]"),
    ("The mansion is a showpiece, with Dutch gables along its roof and tall brick chimneys above the skyline of Hay, and older walls and fireplaces of the Norman castle are hidden inside it.[[cite:cb14-hct-jacobean]] The curtain wall was gradually taken down, partly in the Civil War and partly to open up the views from the new house.[[cite:cb14-cadw-hay]]",
     "Plasty i’w ddangos yw hwn, â thalcenni Iseldiraidd ar hyd ei do a simneiau brics uchel uwchben nenlinell y Gelli, ac mae muriau a lleoedd tân hŷn y castell Normanaidd wedi’u cuddio ynddo.[[cite:cb14-hct-jacobean]] Tynnwyd y llenfur i lawr yn raddol, yn rhannol yn y Rhyfel Cartref ac yn rhannol i agor y golygfeydd o’r tŷ newydd.[[cite:cb14-cadw-hay]]"),
    ("After Mrs Gwyn died in 1702 the house was let in apartments to several families. By 1849 it was a gentleman’s home again, and a street of the town curved round the castle on its south-eastern side.[[cite:cb14-lewis-hay,f12a-lewis-hay]]",
     "Wedi i Mrs Gwyn farw yn 1702 gosodwyd y tŷ’n fflatiau i sawl teulu. Erbyn 1849 roedd yn gartref i fonheddwr eto, ac roedd un o strydoedd y dref yn crymu o amgylch y castell ar ei ochr dde-ddwyreiniol.[[cite:cb14-lewis-hay,f12a-lewis-hay]]"),
    ("## The Vicar and the Diarist",
     "## Y Ficer a’r Dyddiadurwr"),
    ("In the nineteenth century the castle belonged to the lords of Hay. Joseph Bailey, later Lord Glanusk, added a carriage drive and the coach house that still stands.[[cite:cb14-hct-vicars]] Hay had no vicarage, so in 1845 Bailey’s cousin, William Latham Bevan, the vicar of Hay, came to live at the castle with his family.[[cite:cb14-hct-vicars]]",
     "Yn y bedwaredd ganrif ar bymtheg roedd y castell yn eiddo i arglwyddi’r Gelli. Ychwanegodd Joseph Bailey, yr Arglwydd Glanusk wedyn, rodfa gerbydau a’r cerbyty sy’n sefyll o hyd.[[cite:cb14-hct-vicars]] Nid oedd ficerdy yn y Gelli, felly yn 1845 daeth cefnder Bailey, William Latham Bevan, ficer y Gelli, i fyw yn y castell gyda’i deulu.[[cite:cb14-hct-vicars]]"),
    ("The Bevans were friends of the diarist Francis Kilvert, who wrote in the 1870s of his visits to the castle and of taking tea with them on the lawns. In 1895 a party in the grounds marked William Bevan’s fifty years as vicar, and photographs of the day survive.[[cite:cb14-hct-vicars]]",
     "Roedd y Bevaniaid yn gyfeillion i’r dyddiadurwr Francis Kilvert, a ysgrifennodd yn y 1870au am ei ymweliadau â’r castell ac am gael te gyda hwy ar y lawntiau. Yn 1895 dathlwyd hanner can mlynedd William Bevan yn ficer â pharti yn y tiroedd, ac mae ffotograffau o’r diwrnod wedi goroesi.[[cite:cb14-hct-vicars]]"),
    ("When Bevan became Archdeacon of Brecon the family moved out, and the architect W. D. Caröe remodelled the house: the entrance hall was opened up and given a line of mock-Jacobean pillars. The Dowager Lady Glanusk then came back to live there.[[cite:cb14-hct-glanusk]] Cadw notes that the house was restored in 1910, and an article in Country Life in 1914 showed the changes made for her.[[cite:cb14-cadw-hay,cb14-hct-vicars]]",
     "Pan ddaeth Bevan yn Archddiacon Aberhonddu symudodd y teulu allan, ac ailwampiodd y pensaer W. D. Caröe y tŷ: agorwyd y neuadd fynediad a rhoi rhes o bileri ffug-Iagobeaidd ynddi. Yna daeth yr Arglwyddes Glanusk weddw yn ôl i fyw yno.[[cite:cb14-hct-glanusk]] Noda Cadw i’r tŷ gael ei adfer yn 1910, a dangosodd erthygl yn Country Life yn 1914 y newidiadau a wnaed iddi hi.[[cite:cb14-cadw-hay,cb14-hct-vicars]]"),
    ("In about 1928 she took on a boy of thirteen, Bramwell Bradley, as a house servant. The memoir he wrote in his eighties gives a rare picture of daily life inside the castle. He served her until her death in 1938, when the castle was emptied of its furniture and left to be let.[[cite:cb14-hct-glanusk]]",
     "Tua 1928 cyflogodd fachgen tair ar ddeg oed, Bramwell Bradley, yn was tŷ. Mae’r atgofion a ysgrifennodd yn ei wythdegau’n rhoi darlun prin o fywyd bob dydd yn y castell. Bu’n ei gwasanaethu hyd ei marw yn 1938, pan wacawyd y castell o’i ddodrefn a’i adael i’w osod.[[cite:cb14-hct-glanusk]]"),
    ("## Fire and a Collector of Castles",
     "## Tân a Chasglwr Cestyll"),
    ("In 1939, when the castle was let to the Guinness family, a great fire destroyed its eastern part. No one was hurt, but half the building was left a roofless ruin.[[cite:cb14-hct-king,cb14-cadw-hay]] Through the Second World War it stood empty, until it was bought by Edward Vernon Tuson, a collector of castles who had married into the Studt fairground family.[[cite:cb14-hct-king]]",
     "Yn 1939, pan oedd y castell ar osod i deulu Guinness, dinistriodd tân mawr ei ran ddwyreiniol. Ni chafodd neb ei anafu, ond gadawyd hanner yr adeilad yn adfail heb do.[[cite:cb14-hct-king,cb14-cadw-hay]] Trwy’r Ail Ryfel Byd safodd yn wag, nes ei brynu gan Edward Vernon Tuson, casglwr cestyll a oedd wedi priodi i deulu ffair Studt.[[cite:cb14-hct-king]]"),
    ("## The King of Hay",
     "## Brenin y Gelli"),
    ("In the 1960s the castle was bought by Richard Booth, a man with family roots in the district who had begun opening second-hand bookshops in the town.[[cite:g02-brecon-booth,cb14-hct-king]] In 1962 he had bought the old fire station in Church Street for £700, the start of the change that made a small market town the largest trading centre for second-hand and out-of-print books in the world.[[cite:g02-bbnpa-hay]]",
     "Yn y 1960au prynwyd y castell gan Richard Booth, gŵr â gwreiddiau teuluol yn yr ardal a oedd wedi dechrau agor siopau llyfrau ail-law yn y dref.[[cite:g02-brecon-booth,cb14-hct-king]] Yn 1962 roedd wedi prynu’r hen orsaf dân yn Stryd yr Eglwys am £700, dechrau’r newid a wnaeth dref farchnad fach yn ganolfan fasnach fwyaf y byd i lyfrau ail-law a llyfrau allan o brint.[[cite:g02-bbnpa-hay]]"),
    ("Booth brought books in bulk from the United States, by the lorry-load, to the castle, which became the hub of the many bookshops he encouraged others to open. In 1977, as an April Fools’ Day joke, he declared Hay an independent kingdom with himself as its king, made his horse Goldie prime minister, and saw the story spread through the national papers.[[cite:cb14-hct-king,g02-brecon-booth]]",
     "Daeth Booth â llyfrau wrth y llwyth o’r Unol Daleithiau, fesul lori, i’r castell, a ddaeth yn ganolbwynt i’r siopau llyfrau niferus yr anogodd eraill i’w hagor. Yn 1977, fel jôc Ffŵl Ebrill, cyhoeddodd y Gelli’n deyrnas annibynnol ac ef ei hun yn frenin arni, gwnaeth ei geffyl Goldie’n brif weinidog, a gwelodd y stori’n lledu trwy’r papurau cenedlaethol.[[cite:cb14-hct-king,g02-brecon-booth]]"),
    ("At its height the town had more than thirty second-hand bookshops, and in 1988 the Hay Festival of Literature was first held there. Booth was made an MBE in 2004 for his services to tourism.[[cite:g02-brecon-booth,g02-bbnpa-hay]]",
     "Ar ei hanterth roedd gan y dref dros ddeg ar hugain o siopau llyfrau ail-law, ac yn 1988 cynhaliwyd Gŵyl Lenyddiaeth y Gelli yno am y tro cyntaf. Gwnaed Booth yn MBE yn 2004 am ei wasanaeth i dwristiaeth.[[cite:g02-brecon-booth,g02-bbnpa-hay]]"),
    ("At the end of 1977 fire struck the castle again, destroying many of its old features and bringing the roof down, and through much of the 1980s it was a building site. By 2000 the roof was back, and Booth had a bookshop on the ground floor.[[cite:cb14-hct-king]] Cadw’s record gives 1979 for the fire that gutted the western part of the house.[[cite:cb14-cadw-hay]]",
     "Ddiwedd 1977 trawodd tân y castell eto, gan ddinistrio llawer o’i hen nodweddion a dod â’r to i lawr, a thrwy lawer o’r 1980au bu’n safle adeiladu. Erbyn 2000 roedd y to’n ôl, ac roedd gan Booth siop lyfrau ar y llawr isaf.[[cite:cb14-hct-king]] Mae cofnod Cadw yn rhoi 1979 fel blwyddyn y tân a ddifrododd ran orllewinol y tŷ.[[cite:cb14-cadw-hay]]"),
    ("-> town-hay-on-wye.html | Hay, the town of books",
     "-> town-hay-on-wye.html | Y Gelli Gandryll, tref y llyfrau"),
    ("## The Castle Saved",
     "## Achub y Castell"),
    ("By the start of this century the castle was in danger. The Norman keep was unsafe to enter, the famous archway could not be passed, and the east wing of the mansion was a roofless shell with its walls falling.[[cite:cb14-hct-restoration]] In 2011 Booth put the castle up for sale, and Hay Castle Trust was formed to keep it as a public building for the people of Hay and their visitors.[[cite:cb14-hct-restoration]]",
     "Erbyn dechrau’r ganrif hon roedd y castell mewn perygl. Roedd y gorthwr Normanaidd yn beryglus i fynd iddo, nid oedd modd mynd trwy’r bwa enwog, ac roedd adain ddwyreiniol y plasty’n gragen heb do a’i muriau’n syrthio.[[cite:cb14-hct-restoration]] Yn 2011 rhoddodd Booth y castell ar werth, a ffurfiwyd Ymddiriedolaeth Castell y Gelli i’w gadw’n adeilad cyhoeddus i bobl y Gelli a’u hymwelwyr.[[cite:cb14-hct-restoration]]"),
    ("In 2016 the trust won a grant from the National Lottery Heritage Fund, and in July 2018 the builders began four years of work, slowed by Covid. The castle opened to the public on 26 May 2022, the first day of that year’s Hay Festival, with Shakespeare’s Globe playing Julius Caesar on the lawns.[[cite:cb14-hct-restoration]]",
     "Yn 2016 enillodd yr ymddiriedolaeth grant gan Gronfa Dreftadaeth y Loteri Genedlaethol, ac yng Ngorffennaf 2018 dechreuodd yr adeiladwyr bedair blynedd o waith, a arafwyd gan Covid. Agorodd y castell i’r cyhoedd ar 26 Mai 2022, diwrnod cyntaf Gŵyl y Gelli y flwyddyn honno, gyda Globe Shakespeare yn chwarae Julius Caesar ar y lawntiau.[[cite:cb14-hct-restoration]]"),
    ("Today the castle is open every day of the week, and it is home to the world’s first honesty bookshop.[[cite:cb14-hct-home]] So the story runs on, from Matilda’s castle built in a night to the books on its walls: a fortress of the March that became a home, a ruin and, at last, a place of learning open to all.",
     "Heddiw mae’r castell ar agor bob dydd o’r wythnos, ac yno mae siop lyfrau gonestrwydd gyntaf y byd.[[cite:cb14-hct-home]] Felly mae’r stori’n parhau, o gastell Matilda a godwyd mewn noson hyd at y llyfrau ar ei furiau: caer y Mers a ddaeth yn gartref, yn adfail ac, o’r diwedd, yn fan dysg sy’n agored i bawb."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-bronllys-castle.html | Bronllys Castle, another tower of the lords of Brycheiniog",
     "-> place-bronllys-castle.html | Castell Bronllys, tŵr arall arglwyddi Brycheiniog"),
    ("-> place-tretower.html | Tretower, castle and court in the Usk valley",
     "-> place-tretower.html | Tretŵr, castell a llys yn nyffryn Wysg"),
    ("-> town-brecon.html | Brecon, Bernard de Neufmarché’s town",
     "-> town-brecon.html | Aberhonddu, tref Bernard de Neufmarché"),
])


# ================================================================ Margam Castle
LONG["margam-castle"] = _two([
    ("Margam Castle is not a castle of war. It is a great Tudor-Gothic mansion, built between 1830 and 1835 for Christopher Rice Mansel Talbot on a hillside above the eastern shore of Swansea Bay. Below it lie the ruins of a Cistercian abbey and a long Georgian orangery, and behind it rise wooded hills crowned by an Iron Age hillfort. Cadw lists it at Grade I, and says that the sight of the house rising above the orangery and the ruins of the abbey is unique in Wales.[[cite:cb14-cadw-margam,cb14-cadw-margampark]]",
     "Nid castell rhyfel yw Castell Margam. Plasty mawr Gothig Tuduraidd ydyw, a godwyd rhwng 1830 a 1835 i Christopher Rice Mansel Talbot ar lethr uwchben glan ddwyreiniol Bae Abertawe. Islaw iddo mae adfeilion abaty Sistersaidd ac orendy Sioraidd hir, a thu ôl iddo cyfyd bryniau coediog â bryngaer o Oes yr Haearn ar eu copa. Mae Cadw yn ei restru’n Radd I, ac yn dweud bod yr olwg ar y tŷ yn codi uwchben yr orendy ac adfeilion yr abaty yn unigryw yng Nghymru.[[cite:cb14-cadw-margam,cb14-cadw-margampark]]"),
    ("|| Stands | In Margam Country Park, south-east of Port Talbot[[cite:cb14-cadw-margampark]]",
     "|| Saif | Ym Mharc Gwledig Margam, i’r de-ddwyrain o Port Talbot[[cite:cb14-cadw-margampark]]"),
    ("|| Built | 1830–35, at a cost of £50,000[[cite:cb14-cadw-margam]]",
     "|| Codwyd | 1830–35, am gost o £50,000[[cite:cb14-cadw-margam]]"),
    ("|| Architect | Thomas Hopper, with Edward Haycock of Shrewsbury[[cite:cb14-cadw-margam]]",
     "|| Pensaer | Thomas Hopper, gydag Edward Haycock o’r Amwythig[[cite:cb14-cadw-margam]]"),
    ("|| Stone | Sandstone from the quarry at Pyle[[cite:cb14-cadw-margam]]",
     "|| Carreg | Tywodfaen o chwarel y Pîl[[cite:cb14-cadw-margam]]"),
    ("|| Listed | Grade I; the park and garden are registered Grade I too[[cite:cb14-cadw-margam,cb14-cadw-margampark]]",
     "|| Rhestredig | Gradd I; mae’r parc a’r ardd wedi’u cofrestru’n Radd I hefyd[[cite:cb14-cadw-margam,cb14-cadw-margampark]]"),
    ("## An Ancient Place",
     "## Lle Hynafol"),
    ("Margam was a holy and a royal place long before any house stood here. Samuel Lewis wrote in 1849 that it had been, at a very early date, the seat of a bishop, a line that lasted five successions before it was joined to Llandaff, and that some writers said it was founded by Morgan, son of King Arthur, who was said to have lived here at times.[[cite:cb14-lewis-margam]]",
     "Roedd Margam yn lle sanctaidd a brenhinol ymhell cyn i unrhyw dŷ sefyll yma. Ysgrifennodd Samuel Lewis yn 1849 iddo fod, yn gynnar iawn, yn sedd esgob, llinach a barhaodd am bum olyniaeth cyn ei huno â Llandaf, ac i rai awduron ddweud mai Morgan, mab y Brenin Arthur, a’i sefydlodd, a dywedid iddo fyw yma ar adegau.[[cite:cb14-lewis-margam]]"),
    ("The old name of the place, Lewis said, was Pen-dâr, ‘the oak summit’, from the great oak wood on the mountain above. He took the name Margam to come from Morgan, son of Caradog ab Iestyn, a great giver to the abbey, if not its founder.[[cite:cb14-lewis-margam]]",
     "Hen enw’r lle, meddai Lewis, oedd Pen-dâr, o’r goedwig dderw fawr ar y mynydd uwchben. Credai fod yr enw Margam yn dod o Forgan, mab Caradog ab Iestyn, cymwynaswr mawr i’r abaty, os nad ei sylfaenydd.[[cite:cb14-lewis-margam]]"),
    ("On the hill behind the castle, Mynydd y Castell, is an Iron Age hillfort. On its craggy southern end are the footings of an old stone building called Hen Gastell, ‘the old castle’, with wide views across the park and the Bristol Channel.[[cite:cb14-cadw-margampark]]",
     "Ar y bryn y tu ôl i’r castell, Mynydd y Castell, mae bryngaer o Oes yr Haearn. Ar ei phen deheuol creigiog mae sylfeini hen adeilad carreg o’r enw Hen Gastell, gyda golygfeydd eang dros y parc a Môr Hafren.[[cite:cb14-cadw-margampark]]"),
    ("-> place-margam.html | The Margam Stones, the carved crosses of the first Christian centuries",
     "-> place-margam.html | Meini Margam, croesau cerfiedig y canrifoedd Cristnogol cyntaf"),
    ("## The Abbey of the White Monks",
     "## Abaty’r Mynaich Gwyn"),
    ("In 1147 an abbey of Cistercian monks was founded at Margam.[[cite:g4c-mg-chron]] The Annals of Margam and the antiquary Dugdale named the founder as Robert, Earl of Gloucester, but Humphrey Llwyd and other Welsh antiquaries gave the honour to Morgan ap Caradog; Llwyd said he had seen Morgan’s own charter, ‘with nine witnesses, all very antique British names’.[[cite:cb14-lewis-margam]]",
     "Yn 1147 sefydlwyd abaty o fynaich Sistersaidd ym Margam.[[cite:g4c-mg-chron]] Enwodd Annalau Margam a’r hynafiaethydd Dugdale Robert, Iarll Caerloyw, yn sylfaenydd, ond rhoddodd Humphrey Llwyd a hynafiaethwyr Cymreig eraill yr anrhydedd i Forgan ap Caradog; dywedodd Llwyd iddo weld siarter Morgan ei hun, ‘gyda naw tyst, i gyd ag enwau Brythonig hynafol iawn’.[[cite:cb14-lewis-margam]]"),
    ("Whoever began it, the Welsh lords of the district kept it. Caradog ab Iestyn, lord of Afan, gave the abbey wide lands; his sons Morgan, Cadwallon and Maredudd confirmed the gifts, and their descendants went on giving for generations, down to the charter of Thomas de Avene in 1349.[[cite:cb14-lewis-margam]] King John spared the abbey a levy he laid on the Cistercians, because of the welcome he had found there on his way to Ireland.[[cite:cb14-lewis-margam]] Leland noted that the abbey had the right of sanctuary, and a great collection of its charters survives in the Harleian manuscripts, the earliest a papal bull of Urban III from 1186.[[cite:cb14-lewis-margam]]",
     "Pwy bynnag a’i dechreuodd, arglwyddi Cymreig yr ardal a’i cynhaliodd. Rhoddodd Caradog ab Iestyn, arglwydd Afan, diroedd eang i’r abaty; cadarnhaodd ei feibion Morgan, Cadwallon a Maredudd y rhoddion, a dal ati i roi a wnaeth eu disgynyddion am genedlaethau, hyd at siarter Thomas de Avene yn 1349.[[cite:cb14-lewis-margam]] Rhyddhaodd y Brenin John yr abaty o dreth a osododd ar y Sistersiaid, oherwydd y croeso a gafodd yno ar ei ffordd i Iwerddon.[[cite:cb14-lewis-margam]] Nododd Leland fod gan yr abaty hawl noddfa, ac mae casgliad mawr o’i siarteri wedi goroesi yn llawysgrifau Harley, a’r cynharaf yn fwl gan y Pab Urban III o 1186.[[cite:cb14-lewis-margam]]"),
    ("Its chapter house was a wonder: twelve-sided outside but a perfect circle within, 49 feet across, with a vaulted roof springing from a single clustered pillar into twenty-four ribs. That roof stood until 1799.[[cite:cb14-lewis-margam]]",
     "Roedd ei gabidyldy’n rhyfeddod: deuddeg ochr y tu allan ond yn gylch perffaith y tu mewn, 49 troedfedd ar draws, â tho cromennog yn codi o un piler clystyrog yn bedair asen ar hugain. Safodd y to hwnnw hyd 1799.[[cite:cb14-lewis-margam]]"),
    ("-> place-neathabbey.html | Neath Abbey, Margam’s neighbour among the abbeys of Glamorgan",
     "-> place-neathabbey.html | Abaty Nedd, cymydog Margam ymhlith abatai Morgannwg"),
    ("## The Mansels’ House",
     "## Tŷ’r Manseliaid"),
    ("When the abbey was closed in 1537 its yearly income was put at £188 14s.[[cite:g4c-mg-chron,cb14-lewis-margam]] In 1540 Sir Rice Mansel bought its site and lands, and in about 1552 he built a mansion partly on the site of the abbey, of local stone with corners and dressings of Sutton stone taken from the abbey ruins.[[cite:g4c-mg-chron,cb14-lewis-margam]]",
     "Pan gaewyd yr abaty yn 1537 rhoddwyd ei incwm blynyddol yn £188 14s.[[cite:g4c-mg-chron,cb14-lewis-margam]] Yn 1540 prynodd Syr Rhys Mansel ei safle a’i diroedd, a thua 1552 cododd blasty’n rhannol ar safle’r abaty, o garreg leol â chonglau a chwarelau o garreg Sutton a gymerwyd o adfeilion yr abaty.[[cite:g4c-mg-chron,cb14-lewis-margam]]"),
    ("This was the chief home of the Mansels for two hundred years, until the male line died out in 1750 and Margam passed to the Talbots.[[cite:cb14-lewis-margam,g4c-mg-chron]] Lewis described it as a long front without any great show; it was much altered over the years, and was taken down in about 1782.[[cite:cb14-lewis-margam]]",
     "Hwn oedd prif gartref y Manseliaid am ddau gan mlynedd, nes i’r llinach wrywaidd ddod i ben yn 1750 ac i Fargam fynd i’r Talbotiaid.[[cite:cb14-lewis-margam,g4c-mg-chron]] Disgrifiodd Lewis ef fel ffrynt hir heb fawr o rwysg; newidiwyd llawer arno dros y blynyddoedd, a thynnwyd ef i lawr tua 1782.[[cite:cb14-lewis-margam]]"),
    ("The Mansels still lie in stone in Margam church. At the east ends of its aisles their tombs carry the figures of the men in armour and the ladies in the dress of their day, with their children kneeling round the sides, each with a name above the head.[[cite:cb14-lewis-margam]] The park itself goes back at least to Tudor times, and its gardens are first named in 1661, when a gardener is on the books and garden walls were being built.[[cite:cb14-cadw-margampark]]",
     "Mae’r Manseliaid yn gorwedd mewn carreg yn eglwys Margam o hyd. Ym mhen dwyreiniol ei hystlysau mae ffigurau ar eu beddau, y dynion mewn arfwisg a’r gwragedd yng ngwisg eu hoes, a’u plant yn penlinio o’u hamgylch, a’u henwau uwch eu pennau.[[cite:cb14-lewis-margam]] Mae’r parc ei hun yn mynd yn ôl o leiaf i oes y Tuduriaid, a sonnir am ei erddi gyntaf yn 1661, pan oedd garddwr ar y llyfrau a muriau gardd yn cael eu codi.[[cite:cb14-cadw-margampark]]"),
    ("When the north aisle of the church was widened back to its old size, several older monuments came to light: a stone with a Latin inscription to an abbot, and the battered figure of a crusader in chain armour, which was set up at the entrance to the chapter house. On one of the pillars a Latin verse remembers a favourite huntsman of the family.[[cite:cb14-lewis-margam]]",
     "Pan ledwyd ystlys ogleddol yr eglwys yn ôl i’w hen faint, daeth sawl cofeb hŷn i’r golwg: carreg ag arysgrif Ladin i abad, a ffigur briwedig croesgadwr mewn arfwisg gadwynog, a osodwyd wrth fynedfa’r cabidyldy. Ar un o’r pileri mae pennill Lladin yn cofio hoff heliwr y teulu.[[cite:cb14-lewis-margam]]"),
    ("## Orange Trees from the Sea",
     "## Coed Oren o’r Môr"),
    ("Margam’s orange trees came with a story. Tradition held that they were meant as a gift from a Dutch merchant to Queen Mary, wife of William III, but that the ship carrying them was wrecked on this coast. The lord of the manor claimed the cargo, and a house 150 feet long was built to keep the trees.[[cite:cb14-lewis-margam]] Citrus trees were certainly growing at Margam by 1711, and a list of them was made in 1727.[[cite:g4c-mg-orangery]]",
     "Daeth stori gyda choed oren Margam. Yn ôl traddodiad roeddent i fod yn rhodd gan fasnachwr o’r Iseldiroedd i’r Frenhines Mari, gwraig Wiliam III, ond drylliwyd y llong a’u cludai ar y glannau hyn. Hawliodd arglwydd y faenor y llwyth, a chodwyd tŷ 150 troedfedd o hyd i gadw’r coed.[[cite:cb14-lewis-margam]] Yn sicr roedd coed sitrws yn tyfu ym Margam erbyn 1711, a gwnaed rhestr ohonynt yn 1727.[[cite:g4c-mg-orangery]]"),
    ("In 1786 Thomas Mansel Talbot had the architect Anthony Keck design a new orangery, finished by 1793 at a cost of more than £1,400. It is 327 feet long by Lewis’s measure, the longest orangery in Britain.[[cite:g4c-mg-orangery,cb14-lewis-margam]] Lewis counted about 110 orange trees in it, many eighteen feet high, with lemons, citrons, pomegranates and shaddocks, and in the grounds a bay tree more than sixty feet high, thought the largest in Britain.[[cite:cb14-lewis-margam]]",
     "Yn 1786 cafodd Thomas Mansel Talbot y pensaer Anthony Keck i gynllunio orendy newydd, a orffennwyd erbyn 1793 am gost o dros £1,400. Mae’n 327 troedfedd o hyd yn ôl mesur Lewis, yr orendy hiraf ym Mhrydain.[[cite:g4c-mg-orangery,cb14-lewis-margam]] Cyfrifodd Lewis tua 110 o goed oren ynddo, llawer ohonynt yn ddeunaw troedfedd o uchder, gyda lemonau, sitronau, pomgranadau a shaddocks, ac yn y tiroedd goeden lawryf dros drigain troedfedd o uchder, y fwyaf ym Mhrydain yn ôl y gred.[[cite:cb14-lewis-margam]]"),
    ("Thomas Mansel Talbot also rebuilt the parish church in 1809 on the site of the nave of the abbey church, keeping its fine west front.[[cite:cb14-lewis-margam]] When a great flood swept through Aberavon and left its poorer people close to starving, it was his generosity that saved them.[[cite:cb14-lewis-aberavon]]",
     "Ailgododd Thomas Mansel Talbot eglwys y plwyf hefyd yn 1809 ar safle corff eglwys yr abaty, gan gadw ei ffrynt gorllewinol hardd.[[cite:cb14-lewis-margam]] Pan ysgubodd llifogydd mawr trwy Aberafan a gadael ei thlodion bron â newynu, ei haelioni ef a’u hachubodd.[[cite:cb14-lewis-aberavon]]"),
    ("## Christopher Rice Mansel Talbot",
     "## Christopher Rice Mansel Talbot"),
    ("His son, Christopher Rice Mansel Talbot, who lived from 1803 to 1890, became one of the leading men of Glamorgan. By 1849 he was a Member of Parliament, a Fellow of the Royal Society and lord-lieutenant of the county.[[cite:cb14-lewis-margam,cb14-cadw-margam]]",
     "Daeth ei fab, Christopher Rice Mansel Talbot, a fu fyw o 1803 hyd 1890, yn un o wŷr blaenllaw Morgannwg. Erbyn 1849 roedd yn Aelod Seneddol, yn Gymrawd y Gymdeithas Frenhinol ac yn arglwydd raglaw’r sir.[[cite:cb14-lewis-margam,cb14-cadw-margam]]"),
    ("Industry was growing all round Margam. There was an iron forge, the Taibach copper works of the English Copper Company, where in 1800 the first steam engine used for making copper in Wales was set up, and tin works near Aberavon.[[cite:cb14-lewis-margam]] At Aberavon the river was turned into a new channel about a mile long to make a harbour with docks, and Lewis wrote that the port was often called Port Talbot, after the Talbot family of Margam.[[cite:cb14-lewis-aberavon]]",
     "Roedd diwydiant yn tyfu o amgylch Margam. Roedd yno efail haearn, gwaith copr Tai-bach y English Copper Company, lle gosodwyd yn 1800 yr injan stêm gyntaf yng Nghymru at wneud copr, a gweithfeydd tun ger Aberafan.[[cite:cb14-lewis-margam]] Yn Aberafan trowyd yr afon i sianel newydd tua milltir o hyd i wneud harbwr a dociau, ac ysgrifennodd Lewis mai Port Talbot y gelwid y porthladd yn aml, ar ôl teulu Talbot, Margam.[[cite:cb14-lewis-aberavon]]"),
    ("-> town-port-talbot.html | Port Talbot, named after the Talbots of Margam",
     "-> town-port-talbot.html | Port Talbot, a enwyd ar ôl Talbotiaid Margam"),
    ("## Building the Castle",
     "## Codi’r Castell"),
    ("Talbot chose the place for his new house with care: a spot at the foot of a wooded hill, rich in history, with the ruins of the abbey and the orangery in view to the west.[[cite:cb14-cadw-margampark]] His architect was Thomas Hopper, County Surveyor of Essex, who had worked for the Prince Regent at Carlton House in London and in Wales built Penrhyn Castle and Llanover Court.[[cite:cb14-cadw-margam]]",
     "Dewisodd Talbot le ei dŷ newydd yn ofalus: man wrth droed bryn coediog, yn llawn hanes, ag adfeilion yr abaty a’r orendy i’w gweld i’r gorllewin.[[cite:cb14-cadw-margampark]] Ei bensaer oedd Thomas Hopper, Syrfëwr Sir Essex, a fu’n gweithio i’r Tywysog Rhaglaw yn Carlton House yn Llundain ac a gododd Gastell Penrhyn a Llys Llanofer yng Nghymru.[[cite:cb14-cadw-margam]]"),
    ("The plans were drawn in 1827 to 1829, and the house was built between 1830 and 1835 at a cost of £50,000, of sandstone from the nearby quarry at Pyle. Edward Haycock of Shrewsbury watched over the work and designed some of the rooms and the service buildings.[[cite:cb14-cadw-margam]]",
     "Lluniwyd y cynlluniau yn 1827 hyd 1829, a chodwyd y tŷ rhwng 1830 a 1835 am gost o £50,000, o dywodfaen o chwarel y Pîl gerllaw. Goruchwyliodd Edward Haycock o’r Amwythig y gwaith, a chynlluniodd rai o’r ystafelloedd a’r adeiladau gwasanaeth.[[cite:cb14-cadw-margam]]"),
    ("Talbot had his own say in the style. He borrowed ideas from the Talbot family seat at Lacock Abbey, and took the idea of the great octagonal tower from his mother’s old family home at Melbury in Dorset.[[cite:cb14-cadw-margam]]",
     "Roedd gan Talbot ei lais ei hun yn yr arddull. Benthycodd syniadau o sedd teulu Talbot yn Lacock Abbey, a chymerodd syniad y tŵr wythonglog mawr o hen gartref teulu ei fam ym Melbury yn Dorset.[[cite:cb14-cadw-margam]]"),
    ("-> place-penrhyn.html | Penrhyn Castle, Thomas Hopper’s other great Welsh house",
     "-> place-penrhyn.html | Castell Penrhyn, plasty mawr arall Thomas Hopper yng Nghymru"),
    ("## A House of Towers and Turrets",
     "## Tŷ o Dyrau a Thyredau"),
    ("Margam Castle is a Tudor-Gothic mansion of two storeys and attics in dressed stone. Its gabled wings stand round a courtyard and a tall octagonal tower, and it is full of turrets, battlements, bay and oriel windows, and clusters of up to six ornate chimneys.[[cite:cb14-cadw-margam]]",
     "Plasty Gothig Tuduraidd deulawr ag atigau o garreg nadd yw Castell Margam. Saif ei adenydd talcennog o amgylch cwrt a thŵr wythonglog tal, ac mae’n llawn tyredau, murfylchau, ffenestri bae ac oriel, a chlystyrau o hyd at chwe simnai addurnedig.[[cite:cb14-cadw-margam]]"),
    ("The entrance is on the north, through a deep arched doorway carved with the badges of the Mansels and the Talbots and crowned by a shield with a lion. The west front looks down the broad walk to the orangery and the abbey, and a second garden front faces south over the deer park.[[cite:cb14-cadw-margam]]",
     "Mae’r fynedfa ar y gogledd, trwy ddrws bwaog dwfn wedi’i gerfio ag arwyddion y Manseliaid a’r Talbotiaid a tharian â llew ar ei ben. Mae’r ffrynt gorllewinol yn edrych i lawr y rhodfa lydan at yr orendy a’r abaty, ac mae ail ffrynt gardd yn wynebu’r de dros y parc ceirw.[[cite:cb14-cadw-margam]]"),
    ("Inside, the entrance hall has a fireplace of Quarella stone and a black and white marble floor drawn from the Mansel coat of arms, and down the middle of its vaulted ceiling run the letters CRMT, Talbot’s initials.[[cite:cb14-cadw-margam]]",
     "Y tu mewn, mae gan y neuadd fynediad le tân o garreg Cwarela a llawr marmor du a gwyn wedi’i seilio ar arfbais y Manseliaid, ac i lawr canol ei nenfwd cromennog rhed y llythrennau CRMT, llythrennau blaen Talbot.[[cite:cb14-cadw-margam]]"),
    ("Beyond lies the stair hall, the glory of the house: an imperial stair of pale grey stone rising under huge Tudor arches to an octagonal gallery and a vaulted ceiling hung with carved bosses. Cadw thinks the state staircase at Windsor Castle may have inspired it.[[cite:cb14-cadw-margam]]",
     "Y tu hwnt mae neuadd y grisiau, gogoniant y tŷ: grisiau ymerodrol o garreg lwyd olau yn codi dan fwâu Tuduraidd anferth at oriel wythonglog a nenfwd cromennog â bosau cerfiedig yn crogi ohono. Cred Cadw mai grisiau gwladol Castell Windsor a’i hysbrydolodd efallai.[[cite:cb14-cadw-margam]]"),
    ("Off the hall lay the library, drawing room, dining room, morning room and study, with a strong room for the silver plate; the kitchen had a great bay window facing east.[[cite:cb14-cadw-margam]]",
     "Oddi ar y neuadd roedd y llyfrgell, yr ystafell groeso, yr ystafell fwyta, yr ystafell fore a’r stydi, gydag ystafell gref i’r llestri arian; roedd gan y gegin ffenestr fae fawr yn wynebu’r dwyrain.[[cite:cb14-cadw-margam]]"),
    ("## The Park",
     "## Y Parc"),
    ("Talbot remade the park from 1828. In 1840 he laid out a new main drive from a grand entrance with two lodges, routed on purpose to give glimpses of the castle as visitors came near, and in the early 1840s Haycock built West Lodge on the far side of the park.[[cite:cb14-cadw-margampark]]",
     "Ailluniodd Talbot y parc o 1828 ymlaen. Yn 1840 gosododd brif rodfa newydd o fynedfa fawreddog â dau borthdy, a’i llwybr yn fwriadol yn rhoi cipolwg ar y castell wrth i ymwelwyr nesáu, ac yn gynnar yn y 1840au cododd Haycock y Porthdy Gorllewinol ar ochr bellaf y parc.[[cite:cb14-cadw-margampark]]"),
    ("In the 1830s a walled kitchen garden of five acres was made on the site of the old village of Margam, and the road to the church was moved round it. Along its south side runs the Citrus House, a long glasshouse of about 1800.[[cite:cb14-cadw-margampark]] The Upper Park has always been marked ‘Deer Park’ on the Ordnance Survey maps, and a herd of deer is still kept there.[[cite:cb14-cadw-margampark]]",
     "Yn y 1830au gwnaed gardd gegin furiog o bum erw ar safle hen bentref Margam, a symudwyd y ffordd i’r eglwys o’i hamgylch. Ar hyd ei hochr ddeheuol rhed y Tŷ Sitrws, tŷ gwydr hir o tua 1800.[[cite:cb14-cadw-margampark]] Nodwyd y Parc Uchaf erioed yn ‘Deer Park’ ar fapiau’r Arolwg Ordnans, ac mae gyr o geirw’n dal i gael ei gadw yno.[[cite:cb14-cadw-margampark]]"),
    ("Lewis saw the new house soon after it was finished. He called it a noble mansion in the style of Henry VIII’s reign, built on a scale suited to the rank and fortune of its owner, with two grand fronts broken by bays, and a tower; inside, he wrote, it was superbly furnished.[[cite:cb14-lewis-margam]]",
     "Gwelodd Lewis y tŷ newydd yn fuan wedi’i orffen. Galwodd ef yn blasty urddasol yn null teyrnasiad Harri VIII, wedi’i godi ar raddfa a weddai i safle a chyfoeth ei berchennog, â dau ffrynt mawreddog a baeau ynddynt, a thŵr; y tu mewn, meddai, roedd wedi’i ddodrefnu’n odidog.[[cite:cb14-lewis-margam]]"),
    ("## Walks Around the House",
     "## Teithiau o Amgylch y Tŷ"),
    ("A massive terrace runs round the south and west fronts, laid out with square flowerbeds in the nineteenth-century pattern, and from it a wide broad walk with a flight of steps leads down the slope to the orangery and the ruins of the abbey church and its chapter house.[[cite:cb14-cadw-margampark]] In the south-west corner of the garden stands Park House, built late in the nineteenth century for the head gardener.[[cite:cb14-cadw-margampark]]",
     "Mae teras anferth yn rhedeg o amgylch ffryntiau’r de a’r gorllewin, â gwelyau blodau sgwâr yn null y bedwaredd ganrif ar bymtheg, ac oddi arno mae rhodfa lydan â rhes o risiau’n arwain i lawr y llethr at yr orendy ac adfeilion eglwys yr abaty a’i chabidyldy.[[cite:cb14-cadw-margampark]] Yng nghornel dde-orllewinol yr ardd saif Park House, a godwyd ddiwedd y bedwaredd ganrif ar bymtheg i’r prif arddwr.[[cite:cb14-cadw-margampark]]"),
    ("North of the house a wooded valley climbs past a triangular lake. Along its slopes are the ruins of the monks’ mill, the stone bath house of the abbey, the Lady’s Seat above the stream, a stepped cascade under a single-arched bridge, and, on a knoll among the trees, the ruins of Hen Eglwys, a church of the fifteenth century.[[cite:cb14-cadw-margampark]] From the top of the mountain, Lewis wrote, a building shaped like a half-moon battery looked over the wooded hollow, the bay of Swansea and the far hills of Somerset and Devon.[[cite:cb14-lewis-margam]]",
     "I’r gogledd o’r tŷ mae cwm coediog yn dringo heibio i lyn trionglog. Ar hyd ei lethrau mae adfeilion melin y mynaich, baddondy carreg yr abaty, Sedd yr Arglwyddes uwchben y nant, rhaeadr risiog dan bont un bwa, ac, ar fryncyn ymhlith y coed, adfeilion Hen Eglwys, eglwys o’r bymthegfed ganrif.[[cite:cb14-cadw-margampark]] O ben y mynydd, ysgrifennodd Lewis, edrychai adeilad ar ffurf magnelfa hanner lleuad dros y pant coediog, Bae Abertawe a bryniau pell Gwlad yr Haf a Dyfnaint.[[cite:cb14-lewis-margam]]"),
    ("Margam was a place of new things too. Between the 1850s and 1900 it saw early experiments in photography, royal visits and the coming of electricity.[[cite:g4c-mg-timeline]]",
     "Roedd Margam yn lle i bethau newydd hefyd. Rhwng y 1850au a 1900 gwelodd arbrofion cynnar mewn ffotograffiaeth, ymweliadau brenhinol a dyfodiad trydan.[[cite:g4c-mg-timeline]]"),
    ("## Emily Charlotte and the Great Sale",
     "## Emily Charlotte a’r Gwerthiant Mawr"),
    ("When Talbot died in 1890, the castle went to his eldest daughter, Emily Charlotte, who lived until 1918. In 1892 she turned the main courtyard into a billiard room, panelled all over in the Jacobean style.[[cite:cb14-cadw-margam,g76-cadw-margampark]]",
     "Pan fu farw Talbot yn 1890, aeth y castell i’w ferch hynaf, Emily Charlotte, a fu fyw hyd 1918. Yn 1892 trodd y prif gwrt yn ystafell biliards, â phanelau yn null Iago drosti i gyd.[[cite:cb14-cadw-margam,g76-cadw-margampark]]"),
    ("Next came her nephew, Andrew Mansel Talbot Fletcher of Saltoun Hall in Scotland. Against his wishes the trustees sold the estate in 1941 and 1942, and its contents were auctioned at Christie’s.[[cite:cb14-cadw-margam]] The buyer was David Evans-Bevan of Neath, a brewer and colliery owner, who found the castle too big and lived instead in the agent’s house on the estate, Twyn yr Hydd.[[cite:cb14-cadw-margam,g4c-mg-chron]] There, in the late 1940s, Ralph Hancock laid out a garden that survives as a delightful period piece.[[cite:cb14-cadw-margampark]]",
     "Nesaf daeth ei nai, Andrew Mansel Talbot Fletcher o Saltoun Hall yn yr Alban. Yn groes i’w ddymuniad gwerthodd yr ymddiriedolwyr yr ystad yn 1941 a 1942, a gwerthwyd ei chynnwys mewn arwerthiant yn Christie’s.[[cite:cb14-cadw-margam]] Y prynwr oedd David Evans-Bevan o Gastell-nedd, perchennog bragdy a glofeydd, a gafodd y castell yn rhy fawr a byw yn hytrach yn nhŷ’r asiant ar yr ystad, Twyn yr Hydd.[[cite:cb14-cadw-margam,g4c-mg-chron]] Yno, ddiwedd y 1940au, gosododd Ralph Hancock ardd sy’n goroesi’n enghraifft hyfryd o’i chyfnod.[[cite:cb14-cadw-margampark]]"),
    ("## Fire and Rescue",
     "## Tân ac Achub"),
    ("By the early 1970s the castle was falling into ruin, and in 1973 Evans-Bevan sold it to Glamorgan County Council for £400,000.[[cite:cb14-cadw-margam,g4c-mg-chron]] Then, in 1977, a terrible fire left the house a shell, and its panelling and plasterwork were lost.[[cite:cb14-cadw-margam,g4c-mg-timeline]]",
     "Erbyn dechrau’r 1970au roedd y castell yn dadfeilio, ac yn 1973 gwerthodd Evans-Bevan ef i Gyngor Sir Morgannwg am £400,000.[[cite:cb14-cadw-margam,g4c-mg-chron]] Yna, yn 1977, gadawodd tân ofnadwy’r tŷ’n gragen, a chollwyd ei banelau a’i waith plastr.[[cite:cb14-cadw-margam,g4c-mg-timeline]]"),
    ("The rescue that followed gave it new roofs, new upper floors and matching sash windows. The rich ceilings of the entrance hall and the stair hall were repaired, and the octagonal tower was restored.[[cite:cb14-cadw-margam]] In the same year, 1977, the Queen came to open the restored orangery below.[[cite:g4c-mg-chron]]",
     "Rhoddodd yr achub a ddilynodd doeau newydd iddo, lloriau uchaf newydd a ffenestri codi cyfatebol. Trwsiwyd nenfydau cyfoethog y neuadd fynediad a neuadd y grisiau, ac adferwyd y tŵr wythonglog.[[cite:cb14-cadw-margam]] Yn yr un flwyddyn, 1977, daeth y Frenhines i agor yr orendy islaw wedi’i adfer.[[cite:g4c-mg-chron]]"),
    ("## Margam Today",
     "## Margam Heddiw"),
    ("Since 1996 the castle and park have belonged to Neath Port Talbot Council. The Welsh Sculpture Park was set up here in the 1970s and 1980s, and in 2013 the Citrus House was restored and the old chapter house made safe.[[cite:g4c-mg-chron,g4c-mg-timeline]] In 2003 the Urdd Eisteddfod came to Margam, and the young people of Wales sang and recited in the park where the Cistercians had once worked the land.[[cite:g4c-mg-chron]]",
     "Er 1996 mae’r castell a’r parc yn eiddo i Gyngor Castell-nedd Port Talbot. Sefydlwyd Parc Cerfluniau Cymru yma yn y 1970au a’r 1980au, ac yn 2013 adferwyd y Tŷ Sitrws a gwnaed yr hen gabidyldy’n ddiogel.[[cite:g4c-mg-chron,g4c-mg-timeline]] Yn 2003 daeth Eisteddfod yr Urdd i Fargam, a chanodd ac adroddodd pobl ifanc Cymru yn y parc lle bu’r Sistersiaid unwaith yn trin y tir.[[cite:g4c-mg-chron]]"),
    ("Climb the broad steps from the orangery today and the whole story of Margam lies around you: the stones of the first Christian centuries, the abbey of the white monks, the Mansels’ Tudor estate, the orange trees of the Talbots, and the great house that Christopher Talbot raised above them all.",
     "Dringwch y grisiau llydan o’r orendy heddiw ac mae holl hanes Margam o’ch cwmpas: meini’r canrifoedd Cristnogol cyntaf, abaty’r mynaich gwyn, ystad Duduraidd y Manseliaid, coed oren y Talbotiaid, a’r tŷ mawr a gododd Christopher Talbot uwchben y cyfan."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-kenfig-castle.html | Kenfig Castle, the lost town in the dunes beside Margam",
     "-> place-kenfig-castle.html | Castell Cynffig, y dref goll yn y twyni ger Margam"),
    ("-> place-cyfarthfa-castle.html | Cyfarthfa Castle, an ironmaster’s castle of the same years",
     "-> place-cyfarthfa-castle.html | Castell Cyfarthfa, castell meistr haearn o’r un blynyddoedd"),
])


# ================================================================ Castell Morgraig
LONG["morgraig-castle"] = _two([
    ("Castell Morgraig stands on the crest of the ridge north of Cardiff, at the top of Thornhill, where the land falls away to the plain and the sea. Only low walls are left, but they hold one of the puzzles of medieval Glamorgan: a stone castle of five sides, perhaps never finished, built on the very edge of the Welsh lands of Senghennydd.[[cite:cb14-cadw-morgraig,cb14-cns-kibur]]",
     "Saif Castell Morgraig ar ben y grib i’r gogledd o Gaerdydd, ar ben y Ddraenen, lle mae’r tir yn disgyn at y gwastadedd a’r môr. Dim ond muriau isel sydd ar ôl, ond maent yn cadw un o ddirgelion Morgannwg yr Oesoedd Canol: castell carreg pumochrog, na orffennwyd efallai, a godwyd ar union ffin tiroedd Cymreig Senghennydd.[[cite:cb14-cadw-morgraig,cb14-cns-kibur]]"),
    ("|| Stands | On a ridge top above the Cardiff plain, in the community of Lisvane[[cite:cb14-cadw-morgraig]]",
     "|| Saif | Ar ben crib uwchben gwastadedd Caerdydd, yng nghymuned Llys-faen[[cite:cb14-cadw-morgraig]]"),
    ("|| Built | Probably in the mid thirteenth century[[cite:cb14-cadw-morgraig]]",
     "|| Codwyd | Ganol y drydedd ganrif ar ddeg yn ôl pob tebyg[[cite:cb14-cadw-morgraig]]"),
    ("|| Plan | A walled five-sided court about 40 metres across, with four towers and a keep[[cite:cb14-cadw-morgraig]]",
     "|| Cynllun | Cwrt pumochrog muriog tua 40 metr ar draws, â phedwar tŵr a gorthwr[[cite:cb14-cadw-morgraig]]"),
    ("|| Explored | 1903, by the Cardiff Naturalists’ Society[[cite:cb14-cns-ward]]",
     "|| Archwiliwyd | 1903, gan Gymdeithas Naturiaethwyr Caerdydd[[cite:cb14-cns-ward]]"),
    ("## The Land of Senghennydd",
     "## Gwlad Senghennydd"),
    ("The hills between the Rhymney and the Taff made up the old Welsh land of Senghennydd. In the twelfth century it was held by Ifor ap Meurig, called Ifor Bach for his small size, whose wife Nest was a sister of the Lord Rhys. Lloyd wrote that no man excelled him in daring and resource.[[cite:cb14-lloyd-senghenydd]]",
     "Bryniau rhwng Rhymni a Thaf oedd hen wlad Gymreig Senghennydd. Yn y ddeuddegfed ganrif fe’i daliwyd gan Ifor ap Meurig, a elwid yn Ifor Bach am ei fod yn fyr, a’i wraig Nest yn chwaer i’r Arglwydd Rhys. Ysgrifennodd Lloyd nad oedd neb yn rhagori arno mewn beiddgarwch a dyfeisgarwch.[[cite:cb14-lloyd-senghenydd]]"),
    ("In 1158 Ifor quarrelled with his overlord, William, Earl of Gloucester, over his lands. With ladders, and probably with friends inside, he climbed the walls of Cardiff Castle by night, carried off the earl, the countess and their son into the hills, and made his own terms for their return.[[cite:cb14-lloyd-senghenydd,cf-morgan-ivor]] It was, as one Victorian historian put it, a marvel of daring.[[cite:cf-morgan-ivor]]",
     "Yn 1158 ffraeodd Ifor â’i arglwydd, William, Iarll Caerloyw, ynghylch ei diroedd. Ag ysgolion, a chyda chyfeillion y tu mewn yn ôl pob tebyg, dringodd furiau Castell Caerdydd liw nos, dwyn yr iarll, yr iarlles a’u mab i’r bryniau, a gosod ei delerau ei hun am eu rhyddhau.[[cite:cb14-lloyd-senghenydd,cf-morgan-ivor]] Roedd yn rhyfeddod o feiddgarwch, chwedl un hanesydd o oes Victoria.[[cite:cf-morgan-ivor]]"),
    ("Cardiff was no easy target. Clark found that its castle had a wall forty feet high and eleven feet thick, a hundred and twenty men-at-arms, a large body of longbowmen and a strong watch, with paid soldiers in the town below; yet Ifor and his men scaled the wall by night.[[cite:cf-morgan-ivor]]",
     "Nid targed hawdd oedd Caerdydd. Canfu Clark fod gan y castell fur deugain troedfedd o uchder ac un droedfedd ar ddeg o drwch, cant ac ugain o wŷr arfog, nifer fawr o saethwyr bwa hir a gwyliadwriaeth gref, gyda milwyr cyflogedig yn y dref islaw; eto dringodd Ifor a’i wŷr y mur liw nos.[[cite:cf-morgan-ivor]]"),
    ("-> person-ifor-bach.html | Ifor Bach, lord of Senghennydd",
     "-> person-ifor-bach.html | Ifor Bach, arglwydd Senghennydd"),
    ("Ifor’s descendants went on holding Senghennydd for generations, and in the thirteenth century its lord was Rhys ap Gruffudd and then his son Gruffudd.[[cite:cf-morgan-ivor,cb14-lloyd-senghenydd]] The little River Caeach split their lands into an upper and a lower part, and Castell Morgraig stands on the southern edge of the lower, Senghennydd Is Caeach, looking down on Cardiff.[[cite:cb14-cadw-morgraig]]",
     "Daliodd disgynyddion Ifor Senghennydd am genedlaethau, ac yn y drydedd ganrif ar ddeg ei harglwydd oedd Rhys ap Gruffudd ac yna ei fab Gruffudd.[[cite:cf-morgan-ivor,cb14-lloyd-senghenydd]] Rhannai afon fechan Caeach eu tiroedd yn rhan uchaf ac isaf, ac mae Castell Morgraig yn sefyll ar ymyl ddeheuol yr isaf, Senghennydd Is Caeach, yn edrych i lawr ar Gaerdydd.[[cite:cb14-cadw-morgraig]]"),
    ("## Llywelyn ap Gruffudd and the Red Earl",
     "## Llywelyn ap Gruffudd a’r Iarll Coch"),
    ("In the years when Llywelyn ap Gruffudd, Prince of Wales, held Brecknock, the upland lords around the upper Taff turned to him. Lloyd thought it was for too much favour to Llywelyn that Gruffudd ap Rhys, the last of the ruling house of Senghennydd, was seized at Cardiff at the start of 1267 and sent across the sea to Kilkenny in Ireland.[[cite:cb14-lloyd-senghenydd]]",
     "Yn y blynyddoedd pan ddaliai Llywelyn ap Gruffudd, Tywysog Cymru, Frycheiniog, troes arglwyddi’r ucheldir o amgylch Taf uchaf ato ef. Credai Lloyd mai am ffafrio Llywelyn yn ormodol y daliwyd Gruffudd ap Rhys, olaf llinach reoli Senghennydd, yng Nghaerdydd ddechrau 1267 a’i anfon dros y môr i Kilkenny yn Iwerddon.[[cite:cb14-lloyd-senghenydd]]"),
    ("Early in 1268 Gilbert de Clare, the Red Earl of Gloucester, began his huge castle at Caerphilly to bar the way to the lowlands. That autumn the prince and the earl agreed to put their claims to arbiters, and in the meantime Llywelyn was allowed to keep Senghennydd north of the Caeach.[[cite:cb14-lloyd-senghenydd,cp-lom-130]] In October 1270 war broke out again, and Llywelyn destroyed the rising towers of Caerphilly.[[cite:cb14-lloyd-senghenydd]] The next year the earl, undaunted, began to build again.[[cite:cb14-lloyd-senghenydd]] He even excused himself from going on crusade, because his lands on the Welsh border were, he said, strongly attacked by the Welsh, the country laid waste and the castles levelled with the ground.[[cite:cp-lom-130]]",
     "Yn gynnar yn 1268 dechreuodd Gilbert de Clare, Iarll Coch Caerloyw, ei gastell anferth yng Nghaerffili i gau’r ffordd i’r iseldir. Yr hydref hwnnw cytunodd y tywysog a’r iarll i roi eu hawliau gerbron cymrodeddwyr, ac yn y cyfamser cafodd Llywelyn gadw Senghennydd i’r gogledd o Gaeach.[[cite:cb14-lloyd-senghenydd,cp-lom-130]] Yn Hydref 1270 torrodd rhyfel allan eto, a dinistriodd Llywelyn dyrau Caerffili a oedd ar eu codi.[[cite:cb14-lloyd-senghenydd]] Y flwyddyn ganlynol dechreuodd yr iarll, yn ddiofn, godi eto.[[cite:cb14-lloyd-senghenydd]] Esgusododd ei hun hyd yn oed rhag mynd ar groesgad, am fod ei diroedd ar y ffin Gymreig, meddai, dan ymosodiad cryf gan y Cymry, y wlad wedi’i hanrheithio a’r cestyll wedi’u bwrw i’r llawr.[[cite:cp-lom-130]]"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("-> place-caerffili.html | Caerphilly Castle, the Red Earl’s great fortress",
     "-> place-caerffili.html | Castell Caerffili, caer fawr yr Iarll Coch"),
    ("## A Castle Without a Builder’s Name",
     "## Castell Heb Enw ei Adeiladydd"),
    ("No surviving record names the builder of Castell Morgraig. Cadw thinks it was built in the mid thirteenth century, in exactly these years of struggle over Senghennydd, and that it may never have been finished.[[cite:cb14-cadw-morgraig]]",
     "Nid oes cofnod sydd wedi goroesi yn enwi adeiladydd Castell Morgraig. Cred Cadw iddo gael ei godi ganol y drydedd ganrif ar ddeg, yn union ym mlynyddoedd hyn y frwydr am Senghennydd, ac efallai na orffennwyd ef erioed.[[cite:cb14-cadw-morgraig]]"),
    ("In the 1920s the Cardiff doctor and historian D. R. Paterson noted that old documents mention a Castell Kibur, the castle of the district of Kibbor north of Cardiff, and that some had suggested it was Castell Morgraig. He pointed out, though, that the stone ruin was no older than the thirteenth century, and thought an earthwork on the point of the Wenallt, the western end of Cefn Onn, a likelier place.[[cite:cb14-cns-kibur]]",
     "Yn y 1920au nododd y meddyg a’r hanesydd o Gaerdydd D. R. Paterson fod hen ddogfennau’n sôn am Gastell Kibur, castell ardal Cibwr i’r gogledd o Gaerdydd, a bod rhai wedi awgrymu mai Castell Morgraig oedd hwnnw. Ond nododd nad oedd yr adfail carreg yn hŷn na’r drydedd ganrif ar ddeg, a thybiai mai gwrthglawdd ar drwyn y Wenallt, pen gorllewinol Cefn Onn, oedd y lle mwyaf tebygol.[[cite:cb14-cns-kibur]]"),
    ("The name Kibbor itself pointed to high ground: an early charter speaks of lands lying ‘under Kibur’, and the ridge above Cardiff was known in its eastern part as Craig Llanishen and in its western part as Craig Kibbor.[[cite:cb14-cns-kibur]] Samuel Lewis, in 1849, knew the ruin as Castell Morgrais, and counted it among the three ruined castles of the great parish of Eglwysilan, with Caerphilly and Castell Coch.[[cite:cb14-lewis-eglwysilan]]",
     "Cyfeiriai’r enw Cibwr ei hun at dir uchel: mae siarter gynnar yn sôn am diroedd ‘dan Gibwr’, ac adwaenid y grib uwchben Caerdydd yn ei rhan ddwyreiniol fel Craig Llanisien ac yn ei rhan orllewinol fel Craig Cibwr.[[cite:cb14-cns-kibur]] Roedd Samuel Lewis, yn 1849, yn adnabod yr adfail fel Castell Morgrais, a’i gyfrif ymhlith tri chastell adfeiliedig plwyf mawr Eglwysilan, gyda Chaerffili a Chastell Coch.[[cite:cb14-lewis-eglwysilan]]"),
    ("-> place-castell-coch.html | Castell Coch, the red castle above the Taff",
     "-> place-castell-coch.html | Castell Coch, y castell coch uwchben Taf"),
    ("## The Dig of 1903",
     "## Cloddio 1903"),
    ("In 1903 the Cardiff Naturalists’ Society found and explored the castle on Thornhill. John Ward, curator of the Welsh Museum in Cardiff, who had already written up the society’s digging at the Roman fort of Gelligaer, published his account of the work in the society’s Transactions in 1905, as ‘Castell Morgraig: the situation, exploration, and remains’.[[cite:cb14-cns-ward]]",
     "Yn 1903 darganfu ac archwiliodd Cymdeithas Naturiaethwyr Caerdydd y castell ar y Ddraenen. Cyhoeddodd John Ward, curadur yr Amgueddfa Gymreig yng Nghaerdydd, a oedd eisoes wedi ysgrifennu hanes cloddio’r gymdeithas yng nghaer Rufeinig Gelli-gaer, ei adroddiad ar y gwaith yn Transactions y gymdeithas yn 1905, dan y teitl ‘Castell Morgraig: the situation, exploration, and remains’.[[cite:cb14-cns-ward]]"),
    ("The Cardiff historian John Stuart Corbett gathered the written evidence in the same volume, and in 1906 the papers were printed together in Cardiff as Castell Morgraig in the County of Glamorgan, by John Ward, J. W. Rodger and John Stuart Corbett.[[cite:cb14-cns-ward]]",
     "Casglodd yr hanesydd o Gaerdydd John Stuart Corbett y dystiolaeth ysgrifenedig yn yr un gyfrol, ac yn 1906 argraffwyd y papurau gyda’i gilydd yng Nghaerdydd fel Castell Morgraig in the County of Glamorgan, gan John Ward, J. W. Rodger a John Stuart Corbett.[[cite:cb14-cns-ward]]"),
    ("## The Plan of the Castle",
     "## Cynllun y Castell"),
    ("What the diggers uncovered was a walled court of five sides, about 40 metres across. Towers stood at four of its angles, and on the east side was a keep.[[cite:cb14-cadw-morgraig]]",
     "Yr hyn a ddatgelodd y cloddwyr oedd cwrt muriog pumochrog, tua 40 metr ar draws. Safai tyrau ar bedair o’i gonglau, ac ar yr ochr ddwyreiniol roedd gorthwr.[[cite:cb14-cadw-morgraig]]"),
    ("Cadw judges the ruin well preserved, with every likelihood that buried walls and the layers of its daily life survive within and around it, waiting to tell more.[[cite:cb14-cadw-morgraig]]",
     "Barna Cadw fod yr adfail mewn cyflwr da, a phob tebygrwydd bod muriau claddedig a haenau o’i fywyd bob dydd wedi goroesi ynddo ac o’i amgylch, yn aros i ddweud mwy.[[cite:cb14-cadw-morgraig]]"),
    ("## Llywelyn Bren at Morgraig",
     "## Llywelyn Bren ym Morgraig"),
    ("Castell Morgraig’s moment in the chronicles came in the rising of Llywelyn Bren. He was a man of culture and learning, with wide lands in Senghennydd and Meisgyn, ‘a great man and powerful in his own country’, and very probably the son of that Gruffudd ap Rhys who had been sent to Ireland in 1267, and so a great-grandson of Ifor Bach.[[cite:g19-dwb-bren]]",
     "Daeth awr Castell Morgraig yn y croniclau yng ngwrthryfel Llywelyn Bren. Gŵr diwylliedig a dysgedig ydoedd, â thiroedd eang yn Senghennydd a Meisgyn, ‘gŵr mawr a nerthol yn ei wlad’, ac yn fab, yn ôl pob tebyg, i’r Gruffudd ap Rhys hwnnw a anfonwyd i Iwerddon yn 1267, ac felly’n or-ŵyr i Ifor Bach.[[cite:g19-dwb-bren]]"),
    ("Llywelyn had held office under Gilbert de Clare, the last of the Red Earl’s line. When Gilbert died in 1314, Payn de Turberville of Coity was made keeper of Glamorgan in 1315; Llywelyn lost his office and found no fair hearing from Edward II. Fearing treachery, he went home in secret early in 1316.[[cite:g19-dwb-bren]]",
     "Bu Llywelyn yn dal swydd dan Gilbert de Clare, yr olaf o linach yr Iarll Coch. Pan fu farw Gilbert yn 1314, gwnaed Payn de Turberville o Goety yn geidwad Morgannwg yn 1315; collodd Llywelyn ei swydd ac ni chafodd wrandawiad teg gan Edward II. Gan ofni brad, aeth adref yn ddirgel yn gynnar yn 1316.[[cite:g19-dwb-bren]]"),
    ("In January 1316 he raised the men of the hills and laid siege to Caerphilly Castle.[[cite:g31-ogs-bren,g19-dwb-bren]] In March the Earl of Hereford met the Welsh at Castell Morgraig, five miles north of Cardiff, and Llywelyn lifted the siege and drew back to the north.[[cite:g31-ogs-bren]] The rising had lasted only a few weeks, but it had swept across the Vale and struck at several strongholds.[[cite:g19-dwb-bren]]",
     "Yn Ionawr 1316 cododd wŷr y bryniau a gosod gwarchae ar Gastell Caerffili.[[cite:g31-ogs-bren,g19-dwb-bren]] Ym mis Mawrth wynebodd Iarll Henffordd y Cymry yng Nghastell Morgraig, bum milltir i’r gogledd o Gaerdydd, a chododd Llywelyn y gwarchae a chilio tua’r gogledd.[[cite:g31-ogs-bren]] Ychydig wythnosau yn unig a barhaodd y gwrthryfel, ond roedd wedi ysgubo ar draws y Fro a tharo sawl cadarnle.[[cite:g19-dwb-bren]]"),
    ("When he saw that the fight was lost, he gave himself up at Ystradfellte and asked that he alone be punished, not his followers; his surrender was so noble that it won the admiration of a chronicler who was no Welshman.[[cite:g31-ogs-bren,g19-dwb-bren]] Later Hugh Despenser the Younger took him to Cardiff Castle and had him put to death, and he was buried near the castle at the Grey Friars. Before that he was held at Brecon, and from July 1316 to June 1317 in the Tower of London. His killing was among the charges later brought against the Despensers, and in 1327 his six sons won back the lands of Senghennydd.[[cite:g31-ogs-bren,g19-dwb-bren]]",
     "Pan welodd fod y frwydr ar ben, ildiodd yn Ystradfellte a gofyn mai ef yn unig a gâi ei gosbi, nid ei ddilynwyr; roedd ei ildio mor urddasol nes ennyn edmygedd croniclydd nad oedd yn Gymro.[[cite:g31-ogs-bren,g19-dwb-bren]] Yn ddiweddarach aeth Hugh Despenser yr Ieuaf ag ef i Gastell Caerdydd a’i roi i farwolaeth, a chladdwyd ef ger y castell yn y Brodyr Llwydion. Cyn hynny bu’n garcharor yn Aberhonddu, ac o Orffennaf 1316 hyd Fehefin 1317 yn Nhŵr Llundain. Roedd ei ladd ymhlith y cyhuddiadau a ddygwyd wedyn yn erbyn y Despenseriaid, ac yn 1327 enillodd ei chwe mab diroedd Senghennydd yn ôl.[[cite:g31-ogs-bren,g19-dwb-bren]]"),
    ("-> person-llywelyn-bren.html | Llywelyn Bren, lord of Senghennydd",
     "-> person-llywelyn-bren.html | Llywelyn Bren, arglwydd Senghennydd"),
    ("-> event-llywelyn-bren-rises.html | The rising of Llywelyn Bren, 1316",
     "-> event-llywelyn-bren-rises.html | Gwrthryfel Llywelyn Bren, 1316"),
    ("## Morgraig Today",
     "## Morgraig Heddiw"),
    ("Castell Morgraig is a scheduled monument, protected by law for what it can still teach about how medieval people defended themselves and lived.[[cite:cb14-cadw-morgraig]] From its ridge it still looks out over the Cardiff plain, the same view that the lords of Senghennydd and the lords of Cardiff once watched across their uneasy border.",
     "Mae Castell Morgraig yn heneb gofrestredig, wedi’i diogelu gan y gyfraith am yr hyn y gall ei ddysgu o hyd am sut yr oedd pobl yr Oesoedd Canol yn amddiffyn eu hunain ac yn byw.[[cite:cb14-cadw-morgraig]] O’i grib mae’n dal i edrych dros wastadedd Caerdydd, yr un olygfa ag a wyliai arglwyddi Senghennydd ac arglwyddi Caerdydd unwaith ar draws eu ffin anesmwyth."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-cardiff-castle.html | Cardiff Castle, where Ifor Bach climbed the walls",
     "-> place-cardiff-castle.html | Castell Caerdydd, lle dringodd Ifor Bach y muriau"),
    ("-> place-morlais-castle.html | Morlais Castle, the Red Earl’s castle at the head of Senghennydd",
     "-> place-morlais-castle.html | Castell Morlais, castell yr Iarll Coch ym mhen Senghennydd"),
])


# ================================================================ Morlais Castle
LONG["morlais-castle"] = _two([
    ("High on a limestone ridge north of Merthyr Tydfil stand the ruins of Morlais Castle, the last and loneliest of the castles that Gilbert de Clare raised to hold the uplands of Glamorgan. It was a castle born in a quarrel. The ground it stood on set two of the greatest lords of the March at war, sent both of them to prison, and in 1294 the castle fell to the Cymry who rose against the earl.[[cite:cb14-cadw-morlais,cb14-clark-morlais,cp-morris-1294]]",
     "Yn uchel ar grib galchfaen i’r gogledd o Ferthyr Tudful saif adfeilion Castell Morlais, yr olaf a’r unicaf o’r cestyll a gododd Gilbert de Clare i ddal ucheldir Morgannwg. Castell a anwyd mewn cweryl ydoedd. Gyrrodd y tir y safai arno ddau o arglwyddi mwyaf y Mers i ryfel, anfonodd y ddau i garchar, ac yn 1294 syrthiodd y castell i’r Cymry a gododd yn erbyn yr iarll.[[cite:cb14-cadw-morlais,cb14-clark-morlais,cp-morris-1294]]"),
    ("|| Stands | On a limestone ridge above the Taf Fechan, north of Merthyr Tydfil[[cite:cb14-clark-morlais]]",
     "|| Saif | Ar grib galchfaen uwchben Taf Fechan, i’r gogledd o Ferthyr Tudful[[cite:cb14-clark-morlais]]"),
    ("|| Begun | 1288, by Gilbert de Clare, Earl of Gloucester[[cite:cb14-cadw-morlais]]",
     "|| Dechreuwyd | 1288, gan Gilbert de Clare, Iarll Caerloyw[[cite:cb14-cadw-morlais]]"),
    ("|| Size | A court about 140 yards by 60, within a ditch cut from the rock[[cite:cb14-clark-morlais]]",
     "|| Maint | Cwrt tua 140 llath wrth 60, o fewn ffos wedi’i naddu o’r graig[[cite:cb14-clark-morlais]]"),
    ("|| Taken | 1294, in the Welsh rising[[cite:cb14-cadw-morlais,cp-morris-1294]]",
     "|| Cipiwyd | 1294, yn y gwrthryfel Cymreig[[cite:cb14-cadw-morlais,cp-morris-1294]]"),
    ("|| Protected | A scheduled monument[[cite:cb14-cadw-morlais]]",
     "|| Diogelir | Heneb gofrestredig[[cite:cb14-cadw-morlais]]"),
    ("## A Ridge Above the Taff",
     "## Crib uwchben Taf"),
    ("The castle takes its name from the Morlais brook, which rises a little to the north-east and, after taking in the Dowlais, flows into the Taff at Merthyr.[[cite:cb14-clark-morlais]] It stands on the edge of a broad platform of limestone, about 470 feet above the Taf Fechan, which runs below through a steep and narrow gorge of great beauty. That gorge was the old boundary between Brycheiniog and Morgannwg, as it was later between the counties of Brecon and Glamorgan.[[cite:cb14-clark-morlais]]",
     "Mae’r castell yn cael ei enw o nant Morlais, sy’n codi ychydig i’r gogledd-ddwyrain ac, wedi derbyn y Dowlais, yn llifo i Daf ym Merthyr.[[cite:cb14-clark-morlais]] Saif ar ymyl llwyfan eang o galchfaen, tua 470 troedfedd uwchben Taf Fechan, sy’n rhedeg islaw trwy geunant serth a chul o harddwch mawr. Y ceunant hwnnw oedd yr hen ffin rhwng Brycheiniog a Morgannwg, fel y bu wedyn rhwng siroedd Brycheiniog a Morgannwg.[[cite:cb14-clark-morlais]]"),
    ("From the ridge the castle looks over much of the upper Taff and the basin of Merthyr. The old trackway of Heol Adda, the shortest road from Gelligaer and Merthyr to Brecon, passed half a mile to the north-east and lay wholly under its eye.[[cite:cb14-clark-morlais]] The site is strong on the north and west, where the rock falls steeply, and open on the east and south.[[cite:cb14-clark-morlais]]",
     "O’r grib mae’r castell yn edrych dros lawer o Daf uchaf a basn Merthyr. Âi hen lwybr Heol Adda, y ffordd fyrraf o Gelli-gaer a Merthyr i Aberhonddu, heibio hanner milltir i’r gogledd-ddwyrain, a’r cyfan dan ei lygad.[[cite:cb14-clark-morlais]] Mae’r safle’n gryf ar y gogledd a’r gorllewin, lle mae’r graig yn disgyn yn serth, ac yn agored ar y dwyrain a’r de.[[cite:cb14-clark-morlais]]"),
    ("## The Lands of Ifor Bach",
     "## Tiroedd Ifor Bach"),
    ("This was Welsh land. The hills of Senghennydd had been held by Ifor Bach, who in 1158 carried off the Earl of Gloucester from Cardiff Castle, and his descendants long kept property about Merthyr and Morlais.[[cite:cf-morgan-ivor]] Lewis heard it said that Ifor himself had held a fortress here, and that from it he made his famous descent on Cardiff, forcing the earl to keep the old customs of the country and the laws of Hywel Dda.[[cite:cb14-lewis-merthyr,f11c-lewis-merthyr]]",
     "Tir Cymreig oedd hwn. Daliwyd bryniau Senghennydd gan Ifor Bach, a ddygodd Iarll Caerloyw o Gastell Caerdydd yn 1158, a chadwodd ei ddisgynyddion eiddo o amgylch Merthyr a Morlais am amser hir.[[cite:cf-morgan-ivor]] Clywodd Lewis ddweud fod Ifor ei hun wedi dal caer yma, ac mai oddi yma y disgynnodd yn enwog ar Gaerdydd, gan orfodi’r iarll i gadw hen arferion y wlad a chyfreithiau Hywel Dda.[[cite:cb14-lewis-merthyr,f11c-lewis-merthyr]]"),
    ("-> person-ifor-bach.html | Ifor Bach, lord of Senghennydd",
     "-> person-ifor-bach.html | Ifor Bach, arglwydd Senghennydd"),
    ("G. T. Clark, the great Victorian historian of Glamorgan, found that the site of Morlais had been taken from a lord named Llywelyn ap Gruffudd, of the line of Ifor Bach and forefather of the Lewises of the Van. He thought that Ifor’s raid on Cardiff was what led, a century later, to the building of the tower at Whitchurch, Castell Coch and Morlais, all on the lands of Ifor’s heirs.[[cite:cb14-clark-lom,cf-morgan-ivor]]",
     "Canfu G. T. Clark, hanesydd mawr Morgannwg yn oes Victoria, fod safle Morlais wedi’i gipio oddi ar arglwydd o’r enw Llywelyn ap Gruffudd, o linach Ifor Bach a chyndad teulu Lewis y Fan. Tybiai mai cyrch Ifor ar Gaerdydd a arweiniodd, ganrif yn ddiweddarach, at godi’r tŵr yn yr Eglwys Newydd, Castell Coch a Morlais, i gyd ar diroedd etifeddion Ifor.[[cite:cb14-clark-lom,cf-morgan-ivor]]"),
    ("## Gilbert de Clare Builds",
     "## Gilbert de Clare yn Adeiladu"),
    ("Gilbert de Clare, the Red Earl of Gloucester and lord of Glamorgan, had taken Senghennydd from its Welsh lords, and to hold it he built a chain of strongholds: the great fortress of Caerphilly, Castell Coch at the gorge of the Taff, a round tower at Whitchurch and, a few years later, Morlais, ‘a castle small in area but strong, and guarded by a ditch quarried with immense labour out of the limestone rock’.[[cite:cb14-clark-lom]]",
     "Roedd Gilbert de Clare, Iarll Coch Caerloyw ac arglwydd Morgannwg, wedi cymryd Senghennydd oddi ar ei harglwyddi Cymreig, ac i’w dal cododd gadwyn o gadarnleoedd: caer fawr Caerffili, Castell Coch wrth geunant Taf, tŵr crwn yn yr Eglwys Newydd ac, ychydig flynyddoedd wedyn, Forlais, ‘castell bach ei arwynebedd ond cryf, a warchodid gan ffos a gloddiwyd â llafur aruthrol o’r graig galchfaen’.[[cite:cb14-clark-lom]]"),
    ("Cadw dates the start of work to 1288, on land in Senghennydd Uwch Caeach that the earl had newly taken into his own hands. Humphrey de Bohun, Earl of Hereford and lord of Brecon, his neighbour across the gorge, saw the castle as a provocation.[[cite:cb14-cadw-morlais]]",
     "Mae Cadw’n dyddio dechrau’r gwaith i 1288, ar dir yn Senghennydd Uwch Caeach yr oedd yr iarll newydd ei gymryd i’w ddwylo ei hun. Gwelai Humphrey de Bohun, Iarll Henffordd ac arglwydd Brycheiniog, ei gymydog dros y ceunant, y castell yn bryfocio.[[cite:cb14-cadw-morlais]]"),
    ("-> place-caerffili.html | Caerphilly Castle, the Red Earl’s great fortress",
     "-> place-caerffili.html | Castell Caerffili, caer fawr yr Iarll Coch"),
    ("-> place-castell-coch.html | Castell Coch, the red castle above the Taff",
     "-> place-castell-coch.html | Castell Coch, y castell coch uwchben Taf"),
    ("Clark saw why such a castle was wanted. The lowlands were guarded by the lord’s castles of Cardiff, Llantrisant and Kenfig and by many smaller ones, but the Welsh of the hills could come down fast, choose where to strike, and be gone again by paths no heavily armed Norman could follow. Morlais, at the head of the valleys, was placed to cut them off on their way home.[[cite:cb14-clark-morlais]]",
     "Gwelai Clark pam yr oedd angen castell o’r fath. Gwarchodid yr iseldir gan gestyll yr arglwydd yng Nghaerdydd, Llantrisant a Chynffig a chan lawer o rai llai, ond gallai Cymry’r bryniau ddisgyn yn gyflym, dewis ble i daro, a diflannu eto ar hyd llwybrau na allai’r un Norman trwm ei arfau eu dilyn. Gosodwyd Morlais, ym mhen y cymoedd, i’w torri i ffwrdd ar eu ffordd adref.[[cite:cb14-clark-morlais]]"),
    ("## Two Earls at War",
     "## Dau Iarll yn Rhyfela"),
    ("On 26 June 1289 Hereford complained that Gloucester had built a castle on his land and gathered armed men. Gloucester said the castle stood inside his own border; Hereford said it stood beyond it.[[cite:cb14-clark-lom]] Edward I ordered both earls to keep the peace, and in Parliament on 25 January 1290 he gave them a formal command to stop fighting.[[cite:cb14-clark-morlais,cb14-clark-lom]]",
     "Ar 26 Mehefin 1289 cwynodd Henffordd fod Caerloyw wedi codi castell ar ei dir a chasglu gwŷr arfog. Dywedai Caerloyw fod y castell o fewn ei ffin ei hun; dywedai Henffordd ei fod y tu hwnt iddi.[[cite:cb14-clark-lom]] Gorchmynnodd Edward I i’r ddau iarll gadw’r heddwch, ac yn y Senedd ar 25 Ionawr 1290 rhoddodd orchymyn ffurfiol iddynt roi’r gorau i ymladd.[[cite:cb14-clark-morlais,cb14-clark-lom]]"),
    ("The two earls were close, which made the quarrel all the more bitter. Gloucester was the elder and had once been Hereford’s guardian, and in the middle of the dispute, on 29 April 1290, he married Joan, the king’s own daughter, while Hereford’s wife was a kinswoman of the queen.[[cite:cb14-clark-morlais]]",
     "Roedd y ddau iarll yn agos, ac roedd hynny’n gwneud y cweryl yn chwerwach fyth. Caerloyw oedd yr hynaf a bu unwaith yn warcheidwad i Henffordd, ac yng nghanol yr anghydfod, ar 29 Ebrill 1290, priododd Joan, merch y brenin ei hun, tra oedd gwraig Henffordd yn perthyn i’r frenhines.[[cite:cb14-clark-morlais]]"),
    ("They did not stop. Three times in 1290, on 3 February, 5 June and 27 November, the Earl of Gloucester’s men rode into Brecknock with his banner flying, led by his captains William de Valers, Richard le Fleming and Stephen de Cappenore. They drove home 1,070 head of cattle and fifty horses, with sheep, goats and pigs past counting, wasted the land and killed several people.[[cite:cb14-clark-morlais]]",
     "Ni roesant y gorau iddi. Deirgwaith yn 1290, ar 3 Chwefror, 5 Mehefin a 27 Tachwedd, marchogodd gwŷr Iarll Caerloyw i Frycheiniog a’i faner ar led, dan arweiniad ei gapteiniaid William de Valers, Richard le Fleming a Stephen de Cappenore. Gyrasant adref 1,070 o wartheg a hanner cant o geffylau, gyda defaid, geifr a moch dirifedi, difrodi’r tir a lladd sawl un.[[cite:cb14-clark-morlais]]"),
    ("Others joined in for their own gain, burning a house and the church of Penderyn and robbing the church of its chalice; the earl and his captains were not charged with that.[[cite:cb14-clark-morlais]] Hereford’s men struck back. In July 1291 his bailiff and retainers seized Gloucester’s plough oxen on the disputed ground, killing some of the herdsmen, and lodged the beasts in Brecon Castle; in August, after a night raid by Gloucester’s men, they chased them three leagues back into Glamorgan and drove off more cattle.[[cite:cb14-clark-morlais]]",
     "Ymunodd eraill er eu budd eu hunain, gan losgi tŷ ac eglwys Penderyn a dwyn caregl yr eglwys; ni chyhuddwyd yr iarll na’i gapteiniaid o hynny.[[cite:cb14-clark-morlais]] Trawodd gwŷr Henffordd yn ôl. Yng Ngorffennaf 1291 cipiodd ei feili a’i ddeiliaid ychen aradr Caerloyw ar y tir dadleuol, gan ladd rhai o’r bugeiliaid, a chadw’r anifeiliaid yng Nghastell Aberhonddu; yn Awst, wedi cyrch nos gan wŷr Caerloyw, erlidiasant hwy dair lîg yn ôl i Forgannwg a gyrru rhagor o wartheg ymaith.[[cite:cb14-clark-morlais]]"),
    ("Clark noticed that Hereford’s captains were men of the country, Hywel Fychan and Hywel ap Trahaearn among them, while Gloucester’s affairs were in the hands of strangers to the soil.[[cite:cb14-clark-morlais]]",
     "Sylwodd Clark mai gwŷr y wlad oedd capteiniaid Henffordd, Hywel Fychan a Hywel ap Trahaearn yn eu plith, tra oedd materion Caerloyw yn nwylo dieithriaid i’r tir.[[cite:cb14-clark-morlais]]"),
    ("## The King’s Judgement",
     "## Dyfarniad y Brenin"),
    ("Edward saw his chance to curb the power of the Marcher lords. He sent a commission to Brecknock in March 1291. When the great lords of the March were told to swear as jurors, every one of them refused, saying that their ancestors had never known such an oath except in matters of March custom.[[cite:cb14-clark-morlais]] The king then took the case himself, and heard it at Abergavenny around Michaelmas 1291.[[cite:cb14-clark-morlais]]",
     "Gwelodd Edward ei gyfle i ffrwyno grym arglwyddi’r Mers. Anfonodd gomisiwn i Frycheiniog ym Mawrth 1291. Pan ddywedwyd wrth fawrion y Mers am dyngu fel rheithwyr, gwrthododd pob un ohonynt, gan ddweud na wyddai eu hynafiaid am y fath lw ond ym materion arfer y Mers.[[cite:cb14-clark-morlais]] Yna cymerodd y brenin yr achos ei hun, a’i wrando yn y Fenni tua Gŵyl Fihangel 1291.[[cite:cb14-clark-morlais]]"),
    ("Gloucester argued every point he could. He said there had been no time to warn his scattered men between the king’s order and the first raid, that the king himself had held his lands at the time of the second, and that a new grant of his lands had cancelled the order before the third. Each plea was overruled.[[cite:cb14-clark-morlais]]",
     "Dadleuodd Caerloyw bob pwynt a allai. Dywedodd nad oedd amser i rybuddio’i wŷr gwasgaredig rhwng gorchymyn y brenin a’r cyrch cyntaf, mai’r brenin ei hun a ddaliai ei diroedd adeg yr ail, ac i rodd newydd o’i diroedd ddileu’r gorchymyn cyn y trydydd. Gwrthodwyd pob dadl.[[cite:cb14-clark-morlais]]"),
    ("On 17 January 1292, at Westminster, sentence was given. Both earls were sent to prison and their Welsh lordships were declared forfeit for life; they bought them back with fines of 10,000 marks for Gloucester and 1,000 for Hereford.[[cite:cb14-clark-morlais,cb14-cadw-morlais]] Clark called it one of the most important events in the history of the Welsh March, a trial pressed by Edward to break the great, ill-defined power of the Marcher lords.[[cite:cb14-clark-morlais]]",
     "Ar 17 Ionawr 1292, yn San Steffan, rhoddwyd y ddedfryd. Anfonwyd y ddau iarll i garchar a chyhoeddi eu harglwyddiaethau Cymreig yn fforffed am oes; prynasant hwy’n ôl â dirwyon o 10,000 o farciau i Gaerloyw a 1,000 i Henffordd.[[cite:cb14-clark-morlais,cb14-cadw-morlais]] Galwodd Clark ef yn un o’r digwyddiadau pwysicaf yn hanes y Mers, prawf a wthiwyd gan Edward i dorri grym mawr, amhendant arglwyddi’r Mers.[[cite:cb14-clark-morlais]]"),
    ("The captains who had led the raids were let off lightly with fines, on the plea that their lords had never warned them of the king’s order.[[cite:cb14-clark-morlais]] As for the border that started it all, nothing more is heard of it. Clark noticed that near Morlais the county boundary still leaves the clear line of the Taf Fechan and wanders over the open mountain, and that until his own day the lords on either side went on disputing where it ran.[[cite:cb14-clark-morlais]]",
     "Cafodd y capteiniaid a arweiniodd y cyrchoedd eu gollwng yn ysgafn â dirwyon, ar y ple na rybuddiodd eu harglwyddi hwy am orchymyn y brenin.[[cite:cb14-clark-morlais]] Am y ffin a ddechreuodd y cyfan, ni chlywir dim mwy amdani. Sylwodd Clark fod ffin y sir ger Morlais yn dal i adael llinell glir Taf Fechan a chrwydro dros y mynydd agored, a bod yr arglwyddi o boptu iddi wedi parhau i ddadlau ble y rhedai hyd ei ddyddiau ef ei hun.[[cite:cb14-clark-morlais]]"),
    ("## The Rising of 1294",
     "## Gwrthryfel 1294"),
    ("Two years later Wales rose. In the autumn of 1294, in the rising led in the north by Madog ap Llywelyn, Glamorgan, quiet in every earlier war, rose too, under a leader named Morgan, whose forefathers had lost their lands to the Clares.[[cite:t1c-morris-south,cb14-cadw-morlais]] Morgan declared that he was in arms only against the Earl of Gloucester, not against the king. He drove the earl clean out of his lands and took Morlais Castle.[[cite:cp-morris-1294,t1c-morris-south,cb14-cadw-morlais]]",
     "Ddwy flynedd wedyn cododd Cymru. Yn hydref 1294, yn y gwrthryfel a arweiniwyd yn y gogledd gan Fadog ap Llywelyn, cododd Morgannwg hefyd, a fu’n dawel ym mhob rhyfel cynt, dan arweinydd o’r enw Morgan, a’i hynafiaid wedi colli eu tiroedd i’r Clariaid.[[cite:t1c-morris-south,cb14-cadw-morlais]] Datganodd Morgan mai yn erbyn Iarll Caerloyw yn unig yr oedd dan arfau, nid yn erbyn y brenin. Gyrrodd yr iarll yn llwyr o’i diroedd a chipio Castell Morlais.[[cite:cp-morris-1294,t1c-morris-south,cb14-cadw-morlais]]"),
    ("-> person-morgan-ap-maredudd.html | Morgan ap Maredudd, who took Morlais in 1294",
     "-> person-morgan-ap-maredudd.html | Morgan ap Maredudd, a gipiodd Forlais yn 1294"),
    ("-> event-madog-ap-llywelyns-revolt.html | The rising of Madog ap Llywelyn, 1294",
     "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn, 1294"),
    ("In June 1295 Edward I came south through Wales, from Cardigan to Dryslwyn and on to Merthyr, where he stayed between the 12th and the 15th; from there, Clark thought, he must have visited Morlais. A chronicler wrote that the king went right through Wales to the castle of Morlais and took all the Welshmen of the earl’s lordship into his own peace, against the earl’s will, and gave them a keeper of his own.[[cite:cb14-clark-lom1295,cp-morris-1294]] So the king took the men of Glamorgan under his own protection, against their lord. Gilbert de Clare died at Monmouth that December.[[cite:cb14-clark-lom1295]]",
     "Ym Mehefin 1295 daeth Edward I tua’r de trwy Gymru, o Aberteifi i Ddryslwyn ac ymlaen i Ferthyr, lle’r arhosodd rhwng y 12fed a’r 15fed; oddi yno, tybiai Clark, mae’n rhaid iddo ymweld â Morlais. Ysgrifennodd croniclydd fod y brenin wedi mynd trwy Gymru gyfan at gastell Morlais a derbyn holl Gymry arglwyddiaeth yr iarll i’w heddwch ei hun, yn groes i ewyllys yr iarll, a rhoi ceidwad o’i ddewis ei hun iddynt.[[cite:cb14-clark-lom1295,cp-morris-1294]] Felly cymerodd y brenin wŷr Morgannwg dan ei nawdd ei hun, yn erbyn eu harglwydd. Bu farw Gilbert de Clare ym Mynwy y mis Rhagfyr hwnnw.[[cite:cb14-clark-lom1295]]"),
    ("## The Castle on the Ridge",
     "## Y Castell ar y Grib"),
    ("The plan of Morlais is simple. An oval court, about 140 yards from north to south and 60 from east to west, was closed by an embattled wall with five or six round towers, and ringed on the north, east and south by a ditch.[[cite:cb14-clark-morlais]] The only gate left is a narrow archway on the east, fit only for men on foot, between two small drum towers; a broader causeway at the south end probably led to a greater gate, now buried in the ruins.[[cite:cb14-clark-morlais]]",
     "Mae cynllun Morlais yn syml. Caewyd cwrt hirgrwn, tua 140 llath o’r gogledd i’r de a 60 o’r dwyrain i’r gorllewin, gan fur bylchog â phump neu chwech o dyrau crwn, a ffos o’i amgylch ar y gogledd, y dwyrain a’r de.[[cite:cb14-clark-morlais]] Yr unig borth sydd ar ôl yw bwa cul ar y dwyrain, digon i wŷr traed yn unig, rhwng dau dŵr drwm bach; mae’n debyg bod sarn letach ym mhen y de yn arwain at borth mwy, sydd bellach wedi’i gladdu yn yr adfeilion.[[cite:cb14-clark-morlais]]"),
    ("The towers at the north and south ends were about 20 metres across and would have ruled the skyline. Inside, the court was divided into an inner ward at the north, with traces of buildings that may have included a hall and a chapel, and an outer ward with a great water cistern cut from the rock.[[cite:cb14-cadw-morlais]]",
     "Roedd y tyrau ym mhen y gogledd a phen y de tua 20 metr ar draws, a byddent wedi teyrnasu ar y gorwel. Y tu mewn rhannwyd y cwrt yn ward fewnol yn y gogledd, ag olion adeiladau a allai gynnwys neuadd a chapel, a ward allanol â chronfa ddŵr fawr wedi’i naddu o’r graig.[[cite:cb14-cadw-morlais]]"),
    ("The jewel of Morlais is the lower room of the south tower. It is a twelve-sided chamber 28 feet across, with a central column that branches into twelve ribs to carry the vault. The ribs are of limestone, and the vault between them of a light, strong tufa from a spring on the Heol Adda road towards Pontsticill. It has no windows, and is entered by a tall pointed doorway 13 feet high.[[cite:cb14-clark-morlais]]",
     "Trysor Morlais yw ystafell isaf y tŵr deheuol. Siambr ddeuddeg ochr ydyw, 28 troedfedd ar draws, â cholofn ganol sy’n canghennu’n ddeuddeg asen i gario’r gromen. Calchfaen yw’r asennau, a thwffa ysgafn, cryf o ffynnon ar ffordd Heol Adda tua Phontsticill yw’r gromen rhyngddynt. Nid oes ffenestr ynddi, ac eir i mewn trwy ddrws pigfain tal 13 troedfedd o uchder.[[cite:cb14-clark-morlais]]"),
    ("Clark found it extremely elegant though quite plain, and Lewis described the same room in 1849, with its vault on a single pillar and its wall divided into twelve arched bays.[[cite:cb14-clark-morlais,cb14-lewis-merthyr]] The room above had fireplaces and a garderobe. Cadw records that the basement is still whole, though now capped in concrete.[[cite:cb14-clark-morlais,cb14-cadw-morlais]]",
     "Cafodd Clark hi’n hynod o gain er ei bod yn gwbl blaen, a disgrifiodd Lewis yr un ystafell yn 1849, â’i chromen ar un piler a’i mur wedi’i rannu’n ddeuddeg cilfach fwaog.[[cite:cb14-clark-morlais,cb14-lewis-merthyr]] Roedd lleoedd tân a geudy yn yr ystafell uwchben. Cofnoda Cadw fod y llawr isaf yn gyfan o hyd, er bod concrit drosto bellach.[[cite:cb14-clark-morlais,cb14-cadw-morlais]]"),
    ("A winding stair led to the upper room and on to the battlements, and seems to have ended below on a kind of drawbridge across the steps that went down to the vaulted room. The north tower at the other end of the court was plainer, a round shell 37 feet across, with a timber floor between its two storeys.[[cite:cb14-clark-morlais]]",
     "Arweiniai grisiau tro at yr ystafell uchaf ac ymlaen at y murfylchau, ac mae’n ymddangos iddynt orffen islaw ar fath o bont godi dros y grisiau a âi i lawr i’r ystafell gromennog. Roedd y tŵr gogleddol ym mhen arall y cwrt yn symlach, cragen gron 37 troedfedd ar draws, â llawr pren rhwng ei ddau lawr.[[cite:cb14-clark-morlais]]"),
    ("Near the middle of the court is a rough well, 27 feet square and 44 feet deep, though Clark doubted that water could be reached here at less than 400 feet. Beside it a stepped tank, 44 feet by 24, probably caught rain-water, and close by were an oval oven of limestone, the footings of the kitchen, and the heap of a smith’s forge.[[cite:cb14-clark-morlais]]",
     "Ger canol y cwrt mae ffynnon arw, 27 troedfedd sgwâr a 44 troedfedd o ddyfnder, er yr amheuai Clark a ellid cyrraedd dŵr yma o fewn 400 troedfedd. Wrth ei hochr roedd tanc grisiog, 44 troedfedd wrth 24, yn dal dŵr glaw yn ôl pob tebyg, a gerllaw roedd popty hirgrwn o galchfaen, sylfeini’r gegin a thomen gefail gof.[[cite:cb14-clark-morlais]]"),
    ("The ditch was quarried from the rock, about 40 feet broad, 14 deep and 370 yards long, and its stone went into the castle walls. With the ditch, the castle covered about four acres, and beyond it on the south lay a further court guarded by earthworks alone.[[cite:cb14-clark-morlais,cb14-cadw-morlais]]",
     "Naddwyd y ffos o’r graig, tua 40 troedfedd o led, 14 o ddyfnder a 370 llath o hyd, ac aeth ei cherrig i furiau’r castell. Gyda’r ffos, roedd y castell yn cwmpasu tua phedair erw, a thu hwnt iddi ar y de roedd cwrt arall a warchodid gan gloddiau yn unig.[[cite:cb14-clark-morlais,cb14-cadw-morlais]]"),
    ("## Finds and Diggers",
     "## Darganfyddiadau a Chloddwyr"),
    ("In 1833 Lady Charlotte Guest of Dowlais dug part of the castle, and in a nearby field a seal was found reading S. EINON FILI HOWEL GOR, the seal of Einion ap Hywel. Clark wondered whether the last word was ‘Goch’, the Red.[[cite:cb14-clark-morlais]] Silver pennies of Edward I turned up together, with one of a King Alexander of Scotland.[[cite:cb14-clark-morlais]]",
     "Yn 1833 cloddiodd yr Arglwyddes Charlotte Guest o Ddowlais ran o’r castell, ac mewn cae gerllaw cafwyd sêl yn darllen S. EINON FILI HOWEL GOR, sêl Einion ap Hywel. Tybiai Clark tybed ai ‘Goch’ oedd y gair olaf.[[cite:cb14-clark-morlais]] Daeth ceiniogau arian Edward I i’r golwg gyda’i gilydd, ac un o eiddo brenin o’r Alban o’r enw Alexander.[[cite:cb14-clark-morlais]]"),
    ("-> person-lady-charlotte-guest.html | Lady Charlotte Guest of Dowlais",
     "-> person-lady-charlotte-guest.html | Yr Arglwyddes Charlotte Guest o Ddowlais"),
    ("Later digging, for Clark’s plan, found the oven, the stairs of the two eastern towers and chambers in the walls, and many cut stones from doors and windows, all plainly chamfered.[[cite:cb14-clark-morlais]] From the way the rubble lay, Clark judged that the walls had been pulled down from the top rather than blown up, so the castle was probably deserted early; the antiquary Stephens thought it was never finished at all. Its plain details, Clark wrote, point to the close of the thirteenth century.[[cite:cb14-clark-morlais]]",
     "Cafodd cloddio diweddarach, ar gyfer cynllun Clark, hyd i’r popty, grisiau’r ddau dŵr dwyreiniol a siambrau yn y muriau, a llawer o gerrig nadd o ddrysau a ffenestri, i gyd â befel plaen.[[cite:cb14-clark-morlais]] O’r ffordd y gorweddai’r rwbel, barnai Clark i’r muriau gael eu tynnu i lawr o’r brig yn hytrach na’u chwythu, felly mae’n debyg i’r castell gael ei adael yn gynnar; credai’r hynafiaethydd Stephens na orffennwyd ef o gwbl. Mae ei fanylion plaen, ysgrifennodd Clark, yn cyfeirio at ddiwedd y drydedd ganrif ar ddeg.[[cite:cb14-clark-morlais]]"),
    ("## Ruin and Ironworks",
     "## Adfail a Gweithfeydd Haearn"),
    ("Cadw thinks the castle may have been abandoned soon after 1294.[[cite:cb14-cadw-morlais]] The Tudor traveller Leland wrote simply that ‘this castelle is in ruin and longith to the king’, and the brothers Buck later engraved it from the north-west, when much more of the keep stood than today.[[cite:cb14-clark-morlais]] Lewis was told that it was pulled down by Parliament’s forces in the Civil War.[[cite:cb14-lewis-merthyr]]",
     "Cred Cadw efallai i’r castell gael ei adael yn fuan wedi 1294.[[cite:cb14-cadw-morlais]] Ysgrifennodd y teithiwr Tuduraidd Leland yn syml fod ‘this castelle is in ruin and longith to the king’, ac yn ddiweddarach ysgythrodd y brodyr Buck ef o’r gogledd-orllewin, pan oedd llawer mwy o’r gorthwr yn sefyll nag sydd heddiw.[[cite:cb14-clark-morlais]] Dywedwyd wrth Lewis iddo gael ei dynnu i lawr gan luoedd y Senedd yn y Rhyfel Cartref.[[cite:cb14-lewis-merthyr]]"),
    ("In the age of iron, the works of Merthyr and Dowlais grew below the ridge, and the limestone platform of Morlais was quarried for the furnaces, so that one side of the castle became a cliff.[[cite:cb14-clark-morlais]] By 1849 Lewis found the ruin on a lofty hill in a desolate tract abounding with rabbits.[[cite:cb14-lewis-merthyr]]",
     "Yn oes yr haearn tyfodd gweithfeydd Merthyr a Dowlais islaw’r grib, a chwarelwyd llwyfan calchfaen Morlais i’r ffwrneisi, nes i un ochr o’r castell droi’n glogwyn.[[cite:cb14-clark-morlais]] Erbyn 1849 cafodd Lewis yr adfail ar fryn uchel mewn tir anial yn llawn cwningod.[[cite:cb14-lewis-merthyr]]"),
    ("-> town-merthyr-tydfil.html | Merthyr Tydfil, the iron town below the ridge",
     "-> town-merthyr-tydfil.html | Merthyr Tudful, y dref haearn islaw’r grib"),
    ("## Morlais Today",
     "## Morlais Heddiw"),
    ("Today the walls of Morlais are almost all fallen, and only the shape of the court, the rock-cut ditch and the vaulted room beneath the south tower can be made out. Cadw protects it as a scheduled monument, with a strong chance that much more lies buried.[[cite:cb14-cadw-morlais]] Stand on the ridge and the whole story is in view: the gorge that was a border, the valleys of the Cymry who rose in 1294, and the town of iron below.",
     "Heddiw mae muriau Morlais bron i gyd wedi syrthio, a dim ond siâp y cwrt, y ffos yn y graig a’r ystafell gromennog dan y tŵr deheuol y gellir eu gweld. Mae Cadw yn ei warchod yn heneb gofrestredig, gyda phob tebyg bod llawer mwy wedi’i gladdu.[[cite:cb14-cadw-morlais]] Safwch ar y grib ac mae’r holl hanes yn y golwg: y ceunant a fu’n ffin, cymoedd y Cymry a gododd yn 1294, a’r dref haearn islaw."),
    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-cyfarthfa-castle.html | Cyfarthfa Castle, the ironmaster’s castle at Merthyr",
     "-> place-cyfarthfa-castle.html | Castell Cyfarthfa, castell y meistr haearn ym Merthyr"),
    ("-> place-dowlais-ironworks.html | Dowlais Ironworks",
     "-> place-dowlais-ironworks.html | Gwaith Haearn Dowlais"),
    ("-> place-morgraig-castle.html | Castell Morgraig, on the southern edge of Senghennydd",
     "-> place-morgraig-castle.html | Castell Morgraig, ar ymyl ddeheuol Senghennydd"),
])
