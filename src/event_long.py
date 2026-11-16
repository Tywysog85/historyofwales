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
import event_long_revival as _revival
import event_long_industrial_a as _industrial_a
import event_long_industrial_b as _industrial_b
import event_long_industrial_c as _industrial_c
import event_long_industrial_d as _industrial_d
import event_long_modern_a as _modern_a
import event_long_modern_b as _modern_b
import event_long_modern_c as _modern_c
import event_long_today_a as _today_a
import event_long_today_b as _today_b

FILES = [_ancient, _britons, _roman, _saints, _kings, _medieval, _glyndwr, _dafydd, _tudor, _revival, _industrial_a, _industrial_b, _industrial_c, _industrial_d, _modern_a, _modern_b, _modern_c, _today_a, _today_b]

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
