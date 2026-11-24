# Cysill check helpers

Used for the November 2026 check of the site's Welsh with Cysill (Cysgliad, Bangor University) on Ifan's Mini-PC. See "Checking the Welsh with Cysill" in SKILLS.md for the whole method.

On the cloud computer (after `python3 build.py`):
- `extract.py`: pulls the visible text out of the built pages in `_site/cy/`.
- `filt.py`: `score(line)` counts English and Welsh function words, to keep only Welsh lines.
- `batch2.py`: keeps only sentences that were not in the last check, ready to split into `rhan-NN.txt` files of about 2,000 lines.

On the PC (Python with pywinauto and the Windows OCR package, run by a Remote Control session):
- `cylib.py`: finds Cysill's windows by handle and presses its buttons.
- `cyocr.py`: reads the explanation balloon with Windows OCR.
- `cyrun.py`: opens each `rhan-NN.txt`, steps through every flag, and writes `log-NN.tsv` (flag, explanation, suggestion, context) and `changes-NN.tsv` (words auto-correct changed silently).
- `summ.py`: counts the flags in each log.

Set `WORK` in `cyrun.py` and `summ.py` to the work folder (inside `D:\Website\historyofwales.cymru\_work\`, deleted when the check is done).

Rounds on the PC itself (24 November 2026), no cloud needed:
- Build the site as it was at an older commit in a clone (`_work\cysill\old`, `CARDS=0 python build.py`), then `ext.py <site>/cy new.tsv` and `ext.py old/_site/cy old.tsv` (walks every folder; marks lines inside blockquotes, `lang` other than cy and poem/quote classes as quoted, and those are skipped).
- `pick.py` keeps the Welsh sentences that are on the home page, timeline, ages and menu, or are new since the old build (`picked.tsv`). `split.py` lists brand-new pages (`newpages.txt`). `round.py <categories> <first-number>` writes `rhan-NN.txt` (UTF-8 with BOM, CRLF: Cysill reads that fine) and `src-NN.tsv` (which page each line came from). Categories: `core`, `new-<section>`, `changed-<section>`.
- `cyrun.py --pid <Cysill pid> rhan-01.txt …` (about 1–2 minutes a file), then `triage.py log-*.tsv` cuts the flags to the ones worth reading (drops names, URLs, glued text, 'r-after-vowel style notes).
