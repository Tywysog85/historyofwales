"""A fixed puzzle for every day of the daily year challenge (site check, 26 Nov 2026).

The challenge used to pick its event by shuffling the whole list of events in the browser, so adding events changed the
puzzle for a date already played. Now each date is written once into src/daily_schedule.json (date -> the event's year and
English title, which do not change) and never rewritten. The first dates were filled with the puzzles the old shuffle gave,
so nobody's saved attempt changed. build.py adds new dates at the end when the list runs low, and gives the page a copy of
the puzzles for a few days either side of the build (the site is rebuilt every hour).

Correcting an event's year or title (Ifan's list, 23 Dec 2026): src/daily_published.json keeps the whole puzzle for every
date. Dates up to today are never touched again, so a puzzle people have played stays as they played it; later dates take
the correction. The event is found again by its title (when only the year changed) or by its year and Cymraeg title (when
only the English title changed). If both changed, or the event is gone, the build stops: add a line to
src/daily_moved.json, "old year|old English title": "new year|new English title". Commit src/daily_published.json.
Tests: python3 tools/test_publish_checks.py
"""
import datetime, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "daily_schedule.json")
DONE = os.path.join(HERE, "daily_published.json")
MOVED = os.path.join(HERE, "daily_moved.json")
START = datetime.date(2026, 11, 10)


def _key(e):
    return f"{e[0]}|{e[2]}"   # year | English title


def _old_pick(ev_rows):
    """The old browser shuffle (play.js, seed 20261110), in Python, for filling the first dates exactly as before."""
    pool = [e for e in ev_rows if e[0] >= 500 and not e[1]]
    seed = 20261110
    def rnd():
        nonlocal seed
        seed = (seed * 16807) % 2147483647
        return (seed - 1) / 2147483646
    a = pool[:]
    for i in range(len(a) - 1, 0, -1):
        j = int(rnd() * (i + 1)) // 1
        a[i], a[j] = a[j], a[i]
    return a


def schedule(ev_rows, today, ahead=400):
    """The date -> event key list, extended to `ahead` days past today; saved back when it grows."""
    try:
        with open(PATH, encoding="utf-8") as f:
            sch = json.load(f)
    except (OSError, ValueError):
        sch = {}
    pool = [e for e in ev_rows if e[0] >= 500 and not e[1]]
    keys = {_key(e) for e in pool}
    end = today + datetime.timedelta(days=ahead)
    if not sch:   # the first time: the dates so far, and on, keep the old shuffle's puzzles
        old = _old_pick(ev_rows)
        d = START
        while d <= end:
            n = (d - START).days
            sch[d.isoformat()] = _key(old[n % len(old)])
            d += datetime.timedelta(days=1)
    else:
        last = max(datetime.date.fromisoformat(k) for k in sch)
        if last < today + datetime.timedelta(days=60):   # new dates only: events not used in the last year first, in a fixed order
            recent = set(list(sch.values())[-365:])
            fresh = sorted((k for k in keys if k not in recent), key=lambda k: (hash_key(k), k)) or sorted(keys, key=hash_key)
            d, i = last + datetime.timedelta(days=1), 0
            while d <= end:
                sch[d.isoformat()] = fresh[i % len(fresh)]
                d += datetime.timedelta(days=1); i += 1
    with open(PATH, "w", encoding="utf-8", newline="\n") as f:   # "\n" on Windows too: CRLF there stopped the PC's git pull (7 Dec 2026)
        json.dump(sch, f, ensure_ascii=False, indent=0, sort_keys=True)
    return sch


def hash_key(k):
    import zlib
    return zlib.crc32(k.encode("utf-8"))


def _load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except OSError:
        return {}   # a broken file stops the build: it must never be taken for an empty record


def _finder(ev_rows, moved):
    """key, saved puzzle -> the event it means today (None when it cannot be told)."""
    pool = [e for e in ev_rows if e[0] >= 500 and not e[1]]
    by, title, cym = {}, {}, {}
    for e in ev_rows:
        by.setdefault(_key(e), e)
    for e in pool:
        title.setdefault(e[2], []).append(e)
        cym.setdefault((e[0], e[3]), []).append(e)

    def find(key, saved=None):
        seen = set()
        while key in moved and key not in seen:
            seen.add(key)
            key = moved[key]
        if key in by:
            return by[key]
        same = title.get(key.split("|", 1)[-1], [])
        if len(same) != 1 and saved:
            same = cym.get((saved[0], saved[2]), [])
        return same[0] if len(same) == 1 else None
    return find


def published(ev_rows, today):
    """The whole puzzle for every scheduled date: past days and today as they were published, later days as the site has
    them now. Returns (record, find)."""
    sch, old = schedule(ev_rows, today), _load(DONE)
    find = _finder(ev_rows, _load(MOVED))
    days = sorted(sch)
    gaps = [a for a, b in zip(days, days[1:]) if (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days != 1]
    if gaps:
        raise SystemExit(f"Daily challenge: no puzzle for the day after {', '.join(gaps[:5])} (src/daily_schedule.json)")
    new, lost, t = {}, [], today.isoformat()
    for d in days:
        if d <= t and d in old:
            new[d] = old[d]
            continue
        e = find(sch[d], old.get(d))
        if e:
            new[d] = [e[0], e[2], e[3], e[4], e[5], e[6]]
        else:
            lost.append(f"{d} ({sch[d]})")
    if lost:
        raise SystemExit("Daily challenge: these days' events are no longer on the timeline: " + "; ".join(lost[:10])
                         + ". Say which event each one is now in src/daily_moved.json (see src/dailyfix.py).")
    if new != old:
        with open(DONE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(new, f, ensure_ascii=False, indent=0, sort_keys=True)
    return new, find


def window(ev_rows, today, before=3, after=10):
    """The puzzles for a few days either side of the build, for the page: {date: [year, title en, title cy, era, ctx en, ctx cy, id]}."""
    rec, find = published(ev_rows, today)
    sch, out = _load(PATH), {}
    for n in range(-before, after + 1):
        d = (today + datetime.timedelta(days=n)).isoformat()
        if d in rec:
            e = find(sch.get(d, ""), rec[d])
            out[d] = rec[d] + [e[7] if e else 0]   # the last item only makes the link to the timeline
    return out
