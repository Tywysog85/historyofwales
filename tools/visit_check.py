"""Check that the day planner in the browser (src/static/visitplan.js) makes the same days as the one in src/visitplan.py,
which makes the ready-made days out. Run it after changing either:  python3 tools/visit_check.py
It plans every ready-made day and a few hundred others (towns, lengths, interests, free entry, swaps) in Python, then the
same in Node with the real visitplan.js, and lists any day that differs. Needs Node."""
import json, os, random, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
sys.path.insert(0, SRC)
import data as D, visit as VS, ref_sites as ST, thumbs as TH, gallery_photos as GP, ref_towns as RT, towns as TW, visitplan as VP  # noqa: E402

geo = json.load(open(os.path.join(SRC, "geo", "map.json"), encoding="utf-8"))
VP.setup(dict(D=D, VS=VS, ST=ST, TH=TH, GP=GP, RT=RT, TW=TW, SRC=SRC, e=str, card_pic=lambda h: None, geo=geo))
S = VP.stops()
T = VP.towns()
ix = {s["id"]: i for i, s in enumerate(S)}
rnd = random.Random(7)
cases = []
for a in VP.AREAS:
    cases.append(dict(start=list(a[3][2:]), len="day", kinds=[], free=0, out=0, ex=[], first=None, pins=a[7].split(), fill=0))
for n in range(300):
    t = rnd.choice(T)
    c = dict(start=[t[2], t[3]], len=rnd.choice(list(VP.LENGTHS)), kinds=sorted(rnd.sample(range(6), rnd.choice([6, 6, 3, 2, 1]))),
             free=rnd.random() < .25, out=rnd.random() < .2, ex=[], first=None, pins=[], fill=1)
    if n % 5 == 0:
        f = rnd.randrange(len(S))
        c["first"], c["start"] = f, [S[f]["lat"], S[f]["lon"]]
    if n % 7 == 0:
        c["ex"] = [S[j]["id"] for j in rnd.sample(range(len(S)), 15)]
    cases.append(c)
for c in cases:
    r = VP.plan(S, tuple(c["start"]), c["len"], c["kinds"] or None, c["free"], c["out"], c["ex"], c["first"], [ix[p] for p in c["pins"]], bool(c["fill"]))
    c["want"] = [S[j]["id"] for j in r]

# Repeatable checks (audit, 12 Dec 2026, item 18): each place once, nothing closed, tour-only or by appointment added by the
# planner, and the ready-made days in by last entry and out by closing in winter. Run after every visitor-data change.
problems = []
names = {}
for i, s in enumerate(S):
    k = s["en"].lower().replace("and falls", "").replace("and waterfall", "").strip()
    if k in names:
        problems.append(f"the same place twice: {s['id']} and {S[names[k]]['id']}")
    names[k] = i
    for j in range(i):
        if abs(S[j]["lat"] - s["lat"]) < .0015 and abs(S[j]["lon"] - s["lon"]) < .002 and S[j]["en"].split()[:2] == s["en"].split()[:2]:
            problems.append(f"two stops at one spot: {S[j]['id']} and {s['id']}")
TESTS = ["Nelson", "Denbigh", "Tenby", "Conwy", "Bala", "Criccieth", "Llanrwst", "Swansea", "Neath", "Cardiff", "Machynlleth", "Newport", "Chepstow", "Llandudno", "Brecon"]
tix = {t[0]: (t[2], t[3]) for t in T}
for town in TESTS:
    if town not in tix:
        continue
    for kinds in (None, [0], [1], [3], [4], [5]):
        for free in (False, True):
            r = VP.plan(S, tix[town], "day", kinds, free)
            ids = [S[j]["id"] for j in r]
            if len(set(ids)) != len(ids):
                problems.append(f"{town}: a stop twice: {ids}")
            for j in r:
                if S[j]["e"] in ("tour", "appt", "closed"):
                    problems.append(f"{town}: {S[j]['id']} ({S[j]['e']}) added by the planner")
                if kinds and S[j]["k"] not in kinds:
                    problems.append(f"{town}: {S[j]['id']} outside the chosen interest")
for a in VP.AREAS:
    st = (a[3][2], a[3][3])
    route = VP.in_time(S, VP.plan(S, st, "day", pins=[ix[x] for x in a[7].split()], fill=False), st)
    S2 = VP.winter_cut(S, route, st)
    for row in VP.timeline(S2, route, st)[0]:
        if row[0] == "stop" and S2[row[1]]["h"] and S2[row[1]]["h"][1][2] and row[3] > S2[row[1]]["h"][1][2] and S2[row[1]]["m"] >= 30 and row[2] <= S2[row[1]]["h"][1][1] - 30:
            problems.append(f"ready-made day {a[0]}: {S2[row[1]]['id']} {VP.hm(row[2])}-{VP.hm(row[3])} runs past its winter closing")
for p in problems:
    print("CHECK:", p)
print(f"planner checks: {len(problems)} problems")

js = open(os.path.join(SRC, "static", "visitplan.js"), encoding="utf-8").read()
runner = """
const fs = require('fs');
const [payload, cases] = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
global.window = { VPD: payload };
global.document = { documentElement: { classList: { contains: () => false } }, getElementById: () => null };
eval(fs.readFileSync(process.argv[3], 'utf8'));
const IX = {}; payload.s.forEach((r, i) => IX[r[0]] = i);
let bad = 0;
cases.forEach((c, n) => {
  const got = window.VP_PLAN(c.start, c.len, c.kinds, c.free, c.out, c.ex, c.first, c.pins.map(p => IX[p]), !!c.fill);
  if (got.join() !== c.want.join()) { bad++; console.log('case ' + n + ' differs:\\n  python ' + c.want.join(' ') + '\\n  js     ' + got.join(' ')); }
});
console.log(cases.length + ' days planned, ' + bad + ' differ');
process.exit(bad ? 1 : 0);
"""
with tempfile.TemporaryDirectory() as d:
    pj, rj = os.path.join(d, "in.json"), os.path.join(d, "run.js")
    json.dump([VP._payload(S, T), cases], open(pj, "w", encoding="utf-8"), ensure_ascii=False)
    open(rj, "w").write(runner)
    rc = subprocess.call(["node", rj, pj, os.path.join(SRC, "static", "visitplan.js")])
    sys.exit(rc or (1 if problems else 0))
