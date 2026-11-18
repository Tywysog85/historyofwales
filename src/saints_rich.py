"""Fuller pages for the saints' regions (/en/saints/<id>) (Ifan, 18 November 2026: "all pages are meant to be at least a
3 minute read"). ADD[region id, as in src/saints.py REGIONS] = dict(en=[...], cy=[...]) in the rich-line format
("## heading", paragraphs ending [[cite:key]], "> quote | source"), shown after the region's opening paragraphs, plus
CITES in the src/cites.py format. EDITORIAL.md applies. Loaded by build.py; cites.py picks up CITES."""
CITES = {}
ADD = {}
try:
    from saints_rich_a import ADD as _A, CITES as _C  # the text itself, written region by region
    ADD.update(_A)
    CITES.update(_C)
except ModuleNotFoundError as _err:
    if _err.name != "saints_rich_a":
        raise
