# fin4: src/onthisday.py (On this day rows), final pass

There were 37 rows with a Wikipedia source: 28 had only a Wikipedia key, and 9 had a Wikipedia key next to proper keys.
Now no row uses a Wikipedia key: checkall.py and check.py report 0, and a Python check over every OTD row finds no key whose url is on Wikipedia, Wikimedia, Wikidata or Wikiwand.
The _w/_year/_day chip definitions were left in place, as asked.
New chips are in src/proper_fin4.py: fin4-graces-gkn, fin4-dwb-clement, fin4-hku-youde, fin4-hansard-1957, fin4-lions-jarman, fin4-nlw-gwynjones, fin4-bbc-gwynjones, fin4-gildas-maximus.

Counts: 2 repointed with the same wording, 7 reworded (4 of them moved to a date the source gives), 28 removed (37 in all).

## Repointed (wording unchanged)
- 25 Apr 1283, Castell y Bere: wiki-dafydd-ap-gruffudd replaced by g81-morris-1283 (Morris, Welsh Wars of Edward I: "the Welsh of Bere surrendered on April 25"). Kept lp-ybere-coflein and g07-dwb-dafyddg.
- 28 Aug 388, Macsen Wledig: otd-maximus replaced by fin4-gildas-maximus (Hugh Williams's 1899 Gildas: put to death at the third milestone from Aquileia on 28 August 388).

## Reworded (English and Welsh)
- 9 Jul 1900, Guest, Keen and Co.: now fin4-graces-gkn (Grace's Guide). The words "the beginning of GKN" were dropped because the source does not say it. The row now says that the Dowlais Iron Company and Guest and Co., both controlled by Lord Wimborne, joined Arthur Keen's Patent Nut and Bolt Co.
- 5 Dec 1986, Sir Edward Youde: "The diplomat and scholar of China, Governor of Hong Kong, dies" became "The Governor of Hong Kong dies suddenly during a visit to Beijing, the only governor of Hong Kong to die in office" (fin4-hku-youde, University of Hong Kong Libraries). The source does not mention "scholar of China".
- 30 Apr 1839, The Chartists of Llanidloes: "take control of the town and hold it for five days" (and "the vote for working men") became "The Chartists of Llanidloes rise, in the spring when the Chartist Convention had sent its speakers through mid Wales" (g84-dwb-llanidloes only). The DWB gives 30 April but not the five days.
- 2 Aug 1945 "Clement Davies leads the Liberals" moved to 19 Feb 1884 "Clement Davies" (born). No source gives 2 August. The DWB (fin4-dwb-clement) gives his birth at Llanfyllin on 19 February 1884, MP for Montgomeryshire from 1929, and leader of the Liberal Party 1945–56.
- 12 Dec 1957 "A minister for Wales" moved to 16 Dec 1957 "A Minister of State for Wales". No source gives 12 December or "for the first time". Hansard for 16 Dec 1957 (fin4-hansard-1957) has R. A. Butler setting out the new Minister of State for Welsh Affairs, "a stronger Ministerial team for Wales than ever before".
- 13 Dec 1928 "Harry Jarman" (died) moved to 1 Jul 1883 (born). The Lions page gives only "just before Christmas 1928" for his death, but it does give his birth date. The row now adds his three 1910 Lions Tests and how he gave his life in 1928 saving children from a runaway colliery wagon (fin4-lions-jarman).
- 6 Dec 1999 "Gwyn Jones" (died) moved to 27 May 1907 (born). No source gives 6 December. The NLW authority record gives his birth on 27 May 1907 in Blackwood, so "New Tredegar" became Blackwood. The Mabinogion translation of 1948 with Thomas Jones is kept, from the BBC obituary of 10 Dec 1999 (fin4-nlw-gwynjones, fin4-bbc-gwynjones).

## Removed: no proper source gives the day (date, title)
- 16 Jan 1962 Bethan Gwanas: the BBC pages give no birth date.
- 20 Jan 1969 Nicky Wire: no birth date in the BBC or Guardian pages.
- 6 Feb 1960 Jeremy Bowen: no birth date in the BBC pages.
- 30 Mar 2012 Emrys Roberts: the only page fetched was the wrong PDF.
- 18 Apr 1905 Alun Oldfield-Davies: the NLW page failed; the BBC history only mentions him as controller.
- 10 Jun 1990 John Evans of Fforest-fach: both pages failed.
- 4 Jul 1922 Phyllis Kinney: the DWB (Meredydd Evans) gives Pontiac, Michigan but no date.
- 22 Jul 1962 Arthur Emyr: nothing in the research.
- 2 Aug 1898 The first motor buses in Wales: the Grace's Guide page failed.
- 17 Aug 1950 Geraint Jarman: nothing in the research.
- 21 Aug 1886 Ruth Manning-Sanders: nothing in the research.
- 29 Aug Gŵyl Ieuan y Moch (tradition): the T. Gwynn Jones page is access-restricted, and the Museum Wales festival articles do not mention it.
- 5 Sep 1960 "Waldo Williams stands by his beliefs": the DWB gives only "terms in prison in 1960 and 1961", not the sentence at Haverfordwest on 5 September. His birth (30 Sep) and death (20 May) rows stay.
- 15 Sep 1880 William Charles Williams VC: nothing in the research.
- 12 Oct 1951 Penrhyn Castle to the National Trust: the National Trust page failed. Hansard (July 1952) lists Penrhyn as accepted but gives no date.
- 27 Nov 1999 Ernest Zobole: artbiogs gives only 1927–1999.
- 14 Mar 1936 John Meirion Morris: Nation.Cymru gives only "died age 84".
- 12 Feb 1945 Gareth Thomas (actor): the sources give only his birth year, 1945.
- 12 Apr 1884 Tenby Davies: the Welsh Athletics milestones give only his 1909 world title.
- 16 Nov 1953 Griff Rhys Jones: nothing in the research.
- 18 Nov 1936 Brian Huggett: the PGA obituary gives no birth date.
- 29 Oct 1906 Cardiff City Hall opens: the sources disagree. Cadw says Cardiff became a city at the opening ceremony in 1905; cardiffcityhall.com says it opened in 1906. Neither gives 29 October or Lord Bute.
- 5 Feb 1969 Michael Sheen: the BBC and londontheatre pages give only Newport, 1969.
- 13 Mar 1942 Meic Stevens: BBC Cymru gives only Solva, 1942.
- 17 Apr 1957 Bannau Brycheiniog National Park: the park pages give only 1957.
- 6 Jun 1903 Ceri Richards: NLW, BBC and Tate give only Dunvant, 1903.
- 24 Aug 1943 Dafydd Iwan: no birth date in the research.
- 30 Dec 1931 Sir John Houghton: the BBC and Learned Society pages give no birth date.

## Famous facts dropped
These are the On this day rows for Michael Sheen, Meic Stevens, Ceri Richards, Dafydd Iwan, Sir John Houghton, the Brecon Beacons park, Cardiff City Hall, Waldo Williams's 1960 prison sentence and Penrhyn Castle. Only the exact day could not be backed. Their person and place pages keep the facts, and the build then shows the birth year without a day.

## Something odd
Row 19 Jun "Eleanor de Montfort" uses key pl-dwb-eleanor. That key is not in cites.S (it is defined in src/courts.py). It is not a Wikipedia key, and I did not change it.
