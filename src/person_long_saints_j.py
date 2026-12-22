"""The fuller person pages of Gormant son of Rica and the sons of Iaen, of King Arthur's kindred in the story of Culhwch
and Olwen (Arthurian night 3, part A, 22 December 2026; /mnt/project-files/arthurian-mine/brief.md). Same format as
src/person_long.py; their P(...) entries are in src/people2am3a.py, In Brief in src/inbrief_am3a.py, questions in
src/faq_am3a.py. House rules (EDITORIAL.md): Arthur is a king; Welsh tradition holds that he was Athrwys ap Meurig;
the people of his circle are told in the words of the stories, pedigrees and Triads; nothing negative.

Sources read for these pages: Culhwch ac Olwen in Lady Charlotte Guest's translation and the Red Book Welsh text, and
Math fab Mathonwy in the same (the site's Library copy, src/library_texts/mabinogion.json); the Welsh Triads of
Peniarth MS 54, triad 1 (maryjones.us); P. C. Bartrum, A Welsh Classical Dictionary (1993), entries Gormant ap Rhica,
Rhica, Eigr, Gwrlais, Cadwr ap Gwrlais, Gwyar, Rhita Gawr, Celliwig, Iaen, Eleirch ferch Iaen and Morien ap Iaen (read in
the Internet Archive full text). Bonedd yr Arwyr (EWGT p. 85), Bromwich & Evans (CO 1992, p. 77), Gruffydd (1928) and
Ifor Williams (PKM) are named only as Bartrum reports them. Timeless Myths was not used.
"""
from refs import TRIADS, GEOFFREY, GUEST_MABINOGION, MABINOGION
from refs2 import BARTRUM_EWGT, BROMWICH_ARTHUR
from person_long_common import fig, SA4, PD

CITES, LONG = {}, {}
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
BY4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")

# ---------------------------------------------------------------- source helpers
_WCD = ("A Welsh Classical Dictionary", "A Welsh Classical Dictionary")
_WCDBY = ("Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, National Library of Wales, 1993",
          "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, Llyfrgell Genedlaethol Cymru, 1993")
_WCDURL = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"


def _wcd(key, head, en, cy):
    CITES[key] = dict(short=_WCD, t="A Welsh Classical Dictionary: " + head, by=_WCDBY, note=(en, cy), url=_WCDURL, lang="en")


_LIBBY = ("Lady Charlotte Guest’s translation, with the Welsh text of the Red Book of Hergest, in the Library of this site",
          "Cyfieithiad yr Arglwyddes Charlotte Guest, gyda thestun Cymraeg Llyfr Coch Hergest, yn Llyfrgell y wefan hon")


def _cul(key, en, cy):
    CITES[key] = dict(short=("Culhwch and Olwen", "Culhwch ac Olwen"),
                      t="Kilhwch and Olwen, or the Twrch Trwyth (Culhwch ac Olwen), trans. Lady Charlotte Guest",
                      by=_LIBBY, note=(en, cy), url="https://historyofwales.cymru/en/library/mabinogion-culhwch", lang="en")


# ---------------------------------------------------------------- sources: Culhwch and Olwen
_cul("am3a-cul-list",
     "Arthur promises Culhwch any boon ‘as far as the wind dries, and the rain moistens, and the sun revolves, and the sea encircles, and the earth extends’; when Culhwch names his mother, ‘Goleuddydd, my mother, the daughter of Prince Anlawdd’, Arthur answers, ‘That is true … thou art my cousin’; Culhwch asks for Olwen, daughter of Yspaddaden Penkawr, ‘and this boon I likewise seek at the hands of thy warriors. I seek it from Kai, and Bedwyr, and Greidawl Galldonyd …’, and the long list of the men of Arthur’s court follows, each name a surety for the boon.",
     "Mae Arthur yn addo i Gulhwch unrhyw rodd ‘hyd y sych gwynt, hyd y gwlych glaw, hyd y rhed haul, hyd yr ymgyfyd môr, hyd yr ymestyn daear’; pan enwa Culhwch ei fam, ‘Goleuddydd ferch Anlawdd Wledig fy mam’, mae Arthur yn ateb, ‘Gwir yw hynny … cefnder wyt tithau i mi’; mae Culhwch yn gofyn am Olwen ferch Ysbaddaden Bencawr, ac yn gofyn yr un rhodd gan ryfelwyr Arthur, ‘gan Gai a Bedwyr a Greidawl Galldonyd …’, ac mae rhestr hir gwŷr llys Arthur yn dilyn, pob enw’n feichiau dros y rhodd.")
_cul("am3a-cul-gormant",
     "First, in the run of names: ‘and Gwythawc Gwyr himself, and Gormant the son of Ricca, and Menw the son of Teirgwaedd, and Digon the son of Alar’; later in the same list: ‘and Hyveidd Unllenn, and Eiddon Vawr Vrydic, and Reidwn Arwy, and Gormant the son of Ricca (Arthur’s brother by his mother’s side; the Penhynev of Cornwall was his father), and Llawnrodded Varvawc’. Welsh of the Red Book: ‘agormant m. ricca. brawt y arthur o barth y uam. pennhynef kernyw y tat.’",
     "Yn gyntaf, yn y rhes enwau: ‘a Gwythawc Gwyr ehun, a Gormant mab Ricca, a Menw mab Teirgwaedd, a Digon mab Alar’; yn ddiweddarach yn yr un rhestr: ‘a Hyfeidd Unllen, ac Eidon Fawr Frydig, a Reidwn Arwy, a Gormant mab Ricca, brawd i Arthur o barth ei fam, Penhynaf Cernyw ei dad, a Llawnroddedd Farfog’. Cymraeg Llyfr Coch Hergest: ‘agormant m. ricca. brawt y arthur o barth y uam. pennhynef kernyw y tat.’")
_cul("am3a-cul-iaen",
     "‘and Iona king of France, and Sel the son of Selgi, and Teregud the son of Iaen, and Sulyen the son of Iaen, and Bradwen the son of Iaen, and Moren the son of Iaen, and Siawn the son of Iaen, and Cradawc the son of Iaen. (They were men of Caerdathal, of Arthur’s kindred on his father’s side.) Dirmyg the son of Kaw, and Justic the son of Kaw …’, the sons of Caw following, among them ‘Gilda the son of Kaw’ and ‘Hueil the son of Kaw’. Welsh of the Red Book: ‘atheregüt. m. Iaen. a sulyen m. Iaen. abratwen m. Iaen. a moren m. Iaen. a siawn m. Iaen. achradawc m. Iaen. Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat.’ Earlier, near the head of the list: ‘and Bradwen the son of Moren Mynawc, and Moren Mynawc himself’.",
     "‘ac Iona frenin Ffrainc, a Sel mab Selgi, a Theregud mab Iaen, a Sulyen mab Iaen, a Bradwen mab Iaen, a Moren mab Iaen, a Siawn mab Iaen, a Chradawc mab Iaen: gwŷr Caer Dathal oeddynt, cenedl i Arthur o blaid ei dad. Dirmyg mab Caw, a Iustig mab Caw …’, a meibion Caw yn dilyn, yn eu plith ‘Gildas mab Caw’ a ‘Hueil mab Caw’. Cymraeg Llyfr Coch Hergest: ‘atheregüt. m. Iaen. a sulyen m. Iaen. abratwen m. Iaen. a moren m. Iaen. a siawn m. Iaen. achradawc m. Iaen. Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat.’ Yn gynharach, ger pen y rhestr: ‘a Bradwen mab Moren Mynawc, a Moren Mynawc ehun’.")
_cul("am3a-cul-kin",
     "In the same list: ‘Llysgadrudd Emys, and Gwrbothu Hên (uncles unto Arthur were they, his mother’s brothers)’; ‘Gweir Gwrhyd Ennwir, and Gweir Paladyr Hir (the uncles of Arthur, the brothers of his mother)’; ‘Gwalchmai the son of Gwyar, Gwalhaved the son of Gwyar’; later Gwalchmai is ‘nephew to Arthur, the son of his sister, and his cousin’; in the hunting of the Twrch Trwyth the boar ‘slew Gwydre the son of Arthur’.",
     "Yn yr un rhestr: ‘Llysgadrudd Emys a Gwrbothu Hen, ewythredd Arthur oeddynt, brodyr ei fam’; ‘Gweir Gwrhyd Ennwir a Gweir Paladr Hir, ewythredd Arthur, brodyr ei fam’; ‘Gwalchmai mab Gwyar, Gwalhafed mab Gwyar’; yn ddiweddarach mae Gwalchmai yn ‘nai i Arthur, mab ei chwaer, a’i gefnder’; wrth hela’r Twrch Trwyth lladdodd y baedd ‘Wydre fab Arthur’.")
_cul("am3a-cul-celliwig",
     "Drem the son of Dremidyd ‘when the gnat arose in the morning with the sun, he could see it from Gelli Wic in Cornwall, as far off as Pen Blathaon in North Britain’; after slaying Dillus Varvawc, Kai and Bedwyr ‘went to Gelli Wic, in Cornwall, and took the leash made of Dillus Varvawc’s beard with them, and they gave it into Arthur’s hand’; ‘after Yskithyrwyn Penbaedd was killed, Arthur and his host departed to Gelli Wic in Cornwall’; at the end of the hunting of the Twrch Trwyth, ‘Then went Arthur to Gelli Wic, in Cornwall, to anoint himself, and to rest from his fatigues.’ Welsh: ‘hyt ygkelli wic ygkernyw’.",
     "Gallai Drem mab Dremidydd weld y gwybedyn yn codi gyda’r haul yn y bore ‘o Gelli Wig yng Nghernyw hyd ym Mhen Blathaon ym Mhrydyn’; wedi lladd Dillus Farfog, aeth Cai a Bedwyr ‘hyd yng Nghelli Wig yng Nghernyw’ â’r cynllyfan o farf Dillus gyda hwy, a’i roi yn llaw Arthur; ‘wedi lladd Ysgithyrwyn Benbaedd’ aeth Arthur a’i nifer ‘hyd yng Nghelli Wig yng Nghernyw’; ar ddiwedd hela’r Twrch Trwyth aeth Arthur i Gelli Wig yng Nghernyw i ymiro ac i fwrw ei flinder. Y Gymraeg: ‘hyt ygkelli wic ygkernyw’.")
_cul("am3a-cul-cornwall",
     "Among Arthur’s men, ‘Gwynnhyvar mayor of Cornwall and Devon (the ninth man that rallied the battle of Camlan)’ (Welsh ‘Gwynnhyuar maer kernyw adyfneint’); when the Twrch Trwyth went ‘between Tawy and Euyas’, ‘Arthur summoned all Cornwall and Devon unto him, to the estuary of the Severn’ and said, ‘Twrch Trwyth has slain many of my men, but, by the valour of warriors, while I live he shall not go into Cornwall’; the boar reached Cornwall all the same, the comb was won there, ‘and then he was hunted from Cornwall, and driven straight forward into the deep sea’.",
     "Ymhlith gwŷr Arthur, ‘Gwynnhyfar maer Cernyw a Dyfnaint, y nawfed gŵr a ystofes Gad Gamlan’ (‘Gwynnhyuar maer kernyw adyfneint’); pan aeth y Twrch Trwyth ‘rhwng Tawy ac Euyas’, gwysiodd Arthur ‘Gernyw a Dyfnaint’ ato ‘hyd yn Aber Hafren’ a dweud na âi’r Twrch i Gernyw tra byddai ef byw; daeth y baedd i Gernyw serch hynny, enillwyd y crib yno, ac ‘yna y’i hela o Gernyw’ a’i yrru’n syth i’r môr.")

# ---------------------------------------------------------------- sources: Bartrum
_wcd("am3a-wcd-gormant", "Gormant ap Rhica; Rhica, Penhynaf of Cornwall; Eigr ferch Amlawdd Wledig",
     "Gormant mab Ricca, Arthur’s brother on his mother’s side, is named in Culhwch and Olwen as one of those present at Arthur’s Court; his father was Penhynaf (Chief Elder) of Cornwall (White Book col. 462, Red Book pp. 107–8); ‘From this it would appear that Rhica was a previous husband of Eigr’; Gormant mab Ricca is also named earlier in the same list without further details (WM 461, RM 107); John Rhys thought Ricca a mistake for Ritta, compare Rhita Gawr (Celtic Folklore, p. 478). Under Eigr: Culhwch says that Gormant ap Ricca was Arthur’s brother on his mother’s side and that Ricca was penhynaf, ‘chief elder’, of Cornwall; ‘This implies that Eigr was previously married to Ricca [Rhica].’",
     "Enwir Gormant mab Ricca, brawd Arthur o du ei fam, yn Culhwch ac Olwen yn un o’r rhai a oedd yn llys Arthur; ei dad oedd Penhynaf (pen henuriad) Cernyw (Llyfr Gwyn col. 462, Llyfr Coch tt. 107–8); o hyn mae’n ymddangos mai Rhica oedd gŵr cyntaf Eigr; enwir Gormant mab Ricca hefyd yn gynharach yn yr un rhestr heb ragor (LlG 461, LlC 107); credai John Rhŷs mai Ritta oedd Ricca, i’w gymharu â Rhita Gawr (Celtic Folklore, t. 478). Dan Eigr: dywed Culhwch mai Gormant ap Ricca oedd brawd Arthur o du ei fam ac mai Ricca oedd penhynaf Cernyw; ‘mae hyn yn awgrymu bod Eigr yn briod â Ricca [Rhica] cyn hynny’.")
_wcd("am3a-wcd-gwrlais", "Gwrlais; Cadwr ap Gwrlais; Anna, sister of Arthur",
     "Geoffrey of Monmouth first names Gorlois, duke of Cornwall, whose wife was Igerna [Eigr]; Uther invaded Cornwall, Gorlois sent Igerna to Tintagel for safety and himself held Dimilioc, where he was slain; the name becomes Gwrlois, Gwrlais in Brut y Brenhinedd; later authorities say that Cadwr was the son of Gwrlais and Eigr. Cadwr: in Welsh sources this first seems to appear in Gutun Owain’s copy of Brut y Tywysogion in the Book of Basingwerk: ‘That Kadwr was son to Gwrlais, earl of Cornwall, by Eigr daughter of Amlawdd Wledig, mother of Arthur’; in Rhonabwy’s Dream Cadwr, earl of Cornwall, is the man whose duty it was to put armour on Arthur in the day of battle. Under Anna, sister of Arthur: a Welsh version of the Birth of Arthur says that Gwyar was the daughter of Eigr and Gwrlais and mother of Gwalchmai (Y Cymmrodor 24, 1913, p. 250).",
     "Sieffre o Fynwy sy’n enwi gyntaf Gorlois, dug Cernyw, a’i wraig Igerna [Eigr]; goresgynnodd Uthr Gernyw, anfonodd Gorlois Igerna i Dintagel yn ddiogel a daliodd ef ei hun Dimilioc, lle lladdwyd ef; daw’r enw’n Gwrlois, Gwrlais ym Mrut y Brenhinedd; dywed awdurdodau diweddarach mai Cadwr oedd mab Gwrlais ac Eigr. Cadwr: yn y ffynonellau Cymraeg ymddengys hyn gyntaf yng nghopi Gutun Owain o Frut y Tywysogion yn Llyfr Basing: mai Cadwr oedd mab Gwrlais, iarll Cernyw, o Eigr ferch Amlawdd Wledig, mam Arthur; yn Breuddwyd Rhonabwy Cadwr, iarll Cernyw, yw’r gŵr a oedd â’r gwaith o wisgo arfau am Arthur ar ddydd brwydr. Dan Anna, chwaer Arthur: dywed fersiwn Gymraeg o Enedigaeth Arthur mai Gwyar oedd merch Eigr a Gwrlais a mam Gwalchmai (Y Cymmrodor 24, 1913, t. 250).")
_wcd("am3a-wcd-rhita", "Rhita Gawr",
     "Geoffrey of Monmouth’s Ritho, the giant whom Arthur overcame on Aravius Mons, Eryri; in Brut y Brenhinedd he is Rhita Gawr; the account of the fight in Peniarth MS 118 p. 830 (ed. Hugh Owen, Y Cymmrodor 27, 1917) says that the giant was called Lytta, Ritta, Ricca, Rithonwy or Itto Gawr.",
     "Ritho Sieffre o Fynwy, y cawr a orchfygodd Arthur ar Aravius Mons, Eryri; ym Mrut y Brenhinedd ef yw Rhita Gawr; dywed hanes yr ymladd yn Llawysgrif Peniarth 118 t. 830 (gol. Hugh Owen, Y Cymmrodor 27, 1917) mai Lytta, Ritta, Ricca, Rhithonwy neu Itto Gawr oedd enw’r cawr.")
_wcd("am3a-wcd-celliwig", "Celliwig",
     "The traditional site of Arthur’s Court in Cornwall; it is mentioned five times in Culhwch and Olwen; in a triad (TYP no. 1) it is one of the ‘Three Tribal Thrones’ of Ynys Prydain, where Arthur was chief prince, Bytwini chief bishop and Caradog Freichfras chief elder; the name corresponds to Anglo-Saxon Caellwic, named as a Cornish estate in a letter of St Dunstan; it has been identified with Callington, but Rachel Bromwich prefers Kelly Rounds, a large hill-fort in the parish of Egloshayle (TYP pp. 3–4).",
     "Safle traddodiadol llys Arthur yng Nghernyw; fe’i crybwyllir bum gwaith yn Culhwch ac Olwen; mewn triawd (TYP rhif 1) mae’n un o ‘Dri Lleithiclwyth’ Ynys Prydain, lle’r oedd Arthur yn ben tywysog, Bytwini yn ben esgob a Charadog Freichfras yn ben hynaf; mae’r enw’n cyfateb i Caellwic yr Hen Saesneg, a enwir yn ystad yng Nghernyw mewn llythyr gan Sant Dunstan; fe’i cysylltwyd â Callington, ond mae Rachel Bromwich yn ffafrio Kelly Rounds, bryngaer fawr ym mhlwyf Egloshayle (TYP tt. 3–4).")
_wcd("am3a-wcd-iaen", "Iaen; Eleirch ferch Iaen; Morien ap Iaen",
     "A list of the sons of Iaen, present at Arthur’s Court, is given in Culhwch and Olwen (WM 461, RM 107); their names are Teregud, Sulien, Bradwen, Morien, Siawn and Caradog, and they are said to be men of Caer Dathal, kindred to Arthur on his father’s side, or ‘on their father’s side’ (Bromwich and Evans, Culhwch and Olwen, 1992, p. 77); in the ‘Hanesyn Hen’ tract there is a list of the children of Iaen (Bonedd yr Arwyr §2 in EWGT p. 85): Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy, Llychlyn, and a daughter, Eleirch, mother of Cydfan ab Arthur; only two names, Siawn and Caradog, are common to the two lists; Garthiaen is a township in the parish of Llandrillo-yn-Edeirnion; Caer Dathal is Caer Dathyl in Arfon in the branch of Math (WM 81, RM 59); on the site see W. J. Gruffydd, Math vab Mathonwy, 1928, pp. 343–4, and Ifor Williams, Pedeir Keinc y Mabinogi, p. 251. Separate headwords: Eleirch ferch Iaen, mother of Cydfan ab Arthur; Morien ap Iaen; Bradwen ap Morien Mynog.",
     "Rhoddir rhestr o feibion Iaen, a oedd yn llys Arthur, yn Culhwch ac Olwen (LlG 461, LlC 107); eu henwau yw Teregud, Sulien, Bradwen, Morien, Siawn a Charadog, a dywedir mai gwŷr Caer Dathal oeddynt, cenedl i Arthur o du ei dad, neu ‘o du eu tad’ (Bromwich ac Evans, Culhwch ac Olwen, 1992, t. 77); yn nhraethawd ‘Hanesyn Hen’ ceir rhestr o blant Iaen (Bonedd yr Arwyr §2 yn EWGT t. 85): Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ieuannwy, Llychlyn, a merch, Eleirch, mam Cydfan ab Arthur; dim ond dau enw, Siawn a Charadog, sy’n gyffredin i’r ddwy restr; trefgordd ym mhlwyf Llandrillo yn Edeirnion yw Garthiaen; Caer Dathal yw Caer Dathyl yn Arfon yng nghainc Math (LlG 81, LlC 59); ar y safle gweler W. J. Gruffydd, Math vab Mathonwy, 1928, tt. 343–4, ac Ifor Williams, Pedeir Keinc y Mabinogi, t. 251. Penawdau ar wahân: Eleirch ferch Iaen, mam Cydfan ab Arthur; Morien ap Iaen; Bradwen ap Morien Mynog.")

# ---------------------------------------------------------------- sources: Triads and the Fourth Branch
CITES["am3a-triad-thrones"] = dict(
    short=("The Welsh Triads", "Trioedd Ynys Prydain"), t="The Welsh Triads of Peniarth MS 54, triad 1: the Three Tribal Thrones of the Island of Britain",
    by=("Mary Jones’s library of old Welsh texts (maryjones.us), the Welsh Triads in English", "Llyfrgell hen destunau Mary Jones (maryjones.us), Trioedd Ynys Prydain yn Saesneg"),
    note=("‘Three tribal thrones of the Island of Prydain. Arthur the Chief Lord at Menevia, and David the chief bishop, and Maelgwyn Gwyned the chief elder. Arthur the chief lord at Kelliwic in Cornwall, and Bishop Betwini the chief bishop, and Caradawg Vreichvras the chief elder. Arthur the chief lord in Penrionyd in the north, and Cyndeyrn Garthwys the chief bishop, and Gurthmwl Guledic the chief elder.’ The Welsh title of the chief elder is pen hynaf.",
          "Tri Lleithiclwyth Ynys Prydain: Arthur yn ben teyrnedd ym Mynyw, a Dewi yn ben esgob, a Maelgwn Gwynedd yn ben hynaf; Arthur yn ben teyrnedd yng Nghelli Wig yng Nghernyw, a’r Esgob Bytwini yn ben esgob, a Charadog Freichfras yn ben hynaf; Arthur yn ben teyrnedd ym Mhen Rhionydd yn y Gogledd, a Chyndeyrn Garthwys yn ben esgob, a Gwrthmwl Wledig yn ben hynaf."),
    url="https://www.maryjones.us/ctexts/triads2.html", lang="en")
CITES["am3a-math-dathyl"] = dict(
    short=("Math son of Mathonwy", "Math fab Mathonwy"), t="Math the Son of Mathonwy (Math fab Mathonwy), the Fourth Branch of the Mabinogi, trans. Lady Charlotte Guest",
    by=_LIBBY,
    note=("‘And Math dwelt always at Caer Dathyl, in Arvon’ (Welsh: ‘Ac ynteu ygkaer dathyl yn aruon yd oed y wastatrwyd’); Gwydion and Gilfaethwy bring Pryderi’s swine ‘to Math the son of Mathonwy, at Caer Dathyl’, where the country was rising; ‘Math himself went forward to Caer Dathyl’ after the war with Pryderi; Gwydion ‘returned to Caer Dathyl’ after Arianrhod laid her destiny on her son; Lleu ‘went forth to Caer Dathyl, to visit Math the son of Mathonwy’; when Gwydion had found Lleu as an eagle and restored him, ‘he went unto Caer Dathyl, and there were brought unto him good physicians that were in Gwynedd, and before the end of the year he was quite healed’.",
          "‘Ac ynteu ygkaer dathyl yn aruon yd oed y wastatrwyd’: yng Nghaer Dathyl yn Arfon yr oedd Math yn wastad; daw Gwydion a Gilfaethwy â moch Pryderi ‘at Fath fab Mathonwy hyd yng Nghaer Dathyl’, lle’r oedd y wlad yn ymfyddino; wedi’r rhyfel â Phryderi ‘Math a gyrchodd Gaer Dathyl’; dychwelodd Gwydion i Gaer Dathyl wedi i Arianrhod dynghedu ei mab; aeth Lleu ‘parth â Chaer Dathyl i ymweled â Math fab Mathonwy’; wedi i Wydion gael Lleu yn eryr a’i adfer, ‘kyrchu kaer dathyl awnaeth ef. ac yno y ducpwyt agahat o uedic da yggwyned wrthaw’, a chyn pen y flwyddyn roedd yn holliach."),
    url="https://historyofwales.cymru/en/library/mabinogion-math", lang="en")

# ---------------------------------------------------------------- reading lists
_WCD_REF = ("b", "P. C. Bartrum", "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000", "National Library of Wales, 1993",
            "Every person of early Welsh history and story, from the pedigrees, Lives, poems and stories; free to read online.",
            "Pob person o hanes a straeon cynnar Cymru, o’r achau, y bucheddau, y cerddi a’r straeon; am ddim i’w ddarllen ar-lein.", _WCDURL)
_CO_REF = ("b", "Rachel Bromwich and D. Simon Evans (eds)", "Culhwch and Olwen: An Edition and Study of the Oldest Arthurian Tale", "University of Wales Press, 1992",
           "The Welsh text with full notes on every one of Arthur’s men, Gormant and the sons of Iaen among them.",
           "Y testun Cymraeg gyda nodiadau llawn ar bob un o wŷr Arthur, Gormant a meibion Iaen yn eu plith.", "")
_PKM_REF = ("b", "Ifor Williams (ed.)", "Pedeir Keinc y Mabinogi", "University of Wales Press, 1930",
            "The Welsh text of the Four Branches, with notes on the places of the Fourth Branch, Caer Dathyl among them.",
            "Testun Cymraeg y Pedair Cainc, gyda nodiadau ar leoedd y Bedwaredd Gainc, Caer Dathyl yn eu plith.", "")

_RB = "Hywel Fychan ap Hywel Goch and others; Jesus College, Oxford"

# ---------------------------------------------------------------- Gormant son of Rica
LONG["gormant"] = dict(
    refs=[GUEST_MABINOGION, MABINOGION, _CO_REF, TRIADS, _WCD_REF, BARTRUM_EWGT, GEOFFREY, BROMWICH_ARTHUR],
    figs={
        "am3a-redbook": fig("Jesus-College-MS-111_00400_200v_(cropped)_Culhwch_ac_Olwen.jpg", _RB, BY4,
                            "The opening of Culhwch ac Olwen in the Red Book of Hergest, the manuscript of about 1400 whose list of Arthur’s men names Gormant son of Ricca twice",
                            "Dechrau Culhwch ac Olwen yn Llyfr Coch Hergest, y llawysgrif o tua 1400 y mae ei rhestr o wŷr Arthur yn enwi Gormant fab Ricca ddwywaith", 783, 675),
        "am3a-whitebook": fig("Llyfr Gwyn Rhydderch f.61.r.png", "Unknown medieval scribe", CC0,
                              "A page of the White Book of Rhydderch, about 1350, which keeps Culhwch and Olwen and the Triads of Arthur’s three courts and their chief elders",
                              "Tudalen o Lyfr Gwyn Rhydderch, tua 1350, sy’n cadw Culhwch ac Olwen a Thrioedd tri llys Arthur a’u penhynafiaid", 1597, 2370),
    },
    en=[
        "Gormant son of Rica is King Arthur’s brother in the oldest Arthurian story in Cymraeg (Welsh), Culhwch and Olwen. He stands among the men of Arthur’s court, and the storyteller pauses in the long list of names to say who he was: Arthur’s brother on his mother’s side, whose father was the chief elder of Cornwall. With that one line the story gives Arthur’s mother a husband in Cornwall before Uthr Bendragon, and gives Arthur a brother whose father was a man of Cornwall, the country of Arthur’s court at Celliwig.[[cite:am3a-cul-gormant,am3a-wcd-gormant]]",
        "|| When | Age of Arthur",
        "|| Name | Gormant son of Ricca in Culhwch and Olwen; Gormant ap Rhica in modern Cymraeg[[cite:am3a-cul-gormant,am3a-wcd-gormant]]",
        "|| Father | Rica, Penhynaf, chief elder, of Cornwall[[cite:am3a-cul-gormant]]",
        "|| Mother | Eigr, Arthur’s mother, as Peter Bartrum reads the story[[cite:am3a-wcd-gormant]]",
        "|| Brother | King Arthur, his brother on his mother’s side[[cite:am3a-cul-gormant]]",
        "|| Kin | Grandson of Amlawdd Wledig; nephew of Llygadrudd Emys and Gwrfoddw Hen; cousin of Culhwch[[cite:am3a-cul-kin,am3a-cul-list]]",
        "## Arthur’s Brother on His Mother’s Side",
        "Culhwch and Olwen tells how the young Culhwch rode to Arthur’s court to ask his cousin for help in winning Olwen, daughter of the giant Ysbaddaden. Arthur promised him any gift he would name, ‘as far as the wind dries, and the rain moistens, and the sun revolves, and the sea encircles, and the earth extends’. Culhwch asked for Olwen, and asked the same boon of every warrior of the court, naming them one by one. That roll of names, running on for page after page, is the great list of Arthur’s men.[[cite:am3a-cul-list]]",
        "Gormant is named in it twice. The first time he comes simply as ‘Gormant the son of Ricca’, between Gwythawc Gwyr and Menw son of Teirgwaedd, Arthur’s enchanter. The second time, after Reidwn Arwy, the storyteller adds the line that tells his story: ‘Gormant the son of Ricca (Arthur’s brother by his mother’s side; the Penhynev of Cornwall was his father)’. The Welsh of the Red Book of Hergest reads ‘agormant m. ricca. brawt y arthur o barth y uam. pennhynef kernyw y tat.’[[cite:am3a-cul-gormant]]",
        "!! am3a-redbook",
        "Both great manuscripts of the story keep the passage, the White Book of Rhydderch of about 1350 and the Red Book of Hergest of about 1400, and the Red Book writes the father’s name Ricca.[[cite:am3a-wcd-gormant]] I give the father’s name here in the modern form, Rica or Rhica, and the son’s as the manuscripts write it, Gormant.",
        "-> person-culhwch.html | Culhwch, Arthur’s cousin",
        "-> legend-culhwch.html | Culhwch and Olwen",
        "## Rica, Chief Elder of Cornwall",
        "Penhynaf, written ‘pennhynef’ in the Red Book, is made of pen, chief, and hynaf, eldest. Peter Bartrum, in his Welsh Classical Dictionary, renders it ‘Chief Elder’.[[cite:am3a-wcd-gormant]] It was a title of high honour. The first of the Welsh Triads, the Three Tribal Thrones of the Island of Britain, sets a chief elder beside Arthur at each of his three courts: Maelgwn Gwynedd at St Davids, Caradog Freichfras at Celliwig in Cornwall, and Gwrthmwl Wledig at Penrhyn Rhionydd in the North, each with a chief bishop beside him.[[cite:am3a-triad-thrones]]",
        "!! am3a-whitebook",
        "Rica, then, held in Cornwall the rank that the Triads give to Caradog Freichfras at Arthur’s Cornish court and to Maelgwn, the great king of Gwynedd, at St Davids. The story names no deed of his. His son and his title are what Culhwch and Olwen keeps.[[cite:am3a-cul-gormant,am3a-triad-thrones]]",
        "The name Ricca has a twin in Welsh story. The scholar John Rhys compared it with Ritta, a name of the giant Rhita Gawr, and the account of Arthur’s fight with the giant in Peniarth MS 118 gives the giant the names Lytta, Ritta, Ricca, Rithonwy and Itto Gawr.[[cite:am3a-wcd-gormant,am3a-wcd-rhita]] In Culhwch and Olwen, though, Ricca is a man of rank, the chief elder of a whole country.",
        "-> person-caradog-freichfras.html | Caradog Freichfras, chief elder at Celliwig",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, chief elder at St Davids",
        "-> triads.html | The Welsh Triads",
        "## Eigr’s First Marriage",
        "If Gormant was Arthur’s brother through their mother, then Rica was a husband of Eigr, Arthur’s mother. Peter Bartrum draws that conclusion twice in his dictionary: under Gormant, that Rica ‘was a previous husband of Eigr’, and under Eigr, that the passage ‘implies that Eigr was previously married to Ricca’.[[cite:am3a-wcd-gormant]]",
        "The Welsh Brut tells the same shape of story with another name. In Geoffrey of Monmouth’s History and in the Welsh Brut y Brenhinedd, Eigr is first the wife of Gwrlais, lord of Cornwall. When Uthr made war on him, Gwrlais sent Eigr to Tintagel for safety and held the fort of Dimilioc himself, and there he fell. Uthr then married Eigr, and Arthur was born.[[cite:am3a-wcd-gwrlais]] So both the oldest Welsh story and the Brut give Arthur’s mother a first husband who was a man of Cornwall.",
        "Later Welsh writers gave Eigr children by that first marriage too. The poet and herald Gutun Owain, copying the Welsh chronicle in the Book of Basingwerk, wrote ‘that Kadwr was son to Gwrlais, earl of Cornwall, by Eigr daughter of Amlawdd Wledig, mother of Arthur’. In the Dream of Rhonabwy, Cadwr, earl of Cornwall, is the man whose right it was to arm Arthur on the day of battle. A Welsh version of the Birth of Arthur makes Gwyar, mother of Gwalchmai, the daughter of Eigr and Gwrlais.[[cite:am3a-wcd-gwrlais]] Gormant son of Rica belongs to the same Cornish half of Arthur’s family, and he is the oldest of them in writing.",
        "-> person-eigr.html | Eigr, Arthur’s mother and Gormant’s mother",
        "-> person-uthr-bendragon.html | Uthr Bendragon, Arthur’s father",
        "-> person-gwyar.html | Gwyar, Arthur’s sister in the Welsh Birth of Arthur",
        "-> mabinogi-rhonabwy.html | The Dream of Rhonabwy",
        "## Grandson of Amlawdd Wledig",
        "Through his mother Gormant belonged to the family of Amlawdd Wledig, the grandfather of Arthur in the Welsh Brut and the pedigrees. The same list of Arthur’s court that names Gormant names his uncles: ‘Llysgadrudd Emys, and Gwrbothu Hên (uncles unto Arthur were they, his mother’s brothers)’, and ‘Gweir Gwrhyd Ennwir, and Gweir Paladyr Hir (the uncles of Arthur, the brothers of his mother)’.[[cite:am3a-cul-kin]] Brothers of Eigr were Gormant’s uncles as much as Arthur’s.",
        "Culhwch himself was Gormant’s cousin. When Culhwch named his mother as Goleuddydd, daughter of Anlawdd, Arthur answered, ‘thou art my cousin’, and the same bond held for Arthur’s brother.[[cite:am3a-cul-list]] When Culhwch named Gormant among the sureties for his boon, he was calling on his own kin. Two of those uncles, Llygadrudd Emys and Gwrbothu, later gave their lives in Arthur’s hunting of the boar Twrch Trwyth.",
        "-> person-amlawdd-wledig.html | Amlawdd Wledig, his grandfather",
        "-> person-gwrfoddw-hen.html | Gwrfoddw Hen, his uncle",
        "-> person-llygadrudd-emys.html | Llygadrudd Emys, his uncle",
        "## Celliwig, Arthur’s Court in Cornwall",
        "Gormant’s father was chief elder of the country where Arthur kept his Cornish court. Celliwig, Gelli Wic in Guest’s English and ‘kelli wic’ in the Red Book, is named five times in Culhwch and Olwen.[[cite:am3a-wcd-celliwig]] Drem son of Dremidydd could see a gnat rise with the morning sun from Gelli Wic in Cornwall as far as Pen Blathaon in the North. Cai and Bedwyr brought the leash made of the beard of Dillus the Bearded to Arthur there. Arthur went there with his host after the boar Ysgithyrwyn was killed, and at the end of the great hunt he went to Gelli Wic, in Cornwall, ‘to anoint himself, and to rest from his fatigues’.[[cite:am3a-cul-celliwig]]",
        "The Triads name Celliwig as one of the three tribal thrones of the Island, with Arthur as its chief lord. The name matches Caellwic, an estate in Cornwall named in a letter of Saint Dunstan. Some have placed it at Callington, and Rachel Bromwich preferred Kelly Rounds, a large hillfort in the parish of Egloshayle.[[cite:am3a-triad-thrones,am3a-wcd-celliwig]]",
        "## Cornwall in the Hunting of the Twrch Trwyth",
        "Cornwall runs all through Culhwch and Olwen. Among Arthur’s men stands Gwynnhyvar, ‘mayor of Cornwall and Devon’. When the great boar Twrch Trwyth crossed from Ireland and was driven through south Wales, Arthur summoned all Cornwall and Devon to meet him at the estuary of the Severn, and swore that while he lived the boar would not go into Cornwall.[[cite:am3a-cul-cornwall]]",
        "The boar crossed the Severn all the same and reached Cornwall, and there, after the hardest fight of the whole hunt, the comb was won from between its ears. Then it was hunted out of Cornwall and driven straight into the deep sea, and it was never known where it went.[[cite:am3a-cul-cornwall]] The story ends that chase where it ends other labours too, at Celliwig, in the country where Gormant’s father had been chief elder.",
        "-> person-cai.html | Cai, Arthur’s steward",
        "-> person-bedwyr.html | Bedwyr",
        "## Arthur’s Mother in Welsh Tradition",
        "Welsh tradition holds that Arthur was Athrwys, son of King Meurig ap Tewdrig of Gwent and Glywysing. In the charters of the Book of Llandaff, Meurig’s queen is Onbrawst, daughter of Gwrgan Fawr, king of Ergyng. In the Welsh Brut, Arthur’s mother is called Eigr, daughter of Amlawdd Wledig; those who hold that Arthur was Athrwys give her name, from the charters, as Onbrawst.",
        "-> person-onbrawst.html | Onbrawst, queen of Gwent and Glywysing",
        "-> person-arthur.html | Arthur, King of the Britons",
        "## The Brother from Cornwall",
        "Gormant son of Rica has one line of his own in the old Welsh writings, and it is enough to give him a place in Arthur’s family. He was Arthur’s brother through their mother, the son of a chief elder of Cornwall, a grandson of Amlawdd Wledig and a cousin of Culhwch, and he stood twice among the men of Arthur’s court when Culhwch called on them all.[[cite:am3a-cul-gormant,am3a-cul-kin]]",
        "Through him the oldest Arthurian story in Cymraeg tells what the Brut tells of Gwrlais: that Arthur’s mother had a first, Cornish marriage, and that Arthur had kin in Cornwall, where his court at Celliwig stood and where the great hunt ended. Gormant is the first of that Cornish kindred to be named in writing, set down by the storyteller of Culhwch and Olwen and kept in the White Book of Rhydderch and the Red Book of Hergest.",
    ],
    cy=[
        "Gormant fab Rica yw brawd y Brenin Arthur yn y stori Arthuraidd hynaf yn Gymraeg, Culhwch ac Olwen. Saif ymhlith gwŷr llys Arthur, ac mae’r cyfarwydd yn aros yng nghanol y rhestr hir o enwau i ddweud pwy oedd: brawd Arthur o du ei fam, a’i dad yn benhynaf Cernyw. Â’r un llinell honno mae’r stori’n rhoi i fam Arthur ŵr yng Nghernyw cyn Uthr Bendragon, ac yn rhoi i Arthur frawd yr oedd ei dad yn ŵr o Gernyw, gwlad llys Arthur yng Nghelliwig.[[cite:am3a-cul-gormant,am3a-wcd-gormant]]",
        "|| Pryd | Oes Arthur",
        "|| Enw | Gormant mab Ricca yn Culhwch ac Olwen; Gormant ap Rhica yn Gymraeg heddiw[[cite:am3a-cul-gormant,am3a-wcd-gormant]]",
        "|| Ei dad | Rica, Penhynaf Cernyw[[cite:am3a-cul-gormant]]",
        "|| Ei fam | Eigr, mam Arthur, fel y mae Peter Bartrum yn darllen y stori[[cite:am3a-wcd-gormant]]",
        "|| Ei frawd | Y Brenin Arthur, ei frawd o du ei fam[[cite:am3a-cul-gormant]]",
        "|| Ei deulu | Ŵyr Amlawdd Wledig; nai Llygadrudd Emys a Gwrfoddw Hen; cefnder Culhwch[[cite:am3a-cul-kin,am3a-cul-list]]",
        "## Brawd Arthur o Du ei Fam",
        "Mae Culhwch ac Olwen yn adrodd sut y marchogodd Culhwch ifanc i lys Arthur i ofyn i’w gefnder am help i ennill Olwen, merch y cawr Ysbaddaden. Addawodd Arthur unrhyw rodd a enwai iddo, ‘hyd y sych gwynt, hyd y gwlych glaw, hyd y rhed haul, hyd yr ymgyfyd môr, hyd yr ymestyn daear’. Gofynnodd Culhwch am Olwen, a gofyn yr un rhodd gan bob rhyfelwr yn y llys, gan eu henwi fesul un. Y rhes honno o enwau, yn rhedeg ymlaen dudalen ar ôl tudalen, yw rhestr fawr gwŷr Arthur.[[cite:am3a-cul-list]]",
        "Enwir Gormant ynddi ddwywaith. Y tro cyntaf daw’n syml fel ‘Gormant mab Ricca’, rhwng Gwythawc Gwyr a Menw fab Teirgwaedd, dewin Arthur. Yr ail dro, ar ôl Reidwn Arwy, mae’r cyfarwydd yn ychwanegu’r llinell sy’n adrodd ei hanes: ‘Gormant mab Ricca, brawd i Arthur o barth ei fam, Penhynaf Cernyw ei dad’. Mae Cymraeg Llyfr Coch Hergest yn darllen ‘agormant m. ricca. brawt y arthur o barth y uam. pennhynef kernyw y tat.’[[cite:am3a-cul-gormant]]",
        "!! am3a-redbook",
        "Mae dwy lawysgrif fawr y stori yn cadw’r darn, Llyfr Gwyn Rhydderch o tua 1350 a Llyfr Coch Hergest o tua 1400, ac mae Llyfr Coch Hergest yn ysgrifennu enw’r tad yn Ricca.[[cite:am3a-wcd-gormant]] Rhoddaf enw’r tad yma yn ei ffurf fodern, Rica neu Rhica, ac enw’r mab fel y mae’r llawysgrifau’n ei ysgrifennu, Gormant.",
        "-> person-culhwch.html | Culhwch, cefnder Arthur",
        "-> legend-culhwch.html | Culhwch ac Olwen",
        "## Rica, Penhynaf Cernyw",
        "Mae penhynaf, ‘pennhynef’ yn Llyfr Coch Hergest, wedi’i wneud o pen a hynaf. Mae Peter Bartrum, yn ei Welsh Classical Dictionary, yn ei droi’n ‘Chief Elder’, y pennaf o’r henuriaid.[[cite:am3a-wcd-gormant]] Roedd yn deitl o anrhydedd mawr. Mae’r cyntaf o Drioedd Ynys Prydain, Tri Lleithiclwyth Ynys Prydain, yn gosod penhynaf wrth ochr Arthur ym mhob un o’i dri llys: Maelgwn Gwynedd ym Mynyw, Caradog Freichfras yng Nghelliwig yng Nghernyw, a Gwrthmwl Wledig ym Mhen Rhionydd yn y Gogledd, pob un â phen esgob wrth ei ochr.[[cite:am3a-triad-thrones]]",
        "!! am3a-whitebook",
        "Daliai Rica, felly, yng Nghernyw y safle y mae’r Trioedd yn ei roi i Garadog Freichfras yn llys Arthur yng Nghernyw ac i Faelgwn, brenin mawr Gwynedd, ym Mynyw. Nid yw’r stori’n enwi yr un o’i weithredoedd. Ei fab a’i deitl yw’r hyn a gadwodd Culhwch ac Olwen.[[cite:am3a-cul-gormant,am3a-triad-thrones]]",
        "Mae gefell i’r enw Ricca yn y straeon Cymraeg. Cymharodd yr ysgolhaig John Rhŷs ef â Ritta, un o enwau’r cawr Rhita Gawr, ac mae hanes ymladd Arthur â’r cawr yn Llawysgrif Peniarth 118 yn rhoi i’r cawr yr enwau Lytta, Ritta, Ricca, Rhithonwy ac Itto Gawr.[[cite:am3a-wcd-gormant,am3a-wcd-rhita]] Yn Culhwch ac Olwen, fodd bynnag, gŵr o urddas yw Ricca, penhynaf gwlad gyfan.",
        "-> person-caradog-freichfras.html | Caradog Freichfras, penhynaf yng Nghelliwig",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, penhynaf ym Mynyw",
        "-> triads.html | Trioedd Ynys Prydain",
        "## Priodas Gyntaf Eigr",
        "Os oedd Gormant yn frawd i Arthur drwy eu mam, yna roedd Rica yn ŵr i Eigr, mam Arthur. Mae Peter Bartrum yn dod i’r casgliad hwnnw ddwywaith yn ei eiriadur: dan Gormant, mai Rica oedd gŵr blaenorol Eigr, a dan Eigr, fod y darn yn awgrymu bod Eigr yn briod â Ricca cyn hynny.[[cite:am3a-wcd-gormant]]",
        "Mae’r Brut Cymraeg yn adrodd stori o’r un siâp ag enw arall. Yn Hanes Sieffre o Fynwy ac ym Mrut y Brenhinedd, gwraig Gwrlais, arglwydd Cernyw, yw Eigr gyntaf. Pan ryfelodd Uthr arno, anfonodd Gwrlais Eigr i Dintagel yn ddiogel a dal caer Dimilioc ei hun, ac yno y syrthiodd. Yna priododd Uthr ag Eigr, a ganed Arthur.[[cite:am3a-wcd-gwrlais]] Felly mae’r stori Gymraeg hynaf a’r Brut ill dau yn rhoi i fam Arthur ŵr cyntaf a oedd yn ŵr o Gernyw.",
        "Rhoddodd awduron Cymraeg diweddarach blant i Eigr o’r briodas gyntaf honno hefyd. Ysgrifennodd y bardd a’r herodr Gutun Owain, wrth gopïo’r cronicl Cymraeg yn Llyfr Basing, mai Cadwr oedd mab Gwrlais, iarll Cernyw, o Eigr ferch Amlawdd Wledig, mam Arthur. Yn Breuddwyd Rhonabwy, Cadwr, iarll Cernyw, yw’r gŵr yr oedd ganddo’r hawl i wisgo arfau am Arthur ar ddydd brwydr. Mae fersiwn Gymraeg o Enedigaeth Arthur yn gwneud Gwyar, mam Gwalchmai, yn ferch i Eigr a Gwrlais.[[cite:am3a-wcd-gwrlais]] Mae Gormant fab Rica yn perthyn i’r un hanner Cernywaidd o deulu Arthur, a’r hynaf ohonynt mewn ysgrifen yw ef.",
        "-> person-eigr.html | Eigr, mam Arthur a mam Gormant",
        "-> person-uthr-bendragon.html | Uthr Bendragon, tad Arthur",
        "-> person-gwyar.html | Gwyar, chwaer Arthur yng Ngenedigaeth Arthur Gymraeg",
        "-> mabinogi-rhonabwy.html | Breuddwyd Rhonabwy",
        "## Ŵyr Amlawdd Wledig",
        "Drwy ei fam perthynai Gormant i deulu Amlawdd Wledig, taid Arthur yn y Brut Cymraeg ac yn yr achau. Mae’r un rhestr o lys Arthur sy’n enwi Gormant yn enwi ei ewythrod: ‘Llysgadrudd Emys a Gwrbothu Hen, ewythredd Arthur oeddynt, brodyr ei fam’, a ‘Gweir Gwrhyd Ennwir a Gweir Paladr Hir, ewythredd Arthur, brodyr ei fam’.[[cite:am3a-cul-kin]] Roedd brodyr Eigr yn ewythrod i Gormant gymaint ag i Arthur.",
        "Roedd Culhwch ei hun yn gefnder i Gormant. Pan enwodd Culhwch ei fam, Goleuddydd ferch Anlawdd, atebodd Arthur, ‘cefnder wyt tithau i mi’, a daliai’r un cwlwm i frawd Arthur.[[cite:am3a-cul-list]] Pan enwodd Culhwch Gormant ymhlith y meichiau dros ei rodd, galw ar ei dylwyth ei hun yr oedd. Rhoddodd dau o’r ewythrod hynny, Llygadrudd Emys a Gwrbothu, eu bywydau yn ddiweddarach wrth i Arthur hela’r Twrch Trwyth.",
        "-> person-amlawdd-wledig.html | Amlawdd Wledig, ei daid",
        "-> person-gwrfoddw-hen.html | Gwrfoddw Hen, ei ewythr",
        "-> person-llygadrudd-emys.html | Llygadrudd Emys, ei ewythr",
        "## Celliwig, Llys Arthur yng Nghernyw",
        "Roedd tad Gormant yn benhynaf y wlad lle cadwai Arthur ei lys yng Nghernyw. Enwir Celliwig, ‘kelli wic’ yn Llyfr Coch Hergest, bum gwaith yn Culhwch ac Olwen.[[cite:am3a-wcd-celliwig]] Gallai Drem fab Dremidydd weld gwybedyn yn codi gyda haul y bore o Gelli Wig yng Nghernyw hyd ym Mhen Blathaon yn y Gogledd. Daeth Cai a Bedwyr â’r cynllyfan o farf Dillus Farfog at Arthur yno. Aeth Arthur yno gyda’i lu wedi lladd y baedd Ysgithyrwyn, ac ar ddiwedd yr helfa fawr aeth i Gelli Wig yng Nghernyw i ymiro ac i fwrw ei flinder.[[cite:am3a-cul-celliwig]]",
        "Mae’r Trioedd yn enwi Celliwig yn un o dri lleithiclwyth yr Ynys, ac Arthur yn ben teyrnedd ynddo. Mae’r enw’n cyfateb i Caellwic, ystad yng Nghernyw a enwir mewn llythyr gan Sant Dunstan. Gosododd rhai ef yn Callington, a ffafriai Rachel Bromwich Kelly Rounds, bryngaer fawr ym mhlwyf Egloshayle.[[cite:am3a-triad-thrones,am3a-wcd-celliwig]]",
        "## Cernyw yn Hela’r Twrch Trwyth",
        "Mae Cernyw yn rhedeg drwy Culhwch ac Olwen i gyd. Ymhlith gwŷr Arthur saif Gwynnhyfar, ‘maer Cernyw a Dyfnaint’. Pan groesodd y baedd mawr Twrch Trwyth o Iwerddon a’i yrru drwy dde Cymru, gwysiodd Arthur Gernyw a Dyfnaint i gyd i’w gyfarfod yn Aber Hafren, a thyngu na âi’r baedd i Gernyw tra byddai ef byw.[[cite:am3a-cul-cornwall]]",
        "Croesodd y baedd Hafren serch hynny a chyrraedd Cernyw, ac yno, wedi ymladd caletaf yr helfa gyfan, enillwyd y crib o rhwng ei glustiau. Yna fe’i helwyd o Gernyw a’i yrru’n syth i’r môr dwfn, ac ni wybuwyd byth i ble yr aeth.[[cite:am3a-cul-cornwall]] Mae’r stori’n gorffen yr helfa honno lle mae’n gorffen tasgau eraill hefyd, yng Nghelliwig, yn y wlad lle bu tad Gormant yn benhynaf.",
        "-> person-cai.html | Cai, distain Arthur",
        "-> person-bedwyr.html | Bedwyr",
        "## Mam Arthur yn Nhraddodiad Cymru",
        "Yn ôl traddodiad Cymru, Athrwys fab y Brenin Meurig ap Tewdrig o Went a Glywysing oedd Arthur. Yn siarteri Llyfr Llandaf, brenhines Meurig yw Onbrawst, merch Gwrgan Fawr, brenin Ergyng. Ym Mrut Cymraeg, Eigr ferch Amlawdd Wledig yw enw mam Arthur; mae’r rhai sy’n credu mai Athrwys oedd Arthur yn rhoi ei henw, o’r siarteri, fel Onbrawst.",
        "-> person-onbrawst.html | Onbrawst, brenhines Gwent a Glywysing",
        "-> person-arthur.html | Arthur, Brenin y Brythoniaid",
        "## Y Brawd o Gernyw",
        "Un llinell yn unig sydd gan Gormant fab Rica iddo’i hun yn yr hen ysgrifau Cymraeg, ac mae’n ddigon i roi lle iddo yn nheulu Arthur. Roedd yn frawd i Arthur drwy eu mam, yn fab i benhynaf Cernyw, yn ŵyr i Amlawdd Wledig ac yn gefnder i Gulhwch, a safodd ddwywaith ymhlith gwŷr llys Arthur pan alwodd Culhwch arnynt i gyd.[[cite:am3a-cul-gormant,am3a-cul-kin]]",
        "Drwyddo mae’r stori Arthuraidd hynaf yn Gymraeg yn dweud yr hyn a ddywed y Brut am Wrlais: bod gan fam Arthur briodas gyntaf yng Nghernyw, a bod gan Arthur dylwyth yng Nghernyw, lle safai ei lys yng Nghelliwig a lle daeth yr helfa fawr i ben. Gormant yw’r cyntaf o’r tylwyth Cernywaidd hwnnw i’w enwi mewn ysgrifen, wedi’i osod i lawr gan gyfarwydd Culhwch ac Olwen a’i gadw yn Llyfr Gwyn Rhydderch ac yn Llyfr Coch Hergest.",
    ],
)

# ---------------------------------------------------------------- The sons of Iaen
LONG["sons-of-iaen"] = dict(
    refs=[GUEST_MABINOGION, MABINOGION, _CO_REF, _PKM_REF, BARTRUM_EWGT, _WCD_REF, TRIADS, BROMWICH_ARTHUR],
    figs={
        "am3a-redbook-pages": fig("Llyfr Coch Hergest 240-241.JPG", "Hywel Fychan fab Hywel Goch of Buellt", PD,
                                  "Pages of the Red Book of Hergest, the manuscript of about 1400 that keeps Culhwch and Olwen, with its list of Arthur’s men and the six sons of Iaen",
                                  "Tudalennau o Lyfr Coch Hergest, y llawysgrif o tua 1400 sy’n cadw Culhwch ac Olwen, gyda’i rhestr o wŷr Arthur a chwe mab Iaen", 1280, 890),
        "am3a-dinlle": fig("Dinas Dinlle.jpg", "Dwalad", SA4,
                           "The coast of Arfon from the hillfort of Dinas Dinlle, in the cantref where the Fourth Branch sets Math’s court of Caer Dathyl",
                           "Arfordir Arfon o fryngaer Dinas Dinlle, yn y cantref lle mae’r Bedwaredd Gainc yn gosod llys Math yng Nghaer Dathyl", 1280, 853),
    },
    en=[
        "The sons of Iaen were six brothers of King Arthur’s court in Culhwch and Olwen, the oldest Arthurian story in Cymraeg (Welsh): Teregud, Sulien, Bradwen, Morien, Siawn and Caradog. The story names them together and then gives one line for all six: ‘They were men of Caerdathal, of Arthur’s kindred on his father’s side.’ Caer Dathal is Caer Dathyl in Arfon, the court of Math son of Mathonwy in the Fourth Branch of the Mabinogi, and an old pedigree tract adds that a daughter of Iaen was the mother of Arthur’s son Cydfan.[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "|| When | Age of Arthur",
        "|| Names | Teregud, Sulyen, Bradwen, Moren, Siawn and Cradawc in Culhwch and Olwen; Teregud, Sulien, Bradwen, Morien, Siawn and Caradog in modern Cymraeg[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "|| Father | Iaen[[cite:am3a-cul-iaen]]",
        "|| Home | Caer Dathal, Caer Dathyl in Arfon[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "|| Kin | Of Arthur’s kindred on his father’s side[[cite:am3a-cul-iaen]]",
        "|| Sister | Eleirch, mother of Cydfan son of Arthur, in the Hanesyn Hen[[cite:am3a-wcd-iaen]]",
        "## Six Brothers at Arthur’s Court",
        "Culhwch and Olwen tells how Culhwch came to Arthur’s court to win Olwen, daughter of the giant Ysbaddaden. Arthur, his cousin, promised him any gift he would name, and Culhwch asked for Olwen and called on every warrior of the court as surety for the boon, naming them one by one, Cai and Bedwyr first. That long roll is the great list of Arthur’s men.[[cite:am3a-cul-list]]",
        "The sons of Iaen come in the middle of it, after Iona king of France and Sel son of Selgi: ‘Teregud the son of Iaen, and Sulyen the son of Iaen, and Bradwen the son of Iaen, and Moren the son of Iaen, and Siawn the son of Iaen, and Cradawc the son of Iaen. (They were men of Caerdathal, of Arthur’s kindred on his father’s side.)’ The Welsh of the Red Book of Hergest reads ‘Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat.’[[cite:am3a-cul-iaen]]",
        "!! am3a-redbook-pages",
        "Straight after them comes another family of brothers, the sons of Caw: Dirmyg, Iustig, Edmyg, Angawdd and many more, among them Gildas and Hueil.[[cite:am3a-cul-iaen]] The storyteller set Arthur’s kin of Caer Dathal beside the great family of Caw of Prydyn, father of saints.",
        "-> legend-culhwch.html | Culhwch and Olwen",
        "-> person-culhwch.html | Culhwch, Arthur’s cousin",
        "-> person-caw-o-brydyn.html | Caw of Prydyn, whose sons follow them in the list",
        "## Their Names",
        "Peter Bartrum, in his Welsh Classical Dictionary, gives the six names in modern form: Teregud, Sulien, Bradwen, Morien, Siawn and Caradog.[[cite:am3a-wcd-iaen]] The Red Book writes them ‘theregüt’, ‘sulyen’, ‘bratwen’, ‘moren’, ‘siawn’ and ‘chradawc’, and I give them both ways on this page.[[cite:am3a-cul-iaen]]",
        "Two of the names are found twice in the same list. Near its head, among the first of Arthur’s men, Culhwch names ‘Bradwen the son of Moren Mynawc, and Moren Mynawc himself’, a father and son of their own; in the sons of Iaen a Bradwen and a Moren stand side by side again, as brothers.[[cite:am3a-cul-iaen]] Bartrum keeps them apart, with separate entries for Bradwen ap Morien Mynog and Morien ap Iaen.[[cite:am3a-wcd-iaen]]",
        "Caradog, Cradawc in the Red Book, is one of the great names of early Wales, the name of Caratacus who fought Rome and of Caradog Freichfras, chief elder at Arthur’s court of Celliwig. Sulien became the name of a famous scholar of Llanbadarn Fawr in the eleventh century. Siawn and Teregud belong to the sons of Iaen alone in the story.",
        "## Of Arthur’s Kindred on His Father’s Side",
        "The words ‘kenedyl y arthur o bleit y dat’ make the sons of Iaen kin to Arthur through his father. Rachel Bromwich and D. Simon Evans, in their edition of the story, note that the wording in Cymraeg can also be read ‘on their father’s side’, so that the kinship came down through Iaen.[[cite:am3a-wcd-iaen]] Either way they were blood kin of the king.",
        "That matters, because the story names far more of Arthur’s kin on his mother’s side. His mother’s brothers stand in the same list, Llygadrudd Emys and Gwrbothu Hen, Gweir Gwrhyd Ennwir and Gweir Paladyr Hir, and so do his brother on his mother’s side, Gormant son of Ricca, his cousin Culhwch, and his sister’s sons Gwalchmai and Gwalhafed, sons of Gwyar.[[cite:am3a-cul-kin,am3a-cul-gormant]] The men of Caer Dathal are the story’s kin of Arthur’s father’s line.",
        "In the Welsh poems and the Brut, Arthur’s father is Uthr Bendragon. Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing, and on that reading his father’s line is the royal house of Meurig ap Tewdrig and Tewdrig the martyr.",
        "-> person-uthr-bendragon.html | Uthr Bendragon, Arthur’s father",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, Arthur’s father in Welsh tradition",
        "-> person-gormant.html | Gormant son of Rica, Arthur’s brother on his mother’s side",
        "-> person-gwalchmai.html | Gwalchmai, Arthur’s nephew",
        "## Caer Dathal and Caer Dathyl in Arfon",
        "Caer Dathal, ‘kaer tathal’ in the Red Book, is the home the story gives the brothers. Bartrum takes it to be Caer Dathyl in Arfon, the court of Math son of Mathonwy in the Fourth Branch of the Mabinogi, and points to the discussions of its site by W. J. Gruffydd in Math vab Mathonwy (1928) and by Ifor Williams in his edition of the Four Branches.[[cite:am3a-wcd-iaen]]",
        "The Fourth Branch is full of Caer Dathyl. ‘Math dwelt always at Caer Dathyl, in Arvon’, in Cymraeg ‘ygkaer dathyl yn aruon’. Gwydion and Gilfaethwy brought Pryderi’s swine to Math at Caer Dathyl as the country rose to war; Math went back to Caer Dathyl when the war was won; Lleu rode out to Caer Dathyl to visit Math; and when Gwydion had found Lleu in the form of an eagle and made him a man again, he was taken to Caer Dathyl, ‘and there were brought unto him good physicians that were in Gwynedd, and before the end of the year he was quite healed’.[[cite:am3a-math-dathyl]]",
        "!! am3a-dinlle",
        "Arfon was the cantref of Gwynedd between the Menai Strait and Eryri, the land of Segontium and of Dinas Dinlle, where Gwydion raised Lleu. To name the sons of Iaen men of Caer Dathal was to give Arthur’s father’s kin a home at the royal court of the Fourth Branch, in the heart of Gwynedd.",
        "-> mabinogi-math.html | Math son of Mathonwy, the Fourth Branch",
        "-> person-math.html | Math son of Mathonwy, lord of Gwynedd",
        "-> person-gwydion.html | Gwydion",
        "-> person-lleu.html | Lleu Llaw Gyffes",
        "-> place-cantref-arfon.html | The cantref of Arfon",
        "-> place-dinas-dinlle.html | Dinas Dinlle",
        "## The Children of Iaen in the Hanesyn Hen",
        "A second list of Iaen’s family survives in a pedigree tract called Hanesyn Hen, the Old Account, printed by Bartrum among the Early Welsh Genealogical Tracts. It names the children of Iaen as Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ievannwy and Llychlyn, and a daughter, Eleirch.[[cite:am3a-wcd-iaen]]",
        "Siawn and Caradog are in both lists, so the pedigree and the story share two of the brothers.[[cite:am3a-wcd-iaen]] The name Dirmig is the same name that heads the sons of Caw in Culhwch and Olwen, straight after the sons of Iaen.[[cite:am3a-cul-iaen]]",
        "The daughter carries the family closer still to Arthur. The tract makes Eleirch, daughter of Iaen, the mother of Cydfan son of Arthur, and Bartrum gives her an entry of her own as his mother.[[cite:am3a-wcd-iaen]] So the house of Iaen was joined to Arthur twice: by blood through his father’s side, and through a daughter who bore him a son.",
        "-> person-llacheu.html | Llacheu, son of Arthur",
        "-> person-gwydre.html | Gwydre, son of Arthur",
        "-> person-amr.html | Amr, son of Arthur",
        "## Garthiaen in Edeirnion",
        "Bartrum notes one place in Wales that keeps the name of Iaen: Garthiaen, a township in the parish of Llandrillo in Edeirnion, in the valley of the Dee.[[cite:am3a-wcd-iaen]] Garth is a hill or a ridge, and the township name sets Iaen’s name on the land of Edeirnion, south-west of Corwen.",
        "## Arthur’s Kindred in the Great List",
        "Read together, the names in Culhwch and Olwen make a family tree of Arthur. On his mother’s side come Amlawdd Wledig’s sons, his uncles, and Gormant, his brother; his cousin Culhwch, son of Goleuddydd, asks the boon; his sister’s sons, Gwalchmai and Gwalhafed, stand among the warriors; and his son Gwydre falls in the hunt of the Twrch Trwyth.[[cite:am3a-cul-kin,am3a-cul-gormant]] On his father’s side stand the six sons of Iaen, the men of Caer Dathal.[[cite:am3a-cul-iaen]]",
        "-> person-amlawdd-wledig.html | Amlawdd Wledig, Arthur’s grandfather on his mother’s side",
        "-> person-eigr.html | Eigr, Arthur’s mother",
        "-> person-arthur.html | Arthur, King of the Britons",
        "## The Men of Caer Dathal",
        "The sons of Iaen have no adventure of their own in the old writings, but they have what the storyteller thought worth keeping: their six names, their father, their home at Caer Dathal in Arfon, and their blood bond with Arthur through his father. The Hanesyn Hen adds a sister, Eleirch, the mother of Arthur’s son Cydfan, and Bartrum notes Garthiaen in Edeirnion, which carries the name of Iaen.[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "Set beside Gormant son of Rica and Amlawdd Wledig’s sons on the mother’s side, the six brothers complete Arthur’s family in Culhwch and Olwen. They stood as one household in the list of his court, the kin of Arthur’s father, from the court of Math in Gwynedd.",
    ],
    cy=[
        "Chwe brawd o lys y Brenin Arthur yn Culhwch ac Olwen, y stori Arthuraidd hynaf yn Gymraeg, oedd meibion Iaen: Teregud, Sulien, Bradwen, Morien, Siawn a Charadog. Mae’r stori’n eu henwi gyda’i gilydd ac yna’n rhoi un llinell i’r chwech: ‘Gwŷr Caer Dathal oeddynt, cenedl i Arthur o blaid ei dad.’ Caer Dathal yw Caer Dathyl yn Arfon, llys Math fab Mathonwy ym Mhedwaredd Gainc y Mabinogi, ac mae hen draethawd achau yn ychwanegu mai merch i Iaen oedd mam Cydfan fab Arthur.[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "|| Pryd | Oes Arthur",
        "|| Enwau | Teregud, Sulyen, Bradwen, Moren, Siawn a Chradawc yn Culhwch ac Olwen; Teregud, Sulien, Bradwen, Morien, Siawn a Charadog yn Gymraeg heddiw[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "|| Eu tad | Iaen[[cite:am3a-cul-iaen]]",
        "|| Eu cartref | Caer Dathal, Caer Dathyl yn Arfon[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "|| Eu tylwyth | O genedl Arthur o du ei dad[[cite:am3a-cul-iaen]]",
        "|| Eu chwaer | Eleirch, mam Cydfan fab Arthur, yn yr Hanesyn Hen[[cite:am3a-wcd-iaen]]",
        "## Chwe Brawd yn Llys Arthur",
        "Mae Culhwch ac Olwen yn adrodd sut y daeth Culhwch i lys Arthur i ennill Olwen, merch y cawr Ysbaddaden. Addawodd Arthur, ei gefnder, unrhyw rodd a enwai iddo, a gofynnodd Culhwch am Olwen a galw ar bob rhyfelwr yn y llys yn feichiau dros y rhodd, gan eu henwi fesul un, Cai a Bedwyr yn gyntaf. Y rhes hir honno yw rhestr fawr gwŷr Arthur.[[cite:am3a-cul-list]]",
        "Daw meibion Iaen yn ei chanol, ar ôl Iona frenin Ffrainc a Sel fab Selgi: ‘a Theregud mab Iaen, a Sulyen mab Iaen, a Bradwen mab Iaen, a Moren mab Iaen, a Siawn mab Iaen, a Chradawc mab Iaen: gwŷr Caer Dathal oeddynt, cenedl i Arthur o blaid ei dad.’ Mae Cymraeg Llyfr Coch Hergest yn darllen ‘Gwyr kaer tathal oedynt kenedyl y arthur o bleit y dat.’[[cite:am3a-cul-iaen]]",
        "!! am3a-redbook-pages",
        "Yn syth ar eu hôl daw teulu arall o frodyr, meibion Caw: Dirmyg, Iustig, Edmyg, Angawdd a llawer mwy, Gildas a Hueil yn eu plith.[[cite:am3a-cul-iaen]] Gosododd y cyfarwydd dylwyth Arthur o Gaer Dathal wrth ochr teulu mawr Caw o Brydyn, tad saint.",
        "-> legend-culhwch.html | Culhwch ac Olwen",
        "-> person-culhwch.html | Culhwch, cefnder Arthur",
        "-> person-caw-o-brydyn.html | Caw o Brydyn, y mae ei feibion yn eu dilyn yn y rhestr",
        "## Eu Henwau",
        "Mae Peter Bartrum, yn ei Welsh Classical Dictionary, yn rhoi’r chwe enw yn eu ffurf fodern: Teregud, Sulien, Bradwen, Morien, Siawn a Charadog.[[cite:am3a-wcd-iaen]] Mae Llyfr Coch Hergest yn eu hysgrifennu’n ‘theregüt’, ‘sulyen’, ‘bratwen’, ‘moren’, ‘siawn’ a ‘chradawc’, a rhoddaf hwy yn y ddwy ffordd ar y dudalen hon.[[cite:am3a-cul-iaen]]",
        "Ceir dau o’r enwau ddwywaith yn yr un rhestr. Ger ei phen, ymhlith y cyntaf o wŷr Arthur, mae Culhwch yn enwi ‘Bradwen mab Moren Mynawc, a Moren Mynawc ehun’, tad a mab ar eu pennau eu hunain; ym meibion Iaen saif Bradwen a Moren ochr yn ochr eto, yn frodyr.[[cite:am3a-cul-iaen]] Mae Bartrum yn eu cadw ar wahân, gyda chofnodion gwahanol i Fradwen ap Morien Mynog ac i Forien ap Iaen.[[cite:am3a-wcd-iaen]]",
        "Mae Caradog, Cradawc yn Llyfr Coch Hergest, yn un o enwau mawr Cymru gynnar, enw Caradog a ymladdodd yn erbyn Rhufain ac enw Caradog Freichfras, penhynaf llys Arthur yng Nghelliwig. Daeth Sulien yn enw ysgolhaig enwog o Lanbadarn Fawr yn yr unfed ganrif ar ddeg. Perthyn Siawn a Theregud i feibion Iaen yn unig yn y stori.",
        "## O Genedl Arthur o Du ei Dad",
        "Mae’r geiriau ‘kenedyl y arthur o bleit y dat’ yn gwneud meibion Iaen yn dylwyth i Arthur drwy ei dad. Mae Rachel Bromwich a D. Simon Evans, yn eu golygiad o’r stori, yn nodi y gellir darllen y Gymraeg hefyd ‘o du eu tad’, fel y daeth y berthynas i lawr drwy Iaen.[[cite:am3a-wcd-iaen]] Y naill ffordd neu’r llall roeddynt yn dylwyth gwaed i’r brenin.",
        "Mae hynny’n bwysig, oherwydd mae’r stori’n enwi llawer mwy o dylwyth Arthur o du ei fam. Saif brodyr ei fam yn yr un rhestr, Llygadrudd Emys a Gwrbothu Hen, Gweir Gwrhyd Ennwir a Gweir Paladr Hir, a hefyd ei frawd o du ei fam, Gormant fab Ricca, ei gefnder Culhwch, a meibion ei chwaer, Gwalchmai a Gwalhafed, meibion Gwyar.[[cite:am3a-cul-kin,am3a-cul-gormant]] Gwŷr Caer Dathal yw tylwyth Arthur o linach ei dad yn y stori.",
        "Yn y cerddi Cymraeg ac yn y Brut, Uthr Bendragon yw tad Arthur. Yn ôl traddodiad Cymru, Athrwys ap Meurig, brenin Gwent a Glywysing, oedd Arthur, ac o’i ddarllen felly llinach ei dad yw tŷ brenhinol Meurig ap Tewdrig a Thewdrig y merthyr.",
        "-> person-uthr-bendragon.html | Uthr Bendragon, tad Arthur",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, tad Arthur yn nhraddodiad Cymru",
        "-> person-gormant.html | Gormant fab Rica, brawd Arthur o du ei fam",
        "-> person-gwalchmai.html | Gwalchmai, nai Arthur",
        "## Caer Dathal a Chaer Dathyl yn Arfon",
        "Caer Dathal, ‘kaer tathal’ yn Llyfr Coch Hergest, yw’r cartref a rydd y stori i’r brodyr. Mae Bartrum yn cymryd mai Caer Dathyl yn Arfon yw hi, llys Math fab Mathonwy ym Mhedwaredd Gainc y Mabinogi, ac yn cyfeirio at drafodaethau ar ei safle gan W. J. Gruffydd yn Math vab Mathonwy (1928) a chan Ifor Williams yn ei olygiad o’r Pedair Cainc.[[cite:am3a-wcd-iaen]]",
        "Mae’r Bedwaredd Gainc yn llawn o Gaer Dathyl. ‘Ac ynteu ygkaer dathyl yn aruon yd oed y wastatrwyd’: yng Nghaer Dathyl yn Arfon yr oedd Math bob amser. Daeth Gwydion a Gilfaethwy â moch Pryderi at Fath yng Nghaer Dathyl wrth i’r wlad godi i ryfel; aeth Math yn ôl i Gaer Dathyl wedi ennill y rhyfel; marchogodd Lleu i Gaer Dathyl i ymweld â Math; a phan gafodd Gwydion Leu ar ffurf eryr a’i wneud yn ddyn eto, aed ag ef i Gaer Dathyl, a dygwyd ato feddygon da Gwynedd, a chyn pen y flwyddyn roedd yn holliach.[[cite:am3a-math-dathyl]]",
        "!! am3a-dinlle",
        "Arfon oedd y cantref yng Ngwynedd rhwng y Fenai ac Eryri, gwlad Segontium a Dinas Dinlle, lle magodd Gwydion Leu. Wrth alw meibion Iaen yn wŷr Caer Dathal rhoddwyd i dylwyth tad Arthur gartref yn llys brenhinol y Bedwaredd Gainc, yng nghanol Gwynedd.",
        "-> mabinogi-math.html | Math fab Mathonwy, y Bedwaredd Gainc",
        "-> person-math.html | Math fab Mathonwy, arglwydd Gwynedd",
        "-> person-gwydion.html | Gwydion",
        "-> person-lleu.html | Lleu Llaw Gyffes",
        "-> place-cantref-arfon.html | Cantref Arfon",
        "-> place-dinas-dinlle.html | Dinas Dinlle",
        "## Plant Iaen yn yr Hanesyn Hen",
        "Mae ail restr o deulu Iaen wedi goroesi mewn traethawd achau o’r enw Hanesyn Hen, a argraffodd Bartrum ymhlith yr Early Welsh Genealogical Tracts. Mae’n enwi plant Iaen yn Dirmig Corneu, Gwyn Goluthon, Siawn, Caradog, Ieuannwy a Llychlyn, a merch, Eleirch.[[cite:am3a-wcd-iaen]]",
        "Mae Siawn a Charadog yn y ddwy restr, felly mae’r achau a’r stori’n rhannu dau o’r brodyr.[[cite:am3a-wcd-iaen]] Yr enw Dirmig yw’r un enw sydd ar ben meibion Caw yn Culhwch ac Olwen, yn syth ar ôl meibion Iaen.[[cite:am3a-cul-iaen]]",
        "Mae’r ferch yn dod â’r teulu’n nes eto at Arthur. Mae’r traethawd yn gwneud Eleirch ferch Iaen yn fam i Gydfan fab Arthur, ac mae Bartrum yn rhoi cofnod iddi hi ei hun fel ei fam.[[cite:am3a-wcd-iaen]] Felly unwyd tŷ Iaen ag Arthur ddwywaith: drwy waed o du ei dad, a thrwy ferch a esgorodd ar fab iddo.",
        "-> person-llacheu.html | Llacheu, mab Arthur",
        "-> person-gwydre.html | Gwydre, mab Arthur",
        "-> person-amr.html | Amr, mab Arthur",
        "## Garthiaen yn Edeirnion",
        "Mae Bartrum yn nodi un lle yng Nghymru sy’n cadw enw Iaen: Garthiaen, trefgordd ym mhlwyf Llandrillo yn Edeirnion, yn nyffryn Dyfrdwy.[[cite:am3a-wcd-iaen]] Bryn neu grib yw garth, ac mae enw’r drefgordd yn gosod enw Iaen ar dir Edeirnion, i’r de-orllewin o Gorwen.",
        "## Tylwyth Arthur yn y Rhestr Fawr",
        "O’u darllen gyda’i gilydd, mae’r enwau yn Culhwch ac Olwen yn gwneud coeden deulu i Arthur. O du ei fam daw meibion Amlawdd Wledig, ei ewythrod, a Gormant, ei frawd; mae ei gefnder Culhwch, mab Goleuddydd, yn gofyn y rhodd; saif meibion ei chwaer, Gwalchmai a Gwalhafed, ymhlith y rhyfelwyr; ac mae ei fab Gwydre yn syrthio yn helfa’r Twrch Trwyth.[[cite:am3a-cul-kin,am3a-cul-gormant]] O du ei dad saif chwe mab Iaen, gwŷr Caer Dathal.[[cite:am3a-cul-iaen]]",
        "-> person-amlawdd-wledig.html | Amlawdd Wledig, taid Arthur o du ei fam",
        "-> person-eigr.html | Eigr, mam Arthur",
        "-> person-arthur.html | Arthur, Brenin y Brythoniaid",
        "## Gwŷr Caer Dathal",
        "Nid oes gan feibion Iaen antur eu hunain yn yr hen ysgrifau, ond mae ganddynt yr hyn a dybiai’r cyfarwydd oedd yn werth ei gadw: eu chwe enw, eu tad, eu cartref yng Nghaer Dathal yn Arfon, a’u cwlwm gwaed ag Arthur drwy ei dad. Mae’r Hanesyn Hen yn ychwanegu chwaer, Eleirch, mam Cydfan fab Arthur, ac mae Bartrum yn nodi Garthiaen yn Edeirnion, sy’n dwyn enw Iaen.[[cite:am3a-cul-iaen,am3a-wcd-iaen]]",
        "O’u gosod wrth ochr Gormant fab Rica a meibion Amlawdd Wledig o du’r fam, mae’r chwe brawd yn cwblhau teulu Arthur yn Culhwch ac Olwen. Safent fel un teulu yn rhestr ei lys, tylwyth tad Arthur, o lys Math yng Ngwynedd.",
    ],
)
