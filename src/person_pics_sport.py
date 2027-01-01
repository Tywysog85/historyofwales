"""Pictures through the stories of the sports people (Ifan, 14 December 2026: "Why are there no pictures for footballers
such as Bale, Rush, Hughes, Southall?" and "Every sports person should have pictures on their pages").

Their pages had only the portrait at the top: 30 of the 47 sports pages were written without any "!! key" pictures in the
text, unlike the boxers' pages. place(LONG) (called at the end of person_long.grow()) spreads each person's pictures
through their story, one after the first paragraph of evenly spaced chapters, the same in English and Cymraeg.
PICS[person id] = [(Commons file, maker, licence, licence link, caption EN, caption CY, width, height), ...]
Every file is kept on the site (src/photo_files.json, src/static/photos/).
"""
C = "https://creativecommons.org/licenses/"
BY2, BY4 = ("CC BY 2.0", C + "by/2.0/"), ("CC BY 4.0", C + "by/4.0/")
SA2, SA25, SA3, SA4 = ("CC BY-SA 2.0", C + "by-sa/2.0/"), ("CC BY-SA 2.5", C + "by-sa/2.5/"), ("CC BY-SA 3.0", C + "by-sa/3.0/"), ("CC BY-SA 4.0", C + "by-sa/4.0/")
PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


PICS = {
    "gareth-bale": [
        fig('Gareth Bale (5593099141).jpg', 'Jan S0L0', SA2,
            'Gareth Bale playing for Tottenham against Real Madrid in the Champions League at the Bernabéu, April 2011',
            'Gareth Bale yn chwarae i Tottenham yn erbyn Real Madrid yng Nghynghrair y Pencampwyr yn y Bernabéu, Ebrill 2011', 1923, 1281),
        fig('Gareth Bale Euro 2016 parade.png', 'Jon Candy', SA2,
            'Gareth Bale at the homecoming in Cardiff after Euro 2016, July 2016',
            'Gareth Bale yn y croeso adref yng Nghaerdydd ar ôl Ewro 2016, Gorffennaf 2016', 525, 788),
        fig('Welsh “still here” mural depicting footballer Gareth Bale, Bangor, 2023.jpg', 'Melenn14', CC0,
            'A Yma o Hyd mural of Gareth Bale in Bangor, 2023',
            'Murlun Yma o Hyd o Gareth Bale ym Mangor, 2023', 1000, 1000),
    ],
    "ian-rush": [
        fig('Trossero vs rush copa intercontinental.jpg', 'Unknown photographer', PD,
            'Ian Rush of Liverpool against Enzo Trossero of Independiente in the Intercontinental Cup in Tokyo, December 1984',
            'Ian Rush o Lerpwl yn erbyn Enzo Trossero o Independiente yn y Cwpan Rhyng-gyfandirol yn Tokyo, Rhagfyr 1984', 1140, 729),
        fig('Ian Rush en Terry Yorath.jpg', 'Rob Croes for Anefo', BY4,
            'Ian Rush with the Wales manager Terry Yorath as the Wales team arrive in the Netherlands, 12 September 1988',
            'Ian Rush gyda rheolwr Cymru, Terry Yorath, wrth i dîm Cymru gyrraedd yr Iseldiroedd, 12 Medi 1988', 3692, 2466),
        fig('Anfield Stadium from Stanley park (geograph 4973529).jpg', 'Eirian Evans', SA2,
            'Anfield, Liverpool’s ground, seen from Stanley Park (photographed 2016)',
            'Anfield, cae Lerpwl, o Barc Stanley (llun 2016)', 640, 480),
    ],
    "mark-hughes": [
        fig('Old Trafford - geograph.org.uk - 3893530.jpg', 'Andy Stephenson', SA2,
            'Old Trafford, the Manchester United ground (photographed 2014)',
            'Old Trafford, cae Manchester United (llun 2014)', 720, 540),
        fig('Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg', 'Peter Broster', BY2,
            'The Millennium Stadium in Cardiff, where Wales played at home while Mark Hughes was their manager',
            'Stadiwm y Mileniwm yng Nghaerdydd, lle chwaraeai Cymru gartref tra oedd Mark Hughes yn rheolwr arnynt', 1280, 960),
    ],
    "neville-southall": [
        fig('Goodison Park August 2022.jpg', 'Biloblue', SA4,
            'Goodison Park, Everton’s ground, before a match in August 2022',
            'Parc Goodison, cae Everton, cyn gêm ym mis Awst 2022', 3520, 1980),
        fig('Neville Southall at the third AUOB Cymru National March for Welsh Independence 7 September 2019.jpg', 'Llywelyn2000', SA4,
            'Neville Southall at the AUOB Cymru march for Welsh independence in Merthyr Tydfil, 7 September 2019',
            'Neville Southall yng ngorymdaith AUOB Cymru dros annibyniaeth i Gymru ym Merthyr Tudful, 7 Medi 2019', 4896, 3672),
    ],
    "john-charles": [
        fig('Juventus 1957-58 - Trio Magico (Sívori-Boniperti-Charles).jpg', 'Unknown photographer', PD,
            'Juventus’s ‘magic trio’, Omar Sívori, Giampiero Boniperti and John Charles, at Genoa, 9 February 1958',
            '‘Triawd hud’ Juventus, Omar Sívori, Giampiero Boniperti a John Charles, yn Genova, 9 Chwefror 1958', 1825, 1280),
        fig('1959–60 Serie A - SPAL v Juventus - John Charles scores.jpg', 'Unknown photographer', PD,
            'John Charles scores for Juventus against SPAL at Ferrara, 21 February 1960',
            'John Charles yn sgorio i Juventus yn erbyn SPAL yn Ferrara, 21 Chwefror 1960', 720, 960),
    ],
    "gareth-edwards": [
        fig('Gareth Edwards Statue in Cardiff 2013.jpg', 'Erik B. Anderson', SA4,
            'The statue of Gareth Edwards in Cardiff',
            'Cerflun Gareth Edwards yng Nghaerdydd', 750, 1000),
        fig('Cardiff Arms Park (25551339775).jpg', 'Jeremy Segrott', BY2,
            'Cardiff Arms Park, where Wales played their home matches in Gareth Edwards’s day',
            'Parc yr Arfau, Caerdydd, lle chwaraeai Cymru eu gemau cartref yn nyddiau Gareth Edwards', 1280, 853),
        fig('Gareth Edwards 2014.jpg', 'stede64', SA2,
            'Gareth Edwards at the Wales v New Zealand match, November 2014',
            'Gareth Edwards yng ngêm Cymru a Seland Newydd, Tachwedd 2014', 1484, 1960),
    ],
    "tanni-grey-thompson": [
        fig('28.0716 Gillingham (Kent) 395.005 (28163070473).jpg', 'Phil Richards', SA2,
            'The Southeastern high-speed train 395005, named ‘Dame Tanni Grey-Thompson’, at Gillingham, July 2016',
            'Trên cyflym Southeastern 395005, a enwyd yn ‘Dame Tanni Grey-Thompson’, yn Gillingham, Gorffennaf 2016', 5237, 3285),
        fig('25th Laureus World Sports Awards - Red Carpet - Tanni Gray-Thompson - 240422 190859-2.jpg', 'Barcex', SA4,
            'Tanni Grey-Thompson at the Laureus World Sports Awards in Madrid, April 2024',
            'Tanni Grey-Thompson yng Ngwobrau Chwaraeon y Byd Laureus ym Madrid, Ebrill 2024', 3598, 5397),
    ],
    "alun-wyn-jones": [
        fig('Alun Wyn Jones 2008 (cropped).jpg', 'Chris Jobling', SA2,
            'Alun Wyn Jones playing for the Ospreys against Harlequins, October 2008',
            'Alun Wyn Jones yn chwarae i’r Gweilch yn erbyn Harlequins, Hydref 2008', 820, 1018),
        fig('Alun Wyn Jones 2011 RWC.jpg', 'Jolon Penna', SA2,
            'Alun Wyn Jones in the Wales v Samoa match at the 2011 Rugby World Cup',
            'Alun Wyn Jones yng ngêm Cymru a Samoa yng Nghwpan Rygbi’r Byd 2011', 543, 986),
    ],
    "barry-john": [
        fig('Stradey Park.jpg', 'AlexJ', PD,
            'Stradey Park, Llanelli, with saucepans on the goalposts',
            'Parc y Strade, Llanelli, gyda sosbenni ar y pyst', 1280, 626),
        fig('Cardiff Arms Park (25551339775).jpg', 'Jeremy Segrott', BY2,
            'Cardiff Arms Park, home of Cardiff RFC and of the Wales team in Barry John’s day',
            'Parc yr Arfau, cartref Clwb Rygbi Caerdydd a thîm Cymru yn nyddiau Barry John', 1280, 853),
    ],
    "billy-meredith": [
        fig('Billy Meredith, the famous Welsh footballer, with Glynceiriog team members (11219662514).jpg', 'Geoff Charles', CC0,
            'Billy Meredith with players of the Glyn Ceiriog team, February 1950, photographed by Geoff Charles',
            'Billy Meredith gyda chwaraewyr tîm Glyn Ceiriog, Chwefror 1950, llun gan Geoff Charles', 504, 364),
        fig('ManUnited1913-14HQ.jpg', 'Mack & Co.', PD,
            'The Manchester United team at the start of the 1913–14 season; Billy Meredith is second from the left in the top row',
            'Tîm Manchester United ar ddechrau tymor 1913–14; Billy Meredith yw’r ail o’r chwith yn y rhes uchaf', 1024, 846),
        fig('Meredith shirt.jpg', 'Oldelpaso', SA3,
            'A Wales shirt worn by Billy Meredith',
            'Crys Cymru a wisgwyd gan Billy Meredith', 3072, 2304),
    ],
    "cliff-morgan": [
        fig('Cardiff Arms Park (25551339775).jpg', 'Jeremy Segrott', BY2,
            'Cardiff Arms Park, the home of Cardiff RFC, Cliff Morgan’s club',
            'Parc yr Arfau, cartref Clwb Rygbi Caerdydd, clwb Cliff Morgan', 1280, 853),
    ],
    "colin-jackson": [
        fig("Men's 110 m hurdle final 2000 Olympics.jpg", 'Ian, ThePaperboy.com', BY2,
            'The finish of the men’s 110 metres hurdles final at the Sydney Olympics, 2000',
            'Diwedd rownd derfynol y 110 metr dros y clwydi i ddynion yng Ngemau Olympaidd Sydney, 2000', 700, 404),
        fig('Colin Jackson.jpg', 'Darrenxyz', BY2,
            'Colin Jackson in July 2006',
            'Colin Jackson ym mis Gorffennaf 2006', 430, 412),
    ],
    "dai-rees": [
        fig('Ryder Cup flags, Newport - geograph.org.uk - 2089009.jpg', 'Jaggery', SA2,
            'Ryder Cup flags in Newport, September 2010, when Wales hosted the Ryder Cup',
            'Baneri Cwpan Ryder yng Nghasnewydd, Medi 2010, pan gynhaliodd Cymru Gwpan Ryder', 640, 480),
        fig('Watching Ryder Cup golf, Newport - geograph.org.uk - 2097221.jpg', 'Jaggery', SA2,
            'Watching the Ryder Cup in Newport, 2010',
            'Gwylio Cwpan Ryder yng Nghasnewydd, 2010', 640, 480),
    ],
    "david-roberts-swimmer": [
        fig('Watercube night.jpg', 'Jmex60', SA3,
            'The Water Cube, the swimming venue of the Beijing Games, by night, August 2008',
            'Y Ciwb Dŵr, pwll nofio Gemau Beijing, gyda’r nos, Awst 2008', 1000, 669),
    ],
    "geraint-thomas": [
        fig('Tour de France 2018, Stage 12, Geraint Thomas and Chris Froome.jpg', 'Konstantin Kleine', SA4,
            'Geraint Thomas in the yellow jersey on the climb to Alpe d’Huez, stage 12 of the 2018 Tour de France',
            'Geraint Thomas yn y crys melyn ar y ddringfa i Alpe d’Huez, cymal 12 Tour de France 2018', 3072, 2048),
        fig('Geraint Thomas Homecoming after Tour de France 2018 Geraint Thomas, Digwyddiad i’w Croesawu Gartref ar ôl Tour de France 2018 (53271197857).jpg', 'Senedd Cymru', BY2,
            'Geraint Thomas at his homecoming in Cardiff after winning the Tour de France, August 2018',
            'Geraint Thomas yn y croeso adref yng Nghaerdydd ar ôl ennill y Tour de France, Awst 2018', 2434, 2434),
    ],
    "gwyn-nicholls": [
        fig('Gwyn Nicholls Memorial Gates 01.jpg', 'Seth Whales', PD,
            'The Gwyn Nicholls Memorial Gates at Cardiff Arms Park',
            'Gatiau Coffa Gwyn Nicholls ym Mharc yr Arfau, Caerdydd', 1785, 1904),
        fig('Wales versus New Zealand scrum 1905.jpg', 'Bowden Brothers', PD,
            'A scrum in the match between Wales and New Zealand at Cardiff Arms Park, 16 December 1905',
            'Sgrym yn y gêm rhwng Cymru a Seland Newydd ym Mharc yr Arfau, 16 Rhagfyr 1905', 1000, 620),
    ],
    "ian-woosnam": [
        fig('Woosnam 1989.JPG', 'Pvt pauline', SA3,
            'Ian Woosnam at the Tenerife Open, 1989',
            'Ian Woosnam ym Mhencampwriaeth Agored Tenerife, 1989', 2816, 2112),
        fig('Woosnam.JPG', 'Pvt pauline', SA3,
            'Ian Woosnam at the Van Lanschot Senior Open in the Netherlands, June 2011',
            'Ian Woosnam ym Mhencampwriaeth Agored Hŷn Van Lanschot yn yr Iseldiroedd, Mehefin 2011', 1609, 1737),
    ],
    "jade-jones": [
        fig('Taekwondo at the 2016 Summer Olympics women 57 kg 15.jpg', 'Mohammad Hassanzadeh', BY4,
            'Jade Jones on the podium after winning the 57 kg taekwondo at the Rio Olympics, August 2016',
            'Jade Jones ar y podiwm ar ôl ennill y taekwondo 57 kg yng Ngemau Olympaidd Rio, Awst 2016', 800, 557),
    ],
    "jpr-williams": [
        fig('The British Lions team lifts the trophy after beating the French team in Mont de Marsan JPR Williams extrem left.jpg', 'Mark Hodgins', BY2,
            'A Lions classic side lift the trophy after beating a French side at Mont-de-Marsan, July 2008; JPR Williams is on the far left',
            'Tîm clasurol y Llewod yn codi’r tlws ar ôl curo tîm o Ffrainc ym Mont-de-Marsan, Gorffennaf 2008; JPR Williams sydd ar y chwith eithaf', 800, 600),
    ],
    "liam-williams": [
        fig('Clydach Road looking east, Clydach Vale, Rhondda (4641139).jpg', 'Martin Ridley Collection, National Library of Wales', PD,
            'Clydach Road, Clydach Vale, in the Rhondda, about 1905',
            'Ffordd Clydach, Cwm Clydach, yn y Rhondda, tua 1905', 1200, 905),
    ],
    "lynn-davies": [
        fig('Ralph Boston, Lynn Davies, Igor Ter-Ovanesyan 1964.jpg', 'Asahi Shimbun', PD,
            'The long jump medallists at the Tokyo Olympics, 18 October 1964: Ralph Boston, Lynn Davies (gold) and Igor Ter-Ovanesyan',
            'Enillwyr medalau’r naid hir yng Ngemau Olympaidd Tokyo, 18 Hydref 1964: Ralph Boston, Lynn Davies (aur) ac Igor Ter-Ovanesyan', 427, 640),
        fig('The road to Nantymoel (geograph 6618227).jpg', 'Alan Hughes', SA2,
            'The road to Nantymoel, Lynn Davies’s home village, in the Ogmore valley',
            'Y ffordd i Nant-y-moel, pentref Lynn Davies, yng Nghwm Ogwr', 1536, 2048),
    ],
    "mark-williams-snooker": [
        fig('Mark j. Williams winning German Masters 2011.JPG', 'Tmv23', SA3,
            'Mark Williams winning the German Masters in Berlin, February 2011',
            'Mark Williams yn ennill y German Masters yn Berlin, Chwefror 2011', 2592, 3888),
        fig('Mark Williams Snooker Club, Tredegar - geograph.org.uk - 3638471.jpg', 'Jaggery', SA2,
            'The Mark Williams Snooker Club in Tredegar, 2013',
            'Clwb Snwcer Mark Williams yn Nhredegar, 2013', 800, 604),
    ],
    "nicole-cooke": [
        fig('Womens-Bicycle-Race-Thuringia-2006.jpg', 'Zellreder', SA3,
            'Nicole Cooke winning the international women’s race in Thuringia, Germany, July 2006',
            'Nicole Cooke yn ennill ras ryngwladol y menywod yn Thüringen, yr Almaen, Gorffennaf 2006', 1173, 982),
        fig('Nicole Cooke 2010 Flèche Walonne.jpg', 'Les Meloures', SA3,
            'Nicole Cooke climbing at Marchin in the Flèche Wallonne, April 2010',
            'Nicole Cooke yn dringo ym Marchin yn y Flèche Wallonne, Ebrill 2010', 1295, 1115),
    ],
    "phil-bennett": [
        fig('Felinfoel Rugby Club - geograph.org.uk - 1497504.jpg', 'Marion Phillips', SA2,
            'Felinfoel Rugby Club, the club of Phil Bennett’s home village (photographed 2009)',
            'Clwb Rygbi Felin-foel, clwb pentref Phil Bennett (llun 2009)', 640, 480),
        fig('Stradey Park.jpg', 'AlexJ', PD,
            'Stradey Park, Llanelli, with saucepans on the goalposts',
            'Parc y Strade, Llanelli, gyda sosbenni ar y pyst', 1280, 626),
    ],
    "ray-gravell": [
        fig('Stradey Park.jpg', 'AlexJ', PD,
            'Stradey Park, Llanelli, with saucepans on the goalposts',
            'Parc y Strade, Llanelli, gyda sosbenni ar y pyst', 1280, 626),
    ],
    "ray-reardon": [
        fig('Ray Reardon holiday camp 1.jpg', 'BennyOnTheLoose', SA4,
            'Ray Reardon playing an exhibition match at a holiday camp',
            'Ray Reardon yn chwarae gêm arddangos mewn gwersyll gwyliau', 1307, 1900),
    ],
    "sam-warburton": [
        fig('Rugby world cup 2011 wales fidji tackle 6 octobre 2011.jpg', 'Jean-François Beauséjour', BY2,
            'Wales against Fiji at the 2011 Rugby World Cup in New Zealand',
            'Cymru yn erbyn Ffiji yng Nghwpan Rygbi’r Byd 2011 yn Seland Newydd', 600, 385),
        fig('Sam Warburton (Zebre vs Cardiff Blues) 20.jpg', 'Stefano Delfrate', SA2,
            'Sam Warburton playing for the Cardiff Blues against Zebre, September 2016',
            'Sam Warburton yn chwarae i Gleision Caerdydd yn erbyn Zebre, Medi 2016', 2160, 2558),
    ],
    "shane-williams": [
        fig('Shane Williams scores try at Ravenhill.jpg', 'Peter Clarke', SA3,
            'Shane Williams scores a try for the Ospreys against Ulster at Ravenhill, Belfast, 2010',
            'Shane Williams yn sgorio cais i’r Gweilch yn erbyn Ulster yn Ravenhill, Belfast, 2010', 2055, 1488),
        fig('France-Wales 24022007 - 7.jpg', 'Fabienkhan', SA25,
            'France against Wales in the Six Nations in Paris, 24 February 2007',
            'Ffrainc yn erbyn Cymru yn y Chwe Gwlad ym Mharis, 24 Chwefror 2007', 3004, 1632),
    ],
    "joe-cordina": [
        fig('Inside Cardiff International Arena (2022).jpg', 'Seth Whales', SA4,
            'Inside the Cardiff International Arena, October 2022',
            'Y tu mewn i Arena Ryngwladol Caerdydd, Hydref 2022', 6758, 3110),
    ],
}


AT = {  # (person id, Commons file) -> a phrase from the English text the picture belongs beside (see place())
    ('sam-warburton', 'Rugby world cup 2011 wales fidji tackle 6 octobre 2011.jpg'):
        'In New Zealand he was the youngest captain in World Cup history',
    ('sam-warburton', 'Sam Warburton (Zebre vs Cardiff Blues) 20.jpg'):
        'only one regional team, the Blues of his own city',
    ('geraint-thomas', 'Geraint Thomas Homecoming after Tour de France 2018 Geraint Thomas, Digwyddiad i’w Croesawu Gartref ar ôl Tour de France 2018 (53271197857).jpg'):
        'Wales welcomed him home on 9 August 2018',
    ('alun-wyn-jones', 'Alun Wyn Jones 2008 (cropped).jpg'):
        'He played his first game for the Ospreys in September 2005',
    ('jpr-williams', 'The British Lions team lifts the trophy after beating the French team in Mont de Marsan JPR Williams extrem left.jpg'):
        'He kept playing for Bridgend and then Tondu',
    ('mark-hughes', 'Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg'):
        'By then he had already taken charge of his country',
    ('ian-woosnam', 'Woosnam.JPG'):
        'In 2008, his first season among the seniors',
    ('ian-rush', 'Ian Rush en Terry Yorath.jpg'):
        'He played 73 times for Wales',
    ('mark-hughes', 'Old Trafford - geograph.org.uk - 3893530.jpg'):
        'He made his first-team debut against Oxford United',
    ('neville-southall', 'Neville Southall at the third AUOB Cymru National March for Welsh Independence 7 September 2019.jpg'):
        'Since he stopped playing he has coached',
    ('gareth-edwards', 'Gareth Edwards 2014.jpg'):
        'He was BBC Wales Sports Personality',
    ('gareth-edwards', 'Gareth Edwards Statue in Cardiff 2013.jpg'):
        'In 2001 he was voted the greatest',
    ('barry-john', 'Cardiff Arms Park (25551339775).jpg'):
        'His first cap came in December 1966',
    ('billy-meredith', 'Billy Meredith, the famous Welsh footballer, with Glynceiriog team members (11219662514).jpg'):
        'Billy Meredith came from the part of Wales',
    ('billy-meredith', 'Meredith shirt.jpg'):
        'He was first-choice right winger for Wales',
    ('colin-jackson', 'Colin Jackson.jpg'):
        'He retired in 2003, after 17 years',
    ('liam-williams', 'Clydach Road looking east, Clydach Vale, Rhondda (4641139).jpg'):
        'Liam Williams was born in 1992',
    ('mark-williams-snooker', 'Mark Williams Snooker Club, Tredegar - geograph.org.uk - 3638471.jpg'):
        'Every one of those titles began in a village',
    ('phil-bennett', 'Felinfoel Rugby Club - geograph.org.uk - 1497504.jpg'):
        'Phil Bennett was born there on 24 October 1948',
}

import re as _re  # noqa: E402

# Words that say nothing about what a picture shows (months, "photographed", small words): left out when matching.
_SKIP = set("""the a an of in at on and to from by for with where his her their was were is are be been photographed
picture about between who which as its it this that after before into over under near seen view looking front
january february march april may june july august september october november december
taken made drawn painted engraved old new one two three first last day year years time also there here
wales welsh team match against playing played player players named above home club great beating second top open
winning won""".split())


def _words(t):
    t = _re.sub(r"\[\[cite:[^\]]*\]\]", " ", t).replace("’s", "").replace("'s", "")
    return {w for w in (x.lower() for x in _re.findall(r"[^\W\d_][\w’'-]{2,}|\d{4}", t)) if w not in _SKIP}


def _best_spot(en, cap, name, taken, at=None):
    """The paragraph (index in en) that best matches a picture's caption: shared words, rarer words count more.
    Returns (index, score); score 0 means nothing in the story ties to the picture."""
    first = next(i for i, a in enumerate(en) if a.startswith("## "))
    paras = [i for i, a in enumerate(en) if i > first and not a.startswith(("## ", "!! ", "|| ", "-> ", "> "))]
    if at:  # a phrase given by hand: the first free paragraph that holds it
        for i in paras:
            if at in en[i] and not any(abs(i - t) < 2 for t in taken):
                return i, 99.0
    bags = {i: _words(en[i]) for i in paras}
    want = _words(cap) - name
    best, score = None, 0.0
    for i in paras:
        if any(abs(i - t) < 2 for t in taken):
            continue
        sc = sum(1.0 / sum(1 for b in bags.values() if w in b) for w in want & bags[i])
        if sc > score + 1e-9:
            best, score = i, sc
    return best, score


UNTIED = []  # pictures whose caption matches nothing in the story (filled at build time; the build prints them)


TIED = 0.5  # a weaker match than this is not trusted: the picture is placed as before and listed in UNTIED


def place(long, pics_map=None, src="src/person_pics_sport.py", tag="sport", at=None):
    """Put each person's pictures into their story, each one after the paragraph that tells what it shows
    (Ifan, 15 Dec 2026: a picture of Dylan Thomas's birthplace had landed in a chapter about a wedding in New York).
    A picture is matched to the paragraph that shares the most (and rarest) words with its caption; a picture that
    matches nothing goes after the first paragraph of an evenly spaced chapter, as before, and is listed in UNTIED.
    The Cymraeg picture goes in the same chapter, the same number of paragraphs in. at[(person id, Commons file)] =
    a phrase from the English text puts that picture after the paragraph holding it (for pictures the matching misses).
    Other batches (src/person_pics_<batch>.py) call this with their own PICS, file name and key tag."""
    if pics_map is None:
        at = AT
    for pid, pics in (PICS if pics_map is None else pics_map).items():
        if pid not in long:
            raise SystemExit(f"{src}: '{pid}' has no write-up to put pictures in")
        x = long[pid]
        figs = dict(x.get("figs") or {})
        en, cy = list(x["en"]), list(x["cy"])
        he = [i for i, a in enumerate(en) if a.startswith("## ")]
        hc = [i for i, a in enumerate(cy) if a.startswith("## ")]
        if len(he) != len(hc) or not he:
            raise SystemExit(f"{src}: '{pid}' needs the same chapters in English and Cymraeg")
        name = _words(pid.replace("-", " "))
        taken = [i for i, a in enumerate(en) if a.startswith("!! ")]
        n = len(pics)
        spots = sorted({min(len(he) - 1, round((k + 1) * len(he) / (n + 1))) for k in range(n)})
        while len(spots) < n:
            spots.append(len(he) - 1)
        where = {}  # picture number -> paragraph index in en to go after
        hint = lambda k: (at or {}).get((pid, pics[k][0]))  # noqa: E731
        order = sorted(range(n), key=lambda k: -_best_spot(en, pics[k][4], name, [], hint(k))[1])
        for k in order:
            i, sc = _best_spot(en, pics[k][4], name, taken, hint(k))
            if hint(k) and sc < 99:
                raise SystemExit(f"{src}: AT phrase for '{pid}' / {pics[k][0]} is not in the English text")
            if i is None or sc < TIED:
                i = min(he[spots[k]] + 1, len(en) - 1)
                while i < len(en) - 1 and (en[i].startswith(("!! ", "|| ", "-> ", "> ", "## "))
                                           or any(abs(i - t) < 2 for t in taken)):
                    i += 1
                UNTIED.append((src, pid, pics[k][4]))
            where[k] = i
            taken.append(i)

        def cy_spot(i):  # same chapter, same number of paragraphs in (kept inside the chapter)
            c = max([c for c, h in enumerate(he) if h < i], default=0)
            off = i - he[c]
            end = hc[c + 1] - 1 if c + 1 < len(hc) else len(cy) - 1
            return min(hc[c] + off, end)

        for k in sorted(range(n), key=lambda k: (-where[k], -k)):
            key = f"{tag}-{k + 1}"
            figs[key] = pics[k]
            en.insert(where[k] + 1, "!! " + key)
        for k in sorted(range(n), key=lambda k: (-cy_spot(where[k]), -where[k], -k)):
            cy.insert(cy_spot(where[k]) + 1, "!! " + f"{tag}-{k + 1}")
        long[pid] = dict(x, en=en, cy=cy, figs=figs)
