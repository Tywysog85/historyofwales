"""In-text Geograph photos for grown town and village pages (every-town job, Dec 2026).

Each night's file src/townfigs_<batch>.py holds FIGS = {key: fig(...)} and is picked up here; a town's woven story places
one with a "!! key" line. Photos are kept on the site as src/static/photos/<town>-geograph-<id>.webp (640 px wide),
each credited in its own caption (CC BY-SA 2.0, Geograph). Loaded by src/town_long.py.
"""
import glob
import os

LONG, CITES, FIGS = {}, {}, {}
_SA2 = "https://creativecommons.org/licenses/by-sa/2.0"


def fig(town, gid, by, w, h, en, cy):
    """A Geograph photo kept on the site, with its caption and credit in both languages."""
    return (f'<figure class="photo in-text"><img src="photos/{town}-geograph-{gid}.webp" width="{w}" height="{h}" '
            f'style="width:100%;max-width:min(100%,{w}px);height:auto;display:block;margin:0 auto" alt="{en}" data-alt-cy="{cy}" loading="lazy" decoding="async"><figcaption>'
            f'<span class="l-en" lang="en">{en}</span><span class="l-cy" lang="cy">{cy}</span> · '
            f'<span class="l-en" lang="en">Picture</span><span class="l-cy" lang="cy">Llun</span>: {by}, '
            f'<a href="{_SA2}" target="_blank" rel="noopener license">CC BY-SA 2.0</a>, '
            f'<a href="https://www.geograph.org.uk/photo/{gid}" target="_blank" rel="noopener">Geograph</a></figcaption></figure>')


for _p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "townfigs_*.py"))):
    _m = __import__(os.path.basename(_p)[:-3])
    for _k, _v in _m.FIGS.items():
        assert _k not in FIGS, f"{_p}: picture key {_k} used twice"
        FIGS[_k] = _v
