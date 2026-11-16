"""Find the Welsh words inside an English sentence, so an English voice can be told to say them the Welsh way.

Used by tools/make_listen.py for Microsoft's multilingual English voices: each Welsh word or name is wrapped in
<lang xml:lang="cy-GB">, so "Llywelyn", "Glyndŵr" and "Aberffraw" are said as a Welsh speaker says them, in the same
voice. A word counts as Welsh when it also appears in the Welsh text of the long reads and has a spelling only Welsh
uses (ll, dd, ŵ, ŷ, a circumflex, rh at the start, wy, ydd, aw...). Names that look Welsh but are read the English or
Latin way are in NOT_WELSH; add to it if a sample shows one said wrongly.
"""
import re

MARK = re.compile(r"ll|dd|[ŵŷâêîôûŴŶÂÊÎÔÛ]|^rh|wy|yw|ydd|aw|^cy[mfnrw]|^gw[aeiouy]|^ys[gtb]|^[bcdfgmnpt]w[bcdfglmnrst]|ff[aeiouwy]|wr$|yn$|edd$|og$|wg$|eu", re.I)
NOT_WELSH = set("""Cardiff Cardiff’s Merthyr Swansea Newport Brutus Lucius Julius Tacitus Claudia Tiberius Brittonum Archaiology Magnus
Pughe Tours Pudens Eleutherius Albanactus Theodosius Aurelian Humphrey Riothamus Cambriae Columbus Aeneas Tertullian Vaughan
UNESCO Griffith Locrinus Edmund Caratacus Ostorius Ursula Pelagius Taburniae Dumbarton Diodorus Michael Pandrasus Silvius Corineus
Cunobelinus Cassius Caractacus Sulpicius Jerusalem Verulamium Potitus Malmesbury Powell Israel Bute Hughesovka Butetown Agincourt
Artorius ARTORIUS Ascanius Turonus Goemagot Humber Britanniae Theophilus Archaeologia Camulodunum Suetonius Togodumnus Silurum Rufina
Aulus Irenaeus Gallaecia Calpurnius Arviragus Wearyall Faganus Duvianus Cornhill Marcus Coroticus Berniae Cumbria Griffiths Humphries
Crawshay Gilchrist Chile Cornouaille Euric Sidonius Dumnonia Waroch Lanildut Ildut Gwenole Lucan Laertius Pythagoras Paulinus Turner
Universal Tehuelche Campbell Woodbury Northumberland Northumbria Cnut Ingimund Russel Wallace Guglielmo Spillers Guildhall Bush Burgess
MAURICIUS Brandenburg Kentucky Khumric Helenus Assaracus Trinovantum Loegria Regum Triumphs Faerie Pytheas Hecataeus Herodotus Belgae
Buchanan Collis Christopher Doeg Padouca Pittsburgh Jefferson Southey Myth Publius Syphax Paullus Perseus Manlius Frontinus Pudenziana
Moselle Augusta Severus Poetovio Segontium Publicius Constantius Graecina Plautius Eusebius Eborius Restitutus Adelfius Haddan Stubbs
Lullingstone Chalice Aurelius Mellons Chur Rachel Bromwich Patricius Calpornius Victoricus Voclut Nidum MacNeill Muirchú Nemthur Lawrence
Survival Grenfell Allan Stillness Awakes Stourbridge Millfield Rumpole Cuckoo Scoundrels Salesbury Artegall Glencoe Utilisation Plymouth
Petersburg Ellesmere Lucy Brunel Hamburg Mountaineer Charles-Edwards Idylls Jeffrey Nennius Walliae Coriosolitae Maximianus Dionotus
Fleuriot Britannorum Anthemius Riotimus Bituriges Bourges Apollinaris Childebert Iudual Kastell-Paol Roscoff Tewkesbury Mill Villemarqué
Jaffrennou Cumberland Ecclefechan Galloway Brunanburh Arthuret Gillian Furry Pomponius Marseille Marcellinus Diviciacus Aedui Tullius
Quintus Divitiacus Carnutes Cyril Restaurata Maximus Linus Charlotte Richard French Glastonbury Missouri Charles William Williams Saunders
Hughes Mount Lloyd Lloydia Gruffydd Clun Llanymynech Taffy Re-united Survival Alwyn Elwyn Crug Hill Valley Law Log Well Bill Fallen
Powell Griffin Domnall Wallace Llewellyn Dollar Hall Ball Wall Mall Hollow Valleys Allies Fell Sully Billy Holly Kelly Shelley Melly Cornwall Middle College Still Colliery Gallic All Pillar Pillars Hills Sellar Small Stalling
Unwilling Talley Thelwall Seville Goodwill Valle Addressed Powells Wye Rhine Rhineland Caerphilly Kidwelly Crickhowell Llandovery Cymbeline Rhos-on-Sea Llywelyns""".split())
STRONG = re.compile(r"^ll|[ŵŷâêîôûŴŶÂÊÎÔÛ]|^rh(?!ine)|.wy|ydd|^cy[mfnrw]|^gw[aeiouy]|ych|[^aeiou]dd[aeiouwy]?$|^.{2,}ll[aeiouwy]?$(?<!all)(?<!ill)(?<!ell)", re.I)
ALWAYS = set("Owain Fychan Glyndyfrdwy Ifor Iolo Dewi Teilo Padarn Deiniol Cadfan Beuno Tysilio Cadwaladr Caerleon Caernarfon Aberystwyth Gwent Dyfed Morgannwg Môn Eryri Gwent Ceredigion Brycheiniog Ystrad".split())


def is_welsh(w, cy_words):
    base = re.sub(r"[’'](s|r)?$", "", w)
    if base in NOT_WELSH or not w[:1].isupper():
        return False
    if base in ALWAYS or STRONG.search(base):
        return True
    return base in cy_words and bool(MARK.search(base))

# ---- wider spotting (the "+cy2" and "+nia" voices): every page's Welsh text, more names, and more English names kept English
# Welsh names that carry none of the spellings above but are still said the Welsh way
NAMES = set("""Taliesin Ynys Maelgwn Urien Mabinogi Mabinogion Culhwch Olwen Tudur Cadw Plaid Geraint Wledig Hergest Elen Math
Iorwerth Emrys Goch Pryderi Arfon Angharad Tewdrig Harri Branwen Nest Dowlais Cybi Peredur Siwan Hael Beli Sulien Cai Uthr Seiriol
Brochwel Trefeca Tegid Bendigeidfran Arberth Teifi Einion Dinas Coch Annwn Preseli Caerwent Brefi Guto Mabon Gronw Dyfrig Tregaron
Iwan Idwal Ergyng Ifan Dic Arianrhod Catrin Carn Foel Clydno Parys Corwen Catraeth Ceridwen Ithel Meifod Alun Edmwnd Pabo Meilyr
Eliseg Gryg Dyfnwal Ceredig Penyberth Talgarth Abergele Prydain Canu Aberdaron Ednyfed Glas Mechain Brynach Cadwgan Ynad Fach Tudno
Epynt Myfyr Prys Iago Matholwch Wlad Mathrafal Abergwili Erbin Tegau Elidir Huw Tudwal Cothi Dyfi Garmon Camlan Camlann Cati Trefor
Caeo Groes Garanhir Teyrnon Clud Gutun Goewin Fendigaid Faner Carreg Amlwch Gam Peniarth Banwen Ceidio Pengwern Betws Talhaearn
Modron Elis Dunod Maelor Ioan Prydein Nhadau Tomen Pennal Graig Aeron Gymraeg Cigfa Penmon Bendragon Taf Pentre Cricieth Ogof Hanes
Aled Wladfa Efnysien Moch Parc Gybi Dulais Tomos Sain Penmachno Elidyr Cerrig Tegeingl Coleg Mordaf Mair Tathan Caergybi Cranogwen
Maesteg Dyfan Ynysforgan Coraniaid Cuch Gymro Eigr Dogfael Trelew Caer Harlech Glyndwr Garth Pennant""".split())
# English, Latin and other names that the wider Welsh word list would otherwise catch
NOT_WELSH_MORE = set("""Europe Europa Ellis Howell Howells Holywell Wynne Wynn Phillips Offa Hollywood Freud Martyn Parry-Williams Siddons
Pilleth Wynnstay Churchill Cromwell Cassivellaunus Shaw Teddy Hoddinott Russell Saint-Brieuc Brieuc Ellen Gawain Balliol Scintillans
Cawdor Euclid Sullivan O’Sullivan Williams-Ellis Middleton Beulah Milland Millands Phyllis Willie Galles Hallelujah Mullock Cordell
Catuvellauni Gill Palladio Palladius Palladium Versailles Halley Wallasey Swallow Freddie Harfleur Mervyn Neufmarché Bunhill Fleur Fleure
Uffington Callaghan Clifford Jill Ottawa Eurovision Puffin Evelyn Fluellen Meudon Millwall Follett Wallensium Walliarum Gravell Linnaeus
Hillary Wellingtonia Crawshays Blackwell Ruddock Whitelaw Payn Euklisia Dawes Eugeen Foxhall Worsell Eiffel Sollas Dawson Deutsche
Todd Suffolk Tatheus Havilland Rolls Rolls-Royce Pro-Chancellor Collins Hawthornden Callixtus Teddington Fernhill Wynford Hell Orpheus
Wellesz Liddel Liddell Neddie Nellie Milligan Windmill Eubank Ballon Gillard Wellcome Waddington Ludd Willem Eugenius Wallie Hawkwind
Wollstonecraft Hillhead Woolley Thunderball Willoughby Willughby Gnaeus Crawley Millward Ellis-Nanney Monacellae Dawkins Levallois
Tertullianus Pullin Quinnell Fothergill Eustace Hallstatt Illogan Rieux Hollande Trafford McDowell Nicholls Gallaher Judd Gallen
Carolyn Hallé Rieu Dallas Banwell Wyndham Smalls Rowell Keu Kells Tallulah Addams Renshaw Graveure Willis Rosalyn Eunice Macmillan
Camberwell Holland Metallurgical Petroleum Theseus Follyfoot Tregelles DEUCE Duffy Ballingham Rockefeller Eleuther Kneller Moffat
Oudoceus Bragg-Williams Weizsäcker-Williams Dufferin Williamsburg Leuven Melvill Millet Montreuil-sur-Mer Gunwalloe Wentloog Sellers
Whitehall Eddie Amwell Clerkenwell Stellar Gaitskell Sheffield Mellor Illusion Allerton Williamson Nucleus Montreux Jackdaws Bluebell
Efficiency Guillermo Rawson Zeus Maxwell Cornwell Amadeus Allegheny Hallows Euston Holloway Mitchell Oddbins Redcliffe Maddocks Blundell
Wade-Dahl-Till Allen Satellite Gruffalo Underhill Frog Southill Gonnelieu Manawatu Tresillian Abdullah Allenby Taillé Buffon Pallas
Addresses AllMusic Neusel Braddock Samwell Hawkmoor Caswell Affinities Berceuse Giffard Deus Chaworth Vieuxpont Cockerell Tunnicliffe
Wellington Dodd Gog Sandbach Southall Liddington Hodder Hoddom Peach Geach Bretnach Cainnech""".split())
STRONG_MORE = re.compile(r"^(?:ff|dd|ngh|mh|nh)[aeiouwyl]", re.I)   # Fflur, Ffestiniog, Nghymru
MARK_MORE = re.compile(r"(?:[ae]ch|wch|ych)$", re.I)   # Harlech, Culhwch, Gwalchmai's kin


def english_words(texts):
    """Words written in small letters in the English text: ordinary English words (museum, football, will)."""
    return {w.lower() for t in texts for w in WORD.findall(t) if w[:1].islower()}


def is_welsh_wide(w, cy_words):
    base = re.sub(r"[’'](s|r)?$", "", w)
    if base in NOT_WELSH_MORE or base in NOT_WELSH or not w[:1].isupper():
        return False
    if base in NAMES or STRONG_MORE.search(base):
        return True
    return is_welsh(w, cy_words) or (base in cy_words and bool(MARK_MORE.search(base)))


WORD = re.compile(r"[A-Za-zÀ-ÿŵŷŴŶ]+(?:[-’'][A-Za-zÀ-ÿŵŷŴŶ]+)*")


def tokens(t):
    return WORD.findall(t)


def mark(text, cy_words, wrap, wide=False):
    """text with each run of Welsh words passed through wrap(run) (the rest unchanged). wide: the wider spotting."""
    test = is_welsh_wide if wide else is_welsh
    out, last, run = [], 0, None
    spans = []
    for m in WORD.finditer(text):
        if test(m.group(0), cy_words):
            tail = re.search(r"[’'](s|r)$", m.group(0))   # "Llywelyn’s": the ’s is English, said outside
            spans.append((m.start(), m.end() - (len(tail.group(0)) if tail else 0), bool(tail)))
    # join neighbours ("Owain Glyndŵr", "Pwyll Pendefig Dyfed") so a name is said in one breath
    groups = []
    for a, b, cut in spans:
        if groups and not groups[-1][2] and text[groups[-1][1]:a] in (" ", "-", " ap ", " ab ", " ferch ", " y ", " yr ", " o ", " fab "):
            groups[-1][1], groups[-1][2] = b, cut
        else:
            groups.append([a, b, cut])
    for a, b, _ in groups:
        out.append(text[last:a])
        out.append(wrap(text[a:b]))
        last = b
    out.append(text[last:])
    return "".join(out)

