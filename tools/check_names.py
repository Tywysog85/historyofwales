#!/usr/bin/env python3
"""Check the "What the name means" boxes (src/namemeaning.py): print every name beside its meaning and its word boxes,
so a person can read down the list and see that the words say the same thing as the meaning.

    python3 tools/check_names.py            all of them: towns and villages, places, kingdoms, people
    python3 tools/check_names.py towns      just one kind (towns, places, realms, people)

It also stops with an error if a hand-written PARTS line names a place no page uses (a misspelt key), or a page id in
src/namemeaning_more.py does not exist. The decoder can explain every letter of a name and still be wrong (Tywyn as
tŷ + gwyn), so read the list: that is the check that matters.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import data as D  # noqa: E402
import namemeaning as NM  # noqa: E402
import namemeaning_more as M  # noqa: E402
import ref_towns as RT  # noqa: E402
import royal as RY  # noqa: E402


def words(plist):
    return " | ".join(" + ".join(f"{p[0]} = {p[1]}" for p in w) for w in plist) or "(meaning only)"


def main(kind=None):
    used, rows = set(), []
    if kind in (None, "towns"):
        for ts in RT.TOWNS.values():
            for t in ts:
                en = t["en"].replace(" (Pembrokeshire)", "")
                names = [t["cy"]] + ([en] if en != t["cy"] else [])
                used.update(names)
                rows.append((t["cy"], t["mEn"], "  //  ".join(words(NM.parts(n)) for n in names)))
    if kind in (None, "places"):
        for pid, x in M.PLACES.items():
            used.add(x[0])
            rows.append((x[0], x[1], words([] if x[0] in M.NO_WORDS else NM.parts(x[0]))))
    if kind in (None, "realms"):
        for rid, x in M.REALMS.items():
            used.update(x[3])
            rows.append((x[0], x[1], "  //  ".join(words(NM.parts(n)) for n in x[3]) or "(meaning only)"))
    if kind in (None, "people"):
        for slug, x in M.PEOPLE.items():
            rows.append((x[0], x[1], words(x[3])))
    for name, mean, w in rows:
        print(f"{name}: {mean}\n    {w}")
    bad = []
    if kind is None:
        bad += [f"PARTS has a name no page uses: {k}" for k in NM.PARTS if k not in used]
        ids = {p["id"] for p in D.PLACES}
        bad += [f"no such place: {k}" for k in M.PLACES if k not in ids]
        ids = {p[0] for p in D.PEOPLE}
        bad += [f"no such person: {k}" for k in M.PEOPLE if k not in ids]
        ids = {r["id"] for r in RY.REALMS}
        bad += [f"no such kingdom: {k}" for k in M.REALMS if k not in ids]
    print(f"\n{len(rows)} names")
    for b in bad:
        print("PROBLEM:", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
