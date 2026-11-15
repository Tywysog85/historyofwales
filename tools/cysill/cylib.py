import ctypes, time, warnings
warnings.filterwarnings("ignore")
from ctypes import POINTER, byref
import win32gui, win32process, win32con, win32api
import comtypes, comtypes.client
from comtypes.automation import IDispatch
from pywinauto import Application

RED = 0xFF
tomCharFormat = 13


def proc_windows(pid, visible_only=True):
    acc = []
    def cb(h, a):
        if win32process.GetWindowThreadProcessId(h)[1] == pid:
            if not visible_only or win32gui.IsWindowVisible(h):
                a.append(h)
    win32gui.EnumWindows(cb, acc)
    return acc


def children(h):
    kids = []
    try:
        win32gui.EnumChildWindows(h, lambda c, a: a.append(c), kids)
    except Exception:
        pass
    return kids


def fix_utf8(s):
    """Cysill's ANSI list box holds UTF-8 bytes; undo the cp1252 decoding."""
    bs = bytearray()
    for ch in s:
        try:
            bs += ch.encode("cp1252")
        except UnicodeEncodeError:
            if ord(ch) < 256:
                bs.append(ord(ch))
            else:
                return s
    try:
        return bs.decode("utf-8")
    except UnicodeDecodeError:
        return s


def wtext(h):
    n = win32gui.SendMessage(h, win32con.WM_GETTEXTLENGTH, 0, 0)
    buf = ctypes.create_unicode_buffer(n + 2)
    ctypes.windll.user32.SendMessageW(h, win32con.WM_GETTEXT, n + 1, buf)
    return buf.value


class Cysill:
    def __init__(self, pid):
        self.pid = pid
        self.app = Application(backend="win32").connect(process=pid)
        self.refresh()

    def refresh(self):
        mains = [h for h in proc_windows(self.pid) if win32gui.GetClassName(h) == "TCysill3Main"]
        self.main = mains[0]
        kids = children(self.main)
        self.rich = [k for k in kids if win32gui.GetClassName(k) == "TRichEdit20"][0]
        self.listbox = [k for k in kids if win32gui.GetClassName(k) == "TListBox"][0]
        self.buttons = {}
        for k in kids:
            if win32gui.GetClassName(k) == "TButton":
                self.buttons[wtext(k).replace("&", "")] = k
        self._doc = None

    def title(self):
        return wtext(self.main)

    def visible_buttons(self):
        return [n for n, h in self.buttons.items() if win32gui.IsWindowVisible(h) and win32gui.IsWindowEnabled(h)]

    def doc(self):
        if self._doc is None:
            oleacc = ctypes.oledll.oleacc
            p = POINTER(IDispatch)()
            iid = IDispatch._iid_
            oleacc.AccessibleObjectFromWindow(self.rich, ctypes.c_long(-16), byref(iid), byref(p))
            self._doc = comtypes.client.dynamic.Dispatch(p)
        return self._doc

    def suggestions(self):
        lb = self.listbox
        n = win32gui.SendMessage(lb, win32con.LB_GETCOUNT, 0, 0)
        out = []
        for i in range(n):
            ln = win32gui.SendMessage(lb, win32con.LB_GETTEXTLEN, i, 0)
            buf = ctypes.create_unicode_buffer(ln + 2)
            ctypes.windll.user32.SendMessageW(lb, win32con.LB_GETTEXT, i, buf)
            out.append(fix_utf8(buf.value))
        return out

    def caret(self):
        s = ctypes.c_ulong(); e = ctypes.c_ulong()
        # EM_GETSEL with NULL pointers returns packed start/end (low/high word, capped at 65535), so use TOM
        sel = self.doc().Selection
        return sel.Start, sel.End

    def red_runs(self, lo, hi):
        d = self.doc()
        end_story = d.Range(0, 0)
        runs = []
        pos = max(0, lo)
        while pos < hi:
            r = d.Range(pos, pos)
            r.Expand(tomCharFormat)
            s, e = r.Start, r.End
            if e <= pos:
                e = pos + 1
            if (r.Font.ForeColor & 0xFFFFFFFF) == RED:
                runs.append((s, e))
            pos = e
        return runs

    def text_range(self, s, e):
        return self.doc().Range(s, e).Text

    def story_len(self):
        r = self.doc().Range(0, 0)
        r.Expand(6)  # tomStory
        return r.End

    def click(self, name):
        h = self.buttons[name]
        win32api.PostMessage(h, win32con.BM_CLICK, 0, 0)

    def menu(self, item_id):
        win32api.PostMessage(self.main, win32con.WM_COMMAND, item_id, 0)

    def dialogs(self):
        out = []
        for h in proc_windows(self.pid):
            c = win32gui.GetClassName(h)
            if c not in ("TCysill3Main", "TApplication"):
                out.append(h)
        return out


def describe(h):
    lines = [f"{h} {win32gui.GetClassName(h)} {wtext(h)!r} {win32gui.GetWindowRect(h)}"]
    for c in children(h):
        lines.append(f"    {c} {win32gui.GetClassName(c)} {wtext(c)!r} vis={win32gui.IsWindowVisible(c)}")
    return "\n".join(lines)
