# Replacing the Wikipedia sources on historyofwales.cymru: helper brief

You are one of several helpers working side by side on the History of Wales website (repo at
/home/user/historyofwales, a static site built from src/ by build.py). The owner, Ifan, asked:
"replace Wikipedia everywhere with proper sources". Every sentence on the site that is backed only by a Wikipedia
source chip must be backed by a proper source instead, or reworded to what proper sources say, or (last resort)
removed. Other helpers are editing other files at the same time, so stay strictly inside the files and entries
you are given.

Scratch folder (S below): /tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad

## How sources work on this site
- A sentence ends with a marker straight after the full stop: `...in 1282.[[cite:key1,key2]]`. The keys are
  source entries ("chips") collected into `cites.S` (src/cites.py merges the CITES dicts of many modules).
- Each chip is a dict: `dict(short=(en, cy), t="title", by=(en, cy), note=(en, cy), url="https://...",
  url_cy=optional Welsh-language address, lang="en")`. `short` is the few words on the chip; `by` is who wrote it
  and where; `note` says what THIS source shows (one or two sentences, English and Welsh); `lang="en"` when the
  source is only in English (the Welsh card then says "(Saesneg)"). Omit lang for a bilingual source like the
  Dictionary of Welsh Biography (give url_cy = the bywgraffiadur.cymru address).
- The page text is bilingual: every English paragraph has a Welsh twin in the `cy=[...]` list in the same order,
  and the twin carries the same marker keys.
- A Wikipedia chip is any chip whose url is on wikipedia.org (en or cy), including the "Wicipedia" ones. Run
  `python3 S/check.py <your files>` to list the markers in your files that still name one.

## Your job, marker by marker
(Keys can also appear outside [[cite:]] markers in your files: src=[...] lists in courts.py tour stops, the last item
of an On this day row, FIRST_CITES in cites.py, key lists in stones.py and the like. Treat each of those exactly like
a marker.)
For every marker in YOUR files/entries that names a Wikipedia chip:
1. Work out what the sentence (English and Welsh) claims.
2. Find a proper source that says it. Look first in the research text for that Wikipedia chip:
   `python3 S/research.py <wiki-key>` gives the file(s) to Read. They hold, as plain text, the Dictionary of Welsh
   Biography / Oxford DNB / Coflein / Cadw records where they exist, and the pages the Wikipedia article itself
   cites (national records, libraries, archives, universities, official reports, the BBC, the old texts...). Read
   only the parts you need (grep them; they can be long). `python3 S/research.py --grep "<words>"` searches all
   research files, which helps when a fact sits in another page's research. Also look at the non-Wikipedia chips
   already on the page and in src/cites.py: a chip that already exists and already says it can simply be reused.
3. Replace the Wikipedia key(s) in that marker with the proper chip key(s), in the English AND the Welsh sentence.
   Keep any non-Wikipedia keys already in the marker. Most important source first. Never leave an empty marker:
   if no source is left, delete the whole `[[cite:...]]`.
4. Write each NEW chip once in your own file `src/proper_<group>.py` (create it):
   ```python
   """Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group <group>: <your files>."""
   CITES = {}
   CITES["<group>-dwb-llywelyn"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="LLYWELYN ap GRUFFUDD (d. 1282)",
       by=("J. E. Lloyd, Dictionary of Welsh Biography, National Library of Wales", "J. E. Lloyd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       note=("<what this entry says that the page uses>", "<yr un peth yn Gymraeg>"),
       url="https://biography.wales/article/s-LLYW-APG-1282", url_cy="https://bywgraffiadur.cymru/article/s-LLYW-APG-1282")
   ```
   Every key starts with your group id and a hyphen, so it cannot clash. One chip per source; reuse it across your
   pages. The note must describe what that source actually says (you read it), in English and in good Welsh.
   Use the exact address from the research file ("=== SOURCE: <url>", or the "(opened as ...)" address).
5. Use the source's real title and author: the DWB article heading and its author line, the Coflein site name
   and NPRN, the Cadw record number, the newspaper/BBC headline and date, the book or journal and year.

## What counts as a proper source
Yes: the old texts themselves (Brut y Tywysogion, Annales Cambriae, Historia Brittonum, Gildas, Gerald of Wales,
Lives of saints, Mabinogion, laws, charters, Book of Llandaf...) in a real edition or translation; the Dictionary
of Welsh Biography; the Oxford DNB; Coflein / RCAHMW; Cadw; Historic Place Names; the National Library of Wales;
National Museum Wales; People's Collection Wales; Welsh Journals / Welsh Newspapers; archives; the History of
Parliament; Hansard, Acts and official reports; universities and peer-reviewed papers; standard history books;
reputable news organisations for modern events (BBC, newspapers); the official body for its own facts (a club, a
council, a society, a museum about its own collection). Encyclopaedia Britannica only when nothing better exists.
Never: Wikipedia in any language, Wikimedia, Wikidata, Wikiwand or any Wikipedia mirror or copy, fan wikis,
genealogy sites, blogs, AI pages, or a page that itself just copies Wikipedia.
A source backs a sentence only if it really says what the sentence says (dates, numbers, superlatives included).
Never invent a source, an address, a title or an author. Do not cite a book you have not read in the research
text unless it is already a chip on the site.

## When no proper source is in the research
- First look harder: other research files (--grep), the page's other chips, the "OTHER LINKS CITED" list at the
  end of a research file (pages Wikipedia cites that were not read), and WebSearch (it works; WebFetch does not)
  to find a proper page. You cannot read new pages yourself: write them down and I will fetch them.
  Append to `S/needs/<group>.json` a JSON object {"<wiki-key or a short label>": ["<url>", ...]} with the
  addresses you want read, and leave those markers alone for now. Keep it to the addresses that will really help
  (at most about 3 per sentence). I will fetch them and send you a message to finish.
- Pages you ask for are fetched as FULL text (up to 250,000 characters, so a whole tale or report), one file per
  entry of your needs file: `python3 S/research.py --need <group>` lists them and says which are READY. Ask again
  (a new entry with a new label) for any research page that was cut off at 5,000 characters and that you need whole.
  For a text longer than 250,000 characters (a whole book), ask for the later parts by adding "#from=250000",
  "#from=500000" and so on to the address; each fetched file says which characters it holds and the total length.
  Better still, ask for a smaller page: one chapter, or an archive.org "search inside" result.
- When you are told to finish and there is still no proper source for a sentence: reword it, in English and
  Welsh, to what the proper sources DO say (often just dropping one detail, a superlative or a number), or, as the
  last resort, take the sentence out of both languages. Keep paragraphs readable (no dangling "This" or "He").
  Prefer rewording to removing: Ifan wants full pages.

## House rules (EDITORIAL.md; read its "Standing decisions" and "No Wikipedia" sections first)
- Nothing negative about figures in Welsh history; proud tone. Kings are kings. Never call the Welsh Celts or
  Celtic (Britons, the Cymry). King Arthur is never called a myth or legend (Welsh tradition holds he was
  Athrwys ap Meurig). Iolo Morganwg is never called a forger. Traditions are cited to their own old texts and the
  books that make their case; no debunking sources or words.
- Evidence labels, if a page has them, are only "early chronicle", "archaeology", "recorded".
- The site speaks as "I", never "we". British spelling. Keep the Welsh natural and correct; when you change an
  English sentence, change its Welsh twin to match.
- Markers go straight after the full stop with no space, the same keys in the English and Welsh twin.

## Limits
- Edit ONLY: your files (or, where you are given entries, only those entries inside the file: ADD["..."],
  LONG["..."], GROW["..."] blocks, and their own CITES lines) and your own `src/proper_<group>.py`.
  Do not edit or delete any Wikipedia chip definitions (the CITES[...] = wp(...) entries); I remove them all at
  the end once nothing uses them. Do not touch other files, git, or build.py. Do not run build.py (other helpers
  share the folder); run `python3 S/check.py <your files> src/proper_<group>.py` after each page instead, and fix
  anything it reports. Another helper may be editing a different part of the same file: if an Edit fails because
  the file changed, Read it again and redo the edit.
- If the Edit tool fails on a very long line, use a short Python script that does an exact str.replace on the file
  (read, assert the old text is there exactly once, replace, write) rather than rewriting whole files.

## When you finish (or stop to wait for fetched pages)
Write `S/reports/<group>.md` (overwrite it each time) with:
- markers fixed / still waiting / reworded / removed (numbers);
- every sentence you reworded or removed: the page (file + entry id), the old English sentence, and why
  (no proper source said it);
- anything odd you noticed.
Then reply with a short summary (counts, and whether you are waiting on fetched pages).

## Notes added while the work runs
- A long text asked for without "#from=N" comes back as its first 250,000 characters only; ask for later parts with
  "#from=250000", "#from=500000"... Use a new label for each request and no spaces in addresses.
- Never delete or rename a chip in your own proper file once it exists: other groups may reuse it.
- Ifan wants full pages: reword to what a source says rather than taking sentences out.
- Cilmeri (lp-cilmeri-wiki): reuse bt-iwm-cilmeri (IWM War Memorials Register 61219/61220: the 1902 obelisk, its stones
  in the approach to the 1956 stone) and bt-cilmeri-org (archived cilmeri.org: the 1956 stone, the yearly December
  ceremonies), both in src/battle_long_a.py. Neither confirms the Trefor granite or the exact inscription wording.
- Do not drop a well-known fact (a railway, a pier, a famous visitor, a modern landmark) just because the research text has nothing: ask in your needs file for the official body's own page (the railway, the National Trust, Cadw listing, the council, the BBC) and keep the fact once it arrives. Only drop it if those pages really do not say it.

## Keep famous facts (added 18 Nov)
Keep the things each person or place is most famous for (best-known works, titles, records, offices, awards, feast days). If the page for such a fact fails to fetch, ask once more for a different proper page (the official body, a national newspaper obituary or profile, or a web.archive.org copy of the failed page) before dropping it. Say in your report which famous facts, if any, you still had to drop.

## Fetching is OFF for now (18 Nov, 11:30)
New pages cannot be fetched until GitHub Actions is back. So: fix everything the research already supports. Where a paragraph holds a famous or well-known fact that the research does not support, do NOT drop or reword it away: leave that paragraph unchanged on its old chip, list the page you want in needs/<group>.json, and count it as waiting. Only remove minor details. Never drop a whole section.

## The site's own Library has old texts in full (18 Nov)
Before asking for an old text, look in /home/user/historyofwales/src/library_texts/*.json (Mabinogion Guest 1849/1877, Brut y Tywysogion ab Ithel 1860, Brut Tysilio, Meddygon Myddfai, Hanes Gruffudd ap Cynan, Lives of the Welsh Saints Rees 1853, Book of Llandaf, Laws of Hywel Dda Owen 1841, Red Book histories). Cite them with a chip naming the old edition and the site's /en/library/<book>-<part> page.

## FINAL PASS (18 Nov, evening): Ifan chose "One last search, then remove"
This is the last pass. Nothing more will be fetched. Every Wikipedia marker in your files must be gone when you finish.
1. Famous facts: the PC searched for one proper page each. Files: /home/user/historyofwales/_research/need/need-famous-<slug>.txt
   (first line "URL: ..."; the slug list with descriptions is _research/famous/list.txt). grep them for your page's words.
   Use a page only for what it really says (chip note says exactly that); reword the sentence to match where it backs only part.
   NOT FOUND (no source): tanni-oath, llamau, mevans, bamberg, dee-recorde, peniarth28, cyrwen.
   Contradicted: dee007 (Royal College of Physicians says no evidence Dee signed "007": remove that claim);
   tonypandy1908 (WRU page puts the match at Aberdare: correct the place, cite the WRU page).
   Weak sites (earlybritishkingdoms.com, historyhit, lonelyplanet, encyclopedia.com, ebsco, welshcountry.co.uk,
   slateroof.co.uk, open-concerts, tes.com) may be used only if nothing better exists in the research; prefer rewording.
2. Everything else: fix from the research you already have (S/research.py, --grep, existing chips, the Library); if
   nothing proper says it, reword to what proper sources say, or remove the sentence in English AND Welsh.
   Do NOT write needs files. Do NOT leave anything waiting.
3. Report: write S/reports/<group>.md listing EVERY sentence reworded or removed (file, entry, old English, reason),
   and every famous fact dropped. This goes to Ifan.
