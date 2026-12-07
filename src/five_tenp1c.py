"""Ten-minute top-ups, batch tenp1c (30 November 2026): nine Owain Glyndŵr and Llywelyn ap Gruffudd pages
brought up to a 10-minute read.

Conwy taken, Dolforwyn, Mynydd Hyddgen, Ruthin, the siege of Coity, the death at Cilmeri, Madog ap Llywelyn's
revolt, Owain sweeps the south and Prince of Wales. Each ADD entry carries on after the page's earlier top-ups.
"""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_BRAD = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
_BRAD_S = ("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr")
_BRAD_T = "Owen Glyndwr and the Last Struggle for Welsh Independence"
_BRAD_BY = ("A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
            "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive")
_WY = "https://archive.org/stream/historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt"
_WY_S = ("Wylie, Henry the Fourth", "Wylie, Henry the Fourth")
_WY_BY = ("James Hamilton Wylie (London: Longmans, Green, 1884); Internet Archive",
          "James Hamilton Wylie (Llundain: Longmans, Green, 1884); Internet Archive")
_LL2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LL_S = ("Lloyd, History of Wales II", "Lloyd, History of Wales II")
_LL_BY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II (Longmans, Green and Co., 1911); Internet Archive",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II (Longmans, Green and Co., 1911); Internet Archive")
_MOR = "https://archive.org/details/welshwarsofedwar00morr"
_MOR_S = ("Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I")
_MOR_BY = ("J. E. Morris, The Welsh Wars of Edward I (Oxford: Clarendon Press, 1901); Internet Archive",
           "J. E. Morris, The Welsh Wars of Edward I (Rhydychen: Clarendon Press, 1901); Internet Archive")
_LEW_S = ("Lewis, 1849", "Lewis, 1849")
_LEW_BY = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849); British History Online",
           "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849); British History Online")
_BRUT = "https://maryjones.us/ctexts/brut_y_tywysogion.html"
_BRUT_S = ("Brut y Tywysogion", "Brut y Tywysogion")
_BRUT_BY = ("Brut y Tywysogion, translated by John Williams ab Ithel (Rolls Series, 1860); text at maryjones.us",
            "Brut y Tywysogion, cyfieithiad John Williams ab Ithel (Rolls Series, 1860); testun ar maryjones.us")

# ---------------------------------------------------------------- Bradley
_c("t1c-brad-1399", _BRAD_S, _BRAD_T + ", chapter II (pp. 96–98)", _BRAD_BY,
   ("In 1399 King Richard lay at Conwy while Bolingbroke marched on North Wales; Percy, Earl of Northumberland, came "
    "into the great hall of Conwy Castle as a friendly and unarmed envoy and told Richard that his cousin asked only that "
    "he ride back with him to London and summon a Parliament; the two swore before the altar in Conwy church that their "
    "intentions were friendly; by the Welsh version Glyndwr was present and was one of the small band of horsemen who "
    "crossed the Conwy estuary at dawn with the king on the way to Rhuddlan; on the headland of Rhos above Old Colwyn "
    "Richard saw the troops Northumberland had hidden there, and it was too late to retreat.",
    "Yn 1399 roedd y Brenin Rhisiart yng Nghonwy tra gorymdeithiai Bolingbroke ar ogledd Cymru; daeth Percy, Iarll "
    "Northumberland, i neuadd fawr castell Conwy fel cennad cyfeillgar heb arfau a dweud wrth Risiart mai’r cwbl a "
    "ofynnai ei gefnder oedd iddo farchogaeth yn ôl gydag ef i Lundain a galw Senedd; tyngodd y ddau o flaen allor "
    "eglwys Conwy fod eu bwriadau’n gyfeillgar; yn ôl y fersiwn Cymreig roedd Glyndŵr yno ac yn un o’r fintai fach o "
    "farchogion a groesodd aber Conwy ar doriad gwawr gyda’r brenin ar y ffordd i Ruddlan; ar bentir Rhos uwchben Hen "
    "Golwyn gwelodd Rhisiart y milwyr a guddiasai Northumberland yno, ac roedd yn rhy hwyr i droi’n ôl."),
   _BRAD)
_c("t1c-brad-percy", _BRAD_S, _BRAD_T + ", chapter IV (pp. 140–142)", _BRAD_BY,
   ("Hotspur wrote to the council from Denbigh on 17 May 1401 pressing for arrears because of the desperate state of "
    "North Wales, saying that without money he must resign and leave the country by the end of the month; at the end of "
    "May, at his own risk and expense, with the Earl of Arundel and Sir Hugh Browe of Cheshire, he went against "
    "Glyndwr’s people in arms around Dolgellau, and an indecisive action was fought at the foot of Cader Idris; finding "
    "no answer at Denbigh he threw up all his Welsh appointments and left for the Scottish border, where he was joined "
    "with his father in the wardenship of the Eastern Marches; Glyndwr had a special liking for the Percys, and it is "
    "almost beyond question that he and Hotspur met during the summer at some place and date unknown.",
    "Ysgrifennodd Hotspur at y cyngor o Ddinbych ar 17 Mai 1401 yn pwyso am ôl-dâl oherwydd cyflwr enbyd gogledd "
    "Cymru, gan ddweud y byddai’n rhaid iddo, heb arian, ymddiswyddo a gadael y wlad erbyn diwedd y mis; ddiwedd Mai, "
    "ar ei fenter a’i gost ei hun, gydag Iarll Arundel a Syr Hugh Browe o Swydd Gaer, aeth yn erbyn gwŷr Glyndŵr dan "
    "arfau o gwmpas Dolgellau, ac ymladdwyd brwydr amhendant wrth droed Cadair Idris; heb gael ateb yn Ninbych rhoddodd "
    "y gorau i’w holl swyddi yng Nghymru ac aeth i ffin yr Alban, lle’r oedd yn warden y Gororau Dwyreiniol gyda’i dad; "
    "roedd gan Glyndŵr hoffter arbennig o’r Percyaid, a bron yn sicr cyfarfu ef a Hotspur yr haf hwnnw mewn lle ac ar "
    "ddyddiad nad ydynt yn hysbys."),
   _BRAD)
_c("t1c-brad-147", _BRAD_S, _BRAD_T + ", chapter IV (pp. 147–152)", _BRAD_BY,
   ("Owen’s progress spread terror along the border and something like panic in England, and letters went to the king "
    "from beleaguered Marchers and scared abbots begging him to come in person; in June, while Conwy was in Welsh hands, "
    "the king had summoned the sheriffs of fourteen counties to Worcester, but the approaching surrender of Conwy turned "
    "him from his purpose; the prince was ordered forward with the levies of the four border counties, and a "
    "proclamation of 18 September, calling out twenty-two shires, stated that the greater part of the able-bodied men "
    "of Wales had gone over to Owen; on 8 October the army was at Bangor and on the 9th at Carnarvon, held by John "
    "Bolde with about a hundred men; not a Welshman was seen and barns and pastures were empty; the weather for once favoured the English as the long thin train wound through the valleys in the October sun; the king halted at "
    "Strata Florida, which had shared with Conway the honour of making and keeping the records of the Principality, "
    "its cemetery shaded by forty yews, with the bones of eleven Welsh princes of the twelfth and thirteenth centuries and perhaps of Dafydd ab Gwilym, the greatest Welsh poet of the age; the great levies gathered with surprising speed but after a week or two of marching in an enemy’s country were reduced to their last crust; "
    "he let the abbey be plundered and turned out the monks; Owen’s troops harried the flanks and rear, cutting off "
    "supplies; Llewelyn ab Griffith Vychan of Cayo, whose house consumed sixteen casks of wine a year, offered to guide "
    "the royal troops to Owen but misled them, declared that he had two sons serving with Glyndwr and that his "
    "sympathies were with them, and was put to death, ‘a hero, whose name, one is glad to think, has been rescued from "
    "oblivion’; the king crossed the Montgomery hills, carried off by Adam of Usk’s account a thousand Welsh children, "
    "and disbanded his army at Shrewsbury before the end of October, leaving Glyndwr’s reputation undiminished; he "
    "pardoned the commons of Cardigan, with leave to buy back their lands, and allowed them to keep their own language, "
    "while no Englishman in Cardigan was safe a bowshot from the castles and Glyndwr was virtually their prince; Lord "
    "Rutland was made governor of North Wales and the Earl of Worcester, Hotspur’s uncle, left to face Owen in the "
    "south; the winter was a season when Owen could fight and English armies could not; the castles of the south, "
    "Lampeter, Cardigan, Builth, Llandovery and Carmarthen, with Montgomery and Powys on the border, were put in "
    "fighting trim; Owen passed into Carnarvonshire and appeared before its stubborn capital.",
    "Lledodd llwyddiant Owain arswyd ar hyd y ffin a rhywbeth tebyg i banig yn Lloegr, ac aeth llythyrau at y brenin "
    "gan arglwyddi’r Mers dan warchae ac abadau ofnus yn erfyn arno i ddod ei hun; ym Mehefin, tra oedd Conwy yn "
    "nwylo’r Cymry, gwysiodd y brenin siryfion pedair sir ar ddeg i Gaerwrangon, ond trodd ildio agos Conwy ef o’i "
    "fwriad; anfonwyd y tywysog ymlaen gyda llu pedair sir y ffin, a dywedai cyhoeddiad 18 Medi, a alwai allan ddwy sir "
    "ar hugain, fod y rhan fwyaf o wŷr abl Cymru wedi mynd drosodd at Owain; ar 8 Hydref roedd y fyddin ym Mangor ac ar "
    "y 9fed yng Nghaernarfon, a ddelid gan John Bolde gyda thua chant o wŷr; ni welwyd yr un Cymro ac roedd yr ysguboriau "
    "a’r porfeydd yn wag; am unwaith roedd y tywydd o blaid y Saeson wrth i’r llinyn hir main nadreddu drwy’r cymoedd yn haul Hydref; arhosodd y brenin yn Ystrad Fflur, a rannai gydag Aberconwy yr anrhydedd o lunio a chadw "
    "cofnodion y Dywysogaeth, ei mynwent dan gysgod deugain ywen, ac esgyrn un ar ddeg o dywysogion Cymru’r ddeuddegfed "
    "a’r drydedd ganrif ar ddeg ynddi, ac efallai Dafydd ap Gwilym, bardd mwyaf yr oes; casglai’r lluoedd mawr yn rhyfeddol o gyflym ond wedi wythnos neu ddwy o orymdeithio yng ngwlad y gelyn roeddent i lawr i’w crystyn olaf; gadawodd i’r abaty gael ei ysbeilio a throi’r mynaich allan; blinodd gwŷr Owain "
    "ystlysau a chefn y fyddin gan dorri ei chyflenwadau; cynigiodd Llywelyn ap Gruffudd Fychan o Gaeo, yr yfid "
    "un ar bymtheg o gasgenni gwin y flwyddyn yn ei dŷ, dywys milwyr y brenin at Owain ond eu camarwain, a datgan fod "
    "ganddo ddau fab yn gwasanaethu gyda Glyndŵr a’i fod o’u plaid, a rhoddwyd ef i farwolaeth, ‘arwr’ yr achubwyd ei "
    "enw rhag angof; croesodd y brenin fryniau Trefaldwyn, gan ddwyn gydag ef, yn ôl Adda o Frynbuga, fil o blant "
    "Cymreig, a chwalodd ei fyddin yn Amwythig cyn diwedd Hydref, heb leihau dim ar fri Glyndŵr; rhoddodd bardwn i "
    "gyffredin Ceredigion, gyda hawl i brynu eu tiroedd yn ôl, a chaniatáu iddynt gadw eu hiaith, tra nad oedd yr un "
    "Sais yng Ngheredigion yn ddiogel ergyd bwa o’r cestyll a Glyndŵr i bob pwrpas yn dywysog arnynt; gwnaed yr "
    "Arglwydd Rutland yn llywodraethwr gogledd Cymru a gadawyd Iarll Caerwrangon, ewythr Hotspur, i wynebu Owain yn y "
    "de; tymor oedd y gaeaf pan allai Owain ymladd ac na allai byddinoedd Lloegr; paratowyd cestyll y de, Llanbedr, "
    "Aberteifi, Llanfair-ym-Muallt, Llanymddyfri a Chaerfyrddin, gyda Threfaldwyn a Phowys ar y ffin; aeth Owain i "
    "Sir Gaernarfon ac ymddangos o flaen ei phrifddinas gyndyn."),
   _BRAD)
_c("t1c-brad-157", _BRAD_S, _BRAD_T + ", chapter IV (pp. 157–159)", _BRAD_BY,
   ("Grey was immured in Dolbadarn, whose lonely tower still stands between the Llanberis lakes at the foot of "
    "Snowdon; such a captive was worth more than his weight in gold to Owen, who set his ransom at ten thousand marks; "
    "rescue was impossible, the heart of Snowdonia being then almost as far beyond the king’s reach as Greenland, and "
    "he had the Scots on his hands; Grey’s captivity lasted nearly a year; in October the king named a commission to "
    "treat for the ransom, Sir William de Roos, Sir Richard de Grey, Sir William de Willoughby, Sir William de Zouche, "
    "Sir Hugh Hals and six others; Glyndwr agreed to free his prisoner for ten thousand marks, six thousand within a "
    "month and hostages, his eldest son among them, for the remaining four thousand; the Bishop of London and others "
    "were ordered to sell the manor of Hertleigh in Kent, and Grey was excused for six years from the tax on absentee "
    "Irish landowners of a third of their rentals; at this time Glyndwr was sending letters to the King of Scotland and "
    "the native lords of Ireland asking their aid; David ap Ievan Goy, a knight of Cardiganshire who had fought for "
    "twenty years against the Saracens with various Eastern Christians, was sent on Owen’s behalf by the King of "
    "France to the King of Scotland, but was captured by English sailors and imprisoned in the Tower of London.",
    "Carcharwyd Grey yn Nolbadarn, y saif ei dŵr unig o hyd rhwng llynnoedd Llanberis wrth droed yr Wyddfa; roedd "
    "carcharor o’r fath yn werth mwy na’i bwysau mewn aur i Owain, a osododd ei bridwerth yn ddeng mil o farciau; nid "
    "oedd modd ei achub, gan fod calon Eryri bron mor bell o gyrraedd y brenin â’r Ynys Las, ac roedd yr Albanwyr ar "
    "ei ddwylo; parodd caethiwed Grey bron i flwyddyn; yn Hydref enwodd y brenin gomisiwn i drafod y pridwerth, Syr "
    "William de Roos, Syr Richard de Grey, Syr William de Willoughby, Syr William de Zouche, Syr Hugh Hals a chwech "
    "arall; cytunodd Glyndŵr i ryddhau ei garcharor am ddeng mil o farciau, chwe mil o fewn mis a gwystlon, ei fab "
    "hynaf yn eu plith, am y pedair mil arall; gorchmynnwyd Esgob Llundain ac eraill i werthu maenor Hertleigh yng "
    "Nghaint, ac esgusodwyd Grey am chwe blynedd rhag y dreth o draean eu rhenti ar dirfeddianwyr absennol yn "
    "Iwerddon; ar yr un pryd roedd Glyndŵr yn anfon llythyrau at frenin yr Alban ac arglwyddi brodorol Iwerddon yn "
    "gofyn am eu cymorth; anfonwyd Dafydd ab Ieuan Goch, marchog o Geredigion a fu’n ymladd am ugain mlynedd yn erbyn "
    "y Saraseniaid gyda Christnogion y Dwyrain, gan frenin Ffrainc at frenin yr Alban ar ran Owain, ond daliwyd ef gan "
    "longwyr o Saeson a’i garcharu yn Nhŵr Llundain."),
   _BRAD)
_c("t1c-brad-1402", _BRAD_S, _BRAD_T + ", chapter V (pp. 174–176)", _BRAD_BY,
   ("The victory of Pilleth made a marked impression on the southern and south-eastern districts, where the Norman "
    "baronial houses were strong; hundreds of hitherto half-hearted Welshmen joined Glyndwr, who turned upon "
    "Glamorgan, taking little reck of the score or two of Norman castles so strong in defence but powerless for "
    "offence; he fell on Cardiff and destroyed the town, saving only the street of the Franciscans, then sacked and "
    "burnt the bishop’s palace at Llandaff and stormed Abergavenny; he then went north, investing Carnarvon, Harlech "
    "and Criccieth; Rhys and William ap Tudor, ‘from the small stone manor-house in Anglesey that gave a dynasty to "
    "Britain’, were with him again, though William had sought and gained at Conway the king’s pardon; Robert ap "
    "Meredydd of Cefn-y-fan and Gesail Gyferch near Criccieth was another trusty henchman of Glyndwr, while his brother "
    "Ievan ap Meredydd was joint governor of Carnarvon Castle with John Bolde for the king.",
    "Gwnaeth buddugoliaeth Pilleth argraff arbennig ar ardaloedd y de a’r de-ddwyrain, lle’r oedd teuluoedd barwnol y "
    "Normaniaid yn gryf; ymunodd cannoedd o Gymry a fu’n petruso hyd hynny â Glyndŵr, a drodd ar Forgannwg heb hidio "
    "dim am yr ugain neu ddeugain o gestyll Normanaidd a oedd mor gryf i amddiffyn ond yn ddi-rym i ymosod; disgynnodd "
    "ar Gaerdydd a dinistrio’r dref, gan arbed stryd y Brodyr Llwydion yn unig, yna ysbeilio a llosgi plas yr esgob yn "
    "Llandaf a chymryd y Fenni; yna aeth i’r gogledd, gan warchae ar Gaernarfon, Harlech a Chricieth; roedd Rhys a "
    "Gwilym ap Tudur, ‘o’r faenor fach o gerrig ym Môn a roddodd linach i Brydain’, gydag ef eto, er i Wilym geisio a "
    "chael pardwn y brenin yng Nghonwy; roedd Robert ap Maredudd o Gefn-y-fan a Gesail Gyfarch ger Cricieth yn un arall "
    "o ddilynwyr ffyddlon Glyndŵr, tra oedd ei frawd Ieuan ap Maredudd yn gyd-lywodraethwr castell Caernarfon gyda "
    "John Bolde dros y brenin."),
   _BRAD)
_c("t1c-brad-190", _BRAD_S, _BRAD_T + ", chapter VI (pp. 190–198)", _BRAD_BY,
   ("In 1403 Jankyn Hanard, constable of Dynevor Castle, wrote to his brother at Brecon that Glyndwr dominated the "
    "whole country with 8,240 spears, and that with him were Rhys Gethin, the victor of Pilleth, Henry Don, Rhys Ddu and "
    "Rhys ap Griffith ap Llewelyn, son of the gentleman of Cardiganshire who gave his head when the king was at Strata "
    "Florida; ‘Jenkin ap Llewelyn, William Gwyn, Thomas ap David, and moni other gentils be in person with Owen’; the "
    "garrison was fainting for want of victuals and men; he told of the capture of Carmarthen, town and castles, with a "
    "loss of fifty men to the defenders; a second letter describes Glyndwr still weighing whether to burn Carmarthen; "
    "no name approached that of Owen in men’s minds, and an invasion of England was expected at various times in 1403: "
    "in the eastern counties men were told he would soon be at Northampton, and the monks of St Albans hung a "
    "supplication on the chancel wall praying God to spare them from Glyndwr; John Faireford, receiver of Brecon, "
    "wrote that all the gentry of Carmarthen had risen and that ‘all the Welsh nation’ was adhering to the rising; at "
    "Carmarthen Owen sent for Hopkyn ap Thomas of Gower, known for his skill in interpreting the Brut.",
    "Yn 1403 ysgrifennodd Jankyn Hanard, cwnstabl castell Dinefwr, at ei frawd yn Aberhonddu fod Glyndŵr yn "
    "meistroli’r holl wlad gyda 8,240 o waywffyn, a bod gydag ef Rhys Gethin, buddugwr Pilleth, Harri Dwn, Rhys Ddu a "
    "Rhys ap Gruffudd ap Llywelyn, mab y gŵr bonheddig o Geredigion a roes ei ben pan oedd y brenin yn Ystrad Fflur; "
    "roedd Siancyn ap Llywelyn, Wiliam Gwyn, Tomos ap Dafydd a llawer o foneddigion eraill gydag Owain yn bersonol; "
    "roedd y garsiwn yn llewygu o eisiau bwyd a dynion; soniodd am gipio Caerfyrddin, y dref a’r cestyll, gyda cholli "
    "hanner cant o’r amddiffynwyr; disgrifia ail lythyr Glyndŵr yn dal i bwyso a fyddai’n llosgi Caerfyrddin ai peidio; "
    "nid oedd enw’n agos at enw Owain ym meddyliau pobl, a disgwylid goresgyniad ar Loegr ar wahanol adegau yn 1403: "
    "dywedwyd wrth bobl y siroedd dwyreiniol y byddai yn Northampton cyn bo hir, a chrogodd mynaich St Albans weddi ar "
    "fur y gangell yn erfyn ar Dduw eu harbed rhag Glyndŵr; ysgrifennodd John Faireford, derbynnydd Aberhonddu, fod "
    "holl foneddigion Caerfyrddin wedi codi a bod ‘yr holl genedl Gymreig’ yn glynu wrth y gwrthryfel; yng Nghaerfyrddin "
    "anfonodd Owain am Hopcyn ap Tomas o Gŵyr, a oedd yn enwog am ei fedr i ddehongli’r Brut."),
   _BRAD)
_c("t1c-brad-207", _BRAD_S, _BRAD_T + ", chapter VI (pp. 206–208)", _BRAD_BY,
   ("Hotspur fell at Shrewsbury, and all that time Glyndwr, in far Carmarthen, was in total ignorance of the chance "
    "he had missed; if Glyndwr with 10,000 men had stood at the Percys’ side the course of English history might have "
    "run differently; Glyndwr’s fame lies chiefly in ‘the patience of his strategy, his self-command, his influence "
    "over his people, his tireless energy, his strength of will, and dogged persistence’; he had to do a vast deal with "
    "small means.",
    "Syrthiodd Hotspur yn Amwythig, a’r holl amser hwnnw roedd Glyndŵr, ymhell yng Nghaerfyrddin, heb wybod dim am y "
    "cyfle a gollodd; pe bai Glyndŵr gyda 10,000 o wŷr wedi sefyll wrth ochr y Percyaid gallai hanes Lloegr fod wedi "
    "rhedeg yn wahanol; gorwedd enwogrwydd Glyndŵr yn bennaf yn ‘amynedd ei strategaeth, ei hunanfeddiant, ei "
    "ddylanwad ar ei bobl, ei egni diflino, cryfder ei ewyllys a’i ddyfalbarhad di-ildio’; bu’n rhaid iddo wneud "
    "llawer iawn â moddion bychain."),
   _BRAD)
_c("t1c-brad-212", _BRAD_S, _BRAD_T + ", chapter VII (pp. 212–215)", _BRAD_BY,
   ("On his fourth expedition the king spent some days at Hereford ordering stores from Bristol for the hard-pressed "
    "castles of South Wales, among them Llandovery, Crickhowell, Tretower, Abergavenny, Caerleon, Usk, Caerphilly, "
    "Kidwelly, Lampeter, Brecon, Cardiff, Newport, Haverfordwest, Pembroke and Tenby; he left Hereford about 15 "
    "September and a few days later sat among the ruins of Carmarthen; Glyndwr and his people were nowhere to be seen; "
    "he stayed about two days, issuing orders, proclamations, pardons and confiscations, left the Earl of Somerset with "
    "an inefficient garrison and no money to pay them, and was back at Hereford within four days, whereas Edward I had considered nearly three years of personal residence none too short a time to establish order in Wales; he had hardly reached "
    "London before the chiefs of the garrison left at Carmarthen begged him to send the Duke of York with strong "
    "reinforcements, protesting that they could not stay longer than the stipulated month; French corsairs had raided "
    "Plymouth, Salcombe and other places, and flotillas hovered round the coast of Wales; in October Glyndwr’s men "
    "poured over the borders into Herefordshire again, and Hereford and Gloucester welcomed the Duke of York with nine "
    "hundred spearmen and bowmen.",
    "Ar ei bedwaredd ymgyrch treuliodd y brenin rai dyddiau yn Henffordd yn archebu nwyddau o Fryste i gestyll "
    "gwarchaeedig de Cymru, yn eu plith Llanymddyfri, Crucywel, Tretŵr, y Fenni, Caerllion, Brynbuga, Caerffili, "
    "Cydweli, Llanbedr, Aberhonddu, Caerdydd, Casnewydd, Hwlffordd, Penfro a Dinbych-y-pysgod; gadawodd Henffordd tua "
    "15 Medi ac ymhen ychydig ddyddiau eisteddai ymhlith adfeilion Caerfyrddin; nid oedd golwg ar Glyndŵr na’i bobl; "
    "arhosodd tua deuddydd, yn cyhoeddi gorchmynion, cyhoeddiadau, pardynau a fforffedau, gadawodd Iarll Somerset gyda "
    "garsiwn aneffeithiol heb arian i’w talu, ac roedd yn ôl yn Henffordd o fewn pedwar diwrnod, tra tybiai Edward I nad oedd bron i dair blynedd o fyw yng Nghymru yn rhy fyr i sefydlu trefn; prin y cyrhaeddodd "
    "Lundain cyn i benaethiaid y garsiwn a adawyd yng Nghaerfyrddin erfyn arno anfon Dug Efrog gyda chyfnerthion cryf, "
    "gan daeru na allent aros yn hwy na’r mis a gytunwyd; roedd môr-ladron o Ffrainc wedi ymosod ar Plymouth, Salcombe "
    "a mannau eraill, a llynghesau bychain yn hofran o gwmpas arfordir Cymru; yn Hydref llifodd gwŷr Glyndŵr dros y "
    "ffin i Swydd Henffordd eto, a chroesawodd Henffordd a Chaerloyw Ddug Efrog gyda naw cant o waywffonwyr a "
    "saethwyr."),
   _BRAD)
_c("t1c-brad-231", _BRAD_S, _BRAD_T + ", chapter VII (pp. 230–231)", _BRAD_BY,
   ("In 1404 Prince John, the king’s second son, was joined with Prince Henry in the titular governorship of the South "
    "Wales Marches, and the royal brothers were voted two thousand five hundred bowmen and men-at-arms; they pushed "
    "slowly through to the relief of Coity Castle (now Oldcastle Bridgend), bravely defended by Sir Alexander "
    "Berkrolles; apart from the chronic pressure on the still resisting castles, that autumn and winter was "
    "comparatively quiet in Wales ‘for the excellent reason that Owen had it all his own way’; Aberystwyth had fallen "
    "soon after Harlech.",
    "Yn 1404 unwyd y Tywysog John, ail fab y brenin, â’r Tywysog Harri yn llywodraethiaeth enwol Gororau de Cymru, a "
    "phleidleisiwyd dwy fil a hanner o saethwyr a gwŷr arfog i’r brodyr brenhinol; gwthiasant yn araf drwodd i achub "
    "castell Coety (Oldcastle, Pen-y-bont yn awr), a amddiffynnid yn ddewr gan Syr Alexander Berkrolles; ar wahân i’r "
    "pwysau cyson ar y cestyll a ddaliai allan, roedd yr hydref a’r gaeaf hwnnw yn gymharol dawel yng Nghymru ‘am y "
    "rheswm rhagorol fod Owain yn cael ei ffordd ei hun yn llwyr’; roedd Aberystwyth wedi syrthio yn fuan ar ôl "
    "Harlech."),
   _BRAD)
_c("t1c-brad-258", _BRAD_S, _BRAD_T + ", chapter VIII (pp. 258–259)", _BRAD_BY,
   ("In 1405, as the king followed the Franco-Welsh army, the chronicler Hall described his pursuit: ‘From hills to "
    "dales, from dales to woodes, from woodes to marshes, and yet he could never have them at an advantage’, with ‘his "
    "daily peregrenacion in the desert fells and craggy mountains of that barrenne infertile and depopulate country’; "
    "Bradley thought Hall drew to some extent on his imagination; the Franco-Welsh army was soon deep in Wales and the "
    "king was concentrating his forces at Hereford.",
    "Yn 1405, wrth i’r brenin ddilyn byddin y Ffrancwyr a’r Cymry, disgrifiodd y croniclydd Hall ei ymlid: ‘From hills "
    "to dales, from dales to woodes, from woodes to marshes, and yet he could never have them at an advantage’, gyda’i "
    "grwydro beunyddiol ym mynyddoedd creigiog y wlad; tybiai Bradley i Hall dynnu i raddau ar ei ddychymyg; buan yr "
    "oedd byddin y Ffrancwyr a’r Cymry yn ddwfn yng Nghymru a’r brenin yn crynhoi ei luoedd yn Henffordd."),
   _BRAD)

# ---------------------------------------------------------------- Wylie
_c("t1c-wylie-conway", _WY_S, "History of England under Henry the Fourth, vol. I, chapter XII: Conway (pp. 214–218)", _WY_BY,
   ("Conway castle was neglectfully guarded; its garrison was 15 men-at-arms and 60 bowmen under John Massy of "
    "Puddington, at a cost of 39s. 2d. a day; on the evening of Good Friday, 1 April 1401, the captain and all the "
    "garrison except five were at service in the town church; a Welshman disguised as a carpenter got in, the two "
    "warders were killed, and William ap Tudor, with Howel Vaghan ap Madok ap Howel and some forty others, was admitted "
    "and the castle with abundance of provisions fell to the Welsh; Rees ap Tudor remained in reserve in the mountains; Percy provided the funds for the siege at his own cost, ‘without the assistance of anyone, except the people of the country’; "
    "it was expected the castle could not be brought to terms before November, and 120 men-at-arms and 300 bowmen were "
    "to remain to reduce it by famine; Massy was outlawed but pardoned after the castle was recovered; on 13 April "
    "Percy heard that the men inside were willing to treat, and on 20 April he was authorised to offer William and Rees "
    "a free pardon, protection for six months from prosecution by the townspeople of Conway, and then a trial before a "
    "jury half of them Welshmen; in the end William stipulated for himself, his brother and his friends their lives, "
    "their forfeited lands restored, a safe conduct to their homes, and protection against all future claims from the "
    "townspeople for damage done to the town; the terms were at first thought far too favourable, but the timely "
    "recovery of the castle more than covered the seeming humiliation; the Council ratified the agreement on 5 July "
    "and the pardon was granted; the king, at Wallingford, heard that Owen had gathered a band on the borders of "
    "Carmarthen and summoned the sheriffs of fourteen border and midland counties to Worcester, where he arrived on "
    "Sunday 5 June and learned that Conway was recovered and Owen’s force had not entered England; after nine days he "
    "returned to London.",
    "Roedd castell Conwy wedi’i warchod yn esgeulus; ei garsiwn oedd 15 o wŷr arfog a 60 o saethwyr dan John Massy o "
    "Puddington, ar gost o 39s. 2c. y dydd; ar nos Wener y Groglith, 1 Ebrill 1401, roedd y capten a’r garsiwn i gyd ond "
    "pump mewn gwasanaeth yn eglwys y dref; aeth Cymro mewn diwyg saer i mewn, lladdwyd y ddau wyliwr, a gollyngwyd "
    "Gwilym ap Tudur i mewn gyda Hywel Fychan ap Madog ap Hywel a rhyw ddeugain arall, a syrthiodd y castell a digonedd "
    "o fwyd ynddo i’r Cymry; arhosodd Rhys ap Tudur wrth gefn yn y mynyddoedd; talodd Percy am y gwarchae ar ei gost ei hun, heb gymorth neb ond pobl y wlad; disgwylid na ellid dod â’r castell i "
    "delerau cyn Tachwedd, a threfnwyd i 120 o wŷr arfog a 300 o saethwyr aros i’w newynu; gwnaed Massy yn herwr ond "
    "cafodd bardwn wedi adfer y castell; ar 13 Ebrill clywodd Percy fod y gwŷr oddi mewn yn barod i drafod, ac ar 20 "
    "Ebrill cafodd awdurdod i gynnig pardwn rhydd i Wilym a Rhys, nawdd am chwe mis rhag erlyniad gan wŷr tref Conwy, "
    "ac wedyn brawf gerbron rheithgor a’i hanner yn Gymry; yn y diwedd mynnodd Gwilym iddo’i hun, i’w frawd ac i’w "
    "gyfeillion eu bywydau, adfer eu tiroedd fforffed, hebrwng diogel i’w cartrefi, a nawdd rhag pob hawl gan wŷr y "
    "dref am y difrod i’r dref; tybid ar y dechrau fod y telerau’n llawer rhy hael, ond roedd adfer y castell mewn pryd "
    "yn fwy na gwneud iawn am y cywilydd ymddangosiadol; cadarnhaodd y Cyngor y cytundeb ar 5 Gorffennaf a rhoddwyd y "
    "pardwn; clywodd y brenin, yn Wallingford, fod Owain wedi casglu mintai ar ororau Caerfyrddin a gwysiodd siryfion "
    "pedair sir ar ddeg ar y ffin ac yng nghanolbarth Lloegr i Gaerwrangon, lle cyrhaeddodd ddydd Sul 5 Mehefin a "
    "chlywed fod Conwy wedi’i adfer ac nad oedd llu Owain wedi mynd i Loegr; wedi naw diwrnod dychwelodd i Lundain."),
   _WY)

_c("t1c-brad-202", _BRAD_S, _BRAD_T + ", chapter VI (pp. 198–204)", _BRAD_BY,
   ("The Pell Rolls note on 17 July 1403 a sum for the wages of four barons, 20 knights, 476 esquires and 2,500 "
    "bowmen; the king had fully intended to answer the appeals from Wales in person, but turned north instead; he "
    "had reached Lichfield when the news came that the Percys had risen; on 12 July Owen was negotiating with Carew, "
    "and for the next few days was busy before the castle of Dynevor, with no thought of leaving South Wales, within "
    "four or five days of the fight at Shrewsbury nearly a hundred miles off, at which poets and romancers have painted "
    "him watching from a distant oak tree; on Friday 20 July the king and prince entered Shrewsbury with an army of "
    "nearer thirty than twenty thousand men, and that evening Hotspur arrived with about 15,000; numbers of Glyndwr’s "
    "supporters from Flint and the Powys lordships had joined his standard; Hotspur had reckoned on meeting Glyndwr; "
    "on the morning of the 21st, with still no Glyndwr, he drew up his men at Heytely or Bull Field, three miles north "
    "of Shrewsbury, near where the church raised over the graves now stands.",
    "Mae Rholiau’r Pell yn nodi ar 17 Gorffennaf 1403 swm at gyflogau pedwar barwn, 20 marchog, 476 o yswainiaid a "
    "2,500 o saethwyr; roedd y brenin wedi llwyr fwriadu ateb apeliadau Cymru’n bersonol, ond trodd i’r gogledd yn "
    "hytrach; roedd wedi cyrraedd Caerlwytgoed pan ddaeth y newydd fod y Percyaid wedi codi; ar 12 Gorffennaf roedd "
    "Owain yn trafod gyda Carew, ac am y dyddiau nesaf roedd yn brysur o flaen castell Dinefwr, heb feddwl gadael y de, "
    "o fewn pedwar neu bum diwrnod i’r frwydr yn Amwythig bron i gan milltir i ffwrdd, y mae beirdd a rhamantwyr wedi’i "
    "ddarlunio’n ei gwylio o dderwen bell; ddydd Gwener 20 Gorffennaf aeth y brenin a’r tywysog i mewn i Amwythig gyda "
    "byddin nes at ddeng mil ar hugain nag ugain mil, a’r noson honno cyrhaeddodd Hotspur gyda thua 15,000; roedd "
    "llawer o gefnogwyr Glyndŵr o’r Fflint ac arglwyddiaethau Powys wedi ymuno â’i faner; roedd Hotspur wedi cyfrif ar "
    "gyfarfod Glyndŵr; fore’r 21ain, heb Glyndŵr o hyd, trefnodd ei wŷr ar Heytely neu Bull Field, dair milltir i’r "
    "gogledd o Amwythig, ger y fan lle saif yr eglwys a godwyd uwchben y beddau."),
   _BRAD)
_c("t1c-wylie-grey", _WY_S, "History of England under Henry the Fourth, vol. I (pp. 144–146, 249–250, 305)", _WY_BY,
   ("In 1400 the king, intent on Scotland, left instructions that conciliation should be tried on the border of "
    "North Wales, and letters went to the great lords; Lord Grey, writing from Ruthin on 23 June 1400 to the Council "
    "and the Prince, urged stronger measures and warned that unless a speedy remedy were found ‘this woll be an "
    "unruely cuntree within short tyme’; on 30 January 1402 Owen led a raid against Ruthin, the town was burnt, the "
    "lands plundered and the cattle driven off to the banks of the Dee; a few days later he approached Ruthin "
    "stealthily with a small part of his force; Grey sallied out, his men rushed after a feigned retreat, were drawn "
    "into a trap and surrounded, and Grey was taken prisoner and removed to the mountains of Caernarvon; Owen spared "
    "the lands of Denbigh and the Mortimer estates; Grey agreed to pay 10,000 marks, 6,000 before St Martin’s Day (11 "
    "November) and the rest soon after, his eldest son to remain a hostage until all was paid; on 13 October 1402 "
    "negotiations were ordered, and on 16 October the Commons petitioned likewise, the business now for the first "
    "time to be transacted with ‘the aforesaid Owen and his Council’; Grey was set free and appeared in person in "
    "Chancery in London on 29 January 1404.",
    "Yn 1400 gadawodd y brenin, a’i fryd ar yr Alban, gyfarwyddiadau i roi cynnig ar gymodi ar ffin gogledd Cymru, ac "
    "aeth llythyrau at yr arglwyddi mawr; ysgrifennodd yr Arglwydd Grey o Ruthun ar 23 Mehefin 1400 at y Cyngor a’r "
    "Tywysog yn annog mesurau cryfach a rhybuddio, oni cheid meddyginiaeth fuan, y byddai’n wlad afreolus o fewn "
    "byr amser; ar 30 Ionawr 1402 arweiniodd Owain gyrch yn erbyn Rhuthun, llosgwyd y dref, ysbeiliwyd y tiroedd a "
    "gyrrwyd y gwartheg i lannau Dyfrdwy; ychydig ddyddiau wedyn nesaodd at Ruthun yn llechwraidd gyda rhan fechan o’i "
    "lu; daeth Grey allan, rhuthrodd ei wŷr ar ôl encil ffug, fe’u tynnwyd i fagl a’u hamgylchynu, a daliwyd Grey a’i "
    "gludo i fynyddoedd Caernarfon; arbedodd Owain diroedd Dinbych ac ystadau’r Mortimeriaid; cytunodd Grey i dalu "
    "10,000 o farciau, 6,000 cyn Gŵyl Martin (11 Tachwedd) a’r gweddill yn fuan wedyn, a’i fab hynaf i aros yn wystl "
    "nes talu’r cyfan; ar 13 Hydref 1402 gorchmynnwyd trafodaethau, ac ar 16 Hydref deisebodd Tŷ’r Cyffredin yn yr un "
    "modd, gyda’r busnes am y tro cyntaf i’w drafod â ‘yr Owain dywededig a’i Gyngor’; rhyddhawyd Grey ac ymddangosodd "
    "yn bersonol yn y Siawnsri yn Llundain ar 29 Ionawr 1404."),
   _WY)

# ---------------------------------------------------------------- Lloyd, vol. II
_c("t1c-lloyd-1258", _LL_S, "Llywelyn ap Gruffydd, vol. II, pp. 722–726", _LL_BY,
   ("The barons’ rising of 1258 overshadowed the Welsh question; the reformers came armed to the assembly at Oxford on "
    "11 June but with no intention of a Welsh campaign, and the abbot of Aberconwy secured for Llywelyn a truce of "
    "thirteen months which let him keep all his conquests and only allowed Henry to revictual Diserth and Degannwy; "
    "according to Paris Llywelyn would have paid 4,500 marks for a peace recognising his conquests, but the king would "
    "not hear of it; nearly all the lords of the March were among the reformers; every Welsh prince except Gruffydd ap "
    "Gwenwynwyn was on Llywelyn’s side, and at an assembly of the magnates of all Wales he received the homage and "
    "fealty of the lesser lords and began to style himself prince of Wales; the names in the Scottish document of 18 "
    "March may be regarded as a list of those present: his brother David, Gruffydd ap Madog of Maelor, Maredudd ap "
    "Rhys, Maredudd ab Owain, Rhys Fychan, Owain ap Maredudd of Cydewain, Madog ap Gwenwynwyn of Mawddwy, Maredudd ap "
    "Llywelyn of Mechain, Madog Fychan, Owain ap Bleddyn, and Elise and Gruffydd, sons of Iorwerth; the compact reveals "
    "the width of Llywelyn’s outlook; on 4 September 1258 David ap Gruffydd, Maredudd ab Owain and Rhys Fychan were in "
    "Emlyn, where a conference was to be held at Cilgerran, but Patrick of Chaworth attacked them with all his host; "
    "the Welsh met the onslaught and in the rout the lord of Kidwelly was slain; good fortune seemed to wait on every "
    "movement of the Welsh; on 25 June 1259 a truce was arranged with royal commissioners at Rhyd Chwima, the ford of "
    "Montgomery, for a year from 1 August 1259; Bishop Richard of Bangor, Llywelyn’s envoy, was ready to offer 16,000 "
    "marks for a peace but got no satisfaction; Llywelyn had established ‘that entirely new thing — a veritable "
    "principality of all Wales’.",
    "Cysgododd gwrthryfel y barwniaid yn 1258 bwnc Cymru; daeth y diwygwyr dan arfau i’r cynulliad yn Rhydychen ar 11 "
    "Mehefin ond heb fwriad i ymgyrchu yng Nghymru, a sicrhaodd abad Aberconwy gadoediad o dri mis ar ddeg i Lywelyn a "
    "adawai iddo gadw ei holl oresgyniadau gan ganiatáu i Harri yn unig gyflenwi Diserth a Degannwy; yn ôl Paris byddai "
    "Llywelyn wedi talu 4,500 o farciau am heddwch a gydnabyddai ei oresgyniadau, ond ni fynnai’r brenin glywed; roedd "
    "bron holl arglwyddi’r Mers ymhlith y diwygwyr; roedd pob tywysog Cymreig ond Gruffudd ap Gwenwynwyn o blaid "
    "Llywelyn, ac mewn cynulliad o wŷr mawr Cymru gyfan derbyniodd wrogaeth a llw ffyddlondeb yr arglwyddi llai a "
    "dechrau galw ei hun yn dywysog Cymru; gellir ystyried yr enwau yn nogfen yr Alban, 18 Mawrth, yn rhestr o’r rhai "
    "a oedd yno: ei frawd Dafydd, Gruffudd ap Madog o Faelor, Maredudd ap Rhys, Maredudd ab Owain, Rhys Fychan, Owain ap "
    "Maredudd o Gydewain, Madog ap Gwenwynwyn o Fawddwy, Maredudd ap Llywelyn o Fechain, Madog Fychan, Owain ap "
    "Bleddyn, ac Elise a Gruffudd, meibion Iorwerth; dengys y cytundeb ehangder gorwelion Llywelyn; ar 4 Medi 1258 "
    "roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan yn Emlyn, lle’r oedd cynhadledd i fod yng Nghilgerran, "
    "ond ymosododd Patrick de Chaworth arnynt â’i holl lu; safodd y Cymry’r ymosodiad ac yn y chwalfa lladdwyd "
    "arglwydd Cydweli; ymddangosai fod ffawd dda yn dilyn pob symudiad gan y Cymry; ar 25 Mehefin 1259 trefnwyd "
    "cadoediad gyda chomisiynwyr y brenin yn Rhyd Chwima, rhyd Trefaldwyn, am flwyddyn o 1 Awst 1259; roedd yr Esgob "
    "Richard o Fangor, cennad Llywelyn, yn barod i gynnig 16,000 o farciau am heddwch ond ni chafodd foddhad; "
    "sefydlodd Llywelyn ‘y peth cwbl newydd hwnnw — tywysogaeth wirioneddol ar Gymru gyfan’."),
   _LL2)
_c("t1c-lloyd-powys", _LL_S, "Llywelyn ap Gruffydd, vol. II, pp. 747–748", _LL_BY,
   ("The ‘barons’ whose homage formed the foundation of Llywelyn’s dignity of prince of Wales: the principality never "
    "wore so flourishing an aspect as in the year or two before its reduction by Edward I; Gruffydd ap Madog of Maelor, "
    "who had held to the cause of Gwynedd from an early stage, died in December 1269 and was buried in his father’s "
    "foundation of Valle Crucis; Powys Fadog passed to his four sons, and the provision they made for their mother in "
    "1270, by a deed executed at Dinas Brân Castle, was submitted to Llywelyn for his approval (‘with the confirmation "
    "of Llywelyn, then prince of Wales’), a sign of the subordinate position of all four.",
    "Y ‘barwniaid’ yr oedd eu gwrogaeth yn sylfaen i urddas Llywelyn fel tywysog Cymru: ni bu golwg mor llewyrchus "
    "ar y dywysogaeth erioed ag yn y flwyddyn neu ddwy cyn i Edward I ei chyfyngu; bu farw Gruffudd ap Madog o Faelor, "
    "a lynodd wrth achos Gwynedd o’r dechrau, yn Rhagfyr 1269 a’i gladdu yn abaty ei dad, Glyn y Groes; aeth Powys "
    "Fadog i’w bedwar mab, a chyflwynwyd y ddarpariaeth a wnaethant i’w mam yn 1270, mewn gweithred a lofnodwyd yng "
    "nghastell Dinas Brân, i Lywelyn i’w chymeradwyo (‘gyda chadarnhad Llywelyn, tywysog Cymru ar y pryd’), arwydd o "
    "safle israddol y pedwar."),
   _LL2)
_c("t1c-lloyd-1275", _LL_S, "Llywelyn ap Gruffydd, vol. II, pp. 755–761", _LL_BY,
   ("In September 1273 Llywelyn wrote amicably to Reginald de Grey, justiciar of Chester, acknowledging an invitation "
    "to the coronation and promising venison for the royal larder; from Edward’s accession distrust took the place of "
    "confidence; the yearly tribute ceased, Llywelyn could not be got to swear fealty, and he was absent from the "
    "crowning of 19 August 1274; in September 1275 Edward came to Chester, where Llywelyn was warned to present "
    "himself, without result; Llywelyn laid his grievances before the pope, accusing the king of infringing the peace "
    "and harbouring his fugitives, and said he would do homage if a safe place were proposed but would not risk his "
    "liberty and princely power; Earl Simon had planned the marriage of his only daughter Eleanor to the prince before "
    "his fall, and in 1275, when she was twenty-three, it was revived; after a marriage by proxy in France the bride "
    "sailed in the winter of 1275–6 with her brother Amaury, a cleric, and knights and friars, but off the Scilly Isles the ship "
    "was waylaid by vessels from Bristol; Eleanor was taken to Windsor and Amaury to Corfe; at the end of 1276 Edward "
    "prepared a campaign on an unprecedented scale; the prince had not misjudged the military strength of his position, for it cost Edward £23,000 and twelve months’ labour to bring the "
    "prince to terms; the operations of 1276–7 fell into two parts: from November to July expeditions from Chester, "
    "Montgomery and Carmarthen cleared the ground, the Montgomery contingent winning Southern Powys and Cydewain, "
    "Kerry, Builth and Gwerthrynion for the king; in the summer Edward moved on Snowdonia by the coast road, building "
    "strongholds at Flint and Rhuddlan, and a fleet from the Cinque Ports beset Anglesey and burned its harvest; Edward "
    "had learned to treat Snowdon as a natural fortress that could be starved into surrender; on 7 November 1277 "
    "Llywelyn agreed to terms; by the Treaty of Conway he lost his conquests in South and Mid Wales and the Middle "
    "Country between the Conway and the Dee, his territory was confined to Gwynedd above Conway, and only five of his "
    "barons’ homages were left him; he was also to release his brother Owain and provide him with land, which he did in the cantref of Lleyn; some of the harsher conditions were matters of form and afterwards waived; yet he was not deprived of his title, and by one authority five vassals were left him so that it should not be shorn of its dignity; Edward remitted the war indemnity of 50,000 "
    "marks and the annual render of 1,000 marks for Anglesey, and had a high personal regard for him; the storm of 1277 was followed by a calm of four years, and Llywelyn, convinced of the solid strength of Edward’s power, set himself to fill the dignified place in the realm still reserved for him; at Christmas "
    "Llywelyn rendered homage in London and was promised his bride; a meeting with the prince near Rhuddlan in September 1278 showed the king he had nothing to fear; on 13 October 1278 the prince of Wales and Eleanor "
    "of Montfort were married in Worcester Cathedral in the presence of the king, the queen and a brilliant gathering "
    "of magnates, and the Annals of Osney say that Llywelyn won, ‘with a heart that leapt for joy, his beloved spouse, "
    "for whose loving embraces he had so long yearned’.",
    "Ym Medi 1273 ysgrifennodd Llywelyn yn gyfeillgar at Reginald de Grey, ustus Caer, yn cydnabod gwahoddiad i’r "
    "coroni ac yn addo cig carw i’r gegin frenhinol; o esgyniad Edward cymerodd drwgdybiaeth le ymddiriedaeth; peidiodd "
    "y deyrnged flynyddol, ni ellid cael Llywelyn i dyngu llw ffyddlondeb, ac roedd yn absennol o’r coroni ar 19 Awst "
    "1274; ym Medi 1275 daeth Edward i Gaer, lle rhybuddiwyd Llywelyn i ymddangos, heb ganlyniad; gosododd Llywelyn ei "
    "gwynion gerbron y pab, gan gyhuddo’r brenin o dorri’r heddwch a llochesu ei ffoaduriaid, a dweud y gwnâi wrogaeth "
    "pe cynigid lle diogel ond na fentrai ei ryddid a’i rym tywysogaidd; roedd yr Iarll Simon wedi trefnu priodi ei "
    "unig ferch Elinor â’r tywysog cyn ei gwymp, ac yn 1275, pan oedd hi’n dair ar hugain, adfywiwyd y cynllun; wedi "
    "priodas drwy ddirprwy yn Ffrainc hwyliodd y briodferch yng ngaeaf 1275–6 gyda’i brawd Amaury, gŵr eglwysig, a marchogion a "
    "brodyr, ond ger Ynysoedd Syllan daliwyd y llong gan longau o Fryste; aed ag Elinor i Windsor ac Amaury i Corfe; "
    "ddiwedd 1276 paratôdd Edward ymgyrch ar raddfa ddigynsail; nid oedd y tywysog wedi camfarnu nerth milwrol ei safle, oherwydd costiodd i Edward £23,000 a deuddeng mis o lafur i ddod "
    "â’r tywysog i delerau; rhannai rhyfel 1276–7 yn ddwy ran: o Dachwedd i Orffennaf cliriodd byddinoedd o Gaer, "
    "Trefaldwyn a Chaerfyrddin y tir, a’r fintai o Drefaldwyn yn ennill De Powys a Chydewain, Ceri, Buellt a "
    "Gwrtheyrnion i’r brenin; yn yr haf symudodd Edward ar Eryri ar hyd ffordd yr arfordir, gan godi amddiffynfeydd yn "
    "y Fflint a Rhuddlan, a gwarchaeodd llynges o’r Pum Porthladd ar Fôn a llosgi ei chynhaeaf; dysgasai Edward drin "
    "Eryri fel caer naturiol y gellid ei newynu i ildio; ar 7 Tachwedd 1277 cytunodd Llywelyn i delerau; drwy Gytundeb "
    "Aberconwy collodd ei oresgyniadau yn y de a’r canolbarth a’r Berfeddwlad rhwng Conwy a Dyfrdwy, cyfyngwyd ei "
    "diriogaeth i Wynedd uwch Conwy, a gadawyd iddo wrogaeth pump yn unig o’i farwniaid; roedd hefyd i ryddhau ei frawd Owain a rhoi tir iddo, a gwnaeth hynny yng nghantref Llŷn; amodau ffurfiol oedd rhai o’r telerau llymaf, a hepgorwyd hwy wedyn; eto ni chollodd ei deitl, ac yn ôl un awdurdod gadawyd pump o ddeiliaid iddo rhag i’r teitl golli ei urddas; "
    "maddeuodd Edward iawndal rhyfel o 50,000 o farciau a’r tâl blynyddol o 1,000 o farciau am Fôn, a pharchai ef yn "
    "fawr; dilynwyd storm 1277 gan dawelwch o bedair blynedd, ac ymroes Llywelyn, wedi’i argyhoeddi o gadernid grym Edward, i lenwi’r lle urddasol yn y deyrnas a gedwid iddo o hyd; adeg y Nadolig gwnaeth Llywelyn wrogaeth yn Llundain a chael addewid o’i briodferch; dangosodd cyfarfod â’r tywysog ger Rhuddlan ym Medi 1278 i’r brenin nad oedd ganddo ddim i’w ofni; ar 13 Hydref 1278 "
    "priodwyd tywysog Cymru ac Elinor de Montfort yn eglwys gadeiriol Caerwrangon gerbron y brenin, y frenhines a "
    "chynulliad disglair o wŷr mawr, ac medd Annales Osney i Lywelyn ennill, ‘â chalon yn llamu o lawenydd, ei briod "
    "annwyl, y bu’n hiraethu cyhyd am ei chofleidiau serchus’."),
   _LL2)
_c("t1c-lloyd-1282", _LL_S, "Llywelyn ap Gruffydd, vol. II, pp. 761–764", _LL_BY,
   ("The cause of the war of 1282 was the oppressive rule of the royal officials in the districts taken from "
    "Llywelyn, and the prince was drawn into the field not so much by his own wrongs as by those endured by his former "
    "subjects; the situation recalled that of 1256, when he had made his fortune by listening to the cries of the men "
    "of the Four Cantrefs; on the eve of Palm Sunday David took Hawarden by assault, and in the week after the "
    "chieftains of the South attacked Aberystwyth, Llandovery and Carreg Cennen; when Llywelyn joined, the whole "
    "country was aflame; Edward sent knights to clear the way, came to North Wales himself and undertook the conquest "
    "of Anglesey with the sailors of the Cinque Ports; on 16 June a force under the Earl of Gloucester was defeated "
    "near Llandeilo Fawr; on 6 November some sixteen knights and their followers crossing the bridge of boats over the "
    "Menai near Bangor were set upon and overwhelmed; Llywelyn brushed aside Archbishop Peckham’s efforts at mediation "
    "and his offer of an English estate worth £1,000 a year; fearing a blockade of Snowdonia he went south to create a "
    "diversion; in November he came to the highlands of Builth, where winning the Welsh tenants was easy but taking "
    "the castle, rebuilt and held by John Giffard, was a serious undertaking; he died almost alone, in an unregarded "
    "corner of the field, hastening from some private errand to rejoin the troops holding the north bank of the Irfon "
    "against a determined English attack; the true story of 11 December will probably never be known; his death was "
    "decisive, for only Llywelyn could give life to the cause; Eleanor had died in childbirth in June 1282 and was "
    "buried in the friary at Llanfaes; their only child Gwenllian spent her days as a nun of Sempringham; Lloyd quotes "
    "the lament of Gruffydd ab yr Ynad Coch in English, ‘O God! that the sea might engulf the land! Why are we left to "
    "long-drawn weariness?’, and says the poet read the tragedy in the wind and rain, the waves on the grey beach and "
    "the roar of the wind-whipped oaks; it was for a far distant generation to see that the last prince had not lived "
    "in vain, but had helped to build the enduring fabric of Welsh nationality.",
    "Achos rhyfel 1282 oedd rheolaeth ormesol swyddogion y brenin yn yr ardaloedd a gymerwyd oddi ar Lywelyn, a "
    "thynnwyd y tywysog i’r maes nid cymaint gan ei gamweddau ei hun â chan y rhai a ddioddefodd ei hen ddeiliaid; "
    "atgoffai’r sefyllfa o 1256, pan wnaeth ei ffortiwn drwy wrando ar gri gwŷr y Pedwar Cantref; nos cyn Sul y Blodau "
    "cymerodd Dafydd Benarlâg drwy ymosodiad, ac yn yr wythnos wedyn ymosododd arglwyddi’r de ar Aberystwyth, "
    "Llanymddyfri a Charreg Cennen; pan ymunodd Llywelyn roedd y wlad gyfan ar dân; anfonodd Edward farchogion i "
    "glirio’r ffordd, daeth ei hun i ogledd Cymru a dechrau goresgyn Môn gyda morwyr y Pum Porthladd; ar 16 Mehefin "
    "trechwyd llu dan Iarll Caerloyw ger Llandeilo Fawr; ar 6 Tachwedd ymosodwyd ar ryw un ar bymtheg o farchogion a’u "
    "dilynwyr wrth groesi’r bont gychod dros y Fenai ger Bangor a’u gorchfygu; gwrthododd Llywelyn ymdrechion yr "
    "Archesgob Peckham i gyfryngu a’i gynnig o stad yn Lloegr gwerth £1,000 y flwyddyn; gan ofni gwarchae ar Eryri aeth "
    "i’r de i greu tro arall i’r rhyfel; yn Nhachwedd daeth i fryniau Buellt, lle’r oedd ennill y deiliaid Cymreig yn "
    "hawdd ond cipio’r castell, a ailadeiladwyd ac a ddelid gan John Giffard, yn orchwyl fawr; bu farw bron ar ei ben "
    "ei hun, mewn cornel ddi-sylw o’r maes, ar frys o ryw neges breifat i ailymuno â’r milwyr a ddaliai lan ogleddol "
    "Irfon rhag ymosodiad Seisnig penderfynol; mae’n debyg na wyddys byth wir hanes 11 Rhagfyr; roedd ei farw yn "
    "derfynol, oherwydd Llywelyn yn unig a allai roi bywyd i’r achos; bu farw Elinor wrth eni plentyn ym Mehefin 1282 "
    "a’i chladdu ym mrodordy Llan-faes; treuliodd eu hunig blentyn Gwenllian ei dyddiau’n lleian yn Sempringham; "
    "dyfynna Lloyd gwynfan Gruffudd ab yr Ynad Coch yn Saesneg, ‘O God! that the sea might engulf the land! Why are we "
    "left to long-drawn weariness?’, a dywed i’r bardd ddarllen y drasiedi yn y gwynt a’r glaw, y tonnau ar y traeth "
    "llwyd a rhu’r derw dan y gwynt; i genhedlaeth bell y perthynai gweld na fu’r tywysog olaf fyw yn ofer, ond iddo "
    "helpu i godi adeiladwaith parhaol cenedligrwydd Cymru."),
   _LL2)

# ---------------------------------------------------------------- Brut y Tywysogion
_c("t1c-brut-1278", _BRUT_S, "Brut y Tywysogion, the years 1277, 1278 and 1282", _BRUT_BY,
   ("1277: Owain the Red obtained from his brother Llywelyn the cantref of Lleyn, ‘with his full consent’; 1278: on the feast of St Edward the king, King Edward and Edmund his brother bestowed their cousin Eleanor, "
    "daughter of Simon de Montfort, on Llywelyn at the door of the great church in Worcester, and there they were "
    "married, ‘And the next day Llywelyn and Eleanor joyfully returned to Wales’; 1282: at the feast of St Mary of the "
    "equinox Gruffudd ap Maredudd ab Owain and Rhys ap Maelgwn took the town and castle of Aberystwyth, burned them and "
    "destroyed the rampart round them, ‘sparing the lives of the garrison, because the days of the passion were near’.",
    "1277: cafodd Owain Goch gantref Llŷn gan ei frawd Llywelyn, gyda’i lwyr gydsyniad; 1278: ar ŵyl Sant Edward frenin rhoddodd y Brenin Edward ac Edmwnd ei frawd eu cyfnither Elinor, merch Simon de "
    "Montfort, i Lywelyn wrth ddrws yr eglwys fawr yng Nghaerwrangon, ac yno y priodwyd hwy, a thrannoeth dychwelodd "
    "Llywelyn ac Elinor yn llawen i Gymru; 1282: ar ŵyl Fair y cyhydnos cymerodd Gruffudd ap Maredudd ab Owain a Rhys "
    "ap Maelgwn dref a chastell Aberystwyth, eu llosgi a dinistrio’r gaer o’u cwmpas, gan arbed bywydau’r garsiwn am "
    "fod dyddiau’r dioddefaint yn agos."),
   _BRUT)

# ---------------------------------------------------------------- Morris
_c("t1c-morris-1277", _MOR_S, "The Welsh Wars of Edward I, chapter III: The War of 1277 (pp. 111–112)", _MOR_BY,
   ("Before the war of 1277 Llywelyn retained the lands around Builth, whose castle he had destroyed long before, as "
    "well as the castle of Dolforwyn, to the dispossession of Roger de Mortimer, and the marches of Elvael and "
    "Ismynydd to the dispossession of Ralph de Tony; he occupied the greater part of Brecknock, refusing to submit to "
    "arbitration the claim of the Earl of Hereford, and occupied a third part of the Shropshire barony of Peter "
    "Corbet.",
    "Cyn rhyfel 1277 cadwai Llywelyn y tiroedd o gwmpas Buellt, y dinistriasai ei gastell ymhell cyn hynny, yn ogystal "
    "â chastell Dolforwyn, gan ddifeddiannu Roger de Mortimer, a gororau Elfael ac Is Mynydd, gan ddifeddiannu Ralph "
    "de Tony; meddiannodd y rhan fwyaf o Frycheiniog, gan wrthod rhoi hawl Iarll Henffordd i gymrodeddu, a meddiannodd "
    "draean barwniaeth Peter Corbet yn Swydd Amwythig."),
   _MOR)
_c("t1c-morris-1294", _MOR_S, "The Welsh Wars of Edward I, chapter VII: The Last Rising (pp. 240–243)", _MOR_BY,
   ("In 1294 Edward’s attention was fixed on France; writs called the fighting barons to Portsmouth by 1 September; "
    "foot were hard to raise in England, so Welsh contingents were called for, Grey to raise men from Flintshire and "
    "the Four Cantreds and Staundon from the three new counties of North Wales, by orders of 30 August; the levies "
    "were to be at Shrewsbury on 30 September, ‘the exact day of the Welsh rising’; on 1 October a report said Geoffrey "
    "Clement and Walter de Pederton had been murdered (the rumour of Pederton’s death was false); four days later a "
    "body of Welsh raised by Pederton, which had reached Winchester on the way to Portsmouth, was turned back; on the "
    "15th writs called the barons to a military council at Worcester and the second division for Gascony was "
    "countermanded; ‘the plain fact is the compulsory enlistment for service over the sea’; the rising at Cardigan, "
    "Builth, Bere, Denbigh and Carnarvon was simultaneous, and the war was dated from 30 September.",
    "Yn 1294 roedd sylw Edward ar Ffrainc; galwodd gwŷs y barwniaid ymladd i Portsmouth erbyn 1 Medi; anodd oedd codi "
    "gwŷr traed yn Lloegr, felly galwyd am finteioedd o Gymru, Grey i godi gwŷr o Sir y Fflint a’r Pedwar Cantref a "
    "Staundon o dair sir newydd gogledd Cymru, drwy orchmynion 30 Awst; roedd y llu i fod yn Amwythig ar 30 Medi, "
    "union ddiwrnod y gwrthryfel; ar 1 Hydref dywedwyd fod Geoffrey Clement a Walter de Pederton wedi’u lladd (roedd y "
    "si am Pederton yn gelwydd); bedwar diwrnod wedyn trowyd yn ôl fintai o Gymry a godasai Pederton, a oedd wedi "
    "cyrraedd Caerwynt ar y ffordd i Portsmouth; ar y 15fed galwodd gwysion y barwniaid i gyngor rhyfel yng "
    "Nghaerwrangon a dilëwyd ail adran y fyddin i Gasgwyn; ‘y ffaith blaen yw’r gorfodaeth i wasanaethu dros y môr’; "
    "torrodd y gwrthryfel yn Aberteifi, Buellt, y Bere, Dinbych a Chaernarfon ar yr un pryd, a dyddiwyd y rhyfel o 30 "
    "Medi."),
   _MOR)
_c("t1c-morris-1295", _MOR_S, "The Welsh Wars of Edward I, chapter VII: The Last Rising (pp. 259–266)", _MOR_BY,
   ("Roger de Molis at Llanbadarn was blockaded and cut off in February 1295; the king from Conway and William de "
    "Valence from Carmarthen ordered the Constable of Bristol to throw in relief, provisions, 5,000 quarrels and a "
    "dozen crossbows, received by Roger de Molis on 12 April; the king renewed the offensive with Grey’s squadron, "
    "about seventy crossbows and nearly 2,000 foot from Lancashire and Chester; on 9 and 10 April the army moved to "
    "Bangor; on 15 April Anglesey was occupied, headquarters fixed at Llanfaes, and Edward at once ordered the building "
    "of Beaumaris castle, William de Felton being constable; he forced 600 Welsh of Anglesey to join his army; leaving "
    "Anglesey on 6 May, for three weeks the army scoured the country round Dolgellau and pushed on to Harlech and "
    "Towyn; there is a list of seventy-four hostages from Carnarvonshire and Merioneth; Edward was a week at "
    "Llanbadarn, at Cardigan on 2 and 3 June, then at Emlyn, crossed Carmarthenshire, was on the watershed to "
    "Brecknock by Llanddausant and Llywel on 10 and 11 June, and at Merthyr Tydfil on 14 and 15 June; he took Glamorgan "
    "into his own hands, accepted the submission of the insurgents against the wishes of the earl and appointed Walter "
    "Hackelute custodian, the lands being restored to the earl the next autumn; he was at Brecon on 16 June, at "
    "Welshpool on 21 and 23 June and back at Conway by 30 June; on 9 and 10 July he was at Carnarvon, crossed to "
    "Anglesey where the work had begun, and was at Worcester on 21 July, eight months after opening his campaign; John "
    "de Havering, justiciar of North Wales, registered the garrisons, Criccieth with thirty-six men and Harlech with "
    "thirty-seven; a later Welsh chronicle says Madoc, still in arms, made a raid into Shropshire and was brought to "
    "surrender by Havering, and one English authority says Havering received the final submission; Edward kept Madoc in "
    "captivity; he commissioned Havering and William Sikun, constable of Conway, to inquire, on the grave complaint of "
    "the men of the community of North Wales, into the trespasses, injuries, extortions and oppressions done to them "
    "by sheriffs, bailiffs and ministers since the land came into the king’s hands.",
    "Ym Mis Chwefror 1295 roedd Roger de Molis yn Llanbadarn dan warchae ac wedi’i dorri i ffwrdd; gorchmynnodd y "
    "brenin o Gonwy a William de Valence o Gaerfyrddin i Gwnstabl Bryste anfon cymorth, bwyd, 5,000 o folltau a "
    "dwsin o fwâu croes, a dderbyniwyd gan Roger de Molis ar 12 Ebrill; ailddechreuodd y brenin ymosod gyda sgwadron "
    "Grey, rhyw saith deg o fwâu croes a bron 2,000 o wŷr traed o Swydd Gaerhirfryn a Swydd Gaer; ar 9 a 10 Ebrill "
    "symudodd y fyddin i Fangor; ar 15 Ebrill meddiannwyd Môn, gosodwyd y pencadlys yn Llan-faes, a gorchmynnodd "
    "Edward godi castell Biwmares ar unwaith, gyda William de Felton yn gwnstabl; gorfododd 600 o Gymry Môn i ymuno â’i "
    "fyddin; wedi gadael Môn ar 6 Mai bu’r fyddin am dair wythnos yn chwilio’r wlad o gwmpas Dolgellau ac yn gwthio "
    "ymlaen i Harlech a Thywyn; ceir rhestr o saith deg a phedwar o wystlon o Sir Gaernarfon a Meirionnydd; bu Edward "
    "wythnos yn Llanbadarn, yn Aberteifi ar 2 a 3 Mehefin, yna yn Emlyn, croesodd Sir Gaerfyrddin, roedd ar y "
    "trothwy i Frycheiniog heibio Llanddeusant a Llywel ar 10 ac 11 Mehefin, ac ym Merthyr Tudful ar 14 a 15 Mehefin; "
    "cymerodd Forgannwg i’w law ei hun, derbyniodd ymostyngiad y gwrthryfelwyr yn groes i ddymuniad yr iarll a "
    "phenodi Walter Hackelute yn geidwad, a rhoddwyd y tiroedd yn ôl i’r iarll yr hydref canlynol; roedd yn Aberhonddu "
    "ar 16 Mehefin, yn y Trallwng ar 21 a 23 Mehefin ac yn ôl yng Nghonwy erbyn 30 Mehefin; ar 9 a 10 Gorffennaf roedd "
    "yng Nghaernarfon, croesodd i Fôn lle’r oedd y gwaith wedi dechrau, ac roedd yng Nghaerwrangon ar 21 Gorffennaf, "
    "wyth mis wedi agor ei ymgyrch; cofrestrodd John de Havering, ustus gogledd Cymru, y garsiynau, Cricieth gyda "
    "thri deg chwech o wŷr a Harlech gyda thri deg saith; dywed cronicl Cymreig diweddarach i Fadog, ac yntau dan "
    "arfau o hyd, wneud cyrch i Swydd Amwythig a chael ei ddwyn i ildio gan Havering, a dywed un awdurdod Seisnig mai "
    "Havering a dderbyniodd yr ymostyngiad olaf; cadwodd Edward Fadog yn gaeth; comisiynodd Havering a William Sikun, "
    "cwnstabl Conwy, i ymchwilio, ar gŵyn ddifrifol gwŷr cymuned gogledd Cymru, i’r camweddau, yr anafiadau, y "
    "trawsfeddiannu a’r gormes a wnaed iddynt gan siryfion, beilïaid a swyddogion er pan ddaeth y wlad i ddwylo’r "
    "brenin."),
   _MOR)

_c("t1c-brad-66", _BRAD_S, _BRAD_T + ", chapter I (pp. 66–68)", _BRAD_BY,
   ("Llewelyn was universally recognised as the national leader, and the years 1257–58 were one long turmoil of war in "
    "every part of Wales; a battle on the Towy, which some chroniclers call the bloodiest ever fought between Welsh "
    "and English, ended in the worsting of the English and the loss of two thousand men; the Perfeddwlad had been "
    "granted to Prince Edward, then Earl of Chester, whose agents distinguished themselves for intolerable oppression, "
    "and Llewelyn swept it bare from the Conway to the Dee; Edward sent to Ireland for help, but the Irish ships were "
    "met at sea by Llewelyn’s and driven back; Henry drew together ‘the whole strength of England from St. Michael’s "
    "Mount to the river Tweed’, crossed the wasted Perfeddwlad and experienced the familiar sense of impotence on the "
    "Conway with its well defended forts and mountains alive with agile spearmen; Llewelyn’s followers to the number "
    "of ten thousand had bound themselves by oath to die rather than submit.",
    "Cydnabyddid Llywelyn ym mhobman yn arweinydd y genedl, a bu 1257–58 yn un cythrwfl hir o ryfel ym mhob rhan o "
    "Gymru; daeth brwydr ar Dywi, a eilw rhai croniclwyr y waedlyd erioed rhwng Cymry a Saeson, i ben drwy drechu’r "
    "Saeson a cholli dwy fil o wŷr; roedd y Berfeddwlad wedi’i rhoi i’r Tywysog Edward, Iarll Caer ar y pryd, a’i "
    "swyddogion yn enwog am ormes annioddefol, ac ysgubodd Llywelyn hi’n noeth o Gonwy i Ddyfrdwy; anfonodd Edward i "
    "Iwerddon am gymorth, ond cyfarfu llongau Llywelyn â llongau Iwerddon ar y môr a’u gyrru’n ôl; casglodd Harri "
    "holl nerth Lloegr o Fynydd Sant Mihangel hyd afon Tweed, croesodd y Berfeddwlad anrheithiedig a phrofi’r hen "
    "ddiymadferthedd ar lan Conwy gyda’i chaerau cryfion a’i mynyddoedd yn fyw o waywffonwyr chwim; roedd deng mil "
    "o ddilynwyr Llywelyn wedi rhwymo eu hunain drwy lw i farw yn hytrach nag ildio."),
   _BRAD)
_c("t1c-brad-74", _BRAD_S, _BRAD_T + ", chapter I (pp. 74–76)", _BRAD_BY,
   ("Matthew Paris wrote of an earlier Welsh stand that ‘Even Englishmen and foreigners were touched with pity and "
    "admiration’; the brothers wrote to Edward that ‘It was better for the kingdom at large that Wales should be "
    "governed by her own Princes, paying that homage to the King of England which they had never refused, than by "
    "greedy strangers whose only thought was to oppress her people, despoil her churches, and advance their own "
    "private interests’; the English army in Anglesey bridged the Menai with boats, and a strong detachment crossing "
    "before the bridge was complete was cut off and slain near Bangor in a fierce battle on the shore, many barons, "
    "knights and squires among them; Llewelyn reached Builth, where on 11 December he met his fate; it seems clear "
    "that he was tempted away from the main body of his army by treachery and slain when he was without arms in his "
    "hands; his head was sent to Edward at Conway, who sent it by sea to his army in Anglesey and then to London, "
    "where crowds met it outside the city and placed on it a wreath of ivy in mockery of the old Welsh prophecy that a "
    "prince of Welsh blood should once more be crowned in London; it was carried on the point of a lance through the "
    "streets and set above the gate of the Tower.",
    "Ysgrifennodd Matthew Paris am safiad Cymreig cynharach fod hyd yn oed Saeson ac estroniaid wedi’u cyffwrdd gan "
    "dosturi ac edmygedd; ysgrifennodd y brodyr at Edward mai gwell i’r deyrnas gyfan fyddai i Gymru gael ei "
    "llywodraethu gan ei thywysogion ei hun, yn talu i frenin Lloegr y wrogaeth na wrthodasant erioed, na chan "
    "estroniaid barus nad oedd ganddynt feddwl ond gormesu ei phobl, ysbeilio ei heglwysi a hyrwyddo eu lles eu "
    "hunain; pontiodd byddin Lloegr ym Môn y Fenai â chychod, a thorrwyd i ffwrdd fintai gref a groesodd cyn "
    "gorffen y bont a’i lladd ger Bangor mewn brwydr ffyrnig ar y traeth, llawer o farwniaid, marchogion ac yswainiaid "
    "yn eu plith; cyrhaeddodd Llywelyn Fuellt, lle cyfarfu â’i dynged ar 11 Rhagfyr; ymddengys yn glir iddo gael ei "
    "ddenu oddi wrth brif gorff ei fyddin drwy frad a’i ladd heb arf yn ei law; anfonwyd ei ben at Edward yng "
    "Nghonwy, a’i hanfonodd dros y môr at ei fyddin ym Môn ac yna i Lundain, lle cyfarfu tyrfaoedd ag ef y tu allan "
    "i’r ddinas a gosod torch o eiddew arno i wawdio’r hen broffwydoliaeth y coronid tywysog o waed Cymreig eto yn "
    "Llundain; cariwyd ef ar flaen gwaywffon drwy’r strydoedd a’i osod uwchben porth y Tŵr."),
   _BRAD)
_c("t1c-morris-south", _MOR_S, "The Welsh Wars of Edward I, chapter VII: The Last Rising (pp. 249–252)", _MOR_BY,
   ("In the west the head of the insurgents was ‘a young man of the name of Maelgwn, under whom the Welsh of the west "
    "did much harm in the neighbourhood of Pembroke and Cardigan’; the tenants of John de Hastings were also in "
    "revolt; the widow of Geoffrey Clement fled to Llanbadarn, and it may be that Cardigan was captured when her "
    "husband was killed; Llanbadarn was blockaded later, the Welsh unable to reduce it but cutting it off completely "
    "from relief by land; Glamorgan, quiet in all previous wars, also rose; the leader was a certain Morgan, or Rhys ap "
    "Morgan, whose ancestors had been dispossessed by the Clares; he declared himself in arms only against the Earl of "
    "Gloucester, not against the king, and is said to have completely driven the earl out of his lands and occupied "
    "the castle of Morlais; Langtoft’s verse says the earl had lost his lands in South Wales and Morgan had destroyed "
    "them, ‘Mes al rays Eduuard volt Morgan si ben noun’, but to King Edward Morgan wished nothing but good.",
    "Yn y gorllewin pennaeth y gwrthryfelwyr oedd ‘gŵr ieuanc o’r enw Maelgwn’, y gwnaeth Cymry’r gorllewin lawer o "
    "niwed dano o gwmpas Penfro ac Aberteifi; roedd deiliaid John de Hastings hefyd wedi codi; ffodd gweddw Geoffrey "
    "Clement i Lanbadarn, ac efallai i Aberteifi gael ei chipio pan laddwyd ei gŵr; rhoddwyd Llanbadarn dan warchae "
    "yn ddiweddarach, a’r Cymry, er na allent ei chymryd, yn ei thorri i ffwrdd yn llwyr ar y tir; cododd Morgannwg "
    "hefyd, a fu’n dawel ym mhob rhyfel cynt; yr arweinydd oedd rhyw Forgan, neu Rys ap Morgan, y difeddiannwyd ei "
    "hynafiaid gan y Clariaid; datganodd ei fod dan arfau yn erbyn Iarll Caerloyw yn unig, nid yn erbyn y brenin, a "
    "dywedir iddo yrru’r iarll yn llwyr o’i diroedd a meddiannu castell Morlais; dywed pennill Langtoft fod yr iarll "
    "wedi colli ei diroedd yn ne Cymru a Morgan wedi eu dinistrio, ond na ddymunai Morgan ddim ond da i’r Brenin "
    "Edward."),
   _MOR)

# ---------------------------------------------------------------- Lewis, 1849
_c("t1c-lewis-ruthin", _LEW_S, "Ruthin, in A Topographical Dictionary of Wales (1849)", _LEW_BY,
   ("Ruthin, a borough, market and assize town in the Vale of Clwyd; its Welsh name, Castell Côch yn Gwernvor, led "
    "historians to conclude there was a British fortress there before Edward I; Edward granted the place with the "
    "cantref of Dyffryn Clwyd to Reginald, second son of John de Grey, summoned to parliament in the fourteenth year of "
    "Edward I as Lord Grey of Ruthin; under the Greys the town prospered and had one of the best markets in the Vale "
    "of Clwyd; in 1400 Owain Glyndŵr made a sudden attack during the fair and, after some fruitless attempts on the "
    "castle, burnt the town and retreated in safety to the mountains; the castle and lordship stayed with the Greys, "
    "made earls of Kent by Edward IV, until Richard, Earl of Kent, sold them to Henry VII; Henry VIII granted them to "
    "Henry Fitzroy, Duke of Richmond, Elizabeth to Ambrose Dudley, Earl of Warwick, and James I leased them to Sir "
    "Francis Crane, who later bought them; garrisoned for the king in the civil war, the castle held out against Sir "
    "Thomas Myddelton and Colonel Mytton in 1644; Prince Maurice inspected the garrison in 1645; it was besieged by "
    "Major-General Mytton in February 1646 and surrendered on honourable terms in April, and the fortifications were "
    "demolished by order of parliament; after the Restoration it was bought by Sir Richard Myddelton, and the Hon. "
    "Frederick West added a castellated mansion to the ruins; the town stands on the summit and slope of a hill, with "
    "the Clwyd flowing at its foot and partly through it; markets on Monday and Saturday, and fairs through the year, "
    "one on 30 September; in the hay and corn harvests the farmers of the Vale of Clwyd came every morning to the "
    "market place to hire labourers with their scythes and reaping-hooks.",
    "Rhuthun, bwrdeistref, tref farchnad a thref y brawdlys yn Nyffryn Clwyd; arweiniodd ei henw Cymraeg, Castell Coch "
    "yng Ngwernfor, haneswyr i gasglu fod caer Frythonig yno cyn Edward I; rhoddodd Edward y lle gyda chantref Dyffryn "
    "Clwyd i Reginald, ail fab John de Grey, a wysiwyd i’r senedd ym mhedwaredd flwyddyn ar ddeg Edward I fel Arglwydd "
    "Grey o Ruthun; dan y Greyaid ffynnodd y dref a chafodd un o’r marchnadoedd gorau yn Nyffryn Clwyd; yn 1400 "
    "ymosododd Owain Glyndŵr yn ddirybudd adeg y ffair ac, wedi rhai ymgeisiau ofer ar y castell, llosgodd y dref ac "
    "encilio’n ddiogel i’r mynyddoedd; arhosodd y castell a’r arglwyddiaeth gyda’r Greyaid, a wnaed yn ieirll Caint "
    "gan Edward IV, nes i Richard, Iarll Caint, eu gwerthu i Harri VII; rhoddodd Harri VIII hwy i Henry Fitzroy, Dug "
    "Richmond, Elisabeth i Ambrose Dudley, Iarll Warwick, a rhoddodd Iago I hwy ar les i Syr Francis Crane, a’u prynodd "
    "wedyn; wedi’i warchodlu dros y brenin yn y rhyfel cartref, daliodd y castell yn erbyn Syr Thomas Myddelton a’r "
    "Cyrnol Mytton yn 1644; archwiliodd y Tywysog Maurice y garsiwn yn 1645; gwarchaewyd arno gan yr Uwchfrigadydd "
    "Mytton yn Chwefror 1646 ac ildiodd ar delerau anrhydeddus yn Ebrill, a chwalwyd yr amddiffynfeydd ar orchymyn y "
    "senedd; wedi’r Adferiad prynwyd ef gan Syr Richard Myddelton, ac ychwanegodd Frederick West blasty castellog at "
    "yr adfeilion; saif y dref ar gopa a llethr bryn, a Chlwyd yn llifo wrth ei droed a rhan drwyddi; marchnadoedd ar "
    "ddydd Llun a dydd Sadwrn, a ffeiriau drwy’r flwyddyn, un ar 30 Medi; yng nghynhaeaf y gwair a’r ŷd deuai "
    "ffermwyr Dyffryn Clwyd bob bore i’r farchnad i gyflogi gweithwyr gyda’u pladuriau a’u crymanau."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp356-368")
_c("t1c-lewis-coity", _LEW_S, "Coyty, otherwise Coity, in A Topographical Dictionary of Wales (1849)", _LEW_BY,
   ("Coyty or Coity, a parish on the eastern bank of the Ogmore, comprising the Higher hamlet, or manor of Coyty "
    "Wallia, and the Lower hamlet, or manor of Coyty Anglia, the latter part of the market town of Bridgend and known "
    "also as Oldcastle; 1,930 people, 459 in the Higher and 1,471 in the Lower hamlet; the Higher hamlet comprised 2,911 acres, 574 of them common or waste; the lordship was conferred by "
    "Fitz-Hamon on Sir Payne de Turberville, by whom Coyty Castle, ‘considerable even in its ruins’, was taken and "
    "completed; from the Turbervilles it passed to Sir Richard Berkrolles and then to the families of Gamage, Sydney "
    "and Wyndham, and in 1849 belonged to the Earl of Dunraven; the church of St Mary, judiciously restored, has much "
    "architectural interest, and on opening a grave in the chancel a vault was found holding the remains of Sir "
    "Gilbert Gamage and his lady; Davydd Hopkins, a poet admitted to the Gorsedd of Glamorgan in 1700, who presided at "
    "it in 1730, was a native of the parish.",
    "Coety, plwyf ar lan ddwyreiniol afon Ogwr, yn cynnwys y Drefgordd Uchaf, neu faenor Coety Wallia, a’r Drefgordd "
    "Isaf, neu faenor Coety Anglia, a’r olaf yn rhan o dref farchnad Pen-y-bont ac a elwid hefyd Oldcastle; 1,930 o "
    "bobl, 459 yn y Drefgordd Uchaf ac 1,471 yn yr Isaf; roedd y Drefgordd Uchaf yn 2,911 o erwau, 574 ohonynt yn gomin neu’n dir diffaith; rhoddwyd yr arglwyddiaeth gan Fitzhamon i Syr Payn de "
    "Turberville, a gymerodd ac a gwblhaodd gastell Coety, ‘sylweddol hyd yn oed yn ei adfeilion’; aeth gan y "
    "Turbervilles i Syr Richard Berkrolles ac yna i deuluoedd Gamage, Sydney a Wyndham, ac yn 1849 roedd yn eiddo i "
    "Iarll Dunraven; mae gan eglwys y Santes Fair, a adferwyd yn ddoeth, lawer o ddiddordeb pensaernïol, ac wrth agor "
    "bedd yn y gangell cafwyd claddgell yn dal gweddillion Syr Gilbert Gamage a’i wraig; brodor o’r plwyf oedd Dafydd "
    "Hopcyn, bardd a dderbyniwyd i Orsedd Morgannwg yn 1700 ac a lywyddodd ynddi yn 1730."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp262-273")


# ================================================================ Conwy castle taken, 1401
ADD["battle:conwy1401"] = dict(
    en=[
        "## The King Who Trusted Conwy",
        "Conwy had seen a king undone only two years before Gwilym’s men climbed in. In 1399 Richard II lay there while Henry of Bolingbroke marched on North Wales at the head of a great and gathering army.[[cite:t1c-brad-1399]]",
        "Bradley tells how Henry Percy, Earl of Northumberland, came into the great hall of Conwy Castle as a friendly and unarmed envoy, and told Richard that his cousin asked only that he ride back with him to London and summon a Parliament. The two men knelt before the altar of Conwy church and swore that they meant each other no harm.[[cite:t1c-brad-1399]]",
        "By the Welsh account, Bradley says, Owain Glyndŵr himself rode in the small band of horsemen who crossed the Conwy estuary with the king at dawn. On the headland of Rhos above Old Colwyn Richard saw the troops that Northumberland had hidden there, and knew it was too late to turn back.[[cite:t1c-brad-1399]]",
        "So the castle the Tudur brothers seized in 1401 was the castle from which their own lord had been led away. Gwilym, Rhys and their brother Goronwy had been in King Richard’s personal following, and on that Good Friday they struck at the house that had taken his throne.[[cite:t1c-brad-1399,t3a-dwb-ednyfed-pen]]",
        "## Fifteen Men-at-Arms",
        "The records show how small the king’s guard had been. Wylie found that Conwy was held by fifteen men-at-arms and sixty bowmen under John Massy of Puddington, and that on the evening of Good Friday all of them but five were at service in the town church.[[cite:t1c-wylie-conway]]",
        "With Gwilym ap Tudur came Hywel Fychan ap Madog ap Hywel and some forty others, and the castle fell to them with plenty of food inside. Rhys ap Tudur kept his own band in reserve in the mountains near by.[[cite:t1c-wylie-conway]]",
        "Massy, the captain who had been away from his post, was declared an outlaw, though he was pardoned once the castle was back in the king’s hands. The besiegers expected that the brothers could hold out until November, and plans were made to keep a hundred and twenty men-at-arms and three hundred bowmen before the walls to starve them out. Hotspur paid for the siege at his own cost, Wylie notes, ‘without the assistance of anyone, except the people of the country’.[[cite:t1c-wylie-conway]]",
        "## The Terms of Surrender",
        "Inside the walls the brothers bargained hard. As early as 13 April Hotspur heard that the men in the castle were willing to treat, and by 20 April he could offer terms: a free pardon to Gwilym and Rhys ap Tudur for all they had done since Parliament met, protection for six months against any suit by the townspeople of Conwy, and after that a trial before a jury half of whom should be Cymry.[[cite:t1c-wylie-conway]]",
        "Those terms were not settled at once, but in the end Gwilym won for himself, his brother and his friends their lives, their lands given back, a safe escort to their homes, and protection against every claim from the townspeople for the damage done to the town while the castle held out.[[cite:t1c-wylie-conway]]",
        "Wylie judged that everyone thought these terms far too generous at first, but that winning the castle back in good time more than covered the seeming humiliation. The Council agreed to them on 5 July, and the king granted the pardon.[[cite:t1c-wylie-conway]]",
        "## A King Turned Back",
        "The fall of Conwy had nearly brought Henry IV himself into Wales. At Wallingford he heard that Owain had gathered a band on the borders of Carmarthen, and he sent letters to the sheriffs of fourteen border and midland counties to meet him with all their force at Worcester.[[cite:t1c-wylie-conway]]",
        "He reached Worcester on Sunday 5 June and there learned that Conwy had been recovered and that Owain’s men had not entered England. After nine days he sent ships to guard the coasts, strengthened the border castles, and went back to London, leaving the war to his captains.[[cite:t1c-wylie-conway]]",
        "Bradley wrote that it was the coming surrender of Conwy, and the hopeful reports from Wales, that turned the king from his purpose that summer. Within weeks the panic on the border was worse than ever.[[cite:t1c-brad-147]]",
        "## Hotspur Leaves Wales",
        "Hotspur himself did not stay long. On 17 May he wrote from Denbigh pressing for his arrears of pay because of the desperate state of North Wales, and warned that if no money came he must give up his post and leave the country by the end of the month.[[cite:t1c-brad-percy]]",
        "At the end of May, at his own risk and cost, he marched against Owain’s men around Dolgellau with the Earl of Arundel and Sir Hugh Browe, and fought an action at the foot of Cadair Idris that settled nothing. Finding no answer to his appeals, he gave up all his posts in Wales and went back to the Scottish border, where he and his father were wardens of the Eastern March.[[cite:t1c-brad-percy]]",
        "Bradley believed that Owain had a special liking for the Percys even then, and that he and Hotspur very likely met that summer at some place unknown. Two years later, when Hotspur fell at Shrewsbury fighting against the king, Owain was far away at Carmarthen.[[cite:t1c-brad-percy,t1c-brad-207]]",
        "## With Owain Again",
        "Gwilym and Rhys did not go home and stay there. In 1402, Bradley writes, Owain came north and laid siege to Caernarfon, Harlech and Criccieth, and Rhys and Gwilym ap Tudur, ‘from the small stone manor-house in Anglesey that gave a dynasty to Britain’, were with him again, though Gwilym had won the king’s pardon at Conwy.[[cite:t1c-brad-1402]]",
        "Another of Owain’s trusted men in those years was Robert ap Maredudd of Cefn-y-fan and Gesail Gyfarch, near Criccieth. His brother Ieuan held Caernarfon Castle for the king with John Bolde, so that one brother was inside the walls and the other outside them with Owain.[[cite:t1c-brad-1402]]",
        "The house of Penmynydd had long been a friend of the poets. Iolo Goch, the poet of Owain’s court at Sycharth, counted the Penmynydd family among his chief patrons, as he did Owain Glyndŵr himself.[[cite:t3a-dwb-iolo]]",
        "So the brothers who held Edward’s great castle for a season came of a house that kept the ways of a Welsh lord’s hall, and they stood beside their cousin Owain from the first spring of the rising into the years of its greatest strength.[[cite:t1c-brad-1402,t3a-dwb-iolo]]",
    ],
    cy=[
        "## Y brenin a ymddiriedodd yng Nghonwy",
        "Roedd Conwy wedi gweld cwymp brenin ddwy flynedd yn unig cyn i wŷr Gwilym ddringo i mewn. Yn 1399 roedd Rhisiart II yno tra gorymdeithiai Harri Bolingbroke ar ogledd Cymru ar ben byddin fawr a gynyddai bob dydd.[[cite:t1c-brad-1399]]",
        "Mae Bradley yn adrodd sut y daeth Henry Percy, Iarll Northumberland, i neuadd fawr castell Conwy fel cennad cyfeillgar heb arfau, a dweud wrth Risiart mai’r cwbl a ofynnai ei gefnder oedd iddo farchogaeth yn ôl gydag ef i Lundain a galw Senedd. Penliniodd y ddau o flaen allor eglwys Conwy a thyngu nad oeddent yn bwriadu dim drwg i’w gilydd.[[cite:t1c-brad-1399]]",
        "Yn ôl yr hanes Cymreig, medd Bradley, roedd Owain Glyndŵr ei hun yn y fintai fach o farchogion a groesodd aber Conwy gyda’r brenin ar doriad gwawr. Ar bentir Rhos uwchben Hen Golwyn gwelodd Rhisiart y milwyr a guddiasai Northumberland yno, a gwyddai ei bod yn rhy hwyr i droi’n ôl.[[cite:t1c-brad-1399]]",
        "Felly’r castell a gipiodd y brodyr Tudur yn 1401 oedd y castell yr arweiniwyd eu harglwydd eu hunain ohono. Bu Gwilym, Rhys a’u brawd Goronwy yng ngosgordd bersonol y Brenin Rhisiart, ac ar y Groglith honno trawsant at y tŷ a gymerodd ei orsedd.[[cite:t1c-brad-1399,t3a-dwb-ednyfed-pen]]",
        "## Pymtheg o wŷr arfog",
        "Dengys y cofnodion mor fach oedd gwarchodlu’r brenin. Canfu Wylie mai pymtheg o wŷr arfog a thrigain o wŷr bwa dan John Massy o Puddington a ddaliai Gonwy, a bod pob un ond pump ohonynt mewn gwasanaeth yn eglwys y dref ar nos Wener y Groglith.[[cite:t1c-wylie-conway]]",
        "Gyda Gwilym ap Tudur daeth Hywel Fychan ap Madog ap Hywel a rhyw ddeugain arall, a syrthiodd y castell iddynt a digonedd o fwyd ynddo. Cadwodd Rhys ap Tudur ei fintai ei hun wrth gefn yn y mynyddoedd gerllaw.[[cite:t1c-wylie-conway]]",
        "Gwnaed Massy, y capten a fu i ffwrdd o’i swydd, yn herwr, er iddo gael pardwn wedi i’r castell ddod yn ôl i ddwylo’r brenin. Disgwyliai’r gwarchaewyr y gallai’r brodyr ddal hyd fis Tachwedd, a threfnwyd i gadw cant ac ugain o wŷr arfog a thri chant o wŷr bwa o flaen y muriau i’w newynu. Talodd Hotspur am y gwarchae ar ei gost ei hun, medd Wylie, heb gymorth neb ond pobl y wlad.[[cite:t1c-wylie-conway]]",
        "## Telerau’r ildio",
        "Y tu mewn i’r muriau bargeiniodd y brodyr yn galed. Mor gynnar â 13 Ebrill clywodd Hotspur fod y gwŷr yn y castell yn barod i drafod, ac erbyn 20 Ebrill gallai gynnig telerau: pardwn rhydd i Wilym a Rhys ap Tudur am bopeth a wnaethant er pan gyfarfu’r Senedd, nawdd am chwe mis rhag unrhyw achos gan wŷr tref Conwy, ac wedi hynny brawf gerbron rheithgor a’i hanner yn Gymry.[[cite:t1c-wylie-conway]]",
        "Ni setlwyd y telerau hynny ar unwaith, ond yn y diwedd enillodd Gwilym iddo’i hun, i’w frawd ac i’w gyfeillion eu bywydau, eu tiroedd yn ôl, hebrwng diogel i’w cartrefi, a nawdd rhag pob hawl gan wŷr y dref am y difrod a wnaed i’r dref tra daliai’r castell allan.[[cite:t1c-wylie-conway]]",
        "Barnai Wylie fod pawb ar y dechrau yn tybio bod y telerau hyn yn llawer rhy hael, ond bod ennill y castell yn ôl mewn pryd yn fwy na gwneud iawn am y cywilydd ymddangosiadol. Cytunodd y Cyngor iddynt ar 5 Gorffennaf, a rhoddodd y brenin y pardwn.[[cite:t1c-wylie-conway]]",
        "## Brenin a drodd yn ôl",
        "Bu bron i gwymp Conwy ddod â Harri IV ei hun i Gymru. Yn Wallingford clywodd fod Owain wedi casglu mintai ar ororau Caerfyrddin, ac anfonodd lythyrau at siryfion pedair sir ar ddeg ar y ffin ac yng nghanolbarth Lloegr i’w gyfarfod â’u holl lu yng Nghaerwrangon.[[cite:t1c-wylie-conway]]",
        "Cyrhaeddodd Gaerwrangon ddydd Sul 5 Mehefin a chlywed yno fod Conwy wedi’i adfer ac nad oedd gwŷr Owain wedi mynd i Loegr. Wedi naw diwrnod anfonodd longau i warchod y glannau, cryfhaodd gestyll y ffin, ac aeth yn ôl i Lundain gan adael y rhyfel i’w gapteiniaid.[[cite:t1c-wylie-conway]]",
        "Ysgrifennodd Bradley mai ildio agos Conwy, a’r adroddiadau gobeithiol o Gymru, a drodd y brenin o’i fwriad yr haf hwnnw. O fewn wythnosau roedd y panig ar y ffin yn waeth nag erioed.[[cite:t1c-brad-147]]",
        "## Hotspur yn gadael Cymru",
        "Nid arhosodd Hotspur ei hun yn hir. Ar 17 Mai ysgrifennodd o Ddinbych yn pwyso am ei ôl-dâl oherwydd cyflwr enbyd gogledd Cymru, a rhybuddio y byddai’n rhaid iddo, heb arian, roi’r gorau i’w swydd a gadael y wlad erbyn diwedd y mis.[[cite:t1c-brad-percy]]",
        "Ddiwedd Mai, ar ei fenter a’i gost ei hun, gorymdeithiodd yn erbyn gwŷr Owain o gwmpas Dolgellau gydag Iarll Arundel a Syr Hugh Browe, ac ymladd brwydr wrth droed Cadair Idris na setlodd ddim. Heb gael ateb i’w apeliadau, rhoddodd y gorau i’w holl swyddi yng Nghymru a mynd yn ôl i ffin yr Alban, lle’r oedd ef a’i dad yn wardeiniaid y Gororau Dwyreiniol.[[cite:t1c-brad-percy]]",
        "Credai Bradley fod gan Owain hoffter arbennig o’r Percyaid hyd yn oed bryd hynny, ac mai tebyg iawn i Owain a Hotspur gyfarfod yr haf hwnnw mewn lle nas gwyddys. Ddwy flynedd yn ddiweddarach, pan syrthiodd Hotspur yn Amwythig yn ymladd yn erbyn y brenin, roedd Owain ymhell i ffwrdd yng Nghaerfyrddin.[[cite:t1c-brad-percy,t1c-brad-207]]",
        "## Gydag Owain eto",
        "Nid aeth Gwilym a Rhys adref ac aros yno. Yn 1402, medd Bradley, daeth Owain i’r gogledd a gwarchae ar Gaernarfon, Harlech a Chricieth, ac roedd Rhys a Gwilym ap Tudur, ‘o’r faenor fach o gerrig ym Môn a roddodd linach i Brydain’, gydag ef eto, er i Wilym ennill pardwn y brenin yng Nghonwy.[[cite:t1c-brad-1402]]",
        "Un arall o wŷr ffyddlon Owain yn y blynyddoedd hynny oedd Robert ap Maredudd o Gefn-y-fan a Gesail Gyfarch, ger Cricieth. Daliai ei frawd Ieuan gastell Caernarfon dros y brenin gyda John Bolde, fel bod un brawd y tu mewn i’r muriau a’r llall y tu allan gydag Owain.[[cite:t1c-brad-1402]]",
        "Bu tŷ Penmynydd yn gyfaill i’r beirdd ers tro. Roedd Iolo Goch, bardd llys Owain yn Sycharth, yn cyfrif teulu Penmynydd ymhlith ei brif noddwyr, fel y cyfrifai Owain Glyndŵr ei hun.[[cite:t3a-dwb-iolo]]",
        "Felly roedd y brodyr a ddaliodd gastell mawr Edward am dymor yn hanu o dŷ a gadwai ffordd neuadd arglwydd Cymreig, a safasant wrth ochr eu cefnder Owain o wanwyn cyntaf y gwrthryfel hyd flynyddoedd ei nerth mwyaf.[[cite:t1c-brad-1402,t3a-dwb-iolo]]",
    ],
)

# ================================================================ Dolforwyn, 1277
ADD["battle:dolforwyn1277"] = dict(
    en=[
        "## A Prince Wary of the King",
        "That answer belonged to the years when Llywelyn and the new king, Edward I, grew apart. In September 1273 the prince could still write a friendly letter to Reginald de Grey, justiciar of Chester, thanking him for an invitation to the coronation and promising venison for the royal larder.[[cite:t1c-lloyd-1275]]",
        "But from Edward’s accession, Lloyd writes, distrust took the place of the old goodwill. The yearly payment under the peace of Montgomery stopped, Llywelyn could not be brought to swear fealty, and he was absent from the crowning of the new king on 19 August 1274.[[cite:t1c-lloyd-1275]]",
        "In September 1275 Edward came to Chester and Llywelyn was summoned to meet him there, but he did not come. Instead he laid his own complaints before the pope: the king had broken the peace and sheltered men who had fled from the prince. He would do homage, he said, if a safe place were named, but he would not risk his liberty and his princely power.[[cite:t1c-lloyd-1275]]",
        "## The Prince’s Lands on the March",
        "Llywelyn had good reason to guard what he held, for in those years his power reached deep into the March. Morris lists it: the lands around Builth, whose castle he had destroyed long before, and the castle of Dolforwyn itself, both claimed by Roger Mortimer; Elfael and Is Mynydd, claimed by Ralph de Tony; the greater part of Brycheiniog; and a third of Peter Corbet’s barony in Shropshire.[[cite:t1c-morris-1277]]",
        "Lloyd judged that the principality never looked so flourishing as in the year or two before Edward I cut it back to Gwynedd above Conwy. The lords of Wales were Llywelyn’s barons, and their homage was the ground of his title.[[cite:t1c-lloyd-powys]]",
        "In Powys Fadog, Gruffudd ap Madog of Maelor, who had held to the cause of Gwynedd from an early stage, died in December 1269 and was buried in his father’s abbey of Valle Crucis. When his four sons made provision for their mother in 1270, by a deed sealed at Dinas Brân Castle, they sent it to Llywelyn for his approval, ‘with the confirmation of Llywelyn, then prince of Wales’.[[cite:t1c-lloyd-powys]]",
        "## The Bride Taken at Sea",
        "Llywelyn had chosen a bride whose very name stirred the old quarrels of England: Eleanor, the only daughter of Simon de Montfort. Earl Simon had planned the match before his fall, and in 1275 it was taken up again, when Eleanor was twenty-three.[[cite:t1c-lloyd-1275]]",
        "They were married by proxy in her French home, and in the heart of the winter of 1275–76 Eleanor sailed for the coast of Wales with her brother Amaury, who was a churchman, and a company of knights and friars. Off the Isles of Scilly her ship was taken by vessels from Bristol. Eleanor was carried off to Windsor for safe keeping, and Amaury to the royal prison at Corfe.[[cite:t1c-lloyd-1275]]",
        "Even this did not bring Llywelyn to submit, and Lloyd judged that he had not misjudged the military strength of his position. At the end of 1276 Edward began to make ready for a war in Wales on a scale never seen before, and Lloyd notes that it cost the king £23,000 and twelve months of labour to bring the prince to terms.[[cite:t1c-lloyd-1275]]",
        "## The Two Halves of the War",
        "Lloyd saw the war of 1276–77 in two parts. From November to July the king’s captains cleared the ground from three bases, Chester, Montgomery and Carmarthen. The army from Montgomery, the same that besieged Dolforwyn, won southern Powys, and Cydewain, Kerry, Builth and Gwrtheyrnion for the king.[[cite:t1c-lloyd-1275]]",
        "In the summer Edward took the field himself and moved on Snowdonia by the coast road from Chester, building strongholds at Flint and Rhuddlan as he went. A fleet from the Cinque Ports lay off Anglesey and burned the harvest of that fruitful island, so that the prince in his mountain fastness was threatened with famine.[[cite:t1c-lloyd-1275]]",
        "Lloyd wrote that Edward had learned the secret of war against Gwynedd: to treat the wilderness of Snowdon as a natural fortress that could be starved into surrender by land and sea together. On 7 November 1277 Llywelyn agreed to the terms offered him.[[cite:t1c-lloyd-1275]]",
        "## The Treaty of Aberconwy",
        "By the treaty made at Aberconwy Llywelyn lost his conquests in the south and middle of Wales, and even the Middle Country between the Conwy and the Dee. His lands were now bounded by Gwynedd above Conwy, and of all the homages of the Welsh lords only five were left to him. He was to provide land for his brother Owain Goch, and the Brut says that Owain received the cantref of Llŷn from Llywelyn ‘with his full consent’.[[cite:t1c-lloyd-1275,t1c-brut-1278]]",
        "Yet he kept his title of prince of Wales. Soon after the treaty Edward let go the war payment of 50,000 marks and the yearly render of 1,000 marks for Anglesey, and Lloyd says that the king, though he kept a watchful eye on Llywelyn, held him in high personal regard. Some of the harsher terms were matters of form and were later waived, and one writer held that five vassals were left to the prince so that his title should not be shorn of its dignity.[[cite:t1c-lloyd-1275]]",
        "At Christmas Llywelyn went to London and did the homage so long held back, and in return he was promised his bride. Lloyd writes that the storm of 1277 was followed by a calm of four years, in which Llywelyn, convinced of the strength of Edward’s power, set himself to fill the dignified place in the realm still kept for him; a meeting near Rhuddlan in September 1278 showed the king he had nothing to fear.[[cite:t1c-lloyd-1275]]",
        "## The Wedding at Worcester",
        "On 13 October 1278 Llywelyn and Eleanor de Montfort were married at last in Worcester Cathedral, before the king and queen and a brilliant gathering of English magnates. The Annals of Osney say that Llywelyn won, ‘with a heart that leapt for joy, his beloved spouse, for whose loving embraces he had so long yearned’.[[cite:t1c-lloyd-1275]]",
        "The Brut tells it in its own words. On the feast of St Edward the king they were married at the door of the great church in Worcester, ‘And the next day Llywelyn and Eleanor joyfully returned to Wales’.[[cite:t1c-brut-1278]]",
        "So the prince who had built Dolforwyn in sight of Montgomery, and lost it to the king’s army for want of water, came home from Worcester with the bride whom the king’s ships had once seized. The castle in the Maiden’s Meadow was gone from him, but his title and his marriage were his own.[[cite:t1c-lloyd-1275,t1c-brut-1278]]",
    ],
    cy=[
        "## Tywysog yn wyliadwrus o’r brenin",
        "Perthyn yr ateb hwnnw i’r blynyddoedd pan dyfodd Llywelyn a’r brenin newydd, Edward I, ar wahân. Ym Medi 1273 gallai’r tywysog ysgrifennu llythyr cyfeillgar o hyd at Reginald de Grey, ustus Caer, yn diolch am wahoddiad i’r coroni ac yn addo cig carw i’r gegin frenhinol.[[cite:t1c-lloyd-1275]]",
        "Ond o esgyniad Edward, medd Lloyd, cymerodd drwgdybiaeth le’r hen ewyllys da. Peidiodd y tâl blynyddol dan heddwch Trefaldwyn, ni ellid cael Llywelyn i dyngu llw ffyddlondeb, ac roedd yn absennol o goroni’r brenin newydd ar 19 Awst 1274.[[cite:t1c-lloyd-1275]]",
        "Ym Medi 1275 daeth Edward i Gaer a gwysiwyd Llywelyn i’w gyfarfod yno, ond ni ddaeth. Yn hytrach gosododd ei gwynion ei hun gerbron y pab: roedd y brenin wedi torri’r heddwch a llochesu gwŷr a ffoesai rhag y tywysog. Fe wnâi wrogaeth, meddai, pe enwid lle diogel, ond ni fentrai ei ryddid a’i rym tywysogaidd.[[cite:t1c-lloyd-1275]]",
        "## Tiroedd y tywysog yn y Mers",
        "Roedd gan Lywelyn reswm da dros warchod yr hyn a ddaliai, oherwydd yn y blynyddoedd hynny cyrhaeddai ei rym yn ddwfn i’r Mers. Mae Morris yn eu rhestru: y tiroedd o gwmpas Buellt, y dinistriasai ei gastell ymhell cyn hynny, a chastell Dolforwyn ei hun, y ddau dan hawl Roger Mortimer; Elfael ac Is Mynydd, dan hawl Ralph de Tony; y rhan fwyaf o Frycheiniog; a thraean barwniaeth Peter Corbet yn Swydd Amwythig.[[cite:t1c-morris-1277]]",
        "Barnai Lloyd na bu golwg mor llewyrchus ar y dywysogaeth erioed ag yn y flwyddyn neu ddwy cyn i Edward I ei thorri’n ôl i Wynedd uwch Conwy. Arglwyddi Cymru oedd barwniaid Llywelyn, a’u gwrogaeth hwy oedd sail ei deitl.[[cite:t1c-lloyd-powys]]",
        "Ym Mhowys Fadog bu farw Gruffudd ap Madog o Faelor, a lynodd wrth achos Gwynedd o’r dechrau, yn Rhagfyr 1269 a’i gladdu yn abaty ei dad, Glyn y Groes. Pan wnaeth ei bedwar mab ddarpariaeth i’w mam yn 1270, mewn gweithred a seliwyd yng nghastell Dinas Brân, anfonasant hi at Lywelyn i’w chymeradwyo, ‘gyda chadarnhad Llywelyn, tywysog Cymru ar y pryd’.[[cite:t1c-lloyd-powys]]",
        "## Y briodferch a ddaliwyd ar y môr",
        "Roedd Llywelyn wedi dewis priodferch yr oedd ei henw’n unig yn deffro hen gwerylon Lloegr: Elinor, unig ferch Simon de Montfort. Roedd yr Iarll Simon wedi trefnu’r briodas cyn ei gwymp, ac yn 1275 codwyd y cynllun eto, pan oedd Elinor yn dair ar hugain.[[cite:t1c-lloyd-1275]]",
        "Priodwyd hwy drwy ddirprwy yn ei chartref yn Ffrainc, ac yng nghanol gaeaf 1275–76 hwyliodd Elinor am arfordir Cymru gyda’i brawd Amaury, a oedd yn ŵr eglwysig, a chwmni o farchogion a brodyr. Ger Ynysoedd Syllan daliwyd ei llong gan longau o Fryste. Aed ag Elinor i Windsor i’w chadw’n ddiogel, ac Amaury i garchar y brenin yn Corfe.[[cite:t1c-lloyd-1275]]",
        "Ni ddaeth hyd yn oed hyn â Llywelyn i ymostwng, a barnai Lloyd nad oedd wedi camfarnu nerth milwrol ei safle. Ddiwedd 1276 dechreuodd Edward baratoi at ryfel yng Nghymru ar raddfa na welwyd erioed o’r blaen, a noda Lloyd i’r rhyfel gostio £23,000 a deuddeng mis o lafur i’r brenin cyn dod â’r tywysog i delerau.[[cite:t1c-lloyd-1275]]",
        "## Dau hanner y rhyfel",
        "Gwelai Lloyd ryfel 1276–77 yn ddwy ran. O Dachwedd i Orffennaf cliriodd capteiniaid y brenin y tir o dair canolfan, Caer, Trefaldwyn a Chaerfyrddin. Enillodd y fyddin o Drefaldwyn, yr un a warchaeodd ar Ddolforwyn, dde Powys, a Chydewain, Ceri, Buellt a Gwrtheyrnion i’r brenin.[[cite:t1c-lloyd-1275]]",
        "Yn yr haf aeth Edward i’r maes ei hun a symud ar Eryri ar hyd ffordd yr arfordir o Gaer, gan godi amddiffynfeydd yn y Fflint a Rhuddlan wrth fynd. Gorweddai llynges o’r Pum Porthladd ger Môn a llosgi cynhaeaf yr ynys ffrwythlon honno, fel bod y tywysog yn ei gadarnle mynyddig dan fygythiad newyn.[[cite:t1c-lloyd-1275]]",
        "Ysgrifennodd Lloyd fod Edward wedi dysgu cyfrinach rhyfela yn erbyn Gwynedd: trin anialwch Eryri fel caer naturiol y gellid ei newynu i ildio drwy dir a môr ynghyd. Ar 7 Tachwedd 1277 cytunodd Llywelyn i’r telerau a gynigiwyd iddo.[[cite:t1c-lloyd-1275]]",
        "## Cytundeb Aberconwy",
        "Drwy’r cytundeb a wnaed yn Aberconwy collodd Llywelyn ei oresgyniadau yn y de a chanol Cymru, a hyd yn oed y Berfeddwlad rhwng Conwy a Dyfrdwy. Bellach Gwynedd uwch Conwy oedd terfyn ei diroedd, ac o holl wrogaethau arglwyddi Cymru dim ond pump a adawyd iddo. Roedd i roi tir i’w frawd Owain Goch, a dywed y Brut i Owain gael cantref Llŷn gan Lywelyn gyda’i lwyr gydsyniad.[[cite:t1c-lloyd-1275,t1c-brut-1278]]",
        "Eto cadwodd ei deitl, tywysog Cymru. Yn fuan wedi’r cytundeb maddeuodd Edward y tâl rhyfel o 50,000 o farciau a’r tâl blynyddol o 1,000 o farciau am Fôn, a dywed Lloyd fod y brenin, er iddo gadw llygad gwyliadwrus ar Lywelyn, yn ei barchu’n fawr. Materion ffurfiol oedd rhai o’r telerau llymaf a hepgorwyd hwy wedyn, a daliai un awdur i bump o ddeiliaid gael eu gadael i’r tywysog rhag i’w deitl golli ei urddas.[[cite:t1c-lloyd-1275]]",
        "Adeg y Nadolig aeth Llywelyn i Lundain a gwneud y wrogaeth a ataliwyd cyhyd, ac yn gyfnewid cafodd addewid o’i briodferch. Ysgrifenna Lloyd i storm 1277 gael ei dilyn gan dawelwch o bedair blynedd, pan ymroes Llywelyn, wedi’i argyhoeddi o nerth grym Edward, i lenwi’r lle urddasol yn y deyrnas a gedwid iddo o hyd; dangosodd cyfarfod ger Rhuddlan ym Medi 1278 i’r brenin nad oedd ganddo ddim i’w ofni.[[cite:t1c-lloyd-1275]]",
        "## Y briodas yng Nghaerwrangon",
        "Ar 13 Hydref 1278 priodwyd Llywelyn ac Elinor de Montfort o’r diwedd yn eglwys gadeiriol Caerwrangon, gerbron y brenin a’r frenhines a chynulliad disglair o wŷr mawr Lloegr. Dywed Annales Osney i Lywelyn ennill, ‘â chalon yn llamu o lawenydd, ei briod annwyl, y bu’n hiraethu cyhyd am ei chofleidiau serchus’.[[cite:t1c-lloyd-1275]]",
        "Mae’r Brut yn ei adrodd yn ei eiriau ei hun. Ar ŵyl Sant Edward frenin priodwyd hwy wrth ddrws yr eglwys fawr yng Nghaerwrangon, a thrannoeth dychwelodd Llywelyn ac Elinor yn llawen i Gymru.[[cite:t1c-brut-1278]]",
        "Felly daeth y tywysog a gododd Ddolforwyn yng ngolwg Trefaldwyn, ac a’i collodd i fyddin y brenin o eisiau dŵr, adref o Gaerwrangon gyda’r briodferch a ddaliwyd unwaith gan longau’r brenin. Roedd y castell yn Nôl Forwyn wedi mynd oddi arno, ond ei deitl a’i briodas oedd ei eiddo ei hun.[[cite:t1c-lloyd-1275,t1c-brut-1278]]",
    ],
)

# ================================================================ Mynydd Hyddgen, 1401
ADD["battle:hyddgen"] = dict(
    en=[
        "## Down the Severn",
        "From the mountains Owain came down into the Severn valley that summer. Bradley writes that he burned the small town of Montgomery on his way and came to a halt only at Welshpool, where the border borough lay between the hills, under the great red castle of Powys, then called ‘Pole’, the home of the Charltons.[[cite:b3h-brad-hyddgen]]",
        "There Edward Charlton, with his garrison and the levies of the neighbourhood, held the walls, and Owain drew off only after much hard fighting and the burning of all the suburbs of the town.[[cite:b3h-brad-hyddgen]]",
        "## Fear on the Border",
        "The cause of all Wales soon frightened the border. Bradley writes that the speed of Owain’s success spread terror along the March and something like panic in England, where people far from Wales talked of a Welsh invasion, and hard-riding messengers carried letters to the king from besieged lords and frightened abbots, begging him to come in person.[[cite:t1c-brad-147]]",
        "In June, while Conwy was in Welsh hands, Henry had planned to come and had summoned the sheriffs of fourteen counties to Worcester, but the coming surrender of Conwy turned him back. Now the prince of Wales was ordered forward with the levies of the four border counties, and on 18 September a proclamation called out the men of twenty-two western, southern and midland shires. Bradley marvels at how fast such levies gathered, and at how soon, after a week or two of marching in a hostile country, they were down to their last crust.[[cite:t1c-brad-147]]",
        "That proclamation itself gave the reason. The greater part of the able-bodied men of Wales, it said, had gone over to Owain.[[cite:t1c-brad-147]]",
        "## The King at Strata Florida",
        "By the opening of October the king and Prince Henry had entered Wales with a great army. On 8 October they were at Bangor and on the 9th at Caernarfon, where John Bolde held the castle with about a hundred men. Not a Cymro was to be seen: the barns were empty, and the pastures bare of their cattle and mountain sheep.[[cite:t1c-brad-147]]",
        "For once the weather favoured them, Bradley says, and the long thin train wound through the valleys in the October sun. They swept round the western edge of the mountains of Snowdon and came down into Ceredigion, where the king halted at the great Cistercian abbey of Strata Florida, Ystrad Fflur. Bradley writes that it had shared with Aberconwy the honour of making and keeping the records of Wales, and that beneath the forty spreading yews of its cemetery lay eleven Welsh princes of the twelfth and thirteenth centuries, and perhaps Dafydd ap Gwilym, the greatest Welsh poet of the age.[[cite:t1c-brad-147]]",
        "Adam of Usk, who lived through these years, wrote that the English spared not even Strata Florida, where the king lodged and stabled his horses in the church. Bradley adds that the monks were turned out on to the highway.[[cite:b3h-usk-1401,t1c-brad-147]]",
        "Meanwhile Owain’s quick-moving men showed themselves in Ceredigion, harrying the flanks and rear of the royal army and cutting off its supplies, while Owain, too wary to risk a battle, left hunger to do his work for him.[[cite:t1c-brad-147]]",
        "## Llywelyn ap Gruffudd Fychan of Caeo",
        "While the king sought in vain to bring Owain to battle, a gentleman of the country, Llywelyn ap Gruffudd Fychan of Caeo, stepped into the story. Bradley says he was a man of such standing that sixteen casks of wine a year were drunk in his house.[[cite:t1c-brad-147]]",
        "He offered to guide the king’s troops to a place where they might take Owain, and instead led them astray, to their great cost. Then he declared openly that he had two sons serving with Glyndŵr and that his heart was with them and their leader, and he gave his life for it.[[cite:t1c-brad-147]]",
        "Bradley called him a hero, ‘whose name, one is glad to think, has been rescued from oblivion’. His son Rhys ap Gruffudd ap Llywelyn was among Owain’s captains when the south rose in 1403.[[cite:t1c-brad-147,t1c-brad-190]]",
        "## Pardons and Promises",
        "The king crossed the Montgomery hills, went down the Severn valley and was at Shrewsbury before the end of October, where he disbanded his army, taking with him, by Adam of Usk’s account, a thousand children of Wales as captives. Bradley wrote that he left behind him a Wales more encouraged than before, with Owain’s name in no way lessened.[[cite:t1c-brad-147]]",
        "He issued a pardon to the commons of Cardigan, with leave to buy back their lands, and said that they might keep their own language, Cymraeg (Welsh). Adam of Usk records the same pardon, and that they were allowed to use their own tongue.[[cite:t1c-brad-147,b3h-usk-1401]]",
        "Yet, Bradley adds, at that very time the Cymry of Ceredigion were masters of the country. No Englishman was safe a bowshot from the castles, and Owain was in all but name their prince.[[cite:t1c-brad-147]]",
        "## Letters Over the Sea",
        "The victory had given Owain a name beyond Wales as well. That winter, Bradley tells, he was sending letters to the King of Scotland and to the native lords of Ireland, asking for their help.[[cite:t1c-brad-157]]",
        "At the same time a knight of Ceredigion, Dafydd ab Ieuan Goch, who had fought for twenty years against the Saracens beside the Christians of the East, was sent by the King of France to the King of Scotland on Owain’s behalf. English sailors took him on the way, and he was held in the Tower of London.[[cite:t1c-brad-157]]",
        "## Winter in the Hills",
        "For the winter of 1401–02 Lord Rutland was made governor of North Wales, and the Earl of Worcester, Hotspur’s uncle, was left to face Owain in the south. It was the season, Bradley says, when Owain and his men could fight but English armies could not.[[cite:t1c-brad-147]]",
        "The castles of the southern March were made ready and stocked with food: Lampeter, Cardigan and Builth, Llandovery and Carmarthen, with the high towers of Montgomery and Powys watching over the Severn. Owain went north into Caernarfonshire and appeared before its stubborn capital. Adam of Usk says that on 2 November, the morrow of All Hallows, Owain unfurled his standard there in the midst of a great host, a golden dragon on a white field.[[cite:t1c-brad-147,b3h-usk-1401]]",
        "Only months before, he had stood on Pumlumon with a few hundred men. Now his standard was before the walls of Caernarfon and his letters were on their way to Scotland and Ireland. It was the fight on Mynydd Hyddgen that had opened the way to all of it.[[cite:t1c-brad-147,t1c-brad-157]]",
    ],
    cy=[
        "## I lawr dyffryn Hafren",
        "O’r mynyddoedd daeth Owain i lawr i ddyffryn Hafren yr haf hwnnw. Dywed Bradley iddo losgi tref fechan Trefaldwyn ar ei ffordd a dod i aros yn unig yn y Trallwng, lle gorweddai’r fwrdeistref ar y ffin rhwng y bryniau, dan gastell coch mawr Powys, a elwid bryd hynny ‘Pole’, cartref teulu Charlton.[[cite:b3h-brad-hyddgen]]",
        "Yno daliodd Edward Charlton, gyda’i garsiwn a llu’r gymdogaeth, y muriau, a chiliodd Owain yn unig wedi llawer o ymladd caled a llosgi holl faestrefi’r dref.[[cite:b3h-brad-hyddgen]]",
        "## Ofn ar y ffin",
        "Buan y dychrynodd achos Cymru gyfan y ffin. Ysgrifenna Bradley i gyflymder llwyddiant Owain ledu arswyd ar hyd y Mers a rhywbeth tebyg i banig yn Lloegr, lle siaradai pobl ymhell o Gymru am oresgyniad gan y Cymry, a negeswyr ar garlam yn cludo llythyrau at y brenin gan arglwyddi dan warchae ac abadau ofnus, yn erfyn arno ddod ei hun.[[cite:t1c-brad-147]]",
        "Ym Mehefin, tra oedd Conwy yn nwylo’r Cymry, roedd Harri wedi bwriadu dod ac wedi gwysio siryfion pedair sir ar ddeg i Gaerwrangon, ond trodd ildio agos Conwy ef yn ôl. Bellach gorchmynnwyd tywysog Cymru ymlaen gyda llu pedair sir y ffin, ac ar 18 Medi galwodd cyhoeddiad allan wŷr dwy sir ar hugain yn y gorllewin, y de a’r canolbarth. Rhyfedda Bradley mor gyflym y casglai lluoedd o’r fath, ac mor fuan, wedi wythnos neu ddwy o orymdeithio mewn gwlad elyniaethus, yr oeddent i lawr i’w crystyn olaf.[[cite:t1c-brad-147]]",
        "Rhoddai’r cyhoeddiad hwnnw ei hun y rheswm. Roedd y rhan fwyaf o wŷr abl Cymru, meddai, wedi mynd drosodd at Owain.[[cite:t1c-brad-147]]",
        "## Y brenin yn Ystrad Fflur",
        "Erbyn dechrau Hydref roedd y brenin a’r Tywysog Harri wedi dod i Gymru gyda byddin fawr. Ar 8 Hydref roeddent ym Mangor ac ar y 9fed yng Nghaernarfon, lle daliai John Bolde y castell gyda thua chant o wŷr. Nid oedd yr un Cymro i’w weld: roedd yr ysguboriau’n wag, a’r porfeydd yn amddifad o’u gwartheg a’u defaid mynydd.[[cite:t1c-brad-147]]",
        "Am unwaith roedd y tywydd o’u plaid, medd Bradley, a nadreddai’r llinyn hir main drwy’r cymoedd yn haul Hydref. Ysgubasant o gwmpas ymyl orllewinol mynyddoedd Eryri a dod i lawr i Geredigion, lle arhosodd y brenin yn abaty mawr y Sistersiaid yn Ystrad Fflur. Dywed Bradley iddo rannu gydag Aberconwy yr anrhydedd o lunio a chadw cofnodion Cymru, a bod un ar ddeg o dywysogion Cymru’r ddeuddegfed a’r drydedd ganrif ar ddeg yn gorwedd dan ddeugain ywen lydan ei fynwent, ac efallai Dafydd ap Gwilym, bardd mwyaf yr oes.[[cite:t1c-brad-147]]",
        "Ysgrifennodd Adda o Frynbuga, a fu fyw drwy’r blynyddoedd hyn, nad arbedodd y Saeson hyd yn oed Ystrad Fflur, lle lletyodd y brenin a stablu ei geffylau yn yr eglwys. Ychwanega Bradley i’r mynaich gael eu troi allan i’r briffordd.[[cite:b3h-usk-1401,t1c-brad-147]]",
        "Yn y cyfamser ymddangosodd gwŷr chwim Owain yng Ngheredigion, gan flino ystlysau a chefn y fyddin frenhinol a thorri ei chyflenwadau, tra gadawai Owain, yn rhy gyfrwys i fentro brwydr, i newyn wneud ei waith drosto.[[cite:t1c-brad-147]]",
        "## Llywelyn ap Gruffudd Fychan o Gaeo",
        "Tra ceisiai’r brenin yn ofer ddod ag Owain i frwydr, camodd gŵr bonheddig o’r wlad, Llywelyn ap Gruffudd Fychan o Gaeo, i’r hanes. Dywed Bradley ei fod yn ŵr o’r fath safle nes yr yfid un ar bymtheg o gasgenni gwin y flwyddyn yn ei dŷ.[[cite:t1c-brad-147]]",
        "Cynigiodd dywys milwyr y brenin i le y gallent ddal Owain, ond yn hytrach eu harwain ar gyfeiliorn, er eu colled fawr. Yna datganodd yn agored fod ganddo ddau fab yn gwasanaethu gyda Glyndŵr a bod ei galon gyda hwy a’u harweinydd, a rhoddodd ei fywyd am hynny.[[cite:t1c-brad-147]]",
        "Galwodd Bradley ef yn arwr, un yr achubwyd ei enw, da gennym feddwl, rhag angof. Roedd ei fab Rhys ap Gruffudd ap Llywelyn ymhlith capteiniaid Owain pan gododd y de yn 1403.[[cite:t1c-brad-147,t1c-brad-190]]",
        "## Pardynau ac addewidion",
        "Croesodd y brenin fryniau Trefaldwyn, aeth i lawr dyffryn Hafren ac roedd yn Amwythig cyn diwedd Hydref, lle chwalodd ei fyddin, gan ddwyn gydag ef, yn ôl Adda o Frynbuga, fil o blant Cymru’n gaethion. Ysgrifennodd Bradley iddo adael ar ei ôl Gymru a gafodd fwy o galondid nag o’r blaen, heb leihau dim ar enw Owain.[[cite:t1c-brad-147]]",
        "Rhoddodd bardwn i gyffredin Ceredigion, gyda hawl i brynu eu tiroedd yn ôl, a dweud y caent gadw eu hiaith eu hunain, y Gymraeg. Mae Adda o Frynbuga yn cofnodi’r un pardwn, a’u bod wedi cael defnyddio eu hiaith eu hunain.[[cite:t1c-brad-147,b3h-usk-1401]]",
        "Eto, ychwanega Bradley, yr union adeg honno Cymry Ceredigion oedd meistri’r wlad. Nid oedd yr un Sais yn ddiogel ergyd bwa o’r cestyll, ac Owain oedd eu tywysog ym mhopeth ond enw.[[cite:t1c-brad-147]]",
        "## Llythyrau dros y môr",
        "Roedd y fuddugoliaeth wedi rhoi enw i Owain y tu hwnt i Gymru hefyd. Y gaeaf hwnnw, medd Bradley, roedd yn anfon llythyrau at frenin yr Alban ac at arglwyddi brodorol Iwerddon, yn gofyn am eu cymorth.[[cite:t1c-brad-157]]",
        "Ar yr un pryd anfonwyd marchog o Geredigion, Dafydd ab Ieuan Goch, a fu’n ymladd am ugain mlynedd yn erbyn y Saraseniaid ochr yn ochr â Christnogion y Dwyrain, gan frenin Ffrainc at frenin yr Alban ar ran Owain. Daliwyd ef ar y ffordd gan longwyr o Saeson, a’i gadw yn Nhŵr Llundain.[[cite:t1c-brad-157]]",
        "## Gaeaf yn y bryniau",
        "Ar gyfer gaeaf 1401–02 gwnaed yr Arglwydd Rutland yn llywodraethwr gogledd Cymru, a gadawyd Iarll Caerwrangon, ewythr Hotspur, i wynebu Owain yn y de. Dyma’r tymor, medd Bradley, pan allai Owain a’i wŷr ymladd ond na allai byddinoedd Lloegr.[[cite:t1c-brad-147]]",
        "Paratowyd cestyll Mers y de a’u llenwi â bwyd: Llanbedr, Aberteifi a Llanfair-ym-Muallt, Llanymddyfri a Chaerfyrddin, gyda thyrau uchel Trefaldwyn a Phowys yn gwylio dros Hafren. Aeth Owain i’r gogledd i Sir Gaernarfon ac ymddangos o flaen ei phrifddinas gyndyn. Dywed Adda o Frynbuga i Owain, ar 2 Tachwedd, trannoeth yr Holl Saint, ddadorchuddio ei faner yno yng nghanol llu mawr, draig aur ar faes gwyn.[[cite:t1c-brad-147,b3h-usk-1401]]",
        "Ychydig fisoedd ynghynt roedd wedi sefyll ar Bumlumon gydag ychydig gannoedd o wŷr. Bellach roedd ei faner o flaen muriau Caernarfon a’i lythyrau ar eu ffordd i’r Alban ac Iwerddon. Y frwydr ar Fynydd Hyddgen a agorodd y ffordd i’r cyfan.[[cite:t1c-brad-147,t1c-brad-157]]",
    ],
)

# ================================================================ Ruthin, 1400
ADD["battle:ruthin1400"] = dict(
    en=[
        "## Where Grey Was Taken",
        "Where the lord of Ruthin was taken is not certain. One tradition puts the fight close to Ruthin itself; another says it was at Bryn Saith Marchog, ‘the hill of the seven knights’, half way to Corwen.[[cite:b3h-brad-grey2]]",
        "Grey was carried at once deep into the mountains, where no one could hope to rescue him, and shut up in the castle of Dolbadarn, whose lonely tower still stands between the lakes of Llanberis at the foot of Snowdon. Bradley notes that so great a prisoner was worth more than his weight in gold to Owain, and gold was of the greatest value to his cause.[[cite:t1c-brad-157]]",
        "## Ten Thousand Marks",
        "The king was deeply troubled by the fate of his friend, but rescue was out of the question. The heart of Snowdonia, Bradley wrote, was then almost as far beyond his reach as Greenland, and he had the Scots on his hands besides.[[cite:t1c-brad-157]]",
        "Grey’s captivity lasted nearly a year. Not until the following October did the king name a commission to treat for his ransom: Sir William de Roos, Sir Richard de Grey, Sir William de Willoughby, Sir William de Zouche, Sir Hugh Hals and six others.[[cite:t1c-brad-157]]",
        "Owain agreed to set his prisoner free for ten thousand marks: six thousand to be paid within a month, and hostages, Grey’s eldest son among them, to be handed over as surety for the other four thousand.[[cite:t1c-brad-157]]",
        "To find the money the Bishop of London and others were ordered to sell Grey’s manor of Hertleigh in Kent, and for six years Grey was let off the heavy tax laid on lords who lived away from their Irish lands, a third of all their rents. Adam of Usk heard that the ransom came to sixteen thousand pounds in gold.[[cite:t1c-brad-157,b3h-usk-1402]]",
        "## Owain and His Council",
        "Wylie, working from the records, adds to the story of the ransom. Grey, he found, had been held close for eight months in the mountains before he agreed to buy his freedom: ten thousand marks, six thousand of them before St Martin’s Day, 11 November, and his eldest son to stay with the Cymry as a hostage until the whole was paid.[[cite:t1c-wylie-grey]]",
        "On 13 October 1402 the king’s council ordered talks to begin at once, and on 16 October the House of Commons asked for the same. Wylie points out that now, for the first time, the business was to be done with ‘the aforesaid Owen and his Council’: the rising had become a government, and England was treating with it.[[cite:t1c-wylie-grey]]",
        "Grey was set free in the end. On 29 January 1404 he stood in person in the Chancery in London to witness a deed.[[cite:t1c-wylie-grey]]",
        "## Grey’s Warning",
        "Grey had seen the storm coming. In the summer of 1400 the king, intent on Scotland, told the border lords to try to calm the country by gentle means; but on 23 June Grey wrote from Ruthin to the Council and the prince that stronger measures were needed, and that unless a speedy remedy were found, ‘this woll be an unruely cuntree within short tyme’.[[cite:t1c-wylie-grey]]",
        "Wylie also tells the winter raid of 1402 in more detail than the other writers. On 30 January Owain’s men burned the town, plundered its lands and drove the cattle off to the banks of the Dee; a few days later he came back with only part of his force, drew Grey out by a pretended retreat and closed the trap. Owain spared the neighbouring lands of Denbigh and the estates of the Mortimers.[[cite:t1c-wylie-grey]]",
        "## The Lords of the Red Castle",
        "Ruthin’s own story runs back to the conquest. Samuel Lewis’s Topographical Dictionary of Wales, of 1849, gives its old Welsh name as Castell Coch yng Ngwernfor, the Red Castle in Gwernfor, which led historians to think that there had been a fortress of the Britons there before Edward I built his castle.[[cite:t1c-lewis-ruthin]]",
        "Edward granted the castle, with the cantref of Dyffryn Clwyd, to Reginald, second son of John de Grey, and Reginald was summoned to Parliament in the fourteenth year of Edward’s reign as Lord Grey of Ruthin. Under the Greys the town grew prosperous and had one of the best markets in the Vale of Clwyd.[[cite:t1c-lewis-ruthin]]",
        "Lewis tells the attack of 1400 in a few words: Owain made a sudden attack on the town during its fair and, after some vain attempts on the castle, burned the town and went back in safety to the mountains.[[cite:t1c-lewis-ruthin]]",
        "The castle and lordship stayed with the Greys, whom Edward IV made earls of Kent, until Richard, Earl of Kent, sold them to Henry VII. Henry VIII gave them to Henry Fitzroy, Duke of Richmond, and Elizabeth to Ambrose Dudley, Earl of Warwick; James I leased them to Sir Francis Crane, who later bought them.[[cite:t1c-lewis-ruthin]]",
        "## The Castle in the Civil War",
        "Ruthin Castle stood siege again in the wars of the seventeenth century. It was held for Charles I, and in 1644 Sir Thomas Myddelton and Colonel Mytton attacked it but could not take it. In 1645 Prince Maurice passed through the town and inspected its garrison on his way through North Wales to Chester.[[cite:t1c-lewis-ruthin]]",
        "In February 1646 Major-General Mytton laid siege to it again with a strong force, and after a stubborn defence the garrison gave it up on honourable terms in April. Parliament then had its fortifications thrown down.[[cite:t1c-lewis-ruthin]]",
        "After the Restoration the castle and its lands were bought by Sir Richard Myddelton, and in Lewis’s own day a castellated mansion had been built on to the ruins by Frederick West, whose son held the lordship.[[cite:t1c-lewis-ruthin]]",
        "## The Fair Goes On",
        "The fair that Owain fell upon in 1400 was not the town’s last. In Lewis’s day Ruthin held a market every Monday and another on Saturday, and fairs through the year, one of them on 30 September.[[cite:t1c-lewis-ruthin]]",
        "In the hay and corn harvests, Lewis wrote, the farmers of the Vale of Clwyd came every morning to the market place to hire labourers for the day, who gathered there with their scythes and reaping-hooks.[[cite:t1c-lewis-ruthin]]",
        "He describes the town standing on the top and slope of a hill in the Vale of Clwyd, with the river flowing at its foot and partly through it, and the Clwydian hills rising beyond. It was into that vale, on a fair day in September 1400, that Owain’s men came over the hills, and from that town the great rising of the Cymry spread across all Wales.[[cite:t1c-lewis-ruthin,b3h-brad-grey1]]",
    ],
    cy=[
        "## Lle daliwyd Grey",
        "Nid yw’n sicr ble y daliwyd arglwydd Rhuthun. Mae un traddodiad yn gosod yr ymladd yn agos at Ruthun ei hun; dywed un arall mai ym Mryn Saith Marchog, hanner ffordd i Gorwen, y bu.[[cite:b3h-brad-grey2]]",
        "Aed â Grey ar unwaith yn ddwfn i’r mynyddoedd, lle na allai neb obeithio ei achub, a’i gau yng nghastell Dolbadarn, y saif ei dŵr unig o hyd rhwng llynnoedd Llanberis wrth droed yr Wyddfa. Noda Bradley fod carcharor mor fawr yn werth mwy na’i bwysau mewn aur i Owain, ac roedd aur o’r gwerth mwyaf i’w achos.[[cite:t1c-brad-157]]",
        "## Deng mil o farciau",
        "Roedd tynged ei gyfaill yn poeni’r brenin yn fawr, ond nid oedd sôn am ei achub. Roedd calon Eryri, ysgrifennodd Bradley, bron mor bell o’i gyrraedd bryd hynny â’r Ynys Las, ac roedd yr Albanwyr ar ei ddwylo hefyd.[[cite:t1c-brad-157]]",
        "Parodd caethiwed Grey bron i flwyddyn. Nid tan y mis Hydref canlynol yr enwodd y brenin gomisiwn i drafod ei bridwerth: Syr William de Roos, Syr Richard de Grey, Syr William de Willoughby, Syr William de Zouche, Syr Hugh Hals a chwech arall.[[cite:t1c-brad-157]]",
        "Cytunodd Owain i ryddhau ei garcharor am ddeng mil o farciau: chwe mil i’w talu o fewn mis, a gwystlon, mab hynaf Grey yn eu plith, i’w trosglwyddo’n feichiau am y pedair mil arall.[[cite:t1c-brad-157]]",
        "I gael yr arian gorchmynnwyd Esgob Llundain ac eraill i werthu maenor Hertleigh yng Nghaint, eiddo Grey, ac am chwe blynedd esgusodwyd Grey rhag y dreth drom ar arglwyddi a drigai i ffwrdd o’u tiroedd yn Iwerddon, sef traean eu holl renti. Clywodd Adda o Frynbuga fod y pridwerth yn un mil ar bymtheg o bunnoedd mewn aur.[[cite:t1c-brad-157,b3h-usk-1402]]",
        "## Owain a’i Gyngor",
        "Mae Wylie, gan weithio o’r cofnodion, yn ychwanegu at hanes y pridwerth. Canfu fod Grey wedi’i gadw’n gaeth am wyth mis yn y mynyddoedd cyn iddo gytuno i brynu ei ryddid: deng mil o farciau, chwe mil ohonynt cyn Gŵyl Martin, 11 Tachwedd, a’i fab hynaf i aros gyda’r Cymry’n wystl nes talu’r cyfan.[[cite:t1c-wylie-grey]]",
        "Ar 13 Hydref 1402 gorchmynnodd cyngor y brenin ddechrau trafod ar unwaith, ac ar 16 Hydref gofynnodd Tŷ’r Cyffredin am yr un peth. Noda Wylie mai yn awr, am y tro cyntaf, yr oedd y busnes i’w drafod â ‘yr Owain dywededig a’i Gyngor’: roedd y gwrthryfel wedi dod yn llywodraeth, a Lloegr yn trafod â hi.[[cite:t1c-wylie-grey]]",
        "Rhyddhawyd Grey yn y diwedd. Ar 29 Ionawr 1404 safodd yn bersonol yn y Siawnsri yn Llundain i dystio i weithred.[[cite:t1c-wylie-grey]]",
        "## Rhybudd Grey",
        "Roedd Grey wedi gweld y storm yn dod. Yn haf 1400 dywedodd y brenin, a’i fryd ar yr Alban, wrth arglwyddi’r ffin am geisio tawelu’r wlad drwy ddulliau tyner; ond ar 23 Mehefin ysgrifennodd Grey o Ruthun at y Cyngor a’r tywysog fod angen mesurau cryfach, ac oni cheid meddyginiaeth fuan y byddai’r wlad yn afreolus o fewn byr amser.[[cite:t1c-wylie-grey]]",
        "Mae Wylie hefyd yn adrodd cyrch gaeaf 1402 yn fanylach na’r awduron eraill. Ar 30 Ionawr llosgodd gwŷr Owain y dref, ysbeilio ei thiroedd a gyrru’r gwartheg i lannau Dyfrdwy; ychydig ddyddiau wedyn daeth yn ôl gyda rhan yn unig o’i lu, tynnodd Grey allan drwy gymryd arno encilio, a chau’r fagl. Arbedodd Owain diroedd cyfagos Dinbych ac ystadau’r Mortimeriaid.[[cite:t1c-wylie-grey]]",
        "## Arglwyddi’r castell coch",
        "Mae hanes Rhuthun ei hun yn mynd yn ôl i’r goncwest. Rhydd Topographical Dictionary of Wales Samuel Lewis, 1849, ei hen enw Cymraeg fel Castell Coch yng Ngwernfor, a arweiniodd haneswyr i gredu bod caer gan y Brythoniaid yno cyn i Edward I godi ei gastell.[[cite:t1c-lewis-ruthin]]",
        "Rhoddodd Edward y castell, gyda chantref Dyffryn Clwyd, i Reginald, ail fab John de Grey, a gwysiwyd Reginald i’r Senedd ym mhedwaredd flwyddyn ar ddeg teyrnasiad Edward fel Arglwydd Grey o Ruthun. Dan y Greyaid tyfodd y dref yn llewyrchus a chael un o’r marchnadoedd gorau yn Nyffryn Clwyd.[[cite:t1c-lewis-ruthin]]",
        "Mae Lewis yn adrodd ymosodiad 1400 mewn ychydig eiriau: gwnaeth Owain ymosodiad sydyn ar y dref adeg ei ffair ac, wedi rhai ymgeisiau ofer ar y castell, llosgodd y dref a mynd yn ôl yn ddiogel i’r mynyddoedd.[[cite:t1c-lewis-ruthin]]",
        "Arhosodd y castell a’r arglwyddiaeth gyda’r Greyaid, a wnaed yn ieirll Caint gan Edward IV, nes i Richard, Iarll Caint, eu gwerthu i Harri VII. Rhoddodd Harri VIII hwy i Henry Fitzroy, Dug Richmond, ac Elisabeth i Ambrose Dudley, Iarll Warwick; rhoddodd Iago I hwy ar les i Syr Francis Crane, a’u prynodd yn ddiweddarach.[[cite:t1c-lewis-ruthin]]",
        "## Y castell yn y Rhyfel Cartref",
        "Bu castell Rhuthun dan warchae eto yn rhyfeloedd yr ail ganrif ar bymtheg. Fe’i daliwyd dros Siarl I, ac yn 1644 ymosododd Syr Thomas Myddelton a’r Cyrnol Mytton arno ond methu ei gymryd. Yn 1645 aeth y Tywysog Maurice drwy’r dref ac archwilio ei garsiwn ar ei ffordd drwy ogledd Cymru i Gaer.[[cite:t1c-lewis-ruthin]]",
        "Yn Chwefror 1646 gwarchaeodd yr Uwchfrigadydd Mytton arno eto gyda llu cryf, ac wedi amddiffyniad cyndyn ildiodd y garsiwn ar delerau anrhydeddus yn Ebrill. Yna gorchmynnodd y Senedd chwalu ei amddiffynfeydd.[[cite:t1c-lewis-ruthin]]",
        "Wedi’r Adferiad prynwyd y castell a’i diroedd gan Syr Richard Myddelton, ac yn nyddiau Lewis ei hun roedd plasty castellog wedi’i godi wrth yr adfeilion gan Frederick West, y daliai ei fab yr arglwyddiaeth.[[cite:t1c-lewis-ruthin]]",
        "## Y ffair yn parhau",
        "Nid y ffair y disgynnodd Owain arni yn 1400 oedd ffair olaf y dref. Yn nyddiau Lewis cynhaliai Rhuthun farchnad bob dydd Llun ac un arall ddydd Sadwrn, a ffeiriau drwy’r flwyddyn, un ohonynt ar 30 Medi.[[cite:t1c-lewis-ruthin]]",
        "Yng nghynhaeaf y gwair a’r ŷd, ysgrifennodd Lewis, deuai ffermwyr Dyffryn Clwyd bob bore i’r farchnad i gyflogi gweithwyr am y dydd, a ymgasglai yno gyda’u pladuriau a’u crymanau.[[cite:t1c-lewis-ruthin]]",
        "Disgrifia’r dref yn sefyll ar gopa a llethr bryn yn Nyffryn Clwyd, a’r afon yn llifo wrth ei droed a rhan drwyddi, a bryniau Clwyd yn codi y tu hwnt. I’r dyffryn hwnnw, ar ddiwrnod ffair ym Medi 1400, y daeth gwŷr Owain dros y bryniau, ac o’r dref honno y lledodd gwrthryfel mawr y Cymry ar draws Cymru gyfan.[[cite:t1c-lewis-ruthin,b3h-brad-grey1]]",
    ],
)

# ================================================================ The siege of Coity, 1404–1405
ADD["battle:coity1405"] = dict(
    en=[
        "## After Pilleth",
        "The war came to Coity’s country well before the siege. Bradley writes that Owain’s victory at Pilleth in 1402 made a deep mark on the south and south-east of Wales, where the Norman lords were strongest, and that hundreds of Cymry who had held back until then now joined him.[[cite:t1c-brad-1402]]",
        "He turned on Glamorgan, passing by the score or two of Norman castles that were so strong in defence and so powerless to strike out. He fell on Cardiff and destroyed the town, sparing only the street where the Franciscans, friends of his cause, had their house, and then he burned the bishop’s palace at Llandaff and stormed Abergavenny.[[cite:t1c-brad-1402]]",
        "## The Fall of Cardiff",
        "When the king came and went in the autumn of 1403, Owain and his men swept through Glamorgan once more and were pressing Cardiff even as Henry rode home. The Courtenays were sent over the Severn Sea with a force of Devon men to relieve the town, but they failed, and Cardiff, Caerphilly, Newport, Caerleon and Usk all fell into Owain’s hands.[[cite:b3h-brad-cardiff]]",
        "Bradley reckons that Owain had lately had nearly ten thousand men with him in the south. He describes the men who fought these campaigns: they were light troops, with steel caps and breastplates and often greaves, and their spears were exceptionally long; the men of Meirionnydd were famous for the way they handled them. He recalls too that Gerald of Wales had called the Welsh a people almost impossible to conquer, for the speed with which they recovered from a defeat and returned to the attack.[[cite:b3h-brad-cardiff]]",
        "So when Owain’s men closed on Coity in 1404, the strongest towns of Glamorgan and Gwent had already fallen to him, and its defenders had little hope of help from their neighbours.[[cite:b3h-brad-cardiff]]",
        "## A Winter of Owain’s Own",
        "In the autumn of 1404 the king’s second son, Prince John, was joined with Prince Henry as governor of the March of South Wales, and the two brothers were voted two thousand five hundred longbowmen and men-at-arms to relieve Coity, which Sir Alexander Berkrolles was bravely defending. How many of them they ever had, Bradley says, is another story.[[cite:t1c-brad-231]]",
        "Apart from the steady pressure on the castles that still held out, that autumn and winter was quiet in Wales, Bradley writes, ‘for the excellent reason that Owen had it all his own way’. Harlech had fallen to him, and Aberystwyth soon after.[[cite:t1c-brad-231]]",
        "## The French Come",
        "In the summer of 1405 Owain’s allies came at last. Bradley writes that a hundred and forty ships sailed from Brest to Milford Haven, losing only their horses for want of fresh water on the voyage. The army was commanded in name by Jean de Rieux, but its leading spirit was the Sire de Hugueville, who had sold his own estate to pay for the venture.[[cite:b3h-brad-woodbury]]",
        "Owain met them with ten thousand men. Together they took and burned the town of Haverfordwest, though its castle held, and marched east across Wales. In August they stood with Owain on Woodbury Hill, within nine miles of Worcester.[[cite:b3h-brad-woodbury]]",
        "Bradley believed that even then, after the losses of the spring, all Wales except certain castles was still true to Owain, and his star had not yet sensibly declined. Coity was one of those castles.[[cite:b3h-brad-woodbury,b3h-brad-coity]]",
        "## The King in the Hills",
        "In the summer of 1405, as Henry followed Owain and his French allies, the Tudor chronicler Edward Hall pictured the king’s march in words that Bradley quotes: ‘From hills to dales, from dales to woodes, from woodes to marshes, and yet he could never have them at an advantage.’[[cite:t1c-brad-258]]",
        "Hall wrote of the king’s ‘daily peregrenacion in the desert fells and craggy mountains’ of Wales. Bradley thought the chronicler drew partly on his imagination, for the French and the Cymry were soon deep in the heart of the country while the king gathered his forces at Hereford. In September he marched into Glamorgan at last and relieved Coity.[[cite:t1c-brad-258,b3h-brad-coity]]",
        "## Coity Wallia and Coity Anglia",
        "The lordship that Owain’s men besieged was itself two worlds side by side. Lewis’s Topographical Dictionary of Wales of 1849 says that the parish, on the eastern bank of the Ogwr, held two manors: the Higher hamlet, the manor of Coity Wallia, the Welsh part, and the Lower hamlet, the manor of Coity Anglia, the English part, which made up part of the market town of Bridgend and was also called Oldcastle.[[cite:t1c-lewis-coity]]",
        "In Lewis’s day 1,930 people lived in the parish, 459 of them in the Higher hamlet and 1,471 in the Lower, and Higher Coity covered 2,911 acres, of which 574 were common or waste. He wrote that the castle, given by Fitzhamon to Sir Payn de Turberville, was ‘considerable even in its ruins’.[[cite:t1c-lewis-coity]]",
        "## The Lords After Berkrolles",
        "From the Turbervilles, Lewis says, the castle passed to Sir Richard Berkrolles, and then to the families of Gamage, Sydney and Wyndham, and in 1849 it belonged to the Earl of Dunraven.[[cite:t1c-lewis-coity]]",
        "The parish church of St Mary, which had lately been carefully restored, held much of interest. When a grave was opened in its chancel a vault was found holding the remains of Sir Gilbert Gamage and his lady, of the family who held Coity after the Berkrolles.[[cite:t1c-lewis-coity]]",
        "The parish kept its poets too. Lewis names Dafydd Hopcyn, a native of Coity, who was admitted to the Gorsedd of Glamorgan in 1700 and presided over it in 1730.[[cite:t1c-lewis-coity]]",
        "So the castle that the Turbervilles won through Morgan’s daughter, and that the Berkrolles held against Owain’s men of Glamorgan for more than a year, stood in Lewis’s day, ‘considerable even in its ruins’, on the line where Coity Wallia met Coity Anglia.[[cite:t1c-lewis-coity]]",
    ],
    cy=[
        "## Wedi Pilleth",
        "Daeth y rhyfel i fro Coety ymhell cyn y gwarchae. Dywed Bradley i fuddugoliaeth Owain ym Mhilleth yn 1402 adael ôl dwfn ar dde a de-ddwyrain Cymru, lle’r oedd arglwyddi’r Normaniaid gryfaf, ac i gannoedd o Gymry a fu’n dal yn ôl hyd hynny ymuno ag ef yn awr.[[cite:t1c-brad-1402]]",
        "Trodd ar Forgannwg, gan fynd heibio i’r ugain neu ddeugain o gestyll Normanaidd a oedd mor gryf i amddiffyn ac mor ddi-rym i daro allan. Disgynnodd ar Gaerdydd a dinistrio’r dref, gan arbed yn unig y stryd lle’r oedd tŷ’r Brodyr Llwydion, cyfeillion ei achos, ac yna llosgodd blas yr esgob yn Llandaf a chymryd y Fenni.[[cite:t1c-brad-1402]]",
        "## Cwymp Caerdydd",
        "Pan ddaeth y brenin a mynd yn hydref 1403, ysgubodd Owain a’i wŷr drwy Forgannwg unwaith eto a phwyso ar Gaerdydd hyd yn oed tra marchogai Harri adref. Anfonwyd teulu Courtenay dros Fôr Hafren gyda llu o wŷr Dyfnaint i achub y dref, ond methasant, a syrthiodd Caerdydd, Caerffili, Casnewydd, Caerllion a Brynbuga oll i ddwylo Owain.[[cite:b3h-brad-cardiff]]",
        "Cyfrifa Bradley fod gan Owain yn ddiweddar bron i ddeng mil o wŷr gydag ef yn y de. Mae’n disgrifio’r gwŷr a ymladdodd yr ymgyrchoedd hyn: milwyr ysgafn oeddent, gyda chapiau dur a dwyfronneg ac yn aml goesarfau, ac roedd eu gwaywffyn yn eithriadol o hir; roedd gwŷr Meirionnydd yn enwog am y ffordd y trinient hwy. Mae’n cofio hefyd i Gerallt Gymro alw’r Cymry yn bobl bron yn amhosibl eu gorchfygu, oherwydd mor gyflym y codent wedi colled a dychwelyd i’r ymosod.[[cite:b3h-brad-cardiff]]",
        "Felly pan gaeodd gwŷr Owain am Goety yn 1404, roedd trefi cryfaf Morgannwg a Gwent eisoes wedi syrthio iddo, ac nid oedd gan ei amddiffynwyr fawr o obaith am gymorth gan eu cymdogion.[[cite:b3h-brad-cardiff]]",
        "## Gaeaf Owain ei hun",
        "Yn hydref 1404 unwyd ail fab y brenin, y Tywysog John, â’r Tywysog Harri yn llywodraethwr Mers de Cymru, a phleidleisiwyd dwy fil a hanner o saethwyr bwa hir a gwŷr arfog i’r ddau frawd i achub Coety, a amddiffynnid yn ddewr gan Syr Alexander Berkrolles. Faint ohonynt a gawsant erioed, medd Bradley, sy’n stori arall.[[cite:t1c-brad-231]]",
        "Ar wahân i’r pwysau cyson ar y cestyll a ddaliai allan, roedd yr hydref a’r gaeaf hwnnw’n dawel yng Nghymru, ysgrifenna Bradley, am y rheswm rhagorol fod Owain yn cael ei ffordd ei hun yn llwyr. Roedd Harlech wedi syrthio iddo, ac Aberystwyth yn fuan wedyn.[[cite:t1c-brad-231]]",
        "## Y Ffrancwyr yn dod",
        "Yn haf 1405 daeth cynghreiriaid Owain o’r diwedd. Dywed Bradley i gant a deugain o longau hwylio o Brest i Aberdaugleddau, gan golli eu ceffylau’n unig o eisiau dŵr croyw ar y fordaith. Jean de Rieux oedd y pennaeth mewn enw, ond y Sire de Hugueville, a werthodd ei stad ei hun i dalu am y fenter, oedd ei phrif ysgogydd.[[cite:b3h-brad-woodbury]]",
        "Cyfarfu Owain â hwy gyda deng mil o wŷr. Gyda’i gilydd cymerasant a llosgi tref Hwlffordd, er i’w chastell ddal, a gorymdeithio tua’r dwyrain ar draws Cymru. Yn Awst safasant gydag Owain ar Fryn Woodbury, o fewn naw milltir i Gaerwrangon.[[cite:b3h-brad-woodbury]]",
        "Credai Bradley fod Cymru gyfan, ac eithrio rhai cestyll, yn dal yn ffyddlon i Owain hyd yn oed bryd hynny, wedi colledion y gwanwyn, ac nad oedd ei seren eto wedi dechrau pylu. Un o’r cestyll hynny oedd Coety.[[cite:b3h-brad-woodbury,b3h-brad-coity]]",
        "## Y brenin yn y bryniau",
        "Yn haf 1405, wrth i Harri ddilyn Owain a’i gynghreiriaid o Ffrainc, darluniodd y croniclydd Tuduraidd Edward Hall orymdaith y brenin mewn geiriau a ddyfynna Bradley: ‘From hills to dales, from dales to woodes, from woodes to marshes, and yet he could never have them at an advantage.’[[cite:t1c-brad-258]]",
        "Ysgrifennodd Hall am grwydro beunyddiol y brenin ym mynyddoedd diffaith a chreigiog Cymru. Tybiai Bradley i’r croniclydd dynnu’n rhannol ar ei ddychymyg, oherwydd buan yr oedd y Ffrancwyr a’r Cymry yn ddwfn yng nghalon y wlad tra casglai’r brenin ei luoedd yn Henffordd. Ym mis Medi aeth i Forgannwg o’r diwedd ac achub Coety.[[cite:t1c-brad-258,b3h-brad-coity]]",
        "## Coety Wallia a Choety Anglia",
        "Roedd yr arglwyddiaeth y gwarchaeodd gwŷr Owain arni yn ddau fyd ochr yn ochr. Dywed Topographical Dictionary of Wales Lewis, 1849, fod y plwyf, ar lan ddwyreiniol Ogwr, yn dal dwy faenor: y Drefgordd Uchaf, maenor Coety Wallia, y rhan Gymreig, a’r Drefgordd Isaf, maenor Coety Anglia, y rhan Seisnig, a oedd yn rhan o dref farchnad Pen-y-bont ac a elwid hefyd Oldcastle.[[cite:t1c-lewis-coity]]",
        "Yn nyddiau Lewis roedd 1,930 o bobl yn byw yn y plwyf, 459 ohonynt yn y Drefgordd Uchaf ac 1,471 yn yr Isaf, ac roedd Coety Uchaf yn 2,911 o erwau, a 574 ohonynt yn dir comin neu dir diffaith. Ysgrifennodd fod y castell, a roddwyd gan Fitzhamon i Syr Payn de Turberville, yn ‘sylweddol hyd yn oed yn ei adfeilion’.[[cite:t1c-lewis-coity]]",
        "## Yr arglwyddi wedi Berkrolles",
        "O’r Turbervilles, medd Lewis, aeth y castell i Syr Richard Berkrolles, ac yna i deuluoedd Gamage, Sydney a Wyndham, ac yn 1849 roedd yn eiddo i Iarll Dunraven.[[cite:t1c-lewis-coity]]",
        "Roedd llawer o ddiddordeb yn eglwys y plwyf, eglwys y Santes Fair, a adferwyd yn ofalus yn ddiweddar. Pan agorwyd bedd yn ei changell cafwyd claddgell yn dal gweddillion Syr Gilbert Gamage a’i wraig, o’r teulu a ddaliodd Goety wedi’r Berkrolles.[[cite:t1c-lewis-coity]]",
        "Cadwodd y plwyf ei feirdd hefyd. Mae Lewis yn enwi Dafydd Hopcyn, brodor o Goety, a dderbyniwyd i Orsedd Morgannwg yn 1700 ac a lywyddodd arni yn 1730.[[cite:t1c-lewis-coity]]",
        "Felly mae’r castell a enillodd y Turbervilles drwy ferch Morgan, ac a ddaliodd y Berkrolles yn erbyn gwŷr Morgannwg Owain am fwy na blwyddyn, yn sefyll yn nyddiau Lewis, yn ‘sylweddol hyd yn oed yn ei adfeilion’, ar y ffin lle cyfarfu Coety Wallia â Choety Anglia.[[cite:t1c-lewis-coity]]",
    ],
)

# ================================================================ Owain sweeps the south, July 1403
ADD["event:Owain sweeps the south"] = dict(
    en=[
        "## The Captains Beside Him",
        "The letters that brought the king also name the men who had won the Tywi valley. Jankyn Hanard, constable of Dinefwr, wrote to his brother at Brecon that Owain held the whole country round about, and that with him were Rhys Gethin, the victor of Pilleth, Henry Dwn, Rhys Ddu, and Rhys ap Gruffudd ap Llywelyn.[[cite:t1c-brad-190]]",
        "That last captain was the son of Llywelyn ap Gruffudd Fychan of Caeo, the gentleman of Ceredigion who two years before had led the king’s army astray at Strata Florida and given his life for Owain.[[cite:t1c-brad-190,t1c-brad-147]]",
        "‘Jenkin ap Llewelyn, William Gwyn, Thomas ap David, and moni other gentils be in person with Owen,’ the constable added. His own garrison, he said, was fainting for want of food and men. He told too how Owain had taken Carmarthen, town and castles both, with the loss of fifty of its defenders, and in a second letter he wrote that Owain was still weighing whether or not to burn it.[[cite:t1c-brad-190]]",
        "## Fear Beyond the Border",
        "No name in men’s minds came near Owain’s, Bradley wrote. An invasion of England was expected more than once in 1403; in the eastern counties people were told he would soon be at Northampton, and the monks of St Albans hung a prayer on the wall of their chancel asking God to spare them from Glyndŵr.[[cite:t1c-brad-190]]",
        "John Faireford, the receiver of Brecon, wrote to the men of Herefordshire that all the gentry of Carmarthenshire had risen, and that Owain was at Llandovery on his way to Brecon. ‘All the Welsh nation’, he warned, was holding to the rising.[[cite:t1c-brad-190]]",
        "## The King Turns North",
        "The king had meant to answer the cries from Wales himself. Bradley found in the Pell Rolls, under 17 July 1403, a sum for the wages of four barons, twenty knights, 476 esquires and 2,500 bowmen; but Henry turned north instead, and he had reached Lichfield when the news came that the Percys had risen against him.[[cite:t1c-brad-202]]",
        "## Shrewsbury",
        "Owain was in no position to join them. On 12 July he was talking terms with Carew, and for the next few days he was busy before the castle of Dinefwr, with no thought of leaving the south, nearly a hundred miles from Shrewsbury. Bradley laughs at the poets who painted him watching the battle from a distant oak tree.[[cite:t1c-brad-202]]",
        "On Friday 20 July the king and the prince entered Shrewsbury with nearer thirty thousand men than twenty, and that evening Hotspur came up with about fifteen thousand. Many of Owain’s supporters from Flint and the lordships of Powys had joined Hotspur’s standard, and Hotspur had counted on meeting Owain himself; but the next morning there was still no Owain, and the battle was fought three miles north of the town.[[cite:t1c-brad-202]]",
        "Hotspur fell there. Bradley wrote that all that time Owain, in far Carmarthen, knew nothing of the chance he had missed; had he stood at the Percys’ side with ten thousand men, the course of English history might have run differently.[[cite:t1c-brad-207]]",
        "Yet Bradley saw Owain’s greatness elsewhere than in one great battle. His fame lay, he wrote, in ‘the patience of his strategy, his self-command, his influence over his people, his tireless energy, his strength of will, and dogged persistence’, and he had to do a vast deal with small means.[[cite:t1c-brad-207]]",
        "## The Master of Brut",
        "The man Owain sent for at Carmarthen was a man of learning. Hopcyn ap Tomas of Ynysdawy, in the parish of Llangyfelach in Glamorgan, was one of the chief patrons of the poets of South Wales and a collector of Welsh manuscripts, and five awdlau addressed to him are kept in the Red Book of Hergest.[[cite:bk-hopcyn-dwb]]",
        "Owain called on him, the Dictionary of Welsh Biography says, to tell him what the old prophecies said of his fortune, for Hopcyn was known as the ‘Maister of Brut’. That Owain should seek out such a man in the middle of his campaign shows how closely his cause was bound up with the poets and the old learning of Wales.[[cite:bk-hopcyn-dwb,t1c-brad-190]]",
        "## The King Among the Ruins",
        "When the king at last came west, he spent some days at Hereford ordering stores to be sent from Bristol to the hard-pressed castles of the south: among them Llandovery, Crickhowell, Tretower, Abergavenny, Caerleon, Usk, Caerphilly, Kidwelly, Lampeter, Brecon, Cardiff, Newport, Haverfordwest, Pembroke and Tenby.[[cite:t1c-brad-212]]",
        "He left Hereford about 15 September and a few days later sat among the ruins of Carmarthen. Owain and his people were nowhere to be seen. The king stayed about two days, issuing orders, proclamations, pardons and forfeitures, left the Earl of Somerset with a weak garrison and no money to pay them, and was back at Hereford within four days. Bradley set this beside Edward I, who had thought nearly three years of living in Wales none too long to bring the country to order.[[cite:t1c-brad-212]]",
        "## The Garrison Begs for Help",
        "Henry had hardly reached London before letters came from the captains left at Carmarthen, begging him to send the Duke of York with strong forces or they were lost men, and saying that they could not stay a day longer than the month agreed, for their men would not stand by them.[[cite:t1c-brad-212]]",
        "By then French ships had raided Plymouth, Salcombe and other places on the English coast, and French squadrons were hovering round the coast of Wales in Owain’s cause. In October Owain’s men poured over the border into Herefordshire again, and the people of Hereford and Gloucester were glad to welcome the Duke of York with nine hundred spearmen and bowmen.[[cite:t1c-brad-212]]",
        "## Kidwelly and the French",
        "In the west Henry Dwn kept up the fight. With his son he attacked Kidwelly in June and again on 13 August, and a few months later he came against it once more with the help of French and Breton forces.[[cite:g20-ogs-pembs]]",
        "So the summer that began with Owain riding down the Tywi ended with the king’s visit already undone. The gentry of the old heart of Deheubarth had risen for Owain, and Carmarthen was held for the king only by a garrison begging to be sent home.[[cite:t1c-brad-212,t1c-brad-190]]",
    ],
    cy=[
        "## Y capteiniaid wrth ei ochr",
        "Mae’r llythyrau a ddaeth â’r brenin hefyd yn enwi’r gwŷr a enillodd ddyffryn Tywi. Ysgrifennodd Jankyn Hanard, cwnstabl Dinefwr, at ei frawd yn Aberhonddu fod Owain yn dal yr holl wlad o gwmpas, a bod gydag ef Rhys Gethin, buddugwr Pilleth, Harri Dwn, Rhys Ddu, a Rhys ap Gruffudd ap Llywelyn.[[cite:t1c-brad-190]]",
        "Roedd y capten olaf hwnnw yn fab i Lywelyn ap Gruffudd Fychan o Gaeo, y gŵr bonheddig o Geredigion a arweiniodd fyddin y brenin ar gyfeiliorn ddwy flynedd ynghynt yn Ystrad Fflur a rhoi ei fywyd dros Owain.[[cite:t1c-brad-190,t1c-brad-147]]",
        "Roedd Siancyn ap Llywelyn, Wiliam Gwyn, Tomos ap Dafydd a llawer o foneddigion eraill gydag Owain yn bersonol, ychwanegodd y cwnstabl. Roedd ei garsiwn ei hun, meddai, yn llewygu o eisiau bwyd a dynion. Dywedodd hefyd sut yr oedd Owain wedi cymryd Caerfyrddin, y dref a’r cestyll, gan golli hanner cant o’i hamddiffynwyr, ac mewn ail lythyr ysgrifennodd fod Owain yn dal i bwyso a fyddai’n ei llosgi ai peidio.[[cite:t1c-brad-190]]",
        "## Ofn y tu hwnt i’r ffin",
        "Nid oedd enw ym meddyliau pobl yn dod yn agos at enw Owain, ysgrifennodd Bradley. Disgwylid goresgyniad ar Loegr fwy nag unwaith yn 1403; dywedwyd wrth bobl y siroedd dwyreiniol y byddai yn Northampton cyn bo hir, a chrogodd mynaich St Albans weddi ar fur eu cangell yn gofyn i Dduw eu harbed rhag Glyndŵr.[[cite:t1c-brad-190]]",
        "Ysgrifennodd John Faireford, derbynnydd Aberhonddu, at wŷr Swydd Henffordd fod holl foneddigion Sir Gaerfyrddin wedi codi, a bod Owain yn Llanymddyfri ar ei ffordd i Aberhonddu. Roedd ‘yr holl genedl Gymreig’, rhybuddiodd, yn glynu wrth y gwrthryfel.[[cite:t1c-brad-190]]",
        "## Y brenin yn troi i’r gogledd",
        "Roedd y brenin wedi bwriadu ateb y gri o Gymru ei hun. Cafodd Bradley yn Rholiau’r Pell, dan 17 Gorffennaf 1403, swm at gyflogau pedwar barwn, ugain marchog, 476 o yswainiaid a 2,500 o wŷr bwa; ond trodd Harri i’r gogledd yn hytrach, ac roedd wedi cyrraedd Caerlwytgoed pan ddaeth y newydd fod y Percyaid wedi codi yn ei erbyn.[[cite:t1c-brad-202]]",
        "## Amwythig",
        "Nid oedd Owain mewn sefyllfa i ymuno â hwy. Ar 12 Gorffennaf roedd yn trafod telerau gyda Carew, ac am y dyddiau nesaf roedd yn brysur o flaen castell Dinefwr, heb feddwl gadael y de, bron i gan milltir o Amwythig. Mae Bradley yn gwawdio’r beirdd a’i darluniodd yn gwylio’r frwydr o dderwen bell.[[cite:t1c-brad-202]]",
        "Ddydd Gwener 20 Gorffennaf aeth y brenin a’r tywysog i mewn i Amwythig gyda nes at ddeng mil ar hugain o wŷr nag ugain mil, a’r noson honno daeth Hotspur i fyny gyda thua pymtheng mil. Roedd llawer o gefnogwyr Owain o’r Fflint ac arglwyddiaethau Powys wedi ymuno â baner Hotspur, ac roedd Hotspur wedi cyfrif ar gyfarfod Owain ei hun; ond fore trannoeth nid oedd Owain yno o hyd, ac ymladdwyd y frwydr dair milltir i’r gogledd o’r dref.[[cite:t1c-brad-202]]",
        "Syrthiodd Hotspur yno. Ysgrifennodd Bradley nad oedd Owain, yr holl amser hwnnw ymhell yng Nghaerfyrddin, yn gwybod dim am y cyfle a gollodd; pe bai wedi sefyll wrth ochr y Percyaid gyda deng mil o wŷr, gallai hanes Lloegr fod wedi rhedeg yn wahanol.[[cite:t1c-brad-207]]",
        "Eto gwelai Bradley fawredd Owain yn rhywle heblaw mewn un frwydr fawr. Gorweddai ei enwogrwydd, meddai, yn amynedd ei strategaeth, ei hunanfeddiant, ei ddylanwad ar ei bobl, ei egni diflino, cryfder ei ewyllys a’i ddyfalbarhad di-ildio, a bu’n rhaid iddo wneud llawer iawn â moddion bychain.[[cite:t1c-brad-207]]",
        "## Meistr y Brut",
        "Gŵr dysgedig oedd y gŵr yr anfonodd Owain amdano yng Nghaerfyrddin. Roedd Hopcyn ap Tomas o Ynysdawy, ym mhlwyf Llangyfelach ym Morgannwg, yn un o brif noddwyr beirdd de Cymru ac yn gasglwr llawysgrifau Cymraeg, a cheir pum awdl iddo yn Llyfr Coch Hergest.[[cite:bk-hopcyn-dwb]]",
        "Galwodd Owain arno, medd y Bywgraffiadur, i ddweud wrtho beth a ddywedai’r hen broffwydoliaethau am ei ffawd, oherwydd adwaenid Hopcyn fel ‘Maister of Brut’. Dengys y ffaith i Owain geisio gŵr o’r fath yng nghanol ei ymgyrch mor dynn yr oedd ei achos wedi’i glymu wrth y beirdd a hen ddysg Cymru.[[cite:bk-hopcyn-dwb,t1c-brad-190]]",
        "## Y brenin ymhlith yr adfeilion",
        "Pan ddaeth y brenin i’r gorllewin o’r diwedd, treuliodd rai dyddiau yn Henffordd yn gorchymyn anfon nwyddau o Fryste i gestyll gwarchaeedig y de: yn eu plith Llanymddyfri, Crucywel, Tretŵr, y Fenni, Caerllion, Brynbuga, Caerffili, Cydweli, Llanbedr, Aberhonddu, Caerdydd, Casnewydd, Hwlffordd, Penfro a Dinbych-y-pysgod.[[cite:t1c-brad-212]]",
        "Gadawodd Henffordd tua 15 Medi ac ymhen ychydig ddyddiau eisteddai ymhlith adfeilion Caerfyrddin. Nid oedd golwg ar Owain na’i bobl. Arhosodd y brenin tua deuddydd, yn cyhoeddi gorchmynion, cyhoeddiadau, pardynau a fforffedau, gadawodd Iarll Somerset gyda garsiwn gwan heb arian i’w talu, ac roedd yn ôl yn Henffordd o fewn pedwar diwrnod. Gosododd Bradley hyn ochr yn ochr ag Edward I, a dybiai nad oedd bron i dair blynedd o fyw yng Nghymru yn rhy hir i ddod â’r wlad i drefn.[[cite:t1c-brad-212]]",
        "## Y garsiwn yn erfyn am gymorth",
        "Prin y cyrhaeddodd Harri Lundain cyn i lythyrau ddod gan y capteiniaid a adawyd yng Nghaerfyrddin, yn erfyn arno anfon Dug Efrog gyda lluoedd cryf neu roeddent ar goll, a dweud na allent aros diwrnod yn hwy na’r mis a gytunwyd, oherwydd na safai eu gwŷr gyda hwy.[[cite:t1c-brad-212]]",
        "Erbyn hynny roedd llongau o Ffrainc wedi ymosod ar Plymouth, Salcombe a mannau eraill ar arfordir Lloegr, a llynghesau Ffrengig yn hofran o gwmpas arfordir Cymru o blaid achos Owain. Yn Hydref llifodd gwŷr Owain dros y ffin i Swydd Henffordd eto, a bu pobl Henffordd a Chaerloyw yn falch o groesawu Dug Efrog gyda naw cant o waywffonwyr a gwŷr bwa.[[cite:t1c-brad-212]]",
        "## Cydweli a’r Ffrancwyr",
        "Yn y gorllewin daliodd Harri Dwn ati i ymladd. Gyda’i fab ymosododd ar Gydweli ym Mehefin ac eto ar 13 Awst, ac ychydig fisoedd yn ddiweddarach daeth yn ei erbyn unwaith eto gyda chymorth lluoedd o Ffrainc a Llydaw.[[cite:g20-ogs-pembs]]",
        "Felly daeth yr haf a ddechreuodd gydag Owain yn marchogaeth i lawr Tywi i ben gydag ymweliad y brenin eisoes wedi’i ddadwneud. Roedd boneddigion hen galon Deheubarth wedi codi dros Owain, a daliwyd Caerfyrddin dros y brenin gan garsiwn yn unig a oedd yn erfyn am gael mynd adref.[[cite:t1c-brad-212,t1c-brad-190]]",
    ],
)

# ================================================================ Death at Cilmeri, 1282
ADD["event:Death at Cilmeri"] = dict(
    en=[
        "## The Wrongs of 1282",
        "Gerallt Lloyd Owen’s awdl looked back seven hundred years to a war that had begun in the spring of 1282. J. E. Lloyd wrote that its cause was the oppressive rule of the king’s officials in the lands taken from Llywelyn in 1277, and that the prince was drawn into the field less by his own wrongs than by those his former subjects had suffered.[[cite:t1c-lloyd-1282]]",
        "Lloyd saw in it an echo of 1256, when Llywelyn had first made his name by listening to the cries of the men of the Four Cantrefs. On the eve of Palm Sunday his brother Dafydd took Hawarden Castle by assault, and in the week after, the lords of the south attacked the royal castles of Aberystwyth, Llandovery and Carreg Cennen.[[cite:t1c-lloyd-1282]]",
        "The Brut tells how Gruffudd ap Maredudd and Rhys ap Maelgwn took the town and castle of Aberystwyth, burned them and threw down the rampart round them, ‘sparing the lives of the garrison, because the days of the passion were near’.[[cite:t1c-brut-1278]]",
        "When Llywelyn joined the rising, Lloyd says, the whole country was aflame, and the king had the entire Welsh question on his hands once more.[[cite:t1c-lloyd-1282]]",
        "## A Summer and Autumn of Victories",
        "Edward used the methods that had served him in 1277: a force of knights to clear the way, the king himself in North Wales, and the conquest of Anglesey with the help of the sailors of the Cinque Ports, so as to shut Llywelyn and Dafydd up in Eryri.[[cite:t1c-lloyd-1282]]",
        "But the Cymry checked him more than once. On 16 June a force led by the Earl of Gloucester was beaten near Llandeilo Fawr. On 6 November, at the bridge of boats thrown across the Menai Strait near Bangor, some sixteen knights and their followers were set upon and overwhelmed.[[cite:t1c-lloyd-1282]]",
        "After such victories, Lloyd writes, it is no wonder that Llywelyn brushed aside Archbishop Peckham’s attempts to make peace, and turned down his offer of an English estate worth £1,000 a year.[[cite:t1c-lloyd-1282]]",
        "## The Princes’ Answer",
        "The brothers set down their cause in words that A. G. Bradley, the historian of Glyndŵr, quotes. It was better for the kingdom at large, they wrote to Edward, that Wales should be governed ‘by her own Princes, paying that homage to the King of England which they had never refused, than by greedy strangers whose only thought was to oppress her people, despoil her churches, and advance their own private interests’.[[cite:t1c-brad-74]]",
        "Bradley tells too how the fight on the Menai ended: the detachment that crossed before the bridge of boats was finished was cut off and slain on the shore near Bangor, many barons, knights and squires among them. Even in England, Matthew Paris had written of an earlier stand of the Cymry, ‘Even Englishmen and foreigners were touched with pity and admiration’.[[cite:t1c-brad-74]]",
        "## Why the Prince Went South",
        "What Llywelyn feared most was that Edward would shut Snowdonia in once more by land and sea, as he had done in 1277. To meet that danger he resolved to go south, where the fight against the foreigner had flagged, and open a new front that would ease the pressure on Gwynedd.[[cite:t1c-lloyd-1282]]",
        "In November he came into the highlands of Builth. Winning over the Welsh tenants of the lordship was easy, Lloyd says; taking the castle, newly rebuilt at great cost and held by John Giffard with men from Shropshire, was a serious undertaking, and it was in trying to do it that the last prince of Wales of the native line came to his end.[[cite:t1c-lloyd-1282]]",
        "## Lloyd’s Account of the Day",
        "Lloyd believed that Llywelyn died not at the head of his army but almost alone, in a quiet corner of the field, as he hurried back from some errand of his own to rejoin his men holding the north bank of the Irfon against a determined English attack. The man who struck him down, Lloyd says, did not know what he had done, and the body was recognised only afterwards.[[cite:t1c-lloyd-1282]]",
        "The true story of that 11 December, he wrote, will probably never be rightly known, nor why the prince, with danger on every side, came to be parted from his faithful men.[[cite:t1c-lloyd-1282]]",
        "Yet he had no doubt that the death decided the struggle. Without Llywelyn the Cymry could not carry on the war; only Llywelyn ap Gruffudd, Lloyd wrote, could give life to the cause.[[cite:t1c-lloyd-1282]]",
        "## The Crown of Ivy",
        "Bradley believed that Llywelyn had been drawn away from the main body of his army by treachery and slain when he had no weapon in his hands. His head was sent to Edward at Conwy, who sent it by sea to his army in Anglesey and then on to London.[[cite:t1c-brad-74]]",
        "There, Bradley writes, crowds met it outside the city and set a wreath of ivy on it, mocking the old Welsh prophecy that a prince of Welsh blood would one day be crowned in London. It was carried on the point of a lance through the streets and set above the gate of the Tower.[[cite:t1c-brad-74]]",
        "## Eleanor and Gwenllian",
        "Their marriage had been planned by her father, Earl Simon de Montfort, before his fall, and it was taken up again in 1275, when she was twenty-three. After a wedding by proxy in France she set sail with her brother Amaury, but off the Scilly Isles her ship was taken by vessels from Bristol, and she was held at Windsor.[[cite:t1c-lloyd-1275]]",
        "The prince died without a son. His wife, Eleanor de Montfort, whom he had married at Worcester in 1278 after so long a wait, had died in June 1282, in the midst of the war, at the birth of their child, and she was buried in the friary at Llanfaes in Anglesey.[[cite:t1c-lloyd-1282,t1c-lloyd-1275]]",
        "Their only child, the little Gwenllian, soon fell into the king’s hands and spent her days as a nun at Sempringham. No heir, Lloyd wrote, carried on the traditions of the lost leader.[[cite:t1c-lloyd-1282]]",
        "## The Lament",
        "His followers, Lloyd says, felt there was nothing left to live for, and he gives in English two lines of the elegy of Gruffudd ab yr Ynad Coch: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’[[cite:t1c-lloyd-1282]]",
        "The poet, Lloyd writes, read the tragedy of the hour in the beating of the wind and the rain, the sullen wash of the waves upon the grey shore, and the roar of the wind-whipped oaks in that miserable and more than wintry December.[[cite:t1c-lloyd-1282]]",
        "## What the Prince Built",
        "Lloyd ended his history of independent Wales with that December. It was for a far distant generation, he wrote, to see that the last prince had not lived in vain, but by his life’s work had helped to build solidly the enduring fabric of Welsh nationality.[[cite:t1c-lloyd-1282]]",
        "So the war that began with the wrongs of the Four Cantrefs and the burning of Aberystwyth ended in a corner of a field by the Irfon. But the nation that Llywelyn had led, and that he had made a principality, outlived him.[[cite:t1c-lloyd-1282,t1c-lloyd-1258]]",
    ],
    cy=[
        "## Camweddau 1282",
        "Edrychai awdl Gerallt Lloyd Owen yn ôl saith gan mlynedd at ryfel a ddechreuodd yng ngwanwyn 1282. Ysgrifennodd J. E. Lloyd mai ei achos oedd rheolaeth ormesol swyddogion y brenin yn y tiroedd a gymerwyd oddi ar Lywelyn yn 1277, ac mai’r hyn a dynnodd y tywysog i’r maes oedd nid cymaint ei gamweddau ei hun â’r rhai a ddioddefodd ei hen ddeiliaid.[[cite:t1c-lloyd-1282]]",
        "Gwelai Lloyd ynddo adlais o 1256, pan wnaeth Llywelyn ei enw gyntaf drwy wrando ar gri gwŷr y Pedwar Cantref. Nos cyn Sul y Blodau cymerodd ei frawd Dafydd gastell Penarlâg drwy ymosodiad, ac yn yr wythnos wedyn ymosododd arglwyddi’r de ar gestyll y brenin yn Aberystwyth, Llanymddyfri a Charreg Cennen.[[cite:t1c-lloyd-1282]]",
        "Mae’r Brut yn adrodd sut y cymerodd Gruffudd ap Maredudd a Rhys ap Maelgwn dref a chastell Aberystwyth, eu llosgi a bwrw i lawr y gaer o’u cwmpas, gan arbed bywydau’r garsiwn am fod dyddiau’r dioddefaint yn agos.[[cite:t1c-brut-1278]]",
        "Pan ymunodd Llywelyn â’r gwrthryfel, medd Lloyd, roedd y wlad gyfan ar dân, ac roedd holl bwnc Cymru ar ddwylo’r brenin unwaith eto.[[cite:t1c-lloyd-1282]]",
        "## Haf a hydref o fuddugoliaethau",
        "Defnyddiodd Edward y dulliau a fu o les iddo yn 1277: llu o farchogion i glirio’r ffordd, y brenin ei hun yng ngogledd Cymru, a goresgyn Môn gyda chymorth morwyr y Pum Porthladd, er mwyn cau Llywelyn a Dafydd i mewn yn Eryri.[[cite:t1c-lloyd-1282]]",
        "Ond ataliodd y Cymry ef fwy nag unwaith. Ar 16 Mehefin trechwyd llu dan arweiniad Iarll Caerloyw ger Llandeilo Fawr. Ar 6 Tachwedd, wrth y bont gychod a daflwyd dros y Fenai ger Bangor, ymosodwyd ar ryw un ar bymtheg o farchogion a’u dilynwyr a’u gorchfygu.[[cite:t1c-lloyd-1282]]",
        "Wedi buddugoliaethau o’r fath, ysgrifenna Lloyd, nid rhyfedd i Lywelyn wthio o’r neilltu ymdrechion yr Archesgob Peckham i wneud heddwch, a gwrthod ei gynnig o stad yn Lloegr gwerth £1,000 y flwyddyn.[[cite:t1c-lloyd-1282]]",
        "## Ateb y tywysogion",
        "Gosododd y brodyr eu hachos mewn geiriau a ddyfynna A. G. Bradley, hanesydd Glyndŵr. Gwell i’r deyrnas gyfan, ysgrifenasant at Edward, fyddai i Gymru gael ei llywodraethu gan ei thywysogion ei hun, yn talu i frenin Lloegr y wrogaeth na wrthodasant erioed, na chan estroniaid barus nad oedd ganddynt feddwl ond gormesu ei phobl, ysbeilio ei heglwysi a hyrwyddo eu lles eu hunain.[[cite:t1c-brad-74]]",
        "Mae Bradley hefyd yn adrodd sut y daeth yr ymladd ar y Fenai i ben: torrwyd i ffwrdd y fintai a groesodd cyn gorffen y bont gychod a’i lladd ar y traeth ger Bangor, llawer o farwniaid, marchogion ac yswainiaid yn eu plith. Hyd yn oed yn Lloegr, roedd Matthew Paris wedi ysgrifennu am safiad cynharach gan y Cymry fod hyd yn oed Saeson ac estroniaid wedi’u cyffwrdd gan dosturi ac edmygedd.[[cite:t1c-brad-74]]",
        "## Pam yr aeth y tywysog i’r de",
        "Yr hyn a ofnai Llywelyn fwyaf oedd y byddai Edward yn cau Eryri i mewn unwaith eto drwy dir a môr, fel y gwnaeth yn 1277. I wynebu’r perygl hwnnw penderfynodd fynd i’r de, lle’r oedd yr ymladd yn erbyn yr estron wedi llacio, ac agor ffrynt newydd a fyddai’n lleddfu’r pwysau ar Wynedd.[[cite:t1c-lloyd-1282]]",
        "Yn Nhachwedd daeth i fryniau Buellt. Roedd ennill deiliaid Cymreig yr arglwyddiaeth yn hawdd, medd Lloyd; roedd cipio’r castell, a ailadeiladwyd yn ddiweddar ar gost fawr ac a ddelid gan John Giffard gyda gwŷr o Swydd Amwythig, yn orchwyl fawr, ac wrth geisio gwneud hynny y daeth tywysog olaf Cymru o’r llinach frodorol i’w ddiwedd.[[cite:t1c-lloyd-1282]]",
        "## Hanes Lloyd am y dydd",
        "Credai Lloyd i Lywelyn farw nid ar ben ei fyddin ond bron ar ei ben ei hun, mewn cornel dawel o’r maes, wrth frysio’n ôl o ryw neges ei hun i ailymuno â’i wŷr a ddaliai lan ogleddol Irfon rhag ymosodiad Seisnig penderfynol. Ni wyddai’r gŵr a’i trawodd i lawr, medd Lloyd, beth a wnaethai, ac adnabuwyd y corff yn unig wedyn.[[cite:t1c-lloyd-1282]]",
        "Mae’n debyg, ysgrifennodd, na wyddys byth yn iawn wir hanes yr 11 Rhagfyr hwnnw, na pham y gwahanwyd y tywysog, a pherygl ar bob llaw, oddi wrth ei wŷr ffyddlon.[[cite:t1c-lloyd-1282]]",
        "Eto nid oedd ganddo amheuaeth mai’r farwolaeth a benderfynodd yr ymdrech. Heb Lywelyn ni allai’r Cymry barhau’r rhyfel; Llywelyn ap Gruffudd yn unig, ysgrifennodd Lloyd, a allai roi bywyd i’r achos.[[cite:t1c-lloyd-1282]]",
        "## Coron o eiddew",
        "Credai Bradley i Lywelyn gael ei dynnu oddi wrth brif gorff ei fyddin drwy frad a’i ladd pan nad oedd arf yn ei law. Anfonwyd ei ben at Edward yng Nghonwy, a’i hanfonodd dros y môr at ei fyddin ym Môn ac yna ymlaen i Lundain.[[cite:t1c-brad-74]]",
        "Yno, ysgrifenna Bradley, cyfarfu tyrfaoedd ag ef y tu allan i’r ddinas a gosod torch o eiddew arno, gan wawdio’r hen broffwydoliaeth Gymreig y coronid tywysog o waed Cymreig ryw ddydd yn Llundain. Cariwyd ef ar flaen gwaywffon drwy’r strydoedd a’i osod uwchben porth y Tŵr.[[cite:t1c-brad-74]]",
        "## Elinor a Gwenllian",
        "Roedd ei thad, yr Iarll Simon de Montfort, wedi trefnu’r briodas cyn ei gwymp, ac fe’i hailgodwyd yn 1275, pan oedd hi’n dair ar hugain oed. Wedi priodas drwy ddirprwy yn Ffrainc hwyliodd gyda’i brawd Amaury, ond ger Ynysoedd Sili daliwyd ei llong gan longau o Fryste, a chadwyd hi yn Windsor.[[cite:t1c-lloyd-1275]]",
        "Bu farw’r tywysog heb fab. Roedd ei wraig, Elinor de Montfort, a briododd yng Nghaerwrangon yn 1278 wedi aros mor hir, wedi marw ym Mehefin 1282, yng nghanol y rhyfel, wrth eni eu plentyn, a chladdwyd hi ym mrodordy Llan-faes ym Môn.[[cite:t1c-lloyd-1282,t1c-lloyd-1275]]",
        "Syrthiodd eu hunig blentyn, Gwenllian fach, yn fuan i ddwylo’r brenin a threuliodd ei dyddiau’n lleian yn Sempringham. Ni pharhaodd yr un etifedd, ysgrifennodd Lloyd, draddodiadau’r arweinydd a gollwyd.[[cite:t1c-lloyd-1282]]",
        "## Y gwynfan",
        "Teimlai ei ddilynwyr, medd Lloyd, nad oedd dim ar ôl i fyw iddo, ac mae’n rhoi yn Saesneg ddwy linell o farwnad Gruffudd ab yr Ynad Coch: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’[[cite:t1c-lloyd-1282]]",
        "Darllenodd y bardd, ysgrifenna Lloyd, drasiedi’r awr yn curo’r gwynt a’r glaw, golchiad trwm y tonnau ar y traeth llwyd, a rhu’r derw dan chwip y gwynt yn y Rhagfyr truenus hwnnw a oedd yn fwy na gaeafol.[[cite:t1c-lloyd-1282]]",
        "## Yr hyn a gododd y tywysog",
        "Gorffennodd Lloyd ei hanes am Gymru annibynnol gyda’r Rhagfyr hwnnw. I genhedlaeth bell, ysgrifennodd, y perthynai gweld na fu’r tywysog olaf fyw yn ofer, ond iddo, drwy waith ei fywyd, helpu i godi’n gadarn adeiladwaith parhaol cenedligrwydd Cymru.[[cite:t1c-lloyd-1282]]",
        "Felly daeth y rhyfel a ddechreuodd gyda chamweddau’r Pedwar Cantref a llosgi Aberystwyth i ben mewn cornel o gae ger Irfon. Ond goroesodd y genedl a arweiniodd Llywelyn, ac a wnaeth yn dywysogaeth, ar ei ôl.[[cite:t1c-lloyd-1282,t1c-lloyd-1258]]",
    ],
)

# ================================================================ Madog ap Llywelyn's revolt, 1294–1295
ADD["event:Madog ap Llywelyn’s revolt"] = dict(
    en=[
        "## Called to Gascony",
        "The rising that gave the Scots heart had begun with a muster for France. In 1294, J. E. Morris writes, Edward’s mind was fixed on Gascony, and writs called his fighting barons to Portsmouth by 1 September. Foot soldiers were hard to raise in England, so he called for men from Wales as well.[[cite:t1c-morris-1294]]",
        "By orders of 30 August Reginald de Grey was to raise men from Flintshire and the Four Cantrefs, and Robert de Staundon from the three new counties of North Wales. They were to be at Shrewsbury on 30 September, which Morris calls ‘the exact day of the Welsh rising’.[[cite:t1c-morris-1294]]",
        "On 1 October a report went round that two of the king’s officers in the south, Geoffrey Clement and Walter de Pederton, had been killed; the story about Pederton proved false. Four days later a body of Welsh who had reached Winchester on the way to the ships was turned back, and on the 15th writs went out calling the barons to a council of war at Worcester, while the second army for Gascony was stood down.[[cite:t1c-morris-1294]]",
        "Morris had no doubt about what had set the fire. ‘The plain fact,’ he wrote, ‘is the compulsory enlistment for service over the sea.’ The arms had been put into the hands of the Cymry by the English themselves.[[cite:t1c-morris-1294]]",
        "The rising broke out at the same moment at Cardigan, Builth, Bere, Denbigh and Caernarfon, places as far apart as the coast of Ceredigion and the hills of Eryri, and Morris notes that the war was reckoned from 30 September, the very day the levies were due at Shrewsbury.[[cite:t1c-morris-1294]]",
        "## Morgan in Glamorgan",
        "The rising reached places that had been quiet in every earlier war. Morris notes that Glamorgan had never risen before, and that its leader was a certain Morgan, or Rhys ap Morgan, whose forefathers had lost their lands to the Clares.[[cite:t1c-morris-south]]",
        "Morgan declared that he was in arms only against the Earl of Gloucester, not against the king. He is said to have driven the earl out of his lands altogether and to have taken the castle of Morlais itself. The rhyming chronicler Langtoft put it in four lines of French: the earl had lost his lands in South Wales, and Morgan had destroyed them, but to King Edward Morgan wished nothing but good.[[cite:t1c-morris-south]]",
        "## Maelgwn in the West",
        "In the west the leader was, in the words of a chronicler Morris quotes, ‘a young man of the name of Maelgwn’, under whom the Cymry did much harm around Pembroke and Cardigan. The tenants of John de Hastings rose too.[[cite:t1c-morris-south]]",
        "The widow of Geoffrey Clement fled to Llanbadarn, and Morris thought that Cardigan itself may have been taken when her husband was killed. Llanbadarn was later blockaded, and though the Cymry could not take it, they cut it off completely by land.[[cite:t1c-morris-south]]",
        "## Llanbadarn Cut Off",
        "While the king was held at Conwy, Roger de Molis was shut up in Llanbadarn, by Aberystwyth, and in February 1295 the castle was still cut off.[[cite:t1c-morris-1295]]",
        "The king from Conwy, and William de Valence from Carmarthen, sent orders to the constable of Bristol to throw in relief: food, five thousand crossbow bolts and a dozen crossbows. Roger de Molis acknowledged the stores on 12 April. Morris notes that the troubles in Gascony, Wales and Scotland, all coming at once, ran the crown into debt.[[cite:t1c-morris-1295]]",
        "## Edward Into Anglesey",
        "In April the king took the field again, with Grey’s squadron of horse, some seventy crossbowmen and nearly two thousand foot from Lancashire and Chester. On 9 and 10 April the army moved to Bangor, and on 15 April Anglesey was occupied and the king set up his headquarters at Llanfaes.[[cite:t1c-morris-1295]]",
        "There Edward at once ordered a new castle to be built at Beaumaris, with William de Felton as constable, and he forced six hundred men of Anglesey to join his army. Leaving the island on 6 May, the army spent three weeks scouring the country round Dolgellau and pushing on to Harlech and Tywyn.[[cite:t1c-morris-1295]]",
        "A list survives of seventy-four hostages taken from Caernarfonshire and Meirionnydd. Morris doubted that Madog had yet given himself up, for the leaders of the rising had not made their final submission.[[cite:t1c-morris-1295]]",
        "## Round Wales in a Summer",
        "Then the king rode round the rest of Wales. He was a week at Llanbadarn and at Cardigan on 2 and 3 June, then at Emlyn; he crossed Carmarthenshire, and on 10 and 11 June he was on the watershed over into Brycheiniog by Llanddeusant and Llywel.[[cite:t1c-morris-1295]]",
        "On 14 and 15 June he was at Merthyr Tudful. There he took Glamorgan into his own hands, and he accepted the submission of the men who had risen under Morgan, against the wishes of their lord, the Earl of Gloucester, and set his own keeper over the country; the earl did not have his lands back until the autumn.[[cite:t1c-morris-1295]]",
        "From Brecon on 16 June the king pushed through to Welshpool by 21 June and was back at Conwy by the 30th. On 9 and 10 July he was at Caernarfon, then crossed to Anglesey where the work on Beaumaris had begun, and by 21 July he was at Worcester, eight months after he had first marched.[[cite:t1c-morris-1295]]",
        "## The Grievances of the North",
        "John de Havering was left as justiciar of North Wales to make the peace. Visiting Criccieth and Harlech, he found thirty-six men in the garrison of one and thirty-seven in the other.[[cite:t1c-morris-1295]]",
        "A later Welsh chronicle says that Madog, still in arms, made a raid into Shropshire, and that it was Havering who at last brought him to surrender; one English writer, too, says that Havering received the final submission. Morris thought the account may well be true. The Dictionary of Welsh Biography dates Madog’s surrender to late July or early August 1295.[[cite:t1c-morris-1295,bt3-madog-dwb]]",
        "Then the king did something that showed the rising had been about real wrongs. He named Havering and William Sikun, constable of Conwy, to inquire, on ‘the grave complaint of the men of the community of North Wales’, into the trespasses, injuries, extortions and oppressions done to them by sheriffs, bailiffs and other royal officers since the land had come into the king’s hands.[[cite:t1c-morris-1295]]",
        "## The Last Rising",
        "Morris called his chapter on these years ‘The Last Rising’ of the Cymry against Edward I, and named it for its three leaders, Madog, Maelgwn and Morgan, who rose in the north, the west and Glamorgan together.[[cite:t1c-morris-1294]]",
        "Madog himself was kept in captivity in London, and what became of him in the end is not known. But the rising he led as ‘Prince of Wales’ had held a king at bay through a winter, sent the second army for Gascony home, and won from Edward an inquiry into the wrongs of North Wales.[[cite:bt3-madog-dwb,t1c-morris-1294,t1c-morris-1295]]",
    ],
    cy=[
        "## Galw i Gasgwyn",
        "Dechreuodd y gwrthryfel a roes galon i’r Albanwyr gyda galw dynion i ryfel yn Ffrainc. Yn 1294, ysgrifenna J. E. Morris, roedd bryd Edward ar Gasgwyn, a galwodd gwŷs ei farwniaid ymladd i Portsmouth erbyn 1 Medi. Anodd oedd codi gwŷr traed yn Lloegr, felly galwodd am wŷr o Gymru hefyd.[[cite:t1c-morris-1294]]",
        "Drwy orchmynion 30 Awst roedd Reginald de Grey i godi gwŷr o Sir y Fflint a’r Pedwar Cantref, a Robert de Staundon o dair sir newydd gogledd Cymru. Roeddent i fod yn Amwythig ar 30 Medi, a eilw Morris yn union ddiwrnod y gwrthryfel Cymreig.[[cite:t1c-morris-1294]]",
        "Ar 1 Hydref aeth stori ar led fod dau o swyddogion y brenin yn y de, Geoffrey Clement a Walter de Pederton, wedi’u lladd; anwir oedd y stori am Pederton. Bedwar diwrnod wedyn trowyd yn ôl fintai o Gymry a oedd wedi cyrraedd Caerwynt ar y ffordd i’r llongau, ac ar y 15fed aeth gwysion allan yn galw’r barwniaid i gyngor rhyfel yng Nghaerwrangon, tra rhoddwyd y gorau i’r ail fyddin i Gasgwyn.[[cite:t1c-morris-1294]]",
        "Nid oedd gan Morris amheuaeth beth a gyneuodd y tân. ‘Y ffaith blaen,’ ysgrifennodd, ‘yw’r gorfodaeth i wasanaethu dros y môr.’ Y Saeson eu hunain a roddodd yr arfau yn nwylo’r Cymry.[[cite:t1c-morris-1294]]",
        "Torrodd y gwrthryfel allan yr un pryd yn Aberteifi, Buellt, y Bere, Dinbych a Chaernarfon, lleoedd mor bell oddi wrth ei gilydd ag arfordir Ceredigion a bryniau Eryri, a noda Morris fod y rhyfel wedi’i gyfrif o 30 Medi, yr union ddiwrnod yr oedd y milwyr i fod yn Amwythig.[[cite:t1c-morris-1294]]",
        "## Morgan ym Morgannwg",
        "Cyrhaeddodd y gwrthryfel fannau a fu’n dawel ym mhob rhyfel cynharach. Noda Morris na chododd Morgannwg erioed o’r blaen, a mai ei arweinydd oedd rhyw Forgan, neu Rys ap Morgan, y collasai ei hynafiaid eu tiroedd i’r Clariaid.[[cite:t1c-morris-south]]",
        "Datganodd Morgan ei fod dan arfau yn erbyn Iarll Caerloyw yn unig, nid yn erbyn y brenin. Dywedir iddo yrru’r iarll yn llwyr o’i diroedd a chymryd castell Morlais ei hun. Rhoddodd y croniclydd odledig Langtoft hyn mewn pedair llinell o Ffrangeg: roedd yr iarll wedi colli ei diroedd yn ne Cymru, a Morgan wedi eu dinistrio, ond i’r Brenin Edward ni ddymunai Morgan ddim ond da.[[cite:t1c-morris-south]]",
        "## Maelgwn yn y gorllewin",
        "Yn y gorllewin yr arweinydd, yng ngeiriau croniclydd a ddyfynna Morris, oedd ‘gŵr ieuanc o’r enw Maelgwn’, y gwnaeth y Cymry lawer o niwed dano o gwmpas Penfro ac Aberteifi. Cododd deiliaid John de Hastings hefyd.[[cite:t1c-morris-south]]",
        "Ffodd gweddw Geoffrey Clement i Lanbadarn, a thybiai Morris y gallai Aberteifi ei hun fod wedi’i chymryd pan laddwyd ei gŵr. Yn ddiweddarach rhoddwyd Llanbadarn dan warchae, ac er na allai’r Cymry ei chymryd, torasant hi i ffwrdd yn llwyr ar y tir.[[cite:t1c-morris-south]]",
        "## Llanbadarn dan warchae",
        "Tra cedwid y brenin yng Nghonwy, roedd Roger de Molis wedi’i gau yn Llanbadarn, ger Aberystwyth, ac ym mis Chwefror 1295 roedd y castell wedi’i dorri i ffwrdd o hyd.[[cite:t1c-morris-1295]]",
        "Anfonodd y brenin o Gonwy, a William de Valence o Gaerfyrddin, orchmynion at gwnstabl Bryste i anfon cymorth i mewn: bwyd, pum mil o folltau bwa croes a dwsin o fwâu croes. Cydnabu Roger de Molis y nwyddau ar 12 Ebrill. Noda Morris i helyntion Gasgwyn, Cymru a’r Alban, a ddaeth i gyd ar unwaith, yrru’r goron i ddyled.[[cite:t1c-morris-1295]]",
        "## Edward i Fôn",
        "Yn Ebrill aeth y brenin i’r maes eto, gyda sgwadron marchogion Grey, rhyw saith deg o wŷr bwa croes a bron i ddwy fil o wŷr traed o Swydd Gaerhirfryn a Swydd Gaer. Ar 9 a 10 Ebrill symudodd y fyddin i Fangor, ac ar 15 Ebrill meddiannwyd Môn a gosododd y brenin ei bencadlys yn Llan-faes.[[cite:t1c-morris-1295]]",
        "Yno gorchmynnodd Edward ar unwaith godi castell newydd ym Miwmares, gyda William de Felton yn gwnstabl, a gorfododd chwe chant o wŷr Môn i ymuno â’i fyddin. Wedi gadael yr ynys ar 6 Mai treuliodd y fyddin dair wythnos yn chwilio’r wlad o gwmpas Dolgellau ac yn gwthio ymlaen i Harlech a Thywyn.[[cite:t1c-morris-1295]]",
        "Mae rhestr wedi goroesi o saith deg a phedwar o wystlon a gymerwyd o Sir Gaernarfon a Meirionnydd. Amheuai Morris a oedd Madog wedi ildio eto, oherwydd nid oedd arweinwyr y gwrthryfel wedi ymostwng yn derfynol.[[cite:t1c-morris-1295]]",
        "## O gwmpas Cymru mewn haf",
        "Yna marchogodd y brenin o gwmpas gweddill Cymru. Bu wythnos yn Llanbadarn ac yn Aberteifi ar 2 a 3 Mehefin, yna yn Emlyn; croesodd Sir Gaerfyrddin, ac ar 10 ac 11 Mehefin roedd ar y trothwy drosodd i Frycheiniog heibio Llanddeusant a Llywel.[[cite:t1c-morris-1295]]",
        "Ar 14 a 15 Mehefin roedd ym Merthyr Tudful. Yno cymerodd Forgannwg i’w law ei hun, a derbyniodd ymostyngiad y gwŷr a gododd dan Forgan, yn groes i ddymuniad eu harglwydd, Iarll Caerloyw, a gosododd ei geidwad ei hun dros y wlad; ni chafodd yr iarll ei diroedd yn ôl tan yr hydref.[[cite:t1c-morris-1295]]",
        "O Aberhonddu ar 16 Mehefin gwthiodd y brenin drwodd i’r Trallwng erbyn 21 Mehefin ac roedd yn ôl yng Nghonwy erbyn y 30ain. Ar 9 a 10 Gorffennaf roedd yng Nghaernarfon, yna croesodd i Fôn lle’r oedd y gwaith ar Fiwmares wedi dechrau, ac erbyn 21 Gorffennaf roedd yng Nghaerwrangon, wyth mis wedi iddo gychwyn gyntaf.[[cite:t1c-morris-1295]]",
        "## Cwynion y gogledd",
        "Gadawyd John de Havering yn ustus gogledd Cymru i wneud yr heddwch. Wrth ymweld â Chricieth a Harlech, cafodd dri deg chwech o wŷr yng ngarsiwn y naill a thri deg saith yn y llall.[[cite:t1c-morris-1295]]",
        "Dywed cronicl Cymreig diweddarach i Fadog, ac yntau dan arfau o hyd, wneud cyrch i Swydd Amwythig, ac mai Havering a’i dygodd i ildio o’r diwedd; dywed un awdur o Sais hefyd mai Havering a dderbyniodd yr ymostyngiad olaf. Tybiai Morris y gallai’r hanes fod yn wir. Mae’r Bywgraffiadur yn dyddio ildio Madog i ddiwedd Gorffennaf neu ddechrau Awst 1295.[[cite:t1c-morris-1295,bt3-madog-dwb]]",
        "Yna gwnaeth y brenin rywbeth a ddangosai fod y gwrthryfel yn ymwneud â chamweddau gwirioneddol. Penododd Havering a William Sikun, cwnstabl Conwy, i ymchwilio, ar ‘gŵyn ddifrifol gwŷr cymuned gogledd Cymru’, i’r camweddau, yr anafiadau, y trawsfeddiannu a’r gormes a wnaed iddynt gan siryfion, beilïaid a swyddogion eraill y brenin er pan ddaeth y wlad i’w ddwylo.[[cite:t1c-morris-1295]]",
        "## Y gwrthryfel olaf",
        "Galwodd Morris ei bennod ar y blynyddoedd hyn yn ‘The Last Rising’, gwrthryfel olaf y Cymry yn erbyn Edward I, a’i henwi ar ôl ei dri arweinydd, Madog, Maelgwn a Morgan, a gododd yn y gogledd, y gorllewin a Morgannwg gyda’i gilydd.[[cite:t1c-morris-1294]]",
        "Cadwyd Madog ei hun yn gaeth yn Llundain, ac nid yw’n hysbys beth a ddaeth ohono yn y diwedd. Ond roedd y gwrthryfel a arweiniodd fel ‘Tywysog Cymru’ wedi dal brenin draw drwy aeaf, anfon yr ail fyddin i Gasgwyn adref, ac ennill gan Edward ymchwiliad i gamweddau gogledd Cymru.[[cite:bt3-madog-dwb,t1c-morris-1294,t1c-morris-1295]]",
    ],
)

# ================================================================ Prince of Wales, 1258
ADD["event:Prince of Wales"] = dict(
    en=[
        "## Oxford, 1258",
        "That work had begun in the very months when England itself was in turmoil. Lloyd writes that Henry III was preparing to renew the war in 1258 when the barons rose against his misrule, and the Welsh question sank into the background.[[cite:t1c-lloyd-1258]]",
        "The reformers came armed to the famous assembly at Oxford on 11 June, but with no wish to march into Wales. They believed that the need of the hour was to limit the power of the king, not of Llywelyn, and the abbot of Aberconwy had no difficulty in winning for his master a truce of thirteen months, which left Llywelyn all his conquests and only let Henry send food to his hard-pressed castles at Diserth and Degannwy.[[cite:t1c-lloyd-1258]]",
        "Llywelyn would gladly have gone further. Matthew Paris says he offered 4,500 marks for a peace that recognised his conquests, but the king would not hear of it.[[cite:t1c-lloyd-1258]]",
        "Nearly all the lords of the March, Lloyd adds, were themselves among the reformers.[[cite:t1c-lloyd-1258]]",
        "## The Years of Turmoil",
        "A. G. Bradley, writing of the princes before Owain Glyndŵr, saw 1257 and 1258 as one long turmoil of war in every part of Wales, with Llywelyn everywhere recognised as the national leader. A battle on the Tywi, which some chroniclers called the bloodiest ever fought between Welsh and English, cost the English two thousand men.[[cite:t1c-brad-66]]",
        "The Perfeddwlad, the Middle Country between the Conwy and the Dee, had been granted to the king’s son Edward, then Earl of Chester, whose agents there were notorious for their oppression. Llywelyn swept the whole country clear of them from the Conwy to the Dee. Edward sent to Ireland for help, but Llywelyn’s ships met the Irish ships at sea and drove them back.[[cite:t1c-brad-66]]",
        "Henry III gathered, in the chronicler’s words, ‘the whole strength of England from St. Michael’s Mount to the river Tweed’, marched across the wasted Middle Country, and found once more the old helplessness on the Conwy, faced with its strong defences and mountains alive with quick-moving spearmen. Ten thousand of Llywelyn’s men, Bradley says, had bound themselves by oath to die rather than submit.[[cite:t1c-brad-66]]",
        "## The Princes Who Stood With Him",
        "Every Welsh prince but one was now on Llywelyn’s side, and at an assembly of the great men of all Wales he received the homage and fealty of the lesser lords. It was no doubt with the consent of that gathering, Lloyd writes, that he began to call himself prince of Wales.[[cite:t1c-lloyd-1258]]",
        "Lloyd believed that the names in the agreement with the Scots of 18 March may be read as a list of those present. Beside Llywelyn stood his brother Dafydd; Gruffudd ap Madog of Maelor; Maredudd ap Rhys and Maredudd ab Owain; Rhys Fychan; Owain ap Maredudd of Cydewain; Madog ap Gwenwynwyn of Mawddwy; Maredudd ap Llywelyn of Mechain; Madog Fychan; Owain ap Bleddyn; and Elise and Gruffudd, the sons of Iorwerth.[[cite:t1c-lloyd-1258]]",
        "The compact with the Scots soon lost its urgency, since neither people now feared invasion, but Lloyd saw in it the width of Llywelyn’s outlook and the breadth of the support he enjoyed.[[cite:t1c-lloyd-1258]]",
        "## Victory at Cilgerran",
        "Good fortune, Lloyd wrote, seemed to wait on every move of the Cymry, until they believed their arms were under the special blessing of heaven. Early in September 1258 Dafydd ap Gruffudd, Maredudd ab Owain and Rhys Fychan were together in Emlyn, where a meeting had been arranged at Cilgerran with the king’s men gathered at Cardigan.[[cite:t1c-lloyd-1258]]",
        "But on the evening of 4 September Patrick of Chaworth, the king’s seneschal, fell on them with all his host. Though taken by surprise and fewer in number, the Cymry met the attack, and in the rout that followed the lord of Kidwelly himself was slain.[[cite:t1c-lloyd-1258]]",
        "## The Truce at Rhyd Chwima",
        "The year 1259 saw no lessening of Llywelyn’s greatness. The usual summons went out in England for a summer campaign in Wales, but it was largely a matter of form, for all eyes were on France, and what the king’s government wanted from Llywelyn was a renewal of the truce.[[cite:t1c-lloyd-1258]]",
        "Royal commissioners met him on 25 June 1259 at Rhyd Chwima, the ford of Montgomery, which saw so many agreements of the kind, and the truce was confirmed by the king a month later, to run from 1 August 1259 to the same day in 1260.[[cite:t1c-lloyd-1258]]",
        "Llywelyn wanted more than a truce. His envoy to the court, Bishop Richard of Bangor, was ready to offer 16,000 marks for a lasting peace on terms his lord could accept, but got no answer.[[cite:t1c-lloyd-1258]]",
        "## The Prince’s Barons",
        "Lloyd counted the princes of Wales as Llywelyn’s ‘barons’, whose homage was the firm foundation of his title, and he found no sign of weakness among them. The principality, he wrote, never looked so flourishing as in the year or two before Edward I cut it back to Gwynedd above Conwy.[[cite:t1c-lloyd-powys]]",
        "One deed shows how real the title had become. When the four sons of Gruffudd ap Madog of Maelor, who had died in 1269 and was buried at Valle Crucis, made provision for their mother in 1270, the deed was sealed at Dinas Brân Castle and sent to Llywelyn for his approval, ‘with the confirmation of Llywelyn, then prince of Wales’.[[cite:t1c-lloyd-powys]]",
        "For a time there was confidence between prince and crown. As late as September 1273, Lloyd notes, Llywelyn wrote in friendly terms to Reginald de Grey, justiciar of Chester, acknowledging an invitation to the new king’s coronation and promising venison for the royal larder.[[cite:t1c-lloyd-1275]]",
        "## A New Thing in Wales",
        "So, in Lloyd’s words, the man who a few years before had been lord of only a few cantrefs in the north proved his claim to have founded ‘that entirely new thing — a veritable principality of all Wales’, while the English government, busy with other matters, could only stand aside.[[cite:t1c-lloyd-1258]]",
        "The title Llywelyn first took in 1258, at the assembly of the princes, did not begin as a gift from a king. It was given to him by the lords of Wales themselves, gathered together, who did him homage as their prince and stood beside him in the field.[[cite:t1c-lloyd-1258,t1c-lloyd-powys]]",
    ],
    cy=[
        "## Rhydychen, 1258",
        "Roedd y gwaith hwnnw wedi dechrau yn yr union fisoedd pan oedd Lloegr ei hun mewn cythrwfl. Dywed Lloyd fod Harri III yn paratoi i ailddechrau’r rhyfel yn 1258 pan gododd y barwniaid yn erbyn ei gamlywodraeth, a suddodd pwnc Cymru i’r cefndir.[[cite:t1c-lloyd-1258]]",
        "Daeth y diwygwyr dan arfau i’r cynulliad enwog yn Rhydychen ar 11 Mehefin, ond heb awydd i orymdeithio i Gymru. Credent mai angen yr awr oedd cyfyngu ar rym y brenin, nid Llywelyn, ac ni chafodd abad Aberconwy drafferth ennill i’w arglwydd gadoediad o dri mis ar ddeg, a adawai i Lywelyn ei holl oresgyniadau ac a ganiatâi i Harri yn unig anfon bwyd i’w gestyll gwarchaeedig yn Diserth a Degannwy.[[cite:t1c-lloyd-1258]]",
        "Byddai Llywelyn yn falch o fynd ymhellach. Dywed Matthew Paris iddo gynnig 4,500 o farciau am heddwch a gydnabyddai ei oresgyniadau, ond ni fynnai’r brenin glywed am y peth.[[cite:t1c-lloyd-1258]]",
        "Roedd bron holl arglwyddi’r Mers, ychwanega Lloyd, ymhlith y diwygwyr eu hunain.[[cite:t1c-lloyd-1258]]",
        "## Y blynyddoedd cythryblus",
        "Gwelai A. G. Bradley, wrth ysgrifennu am y tywysogion cyn Owain Glyndŵr, 1257 a 1258 yn un cythrwfl hir o ryfel ym mhob rhan o Gymru, a Llywelyn wedi’i gydnabod ym mhobman yn arweinydd y genedl. Costiodd brwydr ar Dywi, a alwyd gan rai croniclwyr y waedlyd erioed rhwng y Cymry a’r Saeson, ddwy fil o wŷr i’r Saeson.[[cite:t1c-brad-66]]",
        "Roedd y Berfeddwlad, y wlad rhwng Conwy a Dyfrdwy, wedi’i rhoi i Edward fab y brenin, Iarll Caer ar y pryd, a’i swyddogion yno yn enwog am eu gormes. Ysgubodd Llywelyn y wlad gyfan yn glir ohonynt o Gonwy i Ddyfrdwy. Anfonodd Edward i Iwerddon am gymorth, ond cyfarfu llongau Llywelyn â llongau Iwerddon ar y môr a’u gyrru’n ôl.[[cite:t1c-brad-66]]",
        "Casglodd Harri III, yng ngeiriau’r croniclydd, holl nerth Lloegr o Fynydd Sant Mihangel hyd afon Tweed, gorymdeithiodd ar draws y Berfeddwlad anrheithiedig, a chael unwaith eto yr hen ddiymadferthedd ar lan Conwy, yn wyneb ei hamddiffynfeydd cryfion a’i mynyddoedd yn fyw o waywffonwyr chwim. Roedd deng mil o wŷr Llywelyn, medd Bradley, wedi rhwymo eu hunain drwy lw i farw yn hytrach nag ildio.[[cite:t1c-brad-66]]",
        "## Y tywysogion a safodd gydag ef",
        "Roedd pob tywysog yng Nghymru ond un bellach o blaid Llywelyn, ac mewn cynulliad o wŷr mawr Cymru gyfan derbyniodd wrogaeth a llw ffyddlondeb yr arglwyddi llai. Gyda chydsyniad y cynulliad hwnnw, yn ddiau, ysgrifenna Lloyd, y dechreuodd alw ei hun yn dywysog Cymru.[[cite:t1c-lloyd-1258]]",
        "Credai Lloyd y gellir darllen yr enwau yn y cytundeb â’r Albanwyr, 18 Mawrth, fel rhestr o’r rhai a oedd yno. Wrth ochr Llywelyn safai ei frawd Dafydd; Gruffudd ap Madog o Faelor; Maredudd ap Rhys a Maredudd ab Owain; Rhys Fychan; Owain ap Maredudd o Gydewain; Madog ap Gwenwynwyn o Fawddwy; Maredudd ap Llywelyn o Fechain; Madog Fychan; Owain ap Bleddyn; ac Elise a Gruffudd, meibion Iorwerth.[[cite:t1c-lloyd-1258]]",
        "Buan y collodd y cytundeb â’r Albanwyr ei frys, gan nad ofnai’r naill bobl na’r llall oresgyniad mwyach, ond gwelai Lloyd ynddo ehangder gorwelion Llywelyn a lled y gefnogaeth a gâi.[[cite:t1c-lloyd-1258]]",
        "## Buddugoliaeth yng Nghilgerran",
        "Ymddangosai fod ffawd dda, ysgrifennodd Lloyd, yn disgwyl am bob symudiad gan y Cymry, nes iddynt gredu bod eu harfau dan fendith arbennig y nef. Ddechrau Medi 1258 roedd Dafydd ap Gruffudd, Maredudd ab Owain a Rhys Fychan gyda’i gilydd yn Emlyn, lle trefnwyd cyfarfod yng Nghilgerran â gwŷr y brenin a gasglwyd yn Aberteifi.[[cite:t1c-lloyd-1258]]",
        "Ond ar noswaith 4 Medi disgynnodd Patrick de Chaworth, distain y brenin, arnynt â’i holl lu. Er eu synnu a’u bod yn llai o ran nifer, safodd y Cymry’r ymosodiad, ac yn y chwalfa a ddilynodd lladdwyd arglwydd Cydweli ei hun.[[cite:t1c-lloyd-1258]]",
        "## Y cadoediad yn Rhyd Chwima",
        "Ni welodd 1259 leihad ym mawredd Llywelyn. Aeth y wŷs arferol allan yn Lloegr am ymgyrch haf yng Nghymru, ond mater o ffurf oedd hi gan mwyaf, oherwydd roedd pob llygad ar Ffrainc, a’r hyn a geisiai llywodraeth y brenin gan Lywelyn oedd adnewyddu’r cadoediad.[[cite:t1c-lloyd-1258]]",
        "Cyfarfu comisiynwyr y brenin ag ef ar 25 Mehefin 1259 yn Rhyd Chwima, rhyd Trefaldwyn, a welodd gynifer o gytundebau o’r fath, a chadarnhawyd y cadoediad gan y brenin fis yn ddiweddarach, i bara o 1 Awst 1259 hyd yr un dydd yn 1260.[[cite:t1c-lloyd-1258]]",
        "Roedd Llywelyn am fwy na chadoediad. Roedd ei gennad i’r llys, yr Esgob Richard o Fangor, yn barod i gynnig 16,000 o farciau am heddwch parhaol ar delerau y gallai ei arglwydd eu derbyn, ond ni chafodd ateb.[[cite:t1c-lloyd-1258]]",
        "## Barwniaid y tywysog",
        "Cyfrifai Lloyd dywysogion Cymru yn ‘farwniaid’ i Lywelyn, a’u gwrogaeth yn sylfaen gadarn i’w deitl, ac ni chafodd arwydd o wendid yn eu plith. Ni bu golwg mor llewyrchus ar y dywysogaeth erioed, ysgrifennodd, ag yn y flwyddyn neu ddwy cyn i Edward I ei thorri’n ôl i Wynedd uwch Conwy.[[cite:t1c-lloyd-powys]]",
        "Dengys un weithred mor real yr oedd y teitl wedi dod. Pan wnaeth pedwar mab Gruffudd ap Madog o Faelor, a fu farw yn 1269 ac a gladdwyd yng Nglyn y Groes, ddarpariaeth i’w mam yn 1270, seliwyd y weithred yng nghastell Dinas Brân a’i hanfon at Lywelyn i’w chymeradwyo, ‘gyda chadarnhad Llywelyn, tywysog Cymru ar y pryd’.[[cite:t1c-lloyd-powys]]",
        "Am gyfnod bu ymddiriedaeth rhwng y tywysog a’r goron. Mor ddiweddar â Medi 1273, noda Lloyd, ysgrifennodd Llywelyn yn gyfeillgar at Reginald de Grey, ustus Caer, yn cydnabod gwahoddiad i goroni’r brenin newydd ac yn addo cig carw i’r gegin frenhinol.[[cite:t1c-lloyd-1275]]",
        "## Peth newydd yng Nghymru",
        "Felly, yng ngeiriau Lloyd, profodd y gŵr nad oedd ychydig flynyddoedd ynghynt ond arglwydd ychydig gantrefi yn y gogledd ei hawl i fod wedi sefydlu ‘y peth cwbl newydd hwnnw — tywysogaeth wirioneddol ar Gymru gyfan’, tra na allai llywodraeth Lloegr, a’i bryd ar faterion eraill, ond sefyll o’r neilltu.[[cite:t1c-lloyd-1258]]",
        "Ni ddechreuodd y teitl a gymerodd Llywelyn gyntaf yn 1258, yng nghynulliad y tywysogion, fel rhodd gan frenin. Arglwyddi Cymru eu hunain a’i rhoddodd iddo, wedi ymgynnull ynghyd, gan wneud gwrogaeth iddo fel eu tywysog a sefyll wrth ei ochr yn y maes.[[cite:t1c-lloyd-1258,t1c-lloyd-powys]]",
    ],
)
