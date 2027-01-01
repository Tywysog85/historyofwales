"""The language is "Cymraeg", the people are "the Cymry", on every English page (Ifan, 24 Nov 2026:
"the Welsh language should always be called Cymraeg ... make sure it applies to new pages too"; then "Yeah do that version":
"the Welsh" meaning the people becomes "the Cymry").

Run by build.py on each English page after the split, before Title Case (src/titlecase.py), so new pages follow the rule
without anyone remembering it. Only the LANGUAGE and the PEOPLE as a noun change:
  the Welsh language → Cymraeg · Learn Welsh → Learn Cymraeg · in Welsh → in Cymraeg · Welsh-speaking → Cymraeg-speaking
  Welsh word / spelling / translation / name for … → Cymraeg word … · the Welsh rose → the Cymry rose · a Welshman → a Cymro
"Welsh" as a describing word stays: Welsh history, Welsh castles, Welsh princes, Welsh names, the Welsh Government.
Left alone, like Title Case: Welsh text (lang="cy") and all of cy/; anything inside <i>, <em>, <cite>, <q>, <blockquote>,
<code>; words inside quote marks (‘…’, “…”); source titles and authors (cite-t, cite-by, ref-w, ref-d); class="keep-case";
the old books' own words in the Library; organisation names with a capital (Welsh Language Society, Welsh Language Act).
The rules only fire where the words around "Welsh" make the meaning sure; anything doubtful is left as written.
"""
import re

TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)([^>]*)>|<!--.*?-->", re.S)
SKIP_TAGS = {"i", "em", "cite", "q", "code", "script", "style", "blockquote", "svg", "textarea", "head", "title", "pre"}
SKIP_CLS = re.compile(r'class="[^"]*\b(cite-t|cite-by|ref-w|ref-d|keep-case|lib-text|verse)\b')
VOID = {"br", "img", "wbr", "input", "meta", "link", "hr", "source", "area", "col", "embed", "param", "track"}
BLOCK_END = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "div", "td", "th", "figcaption", "dd", "dt", "summary", "section"}

P = r"(?=\s*[.,;:!?)’”]|\s*$|\s+[—–]|\s*\()"          # punctuation or the end of the text next
OTHER_LANGS = r"(?:English|Latin|Breton|Cornish|Irish|French|Greek|Hebrew|Gaelic|Manx|German|Spanish)"
LANG_NEXT = (r"(?=\s*[.,;:!?)’”]|\s*$|\s+[—–]|\s*\(| (?:as|with|by|only|too|is|was|it|means|meaning|called|known|first|alone|instead|until|"
             r"before|after|since|for|then|but|so|on|at|when|while|because|if|today|still|again|also|here|there|now|every|each|daily|"
             r"fluently|well|properly|throughout|all|until|nor|in|and (?:one|a|an|it|its|is|was|then|so|also|has|had|now)|or (?:in )?" + OTHER_LANGS + r"|and (?:in )?" + OTHER_LANGS + r"(?=\s*[.,;:!?)’”]|\s*$| (?:and|as|with|by|on|in|side|alike|both|too|is|are|was|were|from|for|at|to|only|together)\b))\b)")
VERBS = (r"learn|learns|learned|learnt|learning|speak|speaks|spoke|spoken|speaking|teach|teaches|taught|teaching|know|knew|knows|knowing|"
         r"understand|understands|understood|write|wrote|writes|writing|written|read|reads|preach|preached|preaching|preaches|"
         r"sing|sang|sung|singing|printed|translated|use|used|using|uses|banned|ban|forbade|forbidden|treated|love|loved|loves|study|studied|"
         r"studying|studies|master|mastered|save|saved|saving|revive|revived|reviving|hear|heard|hearing|keep|kept|keeping|talk|talked|talking|"
         r"pray|prayed|praying|publish|published|publishing|teach|spell|spelt|spelled")
OWN = r"(?:no|little|good|fluent|some|any|much|perfect|only|plain|simple|everyday|modern|literary|written|spoken|their own|his own|her own|its own|their|his|her|its|our|my|your|beautiful|rich|pure|clear|excellent|fine)"
LANG_NOUNS = (r"words?|word-|phrases?|spellings?|grammars?|dictionary|dictionaries|vocabulary|orthography|pronunciation|alphabet|sounds?|vowels?|"
              r"consonants?|verbs?|nouns?|adjectives?|mutations?|sentences?|idioms?|dialects?|translations?|versions?|forms? of|lessons?|classes|"
              r"learners?|lexicon|glosses|gloss|tongue|speech|original|wording|equivalent|terms? for|text|title|lyrics|edition|subtitles|letters? of the alphabet")
PEOPLE_NEXT = (r"(?=\s*[.,;:!?)’”]|\s*$|\s+[—–]| (?:were|had|have|would|could|should|might|must|did|do|rose|rise|fought|fight|won|win|lost|took|take|came|come|called|call|"
               r"kept|keep|made|make|gave|give|held|hold|still|never|always|also|then|now|themselves|who|whom|whose|attacked|marched|burned|"
               r"burnt|captured|destroyed|defeated|beat|routed|drove|stormed|besieged|killed|slew|retook|recovered|seized|chose|crowned|refused|"
               r"rebelled|resisted|swore|agreed|knew|believed|remembered|celebrated|sang|built|named|gathered|fled|retreated|returned|went|joined|"
               r"lived|settled|sailed|reached|wrote|learnt|learned|loved|honoured|regarded|saw|say|said|tell|told|all|alone|too|again|soon|got|began|"
               r"continued|struck|broke|poured|crossed|charged|ever|are|feared|followed|looked|owed|paid|preferred|prized|raided|rallied|"
               r"remained|stood|thought|tried|turned|used|waited|wanted|were|won|later|back|out|off|away|home|down|up|forward|"
               r"often|usually|once|together|both|"
               r"(?!red\b|learned\b|united\b|wooded\b|printed\b|translated\b|illustrated\b|unified\b|celebrated\b|wounded\b|armed\b|mounted\b|landed\b|crowned\b|revised\b|seabed\b|riverbed\b|bed\b)[a-z]+ed|of|in|at|under|against|as|from|to|for|with|on|by|into|across|"
               r"after|before|around|over|behind|during|beyond|abroad|overseas|everywhere|across|and (?:the )?(?:English|Normans|Saxons|Scots|Irish|"
               r"Bretons|French|Flemings|Danes|Vikings|Cornish|Romans|Mercians|Picts)(?=\s*[.,;:!?)’”]|\s*$| (?:were|had|have|fought|met|made|both|"
               r"alike|together|who|on|in|at|of|for|to|against|from|starved|agreed|signed|held|joined|lived|stood|alike)\b))\b)")
SUBJ_PREV = r"(?:(?<=^)|(?<=[.!?:;—–] )|(?<=\bthat )|(?<=\bhow )|(?<=\bwhere )|(?<=\bwhen )|(?<=\bbecause )|(?<=\bbut )|(?<=\bwhile )|(?<=\buntil )|(?<=\bwhy )|(?<=\bif )|(?<=\bso )|(?<=\bsaid )|(?<=\bsays )|(?<=, ))"
SUBJ_NEXT = (r"(?= (?:is|was|has|would|will|survived|survives|became|becomes|remained|remains|lives|lived|still|dies|died|grew|spread|kept|keeps|"
             r"stayed|stays|borrowed|could|must|should|can|cannot|does|did|needs|needed|belongs|belonged|comes|came down|took|takes)\b)")

RULES = [   # (name, pattern, replacement); order matters
    ("menu", re.compile(r"^(?:The )?Welsh language$"), "The Cymraeg Language"),
    ("label", re.compile(r"^Welsh$"), "Cymraeg"),
    ("(Welsh ‘", re.compile(r"(?<=\()((?:Old |Middle )?)Welsh(?=\s*$)"), r"\1Cymraeg"),
    ("the Welsh language", re.compile(r"\b[Tt]he Welsh language\b(?!-)(?! (?:brief|movement|scheme|standards|commissioner|board|act|policy|portfolio|strategy|society|campaign|press)\b)"), "Cymraeg"),
    ("Welsh language", re.compile(r"\b(of|for|in|and|our|its|their|his|her|my|your|own|to|with|on|about|into|everyday|living|celebrate|strengthen|promote|promoting|protect|save|use|healthy|modern|spoken|written|literary|beautiful|ancient|old) Welsh language\b(?!-)(?! [a-z]+ing\b)"), r"\1 Cymraeg"),
    # "Cymraeg-language", "Cymraeg-medium" are not English (outside review, 25 Nov 2026): Cymraeg is a noun, so it stands
    # before the noun on its own ("a Cymraeg poet", "Cymraeg television") or the phrase says "in Cymraeg".
    ("Welsh-language", re.compile(r"\b[Ww]elsh[- ]language(?= [a-z])"), "Cymraeg"),
    ("Welsh-language (end)", re.compile(r"\b[Ww]elsh-language\b"), "in Cymraeg"),
    ("Welsh-speaking", re.compile(r"\b(non-)?Welsh([- ])(speaking|speakers?)\b"), lambda m: (m.group(1) or "") + "Cymraeg" + (m.group(2) if m.group(3) == "speaking" else " ") + m.group(3)),
    ("Welsh-medium education", re.compile(r"\b(?:([Aa]) )?Welsh-medium (education|teaching|learning|instruction)\b"), lambda m: (m.group(1) + "n " if m.group(1) else "") + m.group(2) + " in Cymraeg"),
    ("Welsh-medium", re.compile(r"\b([Ww])elsh-medium\b"), "Cymraeg"),
    ("Learn Welsh", re.compile(r"\bLearn Welsh\b"), "Learn Cymraeg"),
    ("Welsh-English", re.compile(r"\bWelsh-English(?= (?:dictionary|dictionaries|glossary|word|words|vocabulary|translation))"), "Cymraeg-English"),
    ("Welsh–Latin", re.compile(r"\bWelsh(?=[–-](?:Latin|Breton|Cornish|Irish|French|Greek|Hebrew)\b)"), "Cymraeg"),
    ("Latin–Welsh", re.compile(r"\b(Latin|Breton|Cornish|Irish|French|Greek|Hebrew|English)([–-])Welsh\b(?=(?:[–-]\w+)? (?:dictionary|dictionaries|glossary|vocabulary|word|words|translation)\b)"), r"\1\2Cymraeg"),
    ("English-Welsh", re.compile(r"\bEnglish-Welsh(?= (?:dictionary|dictionaries|glossary|word|words|vocabulary|translation))"), "English-Cymraeg"),
    ("verb + Welsh", re.compile(r"\b(" + VERBS + r")((?: " + OWN + r")?) Welsh(?=" + LANG_NEXT[3:-1] + r"| (?:and|to|in|under|with|at|from|of|for|but|until|or|instead|better|again|every)\b)"), r"\1\2 Cymraeg"),
    ("verb + Welsh (cap)", re.compile(r"\b(Learning|Speaking|Teaching|Reading|Writing|Singing|Preaching) Welsh" + LANG_NEXT), r"\1 Cymraeg"),
    ("Learning Welsh", re.compile(r"\b([Ll]earning|[Ss]peaking|[Tt]eaching|[Rr]eading|[Ww]riting) Welsh(?= (?:is|was|at|in|from|with|as|today|online|now|took|became|helped|gave)\b)"), r"\1 Cymraeg"),
    ("in Welsh", re.compile(r"\b([Ii]n|[Ii]nto|from|of|than|like|to|about|for|through|against|Cymraeg or) Welsh" + LANG_NEXT), r"\1 Cymraeg"),
    ("in English and Welsh", re.compile(r"\b([Ii]n|[Ii]nto|from|of|both) (" + OTHER_LANGS + r") (and|or) Welsh" + P), r"\1 \2 \3 Cymraeg"),
    ("in the Welsh", re.compile(r"(?<!come )(?<!taken )(?<!took )(?<!won )(?<!seized )(?<!captured )(?<!wrested )\b([Ii]n|[Ii]nto|from) the (printed |original |old |medieval |Middle |Old )?Welsh" + P), lambda m: m.group(1) + " " + ("the " + m.group(2) if m.group(2) else "") + "Cymraeg"),
    ("the Welsh = the text", re.compile(r"\b([Tt]he) (printed )?Welsh(?= (?:is the|beside|of this|of these|of the (?:poem|text|book|volume|manuscripts?|page|original|edition|laws|song|verse|hymn)|these pages|on the left|on the right|reads|follows|has been|text)\b|, then\b)"), r"\1 \2Cymraeg"),
    ("The Welsh is", re.compile(r"\bThe Welsh(?= is\b)|(?<=\bthe )Welsh(?= and the Latin\b| that (?:sounds|reads|says|means)\b| of the (?:medieval|old|oldest|early|Red|White|Black|Book|Mabinogion|laws|poets|manuscripts?)\b)"), "Cymraeg"),
    ("became Welsh", re.compile(r"\b(became|becomes|become|into) Welsh(?=\s*[.,;:]|\s*$)"), r"\1 Cymraeg"),
    ("(Welsh:", re.compile(r"(?:(?<=\()|(?<=^))Welsh(?=: )"), "Cymraeg"),
    ("spoken Welsh", re.compile(r"\b(spoken|written|colloquial|literary|everyday|printed|plain|standard|classical|biblical|fluent|perfect|marginal|good|broken|simple|rich|pure|correct) Welsh(?= (?:of|is|was|and|in|that|which|as|for)\b|\s*[.,;:]|\s*$)"), r"\1 Cymraeg"),
    ("2,600 Welsh", re.compile(r"\b(\d[\d,]*) Welsh(?= (?:of|were|had|who|in|under|from|fought|died|fell|marched|came)\b|\s*[.,;])"), r"\1 Cymry"),
    ("Old/Middle Welsh", re.compile(r"(?:(?<=[a-z,] )|(?<=^))(Old|Middle|Modern) Welsh(?=\s*[.,;:!?)’”]|\s*$| [a-z])"), r"\1 Cymraeg"),
    # a boxer's or a runner's "Welsh title" is won, not written (outside audit, 22 Dec 2026, F019)
    ("Welsh + language noun", re.compile(r"\bWelsh (?=(?:" + LANG_NOUNS + r")\b)(?!title(?: (?:from|in (?:18|19|20)\d\d|at \d|by beating|fight|holder|belt)\b))(?!(?<=first Welsh )title\b)(?!(?<=won the Welsh )title\b)(?!(?<=now held the Welsh )title\b)"), "Cymraeg "),
    ("Welsh name", re.compile(r"\b(the|The|its|Its|their|his|her|a|own|old|modern) Welsh name\b(?!s)"), r"\1 Cymraeg name"),
    ("Welsh name for", re.compile(r"\bWelsh names? for\b"), lambda m: m.group(0).replace("Welsh", "Cymraeg")),
    ("Welsh for", re.compile(r"\b(is|was|are|were|the|The|in|means|meaning|’s|old|Old|modern|plain|simply|just|literally) Welsh for\b"), r"\1 Cymraeg for"),
    ("Welsh is / was", re.compile(SUBJ_PREV + r"Welsh" + SUBJ_NEXT), "Cymraeg"),
    ("in the Welsh of", re.compile(r"\b([Ii]n|[Ii]nto|from) the (printed |original |old |medieval |Middle |Old )?Welsh(?= of (?:the )?[A-Z])(?! of (?:the )?(?:North|South|West|East|Marches|March|Borders?|Valleys?|Hills?|Uplands?|Lowlands?|Gwent|Gwynedd|Powys|Dyfed|Deheubarth|Morgannwg|Glamorgan|Ceredigion|Brycheiniog|Wales|Patagonia|America|London|Liverpool|Pennsylvania)\b)"), lambda m: m.group(1) + " the " + (m.group(2) or "") + "Cymraeg"),
    # the text, not the people (top-100 grammar review, 7 Dec 2026): "the Welsh of Peniarth MS 17", "English beside the Welsh"
    ("the Welsh of a manuscript", re.compile(r"\b([Tt]he) Welsh(?= of (?:Peniarth|Llanstephan|Hendregadredd|Cardiff MS|Jesus College|the Myvyrian|the (?:Red|White|Black) Book|the Book of|many old)\b)"), r"\1 Cymraeg"),
    ("beside the Welsh = the text", re.compile(r"\b((?:English|Hebrew|Latin|translations?|words|Library),? (?:set |printed )?beside) the Welsh\b(?! (?:on|in) \d| (?:army|forces|troops|princes?))"), r"\1 the Cymraeg"),
    # the text again (whole-site audit, 16 Dec 2026, M09): "the Welsh of each poem", "the Welsh on this page",
    # "the Welsh of the lawbook", "the Welsh with John Pughe's English translation" are words on a page, not the people
    ("the Welsh = the text (2)", re.compile(r"\b([Tt])he Welsh(?= (?:of (?:each|every) (?:poem|song|text|line|verse|stanza|englyn|charm|cure|remedy)"
                                            r"|on (?:this|these|that) pages?\b|of the (?:lawbook|(?:later|earlier|old|first|second|two|three|four|five|six) (?:\w+ )?(?:songs?|poems?|books?|texts?|lawbooks?|manuscripts?))"
                                            r"|with [^.;:]{0,40}?translation))"), r"\1he Cymraeg text"),
    # ...and with a verb in the singular, or named by its poems and printer (outside audit, 22 Dec 2026, F013): "The Welsh opens
    # Turpin's book", "the Welsh of all four poems", "the Welsh as Skene printed it" are the text; the people take a plural verb
    ("the Welsh opens = the text", re.compile(r"\b([Tt])he Welsh(?= (?:(?:then |also |only |itself )?(?:adds|opens|begins|closes|ends|tells|says|gives|calls|keeps|lets|finds|explains|introduces|"
                                              r"reads|puts|spells|shows|speaks|describes)\b"
                                              r"|of (?:both|all (?:two|three|four|five|six|seven|eight|these|those|the)|most of (?:these|the)|each|every(?! part)|the (?:\w+ )?(?:awdl|cywydd|psalms?|hymns?|poems?|songs?|sections?|passages?|lines?))\b"
                                              r"|as (?:\w+ |the books |the book )?print(?:s|ed)?\b|printed by\b))"), r"\1he Cymraeg text"),
    # the language, not the people (outside audit, 21 Dec 2026, D14): "hear the Welsh of a thousand years ago", "learn the Welsh of the Middle Ages"
    ("hear the Welsh", re.compile(r"\b(hear|hearing|learn|learning|study|studying|speak|speaking|understand|scraped away) the Welsh(?= of\b|\s*[.,;:!?)]|\s*$)"), r"\1 the Cymraeg"),
    # the people
    ("the Welsh (people)", re.compile(r"(?<!edited )(?<!translated )(?<!printed )(?<!read )(?<!copied )\b([Tt])he Welsh(?!-)(?! under-\d)" + PEOPLE_NEXT), r"\1he Cymry"),
    ("Welshmen", re.compile(r"\b(?<!The )(?<!’)Welshmen\b"), "Cymry"),
    ("Welshman", re.compile(r"\b(?<!The )(?<!’)Welshman\b"), "Cymro"),
    ("Welshwoman", re.compile(r"\b(?<!The )Welshwoman\b"), "Cymraes"),
    ("Welshwomen", re.compile(r"\b(?<!The )Welshwomen\b"), "Cymraesau"),
]
ARTICLE = re.compile(r"\b([Aa]n?) (Cymro|Cymraes)\b")
COUNT = {}
EXAMPLES = {}
WATCH = re.compile(r"(?<!thriving )\bWelsh\b(?= (?:language|speakers?|word|words|spelling)\b)|\b(?:speak|spoke|speaks|in|into) Welsh\b" + P)
LEFT = {}
COMPOUND = re.compile(r"\bCymraeg-(?:language|medium)\b")   # never English; the build lists any that come back
COMPOUNDS = {}


# printed titles of books named in running text, kept word for word (outside audit, 16 Dec 2026, M06)
# "Wales and the Welsh" is the phrase people search for: the long read on the Cymry keeps it in its heading and text
# (story-the-cymry.html, Ifan 20 Dec 2026); the longer title must stay first. Welshman’s Gully is a place in New Zealand
KEEP_TITLES = ["A Commendacion of Welshmen", "the Brittons and Welshmen are lineally descended", "Welshman’s Gully", "Welshman's Gully", "A Biographical Dictionary of Eminent Welshmen", "Biographical Dictionary of Eminent Welshmen", "No Ordinary Convict: A Welshman called Rebecca", "Wales and the Welsh in the Middle Ages", "Wales and the Welsh", "The Teaching of Welsh", "The Welsh in their History", "The English Element in Welsh"]


def _put_titles(t):
    for i, title in enumerate(KEEP_TITLES):
        t = t.replace(f"\x00T{i}\x00", title)
    return t


def fix_text(t, page=""):
    """Apply the rules to one piece of plain English text (no tags inside)."""
    if "Welsh" not in t:
        return t
    # run twice, the rule must change nothing more (site check, 26 Nov 2026: "Cymry (the Cymry (the Welsh))" on 1,301 pages):
    # the "(Welsh)" and "(the Welsh)" that the first mention adds are kept out of the rules
    t = t.replace("(the Welsh)", "\x00P").replace("(Welsh)", "\x00L")
    for i, title in enumerate(KEEP_TITLES):   # printed book titles keep their words (outside audit, 16 Dec 2026)
        t = t.replace(title, f"\x00T{i}\x00")
    if "Welsh" not in t:
        return _put_titles(t.replace("\x00P", "(the Welsh)").replace("\x00L", "(Welsh)"))
    for name, rx, rep in RULES:
        new, n = rx.subn(rep, t)
        if n:
            COUNT[name] = COUNT.get(name, 0) + n
            EXAMPLES.setdefault(name, []).append((page, t.strip()[:160], new.strip()[:160])) if len(EXAMPLES.get(name, [])) < 400 else None
            t = new
    t = ARTICLE.sub(lambda m: m.group(1)[0] + " " + m.group(2), t)   # "an Cymro" never; "a Cymro"
    t = t.replace("\x00P", "(the Welsh)").replace("\x00L", "(Welsh)").replace("Cymraeg (Cymraeg)", "Cymraeg (Welsh)")   # "Welsh (Cymraeg)" in a glossary
    t = _put_titles(t)
    for m in COMPOUND.finditer(t):
        COMPOUNDS.setdefault(page, []).append(t[max(0, m.start() - 40):m.end() + 30].strip())
    for m in WATCH.finditer(t):   # what is left that still looks like the language, for the build to list
        LEFT.setdefault(page, []).append(t[max(0, m.start() - 50):m.end() + 30].strip())
    return t


def _split_quotes(s, quote):
    """Yield (piece, outside_quotes) and the new quote depth, as src/titlecase.py does."""
    out, buf = [], ""
    for i, ch in enumerate(s):
        if ch in "‘“":
            if buf:
                out.append((buf, quote == 0))
            buf, quote = ch, quote + 1
            continue
        if ch in "’”" and quote:
            if ch == "’" and i + 1 < len(s) and s[i + 1].isalpha():   # an apostrophe, not a closing quote
                buf += ch
                continue
            buf += ch
            out.append((buf, False))
            buf, quote = "", quote - 1
            continue
        buf += ch
    if buf:
        out.append((buf, quote == 0))
    return out, quote


# "Welsh" for Google (Ifan, 26 Nov 2026): Cymraeg and the Cymry stay in the text, but the first mention of each in a
# page's own paragraphs says what they are in the word English searchers type: "Cymraeg (Welsh)", "the Cymry (the Welsh)".
FIRST_LANG = re.compile(r"(?<!\()\bCymraeg\b(?![-‑\w’']|\s*\()")   # not "(Cymraeg: ‘…’)", already a bracket
FIRST_PEOPLE = re.compile(r"\b([Tt])he Cymry\b(?![-‑\w’']|\s*\()")
FIRSTS = {"lang": 0, "people": 0}


def fix_html(html, page="", skip_ranges=(), first=False):
    parts, stack, pos, quote = [], [], 0, 0
    # once a page has its "(Welsh)" it never gets a second one, however often the rule runs (build.py runs it twice)
    need = {"lang": first and "Cymraeg (Welsh)" not in html, "people": first and "Cymry (the Welsh)" not in html}

    def firsts(t):
        """The first "Cymraeg" and "the Cymry" in the page's own paragraphs (inside <main>, in a <p>) get "(Welsh)"."""
        if not (need["lang"] or need["people"]) or not stack or stack[-1][0] not in ("p", "a", "strong", "b", "span") \
                or not any(n == "p" for n, _ in stack) or not any(n == "main" for n, _ in stack):
            return t
        if need["lang"] and "Cymraeg" in t:
            if re.search(r"\bWelsh (?:language|speakers?)\b|\(Welsh\)", t):
                need["lang"] = False
            else:
                t, n = FIRST_LANG.subn("Cymraeg (Welsh)", t, count=1)
                if n:
                    need["lang"] = False
                    FIRSTS["lang"] += 1
        if need["people"] and "Cymry" in t:
            t, n = FIRST_PEOPLE.subn(lambda m: m.group(1) + "he Cymry (the Welsh)", t, count=1)
            if n:
                need["people"] = False
                FIRSTS["people"] += 1
        return t

    def text(a, b):
        nonlocal quote
        s = html[a:b]
        if first and not any(x <= a < y for x, y in skip_ranges) and not any(sk for _, sk in stack) and "Welsh" not in s and "Cymr" in s:
            pieces, quote = _split_quotes(s, quote)
            parts.append("".join(firsts(p) if ok else p for p, ok in pieces))
            return
        if any(x <= a < y for x, y in skip_ranges) or any(sk for _, sk in stack) or "Welsh" not in s and "‘" not in s and "“" not in s and "’" not in s and "”" not in s:
            if not any(sk for _, sk in stack) and not any(x <= a < y for x, y in skip_ranges):
                _, quote = _split_quotes(s, quote)
            parts.append(s)
            return
        pieces, quote = _split_quotes(s, quote)
        out = []
        for j, (p, ok) in enumerate(pieces):
            if not ok:
                out.append(p)
                continue
            # "Welsh" just before a quoted word describes it ("the Welsh ‘Bantams’", "the Welsh ‘teulu’"), never the people
            # (outside audit, 21 Dec 2026, D14): it stays as written; the text can say "the Cymraeg word ‘teulu’" itself
            tail = re.search(r"Welsh(\s*)$", p) if j + 1 < len(pieces) and pieces[j + 1][0][:1] in "‘“" else None
            if tail:
                out.append(firsts(fix_text(p[:tail.start()], page)) + p[tail.start():])
            else:
                out.append(firsts(fix_text(p, page)))
        parts.append("".join(out))

    for m in TAG.finditer(html):
        if m.start() > pos:
            text(pos, m.start())
        parts.append(m.group(0))
        pos = m.end()
        if m.group(0).startswith("<!--"):
            continue
        close, name, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name:
                    del stack[i:]
                    break
            if name in BLOCK_END:
                quote = 0
        elif name not in VOID and not attrs.rstrip().endswith("/"):
            stack.append((name, name in SKIP_TAGS or 'lang="cy"' in attrs or bool(SKIP_CLS.search(attrs))))
    if pos < len(html):
        text(pos, len(html))
    return "".join(parts)


HEADBITS = re.compile(r'(<title>)(.*?)(</title>)|(<meta (?:name="description"|property="og:(?:title|description)"|name="twitter:(?:title|description)") content=")([^"]*)(")', re.S)


def fix_page(name, html):
    """The rule on one English page (name before the routes move it; cy/ pages are left alone)."""
    if name.startswith("cy/") or not name.endswith(".html") or ("Welsh" not in html and "Cymr" not in html):
        return html
    b = html.find("<body")
    head, body = (html[:b], html[b:]) if b >= 0 else ("", html)
    head = HEADBITS.sub(lambda m: (m.group(1) + head_text(m.group(2), 66) + m.group(3)) if m.group(1) else (m.group(4) + head_text(m.group(5), 66 if "title" in m.group(4) else 160) + m.group(6)), head)
    skip = []
    if name.startswith("library-"):   # an old book: its own words (from the end of the page head to the editor's notes) stay as printed
        s, e = body.find("</header>"), body.find('class="lib-ed-h"')
        if s >= 0:
            skip.append((s, e if e > s else len(body)))
    return head + fix_html(body, name, skip, first=True)


HEAD_FIXED = {}


# Descriptions Ifan approved word for word: left exactly as written
HEAD_AS_WRITTEN = {
    "The history of Wales in full from the first people to today: over 9,000 pages in English and Cymraeg, told from the original records with sources.",   # home page (Ifan's own words, 14 Dec 2026; 8,000 from 16 Dec, 9,000 from 29 Dec)
}


def head_text(t, limit):
    """Search titles and descriptions keep the word "Welsh", which is what English searchers type (Ifan, 26 Nov 2026):
    they are not changed to Cymraeg / the Cymry, and one written with Cymraeg or the Cymry and no "Welsh" gets it added."""
    if "Welsh" in t or "Cymr" not in t or t in HEAD_AS_WRITTEN:
        return t
    new = FIRST_LANG.sub("Cymraeg (Welsh)", t, count=1)
    if new == t:
        new = FIRST_PEOPLE.sub(lambda m: m.group(1) + "he Cymry (the Welsh)", t, count=1)
    if new != t and len(new) > limit and limit < 100 and new.endswith(" · History of Wales"):
        new = new[: -len(" · History of Wales")]
    if new != t and len(new) > limit and limit >= 100:   # a description: whole sentences, as src/seo.py tidies them
        import seo
        new = seo.tidy_desc(new, limit)
    if new != t and len(new) <= limit + 1:
        HEAD_FIXED[t] = new
        return new
    return t


DATA_FILES = {"data.js", "data-home.js", "data-home-more.js", "search.json", "search-core.json", "search-text.json", "whatsnew.json", "onthisday.json", "weekly.js", "play.js", "placenames.js", "welsh.js", "castles-data.js", "sites-data.js"}
JSTR = re.compile(r'"((?:[^"\\\n]|\\.)*)"')


def fix_data(name, text):
    """The same rule inside the English strings of the data files the pages read (timeline, home, search, What's new)."""
    if name not in DATA_FILES or "Welsh" not in text:
        return text
    def one(m):
        if "Welsh" not in m.group(1):
            return m.group(0)
        return '"' + fix_html(m.group(1).replace('\\"', '"'), name).replace('"', '\\"') + '"'
    return JSTR.sub(one, text)


def report():
    """A few lines for the build log."""
    total = sum(COUNT.values())
    if not total:
        return ""
    top = ", ".join(f"{k} {v}" for k, v in sorted(COUNT.items(), key=lambda kv: -kv[1])[:8])
    lines = [f"Cymraeg / Cymry rule (src/cymraeg_rule.py): {total} changes on English pages ({top}).",
             f"  'Welsh' for Google: first mention in the text on {FIRSTS['lang']} page(s) 'Cymraeg (Welsh)', on {FIRSTS['people']} 'the Cymry (the Welsh)'; {len(HEAD_FIXED)} search title(s)/description(s) given 'Welsh'."]
    if LEFT:
        lines.append(f"  Still says 'Welsh' for the language on {len(LEFT)} page(s), please reword: " + "; ".join(f"{p}: …{v[0]}…" for p, v in list(LEFT.items())[:5]))
    if COMPOUNDS:
        lines.append(f"  'Cymraeg-language' / 'Cymraeg-medium' is not English, please reword on {len(COMPOUNDS)} page(s): " + "; ".join(f"{p}: …{v[0]}…" for p, v in list(COMPOUNDS.items())[:5]))
    return "\n".join(lines)


# The build stops on these (site check, 26 Nov 2026): an explanation inside an explanation, or the people's name
# where the language is meant ("in the Cymry of the Myvyrian ... and the English of Peter Roberts").
NESTED = re.compile(r"\((?:the )?(?:Cymry|Cymraeg|Welsh) \((?:the )?(?:Welsh|Cymry|Cymraeg)\)|(?:Cymry|Cymraeg) \((?:the )?(?:Cymry|Cymraeg)\b|\((?:the )?Welsh\)\s*\((?:the )?Welsh\)")
WRONG_LANG = re.compile(r"\b(?:in|into) the Cymry(?: \(the Welsh\))? of (?:the )?(?!Scandinavia|North|South|West|East|March|Valleys|Hills|Wales|Patagonia|America)[A-Z]|\b(?:in|into|from) the Cymry(?: \(the Welsh\))? (?:and|or) the (?:English|Latin)\b(?! (?:were|had|fought|met|made|lived|alike|both|together))|\bthe Cymry (?:text|original|translation|words?|version)\b|\bthe Cymry(?: \(the Welsh\))? of (?:Peniarth|the Myvyrian|the (?:Red|White|Black) Book|many old)\b|\b(?:English|Hebrew|translation) (?:set )?beside the Cymry\b|\b(?:from|in) the Cymry(?: \(the Welsh\))? (?:into English|as [A-Z])")


def check(pages):
    """Problems in the built English pages: a list of (page, bit of text). build.py stops if any are found."""
    bad = []
    for name, html in pages.items():
        if not isinstance(html, str) or not name.endswith(".html") or name.startswith("cy/"):
            continue
        for rx in (NESTED, WRONG_LANG):
            for m in rx.finditer(html):
                bad.append((name, html[max(0, m.start() - 40):m.end() + 30].replace("\n", " ")))
    return bad
