"""Pounds, never dollars, for money on every page in English and Cymraeg (Ifan, 15 Dec 2026).

Money is given in pounds (£). A sum first paid in another currency is turned into pounds at the rate for its date or
year (src/proper_money.py holds the sources) and the original, written in words, goes in brackets straight after the
pound figure: "about £3.8 million a series (9 million dollars)", "£1.41 trillion (20,000 billion kroner)".

This check reads the page text files in src/ (not the old books of the Library, src/library_texts/, nor src/static/)
before the long build and stops it on:
  * a currency sign or code before or after a number: $9, US$50, C$4,000, €500, ¥500, ₹500, USD 500, 500 NOK;
  * a number followed by a foreign currency word, English or Cymraeg: 12,000 dollars, a million dollars, 500 euros,
    20,000 billion kroner, 500 o ddoleri, miliwn o ddoleri, 500 ewro, 500 coron, 500 o ffranciau;
unless that currency phrase sits inside brackets that come straight after a pound figure (the original in brackets).
Comment lines are skipped. A source's own title, a quote, or a historic coin with no sound pound figure may carry the
marker  pounds-ok: <reason>  on the same line (keep such lines short: the marker covers the whole line).
"""
import os
import re

NUM = r"\d(?:[\d,.]*\d)?"
SCALE = r"(?:\s+(?:thousand|million|billion|trillion|mil|miliwn|filiwn|biliwn|triliwn))?"
WORDS = (r"(?:(?:US|U\.S\.|American|Canadian|Australian|Mexican|Spanish|Hong Kong|New Zealand)\s+)?"
         r"(?:dollars?|euros?|kroner|krone|kronor|crowns|yen|yuan|francs?|pesos?|guilders?|roubles?|rubles?|rupees?|"
         r"riyals?|dirhams?|lire|zloty)")
CY_WORDS = r"(?:o\s+)?(?:ddoleri|doleri|doler|ddoler|ewros?|ewro|ffranciau|yen|pesos)"
PATTERNS = [
    re.compile(r"(?<![/\w])(?:US|C|A|NZ|HK)?\$\s*\d|[€¥₹]\s*\d|&#36;\s*\d|&dollar;\s*\d"),
    re.compile(r"\b(?:USD|CAD|AUD|NZD|NOK|SEK|DKK|EUR|CHF|JPY|CNY|INR)\s?" + NUM),
    re.compile(NUM + r"\s?(?:USD|CAD|AUD|NZD|NOK|SEK|DKK|EUR|CHF|JPY|CNY|INR)\b"),
    re.compile(r"(?:" + NUM + SCALE + r"|\b(?:a|one|half a)\s+(?:thousand|million|billion|trillion))\s+" + WORDS + r"\b", re.I),
    re.compile(r"(?:" + NUM + r"|\b(?:miliwn|filiwn|biliwn|triliwn))" + SCALE + r"\s+" + CY_WORDS + r"\b", re.I),
    re.compile(r"\b(?:miliwn|biliwn|triliwn)\s+(?:o\s+)?(?:goronau|choronau|coronau|coron)\b", re.I),
]
COMMENT = re.compile(r"^\s*(?:#|//|/\*|\*)")
SKIP_DIRS = {"static", "library_texts", "__pycache__"}
POUND_BEFORE = re.compile(r"(?:£\s?[\d.,]+(?:\s*(?:thousand|million|billion|trillion|miliwn|biliwn|triliwn|m|bn))?|"
                          r"\d+s(?:\s\d+[dc])?|shillings?|swllt|pounds|bunnoedd|punnoedd)[^()]{0,40}\($", re.I)


def _in_pound_brackets(line, start):
    """True if the match sits inside brackets that open just after a pound figure: £3.8 million (9 million dollars)."""
    open_at = line.rfind("(", 0, start)
    if open_at < 0 or line.rfind(")", 0, start) > open_at:
        return False
    return bool(POUND_BEFORE.search(line[max(0, open_at - 60):open_at + 1]))


def find(root):
    src, bad = os.path.join(root, "src"), []
    for dirpath, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if not f.endswith((".py", ".json", ".html", ".txt", ".md")) or f in ("pounds_rule.py", "proper_money.py"):
                continue
            path = os.path.join(dirpath, f)
            try:
                text = open(path, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError) as e:
                bad.append((os.path.relpath(path, root), 0, f"could not read: {e}"))
                continue
            for n, line in enumerate(text.split("\n"), 1):
                if COMMENT.match(line) or "pounds-ok" in line:
                    continue
                for pat in PATTERNS:
                    for m in pat.finditer(line):
                        if _in_pound_brackets(line, m.start()):
                            continue
                        s = max(0, m.start() - 40)
                        bad.append((os.path.relpath(path, root), n, line[s:m.end() + 30]))
                        break
    return bad


def check(root):
    bad = find(root)
    if bad:
        print("\nPOUNDS RULE (Ifan, 15 Dec 2026): give money in pounds (£), with any other currency only in brackets after it.")
        for path, n, bit in bad[:40]:
            print(f"  {path}:{n}: …{bit}…")
        if len(bad) > 40:
            print(f"  … and {len(bad) - 40} more")
        print("Turn the sum into pounds at the rate for its year or date (sources in src/proper_money.py), with the original\n"
              "in words in brackets: “about £3.8 million (9 million dollars)”. A source's own title, a quote or a historic coin\n"
              "with no sound pound figure may carry  pounds-ok: <reason>  on its line.")
        raise SystemExit(1)


if __name__ == "__main__":
    check(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print("pounds rule: all money in pounds")
