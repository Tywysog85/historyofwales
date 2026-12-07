"""Five-minute top-ups, batch b25c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LLOYD1 = ("J. E. Lloyd, A History of Wales, vol. I (1911)", "J. E. Lloyd, A History of Wales, cyf. I (1911)")
_LLOYD2 = ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)")
_L1URL = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_L2URL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_LL = ("Lloyd", "Lloyd")

# ================================================================ sources: Walter Map
_c("f25c-lloyd2-mapgruff", _LL, "A History of Wales, vol. II, chapter XI, ‘The Norman Conquest: first stage’, pp. 358–359", _LLOYD2,
   ("Border traditions kept by ‘the facile pen of Walter Map’ hand down a vivid portrait of Gruffudd ap Llywelyn whose outlines "
    "agree with the facts of history; as a youth he kept to his father’s hearth until one New Year’s Eve, driven out by his "
    "sister’s reproaches, he heard a cook say that one piece of beef in the cauldron always came back to the top, and from that "
    "moment he was another man; Map also tells how, when Gruffudd and King Edward met to make peace, neither would cross the "
    "Severn until Edward entered the ferry boat, when Gruffudd plunged into the water, embraced the boat and carried the king "
    "ashore on his shoulders.",
    "Mae traddodiadau’r ffin a gadwodd Gwallter Map yn rhoi darlun byw o Ruffudd ap Llywelyn sy’n cytuno â’r hanes; yn llanc "
    "arhosai wrth aelwyd ei dad nes i gerydd ei chwaer ei yrru allan un Nos Galan, a chlywed cogydd yn dweud bod un darn o gig "
    "eidion yn y crochan yn codi i’r wyneb bob tro, ac o’r funud honno roedd yn ddyn arall; mae Map hefyd yn adrodd sut na "
    "chroesai’r naill frenin na’r llall yr Hafren nes i Edward fynd i’r cwch fferi, a Gruffudd wedyn yn neidio i’r dŵr, yn "
    "cofleidio’r cwch ac yn cario’r brenin i’r lan ar ei ysgwyddau."),
   _L2URL)
_c("f25c-lloyd2-1056", _LL, "A History of Wales, vol. II, chapter XI, pp. 369–370 (the peace of 1056)", _LLOYD2,
   ("After Gruffudd’s victory of 16 June 1056 in the valley of the Machawy, Earl Harold, Earl Leofric and Ealdred of Worcester "
    "made a settlement by which Gruffudd swore to be under-king to King Edward; if the meeting described by Map is historical, "
    "this was in all likelihood the occasion, with Gruffudd waiting at Beachley near Chepstow and Edward sailing from Aust.",
    "Ar ôl buddugoliaeth Gruffudd ar 16 Mehefin 1056 yng nghwm Machawy, gwnaeth yr Iarll Harold, yr Iarll Leofric ac Ealdred o "
    "Gaerwrangon gytundeb, a Gruffudd yn tyngu bod yn is-frenin i’r Brenin Edward; os yw’r cyfarfod a ddisgrifia Map yn "
    "hanesyddol, dyma’r achlysur yn ôl pob tebyg, gyda Gruffudd yn aros yn Beachley ger Cas-gwent ac Edward yn hwylio o Aust."),
   _L2URL)
_c("f25c-lloyd2-society", _LL, "A History of Wales, vol. II, chapter XV § 4, ‘Welsh Society in 1200’, pp. 604–611", _LLOYD2,
   ("Lloyd names Gerald’s Description, Walter Map’s De Nugis Curialium and the Mabinogion as the sources for Welsh society about "
    "1200; ‘let the Cistercian boast, quoth the witty Walter Map, his abstinence from flesh; I pit against him the hardy "
    "Welshman, who eats no bread’; Map remarks that the Welsh wore little wool and no fur and went barefoot; a guest was free of "
    "the house and all it could afford until at least the third day, and no greater insult could be offered him than to suggest "
    "he was outstaying his welcome, and Map has a story on this very rule.",
    "Mae Lloyd yn enwi Disgrifiad Gerallt, De Nugis Curialium Gwallter Map a’r Mabinogion yn ffynonellau i fywyd Cymru tua 1200; "
    "‘bydded i’r Sistersiad ymffrostio na fwyty gig, medd y ffraeth Wallter Map; gosodaf yn ei erbyn y Cymro caled, na fwyty "
    "fara’; dywed Map mai ychydig o wlân a dim ffwr a wisgai’r Cymry, a’u bod yn droednoeth; câi gwestai ryddid y tŷ a’r cwbl a "
    "oedd ynddo hyd y trydydd dydd o leiaf, ac nid oedd sarhad mwy na hawlio ei fod yn aros yn rhy hir, ac mae gan Map stori am "
    "yr union reol honno."),
   _L2URL)
_c("f25c-lloyd1-brychan", _LL, "A History of Wales, vol. I, chapter VIII, pp. 270–271 and notes 237–238", _LLOYD1,
   ("The earliest references to Brychan are in Gerald’s Itinerary and in Map’s De Nugis, both especially valuable because "
    "Gerald and Walter knew Brecknock and its people; the storytellers of Brecknock told of Brychan’s marvellous ride to meet "
    "the hosts of Deheubarth with the fetter hanging to his horse’s foot; Map’s manuscript has ‘regem de Heulard’, which Lloyd "
    "takes for ‘regem Deheubard’.",
    "Mae’r cyfeiriadau cynharaf at Frychan yn Hanes y Daith Gerallt ac yn De Nugis Map, y ddau’n werthfawr am fod Gerallt a "
    "Gwallter yn adnabod Brycheiniog a’i phobl; soniai cyfarwyddiaid Brycheiniog am daith ryfeddol Brychan i gyfarfod â "
    "lluoedd Deheubarth a’r llyffethair yn hongian o droed ei geffyl; mae llawysgrif Map yn darllen ‘regem de Heulard’, sef "
    "‘regem Deheubard’ ym marn Lloyd."),
   _L1URL)
_c("f25c-lloyd2-hay", _LL, "A History of Wales, vol. II, chapter XII, pp. 437–438 and note", _LLOYD2,
   ("La Haie Taillée, ‘the clipped hedge’, which the Welsh rendered ‘Y Gelli Gandryll’, was the seat of a castle in "
    "Brycheiniog; Walter Map’s ‘Sepes Incisa’ is an attempt at a more elegant translation.",
    "La Haie Taillée, ‘y clawdd wedi’i dorri’, a droes y Cymry yn ‘Y Gelli Gandryll’, oedd safle castell ym Mrycheiniog; mae "
    "‘Sepes Incisa’ Gwallter Map yn ymgais at gyfieithiad mwy cain."),
   _L2URL)
_c("f25c-map-trinio", ("Walter Map", "Gwallter Map"), "The Courtier’s Trifles, book II, chapter xi (Bodl. MS 851), in English translation",
   ("Walter Map, De Nugis Curialium, trans. F. Tupper and M. B. Ogle, at Mary Jones’s Celtic Literature Collective",
    "Gwallter Map, De Nugis Curialium, cyf. F. Tupper ac M. B. Ogle, yng nghasgliad Mary Jones"),
   ("Gwestin of Gwestiniog’s son Trinio Faglog served the king of Deheubarth, who boasted that no land could withstand his "
    "raiders; Trinio answered that no one could carry off booty from King Brychan on a day when the mountain tops were free of "
    "cloud and the rivers of the valley misty; the king’s grandson Madog read this as a sign of clear weather, and the raiders "
    "went in with Trinio as guide; Brychan, told in his bath, rode a hobbled horse from Mount Cumeraic to his own country as if "
    "it were free, and his soldiers, full of courage, destroyed the raiders; mounds raised in memory of the victory remained in "
    "Map’s day.",
    "Gwasanaethai Trinio Faglog, mab Gwestin o Wastinog, frenin Deheubarth, a ymffrostiai na allai unrhyw wlad sefyll yn erbyn ei "
    "ysbeilwyr; atebodd Trinio na allai neb ddwyn ysbail oddi ar y Brenin Brychan ar ddiwrnod pan fo copaon y mynyddoedd yn glir "
    "a niwl ar afonydd y cwm; gwelodd Madog, ŵyr y brenin, mai arwydd o dywydd teg oedd hyn, ac aeth yr ysbeilwyr i mewn gyda "
    "Thrinio’n dywysydd; rhoed y newydd i Frychan yn ei faddon, a marchogodd geffyl llyffetheiriog o Fynydd Cumeraic i’w wlad ei "
    "hun fel pe bai’n rhydd, a’i filwyr yn llawn dewrder yn dinistrio’r ysbeilwyr; roedd twmpathau er cof am y fuddugoliaeth yn "
    "aros yn nyddiau Map."),
   "https://www.maryjones.us/ctexts/map5.html")

ADD["person:walter-map"] = dict(
    en=[
        "## Walter and the King of All Wales",
        "Of all the stories of Wales in Walter’s book, those of Gruffudd ap Llywelyn have meant most to historians. Sir John Edward Lloyd, who wrote the historical notes for the 1923 translation, said that border traditions, kept by Walter’s ready pen, hand down a vivid portrait of Gruffudd, and that its clear outlines agree with what history records of him.[[cite:f25c-lloyd2-mapgruff]]",
        "Walter tells how Gruffudd, as a quiet lad who kept to his father’s hearth, was driven out of doors one New Year’s Eve by his sister’s reproaches. Standing by the wall of a house, he heard a cook say that one piece of beef in the cauldron always came back to the top, however often he pushed it down. Gruffudd took the words as a sign of his own future, and from that moment he was another man.[[cite:f25c-lloyd2-mapgruff]]",
        "Walter also tells of a meeting between Gruffudd and King Edward of England on the two banks of the Severn. Neither king would cross to the other, for that would seem to admit he was the lesser, until Edward stepped into the ferry boat. Then Gruffudd, won over by his humility, waded into the water to meet the boat, embraced it and carried the king ashore on his shoulders.[[cite:f25c-lloyd2-mapgruff]]",
        "Lloyd thought that if the meeting took place, it was most likely at the peace made after Gruffudd’s victory of June 1056, when Gruffudd swore to be under-king to Edward, with Gruffudd waiting at Beachley near Chepstow and Edward sailing from Aust on the other side of the water.[[cite:f25c-lloyd2-1056]]",
        "## The Cymry as Walter Saw Them",
        "From kings, Walter turned to the people. Lloyd counted his book, with Gerald’s Description of Wales and the Mabinogion, among the chief sources for the life of Wales at the end of the twelfth century.[[cite:f25c-lloyd2-society]] Walter noticed that the Cymry wore little wool and no fur and went barefoot, and he made a joke of it at the expense of the monks: let the Cistercian boast that he goes without meat, he wrote, for against him he would set the hardy Welshman, who eats no bread.[[cite:f25c-lloyd2-society]]",
        "He knew too how highly the Cymry held their duty to a guest. Lloyd explains that a visitor in a Welsh house was free of the house and all it had until the third day at least, and that no greater insult could be offered to him than to hint that he had stayed too long. Walter has a story that turns on that very rule.[[cite:f25c-lloyd2-society]]",
        "Walter knew the border country of Brycheiniog best of all. Lloyd notes that the earliest accounts of Brychan, the king who gave Brycheiniog its name, are in Gerald and in Walter, and that both are especially valuable because the two men knew Brecknock and its people.[[cite:f25c-lloyd1-brychan]] Even the name of Hay, Y Gelli Gandryll, the clipped hedge, Walter put into Latin in his own way, as Sepes Incisa.[[cite:f25c-lloyd2-hay]]",
        "## Trinio and King Brychan",
        "One of Walter’s Brycheiniog stories carries on from that of Gwestin of Gwestiniog and the maiden of the lake at Llan-gors. Their son, Trinio Faglog, went to serve the king of Deheubarth, and at his table he heard the king boast that no land under heaven could keep its cattle from his raiders.[[cite:f25c-map-trinio]][[cite:f25c-lloyd1-brychan]]",
        "Trinio answered that his own king, Brychan, was so strong in his own valour and in his men that no one could carry off booty from him on a morning when the mountain tops were clear of cloud and the rivers of the valley were misty. The king had him bound, but the king’s grandson Madog read the words as a sign of fair weather, and on the next clear day the raiders set out, with Trinio as their guide.[[cite:f25c-map-trinio]]",
        "Word reached Brychan in his bath. He sprang up, took his clothes and weapons, and rode a hobbled horse from Mount Cumeraic to his own country as easily as if it ran free. At the sight of him his soldiers, full of courage, fell on the raiders and destroyed them, and Walter says that the mounds raised in memory of the victory were still to be seen in his own day.[[cite:f25c-map-trinio]] It is the same ride that Lloyd found in the old accounts of Brychan, riding to meet the hosts of Deheubarth with the fetter hanging from his horse’s foot.[[cite:f25c-lloyd1-brychan]]",
        "Stories like these, heard on the border and written down by a clerk of the royal court, are why Walter’s book is still read for the history of Wales. Through him the memories of the Cymry of Brycheiniog and the deeds of Gruffudd ap Llywelyn reached the court of Henry II, and they can still be read today.[[cite:g82-dwb-map]]",
    ],
    cy=[
        "## Gwallter a brenin Cymru gyfan",
        "O holl storïau Cymru yn llyfr Gwallter, y rhai am Ruffudd ap Llywelyn a fu bwysicaf i haneswyr. Dywedodd Syr John Edward Lloyd, a ysgrifennodd y nodiadau hanes i gyfieithiad 1923, fod traddodiadau’r ffin, a gadwyd gan ysgrifbin parod Gwallter, yn rhoi darlun byw o Ruffudd, a bod ei linellau clir yn cytuno â’r hyn a gofnodwyd amdano mewn hanes.[[cite:f25c-lloyd2-mapgruff]]",
        "Mae Gwallter yn adrodd sut y cafodd Gruffudd, llanc tawel a arhosai wrth aelwyd ei dad, ei yrru allan o’r tŷ un Nos Galan gan gerydd ei chwaer. Wrth sefyll wrth fur tŷ, clywodd gogydd yn dweud bod un darn o gig eidion yn y crochan yn codi i’r wyneb bob tro, waeth pa mor aml y gwthiai ef i lawr. Cymerodd Gruffudd y geiriau yn arwydd o’i ddyfodol ei hun, ac o’r funud honno roedd yn ddyn arall.[[cite:f25c-lloyd2-mapgruff]]",
        "Mae Gwallter hefyd yn sôn am gyfarfod rhwng Gruffudd a’r Brenin Edward o Loegr ar ddwy lan yr Hafren. Ni fynnai’r naill frenin na’r llall groesi at y llall, gan y byddai hynny fel cyfaddef mai ef oedd y lleiaf, nes i Edward gamu i’r cwch fferi. Yna, wedi ei ennill gan ei wyleidd-dra, rhydiodd Gruffudd i’r dŵr i gyfarfod â’r cwch, ei gofleidio, a chario’r brenin i’r lan ar ei ysgwyddau.[[cite:f25c-lloyd2-mapgruff]]",
        "Credai Lloyd, os bu’r cyfarfod, mai yn y cytundeb heddwch ar ôl buddugoliaeth Gruffudd ym Mehefin 1056 y bu hynny yn ôl pob tebyg, pan dyngodd Gruffudd fod yn is-frenin i Edward, gyda Gruffudd yn aros yn Beachley ger Cas-gwent ac Edward yn hwylio o Aust yr ochr draw i’r dŵr.[[cite:f25c-lloyd2-1056]]",
        "## Y Cymry yng ngolwg Gwallter",
        "O’r brenhinoedd, troes Gwallter at y bobl. Roedd Lloyd yn cyfrif ei lyfr, ynghyd â Disgrifiad Gerallt o Gymru a’r Mabinogion, ymhlith prif ffynonellau bywyd Cymru ar ddiwedd y ddeuddegfed ganrif.[[cite:f25c-lloyd2-society]] Sylwodd Gwallter mai ychydig o wlân a dim ffwr a wisgai’r Cymry, a’u bod yn cerdded yn droednoeth, a gwnaeth hwyl o hynny ar draul y mynachod: bydded i’r Sistersiad ymffrostio ei fod yn gwneud heb gig, meddai, oherwydd fe osodai ef yn ei erbyn y Cymro caled, na fwyty fara.[[cite:f25c-lloyd2-society]]",
        "Gwyddai hefyd mor uchel y daliai’r Cymry eu dyletswydd at westai. Eglura Lloyd fod ymwelydd mewn tŷ Cymreig yn rhydd o’r tŷ a’r cwbl a oedd ynddo hyd y trydydd dydd o leiaf, ac nad oedd sarhad mwy y gellid ei gynnig iddo nag awgrymu ei fod wedi aros yn rhy hir. Mae gan Wallter stori sy’n troi ar yr union reol honno.[[cite:f25c-lloyd2-society]]",
        "Gwlad y ffin ym Mrycheiniog oedd y wlad a adwaenai Gwallter orau oll. Noda Lloyd mai yng Ngerallt ac yng Ngwallter y ceir yr hanesion cynharaf am Frychan, y brenin a roes ei enw i Frycheiniog, a bod y ddau’n arbennig o werthfawr am fod y ddau ŵr yn adnabod Brycheiniog a’i phobl.[[cite:f25c-lloyd1-brychan]] Troes Gwallter hyd yn oed enw’r Gelli, Y Gelli Gandryll, y clawdd wedi’i dorri, i’r Lladin yn ei ffordd ei hun, yn Sepes Incisa.[[cite:f25c-lloyd2-hay]]",
        "## Trinio a’r Brenin Brychan",
        "Mae un o storïau Brycheiniog Gwallter yn dilyn stori Gwestin o Wastinog a morwyn y llyn yn Llan-gors. Aeth eu mab, Trinio Faglog, i wasanaethu brenin Deheubarth, ac wrth ei fwrdd clywodd y brenin yn ymffrostio na allai unrhyw wlad dan y nef gadw ei gwartheg rhag ei ysbeilwyr.[[cite:f25c-map-trinio]][[cite:f25c-lloyd1-brychan]]",
        "Atebodd Trinio fod ei frenin ei hun, Brychan, mor gryf yn ei wroldeb ei hun ac yn ei wŷr fel na allai neb ddwyn ysbail oddi arno ar fore pan fyddai copaon y mynyddoedd yn glir o gwmwl a niwl ar afonydd y cwm. Rhwymodd y brenin ef, ond gwelodd Madog, ŵyr y brenin, mai arwydd o dywydd teg oedd y geiriau, ac ar y diwrnod clir nesaf cychwynnodd yr ysbeilwyr, gyda Thrinio’n dywysydd iddynt.[[cite:f25c-map-trinio]]",
        "Daeth y newydd at Frychan yn ei faddon. Neidiodd ar ei draed, cymerodd ei ddillad a’i arfau, a marchogodd geffyl llyffetheiriog o Fynydd Cumeraic i’w wlad ei hun mor rhwydd â phe bai’n rhedeg yn rhydd. Pan welodd ei filwyr ef, yn llawn dewrder, rhuthrasant ar yr ysbeilwyr a’u dinistrio, a dywed Gwallter fod y twmpathau a godwyd er cof am y fuddugoliaeth i’w gweld o hyd yn ei ddydd ef.[[cite:f25c-map-trinio]] Yr un daith yw hon ag a gafodd Lloyd yn yr hen hanesion am Frychan, yn marchogaeth i gyfarfod â lluoedd Deheubarth a’r llyffethair yn hongian o droed ei geffyl.[[cite:f25c-lloyd1-brychan]]",
        "Storïau fel hyn, a glywyd ar y ffin ac a ysgrifennwyd gan glerc o’r llys brenhinol, yw’r rheswm pam y darllenir llyfr Gwallter o hyd ar gyfer hanes Cymru. Drwyddo ef cyrhaeddodd atgofion Cymry Brycheiniog a gweithredoedd Gruffudd ap Llywelyn lys Harri II, a gellir eu darllen o hyd heddiw.[[cite:g82-dwb-map]]",
    ],
)

# ================================================================ sources: Llandudoch
_c("f25c-lloyd2-carn", _LL, "A History of Wales, vol. II, chapter XI, pp. 393–394 (Mynydd Carn and William I at St Davids)", _LLOYD2,
   ("In 1081 Caradog ap Gruffudd tried to conquer Deheubarth and Rhys was forced to take refuge in the church of St Davids, where "
    "Gruffudd ap Cynan joined him and with his help won the victory of Mynydd Carn, which disposed of Caradog and firmly "
    "established Rhys upon his throne; in the same year William the Conqueror paid his one visit to Wales, as far as St Davids, "
    "which the monks called a pilgrimage; Lloyd thinks it most likely he met the new ruler of Deheubarth there and made a peace "
    "that lasted during William’s lifetime; in 1086 ‘Riset’ of Wales renders the king £40 a year, almost certainly the rent of "
    "Deheubarth paid by Rhys under a compact that protected him in his inheritance.",
    "Yn 1081 ceisiodd Caradog ap Gruffudd oresgyn Deheubarth a gorfu i Rys lochesu yn eglwys Tyddewi, lle yr ymunodd Gruffudd ap "
    "Cynan ag ef a, gyda’i help, ennill buddugoliaeth Mynydd Carn, a roes ben ar Garadog a sefydlu Rhys yn gadarn ar ei orsedd; yr "
    "un flwyddyn daeth Gwilym Goncwerwr ar ei unig ymweliad â Chymru, hyd Dyddewi, a alwyd yn bererindod gan y mynachod; cred "
    "Lloyd iddo gyfarfod â rheolwr newydd Deheubarth yno a gwneud heddwch a barhaodd tra bu Gwilym byw; yn 1086 mae ‘Riset’ o "
    "Gymru yn talu £40 y flwyddyn i’r brenin, sef rhent Deheubarth bron yn sicr, a dalai Rhys dan gytundeb a’i diogelai yn ei etifeddiaeth."),
   _L2URL)
_c("f25c-lloyd2-1088", _LL, "A History of Wales, vol. II, chapter XII, p. 398 (Rhys’s two wars for his crown)", _LLOYD2,
   ("Under William Rufus most of Deheubarth still acknowledged Rhys; he twice had to fight for his crown, but both times against "
    "Welshmen, not Normans: in 1088 the sons of Bleddyn, who ruled Powys, attacked him, and he was at first defeated and took "
    "refuge in Ireland, but soon returned with the aid of a Danish fleet and overthrew his rivals in a battle in which Madog and "
    "Rhiryd ap Bleddyn fell and their brother Cadwgan escaped; in 1091 he was once again triumphant at Llandudoch.",
    "Dan Wiliam Rufus roedd y rhan fwyaf o Ddeheubarth yn dal i gydnabod Rhys; bu’n rhaid iddo ymladd ddwywaith am ei goron, ond yn "
    "erbyn Cymry y ddau dro, nid Normaniaid: yn 1088 ymosododd meibion Bleddyn, a reolai Bowys, arno, a chafodd ei drechu ar y dechrau "
    "a ffoi i Iwerddon, ond dychwelodd yn fuan gyda llynges o Ddaniaid a threchu ei elynion mewn brwydr lle syrthiodd Madog a Rhiryd "
    "ap Bleddyn a dihangodd eu brawd Cadwgan; yn 1091 bu’n fuddugol unwaith eto yn Llandudoch."),
   _L2URL)
_c("f25c-lloyd2-tiron", _LL, "A History of Wales, vol. II, chapter XII § 3, p. 431 (the abbey of St Dogmaels)", _LLOYD2,
   ("The abbey of St Dogmaels grew from the ancient church of Llandudoch near the outlet of the Teifi; its real protector was the "
    "castle of Cardigan, but it lay in the lordship of Cemais and owed its existence to Robert fitz Martin, who gave the church "
    "about 1115 to the new abbey of St Saviour of Tiron, a reformed Benedictine house, and settled a few monks there under a "
    "prior; in a few years he gave a much ampler endowment and persuaded the abbot of Tiron to raise the house to an abbey; the "
    "first abbot, Fulchard, was installed not long after 1120.",
    "Tyfodd abaty Llandudoch o hen eglwys Llandudoch ger aber Teifi; castell Aberteifi oedd ei wir amddiffynnydd, ond roedd yn "
    "arglwyddiaeth Cemais ac yn ddyledus i Robert fitz Martin, a roes yr eglwys tua 1115 i abaty newydd Sant Salvator yn Tiron, tŷ "
    "Benedictaidd diwygiedig, a gosod ychydig fynachod yno dan brior; ymhen ychydig flynyddoedd rhoes waddol llawer helaethach a "
    "pherswadio abad Tiron i godi’r tŷ yn abaty; gosodwyd yr abad cyntaf, Fulchard, yn fuan ar ôl 1120."),
   _L2URL)

ADD["battle:llandudoch"] = dict(
    en=[
        "## The Road to the Crown",
        "Llandudoch was the second of the two wars that Rhys fought for his crown, and it helps to know how he had won it. In 1081 Caradog ap Gruffudd set out to conquer Deheubarth, and Rhys was pressed so hard that he took refuge in the church of St Davids. There Gruffudd ap Cynan came to join him, and with his help Rhys won the victory of Mynydd Carn, which disposed of Caradog and set Rhys firmly on his throne.[[cite:f25c-lloyd2-carn]]",
        "The History of Gruffudd ap Cynan records that Gruffudd landed at Porth Clais near St Davids, where Rhys had found sanctuary, and that together they beat Caradog and the men of Gwent and Glamorgan, and Trahaearn of Arwystli, the most powerful prince in the north.[[cite:g11-dwb-rhys]]",
        "In the same year William the Conqueror came as far as St Davids, the only time he ever came into Wales. The monks of St Davids remembered it as a pilgrimage to the shrine of Dewi. Lloyd thought it most likely that William met the new king of Deheubarth there and made a peace with him that lasted for the rest of William’s life.[[cite:f25c-lloyd2-carn]]",
        "In the great survey of 1086, ‘Riset’ of Wales pays the king a yearly rent of £40. Lloyd took this to be the rent of Deheubarth, paid by Rhys under an agreement that left him in peace in the lands of his fathers.[[cite:f25c-lloyd2-carn]]",
        "## The Sons of Bleddyn, 1088",
        "So long as William lived, that peace held. When the danger came, after his death, it came, as it would at Llandudoch, from Rhys’s own countrymen. In 1088 he was attacked by the sons of Bleddyn ap Cynfyn, who now ruled Powys, and at first he was beaten and had to take refuge in Ireland.[[cite:f25c-lloyd2-1088]]",
        "He was soon back, with the help of a Danish fleet, and he overthrew his rivals in a battle in which Madog and Rhiryd ap Bleddyn fell; their brother Cadwgan escaped with his life. Three years later came the rising of the sons of Cydifor, and once again, Lloyd writes, Rhys was triumphant.[[cite:f25c-lloyd2-1088]]",
        "## The Abbey by the Teifi",
        "The old church by the Teifi, where Rhys won the last of his victories, soon took a new shape. About 1115 Robert fitz Martin, lord of Cemais, gave the church of Llandudoch to the new abbey of St Saviour at Tiron in France, a reformed Benedictine house, and settled a few monks there under a prior.[[cite:f25c-lloyd2-tiron]]",
        "Its real protector was the castle of Cardigan, across the river, but it lay in the lordship of Cemais. Within a few years Robert formed a larger plan. He gave the house a much richer endowment and persuaded the abbot of Tiron to raise it to an abbey, and its first abbot, Fulchard, was installed not long after 1120.[[cite:f25c-lloyd2-tiron]]",
        "## The Monks of St Dogmaels",
        "The abbey grew into the mother of other houses. Its daughter houses were Caldey, Pill in Pembrokeshire and Glascarreg in Wexford, across the sea in Ireland, and there was much building at the abbey itself in the years 1150 to 1157.[[cite:t3e-monasticwales-stdogmaels]]",
        "Its church was first built in the earlier twelfth century, remodelled in the thirteenth and altered again in the early fourteenth, and in the early sixteenth century its north transept was given a fan vault. The walls still stand to a good height at the west end, along the north wall and in the north transept, and several carved stones are gathered in the ruins.[[cite:g06-cadw-lb-stdogabbey]]",
        "In 1534 the community was the abbot, William Here, and eight monks, and the abbey was dissolved on 24 February 1537.[[cite:t3e-monasticwales-stdogmaels]] By then more than four centuries had passed since Rhys ap Tewdwr had won his last victory by the mouth of the Teifi, and the ruins of the abbey still stand close to where he drove his rival to flight.[[cite:d1s-coflein-stdog]]",
    ],
    cy=[
        "## Y ffordd i’r goron",
        "Llandudoch oedd yr ail o’r ddau ryfel a ymladdodd Rhys am ei goron, a da yw gwybod sut yr enillodd hi. Yn 1081 aeth Caradog ap Gruffudd ati i oresgyn Deheubarth, a gwasgwyd Rhys mor galed nes iddo lochesu yn eglwys Tyddewi. Yno daeth Gruffudd ap Cynan i ymuno ag ef, a chyda’i help enillodd Rhys fuddugoliaeth Mynydd Carn, a roes ben ar Garadog a gosod Rhys yn gadarn ar ei orsedd.[[cite:f25c-lloyd2-carn]]",
        "Mae Hanes Gruffudd ap Cynan yn adrodd i Ruffudd lanio ym Mhorth Clais ger Tyddewi, lle y cawsai Rhys nawdd, ac iddynt gyda’i gilydd drechu Caradog a gwŷr Gwent a Morgannwg, a Thrahaearn o Arwystli, tywysog grymusaf y gogledd.[[cite:g11-dwb-rhys]]",
        "Yr un flwyddyn daeth Gwilym Goncwerwr cyn belled â Thyddewi, yr unig dro iddo erioed ddod i Gymru. Cofiai mynachod Tyddewi’r ymweliad fel pererindod at greirfa Dewi. Credai Lloyd mai tebycaf oll i Wilym gyfarfod â brenin newydd Deheubarth yno a gwneud heddwch ag ef a barhaodd weddill oes Gwilym.[[cite:f25c-lloyd2-carn]]",
        "Yn arolwg mawr 1086, mae ‘Riset’ o Gymru yn talu rhent blynyddol o £40 i’r brenin. Credai Lloyd mai rhent Deheubarth oedd hwn, a dalai Rhys dan gytundeb a’i gadawai mewn heddwch yn nhiroedd ei dadau.[[cite:f25c-lloyd2-carn]]",
        "## Meibion Bleddyn, 1088",
        "Tra bu Gwilym byw, fe ddaliodd yr heddwch hwnnw. Pan ddaeth y perygl, ar ôl ei farw, daeth, fel y deuai yn Llandudoch, oddi wrth gyd-wladwyr Rhys ei hun. Yn 1088 ymosododd meibion Bleddyn ap Cynfyn arno, a hwythau bellach yn rheoli Powys, a chafodd ei drechu ar y dechrau a bu’n rhaid iddo lochesu yn Iwerddon.[[cite:f25c-lloyd2-1088]]",
        "Buan y daeth yn ei ôl, gyda help llynges o Ddaniaid, a threchodd ei elynion mewn brwydr lle syrthiodd Madog a Rhiryd ap Bleddyn; dihangodd eu brawd Cadwgan â’i fywyd. Dair blynedd yn ddiweddarach daeth gwrthryfel meibion Cydifor, ac unwaith eto, medd Lloyd, bu Rhys yn fuddugol.[[cite:f25c-lloyd2-1088]]",
        "## Yr abaty ar lan Teifi",
        "Buan y cafodd yr hen eglwys ar lan Teifi, lle yr enillodd Rhys yr olaf o’i fuddugoliaethau, wedd newydd. Tua 1115 rhoes Robert fitz Martin, arglwydd Cemais, eglwys Llandudoch i abaty newydd Sant Salvator yn Tiron yn Ffrainc, tŷ Benedictaidd diwygiedig, a gosod ychydig fynachod yno dan brior.[[cite:f25c-lloyd2-tiron]]",
        "Castell Aberteifi, yr ochr draw i’r afon, oedd ei wir amddiffynnydd, ond roedd yn arglwyddiaeth Cemais. Ymhen ychydig flynyddoedd lluniodd Robert gynllun mwy. Rhoes waddol llawer cyfoethocach i’r tŷ a pherswadio abad Tiron i’w godi’n abaty, a gosodwyd ei abad cyntaf, Fulchard, yn fuan ar ôl 1120.[[cite:f25c-lloyd2-tiron]]",
        "## Mynachod Llandudoch",
        "Tyfodd yr abaty yn fam i dai eraill. Ei dai merch oedd Ynys Bŷr, Pill yn Sir Benfro a Glascarreg yn Wexford, dros y môr yn Iwerddon, a bu llawer o adeiladu yn yr abaty ei hun yn y blynyddoedd 1150 i 1157.[[cite:t3e-monasticwales-stdogmaels]]",
        "Codwyd ei eglwys gyntaf yn gynnar yn y ddeuddegfed ganrif, ei hailwampio yn y drydedd ganrif ar ddeg a’i newid eto yn gynnar yn y bedwaredd ganrif ar ddeg, ac yn gynnar yn yr unfed ganrif ar bymtheg cafodd y transept gogleddol gromen wyntyll. Mae’r muriau’n sefyll yn uchel o hyd yn y pen gorllewinol, ar hyd y mur gogleddol ac yn y transept gogleddol, a chasglwyd sawl carreg gerfiedig ymhlith yr adfeilion.[[cite:g06-cadw-lb-stdogabbey]]",
        "Yn 1534 y gymuned oedd yr abad, William Here, ac wyth mynach, a diddymwyd yr abaty ar 24 Chwefror 1537.[[cite:t3e-monasticwales-stdogmaels]] Erbyn hynny roedd mwy na phedair canrif wedi mynd heibio ers i Rys ap Tewdwr ennill ei fuddugoliaeth olaf ger aber Teifi, ac mae adfeilion yr abaty yn sefyll o hyd yn agos at y fan lle y gyrrodd ef ei elyn ar ffo.[[cite:d1s-coflein-stdog]]",
    ],
)

# ================================================================ Poitiers (existing cites only)
ADD["battle:poitiers"] = dict(
    en=[
        "## Rewards in Llŷn and Eifionydd",
        "Hywel was not the only man to be rewarded in north Wales for Poitiers. Edward the Black Prince granted Pwllheli and Nefyn to Nigel de Lohareyn for his valour in the battle, and by a charter dated at Caernarfon he made Pwllheli a free borough, free of toll in England and Wales, with a guild merchant, a market and two fairs.[[cite:t3a-lewis-pwllheli]]",
        "Nefyn too was made a free borough by the prince’s charter, with a guild merchant, two fairs and a market, and the liberties of Newborough in Môn.[[cite:t3a-lewis-nevin]] The same prince made Criccieth a free borough, with the constable of its castle as mayor.[[cite:g19-lewis-criccieth]]",
        "Hywel’s own home was Plas Hen at Llanystumdwy, by the river Dwy. When Samuel Lewis wrote in 1849, it was still known as the house of Sir Hywel y Fwyall, who went with the Black Prince to Poitiers.[[cite:f13b-lewis-llanyst]]",
        "## The Axe in the King’s Hall",
        "Long afterwards, Sir John Wynn of Gwydir wrote down what was still remembered of Hywel. He was knighted, Wynn says, on the field of Poitiers, and the prince ordered a mess of meat to be served every day before his battle-axe and given afterwards to the poor, and from this he was called Sir Howell y fwyall.[[cite:cr-wynn]]",
        "Eight yeomen were kept at the king’s charge to attend it. They had eightpence a day, were later called yeomen of the crown, and lasted until the beginning of Queen Elizabeth’s reign. Wynn heard from Robert Turbridge of Caerfallen near Ruthin, who had it from Serjeant Roberts of Hafod-y-bwch near Wrexham, once a yeoman of the crown himself, that by tradition in the king’s house their order began on that occasion.[[cite:cr-wynn]]",
        "As for the French king, Wynn wrote that the country people, going by the songs that say Hywel bridled him, would have it that he took the king prisoner, and he added that the foot captain is a brazen wall of the army, and may truly be said to win the field.[[cite:cr-wynn]] The Dictionary of Welsh Biography is sure that Hywel was at Poitiers and that his famous axe made a deep impression there.[[cite:g83-bywg-fwyall]]",
        "## The Poet of Criccieth",
        "Hywel’s fame owes much to the poets. Iolo Goch, of the lordship of Denbigh, was second only to Dafydd ap Gwilym in what he achieved, and he made the cywydd the measure for formal praise. In some sixty years of singing from the 1340s, he sang to Sir Hywel ap Gruffudd, constable of Criccieth, who had fought at Crécy and Poitiers.[[cite:g1a-pba-williams]]",
        "The same Iolo later sang to Owain Glyndŵr, and in one poem he named Owain the third Owain of prophecy, after Owain son of Urien and Owain Lawgoch.[[cite:g1a-pba-williams]] So the poet of Hywel’s court carried the memory of the age of Poitiers on into the age of Glyndŵr.",
        "## Owain Lawgoch’s First Battle",
        "Poitiers was also where the other Welsh soldier on that field began his fame. Froissart says that Owain came to France as a youth, and that King Philip kept him about him as one of the children of his chamber, with his nephews of Alençon, and so did King John after him.[[cite:lkb-owen-froissart]]",
        "Owain first bore arms at Poitiers. After the peace he went to fight in Lombardy, and when the war began again he came back to France, where he bore himself so well that he was greatly praised and well loved by the French king and all the lords; Froissart calls him a good and valiant man of arms.[[cite:lkb-owen-froissart]]",
        "So the battle of 1356 made the name of one Welsh soldier and was the first battle of the other. Hywel of the Axe came home to his castle on the rock at Criccieth, and Owain of the Red Hand went on to become the most famous Welsh captain in France.[[cite:g83-bywg-fwyall]][[cite:lkb-owen-froissart]]",
    ],
    cy=[
        "## Gwobrau yn Llŷn ac Eifionydd",
        "Nid Hywel oedd yr unig un i gael ei wobrwyo yng ngogledd Cymru am Poitiers. Rhoes Edward y Tywysog Du Bwllheli a Nefyn i Nigel de Lohareyn am ei wrhydri yn y frwydr, a thrwy siarter a ddyddiwyd yng Nghaernarfon gwnaeth Bwllheli yn fwrdeistref rydd, yn rhydd o doll yng Nghymru a Lloegr, gydag urdd marsiandwyr, marchnad a dwy ffair.[[cite:t3a-lewis-pwllheli]]",
        "Gwnaed Nefyn hefyd yn fwrdeistref rydd drwy siarter y tywysog, gydag urdd marsiandwyr, dwy ffair a marchnad, a breintiau Niwbwrch ym Môn.[[cite:t3a-lewis-nevin]] Gwnaeth yr un tywysog Gricieth yn fwrdeistref rydd, a chwnstabl ei chastell yn faer arni.[[cite:g19-lewis-criccieth]]",
        "Cartref Hywel ei hun oedd Plas Hen yn Llanystumdwy, ar lan afon Dwy. Pan ysgrifennodd Samuel Lewis yn 1849, adwaenid y lle o hyd fel tŷ Syr Hywel y Fwyall, a aeth gyda’r Tywysog Du i Poitiers.[[cite:f13b-lewis-llanyst]]",
        "## Y fwyell yn neuadd y brenin",
        "Ymhell wedyn, ysgrifennodd Syr John Wynn o Wydir yr hyn a gofid o hyd am Hywel. Cafodd ei urddo’n farchog, medd Wynn, ar faes Poitiers, a gorchmynnodd y tywysog fod saig o fwyd yn cael ei gosod bob dydd o flaen ei fwyell ryfel a’i rhoi wedyn i’r tlodion, ac o hynny y galwyd ef yn Syr Hywel y Fwyall.[[cite:cr-wynn]]",
        "Cedwid wyth iwmon ar draul y brenin i weini arni. Caent wyth geiniog y dydd, fe’u galwyd yn ddiweddarach yn iwmyn y goron, a pharhasant hyd ddechrau teyrnasiad y Frenhines Elisabeth. Clywodd Wynn gan Robert Turbridge o Gaerfallen ger Rhuthun, a’i cawsai gan y Rhingyll Roberts o Hafod-y-bwch ger Wrecsam, a fu’n iwmon y goron ei hun, mai ar yr achlysur hwnnw, yn ôl traddodiad tŷ’r brenin, y dechreuodd eu hurdd.[[cite:cr-wynn]]",
        "Am frenin Ffrainc, ysgrifennodd Wynn fod gwŷr y wlad, ar sail y caneuon sy’n dweud i Hywel ei ffrwyno, yn mynnu iddo gymryd y brenin yn garcharor, ac ychwanegodd mai mur pres y fyddin yw capten y gwŷr traed, ac y gellir dweud yn gywir mai ef sy’n ennill y maes.[[cite:cr-wynn]] Mae’r Bywgraffiadur yn sicr fod Hywel yn Poitiers a bod ei fwyell enwog wedi gwneud argraff ddofn yno.[[cite:g83-bywg-fwyall]]",
        "## Bardd Cricieth",
        "Mae clod Hywel yn ddyledus iawn i’r beirdd. Roedd Iolo Goch, o arglwyddiaeth Dinbych, yn ail yn unig i Ddafydd ap Gwilym yn ei gamp, a gwnaeth y cywydd yn fesur y canu mawl ffurfiol. Mewn rhyw drigain mlynedd o ganu o’r 1340au ymlaen, canodd i Syr Hywel ap Gruffudd, cwnstabl Cricieth, a fu’n ymladd yn Crécy a Poitiers.[[cite:g1a-pba-williams]]",
        "Canodd yr un Iolo yn ddiweddarach i Owain Glyndŵr, ac mewn un gerdd galwodd Owain yn drydydd Owain y darogan, ar ôl Owain ab Urien ac Owain Lawgoch.[[cite:g1a-pba-williams]] Felly cariodd bardd llys Hywel gof oes Poitiers ymlaen i oes Glyndŵr.",
        "## Brwydr gyntaf Owain Lawgoch",
        "Yn Poitiers hefyd y dechreuodd clod y milwr Cymreig arall ar y maes hwnnw. Dywed Froissart i Owain ddod i Ffrainc yn llanc, ac i’r Brenin Philip ei gadw yn ei ymyl fel un o blant ei siambr, gyda’i neiaint o Alençon, ac felly hefyd y Brenin Jean ar ei ôl.[[cite:lkb-owen-froissart]]",
        "Yn Poitiers y dygodd Owain arfau gyntaf. Ar ôl yr heddwch aeth i ymladd yn Lombardi, a phan ddechreuodd y rhyfel eto daeth yn ôl i Ffrainc, lle yr ymddygodd mor dda nes ei ganmol yn fawr a’i garu’n fawr gan frenin Ffrainc a’r holl arglwyddi; geilw Froissart ef yn ŵr arfau da a dewr.[[cite:lkb-owen-froissart]]",
        "Felly gwnaeth brwydr 1356 enw un milwr o Gymro a hi oedd brwydr gyntaf y llall. Daeth Hywel y Fwyall adref i’w gastell ar y graig yng Nghricieth, ac aeth Owain Lawgoch ymlaen i fod yn gapten Cymreig enwocaf Ffrainc.[[cite:g83-bywg-fwyall]][[cite:lkb-owen-froissart]]",
    ],
)

# ================================================================ Vyrnwy (existing cites only)
ADD["place:vyrnwy"] = dict(
    en=[
        "## Llanwddyn in 1849",
        "Before the engineers came, the valley had a long history of its own. When Samuel Lewis described the parish in 1849, it had 593 people and 19,400 acres, of which 13,600 were common or waste. The vale where the village stood was about five miles long and from half a mile to a mile wide, and it was often under water in winter.[[cite:f11b-lewis-llanwddyn]]",
        "The village lay by the Afon Wddyn, a tributary of the Vyrnwy, sheltered by mountains on both sides. There were slate quarries at Gallt Forgan near Rhiwargor and at Lluestwen, opened in 1830, though little was raised for want of roads, and fairs for cattle and horses were held in the village on 8 May and 2 October.[[cite:f11b-lewis-llanwddyn]]",
        "The church of St John the Baptist had once belonged to the Knights Hospitallers, and there were fine yew trees in its churchyard. In the parish there were three Calvinistic Methodist chapels and one Wesleyan, each with its own Sunday school.[[cite:f11b-lewis-llanwddyn]]",
        "## The Hermit Wddyn",
        "The parish took its name from Wddyn, or Gwyddyn, who is remembered as a hermit. His bed or grave, Gwely Wddyn, is a smooth mound on a hill a little south of the drowned village, across the river, and his cell is a hollow in the rock close by.[[cite:t3e-lbs-gwyddyn]]",
        "Llwybr Wddyn, his path, could still be traced over the mountain, the way he went to visit St Melangell at Pennant, five miles off. His causeway over the river, Sarn Wddyn, now lies under the lake.[[cite:t3e-lbs-gwyddyn]]",
        "The church was first dedicated to him, and later to St John the Baptist, when the manor and church passed early to the Knights Hospitallers. When Liverpool built the new church in 1888, about two miles from the old site, the first dedication was given back to it.[[cite:t3e-lbs-gwyddyn]]",
        "## On the Road to Bala",
        "The valley had a part in the great religious awakening of Wales too. Ann Griffiths of Dolwar Fach, the hymn writer, would stay on Saturday nights at Tŷ Uchaf in Llanwddyn on her way to communion at Bala, and on the road home her companions listened as she recited the sermons they had heard.[[cite:t3e-cardiff-ann-bala]]",
        "So the hills above the lake carried both the hermit’s path to Melangell and the road of the Methodists to Bala, long before the water came.[[cite:t3e-lbs-gwyddyn]][[cite:t3e-cardiff-ann-bala]]",
        "## The Old Ways Today",
        "Those old ways can still be walked. The Pererindod Melangell walk, Melangell’s Pilgrimage, runs 15 miles from Pont Llogel by Lake Vyrnwy to Llangynog, on ways trodden in centuries past by pilgrims, quarrymen and drovers.[[cite:g63-visitmidwales-pererindod]] Glyndŵr’s Way, the 135-mile National Trail named after Owain Glyndŵr, passes through Llanwddyn on its way from Knighton to Welshpool.[[cite:td2611c-way]]",
        "The memory of the old village is kept as well. When Liverpool was asked to apologise for drowning Tryweryn, the historian Owen Roberts of Aberystwyth University said that the city should apologise for Llanwddyn too, whose people had received much less in compensation. Its parish church, two chapels, three inns, ten farmhouses and thirty-seven houses had been lost under the water.[[cite:g17-bbc-llanwddyn]]",
        "Llanwddyn was the first of the valleys of Wales to be drowned for an English city, and the lake that covers it keeps the story of the village as well as the water.[[cite:g06-pcw-reservoirs]]",
    ],
    cy=[
        "## Llanwddyn yn 1849",
        "Cyn i’r peirianwyr ddod, roedd gan y cwm hanes hir ei hun. Pan ddisgrifiodd Samuel Lewis y plwyf yn 1849, roedd ynddo 593 o bobl a 19,400 erw, a 13,600 ohonynt yn dir comin neu ddiffaith. Roedd y dyffryn lle safai’r pentref tua phum milltir o hyd a rhwng hanner milltir a milltir o led, ac yn aml dan ddŵr yn y gaeaf.[[cite:f11b-lewis-llanwddyn]]",
        "Safai’r pentref ar lan Afon Wddyn, un o lednentydd Efyrnwy, dan gysgod mynyddoedd o boptu. Roedd chwareli llechi yng Ngallt Forgan ger Rhiwargor ac yn Lluest-wen, a agorwyd yn 1830, er mai ychydig a gloddid am nad oedd ffyrdd, a chynhelid ffeiriau gwartheg a cheffylau yn y pentref ar 8 Mai a 2 Hydref.[[cite:f11b-lewis-llanwddyn]]",
        "Bu eglwys Sant Ioan Fedyddiwr ar un adeg yn eiddo i Farchogion yr Ysbyty, ac roedd ywennod braf yn y fynwent. Yn y plwyf roedd tri chapel y Methodistiaid Calfinaidd ac un Wesleaidd, a’i Ysgol Sul ei hun gan bob un.[[cite:f11b-lewis-llanwddyn]]",
        "## Wddyn y meudwy",
        "Cafodd y plwyf ei enw oddi wrth Wddyn, neu Wyddyn, a gofir fel meudwy. Twmpath llyfn ar fryn ychydig i’r de o’r pentref a foddwyd, yr ochr draw i’r afon, yw ei wely neu ei fedd, Gwely Wddyn, a phant yn y graig gerllaw yw ei gell.[[cite:t3e-lbs-gwyddyn]]",
        "Gellid olrhain Llwybr Wddyn dros y mynydd o hyd, y ffordd a gerddai i ymweld â Santes Melangell ym Mhennant, bum milltir i ffwrdd. Mae ei sarn dros yr afon, Sarn Wddyn, bellach dan y llyn.[[cite:t3e-lbs-gwyddyn]]",
        "Cysegrwyd yr eglwys iddo ef ar y dechrau, ac yn ddiweddarach i Sant Ioan Fedyddiwr, pan aeth y faenor a’r eglwys yn gynnar i Farchogion yr Ysbyty. Pan gododd Lerpwl yr eglwys newydd yn 1888, tua dwy filltir o’r hen safle, rhoddwyd y gysegriad cyntaf yn ôl iddi.[[cite:t3e-lbs-gwyddyn]]",
        "## Ar y ffordd i’r Bala",
        "Bu gan y cwm ran yn y deffroad crefyddol mawr yng Nghymru hefyd. Arhosai Ann Griffiths o Ddolwar Fach, yr emynyddes, ar nos Sadwrn yn Nhŷ Uchaf, Llanwddyn, ar ei ffordd i’r cymun yn y Bala, ac ar y ffordd adref gwrandawai ei chymdeithion arni’n adrodd y pregethau a glywsent.[[cite:t3e-cardiff-ann-bala]]",
        "Felly cariai’r bryniau uwchben y llyn lwybr y meudwy at Felangell a ffordd y Methodistiaid i’r Bala, ymhell cyn i’r dŵr ddod.[[cite:t3e-lbs-gwyddyn]][[cite:t3e-cardiff-ann-bala]]",
        "## Yr hen ffyrdd heddiw",
        "Gellir cerdded yr hen ffyrdd hynny o hyd. Mae taith Pererindod Melangell yn rhedeg 15 milltir o Bont Llogel ger Llyn Efyrnwy i Langynog, ar hyd ffyrdd a droediwyd ers canrifoedd gan bererinion, chwarelwyr a phorthmyn.[[cite:g63-visitmidwales-pererindod]] Mae Llwybr Glyndŵr, y Llwybr Cenedlaethol 135 milltir a enwyd ar ôl Owain Glyndŵr, yn mynd drwy Lanwddyn ar ei ffordd o Drefyclo i’r Trallwng.[[cite:td2611c-way]]",
        "Cedwir cof yr hen bentref hefyd. Pan ofynnwyd i Lerpwl ymddiheuro am foddi Tryweryn, dywedodd yr hanesydd Owen Roberts o Brifysgol Aberystwyth y dylai’r ddinas ymddiheuro am Lanwddyn hefyd, a’i phobl wedi cael llawer llai o iawndal. Collwyd ei heglwys blwyf, dau gapel, tair tafarn, deg ffermdy a thri deg saith o dai dan y dŵr.[[cite:g17-bbc-llanwddyn]]",
        "Llanwddyn oedd y cyntaf o gymoedd Cymru i’w foddi i ddinas yn Lloegr, ac mae’r llyn sy’n ei orchuddio yn cadw hanes y pentref yn ogystal â’r dŵr.[[cite:g06-pcw-reservoirs]]",
    ],
)

# ================================================================ The council of the Silures (existing cites only)
ADD["event:The council of the Silures"] = dict(
    en=[
        "## From the Hillfort to the Market",
        "The council that honoured Paulinus met in a town the Silures had not always lived in. A mile north of Caerwent stands the hillfort of Llanmelin, and it may well have been the home of the people who moved down to the new town. Excavation shows they lived in round houses of timber and mud, kept cattle, sheep and pigs, used pottery, smelted copper and carved red-deer antler.[[cite:g43-cadw-llanmelin]]",
        "The hillfort seems to have been left about AD 75, and Caerwent was founded about AD 75 to 80 as the market town of the Silures.[[cite:g43-cadw-llanmelin]] Its name, Venta Silurum, the Market of the Silures, shows that it was the centre of the people themselves; it was the capital of their civitas and the seat of local government for much of south Wales.[[cite:g43-guest-caerwent]]",
        "Sir John Edward Lloyd noticed that its ruins show no garrison, but a place of peaceful living where comfort was not unknown, only some ten miles from the legion at Caerleon.[[cite:g43-lloyd-caerwent]] It was one of only two Roman towns known in Wales, with Carmarthen, Moridunum, in the west.[[cite:rr-mw-twotowns]]",
        "## The Hall of the Council",
        "At the heart of the town stood the forum and basilica, where the business of governing, judging, trading and worship was done. It was planned and built about AD 115 to 120, and the council chamber of the Silures has been found inside the basilica.[[cite:t3c-britannia-caerwent]][[cite:g43-guest-caerwent]]",
        "So when the councillors decided to honour Paulinus, about a hundred years after the town began, they were meeting in a hall that was already old. The great building stood for some 230 years, and about AD 350 the community of the Silures rebuilt it to suit their needs. Nearby, about AD 330, the last shops and workshops were pulled down and a temple in a sacred precinct was built in their place, and it was used all through the fourth century.[[cite:t3c-britannia-caerwent]]",
        "The forum and basilica were dug by the National Museum of Wales in nine seasons between 1987 and 1995.[[cite:g43-guest-caerwent]]",
        "## The Gods of Venta",
        "The stone of Paulinus is not the only one from Caerwent to speak in the words of its people. Another statue base, which still shows the feet of the god Mars and of a bird, probably a goose, was given on 23 August AD 152 by Marcus Nonius Romanus, to the god Mars Lenus or Ocelus Vellaunus and to the Divinity of the Emperor; it is now in Newport Museum.[[cite:g40-rib-309-310]]",
        "A small altar was set up to Mars Ocelus by Aelius Augustinus, an optio, who willingly fulfilled his vow, and it stands today in the porch of Caerwent church, not far from the stone of the council.[[cite:g40-rib-309-310]]",
        "## Caerwent and Gwent",
        "The council of the Silures did not leave the land without a name. Lloyd shows that the region between the Usk and the Wye came to be called Gwent from the ancient tribal centre of Venta, Caerwent, and about AD 630 it was held by Meurig ap Tewdrig.[[cite:g37-lloyd-gwent]]",
        "Caerwent stayed a place of learning and worship too. Caradog, king of all Gwent, gave Saint Tathan land there for a school and a monastery, and Cadog son of King Gwynllyw was his pupil.[[cite:ps-tathan]] Some 150 Christian graves, laid east to west, have been found by the East Gate and near the church, dating from the 300s to the 800s.[[cite:dv-caerwent-graves]]",
        "So the people who governed themselves by decree of their own council in AD 220 handed on their town and their name to the kingdom of Gwent, and the stone they raised still stands in Caerwent church.[[cite:g37-lloyd-gwent]][[cite:ro-rib311]]",
    ],
    cy=[
        "## O’r fryngaer i’r farchnad",
        "Cyfarfu’r cyngor a anrhydeddodd Paulinus mewn tref na fu’r Silwriaid yn byw ynddi erioed. Filltir i’r gogledd o Gaer-went saif bryngaer Llanmelin, ac efallai mai hi oedd cartref y bobl a symudodd i lawr i’r dref newydd. Dengys cloddio eu bod yn byw mewn tai crwn o bren a llaid, yn cadw gwartheg, defaid a moch, yn defnyddio crochenwaith, yn toddi copr ac yn cerfio cyrn ceirw coch.[[cite:g43-cadw-llanmelin]]",
        "Mae’n debyg i’r fryngaer gael ei gadael tua 75 OC, a sefydlwyd Caer-went tua 75 i 80 OC yn dref farchnad y Silwriaid.[[cite:g43-cadw-llanmelin]] Mae ei henw, Venta Silurum, Marchnad y Silwriaid, yn dangos mai hi oedd canolfan y bobl eu hunain; hi oedd prifddinas eu civitas a sedd llywodraeth leol llawer o dde Cymru.[[cite:g43-guest-caerwent]]",
        "Sylwodd Syr John Edward Lloyd nad yw ei hadfeilion yn dangos garsiwn, ond lle i fyw’n heddychlon lle nad oedd moethusrwydd yn anhysbys, a hynny ddim ond rhyw ddeng milltir o’r lleng yng Nghaerllion.[[cite:g43-lloyd-caerwent]] Roedd yn un o ddwy dref Rufeinig yn unig sy’n hysbys yng Nghymru, gyda Chaerfyrddin, Moridunum, yn y gorllewin.[[cite:rr-mw-twotowns]]",
        "## Neuadd y cyngor",
        "Yng nghanol y dref safai’r fforwm a’r basilica, lle y gwneid gwaith llywodraethu, barnu, masnachu ac addoli. Fe’i cynlluniwyd a’i godi tua 115 i 120 OC, a chafwyd hyd i siambr cyngor y Silwriaid y tu mewn i’r basilica.[[cite:t3c-britannia-caerwent]][[cite:g43-guest-caerwent]]",
        "Felly pan benderfynodd y cynghorwyr anrhydeddu Paulinus, tua chan mlynedd ar ôl i’r dref ddechrau, roeddynt yn cyfarfod mewn neuadd a oedd eisoes yn hen. Safodd yr adeilad mawr am ryw 230 o flynyddoedd, a thua 350 OC ailgododd cymuned y Silwriaid ef at eu hanghenion. Gerllaw, tua 330 OC, tynnwyd y siopau a’r gweithdai olaf i lawr a chodwyd teml mewn cysegr yn eu lle, a bu’n cael ei defnyddio drwy’r bedwaredd ganrif.[[cite:t3c-britannia-caerwent]]",
        "Cloddiwyd y fforwm a’r basilica gan Amgueddfa Genedlaethol Cymru mewn naw tymor rhwng 1987 a 1995.[[cite:g43-guest-caerwent]]",
        "## Duwiau Venta",
        "Nid carreg Paulinus yw’r unig un o Gaer-went sy’n siarad yng ngeiriau ei phobl. Rhoddwyd sylfaen cerflun arall, sy’n dangos o hyd draed y duw Mawrth ac aderyn, gŵydd yn ôl pob tebyg, ar 23 Awst 152 OC gan Marcus Nonius Romanus, i’r duw Mars Lenus neu Ocelus Vellaunus ac i Dduwdod yr Ymerawdwr; mae bellach yn Amgueddfa Casnewydd.[[cite:g40-rib-309-310]]",
        "Codwyd allor fach i Mars Ocelus gan Aelius Augustinus, optio, a gyflawnodd ei adduned o’i fodd, ac mae’n sefyll heddiw ym mhorth eglwys Caer-went, heb fod ymhell o garreg y cyngor.[[cite:g40-rib-309-310]]",
        "## Caer-went a Gwent",
        "Ni adawodd cyngor y Silwriaid y wlad heb enw. Dengys Lloyd i’r wlad rhwng Wysg a Gwy gael ei galw’n Went ar ôl hen ganolfan y llwyth yn Venta, Caer-went, a thua 630 OC Meurig ap Tewdrig a’i daliai.[[cite:g37-lloyd-gwent]]",
        "Arhosodd Caer-went yn lle dysg ac addoliad hefyd. Rhoes Caradog, brenin Gwent gyfan, dir yno i Sant Tathan ar gyfer ysgol a mynachlog, a Chadog fab y Brenin Gwynllyw oedd ei ddisgybl.[[cite:ps-tathan]] Cafwyd hyd i ryw 150 o feddau Cristnogol, wedi eu gosod o’r dwyrain i’r gorllewin, ger y Porth Dwyreiniol ac yn ymyl yr eglwys, yn dyddio o’r 300au hyd yr 800au.[[cite:dv-caerwent-graves]]",
        "Felly trosglwyddodd y bobl a lywodraethai eu hunain drwy ddyfarniad eu cyngor eu hunain yn 220 OC eu tref a’u henw i deyrnas Gwent, ac mae’r garreg a godasant yn sefyll o hyd yn eglwys Caer-went.[[cite:g37-lloyd-gwent]][[cite:ro-rib311]]",
    ],
)

# ================================================================ The first iron (existing cites only)
ADD["event:The first iron"] = dict(
    en=[
        "## Twenty-One Treasures",
        "The workmen who deepened the lake brought up twenty-one things of bronze and iron in all.[[cite:g31-cvm-llynfawr]] Besides the sword, the spearhead and the sickle, there were chisels, socketed axes, a razor and the fittings of horse harness, all of the very beginning of the Iron Age, about 750 to 600 BC.[[cite:g31-nmw-llynfawr]]",
        "The museum counts the sickle and the sword among the earliest iron objects made in Britain.[[cite:g31-nmw-llynfawr]] Archaeologists place the sword in the stage of the early Iron Age known across Europe as Hallstatt C.[[cite:fb-llynfawr-sword]] Some of the things in the hoard had come from other parts of Britain and from the Continent, so the people of the Rhigos were part of a world that reached far over the sea.[[cite:g31-nmw-llynfawr]]",
        "Each piece tells something of the people who laid it there. The harness speaks of horses and of those rich enough to keep them, the axes and chisels of woodwork and building, the sickle of the harvest, and the razor of the care people took over how they looked.[[cite:g31-nmw-llynfawr]]",
        "## The Cauldrons of the Lake",
        "The greatest things in the hoard were the two bronze cauldrons. One was found in 1913, in the peat at the bottom of the drained lake, by workmen who were clearing it away.[[cite:g31-nmw-llynfawr]] The second, with the iron sword, was the subject of its own report in the journal of the Society of Antiquaries of London.[[cite:fb-fox-llynfawr]]",
        "A cauldron like this was made of sheets of bronze hammered thin and riveted together. It could hold about 50 litres of stew, enough to feed more than a hundred people, and it was used for special feasts.[[cite:g31-nmw-llynfawr-cauldron]]",
        "So the people who gave these things to the lake gave not only weapons and tools but the vessels of their feasting, the great pots around which a whole community would gather. That they were given whole, and not broken, is one reason the museum takes them for offerings.[[cite:g31-nmw-llynfawr-cauldron]][[cite:g31-nmw-llynfawr]]",
        "## From Llyn Fawr to Llyn Cerrig Bach",
        "The custom of giving treasures to the water went on all through the Iron Age that Llyn Fawr began. In Môn, during the Second World War, workmen building the RAF airfield at Valley dug peat from the edge of a former lake and found more than a hundred and fifty objects of bronze and iron, the hoard of Llyn Cerrig Bach.[[cite:g25-museum-cerrigbach]]",
        "Among them were seven swords, six spearheads, part of a shield, a bronze trumpet, two gang chains, wagon tyres, horse gear, smiths’ tools and parts of two cauldrons. They are taken to be offerings to the gods, made at a holy place in many small gifts between about 300 BC and AD 100.[[cite:g25-museum-cerrigbach]]",
        "By then iron was everywhere. In south Pembrokeshire in 2019 a whole two-wheeled chariot was found buried with its harness fittings, an iron sword and spears, the first known chariot burial from Wales and southern Britain, of the second half of the first century AD.[[cite:g72-mw-chariot]]",
        "The iron that the smiths of the Rhigos first hammered into the shape of a bronze sword had become, in seven hundred years, the metal of the swords and chariots of the peoples of Wales. That long story begins with the hoard of Llyn Fawr, which gave its name to the start of the Iron Age in Britain.[[cite:g31-cvm-llynfawr]]",
    ],
    cy=[
        "## Un ar hugain o drysorau",
        "Cododd y gweithwyr a ddyfnhaodd y llyn un ar hugain o bethau o efydd a haearn i gyd.[[cite:g31-cvm-llynfawr]] Heblaw’r cleddyf, pen y waywffon a’r cryman, roedd cynion, bwyeill soced, rasel a darnau o harnais ceffyl, i gyd o ddechrau cyntaf Oes yr Haearn, tua 750 i 600 CC.[[cite:g31-nmw-llynfawr]]",
        "Mae’r amgueddfa’n cyfrif y cryman a’r cleddyf ymhlith y pethau haearn cynharaf a wnaed ym Mhrydain.[[cite:g31-nmw-llynfawr]] Mae archaeolegwyr yn gosod y cleddyf yn y cyfnod o Oes yr Haearn gynnar a adwaenir ledled Ewrop fel Hallstatt C.[[cite:fb-llynfawr-sword]] Roedd rhai o bethau’r celc wedi dod o rannau eraill o Brydain ac o’r Cyfandir, felly roedd pobl y Rhigos yn rhan o fyd a ymestynnai ymhell dros y môr.[[cite:g31-nmw-llynfawr]]",
        "Mae pob darn yn dweud rhywbeth am y bobl a’i gosododd yno. Mae’r harnais yn sôn am geffylau ac am rai digon cyfoethog i’w cadw, y bwyeill a’r cynion am waith coed ac adeiladu, y cryman am y cynhaeaf, a’r rasel am y gofal a gymerai pobl o’u golwg.[[cite:g31-nmw-llynfawr]]",
        "## Crochanau’r llyn",
        "Y pethau mwyaf yn y celc oedd y ddau grochan efydd. Cafwyd hyd i un yn 1913, yn y mawn ar waelod y llyn a ddraeniwyd, gan weithwyr a oedd yn ei glirio.[[cite:g31-nmw-llynfawr]] Bu’r ail, gyda’r cleddyf haearn, yn destun adroddiad ei hun yng nghylchgrawn Cymdeithas Hynafiaethwyr Llundain.[[cite:fb-fox-llynfawr]]",
        "Gwnaed crochan fel hwn o ddalennau efydd wedi eu morthwylio’n denau a’u rhybedu ynghyd. Gallai ddal tua 50 litr o gawl, digon i fwydo mwy na chant o bobl, ac fe’i defnyddid ar gyfer gwleddoedd arbennig.[[cite:g31-nmw-llynfawr-cauldron]]",
        "Felly rhoes y bobl a roddodd y pethau hyn i’r llyn nid yn unig arfau ac offer ond llestri eu gwledda, y potiau mawr y casglai cymuned gyfan o’u cwmpas. Mae’r ffaith iddynt gael eu rhoi’n gyfan, heb eu torri, yn un rheswm pam y mae’r amgueddfa’n eu hystyried yn offrymau.[[cite:g31-nmw-llynfawr-cauldron]][[cite:g31-nmw-llynfawr]]",
        "## O Lyn Fawr i Lyn Cerrig Bach",
        "Parhaodd yr arfer o roi trysorau i’r dŵr drwy gydol Oes yr Haearn a ddechreuodd gyda Llyn Fawr. Ym Môn, yn ystod yr Ail Ryfel Byd, cloddiodd gweithwyr a oedd yn codi maes awyr yr RAF yn y Fali fawn o ymyl hen lyn a chael mwy na chant a hanner o bethau o efydd a haearn, celc Llyn Cerrig Bach.[[cite:g25-museum-cerrigbach]]",
        "Yn eu plith roedd saith cleddyf, chwe phen gwaywffon, rhan o darian, utgorn efydd, dwy gadwyn gaethion, teiars wagenni, offer ceffyl, offer gof a darnau o ddau grochan. Fe’u hystyrir yn offrymau i’r duwiau, a roddwyd mewn man sanctaidd mewn llawer o roddion bach rhwng tua 300 CC a 100 OC.[[cite:g25-museum-cerrigbach]]",
        "Erbyn hynny roedd haearn ym mhobman. Yn ne Sir Benfro yn 2019 cafwyd hyd i gerbyd rhyfel cyfan â dwy olwyn wedi ei gladdu gyda darnau o’i harnais, cleddyf haearn a gwaywffyn, y gladdedigaeth cerbyd gyntaf y gwyddys amdani yng Nghymru a de Prydain, o ail hanner y ganrif gyntaf OC.[[cite:g72-mw-chariot]]",
        "Roedd yr haearn a forthwyliodd gofaint y Rhigos gyntaf ar lun cleddyf efydd wedi dod, ymhen saith can mlynedd, yn fetel cleddyfau a cherbydau rhyfel pobloedd Cymru. Mae’r stori hir honno’n dechrau gyda chelc Llyn Fawr, a roes ei enw i ddechrau Oes yr Haearn ym Mhrydain.[[cite:g31-cvm-llynfawr]]",
    ],
)

# ================================================================ sources: Coity
_BRAD = ("A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence (1901)",
         "A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence (1901)")
_BRADURL = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
_c("f25c-brad-turb", ("Bradley", "Bradley"), "Owen Glyndwr and the Last Struggle for Welsh Independence, introductory sketch, pp. 36–38", _BRAD,
   ("Bradley tells, from the old chronicles, how Paine Turberville, one of Fitzhamon’s twelve knights, forgotten in the "
    "sharing of land, was told ‘Here are arms and here are men, go get it where you can’; he went to Coity, still unconquered, "
    "and summoned Morgan, the Welsh lord, who came out leading his daughter, sword in hand, and offered to yield the castle if "
    "Turberville married her, or else let the two of them, not their men, decide it; Turberville gave him his sword by the "
    "blade, embraced the daughter, married her in church and so came to the lordship, and on his father-in-law’s advice kept "
    "two thousand of the best Welsh soldiers; he then refused tribute to Fitzhamon and recognised Caradog, son of the "
    "dispossessed Iestyn, as his chief, and was too strong to be forced.",
    "Mae Bradley yn adrodd, o’r hen groniclau, sut y dywedwyd wrth Paine Turberville, un o ddeuddeg marchog Fitzhamon a "
    "anghofiwyd wrth rannu’r tir, ‘Dyma arfau a dyma wŷr, dos i’w ennill lle y gelli’; aeth i Goety, a oedd heb ei goncro, a "
    "galw ar Forgan, yr arglwydd Cymreig, a ddaeth allan yn arwain ei ferch, cleddyf yn ei law, a chynnig ildio’r castell os "
    "priodai Turberville hi, neu fel arall i’r ddau ohonynt, nid eu gwŷr, benderfynu; rhoes Turberville ei gleddyf iddo gerfydd "
    "y llafn, cofleidio’r ferch, ei phriodi yn yr eglwys a dod felly i’r arglwyddiaeth, ac ar gyngor ei dad-yng-nghyfraith "
    "cadwodd ddwy fil o’r milwyr Cymreig gorau; gwrthododd wedyn dalu teyrnged i Fitzhamon a chydnabod Caradog, mab Iestyn a "
    "ddifeddiannwyd, yn bennaeth arno, ac roedd yn rhy gryf i’w orfodi."),
   _BRADURL)
_c("f25c-brad-rolls", ("Bradley", "Bradley"), "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter VII, pp. 230–231", _BRAD,
   ("The Issue Rolls of these years show a constant drain on the exchequer for provisions, money and the sinews of war for the "
    "beleaguered Welsh castles: a contract with Bristol merchants for sixty-six pipes of honey, twelve casks of wine, four "
    "casks of sour wine, fifty casks of wheat flour and eighty quarters of salt, to be carried by sea to the king’s castles of "
    "Caernarfon, Harlech, Llanbadarn and Cardigan, and payments to ‘Lords, archers and men-at-arms to go to the rescue of "
    "Coity castle in Wales’.",
    "Dengys Rholiau’r Taliadau yn y blynyddoedd hyn draul gyson ar y trysorlys am fwyd, arian ac adnoddau rhyfel i’r cestyll "
    "dan warchae yng Nghymru: cytundeb â marsiandwyr o Fryste am chwe deg chwech pib o fêl, deuddeg casgen o win, pedair casgen "
    "o win sur, hanner cant casgen o flawd gwenith ac wyth deg chwarter o halen, i’w cario ar y môr i gestyll y brenin yng "
    "Nghaernarfon, Harlech, Llanbadarn ac Aberteifi, a thaliadau i ‘arglwyddi, saethwyr a gwŷr arfog i fynd i achub castell "
    "Coety yng Nghymru’."),
   _BRADURL)

ADD["battle:coity1405"] = dict(
    en=[
        "## How the Turbervilles Came to Coity",
        "The story of Owain at Coity looks back to the story of how the Turbervilles came there in the first place, and A. G. Bradley, the historian of Glyndŵr, tells it from the old chronicles. Payn Turberville, one of the twelve knights of Robert Fitzhamon, was forgotten when the lands of Glamorgan were shared out, and when he asked his chief for his reward he was told: ‘Here are arms and here are men, go get it where you can.’[[cite:f25c-brad-turb]]",
        "So he went to Coity, which was still in Welsh hands, and called on Morgan, its Welsh lord, to give it up. Morgan came out leading his daughter, his sword in his right hand, and told Turberville that if he would marry her, and so come into the castle like an honest man, he would yield it to him; but if not, let no blood of their men be lost, and let his own arm and Turberville’s decide who should call the castle his own.[[cite:f25c-brad-turb]]",
        "Turberville drew his sword, took it by the blade in his left hand and gave it to Morgan, and with his right hand he embraced the daughter. He married her in church and so came to the lordship by true right, and on the advice of his father-in-law he kept under his command two thousand of the best of the Welsh soldiers.[[cite:f25c-brad-turb]] Bradley adds that Turberville then refused to pay tribute to Fitzhamon, and took as his chief Caradog, the son of the dispossessed Iestyn.[[cite:f25c-brad-turb]]",
        "## The Castle of Stone",
        "The castle that Owain’s men besieged three centuries later had grown far stronger. Coity was founded in the early twelfth century and granted to the Turbervilles, and its timber defences were largely replaced in stone by the end of that century.[[cite:t5-coflein-coity]] With Ogmore and Newcastle it was one of three fortresses built to guard the Vale of Glamorgan against the Welsh-held hills to the west.[[cite:f13c-cadw-ogmore]]",
        "The Turbervilles were great men in Glamorgan. In 1315 Payn de Turberville of Coity was made keeper of the lordship, and the next year Llywelyn Bren, great-grandson of Ifor Bach, raised the hill country of Glamorgan and laid siege to Caerphilly.[[cite:f7c-dwb-llbren]]",
        "## Honey, Wine and Salt",
        "By the time of Owain’s rising, the castles that held out against him had to be fed from England. The Issue Rolls of King Henry show what Bradley called a constant drain on the exchequer for provisions and money for the beleaguered Welsh castles.[[cite:f25c-brad-rolls]]",
        "One contract with merchants of Bristol was for sixty-six pipes of honey, twelve casks of wine, four casks of sour wine, fifty casks of wheat flour and eighty quarters of salt, to be carried by sea to the king’s castles of Caernarfon, Harlech, Llanbadarn and Cardigan. Beside it are payments to lords, longbowmen and men-at-arms sent to the rescue of Coity castle in Wales.[[cite:f25c-brad-rolls]]",
        "## The Marks of the Siege",
        "The siege left its mark in stone. After the damage done in the rising of 1404 and 1405, a new west gate and gatehouse were built at Coity.[[cite:t5-coflein-coity]] Coity Castle is now in the care of Cadw, and in 2020 a three-year programme of conservation using traditional methods began there.[[cite:t5-cadw-coity]]",
        "So the walls that the Turbervilles raised after Morgan’s bargain, and that Owain’s men of Glamorgan held under siege for more than a year, still stand near Bridgend, and the new gate built after the war is a witness to how hard they pressed it.[[cite:t5-coflein-coity]][[cite:b3h-brad-coity]]",
    ],
    cy=[
        "## Sut y daeth y Turbervilles i Goety",
        "Mae stori Owain yng Nghoety yn edrych yn ôl at stori sut y daeth y Turbervilles yno yn y lle cyntaf, ac mae A. G. Bradley, hanesydd Glyndŵr, yn ei hadrodd o’r hen groniclau. Anghofiwyd Payn Turberville, un o ddeuddeg marchog Robert Fitzhamon, pan rannwyd tiroedd Morgannwg, a phan ofynnodd i’w bennaeth am ei wobr dywedwyd wrtho: ‘Dyma arfau a dyma wŷr, dos i’w ennill lle y gelli.’[[cite:f25c-brad-turb]]",
        "Felly aeth i Goety, a oedd yn dal yn nwylo’r Cymry, a galw ar Forgan, ei arglwydd Cymreig, i’w ildio. Daeth Morgan allan yn arwain ei ferch, a’i gleddyf yn ei law dde, a dweud wrth Turberville y rhoddai’r castell iddo pe bai’n ei phriodi, a dod felly i’r castell fel dyn gonest; ond os na wnâi, na chollid dim o waed eu gwŷr, a bydded i’w fraich ei hun a braich Turberville benderfynu pwy a gâi alw’r castell yn eiddo iddo.[[cite:f25c-brad-turb]]",
        "Tynnodd Turberville ei gleddyf, ei gymryd gerfydd y llafn yn ei law chwith a’i roi i Forgan, ac â’i law dde cofleidiodd y ferch. Priododd hi yn yr eglwys a dod felly i’r arglwyddiaeth trwy wir hawl, ac ar gyngor ei dad-yng-nghyfraith cadwodd dan ei awdurdod ddwy fil o’r milwyr Cymreig gorau.[[cite:f25c-brad-turb]] Ychwanega Bradley i Turberville wedyn wrthod talu teyrnged i Fitzhamon, a chymryd yn bennaeth arno Garadog, mab Iestyn a ddifeddiannwyd.[[cite:f25c-brad-turb]]",
        "## Y castell carreg",
        "Roedd y castell y bu gwŷr Owain yn gwarchae arno dair canrif yn ddiweddarach wedi tyfu’n llawer cryfach. Sefydlwyd Coety yn gynnar yn y ddeuddegfed ganrif a’i roi i’r Turbervilles, a chyn diwedd y ganrif honno roedd ei amddiffynfeydd pren wedi eu disodli gan garreg gan mwyaf.[[cite:t5-coflein-coity]] Gydag Ogwr a’r Castellnewydd roedd yn un o dair caer a godwyd i warchod Bro Morgannwg rhag y bryniau yn y gorllewin a oedd yn nwylo’r Cymry.[[cite:f13c-cadw-ogmore]]",
        "Roedd y Turbervilles yn wŷr mawr ym Morgannwg. Yn 1315 gwnaed Payn de Turberville o Goety yn geidwad yr arglwyddiaeth, a’r flwyddyn wedyn cododd Llywelyn Bren, gor-ŵyr Ifor Bach, fröydd mynyddig Morgannwg a gwarchae ar Gaerffili.[[cite:f7c-dwb-llbren]]",
        "## Mêl, gwin a halen",
        "Erbyn gwrthryfel Owain, roedd yn rhaid bwydo o Loegr y cestyll a ddaliai allan yn ei erbyn. Dengys Rholiau Taliadau’r Brenin Harri yr hyn a alwodd Bradley yn draul gyson ar y trysorlys am fwyd ac arian i’r cestyll dan warchae yng Nghymru.[[cite:f25c-brad-rolls]]",
        "Roedd un cytundeb â marsiandwyr o Fryste am chwe deg chwech pib o fêl, deuddeg casgen o win, pedair casgen o win sur, hanner cant casgen o flawd gwenith ac wyth deg chwarter o halen, i’w cario ar y môr i gestyll y brenin yng Nghaernarfon, Harlech, Llanbadarn ac Aberteifi. Wrth ei ochr ceir taliadau i arglwyddi, gwŷr bwa a gwŷr arfog a anfonwyd i achub castell Coety yng Nghymru.[[cite:f25c-brad-rolls]]",
        "## Olion y gwarchae",
        "Gadawodd y gwarchae ei ôl ar y garreg. Ar ôl y difrod a wnaed yng ngwrthryfel 1404 a 1405, codwyd porth gorllewinol a phorthdy newydd yng Nghoety.[[cite:t5-coflein-coity]] Mae Castell Coety bellach yng ngofal Cadw, ac yn 2020 dechreuodd rhaglen dair blynedd o gadwraeth yno gan ddefnyddio dulliau traddodiadol.[[cite:t5-cadw-coity]]",
        "Felly mae’r muriau a gododd y Turbervilles ar ôl bargen Morgan, ac a ddaliodd gwŷr Owain o Forgannwg dan warchae am fwy na blwyddyn, yn sefyll o hyd ger Pen-y-bont ar Ogwr, ac mae’r porth newydd a godwyd ar ôl y rhyfel yn dyst i ba mor galed y gwasgent arno.[[cite:t5-coflein-coity]][[cite:b3h-brad-coity]]",
    ],
)

# ================================================================ sources: Shrewsbury 1403
_c("f25c-brad-south1403", ("Bradley", "Bradley"), "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter VI, ‘The Battle of Shrewsbury, 1403’, pp. 190–192", _BRAD,
   ("While the castles of Harlech, Criccieth, Conwy, Caernarfon and Rhuddlan were hard pressed, Owain moved south; Jankyn "
    "Hanard, constable of Dinefwr, wrote to his brother at Brecon that Glyndŵr dominated the whole country round with 8,240 "
    "spears, with Rhys Gethin, Henry Don, Rhys Ddu and Rhys ap Gruffudd ap Llywelyn, and Jenkin ap Llywelyn, William Gwyn, "
    "Thomas ap David and many other gentlemen with him in person; he told of the taking of Carmarthen, town and castles; a "
    "second letter early in July said Owain was still deciding whether to burn Carmarthen, and that he and most of his army "
    "had moved on to Kidwelly; on 9 July Owain halted at St Clears and opened talks with Thomas Carew, and later made his "
    "headquarters at Carmarthen for several days.",
    "Tra oedd cestyll Harlech, Cricieth, Conwy, Caernarfon a Rhuddlan dan bwysau mawr, symudodd Owain tua’r de; ysgrifennodd "
    "Jankyn Hanard, cwnstabl Dinefwr, at ei frawd yn Aberhonddu fod Glyndŵr yn rheoli’r holl wlad o gwmpas gydag 8,240 o "
    "waywffyn, a Rhys Gethin, Henry Don, Rhys Ddu a Rhys ap Gruffudd ap Llywelyn, a Jenkin ap Llywelyn, William Gwyn, Thomas ap "
    "Dafydd a llawer o fonheddwyr eraill gydag ef yn bersonol; soniodd am gipio Caerfyrddin, y dref a’r cestyll; dywedai ail "
    "lythyr yn gynnar ym mis Gorffennaf fod Owain yn dal i benderfynu a losgai Gaerfyrddin, a’i fod ef a’r rhan fwyaf o’i fyddin "
    "wedi symud ymlaen i Gydweli; ar 9 Gorffennaf arhosodd Owain yn Sanclêr ac agor trafodaeth â Thomas Carew, ac wedyn gwnaeth "
    "ei bencadlys yng Nghaerfyrddin am rai dyddiau."),
   _BRADURL)
_c("f25c-brad-allies1403", ("Bradley", "Bradley"), "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter VI, pp. 201–203", _BRAD,
   ("Some intention like the later Tripartite Indenture already existed among the allies; the young Earl of March was the real "
    "candidate for the throne, and Edmund Mortimer had the sympathy of the Welsh because his property lay in their country and "
    "he had the blood of Llywelyn ab Iorwerth; Glyndŵr was in the secret, but plans had miscarried or messengers gone astray: "
    "on 12 July Owain was negotiating with Carew and for the next few days was before the castle of Dinefwr, with no thought "
    "of leaving south Wales, within four or five days of the battle and nearly a hundred miles off, though poets later "
    "pictured him watching from a distant oak tree; the king heard of the rising at Lichfield and in five days, on Friday "
    "20 July, entered Shrewsbury with the Prince; Hotspur’s father was kept in Northumberland by illness, but his uncle the "
    "Earl of Worcester had left the Prince’s side to join him, and the Scottish Earl Douglas, his prisoner at Homildon, was now "
    "his ally.",
    "Roedd rhyw fwriad tebyg i’r Cytundeb Tridarn diweddarach eisoes ymhlith y cynghreiriaid; Iarll ifanc y Mars oedd yr "
    "ymgeisydd go iawn i’r orsedd, ac roedd gan Edmund Mortimer gydymdeimlad y Cymry am fod ei diroedd yn eu gwlad a bod "
    "gwaed Llywelyn ab Iorwerth ynddo; roedd Glyndŵr yn rhan o’r gyfrinach, ond aeth y cynlluniau o chwith neu aeth "
    "negeswyr ar goll: ar 12 Gorffennaf roedd Owain yn trafod â Carew ac am y dyddiau nesaf roedd o flaen castell Dinefwr, heb "
    "feddwl am adael de Cymru, o fewn pedwar neu bum diwrnod i’r frwydr a bron gan milltir i ffwrdd, er i feirdd yn ddiweddarach "
    "ei ddarlunio’n gwylio o bren derw pell; clywodd y brenin am y gwrthryfel yn Lichfield ac ymhen pum diwrnod, ddydd Gwener "
    "20 Gorffennaf, daeth i’r Amwythig gyda’r Tywysog; cadwyd tad Hotspur yn Northumberland gan salwch, ond roedd ei ewythr, "
    "Iarll Caerwrangon, wedi gadael ochr y Tywysog i ymuno ag ef, ac roedd Iarll Douglas o’r Alban, ei garcharor yn Homildon, "
    "bellach yn gynghreiriad iddo."),
   _BRADURL)

ADD["battle:shrewsbury1403"] = dict(
    en=[
        "## Owain in the South",
        "The army of Cymry that Hotspur hoped for never reached the field, and the reason lies far to the south and west. That summer, while the king’s castles of Harlech, Criccieth, Conwy, Caernarfon and Rhuddlan were hard pressed, Owain had moved south into the valley of the Tywi.[[cite:f25c-brad-south1403]]",
        "Jankyn Hanard, the constable of Dinefwr Castle, wrote to his brother at Brecon that Glyndŵr ruled the whole country round with 8,240 spears behind him. With him were Rhys Gethin, the victor of Bryn Glas, Henry Don, Rhys Ddu and Rhys ap Gruffudd ap Llywelyn, and Jenkin ap Llywelyn, William Gwyn, Thomas ap Dafydd and many other gentlemen in person.[[cite:f25c-brad-south1403]]",
        "The constable told too of the taking of Carmarthen, town and castles. A second letter, early in July, said that Owain was still deciding whether to burn Carmarthen, and that he and most of his army had moved on to the great castle of Kidwelly by the sea. On 9 July Owain halted at St Clears and opened talks with Thomas Carew, lord of the west of Pembrokeshire, and afterwards he made Carmarthen his headquarters for several days.[[cite:f25c-brad-south1403]]",
        "## A Hundred Miles Away",
        "Bradley was sure that Owain knew of Hotspur’s plan, but that the plans went wrong or the messengers went astray. On 12 July Owain was still talking with Carew, and for the next few days he was before the castle of Dinefwr. He had no thought then of leaving the south, and when the battle was fought he was nearly a hundred miles away.[[cite:f25c-brad-allies1403]]",
        "Later poets and writers of romance pictured him watching the battle from a distant oak tree. The letters of that summer show him instead at work in the Tywi valley, the master of the south.[[cite:f25c-brad-allies1403]][[cite:f25c-brad-south1403]]",
        "## What the Allies Hoped For",
        "If Hotspur had won, the crown would most likely have gone to the young Earl of March, the true heir in the eyes of his friends. His uncle, Edmund Mortimer, Owain’s son-in-law, stood very near to him, and Bradley notes that Mortimer had the good will of the Cymry, because his lands lay in their country and because he had the blood of Llywelyn ab Iorwerth in his veins.[[cite:f25c-brad-allies1403]]",
        "Bradley thought that some plan like the later Tripartite Indenture was already in the minds of the allies before Shrewsbury, and that Owain’s reward in it was plain to see.[[cite:f25c-brad-allies1403]]",
        "## The King’s Swift March",
        "King Henry was at Lichfield when the news reached him. He acted at once, and in only five days, on Friday 20 July, he and the Prince of Wales rode into Shrewsbury with their army, just in time.[[cite:f25c-brad-allies1403]]",
        "Hotspur came without his father, who was kept in Northumberland by illness. But his uncle, the Earl of Worcester, had left the Prince’s side to join him, and the Scottish Earl of Douglas, who had been Hotspur’s own prisoner at Homildon the year before, now rode with him as an ally.[[cite:f25c-brad-allies1403]]",
        "So the battle by Berwick was fought before Owain could come, and the alliance that might have changed the history of Wales was broken there. Yet Owain, master of the south that summer, fought on, and his greatest years still lay ahead.[[cite:f25c-brad-allies1403]][[cite:f25c-brad-south1403]]",
    ],
    cy=[
        "## Owain yn y de",
        "Ni chyrhaeddodd y fyddin o Gymry y gobeithiai Hotspur amdani y maes erioed, ac mae’r rheswm ymhell i’r de a’r gorllewin. Yr haf hwnnw, tra oedd cestyll y brenin yn Harlech, Cricieth, Conwy, Caernarfon a Rhuddlan dan bwysau mawr, roedd Owain wedi symud tua’r de i ddyffryn Tywi.[[cite:f25c-brad-south1403]]",
        "Ysgrifennodd Jankyn Hanard, cwnstabl Castell Dinefwr, at ei frawd yn Aberhonddu fod Glyndŵr yn rheoli’r holl wlad o gwmpas gydag 8,240 o waywffyn y tu ôl iddo. Gydag ef roedd Rhys Gethin, buddugwr Bryn Glas, Henry Don, Rhys Ddu a Rhys ap Gruffudd ap Llywelyn, a Jenkin ap Llywelyn, William Gwyn, Thomas ap Dafydd a llawer o fonheddwyr eraill yn bersonol.[[cite:f25c-brad-south1403]]",
        "Soniodd y cwnstabl hefyd am gipio Caerfyrddin, y dref a’r cestyll. Dywedai ail lythyr, yn gynnar ym mis Gorffennaf, fod Owain yn dal i benderfynu a losgai Gaerfyrddin, a’i fod ef a’r rhan fwyaf o’i fyddin wedi symud ymlaen i gastell mawr Cydweli ar lan y môr. Ar 9 Gorffennaf arhosodd Owain yn Sanclêr ac agor trafodaeth â Thomas Carew, arglwydd gorllewin Sir Benfro, ac wedyn gwnaeth Gaerfyrddin yn bencadlys iddo am rai dyddiau.[[cite:f25c-brad-south1403]]",
        "## Gan milltir i ffwrdd",
        "Roedd Bradley yn sicr fod Owain yn gwybod am gynllun Hotspur, ond i’r cynlluniau fynd o chwith neu i’r negeswyr fynd ar goll. Ar 12 Gorffennaf roedd Owain yn dal i drafod â Carew, ac am y dyddiau nesaf roedd o flaen castell Dinefwr. Nid oedd ganddo feddwl bryd hynny am adael y de, a phan ymladdwyd y frwydr roedd bron gan milltir i ffwrdd.[[cite:f25c-brad-allies1403]]",
        "Darluniodd beirdd ac awduron rhamant diweddarach ef yn gwylio’r frwydr o bren derw pell. Yn hytrach, dengys llythyrau’r haf hwnnw ef wrth ei waith yn nyffryn Tywi, yn feistr ar y de.[[cite:f25c-brad-allies1403]][[cite:f25c-brad-south1403]]",
        "## Gobeithion y cynghreiriaid",
        "Pe bai Hotspur wedi ennill, i Iarll ifanc y Mars yr âi’r goron yn ôl pob tebyg, y gwir etifedd yng ngolwg ei gyfeillion. Safai ei ewythr, Edmund Mortimer, mab-yng-nghyfraith Owain, yn agos iawn ato, a noda Bradley fod gan Mortimer ewyllys da’r Cymry, am fod ei diroedd yn eu gwlad ac am fod gwaed Llywelyn ab Iorwerth yn ei wythiennau.[[cite:f25c-brad-allies1403]]",
        "Credai Bradley fod rhyw gynllun tebyg i’r Cytundeb Tridarn diweddarach eisoes ym meddyliau’r cynghreiriaid cyn yr Amwythig, a bod gwobr Owain ynddo yn amlwg i bawb.[[cite:f25c-brad-allies1403]]",
        "## Ymdaith gyflym y brenin",
        "Roedd y Brenin Harri yn Lichfield pan gyrhaeddodd y newydd ef. Gweithredodd ar unwaith, ac mewn dim ond pum diwrnod, ddydd Gwener 20 Gorffennaf, marchogodd ef a Thywysog Cymru i’r Amwythig gyda’u byddin, mewn pryd o drwch blewyn.[[cite:f25c-brad-allies1403]]",
        "Daeth Hotspur heb ei dad, a gadwyd yn Northumberland gan salwch. Ond roedd ei ewythr, Iarll Caerwrangon, wedi gadael ochr y Tywysog i ymuno ag ef, ac roedd Iarll Douglas o’r Alban, a fu’n garcharor i Hotspur ei hun yn Homildon y flwyddyn cynt, bellach yn marchogaeth gydag ef yn gynghreiriad.[[cite:f25c-brad-allies1403]]",
        "Felly ymladdwyd y frwydr ger Berwick cyn y gallai Owain ddod, a thorrwyd yno y gynghrair a allasai newid hanes Cymru. Eto i gyd ymladdodd Owain, meistr y de yr haf hwnnw, ymlaen, ac roedd ei flynyddoedd mwyaf eto i ddod.[[cite:f25c-brad-allies1403]][[cite:f25c-brad-south1403]]",
    ],
)

# ================================================================ Carmarthen (existing cites only)
ADD["town:town-carmarthen"] = dict(
    en=[
        "## How the Black Book Was Kept",
        "The Black Book did not stay in Carmarthen for ever, and its journey is part of the town’s story. W. F. Skene, who printed it as the first of the Four Ancient Books of Wales, writes that it belonged to the priory of the Black Canons at Carmarthen, and that the Treasurer of the church of St Davids gave it to Sir John Price, a native of Brecknockshire and one of the commissioners of King Henry VIII.[[cite:gsi-skene1]]",
        "From Price it passed to the great library at Hengwrt, and Sir Robert Vaughan’s collection was left in time to W. W. E. Wynne of Peniarth. Skene dated the book to the reign of Henry II, between 1154 and 1189.[[cite:gsi-skene1]] Scholars now think it the work of a single scribe writing at different times in his life, before and about 1250.[[cite:lt-nlw-black]]",
        "## The Eisteddfod of 1451",
        "Two centuries after the Black Book was written, Carmarthen became the town where the rules of Welsh poetry were settled. At the Carmarthen eisteddfod of 1451, held in the presence of Gruffudd ap Nicolas, Dafydd ab Edmwnd of Hanmer in Maelor won the silver chair for his ordering of the Welsh metres.[[cite:gl-edmwnd-dwb]]",
        "He devised two intricate new metres, Cadwynfyr and Gorchest y Beirdd, and tightened the rules of cynghanedd.[[cite:gl-edmwnd-dwb]] The medieval bards knew this country as talaith Dinefwr, and the great eisteddfod of the bards held at Carmarthen in the fifteenth century was long remembered.[[cite:k8-iolo-carm]]",
        "## The Ivy Bush, 1819",
        "Carmarthen took the lead again when the eisteddfod was revived. The first of the provincial eisteddfodau met at Carmarthen in 1819, organised by a society set up in Dyfed.[[cite:k8-provincial-museum]]",
        "Iolo Morganwg, then seventy, came over from Merthyr, where he was staying with his son, and on the lawn of the Ivy Bush he traced the circle of the Gorsedd and admitted bards and druids, among them Bishop Thomas Burgess of St Davids. Gwallter Mechain won a medal there for his elegy to Sir Thomas Picton, and the sword Iolo used in that Gorsedd is kept today at St Fagans.[[cite:k8-provincial-museum]]",
        "## Rebecca in the Town, 1843",
        "In the summer of 1843 the people of the countryside came to Carmarthen with their own demands. On Monday 19 June, at about noon, the Rebecca rioters marched into the town headed by a band, thousands on foot, followed by a man dressed as Rebecca and by men carrying brooms to sweep away the toll-houses and the workhouse, with about three hundred farmers on horseback at the rear.[[cite:rr-spectator-1843]]",
        "Outside the town they read out their complaints: they asked for all the turnpike gates in the county to be taken away, for an end to tithes and church rates, for the Poor Law to be wholly changed, and for fair rents. They went into the workhouse, and a troop of the 4th Light Dragoons, who had ridden through the night from Cardiff, read the Riot Act and cleared it.[[cite:rr-spectator-1843]]",
        "That October the Queen’s proclamation against the rioters, offering rewards for information, was printed in Carmarthen itself by William Spurrell.[[cite:rr-proclamation]] So the town of Myrddin and the Black Book, of the princes and the bards, was the stage for the farmers of Carmarthenshire too, when they stood up for a fairer life.[[cite:rr-spectator-1843]]",
    ],
    cy=[
        "## Sut y cadwyd y Llyfr Du",
        "Nid arhosodd y Llyfr Du yng Nghaerfyrddin am byth, ac mae ei daith yn rhan o stori’r dref. Mae W. F. Skene, a’i hargraffodd yn gyntaf o Bedwar Llyfr Hynafol Cymru, yn dweud iddo berthyn i briordy’r Canoniaid Duon yng Nghaerfyrddin, ac i Drysorydd eglwys Tyddewi ei roi i Syr John Prys, brodor o Sir Frycheiniog ac un o gomisiynwyr y Brenin Harri VIII.[[cite:gsi-skene1]]",
        "O ddwylo Prys aeth i’r llyfrgell fawr yn Hengwrt, a gadawyd casgliad Syr Robert Vaughan ymhen amser i W. W. E. Wynne o Beniarth. Dyddiodd Skene y llyfr i deyrnasiad Harri II, rhwng 1154 a 1189.[[cite:gsi-skene1]] Cred ysgolheigion bellach mai gwaith un copïydd ydyw, yn ysgrifennu ar wahanol adegau yn ei fywyd, cyn tua 1250 ac oddeutu hynny.[[cite:lt-nlw-black]]",
        "## Eisteddfod 1451",
        "Ddwy ganrif ar ôl ysgrifennu’r Llyfr Du, daeth Caerfyrddin yn dref lle y sefydlwyd rheolau barddoniaeth Gymraeg. Yn eisteddfod Caerfyrddin yn 1451, a gynhaliwyd ym mhresenoldeb Gruffudd ap Nicolas, enillodd Dafydd ab Edmwnd o Hanmer ym Maelor y gadair arian am ei drefn ar y mesurau Cymraeg.[[cite:gl-edmwnd-dwb]]",
        "Lluniodd ddau fesur newydd cywrain, Cadwynfyr a Gorchest y Beirdd, a thynhau rheolau’r gynghanedd.[[cite:gl-edmwnd-dwb]] Adwaenai beirdd yr Oesoedd Canol y wlad hon fel talaith Dinefwr, a chofiwyd yn hir am eisteddfod fawr y beirdd a gynhaliwyd yng Nghaerfyrddin yn y bymthegfed ganrif.[[cite:k8-iolo-carm]]",
        "## Yr Ivy Bush, 1819",
        "Caerfyrddin a arweiniodd eto pan adfywiwyd yr eisteddfod. Cyfarfu’r gyntaf o’r eisteddfodau taleithiol yng Nghaerfyrddin yn 1819, wedi ei threfnu gan gymdeithas a sefydlwyd yn Nyfed.[[cite:k8-provincial-museum]]",
        "Daeth Iolo Morganwg, a oedd yn ddeg a thrigain bryd hynny, draw o Ferthyr, lle’r oedd yn aros gyda’i fab, ac ar lawnt yr Ivy Bush olrheiniodd gylch yr Orsedd a derbyn beirdd a derwyddon, yn eu plith yr Esgob Thomas Burgess o Dyddewi. Enillodd Gwallter Mechain fedal yno am ei farwnad i Syr Thomas Picton, a chedwir y cleddyf a ddefnyddiodd Iolo yn yr Orsedd honno heddiw yn Sain Ffagan.[[cite:k8-provincial-museum]]",
        "## Beca yn y dref, 1843",
        "Yn haf 1843 daeth pobl cefn gwlad i Gaerfyrddin gyda’u gofynion eu hunain. Ddydd Llun 19 Mehefin, tua hanner dydd, gorymdeithiodd terfysgwyr Beca i’r dref dan arweiniad band, miloedd ar droed, a dyn wedi ei wisgo fel Beca a dynion yn cario ysgubau i sgubo ymaith y tollai a’r wyrcws yn eu dilyn, a thua thri chant o ffermwyr ar gefn ceffyl yn y cefn.[[cite:rr-spectator-1843]]",
        "Y tu allan i’r dref darllenasant eu cwynion: gofynasant am symud holl dollbyrth y sir, am roi terfyn ar y degwm a threthi’r eglwys, am newid Deddf y Tlodion yn llwyr, ac am renti teg. Aethant i mewn i’r wyrcws, a darllenodd mintai o’r 4ydd Dragŵniaid Ysgafn, a fu’n marchogaeth drwy’r nos o Gaerdydd, Ddeddf Terfysg a’i glirio.[[cite:rr-spectator-1843]]",
        "Y mis Hydref hwnnw argraffwyd cyhoeddiad y Frenhines yn erbyn y terfysgwyr, yn cynnig gwobrau am wybodaeth, yng Nghaerfyrddin ei hun gan William Spurrell.[[cite:rr-proclamation]] Felly bu tref Myrddin a’r Llyfr Du, y tywysogion a’r beirdd, yn llwyfan i ffermwyr Sir Gaerfyrddin hefyd, pan safasant dros fywyd tecach.[[cite:rr-spectator-1843]]",
    ],
)

# ================================================================ sources: Cilmeri
_c("f25c-lloyd2-1282", _LL, "A History of Wales, vol. II, chapter XX, ‘Llywelyn ap Gruffydd’, pp. 762–764", _LLOYD2,
   ("In 1282 the whole country was aflame; on 16 June a force led by the Earl of Gloucester was defeated near Llandeilo Fawr, "
    "and on 6 November some sixteen knights and their followers, crossing the bridge of boats over the Menai near Bangor, were "
    "set upon by the Welsh and overwhelmed; Llywelyn rejected Peckham’s offer of an English estate worth £1,000 a year; to "
    "prevent a blockade of Snowdonia he resolved to go south and create a diversion to relieve Gwynedd, and in November "
    "appeared in the highlands of Builth, where the castle, on the south side of the Irfon where it falls into the Wye, had "
    "lately been rebuilt and was held by John Giffard and Shropshire levies; he died almost alone, hastening to rejoin the "
    "troops holding the north bank of the Irfon, struck by one Stephen Frankton, who knew not what he had done; the true story "
    "of 11 December will probably never be known; his body was buried at Cwm Hir; Lloyd gives Gruffudd ab yr Ynad Coch’s lines "
    "‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’ and says it was for a far distant "
    "generation to see that the last Prince had not lived in vain, but by his life-work had helped to build solidly the "
    "enduring fabric of Welsh nationality.",
    "Yn 1282 roedd y wlad gyfan ar dân; ar 16 Mehefin trechwyd llu dan Iarll Caerloyw ger Llandeilo Fawr, ac ar 6 Tachwedd "
    "ymosododd y Cymry ar ryw un ar bymtheg o farchogion a’u gwŷr wrth groesi’r bont gychod dros y Fenai ger Bangor a’u "
    "trechu; gwrthododd Llywelyn gynnig Peckham o stad yn Lloegr gwerth £1,000 y flwyddyn; i rwystro gwarchae ar Eryri "
    "penderfynodd fynd i’r de a chreu ymosodiad arall i ysgafnhau’r pwysau ar Wynedd, ac ym mis Tachwedd ymddangosodd ym "
    "mryniau Buellt, lle’r oedd y castell, ar ochr ddeheuol Irfon lle mae’n cwrdd â Gwy, newydd ei ailgodi a’i ddal gan John "
    "Giffard a milwyr o Swydd Amwythig; bu farw bron ar ei ben ei hun, ar frys i ailymuno â’r milwyr a ddaliai lan ogleddol "
    "Irfon, wedi ei daro gan un Stephen Frankton, na wyddai beth a wnaethai; mae’n debyg na wyddys byth wir hanes 11 Rhagfyr; "
    "claddwyd ei gorff yng Nghwm-hir; mae Lloyd yn rhoi llinellau Gruffudd ab yr Ynad Coch yn Saesneg ac yn dweud mai i "
    "genhedlaeth bell y perthynai gweld na fu’r Tywysog olaf fyw yn ofer, ond iddo â gwaith ei oes helpu i adeiladu’n gadarn "
    "wead parhaol y genedl Gymreig."),
   _L2URL)

ADD["place:cilmeri"] = dict(
    en=[
        "## The Summer of 1282",
        "The road that brought Llywelyn to the Irfon began in the north, in a war in which the Cymry had won more than once. In 1282, Sir John Edward Lloyd wrote, the whole country was aflame. On 16 June a force led by the Earl of Gloucester was defeated near Llandeilo Fawr.[[cite:f25c-lloyd2-1282]]",
        "On 6 November a still greater blow fell on the king’s army in Môn. Some sixteen knights and their followers, crossing the bridge of boats that had been thrown over the Menai near Bangor, were set upon by the Cymry and overwhelmed. It was after these victories that Llywelyn turned aside Archbishop Peckham’s offer of an English estate worth £1,000 a year.[[cite:f25c-lloyd2-1282]]",
        "## Why He Came to Buellt",
        "Llywelyn feared above all that King Edward would shut the Cymry up in Eryri, as he had done in 1277. To prevent it, he resolved to go south, where the fight against the newcomers had slackened, and to make a stand there that would take the weight of the war off Gwynedd.[[cite:f25c-lloyd2-1282]]",
        "In November he appeared in the hill country of Buellt. The lordship was in the king’s hands, and its castle, on the south side of the Irfon where it falls into the Wye, had lately been rebuilt at great cost. To win over the Welsh tenants of the district was easy, but the castle was held by John Giffard with men raised in Shropshire, and taking it was a serious task.[[cite:f25c-lloyd2-1282]]",
        "## The Eleventh of December",
        "Llywelyn did not fall at the head of his army. Lloyd writes that he died almost alone, in a quiet corner of the field, as he was hurrying back to rejoin his men, who were holding the north bank of the Irfon against a determined English attack.[[cite:f25c-lloyd2-1282]]",
        "Who struck him down is not known for certain: one English chronicler named a soldier, Stephen Frankton, but the accounts differ, and only afterwards was the body recognised. Lloyd thought that the true story of that day would probably never be known, nor why the prince, with dangers on every side, had been parted from his faithful troops.[[cite:f25c-lloyd2-1282]]",
        "## The Lament for the Prince",
        "His followers felt that there was nothing left to live for. Lloyd gives two lines of the elegy of Gruffudd ab yr Ynad Coch in English: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’ The poet read the grief of the hour in the beating of the wind and rain, the wash of the waves on the grey shore and the roar of the oaks in that more than wintry December.[[cite:f25c-lloyd2-1282]]",
        "Yet Lloyd ended his great history of early Wales here, at Cilmeri, with words of hope. It was for a far distant generation, he wrote, to see that the last Prince had not lived in vain, but by his life’s work had helped to build solidly the enduring fabric of Welsh nationality.[[cite:f25c-lloyd2-1282]] That is what the people who gather at the stone each December come to remember.[[cite:f25c-lloyd2-1282]]",
    ],
    cy=[
        "## Haf 1282",
        "Dechreuodd y ffordd a ddaeth â Llywelyn at Irfon yn y gogledd, mewn rhyfel lle y bu’r Cymry’n fuddugol fwy nag unwaith. Yn 1282, ysgrifennodd Syr John Edward Lloyd, roedd y wlad gyfan ar dân. Ar 16 Mehefin trechwyd llu dan arweiniad Iarll Caerloyw ger Llandeilo Fawr.[[cite:f25c-lloyd2-1282]]",
        "Ar 6 Tachwedd disgynnodd ergyd fwy fyth ar fyddin y brenin ym Môn. Wrth groesi’r bont gychod a osodwyd dros y Fenai ger Bangor, ymosododd y Cymry ar ryw un ar bymtheg o farchogion a’u gwŷr a’u trechu. Ar ôl y buddugoliaethau hyn y gwrthododd Llywelyn gynnig yr Archesgob Peckham o stad yn Lloegr gwerth £1,000 y flwyddyn.[[cite:f25c-lloyd2-1282]]",
        "## Pam y daeth i Fuellt",
        "Ofnai Llywelyn yn fwy na dim y byddai’r Brenin Edward yn cau’r Cymry i mewn yn Eryri, fel y gwnaethai yn 1277. I rwystro hynny, penderfynodd fynd i’r de, lle’r oedd y frwydr yn erbyn y newydd-ddyfodiaid wedi llacio, a gwneud safiad yno a fyddai’n codi pwysau’r rhyfel oddi ar Wynedd.[[cite:f25c-lloyd2-1282]]",
        "Ym mis Tachwedd ymddangosodd ym mryniau Buellt. Roedd yr arglwyddiaeth yn nwylo’r brenin, a’i chastell, ar ochr ddeheuol Irfon lle mae’n llifo i Wy, newydd ei ailgodi ar gost fawr. Hawdd oedd ennill tenantiaid Cymreig yr ardal, ond daliai John Giffard y castell gyda gwŷr a godwyd yn Swydd Amwythig, ac roedd ei gipio’n dasg fawr.[[cite:f25c-lloyd2-1282]]",
        "## Yr unfed ar ddeg o Ragfyr",
        "Ni syrthiodd Llywelyn ar flaen ei fyddin. Dywed Lloyd iddo farw bron ar ei ben ei hun, mewn cornel dawel o’r maes, wrth iddo frysio’n ôl i ailymuno â’i wŷr, a oedd yn dal glan ogleddol Irfon yn erbyn ymosodiad penderfynol gan y Saeson.[[cite:f25c-lloyd2-1282]]",
        "Ni wyddys i sicrwydd pwy a’i trawodd: enwodd un croniclwr Seisnig filwr, Stephen Frankton, ond mae’r hanesion yn wahanol, a dim ond wedyn yr adnabuwyd y corff. Credai Lloyd mai prin y deuai gwir hanes y diwrnod hwnnw byth i’r golwg, na pham y gwahanwyd y tywysog, a pheryglon o bob tu, oddi wrth ei filwyr ffyddlon.[[cite:f25c-lloyd2-1282]]",
        "## Galar am y tywysog",
        "Teimlai ei ddilynwyr nad oedd dim ar ôl i fyw er ei fwyn. Mae Lloyd yn rhoi dwy linell o farwnad Gruffudd ab yr Ynad Coch mewn cyfieithiad Saesneg, sy’n dyheu am i’r môr lyncu’r tir ac yn gofyn pam y gadawyd hwy i hir flinder. Darllenai’r bardd alar yr awr yng nghuro’r gwynt a’r glaw, golchi’r tonnau ar y traeth llwyd a rhuo’r derw yn y Rhagfyr hwnnw a oedd yn fwy na gaeafol.[[cite:f25c-lloyd2-1282]]",
        "Eto i gyd daeth Lloyd â’i hanes mawr am Gymru gynnar i ben yma, yng Nghilmeri, â geiriau gobaith. I genhedlaeth bell, meddai, y perthynai gweld na fu’r Tywysog olaf fyw yn ofer, ond iddo â gwaith ei oes helpu i adeiladu’n gadarn wead parhaol y genedl Gymreig.[[cite:f25c-lloyd2-1282]] Dyna a ddaw’r bobl sy’n ymgasglu wrth y garreg bob Rhagfyr i’w gofio.[[cite:f25c-lloyd2-1282]]",
    ],
)

# ================================================================ Tyrnog (existing cites only)
ADD["person:tyrnog"] = dict(
    en=[
        "## A Boyhood in Ireland",
        "Tyrnog’s story began far from Brittany and far from Môn. The Breton Life says that he spent his early years in Ireland, as the pupil of a master it calls Caradoc, whom the authors of the Lives of the British Saints take to be his brother Carannog, and that there he soon passed all those of his own age in learning and in merit.[[cite:sp-tyrnog-tenenan]]",
        "When he sailed for Armorica, his companions were Senan, Kea, Armen and Glaumeus. The authors show that Tenenan, Tinidor and Ternoc are all one name, and that Ternoc is the Cymraeg Tyrnog.[[cite:sp-tyrnog-tenenan]]",
        "## Carannog, His Brother and Master",
        "The master who healed him in the bath is remembered all round the western sea. Carannog is honoured at Llangrannog in Ceredigion, where his cave, his seat and his lodging are still shown, at Carhampton in Somerset, at Crantock in Cornwall, at Dulane near Kells in Meath and at Carantec near Morlaix in Brittany, and everywhere his feast is kept on 16 May.[[cite:ps-carannog]]",
        "The Lives of the British Saints tell that when raiders from Ireland came down on the coast of Ceredigion, and Ceredig was too old to fight, the people asked Carannog to be their king and leader. Instead he changed clothes with a beggar, took his staff and wallet and went away to serve God.[[cite:t3e-lbs-carannog]]",
        "After his work in Ireland he came home to his own land and founded the church of Llangrannog. Ogof Granog, his cave, is in the rock above the church, about 200 yards from the village; above the little harbour a rock like a great chair is called Eisteddfa Granog; and beside the holy well stands Lletty Carannog, his lodging, an old cottage that was once the vicarage.[[cite:t3e-lbs-carannog]] A gravestone of that age reading CARANTACUS, once in the churchyard at Egremont near Llawhaden, is now kept in the church there.[[cite:ps-carannog]]",
        "## Tyssul and the House of Ceredig",
        "Tyrnog and Carannog were not the only saints among the sons of Corun. Their brother Tyssul is the patron of Llandysul in Ceredigion and of Llandysul in Montgomeryshire, and the brothers Tydiwg and others are named with them.[[cite:g62-lbs-tyssul]]",
        "The calendar of Dyfed keeps ‘Tyssyl, Bishop’ on 3 February, and a fair was once held at Llandysul on his day. His holy well, Ffynnon Dyssul, gave the village its water and was enclosed in 1892, and in Brittany the pardon of Saint Sul is held on the fourth Sunday in May.[[cite:g62-lbs-tyssul]]",
        "## Two Saints with One Name",
        "The authors take care to keep Tyrnog apart from Teyrnog of Llandyrnog in Dyffryn Clwyd. That Teyrnog was a son of Hawystl Gloff and a brother of Tyfrydog, Tudur, Diefer and Marchell, and Diefer and Marchell were the old patrons of the neighbouring parishes of Bodfari and Denbigh, once called Llanfarchell.[[cite:sp-teyrnog-lbs]]",
        "So Tyrnog belongs to the house of Ceredig, among brothers whose churches stand from Llangrannog and Llandysul to Landerneau on the Elorn, and the Bretons who still honour Ternoc honour a son of Ceredigion.[[cite:sp-tyrnog-lbs]][[cite:g62-lbs-tyssul]]",
    ],
    cy=[
        "## Bachgendod yn Iwerddon",
        "Dechreuodd hanes Tyrnog ymhell o Lydaw ac ymhell o Fôn. Dywed y Fuchedd Lydewig iddo dreulio ei flynyddoedd cynnar yn Iwerddon, yn ddisgybl i athro a eilw yn Caradoc, y mae awduron Lives of the British Saints yn ei gymryd mai ei frawd Carannog ydoedd, ac iddo yno ragori’n fuan ar bawb o’i oed mewn dysg a rhinwedd.[[cite:sp-tyrnog-tenenan]]",
        "Pan hwyliodd i Armorica, ei gymdeithion oedd Senan, Ce, Armen a Glaumeus. Dengys yr awduron mai un enw yw Tenenan, Tinidor a Ternoc, ac mai Ternoc yw’r Tyrnog Cymraeg.[[cite:sp-tyrnog-tenenan]]",
        "## Carannog, ei frawd a’i athro",
        "Cofir yr athro a’i hiachaodd yn y baddon o amgylch y môr gorllewinol i gyd. Anrhydeddir Carannog yn Llangrannog yng Ngheredigion, lle y dangosir o hyd ei ogof, ei sedd a’i letty, yn Carhampton yng Ngwlad yr Haf, yn Crantock yng Nghernyw, yn Dulane ger Kells yn Meath ac yn Carantec ger Morlaix yn Llydaw, ac ym mhob man cedwir ei ŵyl ar 16 Mai.[[cite:ps-carannog]]",
        "Dywed Lives of the British Saints, pan ddaeth ysbeilwyr o Iwerddon i lawr ar arfordir Ceredigion, a Cheredig yn rhy hen i ymladd, i’r bobl ofyn i Garannog fod yn frenin ac arweinydd iddynt. Yn hytrach newidiodd ddillad â chardotyn, cymryd ei ffon a’i gwdyn a mynd ymaith i wasanaethu Duw.[[cite:t3e-lbs-carannog]]",
        "Ar ôl ei waith yn Iwerddon daeth adref i’w wlad ei hun a sefydlu eglwys Llangrannog. Mae Ogof Granog yn y graig uwchben yr eglwys, tua 200 llath o’r pentref; uwchben yr harbwr bach gelwir craig debyg i gadair fawr yn Eisteddfa Granog; ac wrth ymyl y ffynnon sanctaidd saif Lletty Carannog, ei letty, hen fwthyn a fu unwaith yn ficerdy.[[cite:t3e-lbs-carannog]] Cedwir carreg fedd o’r oes honno yn darllen CARANTACUS, a fu unwaith ym mynwent Egremont ger Llawhaden, yn yr eglwys yno bellach.[[cite:ps-carannog]]",
        "## Tysul a thŷ Ceredig",
        "Nid Tyrnog a Charannog oedd yr unig seintiau ymhlith meibion Corun. Eu brawd Tysul yw nawddsant Llandysul yng Ngheredigion a Llandysul yn Sir Drefaldwyn, ac enwir y brodyr Tydiwg ac eraill gyda hwy.[[cite:g62-lbs-tyssul]]",
        "Mae calendr Dyfed yn cadw ‘Tyssyl, Esgob’ ar 3 Chwefror, a chynhelid ffair yn Llandysul ar ei ddydd ar un adeg. Rhoddai ei ffynnon sanctaidd, Ffynnon Dysul, ei dŵr i’r pentref, ac fe’i caewyd i mewn yn 1892, ac yn Llydaw cynhelir pardwn Sant Sul ar y pedwerydd Sul ym mis Mai.[[cite:g62-lbs-tyssul]]",
        "## Dau sant ag un enw",
        "Mae’r awduron yn ofalus i gadw Tyrnog ar wahân i Deyrnog o Landyrnog yn Nyffryn Clwyd. Mab i Hawystl Gloff oedd y Teyrnog hwnnw, a brawd i Dyfrydog, Tudur, Diefer a Marchell, a Diefer a Marchell oedd hen nawddseintiau plwyfi cyfagos Bodfari a Dinbych, a elwid unwaith yn Llanfarchell.[[cite:sp-teyrnog-lbs]]",
        "Felly perthyn Tyrnog i dŷ Ceredig, ymhlith brodyr y saif eu heglwysi o Langrannog a Llandysul i Landerneau ar lan Elorn, ac mae’r Llydawiaid sy’n anrhydeddu Ternoc o hyd yn anrhydeddu un o feibion Ceredigion.[[cite:sp-tyrnog-lbs]][[cite:g62-lbs-tyssul]]",
    ],
)

# ================================================================ The Cymmrodorion (existing cites only)
ADD["event:The Cymmrodorion"] = dict(
    en=[
        "## Lewis Morris and His School",
        "Behind the society stood the eldest of the Morris brothers. Lewis Morris, Llewelyn Ddu o Fôn, was born in 1701 in the parish of Llanfihangel Tre’r Beirdd in Môn. He worked as a land surveyor and for the Customs at Beaumaris and Holyhead, and from 1737 he surveyed the ports of Wales; his Plans of Harbours, Bays, and Roads in St George’s and the Bristol Channels came out in 1748.[[cite:pt-lmorris-dwb]]",
        "The Dictionary of Welsh Biography calls him an exceptionally patriotic Welshman and one of the foremost benefactors of his people, who all his life gave untiring support to Welsh writers, advising them and mending their work. His chief gift to Welsh literature was the success of his ‘school’ in reviving the old poetry of cynghanedd, and he planned a greater Welsh dictionary and gathered old manuscripts to study the language.[[cite:pt-lmorris-dwb]]",
        "## Goronwy Owen in London",
        "The greatest poet of that school found a welcome in the society. Goronwy Owen, born on New Year’s Day 1723 at Rhos-fawr in Llanfair Mathafarn Eithaf, Môn, was a classical scholar and a curate in England when William Morris helped him to a curacy at Walton near Liverpool in 1753.[[cite:pv-goronwy-dwb]]",
        "In 1755 he came to London, where the Cymmrodorion were very kind to him, and as curate of Northolt he wrote more of his cywyddau, among them the best of all, his answer to Huw’r Bardd Coch of Môn. From about 1758 he was headmaster of the grammar school of William and Mary College in Williamsburg, Virginia, and he served the parish of St Andrew’s, Brunswick County, for the rest of his life.[[cite:pv-goronwy-dwb]]",
        "## A Cymmrodor in India",
        "The society’s members reached far beyond London. Sir William Jones, the great scholar of languages and of Hindu law, son of the Anglesey mathematician William Jones, was a member of the Cymmrodorion in 1778.[[cite:pv-wjo-dwb]]",
        "In India he discussed with Richard Morris the younger the publishing of Lewis Morris’s work on the old place-names of Wales, and in 1790, from far away, he wrote that as a Cymmrodor he was keenly interested in the antiquities and literature of Wales.[[cite:pv-wjo-dwb]]",
        "## Y Cymmrodor and the Old Books",
        "After the society was restored in 1873, its own journal became one of the great homes of Welsh scholarship. In Y Cymmrodor Egerton Phillimore printed the Annales Cambriae and the Old Welsh genealogies just as they stand in Harleian MS 3859, the one manuscript that keeps them, showing that they were finished at St Davids in 954 or 955.[[cite:bk3b-phillimore]]",
        "In 1888 the society published Thomas Stephens’s English translation of the Gododdin, written in 1853 and edited for the society by Thomas Powel.[[cite:e5-dwb-stephens]][[cite:e5-dwb-powel]] And at its meetings new ideas for Wales were heard: in 1882 the quarrymen’s leader W. J. Parry of Bethesda gave a Cymmrodorion paper proposing provincial councils for Wales and Scotland.[[cite:pd-dwb-parry]]",
        "So the society that Richard Morris founded for the Cymry of London in 1751 went on, as Lewis Morris had hoped, to serve the language, the poetry and the history of the whole nation.[[cite:pt-lmorris-dwb]][[cite:bk3b-phillimore]]",
    ],
    cy=[
        "## Lewis Morris a’i ysgol",
        "Y tu ôl i’r gymdeithas safai’r hynaf o’r brodyr Morris. Ganed Lewis Morris, Llewelyn Ddu o Fôn, yn 1701 ym mhlwyf Llanfihangel Tre’r Beirdd ym Môn. Bu’n dirfesurydd ac yn gweithio i’r Tollau ym Miwmares a Chaergybi, ac o 1737 bu’n mesur porthladdoedd Cymru; cyhoeddwyd ei Plans of Harbours, Bays, and Roads in St George’s and the Bristol Channels yn 1748.[[cite:pt-lmorris-dwb]]",
        "Geilw’r Bywgraffiadur ef yn Gymro eithriadol o wlatgar ac yn un o gymwynaswyr pennaf ei bobl, a roes gefnogaeth ddiflino ar hyd ei oes i awduron Cymraeg, yn eu cynghori ac yn diwygio eu gwaith. Ei rodd bennaf i lenyddiaeth Gymraeg oedd llwyddiant ei ‘ysgol’ yn adfer hen farddoniaeth y gynghanedd, a chynlluniodd eiriadur Cymraeg mwy a chasglu hen lawysgrifau i astudio’r iaith.[[cite:pt-lmorris-dwb]]",
        "## Goronwy Owen yn Llundain",
        "Cafodd bardd mwyaf yr ysgol honno groeso yn y gymdeithas. Roedd Goronwy Owen, a anwyd ar Ddydd Calan 1723 yn Rhos-fawr, Llanfair Mathafarn Eithaf, Môn, yn ysgolhaig clasurol ac yn gurad yn Lloegr pan helpodd William Morris ef i gael curadiaeth yn Walton ger Lerpwl yn 1753.[[cite:pv-goronwy-dwb]]",
        "Yn 1755 daeth i Lundain, lle y bu’r Cymmrodorion yn garedig iawn wrtho, ac yn gurad Northolt ysgrifennodd ragor o’i gywyddau, yn eu plith y gorau oll, ei ateb i Huw’r Bardd Coch o Fôn. O tua 1758 bu’n brifathro ysgol ramadeg Coleg William a Mary yn Williamsburg, Virginia, a gwasanaethodd blwyf St Andrew’s, Swydd Brunswick, weddill ei oes.[[cite:pv-goronwy-dwb]]",
        "## Cymmrodor yn India",
        "Cyrhaeddai aelodau’r gymdeithas ymhell y tu hwnt i Lundain. Roedd Syr William Jones, yr ysgolhaig mawr mewn ieithoedd ac yng nghyfraith yr Hindŵiaid, mab y mathemategydd William Jones o Fôn, yn aelod o’r Cymmrodorion yn 1778.[[cite:pv-wjo-dwb]]",
        "Yn India trafododd gyda Richard Morris yr ieuengaf gyhoeddi gwaith Lewis Morris ar hen enwau lleoedd Cymru, ac yn 1790, o bell, ysgrifennodd fod ganddo, fel Cymmrodor, ddiddordeb mawr yn hynafiaethau a llenyddiaeth Cymru.[[cite:pv-wjo-dwb]]",
        "## Y Cymmrodor a’r hen lyfrau",
        "Ar ôl adfer y gymdeithas yn 1873, daeth ei chylchgrawn ei hun yn un o gartrefi mawr ysgolheictod Cymru. Yn Y Cymmrodor argraffodd Egerton Phillimore yr Annales Cambriae a’r achau Hen Gymraeg yn union fel y maent yn Llawysgrif Harley 3859, yr unig lawysgrif sy’n eu cadw, gan ddangos iddynt gael eu gorffen yn Nhyddewi yn 954 neu 955.[[cite:bk3b-phillimore]]",
        "Yn 1888 cyhoeddodd y gymdeithas gyfieithiad Saesneg Thomas Stephens o’r Gododdin, a ysgrifennwyd yn 1853 ac a olygwyd i’r gymdeithas gan Thomas Powel.[[cite:e5-dwb-stephens]][[cite:e5-dwb-powel]] Ac yn ei chyfarfodydd clywid syniadau newydd i Gymru: yn 1882 rhoes arweinydd y chwarelwyr W. J. Parry o Fethesda bapur i’r Cymmrodorion yn cynnig cynghorau taleithiol i Gymru a’r Alban.[[cite:pd-dwb-parry]]",
        "Felly aeth y gymdeithas a sefydlodd Richard Morris i Gymry Llundain yn 1751 ymlaen, fel y gobeithiai Lewis Morris, i wasanaethu iaith, barddoniaeth a hanes y genedl gyfan.[[cite:pt-lmorris-dwb]][[cite:bk3b-phillimore]]",
    ],
)

# ================================================================ Elfoddw (existing cites only)
ADD["person:elfoddw"] = dict(
    en=[
        "## A Scholar, Not a Ruler",
        "From the churches that Elfoddw served, the story turns back to the man himself and to how he won the Britons over. Sir John Edward Lloyd thought he was probably a monk, of the community of Caer Gybi, and that the day was won by his learning and devotion, not by any authority of office.[[cite:f20b-lloyd1-elfoddw]]",
        "Lloyd saw the change of 768 as a change from within, the victory of a scholar.[[cite:bk3-lloyd-easter]] Elfoddw lived for more than forty years after it, long enough to see the new reckoning of Easter settled in the churches of Wales.[[cite:f20b-lloyd1-elfoddw]] The Dictionary of Welsh Biography adds that the story of his becoming bishop of Bangor in 755 rests on late authority, while the record of his death calls him by his true title, chief bishop in the land of Gwynedd.[[cite:pk-elfoddw-dwb]]",
        "## The Pupil’s Book",
        "The best witness to Elfoddw’s school is the book his pupil wrote. Nennius shows, Lloyd notes, that his master was a student of the works of Bede, the great scholar of the reckoning of time.[[cite:bk3-lloyd-easter]] The History of the Britons calls its author a disciple of Saint Elbotus, and its reckoning of the years runs to the fourth year of King Mermenus, Merfyn Frych of Gwynedd.[[cite:hb-giles]]",
        "It is in this book that the first poets of the Britons are named: ‘Talhaiarn Cataguen was famed for poetry, and Neirin, and Taliesin and Bluchbard, and Cian.’ And it is here that Arthur fights the Saxons with all the kings and military force of Britain, in a line of battles that ends when he came to the hill of Badon.[[cite:hb-giles]]",
        "So the history of the Britons, of their kings, their poets and of Arthur, was set down in the generation after Elfoddw by a man who was proud to call himself Elfoddw’s disciple.[[cite:hb-giles]][[cite:pk-elfoddw-dwb]]",
        "## The Annals in One Book",
        "The Welsh Annals that record Elfoddw’s Easter came down to later ages in a remarkable way. The oldest copy, in Harleian MS 3859, of the end of the tenth or the beginning of the eleventh century, was copied into the body of a manuscript of Nennius, without title or introduction.[[cite:ai-annales]]",
        "The annals and the Old Welsh genealogies that follow them were put together as a continuation of the History of the Britons, and they were made at St Davids and finished in 954 or 955.[[cite:bk3b-phillimore]] So the book of the pupil and the record of the master’s great work were kept together in the same pages for a thousand years.[[cite:ai-annales]]",
        "## The Year After His Death",
        "The Chronicle of the Princes records Elfoddw’s death as that of Elbod, archbishop of Gwynedd, and it remembers the year that followed as a hard one: ‘the moon turned black on Christmas day and Menevia was burnt and there was a mortality among the cattle over the island of Britain.’[[cite:b3b-brut-mynyw]]",
        "But the change he had made lasted. The Easter he had brought to the Britons by persuasion in 768 was kept in Wales after him, and the annals still name him for it: Elfoddw, servant of God.[[cite:f20b-lloyd1-elfoddw]][[cite:g50-ac-elfoddw]]",
    ],
    cy=[
        "## Ysgolhaig, nid llywodraethwr",
        "O’r eglwysi a wasanaethodd Elfoddw, try’r stori yn ôl at y gŵr ei hun ac at sut yr enillodd y Brythoniaid. Credai Syr John Edward Lloyd mai mynach ydoedd yn ôl pob tebyg, o gymuned Caergybi, ac mai ei ddysg a’i ddefosiwn a enillodd y dydd, nid unrhyw awdurdod swydd.[[cite:f20b-lloyd1-elfoddw]]",
        "Gwelai Lloyd newid 768 fel newid o’r tu mewn, buddugoliaeth ysgolhaig.[[cite:bk3-lloyd-easter]] Bu Elfoddw fyw am fwy na deugain mlynedd wedyn, yn ddigon hir i weld y cyfrif newydd o’r Pasg wedi ei sefydlu yn eglwysi Cymru.[[cite:f20b-lloyd1-elfoddw]] Ychwanega’r Bywgraffiadur fod y stori iddo ddod yn esgob Bangor yn 755 yn gorffwys ar awdurdod diweddar, tra bo cofnod ei farw yn rhoi iddo ei wir deitl, prif esgob yng ngwlad Gwynedd.[[cite:pk-elfoddw-dwb]]",
        "## Llyfr y disgybl",
        "Y tyst gorau i ysgol Elfoddw yw’r llyfr a ysgrifennodd ei ddisgybl. Dengys Nennius, medd Lloyd, fod ei athro yn astudio gweithiau Beda, ysgolhaig mawr cyfrif amser.[[cite:bk3-lloyd-easter]] Mae Hanes y Brythoniaid yn galw ei awdur yn ddisgybl i Sant Elbotus, ac mae ei gyfrif o’r blynyddoedd yn rhedeg hyd bedwaredd flwyddyn y Brenin Mermenus, Merfyn Frych o Wynedd.[[cite:hb-giles]]",
        "Yn y llyfr hwn yr enwir beirdd cyntaf y Brythoniaid: Talhaearn Tad Awen, Neirin, Taliesin, Blwchfardd a Chian. Ac yma y mae Arthur yn ymladd yn erbyn y Saeson gyda holl frenhinoedd a lluoedd Prydain, mewn cyfres o frwydrau sy’n diweddu pan ddaeth at fryn Baddon.[[cite:hb-giles]]",
        "Felly cofnodwyd hanes y Brythoniaid, eu brenhinoedd, eu beirdd ac Arthur, yn y genhedlaeth ar ôl Elfoddw gan ŵr a oedd yn falch o’i alw ei hun yn ddisgybl i Elfoddw.[[cite:hb-giles]][[cite:pk-elfoddw-dwb]]",
        "## Yr Annales mewn un llyfr",
        "Daeth yr Annales Cambriae sy’n cofnodi Pasg Elfoddw i lawr i’r oesoedd wedyn mewn ffordd ryfeddol. Copïwyd y copi hynaf, yn Llawysgrif Harley 3859, o ddiwedd y ddegfed ganrif neu ddechrau’r unfed ganrif ar ddeg, i ganol llawysgrif o Nennius, heb deitl na rhagymadrodd.[[cite:ai-annales]]",
        "Rhoddwyd yr annales a’r achau Hen Gymraeg sy’n eu dilyn at ei gilydd yn barhad i Hanes y Brythoniaid, ac fe’u lluniwyd yn Nhyddewi a’u gorffen yn 954 neu 955.[[cite:bk3b-phillimore]] Felly cadwyd llyfr y disgybl a chofnod gwaith mawr yr athro gyda’i gilydd yn yr un tudalennau am fil o flynyddoedd.[[cite:ai-annales]]",
        "## Y flwyddyn wedi ei farw",
        "Mae Brut y Tywysogion yn cofnodi marw Elfoddw fel marw Elbod, archesgob Gwynedd, ac yn cofio’r flwyddyn a ddilynodd fel blwyddyn galed: ‘pan duawd y lleuat duw Nadolyc. Ac y lloscet Mynyw … Ac y bu uarwolyaeth ar yr anifeileit ar hyt ynys Prydein’.[[cite:b3b-brut-mynyw]]",
        "Ond parhaodd y newid a wnaethai. Cadwyd y Pasg a ddaeth ef i’r Brythoniaid drwy berswâd yn 768 yng Nghymru ar ei ôl, ac mae’r annales yn dal i’w enwi am hynny: Elfoddw, gwas Duw.[[cite:f20b-lloyd1-elfoddw]][[cite:g50-ac-elfoddw]]",
    ],
)

# ================================================================ Penmon raided (existing cites only)
ADD["battle:penmon971"] = dict(
    en=[
        "## An Age of Sea Raiders",
        "The raid on Penmon was one of many in a hard half-century for the holy places of Wales. Sir John Edward Lloyd found that between 950 and 1000 it was unusual for more than five years to pass without a Norse attack on some part of the country, and that Môn, Llŷn, Dyfed and the shores of the Severn suffered most.[[cite:b3d-lloyd1-norse]]",
        "The raiders came above all for the wealth of the churches. Holyhead was despoiled in 961, Tywyn in 963, Penmon in 971, Clynnog in 978, Mynyw, St Davids, in 982, 988 and 999, and Llanbadarn Fawr in 988; the sack of Aberffraw, the royal seat of Gwynedd, in 968, stands alone among them as an attack on a place that was not a great church.[[cite:b3d-lloyd1-norse]]",
        "The land was troubled from the east too. The Brut records that in the same years the Saxons, led by Alfryd, ravaged the kingdoms of the sons of Idwal, that Rhodri son of Idwal was slain, and that Aberffraw was laid waste.[[cite:b3c-brut-965]]",
        "## Seiriol and His Kin",
        "The house the raiders struck had royal roots. Seiriol was a son of Owain Danwyn ab Einion Yrth ap Cunedda Wledig, a second cousin of King Maelgwn Gwynedd and of the same age, and by the tradition of Môn a great friend of Saint Cybi. He is the chief saint of the district of Dindaethwy and of Penmaenmawr, and his feast in the earliest calendars is 1 February.[[cite:ps-seiriol]]",
        "His brother Einion, king of Llŷn, is remembered as the founder of the community at Penmon, over which, as the Iolo manuscripts tell it, he placed his brother Seiriol as head and gave it lands and property. The same Einion invited Cadfan from Tywyn and gave him Ynys Enlli, Bardsey, to be a refuge for the saints.[[cite:sp-einion-lbs]]",
        "Others of the old royal lines served at Penmon too. Nidan, son of Gwrfyw ab Pasgen ab Urien Rheged, was the confessor of the monastery and the founder of the church of Llanidan in Môn.[[cite:sp-nidan-lbs]]",
        "## The Priory and the Princes",
        "When Penmon rose again, the princes of Gwynedd were its friends. A charter of Llywelyn ab Iorwerth to the priory of Penmon was dated at Caernarfon in 1221.[[cite:ca-lewis]] In 1258 the prior of Penmon, with the prior of Beddgelert and the abbots of Bardsey and Aberconwy, witnessed the charter in which Llywelyn ap Gruffudd pledged his protection to Maredudd ap Rhys.[[cite:lg3-monastic-beddgelert]]",
        "## Penmon Stone",
        "In later centuries the name of Penmon went out across Wales in stone. Telford’s Menai Suspension Bridge, opened in 1826, has towers of grey marble from the Penmon quarries near Beaumaris.[[cite:g13-drewry-menai]] The piers of Robert Stephenson’s Britannia Bridge, opened in 1850, are of Penmon limestone.[[cite:g32-cadw-britannia]]",
        "And in February 1937 the Penmon transmitter opened, after a long campaign, and its opening was the beginning of the Welsh Region of the BBC.[[cite:g14-bbc-medhurst]] So the headland where Seiriol founded his house, and where the fleet of Maccus son of Harold came ashore, came in the end to carry the voice of Wales.[[cite:fin2-cadw-penmon]][[cite:g14-bbc-medhurst]]",
    ],
    cy=[
        "## Oes y môr-ladron",
        "Un o lawer mewn hanner canrif galed i fannau sanctaidd Cymru oedd yr ymosodiad ar Benmon. Canfu Syr John Edward Lloyd mai anarferol rhwng 950 a 1000 oedd i fwy na phum mlynedd fynd heibio heb ymosodiad gan y Llychlynwyr ar ryw ran o’r wlad, ac mai Môn, Llŷn, Dyfed a glannau Hafren a ddioddefodd fwyaf.[[cite:b3d-lloyd1-norse]]",
        "Deuai’r ysbeilwyr yn anad dim am gyfoeth yr eglwysi. Ysbeiliwyd Caergybi yn 961, Tywyn yn 963, Penmon yn 971, Clynnog yn 978, Mynyw, Tyddewi, yn 982, 988 a 999, a Llanbadarn Fawr yn 988; saif anrheithio Aberffraw, prif lys Gwynedd, yn 968, ar ei ben ei hun yn eu plith fel ymosodiad ar le nad oedd yn eglwys fawr.[[cite:b3d-lloyd1-norse]]",
        "Roedd y wlad dan drafferth o’r dwyrain hefyd. Cofnoda’r Brut i’r Saeson, dan arweiniad Alfryd, ddiffeithio teyrnasoedd meibion Idwal yn yr un blynyddoedd, i Rodri fab Idwal gael ei ladd, ac i Aberffraw gael ei diffeithio.[[cite:b3c-brut-965]]",
        "## Seiriol a’i dylwyth",
        "Roedd gwreiddiau brenhinol i’r tŷ a drawodd yr ysbeilwyr. Mab oedd Seiriol i Owain Danwyn ab Einion Yrth ap Cunedda Wledig, cyfyrder i’r Brenin Maelgwn Gwynedd ac o’r un oed ag ef, ac yn ôl traddodiad Môn yn gyfaill mawr i Sant Cybi. Ef yw prif sant cwmwd Dindaethwy a Phenmaenmawr, a’i ŵyl yn y calendrau cynharaf yw 1 Chwefror.[[cite:ps-seiriol]]",
        "Cofir ei frawd Einion, brenin Llŷn, fel sylfaenydd y gymuned ym Mhenmon, ac yn ôl llawysgrifau Iolo gosododd ei frawd Seiriol yn ben arni a rhoi iddi diroedd ac eiddo. Gwahoddodd yr un Einion Gadfan o Dywyn a rhoi iddo Ynys Enlli i fod yn lloches i’r saint.[[cite:sp-einion-lbs]]",
        "Gwasanaethai eraill o’r hen linachau brenhinol ym Mhenmon hefyd. Nidan, mab Gwrfyw ab Pasgen ab Urien Rheged, oedd periglor y fynachlog a sylfaenydd eglwys Llanidan ym Môn.[[cite:sp-nidan-lbs]]",
        "## Y priordy a’r tywysogion",
        "Pan gododd Penmon eto, tywysogion Gwynedd oedd ei chyfeillion. Dyddiwyd siarter Llywelyn ab Iorwerth i briordy Penmon yng Nghaernarfon yn 1221.[[cite:ca-lewis]] Yn 1258 bu prior Penmon, gyda phrior Beddgelert ac abadau Enlli ac Aberconwy, yn dyst i’r siarter lle’r addawodd Llywelyn ap Gruffudd ei nawdd i Faredudd ap Rhys.[[cite:lg3-monastic-beddgelert]]",
        "## Carreg Penmon",
        "Yn y canrifoedd wedyn aeth enw Penmon allan ar draws Cymru mewn carreg. Mae gan Bont Grog y Borth gan Telford, a agorwyd yn 1826, dyrau o farmor llwyd o chwareli Penmon ger Biwmares.[[cite:g13-drewry-menai]] Mae pileri Pont Britannia Robert Stephenson, a agorwyd yn 1850, o galchfaen Penmon.[[cite:g32-cadw-britannia]]",
        "Ac yn Chwefror 1937 agorodd trosglwyddydd Penmon, ar ôl ymgyrch hir, a’i agor oedd dechrau Rhanbarth Cymreig y BBC.[[cite:g14-bbc-medhurst]] Felly daeth y penrhyn lle y sefydlodd Seiriol ei dŷ, a lle y glaniodd llynges Maccus fab Harald, yn y diwedd i gario llais Cymru.[[cite:fin2-cadw-penmon]][[cite:g14-bbc-medhurst]]",
    ],
)

# ================================================================ Catraeth (existing cites only)
ADD["battle:catraeth"] = dict(
    en=[
        "## The Book of Aneirin",
        "The poem that keeps the men of Catraeth alive has come down in a single medieval book. Y Gododdin survives in only one medieval copy, the Book of Aneirin; in Sir Ifor Williams’s edition, Canu Aneirin of 1938, it is a poem of 1,257 lines in 103 stanzas, and beside it the book holds four shorter poems, the Gorchanau.[[cite:tb10-jarman-intro]]",
        "The book is believed to have been written about 1265, on 38 pages of animal skin, in the last decades of the independent rule of the princes of Wales. It is owned by Cardiff Council and kept at the National Library of Wales, and it was the last of the Four Ancient Books of Wales to be put online.[[cite:g07-bbc-aneirin]]",
        "Two scribes wrote it. The first set down the words ‘This is Y Gododdin. Aneirin sang it’, and copied eighty-eight stanzas. The second, working from an older text, added more, and much of his part is still in Old Welsh spelling.[[cite:tb10-jarman-ms]]",
        "## The Name of Arthur",
        "The Gododdin holds one of the great treasures of the history of the Britons. The earliest written reference to Arthur by name comes in this poem, where the warrior Gwawrddur is praised because he ‘fed black ravens on the wall of the fortress, although he was no Arthur’.[[cite:g07-echard-arthur]]",
        "So when the poet wished to give the highest praise a fighting man could earn, he measured him against Arthur, and found even a hero of Catraeth falling short of him.[[cite:g07-echard-arthur]]",
        "## From Din Eidyn to Wales",
        "How did a poem of the Old North reach Wales? Kenneth Jackson was sure that it was put together soon after the battle. After the land of Gododdin fell to the Northumbrians about 638, the poem was kept in Strathclyde, and it came into Wales both by word of mouth and, early in the ninth century, as a written text.[[cite:tb10-jarman-date]]",
        "The Irish annals record that fall: in 638 came ‘the besieging of Eten’, Din Eidyn.[[cite:ho-au638]] One stanza of the poem remembers a later victory of the Britons of Strathclyde, when Owain ap Beli killed Domnall Brecc at Strathcarron: ‘the head of Dyfnwal Frych, ravens gnawed it’.[[cite:b3a-gododdin-xcii]][[cite:r3b-wcd-owainbeli]]",
        "## The Poem Found Again",
        "For centuries the Book of Aneirin was known to few. In 1758 Lewis Morris wrote that he had Ieuan Fardd, Evan Evans, at his elbow, as happy as Alexander after a conquest, for he had found ‘an epic Poem in the British called Gododin’, equal, Morris thought, to the Iliad, the Aeneid or Paradise Lost.[[cite:tb10-jarman-fame]]",
        "Evan Evans printed ten stanzas with Latin translations in his Specimens of 1764, calling it perhaps the oldest poem in Europe after those of the Greeks and Romans. The text was printed in the Myvyrian Archaiology in 1801, and translations followed by Probert, Skene, Stephens and many others.[[cite:tb10-jarman-fame]]",
        "So the three hundred who rode from Din Eidyn to Catraeth were remembered through the long centuries in the Old North, in Wales and in a single book, until the scholars of the Cymry brought them out again for all the world to read.[[cite:tb10-jarman-date]][[cite:tb10-jarman-fame]]",
    ],
    cy=[
        "## Llyfr Aneirin",
        "Mewn un llyfr canoloesol y daeth y gerdd sy’n cadw gwŷr Catraeth yn fyw i lawr i’r oesoedd wedyn. Dim ond un copi canoloesol o’r Gododdin sydd ar glawr, Llyfr Aneirin; yn argraffiad Syr Ifor Williams, Canu Aneirin yn 1938, mae’n gerdd o 1,257 o linellau mewn 103 o benillion, ac wrth ei hochr mae’r llyfr yn cadw pedair cerdd fyrrach, y Gorchanau.[[cite:tb10-jarman-intro]]",
        "Credir i’r llyfr gael ei ysgrifennu tua 1265, ar 38 tudalen o groen anifail, yn negawdau olaf rheolaeth annibynnol tywysogion Cymru. Mae’n eiddo i Gyngor Caerdydd ac yn cael ei gadw yn Llyfrgell Genedlaethol Cymru, a hwn oedd yr olaf o Bedwar Llyfr Hynafol Cymru i’w roi ar-lein.[[cite:g07-bbc-aneirin]]",
        "Dau gopïydd a’i hysgrifennodd. Ysgrifennodd y cyntaf nodyn yn dweud mai hwn yw’r Gododdin ac mai Aneirin a’i canodd, a chopïo wyth deg wyth o benillion. Ychwanegodd yr ail, gan weithio o destun hŷn, ragor, ac mae llawer o’i ran ef yn dal mewn orgraff Hen Gymraeg.[[cite:tb10-jarman-ms]]",
        "## Enw Arthur",
        "Mae’r Gododdin yn cadw un o drysorau mawr hanes y Brythoniaid. Yn y gerdd hon y ceir y cyfeiriad ysgrifenedig cynharaf at Arthur wrth ei enw, lle y molir y rhyfelwr Gwawrddur am iddo fwydo brain duon ar fur y gaer, er nad Arthur ydoedd.[[cite:g07-echard-arthur]]",
        "Felly pan fynnai’r bardd roi’r clod uchaf a allai rhyfelwr ei ennill, mesurodd ef yn erbyn Arthur, a chael bod hyd yn oed arwr o Gatraeth yn brin ohono.[[cite:g07-echard-arthur]]",
        "## O Din Eidyn i Gymru",
        "Sut y cyrhaeddodd cerdd o’r Hen Ogledd Gymru? Roedd Kenneth Jackson yn sicr iddi gael ei llunio’n fuan ar ôl y frwydr. Ar ôl i wlad y Gododdin syrthio i’r Northumbriaid tua 638, cadwyd y gerdd yn Ystrad Clud, a daeth i Gymru ar lafar ac, yn gynnar yn y nawfed ganrif, fel testun ysgrifenedig.[[cite:tb10-jarman-date]]",
        "Mae’r annales Gwyddelig yn cofnodi’r cwymp hwnnw: yn 638 daeth gwarchae Eten, Din Eidyn.[[cite:ho-au638]] Mae un o benillion y gerdd yn cofio buddugoliaeth ddiweddarach gan Frythoniaid Ystrad Clud, pan laddodd Owain ap Beli Domnall Brecc yn Strathcarron: ‘A phen dyuynwal vrych brein ae knoyn’.[[cite:b3a-gododdin-xcii]][[cite:r3b-wcd-owainbeli]]",
        "## Ailddarganfod y gerdd",
        "Am ganrifoedd ychydig a wyddai am Lyfr Aneirin. Yn 1758 ysgrifennodd Lewis Morris fod Ieuan Fardd, Evan Evans, wrth ei benelin, mor hapus ag Alecsander ar ôl concwest, am iddo gael hyd i gerdd arwrol yn y Frythoneg o’r enw Gododin, cyfwerth, ym marn Morris, â’r Iliad, yr Aeneid neu Paradise Lost.[[cite:tb10-jarman-fame]]",
        "Argraffodd Evan Evans ddeg pennill gyda chyfieithiadau Lladin yn ei Specimens yn 1764, gan ei galw efallai’r gerdd hynaf yn Ewrop ar ôl rhai’r Groegiaid a’r Rhufeiniaid. Argraffwyd y testun yn y Myvyrian Archaiology yn 1801, a dilynodd cyfieithiadau gan Probert, Skene, Stephens a llawer eraill.[[cite:tb10-jarman-fame]]",
        "Felly cofiwyd y tri chant a farchogodd o Din Eidyn i Gatraeth drwy’r canrifoedd hir yn yr Hen Ogledd, yng Nghymru ac mewn un llyfr, nes i ysgolheigion y Cymry eu dwyn allan eto i’r byd i gyd eu darllen.[[cite:tb10-jarman-date]][[cite:tb10-jarman-fame]]",
    ],
)

# ================================================================ The Taff Vale Railway (existing cites only)
ADD["event:The Taff Vale Railway"] = dict(
    en=[
        "## A Town Made by the Line",
        "Of all the places along the Taff Vale Railway, none was changed more than the town where the first stone was laid. When Samuel Lewis wrote in 1849, Newbridge, on both banks of the Taff where it meets the Rhondda, had been an insignificant village in 1816, and it owed its growth entirely to the coal and minerals around it and to its place on the canal and the railway, midway between Merthyr and Cardiff.[[cite:t10t3-lewis-newbridge]]",
        "Lewis counted three road bridges there and a bridge for the Taff Vale railway, besides William Edwards’s famous single arch of 1756, which was then thought the largest stone arch in the world.[[cite:t10t3-lewis-newbridge]]",
        "Pontypridd Museum tells how, with the coming of the railway in 1841, the people of the town grew from about 3,000 to more than 32,000 by 1890. Until 1856 it was called Newbridge; then the postmaster, Charles Bassett, tired of letters meant for Newbridge in Monmouthshire, had the older Welsh name, Pontypridd, restored.[[cite:t10t3-ponty-museum]]",
        "The town’s chainworks of Brown Lenox, which came in 1818 and stayed until 2000, made chains used on the ships of the Royal Navy and by Brunel himself.[[cite:t10t3-ponty-museum]]",
        "## Up the Cynon Valley",
        "From the junction at Navigation the railway reached up the Cynon valley too. Mountain Ash was almost untouched by industry before 1850; the Taff Vale Railway opened a line there in 1846, and with the collieries the people of the place grew from 1,614 in 1841 to 11,463 in 1871.[[cite:ov-rj-rct]]",
        "The junction itself had many names. Where the Glamorganshire Canal, the Aberdare Canal and the Taff Vale Railway met, the place was known as Navigation, Y Basin and Aberdare Junction, and the name Abercynon came in only in 1893, when a public meeting was held to choose a lasting name.[[cite:g09-rct-abercynon]]",
        "## Too Much Coal for One Line",
        "Success brought its own troubles. Between 1870 and 1880 the coal shipped through Cardiff nearly doubled, more and more of it from the Rhondda, but the coal staithes at Cardiff and Penarth rose only from 62 to 66, and trains were often kept waiting at the docks.[[cite:g21-bbc-legacies-barry]]",
        "The Rhondda coal owners quarrelled with the Taff Vale Railway and the Bute docks over charges and delays, and when in 1882 the Bute Trustees proposed an extra penny a ton, they resolved to build a dock and a railway of their own, led by David Davies of Llandinam.[[cite:g21-bbc-legacies-barry]]",
        "Their dock at Barry opened in 1889, and by 1913 it was sending out 11 million tons of coal.[[cite:g08-museum-ddavies]] So the railway that Josiah John Guest promoted and Brunel built, to carry the iron of Merthyr down to the sea, had grown so busy with the coal of the valleys that it called a rival port into being.[[cite:g41-dwb-guest]][[cite:g21-bbc-legacies-barry]]",
    ],
    cy=[
        "## Tref a wnaed gan y lein",
        "O’r holl leoedd ar hyd Rheilffordd Dyffryn Taf, ni newidiwyd yr un yn fwy na’r dref lle y gosodwyd y garreg gyntaf. Pan ysgrifennodd Samuel Lewis yn 1849, pentref dinod oedd Newbridge yn 1816, ar ddwy lan Taf lle mae’n cwrdd â Rhondda, ac roedd yn ddyledus am ei dwf yn llwyr i’r glo a’r mwynau o’i chwmpas ac i’w lle ar y gamlas a’r rheilffordd, hanner ffordd rhwng Merthyr a Chaerdydd.[[cite:t10t3-lewis-newbridge]]",
        "Cyfrifodd Lewis dair pont ffordd yno a phont i reilffordd Dyffryn Taf, heblaw bwa sengl enwog William Edwards o 1756, y credid bryd hynny mai hwn oedd y bwa carreg mwyaf yn y byd.[[cite:t10t3-lewis-newbridge]]",
        "Mae Amgueddfa Pontypridd yn adrodd sut y tyfodd poblogaeth y dref, gyda dyfodiad y rheilffordd yn 1841, o tua 3,000 i fwy na 32,000 erbyn 1890. Hyd 1856 Newbridge oedd ei henw; yna adferodd y postfeistr, Charles Bassett, wedi blino ar lythyrau a fwriadwyd i Newbridge yn Sir Fynwy, yr hen enw Cymraeg, Pontypridd.[[cite:t10t3-ponty-museum]]",
        "Gwnâi gwaith cadwyni Brown Lenox yn y dref, a ddaeth yn 1818 ac a arhosodd hyd 2000, gadwyni a ddefnyddid ar longau’r Llynges Frenhinol a chan Brunel ei hun.[[cite:t10t3-ponty-museum]]",
        "## I fyny Cwm Cynon",
        "O’r gyffordd yn Navigation estynnodd y rheilffordd i fyny Cwm Cynon hefyd. Prin y cyffyrddodd diwydiant ag Aberpennar cyn 1850; agorodd Rheilffordd Dyffryn Taf lein yno yn 1846, a chyda’r glofeydd tyfodd poblogaeth y lle o 1,614 yn 1841 i 11,463 yn 1871.[[cite:ov-rj-rct]]",
        "Roedd gan y gyffordd ei hun lawer o enwau. Lle y cyfarfu Camlas Morgannwg, Camlas Aberdâr a Rheilffordd Dyffryn Taf, adwaenid y lle fel Navigation, Y Basin ac Aberdare Junction, a dim ond yn 1893 y daeth yr enw Abercynon, pan gynhaliwyd cyfarfod cyhoeddus i ddewis enw parhaol.[[cite:g09-rct-abercynon]]",
        "## Gormod o lo i un lein",
        "Daeth llwyddiant â’i drafferthion ei hun. Rhwng 1870 a 1880 bu bron i’r glo a allforiwyd drwy Gaerdydd ddyblu, a mwy a mwy ohono o’r Rhondda, ond dim ond o 62 i 66 y cododd nifer y glanfeydd glo yng Nghaerdydd a Phenarth, a chedwid trenau’n aml yn aros wrth y dociau.[[cite:g21-bbc-legacies-barry]]",
        "Bu perchnogion glo’r Rhondda yn ffraeo â Rheilffordd Dyffryn Taf a dociau Bute dros brisiau ac oedi, a phan gynigiodd Ymddiriedolwyr Bute yn 1882 geiniog ychwanegol y dunnell, penderfynasant godi doc a rheilffordd eu hunain, dan arweiniad David Davies o Landinam.[[cite:g21-bbc-legacies-barry]]",
        "Agorodd eu doc yn y Barri yn 1889, ac erbyn 1913 roedd yn allforio 11 miliwn tunnell o lo.[[cite:g08-museum-ddavies]] Felly roedd y rheilffordd a hyrwyddodd Josiah John Guest ac a gododd Brunel, i gario haearn Merthyr i lawr i’r môr, wedi mynd mor brysur gyda glo’r cymoedd nes iddi alw porthladd cystadleuol i fod.[[cite:g41-dwb-guest]][[cite:g21-bbc-legacies-barry]]",
    ],
)

# ================================================================ Rhyd-y-groes (existing cites only)
ADD["battle:rhydygroes"] = dict(
    en=[
        "## The Court at Rhuddlan",
        "The young king who won at Rhyd-y-groes had grown up in his father’s court far to the north, by the river Clwyd. Samuel Lewis recorded that in 1015 Llywelyn ap Seisyll built a fortress and palace at Rhuddlan and made it his chief home, and that it remained the home of his son Gruffudd ap Llywelyn.[[cite:t3a-lewis-rhuddlan]]",
        "So important was the place that after Gruffudd’s day the Normans chose the same spot. At King William’s command a castle was raised there in 1073 by Robert of Rhuddlan, on the site of Gruffudd’s stronghold.[[cite:g11-lloyd-north]]",
        "## Pencader, 1041",
        "The victory on the Severn opened the way south. Gruffudd drove Hywel ab Edwin out of Deheubarth, and when Hywel came back two years later, Gruffudd beat him again at the battle of Pencader.[[cite:g06-dwb-gruffudd]] Pencader lies near the place where the three old lands of Dyfed, Ceredigion and Ystrad Tywi meet.[[cite:t3e-lloyd-pencader-1146]]",
        "## King of All Wales from End to End",
        "From the ford of the cross Gruffudd went on to win a kingdom such as no Welsh king had held before. The Dictionary of Welsh Biography notes that the Book of Llandaf calls him ‘king of all Wales from end to end’, and that the historian Thomas Jones spoke of his ‘valour and boldness’.[[cite:k3-gruffudd-dwb]]",
        "Jones dates to early 1052 a raid into Herefordshire in which Gruffudd beat a joined force of Saxons and Normans near Leominster.[[cite:k3-gruffudd-dwb]] In 1055 Ælfgar, an English earl who had been outlawed, won a fleet in Ireland from Diarmait mac Máel na mBó, king of Leinster, and made an alliance with Gruffudd.[[cite:k3-gruffudd-dwb]] By 1057, in the words of one history, he had united the whole of Wales under his rule and won back wide lands east of Offa’s Dyke that had long been lost to the Cymry.[[cite:g11-bbc-unity]]",
        "Domesday Book records that King Edward granted him all the land beyond the Dee, and perhaps land east of Offa’s Dyke as far as Hereford, where he settled Welsh people.[[cite:k3-gruffudd-dwb]]",
        "## His Brothers After Him",
        "When Gruffudd fell in 1063, his lands passed to his half-brothers. His mother Angharad, daughter of King Maredudd and widow of Llywelyn ap Seisyll, had married again, to Cynfyn ap Gwerstan, and so Bleddyn and Rhiwallon ap Cynfyn were Gruffudd’s brothers on their mother’s side.[[cite:g11-lloyd-north]]",
        "In time the sons of Bleddyn ap Cynfyn ruled Powys, and they were the rivals whom Rhys ap Tewdwr had to face in 1088.[[cite:f25c-lloyd2-1088]] So the victory of 1039 at the ford near Welshpool began not only the reign of the king of all Wales, but a story of the house of Powys that ran on long after him.[[cite:g06-dwb-gruffudd]][[cite:g11-lloyd-north]]",
    ],
    cy=[
        "## Y llys yn Rhuddlan",
        "Roedd y brenin ifanc a enillodd yn Rhyd-y-groes wedi ei fagu yn llys ei dad ymhell i’r gogledd, ar lan afon Clwyd. Cofnododd Samuel Lewis i Lywelyn ap Seisyll godi caer a phalas yn Rhuddlan yn 1015 a’i wneud yn brif gartref iddo, ac iddo aros yn gartref i’w fab Gruffudd ap Llywelyn.[[cite:t3a-lewis-rhuddlan]]",
        "Mor bwysig oedd y lle nes i’r Normaniaid ddewis yr un fan ar ôl dyddiau Gruffudd. Ar orchymyn y Brenin Gwilym codwyd castell yno yn 1073 gan Robert o Ruddlan, ar safle cadarnle Gruffudd.[[cite:g11-lloyd-north]]",
        "## Pencader, 1041",
        "Agorodd y fuddugoliaeth ar yr Hafren y ffordd tua’r de. Gyrrodd Gruffudd Hywel ab Edwin allan o Ddeheubarth, a phan ddaeth Hywel yn ôl ddwy flynedd yn ddiweddarach, trechodd Gruffudd ef eto ym mrwydr Pencader.[[cite:g06-dwb-gruffudd]] Saif Pencader ger y fan lle mae tair hen wlad Dyfed, Ceredigion ac Ystrad Tywi yn cyfarfod.[[cite:t3e-lloyd-pencader-1146]]",
        "## Brenin Cymru gyfan o ben bwy gilydd",
        "O ryd y groes aeth Gruffudd ymlaen i ennill teyrnas na fu gan unrhyw frenin Cymreig o’i flaen. Noda’r Bywgraffiadur fod Llyfr Llandaf yn ei alw’n ‘frenin Cymru gyfan o ben bwy gilydd’, a bod yr hanesydd Thomas Jones yn sôn am ei ‘wroldeb a’i hyfdra’.[[cite:k3-gruffudd-dwb]]",
        "Mae Jones yn dyddio i ddechrau 1052 gyrch i Swydd Henffordd pan drechodd Gruffudd lu o Saeson a Normaniaid ynghyd ger Llanllieni.[[cite:k3-gruffudd-dwb]] Yn 1055 enillodd Ælfgar, iarll o Sais a alltudiwyd, lynges yn Iwerddon gan Diarmait mac Máel na mBó, brenin Leinster, a gwneud cynghrair â Gruffudd.[[cite:k3-gruffudd-dwb]] Erbyn 1057, yng ngeiriau un hanes, roedd wedi uno Cymru gyfan dan ei reolaeth ac ennill yn ôl diroedd eang i’r dwyrain o Glawdd Offa a gollasai’r Cymry ers tro.[[cite:g11-bbc-unity]]",
        "Mae Llyfr Domesday yn cofnodi i’r Brenin Edward roi iddo’r holl dir y tu hwnt i afon Dyfrdwy, ac efallai dir i’r dwyrain o Glawdd Offa hyd at Henffordd, lle y gosododd bobl o Gymru.[[cite:k3-gruffudd-dwb]]",
        "## Ei frodyr ar ei ôl",
        "Pan syrthiodd Gruffudd yn 1063, aeth ei diroedd i’w hanner brodyr. Roedd ei fam Angharad, merch y Brenin Maredudd a gweddw Llywelyn ap Seisyll, wedi priodi eto, â Chynfyn ap Gwerstan, ac felly roedd Bleddyn a Rhiwallon ap Cynfyn yn frodyr i Ruffudd o du eu mam.[[cite:g11-lloyd-north]]",
        "Ymhen amser meibion Bleddyn ap Cynfyn a reolai Bowys, a hwy oedd y gwrthwynebwyr y bu’n rhaid i Rys ap Tewdwr eu hwynebu yn 1088.[[cite:f25c-lloyd2-1088]] Felly dechreuodd buddugoliaeth 1039 wrth y rhyd ger y Trallwng nid yn unig deyrnasiad brenin Cymru gyfan, ond stori am dŷ Powys a barhaodd ymhell ar ei ôl.[[cite:g06-dwb-gruffudd]][[cite:g11-lloyd-north]]",
    ],
)

# ================================================================ sources: Cardiff’s first dock
_c("f25c-lewis-cardiff", ("Lewis 1849", "Lewis 1849"), "Cardiff (Capel-Callwen – Cardiff, pp. 150–158)", _LEWIS,
   ("An act of 1830, amended in 1833, for the Bute Ship Canal at the sole expense of the late Marquess of Bute; opened in October "
    "1839; an outer basin of about an acre and a half entered by sea gates 45 feet wide, for vessels of 1,200 tons; the entrance "
    "lock 152 feet long and 36 wide, for ships of 600 tons; the ship canal above 1,400 yards long, 200 feet wide and 19 feet deep, "
    "its quay walls coped with great blocks of tooled granite; about £250,000 spent to May 1840, besides the land, stone, lime and "
    "piles, all the marquess’s own; a branch of the Taff Vale railroad down to the basin; trade improved beyond all expectation, "
    "the harbour now by far the most accessible in the Bristol Channel, much used by American ships; in 1839 the Glamorganshire "
    "canal brought down 132,781 tons of iron and 211,214 of coal; in 1843 exports were worth £1,143,690 (iron £843,690, tin-plates "
    "£160,000, coal £140,000); in 1845, 222,491 tons of iron and 626,443 of coal were shipped, 70,085 tons of iron and 353,890 of "
    "coal from the docks; the marquess, to whose munificence and public spirit the town largely owed its prosperity, died at "
    "Cardiff on 18 March 1848, leaving an infant son; on 23 March nearly all the town turned out for his funeral procession from "
    "the castle to the water-side, a mile and a half long, with thousands from Merthyr, Newbridge, Cowbridge, Bridgend and Newport; "
    "his body was taken by steam-packet for burial at Kirtling in Cambridgeshire; he had also given to the town’s library, to the "
    "rebuilding of St Mary’s church, opened in 1843, and to its schools.",
    "Deddf 1830, a ddiwygiwyd yn 1833, ar gyfer Camlas Longau Bute ar draul Ardalydd Bute yn unig; agorwyd ym mis Hydref 1839; "
    "basn allanol o ryw erw a hanner a gatiau môr 45 troedfedd o led, i longau 1,200 tunnell; y loc mynediad 152 troedfedd o hyd a "
    "36 o led, i longau 600 tunnell; y gamlas longau dros 1,400 llath o hyd, 200 troedfedd o led a 19 troedfedd o ddyfnder, a’i "
    "muriau cei wedi eu capio â blociau mawr o wenithfaen nadd; tua £250,000 wedi ei wario hyd Fai 1840, heblaw’r tir, y garreg, "
    "y calch a’r pyst, a oedd i gyd yn eiddo’r ardalydd; cangen o reilffordd Dyffryn Taf i lawr at y basn; gwellodd masnach y tu "
    "hwnt i bob disgwyl, a’r harbwr bellach yn hawsaf o bell ffordd i’w gyrraedd ym Môr Hafren, a llongau America’n ei ddefnyddio’n "
    "fawr; yn 1839 daeth camlas Morgannwg â 132,781 tunnell o haearn a 211,214 o lo i lawr; yn 1843 roedd yr allforion yn werth "
    "£1,143,690; yn 1845 allforiwyd 222,491 tunnell o haearn a 626,443 o lo; bu farw’r ardalydd yng Nghaerdydd ar 18 Mawrth 1848, "
    "gan adael mab bychan; ar 23 Mawrth daeth bron yr holl dref allan i’w orymdaith angladd o’r castell i lan y dŵr, milltir a "
    "hanner o hyd, gyda miloedd o Ferthyr, Pontypridd, y Bont-faen, Pen-y-bont a Chasnewydd; aed â’i gorff ar long ager i’w gladdu "
    "yn Kirtling yn Swydd Gaergrawnt; roedd hefyd wedi rhoi i lyfrgell y dref, at ailgodi eglwys y Santes Fair, a agorwyd yn 1843, "
    "ac i’w hysgolion."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp150-158")

ADD["event:Cardiff’s first dock"] = dict(
    en=[
        "## The Bute Ship Canal",
        "Samuel Lewis, writing ten years after it opened, described the marquess’s great work in detail. An act of parliament was won in 1830, and amended in 1833, for building the Bute Ship Canal at the sole expense of the Marquess of Bute, and it was finished and opened in October 1839.[[cite:f25c-lewis-cardiff]]",
        "Ships came in through sea gates forty-five feet wide into an outer basin of about an acre and a half, which could take vessels of 1,200 tons. From there a lock 152 feet long and 36 wide, for ships of 600 tons, led into the ship canal itself, which ran towards the town for more than 1,400 yards, 200 feet wide and 19 feet deep, its quay walls coped with great blocks of tooled granite.[[cite:f25c-lewis-cardiff]]",
        "Up to May 1840 the marquess had spent about £250,000 on it, besides the land and the stone, lime and timber piles, which were all his own. A branch of the Taff Vale railway was soon laid down to the eastern side of the basin, for loading and unloading cargoes.[[cite:f25c-lewis-cardiff]]",
        "## The Trade of the Port",
        "Lewis wrote that the benefits of the dock were felt far and wide. Trade had improved beyond all expectation, and the harbour was now by far the easiest to reach and the most convenient in the Bristol Channel, and it was much used by American ships.[[cite:f25c-lewis-cardiff]]",
        "The figures show how fast it grew. In 1839 the Glamorganshire Canal brought down to the port 132,781 tons of iron and 211,214 tons of coal. In 1843 the exports of Cardiff were worth £1,143,690, most of it in iron, with tin-plates and coal. By 1845, 222,491 tons of iron and 626,443 tons of coal were shipped, and the new dock already handled more of the coal than the old canal.[[cite:f25c-lewis-cardiff]]",
        "## A Town in Mourning",
        "The marquess did not live to see the great age of coal. He died at Cardiff on 18 March 1848, leaving an infant son, and Lewis wrote that the town owed its prosperity in great measure to his generosity and public spirit. He had given to the town’s library, to the rebuilding of St Mary’s church, opened in 1843, and to its schools.[[cite:f25c-lewis-cardiff]]",
        "On 23 March nearly all the people of Cardiff left their houses to join or watch his funeral procession from the castle to the water’s edge. It stretched for a mile and a half, and thousands came from Merthyr, Newbridge, Cowbridge, Bridgend and Newport, before his body was taken by steam packet to be buried at Kirtling in Cambridgeshire.[[cite:f25c-lewis-cardiff]]",
        "So the man who built the first dock was mourned by the whole of the south-east, and the West Bute Dock he left behind became the first link in the chain of docks that made Cardiff the coal port of the world.[[cite:f25c-lewis-cardiff]][[cite:g22-mw-cardiffport]]",
    ],
    cy=[
        "## Camlas Longau Bute",
        "Disgrifiodd Samuel Lewis, yn ysgrifennu ddeng mlynedd ar ôl ei hagor, waith mawr yr ardalydd yn fanwl. Enillwyd deddf seneddol yn 1830, a’i diwygio yn 1833, i godi Camlas Longau Bute ar draul Ardalydd Bute yn unig, a gorffennwyd a’i hagor ym mis Hydref 1839.[[cite:f25c-lewis-cardiff]]",
        "Deuai llongau i mewn drwy gatiau môr pedwar deg pum troedfedd o led i fasn allanol o ryw erw a hanner, a allai dderbyn llongau 1,200 tunnell. Oddi yno arweiniai loc 152 troedfedd o hyd a 36 o led, i longau 600 tunnell, i mewn i’r gamlas longau ei hun, a redai tua’r dref am fwy na 1,400 llath, 200 troedfedd o led a 19 troedfedd o ddyfnder, a’i muriau cei wedi eu capio â blociau mawr o wenithfaen nadd.[[cite:f25c-lewis-cardiff]]",
        "Hyd Fai 1840 roedd yr ardalydd wedi gwario tua £250,000 arni, heblaw’r tir a’r garreg, y calch a’r pyst pren, a oedd i gyd yn eiddo iddo ef. Buan y gosodwyd cangen o reilffordd Dyffryn Taf i lawr at ochr ddwyreiniol y basn, i lwytho a dadlwytho cargo.[[cite:f25c-lewis-cardiff]]",
        "## Masnach y porthladd",
        "Ysgrifennodd Lewis fod manteision y doc i’w teimlo ymhell ac agos. Roedd masnach wedi gwella y tu hwnt i bob disgwyl, a’r harbwr bellach o bell ffordd yr hawsaf i’w gyrraedd a’r mwyaf cyfleus ym Môr Hafren, ac roedd llongau America’n ei ddefnyddio’n fawr.[[cite:f25c-lewis-cardiff]]",
        "Dengys y ffigurau mor gyflym y tyfodd. Yn 1839 daeth Camlas Morgannwg â 132,781 tunnell o haearn a 211,214 tunnell o lo i lawr i’r porthladd. Yn 1843 roedd allforion Caerdydd yn werth £1,143,690, y rhan fwyaf mewn haearn, gyda thunplat a glo. Erbyn 1845 allforiwyd 222,491 tunnell o haearn a 626,443 tunnell o lo, ac roedd y doc newydd eisoes yn trin mwy o’r glo na’r hen gamlas.[[cite:f25c-lewis-cardiff]]",
        "## Tref mewn galar",
        "Ni fu’r ardalydd fyw i weld oes fawr y glo. Bu farw yng Nghaerdydd ar 18 Mawrth 1848, gan adael mab bychan, ac ysgrifennodd Lewis fod y dref yn ddyledus am ei ffyniant i raddau helaeth i’w haelioni a’i ysbryd cyhoeddus. Roedd wedi rhoi i lyfrgell y dref, at ailgodi eglwys y Santes Fair, a agorwyd yn 1843, ac i’w hysgolion.[[cite:f25c-lewis-cardiff]]",
        "Ar 23 Mawrth gadawodd bron holl bobl Caerdydd eu tai i ymuno yn ei orymdaith angladd o’r castell i lan y dŵr neu i’w gwylio. Ymestynnai am filltir a hanner, a daeth miloedd o Ferthyr, Pontypridd, y Bont-faen, Pen-y-bont a Chasnewydd, cyn i’w gorff gael ei gludo ar long ager i’w gladdu yn Kirtling yn Swydd Gaergrawnt.[[cite:f25c-lewis-cardiff]]",
        "Felly galarwyd am y gŵr a gododd y doc cyntaf gan holl dde-ddwyrain Cymru, a daeth Doc Gorllewinol Bute a adawodd ar ei ôl yn ddolen gyntaf y gadwyn o ddociau a wnaeth Gaerdydd yn borthladd glo’r byd.[[cite:f25c-lewis-cardiff]][[cite:g22-mw-cardiffport]]",
    ],
)

# ================================================================ sources: Llanidloes
_c("f25c-lewis-llanidloes", ("Lewis 1849", "Lewis 1849"), "Llanidloes (Llangybi – Llaniestyn, pp. 56–69)", _LEWIS,
   ("A borough, market town and parish of 4,261 people, 2,742 in the borough; the Severn rises in the parish and the town stands "
    "on its south bank; flannel made from a very early period, sixty years before the only place in the county where it was made, "
    "carried by packhorses to Welshpool market, since outrivalled by Newtown; six carding mills, eighteen fulling mills and nearly "
    "35,000 spindles employing well over 2,000 hands; spinning and weaving once done in houses and cottages, now mostly in eight or "
    "nine factories; about 300 pieces of flannel of about 150 yards each sent every fortnight to Newtown market; the first charter "
    "from John de Charlton, lord of Powys, in the 18th year of Edward III, the last from John Tiptoft in the 26th of Henry VI; made "
    "a contributory borough to Montgomery in the 27th of Henry VIII, disfranchised by a vote of the Commons in 1728 with Llanfyllin "
    "and Welshpool, and its franchise restored by the Reform Act of 1832; the church of St Idloes, with a carved oak roof of "
    "cherubim holding shields, by tradition brought from the abbey of Cwm Hir, one shield dated 1542; Pumlumon, ‘the five-peaked "
    "mountain’, partly in the parish, 2,463 feet high, usually climbed from here.",
    "Bwrdeistref, tref farchnad a phlwyf o 4,261 o bobl, 2,742 yn y fwrdeistref; mae Hafren yn tarddu yn y plwyf a saif y dref ar ei "
    "glan ddeheuol; gwnaed gwlanen yno o gyfnod cynnar iawn, ac am drigain mlynedd cyn hynny dyma’r unig le yn y sir lle y’i gwneid, "
    "a’i chario ar bynfeirch i farchnad y Trallwng, nes i’r Drenewydd ragori arni; chwe melin gardio, deunaw pandy a bron 35,000 o "
    "werthydau yn cyflogi ymhell dros 2,000; gwneid y nyddu a’r gwehyddu gynt mewn tai a bythynnod, bellach yn bennaf mewn wyth neu naw "
    "ffatri; tua 300 darn o wlanen o ryw 150 llath yr un yn mynd bob pythefnos i farchnad y Drenewydd; y siarter gyntaf gan John de "
    "Charlton, arglwydd Powys, ym mlwyddyn 18 Edward III, a’r olaf gan John Tiptoft ym mlwyddyn 26 Harri VI; yn fwrdeistref gyfrannol i "
    "Drefaldwyn o flwyddyn 27 Harri VIII, collodd ei phleidlais drwy bleidlais Tŷ’r Cyffredin yn 1728 gyda Llanfyllin a’r Trallwng, "
    "a’i chael yn ôl drwy Ddeddf Diwygio 1832; eglwys Sant Idloes, a’i nenfwd derw cerfiedig o gerwbiaid yn dal tarianau, a ddaeth yn ôl "
    "traddodiad o abaty Cwm-hir, un darian yn dwyn y dyddiad 1542; Pumlumon, ‘y mynydd pum copa’, yn rhannol yn y plwyf, 2,463 troedfedd "
    "o uchder, a ddringir fel arfer o’r fan hon."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp56-69")

ADD["battle:llanidloes"] = dict(
    en=[
        "## The Flannel Town",
        "Ten years after the rising, Samuel Lewis described the town whose people had stood up for the Charter. Llanidloes then had 4,261 people in the parish, 2,742 of them in the borough, on the south bank of the Severn, which rises within the parish.[[cite:f25c-lewis-llanidloes]]",
        "Flannel had been made there from very early times. Sixty years before Lewis wrote, Llanidloes was the only place in Montgomeryshire where it was made, and the cloth was carried by packhorses to the market at Welshpool. Newtown had since outdone it, but the trade at Llanidloes had gone on growing, with six carding mills, eighteen fulling mills and nearly 35,000 spindles, giving work to well over two thousand people.[[cite:f25c-lewis-llanidloes]]",
        "The way of working had changed too. All the spinning and weaving had once been done in private houses and cottages, but by then most of it was done in eight or nine factories, and about three hundred pieces of flannel, each some 150 yards long, went every fortnight to the market at Newtown.[[cite:f25c-lewis-llanidloes]] It was among these workers, moving from the cottage loom to the factory, that the call for the Charter was heard.[[cite:f25c-lewis-llanidloes]]",
        "## An Old Borough and Its Vote",
        "The question of the vote had a long history in Llanidloes. The town had its first charter from John de Charlton, lord of Powys, in the reign of Edward III, and its last from John Tiptoft in the reign of Henry VI.[[cite:f25c-lewis-llanidloes]]",
        "Under Henry VIII it was made one of the boroughs that shared in electing the member for Montgomery, but in 1728 a vote of the House of Commons took the right away from Llanidloes, Llanfyllin and Welshpool, and only the Reform Act of 1832 gave it back.[[cite:f25c-lewis-llanidloes]] So when the Chartists of 1839 asked for the vote for every man, the people of Llanidloes knew well how easily a right to vote could be given and taken away.[[cite:f25c-lewis-llanidloes]]",
        "## The Church of St Idloes",
        "At the heart of the town stands the church of Idloes. Its nave has a roof of carved oak, with cherubim holding shields charged with coats of arms, and tradition says that it was brought from the abbey of Cwm Hir in Radnorshire; one of the shields bears the date 1542, the time when that abbey was dissolved.[[cite:f25c-lewis-llanidloes]]",
        "So the roof that shelters the people of Llanidloes came, by tradition, from the abbey where the body of Llywelyn ap Gruffudd, the last prince, had been laid to rest.[[cite:f25c-lewis-llanidloes]][[cite:f25c-lloyd2-1282]]",
        "## Below Pumlumon",
        "Above the town rises Pumlumon, ‘the five-peaked mountain’, partly within the parish, 2,463 feet high, and the climb to its summit was usually made from Llanidloes.[[cite:f25c-lewis-llanidloes]] From those hills the Severn runs down past the flannel town, the first on its banks, towards Newtown, Welshpool and England, the same road along which the cause of reform had come to mid Wales, and along which the people of Llanidloes sent back their answer in 1839.[[cite:f25c-lewis-llanidloes]]",
    ],
    cy=[
        "## Tref y wlanen",
        "Ddeng mlynedd ar ôl y codiad, disgrifiodd Samuel Lewis y dref y safodd ei phobl dros y Siartr. Roedd gan Lanidloes bryd hynny 4,261 o bobl yn y plwyf, 2,742 ohonynt yn y fwrdeistref, ar lan ddeheuol Hafren, sy’n tarddu yn y plwyf.[[cite:f25c-lewis-llanidloes]]",
        "Gwnaed gwlanen yno er yn gynnar iawn. Drigain mlynedd cyn i Lewis ysgrifennu, Llanidloes oedd yr unig le yn Sir Drefaldwyn lle y’i gwneid, a chludid y brethyn ar bynfeirch i farchnad y Trallwng. Roedd y Drenewydd wedi rhagori arni ers hynny, ond roedd y fasnach yn Llanidloes wedi dal i dyfu, gyda chwe melin gardio, deunaw pandy a bron 35,000 o werthydau, yn rhoi gwaith i ymhell dros ddwy fil o bobl.[[cite:f25c-lewis-llanidloes]]",
        "Roedd y dull o weithio wedi newid hefyd. Gynt gwneid yr holl nyddu a gwehyddu mewn tai a bythynnod, ond erbyn hynny gwneid y rhan fwyaf mewn wyth neu naw ffatri, ac âi tua thri chant o ddarnau o wlanen, pob un tua 150 llath o hyd, bob pythefnos i farchnad y Drenewydd.[[cite:f25c-lewis-llanidloes]] Ymhlith y gweithwyr hyn, a oedd yn symud o wŷdd y bwthyn i’r ffatri, y clywyd galwad y Siartr.[[cite:f25c-lewis-llanidloes]]",
        "## Hen fwrdeistref a’i phleidlais",
        "Roedd gan gwestiwn y bleidlais hanes hir yn Llanidloes. Cafodd y dref ei siarter gyntaf gan John de Charlton, arglwydd Powys, yn nheyrnasiad Edward III, a’i olaf gan John Tiptoft yn nheyrnasiad Harri VI.[[cite:f25c-lewis-llanidloes]]",
        "Dan Harri VIII fe’i gwnaed yn un o’r bwrdeistrefi a rannai yn ethol yr aelod dros Drefaldwyn, ond yn 1728 tynnodd pleidlais yn Nhŷ’r Cyffredin yr hawl oddi ar Lanidloes, Llanfyllin a’r Trallwng, a dim ond Deddf Diwygio 1832 a’i rhoes yn ôl.[[cite:f25c-lewis-llanidloes]] Felly pan ofynnodd Siartwyr 1839 am bleidlais i bob dyn, gwyddai pobl Llanidloes yn dda mor hawdd y gellid rhoi hawl i bleidleisio a’i chymryd ymaith.[[cite:f25c-lewis-llanidloes]]",
        "## Eglwys Sant Idloes",
        "Yng nghanol y dref saif eglwys Idloes. Mae gan ei chorff nenfwd o dderw cerfiedig, gyda cherwbiaid yn dal tarianau ac arfbeisiau arnynt, a dywed traddodiad iddo gael ei ddwyn o abaty Cwm-hir yn Sir Faesyfed; mae un o’r tarianau’n dwyn y dyddiad 1542, adeg diddymu’r abaty hwnnw.[[cite:f25c-lewis-llanidloes]]",
        "Felly daeth y to sy’n cysgodi pobl Llanidloes, yn ôl traddodiad, o’r abaty lle y rhoddwyd corff Llywelyn ap Gruffudd, y tywysog olaf, i orffwys.[[cite:f25c-lewis-llanidloes]][[cite:f25c-lloyd2-1282]]",
        "## Dan Bumlumon",
        "Uwchben y dref cyfyd Pumlumon, ‘y mynydd pum copa’, yn rhannol yn y plwyf, 2,463 troedfedd o uchder, ac o Lanidloes y dringid i’w gopa fel arfer.[[cite:f25c-lewis-llanidloes]] O’r bryniau hynny rhed Hafren i lawr heibio i dref y wlanen, y gyntaf ar ei glannau, tua’r Drenewydd, y Trallwng a Lloegr, yr un ffordd ag y daeth achos diwygio i ganolbarth Cymru, a’r ffordd y danfonodd pobl Llanidloes eu hateb yn ôl ar ei hyd yn 1839.[[cite:f25c-lewis-llanidloes]]",
    ],
)

ADD["event:Grand Slam"] = dict(
    en=[
        "## Twenty-Seven Years of Waiting",
        "When those players spoke of twenty-seven years, they were looking back to a long and proud line. Wales had first done it in 1908, and that year was like no other. The opening match was played on a fog-laden Bristol City ground, where 25,000 people caught only glimpses of the action as Wales beat England 28–18. Scotland were beaten 6–5 at St Helen’s in Swansea, after a Scottish try was ruled out in the final minute. France, in their first ever match against Wales, lost 36–4 at the Arms Park, with Reggie Gibbs scoring four tries. In Belfast the score stood at 5–5 late in the game before Gibbs and Johnnie Williams won it 11–5. Wales had a different captain in each of the four matches: Arthur Harding, George Travers, Teddy Morgan and Bert Winfield.[[cite:g22-wru-gs]]",
        "More followed in 1909, under Billy Trew, and in 1911, three Grand Slams in four seasons. Then came the Slams of 1950 and 1952, and then the great side of the 1970s.[[cite:g22-wru-gs]][[cite:g36-wru-gs1971]] In 1971, under the captaincy of John Dawes, Wales beat England 22–6 in Cardiff and Scotland 19–18, when Gerald Davies sprinted over in the corner and John Taylor kicked the goal from the touchline. They beat Ireland 23–9 and France 9–5 at Stade Colombes, and used only 16 players in the four matches.[[cite:g36-wru-gs1971]]",
        "The last Slam before the long wait came on 18 March 1978, against France in Cardiff. It was the final match for Wales of two great half-backs. Gareth Edwards had played 53 games in a row and scored a record 20 tries, and Phil Bennett scored two tries and a conversion that day.[[cite:otd-1978-slam]] So when Mike Ruddock’s side of 2005 played with what one New Zealand paper called “attacking flair”, they were carrying on the work of those men.[[cite:ta-05-nzherald]]",
        "## The Slams That Followed",
        "The wait after 2005 was far shorter. Three years later, in 2008, Wales did it again. They won 26–19 at Twickenham, scoring two tries in three minutes, both converted by James Hook. They beat Scotland 30–15 in Cardiff and Italy 47–8, with two tries each from Lee Byrne and Shane Williams. At Croke Park in Dublin they beat Ireland 16–12 and won their 19th Triple Crown.[[cite:tx-08-rugbypass]]",
        "The last day, against France in Cardiff, ended 29–12. The game turned on the hour, when Shane Williams caught a spilled pass, kicked ahead, outran the full-back and touched down under the posts. Then Martyn Williams, one of the heroes of 2005, broke from the base of a ruck and ran in under the posts himself.[[cite:tx-08-sky]] Shane’s try was the 41st of his career for Wales, breaking Gareth Thomas’s record, and he scored decisive tries in four of the five wins that year. He was named the IRB world player of the year.[[cite:g17-bbc-shane-irb]]",
        "Ryan Jones, the young back-row forward of 2005, was now the captain. Afterwards he said: “There were always moments of doubt, but we defended superbly and that’s what won us the championship.”[[cite:tx-08-mg]] Ryan Jones, Gethin Jenkins and Adam Jones went on to win a third Grand Slam together in 2012, having played in the Slam sides of 2005 and 2008 as well.[[cite:g17-bbc-rjones-2012]] Ryan Jones won 75 caps and captained Wales 33 times.[[cite:g17-bbc-rjones-retires]]",
        "## A Line Unbroken",
        "In 2019 the story came full circle in Cardiff once more. Wales beat Ireland 25–7, with Hadleigh Parkes scoring early and Gareth Anscombe kicking a conversion and six penalties. It was a third Grand Slam in eleven years, and in his 50th and final Six Nations match in charge Warren Gatland became the first coach in Five or Six Nations history to win three.[[cite:g18-bbc-slam19]] The captain was Alun Wyn Jones, who was named player of the tournament that year.[[cite:g18-bbc-awj-spoty19]]",
        "Seen from there, the spring of 2005 was the turning point. After the whitewash of 2003 and twenty-seven years without a Slam, the side led by Michael Owen and Gareth Thomas showed that Wales could win them again. With 2005, 2008, 2012 and 2019, Wales won four Grand Slams in fifteen springs, and the line that began in the Bristol fog of 1908 runs on through that day in Cardiff in 2005.[[cite:g17-bbc-peel-2005]][[cite:g17-bbc-rjones-2012]][[cite:g18-bbc-slam19]]",
    ],
    cy=[
        "## Saith mlynedd ar hugain o aros",
        "Pan soniodd y chwaraewyr hynny am saith mlynedd ar hugain, roedden nhw’n edrych yn ôl ar linach hir a balch. Roedd Cymru wedi’i wneud gyntaf ym 1908, ac roedd y flwyddyn honno’n wahanol i bob un arall. Chwaraewyd y gêm gyntaf ar gae Bristol City dan niwl trwchus, lle na welodd 25,000 o bobl ond cipolwg ar y chwarae wrth i Gymru guro Lloegr 28–18. Curwyd yr Alban 6–5 yn San Helen yn Abertawe, wedi i gais gan yr Alban gael ei wrthod yn y funud olaf. Collodd Ffrainc, yn eu gêm gyntaf erioed yn erbyn Cymru, 36–4 ar Barc yr Arfau, a Reggie Gibbs yn sgorio pedwar cais. Ym Melffast roedd hi’n 5–5 yn hwyr yn y gêm cyn i Gibbs a Johnnie Williams ei hennill 11–5. Roedd gan Gymru gapten gwahanol ym mhob un o’r pedair gêm: Arthur Harding, George Travers, Teddy Morgan a Bert Winfield.[[cite:g22-wru-gs]]",
        "Daeth rhagor ym 1909, dan Billy Trew, ac ym 1911, tair Camp Lawn mewn pedwar tymor. Yna daeth Campau Llawn 1950 a 1952, ac yna tîm mawr y 1970au.[[cite:g22-wru-gs]][[cite:g36-wru-gs1971]] Ym 1971, dan gapteniaeth John Dawes, curodd Cymru Loegr 22–6 yng Nghaerdydd a’r Alban 19–18, pan wibiodd Gerald Davies drosodd yn y gornel ac y ciciodd John Taylor y trosiad o’r ystlys. Curon nhw Iwerddon 23–9 a Ffrainc 9–5 yn Stade Colombes, gan ddefnyddio dim ond 16 o chwaraewyr yn y pedair gêm.[[cite:g36-wru-gs1971]]",
        "Daeth y Gamp Lawn olaf cyn yr aros hir ar 18 Mawrth 1978, yn erbyn Ffrainc yng Nghaerdydd. Hon oedd gêm olaf dau hanerwr mawr dros Gymru. Roedd Gareth Edwards wedi chwarae 53 o gemau yn olynol a sgorio record o 20 cais, a sgoriodd Phil Bennett ddau gais a throsiad y diwrnod hwnnw.[[cite:otd-1978-slam]] Felly pan chwaraeodd tîm Mike Ruddock yn 2005 gyda’r hyn a alwodd un papur yn Seland Newydd yn “attacking flair”, roedden nhw’n parhau â gwaith y dynion hynny.[[cite:ta-05-nzherald]]",
        "## Y campau a ddilynodd",
        "Roedd yr aros wedi 2005 yn llawer byrrach. Dair blynedd yn ddiweddarach, yn 2008, gwnaeth Cymru hi eto. Enillon nhw 26–19 yn Twickenham, gan sgorio dau gais mewn tri munud, y ddau wedi’u trosi gan James Hook. Curon nhw’r Alban 30–15 yng Nghaerdydd a’r Eidal 47–8, gyda dau gais yr un gan Lee Byrne a Shane Williams. Yn Croke Park yn Nulyn curon nhw Iwerddon 16–12 ac ennill eu 19eg Goron Driphlyg.[[cite:tx-08-rugbypass]]",
        "Daeth y diwrnod olaf, yn erbyn Ffrainc yng Nghaerdydd, i ben yn 29–12. Trodd y gêm ar yr awr, pan ddaliodd Shane Williams bàs a gollwyd, cicio ymlaen, trechu’r cefnwr a thirio o dan y pyst. Yna torrodd Martyn Williams, un o arwyr 2005, o fôn sgarmes a rhedeg i mewn o dan y pyst ei hun.[[cite:tx-08-sky]] Cais Shane oedd ei 41ain dros Gymru, gan dorri record Gareth Thomas, a sgoriodd geisiau tyngedfennol mewn pedair o’r pum buddugoliaeth y flwyddyn honno. Fe’i henwyd yn chwaraewr gorau’r byd gan yr IRB.[[cite:g17-bbc-shane-irb]]",
        "Ryan Jones, blaenwr ifanc y rheng ôl yn 2005, oedd y capten erbyn hyn. Wedyn dywedodd: “There were always moments of doubt, but we defended superbly and that’s what won us the championship.”[[cite:tx-08-mg]] Aeth Ryan Jones, Gethin Jenkins ac Adam Jones ymlaen i ennill trydedd Gamp Lawn gyda’i gilydd yn 2012, wedi chwarae yn nhimau Camp Lawn 2005 a 2008 hefyd.[[cite:g17-bbc-rjones-2012]] Enillodd Ryan Jones 75 o gapiau a bu’n gapten ar Gymru 33 o weithiau.[[cite:g17-bbc-rjones-retires]]",
        "## Llinach ddi-dor",
        "Yn 2019 daeth y stori yn ôl i Gaerdydd unwaith eto. Curodd Cymru Iwerddon 25–7, gyda Hadleigh Parkes yn sgorio’n gynnar a Gareth Anscombe yn cicio trosiad a chwe chic gosb. Hon oedd y drydedd Gamp Lawn mewn un mlynedd ar ddeg, ac yn ei 50fed gêm Chwe Gwlad olaf wrth y llyw daeth Warren Gatland yr hyfforddwr cyntaf yn hanes y Pum neu’r Chwe Gwlad i ennill tair.[[cite:g18-bbc-slam19]] Y capten oedd Alun Wyn Jones, a enwyd yn chwaraewr y bencampwriaeth y flwyddyn honno.[[cite:g18-bbc-awj-spoty19]]",
        "O edrych yn ôl o’r fan honno, gwanwyn 2005 oedd y trobwynt. Wedi colli pob gêm yn 2003 a saith mlynedd ar hugain heb Gamp Lawn, dangosodd y tîm dan Michael Owen a Gareth Thomas y gallai Cymru eu hennill eto. Gyda 2005, 2008, 2012 a 2019, enillodd Cymru bedair Camp Lawn mewn pymtheg gwanwyn, ac mae’r llinach a ddechreuodd yn niwl Bryste ym 1908 yn rhedeg ymlaen drwy’r diwrnod hwnnw yng Nghaerdydd yn 2005.[[cite:g17-bbc-peel-2005]][[cite:g17-bbc-rjones-2012]][[cite:g18-bbc-slam19]]",
    ],
)
