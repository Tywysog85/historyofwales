# Find the women behind the peace petition: a guide (story-peace-petition-guide.html,
# /en/long-reads/peace-petition-guide, /cy/erthyglau/canllaw-deiseb-heddwch: CY_NAMES in src/routes.py).
# Ifan, 23 November 2026: "the peace petition guide, which isn't a separate page yet". The guide first went in as a
# section of "The voice of Wales for peace" (src/peace.py, PR #785, from Ifan's brief
# /mnt/project-files/briefs/peace-petition-research-guide.md); it now has this page of its own, grown to ten minutes,
# and the long read keeps a short section that points here. Every fact as checked for PR #785 (see the notes at the top
# of src/peace.py), plus, checked 23 November 2026:
#  - The National Archives blog: the 1921 census was taken on 19 June 1921, put online with Findmypast on
#    6 January 2022, free to view at The National Archives, the National Library of Wales and Manchester Central Library.
#  - UK Parliament, Living Heritage: the Representation of the People Act 1918 gave the vote to women over 30 who met a
#    property qualification.
# The handwriting, "Mrs" and ditto-mark tips are practical advice, not claims about any one sheet.
# The printable research record is peace.record(), put in at '!! record' by story_page() in build.py.

from petitionguide_en import P as _EN
from petitionguide_cy import P as _CY
from refs import W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "annie": _f("Annie Jane Hughes-Griffiths (5227587).jpg", "Gyde & Pickford; National Library of Wales", _PD,
                "Annie Hughes Griffiths of Llangeitho, one of the honorary treasurers of the petition, who led the deputation to America in 1924",
                "Annie Hughes Griffiths o Langeitho, un o drysoryddion mygedol y ddeiseb, a arweiniodd y ddirprwyaeth i America yn 1924", 624, 1000),
    "nlw": _f("Aberystwyth, National Library of Wales - geograph.org.uk - 3332885.jpg", "Christopher Hilton", _SA2,
              "The National Library of Wales at Aberystwyth, where the Women’s Peace Petition of 1923 and its oak chest are kept today",
              "Llyfrgell Genedlaethol Cymru yn Aberystwyth, lle cedwir Deiseb Heddwch Menywod Cymru 1923 a’i chist dderw heddiw", 1600, 1200),
    "plaque": _f("Memorial plaque to Annie Hughes-Griffiths.jpg", "Rupertmaesglas", _SA4,
                 "The purple plaque to Annie Hughes Griffiths, one of the plaques that remember the women of Wales",
                 "Y plac porffor i Annie Hughes Griffiths, un o’r placiau sy’n cofio menywod Cymru", 4096, 3072),
}
TOP = "Grp. of Welsh women show Peace Memorial to the Pres. from the women of Wales to the women of America 43951v.jpg"
TOP_CREDIT = ("Harris & Ewing; Library of Congress", "Public domain", _PD[1],
              "The Welsh deputation in Washington in 1924, with the peace memorial from the women of Wales to the women of America",
              "Y ddirprwyaeth Gymreig yn Washington yn 1924, gyda’r memorial heddwch gan fenywod Cymru i fenywod America")

STORY = dict(id="peace-petition-guide", era="modern", art="book", mins=12, figs=FIGS,
  people=["annie-hughes-griffiths", "henry-richard"],
  places=[],
  events=["The women’s peace petition"],
  links=[("story-voice-for-peace.html", "The voice of Wales for peace, 1848–1938", "Llais Cymru dros heddwch, 1848–1938"),
         ("event-the-womens-peace-petition.html", "The women’s peace petition, 1923–24", "Deiseb heddwch y menywod, 1923–24"),
         ("family-history.html", "Finding your Welsh family", "Dod o hyd i’ch teulu Cymreig"),
         ("person-annie-hughes-griffiths.html", "Annie Hughes Griffiths", "Annie Hughes Griffiths")],
  en="Find the women behind the peace petition: a guide",
  cy="Dod o hyd i’r menywod y tu ôl i’r ddeiseb heddwch: canllaw",
  sumEn="The Welsh Women’s Peace Petition collected 390,296 names in 1923 and 1924. Here is how to search their names, read the old handwriting, check a match against the census and the registers, and turn one name into the history of a street.",
  sumCy="Casglodd Deiseb Heddwch Menywod Cymru 390,296 o enwau yn 1923 ac 1924. Dyma sut i chwilio eu henwau, darllen yr hen lawysgrifen, gwirio cyfatebiaeth yn erbyn y cyfrifiad a’r cofrestri, a throi un enw yn hanes stryd.",
  pEn=_EN, pCy=_CY)

REFS = {
 "peace-petition-guide": dict(dwb=["annie-hughes-griffiths"], items=[
   (_W, "National Library of Wales", "The Welsh Women’s Peace Petition", "peacepetition.library.wales",
    "Search the names and addresses of the women who signed, by person, address, county and community ward, with pictures of the handwritten sheets (Welsh: deisebheddwch.llyfrgell.cymru).",
    "Chwilio enwau a chyfeiriadau’r menywod a lofnododd, fesul person, cyfeiriad, sir a ward gymunedol, gyda lluniau o’r dalennau mewn llawysgrifen (Cymraeg: deisebheddwch.llyfrgell.cymru).",
    "https://peacepetition.library.wales"),
   (_W, "National Library of Wales", "Welsh Women’s Peace Petition website: help", "library.wales",
    "How to search: exact words in quotation marks, AND, OR and NOT, and the addresses outside Wales.",
    "Sut i chwilio: union eiriau mewn dyfynodau, AND, OR a NOT, a’r cyfeiriadau y tu allan i Gymru.",
    "https://www.library.wales/peacepetition/welsh-womens-peace-petition-website-help"),
   (_W, "Meg Elis", "Hughes Griffiths, Annie Jane (1873–1942), peace campaigner", "Dictionary of Welsh Biography, 2023",
    "Her life, the conferences of 1923, the local organisers and the deputation to America.",
    "Ei bywyd, cynadleddau 1923, y trefnwyr lleol a’r ddirprwyaeth i America.",
    "https://biography.wales/article/s14-ELLI-JAN-1873"),
   (_W, "UK Parliament", "Census: written question 116026 (2022)", "questions-statements.parliament.uk",
    "The 1921 census online since 6 January 2022 with Findmypast, and free to view at Aberystwyth.",
    "Cyfrifiad 1921 ar-lein ers 6 Ionawr 2022 gyda Findmypast, ac am ddim i’w weld yn Aberystwyth.",
    "https://questions-statements.parliament.uk/written-questions/detail/2022-02-01/116026/"),
   (_W, "National Records of Scotland", "Census 1921", "nrscotland.gov.uk",
    "Why the 1921 census was taken on Sunday 19 June.",
    "Pam y cymerwyd cyfrifiad 1921 ddydd Sul 19 Mehefin.",
    "https://nrscotland.gov.uk/learning-and-events/research-guides/census-1921/"),
 ]),
}


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    # The National Archives blog post went (410, audit 21 Dec 2026): a written answer in Parliament for the release, the
    # Findmypast partnership and free viewing, and National Records of Scotland for the census day itself.
    _src("pg-tna-1921", "UK Parliament, 2022", "Senedd y DU, 2022",
         "Census: written question 116026, answered February 2022", "UK Parliament, written questions and answers", "Senedd y DU, cwestiynau ac atebion ysgrifenedig",
         "The 1921 Census for England and Wales was released on 6 January 2022 by The National Archives and its partner Findmypast; it is free to view at The National Archives in Kew, Manchester Central Library and the National Library of Wales in Aberystwyth.",
         "Rhyddhawyd Cyfrifiad 1921 Cymru a Lloegr ar 6 Ionawr 2022 gan yr Archifau Gwladol a’u partner Findmypast; mae am ddim i’w weld yn yr Archifau Gwladol yn Kew, Llyfrgell Ganolog Manceinion a Llyfrgell Genedlaethol Cymru yn Aberystwyth.",
         "https://questions-statements.parliament.uk/written-questions/detail/2022-02-01/116026/"),
    _src("pg-nrs-1921", "National Records of Scotland", "Cofnodion Cenedlaethol yr Alban",
         "Census 1921 (research guide)", "National Records of Scotland", "Cofnodion Cenedlaethol yr Alban",
         "The 1921 census was due to be taken on 24 April but, because of industrial unrest, was postponed until Sunday 19 June.",
         "Roedd cyfrifiad 1921 i fod i’w gymryd ar 24 Ebrill ond, oherwydd anghydfod diwydiannol, fe’i gohiriwyd tan ddydd Sul 19 Mehefin.",
         "https://nrscotland.gov.uk/learning-and-events/research-guides/census-1921/"),
    _src("pg-parl-1918", "UK Parliament", "Senedd y DU",
         "Representation of the People Act 1918", "UK Parliament, Living Heritage", "Senedd y DU, Living Heritage",
         "The Act gave the vote to women over the age of 30 who met a property qualification, and to almost all men over 21.",
         "Rhoddodd y Ddeddf bleidlais i fenywod dros 30 oed a oedd yn bodloni cymhwyster eiddo, ac i bron pob dyn dros 21.",
         "https://www.parliament.uk/about/living-heritage/transformingsociety/electionsvoting/womenvote/parliamentary-collections/collections-the-vote-and-after/representation-of-the-people-act-1918/"),
])
