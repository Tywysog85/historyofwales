"""Draws the picture at the top of the weekly email: src/static/email/head.jpg (1200 x 600, shown at 600 x 300).

Tryfan (src/static/gallery/land-tryfan.webp) on the right, night blue on the left with the email's name in Gloock, the
Welsh name under it in Figtree, and the red dragon (src/static/dragon-red.webp) beside the address, like the share pictures.
Run it again only if the wording or look should change:
    python3 tools/email_header.py
The file is committed, so the email never depends on Pillow being installed.
"""
import os

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "tools", "fonts")
OUT = os.path.join(ROOT, "src", "static", "email", "head.jpg")
INK, GOLD, RED, MUTED, NIGHT = (243, 239, 230), (232, 198, 90), (226, 69, 61), (176, 182, 196), (11, 15, 23)


def main():
    """A masthead like the site's share pictures: Tryfan in the evening light on the right, night blue on the left with
    the email's name, and the red dragon by the address."""
    W, H = 1200, 600
    im = Image.new("RGB", (W, H), NIGHT)
    photo = Image.open(os.path.join(ROOT, "src", "static", "gallery", "land-tryfan.webp")).convert("RGB")
    k = H / photo.height * 1.08
    photo = photo.resize((round(photo.width * k), round(photo.height * k)), Image.LANCZOS)
    pw = min(photo.width, 860)
    photo = photo.crop((photo.width - pw - 40, 0, photo.width - 40, H))
    photo = ImageEnhance.Color(photo).enhance(1.12)
    im.paste(photo, (W - pw, 0))
    fade = Image.new("L", (W, H), 0)                     # night blue over the left of the photo, fading out to the right
    fd = ImageDraw.Draw(fade)
    for x in range(W):
        t = (x - (W - pw) - 60) / 480
        fd.line([(x, 0), (x, H)], fill=255 if t <= 0 else int(255 * max(0.0, 1 - t) ** 1.5))
    bottom = Image.new("L", (W, H), 0)                  # and along the foot, under the dragon and address
    bd = ImageDraw.Draw(bottom)
    for y in range(H - 200, H):
        bd.line([(0, y), (W, y)], fill=int(215 * ((y - (H - 200)) / 200) ** 1.4))
    im.paste(Image.new("RGB", (W, H), NIGHT), (0, 0), ImageChops.lighter(fade, bottom))
    d = ImageDraw.Draw(im)
    bold = ImageFont.truetype(os.path.join(FONTS, "Figtree.ttf"), 26)
    try:
        bold.set_variation_by_axes([700])
    except Exception:
        pass
    big = ImageFont.truetype(os.path.join(FONTS, "Gloock-Regular.ttf"), 104)
    sub = ImageFont.truetype(os.path.join(FONTS, "Figtree.ttf"), 36)
    url = ImageFont.truetype(os.path.join(FONTS, "Figtree.ttf"), 28)
    x = 64
    d.rectangle((x, 64, x + 64, 71), fill=GOLD)
    d.text((x, 92), "HANES CYMRU  ·  HISTORY OF WALES", font=bold, fill=GOLD)
    d.text((x, 140), "This week in", font=big, fill=INK)
    w1 = d.textlength("Welsh ", font=big)
    d.text((x, 248), "Welsh ", font=big, fill=RED)
    d.text((x + w1, 248), "history", font=big, fill=INK)
    d.text((x + 3, 378), "Yr wythnos hon yn hanes Cymru", font=sub, fill=(214, 218, 228))
    dragon = Image.open(os.path.join(ROOT, "src", "static", "dragon-red.webp")).convert("RGBA")
    dragon.thumbnail((150, 60))
    im.paste(dragon, (x - 6, 498), dragon)
    d.text((x + dragon.width + 10, 512), "historyofwales.cymru", font=url, fill=(214, 218, 228))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    im.save(OUT, "JPEG", quality=84, optimize=True, progressive=True)
    print("Wrote", OUT, os.path.getsize(OUT) // 1024, "KB")


if __name__ == "__main__":
    main()
