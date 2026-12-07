"""A fixed puzzle for every day of the daily year challenge (site check, 26 Nov 2026).

The challenge used to pick its event by shuffling the whole list of events in the browser, so adding events changed the
puzzle for a date already played. Now each date is written once into src/daily_schedule.json (date -> the event's year and
English title, which do not change) and never rewritten. The first dates were filled with the puzzles the old shuffle gave,
so nobody's saved attempt changed. build.py adds new dates at the end when the list runs low, and gives the page a copy of
the puzzles for a few days either side of the build (the site is rebuilt every hour).
"""
import datetime, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "daily_schedule.json")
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


def window(ev_rows, today, before=3, after=10):
    """The puzzles for a few days either side of the build, for the page: {date: [year, title en, title cy, era, ctx en, ctx cy, id]}."""
    sch = schedule(ev_rows, today)
    by = {}
    for e in ev_rows:
        by.setdefault(_key(e), e)
    out, missing = {}, []
    for n in range(-before, after + 1):
        d = (today + datetime.timedelta(days=n)).isoformat()
        e = by.get(sch.get(d, ""))
        if e:
            out[d] = [e[0], e[2], e[3], e[4], e[5], e[6], e[7]]
        elif d in sch:
            missing.append(d)
    if missing:
        print(f"Daily challenge: the event for {', '.join(missing)} has changed its year or title; those days use a spare puzzle (src/daily_schedule.json).")
    return out
