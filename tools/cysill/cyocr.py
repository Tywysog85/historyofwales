import asyncio, ctypes
import win32gui, win32ui
from PIL import Image
from winrt.windows.media.ocr import OcrEngine
from winrt.windows.globalization import Language
from winrt.windows.graphics.imaging import SoftwareBitmap, BitmapPixelFormat, BitmapAlphaMode
from winrt.windows.storage.streams import DataWriter

_engine = OcrEngine.try_create_from_language(Language("en-GB"))


def capture(h):
    l, t, r, b = win32gui.GetWindowRect(h)
    w, hh = r - l, b - t
    hdc = win32gui.GetWindowDC(h)
    mfc = win32ui.CreateDCFromHandle(hdc)
    sdc = mfc.CreateCompatibleDC()
    bmp = win32ui.CreateBitmap()
    bmp.CreateCompatibleBitmap(mfc, w, hh)
    sdc.SelectObject(bmp)
    ctypes.windll.user32.PrintWindow(h, sdc.GetSafeHdc(), 0)
    info = bmp.GetInfo()
    img = Image.frombuffer("RGB", (info["bmWidth"], info["bmHeight"]), bmp.GetBitmapBits(True), "raw", "BGRX", 0, 1)
    sdc.DeleteDC(); mfc.DeleteDC(); win32gui.ReleaseDC(h, hdc)
    win32gui.DeleteObject(bmp.GetHandle())
    return img


def balloon_image(h):
    """Capture the balloon, blank out everything outside its window region (where the
    screen behind shows through), and crop to the region's box shrunk by a few px."""
    img = capture(h).convert("RGB")
    return crop_balloon(img)
    g = ctypes.windll.gdi32
    rgn = g.CreateRectRgn(0, 0, 0, 0)
    try:
        if ctypes.windll.user32.GetWindowRgn(h, rgn) in (0, 1):
            return crop_balloon(img)
        class RECT(ctypes.Structure):
            _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]
        rc = RECT()
        g.GetRgnBox(rgn, ctypes.byref(rc))
        from PIL import ImageFilter
        w, hh = img.size
        mask = Image.new("L", (w, hh), 0)
        mp = mask.load()
        pt = g.PtInRegion
        for y in range(hh):
            for x in range(w):
                if pt(rgn, x, y):
                    mp[x, y] = 255
        mask = mask.filter(ImageFilter.MinFilter(9))  # stay ~4px inside the border
        bg = Image.new("RGB", (w, hh), (255, 255, 225))
        out = Image.composite(img, bg, mask)
        return out.crop((rc.l, rc.t, rc.r, rc.b))
    finally:
        g.DeleteObject(rgn)


def crop_balloon(img):
    # keep only the balloon body: rows/cols whose colour is the pale-yellow balloon fill
    img = img.convert("RGB")
    px = img.load()
    w, h = img.size
    def is_fill(c):
        r, g, b = c
        return min(c) >= 185 and max(c) >= 240 and c != (255, 255, 255) and max(c) - min(c) >= 8
    counts = [sum(1 for x in range(0, w, 2) if is_fill(px[x, y])) for y in range(h)]
    mx = max(counts)
    if mx == 0:
        return img
    rows = [y for y in range(h) if counts[y] >= 0.6 * mx]
    y0, y1 = rows[0], rows[-1]
    # column extent: union over a few body rows
    xs = []
    for y in rows[:: max(1, len(rows) // 8)]:
        cs = [x for x in range(w) if is_fill(px[x, y])]
        if cs:
            xs.append((cs[0], cs[-1]))
    x0 = min(a for a, b in xs); x1 = max(b for a, b in xs)
    return img.crop((x0 + 2, y0 + 2, x1 - 1, y1 - 1))


async def _ocr(img):
    img = img.convert("RGBA")
    data = img.tobytes("raw", "BGRA")
    dw = DataWriter()
    dw.write_bytes(data)
    buf = dw.detach_buffer()
    sb = SoftwareBitmap.create_copy_from_buffer(buf, BitmapPixelFormat.BGRA8, img.width, img.height, BitmapAlphaMode.PREMULTIPLIED)
    res = await _engine.recognize_async(sb)
    return [ln.text for ln in res.lines]


def ocr(img, scale=2):
    if scale != 1:
        img = img.resize((img.width * scale, img.height * scale), Image.LANCZOS)
    return asyncio.run(_ocr(img))
