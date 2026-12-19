"""Pictures in the text for Llansteffan Castle, a page shared on Facebook (19 Dec 2026).
Each "!! <gallery id>" (src/gallery_photos.py) goes straight after the paragraph about its subject, found by a phrase
from that paragraph in English and in Cymraeg (Ifan, 15 Dec 2026: pictures sit beside the paragraph about them).
"""
PICS = {  # place id -> [(gallery id, phrase in the English paragraph, phrase in the Cymraeg paragraph), ...]
    "llansteffan-castle": [
        ("llst-estuary", "The view from the top explains why.", "Mae’r olygfa o’r copa yn esbonio pam."),
        ("llst-inner-gate", "The Round Tower and the Inner Gate on the upper ward", "Codwyd y Tŵr Crwn a’r Porth Mewnol"),
        ("llst-gatehouse", "The gatehouse is three storeys high.", "Mae’r porthdy yn dri llawr o uchder."),
    ],
}


def place(long):
    for pid, pics in PICS.items():
        if pid not in long:
            raise SystemExit(f"src/place_pics_fb19.py: '{pid}' has no write-up")
        x = long[pid]
        en, cy = list(x["en"]), list(x["cy"])
        for key, pe, pc in pics:
            for lang, at in ((en, pe), (cy, pc)):
                i = next((i for i, a in enumerate(lang) if at in a and not a.startswith(("!! ", "## "))), None)
                if i is None:
                    raise SystemExit(f"src/place_pics_fb19.py: '{pid}': no paragraph holds '{at}' for picture {key}")
                lang.insert(i + 1, "!! " + key)
        long[pid] = dict(x, en=en, cy=cy)
