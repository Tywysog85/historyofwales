"""Every Welsh saint with a page of their own (Ifan, 18 November 2026: "i want all the welsh saints mentioned on the
site, a page for each"). The master list is notes/archive/saints-master.md. Each batch is a file src/saintpages_<n>.py with:
  PEOPLE  people2a.P(...) entries (era "saints", field "faith")
  LONG    person id -> dict(en, cy, refs) in the person_long format (src/person_long.py)
  CITES   source chips in the src/cites.py format (keys start "sp-")
  PICS    person id -> (Commons file, author, licence, licence link, what it shows EN, CY): a church or holy well
  REGION  person id -> dict(region=<src/saints.py REGIONS id>, feast=(day, month) or None, places=[llan names], y=year)
  LL      new llan names -> (lat, lon, English name or None, away) for src/saints.py
people2.py, person_long.py, pictures.py and saints.py read this file. EDITORIAL.md applies to every word."""
import glob
import importlib
import os

PEOPLE, LONG, CITES, PICS, REGION, LL = [], {}, {}, {}, {}, {}
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "saintpages_*.py"))):
    _m = importlib.import_module(os.path.basename(_f)[:-3])
    PEOPLE += _m.PEOPLE
    for _name, _d in (("LONG", LONG), ("CITES", CITES), ("PICS", PICS), ("REGION", REGION), ("LL", LL)):
        for _k, _v in getattr(_m, _name, {}).items():
            if _k in _d and _name != "LL":
                raise SystemExit(f"saintpages: {_name} key {_k!r} given twice ({_m.__name__})")
            _d[_k] = _v
