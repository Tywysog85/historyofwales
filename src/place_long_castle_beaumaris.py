"""Castell Biwmares: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole
Beaumaris set (place, Red Hill 1648, Siwan, From Llanfaes to Newborough) are all kept here, prefix bm-, and the
reading-list items shared by the set are defined here too."""
from person_long_common import src
from refs import P, B

LONG, CITES = {}, {}

_ARCH = "https://archive.org/stream/"
_PEN = _ARCH + "toursinwales03penn/toursinwales03penn_djvu.txt"


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


# ---------------------------------------------------------------- reading-list items for the Beaumaris pages
PENNANT = (P, "Thomas Pennant", "Tours in Wales", "first published 1778–1783; edition by John Rhys, H. Humphreys, Caernarfon, 1883, vol. III",
           "The great traveller’s account of Môn: Beaumaris, its castle and church, Llanfaes and Newborough, from the papers of the old families.",
           "Hanes y teithiwr mawr am Fôn: Biwmares, ei chastell a’i heglwys, Llan-faes a Niwbwrch, o bapurau’r hen deuluoedd.",
           _PEN)
LEWIS_TOPO = (P, "Samuel Lewis", "A Topographical Dictionary of Wales", "S. Lewis and Co., London, 1833",
              "The articles on Beaumaris and Anglesey: the charters, the castle, the town, and the rising of 1648 in full.",
              "Yr erthyglau ar Fiwmares a Môn: y siarteri, y castell, y dref, a gwrthryfel 1648 yn llawn.",
              "https://www.british-history.ac.uk/topographical-dict/wales/pp68-81")
GUIDE_1961 = (B, "Alan Phillips", "Beaumaris Castle: an illustrated souvenir", "HMSO, London, 1961",
              "The official guide of 1961: the plan, the building, the unfinished works and a walk round the castle.",
              "Arweinlyfr swyddogol 1961: y cynllun, y codi, y gwaith na orffennwyd a thaith o gwmpas y castell.",
              "https://archive.org/details/beaumaris-castle-offiical-guidebook")
PHILLIPS_CW = (B, "John Roland Phillips", "Memoirs of the Civil War in Wales and the Marches, 1642–1649", "Longmans, Green, London, 1874 (two volumes)",
               "The great old history of the war in Wales, with the Anglesey articles of 1646 and 1648 and the islanders’ declaration printed in full.",
               "Hen hanes mawr y rhyfel yng Nghymru, gydag erthyglau Môn 1646 a 1648 a datganiad yr ynyswyr wedi’u hargraffu’n llawn.",
               "https://archive.org/details/memoirsofcivilwa02philiala")


# ---------------------------------------------------------------- the sources (bm-)
CITES["bm-pennant-castle"] = _s(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales",
    "Tours in Wales, vol. III (1883 edition), ‘Beaumaris’, pp. 25–31",
    "Thomas Pennant, edited by John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive",
    "Thomas Pennant, golygwyd gan John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive",
    ("Edward I, after founding Caernarfon and Conwy, ‘discovered that it was necessary to put another curb on my headstrong "
     "countrymen’, and began the castle in 1295 on a marshy spot near the chapel of St Meugan, with a foss filled from the sea "
     "and a canal so that ships could unload beneath the walls, where iron rings for mooring were still to be seen within the "
     "century; the marsh was once larger and full of bulrushes; the land was private, and the owners were given full "
     "satisfaction, Eneon ap Meredydd, Gryffydd ap Evan and Eneon ap Tegerin receiving lands in Erianell and Tre’r Ddôl free of "
     "rent or service; the inner square is 190 feet, the great hall has five windows and is seventy feet long; a chapel with "
     "Gothic arches and small closets in the wall; the Gunners’ Walk by the entrance facing the sea; the first governor was Sir "
     "William Pickmore, a Gascon knight; the constable was paid £40 a year, the captain of the town £12 3s 4d and the porter "
     "£9 2s 6d, with twenty-four soldiers at fourpence a day; the constable was always captain of the town save once; under "
     "Henry VI a bloody fray between garrison and country people killed Dafydd ap Evan ap Howel of Llwydiarth and many "
     "others; from the time of Sir Rowland Villeville under Henry VII there was no garrison until 1642, when Thomas Cheadle, "
     "deputy to the Earl of Dorset, put men and ammunition into it; in 1643 Thomas Bulkeley, soon Lord Bulkeley, succeeded, "
     "and his son Colonel Richard Bulkeley and the gentlemen of the country held it for the king till June 1646, when it "
     "surrendered on honourable terms to General Mytton, who made Captain Evans deputy governor; in 1653 the garrison cost "
     "£1,703 a year; Edward walled the town, made it a corporation and removed the ancient freeholders by exchange; Henllys, "
     "seat of Gwerydd ap Rhys Goch, one of the Fifteen Tribes, and of his posterity, whom Edward moved to Bodlewyddan, was "
     "given to the corporation; its first member of parliament, Maurice Gryffydd, sat under Edward VI; the ferry to Aber is "
     "four miles over Traeth Lafan; Red Hill, the house of Mr Sparrow, stands at the head of a wooded dingle near the town.",
     "Wedi sefydlu Caernarfon a Chonwy, ‘gwelodd Edward I fod angen ffrwyn arall ar fy nghydwladwyr penstiff’, a dechreuodd y "
     "castell yn 1295 ar dir corsog ger capel Sant Meugan, gyda ffos a lenwid o’r môr a chamlas i longau ddadlwytho dan y "
     "muriau, lle gwelid modrwyau haearn i glymu cychod o fewn y ganrif; roedd y gors gynt yn fwy ac yn llawn brwyn; tir preifat "
     "oedd, a thalwyd yn llawn i’r perchnogion, gydag Einion ap Maredudd, Gruffudd ab Ieuan ac Einion ap Tegerin yn cael tir yn "
     "Erianell a Thre’r Ddôl yn rhydd o rent a gwasanaeth; mae’r sgwâr mewnol yn 190 troedfedd, a phum ffenestr i’r neuadd fawr "
     "sy’n saith deg troedfedd o hyd; capel â bwâu Gothig a chilfachau yn y mur; Rhodfa’r Gynwyr ger y fynedfa at y môr; y "
     "llywodraethwr cyntaf oedd Syr William Pickmore, marchog o Gasgwyn; cafodd y cwnstabl £40 y flwyddyn, capten y dref "
     "£12 3s 4c a’r porthor £9 2s 6c, gyda phedwar ar hugain o filwyr ar bedair ceiniog y dydd; roedd y cwnstabl bob amser yn "
     "gapten y dref ond unwaith; dan Harri VI lladdwyd Dafydd ab Ieuan ap Hywel o Lwydiarth a llawer eraill mewn ffrwgwd "
     "gwaedlyd rhwng y gwarchodlu a gwŷr y wlad; o amser Syr Rowland Villeville dan Harri VII nid oedd gwarchodlu hyd 1642, pan "
     "roddodd Thomas Cheadle, dirprwy Iarll Dorset, wŷr ac arfau ynddo; yn 1643 dilynodd Thomas Bulkeley, yn fuan yr Arglwydd "
     "Bulkeley, a daliodd ei fab y Cyrnol Richard Bulkeley a boneddigion y wlad ef dros y brenin hyd fis Mehefin 1646, pan "
     "ildiodd ar delerau anrhydeddus i’r Cadfridog Mytton, a wnaeth y Capten Evans yn ddirprwy lywodraethwr; yn 1653 costiai’r "
     "gwarchodlu £1,703 y flwyddyn; codasai Edward furiau am y dref, ei gwneud yn gorfforaeth a symud yr hen rydd-ddeiliaid "
     "drwy gyfnewid tir; rhoddwyd Henllys, cartref Gwerydd ap Rhys Goch, un o’r Pymtheg Llwyth, a’i ddisgynyddion, a symudodd "
     "Edward i Fodelwyddan, i’r gorfforaeth; eisteddodd ei haelod seneddol cyntaf, Maurice Gruffudd, dan Edward VI; mae’r "
     "fferi i Aber bedair milltir dros Draeth Lafan; saif Red Hill, tŷ Mr Sparrow, ym mhen pant coediog ger y dref."),
    url=_PEN)

CITES["bm-pennant-llanfaes"] = _s(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales",
    "Tours in Wales, vol. III (1883 edition), ‘Llanfaes’, pp. 32–34",
    "Thomas Pennant, edited by John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive",
    "Thomas Pennant, golygwyd gan John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive",
    ("The friary of Llanfaes was founded by Prince Llywelyn ap Iorwerth, by the tradition of the country over the grave of his "
     "wife Joan, daughter of King John, who died in 1237; a son of a Danish king, Lord Clifford, and many barons and knights who "
     "fell in the Welsh wars were also buried there; it was dedicated to St Francis and consecrated by Bishop Hywel, who died in "
     "1240; its church and house were destroyed and its lands wasted in the rising of Madog, and Edward II remitted its taxes; "
     "the friars were strong favourers of Glyndŵr: Henry IV plundered the convent, put several friars to the sword and carried "
     "away the rest, later freeing them and restoring the place with English friars; Henry V by patent set eight friars there, "
     "only two of them to be Welsh; at the dissolution it was sold, later came to the White family and then to Lord Bulkeley; "
     "the church had become a barn and the coffin of Princess Joan a watering trough; the editor adds that the coffin was "
     "removed and set under a Gothic building in the grounds of Baron Hill; a great battle was fought near Llanfaes about 818.",
     "Sefydlwyd brodordy Llan-faes gan y Tywysog Llywelyn ab Iorwerth, yn ôl traddodiad y wlad dros fedd ei wraig Siwan, merch "
     "y Brenin John, a fu farw yn 1237; claddwyd yno hefyd fab i frenin o Ddenmarc, yr Arglwydd Clifford, a llawer o farwniaid a "
     "marchogion a syrthiodd yn y rhyfeloedd Cymreig; fe’i cysegrwyd i Sant Ffransis gan yr Esgob Hywel, a fu farw yn 1240; "
     "dinistriwyd ei eglwys a’i dŷ ac anrheithiwyd ei diroedd yng ngwrthryfel Madog, a maddeuodd Edward II ei drethi; roedd y "
     "brodyr yn gefnogwyr cryf i Lyndŵr: anrheithiodd Harri IV y tŷ, lladd rhai o’r brodyr a chludo’r lleill ymaith, cyn eu "
     "rhyddhau ac adfer y lle gyda brodyr o Saeson; trwy freinlen gosododd Harri V wyth brawd yno, dim ond dau ohonynt i fod yn "
     "Gymry; adeg y diddymu fe’i gwerthwyd, ac aeth wedyn i deulu White ac yna i’r Arglwydd Bulkeley; roedd yr eglwys yn ysgubor "
     "ac arch y Dywysoges Siwan yn gafn dŵr i anifeiliaid; ychwanega’r golygydd fod yr arch wedi’i symud a’i gosod dan adeilad "
     "Gothig ar dir Baron Hill; ymladdwyd brwydr fawr ger Llan-faes tua 818."),
    url=_PEN)

CITES["bm-pennant-newborough"] = _s(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales",
    "Tours in Wales, vol. III (1883 edition), ‘Newborough’, pp. 1–4",
    "Thomas Pennant, edited by John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive",
    "Thomas Pennant, golygwyd gan John Rhys (Caernarfon: H. Humphreys, 1883); Internet Archive",
    ("Newborough, properly Rhosyr, was a manor of the Welsh princes, divided between the officers of the prince’s household, "
     "the maerdrefwyr who looked after his demesne and the garddwyr who held small plots called gerddi, and eight gavels held "
     "by freeholders whose descendants still held them; it was the seat of justice for the whole commote of Menai, long after "
     "it came under the English; Edward I made the town a corporation with a guild merchant and other privileges, confirmed by "
     "parliament in the first year of Edward III, and from this time it was called Newborough; later in that reign it had "
     "ninety-three houses, thirteen gardens, one orchard, twelve crofts and sixty small closes; the palace and royal chapel "
     "still stood under Edward III, for an inquisition of 1329 required the tenants of Menai to repair them; Newborough sent "
     "members to parliament under Henry VIII and Edward VI until the right passed to Beaumaris; it now lived by making mats "
     "and ropes of sea-reed grass.",
     "Roedd Niwbwrch, neu’n gywirach Rhosyr, yn faenor i’r tywysogion Cymreig, wedi’i rhannu rhwng swyddogion llys y tywysog, "
     "y maerdrefwyr a ofalai am ei dir a’r garddwyr a ddaliai leiniau bychain a elwid gerddi, ac wyth gafael a ddelid gan "
     "rydd-ddeiliaid yr oedd eu disgynyddion yn eu dal o hyd; dyma lys barn cwmwd Menai i gyd, ymhell wedi iddo ddod dan y "
     "Saeson; gwnaeth Edward I y dref yn gorfforaeth gyda gild masnach a breintiau eraill, a gadarnhawyd gan y senedd ym "
     "mlwyddyn gyntaf Edward III, ac o hynny ymlaen fe’i gelwid yn Niwbwrch; yn ddiweddarach yn y teyrnasiad hwnnw roedd "
     "ganddi naw deg tri o dai, tair gardd ar ddeg, un berllan, deuddeg crofft a thrigain o leiniau caeedig; safai’r llys a’r "
     "capel brenhinol o hyd dan Edward III, oherwydd gorchmynnodd ymchwiliad yn 1329 i denantiaid Menai eu trwsio; anfonai "
     "Niwbwrch aelodau i’r senedd dan Harri VIII ac Edward VI nes i’r hawl fynd i Fiwmares; bellach roedd yn byw ar wneud "
     "matiau a rhaffau o forhesg."),
    url=_PEN)

CITES["bm-guide"] = _s(
    "Beaumaris Castle guide, 1961", "Arweinlyfr Castell Biwmares, 1961",
    "Beaumaris Castle / Castell Biwmaris: an illustrated souvenir",
    "Alan Phillips (London: HMSO, 1961; fourth impression 1971), the official guide; Internet Archive",
    "Alan Phillips (Llundain: HMSO, 1961; pedwerydd argraffiad 1971), yr arweinlyfr swyddogol; Internet Archive",
    ("Beaumaris is the eighth and last of Edward I’s castles in North Wales and the nearest to perfection of design, its site "
     "level and uncluttered so that a concentric plan could be fully carried out, with an outer curtain overlooked by a higher "
     "inner wall so that both could shoot at once; it was built after the rising of 1294 led by Madog, to control the rich "
     "corn lands of Anglesey and guard the Menai where troops could embark for the mainland; Pennant’s ‘another curb on my "
     "headstrong countrymen’; the name comes from Norman French for ‘beautiful marsh’; the owners of the site were given "
     "forfeited land elsewhere; James of St George was the architect and Sir William Pickmore of Gascony the first governor; "
     "work began in 1295 and stone was brought from Penmon, grit and limestone, dark grey but so varied as to look like "
     "chequerwork; by 1298 the castle was said to be ready, at a cost of over £7,000; the great hall in the inner ward, the "
     "inner part of the south gatehouse and the upper storeys of all the towers were never finished; between about 1306 and "
     "1313 the north gatehouse was built up and the moat deepened; by the middle of the fourteenth century eight towers lacked "
     "lead and nearly all the timbers had perished; Stow wrote in 1580 ‘A strong Fotresse if it had bin manned and "
     "victualled’; Harry Hotspur was constable and allied himself with the Welsh against Henry IV; in 1646 it was yielded to "
     "Major-General Mytton; Grose noted in 1786 that julyflowers grew all over it and nowhere else on the island; an eisteddfod "
     "was held in the courtyard in 1832; the Bulkeley family owned the castle for centuries until in 1925 Sir Richard "
     "Williams-Bulkeley placed it in the guardianship of the Commissioners of Works; the inner ward is a rectangle with drum "
     "towers at the corners, D-shaped towers on the east and west and twin gatehouses on the north and south, equal gatehouses "
     "being rare; the outer ward is an octagon; the outer gates are out of line with the gatehouses; the Gate next the Sea "
     "with its dock, the ring for boats on the buttress of Gunners’ Walk, which held the castle mill; a forty-ton ship could "
     "reach the main gate by 1296; the outer wall walk is about 400 yards long at about 27 feet, passing a dozen towers; the "
     "north gatehouse held a great hall with five huge windows; a second hall was planned against the east curtain, where two "
     "vast fireplaces were built but never used; the vaulted chapel in Chapel Tower has lancet windows and arcading, with two "
     "chambers from which people could watch the services unseen; wall passages as at Caernarfon; the inner walls are 43 feet "
     "high and nearly 16 feet thick; the corner towers are called Rustycoker and Pilardesbathe, and the basement of Rustycoker "
     "was possibly a prison; the inner court is about 194 by 175 feet.",
     "Biwmares yw’r wythfed a’r olaf o gestyll Edward I yng Ngogledd Cymru a’r agosaf at gynllun perffaith, ar safle gwastad a "
     "chlir fel y gellid cwblhau cynllun consentrig, gyda mur allanol dan gysgod mur mewnol uwch fel y gallai’r ddau saethu ar "
     "yr un pryd; fe’i codwyd wedi gwrthryfel 1294 dan Fadog, i reoli tiroedd ŷd cyfoethog Môn a gwarchod y Fenai lle gallai "
     "milwyr fynd ar longau i’r tir mawr; ‘ffrwyn arall ar fy nghydwladwyr penstiff’ Pennant; daw’r enw o’r Ffrangeg Normanaidd "
     "am ‘gors hardd’; cafodd perchnogion y safle dir a fforffedwyd mewn mannau eraill; James o St George oedd y pensaer a Syr "
     "William Pickmore o Gasgwyn y llywodraethwr cyntaf; dechreuwyd yn 1295 a dygwyd cerrig o Benmon, grut a chalchfaen, yn "
     "llwyd tywyll ond mor amrywiol nes edrych fel bwrdd gwyddbwyll; erbyn 1298 dywedid ei fod yn barod, ar gost o dros £7,000; "
     "ni orffennwyd y neuadd fawr yn y ward fewnol, rhan fewnol y porthdy deheuol na lloriau uchaf y tyrau; rhwng tua 1306 a "
     "1313 codwyd y porthdy gogleddol a dyfnhau’r ffos; erbyn canol y bedwaredd ganrif ar ddeg roedd wyth tŵr heb blwm a bron "
     "y cyfan o’r coed wedi pydru; ysgrifennodd Stow yn 1580 ‘A strong Fotresse if it had bin manned and victualled’; Harry "
     "Hotspur oedd y cwnstabl ac ymunodd â’r Cymry yn erbyn Harri IV; yn 1646 fe’i hildiwyd i’r Uwchfrigadydd Mytton; nododd "
     "Grose yn 1786 fod blodau’r gorffennaf yn tyfu drosto i gyd a ddim yn unman arall ar yr ynys; cynhaliwyd eisteddfod yn y "
     "cwrt yn 1832; bu’r castell ym meddiant teulu Bulkeley am ganrifoedd nes i Syr Richard Williams-Bulkeley ei roi yng ngofal "
     "y Comisiynwyr Gweithfeydd yn 1925; petryal yw’r ward fewnol gyda thyrau crwn ar y corneli, tyrau siâp D i’r dwyrain a’r "
     "gorllewin a phorthdai dwbl i’r gogledd a’r de, ac mae porthdai cyfartal yn brin; wythonglog yw’r ward allanol; nid yw’r "
     "pyrth allanol yn unol â’r porthdai; Porth ger y Môr a’i doc, y fodrwy i gychod ar fwtres Rhodfa’r Gynwyr, a ddaliai "
     "felin y castell; gallai llong deugain tunnell gyrraedd y prif borth erbyn 1296; mae rhodfa’r mur allanol tua 400 llath o "
     "hyd ar uchder o tua 27 troedfedd, heibio i ddwsin o dyrau; yn y porthdy gogleddol roedd neuadd fawr â phum ffenestr "
     "enfawr; cynlluniwyd ail neuadd yn erbyn y mur dwyreiniol, lle codwyd dau le tân enfawr na chawsant eu defnyddio erioed; "
     "mae gan y capel bwaog yn Nhŵr y Capel ffenestri main ac arcêd, gyda dwy siambr i wylio’r gwasanaethau heb eu gweld; "
     "rhodfeydd yn y muriau fel yng Nghaernarfon; mae’r muriau mewnol yn 43 troedfedd o uchder a bron 16 troedfedd o drwch; "
     "Rustycoker a Pilardesbathe yw enwau tyrau’r corneli, ac efallai mai carchar oedd islawr Rustycoker; mae’r cwrt mewnol tua "
     "194 wrth 175 troedfedd."),
    url="https://archive.org/stream/beaumaris-castle-offiical-guidebook/BeaumarisCastleOffiicalGuidebook_Images_djvu.txt")

CITES["bm-morris-1295"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, chapter VII, pp. 263–270: Anglesey occupied and Beaumaris begun, 1295",
    "John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    ("On 15 April 1295 Anglesey was occupied and headquarters fixed at Llanfaes; Edward immediately ordered the building of "
     "Beaumaris castle, with William de Felton as constable and Henry de Lathom with a small squadron of ships to patrol the "
     "strait; he forced 600 Welsh of Anglesey to join his army, and quitted the island on 6 May; within two and a half months "
     "the war had been finished off in Snowdonia, Anglesey and along the Merioneth coast; the letter of February 1296 from "
     "James de St George and Walter de Winchester: the debt already over £500, ten outer and four inner towers begun, four "
     "great gates hung and locked each night, and a postscript that however much had been done it would be worth little if "
     "more were not done; the works of Beaumaris were finished in 1298 at a total cost of £7,041, besides the maintenance of "
     "Felton’s garrison.",
     "Ar 15 Ebrill 1295 meddiannwyd Môn a gosod y pencadlys yn Llan-faes; gorchmynnodd Edward godi castell Biwmares ar unwaith, "
     "gyda William de Felton yn gwnstabl a Henry de Lathom â mintai fechan o longau i wylio’r culfor; gorfododd 600 o Gymry Môn "
     "i ymuno â’i fyddin, a gadawodd yr ynys ar 6 Mai; o fewn dau fis a hanner roedd y rhyfel ar ben yn Eryri, ym Môn ac ar hyd "
     "arfordir Meirionnydd; llythyr Chwefror 1296 gan James o St George a Walter o Winchester: y ddyled eisoes dros £500, deg "
     "tŵr allanol a phedwar mewnol wedi’u dechrau, pedwar porth mawr wedi’u crogi a’u cloi bob nos, ac ôl-nodyn mai ychydig "
     "fyddai gwerth yr hyn a wnaed os na wneid rhagor; gorffennwyd gwaith Biwmares yn 1298 ar gost o £7,041 i gyd, heblaw cynnal "
     "gwarchodlu Felton."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["bm-lloyd-joan"] = _s(
    "Lloyd, 1911", "Lloyd, 1911",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapters XVII–XVIII, on Joan",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("In the summer of 1204 Llywelyn formed a close tie with King John by the promise of the hand of his natural daughter "
     "Joan, an alliance like that of his uncle Dafydd; the promise was made before 15 October 1204, and in the spring of 1205, "
     "when the marriage probably took place, Llywelyn received Ellesmere from the king; in 1211 it was well for Llywelyn that he "
     "had in his wife Joan an advocate who could plead his cause with the king; at Easter 1212 Llywelyn, no doubt with Joan, "
     "spent the feast with John at Cambridge; in 1212 letters from more than one quarter, one of them written by his daughter "
     "Joan, who had no doubt the safety of her husband as well as her father in mind, disclosed a conspiracy among the barons, "
     "and on the 16th John called off the muster; on 18 December 1214, at Monmouth, John ordered four of Llywelyn’s hostages "
     "to be delivered in answer to the petition of his daughter Joan; Joan prepared the conference of September 1224 at "
     "Shrewsbury by an interview with the king at Worcester and was rewarded in February 1225 with the manor of Rothley in "
     "Leicestershire; in August 1226 Joan and Llywelyn with their son Dafydd met the king at Shrewsbury, and she was given the "
     "manor of Condover in Shropshire; in April 1226 Pope Honorius III declared her of lawful birth; the truce of 1228 was no "
     "doubt arranged by Joan, and in November 1228 she was restored to her manors of Condover and Rothley; to her assistance "
     "as advocate and counsellor Llywelyn was much indebted, and in 1232 she appears once more as his representative; Dafydd "
     "was recognised as heir by the English government in 1220, by the pope in 1222 and by the magnates of Wales in 1226, and "
     "did homage in 1229; she died at Aber, the royal seat of Arllechwedd Uchaf, on 2 February 1237; her body was borne across "
     "the sands of Lafan and ferried to the Anglesey shore near the prince’s manor of Llanfaes, to a new burying ground "
     "consecrated by the bishop of St Asaph, and Llywelyn built on the spot a house of Franciscan friars to pray for her soul; "
     "the Franciscans had been only some thirteen years in these islands, and Llywelyn was open to new ideas in religion as in "
     "politics; her stone coffin, with the carved diademed head, was torn from its place at the dissolution and has found "
     "shelter in Baron Hill Park.",
     "Yn haf 1204 clymodd Llywelyn ei hun yn dynn wrth y Brenin John drwy addewid llaw ei ferch Siwan, cynghrair tebyg i un ei "
     "ewythr Dafydd; gwnaed yr addewid cyn 15 Hydref 1204, ac yng ngwanwyn 1205, pan briodwyd hwy yn ôl pob tebyg, cafodd "
     "Llywelyn Ellesmere gan y brenin; yn 1211 da oedd i Lywelyn fod ganddo yn ei wraig Siwan eiriolwraig a allai bledio’i "
     "achos gerbron y brenin; dros y Pasg 1212 bu Llywelyn, a Siwan gydag ef mae’n siŵr, gyda John yng Nghaergrawnt; yn 1212 "
     "datgelodd llythyrau o fwy nag un cyfeiriad, un ohonynt gan ei ferch Siwan, a oedd yn meddwl am ddiogelwch ei gŵr yn "
     "ogystal â’i thad, gynllwyn ymhlith y barwniaid, ac ar yr 16eg galwodd John y llu yn ôl; ar 18 Rhagfyr 1214, yn Nhrefynwy, "
     "gorchmynnodd John ryddhau pedwar o wystlon Llywelyn ar ddeisyfiad ei ferch Siwan; paratôdd Siwan gynhadledd Medi 1224 yn "
     "Amwythig drwy gyfarfod â’r brenin yng Nghaerwrangon a chafodd faenor Rothley yn swydd Gaerlŷr yn wobr yn Chwefror 1225; "
     "yn Awst 1226 cyfarfu Siwan a Llywelyn a’u mab Dafydd â’r brenin yn Amwythig, a chafodd hi faenor Condover yn swydd "
     "Amwythig; yn Ebrill 1226 cyhoeddodd y Pab Honorius III ei bod o enedigaeth gyfreithlon; Siwan a drefnodd gadoediad 1228 "
     "mae’n siŵr, ac yn Nhachwedd 1228 cafodd ei maenorau Condover a Rothley yn ôl; roedd Llywelyn yn ddyledus iawn i’w "
     "chymorth fel eiriolwraig a chynghorwraig, ac yn 1232 mae hi eto’n ei gynrychioli; cydnabuwyd Dafydd yn etifedd gan "
     "lywodraeth Lloegr yn 1220, gan y Pab yn 1222 a chan wŷr mawr Cymru yn 1226, a thalodd wrogaeth yn 1229; bu farw yn Aber, "
     "llys Arllechwedd Uchaf, ar 2 Chwefror 1237; cariwyd ei chorff dros Draeth Lafan a’i gludo mewn cwch i lan Môn ger maenor "
     "y tywysog yn Llan-faes, i fynwent newydd a gysegrwyd gan esgob Llanelwy, a chododd Llywelyn yno dŷ o frodyr Ffransisgaidd "
     "i weddïo dros ei henaid; dim ond rhyw dair blynedd ar ddeg y buasai’r Ffransisgiaid yn yr ynysoedd hyn, ac roedd Llywelyn "
     "yn agored i syniadau newydd mewn crefydd fel mewn gwleidyddiaeth; rhwygwyd ei harch garreg, â’r pen coronog cerfiedig, o’i "
     "lle adeg y diddymu, a chafodd loches ym Mharc Baron Hill."),
    url=_ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["bm-lloyd-llanfaes"] = _s(
    "Lloyd, 1911", "Lloyd, 1911",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 686 and notes, and chapter XX",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("Llanfaes was the royal manor of Tindaethwy, with a port and ferry; its church of St Catherine was in 1254 the most "
     "valuable in the deanery and was quite separate from the friary; other royal residences of the princes in this period were "
     "Caernarfon, Rhosyr, Cemais and Llanfaes; Aber was becoming a favourite residence of the princes of Gwynedd; Llywelyn ap "
     "Gruffudd’s wife Eleanor died in childbirth in June 1282, in the midst of the war, and was buried in the friary at "
     "Llanfaes; their only child, Gwenllian, spent her days as a nun of Sempringham.",
     "Llan-faes oedd maenor frenhinol Dindaethwy, gyda phorthladd a fferi; ei heglwys, Santes Catrin, oedd y fwyaf ei gwerth "
     "yn y ddeoniaeth yn 1254 ac roedd ar wahân i’r brodordy; llysoedd brenhinol eraill y tywysogion yn y cyfnod hwn oedd "
     "Caernarfon, Rhosyr, Cemais a Llan-faes; roedd Aber yn dod yn hoff gartref tywysogion Gwynedd; bu farw Elinor, gwraig "
     "Llywelyn ap Gruffudd, wrth eni plentyn ym Mehefin 1282, ynghanol y rhyfel, a’i chladdu ym mrodordy Llan-faes; treuliodd "
     "eu hunig blentyn, Gwenllian, ei hoes yn lleian yn Sempringham."),
    url=_ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["bm-brut"] = _s(
    "Brut y Tywysogion", "Brut y Tywysogion",
    "Brut y Tywysogion, or The Chronicle of the Princes, s.a. 1237, 1240 and 1282",
    "ed. and trans. John Williams ab Ithel (London: Longman, Green, 1860), pp. 325–327 and 365; Internet Archive",
    "gol. a chyf. John Williams ab Ithel (Llundain: Longman, Green, 1860), tt. 325–327 a 365; Internet Archive",
    ("1237: Dame Joan, daughter of King John and wife of Llywelyn son of Iorwerth, died in the month of February at the court of "
     "Aber, and was buried in a new cemetery on the side of the strand, which Hywel, bishop of Llanelwy, had consecrated; and in "
     "her honour Llywelyn built there a monastery for barefooted monks, which is called Llanfaes in Môn. 1240: Llywelyn son of "
     "Iorwerth, prince of Wales, ‘the man whose good works it would be difficult to enumerate’, died and was buried at "
     "Aberconwy, and after him reigned Dafydd, his son by Joan, the daughter of King John. 1282: Eleanor, wife of Llywelyn, "
     "died in childbirth and was buried in the chapter house of the barefooted friars at Llanfaes in Môn.",
     "1237: bu farw’r Arglwyddes Siwan, merch y Brenin John a gwraig Llywelyn ab Iorwerth, ym mis Chwefror yn llys Aber, a’i "
     "chladdu mewn mynwent newydd ar lan y traeth a gysegrasai Hywel, esgob Llanelwy; ac er anrhydedd iddi adeiladodd Llywelyn "
     "yno fynachlog i’r brodyr troednoeth a elwir Llan-faes ym Môn. 1240: bu farw Llywelyn ab Iorwerth, tywysog Cymru, ‘gŵr "
     "anodd oedd mynegi ei weithredoedd da’, a’i gladdu yn Aberconwy, ac ar ei ôl teyrnasodd Dafydd ei fab o Siwan ferch y "
     "Brenin John. 1282: bu farw Elinor, gwraig Llywelyn, wrth esgor, a’i chladdu yng nghabidyldy’r brodyr troednoeth yn "
     "Llan-faes ym Môn."),
    url=_ARCH + "brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt")

CITES["bm-lewis-beaumaris"] = _s(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Beaumaris, in A Topographical Dictionary of Wales",
    "Samuel Lewis (London, 1833); British History Online",
    "Samuel Lewis (Llundain, 1833); British History Online",
    ("Beaumaris was anciently called Porth Wgyr, and long before Edward’s castle was counted one of the three principal ports "
     "of the Isle of Britain; in 818 a battle was fought nearby when Egbert of the West Saxons took the island, but Merfyn Frych "
     "harried him until, with a hard winter, the Saxons abandoned it; Madog made the island the theatre of his rising, and "
     "Edward chose Porth Wgyr, then called Bonover, giving the owners other lands of equal or greater value; the fortress was "
     "completed in 1296, when the town was incorporated by charter and the constable made captain of the town; the first "
     "governor was Sir William Pickmore, a Gascon; Richard II granted the custody of the castle for life to Gronow ab Tudor; "
     "Henry IV granted it with the whole of Anglesey to Henry Percy, Hotspur; the garrison of twenty-four was often at odds "
     "with the townspeople, and under Henry VI Dafydd ab Ieuan ab Hywel and many others were killed in a conflict; the garrison "
     "was withdrawn under Henry VII; the castle was held for the king from 1642 and surrendered in 1646, and Mytton later made "
     "Captain Evans his deputy; after Mytton the constables were Hugh Courteney, Colonel John Jones and Sir John Carter of "
     "Kinmel until the Restoration, when Viscount Bulkeley, ‘ennobled in reward for his sufferings’, was appointed, and his "
     "descendants held the office until the death of the last Viscount Bulkeley in 1822; much of the town wall on the sea side "
     "was taken down in 1831 to build a new hotel; the charter of Edward I gave the burgesses two bailiffs elected every "
     "Michaelmas, a free prison, a guild merchant with a hanse and freedom from toll and custom throughout the king’s lands, "
     "and the estates of four principal landowners removed on the building of the castle; the charter was confirmed by "
     "Henry, Prince of Wales, in the ninth year of Henry IV and by many later kings; the county hall was built in 1614 and the "
     "assizes and quarter sessions for the county were held there; the borough gaol and county house of correction, one "
     "building, was erected in 1828 with twenty-three wards, six day rooms and six airing yards, though only four or five "
     "prisoners a year were tried at the assizes and sessions; a chapel of St Meugan once stood near the castle.",
     "Porth Wgyr oedd hen enw Biwmares, ac ymhell cyn castell Edward fe’i cyfrifid yn un o dri phrif borthladd Ynys Prydain; "
     "yn 818 ymladdwyd brwydr gerllaw pan gipiodd Egbert o Wessex yr ynys, ond poenodd Merfyn Frych ef nes i’r Saeson, gyda "
     "gaeaf caled, gefnu arni; gwnaeth Madog yr ynys yn faes i’w wrthryfel, a dewisodd Edward Borth Wgyr, a elwid bryd hynny yn "
     "Bonover, gan roi i’r perchnogion dir arall o werth cyfartal neu fwy; gorffennwyd y gaer yn 1296, pan gorfforwyd y dref "
     "drwy siarter a gwneud y cwnstabl yn gapten y dref; y llywodraethwr cyntaf oedd Syr William Pickmore, o Gasgwyn; rhoddodd "
     "Richard II ofal y castell am oes i Ronw ap Tudur; rhoddodd Harri IV ef, gyda Môn gyfan, i Henry Percy, Hotspur; roedd y "
     "gwarchodlu o bedwar ar hugain yn aml yn ymrafael â’r trigolion, a than Harri VI lladdwyd Dafydd ab Ieuan ab Hywel a "
     "llawer eraill mewn ymladdfa; tynnwyd y gwarchodlu’n ôl dan Harri VII; daliwyd y castell dros y brenin o 1642 ac fe’i "
     "hildiwyd yn 1646, a gwnaeth Mytton y Capten Evans yn ddirprwy iddo; ar ôl Mytton y cwnstabliaid oedd Hugh Courteney, y "
     "Cyrnol John Jones a Syr John Carter o Ginmel hyd yr Adferiad, pan benodwyd yr Is-iarll Bulkeley, ‘a ddyrchafwyd yn wobr "
     "am ei ddioddefaint’, a daliodd ei ddisgynyddion y swydd nes marw’r Is-iarll Bulkeley olaf yn 1822; tynnwyd llawer o fur "
     "y dref ar ochr y môr i lawr yn 1831 i godi gwesty newydd; rhoddodd siarter Edward I ddau feili i’r bwrdeisiaid, i’w "
     "hethol bob Gŵyl Fihangel, carchar rhydd, gild masnach â hans a rhyddid rhag toll a thollau drwy holl diroedd y brenin, "
     "ac ystadau pedwar prif dirfeddiannwr a symudwyd pan godwyd y castell; cadarnhawyd y siarter gan Harri, Tywysog Cymru, ym "
     "mlwyddyn naw Harri IV a chan lawer o frenhinoedd wedyn; codwyd neuadd y sir yn 1614 a chynhelid brawdlys a sesiwn "
     "chwarter y sir yno; codwyd carchar y fwrdeistref a thŷ cywiro’r sir, yn un adeilad, yn 1828 gyda thair ward ar hugain, "
     "chwe ystafell ddydd a chwe iard awyr, er mai dim ond pedwar neu bump o garcharorion y flwyddyn a brofid yn y brawdlys "
     "a’r sesiwn; safai capel Sant Meugan gynt ger y castell."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp68-81")

CITES["bm-lewis-anglesey"] = _s(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Anglesey, in A Topographical Dictionary of Wales",
    "Samuel Lewis (London, 1833); British History Online",
    "Samuel Lewis (Llundain, 1833); British History Online",
    ("The monks of Llanfaes, suspected of favouring Owain Glyndŵr, were put to the sword or carried away and their house "
     "plundered when Henry IV first took the field; Hotspur was given the castle of Beaumaris with the whole county of "
     "Anglesey; in the Civil War the people of the island were distinguished by their persevering attachment to the king; the "
     "castle was garrisoned for the king in 1642 and surrendered in June 1646; in 1648 the people of the whole island rose for "
     "the king, then a prisoner in the Isle of Wight, and a council of war decided on a declaration to be signed by every "
     "inhabitant from sixteen to sixty, dated 14 July 1648, which Lewis prints in full; Mytton’s army was seen from Beaumaris "
     "Green coming over Penmaen Mawr; after a skirmish near Cadnant it gathered at Orsedd Migin the morning after crossing the "
     "strait and marched on Beaumaris by Red-hill Park, drawing up on the hill; the islanders, under Colonel Bulkeley as "
     "commander-in-chief and Colonel Roger Whitely as major-general, drew up in the fields below; the Royalists were defeated, "
     "with some slain and four hundred taken prisoner; the town was soon taken, though the church was stubbornly defended; the "
     "two colonels gave themselves up to save the prisoners; the garrison capitulated on honourable terms on 2 October, and on "
     "9 October instruments were exchanged by which estates were to be freed from sequestration and compounded for at two "
     "years’ value; the whole sum taken from the island is thought to have been about £20,000.",
     "Lladdwyd neu cludwyd ymaith fynachod Llan-faes, a amheuid o gefnogi Owain Glyndŵr, ac anrheithiwyd eu tŷ pan aeth Harri "
     "IV i’r maes gyntaf; rhoddwyd castell Biwmares a sir Fôn gyfan i Hotspur; yn y Rhyfel Cartref roedd pobl yr ynys yn nodedig "
     "am eu ffyddlondeb di-ildio i’r brenin; daliwyd y castell dros y brenin yn 1642 ac fe’i hildiwyd ym Mehefin 1646; yn 1648 "
     "cododd pobl yr ynys gyfan dros y brenin, a oedd yn garcharor ar Ynys Wyth, a phenderfynodd cyngor rhyfel ar ddatganiad i’w "
     "lofnodi gan bob preswylydd o un ar bymtheg i drigain oed, dyddiedig 14 Gorffennaf 1648, a argraffir yn llawn gan Lewis; "
     "gwelwyd byddin Mytton o Lawnt Biwmares yn dod dros Benmaen-mawr; wedi sgarmes ger Cadnant ymgasglodd yn Orsedd Migin y "
     "bore wedi croesi’r culfor a gorymdeithio ar Fiwmares drwy Barc Red Hill, a ffurfio rhengoedd ar y bryn; safodd yr "
     "ynyswyr, dan y Cyrnol Bulkeley yn bencadlywydd a’r Cyrnol Roger Whitely yn uwchfrigadydd, yn y caeau islaw; trechwyd y "
     "Brenhinwyr, gyda rhai wedi’u lladd a phedwar cant wedi’u dal; cymerwyd y dref yn fuan, er i’r eglwys gael ei hamddiffyn "
     "yn ddygn; ildiodd y ddau gyrnol eu hunain i achub y carcharorion; ildiodd y gwarchodlu ar delerau anrhydeddus ar 2 "
     "Hydref, ac ar 9 Hydref cyfnewidiwyd dogfennau i ryddhau ystadau rhag atafaeliad a’u prynu’n ôl am werth dwy flynedd; "
     "credir mai tua £20,000 oedd y cyfan a godwyd ar yr ynys."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp25-52")

CITES["bm-phillips-1"] = _s(
    "Phillips, 1874", "Phillips, 1874",
    "Memoirs of the Civil War in Wales and the Marches, 1642–1649, vol. I",
    "John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
    "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive",
    ("At the start of the war the zeal of Mr Thomas Bulkeley of Baron Hill ‘rendered Beaumaris Castle a tower of strength’; "
     "in November 1643 a company of the soldiers brought over from Ireland landed in Anglesey and were entertained by the "
     "Royalists there, more especially Lord Bulkeley and Archbishop Williams; in 1646 Lord Bulkeley kept a strong force at "
     "Beaumaris and the island was wholly Royalist; Beaumaris had been garrisoned for the king by Lord Bulkeley of Baron Hill "
     "from nearly the beginning of the war, and had been of very great convenience to land troops and ammunition from "
     "Ireland; on 14 June 1646 articles were signed at Beaumaris Castle for Colonel Richard Bulkeley and the gentlemen of the "
     "country, giving up the castle, for no fresh men were coming from Ireland and like all other places it had to change hands, and the inhabitants had the prudence to submit before they were compelled by the sword; Mytton was appointed governor of Beaumaris Castle and the Isle of Anglesey, and £3,000 was ordered to be raised for him from the estates of delinquents in North Wales; in 1648 the "
     "Royalist loyalty of Lord Bulkeley and Lord Byron caused the county to be fined £7,000.",
     "Ar ddechrau’r rhyfel gwnaeth sêl Mr Thomas Bulkeley o Baron Hill ‘Gastell Biwmares yn dŵr cadarn’; ym mis Tachwedd 1643 "
     "glaniodd cwmni o’r milwyr a ddygwyd o Iwerddon ym Môn a chael croeso gan y Brenhinwyr yno, yn enwedig yr Arglwydd "
     "Bulkeley a’r Archesgob Williams; yn 1646 cadwai’r Arglwydd Bulkeley lu cryf ym Miwmares ac roedd yr ynys yn gwbl dros y "
     "Brenin; buasai Biwmares dan warchodlu dros y brenin gan yr Arglwydd Bulkeley o Baron Hill bron o ddechrau’r rhyfel, ac yn "
     "gyfleus iawn i lanio milwyr ac arfau o Iwerddon; ar 14 Mehefin 1646 llofnodwyd erthyglau yng Nghastell Biwmares ar ran y "
     "Cyrnol Richard Bulkeley a boneddigion y wlad, yn ildio’r castell, oherwydd nad oedd gwŷr newydd yn dod o Iwerddon a bu’n rhaid iddo, fel pob lle arall, newid dwylo, a bu’r trigolion yn ddigon call i ymostwng cyn eu gorfodi gan y cleddyf; penodwyd Mytton yn llywodraethwr Castell Biwmares ac "
     "Ynys Môn, a gorchmynnwyd codi £3,000 iddo o ystadau’r Brenhinwyr yng Ngogledd Cymru; yn 1648 achosodd teyrngarwch yr Arglwydd Bulkeley a’r Arglwydd Byron i’r sir gael dirwy o £7,000."),
    url=_ARCH + "memoirsofcivilwa01philiala/memoirsofcivilwa01philiala_djvu.txt")

CITES["bm-phillips-2"] = _s(
    "Phillips, 1874", "Phillips, 1874",
    "Memoirs of the Civil War in Wales and the Marches, vol. II, documents XCIV, CXIV, CXV and CXVII, pp. 312–313, 382–385, 399–401",
    "John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
    "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive",
    ("The articles of 14 June 1646 between Mytton’s commissioners and Lieutenant-Colonel John Robinson, Dr Robert Price and "
     "Major David Lloyd for Colonel Richard Bulkeley and the gentlemen in Beaumaris Castle: all in the castle to have the "
     "benefit of Mytton’s propositions, a gentleman to have a pass to go and plead with Parliament, four months to make their "
     "peace, the gentlemen to take away their own goods, no one to suffer for having opposed the submission, the arrears of "
     "the soldiers to be paid by the county, and the castle to be handed over on the Tuesday morning by eight o’clock; "
     "Mytton’s letter of June 1648, in which the island was in ‘so "
     "distracted (or rather lost) condition’; a letter from Chester of 8 July 1648 saying those in Anglesey would not accept the "
     "indemnity ‘but resolve to keep the Island for the King’, Phillips noting that among those who had revolted was Captain Thomas Simkies or Symkys, whom Mytton had placed as governor of Beaumaris Castle; the declaration of the inhabitants of Anglesey of 14 July 1648, "
     "headed by Richard Bulkeley, eldest son of the first Lord Bulkeley, who held the commission of colonel in the Royalist army, and signed by Owen Holland of Berw, Richard Meyrick of "
     "Bodorgan, William Gryffyth of Garreglwyd, chancellor of Bangor, Hugh Owen of Bodeon, Rowland Bulkeley of Porthamel and Thomas Symkys, ‘once active as a Captain under Mytton’, whom Mytton had placed as governor of Beaumaris Castle, and many more, penned by Michael Evans, Lord Bulkeley’s chaplain, and Robert "
     "Morgan, rector of Llanddyfnan, who had ‘skill enough to draw it in high swelling words’ but, in the view of Mr Williams, schoolmaster at Beaumaris in 1669, in whose papers it was kept, wanted the wary style the times required; Thomas Bulkeley was created Viscount Bulkeley by Charles in 1643; the articles of 2 "
     "October 1648, signed on 9 October, by which Viscount Bulkeley and the inhabitants were to pay £7,000 within fourteen days "
     "to Colonel George Twistleton towards two months’ pay of the soldiers, and Sir Thomas Myddelton, Mytton and the other "
     "commissioners undertook to plead with Parliament that their personal estates be freed from sequestration and that they "
     "might compound for their lands at two years’ value.",
     "Erthyglau 14 Mehefin 1646 rhwng comisiynwyr Mytton a’r Is-gyrnol John Robinson, Dr Robert Price a’r Uwchgapten David "
     "Lloyd dros y Cyrnol Richard Bulkeley a’r boneddigion yng Nghastell Biwmares: pawb yn y castell i gael budd cynigion "
     "Mytton, bonheddwr i gael trwydded i fynd i bledio gerbron y Senedd, pedwar mis i wneud eu heddwch, y boneddigion i fynd "
     "â’u heiddo eu hunain, neb i ddioddef am wrthwynebu’r ildio, ôl-dâl y milwyr i’w dalu gan y sir, a’r castell i’w drosglwyddo "
     "fore Mawrth erbyn wyth o’r gloch; llythyr Mytton ym Mehefin 1648, pan oedd yr "
     "ynys ‘mewn cyflwr mor gythryblus (neu’n hytrach coll)’; llythyr o Gaer ar 8 Gorffennaf 1648 yn dweud na dderbyniai’r rhai "
     "ym Môn yr indemniad ‘ond penderfynu cadw’r Ynys dros y Brenin’, gyda Phillips yn nodi bod y Capten Thomas Simkies neu Symkys, a osodwyd gan Mytton yn llywodraethwr Castell Biwmares, ymhlith y rhai a wrthryfelodd; datganiad trigolion Môn ar 14 Gorffennaf 1648, dan enw "
     "Richard Bulkeley, mab hynaf yr Arglwydd Bulkeley cyntaf, a ddaliai gomisiwn cyrnol yn y fyddin Frenhinol, ac wedi’i lofnodi gan Owen Holland o’r Berw, Richard Meyrick o "
     "Fodorgan, William Gruffudd o Garreglwyd, canghellor Bangor, Hugh Owen o Fodeon, Rowland Bulkeley o Borthamel a Thomas Symkys, ‘a fu unwaith yn gapten dan Mytton’, ac a osodwyd gan Mytton yn llywodraethwr Castell Biwmares, a llawer eraill, a luniwyd gan Michael Evans, caplan yr Arglwydd Bulkeley, a "
     "Robert Morgan, rheithor Llanddyfnan, a oedd â’r ddawn i’w lunio mewn ‘geiriau chwyddedig uchel’ ond heb, ym marn Mr Williams, ysgolfeistr ym Miwmares yn 1669, y cadwyd ef yn ei bapurau, yr arddull ofalus yr oedd yr oes yn ei mynnu; gwnaed Thomas Bulkeley yn Is-iarll Bulkeley gan Siarl yn 1643; erthyglau 2 Hydref "
     "1648, a lofnodwyd ar 9 Hydref, lle’r oedd yr Is-iarll Bulkeley a’r trigolion i dalu £7,000 o fewn pythefnos i’r Cyrnol "
     "George Twistleton tuag at ddeufis o dâl y milwyr, ac ymrwymodd Syr Thomas Myddelton, Mytton a’r comisiynwyr eraill i "
     "bledio gerbron y Senedd i ryddhau eu hystadau personol rhag atafaeliad ac iddynt gael prynu eu tiroedd yn ôl am werth "
     "dwy flynedd."),
    url=_ARCH + "memoirsofcivilwa02philiala/memoirsofcivilwa02philiala_djvu.txt")

CITES["bm-wylie-1"] = _s(
    "Wylie, 1884", "Wylie, 1884",
    "History of England under Henry the Fourth, vol. I, chapters on Wales, 1400–1403",
    "James Hamilton Wylie (London: Longmans, Green, 1884); Internet Archive",
    "James Hamilton Wylie (Llundain: Longmans, Green, 1884); Internet Archive",
    ("When Henry IV entered Wales in the autumn of 1400, the Franciscan friars of Llanfaes in Anglesey favoured the rising; on "
     "the approach of English troops they left their house, which was captured and plundered, and it stayed deserted for some "
     "months, its services given up and its charities stopped; Henry Percy had a grant of the whole island of Anglesey with "
     "the castle of Beaumaris; in October 1403 the castle of Beaumaris was threatened and could only be rescued by strong "
     "supports sent from Chester.",
     "Pan ddaeth Harri IV i Gymru yn hydref 1400, roedd brodyr Ffransisgaidd Llan-faes ym Môn o blaid y gwrthryfel; pan nesaodd "
     "milwyr Lloegr gadawsant eu tŷ, a gipiwyd ac a anrheithiwyd, a bu’n wag am rai misoedd, heb wasanaethau na elusen; cafodd "
     "Henry Percy Ynys Môn gyfan a chastell Biwmares; yn Hydref 1403 roedd castell Biwmares dan fygythiad ac ni ellid ei achub "
     "ond â chymorth cryf o Gaer."),
    url=_ARCH + "historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt")

CITES["bm-wylie-2"] = _s(
    "Wylie, 1894", "Wylie, 1894",
    "History of England under Henry the Fourth, vol. II, on the submissions of 1406",
    "James Hamilton Wylie (London: Longmans, Green, 1894); Internet Archive",
    "James Hamilton Wylie (Llundain: Longmans, Green, 1894); Internet Archive",
    ("The Welsh in Anglesey submitted, and commissioners were appointed to settle their fines; in a document dated at "
     "Beaumaris, 9 November 1406, the names of 2,112 persons in Anglesey are entered, fined sums from 2s up to £8 3s 4d, the "
     "whole yielding £537 7s to the Prince’s treasury at Chester; others who would not submit were declared outlaws, Bishop "
     "Byford and Dean Daron among them.",
     "Ymostyngodd Cymry Môn, a phenodwyd comisiynwyr i bennu eu dirwyon; mewn dogfen a ddyddiwyd ym Miwmares, 9 Tachwedd 1406, "
     "cofnodir enwau 2,112 o bobl Môn, â dirwyon o 2s hyd at £8 3s 4c, y cyfan yn £537 7s i drysorfa’r Tywysog yng Nghaer; "
     "cyhoeddwyd eraill na fynnent ymostwng yn herwyr, yr Esgob Byford a’r Deon Daron yn eu plith."),
    url=_ARCH + "historyofengland02wyliuoft/historyofengland02wyliuoft_djvu.txt")

CITES["bm-bradley"] = _s(
    "Bradley, 1901", "Bradley, 1901",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 127–128, 217–218 and 278–279",
    "A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
    "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive",
    ("Henry IV reached Anglesey in 1400 and drove out the Franciscan friars of Llanfaes near Beaumaris on the plea that they "
     "were friends of Owen, ‘a sound one, for the Franciscans were without doubt the one order of the clergy that favoured "
     "Welsh independence’; many of Glyndŵr’s soldiers, headed by the Tudors, came from Anglesey, and near the close of his wars "
     "2,000 of its people were in arms; the strength of his following from beyond the Menai ‘is significant of the ardour of "
     "national enthusiasm in this old centre of the Princes of Gwynedd’, 2,112 names of Anglesey men being submitted at one "
     "time for pardon; a royal commission was opened at Beaumaris in November 1406 to grant pardons and assess the fines, and "
     "the six commotes of Anglesey paid £537 7s.",
     "Cyrhaeddodd Harri IV Fôn yn 1400 a gyrru brodyr Ffransisgaidd Llan-faes ger Biwmares allan ar yr esgus eu bod yn "
     "gyfeillion i Owain, esgus ‘cadarn, oherwydd y Ffransisgiaid yn ddiau oedd yr unig urdd o’r glerigaeth a gefnogai "
     "annibyniaeth Cymru’; daeth llawer o filwyr Glyndŵr, dan arweiniad y Tuduriaid, o Fôn, a thua diwedd ei ryfeloedd roedd "
     "2,000 o’i phobl dan arfau; mae nerth ei ddilynwyr o’r tu draw i’r Fenai ‘yn arwydd o angerdd y brwdfrydedd cenedlaethol "
     "yn hen gartref Tywysogion Gwynedd’, gydag enwau 2,112 o wŷr Môn yn cael eu cyflwyno ar un tro am bardwn; agorwyd comisiwn "
     "brenhinol ym Miwmares ym mis Tachwedd 1406 i roi pardynau a phennu’r dirwyon, a thalodd chwe chwmwd Môn £537 7s."),
    url=_ARCH + "owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")


# ---------------------------------------------------------------- the main page
LONG["beaumaris"] = dict(
    en=[
        "Castell Biwmares stands at the water’s edge on Môn, where the Menai Strait opens into the bay below the mountains of Eryri. It was the last of Edward I’s great castles in Wales and, though it was never finished, Cadw calls this fortress of near-perfect symmetry ‘perhaps the supreme achievement of the greatest military architect of the age’.[[cite:lp-beaumaris-coflein,g05-cadw-beaumaris-visit]]",
        "Yet the story of this shore begins long before the castle. A mile away stood Llanfaes, the royal township and port of the princes of Gwynedd, where Siwan, the Lady of Wales, was laid to rest. This page follows the place from the princes’ port to Edward’s castle, from the Welsh who rose under Madog ap Llywelyn and Owain Glyndŵr to the islanders who stood for the King in 1648, and on to the town, the court and the gaol that grew up beside the walls.[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "|| Llanfaes | Royal township and port of the princes of Gwynedd[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "|| Siwan buried at Llanfaes | 1237[[cite:bm-brut]]",
        "|| Castle begun | 1295, after the rising of Madog ap Llywelyn[[cite:lp-beaumaris-coflein,bm-morris-1295]]",
        "|| Work stopped | About 1330, still unfinished[[cite:g05-cadw-beaumaris]]",
        "|| Held by Owain Glyndŵr’s men | 1403 to 1405[[cite:lp-beaumaris-coflein]]",
        "|| The fight at Red Hill | 1648[[cite:bm-lewis-anglesey]]",
        "|| World Heritage Site | Since 1986[[cite:mc-castles-unesco,g16-coflein-conwy,lp-beaumaris-coflein]]",
        "## Porth Wgyr and the princes’ shore",
        "Samuel Lewis, writing in 1833, gives the old name of the place as Porth Wgyr, and counts it among the three chief ports of the Isle of Britain long before Edward came. He tells of a hard battle fought near here in 818, when Egbert, king of the West Saxons, crossed into Môn, and of how Merfyn Frych, king of Gwynedd, harried the invaders until, beaten by him and by a hard winter, they left the island and went home.[[cite:bm-lewis-beaumaris,bm-pennant-llanfaes]]",
        "The heart of the Welsh shore was Llanfaes. It was the maerdref, the prince’s own township, of the commote of Dindaethwy, and its ferry was the northernmost crossing of the Menai, the road from Môn to the coast of Gwynedd between Aber and the Conwy.[[cite:g05-gat-llanfaes]] J. E. Lloyd counted it among the royal homes of the princes, with Caernarfon, Rhosyr and Cemais, and in 1254 its church of St Catherine was the richest in its deanery.[[cite:bm-lloyd-llanfaes]]",
        "Llanfaes grew under the care of Llywelyn Fawr, close to his llys, and by the 1280s it was a busy port that traded with towns in Britain and across the sea on the Continent.[[cite:g23-cadw-more-beaumaris]] Four miles away over the Lafan Sands lay Aber, the prince’s court on the mainland, so that Llanfaes and Aber were the two ends of one royal road across the water.[[cite:g05-gat-llanfaes,bm-pennant-castle]]",
        "## Siwan and the friars of Llanfaes",
        "In February 1237 Siwan, daughter of King John and wife of Llywelyn Fawr, died at the court of Aber. Brut y Tywysogion records that she was buried in a new burial ground on the shore, consecrated by the bishop of St Asaph, and that in her honour Llywelyn built there a house for the barefooted friars, which was called Llanfaes in Môn.[[cite:bm-brut,g05-dwb-joan]]",
        "Her body was carried over the Lafan Sands and ferried to the Anglesey shore. J. E. Lloyd notes that the Franciscans whom Llywelyn settled there had been in these islands only some thirteen years: the prince was quick to welcome the newest movement in the Church, in religion as in politics.[[cite:bm-lloyd-joan]]",
        "Llanfaes became a resting place of the royal house. In June 1282, in the middle of the last war, Eleanor de Montfort, wife of Llywelyn ap Gruffudd, the last prince, died in childbirth and was buried in the chapter house of the friars at Llanfaes.[[cite:bm-brut,bm-lloyd-llanfaes]] For three hundred years the friary was the burial place of many of the great of Gwynedd.[[cite:g05-gat-llanfaes]]",
        "Siwan’s own life, as peacemaker between Gwynedd and the English crown for thirty years, is told on her page.",
        "-> person-siwan.html | Siwan, Lady of Wales",
        "## Edward comes to Llanfaes",
        "After Llywelyn ap Gruffudd fell in December 1282, Edward I began his great castles at Conwy, Caernarfon and Harlech. Môn was left without one. Then, in the autumn of 1294, the Welsh rose all at once under Madog ap Llywelyn of the house of Gwynedd, and at Caernarfon they swept away the king’s new works.[[cite:g19-morris-1294,ca-morris]]",
        "Edward came north himself, and in January 1295 the Welsh shut him up in his own castle at Conwy. In the spring his army moved west. On 15 April it crossed into Môn and fixed its headquarters at Llanfaes, and the king at once ordered a castle to be built, with William de Felton as its constable and a small squadron of ships under Henry de Lathom to patrol the strait.[[cite:cw-morris-1295,bm-morris-1295]]",
        "Thomas Pennant, the great traveller of Wales, put the king’s reasoning in one sentence: after founding Caernarfon and Conwy, Edward ‘discovered that it was necessary to put another curb on my headstrong countrymen’. The castle’s guide of 1961 adds that the site was chosen to command the rich corn lands of Môn and to guard the Menai where soldiers could take ship for the mainland.[[cite:bm-pennant-castle,bm-guide]]",
        "The place he chose was a low marsh by the shore, near the little chapel of St Meugan. The Normans called it beau mareys, the beautiful marsh, and the name stayed as Beaumaris, Biwmares in Welsh.[[cite:bm-pennant-castle,g05-cadw-beaumaris-visit,bm-lewis-beaumaris]]",
        "## The end of Llanfaes",
        "Llanfaes stood only a mile away. Edward wanted its trade for his new borough, and from 1295 his troops pulled the old Welsh port down. Many of its people were moved, against their will, across the island to Rhosyr, another royal township of the princes, where a new town, Newborough, was made for them.[[cite:g23-cadw-more-beaumaris,g05-gat-llanfaes,g16-coflein-newborough]]",
        "The ground under the castle itself was private land. Pennant records that its owners were paid in full with lands elsewhere, free of rent or service, and names Einion ap Maredudd, Gruffudd ab Ieuan and Einion ap Tegerin. Henllys, near the town, the home of the descendants of Gwerydd ap Rhys Goch, one of the Fifteen Tribes of Gwynedd, was given to the new borough, and the family were moved to Bodelwyddan in Flintshire.[[cite:bm-pennant-castle]]",
        "So a Welsh township that had grown up beside the courts of the princes was cleared to make room for a castle. The story of the move, and of the new town at Newborough, has its own page.[[cite:g05-gat-llanfaes]]",
        "-> event-from-llanfaes-to-newborough.html | From Llanfaes to Newborough, 1295–1303",
        "## Master James’s great work",
        "The castle was the work of Master James of St George, master of the king’s works in Wales, who had already raised Harlech, Conwy and Caernarfon, and before that had designed the palace fortress of Saint-Georges-d’Espéranche for Philip of Savoy.[[cite:g05-cadw-beaumaris]] UNESCO calls him ‘the greatest military engineer of his time’.[[cite:mc-castles-unesco]]",
        "-> person-james-of-st-george.html | Master James of St George",
        "Building began at great speed, and a report from the first winter survives. On 26 February 1296 Master James and Walter of Winchester wrote to the Treasurer and Barons of the Exchequer that the work had cost £250 every week.[[cite:g75-morris-beaumaris,cw-morris-1295]]",
        "> Four hundred masons are at work, some cutting and others laying the stones, a thousand less skilled workmen making mortar and lime, two hundred carters, and thirty smiths and carpenters; 160 carts and wagons are in use, and thirty boats bringing up the stone. | Master James of St George and Walter of Winchester, February 1296, in J. E. Morris’s words[[cite:g75-morris-beaumaris]]",
        "The walls stood twenty to twenty-eight feet high, ten towers of the outer ring and four of the inner had been begun, and four great gates were hung and locked every night. A ship of forty tons, fully laden, would be able to sail at high tide right up to the biggest gate. The builders’ debts were already over £500, and in a postscript they begged for money, for however much had been done, it would be worth little if more were not done.[[cite:g75-morris-beaumaris,bm-morris-1295]]",
        "They also warned the Treasurer that Wales might seem to be at peace, but ‘Galeys sont Galeys’, the Welsh are the Welsh, and an English officer had to know them well and be on his guard. It is a tribute of a kind: two years after Madog’s rising, the men building this great castle still feared the people around it.[[cite:cw-morris-1295]]",
        "Stone came by boat from Penmon, grit and limestone, dark grey but so varied from block to block that the walls look like chequerwork.[[cite:bm-guide]] By 1298, J. E. Morris found, £7,041 had been spent on the works, besides the cost of the garrison.[[cite:bm-morris-1295]]",
        "Then the money ran short. Edward’s wars in Scotland drew it away, work had petered out by the 1320s, and it stopped about 1330 with the plan unfinished.[[cite:g05-cadw-beaumaris-visit,g05-cadw-beaumaris]] The hall meant for the inner ward, the inner half of the south gatehouse and the upper storeys of the towers were never built. Some work was done between about 1306 and 1313, when the moat was deepened and the north gatehouse raised, but by the middle of the fourteenth century eight great towers had no lead on their roofs and nearly all the timber had rotted.[[cite:bm-guide]]",
        "## Walls within walls",
        "Even unfinished, Beaumaris is the most perfectly planned of Edward’s castles. Its site was flat and empty, so Master James could lay it out as he wished, with four rings of defence: the moat, the outer curtain, the outer ward and the inner curtain.[[cite:g05-cadw-beaumaris,bm-guide]]",
        "The inner ward is a square court with a round tower at each corner, a D-shaped tower in the middle of the east and west sides, and a great twin-towered gatehouse in the middle of the north and south sides. Gatehouses built on purpose to be equally strong are rare. Around it runs an eight-sided outer wall with a dozen smaller towers and some 300 arrow loops, and all of it stood within a moat filled by the tide.[[cite:lp-beaumaris-coflein,bm-guide,g05-cadw-beaumaris-visit]]",
        "The inner wall is higher than the outer, so that defenders on both could shoot at the same time, and an enemy who broke into the outer ward was still under fire from the inner. The outer gates are set out of line with the gatehouses behind them, so that an attacker had to turn sharply in a narrow space under the walls before he could reach the main gate.[[cite:bm-guide]]",
        "The way in from the sea was the Gate next the Sea. Beside it is the castle’s own dock, where ships could bring supplies in a siege, guarded by a stone arm called Gunners’ Walk. Pennant was told that iron rings for mooring boats were still to be seen on the walls within his century, and a ring survives on the buttress of Gunners’ Walk, which also held the castle mill.[[cite:bm-pennant-castle,bm-guide]]",
        "Inside, the north gatehouse holds the remains of a great hall with five huge windows looking into the court. A second hall was meant to stand against the east wall; its two vast fireplaces were built, but no fire was ever lit in them. In the Chapel Tower is a small vaulted chapel with lancet windows and arcading on its walls, and little rooms beside it from which people could follow the services unseen.[[cite:bm-guide,bm-pennant-castle]]",
        "The inner walls are about 43 feet high and nearly 16 feet thick, and passages run inside them round much of the inner ward, as they do at Caernarfon. The old names of two corner towers survive: Rustycoker, whose basement may have been a prison, and Pilardesbathe.[[cite:bm-guide]]",
        "## The borough by the castle",
        "Beside the castle Edward laid out a walled town, and in 1296 it had its first royal charter. The burgesses were given two bailiffs chosen every Michaelmas, a free prison, a guild merchant, and freedom from toll and custom throughout the king’s lands, and the estates of four landowners moved by the king were handed to the borough.[[cite:g23-cadw-more-beaumaris,bm-lewis-beaumaris]]",
        "By 1305 there were 132 burgages, the largest borough in north Wales, and Beaumaris stayed the chief town of Môn for most of its history. The constable of the castle was nearly always captain, or mayor, of the town as well.[[cite:g23-cadw-more-beaumaris,lp-beaumaris-coflein,bm-pennant-castle]]",
        "The first governor was a Gascon knight, Sir William Pickmore. The constable had £40 a year, the captain of the town £12 3s 4d and the porter of the gate £9 2s 6d, and twenty-four soldiers kept castle and town at fourpence a day each.[[cite:bm-pennant-castle]]",
        "Under Richard II the castle was given for life to Gronw ap Tudur, of the Tudors of Penmynydd, the Welsh family who would one day come to the throne.[[cite:bm-lewis-beaumaris]]",
        "## Owain Glyndŵr’s men on Môn",
        "When Owain Glyndŵr rose in 1400, Môn answered him. Henry IV, marching into Wales that autumn, found that the Franciscans of Llanfaes favoured the rising; his soldiers plundered their friary, and it lay empty for months, its services stopped.[[cite:bm-wylie-1]] A. G. Bradley, who wrote the history of Owain’s war, judged that the friars were his friends indeed, for the Franciscans were the one order of the clergy that favoured Welsh independence.[[cite:bm-bradley]]",
        "The castle had been granted with the whole island to Henry Percy, Hotspur, who later took the side of the Welsh against the king. In October 1403 Beaumaris was in danger and could be saved only by men sent from Chester.[[cite:bm-wylie-1,bm-guide]]",
        "Then the Welsh took it. Coflein records that in 1403 the men of Owain Glyndŵr captured Beaumaris and held it for two years, and the Owain Glyndŵr Society’s timeline gives September 1404 for its capture by a Welsh force, the summer Owain held his first parliament at Machynlleth.[[cite:lp-beaumaris-coflein,k5-ogs-1404]] Edward’s last and most perfect castle was in Welsh hands.",
        "Bradley saw in the men of Môn the ardour of the old heartland of the princes. Many of Owain’s soldiers, led by the Tudors of Penmynydd, came from the island, and near the end of the war two thousand of its people were in arms.[[cite:bm-bradley]] When the island made its peace, a commission sat at Beaumaris in November 1406 and entered the names of 2,112 people of Môn, who together paid £537 7s in fines for their pardons.[[cite:bm-wylie-2,bm-bradley]]",
        "Henry V later settled eight friars at Llanfaes once more, but ordered that only two of them should be Welsh.[[cite:bm-pennant-llanfaes]]",
        "## Quiet centuries",
        "After Owain’s war the castle saw little fighting. Under Henry VI the garrison and the people of the district came to blows in a bloody fray in which Dafydd ab Ieuan ap Hywel of Llwydiarth and many others were killed, and the complaints against the soldiers grew so loud that under Henry VII the garrison was withdrawn, leaving only the constable.[[cite:bm-pennant-castle,bm-lewis-beaumaris]]",
        "The chronicler John Stow passed his judgement in 1580: ‘a strong Fotresse if it had bin manned and victualled’.[[cite:bm-guide]] The friary at Llanfaes was closed in 1538, and the next year Thomas Bulkeley, who leased its lands, had its buildings pulled down and boatloads of its stone carried away, probably to build in Beaumaris.[[cite:g05-gat-llanfaes]]",
        "The Bulkeleys of Baron Hill became the great family of the town and of the castle.[[cite:bm-guide]] Beaumaris first sent a member to Parliament under Edward VI, when the right passed to it from Newborough.[[cite:bm-pennant-castle,bm-pennant-newborough]]",
        "In 1593 the Welsh priest William Davies, ‘Syr William, seren ei wlad’, was held in a dark dungeon at Beaumaris. He would not name those who had sheltered him and refused every plan for his escape, and on 27 July he died for his faith here, the first to suffer at Beaumaris for the Catholic faith. A chapel was built to his memory in the town in 1909.[[cite:g75-dwb-wdavies]]",
        "## For the King, 1642–1648",
        "In the Civil War Môn stood for Charles I. In 1642 Thomas Cheadle, deputy to the constable, the Earl of Dorset, put men and ammunition into the castle, and from 1643 Thomas Bulkeley, soon Lord Bulkeley, held it, with his son Colonel Richard Bulkeley and the gentlemen of the island.[[cite:bm-pennant-castle,bm-lewis-beaumaris]] John Roland Phillips, the historian of the war in Wales, wrote that Bulkeley’s zeal made Beaumaris ‘a tower of strength’.[[cite:bm-phillips-1]]",
        "The castle was given up on honourable terms to General Mytton in June 1646, but in 1648 the people of Anglesey rose again for the King. At Red Hill above the town they met Mytton’s army, and the town’s own company drove back the first attack before numbers told.[[cite:bm-lewis-beaumaris,bm-lewis-anglesey]] The story of that last stand is told in full on its own page.",
        "-> battle-red-hill-beaumaris.html | The fight at Red Hill, 1648",
        "At the Restoration the keeping of the castle went back to the Bulkeleys, and their descendants were its constables until the death of the last Viscount Bulkeley in 1822.[[cite:bm-lewis-beaumaris]]",
        "## Church, court and gaol",
        "The town grew up at the castle’s feet. Its parish church of St Mary and St Nicholas was built about 1330, and in its porch lies the stone coffin of Siwan, brought from the friary of Llanfaes and rescued to Baron Hill in 1808. Its choir stalls, with nineteen carved misericords, probably came from Llanfaes too.[[cite:g23-cadw-beaumaris-church]]",
        "Facing the castle stands the courthouse, built in 1614, as a tablet in its gable still says. The assizes for Anglesey sat here, it served as the County Hall as well, and it stayed an assize court until 1971; it is now a museum.[[cite:g26-cadw-beaumaris-court,bm-lewis-beaumaris]]",
        "In 1828 a new borough gaol and county house of correction was built, with twenty-three wards, six day rooms and six airing yards. Samuel Lewis noted in 1833 that it was seldom full, for no more than four or five prisoners a year were tried at the county’s assizes and sessions.[[cite:bm-lewis-beaumaris]]",
        "Much of the town wall still stood in Lewis’s day, but a long stretch on the sea side was taken down in 1831 to build a new hotel. Lord Bulkeley had already made the road from the Menai ferry through the woods of Baron Hill in 1805, and Beaumaris had become one of the most fashionable bathing places in North Wales.[[cite:bm-lewis-beaumaris,t3a-lewis-beaumaris]] The town has a page of its own.",
        "-> town-beaumaris.html | The town of Beaumaris",
        "-> place-hendrefor-and-the-stones-of-cwm-cadnant.html | Hendrefor and the standing stones of Cwm Cadnant",
        "## Painters, poets and the eisteddfod",
        "As the castle fell quiet, its ruin drew artists and antiquaries. Francis Grose noted in 1786 that julyflowers grew all over the building and nowhere else on the island.[[cite:bm-guide]] The great painter J. M. W. Turner drew its gatehouse in 1799.[[cite:g75-tate-beaumaris]]",
        "In August 1832 a royal eisteddfod, a congress of bards, met in the inner court under the patronage of Sir Richard Bulkeley. The gentry of the neighbouring counties came, and so did Princess Victoria and the Duchess of Kent, who were staying nearby that summer.[[cite:g75-lewis-beaumaris-1832]] The court that Edward had built to hold Wales down rang with Welsh poetry.",
        "## A World Heritage Site",
        "The Bulkeleys kept the castle for centuries, until in 1925 Sir Richard Williams-Bulkeley placed it in the care of the Commissioners of Works.[[cite:bm-guide,lp-beaumaris-coflein]] It is now looked after by Cadw, and since 1986 it has been part of the World Heritage Site of the Castles and Town Walls of King Edward in Gwynedd, which UNESCO counts among the finest military buildings of their age in Europe.[[cite:g05-cadw-beaumaris-visit,mc-castles-unesco,g16-coflein-conwy]] In 2026 the site marked forty years on the World Heritage list, one of the first seven in Britain.[[cite:dz-whs40]] For the Cymry, these walls stand too as a witness to Gwynedd’s long fight: it took the mightiest castles of their age to hold the land of the princes.",
        "## Visiting",
        "The way in is still the Gate next the Sea, past the dock where the supply ships once tied up. The walk round the outer wall is about 400 yards long, some 27 feet up, and passes a dozen towers; from the wall walk of the inner ward the whole plan lies below like a drawing, with the mountains of Eryri across the water.[[cite:bm-guide]]",
        "Walk on to the church to see Siwan’s coffin in the porch, cross to the courthouse and the old gaol, and look along the shore towards Llanfaes, where the port of the princes stood. In one short walk you pass from the royal shore of Gwynedd to Edward’s last castle, and back to the Lady of Wales.",
        "## More on Beaumaris",
        "-> person-siwan.html | Siwan, Lady of Wales, buried at Llanfaes",
        "-> event-from-llanfaes-to-newborough.html | From Llanfaes to Newborough, 1295–1303",
        "-> battle-red-hill-beaumaris.html | The fight at Red Hill, 1648",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn and the rising of 1294",
        "-> person-james-of-st-george.html | Master James of St George, the builder",
    ],
    cy=[
        "Saif Castell Biwmares ar fin y dŵr ym Môn, lle mae Afon Menai yn agor i’r bae dan fynyddoedd Eryri. Hwn oedd yr olaf o gestyll mawr Edward I yng Nghymru ac, er na chafodd ei orffen erioed, geilw Cadw y gaer hon o gymesuredd bron yn berffaith ‘efallai’n gamp fwyaf pensaer milwrol mwyaf yr oes’.[[cite:lp-beaumaris-coflein,g05-cadw-beaumaris-visit]]",
        "Eto mae hanes y lan hon yn dechrau ymhell cyn y castell. Filltir i ffwrdd safai Llan-faes, maerdref a phorthladd tywysogion Gwynedd, lle rhoddwyd Siwan, Arglwyddes Cymru, i orffwys. Mae’r dudalen hon yn dilyn y lle o borthladd y tywysogion i gastell Edward, o’r Cymry a gododd dan Fadog ap Llywelyn ac Owain Glyndŵr i’r ynyswyr a safodd dros y Brenin yn 1648, ac ymlaen i’r dref, y llys a’r carchar a dyfodd wrth ymyl y muriau.[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "|| Llan-faes | Maerdref a phorthladd tywysogion Gwynedd[[cite:g05-gat-llanfaes,g23-cadw-more-beaumaris]]",
        "|| Claddu Siwan yn Llan-faes | 1237[[cite:bm-brut]]",
        "|| Dechrau’r castell | 1295, wedi gwrthryfel Madog ap Llywelyn[[cite:lp-beaumaris-coflein,bm-morris-1295]]",
        "|| Peidio â’r gwaith | Tua 1330, heb ei orffen[[cite:g05-cadw-beaumaris]]",
        "|| Yn nwylo gwŷr Owain Glyndŵr | 1403 hyd 1405[[cite:lp-beaumaris-coflein]]",
        "|| Yr ymladd ar Red Hill | 1648[[cite:bm-lewis-anglesey]]",
        "|| Safle Treftadaeth y Byd | Ers 1986[[cite:mc-castles-unesco,g16-coflein-conwy,lp-beaumaris-coflein]]",
        "## Porth Wgyr a glan y tywysogion",
        "Mae Samuel Lewis, yn ysgrifennu yn 1833, yn rhoi Porth Wgyr yn hen enw ar y lle, ac yn ei gyfrif yn un o dri phrif borthladd Ynys Prydain ymhell cyn dyfodiad Edward. Mae’n sôn am frwydr galed gerllaw yn 818, pan groesodd Egbert, brenin Wessex, i Fôn, ac fel y bu Merfyn Frych, brenin Gwynedd, yn poeni’r goresgynwyr nes iddynt, wedi’u curo ganddo a chan aeaf caled, adael yr ynys a mynd adref.[[cite:bm-lewis-beaumaris,bm-pennant-llanfaes]]",
        "Calon y lan Gymreig oedd Llan-faes. Hi oedd maerdref cwmwd Dindaethwy, tref y tywysog ei hun, a’i fferi hi oedd y groesfan fwyaf gogleddol dros y Fenai, y ffordd o Fôn i arfordir Gwynedd rhwng Aber ac afon Conwy.[[cite:g05-gat-llanfaes]] Cyfrifai J. E. Lloyd hi ymhlith cartrefi brenhinol y tywysogion, gyda Chaernarfon, Rhosyr a Chemais, ac yn 1254 ei heglwys, Santes Catrin, oedd y gyfoethocaf yn ei deoniaeth.[[cite:bm-lloyd-llanfaes]]",
        "Tyfodd Llan-faes dan nawdd Llywelyn Fawr, yn ymyl ei lys, ac erbyn yr 1280au roedd yn borthladd prysur yn masnachu â threfi ym Mhrydain a thros y môr ar y Cyfandir.[[cite:g23-cadw-more-beaumaris]] Bedair milltir i ffwrdd dros Draeth Lafan roedd Aber, llys y tywysog ar y tir mawr, fel mai Llan-faes ac Aber oedd dau ben un ffordd frenhinol dros y dŵr.[[cite:g05-gat-llanfaes,bm-pennant-castle]]",
        "## Siwan a brodyr Llan-faes",
        "Ym mis Chwefror 1237 bu farw Siwan, merch y Brenin John a gwraig Llywelyn Fawr, yn llys Aber. Cofnoda Brut y Tywysogion iddi gael ei chladdu mewn mynwent newydd ar lan y traeth, a gysegrwyd gan esgob Llanelwy, ac i Lywelyn, er anrhydedd iddi, adeiladu yno dŷ i’r brodyr troednoeth a elwid Llan-faes ym Môn.[[cite:bm-brut,g05-dwb-joan]]",
        "Cariwyd ei chorff dros Draeth Lafan a’i gludo mewn cwch i lan Môn. Noda J. E. Lloyd mai dim ond rhyw dair blynedd ar ddeg y buasai’r Ffransisgiaid a sefydlodd Llywelyn yno yn yr ynysoedd hyn: roedd y tywysog yn barod i groesawu’r mudiad diweddaraf yn yr Eglwys, mewn crefydd fel mewn gwleidyddiaeth.[[cite:bm-lloyd-joan]]",
        "Daeth Llan-faes yn orffwysfa i’r tŷ brenhinol. Ym Mehefin 1282, ynghanol y rhyfel olaf, bu farw Elinor de Montfort, gwraig Llywelyn ap Gruffudd, y tywysog olaf, wrth esgor, a’i chladdu yng nghabidyldy’r brodyr yn Llan-faes.[[cite:bm-brut,bm-lloyd-llanfaes]] Am dri chan mlynedd bu’r brodordy’n fan claddu i lawer o fawrion Gwynedd.[[cite:g05-gat-llanfaes]]",
        "Mae hanes bywyd Siwan ei hun, a fu’n heddychwraig rhwng Gwynedd a choron Lloegr am ddeng mlynedd ar hugain, ar ei thudalen hi.",
        "-> person-siwan.html | Siwan, Arglwyddes Cymru",
        "## Edward yn dod i Lan-faes",
        "Wedi i Lywelyn ap Gruffudd syrthio ym mis Rhagfyr 1282, dechreuodd Edward I ei gestyll mawr yng Nghonwy, Caernarfon a Harlech. Ni chafodd Môn gastell. Yna, yn hydref 1294, cododd y Cymry i gyd ar unwaith dan Fadog ap Llywelyn o dŷ Gwynedd, ac yng Nghaernarfon ysgubasant waith newydd y brenin ymaith.[[cite:g19-morris-1294,ca-morris]]",
        "Daeth Edward i’r gogledd ei hun, ac ym mis Ionawr 1295 caeodd y Cymry ef yn ei gastell ei hun yng Nghonwy. Yn y gwanwyn symudodd ei fyddin tua’r gorllewin. Ar 15 Ebrill croesodd i Fôn a gosod ei phencadlys yn Llan-faes, a gorchmynnodd y brenin ar unwaith godi castell, gyda William de Felton yn gwnstabl a mintai fechan o longau dan Henry de Lathom i wylio’r culfor.[[cite:cw-morris-1295,bm-morris-1295]]",
        "Rhoddodd Thomas Pennant, teithiwr mawr Cymru, resymeg y brenin mewn un frawddeg: wedi sefydlu Caernarfon a Chonwy, ‘gwelodd fod angen ffrwyn arall ar fy nghydwladwyr penstiff’. Ychwanega arweinlyfr y castell yn 1961 i’r safle gael ei ddewis i reoli tiroedd ŷd cyfoethog Môn ac i warchod y Fenai lle gallai milwyr fynd ar longau i’r tir mawr.[[cite:bm-pennant-castle,bm-guide]]",
        "Y lle a ddewisodd oedd cors isel ar lan y môr, ger capel bach Sant Meugan. Beau mareys, y gors hardd, oedd enw’r Normaniaid arni, ac arhosodd yr enw yn Beaumaris, Biwmares yn Gymraeg.[[cite:bm-pennant-castle,g05-cadw-beaumaris-visit,bm-lewis-beaumaris]]",
        "## Diwedd Llan-faes",
        "Dim ond milltir i ffwrdd y safai Llan-faes. Mynnai Edward ei masnach i’w fwrdeistref newydd, ac o 1295 tynnodd ei filwyr yr hen borthladd Cymreig i lawr. Symudwyd llawer o’i phobl, o’u hanfodd, ar draws yr ynys i Rosyr, maerdref frenhinol arall y tywysogion, lle gwnaed tref newydd iddynt, Niwbwrch.[[cite:g23-cadw-more-beaumaris,g05-gat-llanfaes,g16-coflein-newborough]]",
        "Tir preifat oedd y ddaear dan y castell ei hun. Cofnoda Pennant i’w berchnogion gael tâl llawn mewn tir mewn mannau eraill, yn rhydd o rent a gwasanaeth, ac enwa Einion ap Maredudd, Gruffudd ab Ieuan ac Einion ap Tegerin. Rhoddwyd Henllys, ger y dref, cartref disgynyddion Gwerydd ap Rhys Goch, un o Bymtheg Llwyth Gwynedd, i’r fwrdeistref newydd, a symudwyd y teulu i Fodelwyddan yn sir y Fflint.[[cite:bm-pennant-castle]]",
        "Felly cliriwyd maerdref Gymreig a dyfasai wrth ymyl llysoedd y tywysogion i wneud lle i gastell. Mae gan hanes y symud, a’r dref newydd yn Niwbwrch, ei dudalen ei hun.[[cite:g05-gat-llanfaes]]",
        "-> event-from-llanfaes-to-newborough.html | O Lan-faes i Niwbwrch, 1295–1303",
        "## Gwaith mawr Meistr James",
        "Gwaith Meistr James o St George oedd y castell, meistr gweithfeydd y brenin yng Nghymru, a oedd eisoes wedi codi Harlech, Conwy a Chaernarfon, a chyn hynny wedi cynllunio palas-gaer Saint-Georges-d’Espéranche i Philip o Safwy.[[cite:g05-cadw-beaumaris]] Geilw UNESCO ef yn ‘beiriannydd milwrol mwyaf ei gyfnod’.[[cite:mc-castles-unesco]]",
        "-> person-james-of-st-george.html | Meistr James o St George",
        "Dechreuwyd codi ar frys mawr, ac mae adroddiad o’r gaeaf cyntaf wedi goroesi. Ar 26 Chwefror 1296 ysgrifennodd Meistr James a Walter o Winchester at Drysorydd a Barwniaid y Trysorlys fod y gwaith wedi costio £250 bob wythnos.[[cite:g75-morris-beaumaris,cw-morris-1295]]",
        "> Mae pedwar cant o seiri maen wrth eu gwaith, rhai’n naddu ac eraill yn gosod y cerrig, mil o weithwyr llai medrus yn gwneud morter a chalch, dau gant o gertwyr, a deg ar hugain o ofaint a seiri; mae 160 o droliau a wageni ar waith, a deg ar hugain o gychod yn cludo’r cerrig. | Meistr James o St George a Walter o Winchester, Chwefror 1296, yng ngeiriau J. E. Morris[[cite:g75-morris-beaumaris]]",
        "Roedd y muriau rhwng ugain ac wyth troedfedd ar hugain o uchder, roedd deg o dyrau’r cylch allanol a phedwar o’r cylch mewnol wedi’u dechrau, ac roedd pedwar porth mawr wedi’u crogi a’u cloi bob nos. Gallai llong ddeugain tunnell, â llwyth llawn, hwylio ar benllanw hyd at y porth mwyaf. Roedd dyledion yr adeiladwyr eisoes dros £500, ac mewn ôl-nodyn ymbiliasant am arian, oherwydd pa faint bynnag a wnaed, ychydig fyddai ei werth os na wneid rhagor.[[cite:g75-morris-beaumaris,bm-morris-1295]]",
        "Rhybuddiasant y Trysorydd hefyd y gallai Cymru ymddangos yn dawel, ond ‘Galeys sont Galeys’, Cymry yw’r Cymry, a bod rhaid i swyddog o Sais eu hadnabod yn dda a bod ar ei wyliadwriaeth. Mae’n deyrnged o fath: ddwy flynedd wedi gwrthryfel Madog, roedd y gwŷr a gododd y castell mawr hwn yn dal i ofni’r bobl o’i gwmpas.[[cite:cw-morris-1295]]",
        "Daeth y cerrig mewn cychod o Benmon, grut a chalchfaen, yn llwyd tywyll ond mor amrywiol o garreg i garreg nes bod y muriau’n edrych fel bwrdd gwyddbwyll.[[cite:bm-guide]] Erbyn 1298, yn ôl J. E. Morris, roedd £7,041 wedi’i wario ar y gwaith, heblaw cost y gwarchodlu.[[cite:bm-morris-1295]]",
        "Yna aeth yr arian yn brin. Tynnodd rhyfeloedd Edward yn yr Alban ef ymaith, roedd y gwaith wedi dirwyn i ben erbyn yr 1320au, a pheidiodd tua 1330 a’r cynllun heb ei orffen.[[cite:g05-cadw-beaumaris-visit,g05-cadw-beaumaris]] Ni chodwyd y neuadd a fwriadwyd i’r ward fewnol, hanner mewnol y porthdy deheuol na lloriau uchaf y tyrau. Gwnaed peth gwaith rhwng tua 1306 a 1313, pan ddyfnhawyd y ffos a chodi’r porthdy gogleddol, ond erbyn canol y bedwaredd ganrif ar ddeg roedd wyth tŵr mawr heb blwm ar eu toeau a bron y cyfan o’r coed wedi pydru.[[cite:bm-guide]]",
        "## Muriau o fewn muriau",
        "Hyd yn oed heb ei orffen, Biwmares yw’r mwyaf perffaith ei gynllun o gestyll Edward. Roedd ei safle’n wastad ac yn wag, felly gallai Meistr James ei osod allan fel y mynnai, gyda phedwar cylch o amddiffynfeydd: y ffos, y llenfur allanol, y ward allanol a’r llenfur mewnol.[[cite:g05-cadw-beaumaris,bm-guide]]",
        "Cwrt sgwâr yw’r ward fewnol, gyda thŵr crwn ar bob cornel, tŵr siâp D ar ganol yr ochrau dwyreiniol a gorllewinol, a phorthdy mawr â dau dŵr ar ganol yr ochrau gogleddol a deheuol. Prin yw porthdai a godwyd yn fwriadol i fod yr un mor gryf â’i gilydd. O’i gwmpas mae mur allanol wythochrog â dwsin o dyrau llai a rhyw 300 o holltau saethu, a’r cyfan yn sefyll o fewn ffos a lenwid gan y llanw.[[cite:lp-beaumaris-coflein,bm-guide,g05-cadw-beaumaris-visit]]",
        "Mae’r mur mewnol yn uwch na’r un allanol, fel y gallai amddiffynwyr ar y ddau saethu ar yr un pryd, ac roedd gelyn a dorrai i mewn i’r ward allanol yn dal dan saethau’r ward fewnol. Nid yw’r pyrth allanol yn unol â’r porthdai y tu ôl iddynt, fel bod rhaid i ymosodwr droi’n siarp mewn lle cyfyng dan y muriau cyn cyrraedd y prif borth.[[cite:bm-guide]]",
        "Y fynedfa o’r môr oedd y Porth ger y Môr. Wrth ei ymyl mae doc y castell ei hun, lle gallai llongau ddod â chyflenwadau adeg gwarchae, wedi’i warchod gan fraich o gerrig o’r enw Rhodfa’r Gynwyr. Clywodd Pennant fod modrwyau haearn i glymu cychod i’w gweld ar y muriau o fewn ei ganrif ef, ac mae modrwy wedi goroesi ar fwtres Rhodfa’r Gynwyr, a ddaliai hefyd felin y castell.[[cite:bm-pennant-castle,bm-guide]]",
        "Y tu mewn, mae’r porthdy gogleddol yn dal olion neuadd fawr â phum ffenestr enfawr yn edrych i’r cwrt. Bwriadwyd i ail neuadd sefyll yn erbyn y mur dwyreiniol; codwyd ei dau le tân enfawr, ond ni chyneuwyd tân ynddynt erioed. Yn Nhŵr y Capel mae capel bach bwaog â ffenestri main ac arcêd ar ei furiau, ac ystafelloedd bychain wrth ei ymyl lle gallai pobl ddilyn y gwasanaethau heb eu gweld.[[cite:bm-guide,bm-pennant-castle]]",
        "Mae’r muriau mewnol tua 43 troedfedd o uchder a bron 16 troedfedd o drwch, a rhed rhodfeydd y tu mewn iddynt o gwmpas llawer o’r ward fewnol, fel yng Nghaernarfon. Mae hen enwau dau o dyrau’r corneli wedi goroesi: Rustycoker, y gallai ei islawr fod wedi bod yn garchar, a Pilardesbathe.[[cite:bm-guide]]",
        "## Y fwrdeistref wrth y castell",
        "Wrth ochr y castell gosododd Edward dref gaerog, ac yn 1296 cafodd ei siarter frenhinol gyntaf. Cafodd y bwrdeisiaid ddau feili i’w dewis bob Gŵyl Fihangel, carchar rhydd, gild masnach, a rhyddid rhag toll a thollau drwy holl diroedd y brenin, a rhoddwyd i’r fwrdeistref ystadau pedwar tirfeddiannwr a symudwyd gan y brenin.[[cite:g23-cadw-more-beaumaris,bm-lewis-beaumaris]]",
        "Erbyn 1305 roedd 132 o leiniau bwrdais, y fwrdeistref fwyaf yng ngogledd Cymru, ac arhosodd Biwmares yn brif dref Môn am y rhan fwyaf o’i hanes. Bron bob amser roedd cwnstabl y castell hefyd yn gapten, neu’n faer, y dref.[[cite:g23-cadw-more-beaumaris,lp-beaumaris-coflein,bm-pennant-castle]]",
        "Y llywodraethwr cyntaf oedd marchog o Gasgwyn, Syr William Pickmore. Cafodd y cwnstabl £40 y flwyddyn, capten y dref £12 3s 4c a phorthor y porth £9 2s 6c, a chadwai pedwar ar hugain o filwyr y castell a’r dref ar bedair ceiniog y dydd yr un.[[cite:bm-pennant-castle]]",
        "Dan Richard II rhoddwyd y castell am oes i Ronw ap Tudur, o Duduriaid Penmynydd, y teulu Cymreig a fyddai ryw ddydd yn cyrraedd yr orsedd.[[cite:bm-lewis-beaumaris]]",
        "## Gwŷr Owain Glyndŵr ar Fôn",
        "Pan gododd Owain Glyndŵr yn 1400, atebodd Môn ei alwad. Wrth orymdeithio i Gymru’r hydref hwnnw, gwelodd Harri IV fod Ffransisgiaid Llan-faes o blaid y gwrthryfel; anrheithiodd ei filwyr eu brodordy, a bu’n wag am fisoedd, heb wasanaethau.[[cite:bm-wylie-1]] Barnai A. G. Bradley, a ysgrifennodd hanes rhyfel Owain, mai ei gyfeillion yn wir oedd y brodyr, oherwydd y Ffransisgiaid oedd yr unig urdd o’r glerigaeth a gefnogai annibyniaeth Cymru.[[cite:bm-bradley]]",
        "Roedd y castell wedi’i roi, gyda’r ynys gyfan, i Henry Percy, Hotspur, a ochrodd wedyn â’r Cymry yn erbyn y brenin. Yn Hydref 1403 roedd Biwmares mewn perygl a dim ond gwŷr a anfonwyd o Gaer a allai ei achub.[[cite:bm-wylie-1,bm-guide]]",
        "Yna cipiodd y Cymry ef. Cofnoda Coflein i wŷr Owain Glyndŵr gipio Biwmares yn 1403 a’i ddal am ddwy flynedd, ac mae llinell amser Cymdeithas Owain Glyndŵr yn rhoi Medi 1404 ar gyfer ei gipio gan lu Cymreig, yr haf y cynhaliodd Owain ei senedd gyntaf ym Machynlleth.[[cite:lp-beaumaris-coflein,k5-ogs-1404]] Roedd castell olaf a mwyaf perffaith Edward yn nwylo’r Cymry.",
        "Gwelai Bradley yng ngwŷr Môn angerdd hen gartref y tywysogion. Daeth llawer o filwyr Owain, dan arweiniad Tuduriaid Penmynydd, o’r ynys, a thua diwedd y rhyfel roedd dwy fil o’i phobl dan arfau.[[cite:bm-bradley]] Pan wnaeth yr ynys ei heddwch, eisteddodd comisiwn ym Miwmares ym mis Tachwedd 1406 a chofnodi enwau 2,112 o bobl Môn, a dalodd rhyngddynt £537 7s o ddirwyon am eu pardynau.[[cite:bm-wylie-2,bm-bradley]]",
        "Yn ddiweddarach gosododd Harri V wyth brawd yn Llan-faes unwaith eto, ond gorchmynnodd mai dim ond dau ohonynt a gâi fod yn Gymry.[[cite:bm-pennant-llanfaes]]",
        "## Canrifoedd tawel",
        "Wedi rhyfel Owain ychydig o ymladd a welodd y castell. Dan Harri VI aeth y gwarchodlu a phobl y fro i’r afael mewn ffrwgwd gwaedlyd lle lladdwyd Dafydd ab Ieuan ap Hywel o Lwydiarth a llawer eraill, ac aeth y cwynion yn erbyn y milwyr mor uchel nes i’r gwarchodlu gael ei dynnu’n ôl dan Harri VII, gan adael y cwnstabl yn unig.[[cite:bm-pennant-castle,bm-lewis-beaumaris]]",
        "Rhoddodd y croniclwr John Stow ei farn yn 1580: ‘a strong Fotresse if it had bin manned and victualled’, caer gref pe bai wedi’i llenwi â gwŷr a bwyd.[[cite:bm-guide]] Caewyd brodordy Llan-faes yn 1538, a’r flwyddyn wedyn tynnodd Thomas Bulkeley, a oedd yn prydlesu ei diroedd, ei adeiladau i lawr a chludo llwythi cychod o’i gerrig ymaith, i godi ym Miwmares yn ôl pob tebyg.[[cite:g05-gat-llanfaes]]",
        "Daeth teulu Bulkeley o Baron Hill yn brif deulu’r dref a’r castell.[[cite:bm-guide]] Anfonodd Biwmares aelod i’r Senedd am y tro cyntaf dan Edward VI, pan symudodd yr hawl iddi o Niwbwrch.[[cite:bm-pennant-castle,bm-pennant-newborough]]",
        "Yn 1593 cadwyd yr offeiriad Cymreig William Davies, ‘Syr William, seren ei wlad’, mewn daeargell dywyll ym Miwmares. Gwrthododd enwi’r rhai a fu’n ei lochesu a gwrthod pob cynllun iddo ddianc, ac ar 27 Gorffennaf bu farw dros ei ffydd yma, y cyntaf i ddioddef ym Miwmares dros y ffydd Gatholig. Codwyd capel er cof amdano yn y dref yn 1909.[[cite:g75-dwb-wdavies]]",
        "## Dros y Brenin, 1642–1648",
        "Yn y Rhyfel Cartref safodd Môn dros Siarl I. Yn 1642 rhoddodd Thomas Cheadle, dirprwy’r cwnstabl, Iarll Dorset, wŷr ac arfau yn y castell, ac o 1643 daliwyd ef gan Thomas Bulkeley, yr Arglwydd Bulkeley yn fuan, gyda’i fab y Cyrnol Richard Bulkeley a boneddigion yr ynys.[[cite:bm-pennant-castle,bm-lewis-beaumaris]] Ysgrifennodd John Roland Phillips, hanesydd y rhyfel yng Nghymru, fod sêl Bulkeley wedi gwneud Biwmares yn ‘dŵr cadarn’.[[cite:bm-phillips-1]]",
        "Ildiwyd y castell ar delerau anrhydeddus i’r Cadfridog Mytton ym Mehefin 1646, ond yn 1648 cododd pobl Môn eto dros y Brenin. Ar Red Hill uwchben y dref cyfarfuant â byddin Mytton, a gyrrodd cwmni’r dref ei hun yr ymosodiad cyntaf yn ôl cyn i’r niferoedd ddweud.[[cite:bm-lewis-beaumaris,bm-lewis-anglesey]] Adroddir hanes y safiad olaf hwnnw’n llawn ar ei dudalen ei hun.",
        "-> battle-red-hill-beaumaris.html | Yr ymladd ar Red Hill, 1648",
        "Adeg yr Adferiad aeth gofal y castell yn ôl i’r Bulkeleys, a’u disgynyddion fu ei gwnstabliaid nes marw’r Is-iarll Bulkeley olaf yn 1822.[[cite:bm-lewis-beaumaris]]",
        "## Eglwys, llys a charchar",
        "Tyfodd y dref wrth draed y castell. Codwyd ei heglwys blwyf, y Santes Fair a Sant Nicolas, tua 1330, ac yn ei chyntedd gorwedd arch garreg Siwan, a ddygwyd o frodordy Llan-faes a’i hachub i Baron Hill yn 1808. Daeth ei seddau côr, â phedair ar bymtheg o drugareddau cerfiedig, o Lan-faes hefyd yn ôl pob tebyg.[[cite:g23-cadw-beaumaris-church]]",
        "Gyferbyn â’r castell saif y llys, a godwyd yn 1614, fel y dywed llechen yn ei dalcen o hyd. Eisteddai brawdlys Môn yma, bu hefyd yn Neuadd y Sir, a bu’n llys brawdlys hyd 1971; amgueddfa yw hi heddiw.[[cite:g26-cadw-beaumaris-court,bm-lewis-beaumaris]]",
        "Yn 1828 codwyd carchar newydd i’r fwrdeistref a thŷ cywiro i’r sir, gyda thair ward ar hugain, chwe ystafell ddydd a chwe iard awyr. Nododd Samuel Lewis yn 1833 mai anaml y byddai’n llawn, oherwydd dim mwy na phedwar neu bump o garcharorion y flwyddyn a brofid ym mrawdlys a sesiynau’r sir.[[cite:bm-lewis-beaumaris]]",
        "Safai llawer o fur y dref o hyd yn nyddiau Lewis, ond tynnwyd darn hir ar ochr y môr i lawr yn 1831 i godi gwesty newydd. Roedd yr Arglwydd Bulkeley eisoes wedi gwneud y ffordd o fferi’r Fenai drwy goedydd Baron Hill yn 1805, ac roedd Biwmares wedi dod yn un o fannau ymdrochi mwyaf ffasiynol Gogledd Cymru.[[cite:bm-lewis-beaumaris,t3a-lewis-beaumaris]] Mae gan y dref ei thudalen ei hun.",
        "-> town-beaumaris.html | Tref Biwmares",
        "-> place-hendrefor-and-the-stones-of-cwm-cadnant.html | Hendrefor a meini hirion Cwm Cadnant",
        "## Arlunwyr, beirdd a’r eisteddfod",
        "Wrth i’r castell dawelu, denodd ei adfail arlunwyr a hynafiaethwyr. Nododd Francis Grose yn 1786 fod blodau’r gorffennaf yn tyfu dros yr adeilad i gyd a ddim yn unman arall ar yr ynys.[[cite:bm-guide]] Tynnodd yr arlunydd mawr J. M. W. Turner lun o’i borthdy yn 1799.[[cite:g75-tate-beaumaris]]",
        "Ym mis Awst 1832 cyfarfu eisteddfod frenhinol, cynulliad o feirdd, yn y cwrt mewnol dan nawdd Syr Richard Bulkeley. Daeth boneddigion y siroedd cyfagos, a’r Dywysoges Victoria a Duges Caint hefyd, a oedd yn aros gerllaw’r haf hwnnw.[[cite:g75-lewis-beaumaris-1832]] Atseiniai’r cwrt a gododd Edward i ddal Cymru i lawr â barddoniaeth Gymraeg.",
        "## Safle Treftadaeth y Byd",
        "Cadwodd y Bulkeleys y castell am ganrifoedd, nes i Syr Richard Williams-Bulkeley ei roi yng ngofal y Comisiynwyr Gweithfeydd yn 1925.[[cite:bm-guide,lp-beaumaris-coflein]] Cadw sy’n gofalu amdano heddiw, ac er 1986 mae’n rhan o Safle Treftadaeth y Byd Cestyll a Muriau Trefi’r Brenin Edward yng Ngwynedd, a gyfrifir gan UNESCO ymhlith adeiladau milwrol gorau eu hoes yn Ewrop.[[cite:g05-cadw-beaumaris-visit,mc-castles-unesco,g16-coflein-conwy]] Yn 2026 nododd y safle ddeugain mlynedd ar restr Treftadaeth y Byd, un o’r saith cyntaf ym Mhrydain.[[cite:dz-whs40]] I’r Cymry, saif y muriau hyn hefyd yn dyst i frwydr hir Gwynedd: bu rhaid cael cestyll cryfaf eu hoes i ddal gwlad y tywysogion.",
        "## Ymweld",
        "Y ffordd i mewn o hyd yw’r Porth ger y Môr, heibio i’r doc lle clymai’r llongau cyflenwi gynt. Mae’r daith o gwmpas y mur allanol tua 400 llath o hyd, rhyw 27 troedfedd uwchlaw’r ddaear, ac yn mynd heibio i ddwsin o dyrau; o rodfa mur y ward fewnol mae’r cynllun i gyd oddi tanoch fel llun, a mynyddoedd Eryri dros y dŵr.[[cite:bm-guide]]",
        "Cerddwch ymlaen i’r eglwys i weld arch Siwan yn y cyntedd, croeswch i’r llys a’r hen garchar, ac edrychwch ar hyd y lan tua Llan-faes, lle safai porthladd y tywysogion. Mewn un daith fer rydych yn mynd o lan frenhinol Gwynedd i gastell olaf Edward, ac yn ôl at Arglwyddes Cymru.",
        "## Rhagor am Fiwmares",
        "-> person-siwan.html | Siwan, Arglwyddes Cymru, a gladdwyd yn Llan-faes",
        "-> event-from-llanfaes-to-newborough.html | O Lan-faes i Niwbwrch, 1295–1303",
        "-> battle-red-hill-beaumaris.html | Yr ymladd ar Red Hill, 1648",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn a gwrthryfel 1294",
        "-> person-james-of-st-george.html | Meistr James o St George, yr adeiladwr",
    ],
)
