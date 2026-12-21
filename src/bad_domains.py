"""Domains that now show gambling or other unrelated content, never to be linked again (Ifan, 21 Dec 2026).

theedgesusu.co.uk (The Edge, Southampton students' magazine) and llancaiachfawr.co.uk (the old Llancaiach Fawr site)
were taken over and now carry casino adverts. The build stops if any built page, script or data file links to one.
A source on such a domain is kept as a plain reference (url=None), never a link."""
import os
import re

BAD = ("theedgesusu.co.uk", "llancaiachfawr.co.uk")
_RX = re.compile(r"(?:https?:)?//(?:[a-z0-9-]+\.)*(?:" + "|".join(re.escape(d) for d in BAD) + r")\b", re.I)
_KINDS = (".html", ".js", ".json", ".xml", ".txt")


def find(text):
    """Every link to a bad domain in one text."""
    return _RX.findall(text)


def check(site):
    """['file: address', ...] for every built file that links to a bad domain."""
    out = []
    for root, _dirs, names in os.walk(site):
        for n in names:
            if n.endswith(_KINDS):
                p = os.path.join(root, n)
                with open(p, encoding="utf-8", errors="replace") as f:
                    hits = find(f.read())
                if hits:
                    out.append(f"{os.path.relpath(p, site)}: {hits[0]}")
    return out
