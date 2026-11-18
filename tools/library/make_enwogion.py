"""Rebuild the library's Enwogion Cymru (englishOnly=True in src/library.py) from two scans of the 1852 printing.

    python3 tools/library/make_enwogion.py <enwogioncymrubio00willuoft_djvu.txt> <enwogioncymruab00willgoog_djvu.txt>

writes src/library_texts/enwogion-cymru.json.

Robert Williams, Enwogion Cymru: A Biographical Dictionary of Eminent Welshmen (Llandovery: William Rees, 1852).
The first scan (Toronto) is the cleaner; the second (Google) is used to vote. Each page opens with a running head
("12  ALAN — ALBANACTUS." or "ELMUR — ELVOD.  143"): it is dropped, and so are the printer's signatures ("2 A") and
the Google footers. An entry opens a paragraph with its headword in capitals ("ALBAN, the first Christian ...",
"ALED, (TUDUR) an eminent bard"); the headword must not run back in the alphabet. Each entry becomes a "## Name"
heading and its paragraphs. The entries of the two scans are paired by their order and headword, and their words
are compared (difflib): where they differ, the reading that is a known word wins (`vote`). Then `FIX` (by hand), the
rules in `mend` and en_spell (lower-case words only, never names) mend what is left. Where Williams writes something
hostile of a Welsh figure (a forger, an impostor, a drunkard), or calls Arthur or Brutus a fable, the sentence is
left out and "…" marks the gap (`HOSTILE`, `CUT`). The entries are put into parts of about 7,000-12,000 words, a
letter or a run of letters to a part, the big letters cut at a headword; the Additions are the last part.
"""
import collections, difflib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import en_spell as SP       # noqa: E402

OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")
NAME = "enwogion-cymru"

DASH = "—"
SMALL = {"AB", "AP", "AC", "OF", "THE", "Y", "YR", "AND", "DE", "LE", "LA", "VAN", "VON", "O", "AR", "VERCH", "FERCH",
         "UCH", "ACH", "DI", "DU"}
KEEPCAP = {"II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII", "D.D.", "LL.D.", "B.D.", "D.C.L.", "M.A.", "B.A.",
           "M.D.", "F.R.S.", "F.S.A.", "LL.B.", "S.T.P.", "D.D", "M.P."}

# Words mended by hand (scan slips that no rule catches): wrong -> right
FIX = {
    "lie": "he", "Lie": "He", "wa9": "was", "hisparents": "his parents", "whileyet": "while yet", "arid": "and",
    "Walsing- ham,and": "Walsingham, and", "lolo": "Iolo", "Morganwg's": "Morganwg’s", "JoiiN": "John", "contrymen": "countrymen",
    "tlie": "the", "tbe": "the", "aud": "and", "liis": "his", "liim": "him", "liave": "have",
    "Inogcn": "Inogen", "histoiy": "history",
}
LIE_OK = re.compile(r"\b(lie|lies|lying)\b")

# Sentences left out: hostile to a figure of Welsh history (Ifan's rule), or calling Arthur or Brutus a fable or myth.
HOSTILE = re.compile(r"\b(forger|forgeries|forgery|forged|impostor|imposture|imposition on the public|drunk|drunkard|"
                     r"drunkenness|intemperance|intemperate|dissipat\w+|profligate|debauch\w*|disreputable|notorious|"
                     r"infamous|villain\w*|scoundrel|knave|rascal|wretch|vicious|base character|bad character|"
                     r"mythical|mythological character|fabulous|fable[sd]?|fictitious|romance writers|romancers|"
                     r"entirely at variance with history|no foundation|apocryphal|spurious|credulity|credulous|"
                     r"superstitious|absurd\w*|ignoran\w+|barbar\w+|savage\w*|rude and|half-civilized|uncivilized|"
                     r"Celt\w*|vain|vanity|eccentric\w*|quarrel\w*|indolen\w+|insan\w+|madness|dishonest\w*|pretended|pretender|"
                     r"fraud\w*|plagiar\w+|lunatic|deceit\w*|deceive\w*|immoral\w*|vice|vices|disgrace\w*|shameful|"
                     r"worthless|contempt\w*|treacher\w+|traitor\w*|cruel\w*|coward\w*|sottish|tippl\w+|"
                     r"legend\w*|myth\b|myths)\b", re.I)
# HOSTILE only finds sentences to read (--cands); the sentences read and left out are CUT (by their first words),
# and a few hostile words inside a sentence that is kept are taken out by REPL.
CANDS = []
CUT = [
    "The whole story is related very circumstantially", "Other writers, treating of the same fable",
    "Dr. Owen Pughe, and Davies in his Mythology of the Druids, have treated of another Arthur",
    "Though the account of him given therein is generally considered fabulous",
    "This is the account given us by the Welsh Bruts, which differ from other romancers",
    "The same record furnishes us with a specimen of the rude and violent",
    "The Welsh Bruts contain a detailed account of his warlike exploits against the Saxons, but so embellished",
    "In 1646, he was in Oxford as chaplain to a regiment", "In one notice of him, it is stated that having past",
    "He remained here for some years, but at length his disreputable", "These ridiculous impostures were encouraged",
    "The Rev. Peter Roberts has satisfactorily proved from internal evidence, that the works attributed to Gildas",
    "It is a common reproach among the Welsh that the bishops of Wales", "In another Triad he is called one of the three “carnveddwon,”",
    "Another account however describes him as a very vicious",
    "That however was his morning work", "In his youth he is said to have been a notorious freebooter",
    "His former biographers have lamented his expatriation", "But being a person full of Welsh blood",
    "He was a bard, and is reported to have written an Ecclesiastical History of Britain, which was long lost",
    "His exploits are detailed at length in the Welsh Chronicles, but with so many fabulous",
    "The above account is all that can be depended upon for the true history of Arthur",
    "So singular has been his fate, that every writer", "Even Nennius must contribute",
    "It is necessary now that we should take a short view of Arthur in his romantic character",
    "The old antiquaries, among whom is Leland, seem never to have doubted",
    "David’s next act was a disgraceful one", "He would have been a prince of extraordinary worth",
    "For he commanded them to be brought to him one after another", "During these and other monstrous acts of cruelty",
    "Dr. Jones was very fond of extreme views", "This was followed by other gross libels",
    "In Strype’s Annals of the Reformation", "Though his pen was ready, and his answers acute", "His “Cyfammod Newydd,”", "His religious views, if not decidedly infidel",
]
REPL = [
    (", on account of his intractable disposition", " …"),
    ("(?s); this, however, Professor Rees has satisfactorily shewn to be an error.*?quite a distinct personage\\.", "; …"),
    ("; his rebellion however was the cause of great misery to his native country, from which it did not recover for a long period.", " …"),
    (", a character noted for his turbulence and dissolute habits.", " …"),
    ("his fanatical zeal", "his … zeal"),
    ("then a dissolute young man, who", "… who"),
    ("; while his countrymen have endeavoured to forget his treachery to Glyndwrdu, in the glorious performances of that day.", " …"),
    (", but leaving among his countrymen the character of a ruthless and cruel tyrant.", " …"),
    ("; Iestyn the son of Gwrgant being rejected for his worthless qualities.", " …"),
    ("an eccentric poet", "a … poet"),
    ("but so little did he resemble his brother in principles and conduct, that in the sixth year of his reign he was "
     "deposed by his subjects on account of his cruelty and injustice.", "…"),
    (", who was a very cruel king, and a great traitor to his country, for which he was dethroned;", " …;"),
    ("(?s)He was a prince of great spirit and abil\\w*, but his ambitious policy.*?put to death by him\\.",
     "He was a prince of great spirit and abilities …"),
    (", though unfortunately disgraced with much low scurrility and improper language", " …"),
    ("He pretended to be a prophet, and wrote", "He … wrote"),
    ("(?s)about the year 500, falling into disgrace on suspicion of adultery, was condemned to be torn by dogs; but escap\\S*\\s*ing she fled",
     "about the year 500, … fled"),
    ("and she continued for many ages an object of superstitious reverence", "and she continued for many ages an object of … reverence"),
    ("Arthur, this celebrated monarch, whose history is so overloaded with fabulous embellishment, that it is no easy "
     "matter to arrive at what is authentic, was born", "Arthur, this celebrated monarch, … was born"),
    ("(?s)The probability is that Arthur was a native of Devonshire or Cornwall, and of royal lineage, being the son of Uthyr",
     "… Arthur was of royal lineage, being the son of Uthyr"),
    ("Brutus, according to the fabulous accounts of the Welsh Bruts,", "Brutus, according to the … accounts of the Welsh Bruts,"),
    ("Camber, according to the fabulous history of the Bruts,", "Camber, according to the … history of the Bruts,"),
    ("The monkish writers abound in superstitious anecdotes of Brychan and his family, and there is",
     "… There is"),
    ("the fabulous birth and prophecies of Merddin", "the … birth and prophecies of Merddin"),
    ("according to the traditional fable of the neighbourhood", "according to the traditional … of the neighbourhood"),
]

# The site's person pages and the entry that tells of the same person (heading, then the first words of the entry).
# Read one by one (same person, same age); doubtful ones are left out.
LINKS = [
    ("beli-mawr", r"^Beli \(Mawr\)"), ("arawn", r"^Arawn:"), ("cynan-meiriadog", r"^Cynan \(Meiriadog\)"),
    ("cunedda", r"^Cunedda \(Wledig\)"), ("dwynwen", r"^Dwynwen:"), ("emrys-wledig", r"^Ambrosius \(Aurelius\)"),
    ("tathan", r"^Tathan:"), ("cadfan", r"^Cadvan:"), ("samson", r"^Samson:"), ("maelgwn-gwynedd", r"^Maelgwn \(Gwynedd\)"),
    ("dogfael", r"^Dogvael:"), ("cennydd", r"^Cennydd:"), ("seiriol", r"^Seiriol:"), ("tudno", r"^Tudno:"),
    ("pedrog", r"^Pedrog:"), ("dyfnwal-hen", r"^Dyvnwal \(Hen\)"), ("teilo", r"^Teilo:"), ("padarn", r"^Padarn:"),
    ("cybi", r"^Cybi:"), ("gwrthefyr", r"^Gwrthevyr: Gwrthevyr, who is called Wortiporius"),
    ("gwyddno-garanhir", r"^Gwyddno \(Garanhir\)"), ("cynfarch-oer", r"^Cynvarch \(Oer\)"), ("nudd-hael", r"^Nudd \(Hael\)"),
    ("mordaf-hael", r"^Mordav \(Hael\)"), ("eliffer-gosgorddfawr", r"^Eliver \(Gosgorddvawr\)"),
    ("rhydderch-hael", r"^Rhydderch \(Hael\)"), ("taliesin", r"^Taliesin: Taliesin, the most celebrated"),
    ("urien-rheged", r"^Urien \(Rheged\)"), ("cynan-garwyn", r"^Cynan \(Garwyn\)"), ("llywarch-hen", r"^Llywarch \(Hen\)"),
    ("cadwallon", r"^Cadwallawn \(ab Cadvan\)"), ("beuno", r"^Beuno:"), ("gwenhwyfar", r"^Gwenhwyvar: Gwenhwyvar, the daughter of Gwythyr"),
    ("olwen", r"^Olwen:"), ("glewlwyd", r"^Glewlwyd"), ("caradog-freichfras", r"^Caradawg \(Vreichvras\)"),
    ("tegau-eurfron", r"^Tegau \(Eurvron\)"), ("gwyn-ap-nudd", r"^Gwyn \(ab Nudd\)"), ("ceridwen", r"^Ceridwen:"),
    ("cadwaladr", r"^Cadwaladr \(Vendigaid\)"), ("melangell", r"^Melangell:"), ("morgan-mwynfawr", r"^Morgan \(Mwynvawr\)"),
    ("nennius", r"^Nennius:"), ("merfyn-frych", r"^Mervyn \(Vrych\)"), ("rhodri-mawr", r"^Rhodri \(Mawr\)"),
    ("idwal-foel", r"^Idwal \(Voel\)"), ("hywel-dda", r"^Hywel \(Dda\)"), ("morgan-hen", r"^Morgan \(Hen\)"),
    ("bleddyn-ap-cynfyn", r"^Bleddyn \(ab Cynvyn\)"), ("iestyn-ap-gwrgant", r"^Iestyn \(ab Gwrgant\)"),
    ("gruffudd-ap-cynan", r"^Gruffydd \(ab Cynan\)"), ("meilyr-brydydd", r"^Meilyr \(Brydydd\)"),
    ("geoffrey-of-monmouth", r"^Geoffrey \(of Monmouth\)"), ("owain-gwynedd", r"^Owain \(Gwynedd\): Owain \(Gwynedd,\) one of the most"),
    ("cynddelw", r"^Cynddelw \(Brydydd Mawr\)"), ("owain-cyfeiliog", r"^Owain \(Cyveiliog\)"),
    ("hywel-ab-owain", r"^Hywel \(ab Owain Gwynedd\)"), ("rhys-gryg", r"^Rhys \(Gryg\)"),
    ("madog-ap-gruffudd-maelor", r"^Madog \(ab Gruffydd Maelor\)"), ("ednyfed-fychan", r"^Ednyved \(Vychan\)"),
    ("dafydd-ap-llywelyn", r"^Davydd \(ab Llywelyn\): Davydd \(ab Llywelyn,\) was the younger son"),
    ("llywelyn-ap-gruffudd", r"^Llywelyn \(ab Gruffydd\): Llywelyn \(ab Gruffydd,\) the last"),
    ("gruffudd-ab-yr-ynad-coch", r"^Gruffydd \(ab yr Ynad Coch\)"), ("dafydd-ap-gruffudd", r"^Davydd \(ab Gruffydd\): Davydd \(ab Gruffydd,\) was the son of Gruffydd ab Llywelyn"),
    ("dafydd-ap-gwilym", r"^Davydd \(ab Gwilym\)"), ("owain-glyndwr", r"^Glyndwrdu \(Owen\)"), ("owain-tudur", r"^Tudor \(Owen\)"),
    ("tudur-aled", r"^Aled \(Tudur\)"), ("john-price", r"^Price \(Sir John"), ("richard-davies", r"^Davies \(Richard, D\. ?D\.\)"),
    ("robert-recorde", r"^Recorde \(Robert\)"), ("william-salesbury", r"^Salesbury \(William\)"), ("humphrey-llwyd", r"^Llwyd \(Humphrey\)"),
    ("hugh-myddelton", r"^Myddelton \(Sir Hugh\)"), ("john-penry", r"^Penry \(John\)"), ("george-herbert", r"^Herbert \(George"),
    ("morgan-llwyd", r"^Llwyd \(Morgan\)"), ("henry-vaughan", r"^Vaughan \(Henry\): Vaughan, \(Henry,\) who was known by the name of The Silurist"),
    ("ellis-wynne", r"^Wynne \(Ellis\)"), ("william-jones", r"^Jones \(William\): Jones, \(William,\) the eminent mathematician"),
    ("griffith-jones", r"^Jones \(Griffith\): Jones, \(Griffith,\) of Llanddowror"), ("theophilus-evans", r"^Evans \(Theophilus\)"),
    ("lewis-morris", r"^Morris \(Lewis\)"), ("richard-wilson", r"^Wilson \(Richard\)"), ("william-edwards", r"^Edwards \(William\): Edwards, \(William,\) an extraordinary"),
    ("richard-price", r"^Price \(Richard, D\.D\.\)"), ("goronwy-owen", r"^Owen \(Goronwy\)"), ("thomas-pennant", r"^Pennant \(Thomas\)"),
    ("owain-myfyr", r"^Jones \(Owen\): Jones, \(Owen,\) the distinguished"), ("thomas-charles", r"^Charles \(Rev\. Thomas"),
    ("william-owen-pughe", r"^Pughe \(William Owen"), ("christmas-evans", r"^Evans \(Christmas\)"),
    ("caswallon", r"^Caswallawn: Caswallawn, or Cassivelaunus"), ("lludd", r"^Lludd: Lludd, the eldest son of Beli"),
    ("pwyll", r"^Pwyll \(Pen Annwn\)"), ("rhiannon", r"^Rhianon:"), ("manawydan", r"^Manawydan:"), ("math", r"^Math \(ab Mathonwy\)"),
    ("arianrhod", r"^Arianrod:"), ("gronw-pebr", r"^Goronwy \(Bevr\)"), ("cynfelyn", r"^Cynvelyn \(Wledig\)"),
    ("bran-fendigaid", r"^Bran \(Vendigaid\)"), ("caratacus", r"^Caradawg: Caradawg, the son of Bran ab Llyr"),
    ("buddug", r"^Boadicea:"), ("macsen-wledig", r"^Maxen \(Wledig\)"), ("pelagius", r"^Morgan: Morgan, better known by the translated form of his name Pelagius"),
    ("coel-hen", r"^Coel \(Godebog\)"), ("elen-luyddog", r"^Elen \(Luyddawg\)"), ("brychan", r"^Brychan: Brychan, was the son of"),
    ("patrick", r"^Padrig: Padrig, the son of Mawon"), ("gwynllyw", r"^Gwynllyw \(Vilwr\)"),
    ("gwladys", r"^Gwladus: Gwladus, one of the daughters or grand-daughters of Brychan"), ("gildas", r"^Gildas \(Albanius\)"),
    ("brynach", r"^Brynach \(Wyddel\)"), ("dyfrig", r"^Dyvrig \(Beneurog\)"), ("rhun-ap-maelgwn", r"^Rhun: Rhun, the son of Maelgwn Gwynedd"),
    ("eilian", r"^Elian \(Geimiad\)"), ("tudwal", r"^Tudwal \(Bevr\)"), ("illtud", r"^Illtyd \(Varchawg\)"),
    ("cadwallon-lawhir", r"^Caswallawn \(Law Hir\)"), ("pabo-post-prydain", r"^Pabo:"),
    ("gwenddolau", r"^Gwenddoleu: Gwenddoleu, the son of Ceidio"), ("deiniol", r"^Deiniol \(Wyn\)"), ("non", r"^Non \(Vendigaid\)"),
    ("geraint-fab-erbin", r"^Geraint: Geraint, the son of Erbin"), ("brochwel-ysgithrog", r"^Brochwael \(Ysgythrog\)"),
    ("clydno-eidyn", r"^Clydno \(Eiddin\)"), ("elffin", r"^Elffin:"), ("cynon-ap-clydno", r"^Cynon: Cynon, the son of Clydno"),
    ("elidir-mwynfawr", r"^Elidr \(Mwynvawr\)"), ("talhaearn", r"^Talhaiarn:"), ("aneirin", r"^Aneurin:"), ("tewdrig", r"^Tewdrig:"),
    ("mynyddog-mwynfawr", r"^Mynyddog \(Eiddin\)"), ("asa", r"^Asav:"), ("cyndeyrn", r"^Cyndeyrn: Cyndeyrn, or St\. Kentigern"),
    ("owain-ab-urien", r"^Owain: Owain, the son of Uri[ec]n Rheged"), ("myrddin", r"^Merddin \(Wyllt\)"),
    ("uthr-bendragon", r"^Uthyr \(Pendragon\)"), ("eigr", r"^Eigyr:"), ("gwalchmai", r"^Gwalchmai: Gwalchmai, the son of Gwyar"),
    ("cai", r"^Cai: Cai, the son of Cynyr"), ("bedwyr", r"^Bedwyr:"), ("mabon", r"^Mabon \(ab Medron\)"), ("menw", r"^Menw:"),
    ("peredur", r"^Peredur: Peredur, the son of Eliver"), ("enid", r"^Enid:"), ("gwenfrewi", r"^Gwenvrewi:"), ("elfoddw", r"^Elvod:"),
    ("cadell-ap-rhodri", r"^Cadell: Cadell, one of the three sons of Rhodri Mawr"), ("anarawd", r"^Anarawd:"),
    ("owain-ap-hywel", r"^Owain: Owain, the son of Hywel Dda"), ("maredudd-ab-owain", r"^Meredydd: Meredydd, the son of Owain ab Hywel Dda"),
    ("llywelyn-ap-seisyll", r"^Llywelyn \(ab Sitsyllt\)"), ("gruffudd-ap-llywelyn", r"^Gruffydd \(ab Llywelyn ab Seisyllt\)"),
    ("rhys-ap-tewdwr", r"^Rhys \(ab Tewdwr Mawr\)"), ("rhygyfarch", r"^Rhyddmarch:"), ("gruffudd-ap-rhys", r"^Gruffydd \(ab Rhys ab Tewdwr\)"),
    ("caradog-llancarfan", r"^Caradawg: Caradawg, of Llangarvan"), ("gwenllian", r"^Gwenlliant: Gwenlliant, the daughter of Gruffydd ab Cynan"),
    ("madog-ap-maredudd", r"^Madog \(ab Meredydd ab Bleddyn\)"), ("madog", r"^Madog: Madog, the son of Owain Gwynedd"),
    ("madog-ap-llywelyn", r"^Madog: Madog, an illegitimate son of Llywelyn ab Gru"), ("walter-map", r"^Mapes \(Walter"),
    ("yr-arglwydd-rhys", r"^Rhys: Rhys, the son of Gruffydd ab Rhys, succeeded"), ("prydydd-y-moch", r"^Llywarch \(ab Llywelyn\)"),
    ("gerallt-gymro", r"^Giraldus \(de Barri\)"), ("llywelyn-fawr", r"^Llywelyn \(ab Iorwerth\)"),
    ("gwenwynwyn", r"^Gwenwynwyn: Gwenwynwyn, the son of Owain Cyveiliog"), ("meddygon-myddfai", r"^Rhiwallon: Rhiwallon, a celebrated physician"),
    ("iolo-goch", r"^Iolo \(Go[cg]h\)"), ("hywel-y-fwyall", r"^Hywel \(y Vwyall\): Hywel \(y Vwyall,\) Sir"),
    ("dafydd-ab-edmwnd", r"^Davydd \(ab Edmund\)"), ("gutun-owain", r"^Owain \(Guttyn\)"), ("lewys-glyn-cothi", r"^Lewis \(Glyn Cothi\)"),
    ("william-herbert", r"^Herbert \(William\): Herbert, \(William,\) earl of Pembroke"), ("guto-r-glyn", r"^Guto \(y Glyn\)"),
    ("sion-dafydd-rhys", r"^Rhys \(John David\)"), ("john-davies-mallwyd", r"^Davies \(John, D\. ?D\.\): Davies, \(John, D\. ?D\.\) was born at Llanverras"),
    ("rhys-prichard", r"^Prichard \(Rees\)"), ("edmwnd-prys", r"^Price \(Edmund\)"), ("edward-lhuyd", r"^Llwyd \(Edward\)"),
    ("daniel-rowland", r"^Rowlands \(Daniel\)"), ("howell-harris", r"^Harris \(Howel\)"),
    ("pantycelyn", r"^Williams \(William\): Williams, \(William,\) of Pantycelyn"), ("ieuan-fardd", r"^Evans \(Evan\)"),
    ("richard-pennant", r"^Pennant \(Richard\)"), ("twm-or-nant", r"^Edwards \(Thomas\)"),
    ("iolo-morganwg", r"^Williams \(Edward\): Williams, \(Edward,\) an eminent antiquary"),
    ("carnhuanawc", r"^Price \(Thomas\): Price, \(Thomas,\) so well known by his assumed designation of Carnhuanawc"),
    ("thomas-jones-pencerrig", r"^Jones \(Thomas\): Jones, \(Thomas,\) a painter"),
    ("twm-sion-cati", r"^Jones \(Thomas\): Jones, \(Thomas,\) a celebrated antiquary, poet, and genealogist, was a native of Tregaron"),
    ("cadog", r"^Cattwg \(Ddoeth\)"), ("dewi-sant", r"^David \(St\.\)"), ("john-evans-waunfawr", r"^Evans \(John\): Evans, \(John,\) an adventurous young man"),
]


ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ----------------------------------------------------------------------------------------------------------------------
# the scan: pages, heads, blocks

def is_head(s):
    t = re.sub(r"[\^\*•«»£\}\{]", "", s).strip()
    if not t or len(t) > 70:
        return False
    if re.search(r"[a-z]{3,}", t) and not re.fullmatch(r"[A-Z][A-Z' ,\.]+\s+[Il1]{2,3}", t):
        return False
    # "GORONW GORONWY,  177" / "JOHNES,  251" / "DAVIS.  Ill" (a head without the dash)
    if re.fullmatch(r"[A-Z][A-Z'’ ]+[,\.]?\s+[\dIl]{2,3}", t) or re.fullmatch(r"[\dIl]{2,3}\s+[A-Z][A-Z'’ ]+[,\.]?", t):
        return True
    if DASH in t and re.search(r"[A-Z]{3,}\s*" + DASH + r"\s*[A-Z]", t):
        return True
    # "492  TREVOR." / "YSTYFFAN.  553" / "}0  ADDA"
    if re.match(r"^\S{1,4}\s{2,}[A-Z][A-Z'\. ]{2,}\.?\s*$", t) and re.search(r"\d", t.split()[0]):
        return True
    if re.match(r"^[A-Z][A-Z'\. ]{2,}\.\s{2,}\S{1,4}$", t) and re.search(r"\d", t.split()[-1]):
        return True
    return False


def junk(s):
    t = s.strip()
    if "Digitized by" in t or re.fullmatch(r"(Google|\W*G\s*o\s*o\s*g\s*l\s*e\W*|VjOOQIC|\^oogle|byGoogle)", t, re.I):
        return True
    if re.fullmatch(r"\d{1,3}\s+[A-Za-z]{1,2}\.?", t):      # signature "2 A"
        return True
    if re.fullmatch(r"\S{1,3}", t) and not re.fullmatch(r"[A-Za-z]{2,3}\.?", t):
        return True
    return False


def body_lines(path, start_word):
    lines = open(path, encoding="utf-8").read().split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("AARON,"))
    j = next(k for k, l in enumerate(lines) if l.startswith("NOTES  AND"))
    out = []
    for l in lines[i:j]:
        l = l.replace("­", "-")
        if is_head(l) or junk(l):
            out.append("")
            continue
        out.append(re.sub(r"\s+", " ", l).strip())
    return out


LINE_HEAD = re.compile(r"^[A-Z][A-Z'’\-]{2,}(?:\s+[A-Z][A-Z'’\-]+)*,?\s*\((?:[A-Z][A-Za-z]*|\s|,|\.)+\)?")


def blocks(lines):
    """Paragraphs: a blank line parts them, and so does a headword at the start of a line after a full stop."""
    out, cur = [], []
    for l in lines:
        if l and cur and LINE_HEAD.match(l) and re.search(r"[\.\)]$", cur[-1]):
            out.append(cur)
            cur = []
        if l:
            cur.append(l)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def join_lines(ls):
    s = ""
    for l in ls:
        if s.endswith("-") and not s.endswith(" -") and re.match(r"[a-z]", l):
            s = s[:-1] + l
        elif s:
            s += " " + l
        else:
            s = l
    return s


HEAD_RE = re.compile(r"^((?:[A-Z][A-Z'’\-]+|ST\.|ST)(?:\s+(?:[A-Z][A-Z'’\-]*|DE|AB|AP|O|Y))*)\s*(?=[,(\.;]|\s+\()")


def headword(text):
    m = HEAD_RE.match(text)
    if not m:
        return None
    hw = m.group(1).strip()
    hw = re.sub(r"(?<=[A-Z])(II|Ii|ii)(?=[A-Z])|^(II|Ii)(?=[A-Z])", "H", hw)     # H read as II
    if all(t in SMALL or t in {"YN", "I"} for t in hw.split()):
        return None
    if len(hw.replace(" ", "")) < 2 or hw in {"A", "I", "II", "MS", "MSS", "AD", "BC", "D", "AND", "THE", "YN", "YR", "Y", "O"}:
        return None
    return hw


def entries(path):
    """[[headword, letter, [paragraphs]]] (the first paragraph without its headword), and the Additions apart."""
    lines = body_lines(path, "AARON,")
    k = next(i for i, l in enumerate(lines) if l.startswith("ADDITIONS"))
    out = []
    for main_sect, sect in ((True, lines[:k]), (False, lines[k + 1:])):
        ents = []
        letter = "A"
        for b in blocks(sect):
            text = join_lines(b)
            hw = headword(text)
            if hw and main_sect and ents:
                h0 = hw[0]
                if h0 < letter or ABC.index(h0) > ABC.index(letter) + 2:
                    hw = None
            if hw:
                if main_sect:
                    letter = hw[0]
                ents.append([hw, letter if main_sect else "+", [text[len(hw):]]])
            elif ents:
                prev = ents[-1][2][-1]
                if re.match(r"^[a-z(\[,;:\.]", text) or not re.search(r"[\.\?!:\"”'’\)]$", prev):
                    ents[-1][2][-1] = (prev[:-1] + text) if prev.endswith("-") and re.match("[a-z]", text) else prev + " " + text
                else:
                    ents[-1][2].append(text)
        out.append(ents)
    return out


# ----------------------------------------------------------------------------------------------------------------------
# the vote between the two scans

def words_of(s):
    return re.findall(r"\S+", s)


def core(w):
    return re.sub(r"^[^\w]+|[^\w]+$", "", w)


class Known:
    def __init__(self, vocab, own):
        self.vocab, self.own = vocab, own

    def __call__(self, w):
        c = core(w)
        if not c:
            return True
        if re.search(r"\d", c):
            return bool(re.fullmatch(r"\d+(st|nd|rd|th|d)?", c))
        if re.search(r"[^A-Za-z'’\-À-ſ\.]", c):
            return False
        lc = c.lower().replace("’", "'")
        return self.vocab[lc] > 0 or self.own[lc] >= 3


def bad(w, known):
    """A token that is surely a scan slip: unknown, a speck, a stray figure or mark."""
    if w in ("—", "&", "&c.", "…", "-", "a", "A", "I", "&c"):
        return False
    if not core(w) or re.fullmatch(r"[^\w]*\w[^\w]*", w) and not re.fullmatch(r"[^\w]*[aAI][^\w]*", w):
        return True
    return not known(w)


def unk_chars(ws, known):
    return sum(max(2, len(w)) for w in ws if bad(w, known))


def vote(a, b, known):
    """a: paragraph of the cleaner scan; b: the same text in the other scan."""
    wa, wb = words_of(a), words_of(b)
    if not wb:
        return a
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    out = []
    ops = sm.get_opcodes()
    for k, (op, i1, i2, j1, j2) in enumerate(ops):
        A, B = wa[i1:i2], wb[j1:j2]
        inside = 0 < k < len(ops) - 1
        if op == "equal" or not B:
            out += A
        elif op == "replace" and len(A) == len(B):
            for x, y in zip(A, B):
                out.append(y if (bad(x, known) and not bad(y, known)) else x)
        elif op == "replace":
            ua, ub = unk_chars(A, known), unk_chars(B, known)
            la, lb = len("".join(A)), len("".join(B))
            out += B if (ub < ua and lb <= la * 2 + 8 and (inside or lb <= la + 6)) else A
        elif op == "insert":
            # words the cleaner scan lost (a torn margin): taken when the other scan reads them well
            lb = len("".join(B))
            out += B if (inside and 2 <= len(B) <= 30 and unk_chars(B, known) <= 0.15 * lb) else []
        else:
            out += A
    return " ".join(out)


def same_entry(h1, ps1, h2, ps2):
    """The two scans' entries are one entry only if the headwords and the words are alike."""
    if difflib.SequenceMatcher(None, h1.replace(" ", ""), h2.replace(" ", "")).ratio() < 0.6:
        return False
    w1, w2 = words_of(" ".join(ps1)), words_of(" ".join(ps2))
    if not w1 or not w2:
        return False
    sm = difflib.SequenceMatcher(None, w1, w2, autojunk=False)
    same = sum(b.size for b in sm.get_matching_blocks())
    return same >= 0.6 * len(w1) and same >= 0.3 * len(w2)


def pair(ea, eb):
    """Pair the entries of the two scans by headword, in order; an entry left over is looked for near where it
    should be (a run of entries with the same headword, JONES or EVANS, defeats the first pass)."""
    ka = [e[0] for e in ea]
    kb = [e[0] for e in eb]
    sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
    got = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for i, j in zip(range(i1, i2), range(j1, j2)):
                if same_entry(ea[i][0], ea[i][2], eb[j][0], eb[j][2]):
                    got[i] = j
    used = set(got.values())
    last = 0
    for i in range(len(ea)):
        if i in got:
            last = got[i] - i
            continue
        for j in sorted(range(max(0, i + last - 25), min(len(eb), i + last + 26)), key=lambda j: abs(j - i - last)):
            if j not in used and same_entry(ea[i][0], ea[i][2], eb[j][0], eb[j][2]):
                got[i] = j
                used.add(j)
                break
    return got


# ----------------------------------------------------------------------------------------------------------------------
# mending

def quotes(s):
    """Straight double quotes to curly: sure openers and closers by their neighbours, the rest by turns."""
    out, opened = [], False
    parts = s.split('"')
    for i in range(len(parts) - 1):
        part, nxt = parts[i], parts[i + 1]
        before = part[-1:] if part else " "
        after = nxt[:1] if nxt else " "
        if before in " (—[" and after not in " ,.;:)":
            o = True
        elif before not in " (—[" and (after in " ,.;:)?!—" or not nxt):
            o = False
        else:
            o = not opened
        if o:
            out.append(part.rstrip() + (" " if part.strip() and not part.rstrip().endswith(("(", "—")) else "") + "“")
            parts[i + 1] = nxt.lstrip()
        else:
            out.append(part.rstrip() + "”")
        opened = o
    out.append(parts[-1])
    return "".join(out)


def mend_i(s):
    """The capital I of Welsh names read as l: lorwerth, lestyn, leuan, Ilywel (Hywel)."""
    s = re.sub(r"\bl(?=(orwerth|estyn|euan|euav|eu\b|olo\b|dwal|than|thel|ddon|nyr|al\b|eithon|ago|onawr))", "I", s)
    s = re.sub(r"\bIlyw(?=el)", "Hyw", s)
    return s


def scrub(s):
    """Scan specks and slips that no word list catches."""
    s = s.replace("**", '"').replace("\\v", "w").replace("wTas", "was").replace("fF", "ff")
    s = re.sub(r"(?<=\d)[GC](?=\d)|(?<=\b\d)[GC](?=\d)|(?<=\d\d)[GC]\b", "6", s)
    s = re.sub(r"[\^•©{}<_]|(?<=\w)\*|\*(?=\w)", lambda m: " " if m.group(0) == "_" else "", s)
    s = re.sub(r"(?<!\S)\*+(?!\S)|(?<=\s)[’'](?=\s)", "", s)
    s = re.sub(r"\b(the|of|ab|ap|and|at|or|called|prince|as|in|to|by|from)([A-Z][a-z])", r"\1 \2", s)
    return s


def mend(s):
    s = scrub(s)
    s = s.replace(" ,", ",").replace(" ;", ";").replace(" :", ":").replace(" .", ".")
    s = re.sub(r"\s+([,;:\.\)])", r"\1", s)
    s = re.sub(r"\(\s+", "(", s)
    s = quotes(s.replace("«", '"').replace("»", '"').replace("“", '"').replace("”", '"').replace(",,", '"'))
    s = s.replace("'", "’")
    s = mend_i(s)
    s = re.sub(r"\bA\.\s?I\)\.", "A.D.", s)
    s = re.sub(r"\bA\.\s?D\.", "A.D.", s)
    s = re.sub(r"(?<=[a-z]),(?=[A-Za-z])", ", ", s)
    s = re.sub(r"(?<=[a-z]);(?=[A-Za-z])", "; ", s)
    s = re.sub(r"\s{2,}", " ", s)
    return s.strip()


def table(s):
    for a, b in FIX.items():
        if a == "lie" or a == "Lie":
            continue
        s = re.sub(r"(?<![\w’'])" + re.escape(a) + r"(?![\w’'])", b, s)
    # "lie" for "he": only where a verb follows ("lie was", "lie became") or at a sentence start
    s = re.sub(r"\b([Ll])ie (was|is|had|has|became|went|died|wrote|left|lived|took|married|returned|appears|seems|"
               r"obtained|received|published|settled|removed|then|also|afterwards|still|did|made|gave|could|would|"
               r"held|says|states|resided|continued|entered|lies?d?)\b",
               lambda m: ("H" if m.group(1) == "L" else "h") + "e " + m.group(2), s)
    s = re.sub(r"(^|[\.;:] )Lie\b", r"\1He", s)
    s = re.sub(r"\b(who|which|and|he|poet|bard) nourished\b", r"\1 flourished", s)
    return s


def title_word(w, first):
    u = re.sub(r"[^A-Z]", "", w)
    if w in KEEPCAP or (u and all(c in "IVXL" for c in u) and len(u) <= 4 and u not in {"L", "LI", "LL", "VI"} and len(w) > 1
                        and w.rstrip(".,)") in {"II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII"}):
        return w
    if not first and w.upper().strip(",.()") in SMALL:
        return w.lower()
    if re.fullmatch(r"[A-Z]\.?,?", w):
        return w
    out, up = "", True
    for ch in w:
        if ch.isalpha():
            out += ch.upper() if up else ch.lower()
            up = False
        else:
            out += ch
            up = ch in "-(" or (ch in "’'" and out[:-1].lower() in {"o"})
    out = re.sub(r"^Mc([a-z])", lambda m: "Mc" + m.group(1).upper(), out)
    return out


def name_case(s, first_cap=True):
    s = re.sub(r"(?<![A-Za-z])!(?=[A-Za-z])", "I", s)
    s = re.sub(r"(?<=[A-Z])(II|Ii|ii)(?=[A-Z])|\b(II|Ii)(?=[A-Z]{2})", "H", s)
    s = s.replace("(SX.", "(ST.").replace("SX.", "ST.").replace("Sx.", "St.").replace("SIE,", "SIR,").replace("SIN'RICIIARD", "SIR RICHARD").replace("SIR'RICIIARD", "SIR RICHARD")
    ws = s.split(" ")
    out = " ".join(title_word(w, i == 0 and first_cap) for i, w in enumerate(ws))
    out = re.sub(r"\bL(?=(euan|euav|orwerth|estyn|olo|dwal)\b)", "I", out)
    return out


OWN = collections.Counter()


def smart_join(s):
    """'GRUFF YDD' -> 'GRUFFYDD' where the joined word is the one the book uses."""
    toks = s.split(" ")
    out = [toks[0]] if toks else []
    for t in toks[1:]:
        a, b = re.sub(r"\W", "", out[-1]).lower(), re.sub(r"\W", "", t).lower()
        if a and b and not out[-1].endswith(",") and OWN[a + b] >= 2 and (OWN[a] < 5 or OWN[b] < 5):
            out[-1] += t
        else:
            out.append(t)
    return " ".join(out)


def split_head(rest, hw):
    """hw 'ALED', rest ', (TUDUR) an eminent bard' -> heading 'Aled (Tudur)', text 'Aled, (Tudur) an eminent bard'."""
    head = name_case(hw)
    m = re.match(r"^\s*,?\s*(\([^)]{1,60}\))", rest)
    if m and not re.search(r"\b[a-z]{3,}\b", m.group(1).replace("verch", "").replace("ferch", "")):
        inner = m.group(1)
        inner2 = "(" + smart_join(inner[1:-1].strip()) + ")"
        rest = rest.replace(inner, inner2, 1)
        inner = inner2
        pn = name_case(re.sub(r"[,\s]+$", "", inner[1:-1].strip()), False)
        head += " (" + pn + ")"
        rest = rest.replace(inner, "(" + name_case(inner[1:-1].strip(), False) + ")", 1)
    rest = re.sub(r"^\(", " (", rest)
    rest = re.sub(r"^([A-Z])(?=[\s,(])", lambda m: "" if hw.endswith(m.group(1)) else m.group(1), rest)
    return head, head.split(" (")[0] + rest


ABBR = re.compile(r"\b(Dr|Mr|Mrs|St|Rev|Ven|Messrs|Myv|Arch|vol|Vol|p|pp|ii|iii|iv|ch|chap|MS|MSS|viz|i\.e|Esq|Sir|No|Bp|A\.D|B\.C|[A-Z])\.\s")


def sentences(p):
    p = ABBR.sub(lambda m: m.group(1) + ".\u0001", p)
    return [x.replace("\u0001", " ") for x in re.split(r"(?<=[\.\?!”\)])\s+(?=[A-Z“\(])", p)]


def cut_hostile(p, cuts):
    ss = sentences(p)
    keep = []
    for s in ss:
        if any(s.startswith(c) for c in CUT):
            cuts.append(s)
            if not keep or keep[-1] != "…":
                keep.append("…")
        else:
            keep.append(s)
        if HOSTILE.search(s) and not any(s.startswith(c) for c in CUT):
            CANDS.append(s)
    out = " ".join(keep).strip()
    for a, b in REPL:
        out = re.sub(a, b, out) if a.startswith("(?") else out.replace(a, b)
    return out if out != "…" else ""


# ----------------------------------------------------------------------------------------------------------------------

def wc(ps):
    return sum(len(p.split()) for p in ps)


def library_vocab():
    vocab = collections.Counter()
    for f in os.listdir(OUTDIR):
        if f.endswith(".json") and f != NAME + ".json":
            for ch in json.load(open(os.path.join(OUTDIR, f), encoding="utf-8"))["chapters"]:
                for p in ch.get("english", []):
                    vocab.update(w.lower() for w in re.findall(r"[A-Za-z']+", p))
    return vocab


def group(ents, lo=7000, hi=12500):
    """Parts: a letter (or a run of small letters) to a part; a big letter is cut at a headword."""
    by = collections.OrderedDict()
    for e in ents:
        by.setdefault(e[3], []).append(e)
    parts, cur = [], []

    def size(es):
        return sum(wc(e[1]) for e in es)

    for L, es in by.items():
        n = size(es)
        if n > hi:
            if cur and size(cur) >= 5000:
                parts.append(cur)
                cur = []
            run, acc = [], 0
            if cur and parts and size(parts[-1]) + size(cur) <= hi:
                parts[-1] += cur
            elif cur:
                run, acc, n = cur, size(cur), n + size(cur)
            cur = []
            k = -(-n // 10000)
            target = n / k
            for i, e in enumerate(es):
                run.append(e)
                acc += wc(e[1])
                if acc >= target and size(es[i + 1:]) > target * 0.5:
                    parts.append(run)
                    run, acc = [], 0
            if run:
                parts.append(run)
        else:
            if cur and size(cur) + n > hi:
                parts.append(cur)
                cur = []
            cur += es
            if size(cur) >= lo:
                parts.append(cur)
                cur = []
    if cur:
        if parts and size(cur) < 3000:
            parts[-1] += cur
        else:
            parts.append(cur)
    return parts


def segment(w, vocab, most=6):
    """'Astheswordreachedthewater' -> ['As', 'the', 'sword', 'reached', 'the', 'water'] (every piece a common word)."""
    lw = w.lower()
    n = len(lw)
    best = [None] * (n + 1)
    best[0] = (0, [])
    for i in range(n):
        if best[i] is None:
            continue
        for j in range(i + 1, min(n, i + 14) + 1):
            piece = lw[i:j]
            c = vocab[piece]
            if c >= (40 if len(piece) > 2 else 400) or piece in ("a", "i") and c:
                sc = (best[i][0] + 1, best[i][1] + [w[i:j]])
                if best[j] is None or sc[0] < best[j][0]:
                    best[j] = sc
    if best[n] and 2 <= best[n][0] <= most:
        return best[n][1]
    return None


HEAD_FIX = {"COTII": "COTH", "ETJRVYL": "EURVYL", "MAWAK": "MAWAN", "AELHAIARN": "AELHAIARN"}


def join_head(hw):
    """'AVAR W Y' -> 'AVARWY': the scan breaks the spaced capitals of a headword; a Roman figure stays apart."""
    toks = hw.split()
    out = [toks[0]]
    for t in toks[1:]:
        if re.fullmatch(r"I{1,3}|IV", t) or (len(t) >= 5 and len(out[-1]) >= 5):
            out.append(t)
        else:
            out[-1] += t
    hw = " ".join(out)
    return HEAD_FIX.get(hw, hw)


def best_head(h1, h2, own):
    def score(h):
        return sum(own[t.lower()] for t in re.findall(r"[A-Za-z]+", h)) / max(1, len(h.split()))
    return h2 if h2 and score(h2) > score(h1) else h1


def add_links(chs):
    """Each person page in LINKS gets a "Read it in full" button to the part that holds its entry (`also`), unless
    another book of the library already gives it one (FOR_PAGE: the first book wins)."""
    sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
    import data as D            # noqa: E402
    import library as LIB       # noqa: E402
    people = {p[0] for p in D.PEOPLE}
    taken = {k for k, (b, _) in LIB.FOR_PAGE.items() if b["id"] != NAME}
    firsts = []
    for c in chs:
        ps = c["english"]
        for i, p in enumerate(ps):
            if p.startswith("## ") and i + 1 < len(ps):
                firsts.append((p[3:] + ": " + ps[i + 1], c))
    n, missing, had = 0, [], []
    for pid, rx in LINKS:
        page = "person-" + pid + ".html"
        hits = [c for t, c in firsts if re.search(rx, t)]
        if pid not in people or not hits:
            missing.append(pid)
            continue
        if page in taken:
            had.append(pid)
            continue
        also = hits[0].setdefault("also", [])
        if page not in also:
            also.append(page)
            n += 1
    print("person pages linked:", n, "| already had a button:", len(had), "| not found:", missing)


def main(p1, p2):
    A, Aadd = entries(p1)
    B, Badd = entries(p2)
    print("entries:", len(A), len(B), "additions:", len(Aadd), len(Badd))
    vocab = library_vocab()
    own = collections.Counter()
    for es in (A, B, Aadd, Badd):
        for e in es:
            for p in e[2]:
                own.update(w.lower().replace("’", "'") for w in re.findall(r"[A-Za-z'’]+", p))
    known = Known(vocab, own)
    cuts = []
    result = []
    for ea, eb in ((A, B), (Aadd, Badd)):
        pr = pair(ea, eb)
        out = []
        for i, (hw, L, ps) in enumerate(ea):
            other = eb[pr[i]] if i in pr else None
            if other and not same_entry(hw, ps, other[0], other[2]):
                other = None
            if other:
                hw = best_head(hw, other[0], own)
                ob = other[2]
                if len(ob) == len(ps) and all(0.8 <= len(x) / max(1, len(y)) <= 1.25 for x, y in zip(ps, ob)):
                    ps = [vote(x, y, known) for x, y in zip(ps, ob)]
                else:       # a torn page breaks paragraphs in one scan: vote the whole entry as one
                    ps = [vote(" ".join(ps), " ".join(ob), known)]
            out.append([hw, L, ps])
        result.append(out)
    allp = [p for es in result for e in es for p in e[2]]
    own2 = collections.Counter(w.lower() for p in allp for w in re.findall(r"[A-Za-z]+", p))
    OWN.update(own2)
    fixw = SP.speller(vocab, own2)

    def spell(m):
        w = m.group(0)
        if w[0].isupper() or own2[w.lower()] >= 2 or len(w) < 4:
            return w
        return fixw(m)

    def unrun(m):
        w = m.group(0)
        if len(w) < 7 or vocab[w.lower()] or own2[w.lower()] >= 2:
            return w
        parts = segment(w, vocab)
        return " ".join(parts) if parts else w

    final = []
    for es in result:
        fes = []
        for hw, L, ps in es:
            hw = join_head(smart_join(re.sub(r"\s+", " ", hw).strip()))
            ps2 = []
            head = None
            for k, p in enumerate(ps):
                p = table(p)
                p = re.sub(r"(?<=[a-z])(?=(?:his|the|of|and)[A-Z][a-z])|(?<=[a-z]{2})(?=[A-Z][a-z]{2,})", " ", p) if False else p
                p = re.sub(r"[A-Za-z]+", unrun, p)
                p = re.sub(r"[A-Za-z]+", spell, p)
                if k == 0:
                    head, p = split_head(p, hw)
                p = cut_hostile(mend(p), cuts)
                if p:
                    ps2.append(p)
            if ps2:
                fes.append([head, ps2, head.split(" (")[0], L])
        final.append(fes)
    main_e, add_e = final
    chs = []
    for n, es in enumerate(group(main_e), 1):
        a, z = es[0][2], es[-1][2]
        if a == z or a.split()[0] == z.split()[0]:
            a, z = es[0][0], es[-1][0]
        la, lz = es[0][3], es[-1][3]
        whole_a = es[0] is next(e for e in main_e if e[3] == la)
        whole_z = es[-1] is [e for e in main_e if e[3] == lz][-1]
        if whole_a and whole_z:
            en = cy = la if la == lz else la + "–" + lz
        else:
            en, cy = a + " to " + z, a + " i " + z
        paras = []
        for h, ps, _, _ in es:
            paras.append("## " + h)
            paras += ps
        chs.append({"id": "part-%d" % n, "en": en, "cy": cy, "english": paras})
    paras = []
    for h, ps, _, _ in add_e:
        paras.append("## " + h)
        paras += ps
    chs.append({"id": "part-%d" % (len(chs) + 1), "en": "Additions", "cy": "Ychwanegiadau", "english": paras})
    add_links(chs)
    fn = os.path.join(OUTDIR, NAME + ".json")
    json.dump({"chapters": chs}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(NAME, len(chs), "parts:", [(c["en"], wc(c["english"])) for c in chs])
    print("sentences left out:", len(cuts))
    if "--cands" in sys.argv:
        for c in CANDS:
            print("  CAND:", c[:300])
    if "--cuts" in sys.argv:
        for c in cuts:
            print("  CUT:", c[:300])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
