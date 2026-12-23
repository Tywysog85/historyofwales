"""School trails and quizzes (Ifan, 23 November 2026; built 1 December 2026).

Ready-made walks for pupils through pages already on the site, grouped by age, each ending in a short quiz.
The hub is school-trails.html (/en/school-trails/, /cy/llwybrau-ysgol/) and each trail is school-<id>.html
(/en/school-trails/<id>). The words are in src/school_trails_a.py, _b.py and _c.py (one dict per trail: intro, six
stops that each link to a full page, "look for" tasks, talk questions, an eight-question quiz and a reference key
from src/refs2.py). build.py calls setup(globals()) once, then pages().

To add a trail: add a dict to one of the data files (same fields), keep six stops whose href is a page on the site,
and keep the number of trails in each age group a multiple of 3 so the card grid has no gap. Follow EDITORIAL.md.
"""
import school_trails_a as _A
import school_trails_b as _B
import school_trails_c as _C
import school_trails_d as _D   # the featured KS2 page: Famous People Who Helped Shape Wales (1 Dec 2026)

TRAILS = _A.TRAILS + _B.TRAILS + _C.TRAILS + _D.TRAILS
FEATURED = [t for t in TRAILS if t.get("featured")]   # shown above the age groups on the hub, not counted in their grids
AGES = [("7-11", "Ages 7 to 11", "Oed 7 i 11", "Primary school, progression steps 2 and 3", "Ysgol gynradd, camau cynnydd 2 a 3"),
        ("11-14", "Ages 11 to 14", "Oed 11 i 14", "Secondary school, progression step 4", "Ysgol uwchradd, cam cynnydd 4")]
AGE = {a[0]: a for a in AGES}
ORDER = FEATURED + [t for a in AGES for t in TRAILS if t["age"] == a[0] and not t.get("featured")]   # hub order, and the order of the "next trail" button
ART = {"7-11": "castle", "11-14": "book"}
g = {}


def setup(build_globals):
    g.update(build_globals)
    PX, REF2 = g["PX"], g["REF2"]
    for t in TRAILS:   # the page's picture is the first stop's own; its reading list is the one named in the data
        name = f"school-{t['id']}.html"
        for s in t["stops"]:
            ref = PX.for_page(s["href"])
            if ref:
                PX.PAGE.setdefault(name, ref)
                break
        if t.get("refs") in REF2.PAGES:
            REF2.PAGES.setdefault(f"school-{t['id']}", REF2.PAGES[t["refs"]])
    first = f"school-{ORDER[0]['id']}.html"
    if first in PX.PAGE:
        PX.PAGE.setdefault("school-trails.html", PX.PAGE[first])


def words_en(t):
    """English words a pupil reads on the trail page (the build's five-minute check counts the same parts)."""
    parts = t["introEn"] + [s["en"] for s in t["stops"]] + [p for s in t["stops"] for p in s["textEn"]] + [s["lookEn"] for s in t["stops"]]
    parts += t["talkEn"] + [q[0] for q in t["quiz"]] + [q[4] for q in t["quiz"]]
    return sum(len(p.split()) for p in parts)


def _mins(t):
    return max(5, round(words_en(t) / 220))


def stop_html(k, s, n=6):
    bi, e, card_pic, pic_img = g["bi"], g["e"], g["card_pic"], g["pic_img"]
    pic = card_pic(s["href"])
    img = f'<a class="st-pic" href="{e(s["href"])}" tabindex="-1" aria-hidden="true">{pic_img(pic, small=False, w=480, h=300, sizes="(max-width: 700px) 92vw, 280px")}</a>' if pic else ""
    return (f'<li class="st-stop" id="stop-{k + 1}">{img}<div class="st-body"><p class="eyebrow">{bi(f"Stop {k + 1} of {n}", f"Arhosfan {k + 1} o {n}")}</p>'
            f'<h3>{bi(s["en"], s["cy"])}</h3>{g["paras"](s["textEn"], s["textCy"], "st-text")}'
            f'<p class="st-look"><b>{bi("Look for", "Chwiliwch am")}:</b> {bi(s["lookEn"], s["lookCy"])}</p>'
            f'<p class="no-print"><a class="btn" href="{e(s["href"])}">{bi("Open the full page", "Agor y dudalen lawn")} →</a></p></div></li>')


def quiz_html(t):
    bi = g["bi"]
    n = len(t["quiz"])
    qs = ""
    for k, (qen, qcy, ans, ok, wen, wcy) in enumerate(t["quiz"]):
        btns = "".join(f'<button type="button" class="lw-a" data-ok="{1 if j == ok else 0}">{bi(a, b)}</button>' for j, (a, b) in enumerate(ans))
        # the question (with its number) takes the focus first, then Tab reaches the answers (review list 3, no. 53)
        qid = f'stq-{t["id"]}-{k}'
        # every question shows in the page's HTML, so without JavaScript the quiz reads as a worksheet; the script hides
        # questions 2 onwards when it runs (review list 9, no. 217)
        qs += (f'<div class="lw-q st-q" data-q="{k}" role="group" tabindex="-1" aria-labelledby="{qid}-n {qid}-h"><p class="eyebrow" id="{qid}-n">{bi(f"Question {k + 1} of {n}", f"Cwestiwn {k + 1} o {n}")}</p>'
               f'<h3 id="{qid}-h">{bi(qen, qcy)}</h3><div class="lw-as">{btns}</div><p class="lw-fb" role="status" tabindex="-1"></p><p class="lw-why" hidden>{bi(wen, wcy)}</p>'
               f'<button type="button" class="btn solid lw-next" hidden>{bi("Next question", "Y cwestiwn nesaf")} →</button></div>')
    end = (f'<div class="lw-end" hidden tabindex="-1" role="status"><p class="eyebrow">{bi("Your score", "Eich sgôr")}</p><p class="lw-score"><span class="lw-s">0</span> / {n}</p>'
           f'<p class="lw-rank"></p><p><button type="button" class="btn lw-again">{bi("Try again", "Rhowch gynnig arall")}</button></p></div>')
    return f'<div class="lw-quiz st-quiz" data-trail="{t["id"]}">{qs}{end}</div>'


def trail_page(i, t):
    bi, e, section, hero, page, SITE = g["bi"], g["e"], g["section"], g["hero"], g["page"], g["SITE"]
    a = AGE[t["age"]]
    nxt = ORDER[(i + 1) % len(ORDER)]
    how = (f'<ol class="st-how"><li>{bi("Read each stop below.", "Darllenwch bob arhosfan isod.")}</li>'
           f'<li>{bi("Open its full page and do the “Look for” task.", "Agorwch ei dudalen lawn a gwnewch y dasg “Chwiliwch am”.")}</li>'
           f'<li>{bi("Talk about the questions, then take the quiz at the end.", "Trafodwch y cwestiynau, yna gwnewch y cwis ar y diwedd.")}</li></ol>'
           f'<p class="no-print"><a class="btn solid" href="#quiz">{bi("Go to the quiz", "Mynd i’r cwis")} ↓</a> '
           f'<button type="button" class="btn" data-print="1">{bi("Print this trail", "Argraffu’r llwybr")}</button></p>')
    talk = '<ul class="st-talk">' + "".join(f"<li>{bi(x, y)}</li>" for x, y in zip(t["talkEn"], t["talkCy"])) + "</ul>"
    main = (hero("saints" if t["age"] == "7-11" else "kings",
                 f'<a href="index.html">{SITE}</a> / <a href="school-trails.html">{bi("School Trails", "Llwybrau Ysgol")}</a>', "book",
                 f'School trail · {a[1]} · {len(t["stops"])} stops and a quiz', f'Llwybr ysgol · {a[2]} · {len(t["stops"])} arhosfan a chwis', t["en"], t["cy"], t["sumEn"], t["sumCy"], art=ART[t["age"]])
            + section(g["paras"](t["introEn"], t["introCy"], "story prose") + f'<div class="st-box"><h2>{bi("How to Follow the Trail", "Sut i Ddilyn y Llwybr")}</h2>{how}</div>', top=True)
            + section('<ol class="st-stops">' + "".join(stop_html(k, s, len(t["stops"])) for k, s in enumerate(t["stops"])) + "</ol>", *(("The Six Stops", "Y Chwe Arhosfan") if len(t["stops"]) == 6 else (f"The {len(t['stops'])} Stops", f"Y {len(t['stops'])} Arhosfan")))
            + section(talk, "Talk About It", "Trafodwch")
            + f'<section class="tight lw-quiz-sec" id="quiz"><div class="wrap narrow"><h2 class="sub-h">{bi("The Trail Quiz", "Cwis y Llwybr")}</h2>'
              f'<p class="lw-lede">{bi(f"{len(t['quiz'])} questions on what you read on this trail. Tap an answer to see if you are right.", f"{len(t['quiz'])} cwestiwn ar yr hyn a ddarllenoch ar y llwybr hwn. Tapiwch ateb i weld a ydych chi’n iawn.")}</p>'
              f'<p class="lw-lede-print">{bi("Circle one answer for each question.", "Rhowch gylch am un ateb i bob cwestiwn.")}</p>{quiz_html(t)}</div></section>'
            + section(f'<div class="pager"><a class="btn" href="school-trails.html">← {bi("All school trails", "Pob llwybr ysgol")}</a>'
                      f'<a class="btn solid" href="school-{nxt["id"]}.html">{bi(nxt["en"], nxt["cy"])} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f'{t["en"]}: a school trail', "learningResourceType": ["Trail", "Quiz"],
          "educationalLevel": a[1], "inLanguage": ["en", "cy"], "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by-nc/4.0/"}
    return page(f"school-{t['id']}.html", f'{t["en"]}: Welsh History School Trail and Quiz ({a[1]}) · History of Wales', t["sumEn"], main,
                era="saints" if t["age"] == "7-11" else "kings", ld=ld, active="school-trails.html", track=f"school:{t['id']}", extra=JS,
                cy=(f'{t["cy"]}: llwybr ysgol a chwis hanes Cymru ({a[2]}) · Hanes Cymru', t["sumCy"]))


def card(t):
    bi, e = g["bi"], g["e"]
    pic = g["ban_pic"](g["card_pic"](f"school-{t['id']}.html") or g["card_pic"](t["stops"][0]["href"]))
    a = AGE[t["age"]]
    return (f'<a class="chap" href="school-{t["id"]}.html" data-era="{"saints" if t["age"] == "7-11" else "kings"}">{pic}'
            f'<span class="span">{bi(a[1], a[2])} · {bi(f"{len(t['stops'])} stops and a quiz", f"{len(t['stops'])} arhosfan a chwis")} · {_mins(t)} {bi("min", "mun")}</span>'
            f'<h3>{bi(t["en"], t["cy"])}</h3><p>{bi(t["sumEn"], t["sumCy"])}</p></a>')


def hub_page():
    bi, section, hero, page, SITE = g["bi"], g["section"], g["hero"], g["page"], g["SITE"]
    groups = "".join(section(f'<p class="muted">{bi(a[3], a[4])}</p><div class="chapters">{"".join(card(t) for t in ORDER if t["age"] == a[0] and not t.get("featured"))}</div>', a[1], a[2])
                     for a in AGES)
    how = (f'<div class="st-box"><h2>{bi("How the Trails Work", "Sut Mae’r Llwybrau’n Gweithio")}</h2>'
           f'<p>{bi("Each trail is a walk through pages of this site, in order of time. Pupils read a short piece at each stop, open the full page to do a small task, talk about what they found, and finish with an eight-question quiz that marks itself. Every trail is in English and Cymraeg, works on a phone, a tablet or a computer, and prints as a worksheet.", "Mae pob llwybr yn daith drwy dudalennau’r wefan hon, yn nhrefn amser. Mae disgyblion yn darllen darn byr ym mhob arhosfan, yn agor y dudalen lawn i wneud tasg fach, yn trafod yr hyn a gawsant, ac yn gorffen gyda chwis wyth cwestiwn sy’n marcio’i hun. Mae pob llwybr yn Gymraeg ac yn Saesneg, yn gweithio ar ffôn, llechen neu gyfrifiadur, ac yn argraffu fel taflen waith.")}</p>'
           f'<p><a class="btn" href="teachers.html">{bi("Teacher packs for each age", "Pecynnau athrawon ar gyfer pob oes")} →</a> '
           f'<a class="btn" href="trails.html">{bi("Themed trails for everyone", "Llwybrau thema i bawb")} →</a> '
           f'<a class="btn" href="weekly-quiz.html">{bi("The weekly quiz", "Cwis yr wythnos")} →</a></p></div>')
    main = (hero("saints", f'<a href="index.html">{SITE}</a> / <a href="teachers.html">{bi("For teachers", "I athrawon")}</a>', "book",
                 f"{len(TRAILS)} trails · free for every school", f"{len(TRAILS)} llwybr · am ddim i bob ysgol", "School Trails and Quizzes", "Llwybrau a Chwisiau Ysgol",
                 "Ready-made walks through the history of Wales for pupils, by age and by topic, each ending in a short quiz.",
                 "Teithiau parod drwy hanes Cymru i ddisgyblion, fesul oed a phwnc, a phob un yn gorffen gyda chwis byr.", art="castle")
            + (section(f'<div class="chapters st-feat">{"".join(card(t) for t in FEATURED)}</div>', "Start Here", "Dechrau Yma") if FEATURED else "")
            + groups + section(how))
    return page("school-trails.html", "School Trails and Quizzes: Welsh History for Pupils · History of Wales",
                f"{len(TRAILS)} free Welsh history trails for pupils aged 7 to 14, in English and Welsh, each a walk through pages of the site ending in a quiz that marks itself.",
                main, era="saints", og_type="website", active="school-trails.html",
                cy=("Llwybrau a Chwisiau Ysgol: hanes Cymru i ddisgyblion · Hanes Cymru",
                    f"{len(TRAILS)} llwybr hanes Cymru am ddim i ddisgyblion 7 i 14 oed, yn Gymraeg ac yn Saesneg, pob un yn daith drwy dudalennau’r wefan yn gorffen gyda chwis."))


def teachers_box():
    """The row on teachers.html, trails.html and play.html that points to the school trails."""
    bi = g["bi"]
    return (f'<div class="chapters">{"".join(card(t) for t in [ORDER[0], ORDER[len(ORDER) // 2], ORDER[-1]])}</div>'
            f'<p><a class="btn solid" href="school-trails.html">{bi(f"See all {len(TRAILS)} school trails and quizzes", f"Gweld pob un o’r {len(TRAILS)} llwybr a chwis ysgol")} →</a></p>')


def pages():
    out = {"school-trails.html": hub_page()}
    for i, t in enumerate(ORDER):
        out[f"school-{t['id']}.html"] = trail_page(i, t)
    return out


JS = r"""<script>(function(){
[].forEach.call(document.querySelectorAll(".st-quiz"),function(box){var qs=box.querySelectorAll(".lw-q"),end=box.querySelector(".lw-end"),score=0,n=qs.length;
[].forEach.call(qs,function(x,k){if(k>0)x.hidden=true});
box.onclick=function(ev){var a=ev.target.closest(".lw-a"),q=ev.target.closest(".lw-q");
if(a&&q&&!q.dataset.done){q.dataset.done=1;var ok=a.dataset.ok==="1";if(ok)score++;a.classList.add(ok?"right":"wrong");var good=a;
[].forEach.call(q.querySelectorAll(".lw-a"),function(x){x.disabled=true;if(x.dataset.ok==="1"){x.classList.add("right");good=x}});
var cy=/^cy/.test(document.documentElement.lang),w=function(b){var s=b.querySelector(cy?".l-cy":".l-en");return(s||b).textContent.trim()};
a.setAttribute("aria-label",(cy?"Eich dewis: ":"Your choice: ")+w(a));if(!ok)good.setAttribute("aria-label",(cy?"Yr ateb cywir: ":"The correct answer: ")+w(good));
var fb=q.querySelector(".lw-fb");fb.className="lw-fb "+(ok?"ok":"no");fb.textContent=ok?(cy?"Cywir! Fe ddewisoch chi "+w(a)+".":"Correct! You chose "+w(a)+"."):(cy?"Anghywir. Fe ddewisoch chi "+w(a)+". Yr ateb cywir yw "+w(good)+".":"Incorrect. You chose "+w(a)+". The correct answer is "+w(good)+".");
q.querySelector(".lw-why").hidden=false;q.querySelector(".lw-next").hidden=false;fb.focus();return}
if(ev.target.closest(".lw-next")&&q){q.hidden=true;var nx=q.nextElementSibling;if(nx&&nx.classList.contains("lw-q")){nx.hidden=false;nx.focus()}else{
end.hidden=false;end.querySelector(".lw-s").textContent=score;var r=score===n?["Full marks! You are a true historian of Wales.","Marciau llawn! Rydych chi’n wir hanesydd Cymru."]:score>=n-2?["Excellent work. You followed the trail well.","Gwaith ardderchog. Fe wnaethoch ddilyn y llwybr yn dda."]:score>=n/2?["Good work. Look back at the stops and try again for full marks.","Gwaith da. Edrychwch eto ar yr arosfannau a rhowch gynnig arall am farciau llawn."]:["Walk the trail again, read each stop, and have another go.","Cerddwch y llwybr eto, darllenwch bob arhosfan, a rhowch gynnig arall."];
end.querySelector(".lw-rank").innerHTML='<span class="l-en" lang="en">'+r[0]+'</span><span class="l-cy" lang="cy">'+r[1]+'</span>';end.focus();
try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:"quiz-school-"+box.dataset.trail+"-"+score,title:"School trail quiz score",event:true})}catch(e){}}return}
if(ev.target.closest(".lw-again")){score=0;end.hidden=true;[].forEach.call(qs,function(x,k){x.hidden=k>0;delete x.dataset.done;x.querySelector(".lw-why").hidden=true;x.querySelector(".lw-next").hidden=true;
var f=x.querySelector(".lw-fb");f.textContent="";f.className="lw-fb";
[].forEach.call(x.querySelectorAll(".lw-a"),function(b){b.disabled=false;b.removeAttribute("aria-label");b.classList.remove("right","wrong")})});qs[0].focus()}}})})()</script>
"""

CSS = """
/* school trails (src/schooltrails.py) */
.st-box { background: var(--slate); border: 1px solid var(--edge); border-left: 4px solid var(--c, var(--gold)); border-radius: var(--r); padding: 1.1rem 1.3rem; margin-top: 1.6rem }
.st-box h2 { font-size: 1.25rem; margin: 0 0 .6rem }
.st-how { margin: 0 0 1rem; padding-left: 1.3rem } .st-how li { margin: .25rem 0 }
.st-stops { list-style: none; margin: 0; padding: 0; display: grid; gap: 1.4rem }
.st-stop { display: grid; grid-template-columns: 280px 1fr; gap: 1.3rem; align-items: start; border: 1px solid var(--edge); border-left: 4px solid var(--c, var(--gold)); border-radius: var(--r); padding: 1.1rem; background: var(--slate) }
.st-pic img { width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; border-radius: 10px; display: block }
.st-stop h3 { font-family: var(--f-display); font-weight: 400; font-size: clamp(1.3rem, 2.6vw, 1.7rem); line-height: 1.2; margin: .2rem 0 .7rem }
.st-text p { margin: 0 0 .8rem }
.st-look { background: rgba(212, 175, 55, .12); border-radius: 10px; padding: .6rem .8rem; margin: .4rem 0 .9rem }
.st-talk li { margin: .4rem 0 }
.chapters.st-feat { grid-template-columns: 1fr !important; max-width: 420px; background: transparent !important }
@media (max-width: 760px) { .st-stop { grid-template-columns: 1fr; padding: .9rem } }
.lw-fb { margin: .7rem 0 0; font-weight: 700 } .lw-fb:empty { display: none } .lw-fb.ok::before { content: "✓ " } .lw-fb.no::before { content: "✗ " }
.lw-fb:focus, .lw-end:focus, .st-quiz .lw-q:focus { outline: 2px solid var(--gold); outline-offset: 4px }
.lw-lede-print { display: none }
@media print { .st-quiz .lw-q[hidden] { display: block !important } .st-quiz .lw-why, .st-quiz .lw-end, .st-quiz .lw-next, .st-quiz .lw-fb { display: none !important }
  .lw-quiz-sec .lw-lede { display: none } .lw-quiz-sec .lw-lede-print { display: block; font-weight: 700 }
  .st-quiz .lw-q { break-inside: avoid; margin-bottom: 1rem } .st-quiz .lw-as { display: block }
  .st-quiz .lw-a { display: block; width: 100%; text-align: left; background: none !important; color: #000 !important; border: 1px solid #999 !important; border-radius: 6px; padding: .45rem .7rem .45rem 2.2rem; margin: .45rem 0; min-height: 2.2rem; position: relative }
  .st-quiz .lw-a::before { content: ""; position: absolute; left: .6rem; top: 50%; width: 1rem; height: 1rem; margin-top: -.5rem; border: 1.5px solid #000; border-radius: 50% }
  .st-stop { break-inside: avoid; grid-template-columns: 1fr } .st-pic { display: none } }
"""
