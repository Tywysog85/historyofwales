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
