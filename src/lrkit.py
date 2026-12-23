"""Small helpers shared by the discovery long reads of 22 December 2026 (src/lr_*.py), so each file holds only its story.

    figs = fig(file, author, licence, captionEN, captionCY, width, height)
    src, own = sources("lr-ros-")      # src(...) makes one CITES pair; own(list) turns [[a,b]] into [[cite:lr-ros-a,lr-ros-b]]
"""
import re

_C = "https://creativecommons.org/"
SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")
BY2 = ("CC BY 2.0", _C + "licenses/by/2.0/")
CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
PD = ("Public domain", _C + "publicdomain/mark/1.0/")


def fig(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


def sources(prefix):
    def src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
        return prefix + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)

    def own(lines):
        def one(m):
            return "[[cite:" + ",".join(prefix + k.strip() for k in m.group(1).split(",")) + "]]"
        return [re.sub(r"\[\[([a-z0-9]+(?:, ?[a-z0-9]+)*)\]\]", one, x) for x in lines]
    return src, own
