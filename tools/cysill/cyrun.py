import sys, time, os, csv, hashlib, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cylib import *
from cyocr import capture, crop_balloon, ocr, balloon_image
DEBUG_DIR = os.environ.get('CY_DEBUG_DIR')
_dbg = [0]

WORK = r"D:\Website\historyofwales.cymru\_work\cysill"
OCR_FIX = str.maketrans({"ö": "ô", "ä": "â", "ë": "ê", "ü": "û"})


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def clean_row(row):
    out = []
    for i, v in enumerate(row):
        v = str(v)
        if i == 3:  # explanation: drop stray 1-2 char OCR fragments (balloon icon / close box)
            v = " | ".join(p for p in (x.strip() for x in v.split("|")) if len(p) > 2)
        v = v.replace("\r\n", " / ").replace("\r", " / ").replace("\n", " / ").replace("\x0b", " / ").replace("\t", " ")
        out.append(v)
    return out


def balloon_handle(pid):
    for h in proc_windows(pid, visible_only=False):
        if win32gui.GetClassName(h) == "TJvBalloonWindowEx":
            return h
    return None


def read_balloon(pid):
    h = balloon_handle(pid)
    if not h or not win32gui.IsWindowVisible(h):
        return ""
    try:
        img = balloon_image(h)
        if DEBUG_DIR:
            capture(h).save(os.path.join(DEBUG_DIR, f'raw{_dbg[0]+1:03d}.png'))
        if DEBUG_DIR:
            _dbg[0] += 1; img.save(os.path.join(DEBUG_DIR, f'b{_dbg[0]:03d}.png'))
        best = ""
        for sc in (1, 2):
            lines = ocr(img, sc)
            lines = [l.translate(OCR_FIX).strip() for l in lines if l.strip()]
            lines = [l[2:] if l.startswith(("O ", "0 ", "o ")) else l for l in lines]
            lines = [l[:-2] if l.endswith((" X", " x")) else l for l in lines]
            txt = " | ".join(lines)
            if len(txt) > len(best):
                best = txt
        import re
        best = re.sub(r"(?<![A-Za-z])Il(?=[a-zâêîôûŵŷ])", "ll", best)
        return best
    except Exception as e:
        return f"[OCR error: {e}]"


def other_dialogs(c):
    return [h for h in c.dialogs() if win32gui.GetClassName(h) not in ("TJvBalloonWindowEx", "SysShadow", "WorkerW")
            and win32gui.IsWindowVisible(h)]


def dialog_info(h):
    btns = {wtext(k).replace("&", ""): k for k in children(h) if win32gui.GetClassName(k) == "TButton" and win32gui.IsWindowVisible(k)}
    try:
        txt = " | ".join(l.translate(OCR_FIX) for l in ocr(capture(h), 1))
    except Exception as e:
        txt = f"[OCR error {e}]"
    return win32gui.GetClassName(h), txt, btns


def press(h):
    win32api.PostMessage(h, win32con.BM_CLICK, 0, 0)


def wait_for(cond, timeout=10, step=0.1):
    t0 = time.time()
    while time.time() - t0 < timeout:
        v = cond()
        if v:
            return v
        time.sleep(step)
    return None


def close_doc(c):
    c.refresh()
    if " - " not in c.title():
        return
    c.menu(4)
    time.sleep(0.8)
    for h in other_dialogs(c):
        cls, txt, btns = dialog_info(h)
        log("close dialog:", cls, txt, list(btns))
        if "Na" in btns:
            press(btns["Na"])  # do not save
        else:
            raise SystemExit(f"Unexpected dialog on close: {cls} {txt} {list(btns)}")
    ok = wait_for(lambda: (c.refresh() or " - " not in c.title()), 10)
    if not ok:
        raise SystemExit("Document did not close")


def clear_ignore(c):
    c.menu(12)
    time.sleep(0.8)
    for h in other_dialogs(c):
        cls, txt, btns = dialog_info(h)
        log("clear-ignore dialog:", cls, txt, list(btns))
        for name in ("Iawn", "Ie", "OK", "Yes"):
            if name in btns:
                press(btns[name]); break
        else:
            raise SystemExit("Unexpected dialog on clear ignore list")
        time.sleep(0.5)


def open_file(c, path):
    c.menu(2)
    dlg = wait_for(lambda: [h for h in other_dialogs(c) if win32gui.GetClassName(h) == "#32770"], 10)
    if not dlg:
        raise SystemExit("Open dialog did not appear")
    dlg = dlg[0]
    kids = children(dlg)
    ed = [k for k in kids if win32gui.GetClassName(k) == "Edit"][0]
    ok = [k for k in kids if win32gui.GetClassName(k) == "Button" and wtext(k) == "&Open"][0]
    ctypes.windll.user32.SendMessageW(ed, win32con.WM_SETTEXT, 0, path)
    press(ok)
    if not wait_for(lambda: (c.refresh() or path.lower() in c.title().lower()), 15):
        raise SystemExit("File did not open")
    time.sleep(1)
    c.refresh()


def flag_state(c):
    cs = c.caret()[0]
    runs = c.red_runs(cs - 400, cs + 400)
    bh = balloon_handle(c.pid)
    bal = win32gui.GetWindowRect(bh) if bh and win32gui.IsWindowVisible(bh) else None
    return cs, tuple(runs), tuple(c.suggestions()), tuple(c.visible_buttons()), bal


def cluster(runs, caret):
    if not runs:
        return None
    groups = [[runs[0]]]
    for r in runs[1:]:
        if r[0] - groups[-1][-1][1] <= 3:
            groups[-1].append(r)
        else:
            groups.append([r])
    def dist(g):
        s, e = g[0][0], g[-1][1]
        return 0 if s <= caret <= e else min(abs(caret - s), abs(caret - e))
    g = min(groups, key=dist)
    return g[0][0], g[-1][1]


def run_file(c, name, max_flags=100000):
    path = os.path.join(WORK, name)
    out = os.path.join(WORK, "log-" + (name[5:].split(".")[0] if name.startswith("rhan-") else name.split(".")[0]) + ".tsv")
    close_doc(c)
    clear_ignore(c)
    open_file(c, path)
    d = c.doc()
    full = c.text_range(0, c.story_len())
    log("opened", name, "chars", len(full))
    orig = full
    f = open(out, "w", encoding="utf-8", newline="")
    w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writerow(["file", "line", "flagged", "explanation", "suggestion1", "suggestion2", "suggestion3", "context"])
    c.click("Gwirio")
    prev = None
    n = 0
    timeouts = 0
    end_msg = ""
    while n < max_flags:
        def changed():
            dl = other_dialogs(c)
            if dl:
                return ("dialog", dl[0])
            try:
                st = flag_state(c)
            except Exception:
                return None
            if st != prev and "Anwybyddu" in st[3]:
                return ("flag", st)
            if "Gwirio" in st[3] and "Anwybyddu" not in st[3]:
                return ("end", st)
            return None
        res = wait_for(changed, 12)
        if res is None:
            timeouts += 1
            log("timeout waiting for change; buttons", c.visible_buttons(), "timeouts", timeouts)
            if timeouts >= 3:
                end_msg = "ABORTED: state stopped changing"
                break
            c.refresh()
            c.click("Anwybyddu")
            continue
        timeouts = 0
        # let it settle: two equal reads in a row
        st = res[1] if res[0] != "dialog" else None
        if res[0] != "dialog":
            for _ in range(12):
                time.sleep(0.25)
                if other_dialogs(c):
                    res = ("dialog", other_dialogs(c)[0]); break
                st2 = flag_state(c)
                if st2 == st:
                    break
                st = st2
        if res[0] == "end":
            time.sleep(1.0)
            if other_dialogs(c):
                res = ("dialog", other_dialogs(c)[0])
            elif "Anwybyddu" not in flag_state(c)[3]:
                end_msg = "check ended (Gwirio button back, no dialog)"
                break
            else:
                continue
        if res[0] == "dialog":
            time.sleep(0.3)
            cls, txt, btns = dialog_info(res[1])
            log("dialog:", cls, txt, list(btns))
            if cls == "#32770" and not btns:
                btns = {wtext(k).replace("&", ""): k for k in children(res[1]) if win32gui.GetClassName(k) == "Button"}
            if set(btns) <= {"Iawn", "OK"} and btns:
                end_msg = txt
                press(list(btns.values())[0])
                time.sleep(1)
                break
            end_msg = f"STOPPED at unexpected dialog: {cls} {txt} {list(btns)}"
            break
        if "Anwybyddu" not in st[3]:
            continue
        cs, runs, sugg, vb, _bal = st
        rng = cluster(list(runs), cs)
        if rng is None:
            s = e = cs
            before = full[max(0, cs - 40):cs].replace("\r", " / ")
            flagged = "[no highlight; position after: …" + before.strip()[-25:] + "]"
        else:
            s, e = rng
            flagged = None
        if flagged is None:
            flagged = c.text_range(s, e)
        expl = read_balloon(c.pid)
        full = c.text_range(0, c.story_len())  # live text: Cysill can change it during the check
        line_no = full.count("\r", 0, s) + 1
        ps = full.rfind("\r", 0, s) + 1
        pe = full.find("\r", e)
        pe = len(full) if pe == -1 else pe
        para = full[ps:pe]
        if len(para) > 400:
            a = max(ps, s - 150); b = min(pe, e + 150)
            para = ("…" if a > ps else "") + full[a:b] + ("…" if b < pe else "")
        para = para.replace("\t", " ").replace("\ufeff", "")
        sg = list(sugg[:3]) + [""] * (3 - len(sugg[:3]))
        w.writerow(clean_row([name, line_no, flagged, expl] + sg + [para]))
        f.flush()
        n += 1
        if n % 25 == 0:
            log(name, "flags so far", n, "pos", s, "/", len(full))
        prev = st
        if "Anwybyddu" not in vb:
            end_msg = f"STOPPED: no Anwybyddu button (buttons {vb})"
            break
        c.click("Anwybyddu")
    final = c.text_range(0, c.story_len())
    if final != orig:
        import difflib
        ol, fl = orig.split("\r"), final.split("\r")
        sm = difflib.SequenceMatcher(None, ol, fl, autojunk=False)
        with open(os.path.join(WORK, "changes-" + os.path.basename(out)[4:-4] + ".tsv"), "w", encoding="utf-8", newline="") as cf:
            cw = csv.writer(cf, delimiter="\t", lineterminator="\n")
            cw.writerow(["file", "line", "original line", "line after Cysill auto-correct (not saved)"])
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    continue
                for k in range(max(i2 - i1, j2 - j1)):
                    o = ol[i1 + k] if i1 + k < i2 else ""
                    n2 = fl[j1 + k] if j1 + k < j2 else ""
                    cw.writerow(clean_row([name, i1 + k + 1, o, n2]))
        log(name, "document text changed in Cysill during check (not saved)")
    f.close()
    log(name, "done:", n, "flags;", end_msg)
    return n, end_msg


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pid", type=int, required=True)
    ap.add_argument("--max", type=int, default=100000)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    c = Cysill(a.pid)
    results = []
    for fn in a.files:
        results.append((fn,) + run_file(c, fn, a.max))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.txt"), "a", encoding="utf-8") as rf:
        for r in results:
            rf.write("\t".join(map(str, r)) + "\n")
    print(results)

