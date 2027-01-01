"""Fuller pages for the timeline events (Ifan, 14 November 2026: "can this be expanded on?" and then "and everything
else on the timeline").

Each age has its own file, event_long_<age>.py, holding three things:

  LONG[English title of the event, exactly as in data.py] = dict(
      en=[...], cy=[...],        the text, in the long-read codes: "## heading", "> quote | source", "|| left | right",
                                  "!! key" for a picture, [[cite:key]] after a full stop (src/cites.py)
      figs={key: (Commons file, maker, licence, licence link, caption EN, caption CY, width, height)},
      refs=[reading-list items in the src/refs.py format],   the "Further reading and references" at the foot
      dwb=[person ids],          optional: Dictionary of Welsh Biography links in the reading list
      top="g:..."                optional: the picture behind the title (src/pictures.py codes))
  CITES = {key: dict(...)}       the sources for the chips, in the src/cites.py format

src/eventpages.py lays the text out like a long read (contents list when there are four or more headings, headings that
can be linked to, pictures with their credits) and the page gets its own reading list. An event not yet written up keeps
its short telling from src/events_more.py.
"""
import event_long_ancient as _ancient
import event_long_britons as _britons
import event_long_roman as _roman
import event_long_saints as _saints
import event_long_kings as _kings
import event_long_medieval as _medieval
import event_long_glyndwr as _glyndwr
import event_long_dafydd as _dafydd
import event_long_tudor as _tudor
import event_long_tudor_b as _tudor_b
import event_long_tudor_c as _tudor_c  # the Civil War events (src/civilwar.py)
import event_long_revival as _revival
import event_long_revival_b as _revival_b
import event_long_industrial_a as _industrial_a
import event_long_industrial_b as _industrial_b
import event_long_industrial_c as _industrial_c
import event_long_industrial_d as _industrial_d
import event_long_industrial_e as _industrial_e
import event_long_industrial_f as _industrial_f  # the wool long read (src/wool.py)
import event_long_industrial_g as _industrial_g  # the iron and tinplate long read (src/iron.py)
import event_long_modern_a as _modern_a
import event_long_modern_b as _modern_b
import event_long_modern_c as _modern_c
import event_long_today_a as _today_a
import event_long_today_b as _today_b
import event_long_nz2026 as _nz2026  # Wales beat the All Blacks, 14 November 2026
import event_long_wladfa as _wladfa  # Y Wladfa, the 10-minute page (23 November 2026)
import event_long_edward2_capture as _edward2  # Edward II taken at Pant-y-Brâd, 1326 (30 November 2026)

FILES = [_ancient, _britons, _roman, _saints, _kings, _medieval, _glyndwr, _dafydd, _tudor, _tudor_b, _tudor_c, _revival, _revival_b, _industrial_a, _industrial_b, _industrial_c, _industrial_d, _industrial_e, _industrial_f, _industrial_g, _modern_a, _modern_b, _modern_c, _today_a, _today_b, _nz2026, _wladfa, _edward2]

import importlib  # noqa: E402
# The big castles, one file per castle (Ifan, 23 November 2026): event_long_castle_<castle>.py, same format
CASTLES = ("caernarfon", "harlech", "conwy", "dinefwr", "beaumaris", "dolwyddelan", "dolbadarn", "criccieth", "bere", "cardiff", "caerphilly", "pembroke", "chepstow", "kidwelly", "carreg_cennen", "raglan", "rhuddlan", "denbigh", "aberystwyth", "cardigan", "montgomery", "dinas_bran", "monmouth", "flint") + tuple("b%02d" % _i for _i in range(1, 41))
for _c in CASTLES:
    try:
        FILES.append(importlib.import_module("event_long_castle_" + _c))
    except ModuleNotFoundError as _err:
        if _err.name != "event_long_castle_" + _c:
            raise

LONG, CITES = {}, {}
for _m in FILES:
    for _k, _v in _m.LONG.items():
        if _k in LONG:
            raise SystemExit(f"src/event_long: the event '{_k}' is written up twice")
        LONG[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/event_long: source key '{_k}' is used twice")
        CITES[_k] = _v

# 3-minute pages (Ifan, 16 November 2026: "Get all the timeline pages up to 3 minutes"): more headed sections for each
# event, kept in src/event_more_<age>.py as ADD[English title] = dict(en=[...], cy=[...]) plus CITES, added after the
# write-up above (before a closing "Read more" heading, if there is one).
import importlib as _il, os as _os  # noqa: E402
MORE = []
for _age in ("ancient", "britons", "roman", "saints", "kings", "medieval", "glyndwr", "tudor", "revival",
             "industrial", "industrial_b", "industrial_c", "industrial_d", "modern", "modern_b", "modern_c", "today", "today_b", "5min", "5min_b"):
    if _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), f"event_more_{_age}.py")):
        MORE.append(_il.import_module(f"event_more_{_age}"))
for _m in MORE:
    for _k, _v in _m.CITES.items():
        if _k in CITES:
            raise SystemExit(f"src/event_long: source key '{_k}' is used twice")
        CITES[_k] = _v
    for _k, _a in _m.ADD.items():
        if _k not in LONG:
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has no write-up to add to")
        if len(_a["en"]) != len(_a["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}': English and Welsh have different numbers of lines")
        for _lang in ("en", "cy"):
            _p = list(LONG[_k][_lang])
            _hs = [i for i, x in enumerate(_p) if x.startswith("## ")]
            _at = _hs[-1] if _hs and _p[_hs[-1]][3:] in ("Read more", "Darllen mwy", "Darllen rhagor", "Find out more", "Dysgu rhagor") else len(_p)
            LONG[_k] = dict(LONG[_k], **{_lang: _p[:_at] + list(_a[_lang]) + _p[_at:]})

# Five-minute top-ups (Ifan, 23 November 2026), src/five_*.py, added the same way
import five as _five  # noqa: E402
for _k, _a in _five.adds("event").items():
    if _k not in LONG:
        raise SystemExit(f"src/five_*.py: event '{_k}' has no write-up to add to")
    for _lang in ("en", "cy"):
        _p = list(LONG[_k][_lang])
        _hs = [i for i, x in enumerate(_p) if x.startswith("## ")]
        _at = _hs[-1] if _hs and _p[_hs[-1]][3:] in ("Read more", "Darllen mwy", "Darllen rhagor", "Find out more", "Dysgu rhagor") else len(_p)
        LONG[_k] = dict(LONG[_k], **{_lang: _p[:_at] + list(_a[_lang]) + _p[_at:]})
_five.weave(LONG, "event", "src/event_long*.py")  # pages rewoven into one story (src/woven_*.py)
import woven_v31b as _wv31b  # noqa: E402  McKinley tariff pictures in the text (night run v31; five.weave carries no figs)
LONG["The McKinley tariff"]["figs"] = dict(LONG["The McKinley tariff"].get("figs") or {}, **_wv31b.FIGS)
import woven_v32b as _wv32b  # noqa: E402  Cadwaladr, Annals, Red Book, Alleluia pictures in the text (night run v32)
for _t, _ids in _wv32b.FIGS_BY_PAGE.items():
    LONG[_t]["figs"] = dict(LONG[_t].get("figs") or {}, **{k: _wv32b.FIGS[k] for k in _ids})
import woven_v33g as _wv33g  # noqa: E402  Barti Ddu: Strumble Head picture in the text (night run v33)
for _t, _ids in _wv33g.FIGS_BY_PAGE.items():
    LONG[_t]["figs"] = dict(LONG[_t].get("figs") or {}, **{k: _wv33g.FIGS[k] for k in _ids})
import woven_d01f as _wd01f  # noqa: E402  Camlann, Caesar on the Druids: pictures in the text (daytime batch d01, 1 Jan)
for _t, _ids in _wd01f.FIGS_BY_PAGE.items():
    LONG[_t]["figs"] = dict(LONG[_t].get("figs") or {}, **{k: _wd01f.FIGS[k] for k in _ids})


def check(events):
    """Stop the build if a write-up names an event that is not on the timeline (its title changed)."""
    titles = {ev[5] for ev in events}
    bad = [t for t in LONG if t not in titles]
    if bad:
        raise SystemExit("src/event_long: these events are not on the timeline: " + ", ".join(bad))
    for t, x in LONG.items():
        he = [a for a in x["en"] if a.startswith("## ")]
        hc = [a for a in x["cy"] if a.startswith("## ")]
        fe = [a for a in x["en"] if a.startswith("!! ")]
        fc = [a for a in x["cy"] if a.startswith("!! ")]
        if len(he) != len(hc) or fe != fc:
            raise SystemExit(f"src/event_long: '{t}': the English and Welsh must have the same headings and pictures in the same order")


def minutes(x):
    words = sum(len(a.split()) for a in x["en"] if not a.startswith("!! "))
    return max(1, round(words / 220))
