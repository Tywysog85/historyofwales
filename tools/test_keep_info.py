"""Tests for src/keep_info.py (Ifan's specification of 22 December 2026, tests 01-30). No build needed:
    python3 tools/test_keep_info.py
Each test writes a small snapshot and approval file in a temporary folder and runs keep_info.check on made-up counts."""
import datetime
import os
import sys
import tempfile
import contextlib
import io

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import keep_info as K  # noqa: E402

TODAY = datetime.date(2026, 12, 22)
HEAD = "# Saved counts\n# page\t" + "\t".join(K.FIELDS) + "\n"
EN, CY = "en/people/dafydd-ap-llywelyn", "cy/pobl/dafydd-ap-llywelyn"
# the real rows from PR 1787 (Ifan's worked example)
DAF_EN = [(9404, 44, 1, 0, 10, 320, 72, 1), (9531, 44, 1, 0, 10, 328, 73, 1)]
DAF_CY = [(8682, 44, 1, 0, 10, 320, 72, 1), (8791, 44, 1, 0, 10, 328, 73, 1)]
RH_EN, RH_CY = "en/towns/rhosllannerchrugog", "cy/trefi/rhosllannerchrugog"
RHOS_EN = [(7242, 30, 0, 0, 8, 330, 17, 1), (4243, 30, 0, 0, 8, 187, 14, 1)]
RHOS_CY = [(6387, 30, 0, 0, 8, 330, 17, 1), (4044, 30, 0, 0, 8, 187, 14, 1)]


def W(r):
    """Old eight-count test rows get claims and sources 0 (tests of those two counts give all ten)."""
    return tuple(r) + (0,) * (len(K.FIELDS) - len(r))


def Wn(now):
    return {k: W(v) for k, v in now.items()}


def row(r):
    return "\t".join(str(x) for x in r)


def setup(rows, ok=""):
    d = tempfile.mkdtemp(prefix="keeptest-")
    snap, okp = os.path.join(d, "page_keep.tsv"), os.path.join(d, "page_keep_ok.txt")
    with open(snap, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(HEAD + "".join(f"{k}\t{row(W(r))}\n" for k, r in rows))
    with open(okp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# approvals\n" + ok)
    return snap, okp


def run(rows, now, ok="", write=True, today=TODAY):
    """(passed, message, snapshot text after, approvals text after, snapshot text before, approvals before)."""
    snap, okp = setup(rows, ok)
    before = open(snap, "rb").read(), open(okp, "rb").read()
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            K.check(None, write=write, snap_path=snap, ok_path=okp, today=today, now=Wn(now))
        passed, msg = True, out.getvalue()
    except SystemExit as e:
        passed, msg = False, str(e)
    return passed, msg, open(snap, "rb").read(), open(okp, "rb").read(), before[0], before[1]


def cit(base, c):
    r = list(base)
    r[5] = c
    return tuple(r)


def saved_rows(text):
    return [ln.split("\t", 1)[0] for ln in text.decode().splitlines() if ln and not ln.startswith("#")]


TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


@test
def t01_identical_duplicates_collapse():
    r = DAF_EN[1]
    p, _, after, *_ = run([(EN, r), (EN, r)], {EN: r})
    assert p and saved_rows(after) == [EN], after


@test
def t02_conflict_rejects_320_to_327():
    for c in range(320, 328):
        new = cit(DAF_EN[1], c)
        for order in (DAF_EN, DAF_EN[::-1]):
            p, msg, *_ = run([(EN, x) for x in order], {EN: new})
            assert not p and "citations 328->" in msg, (c, msg)


@test
def t03_319_fails():
    p, *_ = run([(EN, x) for x in DAF_EN], {EN: cit(DAF_EN[1], 319)})
    assert not p


@test
def t04_328_329_pass():
    for c in (328, 329):
        p, msg, *_ = run([(EN, x) for x in DAF_EN], {EN: cit(DAF_EN[1], c)})
        assert p, msg


APPROVE = f"{EN} | citations 328->320, pictures 73->72 | 2026-12-22 | d3 read-through: third telling cut (PR 1787)\n"


@test
def t05_approved_328_to_320_passes():
    new = (9404, 44, 1, 0, 10, 320, 72, 1)
    p, msg, after, *_ = run([(EN, x) for x in DAF_EN], {EN: new}, APPROVE)
    assert p, msg
    assert f"{EN}\t{row(new)}" in after.decode()


@test
def t06_approval_rejects_319():
    p, *_ = run([(EN, x) for x in DAF_EN], {EN: (9404, 44, 1, 0, 10, 319, 72, 1)}, APPROVE)
    assert not p


@test
def t07_citation_approval_no_picture_or_credit_loss():
    ok = f"{EN} | citations 328->320 | 2026-12-22 | cut\n"
    rows = [(EN, DAF_EN[1])]
    for new in ((9531, 44, 1, 0, 10, 320, 72, 1), (9531, 44, 1, 0, 10, 320, 73, 0)):
        p, msg, *_ = run(rows, {EN: new}, ok)
        assert not p and ("pictures" in msg or "credits" in msg), msg


@test
def t08_approval_no_page_deletion():
    p, msg, *_ = run([(EN, x) for x in DAF_EN], {}, APPROVE)
    assert not p and "page gone" in msg


@test
def t09_consumed_approval_not_reused():
    # the snapshot already holds 320 (approval used); a further cut to 319 or a lost picture still stops
    rows = [(EN, DAF_EN[0])]
    for new in (cit(DAF_EN[0], 319), (9404, 44, 1, 0, 10, 320, 71, 1)):
        p, *_ = run(rows, {EN: new}, APPROVE)
        assert not p
    # after the retirement days the inactive approval is taken out of the file
    p, _, _, okafter, *_ = run(rows, {EN: DAF_EN[0]}, APPROVE, today=TODAY + datetime.timedelta(days=4))
    assert p and EN not in okafter.decode()


@test
def t10_languages_independent():
    ok = f"{EN} | citations 328->320 | 2026-12-22 | cut\n"
    rows = [(EN, DAF_EN[1]), (CY, DAF_CY[1])]
    p, msg, *_ = run(rows, {EN: cit(DAF_EN[1], 320), CY: cit(DAF_CY[1], 320)}, ok)
    assert not p and CY in msg and f"{EN} (" not in msg, msg


@test
def t11_row_order_same_result():
    for c in (319, 324, 328):
        a = run([(EN, x) for x in DAF_EN], {EN: cit(DAF_EN[1], c)})
        b = run([(EN, x) for x in DAF_EN[::-1]], {EN: cit(DAF_EN[1], c)})
        assert a[0] == b[0] and a[1] == b[1] and (not a[0] or a[2] == b[2]), c


@test
def t12_three_and_four_rows_all_checked():
    import itertools
    rs = [(9000, 40, 1, 0, 10, 300, 70, 1), (9100, 40, 1, 0, 11, 290, 70, 1), (9050, 40, 2, 0, 10, 290, 70, 1),
          (9000, 40, 1, 1, 10, 290, 70, 1)]
    new = (9100, 40, 1, 0, 10, 300, 70, 1)   # loses a reference against row 2, a quote against row 3, a verse vs row 4
    for perm in itertools.permutations(rs):
        p, msg, *_ = run([(EN, x) for x in perm], {EN: new})
        assert not p and "references" in msg and "quotes" in msg and "verses" in msg, msg
    for perm in itertools.permutations(rs[:3]):
        p, *_ = run([(EN, x) for x in perm], {EN: new})
        assert not p


@test
def t13_mixed_reductions_no_weak_baseline():
    a = (2000, 9, 2, 5, 6, 40, 8, 2)
    b = (1000, 6, 1, 3, 4, 20, 5, 1)
    mix = (1000, 6, 1, 3, 4, 20, 5, 1)
    for i in range(8):                       # every field: taking a lower value from row b must stop
        c = list(a)
        c[i] = b[i]
        p, *_ = run([(EN, a), (EN, b)], {EN: tuple(c)})
        assert not p or K.FIELDS[i] in ("words", "headings") and not K.losses(W(a), W(tuple(c))), K.FIELDS[i]
    p, *_ = run([(EN, a), (EN, b)], {EN: mix})
    assert not p


@test
def t14_dafydd_both_languages():
    rows = [(EN, x) for x in DAF_EN] + [(CY, x) for x in DAF_CY]
    p, msg, *_ = run(rows, {EN: DAF_EN[0], CY: DAF_CY[0]})
    assert not p and EN in msg and CY in msg
    ok = APPROVE + f"{CY} | citations 328->320, pictures 73->72 | 2026-12-22 | d3 read-through (PR 1787)\n"
    p, msg, after, *_ = run(rows, {EN: DAF_EN[0], CY: DAF_CY[0]}, ok)
    assert p and saved_rows(after) == sorted([EN, CY]), msg
    # today's pages have 74 pictures (growth after the cut) and still pass with the approval
    p, msg, *_ = run(rows, {EN: (9404, 44, 1, 0, 10, 320, 74, 1), CY: (8682, 44, 1, 0, 10, 320, 74, 1)}, ok)
    assert p, msg


@test
def t15_rhosllannerchrugog_both_languages():
    rows = [(RH_EN, x) for x in RHOS_EN] + [(RH_CY, x) for x in RHOS_CY]
    p, msg, *_ = run(rows, {RH_EN: RHOS_EN[1], RH_CY: RHOS_CY[1]})
    assert not p and "words 7242->4243" in msg and "citations 330->187" in msg and RH_CY in msg
    p, msg, *_ = run(rows, {RH_EN: RHOS_EN[0], RH_CY: RHOS_CY[0]})
    assert p, msg


@test
def t16_word_threshold():
    base = (1000, 5, 0, 0, 1, 1, 1, 1)
    assert run([(EN, base)], {EN: (900,) + base[1:]})[0]
    assert not run([(EN, base)], {EN: (899,) + base[1:]})[0]


@test
def t17_heading_threshold():
    base = (1000, 9, 0, 0, 1, 1, 1, 1)
    assert run([(EN, base)], {EN: (1000, 6) + base[2:]})[0]
    assert not run([(EN, base)], {EN: (1000, 5) + base[2:]})[0]


@test
def t18_one_less_in_strict_fields_fails():
    base = (1000, 5, 2, 2, 2, 2, 2, 2)
    for i in range(2, 8):
        new = list(base)
        new[i] -= 1
        p, msg, *_ = run([(EN, base)], {EN: tuple(new)})
        assert not p and K.FIELDS[i] in msg
        ok = f"{EN} | {K.FIELDS[i]} 2->1 | 2026-12-22 | test\n"
        assert run([(EN, base)], {EN: tuple(new)}, ok)[0]


@test
def t19_small_word_cuts_add_up():
    base = (1000, 5, 0, 0, 1, 1, 1, 1)
    snap, okp = setup([(EN, base)])
    w = 1000
    for _ in range(12):                       # 12 cuts of 20 words, each under the saving step
        w -= 20
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now=Wn({EN: (w,) + base[1:]}))
        except SystemExit:
            break
    assert w <= 899, w                        # stopped once the cuts added up past a tenth


@test
def t20_damaged_rows_fail_safely():
    for bad in (f"{EN}\t9404\t44\t1\n", f"{EN}\t9404\t44\t1\t0\t10\t320\t72\t1\t5\n", f"{EN}\t9404\t44\t1\t0\t10\t-3\t72\t1\n",
                f"{EN}\t9404\t44\t1\t0\t10\tx\t72\t1\n", f"\t9404\t44\t1\t0\t10\t3\t72\t1\n", "<<<<<<< HEAD\n", "=======\n"):
        snap, okp = setup([(EN, DAF_EN[1])])
        with open(snap, "a", encoding="utf-8") as fh:
            fh.write(bad)
        before = open(snap, "rb").read()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now={EN: DAF_EN[1]})
            raise AssertionError(f"passed on {bad!r}")
        except SystemExit as e:
            assert "damaged" in str(e), e
        assert open(snap, "rb").read() == before


@test
def t21_missing_page_fails():
    p, msg, *_ = run([(EN, DAF_EN[1])], {})
    assert not p and "page gone" in msg


@test
def t22_approved_move_passes():
    ok = f"{EN} | gone | 2026-12-22 | merged into en/people/dafydd-ii\n"
    p, msg, after, *_ = run([(EN, DAF_EN[1]), ("en/people/x", DAF_EN[0])], {"en/people/x": DAF_EN[0]}, ok)
    assert p and EN not in after.decode(), msg


@test
def t23_failed_check_changes_nothing():
    ok = "en/people/x | citations 20->10 | 2026-12-01 | old\n"   # an inactive old approval due to retire
    p, _, after, okafter, before, okbefore = run([(EN, DAF_EN[1]), ("en/people/x", DAF_EN[0])],
                                                 {EN: cit(DAF_EN[1], 300), "en/people/x": DAF_EN[0], "en/people/new": DAF_EN[0]}, ok)
    assert not p and after == before and okafter == okbefore


@test
def t24_read_only_never_writes():
    ok = "en/people/x | citations 20->10 | 2026-12-01 | old\n"
    p, _, after, okafter, before, okbefore = run([(EN, x) for x in DAF_EN], {EN: (9800, 44, 1, 0, 10, 330, 75, 1),
                                                 "en/people/new": DAF_EN[0]}, ok, write=False)
    assert p and after == before and okafter == okbefore


@test
def t25_one_row_each_and_stable():
    snap, okp = setup([(EN, x) for x in DAF_EN] + [(CY, DAF_CY[1]), (CY, DAF_CY[1])])
    now = {EN: (9600, 44, 1, 0, 10, 330, 74, 1), CY: DAF_CY[1]}
    with contextlib.redirect_stdout(io.StringIO()):
        K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now=Wn(now))
    one = open(snap, "rb").read()
    assert saved_rows(one) == sorted([EN, CY])
    with contextlib.redirect_stdout(io.StringIO()):
        K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now=Wn(now))
    assert open(snap, "rb").read() == one


@test
def t26_new_page_added():
    p, _, after, *_ = run([(EN, DAF_EN[1])], {EN: DAF_EN[1], "en/people/new": (1200, 5, 0, 0, 3, 9, 2, 1)})
    assert p and "en/people/new\t1200" in after.decode()


@test
def t27_growth_passes():
    p, msg, after, *_ = run([(EN, DAF_EN[1])], {EN: (12000, 50, 2, 4, 12, 400, 80, 2)})
    assert p and "12000" in after.decode(), msg


@test
def t28_one_failure_blocks_all_updates():
    ok = "en/people/x | citations 20->10 | 2026-12-01 | old\n"
    rows = [(EN, DAF_EN[1]), (CY, DAF_CY[1])]
    p, _, after, okafter, before, okbefore = run(rows, {EN: (12000, 50, 2, 4, 12, 400, 80, 2), CY: cit(DAF_CY[1], 327),
                                                        "en/people/new": DAF_EN[0]}, ok)
    assert not p and after == before and okafter == okbefore


@test
def t29_old_approval_cannot_override_newer_row():
    rows = [(EN, DAF_EN[1]), (EN, cit(DAF_EN[1], 335))]       # a newer row with more citations
    p, msg, *_ = run(rows, {EN: cit(DAF_EN[1], 320)}, f"{EN} | citations 328->320 | 2026-12-22 | cut\n")
    assert not p and "citations 335->320" in msg, msg


@test
def t30_reconciling_never_lowers_without_approval():
    import random
    rnd = random.Random(1)
    for _ in range(300):
        a = tuple(rnd.randint(1, 50) for _ in K.FIELDS)
        b = tuple(max(0, x + rnd.randint(-3, 3)) for x in a)
        new = tuple(max(0, x + rnd.randint(-3, 3)) for x in a)
        p, _, after, *_ = run([(EN, a), (EN, b)], {EN: new})
        if p:
            saved = [tuple(int(x) for x in ln.split("\t")[1:]) for ln in after.decode().splitlines()
                     if ln.startswith(EN)][0]
            assert saved in (W(a), W(b), W(new))              # a real row, never a made-up mix
            assert not K.losses(W(a), W(new)) and not K.losses(W(b), W(new))
        else:
            assert K.losses(W(a), W(new)) or K.losses(W(b), W(new))


@test
def t31_badly_written_approval_stops():
    for bad in (f"{EN} | citations 320->328 | 2026-12-22 | goes up\n", f"{EN} | cites 328->320 | 2026-12-22 | x\n",
                f"{EN} | citations 328->320 | 22/12/2026 | x\n", f"{EN} | citations 328->320 | 2026-12-22 |\n"):
        p, msg, *_ = run([(EN, DAF_EN[1])], {EN: DAF_EN[1]}, bad)
        assert not p and "badly written" in msg, bad


@test
def t32_old_page_only_lines_allow_nothing():
    p, msg, *_ = run([(EN, DAF_EN[1])], {EN: DAF_EN[0]}, f"{EN}   d3 read-through: third telling cut (PR 1787)\n")
    assert not p and "no longer allow" in msg


@test
def t33_deferred_save_writes_only_when_called():
    snap, okp = setup([(EN, DAF_EN[1])])
    before = open(snap, "rb").read()
    with contextlib.redirect_stdout(io.StringIO()):
        save = K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now=Wn({EN: (12000, 50, 2, 4, 12, 400, 80, 2)}), defer=True)
    assert open(snap, "rb").read() == before      # a later build check failing here leaves the file as it was
    save()
    assert b"12000" in open(snap, "rb").read()


def page(claims, pics=("photos/a.webp",), hero="photos/hero.webp"):
    """A small built page: claims is a list of claims, each a list of source keys."""
    body = "".join('<p>Word ' * 300 + '<span class="cite-w"><button class="cite has-nj">1</button>'
                   + "".join(f'<span class="cite-i" data-k="{k}">x</span>' for k in ks) + "</span></p>"
                   for ks in claims)
    figs = "".join(f'<figure><img src="/{p}?v=2" alt=""><figcaption>c</figcaption></figure>' for p in pics)
    return (f'<main><h1>T</h1><img class="hero-art" src="/{hero}" alt="">{figs}{body}'
            '<img class="ava" src="/photos/other-page.webp" alt=""></main>')


def run_ids(before, after, ok="", saved_ids=True):
    """Build `before`, save, then check `after` (pages as HTML); (passed, message, ids text after)."""
    snap, okp = setup([], ok)
    os.remove(snap)
    out, names = io.StringIO(), {}
    def go(h):
        ids = {}
        c = K.counts(h)
        ids[EN] = K.ids_of(h, names)
        K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now={EN: c}, ids_now=ids, names=names)
    with contextlib.redirect_stdout(out):
        go(before)
        if not saved_ids:
            os.remove(snap + ".ids")
        try:
            go(after)
            passed, msg = True, out.getvalue()
        except SystemExit as e:
            passed, msg = False, str(e)
    return passed, msg, open(snap + ".ids", encoding="utf-8").read() if os.path.exists(snap + ".ids") else ""


@test
def t34_two_claims_made_one_with_three_sources_stops():
    p, msg, _ = run_ids(page([["dwb-a"], ["dwb-b"]]), page([["dwb-a", "dwb-b", "coflein-c"]]))
    assert not p and "claims 2->1" in msg, msg


@test
def t35_claims_and_sources_counted_apart_from_citations():
    c = K.counts(page([["a", "b", "c"], ["d"]]))
    assert c[K.FIELDS.index("claims")] == 2 and c[K.FIELDS.index("sources")] == 4


@test
def t36_source_gone_stops_even_if_counts_stay():
    p, msg, _ = run_ids(page([["dwb-a"], ["dwb-b"]]), page([["dwb-a"], ["coflein-z"]]))
    assert not p and "source dwb-b" in msg, msg


@test
def t37_source_approval_lets_only_that_one_go():
    ok = f"{EN} | source dwb-b | 2026-12-22 | wrong source replaced\n"
    p, msg, ids = run_ids(page([["dwb-a"], ["dwb-b"]]), page([["dwb-a"], ["coflein-z"]]), ok)
    assert p, msg
    p, msg, _ = run_ids(page([["dwb-a"], ["dwb-b"]]), page([["coflein-y"], ["coflein-z"]]), ok)
    assert not p and "source dwb-a" in msg and "dwb-b" not in msg, msg


@test
def t38_picture_gone_stops_resized_copy_does_not():
    p, msg, _ = run_ids(page([["a"]], pics=("photos/a.webp", "photos/b.webp")), page([["a"]], pics=("photos/a.webp", "photos/c.webp")))
    assert not p and "picture b" in msg, msg
    p, msg, _ = run_ids(page([["a"]], pics=("photos/a.webp",)), page([["a"]], pics=("photos/a-s.webp",)))
    assert p, msg
    ok = f"{EN} | picture b.webp | 2026-12-22 | better photo\n"
    p, msg, _ = run_ids(page([["a"]], pics=("photos/a.webp", "photos/b.webp")), page([["a"]], pics=("photos/a.webp", "photos/c.webp")), ok)
    assert p, msg


@test
def t39_hero_counts_small_cards_of_other_pages_do_not():
    h = page([["a"]])
    assert len(K.ids_of(h)) == 3                       # one source, the figure, the main picture; not the ava card
    p, msg, _ = run_ids(h, page([["a"]], hero="photos/new-hero.webp"))
    assert not p and "picture hero" in msg, msg


@test
def t40_older_eight_count_row_checked_then_saved_with_ten():
    snap, okp = setup([])
    with open(snap, "a", encoding="utf-8") as fh:
        fh.write(EN + "\t" + "\t".join(map(str, DAF_EN[1])) + "\n")
    with contextlib.redirect_stdout(io.StringIO()):
        K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now={EN: DAF_EN[1] + (5, 9)})
    assert open(snap).read().splitlines()[-1] == EN + "\t" + "\t".join(map(str, DAF_EN[1] + (5, 9)))
    with open(snap, "a", encoding="utf-8") as fh:
        fh.write(EN + "\t" + "\t".join(map(str, cit(DAF_EN[1], 400))) + "\n")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now={EN: DAF_EN[1] + (5, 9)})
        assert False, "an older row still guards the old counts"
    except SystemExit as e:
        assert "citations 400->328" in str(e), e


@test
def t41_damaged_ids_file_stops():
    snap, okp = setup([(EN, DAF_EN[1])])
    with open(snap + ".ids", "w") as fh:
        fh.write(EN + "\tsXYZ\n")
    try:
        K.check(None, snap_path=snap, ok_path=okp, today=TODAY, now={EN: W(DAF_EN[1])}, ids_now={EN: set()})
        assert False
    except SystemExit as e:
        assert "page_keep_ids.tsv is damaged" in str(e)


if __name__ == "__main__":
    failed = 0
    for t in TESTS:
        try:
            t()
            print("ok  ", t.__name__)
        except AssertionError as e:
            failed += 1
            print("FAIL", t.__name__, str(e)[:300])
    print(f"{len(TESTS) - failed} of {len(TESTS)} tests passed")
    sys.exit(1 if failed else 0)
