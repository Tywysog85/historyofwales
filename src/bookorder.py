"""Putting book lists oldest first (Ifan, 19 November 2026: "both", group by kind and oldest first, "same with all books on site").

year_of(text) reads the first date in a card's date line: "c. 1250" -> 1250, "13th century" -> 1250,
"early 10th century" -> 920, "681–1282" -> 681, "1470s" -> 1470, "London, 1862" -> 1862. No date -> 9999 (goes last).
oldest_first(items, key) sorts a list by it, keeping the old order where two dates are the same.
"""
import re

_CENT = re.compile(r"\b(early|late|mid-?)?\s*(\d{1,2})(?:st|nd|rd|th)\b(?:\s*(?:[–-]|to)\s*(?:the\s+)?\d{1,2}(?:st|nd|rd|th))?\s+centur", re.I)
_YEAR = re.compile(r"(?<![\d.])(\d{3,4})(?:s\b)?(?![\d])")


def year_of(text):
    text = text or ""
    found = []
    m = _CENT.search(text)
    if m:
        c = (int(m.group(2)) - 1) * 100
        found.append((m.start(), c + {"early": 20, "late": 80}.get((m.group(1) or "").lower(), 50)))
    for m in _YEAR.finditer(text):   # the first number that is a year, not a volume or page
        if 300 <= int(m.group(1)) <= 2100 and not re.search(r"(?:vol\.?|volumes?|series|MS\.?|no\.|pp?\.)\s*$", text[:m.start()], re.I):
            found.append((m.start(), int(m.group(1))))
            break
    return min(found)[1] if found else 9999


def oldest_first(items, key=lambda x: x):
    return sorted(items, key=lambda x: year_of(key(x)))
