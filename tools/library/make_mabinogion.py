"""Make src/library_texts/mabinogion.json: the twelve tales, the Welsh of Lady Charlotte Guest's edition (1838-1849)
beside her English, in the order of the site's Mabinogion pages (src/mabinogi_tales.py).
Usage: python3 tools/library/make_mabinogion.py <folder with the scans: the research folder>
Reads the plain text of her translation (u-gutenberg-0.txt) and the scans of her volumes (g-*.txt, h-*.txt)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
import guest_english  # noqa: E402
import guest_welsh  # noqa: E402
import corrections  # noqa: E402
import confusions  # noqa: E402
import mabinogi_tales as MT  # noqa: E402


def main(folder):
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        guest_english.main(os.path.join(folder, "u-gutenberg-0.txt"))
    en = json.loads(buf.getvalue())
    for t, ps in en.items():   # Guest's small capitals, printed as capitals in the plain text
        en[t] = [p.replace("PRINCE OF DYVED", "Prince of Dyved").replace("THE LADY OF THE FOUNTAIN", "the Lady of the Fountain") for p in ps]
    cy = guest_welsh.main(folder, extra=getattr(corrections, "SECOND_MORE", {}))
    chapters = []
    for t in MT.TALES:
        hand = os.path.join(HERE, f'{t["id"]}_cy.txt')   # a tale cleaned by hand from the scans (Taliesin: poems, footnotes)
        if os.path.exists(hand):
            w = [x.strip() for x in open(hand, encoding="utf-8").read().split("\n\n") if x.strip()]
            chapters.append(dict(id=t["id"], en=t["en"], cy=t["cy"], about=f'mabinogi-{t["id"]}.html', welsh=w, english=en[t["id"]]))
            continue
        w = [x for x in (corrections.welsh(p, t["id"]) for p in cy[t["id"]]) if x.strip(" .,;:—-")]
        chapters.append(dict(id=t["id"], en=t["en"], cy=t["cy"], about=f'mabinogi-{t["id"]}.html', welsh=w, english=en[t["id"]]))
    confusions.mend(chapters)
    out = os.path.join(ROOT, "src", "library_texts", "mabinogion.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("wrote", out, sum(len(c["welsh"]) + len(c["english"]) for c in chapters), "paragraphs")


if __name__ == "__main__":
    main(sys.argv[1])
