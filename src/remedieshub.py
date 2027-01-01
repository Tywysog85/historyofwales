"""Welsh Remedies (Ifan, 14 December 2026: "Make a section on Welsh remedies. A page about the Physicians of Myddfai.
Add every Welsh remedy that you can."). The hub page remedies.html: the remedy long reads as cards at the top, the
Physicians of Myddfai pages beside them, the short story below (hub rule: cards at top, story below; not a 10-minute
page). Plan of 22 pages: /mnt/project-files/remedies/plan.md; each night adds its pages to CURES (newest first).
Told as history, never as advice. In the Menu under Topics (NAV_GROUPS only).
"""
g = {}


def setup(build_globals):
    g.update(build_globals)


# (link, label EN, label CY, title EN, title CY, line EN, line CY), newest first
CURES = [
    ("story-remedies-welsh-medical-manuscripts.html", "Long read", "Erthygl", "Welsh Medical Manuscripts", "Llawysgrifau Meddygol Cymraeg",
     "The medical manuscripts of about 1400, the hands that copied the cures of Myddfai, and the print of 1861.",
     "Llawysgrifau meddygol tua 1400, y dwylo a gopïodd feddyginiaethau Myddfai, ac argraffiad 1861."),
    ("story-remedies-court-physician-laws-of-hywel.html", "Long read", "Erthygl", "The Court Physician in the Laws of Hywel", "Meddyg y Llys yng Nghyfraith Hywel",
     "The meddyg llys: his land, his horse, his chair in the hall, and his fees for the three dangerous wounds.",
     "Meddyg y llys: ei dir, ei farch, ei gadair yn y neuadd, a’i dâl am y tair gweli angheuol."),
    ("story-remedies-health-through-the-year.html", "Long read", "Erthygl", "Health Through the Year", "Iechyd Drwy’r Flwyddyn",
     "A rule of health for every month, the days for letting blood, and the sayings of the Physicians.",
     "Rheol iechyd i bob mis, y dyddiau i ollwng gwaed, a dywediadau’r Meddygon."),
    ("story-remedies-herbs-of-the-physicians.html", "Long read", "Erthygl", "Herbs of the Physicians", "Llysiau Meddygon Myddfai",
     "The herbs every physician ought to know, the garden facing the sun, and plantain, sage, betony, rue and fennel.",
     "Y llysiau y dylai pob meddyg eu gwybod, yr ardd a’i hwyneb at yr haul, a llydan y ffordd, y geidwad, cribau Sant Ffraid, y rhuw a’r ffunel."),
    ("story-remedies-mothers-birth-and-children.html", "Long read", "Erthygl", "Mothers, Birth and Children", "Mamau, Geni a Phlant",
     "Cures for a childless home, the hour of birth, the mother’s milk and the feverish child.",
     "Meddyginiaethau at aelwyd ddi-blant, awr y geni, llaeth y fam a’r plentyn twymynol."),
    ("story-remedies-joints-gout-and-cramp.html", "Long read", "Erthygl", "Joints, Gout and Cramp", "Cymalau, Gowt a Chwlwm Gwythi",
     "Pain in the joints, the gout they called y gwst mawr, and the cramp they called y clwm gwythi.",
     "Gwayw’r cymalau, y gwst mawr a’r clwm gwythi."),
    ("story-remedies-skin-hair-and-sores.html", "Long read", "Erthygl", "Skin, Hair, Sores and Swellings", "Croen, Gwallt, Doluriau a Chwyddiadau",
     "Warts, boils, the ringworm, the itch and the king’s evil, and care for the hair and the face.",
     "Dafadennau, cornwydydd, y marchwriaint, y crafu a haint y brenhinoedd, a gofal am y gwallt a’r wyneb."),
    ("story-remedies-fevers-agues-and-plague.html", "Long read", "Erthygl", "Fevers, Agues and the Plague", "Twymyn, Cryd a’r Pla",
     "The Red Book’s five fevers, the ague and the pestilence the Welsh text calls y fad felen.",
     "Pum twymyn y Llyfr Coch, y cryd a’r haint a eilw’r testun Cymraeg yn fad felen."),
    ("story-remedies-liver-kidneys-and-stone.html", "Long read", "Erthygl", "Liver, Kidneys, the Stone and Dropsy", "Afu, Arennau, y Garreg a’r Dyfrglwyf",
     "Reading the urine in a glass by the sun, and the cures for jaundice, the stone and the dropsy.",
     "Darllen y dŵr mewn gwydr wrth yr haul, a’r meddyginiaethau at y clefyd melyn, y garreg a’r dyfrglwyf."),
    ("story-remedies-stomach-and-bowels.html", "Long read", "Erthygl", "Stomach, Bowels and Worms", "Stumog, Coluddion a Llyngyr",
     "Centaury for the appetite, sloes for the flux and a clyster named for Rhiwallon himself.",
     "Canri at chwant bwyd, eirin duon bach rhag y gwaedlif a chwistrell a enwir ar ôl Rhiwallon ei hun."),
    ("story-remedies-chest-and-heart.html", "Long read", "Erthygl", "Chest, Coughs and the Heart", "Brest, Peswch a’r Galon",
     "The Red Book’s three kinds of lung disease, honey confections and the cures for the cough and the heart.",
     "Tri math o glefyd yr ysgyfaint yn y Llyfr Coch, cyffeithiau mêl a meddyginiaethau’r peswch a’r galon."),
    ("story-remedies-head-and-sleep.html", "Long read", "Erthygl", "Head, Sleep and the Falling Sickness", "Pen, Cwsg a’r Haint Digwydd",
     "Cures for headache, sleeplessness, the falling sickness and madness, and the well of Ffynnon Degla.",
     "Meddyginiaethau at ddolur pen, diffyg cwsg, yr haint digwydd a gwallgofrwydd, a Ffynnon Degla."),
    ("story-remedies-ears-teeth-and-throat.html", "Long read", "Erthygl", "Ears, Teeth, Mouth and Throat", "Clustiau, Dannedd, Ceg a Gwddf",
     "Deafness, the toothache and the worm in the tooth, quinsy and hoarseness, and the toothache charms.",
     "Byddardod, y ddannoedd a’r pryf yn y dant, y ceg-gornwyd a chrygni, a swynion y ddannoedd."),
    ("story-remedies-eyes.html", "Long read", "Erthygl", "Eyes and Sight", "Llygaid a Golwg",
     "The eye cures of the Physicians, from the Red Book’s seven enemies of the eye to the eye-wells of Wales.",
     "Meddyginiaethau llygaid y Meddygon, o saith gelyn y llygad yn y Llyfr Coch i ffynhonnau llygaid Cymru."),
    ("story-remedies-oxymel.html", "Long read", "Erthygl", "Honey, Vinegar, Mead and Ale: Oxymel and the Kitchen Cures", "Mêl, Finegr, Medd a Chwrw: Ocsimel a Meddyginiaethau’r Gegin",
     "Oxymel, honey boiled with vinegar, and the cures of the Physicians built on honey, mead, ale and whey.",
     "Ocsimel, mêl wedi’i ferwi gyda finegr, a meddyginiaethau’r Meddygon a seiliwyd ar fêl, medd, cwrw a maidd."),
    ("story-remedies-wounds.html", "Long read", "Erthygl", "Wounds, Broken Bones and Bleeding", "Clwyfau, Esgyrn Toredig a Gwaedu",
     "How the physicians of Rhys Gryg stopped bleeding, salved wounds and knit broken bones.",
     "Sut yr ataliai meddygon Rhys Gryg waedu, eli’r clwyfau a chyfannu esgyrn toredig."),
    ("story-remedies-bites-and-burns.html", "Long read", "Erthygl", "Bites, Stings and Burns", "Brathiadau, Pigiadau a Llosgiadau",
     "The cures of Myddfai and the countryside for the mad dog, the adder, poison and burns.",
     "Meddyginiaethau Myddfai a chefn gwlad at y ci cynddeiriog, y wiber, gwenwyn a llosgiadau."),
]

MYDDFAI = [
    ("person-meddygon-myddfai.html", "People", "Pobl", "The Physicians of Myddfai", "Meddygon Myddfai",
     "Rhiwallon and his sons, physicians to Rhys Gryg, and the family of healers after them.",
     "Rhiwallon a’i feibion, meddygon Rhys Gryg, a’r teulu o iachawyr ar eu hôl."),
    ("library-meddygon-myddfai.html", "The Library", "Y Llyfrgell", "Every Cure of the Physicians, in Full", "Pob Meddyginiaeth gan y Meddygon, yn Llawn",
     "The Welsh of the Red Book of Hergest and the later book, beside John Pughe’s English of 1861.",
     "Cymraeg Llyfr Coch Hergest a’r llyfr diweddarach, wrth ochr Saesneg John Pughe o 1861."),
    ("legend-llynyfan.html", "Legend", "Chwedl", "The Lady of Llyn y Fan Fach", "Morwyn Llyn y Fan Fach",
     "The lady of the lake who gave her son Rhiwallon the knowledge of healing.",
     "Morwyn y llyn a roddodd i’w mab Rhiwallon wybodaeth iacháu."),
    ("town-myddfai.html", "Village", "Pentref", "Myddfai", "Myddfai",
     "The village at the foot of the Black Mountain where the Physicians lived and lie.",
     "Y pentref wrth droed y Mynydd Du lle bu’r Meddygon yn byw ac yn gorwedd."),
]

STORY_EN = [
    "## A Thousand Cures in the Welsh Tongue",
    "Wales kept one of the great medical books of medieval Europe in its own language. In the thirteenth century Rhiwallon the physician and his sons Cadwgan, Gruffudd and Einion served Rhys Gryg, lord of Dinefwr, and their cures were written down so that their skill would not be lost. About 188 of them stand in the Red Book of Hergest, written about 1400, and a later book of 815 more was gathered by Hywel the Physician, a descendant of Einion. In 1861 John Pughe printed them all, in Welsh and English, for the Welsh Manuscripts Society.",
    "Beside the Physicians stand the court physician of the Laws of Hywel Dda, the herbal of William Salesbury, the charmers and conjurors of the countryside, the healing wells and the bone-setters of Anglesey. Together they make the long story of Welsh healing.",
    "## How These Pages Tell It",
    "These pages tell the cures as history: what the Physicians of Myddfai and the healers after them prescribed, in their own words, and the world they worked in. This is history, not medical advice. The cures are grouped by the ailment they were meant for, and each page joins the cards at the top as it is written.",
]

STORY_CY = [
    "## Mil o Feddyginiaethau yn yr Iaith Gymraeg",
    "Cadwodd Cymru un o lyfrau meddygol mawr Ewrop yr Oesoedd Canol yn ei hiaith ei hun. Yn y drydedd ganrif ar ddeg gwasanaethai Rhiwallon feddyg a’i feibion Cadwgan, Gruffudd ac Einion Rys Gryg, arglwydd Dinefwr, ac ysgrifennwyd eu meddyginiaethau fel na chollid eu medr. Mae tua 188 ohonynt yn Llyfr Coch Hergest, a ysgrifennwyd tua 1400, a chasglwyd llyfr diweddarach o 815 arall gan Hywel Feddyg, un o ddisgynyddion Einion. Yn 1861 argraffodd John Pughe y cyfan, yn Gymraeg a Saesneg, i Gymdeithas Llawysgrifau Cymru.",
    "Wrth ochr y Meddygon saif meddyg y llys yng Nghyfreithiau Hywel Dda, llysieulyfr William Salesbury, swynwyr a dynion hysbys cefn gwlad, y ffynhonnau iachus a meddygon esgyrn Môn. Gyda’i gilydd dyma hanes hir iacháu yng Nghymru.",
    "## Sut yr Adroddir yr Hanes",
    "Mae’r tudalennau hyn yn adrodd y meddyginiaethau fel hanes: yr hyn a ragnodai Meddygon Myddfai a’r iachawyr ar eu hôl, yn eu geiriau eu hunain, a’r byd y gweithient ynddo. Hanes yw hyn, nid cyngor meddygol. Mae’r meddyginiaethau wedi’u grwpio yn ôl yr anhwylder y bwriedid hwy ar ei gyfer, ac mae pob tudalen yn ymuno â’r cardiau ar y brig wrth iddi gael ei hysgrifennu.",
]


def _desk(rows):
    bi = g["bi"]
    return '<div class="ref-desk tp-reads">' + "".join(
        f'<a href="{h}"><span class="n">{bi(le, lc)}</span><b>{bi(te, tc)}</b><span class="d">{bi(de, dc)}</span></a>'
        for h, le, lc, te, tc, de, dc in rows) + "</div>"


def page():
    bi, section = g["bi"], g["section"]
    main = (g["hero"]("medieval", f'<a href="index.html">{g["SITE"]}</a> / <a href="topics.html">{bi("Browse by topic", "Pori fesul pwnc")}</a>', "book",
                      "Topics", "Pynciau", "Welsh Remedies", "Meddyginiaethau Cymreig",
                      "The cures of the Physicians of Myddfai and the healers of Wales, from honey and vinegar to the bone-setters of Anglesey, told as history.",
                      "Meddyginiaethau Meddygon Myddfai ac iachawyr Cymru, o fêl a finegr i feddygon esgyrn Môn, wedi’u hadrodd fel hanes.", art="arches")
            + section(_desk(CURES), "The Cures", "Y Meddyginiaethau", top=True)
            + section(_desk(MYDDFAI), "The Physicians of Myddfai", "Meddygon Myddfai")
            + section(g["prose_bi"](STORY_EN, STORY_CY, "story prose"), "The Story of Welsh Healing", "Hanes Iacháu yng Nghymru"))
    return g["page"]("remedies.html", "Welsh Remedies: the Physicians of Myddfai and old Welsh cures · History of Wales",
                     "Old Welsh remedies as history: the cures of the Physicians of Myddfai, oxymel, wounds, bites and burns, herbs, charms and healing wells.",
                     main, era="medieval", og_type="website", ld=g["RP"].ld_article("Welsh Remedies", "The cures of the Physicians of Myddfai and the healers of Wales"),
                     track="page:remedies")
