# Cathedrals, abbeys, priories and churches of Wales: to do

Ifan, 27 Nov 2026: "add all the cathedrals, abbeys, and churches in Wales", from Monday 30 Nov 10 AM, paced to weekly usage.
Order: cathedrals, then abbeys and priories, then the most historic churches (list to be made when the abbeys are done).
Each one a ten-minute page (2,200 built English words), EN + CY, reads like a book, real picture, sources (no Wikipedia).
How: one file per place, `src/place_long_cathedral_<placeid>.py`, listed in `CATHEDRALS` in `src/place_long.py`, and its card added to `GROUPS` in `src/churches.py` (the hub page /en/churches)
(St Davids is the model). An existing place page is rebuilt there and its old LONG/GROW entry deleted; a new place needs
a place line first (src/data.py or places2/3, with picture). Words in brackets = English words on the page on 28 Nov.

## Cathedrals (9): all done 30 Nov 2026
- [x] St Davids (places/stdavids) DONE 28 Nov, 10 min
- [x] Llandaf (places/llandaf) DONE 28 Nov, 10 min
- [x] St Asaph, Llanelwy (places/llanelwy) DONE 30 Nov, 10 min
- [x] Bangor (places/bangor) DONE 30 Nov, 10 min
- [x] Brecon (places/brecon-cathedral) DONE 30 Nov, 10 min
- [x] Newport, St Woolos / Gwynllyw (places/newport-cathedral) DONE 28 Nov, 10 min
- [x] Cardiff, Metropolitan Cathedral of St David, Catholic (places/cardiff-rc-cathedral) DONE 30 Nov, 10 min
- [x] Wrexham, Our Lady of Sorrows, Catholic (places/wrexham-rc-cathedral) DONE 30 Nov, 10 min
- [x] Swansea, St Joseph's, Catholic (places/swansea-rc-cathedral) DONE 30 Nov, 10 min

## Abbeys (Cistercian and others): 11 on the site, 9 to add
Before writing, measure the live page (src/short_reads.words): some were grown to 10 min by other jobs and need only In Brief + FAQ.
- [x] Tintern (places/tintern) DONE 14 Dec, 10 min
- [x] Strata Florida, Ystrad Fflur (places/strataflorida) already 10 min; In Brief + FAQ 14 Dec
- [x] Valle Crucis, Glyn y Groes (places/vallecrucis) DONE 14 Dec, 10 min
- [x] Neath (places/neathabbey) already 10 min with In Brief + FAQ (checked 14 Dec)
- [x] Margam (places/margam) already 10 min with In Brief + FAQ (checked 14 Dec)
- [x] Basingwerk, Dinas Basing (places/basingwerk) DONE 14 Dec, 10 min
- [x] Cymer (places/cymer) DONE 14 Dec, 10 min
- [x] Abbey Cwmhir, Cwm Hir (places/cwmhir) already 10 min; In Brief + FAQ 14 Dec
- [x] Talley, Talyllychau (places/talley) DONE 15 Dec, 10 min
- [x] St Dogmaels, Llandudoch (places/st-dogmaels-abbey) DONE 15 Dec, 10 min
- [x] Bardsey, Enlli (places/enlli) already 10 min; In Brief + FAQ 15 Dec
- [x] Whitland, Hendy-gwyn (places/whitland-abbey) NEW 15 Dec, 10 min
- [x] Strata Marcella, Ystrad Marchell (places/strata-marcella) NEW 15 Dec, 10 min
- [x] Aberconwy and Maenan (places/aberconwy-abbey) NEW 16 Dec, 10 min
- [x] Llantarnam (places/llantarnam-abbey) NEW 16 Dec, 10 min
- [ ] Grace Dieu (new; no picture on the site yet: fetch one first, then write)
- [x] Caldey, Ynys Bŷr (new; old priory and the monks' abbey of today) — 21 Dec, place-caldey-island
- [x] Llanllugan and Llanllyr, the nunneries (new, one page) — 21 Dec, place-llanllugan-llanllyr
- [x] Beddgelert (new) — 25 Dec, place-beddgelert-priory
- [x] Ynys Seiriol, Puffin Island (new, own page) — 25 Dec, place-ynys-seiriol

## Priories: 3 on the site, about 15 to add
- [x] Ewenny (places/ewenny-priory): already 10+ min with In Brief and FAQ (28 Dec)
- [x] Llanthony (places/llanthony): rebuilt, 10+ min, 28 Dec
- [x] Penmon (places/penmon): already 10+ min with In Brief and FAQ (28 Dec)
- [ ] Brecon Priory (covered by the Brecon Cathedral page), Abergavenny (done 28 Dec, place-abergavenny-priory), Usk and Monmouth (done 30 Dec, place-usk-priory, place-monmouth-priory), Haverfordwest, Carmarthen, Llangenydd (done 1 Jan, place-haverfordwest-priory, place-carmarthen-priory, place-llangennith-priory), St Clears (town page has it).
      Left (need pictures first): Chepstow, Goldcliff, Malpas, Kidwelly, Pembroke (Monkton), Pill, Cardigan
- [x] The friaries, one page (done 1 Jan, place-friaries-of-wales): Llanfaes, Bangor, Rhuddlan, Denbigh, Carmarthen, Cardiff, Brecon, Haverfordwest, Newport

## Count on 28 Nov 2026
About 50 places in all. On the site already: 20 (1 at ten minutes: St Davids; 19 shorter). To add: about 30.
Churches done: St Illtud’s, Llantwit Major (place stilltud-church, 29 Nov, 10 min).
Then: the most historic churches (Partrishow, Llangar, Rug, Pennant Melangell, St Teilo's and more; see long read old-churches).

## Order and pace (Ifan 9 Dec 2026)
Nightly run, 4 pages a night from Mon 14 Dec 1:31 AM (scheduled task "Nightly abbeys, priories and churches"): abbeys, then priories and friaries, then about 30 historic churches, then about 20 historic chapels. Pace changed 15 Dec (Ifan): 2 a night, Mon/Wed/Fri (/mnt/project-files/pacing/nightly-pace.md); finish now about March 2027.

## Chapels (Ifan 9 Dec 2026): about 20, after the churches
Same rules (10 min, EN + CY, picture, sources, In Brief + FAQ, card in churches.GROUPS "Churches and Chapels").
Each linked from the chapels long read (/en/long-reads/chapels, src/chapels.py). Write the list when the churches are done,
skipping any with a page. Start with the three the long read names: Maesyronnen (Glasbury), Pen-rhiw (St Fagans),
Tabernacl (Morriston); then others such as Soar-y-mynydd, Capel Groes-wen, and the most historic chapels Cadw and Coflein list.
