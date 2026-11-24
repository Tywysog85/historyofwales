"""Ifan's own 3D reconstructions (castles, abbeys, monuments), made by him and put on the site from his folder
(Ifan, 23 November 2026: "yes I would like it and others I make added"). SKILLS.md, "Ifan's 3D reconstructions".

Each one lives in src/static/recon/<id>/ (written by tools/add_recon.py from his outputs folder) and is shown:
- on its place page, in a box "In 3D" (place_block), which loads the viewer only when the reader taps the button,
  because the model is 20 MB or more;
- as a card on courts.html, under Map, with the other places in 3D (cards);
- on a page of its own, court-<id>.html = /en/3d/<id> and /cy/3d/<id>, with the site's header, footer and Welsh twin
  (build.py recon_page). The bare viewer at /recon/<id>/ is noindex, so search engines show the site pages instead.
To add one: run tools/add_recon.py, then add its line below. Text in "I" (EDITORIAL.md): it is Ifan's own work.
"""
import os

RECONS = [
    dict(id="harlech", place="harlech", era="medieval", mb=24,
         title=("Harlech Castle in about 1325", "Castell Harlech tua 1325"),
         card=("Walk round Harlech high on its rock, above the sea, as it stood in about 1325.",
               "Crwydrwch o amgylch Harlech yn uchel ar ei graig uwchben y môr, fel yr oedd tua 1325."),
         about=[
             ("I made this 3D reconstruction of Harlech myself. It shows the castle in about 1325, with the great gatehouse, "
              "the inner ward and its hall, the outer wall round Castle Rock, the steps down to the Water Gate on the shore, "
              "and the eastern bridge works of 1323 and 1324.",
              "Gwnes i’r ailgread 3D hwn o Harlech fy hun. Mae’n dangos y castell tua 1325, gyda’r porthdy mawr, "
              "y ward fewnol a’i neuadd, y mur allanol o amgylch Craig y Castell, y grisiau i lawr at Borth y Dŵr ar y lan, "
              "a gwaith y bont ddwyreiniol yn 1323 a 1324."),
             ("The towers, ranges, gateways and bridge piers stand where Cadw’s phased ground plan puts them, and the shape "
              "follows Cadw’s picture of Harlech in about 1325. I checked the stonework against photographs and films of the "
              "castle today. The roofs, the upper rooms, the wall heads, the timber bridge and the shore of the time are my "
              "reconstruction; the boat, the landing stage and the houses of the town show how the place may have been used.",
              "Mae’r tyrau, y rhesi adeiladau, y pyrth a philerau’r bont yn sefyll lle mae cynllun llawr fesul cyfnod Cadw "
              "yn eu rhoi, ac mae’r siâp yn dilyn llun Cadw o Harlech tua 1325. Gwiriais y gwaith cerrig yn erbyn ffotograffau "
              "a ffilmiau o’r castell heddiw. Fy ailgread i yw’r toeau, yr ystafelloedd uchaf, pennau’r muriau, y bont bren a "
              "glan y môr bryd hynny; mae’r cwch, y lanfa a thai’r dref yn dangos sut y gallai’r lle fod wedi’i ddefnyddio."),
         ],
         srcs=[("Cadw, Castell Harlech", "https://cadw.gov.wales/visit/places-to-visit/castell-harlech"),
               ("Cadw, Castles and Town Walls of King Edward in Gwynedd: Management Plan (reconstruction p. 67, phased plan p. 184)",
                "https://cadw.gov.wales/sites/default/files/2019-05/Castles%20and%20Town%20Walls%20of%20King%20Edward%20-%20MP%20-%20ENG.pdf"),
               ("Cadw, listed building record 25500", "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=25500&lang=en"),
               ("Jeremy Ashbee, ‘The Great Gatehouse at Harlech Castle’, Archaeologia Cambrensis 170",
                "https://archaeologydataservice.ac.uk/archiveDS/archiveDownload?t=arch-3493-1%2Fdissemination%2F169-170%2F08-Arch_Camb_170_Ashbee_193-229.pdf")]),
]
BY_PLACE = {r["place"]: r for r in RECONS}
BY_ID = {r["id"]: r for r in RECONS}
_STATIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "recon")


def _v(rid):
    """A number that changes when the viewer does, so browsers fetch the new one."""
    p = os.path.join(_STATIC, rid, "index.html")
    if not os.path.exists(p):
        return "0"
    import hashlib
    with open(p, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:10]


def ready():
    return [r for r in RECONS if os.path.exists(os.path.join(_STATIC, r["id"], "index.html"))]


def place_block(pid, bi, e):
    """The "In 3D" box for a place page ('' when the place has none)."""
    r = BY_PLACE.get(pid)
    if not r or r not in ready():
        return ""
    rid, url = r["id"], f'/recon/{r["id"]}/index.html?v={_v(r["id"])}'
    about = "".join(f"<p>{bi(a, b)}</p>" for a, b in r["about"])
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)} ↗</a></li>' for t, u in r["srcs"])
    return (f'<div class="rc-box" id="in-3d"><h2 class="sub-h">{bi(r["title"][0] + ", in 3D", r["title"][1] + ", mewn 3D")}</h2>'
            f'<div class="rc-stage" data-src="{e(url)}"><img src="recon/{rid}/poster.webp" alt="{e(r["title"][0])}, my 3D reconstruction" width="1200" height="800" loading="lazy" decoding="async">'
            f'<div class="rc-go"><button type="button" class="btn solid">{bi("Explore in 3D", "Crwydro mewn 3D")} →</button>'
            f'<a class="btn" href="{e(url)}#go" target="_blank" rel="noopener">{bi("Open full screen", "Agor ar y sgrin gyfan")} ↗</a>'
            f'<small>{bi(f"About {r["mb"]} MB to load: best on Wi-Fi.", f"Tua {r["mb"]} MB i’w lwytho: gorau ar Wi-Fi.")}</small></div></div>'
            f'<p class="muted rc-credit">{bi("My own 3D reconstruction, made for this site. The labels inside the 3D are in English.", "Fy ailgread 3D fy hun, a wnaed ar gyfer y wefan hon. Mae’r labeli yn y 3D yn Saesneg.")}</p>'
            f'{about}<p>{bi("What I built it from:", "O beth y’i hadeiladais:")}</p><ul class="rc-srcs">{srcs}</ul></div>')


def cards(bi, e):
    """Cards for courts.html, one per reconstruction, linking to its own page court-<id>.html (/en/3d/<id>)."""
    out = ""
    for r in ready():
        out += (f'<a class="p-card rv p-llys" href="court-{r["id"]}.html" data-era="{r["era"]}"><span class="p-pic">'
                f'<img src="recon/{r["id"]}/poster.webp" alt="" loading="lazy" decoding="async"></span>'
                f'<span class="p-ico" aria-hidden="true">3D</span><span class="tag">{bi("My reconstruction", "Fy ailgread")}</span>'
                f'<div class="p-txt"><h3>{bi(*r["title"])}</h3><p>{bi(*r["card"])}</p></div></a>')
    return out


JS = """<script>document.querySelectorAll('.rc-stage').forEach(function(s){var b=s.querySelector('button');b&&b.addEventListener('click',function(){
var f=document.createElement('iframe');f.src=s.dataset.src;f.title=s.querySelector('img').alt;f.allow='fullscreen';f.setAttribute('allowfullscreen','');
s.innerHTML='';s.appendChild(f);s.classList.add('on');f.focus();});});</script>"""

CSS = """
.rc-box { margin: 2.2rem 0 }
.rc-stage { position: relative; aspect-ratio: 16 / 9; border-radius: 10px; overflow: hidden; background: #1a211c }
.rc-stage img { width: 100%; height: 100%; object-fit: cover; display: block }
.rc-go { position: absolute; inset: auto 0 0; display: flex; flex-wrap: wrap; gap: .6rem; align-items: center; padding: 1rem; background: linear-gradient(0deg, #101918e6, transparent) }
.rc-go small { color: #f1eadb; width: 100% }
.rc-stage.on { aspect-ratio: auto; height: min(82vh, 760px) }
.rc-stage iframe { width: 100%; height: 100%; border: 0; display: block }
@media (max-width: 700px) { .rc-stage.on { height: 80vh } .rc-stage { aspect-ratio: 4 / 3 } }
.rc-credit { margin: .6rem 0 1rem }
.rc-srcs { display: grid; gap: .4rem; padding-left: 1.2rem; font-size: .95rem }
"""
