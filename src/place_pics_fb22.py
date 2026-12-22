"""Pictures in the text for Nant-y-moch, a page shared on Facebook (22 Dec 2026, the Vale of Rheidol Railway opened
on 22 December 1902). Each "!! <gallery id>" (src/gallery_photos.py) goes straight after the paragraph about its
subject, found by a phrase from that paragraph in English and in Cymraeg (Ifan, 15 Dec 2026).
"""
PICS = {  # place id -> [(gallery id, phrase in the English paragraph, phrase in the Cymraeg paragraph), ...]
    "nant-y-moch": [
        ("nym-pumlumon", "Pumlumon is the highest mountain of mid Wales", "Pumlumon yw mynydd uchaf y canolbarth"),
        ("nym-hyddgen", "There is a large car park by the dam, with the Hyddgen memorial beside it.",
         "Mae maes parcio mawr wrth yr argae, a chofeb Hyddgen wrth ei ochr."),
    ],
}


def place(long):
    for pid, pics in PICS.items():
        if pid not in long:
            raise SystemExit(f"src/place_pics_fb22.py: '{pid}' has no write-up")
        x = long[pid]
        en, cy = list(x["en"]), list(x["cy"])
        for key, pe, pc in pics:
            for lang, at in ((en, pe), (cy, pc)):
                i = next((i for i, a in enumerate(lang) if at in a and not a.startswith(("!! ", "## "))), None)
                if i is None:
                    raise SystemExit(f"src/place_pics_fb22.py: '{pid}': no paragraph holds '{at}' for picture {key}")
                lang.insert(i + 1, "!! " + key)
        long[pid] = dict(x, en=en, cy=cy)
