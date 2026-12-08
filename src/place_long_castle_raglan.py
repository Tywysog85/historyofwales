"""Castell Rhaglan, Raglan Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "rhaglan"
(places2.py), so the page is place-rhaglan.html. It replaces the shorter write-up that was in src/place_long_tudor.py and
the village top-up in src/place_grow_tudor.py (their CITES stay there and are reused; the top-up's two facts are here).

The new sources for the whole Raglan set (prefix rg-) are all kept here. Each was opened and read on 23 November 2026:
William Coxe's Historical Tour in Monmouthshire (1801), chapters 15, 16 and 19; J. R. Phillips's Memoirs of the Civil War
in Wales and the Marches (1874), both volumes, with the siege letters of June to August 1646 (vol. II, document XCV);
Howell T. Evans, Wales and the Wars of the Roses (1915); and the Guto'r Glyn edition at gutorglyn.net (poems 19, 20, 21,
23 and 24, with Barry J. Lewis's notes and translations, and the patron notes on William ap Thomas and William Herbert).
Left out for want of a source I could open: the name "Gwilym Ddu" for William Herbert, any lines of Lewys Glyn Cothi's
own poems to him (only their existence is cited), and the "devil of Gwent" line and other hard words about Herbert in the
patron note (EDITORIAL.md: nothing negative about the people of Welsh history).
"""
from person_long_common import src

LONG, CITES = {}, {}

_COXE = "https://archive.org/details/historicaltourin00coxe"
_COXEBY = ("William Coxe, T. Cadell and W. Davies, London, 1801", "William Coxe, T. Cadell a W. Davies, Llundain, 1801")
_PH1 = "https://archive.org/details/memoirsofcivilwa01philiala"
_PH2 = "https://archive.org/details/memoirsofcivilwa02philiala"
_PHBY = ("John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874")
_EV = "https://archive.org/details/cu31924028052441"
_EVBY = ("Howell T. Evans, Cambridge University Press, 1915", "Howell T. Evans, Gwasg Prifysgol Caergrawnt, 1915")
_GG = "https://www.gutorglyn.net/gutorglyn/poem/?poem-selection="
_GGBY = ("Guto’r Glyn, ed. Barry J. Lewis, gutorglyn.net (Centre for Advanced Welsh and Celtic Studies)",
         "Guto’r Glyn, gol. Barry J. Lewis, gutorglyn.net (Canolfan Uwchefrydiau Cymreig a Cheltaidd)")


def _s(key, short, title, by, note_en, note_cy, url):
    CITES[key] = src(short[0], short[1], title, by[0], by[1], note_en, note_cy, url=url)


_CX = ("Coxe, Monmouthshire, 1801", "Coxe, Sir Fynwy, 1801")
_s("rg-coxe-castle", _CX, "An Historical Tour in Monmouthshire, chapter 15, pp. 136–140: Raglan Castle", _COXEBY,
   "The ruins, with the citadel, are not less than a third of a mile round; the citadel, a six-sided tower with bastions "
   "and a moat, joined to the castle by a drawbridge, ‘was called Melyn y Gwent, or the yellow tower of Gwent, and when "
   "entire was five stories high’; it was ringed by raised walks whose walls had niches once holding statues of the Roman "
   "emperors; the castle is faced with smooth grey freestone; the grand entrance is a gothic portal between two massive "
   "towers, with grooves for two portcullises; the kitchen has a vast fireplace; the hall, ‘built in the days of queen "
   "Elisabeth’, is sixty feet long and twenty-seven wide, with the arms of the first marquis of Worcester and the motto "
   "‘Mutare vel timere sperno’, ‘I scorn either to change or fear’; in the second court stood a marble fountain with the "
   "statue of a white horse; the terrace by the citadel ‘was much admired by king Charles the first’; Churchyard in queen "
   "Elizabeth’s reign wrote of ‘a famous castle fine, That Raggland hight, stands moted almost round, Made of freestone, "
   "upright as straight as line, Whose workmanship in beautie doth abound’; its building is chiefly the work of Sir "
   "William ap Thomas and his son the earl of Pembroke; the first marquis kept a household ‘like the retinue of a "
   "sovereign rather than a subject’.",
   "Mae’r adfeilion, gyda’r gaer fewnol, o leiaf draean milltir o’u cwmpas; roedd y gaer fewnol, tŵr chweochrog â "
   "bastiynau a ffos, wedi’i chysylltu â’r castell gan bont godi, ac fe’i gelwid ‘Melyn y Gwent, neu dŵr melyn Gwent’, a "
   "phan oedd yn gyfan roedd yn bum llawr o uchder; o’i chwmpas roedd rhodfeydd uchel â chilfachau a fu’n dal cerfluniau "
   "o ymerawdwyr Rhufain; mae’r castell wedi’i wynebu â cherrig nadd llwyd llyfn; y brif fynedfa yw porth gothig rhwng dau "
   "dŵr anferth, â rhigolau i ddau borthcwlis; mae lle tân enfawr yn y gegin; codwyd y neuadd yn nyddiau’r frenhines "
   "Elisabeth, trigain troedfedd o hyd a saith troedfedd ar hugain o led, ag arfau ardalydd cyntaf Caerwrangon a’r arwyddair "
   "‘Mutare vel timere sperno’, ‘Gwrthodaf newid neu ofni’; yn yr ail gwrt safai ffynnon farmor â cherflun o geffyl gwyn; "
   "roedd y Brenin Siarl I yn edmygu’r teras yn fawr; canodd Churchyard yn oes Elisabeth am gastell enwog Rhaglan, bron "
   "â ffos yr holl ffordd o’i gwmpas, o gerrig nadd mor syth â llinyn, a’i grefftwaith yn llawn harddwch; Syr William ap "
   "Thomas a’i fab iarll Penfro a’i cododd gan mwyaf; roedd teulu’r ardalydd cyntaf fel gosgordd brenin yn hytrach na deiliad.",
   _COXE)
_s("rg-coxe-owners", _CX, "An Historical Tour in Monmouthshire, chapter 15, pp. 140–144: the lords of Raglan", _COXEBY,
   "Dugdale says Richard Strongbow gave the castle and manor of Raglan to Walter Bloet in the reign of Henry II; Sir "
   "William ap Thomas, son of Thomas ap Gwillim ap Jenkin, held it under Henry V; Edward IV gave the young earl of "
   "Richmond (Henry VII) into William Herbert’s keeping, and ‘Richmond was detained for some time in the castle of Raglan, "
   "and treated with great humanity and attention’; taken at Danes Moor in 1469, Herbert, laying his head on the block, "
   "said: ‘Let me die, for I am old, but save my brother, who is young, lusty, and hardy, mete and apt to serve the "
   "greatest prince in Christendom’; his son William gave up the earldom of Pembroke and was made earl of Huntingdon in "
   "1479; dying in 1491 without a son, his daughter and heir Elizabeth brought Raglan to her husband Sir Charles Somerset, "
   "later the first earl of Worcester, privy councillor, admiral, knight of the garter, lord chamberlain and ambassador, "
   "who died in 1526 and was buried at Windsor; Raglan stayed the chief home of his line and, its defences being better "
   "made than the others to stand artillery, was long the chief fortress of Monmouthshire.",
   "Dywed Dugdale i Richard Strongbow roi castell a maenor Rhaglan i Walter Bloet yn oes Harri II; Syr William ap Thomas, "
   "mab Thomas ap Gwilym ap Siencyn, a’i daliai yn oes Harri V; rhoddodd Edward IV iarll ifanc Richmond (Harri VII) yng "
   "ngofal William Herbert, a chadwyd Richmond am beth amser yng nghastell Rhaglan a’i drin â mawr garedigrwydd a gofal; "
   "wedi’i ddal yn Danes Moor yn 1469, dywedodd Herbert wrth roi ei ben ar y blocyn: ‘Gadewch i mi farw, oherwydd hen wyf, "
   "ond achubwch fy mrawd, sy’n ifanc, yn heini ac yn wydn, yn deilwng i wasanaethu tywysog mwyaf Cred’; rhoddodd ei fab "
   "William iarllaeth Penfro i fyny a’i wneud yn iarll Huntingdon yn 1479; pan fu farw yn 1491 heb fab, daeth Rhaglan drwy "
   "ei ferch a’i aeres Elizabeth i’w gŵr Syr Charles Somerset, iarll cyntaf Caerwrangon yn ddiweddarach, cyfrin-gynghorydd, "
   "llyngesydd, marchog y gardas, arglwydd siambrlen a llysgennad, a fu farw yn 1526 ac a gladdwyd yn Windsor; Rhaglan oedd "
   "prif gartref ei linach, a chan fod ei amddiffynfeydd yn well na’r lleill i wrthsefyll magnelau, hi oedd prif gaer Sir Fynwy.",
   _COXE)
_s("rg-coxe-marquis", _CX, "An Historical Tour in Monmouthshire, chapter 15, pp. 144–148: the first marquis and the siege",
   _COXEBY,
   "Raglan ‘had the honour of being almost the last fortress in the kingdom’ taken by Parliament; it was owing to the "
   "marquis that Monmouthshire held out so long; in 1642 he raised and kept an army of 1,500 foot and near 500 horse under "
   "his son Lord Herbert; Charles I made several visits and was entertained ‘with becoming magnificence’; the marquis "
   "refused all repayment and lent large sums, telling the king: ‘Sir, I had your word for the money, but I never thought "
   "I should be so soon repayed; for now you have given me thanks, I have all I looked for’, and, offered leave to take "
   "provisions from the country: ‘my castle will not stand long if it leans upon the country; I had rather be brought to "
   "a morsel of bread, than any morsels of bread should be brought me to entertain your majesty’; his letter of 4 June "
   "1646 to Colonel Morgan (‘we must here, to the last man, sell our lives as deare as we can … to preserve that honour "
   "that I desire should attend me at my death’); Fairfax came from Bath to lead the siege; the marquis asked Fairfax to "
   "protect a couple of pigeons that fed from his hand, and told him the tale of the two men in the cart, ending ‘I "
   "resolved to undergo whatsoever … before ever I took up arms for my sovereign, and therefore wonder not that I am so "
   "merry’; in London he was given into the custody of Black Rod; before he died he said to Dr Bayly ‘If to seize upon "
   "all my goods, to pull down my house … be merciful, what are they whose mercies are so cruel?’, and, told he might be "
   "buried at Windsor, ‘Why then I shall have a better castle when I am dead, than they took from me whilst I was alive’; "
   "besides his loans to the king his estates of £20,000 a year were confiscated, and recovered at the Restoration; Raglan "
   "was dismantled by order of Parliament and never lived in again.",
   "Cafodd Rhaglan yr anrhydedd o fod bron y gaer olaf yn y deyrnas i’r Senedd ei chipio; i’r ardalydd y mae’r diolch i "
   "Sir Fynwy ddal allan cyhyd; yn 1642 cododd a chynhaliodd fyddin o 1,500 o wŷr traed a bron 500 o wŷr meirch dan ei fab "
   "yr Arglwydd Herbert; bu Siarl I yno sawl tro a chael croeso gwych; gwrthododd yr ardalydd bob ad-daliad a rhoi benthyg "
   "symiau mawr, gan ddweud wrth y brenin: ‘Syr, roedd gennyf eich gair am yr arian, ond ni feddyliais y cawn fy nhalu mor "
   "fuan; yn awr y rhoesoch i mi ddiolch, mae gennyf y cyfan a ddisgwyliwn’, ac o gael caniatâd i gymryd bwyd o’r wlad: "
   "‘ni saif fy nghastell yn hir os pwysa ar y wlad; gwell gennyf ddod at damaid o fara na bod tamaid o fara yn cael ei "
   "ddwyn ataf i groesawu eich mawrhydi’; ei lythyr at y Cyrnol Morgan ar 4 Mehefin 1646; daeth Fairfax o Gaerfaddon i "
   "arwain y gwarchae; gofynnodd yr ardalydd i Fairfax warchod dwy golomen a fwytâi o’i law, ac adrodd stori’r ddau ddyn "
   "yn y drol: roedd wedi penderfynu wynebu’r gwaethaf cyn codi arfau dros ei frenin, felly na synnent ei fod mor llawen; "
   "yn Llundain rhoddwyd ef yng ngofal y Wialen Ddu; cyn marw gofynnodd i Dr Bayly, os mai trugaredd oedd cipio’i eiddo a "
   "thynnu ei dŷ i lawr, beth oedd y rhai y mae eu trugaredd mor greulon; ac o glywed y câi ei gladdu yn Windsor: ‘Wel "
   "dyna gastell gwell a gaf wedi marw nag a gymerasant oddi arnaf tra oeddwn byw’; collodd stadau gwerth £20,000 y "
   "flwyddyn, a’u cael yn ôl yn yr Adferiad; datgymalwyd Rhaglan ar orchymyn y Senedd ac ni fu neb yn byw ynddo wedyn.",
   _COXE)
_s("rg-coxe-later", _CX, "An Historical Tour in Monmouthshire, chapter 15, pp. 148–154: the ruin, the church and the second marquis",
   _COXEBY,
   "Tenants carried off stone for farmhouses and barns, and no fewer than twenty-three staircases were taken down, until "
   "the present Duke of Beaufort ordered that not a stone should be moved; ‘according to tradition, Raglan castle "
   "contained a fine library, and a large collection of Welsh manuscripts principally formed by the earl of Pembroke, which "
   "were destroyed on the surrender’; in Raglan church lie earls of Worcester: William, the third earl, died 1589 (Coxe "
   "‘1588’, old style), buried there under a marble tomb; Edward, the fourth earl, ‘the best horseman and tilter of his "
   "age’, master of the horse and lord privy seal, died 1627 (1628) and was buried there; their tombs were broken by the "
   "Parliament soldiers; Edward, second marquis and earl of Glamorgan, was given a secret commission by Charles I in 1644, "
   "and in 1663 published his ‘Century of the Names and Scantlings of such Inventions as I can at present call to mind’; "
   "in it he tells of a way to drive up water by fire, ‘I have seen the water run like a constant fountain stream forty "
   "feet high’; Granger thought him ‘one of the greatest mechanical geniuses that ever appeared in the world’; he died in "
   "1667 and was buried in the vault under the Beaufort chapel at Raglan.",
   "Cariodd tenantiaid gerrig i godi ffermdai ac ysguboriau, a thynnwyd dim llai na thri gris ar hugain i lawr, nes i "
   "Ddug Beaufort orchymyn na symudid yr un garreg; yn ôl traddodiad roedd yng nghastell Rhaglan lyfrgell wych a chasgliad "
   "mawr o lawysgrifau Cymraeg, a gasglwyd gan iarll Penfro yn bennaf, a ddinistriwyd adeg yr ildio; yn eglwys Rhaglan "
   "gorwedd ieirll Caerwrangon: William, y trydydd iarll, m. 1589, dan feddrod marmor; Edward, y pedwerydd iarll, marchog "
   "a thiltiwr gorau ei oes, meistr y meirch ac arglwydd y sêl gyfrin, m. 1627 (1628); torrwyd eu beddrodau gan filwyr y "
   "Senedd; cafodd Edward, ail ardalydd ac iarll Morgannwg, gomisiwn cudd gan Siarl I yn 1644, ac yn 1663 cyhoeddodd ei "
   "‘Century of the Names and Scantlings of such Inventions’; ynddo disgrifia ffordd o yrru dŵr i fyny â thân, a gwelodd y "
   "dŵr yn rhedeg fel ffynnon gyson ddeugain troedfedd o uchder; galwodd Granger ef yn un o’r athrylithoedd peirianyddol "
   "mwyaf a fu erioed; bu farw yn 1667 a’i gladdu yn y gladdgell dan gapel Beaufort yn Rhaglan.",
   _COXE)
_s("rg-coxe-abergavenny", _CX, "An Historical Tour in Monmouthshire, chapter 19, p. 186, and chapter 16, p. 155", _COXEBY,
   "In the Herbert chapel of St Mary’s church, Abergavenny, an alabaster tomb of Sir William ap Thomas and his wife "
   "Gladys, the parents of William Herbert, first earl of Pembroke, and of Sir Richard Herbert of Coldbrook: he lies in "
   "full armour, a dagger on a rich belt, his head on his crest and his feet on a lion; she lies on a cushion held by two "
   "small figures that seem to have been angels, with two dogs at her feet; on each side are twelve small alabaster "
   "figures holding scrolls, and at the east end the Annunciation; Gladys was the daughter of Sir David Gam and widow of "
   "Sir Roger Vaughan, ‘both of whom fell in defending the person of Henry the fifth’ at Agincourt; and (ch. 16) Thomas "
   "ap Gwillim, of Perth-hir and then Llansantffraed, from whom ‘the earls of Pembroke, Powis, and Caernarvon, are "
   "descended by the male, and the dukes of Beaufort by the female line’, died in 1438 and was buried at Llansantffraed.",
   "Yng nghapel yr Herbertiaid yn eglwys y Santes Fair, y Fenni, beddrod alabastr Syr William ap Thomas a’i wraig Gwladys, "
   "rhieni William Herbert, iarll cyntaf Penfro, a Syr Richard Herbert o Golbrwg: gorwedd ef mewn arfwisg lawn, dagr ar "
   "wregys cyfoethog, ei ben ar ei arfbais a’i draed ar lew; gorwedd hi ar glustog a ddelir gan ddau ffigur bach a fu’n "
   "angylion, yn ôl pob golwg, a dau gi wrth ei thraed; ar bob ochr mae deuddeg ffigur alabastr bach yn dal sgroliau, ac yn "
   "y pen dwyreiniol y Cyfarchiad; roedd Gwladys yn ferch i Syr Dafydd Gam ac yn weddw Syr Roger Vaughan, a syrthiodd ill "
   "dau yn amddiffyn Harri V yn Agincourt; a (pen. 16) Thomas ap Gwilym, o Berth-hir ac yna Llansanffraid, y disgyn ieirll "
   "Penfro, Powys a Chaernarfon ohono drwy linach y tad, a dugiaid Beaufort drwy linach y fam; bu farw yn 1438 a’i gladdu "
   "yn Llansanffraid.",
   _COXE)

_PS = ("Phillips, Civil War, 1874", "Phillips, Rhyfel Cartref, 1874")
_s("rg-ph-siege", _PS, "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 368–374: the siege of Raglan", _PHBY,
   "Colonel Morgan, governor of Gloucester, and Sir Trevor Williams had long watched Raglan; ‘all that boundless wealth "
   "could do had been done for its security’; deep moats that could be filled with water at any time, and a powder mill "
   "within the walls ‘capable of making a barrel a day’; the garrison increased, stores brought in, and many loyal gentry "
   "and officers of the broken royal armies took shelter there; the lines were drawn after Astley’s defeat at Stow; the "
   "marquis hoped for help from Ireland, which his son was trying to bring over; Laugharne came with some 600 horse and foot "
   "to Abergavenny, took some 300 head of cattle from under the walls, was paid £1,500 arrears and £500 more on 10 June and "
   "went back to Pembrokeshire; Morgan’s first summons on 3 June; constant sallies; on 28 June Morgan sent a copy of the "
   "king’s warrant of 10 June from Newcastle, and the marquis, since Raglan was not named in it, asked ‘leave to suspend his "
   "belief’; early in August Fairfax came and sent his first summons on the 7th; the marquis wrote him ‘a calm letter’; "
   "on the 13th a drum asked leave to send commissioners; mortars carrying twelve-inch shells and trenches under Fairfax’s "
   "engineer Captain Hooper; ‘a man whose age was already eighty-four years’; on the 15th the commissioners met at Mr "
   "Oates’s house, a mile and a half from Raglan, and agreed to yield the castle on Wednesday 19 August; about 500 marched "
   "out with horses and arms, colours flying, drums beating; ‘Thus fell Raglan Castle, after a close siege of over three "
   "months — having held out some months longer than any English garrison’; great store of corn, malt, wine and beer was "
   "found, but the horses ‘were in such extremity as to be forced to eat their own halters’; South Wales and the Marches "
   "were now wholly Parliament’s, and in all England not a garrison remained unsubdued.",
   "Bu’r Cyrnol Morgan, llywodraethwr Caerloyw, a Syr Trevor Williams yn gwylio Rhaglan ers tro; roedd popeth y gallai "
   "cyfoeth diderfyn ei wneud wedi’i wneud i’w gadw’n ddiogel; ffosydd dwfn y gellid eu llenwi â dŵr unrhyw bryd, a melin "
   "bowdr o fewn y muriau a allai wneud casgen y dydd; cryfhawyd y garsiwn, dygwyd stôr i mewn, a chysgododd llawer o "
   "foneddigion teyrngar a swyddogion byddinoedd y brenin yno; tynnwyd y llinellau wedi colled Astley yn Stow; gobeithiai’r "
   "ardalydd am gymorth o Iwerddon, a’i fab yn ceisio’i ddwyn drosodd; daeth Laugharne gyda rhyw 600 o wŷr meirch a thraed "
   "i’r Fenni, cymryd rhyw 300 o wartheg o dan y muriau, cael £1,500 o ôl-dâl a £500 yn rhagor ar 10 Mehefin a mynd yn ôl "
   "i Sir Benfro; gwŷs gyntaf Morgan ar 3 Mehefin; rhuthro allan yn gyson; ar 28 Mehefin anfonodd Morgan gopi o warant y "
   "brenin o Newcastle, 10 Mehefin, a chan nad oedd Rhaglan wedi’i enwi ynddi, gofynnodd yr ardalydd am gael peidio â’i "
   "chredu; ddechrau Awst daeth Fairfax ac anfon ei wŷs gyntaf ar y 7fed; ysgrifennodd yr ardalydd lythyr tawel ato; ar y "
   "13eg daeth drymiwr i ofyn am gael anfon comisiynwyr allan; morterau yn taflu pelenni deuddeg modfedd a ffosydd dan "
   "beiriannydd Fairfax, y Capten Hooper; gŵr pedwar ugain a phedair oed; ar y 15fed cyfarfu’r comisiynwyr yn nhŷ Mr "
   "Oates, filltir a hanner o Raglan, a chytuno i ildio’r castell ddydd Mercher 19 Awst; gorymdeithiodd tua 500 allan â’u "
   "ceffylau a’u harfau, baneri’n chwifio a drymiau’n curo; syrthiodd Rhaglan wedi gwarchae clos o dros dri mis, wedi dal "
   "allan fisoedd yn hwy nag unrhyw garsiwn yn Lloegr; cafwyd stôr fawr o ŷd, brag, gwin a chwrw, ond roedd y ceffylau mor "
   "llwgu nes bwyta’u penffestri; roedd De Cymru a’r Gororau bellach yn eiddo i’r Senedd yn llwyr.",
   _PH1)
_s("rg-ph-letters", _PS, "Memoirs of the Civil War in Wales and the Marches, vol. II, document XCV, pp. 314–324: the siege and surrender of Raglan Castle",
   _PHBY,
   "Morgan to the Speaker, 29 June 1646: ‘Our duties here are very hard, by reason of the enemy’s often and strong sallies’; "
   "Fairfax has sent mortar-pieces and guns; Morgan’s second summons of 28 June (‘his Excellency … having now finished his "
   "work over the Kingdom, except this castle’) and the marquis’s answers: it is ‘not in the power of man to make me think "
   "so unworthily of his Majesty’ that he would not ‘so much as to name the name of Raglan’; ‘it is desired I should die "
   "under a hedge like a beggar … I make choice (if it so please God) rather to die nobly than to live with infamy’; and "
   "‘were he here with all his army, he should receive no other answer from me … I hope I serve … a Master that is of more "
   "might than all the armies in the world’; letter from Usk, 15 August: the main work about sixty yards from theirs, four "
   "mortars with twelve-inch shells, Captain Hooper’s trenches; during the parley the besiegers stood at the garrison’s "
   "stockades and talked with them; ‘a man of 84 years’; the treaty at Mr Oates’s house; letter from Bath, 21 August: on "
   "Wednesday 19 August the castle was surrendered, Fairfax entered and talked with the marquis and went that night to "
   "Chepstow; ‘as strong a piece (as I have seen) encompassed with a deep moat’; near 500 officers, gentlemen and soldiers; "
   "twenty pieces of ordnance, not above three barrels of powder, but a mill making a barrel a day; corn, malt, wine and "
   "beer; the horses ate their halters; the articles (march out with colours flying, drums beating, matches lighted at both "
   "ends, bullets in their mouths; the marquis excepted from pardon); the list of those who surrendered, among them Lord "
   "Charles Somerset, Sir Philip Jones, Doctor Bailey and the Earl of Glamorgan’s lady.",
   "Morgan at y Llefarydd, 29 Mehefin 1646: mae’r dyletswyddau’n galed oherwydd rhuthro mynych a chryf y gelyn; anfonodd "
   "Fairfax forterau a gynnau; ail wŷs Morgan, 28 Mehefin, ac atebion yr ardalydd: nid yw yng ngallu dyn i’w berswadio y "
   "byddai’r brenin mor annheilwng â pheidio ag enwi Rhaglan; dymunir iddo farw dan berth fel cardotyn, ond gwell ganddo, os "
   "myn Duw, farw’n anrhydeddus na byw mewn gwarth; a phe bai Fairfax yno â’i holl fyddin ni châi ateb arall, ac mae’n "
   "gwasanaethu Meistr cryfach na holl fyddinoedd y byd; llythyr o Frynbuga, 15 Awst: y prif waith tua thrigain llath o’u "
   "gwaith hwy, pedwar morter â phelenni deuddeg modfedd, ffosydd y Capten Hooper; yn ystod y trafod safodd y gwarchaewyr "
   "wrth stanciau’r garsiwn yn sgwrsio â hwy; gŵr pedwar ugain a phedair oed; y cytundeb yn nhŷ Mr Oates; llythyr o "
   "Gaerfaddon, 21 Awst: ddydd Mercher 19 Awst ildiwyd y castell, aeth Fairfax i mewn a siarad â’r ardalydd a mynd i "
   "Gas-gwent y noson honno; mor gadarn ag unrhyw le a welodd, â ffos ddofn o’i gwmpas; bron 500 o swyddogion, boneddigion a "
   "milwyr; ugain darn o ordnans, dim mwy na thair casgen o bowdr, ond melin yn gwneud casgen y dydd; ŷd, brag, gwin a chwrw; "
   "y ceffylau’n bwyta’u penffestri; yr amodau (gorymdeithio allan â baneri’n chwifio, drymiau’n curo, matsis ynghyn yn y "
   "ddau ben, bwledi yn eu cegau; yr ardalydd heb bardwn); y rhestr o’r rhai a ildiodd, yn eu plith yr Arglwydd Charles "
   "Somerset, Syr Philip Jones, Doctor Bailey a gwraig Iarll Morgannwg.",
   _PH2)
_s("rg-ph-king", _PS, "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 123–124, 131–132, 299–301 and 322–325",
   _PHBY,
   "In 1642 the king sent his son Prince Charles to Raglan, where he was received ‘with all the pomp and state which the "
   "wealth of his entertainer could enable him to do’, with an address of welcome by Sir Hugh Vaughan, a banquet and "
   "presents; the Marquis of Hertford’s army raised in south Wales in 1642 was ‘said to have been well armed at the expense "
   "of the House of Raglan’; after Naseby the king came on 3 July 1645 to Raglan, ‘where at any rate he was certain of a "
   "hearty welcome and a princely entertainment’, and spent nearly a fortnight there; news came of Goring’s defeat at "
   "Langport; he went to Cardiff on the 16th and came back to Raglan on the 18th; he came again on Sunday 7 September and "
   "stayed a fortnight, until the news of the fall of Bristol reached him there on the 14th.",
   "Yn 1642 anfonodd y brenin ei fab y Tywysog Siarl i Raglan, lle cafodd ei groesawu â holl rwysg a mawredd y gallai cyfoeth "
   "ei westeiwr eu rhoi, ag anerchiad croeso gan Syr Hugh Vaughan, gwledd ac anrhegion; dywedid bod byddin Ardalydd "
   "Hertford, a godwyd yn ne Cymru yn 1642, wedi’i harfogi’n dda ar draul Tŷ Rhaglan; wedi Naseby daeth y brenin i Raglan ar "
   "3 Gorffennaf 1645, lle’r oedd yn sicr o groeso cynnes a gwledd dywysogaidd, a threuliodd bron bythefnos yno; daeth y "
   "newydd am golled Goring yn Langport; aeth i Gaerdydd ar yr 16eg a dod yn ôl i Raglan ar y 18fed; daeth eto ddydd Sul 7 "
   "Medi ac aros bythefnos, nes i’r newydd am gwymp Bryste ei gyrraedd yno ar y 14eg.",
   _PH1)

_ES = ("Evans, Wars of the Roses", "Evans, Wars of the Roses")
_s("rg-ev-wat", _ES, "Wales and the Wars of the Roses, pp. 52–53: Sir William ap Thomas", _EVBY,
   "In 1441 Sir William ap Thomas of Raglan was a member of the duke of York’s military council in Normandy; he held a "
   "knight’s fee in Raglan in 1425; the duke of York enfeoffed him of Bassaleg in Gwent; ‘Sir William ap Thomas was "
   "familiarly known as the “Blue Knight of Gwent,” while his wife Gwladys was hailed as the lodestar of a new "
   "nationalism’ (citing Lewys Glyn Cothi); he served on commissions in South Wales against the piracy of the Severn "
   "estuary, among them in 1432 on the ship Le George of Sluys, laden with wine and honey, brought into Tenby; in 1426 he "
   "was among the thirty-six young gentlemen knighted with Henry VI; sheriff of Glamorgan in 1440.",
   "Yn 1441 roedd Syr William ap Thomas o Raglan yn aelod o gyngor milwrol dug Iorc yn Normandi; daliai ffi marchog yn "
   "Rhaglan yn 1425; rhoddodd dug Iorc Fasaleg yng Ngwent iddo; adwaenid Syr William yn gyffredin fel ‘Marchog Glas Gwent’, "
   "a chyfarchwyd ei wraig Gwladys fel seren arweiniol cenedlaetholdeb newydd (gan ddyfynnu Lewys Glyn Cothi); bu ar "
   "gomisiynau yn Ne Cymru yn erbyn môr-ladrata aber Hafren, gan gynnwys yn 1432 ar y llong Le George o Sluys, yn llawn gwin "
   "a mêl, a ddygwyd i Ddinbych-y-pysgod; yn 1426 roedd ymhlith y chwe gŵr ifanc ar hugain a urddwyd yn farchogion gyda "
   "Harri VI; siryf Morgannwg yn 1440.",
   _EV)
_s("rg-ev-herbert", _ES, "Wales and the Wars of the Roses, pp. 74–78, 136, 146–147, 163–164 and 170", _EVBY,
   "William Herbert first appears in 1440 as ‘William Herbert of London, chapman’, and the poet Hywel Swrdwal speaks of "
   "his trade: ‘two ships trading in wines’; later he imported Gascon wine into Bristol; joint captain of Carentan with "
   "Mathew Gough in 1449; taken prisoner at Formigny; knighted at the Christmas feast at Greenwich with Edmund and Jasper "
   "Tudor; at Edward IV’s coronation ‘Sir William Herbert became Lord Herbert of Raglan, Chepstow, and Gower’; in February "
   "1462 he received Jasper’s lands in South Wales (Pembroke, Tenby, Emlyn, Cilgerran, Llansteffan) and on 12 February the "
   "custody and marriage of Henry, earl of Richmond, then a child of four, ‘for a thousand pounds in hand paid’, meaning to "
   "marry him to his daughter Maud; in April a knight of the Garter; in 1465 part of the lordships of Usk and Monmouth "
   "joined to Raglan to ‘form one united royal lordship called the lordship of Raglan’; in 1467 constable of Denbigh and "
   "chief justice of North Wales; his will: ‘I will that Maud my daughter shall be married to the Lord Henry of Richmond’.",
   "Ymddengys William Herbert gyntaf yn 1440 fel ‘William Herbert o Lundain, masnachwr’, ac mae’r bardd Hywel Swrdwal yn "
   "sôn am ei fasnach: ‘dwy long yn dyfod â’i lyn’; yn ddiweddarach mewnforiai win Gasgwyn i Fryste; cyd-gapten Carentan "
   "gyda Mathau Goch yn 1449; ei ddal yn Formigny; ei urddo’n farchog yng ngwledd y Nadolig yn Greenwich gydag Edmwnd a "
   "Siasbar Tudur; adeg coroni Edward IV daeth yn Arglwydd Herbert o Raglan, Cas-gwent a Gŵyr; ym mis Chwefror 1462 cafodd "
   "diroedd Siasbar yn Ne Cymru (Penfro, Dinbych-y-pysgod, Emlyn, Cilgerran, Llansteffan) ac ar 12 Chwefror ofal a phriodas "
   "Harri, iarll Richmond, plentyn pedair oed, am fil o bunnoedd mewn llaw, gan fwriadu ei briodi â’i ferch Maud; ym mis "
   "Ebrill yn farchog y Gardas; yn 1465 unwyd rhan o arglwyddiaethau Brynbuga a Threfynwy â Rhaglan yn un arglwyddiaeth "
   "frenhinol o’r enw arglwyddiaeth Rhaglan; yn 1467 yn gwnstabl Dinbych a phrif ustus Gogledd Cymru; ei ewyllys: mynnai "
   "fod ei ferch Maud yn priodi’r Arglwydd Harri o Richmond.",
   _EV)
_s("rg-ev-1470", _ES, "Wales and the Wars of the Roses, p. 192", _EVBY,
   "When Jasper Tudor came to Pembroke in 1470 he found his nephew Henry, earl of Richmond, ‘who was kept in manner like "
   "a captive but well and honourably educated by Lady Herbert’ (from Hall and Polydore Vergil).",
   "Pan ddaeth Siasbar Tudur i Benfro yn 1470 cafodd ei nai Harri, iarll Richmond, a gedwid fel carcharor ond a gafodd "
   "addysg dda ac anrhydeddus gan yr Arglwyddes Herbert (o Hall a Polydore Vergil).",
   _EV)

_GS = ("Guto’r Glyn.net", "Guto’r Glyn.net")
_s("rg-gg19", _GS, "19 – Moliant i Syr Wiliam ap Tomas o Raglan (In praise of Sir William ap Thomas of Raglan)", _GGBY,
   "Guto’s praise of Sir William ap Thomas, of the years 1439–45: ‘Sâl rhugl yn seiliaw Rhaglan’ (free-flowing generosity "
   "underpinning Raglan), a founder and a Solomon; steward over the South and wise judge; ‘Cymru walch, Cymro o Went’ (the "
   "hawk of Wales, a Welshman of Gwent); his courts at Raglan, Gefenni, Llantilio, Tretower and Troy; ‘Uchel yw’r llys "
   "uwchlaw’r llaill, / A’ch tŵr uwch y tai eraill’ (the court rises taller than any other, and your tower above the other "
   "buildings); taller than other men as the salmon above minnows and the oak above elm and hazel; ‘Gem ar wŷr holl Gymru "
   "wyd’ (you are the jewel of the men of all Wales). The notes: Raglan came to him by marriage in 1406, his first wife "
   "died in 1420, and in 1432 the heir sold it to him outright; sheriff of Carmarthenshire and Cardiganshire from 1435 and "
   "deputy justiciar of South Wales in 1439 and the early 1440s; knighted in 1426; the seventeenth-century ‘Herbertorum "
   "Prosapia’ says he built the Great Tower, though not everyone agrees. Also in the poem: ‘Syr Ffwg Morgannwg uniawn’ (the "
   "unwavering Sir Fulk of Glamorgan); ‘O Fynyw i Efenni, / O Fôn y daw f’enaid i’ (from St David’s, from Anglesey my soul "
   "will come to Gefenni); ‘Perl mewn dadl parlmend ydwyd’ (you are a pearl in parliamentary debate); ‘Cedwid Duw ceidwad "
   "Dwywent’ (may God preserve the guardian of both regions of Gwent); there the poet was paid, wore his livery and was "
   "greeted nine times over; he asks for Sir William’s shield, not red gold but his ‘calon lon lân’ (pure, merry heart); "
   "his endowment is heavier than the stone of Alexander the Great; ‘Rhydrwm wyd fal Rhodri Mawr’ (you are exceedingly "
   "heavy like Rhodri Mawr); to uproot him is to uproot all the South, like drinking the Severn and the Usk dry, catching "
   "the wind or singeing the sea; he is ‘Maen dros iaen’ (a stepping stone laid across ice), ‘em y Goron’ (jewel of the "
   "Crown), ‘Gwalchmai Gwent’ and ‘Dwywent lywydd’ (ruler of both regions of Gwent); one end of the long thread of fate is "
   "in his hand, so that he will not be destroyed.",
   "Moliant Guto i Syr Wiliam ap Tomas, o’r blynyddoedd 1439–45: ‘Sâl rhugl yn seiliaw Rhaglan’, seiliwr a Solomon; "
   "ystiwart dros y Deau ac ustus doeth; ‘Cymru walch, Cymro o Went’; ei lysoedd yn Rhaglan, Gefenni, Llandeilo, Tre’rtŵr a "
   "Thro; ‘Uchel yw’r llys uwchlaw’r llaill, / A’ch tŵr uwch y tai eraill’; uwch na gwŷr eraill fel y gleisiad uwch mân "
   "bysgod a’r gaterwen uwch y llwyf a’r cyll; ‘Gem ar wŷr holl Gymru wyd’. Y nodiadau: daeth Rhaglan iddo drwy briodas yn "
   "1406, bu farw ei wraig gyntaf yn 1420, ac yn 1432 fe’i gwerthwyd iddo’n derfynol gan yr etifedd; siryf Caerfyrddin ac "
   "Aberteifi o 1435 a dirprwy ustus y De yn 1439 a dechrau’r 1440au; ei urddo’n farchog yn 1426; dywed yr ‘Herbertorum "
   "Prosapia’ o’r ail ganrif ar bymtheg mai ef a gododd y Tŵr Mawr, er nad yw pawb yn cytuno. Hefyd yn y gerdd: ‘Syr Ffwg "
   "Morgannwg uniawn’; ‘O Fynyw i Efenni, / O Fôn y daw f’enaid i’; ‘Perl mewn dadl parlmend ydwyd’; ‘Cedwid Duw ceidwad "
   "Dwywent’; yno cafodd y bardd dâl, gwisgodd ei lifrai a’i gyfarch naw gwaith; mae’n gofyn am darian Syr Wiliam, nid "
   "rhuddaur ond ei ‘galon lon lân’; mae ei ddawn yn drymach na maen Alecsander Fawr; ‘Rhydrwm wyd fal Rhodri Mawr’; mae ei "
   "ddadwreiddio fel dadwreiddio’r De i gyd, fel yfed Hafren a Wysg yn sych, dal y gwynt neu ddeifio’r môr; ef yw ‘Maen dros "
   "iaen’, ‘em y Goron’, ‘Gwalchmai Gwent’ a ‘Dwywent lywydd’; mae pen y dynghedfen hir yn ei law fel na’i dilëir.",
   _GG + "019")
_s("rg-gg20", _GS, "20 – Ymryson Guto’r Glyn a Hywel Dafi yn llys Syr Wiliam Herbert (the bardic debate at Raglan)", _GGBY,
   "A bardic debate held at Raglan before Sir William Herbert: Guto, who holds that a true poet travels from house to house, "
   "against Hywel Dafi, who would stay at Raglan as a kind of court poet; Guto opens with long praise of Herbert: Raglan is "
   "as good as a mine whose precious metal the poet need not dig for; Guto goes there at the festivals; William and his "
   "late father, Sir William ap Thomas, are compared with Solomon and David.",
   "Ymryson barddol yn Rhaglan gerbron Syr Wiliam Herbert: Guto, sy’n dal bod gwir fardd yn clera o dŷ i dŷ, yn erbyn Hywel "
   "Dafi, a arhosai yn Rhaglan fel bardd llys; mae Guto’n agor â mawl hir i Herbert: mae Rhaglan cystal â mwynglawdd nad "
   "oes rhaid i’r bardd gloddio am ei fetel gwerthfawr; â Guto yno ar y gwyliau; cymherir Wiliam a’i dad, y diweddar Syr "
   "Wiliam ap Tomas, â Solomon a Dafydd.",
   _GG + "020")
_s("rg-gg21", _GS, "21 – Moliant i Wiliam Herbert o Raglan, iarll cyntaf Penfro, ar ôl cipio castell Harlech, 1468", _GGBY,
   "Three hosts went through Gwynedd by three roads, Offa’s Dyke, William’s journey and Sarn Helen; Pembroke’s walls broken "
   "and Carreg Cennen cast down; Harlech did not stand ‘any more than a sheep-fold’; ‘three thousand, nine thousand "
   "yeomen, your brothers … your kinsfolk’; the poet begs him not to be cruel to men with fire nor kill ‘the falcons of "
   "Gwynedd who used to serve us mead’; ‘Na ad, f’arglwydd, swydd i Sais’ (do not, my lord, allow any office to an "
   "Englishman); ‘Barna’n iawn, brenin ein iaith’ (judge rightly, king of our nation); ‘Cymer wŷr Cymru’r awron, / Cwnstabl "
   "o Farstabl i Fôn. / Dwg Forgannwg a Gwynedd, / Gwna’n un o Gonwy i Nedd. / O digia Lloegr a’i dugiaid, / Cymru a dry yn "
   "dy raid’ (take now the men of Wales … make all one from the Conwy to the Neath; if England and her dukes are angered, "
   "Wales will come to your need).",
   "Aeth tri llu drwy Wynedd ar hyd tair ffordd, Clawdd Offa, siwrnai Wiliam a Sarn Elen; briwyd muriau Penfro a bwriwyd "
   "Carreg Cennen i’r cwm; ni ddaliodd Harlech ‘mwy no chorddlan’; ‘Tair mil, nawmil yn iwmyn, / Dy frodyr … Dy genedl’; "
   "erfyn y bardd arno beidio â bod yn greulon wrth ddynion â thân na lladd ‘weilch a wnâi wledd ynn’; ‘Na ad, f’arglwydd, "
   "swydd i Sais’; ‘Barna’n iawn, brenin ein iaith’; ‘Cymer wŷr Cymru’r awron, / Cwnstabl o Farstabl i Fôn. / Dwg Forgannwg a "
   "Gwynedd, / Gwna’n un o Gonwy i Nedd. / O digia Lloegr a’i dugiaid, / Cymru a dry yn dy raid’.",
   _GG + "021")
_s("rg-gg23", _GS, "23 – Moliant i Wiliam Herbert o Raglan, iarll cyntaf Penfro", _GGBY,
   "From the last months of Herbert’s life: a feast held by him, surely at Raglan, compared with the feast of Caswallon "
   "after defeating Julius Caesar, the feast of Prester John and Arthur’s feast before he set out for Rome; Herbert "
   "deserves to be a duke, not an earl; he is Roland serving Edward’s Charlemagne, Edward’s chief helper and counsellor; "
   "the poem ends with the wish that he should wear the diadem of the prince of Wales.",
   "O fisoedd olaf oes Herbert: gwledd a gynhaliodd, yn Rhaglan yn ddiau, a gymherir â gwledd Caswallon wedi trechu Iwl "
   "Cesar, gwledd y Preutur Siôn a gwledd Arthur cyn cychwyn am Rufain; mae Herbert yn haeddu bod yn ddug, nid iarll; ef yw "
   "Rolant yn gwasanaethu Siarlymaen Edward, prif gynorthwywr a chynghorwr Edward; mae’r gerdd yn gorffen â’r dymuniad iddo "
   "wisgo talaith tywysog Cymru.",
   _GG + "023")
_s("rg-gg24", _GS, "24 – Marwnad Wiliam Herbert o Raglan, iarll cyntaf Penfro (the elegy)", _GGBY,
   "Probably Guto’s most famous and most moving poem: ‘Dawns o Bowls!’ (the Dance of Death); ‘Duw Llun y bu waed a lladd’ "
   "(on Monday there was blood and slaughter), and on Thursday God took ‘Iarll Dwywent a’r holl Deau’ (the earl of both "
   "regions of Gwent and all south Wales); ‘Gwinllan fu Raglan i’r iaith, / Gwae ni wŷl ei gwin eilwaith!’ (Raglan was a "
   "vineyard for the nation, woe to him who shall never see its wine again!); ‘Ef a’m llas, mi a’m nasiwn, / Yr awr y llas "
   "yr iarll hwn’ (I was killed, I and my nation too, the moment that this earl was killed); hope in Sir Roger Vaughan and "
   "in Herbert’s sons; ‘Iarll oedd, Cymru oll eiddo’ (he was an earl, all Wales was his). The editor calls Herbert ‘the most "
   "powerful Welshman of the fifteenth century (except Owain Glyndŵr at the height of his power)’.",
   "Mae’n debyg mai dyma gerdd enwocaf Guto a’r fwyaf teimladwy: ‘Dawns o Bowls!’; ‘Duw Llun y bu waed a lladd’, a dduw Iau "
   "dug Duw ‘Iarll Dwywent a’r holl Deau’; ‘Gwinllan fu Raglan i’r iaith, / Gwae ni wŷl ei gwin eilwaith!’; ‘Ef a’m llas, mi "
   "a’m nasiwn, / Yr awr y llas yr iarll hwn’; gobaith yn Syr Rhosier Fychan ac ym meibion Herbert; ‘Iarll oedd, Cymru oll "
   "eiddo’. Geilw’r golygydd Herbert yn Gymro mwyaf grymus y bymthegfed ganrif (ac eithrio Owain Glyndŵr ar anterth ei rym).",
   _GG + "024")
_s("rg-gg125", _GS, "125 – Marwnad ddienw i Syr Wiliam ap Tomas o Raglan (anonymous elegy for Sir William ap Thomas)", _GGBY,
   "A fragment of 16 lines, kept in one manuscript only (NLW 13068B, about 1600), the copyist noting it was incomplete; dated "
   "1445; three departures from Gwent that never came back: the knights of the Table of Caerleon who went to seek the Holy "
   "Grail, Arthur who went from Caerleon to the land of Rome and was never seen there again, and Sir William, who rode away "
   "on a white-rumped warhorse and was brought back on a ‘march pren’, a wooden horse, the bier, to the town of "
   "Abergavenny: ‘A march pren i dre Fenni / A’i dug yn ôl, Duw, gwae ni!’; ‘Llwyr golled, lleihau’r gallu’ (an utter loss, "
   "a lessening of power); the editor notes lines that Guto later used again, and that it may well be Guto’s own; a note in "
   "the manuscript says Sir William died in London, though its source is unknown.",
   "Darn o 16 llinell, a gadwyd mewn un llawysgrif yn unig (LlGC 13068B, tua 1600), a’r copïydd yn nodi ei fod yn anghyflawn; "
   "dyddiad 1445; tri ymadawiad o Went na ddaeth yn ôl: marchogion Bwrdd Caerllion a aeth i geisio’r Greal Sanctaidd, Arthur "
   "a aeth o Gaerllion i dir Rhufain ac na welwyd yno fyth mwy, a Syr Wiliam, a farchogodd ymaith ar farch rhyfel a "
   "dychwelyd ar ‘farch pren’, yr elor, i dref y Fenni: ‘A march pren i dre Fenni / A’i dug yn ôl, Duw, gwae ni!’; ‘Llwyr "
   "golled, lleihau’r gallu’; noda’r golygydd linellau a ddefnyddiodd Guto eto’n ddiweddarach, ac y gallai’n hawdd fod yn "
   "waith Guto ei hun; dywed nodyn yn y llawysgrif i Syr Wiliam farw yn Llundain, er nad yw ffynhonnell hynny’n hysbys.",
   _GG + "125")
_s("rg-gg-wat", _GS, "Sir William ap Thomas of Raglan, c. 1380s–d. 1445 (patron note)", _GGBY,
   "One of Guto’s early patrons; married Elizabeth Berkeley, daughter of Sir John Bluet, in 1406; after her death in 1420 "
   "married Gwladus, daughter of Sir Dafydd Gam, widow of Sir Roger Vaughan, with three Vaughan sons; his father Thomas ap "
   "Gwilym ap Siancyn came from Perth-hir near Rockfield; he lived on at Raglan as tenant of his stepson James Berkeley, was "
   "granted it for life in 1425 and in 1432 bought it outright for a thousand marks; a house in Abergavenny, Llantilio "
   "Crosseney, Tretower and Troy; the ‘Herbertorum Prosapia’ says he built the great tower, which Anthony Emery argued "
   "was his son’s work, while Newman keeps an open mind and Kenyon leans to the traditional view; probably born in the "
   "1380s, a fifth son, ‘enjoyed a spectacularly successful career’; knighted on Whit Sunday 1426 in the same ceremony as "
   "Henry VI; lands from Coety to Skenfrith; steward of Abergavenny by 1421; sheriff of Glamorgan 1434–40; deputy steward of "
   "Usk 1433 and chief steward by 1442/3, with Caerleon and Maelienydd; on the duke of York’s council and with him to "
   "Normandy in 1441; steward of Ebboth (1431), Caldicot (1437) and deputy steward of Monmouth (1441); sheriff of "
   "Carmarthenshire and Cardiganshire in 1435, deputy justiciar of South Wales 1439–44, steward of Pembroke in 1433; died "
   "in 1445 before 3 May, away from home, and was buried in St Mary’s priory church at Abergavenny, where his grave may "
   "still be seen; a fragment of an anonymous elegy survives (poem 125). Also in the note: his first wife was linked to the "
   "Beauchamps, lords of Abergavenny, and in 1421 he was steward of Abergavenny for Joan, widow of William Beauchamp; his "
   "years as sheriff of Glamorgan were a sign of the value of his service to Richard Beauchamp, earl of Warwick and tutor to "
   "the young king; when the earl died at Rouen in 1439 Sir William was among the men chosen to guard the interests of his "
   "under-age heir, Henry Beauchamp, and to protect Abergavenny; Sir Dafydd Gam had served Henry IV and Henry V; Roger "
   "Vaughan was of Bredwardine and the three sons were Watkin, Roger and Thomas Vaughan; Richard, duke of York, was lord of "
   "Usk, the lordship in which Raglan lay, and Sir William was still on his council in 1444 and 1445; the Marcher lords "
   "seldom came to south Wales and trusted local men like him to run their lordships; he served the duchy of Lancaster "
   "(Caldicot, Ebboth, Monmouth) and was deputy to Humphrey, duke of Gloucester, as justiciar; royal commissions in 1420, "
   "1431, 1432, 1434, 1441 and 1442; a poem by Rhys Goch Eryri asks him for a golden girdle, with a reply by Llywelyn ab y "
   "Moel; his body was brought back to Abergavenny, as the elegy tells; he left many children, his heir being William "
   "Herbert, and Richard Herbert was also his son; Hywel Dafi names the same houses in a poem to William Herbert; Sir William "
   "also had a share in lands across England, and the documents naming his lands date from 1422 to 1445.",
   "Un o noddwyr cynnar Guto; priododd Elizabeth Berkeley, merch Syr John Bluet, yn 1406; wedi’i marw yn 1420 priododd "
   "Wladus, merch Syr Dafydd Gam, gweddw Syr Rhosier Fychan, a chanddi dri mab; daeth ei dad Tomas ap Gwilym ap Siancyn o "
   "Berth-hir ger Llanfihangel Ystum Llywern; arhosodd yn Rhaglan yn denant i’w lysfab James Berkeley, cafodd ef am ei oes "
   "yn 1425 a’i brynu’n llwyr yn 1432 am fil o farciau; tŷ yn y Fenni, Llandeilo Gresynni, Tre’rtŵr a Thro; dywed yr "
   "‘Herbertorum Prosapia’ mai ef a gododd y tŵr mawr, ond dadleuodd Anthony Emery mai gwaith ei fab ydoedd, mae Newman yn "
   "agored ei feddwl a Kenyon yn pwyso at y farn draddodiadol; ganed yn y 1380au mae’n debyg, yn bumed mab, a chafodd yrfa "
   "ryfeddol o lwyddiannus; ei urddo’n farchog ar y Sulgwyn 1426 yn yr un seremoni â Harri VI; tiroedd o Goety i "
   "Ynysgynwraidd; stiward y Fenni erbyn 1421; siryf Morgannwg 1434–40; dirprwy stiward Brynbuga 1433 a phrif stiward erbyn "
   "1442/3, gyda Chaerllion a Maelienydd; ar gyngor dug Iorc a gydag ef i Normandi yn 1441; stiward Ebboth (1431), Cil-y-coed "
   "(1437) a dirprwy stiward Trefynwy (1441); siryf Caerfyrddin ac Aberteifi yn 1435, dirprwy ustus y De 1439–44, stiward "
   "Penfro yn 1433; bu farw yn 1445 cyn 3 Mai, oddi cartref, a’i gladdu yn eglwys priordy’r Santes Fair yn y Fenni, lle "
   "gellir gweld ei fedd o hyd; erys darn o farwnad ddienw (cerdd 125). Hefyd yn y nodyn: roedd ei wraig gyntaf yn perthyn i "
   "deulu Beauchamp, arglwyddi’r Fenni, ac yn 1421 roedd yn stiward y Fenni i Joan, gweddw William Beauchamp; roedd ei "
   "flynyddoedd yn siryf Morgannwg yn arwydd o werth ei wasanaeth i Richard Beauchamp, iarll Warwick a thiwtor y brenin "
   "ifanc; pan fu farw’r iarll yn Rouen yn 1439 roedd Syr Wiliam ymhlith y gwŷr a ddewiswyd i warchod buddiannau ei "
   "etifedd dan oed, Henry Beauchamp, ac i amddiffyn y Fenni; bu Syr Dafydd Gam yn gwasanaethu Harri IV a Harri V; roedd "
   "Rhosier Fychan o Bredwardine a’r tri mab oedd Watcyn, Rhosier a Tomas Fychan; Rhisiart, dug Iorc, oedd arglwydd "
   "Brynbuga, lle safai Rhaglan, ac roedd Syr Wiliam ar ei gyngor o hyd yn 1444 a 1445; anaml y deuai arglwyddi’r Mers i’r "
   "de, ac ymddiriedent eu harglwyddiaethau i wŷr lleol fel ef; gwasanaethodd ddugiaeth Lancaster (Cil-y-coed, Ebboth, "
   "Trefynwy) a bu’n ddirprwy i Humphrey, dug Caerloyw, fel ustus; comisiynau brenhinol yn 1420, 1431, 1432, 1434, 1441 a "
   "1442; mae cerdd gan Rys Goch Eryri yn gofyn iddo am wregys aur, gydag ateb gan Lywelyn ab y Moel; dygwyd ei gorff yn ôl "
   "i’r Fenni, fel y dywed y farwnad; gadawodd lawer o blant, a’i etifedd oedd Wiliam Herbert, ac roedd Rhisiart Herbert "
   "hefyd yn fab iddo; mae Hywel Dafi yn enwi’r un tai mewn cerdd i Wiliam Herbert; roedd gan Syr Wiliam hefyd ran mewn "
   "tiroedd ar draws Lloegr, ac mae’r dogfennau sy’n enwi ei diroedd yn perthyn i 1422–1445.",
   "https://www.gutorglyn.net/gutorglyn/name/?n=nw04&lang=eng")
_s("rg-gg-wh", _GS, "William Herbert of Raglan, first earl of Pembroke, c. 1423–d. 1469 (patron note)", _GGBY,
   "Guto’s most prominent patron; between 1445 and 1469 he won ‘an unparalleled role in the administration of south Wales’ "
   "and in the 1460s was Edward IV’s chief supporter in Wales; the bardic debate at Raglan took place before him; many poets "
   "sang to him, among them Dafydd Llwyd of Mathafarn, Lewys Glyn Cothi (poems 111 and 112), Hywel Swrdwal and Hywel Dafi; "
   "it was certainly William Herbert who rebuilt the living quarters and made Raglan ‘a truly magnificent residence’; ‘the "
   "first full-blooded Welshman’ to be summoned to parliament as a lord and made an earl; joint captain of Carentan with "
   "Matthew Gough in 1449; at Formigny, 15 April 1450, he saved Gough’s life (as Lewys Glyn Cothi confirms) but was taken "
   "and ransomed; married Ann Devereux in August 1449; knighted at Christmas 1452; fought at Mortimer’s Cross in February "
   "1461 and at Towton (29 March 1461); on 8 May 1461 made justiciar, chamberlain, steward and chief forester of the "
   "Principality of South Wales for life; named Lord Herbert in July 1461; Pembroke castle surrendered to him on 30 "
   "September 1461 and there the young Henry Tudor came into his hands; Twt Hill outside Caernarfon on 16 October; Carreg "
   "Cennen surrendered to Richard Herbert and Roger Vaughan by May 1462; in February 1462 Henry Tudor’s wardship for £1,000; "
   "Dafydd Llwyd of Mathafarn mentions Henry at the court of Raglan and the plan to marry him to Herbert’s daughter; Knight "
   "of the Garter; in 1465 Raglan was made a marcher lordship, ‘the last time that the king created such a lordship’; in "
   "September 1466 his son married Mary Woodville, the queen’s sister; Harlech fell on 14 August 1468 and he was made earl "
   "of Pembroke on 8 September 1468; he bought the lordship of Chepstow; Hywel Swrdwal urged his hearers to value a lord "
   "who was a Welshman and spoke Welsh; Herbert’s brother Richard and half-brother Thomas ap Roger Vaughan were with him at "
   "Edgecote; taken to Northampton and executed on 27 July 1469, after adding a codicil to his will that morning; buried at "
   "Tintern; elegies by Guto’r Glyn, Hywel Swrdwal, Huw Cae Llwyd and Dafydd Llwyd.",
   "Noddwr amlycaf Guto; rhwng 1445 a 1469 enillodd le digymar yng ngweinyddiaeth de Cymru ac yn y 1460au ef oedd prif "
   "gefnogwr Edward IV yng Nghymru; cynhaliwyd yr ymryson yn Rhaglan ger ei fron; canodd llawer o feirdd iddo, yn eu plith "
   "Dafydd Llwyd o Fathafarn, Lewys Glyn Cothi (cerddi 111 a 112), Hywel Swrdwal a Hywel Dafi; William Herbert yn sicr a "
   "ailgododd yr ystafelloedd byw a gwneud Rhaglan yn breswylfa wirioneddol odidog; y Cymro cyflawn cyntaf i’w wysio i’r "
   "senedd yn arglwydd a’i wneud yn iarll; cyd-gapten Carentan gyda Mathau Goch yn 1449; yn Formigny, 15 Ebrill 1450, "
   "achubodd fywyd Gough (fel y tystia Lewys Glyn Cothi) ond fe’i daliwyd a’i bridwerthu; priododd Ann Devereux yn Awst "
   "1449; ei urddo’n farchog Nadolig 1452; ymladdodd ym Mortimer’s Cross yn Chwefror 1461 ac yn Towton (29 Mawrth 1461); ar "
   "8 Mai 1461 ei wneud yn ustus, siambrlen, stiward a phrif fforestwr Tywysogaeth y De am ei oes; ei enwi’n Arglwydd "
   "Herbert yng Ngorffennaf 1461; ildiodd castell Penfro iddo ar 30 Medi 1461 ac yno daeth Harri Tudur ifanc i’w ddwylo; "
   "Twt Hill y tu allan i Gaernarfon ar 16 Hydref; ildiodd Carreg Cennen i Risiart Herbert a Rhosier Fychan erbyn Mai 1462; "
   "yn Chwefror 1462 gofal Harri Tudur am £1,000; mae Dafydd Llwyd o Fathafarn yn sôn am Harri yn llys Rhaglan a’r bwriad i’w "
   "briodi â merch Herbert; Marchog y Gardas; yn 1465 gwnaed Rhaglan yn arglwyddiaeth y Mers, y tro olaf i frenin greu’r "
   "fath arglwyddiaeth; ym Medi 1466 priododd ei fab Mary Woodville, chwaer y frenhines; syrthiodd Harlech ar 14 Awst 1468 "
   "a’i wneud yn iarll Penfro ar 8 Medi 1468; prynodd arglwyddiaeth Cas-gwent; anogodd Hywel Swrdwal ei wrandawyr i werthfawrogi "
   "arglwydd a oedd yn Gymro ac yn siarad Cymraeg; roedd ei frawd Rhisiart a’i hanner brawd Tomas ap Rhosier Fychan gydag ef "
   "yn Edgecote; aed ag ef i Northampton a’i ddienyddio ar 27 Gorffennaf 1469, wedi iddo ychwanegu codisil at ei ewyllys y "
   "bore hwnnw; ei gladdu yn Nhyndyrn; marwnadau gan Guto’r Glyn, Hywel Swrdwal, Huw Cae Llwyd a Dafydd Llwyd.",
   "https://www.gutorglyn.net/gutorglyn/name/?n=nw06&lang=eng")


_s("rg-cadw-herbert", ("Cadw", "Cadw"), "Being loyal to the royals rewards ambitious Welshman (Raglan Castle)", ("Cadw, cadw.gov.wales", "Cadw, cadw.gov.wales"),
   "The Raglan we see today is largely the work of Sir William Herbert, who in less than ten years turned himself from a "
   "country squire into ‘arguably the most powerful Welshman of the age’; he fought in France, was captured and ransomed, "
   "and was knighted in 1452; grown rich by importing Gascony wine, he was sheriff of Glamorgan and constable of Usk Castle; "
   "he played a crucial part in a decisive defeat of the Lancastrians in 1461, and Edward IV made him chief justice and "
   "chamberlain of south Wales and Baron Herbert of Raglan; the young Henry Tudor was sent to be brought up at Raglan; "
   "‘Great men need great houses’: he continued his father’s work ‘on an epic scale’, with a magnificent new gatehouse and "
   "two great courts of sumptuous apartments; the poet Dafydd Llwyd praised its ‘hundred rooms filled with festive fare, "
   "its hundred chimneys for men of high degree’; in 1468 he was made Earl of Pembroke for taking Harlech, ‘the last "
   "Lancastrian stronghold in England and Wales’, the first of the Welsh gentry to enter the English peerage; defeated and "
   "captured at Edgecote in 1469 and beheaded the next day; ‘the reported death of 5,000 men, mostly Welshmen, in his army "
   "makes it one of Wales’s greatest losses in battle’; buried in the abbey church at Tintern.",
   "Gwaith Syr William Herbert yw’r Rhaglan a welwn heddiw gan mwyaf; mewn llai na deng mlynedd trodd o fod yn sgweier "
   "gwledig i fod, o bosib, y Cymro mwyaf grymus yn ei oes; ymladdodd yn Ffrainc, ei ddal a’i bridwerthu, a’i urddo’n "
   "farchog yn 1452; wedi cyfoethogi drwy fewnforio gwin Gasgwyn, bu’n siryf Morgannwg ac yn gwnstabl castell Brynbuga; bu "
   "ganddo ran allweddol mewn colled bendant i’r Lancastriaid yn 1461, a gwnaeth Edward IV ef yn brif ustus a siambrlen de "
   "Cymru ac yn Farwn Herbert o Raglan; anfonwyd Harri Tudur ifanc i’w fagu yn Rhaglan; mae gwŷr mawr angen tai mawr: "
   "parhaodd â gwaith ei dad ar raddfa aruthrol, â phorthdy newydd godidog a dau gwrt mawr o ystafelloedd moethus; canmolodd "
   "y bardd Dafydd Llwyd ei gant o ystafelloedd yn llawn gwledd a’i gant o simneiau i wŷr o fri; yn 1468 fe’i gwnaed yn "
   "Iarll Penfro am gipio Harlech, cadarnle olaf y Lancastriaid yng Nghymru a Lloegr, y cyntaf o uchelwyr Cymru i ddod yn "
   "un o arglwyddi Lloegr; fe’i trechwyd a’i ddal yn Edgecote yn 1469 a thorri ei ben drannoeth; gyda’r adroddiad am farw "
   "5,000 o wŷr, Cymry gan mwyaf, dyma un o golledion mwyaf Cymru mewn brwydr; ei gladdu yn eglwys abaty Tyndyrn.",
   "https://cadw.gov.wales/more-about-raglan-castle")

LONG["rhaglan"] = dict(
    en=[
        "Castell Rhaglan, Raglan Castle, crowns a ridge in the green heart of Gwent. Cadw calls it ‘the grandest castle ever built by Welshmen’. It was raised by a Welsh family, Sir William ap Thomas, the blue knight of Gwent, and his son William Herbert, the first Welshman to be made an earl, and in their day the Welsh poets sang of it as the court of the whole nation.[[cite:g80-cadw-raglan-visit,rg-cadw-herbert,rg-gg-wh]]",
        "|| Begun | About 1435, by Sir William ap Thomas[[cite:lp-rhaglan-coflein,g80-cadw-raglan-visit]]",
        "|| The Great Tower | Six-sided and moated, the Yellow Tower of Gwent[[cite:g80-cadw-raglan-lb,rg-coxe-castle]]",
        "|| Its great builder | William Herbert, Earl of Pembroke (died 1469)[[cite:rg-cadw-herbert]]",
        "|| Siege | June to August 1646; surrendered 19 August[[cite:rg-ph-siege,rg-ph-letters]]",
        "|| Listed | Grade I, 1953; in the care of Cadw[[cite:g80-cadw-raglan-lb,g80-cadw-raglan-visit]]",
        "## Before the Great Tower",
        "The land here was Welsh long before any stone tower rose on the ridge. Gwent was divided into two parts, Is Coed and Uwch Coed, with the forest of Wentwood between them, and Raglan stands in the old lordship of Usk.[[cite:rg-gg19]] There may first have been a motte and bailey here, raised when the Normans pushed into Gwent.[[cite:lp-rhaglan-coflein]]",
        "In the twelfth century, by Dugdale’s account, Richard Strongbow gave the castle and manor of Raglan to Walter Bloet, and the Bloets held it from about 1174 until the last of their line, Elizabeth Bloet, who died in 1420.[[cite:rg-coxe-owners,g80-cadw-raglan-lb]] It was her marriage that opened the story of the great Welsh house of Raglan.",
        "## The blue knight of Gwent",
        "In 1406 Elizabeth married a young man from the north of Gwent, William ap Thomas. He was a fifth son of Thomas ap Gwilym ap Siancyn of Perth-hir, a Welsh gentleman of no great fame, and yet he rose further than anyone in his family had dreamed.[[cite:rg-gg-wat]] He fought at Agincourt in 1415, was knighted in 1426, and in 1432 bought the manor of Raglan outright.[[cite:g80-cadw-raglan-lb,rg-gg-wat]]",
        "His second wife was Gwladus, daughter of Dafydd Gam, who had fallen at Agincourt. Men called Sir William ‘the Blue Knight of Gwent’, and Lewys Glyn Cothi hailed Gwladus as a lodestar.[[cite:rg-ev-wat,rg-coxe-abergavenny]] He served the great lords of the March as steward and sheriff, sat on the council of Richard, duke of York, and went with him to Normandy in 1441.[[cite:rg-gg-wat,rg-ev-wat]]",
        "-> person-william-ap-thomas.html | Sir William ap Thomas, the blue knight of Gwent",
        "## The Yellow Tower of Gwent",
        "Sir William built the moated Great Tower of 1435, which still rules the castle.[[cite:g80-cadw-raglan-visit]] It is six-sided, and its design was taken from the great French towers of the day.[[cite:g80-cadw-raglan-lb]] It stood apart from the rest of the castle, inside its own moat, and was reached by a drawbridge. The Welsh called it Melyn y Gwent, the Yellow Tower of Gwent, and when it was whole it was five storeys high.[[cite:rg-coxe-castle]]",
        "Guto’r Glyn, who came to Raglan as a young poet, sang of it to Sir William: ‘Uchel yw’r llys uwchlaw’r llaill, / A’ch tŵr uwch y tai eraill’, the court rises taller than any other, and your tower above the other buildings.[[cite:rg-gg19]] A later family history says it was Sir William who built the tower; some scholars have argued that it was his son, but Cadw, like the old tradition, gives it to the blue knight.[[cite:rg-gg-wat,g80-cadw-raglan-visit]]",
        "> Cymru walch, Cymro o Went. | Guto’r Glyn to Sir William ap Thomas: ‘the hawk of Wales, a Welshman of Gwent’[[cite:rg-gg19]]",
        "Sir William died in 1445 and was buried in the priory church of St Mary at Abergavenny, where he and Gwladus lie in alabaster to this day.[[cite:rg-gg-wat,rg-coxe-abergavenny]] Raglan passed to their eldest son, and under him it became one of the great houses of Britain.",
        "## William Herbert builds a palace",
        "William Herbert was born about 1423. He traded in wine as a young man and fought in the last years of the French wars beside Mathau Goch.[[cite:rg-ev-herbert,rg-gg-wh]] When the Wars of the Roses came he stood with York, and his strength did much to win the day at Mortimer’s Cross in 1461. In November 1461, in the first year of Edward IV’s reign, he was made Lord Herbert of Raglan, Chepstow and Gower, and the king showered offices on him.[[cite:g46-dwb-herbert,rg-ev-herbert]]",
        "Great men need great houses, as Cadw puts it, and Herbert carried on his father’s work on an epic scale. He built a magnificent new gatehouse, with its flared machicolations, and two great courts of rich apartments, round the Fountain Court and the Pitched Stone Court.[[cite:rg-cadw-herbert,g80-cadw-raglan-visit,lp-rhaglan-coflein]] The buildings of about 1432 to 1469 are still the greater part of the castle, bound together by their many-sided towers.[[cite:g80-cadw-raglan-lb]]",
        "In 1465 the king joined parts of Usk and Monmouth to Raglan to make ‘one united royal lordship called the lordship of Raglan’. It was the last time a king of England ever created a lordship of the March.[[cite:rg-ev-herbert,rg-gg-wh]]",
        "-> person-william-herbert.html | William Herbert, Earl of Pembroke",
        "## The court of the poets",
        "Raglan under the Herberts was a home of Welsh poetry. The poet Dafydd Llwyd praised its ‘hundred rooms filled with festive fare, its hundred chimneys for men of high degree’.[[cite:rg-cadw-herbert]] Guto’r Glyn came there at the great festivals, and said that Raglan was as good as a mine whose gold the poet never had to dig for.[[cite:rg-gg20]]",
        "Before Herbert himself, Guto and Hywel Dafi held a bardic debate in the hall: was a true poet one who travelled from house to house, as Guto did, or one who stayed at one great court, as Hywel Dafi wished to stay at Raglan?[[cite:rg-gg20]] Dafydd Llwyd of Mathafarn, Lewys Glyn Cothi, Hywel Swrdwal and Hywel Dafi all sang for Herbert, and Hywel Swrdwal told his hearers to be glad of a lord who was a Welshman and spoke Welsh.[[cite:rg-gg-wh]] Lewys Glyn Cothi’s own great book of poems, written in his hand, opens with poems to William Herbert and his brother Richard.[[cite:nlw-lewys]]",
        "Guto pictured a feast at Raglan to match the feast of Caswallon after he beat Julius Caesar, and Arthur’s feast before he set out for Rome.[[cite:rg-gg23]] After Herbert’s death he looked back on it all in one line: ‘Gwinllan fu Raglan i’r iaith’, Raglan was a vineyard for the nation.[[cite:rg-gg24]] By tradition the castle came to hold a fine library and a great collection of Welsh manuscripts, gathered chiefly by the earl.[[cite:rg-coxe-later]]",
        "> Gwinllan fu Raglan i’r iaith, / Gwae ni wŷl ei gwin eilwaith! | Guto’r Glyn, elegy for William Herbert, 1469: ‘Raglan was a vineyard for the nation, woe to him who shall never see its wine again!’[[cite:rg-gg24]]",
        "-> person-guto-r-glyn.html | Guto’r Glyn, poet of Raglan",
        "## The boy who would be king",
        "In 1461 Pembroke Castle surrendered to Herbert, and there the young Harri Tudur, four years old, came into his hands.[[cite:rg-gg-wh]] In February 1462 Herbert paid the king a thousand pounds for the boy’s wardship and marriage.[[cite:rg-ev-herbert]] So the future king grew up at Raglan, and Coxe wrote that he was ‘treated with great humanity and attention’.[[cite:rg-cadw-herbert,rg-coxe-owners]]",
        "Lady Herbert saw that he was ‘well and honourably educated’, Dafydd Llwyd of Mathafarn sang of Harri at the court of Raglan, and Herbert meant him to marry his daughter Maud: ‘I will that Maud my daughter shall be married to the Lord Henry of Richmond’, says his will.[[cite:rg-ev-1470,rg-gg-wh,rg-ev-herbert]]",
        "-> person-harri-tudur.html | Harri Tudur",
        "## Earl of Pembroke",
        "In 1468 Herbert led three armies into Gwynedd and took Harlech, the last castle in England and Wales still held for Lancaster. On 8 September he was made Earl of Pembroke, the first of the Welsh gentry to enter the English peerage.[[cite:rg-cadw-herbert,g46-dwb-herbert]] Guto’r Glyn greeted him as ‘brenin ein iaith’, king of our nation, and called on him to take the men of Wales into his service and ‘make all one from the Conwy to the Neath’.[[cite:rg-gg21]]",
        "A year later it was over. In July 1469 Herbert led the best men of South Wales against the earl of Warwick, and at Edgecote, near Banbury, his army was beaten. He and his brother Richard were taken and beheaded at Northampton, and the body of the earl was brought home and buried in the abbey church at Tintern.[[cite:rg-cadw-herbert,rg-gg-wh]] Cadw counts the loss of some 5,000 men, most of them Welsh, as one of the greatest losses Wales ever suffered in battle.[[cite:rg-cadw-herbert]]",
        "-> battle-edgecote.html | Edgecote, 1469",
        "## The Somersets",
        "Herbert’s son William gave up the earldom of Pembroke and was made earl of Huntingdon in 1479. When he died in 1491 his daughter and heir Elizabeth brought Raglan to her husband, Sir Charles Somerset, a cousin of Henry VII, who rose to be admiral, lord chamberlain and the first earl of Worcester.[[cite:rg-coxe-owners]] Raglan stayed the chief home of the Somersets, and because its walls were better made than most to stand cannon, it was long counted the chief fortress of Monmouthshire.[[cite:rg-coxe-owners]]",
        "The earls of Worcester made the castle a great Renaissance house. William Somerset rebuilt the hall range, built a long gallery and laid out long walled terraces and a lake; his son added a water parterre and set statues of the Roman emperors along the moat walk round the Great Tower.[[cite:lp-rhaglan-coflein]] It was one of the finest Renaissance gardens in Britain.[[cite:g80-cadw-raglan-visit]] The great hall, sixty feet long, still carries the arms of the first marquis of Worcester and his motto, ‘Mutare vel timere sperno’, I scorn to change or to fear.[[cite:rg-coxe-castle]]",
        "Thomas Churchyard, writing in Queen Elizabeth’s reign, saw it in its glory: ‘a famous castle fine, / That Raggland hight, stands moted almost round, / Made of freestone, upright as straight as line, / Whose workmanship in beautie doth abound’.[[cite:rg-coxe-castle]] In the second court a marble fountain played, with the statue of a white horse.[[cite:rg-coxe-castle]] Two of the earls, William and Edward, ‘the best horseman and tilter of his age’, were buried in Raglan church.[[cite:rg-coxe-later]]",
        "## The water engine",
        "The last Somerset to live at Raglan was the son of the first marquis, Edward, Lord Herbert, later Earl of Glamorgan. He was a gifted inventor, and in 1663 he published his Century of Inventions, which includes an early form of the steam engine.[[cite:g80-cadw-raglan-lb]] In it he tells how he drove water upward by the force of fire, and saw ‘the water run like a constant fountain stream forty feet high’.[[cite:rg-coxe-later]] The deep moats of Raglan could be filled with water at any time, and his inventive genius did much to make the castle strong.[[cite:rg-ph-siege]]",
        "## The king’s castle",
        "When the Civil War came, Henry Somerset, first Marquess of Worcester, gave the wealth of Raglan to the king’s cause. The army raised in south Wales in 1642 was said to have been well armed at the cost of the house of Raglan.[[cite:cw-dwb-somerset,rg-ph-king]] Prince Charles was entertained there in state, and after Naseby King Charles himself came to Raglan in July 1645 and again in September, and he much admired its great terrace.[[cite:rg-ph-king,rg-coxe-castle]]",
        "The marquis would take nothing back for the great sums he lent. ‘Sir, I had your word for the money,’ he told the king, ‘but I never thought I should be so soon repayed; for now you have given me thanks, I have all I looked for.’[[cite:rg-coxe-marquis]]",
        "-> person-henry-somerset-worcester.html | Henry Somerset, Marquess of Worcester",
        "## The siege of 1646",
        "By the summer of 1646 the king had given himself up, and almost every other castle had fallen. Raglan held out. Colonel Morgan sent his first summons on 3 June, and the old marquis answered that he and his men would ‘to the last man, sell our lives as deare as we can’ to keep the honour he wished to have at his death.[[cite:rg-ph-siege,rg-coxe-marquis]] Inside were a garrison of 800 men, a powder mill and great stores of corn, malt and wine.[[cite:g80-cadw-raglan-visit,rg-ph-siege]] The garrison sallied out again and again, and Colonel Morgan wrote to London that his men’s duties were ‘very hard, by reason of the enemy’s often and strong sallies’.[[cite:rg-ph-letters]]",
        "In August Sir Thomas Fairfax came himself, with great mortars and trenches dug ever closer. On 19 August 1646 the garrison marched out with the honours of war, colours flying and drums beating.[[cite:rg-ph-siege,rg-ph-letters]] Raglan had held out longer than any garrison in England, and its fall marked the effective end of the first Civil War.[[cite:rg-ph-siege,g80-cadw-raglan-lb]]",
        "-> battle-the-siege-of-raglan.html | The siege of Raglan, 1646",
        "## Slighted",
        "Parliament did not mean Raglan to be held against it again, and the castle was deliberately ruined.[[cite:g80-cadw-raglan-lb]] The marquis lost his estates, worth £20,000 a year, and the castle was never lived in again.[[cite:rg-coxe-marquis]] The tradition is that the great library of Welsh manuscripts was lost at the surrender.[[cite:rg-coxe-later]]",
        "Later tenants carried away its stone for their farmhouses and barns, and twenty-three staircases were pulled out, until a Duke of Beaufort ordered that not one more stone should be moved.[[cite:rg-coxe-later]] One treasure has come home: a piece of Tudor wooden panelling, looted from the castle and rescued from a cow shed in the 1950s, is now shown in the visitor centre.[[cite:g80-cadw-raglan-visit]]",
        "## Visiting Raglan",
        "William Coxe came here in 1801 and found the ruins ‘highly beautiful and grand’, faced with smooth grey stone that still looked as if it had been polished.[[cite:rg-coxe-castle]] Raglan was listed at Grade I in 1953, and Cadw cares for it.[[cite:g80-cadw-raglan-lb]] Visitors cross the moat to the Great Tower, walk through William Herbert’s gatehouse into the Pitched Stone Court, see the great hall, the kitchens and the wine cellars, and look down on the old garden terraces.[[cite:g80-cadw-raglan-visit,lp-rhaglan-coflein]]",
        "The village below has its own story. In a cottage garden on Broom Lane stands Croes Lwyd, a medieval cross whose shaft and head came through the Reformation, a scheduled monument since 1962. Raglan’s first railway station opened in 1857 for visitors coming to see the castle; it closed in 1955, and its building was taken down and kept at St Fagans.[[cite:fin3-cadw-croeslwyd,g20-bbc-raglanstation]]",
        "-> town-raglan.html | The village of Raglan",
        "## More on Raglan",
        "-> person-william-ap-thomas.html | Sir William ap Thomas, the blue knight of Gwent",
        "-> person-william-herbert.html | William Herbert, Earl of Pembroke",
        "-> person-henry-somerset-worcester.html | Henry Somerset, Marquess of Worcester",
        "-> battle-the-siege-of-raglan.html | The siege of Raglan, 1646",
        "-> place-tintern.html | Tintern Abbey, where William Herbert lies",
    ],
    cy=[
        "Mae Castell Rhaglan yn coroni crib yng nghanol gwyrdd Gwent. Dyma, meddai Cadw, ‘y castell mwyaf mawreddog a godwyd erioed gan Gymry’. Teulu Cymreig a’i cododd, Syr William ap Thomas, marchog glas Gwent, a’i fab William Herbert, y Cymro cyntaf i’w wneud yn iarll, ac yn eu dydd canai beirdd Cymru amdano fel llys y genedl gyfan.[[cite:g80-cadw-raglan-visit,rg-cadw-herbert,rg-gg-wh]]",
        "|| Dechreuwyd | Tua 1435, gan Syr William ap Thomas[[cite:lp-rhaglan-coflein,g80-cadw-raglan-visit]]",
        "|| Y Tŵr Mawr | Chweochrog, â ffos, Tŵr Melyn Gwent[[cite:g80-cadw-raglan-lb,rg-coxe-castle]]",
        "|| Ei adeiladydd mawr | William Herbert, Iarll Penfro (bu farw 1469)[[cite:rg-cadw-herbert]]",
        "|| Gwarchae | Mehefin i Awst 1646; ildio 19 Awst[[cite:rg-ph-siege,rg-ph-letters]]",
        "|| Rhestredig | Gradd I, 1953; yng ngofal Cadw[[cite:g80-cadw-raglan-lb,g80-cadw-raglan-visit]]",
        "## Cyn y Tŵr Mawr",
        "Roedd y tir hwn yn Gymreig ymhell cyn i’r un tŵr carreg godi ar y grib. Rhennid Gwent yn ddwy ran, Is Coed ac Uwch Coed, a Choed Gwent rhyngddynt, a saif Rhaglan yn hen arglwyddiaeth Brynbuga.[[cite:rg-gg19]] Efallai mai mwnt a beili oedd yma gyntaf, a godwyd pan wthiodd y Normaniaid i mewn i Went.[[cite:lp-rhaglan-coflein]]",
        "Yn y ddeuddegfed ganrif, yn ôl Dugdale, rhoddodd Richard Strongbow gastell a maenor Rhaglan i Walter Bloet, a daliodd teulu Bloet ef o tua 1174 hyd yr olaf o’u llinach, Elizabeth Bloet, a fu farw yn 1420.[[cite:rg-coxe-owners,g80-cadw-raglan-lb]] Ei phriodas hi a agorodd hanes tŷ Cymreig mawr Rhaglan.",
        "## Marchog glas Gwent",
        "Yn 1406 priododd Elizabeth ŵr ifanc o ogledd Gwent, William ap Thomas. Pumed mab oedd ef i Domas ap Gwilym ap Siancyn o Berth-hir, bonheddwr Cymreig heb fawr o fri, ac eto fe gododd ymhellach nag y breuddwydiodd neb o’i deulu.[[cite:rg-gg-wat]] Ymladdodd yn Agincourt yn 1415, fe’i hurddwyd yn farchog yn 1426, ac yn 1432 prynodd faenor Rhaglan yn llwyr.[[cite:g80-cadw-raglan-lb,rg-gg-wat]]",
        "Ei ail wraig oedd Gwladus, merch Dafydd Gam, a syrthiodd yn Agincourt. Galwai pobl Syr William yn ‘Farchog Glas Gwent’, a chyfarchodd Lewys Glyn Cothi Wladus fel seren arweiniol.[[cite:rg-ev-wat,rg-coxe-abergavenny]] Gwasanaethodd arglwyddi mawr y Mers yn stiward ac yn siryf, eisteddodd ar gyngor Richard, dug Iorc, ac aeth gydag ef i Normandi yn 1441.[[cite:rg-gg-wat,rg-ev-wat]]",
        "-> person-william-ap-thomas.html | Syr Wiliam ap Thomas, marchog glas Gwent",
        "## Tŵr Melyn Gwent",
        "Cododd Syr William y Tŵr Mawr â’i ffos yn 1435, ac mae’n dal i deyrnasu dros y castell.[[cite:g80-cadw-raglan-visit]] Mae’n chweochrog, a daeth ei gynllun o dyrau mawr Ffrainc ei ddydd.[[cite:g80-cadw-raglan-lb]] Safai ar wahân i weddill y castell, yn ei ffos ei hun, a’r ffordd ato dros bont godi. Melyn y Gwent oedd ei enw gan y Cymry, Tŵr Melyn Gwent, a phan oedd yn gyfan roedd yn bum llawr o uchder.[[cite:rg-coxe-castle]]",
        "Canodd Guto’r Glyn, a ddaeth i Raglan yn fardd ifanc, amdano wrth Syr William: ‘Uchel yw’r llys uwchlaw’r llaill, / A’ch tŵr uwch y tai eraill’.[[cite:rg-gg19]] Dywed hanes teuluol diweddarach mai Syr William a gododd y tŵr; dadleuodd rhai ysgolheigion mai ei fab a’i cododd, ond mae Cadw, fel yr hen draddodiad, yn ei roi i’r marchog glas.[[cite:rg-gg-wat,g80-cadw-raglan-visit]]",
        "> Cymru walch, Cymro o Went. | Guto’r Glyn wrth Syr Wiliam ap Thomas[[cite:rg-gg19]]",
        "Bu farw Syr William yn 1445 a’i gladdu yn eglwys priordy’r Santes Fair yn y Fenni, lle mae ef a Gwladus yn gorwedd mewn alabastr hyd heddiw.[[cite:rg-gg-wat,rg-coxe-abergavenny]] Aeth Rhaglan i’w mab hynaf, a than ei law ef daeth yn un o dai mawr Prydain.",
        "## William Herbert yn codi palas",
        "Ganed William Herbert tua 1423. Bu’n masnachu gwin yn ŵr ifanc ac yn ymladd ym mlynyddoedd olaf rhyfeloedd Ffrainc wrth ochr Mathau Goch.[[cite:rg-ev-herbert,rg-gg-wh]] Pan ddaeth Rhyfeloedd y Rhosynnau safodd gydag Iorc, a gwnaeth ei nerth lawer i ennill y dydd ym Mortimer’s Cross yn 1461. Ym mis Tachwedd 1461, ym mlwyddyn gyntaf teyrnasiad Edward IV, fe’i gwnaed yn Arglwydd Herbert o Raglan, Cas-gwent a Gŵyr, a thywalltodd y brenin swyddi arno.[[cite:g46-dwb-herbert,rg-ev-herbert]]",
        "Mae gwŷr mawr angen tai mawr, fel y dywed Cadw, a pharhaodd Herbert â gwaith ei dad ar raddfa aruthrol. Cododd borthdy newydd godidog, â’i beiriannau tywallt yn lledu allan, a dau gwrt mawr o ystafelloedd moethus, o gwmpas Cwrt y Ffynnon a Chwrt y Cerrig Palmant.[[cite:rg-cadw-herbert,g80-cadw-raglan-visit,lp-rhaglan-coflein]] Adeiladau tua 1432 i 1469 yw rhan fwyaf y castell o hyd, wedi’u huno gan eu tyrau amlochrog.[[cite:g80-cadw-raglan-lb]]",
        "Yn 1465 unodd y brenin rannau o Frynbuga a Threfynwy â Rhaglan i wneud un arglwyddiaeth frenhinol o’r enw arglwyddiaeth Rhaglan. Dyna’r tro olaf erioed i frenin Lloegr greu arglwyddiaeth yn y Mers.[[cite:rg-ev-herbert,rg-gg-wh]]",
        "-> person-william-herbert.html | Wiliam Herbert, Iarll Penfro",
        "## Llys y beirdd",
        "Dan yr Herbertiaid roedd Rhaglan yn gartref i farddoniaeth Gymraeg. Canmolodd y bardd Dafydd Llwyd ei ‘gant o ystafelloedd yn llawn gwledd, a’i gant o simneiau i wŷr o fri’.[[cite:rg-cadw-herbert]] Deuai Guto’r Glyn yno ar y gwyliau mawr, a dywedodd fod Rhaglan cystal â mwynglawdd nad oedd rhaid i’r bardd fyth gloddio am ei aur.[[cite:rg-gg20]]",
        "Gerbron Herbert ei hun cynhaliodd Guto a Hywel Dafi ymryson yn y neuadd: ai gwir fardd oedd yr un a glerai o dŷ i dŷ, fel Guto, ynteu’r un a arhosai mewn un llys mawr, fel y mynnai Hywel Dafi aros yn Rhaglan?[[cite:rg-gg20]] Canodd Dafydd Llwyd o Fathafarn, Lewys Glyn Cothi, Hywel Swrdwal a Hywel Dafi i gyd i Herbert, a dywedodd Hywel Swrdwal wrth ei wrandawyr am lawenhau mewn arglwydd a oedd yn Gymro ac yn siarad Cymraeg.[[cite:rg-gg-wh]] Mae llyfr mawr Lewys Glyn Cothi o’i gerddi, yn ei law ei hun, yn agor â cherddi i William Herbert a’i frawd Rhisiart.[[cite:nlw-lewys]]",
        "Darluniodd Guto wledd yn Rhaglan cystal â gwledd Caswallon wedi iddo drechu Iwl Cesar, a gwledd Arthur cyn cychwyn am Rufain.[[cite:rg-gg23]] Wedi marw Herbert edrychodd yn ôl ar y cyfan mewn un llinell: ‘Gwinllan fu Raglan i’r iaith’.[[cite:rg-gg24]] Yn ôl traddodiad daeth y castell i ddal llyfrgell wych a chasgliad mawr o lawysgrifau Cymraeg, a gasglwyd gan yr iarll yn bennaf.[[cite:rg-coxe-later]]",
        "> Gwinllan fu Raglan i’r iaith, / Gwae ni wŷl ei gwin eilwaith! | Guto’r Glyn, marwnad Wiliam Herbert, 1469[[cite:rg-gg24]]",
        "-> person-guto-r-glyn.html | Guto’r Glyn, bardd Rhaglan",
        "## Y bachgen a fyddai’n frenin",
        "Yn 1461 ildiodd Castell Penfro i Herbert, ac yno daeth Harri Tudur ifanc, pedair oed, i’w ddwylo.[[cite:rg-gg-wh]] Ym mis Chwefror 1462 talodd Herbert fil o bunnoedd i’r brenin am ofal a phriodas y bachgen.[[cite:rg-ev-herbert]] Felly magwyd y darpar frenin yn Rhaglan, ac ysgrifennodd Coxe iddo gael ei drin â mawr garedigrwydd a gofal.[[cite:rg-cadw-herbert,rg-coxe-owners]]",
        "Gofalodd yr Arglwyddes Herbert ei fod yn cael addysg dda ac anrhydeddus, canodd Dafydd Llwyd o Fathafarn am Harri yn llys Rhaglan, a bwriadai Herbert ei briodi â’i ferch Maud: dyna a ddywed ei ewyllys.[[cite:rg-ev-1470,rg-gg-wh,rg-ev-herbert]]",
        "-> person-harri-tudur.html | Harri Tudur",
        "## Iarll Penfro",
        "Yn 1468 arweiniodd Herbert dair byddin i Wynedd a chipio Harlech, y castell olaf yng Nghymru a Lloegr a ddaliai dros Lancaster. Ar 8 Medi fe’i gwnaed yn Iarll Penfro, y cyntaf o uchelwyr Cymru i ddod yn un o arglwyddi Lloegr.[[cite:rg-cadw-herbert,g46-dwb-herbert]] Cyfarchodd Guto’r Glyn ef fel ‘brenin ein iaith’, a galw arno i gymryd gwŷr Cymru i’w wasanaeth a ‘gwna’n un o Gonwy i Nedd’.[[cite:rg-gg21]]",
        "Flwyddyn yn ddiweddarach roedd y cyfan ar ben. Ym mis Gorffennaf 1469 arweiniodd Herbert oreuon De Cymru yn erbyn iarll Warwick, ac yn Edgecote, ger Banbri, trechwyd ei fyddin. Daliwyd ef a’i frawd Rhisiart a thorri eu pennau yn Northampton, a dygwyd corff yr iarll adref a’i gladdu yn eglwys abaty Tyndyrn.[[cite:rg-cadw-herbert,rg-gg-wh]] Mae Cadw yn cyfrif colli rhyw 5,000 o wŷr, Cymry gan mwyaf, yn un o’r colledion mwyaf a ddioddefodd Cymru erioed mewn brwydr.[[cite:rg-cadw-herbert]]",
        "-> battle-edgecote.html | Banbri (Edgecote), 1469",
        "## Y Somersetiaid",
        "Rhoddodd mab Herbert, William, iarllaeth Penfro i fyny a’i wneud yn iarll Huntingdon yn 1479. Pan fu farw yn 1491 daeth Rhaglan drwy ei ferch a’i aeres Elizabeth i’w gŵr, Syr Charles Somerset, cefnder i Harri VII, a gododd i fod yn llyngesydd, yn arglwydd siambrlen ac yn iarll cyntaf Caerwrangon.[[cite:rg-coxe-owners]] Rhaglan oedd prif gartref y Somersetiaid, a chan fod ei furiau’n well na’r rhan fwyaf i wrthsefyll magnelau, fe’i cyfrifid yn brif gaer Sir Fynwy.[[cite:rg-coxe-owners]]",
        "Gwnaeth ieirll Caerwrangon y castell yn blasty Dadeni mawr. Ailgododd William Somerset res y neuadd, codi oriel hir a gosod terasau muriog hir a llyn; ychwanegodd ei fab barterre dŵr a gosod cerfluniau o ymerawdwyr Rhufain ar hyd rhodfa’r ffos o gwmpas y Tŵr Mawr.[[cite:lp-rhaglan-coflein]] Roedd yn un o erddi Dadeni gorau Prydain.[[cite:g80-cadw-raglan-visit]] Mae’r neuadd fawr, trigain troedfedd o hyd, yn dal i ddwyn arfau ardalydd cyntaf Caerwrangon a’i arwyddair, ‘Mutare vel timere sperno’, gwrthodaf newid neu ofni.[[cite:rg-coxe-castle]]",
        "Gwelodd Thomas Churchyard, yn ysgrifennu yn oes y Frenhines Elisabeth, y castell yn ei ogoniant: ‘a famous castle fine, / That Raggland hight, stands moted almost round, / Made of freestone, upright as straight as line, / Whose workmanship in beautie doth abound’.[[cite:rg-coxe-castle]] Yn yr ail gwrt chwaraeai ffynnon farmor, â cherflun o geffyl gwyn.[[cite:rg-coxe-castle]] Claddwyd dau o’r ieirll, William ac Edward, ‘marchog a thiltiwr gorau ei oes’, yn eglwys Rhaglan.[[cite:rg-coxe-later]]",
        "## Y peiriant dŵr",
        "Yr olaf o’r Somersetiaid i fyw yn Rhaglan oedd mab yr ardalydd cyntaf, Edward, yr Arglwydd Herbert, Iarll Morgannwg yn ddiweddarach. Roedd yn ddyfeisiwr dawnus, ac yn 1663 cyhoeddodd ei Century of Inventions, sy’n cynnwys ffurf gynnar ar yr injan ager.[[cite:g80-cadw-raglan-lb]] Ynddo mae’n disgrifio sut y gyrrodd ddŵr i fyny drwy rym tân, a gweld y dŵr yn rhedeg fel ffynnon gyson ddeugain troedfedd o uchder.[[cite:rg-coxe-later]] Gellid llenwi ffosydd dwfn Rhaglan â dŵr unrhyw bryd, a gwnaeth ei athrylith ddyfeisgar lawer i gryfhau’r castell.[[cite:rg-ph-siege]]",
        "## Castell y brenin",
        "Pan ddaeth y Rhyfel Cartref, rhoddodd Henry Somerset, Ardalydd cyntaf Caerwrangon, gyfoeth Rhaglan at achos y brenin. Dywedid bod y fyddin a godwyd yn ne Cymru yn 1642 wedi’i harfogi’n dda ar draul tŷ Rhaglan.[[cite:cw-dwb-somerset,rg-ph-king]] Croesawyd y Tywysog Siarl yno mewn rhwysg, ac wedi Naseby daeth y Brenin Siarl ei hun i Raglan ym mis Gorffennaf 1645 ac eto ym mis Medi, ac edmygai ei deras mawr yn fawr.[[cite:rg-ph-king,rg-coxe-castle]]",
        "Ni chymerai’r ardalydd ddim yn ôl am y symiau mawr a fenthyciodd. ‘Syr, roedd gennyf eich gair am yr arian,’ meddai wrth y brenin, ‘ond ni feddyliais y cawn fy nhalu mor fuan; yn awr y rhoesoch i mi ddiolch, mae gennyf y cyfan a ddisgwyliwn.’[[cite:rg-coxe-marquis]]",
        "-> person-henry-somerset-worcester.html | Henry Somerset, Ardalydd Caerwrangon",
        "## Gwarchae 1646",
        "Erbyn haf 1646 roedd y brenin wedi ildio’i hun, a bron pob castell arall wedi syrthio. Daliodd Rhaglan allan. Anfonodd y Cyrnol Morgan ei wŷs gyntaf ar 3 Mehefin, ac atebodd yr hen ardalydd y byddai ef a’i wŷr yn gwerthu eu bywydau mor ddrud ag y gallent, hyd y gŵr olaf, i gadw’r anrhydedd a ddymunai wrth farw.[[cite:rg-ph-siege,rg-coxe-marquis]] Y tu mewn roedd garsiwn o 800 o wŷr, melin bowdr a stôr fawr o ŷd, brag a gwin.[[cite:g80-cadw-raglan-visit,rg-ph-siege]] Rhuthrai’r garsiwn allan dro ar ôl tro, ac ysgrifennodd y Cyrnol Morgan i Lundain fod dyletswyddau ei wŷr yn galed iawn oherwydd rhuthro mynych a chryf y gelyn.[[cite:rg-ph-letters]]",
        "Ym mis Awst daeth Syr Thomas Fairfax ei hun, â morterau mawr a ffosydd a dyllwyd yn nes ac yn nes. Ar 19 Awst 1646 gorymdeithiodd y garsiwn allan ag anrhydeddau rhyfel, baneri’n chwifio a drymiau’n curo.[[cite:rg-ph-siege,rg-ph-letters]] Roedd Rhaglan wedi dal allan yn hwy nag unrhyw garsiwn yn Lloegr, a’i gwymp oedd diwedd effeithiol y Rhyfel Cartref cyntaf.[[cite:rg-ph-siege,g80-cadw-raglan-lb]]",
        "-> battle-the-siege-of-raglan.html | Gwarchae Rhaglan, 1646",
        "## Ei chwalu",
        "Nid oedd y Senedd am i Raglan gael ei ddal yn ei herbyn eto, a difethwyd y castell yn fwriadol.[[cite:g80-cadw-raglan-lb]] Collodd yr ardalydd ei stadau, gwerth £20,000 y flwyddyn, ac ni fu neb yn byw yn y castell wedyn.[[cite:rg-coxe-marquis]] Yn ôl traddodiad collwyd llyfrgell fawr y llawysgrifau Cymraeg adeg yr ildio.[[cite:rg-coxe-later]]",
        "Cariodd tenantiaid diweddarach ei gerrig ymaith i godi ffermdai ac ysguboriau, a thynnwyd tri gris ar hugain allan, nes i Ddug Beaufort orchymyn na symudid yr un garreg arall.[[cite:rg-coxe-later]] Mae un trysor wedi dod adref: darn o baneli pren Tuduraidd, a ysbeiliwyd o’r castell ac a achubwyd o feudy yn y 1950au, sydd i’w weld heddiw yn y ganolfan ymwelwyr.[[cite:g80-cadw-raglan-visit]]",
        "## Ymweld â Rhaglan",
        "Daeth William Coxe yma yn 1801 a chael yr adfeilion yn hardd a mawreddog dros ben, wedi’u hwynebu â cherrig llwyd llyfn a edrychai o hyd fel petaent wedi’u caboli.[[cite:rg-coxe-castle]] Rhestrwyd Rhaglan yn Radd I yn 1953, a Cadw sy’n gofalu amdano.[[cite:g80-cadw-raglan-lb]] Mae ymwelwyr yn croesi’r ffos i’r Tŵr Mawr, yn cerdded drwy borthdy William Herbert i Gwrt y Cerrig Palmant, yn gweld y neuadd fawr, y ceginau a’r selerydd gwin, ac yn edrych i lawr ar hen derasau’r ardd.[[cite:g80-cadw-raglan-visit,lp-rhaglan-coflein]]",
        "Mae gan y pentref islaw ei hanes ei hun. Mewn gardd bwthyn ar Broom Lane saif Croes Lwyd, croes ganoloesol y daeth ei choes a’i phen drwy’r Diwygiad, yn heneb gofrestredig ers 1962. Agorodd gorsaf reilffordd gyntaf Rhaglan yn 1857 ar gyfer ymwelwyr a ddeuai i weld y castell; caeodd yn 1955, a datgymalwyd yr adeilad a’i gadw yn Sain Ffagan.[[cite:fin3-cadw-croeslwyd,g20-bbc-raglanstation]]",
        "-> town-raglan.html | Pentref Rhaglan",
        "## Rhagor am Raglan",
        "-> person-william-ap-thomas.html | Syr Wiliam ap Thomas, marchog glas Gwent",
        "-> person-william-herbert.html | Wiliam Herbert, Iarll Penfro",
        "-> person-henry-somerset-worcester.html | Henry Somerset, Ardalydd Caerwrangon",
        "-> battle-the-siege-of-raglan.html | Gwarchae Rhaglan, 1646",
        "-> place-tintern.html | Abaty Tyndyrn, lle gorwedd William Herbert",
    ],
)
