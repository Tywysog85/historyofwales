"""Five-minute top-ups, batch b22a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("DWB", "Y Bywgraffiadur")
_WCD = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"
_WCD_S = ("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary")
_WCD_BY = ("P. C. Bartrum, A Welsh Classical Dictionary, National Library of Wales, 1993",
           "P. C. Bartrum, A Welsh Classical Dictionary, Llyfrgell Genedlaethol Cymru, 1993")
_LBS_BY = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, Honourable Society of Cymmrodorion, 1907–1913",
           "S. Baring-Gould a J. Fisher, The Lives of the British Saints, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1913")
_LBS_S = ("Lives of the British Saints", "Lives of the British Saints")

_c("f22a-dwb-glyn", _DWB, "JONES, MORGAN GLYNDWR (GLYN) (1905–1995), poet, novelist and short story writer",
   ("Tony Brown, Dictionary of Welsh Biography, National Library of Wales, 2016",
    "Tony Brown, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 2016"),
   ("At Minny Street he was ‘swept off my feet by the unfamiliar music’ of the cywyddwyr; his early reading was Palgrave’s "
    "Golden Treasury, Wordsworth, Keats, Morris, Rossetti, Tennyson, Lawrence, Hopkins and the Mabinogion; his poems appeared "
    "in the Dublin Magazine and Poetry (Chicago) before Poems (1939); he and Dylan Thomas kept notebooks of striking words "
    "(‘I fancy words’, from ‘Merthyr’); The Blue Bed (1937) had outstanding reviews; a 1937 Welsh essay on Surrealism for Tir "
    "Newydd; the novels, Trystan, Dewi Davies and Karl; the radio ode The Dream of Jake Hopkins (1953); his home at 158 Manor "
    "Way, Whitchurch; ‘Seven Keys to Shaderdom’; his funeral on 19 April 1995 at Minny Street.",
    "Yn Minny Street cafodd ei gyfareddu gan gerddoriaeth ddieithr y cywyddwyr; Palgrave, Wordsworth, Keats, Morris, Rossetti, "
    "Tennyson, Lawrence, Hopkins a’r Mabinogion oedd ei ddarllen cynnar; ymddangosodd ei gerddi yn y Dublin Magazine a Poetry "
    "(Chicago) cyn Poems (1939); cadwai ef a Dylan Thomas lyfrau nodiadau o eiriau trawiadol; cafodd The Blue Bed (1937) "
    "adolygiadau gwych; ysgrif Gymraeg ar Swrealaeth i Tir Newydd yn 1937; y nofelau, Trystan, Dewi Davies a Karl; yr awdl "
    "radio The Dream of Jake Hopkins (1953); ei gartref yn 158 Manor Way, yr Eglwys Newydd; ‘Seven Keys to Shaderdom’; ei "
    "angladd ar 19 Ebrill 1995 yn Minny Street."),
   "https://biography.wales/article/s11-JONE-GLY-1905")

_c("f22a-anderson-sa", ("Anderson, Scottish Annals", "Anderson, Scottish Annals"),
   "Scottish Annals from English Chroniclers, A.D. 500 to 1286, preface and pp. 65–82",
   ("A. O. Anderson, Scottish Annals from English Chroniclers, David Nutt, London, 1908",
    "A. O. Anderson, Scottish Annals from English Chroniclers, David Nutt, Llundain, 1908"),
   ("The Welsh of Strathclyde are not always distinguishable from the Welsh further south, both being called Britons; in 934 "
    "Athelstan ‘put to flight Owen, king of the Cumbrians, and Constantin, king of the Scots’; at Wendun in 937 he fought Olaf "
    "with 615 ships, Constantin and the king of the Cumbrians with all their host, and MS F of the Chronicle says five kings and seven earls were slain there; Malcolm, king of the Cumbrians, among the "
    "kings who met Edgar at Chester, when the king of Strathclyde was Donald son of Eogan; the Annals of Durham on Carham: "
    "nearly the whole people of St Cuthbert perished, with eighteen priests, and Bishop Aldhun ‘ended in death his grief and "
    "his life’, the see then vacant nearly three years; after Owen’s death Malcolm II placed Duncan on the throne of "
    "Strathclyde, and in 1054 Siward set up ‘Malcolm, son of the king of the Cumbrians’.",
    "Nid yw Cymry Ystrad Clud bob amser i’w gwahaniaethu oddi wrth y Cymry ymhellach i’r de, gan mai Brythoniaid y gelwid y "
    "ddau; yn 934 gyrrodd Athelstan ar ffo ‘Owen, brenin y Cumbriaid, a Constantin, brenin y Sgotiaid’; yn Wendun yn 937 "
    "ymladdodd ag Olaf a’i 615 llong, Constantin a brenin y Cumbriaid â’u holl lu, a lladdwyd yno bum brenin a saith iarll; Malcolm, brenin y Cumbriaid, ymhlith y "
    "brenhinoedd a gyfarfu ag Edgar yng Nghaer, pan oedd Dyfnwal fab Owain yn frenin Ystrad Clud; Annales Dunelmenses am "
    "Carham: bu farw bron holl bobl Cuthbert, gyda deunaw offeiriad, a bu farw’r Esgob Aldhun o’i alar, a’r esgobaeth yn wag "
    "am bron dair blynedd; wedi marw Owain gosododd Malcolm II Duncan ar orsedd Ystrad Clud, ac yn 1054 gosododd Siward "
    "‘Malcolm, mab brenin y Cumbriaid’ yn frenin."),
   "https://archive.org/details/scottishannalsfr00andeuoft")

_c("f22a-dwb-rhys", _DWB, "RHYS ap THOMAS, Sir (1449–1525), the chief Welsh supporter of Henry VII",
   ("James Frederick Rees, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "James Frederick Rees, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("In Edward IV’s reign he organised a local force in the king’s support; he served at Stoke in 1487, in the expedition "
    "against Boulogne in October 1492, at Blackheath and at the surrender of Perkin Warbeck at Beaulieu Abbey in September "
    "1497; Knight of the Garter on 22 April 1505, celebrated with the tournament at Carew; he married Eva, daughter of Henri "
    "ap Gwilym of Cwrt Henri, and Janet, daughter of Thomas Mathew of Radyr and widow of Thomas Stradling of St Donat’s, who "
    "died at Picton Castle in 1535 and was buried at the Greyfriars; his estates, not his offices, passed to his grandson; "
    "an early seventeenth-century life of him is printed in the Cambrian Register (1796), with extracts in Fenton’s "
    "Historical Tour through Pembrokeshire (1811), and ‘contains much that must be taken with some reserve’.",
    "Yn nheyrnasiad Edward IV trefnodd lu lleol o blaid y brenin; bu yn Stoke yn 1487, yn yr ymgyrch yn erbyn Boulogne yn "
    "Hydref 1492, yn Blackheath ac yn ildio Perkin Warbeck yn Abaty Beaulieu ym Medi 1497; Marchog y Gardas ar 22 Ebrill "
    "1505, a ddathlwyd â’r twrnamaint yng Nghaeriw; priododd Efa, merch Henri ap Gwilym o Gwrt Henri, a Siân (Janet), merch "
    "Thomas Mathew o Radur a gweddw Thomas Stradling o Sain Dunwyd, a fu farw yng Nghastell Pictwn yn 1535 ac a gladdwyd yn "
    "y Brodyr Llwydion; aeth ei ystadau, nid ei swyddi, i’w ŵyr; argraffwyd buchedd ohono o ddechrau’r ail ganrif ar bymtheg "
    "yn y Cambrian Register (1796), gyda darnau yn Historical Tour through Pembrokeshire Fenton (1811), ac mae llawer ynddi i’w "
    "gymryd gyda pheth amheuaeth."),
   "https://biography.wales/article/s-RHYS-APT-1449")

_c("f22a-cadw-stpeter", ("Cadw", "Cadw"), "Parish Church of St Peter, Carmarthen (listed building 9435, Grade I)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("The tomb of Sir Rhys ap Thomas was moved to the church in the sixteenth century after the dissolution of the friary, "
    "moved and much restored in 1865–6 by Field of London, and moved to the south aisle in 1886 when the organ took its "
    "chancel site; the effigy, on a sixteenth-century tomb chest once brightly coloured, is complete, in armour with a dog at "
    "his feet and helm under his head; his wife’s effigy seems not made for the same tomb, being too small; canopied figures "
    "on the sides and a blind traceried rose with arms at the east end; the church has the most extensive collection of "
    "church monuments in south-west Wales, some of the highest quality.",
    "Symudwyd beddrod Syr Rhys ap Thomas i’r eglwys yn yr unfed ganrif ar bymtheg wedi diddymu’r brodordy, ei symud a’i "
    "adfer yn helaeth yn 1865–6 gan Field o Lundain, a’i symud i’r eil ddeheuol yn 1886 pan gymerodd yr organ ei le yn y "
    "gangell; mae’r ddelw, ar gist feddrod o’r unfed ganrif ar bymtheg a fu unwaith yn lliwgar, yn gyflawn, mewn arfwisg "
    "gyda chi wrth ei draed a’i helm dan ei ben; ymddengys nad i’r beddrod hwn y gwnaed delw ei wraig, gan ei bod yn rhy "
    "fach; ffigurau dan ganopïau ar yr ochrau a rhosyn â thresi dall ac arfbais ar y pen dwyreiniol; mae gan yr eglwys y "
    "casgliad helaethaf o gofebion eglwysig yn ne-orllewin Cymru."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=9435")

_c("f22a-dwb-hot", _DWB, "THOMAS, HUGH OWEN (1834–1891), orthopaedic surgeon, with his family",
   ("Arthur Rocyn Jones, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Arthur Rocyn Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("Richard Evans (1771–1851) of Cilmaenan, Llanfaethlu, son of Evan Thomas, practised bone-setting with success and was "
    "of the same austere, conscientious nature; Evan Thomas (1804–1884) practised from 72 Great Crosshall Street, Liverpool, "
    "reduced dislocations by slow traction and used a pulley to set fractures; he married Jane Owen of Tyn-llan, Bodedern, "
    "sister of Dr Owen Roberts, St Asaph, who took all five sons as apprentices; he retired in 1863 to Bryn Eglwys, "
    "Llanfwrog, and died in 1884; Eben Fardd was a relative, in constant contact with Evan and much like him, and wrote a "
    "marwnad to Richard Evans; Hugh Owen Thomas worked in isolation and could not be induced to disclose his teaching at "
    "scientific meetings, and his nephew Sir Robert Jones brought it before the profession.",
    "Bu Richard Evans (1771–1851), Cilmaenan, Llanfaethlu, mab Evan Thomas, yn llwyddiannus fel meddyg esgyrn, ac yr un mor "
    "llym a chydwybodol ei natur; bu Evan Thomas (1804–1884) yn ymarfer o 72 Great Crosshall Street, Lerpwl, yn gosod "
    "esgyrn o’u lle drwy dynnu’n araf ac yn defnyddio pwli i osod toriadau; priododd Jane Owen o Dyn-llan, Bodedern, chwaer "
    "Dr Owen Roberts, Llanelwy, a gymerodd y pum mab yn brentisiaid; ymddeolodd yn 1863 i Fryn Eglwys, Llanfwrog, a bu farw "
    "yn 1884; perthynas oedd Eben Fardd, mewn cysylltiad cyson ag Evan ac yn debyg iawn iddo, a chanodd farwnad i Richard "
    "Evans; gweithiai Hugh Owen Thomas ar ei ben ei hun, ac ni ellid ei gael i rannu ei ddysgeidiaeth mewn cyfarfodydd "
    "gwyddonol, a’i nai Syr Robert Jones a’i dug gerbron y proffesiwn."),
   "https://biography.wales/article/s-THOM-OWE-1834")

_c("f22a-litfl-hot", ("LITFL", "LITFL"), "Hugh Owen Thomas (medical eponyms)",
   ("Mike Cadogan, Life in the Fast Lane medical eponym library", "Mike Cadogan, llyfrgell eponymau meddygol Life in the Fast Lane"),
   ("Thomas, descended from three generations of meddygon esgyrn, was well under medium height (5 ft 3 in) ‘but of "
    "indomitable spirit and unbounded power of application’; rest must be ‘enforced, uninterrupted and prolonged’, and an "
    "overdose of rest was impossible; he did little open surgery and was mainly concerned with splints; the knee splint was "
    "first used about 1865 for diseases of the knee such as tuberculosis, only later for fractures; the Thomas test (1875) "
    "for fixed flexion of the hip, the Thomas wrench and the Thomas collar for tuberculosis of the neck; Robert Jones came "
    "to Nelson Street in 1873 as apprentice and later assistant; Jones in 1919 on the splint for fractures of the thigh, "
    "knee and upper tibia; Sir Arthur Keith, 1919: ‘His profession was his hobby’.",
    "Roedd Thomas, o dair cenhedlaeth o feddygon esgyrn, ymhell dan y taldra cyffredin (5 troedfedd 3 modfedd) ond o ysbryd "
    "di-ildio a gallu diderfyn i weithio; rhaid i orffwys fod yn ‘enforced, uninterrupted and prolonged’; ychydig o lawdriniaeth "
    "agored a wnâi, a sblintiau oedd ei bennaf gwaith; defnyddiwyd sblint y pen-glin gyntaf tua 1865 at glefydau’r pen-glin "
    "fel y diciâu, ac wedyn at doriadau; prawf Thomas (1875) ar gyfer clun na all sythu, tyndro Thomas a choler Thomas at "
    "ddiciâu’r gwddf; daeth Robert Jones i Nelson Street yn 1873 yn brentis ac wedyn yn gynorthwywr; Jones yn 1919 am y "
    "sblint at doriadau’r forddwyd, y pen-glin a rhan uchaf y grimog; Syr Arthur Keith, 1919: ‘His profession was his hobby’."),
   "https://litfl.com/thomas-splint-hugh-owen-thomas/")

_c("f22a-lbs-padarn", _LBS_S, "The Lives of the British Saints, vol. IV, pp. 39–44: S. Padarn", _LBS_BY,
   ("A summary of the Life in Cotton MS Vespasian A. xiv: Padarn, son of Petran and Guean, of noble birth; Petran left for "
    "Britain and then Ireland; an eagle carried off the cloth meant for the boy’s garment and lined its nest with it, and "
    "after a year it was recovered unharmed; Padarn led a company of monks to Britain, headed a monastery of 847 monks, went "
    "to Ireland, found his father and reconciled two warring kings; he gave churches in Ceretica to his disciples Samson, "
    "Guinnius, Guipper and Nimannauc; he spent twenty-one years in Wales, seven years in each of three churches, the Plain "
    "of Heli, Agam’s Cross (identified with Llangorwen), where he overcame Maelgwn’s stewards Graban and Terillan, and his "
    "place of retreat; Caradog Freichfras asked him to go to Letavia, promising none would meddle with his foundations; at "
    "Jerusalem Padarn received the kingdom of Seisil, David that of Rein and Teilo that of Morgant; Eithir, son of Arthat, "
    "granted land between the Rheidol and the Paith as a blood-fine and was promised burial in Padarn’s cemetery; Lan Eithyr "
    "is on the Mynach above Devil’s Bridge, and the Paith joins the Ystwyth at Rhyd y Felin; the Welsh genealogies make his "
    "father Pedrwn, brother of Amwn Ddu, Umbrafel and Gwen Teirbron, mother of St Cadfan.",
    "Crynodeb o’r Fuchedd yn llawysgrif Cotton Vespasian A. xiv: Padarn, mab Petran a Guean, o dras uchel; aeth Petran i "
    "Brydain ac yna i Iwerddon; cipiodd eryr y brethyn a fwriadwyd yn wisg i’r bachgen a’i roi yn ei nyth, a chafwyd ef yn "
    "ôl yn ddianaf wedi blwyddyn; arweiniodd Padarn fintai o fynachod i Brydain, bu’n ben ar fynachlog o 847 o fynachod, "
    "aeth i Iwerddon, cafodd hyd i’w dad a chymodi dau frenin; rhoddodd eglwysi yng Ngheredigion i’w ddisgyblion Samson, "
    "Guinnius, Guipper a Nimannauc; bu un mlynedd ar hugain yng Nghymru, saith mlynedd ym mhob un o dair eglwys, Maes Heli, "
    "Croes Agam (a uniaethwyd â Llangorwen), lle gorchfygodd stiwardiaid Maelgwn, Graban a Terillan, a’i encil; gofynnodd "
    "Caradog Freichfras iddo fynd i Lydaw; yn Jerwsalem cafodd Padarn deyrnas Seisyll, Dewi un Rhain a Teilo un Morgant; "
    "rhoddodd Eithir fab Arthat dir rhwng Rheidol a Phaith yn alanas, a chael addewid o fedd ym mynwent Padarn; mae Lan "
    "Eithyr ar y Mynach uwchlaw Pontarfynach, ac mae Paith yn ymuno ag Ystwyth yn Rhyd-y-felin; gwna’r achau Cymreig ei dad "
    "yn Pedrwn, brawd Amwn Ddu, Umbrafel a Gwen Teirbron, mam Sant Cadfan."),
   "https://archive.org/details/livesofbritishsa04bariuoft")

_c("f22a-wcd-cadwallon", _WCD_S, "A Welsh Classical Dictionary: Cadfan ap Iago and Cadwallon ap Cadfan", _WCD_BY,
   ("Cadwallon was the son of Cadfan ap Iago, his mother said to be Tandreg or Afandreg daughter of Cynan Garwyn; the stone "
    "at Llangadwaladr, once the lintel of the south door, reads CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM, of the "
    "seventh century, possibly of Cadfan’s time; Cadfan appears in the Life of Beuno as having bestowed much land upon Beuno; AC records his father Iago’s death in the year of the battle of Chester; Edwin blockaded Cadwallon in Ynys Lannog (Puffin Island), and Bede says he "
    "subdued the Mevanian islands (Man and Môn); Cadwallon escaped to Ireland, and his war-band, which never asked anything "
    "of him, is one of the Three Faithful War-Bands; a poem in the Book of Taliesin: ‘When Cadwallon came across the Irish "
    "Sea, He established his court again in Ardd Nefon(?)’ (trans. in TYP); his exile cannot have lasted seven years as the triad states, for he was back in Wales in or before 633; the Red "
    "Book poem: ‘The camp of Cadwallon on the Severn, and on the other side of the river Dygen, almost burning Meigen’; Meigen "
    "was near Welshpool, but Haethfelth is probably Hatfield Chase, and HB seems to have confused a lesser victory with it; "
    "in 633 Cadwallon, with Penda, slew Edwin at Haethfelth (Bede).",
    "Mab Cadfan ap Iago oedd Cadwallon, a’i fam, meddir, oedd Tandreg neu Afandreg ferch Cynan Garwyn; ar y garreg yn "
    "Llangadwaladr, a fu’n gapan drws y de, mae CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM, o’r seithfed ganrif, "
    "efallai o amser Cadfan; ym Muchedd Beuno rhoddodd Cadfan lawer o dir i Feuno; cofnoda AC farw ei dad Iago ym mlwyddyn brwydr Caer; gwarchaeodd Edwin ar Gadwallon yn Ynys Lannog, a dywed Beda iddo oresgyn Ynysoedd Mevania (Manaw "
    "a Môn); dihangodd Cadwallon i Iwerddon, a’i osgordd, na ofynnodd ddim ganddo, yw un o Dri Diwair Deulu; cerdd yn Llyfr "
    "Taliesin am Gadwallon yn dod dros Fôr Iwerddon ac yn sefydlu ei lys eto yn Ardd Nefon; ni allai ei alltudiaeth fod wedi para saith mlynedd fel y dywed y triawd, oherwydd roedd yn ôl yng Nghymru yn 633 "
    "neu cyn hynny; cerdd y Llyfr Coch am wersyll Cadwallon ar Hafren, a thu draw i afon Dygen, bron â llosgi Meigen; roedd "
    "Meigen ger y Trallwng, ond Hatfield Chase yw Haethfelth yn ôl pob tebyg; yn 633 lladdodd Cadwallon, gyda Phenda, Edwin "
    "yn Haethfelth (Beda)."),
   _WCD)

_c("f22a-lbs-asaph", _LBS_S, "The Lives of the British Saints, vol. I, pp. 177–184: S. Asaph", _LBS_BY,
   ("Pabo, worsted by the Picts, retired into Wales and was welcomed by Cyngen, king of Powys, who gave him land; Asaph was a "
    "nephew of St Dunawd, founder of Bangor on Dee, of which his father Sawyl was a member, and cousin of St Deiniol; by the "
    "older genealogies his mother Gwenassedd was daughter of Rhiain of Rhieinwg; his nephew Cadwallon Llyw may be the "
    "Cathwallanus who granted Kentigern land at Llanelwy; the Vita in the Red Book of St Asaph is lost but for a fragment, "
    "almost a Life of Cyndeyrn, whose author ‘sought, with diligent love, the Life of the most glorious Confessor and "
    "Pontiff, Asaph’; Jocelin of Furness, about 1180, drew on ‘a little book of his Life’; Asaph’s fame outshone his "
    "master’s; Edward I’s letter of about 1281 speaks of the body of St Asaph in the cathedral; the wills of Bishop "
    "Llywelyn ab Madog (1373) and Bishop Bache (1394); Eglwys Gyndeyrn and Eglwys Asa, the two aisles of the parish church; "
    "Ffynnon Asa in Cwm, the second largest well in Wales after St Winefride’s, yielding seven tons a minute, its stream "
    "turning a mill-wheel and falling at Dyserth about a mile and a half away; Dr Johnson (1774) and Pennant describe it; "
    "people bathed in it for rheumatic and nervous complaints.",
    "Ciliodd Pabo i Gymru wedi ei drechu gan y Pictiaid, a’i groesawu gan Gyngen, brenin Powys, a roes dir iddo; nai i Sant "
    "Dunawd, sefydlydd Bangor Is-coed, oedd Asa, a’i dad Sawyl yn aelod yno, a chefnder i Sant Deiniol; yn ôl yr achau hŷn "
    "merch Rhiain o Rieinwg oedd ei fam Gwenasedd; efallai mai ei nai Cadwallon Llyw yw’r Cathwallanus a roes dir i Gyndeyrn "
    "yn Llanelwy; collwyd y Fuchedd yn Llyfr Coch Asa ond am ddarn, sydd bron yn Fuchedd Cyndeyrn, a’i hawdur wedi chwilio "
    "â chariad diwyd am Fuchedd Asa; tynnodd Jocelyn o Furness, tua 1180, ar ‘lyfr bach o’i Fuchedd’; aeth bri Asa yn fwy "
    "na bri ei athro; mae llythyr Edward I tua 1281 yn sôn am gorff Sant Asa yn yr eglwys gadeiriol; ewyllysiau’r Esgob "
    "Llywelyn ab Madog (1373) a’r Esgob Bache (1394); Eglwys Gyndeyrn ac Eglwys Asa, dwy eil eglwys y plwyf; Ffynnon Asa yng "
    "Nghwm, yr ail ffynnon fwyaf yng Nghymru wedi Ffynnon Wenfrewi, yn rhoi saith tunnell y funud, a’i nant yn troi olwyn "
    "melin ac yn disgyn yn Nyserth tua milltir a hanner i ffwrdd; disgrifir hi gan Dr Johnson (1774) a Pennant; ymdrochai "
    "pobl ynddi at gryd cymalau ac anhwylderau’r nerfau."),
   "https://archive.org/stream/livesofbritishsa01bariuoft/livesofbritishsa01bariuoft_djvu.txt")

_c("f22a-cary-1855", ("Cary, Regimental Records", "Cary, Regimental Records"),
   "Regimental Records of the Royal Welch Fusiliers, vol. II, pp. 95–102 (1855–1856)",
   ("A. D. L. Cary and S. McCance, Regimental Records of the Royal Welch Fusiliers, vol. II, Forster Groom, London, 1923",
    "A. D. L. Cary a S. McCance, Regimental Records of the Royal Welch Fusiliers, cyf. II, Forster Groom, Llundain, 1923"),
   ("The commanding officer’s order thanked the regiment for its advance from the fifth parallel under an extremely heavy "
    "fire and spoke with pride of the younger men; Lysons and Bunbury were named in Codrington’s dispatches; Lance-Corporal "
    "Shields was made corporal for distinguished conduct and given the Legion of Honour, presented at Aldershot on 18 August "
    "1856, when Bunbury ordered the names of Taylor, Kennedy, Green and Aherne inscribed ‘as bright examples for the "
    "future’; road-making from Balaklava; Lysons commanded the 2nd Brigade from October; on 13 November the French magazine "
    "exploded, killing Privates Durkin and Sheppard; Lord Dynevor sent warm clothing; Lysons’s New Year’s Eve party; the "
    "snowball fight of 1856, with fourteen officers ransomed at 2s. 6d.; theatricals with the 7th Fusiliers; peace on 30 "
    "March 1856; HMS London from Kamiesh on 14 June, Spithead on 10 July, Aldershot, and Queen Victoria’s inspection on 31 "
    "July; the monument of 1858 at Carmarthen, with St Matthew x. 28.",
    "Diolchodd gorchymyn y prif swyddog i’r gatrawd am ei chyrch o’r bumed linell dan dân trwm iawn, gan sôn yn falch am y "
    "dynion iau; enwyd Lysons a Bunbury yn adroddiadau Codrington; gwnaed y Lans-gorpral Shields yn gorpral am ymddygiad "
    "nodedig a rhoi iddo Leng Anrhydedd, a gyflwynwyd yn Aldershot ar 18 Awst 1856, pan orchmynnodd Bunbury gofnodi enwau "
    "Taylor, Kennedy, Green ac Aherne yn esiamplau i’r dyfodol; gwneud ffyrdd o Balaklava; Lysons yn arwain yr ail frigâd o "
    "fis Hydref; ar 13 Tachwedd ffrwydrodd ystordy powdr y Ffrancwyr, gan ladd Durkin a Sheppard; dillad cynnes gan yr "
    "Arglwydd Dinefwr; parti Nos Galan Lysons; ymladd peli eira 1856, a phedwar ar ddeg o swyddogion yn talu hanner coron; "
    "chwarae drama gyda’r 7th Fusiliers; heddwch ar 30 Mawrth 1856; HMS London o Kamiesh ar 14 Mehefin, Spithead ar 10 "
    "Gorffennaf, Aldershot, ac archwiliad y Frenhines Victoria ar 31 Gorffennaf; cofeb 1858 yng Nghaerfyrddin, gyda Mathew x. 28."),
   "https://archive.org/download/royalwelchfusiliersvol2/RoyalWelchFusiliersVol2_djvu.txt")

_c("f22a-tacitus-12", ("Tacitus, Annals", "Tacitus, Annales"), "The Annals, book XII, chapters 36–40",
   ("Tacitus, The Annals, translated by A. J. Church and W. J. Brodribb, Internet Classics Archive, MIT",
    "Tacitus, yr Annales, cyfieithiad Saesneg A. J. Church a W. J. Brodribb, Internet Classics Archive, MIT"),
   ("Caractacus’s fame spread to the neighbouring islands and provinces and was celebrated in Italy; the procession of his "
    "ornaments, neck-chains and spoils; his speech, ending ‘if you save my life, I shall be an everlasting memorial of your "
    "clemency’; he, his wife and brothers did homage to Agrippina; the Senate compared his capture to Syphax shown by Scipio "
    "and Perses by Lucius Paulus, and voted triumphal distinctions to Ostorius; the enemy, out of compassion for so great a "
    "king, fell on the camp-prefect and the cohorts among the Silures, killing the prefect, eight centurions and the bravest "
    "soldiers; a foraging party was routed; skirmishes in woods and morasses; the Silures, stirred by a rumour that their "
    "name should be blotted out, cut off two auxiliary cohorts and drew other tribes into revolt; Ostorius, worn out by his "
    "anxieties, died; Aulus Didius came, but the Silures had defeated the legion of Manlius Valens and were scouring the "
    "country till Didius dispersed them.",
    "Aeth clod Caradog i’r ynysoedd a’r taleithiau cyfagos ac fe’i dathlwyd yn yr Eidal; gorymdaith ei addurniadau, ei "
    "dorchau a’i ysbail; ei araith, yn gorffen y byddai, o’i arbed, yn gofeb dragwyddol i drugaredd yr ymerawdwr; talodd ef, "
    "ei wraig a’i frodyr wrogaeth i Agrippina; cymharodd y Senedd ei ddal â Syphax gan Scipio a Perses gan Lucius Paulus, a "
    "phleidleisio anrhydeddau buddugoliaeth i Ostorius; ymosododd y gelyn, o dosturi dros frenin mor fawr, ar brif swyddog y "
    "gwersyll a’r minteioedd ymhlith y Silwriaid, gan ladd y swyddog, wyth canwriad a’r milwyr dewraf; chwalwyd mintai "
    "chwilota; ysgarmesoedd yn y coedydd a’r corsydd; torrodd y Silwriaid, wedi eu cyffroi gan si y dylid dileu eu henw, "
    "ddwy fintai gynorthwyol, a denu llwythau eraill i’r rhyfel; bu farw Ostorius, wedi ei lethu gan ofalon; daeth Aulus "
    "Didius, ond roedd y Silwriaid wedi trechu lleng Manlius Valens ac yn anrheithio’r wlad nes i Didius eu gwasgaru."),
   "https://classics.mit.edu/Tacitus/annals.8.xii.html")

_c("f22a-wcd-brochwel", _WCD_S, "A Welsh Classical Dictionary: Brochwel Ysgithrog, king of Powys", _WCD_BY,
   ("A poem in the Book of Taliesin keeps a tradition that Taliesin was his bard for a time: ‘I sang before a famous lord, "
    "in the meadows of the Severn, Before Brochuael Powys, who loved my muse’, which is chronologically possible; Ifor "
    "Williams thought Llannerchfrochwel near Welshpool was perhaps named after him; the Life of St Beuno mentions a son, "
    "Mawn, and the Breton Life of St Tysilio another son, Jacobus (Iago).",
    "Mae cerdd yn Llyfr Taliesin yn cadw traddodiad mai Taliesin oedd ei fardd am gyfnod, yn canu gerbron arglwydd enwog "
    "yng ngweunydd Hafren, gerbron Brochfael Powys a garai ei awen, sy’n bosibl o ran amseryddiaeth; tybiai Ifor Williams "
    "efallai mai ar ei ôl ef yr enwyd Llannerchfrochwel ger y Trallwng; mae Buchedd Beuno yn sôn am fab, Mawn, a Buchedd "
    "Lydewig Tysilio am fab arall, Iago."),
   _WCD)

_c("f22a-smiles-jj", ("Smiles, Men of Invention", "Smiles, Men of Invention"),
   "Men of Invention and Industry, chapter ‘Astronomers and Students in Humble Life’, pp. 356–363",
   ("Samuel Smiles, Men of Invention and Industry, John Murray, London, 1884",
    "Samuel Smiles, Men of Invention and Industry, John Murray, Llundain, 1884"),
   ("Miss Grace Ellis wrote to the Rev. Charles Wicksteed of an old man in Upper Bangor who worked on the quay, had made an "
    "immense telescope almost without aid, and read a Greek Testament and Hebrew Bible; Smiles visited John Jones, Albert "
    "Street, Upper Bangor, on his way home from York; he found him active, vigorous and intelligent, short, with keen bright "
    "eyes, his reflector in a tiny room upstairs, through whose window he saw the snowcap of Mars; ‘I am fond of all "
    "knowledge’, astronomy his Benjamin; he saddled the mare of Cadwalladr Williams of Pen Ceint and read in his library; "
    "ill at about thirty, he consulted Dr Humphrys at Bangor, then worked at the port for 12s. a week counting slates; six "
    "and a half months at Hugh Williams’s navigation school, ‘the last shall be first’; Thomas Gee’s phonetic alphabet of "
    "1853; Herschel’s books ‘set my mind on fire’; Captain Owens of the Talacra bought his first glasses for 4s. 6d. and a "
    "Greek lexicon and New Testament; a disc of glass from St Helens, ground nine or ten days by hand with emery and rouge, "
    "without a lathe; an equatorial with scales carved on slate; prisms ground from ships’ skylights; a bard, signing himself "
    "Ioan of Bryngwyn Bach; ‘The Telescope’, translated by W. Cadwalladr Davies.",
    "Ysgrifennodd Miss Grace Ellis at y Parch. Charles Wicksteed am hen ŵr ym Mangor Uchaf a weithiai ar y cei, a wnaethai "
    "delesgop anferth bron heb gymorth, ac a ddarllenai Destament Groeg a Beibl Hebraeg; ymwelodd Smiles â John Jones, Albert "
    "Street, Bangor Uchaf, ar ei ffordd adref o Efrog; cafodd ef yn fywiog, egnïol a deallus, yn fyr, a’i lygaid yn graff a "
    "disglair, a’i adlewyrchydd mewn ystafell fach i fyny’r grisiau, lle gwelodd gap eira Mawrth drwy’r ffenestr; seryddiaeth "
    "oedd ei Benjamin; cyfrwyai gaseg Cadwaladr Williams, Pen Ceint, a darllen yn ei lyfrgell; yn glaf tua deg ar hugain oed, "
    "aeth at Dr Humphrys ym Mangor, yna gweithio yn y porthladd am 12 swllt yr wythnos yn cyfrif llechi; chwe mis a hanner "
    "yn ysgol forwriaeth Hugh Williams; gwyddor seinegol Thomas Gee, 1853; llyfrau Herschel yn tanio’i feddwl; y Capten Owens "
    "o’r Talacra yn prynu ei wydrau cyntaf am 4s. 6c., a geiriadur a Thestament Groeg; disg o wydr o St Helens, wedi ei "
    "falu naw neu ddeg diwrnod â llaw ag emeri a rouge, heb durn; cyhydeddol â’i raddfeydd wedi eu cerfio ar lechen; "
    "prismau o ffenestri to llongau; bardd, yn arwyddo Ioan Bryngwyn Bach; ‘The Telescope’, yng nghyfieithiad W. Cadwalladr Davies."),
   "https://archive.org/details/menofinventionin00smil")

_c("f22a-wcd-rhain", _WCD_S, "A Welsh Classical Dictionary: Rhain Dremrudd ap Brychan", _WCD_BY,
   ("He is said to have been buried in Llandyfaelog or Llanfaelog, the latter here for Llandyfaelog; there are three places "
    "named Llandyfaelog, two in Brycheiniog and one in Cedweli, Ystrad Tywi; in Peniarth MS 132 Lewys ab Edward mentioned "
    "‘the seven cantrevs of Rein dremrydd ap Brychan Brycheinoc, namely the three cantrevs of Brycheiniog and the three "
    "cantrevs of Rhwng Gwy a Hafren and the cantrev of Buellt’, and wrote ‘Rhain ap Brychan, whence Rhieinwg’, implying that "
    "Rhain ruled a district called Rhieinwg, perhaps part of or comprising Brycheiniog, Rhwng Gwy a Hafren (Radnorshire) and Buellt; in the line of the kings of Brycheiniog in Jesus College MS 20 he is correctly called Rein dremrud m. Brachan, father of Rhigeneu, and the mention of him ‘in Manaw’ is an error derived from the note on Cynon ap Brychan; compare Rhain Hael and Rhain ap Cadwgon.",
    "Dywedir iddo gael ei gladdu yn Llandyfaelog neu Lanfaelog, a’r olaf yma am Landyfaelog; mae tri lle o’r enw "
    "Llandyfaelog, dau ym Mrycheiniog ac un yng Nghydweli, Ystrad Tywi; yn Llawysgrif Peniarth 132 soniodd Lewys ab Edward "
    "am saith cantref Rhain Dremrudd ap Brychan Brycheiniog, sef tri chantref Brycheiniog, tri chantref Rhwng Gwy a Hafren a "
    "chantref Buellt, ac ysgrifennodd mai o Rain ap Brychan y daeth Rhieinwg, gan awgrymu mai Rhain a reolai ardal o’r enw "
    "Rhieinwg, efallai’n rhan o Frycheiniog, Rhwng Gwy a Hafren (Sir Faesyfed) a Buellt, neu’n eu cynnwys; yn llinach brenhinoedd Brycheiniog yn Llawysgrif Coleg Iesu 20 fe’i gelwir yn gywir yn Rein dremrud m. Brachan, tad Rhigeneu, ac mae’r sôn amdano ‘ym Manaw’ yn wall a ddaeth o’r nodyn am Gynon ap Brychan; cymharer Rhain Hael a Rhain ap Cadwgon."),
   _WCD)

_c("f22a-lbs-rhain", _LBS_S, "The Lives of the British Saints, vol. IV, pp. 107–109: S. Rhain", _LBS_BY,
   ("Rein, or Rhain, occurs in the early pedigrees in Harleian MS 3859 under the earlier form Regin, the Latin Reginus; "
    "the name seems to occur on an early inscribed stone at Conwyl Caio.",
    "Ceir Rhain yn yr achau cynnar yn Llawysgrif Harley 3859 yn y ffurf hŷn Regin, y Lladin Reginus; ymddengys fod yr enw "
    "ar garreg arysgrifedig gynnar yng Nghynwyl Gaeo."),
   "https://archive.org/details/livesofbritishsa04bariuoft")

_c("f22a-dwb-price", _DWB, "PRICE, WILLIAM (1800–1893)",
   ("Islwyn ap Nicholas, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Islwyn ap Nicholas, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("Born at Ty’nycoedcae, Rudry, the third son of the Rev. William Price and his wife Mary; he was indicted at the Glamorgan assizes in 1884, before Justice Stephen, on the double charge of attempting to "
    "cremate the body instead of burying it and of attempting to cremate it so as to prevent an inquest; as a result of the "
    "trial the legality of cremation was established; in court he referred to his young daughter, whom he styled ‘Iarlles "
    "Morganwg’, as ‘my learned counsel’; he died at Llantrisant on 23 January 1893, and his body was cremated, but not "
    "exactly in accordance with the explicit and detailed instructions in his will; his last visit to Paris was in 1860, and he visited Boulogne in 1861.",
    "Ganed yn Nhy’nycoedcae, Rhydri, trydydd mab y Parch. William Price a’i wraig Mary; fe’i cyhuddwyd ym mrawdlys Morgannwg yn 1884, gerbron yr Ustus Stephen, ar gyhuddiad deublyg o geisio amlosgi’r corff "
    "yn lle ei gladdu ac o geisio’i amlosgi i rwystro cwest; o ganlyniad i’r achos sefydlwyd fod amlosgi’n gyfreithlon; yn "
    "y llys galwai ei ferch fach, a alwai’n ‘Iarlles Morganwg’, yn ‘my learned counsel’; bu farw yn Llantrisant ar 23 Ionawr "
    "1893, ac amlosgwyd ei gorff, ond nid yn union yn ôl cyfarwyddiadau manwl ei ewyllys; ei ymweliad olaf â Pharis oedd yn 1860, ac ymwelodd â Boulogne yn 1861."),
   "https://biography.wales/article/s-PRIC-WIL-1800")

_c("f22a-cadw-roundhouses", ("Cadw", "Cadw"), "Round Houses, 29–32 Graig-yr-Helfa Road, Glyntaff (listed building 13493)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("Built in 1838–9 by Dr William Price with a ‘Druidic museum’ close to the Rocking Stone on Pontypridd Common; the "
    "museum was a four-storey round house demolished about 1950; a pair of three-stage round towers flanking wrought-iron "
    "gates, with two-storey wings, the walls rendered and painted white; in the lower and middle stages the towers have three narrow windows with triangular heads and in the upper stage two; the rear wings take in cottages; listed as part of a striking group in a commanding "
    "position above the town, and for its association with Dr Price.",
    "Codwyd yn 1838–9 gan Dr William Price gydag ‘amgueddfa dderwyddol’ ger y Maen Chwŷf ar Gomin Pontypridd; tŷ crwn "
    "pedwar llawr oedd yr amgueddfa, a dynnwyd i lawr tua 1950; pâr o dyrau crwn tri llawr o boptu gatiau haearn gyr, gydag "
    "esgyll deulawr, a’r muriau wedi eu rendro a’u peintio’n wyn; yn y lloriau isaf a chanol mae gan y tyrau dair ffenestr gul â phennau trionglog, a dwy yn y llawr uchaf; mae bythynnod yn yr esgyll cefn; rhestrwyd fel rhan o grŵp trawiadol mewn safle amlwg "
    "uwchlaw’r dref, ac am ei gysylltiad â Dr Price."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13493")


# ---- Glyn Jones
ADD["person:glyn-jones"] = dict(
    en=[
        "## The Music of the Cywyddwyr",
        "The road that ended at Llansteffan had begun in the chapel at Minny Street. Through friends there who were studying "
        "Cymraeg at the university nearby, the young teacher found the riches of the old Welsh poetry for the first time. He "
        "later wrote of being ‘swept off my feet by the unfamiliar music’ of the cywyddwyr, the poets of the cywydd, with "
        "their brilliant imagery and ‘their sharp response to the visual beauty of the world’.[[cite:f22a-dwb-glyn]]",
        "At Cyfarthfa his reading had been all in English. In his teens he loved the poems of Palgrave’s Golden Treasury, "
        "Wordsworth and Keats, Morris, Rossetti and Tennyson, and later D. H. Lawrence and Gerard Manley Hopkins. All of them, "
        "together with the Mabinogion, can be heard in the poems he began to write at the end of the 1920s.[[cite:f22a-dwb-glyn]]",
        "## I Fancy Words",
        "Those first poems found readers far from Wales. They appeared in Seumas O’Sullivan’s Dublin Magazine and in Harriet "
        "Monroe’s Poetry in Chicago before they were gathered into his Poems of 1939.[[cite:f22a-dwb-glyn]]",
        "In Dylan Thomas he found a fellow lover of words. Both poets kept notebooks in which they jotted down striking words "
        "and phrases, and both knew how words that do not seem to belong together can flash into life side by side. ‘I fancy "
        "words’, Glyn wrote in one of his best-known poems, ‘Merthyr’.[[cite:f22a-dwb-glyn]]",
        "His stories carried the same gift. The Blue Bed came out in 1937 to outstanding reviews, and some of his stories are "
        "among the finest of his generation. Again and again they set the beauty of the natural world beside a deep "
        "awareness of human suffering, and they honour the life of the community, of workmen and miners, with great "
        "compassion. In 1937 he even wrote an essay in Cymraeg on Surrealism for Alun Llywelyn-Williams’s journal Tir "
        "Newydd.[[cite:f22a-dwb-glyn]]",
        "## Trystan, Dewi and Karl",
        "The novels carried his thinking further. The Valley, the City, the Village follows the growth of an artistic young "
        "boy from the valleys, Trystan, who dedicates his painting ‘always to the prisoner … to the incurable … to the "
        "repressed’. For Trystan, art must take in both the beauty of the world and its ugliness.[[cite:f22a-dwb-glyn]]",
        "The Island of Apples has become a classic of Welsh writing in English. It is told through the eyes of a child, Dewi "
        "Davies, growing up in a south Wales town like Merthyr, who is drawn to a romantic and mysterious older boy, Karl. "
        "Because everything is seen as Dewi sees it, the true nature of Karl is never certain, and the book has been called "
        "an example of Welsh magic realism, with Karl a kind of Welsh Peter Pan.[[cite:f22a-dwb-glyn]]",
        "His ‘radio ode’, The Dream of Jake Hopkins, was broadcast in 1953. It drew on his years in the classroom, and it gave "
        "its title to his second book of poems.[[cite:f22a-dwb-glyn]]",
        "## A Generous Spirit",
        "Glyn and Doreen made their home at 158 Manor Way in Whitchurch, and there they lived for the rest of their lives. In "
        "his last years he was a man of remarkable serenity and generosity of spirit, still at work on a long poem, ‘Seven "
        "Keys to Shaderdom’, which he never finished.[[cite:f22a-dwb-glyn]]",
        "His funeral was held on 19 April 1995 at Minny Street, the chapel he had first gone to as a young man to please his "
        "mother, and where he stayed a member all his life.[[cite:f22a-dwb-glyn]] The boy from Merthyr who had nearly lost "
        "his Welsh found it again there, and through his translations and The Dragon Has Two Tongues he gave both of the "
        "tongues of Wales to his readers.",
    ],
    cy=[
        "## Cerddoriaeth y cywyddwyr",
        "Yn y capel yn Minny Street y dechreuodd y daith a ddaeth i ben yn Llansteffan. Drwy ffrindiau yno a oedd yn astudio’r "
        "Gymraeg yn y brifysgol gerllaw, daeth yr athro ifanc o hyd i gyfoeth yr hen farddoniaeth Gymraeg am y tro cyntaf. "
        "Ysgrifennodd wedyn iddo gael ei sgubo oddi ar ei draed gan gerddoriaeth ddieithr y cywyddwyr, beirdd y cywydd, â’u "
        "delweddau disglair a’u hymateb craff i harddwch gweledol y byd.[[cite:f22a-dwb-glyn]]",
        "Yn Saesneg yn unig y bu ei ddarllen yng Nghyfarthfa. Yn ei arddegau carai gerddi Golden Treasury Palgrave, Wordsworth "
        "a Keats, Morris, Rossetti a Tennyson, ac wedyn D. H. Lawrence a Gerard Manley Hopkins. Gellir clywed pob un ohonynt, "
        "ynghyd â’r Mabinogion, yn y cerddi a ddechreuodd eu hysgrifennu ar ddiwedd y 1920au.[[cite:f22a-dwb-glyn]]",
        "## ‘I fancy words’",
        "Cafodd y cerddi cyntaf hynny ddarllenwyr ymhell o Gymru. Ymddangosasant yn y Dublin Magazine dan olygyddiaeth Seumas "
        "O’Sullivan ac yn Poetry Harriet Monroe yn Chicago cyn eu casglu yn ei Poems yn 1939.[[cite:f22a-dwb-glyn]]",
        "Yn Dylan Thomas cafodd gyd-garwr geiriau. Cadwai’r ddau fardd lyfrau nodiadau lle cofnodent eiriau ac ymadroddion "
        "trawiadol, a gwyddai’r ddau sut y gall geiriau nad ydynt i’w gweld yn perthyn i’w gilydd fflachio’n fyw ochr yn ochr. "
        "‘I fancy words’, ysgrifennodd Glyn yn un o’i gerddi mwyaf adnabyddus, ‘Merthyr’.[[cite:f22a-dwb-glyn]]",
        "Roedd yr un ddawn yn ei storïau. Daeth The Blue Bed allan yn 1937 i adolygiadau gwych, ac mae rhai o’i storïau ymhlith "
        "goreuon ei genhedlaeth. Dro ar ôl tro gosodant harddwch byd natur ochr yn ochr ag ymwybyddiaeth ddofn o ddioddefaint "
        "dynol, ac anrhydeddant fywyd y gymuned, y gweithwyr a’r glowyr, â thosturi mawr. Yn 1937 ysgrifennodd hyd yn oed "
        "ysgrif Gymraeg ar Swrealaeth i gylchgrawn Alun Llywelyn-Williams, Tir Newydd.[[cite:f22a-dwb-glyn]]",
        "## Trystan, Dewi a Karl",
        "Aeth y nofelau â’i feddwl ymhellach. Mae The Valley, the City, the Village yn dilyn twf bachgen ifanc artistig o’r "
        "cymoedd, Trystan, sy’n cyflwyno’i baentio ‘bob amser i’r carcharor … i’r anwelladwy … i’r gorthrymedig’. I Trystan, "
        "rhaid i gelfyddyd gofleidio harddwch y byd a’i hagrwch hefyd.[[cite:f22a-dwb-glyn]]",
        "Mae The Island of Apples wedi dod yn glasur o lên Saesneg Cymru. Fe’i hadroddir drwy lygaid plentyn, Dewi Davies, sy’n "
        "tyfu mewn tref yn ne Cymru debyg i Ferthyr, ac a gaiff ei ddenu at fachgen hŷn rhamantus a dirgel, Karl. Am fod "
        "popeth i’w weld fel y gwêl Dewi ef, nid yw gwir natur Karl byth yn sicr, a galwyd y llyfr yn enghraifft o realaeth "
        "hudol Gymreig, a Karl yn rhyw fath o Peter Pan Cymreig.[[cite:f22a-dwb-glyn]]",
        "Darlledwyd ei ‘awdl radio’, The Dream of Jake Hopkins, yn 1953. Tynnodd ar ei flynyddoedd yn yr ystafell ddosbarth, a "
        "rhoes ei theitl i’w ail gyfrol o gerddi.[[cite:f22a-dwb-glyn]]",
        "## Ysbryd hael",
        "Gwnaeth Glyn a Doreen eu cartref yn 158 Manor Way yn yr Eglwys Newydd, ac yno y buont fyw weddill eu hoes. Yn ei "
        "flynyddoedd olaf roedd yn ŵr o dangnefedd rhyfeddol a haelioni ysbryd, yn dal i weithio ar gerdd hir, ‘Seven Keys to "
        "Shaderdom’, na orffennodd mohoni.[[cite:f22a-dwb-glyn]]",
        "Cynhaliwyd ei angladd ar 19 Ebrill 1995 yn Minny Street, y capel yr aeth iddo gyntaf yn ŵr ifanc i blesio’i fam, ac y "
        "bu’n aelod ohono ar hyd ei oes.[[cite:f22a-dwb-glyn]] Cafodd y bachgen o Ferthyr a fu bron â cholli ei Gymraeg hi’n ôl "
        "yno, a thrwy ei gyfieithiadau a The Dragon Has Two Tongues rhoes ddwy iaith Cymru i’w ddarllenwyr.",
    ],
)

# ---- Owain Foel
ADD["person:owain-foel"] = dict(
    en=[
        "## The Kings Before Him",
        "Carham was not the first time that a king of the Clyde had marched beside a king of Scots. In 934, Symeon of Durham "
        "writes, King Athelstan of the English put to flight ‘Owen, king of the Cumbrians, and Constantin, king of the "
        "Scots’. Three years later, at the great battle Symeon calls Wendun, Constantin and the king of the Cumbrians stood "
        "together again, ‘with all their host’, beside Olaf and his six hundred and fifteen ships. One copy of the English chronicle says that five kings and seven earls were slain there.[[cite:f22a-anderson-sa]]",
        "The English writers called Owain’s people by many names: Britons, Cumbrians, the Strathclyde Welsh. As the historian "
        "Alan Anderson pointed out, the Welsh of Strathclyde are not always easy to tell apart from the Welsh further south, "
        "for both were called Britons.[[cite:f22a-anderson-sa]] Another king of the Clyde, Malcolm, ‘king of the "
        "Cumbrians’, is named among the kings who came to meet King Edgar at Chester, and Anderson notes that the king of "
        "Strathclyde in those years was Donald, son of Eogan.[[cite:f22a-anderson-sa]]",
        "## The Cost to St Cuthbert’s People",
        "For the people between the Tees and the Tweed, the day of Carham was remembered as a disaster. The Annals of Durham "
        "say that nearly the whole people of St Cuthbert perished there, and among them eighteen priests who had gone with "
        "the army to the war. When Aldhun, bishop of Durham, heard of the slaughter, the annal says, he ‘ended in death his "
        "grief and his life’, and after him the see stood empty for nearly three years.[[cite:f22a-anderson-sa]]",
        "## Duncan and the Line of Malcolm",
        "Anderson, setting the Welsh Annals beside the English chroniclers, thought that Owain died soon after Carham, and "
        "that Malcolm, king of Scots, then placed Duncan on the throne of Strathclyde.[[cite:f22a-anderson-sa]] Duncan’s son "
        "was remembered by the English writers as ‘Malcolm, son of the king of the Cumbrians’ when Earl Siward set him up as "
        "king in 1054.[[cite:f22a-anderson-sa]] So the name of the kingdom of the Cumbrians lived on in the title of a "
        "future king of Scots.",
        "## The Stones of Govan",
        "The kings of Owain’s line are remembered best in stone. Govan Old church keeps forty-seven carved stones of the "
        "ninth to eleventh centuries, the age of the kings who ruled from Govan after the Viking siege of Dumbarton Rock in "
        "870. Thirty-one of them are on show inside the church: cross-shafts and cross-slabs, a carved sarcophagus and five "
        "great hogback stones.[[cite:g43-gla-govan]]",
        "The carvings mark the centuries when Govan became the place where the kings of Strathclyde gave their patronage and "
        "were laid to rest, and the church seems to have stood at the political heart of the kingdom of Ystrad Clud. They "
        "were carved in the centuries of Owain Foel and the kings before him, and they still stand beside the Clyde, where "
        "the last of the Men of the North held their kingdom.[[cite:g43-gla-govan]]",
    ],
    cy=[
        "## Y brenhinoedd o’i flaen",
        "Nid Carham oedd y tro cyntaf i frenin Clud orymdeithio ochr yn ochr â brenin y Sgotiaid. Yn 934, medd Symeon o "
        "Durham, gyrrodd Athelstan, brenin y Saeson, ar ffo ‘Owen, brenin y Cumbriaid, a Constantin, brenin y Sgotiaid’. Dair "
        "blynedd wedyn, yn y frwydr fawr a eilw Symeon yn Wendun, safodd Constantin a brenin y Cumbriaid gyda’i gilydd eto, "
        "â’u holl lu, gydag Olaf a’i chwe chant a phymtheg o longau. Dywed un copi o’r cronicl Saesneg i bum brenin a saith iarll gael eu lladd yno.[[cite:f22a-anderson-sa]]",
        "Galwai’r ysgrifenwyr Saesneg bobl Owain wrth sawl enw: Brythoniaid, Cumbriaid, Cymry Ystrad Clud. Fel y nododd yr "
        "hanesydd Alan Anderson, nid yw Cymry Ystrad Clud bob amser yn hawdd eu gwahaniaethu oddi wrth y Cymry ymhellach i’r "
        "de, gan mai Brythoniaid y gelwid y ddau.[[cite:f22a-anderson-sa]] Enwir brenin arall ar Glud, Malcolm, ‘brenin y "
        "Cumbriaid’, ymhlith y brenhinoedd a ddaeth i gyfarfod â’r Brenin Edgar yng Nghaer, a nododd Anderson mai Dyfnwal fab "
        "Owain oedd brenin Ystrad Clud yn y blynyddoedd hynny.[[cite:f22a-anderson-sa]]",
        "## Y gost i bobl Cuthbert",
        "I’r bobl rhwng afon Tees ac afon Tweed, cofid dydd Carham fel trychineb. Dywed Annales Dunelmenses i bron holl bobl "
        "Sant Cuthbert drengi yno, ac yn eu plith ddeunaw offeiriad a aethai gyda’r fyddin i’r rhyfel. Pan glywodd Aldhun, "
        "esgob Durham, am y lladdfa, medd yr annal, rhoes angau ben ar ei alar a’i fywyd, ac wedi ei farw bu’r esgobaeth yn "
        "wag am bron dair blynedd.[[cite:f22a-anderson-sa]]",
        "## Duncan a llinach Malcolm",
        "Gan osod Annales Cambriae ochr yn ochr â’r croniclwyr Saesneg, tybiai Anderson i Owain farw yn fuan wedi Carham, ac "
        "i Malcolm, brenin y Sgotiaid, osod Duncan wedyn ar orsedd Ystrad Clud.[[cite:f22a-anderson-sa]] Cofid mab Duncan gan "
        "yr ysgrifenwyr Saesneg fel ‘Malcolm, mab brenin y Cumbriaid’ pan osododd yr Iarll Siward ef yn frenin yn "
        "1054.[[cite:f22a-anderson-sa]] Felly bu enw teyrnas y Cumbriaid fyw yn nheitl un a fyddai’n frenin y Sgotiaid.",
        "## Meini Govan",
        "Mewn carreg y cofir brenhinoedd llinach Owain orau. Yn hen eglwys Govan cedwir saith ar ddeugain o feini cerfiedig "
        "o’r nawfed hyd yr unfed ganrif ar ddeg, oes y brenhinoedd a deyrnasai o Govan wedi gwarchae’r Llychlynwyr ar Graig "
        "Dumbarton yn 870 OC. Mae un ar ddeg ar hugain ohonynt i’w gweld yn yr eglwys: siafftiau croes a chroesfeini, arch "
        "faen gerfiedig a phum maen cefngrwm mawr.[[cite:g43-gla-govan]]",
        "Mae’r cerfiadau’n nodi’r canrifoedd pan ddaeth Govan yn fan lle rhoddai brenhinoedd Ystrad Clud eu nawdd ac y’u "
        "rhoddid i orwedd, ac mae’n debyg mai’r eglwys oedd calon wleidyddol teyrnas Ystrad Clud. Fe’u cerfiwyd yng "
        "nghanrifoedd Owain Foel a’r brenhinoedd o’i flaen, ac maent yn sefyll o hyd ar lan Clud, lle cadwodd yr olaf o Wŷr "
        "y Gogledd eu teyrnas.[[cite:g43-gla-govan]]",
    ],
)

# ---- Rhys ap Thomas
ADD["person:rhys-ap-thomas"] = dict(
    en=[
        "## The Tomb at St Peter’s",
        "That tomb is one of the treasures of Carmarthen. It was brought to St Peter’s Church in the sixteenth century, after "
        "the friary of the Grey Friars was dissolved. In 1865–6 it was moved again and much restored by Field of London, and "
        "in 1886, when the organ was set in its place in the chancel, the tomb was moved to the south aisle, where it stands "
        "today.[[cite:f22a-cadw-stpeter]]",
        "Sir Rhys lies on a tomb chest of the sixteenth century, once brightly coloured. His effigy is complete: he is in "
        "armour, with a dog at his feet and his helm beneath his head. Beside him lies the figure of his wife, though it seems "
        "not to have been made for this tomb, for it is too small. Carved figures stand under canopies along the sides of the "
        "chest, and at its east end a blind traceried rose bears a coat of arms. Cadw counts the monuments of St Peter’s the "
        "most extensive collection of church monuments in south-west Wales, some of them of the highest "
        "quality.[[cite:f22a-cadw-stpeter]]",
        "## Two Marriages",
        "Sir Rhys married twice. His first wife was Eva, daughter of Henri ap Gwilym of Cwrt Henri, and his second was Janet, "
        "daughter of Thomas Mathew of Radyr, the widow of Thomas Stradling of St Donat’s. Janet died at Picton Castle in 1535, "
        "and like her husband she was buried at the Grey Friars in Carmarthen. His estates, though not his offices, passed to "
        "his grandson, Rhys ap Gruffydd.[[cite:f22a-dwb-rhys]]",
        "## The King’s Man to the Last",
        "Long before those last years at Carew, Sir Rhys had stood by the king in every danger. Even in the reign of Edward "
        "IV, when caution was needed, he had raised a local force, though the tradition of his family was for "
        "Lancaster.[[cite:f22a-dwb-rhys]]",
        "After Bosworth he was at the king’s side again and again. Besides Stoke and Blackheath, he took part in the "
        "expedition against Boulogne in October 1492, and in September 1497 he was present when the pretender Perkin Warbeck "
        "surrendered at Beaulieu Abbey. For these and other services he was made a Knight of the Garter on 22 April 1505, and "
        "the great tournament at Carew was held to celebrate that honour.[[cite:f22a-dwb-rhys]]",
        "## The Story of His Life",
        "The Tudor chroniclers mention Sir Rhys again and again, and Francis Bacon wrote of him in his history of the reign of "
        "Henry VII. Early in the seventeenth century an unknown writer set down a long life of him, which was printed in the "
        "Cambrian Register in 1796, and Richard Fenton gave long extracts from it in his Historical Tour through Pembrokeshire "
        "in 1811.[[cite:f22a-dwb-rhys]]",
        "J. F. Rees, who wrote his life for the Dictionary of Welsh Biography, warned that this old biography holds much that "
        "must be taken with some reserve.[[cite:f22a-dwb-rhys]] Between them, the chronicles, the poets and the stones of "
        "Carew and Carmarthen keep the story of the man who brought the men of the Tywi valley to Bosworth.",
    ],
    cy=[
        "## Y beddrod yn San Pedr",
        "Mae’r beddrod hwnnw’n un o drysorau Caerfyrddin. Fe’i dygwyd i Eglwys San Pedr yn yr unfed ganrif ar bymtheg, wedi "
        "diddymu brodordy’r Brodyr Llwydion. Yn 1865–6 fe’i symudwyd eto a’i adfer yn helaeth gan Field o Lundain, ac yn "
        "1886, pan osodwyd yr organ yn ei le yn y gangell, symudwyd y beddrod i’r eil ddeheuol, lle mae heddiw.[[cite:f22a-cadw-stpeter]]",
        "Gorwedd Syr Rhys ar gist feddrod o’r unfed ganrif ar bymtheg a fu unwaith yn lliwgar. Mae ei ddelw’n gyflawn: mae "
        "mewn arfwisg, gyda chi wrth ei draed a’i helm dan ei ben. Wrth ei ochr gorwedd delw ei wraig, er nad i’r beddrod hwn "
        "y’i gwnaed, mae’n debyg, gan ei bod yn rhy fach. Saif ffigurau cerfiedig dan ganopïau ar hyd ochrau’r gist, ac ar ei "
        "phen dwyreiniol mae rhosyn â thresi dall yn dwyn arfbais. Mae Cadw yn cyfrif cofebion San Pedr yn gasgliad helaethaf "
        "o gofebion eglwysig de-orllewin Cymru, a rhai ohonynt o’r safon uchaf.[[cite:f22a-cadw-stpeter]]",
        "## Dwy briodas",
        "Priododd Syr Rhys ddwywaith. Ei wraig gyntaf oedd Efa, merch Henri ap Gwilym o Gwrt Henri, a’i ail oedd Siân (Janet), "
        "merch Thomas Mathew o Radur, gweddw Thomas Stradling o Sain Dunwyd. Bu Siân farw yng Nghastell Pictwn yn 1535, ac fel "
        "ei gŵr fe’i claddwyd yn y Brodyr Llwydion yng Nghaerfyrddin. Aeth ei ystadau, ond nid ei swyddi, i’w ŵyr, Rhys ap "
        "Gruffudd.[[cite:f22a-dwb-rhys]]",
        "## Gŵr y brenin hyd y diwedd",
        "Ymhell cyn y blynyddoedd olaf hynny yng Nghaeriw, bu Syr Rhys yn gefn i’r brenin ym mhob perygl. Hyd yn oed yn "
        "nheyrnasiad Edward IV, pan oedd angen pwyll, codasai lu lleol, er mai dros Lancaster y safai traddodiad ei "
        "deulu.[[cite:f22a-dwb-rhys]]",
        "Wedi Bosworth bu wrth ochr y brenin dro ar ôl tro. Yn ogystal â Stoke a Blackheath, bu yn yr ymgyrch yn erbyn Boulogne "
        "yn Hydref 1492, ac ym Medi 1497 roedd yn bresennol pan ildiodd yr hawliwr Perkin Warbeck yn Abaty Beaulieu. Am y "
        "gwasanaeth hwn a rhagor fe’i gwnaed yn Farchog y Gardas ar 22 Ebrill 1505, a chynhaliwyd y twrnamaint mawr yng "
        "Nghaeriw i ddathlu’r anrhydedd hwnnw.[[cite:f22a-dwb-rhys]]",
        "## Hanes ei fywyd",
        "Mae croniclwyr oes y Tuduriaid yn sôn am Syr Rhys dro ar ôl tro, ac ysgrifennodd Francis Bacon amdano yn ei hanes am "
        "deyrnasiad Harri VII. Yn gynnar yn yr ail ganrif ar bymtheg ysgrifennodd awdur anhysbys fuchedd hir iddo, a "
        "argraffwyd yn y Cambrian Register yn 1796, a rhoes Richard Fenton ddarnau hir ohoni yn ei Historical Tour through "
        "Pembrokeshire yn 1811.[[cite:f22a-dwb-rhys]]",
        "Rhybuddiodd J. F. Rees, a ysgrifennodd ei hanes i’r Bywgraffiadur Cymreig, fod llawer yn yr hen fuchedd honno i’w "
        "gymryd gyda pheth amheuaeth.[[cite:f22a-dwb-rhys]] Rhyngddynt, mae’r croniclau, y beirdd a meini Caeriw a "
        "Chaerfyrddin yn cadw hanes y gŵr a ddug wŷr dyffryn Tywi i Bosworth.",
    ],
)

# ---- Hugh Owen Thomas
ADD["person:hugh-owen-thomas"] = dict(
    en=[
        "## The Family Behind Him",
        "That calling ran deep in his family. Evan Thomas’s son, Richard Evans of Cilmaenan in Llanfaethlu, also known as "
        "Richard ap Evan, practised bone-setting with success and had the same austere and conscientious nature as his "
        "father. The poet Ebenezer Thomas, Eben Fardd, was a relative of the family. He and Hugh’s father were in constant "
        "touch and closely resembled each other, and Eben Fardd wrote a marwnad, an elegy, in memory of Richard "
        "Evans.[[cite:f22a-dwb-hot]]",
        "Hugh’s father, the second Evan Thomas, practised from 72 Great Crosshall Street in Liverpool. He set dislocations by "
        "slow traction and used a pulley to set broken bones. His wife Jane was the sister of Dr Owen Roberts of St Asaph, who "
        "took all five of their sons in turn as apprentices before they went on to the medical schools. Evan retired in 1863 "
        "to Bryn Eglwys, Llanfwrog, in Anglesey, and died there in 1884.[[cite:f22a-dwb-hot]]",
        "## Rest, Enforced and Prolonged",
        "From that family tradition Hugh drew his great principle. He held that rest was the heart of healing, that no one "
        "could have too much of it, and that it must be ‘enforced, uninterrupted and prolonged’. He did little open surgery: "
        "his genius was in the design and use of splints. In him the learning of the universities met the old skill of the meddygon esgyrn, for he was the heir of three generations of them.[[cite:f22a-litfl-hot]]",
        "His knee splint was first used about 1865 to treat diseases of the knee, such as tuberculosis, by long rest and "
        "keeping the joint still, and only later for broken bones of the leg. He also gave his name to the Thomas test of "
        "1875, a way of finding a hip that cannot straighten, to the Thomas wrench, and to the Thomas collar, used to treat "
        "tuberculosis of the neck.[[cite:f22a-litfl-hot]]",
        "## Robert Jones at Nelson Street",
        "In 1873 his nephew, the young Robert Jones, came to Nelson Street as an apprentice, and later became his "
        "assistant.[[cite:f22a-litfl-hot]] Hugh worked on his own, and could not be persuaded to set out his teaching at "
        "scientific meetings, so that his work was little known in his lifetime. It was Jones who brought it before the "
        "whole profession.[[cite:f22a-dwb-hot]]",
        "Jones carried what he had learned there all his life. In 1919 he wrote that for fractures of the middle and lower thigh, or "
        "of the knee and the upper shin, there was no support to compare with a Thomas knee splint.[[cite:f22a-litfl-hot]]",
        "## A Man of Indomitable Spirit",
        "Those who knew Hugh Owen Thomas remembered a slight, dark man, well under middle height at five feet three inches, "
        "but of indomitable spirit and boundless power of work. Sir Arthur Keith wrote of him in 1919: ‘His profession was his "
        "hobby, and in his hobby he included the art of healing in its widest scope.’[[cite:f22a-litfl-hot]] The boy from "
        "Bodedern had carried the skill of the bone-setters of Môn into the hospitals of the world.",
    ],
    cy=[
        "## Y teulu y tu ôl iddo",
        "Roedd y gelfyddyd honno’n ddwfn yn ei deulu. Bu mab Evan Thomas, Richard Evans o Gilmaenan yn Llanfaethlu, a elwid "
        "hefyd yn Richard ap Evan, yn feddyg esgyrn llwyddiannus, ac roedd ganddo’r un natur lem a chydwybodol â’i dad. Roedd "
        "y bardd Ebenezer Thomas, Eben Fardd, yn perthyn i’r teulu. Roedd ef a thad Hugh mewn cysylltiad cyson ac yn debyg "
        "iawn i’w gilydd, a chanodd Eben Fardd farwnad er cof am Richard Evans.[[cite:f22a-dwb-hot]]",
        "Bu tad Hugh, yr ail Evan Thomas, yn ymarfer o 72 Great Crosshall Street yn Lerpwl. Gosodai gymalau a aethai o’u lle "
        "drwy eu tynnu’n araf, a defnyddiai bwli i osod esgyrn wedi torri. Roedd ei wraig Jane yn chwaer i Dr Owen Roberts, "
        "Llanelwy, a gymerodd bob un o’u pum mab yn ei dro yn brentis cyn iddynt fynd i’r ysgolion meddygol. Ymddeolodd Evan "
        "yn 1863 i Fryn Eglwys, Llanfwrog, ym Môn, a bu farw yno yn 1884.[[cite:f22a-dwb-hot]]",
        "## Gorffwys, wedi ei orfodi a’i estyn",
        "O draddodiad y teulu y tynnodd Hugh ei egwyddor fawr. Credai mai gorffwys oedd calon iacháu, na allai neb gael gormod "
        "ohono, a bod rhaid iddo fod yn ‘enforced, uninterrupted and prolonged’, wedi ei orfodi, yn ddi-dor ac yn hir. Ychydig "
        "o lawdriniaeth agored a wnâi: yng nghynllun a defnydd sblintiau yr oedd ei athrylith. Ynddo ef cyfarfu dysg y prifysgolion â hen ddawn y meddygon esgyrn, oherwydd roedd yn etifedd tair cenhedlaeth ohonynt.[[cite:f22a-litfl-hot]]",
        "Defnyddiwyd ei sblint pen-glin gyntaf tua 1865 i drin clefydau’r pen-glin, fel y diciâu, drwy orffwys hir a chadw’r "
        "cymal yn llonydd, a dim ond wedyn at esgyrn y goes wedi torri. Rhoes ei enw hefyd i brawf Thomas yn 1875, ffordd o "
        "ganfod clun na all sythu, i dyndro Thomas, ac i goler Thomas, a ddefnyddid i drin diciâu’r gwddf.[[cite:f22a-litfl-hot]]",
        "## Robert Jones yn Nelson Street",
        "Yn 1873 daeth ei nai, y Robert Jones ifanc, i Nelson Street yn brentis, ac wedyn daeth yn gynorthwywr "
        "iddo.[[cite:f22a-litfl-hot]] Gweithiai Hugh ar ei ben ei hun, ac ni ellid ei berswadio i osod ei ddysgeidiaeth "
        "gerbron cyfarfodydd gwyddonol, fel mai prin yr adwaenid ei waith yn ystod ei oes. Robert Jones a’i dug gerbron y "
        "proffesiwn cyfan.[[cite:f22a-dwb-hot]]",
        "Nid anghofiodd Jones yr hyn a ddysgodd yno. Yn 1919 ysgrifennodd nad oedd dim i’w gymharu â sblint pen-glin Thomas at "
        "doriadau yn rhan ganol ac isaf y forddwyd, neu yn y pen-glin a rhan uchaf y grimog.[[cite:f22a-litfl-hot]]",
        "## Gŵr o ysbryd di-ildio",
        "Cofiai’r rhai a adwaenai Hugh Owen Thomas ŵr main, tywyll, ymhell dan y taldra cyffredin, yn bum troedfedd a thair "
        "modfedd, ond o ysbryd di-ildio a gallu diderfyn i weithio. Ysgrifennodd Syr Arthur Keith amdano yn 1919: ‘His "
        "profession was his hobby, and in his hobby he included the art of healing in its widest scope.’[[cite:f22a-litfl-hot]] "
        "Roedd y bachgen o Fodedern wedi cario dawn meddygon esgyrn Môn i ysbytai’r byd.",
    ],
)

# ---- John Frost
ADD["person:john-frost"] = dict(
    en=[
        "## The Morning at the Westgate",
        "The men who marched to Newport that morning paid a heavy price. Gwent Archives records that shots were fired, though "
        "who fired first is not altogether clear, and that a brief, bloody battle broke out. In thirty minutes some "
        "twenty-two were killed, and ten of them were buried at St Woolos. More than fifty were injured, and they were "
        "treated at the Newport Workhouse.[[cite:nr-gwent-chartism]]",
        "The hotel they marched on still stands, though not as they saw it. The Westgate was rebuilt in 1887 by the architect "
        "E. A. Lansdowne in the French Renaissance style, but it keeps in its entrance the Regency porch of the older hotel, "
        "and there has been a hotel on or near the spot since 1709.[[cite:g72-cadw-westgate]]",
        "## The Court at Monmouth",
        "The trial that followed was held in the Shire Hall at Monmouth. Built in 1724, probably to the design of Philip "
        "Fisher of Bristol, who was then only twenty-two, the hall had a statue of Henry V added to its front in 1792, and "
        "its court room was the scene of the trial of the Chartists who had marched on Newport.[[cite:t3c-cadw-monshirehall]] "
        "The Princess Royal has opened the restored Shire Hall, whose courtroom is where Frost and his friends were "
        "condemned to death for high treason in 1840.[[cite:g09-bbc-shirehall]]",
        "## Companions in Exile",
        "Frost did not go to the far side of the world alone. Zephaniah Williams, who led the men of the Ebbw Vale column, was "
        "a native of Argoed in Bedwellty, a master collier at Blaina who kept the Royal Oak Inn there, where the local Working "
        "Men’s Association met. In Tasmania he won his ticket of leave, discovered coal on the island and in time made a "
        "considerable fortune. His wife Joan and his daughter Rhoda joined him in 1854, and he died at Launceston on 8 May "
        "1874.[[cite:f13b-dwb-zephaniah]] His son Llewellyn, who stayed in Wales, won fame as a harpist, known as ‘Pencerdd y "
        "De’.[[cite:f13b-dwb-zephaniah]]",
        "## Remembered in Bronze",
        "Newport still honours them. In 1991 groups of bronze figures by Christopher Kelly, showing scenes from the "
        "rising, were set up in front of the Westgate Hotel, in memory of the several thousand men John Frost led to Newport "
        "for the People’s Charter, and of the more than twenty who were shot dead.[[cite:g72-coflein-chartistmonument]]",
        "Up the valley, at Blackwood, where Frost’s own column set out, a great cable-stayed bridge built by Arup for the "
        "Sirhowy Enterprise Way was named the Chartist Bridge, for the area’s link with the rising. It opened to traffic on "
        "23 December 2005.[[cite:g09-coflein-chartistbridge]]",
        "## The Charter Lives On",
        "The cause did not die at the Westgate. When Parliament rejected the Chartist petition there was rioting across "
        "Britain, and at Llanidloes the Chartists held the town for about a week.[[cite:wl-hwb-chartism]] They brought their "
        "petitions to Parliament in 1839, 1842 and 1848, the last said to carry six million names, and later in the century "
        "many Chartist ideas were taken into the Reform Acts of 1867 and 1884.[[cite:g47-tna-chartism]] The draper of Newport "
        "who was sent to the far side of the world for the Charter had asked for things that the law of the land would one "
        "day grant.",
    ],
    cy=[
        "## Y bore wrth y Westgate",
        "Talodd y dynion a orymdeithiodd i Gasnewydd y bore hwnnw bris trwm. Cofnoda Archifau Gwent i ergydion gael eu tanio, "
        "er nad yw’n gwbl eglur pwy a daniodd gyntaf, ac i frwydr fer, waedlyd dorri allan. Mewn hanner awr lladdwyd tua dau "
        "ar hugain, a chladdwyd deg ohonynt yn Sant Gwynllyw. Anafwyd mwy na hanner cant, a chawsant eu trin yn Nhloty "
        "Casnewydd.[[cite:nr-gwent-chartism]]",
        "Mae’r gwesty y gorymdeithiasant arno yn sefyll o hyd, er nad fel y gwelsant hwy ef. Ailgodwyd y Westgate yn 1887 gan y "
        "pensaer E. A. Lansdowne yn null y Dadeni Ffrengig, ond mae’n cadw yn ei fynedfa gyntedd Rhaglywiaethol yr hen westy, "
        "a bu gwesty ar y fan neu’n agos ati er 1709.[[cite:g72-cadw-westgate]]",
        "## Y llys yn Nhrefynwy",
        "Cynhaliwyd yr achos a ddilynodd yn Neuadd y Sir yn Nhrefynwy. Codwyd y neuadd yn 1724, yn ôl pob tebyg i gynllun "
        "Philip Fisher o Fryste, nad oedd ond dwy ar hugain oed ar y pryd; ychwanegwyd cerflun o Harri V at ei blaen yn 1792, "
        "a’i hystafell llys fu lleoliad achos y Siartwyr a orymdeithiodd ar Gasnewydd.[[cite:t3c-cadw-monshirehall]] Mae’r "
        "Dywysoges Frenhinol wedi agor Neuadd y Sir ar ei newydd wedd, ac yn ei hystafell llys y condemniwyd Frost a’i "
        "gyfeillion i farwolaeth am uchel frad yn 1840.[[cite:g09-bbc-shirehall]]",
        "## Cymdeithion yn yr alltudiaeth",
        "Nid ar ei ben ei hun yr aeth Frost i ben draw’r byd. Brodor o Argoed ym Medwellte oedd Zephaniah Williams, a arweiniai "
        "golofn Glynebwy; meistr-löwr yn Blaenau ydoedd a gadwai’r Royal Oak yno, lle cyfarfyddai Cymdeithas y Gweithwyr leol. "
        "Yn Tasmania enillodd ei ‘ticket of leave’, darganfu lo ar yr ynys a gwnaeth ffortiwn sylweddol ymhen amser. Ymunodd "
        "ei wraig Joan a’i ferch Rhoda ag ef yn 1854, a bu farw yn Launceston ar 8 Mai 1874.[[cite:f13b-dwb-zephaniah]] Daeth "
        "ei fab Llewellyn, a arhosodd yng Nghymru, yn delynor enwog, a adwaenid fel ‘Pencerdd y De’.[[cite:f13b-dwb-zephaniah]]",
        "## Eu cofio mewn efydd",
        "Nid yw Casnewydd wedi eu hanghofio. Yn 1991 gosodwyd grwpiau o ffigurau efydd gan Christopher Kelly, yn dangos "
        "golygfeydd o’r gwrthryfel, o flaen Gwesty’r Westgate, er cof am y miloedd o ddynion a arweiniodd John Frost i "
        "Gasnewydd dros Siarter y Bobl, ac am y mwy nag ugain a saethwyd yn farw.[[cite:g72-coflein-chartistmonument]]",
        "I fyny’r cwm, yn y Coed-duon, lle cychwynnodd colofn Frost ei hun, enwyd pont fawr a gynhelir gan geblau, a godwyd "
        "gan Arup ar gyfer Ffordd Fenter Sirhywi, yn Bont y Siartwyr, am gysylltiad yr ardal â’r gwrthryfel. Agorodd i "
        "draffig ar 23 Rhagfyr 2005.[[cite:g09-coflein-chartistbridge]]",
        "## Y Siarter yn fyw",
        "Ni fu farw’r achos wrth y Westgate. Pan wrthododd y Senedd ddeiseb y Siartwyr bu terfysg ar draws Prydain, ac yn "
        "Llanidloes daliodd y Siartwyr y dref am tua wythnos.[[cite:wl-hwb-chartism]] Dygasant eu deisebau i’r Senedd yn 1839, "
        "1842 a 1848, a dywedir bod chwe miliwn o enwau ar yr olaf, ac yn ddiweddarach yn y ganrif cymerwyd llawer o syniadau’r "
        "Siartwyr i Ddeddfau Diwygio 1867 a 1884.[[cite:g47-tna-chartism]] Roedd y dilledydd o Gasnewydd a anfonwyd i ben "
        "draw’r byd dros y Siarter wedi gofyn am bethau y byddai cyfraith y wlad yn eu caniatáu ryw ddydd.",
    ],
)


# ---- Padarn
ADD["person:padarn"] = dict(
    en=[
        "## The Eagle and the Cloth",
        "The churches that carry his name keep the memory of a man whose Life begins far away, in Armorica. It says that "
        "Padarn was the son of Petran and Guean, of noble birth, and that Petran left his wife and child to take up the "
        "religious life in Britain, and from there went on to Ireland.[[cite:f22a-lbs-padarn]]",
        "One day, the Life tells, his mother laid in the window the cloth meant for a garment for her boy, and an eagle swooped "
        "down, carried it off and lined its nest with it. A year later the cloth was found again, unharmed, and it was made "
        "into his garment after all.[[cite:f22a-lbs-padarn]]",
        "When he was grown, Padarn set out to find his father. He came to Britain with his company and became the head of a "
        "monastery of 847 monks, and then he crossed to Ireland, where he found his father and made peace between two kings "
        "who were at war.[[cite:f22a-lbs-padarn]]",
        "## A Family of Saints",
        "The Welsh genealogies give his father’s name as Pedrwn, the Petran of the Life. Pedrwn was a brother of Amwn Ddu and "
        "of Umbrafel, and of Gwen Teirbron, the mother of Saint Cadfan, so that Padarn and Cadfan were cousins.[[cite:f22a-lbs-padarn]]",
        "The Life names his own disciples too. To Samson, Guinnius, Guipper and Nimannauc he gave the churches he founded in "
        "Ceredigion, Ceretica in the Latin of the Life.[[cite:f22a-lbs-padarn]]",
        "## The Three Churches",
        "Padarn spent twenty-one years in Wales, the Life says, and ruled over three churches, seven years in each. The first "
        "had been called the Plain of Heli, but when he settled there it became the chief church of Padarn. The second, "
        "further inland, was called Agam’s Cross, where he overcame Maelgwn’s stewards, Graban and Terillan, and the third was "
        "the place of his solitary retreat. Agam’s Cross has been identified with Llangorwen.[[cite:f22a-lbs-padarn]]",
        "Then Caradog Freichfras, whose rule reached across the sea into Letavia, came to ask Padarn to go to the Bretons as "
        "their teacher, and he promised that no one would meddle with Padarn’s foundations in Wales while he was "
        "away.[[cite:f22a-lbs-padarn]]",
        "## The Gift of Eithir",
        "The Life ends with a gift that brings the story home to Llanbadarn. While the three saints were at Jerusalem, it says, "
        "the southern kingdoms were placed in their care: Padarn received the kingdom of Seisyll, Dewi that of Rhain and "
        "Teilo that of Morgant.[[cite:f22a-lbs-padarn]]",
        "Then one of Padarn’s servants, who had gone into the woods, was killed, and the killers proved to be the servants of "
        "the governor, Eithir son of Arthat. As a blood-fine Eithir granted Padarn land between two rivers, the Rheidol and "
        "the Paith, down to the sea, and Padarn promised him an honoured grave in the cemetery of his church.[[cite:f22a-lbs-padarn]]",
        "The names are still in the land. Lan Eithyr, on the Mynach above Devil’s Bridge, keeps the governor’s name, and the "
        "Paith joins the Ystwyth at Rhyd-y-felin, a little way from Aberystwyth, within sight of the great church where "
        "Padarn’s memory has lasted fourteen centuries.[[cite:f22a-lbs-padarn]]",
    ],
    cy=[
        "## Yr eryr a’r brethyn",
        "Mae’r eglwysi sy’n dwyn ei enw yn cadw cof am ŵr y mae ei Fuchedd yn dechrau ymhell i ffwrdd, yn Armorica. Dywed mai "
        "mab Petran a Guean oedd Padarn, o dras uchel, ac i Petran adael ei wraig a’i blentyn i ddilyn y bywyd crefyddol ym "
        "Mhrydain, ac oddi yno fynd ymlaen i Iwerddon.[[cite:f22a-lbs-padarn]]",
        "Un diwrnod, medd y Fuchedd, gosododd ei fam yn y ffenestr y brethyn a fwriadwyd yn wisg i’w bachgen, a disgynnodd eryr, "
        "ei gipio a’i roi’n leinin i’w nyth. Flwyddyn yn ddiweddarach cafwyd y brethyn eto, yn ddianaf, a gwnaed ef yn wisg "
        "iddo wedi’r cyfan.[[cite:f22a-lbs-padarn]]",
        "Wedi iddo dyfu, aeth Padarn i chwilio am ei dad. Daeth i Brydain gyda’i fintai a dod yn ben ar fynachlog o 847 o "
        "fynachod, ac yna croesodd i Iwerddon, lle cafodd hyd i’w dad a gwneud heddwch rhwng dau frenin a oedd yn "
        "rhyfela.[[cite:f22a-lbs-padarn]]",
        "## Teulu o saint",
        "Mae’r achau Cymreig yn rhoi enw ei dad fel Pedrwn, Petran y Fuchedd. Brawd oedd Pedrwn i Amwn Ddu ac i Umbrafel, ac i "
        "Wen Teirbron, mam Sant Cadfan, fel mai cefndryd oedd Padarn a Chadfan.[[cite:f22a-lbs-padarn]]",
        "Mae’r Fuchedd yn enwi ei ddisgyblion ei hun hefyd. I Samson, Guinnius, Guipper a Nimannauc y rhoddodd yr eglwysi a "
        "sefydlodd yng Ngheredigion, Ceretica yn Lladin y Fuchedd.[[cite:f22a-lbs-padarn]]",
        "## Y tair eglwys",
        "Bu Padarn un mlynedd ar hugain yng Nghymru, medd y Fuchedd, a bu’n llywodraethu tair eglwys, saith mlynedd ym mhob un. "
        "Maes Heli oedd enw’r gyntaf, ond wedi iddo ymsefydlu yno daeth yn brif eglwys Padarn. Croes Agam oedd enw’r ail, "
        "ymhellach i’r tir, lle gorchfygodd stiwardiaid Maelgwn, Graban a Terillan, a’r drydedd oedd man ei encil unig. "
        "Uniaethwyd Croes Agam â Llangorwen.[[cite:f22a-lbs-padarn]]",
        "Yna daeth Caradog Freichfras, yr ymestynnai ei awdurdod dros y môr i Lydaw, i ofyn i Badarn fynd at y Llydawiaid yn "
        "athro iddynt, gan addo na fyddai neb yn ymyrryd â sefydliadau Padarn yng Nghymru tra byddai i "
        "ffwrdd.[[cite:f22a-lbs-padarn]]",
        "## Rhodd Eithir",
        "Daw’r Fuchedd i ben â rhodd sy’n dod â’r hanes adref i Lanbadarn. Tra oedd y tri sant yn Jerwsalem, meddai, rhoddwyd "
        "teyrnasoedd y de yn eu gofal: cafodd Padarn deyrnas Seisyll, Dewi deyrnas Rhain a Teilo deyrnas "
        "Morgant.[[cite:f22a-lbs-padarn]]",
        "Yna lladdwyd un o weision Padarn a aethai i’r coed, a gwelwyd mai gweision y llywodraethwr, Eithir fab Arthat, oedd y "
        "lladdwyr. Yn alanas rhoddodd Eithir dir i Badarn rhwng dwy afon, Rheidol a Phaith, hyd at y môr, ac addawodd Padarn "
        "fedd anrhydeddus iddo ym mynwent ei eglwys.[[cite:f22a-lbs-padarn]]",
        "Mae’r enwau yn y tir o hyd. Mae Lan Eithyr, ar y Mynach uwchlaw Pontarfynach, yn cadw enw’r llywodraethwr, ac mae "
        "Paith yn ymuno ag Ystwyth yn Rhyd-y-felin, heb fod ymhell o Aberystwyth, o fewn golwg i’r eglwys fawr lle parhaodd "
        "cof Padarn am bedair canrif ar ddeg.[[cite:f22a-lbs-padarn]]",
    ],
)

# ---- The slaughter of the Severn
ADD["battle:severn632"] = dict(
    en=[
        "## The House of Cadfan",
        "The king whose wars stand behind the slaughter of the Severn came of the royal line of Gwynedd. Cadwallon was the son "
        "of Cadfan ap Iago, and his mother is said to have been Tandreg, or Afandreg, daughter of Cynan Garwyn of "
        "Powys.[[cite:f22a-wcd-cadwallon]]",
        "His father’s memory is kept in stone. In the church of Llangadwaladr in Anglesey is a stone like a coffin-lid, once "
        "the lintel of the south door, which bears the words CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM: King "
        "Cadfan, wisest and most renowned of all kings. The inscription is of the seventh century and could date from "
        "Cadfan’s own time. The Life of Saint Beuno remembers Cadfan as a king who gave Beuno much land, and the Welsh Annals record that his father Iago died in the same year as the battle of Chester.[[cite:f22a-wcd-cadwallon]]",
        "## Exile and Return",
        "Before the fighting on the Severn, Cadwallon had known the worst. Edwin invaded north Wales and blockaded him on Ynys "
        "Lannog, Puffin Island, off the coast of Anglesey, and Bede says that Edwin brought the Mevanian islands, by which he "
        "meant Man and Môn, under his rule.[[cite:f22a-wcd-cadwallon]]",
        "But Cadwallon escaped to Ireland. A triad says that all the time he was there his war-band never asked anything of "
        "him, lest they should be made to leave him, and so they are counted among the Three Faithful War-Bands of the Island "
        "of Britain.[[cite:f22a-wcd-cadwallon]]",
        "A prophetic poem in the Book of Taliesin remembers his homecoming. In the English of Rachel Bromwich it runs: ‘When "
        "Cadwallon came across the Irish Sea, He established his court again in Ardd Nefon.’ The triad has him stay in Ireland seven years, but Bartrum notes that "
        "he was back in Wales in or before 633, ready for the battles that Welsh tradition remembers.[[cite:f22a-wcd-cadwallon]]",
        "## Camps on the Severn",
        "The Red Book poem that names Digoll names the Severn too. Another of its stanzas sings of ‘the camp of Cadwallon on "
        "the Severn, and on the other side of the river Dygen, almost burning Meigen’.[[cite:f22a-wcd-cadwallon]]",
        "Bartrum notes that Meigen was a place near Welshpool, which agrees with the poem, while the great battle of "
        "Haethfelth, where Edwin fell, was probably at Hatfield Chase in Yorkshire. He thought that the Historia Brittonum, "
        "and the Welsh Annals after it, had given the name of one of Cadwallon’s battles on the Severn to his great victory "
        "over Edwin.[[cite:f22a-wcd-cadwallon]]",
        "So the river that the triad says was defiled from its source to its mouth was the stage of Cadwallon’s fight for his "
        "kingdom, from the Long Mountain above Welshpool to the fields of Meigen. In 633, with Penda of Mercia beside him, he "
        "met Edwin at Haethfelth, and there, Bede says, Edwin was slain and his army destroyed or "
        "scattered.[[cite:f22a-wcd-cadwallon]] The annal that remembers the slaughter on the Severn remembers Idris too, whose "
        "name the mountain of Meirionnydd still keeps.",
    ],
    cy=[
        "## Tŷ Cadfan",
        "O linach frenhinol Gwynedd y daeth y brenin y mae ei ryfeloedd y tu ôl i Waith Hafren. Mab Cadfan ap Iago oedd "
        "Cadwallon, a’i fam, meddir, oedd Tandreg, neu Afandreg, merch Cynan Garwyn o Bowys.[[cite:f22a-wcd-cadwallon]]",
        "Cedwir cof ei dad mewn carreg. Yn eglwys Llangadwaladr ym Môn mae carreg debyg i gaead arch, a fu unwaith yn gapan "
        "drws y de, ac arni’r geiriau CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM: y Brenin Cadfan, doethaf ac "
        "enwocaf o’r holl frenhinoedd. Mae’r arysgrif o’r seithfed ganrif, a gallai berthyn i amser Cadfan ei "
        "hun. Mae Buchedd Sant Beuno yn cofio Cadfan fel brenin a roes lawer o dir i Feuno, a chofnoda Annales Cambriae i’w dad Iago farw yn yr un flwyddyn â brwydr Caer.[[cite:f22a-wcd-cadwallon]]",
        "## Alltudiaeth a dychwelyd",
        "Cyn yr ymladd ar Hafren, roedd Cadwallon wedi profi’r gwaethaf. Goresgynnodd Edwin ogledd Cymru a gwarchae arno ar "
        "Ynys Lannog, Ynys Seiriol, oddi ar arfordir Môn, a dywed Beda i Edwin ddwyn Ynysoedd Mevania, sef Manaw a Môn, dan ei "
        "awdurdod.[[cite:f22a-wcd-cadwallon]]",
        "Ond dihangodd Cadwallon i Iwerddon. Dywed un o’r trioedd na ofynnodd ei osgordd ddim ganddo yr holl amser y bu yno, "
        "rhag iddynt orfod ei adael, ac felly fe’u cyfrifir ymhlith Tri Diwair Deulu Ynys Prydain.[[cite:f22a-wcd-cadwallon]]",
        "Mae cerdd ddarogan yn Llyfr Taliesin yn cofio iddo ddychwelyd: mae’n sôn am Gadwallon yn dod dros Fôr Iwerddon ac yn "
        "sefydlu ei lys eto yn Ardd Nefon. Mae’r triawd yn dweud iddo aros yn Iwerddon saith mlynedd, ond noda Bartrum ei fod yn ôl yng Nghymru yn 633 OC neu cyn hynny, yn barod am y brwydrau y mae "
        "traddodiad Cymru yn eu cofio.[[cite:f22a-wcd-cadwallon]]",
        "## Gwersylloedd ar Hafren",
        "Mae cerdd y Llyfr Coch sy’n enwi Digoll yn enwi Hafren hefyd. Mewn pennill arall mae’n canu am wersyll Cadwallon ar "
        "Hafren, ac ar draws afon Dygen, bron â llosgi Meigen.[[cite:f22a-wcd-cadwallon]]",
        "Noda Bartrum mai lle ger y Trallwng oedd Meigen, sy’n cytuno â’r gerdd, tra bo brwydr fawr Haethfelth, lle syrthiodd "
        "Edwin, yn Hatfield Chase yn Swydd Efrog, yn ôl pob tebyg. Tybiai fod yr Historia Brittonum, ac Annales Cambriae ar ei "
        "hôl, wedi rhoi enw un o frwydrau Cadwallon ar Hafren i’w fuddugoliaeth fawr ar Edwin.[[cite:f22a-wcd-cadwallon]]",
        "Felly yr afon y dywed y triawd iddi gael ei llygru o’i tharddiad hyd ei haber oedd llwyfan ymdrech Cadwallon dros ei "
        "deyrnas, o Gefn Digoll uwchlaw’r Trallwng hyd feysydd Meigen. Yn 633 OC, a Phenda o Fersia wrth ei ochr, cyfarfu ag "
        "Edwin yn Haethfelth, ac yno, medd Beda, lladdwyd Edwin a dinistriwyd neu chwalwyd ei fyddin.[[cite:f22a-wcd-cadwallon]] "
        "Mae’r annal sy’n cofio’r lladdfa ar Hafren yn cofio Idris hefyd, y mae mynydd Meirionnydd yn cadw ei enw o hyd.",
    ],
)

# ---- Asa
ADD["person:asa"] = dict(
    en=[
        "## Kin of the Saints of the North",
        "That north door remembers the master; Asa’s own family takes us back to the North. His grandfather Pabo, the Pillar "
        "of Prydyn, came into Wales after he had been worsted by the Picts, and Cyngen, king of Powys, welcomed him and gave "
        "him land.[[cite:f22a-lbs-asaph]]",
        "Asa was a nephew of Saint Dunawd, founder of the monastery of Bangor on Dee, where his father Sawyl was also a member, "
        "and a cousin of Saint Deiniol, the founder and first bishop of Bangor. By the older genealogies his mother Gwenasedd "
        "was a daughter of Rhain of Rhieinwg, and his nephew, Cadwallon Llyw, may be the same man as the Cathwallanus who, in "
        "Jocelyn’s Life, gave Cyndeyrn land for his monastery at Llanelwy.[[cite:f22a-lbs-asaph]]",
        "## The Life in the Red Book",
        "There was once a Life of Asa in the Red Book of St Asaph, but the original has long been lost. Only a fragment "
        "survives in later copies, and what is left is almost all about Cyndeyrn. Its writer, very probably one of the "
        "cathedral clergy, says that he had ‘sought, with diligent love, the Life of the most glorious Confessor and Pontiff, "
        "Asaph’, in monasteries, cathedrals and churches, and he praises the sweetness of Asa’s conversation, the virtues and "
        "holiness of his heart and the miracles he worked.[[cite:f22a-lbs-asaph]]",
        "Most of what is known of Asa comes from Jocelyn, a monk of Furness, who wrote his Life of Cyndeyrn about 1180, and "
        "who says that he took the story of the burning coals from ‘a little book’ of Asa’s Life.[[cite:f22a-lbs-asaph]]",
        "## The Saint in His Cathedral",
        "In time Asa’s fame at Llanelwy outshone that of his great master, who had been a stranger there and stayed only a "
        "short while. Baring-Gould and Fisher thought that what mattered most was that the cathedral kept his remains. A "
        "letter of Edward I, probably written at Rhuddlan in 1281, speaks of the church lying open to the raids of robbers, "
        "‘together with the body of Saint Asaph, most glorious confessor’.[[cite:f22a-lbs-asaph]]",
        "The bishops of the see commended themselves to him. Bishop Llywelyn ab Madog, in his will of 1373, trusted in the "
        "merits and prayers of the most holy Asaph, and Bishop Bache in 1394 gave his soul to God and to blessed Asaph. In the "
        "parish church of St Asaph, as in many churches of the Vale of Clwyd, two equal aisles stand side by side, known as "
        "Eglwys Gyndeyrn and Eglwys Asa.[[cite:f22a-lbs-asaph]]",
        "## Ffynnon Asa at Cwm",
        "His greatest well is Ffynnon Asa in the parish of Cwm, a spring that throws up a great volume of icy water from the "
        "limestone. It has been counted the second largest well in Wales, after Saint Winefride’s, and it was said to yield "
        "seven tons of water a minute. Its stream turns a mill-wheel and falls in a fine waterfall at Dyserth, about a mile "
        "and a half from the well.[[cite:f22a-lbs-asaph]]",
        "Dr Johnson saw the well covered by a building in 1774, and Pennant found it enclosed with stone in a polygonal form. "
        "People bathed in its water for rheumatic and nervous complaints.[[cite:f22a-lbs-asaph]] So the boy who carried fire "
        "in his apron is still remembered in the waters of Tegeingl.",
    ],
    cy=[
        "## Perthynas i saint y Gogledd",
        "Mae’r drws gogleddol hwnnw’n cofio’r athro; mae teulu Asa ei hun yn ein dwyn yn ôl i’r Gogledd. Daeth ei daid Pabo, "
        "Post Prydyn, i Gymru wedi iddo gael ei drechu gan y Pictiaid, a chroesawodd Cyngen, brenin Powys, ef a rhoi tir "
        "iddo.[[cite:f22a-lbs-asaph]]",
        "Nai oedd Asa i Sant Dunawd, sefydlydd mynachlog Bangor Is-coed, lle’r oedd ei dad Sawyl yn aelod hefyd, a chefnder i "
        "Sant Deiniol, sefydlydd ac esgob cyntaf Bangor. Yn ôl yr achau hŷn merch Rhain o Rieinwg oedd ei fam Gwenasedd, a "
        "gall mai ei nai, Cadwallon Llyw, yw’r Cathwallanus a roddodd, ym Muchedd Jocelyn, dir i Gyndeyrn ar gyfer ei fynachlog "
        "yn Llanelwy.[[cite:f22a-lbs-asaph]]",
        "## Y Fuchedd yn y Llyfr Coch",
        "Bu unwaith Fuchedd Asa yn Llyfr Coch Asa, ond collwyd y gwreiddiol ers tro byd. Dim ond darn sydd wedi goroesi mewn "
        "copïau diweddarach, ac am Gyndeyrn y mae bron y cyfan sydd ar ôl. Dywed ei hawdur, un o glerigwyr yr eglwys gadeiriol "
        "yn ôl pob tebyg, iddo chwilio â chariad diwyd am Fuchedd y Cyffeswr a’r Esgob gogoneddus Asa mewn mynachlogydd, "
        "eglwysi cadeiriol ac eglwysi, ac mae’n canmol melyster ymddiddan Asa, rhinweddau a sancteiddrwydd ei galon a’r gwyrthiau "
        "a wnaeth.[[cite:f22a-lbs-asaph]]",
        "O waith Jocelyn, mynach o Furness, y daw’r rhan fwyaf o’r hyn a wyddys am Asa; ysgrifennodd ef ei Fuchedd Cyndeyrn tua "
        "1180, a dywed iddo gymryd hanes y marwor o ‘lyfr bach’ o Fuchedd Asa.[[cite:f22a-lbs-asaph]]",
        "## Y sant yn ei eglwys gadeiriol",
        "Ymhen amser aeth bri Asa yn Llanelwy yn fwy na bri ei athro mawr, a fu’n ddieithryn yno ac a arhosodd am gyfnod byr "
        "yn unig. Tybiai Baring-Gould a Fisher mai’r peth pwysicaf oedd fod yr eglwys gadeiriol yn cadw ei weddillion. Mae "
        "llythyr gan Edward I, a ysgrifennwyd yn Rhuddlan yn 1281 yn ôl pob tebyg, yn sôn am yr eglwys yn agored i gyrchoedd "
        "lladron, ynghyd â chorff Sant Asa, y cyffeswr gogoneddus.[[cite:f22a-lbs-asaph]]",
        "Cyflwynai esgobion yr esgobaeth eu hunain iddo. Ymddiriedai’r Esgob Llywelyn ab Madog, yn ei ewyllys yn 1373, yn "
        "rhinweddau a gweddïau’r sancteiddiaf Asa, a rhoddodd yr Esgob Bache yn 1394 ei enaid i Dduw ac i’r gwynfydedig Asa. Yn "
        "eglwys plwyf Llanelwy, fel mewn llawer o eglwysi Dyffryn Clwyd, saif dwy eil gyfartal ochr yn ochr, a elwir yn Eglwys "
        "Gyndeyrn ac Eglwys Asa.[[cite:f22a-lbs-asaph]]",
        "## Ffynnon Asa yng Nghwm",
        "Ei ffynnon fwyaf yw Ffynnon Asa ym mhlwyf Cwm, tarddell sy’n bwrw allan swm mawr o ddŵr oer iawn o’r calchfaen. "
        "Cyfrifwyd hi’n ail ffynnon fwyaf Cymru, wedi Ffynnon Wenfrewi, a dywedid ei bod yn rhoi saith tunnell o ddŵr y funud. "
        "Mae ei nant yn troi olwyn melin ac yn disgyn yn rhaeadr hardd yn Nyserth, tua milltir a hanner o’r "
        "ffynnon.[[cite:f22a-lbs-asaph]]",
        "Gwelodd Dr Johnson y ffynnon dan adeilad yn 1774, a chafodd Pennant hi wedi ei hamgáu â cherrig ar ffurf amlochrog. "
        "Ymdrochai pobl yn ei dŵr at gryd cymalau ac anhwylderau’r nerfau.[[cite:f22a-lbs-asaph]] Felly cofir o hyd yn nyfroedd "
        "Tegeingl am y bachgen a gariodd dân yn ei ffedog.",
    ],
)

# ---- The Mumbles Railway
ADD["event:The Mumbles Railway"] = dict(
    en=[
        "## The Pier at the End of the Line",
        "In its later years the line did not end in the village at all. From 1898 the trains ran on to Mumbles Pier, designed "
        "by W. Sutcliffe Marsh and built by Mayoh and Haley from 1892 at a cost of £10,000. It was opened on 10 May 1898 as "
        "the terminus of the Swansea and Mumbles Railway.[[cite:t3c-coflein-mumblespier,g08-coflein-mumblespier]]",
        "The pier stood on cast-iron piles, with a steel lattice and a deck of pitch pine, and paddle steamers left it for "
        "the resorts of Devon and Somerset. In the Second World War it was cut in half, so that no enemy could land on "
        "it.[[cite:t3c-coflein-mumblespier]] A lifeboat station was added to it about 1920.[[cite:g08-coflein-mumblespier]]",
        "## The Lighthouse on the Head",
        "Passengers who rode out to the pier looked across to Mumbles Head and its two islands, and to the lighthouse on the "
        "outer one. The Swansea Harbour Trustees were given the power to build it by the Harbour Act of 1791. A first attempt "
        "collapsed in 1792, but, built to the plans of William Jernegan, it was finished and lit in "
        "1794.[[cite:g08-trinity-mumbles]]",
        "## The Castle Above Castle Hill",
        "At the old end of the line, the horses of 1807 drew their carriage to Castle Hill, below Oystermouth Castle. The castle "
        "was probably founded about 1107 by William de Londres in earth and timber, and it was probably destroyed in the Welsh "
        "attack on Gower in 1136. Maurice de Londres rebuilt it with a stone keep in 1138–41, and in 1215 the Welsh princes "
        "Maelgwn ap Rhys and Rhys Ieuanc burned it.[[cite:g08-coflein-oystermouth]]",
        "The de Braose lords enlarged it, and William de Braose entertained Edward I there in December 1284. Its chapel, of the "
        "early fourteenth century, is linked by tradition with Alina de Braose, and in 2011, after a refurbishment costing a "
        "million pounds, a glass bridge thirty feet high was opened to let visitors into "
        "it.[[cite:g08-coflein-oystermouth,g08-medievalists-oystermouth]]",
        "## Oystermouth in Lewis’s Day",
        "The village at the end of the line had a life of its own. Samuel Lewis, writing in 1849, tells of limestone that took a polish and was used for mantelpieces and tablets, worked in quarries and mills, and of the tramroad that carried it to Swansea and brought back coal and manure. Mumbles Roads gave shelter to four or five hundred sail in westerly gales, and oyster beds ran from Mumbles Point almost to Worm’s Head, where about four hundred men dredged for oysters that were sent through Swansea to London, Liverpool and Bristol.[[cite:f14b-lewis-oyster]]",
        "Under Mumbles Head, at the foot of the cliffs, stood the lifeboat house. In 1866 the station passed to the Royal National Lifeboat Institution, and by 1875 its boat, the Wolverhampton, had been launched eighteen times and saved fifty-seven lives.[[cite:t3c-rnli-1875]]",
        "## The First in the World",
        "Castle, lighthouse and pier still stand along the bay that the trains once followed, and the claim that began it all "
        "still stands too. Guinness World Records counts the service that Benjamin French began on the Oystermouth Railway on "
        "25 March 1807, for £20 a year, as the first regular passenger railway service in the world.[[cite:guinness-mumbles]]",
    ],
    cy=[
        "## Y pier ar ben y lein",
        "Yn ei blynyddoedd olaf nid yn y pentref y daeth y lein i ben o gwbl. O 1898 rhedai’r trenau ymlaen i Bier y Mwmbwls, a "
        "gynlluniwyd gan W. Sutcliffe Marsh ac a godwyd gan Mayoh a Haley o 1892 am £10,000. Fe’i hagorwyd ar 10 Mai 1898 yn "
        "derfynfa Rheilffordd Abertawe a’r Mwmbwls.[[cite:t3c-coflein-mumblespier,g08-coflein-mumblespier]]",
        "Safai’r pier ar bileri haearn bwrw, gyda dellt o ddur a dec o binwydd pyg, a gadawai llongau rhodlo ohono am drefi "
        "glan môr Dyfnaint a Gwlad yr Haf. Yn yr Ail Ryfel Byd fe’i torrwyd yn ei hanner, rhag i elyn lanio arno.[[cite:t3c-coflein-mumblespier]] "
        "Ychwanegwyd gorsaf bad achub ato tua 1920.[[cite:g08-coflein-mumblespier]]",
        "## Y goleudy ar y pentir",
        "Edrychai teithwyr a âi allan i’r pier draw at Drwyn y Mwmbwls a’i ddwy ynys, ac at y goleudy ar yr un allanol. Cafodd "
        "Ymddiriedolwyr Harbwr Abertawe yr hawl i’w godi drwy Ddeddf yr Harbwr yn 1791. Cwympodd yr ymgais gyntaf yn 1792, ond "
        "wedi ei godi i gynlluniau William Jernegan, fe’i gorffennwyd a’i oleuo yn 1794.[[cite:g08-trinity-mumbles]]",
        "## Y castell uwchben Castle Hill",
        "Ar hen ben y lein, tynnai ceffylau 1807 eu cerbyd i Castle Hill, islaw Castell Ystumllwynarth. Mae’n debyg i’r castell "
        "gael ei sefydlu tua 1107 gan William de Londres mewn pridd a phren, a’i ddinistrio yn ymosodiad y Cymry ar Benrhyn Gŵyr "
        "yn 1136. Ailgododd Maurice de Londres ef â gorthwr carreg yn 1138–41, ac yn 1215 llosgwyd ef gan y tywysogion Cymreig "
        "Maelgwn ap Rhys a Rhys Ieuanc.[[cite:g08-coflein-oystermouth]]",
        "Helaethodd arglwyddi de Braose ef, a chroesawodd William de Braose Edward I yno ym mis Rhagfyr 1284. Cysylltir ei gapel, "
        "o ddechrau’r bedwaredd ganrif ar ddeg, yn draddodiadol ag Alina de Braose, ac yn 2011, wedi gwaith adnewyddu a gostiodd "
        "filiwn o bunnoedd, agorwyd pont wydr ddeg troedfedd ar hugain o uchder i adael ymwelwyr i "
        "mewn iddo.[[cite:g08-coflein-oystermouth,g08-medievalists-oystermouth]]",
        "## Ystumllwynarth yn nyddiau Lewis",
        "Roedd gan y pentref ar ben y lein ei fywyd ei hun. Mae Samuel Lewis, yn ysgrifennu yn 1849, yn sôn am galchfaen a gymerai sglein ac a ddefnyddid i wneud silffoedd pen tân a thabledi, a weithid mewn chwareli a melinau, ac am y dramffordd a’i cariai i Abertawe gan ddod â glo a thail yn ôl. Rhoddai angorfa’r Mwmbwls gysgod i bedwar neu bum cant o longau hwyliau mewn stormydd o’r gorllewin, a rhedai gwelyau wystrys o Drwyn y Mwmbwls bron at Ben Pyrod, lle byddai tua phedwar cant o ddynion yn llusgrwydo am wystrys a anfonid drwy Abertawe i Lundain, Lerpwl a Bryste.[[cite:f14b-lewis-oyster]]",
        "Dan Drwyn y Mwmbwls, wrth droed y clogwyni, safai tŷ’r bad achub. Yn 1866 aeth yr orsaf i Sefydliad Brenhinol y Badau Achub, ac erbyn 1875 roedd ei bad, y Wolverhampton, wedi ei lansio ddeunaw gwaith ac wedi achub hanner cant a saith o fywydau.[[cite:t3c-rnli-1875]]",
        "## Y cyntaf yn y byd",
        "Mae’r castell, y goleudy a’r pier yn sefyll o hyd ar hyd y bae y bu’r trenau’n ei ddilyn, ac mae’r hawl a ddechreuodd "
        "y cyfan yn sefyll hefyd. Mae Guinness World Records yn cyfrif y gwasanaeth a ddechreuodd Benjamin French ar Reilffordd "
        "Ystumllwynarth ar 25 Mawrth 1807, am £20 y flwyddyn, yn wasanaeth teithwyr rheolaidd cyntaf y byd ar "
        "reilffordd.[[cite:guinness-mumbles]]",
    ],
)

# ---- The Great Redan
ADD["battle:redan1855"] = dict(
    en=[
        "## Honours After the Battle",
        "The regiment’s own order of the day thanked the officers and men for the gallant way they had advanced from the fifth "
        "parallel under an extremely heavy fire. Their commanding officer felt deeply the loss of so many old and tried "
        "soldiers, and spoke with pride of the determination of the younger men to keep the name of a regiment that had "
        "always been so celebrated.[[cite:f22a-cary-1855]]",
        "The leader of the little party that brought in the adjutant was honoured too. For distinguished conduct in the field "
        "Lance-Corporal Robert Shields was made corporal, and the Emperor of the French awarded him the Cross of the Legion of "
        "Honour. It was presented to him at Aldershot on 18 August 1856, when Colonel Bunbury ordered that the names of the "
        "four brave soldiers who had followed him be inscribed in the regiment’s records ‘as bright examples for the "
        "future’.[[cite:f22a-cary-1855]]",
        "## Winter Before Sevastopol",
        "With the city fallen, the duties became light, and the men’s chief work was making roads from Balaklava to each "
        "division. In October Lysons was given command of the 2nd Brigade of the Light Division, and the command of the "
        "Fusiliers passed to Lieutenant Colonel Bunbury. The regiment stayed in huts before Sevastopol all winter. On 13 "
        "November the magazine of the French right siege train exploded and destroyed most of the Light Division camp; "
        "Privates J. Durkin and M. Sheppard were killed, and six others were wounded.[[cite:f22a-cary-1855]]",
        "Gifts came from home, among them three cases of warm clothing sent by Lord Dynevor at the end of the year. On New "
        "Year’s Eve Lysons gave ‘a capital little party of Royal Welchmen’, with a round game, a supper and songs, and they "
        "drank the health of 1856. When the New Year came in with snow, he set the two brigades to a sham fight with "
        "snowballs: the Fusiliers took fourteen officers prisoner and made each pay half a crown in ransom, while a soldier "
        "paid a penny. In February the regiment built a theatre with the 7th Fusiliers, and Lysons painted some of the "
        "scenery himself.[[cite:f22a-cary-1855]]",
        "## Home from the Crimea",
        "Peace with Russia was made on 30 March 1856. On 14 June the regiment marched to Kamiesh and sailed in HMS London, a "
        "ship of 90 guns, reaching Spithead on 10 July after a long and tedious voyage. From Gosport it went by rail to "
        "Aldershot, and on 31 July it was inspected by Queen Victoria, with the Prince Consort and the Duke of "
        "Cambridge.[[cite:f22a-cary-1855]]",
        "## The Monument at Carmarthen",
        "The men who fell were remembered in Wales. In 1858 a handsome monument was put up at Carmarthen, paid for by the "
        "officers who were serving or had served with the Royal Welch Fusiliers, in memory of the officers, non-commissioned "
        "officers and men who fell in the war with Russia in 1854 and 1855. It bears the names of the regiment’s campaigns "
        "and the words of St Matthew: ‘Fear not them which kill the body, but are not able to kill the "
        "soul.’[[cite:f22a-cary-1855]] Among the names on its tablets are those who fell before the Redan on 8 September.",
    ],
    cy=[
        "## Anrhydeddau wedi’r frwydr",
        "Diolchodd gorchymyn y dydd y gatrawd ei hun i’r swyddogion a’r dynion am y modd dewr y cyrchasant o’r bumed linell dan "
        "dân trwm iawn. Teimlai’r prif swyddog i’r byw golli cynifer o hen filwyr profedig, a soniodd yn falch am benderfyniad y "
        "dynion iau i gadw enw catrawd a fu erioed mor enwog.[[cite:f22a-cary-1855]]",
        "Anrhydeddwyd arweinydd y fintai fach a ddug yr ajwtant yn ôl hefyd. Am ymddygiad nodedig ar faes y gad gwnaed y "
        "Lans-gorpral Robert Shields yn gorpral, a rhoddodd Ymerawdwr Ffrainc iddo Groes y Lleng Anrhydedd. Fe’i cyflwynwyd "
        "iddo yn Aldershot ar 18 Awst 1856, pan orchmynnodd y Cyrnol Bunbury fod enwau’r pedwar milwr dewr a’i dilynodd i’w "
        "cofnodi yng nghofnodion y gatrawd ‘as bright examples for the future’, yn esiamplau disglair i’r dyfodol.[[cite:f22a-cary-1855]]",
        "## Gaeaf o flaen Sevastopol",
        "A’r ddinas wedi syrthio, ysgafnhaodd y dyletswyddau, a phrif waith y dynion oedd gwneud ffyrdd o Balaklava i bob "
        "adran. Ym mis Hydref rhoddwyd i Lysons awdurdod dros ail frigâd yr Adran Ysgafn, ac aeth arweinyddiaeth y Ffiwsilwyr i’r "
        "Is-gyrnol Bunbury. Arhosodd y gatrawd mewn cytiau o flaen Sevastopol drwy’r gaeaf. Ar 13 Tachwedd ffrwydrodd ystordy "
        "powdr trên gwarchae de’r Ffrancwyr gan ddinistrio’r rhan fwyaf o wersyll yr Adran Ysgafn; lladdwyd y Preifat J. Durkin "
        "a’r Preifat M. Sheppard, ac anafwyd chwech arall.[[cite:f22a-cary-1855]]",
        "Daeth rhoddion o gartref, yn eu plith dri chist o ddillad cynnes a anfonodd yr Arglwydd Dinefwr tua diwedd y flwyddyn. "
        "Nos Galan cynhaliodd Lysons ‘a capital little party of Royal Welchmen’, gyda gêm o gwmpas y bwrdd, swper a chaneuon, ac "
        "yfasant iechyd 1856. Pan ddaeth y flwyddyn newydd i mewn gydag eira, gosododd y ddwy frigâd i frwydr chwarae â pheli eira: "
        "daliodd y Ffiwsilwyr bedwar ar ddeg o swyddogion yn garcharorion a mynnu hanner coron gan bob un yn bridwerth, a "
        "cheiniog gan filwr. Ym mis Chwefror cododd y gatrawd theatr gyda’r 7th Fusiliers, a pheintiodd Lysons beth o’r "
        "golygfeydd ei hun.[[cite:f22a-cary-1855]]",
        "## Adref o’r Crimea",
        "Gwnaed heddwch â Rwsia ar 30 Mawrth 1856. Ar 14 Mehefin gorymdeithiodd y gatrawd i Kamiesh a hwylio yn HMS London, llong "
        "o 90 o ynnau, gan gyrraedd Spithead ar 10 Gorffennaf wedi mordaith hir a blinderus. O Gosport aeth ar y trên i "
        "Aldershot, ac ar 31 Gorffennaf fe’i harchwiliwyd gan y Frenhines Victoria, gyda’r Tywysog Cydweddog a Dug "
        "Caergrawnt.[[cite:f22a-cary-1855]]",
        "## Y gofeb yng Nghaerfyrddin",
        "Cofiwyd yng Nghymru y dynion a syrthiodd. Yn 1858 codwyd cofeb hardd yng Nghaerfyrddin, ar draul y swyddogion a "
        "wasanaethai neu a fu’n gwasanaethu gyda’r Ffiwsilwyr Cymreig Brenhinol, er cof am y swyddogion, y swyddogion "
        "digomisiwn a’r dynion a syrthiodd yn y rhyfel â Rwsia yn 1854 a 1855. Mae’n dwyn enwau ymgyrchoedd y gatrawd a "
        "geiriau Mathew, yn Saesneg: ‘Fear not them which kill the body, but are not able to kill the "
        "soul.’[[cite:f22a-cary-1855]] Ymhlith yr enwau ar ei llechau mae’r rhai a syrthiodd o flaen y Redan ar 8 Medi.",
    ],
)


# ---- Caradog's last stand
ADD["battle:caradog"] = dict(
    en=[
        "## A Day of Show in Rome",
        "Before the Silures could strike again, Rome had its day of show. Tacitus says that the fame of Caradog had gone out "
        "from Britain to the neighbouring islands and provinces, and was celebrated in Italy itself: all were eager to see "
        "the man who for so many years had defied the power of Rome. The praetorian cohorts were drawn up under arms, and the "
        "ornaments, neck-chains and spoils that the king had won in his wars were carried past.[[cite:f22a-tacitus-12]]",
        "His words before the emperor went further than the line most often remembered. ‘Were I to have been at once "
        "delivered up as a prisoner,’ he said, ‘neither my fall nor your triumph would have become famous’; but if Claudius "
        "spared him, he would be ‘an everlasting memorial of your clemency’.[[cite:f22a-tacitus-12]]",
        "Freed from their chains, Caradog, his wife and his brothers paid homage in the same words of praise and thanks to "
        "the empress Agrippina, who sat near on a throne of her own. Then the Senate met, and speeches were made on his "
        "capture: it was as glorious, they said, as when Scipio showed the captive Syphax, or Lucius Paulus showed Perses, to "
        "the people of Rome. Triumphal honours were voted to Ostorius.[[cite:f22a-tacitus-12]]",
        "## The Silures Fight On",
        "The Romans soon learned that the war had not ended with him. Tacitus thought that the Britons, out of compassion for "
        "so great a king, may have been all the more eager for vengeance. They fell on the camp-prefect and the legionary "
        "cohorts left to build forts among the Silures, and killed the prefect, eight centurions and the bravest of the "
        "soldiers. Had help not come quickly from the forts nearby, Tacitus admits, the whole force would have been "
        "destroyed.[[cite:f22a-tacitus-12]]",
        "Soon afterwards a foraging party, and the cavalry sent to help it, were utterly routed. Then came a long war of raids "
        "in the woods and marshes. The Silures were the most stubborn of all, stirred by a rumour that the Roman general had "
        "said their very name should be blotted out. They cut off two auxiliary cohorts, and with gifts of spoil and prisoners "
        "they began to draw other peoples into the war.[[cite:f22a-tacitus-12]]",
        "## The Death of Ostorius",
        "Then Ostorius, worn out by the burden of his cares, died, to the joy of the Britons, who felt that, if no single "
        "battle, at least the campaign had proved fatal to a general whom no one could despise.[[cite:f22a-tacitus-12]]",
        "The emperor sent Aulus Didius in his place, so that the province would not be left without a governor. But before he "
        "arrived the Silures had defeated a legion under Manlius Valens, and they were raiding far and wide until Didius came "
        "up and drove them off.[[cite:f22a-tacitus-12]] So the stand that Caradog made among the hills of the Ordovices did "
        "not end the fight for freedom in the west: the people who had trusted in his might carried his war on long after he "
        "had gone to Rome.",
    ],
    cy=[
        "## Diwrnod o sioe yn Rhufain",
        "Cyn y gallai’r Silwriaid daro eto, cafodd Rhufain ei diwrnod o sioe. Dywed Tacitus fod clod Caradog wedi mynd allan o "
        "Brydain i’r ynysoedd a’r taleithiau cyfagos, a’i fod yn cael ei ddathlu yn yr Eidal ei hun: roedd pawb yn awyddus i "
        "weld y gŵr a heriodd rym Rhufain am gynifer o flynyddoedd. Gosodwyd minteioedd y praetoriaid dan arfau, a chariwyd "
        "heibio’r addurniadau, y torchau a’r ysbail a enillasai’r brenin yn ei ryfeloedd.[[cite:f22a-tacitus-12]]",
        "Aeth ei eiriau gerbron yr ymerawdwr ymhellach na’r llinell a gofir amlaf. Pe bai wedi ei draddodi’n garcharor ar unwaith, "
        "meddai, ni fyddai ei gwymp ef na buddugoliaeth yr ymerawdwr wedi dod yn enwog; ond pe bai Clawdius yn ei arbed, byddai’n "
        "gofeb dragwyddol i’w drugaredd.[[cite:f22a-tacitus-12]]",
        "Wedi eu rhyddhau o’u cadwyni, talodd Caradog, ei wraig a’i frodyr wrogaeth yn yr un geiriau o glod a diolch i’r "
        "ymerodres Agrippina, a eisteddai gerllaw ar ei gorsedd ei hun. Yna cyfarfu’r Senedd, a gwnaed areithiau ar ei ddal: "
        "roedd yr un mor ogoneddus, meddent, â phan ddangosodd Scipio y carcharor Syphax, neu pan ddangosodd Lucius Paulus "
        "Perses, i bobl Rhufain. Pleidleisiwyd anrhydeddau buddugoliaeth i Ostorius.[[cite:f22a-tacitus-12]]",
        "## Y Silwriaid yn ymladd ymlaen",
        "Buan y dysgodd y Rhufeiniaid nad oedd y rhyfel ar ben gydag ef. Tybiai Tacitus fod y Brythoniaid, o dosturi dros frenin "
        "mor fawr, efallai’n fwy awyddus fyth i ddial. Ymosodasant ar brif swyddog y gwersyll a’r minteioedd o’r llengoedd a "
        "adawyd i godi caerau ymhlith y Silwriaid, a lladd y swyddog, wyth canwriad a’r dewraf o’r milwyr. Oni bai i gymorth "
        "ddod yn gyflym o’r caerau cyfagos, cyfaddefa Tacitus, byddai’r holl lu wedi ei ddinistrio.[[cite:f22a-tacitus-12]]",
        "Yn fuan wedyn chwalwyd yn llwyr fintai a aethai i chwilota, a’r marchogion a anfonwyd i’w helpu. Yna daeth rhyfel hir "
        "o gyrchoedd yn y coedydd a’r corsydd. Y Silwriaid oedd y mwyaf di-ildio o’r cyfan, wedi eu cyffroi gan si fod y "
        "cadfridog Rhufeinig wedi dweud y dylid dileu eu henw hyd yn oed. Torasant ddwy fintai gynorthwyol, a thrwy roddion o "
        "ysbail a charcharorion dechreusant dynnu pobloedd eraill i’r rhyfel.[[cite:f22a-tacitus-12]]",
        "## Marw Ostorius",
        "Yna bu farw Ostorius, wedi ei lethu gan faich ei ofalon, er llawenydd i’r Brythoniaid, a deimlai fod yr ymgyrch, os nad "
        "un frwydr, wedi profi’n angheuol i gadfridog na allai neb ei ddirmygu.[[cite:f22a-tacitus-12]]",
        "Anfonodd yr ymerawdwr Aulus Didius yn ei le, rhag gadael y dalaith heb lywodraethwr. Ond cyn iddo gyrraedd roedd y "
        "Silwriaid wedi trechu lleng dan Manlius Valens, ac roeddent yn anrheithio ymhell ac agos nes i Didius ddod i fyny a’u "
        "gyrru ymaith.[[cite:f22a-tacitus-12]] Felly ni roes y safiad a wnaeth Caradog ym mryniau’r Ordofigiaid ben ar yr ymdrech "
        "dros ryddid yn y gorllewin: cariodd y bobl a ymddiriedodd yn ei nerth ei ryfel ymlaen ymhell wedi iddo fynd i Rufain.",
    ],
)

# ---- Brochwel Ysgithrog
ADD["person:brochwel-ysgithrog"] = dict(
    en=[
        "## The Bard in the Meadows of the Severn",
        "Meifod remembers his son; the poets remember Brochwel himself. The poem in the Book of Taliesin that sings of "
        "Brochfael in the meadows of the Severn is spoken in the poet’s own voice: ‘I sang before a famous lord, in the "
        "meadows of the Severn, Before Brochuael Powys, who loved my muse.’ So Welsh tradition held that Taliesin was for a "
        "time Brochwel’s bard, and Peter Bartrum judged that this is chronologically possible.[[cite:f22a-wcd-brochwel]]",
        "His name may still be on the map. Sir Ifor Williams thought that Llannerchfrochwel, near Welshpool, was perhaps "
        "named after him. The old Lives name more of his children too: the Life of Saint Beuno speaks of a son called Mawn, "
        "and the Breton Life of Tysilio of another son, Iago.[[cite:f22a-wcd-brochwel]]",
        "## The Prince Who Would Not Be King",
        "Of all his children it is Tysilio whose story travelled furthest. When the old abbot Gwyddfarch longed to see Rome, "
        "the Life says, Tysilio walked him over the mountain until he lay down to rest and dreamed of a great city, and that "
        "was enough for him. After his brother’s death, the widow and the chief men of Powys wished to make Tysilio king, but "
        "he would not leave the religious life. He crossed the sea with some of his monks to the estuary of the Rance in "
        "Brittany, and there he founded the monastery of Saint-Suliac.[[cite:mf-lbs-tysilio]]",
        "When messengers came to call him home, he sent them back to Meifod with a Book of the Gospels and his staff. He died "
        "in Brittany on 1 October, and at Saint-Suliac his tomb, his ring and his statue are kept, and people still turn his "
        "staff to change the wind. In Brittany he is Suliau, and in the Welsh calendars his day is 8 "
        "November.[[cite:mf-lbs-tysilio]]",
        "## The Shrine at Pennant",
        "Brochwel’s gift to Melangell has outlasted every hall of Pengwern. The round churchyard and the setting of the church "
        "at Pennant point to an origin before the Middle Ages, and the stone church was probably built by Rhirid Flaidd, who "
        "died in 1189. Her shrine is a fine Norman monument of 1160–70.[[cite:g63-cadw-melangell]] It is reputed to be the "
        "earliest surviving Romanesque shrine in northern Europe, and a fifteenth-century rood screen in the church is carved "
        "with the story of Melangell and the king’s hunt.[[cite:g80-cpat-melangell]] Meifod, too, kept its place: it was the premier church of Powys and the favourite burial place of its princes.[[cite:mf-lbs-tysilio]]",
        "Pilgrims were coming to the shrine by the fifteenth century. It was probably broken up at the Reformation, but in 1951 "
        "it was put together again from pieces found in the church walls and the lychgate, and in the restoration of 1989–92 "
        "it was rebuilt in the centre of the chancel.[[cite:g63-cadw-melangell]] There it stands at the head of the Tanat "
        "valley, where the hounds of the king of Powys once drew back from the hare.",
    ],
    cy=[
        "## Y bardd yng ngweunydd Hafren",
        "Mae Meifod yn cofio ei fab; mae’r beirdd yn cofio Brochwel ei hun. Yn llais y bardd ei hun y llefarir y gerdd yn Llyfr "
        "Taliesin sy’n canu am Frochfael yng ngweunydd Hafren: mae’n dweud iddo ganu gerbron arglwydd enwog yng ngweunydd Hafren, "
        "gerbron Brochfael Powys a garai ei awen. Felly credai traddodiad Cymru mai Taliesin oedd bardd Brochwel am gyfnod, a "
        "barnai Peter Bartrum fod hynny’n bosibl o ran amseryddiaeth.[[cite:f22a-wcd-brochwel]]",
        "Gall fod ei enw ar y map o hyd. Tybiai Syr Ifor Williams efallai mai ar ei ôl ef yr enwyd Llannerchfrochwel, ger y "
        "Trallwng. Mae’r hen fucheddau yn enwi rhagor o’i blant hefyd: mae Buchedd Sant Beuno yn sôn am fab o’r enw Mawn, a "
        "Buchedd Lydewig Tysilio am fab arall, Iago.[[cite:f22a-wcd-brochwel]]",
        "## Y tywysog na fynnai fod yn frenin",
        "O’i holl blant, hanes Tysilio a deithiodd bellaf. Pan hiraethai’r hen abad Gwyddfarch am weld Rhufain, medd y Fuchedd, "
        "cerddodd Tysilio ag ef dros y mynydd nes iddo orwedd i orffwys a breuddwydio am ddinas fawr, a bu hynny’n ddigon iddo. "
        "Wedi marw ei frawd, mynnai’r weddw a gwŷr blaen Powys wneud Tysilio’n frenin, ond ni adawai’r bywyd crefyddol. Croesodd "
        "y môr gyda rhai o’i fynachod i aber afon Rance yn Llydaw, ac yno sefydlodd fynachlog Saint-Suliac.[[cite:mf-lbs-tysilio]]",
        "Pan ddaeth negeswyr i’w alw adref, anfonodd hwy’n ôl i Feifod gyda Llyfr yr Efengylau a’i ffon. Bu farw yn Llydaw ar 1 "
        "Hydref, ac yn Saint-Suliac cedwir ei feddrod, ei fodrwy a’i gerflun, ac mae pobl yn dal i droi ei ffon i newid y gwynt. "
        "Yn Llydaw Suliau yw ef, ac yn y calendrau Cymreig mae ei ŵyl ar 8 Tachwedd.[[cite:mf-lbs-tysilio]]",
        "## Y gysegrfa ym Mhennant",
        "Mae rhodd Brochwel i Felangell wedi goroesi holl neuaddau Pengwern. Mae’r fynwent gron a safle’r eglwys ym Mhennant yn "
        "awgrymu tarddiad cyn yr Oesoedd Canol, ac mae’n debyg mai Rhirid Flaidd, a fu farw yn 1189, a gododd yr eglwys "
        "garreg. Mae ei chysegrfa yn gofeb Normanaidd gain o 1160–70.[[cite:g63-cadw-melangell]] Dywedir mai hi yw’r gysegrfa "
        "Romanésg hynaf sydd wedi goroesi yng ngogledd Ewrop, ac mae croglen o’r bymthegfed ganrif yn yr eglwys wedi ei cherfio "
        "â hanes Melangell a helfa’r brenin.[[cite:g80-cpat-melangell]] Cadwodd Meifod hithau ei lle: hi oedd prif eglwys Powys a hoff gladdfa ei thywysogion.[[cite:mf-lbs-tysilio]]",
        "Roedd pererinion yn dod at y gysegrfa erbyn y bymthegfed ganrif. Mae’n debyg iddi gael ei chwalu adeg y Diwygiad, ond "
        "yn 1951 fe’i rhoddwyd ynghyd eto o ddarnau a gafwyd ym muriau’r eglwys a’r porth, ac yn adferiad 1989–92 fe’i "
        "hailgodwyd yng nghanol y gangell.[[cite:g63-cadw-melangell]] Yno y saif ym mlaen dyffryn Tanat, lle gynt y ciliodd "
        "cŵn brenin Powys oddi wrth yr ysgyfarnog.",
    ],
)

# ---- John Jones, Seryddwr
ADD["person:john-jones-seryddwr"] = dict(
    en=[
        "## Samuel Smiles Finds Him",
        "It was from his home above that quay that the slate-counter’s fame went out. A young lady of Bangor, Miss Grace "
        "Ellis, visited him with friends, and wrote to the Reverend Charles Wicksteed of an old man in Upper Bangor who "
        "worked on the quay and spent his leisure and much of his earnings on astronomy. He had made an immense telescope "
        "almost without help, she said, and he could read a Greek Testament and a Hebrew Bible.[[cite:f22a-smiles-jj]]",
        "Wicksteed passed the letter on to Samuel Smiles, who came to John Jones’s house in Albert Street, Upper Bangor, on his "
        "way home from York. He found him active, vigorous and intelligent, short of stature, with keen, bright eyes. In a "
        "tiny room upstairs stood the big reflecting telescope through whose window he had seen the snowcap of Mars. ‘I am "
        "fond of all knowledge,’ he told Smiles, but astronomy was his favourite, his Benjamin.[[cite:f22a-smiles-jj]]",
        "## The Navigation School",
        "John told Smiles the story of his schooling himself. As a young farm hand he saddled the old black mare of Cadwalladr "
        "Williams, the Calvinistic Methodist preacher of Pen Ceint, and read in his library while he preached. When he was "
        "about thirty he fell very ill and could no longer work, and he went to Bangor to see Dr Humphrys. When he was better "
        "he found work at the port for twelve shillings a week, counting the slates and loading the ships from the railway "
        "trucks.[[cite:f22a-smiles-jj]]",
        "He lodged near the navigation school that Hugh Williams kept for young sailors, and for six and a half months he "
        "learned navigation, arithmetic and, at the last, mensuration. At first nearly all the young men were ahead of him, "
        "but before he left, he said, ‘the last shall be first.’ He taught himself to pronounce English from the phonetic "
        "alphabet published by Thomas Gee of Denbigh in 1853, and the books of Sir John Herschel, he said, ‘set my mind on "
        "fire’.[[cite:f22a-smiles-jj]]",
        "## Grinding the Mirror",
        "For his first telescope, Captain Owens of the ship Talacra bought him the glasses in Liverpool for four shillings and "
        "sixpence, and the same captain found him a Greek lexicon and a Greek New Testament at a bookstall. For his great "
        "reflector he got a rough disc of glass from St Helens, and ground and polished it by hand, with emery and then rouge, "
        "for nine or ten days, without a lathe, until he could see his face plainly in the mirror.[[cite:f22a-smiles-jj]]",
        "He also made an equatorial mounting on a tripod, with its scales of right ascension, declination and azimuth neatly "
        "carved on slate, and for his spectroscope he ground prisms out of the skylights used in ships.[[cite:f22a-smiles-jj]]",
        "## The Bard of Bryngwyn Bach",
        "He was a bard as well, admired in his district, writing in Cymraeg and signing himself Ioan of Bryngwyn Bach. Smiles "
        "printed two of his poems in the English of W. Cadwalladr Davies. In ‘The Telescope’ the instrument points to heaven, "
        "sweeps the sky ‘with eagle glances’, and ‘never fears to penetrate the dark abyss of space’.[[cite:f22a-smiles-jj]] So "
        "the farm boy of Dwyran, who had once hidden in a preacher’s library to read, gave the stars both his telescopes and "
        "his poetry.",
    ],
    cy=[
        "## Samuel Smiles yn dod o hyd iddo",
        "O’i gartref uwchlaw’r cei hwnnw yr aeth enw’r cyfrifwr llechi ar led. Ymwelodd merch ifanc o Fangor, Miss Grace Ellis, "
        "ag ef gyda ffrindiau, ac ysgrifennodd at y Parchedig Charles Wicksteed am hen ŵr ym Mangor Uchaf a weithiai ar y cei "
        "ac a roddai ei oriau hamdden a llawer o’i enillion i seryddiaeth. Roedd wedi gwneud telesgop anferth bron heb gymorth, "
        "meddai, a gallai ddarllen Testament Groeg a Beibl Hebraeg.[[cite:f22a-smiles-jj]]",
        "Anfonodd Wicksteed y llythyr ymlaen at Samuel Smiles, a ddaeth i dŷ John Jones yn Albert Street, Bangor Uchaf, ar ei "
        "ffordd adref o Efrog. Cafodd ef yn fywiog, yn egnïol ac yn ddeallus, yn fyr o gorff, a’i lygaid yn graff a disglair. "
        "Mewn ystafell fach i fyny’r grisiau safai’r telesgop adlewyrchu mawr y gwelsai drwy ei ffenestr gap eira’r blaned "
        "Mawrth. ‘I am fond of all knowledge,’ meddai wrth Smiles, ond seryddiaeth oedd ei ffefryn, ei Benjamin.[[cite:f22a-smiles-jj]]",
        "## Yr ysgol forwriaeth",
        "Adroddodd John hanes ei addysg wrth Smiles ei hun. Yn was fferm ifanc cyfrwyai hen gaseg ddu Cadwaladr Williams, "
        "pregethwr y Methodistiaid Calfinaidd ym Mhen Ceint, a darllenai yn ei lyfrgell tra byddai’n pregethu. Tua deg ar hugain "
        "oed aeth yn wael iawn ac ni allai weithio, ac aeth i Fangor at Dr Humphrys. Wedi gwella cafodd waith yn y porthladd am "
        "ddeuddeg swllt yr wythnos, yn cyfrif y llechi ac yn llwytho’r llongau o wagenni’r rheilffordd.[[cite:f22a-smiles-jj]]",
        "Lletyai ger yr ysgol forwriaeth a gadwai Hugh Williams i forwyr ifanc, ac am chwe mis a hanner dysgodd fordwyo, "
        "rhifyddeg ac, yn y diwedd, mesureg. Ar y dechrau roedd bron yr holl ddynion ifanc o’i flaen, ond cyn iddo adael, "
        "meddai, daeth yr olaf yn flaenaf. Dysgodd ynganu Saesneg ei hun o’r wyddor seinegol a gyhoeddodd Thomas Gee o Ddinbych "
        "yn 1853, a llyfrau Syr John Herschel, meddai, a roes ei feddwl ar dân.[[cite:f22a-smiles-jj]]",
        "## Malu’r drych",
        "Ar gyfer ei delesgop cyntaf prynodd y Capten Owens o’r llong Talacra y gwydrau iddo yn Lerpwl am bedwar swllt a "
        "chwecheiniog, a chafodd yr un capten eiriadur Groeg a Thestament Newydd Groeg iddo ar stondin lyfrau. Ar gyfer ei "
        "adlewyrchydd mawr cafodd ddisg garw o wydr o St Helens, a’i falu a’i loywi â llaw, ag emeri ac yna â rouge, am naw "
        "neu ddeg diwrnod, heb durn, nes y gallai weld ei wyneb yn glir yn y drych.[[cite:f22a-smiles-jj]]",
        "Gwnaeth hefyd fowntin cyhydeddol ar dribed, a’i raddfeydd ar gyfer esgyniad cywir, gogwyddiad ac asimwth wedi eu cerfio’n "
        "ddestlus ar lechen, ac ar gyfer ei sbectrosgop malodd brismau o’r ffenestri to a ddefnyddid mewn llongau.[[cite:f22a-smiles-jj]]",
        "## Bardd Bryngwyn Bach",
        "Roedd yn fardd hefyd, a edmygid yn ei ardal, yn ysgrifennu yn Gymraeg ac yn arwyddo’i hun yn Ioan Bryngwyn Bach. "
        "Argraffodd Smiles ddwy o’i gerddi yn Saesneg W. Cadwalladr Davies. Yn ‘The Telescope’ mae’r offeryn yn pwyntio tua’r "
        "nef ac yn ysgubo’r awyr ‘with eagle glances’, ac nid yw byth yn ofni treiddio i affwys dywyll y gofod.[[cite:f22a-smiles-jj]] "
        "Felly rhoddodd y bachgen fferm o Ddwyran, a fu unwaith yn ymguddio yn llyfrgell pregethwr i ddarllen, ei delesgopau a’i "
        "farddoniaeth i’r sêr.",
    ],
)

# ---- Rhain
ADD["person:rhain"] = dict(
    en=[
        "## The Seven Cantrefs",
        "Under all his names, Rhain was remembered as the ruler of wide lands. The scholar Lewys ab Edward, in a manuscript now "
        "in the Peniarth collection, wrote of ‘the seven cantrevs of Rein dremrydd ap Brychan Brycheinoc’: the three cantrefs "
        "of Brycheiniog, the three of Rhwng Gwy a Hafren, the land between the Wye and the Severn, and the cantref of "
        "Buellt.[[cite:f22a-wcd-rhain]]",
        "In the same manuscript he wrote of ‘Rhain ap Brychan, whence Rhieinwg’. Peter Bartrum took these two notes to mean "
        "that Rhain ruled a land called Rhieinwg, which perhaps took in Brycheiniog, Rhwng Gwy a Hafren, which is Radnorshire, "
        "and Buellt.[[cite:f22a-wcd-rhain]]",
        "## Regin on the Stone",
        "His name is an old one. The early pedigrees in Harleian MS 3859 write it Regin, from the Latin Reginus, and "
        "Baring-Gould and Fisher noted that the name seems to occur on an early inscribed stone at Conwyl Caio, in the hills "
        "of Carmarthenshire.[[cite:f22a-lbs-rhain]] Nor was he the only Rhain of the old pedigrees: Bartrum sets him beside Rhain Hael and Rhain ap Cadwgon.[[cite:f22a-wcd-rhain]]",
        "His resting place, too, needs a careful eye. The Cognatio says he lies at Llandyfaelog, but there are three places of "
        "that name, two in Brycheiniog and one in Cydweli, in Ystrad Tywi. Another version names Llanfaelog, but Bartrum held "
        "that this is meant for Llandyfaelog too.[[cite:f22a-wcd-rhain]]",
        "The pedigrees keep him in his right place among the kings. In the line of the kings of Brycheiniog in Jesus College MS 20 he is correctly called ‘Rein dremrud m. Brachan’, father of Rhigeneu, and Bartrum showed that a later note placing him ‘in Manaw’ is an error, taken from the entry for his brother Cynon.[[cite:f22a-wcd-rhain]]",
        "## The Palace in the Lake",
        "The kings who traced their line to Brychan through Rhain left one remarkable home behind them. In Llan-gors Lake, in "
        "the heart of Brycheiniog, is the only known crannog in Wales, an island built of brushwood and sandstone boulders, "
        "ringed with lines of oak-plank palisade. The tree-rings show that its timbers were felled between AD 889 and 893, and "
        "in the 880s Elise ap Tewdwr, king of Brycheiniog, had sought the overlordship of King Alfred.[[cite:g1b-br-crannog]]",
        "It was a royal site, where the ruler held court, gathered tribute, hunted and fished. Its building seems to show Irish "
        "influence, and an Irish master craftsman may have helped to build it, perhaps to strengthen the standing of the "
        "rulers and their claims to Irish ancestry. Among the finds were pieces of embroidered cloth and parts of a portable "
        "shrine. The island was excavated between 1989 and 1993 by National Museum Wales and Cardiff University.[[cite:g1b-br-crannog]]",
        "Those were hard years for the kingdom: in AD 894 Vikings ravaged Brycheiniog. Its end is told in the Anglo-Saxon Chronicle. In AD 916 the army of Æthelflæd of Mercia destroyed Brecenanmere and "
        "carried off ‘the king’s wife and thirty-three other persons’, and a charred layer on the island probably dates from "
        "that attack.[[cite:g1b-br-crannog]]",
    ],
    cy=[
        "## Y saith cantref",
        "Dan ei holl enwau, cofid Rhain fel rheolwr tiroedd eang. Ysgrifennodd yr ysgolhaig Lewys ab Edward, mewn llawysgrif sydd "
        "bellach yng nghasgliad Peniarth, am saith cantref Rhain Dremrudd ap Brychan Brycheiniog: tri chantref Brycheiniog, tri "
        "chantref Rhwng Gwy a Hafren, a chantref Buellt.[[cite:f22a-wcd-rhain]]",
        "Yn yr un llawysgrif ysgrifennodd mai o Rain ap Brychan y daeth Rhieinwg. Deallai Peter Bartrum y ddau nodyn hyn i olygu "
        "mai Rhain a reolai wlad o’r enw Rhieinwg, a oedd efallai’n cynnwys Brycheiniog, Rhwng Gwy a Hafren, sef Sir Faesyfed, "
        "a Buellt.[[cite:f22a-wcd-rhain]]",
        "## Regin ar y garreg",
        "Mae ei enw’n hen. Mae’r achau cynnar yn Llawysgrif Harley 3859 yn ei ysgrifennu’n Regin, o’r Lladin Reginus, a nododd "
        "Baring-Gould a Fisher ei bod yn ymddangos fod yr enw ar garreg arysgrifedig gynnar yng Nghynwyl Gaeo, ym mryniau Sir "
        "Gaerfyrddin.[[cite:f22a-lbs-rhain]] Ac nid ef oedd yr unig Rain yn yr hen achau: gesyd Bartrum ef ochr yn ochr â Rhain Hael a Rhain ap Cadwgon.[[cite:f22a-wcd-rhain]]",
        "Mae angen llygad gofalus ar fan ei orffwys hefyd. Dywed y Cognatio ei fod yn gorwedd yn Llandyfaelog, ond mae tri lle o’r "
        "enw hwnnw, dau ym Mrycheiniog ac un yng Nghydweli, yn Ystrad Tywi. Mae fersiwn arall yn enwi Llanfaelog, ond barnai "
        "Bartrum mai Llandyfaelog a olygir yno hefyd.[[cite:f22a-wcd-rhain]]",
        "Mae’r achau yn ei gadw yn ei briod le ymhlith y brenhinoedd. Yn llinach brenhinoedd Brycheiniog yn Llawysgrif Coleg Iesu 20 fe’i gelwir yn gywir yn ‘Rein dremrud m. Brachan’, tad Rhigeneu, a dangosodd Bartrum mai gwall yw nodyn diweddarach sy’n ei osod ‘ym Manaw’, wedi ei gymryd o’r cofnod am ei frawd Cynon.[[cite:f22a-wcd-rhain]]",
        "## Y llys yn y llyn",
        "Gadawodd y brenhinoedd a olrheiniai eu llinach i Frychan drwy Rain un cartref rhyfeddol ar eu hôl. Yn Llyn Syfaddan, "
        "yng nghanol Brycheiniog, mae’r unig grannog y gwyddys amdano yng Nghymru, ynys o frysgwydd a meini tywodfaen, a llinellau "
        "o balis o estyll derw o’i chwmpas. Dengys cylchoedd y coed i’w choed gael eu cwympo rhwng 889 a 893 OC, ac yn yr 880au "
        "roedd Elise ap Tewdwr, brenin Brycheiniog, wedi ceisio arglwyddiaeth y Brenin Alffred.[[cite:g1b-br-crannog]]",
        "Safle brenhinol ydoedd, lle cynhaliai’r rheolwr ei lys, casglu teyrnged, hela a physgota. Mae ei adeiladwaith fel petai’n "
        "dangos dylanwad Gwyddelig, a gall fod meistr grefftwr o Iwerddon wedi helpu i’w godi, efallai i gryfhau safle’r "
        "rheolwyr a’u hawl i dras Wyddelig. Ymhlith y darganfyddiadau roedd darnau o frethyn wedi ei frodio a rhannau o greirfa "
        "gludadwy. Cloddiwyd yr ynys rhwng 1989 a 1993 gan Amgueddfa Cymru a Phrifysgol Caerdydd.[[cite:g1b-br-crannog]]",
        "Blynyddoedd caled oedd y rheini i’r deyrnas: yn 894 OC anrheithiodd y Llychlynwyr Frycheiniog. Adroddir ei ddiwedd yng Nghronicl yr Eingl-Sacsoniaid. Yn 916 OC dinistriodd byddin Æthelflæd o Fersia Brecenanmere a "
        "chipio ‘gwraig y brenin a thri ar ddeg ar hugain o bobl eraill’, ac mae haen olosg ar yr ynys yn perthyn i’r ymosodiad "
        "hwnnw yn ôl pob tebyg.[[cite:g1b-br-crannog]]",
    ],
)

# ---- Dr William Price and cremation
ADD["event:Dr William Price and cremation"] = dict(
    en=[
        "## The Round Houses of Glyntaf",
        "Long before Llantrisant, Price had left his mark on the hillside above Pontypridd. In 1838–9 he built at Glyntaf a "
        "pair of round towers, three stages high, flanking wrought-iron gates, with wings of two storeys, together with a "
        "‘Druidic museum’ close to the Rocking Stone on Pontypridd Common.[[cite:f22a-cadw-roundhouses]] The Rhondda Cynon Taf "
        "heritage trail describes the Round Houses as the entrance to a house and museum of druidism that he "
        "planned.[[cite:g47-rct-wprice]]",
        "The towers were built with care. In their lower and middle stages each has three narrow windows with triangular heads, and in the upper stage two, and the wings behind them hold cottages.[[cite:f22a-cadw-roundhouses]]",
        "The museum itself, a round house of four storeys, was pulled down about 1950. But the towers still stand on "
        "Graig-yr-Helfa Road, their walls rendered and painted white, and Cadw has listed them as part of a striking group in "
        "a commanding position above the town, and for their link with Dr Price.[[cite:f22a-cadw-roundhouses]]",
        "## A Doctor for the Workers",
        "The third son of the Reverend William Price and his wife Mary, Price had come to that district as a young surgeon.[[cite:f22a-dwb-price]] In 1827 he moved to Nantgarw as surgeon to the ironmaster Francis "
        "Crawshay, and he practised at the Brown Lenox chainworks. He set up one of the first co-operative stores, and an "
        "early health service for the workers of the district.[[cite:g47-rct-wprice]]",
        "He was a leader in the Chartist rising of 1839, but he spoke out against the use of force, and afterwards he had to "
        "flee to France.[[cite:g47-rct-wprice]] France drew him back again and again: his last visit to Paris was in 1860, and in 1861 he visited Boulogne.[[cite:f22a-dwb-price]]",
        "## The Trial at Cardiff",
        "When he tried to burn the body of his son on East Caerlan, Price was brought before Mr Justice Stephen at the Glamorgan "
        "assizes in 1884 on a double charge: of trying to cremate the body instead of burying it, and of trying to cremate it "
        "so as to prevent an inquest.[[cite:f22a-dwb-price]] At his trial in Cardiff in February 1884, Price "
        "conducted his own defence and was acquitted.[[cite:g47-rct-wprice]]",
        "In court, it is said, he would call his young daughter, whom he styled ‘Iarlles Morganwg’, the Countess of "
        "Glamorgan, ‘my learned counsel’. As a result of the trial, the legality of cremation was "
        "established.[[cite:f22a-dwb-price]]",
        "## The Last Fire on Caerlan",
        "The heritage trail of Rhondda Cynon Taf remembers him as a Chartist, an arch druid and the pioneer of the legalisation of cremation. Price died at Llantrisant on 23 January 1893, and 20,000 people gathered on the same hilltop for his "
        "cremation.[[cite:g47-rct-wprice]] His body was burned, though not exactly as he had set out in the explicit and "
        "detailed instructions of his will.[[cite:f22a-dwb-price]] The doctor who had stood trial for a fire on that hill was "
        "given one there himself, in the sight of twenty thousand people, and the cremation he had fought for became, by the "
        "Act of 1902, the right of all.",
    ],
    cy=[
        "## Tai crwn Glyn-taf",
        "Ymhell cyn Llantrisant, roedd Price wedi gadael ei ôl ar y llethr uwchlaw Pontypridd. Yn 1838–9 cododd yng Nglyn-taf bâr "
        "o dyrau crwn, tri llawr o uchder, o boptu gatiau haearn gyr, gydag esgyll deulawr, ynghyd ag ‘amgueddfa dderwyddol’ "
        "ger y Maen Chwŷf ar Gomin Pontypridd.[[cite:f22a-cadw-roundhouses]] Mae llwybr treftadaeth Rhondda Cynon Taf yn "
        "disgrifio’r Tai Crwn fel mynedfa i dŷ ac amgueddfa derwyddiaeth a gynlluniodd.[[cite:g47-rct-wprice]]",
        "Codwyd y tyrau’n ofalus. Yn eu lloriau isaf a chanol mae gan bob un dair ffenestr gul â phennau trionglog, a dwy yn y llawr uchaf, ac mae bythynnod yn yr esgyll y tu ôl iddynt.[[cite:f22a-cadw-roundhouses]]",
        "Tynnwyd yr amgueddfa ei hun, tŷ crwn pedwar llawr, i lawr tua 1950. Ond mae’r tyrau’n sefyll o hyd ar Heol Graig-yr-Helfa, "
        "a’u muriau wedi eu rendro a’u peintio’n wyn, ac mae Cadw wedi eu rhestru fel rhan o grŵp trawiadol mewn safle amlwg "
        "uwchlaw’r dref, ac am eu cysylltiad â Dr Price.[[cite:f22a-cadw-roundhouses]]",
        "## Meddyg i’r gweithwyr",
        "Yn llawfeddyg ifanc y daethai Price, trydydd mab y Parchedig William Price a’i wraig Mary, i’r ardal honno.[[cite:f22a-dwb-price]] Yn 1827 symudodd i Nantgarw yn llawfeddyg i’r meistr haearn Francis "
        "Crawshay, a bu’n ymarfer yng ngwaith cadwyni Brown Lenox. Sefydlodd un o’r siopau cydweithredol cyntaf, a gwasanaeth "
        "iechyd cynnar i weithwyr yr ardal.[[cite:g47-rct-wprice]]",
        "Roedd yn un o arweinwyr gwrthryfel y Siartwyr yn 1839, ond condemniodd ddefnyddio grym, ac wedyn bu’n rhaid iddo ffoi i "
        "Ffrainc.[[cite:g47-rct-wprice]] Tynnai Ffrainc ef yn ôl dro ar ôl tro: ei ymweliad olaf â Pharis oedd yn 1860, ac yn 1861 ymwelodd â Boulogne.[[cite:f22a-dwb-price]]",
        "## Yr achos yng Nghaerdydd",
        "Wedi iddo geisio llosgi corff ei fab ar Gaerlan Ddwyreiniol, dygwyd Price gerbron yr Ustus Stephen ym mrawdlys Morgannwg yn 1884 "
        "ar gyhuddiad deublyg: o geisio amlosgi’r corff yn lle ei gladdu, ac o geisio’i amlosgi er mwyn rhwystro "
        "cwest.[[cite:f22a-dwb-price]] Yn ei achos yng Nghaerdydd ym mis Chwefror 1884, "
        "amddiffynnodd Price ei hun a’i gael yn ddieuog.[[cite:g47-rct-wprice]]",
        "Yn y llys, meddir, galwai ei ferch fach, a alwai’n ‘Iarlles Morganwg’, yn ‘my learned counsel’, ei gwnsler dysgedig. O "
        "ganlyniad i’r achos sefydlwyd fod amlosgi’n gyfreithlon.[[cite:f22a-dwb-price]]",
        "## Y tân olaf ar Gaerlan",
        "Mae llwybr treftadaeth Rhondda Cynon Taf yn ei gofio fel Siartydd, archdderwydd ac arloeswr y frwydr i wneud amlosgi’n gyfreithlon. Bu farw Price yn Llantrisant ar 23 Ionawr 1893, a daeth 20,000 o bobl ynghyd ar yr un bryn ar gyfer ei "
        "amlosgi.[[cite:g47-rct-wprice]] Llosgwyd ei gorff, er nad yn union fel y gosododd allan yng nghyfarwyddiadau pendant a "
        "manwl ei ewyllys.[[cite:f22a-dwb-price]] Cafodd y meddyg a safodd ei brawf am dân ar y bryn hwnnw dân yno ei hun, yng "
        "ngŵydd ugain mil o bobl, a daeth yr amlosgi y bu’n ymladd drosto, drwy Ddeddf 1902, yn hawl i bawb.",
    ],
)
