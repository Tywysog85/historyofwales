"""Five-minute top-ups, batch b18b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
         "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)")
LLOYD1 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, 1911",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. I, 1911")
LLOYD2 = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, 1911",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II, 1911")
LBS4 = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. IV, 1913",
        "S. Baring-Gould a J. Fisher, The Lives of the British Saints, cyf. IV, 1913")

# ================================================================ people/billy-hughes
_c("f18b-portrait-hughes", ("National Portrait Gallery, Canberra", "Oriel Bortreadau Genedlaethol, Canberra"),
   "Portrait of a Nation: William Morris Hughes",
   ("National Portrait Gallery of Australia", "Oriel Bortreadau Genedlaethol Awstralia"),
   ("The only child of Welsh parents, William and Jane Hughes, born in London in 1862; after his mother died he lived "
    "in Wales and went to the local grammar school; he reached Brisbane in 1884 and worked in farm and labouring jobs "
    "outside the city, then in Sydney as an oven-maker’s assistant; an informal adviser to the Wharf Labourers’ Union, "
    "he was drawn into the maritime strike, and in 1894 was regional organiser for the Amalgamated Shearers’ Union; after "
    "Labor’s win of 1908 Andrew Fisher made him Attorney-General, an office he held through three Labor governments; he "
    "was in England for the Imperial War Cabinet when the armistice was signed in November 1918 and came home from the "
    "peace conferences to a hero’s welcome; he died at his home on 28 October 1952, a few days after his ninetieth "
    "birthday, and had a state funeral at St Andrew’s Cathedral, Sydney.",
    "Unig blentyn rhieni Cymreig, William a Jane Hughes, a aned yn Llundain yn 1862; wedi marw ei fam bu’n byw yng "
    "Nghymru ac yn yr ysgol ramadeg leol; cyrhaeddodd Brisbane yn 1884 a gweithio ar ffermydd ac fel labrwr y tu allan "
    "i’r ddinas, yna yn Sydney fel cynorthwyydd i wneuthurwr ffyrnau; bu’n gynghorydd answyddogol i Undeb Llafurwyr y "
    "Cei, cafodd ei dynnu i’r streic forwrol, ac yn 1894 roedd yn drefnydd rhanbarthol i Undeb Unedig y Cneifwyr; wedi "
    "buddugoliaeth Llafur yn 1908 gwnaeth Andrew Fisher ef yn Dwrnai Cyffredinol, swydd a ddaliodd drwy dair llywodraeth "
    "Lafur; roedd yn Lloegr gyda Chabinet Rhyfel yr Ymerodraeth pan arwyddwyd y cadoediad ym mis Tachwedd 1918, a daeth "
    "adref o’r cynadleddau heddwch i groeso arwr; bu farw yn ei gartref ar 28 Hydref 1952, ychydig ddyddiau wedi ei ben-"
    "blwydd yn naw deg, a chafodd angladd gwladol yn Eglwys Gadeiriol Sant Andreas, Sydney."),
   "https://portrait.gov.au/portraitofanation/hughes-biography.html")

_c("f18b-nation-hughes", ("Nation.Cymru", "Nation.Cymru"),
   "It’s exactly a century since a Welsh speaking Aussie PM returned to Wales in triumph (27 August 2021)",
   ("Nation.Cymru", "Nation.Cymru"),
   ("Billy Hughes, born in London to Welsh parents in 1862, was sent at seven, after his mother died, to live with his "
    "Aunt Mary in Llandudno; in 1884, aged 22, he emigrated to Australia, worked as a labourer and became a trade union "
    "organiser, and about ten years later was elected to the New South Wales Parliament; Prime Minister 1915 to 1923; in "
    "1916 he went to Britain as part of the war cabinet, where he and Lloyd George spoke Welsh together; on 27 August "
    "1921 he made his last visit to his boyhood home, Bryn Rosa, Abbey Road, Llandudno, and on the trip unveiled the "
    "statue of Lloyd George on the Maes at Caernarfon; called the Little Digger for his wartime leadership, he took the "
    "salute at Sydney’s Anzac Day parade in a slouch hat given him by Gallipoli veterans; after his death a Commonwealth "
    "Bank chair was set out for him with his hat on it until 1974, and a plaque marks it; he was on an Australian stamp "
    "in 1972; he sat in the federal parliament from 1901 to 1952, longer than anyone else.",
    "Anfonwyd Billy Hughes, a aned yn Llundain i rieni Cymreig yn 1862, yn saith oed, wedi marw ei fam, i fyw gyda’i "
    "Fodryb Mary yn Llandudno; yn 1884, yn 22 oed, ymfudodd i Awstralia, gweithiodd fel labrwr a dod yn drefnydd undeb, "
    "a thua deng mlynedd wedyn fe’i hetholwyd i Senedd De Cymru Newydd; Prif Weinidog 1915 i 1923; yn 1916 aeth i "
    "Brydain yn rhan o’r cabinet rhyfel, lle siaradai ef a Lloyd George Gymraeg â’i gilydd; ar 27 Awst 1921 ymwelodd am "
    "y tro olaf â chartref ei fachgendod, Bryn Rosa, Abbey Road, Llandudno, ac ar y daith dadorchuddiodd gerflun Lloyd "
    "George ar y Maes yng Nghaernarfon; galwyd ef y Little Digger am ei arweiniad yn y rhyfel, a chymerai’r saliwt yng "
    "ngorymdaith Dydd Anzac Sydney mewn het slwtsh a roddwyd iddo gan gyn-filwyr Gallipoli; wedi ei farw gosodwyd cadair "
    "iddo yn y Commonwealth Bank a’i het arni hyd 1974, ac mae plac yn nodi hynny; roedd ar stamp yn Awstralia yn 1972; "
    "eisteddodd yn y senedd ffederal o 1901 hyd 1952, yn hwy na neb arall."),
   "https://nation.cymru/news/its-exactly-a-century-since-a-welsh-speaking-aussie-pm-returned-to-wales-in-triumph")

ADD["person:billy-hughes"] = dict(
    en=[
        "## Aunt Mary and Bryn Rosa",
        "The school in Ffordd Cwlach and the young resort under the Great Orme were the world of Billy’s boyhood, and the "
        "home that held him there was his aunt’s. He was the only child of Welsh parents, William and Jane Hughes, born in "
        "London in 1862.[[cite:f18b-portrait-hughes]] When his mother died, the boy was sent, at the age of seven, to live "
        "with his Aunt Mary in Llandudno.[[cite:f18b-nation-hughes]]",
        "Her house was Bryn Rosa, on Abbey Road. It was the home of his boyhood, and it stayed dear to him: years later, when "
        "he was the leader of a nation on the far side of the world, he came back to see it once more.[[cite:f18b-nation-hughes]]",
        "## A Working Man in Australia",
        "When he sailed for Australia in 1884 he was twenty-two years old.[[cite:f18b-nation-hughes]] He landed at "
        "Brisbane and took farm and labouring jobs outside the city, and in Sydney he found work as an oven-maker’s "
        "assistant.[[cite:f18b-portrait-hughes]]",
        "It was among the working men of the waterfront that he began to make his mark. He became an informal adviser to "
        "the Wharf Labourers’ Union and was drawn into the maritime strike, and in 1894 he was the regional organiser of "
        "the Amalgamated Shearers’ Union.[[cite:f18b-portrait-hughes]] About ten years after he landed he was elected to "
        "the Parliament of New South Wales,[[cite:f18b-nation-hughes]] the step before the federal House where he would "
        "sit for the rest of his life.",
        "After Labor’s victory of 1908 the Prime Minister, Andrew Fisher, made him Attorney-General, an office he held "
        "through three Labor governments.[[cite:f18b-portrait-hughes]] It was the schooling of the man who would lead his "
        "country through the war.",
        "## Two Cymry in the War Cabinet",
        "In 1916 Billy went to Britain to discuss the war. There he spoke Cymraeg with David Lloyd George, who became "
        "Prime Minister of Britain that December.[[cite:f18b-nation-hughes]] That is the plain record behind the stories of "
        "their Morse messages: two men brought up in north Wales, sitting at the table where the war was run, and "
        "speaking their own language.",
        "He was in England again, for the Imperial War Cabinet, when the armistice was signed in November 1918, and he "
        "came home from the peace conferences to a hero’s welcome.[[cite:f18b-portrait-hughes]] The soldiers knew him as "
        "the Little Digger, for his leadership in the war, and for years he took the salute at Sydney’s Anzac Day "
        "parade, wearing a slouch hat that the men of Gallipoli had given him.[[cite:f18b-nation-hughes]]",
        "## Home to Wales, 1921",
        "On 27 August 1921 he made his last visit to the house of his boyhood, Bryn Rosa on Abbey Road. On the same "
        "journey he unveiled the statue of Lloyd George that still stands on the Maes at Caernarfon, one "
        "Cymraeg-speaking prime minister honouring the other in the heart of Gwynedd.[[cite:f18b-nation-hughes]]",
        "Billy died at his home on 28 October 1952, just over a month after his ninetieth birthday, and he was given a state "
        "funeral at St Andrew’s Cathedral in Sydney.[[cite:f18b-portrait-hughes]] Australia did not let him go easily. "
        "After his death a chair was set out for him at the Commonwealth Bank, with his hat upon it, until 1974, and a "
        "plaque now marks the custom; in 1972 his face was put on an Australian postage stamp.[[cite:f18b-nation-hughes]]",
        "He had sat in the federal parliament from 1901 until his death, longer than anyone else.[[cite:f18b-nation-hughes]] "
        "From his aunt’s house on Abbey Road to the longest service in the history of that parliament, he stayed the boy "
        "from Llandudno who spoke the language of his parents.",
    ],
    cy=[
        "## Modryb Mary a Bryn Rosa",
        "Yr ysgol yn Ffordd Cwlach a’r dref wyliau ifanc dan y Gogarth oedd byd bachgendod Billy, a chartref ei fodryb "
        "oedd yn ei ddal yno. Ef oedd unig blentyn rhieni Cymreig, William a Jane Hughes, a aned yn Llundain yn "
        "1862.[[cite:f18b-portrait-hughes]] Pan fu farw ei fam, anfonwyd y bachgen, yn saith oed, i fyw gyda’i Fodryb "
        "Mary yn Llandudno.[[cite:f18b-nation-hughes]]",
        "Bryn Rosa, ar Abbey Road, oedd ei thŷ hi. Dyna gartref ei fachgendod, ac nid anghofiodd mohono: flynyddoedd "
        "wedyn, ac yntau’n arwain cenedl ar ochr bellaf y byd, daeth yn ôl i’w weld unwaith eto.[[cite:f18b-nation-hughes]]",
        "## Gweithiwr yn Awstralia",
        "Pan hwyliodd am Awstralia yn 1884 roedd yn ddwy ar hugain oed.[[cite:f18b-nation-hughes]] Glaniodd yn Brisbane "
        "a chymryd gwaith ar ffermydd ac fel labrwr y tu allan i’r ddinas, ac yn Sydney cafodd waith yn gynorthwyydd i "
        "wneuthurwr ffyrnau.[[cite:f18b-portrait-hughes]]",
        "Ymysg gweithwyr y cei y dechreuodd wneud ei farc. Daeth yn gynghorydd answyddogol i Undeb Llafurwyr y Cei a "
        "chafodd ei dynnu i’r streic forwrol, ac yn 1894 ef oedd trefnydd rhanbarthol Undeb Unedig y "
        "Cneifwyr.[[cite:f18b-portrait-hughes]] Tua deng mlynedd wedi iddo lanio fe’i hetholwyd i Senedd De Cymru "
        "Newydd,[[cite:f18b-nation-hughes]] y cam cyn y Tŷ ffederal lle byddai’n eistedd am weddill ei oes.",
        "Wedi buddugoliaeth Llafur yn 1908 gwnaeth y Prif Weinidog, Andrew Fisher, ef yn Dwrnai Cyffredinol, swydd a "
        "ddaliodd drwy dair llywodraeth Lafur.[[cite:f18b-portrait-hughes]] Dyna addysg y dyn a fyddai’n arwain ei wlad "
        "drwy’r rhyfel.",
        "## Dau Gymro yn y Cabinet Rhyfel",
        "Yn 1916 aeth Billy i Brydain i drafod y rhyfel. Yno siaradodd Gymraeg â David Lloyd George, a ddaeth yn Brif "
        "Weinidog Prydain ym mis Rhagfyr y flwyddyn honno.[[cite:f18b-nation-hughes]] Dyna’r cofnod plaen y tu ôl i’r straeon am eu "
        "negeseuon Morse: dau ddyn a fagwyd yng ngogledd Cymru, yn eistedd wrth y bwrdd lle’r oedd y rhyfel yn cael ei "
        "redeg, ac yn siarad eu hiaith eu hunain.",
        "Roedd yn Lloegr eto, gyda Chabinet Rhyfel yr Ymerodraeth, pan arwyddwyd y cadoediad ym mis Tachwedd 1918, a "
        "daeth adref o’r cynadleddau heddwch i groeso arwr.[[cite:f18b-portrait-hughes]] Roedd y milwyr yn ei adnabod fel "
        "y Little Digger, am ei arweiniad yn y rhyfel, ac am flynyddoedd cymerai’r saliwt yng ngorymdaith Dydd Anzac "
        "Sydney, yn gwisgo het slwtsh a roddodd dynion Gallipoli iddo.[[cite:f18b-nation-hughes]]",
        "## Adref i Gymru, 1921",
        "Ar 27 Awst 1921 ymwelodd am y tro olaf â thŷ ei fachgendod, Bryn Rosa ar Abbey Road. Ar yr un daith "
        "dadorchuddiodd gerflun Lloyd George sy’n dal i sefyll ar y Maes yng Nghaernarfon, un prif weinidog Cymraeg ei "
        "iaith yn anrhydeddu’r llall yng nghanol Gwynedd.[[cite:f18b-nation-hughes]]",
        "Bu Billy farw yn ei gartref ar 28 Hydref 1952, ychydig dros fis wedi ei ben-blwydd yn naw deg, a chafodd angladd "
        "gwladol yn Eglwys Gadeiriol Sant Andreas yn Sydney.[[cite:f18b-portrait-hughes]] Ni ollyngodd Awstralia ef yn "
        "hawdd. Wedi ei farw gosodwyd cadair iddo yn y Commonwealth Bank, a’i het arni, hyd 1974, ac mae plac bellach yn "
        "nodi’r arfer; yn 1972 rhoddwyd ei wyneb ar stamp post yn Awstralia.[[cite:f18b-nation-hughes]]",
        "Roedd wedi eistedd yn y senedd ffederal o 1901 hyd ei farw, yn hwy na neb arall.[[cite:f18b-nation-hughes]] O "
        "dŷ ei fodryb ar Abbey Road i’r gwasanaeth hwyaf yn hanes y senedd honno, arhosodd yn fachgen o Landudno a "
        "siaradai iaith ei rieni.",
    ],
)

# ================================================================ people/iestyn
_c("f18b-lewis-llaniestyn-mon", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Llaniestyn (Anglesey)", LEWIS,
   ("Llaniestyn, Anglesey, 3½ miles north-west of Beaumaris, 275 people; named from its church of St Iestyn, son of "
    "Geraint; nearly in the centre of the promontory between Beaumaris Roads and the Irish Sea, with views over the Menai "
    "Strait to the south and the Irish Sea to the north; the church was granted in 1243 by Prince Llywelyn to the priory "
    "he had lately founded at Llan-faes, and belonged to it at the Dissolution; the building is mostly of the fifteenth "
    "century, one of the plainest churches on the island, a single nave, but it holds the slab of the saint and a "
    "curious font probably of the twelfth century; the fourteenth-century slab, set upright in the wall for its "
    "preservation, shows the saint in priestly vestments, a staff in the right hand and an open scroll in the left, with "
    "a broad girdle and a hanging cord and tassel like those of the Franciscans, and few monumental figures in Wales "
    "surpass it in value; the inscription, as read by Daines Barrington and Pennant, names Gwenllian daughter of Madog "
    "and Gruffudd ap Gwilym; it is noticed in Rowlands’s Mona Antiqua Restaurata, an account was read to the Society of "
    "Antiquaries in 1776 and printed in Archaeologia, and Archaeologia Cambrensis for October 1847 has an engraving of "
    "it, with two views of the font.",
    "Llaniestyn, Môn, 3½ milltir i’r gogledd-orllewin o Fiwmares, 275 o bobl; wedi’i henwi o’i heglwys i Sant Iestyn, "
    "mab Geraint; bron yng nghanol y penrhyn rhwng Angorfa Biwmares a Môr Iwerddon, gyda golygfeydd dros Afon Menai i’r "
    "de a Môr Iwerddon i’r gogledd; rhoddwyd yr eglwys yn 1243 gan y Tywysog Llywelyn i’r priordy yr oedd newydd ei "
    "sefydlu yn Llan-faes, ac roedd yn eiddo iddo adeg y Diddymu; o’r bymthegfed ganrif yw’r rhan fwyaf o’r adeilad, un "
    "o eglwysi plaenaf yr ynys, corff yn unig, ond ynddi mae llech y sant a bedyddfaen hynod, o’r ddeuddegfed ganrif "
    "mae’n debyg; mae’r llech o’r bedwaredd ganrif ar ddeg, wedi’i gosod ar ei sefyll yn y wal i’w chadw, yn dangos y "
    "sant mewn gwisg offeiriad, ffon yn ei law dde a sgrôl agored yn ei law chwith, gyda gwregys llydan a chortyn a "
    "thasel yn hongian fel rhai’r Ffransisiaid, ac ychydig o ddelwau coffa yng Nghymru sy’n rhagori arni; mae’r arysgrif, "
    "fel y’i darllenwyd gan Daines Barrington a Pennant, yn enwi Gwenllian ferch Madog a Gruffudd ap Gwilym; sonnir "
    "amdani yn Mona Antiqua Restaurata Rowlands, darllenwyd hanes amdani i’r Society of Antiquaries yn 1776 a’i argraffu "
    "yn Archaeologia, ac mae engrafiad ohoni, gyda dau lun o’r bedyddfaen, yn Archaeologia Cambrensis Hydref 1847."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp56-69")

_c("f18b-lewis-llaniestyn-llyn", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Llaniestyn (Caernarfonshire)", LEWIS,
   ("Llaniestyn, Llŷn, 8 miles west of Pwllheli, 1,090 people; at the head of a small valley opening south, almost in "
    "the centre of the headland between the bays of Caernarfon and Cardigan; about 4,500 acres growing chiefly barley "
    "and oats; the village lies at the foot of Carn Madryn, a lofty, barren, isolated hill, once a stronghold of Rhodri "
    "and Maelgwn, sons of Owain Gwynedd, to whom this part of Wales belonged; a wall once ran round the summit and is "
    "traceable all the way, with foundations of round buildings inside it and many round and square buildings near the "
    "foot; the church of St Iestyn is spacious and handsome, partly late Norman and partly Early English, a nave, south "
    "aisle and chancel, 78 feet by 42, with about 500 sittings; five-sided pillars and round arches part the aisle from "
    "the nave, lancet windows light it, and fragments remain of the finely carved oak screen between chancel and nave.",
    "Llaniestyn, Llŷn, 8 milltir i’r gorllewin o Bwllheli, 1,090 o bobl; ar ben dyffryn bach yn agor tua’r de, bron yng "
    "nghanol y penrhyn rhwng baeau Caernarfon ac Aberteifi; tua 4,500 erw yn tyfu haidd a cheirch yn bennaf; mae’r pentref "
    "wrth droed Carn Madryn, bryn uchel, moel, unig, a fu’n un o gadarnleoedd Rhodri a Maelgwn, meibion Owain Gwynedd, "
    "a oedd biau’r rhan hon o Gymru; bu mur o amgylch y copa ac mae modd ei ddilyn yr holl ffordd, gyda sylfeini tai "
    "crwn y tu mewn iddo a llawer o adeiladau crwn a sgwâr ger y troed; mae eglwys Sant Iestyn yn eang a hardd, yn rhannol "
    "Normanaidd diweddar ac yn rhannol Seisnig Cynnar, corff, ystlys ddeheuol a changell, 78 troedfedd wrth 42, gyda thua "
    "500 o seddau; mae pileri pumochrog a bwâu crwn yn gwahanu’r ystlys oddi wrth y corff, ffenestri meinion yn ei "
    "goleuo, ac mae darnau ar ôl o’r sgrin dderw gerfiedig gain rhwng y gangell a’r corff."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp56-69")

_c("f18b-lbs4-seiriol", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. IV: S. Seiriol", LBS4,
   ("A seventeenth-century manuscript in the Iolo MSS says Seiriol was a saint of Côr Garmon, that Einion Frenin of Llŷn "
    "founded a côr at Penmon and set his brother over it as penrhaith, giving it lands, and that the men of Llychlyn, the "
    "Norse settlers, flocked to Côr Seiriol to gain useful and religious knowledge; Côr Seiriol and Côr Beuno were the "
    "most celebrated for learning in Gwynedd; Elaeth Frenin and Nidan were monks of Penmon; Gerald of Wales called the "
    "island Enis Lannach, the Ecclesiastical Island, inhabited by hermits living by manual labour and serving God; Sir "
    "John Wynn of Gwydir wrote that Seiriol had a pavement made from Priestholm to Penmaen Mawr to walk dry from his "
    "church to his chapel, and later caused a way to be cut through the rock, the only passage of that strait, from "
    "Dwygyfylchi to Llanfairfechan, ‘the kinges highway’; John Ray in 1662 mentioned the large paved causeway visible at "
    "low water; there is a walled Ffynnon Seiriol in the parish of Llaniestyn, some three miles from Penmon church, on "
    "Penhwnllys farm, on the way to Clorach; Seiriol was one of the ‘Seven Blessed Cousins’ who went on pilgrimage to "
    "Rome; Lewis Glyn Cothi in the fifteenth century invokes his protection.",
    "Mae llawysgrif o’r ail ganrif ar bymtheg yn Llawysgrifau Iolo yn dweud bod Seiriol yn sant yng Nghôr Garmon, i "
    "Einion Frenin o Lŷn sefydlu côr ym Mhenmon a gosod ei frawd drosto’n benrhaith, gan roi tiroedd iddo, ac i wŷr "
    "Llychlyn, y gwladychwyr Llychlynnaidd, heidio i Gôr Seiriol i gael dysg fuddiol a chrefyddol; Côr Seiriol a Chôr "
    "Beuno oedd enwocaf am ddysg yng Ngwynedd; roedd Elaeth Frenin a Nidan yn fynaich ym Mhenmon; galwodd Gerallt Gymro’r "
    "ynys yn Enis Lannach, yr Ynys Eglwysig, lle trigai meudwyaid yn byw ar waith eu dwylo ac yn gwasanaethu Duw; "
    "ysgrifennodd Syr John Wynn o Wedir i Seiriol beri gwneud palmant o Ynys Seiriol i Benmaen-mawr i gerdded yn sych o’i "
    "eglwys i’w gapel, ac wedyn beri torri ffordd drwy’r graig, yr unig dramwyfa drwy’r culfan hwnnw, o Ddwygyfylchi i "
    "Lanfairfechan, ‘the kinges highway’; soniodd John Ray yn 1662 am y sarn fawr balmantog i’w gweld ar drai; mae "
    "Ffynnon Seiriol furiog ym mhlwyf Llaniestyn, tua thair milltir o eglwys Penmon, ar fferm Penhwnllys, ar y ffordd i "
    "Glorach; roedd Seiriol yn un o’r ‘Saith Gefnder Gwynfydedig’ a aeth ar bererindod i Rufain; mae Lewis Glyn Cothi yn "
    "y bymthegfed ganrif yn galw am ei nawdd."),
   "https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

ADD["person:iestyn"] = dict(
    en=[
        "## The Church Granted to Llan-faes",
        "From the sea roads of Cornwall and Brittany, Iestyn’s story comes home to his two churches in Gwynedd, and first "
        "to Llaniestyn in Môn. In 1841 it was a small parish of 275 people, three and a half miles from Beaumaris, set "
        "almost in the middle of the headland between Beaumaris Roads and the Irish Sea, with wide views over the Menai "
        "Strait to the south and the open sea to the north. Its name, Samuel Lewis wrote, comes from its church of St "
        "Iestyn, son of Geraint.[[cite:f18b-lewis-llaniestyn-mon]]",
        "The church, Lewis records, was granted in 1243 by Prince Llywelyn to the priory he had lately founded at "
        "Llan-faes, and it belonged to that house until the Dissolution. The building that stands today is mostly of the "
        "fifteenth century, one of the plainest churches on the island, a single nave and nothing more. But it holds two "
        "treasures: Iestyn’s carved slab, and a remarkable font, probably of the twelfth "
        "century.[[cite:f18b-lewis-llaniestyn-mon]]",
        "## The Slab Through Antiquaries’ Eyes",
        "Lewis saw the slab where it stands now, set upright in the wall to keep it safe. He describes the saint in a "
        "priest’s vestments, a staff in his right hand and an open scroll in his left, with a broad girdle round his "
        "waist, from which hangs a cord and tassel like those worn by the Franciscans. He thought few monumental figures "
        "in Wales were of greater worth to the student of the past.[[cite:f18b-lewis-llaniestyn-mon]]",
        "The inscription had been read in different ways. The reading Lewis gives, from Daines Barrington and Thomas "
        "Pennant, names the givers as Gwenllian, daughter of Madog, and Gruffudd ap Gwilym. Henry Rowlands noticed the "
        "slab in his Mona Antiqua Restaurata; an account of it was read to the Society of Antiquaries in 1776 and printed "
        "in Archaeologia; and an engraving of it, with two views of the font, appeared in Archaeologia Cambrensis in "
        "October 1847.[[cite:f18b-lewis-llaniestyn-mon]]",
        "## Llaniestyn in Llŷn",
        "Iestyn’s other church stands far to the west, in a parish of 1,090 people eight miles from Pwllheli, at the head "
        "of a small valley that opens to the south, almost in the middle of the great headland between the bays of "
        "Caernarfon and Cardigan.[[cite:f18b-lewis-llaniestyn-llyn]]",
        "Lewis found it a spacious and handsome church, partly late Norman and partly Early English: a nave, south aisle "
        "and chancel, seventy-eight feet long and forty-two wide, with about 500 seats. Pillars of five sides with round "
        "arches part the aisle from the nave, slender lancet windows light it, and pieces still remained of the finely "
        "carved oak screen that once divided the chancel from the nave.[[cite:f18b-lewis-llaniestyn-llyn]]",
        "## Under Carn Madryn",
        "The village lies at the foot of Carn Madryn, a high, bare hill standing alone, which Lewis calls one of the "
        "strongholds of Rhodri and Maelgwn, sons of Owain Gwynedd, to whom this part of Wales belonged. A wall once ran "
        "round its summit and can still be traced all the way round; within it are the foundations of round buildings, and "
        "at the foot of the hill are the remains of many more, round and square.[[cite:f18b-lewis-llaniestyn-llyn]]",
        "So the saint of the royal house of Dumnonia gave his name to a parish watched over by a fortress of the princes "
        "of Gwynedd. And the friendship of the saints of Môn reaches into his Anglesey parish too. In Llaniestyn, on "
        "Penhwnllys farm, some three miles from Penmon church on the way to Clorach, there is a walled Ffynnon Seiriol, on "
        "the road that Seiriol took to meet Cybi, Iestyn’s own nephew.[[cite:f18b-lbs4-seiriol]]",
    ],
    cy=[
        "## Yr Eglwys a Roddwyd i Lan-faes",
        "O ffyrdd môr Cernyw a Llydaw, daw hanes Iestyn adref at ei ddwy eglwys yng Ngwynedd, ac yn gyntaf at Laniestyn ym "
        "Môn. Yn 1841 plwyf bach o 275 o bobl ydoedd, tair milltir a hanner o Fiwmares, bron yng nghanol y penrhyn rhwng "
        "Angorfa Biwmares a Môr Iwerddon, gyda golygfeydd eang dros Afon Menai i’r de a’r môr agored i’r gogledd. Daw ei "
        "enw, ysgrifennodd Samuel Lewis, o’i eglwys i Sant Iestyn, mab Geraint.[[cite:f18b-lewis-llaniestyn-mon]]",
        "Rhoddwyd yr eglwys, medd Lewis, yn 1243 gan y Tywysog Llywelyn i’r priordy yr oedd newydd ei sefydlu yn "
        "Llan-faes, ac roedd yn eiddo i’r tŷ hwnnw hyd y Diddymu. O’r bymthegfed ganrif yw’r rhan fwyaf o’r adeilad sy’n "
        "sefyll heddiw, un o eglwysi plaenaf yr ynys, un corff a dim mwy. Ond mae dau drysor ynddi: llech gerfiedig "
        "Iestyn, a bedyddfaen hynod, o’r ddeuddegfed ganrif mae’n debyg.[[cite:f18b-lewis-llaniestyn-mon]]",
        "## Y Llech yng Ngolwg yr Hynafiaethwyr",
        "Gwelodd Lewis y llech lle mae’n sefyll heddiw, wedi’i gosod ar ei sefyll yn y wal i’w chadw’n ddiogel. Mae’n "
        "disgrifio’r sant mewn gwisg offeiriad, ffon yn ei law dde a sgrôl agored yn ei law chwith, gyda gwregys llydan am "
        "ei ganol, a chortyn a thasel yn hongian ohono fel y rhai a wisgai’r Ffransisiaid. Credai mai ychydig o ddelwau "
        "coffa yng Nghymru oedd o fwy o werth i fyfyriwr y gorffennol.[[cite:f18b-lewis-llaniestyn-mon]]",
        "Roedd yr arysgrif wedi’i darllen mewn gwahanol ffyrdd. Mae’r darlleniad a rydd Lewis, gan Daines Barrington a "
        "Thomas Pennant, yn enwi’r rhoddwyr yn Gwenllian, ferch Madog, a Gruffudd ap Gwilym. Soniodd Henry Rowlands am y "
        "llech yn ei Mona Antiqua Restaurata; darllenwyd hanes amdani i’r Society of Antiquaries yn 1776 a’i argraffu yn "
        "Archaeologia; ac ymddangosodd engrafiad ohoni, gyda dau lun o’r bedyddfaen, yn Archaeologia Cambrensis ym mis "
        "Hydref 1847.[[cite:f18b-lewis-llaniestyn-mon]]",
        "## Llaniestyn yn Llŷn",
        "Mae eglwys arall Iestyn ymhell i’r gorllewin, mewn plwyf o 1,090 o bobl wyth milltir o Bwllheli, ar ben dyffryn "
        "bach sy’n agor tua’r de, bron yng nghanol y penrhyn mawr rhwng baeau Caernarfon ac "
        "Aberteifi.[[cite:f18b-lewis-llaniestyn-llyn]]",
        "Cafodd Lewis hi’n eglwys eang a hardd, yn rhannol Normanaidd diweddar ac yn rhannol Seisnig Cynnar: corff, "
        "ystlys ddeheuol a changell, saith deg wyth troedfedd o hyd a phedwar deg dau o led, gyda thua 500 o seddau. Mae "
        "pileri pumochrog a bwâu crwn yn gwahanu’r ystlys oddi wrth y corff, ffenestri meinion yn ei goleuo, ac roedd "
        "darnau ar ôl o hyd o’r sgrin dderw gerfiedig gain a fu unwaith yn rhannu’r gangell oddi wrth y "
        "corff.[[cite:f18b-lewis-llaniestyn-llyn]]",
        "## Dan Garn Madryn",
        "Mae’r pentref wrth droed Carn Madryn, bryn uchel, moel, ar ei ben ei hun, a eilw Lewis yn un o gadarnleoedd "
        "Rhodri a Maelgwn, meibion Owain Gwynedd, a oedd biau’r rhan hon o Gymru. Bu mur unwaith o amgylch ei gopa, ac mae "
        "modd ei ddilyn yr holl ffordd o’i amgylch o hyd; y tu mewn iddo mae sylfeini tai crwn, ac wrth droed y bryn mae "
        "olion llawer mwy, yn grwn ac yn sgwâr.[[cite:f18b-lewis-llaniestyn-llyn]]",
        "Felly rhoddodd sant o dŷ brenhinol Dumnonia ei enw i blwyf dan wyliadwriaeth caer tywysogion Gwynedd. Ac mae "
        "cyfeillgarwch saint Môn yn cyrraedd ei blwyf yn yr ynys hefyd. Yn Llaniestyn, ar fferm Penhwnllys, tua thair "
        "milltir o eglwys Penmon ar y ffordd i Glorach, mae Ffynnon Seiriol furiog, ar y ffordd a gymerai Seiriol i "
        "gyfarfod â Chybi, nai Iestyn ei hun.[[cite:f18b-lbs4-seiriol]]",
    ],
)

# ================================================================ battles/mon-raided-again
_c("f18b-lloyd1-maredudd", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales, vol. I, chapter X, ‘The Age of the Sea-Rovers’ (pp. 344–352)", LLOYD1,
   ("Owain ap Hywel Dda ruled Deheubarth until 988; the chronicle and genealogies of Harleian MS 3859 were compiled in "
    "his reign, the chronicle based on the annals kept at St Davids and the first pedigree tracing Owain’s descent from "
    "Cunedda, Maelgwn and Rhodri the Great; as Owain grew old his son Maredudd took his place and proved his mettle by "
    "conquering Gwynedd from Cadwallon ab Ieuaf in 986; the thirteen years of Maredudd’s rule (986–999) were a contrast "
    "to the confusion before, for he held both north and south Wales and opposed a bold front to the English and the "
    "Norse; he raided Maes Hyfaidd, the plain of Radnor; in dealing with the sea-rovers he showed an alert and "
    "resourceful spirit, redeeming their captives with a large ransom; the Bruts call him ‘clotuorussaf vrenhin y "
    "brytanyeit’, most famous king of the Britons, a title he did not undeserve; on his death Gwynedd went to Cynan ap "
    "Hywel ab Ieuaf, who ruled 999–1005; Godfrey son of Harold carried two thousand captives from Anglesey in 987, and in "
    "989 Maredudd redeemed very many of his subjects from thraldom at one penny a head; Dublin was the centre of Norse "
    "power in the western seas, where Anlaf Cuaran ruled from about 945 to 980, followed by his sons Gluniarainn "
    "(Iron-knee) and Sitric of the Silken Beard; the house of Limerick, masters also of the Hebrides and Man, is more "
    "prominent in Wales; Magnus son of Harold came down on Penmon in 971, and his brother Godfrey, who followed him about "
    "977, led fleets to Wales four times: Anglesey in 972 and 980, Dyfed in 982, and Anglesey again in 987, when a "
    "thousand were left dead; in 999 St Davids was pillaged and Bishop Morgeneu slain.",
    "Rheolodd Owain ap Hywel Dda Ddeheubarth hyd 988; lluniwyd cronicl ac achau Llawysgrif Harley 3859 yn ei deyrnasiad, "
    "y cronicl ar sail yr annalau a gedwid yn Nhyddewi a’r ach gyntaf yn olrhain tras Owain o Gunedda, Maelgwn a Rhodri "
    "Mawr; wrth i Owain heneiddio cymerodd ei fab Maredudd ei le a dangos ei ddewrder drwy oresgyn Gwynedd oddi ar "
    "Gadwallon ab Ieuaf yn 986; roedd tair blynedd ar ddeg rheolaeth Maredudd (986–999) yn wahanol i’r dryswch cynt, "
    "oherwydd daliai ogledd a de Cymru a safai’n hy yn erbyn y Saeson a’r Llychlynwyr; ymosododd ar Faes Hyfaidd, gwastad "
    "Maesyfed; wrth ymdrin â’r môr-ladron dangosodd ysbryd effro a dyfeisgar, gan ryddhau eu caethion â phridwerth mawr; "
    "geilw’r Brutiau ef yn ‘clotuorussaf vrenhin y brytanyeit’, teitl a haeddai; ar ei farw aeth Gwynedd i Gynan ap Hywel "
    "ab Ieuaf, a deyrnasodd 999–1005; dygodd Gothfrith fab Harald ddwy fil o gaethion o Fôn yn 987, ac yn 989 rhyddhaodd "
    "Maredudd lawer iawn o’i bobl o gaethiwed ar geiniog y pen; Dulyn oedd canolfan grym y Llychlynwyr yn y moroedd "
    "gorllewinol, lle teyrnasai Anlaf Cuaran o tua 945 hyd 980, a’i feibion Gluniarainn (Glin Haearn) a Sitric Farf Sidan "
    "ar ei ôl; mae tŷ Limerick, a oedd hefyd yn feistri ar Ynysoedd Heledd a Manaw, yn amlycach yng Nghymru; disgynnodd "
    "Magnus fab Harald ar Benmon yn 971, ac arweiniodd ei frawd Gothfrith, a’i dilynodd tua 977, lynges i Gymru bedair "
    "gwaith: Môn yn 972 a 980, Dyfed yn 982, a Môn eto yn 987, pan adawyd mil yn farw; yn 999 ysbeiliwyd Tyddewi a "
    "lladdwyd yr Esgob Morgeneu."),
   "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

ADD["battle:mon993"] = dict(
    en=[
        "## Maredudd, King of North and South",
        "The raid of Ascension Thursday fell in the reign of the strongest Welsh king of his age. Maredudd ab Owain, "
        "grandson of Hywel Dda, had taken his father’s place as Owain ap Hywel grew too old for war, and he proved himself "
        "at the outset by winning Gwynedd from Cadwallon ab Ieuaf in 986.[[cite:f18b-lloyd1-maredudd]]",
        "J. E. Lloyd counts thirteen years of his rule, from 986 to 999, and finds them a contrast to the confusion that "
        "came before: Maredudd held both north and south Wales, and he stood boldly against the English and the Norse "
        "alike. He led a raid into Maes Hyfaidd, the plain of Radnor, and the Bruts give him the title ‘clotuorussaf "
        "vrenhin y brytanyeit’, the most famous king of the Britons, a title Lloyd thought he had "
        "earned.[[cite:f18b-lloyd1-maredudd]]",
        "## The King’s Ransom",
        "Maredudd met the raiders with more than the sword. In 987 Godfrey son of Harold had carried two thousand captives "
        "away from Môn, and in 989 Maredudd redeemed a great many of his people from slavery, at a cost of one penny a "
        "head. Lloyd saw in it the alert and resourceful spirit of the king, who freed the captives of the sea-rovers by "
        "paying a great ransom.[[cite:f18b-lloyd1-maredudd]]",
        "His father, too, had worked to keep the memory of his house. Lloyd shows that the chronicle and the pedigrees "
        "preserved in Harleian MS 3859 were put together in the reign of Owain ap Hywel Dda. The chronicle was drawn from "
        "the annals kept at St Davids, and the first of the pedigrees traces Owain’s own descent from Cunedda, Maelgwn "
        "and Rhodri the Great.[[cite:f18b-lloyd1-maredudd]] So the island’s sufferings in these years were written down "
        "by men who served the very house that stood against the raiders.",
        "## The Sea Kings of Dublin and the Isles",
        "The men who fell on Môn came from a wide sea world. The centre of their power in the western seas was Dublin, "
        "where Anlaf Cuaran ruled from about 945 until 980, followed by his sons Gluniarainn, Iron-knee, and Sitric of "
        "the Silken Beard. Yet Lloyd found the kings of Limerick, who were also masters of the Hebrides and the Isle of "
        "Man, more often in the story of Wales.[[cite:f18b-lloyd1-maredudd]]",
        "Of that line, Magnus son of Harold came down on Penmon in 971, and his brother Godfrey, who followed him about "
        "977, led his ships to Wales four times: to Môn in 972 and again in 980, to Dyfed in 982, and in 987 to Môn a "
        "third time, when a thousand of the Cymry were left dead on the field. Lloyd called him the most persistent foe "
        "the Welsh had in the age of Maredudd.[[cite:f18b-lloyd1-maredudd]]",
        "## After Maredudd",
        "When Maredudd died in 999, Lloyd writes, his work was undone. Gwynedd went back to the line of Idwal the Bald in "
        "Cynan ap Hywel ab Ieuaf, who ruled for six years, from 999 to 1005. The danger from the sea was as real as "
        "ever: in that same year of 999 St Davids was plundered and its bishop, Morgeneu, was "
        "killed.[[cite:f18b-lloyd1-maredudd]]",
        "The raid of Ascension Thursday was one blow among many, then, in a long half-century of storms from the sea. But "
        "the king who ransomed his people at a penny a head, and the island that was struck again and again and still "
        "kept its people and its name, are the true ending of the story.",
    ],
    cy=[
        "## Maredudd, Brenin y Gogledd a’r De",
        "Daeth cyrch Dydd Iau Dyrchafael yn nheyrnasiad brenin cryfaf Cymru yn ei oes. Roedd Maredudd ab Owain, ŵyr Hywel "
        "Dda, wedi cymryd lle ei dad wrth i Owain ap Hywel fynd yn rhy hen i ryfela, a dangosodd ei werth o’r dechrau drwy "
        "ennill Gwynedd oddi ar Gadwallon ab Ieuaf yn 986.[[cite:f18b-lloyd1-maredudd]]",
        "Mae J. E. Lloyd yn cyfrif tair blynedd ar ddeg o’i reolaeth, o 986 hyd 999, ac yn eu cael yn wahanol i’r dryswch "
        "a fu o’u blaen: daliai Maredudd ogledd a de Cymru, a safai’n hy yn erbyn y Saeson a’r Llychlynwyr fel ei gilydd. "
        "Arweiniodd gyrch i Faes Hyfaidd, gwastad Maesyfed, ac mae’r Brutiau’n rhoi iddo’r teitl ‘clotuorussaf vrenhin y "
        "brytanyeit’, brenin clodforusaf y Brytaniaid, teitl a enillodd, ym marn Lloyd.[[cite:f18b-lloyd1-maredudd]]",
        "## Pridwerth y Brenin",
        "Cyfarfu Maredudd â’r ysbeilwyr â mwy na’r cleddyf. Yn 987 roedd Gothfrith fab Harald wedi cludo dwy fil o "
        "gaethion o Fôn, ac yn 989 rhyddhaodd Maredudd lawer iawn o’i bobl o gaethiwed, ar gost o geiniog y pen. Gwelai "
        "Lloyd yn hyn ysbryd effro a dyfeisgar y brenin, a ryddhaodd gaethion y môr-ladron drwy dalu pridwerth "
        "mawr.[[cite:f18b-lloyd1-maredudd]]",
        "Roedd ei dad hefyd wedi gweithio i gadw cof ei dŷ. Mae Lloyd yn dangos i’r cronicl a’r achau a gadwyd yn "
        "Llawysgrif Harley 3859 gael eu llunio yn nheyrnasiad Owain ap Hywel Dda. Tynnwyd y cronicl o’r annalau a gedwid "
        "yn Nhyddewi, ac mae’r gyntaf o’r achau yn olrhain tras Owain ei hun o Gunedda, Maelgwn a Rhodri "
        "Mawr.[[cite:f18b-lloyd1-maredudd]] Felly ysgrifennwyd dioddefaint yr ynys yn y blynyddoedd hyn gan ddynion a "
        "wasanaethai’r union dŷ a safai yn erbyn yr ysbeilwyr.",
        "## Brenhinoedd Môr Dulyn a’r Ynysoedd",
        "Daeth y dynion a ymosododd ar Fôn o fyd môr eang. Canolfan eu grym yn y moroedd gorllewinol oedd Dulyn, lle "
        "teyrnasai Anlaf Cuaran o tua 945 hyd 980, a’i feibion Gluniarainn, Glin Haearn, a Sitric Farf Sidan ar ei ôl. "
        "Ond cafodd Lloyd fod brenhinoedd Limerick, a oedd hefyd yn feistri ar Ynysoedd Heledd ac Ynys Manaw, yn amlach "
        "yn hanes Cymru.[[cite:f18b-lloyd1-maredudd]]",
        "O’r llinach honno, disgynnodd Magnus fab Harald ar Benmon yn 971, ac arweiniodd ei frawd Gothfrith, a’i dilynodd "
        "tua 977, ei longau i Gymru bedair gwaith: i Fôn yn 972 ac eto yn 980, i Ddyfed yn 982, ac yn 987 i Fôn am y "
        "trydydd tro, pan adawyd mil o’r Cymry yn farw ar y maes. Galwodd Lloyd ef y gelyn mwyaf dyfal a gafodd y Cymry "
        "yn oes Maredudd.[[cite:f18b-lloyd1-maredudd]]",
        "## Wedi Maredudd",
        "Pan fu farw Maredudd yn 999, medd Lloyd, dadwnaed ei waith. Aeth Gwynedd yn ôl i linach Idwal Foel yng Nghynan ap "
        "Hywel ab Ieuaf, a deyrnasodd am chwe blynedd, o 999 hyd 1005. Roedd perygl y môr mor real ag erioed: yn yr un "
        "flwyddyn, 999, ysbeiliwyd Tyddewi a lladdwyd ei hesgob, Morgeneu.[[cite:f18b-lloyd1-maredudd]]",
        "Un ergyd ymysg llawer oedd cyrch Dydd Iau Dyrchafael, felly, mewn hanner canrif hir o stormydd o’r môr. Ond y "
        "brenin a brynodd ryddid ei bobl ar geiniog y pen, a’r ynys a drawyd dro ar ôl tro ac a gadwodd ei phobl a’i henw "
        "er hynny, yw gwir ddiwedd yr hanes.",
    ],
)

# ================================================================ people/carwyn-jones
_c("f18b-senedd-ref2011", ("Senedd Research", "Ymchwil y Senedd"),
   "Results of the March 2011 Referendum (Research paper 11/017)",
   ("National Assembly for Wales, Members’ Research Service", "Cynulliad Cenedlaethol Cymru, Gwasanaeth Ymchwil yr Aelodau"),
   ("The referendum of 3 March 2011 on the Assembly’s law-making powers asked: ‘Do you want the Assembly now to be able "
    "to make laws on all matters in the 20 subject areas it has powers for?’; the official result was 63.5 per cent yes "
    "and 36.5 per cent no, on a turnout of 35.6 per cent; 21 of the 22 local authorities voted yes; the highest yes vote "
    "was in Gwynedd, 76.0 per cent, and the highest no vote in Monmouthshire, 50.6 per cent; turnout ranged from 27.0 "
    "per cent in Wrexham to 44.4 per cent in Carmarthenshire; the 1997 referendum had a turnout of 50.3 per cent.",
    "Gofynnodd refferendwm 3 Mawrth 2011 ar bwerau deddfu’r Cynulliad: ‘A ydych yn dymuno i’r Cynulliad allu llunio "
    "deddfau ar bob mater yn yr 20 maes pwnc y mae ganddo bwerau ynddynt?’; y canlyniad swyddogol oedd 63.5 y cant o "
    "blaid a 36.5 y cant yn erbyn, a 35.6 y cant wedi pleidleisio; pleidleisiodd 21 o’r 22 awdurdod lleol o blaid; yng "
    "Ngwynedd yr oedd y bleidlais gryfaf o blaid, 76.0 y cant, ac yn Sir Fynwy y bleidlais gryfaf yn erbyn, 50.6 y cant; "
    "amrywiai’r nifer a bleidleisiodd o 27.0 y cant yn Wrecsam i 44.4 y cant yn Sir Gaerfyrddin; 50.3 y cant a "
    "bleidleisiodd yn refferendwm 1997."),
   "https://www.assembly.wales/media/gclkwa5f/11-017-english.pdf")

_c("f18b-caerobs-ref2011", ("Caerphilly Observer", "Caerphilly Observer"),
   "Wales votes Yes in Assembly referendum (4 March 2011)",
   ("Caerphilly Observer", "Caerphilly Observer"),
   ("Wales voted yes by 517,132 votes (63.49 per cent) to 297,380 (36.51 per cent); the Assembly could now pass laws in "
    "its 20 devolved areas, such as health and education, without the consent of the UK Government; the First Minister, "
    "Carwyn Jones, said: ‘Today an old nation came of age.’",
    "Pleidleisiodd Cymru o blaid o 517,132 o bleidleisiau (63.49 y cant) i 297,380 (36.51 y cant); gallai’r Cynulliad "
    "bellach basio deddfau yn ei 20 maes datganoledig, megis iechyd ac addysg, heb gydsyniad Llywodraeth y DU; meddai’r "
    "Prif Weinidog, Carwyn Jones: ‘Today an old nation came of age.’"),
   "https://caerphilly.observer/news/26207/wales-votes-yes-in-assembly-referendum")

_c("f18b-leg-wlm2011", ("legislation.gov.uk", "legislation.gov.uk"),
   "Welsh Language (Wales) Measure 2011 (nawm 1): introductory text",
   ("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
   ("A Measure of the National Assembly for Wales to make provision about the official status of the Welsh language in "
    "Wales; to provide for a Welsh Language Partnership Council; to establish the Office of Welsh Language Commissioner "
    "and an Advisory Panel to the Commissioner; to promote and facilitate the use of Welsh and treat it no less "
    "favourably than English; to make standards relating to Welsh, with duties to comply and rights arising from them; "
    "to provide for investigation of interference with the freedom to use Welsh; to establish a Welsh Language Tribunal; "
    "and to abolish the Welsh Language Board and Welsh language schemes; passed by the Assembly on 7 December 2010 and "
    "approved by Her Majesty in Council on 9 February 2011.",
    "Mesur gan Gynulliad Cenedlaethol Cymru i wneud darpariaeth ynghylch statws swyddogol y Gymraeg yng Nghymru; i "
    "ddarparu ar gyfer Cyngor Partneriaeth y Gymraeg; i sefydlu Swyddfa Comisiynydd y Gymraeg a Phanel Cynghori i’r "
    "Comisiynydd; i hybu a hwyluso defnyddio’r Gymraeg a’i thrin heb fod yn llai ffafriol na’r Saesneg; i wneud safonau "
    "ynghylch y Gymraeg, gyda dyletswyddau i gydymffurfio a hawliau’n codi ohonynt; i ymchwilio i ymyrryd â’r rhyddid i "
    "ddefnyddio’r Gymraeg; i sefydlu Tribiwnlys y Gymraeg; ac i ddiddymu Bwrdd yr Iaith Gymraeg a chynlluniau iaith "
    "Gymraeg; pasiwyd gan y Cynulliad ar 7 Rhagfyr 2010 a’i gymeradwyo gan Ei Mawrhydi yn y Cyfrin Gyngor ar 9 Chwefror 2011."),
   "https://www.legislation.gov.uk/mwa/2011/1/introduction")

ADD["person:carwyn-jones"] = dict(
    en=[
        "## An Old Nation Comes of Age",
        "From the lawyer’s chambers and the minister’s desk, his story leads to the day that defined his time as First "
        "Minister. On 3 March 2011 the people of Wales were asked: ‘Do you want the Assembly now to be able to make laws on "
        "all matters in the 20 subject areas it has powers for?’ 63.5 per cent voted yes and 36.5 per cent no, on a "
        "turnout of 35.6 per cent.[[cite:f18b-senedd-ref2011]]",
        "Every part of Wales but one said yes: 21 of the 22 local authorities, with the strongest yes vote in Gwynedd, at 76 "
        "per cent, and the highest turnout in Carmarthenshire, at 44.4 per cent. At the referendum of 1997, which first set up the Assembly, the turnout had been 50.3 per cent.[[cite:f18b-senedd-ref2011]]",
        "When the result was declared, with 517,132 votes for and 297,380 against, Carwyn spoke for the country in a "
        "single line: ‘Today an old nation came of age.’ From then on the Assembly could pass laws in its twenty fields, "
        "health and education among them, without first seeking the consent of the UK "
        "Government.[[cite:f18b-caerobs-ref2011]]",
        "## Cymraeg in the Law of Wales",
        "In the same winter Cymraeg itself was given new standing in law. On 7 December 2010 the Assembly passed the Welsh "
        "Language (Wales) Measure, and it was approved by the Queen in Council on 9 February 2011.[[cite:f18b-leg-wlm2011]]",
        "The Measure set out the official status of Cymraeg in Wales. It created a Welsh Language Partnership Council and "
        "the Office of the Welsh Language Commissioner, with a panel to advise the Commissioner. It made provision for "
        "treating Cymraeg no less favourably than English, through standards that bodies must keep and rights for people "
        "to see them kept, for looking into any interference with the freedom to use the language, and for a Welsh "
        "Language Tribunal. The Welsh Language Board came to an end, but some bodies still operate language "
        "schemes under the 1993 Act.[[cite:f18b-leg-wlm2011]]",
        "For a First Minister brought up in a Cymraeg-speaking family in Bridgend, who had served as minister for "
        "education, culture and Cymraeg, it was a law close to his own life.",
        "## Pen-y-bont ar Ogwr",
        "The town that gave him his title in the House of Lords has a long story of its own. Samuel Lewis, in 1849, found "
        "Bridgend a thriving market town on both banks of the Ogmore, with Oldcastle on the east bank and Newcastle on the "
        "west, two names taken from early Norman strongholds, and two stone bridges joining them, one a modern bridge of "
        "three arches.[[cite:t10-lewis-bridgend]]",
        "Its Saturday market was known for corn, in a market place built by the Earl of Dunraven, and its fairs on "
        "Ascension Day and 17 November were chiefly for cattle and cheese. Petty sessions were held there, and the "
        "election of the members of parliament for the county, and a station of the South Wales Railway was soon to be "
        "built close by.[[cite:t10-lewis-bridgend]]",
        "Freestone much like Portland stone was quarried near the town, and its Unitarian chapel had been endowed chiefly "
        "by the forebears of Dr Richard Price; George Cadogan Morgan, Price’s nephew, born in Bridgend, wrote Lectures on "
        "Electricity.[[cite:t10-lewis-bridgend]] From that old market town on the Ogmore came the barrister who led Wales "
        "through the years when its own parliament won the power to make its own laws.",
    ],
    cy=[
        "## Hen Genedl yn Dod i’w Hoed",
        "O siambrau’r cyfreithiwr a desg y gweinidog, mae ei hanes yn arwain at y dydd a ddiffiniodd ei gyfnod yn Brif "
        "Weinidog. Ar 3 Mawrth 2011 gofynnwyd i bobl Cymru: ‘A ydych yn dymuno i’r Cynulliad allu llunio deddfau ar bob "
        "mater yn yr 20 maes pwnc y mae ganddo bwerau ynddynt?’ Pleidleisiodd 63.5 y cant o blaid a 36.5 y cant yn "
        "erbyn, a 35.6 y cant wedi bwrw pleidlais.[[cite:f18b-senedd-ref2011]]",
        "Dywedodd pob rhan o Gymru ond un ie: 21 o’r 22 awdurdod lleol, gyda’r bleidlais gryfaf o blaid yng Ngwynedd, 76 "
        "y cant, a’r nifer uchaf yn pleidleisio yn Sir Gaerfyrddin, 44.4 y cant. Yn refferendwm 1997, a sefydlodd y Cynulliad yn y lle cyntaf, 50.3 y cant a bleidleisiodd.[[cite:f18b-senedd-ref2011]]",
        "Pan gyhoeddwyd y canlyniad, gyda 517,132 o bleidleisiau o blaid a 297,380 yn erbyn, siaradodd Carwyn dros y wlad "
        "mewn un frawddeg: ‘Today an old nation came of age’, heddiw daeth hen genedl i’w hoed. O hynny ymlaen gallai’r "
        "Cynulliad basio deddfau yn ei ugain maes, iechyd ac addysg yn eu plith, heb ofyn yn gyntaf am gydsyniad "
        "Llywodraeth y DU.[[cite:f18b-caerobs-ref2011]]",
        "## Y Gymraeg yng Nghyfraith Cymru",
        "Yn yr un gaeaf rhoddwyd safle newydd i’r Gymraeg ei hun yn y gyfraith. Ar 7 Rhagfyr 2010 pasiodd y Cynulliad "
        "Fesur y Gymraeg (Cymru), a’i gymeradwyo gan y Frenhines yn y Cyfrin Gyngor ar 9 Chwefror 2011.[[cite:f18b-leg-wlm2011]]",
        "Gosododd y Mesur statws swyddogol y Gymraeg yng Nghymru. Creodd Gyngor Partneriaeth y Gymraeg a Swyddfa "
        "Comisiynydd y Gymraeg, gyda phanel i gynghori’r Comisiynydd. Gwnaeth ddarpariaeth ar gyfer trin y Gymraeg heb "
        "fod yn llai ffafriol na’r Saesneg, drwy safonau y mae’n rhaid i gyrff eu cadw a hawliau i bobl weld eu cadw, ar "
        "gyfer ymchwilio i unrhyw ymyrraeth â’r rhyddid i ddefnyddio’r iaith, ac ar gyfer Tribiwnlys y Gymraeg. Daeth "
        "Bwrdd yr Iaith Gymraeg i ben, ond mae rhai cyrff yn dal i weithredu cynlluniau iaith o dan Ddeddf 1993.[[cite:f18b-leg-wlm2011]]",
        "I Brif Weinidog a fagwyd ar aelwyd Gymraeg ym Mhen-y-bont, ac a fu’n weinidog addysg, diwylliant a’r Gymraeg, "
        "roedd hon yn ddeddf yn agos at ei fywyd ei hun.",
        "## Pen-y-bont ar Ogwr",
        "Mae gan y dref a roddodd iddo ei deitl yn Nhŷ’r Arglwyddi hanes hir ei hun. Yn 1849 cafodd Samuel Lewis "
        "Ben-y-bont yn dref farchnad lewyrchus ar ddwy lan Ogwr, gyda’r Hen Gastell ar y lan ddwyreiniol a’r Castell "
        "Newydd ar y lan orllewinol, dau enw a gymerwyd o gadarnleoedd Normanaidd cynnar, a dwy bont garreg yn eu cysylltu, "
        "un ohonynt yn bont newydd o dri bwa.[[cite:t10-lewis-bridgend]]",
        "Roedd ei marchnad ddydd Sadwrn yn enwog am ŷd, mewn neuadd farchnad a godwyd gan Iarll Dunraven, a’i ffeiriau ar "
        "Ddydd Iau Dyrchafael ac ar 17 Tachwedd yn bennaf ar gyfer gwartheg a chaws. Cynhelid y sesiynau bach yno, ac "
        "etholiad aelodau seneddol y sir, ac roedd gorsaf Rheilffordd De Cymru ar fin cael ei chodi gerllaw.[[cite:t10-lewis-bridgend]]",
        "Cloddid carreg nadd debyg iawn i garreg Portland ger y dref, ac roedd ei chapel Undodaidd wedi’i waddoli’n "
        "bennaf gan hynafiaid Dr Richard Price; ysgrifennodd George Cadogan Morgan, nai Price, a aned ym Mhen-y-bont, "
        "Lectures on Electricity.[[cite:t10-lewis-bridgend]] O’r hen dref farchnad honno ar lan Ogwr y daeth y "
        "bargyfreithiwr a arweiniodd Gymru drwy’r blynyddoedd pan enillodd ei senedd ei hun yr hawl i lunio ei deddfau ei hun.",
    ],
)

# ================================================================ battles/cynfael-castle
_c("f18b-lloyd2-cynfael", ("Lloyd, History of Wales", "Lloyd, History of Wales"),
   "A History of Wales, vol. II, chapter XIV, ‘Owain Gwynedd’ (pp. 489–491)", LLOYD2,
   ("Cadwaladr had to a conspicuous degree the open-handed liberality which was in popular estimation the prime virtue "
    "of a prince; the attack on Meirionnydd in 1147 has rather the aspect of a private venture by Owain’s sons Hywel and "
    "Cynan, though Owain may have had a hand in it; Hywel came from the south, from his lands in Ceredigion, Cynan from "
    "the north, where he probably held Ardudwy, and between them they swept the cantref from end to end; Cadwaladr had "
    "built a castle at Cynfael and entrusted it to Morfran, abbot of the neighbouring clas of Tywyn; its works were strong "
    "and its keeper proof against threats and bribes; at last it was stormed; in a note, remains of entrenchments are "
    "still to be seen behind the farm of Bryn Castell, not far from the Cynfal of today; ‘y ty gwyn’ of the Bruts is "
    "always taken to be Whitland, but it is wildly improbable that a Cistercian abbot, in the early austere days of that "
    "order, should hold a castle for a Welsh prince sixty miles from his monastery; the difficulty is solved if the true "
    "form is ‘y tywyn’ and Morfran the head of the clas there; tradition says Cadwaladr married a lady of the house of "
    "Clare, and ‘Alicia de Clara’ was his wife before 1153, in all probability a daughter of Richard fitz Gilbert, sister "
    "of Earl Gilbert of Hertford and niece of Earl Ranulf of Chester.",
    "Roedd gan Gadwaladr i raddau amlwg yr haelioni agored a ystyrid gan y bobl yn brif rinwedd tywysog; mae golwg "
    "menter breifat gan feibion Owain, Hywel a Chynan, ar yr ymosodiad ar Feirionnydd yn 1147, er efallai fod gan Owain "
    "ran ynddo; daeth Hywel o’r de, o’i diroedd yng Ngheredigion, a Chynan o’r gogledd, lle daliai Ardudwy mae’n debyg, "
    "a rhyngddynt ysgubasant y cantref o ben i ben; roedd Cadwaladr wedi codi castell yng Nghynfael a’i ymddiried i "
    "Forfran, abad clas cyfagos Tywyn; roedd ei amddiffynfeydd yn gryf a’i geidwad yn ddi-syfl rhag bygythion a "
    "llwgrwobrwyon; o’r diwedd fe’i cymerwyd drwy ymosod; mewn nodyn, mae olion ffosydd i’w gweld o hyd y tu ôl i fferm "
    "Bryn Castell, heb fod ymhell o Gynfal heddiw; tybir bob amser mai Hendy-gwyn yw ‘y ty gwyn’ y Brutiau, ond mae’n "
    "hynod annhebygol y byddai abad Sistersaidd, yn nyddiau llym cynnar yr urdd, yn dal castell i dywysog Cymreig drigain "
    "milltir o’i fynachlog; datrysir yr anhawster os ‘y tywyn’ yw’r gwir ffurf a Morfran yn bennaeth y clas yno; dywed "
    "traddodiad i Gadwaladr briodi gwraig o dŷ Clare, ac roedd ‘Alicia de Clara’ yn wraig iddo cyn 1153, merch Richard fitz "
    "Gilbert yn ôl pob tebyg, chwaer i’r Iarll Gilbert o Hertford a nith i’r Iarll Ranulf o Gaer."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_c("f18b-lewis-towyn", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Towyn (Tywyn, Meirionnydd)", LEWIS,
   ("Tywyn, a market town and bathing place about a mile from the sea near the mouth of the Dysynni, 2,907 people with "
    "Aberdyfi; St Cadfan’s well in a field below the church, once open, had been enclosed as two baths with dressing "
    "rooms; the church is dedicated to St Cadfan, a native of Armorica who is said to have come to Britain with other "
    "missionaries about the beginning of the sixth century and afterwards to have been abbot of Bardsey; it is a "
    "spacious and ancient cruciform church in the Norman style; on the north side of the chancel, under arched canopies, "
    "are two effigies, one in a winding sheet thought to be Cadfan, the other in armour, Gruffudd ab Adda of Dolgoch; St "
    "Cadfan’s Stone, seven and a half feet long, is carved with inscriptions in very ancient characters, almost illegible, "
    "and once stood upright against a tomb in the churchyard; the produce of small charities in the township of Cynfal "
    "Fawr (‘Cynval Vawr’) was lately directed to the support of a school.",
    "Tywyn, tref farchnad a lle ymdrochi tua milltir o’r môr ger aber Dysynni, 2,907 o bobl gydag Aberdyfi; roedd ffynnon "
    "Sant Cadfan mewn cae islaw’r eglwys, a fu’n agored, wedi’i chau’n ddau faddon gydag ystafelloedd newid; mae’r eglwys "
    "wedi’i chysegru i Sant Cadfan, brodor o Armorica y dywedir iddo ddod i Brydain gyda chenhadon eraill tua dechrau’r "
    "chweched ganrif ac wedyn fod yn abad Enlli; eglwys eang, hynafol ar ffurf croes yn null y Normaniaid yw hi; ar ochr "
    "ogleddol y gangell, dan fwâu, mae dwy ddelw, un mewn amdo y tybir mai Cadfan yw, a’r llall mewn arfwisg, Gruffudd ab "
    "Adda o Ddolgoch; mae Carreg Cadfan, saith troedfedd a hanner o hyd, wedi’i cherfio ag arysgrifau mewn llythrennau "
    "hynafol iawn, bron yn annarllenadwy, a safai unwaith ar ei thraed yn erbyn bedd yn y fynwent; trowyd cynnyrch "
    "elusennau bach yn nhreflan Cynfal Fawr (‘Cynval Vawr’) yn ddiweddar at gynnal ysgol."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp396-405")

ADD["battle:cynfael1147"] = dict(
    en=[
        "## Where Did Cynfael Stand?",
        "The chronicle places Cynfael only in Meirionnydd, but J. E. Lloyd looked for it on the ground. Behind the farm of "
        "Bryn Castell, not far from the Cynfal of his own day, he found remains of entrenchments still to be "
        "seen.[[cite:f18b-lloyd2-cynfael]] The name lives on in the parish of Tywyn, where Samuel Lewis, in 1849, "
        "recorded the township of Cynfal Fawr, ‘Cynval Vawr’, whose small charities had lately been turned to the support "
        "of a school.[[cite:f18b-lewis-towyn]]",
        "Lloyd saw, too, how the brothers closed on it. Hywel came from the south, from his own lands in Ceredigion; Cynan "
        "came from the north, where he probably held Ardudwy; and between them they swept the cantref from end to end. "
        "Lloyd thought the attack had the look of a venture of the two young princes themselves, though their father may "
        "have had a hand in it.[[cite:f18b-lloyd2-cynfael]]",
        "## The Abbot of Tywyn",
        "Who, then, was Morfran? The Brut calls him abbot of the Tŷ Gwyn, the White House, and the name has always been "
        "taken for Whitland, Y Tŷ Gwyn ar Daf. Lloyd thought that most unlikely: a Cistercian abbot, in the early and "
        "strict days of that order, would hardly hold a castle for a Welsh prince sixty miles from his own "
        "monastery.[[cite:f18b-lloyd2-cynfael]]",
        "His answer was that the true reading is ‘y tywyn’, and that Morfran was the head of the clas, the old mother "
        "church, at Tywyn in Meirionnydd, close by the castle he kept.[[cite:f18b-lloyd2-cynfael]] If Lloyd is right, "
        "Morfran was a man of the country, standing for his lord on his own ground, among his own people.",
        "## St Cadfan’s Church",
        "Morfran’s church, on that reading, was the great church of Saint Cadfan at Tywyn, near the mouth of the "
        "Dysynni. Lewis describes Cadfan as a native of Armorica, Brittany, who is said to have come to Britain with other "
        "missionaries about the beginning of the sixth century, and afterwards to have been abbot of "
        "Enlli.[[cite:f18b-lewis-towyn]]",
        "The church was spacious, ancient and built in the shape of a cross, in the Norman style. On the north side of "
        "the chancel, under arched canopies, lay two figures: one wrapped in a winding sheet and thought to be Cadfan, the "
        "other in armour, Gruffudd ab Adda of Dolgoch. There too was St Cadfan’s Stone, seven and a half feet long, carved "
        "with inscriptions in very ancient letters, which had once stood upright against a tomb in the "
        "churchyard.[[cite:f18b-lewis-towyn]] Below the church was Cadfan’s holy well, by Lewis’s day enclosed as two "
        "baths for those who came for a cure.[[cite:f18b-lewis-towyn]]",
        "## A Generous Prince",
        "For all the hard blows of 1147, Lloyd granted Cadwaladr the quality the Cymry prized above all in a prince: he "
        "had, to a conspicuous degree, an open-handed generosity.[[cite:f18b-lloyd2-cynfael]]",
        "He was a man of the border world as well as of Gwynedd. Tradition says he married a lady of the house of Clare, "
        "and Lloyd found that ‘Alicia de Clara’ was his wife before 1153, most likely a daughter of Richard fitz Gilbert, "
        "and so a niece of Earl Ranulf of Chester.[[cite:f18b-lloyd2-cynfael]] The castle of Cynfael was lost, but the "
        "honour of its keeper and the kinship of the house of Gwynedd outlasted the quarrel, as the end of Cadwaladr’s "
        "story shows.",
    ],
    cy=[
        "## Ble Safai Cynfael?",
        "Dim ond ym Meirionnydd y mae’r cronicl yn gosod Cynfael, ond chwiliodd J. E. Lloyd amdano ar y tir. Y tu ôl i "
        "fferm Bryn Castell, heb fod ymhell o Gynfal ei ddydd ef, cafodd olion ffosydd i’w gweld o "
        "hyd.[[cite:f18b-lloyd2-cynfael]] Mae’r enw’n fyw ym mhlwyf Tywyn, lle cofnododd Samuel Lewis, yn 1849, dreflan "
        "Cynfal Fawr, ‘Cynval Vawr’, yr oedd ei helusennau bach newydd eu troi at gynnal ysgol.[[cite:f18b-lewis-towyn]]",
        "Gwelodd Lloyd hefyd sut y caeodd y brodyr amdano. Daeth Hywel o’r de, o’i diroedd ei hun yng Ngheredigion; daeth "
        "Cynan o’r gogledd, lle daliai Ardudwy mae’n debyg; a rhyngddynt ysgubasant y cantref o ben i ben. Credai Lloyd "
        "fod golwg menter gan y ddau dywysog ifanc eu hunain ar yr ymosodiad, er efallai fod gan eu tad ran "
        "ynddo.[[cite:f18b-lloyd2-cynfael]]",
        "## Abad Tywyn",
        "Pwy, felly, oedd Morfran? Mae’r Brut yn ei alw’n abad y Tŷ Gwyn, a thybiwyd erioed mai Hendy-gwyn, Y Tŷ Gwyn ar "
        "Daf, yw’r enw. Credai Lloyd hynny’n annhebygol iawn: prin y byddai abad Sistersaidd, yn nyddiau cynnar a llym yr "
        "urdd honno, yn dal castell i dywysog Cymreig drigain milltir o’i fynachlog ei hun.[[cite:f18b-lloyd2-cynfael]]",
        "Ei ateb oedd mai ‘y tywyn’ yw’r gwir ddarlleniad, ac mai Morfran oedd pennaeth y clas, yr hen fam-eglwys, yn "
        "Nhywyn ym Meirionnydd, yn ymyl y castell a gadwai.[[cite:f18b-lloyd2-cynfael]] Os yw Lloyd yn iawn, gŵr o’r wlad "
        "oedd Morfran, yn sefyll dros ei arglwydd ar ei dir ei hun, ymysg ei bobl ei hun.",
        "## Eglwys Sant Cadfan",
        "Eglwys Morfran, ar y darlleniad hwnnw, oedd eglwys fawr Sant Cadfan yn Nhywyn, ger aber Dysynni. Mae Lewis yn "
        "disgrifio Cadfan fel brodor o Armorica, Llydaw, y dywedir iddo ddod i Brydain gyda chenhadon eraill tua dechrau’r "
        "chweched ganrif, a bod wedyn yn abad Enlli.[[cite:f18b-lewis-towyn]]",
        "Roedd yr eglwys yn eang, yn hynafol ac ar ffurf croes, yn null y Normaniaid. Ar ochr ogleddol y gangell, dan "
        "fwâu, gorweddai dwy ddelw: un wedi’i lapio mewn amdo y tybid mai Cadfan ydyw, a’r llall mewn arfwisg, Gruffudd ab "
        "Adda o Ddolgoch. Yno hefyd roedd Carreg Cadfan, saith troedfedd a hanner o hyd, wedi’i cherfio ag arysgrifau mewn "
        "llythrennau hynafol iawn, a safai unwaith ar ei thraed yn erbyn bedd yn y fynwent.[[cite:f18b-lewis-towyn]] "
        "Islaw’r eglwys roedd ffynnon sanctaidd Cadfan, wedi’i chau erbyn dyddiau Lewis yn ddau faddon i’r rhai a ddeuai "
        "i geisio iachâd.[[cite:f18b-lewis-towyn]]",
        "## Tywysog Hael",
        "Er holl ergydion caled 1147, rhoddodd Lloyd i Gadwaladr y rhinwedd a brisiai’r Cymry uwchlaw pob un mewn "
        "tywysog: roedd ganddo, i raddau amlwg, haelioni agored.[[cite:f18b-lloyd2-cynfael]]",
        "Roedd yn ŵr o fyd y gororau yn ogystal ag o Wynedd. Dywed traddodiad iddo briodi gwraig o dŷ Clare, a chafodd "
        "Lloyd fod ‘Alicia de Clara’ yn wraig iddo cyn 1153, merch Richard fitz Gilbert yn fwyaf tebyg, ac felly’n nith i’r "
        "Iarll Ranulf o Gaer.[[cite:f18b-lloyd2-cynfael]] Collwyd castell Cynfael, ond parhaodd anrhydedd ei geidwad a "
        "cheraint tŷ Gwynedd y tu hwnt i’r ffrae, fel y dengys diwedd hanes Cadwaladr.",
    ],
)

# ================================================================ people/david-thomas-iron
_c("f18b-cadw-neathabbey", ("Cadw", "Cadw"),
   "No. 2 Blast Furnace at former Neath Abbey Ironworks (listed building 82333)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("One of two very large late eighteenth-century blast furnaces of the Neath Abbey Ironworks, built in 1793 and "
    "designed by Peter Price, who had experience of furnaces in Britain and America; the works were developed by two "
    "Quaker families, the Foxes of Falmouth from 1792 and Joseph Tregelles Price from 1817, and under Price became "
    "famous for high-quality engineering, including locomotives, stationary engines and steamships; the works closed "
    "in 1886; the furnace, of rubble Pennant sandstone, square and tapering, is built against a rock face for ease of "
    "charging, some 19.8 metres high on a base about 11.6 metres square; listed Grade II* as one of two of the highest "
    "masonry blast furnaces ever built, part of the scheduled monument of Neath Abbey Ironworks.",
    "Un o ddwy ffwrnais chwyth fawr iawn o ddiwedd y ddeunawfed ganrif yng Ngwaith Haearn Abaty Nedd, a godwyd yn 1793 "
    "ac a gynlluniwyd gan Peter Price, a oedd yn gyfarwydd â ffwrneisi ym Mhrydain ac America; datblygwyd y gwaith gan "
    "ddau deulu o Grynwyr, teulu Fox o Falmouth o 1792 a Joseph Tregelles Price o 1817, a than Price daeth yn enwog am "
    "beirianwaith o safon uchel, gan gynnwys locomotifau, peiriannau sefydlog a llongau ager; caeodd y gwaith yn 1886; "
    "mae’r ffwrnais, o rwbel tywodfaen Pennant, yn sgwâr ac yn meinhau, wedi’i chodi yn erbyn wyneb craig i’w llwytho’n "
    "hwylus, tua 19.8 metr o uchder ar sylfaen tua 11.6 metr sgwâr; rhestredig Gradd II* fel un o ddwy o’r ffwrneisi "
    "chwyth maen uchaf a godwyd erioed, yn rhan o heneb gofrestredig Gwaith Haearn Abaty Nedd."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=82333")

ADD["person:david-thomas-iron"] = dict(
    en=[
        "## The Furnaces of Neath Abbey",
        "Before Ynyscedwyn, David learned his trade at Neath Abbey, and the works he joined in 1812 were among the great "
        "ironworks of Wales. They had been built up by two Quaker families, the Foxes of Falmouth from 1792 and Joseph "
        "Tregelles Price from 1817, and under Price they became famous for fine engineering: locomotives, stationary "
        "engines and steamships.[[cite:f18b-cadw-neathabbey]]",
        "Two very large blast furnaces were built there in 1793, designed by Peter Price, who knew the furnaces of both "
        "Britain and America. They stand against a rock face, so that they could be charged from above, and one of them "
        "rises some 19.8 metres from a base about 11.6 metres square. Cadw counts them among the highest masonry blast "
        "furnaces ever built, and lists the No. 2 furnace at Grade II*. The works closed in "
        "1886.[[cite:f18b-cadw-neathabbey]]",
        "## The Parish of Cadoxton",
        "The parish of his birth was one of the busiest in Wales. Samuel Lewis, in 1849, found Cadoxton-juxta-Neath as "
        "famous for its minerals, works and manufactures as for its scenery. Collieries, ironworks and tin, copper and "
        "spelter works employed most of its people: the Neath Abbey ironworks, the Crown and the Mines Royal copper and "
        "spelter works, the Aberdulais tin works, the Abernant and Onllwyn ironworks, and many "
        "collieries.[[cite:f10a-lewis-cadoxton]]",
        "The Neath canal and the Swansea and Neath Junction canal, joined by a handsome stone aqueduct at Aberdulais, "
        "carried all this down to the ships at Briton Ferry and Swansea, and the Vale of Neath railway was soon to run "
        "through the parish. In the old church, thought to date from about 1300, was the pedigree of the Williams family "
        "of Dyffryn, engraved on sheets of copper, reaching back to Iestyn ap Gwrgant, the last native prince of "
        "Glamorgan.[[cite:f10a-lewis-cadoxton]]",
        "## Ynyscedwyn, One of the Oldest Works",
        "The works at Ynyscedwyn, where David spent twenty years, were old even then. Lewis counted them among the oldest "
        "in the kingdom: in 1795 a pig of iron dated 1612 had been found in a cinder bank there. In his day there were "
        "seven blast furnaces, blown by a steam engine from the Neath Abbey company and by a machine of 1828 worked by a "
        "great water-wheel, so that the engineers of David’s first works helped to drive the furnaces of his "
        "second.[[cite:f11a-lewis-ystrad]]",
        "Lewis, writing a few years after the great discovery, set it down under the name of the master: about 1836, he "
        "says, George Crane, the managing partner, found how to use stone coal in the blast furnace, and it came into "
        "general use throughout the district. About a thousand men worked at the ironworks and 260 in the "
        "collieries.[[cite:f11a-lewis-ystrad]]",
        "Around the works lay all that an ironmaster needed: ironstone, stone coal and limestone, with limestone "
        "quarried on Cribarth, and the Swansea canal, which ended at Hen Neuadd, two miles above the church, to carry "
        "the iron down to the sea.[[cite:f11a-lewis-ystrad]]",
        "## From the Tawe to the Lehigh",
        "So the valley David left in 1839 was already a land of furnaces, canals and tramroads. John Christie’s tramroad "
        "of 1825 ran over the forest of Devynock to the Usk, and an act of 1847 allowed a Swansea Valley Railway from "
        "Abercraf.[[cite:f11a-lewis-ystrad]]",
        "Everything he built in Pennsylvania, the furnace beside the canal lock at Catasauqua and the works that carried "
        "his old master’s name, grew from that Welsh valley and from the skills he had learned in its furnaces at Neath "
        "Abbey and Ynyscedwyn.",
    ],
    cy=[
        "## Ffwrneisi Abaty Nedd",
        "Cyn Ynyscedwyn, dysgodd David ei grefft yn Abaty Nedd, ac roedd y gwaith yr ymunodd ag ef yn 1812 ymysg "
        "gweithfeydd haearn mawr Cymru. Roedd dau deulu o Grynwyr wedi’i ddatblygu, teulu Fox o Falmouth o 1792 a Joseph "
        "Tregelles Price o 1817, a than Price daeth yn enwog am beirianwaith cain: locomotifau, peiriannau sefydlog a "
        "llongau ager.[[cite:f18b-cadw-neathabbey]]",
        "Codwyd dwy ffwrnais chwyth fawr iawn yno yn 1793, wedi’u cynllunio gan Peter Price, a oedd yn gyfarwydd â "
        "ffwrneisi Prydain ac America. Maent yn sefyll yn erbyn wyneb craig, er mwyn eu llwytho oddi uchod, ac mae un "
        "ohonynt yn codi tua 19.8 metr o sylfaen tua 11.6 metr sgwâr. Mae Cadw yn eu cyfrif ymysg y ffwrneisi chwyth maen "
        "uchaf a godwyd erioed, ac yn rhestru ffwrnais rhif 2 yn Radd II*. Caeodd y gwaith yn 1886.[[cite:f18b-cadw-neathabbey]]",
        "## Plwyf Llangatwg",
        "Roedd plwyf ei eni yn un o’r prysuraf yng Nghymru. Yn 1849 cafodd Samuel Lewis Langatwg-juxta-Nedd yr un mor "
        "enwog am ei fwynau, ei weithfeydd a’i ddiwydiannau ag am ei olygfeydd. Glofeydd, gweithfeydd haearn a gweithfeydd "
        "tun, copr a sbelter a gyflogai’r rhan fwyaf o’i bobl: gwaith haearn Abaty Nedd, gweithfeydd copr a sbelter y "
        "Crown a’r Mines Royal, gwaith tun Aberdulais, gweithfeydd haearn Abernant ac Onllwyn, a llawer o "
        "lofeydd.[[cite:f10a-lewis-cadoxton]]",
        "Cariai camlas Nedd a chamlas Cyffordd Abertawe a Nedd, wedi’u cysylltu gan draphont garreg hardd yn Aberdulais, "
        "y cyfan i lawr at y llongau yn Llansawel ac Abertawe, ac roedd rheilffordd Cwm Nedd ar fin rhedeg drwy’r plwyf. "
        "Yn yr hen eglwys, y tybir ei bod yn dyddio o tua 1300, roedd ach teulu Williams o’r Dyffryn, wedi’i hysgythru ar "
        "ddalennau copr, yn ymestyn yn ôl at Iestyn ap Gwrgant, tywysog brodorol olaf Morgannwg.[[cite:f10a-lewis-cadoxton]]",
        "## Ynyscedwyn, Un o’r Gweithfeydd Hynaf",
        "Roedd gwaith Ynyscedwyn, lle treuliodd David ugain mlynedd, yn hen hyd yn oed bryd hynny. Cyfrifai Lewis ef ymysg "
        "yr hynaf yn y deyrnas: yn 1795 cafwyd darn o haearn crai yn dwyn y dyddiad 1612 mewn tomen sindrins yno. Yn ei "
        "ddydd ef roedd saith ffwrnais chwyth, yn cael eu chwythu gan beiriant ager o gwmni Abaty Nedd a chan beiriant o "
        "1828 a weithid gan olwyn ddŵr fawr, fel bod peirianwyr gwaith cyntaf David yn helpu i yrru ffwrneisi ei "
        "ail.[[cite:f11a-lewis-ystrad]]",
        "Gosododd Lewis, a ysgrifennai ychydig flynyddoedd wedi’r darganfyddiad mawr, ef dan enw’r meistr: tua 1836, "
        "meddai, darganfu George Crane, y partner rheoli, sut i ddefnyddio glo carreg yn y ffwrnais chwyth, a daeth i "
        "ddefnydd cyffredinol drwy’r ardal. Gweithiai tua mil o ddynion yn y gwaith haearn a 260 yn y "
        "glofeydd.[[cite:f11a-lewis-ystrad]]",
        "O amgylch y gwaith roedd popeth yr oedd ar feistr haearn ei angen: mwyn haearn, glo carreg a chalchfaen, gyda "
        "chalchfaen yn cael ei gloddio ar Gribarth, a chamlas Abertawe, a orffennai yn Hen Neuadd, ddwy filltir uwchlaw’r "
        "eglwys, i gludo’r haearn i lawr at y môr.[[cite:f11a-lewis-ystrad]]",
        "## O’r Tawe i’r Lehigh",
        "Felly roedd y cwm a adawodd David yn 1839 eisoes yn wlad o ffwrneisi, camlesi a thramffyrdd. Rhedai tramffordd "
        "John Christie o 1825 dros fforest Defynnog at yr Wysg, a chaniataodd deddf 1847 Reilffordd Cwm Tawe o "
        "Abercraf.[[cite:f11a-lewis-ystrad]]",
        "Tyfodd popeth a gododd yn Pennsylvania, y ffwrnais wrth loc y gamlas yn Catasauqua a’r gwaith a ddygai enw ei hen "
        "feistr, o’r cwm Cymreig hwnnw ac o’r sgiliau a ddysgodd yn ei ffwrneisi yn Abaty Nedd ac Ynyscedwyn.",
    ],
)

# ================================================================ books/black
_c("f18b-evans-bbc", ("Evans, Black Book", "Evans, Llyfr Du"),
   "The Black Book of Carmarthen, preface (pp. vii–xviii)",
   ("J. Gwenogvryn Evans, The Black Book of Carmarthen, Pwllheli, 1906", "J. Gwenogvryn Evans, The Black Book of Carmarthen, Pwllheli, 1906"),
   ("The book was written by men of Deheubarth, whose accent may still be heard near its origin, the Priory of St John, "
    "founded for Black Canons about the year 1148 at the east end of Carmarthen; the priory is in the last stages of "
    "decay, the names of those who lived there are lost, and of their work there remains only this text; the scribe, as "
    "his spelling proves, was a native of Carmarthen or the near neighbourhood of its priory; the first poem, the "
    "dialogue of Myrddin and Taliesin, is on the battle of Arfderydd, in which Maelgwn and his men apparently took a "
    "decisive part, other names being singled out though the facts of their lives are unknown; the chronicle says only "
    "‘573 Annus. Bellum Armterid’, and the text adds ‘Seith ugein haelon aethan yngwllon ynghoed Celyddon’, which Evans "
    "renders ‘Seven score generosi went into the shades in Celyddon wood’; a pictorial representation of the hound "
    "Dormarch is at the foot of page 97, with two front legs and one head, its body thinning into a forked tail ending "
    "in fan-like shapes, and the text says it moved ‘ar wybir’, on the clouds that haunt mountain tops; the scribe wrote "
    "Dormarch twice but the r has been erased, probably by a later hand, and Professor Rhŷs read it as ‘Death’s door’; "
    "in another dialogue Ugnach son of Mydno invites Taliesin to Dinas with mead, gold and sparkling wine, Taliesin names "
    "himself, Ugnach asks him to abide till Wednesday, and Taliesin thanks him but cannot stay; Evans reads Taliesin "
    "coming from Caer Seon from contesting with the bards (cerddorion) and going to Caer Leu a Gwydion; Caer Seon was a "
    "real place near Caernarfon, the geography lies on the coast between Caernarfon and Clynnog, and a Dinas on the "
    "Gwyrfai near Bontnewydd, on the road to Dinas Dinlleu, suggests itself as Caer Leu a Gwydion; the poem reflects the "
    "tradition of Taliesin contending with the bards at Maelgwn’s court, known from Lady Charlotte Guest’s Mabinogion.",
    "Ysgrifennwyd y llyfr gan wŷr o Ddeheubarth, y gellir clywed eu hacen o hyd ger ei gartref, Priordy Sant Ioan, a "
    "sefydlwyd i’r Canoniaid Duon tua 1148 ym mhen dwyreiniol Caerfyrddin; mae’r priordy yng nghamau olaf ei ddadfeiliad, "
    "collwyd enwau’r rhai a fu’n byw yno, ac o’u gwaith dim ond y testun hwn sydd ar ôl; roedd y copïydd, fel y profa ei "
    "orgraff, yn frodor o Gaerfyrddin neu o gyffiniau’r priordy; mae’r gerdd gyntaf, ymddiddan Myrddin a Thaliesin, am "
    "frwydr Arfderydd, y bu gan Faelgwn a’i wŷr ran bendant ynddi yn ôl pob golwg, gydag enwau eraill yn cael eu nodi er "
    "na wyddys ffeithiau eu bywydau; dywed y cronicl yn unig ‘573 Annus. Bellum Armterid’, ac ychwanega’r testun ‘Seith "
    "ugein haelon aethan yngwllon ynghoed Celyddon’, a drosir gan Evans ‘Seven score generosi went into the shades in "
    "Celyddon wood’; mae llun o’r ci Dormarch ar waelod tudalen 97, gyda dwy goes flaen ac un pen, a’i gorff yn meinhau "
    "yn gynffon fforchog yn gorffen mewn siapiau fel gwyntyllau, a dywed y testun iddo symud ‘ar wybir’, ar y cymylau "
    "sy’n crynhoi ar bennau’r mynyddoedd; ysgrifennodd y copïydd Dormarch ddwywaith ond rhwbiwyd yr r allan, gan law "
    "ddiweddarach mae’n debyg, a darllenodd yr Athro Rhŷs ef fel ‘drws angau’; mewn ymddiddan arall mae Ugnach fab Mydno "
    "yn gwahodd Taliesin i Ddinas gyda medd, aur a gwin gloyw, mae Taliesin yn ei enwi ei hun, Ugnach yn gofyn iddo aros "
    "tan ddydd Mercher, a Thaliesin yn diolch ond yn methu aros; darllena Evans fod Taliesin yn dod o Gaer Seon o "
    "ymryson â’r cerddorion ac yn mynd i Gaer Leu a Gwydion; roedd Caer Seon yn lle go iawn ger Caernarfon, mae "
    "daearyddiaeth y gerdd ar yr arfordir rhwng Caernarfon a Chlynnog, ac mae Dinas ar lan Gwyrfai ger y Bontnewydd, ar "
    "y ffordd i Ddinas Dinlle, yn awgrymu ei hun fel Caer Leu a Gwydion; mae’r gerdd yn adlewyrchu traddodiad Taliesin "
    "yn ymryson â’r beirdd yn llys Maelgwn, sy’n hysbys o Fabinogion y Fonesig Charlotte Guest."),
   "https://archive.org/details/blackbookofcarma00evanuoft")

ADD["book:black"] = dict(
    en=[
        "## The Priory of St John",
        "Before it travelled to Hengwrt and Peniarth and Aberystwyth, the book belonged to Carmarthen. J. Gwenogvryn "
        "Evans, who printed it in 1906, believed it was written by men of Deheubarth, whose accent could still be heard "
        "around its first home: the Priory of St John, founded for Black Canons about the year 1148 at the east end of "
        "the town of Carmarthen.[[cite:f18b-evans-bbc]]",
        "By Evans’s day the priory was in the last stages of decay, and even the names of those who had lived within its "
        "walls were lost. Of the work they did with their hands, he wrote, there remained only the text of this one small "
        "book. Its scribe, he showed from the spelling, was a native of Carmarthen or of the near neighbourhood of the "
        "priory.[[cite:f18b-evans-bbc]]",
        "## The First Poem: Arfderydd",
        "The book opens with the dialogue of Myrddin and Taliesin, and its subject, Evans wrote, is the battle of "
        "Arfderydd, in which Maelgwn and his men seem to have taken a decisive part. Other men are named in it for "
        "posterity, though nothing else is known of their lives.[[cite:f18b-evans-bbc]]",
        "The chronicle gives the battle a single line, ‘573 Annus. Bellum Armterid’. The poem adds more: seven score "
        "generous men, in Evans’s English, went into the shades in the wood of Celyddon.[[cite:f18b-evans-bbc]] So the "
        "little book of the Carmarthen canons reaches back from the age of the princes to the wars of the sixth-century "
        "North.",
        "## The Hound of Gwyn ap Nudd",
        "Further on comes the dialogue of Gwyddno Garanhir and Gwyn ap Nudd, and here the book has a picture. At the foot "
        "of page 97 is a drawing of Dormarch, the hound of Gwyn: it has two front legs and a single head, but its body thins "
        "away into a forked tail that ends in shapes like fans.[[cite:f18b-evans-bbc]]",
        "Such a beast was not made to run along the ground, Evans noted, and the poem says that it moved ‘ar wybir’, on "
        "the clouds that gather on the mountain tops. The scribe wrote the name Dormarch twice, but the r was later rubbed "
        "out, probably by another hand, and scholars have weighed its meaning ever since; John Rhŷs read it as ‘Death’s "
        "door’.[[cite:f18b-evans-bbc]]",
        "## Taliesin and Ugnach",
        "Another dialogue brings Taliesin to the coast of Arfon. A stranger, Ugnach son of Mydno, invites the poet to his "
        "home at Dinas, offering mead and gold and sparkling wine. When the poet names himself, Ugnach begs him to stay "
        "until Wednesday, but Taliesin, blessing his host, says that he cannot. As Evans read the lines, Taliesin was "
        "coming from Caer Seon, from contending with the bards, and going on to Caer Leu a "
        "Gwydion.[[cite:f18b-evans-bbc]]",
        "Evans placed the poem on the shore between Caernarfon and Clynnog. Caer Seon, he wrote, was a real place near "
        "Caernarfon, and Caer Leu a Gwydion might be a Dinas on the banks of the Gwyrfai near Bontnewydd, on the road to "
        "Dinas Dinlle. He saw in the poem the same tradition as the story of Taliesin contending with the bards at the "
        "court of Maelgwn Gwynedd, known to every reader of Lady Charlotte Guest’s Mabinogion.[[cite:f18b-evans-bbc]]",
        "From the battle in the North to the hound on the clouds and the poet on the road through Arfon, the small black "
        "book of Carmarthen keeps a whole country of memory in its fifty-four leaves.",
    ],
    cy=[
        "## Priordy Sant Ioan",
        "Cyn iddo deithio i Hengwrt a Pheniarth ac Aberystwyth, i Gaerfyrddin y perthynai’r llyfr. Credai J. Gwenogvryn "
        "Evans, a’i hargraffodd yn 1906, iddo gael ei ysgrifennu gan wŷr o Ddeheubarth, y gellid clywed eu hacen o hyd o "
        "amgylch ei gartref cyntaf: Priordy Sant Ioan, a sefydlwyd i’r Canoniaid Duon tua’r flwyddyn 1148 ym mhen "
        "dwyreiniol tref Caerfyrddin.[[cite:f18b-evans-bbc]]",
        "Erbyn dyddiau Evans roedd y priordy yng nghamau olaf ei ddadfeiliad, a hyd yn oed enwau’r rhai a fu’n byw o fewn "
        "ei furiau wedi’u colli. O’r gwaith a wnaethant â’u dwylo, ysgrifennodd, dim ond testun yr un llyfr bach hwn oedd "
        "ar ôl. Roedd ei gopïydd, fe ddangosodd o’r orgraff, yn frodor o Gaerfyrddin neu o gyffiniau agos y "
        "priordy.[[cite:f18b-evans-bbc]]",
        "## Y Gerdd Gyntaf: Arfderydd",
        "Mae’r llyfr yn agor gydag ymddiddan Myrddin a Thaliesin, a’i destun, ysgrifennodd Evans, yw brwydr Arfderydd, y "
        "bu gan Faelgwn a’i wŷr ran bendant ynddi yn ôl pob golwg. Enwir gwŷr eraill ynddi ar gyfer y dyfodol, er na wyddys "
        "dim arall am eu bywydau.[[cite:f18b-evans-bbc]]",
        "Un llinell a rydd y cronicl i’r frwydr, ‘573 Annus. Bellum Armterid’. Mae’r gerdd yn ychwanegu mwy: aeth saith "
        "ugain o wŷr hael, yn Saesneg Evans, i’r cysgodion yng nghoed Celyddon.[[cite:f18b-evans-bbc]] Felly mae llyfr bach "
        "canoniaid Caerfyrddin yn estyn yn ôl o oes y tywysogion i ryfeloedd yr Hen Ogledd yn y chweched ganrif.",
        "## Ci Gwyn ap Nudd",
        "Ymhellach ymlaen daw ymddiddan Gwyddno Garanhir a Gwyn ap Nudd, ac yma mae llun yn y llyfr. Ar waelod tudalen 97 "
        "mae darlun o Dormarch, ci Gwyn: mae ganddo ddwy goes flaen ac un pen, ond mae ei gorff yn meinhau’n gynffon "
        "fforchog sy’n gorffen mewn siapiau fel gwyntyllau.[[cite:f18b-evans-bbc]]",
        "Ni wnaed creadur o’r fath i redeg ar hyd y ddaear, nododd Evans, a dywed y gerdd iddo symud ‘ar wybir’, ar y "
        "cymylau sy’n crynhoi ar bennau’r mynyddoedd. Ysgrifennodd y copïydd yr enw Dormarch ddwywaith, ond rhwbiwyd yr r "
        "allan yn ddiweddarach, gan law arall mae’n debyg, ac mae ysgolheigion wedi pwyso a mesur ei ystyr byth ers hynny; "
        "darllenodd John Rhŷs ef fel ‘drws angau’.[[cite:f18b-evans-bbc]]",
        "## Taliesin ac Ugnach",
        "Mae ymddiddan arall yn dod â Thaliesin i arfordir Arfon. Mae dieithryn, Ugnach fab Mydno, yn gwahodd y bardd i’w "
        "gartref yn Ninas, gan gynnig medd ac aur a gwin gloyw. Pan enwa’r bardd ei hun, mae Ugnach yn erfyn arno aros tan "
        "ddydd Mercher, ond mae Taliesin, gan fendithio’i westeiwr, yn dweud na all. Fel y darllenai Evans y llinellau, "
        "roedd Taliesin yn dod o Gaer Seon, o ymryson â’r beirdd, ac yn mynd yn ei flaen i Gaer Leu a "
        "Gwydion.[[cite:f18b-evans-bbc]]",
        "Gosododd Evans y gerdd ar y glannau rhwng Caernarfon a Chlynnog. Lle go iawn ger Caernarfon oedd Caer Seon, "
        "ysgrifennodd, a gallai Caer Leu a Gwydion fod yn Ddinas ar lan Gwyrfai ger y Bontnewydd, ar y ffordd i Ddinas "
        "Dinlle. Gwelai yn y gerdd yr un traddodiad â hanes Taliesin yn ymryson â’r beirdd yn llys Maelgwn Gwynedd, sy’n "
        "hysbys i bob darllenydd o Fabinogion y Fonesig Charlotte Guest.[[cite:f18b-evans-bbc]]",
        "O’r frwydr yn y Gogledd i’r ci ar y cymylau a’r bardd ar y ffordd drwy Arfon, mae llyfr bach du Caerfyrddin yn "
        "cadw gwlad gyfan o gof yn ei bum deg pedwar o ddalennau.",
    ],
)

# ================================================================ towns/tregaron
_c("f18b-lewis-tregaron", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Trêgaron", LEWIS,
   ("Tregaron, a market town and parish (formerly a borough), comprising the chapelry of Caron-uwch-Clawdd or Strata "
    "Florida, 2,572 people, 692 of them in the town; on the high road from Lampeter to Rhaeadr, on the small river Berwyn "
    "near its meeting with the Teifi, over which a new stone bridge had been built; market on Tuesday for provisions, "
    "stockings and flannel, fairs on 15–17 March and the first Tuesday in May for pedlery, homespun cloth, hose, horses "
    "and pigs; its burgesses, with those of Aberystwyth, Atpar and Lampeter, once voted for the member for the county "
    "town, and by the act of 1832 it was made a polling place; a court leet twice a year; the prebend of Tregaron was "
    "attached to the old college of Llanddewi Brefi; the poor-law union formed on 15 May 1837 comprised twenty-two "
    "parishes and townships with 10,253 people; three miles north is a large encampment, Castell Flemys, defended on "
    "three sides by an impassable morass and thought to have been made by Flemish settlers; another is Castell "
    "Sunnyhill, from Sunnyhill farm; there are several carneddau, a bank of earth several miles long called Cwys Ychain "
    "Banawg, ‘the furrow of the Bannog oxen’, thought by Sir S. R. Meyrick to be an ancient British road, and a moated "
    "mound, Tommen Llanio, whose builder and purpose are uncertain.",
    "Tregaron, tref farchnad a phlwyf (bwrdeistref gynt), yn cynnwys capelaeth Caron-uwch-Clawdd neu Ystrad Fflur, 2,572 "
    "o bobl, 692 ohonynt yn y dref; ar y briffordd o Lanbedr i Raeadr, ar afon fach Berwyn ger ei chymer â Theifi, a "
    "phont garreg newydd wedi’i chodi drosti; marchnad ddydd Mawrth am fwydydd, hosanau a gwlanen, ffeiriau ar 15–17 "
    "Mawrth a’r dydd Mawrth cyntaf ym mis Mai am nwyddau pedler, brethyn cartref, hosanau, ceffylau a moch; bu ei "
    "bwrdeisiaid, gyda rhai Aberystwyth, Adpar a Llanbedr, unwaith yn pleidleisio dros aelod tref y sir, a thrwy ddeddf "
    "1832 fe’i gwnaed yn fan pleidleisio; llys leet ddwywaith y flwyddyn; roedd prebend Tregaron ynghlwm wrth hen goleg "
    "Llanddewi Brefi; roedd yr undeb deddf y tlodion a ffurfiwyd ar 15 Mai 1837 yn cynnwys dau ar hugain o blwyfi a "
    "threfgorddau a 10,253 o bobl; dair milltir i’r gogledd mae gwersyll mawr, Castell Flemys, wedi’i amddiffyn ar dair "
    "ochr gan gors anhygyrch, y tybid i Fflemiaid ei wneud; un arall yw Castell Sunnyhill, o fferm Sunnyhill; mae "
    "sawl carnedd, clawdd o bridd sawl milltir o hyd o’r enw Cwys Ychain Banawg, ‘rhych yr ychen bannog’, a dybiai Syr "
    "S. R. Meyrick yn hen ffordd Frythonig, a thomen â ffos o’i hamgylch, Tomen Llanio, na wyddys pwy a’i cododd na "
    "pham."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp396-405")

ADD["town:town-tregaron"] = dict(
    en=[
        "## The Market Town in 1849",
        "The town of the drovers and of Henry Richard was still a small place when Samuel Lewis described it. In 1841 the "
        "parish had 2,572 people, 692 of them in the town itself, which stood on the high road from Lampeter to Rhaeadr, "
        "on the little river Berwyn, close to where it meets the Teifi; a new stone bridge had lately been built over the "
        "Berwyn.[[cite:f18b-lewis-tregaron]]",
        "The market was held on Tuesdays, for food, stockings and flannel, and the fairs of March and May sold pedlery, "
        "homespun cloth, hose, horses and pigs. Tregaron had once been a borough, whose burgesses joined those of "
        "Aberystwyth, Adpar and Lampeter in choosing the member for the county town, and under the act of 1832 it was "
        "made a polling place.[[cite:f18b-lewis-tregaron]]",
        "In 1837 it became the head of a poor-law union of twenty-two parishes and townships, home to more than ten "
        "thousand people, so that the little town on the Berwyn was the centre for a wide stretch of upland "
        "Ceredigion.[[cite:f18b-lewis-tregaron]]",
        "## The Church on the Rock",
        "At the heart of the town, St Caron’s church stands on a rocky rise, with an embattled tower sixty feet high. In "
        "Lewis’s day its churchyard held four ancient memorial stones, thought to have been set up in the sixth century, "
        "two of them inscribed.[[cite:f8b-lewis-tregaron]] The parish had long ties to the old college of Llanddewi Brefi, "
        "for the prebend of Tregaron belonged to it.[[cite:f18b-lewis-tregaron]]",
        "Lewis also gives the tradition of Caron himself: that he was a Welsh king who rose from a humble station, by his "
        "bravery and generous bearing, to the throne, which he held for seven years, and that after his death he became "
        "the patron saint of the church.[[cite:f8b-lewis-tregaron]] The bishop of Bonedd y Saint and the king of the "
        "parish tradition are two memories of the same founder.",
        "## Old Works in the Hills of Caron",
        "The hills around the town are full of older things. Three miles to the north is a great earthwork, Castell "
        "Flemys, shaped as the greater part of a circle and guarded on three sides by impassable bog, which was thought to "
        "have been made by Flemish settlers; another, Castell Sunnyhill, takes its name from a nearby "
        "farm.[[cite:f18b-lewis-tregaron]]",
        "There are carneddau, the burial cairns of old; a long bank of earth running for several miles, called Cwys Ychen "
        "Bannog, ‘the furrow of the Bannog oxen’, which Sir Samuel Rush Meyrick took for an ancient British road; and Tomen "
        "Llanio, a mound ringed by a moat, whose builder and purpose no one could say.[[cite:f18b-lewis-tregaron]]",
        "## The Chapelry of Strata Florida",
        "The parish of Tregaron reached far up into the hills, for it took in the chapelry of Caron-uwch-Clawdd, Strata "
        "Florida.[[cite:f18b-lewis-tregaron]] There the Lord Rhys was buried in 1196, with many Welsh rulers and nobles; "
        "there the chronicle of the princes was continued; and there Gutun Owain, poet, herald and historian of the "
        "fifteenth century, made his chief home. Among the hills near the border with Brecknock lies a cluster of six "
        "lakes, chief of them Llyn Teifi, where the Teifi rises.[[cite:f11a-lewis-caron]]",
        "So from the drovers’ roads and the great bog to the graves of the princes, the old parish of St Caron holds much "
        "of the story of Ceredigion, and its town still bears the name of the saint whom tradition remembers as a king.",
    ],
    cy=[
        "## Y Dref Farchnad yn 1849",
        "Lle bach oedd tref y porthmyn a Henry Richard o hyd pan ddisgrifiodd Samuel Lewis hi. Yn 1841 roedd gan y plwyf "
        "2,572 o bobl, 692 ohonynt yn y dref ei hun, a safai ar y briffordd o Lanbedr i Raeadr, ar afon fach Berwyn, yn "
        "ymyl ei chymer â Theifi; roedd pont garreg newydd wedi’i chodi’n ddiweddar dros Berwyn.[[cite:f18b-lewis-tregaron]]",
        "Cynhelid y farchnad ar ddyddiau Mawrth, am fwyd, hosanau a gwlanen, a gwerthai ffeiriau Mawrth a Mai nwyddau "
        "pedler, brethyn cartref, hosanau, ceffylau a moch. Bu Tregaron unwaith yn fwrdeistref, a’i bwrdeisiaid yn ymuno â "
        "rhai Aberystwyth, Adpar a Llanbedr i ddewis aelod tref y sir, a thrwy ddeddf 1832 fe’i gwnaed yn fan "
        "pleidleisio.[[cite:f18b-lewis-tregaron]]",
        "Yn 1837 daeth yn ben ar undeb deddf y tlodion o ddau ar hugain o blwyfi a threfgorddau, yn gartref i fwy na deng "
        "mil o bobl, fel mai’r dref fach ar lan Berwyn oedd canolfan darn eang o ucheldir "
        "Ceredigion.[[cite:f18b-lewis-tregaron]]",
        "## Yr Eglwys ar y Graig",
        "Yng nghanol y dref, saif eglwys Caron ar godiad creigiog, gyda thŵr castellog trigain troedfedd o uchder. Yn "
        "nyddiau Lewis roedd pedair carreg goffa hynafol yn ei mynwent, y tybid iddynt gael eu codi yn y chweched ganrif, "
        "ac arysgrif ar ddwy ohonynt.[[cite:f8b-lewis-tregaron]] Roedd gan y plwyf gysylltiad hir â hen goleg Llanddewi "
        "Brefi, oherwydd iddo ef y perthynai prebend Tregaron.[[cite:f18b-lewis-tregaron]]",
        "Mae Lewis hefyd yn rhoi traddodiad Caron ei hun: mai brenin Cymreig ydoedd a gododd o safle isel, drwy ei ddewrder "
        "a’i ymarweddiad hael, i’r orsedd, a’i dal am saith mlynedd, ac iddo ddod wedi ei farw yn nawddsant yr "
        "eglwys.[[cite:f8b-lewis-tregaron]] Dau gof am yr un sylfaenydd yw esgob Bonedd y Saint a brenin traddodiad y plwyf.",
        "## Hen Olion ym Mryniau Caron",
        "Mae’r bryniau o amgylch y dref yn llawn o bethau hŷn. Dair milltir i’r gogledd mae gwrthglawdd mawr, Castell "
        "Flemys, ar ffurf rhan helaethaf cylch ac wedi’i warchod ar dair ochr gan gors anhygyrch, y tybid i Fflemiaid ei "
        "wneud; mae un arall, Castell Sunnyhill, yn cymryd ei enw o fferm gerllaw.[[cite:f18b-lewis-tregaron]]",
        "Mae yno garneddau, hen gladdfeydd o gerrig; clawdd hir o bridd yn rhedeg am sawl milltir, o’r enw Cwys Ychen "
        "Bannog, ‘rhych yr ychen bannog’, a dybiai Syr Samuel Rush Meyrick yn hen ffordd Frythonig; a Thomen Llanio, "
        "tomen â ffos o’i hamgylch, na allai neb ddweud pwy a’i cododd na pham.[[cite:f18b-lewis-tregaron]]",
        "## Capelaeth Ystrad Fflur",
        "Estynnai plwyf Tregaron ymhell i fyny i’r bryniau, oherwydd cynhwysai gapelaeth Caron-uwch-Clawdd, Ystrad "
        "Fflur.[[cite:f18b-lewis-tregaron]] Yno claddwyd yr Arglwydd Rhys yn 1196, gyda llawer o reolwyr a phendefigion "
        "Cymru; yno parhawyd cronicl y tywysogion; ac yno y gwnaeth Gutun Owain, bardd, herodr a hanesydd y bymthegfed "
        "ganrif, ei brif gartref. Ymysg y bryniau ger y ffin â Brycheiniog mae clwstwr o chwe llyn, a’r pennaf ohonynt yw "
        "Llyn Teifi, lle mae Teifi’n tarddu.[[cite:f11a-lewis-caron]]",
        "Felly o ffyrdd y porthmyn a’r gors fawr i feddau’r tywysogion, mae hen blwyf Caron yn dal llawer o hanes "
        "Ceredigion, ac mae ei dref yn dal i ddwyn enw’r sant y mae traddodiad yn ei gofio’n frenin.",
    ],
)

# ================================================================ people/lynn-davies
_c("f18b-olympedia-davies", ("Olympedia", "Olympedia"),
   "Lynn Davies (athlete 69002)",
   ("Olympedia, the online Olympic database", "Olympedia, cronfa ddata Olympaidd ar-lein"),
   ("Lynn Davies, ‘Lynn the Leap’, born 20 May 1942 in Nantymoel, of Roath Harriers and Cardiff AAC; an Olympic "
    "flagbearer; after forsaking a promising career as a footballer he specialised in the triple jump, but in 1961 Ron "
    "Pickering, the Welsh national coach, persuaded him to concentrate on the long jump; the next year he made his "
    "international debut at the European Championships, and later in 1962 was fourth at the Commonwealth Games with a "
    "British record of 7.72; in 1964 he set British records of 8.01 in May and 8.02 in July; in atrocious weather he won "
    "in Tokyo, the first British athlete to win an Olympic field event since Timothy Ahearne’s triple jump of 1908, with a "
    "Commonwealth record of 8.07; in Tokyo he also ran the 100 metres and was in the relay team that reached the final; "
    "on a tour of South Africa in 1966 he won the South African Championships with 8.18, and later that year added the "
    "European and Commonwealth titles; European indoor champion 1967; 8.23 in 1968, but his hopes of keeping his title "
    "were ended by Bob Beamon’s jump in Mexico; second at the European indoor and outdoor meetings of 1969; Commonwealth "
    "champion again in 1970; MBE 1967; after 1973 technical director of Canadian athletics, home in 1976, assistant "
    "manager of the British team at the Moscow Olympics, a BBC television sports commentator and later President of UK "
    "Athletics; best times 9.7 seconds for 100 yards and 10.51 for 100 metres.",
    "Lynn Davies, ‘Lynn the Leap’, a aned 20 Mai 1942 yn Nant-y-moel, o Roath Harriers a Cardiff AAC; cludydd baner "
    "Olympaidd; wedi troi cefn ar yrfa addawol fel pêl-droediwr arbenigodd yn y naid driphlyg, ond yn 1961 perswadiodd "
    "Ron Pickering, hyfforddwr cenedlaethol Cymru, ef i ganolbwyntio ar y naid hir; y flwyddyn wedyn cystadlodd gyntaf "
    "yn rhyngwladol ym Mhencampwriaethau Ewrop, ac yn ddiweddarach yn 1962 roedd yn bedwerydd yng Ngemau’r Gymanwlad gyda "
    "record Brydeinig o 7.72; yn 1964 gosododd recordiau Prydeinig o 8.01 ym mis Mai ac 8.02 ym mis Gorffennaf; mewn "
    "tywydd ofnadwy enillodd yn Tokyo, yr athletwr Prydeinig cyntaf i ennill cystadleuaeth maes Olympaidd ers naid "
    "driphlyg Timothy Ahearne yn 1908, gyda record y Gymanwlad o 8.07; yn Tokyo rhedodd hefyd y 100 metr ac roedd yn y tîm "
    "ras gyfnewid a gyrhaeddodd y rownd derfynol; ar daith i Dde Affrica yn 1966 enillodd Bencampwriaethau De Affrica gydag "
    "8.18, ac yn ddiweddarach y flwyddyn honno ychwanegodd deitlau Ewrop a’r Gymanwlad; pencampwr Ewrop dan do 1967; 8.23 "
    "yn 1968, ond daeth naid Bob Beamon ym Mecsico â’i obeithion o gadw’i deitl i ben; ail ym mhencampwriaethau Ewrop dan "
    "do ac awyr agored 1969; pencampwr y Gymanwlad eto yn 1970; MBE 1967; wedi 1973 cyfarwyddwr technegol athletau "
    "Canada, adref yn 1976, rheolwr cynorthwyol tîm Prydain yng Ngemau Moscow, sylwebydd chwaraeon teledu’r BBC ac yn "
    "ddiweddarach Llywydd UK Athletics; amserau gorau 9.7 eiliad am 100 llath a 10.51 am 100 metr."),
   "https://www.olympedia.org/athletes/69002")

_c("f18b-highgate-davies", ("Highgate Harriers", "Highgate Harriers"),
   "Lynn Davies (Looking back in November 2011), Alastair Aitken’s report no. 117",
   ("Alastair Aitken, Highgate Harriers club archives", "Alastair Aitken, archif clwb Highgate Harriers"),
   ("Interviews with Lynn Davies from 1964, 1968 and 1970: born in a Welsh mining village on 20 May 1942, he went to "
    "Ogmore County Grammar School and Cardiff City Training College and captained the school rugby team; of his coach "
    "Ron Pickering he said ‘He has helped me enormously’, training in winter for speed and power with fast sprints of 150 "
    "to 220 yards, and called Pickering ‘a great motivator’ whose enthusiasm was infectious; on the day of the Tokyo "
    "final, 18 October 1964, the qualifying began at ten in the morning in appalling conditions, a four metres per "
    "second wind straight down the run-up and very heavy rain, the two run-ups turned to quagmires; he wasted his first "
    "jump with a check mark two feet out, re-measured, and with his third jumped 7.78, the third best qualifier; the "
    "final: 1 Lynn Davies 8.07, 2 Ralph Boston 8.05, 3 Igor Ter-Ovanesyan 7.99; ‘I could see Igor and Ralph were badly "
    "effected by the rain. This was my opportunity so I grabbed it with both hands’; in Mexico City in 1968, after Bob "
    "Beamon’s first-round 8.90, Davies jumped 7.94 in the second round and finished ninth; an actor wrote to him that "
    "it must have been ‘like an actor coming on the stage for a first night only to find he had been learning the lines "
    "for the wrong play’; the pubs of Nantymoel were full when he won again at the Edinburgh Commonwealth Games of 1970 "
    "with 8.06, as captain, saying the whole team was behind him.",
    "Cyfweliadau â Lynn Davies o 1964, 1968 a 1970: fe’i ganed mewn pentref glofaol yng Nghymru ar 20 Mai 1942, aeth i "
    "Ysgol Ramadeg Sir Ogwr a Choleg Hyfforddi Dinas Caerdydd a bu’n gapten tîm rygbi’r ysgol; am ei hyfforddwr Ron "
    "Pickering dywedodd ‘He has helped me enormously’, gan hyfforddi yn y gaeaf am gyflymder a nerth gyda gwibiadau "
    "cyflym o 150 i 220 llath, a galwodd Pickering yn ‘a great motivator’ yr oedd ei frwdfrydedd yn heintus; ar ddiwrnod "
    "rownd derfynol Tokyo, 18 Hydref 1964, dechreuodd y rowndiau rhagbrofol am ddeg y bore mewn amodau ofnadwy, gwynt o "
    "bedwar metr yr eiliad yn syth i lawr y rhediad a glaw trwm iawn, y ddau rediad wedi troi’n gors; gwastraffodd ei "
    "naid gyntaf gyda marc dwy droedfedd allan, ail-fesurodd, a chyda’i drydedd neidiodd 7.78, y trydydd gorau i "
    "gymhwyso; y rownd derfynol: 1 Lynn Davies 8.07, 2 Ralph Boston 8.05, 3 Igor Ter-Ovanesyan 7.99; ‘I could see Igor "
    "and Ralph were badly effected by the rain. This was my opportunity so I grabbed it with both hands’; yn Ninas Mecsico "
    "yn 1968, wedi 8.90 Bob Beamon yn y rownd gyntaf, neidiodd Davies 7.94 yn yr ail rownd a gorffen yn nawfed; "
    "ysgrifennodd actor ato y bu fel ‘actor coming on the stage for a first night only to find he had been learning the "
    "lines for the wrong play’; roedd tafarnau Nant-y-moel yn llawn pan enillodd eto yng Ngemau’r Gymanwlad yng "
    "Nghaeredin yn 1970 gydag 8.06, yn gapten, gan ddweud bod y tîm cyfan y tu ôl iddo."),
   "https://www.highgateharriers.org.uk/about-us/club-archives/alastair-aitkens-reports/lynn-davies-looking-back-november-2011")

ADD["person:lynn-davies"] = dict(
    en=[
        "## Ron Pickering and the Long Jump",
        "The Welsh record in the triple jump that caught Ron Pickering’s eye was the start of everything. Lynn had already "
        "given up a promising career in football, and in 1961 Pickering, the Welsh national coach, persuaded him to "
        "concentrate on the long jump.[[cite:f18b-olympedia-davies]] The next year he made his international debut at "
        "the European Championships, and later in 1962 he came fourth at the Commonwealth Games with a British record of "
        "7.72 metres.[[cite:f18b-olympedia-davies]]",
        "Before Tokyo he told an interviewer how much his coach had given him: ‘He has helped me enormously.’ In winter "
        "they worked on speed and power, the keys to long jumping, with fast sprints of 150 to 220 yards, and Pickering’s "
        "enthusiasm, Lynn said, was infectious.[[cite:f18b-highgate-davies]] In 1964 he raised the British record to 8.01 "
        "metres in May and to 8.02 in July, and he went to Japan ready.[[cite:f18b-olympedia-davies]]",
        "## A Wet Day in Tokyo",
        "The day of the final, 18 October 1964, began at ten in the morning with the qualifying rounds, in what Lynn called "
        "appalling conditions: a wind of four metres a second blowing straight down the run-up and very heavy rain, until "
        "both run-ups were turned into quagmires.[[cite:f18b-highgate-davies]]",
        "He wasted his first jump with a check mark two feet out, measured again, and with his third jump reached 7.78 "
        "metres, the third best in qualifying. In the final he watched the rain tell on his rivals: ‘I could see Igor and "
        "Ralph were badly effected by the rain. This was my opportunity so I grabbed it with both hands.’ He won with "
        "8.07, from Ralph Boston’s 8.05 and Igor Ter-Ovanesyan’s 7.99.[[cite:f18b-highgate-davies]]",
        "He was the first British athlete to win an Olympic field event since Timothy Ahearne’s triple jump in 1908, and "
        "he was a sprinter too: in Tokyo he also ran the 100 metres, and he was in the relay team that reached the "
        "final.[[cite:f18b-olympedia-davies]]",
        "## Mexico and Edinburgh",
        "In 1966, on a tour of South Africa, he won the South African Championships with 8.18 metres, and in 1967 he took "
        "the European indoor title.[[cite:f18b-olympedia-davies]] He went to Mexico City in 1968 as the champion, but Bob "
        "Beamon’s first-round leap of 8.90 metres changed the event for ever; Lynn jumped 7.94 in the second round and "
        "finished ninth. An actor wrote to him afterwards that it must have been ‘like an actor coming on the stage for a "
        "first night only to find he had been learning the lines for the wrong play’.[[cite:f18b-highgate-davies]]",
        "Two years later he was back on top. At the Commonwealth Games in Edinburgh in 1970, as captain of the Welsh team, "
        "he won again with 8.06 metres, and the pubs of Nantymoel were full that night. Being captain, he said, meant the "
        "whole team was behind him.[[cite:f18b-highgate-davies]]",
        "In later years he served the sport in many ways: he was assistant manager of the British team at the Moscow "
        "Olympics and spent a spell as a BBC television sports commentator, before he became President of UK "
        "Athletics. He had also been chosen to carry the flag at an Olympic opening ceremony.[[cite:f18b-olympedia-davies]] From the run-up at Ogmore Grammar School to the rain of Tokyo, Lynn the "
        "Leap carried the name of his valley with him.",
    ],
    cy=[
        "## Ron Pickering a’r Naid Hir",
        "Y record Gymreig yn y naid driphlyg a ddaliodd lygad Ron Pickering oedd dechrau popeth. Roedd Lynn eisoes wedi "
        "troi cefn ar yrfa addawol mewn pêl-droed, ac yn 1961 perswadiodd Pickering, hyfforddwr cenedlaethol Cymru, ef i "
        "ganolbwyntio ar y naid hir.[[cite:f18b-olympedia-davies]] Y flwyddyn wedyn cystadlodd yn rhyngwladol am y tro "
        "cyntaf ym Mhencampwriaethau Ewrop, ac yn ddiweddarach yn 1962 daeth yn bedwerydd yng Ngemau’r Gymanwlad gyda "
        "record Brydeinig o 7.72 metr.[[cite:f18b-olympedia-davies]]",
        "Cyn Tokyo dywedodd wrth holwr faint a roddodd ei hyfforddwr iddo: ‘He has helped me enormously.’ Yn y gaeaf "
        "gweithient ar gyflymder a nerth, allweddi’r naid hir, gyda gwibiadau cyflym o 150 i 220 llath, ac roedd "
        "brwdfrydedd Pickering, meddai Lynn, yn heintus.[[cite:f18b-highgate-davies]] Yn 1964 cododd y record Brydeinig i "
        "8.01 metr ym mis Mai ac i 8.02 ym mis Gorffennaf, ac aeth i Japan yn barod.[[cite:f18b-olympedia-davies]]",
        "## Diwrnod Gwlyb yn Tokyo",
        "Dechreuodd diwrnod y rownd derfynol, 18 Hydref 1964, am ddeg y bore gyda’r rowndiau rhagbrofol, mewn amodau a "
        "alwodd Lynn yn ofnadwy: gwynt o bedwar metr yr eiliad yn chwythu’n syth i lawr y rhediad a glaw trwm iawn, nes "
        "troi’r ddau rediad yn gors.[[cite:f18b-highgate-davies]]",
        "Gwastraffodd ei naid gyntaf gyda marc dwy droedfedd allan, mesurodd eto, a chyda’i drydedd naid cyrhaeddodd 7.78 "
        "metr, y trydydd gorau yn y rhagbrofion. Yn y rownd derfynol gwelodd y glaw yn effeithio ar ei wrthwynebwyr: ‘I "
        "could see Igor and Ralph were badly effected by the rain. This was my opportunity so I grabbed it with both "
        "hands.’ Enillodd gydag 8.07, o flaen 8.05 Ralph Boston a 7.99 Igor Ter-Ovanesyan.[[cite:f18b-highgate-davies]]",
        "Ef oedd yr athletwr Prydeinig cyntaf i ennill cystadleuaeth maes Olympaidd ers naid driphlyg Timothy Ahearne yn "
        "1908, ac roedd yn wibiwr hefyd: yn Tokyo rhedodd y 100 metr yn ogystal, ac roedd yn y tîm ras gyfnewid a "
        "gyrhaeddodd y rownd derfynol.[[cite:f18b-olympedia-davies]]",
        "## Mecsico a Chaeredin",
        "Yn 1966, ar daith i Dde Affrica, enillodd Bencampwriaethau De Affrica gydag 8.18 metr, ac yn 1967 cipiodd deitl "
        "Ewrop dan do.[[cite:f18b-olympedia-davies]] Aeth i Ddinas Mecsico yn 1968 yn bencampwr, ond newidiodd naid Bob "
        "Beamon o 8.90 metr yn y rownd gyntaf y gystadleuaeth am byth; neidiodd Lynn 7.94 yn yr ail rownd a gorffen yn "
        "nawfed. Ysgrifennodd actor ato wedyn y bu fel ‘actor coming on the stage for a first night only to find he had "
        "been learning the lines for the wrong play’.[[cite:f18b-highgate-davies]]",
        "Ddwy flynedd yn ddiweddarach roedd ar y brig eto. Yng Ngemau’r Gymanwlad yng Nghaeredin yn 1970, yn gapten tîm "
        "Cymru, enillodd eto gydag 8.06 metr, ac roedd tafarnau Nant-y-moel yn llawn y noson honno. Roedd bod yn gapten, "
        "meddai, yn golygu bod y tîm cyfan y tu ôl iddo.[[cite:f18b-highgate-davies]]",
        "Yn y blynyddoedd wedyn gwasanaethodd y gamp mewn sawl ffordd: bu’n rheolwr cynorthwyol tîm Prydain yng Ngemau "
        "Olympaidd Moscow a threuliodd gyfnod yn sylwebydd chwaraeon ar deledu’r BBC, cyn dod yn Llywydd UK "
        "Athletics. Fe’i dewiswyd hefyd i gario’r faner yn seremoni agoriadol Gemau Olympaidd.[[cite:f18b-olympedia-davies]] O redfa Ysgol Ramadeg Ogwr i law Tokyo, cariodd Lynn the Leap enw ei "
        "gwm gydag ef.",
    ],
)

# ================================================================ people/seiriol
_c("f18b-lewis-penmon", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Penmon", LEWIS,
   ("Penmon, ‘the head of Môn’, with Puffin Island 228 people, on a promontory at the northern entrance to the Menai "
    "Strait with Priestholm at its point; the parish abounds in a fine grey marble, clouded in endless shades and taking a "
    "high polish, chosen for the piers and buttresses of the Menai suspension bridge and used for harbour works at "
    "Holyhead, the piers of the Conwy suspension bridge, Penrhyn Castle and Birmingham Town Hall, for which the owner "
    "gave the marble; the church of St Seiriol, once the priory church, was cruciform, its north transept gone; the nave, "
    "south transept and tower are of a very early period, the chancel of the fifteenth century and larger than the rest; "
    "a round-headed doorway in the south wall of the nave; the western and central parts are among the earliest medieval "
    "monuments in Anglesey; some historians say the priory was founded in the sixth century by Maelgwn Gwynedd, enlarged "
    "by Gruffudd ap Cynan, who made his son Idwal prior, and given more revenue by Llywelyn ab Iorwerth, who placed "
    "Benedictine monks there; the remains include the refectory of the thirteenth century with the dormitory above it, "
    "and a square dovecote with a domed roof vaulted from the square and topped by a cupola; an ancient cross, now in the "
    "upper part of the Deer Park on the hill above the church, is covered with zigzag and interlacing ornament, with a "
    "stag drinking at the foot of one side, and on another a seated figure on an animal and, above it, the mocking of "
    "Christ by soldiers with beasts’ heads; a fragment of the priory seal shows the Virgin and Child with the legend "
    "PENMONA + SIG.",
    "Penmon, ‘pen Môn’, gydag Ynys Seiriol 228 o bobl, ar benrhyn wrth fynedfa ogleddol Afon Menai gydag Ynys Seiriol ar "
    "ei flaen; mae’r plwyf yn llawn o farmor llwyd cain, cymylog mewn arlliwiau di-ben-draw ac yn cymryd caboliad uchel, "
    "a ddewiswyd ar gyfer pileri a bwtresi pont grog Menai ac a ddefnyddiwyd ar gyfer gwaith harbwr Caergybi, pileri "
    "pont grog Conwy, Castell Penrhyn a Neuadd y Dref Birmingham, y rhoddodd y perchennog y marmor iddi; roedd eglwys "
    "Seiriol, eglwys y priordy gynt, ar ffurf croes, a’i chroesfa ogleddol wedi diflannu; mae’r corff, y groesfa "
    "ddeheuol a’r tŵr o gyfnod cynnar iawn, y gangell o’r bymthegfed ganrif ac yn fwy na’r gweddill; drws bwa crwn yn wal "
    "ddeheuol y corff; mae’r rhannau gorllewinol a chanol ymysg henebion canoloesol cynharaf Môn; dywed rhai haneswyr i’r "
    "priordy gael ei sefydlu yn y chweched ganrif gan Faelgwn Gwynedd, ei helaethu gan Ruffudd ap Cynan, a wnaeth ei fab "
    "Idwal yn brior, a chael mwy o incwm gan Lywelyn ab Iorwerth, a osododd fynaich Benedictaidd yno; mae’r olion yn "
    "cynnwys ffreutur o’r drydedd ganrif ar ddeg a’r hundy uwch ei phen, a cholomendy sgwâr â tho cromen wedi’i "
    "gladdgellu o’r sgwâr a lantern ar ei ben; mae croes hynafol, bellach yn rhan uchaf y Parc Ceirw ar y bryn uwchben yr "
    "eglwys, wedi’i gorchuddio ag addurn igam-ogam a chydblethog, gyda charw’n yfed wrth droed un ochr, ac ar ochr arall "
    "ffigur yn eistedd ar anifail ac, uwch ei ben, gwatwar Crist gan filwyr â phennau bwystfilod; mae darn o sêl y "
    "priordy yn dangos y Forwyn a’r Plentyn gyda’r geiriau PENMONA + SIG."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp308-318")

ADD["person:seiriol"] = dict(
    en=[
        "## Côr Seiriol, a School for Gwynedd",
        "The trams and the steamer that carried his name are a long way from the house Seiriol founded, and the oldest "
        "accounts of that house speak of learning. The seventeenth-century manuscript in the Iolo papers says that the men "
        "of Llychlyn, the Norse settlers of these coasts, flocked to Côr Seiriol to gain useful and religious knowledge, "
        "and that Côr Seiriol and Côr Beuno were the most celebrated for learning of all the houses of "
        "Gwynedd.[[cite:f18b-lbs4-seiriol]]",
        "Other saints of Môn were his monks: Elaeth Frenin and Nidan were both "
        "remembered as monks of Penmon.[[cite:f18b-lbs4-seiriol]] Gerald of Wales called "
        "Seiriol’s island Enis Lannach, the Ecclesiastical Island, and found it the home of hermits who lived by the work "
        "of their hands and served God.[[cite:f18b-lbs4-seiriol]]",
        "## The Road to Penmaenmawr",
        "Across the water, Seiriol’s name was tied to the very road along the coast. Sir John Wynn of Gwydir wrote that "
        "Seiriol had a pavement made from his church on Priestholm to his chapel on Penmaen Mawr, so that he could walk "
        "dry over the low wet ground, and that afterwards he had a way cut through the rock of the headland, the only "
        "passage along that strait, from Dwygyfylchi to Llanfairfechan, which in Wynn’s day was ‘the kinges "
        "highway’.[[cite:f18b-lbs4-seiriol]]",
        "The naturalist John Ray, travelling in 1662, saw a large paved causeway there, visible at low water. Seiriol was "
        "remembered too as one of the ‘Seven Blessed Cousins’ who went on pilgrimage to Rome, and in the fifteenth century "
        "the poet Lewis Glyn Cothi called on his protection.[[cite:f18b-lbs4-seiriol]]",
        "## The Priory Church and Its Cross",
        "Back at Penmon, Samuel Lewis described the priory church in 1849. It had been built in the shape of a cross; the "
        "nave, the south transept and the tower were of a very early date, and he counted the western and central parts "
        "among the earliest medieval monuments in Anglesey. The chancel, of the fifteenth century, was larger than the "
        "rest, and a round-headed doorway opened in the south wall of the nave.[[cite:f18b-lewis-penmon]]",
        "Lewis gives the tradition that the priory was founded by Maelgwn Gwynedd and enlarged by Gruffudd ap Cynan, who "
        "made his son Idwal prior, and that Llywelyn ab Iorwerth gave it more lands and placed Benedictine monks there. "
        "Of the house there remained the thirteenth-century refectory with the dormitory above it, and a square dovecote "
        "with a domed roof and a cupola on top.[[cite:f18b-lewis-penmon]]",
        "On the hill above the church, in the Deer Park, stands an ancient cross covered with zigzag and interlacing work. "
        "At the foot of one side a stag drinks; on another a figure sits upon an animal, and above it the soldiers, with "
        "beasts’ heads, mock Christ. A fragment of the priory’s seal showed the Virgin and Child, with the words PENMONA + "
        "SIG.[[cite:f18b-lewis-penmon]]",
        "## The Marble of Penmon",
        "Seiriol’s headland gave more than prayer to the world. Its quarries held a fine grey marble, clouded in endless "
        "shades and taking a high polish, and in Lewis’s time it was chosen for the piers of the great suspension bridge over "
        "the Menai, and used for harbour works at Holyhead, the piers of the bridge at Conwy, Penrhyn Castle and the Town Hall "
        "of Birmingham.[[cite:f18b-lewis-penmon]] So the stone of the saint’s own shore carries the roads of Gwynedd over "
        "the water, as his causeway once carried him.",
    ],
    cy=[
        "## Côr Seiriol, Ysgol i Wynedd",
        "Mae’r tramiau a’r agerlong a gariai ei enw yn bell o’r tŷ a sefydlodd Seiriol, ac mae’r hanesion hynaf am y tŷ "
        "hwnnw’n sôn am ddysg. Dywed y llawysgrif o’r ail ganrif ar bymtheg ym mhapurau Iolo i wŷr Llychlyn, gwladychwyr "
        "Llychlynnaidd y glannau hyn, heidio i Gôr Seiriol i gael dysg fuddiol a chrefyddol, ac mai Côr Seiriol a Chôr "
        "Beuno oedd enwocaf am ddysg o holl dai Gwynedd.[[cite:f18b-lbs4-seiriol]]",
        "Roedd saint eraill Môn yn fynaich iddo: cofid Elaeth Frenin a Nidan ill "
        "dau fel mynaich Penmon.[[cite:f18b-lbs4-seiriol]] Galwodd Gerallt Gymro ynys "
        "Seiriol yn Enis Lannach, yr Ynys Eglwysig, a’i chael yn gartref i feudwyaid a oedd yn byw ar waith eu dwylo ac yn "
        "gwasanaethu Duw.[[cite:f18b-lbs4-seiriol]]",
        "## Y Ffordd i Benmaen-mawr",
        "Dros y dŵr, roedd enw Seiriol ynghlwm wrth yr union ffordd ar hyd yr arfordir. Ysgrifennodd Syr John Wynn o Wedir "
        "i Seiriol beri gwneud palmant o’i eglwys ar Ynys Seiriol i’w gapel ar Benmaen-mawr, er mwyn cerdded yn sych dros "
        "y tir isel gwlyb, ac iddo wedyn beri torri ffordd drwy graig y pentir, yr unig dramwyfa ar hyd y culfor hwnnw, o "
        "Ddwygyfylchi i Lanfairfechan, a oedd yn nyddiau Wynn yn ‘the kinges highway’.[[cite:f18b-lbs4-seiriol]]",
        "Gwelodd y naturiaethwr John Ray, wrth deithio yn 1662, sarn fawr balmantog yno, i’w gweld ar drai. Cofid Seiriol "
        "hefyd yn un o’r ‘Saith Gefnder Gwynfydedig’ a aeth ar bererindod i Rufain, ac yn y bymthegfed ganrif galwodd y "
        "bardd Lewis Glyn Cothi am ei nawdd.[[cite:f18b-lbs4-seiriol]]",
        "## Eglwys y Priordy a’i Chroes",
        "Yn ôl ym Mhenmon, disgrifiodd Samuel Lewis eglwys y priordy yn 1849. Fe’i codwyd ar ffurf croes; roedd y corff, y "
        "groesfa ddeheuol a’r tŵr o gyfnod cynnar iawn, a chyfrifai’r rhannau gorllewinol a chanol ymysg henebion "
        "canoloesol cynharaf Môn. Roedd y gangell, o’r bymthegfed ganrif, yn fwy na’r gweddill, ac agorai drws bwa crwn "
        "yn wal ddeheuol y corff.[[cite:f18b-lewis-penmon]]",
        "Rhydd Lewis y traddodiad i’r priordy gael ei sefydlu gan Faelgwn Gwynedd a’i helaethu gan Ruffudd ap Cynan, a "
        "wnaeth ei fab Idwal yn brior, ac i Lywelyn ab Iorwerth roi rhagor o diroedd iddo a gosod mynaich Benedictaidd yno. "
        "O’r tŷ roedd y ffreutur o’r drydedd ganrif ar ddeg ar ôl, a’r hundy uwch ei phen, a cholomendy sgwâr â tho cromen "
        "a lantern ar ei ben.[[cite:f18b-lewis-penmon]]",
        "Ar y bryn uwchben yr eglwys, yn y Parc Ceirw, saif croes hynafol wedi’i gorchuddio â gwaith igam-ogam a "
        "chydblethog. Wrth droed un ochr mae carw’n yfed; ar ochr arall mae ffigur yn eistedd ar anifail, ac uwch ei ben "
        "mae’r milwyr, â phennau bwystfilod, yn gwatwar Crist. Dangosai darn o sêl y priordy y Forwyn a’r Plentyn, gyda’r "
        "geiriau PENMONA + SIG.[[cite:f18b-lewis-penmon]]",
        "## Marmor Penmon",
        "Rhoddodd pentir Seiriol fwy na gweddi i’r byd. Daliai ei chwareli farmor llwyd cain, cymylog mewn arlliwiau "
        "di-ben-draw ac yn cymryd caboliad uchel, ac yn amser Lewis fe’i dewiswyd ar gyfer pileri’r bont grog fawr dros y "
        "Fenai, a’i ddefnyddio ar gyfer gwaith harbwr Caergybi, pileri’r bont yng Nghonwy, Castell Penrhyn a Neuadd y Dref "
        "Birmingham.[[cite:f18b-lewis-penmon]] Felly mae carreg glannau’r sant ei hun yn cario ffyrdd Gwynedd dros y dŵr, "
        "fel y cariai ei sarn ef gynt.",
    ],
)

# ================================================================ people/tysul
_c("f18b-lbs4-tysul", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. IV: S. Tyssul", LBS4,
   ("Tyssul was the son of Corun ab Ceredig ab Cunedda Wledig and brother of Carannog, Tyrnog, Tydiwg and others; he is "
    "not entered in the early thirteenth-century Progenies Keredic; he is invoked with many Welsh saints in the Ode to "
    "King Henry VII, and named by Lewis Glyn Cothi; Llandysul in Cardiganshire is divided into seven hamlets, in each of "
    "which, except that of the parish church, there was a chapel of ease in the seventeenth century, then in ruins; the "
    "wake at Llandyssil, Montgomeryshire, was held on or about 11 November, probably through confusion with Tysilio, whom "
    "Browne Willis gives as patron of that parish; there is a Ffynnon Dyssul in Llandysul and another in Llanfynydd, "
    "Carmarthenshire; in Brelidy in Brittany are Lan-zul Vras and Vihan, the saint’s name without its honorific "
    "prefix, and he is shown as a bishop in the chapel of St Yves at Tredarzec.",
    "Roedd Tysul yn fab i Gorun ap Ceredig ap Cunedda Wledig ac yn frawd i Garannog, Tyrnog, Tydiwg ac eraill; nid yw "
    "yn y Progenies Keredic o ddechrau’r drydedd ganrif ar ddeg; gelwir arno gyda llawer o saint Cymru yn yr Awdl i’r "
    "Brenin Harri VII, ac enwir ef gan Lewis Glyn Cothi; rhennir Llandysul yng Ngheredigion yn saith treflan, ac ym mhob "
    "un, ac eithrio treflan eglwys y plwyf, roedd capel anwes yn yr ail ganrif ar bymtheg, yn adfeilion bryd hynny; "
    "cynhelid y wylmabsant yn Llandysul, Maldwyn, ar neu tua 11 Tachwedd, drwy ddryswch â Thysilio mae’n debyg, a "
    "enwir gan Browne Willis yn nawddsant y plwyf hwnnw; mae Ffynnon Dysul yn Llandysul ac un arall yn Llanfynydd, Sir "
    "Gaerfyrddin; yn Brelidy yn Llydaw mae Lan-zul Vras a Vihan, enw’r sant heb ei ragddodiad anrhydeddus, a dangosir ef "
    "yn esgob yng nghapel Sant Iwan yn Tredarzec."),
   "https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

_c("f18b-lewis-llandysul", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Llandyssil (Cardiganshire) and Llandyssil (Montgomeryshire)", LEWIS,
   ("Llandysul, Cardiganshire, 2,957 people, nearly 25,000 acres in two divisions, Is Cerdin and Uwch Cerdin, bounded "
    "south by the Teifi and crossed by the Clettwr; divided into seven hamlets, each but the church’s once with a chapel "
    "of ease; Lewis gives the dedication as St Tysilio; the rectory is a sinecure annexed to the headship of Jesus "
    "College, Oxford; Capel Dewi, a chapel of ease, built at the cost of John Lloyd of Gallt-yr-odyn and the Rev. Mr "
    "Bowen of Waun Ifor; Gallt-yr-odyn, seat of the Lloyds, has a library rich in Welsh genealogical manuscripts, and "
    "the Lloyds came first from Castell Hywel, now a farmhouse; a mound at Cil-y-graig is thought to mark Castell "
    "Abereinon, said to have been built by Maelgwn about 1205; another near the Clettwr marks a castle called "
    "Humphrey’s, strengthened in 1150 by Hywel ab Owain Gwynedd, from whom it took the name Castell Hywel; the ford of "
    "Rhyd Owain below the village is named by tradition from Owain Gwynedd’s crossing in one of his campaigns in the "
    "south, with a barrow, Tomen Rhyd Owain, near it; on a hill above the church are remains of a castle with a moated "
    "mound, thought to have been the head of the lordship of Gwynionydd. Llandyssil, Montgomeryshire, 2 miles west of "
    "Montgomery, 876 people; from Goronddu hill the Vale of Severn is seen to great advantage; flannel is made on a "
    "small scale; the rectory and vicarage were united by act of parliament under Charles II; the church of St Tysul "
    "is ancient.",
    "Llandysul, Ceredigion, 2,957 o bobl, bron 25,000 erw mewn dwy ran, Is Cerdin ac Uwch Cerdin, yn ffinio â Theifi i’r "
    "de a Clettwr yn ei groesi; wedi’i rannu’n saith treflan, a chapel anwes gynt ym mhob un ond treflan yr eglwys; rhydd "
    "Lewis y cysegriad i Dysilio; mae’r rheithoriaeth yn segurswydd ynghlwm wrth bennaeth Coleg yr Iesu, Rhydychen; Capel "
    "Dewi, capel anwes, a godwyd ar draul John Lloyd o Allt-yr-odyn a’r Parch. Mr Bowen o Waun Ifor; mae gan "
    "Allt-yr-odyn, cartref y Lloydiaid, lyfrgell gyfoethog o lawysgrifau achau Cymraeg, a daeth y Lloydiaid yn gyntaf o "
    "Gastell Hywel, ffermdy bellach; tybir bod tomen yng Nghil-y-graig yn nodi Castell Abereinon, y dywedir i Faelgwn ei "
    "godi tua 1205; mae un arall ger Clettwr yn nodi castell o’r enw Humphrey, a gryfhawyd yn 1150 gan Hywel ab Owain "
    "Gwynedd, y cafodd yr enw Castell Hywel ganddo; enwir rhyd Rhyd Owain islaw’r pentref yn ôl traddodiad o groesiad "
    "Owain Gwynedd yn un o’i ymgyrchoedd yn y de, gyda chrug, Tomen Rhyd Owain, gerllaw; ar fryn uwchben yr eglwys mae "
    "olion castell gyda thomen a ffos, y tybir iddo fod yn ben ar arglwyddiaeth Gwynionydd. Llandysul, Maldwyn, 2 filltir "
    "i’r gorllewin o Drefaldwyn, 876 o bobl; o fryn Goronddu gwelir Dyffryn Hafren ar ei orau; gwneir gwlanen ar raddfa "
    "fach; unwyd y rheithoriaeth a’r ficeriaeth drwy ddeddf seneddol dan Siarl II; mae eglwys Sant Tysul yn hynafol."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp536-559")

ADD["person:tysul"] = dict(
    en=[
        "## A Family of Saints",
        "Carannog and his cave at Llangrannog were not the only kin Tysul had among the saints. The Lives of the British "
        "Saints names Tyrnog and Tydiwg too among the brothers, all of them sons of Corun ap Ceredig ap Cunedda Wledig, "
        "though Tysul himself is not entered in the Progenies Keredic, the list of Ceredig’s line written early in the "
        "thirteenth century.[[cite:f18b-lbs4-tysul]]",
        "Later poets kept his name alive. He is called upon, with many other saints of Wales, in the Ode to King Henry "
        "VII, and Lewis Glyn Cothi names him in his poetry.[[cite:f18b-lbs4-tysul]]",
        "## The Seven Hamlets of Llandysul",
        "Tysul’s parish on the Teifi was a great one. Samuel Lewis, in 1849, counted 2,957 people (from the census of 1841) on nearly 25,000 acres, "
        "in two divisions, Is Cerdin and Uwch Cerdin, with the Teifi on the south and the Clettwr running through "
        "it.[[cite:f18b-lewis-llandysul]] The parish was divided into seven hamlets, and in every one of them except the "
        "hamlet of the parish church there had once been a chapel of ease; by the seventeenth century they lay in "
        "ruins.[[cite:f18b-lbs4-tysul]]",
        "In Lewis’s time a new chapel of ease, Capel Dewi, had been built at the cost of John Lloyd of Gallt-yr-odyn and the "
        "Rev. Mr Bowen of Waun Ifor, and the old rectory of the parish was annexed to the headship of Jesus College, "
        "Oxford.[[cite:f18b-lewis-llandysul]] Lewis gave the church to Tysilio; the Lives of the British Saints shows that "
        "the two names were confused, for the wake at Llandyssil by Montgomery was held about 11 November, "
        "probably, it says, through confusion with Tysilio.[[cite:f18b-lbs4-tysul]]",
        "## Castles on Tysul’s Land",
        "The hills of the parish were held by princes. A mound near the Clettwr was thought to mark a castle called "
        "Humphrey’s, after some Norman lord, which Hywel ab Owain Gwynedd strengthened in 1150, and from him it took the "
        "name Castell Hywel. Another mound, at Cil-y-graig, was thought to be Castell Abereinon, "
        "said to have been built by Maelgwn about 1205.[[cite:f18b-lewis-llandysul]]",
        "Below the village is the ford of Rhyd Owain, named, by the tradition of the country, from Owain Gwynedd’s "
        "crossing of the river on one of his campaigns in the south, with a barrow, Tomen Rhyd Owain, close by. On a hill "
        "above Tysul’s church were the remains of a castle on a moated mound, thought to have been the head of the "
        "lordship of Gwynionydd.[[cite:f18b-lewis-llandysul]]",
        "The Lloyds of Gallt-yr-odyn, who came first from Castell Hywel, kept a library rich in Welsh genealogical "
        "manuscripts, so that the pedigrees of the old families of Ceredigion were treasured within sight of the saint’s "
        "own valley.[[cite:f18b-lewis-llandysul]]",
        "## Llandyssil by the Severn",
        "In his other parish, two miles west of Montgomery, Lewis found 876 people, a little flannel being made, and a "
        "fine view of the Vale of Severn from Goronddu hill; there the church was of St Tysul.[[cite:f18b-lewis-llandysul]]",
        "His name travelled further still. There is a second Ffynnon Dysul at Llanfynydd in Carmarthenshire, and in "
        "Brittany, at Brelidy, the places Lan-zul Vras and Vihan seem to keep his name without its honorific prefix; in "
        "the chapel of St Yves at Tredarzec he is shown as a bishop.[[cite:f18b-lbs4-tysul]] From the Teifi to the Severn "
        "and across the sea, the grandson of Ceredig is remembered as he is in the window at Montgomery, a bishop holding "
        "his church.",
    ],
    cy=[
        "## Teulu o Saint",
        "Nid Carannog oedd yr unig sant yr oedd Tysul yn perthyn iddo. Mae Lives of the "
        "British Saints yn enwi Tyrnog a Thydiwg hefyd ymysg y brodyr, pob un yn fab i Gorun ap Ceredig ap Cunedda Wledig, "
        "er nad yw Tysul ei hun yn y Progenies Keredic, rhestr llinach Ceredig a ysgrifennwyd yn gynnar yn y drydedd ganrif "
        "ar ddeg.[[cite:f18b-lbs4-tysul]]",
        "Cadwodd beirdd diweddarach ei enw’n fyw. Gelwir arno, gyda llawer o saint eraill Cymru, yn yr Awdl i’r Brenin Harri "
        "VII, ac mae Lewis Glyn Cothi yn ei enwi yn ei farddoniaeth.[[cite:f18b-lbs4-tysul]]",
        "## Saith Treflan Llandysul",
        "Roedd plwyf Tysul ar Deifi yn un mawr. Yn 1849 cyfrifodd Samuel Lewis 2,957 o bobl (yn ôl cyfrifiad 1841) ar bron 25,000 erw, mewn dwy "
        "ran, Is Cerdin ac Uwch Cerdin, gyda Theifi i’r de a Clettwr yn rhedeg drwyddo.[[cite:f18b-lewis-llandysul]] "
        "Rhennid y plwyf yn saith treflan, ac ym mhob un ohonynt ac eithrio treflan eglwys y plwyf bu capel anwes unwaith; "
        "erbyn yr ail ganrif ar bymtheg roeddent yn adfeilion.[[cite:f18b-lbs4-tysul]]",
        "Yn amser Lewis roedd capel anwes newydd, Capel Dewi, wedi’i godi ar draul John Lloyd o Allt-yr-odyn a’r Parch. "
        "Mr Bowen o Waun Ifor, ac roedd hen reithoriaeth y plwyf ynghlwm wrth bennaeth Coleg yr Iesu, "
        "Rhydychen.[[cite:f18b-lewis-llandysul]] Rhoddai Lewis yr eglwys i Dysilio; mae Lives of the British Saints yn "
        "dangos i’r ddau enw gael eu cymysgu, oherwydd cynhelid y wylmabsant yn Llandysul ger Trefaldwyn tua 11 "
        "Tachwedd, drwy ddryswch â Thysilio mae’n debyg, medd y llyfr.[[cite:f18b-lbs4-tysul]]",
        "## Cestyll ar Dir Tysul",
        "Tywysogion a ddaliai fryniau’r plwyf. Tybid bod tomen ger Clettwr yn nodi castell o’r enw Humphrey, ar ôl rhyw "
        "arglwydd Normanaidd, a gryfhaodd Hywel ab Owain Gwynedd yn 1150, a chanddo ef y cafodd yr enw "
        "Castell Hywel. Tybid bod tomen arall, yng Nghil-y-graig, yn Gastell Abereinon, y dywedir i Faelgwn ei godi tua "
        "1205.[[cite:f18b-lewis-llandysul]]",
        "Islaw’r pentref mae rhyd Rhyd Owain, a enwyd, yn ôl traddodiad y wlad, o groesiad Owain Gwynedd dros yr afon ar "
        "un o’i ymgyrchoedd yn y de, gyda chrug, Tomen Rhyd Owain, gerllaw. Ar fryn uwchben eglwys Tysul roedd olion "
        "castell ar domen â ffos o’i hamgylch, y tybid iddo fod yn ben ar arglwyddiaeth Gwynionydd.[[cite:f18b-lewis-llandysul]]",
        "Cadwai Lloydiaid Allt-yr-odyn, a ddaeth yn gyntaf o Gastell Hywel, lyfrgell gyfoethog o lawysgrifau achau "
        "Cymraeg, fel bod achau hen deuluoedd Ceredigion yn cael eu trysori o fewn golwg i ddyffryn y sant ei "
        "hun.[[cite:f18b-lewis-llandysul]]",
        "## Llandysul ger Hafren",
        "Yn ei blwyf arall, ddwy filltir i’r gorllewin o Drefaldwyn, cafodd Lewis 876 o bobl, ychydig o wlanen yn cael ei "
        "gwneud, a golygfa gain o Ddyffryn Hafren o fryn Goronddu; yno eglwys Sant Tysul oedd hi.[[cite:f18b-lewis-llandysul]]",
        "Teithiodd ei enw ymhellach eto. Mae ail Ffynnon Dysul yn Llanfynydd yn Sir Gaerfyrddin, ac yn Llydaw, yn Brelidy, "
        "mae’n ymddangos bod y lleoedd Lan-zul Vras a Vihan yn cadw ei enw heb ei ragddodiad anrhydeddus; yng nghapel "
        "Sant Iwan yn Tredarzec dangosir ef yn esgob.[[cite:f18b-lbs4-tysul]] O Deifi i Hafren a thros y môr, cofir ŵyr "
        "Ceredig fel y mae yn y ffenestr yn Nhrefaldwyn, yn esgob yn dal ei eglwys.",
    ],
)

# ================================================================ towns/carew
_c("f18b-lewis-carew", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Carew", LEWIS,
   ("Carew, Pembrokeshire, 4 miles east of Pembroke on the road to Narberth, 1,056 people; the name may come from Caerau, "
    "from several ancient British fortifications, on the site of some of which Gerald de Windsor built the castle; it "
    "passed to Gerald’s son William, who first took the name Carew, and stayed in the family until Sir Edmond Carew "
    "mortgaged it to Sir Rhys ap Thomas, who is believed to have added the state apartments and lived there in his "
    "later years; a knight of the Garter, unable through age to attend the king in London on St George’s Day, he kept "
    "the feast at Carew with princely magnificence, entertaining six hundred of the nobility and gentry for a whole week "
    "with jousts, tournaments and other exercises of chivalry; later Sir John Carew bought back the remainder of a lease "
    "and the whole was granted in fee by Charles I to his line; Thomas Carew died in 1760 without male heirs and the "
    "estate was divided between his two daughters; the castle stands on a low promontory in the southern branch of Upton "
    "creek in Milford Haven, a quadrangle with massive round towers at the angles, the older part Norman, the splendid range of state apartments on the north-east in the most elaborate later style, two storeys lit by lofty square-headed windows with tracery, the front once adorned with two spacious oriel windows, and from the towers a view of the Haven on one side and the country on the other; the parish of 5,256 acres, about 1,568 "
    "arable, with fine views from the Ridgeway, producing chiefly corn, cattle, butter and cheese; about eighty men worked limestone quarries of excellent quality, shipped "
    "in craft of twelve or fifteen tons to the upper parts of Pembrokeshire and to Cardiganshire; coal on the north "
    "side; three corn mills; the seats of Milton House, Freestone Hall and Wellson; the church, spacious and venerable, "
    "with about 1,000 sittings and a lofty square embattled tower, its floor paved with bricks, several with curious "
    "inscriptions; in the north transept, the burial chapel of the owners of the castle, an altar tomb with effigies of "
    "Sir John Carew and his lady dated 1637, and in the south aisle effigies of a crusader and a priest; an ancient "
    "building in the churchyard, apparently as old as the church, used as the parish school.",
    "Caeriw, sir Benfro, 4 milltir i’r dwyrain o Benfro ar y ffordd i Arberth, 1,056 o bobl; efallai fod yr enw’n dod o "
    "Caerau, o sawl hen amddiffynfa Frythonig, ac ar safle rhai ohonynt y cododd Gerallt de Windsor y castell; aeth i "
    "Wiliam fab Gerallt, a gymerodd yr enw Carew gyntaf, ac arhosodd yn y teulu nes i Syr Edmond Carew ei forgeisio i "
    "Syr Rhys ap Thomas, y credir iddo ychwanegu’r ystafelloedd gwladol a byw yno yn ei flynyddoedd olaf; yn farchog y "
    "Gardas, ac yn methu oherwydd ei oed fynd at y brenin yn Llundain ar Ddydd San Siôr, cadwodd yr ŵyl yng Nghaeriw "
    "gyda mawredd tywysogaidd, gan groesawu chwe chant o’r pendefigion a’r boneddigion am wythnos gyfan gyda thwrnameintiau "
    "ac ymarferion sifalri; yn ddiweddarach prynodd Syr John Carew weddill les yn ôl a rhoddwyd y cyfan yn rhydd gan "
    "Siarl I i’w linach; bu farw Thomas Carew yn 1760 heb etifedd gwryw a rhannwyd yr ystad rhwng ei ddwy ferch; saif y "
    "castell ar benrhyn isel yng nghangen ddeheuol cilfach Upton yn Aberdaugleddau, pedrongl â thyrau crwn enfawr ar y "
    "corneli, y rhan hŷn yn Normanaidd, y rhes ysblennydd o ystafelloedd gwladol ar y gogledd-ddwyrain yn yr arddull ddiweddar fwyaf addurnedig, dau lawr wedi’u goleuo gan ffenestri uchel sgwâr eu pennau â rhwyllwaith, y blaen wedi’i harddu gynt gan ddwy ffenestr grom eang, ac o’r tyrau olygfa o’r Hafan ar un ochr a’r wlad ar y llall; plwyf o 5,256 erw, tua 1,568 yn dir âr, gyda golygfeydd gwych o’r Ridgeway, yn cynhyrchu ŷd, gwartheg, menyn a chaws yn bennaf; gweithiai tua phedwar ugain o "
    "ddynion mewn chwareli calchfaen o ansawdd rhagorol, a gludid mewn llongau o ddeuddeg neu bymtheg tunnell i rannau "
    "uchaf sir Benfro ac i Geredigion; glo ar yr ochr ogleddol; tair melin ŷd; plastai Milton House, Freestone Hall a "
    "Wellson; yr eglwys, eang a hybarch, gyda thua 1,000 o seddau a thŵr sgwâr castellog uchel, a’i llawr wedi’i balmantu "
    "â brics, sawl un ag arysgrifau hynod; yn y groesfa ogleddol, capel claddu perchnogion y castell, beddrod allor gyda "
    "delwau Syr John Carew a’i wraig wedi’i ddyddio 1637, ac yn yr ystlys ddeheuol ddelwau croesgadwr ac offeiriad; hen "
    "adeilad yn y fynwent, mor hen â’r eglwys yn ôl pob golwg, yn cael ei ddefnyddio’n ysgol y plwyf."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp158-180")

ADD["town:town-carew"] = dict(
    en=[
        "## A Name From Old Forts",
        "The ditches of the promontory fort beneath the castle may even lie behind the name of the place. Samuel Lewis, in "
        "1849, thought Carew might first have been written Caerau, ‘the forts’, from the several ancient British "
        "fortifications here, on the site of some of which Gerald de Windsor raised his castle.[[cite:f18b-lewis-carew]]",
        "He describes the castle on a low promontory in the southern arm of Upton creek, a branch of Milford Haven: a great "
        "quadrangle with massive round towers at its corners, the older part Norman, the splendid range of state rooms on "
        "the north-east in the latest and richest style, lit by tall square-headed windows with tracery and once adorned "
        "with two great oriels. From the towers, Lewis wrote, there was a view over the Haven on one side and the country "
        "on the other.[[cite:f18b-lewis-carew]]",
        "## The Carews and Sir Rhys",
        "It was Gerald’s son William who first took the name Carew, and the castle stayed with his family for generations, "
        "until Sir Edmond Carew mortgaged it to Sir Rhys ap Thomas. Rhys, it is believed, added the noble suite of state "
        "rooms, and he made Carew his home in the last part of his life.[[cite:f18b-lewis-carew]]",
        "Lewis tells how Rhys, a Knight of the Garter, too old to attend the king in London on St George’s Day, kept the "
        "feast at Carew with princely splendour instead, entertaining six hundred of the nobility and gentry of the "
        "country round for a whole week, with jousts, tournaments and other feats of chivalry.[[cite:f18b-lewis-carew]] "
        "It is the great gathering that the timeline remembers as the tournament of 1507.",
        "In time the Carews came back. Sir John Carew bought the remainder of a lease on the estate, and the whole was "
        "granted to his line by Charles I; when Thomas Carew died in 1760 without a son, the lands were divided between "
        "his two daughters.[[cite:f18b-lewis-carew]]",
        "## The Parish Church",
        "The parish church, Lewis found, was spacious and venerable, with seats for about a thousand and a tall, square, "
        "embattled tower, and its floor was paved with bricks, several of them bearing curious inscriptions. Its north "
        "transept was the burial chapel of the owners of the castle, with an altar tomb bearing the figures of Sir John "
        "Carew and his lady and the date 1637; in the south aisle lay figures of a crusader and a priest, with no name or "
        "date.[[cite:f18b-lewis-carew]] An ancient building in the churchyard, which seemed as old as the church itself, "
        "served as the parish school.[[cite:f18b-lewis-carew]]",
        "## Limestone and Corn",
        "The parish of 1,056 people spread over 5,256 acres, with fine views from the high ground of the Ridgeway, and it "
        "grew corn, cattle, butter and cheese. About eighty men worked its limestone quarries, whose stone, of excellent "
        "quality, was carried in small craft of twelve or fifteen tons to the upper parts of Pembrokeshire and to "
        "Cardiganshire.[[cite:f18b-lewis-carew]]",
        "Coal was dug on the north side for the neighbourhood, and there were three corn mills in the "
        "parish.[[cite:f18b-lewis-carew]] So the village by the creek lived as it had for "
        "centuries, between the castle of the Carews and Sir Rhys, the cross of King Maredudd and the mill that the tide "
        "turned.",
    ],
    cy=[
        "## Enw o Hen Gaerau",
        "Efallai fod ffosydd y gaer bentir o dan y castell hyd yn oed y tu ôl i enw’r lle. Yn 1849 credai Samuel Lewis y "
        "gallai Caeriw fod wedi’i ysgrifennu gyntaf yn Caerau, o’r sawl hen amddiffynfa Frythonig yma, ac ar safle rhai "
        "ohonynt y cododd Gerallt de Windsor ei gastell.[[cite:f18b-lewis-carew]]",
        "Mae’n disgrifio’r castell ar benrhyn isel yng nghangen ddeheuol cilfach Upton, braich o Aberdaugleddau: pedrongl "
        "fawr â thyrau crwn enfawr ar ei chorneli, y rhan hŷn yn Normanaidd, a’r rhes ysblennydd o ystafelloedd gwladol ar "
        "y gogledd-ddwyrain yn yr arddull ddiweddaraf a chyfoethocaf, wedi’u goleuo gan ffenestri uchel sgwâr eu pennau â "
        "rhwyllwaith ac wedi’u harddu unwaith gan ddwy ffenestr grom fawr. O’r tyrau, ysgrifennodd Lewis, roedd golygfa dros "
        "yr Hafan ar un ochr a’r wlad ar y llall.[[cite:f18b-lewis-carew]]",
        "## Teulu Carew a Syr Rhys",
        "Gwiliam, mab Gerallt, a gymerodd yr enw Carew gyntaf, ac arhosodd y castell gyda’i deulu am genedlaethau, nes i "
        "Syr Edmond Carew ei wystlo i Syr Rhys ap Thomas. Credir mai Rhys a ychwanegodd y rhes urddasol o ystafelloedd "
        "gwladol, a gwnaeth Gaeriw yn gartref iddo yn rhan olaf ei oes.[[cite:f18b-lewis-carew]]",
        "Mae Lewis yn adrodd sut y cadwodd Rhys, yn Farchog y Gardas, yn rhy hen i fynd at y brenin yn Llundain ar Ddydd San "
        "Siôr, yr ŵyl yng Nghaeriw gyda gwychder tywysogaidd yn lle hynny, gan groesawu chwe chant o bendefigion a "
        "boneddigion y wlad o amgylch am wythnos gyfan, gyda thwrnameintiau a champau sifalri eraill.[[cite:f18b-lewis-carew]] "
        "Dyma’r cynulliad mawr y mae’r llinell amser yn ei gofio fel twrnamaint 1507.",
        "Ymhen amser daeth teulu Carew yn ôl. Prynodd Syr John Carew weddill les ar yr ystad, a rhoddwyd y cyfan i’w linach "
        "gan Siarl I; pan fu farw Thomas Carew yn 1760 heb fab, rhannwyd y tiroedd rhwng ei ddwy ferch.[[cite:f18b-lewis-carew]]",
        "## Eglwys y Plwyf",
        "Cafodd Lewis eglwys y plwyf yn eang a hybarch, gyda seddau i tua mil a thŵr sgwâr, castellog, uchel, a’i llawr "
        "wedi’i balmantu â brics, sawl un ohonynt ag arysgrifau hynod. Y groesfa ogleddol oedd capel claddu perchnogion y "
        "castell, gyda beddrod allor yn dwyn delwau Syr John Carew a’i wraig a’r dyddiad 1637; yn yr ystlys ddeheuol "
        "gorweddai delwau croesgadwr ac offeiriad, heb enw na dyddiad.[[cite:f18b-lewis-carew]] Roedd hen adeilad yn y "
        "fynwent, a ymddangosai mor hen â’r eglwys ei hun, yn ysgol i’r plwyf.[[cite:f18b-lewis-carew]]",
        "## Calchfaen ac Ŷd",
        "Ymestynnai’r plwyf o 1,056 o bobl dros 5,256 erw, gyda golygfeydd gwych o dir uchel y Ridgeway, a thyfai ŷd, "
        "gwartheg, menyn a chaws. Gweithiai tua phedwar ugain o ddynion yn ei chwareli calchfaen, a chludid eu carreg, o "
        "ansawdd rhagorol, mewn llongau bach o ddeuddeg neu bymtheg tunnell i rannau uchaf sir Benfro ac i "
        "Geredigion.[[cite:f18b-lewis-carew]]",
        "Cloddid glo ar yr ochr ogleddol ar gyfer y gymdogaeth, ac roedd tair melin ŷd yn y "
        "plwyf.[[cite:f18b-lewis-carew]] Felly bu’r pentref wrth y gilfach yn byw fel y bu am ganrifoedd, rhwng "
        "castell teulu Carew a Syr Rhys, croes y Brenin Maredudd a’r felin a droid gan y llanw.",
    ],
)

# ================================================================ people/hywyn
_c("f18b-cadw-aberdaron", ("Cadw", "Cadw"),
   "Church of St Hywyn, Aberdaron (listed building 4225)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
   ("A clas church founded by St Hywyn in the fifth to seventh centuries, probably rebuilt by Gruffudd ap Cynan of "
    "Gwynedd in the early twelfth; first recorded in 1115; still a clas church served by secular canons in 1252; its "
    "collegiate status disappeared about 1500, and at the Reformation the church was subordinate to the Abbey of Bardsey; "
    "after long decline a new church was built inland in 1841; the old one was saved because part of the south aisle had "
    "been a school from 1835; restoration was proposed by 1848 to plans by Henry Kennedy but completed only in 1868, with "
    "more by John Williams of Bangor in 1906; two equal aisles, the north the original nave, possibly twelfth century, "
    "with a bellcote; a fine west doorway of three chamfered orders, said to be twelfth-century, perhaps altered in the "
    "fifteenth; the south aisle of about 1500 with a big five-light east window; a fine arcade of about 1500, five "
    "four-centred arches on octagonal piers; a plain octagonal font of about 1500; in the chancel two inscribed stones "
    "found near Gors, Anelog, one reading ‘Veracius pbr hic iacit’, the other ‘Senacus prsb hic iacit cum multitudinem "
    "fratrum’; listed Grade I as one of the major churches of Llŷn.",
    "Eglwys clas a sefydlwyd gan Sant Hywyn rhwng y bumed a’r seithfed ganrif, a ailgodwyd gan Ruffudd ap Cynan o Wynedd "
    "yn gynnar yn y ddeuddegfed mae’n debyg; cofnodwyd gyntaf yn 1115; yn dal yn eglwys clas yn cael ei gwasanaethu gan "
    "ganoniaid seciwlar yn 1252; diflannodd ei statws colegol tua 1500, ac adeg y Diwygiad roedd yr eglwys yn atebol i "
    "Abaty Enlli; wedi dirywiad hir codwyd eglwys newydd yn y tir yn 1841; achubwyd yr hen un am fod rhan o’r ystlys "
    "ddeheuol yn ysgol er 1835; cynigiwyd ei hadfer erbyn 1848 ar gynlluniau Henry Kennedy ond fe’i cwblhawyd yn 1868 yn "
    "unig, gyda mwy gan John Williams o Fangor yn 1906; dwy ystlys gyfartal, yr ogleddol yn gorff gwreiddiol, o’r "
    "ddeuddegfed ganrif efallai, gyda chlochdy; drws gorllewinol cain o dair urdd siamffrog, y dywedir ei fod o’r "
    "ddeuddegfed ganrif, wedi’i newid yn y bymthegfed efallai; yr ystlys ddeheuol o tua 1500 gyda ffenestr ddwyreiniol "
    "fawr o bum golau; arcêd gain o tua 1500, pum bwa pedwar-canolbwynt ar bileri wythochrog; bedyddfaen wythochrog plaen "
    "o tua 1500; yn y gangell ddwy garreg ag arysgrifau a gafwyd ger Gors, Anelog, un yn darllen ‘Veracius pbr hic "
    "iacit’, a’r llall ‘Senacus prsb hic iacit cum multitudinem fratrum’; rhestredig Gradd I fel un o eglwysi mawr Llŷn."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4225")

_c("f18b-brut-aberdaron", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, the flight of Gruffudd ap Rhys to Aberdaron (pp. 122–123)",
   ("Brut y Tywysogion, ed. and trans. John Williams ab Ithel, Rolls Series, 1860",
    "Brut y Tywysogion, gol. a chyf. John Williams ab Ithel, Rolls Series, 1860"),
   ("Gruffudd son of Rhys, pursued, ‘could do no more than flee to the church of Aberdaron for sanctuary’; men were "
    "sent to force him out of the church, ‘but the bishops and the elders who owned that country would not permit that, "
    "lest the sanctuary of the church should be violated’; set at large from the church, he fled into the South and "
    "came to the Vale of Tywi, where many gathered to him from every side. The Welsh: ‘Ac ni allaỽd amgen no chyrchu "
    "Eglwys Aber Daron ar naỽd.’",
    "Ni allai Gruffudd fab Rhys, a erlidid, wneud dim ond ffoi i eglwys Aberdaron am nawdd; anfonwyd gwŷr i’w dynnu o’r "
    "eglwys, ‘ac ny adaỽd yr escyb a henafyeit y wlat hynny rac llygru naỽd yr eglỽys’; wedi’i ollwng o’r eglwys ffodd "
    "i’r De a dod i Ystrad Tywi, lle ymgynullodd llawer ato o bob tu."),
   "https://archive.org/details/brutytywysogiono00cara")

ADD["person:hywyn"] = dict(
    en=[
        "## Sanctuary at Aberdaron",
        "Hywyn’s church at the end of Llŷn was more than a place of prayer for pilgrims: it was a sanctuary that the land "
        "itself defended. Brut y Tywysogion tells how Gruffudd ap Rhys, with men in search of him, "
        "could do no more than flee to the church of Aberdaron for sanctuary.[[cite:f18b-brut-aberdaron]]",
        "When men were sent to force him out, ‘the bishops and the elders who owned that country would not permit that, "
        "lest the sanctuary of the church should be violated’. Set free from the church, he made his way south to the "
        "Vale of Tywi, where many gathered to him from every side.[[cite:f18b-brut-aberdaron]] Samuel Lewis, telling the "
        "same story, says that the clergy of the neighbourhood stoutly defended the sanctuary, and that Gruffudd escaped "
        "by night with his followers to the forest of Ystrad Tywi.[[cite:f2c-lewis-aberdaron]]",
        "## A Church of Canons",
        "Cadw records the church as a clas founded by Hywyn himself, probably rebuilt by Gruffudd ap Cynan of Gwynedd in "
        "the early twelfth century and first recorded in 1115. In 1252 it was still a clas church served by canons; it "
        "lost its collegiate standing about 1500, and at the Reformation it stood under the Abbey of Enlli across the "
        "sound.[[cite:f18b-cadw-aberdaron]] Lewis knew it as a church that had once been collegiate, with the right of "
        "sanctuary.[[cite:g23-lewis-aberdaron]]",
        "The building tells the same story in stone. It has two equal aisles side by side, the northern the original nave, "
        "perhaps of the twelfth century, entered through a fine west doorway of three orders. The southern aisle was built "
        "about 1500, with a great five-light east window and a fine arcade of five arches on eight-sided "
        "piers.[[cite:f18b-cadw-aberdaron]]",
        "## The Brothers of Anelog",
        "In the chancel are two stones that take the story of Hywyn’s country back to his own age. Both were found near "
        "Gors, at Anelog, on the hill above Aberdaron. One reads ‘Veracius pbr hic iacit’, here lies Veracius the priest; "
        "the other, ‘Senacus prsb hic iacit cum multitudinem fratrum’, here lies Senacus the priest with a multitude of "
        "the brothers.[[cite:f18b-cadw-aberdaron]]",
        "Lewis also saw, near the shore, the remains of Capel Anelog, and on the headland the slight remains of Capel Mair, "
        "St Mary’s chapel, where seafarers prayed for protection before they faced the dangerous sound to "
        "Enlli.[[cite:g23-lewis-aberdaron]] The multitude of brothers on the Senacus stone is a fitting memorial for the "
        "company of saints with whom Hywyn came from Llydaw.",
        "## The Old Church Saved",
        "In time the church by the waves fell on hard days, and in 1841 a new church was built inland. The old one was "
        "saved because part of its south aisle had served as a school since 1835. By 1848 its restoration was proposed, "
        "to plans by Henry Kennedy, and it was completed in 1868; John Williams of Bangor did more work in "
        "1906.[[cite:f18b-cadw-aberdaron]]",
        "The parish around it lived by the sea: its village was chiefly of fishermen, who traded each week by sea with "
        "Liverpool in pigs, poultry and eggs and brought back coal.[[cite:g23-lewis-aberdaron]] "
        "Today Cadw lists the old church at Grade I, as one of the major churches of Llŷn.[[cite:f18b-cadw-aberdaron]] Hywyn’s "
        "church stands where it always stood, on the shore where the pilgrims gathered, the last church before the "
        "island of the saints.",
    ],
    cy=[
        "## Nawdd yn Aberdaron",
        "Roedd eglwys Hywyn ar ben draw Llŷn yn fwy na man gweddi i bererinion: roedd yn noddfa a amddiffynnai’r wlad ei "
        "hun. Mae Brut y Tywysogion yn adrodd sut na allai Gruffudd ap Rhys, a gwŷr yn chwilio amdano, "
        "wneud dim ond ffoi i eglwys Aberdaron am nawdd.[[cite:f18b-brut-aberdaron]]",
        "Pan anfonwyd gwŷr i’w dynnu allan, ‘ny adaỽd yr escyb a henafyeit y wlat hynny rac llygru naỽd yr eglỽys’, ni "
        "chaniataodd esgobion a henuriaid y wlad, rhag torri nawdd yr eglwys. Wedi’i ollwng o’r eglwys, aeth tua’r de i "
        "Ystrad Tywi, lle ymgynullodd llawer ato o bob tu.[[cite:f18b-brut-aberdaron]] Mae Samuel Lewis, wrth adrodd yr "
        "un hanes, yn dweud i glerigwyr y gymdogaeth amddiffyn y noddfa’n gadarn, ac i Ruffudd ddianc liw nos gyda’i "
        "ddilynwyr i fforest Ystrad Tywi.[[cite:f2c-lewis-aberdaron]]",
        "## Eglwys o Ganoniaid",
        "Mae Cadw yn cofnodi’r eglwys fel clas a sefydlwyd gan Hywyn ei hun, a ailgodwyd gan Ruffudd ap Cynan o Wynedd yn "
        "gynnar yn y ddeuddegfed ganrif mae’n debyg, ac a gofnodwyd gyntaf yn 1115. Yn 1252 roedd yn dal yn eglwys clas yn "
        "cael ei gwasanaethu gan ganoniaid; collodd ei statws colegol tua 1500, ac adeg y Diwygiad roedd dan Abaty Enlli "
        "dros y swnt.[[cite:f18b-cadw-aberdaron]] Roedd Lewis yn ei hadnabod fel eglwys a fu unwaith yn golegol, gyda "
        "hawl nawdd.[[cite:g23-lewis-aberdaron]]",
        "Mae’r adeilad yn adrodd yr un hanes mewn carreg. Mae ganddo ddwy ystlys gyfartal ochr yn ochr, yr ogleddol yn "
        "gorff gwreiddiol, o’r ddeuddegfed ganrif efallai, gyda drws gorllewinol cain o dair urdd. Codwyd yr ystlys "
        "ddeheuol tua 1500, gyda ffenestr ddwyreiniol fawr o bum golau ac arcêd gain o bum bwa ar bileri "
        "wythochrog.[[cite:f18b-cadw-aberdaron]]",
        "## Brodyr Anelog",
        "Yn y gangell mae dwy garreg sy’n mynd â hanes gwlad Hywyn yn ôl i’w oes ei hun. Cafwyd y ddwy ger Gors, yn "
        "Anelog, ar y bryn uwchben Aberdaron. Mae un yn darllen ‘Veracius pbr hic iacit’, yma y gorwedd Veracius yr "
        "offeiriad; a’r llall, ‘Senacus prsb hic iacit cum multitudinem fratrum’, yma y gorwedd Senacus yr offeiriad gyda "
        "lliaws o’r brodyr.[[cite:f18b-cadw-aberdaron]]",
        "Gwelodd Lewis hefyd, ger y glannau, olion Capel Anelog, ac ar y pentir olion prin Capel Mair, lle gweddïai "
        "morwyr am nawdd cyn wynebu’r swnt peryglus i Enlli.[[cite:g23-lewis-aberdaron]] Mae lliaws y brodyr ar garreg "
        "Senacus yn gofeb addas i’r cwmni o saint y daeth Hywyn gyda hwy o Lydaw.",
        "## Achub yr Hen Eglwys",
        "Ymhen amser daeth dyddiau caled ar yr eglwys wrth y tonnau, ac yn 1841 codwyd eglwys newydd yn y tir. Achubwyd yr "
        "hen un am fod rhan o’i hystlys ddeheuol wedi bod yn ysgol er 1835. Erbyn 1848 cynigiwyd ei hadfer, ar gynlluniau "
        "Henry Kennedy, a chwblhawyd y gwaith yn 1868; gwnaeth John Williams o Fangor ragor yn 1906.[[cite:f18b-cadw-aberdaron]]",
        "Bywiai’r plwyf o’i hamgylch ar y môr: pysgotwyr oedd pobl y pentref yn bennaf, a fasnachai bob wythnos dros y "
        "môr â Lerpwl mewn moch, dofednod ac wyau a dod â glo yn ôl.[[cite:g23-lewis-aberdaron]] "
        "Heddiw mae Cadw yn rhestru’r hen eglwys yn Radd I, fel un o eglwysi mawr Llŷn.[[cite:f18b-cadw-aberdaron]] Saif eglwys "
        "Hywyn lle safodd erioed, ar y traeth lle ymgasglai’r pererinion, yr eglwys olaf cyn ynys y saint.",
    ],
)

# ================================================================ events/the-national-wool-museum-is-founded
_c("f18b-lewis-penboyr", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Penboyr", LEWIS,
   ("Penboyr, Carmarthenshire, 4 miles south-east of Newcastle Emlyn, 1,376 people; about 5,600 acres with 1,200 more "
    "of common; the Teifi bounds it to the north and the Bargod runs through part of it; within it are Moelfre hill and "
    "the village of Velindre (Felindre); the church of St Llawddog, very ancient and dilapidated, was taken down and "
    "rebuilt from the ground in 1809 at the sole cost of the incumbent, the Rev. Thomas Beynon, archdeacon of Cardigan, "
    "who also walled the churchyard; a chapel of ease, Trinity Chapel, served the distant part of the parish; the "
    "churchyard is thought to occupy part of a Roman camp, a pot of Roman coins was found nearby, and part of an ancient "
    "road and other Roman traces have been found; several tumuli.",
    "Penboyr, Sir Gaerfyrddin, 4 milltir i’r de-ddwyrain o Gastellnewydd Emlyn, 1,376 o bobl; tua 5,600 erw a 1,200 yn "
    "rhagor o gomin; Teifi yw ei ffin i’r gogledd ac mae’r Bargod yn rhedeg drwy ran ohono; ynddo mae bryn Moelfre a "
    "phentref Felindre; tynnwyd eglwys Llawddog, hynafol iawn a dadfeiliedig, i lawr a’i hailgodi o’r sylfeini yn 1809 ar "
    "draul y periglor yn unig, y Parch. Thomas Beynon, archddiacon Aberteifi, a gaeodd y fynwent â mur hefyd; "
    "gwasanaethai capel anwes, Capel y Drindod, ran bell y plwyf; tybir bod y fynwent ar ran o wersyll Rhufeinig, cafwyd "
    "pot o geiniogau Rhufeinig gerllaw, a chafwyd rhan o hen ffordd ac olion Rhufeinig eraill; sawl crug."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp299-308")

_c("f18b-mw-drefach", ("Amgueddfa Cymru", "Amgueddfa Cymru"),
   "Dre-fach Felindre and the Woollen Industry",
   ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
   ("By the 1890s there were over 250 woollen factories in west Wales, 23 of them in and around Dre-fach Felindre; the mills made shirts, underwear and blankets, popular with the workers of the south Wales coalfield; the villagers, "
    "relying on industry rather than farming, grew in outlook ‘much more akin to inhabitants of the industrial valleys’; "
    "workers formed choirs and bands, among them the Silver Band led by Albert Evans; the Bargoed Teifi Mixed Choral "
    "Society took first prize at the Carmarthen National Eisteddfod of 1911 and came home to a hero’s welcome; in 1897 "
    "the village eisteddfod’s choir competition was for choirs of no fewer than 100 voices; Bethel Chapel was enlarged in "
    "1840; the Lewis family of Cambrian Mills were deacons there, and the mill’s gas engine gave the chapel its "
    "electricity; the Red Dragon Hall was built in 1922, and Johnny Lewis of Cambrian Mills gave £8,000 towards a new hall "
    "in 1964 and gave Parc Puw to the village; a reading room was completed in 1890; in the First World War the mills "
    "worked twenty-four hours a day on flannel for the War Office; about 80 people worked at Cambrian Mills in Nesta "
    "Morgan’s time, and the staff had yearly bus trips to Builth Wells, Llandrindod Wells and Neath.",
    "Erbyn y 1890au roedd dros 250 o ffatrïoedd gwlân yng ngorllewin Cymru, 23 ohonynt yn Nre-fach Felindre a’r cyffiniau; gwnâi’r melinau grysau, dillad isaf a blancedi, a oedd yn boblogaidd gyda gweithwyr maes glo’r de; tyfodd agwedd "
    "pobl y pentref, a ddibynnai ar ddiwydiant yn hytrach na ffermio, yn debycach i drigolion y cymoedd diwydiannol; "
    "ffurfiodd y gweithwyr gorau a bandiau, yn eu plith y Band Arian dan arweiniad Albert Evans; enillodd Cymdeithas "
    "Gorawl Gymysg Bargoed Teifi y wobr gyntaf yn Eisteddfod Genedlaethol Caerfyrddin 1911 a dod adref i groeso arwyr; yn "
    "1897 roedd cystadleuaeth gorawl eisteddfod y pentref i gorau o ddim llai na 100 o leisiau; helaethwyd Capel Bethel yn "
    "1840; roedd teulu Lewis o Felin Cambrian yn ddiaconiaid yno, a rhoddai injan nwy’r felin drydan i’r capel; codwyd "
    "Neuadd y Ddraig Goch yn 1922, a rhoddodd Johnny Lewis o Felin Cambrian £8,000 at neuadd newydd yn 1964 a rhoi Parc "
    "Puw i’r pentref; cwblhawyd ystafell ddarllen yn 1890; yn y Rhyfel Byd Cyntaf gweithiai’r melinau bedair awr ar hugain "
    "y dydd ar wlanen i’r Swyddfa Ryfel; gweithiai tua 80 o bobl ym Melin Cambrian yn amser Nesta Morgan, a châi’r "
    "staff dripiau bws blynyddol i Lanfair-ym-Muallt, Llandrindod a Chastell-nedd."),
   "https://museum.wales/blog/2126/Dre-fach-Felindre-and-the-Woollen-Industry-/")

_c("f18b-mw-fire", ("Amgueddfa Cymru", "Amgueddfa Cymru"),
   "Fire in the Mill",
   ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
   ("In 1900 the Dre-fach Felindre area had 52 mills in full production; in the First World War the Welsh woollen "
    "industry made blankets and uniforms, and Welsh grey homespun, Brethyn Llwyd, was commissioned by the War Office for "
    "the uniforms of the new Welsh Army Corps; after the war 12 million yards of surplus flannel were sold off by the "
    "government at low prices; flannel shirts sold at 52s 6d a dozen in 1916 and 38 shillings by 1923; demand for "
    "flannel underwear fell with knitted underwear from the hosiery makers of the East Midlands, Scotland and northern "
    "England; on 11 July 1919 Cambrian Mills caught fire and the three-storey south mill was destroyed; the manager, "
    "John Davies, was on holiday at Llanwrtyd Wells and could not read the telegram, which was in English, until a "
    "passing gentleman read it; David Lewis rebuilt the mill only two storeys high but much longer; glass cracked by the "
    "heat in the north mill can still be seen at the museum; another 21 factories closed in the area after the war.",
    "Yn 1900 roedd gan ardal Dre-fach Felindre 52 o felinau yn gweithio’n llawn; yn y Rhyfel Byd Cyntaf gwnâi’r diwydiant "
    "gwlân flancedi a lifrai, a chomisiynwyd brethyn llwyd cartref gan y Swyddfa Ryfel ar gyfer lifrai Corfflu Byddin "
    "Cymru newydd; wedi’r rhyfel gwerthwyd 12 miliwn llathen o wlanen dros ben gan y llywodraeth am brisiau isel; "
    "gwerthid crysau gwlanen am 52s 6c y dwsin yn 1916 a 38 swllt erbyn 1923; syrthiodd y galw am ddillad isaf gwlanen "
    "gyda dillad isaf wedi’u gwau gan wneuthurwyr hosanau Canolbarth Lloegr, yr Alban a gogledd Lloegr; ar 11 Gorffennaf "
    "1919 aeth Melin Cambrian ar dân a dinistriwyd y felin ddeheuol dri llawr; roedd y rheolwr, John Davies, ar wyliau "
    "yn Llanwrtyd ac ni allai ddarllen y telegram, a oedd yn Saesneg, nes i ŵr bonheddig a âi heibio ei ddarllen; "
    "ailgododd David Lewis y felin yn ddau lawr yn unig ond yn llawer hwy; mae gwydr a holltwyd gan y gwres yn y felin "
    "ogleddol i’w weld o hyd yn yr amgueddfa; caeodd 21 o ffatrïoedd eraill yn yr ardal wedi’r rhyfel."),
   "https://museum.wales/blog/2041/Fire-in-the-Mill/")

ADD["event:The National Wool Museum is founded"] = dict(
    en=[
        "## Felindre in 1849",
        "Long before the museum, and before the great mills, the village was a small place in the parish of Penboyr. "
        "Samuel Lewis, in 1849, found a parish of 1,376 people (from the census of 1841), bounded by the Teifi on the north and crossed by the "
        "Bargod, with Moelfre hill and the village of Felindre within it.[[cite:f18b-lewis-penboyr]]",
        "Its church was dedicated to Saint Llawddog. The old church had been taken down "
        "and rebuilt from the ground in 1809, at the sole cost of the incumbent, Thomas Beynon, archdeacon of Cardigan, who "
        "also walled the churchyard; and the churchyard was thought to lie on part of a Roman camp, for a pot of Roman "
        "coins and traces of an old road had been found nearby.[[cite:f18b-lewis-penboyr]]",
        "## A Village of the Mills",
        "By the 1890s there were 23 woollen factories in and around Dre-fach Felindre. The mills made shirts, "
        "underwear and blankets, which were especially popular with the workers of the south Wales coalfield, and the "
        "village, living by industry rather than farming, came to share the outlook of the industrial valleys, with which "
        "it traded constantly.[[cite:f18b-mw-drefach]]",
        "The mill workers formed choirs and bands. The Silver Band, led by Albert Evans, won many prizes, and the Bargoed "
        "Teifi Mixed Choral Society took first prize at the Carmarthen National Eisteddfod in 1911 and came home to a "
        "hero’s welcome. The village’s own eisteddfod was no small affair: in 1897 its choir competition was for choirs of "
        "no fewer than a hundred voices.[[cite:f18b-mw-drefach]]",
        "Bethel Chapel in Dre-fach was enlarged in 1840 for the growing people, and the Lewis family of the Cambrian Mills "
        "were its deacons; the mill’s gas engine gave the chapel its electric light. A reading room was opened in 1890, "
        "the Red Dragon Hall was built in 1922, and Johnny Lewis of the Cambrian Mills later gave £8,000 towards a new "
        "hall and gave the land of Parc Puw to the village.[[cite:f18b-mw-drefach]]",
        "## War Work and the Fire of 1919",
        "In 1900 the district had 52 mills in full production. In the First World War they turned to blankets and "
        "uniforms, and the War Office ordered Welsh grey homespun, brethyn llwyd, for the uniforms of the new Welsh Army "
        "Corps.[[cite:f18b-mw-fire]] The mills of Dre-fach Felindre worked twenty-four hours a day to keep up with the "
        "orders for flannel.[[cite:f18b-mw-drefach]]",
        "On 11 July 1919 the Cambrian Mills caught fire, and the three-storey south mill was destroyed. David Lewis "
        "rebuilt it only two storeys high but much longer, and the glass in the north mill that was cracked by the heat "
        "can still be seen at the museum today.[[cite:f18b-mw-fire]]",
        "After the war, hard years came. The government sold 12 million yards of surplus flannel at low prices; a dozen "
        "flannel shirts that sold for 52s 6d in 1916 fetched only 38 shillings by 1923; and knitted underwear from the "
        "hosiery makers of England and Scotland took the place of flannel. Another 21 factories in the district "
        "closed.[[cite:f18b-mw-fire]]",
        "Yet the Cambrian Mills worked on, with about eighty people in the time of Nesta Morgan, who remembered the "
        "yearly staff outings by bus to Builth Wells, Llandrindod Wells and Neath.[[cite:f18b-mw-drefach]] It was that "
        "long story, of a whole village built on wool, that J. Geraint Jenkins set out to save, and that the museum in "
        "the old Cambrian Mills now keeps.",
    ],
    cy=[
        "## Felindre yn 1849",
        "Ymhell cyn yr amgueddfa, a chyn y melinau mawr, lle bach ym mhlwyf Penboyr oedd y pentref. Yn 1849 cafodd Samuel "
        "Lewis blwyf o 1,376 o bobl (yn ôl cyfrifiad 1841), gyda Theifi’n ffin iddo i’r gogledd a’r Bargod yn ei groesi, a bryn Moelfre a "
        "phentref Felindre ynddo.[[cite:f18b-lewis-penboyr]]",
        "Roedd ei eglwys wedi’i chysegru i Sant Llawddog. Roedd yr hen eglwys wedi’i thynnu i "
        "lawr a’i hailgodi o’r sylfeini yn 1809, ar draul y periglor yn unig, Thomas Beynon, archddiacon Aberteifi, a "
        "gaeodd y fynwent â mur hefyd; a thybid bod y fynwent ar ran o wersyll Rhufeinig, oherwydd cafwyd pot o geiniogau "
        "Rhufeinig ac olion hen ffordd gerllaw.[[cite:f18b-lewis-penboyr]]",
        "## Pentref y Melinau",
        "Erbyn y 1890au roedd 23 o ffatrïoedd gwlân yn Nre-fach Felindre a’r cyffiniau. Gwnâi’r melinau grysau, dillad isaf a "
        "blancedi, a oedd yn arbennig o boblogaidd gyda gweithwyr maes glo’r de, a daeth y pentref, a fyw ar ddiwydiant yn "
        "hytrach na ffermio, i rannu agwedd y cymoedd diwydiannol, y masnachai â hwy’n gyson.[[cite:f18b-mw-drefach]]",
        "Ffurfiodd gweithwyr y melinau gorau a bandiau. Enillodd y Band Arian, dan arweiniad Albert Evans, lawer o "
        "wobrau, a chipiodd Cymdeithas Gorawl Gymysg Bargoed Teifi y wobr gyntaf yn Eisteddfod Genedlaethol Caerfyrddin yn "
        "1911 a dod adref i groeso arwyr. Nid peth bach oedd eisteddfod y pentref ei hun: yn 1897 roedd ei chystadleuaeth "
        "gorawl i gorau o ddim llai na chant o leisiau.[[cite:f18b-mw-drefach]]",
        "Helaethwyd Capel Bethel yn Nre-fach yn 1840 ar gyfer y boblogaeth a dyfai, a theulu Lewis o Felin Cambrian oedd "
        "ei ddiaconiaid; rhoddai injan nwy’r felin olau trydan i’r capel. Agorwyd ystafell ddarllen yn 1890, codwyd "
        "Neuadd y Ddraig Goch yn 1922, ac yn ddiweddarach rhoddodd Johnny Lewis o Felin Cambrian £8,000 at neuadd newydd a "
        "rhoi tir Parc Puw i’r pentref.[[cite:f18b-mw-drefach]]",
        "## Gwaith Rhyfel a Thân 1919",
        "Yn 1900 roedd gan yr ardal 52 o felinau’n gweithio’n llawn. Yn y Rhyfel Byd Cyntaf troesant at flancedi a "
        "lifrai, ac archebodd y Swyddfa Ryfel frethyn llwyd cartref ar gyfer lifrai Corfflu Byddin Cymru "
        "newydd.[[cite:f18b-mw-fire]] Gweithiai melinau Dre-fach Felindre bedair awr ar hugain y dydd i gadw i fyny â’r "
        "archebion am wlanen.[[cite:f18b-mw-drefach]]",
        "Ar 11 Gorffennaf 1919 aeth Melin Cambrian ar dân, a dinistriwyd y felin ddeheuol dri llawr. Ailgododd David "
        "Lewis hi’n ddau lawr yn unig ond yn llawer hwy, ac mae’r gwydr yn y felin ogleddol a holltwyd gan y gwres i’w "
        "weld yn yr amgueddfa hyd heddiw.[[cite:f18b-mw-fire]]",
        "Wedi’r rhyfel daeth blynyddoedd caled. Gwerthodd y llywodraeth 12 miliwn llathen o wlanen dros ben am brisiau "
        "isel; dwsin o grysau gwlanen a werthai am 52s 6c yn 1916 yn nôl 38 swllt yn unig erbyn 1923; a chymerodd dillad "
        "isaf wedi’u gwau gan wneuthurwyr hosanau Lloegr a’r Alban le’r wlanen. Caeodd 21 o ffatrïoedd eraill yn yr "
        "ardal.[[cite:f18b-mw-fire]]",
        "Ond daliodd Melin Cambrian ati, gyda thua phedwar ugain o bobl yn amser Nesta Morgan, a gofiai dripiau bws "
        "blynyddol y staff i Lanfair-ym-Muallt, Llandrindod a Chastell-nedd.[[cite:f18b-mw-drefach]] Yr hanes hir hwnnw, am "
        "bentref cyfan a godwyd ar wlân, a geisiodd J. Geraint Jenkins ei achub, ac a geidw’r amgueddfa yn hen Felin "
        "Cambrian heddiw.",
    ],
)

# ================================================================ people/dyfnog
_c("f18b-lewis-llanrhaeadr", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Llanrhaiadr-in-Kinmerch", LEWIS,
   ("Llanrhaeadr yng Nghinmeirch, 3 miles south-east of Denbigh, 2,039 people; the parish is fourteen miles long and on "
    "average three broad, and abounds with limestone, quarried in many places and burnt in kilns for manure and used "
    "for building; in the rock under Cader yr Arglwyddes, ‘the peeress’s chair’, a rise about a quarter of a mile west "
    "of the church, masses of silex are found holding agate, jasper, crystallised sulphate of lime and chalcedony, very "
    "pure and beautiful; from its summit a view of the whole Vale of Clwyd between Denbigh and Ruthin and of Denbigh "
    "Castle; attempts to find copper ore had not paid; the village stands on the road from Ruthin to Denbigh; courts "
    "leet and baron are held at Easter and Michaelmas by the steward of the Bishop of Bangor for his manors of Llech "
    "and Llan; a fair on 17 October; the church of St Dyfnog is chiefly remarkable for its lofty east window of five "
    "lights in the Decorated style, with fine stained glass, the Root of Jesse filling the three central lights, with "
    "patriarchs of the Old Testament on each side, and beneath it the date M.CCCCCXXXIII; said to have belonged to "
    "Basingwerk Abbey and to have been brought here at the Dissolution; a handsome effigy of Maurice Jones in white "
    "marble, kneeling under a canopy held up by weeping figures; Jane, his widow, daughter of Sir Walter Bagot, was a "
    "great benefactress, and a memorial in the church in the Welsh language records her gifts in 1729 of communion "
    "plate worth £60, a cloth for the communion table, three prayer books and a folio Bible, and her almshouses for "
    "eight poor people of the parish for ever; the almshouses, Llanrhaeadr Hospital, bear an inscription over the west "
    "archway that they were built and endowed in 1722; four men and four women live there, most above eighty, each with "
    "£8 a year and a pound more at Christmas, clothing and coal, and each house has a small garden; Lord Bagot, grand-nephew of the foundress, repaired them "
    "in 1829; near the church the remains of an ancient bath, Ffynnon Ddyfnog, once believed to work cures and much "
    "resorted to, the votive offerings of its visitors being partly used to adorn the church.",
    "Llanrhaeadr yng Nghinmeirch, 3 milltir i’r de-ddwyrain o Ddinbych, 2,039 o bobl; mae’r plwyf yn bedair milltir ar "
    "ddeg o hyd a thair o led ar gyfartaledd, ac yn llawn calchfaen, a gloddir mewn llawer man a’i losgi mewn odynau "
    "yn wrtaith a’i ddefnyddio i adeiladu; yn y graig dan Gader yr Arglwyddes, codiad tua chwarter milltir i’r gorllewin "
    "o’r eglwys, ceir talpiau o silica yn dal agat, iasbis, sylffad calch crisialog a chalsedoni, pur a hardd iawn; o’i "
    "gopa golygfa o Ddyffryn Clwyd cyfan rhwng Dinbych a Rhuthun ac o Gastell Dinbych; ni thalodd ymdrechion i gael mwyn "
    "copr; saif y pentref ar y ffordd o Ruthun i Ddinbych; cynhelir llysoedd leet a barwn adeg y Pasg a Gŵyl Fihangel gan "
    "stiward Esgob Bangor ar gyfer ei faenorau Llech a Llan; ffair ar 17 Hydref; mae eglwys Dyfnog yn fwyaf nodedig am ei "
    "ffenestr ddwyreiniol uchel o bum golau yn yr arddull Addurnedig, gyda gwydr lliw cain, Gwreiddyn Jesse yn llenwi’r "
    "tri golau canol, a phatriarchiaid yr Hen Destament o boptu, ac oddi tano y dyddiad M.CCCCCXXXIII; dywedir iddi "
    "berthyn i Abaty Dinas Basing a’i dwyn yma adeg y Diddymu; delw hardd o Maurice Jones mewn marmor gwyn, yn penlinio "
    "dan ganopi a ddelir gan ffigurau wylofus; roedd Jane, ei weddw, merch Syr Walter Bagot, yn gymwynaswraig fawr, ac "
    "mae cofeb yn yr eglwys yn Gymraeg yn cofnodi ei rhoddion yn 1729 o lestri cymun gwerth £60, lliain i fwrdd y cymun, "
    "tri llyfr gweddi a Beibl ffolio, a’i helusendai i wyth o dlodion y plwyf am byth; mae ar yr elusendai, Ysbyty "
    "Llanrhaeadr, arysgrif uwch y bwa gorllewinol iddynt gael eu codi a’u gwaddoli yn 1722; mae pedwar dyn a phedair "
    "menyw yn byw yno, y rhan fwyaf dros bedwar ugain, pob un ag £8 y flwyddyn a phunt yn rhagor adeg y Nadolig, dillad "
    "a glo, a gardd fach gan bob tŷ; atgyweiriwyd hwy yn 1829 gan yr Arglwydd Bagot, gor-nai’r sefydlydd; ger yr eglwys mae olion hen faddon, "
    "Ffynnon Ddyfnog, y credid gynt ei bod yn iacháu ac y cyrchid ati’n fawr, a defnyddid rhan o offrymau ei hymwelwyr i "
    "harddu’r eglwys."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp75-85")

ADD["person:dyfnog"] = dict(
    en=[
        "## The Parish Under Cader yr Arglwyddes",
        "The places that bear Dyfnog’s name are scattered across Wales, but his own parish was a great one. Samuel Lewis, "
        "in 1849, found Llanrhaeadr yng Nghinmeirch a parish of 2,039 people (from the census of 1841), fourteen miles long and on average three "
        "wide, three miles south-east of Denbigh on the road to Ruthin.[[cite:f18b-lewis-llanrhaeadr]]",
        "The same limestone that sends Dyfnog’s stream bursting from the hill was quarried all over the parish and burnt "
        "in kilns for the fields. A quarter of a mile west of the church rises Cader yr Arglwyddes, ‘the peeress’s chair’, "
        "and in the rock beneath it are masses of flint holding agate, jasper and chalcedony, very pure and beautiful. "
        "From its summit, Lewis wrote, the whole Vale of Clwyd lies open between Denbigh and Ruthin, with the walls and "
        "towers of Denbigh Castle in full view.[[cite:f18b-lewis-llanrhaeadr]]",
        "The parish belonged in part to the Bishop of Bangor, whose steward held courts there at Easter and Michaelmas for "
        "the bishop’s manors of Llech and Llan, and a fair was held each year on 17 October.[[cite:f18b-lewis-llanrhaeadr]]",
        "## The Root of Jesse",
        "The pilgrims to the well left their mark on the church itself. Lewis wrote that the votive offerings of those who "
        "came to Ffynnon Ddyfnog were partly spent on adorning the church, and its greatest ornament is the window.[[cite:f18b-lewis-llanrhaeadr]]",
        "He describes it as a lofty east window of five lights, filled with fine stained glass. The Root of Jesse, the "
        "family tree of Christ springing from Jesse, fills the three central lights, and on each side stand some of the "
        "great patriarchs of the Old Testament; beneath it is the date M.CCCCCXXXIII, 1533.[[cite:f18b-lewis-llanrhaeadr]] "
        "So the glass that was hidden in the parish chest and brought back in 1661 was paid for, in one tradition at "
        "least, by the very people who came to bathe at Dyfnog’s spring.",
        "## Jane Jones and the Almshouses",
        "The church holds a later monument too: a handsome figure of Maurice Jones in white marble, kneeling under a canopy "
        "held up by weeping figures. His widow, Jane, a daughter of Sir Walter Bagot, was one of the great givers of the "
        "parish.[[cite:f18b-lewis-llanrhaeadr]]",
        "A memorial in the church, written in Cymraeg, records her gifts in 1729: communion plate worth £60, a cloth for "
        "the communion table, three prayer books and a great folio Bible. It tells too of the almshouses she built for "
        "eight poor people of the parish for ever.[[cite:f18b-lewis-llanrhaeadr]]",
        "Those almshouses, known as Llanrhaeadr Hospital, carry an inscription over the west archway saying that they were "
        "built and endowed in 1722. In Lewis’s day four men and four women lived there, most of them over eighty, each "
        "with £8 a year and a pound more at Christmas, with clothes and coal besides, and each house had its small "
        "garden. Lord Bagot, the foundress’s great-nephew, had repaired and improved them in "
        "1829.[[cite:f18b-lewis-llanrhaeadr]]",
        "## The Well in Lewis’s Day",
        "Near the church, Lewis saw the remains of the ancient bath of Ffynnon Ddyfnog, once believed to work wonderful "
        "cures and much visited by the sick.[[cite:f18b-lewis-llanrhaeadr]] Between the saint who stood beneath the cold "
        "water, the window that the pilgrims helped to adorn and the almshouses that sheltered the old of the parish, "
        "Llanrhaeadr has kept faith with Dyfnog’s gift of care for those in need.",
    ],
    cy=[
        "## Y Plwyf dan Gader yr Arglwyddes",
        "Mae’r lleoedd sy’n dwyn enw Dyfnog ar wasgar drwy Gymru, ond roedd ei blwyf ei hun yn un mawr. Yn 1849 cafodd "
        "Samuel Lewis Lanrhaeadr yng Nghinmeirch yn blwyf o 2,039 o bobl (yn ôl cyfrifiad 1841), pedair milltir ar ddeg o hyd a thair o led ar "
        "gyfartaledd, dair milltir i’r de-ddwyrain o Ddinbych ar y ffordd i Ruthun.[[cite:f18b-lewis-llanrhaeadr]]",
        "Cloddid yr un calchfaen sy’n gyrru nant Dyfnog allan o’r bryn ar hyd a lled y plwyf, a’i losgi mewn odynau ar "
        "gyfer y caeau. Chwarter milltir i’r gorllewin o’r eglwys mae Cader yr Arglwyddes yn codi, ac yn y graig oddi "
        "tani mae talpiau o gallestr yn dal agat, iasbis a chalsedoni, pur a hardd iawn. O’i chopa, ysgrifennodd Lewis, "
        "mae Dyffryn Clwyd cyfan yn agored rhwng Dinbych a Rhuthun, a muriau a thyrau Castell Dinbych yn llawn "
        "golwg.[[cite:f18b-lewis-llanrhaeadr]]",
        "Perthynai’r plwyf yn rhannol i Esgob Bangor, a chynhaliai ei stiward lysoedd yno adeg y Pasg a Gŵyl Fihangel ar "
        "gyfer maenorau’r esgob, Llech a Llan, a chynhelid ffair bob blwyddyn ar 17 Hydref.[[cite:f18b-lewis-llanrhaeadr]]",
        "## Gwreiddyn Jesse",
        "Gadawodd pererinion y ffynnon eu hôl ar yr eglwys ei hun. Ysgrifennodd Lewis y gwerid rhan o offrymau’r rhai a "
        "ddeuai i Ffynnon Ddyfnog ar harddu’r eglwys, a’r ffenestr yw ei haddurn mwyaf.[[cite:f18b-lewis-llanrhaeadr]]",
        "Mae’n ei disgrifio fel ffenestr ddwyreiniol uchel o bum golau, yn llawn gwydr lliw cain. Mae Gwreiddyn Jesse, "
        "achau Crist yn tarddu o Jesse, yn llenwi’r tri golau canol, ac o boptu saif rhai o batriarchiaid mawr yr Hen "
        "Destament; oddi tani mae’r dyddiad M.CCCCCXXXIII, 1533.[[cite:f18b-lewis-llanrhaeadr]] Felly talwyd am y gwydr a "
        "guddiwyd yng nghist y plwyf ac a ddaeth yn ôl yn 1661, mewn un traddodiad o leiaf, gan yr union bobl a ddeuai i "
        "ymdrochi yn ffynnon Dyfnog.",
        "## Jane Jones a’r Elusendai",
        "Mae cofeb ddiweddarach yn yr eglwys hefyd: delw hardd o Maurice Jones mewn marmor gwyn, yn penlinio dan ganopi a "
        "ddelir gan ffigurau wylofus. Roedd ei weddw, Jane, merch Syr Walter Bagot, yn un o roddwyr mawr y "
        "plwyf.[[cite:f18b-lewis-llanrhaeadr]]",
        "Mae cofeb yn yr eglwys, yn Gymraeg, yn cofnodi ei rhoddion yn 1729: llestri cymun gwerth £60, lliain i fwrdd y "
        "cymun, tri llyfr gweddi a Beibl ffolio mawr. Mae’n sôn hefyd am yr elusendai a gododd i wyth o dlodion y plwyf am "
        "byth.[[cite:f18b-lewis-llanrhaeadr]]",
        "Mae arysgrif uwch bwa gorllewinol yr elusendai hynny, a elwir Ysbyty Llanrhaeadr, yn dweud iddynt gael eu codi a’u "
        "gwaddoli yn 1722. Yn nyddiau Lewis roedd pedwar dyn a phedair menyw yn byw yno, y rhan fwyaf dros bedwar ugain, "
        "pob un ag £8 y flwyddyn a phunt yn rhagor adeg y Nadolig, gyda dillad a glo hefyd, ac roedd gardd fach gan bob tŷ. "
        "Roedd yr Arglwydd Bagot, gor-nai’r sefydlydd, wedi’u hatgyweirio a’u gwella yn 1829.[[cite:f18b-lewis-llanrhaeadr]]",
        "## Y Ffynnon yn Nyddiau Lewis",
        "Ger yr eglwys gwelodd Lewis olion hen faddon Ffynnon Ddyfnog, y credid gynt ei bod yn gwneud iachâd rhyfeddol ac "
        "y cyrchai’r cleifion ati’n fawr.[[cite:f18b-lewis-llanrhaeadr]] Rhwng y sant a safai dan y dŵr oer, y ffenestr y "
        "bu’r pererinion yn helpu i’w harddu a’r elusendai a roddai gysgod i hen bobl y plwyf, mae Llanrhaeadr wedi cadw’n "
        "ffyddlon i rodd Dyfnog o ofal am y rhai mewn angen.",
    ],
)
