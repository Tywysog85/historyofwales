- battle_long (Orewin Bridge page): lp-cilmeri-wiki still on the line about the modern Cilmeri stone; swap at cleanup (Cadw/Coflein memorial record).
- BBC mirror bbclatestnews.pages.dev in chips (tx-05-bbc, tx-rx-bbc04, tx-rx-bbc07, tx-ryder-bbc01 and maybe more): switch to bbc.co.uk addresses (grep pages.dev). tx-05-rugbypass: check. britishlistedbuildings chips (ag-lb-rowland, g06-lb-myddfai, g02 two): Cadw is better.
- byig-wlb.org.uk (old Welsh Language Board) and pmsa.org.uk are now spam sites: grep src for them and replace/remove.
- g14-wo-epynt2010 chip: WalesOnline article is Robin Turner 22 March 2013, not 2010.
- Wikisource chips (k5-dnb-owain, k8-statesman1899, dnb-llywelyn-ab-iorwerth, maybe more: grep wikisource): Wikimedia site; keep the old text as the source but point url at a non-Wikimedia copy (archive.org) or drop url.
- Wikimedia Commons used as source chips (ley-corwen, ps-dwynwen?): grep commons.wikimedia in chip urls that are cited as sources (not picture credits); replace. wrexhamdiocese.org.uk now casino: grep.
- k8-statesman1899 (Wikisource) still on event_more_industrial_d.py; Grace's Guide used by g21 only for reproduced obituaries.
- g25-lb-caergai (britishlistedbuildings) unused now.
- g20-cadw-plaspenmynydd, k7-lasynys-cadw: britishlistedbuildings copies, make real Cadw chips.
- pl-cadw-vallecrucis, pl-cadw-treffynnon, pl-nt-chirk undefined keys (check build output).
- pw-cul-guest: Rochester address now 404 (find new address for Guest's Culhwch).
- Llanfaches entry title 'The first chapel at Llanfaches' (more.py:121, Welsh 'Y capel cyntaf yn Llanfaches'): change display title to 'The first Independent church at Llanfaches' keeping the slug, if titles can differ from keys; else leave.
- k6-neathcopper points to rootsweb genealogy (Aberdulais): replace.
- g16-ind-gwynfor note says 'February 1970' for the 3-vote loss: should be February 1974.
- g36-bbc-pantycelyn/g12-bbc-pantycelyn and g36-cymm-history/g12-cymm-history duplicate pages (fine to leave).
- Tryweryn: mx-celyn-nlw2 says Liverpool council voted 160-90 on 18 Dec 1956; event_long_modern page text says 95 to 1. Check which vote each means.
- Grace's Guide pages sometimes copy Wikipedia text (Taff Vale, Britannia Bridge): check chips citing gracesguide.co.uk (allow only reproduced obituaries/old reports).
- Black Death entry (event_long_glyndwr?): Welsh list one paragraph out of step with English (g31 report). dg-ywen, dg-iolo Wikisource chips.
- wn-trysorfa points at Wikimedia Commons. Ffestiniog page title says 1865 but passengers from 1864.
- tours-461 Wikipedia chip still cited in brittany.py, event_long_saints.py (no proper source for council of Tours 461). g23-mj-deiniol says Peniarth 225, LBS says 226.
- round.sh: make push retry with merge on reject (edit when no round is running).
- paviland-museum chip in cites.py: broken address (404). event_long_ancient has 'We do not know' (voice: change to I). Fenton Myddfai 1809.
- k8-lw-festipedia: Festipedia wiki (replace). g08-blb-staugustine: britishlistedbuildings.
- GTJ (gtj) live links now lead to spam: make any gtj chip use a web.archive.org copy.
- g04-bl-mathern britishlistedbuildings.
- Dowlais page: k8-dowlais-graces (Grace's), k8-dowlais-stables, k8-dowlais-library (britishlistedbuildings). g32-graces-charter check.
- Y Wladfa (event_more_industrial_b): 1902 Andes border vote dropped for want of a page; restore if a proper source found (e.g. NLW/BBC on the 1902 plebiscite at Trevelin).
- Under Milk Wood figure caption says film made at Fishguard in 1971 (sources: 1972).
- slate.py: event 'The slate tax abolished' (1831) unconfirmed by proper sources; Dinorwig closure 22 Aug 1969 (museum) - check slate.py timeline date.
- event_long_tudor.py line 40 reading list calls Henry Vaughan 'the Silurist' (no proper source).
- RESTORE: Aberfan heroes Dai Beynon (deputy head) and Nansi Williams (dinner lady) dropped by g30: find BBC/Nuffield page and put back.
- Copper long read (Ifan's own text): g30 dropped 'Copr Ladis' name and coloured rock; tell Ifan.
- Welsh: g37 changed 'i Âl' to 'i Gâl' in event_long_roman.py (soft mutation of Gâl after 'i' is 'Âl'): revert to 'i Âl'.
- g47: restore well-known facts dropped for lack of fetched source: Richard Roberts (self-acting mule, power loom, planing machine, locomotives), David Griffiths (Malagasy Roman alphabet, schools, 1835 Malagasy Bible), Robert Owen (1825 Washington addresses, 1956 Newtown statue, 1983 museum). Try Smiles Industrial Biography (Gutenberg), Science Museum, DACB. Commons chips mr-commons-places, mr-penry (Dic Penderyn page) to replace. Date conflicts: William Price Llantrisant (1866/1871/1873), Lucy Thomas fountain c.1890.
- g48: unfetched needs (howen-aber, ceiriog-gut, ceiriog-mss, ceiriog-hen-iaith, caradog, dowen-festival, hughes-statue) could restore dropped details (John Hughes 2001 Donetsk statue, Caradog statue, Ceiriog Alun Mabon sentence removed). Mary Dillwyn's mother: page says Mary Adams, Bohata says Mary Llewelyn - check. Michael D. Jones 1847/1848 conflict.
- g42: swap g08-blb-staugustine -> g42-cadw-staugustine everywhere. Festipedia chip in event_more_industrial_c unused now. Welsh Not page lost Warner 1800, Perl y Plant, Robert Smith (Johnes PDF failed) - could restore.
- g43: Owain Foel summary line still mentions Carham 1018, body no longer does - fix (fetch Anderson Scottish Annals to restore). Surnames page lost Powell/Price/Jones para (Museum Wales Joneses page). Pen-y-Gwryd Roman camp section removed. Lleurwg Cornhill tablet removed.
- g46: ct-iolo-sycharth is a wikipedia.org chip not defined via wp() - find other uses and replace. Lewys Glyn Cothi "Gorddu yw brig Iwerddon" line uncited. Unsourced infobox rows (Madog, Llywelyn Bren, Herbert, Henry V, Hopcyn) left.
- g51: Billy Hughes page thinned badly (only BBC Cymru page; ADB, aph.gov.au, NSW parl failed) - RESTORE from archive.org copies of ADB / National Archives of Australia / PM's museum (moadoph). W. H. Davies lost Adcock/Brooke/Sassoon. J. E. Lloyd lost Saunders Lewis elegy line.
- g44: leylines pages still say "we/our" and "Other historians may see it differently" - change to "I". Rudston monolith sentence + picture removed (Historic England 403). mac.py unmarked paras mention Jenkins OU degree, Oct 1964. Dwynwen 50,000 cards cited to g25 BBC chip that doesn't say it. k8-dowlais-stables (blb) still used in merthyr.
- g45: ley-preseli (leylines.py) is a _wp() chip - check other uses. Penrhyn page summary still says Parry "found work for the men in co-operative quarries" - check vs body. Hansard 1903: 71 men suspended vs page's 57+17.
- g49: RESTORE Samuel Griffith High Court of Australia paragraph (first Chief Justice - famous; try archive.org ADB / High Court site). Llwyd ap Iwan lost Cerro Ap Iwan/Fénix canal (only es.wikipedia). E. P. Hughes Matterhorn para removed. mr-crawshay-graces (Grace's Guide) used for Crawshay [23] - check. Robert Jones 2018 statue dropped.
- g52: Lawrence 'boy who loved castles' para removed; Lawrence birth date, Carchemish, CB DSO row dropped; Jimmy Wilde unbeaten run dropped - could restore.
- g54: RESTORE Idris Davies Bells of Rhymney (Pete Seeger song - famous; find BBC/Smithsonian Folkways page). Megan LG 'Seeing the world' section removed. Glyn Jones translations dropped.
- g58: Dafydd Iwan architecture: Aberystwyth then Cardiff (Welsh School of Architecture) - check page. Kinnock maiden speech quote removed (Hansard 13 Jul 1970 could restore). Cale Hallelujah dropped - RESTORE (famous).
- g59: RESTORE Follett born Cardiff + Century Trilogy (https://ken-follett.com/kens-career-in-brief/), Steve Jones 1991 Reith Lectures (https://www.bbc.co.uk/programmes/p00gxr9d), Gravell film Owain Glyndwr/bardic name, Gareth Edwards statue.
- g57: RESTORE famous facts: Hopkins (Olivier Award, Emmys, Port Talbot freedom), Bassey (Bute Street/Tiger Bay birth, Banana Boat Song, History Repeating, 2013 Oscars), Tom Jones (2022 Cardiff concerts, Reload, Praise & Blame), Gillian Clarke (Ty Newydd), Ryan Davies (Hen Geiliog y Gwynt). dameshirleybassey.world is spam.
- g50: Iestyn ap Gwrgant section 'A story that is not true' debunks a tradition; pk-iestyn-dwb note says 'demonstrably wrong' - reword per tradition rule. pm-moch-dwb note 'Anglesey to Monmouth' should be 'Anglesey to St Davids (o Fon i Fynyw)'.
- g56: RESTORE Burton Tony for Camelot 1961, John Charles 3rd in 1959 Ballon d'Or, Secombe Tony nom Pickwick (labels in needs/g56.json g56_famous_*); Beasley 2015 plaque; Abse CBE. Raymond Williams (g60) Korea CO story dropped.
- g55: RESTORE Roald Dahl awards (World Fantasy, Children's Author of the Year), Hugh Griffith TV parts, Gwyn Thomas bust. walkoffame.com copies Wikipedia.
- g63: RESTORE Great Orme tram coffins/tram no.4, Tro Breizh seven founder saints (Tudwal, Malo), Malvinas from Malouines, Glasgow motto 'Let Glasgow flourish' heading, St Tewdric's Well (labels in needs/g63.json). g61: Siddons loco, MJ Rhys descendants, Nos Galan=Deck the Halls (pending).
- g65: cites.is_wikipedia() throws on a chip defined as a plain string (find it). check.py failing to import on another helper file at times. Ashe article on earlybritishkingdoms.com for Riothamus - decide.
- g67: RESTORE Carwyn Jones longest-serving, Zeta-Jones BAFTA/Darling Buds, Katherine Jenkins anthem/Pope/2006 Classic Brit, Manics Millennium Stadium + 1999 Brits, Geraint Thomas Suisse 2022/Giro 2023, Shane Williams 2008 player of Six Nations. Tanni chancellorship 'was'.
- g69: Elihu Yale FRS 1717, Cambrian Mills largest, Penrhyn engines Blanche/Linda dropped. Weak chips: sv-remonstrance (Commons), sv-oxford (blogspot), g20-cadw-plaspenmynydd, g21-cadw-stelli, g08-blb-newtonchurch (blb).

## g72 notes
- Margam: g08-blb-margamabbey and g15-cadw-margamchapter point at britishlistedbuildings.co.uk; replace with Cadw/Coflein.
- Check: Chirk engineer (Cadw says Robinson, old text Robertson, now unnamed); Tonypandy mill 1738 (RCT trail); Mary Jones monument date (Cadw 1921 vs E. Wyn James 1907, no date given); Wesley at Pembroke 1767 (Cadw) vs 1764 in waiting paragraph; Lysaght bought Chepstow Castle 1914 vs 1905 (waiting paragraph).
- Partly done: margam (Annals/Arthur's bones sentence), caerffili (Caerphilly cheese sentence) still on Wikipedia chips.

## g70 notes
- Famous facts dropped (restore with source): Gladstone wheelbarrow (deiniol); A. G. Edwards first Archbishop of Wales (asa); Bevan quote "All I am doing is extending..." (neil-kinnock); USS Tudno section (tudno).
- Valle Crucis monks: Cadw 19693 says Strata Florida, followed Lloyd (Strata Marcella).
- cwmamaninstitute.co.uk and cradleofnhs.org.uk now spam: drop any chips pointing there.
- BBC Temple of Peace article says 1933 (should be 1938).

## g73 notes
- Famous facts DROPPED (restore with source): Trawsfynydd nuclear power station; Hedd Wyn film credits/awards; Lord Cawdor at Fishguard; Llangollen heritage railway + Mary Carryl; Laugharne "island of a town"/Llareggub; Mary Jones World at Bala; Strangelove at Bethlehem; Octel bromine works Amlwch; Carreg Pumsaint; St John Roberts; Queen at Aberfan 29 Oct 1966; Bwrdd Arthur; cwmhir Happy Union inn paragraph.
- Dates changed from sources: Llangollen railway 1862; Mawddach Trail 9.5 mi; Sarn Helen 146 mi; Carmarthen castle c.1106; Glyndwr took Carmarthen 1403; Lligwy dug 1908; Llyn Celyn 21 Oct 1965; Y Gaer heading renamed.

## g75 notes
- Restore (famous/proud): Pilleth "one of the greatest Welsh victories" was softened to "a hard-fought victory" (restore proud wording); Pennal/Robert Plant Stairway to Heaven; Pembroke largest privately owned castle, films, walls; Tretower Mynydd Cwm-du meeting with Warwick 1404; Llanymddyfri quote (Llywelyn ap Gruffydd Fychan) "willingly preferred death to treachery".
- Machynlleth 50.2% Welsh speakers row and Rhuddlan Pennant towers row removed.
- Sycharth: Madog Crypl per DWB; ownership private (Nation.Cymru 2023). Chirk Offa's Dyke date per ODA. Pembroke g75-laws-glyndwr rests on table of contents only: check.

## g76 notes
- Mathrafal: g06-castlewales-mathrafal is from castlewales.com (personal site): replace if possible. Keep "Three Chief Seats" proud wording (Welsh tradition holds).
- Whitland Abbey date 1140 vs 1151 (waiting).
- wales-underground.org.uk now casino spam: drop any chip there.

## g74 notes
- check.py misses places3 _wiki() chips (pl-wiki-carregsamson, pl-wiki-maenceti etc.): final sweep must count pl-wiki-* too.
- Waiting with no address: stadium facts, Raglan's inns, Lockyer, Urdd camp, Cathole carving.

## g79 notes
- Restore if sourced: St Non's "most westerly chapel in Wales and one of the smallest"; Enlli Dark Sky Sanctuary 2023; Treffynnon Abbot Thomas Pennant/Tudur Aled poem (waiting).

## g80 notes
- Weak chips: st-nevern-cross (castlewales.com), k3-lawlor (bookshop page); gtj.org.uk Penmynydd source redirects elsewhere; BBC erddig2 redirects. Llanfaches 1638 vs 1639.

## g82 notes
- GENUKI (g82-genuki-tongwynlais) kept: already used site-wide, quotes Victorian directories.
- Minor drops: Ivor Emmanuel Broadway and Zulu (restore if sourced: Zulu is famous), Leland on Kenfig, Walter Glynne.

## g81 notes
- Slate timeline rows (no markers) may now disagree with corrected prose, e.g. Dinorwig closure Aug 1969 (g72 had 27 Oct 1961 from IRR?? check which quarry/which closure). Make consistent.
- Glyndwr at Aberystwyth: Cadw vs annals dates differ.
- Pre-existing check.py errors "unknown key key/..." in princes, realm_rich, silver_en, slate_en, stones_cy: false hits on docs.
- Cardiff City Hall: Cadw 1905 vs row 29 Oct 1906 (g84). ernest-jones badge text in people2.py.
- g83: poem widgets still carry their own Wikipedia links (not markers): check poembox. hywel-jenkins chip has no URL. Rhygyfarch Life now c.1090.
- g69 left waiting (pages failed): morgan-llwyd tri aderyn, carbery-pryse MP, dylan-ail-don dylanwad, mary-dillwyn Penllergare Trust, caradog Crystal Palace, clara-novello-davies Chicago 1893.
- g70 round2: 67 pairs still waiting (57 modern place paragraphs never had addresses requested: need round 3 with addresses). Dropped: Dumbarton longest history + Wallace sword, Trellech bigger than Cardiff, Llanfihangel-clogwyn-gofan, Conwy St Mary's. Still dropped: Gladstone wheelbarrow, Bevan quote, USS Tudno.
- g71: RESTORE St Lythans Midsummer Eve legend (capstone spins, stones bathe): cite an old folklore book (e.g. Trevelyan, Folk-Lore and Folk-Stories of Wales 1909). Tinkinswood heading 'Finds at St Fagans' no longer fits (text says National Museum). eigr King Arthur's Great Halls waiting (403). ~40 today paragraphs waiting.
- g61: Nos Galan = Deck the Halls waiting (famous). Restore if sourced: William Jones statue in St Paul's, his South Park Street grave; Twm o'r Nant plays on carts, Cambrian Shakespeare kept.
- ROUND 3 FETCH: PC lacks pypdf (PDF pages FAILED 'No module named pypdf'): ask PC to pip install pypdf first. g62 waiting: Vivianite, Tennyson's Dubric.
- g72: verify g72-luard-margan (Annales Monastici, from WebSearch only). Big Pit headings changed ('A pit bought for a pound' -> 'A national museum'): restore if sourced. Coxe text only first 250k chars: ask #from=250000.. for Chepstow chapter. Machynlleth Coflein 33148 wrong (Ynysybwl).
- g67: dropped Cerys at Glastonbury with Pet Shop Boys, Duffy Welsh EP. Waiting: Tanni oath/Gorsedd/chancellorship, Mark Williams many, Duffy birth date.
- g66: Gillard birth 29 Nov 1961 (MoAD) vs page 29 Sep: infobox now just 1961, fix. Gwyneth Lewis para 10 cantata wording likely wrong. Terry Matthews Dollis Hill; Alcatel £4.4bn vs $7.1bn.
- g74: almost all its fetches failed (bot checks/403/home pages). Note britishlistedbuildings address in needs (not allowed: swap for Cadw).
- g73 still dropped: Octel Amlwch, St John Roberts at Trawsfynydd, Laugharne 'island of a town'; Carreg Pumsaint 'five saints' meaning.
- g77: Ewloe 'boldest site under the nose of Chester' reworded to Curious Clwyd 'fierce cry of independence' (proud, ok).
- ROUND 3: web.archive.org copies reported 'skipped' by fetcher (check source_research.py). Llandaf 'first church in the Isle of Britain' became 'first church of the Cymry' (check Book of Llandaf wording; keep proud tradition).
- g79: Caerwent dropped 'Freichfras' (restore: Caradog Freichfras is the traditional name; cite LBS/WCD). Rhys Gethin at Caerleon dropped. stwinefrideswell.org.uk hijacked (gambling).
- g84: restore if sourced: Christmas Evans 'Bunyan of Wales' (now 'master allegorist'), Ernest Jones first English-speaking psychoanalyst (world-first badge wording changed), Caradog choir won twice at Crystal Palace (1872 and 1873). Check dates: Love Jones-Parry, W.W.E. Wynne, Minister of State 1957.
- g81: Christmas-type removals: Queen's Hotel founding of the union, 1874 victories, 8,368 members removed (NUWQ founding is famous: restore if sourced).
- ROUND3 lessons: biography.wales search pages give only front page; web.archive.org STILL 'skipped' on PC (check why: maybe BAD counter from earlier errors in same run); archive.org search returns little.
- FOR IFAN'S REPORT: Llandaf now 'the first church of the Cymry' (old Welsh chronicle in LBS: 'first of our churches'); no old text says 'first church in the Isle of Britain'.
- Basingwerk [11] Robin Ddu + Cilcain roof: Coflein 163387 says roof purpose-built 1530s (not from Basingwerk). Keep as 'local tradition holds' (don't debunk); waiting.
