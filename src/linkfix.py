"""Mend links to other websites that have broken (Monday GitHub link check: notes/link-report.md on the link-report branch).

Applied to every built page in build.py, so one line here mends the link on every page that uses it, in both languages.
- DWB_CY: the Welsh Dictionary of Welsh Biography (bywgraffiadur.cymru) numbers some articles differently from the
  English one (s2-... in English is c4-... in Welsh), so the Welsh links made from biography.wales addresses 404.
- MOVED: a page that moved, or a copy kept by the Internet Archive (web.archive.org) when the page itself has gone.
- GONE: nothing left anywhere: the link is taken off and the words of the source stay.
- OFF_SITES: a whole website switched off for now (hacked, say): no page links to it, in either language, and every
  source keeps its name and notes. The addresses stay in src/, so deleting the line here puts every link back.
First list made 23 Nov 2026 from the report of 20 Nov (124 broken). To mend more, add lines here.
"""
import re

DWB_CY = {
    "s2-PRYS-GOG-1500": "c-PRYS-GOG-1500",  # 7 Dec 2026 link check
    "c2-EDWA-OWE-1895": "c4-EDWA-OWE-1895",
    "c2-WILL-IFO-1881": "c4-WILL-IFO-1881",
    "c3-WILL-CLO-1833": "c5-WILL-CLO-1833",
    "s-GIBB-ART-1872": "c1-GIBB-ART-1872",
    "s-MORR-JOH-1864": "c1-MORR-JOH-1864",
    "s-REES-THO-1806": "c1-REES-THO-1806",
    "s1-CYND-EYR-0518": "c3-CYND-EYR-0518",
    "s1-DAVI-HIR-1797": "c3-DAVI-HIR-1797",
    "s1-INNE-DIC-1887": "c3-INNE-DIC-1887",
    "s1-IORW-APM-1240": "c3-IORW-APM-1240",
    "s1-RHYS-APM-1291": "c3-RHYS-APM-1291",
    "s1-ROBE-PET-1760": "c3-ROBE-PET-1760",
    "s2-BEVA-ANE-1897": "c4-BEVA-ANE-1897",
    "s2-BEYN-TOM-1886": "c4-BEYN-TOM-1886",
    "s2-BRUN-DAV-1886": "c4-BRUN-DAV-1886",
    "s2-DAVI-EDW-1884": "c4-DAVI-EDW-1884",
    "s2-DAVI-ELI-1882": "c4-DAVI-ELI-1882",
    "s2-DAVI-IDR-1905": "c4-DAVI-IDR-1905",
    "s2-DAVI-JAM-1893": "c4-DAVI-JAM-1893",
    "s2-DAVI-TEG-1880": "c4-DAVI-TEG-1880",
    "s2-EDWA-ALF-1882": "c4-EDWA-ALF-1882",
    "s2-EDWA-OWE-1895": "c4-EDWA-OWE-1895",
    "s2-ELLI-IOR-1899": "c4-ELLI-IOR-1899",
    "s2-EVAN-EMR-1891": "c4-EVAN-EMR-1891",
    "s2-EVAN-LES-1897": "c4-EVAN-LES-1897",
    "s2-HUGH-ERN-1877": "c4-HUGH-ERN-1877",
    "s2-JAME-JOH-1887": "c4-JAME-JOH-1887",
    "s2-JOHN-EDW-1878": "c4-JOHN-EDW-1878",
    "s2-JONE-CIL-1855": "c4-JONE-CIL-1855",
    "s2-JONE-ERN-1879": "c4-JONE-ERN-1879",
    "s2-JONE-EVA-1895": "c4-JONE-EVA-1895",
    "s2-JONE-JAM-1899": "c4-JONE-JAM-1899",
    "s2-JONE-THO-1870": "c4-JONE-THO-1870",
    "s2-LEWI-HEN-1889": "c4-LEWI-HEN-1889",
    "s2-LLOY-GEO-1888": "c4-LLOY-GEO-1888",
    "s2-MERE-WIL-1874": "c4-MERE-WIL-1874",
    "s2-MORG-EDW-1880": "c5-MORG-EDW-1880",
    "s2-NOVE-IVO-1893": "c4-NOVE-IVO-1893",
    "s2-PARR-WIL-1884": "c4-PARR-WIL-1884",
    "s2-PHIL-WAL-1902": "c4-PHIL-WAL-1902",
    "s2-REES-FRE-1883": "c4-REES-FRE-1883",
    "s2-ROBE-DAF-1892": "c4-ROBE-DAF-1892",
    "s2-ROBE-JOH-1878": "c4-ROBE-JOH-1878",
    "s2-WATK-PHI-1906": "c4-WATK-PHI-1906",
    "s2-WILD-JAM-1892": "c4-WILD-JAM-1892",
    "s2-WILL-IFO-1881": "c4-WILL-IFO-1881",
    "s2-WILL-JOH-1885": "c4-WILL-JOH-1885",
    "s2-WILL-NAN-1874": "c4-WILL-NAN-1874",
    "s3-JOHN-MAR-1876": "c5-JOHN-MAR-1876",
    "s3-PRYC-PRY-1834": "c5-PRYC-PRY-1834",
}

MOVED = {
    # 7 Dec 2026 link check: the Perseids readers closed; the same Perseus texts are in the Scaife Viewer
    "https://cts.perseids.org/read/latinLit/stoa0023/stoa001/perseus-eng2/15.9.3-15.9.6":
        "https://scaife.perseus.org/reader/urn:cts:latinLit:stoa0023.stoa001.perseus-eng2:15.9.3-15.9.6/",
    "https://cts.perseids.org/read/latinLit/stoa0023/stoa001/perseus-eng2/15.9.7-15.9.8":
        "https://scaife.perseus.org/reader/urn:cts:latinLit:stoa0023.stoa001.perseus-eng2:15.9.7-15.9.8/",
    "https://fgh.perseids.org/read/greekLit/tlg0004/tlg001/perseus-eng2/1.prol.1-1.prol.20":
        "https://scaife.perseus.org/reader/urn:cts:greekLit:tlg0004.tlg001.perseus-eng2:1.prol.1-1.prol.20/",
    "https://fgh.perseids.org/read/latinLit/phi0448/phi001/perseus-eng2/1.29":
        "https://scaife.perseus.org/reader/urn:cts:latinLit:phi0448.phi001.perseus-eng2:1.29/",
    "https://fgh.perseids.org/read/latinLit/phi0448/phi001/perseus-eng2/5.9-5.24":
        "https://scaife.perseus.org/reader/urn:cts:latinLit:phi0448.phi001.perseus-eng2:5.9-5.24/",
    "https://fgh.perseids.org/read/latinLit/phi0448/phi001/perseus-eng2/6.13-6.16":
        "https://scaife.perseus.org/reader/urn:cts:latinLit:phi0448.phi001.perseus-eng2:6.13-6.16/",
    "https://fgh.perseids.org/read/latinLit/phi0448/phi001/perseus-eng2/6.13-6.21":
        "https://scaife.perseus.org/reader/urn:cts:latinLit:phi0448.phi001.perseus-eng2:6.13-6.21/",
    "https://archive.swansea.gov.uk/article/57405/The-Three-Nights-Blitz":
        "https://web.archive.org/web/20250425013408/https://www.swansea.gov.uk/threenightsblitz",
    "https://backtonormandy.org/divisions/746-53-welsh-infantry-division-uk.html":
        "https://web.archive.org/web/20240221104837/https://backtonormandy.org/divisions/746-53-welsh-infantry-division-uk.html",
    "https://biography.wales/pdf/s-DEWI-SAN-0600.pdf":
        "https://web.archive.org/web/20260421080307/https://biography.wales/pdf/s-DEWI-SAN-0600.pdf",
    "https://cadw.llyw.cymru/ymweld/llefydd-i-ymweld-a-nhw/abaty-nedd":
        "https://cadw.llyw.cymru/ymweld/lleoedd-i-ymweld/abaty-nedd",
    "https://cadw.llyw.cymru/ymweld/lleoedd-i-ymweld-a-nhw/capel-santes-non":
        "https://cadw.llyw.cymru/ymweld/lleoedd-i-ymweld/capel-non",
    "https://cofgar.wales/discover/selected-treasure-vortipor":
        "https://web.archive.org/web/20250430125056/https://cofgar.wales/discover/selected-treasure-vortipor/",
    "https://core-prod.cambridgecore.org/core/books/cambridge-history-of-the-book-in-britain/rhygyfarch-ap-sulien-and-ieuan-ap-sulien/BC770E8E4A60768FB148C756C4DD4548":
        "https://www.cambridge.org/core/books/abs/cambridge-history-of-the-book-in-britain/rhygyfarch-ap-sulien-and-ieuan-ap-sulien/BC770E8E4A60768FB148C756C4DD4548",
    "https://d.lib.rochester.edu/camelot/text/gerald-of-wales-arthurs-tomb":
        "https://web.archive.org/web/20240910215514/https://d.lib.rochester.edu/camelot/text/gerald-of-wales-arthurs-tomb",
    "https://d.lib.rochester.edu/camelot/text/guest-kilwch-and-olwen":
        "https://web.archive.org/web/20241212233141/https://d.lib.rochester.edu/camelot/text/guest-kilwch-and-olwen",
    "https://dyffrynclwyd.co.uk/our-church-buildings/st-mwrog-llanfwrog":
        "https://web.archive.org/web/20260608194858/https://dyffrynclwyd.co.uk/our-church-buildings/st-mwrog-llanfwrog/",
    "https://museum.wales/news/404/Origins-in-search-of-Early-Wales/":
        "https://web.archive.org/web/20230401162528/https://museum.wales/news/404/Origins-in-search-of-Early-Wales/",
    "https://staffprofiles.bournemouth.ac.uk/display/journal-article/363552":
        "https://web.archive.org/web/20241010045100/https://staffprofiles.bournemouth.ac.uk/display/journal-article/363552",
    "https://urdd.cymru/en/about-us/our-history":
        "https://web.archive.org/web/20260415170506/https://www.urdd.cymru/en/about-us/our-history/",
    "https://welsh-sports-hall-of-fame.wales/?p=912":
        "https://welsh-sports-hall-of-fame.wales/hall-of-fame/sir-gareth-edwards/",
    "https://www.aber.ac.uk/en/development/alumni/obituaries/obituary-profiles/meic-stephens":
        "https://web.archive.org/web/20250808201940/https://www.aber.ac.uk/en/development/alumni/obituaries/obituary-profiles/meic-stephens/",
    "https://www.conted.ox.ac.uk/news/gary-lock-wins-public-engagement-award":
        "https://web.archive.org/web/20250520231335/https://www.conted.ox.ac.uk/news/gary-lock-wins-public-engagement-award",
    "https://www.firingline.org.uk/":
        "https://cardiffcastlemuseum.org.uk/",
    "https://www.llangammarch.wales/epynt-clearances":
        "https://web.archive.org/web/20240420015236/https://www.llangammarch.wales/epynt-clearances",
    "https://www.nationalarchives.gov.uk/cabinetpapers/themes/employment-rationing.htm":
        "https://web.archive.org/web/20230331231830/https://www.nationalarchives.gov.uk/cabinetpapers/themes/employment-rationing.htm",
    "https://www.penguin.co.nz/books/the-blood-of-avalon-9781780286280":
        "https://web.archive.org/web/20260208175045/https://www.penguin.co.nz/books/the-blood-of-avalon-9781780286280",
    "https://www.peoplescollection.wales/blogs/cofiwch-dryweryn-%E2%80%93-one-hundred-and-counting":
        "https://web.archive.org/web/20250518095054/https://www.peoplescollection.wales/blogs/cofiwch-dryweryn-%E2%80%93-one-hundred-and-counting",
    "https://www.ucl.ac.uk/archaeology/cisp/database/":
        "https://web.archive.org/web/20250121213059/https://www.ucl.ac.uk/archaeology/cisp/database/",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/caldy_1.html":
        "https://web.archive.org/web/20250220153717/https://www.ucl.ac.uk/archaeology/cisp/database/stone/caldy_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/carew_1.html":
        "https://web.archive.org/web/20241226185817/https://www.ucl.ac.uk/archaeology/cisp/database/stone/carew_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/cdwyr_1.html":
        "https://web.archive.org/web/20250527230859/https://www.ucl.ac.uk/archaeology/cisp/database/stone/cdwyr_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/cilgn_1.html":
        "https://web.archive.org/web/20190117151731/http://www.ucl.ac.uk:80/archaeology/cisp/database/stone/cilgn_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/cnwyl_1.html":
        "https://web.archive.org/web/20240127140752/https://www.ucl.ac.uk/archaeology/cisp/database/stone/cnwyl_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/lgian_1.html":
        "https://web.archive.org/web/20220708132634/https://www.ucl.ac.uk/archaeology/cisp/database/stone/lgian_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/ltwit_1.html":
        "https://web.archive.org/web/20241203044314/https://www.ucl.ac.uk/archaeology/cisp/database/stone/ltwit_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/ltwit_2.html":
        "https://web.archive.org/web/20200827114823/https://www.ucl.ac.uk/archaeology/cisp/database/stone/ltwit_2.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/ltwit_3.html":
        "https://web.archive.org/web/20210129041540/https://www.ucl.ac.uk/archaeology/cisp/database/stone/ltwit_3.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/marg1_1.html":
        "https://web.archive.org/web/20250427004623/https://www.ucl.ac.uk/archaeology/cisp/database/stone/marg1_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/nevrn_1.html":
        "https://web.archive.org/web/20250313010303/https://www.ucl.ac.uk/archaeology/cisp/database/stone/nevrn_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/nevrn_2.html":
        "https://web.archive.org/web/20240221193038/https://www.ucl.ac.uk/archaeology/cisp/database/stone/nevrn_2.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/pbryn_1.html":
        "https://web.archive.org/web/20241214161840/https://www.ucl.ac.uk/archaeology/cisp/database/stone/pbryn_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch1_1.html":
        "https://web.archive.org/web/20220927100707/https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch1_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch1_3.html":
        "https://web.archive.org/web/20250126055033/https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch1_3.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch2_1.html":
        "https://web.archive.org/web/20211124071732/https://www.ucl.ac.uk/archaeology/cisp/database/stone/pmch2_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/sdogm_1.html":
        "https://web.archive.org/web/20220520022138/https://www.ucl.ac.uk/archaeology/cisp/database/stone/sdogm_1.html",
    "https://www.ucl.ac.uk/archaeology/cisp/database/stone/yfll1_1.html":
        "https://web.archive.org/web/20250120155612/https://www.ucl.ac.uk/archaeology/cisp/database/stone/yfll1_1.html",
    "https://www.urdd.cymru/en/peace-and-goodwill/archive-message/":
        "https://web.archive.org/web/20260713175924/https://www.urdd.cymru/en/peace-and-goodwill/archive-message/",
    "https://www.urdd.cymru/en/residential-centres/llangrannog/about/history-llangrannog/":
        "https://web.archive.org/web/20260713193738/https://www.urdd.cymru/en/residential-centres/llangrannog/about/history-llangrannog/",
    "https://www.visitwales.com/attraction/historic-site/dyfi-furnace-cadw-1232305":
        "https://web.archive.org/web/20240911055753/https://www.visitwales.com/attraction/historic-site/dyfi-furnace-cadw-1232305",
    "https://www.visitwales.com/attraction/historic-site/great-orme-mines-527987":
        "https://web.archive.org/web/20250629095514/https://www.visitwales.com/attraction/historic-site/great-orme-mines-527987",
}

GONE = [
    "http://www.plwm.org.uk/index.php?q=mine%2Fesgair-mwyn-mine",
    "https://hwb.gov.wales/api/storage/906b08ee-4007-441a-9c6c-eb9f4812b9d4/3Evacuees%20in%20Wales.pdf",
    "https://libcat.library.tamu.edu/Record/in00003715892/Description",
    "https://museum.wales/news/148/Hot-topics-on-the-Caban-agenda/",
    "https://museum.wales/news/114/Friends-Reunited-Reuniting-WWII-Evacuees-at-the-Museum-of-Welsh-Life/",
    "https://www.aubreyresearch.com/monuments/arthurs-stone-cefn-bryn-gm003",
    "https://www.storipowys.org.uk/merged-treasures/pryce-jones-and-britains-first-mail-order-company",
]

OFF_SITES = [
    # Hacked: 35 of the 36 pages the site links to say "HACKED BY ..." (checked 29 Dec 2026; list in notes/links-off.md).
    "welsh-sports-hall-of-fame.wales",
]

_OFF = re.compile(r'<a\b([^>]*?)\s+href="(?:https?:)?//(?:[a-z0-9-]+\.)*(?:' + "|".join(re.escape(s) for s in OFF_SITES)
                  + r')(?=[/:?#"])[^"]*"[^>]*>(.*?)</a>', re.S | re.I) if OFF_SITES else None
_CLASS = re.compile(r'\sclass="[^"]*"')
_MOVED = re.compile(r"(?<![0-9]/)(?:" + "|".join(re.escape(u) for u in sorted(MOVED, key=len, reverse=True)) + ")")
_DWB = re.compile(r"(bywgraffiadur\.cymru/article/)([a-z0-9]+-[A-Z0-9]+-[A-Z0-9]+-\d+)(?![A-Za-z0-9-])")
_GONE = [re.compile(r'<a\b[^>]*\bhref="' + re.escape(u) + r'"[^>]*>(.*?)</a>', re.S) for u in GONE]


def _unlink(m):
    """The source's words without its link; the class stays, so it looks and counts as the same source."""
    c = _CLASS.search(m.group(1))
    return f"<span{c.group(0) if c else ''}>" + m.group(2).replace(" ↗", "").replace("↗", "") + "</span>"


def fix(text):
    if "http" not in text:
        return text
    if "bywgraffiadur.cymru/article/" in text:
        text = _DWB.sub(lambda m: m.group(1) + DWB_CY.get(m.group(2), m.group(2)), text)
    if any(old in text for old in MOVED):
        # One pass, longest address first, never inside an address that is already an archive copy
        # (".../web/2025.../https://..."): replacing one by one wrapped archive copies inside archive copies.
        text = _MOVED.sub(lambda m: MOVED[m.group(0)], text)
    for u, rx in zip(GONE, _GONE):
        if u in text:
            text = rx.sub(lambda m: m.group(1).replace(" ↗", "").replace("↗", ""), text)
    if _OFF and any(s in text for s in OFF_SITES):
        text = _OFF.sub(_unlink, text)
    return text
